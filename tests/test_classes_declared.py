"""Every class an axiom of the suite uses is declared a class in the suite (#493).

OOPS! reports a class that is used but never declared as P34, "Untyped class": `skos:ConceptScheme` typed the schemes of
adiro_drawing_metadata and was declared nowhere. An external class gets a local typing stub (`rdf:type owl:Class`, a
comment and `rdfs:isDefinedBy` its source), as `skos:Concept` and `prov:Entity` have in adiro_provenance."""
from pathlib import Path

from rdflib import OWL, RDF, RDFS, Graph, URIRef

ROOT = Path(__file__).resolve().parent.parent
SUITE = Graph()
for path in sorted((ROOT / "src").glob("*.ttl")):
    SUITE.parse(path, format="turtle")

BUILT_IN = (str(RDF), str(RDFS), str(OWL), "http://www.w3.org/2001/XMLSchema#")


def used_classes(graph):
    """{class: the axiom that uses it}: superclasses, equivalent and disjoint classes, the domain of every property, the
    range of an object property, and the type of every individual."""
    used = {}
    for p in (RDFS.subClassOf, OWL.equivalentClass, OWL.disjointWith, RDFS.domain):
        for s, o in graph.subject_objects(p):
            used.setdefault(o, f"{s} {p} {o}")
    for s, o in graph.subject_objects(RDFS.range):
        if (s, RDF.type, OWL.DatatypeProperty) not in graph and (s, RDF.type, OWL.AnnotationProperty) not in graph:
            used.setdefault(o, f"{s} rdfs:range {o}")
    for s, o in graph.subject_objects(RDF.type):
        used.setdefault(o, f"{s} rdf:type {o}")
    return {c: why for c, why in used.items() if isinstance(c, URIRef) and not str(c).startswith(BUILT_IN)}


def test_every_class_an_axiom_uses_is_declared_in_the_suite():
    undeclared = sorted(f"{c}  (used in: {why})" for c, why in used_classes(SUITE).items()
                        if (c, RDF.type, OWL.Class) not in SUITE and (c, RDF.type, RDFS.Class) not in SUITE)
    assert undeclared == [], "declare each with a local typing stub (rdf:type owl:Class, rdfs:isDefinedBy its source):\n" + "\n".join(undeclared)


def test_the_check_finds_a_class_used_but_not_declared():
    graph = Graph().parse(format="turtle", data="""
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
<https://w3id.org/adiro/x#Scheme> a skos:ConceptScheme .
""")
    assert URIRef("http://www.w3.org/2004/02/skos/core#ConceptScheme") in used_classes(graph)
