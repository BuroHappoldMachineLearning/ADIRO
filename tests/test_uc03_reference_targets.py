"""The field kinds whose accepted assertions write the target edges of a UC-03 reference (#355, decided in #347)."""
import re
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph, Namespace  # noqa: E402
from rdflib.namespace import RDF, SKOS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MD = Namespace("https://w3id.org/adiro/adiro_drawing_metadata#")
SYM = Namespace("https://w3id.org/adiro/adiro_drawing_symbology#")
PROV = Namespace("https://w3id.org/adiro/adiro_provenance#")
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


def test_the_promotion_writes_the_target_edges_from_accepted_assertions_only():
    graph = modules()
    graph.parse(data="""
@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
@prefix : <https://example.org/adiro/uc03-targets#> .
:symbol a adsym:ReferenceSymbol . :sheetNumber a adsym:DrawingIdentifierMention . :three a adsym:LayoutIdentifierMention .
:drawing a adsym:DrawingIdentifierMention .
:toDrawing a adprov:FieldAssertion ; adprov:assertedAbout :sheetNumber ; adprov:assertedBy :sheetNumber ;
    adprov:assertsFieldKind adsym:ReferencedDrawingField ; adprov:hasValueEntity :S601 ; adprov:hasAcceptance adprov:Accepted .
:toLayout a adprov:FieldAssertion ; adprov:assertedAbout :symbol ; adprov:assertedBy :three ;
    adprov:assertsFieldKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :S601-3 ; adprov:hasAcceptance adprov:Accepted .
:candidate a adprov:FieldAssertion ; adprov:assertedAbout :symbol ; adprov:assertedBy :three ;
    adprov:assertsFieldKind adsym:ReferencedLayoutField ; adprov:hasValueEntity :S601-3b ; adprov:hasAcceptance adprov:Pending .
:noMatch a adprov:FieldAssertion ; adprov:assertedAbout :drawing ; adprov:assertedBy :drawing ;
    adprov:assertsFieldKind adsym:ReferencedDrawingField ; adprov:hasOutcome adprov:NotFound ; adprov:hasAcceptance adprov:Accepted .
""", format="turtle")
    promoted = {tuple(str(t).rsplit("#", 1)[-1] for t in row) for row in graph.query(promotion_query())}
    assert promoted == {("sheetNumber", "denotesDrawingSheet", "S601"), ("symbol", "referencesLayout", "S601-3")}
