#!/usr/bin/env python3
"""Number the use-case ORSD versions on `main`, never in a pull request (#391).

A pull request that changes a use case (`docs/specification/use-cases/UC-NN/UC-NN*.md`) writes the history entry of its
change to a file of its own, `UC-NN/unreleased/<name>.md`, and marks the passages it changed
`*(Amended in [Unreleased](#N-version-history).)*`. It leaves the document's version alone: the `**Version:**` line, the
history headings and the use case's cells in `use-cases/README.md`. Two pull requests then write two files and do not
conflict, and no two of them can claim the same version.

    number                 on main, after a merge (generate-deploy-docs.yml): for each use case with unreleased entries,
                           give the next version, move the entries into a new history entry, turn the `Unreleased`
                           markers into that version, set the header and the README cells, and delete the entries
    check --base REF       on a pull request (tests.yml): fail when the pull request changes a use case's version itself,
                           or writes an unreleased entry that cannot be numbered

An entry's text may say `{previous}` and `{version}`, which become the version before and the new version
("Changes from v{previous}, made when …"). Several entries of one use case, from pull requests merged together, become one
version, in the order of their file names.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USE_CASES = Path("docs/specification/use-cases")
README = USE_CASES / "README.md"
UNRELEASED = "unreleased"

VERSION_FIELD = re.compile(r"(\*\*Version:\*\*\s*)(\d+)\.(\d+)")
HISTORY_HEADING = re.compile(r"^##\s+\d+\.\s+Version History\s*$", re.M)
ENTRY = re.compile(r"^###\s+v(\d+)\.(\d+)([^\n]*)$", re.M)
MARKER = re.compile(r"\[Unreleased\]\((#[^)\s]*)\)")
NOTE_MARKER = re.compile(r"\[((?:UC-\d+ )?)Unreleased\]\((<[^>\n]*#\d+-version-history>|[^)\s]*#\d+-version-history)\)")
"""A marker in another page of the use case (a design note), linking to the document's history: `[Unreleased](../UC-03-….md
#10-version-history)`, or with the use case named, `[UC-03 Unreleased](…)`; the link may be in angle brackets, the form
Markdown allows for a path with spaces (`[Unreleased](<../UC-03 Example.md#10-version-history>)`)."""
MILESTONE_HEADER = re.compile(r"^\|\s*Milestone\s*\|")
MILESTONE_ROW = re.compile(r"^\|\s*ORSD \(Use Case")


class NumberingError(Exception):
    """A use case whose unreleased entries cannot be numbered (no version, no history)."""


def use_case_id(path):
    return re.match(r"UC-\d+", Path(path).name).group(0)


def is_document(path):
    """Whether a repository path is a use case's ORSD (`…/use-cases/UC-NN…/UC-NN….md`), not a note or an entry."""
    return re.fullmatch(rf"{re.escape(USE_CASES.as_posix())}/UC-\d+[^/]*/UC-\d+[^/]*\.md", path) is not None


def documents(root=ROOT):
    """Each use case's ORSD, by its id: the `UC-NN*.md` file of its folder."""
    found = {}
    for path in sorted((root / USE_CASES).glob("UC-*/UC-*.md")):
        found[use_case_id(path)] = path
    return found


def unreleased_entries(root=ROOT):
    """The unreleased entries of each use case, by its id, in the order of their file names."""
    entries = {}
    for path in sorted((root / USE_CASES).glob(f"UC-*/{UNRELEASED}/*.md")):
        entries.setdefault(use_case_id(path.parent.parent), []).append(path)
    return entries


# --- numbering (pure on texts, so tested without a repository) ---------------------------------------------------------

def _relabel(label, became_previous):
    """The label of the entry that was current, now that a newer one is: 'current — draft' → 'draft', 'current' →
    'previous'."""
    if re.search(r"\(current\)", label):
        return label.replace("(current)", "(previous)")
    return re.sub(r"current\s*[—-]\s*", "", label) if became_previous else label


def number_document(text, entries):
    """The document with `entries` (their Markdown, in order) as its next version, and that version.

    The history entry is inserted above the current one, which loses its 'current' label; an entry labelled
    '(previous)' loses that label when another entry takes it. `[Unreleased](#…)` markers become `[vX.Y](#…)`."""
    field = VERSION_FIELD.search(text)
    history = HISTORY_HEADING.search(text)
    if field is None or history is None:
        raise NumberingError("the document has no '**Version:**' line or no 'N. Version History' section")
    newest = ENTRY.search(text, history.end())
    if newest is None:
        raise NumberingError("the Version History section has no '### vX.Y' entry")
    major, minor = int(newest.group(1)), int(newest.group(2))
    previous, version = f"{major}.{minor}", f"{major}.{minor + 1}"
    if f"{field.group(2)}.{field.group(3)}" != previous:
        raise NumberingError(f"the header says {field.group(2)}.{field.group(3)}, the newest history entry v{previous}")

    label = newest.group(3)
    new_label = label if "current" in label else " (current)"
    body = "\n\n".join(e.strip().replace("{previous}", previous).replace("{version}", version) for e in entries)
    head, tail = text[:newest.start()], text[newest.start():]
    if "(current)" in label:   # the scheme current / previous / unlabelled: the old 'previous' loses its label
        tail = re.sub(r"^(###\s+v\d+\.\d+[^\n]*?)\s*\(previous\)", r"\1", tail, flags=re.M)
    tail = tail.replace(newest.group(0), f"### v{previous}{_relabel(label, True)}", 1)
    text = head + f"### v{version}{new_label}\n\n{body}\n\n" + tail
    text = VERSION_FIELD.sub(lambda m: f"{m.group(1)}{version}", text, count=1)
    text = MARKER.sub(lambda m: f"[v{version}]({m.group(1)})", text)
    return text, previous, version


def number_readme(readme, document_name, uc_id, previous, version):
    """The use-cases README with the use case's two version cells at `version`: its ORSD Status row, and its column of
    the milestone table."""
    lines = readme.split("\n")
    columns = None
    for i, line in enumerate(lines):
        if "ORSD Status" in line and document_name in line:
            lines[i] = line.replace(f"(v{previous})", f"(v{version})")
        elif MILESTONE_HEADER.match(line):
            columns = [cell.strip() for cell in line.strip().strip("|").split("|")]
        elif columns and MILESTONE_ROW.match(line) and uc_id in columns:
            cells = line.strip().strip("|").split("|")
            at = columns.index(uc_id)
            cells[at] = cells[at].replace(f"v{previous}", f"v{version}")
            lines[i] = "|" + "|".join(cells) + "|"
    return "\n".join(lines)


def number_note(text, version):
    """A design note with its `Unreleased` markers, which link to its use case's history, at `version`."""
    return NOTE_MARKER.sub(lambda m: f"[{m.group(1)}v{version}]({m.group(2)})", text)


def number_notes(folder, doc, version):
    """The use case's other pages (its design notes), not its unreleased entries, with their markers at `version`."""
    for page in sorted(folder.rglob("*.md")):
        if page == doc or UNRELEASED in page.relative_to(folder).parts:
            continue
        text = page.read_text(encoding="utf-8")
        numbered = number_note(text, version)
        if numbered != text:
            page.write_text(numbered, encoding="utf-8", newline="\n")


def number(root=ROOT):
    """Number every use case that has unreleased entries; returns {use case: version}."""
    done = {}
    docs = documents(root)
    readme_path = root / README
    readme = readme_path.read_text(encoding="utf-8")
    for uc_id, paths in unreleased_entries(root).items():
        if uc_id not in docs:
            raise NumberingError(f"{uc_id}: unreleased entries, but no {uc_id} document")
        doc = docs[uc_id]
        text, previous, version = number_document(doc.read_text(encoding="utf-8"),
                                                  [p.read_text(encoding="utf-8") for p in paths])
        doc.write_text(text, encoding="utf-8", newline="\n")
        number_notes(doc.parent, doc, version)
        readme = number_readme(readme, doc.name, uc_id, previous, version)
        for path in paths:
            path.unlink()
        done[uc_id] = version
    if done:
        readme_path.write_text(readme, encoding="utf-8", newline="\n")
    return done


# --- the pull-request check -------------------------------------------------------------------------------------------

def versions_of(text):
    """What a use-case document says about its version: its header field and its history headings."""
    field = VERSION_FIELD.search(text)
    history = HISTORY_HEADING.search(text)
    return ((f"{field.group(2)}.{field.group(3)}" if field else None),
            [f"{a}.{b}" for a, b, _ in ENTRY.findall(text[history.end():])] if history else [])


def readme_versions(readme):
    """The versions the use-cases README states, by use case: those of its ORSD Status row (found by the document it
    links) and of its column in the milestone table. Only the `vX.Y` values, so editing the rest of a row is no change."""
    found, columns = {}, None
    for line in readme.splitlines():
        if "ORSD Status" in line:
            link = re.search(r"\]\(<?(UC-\d+)/", line)
            if link:
                found.setdefault(link.group(1), {})["status"] = re.findall(r"\(v(\d+\.\d+)\)", line)
        elif MILESTONE_HEADER.match(line):
            columns = [cell.strip() for cell in line.strip().strip("|").split("|")]
        elif columns and MILESTONE_ROW.match(line):
            for column, cell in zip(columns, line.strip().strip("|").split("|")):
                if re.fullmatch(r"UC-\d+", column):
                    found.setdefault(column, {})["milestone"] = re.findall(r"v(\d+\.\d+)", cell)
    return found


def check(base_files, head_files):
    """The problems of a pull request, given {path: text} of the use-case files at the base and at the head."""
    problems = []
    advice = (f"write the history entry to `{USE_CASES.as_posix()}/UC-NN/{UNRELEASED}/<name>.md` and mark the passages "
              "`[Unreleased](#N-version-history)`; the version is given on main after the merge (#391)")
    docs_at_head = {use_case_id(p): p for p in head_files if is_document(p)}
    for path, text in sorted(head_files.items()):
        # A use case added by the pull request states its own first version.
        if is_document(path) and path in base_files and versions_of(text) != versions_of(base_files[path]):
            problems.append(f"{path}: the pull request changes the version (its header or its history headings); {advice}")
    if README.as_posix() in base_files and README.as_posix() in head_files:
        # Only the use cases that already have a document: a new one adds its own row and column with its first version.
        before, after = readme_versions(base_files[README.as_posix()]), readme_versions(head_files[README.as_posix()])
        for uc_id in sorted({use_case_id(p) for p in base_files if is_document(p)}):
            if before.get(uc_id) != after.get(uc_id):
                problems.append(f"{README.as_posix()}: the pull request changes {uc_id}'s version cell; {advice}")
    for path, text in sorted(head_files.items()):
        if f"/{UNRELEASED}/" not in path:
            continue
        if not text.strip():
            problems.append(f"{path}: the unreleased entry is empty")
            continue
        doc = docs_at_head.get(use_case_id(Path(path).parent.parent))
        if doc is None:
            problems.append(f"{path}: there is no use-case document to number")
            continue
        try:
            number_document(head_files[doc], [text])
        except NumberingError as error:
            problems.append(f"{path}: {doc} cannot be numbered: {error}")
    # `number` reaches a use case only when it has an unreleased entry, so a marker with none would say "Unreleased" on
    # the published page for good. Only the markers this pull request adds are checked, not one already on the base.
    with_entries = {use_case_id(Path(p).parent.parent) for p, t in head_files.items() if f"/{UNRELEASED}/" in p and t.strip()}
    for path, text in sorted(head_files.items()):
        uc_id = use_case_of_page(path)
        if uc_id is None or f"/{UNRELEASED}/" in path or uc_id in with_entries:
            continue
        pattern = MARKER if is_document(path) else NOTE_MARKER
        if len(pattern.findall(text)) > len(pattern.findall(base_files.get(path, ""))):
            problems.append(f"{path}: an `Unreleased` marker, but {uc_id} has no entry in `{UNRELEASED}/`, so the deploy "
                            f"would never number it; {advice}")
    return problems


def use_case_of_page(path):
    """The use case a repository page belongs to (`…/use-cases/UC-NN…/…`), or None for a page outside every use case."""
    match = re.match(rf"{re.escape(USE_CASES.as_posix())}/(UC-\d+)[^/]*/", path)
    return match.group(1) if match else None


def _files_at(ref, root):
    """{path: text} of the use-case Markdown files at a git ref."""
    names = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref, "--", USE_CASES.as_posix()], cwd=root,
                           check=True, capture_output=True, text=True).stdout.split("\n")
    return {n: subprocess.run(["git", "show", f"{ref}:{n}"], cwd=root, check=True, capture_output=True,
                              encoding="utf-8").stdout
            for n in names if n.endswith(".md")}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("number")
    chk = sub.add_parser("check")
    chk.add_argument("--base", required=True, help="the base of the pull request, e.g. origin/main")
    chk.add_argument("--head", default="HEAD")
    args = parser.parse_args(argv)
    if args.command == "number":
        done = number(ROOT)
        print("\n".join(f"{uc}: v{v}" for uc, v in sorted(done.items())) or "no unreleased use-case entries")
        return 0
    base = subprocess.run(["git", "merge-base", args.base, args.head], cwd=ROOT, check=True, capture_output=True,
                          text=True).stdout.strip()
    problems = check(_files_at(base, ROOT), _files_at(args.head, ROOT))
    for problem in problems:
        print(f"::error::{problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
