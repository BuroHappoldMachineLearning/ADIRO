"""Use-case ORSD versions are given on main after the merge, never in a pull request (#391)."""
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import use_case_versions as ucv  # noqa: E402

DOC = """# UC-09: Example

> **Use Case ID:** UC-09 · **Version:** 0.27 (draft) — see [§9 Version History](#9-version-history)

A passage. *(Amended in [Unreleased](#9-version-history).)*

## 9. Version History

### v0.27 (current — draft)

The latest change.

### v0.26 (draft)

An older change.
"""

README = """| **ORSD Status** | ✅ [Completed (v0.27)](<UC-09/UC-09 Example.md>) |
| **ORSD Status** | ✅ [Completed (v0.5)](<UC-08/UC-08 Other.md>) |

| Milestone | UC-08 | UC-09 |
|---|:---:|:---:|
| ORSD (Use Case → CQs) | ✅ v0.5 | ✅ v0.27 |
"""


def test_the_next_version_takes_the_entries_and_the_markers_and_the_previous_one_loses_current():
    text, previous, version = ucv.number_document(DOC, ["Changes from v{previous}: one.", "Two, in v{version}."])
    assert (previous, version) == ("0.27", "0.28")
    assert "**Version:** 0.28 (draft)" in text
    assert "*(Amended in [v0.28](#9-version-history).)*" in text and "Unreleased" not in text
    history = text.split("## 9. Version History", 1)[1]
    assert history.index("### v0.28 (current — draft)") < history.index("### v0.27 (draft)") < history.index("### v0.26 (draft)")
    assert "### v0.28 (current — draft)\n\nChanges from v0.27: one.\n\nTwo, in v0.28.\n\n### v0.27 (draft)" in history


def test_the_current_previous_scheme_moves_both_labels():
    doc = DOC.replace("(current — draft)", "(current)").replace("### v0.26 (draft)", "### v0.26 (previous)")
    text, _, _ = ucv.number_document(doc, ["x"])
    assert "### v0.28 (current)" in text and "### v0.27 (previous)" in text
    assert "### v0.26\n" in text   # no longer the previous one


@pytest.mark.parametrize("doc, message", [
    (DOC.replace("**Version:** 0.27", "**Version:** 0.26"), "the header says 0.26"),
    (DOC.split("## 9.")[0], "no 'N. Version History' section"),
    (DOC.replace("**Version:**", "Version"), "no '**Version:**' line"),
])
def test_a_document_that_cannot_be_numbered_says_why(doc, message):
    with pytest.raises(ucv.NumberingError, match=re.escape(message)):
        ucv.number_document(doc, ["x"])


def test_the_readme_changes_only_the_use_cases_own_cells():
    readme = ucv.number_readme(README, "UC-09 Example.md", "UC-09", "0.27", "0.28")
    assert "[Completed (v0.28)](<UC-09/UC-09 Example.md>)" in readme
    assert "[Completed (v0.5)](<UC-08/UC-08 Other.md>)" in readme
    assert "| ORSD (Use Case → CQs) | ✅ v0.5 | ✅ v0.28 |" in readme


def write(root, path, text):
    (root / path).parent.mkdir(parents=True, exist_ok=True)
    (root / path).write_text(text, encoding="utf-8")


def test_number_deletes_the_entries_and_leaves_a_use_case_with_none_alone(tmp_path):
    uc = ucv.USE_CASES
    write(tmp_path, uc / "README.md", README)
    write(tmp_path, uc / "UC-09" / "UC-09 Example.md", DOC)
    write(tmp_path, uc / "UC-08" / "UC-08 Other.md", DOC.replace("0.27", "0.5").replace("UC-09", "UC-08"))
    write(tmp_path, uc / "UC-09" / "unreleased" / "b.md", "Second.\n")
    write(tmp_path, uc / "UC-09" / "unreleased" / "a.md", "First.\n")
    assert ucv.number(tmp_path) == {"UC-09": "0.28"}
    assert not list((tmp_path / uc / "UC-09" / "unreleased").glob("*.md"))
    text = (tmp_path / uc / "UC-09" / "UC-09 Example.md").read_text(encoding="utf-8")
    assert "### v0.28 (current — draft)\n\nFirst.\n\nSecond.\n" in text   # in the order of the file names
    assert "(v0.5)" in (tmp_path / uc / "README.md").read_text(encoding="utf-8")
    assert ucv.number(tmp_path) == {}


def test_number_also_numbers_the_markers_of_the_use_cases_design_notes(tmp_path):
    """A design note links its amendment to the use case's history; it is numbered with the document, with or without
    the use case named in the marker. Another use case's notes and the unreleased entries are left alone."""
    uc = ucv.USE_CASES
    write(tmp_path, uc / "README.md", README)
    write(tmp_path, uc / "UC-09" / "UC-09 Example.md", DOC)
    write(tmp_path, uc / "UC-09" / "unreleased" / "a.md", "First.\n")
    link = "../UC-09%20Example.md#9-version-history"
    write(tmp_path, uc / "UC-09" / "design-notes" / "note.md",
          f"One *(Amended in [Unreleased]({link}).)* Two *(Amended in [UC-09 Unreleased]({link}).)*\n")
    other = f"*(Amended in [Unreleased](../UC-08%20Other.md#9-version-history).)*\n"
    write(tmp_path, uc / "UC-08" / "design-notes" / "note.md", other)
    ucv.number(tmp_path)
    note = (tmp_path / uc / "UC-09" / "design-notes" / "note.md").read_text(encoding="utf-8")
    assert note == f"One *(Amended in [v0.28]({link}).)* Two *(Amended in [UC-09 v0.28]({link}).)*\n"
    assert (tmp_path / uc / "UC-08" / "design-notes" / "note.md").read_text(encoding="utf-8") == other


P = f"{ucv.USE_CASES.as_posix()}/UC-09/UC-09 Example.md"
R = ucv.README.as_posix()


def test_a_pull_request_that_writes_an_unreleased_entry_passes():
    head = {P: DOC, R: README, f"{ucv.USE_CASES.as_posix()}/UC-09/unreleased/my-change.md": "Changes from v{previous}."}
    assert ucv.check({P: DOC, R: README}, head) == []


@pytest.mark.parametrize("head, message", [
    ({P: DOC.replace("**Version:** 0.27", "**Version:** 0.28"), R: README}, "changes the version"),
    ({P: DOC.replace("## 9. Version History\n", "## 9. Version History\n\n### v0.28 (current — draft)\n\nx\n"), R: README},
     "changes the version"),
    ({P: DOC, R: README.replace("(v0.27)", "(v0.28)")}, "version cell"),
    ({P: DOC, R: README, f"{ucv.USE_CASES.as_posix()}/UC-09/unreleased/empty.md": "\n"}, "is empty"),
    ({P: DOC, R: README, f"{ucv.USE_CASES.as_posix()}/UC-07/unreleased/x.md": "x"}, "no use-case document"),
])
def test_a_pull_request_that_numbers_a_version_itself_fails_with_the_way_to_do_it(head, message):
    (problem,) = ucv.check({P: DOC, R: README}, head)
    assert message in problem


def test_a_new_use_case_states_its_own_first_version_in_its_document_and_its_readme_cells():
    """Review of #392: the new use case's ORSD Status row and its milestone column are its own first version."""
    new = f"{ucv.USE_CASES.as_posix()}/UC-10/UC-10 New.md"
    readme = (README.replace("| ORSD (Use Case → CQs) | ✅ v0.5 | ✅ v0.27 |", "| ORSD (Use Case → CQs) | ✅ v0.5 | ✅ v0.27 | ⚠️ v0.1 |")
              .replace("| Milestone | UC-08 | UC-09 |", "| Milestone | UC-08 | UC-09 | UC-10 |")
              .replace("|---|:---:|:---:|", "|---|:---:|:---:|:---:|")
              + "| **ORSD Status** | ⚠️ [Draft (v0.1)](<UC-10/UC-10 New.md>) |\n")
    # A new use case states its own first version, so it has no Unreleased marker (one would be reported: nothing numbers it).
    new_doc = DOC.replace("UC-09", "UC-10").replace(" *(Amended in [Unreleased](#9-version-history).)*", "")
    assert ucv.check({P: DOC, R: README}, {P: DOC, R: readme, new: new_doc}) == []


def test_an_edit_to_a_readme_row_that_moves_no_version_passes():
    """Review of #392: only the vX.Y values are compared, not the rest of the row."""
    readme = README.replace("✅ [Completed (v0.27)]", "🔎 [In review (v0.27)]").replace("✅ v0.5", "🔎 v0.5")
    assert ucv.check({P: DOC, R: README}, {P: DOC, R: readme}) == []


def test_the_unreleased_entries_are_not_published():
    mkdocs = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    assert "specification/use-cases/*/unreleased/" in mkdocs


def test_the_deploy_numbers_before_the_site_is_built_and_the_tests_check_pull_requests():
    deploy = (ROOT / ".github/workflows/generate-deploy-docs.yml").read_text(encoding="utf-8")
    assert deploy.index("use_case_versions.py number") < deploy.index("mkdocs build --strict")
    tests = (ROOT / ".github/workflows/tests.yml").read_text(encoding="utf-8")
    assert "use_case_versions.py check --base" in tests


NOTE = f"{ucv.USE_CASES.as_posix()}/UC-09/design-notes/note.md"
NOTE_LINK = "../UC-09%20Example.md#9-version-history"


@pytest.mark.parametrize("path, before, after", [
    (P, DOC, DOC.replace("The latest change.", "The latest change.")
     .replace("A passage.", "A second passage. *(Amended in [Unreleased](#9-version-history).)* A passage.")),
    (NOTE, "One.\n", f"One. *(Amended in [Unreleased]({NOTE_LINK}).)*\n"),
    (NOTE, "One.\n", f"One. *(Amended in [UC-09 Unreleased](<../UC-09 Example.md#9-version-history>).)*\n"),
])
def test_a_marker_the_pull_request_adds_needs_an_unreleased_entry(path, before, after):
    """Review of #393: the deploy numbers a use case only when it has an entry, so a new marker without one would stay
    "Unreleased" on the published page; with an entry, the same change passes."""
    base = {P: DOC, R: README, path: before}
    (problem,) = ucv.check(base, {**base, path: after})
    assert path in problem and "no entry" in problem
    entry = f"{ucv.USE_CASES.as_posix()}/UC-09/unreleased/my-change.md"
    assert ucv.check(base, {**base, path: after, entry: "Changes from v{previous}."}) == []


def test_a_marker_already_on_the_base_is_not_the_pull_requests_to_answer_for():
    base = {P: DOC, R: README}
    assert ucv.check(base, {P: DOC.replace("The latest change.", "The latest change, reworded."), R: README}) == []


def test_a_note_marker_linked_in_angle_brackets_is_numbered():
    text = "*(Amended in [Unreleased](<../UC-09 Example.md#9-version-history>).)*"
    assert ucv.number_note(text, "0.28") == "*(Amended in [v0.28](<../UC-09 Example.md#9-version-history>).)*"
