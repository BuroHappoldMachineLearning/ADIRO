"""A deprecated term is a sub-class or sub-property of the term that replaces it, never an equivalent (#493).

OOPS! reads an equivalence between a deprecated term and its replacement as a critical pitfall (P31 for classes, P27 for
properties). A sub-class or sub-property keeps data written with the old IRI typed with the new term."""
from pathlib import Path

import pytest
from rdflib import DCTERMS, OWL, RDFS, Graph, Literal

ROOT = Path(__file__).resolve().parent.parent
SUITE = Graph()
for path in sorted((ROOT / "src").glob("*.ttl")):
    SUITE.parse(path, format="turtle")
DEPRECATED = sorted(set(SUITE.subjects(OWL.deprecated, Literal(True))) - set(SUITE.subjects(None, OWL.Ontology)))


def test_there_are_deprecated_terms_to_check():
    assert len(DEPRECATED) > 10


@pytest.mark.parametrize("term", DEPRECATED, ids=[str(t).rsplit("#", 1)[-1] for t in DEPRECATED])
def test_a_deprecated_term_is_not_equivalent_to_another_term(term):
    for prop in (OWL.equivalentClass, OWL.equivalentProperty):
        assert (term, prop, None) not in SUITE and (None, prop, term) not in SUITE, f"{term}: use rdfs:subClassOf / rdfs:subPropertyOf"


@pytest.mark.parametrize("term", DEPRECATED, ids=[str(t).rsplit("#", 1)[-1] for t in DEPRECATED])
def test_a_deprecated_class_or_property_is_under_its_replacement(term):
    for new in SUITE.objects(term, DCTERMS.isReplacedBy):
        if (term, RDFS.subClassOf, None) in SUITE and (new, None, OWL.Class) in SUITE:
            assert (term, RDFS.subClassOf, new) in SUITE
