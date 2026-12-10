"""The UC-03 competency queries of CQ Groups 5-7 that the ORSD records (#360), and CQ 4.2 for a reference symbol with several
layout numbers: each runs against small data and gives the answer it claims."""
import re
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ORSD = ROOT / "docs" / "specification" / "use-cases" / "UC-03" / "UC-03-Reference Symbol Cross-Drawing Linking.md"
PREFIXES = (
    "@prefix : <https://ex.org/d#> .\n"
    "@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .\n"
    "@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .\n"
    "@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .\n"
    "@prefix adgeom: <https://w3id.org/adiro/adiro_geometry#> .\n"
    "@prefix prov: <http://www.w3.org/ns/prov#> .\n"
    "@prefix dcterms: <http://purl.org/dc/terms/> .\n"
    "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"
)


def recorded_query(marker):
    """The fenced SPARQL block of the ORSD that contains `marker`."""
    for block in re.findall(r"```sparql\n(.*?)```", ORSD.read_text(encoding="utf-8"), re.S):
        if marker in block:
            return block
    raise AssertionError(f"the ORSD records no SPARQL block with {marker!r}")


def short(term):
    """A result value as it is compared: the local name of an IRI, the text of a literal, None when unbound."""
    if term is None:
        return None
    text = str(term)
    return text.rsplit("#", 1)[-1] if text.startswith("http") else text


def rows(marker, data, *names):
    """The rows of the recorded query, each a tuple of the named variables."""
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    return {tuple(short(row[name]) for name in names) for row in graph.query(recorded_query(marker))}


def test_cq_4_2_answers_for_a_reference_symbol_with_several_layout_numbers():
    data = """:s601 admeta:drawingIdentifier "S601" ; admeta:hasLayout :l1 , :l2 , :l3 , :l4 , :l5 .
:s602 admeta:drawingIdentifier "S602" ; admeta:hasLayout :m1 .
:marker a adsym:ReferenceSymbol ; admeta:contains :dn ;
    adsym:referencesLayout :l1 , :l2 , :l3 , :l4 .
:dn a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :s601 .
:other a adsym:ReferenceSymbol ; admeta:contains :dn2 ; adsym:referencesLayout :m1 .
:dn2 a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :s602 .
"""
    # a four-way elevation marker: one symbol, four layouts of one drawing; l5 is on S601 but no reference targets it
    assert rows("# CQ 4.2", data, "targetLayout") == {("l1",), ("l2",), ("l3",), ("l4",)}


DRAWING_GA001 = """:ga001 admeta:drawingIdentifier "GA-001" ; admeta:hasLayout :layout .
"""


def test_cq_5_1_gives_the_file_and_page_of_each_reference_to_the_drawing():
    data = DRAWING_GA001 + """:layout adsym:hasReferenceSymbol :sym , :sym602 ; admeta:contains :inline .
:sym admeta:contains :dn ; adgeom:hasBoundingBox :box1 .
:r1 adprov:isReadingOf :dn ; adprov:readText "S601" .
:box1 adgeom:inCoordinateFrame :frame2 . :frame2 adgeom:describesPage :p2 .
:inline admeta:contains :dnInline .
:r2 adprov:isReadingOf :dnInline ; adprov:readText "S601"@en .
:dnInline adgeom:hasBoundingBox :box2 . :box2 adgeom:inCoordinateFrame :frame4 . :frame4 adgeom:describesPage :p4 .
:sym602 admeta:contains :dn602 ; adgeom:hasBoundingBox :box3 .
:r3 adprov:isReadingOf :dn602 ; adprov:readText "S602" .
:box3 adgeom:inCoordinateFrame :frame3 . :frame3 adgeom:describesPage :p3 .
:p2 adprov:pageNumber 2 ; adprov:belongsToFile :file .
:p3 adprov:pageNumber 3 ; adprov:belongsToFile :file .
:p4 adprov:pageNumber 4 ; adprov:belongsToFile :file .
:file adprov:fileName "A101.pdf" .
"""
    # the inline reference has no box of its own: the box of its drawing number gives the page; S602 is another reference
    assert rows("# CQ 5.1", data, "reference", "fileName", "pageNumber") == {
        ("sym", "A101.pdf", "2"), ("inline", "A101.pdf", "4")}


def test_cq_5_2_gives_the_run_step_model_and_configuration_that_detected_each_symbol():
    data = DRAWING_GA001 + """:layout adsym:hasReferenceSymbol :sym ; admeta:contains :pending .
:sym a adsym:ReferenceSymbol ; adgeom:hasBoundingBox :box .
:box adprov:hasInferenceMeta :step .
:step adprov:inferredWith :detector ; dcterms:isPartOf :run ; prov:used :config .
:config a adprov:Configuration .
:pending a adprov:InferredEntity ; adgeom:hasBoundingBox :box2 .
:box2 adprov:hasInferenceMeta :step .
:elsewhere admeta:hasLayout :l2 . :l2 adsym:hasReferenceSymbol :sym2 .
:sym2 a adsym:ReferenceSymbol ; adgeom:hasBoundingBox :box3 . :box3 adprov:hasInferenceMeta :step .
"""
    # a detection whose type is not accepted is not a reference symbol yet; sym2 is on another drawing
    assert rows("# CQ 5.2", data, "symbol", "run", "step", "model", "configuration") == {
        ("sym", "run", "step", "detector", "config")}


def test_cq_5_3_gives_the_confidence_in_force_and_the_box_in_its_frame():
    data = """<https://example.org/adiro/uc03#symbol-1> adgeom:hasBoundingBox :box .
:box adgeom:bboxXYXY "10 20 30 40" ; adgeom:inCoordinateFrame :frame .
:frame adgeom:coordinateSpace "page_display_pt" ; adgeom:unit "pt" .
:t1 adprov:assertedAbout <https://example.org/adiro/uc03#symbol-1> ; adprov:hasAssertionKind adprov:DetectedType ;
    adprov:hasValueEntity adsym:ReferenceSymbol ; adprov:hasConfidence "0.60"^^xsd:decimal .
:t2 adprov:assertedAbout <https://example.org/adiro/uc03#symbol-1> ; adprov:hasAssertionKind adprov:DetectedType ;
    adprov:hasValueEntity adsym:ReferenceSymbol ; adprov:hasConfidence "0.95"^^xsd:decimal ;
    adprov:supersedes :t1 ; adprov:hasAcceptance adprov:Accepted .
"""
    # t1 is superseded by an accepted correction, so only t2's confidence is in force
    assert rows("# CQ 5.3", data, "confidence", "xyxy", "space", "unit") == {
        ("0.95", "10 20 30 40", "page_display_pt", "pt")}


def test_cq_5_4_gives_the_text_read_for_each_number_and_its_step():
    data = DRAWING_GA001 + """:layout adsym:hasReferenceSymbol :sym .
:sym admeta:contains :dn , :n1 , :n3 .
:rdn adprov:isReadingOf :dn ; adprov:readText "S601" ; adprov:hasInferenceMeta :s1 .
:rn1 adprov:isReadingOf :n1 ; adprov:readText "1" ; adprov:hasInferenceMeta :s8 .
:rn3 adprov:isReadingOf :n3 ; adprov:readText "3" ; adprov:hasInferenceMeta :s8 .
"""
    assert rows("# CQ 5.4", data, "number", "text", "step") == {
        ("dn", "S601", "s1"), ("n1", "1", "s8"), ("n3", "3", "s8")}


def test_cq_5_5_lists_the_pages_searched_for_references_on_which_none_is_in_the_store():
    data = """:file adprov:fileName "A101.pdf" .
:p1 adprov:belongsToFile :file ; adprov:pageNumber 1 .
:p2 adprov:belongsToFile :file ; adprov:pageNumber 2 .
:p3 adprov:belongsToFile :file ; adprov:pageNumber 3 .
:p4 adprov:belongsToFile :file ; adprov:pageNumber 4 .
:d1 adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor adsym:ReferenceSymbol ; prov:used :p1 , :p2 , :p3 .
:d2 adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor admeta:Titleblock ; prov:used :p4 .
:d3 adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor adsym:ReferenceSymbol ; prov:used :p4 ;
    adprov:errorMessage "timeout" .
:found a adsym:ReferenceSymbol ; adgeom:hasBoundingBox :b1 .
:b1 adgeom:inCoordinateFrame :f1 . :f1 adgeom:describesPage :p1 .
:pending a adprov:InferredEntity ; adgeom:hasBoundingBox :b2 .
:b2 adgeom:inCoordinateFrame :f2 . :f2 adgeom:describesPage :p2 .
:t2 adprov:assertedAbout :pending ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:ReferenceSymbol .
:rejected a adprov:InferredEntity ; adgeom:hasBoundingBox :b3 .
:b3 adgeom:inCoordinateFrame :f3 . :f3 adgeom:describesPage :p3 .
:t3 adprov:assertedAbout :rejected ; adprov:hasAssertionKind adprov:DetectedType ;
    adprov:hasValueEntity adsym:ReferenceSymbol ; adprov:hasAcceptance adprov:Rejected .
"""
    # p1 has a symbol, p2 a detection waiting for review; p3's only detection was rejected; p4 was searched for a title
    # block, and by a step that failed
    assert rows("# CQ 5.5", data, "number", "lookedFor") == {("3", "ReferenceSymbol")}


def test_cq_6_1_gives_for_each_number_the_steps_the_target_and_its_review():
    data = DRAWING_GA001 + """:layout adsym:hasReferenceSymbol :sym .
:sym admeta:contains :dn , :n1 , :n3 .
:dn adgeom:hasBoundingBox :box . :box adprov:hasInferenceMeta :s5 .
:rdn adprov:isReadingOf :dn ; adprov:readText "S601" ; adprov:hasInferenceMeta :s1 .
:rn1 adprov:isReadingOf :n1 ; adprov:readText "1" ; adprov:hasInferenceMeta :s8 .
:rn3 adprov:isReadingOf :n3 ; adprov:readText "3" ; adprov:hasInferenceMeta :s8 .
:aDn adprov:hasSource :dn ; adprov:assertedAbout :dn ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
    adprov:hasValueEntity :s601 ; adprov:hasInferenceMeta :s6 ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :linker ; adprov:acceptedUnder "rule:unique-match/1" .
:a1 adprov:hasSource :n1 ; adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :layout1 ; adprov:hasInferenceMeta :s9 .
:a3 adprov:hasSource :n3 ; adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :layout2 ; adprov:hasInferenceMeta :s9 ; adprov:hasAcceptance adprov:Accepted .
:a3b adprov:hasSource :n3 ; adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :layout3 ; adprov:hasInferenceMeta :review ; adprov:supersedes :a3 ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :alice .
"""
    # the drawing number was found by the detection that drew its box, the layout numbers by the step that read them; a1
    # waits for review; a3 was corrected by a person, so only a3b is in force
    assert rows("# CQ 6.1", data, "number", "foundBy", "linkedBy", "target", "acceptance", "acceptedBy", "rule") == {
        ("dn", "s5", "s6", "s601", "Accepted", "linker", "rule:unique-match/1"),
        ("n1", "s8", "s9", "layout1", "Pending", None, None),
        ("n3", "s8", "review", "layout3", "Accepted", "alice", None)}


def test_cq_6_2_finds_the_targets_linked_against_a_revised_index():
    data = """:v2 prov:wasRevisionOf :v1 .
:link1 adprov:hasStepKind adprov:EntityLinking ; prov:used :v1 , :config .
:link2 adprov:hasStepKind adprov:EntityLinking ; prov:used :v2 .
:detect adprov:hasStepKind adprov:RegionDetection ; prov:used :v1 .
:a1 adprov:hasInferenceMeta :link1 ; adprov:hasValueEntity :t1 .
:a2 adprov:hasInferenceMeta :link2 ; adprov:hasValueEntity :t2 .
:d1 adprov:hasInferenceMeta :detect .
"""
    # a2 used the latest version; d1 used v1 but is a detection, not a link
    assert rows("# CQ 6.2", data, "assertion", "target", "usedVersion") == {("a1", "t1", "v1")}


def test_cq_6_3_finds_the_layout_targets_whose_drawing_assertion_was_superseded_in_the_same_reference():
    data = """:refA admeta:contains :dnA . :refB admeta:contains :dnB .
:dA1 adprov:hasAssertionKind adsym:ReferencedDrawingField ; adprov:hasSource :dnA .
:dA2 adprov:hasAssertionKind adsym:ReferencedDrawingField ; adprov:hasSource :dnA ;
     adprov:supersedes :dA1 ; adprov:hasAcceptance adprov:Accepted .
:dB1 adprov:hasAssertionKind adsym:ReferencedDrawingField ; adprov:hasSource :dnB ; adprov:hasAcceptance adprov:Accepted .
:s9 prov:used :dA1 , :dB1 .
:la1 adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:assertedAbout :refA ; adprov:hasInferenceMeta :s9 ;
     adprov:hasValueEntity :layout1 .
:la2 adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:assertedAbout :refA ; adprov:hasInferenceMeta :s9 .
:la3 adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:assertedAbout :refA ; adprov:supersedes :la2 ;
     adprov:hasAcceptance adprov:Accepted .
:lb1 adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:assertedAbout :refB ; adprov:hasInferenceMeta :s9 .
"""
    # the step used the drawing assertions of both references, but lb1 is in refB, whose drawing assertion stands; la2 was
    # linked again (la3)
    assert rows("# CQ 6.3", data, "assertion", "reference", "target", "drawingAssertion", "supersededBy") == {
        ("la1", "refA", "layout1", "dA1", "dA2")}


def test_cq_7_1_gives_why_each_number_has_no_accepted_target():
    data = DRAWING_GA001 + """:layout adsym:hasReferenceSymbol :symA ; admeta:contains :inlineB , :detection , :bare .
:symA a adsym:ReferenceSymbol ; admeta:contains :dnA , :lA1 , :lA2 , :lA3 , :lA4 , :lA5 .
:dnA a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :drawingA .
:lA1 a adsym:LayoutIdentifierMention . :lA2 a adsym:LayoutIdentifierMention . :lA3 a adsym:LayoutIdentifierMention .
:lA4 a adsym:LayoutIdentifierMention . :lA5 a adsym:LayoutIdentifierMention .
:aDnA adprov:hasSource :dnA ; adprov:assertedAbout :dnA ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
      adprov:hasValueEntity :drawingA ; adprov:hasAcceptance adprov:Accepted .
:aA1 adprov:hasSource :lA1 ; adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
     adprov:hasOutcome adprov:NotFound ; adprov:hasInferenceMeta :s9 .
:aA2 adprov:hasSource :lA2 ; adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
     adprov:hasValueEntity :layoutA2 ; adprov:hasAcceptance adprov:Accepted .
:symA adsym:referencesLayout :layoutA2 .
:aA3 adprov:hasSource :lA3 ; adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
     adprov:hasValueEntity :layoutA3 ; adprov:hasAcceptance adprov:Accepted .
:aA5 adprov:hasSource :lA5 ; adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
     adprov:hasValueEntity :layoutA5 ; adprov:hasAcceptance adprov:Rejected .
:inlineB a adsym:InlineLayoutDrawingReference ; admeta:contains :dnB , :lB1 .
:dnB a adsym:DrawingIdentifierMention . :lB1 a adsym:LayoutIdentifierMention .
:aB1 adprov:hasSource :dnB ; adprov:assertedAbout :dnB ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
     adprov:hasValueEntity :drawingB1 ; adprov:hasAcceptance adprov:Pending .
:aB2 adprov:hasSource :dnB ; adprov:assertedAbout :dnB ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
     adprov:hasValueEntity :drawingB2 .
:aLB1 adprov:hasSource :lB1 ; adprov:assertedAbout :inlineB ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
      adprov:hasOutcome adprov:NotAttempted ; adprov:hasInferenceMeta :s9 .
:s9 prov:used :aB1 , :aB2 , :aDnA .
:detection a adprov:InferredEntity ; admeta:contains :lX .
:lX a adsym:LayoutIdentifierMention .
:bare a adsym:DrawingIdentifierMention .
"""
    found = rows("# CQ 7.1", data, "number", "reason", "dependsOn", "dependencyReason")
    # dnA and lA2 have targets; lA3 is accepted, not promoted; lA4 has no assertion; the drawing number of the inline
    # reference has two candidates, so its layout number was not looked up, and the row names both; the step also used
    # aDnA, which is about another reference, and lA1 was looked up by the same step, so it names no dependency. A detection
    # not yet typed and a bare drawing number are left out.
    assert found == {
        ("lA1", "NotFound", None, None),
        ("lA3", "AcceptedNotPromoted", None, None),
        ("lA4", "NotProcessed", None, None),
        ("lA5", "Rejected", None, None),
        ("dnB", "Pending", None, None),
        ("lB1", "NotAttempted", "aB1", "Pending"),
        ("lB1", "NotAttempted", "aB2", "Pending"),
    }
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    dnb_rows = [r for r in graph.query(recorded_query("# CQ 7.1")) if short(r["number"]) == "dnB"]
    # several Pending rows for one number are several candidates
    assert sorted(short(r["value"]) for r in dnb_rows) == ["drawingB1", "drawingB2"]


def test_cq_7_2_lists_the_references_whose_numbers_could_not_be_read():
    data = DRAWING_GA001 + """:layout adsym:hasReferenceSymbol :symA , :symB .
:aA adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ;
    adprov:hasOutcome adprov:Inconclusive ; adprov:hasInferenceMeta :s8 .
:aB adprov:assertedAbout :symB ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ; adprov:hasOutcome adprov:Inconclusive .
:aB2 adprov:assertedAbout :symB ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ;
     adprov:supersedes :aB ; adprov:hasAcceptance adprov:Accepted .
:other admeta:hasLayout :l2 . :l2 adsym:hasReferenceSymbol :symC .
:aC adprov:assertedAbout :symC ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ; adprov:hasOutcome adprov:Inconclusive .
"""
    # symB's abstention was resolved by a person; symC is on another drawing
    assert rows("# CQ 7.2", data, "reference", "step") == {("symA", "s8")}


def test_cq_7_3_tells_apart_what_a_rule_accepted_what_a_person_accepted_and_what_waits():
    data = """:set admeta:packageName "X" . :setY admeta:packageName "Y" .
:d1 admeta:belongsToPackage :set ; admeta:hasLayout :layout .
:d2 admeta:belongsToPackage :setY ; admeta:hasLayout :layoutY .
:layout adsym:hasReferenceSymbol :sym . :layoutY adsym:hasReferenceSymbol :symY .
:sym admeta:contains :dn .
:alice a adprov:Person .
:aDn adprov:assertedAbout :dn ; adprov:hasAssertionKind adsym:ReferencedDrawingField ; adprov:hasValueEntity :t0 ;
     adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :linker ; adprov:acceptedUnder "rule:unique-match/1" .
:a1 adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :t1 ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :alice .
:a2 adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :t2 .
:a3 adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :t3 ;
    adprov:hasAcceptance adprov:Rejected .
:a4 adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :t4 .
:a5 adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :t5 ;
    adprov:supersedes :a4 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :alice .
:aY adprov:assertedAbout :symY ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :tY .
"""
    # a3 was rejected and a4 superseded; symY is in another drawing set
    assert rows("# CQ 7.3", data, "assertion", "target", "review") == {
        ("aDn", "t0", "AcceptedByRule"), ("a1", "t1", "AcceptedByPerson"), ("a2", "t2", "WaitsForPerson"),
        ("a5", "t5", "AcceptedByPerson")}


def test_cq_7_5_lists_the_detections_whose_type_is_pending_or_rejected():
    data = """:t1 adprov:assertedAbout :det1 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:ReferenceSymbol ;
    adprov:hasAcceptance adprov:Pending ; adprov:hasConfidence "0.4"^^xsd:decimal .
:t2 adprov:assertedAbout :det2 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:ReferenceSymbol .
:t3 adprov:assertedAbout :det3 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:ReferenceSymbol ;
    adprov:hasAcceptance adprov:Rejected .
:t4 adprov:assertedAbout :det4 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:ReferenceSymbol ;
    adprov:hasAcceptance adprov:Accepted .
:t5 adprov:assertedAbout :det5 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:ReferenceSymbol ;
    adprov:hasAcceptance adprov:Rejected .
:t5b adprov:assertedAbout :det5 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:ReferenceSymbol ;
     adprov:supersedes :t5 ; adprov:hasAcceptance adprov:Accepted .
:t6 adprov:assertedAbout :det4 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity admeta:Titleblock .
"""
    # det4 is accepted (its pending runner-up class is not a reference symbol); det5's rejection was overturned
    assert rows("# CQ 7.5", data, "detection", "acceptance", "confidence") == {
        ("det1", "Pending", "0.4"), ("det2", "Pending", None), ("det3", "Rejected", None)}


def test_every_query_of_groups_5_to_7_is_recorded_except_cq_6_4():
    text = ORSD.read_text(encoding="utf-8")
    for cq in ("5.1", "5.2", "5.3", "5.4", "5.5", "6.1", "6.2", "6.3", "7.1", "7.2", "7.3", "7.5"):
        assert recorded_query(f"# CQ {cq}:")
    assert "# CQ 6.4" not in text and "# CQ 7.4" not in text
