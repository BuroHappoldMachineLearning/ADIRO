"""Text readings, the failed outcome and the kind of a step (#238): the terms, and CQ Group 11 of the UC-01 ORSD."""
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph, Namespace  # noqa: E402
from rdflib.collection import Collection  # noqa: E402
from rdflib.namespace import OWL, RDF, RDFS  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_uc01_competency_queries import PREFIXES, recorded_query  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
APROV = Namespace("https://w3id.org/adiro/adiro_provenance#")
PROVENANCE = Graph().parse(ROOT / "src" / "adiro_provenance.ttl", format="turtle")


def test_a_reading_is_an_inferred_entity_with_its_own_outcome_property():
    assert (APROV.TextReading, RDFS.subClassOf, APROV.InferredEntity) in PROVENANCE
    assert PROVENANCE.value(APROV.hasReadingOutcome, RDFS.domain) == APROV.TextReading
    assert PROVENANCE.value(APROV.hasReadingOutcome, RDFS.range) == APROV.AssertionOutcome
    # hasOutcome keeps its domain: a reading is not a field assertion
    assert PROVENANCE.value(APROV.hasOutcome, RDFS.domain) == APROV.FieldAssertion
    assert PROVENANCE.value(APROV.isReadingOf, RDFS.range) is None


def test_the_step_kind_is_a_property_of_a_step_with_a_closed_list_of_values():
    assert PROVENANCE.value(APROV.hasStepKind, RDFS.domain) == APROV.InferenceMeta
    assert (APROV.StepKind, OWL.oneOf, None) in PROVENANCE
    for kind in (APROV.RegionDetection, APROV.TextRecognition, APROV.FieldExtraction):
        assert (kind, RDF.type, APROV.StepKind) in PROVENANCE


RUNS = """@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:file a adprov:DrawingFile ; adprov:fileName "A101-ground-floor.pdf" .
:p1 a adprov:FilePage ; adprov:belongsToFile :file ; adprov:pageNumber 1 .
:p2 a adprov:FilePage ; adprov:belongsToFile :file ; adprov:pageNumber 2 .
:p3 a adprov:FilePage ; adprov:belongsToFile :file ; adprov:pageNumber 3 .
:d1 a admeta:DrawingSheet ; admeta:drawingIdentifier "ST-101" ; admeta:isOnPage :p1 ; admeta:contains :tb1 , :legend1 .
:tb1 a admeta:Titleblock .
:legend1 a admeta:Legend .

:run1 a prov:Activity ; prov:startedAtTime "2026-10-01T09:00:00Z"^^xsd:dateTime .
:detect1 a adprov:InferenceMeta ; adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor admeta:Titleblock ; dcterms:isPartOf :run1 ; prov:used :p1 , :p2 .
:ocr1 a adprov:InferenceMeta ; adprov:hasStepKind adprov:TextRecognition ; dcterms:isPartOf :run1 ; adprov:inferredFrom :p1 .
:r1 a adprov:TextReading ; adprov:isReadingOf :tb1 ; adprov:readText "GROUND FLOOR PLAN  ST-101"@en ; adprov:hasInferenceMeta :ocr1 .
:r2 a adprov:TextReading ; adprov:isReadingOf :p1 ; adprov:hasReadingOutcome adprov:Failed ;
    adprov:errorMessage "timeout after 60 s" ; adprov:hasInferenceMeta :ocr1 .
:r3 a adprov:TextReading ; adprov:isReadingOf :legend1 ; adprov:readText "Ground floor slab" ; adprov:hasInferenceMeta :ocr1 .

:run2 a prov:Activity ; prov:startedAtTime "2026-10-20T09:00:00Z"^^xsd:dateTime .
:ocr2 a adprov:InferenceMeta ; adprov:hasStepKind adprov:TextRecognition ; dcterms:isPartOf :run2 ; prov:used :p1 .
:r4 a adprov:TextReading ; adprov:isReadingOf :p1 ; adprov:readText "Erdgeschoss Grundriss"@de ; adprov:hasInferenceMeta :ocr2 .
"""


def rows(data, marker, *names):
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    local = lambda v: None if v is None else str(v).rsplit("#", 1)[-1]  # noqa: E731
    return {tuple(local(r[n]) for n in names) for r in graph.query(recorded_query(marker))}


def test_cq_11_1_finds_a_drawing_by_any_text_of_its_title_block_and_not_of_another_region():
    assert rows(RUNS, "# CQ 11.1", "drawing", "identifier") == {("d1", "ST-101")}
    # the legend mentions it too, but a legend is not a title block
    without_titleblock_text = "\n".join(line for line in RUNS.splitlines() if not line.startswith(":r1 "))
    assert rows(without_titleblock_text, "# CQ 11.1", "drawing", "identifier") == set()


def test_cq_11_2_gives_the_latest_reading_of_the_page_and_of_its_title_block_with_language_or_outcome():
    assert rows(RUNS, "# CQ 11.2", "target", "text", "language", "outcome", "error", "run") == {
        # the title block was read by run1 only; the page by run1 (failed) and then by run2, which is the latest
        ("tb1", "GROUND FLOOR PLAN  ST-101", "en", None, None, "run1"),
        ("p1", "Erdgeschoss Grundriss", "de", None, None, "run2"),
    }
    failed_only = RUNS.split(":run2 a prov:Activity")[0]
    assert ("p1", None, None, "Failed", "timeout after 60 s", "run1") in rows(
        failed_only, "# CQ 11.2", "target", "text", "language", "outcome", "error", "run")


def test_cq_11_2_reads_a_run_with_no_start_as_the_oldest():
    no_start = RUNS.replace(':run1 a prov:Activity ; prov:startedAtTime "2026-10-01T09:00:00Z"^^xsd:dateTime .', ":run1 a prov:Activity .")
    result = rows(no_start, "# CQ 11.2", "target", "text", "language", "outcome", "error", "run")
    assert ("tb1", "GROUND FLOOR PLAN  ST-101", "en", None, None, "run1") in result  # its only reading is kept
    assert ("p1", "Erdgeschoss Grundriss", "de", None, None, "run2") in result      # and a run with a start is later
    assert not any(r[0] == "p1" and r[5] == "run1" for r in result)


def test_cq_11_2_gives_a_later_failed_reading_over_an_earlier_text():
    later_failure = RUNS.replace(':r4 a adprov:TextReading ; adprov:isReadingOf :p1 ; adprov:readText "Erdgeschoss Grundriss"@de ;',
                                 ':r4 a adprov:TextReading ; adprov:isReadingOf :p1 ; adprov:hasReadingOutcome adprov:Failed ; adprov:errorMessage "timeout" ;')
    assert ("p1", None, None, "Failed", "timeout", "run2") in rows(
        later_failure, "# CQ 11.2", "target", "text", "language", "outcome", "error", "run")


def test_cq_11_3_lists_each_page_with_the_runs_that_processed_it():
    assert rows(RUNS, "# CQ 11.3", "number", "run", "status") == {
        ("1", "run1", "Failed"), ("1", "run2", "Read"),
        ("2", "run1", "Processed"),   # searched for a title block, its text not read
        ("3", None, "NotProcessed"),  # no step used it
    }


def test_cq_11_3_reports_a_page_whose_step_failed_as_failed():
    failed = RUNS + ':detect2 a adprov:InferenceMeta ; adprov:hasStepKind adprov:RegionDetection ; dcterms:isPartOf :run2 ; prov:used :p3 ; adprov:errorMessage "timeout" .\n'
    assert ("3", "run2", "Failed") in rows(failed, "# CQ 11.3", "number", "run", "status")


def test_cq_11_4_lists_the_pages_searched_for_a_title_block_with_none_detected():
    # page 2 was searched and holds no drawing; page 1 has its title block; page 3 was never searched
    assert rows(RUNS, "# CQ 11.4", "file", "number") == {("file", "2")}
    # a text recognition that used a page is not a search for a title block
    assert rows(RUNS.replace("prov:used :p1 , :p2 .", "prov:used :p1 ."), "# CQ 11.4", "file", "number") == set()


def test_cq_11_4_leaves_out_a_page_searched_only_for_another_class():
    # page 3 was searched only by a step that looks for printed drawing numbers (#379)
    other = RUNS + (
        ":match1 a adprov:InferenceMeta ; adprov:hasStepKind adprov:RegionDetection ;"
        " adprov:looksFor adsym:DrawingIdentifierMention ; dcterms:isPartOf :run2 ; prov:used :p3 .\n"
    )
    assert rows("@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .\n" + other, "# CQ 11.4", "file", "number") == {("file", "2")}
    # a step that looks for both classes states each, and is read as a search for a title block
    both = other.replace("adprov:looksFor adsym:DrawingIdentifierMention ;", "adprov:looksFor adsym:DrawingIdentifierMention , admeta:Titleblock ;")
    assert rows("@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .\n" + both, "# CQ 11.4", "file", "number") == {("file", "2"), ("file", "3")}


def test_cq_11_4_leaves_out_a_region_detection_that_states_nothing_it_looks_for():
    # every region detection recorded before looksFor existed (adiro_provenance 2.3.x): its pages drop out of CQ 11.4,
    # and the data checks warn of the step (data-validation/steps.shacl.ttl) (#379)
    unstated = RUNS.replace("adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor admeta:Titleblock ;",
                            "adprov:hasStepKind adprov:RegionDetection ;")
    assert unstated != RUNS
    assert rows(unstated, "# CQ 11.4", "file", "number") == set()


def test_a_step_names_the_class_it_looks_for_with_no_range():
    assert PROVENANCE.value(APROV.looksFor, RDFS.domain) == APROV.InferenceMeta
    # a class as a value is punning: a range would type every such class (#348, condition 1)
    assert PROVENANCE.value(APROV.looksFor, RDFS.range) is None


def test_cq_11_4_leaves_out_a_detection_that_failed():
    failed = RUNS.replace("prov:used :p1 , :p2 .", 'prov:used :p1 , :p2 ; adprov:errorMessage "timeout after 60 s" .')
    assert rows(failed, "# CQ 11.4", "file", "number") == set()


def test_a_step_can_record_that_it_failed():
    domain = PROVENANCE.value(APROV.errorMessage, RDFS.domain)
    assert set(Collection(PROVENANCE, PROVENANCE.value(domain, OWL.unionOf))) == {APROV.InferredEntity, APROV.InferenceMeta}


HISTORY = """@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:d a admeta:DrawingSheet ; admeta:drawingIdentifier "ST-101" .
:read1 a adprov:InferenceMeta ; adprov:inferredWith :llm ; adprov:inferredAt "2026-10-01T09:00:00Z"^^xsd:dateTime .
:a1 a adprov:FieldAssertion ; adprov:assertedAbout :d ; adprov:assertsFieldKind admeta:DrawingTitleField ;
    adprov:hasLiteralValue "Ground floor plan" ; adprov:hasInferenceMeta :read1 .
:byHand a adprov:InferenceMeta ; adprov:inferredBy :reviewer ; adprov:inferredAt "2026-10-02T10:00:00Z"^^xsd:dateTime .
:a2 a adprov:FieldAssertion ; adprov:assertedAbout :d ; adprov:assertsFieldKind admeta:DrawingTitleField ;
    adprov:hasLiteralValue "Ground Floor Plan" ; adprov:hasInferenceMeta :byHand ; adprov:supersedes :a1 ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .
"""


def test_cq_10_3_shows_a_models_value_then_the_accepted_correction_that_supersedes_it():
    graph = Graph().parse(data=PREFIXES + HISTORY, format="turtle")
    local = lambda v: None if v is None else str(v).rsplit("#", 1)[-1]  # noqa: E731
    result = [(local(r.assertion), str(r.value), local(r.model), local(r.agent), local(r.acceptance),
               local(r.acceptedBy), local(r.supersededBy)) for r in graph.query(recorded_query("# CQ 10.3"))]
    assert result == [
        ("a1", "Ground floor plan", "llm", None, "Pending", None, "a2"),
        ("a2", "Ground Floor Plan", None, "reviewer", "Accepted", "reviewer", None),
    ]
