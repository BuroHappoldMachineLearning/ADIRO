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

A tool that cannot be run (a service down, a build that failed) is recorded as "not assessed" for that input, never as a
pass. The results page is generated: change the triage file or this script, never the page.
"""
import argparse
import datetime
import http.client
import json
import os
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

from rdflib import Graph, Literal, Namespace
from rdflib.namespace import OWL, RDF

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


def assess(root, foops_endpoint, oops_dir):
    """Both tools on every released module, and OOPS! on the merged suite."""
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
            entry["oops"] = {"status": "not-assessed", "reason": "no archived snapshot of this release"}
        results["modules"][module["module"]] = entry
    results["suite"] = {"oops": run_oops(suite, oops_dir)}
    return results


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
             "Each released module of the suite is assessed with two external tools, re-run after every release by "
             "[`quality-assessment.yml`](https://github.com/BuroHappoldMachineLearning/ADIRO/blob/main/.github/workflows/quality-assessment.yml) "
             "([#370](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/370), [#372](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/372)):", "",
             "- [OOPS!](https://oops.linkeddata.es/) (OntOlogy Pitfall Scanner) checks a module against a catalogue of "
             "common modelling pitfalls. It is run on each module's released file, and once on the merged suite.",
             "- [FOOPS!](https://w3id.org/foops/) scores a module's published IRI against FAIR checks: persistent and "
             "versioned IRIs, licence, metadata, resolution, documentation.", "",
             "A finding is not a defect by itself. Each is triaged as **fix** (an issue tracks it), **intentional** (a "
             "design decision explains it) or **not applicable** (the check does not fit a modular suite, with the reason). "
             "The logical soundness of the suite is checked separately, on every pull request, by the reasoner.", "",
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
    not_assessed = [(m, tool, e[tool]["reason"]) for m, e in results["modules"].items() for tool in ("foops", "oops")
                    if e[tool].get("status") != "assessed"]
    if results.get("suite", {}).get("oops", {}).get("status") not in (None, "assessed"):
        not_assessed.append((SUITE, "oops", results["suite"]["oops"]["reason"]))
    if not_assessed:
        lines += ["", "Not assessed in this run:", ""] + [
            f"- {'merged suite' if m == SUITE else f'`{m}`'}, {t.upper()}: {_cell(r)}" for m, t, r in not_assessed]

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
    args = parser.parse_args(argv)

    if args.command == "assess":
        results = assess(ROOT, args.foops_endpoint, args.oops_dir)
        (ROOT / RESULTS).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / RESULTS).write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {RESULTS}")
        return 0
    results = json.loads((ROOT / RESULTS).read_text(encoding="utf-8"))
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
