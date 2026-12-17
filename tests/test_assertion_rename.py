"""The assertion terms renamed so that they no longer presuppose a field (#390, decided in Discussion #386).

FieldAssertion is Assertion, FieldKind is AssertionKind, assertsFieldKind is hasAssertionKind and mapsToFieldProperty is
mapsToProperty. The old terms stay, deprecated, pointing at their replacements; and for one release of the checks the
shapes and the recorded queries read the old names too, since they use no inference and stored data keeps the old IRIs
until it is migrated.
"""
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph, Literal, Namespace  # noqa: E402
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests"))
from test_uc01_competency_queries import PREFIXES, recorded_query  # noqa: E402

A = Namespace("https://w3id.org/adiro/adiro_provenance#")
# each old term is a sub-class or sub-property of its replacement, not an equivalent: OOPS! reads an equivalence of a
# deprecated term as a critical pitfall (#493)
RENAMES = [("FieldAssertion", "Assertion", RDFS.subClassOf), ("FieldKind", "AssertionKind", RDFS.subClassOf),
           ("assertsFieldKind", "hasAssertionKind", RDFS.subPropertyOf),
           ("mapsToFieldProperty", "mapsToProperty", RDFS.subPropertyOf),
           ("assertedBy", "hasSource", RDFS.subPropertyOf)]  # #400
SUITE = Graph()
for module in ("adiro_provenance", "adiro_drawing_metadata", "adiro_drawing_symbology"):
    SUITE.parse(ROOT / "src" / f"{module}.ttl", format="turtle")


@pytest.mark.parametrize("old, new, link", RENAMES, ids=[r[0] for r in RENAMES])
def test_each_old_term_is_deprecated_and_points_at_its_replacement(old, new, link):
    assert (A[old], OWL.deprecated, Literal(True)) in SUITE
    assert (A[old], DCTERMS.isReplacedBy, A[new]) in SUITE
    assert (A[old], link, A[new]) in SUITE
    assert (A[new], RDF.type, None) in SUITE and (A[new], OWL.deprecated, Literal(True)) not in SUITE
    assert str(SUITE.value(A[new], RDFS.label)) not in ("", "None")


def test_the_source_of_an_assertion_is_a_prov_derivation():
    """hasSource specialises prov:wasDerivedFrom, as inferredFrom specialises prov:used (#400)."""
    assert (A.hasSource, RDFS.subPropertyOf, Namespace("http://www.w3.org/ns/prov#").wasDerivedFrom) in SUITE


def test_no_live_term_uses_an_old_term():
    old = {A[o] for o, _, _ in RENAMES}
    uses = sorted(f"{s} {p} {o}" for s, p, o in SUITE if s not in old and (p in old or o in old))
    assert uses == [], "use the new names; the old ones are kept only as deprecated stubs"


def test_every_kind_is_an_assertion_kind_and_maps_with_the_new_annotation():
    kinds = set(SUITE.subjects(RDF.type, A.AssertionKind))
    assert len(kinds) > 20
    assert all(SUITE.value(k, A.mapsToFieldProperty) is None for k in kinds)


# --- the recorded promotion query reads both names, for data written before the rename ---------------------------------

def promote(data):
    graph = Graph().parse(data=PREFIXES + data, format="turtle")
    return {(str(s).rsplit("#", 1)[-1], str(p).rsplit("#", 1)[-1], str(o)) for s, p, o in graph.query(recorded_query("# Promotion"))}


@pytest.mark.parametrize("cls, kind_property, map_property", [
    ("Assertion", "hasAssertionKind", "mapsToProperty"),
    ("FieldAssertion", "assertsFieldKind", "mapsToFieldProperty"),
    ("FieldAssertion", "assertsFieldKind", "mapsToProperty"),      # old data, new ontology
    ("Assertion", "hasAssertionKind", "mapsToFieldProperty"),      # new data, a kind declared with the old annotation
])
def test_the_promotion_reads_the_old_and_the_new_names(cls, kind_property, map_property):
    data = f""":kindTitle adprov:{map_property} admeta:drawingTitle .
:a a adprov:{cls} ; adprov:assertedAbout :d1 ; adprov:{kind_property} :kindTitle ; adprov:hasAcceptance adprov:Accepted ; adprov:hasLiteralValue "Plan" .
"""
    assert promote(data) == {("d1", "drawingTitle", "Plan")}


# --- the shapes check an assertion written with the old names ---------------------------------------------------------

def test_the_shapes_check_an_assertion_written_with_the_old_names():
    import validate_data as vd

    data = PREFIXES + """@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
:twoStatuses a adprov:FieldAssertion ; adprov:assertsFieldKind admeta:DrawingTitleField ;
    adprov:hasAcceptance adprov:Accepted , adprov:Rejected .
:misspelt a adprov:FieldAssertion ; adprov:assertsFieldKind adprov:DetectedType ;
    adprov:hasAcceptance adprov:Pending ; adprov:hasValueEntity admeta:TitleBlock .
"""
    results = vd.validate(Graph().parse(data=data, format="turtle"), ROOT)
    focus = {r["focus"].rsplit("#", 1)[-1] for r in results if r["severity"] == "Violation"}
    assert {"twoStatuses", "misspelt"} <= focus


def test_the_ontocanvas_layouts_key_the_renamed_terms_by_their_new_names():
    """The layouts key positions, edge styles and annotations by local name, so an old key gives the curated place to the
    deprecated stub and leaves the new term unplaced (review of #398)."""
    import json
    import re

    for path in sorted((ROOT / "src").glob("*.display.json")):
        keys = []

        def collect(obj):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    keys.append(k)
                    collect(v)
            elif isinstance(obj, list):
                for v in obj:
                    if isinstance(v, str):
                        keys.append(v)
                    collect(v)

        collect(json.loads(path.read_text(encoding="utf-8")))
        old = [k for k in keys if re.search(r"(?<![A-Za-z])(FieldAssertion|FieldKind|assertsFieldKind|mapsToFieldProperty|assertedBy)(?![A-Za-z])", k)]
        assert old == [], f"{path.name} keys renamed terms by their old names: {old}"
