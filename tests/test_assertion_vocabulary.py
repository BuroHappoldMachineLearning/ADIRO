"""The outcome and the acceptance of a field assertion (#187, decided in #85 and #179)."""
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph, Namespace  # noqa: E402
from rdflib.collection import Collection  # noqa: E402
from rdflib.namespace import OWL, RDF, RDFS, SKOS, XSD  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
APROV = Namespace("https://w3id.org/adiro/adiro_provenance#")
PROV = Namespace("http://www.w3.org/ns/prov#")
G = Graph().parse(str(ROOT / "src" / "adiro_provenance.ttl"), format="turtle")


def described(term):
    """The definition and the commentary of a term: a test of the meaning does not depend on which of the two holds a sentence."""
    return " ".join(str(o) for p in (SKOS.definition, RDFS.comment) for o in G.objects(term, p))


def members(cls):
    return set(Collection(G, G.value(cls, OWL.oneOf)))


def test_the_outcome_is_a_closed_list_that_follows_the_ground_truth_statuses():
    # present is a value; empty, illegible and absent are the ground-truth observation statuses; not found is a model's;
    # failed is a step that did not complete (#238); inconclusive is a step that could not settle on a value (#352); not attempted is a step that did not look,
    # because a value it depends on is missing or not accepted (#353)
    assert members(APROV.AssertionOutcome) == {
        APROV.Empty, APROV.Illegible, APROV.NotPrinted, APROV.NotFound, APROV.Failed, APROV.Inconclusive, APROV.NotAttempted}
    assert (APROV.Present, None, None) not in G, "a value is its own outcome: there is no 'present' individual"


def test_entity_linking_is_a_step_kind_found_under_entity_resolution_too():
    # #351, named in #347: entity linking, not entity resolution, which usually means deduplication
    assert members(APROV.StepKind) == {APROV.RegionDetection, APROV.TextRecognition, APROV.FieldExtraction, APROV.EntityLinking}
    assert {str(label) for label in G.objects(APROV.EntityLinking, SKOS.altLabel)} == {"Entity resolution", "Resolution"}
    assert "deduplication" in described(APROV.EntityLinking) and "prov:used" in described(APROV.EntityLinking)


def test_the_acceptance_is_a_closed_list_of_three():
    assert members(APROV.AcceptanceStatus) == {APROV.Pending, APROV.Accepted, APROV.Rejected}


def test_every_individual_is_typed_labelled_and_described():
    for cls in (APROV.AssertionOutcome, APROV.AcceptanceStatus, APROV.StepKind):
        for individual in members(cls):
            assert (individual, RDF.type, OWL.NamedIndividual) in G and (individual, RDF.type, cls) in G
            assert G.value(individual, RDFS.label) and described(individual), individual


def test_the_properties_belong_to_a_field_assertion_and_are_per_assertion():
    expected = {
        "hasOutcome": APROV.AssertionOutcome, "hasAcceptance": APROV.AcceptanceStatus, "acceptedBy": PROV.Agent,
        "acceptedAt": XSD.dateTime, "acceptedUnder": XSD.anyURI, "supersedes": APROV.FieldAssertion,
    }
    for name, rng in expected.items():
        assert G.value(APROV[name], RDFS.domain) == APROV.FieldAssertion, name
        assert G.value(APROV[name], RDFS.range) == rng, name


def test_the_promotion_comment_says_it_is_for_an_accepted_assertion_with_a_value():
    comment = described(APROV.mapsToFieldProperty)
    assert "accepted" in comment and "has a value" in comment
    assert "supersedes" in described(APROV.FieldAssertion)


def test_supersedes_is_related_to_prov_by_annotation_only():
    assert (APROV.supersedes, RDFS.subPropertyOf, None) not in G
