"""Changelog entries as files of their own, collected by the release cut (scripts/changelog_entries.py, #431).

The dry-runs cut the same entries twice, once written as entry files next to an entry written the old way under
`[Unreleased]`, once all written the old way, and require the same changelog, rollup and release notes.
"""
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import changelog_entries as ce  # noqa: E402
import export_checks  # noqa: E402
import prepare_release as pr  # noqa: E402
import release_notes as rn  # noqa: E402
import validate_ontology as vo  # noqa: E402
from test_prepare_release import make_repo as _make_repo  # noqa: E402


def make_repo(path, *args, **kwargs):
    path.mkdir(parents=True, exist_ok=True)
    return _make_repo(path, *args, **kwargs)

OLD = "\n### Added\n- Old addition.\n\n### Fixed\n- Old fix.\n"
FILES = {
    "12-b-thing.md": "### Added\n- File addition B,\n  over two lines.\n",
    # issue 3 sorts before issue 12 by number but after it by name: the Added section both files share shows the order
    "3-a-thing.md": "### Added\n- File addition A.\n\n### Changed\n- File change A.\n\n### Deprecated\n- File deprecation A.\n",
}
# The same entries written the old way: sections in Keep a Changelog order, the old entries first, then the files by issue.
ALL_OLD = ("\n### Added\n- Old addition.\n- File addition A.\n- File addition B,\n  over two lines.\n\n### Changed\n- File change A.\n\n"
           "### Deprecated\n- File deprecation A.\n\n### Fixed\n- Old fix.\n")


def write_entries(root, name, files=FILES):
    base = ce.folder(root, name)
    base.mkdir(parents=True, exist_ok=True)
    for file, text in files.items():
        (base / file).write_text(text, encoding="utf-8")


def outputs(repo):
    cl = (repo / "changelogs" / "aec_x.md").read_bytes().decode("utf-8")
    section = rn.section(cl.replace("\r\n", "\n"), "1.1.0")
    notes = rn.render("aec_x", "1.1.0", "1.0.0", section, [("#7", "A change")], "o/r")
    return cl, (repo / "CHANGELOG.md").read_text(encoding="utf-8"), (repo / "AGENTS.md").read_text(encoding="utf-8"), notes


@pytest.mark.parametrize("crlf", [False, True])
def test_dry_run_entry_files_and_old_entries_cut_as_if_all_were_written_the_old_way(tmp_path, crlf):
    mixed = make_repo(tmp_path / "mixed", ":B a owl:Class .\n", OLD, crlf=crlf)
    write_entries(mixed, "aec_x")
    old = make_repo(tmp_path / "old", ":B a owl:Class .\n", ALL_OLD, crlf=crlf)

    (pm,), (po,) = pr.plan(mixed), pr.plan(old)
    assert pm == po and not pm["changelog_empty"]
    assert pr.body([pm], mixed) == pr.body([po], old)  # the Release PR shows the same changelog

    pr.apply_plan(mixed, [pm], "2026-12-12")
    pr.apply_plan(old, [po], "2026-12-12")
    assert outputs(mixed) == outputs(old)
    # the old entry first, then the files by issue number: 3 before 12, although "12-…" sorts before "3-…" by name
    assert "- Old addition.\n- File addition A.\n- File addition B," in outputs(mixed)[0].replace("\r\n", "\n")
    assert not ce.folder(mixed, "aec_x").exists()  # collected files are deleted
    assert pr.plan(mixed) == []


def test_entry_files_alone_fill_an_empty_unreleased_section(tmp_path):
    files_only = make_repo(tmp_path / "files", ":B a owl:Class .\n")
    write_entries(files_only, "aec_x", {"5-x.md": "### Added\n- Only a file.\n"})
    old = make_repo(tmp_path / "old", ":B a owl:Class .\n", "\n### Added\n- Only a file.\n")
    (e,) = pr.plan(files_only)
    assert not e["changelog_empty"]
    pr.apply_plan(files_only, [e], "2026-12-12")
    pr.apply_plan(old, pr.plan(old), "2026-12-12")
    assert outputs(files_only) == outputs(old)


def test_no_entry_and_no_file_keeps_the_release_pr_a_draft(tmp_path):
    repo = make_repo(tmp_path, ":B a owl:Class .\n")
    (e,) = pr.plan(repo)
    assert e["changelog_empty"]
    assert "No `[Unreleased]` changelog entry for: `aec_x`" in pr.body([e], repo)
    write_entries(repo, "aec_y", {"5-x.md": "### Added\n- Another module's entry.\n"})  # not this module's
    assert pr.plan(repo)[0]["changelog_empty"]


def test_without_entry_files_the_cut_is_unchanged(tmp_path):
    text = make_repo(tmp_path, entry=OLD).joinpath("changelogs", "aec_x.md").read_text(encoding="utf-8")
    assert ce.fold(text, pr.UNRELEASED_RE, pr.NEXT_HEADING_RE, []) == text


def test_an_unreadable_entry_file_stops_the_cut(tmp_path):
    repo = make_repo(tmp_path, ":B a owl:Class .\n")
    write_entries(repo, "aec_x", {"5-x.md": "- A bullet with no section.\n"})
    with pytest.raises(ValueError, match="5-x.md: the file must start with a section heading"):
        pr.plan(repo)


@pytest.mark.parametrize("text, error", [
    ("- no heading\n", "must start with a section heading"),
    ("### Improved\n- x\n", "not a section"),
    ("### Added\n\n", "nothing under"),
    ("", "no section heading"),
])
def test_parse_rejects_what_the_cut_cannot_read(text, error):
    with pytest.raises(ValueError, match=error):
        ce.parse(text)


def test_problems_name_the_wrong_folder_name_and_content(tmp_path):
    write_entries(tmp_path, "aec_x", {"5-ok.md": "### Fixed\n- x\n", "Bad Name.md": "### Fixed\n- x\n", "6-empty.md": "### Fixed\n"})
    write_entries(tmp_path, "aec_gone", {"7-x.md": "### Added\n- x\n"})
    write_entries(tmp_path, "checks", {"8-x.md": "### Added\n- x\n"})
    found = ce.problems(tmp_path, {"aec_x"})
    assert len(found) == 3, found
    assert any("Bad Name.md" in f for f in found) and any("6-empty.md" in f for f in found)
    assert any("aec_gone/: not a module" in f for f in found)


def test_the_repository_entry_files_are_well_formed():
    known = {p.stem for p in (ROOT / "src").glob("*.ttl")}
    assert ce.problems(ROOT, known) == []


# --- the readers: an entry file is a changelog change ---------------------------------------------------------------

def test_an_entry_file_counts_as_a_changelog_change(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "aec_x.ttl").write_text("", encoding="utf-8")
    assert vo.missing_changelog_modules(["src/aec_x.ttl"], tmp_path) == ["aec_x"]
    assert vo.missing_changelog_modules(["src/aec_x.ttl", "changelogs/aec_x.md"], tmp_path) == []
    assert vo.missing_changelog_modules(["src/aec_x.ttl", "changelogs/unreleased/aec_x/431-x.md"], tmp_path) == []
    assert vo.missing_changelog_modules(["src/aec_x.ttl", "changelogs/unreleased/aec_y/431-x.md"], tmp_path) == ["aec_x"]


# --- the checks: cut by hand, with the same collection ---------------------------------------------------------------

CHECKS_LOG = "# Changelog — checks\n\nFormat: Keep a Changelog.\n\n## [Unreleased]\n{entry}\n## [1.0.0] — 2026-10-29\n\n### Added\n- First.\n"


def checks_repo(path, entry):
    (path / "changelogs").mkdir(parents=True)
    (path / "changelogs" / "checks.md").write_text(CHECKS_LOG.format(entry=entry), encoding="utf-8")
    return path


def hand_cut(text, version, day):
    """The procedure before #431: the `## [Unreleased]` heading followed by the dated heading of the release."""
    return text.replace("## [Unreleased]\n\n", f"## [Unreleased]\n\n## [{version}] — {day}\n\n", 1)


def test_dry_run_the_checks_cut_collects_as_the_hand_cut_did(tmp_path):
    mixed = checks_repo(tmp_path / "mixed", OLD)
    write_entries(mixed, "checks")
    old = checks_repo(tmp_path / "old", ALL_OLD)

    pr.cut_checks(mixed, "1.1.0", "2026-12-12")
    expected = hand_cut((old / "changelogs" / "checks.md").read_text(encoding="utf-8"), "1.1.0", "2026-12-12")
    assert (mixed / "changelogs" / "checks.md").read_text(encoding="utf-8") == expected
    (old / "changelogs" / "checks.md").write_text(expected, encoding="utf-8")
    assert export_checks.release_notes("1.1.0", mixed) == export_checks.release_notes("1.1.0", old)
    assert export_checks.changelog_section("1.1.0", mixed) == ALL_OLD.strip()
    assert not ce.folder(mixed, "checks").exists()
    assert export_checks.released_version(mixed) == "1.1.0"


def test_the_checks_cut_refuses_an_empty_release_and_a_known_version(tmp_path):
    repo = checks_repo(tmp_path, "")
    with pytest.raises(ValueError, match="nothing unreleased"):
        pr.cut_checks(repo, "1.1.0", "2026-12-12")
    write_entries(repo, "checks", {"9-x.md": "### Fixed\n- x\n"})
    with pytest.raises(ValueError, match="already has a section"):
        pr.cut_checks(repo, "1.0.0", "2026-12-12")
    pr.cut_checks(repo, "1.0.1", "2026-12-12")
    assert export_checks.changelog_section("1.0.1", repo) == "### Fixed\n- x"
