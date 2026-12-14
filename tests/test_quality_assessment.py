"""The OOPS! and FOOPS! assessment (#370, #372): parsing each tool's output, triage, the results page and the workflow."""
import http.client
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import quality_assessment as qa  # noqa: E402

DATA = ROOT / "tests" / "data" / "quality"
WORKFLOW = ROOT / ".github" / "workflows" / "quality-assessment.yml"


def sample_results():
    return {"assessed_on": "2026-12-08", "tools": {"foops": {"version": qa.FOOPS_VERSION}, "oops": {"commit": qa.OOPS_COMMIT}},
            "modules": {"adiro_geometry": {"version": "3.1.2", "iri": "https://w3id.org/adiro/adiro_geometry",
                                           "foops": qa.parse_foops(json.loads((DATA / "foops_sample.json").read_text(encoding="utf-8"))),
                                           "oops": qa.parse_oops((DATA / "oops_sample.ttl").read_text(encoding="utf-8"))}},
            "suite": {"oops": {"status": "not-assessed", "reason": "OOPS! did not run: TimeoutExpired"}}}


# --- parsing ------------------------------------------------------------------------------------------------------------

def test_foops_keeps_the_score_and_every_check_that_did_not_pass():
    foops = qa.parse_foops(json.loads((DATA / "foops_sample.json").read_text(encoding="utf-8")))
    assert foops["status"] == "assessed" and foops["checks_run"] == 4
    assert [c["check"] for c in foops["failed"]] == ["FIND3", "OM2"]
    assert all(c["principle"] and c["explanation"] for c in foops["failed"])
    assert foops["score"] == pytest.approx(0.8055556)


def test_oops_gives_each_pitfall_its_code_importance_and_elements_most_severe_first():
    oops = qa.parse_oops((DATA / "oops_sample.ttl").read_text(encoding="utf-8"))
    assert [p["check"] for p in oops["pitfalls"]] == ["P31", "P10", "P11"]
    p11 = oops["pitfalls"][2]
    assert p11["importance"] == "IMPORTANT" and p11["count"] == 2
    assert p11["elements"] == ["https://w3id.org/adiro/adiro_geometry#hasBoundingBox",
                               "https://w3id.org/adiro/adiro_geometry#inCoordinateFrame"]


def test_a_pitfall_about_a_group_says_its_members_are_not_listed():
    """For P30 and P31 the command line names only an opaque group IRI; it must not appear as if it were a term."""
    by_check = {f["check"]: f for f in qa.findings(sample_results())}
    assert "not list their members" in by_check["P31"]["detail"]
    assert "oops.linkeddata.es/data" not in by_check["P31"]["detail"]
    assert "hasBoundingBox" in by_check["P11"]["detail"]


# --- a tool that fails records "not assessed" ------------------------------------------------------------------------------

@pytest.mark.parametrize("error", [http.client.RemoteDisconnected("closed"), ConnectionResetError("reset"),
                                   http.client.IncompleteRead(b""), TimeoutError("slow")])
def test_a_foops_server_that_drops_the_request_is_recorded_as_not_assessed(monkeypatch, error):
    def fail(*args, **kwargs):
        raise error
    monkeypatch.setattr(qa.urllib.request, "urlopen", fail)
    result = qa.run_foops("https://w3id.org/adiro/adiro_geometry", "http://localhost:1")
    assert result["status"] == "not-assessed" and type(error).__name__ in result["reason"]


def test_a_malformed_oops_output_is_recorded_as_not_assessed(monkeypatch):
    def fake_run(command, cwd, **kwargs):
        (Path(cwd) / "tstOut.model.ttl").write_text("this is @not turtle .", encoding="utf-8")
        return subprocess.CompletedProcess(command, 0, "", "")
    monkeypatch.setattr(qa, "oops_classpath", lambda oops_dir: "unused")
    monkeypatch.setattr(qa.subprocess, "run", fake_run)
    result = qa.run_oops(qa.Graph(), "unused")
    assert result["status"] == "not-assessed" and result["reason"].startswith("OOPS! did not run:")


def test_a_release_is_assessed_once_even_before_its_results_are_merged():
    modules = [{"module": "adiro_geometry", "version": "3.2.0"}]
    on_main = {"modules": {"adiro_geometry": {"version": "3.1.2"}}}
    pending = {"modules": {"adiro_geometry": {"version": "3.2.0"}}}
    assert qa.is_stale(modules, [on_main])
    assert not qa.is_stale(modules, [on_main, pending])
    assert qa.is_stale(modules, [on_main, on_main])


# --- findings, triage and the page ----------------------------------------------------------------------------------------

def test_each_finding_has_a_key_by_tool_check_and_module():
    keys = {f["key"] for f in qa.findings(sample_results())}
    assert keys == {"foops:FIND3:adiro_geometry", "foops:OM2:adiro_geometry", "oops:P31:adiro_geometry",
                    "oops:P10:adiro_geometry", "oops:P11:adiro_geometry"}


def test_a_wildcard_triage_covers_the_check_in_every_module_and_a_specific_one_wins():
    triage = {"oops:P10:*": {"key": "oops:P10:*", "decision": "intentional", "reason": "everywhere", "link": ""},
              "oops:P11:adiro_geometry": {"key": "oops:P11:adiro_geometry", "decision": "not-applicable", "reason": "here", "link": ""},
              "oops:P11:*": {"key": "oops:P11:*", "decision": "fix", "reason": "elsewhere", "link": ""}}
    by_check = {f["check"]: f for f in qa.findings(sample_results())}
    assert qa.triage_of(by_check["P10"], triage)["reason"] == "everywhere"
    assert qa.triage_of(by_check["P11"], triage)["reason"] == "here"
    assert {f["check"] for f in qa.untriaged(sample_results(), triage)} == {"FIND3", "OM2", "P31"}


def test_the_page_marks_untriaged_findings_and_what_was_not_assessed():
    page = qa.render_page(sample_results(), {})
    assert "5 findings, 5 untriaged." in page
    assert page.count("**untriaged**") == 5
    assert "merged suite, OOPS: OOPS! did not run: TimeoutExpired" in page
    assert page.startswith("<!-- Generated by scripts/quality_assessment.py")


def test_the_issue_body_lists_each_untriaged_finding_by_key():
    body = qa.render_untriaged(qa.untriaged(sample_results(), {}))
    for key in ("foops:FIND3:adiro_geometry", "oops:P31:adiro_geometry"):
        assert f"`{key}`" in body


# --- the committed triage, results and page -------------------------------------------------------------------------------

def test_every_triage_entry_is_well_formed_and_links_what_it_says():
    entries = json.loads((ROOT / qa.TRIAGE).read_text(encoding="utf-8"))["triage"]
    keys = [e["key"] for e in entries]
    assert len(keys) == len(set(keys)), "a key is triaged twice"
    for entry in entries:
        assert re.fullmatch(r"(oops|foops):[A-Za-z0-9_\-]+:(\*|suite|adiro_[a-z_]+)", entry["key"]), entry["key"]
        assert entry["decision"] in qa.DECISIONS, entry
        assert entry["reason"].strip(), entry
        link = entry.get("link", "")
        if entry["decision"] == "fix":
            # Its issue, or the Discussion deciding the fix while it is still open (an issue follows the decision).
            assert re.fullmatch(r"https://github\.com/BuroHappoldMachineLearning/ADIRO/(issues|discussions)/\d+", link), entry
        if link and not link.startswith("http"):
            assert (ROOT / link.split("#")[0]).exists(), f"{entry['key']}: {link} does not exist"


def test_the_results_name_the_pinned_tools():
    results = json.loads((ROOT / qa.RESULTS).read_text(encoding="utf-8"))
    assert results["tools"] == {"foops": {"version": qa.FOOPS_VERSION}, "oops": {"commit": qa.OOPS_COMMIT}}


def test_the_page_is_the_one_the_results_and_the_triage_give():
    """The page is generated: after a change to the triage file, run `uv run python scripts/quality_assessment.py report`."""
    results = json.loads((ROOT / qa.RESULTS).read_text(encoding="utf-8"))
    expected = qa.render_page(results, qa.load_triage(ROOT / qa.TRIAGE))
    assert (ROOT / qa.PAGE).read_text(encoding="utf-8") == expected


# --- the workflow -------------------------------------------------------------------------------------------------------

def test_the_workflow_never_runs_on_a_pull_request_and_pins_the_script_tools():
    text = WORKFLOW.read_text(encoding="utf-8")
    on = text[text.index("\non:"):text.index("\npermissions:")]
    assert "pull_request" not in on
    assert f'FOOPS_VERSION: "{qa.FOOPS_VERSION}"' in text
    assert f"OOPS_COMMIT: {qa.OOPS_COMMIT}" in text
    assert re.search(r"FOOPS_SHA256: [0-9a-f]{64}", text)
    assert "sha256sum -c" in text


def test_a_failed_oops_build_does_not_fail_the_run_and_the_bot_writes_the_pr_and_the_issue():
    text = WORKFLOW.read_text(encoding="utf-8")
    build = text[text.index("- name: Build OOPS!"):text.index("- name: Assess")]
    assert "continue-on-error: true" in build
    for step in ("- name: Open or update the results pull request", "- name: Track untriaged findings in one issue"):
        body = text[text.index(step):]
        body = body[:body.find("\n      - name:", 1) if body.find("\n      - name:", 1) > 0 else len(body)]
        assert "steps.app-token.outputs.token" in body and "github.token" not in body, step


def test_the_push_uses_the_bot_token_and_never_overwrites_someone_elses_commits():
    text = WORKFLOW.read_text(encoding="utf-8")
    checkout = text[text.index("- name: Checkout main"):text.index("- name: Set up uv")]
    # A stored GITHUB_TOKEN (read-only here) would be sent before the bot token in the push URL.
    assert "persist-credentials: false" in checkout and "fetch-depth: 0" in checkout
    step = text[text.index("- name: Open or update the results pull request"):text.index("- name: Track untriaged")]
    assert "--force-with-lease" in step and "git push --force " not in step
    assert "--no-merges --format=%an" in step and "gh pr comment" in step
    assert "x-access-token:[^@]*@#***@#g" in step
    gate = text[text.index("- name: Decide whether to assess"):text.index("- name: Set up Java")]
    assert "stale --also" in gate


def test_java_is_set_up_without_a_dependency_cache():
    """setup-java's cache needs a build file in the checkout; ADIRO has none, so a cache fails every run that assesses
    (#406). The earlier runs passed only because no release was new and the step was skipped."""
    text = WORKFLOW.read_text(encoding="utf-8")
    step = text[text.index("- name: Set up Java"):text.index("- name: Start FOOPS!")]
    assert not re.search(r"^\s+cache:", step, re.M)


def test_a_held_branch_skips_the_tools_after_a_deploy_and_is_commented_on_once():
    """While someone's commit holds quality/next, a deploy runs no tool, and the push step does not repeat its comment."""
    text = WORKFLOW.read_text(encoding="utf-8")
    assert "\n  BOT: adiro-bot[bot]" in text, "one bot name, shared by the gate and the push step"
    gate = text[text.index("- name: Decide whether to assess"):text.index("- name: Set up Java")]
    assert 'grep -vxF "$BOT"' in gate and "run=false" in gate
    step = text[text.index("- name: Open or update the results pull request"):text.index("- name: Track untriaged")]
    assert ".comments[-1].body" in step and '"The quality assessment of "*"was not pushed to"*' in step


# --- after the last snapshot of a release, and merging a clean result (#455) -------------------------------------------

BACKUP = ROOT / ".github" / "workflows" / "backup-version.yml"
MODULE_TTL = """@prefix owl: <http://www.w3.org/2002/07/owl#> .
<https://w3id.org/adiro/adiro_{name}> a owl:Ontology ;
    owl:versionIRI <https://w3id.org/adiro/adiro_{name}/{version}> ;
    owl:versionInfo "{version}" .
"""


def make_release(root, name, version, dated=True, snapshot=True):
    """A module of a tiny repository at `version`: its release cut merged (a dated changelog heading) or not, and its
    snapshot archived or not."""
    module = f"adiro_{name}"
    for folder in ("src", "changelogs"):
        (root / folder).mkdir(exist_ok=True)
    (root / "src" / f"{module}.ttl").write_text(MODULE_TTL.format(name=name, version=version), encoding="utf-8")
    heading = f"## [{version}] — 2026-12-13" if dated else "## [Unreleased]"
    (root / "changelogs" / f"{module}.md").write_text(f"# Changelog\n\n{heading}\n\n- A change.\n", encoding="utf-8")
    if snapshot:
        snap = root / "versions" / module / version
        snap.mkdir(parents=True)
        (snap / f"{module}.ttl").write_text(MODULE_TTL.format(name=name, version=version), encoding="utf-8")


def test_the_last_snapshot_of_a_release_is_the_one_that_leaves_nothing_missing(tmp_path):
    """The Releases of a cut are published 90 s apart, and every version of the cut is released from the merge: a module
    whose tag does not exist yet is missing too, so the first snapshot does not start the assessment."""
    make_release(tmp_path, "geometry", "3.1.3")
    make_release(tmp_path, "provenance", "3.0.1", snapshot=False)
    make_release(tmp_path, "facade_discipline", "5.0.4", dated=False, snapshot=False)  # not released: not waited for
    assert qa.snapshots_missing(tmp_path) == ["adiro_provenance-v3.0.1"]
    snap = tmp_path / "versions" / "adiro_provenance" / "3.0.1"
    snap.mkdir(parents=True)
    (snap / "adiro_provenance.ttl").write_text(MODULE_TTL.format(name="provenance", version="3.0.1"), encoding="utf-8")
    assert qa.snapshots_missing(tmp_path) == []


def test_a_released_version_with_no_snapshot_fails_the_run_before_any_tool_runs(tmp_path, monkeypatch, capsys):
    make_release(tmp_path, "geometry", "3.1.3", snapshot=False)

    def no_tool(*args, **kwargs):
        raise AssertionError("no tool runs while a release is not finished")
    monkeypatch.setattr(qa, "run_foops", no_tool)
    monkeypatch.setattr(qa, "run_oops", no_tool)
    with pytest.raises(qa.SnapshotsMissing, match="adiro_geometry-v3.1.3"):
        qa.assess(tmp_path, "http://localhost:1", "unused")
    monkeypatch.setattr(qa, "ROOT", tmp_path)
    assert qa.main(["assess", "--foops-endpoint", "http://localhost:1", "--oops-dir", "unused"]) == 1
    assert "no archived snapshot yet (adiro_geometry-v3.1.3)" in capsys.readouterr().err
    assert not (tmp_path / qa.RESULTS).exists(), "nothing is recorded, so no module is written down as not assessed"


def test_a_clean_result_is_merged_by_the_bot_and_any_other_waits_and_says_why():
    clean = sample_results()
    clean["suite"]["oops"] = {"status": "assessed", "pitfalls": []}
    assert qa.merge_decision(clean, 0) == {"merge": True, "reasons": []}
    assert "merges this pull request once its checks pass" in qa.render_merge_note(qa.merge_decision(clean, 0))

    untriaged = qa.merge_decision(clean, 2)
    assert not untriaged["merge"] and "2 untriaged finding(s)" in untriaged["reasons"][0]

    partial = qa.merge_decision(sample_results(), 0)  # the merged suite was not assessed
    assert not partial["merge"]
    assert partial["reasons"] == ["Not assessed: the merged suite by OOPS! (OOPS! did not run: TimeoutExpired)."]
    note = qa.render_merge_note(partial)
    assert note.startswith("This pull request waits for a person:") and "- Not assessed: the merged suite" in note


def test_a_check_that_crashed_inside_oops_does_not_hold_a_clean_result():
    """The pinned OOPS! crashes on a few checks in every run; the page counts them, and the module is still assessed."""
    results = sample_results()
    results["suite"]["oops"] = {"status": "assessed", "pitfalls": [], "checks_crashed": 1}
    results["modules"]["adiro_geometry"]["oops"]["checks_crashed"] = 2
    assert qa.merge_decision(results, 0)["merge"]


@pytest.mark.parametrize("checks, verdict", [
    ([], "pending"),                                                              # nothing registered yet
    ([{"name": "guidance", "bucket": "skipping"}], "pending"),                    # the tests have not registered yet
    ([{"name": "tests", "bucket": "pending"}], "pending"),
    ([{"name": "tests", "bucket": "pass"}, {"name": "guidance", "bucket": "skipping"}], "passed"),
    ([{"name": "tests", "bucket": "pass"}, {"name": "reason", "bucket": "pending"}], "pending"),
    ([{"name": "tests", "bucket": "pass"}, {"name": "validate", "bucket": "fail"}], "failed"),
    ([{"name": "tests", "bucket": "cancel"}], "failed"),
    ([{"name": "tests", "bucket": "skipping"}], "failed"),                         # a skipped test checked nothing
])
def test_the_bot_merges_only_once_the_tests_have_passed_and_no_check_failed(checks, verdict):
    assert qa.checks_verdict(checks) == verdict


def test_the_assessment_starts_from_the_last_snapshot_not_from_a_deploy():
    """A deploy follows the first Release of a cut, while the other snapshots are still being committed (#451)."""
    text = WORKFLOW.read_text(encoding="utf-8")
    on = text[text.index("\non:"):text.index("\npermissions:")]
    assert "workflow_run" not in on and "schedule:" in on and "workflow_dispatch:" in on and "after_release:" in on
    gate = text[text.index("- name: Decide whether to assess"):text.index("- name: Set up Java")]
    assert "inputs.after_release" in gate and "after_release)" in gate and "stale --also" in gate
    assert text.index("- name: Wait for the docs deploy") < text.index("- name: Assess\n")

    backup = BACKUP.read_text(encoding="utf-8")
    step = backup[backup.index("- name: Assess the release once its last snapshot is in"):]
    step = step[:step.find("\n      - name:", 1) if step.find("\n      - name:", 1) > 0 else len(step)]
    assert "quality_assessment.py pending" in step and 'if [ -n "$missing" ]' in step
    assert "gh workflow run quality-assessment.yml" in step and "-f after_release=true" in step
    assert "steps.app-token.outputs.token" in step, "dispatched as the ADIRO Bot, so the alert watcher sees the run (#190)"
    assert backup.index("- name: Commit and push snapshot") < backup.index("- name: Assess the release once its last")


def test_the_bot_merges_a_clean_result_with_a_merge_commit_after_the_tests_pass():
    text = WORKFLOW.read_text(encoding="utf-8")
    step = text[text.index("- name: Open or update the results pull request"):text.index("- name: Merge a result")]
    assert "merge-decision" in step and "merge-note.md" in step and 'echo "merge=$merge"' in step
    merge = text[text.index("- name: Merge a result that needs no person"):text.index("- name: Track untriaged")]
    assert "if: steps.pr.outputs.merge == 'true'" in merge
    assert "qa retry-plan" in merge and 'if [ "$verdict" != "passed" ]' in merge
    assert "gh pr merge" in merge and "--merge --admin" in merge and "--squash" not in merge and "--rebase" not in merge
    assert "GH_TOKEN: ${{ steps.app-token.outputs.token }}" in merge
    tests = (ROOT / ".github" / "workflows" / "tests.yml").read_text(encoding="utf-8")
    assert "github.head_ref == 'quality/next'" in tests, "the Tests check runs on the bot's results branch"


def test_the_merge_is_pinned_to_the_commit_the_run_generated_and_checked():
    """A push to quality/next during the wait must not inherit this run's clean decision (review of #459)."""
    text = WORKFLOW.read_text(encoding="utf-8")
    step = text[text.index("- name: Open or update the results pull request"):text.index("- name: Merge a result")]
    assert 'echo "head=$(git rev-parse HEAD)"' in step
    merge = text[text.index("- name: Merge a result that needs no person"):text.index("- name: Track untriaged")]
    assert "HEAD_SHA: ${{ steps.pr.outputs.head }}" in merge
    assert '--merge --admin --match-head-commit "$HEAD_SHA"' in merge
    assert "commits/$HEAD_SHA/check-runs" in merge and "qa retry-plan --check-runs" in merge
    assert "gh pr checks" not in merge, "the checks of the pull request's head may be another commit's"
    assert '!= "$HEAD_SHA" ]; then leave' in merge


def test_the_checks_of_one_commit_count_its_newest_run_of_each_check():
    runs = [{"id": 1, "name": "tests", "status": "completed", "conclusion": "failure"},
            {"id": 2, "name": "tests", "status": "completed", "conclusion": "success"},   # a re-run that passed
            {"id": 3, "name": "guidance", "status": "completed", "conclusion": "skipped"},
            {"id": 4, "name": "reason", "status": "in_progress", "conclusion": None}]
    assert sorted(qa.check_runs_buckets(runs), key=lambda c: c["name"]) == [
        {"name": "guidance", "bucket": "skipping"}, {"name": "reason", "bucket": "pending"}, {"name": "tests", "bucket": "pass"}]
    assert qa.checks_verdict(qa.check_runs_buckets(runs)) == "pending"
    assert qa.checks_verdict(qa.check_runs_buckets(runs[:3])) == "passed"
    cancelled = [{"id": 5, "name": "tests", "status": "completed", "conclusion": "cancelled"}]
    assert qa.checks_verdict(qa.check_runs_buckets(cancelled)) == "failed"


def deploy(created, status="completed", conclusion="success", covers=True):
    return {"createdAt": created, "status": status, "conclusion": conclusion, "covers": covers}


@pytest.mark.parametrize("runs, verdict", [
    ([], "pending"),                                                                   # the dispatched deploy is not listed yet
    ([deploy("2026-12-13T21:00:00Z", covers=False)], "pending"),                       # only deploys from before the release
    ([deploy("2026-12-13T21:30:00Z")], "ready"),
    ([deploy("2026-12-13T21:30:00Z"), deploy("2026-12-13T21:40:00Z", "in_progress", None)], "pending"),
    ([deploy("2026-12-13T21:30:00Z", conclusion="failure")], "failed"),                 # the previous site is still up
    ([deploy("2026-12-13T21:30:00Z", conclusion="cancelled")], "failed"),
    ([deploy("2026-12-13T21:30:00Z", conclusion="failure"), deploy("2026-12-13T21:40:00Z")], "ready"),  # a later one fixed it
])
def test_foops_runs_only_after_a_successful_deploy_that_contains_the_release(runs, verdict):
    assert qa.deploy_verdict(runs) == verdict


def test_a_failed_deploy_or_a_wait_that_times_out_fails_the_run():
    text = WORKFLOW.read_text(encoding="utf-8")
    wait = text[text.index("- name: Wait for the docs deploy"):text.index("- name: Assess\n")]
    assert "deploy-verdict --release" in wait and "-- versions/" in wait and '--branch "$DEFAULT"' in wait
    assert 'failed) echo "::error::' in wait and wait.rstrip().endswith("exit 1")
    assert "::warning::" not in wait, "a timeout no longer assesses the site as it is"


# --- what a run changed, in the results pull request's description --------------------------------------------------

def changed_results():
    """sample_results() a run later: FIND3 resolved, OM2 reworded, a new P04, a better score, the suite assessed again."""
    new = sample_results()
    geometry = new["modules"]["adiro_geometry"]
    geometry["version"] = "3.1.3"
    geometry["foops"]["failed"] = [dict(c, explanation="Only the citation is missing.") if c["check"] == "OM2" else c
                                   for c in geometry["foops"]["failed"] if c["check"] != "FIND3"]
    geometry["foops"]["score"] = 0.86
    geometry["oops"]["pitfalls"].append({"check": "P04", "title": "Creating unconnected ontology elements",
                                         "importance": "MINOR", "elements": ["http://www.w3.org/2004/02/skos/core#Concept"],
                                         "count": 1})
    new["suite"]["oops"] = {"status": "assessed", "pitfalls": []}
    return new


def test_the_comparison_lists_new_resolved_and_changed_findings_by_triage_key():
    triage = {"oops:P04:*": {"key": "oops:P04:*", "decision": "intentional", "reason": "SKOS", "link": ""}}
    diff = qa.compare_results(sample_results(), changed_results(), triage)
    assert diff["baseline"]
    assert [f["key"] for f in diff["new"]] == ["oops:P04:adiro_geometry"]
    assert [f["key"] for f in diff["resolved"]] == ["foops:FIND3:adiro_geometry"]
    assert [(b["key"], a["detail"]) for b, a in diff["changed"]] == [("foops:OM2:adiro_geometry", "Only the citation is missing.")]
    assert {f["key"] for f in diff["untriaged"]} == {"foops:OM2:adiro_geometry", "oops:P31:adiro_geometry",
                                                     "oops:P10:adiro_geometry", "oops:P11:adiro_geometry"}


def test_the_comparison_reports_scores_pitfall_counts_and_what_is_assessed_again():
    diff = qa.compare_results(sample_results(), changed_results(), {})
    rows = {r["module"]: r["changes"] for r in diff["scores"]}
    assert rows["adiro_geometry"] == ["version 3.1.2 → 3.1.3", "FOOPS! score 0.81 → 0.86", "OOPS! pitfalls 1 / 2 / 0 → 1 / 2 / 1"]
    assert rows[qa.SUITE] == ["OOPS! pitfalls not assessed → 0 / 0 / 0", "OOPS! assessed again"]
    back = {r["module"]: r["changes"] for r in qa.compare_results(changed_results(), sample_results(), {})["scores"]}
    assert "OOPS! newly not assessed" in back[qa.SUITE]
    assert qa.compare_results(sample_results(), sample_results(), {})["scores"] == []


def test_with_no_results_on_main_every_finding_is_new():
    diff = qa.compare_results(None, sample_results(), {})
    assert not diff["baseline"] and len(diff["new"]) == 5 and diff["resolved"] == [] and diff["scores"] == []
    text = qa.render_comparison(diff)
    assert "no results on `main` yet" in text and "<summary>New findings (5)</summary>" in text


def test_the_untriaged_findings_are_shown_first_and_the_rest_is_collapsed():
    text = qa.render_comparison(qa.compare_results(sample_results(), changed_results(), {}))
    untriaged = text.index("**Untriaged findings (5)**")
    assert untriaged < text.index("<details>"), "what needs action is visible, before any collapsed block"
    assert "| OOPS! | P04 | `adiro_geometry` |" in text[untriaged:text.index("<details>")]
    for title in ("New findings (1)", "Resolved findings (1)", "Changed (1)", "Scores and not assessed (2)"):
        assert f"<details><summary>{title}</summary>" in text
    assert text.count("<details>") == text.count("</details>") == 4
    same = qa.render_comparison(qa.compare_results(sample_results(), sample_results(), {}))
    assert "<details>" not in same, "an empty block is left out"
    clean = qa.compare_results(sample_results(), changed_results(), {})
    assert "**Untriaged findings (0)**\n\nNone." in qa.render_comparison(dict(clean, untriaged=[]))


def test_a_huge_comparison_is_cut_with_a_note_and_its_blocks_stay_closed():
    diff = qa.compare_results(None, sample_results(), {})
    diff["new"] = diff["new"] * 400
    text = qa.render_comparison(diff, budget=5000)
    assert len(text) < 7000 and "row(s) cut to keep this description within GitHub's limit" in text
    assert text.count("<details>") == text.count("</details>")


def test_the_results_pull_request_shows_what_the_run_changed():
    text = WORKFLOW.read_text(encoding="utf-8")
    step = text[text.index("- name: Open or update the results pull request"):text.index("- name: Merge a result")]
    assert step.index("git show HEAD:docs/quality/results.json") < step.index('git checkout -B "$BRANCH"'), \
        "main's results are read before the branch is rebuilt"
    assert "quality_assessment.py compare" in step and 'cat "$RUNNER_TEMP/comparison.md"' in step


# --- how each resolved finding was resolved (#463) ----------------------------------------------------------------------

ISSUES = f"{qa.REPO_URL}/issues"


def two_modules(results):
    """`results` with a second module carrying the same findings as adiro_geometry."""
    results["modules"]["adiro_provenance"] = json.loads(json.dumps(results["modules"]["adiro_geometry"]))
    return results


def resolved_block(text):
    start = text.index("<summary>Resolved findings")
    return text[start:text.index("</details>", start)]


def test_a_resolved_finding_shows_its_triage_and_the_pull_requests_that_closed_its_issue():
    triage = {"foops:FIND3:adiro_geometry": {"key": "foops:FIND3:adiro_geometry", "decision": "fix", "reason": "r",
                                             "link": f"{ISSUES}/284"}}
    closed_by = {"284": [{"number": 400, "title": "add the headers", "mergedAt": "2026-12-01T00:00:00Z"},
                         {"number": 401, "title": "abandoned", "mergedAt": None}]}
    block = resolved_block(qa.render_comparison(qa.compare_results(sample_results(), changed_results(), triage, closed_by)))
    assert "| Tool | Check | Modules | Title | Triage | Resolved by |" in block
    row = next(line for line in block.splitlines() if line.startswith("| FOOPS! | FIND3 |"))
    assert f"| fix: [#284]({ISSUES}/284) | [#400]({qa.REPO_URL}/pull/400) |" in row
    assert "#401" not in row, "a pull request that was not merged resolved nothing"


def test_without_the_lookup_the_resolved_by_column_says_it_is_unknown():
    triage = {"foops:FIND3:adiro_geometry": {"key": "foops:FIND3:adiro_geometry", "decision": "fix", "reason": "r",
                                             "link": f"{ISSUES}/284"}}
    for closed_by in (None, {}, {"284": []}):
        block = resolved_block(qa.render_comparison(qa.compare_results(sample_results(), changed_results(), triage, closed_by)))
        assert f"| fix: [#284]({ISSUES}/284) | — |" in block
    untriaged = resolved_block(qa.render_comparison(qa.compare_results(sample_results(), changed_results(), {})))
    assert "| — | — |" in untriaged, "a finding resolved before anyone triaged it"


def test_a_wildcard_entry_groups_the_modules_it_resolved_in_one_row_and_a_specific_entry_wins():
    old, new = two_modules(sample_results()), two_modules(changed_results())
    for module in new["modules"].values():
        module["foops"]["failed"] = [c for c in module["foops"]["failed"] if c["check"] != "FIND3"]
    wildcard = {"key": "foops:FIND3:*", "decision": "intentional", "reason": "r", "link": "docs/contribute/versioning/index.md"}
    block = resolved_block(qa.render_comparison(qa.compare_results(old, new, {"foops:FIND3:*": wildcard})))
    assert "<summary>Resolved findings (2)</summary>" in block
    rows = [line for line in block.splitlines() if line.startswith("| FOOPS! | FIND3 |")]
    assert rows == [f"| FOOPS! | FIND3 | `adiro_geometry`, `adiro_provenance` | {rows[0].split(' | ')[3]} | "
                    f"intentional: [link]({qa.REPO_URL}/blob/main/docs/contribute/versioning/index.md) | — |"]
    specific = {"key": "foops:FIND3:adiro_provenance", "decision": "not-applicable", "reason": "r", "link": ""}
    groups = qa.compare_results(old, new, {"foops:FIND3:*": wildcard, specific["key"]: specific})["resolved_groups"]
    assert [(g["modules"], g["triage"]["key"]) for g in groups] == [(["adiro_geometry"], "foops:FIND3:*"),
                                                                    (["adiro_provenance"], "foops:FIND3:adiro_provenance")]


def test_the_triage_entries_no_finding_matches_are_listed_for_removal():
    entry = lambda key: {"key": key, "decision": "intentional", "reason": "r", "link": ""}  # noqa: E731
    triage = {k: entry(k) for k in ("foops:FIND3:adiro_geometry",  # resolved in this run: no longer needed
                                    "foops:OM2:adiro_geometry",    # still a finding
                                    "oops:P11:*",                  # a wildcard that still matches
                                    "oops:P99:*",                  # a wildcard that matches nothing
                                    "oops:P11:adiro_provenance")}  # a module with no finding
    diff = qa.compare_results(sample_results(), changed_results(), triage)
    assert [e["key"] for e in diff["unused_triage"]] == ["foops:FIND3:adiro_geometry", "oops:P99:*", "oops:P11:adiro_provenance"]
    text = qa.render_comparison(diff)
    block = text[text.index("<summary>Triage entries no longer needed (3)</summary>"):]
    assert "| `oops:P99:*` | intentional |" in block and "once these results are on `main`" in block.replace("Once", "once")
    assert text.count("<details>") == text.count("</details>")
    assert "Triage entries" not in qa.render_comparison(qa.compare_results(sample_results(), changed_results(), {}))


def test_a_missing_or_unreadable_lookup_is_no_lookup(tmp_path):
    assert qa.load_closed_by(tmp_path / "missing.json") is None
    (tmp_path / "bad.json").write_text("{not json", encoding="utf-8")
    assert qa.load_closed_by(tmp_path / "bad.json") is None
    (tmp_path / "good.json").write_text('{"284": [{"number": 400, "title": "t", "mergedAt": "x"}]}', encoding="utf-8")
    assert qa.load_closed_by(tmp_path / "good.json") == {"284": [{"number": 400, "title": "t", "mergedAt": "x"}]}


def test_the_workflow_looks_up_the_closing_pull_requests_and_never_fails_on_it():
    text = WORKFLOW.read_text(encoding="utf-8")
    step = text[text.index("- name: Open or update the results pull request"):text.index("- name: Merge a result")]
    lookup = step[step.index('closed_by="$RUNNER_TEMP/closed-by.json"'):step.index("quality_assessment.py compare")]
    assert "closedByPullRequestsReferences" in lookup and 'prs="$(gh api graphql' in lookup
    assert "|| continue" in lookup, "an issue that cannot be read is left out, the others are still looked up"
    assert ') || echo "::warning::' in lookup, "a failed lookup is a warning, not a failed run"
    assert 'mv "$closed_by.part" "$closed_by"' in lookup, "a partial file is never passed on"
    assert '--closed-by "$closed_by"' in step


# --- a failed check is re-run once before the bot leaves the pull request to a person (#463) ----------------------------

def check(check_id, name, conclusion, run, status="completed"):
    return {"id": check_id, "name": name, "status": status, "conclusion": conclusion,
            "details_url": f"https://github.com/o/r/actions/runs/{run}/job/{check_id + 1000}"}


def workflow(run_id, status="completed", conclusion="success"):
    return {"id": run_id, "status": status, "conclusion": conclusion, "check_suite_id": run_id + 5000}


def test_each_workflow_has_its_own_retry_and_only_a_check_that_failed_after_its_own_is_reported_twice():
    # guidance (run 20) failed and was re-run; it passed. tests (run 10) was still running then, and fails only now.
    retries = {"20": {"checks": [2], "requested": True}}
    checks = [check(1, "tests", "failure", 10), check(2, "guidance", "failure", 20), check(3, "guidance", "success", 20)]
    plan = qa.retry_plan(checks, [workflow(10, conclusion="failure"), workflow(20)], retries)
    assert plan == {"verdict": "rerun", "rerun": {"10": [1]}, "message": ""}, "tests gets its own retry"
    retries["10"] = {"checks": [1], "requested": True}
    assert qa.retry_plan(checks, [workflow(10, "in_progress"), workflow(20)], retries)["verdict"] == "pending", \
        "the re-run has not registered a newer run of tests yet"
    again = checks + [check(4, "tests", "failure", 10)]
    plan = qa.retry_plan(again, [workflow(10, conclusion="failure"), workflow(20)], retries)
    assert plan["verdict"] == "failed" and plan["message"] == "tests failed again after the bot re-ran its workflow once"
    assert "guidance" not in plan["message"]
    passed = checks + [check(4, "tests", "success", 10)]
    assert qa.retry_plan(passed, [workflow(10), workflow(20)], retries)["verdict"] == "passed"


def test_a_failed_check_whose_workflow_is_still_running_is_waited_for_without_using_its_retry():
    checks = [check(1, "tests", "failure", 10), check(2, "reason", None, 10, status="in_progress")]
    plan = qa.retry_plan(checks, [workflow(10, "in_progress", None)], {})
    assert plan == {"verdict": "pending", "rerun": {}, "message": ""}
    checks[1] = check(2, "reason", "success", 10)
    assert qa.retry_plan(checks, [workflow(10, conclusion="failure")], {})["rerun"] == {"10": [1]}


def test_only_a_rerun_that_was_requested_supersedes_its_checks():
    checks = [check(1, "tests", "failure", 10), check(2, "guidance", "failure", 20)]
    runs = [workflow(10, conclusion="failure"), workflow(20, conclusion="failure")]
    plan = qa.retry_plan(checks, runs, {})
    assert plan["verdict"] == "rerun" and plan["rerun"] == {"10": [1], "20": [2]}
    # the request for run 20 failed: guidance is reported now, not left pending until the deadline
    retries = {"10": {"checks": [1], "requested": True}, "20": {"checks": [2], "requested": False}}
    plan = qa.retry_plan(checks, runs, retries)
    assert plan["verdict"] == "failed" and plan["message"] == "guidance failed, and its re-run could not be requested"


def test_a_check_that_is_not_an_actions_job_fails_at_once_and_a_check_suite_finds_its_run():
    outside = {"id": 1, "name": "external", "status": "completed", "conclusion": "failure", "details_url": "https://ci.example"}
    plan = qa.retry_plan([outside], [], {})
    assert plan["verdict"] == "failed" and "not an Actions job" in plan["message"]
    by_suite = dict(outside, check_suite={"id": 5010})
    assert qa.retry_plan([by_suite], [workflow(10, conclusion="failure")], {})["rerun"] == {"10": [1]}
    assert qa.retry_plan([check(1, "tests", "success", 10)], [workflow(10)], {})["verdict"] == "passed"
    assert qa.retry_plan([check(1, "guidance", "success", 10)], [workflow(10)], {})["verdict"] == "pending", \
        "the required Tests check has not registered"


def test_the_bot_reruns_each_failed_workflow_once_as_itself_and_the_loop_only_follows_the_plan():
    text = WORKFLOW.read_text(encoding="utf-8")
    token = text[text.index("- name: Create ADIRO Bot token"):text.index("- name: Open or update the results pull request")]
    assert "permission-actions: write" in token
    merge = text[text.index("- name: Merge a result that needs no person"):text.index("- name: Track untriaged")]
    assert "seq 1 90" in merge and merge.count("seq 1 ") == 1, "one 30-minute budget for the wait and the re-runs"
    assert "qa retry-plan" in merge and '--retries "$retries"' in merge
    assert 'gh run rerun "$id" --failed --repo "$repo"' in merge
    assert 'GH_TOKEN="$READ_TOKEN" gh run' not in merge, "re-run as the bot, so the alert watcher sees it (#190)"
    assert "requested: $ok" in merge, "a failed request is recorded, so retry_plan reports it"
    assert 'leave "on $HEAD_SHA, $message"' in merge
