"""Assess the released modules with OOPS! and FOOPS!, and publish the results with their triage (#370, #372).

OOPS! (OntOlogy Pitfall Scanner) lints a module against its catalogue of modelling pitfalls; FOOPS! scores a module's
published IRI against FAIR checks. Both are run from pinned versions (OOPS! built from a commit of its repository and run
offline on the released file; FOOPS! as its released server, run locally), so a re-run means the same tool. A finding is
never a failure here: each is triaged in `config/quality_triage.json` as `fix` (its issue), `intentional` (the design
decision behind it) or `not-applicable` (why), and the results page says which. A finding with no triage is listed as
untriaged, which `quality-assessment.yml` reports in one tracking issue.

    assess --foops-endpoint URL --oops-dir DIR   run both tools on every released module; write docs/quality/results.json
    report [--untriaged-out FILE]                write the results page from the results and the triage; print the
                                                 number of untriaged findings (and write them to FILE as Markdown)
    stale [--also FILE]                          print "true" when a module's released version is not the one assessed
                                                 (with --also, only when FILE, the results of the pending pull request,
                                                 does not cover it either)
    pending                                      print each release whose snapshot is not in versions/ yet, one tag a
                                                 line; nothing once the last snapshot of a release is in (#455)
    merge-decision --untriaged N [--body-out F]  print "true" when the results need no person (nothing untriaged,
                                                 nothing "not assessed"), and write to F the paragraph saying so or why not
    checks-verdict [--check-runs]                read `gh pr checks --json name,bucket` on stdin (or, with --check-runs,
                                                 the check runs of one commit from the REST API) and print "passed",
                                                 "pending" or "failed"
    retry-plan --check-runs F --workflow-runs F --retries F
                                                 print, as JSON, the verdict on one commit's checks with one re-run per
                                                 failed workflow run, and the runs to re-run now (#463)
    compare --base FILE --out FILE [--closed-by F]
                                                 write the Markdown of what these results change compared with FILE (the
                                                 results on main; a missing FILE means none) for the results pull request
    deploy-verdict --release SHA                 read `gh run list --json status,conclusion,headSha,createdAt` of the docs
                                                 deploy on stdin and print "ready" (the newest deploy that contains SHA
                                                 succeeded), "pending" or "failed"

A tool that cannot be run (a service down, a build that failed) is recorded as "not assessed" for that input, never as a
pass. A released version with no archived snapshot is not a tool that cannot run: its release is not finished, so the
assessment fails, and the snapshot that completes the release starts it again (#455). The results page is generated:
change the triage file or this script, never the page.
"""
import argparse
import datetime
import http.client
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

from rdflib import Graph, Literal, Namespace
from rdflib.namespace import OWL, RDF

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prepare_release  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RESULTS = Path("docs/quality/results.json")
PAGE = Path("docs/specification/quality-assessment.md")
TRIAGE = Path("config/quality_triage.json")
REPO_URL = "https://github.com/BuroHappoldMachineLearning/ADIRO"

# The pinned tools. Change a version here and in quality-assessment.yml together (tests/test_quality_assessment.py checks).
FOOPS_VERSION = "0.4.0"
OOPS_COMMIT = "11572ea6b31cba29dd3f8a443e24311652f059de"

SUITE = "suite"
"""OOPS! also runs once on the merged suite (every released module in one graph), as #370 asks."""

DECISIONS = ("fix", "intentional", "not-applicable")
OOPS_NS = Namespace("http://oops.linkeddata.es/def#")
OOPS_SEVERITY_ORDER = {"CRITICAL": 0, "IMPORTANT": 1, "MINOR": 2}


# --- the modules -------------------------------------------------------------------------------------------------------

def released_modules(root=ROOT):
    """Every live module (each `src/*.ttl`) at its latest release: its name, version, IRI and archived snapshot.

    The version is the module's `owl:versionInfo`, which changes only at a release cut, so it names the latest release;
    the file assessed is that release's snapshot in `versions/`, never the unreleased working copy."""
    modules, imports = [], {}
    for ttl in sorted((root / "src").glob("*.ttl")):
        graph = Graph().parse(ttl, format="turtle")
        ontology = next(graph.subjects(RDF.type, OWL.Ontology), None)
        if ontology is None or (ontology, OWL.deprecated, Literal(True)) in graph:
            continue
        version = str(graph.value(ontology, OWL.versionInfo))
        snapshot = root / "versions" / ttl.stem / version / f"{ttl.stem}.ttl"
        imports[str(ontology)] = {str(i) for i in graph.objects(ontology, OWL.imports)}
        modules.append({"module": ttl.stem, "version": version, "iri": str(ontology),
                        "snapshot": snapshot.relative_to(root).as_posix() if snapshot.exists() else None})

    def depth(iri, seen=()):
        """How many suite modules stand below this one in the import chain: the suite's dependency order."""
        below = [i for i in imports.get(iri, ()) if i in imports and i not in seen]
        return 1 + max((depth(i, seen + (iri,)) for i in below), default=0)

    return sorted(modules, key=lambda m: (depth(m["iri"]), m["module"]))


# --- parsing each tool's output (pure, so tested on fixtures) ---------------------------------------------------------

def parse_foops(raw):
    """The FOOPS! JSON of one assessment: its score, and every check that did not pass."""
    failed = [{"check": c["abbreviation"], "principle": c.get("principle_id", ""), "title": c.get("title", ""),
               "status": c.get("status", ""), "explanation": " ".join(str(c.get("explanation", "")).split()),
               "passed": c.get("total_passed_tests"), "run": c.get("total_tests_run")}
              for c in raw.get("checks", []) if c.get("status") != "ok"]
    return {"status": "assessed", "score": raw.get("overall_score"), "checks_run": len(raw.get("checks", [])),
            "failed": sorted(failed, key=lambda c: c["check"])}


def parse_oops(turtle):
    """The pitfalls in the RDF model the OOPS! command line writes: code, name, importance and affected elements."""
    graph = Graph().parse(data=turtle, format="turtle")
    pitfalls = []
    for pitfall in graph.subjects(RDF.type, OOPS_NS.pitfall):
        code_text = str(graph.value(pitfall, OOPS_NS.hasCode) or "")
        pitfalls.append({"check": code_text.split(" - ", 1)[0].strip(),
                         "title": str(graph.value(pitfall, OOPS_NS.hasName) or ""),
                         "importance": str(graph.value(pitfall, OOPS_NS.hasImportanceLevel) or ""),
                         "elements": sorted(str(e) for e in graph.objects(pitfall, OOPS_NS.hasAffectedElement)),
                         "count": int(graph.value(pitfall, OOPS_NS.hasNumberAffectedElements) or 0)})
    pitfalls.sort(key=lambda p: (OOPS_SEVERITY_ORDER.get(p["importance"], 3), p["check"]))
    return {"status": "assessed", "pitfalls": pitfalls}


# --- running the tools --------------------------------------------------------------------------------------------------

def run_foops(iri, endpoint, timeout=300):
    """POST the module IRI to a FOOPS! server (`/assessOntology`) and parse the answer; "not assessed" on any failure."""
    request = urllib.request.Request(endpoint.rstrip("/") + "/assessOntology", method="POST",
                                     data=json.dumps({"ontologyUri": iri}).encode("utf-8"),
                                     headers={"Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return parse_foops(json.loads(response.read().decode("utf-8")))
    except (OSError, http.client.HTTPException, ValueError, KeyError) as error:
        # OSError covers URLError, a timeout and a connection the server dropped mid-request (RemoteDisconnected,
        # ConnectionResetError); HTTPException an incomplete answer; ValueError and KeyError an answer that is not FOOPS!'s.
        return {"status": "not-assessed", "reason": f"FOOPS! did not answer: {type(error).__name__}: {error}"}


def oops_classpath(oops_dir):
    """The classpath of the OOPS! command line in a built checkout (the exploded web application)."""
    webinf = next((Path(oops_dir) / "target").glob("oops-*/WEB-INF"))
    return os.pathsep.join([str(webinf / "classes"), str(webinf / "lib" / "*")])


def run_oops(graph, oops_dir, timeout=900):
    """Run the OOPS! command line on a graph and parse its pitfalls.

    The graph is written as RDF/XML, the only syntax OOPS! reads, without its `owl:imports`: OOPS! would otherwise fetch
    the imported modules and report their pitfalls as the module's own (the merged suite covers the modules together).
    Java reads files as UTF-8 whatever the platform's default. A check that crashes inside OOPS! is counted, so the page
    does not claim every check ran."""
    clean = Graph()
    clean += graph
    clean.remove((None, OWL.imports, None))
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / "input.owl"
        clean.serialize(source, format="xml", encoding="utf-8")
        try:
            done = subprocess.run(["java", "-Dfile.encoding=UTF-8", "-cp", oops_classpath(oops_dir), "es.upm.fi.oeg.oops.Cli",
                                   "--input-file", str(source)],
                                  cwd=work, check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                  timeout=timeout)
            result = parse_oops((Path(work) / "tstOut.model.ttl").read_text(encoding="utf-8"))
            result["checks_crashed"] = (done.stdout + done.stderr).count("General/unknown error occurred during checking")
            return result
        except Exception as error:  # noqa: BLE001 - a build, run or output that fails is "not assessed", never a failed run
            # SubprocessError and OSError (no Java, a crash, a timeout, no output file), StopIteration (no build), and a
            # parser error from rdflib when the model OOPS! wrote is malformed.
            return {"status": "not-assessed", "reason": f"OOPS! did not run: {type(error).__name__}"}


class SnapshotsMissing(RuntimeError):
    """A release is not finished: its cut is merged, but its snapshot is not in versions/ yet."""


def snapshots_missing(root=ROOT):
    """The tags (`<module>-v<semver>`) of the releases whose cut is merged and whose snapshot is not in versions/ yet.

    The release automation's own rule (`prepare_release.releases_to_complete`): the snapshot is the last thing a release
    writes, and a version is released from the moment its cut is merged, before its tag exists (the Release PR publishes
    the Releases 90 s apart). Empty once the last snapshot of a release is in: the assessment may start."""
    return prepare_release.releases_to_complete(root)


def assess(root, foops_endpoint, oops_dir):
    """Both tools on every released module, and OOPS! on the merged suite.

    Raises SnapshotsMissing, before any tool runs, while a release has no snapshot: assessing then would record its
    modules as "not assessed" although nothing failed but the timing (#455)."""
    missing = snapshots_missing(root)
    if missing:
        raise SnapshotsMissing(", ".join(missing))
    modules = released_modules(root)
    results = {"assessed_on": datetime.date.today().isoformat(),
               "tools": {"foops": {"version": FOOPS_VERSION}, "oops": {"commit": OOPS_COMMIT}},
               "modules": {}}
    suite = Graph()
    for module in modules:
        entry = {"version": module["version"], "iri": module["iri"]}
        entry["foops"] = run_foops(module["iri"], foops_endpoint)
        if module["snapshot"]:
            graph = Graph().parse(root / module["snapshot"], format="turtle")
            suite += graph
            entry["oops"] = run_oops(graph, oops_dir)
        else:
            # Only a module never released gets here: a released one without a snapshot stops the run above.
            entry["oops"] = {"status": "not-assessed", "reason": "not released yet: no archived snapshot"}
        results["modules"][module["module"]] = entry
    results["suite"] = {"oops": run_oops(suite, oops_dir)}
    return results


def not_assessed(results):
    """(module, tool, reason) for each input a tool could not assess; the module is SUITE for the merged suite."""
    missing = [(m, tool, e[tool].get("reason", "")) for m, e in results.get("modules", {}).items()
               for tool in ("foops", "oops") if e.get(tool, {}).get("status") != "assessed"]
    suite = results.get("suite", {}).get("oops", {})
    if suite.get("status") not in (None, "assessed"):
        missing.append((SUITE, "oops", suite.get("reason", "")))
    return missing


def merge_decision(results, untriaged_count):
    """Whether the results pull request needs a person, and why (#455).

    It needs none when every finding is triaged and every input was assessed: the page then only records what is already
    decided, and the ADIRO Bot merges it once its checks pass. A check that crashed inside OOPS! does not hold it: the
    rest of that module was assessed, and the page says how many checks did not run."""
    reasons = []
    if untriaged_count:
        reasons.append(f"{untriaged_count} untriaged finding(s): triage them in `config/quality_triage.json`, in a pull "
                       "request of its own (the tracking issue \"Quality assessment has untriaged findings\" lists them).")
    for module, tool, reason in not_assessed(results):
        name = "the merged suite" if module == SUITE else f"`{module}`"
        reasons.append(f"Not assessed: {name} by {'FOOPS!' if tool == 'foops' else 'OOPS!'} ({_cell(reason)}).")
    return {"merge": not reasons, "reasons": reasons}


def render_merge_note(decision):
    """The paragraph of the results pull request that says whether the bot merges it, or what a person must look at."""
    if decision["merge"]:
        return ("Nothing here needs a person: every finding is triaged, and every module and the merged suite were "
                "assessed. The ADIRO Bot merges this pull request once its checks pass "
                "([#455](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/455)).\n")
    return "This pull request waits for a person:\n\n" + "".join(f"- {r}\n" for r in decision["reasons"])


def checks_verdict(checks, required=("tests",)):
    """"passed", "pending" or "failed" for the checks of a pull request (`gh pr checks --json name,bucket`).

    A required check must have passed: one that is missing has not registered yet (pending), one that was skipped
    checked nothing (failed). Any other check may pass or be skipped, but not fail or be cancelled."""
    buckets = {c.get("name"): c.get("bucket") for c in checks}
    if any(c.get("bucket") in ("fail", "cancel") for c in checks):
        return "failed"
    if any(c.get("bucket") == "pending" for c in checks) or any(name not in buckets for name in required):
        return "pending"
    return "passed" if all(buckets[name] == "pass" for name in required) else "failed"


def check_runs_buckets(check_runs):
    """The check runs of one commit (REST `commits/<sha>/check-runs`) as `gh pr checks` buckets, newest run per name.

    Reading the checks of the commit the run pushed, not of the pull request's head, is what pins the merge to the
    commit that was verified: a later push has checks of its own (#455)."""
    newest = {}
    for run in sorted(check_runs, key=lambda r: r.get("id", 0)):
        newest[run.get("name")] = run
    buckets = []
    for name, run in newest.items():
        if run.get("status") != "completed":
            bucket = "pending"
        else:
            bucket = {"success": "pass", "skipped": "skipping", "neutral": "skipping",
                      "cancelled": "cancel"}.get(run.get("conclusion"), "fail")
        buckets.append({"name": name, "bucket": bucket})
    return buckets


RUN_OF_JOB = re.compile(r"/actions/runs/(\d+)/job/")


def _workflow_run_of(check, by_suite):
    """The id of the Actions run a check run belongs to (its details URL, else its check suite), or None for a check that
    is not an Actions job."""
    match = RUN_OF_JOB.search(check.get("details_url") or "")
    if match:
        return match.group(1)
    run = by_suite.get((check.get("check_suite") or {}).get("id"))
    return str(run["id"]) if run else None


def retry_plan(check_runs, workflow_runs, retries):
    """What the bot does next with the checks of the commit it is about to merge (#463): each failed check gets one
    re-run of its workflow run, and only a check that fails again after its own re-run (or whose re-run could not be
    requested, or that is not an Actions job) leaves the pull request to a person.

    `check_runs` are the REST check runs of the commit, `workflow_runs` its Actions runs, `retries` the state so far:
    workflow run id -> {"checks": [failed check run ids when it was re-run], "requested": whether the request worked}.
    Returns {"verdict", "rerun", "message"}: the verdict is "passed", "pending", "failed" or "rerun"; "rerun" maps each
    workflow run to re-run now to the ids of its failed check runs (for `retries`); "message" names the failures."""
    by_suite = {r.get("check_suite_id"): r for r in workflow_runs}
    status = {str(r["id"]): r.get("status") for r in workflow_runs}
    newest = {}
    for run in sorted(check_runs, key=lambda r: r.get("id", 0)):
        newest[run.get("name")] = run
    buckets, rerun, final = [], {}, []
    for name, check in newest.items():
        bucket = check_runs_buckets([check])[0]["bucket"]
        if bucket in ("fail", "cancel"):
            run_id = _workflow_run_of(check, by_suite)
            done = retries.get(run_id) if run_id else None
            if run_id is None:
                final.append(f"{name} failed (not an Actions job, so not re-run)")
            elif done and not done.get("requested"):
                final.append(f"{name} failed, and its re-run could not be requested")
            elif done and check.get("id") in done.get("checks", []):
                bucket = "pending"  # the re-run has not registered a newer run of this check yet
            elif done:
                final.append(f"{name} failed again after the bot re-ran its workflow once")
            elif status.get(run_id, "completed") != "completed":
                bucket = "pending"  # its workflow is still running: it can be re-run once it ends
            else:
                rerun.setdefault(run_id, []).append(check.get("id"))
                bucket = "pending"
        buckets.append({"name": name, "bucket": bucket})
    if final:
        return {"verdict": "failed", "rerun": {}, "message": "; ".join(final)}
    if rerun:
        return {"verdict": "rerun", "rerun": rerun, "message": ""}
    verdict = checks_verdict(buckets)
    return {"verdict": verdict, "rerun": {}, "message": "" if verdict != "failed" else "a required check was skipped"}


def deploy_verdict(runs, strict=True):
    """"ready", "pending" or "failed": whether the site FOOPS! is about to read publishes the release (#455).

    `runs` are the docs deploys of the default branch, each with `covers`: whether its commit contains the release (the
    latest snapshot commit). The newest deploy that covers it decides: success is ready; still queued or running is
    pending; failed or cancelled is failed. No covering deploy yet is pending (the one the snapshot job dispatched may
    not be listed yet). A completed deploy is not enough: a failed one leaves the previous site in place, and FOOPS!
    would score it under the new release's version."""
    covering = sorted((r for r in runs if r.get("covers")), key=lambda r: r.get("createdAt", ""))
    if not strict and any(r.get("status") == "completed" and r.get("conclusion") == "success" for r in covering):
        # A run not started by a release (monthly, by hand): the release may be weeks old, and any successful deploy since
        # publishes it, so a later deploy that failed for another reason does not stop the assessment.
        return "ready"
    if not covering:
        return "pending"
    newest = covering[-1]
    if newest.get("status") != "completed":
        return "pending"
    return "ready" if newest.get("conclusion") == "success" else "failed"


def _contains(root, release, head):
    """Whether commit `head` contains commit `release` (is it, or a descendant of it)."""
    done = subprocess.run(["git", "merge-base", "--is-ancestor", release, head], cwd=root, capture_output=True)
    return done.returncode == 0


def is_stale(modules, candidates):
    """True when none of the results in `candidates` covers the released version of every module: main's results, and
    those of the open results pull request, so a release is assessed once even before that pull request is merged."""
    current = {m["module"]: m["version"] for m in modules}
    return all({m: e["version"] for m, e in r.get("modules", {}).items()} != current for r in candidates)


# --- findings and triage ------------------------------------------------------------------------------------------------

def findings(results):
    """Every finding of the results, one per (tool, check, module): a failed FOOPS! check, or an OOPS! pitfall."""
    found = []
    for module, entry in results.get("modules", {}).items():
        for check in entry.get("foops", {}).get("failed", []):
            found.append({"key": f"foops:{check['check']}:{module}", "tool": "FOOPS!", "module": module,
                          "check": check["check"], "title": check["title"], "severity": check["principle"],
                          "detail": check["explanation"]})
        for pitfall in entry.get("oops", {}).get("pitfalls", []):
            found.append(_pitfall_finding(pitfall, module))
    for pitfall in results.get("suite", {}).get("oops", {}).get("pitfalls", []):
        found.append(_pitfall_finding(pitfall, SUITE))
    return found


OOPS_GROUP = "http://oops.linkeddata.es/data/"
"""For a pitfall about a group of elements (P30, P31: classes that are or may be equivalent), the OOPS! command line names
only the group, by an IRI in this namespace, and not the elements in it."""


def _pitfall_finding(pitfall, module):
    elements = [e for e in pitfall["elements"] if not e.startswith(OOPS_GROUP)]
    if pitfall["elements"] and not elements:
        return {"key": f"oops:{pitfall['check']}:{module}", "tool": "OOPS!", "module": module, "check": pitfall["check"],
                "title": pitfall["title"], "severity": pitfall["importance"],
                "detail": f"{pitfall['count']} group(s) of elements; the OOPS! command line does not list their members"}
    detail = f"{pitfall['count']} element(s)" + (": " + ", ".join(_short(e) for e in elements[:8]) if elements else "")
    if len(elements) > 8:
        detail += f", and {len(elements) - 8} more"
    return {"key": f"oops:{pitfall['check']}:{module}", "tool": "OOPS!", "module": module, "check": pitfall["check"],
            "title": pitfall["title"], "severity": pitfall["importance"], "detail": detail}


def _short(iri):
    return iri.rsplit("#", 1)[-1] if "#" in iri else iri.rsplit("/", 1)[-1]


def load_triage(path):
    """The triage entries by key. A key's module may be `*`: the entry then covers that check in every module."""
    return {entry["key"]: entry for entry in json.loads(Path(path).read_text(encoding="utf-8"))["triage"]}


def triage_of(finding, triage):
    tool, check, _ = finding["key"].split(":", 2)
    return triage.get(finding["key"]) or triage.get(f"{tool}:{check}:*")


def untriaged(results, triage):
    return [f for f in findings(results) if triage_of(f, triage) is None]


# --- the page -------------------------------------------------------------------------------------------------------------

def _decision_cell(entry, page_dir):
    if entry is None:
        return "**untriaged**"
    link = entry.get("link", "")
    if link and not link.startswith("http"):
        link = os.path.relpath(ROOT / link, ROOT / page_dir).replace(os.sep, "/")
    label = {"fix": "fix", "intentional": "intentional", "not-applicable": "not applicable"}[entry["decision"]]
    reason = entry["reason"].replace("|", "\\|")
    return f"{label}: {reason}" + (f" ([link]({link}))" if link else "")


def _cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def render_page(results, triage):
    """The results page: what was assessed, with which tools, the scores, and every finding with its triage."""
    page_dir = PAGE.parent
    lines = ["<!-- Generated by scripts/quality_assessment.py from docs/quality/results.json and config/quality_triage.json.",
             "     Do not edit: change the triage file, or re-run the assessment (quality-assessment.yml). -->", "",
             "# Quality assessment", "",
             "Each released module of the suite is assessed with two external tools by "
             "[`quality-assessment.yml`](https://github.com/BuroHappoldMachineLearning/ADIRO/blob/main/.github/workflows/quality-assessment.yml) "
             "([#370](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/370), [#372](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/372)), "
             "once the last module of a release is archived, every month, and by hand:", "",
             "- [OOPS!](https://oops.linkeddata.es/) (OntOlogy Pitfall Scanner) checks a module against a catalogue of "
             "common modelling pitfalls. It is run on each module's released file, and once on the merged suite.",
             "- [FOOPS!](https://w3id.org/foops/) scores a module's published IRI against FAIR checks: persistent and "
             "versioned IRIs, licence, metadata, resolution, documentation.", "",
             "A finding is not a defect by itself. Each is triaged as **fix** (an issue tracks it), **intentional** (a "
             "design decision explains it) or **not applicable** (the check does not fit a modular suite, with the reason). "
             "The logical soundness of the suite is checked separately, on every pull request, by the reasoner.", "",
             "The results reach this page through a pull request. When every finding is triaged and every module was "
             "assessed, the ADIRO Bot merges it once its checks pass; otherwise it waits for a person and says why "
             "([#455](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/455)).", "",
             f"Assessed on **{results.get('assessed_on', '?')}**, with FOOPS! {results['tools']['foops']['version']} and "
             f"OOPS! at commit [`{results['tools']['oops']['commit'][:12]}`](https://github.com/oeg-upm/OOPS/tree/{results['tools']['oops']['commit']}).", "",
             "## Summary", "",
             "| Module | Version | FOOPS! score | FOOPS! checks not passed | OOPS! pitfalls (critical / important / minor) |",
             "|---|---|--:|--:|---|"]
    for module, entry in results["modules"].items():
        foops = entry["foops"]
        score = f"{foops['score']:.2f}" if foops.get("status") == "assessed" else "not assessed"
        failed = str(len(foops.get("failed", []))) if foops.get("status") == "assessed" else "–"
        lines.append(f"| `{module}` | {entry['version']} | {score} | {failed} | {_pitfall_counts(entry['oops'])} |")
    lines.append(f"| merged suite | – | – | – | {_pitfall_counts(results.get('suite', {}).get('oops', {}))} |")
    skipped = not_assessed(results)
    if skipped:
        lines += ["", "Not assessed in this run:", ""] + [
            f"- {'merged suite' if m == SUITE else f'`{m}`'}, {t.upper()}: {_cell(r)}" for m, t, r in skipped]

    found = findings(results)
    open_items = [f for f in found if triage_of(f, triage) is None]
    lines += ["", "## Findings", "",
              f"{len(found)} findings, {len(open_items)} untriaged." if found else "No findings.", ""]
    for tool in ("FOOPS!", "OOPS!"):
        rows = [f for f in found if f["tool"] == tool]
        if not rows:
            continue
        severity = "FAIR principle" if tool == "FOOPS!" else "Importance"
        lines += [f"### {tool}", "", f"| Module | Check | Title | {severity} | Detail | Triage |", "|---|---|---|---|---|---|"]
        for f in rows:
            module = "merged suite" if f["module"] == SUITE else f"`{f['module']}`"
            lines.append(f"| {module} | {f['check']} | {_cell(f['title'])} | {f['severity']} | {_cell(f['detail'])} | "
                         f"{_decision_cell(triage_of(f, triage), page_dir)} |")
        lines.append("")
    lines += ["## How to triage a finding", "",
              "Add an entry to [`config/quality_triage.json`](https://github.com/BuroHappoldMachineLearning/ADIRO/blob/main/config/quality_triage.json) "
              "with its key (`<tool>:<check>:<module>`, or `*` for every module), the decision and its reason, and a link: "
              "the issue for a fix (or the Discussion deciding it, while it is open), the design decision for an intentional choice. The page is regenerated from it "
              "(`uv run python scripts/quality_assessment.py report`).", ""]
    return "\n".join(lines)


def _pitfall_counts(oops):
    if oops.get("status") != "assessed":
        return "not assessed"
    counts = {level: sum(1 for p in oops["pitfalls"] if p["importance"] == level) for level in OOPS_SEVERITY_ORDER}
    text = " / ".join(str(counts[level]) for level in OOPS_SEVERITY_ORDER)
    crashed = oops.get("checks_crashed", 0)
    return text + (f" ({crashed} check(s) crashed inside OOPS! and did not run)" if crashed else "")


def render_untriaged(items):
    """The body of the tracking issue: every untriaged finding, and how to triage it."""
    lines = ["The latest OOPS! and FOOPS! assessment of the released modules has findings that are not triaged yet "
             "([#372](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/372)). For each, add an entry to "
             "`config/quality_triage.json` (fix with its issue or the Discussion deciding it, intentional with its design decision, or not applicable "
             "with the reason). This issue closes itself when nothing is left untriaged.", "",
             "| Key | Title | Detail |", "|---|---|---|"]
    lines += [f"| `{f['key']}` | {_cell(f['title'])} | {_cell(f['detail'])} |" for f in items]
    return "\n".join(lines) + "\n"


# --- what a run changed, for the results pull request ---------------------------------------------------------------

BODY_BUDGET = 50000
"""Characters the comparison may take in the pull request's description: GitHub refuses a body over 65,536."""


def compare_results(old, new, triage, closed_by=None):
    """What `new` changes compared with `old` (the results on main, or None when main has none).

    A finding is identified by its triage key, `<tool>:<check>:<module>`. `changed` holds the findings whose title,
    severity or detail differ; `scores` one row per module (or the merged suite) whose FOOPS! score, OOPS! pitfall
    counts or assessment status differ; `untriaged` the findings of `new` that no triage entry covers.

    `resolved_groups` says how the resolved findings were resolved (#463): one group per check and triage entry, with
    the modules it covers, the entry, and the merged pull requests that closed the entry's issue, read from
    `closed_by` (issue number as a string -> [{number, title, mergedAt}], looked up by the workflow; None when the
    lookup did not run or failed). `unused_triage` holds the triage entries no finding of `new` matches."""
    new_found = {f["key"]: f for f in findings(new)}
    old_found = {f["key"]: f for f in findings(old)} if old else {}
    changed = [(old_found[k], new_found[k]) for k in new_found if k in old_found
               and any(old_found[k][field] != new_found[k][field] for field in ("title", "severity", "detail"))]
    scores = []
    if old:
        old_skipped = {(m, t) for m, t, _ in not_assessed(old)}
        new_skipped = {(m, t) for m, t, _ in not_assessed(new)}
        modules = list(new.get("modules", {})) + [m for m in old.get("modules", {}) if m not in new.get("modules", {})]
        for module in modules + [SUITE]:
            before = old.get("suite", {}) if module == SUITE else old.get("modules", {}).get(module)
            after = new.get("suite", {}) if module == SUITE else new.get("modules", {}).get(module)
            row = {"module": module, "changes": []}
            if before is None or after is None:
                row["changes"].append("new module" if before is None else "no longer assessed (not released)")
            else:
                if module != SUITE:
                    if before.get("version") != after.get("version"):
                        row["changes"].append(f"version {before.get('version')} → {after.get('version')}")
                    old_score, new_score = _score(before.get("foops", {})), _score(after.get("foops", {}))
                    if old_score != new_score:
                        row["changes"].append(f"FOOPS! score {old_score} → {new_score}")
                old_counts, new_counts = _pitfall_counts(before.get("oops", {})), _pitfall_counts(after.get("oops", {}))
                if old_counts != new_counts:
                    row["changes"].append(f"OOPS! pitfalls {old_counts} → {new_counts}")
                for tool in ("foops", "oops"):
                    name = "FOOPS!" if tool == "foops" else "OOPS!"
                    if (module, tool) in new_skipped and (module, tool) not in old_skipped:
                        row["changes"].append(f"{name} newly not assessed")
                    elif (module, tool) in old_skipped and (module, tool) not in new_skipped:
                        row["changes"].append(f"{name} assessed again")
            if row["changes"]:
                scores.append(row)
    resolved = [f for k, f in old_found.items() if k not in new_found]
    return {"baseline": old is not None,
            "untriaged": [f for f in new_found.values() if triage_of(f, triage) is None],
            "new": [f for k, f in new_found.items() if k not in old_found],
            "resolved": resolved, "resolved_groups": resolution_groups(resolved, triage, closed_by),
            "unused_triage": unused_triage(new_found.values(), triage),
            "changed": changed, "scores": scores}


ISSUE_LINK = re.compile(re.escape(REPO_URL) + r"/issues/(\d+)/?$")


def resolution_groups(resolved, triage, closed_by=None):
    """The resolved findings grouped by tool, check and triage entry, each with the modules it covers, the entry (None
    when the finding was never triaged) and the merged pull requests that closed the entry's issue (None when unknown:
    no entry, a link that is not an issue of this repository, or no lookup)."""
    groups = {}
    for f in resolved:
        entry = triage_of(f, triage)
        group = groups.setdefault((f["tool"], f["check"], entry["key"] if entry else None),
                                  {"tool": f["tool"], "check": f["check"], "title": f["title"], "modules": [],
                                   "triage": entry, "resolved_by": None})
        group["modules"].append(f["module"])
    for group in groups.values():
        match = ISSUE_LINK.match((group["triage"] or {}).get("link", ""))
        if match and closed_by is not None and match.group(1) in closed_by:
            group["resolved_by"] = [pr for pr in closed_by[match.group(1)] if pr.get("mergedAt")]
    return list(groups.values())


def unused_triage(found, triage):
    """The triage entries that match no finding: an exact key that is not a finding's, or a wildcard whose tool and check
    no finding has. Listed for the next triage pull request; an entry is removed only once these results are on main."""
    keys = {f["key"] for f in found}
    checks = {k.rsplit(":", 1)[0] for k in keys}
    return [entry for key, entry in triage.items()
            if not (key in keys or (key.endswith(":*") and key[:-2] in checks))]


def _score(foops):
    return f"{foops['score']:.2f}" if foops.get("status") == "assessed" and foops.get("score") is not None else "not assessed"


def _where(finding):
    return "merged suite" if finding["module"] == SUITE else f"`{finding['module']}`"


def render_comparison(diff, budget=BODY_BUDGET):
    """The Markdown of `compare_results`: the untriaged findings first and visible, since they need someone; then one
    collapsed block each for the new, resolved and changed findings and the scores, an empty one left out. Rows past
    `budget` characters are cut, with a note saying how many."""
    used = 0
    cut = 0

    def table(header, rows):
        nonlocal used, cut
        lines = header[:]
        for row in rows:
            if used + len(row) > budget:
                cut += 1
                continue
            used += len(row) + 1
            lines.append(row)
        return lines

    def finding_row(f):
        return f"| {f['tool']} | {f['check']} | {_where(f)} | {_cell(f['title'])} | {_cell(f['detail'])} |"

    finding_header = ["| Tool | Check | Module | Title | What it says |", "|---|---|---|---|---|"]
    lines = ["### What this run changed", ""]
    lines.append("Compared with the results on `main`." if diff["baseline"]
                 else "There are no results on `main` yet: every finding is listed as new.")
    lines += ["", f"**Untriaged findings ({len(diff['untriaged'])})**", ""]
    if diff["untriaged"]:
        lines += table(finding_header, [finding_row(f) for f in diff["untriaged"]])
    else:
        lines.append("None.")
    resolved_header = ["| Tool | Check | Modules | Title | Triage | Resolved by |", "|---|---|---|---|---|---|"]
    resolved_rows = [f"| {g['tool']} | {g['check']} | {', '.join(_where({'module': m}) for m in g['modules'])} | "
                     f"{_cell(g['title'])} | {_triage_link(g['triage'])} | {_pull_requests(g['resolved_by'])} |"
                     for g in diff.get("resolved_groups", [])]
    unused_rows = [f"| `{e['key']}` | {_triage_link(e)} |" for e in diff.get("unused_triage", [])]
    blocks = [("New findings", finding_header, [finding_row(f) for f in diff["new"]]),
              (f"Resolved findings ({len(diff['resolved'])})", resolved_header, resolved_rows),
              ("Changed", ["| Tool | Check | Module | Before | Now |", "|---|---|---|---|---|"],
               [f"| {b['tool']} | {b['check']} | {_where(b)} | {_cell(b['severity'])}: {_cell(b['detail'])} | "
                f"{_cell(a['severity'])}: {_cell(a['detail'])} |" for b, a in diff["changed"]]),
              ("Scores and not assessed", ["| Module | Change |", "|---|---|"],
               [f"| {'merged suite' if r['module'] == SUITE else '`' + r['module'] + '`'} | {'; '.join(r['changes'])} |"
                for r in diff["scores"]]),
              ("Triage entries no longer needed", ["| Key | Triage |", "|---|---|"], unused_rows)]
    for title, header, rows in blocks:
        if rows:
            summary = title if title.endswith(")") else f"{title} ({len(rows)})"
            note = []
            if title.startswith("Triage entries"):
                note = ["No finding of this run matches these entries. Once these results are on `main`, a triage pull "
                        "request can remove them from `config/quality_triage.json`.", ""]
            lines += ["", f"<details><summary>{summary}</summary>", ""] + note + table(header, rows) + ["", "</details>"]
    if cut:
        lines += ["", f"{cut} row(s) cut to keep this description within GitHub's limit: the full list is on the page "
                      "(`docs/specification/quality-assessment.md`) and in the diff."]
    return "\n".join(lines) + "\n"


def _triage_link(entry):
    """A triage entry's decision, linked to its issue, Discussion or design decision; "—" for no entry."""
    if entry is None:
        return "—"
    label = {"fix": "fix", "intentional": "intentional", "not-applicable": "not applicable"}[entry["decision"]]
    link = entry.get("link", "")
    if not link:
        return label
    if not link.startswith("http"):
        link = f"{REPO_URL}/blob/main/{link}"
    number = re.match(re.escape(REPO_URL) + r"/(?:issues|discussions|pull)/(\d+)/?$", link)
    return f"{label}: [{'#' + number.group(1) if number else 'link'}]({link})"


def _pull_requests(prs):
    if not prs:
        return "—"
    return ", ".join(f"[#{pr['number']}]({REPO_URL}/pull/{pr['number']})" for pr in prs)


def load_closed_by(path):
    """The workflow's lookup of the pull requests that closed each triage issue, or None when it is missing or unreadable
    (the lookup failed): the comparison then says nothing about them, and the run goes on."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return {str(k): v for k, v in data.items() if isinstance(v, list)} if isinstance(data, dict) else None


# --- command line -------------------------------------------------------------------------------------------------------

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("assess")
    run.add_argument("--foops-endpoint", required=True)
    run.add_argument("--oops-dir", required=True)
    rep = sub.add_parser("report")
    rep.add_argument("--untriaged-out")
    stale = sub.add_parser("stale")
    stale.add_argument("--also", help="the results of the pending pull request: not stale when they cover the release")
    sub.add_parser("pending")
    decide = sub.add_parser("merge-decision")
    decide.add_argument("--untriaged", type=int, required=True)
    decide.add_argument("--body-out")
    verdict = sub.add_parser("checks-verdict")
    verdict.add_argument("--check-runs", action="store_true", help="stdin is the REST check runs of one commit")
    plan = sub.add_parser("retry-plan")
    plan.add_argument("--check-runs", required=True, help="REST commits/<sha>/check-runs of the commit")
    plan.add_argument("--workflow-runs", required=True, help="REST actions/runs?head_sha=<sha>")
    plan.add_argument("--retries", required=True, help="the re-runs so far (a missing file: none)")
    compare = sub.add_parser("compare")
    compare.add_argument("--base", required=True, help="the results on main; a missing file means main has none")
    compare.add_argument("--out", required=True)
    compare.add_argument("--closed-by", help="JSON: issue number -> the merged pull requests that closed it (#463)")
    deploy = sub.add_parser("deploy-verdict")
    deploy.add_argument("--release", required=True, help="the commit that must be published: the latest snapshot")
    deploy.add_argument("--lenient", action="store_true",
                        help="not after a release: any successful deploy that contains it is enough (#455)")
    args = parser.parse_args(argv)

    if args.command == "pending":
        for tag in snapshots_missing(ROOT):
            print(tag)
        return 0
    if args.command == "checks-verdict":
        data = json.loads(sys.stdin.read() or "[]")
        print(checks_verdict(check_runs_buckets(data.get("check_runs", [])) if args.check_runs else data))
        return 0
    if args.command == "retry-plan":
        def read(path, default):
            try:
                return json.loads(Path(path).read_text(encoding="utf-8"))
            except (OSError, ValueError):
                return default
        print(json.dumps(retry_plan(read(args.check_runs, {}).get("check_runs", []),
                                    read(args.workflow_runs, {}).get("workflow_runs", []), read(args.retries, {}))))
        return 0
    if args.command == "deploy-verdict":
        runs = json.loads(sys.stdin.read() or "[]")
        for run in runs:
            run["covers"] = bool(run.get("headSha")) and _contains(ROOT, args.release, run["headSha"])
        print(deploy_verdict(runs, strict=not args.lenient))
        return 0
    if args.command == "assess":
        try:
            results = assess(ROOT, args.foops_endpoint, args.oops_dir)
        except SnapshotsMissing as missing:
            print(f"::error::A released version has no archived snapshot yet ({missing}), so its release is not finished. "
                  "Nothing was assessed. The snapshot job (backup-version.yml) starts the assessment once the last snapshot "
                  "of a release is in; if a snapshot failed, run that job again for its tag.", file=sys.stderr)
            return 1
        (ROOT / RESULTS).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / RESULTS).write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {RESULTS}")
        return 0
    results = json.loads((ROOT / RESULTS).read_text(encoding="utf-8"))
    if args.command == "compare":
        base = Path(args.base)
        old = json.loads(base.read_text(encoding="utf-8")) if base.is_file() else None
        closed_by = load_closed_by(args.closed_by) if args.closed_by else None
        diff = compare_results(old, results, load_triage(ROOT / TRIAGE), closed_by)
        Path(args.out).write_text(render_comparison(diff), encoding="utf-8")
        return 0
    if args.command == "merge-decision":
        decision = merge_decision(results, args.untriaged)
        if args.body_out:
            Path(args.body_out).write_text(render_merge_note(decision), encoding="utf-8")
        print("true" if decision["merge"] else "false")
        return 0
    if args.command == "stale":
        candidates = [results]
        if args.also and Path(args.also).is_file():
            candidates.append(json.loads(Path(args.also).read_text(encoding="utf-8")))
        print("true" if is_stale(released_modules(ROOT), candidates) else "false")
        return 0
    triage = load_triage(ROOT / TRIAGE)
    (ROOT / PAGE).write_text(render_page(results, triage), encoding="utf-8")
    items = untriaged(results, triage)
    if args.untriaged_out:
        Path(args.untriaged_out).write_text(render_untriaged(items) if items else "", encoding="utf-8")
    print(len(items))
    return 0


if __name__ == "__main__":
    sys.exit(main())
