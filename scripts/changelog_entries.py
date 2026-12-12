"""Changelog entries written as files of their own, collected by the release cut (#431).

A pull request that changes a module (or the checks) writes its changelog entry as one file,
``changelogs/unreleased/<module>/<issue>-<slug>.md`` (``changelogs/unreleased/checks/<issue>-<slug>.md`` for the checks),
and never edits ``changelogs/<module>.md``, so two open pull requests on one module never conflict there. The file holds
the entry under the heading of its section, exactly as it would read in the changelog::

    ### Added
    - **The new thing** ([#123](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/123)). What it is and why.

One file may hold several sections (``### Changed`` and then ``### Deprecated``, say). The section is one of
``SECTIONS``; nothing may come before the first heading.

The release cut (``scripts/prepare_release.py``; ``checks`` for the checks) folds the files into the ``[Unreleased]``
section, next to any entry written there directly (the old way, still read), and then moves that section under the new
version's heading and deletes the files. Sections come in ``SECTIONS`` order (an unknown heading written the old way
follows them, in its own order); within a section the entries written the old way come first, then the files in the
order of their issue number and name. Standard library only.
"""
from __future__ import annotations

import re
from pathlib import Path

SECTIONS = ("Added", "Changed", "Deprecated", "Removed", "Fixed", "Security")
UNRELEASED_DIR = Path("changelogs") / "unreleased"
CHECKS = "checks"
NAME_RE = re.compile(r"(\d+)-[a-z0-9][a-z0-9-]*\.md")
HEADING_RE = re.compile(r"^### (.+?)\s*$")


def folder(root, name) -> Path:
    return Path(root) / UNRELEASED_DIR / name


def entry_files(root, name) -> list[Path]:
    """The entry files of module `name` (or the checks), in the order the cut writes them: by issue number, then name."""
    base = folder(root, name)
    if not base.is_dir():
        return []
    files = [p for p in base.iterdir() if p.is_file() and p.suffix == ".md"]
    key = lambda p: (int(m.group(1)) if (m := NAME_RE.fullmatch(p.name)) else 0, p.name)
    return sorted(files, key=key)


def parse(text: str) -> list[tuple[str, str]]:
    """`[(section, body)]` of one entry file, in its order. Raises ValueError when it is not in the documented form."""
    lines = text.replace("\r\n", "\n").split("\n")
    out, current, body = [], None, []
    for line in lines:
        m = HEADING_RE.match(line)
        if m:
            if current is not None:
                out.append((current, "\n".join(body).strip()))
            current, body = m.group(1), []
            if current not in SECTIONS:
                raise ValueError(f"`### {current}` is not a section; use one of {', '.join(SECTIONS)}")
        elif current is None:
            if line.strip():
                raise ValueError("the file must start with a section heading, such as `### Added`")
        else:
            body.append(line)
    if current is None:
        raise ValueError("no section heading, such as `### Added`")
    out.append((current, "\n".join(body).strip()))
    empty = [s for s, b in out if not b]
    if empty:
        raise ValueError(f"nothing under `### {empty[0]}`")
    return out


def problems(root, known) -> list[str]:
    """What is wrong with the entry files under changelogs/unreleased/: a folder that names no module of `known` (nor the
    checks), a file name not of the form `<issue>-<slug>.md`, or a file the cut cannot read."""
    base = Path(root) / UNRELEASED_DIR
    if not base.is_dir():
        return []
    found = []
    for path in sorted(base.iterdir()):
        rel = path.relative_to(root).as_posix()
        if path.is_file():
            if path.name != "README.md":
                found.append(f"{rel}: an entry goes in the folder of its module, changelogs/unreleased/<module>/")
            continue
        if path.name not in known and path.name != CHECKS:
            found.append(f"{rel}/: not a module in src/ (nor `checks`), so the release cut would never collect it")
        for f in sorted(path.iterdir()):
            frel = f.relative_to(root).as_posix()
            if not f.is_file() or not NAME_RE.fullmatch(f.name):
                found.append(f"{frel}: name it `<issue>-<slug>.md` (lower case, digits and hyphens), e.g. `431-entry-files.md`")
                continue
            try:
                parse(f.read_text(encoding="utf-8"))
            except ValueError as err:
                found.append(f"{frel}: {err}")
    return found


def read(root, name) -> list[tuple[str, str]]:
    """Every `(section, body)` of the entry files of `name`, in the cut's order."""
    out = []
    for path in entry_files(root, name):
        try:
            out += parse(path.read_text(encoding="utf-8"))
        except ValueError as err:
            raise ValueError(f"{path.relative_to(root).as_posix()}: {err}") from None
    return out


def split(body: str) -> tuple[str, list[tuple[str, list[str]]]]:
    """An [Unreleased] body written the old way: the text before its first `### ` heading, and each section's lines."""
    preamble, sections = [], []
    for line in body.replace("\r\n", "\n").split("\n"):
        m = HEADING_RE.match(line)
        if m:
            sections.append((m.group(1), []))
        elif sections:
            sections[-1][1].append(line)
        else:
            preamble.append(line)
    return "\n".join(preamble).strip(), sections


def merge(body: str, entries: list[tuple[str, str]], nl: str = "\n") -> str:
    """The [Unreleased] body `body` with the `entries` folded in, grouped by section (see the module docstring).

    No entries: `body` itself, so a changelog written only the old way is cut exactly as before.
    """
    if not entries:
        return body
    preamble, old = split(body)
    grouped: dict[str, list[str]] = {}
    for name, lines in old:
        text = "\n".join(lines).strip()
        grouped.setdefault(name, [])
        if text:
            grouped[name].append(text)
    for name, text in entries:
        grouped.setdefault(name, []).append(text)
    order = [s for s in SECTIONS if s in grouped] + [s for s in grouped if s not in SECTIONS]
    blocks = ([preamble] if preamble else []) + [f"### {s}\n" + "\n".join(grouped[s]) for s in order if grouped[s]]
    return "\n\n".join(blocks).replace("\n", nl)


def fold(text: str, unreleased_re, next_heading_re, entries) -> str:
    """The changelog `text` with `entries` folded into its [Unreleased] section (unchanged when there are none)."""
    if not entries:
        return text
    m = unreleased_re.search(text)
    if not m:
        raise ValueError("no [Unreleased] heading")
    nl = "\r\n" if "\r\n" in text else "\n"
    rest = text[m.end():]
    nxt = next_heading_re.search(rest)
    old = rest[: nxt.start()] if nxt else rest
    merged = merge(old.strip(), entries, nl)
    return text[: m.end()] + merged + nl + (nl + rest[nxt.start():] if nxt else "")


def delete(root, name) -> list[Path]:
    """Delete the entry files of `name` once the cut has collected them; return them."""
    files = entry_files(root, name)
    for path in files:
        path.unlink()
    base = folder(root, name)
    if base.is_dir() and not any(base.iterdir()):
        base.rmdir()
    return files
