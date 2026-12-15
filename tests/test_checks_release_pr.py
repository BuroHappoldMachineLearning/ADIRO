"""The Release PR of the checks (#453): the bump read from the entries, the draft rule, the cut and the workflow."""
import json
import re
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
yaml = pytest.importorskip("yaml")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import prepare_release as pr  # noqa: E402
from test_prepare_release import ENTRY, make_repo  # noqa: E402

WORKFLOW = ROOT / ".github" / "workflows" / "checks-release-pr.yml"
CHECKS_CHANGELOG = """# Changelog — checks

## [Unreleased]
{unreleased}
## [2.0.0] — 2026-12-10

### Added
- Two.

## [1.0.0] — 2026-10-29

### Added
- One.
"""


def checks_repo(tmp_path, unreleased="", entries=None, module_pending=False, exported=("1.0.0", "2.0.0")):
    """A repository with one module (released, or with a pending change) and the checks."""
    tmp_path.mkdir(parents=True, exist_ok=True)
    repo =make_repo(tmp_path, ":B a owl:Class .\n" if module_pending else "", ENTRY if module_pending else "")
    (repo / "changelogs" / "checks.md").write_text(CHECKS_CHANGELOG.format(unreleased=unreleased), encoding="utf-8")
    for name, text in (entries or {}).items():
        folder = repo / "changelogs" / "unreleased" / "checks"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")
    for version in exported:
        (repo / "versions" / "checks" / version).mkdir(parents=True)
        (repo / "versions" / "checks" / version / "manifest.json").write_text("{}", encoding="utf-8")
    return repo


def set_overrides(repo, overrides):
    (repo / "config").mkdir(exist_ok=True)
    (repo / "config" / "release_overrides.json").write_text(json.dumps(overrides), encoding="utf-8")


ADDED = "### Added\n- **A new query** ([#1](https://example.org/1)). New, so nothing that passed fails.\n"
BREAKING = "### Changed\n- **BREAKING: a query answers differently** ([#2](https://example.org/2)).\n"
CHANGED = "### Changed\n- **A message reads better** ([#3](https://example.org/3)).\n"


# --- the bump ---------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("pending, bump", [
    (ADDED + "\n" + BREAKING, "major"),
    ("### Added\n- **BREAKING: a shape at sh:Violation** (x).\n", "major"),  # BREAKING wins under any section
    (ADDED + "\n" + CHANGED, "minor"),
    (CHANGED, "patch"),
    ("### Fixed\n- A typo.\n", "patch"),
    ("### Changed\n- Says **MAJOR** in prose only.\n", "patch"),  # the marker, not the word, decides
])
def test_the_bump_is_read_from_the_entries(pending, bump):
    assert pr.checks_bump(pending) == bump


def test_the_next_version_counts_from_the_newest_dated_release(tmp_path):
    repo = checks_repo(tmp_path, entries={"2-q.md": BREAKING, "1-a.md": ADDED})
    e = pr.checks_plan(repo)
    assert (e["released"], e["bump"], e["next"], e["held"], e["draft"]) == ("2.0.0", "major", "3.0.0", False, False)
    repo2 = checks_repo(tmp_path / "b", unreleased="\n" + ADDED)  # an entry written in [Unreleased] counts too
    assert pr.checks_plan(repo2)["next"] == "2.1.0"
    repo3 = checks_repo(tmp_path / "c", entries={"3-m.md": CHANGED})
    assert pr.checks_plan(repo3)["next"] == "2.0.1"


def test_nothing_pending_gives_no_plan(tmp_path):
    assert pr.checks_plan(checks_repo(tmp_path)) is None


def test_an_override_raises_the_bump_never_lowers_it_and_hold_holds(tmp_path):
    repo = checks_repo(tmp_path, entries={"1-a.md": ADDED})
    set_overrides(repo, {"checks": "major"})
    e = pr.checks_plan(repo)
    assert (e["next"], e["bump"], e["override"]) == ("3.0.0", "major", "raised from MINOR")
    assert "(MINOR) — **raised to MAJOR**" in pr.checks_body(e, repo)
    set_overrides(repo, {"checks": "patch"})
    e = pr.checks_plan(repo)
    assert e["next"] == "2.1.0" and "no effect" in e["override"]
    set_overrides(repo, {"checks": "hold"})
    assert pr.checks_plan(repo)["held"] is True
    set_overrides(repo, {"checks": "bogus"})
    with pytest.raises(ValueError, match="release_overrides.json"):
        pr.checks_plan(repo)


def test_the_modules_plan_ignores_the_checks_override(tmp_path):
    repo = checks_repo(tmp_path, module_pending=True)
    set_overrides(repo, {"checks": "major"})
    (e,) = pr.plan(repo)
    assert e["module"] == "aec_x" and e["next"] == "1.1.0"
    set_overrides(repo, {"aec_nope": "major"})
    with pytest.raises(ValueError, match="not a module"):
        pr.plan(repo)


def test_an_invalid_override_leaves_the_repository_unchanged(tmp_path):
    repo = checks_repo(tmp_path, entries={"1-a.md": ADDED})
    set_overrides(repo, {"checks": "bogus"})
    before = {p: p.read_bytes() for p in repo.rglob("*") if p.is_file()}
    with pytest.raises(ValueError, match="release_overrides.json"):
        pr.cut_checks(repo, "2.1.0", "2026-12-14")
    assert {p: p.read_bytes() for p in repo.rglob("*") if p.is_file()} == before


def test_the_cut_consumes_a_bump_override_and_keeps_a_hold(tmp_path):
    repo = checks_repo(tmp_path, entries={"1-a.md": ADDED})
    set_overrides(repo, {"checks": "major", "aec_x": "hold"})
    pr.cut_checks(repo, "3.0.0", "2026-12-14")
    assert json.loads((repo / "config" / "release_overrides.json").read_text(encoding="utf-8")) == {"aec_x": "hold"}
    assert "## [3.0.0] — 2026-12-14" in (repo / "changelogs" / "checks.md").read_text(encoding="utf-8")
    assert pr.checks_plan(repo) is None


# --- the draft rule ---------------------------------------------------------------------------------------------------

def test_a_draft_while_a_module_release_is_pending_or_being_published():
    draft, why = pr.checks_draft([{"module": "adiro_drawing_metadata"}], [], False)
    assert draft and "`adiro_drawing_metadata`" in why and "release/next" in why
    assert pr.checks_draft([], [], True)[0], "an open release/next alone makes it a draft"
    draft, why = pr.checks_draft([], ["adiro_geometry-v3.1.3"], False)
    assert draft and "`adiro_geometry-v3.1.3`" in why
    assert pr.checks_draft([], [], False) == (False, "")
    draft, why = pr.checks_draft([{"module": "adiro_geometry", "held": True}], [], False)
    assert draft and why.startswith("a release of the modules is held (`adiro_geometry`)")


def test_the_plan_is_a_draft_while_a_module_with_pending_changes_is_held(tmp_path):
    repo = checks_repo(tmp_path, entries={"1-a.md": ADDED}, module_pending=True)
    set_overrides(repo, {"aec_x": "hold"})
    assert pr.plan(repo) == []
    e = pr.checks_plan(repo)
    assert e["draft"] and "is held (`aec_x`)" in e["draft_reason"]


def test_the_plan_is_a_draft_while_a_module_has_a_release_pending(tmp_path):
    repo = checks_repo(tmp_path, entries={"1-a.md": ADDED}, module_pending=True)
    e = pr.checks_plan(repo)
    assert e["draft"] and "`aec_x`" in e["draft_reason"]
    body = pr.checks_body(e, repo)
    assert "[!IMPORTANT]" in body and "testedWithModules" in body and "moduleFiles" in body
    assert pr.checks_plan(checks_repo(tmp_path / "b", entries={"1-a.md": ADDED}), release_next_open=True)["draft"]


# --- completing a merged cut, the description ------------------------------------------------------------------------

def test_a_dated_release_is_completed_until_its_export_lands(tmp_path):
    repo = checks_repo(tmp_path, entries={"1-a.md": ADDED})
    assert pr.checks_to_complete(repo) == []
    pr.cut_checks(repo, "2.1.0", "2026-12-14")
    assert pr.checks_to_complete(repo) == ["checks-v2.1.0"]
    (repo / "versions" / "checks" / "2.1.0").mkdir()
    (repo / "versions" / "checks" / "2.1.0" / "manifest.json").write_text("{}", encoding="utf-8")
    assert pr.checks_to_complete(repo) == []


def test_the_description_lists_the_entries_and_the_merged_prs(tmp_path, monkeypatch):
    repo = checks_repo(tmp_path, entries={"1-a.md": ADDED})
    e = pr.checks_plan(repo)
    calls = []
    monkeypatch.setattr(pr, "_tag_exists", lambda root, tag: tag == "checks-v2.0.0")
    changes = pr.checks_changes(repo, e, "o/r", since=lambda *a: calls.append(a) or [("#7", "feat: a query (#1)"), ("abc1234", "direct")])
    assert calls == [(repo, "o/r", "checks-v2.0.0", "HEAD", ["changelogs/checks.md", "changelogs/unreleased/checks"])]
    body = pr.checks_body(e, repo, changes, "o/r")
    assert body.startswith(pr.CHECKS_MARKER) and "**2.1.0**" in body and "A new query" in body
    assert "- [#7](https://github.com/o/r/pull/7) feat: a query (#1)" in body and "- `abc1234` direct" in body
    assert "[!IMPORTANT]" not in body
    monkeypatch.setattr(pr, "_tag_exists", lambda root, tag: False)
    assert pr.checks_changes(repo, e, "o/r", since=lambda *a: 1 / 0) is None


# --- the workflow -----------------------------------------------------------------------------------------------------

def workflow():
    return yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))


def test_the_workflow_runs_after_every_push_to_main_and_acts_as_the_bot():
    wf = workflow()
    on = wf.get("on", wf.get(True))  # PyYAML reads the key `on` as True
    # every push, not only one that changes the checks' entries: the merge of the modules' Release PR makes it ready
    assert on["push"] == {"branches": ["main"]} and "workflow_dispatch" in on
    assert wf["env"]["RELEASE_BRANCH"] == pr.CHECKS_BRANCH and wf["env"]["MODULES_RELEASE_BRANCH"] == pr.RELEASE_NEXT
    assert wf["concurrency"]["group"] != "release-pr", "a queue of its own: the two workflows never cancel each other's runs"
    for name, job in wf["jobs"].items():
        assert "default_branch" in job["if"], name
        assert job["steps"][0]["uses"].startswith("actions/create-github-app-token"), name
        for step in job["steps"]:
            token = step.get("env", {}).get("GH_TOKEN")
            assert token in (None, "${{ steps.app-token.outputs.token }}"), (name, step.get("name"))
    text = WORKFLOW.read_text(encoding="utf-8")
    assert "prepare_release.py checks --version" in text and "checks-plan --json" in text and "checks-body" in text


def test_the_workflow_stages_every_file_the_cut_changes(tmp_path):
    staged = re.search(r"git add -A ([^\r\n]+)", WORKFLOW.read_text(encoding="utf-8")).group(1).split()
    repo = checks_repo(tmp_path, unreleased="\n" + CHANGED, entries={"1-a.md": ADDED})
    set_overrides(repo, {"checks": "major"})
    before = {p.relative_to(repo).as_posix() for p in repo.rglob("*") if p.is_file()}
    snapshot = {p: (repo / p).read_bytes() for p in before}
    pr.cut_checks(repo, "3.0.0", "2026-12-14")
    after = {p.relative_to(repo).as_posix() for p in repo.rglob("*") if p.is_file()}
    changed = (before ^ after) | {p for p in before & after if (repo / p).read_bytes() != snapshot[p]}
    assert {"changelogs/checks.md", "changelogs/unreleased/checks/1-a.md", "config/release_overrides.json"} <= changed
    unstaged = sorted(p for p in changed if not any(p == s or p.startswith(s.rstrip("/") + "/") for s in staged))
    assert not unstaged, f"the cut changes {unstaged} but checks-release-pr.yml does not stage them"


def test_a_release_of_the_checks_waits_after_the_newest_release_and_names_the_cut():
    """#275: Zenodo lost Releases published close together, a module's and the checks' included."""
    text = WORKFLOW.read_text(encoding="utf-8")
    step = text.split("- name: Complete merged release cuts of the checks")[1].split("- name:")[0]
    assert int(re.search(r"RELEASE_SPACING_SECONDS: (\d+)", step).group(1)) >= 60
    create = step.index('gh release create "$tag" --target "$cut"')
    wait = step.index('python3 scripts/release_spacing.py --seconds "$RELEASE_SPACING_SECONDS"')
    assert wait < create
    assert step.index("export_checks.py --notes") < create and "--notes-file release-notes.md" in step
    assert step.index("re-dispatching backup-version.yml") < wait, "no wait for a Release that exists"
    assert "GITHUB_SHA" not in step, "the tag names the cut, not the commit the run started from"


def test_the_publishing_jobs_of_both_release_workflows_share_one_queue():
    """#453: a Release of the checks is never published while one of a module is, so the spacing is measured under a lock."""
    modules = yaml.safe_load((ROOT / ".github" / "workflows" / "release-pr.yml").read_text(encoding="utf-8"))
    for wf in (workflow(), modules):
        assert wf["jobs"]["tag"]["concurrency"] == {"group": "release-publish", "cancel-in-progress": False}, wf["name"]
        assert wf["concurrency"]["group"] != "release-publish", "only the publishing job, not the whole run"


@pytest.mark.parametrize("published, now, wait", [
    ([], "2026-12-14T10:00:00Z", 0),
    (["2026-12-14T09:58:00Z"], "2026-12-14T10:00:00Z", 0),
    (["2026-12-14T09:59:30Z", "2026-12-14T09:00:00Z"], "2026-12-14T10:00:00Z", 60),  # the newest counts
    (["2026-12-14T09:00:00Z", "2026-12-14T10:00:00Z", None], "2026-12-14T10:00:00Z", 90),
])
def test_the_spacing_is_measured_from_the_newest_release(published, now, wait):
    import release_spacing
    from datetime import datetime
    assert release_spacing.seconds_to_wait(published, datetime.fromisoformat(now.replace("Z", "+00:00")), 90) == wait


def git(repo, *args):
    import subprocess
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "commit.gpgsign=false",
                           *args], cwd=repo, check=True, capture_output=True, text=True).stdout.strip()


def test_the_tag_names_the_merge_of_the_cut_not_a_later_change(tmp_path):
    """A run that publishes after a later change to the checks still tags the reviewed cut."""
    repo = checks_repo(tmp_path, entries={"1-a.md": ADDED})
    git(repo, "init", "-q", "-b", "main")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "base")
    git(repo, "checkout", "-q", "-b", pr.CHECKS_BRANCH)
    pr.cut_checks(repo, "2.1.0", "2026-12-14")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "release: checks 2.1.0")
    git(repo, "checkout", "-q", "main")
    git(repo, "merge", "-q", "--no-ff", "-m", "Merge the cut", pr.CHECKS_BRANCH)
    merge = git(repo, "rev-parse", "HEAD")
    (repo / "changelogs" / "unreleased" / "checks").mkdir(parents=True, exist_ok=True)
    (repo / "changelogs" / "unreleased" / "checks" / "2-b.md").write_text(BREAKING, encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "a later change of the checks")
    assert pr.checks_to_complete(repo) == ["checks-v2.1.0"]
    assert pr.cut_commit(repo, "2.1.0") == merge != git(repo, "rev-parse", "HEAD")
    assert pr.cut_commit(repo, "9.9.9") is None


def test_a_module_snapshot_dispatches_the_workflow():
    """The snapshot push is [skip actions], so without a dispatch the PR would stay a draft until an unrelated push."""
    backup = yaml.safe_load((ROOT / ".github" / "workflows" / "backup-version.yml").read_text(encoding="utf-8"))
    steps = backup["jobs"]["backup-version"]["steps"]
    names = [s.get("name") for s in steps]
    step = next(s for s in steps if "checks-release-pr.yml" in str(s.get("run", "")))
    assert step["run"].startswith("gh workflow run checks-release-pr.yml") and "default_branch" in step["run"]
    assert step["env"]["GH_TOKEN"] == "${{ steps.app-token.outputs.token }}"
    assert step["if"] == "steps.parse.outputs.module != 'checks'"
    assert names.index(step["name"]) > names.index("Commit and push snapshot")


def test_the_workflow_is_watched_and_its_branch_is_treated_as_the_bots():
    alert = (ROOT / ".github" / "workflows" / "alert-on-failure.yml").read_text(encoding="utf-8")
    assert f"- {workflow()['name']}" in alert and f'"{workflow()["name"]}")' in alert
    import pr_guidance
    import worklog_conflicts
    assert pr.CHECKS_BRANCH in pr_guidance.RELEASE_BRANCHES and pr.CHECKS_BRANCH in worklog_conflicts.RELEASE_BRANCHES
    assert worklog_conflicts.comment({"status": worklog_conflicts.OTHER, "branch": pr.CHECKS_BRANCH, "files": ["x"]}) == ""


def test_the_body_gives_the_bump_of_the_entries_and_what_raised_it():
    """#473: an override that raises the bump is not described by the reason of the raised level."""
    e = {"released": "3.0.0", "next": "3.1.0", "bump": "minor", "override": "raised from PATCH", "draft": False}
    body = pr.checks_body(e, changes=[])
    row = next(line for line in body.splitlines() if line.startswith("| 3.0.0 |"))
    assert "no entry added or marked **BREAKING:** (PATCH)" in row and "raised to MINOR" in row
    assert "under `### Added`" not in row
    before = body[body.index("### Before merging"):body.index("### What merging does")]
    assert "data-validation" in before and len(before.splitlines()) <= 4, "short, and links the rule rather than restating it"
