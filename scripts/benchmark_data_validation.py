#!/usr/bin/env python3
"""
Time the data checks on a synthetic drawing set, with each engine (#421).

A real drawing set holds hundreds of drawings, and the checks must run over it in under a minute. This script generates a
set of N drawings that exercises every rule, and times `scripts/validate_data.py`'s engines on it:

    uv run --with pyshacl python scripts/benchmark_data_validation.py 160 640 1000
    uv run --with pyshacl python scripts/benchmark_data_validation.py --engine pyshacl 40
    uv run --with pyshacl python scripts/benchmark_data_validation.py --write set.ttl 160    # only write the set

It is opt-in, never run by CI: the times depend on the machine. It prints, for each size, the number of data triples, the
seconds spent building the merged graph (filtering the data, merging the modules, reading the shapes) and the seconds the
engine took (Jena's include starting the JVM and reading the files), and the number of results. pyshacl's run time grows
much faster than Jena's: --engine pyshacl above 160 drawings takes hours.

Each drawing has two layouts; a title block with three assertions (one rejected and superseded, one accepted written with
the old names of the assertion terms, one pending type assertion); an inline reference with a drawing-number mention and a
layout-number mention, their two target assertions and the promoted edges; a reference symbol holding a standalone
reference; a region-detection step; a file; and one run per 10 drawings. Every fifth drawing has a NotAttempted assertion
that names what it depended on. Drawings 0-14 of every 50 each carry one of the DEFECTS, so every SPARQL rule has focus
nodes and at least one result once the set has 15 drawings or more. The release shapes run too, with the allowlist
PUBLIC_HOSTS.
"""
import argparse
import sys
import time
from pathlib import Path

from rdflib import Graph

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_data as vd  # noqa: E402

PUBLIC_HOSTS = ["tile.loc.gov"]
DEFECTS = (
    "duplicated layout number",
    "supersession of another subject and kind",
    "supersession cycle",
    "NotAttempted with no link",
    "misspelt type value",
    "literal type value",
    "deprecated type value",
    "two drawing targets in force",
    "layout target on another drawing",
    "supersession across layout numbers",
    "bare mention on its own page",
    "misspelt looksFor",
    "address not on the allowlist",
    "two denotesDrawingSheet targets",
    "value and outcome, accepted without acceptedBy",
)
PREFIXES = """@prefix : <https://ex.org/set#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .
@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
"""


def defect(i):
    """The defect drawing i carries: an index into DEFECTS, or None."""
    k = i % 50
    return k if k < len(DEFECTS) else None


def drawing(i, n):
    """The Turtle of drawing i of a set of n."""
    k = defect(i)
    j, other = (i + 1) % n, (i + 2) % n  # the drawing its reference names, and another one
    second_layout = "1" if k == 0 else "2"
    type_value = {4: "adprov:hasValueEntity adsym:ReferenceSymbl", 5: 'adprov:hasLiteralValue "Titleblock"',
                  6: "adprov:hasValueEntity admeta:DrawingIdentifierMention"}.get(k, "adprov:hasValueEntity admeta:Titleblock")
    layout_target = f":d{other}-l1" if k == 8 else f":d{j}-l1"
    looks_for = "admeta:TitleBlock" if k == 11 else "admeta:Titleblock"
    host = "intranet.example.com" if k == 12 else "tile.loc.gov"
    denotes = f":d{j} , :d{other}" if k == 13 else f":d{j}"
    out = [f"""
:d{i} a admeta:DrawingSheet ; admeta:isAuthoredBy :author ; admeta:drawingIdentifier "S{i}" ; admeta:isOnPage :p{i} ;
    admeta:hasLayout :d{i}-l1 , :d{i}-l2 ; admeta:contains :tb{i} , :ref{i} .
:d{i}-l1 a admeta:Layout ; admeta:layoutIdentifier "1" ; adsym:hasReferenceSymbol :sym{i} .
:d{i}-l2 a admeta:Layout ; admeta:layoutIdentifier "{second_layout}" .
:tb{i} a admeta:Titleblock .
:tb{i}-a1 a adprov:Assertion ; adprov:assertedAbout :tb{i} ; adprov:hasAssertionKind admeta:DrawingTitleField ;
    adprov:hasLiteralValue "Plan {i}" ; adprov:hasAcceptance adprov:Rejected ; adprov:hasInferenceMeta :step{i} .
:tb{i}-a2 a adprov:FieldAssertion ; adprov:assertedAbout :tb{i} ; adprov:assertsFieldKind admeta:DrawingTitleField ;
    adprov:hasLiteralValue "Plan {i}." ; adprov:supersedes :tb{i}-a1 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .
:tb{i}-a3 a adprov:Assertion ; adprov:assertedAbout :tb{i} ; adprov:hasAssertionKind adprov:DetectedType ; {type_value} ;
    adprov:hasAcceptance adprov:Pending ; adprov:hasInferenceMeta :step{i} .
:ref{i} a adsym:InlineLayoutDrawingReference ; admeta:contains :ref{i}-dn , :ref{i}-ln ; adsym:referencesLayout {layout_target} .
:ref{i}-dn a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet {denotes} .
:ref{i}-ln a adsym:LayoutIdentifierMention .
:ref{i}-t1 a adprov:Assertion ; adprov:assertedAbout :ref{i}-dn ; adprov:hasSource :ref{i}-dn ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
    adprov:hasValueEntity :d{j} ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :rule .
:ref{i}-t2 a adprov:Assertion ; adprov:assertedAbout :ref{i} ; adprov:hasSource :ref{i}-ln ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity {layout_target} ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :rule .
:sym{i} a adsym:ReferenceSymbol ; admeta:contains :sym{i}-sr .
:sym{i}-sr a adsym:StandaloneDrawingReference ; adsym:denotesDrawingSheet :d{j} .
:step{i} a adprov:InferenceMeta ; adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor {looks_for} ; prov:used :p{i} ;
    prov:startedAtTime "2026-11-02T10:{i % 60:02d}:00Z"^^xsd:dateTime ; adprov:inferredAt "2026-11-02T11:{i % 60:02d}:00Z"^^xsd:dateTime ;
    dcterms:isPartOf :run{i // 10} .
:file{i} a adprov:DrawingFile ; adprov:sourceLocation "https://{host}/set/{i}.pdf"^^xsd:anyURI .
"""]
    if i % 10 == 0:
        out.append(f""":run{i // 10} prov:startedAtTime "2026-11-02T09:00:00Z"^^xsd:dateTime ;
    prov:endedAtTime "2026-11-02T18:00:00Z"^^xsd:dateTime .
""")
    if i % 5 == 0 or k == 3:
        used = "" if k == 3 else f" ; prov:used :tb{i}-a2"
        out.append(f""":tb{i}-na a adprov:Assertion ; adprov:assertedAbout :tb{i} ; adprov:hasAssertionKind admeta:ClientField ;
    adprov:hasOutcome adprov:NotAttempted ; adprov:hasInferenceMeta :step{i}-na .
:step{i}-na a adprov:InferenceMeta ; adprov:hasStepKind adprov:TextRecognition{used} .
""")
    if k == 1:  # another subject and another kind: both branches of the rule's UNION match
        out.append(f""":tb{i}-x a adprov:Assertion ; adprov:assertedAbout :tb{i} ; adprov:hasAssertionKind admeta:DrawingTitleField ;
    adprov:hasLiteralValue "Plan" ; adprov:supersedes :ref{i}-t1 .
""")
    if k == 2:
        out.append(f":tb{i}-a1 adprov:supersedes :tb{i}-a2 .\n")
    if k == 7:
        out.append(f""":ref{i}-t1b a adprov:Assertion ; adprov:assertedAbout :ref{i}-dn ; adprov:hasSource :ref{i}-dn ;
    adprov:hasAssertionKind adsym:ReferencedDrawingField ; adprov:hasValueEntity :d{other} ; adprov:hasAcceptance adprov:Accepted ;
    adprov:acceptedBy :reviewer .
""")
    if k == 9:
        out.append(f""":ref{i} admeta:contains :ref{i}-ln2 . :ref{i}-ln2 a adsym:LayoutIdentifierMention .
:ref{i}-t3 a adprov:Assertion ; adprov:assertedAbout :ref{i} ; adprov:hasSource :ref{i}-ln2 ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :d{j}-l2 ; adprov:supersedes :ref{i}-t2 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .
""")
    if k == 10:
        out.append(f""":d{i} admeta:contains :bare{i} . :bare{i} a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :d{i} .
""")
    if k == 14:
        out.append(f""":tb{i}-v a adprov:Assertion ; adprov:assertedAbout :tb{i} ; adprov:hasAssertionKind admeta:ClientField ;
    adprov:hasLiteralValue "Client" ; adprov:hasOutcome adprov:Empty ; adprov:hasAcceptance adprov:Accepted .
""")
    return "".join(out)


def generate(n):
    """A synthetic drawing set of n drawings, as an rdflib Graph."""
    return Graph().parse(data=PREFIXES + "".join(drawing(i, n) for i in range(n)), format="turtle")


def time_engine(data, engine):
    """(seconds to build the merged graph, seconds the engine took, the results) of one run on the release shapes."""
    start = time.perf_counter()
    data_graph, shapes_graph, _ = vd.prepare(data, public_hosts=PUBLIC_HOSTS)
    built = time.perf_counter()
    report = vd.run_pyshacl(data_graph, shapes_graph) if engine == "pyshacl" else vd.run_jena(data_graph, shapes_graph)
    done = time.perf_counter()
    return built - start, done - built, vd.results_from_report(report)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("sizes", nargs="+", type=int, help="numbers of drawings")
    parser.add_argument("--engine", action="append", choices=vd.ENGINES,
                        help="an engine to time (repeatable; default: jena)")
    parser.add_argument("--write", help="write the generated set (of the first size) to this Turtle file, and time nothing")
    args = parser.parse_args(argv)
    if args.write:
        generate(args.sizes[0]).serialize(destination=args.write, format="turtle")
        return 0
    engines = args.engine or ["jena"]
    print("| Drawings | Data triples | Engine | Build (s) | Engine (s) | Results |")
    print("|---|---|---|---|---|---|")
    for n in args.sizes:
        data = generate(n)
        for engine in engines:
            build, run, results = time_engine(data, engine)
            print(f"| {n:,} | {len(data):,} | {engine} | {build:.1f} | {run:.1f} | {len(results):,} |", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
