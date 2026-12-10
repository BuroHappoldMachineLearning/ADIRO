"""The rename of the aec_* modules to adiro_* (#171, step 3): the new modules, the migration and what follows them."""
import json
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from rdflib import Graph, Literal, URIRef  # noqa: E402
from rdflib.compare import graph_diff, to_isomorphic  # noqa: E402
from rdflib.namespace import OWL, RDF, RDFS  # noqa: E402

import compat_diff as cd  # noqa: E402
import migrate_aec_to_adiro as mig  # noqa: E402
import module_renames as mr  # noqa: E402

W3ID = mr.BASE
RENAMES = mr.load(ROOT)
# a module renamed twice (aec_x -> adiro_x -> its new name, #281) is checked at its last rename: the history of the first is
# in tests/test_module_chain_renames.py and in the mapping test below, which follows the chain
PAIRS = sorted((old, new) for new, old in RENAMES.items() if (ROOT / "src" / f"{new}.ttl").is_file() and mr.successor(RENAMES, new) is None)


def last_name(module):
    """The name a module has now: the end of the chain that starts at it."""
    while mr.successor(RENAMES, module):
        module = mr.successor(RENAMES, module)
    return module


# the reference terms of #277, defined in a new place and not in the old final release: only a term moved to ANOTHER module.
# A rename inside one module (#390) came after that module's first release, so it is not part of the rename tested here.
MOVED = {f"{W3ID}{e['to_module']}#{e['to']}" for e in json.loads((ROOT / "config" / "term_renames.json").read_text(encoding="utf-8"))["renames"]
         if e.get("to_module", e["module"]) != e["module"]}


def parse(path):
    return Graph().parse(str(path), format="turtle")


def first_release(new):
    """The new module as the rename made it: its first release once published, else src/ (the rename is not released yet).

    src/ moves on after that release (new terms, new definitions), so a test of the rename compares the first release.
    """
    import ontology_versions as ov

    released = ov.archived_versions(ROOT, new)
    if released:
        return ROOT / "versions" / new / released[0] / f"{new}.ttl"
    return ROOT / "src" / f"{new}.ttl"


@pytest.mark.parametrize("old,new", PAIRS)
def test_the_new_module_is_the_old_final_release_under_the_new_names(old, new):
    """Apart from its header and the module names its definitions mention, a new module is its predecessor's final release."""
    # a module that received the reference terms moved by #277 (adiro_drawing_symbology, in the second rename of #281) is
    # compared with them, before its first release and after it, since that release holds them too (#321)
    moved_to_here = any(term.startswith(f"{W3ID}{new}#") for term in MOVED)
    final = mr.rewrite_graph(parse(cd.latest_snapshot(ROOT, old)), RENAMES)
    if moved_to_here:
        final = mig.rename_terms_in_graph(final, mig.term_renames(ROOT))
    current = parse(first_release(new))
    ontology = URIRef(W3ID + new)
    _, only_final, only_current = graph_diff(to_isomorphic(final), to_isomorphic(current))

    def unexplained(triples):
        out = set()
        for s, p, o in triples:
            if s == ontology or (moved_to_here and str(s) in MOVED):
                continue  # the header: title, label, version, replaces / deprecated; or a term moved here from another module (#277)
            if p in (RDFS.comment, OWL.versionInfo) and isinstance(o, Literal):
                continue  # a definition whose prose names a module: compared below
            out.add((s, p, o))
        return out

    assert unexplained(only_final) == set() and unexplained(only_current) == set()
    # a prefix named in a definition follows the module's new prefix (csymbol: -> adsym:, dcommon: -> adcore:, #281)
    comments = lambda g: {(s, mr.rewrite_text(str(o), RENAMES).replace("aec_", "adiro_").replace("csymbol:", "adsym:").replace("dcommon:", "adcore:"))
                          for s, o in g.subject_objects(RDFS.comment) if s != ontology and not (moved_to_here and str(s) in MOVED)}
    assert comments(final) == comments(current), "a definition differs by more than the module names it mentions"


@pytest.mark.parametrize("old,new", PAIRS)
def test_the_new_module_continues_the_old_numbering_and_replaces_it(old, new):
    """The first release of a new module is the old final + 1 MAJOR.

    Before the release cut, src/ declares the old final (the cut bumps it, as decided on #171); after the cut, the next
    version; once released, that is the version of its first snapshot.
    """
    first = first_release(new)
    current = parse(first)
    ontology = URIRef(W3ID + new)
    final_version = cd.version_of(parse(cd.latest_snapshot(ROOT, old)))
    next_version = cd.apply_bump(final_version, cd.BUMP_MAJOR)
    declared = str(current.value(ontology, OWL.versionInfo))
    if first != ROOT / "src" / f"{new}.ttl":  # released
        assert declared == next_version, "the first release of a renamed module is the old final + 1 MAJOR"
    else:
        assert declared in (final_version, next_version), "before the cut: the old final; after it: + 1 MAJOR"
        result = cd.analyze_module(ROOT, new)
        assert result["renamed_from"] == old and result["required_bump"] == cd.BUMP_MAJOR
        assert result["prospective_version"] == next_version
    assert (ontology, URIRef("http://purl.org/dc/terms/replaces"), URIRef(W3ID + old)) in current
    assert (ontology, OWL.deprecated, None) not in current
    assert str(current.value(ontology, RDFS.label)).startswith("ADIRO ")


@pytest.mark.parametrize("old,new", PAIRS)
def test_the_new_module_names_no_old_module_except_its_history(old, new):
    text = (ROOT / "src" / f"{new}.ttl").read_text(encoding="utf-8")
    for line in text.splitlines():
        if "aec_" in line:
            assert "owl:priorVersion" in line or "dcterms:replaces" in line, line


def test_the_published_mapping_is_up_to_date_and_complete():
    committed = (ROOT / mig.MAPPING).read_text(encoding="utf-8").replace("\r\n", "\n")
    assert committed == mig.mapping_turtle(ROOT), "regenerate it: uv run python scripts/migrate_aec_to_adiro.py mapping"
    graph = Graph().parse(data=committed, format="turtle")
    replaced = {str(s): str(o) for s, _, o in graph}
    for old, new in sorted((old, new) for new, old in RENAMES.items() if (ROOT / "src" / f"{new}.ttl").is_file()):
        assert replaced[W3ID + old] == W3ID + last_name(new), "an old module maps to the name it has now, whichever the number of renames"
    for old, new in PAIRS:
        current = parse(first_release(new))  # a term added after the rename has no old IRI
        defined = {str(s) for s in current.subjects(RDF.type, None) if str(s).startswith(W3ID + new + "#") and str(s) not in MOVED}
        assert {mr.rename_iri(o, RENAMES) for o in replaced if o.startswith(W3ID + old + "#")} >= defined


def test_links_are_rewritten_but_a_release_keeps_its_iri():
    text = ("<https://w3id.org/adiro/aec_geometry#BoundingBox> https://w3id.org/adiro/aec_geometry "
            "https://w3id.org/adiro/aec_geometry/2.0.0 https://w3id.org/adiro/aec_geometry/2.0.0/aec_geometry.ttl "
            "https://w3id.org/adiro/aec_drawing_metadata/exampleImage/Titleblock_01.png https://w3id.org/adiro/aec_geometry_x "
            "https://w3id.org/adiro/contribute/")
    assert mig.rewrite_text(text, ROOT).split() == [
        "<https://w3id.org/adiro/adiro_geometry#BoundingBox>", "https://w3id.org/adiro/adiro_geometry",
        "https://w3id.org/adiro/aec_geometry/2.0.0", "https://w3id.org/adiro/aec_geometry/2.0.0/aec_geometry.ttl",
        "https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Titleblock_01.png", "https://w3id.org/adiro/aec_geometry_x",
        "https://w3id.org/adiro/contribute/"]


def test_a_graph_is_rewritten_in_its_own_format(tmp_path):
    source = tmp_path / "data.ttl"
    source.write_text(
        "@prefix adgeom: <https://w3id.org/adiro/aec_geometry#> .\n"
        "@prefix adprov: <https://w3id.org/adiro/aec_provenance#> .\n"
        "<https://example.org/box1> a adgeom:BoundingBox ; adprov:hasConfidence 0.9 ;\n"
        "    <http://purl.org/dc/terms/conformsTo> <https://w3id.org/adiro/aec_geometry/2.0.0> .\n", encoding="utf-8")
    mig.main(["rewrite", str(source)])
    out = Graph().parse(str(tmp_path / "data.adiro.ttl"), format="turtle")
    box = URIRef("https://example.org/box1")
    assert (box, RDF.type, URIRef(W3ID + "adiro_geometry#BoundingBox")) in out
    assert (box, URIRef(W3ID + "adiro_provenance#hasConfidence"), None) in out
    assert (box, None, URIRef(W3ID + "aec_geometry/2.0.0")) in out  # the release the data conformed to
    assert "aec_geometry#" not in (tmp_path / "data.adiro.ttl").read_text(encoding="utf-8")


def test_the_new_shapes_and_tooling_read_the_new_namespace():
    import example_images

    assert example_images.PROPERTY_IRI == W3ID + "adiro_drawing_metadata#exampleImage"
    assert W3ID + "aec_drawing_metadata#exampleImage" in example_images.PROPERTY_IRIS  # the old releases are still checked
    for shapes in (ROOT / "data-validation").glob("*.shacl.ttl"):
        assert W3ID + "aec_" not in shapes.read_text(encoding="utf-8"), shapes.name


def test_the_new_modules_import_what_the_old_ones_did_under_the_new_names():
    pin = json.loads((ROOT / "config" / "module_imports.json").read_text(encoding="utf-8"))
    for old, new in PAIRS:
        final = {str(o) for o in parse(cd.latest_snapshot(ROOT, old)).objects(None, OWL.imports)}
        first = {str(o) for o in parse(first_release(new)).objects(None, OWL.imports)}
        assert first == {mr.rename_iri(i, RENAMES) for i in final}
        assert new in pin and not any(k.startswith("aec_") for k in pin[new])


def quads(path, fmt):
    from rdflib import Dataset

    data = Dataset()
    data.parse(str(path), format=fmt)
    # rdflib 7 yields the graph name, older versions the graph
    return {(str(s), str(p), str(o), str(getattr(c, "identifier", c))) for s, p, o, c in data.quads((None, None, None, None))}


GEOM, PROV = W3ID + "aec_geometry#BoundingBox", W3ID + "aec_provenance#FieldAssertion"
RDF_TYPE = str(RDF.type)
JSONLD_CASES = {
    # only a named graph: read as a single graph, it came out empty (#210 review)
    "named": ('{"@id":"https://example.org/evidence","@graph":[{"@id":"https://example.org/box","@type":"%s"}]}' % GEOM,
              {("https://example.org/box", RDF_TYPE, W3ID + "adiro_geometry#BoundingBox", "https://example.org/evidence")}),
    # a default graph and a named graph: the named one was lost
    "mixed": ('[{"@id":"https://example.org/a","@type":"%s"},'
              '{"@id":"https://example.org/g","@graph":[{"@id":"https://example.org/b","@type":"%s"}]}]' % (GEOM, PROV),
              {("https://example.org/a", RDF_TYPE, W3ID + "adiro_geometry#BoundingBox", "urn:x-rdflib:default"),
               ("https://example.org/b", RDF_TYPE, W3ID + "adiro_provenance#Assertion", "https://example.org/g")}),  # renamed in #390
}


@pytest.mark.parametrize("case", sorted(JSONLD_CASES))
@pytest.mark.parametrize("suffix", [".jsonld", ".json"])
def test_json_ld_keeps_its_default_and_named_graphs(tmp_path, case, suffix):
    text, expected = JSONLD_CASES[case]
    source = tmp_path / f"data{suffix}"
    source.write_text(text, encoding="utf-8")
    mig.main(["rewrite", str(source)])
    assert quads(tmp_path / f"data.adiro{suffix}", "json-ld") == expected


def test_trig_rewrites_a_graph_named_by_an_old_iri(tmp_path):
    source = tmp_path / "data.trig"
    source.write_text(
        "<https://w3id.org/adiro/aec_geometry#Frames> { <https://example.org/f> a <https://w3id.org/adiro/aec_geometry#CoordinateFrame> }\n"
        "<https://example.org/x> a <https://w3id.org/adiro/aec_geometry#BoundingBox> .\n", encoding="utf-8")
    mig.main(["rewrite", str(source)])
    assert quads(tmp_path / "data.adiro.trig", "trig") == {
        ("https://example.org/f", RDF_TYPE, W3ID + "adiro_geometry#CoordinateFrame", W3ID + "adiro_geometry#Frames"),
        ("https://example.org/x", RDF_TYPE, W3ID + "adiro_geometry#BoundingBox", "urn:x-rdflib:default")}


# --- a class renamed inside a module (#271) or moved to another (#277) ---------------------------------------------
DM = W3ID + "adiro_drawing_metadata#"
CS = W3ID + "adiro_drawing_symbology#"


def test_a_class_renamed_inside_a_module_is_rewritten_from_every_old_iri():
    text = f"<{W3ID}aec_drawing_metadata#InlineLayoutSheetReference> <{DM}StandaloneSheetReference> <{DM}StandaloneSheetReferenceX>"
    assert mig.rewrite_text(text, ROOT).split() == [
        f"<{CS}InlineLayoutDrawingReference>", f"<{CS}StandaloneDrawingReference>", f"<{DM}StandaloneSheetReferenceX>"]


def test_a_graph_typed_with_an_old_class_is_rewritten_to_the_new_class(tmp_path):
    source = tmp_path / "data.ttl"
    source.write_text(f"<https://ex.org/a> a <{W3ID}aec_drawing_metadata#StandaloneSheetReference> .\n", encoding="utf-8")
    mig.main(["rewrite", str(source)])
    assert (URIRef("https://ex.org/a"), RDF.type, URIRef(CS + "StandaloneDrawingReference")) in parse(tmp_path / "data.adiro.ttl")


def test_a_term_moved_to_another_module_keeps_its_name_and_changes_its_namespace():
    text = f"<{DM}ReferenceExpression> <{DM}denotesDrawingSheet> <{DM}DrawingSheet> <{W3ID}aec_drawing_metadata#LayoutIdentifierMention>"
    assert mig.rewrite_text(text, ROOT).split() == [
        f"<{CS}ReferenceExpression>", f"<{CS}denotesDrawingSheet>", f"<{DM}DrawingSheet>", f"<{CS}LayoutIdentifierMention>"]


# --- the mapping lands on the final replacement, never on a deprecated term (#374) ------------------------------------
def deprecated_in_src():
    graph = Graph()
    for path in (ROOT / "src").glob("*.ttl"):
        graph.parse(str(path), format="turtle")
    return {str(term) for term, value in graph.subject_objects(OWL.deprecated) if str(value).lower() == "true"}


def test_no_target_of_the_published_mapping_is_a_deprecated_term():
    deprecated = deprecated_in_src()
    landing = {new for _, new in mig.mapping_pairs(ROOT) if new in deprecated}
    assert not landing, f"the mapping sends data to deprecated terms: {sorted(landing)}"


def write_src(tmp_path, statements):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "x.ttl").write_text(
        "@prefix owl: <http://www.w3.org/2002/07/owl#> .\n@prefix dcterms: <http://purl.org/dc/terms/> .\n"
        "@prefix : <https://ex.org/x#> .\n" + statements, encoding="utf-8")
    return mig.replacements(tmp_path)


def test_a_chain_of_replacements_is_followed_to_its_end(tmp_path):
    replaced = write_src(tmp_path, ":A owl:deprecated true ; dcterms:isReplacedBy :B .\n"
                                   ":B owl:deprecated true ; dcterms:isReplacedBy :C .\n:C a owl:Class .\n")
    assert mig.final_replacement("https://ex.org/x#A", replaced) == "https://ex.org/x#C"
    assert mig.final_replacement("https://ex.org/x#C", replaced) == "https://ex.org/x#C"


def test_a_cycle_of_replacements_fails_with_the_chain(tmp_path):
    replaced = write_src(tmp_path, ":A owl:deprecated true ; dcterms:isReplacedBy :B .\n"
                                   ":B owl:deprecated true ; dcterms:isReplacedBy :A .\n")
    with pytest.raises(SystemExit, match="cycle: https://ex.org/x#A -> https://ex.org/x#B -> https://ex.org/x#A"):
        mig.final_replacement("https://ex.org/x#A", replaced)


def test_a_term_replaced_by_two_fails_only_when_a_chain_reaches_it(tmp_path):
    replaced = write_src(tmp_path, ":A owl:deprecated true ; dcterms:isReplacedBy :B, :C .\n"
                                   ":D owl:deprecated true ; dcterms:isReplacedBy :E .\n")
    assert mig.final_replacement("https://ex.org/x#D", replaced) == "https://ex.org/x#E"
    with pytest.raises(SystemExit, match="https://ex.org/x#A isReplacedBy more than one term"):
        mig.final_replacement("https://ex.org/x#A", replaced)


def test_deprecated_given_as_the_string_true_is_followed(tmp_path):
    replaced = write_src(tmp_path, ':A owl:deprecated "true" ; dcterms:isReplacedBy :B .\n'
                                   ':B owl:deprecated "false" ; dcterms:isReplacedBy :C .\n')
    assert mig.final_replacement("https://ex.org/x#A", replaced) == "https://ex.org/x#B"


def test_a_term_that_is_not_deprecated_is_not_followed(tmp_path):
    replaced = write_src(tmp_path, ":A dcterms:isReplacedBy :B .\n")
    assert mig.final_replacement("https://ex.org/x#A", replaced) == "https://ex.org/x#A"


def test_the_inline_references_layout_rows_land_on_references_layout():
    assert CS + "inlineReferencesLayout" in deprecated_in_src()
    pairs = dict(mig.mapping_pairs(ROOT))
    for old in (W3ID + "aec_drawing_metadata#inlineReferencesLayout", DM + "inlineReferencesLayout"):
        assert pairs[old] == CS + "referencesLayout"
    assert mig.rewrite_text(f"<{DM}inlineReferencesLayout>", ROOT) == f"<{CS}referencesLayout>"
