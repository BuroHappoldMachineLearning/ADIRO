"""The field kinds whose accepted assertions write the target edges of a UC-03 reference (#355, decided in #347)."""
import re
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph, Namespace  # noqa: E402
from rdflib.namespace import RDF, SKOS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MD = Namespace("https://w3id.org/adiro/adiro_drawing_metadata#")
SYM = Namespace("https://w3id.org/adiro/adiro_drawing_symbology#")
PROV = Namespace("https://w3id.org/adiro/adiro_provenance#")
sys.path.insert(0, str(ROOT / "scripts"))
UC01_ORSD = ROOT / "docs/specification/use-cases/UC-01/UC-01-Titleblock-Based Drawing Search.md"


def modules() -> Graph:
    graph = Graph()
    for module in ("adiro_provenance", "adiro_drawing_metadata", "adiro_drawing_symbology"):
        graph.parse(ROOT / "src" / f"{module}.ttl", format="turtle")
    return graph


def promotion_query() -> str:
    """The promotion query recorded in the UC-01 ORSD, which UC-03 reuses (#347, convention 1)."""
    for block in re.findall(r"```sparql\n(.*?)```", UC01_ORSD.read_text(encoding="utf-8"), re.S):
        if "# Promotion" in block:
            return block
    raise AssertionError("the UC-01 ORSD records no promotion query")


@pytest.mark.parametrize("kind, prop, value_class", [
    (SYM.ReferencedLayoutField, SYM.referencesLayout, MD.Layout),
    (SYM.ReferencedDrawingField, SYM.denotesDrawingSheet, MD.DrawingSheet),
])
def test_each_target_kind_maps_to_its_edge_and_takes_an_entity(kind, prop, value_class):
    graph = modules()
    assert (kind, RDF.type, PROV.FieldKind) in graph
    assert graph.value(kind, PROV.mapsToFieldProperty) == prop
    assert graph.value(kind, PROV.expectedRange) == value_class
    assert not list(graph.objects(kind, SKOS.inScheme)), "linked, not looked for: in no scheme"


# A reference as a pipeline writes it: an inline reference "3, 4/S601" that contains its mentions, the index it was linked
# against, and the assertions; every accepted one says who accepted it, so the data passes the shapes of data-validation/.
DATA = """
@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .
@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
@prefix : <https://example.org/adiro/uc03-targets#> .
:S601 a admeta:DrawingSheet ; admeta:hasLayout :S601-3 , :S601-3b , :S601-4 .
:S602 a admeta:DrawingSheet ; admeta:hasLayout :S602-3 .
:S601-3 a admeta:Layout . :S601-3b a admeta:Layout . :S601-4 a admeta:Layout . :S602-3 a admeta:Layout .
:reference a adsym:InlineLayoutDrawingReference ; admeta:contains :drawingNumber , :three , :four .
:drawingNumber a adsym:DrawingIdentifierMention . :three a adsym:LayoutIdentifierMention . :four a adsym:LayoutIdentifierMention .
:standalone a adsym:StandaloneDrawingReference .
:toDrawing a adprov:FieldAssertion ; adprov:assertedAbout :drawingNumber ; adprov:assertedBy :drawingNumber ;
    adprov:assertsFieldKind adsym:ReferencedDrawingField ; adprov:hasValueEntity :S601 ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :linkingRule .
:toThree a adprov:FieldAssertion ; adprov:assertedAbout :reference ; adprov:assertedBy :three ;
    adprov:assertsFieldKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :S601-3b ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :linkingRule .
:toThreeCorrected a adprov:FieldAssertion ; adprov:assertedAbout :reference ; adprov:assertedBy :three ;
    adprov:assertsFieldKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :S601-3 ; adprov:supersedes :toThree ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .
:toFour a adprov:FieldAssertion ; adprov:assertedAbout :reference ; adprov:assertedBy :four ;
    adprov:assertsFieldKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :S601-4 ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :linkingRule .
:candidate a adprov:FieldAssertion ; adprov:assertedAbout :reference ; adprov:assertedBy :four ;
    adprov:assertsFieldKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :S601-3b ; adprov:hasAcceptance adprov:Pending .
:noMatch a adprov:FieldAssertion ; adprov:assertedAbout :standalone ; adprov:assertedBy :standalone ;
    adprov:assertsFieldKind adsym:ReferencedDrawingField ; adprov:hasOutcome adprov:NotFound ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :linkingRule .
"""


def promoted(data: str) -> set:
    graph = modules()
    graph.parse(data=data, format="turtle")
    return {tuple(str(t).rsplit("#", 1)[-1] for t in row) for row in graph.query(promotion_query())}


def test_the_fixture_is_data_the_checks_accept():
    pytest.importorskip("pyshacl")
    import validate_data as vd
    results = vd.validate(Graph().parse(data=DATA, format="turtle"), ROOT)
    assert [r for r in results if r["severity"] == "Violation"] == []  # the index drawings record no author: a warning only


def test_the_promotion_writes_one_layout_target_per_printed_number_and_one_drawing_target():
    # The accepted correction of "3" withdraws the target it supersedes; the pending candidate and the accepted NotFound give nothing.
    assert promoted(DATA) == {
        ("drawingNumber", "denotesDrawingSheet", "S601"),
        ("reference", "referencesLayout", "S601-3"),
        ("reference", "referencesLayout", "S601-4"),
    }


def test_a_superseded_target_gives_nothing_once_the_superseding_assertion_is_accepted():
    pending_correction = DATA.replace(":S601-3 ; adprov:supersedes :toThree ;\n    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer",
                                      ":S601-3 ; adprov:supersedes :toThree ;\n    adprov:hasAcceptance adprov:Pending")
    assert pending_correction != DATA
    assert ("reference", "referencesLayout", "S601-3b") in promoted(pending_correction)
    assert ("reference", "referencesLayout", "S601-3b") not in promoted(DATA)
