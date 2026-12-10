"""The UC-03 profile for same-page references and bare drawing numbers (#223): its synthetic examples and its one check."""
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
pytest.importorskip("pyshacl")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from rdflib import Graph, Namespace, URIRef  # noqa: E402
from rdflib.namespace import OWL, RDF  # noqa: E402

import validate_data as vd  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "docs" / "specification" / "use-cases" / "UC-03" / "uc03-profile-examples.ttl"
EX = Namespace("https://example.org/adiro/uc03-profile-examples#")
ADSYM = Namespace("https://w3id.org/adiro/adiro_drawing_symbology#")
WARNING = "A bare drawing number on the page of the drawing it names has a target; the UC-03 profile leaves it unresolved."
PREFIXES = """@prefix ex: <https://example.org/adiro/uc03-profile-examples#> .
@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .
"""


def examples():
    return Graph().parse(EXAMPLES, format="turtle")


def targets(graph):
    """Every accepted target edge of the query layer, as (source, target) local names."""
    query = """SELECT ?s ?t WHERE {
      ?s <https://w3id.org/adiro/adiro_drawing_symbology#denotesDrawingSheet>
        |<https://w3id.org/adiro/adiro_drawing_symbology#referencesLayout> ?t }"""
    return {(str(s).rsplit("#", 1)[-1], str(t).rsplit("#", 1)[-1]) for s, t in graph.query(query)}


def file_of(graph, node):
    """The file a drawing, a layout or anything printed on one is in, read from the graph's identities."""
    query = """SELECT DISTINCT ?file WHERE {
      ?sheet (<https://w3id.org/adiro/adiro_drawing_metadata#contains>
             |<https://w3id.org/adiro/adiro_drawing_metadata#hasLayout>
             |<https://w3id.org/adiro/adiro_drawing_symbology#hasReferenceSymbol>)* ?node ;
        <https://w3id.org/adiro/adiro_drawing_metadata#isOnPage>/<https://w3id.org/adiro/adiro_provenance#belongsToFile> ?file .
    }"""
    return {str(row[0]) for row in graph.query(query, initBindings={"node": node})}


# --- the examples ---------------------------------------------------------------------------------------------------------

def test_the_examples_pass_every_data_check_with_no_warning():
    assert vd.validate(examples(), ROOT) == []


def test_the_examples_give_exactly_the_target_edges_the_profile_accepts():
    assert targets(examples()) == {
        ("graphical", "A-S601-3"), ("graphical-S601", "A-S601"),  # graphical, to another page
        ("same-drawing", "A-S601-1"),                              # a marker with no drawing number, on the same drawing
        ("inline", "A-S601-1"), ("inline-S601", "A-S601"),         # partly resolved: no layout 5
    }  # unresolved, ambiguous and the two bare mentions have none


def test_a_bare_mention_on_its_own_page_has_no_target_edge():
    graph = examples()
    for bare in (EX["bare-A"], EX["bare-B"]):
        assert (bare, None, None) in graph
        assert graph.value(bare, ADSYM.denotesDrawingSheet) is None


def test_every_target_is_in_the_file_its_reference_is_printed_in():
    """Regression for identical numbers in different files: S601 of set A and of set B are different drawings."""
    graph = examples()
    for s, t in graph.query("""SELECT ?s ?t WHERE {
          ?s <https://w3id.org/adiro/adiro_drawing_symbology#denotesDrawingSheet>
            |<https://w3id.org/adiro/adiro_drawing_symbology#referencesLayout> ?t }"""):
        assert file_of(graph, s), s  # an empty set on both sides would pass vacuously if the containment path broke
        assert file_of(graph, s) == file_of(graph, t), (s, t)


def test_drawings_that_print_the_same_number_stay_distinct():
    graph = examples()
    same = [s for s, _, o in graph.triples((None, URIRef("https://w3id.org/adiro/adiro_drawing_metadata#drawingIdentifier"), None))
            if str(o) == "S601"]
    assert {str(s).rsplit("#", 1)[-1] for s in same} == {"A-S601", "B-S601"}
    assert not any(graph.triples((None, OWL.sameAs, None)))


def test_the_examples_use_only_terms_the_ontology_defines():
    """No navigation-link or other term is invented: ADIRO has none (the delivery of a link is #93). No deprecated term
    either: the examples teach the profile, so they use the term that replaced it (`referencesLayout`, not
    `inlineReferencesLayout`, #343)."""
    ontology = vd.load_ontology(ROOT)
    adiro = "https://w3id.org/adiro/"
    used = {p for _, p, _ in examples() if str(p).startswith(adiro)}
    used |= {o for _, _, o in examples().triples((None, RDF.type, None)) if str(o).startswith(adiro)}
    assert used and all((term, RDF.type, None) in ontology for term in used), sorted(used)
    deprecated = sorted(t for t in used if any(str(v).lower() == "true" for v in ontology.objects(t, OWL.deprecated)))
    assert deprecated == [], deprecated


# --- the check: a bare drawing number on its own page is reported when it has a target ------------------------------------

def check(body):
    return [r["message"] for r in vd.validate(Graph().parse(data=PREFIXES + body, format="turtle"), ROOT)
            if r["message"] == WARNING]


PAGE = """ex:file a adprov:DrawingFile ; adprov:sourceLocation "https://example.org/f.pdf" .
ex:p1 a adprov:FilePage ; adprov:belongsToFile ex:file .
ex:p2 a adprov:FilePage ; adprov:belongsToFile ex:file .
ex:d1 a admeta:DrawingSheet ; admeta:isOnPage ex:p1 ; admeta:hasLayout ex:l1 .
ex:d2 a admeta:DrawingSheet ; admeta:isOnPage ex:p2 .
ex:l1 a admeta:Layout .
"""


def test_a_bare_mention_that_names_its_own_drawing_and_has_a_target_is_reported():
    body = PAGE + "ex:l1 admeta:contains ex:m . ex:m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet ex:d1 .\n"
    assert check(body) == [WARNING]


def test_a_bare_mention_that_names_another_drawing_on_the_same_page_is_reported():
    body = PAGE + """ex:d3 a admeta:DrawingSheet ; admeta:isOnPage ex:p1 .
ex:l1 admeta:contains ex:m . ex:m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet ex:d3 .
"""
    assert check(body) == [WARNING]


def test_a_bare_mention_that_names_a_drawing_on_another_page_is_not_reported():
    body = PAGE + "ex:l1 admeta:contains ex:m . ex:m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet ex:d2 .\n"
    assert check(body) == []


def test_same_page_is_read_from_identities_not_from_the_printed_number():
    """Two drawings in two files print the same number: a mention on one that names the other is not on its own page."""
    body = PAGE + """ex:d1 admeta:drawingIdentifier "S601" .
ex:other a adprov:DrawingFile ; adprov:sourceLocation "https://example.org/g.pdf" .
ex:q1 a adprov:FilePage ; adprov:belongsToFile ex:other .
ex:e1 a admeta:DrawingSheet ; admeta:drawingIdentifier "S601" ; admeta:isOnPage ex:q1 .
ex:l1 admeta:contains ex:m . ex:m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet ex:e1 .
"""
    assert check(body) == []


def test_a_drawing_number_inside_a_reference_on_its_own_drawing_is_not_reported():
    body = PAGE + """ex:l1 adsym:hasReferenceSymbol ex:sym .
ex:sym a adsym:ReferenceSymbol ; admeta:contains ex:m .
ex:m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet ex:d1 .
"""
    assert check(body) == []


def test_a_drawing_number_nested_in_a_reference_through_an_intermediate_node_is_not_reported():
    """Inside a reference means inside it at any depth (`contains+`), not only as its direct child."""
    body = PAGE + """ex:l1 adsym:hasReferenceSymbol ex:sym .
ex:sym a adsym:ReferenceSymbol ; admeta:contains ex:t .
ex:t admeta:contains ex:m .
ex:m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet ex:d1 .
"""
    assert check(body) == []


def test_an_untyped_drawing_with_a_layout_is_a_drawing():
    """Validation runs with no inference, so a drawing known only by its `hasLayout` (as uc03-composition reads it) counts."""
    body = """ex:file a adprov:DrawingFile ; adprov:sourceLocation "https://example.org/f.pdf" .
ex:p1 a adprov:FilePage ; adprov:belongsToFile ex:file .
ex:d1 admeta:isOnPage ex:p1 ; admeta:hasLayout ex:l1 .
ex:l1 a admeta:Layout ; admeta:contains ex:m .
ex:m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet ex:d1 .
"""
    assert check(body) == [WARNING]


@pytest.mark.parametrize("cls", ["adsym:StandaloneDrawingReference","admeta:StandaloneSheetReference"])
def test_a_standalone_reference_to_its_own_drawing_is_not_reported(cls):
    body = PAGE + f"ex:l1 admeta:contains ex:m . ex:m a {cls} ; adsym:denotesDrawingSheet ex:d1 .\n"
    assert check(body) == []


def test_the_deprecated_property_is_read_too():
    body = PAGE + "ex:l1 admeta:contains ex:m . ex:m a admeta:DrawingIdentifierMention ; admeta:denotesDrawingSheet ex:d1 .\n"
    assert check(body) == [WARNING]
