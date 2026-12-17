#!/usr/bin/env python3
"""
Release-cut helper for the Release PR automation (.github/workflows/release-pr.yml, #99).

Per-module SemVer releases are cut deliberately (see docs/contribute/versioning/). This script
does the mechanical part so a reviewer only has to approve it:

    plan   [--json]   which modules have a release pending, and to which version
    apply  [--date D] write the release cut into the working tree: bump owl:versionInfo /
                      owl:versionIRI, fold each module's entry files (changelogs/unreleased/<module>/,
                      #431) into its [Unreleased] changelog section, move that section under a dated
                      heading and delete the files, update the root CHANGELOG.md rollup, the README release-badge links and the AGENTS.md versions line
    priors            rewrite the owl:priorVersion lines of every module's header for its declared
                      version, and its owl:backwardCompatibleWith / owl:incompatibleWith line naming the
                      previous release (#458) (idempotent; `apply` does this for each module it releases)
    body              the Release PR description (Markdown) for the current plan, including, per module, the
                      merged PRs that changed its ontology file since its last tagged release; it is rebuilt
                      on every push to main, so a PR merged while the Release PR is open appears on the next
                      rebuild
    checks --version V [--date D]
                      the same collection for the checks (#240, #431): fold changelogs/unreleased/checks/ into
                      [Unreleased] of changelogs/checks.md, move it under `## [V] — D`, delete the files and
                      consume a "checks" bump override
    checks-plan [--json] [--release-next-open]
                      the checks' release pending, if any (#453): the last released version, the bump read from
                      the entries and the next version, and whether its Release PR is a draft (it is while a
                      module release is pending, so the checks are released against released modules)
    checks-body [--release-next-open]
                      the description of the checks' Release PR, `release/checks-next`
    checks-tags       `checks-v<V> <commit>` for each dated release of the checks with no export under
                      versions/checks/<V>/ yet: a merged cut still to tag and publish, and the commit of `main`
                      that brought its dated section (the reviewed cut), which the tag names
    tags              releases still to be completed: modules whose declared version has a
                      dated changelog heading (a merged release cut) but no snapshot under
                      versions/ yet. Idempotent: a release stays listed until its snapshot
                      lands, so a run that failed half way is picked up by the next run.

config/release_overrides.json maps a module to ONE value: a bump level ("patch" | "minor" |
"major") that raises that module's bump (never lowers it below what compat_diff requires), or
"hold", which leaves the module out of the Release PR. A bump override is consumed by the cut.
The key "checks" does the same for the checks' Release PR (#453).

config/compat_exemptions.json (read by compat_diff, #498) lowers one listed change of one listed term; the bump
here already counts it at its lowered level. The cut removes the exemptions of the modules it releases: once released,
the change is in the baseline and the entry lowers nothing.

Every release names ALL of its earlier published versions with owl:priorVersion (one line per
version IRI, taken from versions/<module>/), so a tool that reads only the latest release (OntoCanvas
does not follow the chain) can list and open every earlier one. Archived releases are never edited.

Bumps come from scripts/compat_diff.py: the next version is the last released version plus the
bump the changes require. A module never released before keeps its declared version.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import date as _date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import changelog_entries as ce  # noqa: E402
import compat_diff as cd  # noqa: E402
import module_renames as mr  # noqa: E402
import release_notes as rn  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# Dependency order (matches scripts/generate_docs.py); unknown modules sort after these.
MODULE_ORDER = [
    "adiro_provenance",
    "adiro_geometry",
    "adiro_drawing_metadata",
    "adiro_drawing_symbology",
    "adiro_discipline_core",
    "adiro_facade_discipline",
]
PENDING_VERDICTS = {"RELEASE_PENDING", "INSUFFICIENT_BUMP"}
OVERRIDES_FILE = Path("config") / "release_overrides.json"
OVERRIDE_VALUES = {cd.BUMP_PATCH, cd.BUMP_MINOR, cd.BUMP_MAJOR, "hold"}
MARKER = "<!-- release-pr -->"

UNRELEASED_RE = re.compile(r"## \[Unreleased\]([\r\n]+)(_Pending changes[^\r\n]*[\r\n]+)?")
NEXT_HEADING_RE = re.compile(r"^## \[", re.M)
VERSION_INFO_RE = re.compile(r'owl:versionInfo\s+"([^"]+)"')
AGENTS_VERSIONS_RE = re.compile(r"\(currently `[a-z]\w*` \d.*?\)\.", re.S)  # any module names, also after a rename (#171)


def _read(path):
    return Path(path).read_bytes().decode("utf-8")


def _write(path, text):
    Path(path).write_bytes(text.encode("utf-8"))


def order_key(module, renames=None):
    """Dependency position of `module`; a module and the one it replaced, or that replaced it, share a place (#171)."""
    names = mr.names(renames or {}, module)
    position = next((MODULE_ORDER.index(n) for n in names if n in MODULE_ORDER), len(MODULE_ORDER))
    return (position, module)


def modules(root=ROOT):
    names = [p.stem for p in (Path(root) / "src").glob("*.ttl")]
    renames = mr.load(root)
    return sorted(names, key=lambda m: order_key(m, renames))


def src_version(root, module):
    m = VERSION_INFO_RE.search(_read(Path(root) / "src" / f"{module}.ttl"))
    return m.group(1) if m else None


def unreleased_body(changelog_text):
    """Text of the [Unreleased] section, minus the standard placeholder line."""
    m = UNRELEASED_RE.search(changelog_text)
    if not m:
        return ""
    rest = changelog_text[m.end():]
    nxt = NEXT_HEADING_RE.search(rest)
    return (rest[: nxt.start()] if nxt else rest).strip()


def pending_body(root, name):
    """Everything unreleased for module `name` (or the checks): its [Unreleased] section with its entry files folded in (#431)."""
    text = _read(Path(root) / "changelogs" / f"{name}.md")
    return unreleased_body(ce.fold(text, UNRELEASED_RE, NEXT_HEADING_RE, ce.read(root, name)))


def collect(root, name, version, day):
    """Fold the entry files of `name` into its [Unreleased] section, move that under `## [version] — day`, delete the files."""
    cl = Path(root) / "changelogs" / f"{name}.md"
    text = ce.fold(_read(cl), UNRELEASED_RE, NEXT_HEADING_RE, ce.read(root, name))
    _write(cl, _move_unreleased(text, version, day))
    ce.delete(root, name)


def cut_checks(root, version, day):
    """The release cut of the checks (#240): the collection a module gets, for `changelogs/checks.md`."""
    root = Path(root)
    if not cd.SEMVER_RE.match(version):
        raise ValueError(f"{version!r} is not a version x.y.z")
    text = _read(root / "changelogs" / f"{ce.CHECKS}.md")
    if re.search(rf"^## \[{re.escape(version)}\]", text, re.M):
        raise ValueError(f"changelogs/{ce.CHECKS}.md already has a section for {version}")
    if not pending_body(root, ce.CHECKS):
        raise ValueError(f"nothing unreleased for the checks: no entry under [Unreleased] nor in {ce.UNRELEASED_DIR.as_posix()}/{ce.CHECKS}/")
    load_overrides(root)  # an invalid override file fails here, before any file is changed
    collect(root, ce.CHECKS, version, day)
    consume_override(root, ce.CHECKS)


def consume_override(root, name):
    """Remove the bump override of `name` (a module or the checks) once its cut is made: it applies to one release. A hold stays."""
    path = Path(root) / OVERRIDES_FILE
    if not path.is_file():
        return
    overrides = load_overrides(root)
    if overrides.get(name) in (None, "hold"):
        return
    del overrides[name]
    _write(path, json.dumps(overrides, indent=2) + "\n")


def consume_exemptions(root, released):
    """Remove the exemptions of the modules in `released` (#498): once the cut releases a module, its exempted changes are
    in the baseline, so the entries lower nothing. The entries of a held module stay."""
    path = Path(root) / cd.EXEMPTIONS_FILE
    if not path.is_file():
        return
    entries = cd.load_exemptions(root)
    kept = [e for e in entries if e["module"] not in released]
    if kept != entries:
        _write(path, json.dumps(kept, indent=2) + "\n")


def has_dated_heading(changelog_text, version):
    return bool(re.search(rf"^## \[{re.escape(version)}\] [—-] \d{{4}}-\d{{2}}-\d{{2}}", changelog_text, re.M))


def load_overrides(root=ROOT):
    """`{module: "patch"|"minor"|"major"|"hold"}` from config/release_overrides.json; {} if absent."""
    path = Path(root) / OVERRIDES_FILE
    if not path.is_file():
        return {}
    data = json.loads(_read(path) or "{}")
    known = set(modules(root)) | {ce.CHECKS}  # "checks": the checks' Release PR (#453)
    problems = [f"{m!r}: not a module in src/ (nor `checks`)" for m in data if m not in known]
    problems += [f"{m!r}: {v!r} is not one of {sorted(OVERRIDE_VALUES)}" for m, v in data.items() if v not in OVERRIDE_VALUES]
    if problems:
        raise ValueError(f"{OVERRIDES_FILE}: " + "; ".join(problems))
    return data


def _pending(root):
    """Every module with a release pending, before overrides are applied."""
    root = Path(root)
    entries = []
    for module in modules(root):
        current = src_version(root, module)
        changelog = _read(root / "changelogs" / f"{module}.md")
        res = cd.analyze_module(root, module)
        if res["status"] == "no-baseline":
            if has_dated_heading(changelog, current):
                continue  # already cut; tagging is a separate step
            released, nxt, bump, deltas = None, current, "initial", []
        elif res["verdict"] in PENDING_VERDICTS:
            released, nxt, bump, deltas = res["old_version"], res["prospective_version"], res["required_bump"], res["deltas"]
        else:
            continue
        entries.append(
            {
                "module": module,
                # the module whose release `released` is: the module itself, or the one it replaced (#171)
                "released_module": res.get("baseline_module") or module,
                "released": released,
                "declared": current,
                "next": nxt,
                "bump": bump,
                "changelog_empty": not pending_body(root, module),
                "deltas": [{"type": t, "name": str(n), "severity": cd.DELTA_SEVERITY[t],
                            # the level an exemption lowers this change to (#498), or None
                            "exempt": (res.get("exempted") or {}).get((t, str(n)), {}).get("level")} for t, n in deltas],
                "override": None,
            }
        )
    return entries


def _with_override(e, value):
    """Apply a bump override to a pending entry. It can raise the bump, never lower it."""
    if e["bump"] == "initial":
        e["override"] = f"{value} (no effect: first release keeps its declared version)"
    elif cd.BUMP_RANK[value] > cd.BUMP_RANK[e["bump"]]:
        e["override"] = f"raised from {e['bump'].upper()}"
        e["bump"], e["next"] = value, cd.apply_bump(e["released"], value)
    else:
        e["override"] = f"{value} (no effect: the changes already require {e['bump'].upper()})"
    return e


def plan(root=ROOT):
    """One entry per module that will be released, in dependency order (overrides applied)."""
    overrides = load_overrides(root)
    return [_with_override(e, overrides[e["module"]]) if e["module"] in overrides else e
            for e in _pending(root) if overrides.get(e["module"]) != "hold"]


def held(root=ROOT):
    """Pending modules left out of the Release PR by a `hold` override."""
    overrides = load_overrides(root)
    return [e for e in _pending(root) if overrides.get(e["module"]) == "hold"]


def _move_unreleased(text, version, day):
    m = UNRELEASED_RE.search(text)
    if not m:
        raise ValueError("no [Unreleased] heading")
    nl = "\r\n" if "\r\n" in m.group(1) else "\n"
    heading = f"## [{version}] — {day}{nl}{nl}"
    if m.group(2):  # keep the placeholder under a fresh, empty [Unreleased]
        return text[: m.end()] + nl + heading + text[m.end():]
    return text[: m.end()] + heading + text[m.end():]


def _bump_ttl(text, module, old, new):
    iri_old, iri_new = f"https://w3id.org/adiro/{module}/{old}>", f"https://w3id.org/adiro/{module}/{new}>"
    if text.count(iri_old) != 1 or text.count(f'owl:versionInfo "{old}"') != 1:
        raise ValueError(f"{module}: expected exactly one versionIRI/versionInfo for {old}")
    return text.replace(iri_old, iri_new).replace(f'owl:versionInfo "{old}"', f'owl:versionInfo "{new}"')


MODIFIED_RE = re.compile(r'(dcterms:modified\s+")\d{4}-\d{2}-\d{2}("\^\^xsd:date)')


def _set_modified(text, day):
    """The module's `dcterms:modified` set to the day of the release cut, which catalogues read as the last change (#284).
    A module that does not declare one is left as it is."""
    return MODIFIED_RE.sub(lambda m: f"{m.group(1)}{day}{m.group(2)}", text, count=1)


PRIOR_LINE_RE = re.compile(r"^[ \t]*owl:priorVersion[ \t]+<[^>\r\n]*>[ \t]*;[ \t]*\r?\n", re.M)
VERSION_IRI_LINE_RE = re.compile(r"^([ \t]*)owl:versionIRI[ \t]+<[^>\r\n]*>[ \t]*;", re.M)


def _semver_key(version):
    return tuple(int(x) for x in cd.SEMVER_RE.match(version).groups())


def archived_versions(root, module):
    """Versions archived under versions/<module>/, lowest first: the releases whose version IRI is published."""
    base = Path(root) / "versions" / module
    found = []
    if base.is_dir():
        for d in base.iterdir():
            if d.is_dir() and cd.SEMVER_RE.match(d.name) and (d / f"{module}.ttl").is_file():
                found.append(d.name)
    return sorted(found, key=_semver_key)


def prior_version_iris(root, module, below):
    """The version IRIs a release of `below` must name with owl:priorVersion: every earlier archived version.

    A renamed module's history includes the releases of the module it replaced (config/module_renames.json, #171),
    named by their own IRIs: the numbering continues across the rename, so they all sort below the new versions.
    """
    cutoff = _semver_key(below)
    found = [(_semver_key(v), name, v) for name in mr.lineage(mr.load(root), module)
             for v in archived_versions(root, name) if _semver_key(v) < cutoff]
    return [f"https://w3id.org/adiro/{name}/{v}" for _, name, v in sorted(found)]


def _set_prior_versions(text, iris):
    """Rewrite the owl:priorVersion lines of the owl:Ontology header: one per IRI, just before owl:versionIRI."""
    nl = "\r\n" if "\r\n" in text else "\n"
    text = PRIOR_LINE_RE.sub("", text)
    if "owl:priorVersion" in text:
        raise ValueError("owl:priorVersion in a form this script does not rewrite: use one `owl:priorVersion <iri> ;` line each")
    found = list(VERSION_IRI_LINE_RE.finditer(text))
    if len(found) != 1:
        raise ValueError("expected exactly one owl:versionIRI line in the ontology header")
    at, indent = found[0].start(), found[0].group(1)
    return text[:at] + "".join(f"{indent}owl:priorVersion <{iri}> ;{nl}" for iri in iris) + text[at:]


COMPAT_LINE_RE = re.compile(r"^[ \t]*owl:(?:backwardCompatibleWith|incompatibleWith)[ \t]+<[^>\r\n]*>[ \t]*;[ \t]*\r?\n", re.M)


def compatibility(prior_iris, version):
    """How a release of `version` stands to the release before it (#458): `("owl:backwardCompatibleWith", iri)` after a
    MINOR or PATCH release, `("owl:incompatibleWith", iri)` after a MAJOR one, or None for a first release.

    `prior_iris` is `prior_version_iris(...)`, lowest first, so the previous release is the last one; for a renamed module's
    first release it is the last release of the module it replaced (a MODULE_RENAMED change, MAJOR). The bump is read from
    the two version numbers, which the release cut derives from the bump itself (an override included)."""
    if not prior_iris:
        return None
    previous = prior_iris[-1]
    same_major = _semver_key(previous.rsplit("/", 1)[1])[0] == _semver_key(version)[0]
    return ("owl:backwardCompatibleWith" if same_major else "owl:incompatibleWith"), previous


def _set_compatibility(text, statement):
    """Rewrite the header's owl:backwardCompatibleWith / owl:incompatibleWith line: one line, just before owl:versionIRI
    (so after the owl:priorVersion lines), or none for a first release."""
    nl = "\r\n" if "\r\n" in text else "\n"
    text = COMPAT_LINE_RE.sub("", text)
    if "owl:backwardCompatibleWith" in text or "owl:incompatibleWith" in text:
        raise ValueError("owl:backwardCompatibleWith / owl:incompatibleWith in a form this script does not rewrite: "
                         "use one `<property> <iri> ;` line")
    if statement is None:
        return text
    found = list(VERSION_IRI_LINE_RE.finditer(text))
    if len(found) != 1:
        raise ValueError("expected exactly one owl:versionIRI line in the ontology header")
    at, indent = found[0].start(), found[0].group(1)
    return text[:at] + f"{indent}{statement[0]} <{statement[1]}> ;{nl}" + text[at:]


def _set_history(text, root, module, version):
    """The header's owl:priorVersion lines and its compatibility with the previous release, for `version`."""
    iris = prior_version_iris(root, module, version)
    return _set_compatibility(_set_prior_versions(text, iris), compatibility(iris, version))


def sync_priors(root):
    """Rewrite every module's owl:priorVersion lines, and its compatibility with the previous release, for its declared
    version; return the modules that changed."""
    root, changed = Path(root), []
    for module in modules(root):
        version = src_version(root, module)
        if not version:
            continue
        ttl = root / "src" / f"{module}.ttl"
        old = _read(ttl)
        new = _set_history(old, root, module, version)
        if new != old:
            _write(ttl, new)
            changed.append(module)
    return changed


def apply_plan(root, entries, day):
    root = Path(root)
    for e in entries:
        module = e["module"]
        ttl = root / "src" / f"{module}.ttl"
        text = old = _read(ttl)
        if e["declared"] != e["next"]:
            text = _bump_ttl(text, module, e["declared"], e["next"])
        text = _set_history(text, root, module, e["next"])
        text = _set_modified(text, day)
        if text != old:
            _write(ttl, text)
        collect(root, module, e["next"], day)

    overrides_path = root / OVERRIDES_FILE
    if overrides_path.is_file():  # a bump override applies to one release only
        overrides = load_overrides(root)
        released = {e["module"] for e in entries}
        kept = {m: v for m, v in overrides.items() if v == "hold" or m not in released}
        if kept != overrides:
            _write(overrides_path, json.dumps(kept, indent=2) + "\n")
    consume_exemptions(root, {e["module"] for e in entries})

    versions = {m: src_version(root, m) for m in modules(root)}
    rollup = root / "CHANGELOG.md"
    if rollup.is_file():
        text = _read(rollup)
        for module, ver in versions.items():
            text = re.sub(rf"(\| `{module}` \| )[^|]*( \|)", rf"\g<1>{ver}\g<2>", text)
        _write(rollup, text)
    readme = root / "README.md"
    if readme.is_file():  # the badges link to each module's latest release page
        text = _read(readme)
        for module, ver in versions.items():
            text = re.sub(rf"(releases/tag/{module}-v)\d+\.\d+\.\d+", rf"\g<1>{ver}", text)
        _write(readme, text)
    agents = root / "AGENTS.md"
    if agents.is_file():
        text = _read(agents)
        listing = "; ".join(f"`{m}` {v}" for m, v in versions.items())
        _write(agents, AGENTS_VERSIONS_RE.sub(lambda _: f"(currently {listing}).", text, count=1))


def releases_to_complete(root=ROOT):
    """`<module>-v<ver>` for each merged release cut whose snapshot is not in versions/ yet.

    The snapshot is the last artefact the release chain writes (tag -> Release -> backup-version.yml
    -> versions/<module>/<ver>/), so "no snapshot" means the release is not finished, whether it was
    never started or failed part-way. The caller decides what is missing: create the Release, or
    re-dispatch the snapshot job for a tag/Release that already exists.
    """
    root = Path(root)
    out = []
    for module in modules(root):
        ver = src_version(root, module)
        snapshot = root / "versions" / module / ver / f"{module}.ttl" if ver else None
        if ver and not snapshot.is_file() and has_dated_heading(_read(root / "changelogs" / f"{module}.md"), ver):
            out.append(f"{module}-v{ver}")
    return out


def _delta_summary(e):
    notable = [d for d in e["deltas"] if d["severity"] != cd.NON_BREAKING and not d.get("exempt")]
    exempt = [d for d in e["deltas"] if d.get("exempt")]
    if e["bump"] == "initial":
        return "First release"
    # an exempted change is named with the level it counts as, so the lowered bump is visibly on purpose (#498)
    lowered = ("exempted by `config/compat_exemptions.json`: "
               + ", ".join(f"`{d['name']}` ({d['type']}, counts as {d['exempt'].upper()})" for d in exempt)) if exempt else ""
    if not notable:
        counts = {}
        for d in e["deltas"]:
            if not d.get("exempt"):
                counts[d["type"]] = counts.get(d["type"], 0) + 1
        shown = ", ".join(f"{n}× {t}" for t, n in sorted(counts.items()))
        return "; ".join(s for s in (shown, lowered) if s) or "—"
    shown = ", ".join(f"`{d['name']}` ({d['type']})" for d in notable[:6])
    more = f" and {len(notable) - 6} more" if len(notable) > 6 else ""
    return "; ".join(s for s in (shown + more, lowered) if s)


def _tag_exists(root, tag):
    return subprocess.run(["git", "rev-parse", "-q", "--verify", f"refs/tags/{tag}"], cwd=root, capture_output=True).returncode == 0


def merged_changes(root, entries, repo, collect=rn.collect_changes):
    """{module: [(reference, text)] or None}: what changed each module's ontology file since its last tagged release.

    The references are the merged PRs ('#N') behind those commits, or a short hash for a commit pushed straight to
    main: the same list the GitHub Release notes give (release_notes.collect_changes), with the range ending at
    HEAD (main) because the release is not tagged yet. None means there is nothing to count from: a first release,
    or a previous release that was never tagged (the ones made before tagging began).
    """
    changes = {}
    for e in entries:
        released, released_module = e["released"], e.get("released_module") or e["module"]
        if released and _tag_exists(root, f"{released_module}-v{released}"):
            if released_module == e["module"]:
                changes[e["module"]] = collect(root, repo, e["module"], released, "HEAD")
            else:  # a renamed module: from the old module's last tag, over both files (#171)
                changes[e["module"]] = collect(root, repo, e["module"], released, "HEAD", previous_module=released_module)
        else:
            changes[e["module"]] = None
    return changes


def _changes_section(entries, changes, repo):
    out = ["", "### Pull requests in this release", "",
           "Every merged change to a module's ontology file since its last release. This description is rebuilt from `main` after "
           "every merge, so a PR merged while this one is open appears here on the next rebuild."]
    for e in entries:
        items = changes.get(e["module"])
        head = f"**`{e['module']}`** {_released_text(e)} → {e['next']}"
        if items is None:
            why = "this is its first release" if not e["released"] else f"its previous release ({e['released']}) was not tagged"
            out += ["", f"{head}: _no list, because {why}._"]
        elif not items:
            out += ["", f"{head}: _no merged PR changed the ontology file since the last release._"]
        else:
            out += ["", head, ""]
            for ref, text in items:
                link = f"[{ref}](https://github.com/{repo}/pull/{ref[1:]})" if ref.startswith("#") else f"`{ref}`"
                out.append(f"- {link} {text}")
    return out


def _released_text(e):
    """The last release, naming the module it belongs to when that is the module a renamed one replaced (#171)."""
    if not e["released"]:
        return "never released"
    released_module = e.get("released_module") or e["module"]
    return e["released"] if released_module == e["module"] else f"`{released_module}` {e['released']}"


def body(entries, root=ROOT, held_entries=(), changes=None, repo=None):
    root = Path(root)
    repo = repo or os.environ.get("GITHUB_REPOSITORY") or "BuroHappoldMachineLearning/ADIRO"
    empty = [e["module"] for e in entries if e["changelog_empty"]]
    out = [MARKER, "## Release cut", ""]
    out.append(
        "Maintained automatically: this PR is rebuilt from `main` after every merge, so it always shows "
        "everything that is unreleased. Merging it tags and publishes one release per module below."
    )
    out += ["", "| Module | Released | Next | Bump | Driven by |", "|---|---|---|---|---|"]
    for e in entries:
        out.append(
            f"| `{e['module']}` | {_released_text(e) if e['released'] else 'never'} | **{e['next']}** | {e['bump'].upper()} | "
            f"{_delta_summary(e)}{' — **override:** ' + e['override'] if e['override'] else ''} |"
        )
    if held_entries:
        out += ["", "**Held back** by `config/release_overrides.json` (not in this release): "
                + ", ".join(f"`{h['module']}` (would be {h['next']}, {h['bump'].upper()})" for h in held_entries) + "."]
    if empty:
        out += [
            "",
            "> [!WARNING]",
            "> No `[Unreleased]` changelog entry for: " + ", ".join(f"`{m}`" for m in empty) + ". The release notes "
            "for these would be empty, so this PR is a draft. Add an entry file, `changelogs/unreleased/<module>/<issue>-<slug>.md`, "
            "on `main`; this PR updates itself.",
        ]
    if changes is not None:
        out += _changes_section(entries, changes, repo)
    out += ["", "### Before merging"]
    out += [
        "- [ ] Each version in the table is right. To raise one, or to leave a module out, set it in "
        "`config/release_overrides.json` on `main`.",
        "- [ ] The changelogs below read well as release notes.",
    ]
    out += ["", "### What merging does", "- Tags each module `<module>-v<semver>` and publishes a GitHub Release.",
            "- `backup-version.yml` snapshots `versions/<module>/<semver>/` and dispatches the Pages deploy.", ""]
    for e in entries:
        text = pending_body(root, e["module"]) or "_(empty)_"
        out += [f"<details><summary><code>{e['module']}</code> {e['next']} — changelog</summary>", "", text, "", "</details>", ""]
    return "\n".join(out).rstrip() + "\n"


# --- the checks' Release PR (#453) ---------------------------------------------------------------------------------

CHECKS_MARKER = "<!-- checks-release-pr -->"
CHECKS_BRANCH = "release/checks-next"
RELEASE_NEXT = "release/next"
BREAKING_MARK = "**BREAKING:"
DATED_HEADING_RE = re.compile(r"^## \[(\d+\.\d+\.\d+)\] [—-] \d{4}-\d{2}-\d{2}", re.M)
CHECKS_PATHS = [f"changelogs/{ce.CHECKS}.md", (ce.UNRELEASED_DIR / ce.CHECKS).as_posix()]


def checks_released(root=ROOT):
    """The newest dated version of changelogs/checks.md (a merged cut, tagged or about to be), or None before the first."""
    found = DATED_HEADING_RE.findall(_read(Path(root) / "changelogs" / f"{ce.CHECKS}.md"))
    return max(found, key=_semver_key) if found else None


def checks_bump(pending):
    """The bump the pending entries of the checks require (#453).

    The compatibility diff cannot compare shapes and queries, so the entries say it: one marked **BREAKING:** (a query
    that may answer differently, a shape that rejects data that passed) gives MAJOR; otherwise one under `### Added`
    gives MINOR; otherwise PATCH.
    """
    if BREAKING_MARK in pending:
        return cd.BUMP_MAJOR
    _, sections = ce.split(pending)
    if any(name == "Added" and "\n".join(lines).strip() for name, lines in sections):
        return cd.BUMP_MINOR
    return cd.BUMP_PATCH


def checks_draft(modules_pending, modules_incomplete, release_next_open):
    """Whether the checks' Release PR is a draft, and why: (draft, reason), the reason "" when it is ready (#453).

    A release of the checks records in its manifest the version of each module in src/ (`testedWithModules`) and the
    address of each of those released files (`moduleFiles`), so it waits until no module release is pending: no module
    with a pending cut (`modules_pending`, the modules' plan, or an open `release/next`), no module with pending changes
    held back by a "hold" override (an entry of `modules_pending` with `held` true: its src/ file holds terms its declared,
    released version lacks), and no merged cut whose snapshot has not landed yet (`modules_incomplete`, the tags still
    to complete).
    """
    names = sorted({e["module"] for e in modules_pending if not e.get("held")})
    held_names = sorted({e["module"] for e in modules_pending if e.get("held")})
    if names or release_next_open:
        listed = f" ({', '.join(f'`{n}`' for n in names)})" if names else ""
        return True, (f"a release of the modules is pending{listed}, in the Release PR `{RELEASE_NEXT}`. Merge or close that "
                      "one first; this PR becomes ready for review on the next run after it.")
    if held_names:
        return True, ("a release of the modules is held (" + ", ".join(f"`{n}`" for n in held_names) + ") by "
                      "`config/release_overrides.json`: its file in `src/` has changes its released version lacks. Release it, "
                      "or undo the changes, first; this PR becomes ready for review on the next run after it.")
    if modules_incomplete:
        return True, ("a release of the modules is being published (" + ", ".join(f"`{t}`" for t in modules_incomplete)
                      + "), and its snapshots are not under `versions/` yet. This PR becomes ready for review on the next "
                      "run after they land.")
    return False, ""


def checks_plan(root=ROOT, release_next_open=False):
    """The checks' pending release (#453), or None when nothing is pending. A "hold" override gives `held` true."""
    root = Path(root)
    pending = pending_body(root, ce.CHECKS)
    if not pending:
        return None
    released = checks_released(root)
    bump = checks_bump(pending) if released else "initial"
    e = {"module": ce.CHECKS, "released_module": ce.CHECKS, "released": released, "declared": None,
         "next": cd.apply_bump(released, bump) if released else "1.0.0", "bump": bump, "override": None, "held": False}
    value = load_overrides(root).get(ce.CHECKS)
    if value == "hold":
        e["held"] = True
    elif value:
        _with_override(e, value)
    modules = plan(root) + [dict(m, held=True) for m in held(root)]
    e["draft"], e["draft_reason"] = checks_draft(modules, releases_to_complete(root), release_next_open)
    return e


def checks_to_complete(root=ROOT):
    """`checks-v<V>` for each dated release of the checks whose export is not under versions/checks/<V>/ yet.

    The export is the last thing the release writes (tag -> Release -> backup-version.yml -> versions/checks/<V>/), so a
    release stays listed until it lands, and a run that failed half way is picked up by the next one.
    """
    root = Path(root)
    found = DATED_HEADING_RE.findall(_read(root / "changelogs" / f"{ce.CHECKS}.md"))
    return [f"{ce.CHECKS}-v{v}" for v in sorted(set(found), key=_semver_key)
            if not (root / "versions" / ce.CHECKS / v / "manifest.json").is_file()]


def cut_commit(root, version, ref="HEAD"):
    """The commit of the first-parent history of `ref` (`main`) that added the dated section `## [version]` to
    changelogs/checks.md: the merge of the cut, or the cut itself when it was pushed straight to `main`; None if none did.

    The Release of `checks-v<version>` is tagged there, not at the commit a run happens to start from, so a run that
    publishes it after a later change to the checks still tags the reviewed cut (#453).
    """
    run = subprocess.run(["git", "log", "--first-parent", "--diff-merges=first-parent", "--no-patch", "--format=%H",
                          "-S", f"## [{version}] ", ref, "--", f"changelogs/{ce.CHECKS}.md"],
                         cwd=root, capture_output=True, text=True, encoding="utf-8")
    shas = run.stdout.split() if run.returncode == 0 else []
    return shas[-1] if shas else None  # the oldest: the commit that first added it


def checks_changes(root, e, repo, since=rn.changes_since):
    """The merged PRs that changed the checks' changelog or entry files since their last tagged release; None without one."""
    if not e["released"] or not _tag_exists(root, f"{ce.CHECKS}-v{e['released']}"):
        return None
    return since(root, repo, f"{ce.CHECKS}-v{e['released']}", "HEAD", CHECKS_PATHS)


CHECKS_DRIVEN_BY = {
    cd.BUMP_MAJOR: "an entry marked **BREAKING:**",
    cd.BUMP_MINOR: "an entry under `### Added`, none marked **BREAKING:**",
    cd.BUMP_PATCH: "no entry added or marked **BREAKING:**",
    "initial": "first release",
}


def checks_body(e, root=ROOT, changes=None, repo=None):
    """The description of the checks' Release PR, `release/checks-next` (#453)."""
    root = Path(root)
    repo = repo or os.environ.get("GITHUB_REPOSITORY") or "BuroHappoldMachineLearning/ADIRO"
    driven = CHECKS_DRIVEN_BY.get(e["bump"], "")
    if e["override"] and e["override"].startswith("raised from "):
        # The entries give the bump before the override, which raised it (#473): say what they give, then what raised it.
        base = e["override"][len("raised from "):].lower()
        driven = (f"{CHECKS_DRIVEN_BY.get(base, '')} ({base.upper()}) — **raised to {e['bump'].upper()}** by "
                  "`\"checks\"` in `config/release_overrides.json`")
    elif e["override"]:
        driven += " — **override:** " + e["override"]
    out = [CHECKS_MARKER, "## Release cut: checks", "",
           "Maintained automatically: this PR is rebuilt from `main` after every push, so it always shows every pending change "
           "of the checks (the data-validation shapes and the UC-01 competency queries, "
           "[#240](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/240)). Merging it tags "
           f"`checks-v{e['next']}` and publishes its GitHub Release.",
           "", "| Released | Next | Bump | Driven by |", "|---|---|---|---|",
           f"| {e['released'] or 'never'} | **{e['next']}** | {e['bump'].upper()} | {driven} |"]
    if e.get("draft"):
        out += ["", "> [!IMPORTANT]",
                "> **A draft until the modules are released:** " + e["draft_reason"],
                "> Each release of the checks writes into its `manifest.json` the version of every module in `src/` at that "
                "moment (`testedWithModules`) and the address of each of those released files (`moduleFiles`). Released "
                "before the pending module releases, it would point consumers at module versions that lack terms its queries "
                "and shapes use."]
    if changes is not None:
        out += ["", "### Pull requests in this release", "",
                "Every merged change to the checks' changelog or entry files since their last release."]
        if not changes:
            out += ["", "_No merged PR changed them since the last release._"]
        else:
            out.append("")
            for ref, text in changes:
                link = f"[{ref}](https://github.com/{repo}/pull/{ref[1:]})" if ref.startswith("#") else f"`{ref}`"
                out.append(f"- {link} {text}")
    out += ["", "### Before merging",
            "- [ ] The version in the table is right. To change it, fix the entries on `main` (an entry that breaks "
            "existing data starts with **BREAKING:**, as [data validation](https://w3id.org/adiro/contribute/data-validation/) "
            "defines it) or set `\"checks\"` in `config/release_overrides.json` on `main`.",
            "- [ ] The changelog below reads well as release notes.",
            "", "### What merging does",
            f"- Tags `checks-v{e['next']}` and publishes its GitHub Release.",
            f"- `backup-version.yml` exports the checks into `versions/checks/{e['next']}/`, sets the Release notes from the "
            "changelog and dispatches the Pages deploy, which serves them at "
            f"`https://w3id.org/adiro/checks/{e['next']}/`.", "",
            f"<details><summary>checks {e['next']} — changelog</summary>", "",
            pending_body(root, ce.CHECKS) or "_(empty)_", "", "</details>"]
    return "\n".join(out).rstrip() + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_plan = sub.add_parser("plan")
    p_plan.add_argument("--json", action="store_true")
    p_apply = sub.add_parser("apply")
    p_apply.add_argument("--date", default=_date.today().isoformat())
    sub.add_parser("body")
    p_checks = sub.add_parser("checks", help="cut a release of the checks: collect their entries under a dated heading")
    p_checks.add_argument("--version", required=True)
    p_checks.add_argument("--date", default=_date.today().isoformat())
    sub.add_parser("tags")
    sub.add_parser("priors")
    p_cplan = sub.add_parser("checks-plan", help="the checks' pending release, if any (#453)")
    p_cplan.add_argument("--json", action="store_true")
    p_cbody = sub.add_parser("checks-body", help="the description of the checks' Release PR (#453)")
    for p in (p_cplan, p_cbody):
        p.add_argument("--release-next-open", action="store_true", help="the modules' Release PR is open")
    sub.add_parser("checks-tags", help="dated releases of the checks still to tag and publish (#453)")
    args = ap.parse_args(argv)

    if args.cmd == "checks-tags":
        for t in checks_to_complete():
            sha = cut_commit(ROOT, t.split("-v", 1)[1])
            if not sha:
                sys.exit(f"error: no commit of main added the section of {t} to changelogs/{ce.CHECKS}.md")
            print(t, sha)
        return
    if args.cmd in ("checks-plan", "checks-body"):
        try:
            e = checks_plan(ROOT, args.release_next_open)
        except ValueError as err:
            sys.exit(f"error: {err}")
        if args.cmd == "checks-plan":
            if args.json:
                print(json.dumps(e, indent=2))
            elif e is None:
                print("No release of the checks pending.")
            else:
                print(f"checks: {e['released'] or 'never'} -> {e['next']} ({e['bump']})" + ("  [held]" if e["held"] else "")
                      + (f"  [draft: {e['draft_reason']}]" if e["draft"] else ""))
            return
        if e is None:
            sys.exit("error: no release of the checks pending")
        repo = os.environ.get("GITHUB_REPOSITORY") or "BuroHappoldMachineLearning/ADIRO"
        sys.stdout.buffer.write(checks_body(e, ROOT, checks_changes(ROOT, e, repo), repo).encode("utf-8"))
        return

    if args.cmd == "tags":
        for t in releases_to_complete():
            print(t)
        return
    if args.cmd == "checks":
        try:
            cut_checks(ROOT, args.version, args.date)
        except ValueError as err:
            sys.exit(f"error: {err}")
        print(f"changelogs/{ce.CHECKS}.md: [Unreleased] and the entry files moved under [{args.version}] — {args.date}.")
        return
    if args.cmd == "priors":
        changed = sync_priors(ROOT)
        print("owl:priorVersion rewritten for: " + ", ".join(changed) if changed else "owl:priorVersion already up to date.")
        return
    try:
        entries = plan()
    except ValueError as err:
        sys.exit(f"error: {err}")
    if args.cmd == "plan":
        if args.json:
            print(json.dumps(entries, indent=2))
        else:
            for e in entries:
                print(f"{e['module']}: {e['released'] or 'never'} -> {e['next']} ({e['bump']})" + ("  [empty changelog]" if e["changelog_empty"] else ""))
            if not entries:
                print("No release pending.")
    elif args.cmd == "apply":
        apply_plan(ROOT, entries, args.date)
    elif args.cmd == "body":
        repo = os.environ.get("GITHUB_REPOSITORY") or "BuroHappoldMachineLearning/ADIRO"
        changes = merged_changes(ROOT, entries, repo)
        sys.stdout.buffer.write(body(entries, ROOT, held(), changes, repo).encode("utf-8"))


if __name__ == "__main__":
    main()
