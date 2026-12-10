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
