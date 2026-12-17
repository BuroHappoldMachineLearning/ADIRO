"""Check UC-03 reference roles and the published accepted-target query."""

from pathlib import Path
import re

import pytest
from rdflib import DCTERMS, Graph, Literal, Namespace, RDF, RDFS, OWL


ROOT = Path(__file__).resolve().parents[1]
MD = Namespace("https://w3id.org/adiro/adiro_drawing_metadata#")
CS = Namespace("https://w3id.org/adiro/adiro_drawing_symbology#")
EX = Namespace("https://example.org/adiro/uc03-check#")


def load_semantic_modules() -> Graph:
    graph = Graph()
    graph.parse(ROOT / "src/adiro_drawing_metadata.ttl", format="turtle")
    graph.parse(ROOT / "src/adiro_drawing_symbology.ttl", format="turtle")
    return graph


def test_reference_forms_keep_symbol_and_inline_domains_distinct() -> None:
    graph = load_semantic_modules()

    assert CS.ReferenceExpression in graph.transitive_objects(
        CS.ReferenceSymbol, RDFS.subClassOf
    )
    assert CS.DrawingIdentifierMention in graph.transitive_objects(
        CS.StandaloneDrawingReference, RDFS.subClassOf
    )
    assert CS.ReferenceExpression in graph.transitive_objects(
        CS.StandaloneDrawingReference, RDFS.subClassOf
    )
    assert CS.ReferenceSymbol not in graph.transitive_objects(
        CS.InlineLayoutDrawingReference, RDFS.subClassOf
    )
    # one target property for every reference (#343): its domain must not make an inline reference a symbol
    assert set(graph.objects(CS.referencesLayout, RDFS.domain)) == {CS.ReferenceExpression}


def test_inline_references_layout_is_deprecated_into_references_layout_without_equivalence() -> None:
    """Data written with the old property is read as referencesLayout; an equivalence would give every marker its domain (#343)."""
    graph = load_semantic_modules()

    assert (CS.inlineReferencesLayout, OWL.deprecated, Literal(True)) in graph
    assert (CS.inlineReferencesLayout, DCTERMS.isReplacedBy, CS.referencesLayout) in graph
    assert (CS.inlineReferencesLayout, RDFS.subPropertyOf, CS.referencesLayout) in graph
    assert (CS.inlineReferencesLayout, RDFS.label, Literal("inlineReferencesLayout")) in graph
    assert (CS.inlineReferencesLayout, OWL.equivalentProperty, None) not in graph
    assert (None, OWL.equivalentProperty, CS.referencesLayout) not in graph


def test_the_reference_terms_released_in_drawing_metadata_are_deprecated_into_those_of_drawing_symbology() -> None:
    """The family moved to adiro_drawing_symbology (#277); the released IRIs stay, and the two sheet names became drawing names (#271)."""
    graph = load_semantic_modules()

    classes = {"ReferenceExpression": "ReferenceExpression", "DrawingIdentifierMention": "DrawingIdentifierMention",
               "LayoutIdentifierMention": "LayoutIdentifierMention", "InlineLayoutSheetReference": "InlineLayoutDrawingReference",
               "StandaloneSheetReference": "StandaloneDrawingReference"}
    properties = {"denotesDrawingSheet": "denotesDrawingSheet", "inlineReferencesLayout": "inlineReferencesLayout"}
    # inlineReferencesLayout of drawing symbology is itself deprecated, so the old IRI names its replacement (#343)
    replacements = {**classes, **properties, "inlineReferencesLayout": "referencesLayout"}
    for old, new in replacements.items():
        assert (MD[old], OWL.deprecated, Literal(True)) in graph
        assert (MD[old], DCTERMS.isReplacedBy, CS[new]) in graph
        assert (MD[old], MD.isComputerVisionLabel, None) not in graph
        assert (MD[old], MD.exampleImage, None) not in graph
    for old, new in classes.items():
        assert (MD[old], RDFS.subClassOf, CS[new]) in graph  # a sub-class, not an equivalent (#493)
        assert (CS[new], RDF.type, OWL.Class) in graph
    for old, new in properties.items():
        assert (MD[old], RDFS.subPropertyOf, CS[new]) in graph
        assert (CS[new], RDF.type, OWL.ObjectProperty) in graph
    # the two names that never were released are defined once, in the new module
    assert (MD.InlineLayoutDrawingReference, None, None) not in graph
    assert (MD.StandaloneDrawingReference, None, None) not in graph


def test_every_reference_class_is_defined_in_the_module_that_holds_the_reference_symbol() -> None:
    graph = load_semantic_modules()
    family = {CS.ReferenceExpression, CS.DrawingIdentifierMention, CS.LayoutIdentifierMention,
              CS.InlineLayoutDrawingReference, CS.StandaloneDrawingReference, CS.ReferenceSymbol}
    for term in family:
        assert (term, RDF.type, OWL.Class) in graph
        assert (term, MD.isComputerVisionLabel, Literal(True)) in graph
    assert (CS.ReferenceExpression, RDFS.subClassOf, MD.DrawingElement) in graph
    # a mention is a component, not a complete reference
    assert CS.ReferenceExpression not in set(graph.transitive_objects(CS.DrawingIdentifierMention, RDFS.subClassOf))
    assert CS.ReferenceExpression not in set(graph.transitive_objects(CS.LayoutIdentifierMention, RDFS.subClassOf))


def test_published_inline_query_returns_only_accepted_targets() -> None:
    graph = load_semantic_modules()
    graph.add((EX.sheet, MD.drawingIdentifier, Literal("S601")))
    graph.add((EX.sheet, MD.hasLayout, EX.layout1))
    graph.add((EX.sheet, MD.hasLayout, EX.layout3))
    graph.add((EX.inline, RDF.type, CS.InlineLayoutDrawingReference))
    graph.add((EX.inline, MD.contains, EX.sheet_mention))
    graph.add((EX.sheet_mention, RDF.type, CS.DrawingIdentifierMention))
    graph.add((EX.sheet_mention, CS.denotesDrawingSheet, EX.sheet))
    graph.add((EX.inline, MD.contains, EX.layout_number_1))
    graph.add((EX.inline, MD.contains, EX.layout_number_3))
    graph.add((EX.inline, CS.referencesLayout, EX.layout1))

    page = (
        ROOT
        / "docs/specification/use-cases/UC-03/UC-03-Reference Symbol Cross-Drawing Linking.md"
    ).read_text(encoding="utf-8")
    match = re.search(r"\*\*CQ 4\.2[^\n]*\n+```sparql\n(.*?)\n```", page, re.DOTALL)
    assert match, "CQ 4.2 query not found under its heading"

    rows = list(graph.query(match.group(1)))
    assert rows == [(EX.layout1,)]
    assert (EX.inline, CS.referencesLayout, EX.layout3) not in graph


def test_unrelated_symbols_keep_drawing_element_superclass() -> None:
    graph = load_semantic_modules()
    assert (CS.Dimension, RDFS.subClassOf, MD.DrawingElement) in graph
    assert (CS.Dimension, RDFS.subClassOf, CS.ReferenceExpression) not in graph


def test_sheet_mention_has_no_geometry_restriction() -> None:
    graph = load_semantic_modules()
    for value in graph.objects(CS.DrawingIdentifierMention, RDFS.subClassOf):
        assert not list(graph.objects(value, OWL.onProperty))
    graph.add((EX.unlocalised, RDF.type, CS.DrawingIdentifierMention))
    graph.add((EX.unlocalised, CS.denotesDrawingSheet, EX.sheet))
    assert list(graph.query('SELECT ?s WHERE { ?s <https://w3id.org/adiro/adiro_drawing_symbology#denotesDrawingSheet> <https://example.org/adiro/uc03-check#sheet> }'))


if __name__ == '__main__':
    pytest.main([__file__])


def test_the_source_layout_of_a_reference_expression_is_contains_from_the_layout() -> None:
    """appearsOnLayout (#170) said what `contains` from the layout already says, and was removed."""
    graph = load_semantic_modules()
    assert (MD.appearsOnLayout, RDF.type, OWL.ObjectProperty) not in graph

    # a standalone drawing reference and a graphical marker are both found from their layout with `contains`, and back with ^contains
    graph.parse(
        data=f"""@prefix md: <{MD}> . @prefix cs: <{CS}> . @prefix ex: <{EX}> .
ex:layout md:contains ex:standalone , ex:marker . ex:standalone a cs:StandaloneDrawingReference . ex:marker a cs:ReferenceSymbol .""",
        format="turtle",
    )
    found = {
        str(r[0]).rsplit("#", 1)[-1]
        for r in graph.query(
            f"""PREFIX md: <{MD}> PREFIX cs: <{CS}>
SELECT ?e WHERE {{ ?e a/<{RDFS.subClassOf}>* cs:ReferenceExpression . ?e ^md:contains ?layout }}"""
        )
    }
    assert found == {"standalone", "marker"}


PROV = Namespace("https://w3id.org/adiro/adiro_provenance#")
SKOS_IN_SCHEME = Namespace("http://www.w3.org/2004/02/skos/core#").inScheme
UC01_ORSD = ROOT / "docs/specification/use-cases/UC-01/UC-01-Titleblock-Based Drawing Search.md"


def promotion_query() -> str:
    """The promotion query recorded in the UC-01 ORSD, which UC-03 reuses (#347, convention 1)."""
    for block in re.findall(r"```sparql\n(.*?)```", UC01_ORSD.read_text(encoding="utf-8"), re.S):
        if "# Promotion" in block:
            return block
    raise AssertionError("the UC-01 ORSD records no promotion query")


def test_the_reference_identifiers_field_is_a_field_kind_in_no_scheme_and_with_no_property() -> None:
    """#356: the kind of an assertion about a whole reference is never looked for and never promoted."""
    graph = load_semantic_modules()
    assert (CS.ReferenceIdentifiersField, RDF.type, PROV.AssertionKind) in graph
    assert not list(graph.objects(CS.ReferenceIdentifiersField, PROV.mapsToProperty))
    assert not list(graph.objects(CS.ReferenceIdentifiersField, SKOS_IN_SCHEME))


def test_the_promotion_adds_no_reference_target_for_an_assertion_of_the_reference_identifiers_kind() -> None:
    """#356: an accepted assertion of this kind about a ReferenceSymbol gives no referencesLayout edge, where the same
    assertion of a kind mapped to referencesLayout does, so the test fails if the kind is removed or gains a mapping."""
    graph = load_semantic_modules()
    graph.parse(data="""
@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .
@prefix : <https://example.org/adiro/uc03-check#> .
:mappedKind a adprov:AssertionKind ; adprov:mapsToProperty adsym:referencesLayout .
:layout a admeta:Layout .
:unsettled a adsym:ReferenceSymbol .
:settled a adsym:ReferenceSymbol .
:identifiers a adprov:Assertion ; adprov:assertedAbout :unsettled ; adprov:hasSource :unsettled ;
    adprov:hasAssertionKind adsym:ReferenceIdentifiersField ; adprov:hasValueEntity :layout ; adprov:hasAcceptance adprov:Accepted .
:target a adprov:Assertion ; adprov:assertedAbout :settled ; adprov:hasSource :settled ;
    adprov:hasAssertionKind :mappedKind ; adprov:hasValueEntity :layout ; adprov:hasAcceptance adprov:Accepted .
""", format="turtle")
    assert (CS.ReferenceIdentifiersField, RDF.type, PROV.AssertionKind) in graph
    promoted = set(graph.query(promotion_query()))
    assert (EX.settled, CS.referencesLayout, EX.layout) in promoted
    assert not {triple for triple in promoted if triple[0] == EX.unsettled}
