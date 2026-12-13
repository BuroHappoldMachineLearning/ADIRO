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
# a layout contains its standalone references and other elements, and is not itself a reference
LAYOUT_DISTRACTORS = """:layout a admeta:Layout ; admeta:contains :standalone , :dim .
:standalone a adsym:StandaloneDrawingReference ; adgeom:hasBoundingBox :sbox .
:rs adprov:isReadingOf :standalone ; adprov:readText "S601" .
:sbox adgeom:inCoordinateFrame :frame5 ; adprov:hasInferenceMeta :standaloneDetector .
:dim a admeta:DrawingElement ; adgeom:hasBoundingBox :dbox . :dbox adgeom:inCoordinateFrame :frame5 ; adprov:hasInferenceMeta :dimDetector .
:frame5 adgeom:describesPage :p5 . :p5 adprov:pageNumber 5 ; adprov:belongsToFile :file .
"""
# another reference on the same drawing, to another drawing
OTHER_REFERENCE = """:layout adsym:hasReferenceSymbol :sym602 .
:sym602 a adsym:ReferenceSymbol ; admeta:contains :dn602 , :n7 .
:dn602 a adsym:DrawingIdentifierMention .
:r602 adprov:isReadingOf :dn602 ; adprov:readText "S602" ; adprov:hasInferenceMeta :s1 .
:r7 adprov:isReadingOf :n7 ; adprov:readText "7" ; adprov:hasInferenceMeta :s8 .
:a7 adprov:hasSource :n7 ; adprov:assertedAbout :sym602 ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :layout7 ; adprov:hasInferenceMeta :s9 .
"""


def test_cq_5_1_gives_the_file_and_page_of_each_reference_to_the_drawing():
    data = DRAWING_GA001 + LAYOUT_DISTRACTORS + """:layout adsym:hasReferenceSymbol :sym , :sym602 ; admeta:contains :inline .
:sym a adsym:ReferenceSymbol ; admeta:contains :dn ; adgeom:hasBoundingBox :box1 .
:dn a adsym:DrawingIdentifierMention . :dnInline a adsym:DrawingIdentifierMention . :dn602 a adsym:DrawingIdentifierMention .
:r1 adprov:isReadingOf :dn ; adprov:readText "S601" .
:box1 adgeom:inCoordinateFrame :frame2 . :frame2 adgeom:describesPage :p2 .
:inline a adsym:InlineLayoutDrawingReference ; admeta:contains :dnInline .
:r2 adprov:isReadingOf :dnInline ; adprov:readText "S601"@en .
:dnInline adgeom:hasBoundingBox :box2 . :box2 adgeom:inCoordinateFrame :frame4 . :frame4 adgeom:describesPage :p4 .
:sym602 a adsym:ReferenceSymbol ; admeta:contains :dn602 ; adgeom:hasBoundingBox :box3 .
:r3 adprov:isReadingOf :dn602 ; adprov:readText "S602" .
:box3 adgeom:inCoordinateFrame :frame3 . :frame3 adgeom:describesPage :p3 .
:p2 adprov:pageNumber 2 ; adprov:belongsToFile :file .
:p3 adprov:pageNumber 3 ; adprov:belongsToFile :file .
:p4 adprov:pageNumber 4 ; adprov:belongsToFile :file .
:file adprov:fileName "A101.pdf" .
"""
    # the inline reference has no box of its own: the box of its drawing number gives the page; S602 is another reference;
    # the layout, which contains a standalone reference read "S601", is not a reference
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
:tOther adprov:assertedAbout <https://example.org/adiro/uc03#symbol-1> ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity adsym:ReferenceSymbol ; adprov:hasConfidence "0.10"^^xsd:decimal .
:tTitle adprov:assertedAbout <https://example.org/adiro/uc03#symbol-1> ; adprov:hasAssertionKind adprov:DetectedType ;
    adprov:hasValueEntity admeta:Titleblock ; adprov:hasConfidence "0.20"^^xsd:decimal .
:symbol2 adgeom:hasBoundingBox :box2 . :box2 adgeom:bboxXYXY "1 2 3 4" ; adgeom:inCoordinateFrame :frame2 .
:frame2 adgeom:coordinateSpace "page_pixel" ; adgeom:unit "px" .
"""
    # tOther is of another kind and tTitle a detected title block; t1 is superseded by an accepted correction, so only t2's confidence is in force
    assert rows("# CQ 5.3", data, "confidence", "xyxy", "space", "unit") == {
        ("0.95", "10 20 30 40", "page_display_pt", "pt")}


def test_cq_5_4_gives_the_text_read_for_each_number_and_its_step():
    data = DRAWING_GA001 + LAYOUT_DISTRACTORS + OTHER_REFERENCE + """:layout adsym:hasReferenceSymbol :sym .
:sym a adsym:ReferenceSymbol ; admeta:contains :dn , :n1 , :n3 .
:dn a adsym:DrawingIdentifierMention .
:rdn adprov:isReadingOf :dn ; adprov:readText "S601" ; adprov:hasInferenceMeta :s1 .
:rn1 adprov:isReadingOf :n1 ; adprov:readText "1" ; adprov:hasInferenceMeta :s8 .
:rn3 adprov:isReadingOf :n3 ; adprov:readText "3" ; adprov:hasInferenceMeta :s8 .
"""
    # sym602 is a reference to S602; the layout, which contains a standalone reference read "S601", is not a reference
    assert rows("# CQ 5.4", data, "number", "text", "step") == {
        ("dn", "S601", "s1"), ("n1", "1", "s8"), ("n3", "3", "s8")}


def test_cq_5_5_lists_the_pages_searched_for_references_on_which_none_is_in_the_store():
    data = """:file adprov:fileName "A101.pdf" .
:p1 adprov:belongsToFile :file ; adprov:pageNumber 1 .
:p2 adprov:belongsToFile :file ; adprov:pageNumber 2 .
:p3 adprov:belongsToFile :file ; adprov:pageNumber 3 .
:p4 adprov:belongsToFile :file ; adprov:pageNumber 4 .
:q9 adprov:belongsToFile :otherFile ; adprov:pageNumber 9 . :otherFile adprov:fileName "B202.pdf" .
:d1 adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor adsym:ReferenceSymbol ; prov:used :p1 , :p2 , :p3 , :q9 .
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
:odd adgeom:hasBoundingBox :b4 . :b4 adgeom:inCoordinateFrame :f3 .
:t4 adprov:assertedAbout :odd ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity adsym:ReferenceSymbol .
:titleblock adgeom:hasBoundingBox :b5 . :b5 adgeom:inCoordinateFrame :f3 .
:t5 adprov:assertedAbout :titleblock ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity admeta:Titleblock .
"""
    # p1 has a symbol, p2 a detection waiting for review; p3's only detection of a symbol was rejected (t4 is of another
    # kind, t5 a title block); p4 was searched for a title
    # block, and by a step that failed
    assert rows("# CQ 5.5", data, "number", "lookedFor") == {("3", "ReferenceSymbol")}


def test_cq_6_1_gives_for_each_number_the_steps_the_target_and_its_review():
    data = DRAWING_GA001 + LAYOUT_DISTRACTORS + OTHER_REFERENCE + """:layout adsym:hasReferenceSymbol :sym .
:sym a adsym:ReferenceSymbol ; admeta:contains :dn , :n1 , :n3 .
:dn a adsym:DrawingIdentifierMention ; adgeom:hasBoundingBox :box . :box adprov:hasInferenceMeta :s5 .
:rdn adprov:isReadingOf :dn ; adprov:readText "S601" ; adprov:hasInferenceMeta :s1 .
:rn1 adprov:isReadingOf :n1 ; adprov:readText "1" ; adprov:hasInferenceMeta :s8 .
:rn3 adprov:isReadingOf :n3 ; adprov:readText "3" ; adprov:hasInferenceMeta :s8 .
:aDn adprov:hasSource :dn ; adprov:assertedAbout :dn ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
    adprov:hasValueEntity :s601 ; adprov:hasInferenceMeta :s6 ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :linker ; adprov:acceptedUnder "rule:unique-match/1" .
:a1 adprov:hasSource :n1 ; adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :layout1 ; adprov:hasInferenceMeta :s9 .
:aX adprov:hasSource :n1 ; adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ;
    adprov:hasValueEntity :somethingElse ; adprov:hasInferenceMeta :sX .
:a3 adprov:hasSource :n3 ; adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :layout2 ; adprov:hasInferenceMeta :s9 ; adprov:hasAcceptance adprov:Accepted .
:a3b adprov:hasSource :n3 ; adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :layout3 ; adprov:hasInferenceMeta :review ; adprov:supersedes :a3 ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :alice .
"""
    # the drawing number was found by the detection that drew its box, the layout numbers by the step that read them; a1
    # waits for review; a3 was corrected by a person, so only a3b is in force. sym602's number 7 is in a reference to S602,
    # and the layout's dimension is not a printed number of a reference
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
:dB2 adprov:hasAssertionKind adsym:ReferencedDrawingField ; adprov:hasSource :dnB ; adprov:supersedes :dB1 ;
     adprov:hasAcceptance adprov:Pending .
:s9 prov:used :dA1 , :dB1 .
:la1 adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:assertedAbout :refA ; adprov:hasInferenceMeta :s9 ;
     adprov:hasValueEntity :layout1 .
:la2 adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:assertedAbout :refA ; adprov:hasInferenceMeta :s9 .
:la3 adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:assertedAbout :refA ; adprov:supersedes :la2 ;
     adprov:hasAcceptance adprov:Accepted .
:lb1 adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:assertedAbout :refB ; adprov:hasInferenceMeta :s9 .
"""
    # the step used the drawing assertions of both references, but lb1 is in refB, whose drawing assertion stands (its correction dB2 is only pending); la2 was
    # linked again (la3)
    assert rows("# CQ 6.3", data, "assertion", "reference", "target", "drawingAssertion", "supersededBy") == {
        ("la1", "refA", "layout1", "dA1", "dA2")}


def test_cq_6_4_gives_how_the_caption_fields_of_a_layout_were_read_and_reviewed():
    data = """:s601 admeta:drawingIdentifier "S601" ; admeta:hasLayout :l3 , :l4 .
:s602 admeta:drawingIdentifier "S602" ; admeta:hasLayout :m3 .
:l3 admeta:layoutIdentifier "3" . :l4 admeta:layoutIdentifier "4" . :m3 admeta:layoutIdentifier "3" .
:s3 dcterms:isPartOf :run1 . :review dcterms:isPartOf :run2 .
:num adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutNumberField ; adprov:hasLiteralValue "3" ;
     adprov:hasInferenceMeta :s3 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :rule ; adprov:acceptedUnder "rule:caption/1" .
:title adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutTitleField ; adprov:hasLiteralValue "MULLION HEAD" ;
     adprov:hasInferenceMeta :s3 .
:scale adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutScaleField ; adprov:hasLiteralValue "1:50" ;
     adprov:hasInferenceMeta :s3 ; adprov:hasAcceptance adprov:Accepted .
:scale2 adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutScaleField ; adprov:hasLiteralValue "1:5" ;
     adprov:hasInferenceMeta :review ; adprov:supersedes :scale ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :alice .
:target adprov:assertedAbout :l3 ; adprov:hasAssertionKind adsym:ReferencedLayoutField .
:other adprov:assertedAbout :l4 ; adprov:hasAssertionKind admeta:LayoutTitleField ; adprov:hasLiteralValue "SILL" .
:elsewhere adprov:assertedAbout :m3 ; adprov:hasAssertionKind admeta:LayoutTitleField ; adprov:hasLiteralValue "PLAN" .
"""
    # the scale read as 1:50 was corrected by a person, so only the correction is in force; the title waits for review; an
    # assertion of another kind about the layout, the other layout of S601 and layout 3 of S602 are not listed
    assert rows("# CQ 6.4", data, "assertion", "kind", "value", "step", "run", "acceptance", "acceptedBy", "rule") == {
        ("num", "LayoutNumberField", "3", "s3", "run1", "Accepted", "rule", "rule:caption/1"),
        ("title", "LayoutTitleField", "MULLION HEAD", "s3", "run1", "Pending", None, None),
        ("scale2", "LayoutScaleField", "1:5", "review", "run2", "Accepted", "alice", None)}


def test_cq_6_4_keeps_outcomes_unstepped_assertions_and_what_a_pending_or_chained_correction_leaves_in_force():
    data = """:s601 admeta:drawingIdentifier "S601" ; admeta:hasLayout :l3 .
:l3 admeta:layoutIdentifier "3" .
:s3 dcterms:isPartOf :run1 .
:n1 adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutNumberField ; adprov:hasLiteralValue "8" ;
    adprov:hasInferenceMeta :s3 .
:n2 adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutNumberField ; adprov:hasLiteralValue "B" ;
    adprov:supersedes :n1 ; adprov:hasAcceptance adprov:Rejected .
:n3 adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutNumberField ; adprov:hasLiteralValue "3" ;
    adprov:hasInferenceMeta :s3 ; adprov:supersedes :n2 ; adprov:hasAcceptance adprov:Accepted .
:t1 adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutTitleField ; adprov:hasLiteralValue "MULLION" .
:t2 adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutTitleField ; adprov:hasLiteralValue "MULLION HEAD" ;
    adprov:hasInferenceMeta :s3 ; adprov:supersedes :t1 .
:sc adprov:assertedAbout :l3 ; adprov:hasAssertionKind admeta:LayoutScaleField ; adprov:hasOutcome adprov:NotPrinted ;
    adprov:hasInferenceMeta :s3 ; adprov:hasAcceptance adprov:Accepted .
"""
    # n1 is superseded through a chain: its direct correction n2 was rejected, and n3, accepted, corrects n2; t1 was entered
    # with no step and its correction t2 is only pending, so both are in force; the caption printed no scale (an outcome)
    assert rows("# CQ 6.4", data, "assertion", "value", "outcome", "step", "run", "acceptance") == {
        ("n3", "3", None, "s3", "run1", "Accepted"),
        ("t1", "MULLION", None, None, None, "Pending"),
        ("t2", "MULLION HEAD", None, "s3", "run1", "Pending"),
        ("sc", None, "NotPrinted", "s3", "run1", "Accepted")}


def test_cq_7_1_gives_why_each_number_has_no_accepted_target():
    data = DRAWING_GA001 + """:layout adsym:hasReferenceSymbol :symA ; admeta:contains :inlineB , :detection , :bare .
:symA a adsym:ReferenceSymbol ; admeta:contains :dnA , :lA1 , :lA2 , :lA3 , :lA4 , :lA5 , :lA6 , :lA7 , :leader .
:leader a admeta:DrawingElement .
:dnA a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :drawingA .
:lA1 a adsym:LayoutIdentifierMention . :lA2 a adsym:LayoutIdentifierMention . :lA3 a adsym:LayoutIdentifierMention .
:lA4 a adsym:LayoutIdentifierMention . :lA5 a adsym:LayoutIdentifierMention .
:lA6 a adsym:LayoutIdentifierMention . :lA7 a adsym:LayoutIdentifierMention .
:aA1x adprov:hasSource :lA1 ; adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ;
      adprov:hasOutcome adprov:Inconclusive .
:aA6 adprov:hasSource :lA6 ; adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
     adprov:hasValueEntity :layoutA6 ; adprov:hasAcceptance adprov:Accepted .
:symA adsym:referencesLayout :layoutA6 .
:aA6b adprov:hasSource :lA6 ; adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
      adprov:hasValueEntity :layoutA6b ; adprov:hasAcceptance adprov:Accepted ; adprov:supersedes :aA6 .
:aA7 adprov:hasSource :lA7 ; adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
     adprov:hasValueEntity :layoutA2 .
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
:aB3 adprov:hasSource :dnB ; adprov:assertedAbout :dnB ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
     adprov:hasOutcome adprov:NotFound ; adprov:hasInferenceMeta :s10 .
:aBold adprov:hasSource :dnB ; adprov:assertedAbout :dnB ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
       adprov:hasValueEntity :drawingBold .
:aBfix adprov:hasSource :dnB ; adprov:assertedAbout :dnB ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
       adprov:hasOutcome adprov:NotFound ; adprov:supersedes :aBold ; adprov:hasAcceptance adprov:Accepted .
:s9 prov:used :aB1 , :aB2 , :aDnA , :aBold .
:detection a adprov:InferredEntity ; admeta:contains :lX .
:lX a adsym:LayoutIdentifierMention .
:bare a adsym:DrawingIdentifierMention .
"""
    found = rows("# CQ 7.1", data, "number", "reason", "dependsOn", "dependencyReason")
    # dnA and lA2 have targets; lA3 is accepted, not promoted; lA4 has no assertion; the drawing number of the inline
    # reference has two candidates, so its layout number was not looked up, and the row names both; the step also used
    # aDnA, which is about another reference, and lA1 was looked up by the same step, so it names no dependency. A detection
    # not yet typed and a bare drawing number are left out. lA6's promoted target came from aA6, which aA6b corrected, so it
    # has none in force; lA7's pending assertion names a layout promoted from another number; the assertion of another kind
    # read from lA1 gives no row; aB3, made by a later step, is not what lB1's step depended on, and aBold, which it did
    # use, has been corrected (aBfix). The symbol's leader line is not a printed number.
    assert found == {
        ("lA6", "AcceptedNotPromoted", None, None),
        ("lA7", "Pending", None, None),
        ("dnB", "NotFound", None, None),
        ("lA1", "NotFound", None, None),
        ("lA3", "AcceptedNotPromoted", None, None),
        ("lA4", "NotProcessed", None, None),
        ("lA5", "Rejected", None, None),
        ("dnB", "Pending", None, None),
        ("lB1", "NotAttempted", "aB1", "Pending"),
        ("lB1", "NotAttempted", "aB2", "Pending"),
    }
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    results = list(graph.query(recorded_query("# CQ 7.1")))
    # a superseded assertion gives no row of its own
    assert {short(r["assertion"]) for r in results if short(r["number"]) == "lA6"} == {"aA6b"}
    dnb_rows = [r for r in results if short(r["number"]) == "dnB" and short(r["reason"]) == "Pending"]
    # several Pending rows for one number are several candidates
    assert sorted(short(r["value"]) for r in dnb_rows) == ["drawingB1", "drawingB2"]


def test_cq_7_2_lists_the_references_whose_numbers_could_not_be_read():
    data = DRAWING_GA001 + """:layout adsym:hasReferenceSymbol :symA , :symB .
:aA adprov:assertedAbout :symA ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ;
    adprov:hasOutcome adprov:Inconclusive ; adprov:hasInferenceMeta :s8 .
:aB adprov:assertedAbout :symB ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ; adprov:hasOutcome adprov:Inconclusive .
:aB2 adprov:assertedAbout :symB ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ;
     adprov:supersedes :aB ; adprov:hasAcceptance adprov:Accepted .
:aBx adprov:assertedAbout :symB ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasOutcome adprov:Inconclusive .
:other admeta:hasLayout :l2 . :l2 adsym:hasReferenceSymbol :symC .
:aC adprov:assertedAbout :symC ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ; adprov:hasOutcome adprov:Inconclusive .
"""
    # symB's abstention was resolved by a person, and aBx is of another kind; symC is on another drawing
    assert rows("# CQ 7.2", data, "reference", "step") == {("symA", "s8")}


def test_cq_7_3_tells_apart_what_a_rule_accepted_what_a_person_accepted_and_what_waits():
    data = """:set admeta:packageName "X" . :setY admeta:packageName "Y" .
:d1 admeta:belongsToPackage :set ; admeta:hasLayout :layout .
:d2 admeta:belongsToPackage :setY ; admeta:hasLayout :layoutY .
:layout adsym:hasReferenceSymbol :sym ; admeta:contains :inline . :layoutY adsym:hasReferenceSymbol :symY .
:sym a adsym:ReferenceSymbol ; admeta:contains :dn . :symY a adsym:ReferenceSymbol .
:dn a adsym:DrawingIdentifierMention .
:inline a adsym:InlineLayoutDrawingReference .
:aI adprov:assertedAbout :inline ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :tI ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :linker .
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
:aX adprov:assertedAbout :sym ; adprov:hasAssertionKind adsym:ReferenceIdentifiersField ; adprov:hasValueEntity :tX ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :linker .
:aY adprov:assertedAbout :symY ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :tY .
"""
    # a3 was rejected and a4 superseded; symY is in another drawing set. Each target is listed once, under its reference:
    # not again under the drawing number in the symbol, nor under the layout that contains the inline reference
    expected = {
        ("sym", "aDn", "t0", "AcceptedByRule"), ("sym", "a1", "t1", "AcceptedByPerson"), ("sym", "a2", "t2", "WaitsForPerson"),
        ("sym", "a5", "t5", "AcceptedByPerson"), ("inline", "aI", "tI", "AcceptedByRule")}
    assert rows("# CQ 7.3", data, "reference", "assertion", "target", "review") == expected
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    assert len(list(graph.query(recorded_query("# CQ 7.3")))) == len(expected)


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
:t7 adprov:assertedAbout :det7 ; adprov:hasAssertionKind adsym:ReferencedLayoutField ; adprov:hasValueEntity adsym:ReferenceSymbol .
:m1 adprov:assertedAbout :men1 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:DrawingIdentifierMention ;
    adprov:hasAcceptance adprov:Pending ; adprov:hasConfidence "0.6"^^xsd:decimal .
:m2 adprov:assertedAbout :men2 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:DrawingIdentifierMention ;
    adprov:hasAcceptance adprov:Rejected .
:m3 adprov:assertedAbout :men3 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:DrawingIdentifierMention ;
    adprov:hasAcceptance adprov:Accepted .
:m4 adprov:assertedAbout :men4 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:DrawingIdentifierMention ;
    adprov:hasAcceptance adprov:Rejected .
:m4b adprov:assertedAbout :men4 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:DrawingIdentifierMention ;
     adprov:supersedes :m4 ; adprov:hasAcceptance adprov:Accepted .
:i1 adprov:assertedAbout :inl1 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:InlineLayoutDrawingReference ;
    adprov:hasAcceptance adprov:Pending .
"""
    # det4 is accepted (its pending runner-up class is not a reference symbol); det5's rejection was overturned; t7 is of
    # another kind. The same holds for a printed drawing number: men1 and men2 are listed, men3 is accepted, men4's rejection
    # was overturned. An inline reference is parsed, not detected, so a type assertion about one (inl1) is not asked about.
    assert rows("# CQ 7.5", data, "detection", "acceptance", "confidence") == {
        ("det1", "Pending", "0.4"), ("det2", "Pending", None), ("det3", "Rejected", None),
        ("men1", "Pending", "0.6"), ("men2", "Rejected", None)}


def test_every_query_of_groups_5_to_7_is_recorded_except_cq_7_4():
    """CQ 7.4 is answered by a data check; CQ 6.4 has its query since its terms landed (#357)."""
    text = ORSD.read_text(encoding="utf-8")
    for cq in ("5.1", "5.2", "5.3", "5.4", "5.5", "6.1", "6.2", "6.3", "6.4", "7.1", "7.2", "7.3", "7.5"):
        assert recorded_query(f"# CQ {cq}:")
    assert "# CQ 7.4" not in text


# CQ Groups 1-4 and I read the query layer. Four drawings of project X (GA-001, ST-201, A-100, C-300) and two of
# project Y (ST-202, B-200); ST-201 has a section (1), two details (2, 3) and another section (4).
NETWORK = """:px admeta:projectName "X" . :py admeta:projectName "Y" .
:ga001 admeta:drawingIdentifier "GA-001" ; admeta:belongsToProject :px ; admeta:hasLayout :ga1 , :ga2 ; admeta:contains :tb .
:st201 admeta:drawingIdentifier "ST-201" ; admeta:belongsToProject :px ; admeta:hasLayout :st1 , :st2 , :st3 , :st4 .
:st202 admeta:drawingIdentifier "ST-202" ; admeta:belongsToProject :py ; admeta:hasLayout :sy1 .
:a100 admeta:drawingIdentifier "A-100" ; admeta:belongsToProject :px ; admeta:hasLayout :a1 .
:b200 admeta:drawingIdentifier "B-200" ; admeta:belongsToProject :py ; admeta:hasLayout :b1 .
:c300 admeta:drawingIdentifier "C-300" ; admeta:belongsToProject :px ; admeta:hasLayout :c1 .
:st1 admeta:layoutIdentifier "1" ; admeta:hasLayoutContentType :t1 . :t1 a admeta:Section .
:st2 admeta:layoutIdentifier "2" ; admeta:hasLayoutContentType :t2 . :t2 a admeta:Detail .
:st3 admeta:layoutIdentifier "3" ; admeta:hasLayoutContentType :t3 . :t3 a admeta:Detail .
:st4 admeta:layoutIdentifier "4" ; admeta:hasLayoutContentType :t4 . :t4 a admeta:Section .
:sy1 admeta:layoutIdentifier "2" ; admeta:hasLayoutContentType :t5 . :t5 a admeta:Section .
:ga2 admeta:layoutIdentifier "2" ; admeta:hasLayoutContentType :t6 . :t6 a admeta:Plan .
# on GA-001: five symbols (g4 has no accepted target, g6 targets GA-001 itself), two inline references, a standalone
# reference, another element, and the drawing's own number in its title block
:ga1 adsym:hasReferenceSymbol :g1 , :g2 ; admeta:contains :g3 , :g4 , :g6 , :inl , :inl2 , :std , :dim .
:g1 a adsym:ReferenceSymbol ; admeta:contains :g1dn , :g1ln ; adsym:referencesLayout :st2 .
:g1dn a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :st201 .
:g1ln a adsym:LayoutIdentifierMention .
:g2 a adsym:ReferenceSymbol ; adsym:referencesLayout :st1 .
:g3 a adsym:ReferenceSymbol ; adsym:referencesLayout :sy1 .
:g4 a adsym:ReferenceSymbol ; admeta:contains :g4dn .
:g4dn a adsym:DrawingIdentifierMention .
:g6 a adsym:ReferenceSymbol ; adsym:referencesLayout :ga2 .
:inl a adsym:InlineLayoutDrawingReference ; admeta:contains :inldn ; adsym:referencesLayout :st3 .
:inldn a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :st201 .
:inl2 a adsym:InlineLayoutDrawingReference ; adsym:referencesLayout :st4 .
:std a adsym:StandaloneDrawingReference , adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :st202 .
:dim a admeta:DrawingElement .
:tb admeta:contains :tbdn . :tbdn a adsym:DrawingIdentifierMention .
# on the other drawings
:a1 adsym:hasReferenceSymbol :x1 , :x2 .
:x1 a adsym:ReferenceSymbol ; adsym:referencesLayout :ga2 .
:x2 a adsym:ReferenceSymbol ; adsym:referencesLayout :st2 .
:b1 adsym:hasReferenceSymbol :y1 . :y1 a adsym:ReferenceSymbol ; adsym:referencesLayout :st2 .
:c1 admeta:contains :z1 , :z2 .
:z1 a adsym:InlineLayoutDrawingReference ; admeta:contains :z1dn ; adsym:referencesLayout :st2 .
:z1dn a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :st201 .
:z2 a adsym:ReferenceSymbol ; adsym:referencesLayout :st1 .
# distractors (review of #422): each query would answer differently if it dropped its target, its type pattern or its
# source. D-400 (project X) has a section (1) and a detail (2); its symbol w1 targets layout 1 of ST-201 only, its
# layout d2 refers into ST-201 and into GA-001 by inline references only. F-600 (project Y) targets layout 2 of ST-202
# and the section of D-400. C-300's symbol z3 targets the detail of D-400. GA-001 has an inline reference into D-400 and
# a standalone reference to a drawing whose number is not read.
:d400 admeta:drawingIdentifier "D-400" ; admeta:belongsToProject :px ; admeta:hasLayout :d1 , :d2 .
:f600 admeta:drawingIdentifier "F-600" ; admeta:belongsToProject :py ; admeta:hasLayout :f1 .
:d1 admeta:layoutIdentifier "1" ; admeta:hasLayoutContentType :t7 ; adsym:hasReferenceSymbol :w1 . :t7 a admeta:Section .
:d2 admeta:layoutIdentifier "2" ; admeta:hasLayoutContentType :t8 ; admeta:contains :w2 , :w3 . :t8 a admeta:Detail .
:w1 a adsym:ReferenceSymbol ; adsym:referencesLayout :st1 .
:w2 a adsym:InlineLayoutDrawingReference ; adsym:referencesLayout :st3 .
:w3 a adsym:InlineLayoutDrawingReference ; adsym:referencesLayout :ga2 .
:f1 adsym:hasReferenceSymbol :v1 , :v2 .
:v1 a adsym:ReferenceSymbol ; adsym:referencesLayout :sy1 .
:v2 a adsym:ReferenceSymbol ; adsym:referencesLayout :d1 .
:c1 admeta:contains :z3 . :z3 a adsym:ReferenceSymbol ; adsym:referencesLayout :d2 .
:ga1 admeta:contains :inl3 , :std2 .
:inl3 a adsym:InlineLayoutDrawingReference ; adsym:referencesLayout :d2 .
:std2 a adsym:StandaloneDrawingReference , adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :unnumbered .
:unnumbered admeta:belongsToProject :px .
"""


def test_cq_1_1_and_1_2_list_and_count_the_reference_symbols_on_a_drawing():
    # reached through hasReferenceSymbol and through contains; the inline and standalone references and the other
    # element on the same layout are not symbols, and the symbols on other drawings are not on GA-001
    assert rows("# CQ 1.1", NETWORK, "symbol") == {("g1",), ("g2",), ("g3",), ("g4",), ("g6",)}
    assert rows("# CQ 1.2", NETWORK, "symbols") == {("5",)}


def test_cq_1_3_lists_the_symbols_whose_accepted_target_is_a_detail():
    # g2 and g3 target sections, g6 a plan, g4 nothing yet; the inline reference to the detail 3 is not a symbol
    assert rows("# CQ 1.3", NETWORK, "symbol", "targetLayout") == {("g1", "st2")}


def test_cq_1_4_counts_the_symbols_of_a_project_by_the_kind_of_their_target():
    # project X: g1, x2 and z3 to a detail, g2, g3, z2 and w1 to a section, g6 and x1 to a plan; y1, v1 and v2 are on
    # drawings of project Y, and the inline references are not symbols
    assert rows("# CQ 1.4", NETWORK, "type", "symbols") == {("Detail", "3"), ("Section", "4"), ("Plan", "2")}


def test_cq_2_1_resolves_a_composite_label_to_the_symbols_that_target_its_layout():
    # layout 2 of ST-202 and layout 2 of GA-001 have the same number on other drawings; the inline reference z1 to
    # 2/ST-201 is not a symbol
    assert rows("# CQ 2.1", NETWORK, "symbol", "targetLayout") == {("g1", "st2"), ("x2", "st2"), ("y1", "st2")}


def test_cq_2_2_lists_the_drawings_that_reference_a_layout_by_a_symbol_or_an_inline_reference():
    # D-400 references layouts 1 and 3 of ST-201 and layout 2 of GA-001, F-600 layout 2 of ST-202: other layouts of the
    # same drawing, and layouts with the same number on other drawings
    assert rows("# CQ 2.2", NETWORK, "drawing", "drawingIdentifier") == {
        ("ga001", "GA-001"), ("a100", "A-100"), ("b200", "B-200"), ("c300", "C-300")}


def test_cq_3_1_and_3_2_follow_the_symbols_out_of_and_into_a_drawing():
    # outgoing from GA-001: its symbols' targets, its own layout 2 included; the inline references do not count
    assert rows("# CQ 3.1", NETWORK, "targetLayout") == {("st1",), ("st2",), ("sy1",), ("ga2",)}
    # incoming to ST-201: the layouts holding a symbol that targets one of its layouts; c1 holds z2, and its inline
    # reference z1 alone would not count; d2 refers into ST-201 by an inline reference only, and f1 targets ST-202
    # and D-400
    assert rows("# CQ 3.2", NETWORK, "sourceLayout") == {("ga1",), ("a1",), ("b1",), ("c1",), ("d1",)}


def test_cq_3_3_finds_the_drawings_connected_in_either_direction_and_never_a_layout():
    # ST-201 and ST-202 are targets of GA-001's symbols, A-100 points into GA-001; GA-001's symbol to its own layout
    # does not list GA-001, and B-200 and C-300 are connected to ST-201 only; D-400 is connected to GA-001 by inline
    # references only, inl3 out of it and w3 into it
    assert rows("# CQ 3.3", NETWORK, "connectedDrawing") == {("st201",), ("st202",), ("a100",)}


def test_cq_4_1_tells_embedded_drawing_numbers_from_standalone_references():
    # the layout number g1ln and the drawing's own number in its title block are neither; z1dn is on C-300
    assert rows("# CQ 4.1", NETWORK, "occurrence", "form", "reference") == {
        ("g1dn", "embedded", "g1"), ("g4dn", "embedded", "g4"), ("inldn", "embedded", "inl"),
        ("std", "standalone", None), ("std2", "standalone", None)}


def test_cq_4_3_gives_the_accepted_drawing_of_each_drawing_number_in_a_reference_or_none():
    # g4dn has no accepted drawing yet, a missing link; the title block's own number tbdn is in no reference, so it is
    # not listed at all; z1dn is on C-300; std2 denotes a drawing whose number is not read, which is still its drawing
    assert rows("# CQ 4.3", NETWORK, "occurrence", "drawing", "drawingIdentifier") == {
        ("g1dn", "st201", "ST-201"), ("inldn", "st201", "ST-201"), ("std", "st202", "ST-202"),
        ("g4dn", None, None), ("std2", "unnumbered", None)}


def test_cq_i_1_lists_the_sections_of_a_project_referenced_from_a_drawing():
    # g2 targets section 1 and the inline reference inl2 section 4, both on ST-201 of project X; g3's section is on
    # ST-202 of project Y, and the details and the plan are not sections; the section of D-400 is referenced from
    # D-400 and F-600 only
    assert rows("# CQ-I 1", NETWORK, "targetLayout") == {("st1",), ("st4",)}


def test_cq_i_2_lists_the_drawings_of_a_project_with_a_symbol_to_a_detail_of_a_drawing():
    # B-200 is in project Y; C-300's symbol z2 targets a section, its z1 is an inline reference and its z3 targets a
    # detail of D-400, not of ST-201
    assert rows("# CQ-I 2", NETWORK, "drawing") == {("ga001",), ("a100",)}


def rows_for(marker, data, replace, *names):
    """The rows of the recorded query with each quoted identifier of `replace` swapped for another."""
    query = recorded_query(marker)
    for old, new in replace.items():
        assert f'"{old}"' in query
        query = query.replace(f'"{old}"', f'"{new}"')
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    return {tuple(short(row[name]) for name in names) for row in graph.query(query)}


def test_incoming_and_outgoing_read_the_same_path_from_a_drawing():
    # E-500 holds its symbol s1 through a note, outside any layout; F-600 attaches its layout fl with contains, not
    # hasLayout. Both point into layout 2 of GA-001, so each direction finds the other drawing. A drawing set that
    # contains E-500 is not a drawing, and the note is not a layout.
    data = """:px admeta:projectName "X" .
:ga001 admeta:drawingIdentifier "GA-001" ; admeta:belongsToProject :px ; admeta:hasLayout :ga2 .
:ga2 admeta:layoutIdentifier "2" ; admeta:hasLayoutContentType :t . :t a admeta:Detail .
:e500 admeta:drawingIdentifier "E-500" ; admeta:belongsToProject :px ; admeta:contains :note .
:note admeta:contains :s1 . :s1 a adsym:ReferenceSymbol ; adsym:referencesLayout :ga2 .
:f600 admeta:drawingIdentifier "F-600" ; admeta:belongsToProject :px ; admeta:contains :fl .
:fl a admeta:Layout ; admeta:layoutIdentifier "1" ; adsym:hasReferenceSymbol :s2 .
:s2 a adsym:ReferenceSymbol ; adsym:referencesLayout :ga2 .
:set admeta:packageName "S" ; admeta:contains :e500 .
"""
    for source in ("E-500", "F-600"):
        assert rows_for("# CQ 3.3", data, {"GA-001": source}, "connectedDrawing") == {("ga001",)}
        assert rows_for("# CQ 3.1", data, {"GA-001": source}, "targetLayout") == {("ga2",)}
    assert rows_for("# CQ 3.3", data, {}, "connectedDrawing") == {("e500",), ("f600",)}
    assert rows_for("# CQ 2.2", data, {"ST-201": "GA-001"}, "drawing") == {("e500",), ("f600",)}
    assert rows_for("# CQ-I 2", data, {"ST-201": "GA-001"}, "drawing") == {("e500",), ("f600",)}
    assert rows_for("# CQ 3.2", data, {"ST-201": "GA-001"}, "sourceLayout") == {("fl",)}


def test_every_query_of_groups_1_to_4_and_i_is_recorded():
    for cq in ("1.1", "1.2", "1.3", "1.4", "2.1", "2.2", "3.1", "3.2", "3.3", "4.1", "4.2", "4.3", "-I 1", "-I 2"):
        assert recorded_query(f"# CQ{'' if cq.startswith('-') else ' '}{cq}:")


def test_a_project_is_found_by_its_name_or_by_its_number():
    # a title block may print only the project number: project N has no name, and its number is the one asked for
    data = """:pn admeta:projectNumber "X" .
:pm admeta:projectName "M" ; admeta:projectNumber "M-1" .
:st201 admeta:drawingIdentifier "ST-201" ; admeta:belongsToProject :pn ; admeta:hasLayout :d2 , :s1 .
:d2 admeta:hasLayoutContentType :t2 . :t2 a admeta:Detail .
:s1 admeta:hasLayoutContentType :t1 . :t1 a admeta:Section .
:ga001 admeta:drawingIdentifier "GA-001" ; admeta:belongsToProject :pn ; admeta:hasLayout :g .
:g adsym:hasReferenceSymbol :m1 , :m2 . :m1 a adsym:ReferenceSymbol ; adsym:referencesLayout :d2 .
:m2 a adsym:ReferenceSymbol ; adsym:referencesLayout :s1 .
:other admeta:drawingIdentifier "B-1" ; admeta:belongsToProject :pm ; admeta:hasLayout :o .
:o adsym:hasReferenceSymbol :m3 . :m3 a adsym:ReferenceSymbol ; adsym:referencesLayout :d2 .
"""
    assert rows("# CQ 1.4", data, "type", "symbols") == {("Detail", "1"), ("Section", "1")}
    assert rows("# CQ-I 1", data, "targetLayout") == {("s1",)}
    assert rows("# CQ-I 2", data, "drawing") == {("ga001",)}


def test_the_content_type_is_read_through_has_property_too():
    # UC-01 attaches the content type with hasProperty (UC-01/FR 6), the super-property of hasLayoutContentType; the
    # layout's other hasProperty value, a status code here, is not a content type and is not counted
    data = """:px admeta:projectName "X" .
:st201 admeta:drawingIdentifier "ST-201" ; admeta:belongsToProject :px ; admeta:hasLayout :d2 , :s1 .
:d2 admeta:hasProperty :t2 , :status . :t2 a admeta:Detail . :status a admeta:StatusCode .
:s1 admeta:hasProperty :t1 . :t1 a admeta:Section .
:ga001 admeta:drawingIdentifier "GA-001" ; admeta:belongsToProject :px ; admeta:hasLayout :g .
:g adsym:hasReferenceSymbol :m1 , :m2 . :m1 a adsym:ReferenceSymbol ; adsym:referencesLayout :d2 .
:m2 a adsym:ReferenceSymbol ; adsym:referencesLayout :s1 .
"""
    assert rows("# CQ 1.3", data, "symbol", "targetLayout") == {("m1", "d2")}
    assert rows("# CQ 1.4", data, "type", "symbols") == {("Detail", "1"), ("Section", "1")}
    assert rows("# CQ-I 1", data, "targetLayout") == {("s1",)}
    assert rows("# CQ-I 2", data, "drawing") == {("ga001",)}
