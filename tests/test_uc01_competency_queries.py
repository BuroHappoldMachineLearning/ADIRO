"""The UC-01 competency queries that the ORSD records (#179, #69): each runs against small data and gives the answer it claims."""
import re
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ORSD = ROOT / "docs" / "specification" / "use-cases" / "UC-01" / "UC-01-Titleblock-Based Drawing Search.md"
PREFIXES = (
    "@prefix : <https://ex.org/d#> .\n"
    "@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .\n"
    "@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .\n"
)


def recorded_query(marker):
    """The fenced SPARQL block of the ORSD that contains `marker`."""
    for block in re.findall(r"```sparql\n(.*?)```", ORSD.read_text(encoding="utf-8"), re.S):
        if marker in block:
            return block
    raise AssertionError(f"the ORSD records no SPARQL block with {marker!r}")


def run(query, data):
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    return {str(row[0]).rsplit("#", 1)[-1] for row in graph.query(query)}


def test_cq_4_4_lists_the_drawings_with_no_recorded_author():
    query = recorded_query("# CQ 4.4")
    data = """:a a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith .
:b a admeta:DrawingSheet .
:c a admeta:DrawingSheet ; admeta:isCheckedBy :achen .
:d a admeta:DrawingSheet ; admeta:hasRevision :rd .
:rd a admeta:DrawingRevision ; admeta:isAuthoredBy :jsmith .
:e a admeta:DrawingSheet ; admeta:hasRevision :re .
:re a admeta:DrawingRevision ; admeta:isCheckedBy :achen .
:stray a admeta:DrawingRevision ; admeta:isAuthoredBy :jsmith .
"""
    # b has nobody, c has a checker but no author, e has a revision with a checker but no author; d has no author of its own
    # but a revision's author counts; a revision is not a drawing, and one not linked to a drawing counts for none
    assert run(query, data) == {"b", "c", "e"}


def test_cq_4_5_is_cq_4_4_with_the_checker_or_the_approver():
    query = """SELECT ?drawing WHERE {
  ?drawing a <https://w3id.org/adiro/adiro_drawing_metadata#DrawingSheet> .
  FILTER NOT EXISTS { ?drawing <https://w3id.org/adiro/adiro_drawing_metadata#isCheckedBy> ?person }
}"""
    # the revision fallback is for the author only: a checker on a revision does not make the drawing checked
    data = ":a a admeta:DrawingSheet ; admeta:isCheckedBy :achen .\n:b a admeta:DrawingSheet ; admeta:hasRevision :r .\n:r a admeta:DrawingRevision ; admeta:isCheckedBy :achen .\n"
    assert run(query, data) == {"b"}


def test_cq_3_4_finds_the_table_a_revision_was_read_from():
    query = recorded_query("# CQ 3.4")
    data = """:t1 a admeta:RevisionTable ; admeta:assertsRevision :ra , :rb .
:t2 a admeta:RevisionTable ; admeta:assertsRevision :rc .
:ra a admeta:DrawingRevision ; admeta:revisionCode "A" .
:rb a admeta:DrawingRevision ; admeta:revisionCode "B" .
:rc a admeta:DrawingRevision ; admeta:revisionCode "C" .
"""
    assert run(query, data) == {"t1"}


def test_cq_2_4_finds_the_drawings_filed_under_another_project_than_their_title_block_names():
    query = recorded_query("# CQ 2.4")
    data = """:t1 a admeta:Titleblock ; admeta:assertsMetadataFor :a ; admeta:assertsProject :p1 .
:a a admeta:DrawingSheet ; admeta:belongsToProject :p1 .
:t2 a admeta:Titleblock ; admeta:assertsMetadataFor :b ; admeta:assertsProject :p1 .
:b a admeta:DrawingSheet ; admeta:belongsToProject :p2 .
:t3 a admeta:Titleblock ; admeta:assertsMetadataFor :c ; admeta:assertsProject :p1 .
:c a admeta:DrawingSheet .
"""
    # a agrees, b is filed under p2 while its title block names p1; c is not filed under any project, so nothing to compare
    assert run(query, data) == {"b"}


def test_cq_8_4_finds_the_drawings_filed_in_another_package_than_their_title_block_names():
    query = recorded_query("# CQ 8.4")
    data = """:t1 a admeta:Titleblock ; admeta:assertsMetadataFor :a ; admeta:assertsPackage :v3 .
:a a admeta:DrawingSheet ; admeta:belongsToPackage :v3 .
:t2 a admeta:Titleblock ; admeta:assertsMetadataFor :b ; admeta:assertsPackage :v3 .
:b a admeta:DrawingSheet ; admeta:belongsToPackage :v4 .
:t3 a admeta:Titleblock ; admeta:assertsMetadataFor :c .
:c a admeta:DrawingSheet ; admeta:belongsToPackage :v4 .
"""
    # b is filed in v4 while its title block names v3; c's title block names no package, so there is nothing to compare
    assert run(query, data) == {"b"}


def test_cq_9_1_gives_the_file_and_the_page_of_a_drawing():
    query = recorded_query("# CQ 9.1")
    data = """:d a admeta:DrawingSheet ; admeta:drawingIdentifier "ST-101" ; admeta:isOnPage :p3 .
:p3 a adprov:FilePage ; adprov:pageNumber 3 ; adprov:belongsToFile :f .
:f a adprov:DrawingFile ; adprov:fileName "A101-ground-floor.pdf" .
:other a admeta:DrawingSheet ; admeta:drawingIdentifier "ST-102" ; admeta:isOnPage :p4 .
:p4 a adprov:FilePage ; adprov:pageNumber 4 ; adprov:belongsToFile :f .
"""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    assert {(str(r[0]), int(r[1])) for r in graph.query(query)} == {("A101-ground-floor.pdf", 3)}


def test_cq_9_3_lists_the_files_that_hold_more_than_one_drawing():
    query = recorded_query("# CQ 9.3")
    data = """:a a admeta:DrawingSheet ; admeta:isOnPage :pa .
:b a admeta:DrawingSheet ; admeta:isOnPage :pb .
:c a admeta:DrawingSheet ; admeta:isOnPage :pc .
:pa a adprov:FilePage ; adprov:belongsToFile :many .
:pb a adprov:FilePage ; adprov:belongsToFile :many .
:pc a adprov:FilePage ; adprov:belongsToFile :single .
"""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    assert {(str(r[0]).rsplit("#", 1)[-1], int(r[1])) for r in graph.query(query)} == {("many", 2)}


def test_cq_9_5_finds_where_a_file_was_obtained_from_through_the_files_it_was_made_from():
    query = recorded_query("# CQ 9.5")
    data = """@prefix prov: <http://www.w3.org/ns/prov#> .
:d a admeta:DrawingSheet ; admeta:drawingIdentifier "ST-101" ; admeta:isOnPage :p .
:p a adprov:FilePage ; adprov:belongsToFile :png .
:png a adprov:DrawingFile ; prov:wasDerivedFrom :tif ;
    adprov:storageLocation "https://storage.example.org/0001.png" .
:tif a adprov:DrawingFile ; adprov:sourceLocation "https://tile.loc.gov/0001.tif" ;
    adprov:sourcePage "https://www.loc.gov/item/x/" .
"""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    rows = {(str(r[1]).rsplit("#", 1)[-1], str(r[2]), str(r[3])) for r in graph.query(query)}
    assert rows == {("tif", "https://tile.loc.gov/0001.tif", "https://www.loc.gov/item/x/")}
    # a file with its own origin is found with no derivation at all
    direct = data.replace(":png a adprov:DrawingFile ; prov:wasDerivedFrom :tif ;", ":png a adprov:DrawingFile ; adprov:sourceLocation \"https://example.org/set.pdf\" ;")
    graph = Graph().parse(data=PREFIXES + direct, format="turtle")
    assert {str(r[1]).rsplit("#", 1)[-1] for r in graph.query(query)} == {"png"}


def test_cq_4_6_says_why_a_drawing_has_no_author():
    data = """:printed a admeta:DrawingSheet .
:a1 a adprov:Assertion ; adprov:assertedAbout :printed ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:NotPrinted .
:blank a admeta:DrawingSheet .
:a2 a adprov:Assertion ; adprov:assertedAbout :blank ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:Empty .
:waiting a admeta:DrawingSheet .
:a3 a adprov:Assertion ; adprov:assertedAbout :waiting ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasLiteralValue "J. Smith" .
:unseen a admeta:DrawingSheet .
:retried a admeta:DrawingSheet .
:old a adprov:Assertion ; adprov:assertedAbout :retried ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:NotFound .
:newer a adprov:Assertion ; adprov:assertedAbout :retried ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:Illegible ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer ; adprov:supersedes :old .
:done a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith .
"""
    rows = cq_4_6(data)
    reasons = {d: r for d, _, _, r in rows}
    assert len(rows) == len(reasons), "one row per drawing here"
    # an accepted assertion decides (the one it supersedes is not read), a value awaiting acceptance is Pending, no assertion is NotProcessed
    assert reasons == {"printed": "NotPrinted", "blank": "Empty", "waiting": "Pending", "unseen": "NotProcessed", "retried": "Illegible"}


@pytest.mark.parametrize("outcome", ["Failed", "Inconclusive", "NotAttempted"])
def test_cq_4_6_reports_the_outcomes_of_the_extraction_itself_as_the_reason(outcome):
    # #352, #353: the outcomes that are the extraction's own, not ground-truth statuses, are reasons the ORSD names
    data = f""":d a admeta:DrawingSheet .
:a a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:{outcome} .
"""
    assert cq_4_6(data) == [("d", "d", "Pending", outcome)]


def cq_4_6(data):
    """Every row of the recorded CQ 4.6 query, as (drawing, subject, acceptance, reason), local names, sorted: a list, so
    a change that multiplies the rows is seen."""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    local = lambda term: "" if term is None else str(term).rsplit("#", 1)[-1]  # noqa: E731
    return sorted((local(r.drawing), local(r.subject), local(r.acceptance), local(r.reason)) for r in graph.query(recorded_query("# CQ 4.6")))


def test_cq_4_6_reports_a_rejected_assertion_as_rejected_with_its_value_or_outcome():
    # #219: a rejected value was reported Pending, and a rejected NotPrinted as a finding that the drawing names no author
    data = """:rejected a admeta:DrawingSheet .
:a1 a adprov:Assertion ; adprov:assertedAbout :rejected ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasValueEntity :candidate ; adprov:hasAcceptance adprov:Rejected .
:rejectedAbsence a admeta:DrawingSheet .
:a2 a adprov:Assertion ; adprov:assertedAbout :rejectedAbsence ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:NotPrinted ; adprov:hasAcceptance adprov:Rejected .
:acceptedAbsence a admeta:DrawingSheet .
:a3 a adprov:Assertion ; adprov:assertedAbout :acceptedAbsence ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:NotPrinted ; adprov:hasAcceptance adprov:Accepted .
:explicitPending a admeta:DrawingSheet .
:a4 a adprov:Assertion ; adprov:assertedAbout :explicitPending ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasLiteralValue "J. Smith" ; adprov:hasAcceptance adprov:Pending .
:notPromoted a admeta:DrawingSheet .
:a5 a adprov:Assertion ; adprov:assertedAbout :notPromoted ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasValueEntity :jsmith ; adprov:hasAcceptance adprov:Accepted .
:promoted a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith .
:a6 a adprov:Assertion ; adprov:assertedAbout :promoted ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasValueEntity :jsmith ; adprov:hasAcceptance adprov:Accepted .
"""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    result = list(graph.query(recorded_query("# CQ 4.6")))
    rows = {str(r.drawing).rsplit("#", 1)[-1]: r for r in result}
    assert len(result) == len(rows), "one row per drawing here"
    assert {d: (str(r.acceptance), str(r.reason)) for d, r in rows.items()} == {
        "rejected": ("Rejected", "Rejected"),
        "rejectedAbsence": ("Rejected", "Rejected"),
        "acceptedAbsence": ("Accepted", "NotPrinted"),
        "explicitPending": ("Pending", "Pending"),
        "notPromoted": ("Accepted", "AcceptedNotPromoted"),
    }  # a drawing whose author is already promoted is not listed
    # the rejected value and outcome stay visible for inspection
    assert str(rows["rejected"].value).endswith("#candidate") and rows["rejected"].outcome is None
    assert str(rows["rejectedAbsence"].outcome) == "NotPrinted"


def test_cq_4_6_reads_the_assertions_about_the_revisions_one_row_each():
    # #219: an assertion about a revision was missed, and the drawing reported NotProcessed
    data = """:d a admeta:DrawingSheet ; admeta:hasRevision :rb , :rc .
:rb a admeta:DrawingRevision .
:rc a admeta:DrawingRevision .
:ab a adprov:Assertion ; adprov:assertedAbout :rb ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:Illegible .
:ac a adprov:Assertion ; adprov:assertedAbout :rc ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasLiteralValue "A. Chen" .
:own a admeta:DrawingSheet ; admeta:hasRevision :ro .
:ro a admeta:DrawingRevision .
:ao a adprov:Assertion ; adprov:assertedAbout :own ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:NotFound .
:none a admeta:DrawingSheet ; admeta:hasRevision :rn .
:rn a admeta:DrawingRevision .
"""
    assert cq_4_6(data) == [
        ("d", "rb", "Pending", "Illegible"),
        ("d", "rc", "Pending", "Pending"),
        ("none", "", "", "NotProcessed"),
        ("own", "own", "Pending", "NotFound"),
    ]


def test_cq_4_6_reports_an_assertion_with_nothing_to_promote_and_shows_a_disagreement():
    # review of #222: an accepted assertion with no value is NoValue, not AcceptedNotPromoted (it can never be promoted);
    # an assertion that records two values or two statuses (malformed) gives a row for each, so the disagreement is seen
    data = """:empty a admeta:DrawingSheet .
:a1 a adprov:Assertion ; adprov:assertedAbout :empty ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasAcceptance adprov:Accepted .
:bare a admeta:DrawingSheet .
:a2 a adprov:Assertion ; adprov:assertedAbout :bare ; adprov:hasAssertionKind admeta:DrawnByField .
:twoStatuses a admeta:DrawingSheet .
:a3 a adprov:Assertion ; adprov:assertedAbout :twoStatuses ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasLiteralValue "J. Smith" ; adprov:hasAcceptance adprov:Pending , adprov:Accepted .
"""
    assert cq_4_6(data) == [
        ("bare", "bare", "Pending", "NoValue"),
        ("empty", "empty", "Accepted", "NoValue"),
        ("twoStatuses", "twoStatuses", "Accepted", "AcceptedNotPromoted"),
        ("twoStatuses", "twoStatuses", "Pending", "Pending"),
    ]


def test_the_promotion_gives_a_direct_statement_only_for_an_accepted_assertion_with_a_value():
    from rdflib import Namespace

    query = recorded_query("# Promotion")
    data = """:kindTitle adprov:mapsToProperty admeta:drawingTitle .
:kindAuthor adprov:mapsToProperty admeta:isAuthoredBy .
:accepted a adprov:Assertion ; adprov:assertedAbout :d1 ; adprov:hasAssertionKind :kindTitle ; adprov:hasAcceptance adprov:Accepted ; adprov:hasLiteralValue "Ground floor plan" .
:entity a adprov:Assertion ; adprov:assertedAbout :d1 ; adprov:hasAssertionKind :kindAuthor ; adprov:hasAcceptance adprov:Accepted ; adprov:hasValueEntity :jsmith .
:pending a adprov:Assertion ; adprov:assertedAbout :d2 ; adprov:hasAssertionKind :kindTitle ; adprov:hasAcceptance adprov:Pending ; adprov:hasLiteralValue "Not yet" .
:rejected a adprov:Assertion ; adprov:assertedAbout :d2 ; adprov:hasAssertionKind :kindTitle ; adprov:hasAcceptance adprov:Rejected ; adprov:hasLiteralValue "Wrong" .
:absent a adprov:Assertion ; adprov:assertedAbout :d3 ; adprov:hasAssertionKind :kindAuthor ; adprov:hasAcceptance adprov:Accepted ; adprov:hasOutcome adprov:NotPrinted .
:old a adprov:Assertion ; adprov:assertedAbout :d4 ; adprov:hasAssertionKind :kindTitle ; adprov:hasAcceptance adprov:Accepted ; adprov:hasLiteralValue "Old title" .
:new a adprov:Assertion ; adprov:assertedAbout :d4 ; adprov:hasAssertionKind :kindTitle ; adprov:hasAcceptance adprov:Accepted ; adprov:hasLiteralValue "Corrected title" ; adprov:supersedes :old .
"""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    promoted = {(str(s).rsplit("#", 1)[-1], str(p).rsplit("#", 1)[-1], str(o).rsplit("#", 1)[-1]) for s, p, o in graph.query(query)}
    assert promoted == {("d1", "drawingTitle", "Ground floor plan"), ("d1", "isAuthoredBy", "jsmith"), ("d4", "drawingTitle", "Corrected title")}


def test_the_promotion_writes_the_type_of_a_detection_only_from_an_accepted_type_assertion():
    """DetectedType maps to rdf:type, so the same promotion query writes a detected entity's type (#348, #376)."""
    from rdflib import RDF

    data = """@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
:accepted a adprov:Assertion ; adprov:assertedAbout :det1 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasAcceptance adprov:Accepted ; adprov:hasValueEntity admeta:Titleblock .
:pending a adprov:Assertion ; adprov:assertedAbout :det2 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasAcceptance adprov:Pending ; adprov:hasValueEntity adsym:ReferenceSymbol .
:rejected a adprov:Assertion ; adprov:assertedAbout :det3 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasAcceptance adprov:Rejected ; adprov:hasValueEntity adsym:ReferenceSymbol .
"""
    graph = Graph().parse(str(ROOT / "src" / "adiro_provenance.ttl"), format="turtle")
    graph.parse(data=PREFIXES + data, format="turtle")
    promoted = {(str(s).rsplit("#", 1)[-1], p, str(o).rsplit("#", 1)[-1]) for s, p, o in graph.query(recorded_query("# Promotion"))}
    assert promoted == {("det1", RDF.type, "Titleblock")}


# --- supersession takes effect when the superseding assertion is accepted, through a chain (#221) --------------------
TITLE = ":kindTitle adprov:mapsToProperty admeta:drawingTitle .\n"
ACCEPTED = "adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer"


def promoted_titles(data):
    graph = Graph().parse(data=PREFIXES + TITLE + data, format="turtle")
    return {str(o) for _, _, o in graph.query(recorded_query("# Promotion"))}


def assertion(name, about, rest):
    return f":{name} a adprov:Assertion ; adprov:assertedAbout :{about} ; adprov:hasAssertionKind :kindTitle ; {rest} .\n"


@pytest.mark.parametrize("b, promoted", [
    ('adprov:hasAcceptance adprov:Pending ; adprov:hasLiteralValue "First Floor Plan"', {"Ground Floor Plan"}),
    ('adprov:hasAcceptance adprov:Rejected ; adprov:hasLiteralValue "First Floor Plan"', {"Ground Floor Plan"}),
    ('adprov:hasLiteralValue "First Floor Plan"', {"Ground Floor Plan"}),  # no acceptance recorded: Pending
    (f'{ACCEPTED} ; adprov:hasLiteralValue "First Floor Plan"', {"First Floor Plan"}),
    (f"{ACCEPTED} ; adprov:hasOutcome adprov:NotPrinted", set()),  # an accepted outcome-only replacement withdraws the value
])
def test_supersession_takes_effect_when_the_new_assertion_is_accepted(b, promoted):
    a = assertion("a", "d", f'{ACCEPTED} ; adprov:hasLiteralValue "Ground Floor Plan"')
    assert promoted_titles(a + assertion("b", "d", f"{b} ; adprov:supersedes :a")) == promoted


def test_a_rejected_value_is_withdrawn_without_a_replacement():
    a = assertion("a", "d", 'adprov:hasAcceptance adprov:Rejected ; adprov:hasLiteralValue "Ground Floor Plan"')
    b = assertion("b", "d", 'adprov:hasAcceptance adprov:Pending ; adprov:hasLiteralValue "First Floor Plan" ; adprov:supersedes :a')
    assert promoted_titles(a + b) == set()


def test_an_accepted_correction_withdraws_the_whole_chain_it_ends():
    a = assertion("a", "d", f'{ACCEPTED} ; adprov:hasLiteralValue "A"')
    for middle in ("adprov:hasAcceptance adprov:Pending", "adprov:hasAcceptance adprov:Rejected", ACCEPTED):
        b = assertion("b", "d", f'{middle} ; adprov:hasLiteralValue "B" ; adprov:supersedes :a')
        c = assertion("c", "d", f'{ACCEPTED} ; adprov:hasLiteralValue "C" ; adprov:supersedes :b')
        assert promoted_titles(a + b + c) == {"C"}, middle
    # until the end of the chain is accepted, the latest accepted assertion before it stays in force
    b = assertion("b", "d", f'{ACCEPTED} ; adprov:hasLiteralValue "B" ; adprov:supersedes :a')
    c = assertion("c", "d", 'adprov:hasAcceptance adprov:Pending ; adprov:hasLiteralValue "C" ; adprov:supersedes :b')
    assert promoted_titles(a + b + c) == {"B"}


def test_cq_4_6_reads_an_assertion_superseded_only_by_an_unaccepted_one():
    data = """:d a admeta:DrawingSheet .
:old a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:NotFound .
:new a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:Illegible ;
    adprov:hasAcceptance adprov:Rejected ; adprov:supersedes :old .
"""
    assert cq_4_6(data) == [("d", "d", "Pending", "NotFound"), ("d", "d", "Rejected", "Rejected")]


def test_a_table_asserts_every_revision_it_lists_and_the_ontology_declares_the_property():
    ontology = Graph().parse(str(ROOT / "src" / "adiro_drawing_metadata.ttl"), format="turtle")
    names = {str(s).rsplit("#", 1)[-1] for s in ontology.subjects()}
    assert {"assertsRevision", "assertsProject", "assertsPackage", "isAuthoredBy", "isCheckedBy", "isApprovedBy"} <= names


def test_cq_3_5_lists_the_drawings_with_no_recorded_issue_date():
    # #401: CQ 4.4 asked of the issue date
    query = recorded_query("# CQ 3.5")
    data = """:a a admeta:DrawingSheet ; admeta:issueDate "2022-09-01"^^<http://www.w3.org/2001/XMLSchema#date> .
:b a admeta:DrawingSheet .
:c a admeta:DrawingSheet ; admeta:hasRevision :rc .
:rc a admeta:DrawingRevision ; admeta:issueDate "2024-01-15"^^<http://www.w3.org/2001/XMLSchema#date> .
:d a admeta:DrawingSheet ; admeta:hasRevision :rd .
:rd a admeta:DrawingRevision ; admeta:revisionCode "A" .
:stray a admeta:DrawingRevision ; admeta:issueDate "2024-01-15"^^<http://www.w3.org/2001/XMLSchema#date> .
"""
    # only the drawing's own date counts: c is listed although its revision is dated, since a revision's date is not
    # the date of the drawing's current issue; d's revision has none; a revision is not a drawing
    listed = run(query, data)
    assert "c" in listed, "a drawing whose only date is on a revision has no issue date of its own"
    assert listed == {"b", "c", "d"}


def test_cq_3_6_says_why_a_drawing_has_no_issue_date():
    # #401: CQ 4.6 asked of the issue date; only assertions of kind IssueDateField about the drawing itself are read
    data = """:imageOnly a admeta:DrawingSheet .
:a1 a adprov:Assertion ; adprov:assertedAbout :imageOnly ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasLiteralValue "2022-09-01" .
:blankTable a admeta:DrawingSheet .
:a2 a adprov:Assertion ; adprov:assertedAbout :blankTable ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasOutcome adprov:Empty .
:noPlace a admeta:DrawingSheet .
:a3 a adprov:Assertion ; adprov:assertedAbout :noPlace ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasOutcome adprov:NotPrinted .
:misread a admeta:DrawingSheet .
:old a adprov:Assertion ; adprov:assertedAbout :misread ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasLiteralValue "2024-04-27" ; adprov:hasAcceptance adprov:Rejected .
:fix a adprov:Assertion ; adprov:assertedAbout :misread ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasOutcome adprov:Empty ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer ; adprov:supersedes :old .
:viaRevision a admeta:DrawingSheet ; admeta:hasRevision :r .
:r a admeta:DrawingRevision .
:a4 a adprov:Assertion ; adprov:assertedAbout :r ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasOutcome adprov:Illegible .
:authorOnly a admeta:DrawingSheet .
:a5 a adprov:Assertion ; adprov:assertedAbout :authorOnly ; adprov:hasAssertionKind admeta:DrawnByField ; adprov:hasOutcome adprov:NotPrinted .
:dated a admeta:DrawingSheet ; admeta:issueDate "2022-09-01"^^<http://www.w3.org/2001/XMLSchema#date> .
:a6 a adprov:Assertion ; adprov:assertedAbout :dated ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasLiteralValue "2022-09-01" ; adprov:hasAcceptance adprov:Accepted .
"""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    local = lambda term: "" if term is None else str(term).rsplit("#", 1)[-1]  # noqa: E731
    rows = sorted((local(r.drawing), local(r.assertion), local(r.acceptance), local(r.reason)) for r in graph.query(recorded_query("# CQ 3.6")))
    # a value awaiting acceptance is Pending; a rejected value superseded by an accepted Empty is not read; an assertion about
    # the author is not about the date, so that drawing was not processed for its date; an assertion about a revision is
    # not about the drawing's own date, so viaRevision was not processed for it either; a dated drawing is not listed
    assert "a4" not in {assertion for _, assertion, _, _ in rows}, "an assertion about a revision is not read"
    assert rows == [
        ("authorOnly", "", "", "NotProcessed"),
        ("blankTable", "a2", "Pending", "Empty"),
        ("imageOnly", "a1", "Pending", "Pending"),
        ("misread", "fix", "Accepted", "Empty"),
        ("noPlace", "a3", "Pending", "NotPrinted"),
        ("viaRevision", "", "", "NotProcessed"),
    ]


def test_cq_3_6_covers_each_reason_the_old_names_and_the_supersession_chain():
    """Review of #404: each condition of the CQ 3.6 query has a case that fails without it."""
    date = "<http://www.w3.org/2001/XMLSchema#date>"
    data = f""":oldNames a admeta:DrawingSheet .
:o1 a adprov:FieldAssertion ; adprov:assertedAbout :oldNames ; adprov:assertsFieldKind admeta:IssueDateField ; adprov:hasOutcome adprov:Illegible .
:revisionDated a admeta:DrawingSheet ; admeta:hasRevision :rv .
:rv a admeta:DrawingRevision ; admeta:issueDate "2024-01-15"^^{date} .
:o2 a adprov:Assertion ; adprov:assertedAbout :revisionDated ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasOutcome adprov:Illegible .
:rejected a admeta:DrawingSheet .
:o3 a adprov:Assertion ; adprov:assertedAbout :rejected ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasLiteralValue "2024-13-01" ; adprov:hasAcceptance adprov:Rejected .
:noValue a admeta:DrawingSheet .
:o4 a adprov:Assertion ; adprov:assertedAbout :noValue ; adprov:hasAssertionKind admeta:IssueDateField .
:notPromoted a admeta:DrawingSheet .
:o5 a adprov:Assertion ; adprov:assertedAbout :notPromoted ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasLiteralValue "2024-02-02" ; adprov:hasAcceptance adprov:Accepted .
:chain a admeta:DrawingSheet .
:c1 a adprov:Assertion ; adprov:assertedAbout :chain ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasLiteralValue "2024-01-01" .
:c2 a adprov:Assertion ; adprov:assertedAbout :chain ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasLiteralValue "2024-01-02" ; adprov:supersedes :c1 .
:c3 a adprov:Assertion ; adprov:assertedAbout :chain ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasOutcome adprov:Empty ;
    adprov:hasAcceptance adprov:Accepted ; adprov:supersedes :c2 .
:rejectedFix a admeta:DrawingSheet .
:f1 a adprov:Assertion ; adprov:assertedAbout :rejectedFix ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasLiteralValue "2024-03-03" .
:f2 a adprov:Assertion ; adprov:assertedAbout :rejectedFix ; adprov:hasAssertionKind admeta:IssueDateField ; adprov:hasOutcome adprov:Empty ;
    adprov:hasAcceptance adprov:Rejected ; adprov:supersedes :f1 .
"""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    local = lambda term: "" if term is None else str(term).rsplit("#", 1)[-1]  # noqa: E731
    rows = sorted((local(r.drawing), local(r.assertion), local(r.acceptance), local(r.reason))
                  for r in graph.query(recorded_query("# CQ 3.6")))
    # o1 is written with the names before the rename; a drawing whose only date is on a revision is listed, with the reason
    # its own assertion gives; c1 and c2 are superseded, through a chain, by the accepted c3; f1 stays in force, since its
    # correction f2 was rejected
    assert rows == [
        ("chain", "c3", "Accepted", "Empty"),
        ("noValue", "o4", "Pending", "NoValue"),
        ("notPromoted", "o5", "Accepted", "AcceptedNotPromoted"),
        ("oldNames", "o1", "Pending", "Illegible"),
        ("rejected", "o3", "Rejected", "Rejected"),
        ("rejectedFix", "f1", "Pending", "Pending"),
        ("rejectedFix", "f2", "Rejected", "Rejected"),
        ("revisionDated", "o2", "Pending", "Illegible"),
    ]


# --- an issue date printed as a month and year, with no day, is an xsd:gYearMonth (#424) ------------------------------
XSD_DATE = "<http://www.w3.org/2001/XMLSchema#date>"
XSD_MONTH = "<http://www.w3.org/2001/XMLSchema#gYearMonth>"


def test_the_promotion_writes_a_month_and_year_unchanged():
    from rdflib import Literal
    from rdflib.namespace import XSD

    data = f"""admeta:IssueDateField adprov:mapsToProperty admeta:issueDate .
:month a adprov:Assertion ; adprov:assertedAbout :d1 ; adprov:hasAssertionKind admeta:IssueDateField ;
    adprov:hasAcceptance adprov:Accepted ; adprov:hasLiteralValue "2014-10"^^{XSD_MONTH} .
:day a adprov:Assertion ; adprov:assertedAbout :d2 ; adprov:hasAssertionKind admeta:IssueDateField ;
    adprov:hasAcceptance adprov:Accepted ; adprov:hasLiteralValue "2014-10-05"^^{XSD_DATE} .
"""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    promoted = {(str(s).rsplit("#", 1)[-1], o) for s, _, o in graph.query(recorded_query("# Promotion"))}
    # the month keeps its datatype and its text: no day is filled in
    assert promoted == {("d1", Literal("2014-10", datatype=XSD.gYearMonth)), ("d2", Literal("2014-10-05", datatype=XSD.date))}
    [month] = [value for subject, value in promoted if subject == "d1"]
    assert month.datatype == XSD.gYearMonth and str(month) == "2014-10"


def test_the_issue_date_field_expects_a_date_or_a_month_and_year():
    from rdflib import Namespace
    from rdflib.namespace import XSD

    metadata = Graph().parse(str(ROOT / "src" / "adiro_drawing_metadata.ttl"), format="turtle")
    adprov = Namespace("https://w3id.org/adiro/adiro_provenance#")
    kind = Namespace("https://w3id.org/adiro/adiro_drawing_metadata#").IssueDateField
    assert set(metadata.objects(kind, adprov.expectedRange)) == {XSD.date, XSD.gYearMonth}


def cq_3_2(data, query=None):
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    rows = graph.query(query or recorded_query("# CQ 3.2"))
    return {(str(r.drawing).rsplit("#", 1)[-1], r.possibly.toPython()) for r in rows}


def test_cq_3_2_counts_a_month_after_the_day_and_returns_the_month_that_contains_it_apart():
    data = f""":dayBefore a admeta:DrawingSheet ; admeta:issueDate "2023-12-31"^^{XSD_DATE} .
:theDay a admeta:DrawingSheet ; admeta:issueDate "2024-01-01"^^{XSD_DATE} .
:dayAfter a admeta:DrawingSheet ; admeta:issueDate "2024-01-02"^^{XSD_DATE} .
:dayWithZone a admeta:DrawingSheet ; admeta:issueDate "2024-03-05Z"^^{XSD_DATE} .
:monthBefore a admeta:DrawingSheet ; admeta:issueDate "2023-12"^^{XSD_MONTH} .
:monthOfTheDay a admeta:DrawingSheet ; admeta:issueDate "2024-01"^^{XSD_MONTH} .
:monthAfter a admeta:DrawingSheet ; admeta:issueDate "2024-02"^^{XSD_MONTH} .
:undated a admeta:DrawingSheet .
:text a admeta:DrawingSheet ; admeta:issueDate "2024-06-01" .
:viaRevision a admeta:DrawingSheet ; admeta:hasRevision :r .
:r a admeta:DrawingRevision ; admeta:issueDate "2024-06"^^{XSD_MONTH} .
"""
    # a full date counts when it is after the day; a month counts when the whole month is; January 2024 contains 1 January,
    # so the drawing may have been issued on either side of it and is returned apart, never guessed; December 2023 and
    # 31 December lie before it. A value of neither datatype is not read (the data check reports it), and a revision's date
    # is not the drawing's own.
    assert cq_3_2(data) == {("dayAfter", False), ("dayWithZone", False), ("monthAfter", False), ("monthOfTheDay", True)}


def test_cq_3_2_counts_the_whole_month_when_the_first_day_counted_is_its_first():
    # "after 31 December 2023": the first day counted is 1 January 2024, so January 2024 lies wholly after it
    query = recorded_query("# CQ 3.2").replace('"2024-01-02"', '"2024-01-01"')
    data = f""":monthOfTheDay a admeta:DrawingSheet ; admeta:issueDate "2024-01"^^{XSD_MONTH} .
:theDay a admeta:DrawingSheet ; admeta:issueDate "2024-01-01"^^{XSD_DATE} .
:monthBefore a admeta:DrawingSheet ; admeta:issueDate "2023-12"^^{XSD_MONTH} .
"""
    assert cq_3_2(data, query) == {("monthOfTheDay", False), ("theDay", False)}


def test_cq_3_2_returns_a_drawing_with_several_issue_dates_once():
    # a full date and a month on the same drawing: a date or month definitely after the day decides, else the month that
    # contains it; the row's ?issueDate is the date that decided it (the earliest by its text among the definite ones)
    data = f""":dateAfterMonthContaining a admeta:DrawingSheet ; admeta:issueDate "2024-01-20"^^{XSD_DATE} , "2024-01"^^{XSD_MONTH} .
:dateBeforeMonthContaining a admeta:DrawingSheet ; admeta:issueDate "2023-12-31"^^{XSD_DATE} , "2024-01"^^{XSD_MONTH} .
:dateAfterMonthAfter a admeta:DrawingSheet ; admeta:issueDate "2024-03-05"^^{XSD_DATE} , "2024-02"^^{XSD_MONTH} .
"""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    rows = sorted((str(r.drawing).rsplit("#", 1)[-1], r.issueDate.n3(), r.possibly.toPython())
                  for r in graph.query(recorded_query("# CQ 3.2")))
    xsd = "http://www.w3.org/2001/XMLSchema#"
    assert rows == [
        ("dateAfterMonthAfter", f'"2024-02"^^<{xsd}gYearMonth>', False),
        ("dateAfterMonthContaining", f'"2024-01-20"^^<{xsd}date>', False),
        ("dateBeforeMonthContaining", f'"2024-01"^^<{xsd}gYearMonth>', True),
    ]


def test_a_month_and_year_is_a_recorded_issue_date_for_cq_3_5_and_cq_3_6():
    data = f""":month a admeta:DrawingSheet ; admeta:issueDate "2014-10"^^{XSD_MONTH} .
:none a admeta:DrawingSheet .
"""
    assert run(recorded_query("# CQ 3.5"), data) == {"none"}
    assert run(recorded_query("# CQ 3.6"), data) == {"none"}


# --- CQ 11.4 counts a detection whose type assertion is pending as found, as UC-03's CQ 5.5 does (#378) ------------
CQ_11_4_PAGES = """@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix adgeom: <https://w3id.org/adiro/adiro_geometry#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
:file a adprov:DrawingFile .
:step a adprov:InferenceMeta ; adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor admeta:Titleblock ;
    prov:used :pPending , :pAccepted , :pRejected , :pNone , :pOther , :pOldName .
"""


def page(name):
    return f':{name} a adprov:FilePage ; adprov:belongsToFile :file ; adprov:pageNumber "{name}" .\n'


def detected_on(on, entity, value, acceptance, kind="adprov:hasAssertionKind"):
    """A detected entity whose box is on page `on`, with a DetectedType assertion of `value` (no acceptance: pending)."""
    accepted = f" ; adprov:hasAcceptance adprov:{acceptance}" if acceptance else ""
    return (f":{entity} a adprov:InferredEntity ; adgeom:hasBoundingBox :{entity}Box .\n"
            f":{entity}Box adgeom:inCoordinateFrame :{on}Frame .\n:{on}Frame adgeom:describesPage :{on} .\n"
            f":{entity}Type a adprov:Assertion ; adprov:assertedAbout :{entity} ; {kind} adprov:DetectedType ;"
            f" adprov:hasValueEntity {value}{accepted} .\n")


def cq_11_4_pages(data):
    graph = Graph().parse(data=PREFIXES + CQ_11_4_PAGES + data, format="turtle")
    return {str(row.number) for row in graph.query(recorded_query("# CQ 11.4"))}


def test_cq_11_4_lists_a_page_only_when_its_title_block_detections_are_all_rejected_or_none():
    data = "".join(page(p) for p in ("pPending", "pAccepted", "pRejected", "pNone", "pOther", "pOldName")) + (
        detected_on("pPending", "det1", "admeta:Titleblock", None)  # no acceptance recorded: pending
        + detected_on("pAccepted", "det2", "admeta:Titleblock", "Accepted")
        + detected_on("pRejected", "det3", "admeta:Titleblock", "Rejected")
        + detected_on("pRejected", "det4", "admeta:Titleblock", "Rejected")
        + detected_on("pOther", "det5", "adsym:ReferenceSymbol", "Pending")  # pending, but not a title block
        + detected_on("pOldName", "det6", "admeta:Titleblock", "Pending", kind="adprov:assertsFieldKind"))
    assert cq_11_4_pages(data) == {"pRejected", "pNone", "pOther"}


def test_cq_11_4_counts_a_typed_title_block_of_a_drawing_on_the_page_as_found():
    data = (page("pPending") + page("pAccepted")
            + detected_on("pPending", "det1", "admeta:Titleblock", "Pending")
            + ":d1 admeta:isOnPage :pAccepted ; admeta:contains :tb1 .\n:tb1 a admeta:Titleblock .\n")
    assert cq_11_4_pages(data) == set()


# --- the stage, the purpose of issue and the status of a revision (#263) ---------------------------------------------
METADATA_TTL = ROOT / "src" / "adiro_drawing_metadata.ttl"

# ST-101 prints all three values on each revision: P02 at RIBA Stage 4, for tender, for review; C01 at Stage 5, for
# construction, approved. ST-102 was issued for construction, then re-issued for planning and comment (in a month printed
# with no day). ST-103 prints a stage of a project's own plan of work, ranked 6 there, not ordered against the RIBA stages.
REVISIONS = f""":st101 a admeta:DrawingSheet ; admeta:belongsToPackage :vol3 ; admeta:hasRevision :st101p02 , :st101c01 .
:st101p02 a admeta:DrawingRevision ; admeta:issueDate "2025-03-01"^^{XSD_DATE} ;
    admeta:hasStage admeta:RIBA2020Stage4 ; admeta:hasPurposeOfIssue admeta:TenderIssue ; admeta:hasStatusCode admeta:ForReviewStatus .
:st101c01 a admeta:DrawingRevision ; admeta:issueDate "2025-06-01"^^{XSD_DATE} ;
    admeta:hasStage admeta:RIBA2020Stage5 ; admeta:hasPurposeOfIssue admeta:ConstructionIssue ; admeta:hasStatusCode admeta:ApprovedStatus .
:st102 a admeta:DrawingSheet ; admeta:belongsToPackage :vol3 ; admeta:hasRevision :st102a , :st102b .
:st102a a admeta:DrawingRevision ; admeta:issueDate "2025-01-10"^^{XSD_DATE} ;
    admeta:hasStage admeta:RIBA2020Stage3 ; admeta:hasPurposeOfIssue admeta:ConstructionIssue ; admeta:hasStatusCode admeta:ForReviewStatus .
:st102b a admeta:DrawingRevision ; admeta:issueDate "2025-02"^^<http://www.w3.org/2001/XMLSchema#gYearMonth> ;
    admeta:hasPurposeOfIssue admeta:PlanningIssue ; admeta:hasStatusCode admeta:ForCommentStatus .
:st103 a admeta:DrawingSheet ; admeta:belongsToPackage :vol4 ; admeta:hasRevision :st103a .
:st103a a admeta:DrawingRevision ; admeta:issueDate "2025-04-01"^^{XSD_DATE} ;
    admeta:hasStage :clientStage6 ; admeta:hasStatusCode admeta:ForCommentStatus .
:clientStage6 a admeta:Stage ; <http://www.w3.org/2004/02/skos/core#inScheme> :clientFramework ; admeta:stageRank 6 .
:vol3 admeta:packageName "Volume 3" .
:vol4 admeta:packageName "Volume 4" .
"""


def with_metadata(data):
    graph = Graph().parse(str(METADATA_TTL), format="turtle")
    graph.parse(data=PREFIXES + data, format="turtle")
    return graph


def first_column(graph, marker):
    return {str(row[0]).rsplit("#", 1)[-1] for row in graph.query(recorded_query(marker))}


def test_cq_7_1_reads_the_purpose_of_issue_of_the_latest_revision():
    # st102's construction issue was followed by a planning issue
    assert run(recorded_query("# CQ 7.1"), REVISIONS) == {"st101"}


def test_cq_7_1_orders_a_month_wholly_before_a_full_date():
    data = REVISIONS.replace('"2025-02"', '"2024-12"')  # st102's planning issue now comes first
    assert run(recorded_query("# CQ 7.1"), data) == {"st101", "st102"}


def test_cq_7_2_finds_a_change_of_status_from_one_revision_to_the_next():
    assert run(recorded_query("# CQ 7.2"), REVISIONS) == {"st101"}
    # a revision issued in between, with another status: the change was not from one revision to the next
    between = REVISIONS + (f':st101x a admeta:DrawingRevision ; admeta:issueDate "2025-04-01"^^{XSD_DATE} ;'
                           ' admeta:hasStatusCode admeta:ForCommentStatus .\n:st101 admeta:hasRevision :st101x .\n')
    assert run(recorded_query("# CQ 7.2"), between) == set()


def test_cq_7_2_does_not_read_a_change_backwards():
    # st104 went from Approved to For Review: not a change from For Review to Approved
    backwards = REVISIONS + (f':st104 a admeta:DrawingSheet ; admeta:hasRevision :st104a , :st104b .\n'
                             f':st104a a admeta:DrawingRevision ; admeta:issueDate "2025-01-01"^^{XSD_DATE} ;'
                             ' admeta:hasStatusCode admeta:ApprovedStatus .\n'
                             f':st104b a admeta:DrawingRevision ; admeta:issueDate "2025-02-01"^^{XSD_DATE} ;'
                             ' admeta:hasStatusCode admeta:ForReviewStatus .\n')
    assert run(recorded_query("# CQ 7.2"), backwards) == {"st101"}


def answers(marker, data):
    """The rows of a query that marks a doubtful answer: {(first column, ?possibly, the reasons as a set)}."""
    graph = data if isinstance(data, Graph) else Graph().parse(data=PREFIXES + data, format="turtle")
    rows = set()
    for row in graph.query(recorded_query(marker)):
        reason = str(row.reason)
        rows.add((str(row[0]).rsplit("#", 1)[-1], row.possibly.toPython(), frozenset(reason.split("; ")) if reason else frozenset()))
    return rows


def test_a_certain_answer_has_possibly_false_and_no_reason():
    assert answers("# CQ 7.1", REVISIONS) == {("st101", False, frozenset())}
    assert answers("# CQ 7.2", REVISIONS) == {("st101", False, frozenset())}
    assert answers("# CQ 8.2", REVISIONS) == {("st102", False, frozenset())}


def test_cq_7_1_flags_a_drawing_with_an_undated_revision():
    # st105's tender issue has no issue date read, so it may be the latest: the drawing is returned, flagged, with the
    # revision that makes it doubtful (decision C on #443, revised by #476)
    undated = REVISIONS + (f':st105 a admeta:DrawingSheet ; admeta:hasRevision :st105a , :st105b .\n'
                           f':st105a a admeta:DrawingRevision ; admeta:issueDate "2024-03-01"^^{XSD_DATE} ;'
                           ' admeta:hasPurposeOfIssue admeta:ConstructionIssue .\n'
                           ':st105b a admeta:DrawingRevision ; admeta:revisionCode "P05" ; admeta:hasPurposeOfIssue admeta:TenderIssue .\n')
    assert answers("# CQ 7.1", undated) == {("st101", False, frozenset()),
                                            ("st105", True, frozenset({"P05 has no issue date"}))}


def test_cq_7_2_flags_a_change_with_an_undated_revision_that_may_lie_between():
    # st101 gains an undated revision, which may lie between For Review and Approved; named by its IRI, having no code
    undated = REVISIONS + (':st101x a admeta:DrawingRevision ; admeta:hasStatusCode admeta:ForCommentStatus .\n'
                           ':st101 admeta:hasRevision :st101x .\n')
    assert answers("# CQ 7.2", undated) == {("st101", True, frozenset({"st101x has no issue date"}))}


def test_cq_8_2_flags_a_drawing_with_an_undated_revision():
    undated = REVISIONS + ':st102c a admeta:DrawingRevision ; admeta:hasStatusCode admeta:ApprovedStatus .\n' \
                          ':st102 admeta:hasRevision :st102c .\n'
    assert answers("# CQ 8.2", undated) == {("st102", True, frozenset({"st102c has no issue date"}))}


# st201 prints the UK National Annex codes: S3, then A1 (recorded as the code A); st202 prints S1 only.
NATIONAL_ANNEX = f""":st201 a admeta:DrawingSheet ; admeta:belongsToPackage :vol3 ; admeta:hasRevision :st201p01 , :st201c01 .
:st201p01 a admeta:DrawingRevision ; admeta:issueDate "2025-03-01"^^{XSD_DATE} ; admeta:hasStatusCode admeta:NA2021S3 .
:st201c01 a admeta:DrawingRevision ; admeta:issueDate "2025-06-01"^^{XSD_DATE} ; admeta:hasStatusCode admeta:NA2021A .
:st202 a admeta:DrawingSheet ; admeta:belongsToPackage :vol3 ; admeta:hasRevision :st202p01 .
:st202p01 a admeta:DrawingRevision ; admeta:issueDate "2025-03-01"^^{XSD_DATE} ; admeta:hasStatusCode admeta:NA2021S1 .
:vol3 admeta:packageName "Volume 3" .
"""


def test_cq_8_2_finds_an_s3_drawing_by_its_close_match_to_for_comment():
    # st201 without its approval: its latest revision is S3, close to For Comment; st202's S1 is matched to nothing
    s3_only = NATIONAL_ANNEX.replace(" , :st201c01 .", " .")
    assert first_column(with_metadata(s3_only), "# CQ 8.2") == {"st201"}


def test_cq_8_2_does_not_find_s3_without_the_code_lists():
    # the close matches are read from the ontology loaded as data, never inferred
    assert run(recorded_query("# CQ 8.2"), NATIONAL_ANNEX.replace(" , :st201c01 .", " .")) == set()


def test_cq_7_2_finds_a_change_from_s3_to_a():
    # S3 is close to For Review and A to Approved; st101 (worded review states) is still found alongside
    assert first_column(with_metadata(REVISIONS + NATIONAL_ANNEX), "# CQ 7.2") == {"st101", "st201"}


def test_cq_8_2_follows_a_close_match_stated_on_the_review_state():
    # a project links a code of its own from the review-state side; CQ 8.2 follows the link in that direction too
    own = f""":st301 a admeta:DrawingSheet ; admeta:belongsToPackage :vol3 ; admeta:hasRevision :st301p01 .
:st301p01 a admeta:DrawingRevision ; admeta:issueDate "2025-03-01"^^{XSD_DATE} ; admeta:hasStatusCode :ProjectForComment .
:ProjectForComment a <http://www.w3.org/2004/02/skos/core#Concept> , admeta:StatusCode .
:vol3 admeta:packageName "Volume 3" .
"""
    assert first_column(with_metadata(own), "# CQ 8.2") == set()
    linked = own + "admeta:ForCommentStatus <http://www.w3.org/2004/02/skos/core#closeMatch> :ProjectForComment .\n"
    assert first_column(with_metadata(linked), "# CQ 8.2") == {"st301"}


def test_s1_is_matched_to_no_review_state():
    from rdflib import URIRef

    graph = with_metadata("")
    close = URIRef("http://www.w3.org/2004/02/skos/core#closeMatch")
    s1 = URIRef("https://w3id.org/adiro/adiro_drawing_metadata#NA2021S1")
    assert not list(graph.triples((s1, close, None))) and not list(graph.triples((None, close, s1)))
    for state in ("ForInformationStatus", "ForCommentStatus", "ForReviewStatus", "ForApprovalStatus", "ApprovedStatus",
                  "PreliminaryStatus"):
        query = ("PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>\n"
                 "PREFIX skos: <http://www.w3.org/2004/02/skos/core#>\n"
                 f"ASK {{ admeta:NA2021S1 (skos:closeMatch|^skos:closeMatch) admeta:{state} }}")
        assert not graph.query(query).askAnswer


def test_cq_7_3_leaves_out_a_stage_linked_to_no_riba_stage():
    # st101 reached Stage 4 and 5; st102 only Stage 3; st103's rank 6 is of another plan of work, linked to no RIBA stage
    assert first_column(with_metadata(REVISIONS), "# CQ 7.3") == {"st101"}


# German and US drawings: LPH 5 and CD are close to RIBA Stage 4, LPH 3 and DD to Stage 3, LPH 8 to Stage 5 (#466).
OTHER_PLANS = f""":de5 a admeta:DrawingSheet ; admeta:hasRevision :de5a .
:de5a a admeta:DrawingRevision ; admeta:issueDate "2025-05-01"^^{XSD_DATE} ; admeta:hasStage admeta:HOAI2021LPH5 .
:de3 a admeta:DrawingSheet ; admeta:hasRevision :de3a .
:de3a a admeta:DrawingRevision ; admeta:issueDate "2025-03-01"^^{XSD_DATE} ; admeta:hasStage admeta:HOAI2021LPH3 .
:de4 a admeta:DrawingSheet ; admeta:hasRevision :de4a .
:de4a a admeta:DrawingRevision ; admeta:issueDate "2025-04-01"^^{XSD_DATE} ; admeta:hasStage admeta:HOAI2021LPH4 .
:de8 a admeta:DrawingSheet ; admeta:hasRevision :de8a .
:de8a a admeta:DrawingRevision ; admeta:issueDate "2025-08-01"^^{XSD_DATE} ; admeta:hasStage admeta:HOAI2021LPH8 .
:usCD a admeta:DrawingSheet ; admeta:hasRevision :usCDa .
:usCDa a admeta:DrawingRevision ; admeta:issueDate "2025-06-01"^^{XSD_DATE} ; admeta:hasStage admeta:AIAConstructionDocumentsPhase .
:usDD a admeta:DrawingSheet ; admeta:hasRevision :usDDa .
:usDDa a admeta:DrawingRevision ; admeta:issueDate "2025-02-01"^^{XSD_DATE} ; admeta:hasStage admeta:AIADesignDevelopmentPhase .
"""


def test_cq_7_3_finds_a_german_or_us_drawing_by_the_riba_stage_its_stage_is_close_to():
    assert first_column(with_metadata(OTHER_PLANS), "# CQ 7.3") == {"de5", "de8", "usCD"}


def test_cq_7_3_compares_riba_hoai_and_aia_drawings_in_one_set():
    assert first_column(with_metadata(REVISIONS + OTHER_PLANS), "# CQ 7.3") == {"st101", "de5", "de8", "usCD"}


def test_cq_7_3_reads_a_project_stage_linked_to_a_riba_stage_from_either_side():
    # the client's stage 6 is linked to RIBA Stage 4: stated on the client's stage, or on the RIBA stage
    for link in (":clientStage6 skos:closeMatch admeta:RIBA2020Stage4 .\n", "admeta:RIBA2020Stage4 skos:closeMatch :clientStage6 .\n"):
        linked = REVISIONS + "@prefix skos: <http://www.w3.org/2004/02/skos/core#> .\n" + link
        assert first_column(with_metadata(linked), "# CQ 7.3") == {"st101", "st103"}


def test_cq_7_3_with_another_scheme_and_rank_compares_within_one_plan_of_work():
    # "LPH 5 or later": the same query, ranked within the HOAI list, with the link to a RIBA stage left out
    query = (recorded_query("# CQ 7.3").replace("?stage    (skos:closeMatch|^skos:closeMatch)? ?riba .", "")
             .replace("?riba     skos:inScheme", "?stage    skos:inScheme")
             .replace("RIBAPlanOfWork2020StageScheme", "HOAI2021WorkStageScheme").replace("?rank >= 4", "?rank >= 5"))
    assert "?riba" not in query
    assert {str(r[0]).rsplit("#", 1)[-1] for r in with_metadata(REVISIONS + OTHER_PLANS).query(query)} == {"de5", "de8"}


def test_cq_7_3_reads_the_code_list_from_the_ontology():
    assert run(recorded_query("# CQ 7.3"), REVISIONS) == set()


def test_cq_8_2_reads_the_status_of_the_latest_revision_in_the_package():
    # st102's latest revision is for comment; st103 is for comment but in Volume 4; st101 was approved
    assert run(recorded_query("# CQ 8.2"), REVISIONS) == {"st102"}


def test_cq_8_2_does_not_read_an_earlier_revision_for_comment():
    # st106 in Volume 3 was for comment, then approved: its latest revision is no longer for comment
    earlier = REVISIONS + (f':st106 a admeta:DrawingSheet ; admeta:belongsToPackage :vol3 ; admeta:hasRevision :st106a , :st106b .\n'
                           f':st106a a admeta:DrawingRevision ; admeta:issueDate "2025-01-01"^^{XSD_DATE} ;'
                           ' admeta:hasStatusCode admeta:ForCommentStatus .\n'
                           f':st106b a admeta:DrawingRevision ; admeta:issueDate "2025-02-01"^^{XSD_DATE} ;'
                           ' admeta:hasStatusCode admeta:ApprovedStatus .\n')
    assert run(recorded_query("# CQ 8.2"), earlier) == {"st102"}


# --- two issue dates are ordered only when they do not overlap (#476) ------------------------------------------------
# A full date is one day and a month printed with no day is the whole month: a revision is surely after another only when
# it starts after the other ends. A revision that is surely later rules an answer out; one whose date overlaps, or that
# has none, makes it doubtful: the answer is returned with ?possibly true and a reason, as CQ 3.2 does.

def typed(value):
    return f'"{value}"^^{XSD_MONTH if len(value) == 7 else XSD_DATE}'


def two_revisions(asked, asked_date, other_date):
    """Drawing :d in Volume 3: P03 has `asked` (a purpose or a status) and `asked_date`; P04 another value."""
    return (f':d a admeta:DrawingSheet ; admeta:belongsToPackage :vol3 ; admeta:hasRevision :a , :b .\n'
            f':a a admeta:DrawingRevision ; admeta:revisionCode "P03" ; admeta:issueDate {typed(asked_date)} ; {asked} .\n'
            f':b a admeta:DrawingRevision ; admeta:revisionCode "P04" ; admeta:issueDate {typed(other_date)} ;'
            ' admeta:hasPurposeOfIssue admeta:TenderIssue ; admeta:hasStatusCode admeta:ApprovedStatus .\n'
            ':vol3 admeta:packageName "Volume 3" .\n')


LATEST = {
    "# CQ 7.1": "admeta:hasPurposeOfIssue admeta:ConstructionIssue",
    "# CQ 8.2": "admeta:hasStatusCode admeta:ForCommentStatus",
}
LATER = "P04 ({other}) may be later than P03 ({asked})"


@pytest.mark.parametrize("marker", sorted(LATEST))
@pytest.mark.parametrize("asked_date, other_date, expected", [
    ("2024-01-15", "2024-01", LATER),        # the other revision, dated by the month alone, may be later
    ("2024-01", "2024-01-15", LATER),        # the asked revision, dated by the month alone, may be earlier
    ("2024-01", "2024-01-31", LATER),        # the last day of the month is still in it
    ("2024-01", "2024-01", LATER),           # two revisions in the same month
    ("2024-02-01", "2024-01", ""),           # a full date after the whole month: certain
    ("2024-02", "2024-01-31", ""),           # a month after a full date of an earlier month: certain
    ("2024-02", "2024-01", ""),              # a month after an earlier month: certain
    ("2024-01-15", "2024-01-15", ""),        # two revisions on the same day are both latest, as before
    ("2024-01", "2024-02-01", None),         # the other revision is surely later: not returned
    ("2024-01-31", "2024-02", None),         # the other revision's month is wholly later: not returned
])
def test_the_latest_revision_is_doubtful_when_another_date_overlaps_it(marker, asked_date, other_date, expected):
    found = answers(marker, two_revisions(LATEST[marker], asked_date, other_date))
    if expected is None:
        assert found == set()
    elif expected:
        assert found == {("d", True, frozenset({expected.format(other=other_date, asked=asked_date)}))}
    else:
        assert found == {("d", False, frozenset())}


def test_cq_7_1_names_every_revision_that_may_be_later():
    data = two_revisions(LATEST["# CQ 7.1"], "2024-01-15", "2024-01") + (
        ':d admeta:hasRevision :c , :e .\n'
        ':c a admeta:DrawingRevision ; admeta:revisionCode "P05" .\n'
        f':e a admeta:DrawingRevision ; admeta:revisionCode "P01" ; admeta:issueDate {typed("2023-12")} .\n')
    assert answers("# CQ 7.1", data) == {
        ("d", True, frozenset({"P04 (2024-01) may be later than P03 (2024-01-15)", "P05 has no issue date"}))}


def review_then_approval(review_date, approval_date, between_date=None):
    """Drawing :d: P02 For Review, then C01 Approved, and optionally P03 For Comment."""
    data = (f':d a admeta:DrawingSheet ; admeta:hasRevision :r , :p .\n'
            f':r a admeta:DrawingRevision ; admeta:revisionCode "P02" ; admeta:issueDate {typed(review_date)} ;'
            ' admeta:hasStatusCode admeta:ForReviewStatus .\n'
            f':p a admeta:DrawingRevision ; admeta:revisionCode "C01" ; admeta:issueDate {typed(approval_date)} ;'
            ' admeta:hasStatusCode admeta:ApprovedStatus .\n')
    if between_date:
        data += (f':x a admeta:DrawingRevision ; admeta:revisionCode "P03" ; admeta:issueDate {typed(between_date)} ;'
                 ' admeta:hasStatusCode admeta:ForCommentStatus .\n:d admeta:hasRevision :x .\n')
    return data


EARLIER = "C01 ({approval}) may be earlier than P02 ({review})"


@pytest.mark.parametrize("review_date, approval_date, expected", [
    ("2024-01-15", "2024-01", EARLIER),      # the approval's month may start before the review
    ("2024-01", "2024-01-15", EARLIER),      # the review's month may end after the approval
    ("2024-01", "2024-01", EARLIER),         # both in the same month
    ("2024-01", "2024-02-01", ""),           # the approval is after the whole month of the review: certain
    ("2024-01-31", "2024-02", ""),           # the approval's month is wholly after the review: certain
    ("2024-01", "2024-02", ""),              # two months, one after the other: certain
    ("2024-01-15", "2024-01-15", None),      # the same day: not one after the other, as before
    ("2024-02-01", "2024-01", None),         # the approval is surely before the review
])
def test_cq_7_2_flags_a_change_whose_order_the_dates_do_not_settle(review_date, approval_date, expected):
    found = answers("# CQ 7.2", review_then_approval(review_date, approval_date))
    if expected is None:
        assert found == set()
    elif expected:
        assert found == {("d", True, frozenset({expected.format(approval=approval_date, review=review_date)}))}
    else:
        assert found == {("d", False, frozenset())}


BETWEEN = "P03 ({between}) may lie between P02 and C01"


@pytest.mark.parametrize("between_date, expected", [
    ("2024-02", None),            # wholly between the review and the approval: not from one revision to the next
    ("2024-01", BETWEEN),         # the month of the review: it may be after the review
    ("2024-03", BETWEEN),         # the month of the approval: it may be before the approval
    ("2023-12", ""),              # wholly before the review
    ("2024-04", ""),              # wholly after the approval
    ("2024-01-10", ""),           # the same day as the review, as before
    ("2024-03-05", ""),           # the same day as the approval, as before
    ("2024-01-09", ""),           # a day before the review
])
def test_cq_7_2_flags_a_change_when_another_revision_may_lie_between(between_date, expected):
    found = answers("# CQ 7.2", review_then_approval("2024-01-10", "2024-03-05", between_date))
    if expected is None:
        assert found == set()
    elif expected:
        assert found == {("d", True, frozenset({expected.format(between=between_date)}))}
    else:
        assert found == {("d", False, frozenset())}


def test_one_printed_value_gives_a_stage_and_a_purpose_that_the_promotion_puts_on_the_revision():
    """'RIBA Stage 3, Planning', printed in one field, is read as two assertions of two kinds, and the suitability S3 as a
    third; once accepted, the promotion gives the revision its stage, its purpose and its status."""
    from rdflib import URIRef

    data = """:stage a adprov:Assertion ; adprov:assertedAbout :r1 ; adprov:hasAssertionKind admeta:StageField ;
    adprov:capturedCaption "Project Stage" ; adprov:hasValueEntity admeta:RIBA2020Stage3 ; adprov:hasAcceptance adprov:Accepted .
:purpose a adprov:Assertion ; adprov:assertedAbout :r1 ; adprov:hasAssertionKind admeta:PurposeOfIssueField ;
    adprov:capturedCaption "Project Stage" ; adprov:hasValueEntity admeta:PlanningIssue ; adprov:hasAcceptance adprov:Accepted .
:status a adprov:Assertion ; adprov:assertedAbout :r1 ; adprov:hasAssertionKind admeta:StatusField ;
    adprov:capturedCaption "Suitability" ; adprov:hasValueEntity admeta:NA2021S3 ; adprov:hasAcceptance adprov:Accepted .
"""
    graph = with_metadata(data)
    rows = list(graph.query(recorded_query("# Promotion")))
    promoted = {(str(p).rsplit("#", 1)[-1], str(o).rsplit("#", 1)[-1]) for s, p, o in rows if s == URIRef("https://ex.org/d#r1")}
    assert promoted == {("hasStage", "RIBA2020Stage3"), ("hasPurposeOfIssue", "PlanningIssue"), ("hasStatusCode", "NA2021S3")}
    for triple in rows:
        graph.add(triple)
    graph.parse(data=PREFIXES + ":d1 a admeta:DrawingSheet ; admeta:hasRevision :r1 .\n", format="turtle")
    assert first_column(graph, "# CQ 7.3") == set()  # Stage 3 is before Stage 4


def test_a_status_in_no_code_list_is_not_promoted_until_it_is_placed_in_one():
    """A value no code list holds ('Issued for Coordination') is a StatusField assertion by its caption, with its text in
    the reading and no value, and stays Pending: it is not promoted. Once the value is placed in a code list, an
    assertion with that concept supersedes it and, accepted, is promoted (review of #443)."""
    from rdflib import URIRef

    unknown = """:tb a admeta:Titleblock .
:reading a adprov:TextReading ; adprov:isReadingOf :tb ; adprov:readText "Status: Issued for Coordination" .
:unknown a adprov:Assertion ; adprov:assertedAbout :r1 ; adprov:hasAssertionKind admeta:StatusField ;
    adprov:capturedCaption "Status" ; adprov:hasSource :tb ; adprov:hasAcceptance adprov:Pending .
"""
    promotion = recorded_query("# Promotion")
    r1 = URIRef("https://ex.org/d#r1")
    assert not [row for row in with_metadata(unknown).query(promotion) if row[0] == r1]

    placed = unknown + """:projectStatuses a <http://www.w3.org/2004/02/skos/core#ConceptScheme> .
:IssuedForCoordination a <http://www.w3.org/2004/02/skos/core#Concept> , admeta:StatusCode ;
    <http://www.w3.org/2004/02/skos/core#inScheme> :projectStatuses ; admeta:statusLabel "Issued for Coordination" .
:placed a adprov:Assertion ; adprov:assertedAbout :r1 ; adprov:hasAssertionKind admeta:StatusField ;
    adprov:capturedCaption "Status" ; adprov:hasSource :tb ; adprov:hasValueEntity :IssuedForCoordination ;
    adprov:supersedes :unknown ; adprov:hasAcceptance adprov:Accepted .
"""
    promoted = {(str(p).rsplit("#", 1)[-1], str(o).rsplit("#", 1)[-1])
                for s, p, o in with_metadata(placed).query(promotion) if s == r1}
    assert promoted == {("hasStatusCode", "IssuedForCoordination")}


def test_a_claim_placed_in_a_code_list_of_another_kind_is_rejected_and_the_new_assertion_stands_beside_it():
    """'Issued for Coordination' printed under 'Status' is a StatusField claim; placed in a list of purposes of issue, it
    gives a PurposeOfIssueField assertion, which cannot supersede a StatusField one (dv:SupersedesTheSameThing). The
    claim is rejected, the new assertion stands beside it, and only the purpose of issue is promoted (review of #443)."""
    from rdflib import URIRef

    data = """:tb a admeta:Titleblock .
:reading a adprov:TextReading ; adprov:isReadingOf :tb ; adprov:readText "Status: Issued for Coordination" .
:claim a adprov:Assertion ; adprov:assertedAbout :r1 ; adprov:hasAssertionKind admeta:StatusField ;
    adprov:capturedCaption "Status" ; adprov:hasSource :tb ; adprov:hasAcceptance adprov:Rejected .
:projectPurposes a <http://www.w3.org/2004/02/skos/core#ConceptScheme> .
:CoordinationIssue a <http://www.w3.org/2004/02/skos/core#Concept> , admeta:PurposeOfIssue ;
    <http://www.w3.org/2004/02/skos/core#inScheme> :projectPurposes .
:placed a adprov:Assertion ; adprov:assertedAbout :r1 ; adprov:hasAssertionKind admeta:PurposeOfIssueField ;
    adprov:capturedCaption "Status" ; adprov:hasSource :tb ; adprov:hasValueEntity :CoordinationIssue ;
    adprov:hasAcceptance adprov:Accepted .
"""
    r1 = URIRef("https://ex.org/d#r1")
    promoted = {(str(p).rsplit("#", 1)[-1], str(o).rsplit("#", 1)[-1])
                for s, p, o in with_metadata(data).query(recorded_query("# Promotion")) if s == r1}
    assert promoted == {("hasPurposeOfIssue", "CoordinationIssue")}
