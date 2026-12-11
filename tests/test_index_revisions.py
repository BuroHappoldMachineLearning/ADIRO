"""A version of an index names the version it revises (#371), so the results linked against an earlier version can be found."""
import re
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph, Namespace, URIRef  # noqa: E402
from rdflib.namespace import OWL, RDF, RDFS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PROV = Namespace("http://www.w3.org/ns/prov#")
PROVENANCE = Graph().parse(ROOT / "src" / "adiro_provenance.ttl", format="turtle")

# The query of UC-03 CQ 6.2, as the UC-03 ORSD records it (#360).
UC03_ORSD = ROOT / "docs" / "specification" / "use-cases" / "UC-03" / "UC-03-Reference Symbol Cross-Drawing Linking.md"
LINKED_AGAINST_A_REVISED_INDEX = next(
    block for block in re.findall(r"```sparql\n(.*?)```", UC03_ORSD.read_text(encoding="utf-8"), re.S) if "# CQ 6.2:" in block)

# Two drawing sets, each with its own index. Set A's index was revised twice (v1 -> v2 -> v3); set B's never was.
DATA = """@prefix : <https://ex.org/d#> .
@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
:indexA-v2 prov:wasRevisionOf :indexA-v1 .
:indexA-v3 prov:wasRevisionOf :indexA-v2 .
:linkA1 adprov:hasStepKind adprov:EntityLinking ; prov:used :indexA-v1 .
:linkA2 adprov:hasStepKind adprov:EntityLinking ; prov:used :indexA-v2 .
:linkA3 adprov:hasStepKind adprov:EntityLinking ; prov:used :indexA-v3 .
:linkB1 adprov:hasStepKind adprov:EntityLinking ; prov:used :indexB-v1 .
:a1 adprov:hasInferenceMeta :linkA1 .
:a2 adprov:hasInferenceMeta :linkA2 .
:a3 adprov:hasInferenceMeta :linkA3 .
:b1 adprov:hasInferenceMeta :linkB1 .
"""


def test_was_revision_of_is_a_stub_with_no_axioms():
    assert (PROV.wasRevisionOf, RDF.type, OWL.ObjectProperty) in PROVENANCE
    assert PROVENANCE.value(PROV.wasRevisionOf, RDFS.isDefinedBy) == URIRef("http://www.w3.org/ns/prov#")
    assert not [p for p, _ in PROVENANCE.predicate_objects(PROV.wasRevisionOf)
                if p in (RDFS.domain, RDFS.range, RDFS.subPropertyOf)]


def test_only_the_results_linked_against_a_revised_version_are_found_whatever_the_drawing_set():
    rows = Graph().parse(data=DATA, format="turtle").query(LINKED_AGAINST_A_REVISED_INDEX)
    found = [(str(r.assertion).rsplit("#", 1)[-1], str(r.usedVersion).rsplit("#", 1)[-1]) for r in rows]
    # a1 and a2 used versions since revised; a3 used the latest of set A; b1 used set B's only version. a1's version was
    # revised twice, and DISTINCT lists it once.
    assert sorted(found) == [("a1", "indexA-v1"), ("a2", "indexA-v2")]
