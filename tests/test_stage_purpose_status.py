"""The stage, the purpose of issue and the status of a revision: three values, each a concept of a code list (#263).

Each value is a skos:Concept in the scheme of its code list, typed with the class its property ranges over, so it is an
individual and nothing is punned; the three field kinds are promoted to the three properties, and their values are
concepts (adprov:hasValueEntity). ADIRO defines only the code lists UC-01's questions use, among them the stages of
three plans of work, whose HOAI and AIA stages are each close to one RIBA stage (#466).
"""
from pathlib import Path

import pytest

pytest.importorskip("rdflib")

from rdflib import Graph, Literal, Namespace  # noqa: E402
from rdflib.namespace import OWL, RDF, RDFS, SKOS, XSD  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
M = Namespace("https://w3id.org/adiro/adiro_drawing_metadata#")
APROV = Namespace("https://w3id.org/adiro/adiro_provenance#")

VALUES = {  # property: (class of its values, field kind promoted to it)
    M.hasStage: (M.Stage, M.StageField),
    M.hasPurposeOfIssue: (M.PurposeOfIssue, M.PurposeOfIssueField),
    M.hasStatusCode: (M.StatusCode, M.StatusField),
}
SCHEMES = {  # the code lists ADIRO defines, and the class of their concepts
    M.RIBAPlanOfWork2020StageScheme: M.Stage,
    M.HOAI2021WorkStageScheme: M.Stage,  # German work stages, linked to the RIBA stages (#466)
    M.AIAPhaseScheme: M.Stage,  # US phases, linked to the RIBA stages (#466)
    M.PurposeOfIssueScheme: M.PurposeOfIssue,
    M.ReviewStateScheme: M.StatusCode,
    M.UKNationalAnnex2021SuitabilityScheme: M.StatusCode,
}


@pytest.fixture(scope="module")
def metadata():
    return Graph().parse(str(ROOT / "src" / "adiro_drawing_metadata.ttl"), format="turtle")


@pytest.mark.parametrize("prop", list(VALUES), ids=lambda p: str(p).rsplit("#", 1)[-1])
def test_each_value_is_an_object_property_of_the_revision(metadata, prop):
    cls, _ = VALUES[prop]
    assert (prop, RDF.type, OWL.ObjectProperty) in metadata
    assert (prop, RDFS.domain, M.DrawingRevision) in metadata
    assert (prop, RDFS.range, cls) in metadata
    assert (prop, RDFS.subPropertyOf, M.hasProperty) in metadata
    assert (cls, RDF.type, OWL.Class) in metadata
    assert (cls, RDFS.subClassOf, SKOS.Concept) in metadata


@pytest.mark.parametrize("prop", list(VALUES), ids=lambda p: str(p).rsplit("#", 1)[-1])
def test_each_field_kind_is_promoted_to_its_property_with_a_concept_as_value(metadata, prop):
    cls, kind = VALUES[prop]
    assert (kind, SKOS.inScheme, M.TitleblockFieldScheme) in metadata
    assert (kind, RDF.type, APROV.AssertionKind) in metadata
    assert metadata.value(kind, APROV.mapsToProperty) == prop
    assert set(metadata.objects(kind, APROV.expectedRange)) == {cls}


def test_the_scheme_says_the_three_kinds_are_matched_by_value():
    notes = " ".join(str(n) for n in Graph().parse(str(ROOT / "src" / "adiro_drawing_metadata.ttl"), format="turtle")
                     .objects(M.TitleblockFieldScheme, SKOS.note))
    assert "matched by value, not by caption" in notes
    # a value in no code list: kind from the caption, text in the reading, Pending, not promoted (review of #443)
    assert "the kind is the one the caption names" in notes and "stays Pending, so it is not promoted" in notes


def test_adiro_defines_only_the_code_lists_uc01_uses(metadata):
    value_classes = {cls for cls, _ in VALUES.values()}
    schemes = {s for c in metadata.subjects(RDF.type, SKOS.Concept)
               if value_classes & set(metadata.objects(c, RDF.type)) for s in metadata.objects(c, SKOS.inScheme)}
    assert schemes == set(SCHEMES)


@pytest.mark.parametrize("scheme", list(SCHEMES), ids=lambda s: str(s).rsplit("#", 1)[-1])
def test_each_concept_is_an_individual_of_its_class_with_a_name_and_a_definition(metadata, scheme):
    assert (scheme, RDF.type, SKOS.ConceptScheme) in metadata
    assert metadata.value(scheme, SKOS.definition) is not None
    concepts = set(metadata.subjects(SKOS.inScheme, scheme))
    assert concepts
    for concept in concepts:
        types = set(metadata.objects(concept, RDF.type))
        assert {SKOS.Concept, SCHEMES[scheme]} <= types, concept
        assert OWL.Class not in types, f"{concept} is punned as a class"
        assert len(set(metadata.objects(concept, RDFS.label))) == 1, concept
        assert metadata.value(concept, SKOS.prefLabel) is not None, concept
        assert metadata.value(concept, SKOS.definition) is not None, concept


def test_the_riba_stages_are_ranked_by_their_number(metadata):
    stages = set(metadata.subjects(SKOS.inScheme, M.RIBAPlanOfWork2020StageScheme))
    ranks = {str(metadata.value(s, SKOS.notation)): metadata.value(s, M.stageRank) for s in stages}
    assert ranks == {str(n): Literal(n, datatype=XSD.integer) for n in range(8)}
    assert (M.stageRank, RDFS.domain, M.Stage) in metadata
    assert (M.stageRank, RDFS.range, XSD.integer) in metadata


def _name(term):
    return str(term).rsplit("#", 1)[-1]


def test_the_hoai_stages_are_ranked_by_their_number(metadata):
    stages = set(metadata.subjects(SKOS.inScheme, M.HOAI2021WorkStageScheme))
    ranks = {str(metadata.value(s, SKOS.notation)): metadata.value(s, M.stageRank) for s in stages}
    assert ranks == {str(n): Literal(n, datatype=XSD.integer) for n in range(1, 10)}
    for stage in stages:
        n = str(metadata.value(stage, SKOS.notation))
        assert _name(stage) == f"HOAI2021LPH{n}"
        assert metadata.value(stage, SKOS.prefLabel).language == "de", stage
        alts = {(str(a), a.language) for a in metadata.objects(stage, SKOS.altLabel)}
        assert (f"LPH {n}", "de") in alts and (f"Leistungsphase {n}", "de") in alts, stage
        assert any(lang == "en" for _, lang in alts), f"{stage} has no English name"


AIA_RANKS = {"AIASchematicDesignPhase": 1, "AIADesignDevelopmentPhase": 2, "AIAConstructionDocumentsPhase": 3,
             "AIABiddingOrNegotiationPhase": 4, "AIAConstructionAdministrationPhase": 5}


def test_the_aia_phases_are_ranked_in_their_order_with_their_abbreviations(metadata):
    phases = set(metadata.subjects(SKOS.inScheme, M.AIAPhaseScheme))
    assert {_name(p): metadata.value(p, M.stageRank).toPython() for p in phases} == AIA_RANKS
    for phase, abbreviation in (("AIASchematicDesignPhase", "SD"), ("AIADesignDevelopmentPhase", "DD"),
                                ("AIAConstructionDocumentsPhase", "CD")):
        assert Literal(abbreviation, lang="en") in set(metadata.objects(M[phase], SKOS.altLabel))


@pytest.mark.parametrize("scheme", list(SCHEMES), ids=lambda s: str(s).rsplit("#", 1)[-1])
def test_a_name_names_one_concept_of_its_scheme(metadata, scheme):
    seen = {}
    for concept in metadata.subjects(SKOS.inScheme, scheme):
        for name in [*metadata.objects(concept, SKOS.prefLabel), *metadata.objects(concept, SKOS.altLabel),
                     *metadata.objects(concept, RDFS.label)]:
            key = (str(name).casefold(), getattr(name, "language", None))
            assert seen.setdefault(key, concept) == concept, f"{name!r} names {seen[key]} and {concept}"


@pytest.mark.parametrize("scheme", list(SCHEMES), ids=lambda s: str(s).rsplit("#", 1)[-1])
def test_a_notation_names_one_concept_of_its_scheme(metadata, scheme):
    notations = [str(n) for c in metadata.subjects(SKOS.inScheme, scheme) for n in metadata.objects(c, SKOS.notation)]
    assert len(notations) == len(set(notations)), scheme


def test_the_hoai_and_riba_stages_share_their_numbers_so_a_bare_number_names_no_list(metadata):
    """Deliberate (review of #467): a notation is unique only within its list; a consumer chooses the list from the
    context, as the HOAI scheme's comment says."""
    def numbers(scheme):
        return {str(metadata.value(s, SKOS.notation)) for s in metadata.subjects(SKOS.inScheme, scheme)}

    assert numbers(M.HOAI2021WorkStageScheme) & numbers(M.RIBAPlanOfWork2020StageScheme) == {str(n) for n in range(1, 8)}
    comment = str(metadata.value(M.HOAI2021WorkStageScheme, RDFS.comment))
    assert "A notation is unique only within its list" in comment and "chooses the list from the context" in comment


# Each HOAI and AIA stage is close to one RIBA 2020 stage: ADIRO's judgement, listed in each scheme's comment (#466).
RIBA_PAIRS = {
    **{f"HOAI2021LPH{n}": f"RIBA2020Stage{s}" for n, s in {1: 1, 2: 2, 3: 3, 4: 3, 5: 4, 6: 4, 7: 4, 8: 5, 9: 6}.items()},
    "AIASchematicDesignPhase": "RIBA2020Stage2", "AIADesignDevelopmentPhase": "RIBA2020Stage3",
    "AIAConstructionDocumentsPhase": "RIBA2020Stage4", "AIABiddingOrNegotiationPhase": "RIBA2020Stage4",
    "AIAConstructionAdministrationPhase": "RIBA2020Stage5",
}


@pytest.mark.parametrize("scheme", [M.HOAI2021WorkStageScheme, M.AIAPhaseScheme], ids=_name)
def test_each_stage_is_close_to_exactly_one_riba_stage(metadata, scheme):
    stages = set(metadata.subjects(SKOS.inScheme, scheme))
    assert {_name(s) for s in stages} <= set(RIBA_PAIRS)
    for stage in stages:
        matches = set(metadata.objects(stage, SKOS.closeMatch)) | set(metadata.subjects(SKOS.closeMatch, stage))
        assert {_name(m) for m in matches} == {RIBA_PAIRS[_name(stage)]}, stage
        assert (next(iter(matches)), SKOS.inScheme, M.RIBAPlanOfWork2020StageScheme) in metadata
        assert not set(metadata.objects(stage, SKOS.exactMatch)), f"{stage}: an exact match is transitive"
    comment = str(metadata.value(scheme, RDFS.comment))
    assert "ADIRO's judgement" in comment and "close matches, not exact ones" in comment


def test_the_riba_stages_are_linked_to_no_other_riba_stage(metadata):
    riba = set(metadata.subjects(SKOS.inScheme, M.RIBAPlanOfWork2020StageScheme))
    for stage in riba:
        assert not (set(metadata.objects(stage, SKOS.closeMatch)) & riba), stage


def test_the_suitability_codes_are_those_of_the_2021_edition(metadata):
    codes = {str(metadata.value(c, SKOS.notation)) for c in metadata.subjects(SKOS.inScheme, M.UKNationalAnnex2021SuitabilityScheme)}
    assert codes == {"S0", "S1", "S2", "S3", "S4", "S5", "A", "B"}  # S6, S7 and CR were removed in 2021
