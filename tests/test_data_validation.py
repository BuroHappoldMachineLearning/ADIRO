"""The data-validation shapes (#168): each rule is shown to accept a conforming graph and to reject a violating one."""
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
pytest.importorskip("pyshacl")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from rdflib import Graph, URIRef  # noqa: E402
from rdflib.namespace import RDF  # noqa: E402

import validate_data as vd  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PREFIXES = """@prefix : <https://ex.org/d#> .
@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
"""


def check(body):
    return vd.validate(Graph().parse(data=PREFIXES + body, format="turtle"), ROOT)


def messages(body):
    return [r["message"] for r in check(body)]


# --- the inline reference: one drawing identifier, at least one layout identifier -----------------------------------
INLINE_OK = """:ref a adsym:InlineLayoutDrawingReference ; admeta:contains :sheet , :l1 , :l3 .
:sheet a adsym:DrawingIdentifierMention .
:l1 a adsym:LayoutIdentifierMention . :l3 a adsym:LayoutIdentifierMention .
"""


def test_a_complete_inline_reference_conforms():
    assert check(INLINE_OK) == []


def test_an_inline_reference_with_two_drawing_identifiers_is_reported():
    two = INLINE_OK + ":other a adsym:DrawingIdentifierMention . :ref admeta:contains :other .\n"
    assert messages(two) == ["An inline layout and drawing reference contains exactly one drawing identifier mention."]


def test_an_inline_reference_with_no_drawing_identifier_is_reported():
    none = """:ref a adsym:InlineLayoutDrawingReference ; admeta:contains :l1 .
:l1 a adsym:LayoutIdentifierMention .
"""
    assert messages(none) == ["An inline layout and drawing reference contains exactly one drawing identifier mention."]


def test_an_inline_reference_with_no_layout_identifier_is_reported():
    none = """:ref a adsym:InlineLayoutDrawingReference ; admeta:contains :sheet .
:sheet a adsym:DrawingIdentifierMention .
"""
    assert messages(none) == ["An inline layout and drawing reference contains at least one layout identifier mention."]


def test_an_inline_reference_typed_with_the_deprecated_class_is_still_checked():
    old = ":ref a admeta:InlineLayoutSheetReference ; admeta:contains :l1 .\n:l1 a admeta:LayoutIdentifierMention .\n"
    assert messages(old) == ["An inline layout and drawing reference contains exactly one drawing identifier mention."]


def test_a_mention_typed_with_the_iris_it_had_in_drawing_metadata_is_still_checked():
    two = ":m a admeta:DrawingIdentifierMention ; admeta:denotesDrawingSheet :s1 , :s2 .\n"
    assert messages(two) == ["A drawing identifier mention has at most one accepted denotesDrawingSheet target."]
    inline = ":ref a adsym:InlineLayoutDrawingReference ; admeta:contains :sheet , :l1 .\n:sheet a admeta:DrawingIdentifierMention . :l1 a admeta:LayoutIdentifierMention .\n"
    assert messages(inline) == []


def test_a_standalone_reference_counts_as_a_drawing_identifier_mention():
    # StandaloneDrawingReference is a subclass of DrawingIdentifierMention: the ontology is read as background.
    nested = """:ref a adsym:InlineLayoutDrawingReference ; admeta:contains :sheet , :l1 .
:sheet a adsym:StandaloneDrawingReference . :l1 a adsym:LayoutIdentifierMention .
"""
    assert check(nested) == []


# --- the reference symbol: at most one drawing identifier ------------------------------------------------------------
def test_a_reference_symbol_with_at_most_one_drawing_identifier_conforms():
    assert check(":s a adsym:ReferenceSymbol .\n") == []
    assert check(":s a adsym:ReferenceSymbol ; admeta:contains :m . :m a adsym:DrawingIdentifierMention .\n") == []


def test_a_reference_symbol_with_two_drawing_identifiers_is_reported():
    two = ":s a adsym:ReferenceSymbol ; admeta:contains :a , :b . :a a adsym:DrawingIdentifierMention . :b a adsym:DrawingIdentifierMention .\n"
    assert messages(two) == ["A reference symbol contains at most one drawing identifier mention."]


# --- a mention has at most one accepted target -----------------------------------------------------------------------
def test_a_mention_with_one_target_conforms_and_with_two_is_reported():
    one = ":m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :s1 .\n"
    two = one + ":m adsym:denotesDrawingSheet :s2 .\n"
    assert check(one) == []
    assert messages(two) == ["A drawing identifier mention has at most one accepted denotesDrawingSheet target."]


def test_the_rule_reaches_a_standalone_reference_through_its_superclass():
    two = ":m a adsym:StandaloneDrawingReference ; adsym:denotesDrawingSheet :s1 , :s2 .\n"
    assert messages(two) == ["A drawing identifier mention has at most one accepted denotesDrawingSheet target."]


def test_a_violation_is_reported_with_its_severity_and_focus():
    result = check(":m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :s1 , :s2 .\n")[0]
    assert result["severity"] == "Violation" and result["focus"] == "https://ex.org/d#m"
    assert result["path"].endswith("denotesDrawingSheet")


def test_the_command_line_exits_one_on_a_violation_and_zero_otherwise(tmp_path):
    bad, good = tmp_path / "bad.ttl", tmp_path / "good.ttl"
    bad.write_text(PREFIXES + ":m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :s1 , :s2 .\n", encoding="utf-8")
    good.write_text(PREFIXES + INLINE_OK, encoding="utf-8")
    assert vd.main([str(bad)]) == 1
    assert vd.main([str(good)]) == 0
    assert vd.main([]) == 2


# --- UC-03: layout numbers are unique within a drawing, a warning (#358) ---------------------------------------------
def duplicate_layout(number):
    return f'Two layouts of a drawing have the same layout number "{number}", so a reference to that number is ambiguous.'


def duplicates(body):
    return [(r["severity"], r["message"], r["focus"].rsplit("#", 1)[-1]) for r in check(body)]


DUPLICATE_LAYOUT = duplicate_layout("3")


def test_a_drawing_whose_layouts_have_distinct_numbers_conforms():
    assert check(""":s601 a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:hasLayout :l1 , :l3 , :unnumbered .
:l1 admeta:layoutIdentifier "1" . :l3 admeta:layoutIdentifier "3" .
""") == []


def test_three_layouts_sharing_a_number_are_one_warning():
    body = """:s601 a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:hasLayout :a , :b , :c .
:a admeta:layoutIdentifier "3" . :b admeta:layoutIdentifier "3" . :c admeta:layoutIdentifier "3" .
"""
    assert duplicates(body) == [("Warning", DUPLICATE_LAYOUT, "s601")]


def test_two_duplicated_numbers_are_two_warnings_that_name_the_number():
    body = """:s601 a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:hasLayout :a , :b , :c , :d .
:a admeta:layoutIdentifier "1" . :b admeta:layoutIdentifier "1" . :c admeta:layoutIdentifier "2" . :d admeta:layoutIdentifier "2" .
"""
    assert sorted(duplicates(body)) == [("Warning", duplicate_layout("1"), "s601"), ("Warning", duplicate_layout("2"), "s601")]


def test_layouts_a_drawing_contains_are_checked_and_so_is_an_untyped_drawing():
    body = """:s601 a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:contains :a , :b , :titleblock .
:a a admeta:Layout ; admeta:layoutIdentifier "3" . :b a admeta:Layout ; admeta:layoutIdentifier "3" .
:titleblock admeta:layoutIdentifier "3" .
:s602 admeta:hasLayout :c , :d . :c admeta:layoutIdentifier "5" . :d admeta:layoutIdentifier "5" .
"""
    assert sorted(duplicates(body)) == [("Warning", DUPLICATE_LAYOUT, "s601"), ("Warning", duplicate_layout("5"), "s602")]


def test_a_contained_node_not_typed_layout_is_not_a_layout():
    body = """:s601 a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:hasLayout :a ; admeta:contains :x .
:a admeta:layoutIdentifier "3" . :x admeta:layoutIdentifier "3" .
"""
    assert check(body) == []


def test_numbers_differing_only_in_surrounding_space_are_the_same_but_case_and_leading_zeros_are_not():
    body = """:s601 a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:hasLayout :a , :b , :c , :d , :e , :f .
:a admeta:layoutIdentifier " 3" . :b admeta:layoutIdentifier "3\\t" .
:c admeta:layoutIdentifier "A" . :d admeta:layoutIdentifier "a" .
:e admeta:layoutIdentifier "03" . :f admeta:layoutIdentifier "4" .
"""
    assert duplicates(body) == [("Warning", DUPLICATE_LAYOUT, "s601")]


def test_two_layouts_of_a_drawing_with_the_same_number_are_one_warning_and_never_fail_a_run(tmp_path):
    body = """:s601 a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:hasLayout :a , :b , :c .
:a admeta:layoutIdentifier "3" . :b admeta:layoutIdentifier "3" . :c admeta:layoutIdentifier "4" .
:s602 a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:hasLayout :d . :d admeta:layoutIdentifier "3" .
"""
    assert duplicates(body) == [("Warning", DUPLICATE_LAYOUT, "s601")]
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + body, encoding="utf-8")
    assert vd.main([str(data)]) == 0


# --- the shape files themselves --------------------------------------------------------------------------------------
def test_every_shape_has_a_message_and_a_severity():
    shapes = vd.load_shapes(ROOT, release=True)
    SH = vd.SH
    for shape in shapes.subjects(RDF.type, SH.NodeShape):
        assert shapes.value(shape, SH.severity) is not None, f"{shape} has no sh:severity"
        for constraint in shapes.objects(shape, SH.sparql):
            assert shapes.value(constraint, SH.message) is not None, f"a SPARQL constraint of {shape} has no sh:message"
        for prop in shapes.objects(shape, SH.property):
            assert shapes.value(prop, SH.message) is not None, f"a property shape of {shape} has no sh:message"
            # SHACL does not pass a node shape's severity down to its property shapes: without its own, the default
            # (Violation) applies, whatever the node shape says.
            assert shapes.value(prop, SH.severity) == shapes.value(shape, SH.severity), f"a property shape of {shape} has a different or no sh:severity"


def test_every_adiro_term_a_shape_names_exists_in_the_ontology():
    # A shape that names a term the ontology no longer has would silently match nothing.
    ontology = vd.load_ontology(ROOT)
    declared = set(ontology.subjects())
    shapes = vd.load_shapes(ROOT, release=True)
    named = {
        o for s, p, o in shapes
        if isinstance(o, URIRef) and str(o).startswith("https://w3id.org/adiro/adiro_")
    }
    named |= {p for _, p, _ in shapes if str(p).startswith("https://w3id.org/adiro/adiro_")}
    assert named, "the shapes name no ADIRO term"
    assert named - declared == set(), f"terms the ontology does not declare: {sorted(named - declared)}"


def test_the_shape_files_follow_the_naming_convention():
    files = vd.shape_files(ROOT)
    assert files, "no shape files"
    assert all(p.name.endswith(".shacl.ttl") for p in files)
    for folder in (vd.SHAPES_DIR, vd.RELEASE_DIR):
        stray = [p.name for p in (ROOT / folder).iterdir() if p.suffix == ".ttl" and not p.name.endswith(".shacl.ttl")]
        assert stray == [], f"a .ttl in {folder}/ that is not *.shacl.ttl is never run: {stray}"
    release = vd.shape_files(ROOT, release=True)
    assert set(files) < set(release), "the release adds its own shapes to the others"


# --- the modules merged into the data graph (#395) -----------------------------------------------------------------------
CHECKS_RELEASES = sorted(p.parent.name for p in (ROOT / vd.CHECKS_DIR).glob("*/manifest.json"))


def test_no_shape_reports_the_modules_themselves():
    # The modules are merged into the data graph, so every shape also sees their individuals (the kinds, the values of
    # the closed lists, the typing stubs) as data. A shape that targets one of them (sh:targetClass skos:Concept, say)
    # would report the modules on every run. Every shape runs here, the release ones too (with an empty allowlist, which
    # rejects every address: the modules record none), on the modules alone.
    assert vd.validate(Graph(), ROOT, public_hosts=[]) == []


@pytest.mark.parametrize("version", CHECKS_RELEASES)
def test_no_released_shape_reports_the_modules_it_was_released_with(version):
    assert vd.validate(Graph(), ROOT, public_hosts=[], checks=version) == []


@pytest.mark.parametrize("version", CHECKS_RELEASES)
def test_a_release_of_the_checks_runs_its_own_shapes_with_the_module_versions_it_names(version):
    import json
    folder = ROOT / vd.CHECKS_DIR / version
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    assert vd.shape_files(ROOT, release=True, checks=version) == sorted((folder / "shapes").glob("*.shacl.ttl")) + sorted(
        (folder / "shapes" / "release").glob("*.shacl.ttl"))
    ontology = vd.load_ontology(ROOT, checks=version)
    versions = {str(o) for o in ontology.objects(None, URIRef("http://www.w3.org/2002/07/owl#versionIRI"))}
    named = {f"https://w3id.org/adiro/{m}/{v}" for m, v in manifest["testedWithModules"].items()}
    # Equal, not a subset: a module loaded beside the ones the manifest names (today's src/, say) would let an old release
    # accept today's terms, which is what --checks exists to prevent.
    assert versions == named, f"missing: {sorted(named - versions)}; not named by the manifest: {sorted(versions - named)}"


def test_the_first_release_of_the_checks_loads_the_modules_of_its_time():
    # checks 1.0.0 were tested with adiro_provenance 2.2.0 and adiro_common_symbols, which has since left src/
    ontology = vd.load_ontology(ROOT, checks="1.0.0")
    assert (URIRef("https://w3id.org/adiro/adiro_common_symbols"), RDF.type, URIRef("http://www.w3.org/2002/07/owl#Ontology")) in ontology
    assert (None, URIRef("http://www.w3.org/2002/07/owl#versionIRI"), URIRef("https://w3id.org/adiro/adiro_provenance/2.2.0")) in ontology


def test_a_release_of_the_checks_that_does_not_exist_is_refused(tmp_path, capsys):
    with pytest.raises(FileNotFoundError, match="no release 0.0.1 of the checks"):
        vd.load_ontology(ROOT, checks="0.0.1")
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + INLINE_OK, encoding="utf-8")
    assert vd.main(["--checks", "0.0.1", str(data)]) == 2
    assert "no release 0.0.1 of the checks" in capsys.readouterr().out
    assert vd.main(["--checks"]) == 2


def test_a_module_version_that_is_not_archived_is_refused(tmp_path):
    with pytest.raises(FileNotFoundError, match="adiro_provenance 0.0.1 is not archived"):
        vd.module_files({"adiro_provenance": "0.0.1"}, ROOT)


def test_the_command_line_runs_a_release_of_the_checks(tmp_path, capsys):
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + ":m a adsym:StandaloneDrawingReference ; adsym:denotesDrawingSheet :s1 , :s2 .\n", encoding="utf-8")
    assert vd.main(["--checks", "2.0.0", str(data)]) == 1
    out = capsys.readouterr().out
    assert "A drawing identifier mention has at most one accepted denotesDrawingSheet target." in out
    released = len(list((ROOT / vd.CHECKS_DIR / "2.0.0" / "shapes").glob("*.shacl.ttl")))
    assert f"({released} shape file(s))" in out


def test_the_command_line_runs_the_shapes_of_the_release_it_is_given(tmp_path, capsys):
    # Two starts break a rule of runs.shacl.ttl, added in checks 2.0.0: the current shapes and 2.0.0 report it, 1.0.0 does
    # not. Without this, a command line that ignored --checks would pass, since 2.0.0's shapes are today's.
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + TIMES + ':r a prov:Activity ; prov:startedAtTime "2026-10-28T09:00:00Z"^^xsd:dateTime , '
                    '"2026-10-28T10:00:00Z"^^xsd:dateTime .\n', encoding="utf-8")
    two_starts = "A run or a step has at most one prov:startedAtTime."
    assert vd.main([str(data)]) == 1
    assert two_starts in capsys.readouterr().out
    assert vd.main(["--checks", "2.0.0", str(data)]) == 1
    assert two_starts in capsys.readouterr().out
    assert vd.main(["--checks", "1.0.0", str(data)]) == 0
    assert two_starts not in capsys.readouterr().out


# --- UC-01: a drawing has an author (#179) -----------------------------------------------------------------------------
def test_a_drawing_with_an_author_conforms():
    assert check(":d a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith .\n") == []


def test_a_drawing_with_no_author_is_a_warning_and_never_fails_a_run(tmp_path):
    results = check(":d a admeta:DrawingSheet .\n")
    assert [(r["severity"], r["message"]) for r in results] == [("Warning", "A drawing has at least one recorded author.")]
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + ":d a admeta:DrawingSheet .\n", encoding="utf-8")
    assert vd.main([str(data)]) == 0  # a warning is reported; only a violation fails the run


def test_a_drawing_with_no_author_of_its_own_is_read_as_authored_by_its_revisions_authors():
    only_revision = ":d a admeta:DrawingSheet ; admeta:hasRevision :r . :r a admeta:DrawingRevision ; admeta:isAuthoredBy :jsmith .\n"
    assert check(only_revision) == []
    # only the author has the fallback, and a revision that is not linked to the drawing counts for nothing
    checked_only = ":d a admeta:DrawingSheet ; admeta:hasRevision :r . :r a admeta:DrawingRevision ; admeta:isCheckedBy :achen .\n"
    assert [r["severity"] for r in check(checked_only)] == ["Warning"]
    unlinked = ":d a admeta:DrawingSheet . :r a admeta:DrawingRevision ; admeta:isAuthoredBy :jsmith .\n"
    assert [r["severity"] for r in check(unlinked)] == ["Warning"]


def test_the_checker_and_the_approver_are_optional():
    assert check(":d a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith .\n") == []  # no checker, no approver: no result


# --- UC-01: an issue date is an xsd:date, or an xsd:gYearMonth for a month and year printed with no day (#424) ----------
ISSUE_DATE_MESSAGE = "An issue date is an xsd:date, or an xsd:gYearMonth for a month and year printed with no day."
XSD = "http://www.w3.org/2001/XMLSchema#"


def dated(value):
    return f":d a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:issueDate {value} .\n"


def check_as_written(body):
    """check(), with the data's literals kept as written (vd.literals_as_written), as validate_data.py reads a file:
    otherwise rdflib rewrites "2024-01-15T00:00:00"^^xsd:date as "2024-01-15" before any shape sees it."""
    with vd.literals_as_written():
        graph = Graph().parse(data=PREFIXES + body, format="turtle")
    return vd.validate(graph, ROOT)


# Each value is checked here in pyshacl and recorded, and tests/test_data_validation_engines.py requires Jena to report the
# same on each (the values on which the engines disagreed before the patterns stated XSD's lexical forms, #424, included).
ISSUE_DATES_CONFORMING = [
    f'"2024-01-15"^^<{XSD}date>', f'"2014-10"^^<{XSD}gYearMonth>',
    f'"2024-01-15Z"^^<{XSD}date>', f'"2024-01-15-14:00"^^<{XSD}date>', f'"2024-01+14:00"^^<{XSD}gYearMonth>',
    f'"2024-02-29"^^<{XSD}date>', f'"0001-01-01"^^<{XSD}date>', f'"9999-12"^^<{XSD}gYearMonth>',
]
ISSUE_DATES_VIOLATING = [
    '"2024-01-15"',  # a plain string, which a comparison of dates does not read
    f'"2024-01-15T10:00:00"^^<{XSD}dateTime>',
    f'"2014"^^<{XSD}gYear>',
    f'"2024-13"^^<{XSD}gYearMonth>',  # not a month
    f'"2024-02-30"^^<{XSD}date>',  # not a day: matches the pattern, and sh:datatype reports it in both engines
    f'"2023-02-29"^^<{XSD}date>',
    f'"2024-01+15:00"^^<{XSD}gYearMonth>',  # a time zone beyond 14:00
    f'"2024-01+01:60"^^<{XSD}gYearMonth>',
    f'"02024-01"^^<{XSD}gYearMonth>',  # not a year of XSD
    f'"2024-01-15T00:00:00"^^<{XSD}date>',  # a date and time typed as a date
    f'"2024-01-15+15:00"^^<{XSD}date>',
    f'"2024-01-15+14:01"^^<{XSD}date>',
    # a year XSD allows, outside 0001 to 9999: pyshacl (rdflib) cannot read such an xsd:date and Jena can, and CQ 3.2
    # orders dates as text, so the shape reports it for both datatypes alike
    f'"12024-01-15"^^<{XSD}date>', f'"10000-01-01"^^<{XSD}date>', f'"-0044-03-15"^^<{XSD}date>',
    f'"0000-01-01"^^<{XSD}date>', f'"-0044-03"^^<{XSD}gYearMonth>', f'"10000-01"^^<{XSD}gYearMonth>',
    f'"0000-01"^^<{XSD}gYearMonth>',
]


@pytest.mark.parametrize("value", ISSUE_DATES_CONFORMING)
def test_an_issue_date_that_is_a_date_or_a_month_and_year_conforms(value):
    assert check_as_written(dated(value)) == []
    # a revision's date too, and a drawing whose title block and revisions use both
    revision = f":d a admeta:DrawingSheet ; admeta:isAuthoredBy :jsmith ; admeta:hasRevision :r .\n:r a admeta:DrawingRevision ; admeta:issueDate {value} .\n"
    assert check_as_written(revision) == []


@pytest.mark.parametrize("value", ISSUE_DATES_VIOLATING)
def test_an_issue_date_of_another_datatype_or_ill_formed_is_a_violation(value):
    results = check_as_written(dated(value))
    assert [(r["severity"], r["message"]) for r in results] == [("Violation", ISSUE_DATE_MESSAGE)]
    assert results[0]["value"] == value.split('"')[1]  # reported as written


def test_the_command_line_reads_an_issue_date_as_written(tmp_path):
    # rdflib would rewrite this value as "2024-01-15", which conforms; validate_data.py reads the file as written
    data = tmp_path / "data.ttl"
    data.write_text(PREFIXES + dated(f'"2024-01-15T00:00:00"^^<{XSD}date>'), encoding="utf-8")
    assert vd.main(["--engine", "pyshacl", str(data)]) == 1


# --- field assertions: a value or an outcome, an agent when accepted, the same thing when superseding (#187) ----------
APROV = "@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .\n"


def check_assertions(body):
    return vd.validate(Graph().parse(data=PREFIXES + APROV + body, format="turtle"), ROOT)


def test_an_assertion_with_a_value_or_with_an_outcome_conforms():
    assert check_assertions(':a a adprov:Assertion ; adprov:hasLiteralValue "J. Smith" .\n') == []
    assert check_assertions(":a a adprov:Assertion ; adprov:hasOutcome adprov:NotPrinted .\n") == []
    assert check_assertions(":a a adprov:Assertion .\n") == []  # still being filled in


def test_an_assertion_with_both_a_value_and_an_outcome_is_reported():
    both = ':a a adprov:Assertion ; adprov:hasLiteralValue "J. Smith" ; adprov:hasOutcome adprov:Empty .\n'
    assert [r["message"] for r in check_assertions(both)] == ["An assertion has a value or an outcome, never both."]
    entity = ":a a adprov:Assertion ; adprov:hasValueEntity :p ; adprov:hasOutcome adprov:Illegible .\n"
    assert len(check_assertions(entity)) == 1


def test_an_accepted_assertion_needs_an_agent_and_a_pending_one_does_not():
    assert [r["message"] for r in check_assertions(":a a adprov:Assertion ; adprov:hasAcceptance adprov:Accepted .\n")] == [
        "An accepted assertion has an acceptedBy."]
    assert check_assertions(":a a adprov:Assertion ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .\n") == []
    assert check_assertions(":a a adprov:Assertion ; adprov:hasAcceptance adprov:Pending .\n") == []
    assert check_assertions(":a a adprov:Assertion ; adprov:hasAcceptance adprov:Rejected .\n") == []


def test_a_superseding_assertion_is_about_the_same_subject_and_kind():
    same = """:old a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :k .
:new a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :k ; adprov:supersedes :old .
"""
    assert check_assertions(same) == []
    other_kind = same.replace(":new a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :k",
                              ":new a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :other")
    assert [r["message"] for r in check_assertions(other_kind)] == ["An assertion supersedes another about the same subject and the same kind."]
    other_subject = same.replace(":new a adprov:Assertion ; adprov:assertedAbout :d", ":new a adprov:Assertion ; adprov:assertedAbout :e")
    assert len(check_assertions(other_subject)) == 1


def test_a_claim_placed_in_a_code_list_of_another_kind_is_rejected_not_superseded():
    # a StatusField claim whose value proves to be a purpose of issue (the note on TitleblockFieldScheme, review of #443):
    # superseding it with a PurposeOfIssueField assertion is reported; rejecting it, with the new assertion beside it, conforms
    beside = """@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .
:claim a adprov:Assertion ; adprov:assertedAbout :r1 ; adprov:hasAssertionKind admeta:StatusField ;
    adprov:hasAcceptance adprov:Rejected .
:placed a adprov:Assertion ; adprov:assertedAbout :r1 ; adprov:hasAssertionKind admeta:PurposeOfIssueField ;
    adprov:hasValueEntity :CoordinationIssue ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .
"""
    assert check_assertions(beside) == []
    superseding = beside.replace("adprov:acceptedBy :reviewer .", "adprov:acceptedBy :reviewer ; adprov:supersedes :claim .")
    assert [r["message"] for r in check_assertions(superseding)] == [
        "An assertion supersedes another about the same subject and the same kind."]


def test_an_assertion_does_not_supersede_itself_through_a_chain():
    chain = """:a a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :k .
:b a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :k ; adprov:supersedes :a .
:c a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :k ; adprov:supersedes :b .
"""
    assert check_assertions(chain) == []
    cycle = chain + ":a adprov:supersedes :c .\n"
    message = "An assertion does not supersede itself, directly or through other assertions."
    assert sorted((r["focus"].rsplit("#", 1)[-1], r["message"]) for r in check_assertions(cycle)) == [
        ("a", message), ("b", message), ("c", message)]
    assert [r["message"] for r in check_assertions(chain + ":a adprov:supersedes :a .\n")] == [message]


# --- one acceptance status and at most one outcome, each from its published list (#220) ------------------------------
STATUS = "An acceptance status is Pending, Accepted or Rejected."
OUTCOME = "An outcome is Empty, Illegible, NotPrinted, NotFound, Failed, Inconclusive or NotAttempted."


def test_an_assertion_accepted_and_rejected_is_reported_even_with_an_agent():
    both = (':a a adprov:Assertion ; adprov:hasLiteralValue "Ground Floor Plan" ;'
            " adprov:hasAcceptance adprov:Accepted , adprov:Rejected ; adprov:acceptedBy :reviewer .\n")
    assert messages_of(both) == ["An assertion has at most one acceptance status."]


def test_an_assertion_with_two_outcomes_is_reported():
    assert messages_of(":a a adprov:Assertion ; adprov:hasOutcome adprov:NotPrinted , adprov:Illegible .\n") == [
        "An assertion has at most one outcome."]


def test_a_status_or_an_outcome_outside_its_list_is_reported():
    assert messages_of(":a a adprov:Assertion ; adprov:hasAcceptance :Acceptted .\n") == [STATUS]
    assert messages_of(':a a adprov:Assertion ; adprov:hasAcceptance "Accepted" .\n') == [STATUS]
    assert messages_of(":a a adprov:Assertion ; adprov:hasAcceptance adprov:NotPrinted .\n") == [STATUS]  # an outcome
    assert messages_of(":a a adprov:Assertion ; adprov:hasOutcome :NotPrnted .\n") == [OUTCOME]
    assert messages_of(':a a adprov:Assertion ; adprov:hasOutcome "NotPrinted" .\n') == [OUTCOME]
    assert messages_of(":a a adprov:Assertion ; adprov:hasOutcome adprov:Rejected .\n") == [OUTCOME]  # a status


def test_each_allowed_status_and_outcome_conforms():
    for status in ("Pending", "Rejected"):
        assert check_assertions(f':a a adprov:Assertion ; adprov:hasLiteralValue "X" ; adprov:hasAcceptance adprov:{status} .\n') == []
    accepted = ':a a adprov:Assertion ; adprov:hasLiteralValue "X" ; adprov:hasAcceptance adprov:Accepted'
    assert check_assertions(accepted + " ; adprov:acceptedBy :reviewer .\n") == []
    assert messages_of(accepted + " .\n") == ["An accepted assertion has an acceptedBy."]
    for outcome in ("Empty", "Illegible", "NotPrinted", "NotFound", "Failed", "Inconclusive", "NotAttempted"):
        # a NotAttempted assertion's step names the assertion it depended on (below)
        step = " ; adprov:hasInferenceMeta :s .\n:s <http://www.w3.org/ns/prov#used> :b .\n:b a adprov:Assertion" if outcome == "NotAttempted" else ""
        assert check_assertions(f":a a adprov:Assertion ; adprov:hasOutcome adprov:{outcome} ; adprov:hasAcceptance adprov:Pending{step} .\n") == []


# --- a NotAttempted assertion names the assertion it depended on (#353): a warning ---------------------------------------
NOT_ATTEMPTED = "A NotAttempted assertion's step records the assertion it depended on (prov:used)."


@pytest.mark.parametrize("step", [
    ":s prov:used :drawingNumber , :config .\n",
    ":s adprov:inferredFrom :drawingNumber .\n",  # its sub-property
])
def test_a_not_attempted_assertion_whose_step_used_another_assertion_conforms(step):
    body = (":layoutNumber a adprov:Assertion ; adprov:hasOutcome adprov:NotAttempted ; adprov:hasInferenceMeta :s .\n"
            ':drawingNumber a adprov:Assertion ; adprov:hasLiteralValue "A101" .\n:config a adprov:Configuration ; adprov:configurationContent "{}" .\n' + step)
    assert check_assertions(PROV + body) == []


@pytest.mark.parametrize("body", [
    ":a a adprov:Assertion ; adprov:hasOutcome adprov:NotAttempted .\n",  # no step
    # a step that used only its configuration: a value left out by design reads like this, and gets no assertion
    ":a a adprov:Assertion ; adprov:hasOutcome adprov:NotAttempted ; adprov:hasInferenceMeta :s .\n"
    ':s prov:used :config .\n:config a adprov:Configuration ; adprov:configurationContent "{}" .\n',
    ":a a adprov:Assertion ; adprov:hasOutcome adprov:NotAttempted ; adprov:hasInferenceMeta :s .\n:s prov:used :a .\n",  # itself
])
def test_a_not_attempted_assertion_that_names_no_assertion_it_depended_on_is_a_warning(body):
    assert [(r["severity"], r["message"]) for r in check_assertions(PROV + body)] == [("Warning", NOT_ATTEMPTED)]


def test_different_assertions_about_one_field_may_disagree():
    # disagreement or history is kept as separate assertions, each with its own current status
    two = """:a1 a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :k ; adprov:hasLiteralValue "Plan" ;
    adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .
:a2 a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :k ; adprov:hasOutcome adprov:Illegible ;
    adprov:hasAcceptance adprov:Rejected .
:a3 a adprov:Assertion ; adprov:assertedAbout :d ; adprov:hasAssertionKind :k ; adprov:hasOutcome adprov:NotPrinted .
"""
    assert check_assertions(two) == []


def test_the_cli_reports_the_cases_of_the_issue(tmp_path, capsys):
    data = tmp_path / "assertion-cases.ttl"
    data.write_text(PREFIXES + APROV + """
:bothStatuses a adprov:Assertion ; adprov:assertedAbout :drawing ; adprov:hasLiteralValue "Ground Floor Plan" ;
    adprov:hasAcceptance adprov:Accepted , adprov:Rejected ; adprov:acceptedBy :reviewer .
:bothOutcomes a adprov:Assertion ; adprov:hasOutcome adprov:NotPrinted , adprov:Illegible .
:unknownStatus a adprov:Assertion ; adprov:hasAcceptance :Acceptted .
:unknownOutcome a adprov:Assertion ; adprov:hasOutcome :NotPrnted .
""", encoding="utf-8")
    assert vd.main([str(data)]) == 1
    out = capsys.readouterr().out
    for name in ("bothStatuses", "bothOutcomes", "unknownStatus", "unknownOutcome"):
        assert f"[Violation] https://ex.org/d#{name}:" in out
    assert "4 result(s), 4 violation(s)" in out


# --- the value of a type assertion is a class of the suite (#377) -----------------------------------------------------
# The field kind that promotes to rdf:type, DetectedType, is declared by adiro_provenance (#382); the test graphs do not
# repeat it, since the data may not state anything about a term of the suite (#420). The shape finds a type assertion by
# its mapping to rdf:type, not by the kind's name.
TYPE_PREFIXES = """@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
"""
TYPE_FIELD = TYPE_PREFIXES + "adprov:DetectedType a adprov:AssertionKind ; adprov:mapsToProperty rdf:type .\n"
NOT_A_CLASS = "The value of a type assertion is a class declared in the current ADIRO modules: {} is not."
A_LITERAL = "The value of a type assertion is a class, recorded with hasValueEntity, not a literal: {} is a literal."
DEPRECATED = "The value of a type assertion, {}, is a deprecated class: use {}."


def type_assertion(value, node=":t", extra=""):
    return TYPE_PREFIXES + f"{node} a adprov:Assertion ; adprov:assertedAbout :det42 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity {value} {extra}.\n"


def test_a_type_assertion_whose_value_is_a_class_of_the_suite_conforms():
    assert check_assertions(type_assertion("adsym:ReferenceSymbol")) == []
    assert check_assertions(type_assertion("admeta:Titleblock")) == []


@pytest.mark.parametrize("value, iri", [
    ("adsym:ReferenceSymbl", "https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbl"),  # misspelt
    ("adprov:Accepted", "https://w3id.org/adiro/adiro_provenance#Accepted"),  # an individual of the suite
    (":det7", "https://ex.org/d#det7"),  # an individual of the data
    ("owl:Thing", "http://www.w3.org/2002/07/owl#Thing"),  # a reserved IRI (condition 2 of #348)
    # a class of a module that has left src/: reported, and docs/migrating-from-aec.md moves the data
    ("<https://w3id.org/adiro/adiro_common_symbols#ReferenceSymbol>", "https://w3id.org/adiro/adiro_common_symbols#ReferenceSymbol"),
])
def test_a_type_assertion_whose_value_is_not_a_class_of_the_suite_is_reported(value, iri):
    results = check_assertions(type_assertion(value))
    assert [(r["severity"], r["message"]) for r in results] == [("Violation", NOT_A_CLASS.format(iri))]


def test_a_class_the_data_declares_outside_the_suite_is_not_a_class_of_the_suite():
    own = type_assertion(":MyThing") + ":MyThing a owl:Class .\n"
    assert [r["message"] for r in check_assertions(own)] == [NOT_A_CLASS.format("https://ex.org/d#MyThing")]


@pytest.mark.parametrize("value, iri", [
    ("adsym:ReferenceSymbl", "https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbl"),  # a misspelt class
    ("adprov:Accepted", "https://w3id.org/adiro/adiro_provenance#Accepted"),  # an individual of the suite
])
def test_the_data_cannot_declare_a_class_of_the_suite(value, iri):
    # data exported from a store that also holds an older copy of the ontology declares classes of its own
    declared = type_assertion(value) + f"{value} a owl:Class .\n"
    assert [r["message"] for r in check_assertions(declared)] == [
        NOT_A_CLASS.format(iri), f"{vd.LEFT_OUT}: 1 statement, with rdf:type."]


def test_a_type_assertion_with_a_literal_value_is_reported():
    literal = TYPE_PREFIXES + ':t a adprov:Assertion ; adprov:assertedAbout :det42 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasLiteralValue "ReferenceSymbol" .\n'
    results = check_assertions(literal)
    assert [(r["severity"], r["message"]) for r in results] == [("Violation", A_LITERAL.format("ReferenceSymbol"))]


def test_a_rejected_type_assertion_is_not_checked():
    # a reviewer rejects a misspelt guess and records the corrected one, which supersedes it
    data = (type_assertion("adsym:ReferenceSymbl", ":bad", "; adprov:hasAcceptance adprov:Rejected ")
            + ":good a adprov:Assertion ; adprov:assertedAbout :det42 ; adprov:hasAssertionKind adprov:DetectedType ;"
            " adprov:hasValueEntity adsym:ReferenceSymbol ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer ;"
            " adprov:supersedes :bad .\n")
    assert check_assertions(data) == []
    literal = TYPE_PREFIXES + ':t a adprov:Assertion ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasLiteralValue "x" ; adprov:hasAcceptance adprov:Rejected .\n'
    assert check_assertions(literal) == []


def test_a_pending_type_assertion_with_a_bad_value_is_reported():
    data = type_assertion("adsym:ReferenceSymbl", extra="; adprov:hasAcceptance adprov:Pending ")
    assert [r["message"] for r in check_assertions(data)] == [NOT_A_CLASS.format("https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbl")]


def test_a_deprecated_class_as_the_value_is_a_warning_naming_its_replacement():
    results = check_assertions(type_assertion("admeta:DrawingIdentifierMention"))
    assert [(r["severity"], r["message"]) for r in results] == [("Warning", DEPRECATED.format(
        "https://w3id.org/adiro/adiro_drawing_metadata#DrawingIdentifierMention",
        "https://w3id.org/adiro/adiro_drawing_symbology#DrawingIdentifierMention"))]


def test_only_an_assertion_promoted_to_rdf_type_is_checked():
    # a field kind promoted to another property may take an individual as its value
    other = ":k a adprov:AssertionKind ; adprov:mapsToProperty admeta:assertsClient .\n:a a adprov:Assertion ; adprov:hasAssertionKind :k ; adprov:hasValueEntity :acme .\n"
    assert check_assertions(other) == []


@pytest.mark.parametrize("assertion, kind_property, mapping", [
    ("adprov:Assertion", "adprov:hasAssertionKind", "adprov:mapsToProperty"),  # the names since #390
    ("adprov:FieldAssertion", "adprov:assertsFieldKind", "adprov:mapsToFieldProperty"),  # the names before it
    ("adprov:Assertion", "adprov:hasAssertionKind", "adprov:mapsToFieldProperty"),  # a kind declared before the rename
    ("adprov:FieldAssertion", "adprov:assertsFieldKind", "adprov:mapsToProperty"),
])
def test_the_type_rule_reads_the_old_and_the_new_names_of_the_rename(assertion, kind_property, mapping):
    # During the rename of #390 the rule finds a type assertion by either mapping (#395, point 5): without inference, the
    # sub-property mapsToFieldProperty of mapsToProperty is read only because the shape names both.
    data = (f":k a adprov:AssertionKind ; {mapping} rdf:type .\n"
            f":t a {assertion} ; adprov:assertedAbout :det42 ; {kind_property} :k ; adprov:hasValueEntity adsym:ReferenceSymbl .\n"
            ":ok a adprov:Assertion ; adprov:assertedAbout :det43 ; adprov:hasAssertionKind :k ; adprov:hasValueEntity adsym:ReferenceSymbol .\n")
    body = "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .\n" + data
    assert [r["message"] for r in check_assertions(body)] == [NOT_A_CLASS.format("https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbl")]


def test_a_field_kind_declared_in_the_modules_is_found(monkeypatch):
    # once #382 declares DetectedType in src/, the data does not repeat it: the shape must see the modules' mapping, which
    # pyshacl's ont_graph drops (it carries only RDFS and OWL axioms), so validate_data.py merges the modules into the data
    load = vd.load_ontology
    monkeypatch.setattr(vd, "load_ontology", lambda root=ROOT, checks=None: load(root, checks).parse(data=APROV + TYPE_FIELD, format="turtle"))
    data = ":t a adprov:Assertion ; adprov:assertedAbout :det42 ; adprov:hasAssertionKind adprov:DetectedType ; adprov:hasValueEntity adsym:ReferenceSymbl .\n"
    assert [r["message"] for r in check_assertions(data)] == [NOT_A_CLASS.format("https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbl")]


def test_without_the_modules_every_type_assertion_is_reported():
    # why the modules must be loaded with the data (docs/contribute/data-validation.md): no class is declared without them
    from pyshacl import validate as shacl_validate
    # only the kind's mapping is given (as adiro_provenance would give it), so the assertion is read as a type assertion
    data = Graph().parse(data=PREFIXES + APROV + TYPE_FIELD + type_assertion("adsym:ReferenceSymbol"), format="turtle")
    conforms, _, text = shacl_validate(data, shacl_graph=vd.load_shapes(ROOT), inference="none")
    assert not conforms
    assert NOT_A_CLASS.format("https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbol") in text


# --- the data may not state anything about a term of the suite (#420) ---------------------------------------------------
# Each statement below, about a term of the suite, changes a result once merged with the modules: `before` runs the checks
# with nothing left out of the data (the filter of #377 left out only owl:Class declarations, which none of these makes),
# `after` runs them as validate_data.py does. After, the statement changes nothing and is reported as left out.
SUITE = TYPE_PREFIXES + """@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
"""
AUTHOR = "A drawing has at least one recorded author."


def before_and_after(body, monkeypatch, checks=None):
    """(the results with nothing left out, the results of validate_data.py without the left-out reports, those reports)."""
    def run():
        data = Graph().parse(data=PREFIXES + APROV + SUITE + body, format="turtle")
        return [(r["severity"], r["message"]) for r in vd.validate(data, ROOT, checks=checks)]
    after = run()
    with monkeypatch.context() as m:
        m.setattr(vd, "without_suite_statements", lambda data: (data, []))
        before = run()
    left_out = [r for r in after if r[1].startswith(vd.LEFT_OUT)]
    return before, [r for r in after if r not in left_out], left_out


def test_a_field_kind_the_data_maps_to_another_property_is_not_read(monkeypatch):
    # a title-block field kind mapped to rdf:type by the data would make its assertion a type assertion, with :acme as a class
    data = ("admeta:DrawingTitleField adprov:mapsToProperty rdf:type .\n"
            ":a a adprov:Assertion ; adprov:assertedAbout :d1 ; adprov:hasAssertionKind admeta:DrawingTitleField ; adprov:hasValueEntity :acme .\n")
    before, after, left_out = before_and_after(data, monkeypatch)
    assert before == [("Violation", NOT_A_CLASS.format("https://ex.org/d#acme"))]
    assert after == []
    assert left_out == [("Warning", f"{vd.LEFT_OUT}: 1 statement, with adprov:mapsToProperty.")]


SUPERCLASS = "admeta:Titleblock rdfs:subClassOf adsym:InlineLayoutDrawingReference .\n:tb a admeta:Titleblock .\n"
ONE_MENTION = "An inline layout and drawing reference contains exactly one drawing identifier mention."


def test_a_superclass_the_data_gives_a_class_of_the_suite_is_not_read(monkeypatch):
    # a title block made an inline reference by the data would be checked for drawing and layout identifiers
    before, after, left_out = before_and_after(SUPERCLASS, monkeypatch)
    assert ("Violation", ONE_MENTION) in before
    assert after == []
    assert [m for _, m in left_out] == [f"{vd.LEFT_OUT}: 1 statement, with rdfs:subClassOf."]


@pytest.mark.parametrize("checks", ["1.0.0", "2.0.0"])
def test_a_pinned_release_up_to_2_0_0_keeps_the_filter_it_was_released_with(monkeypatch, checks):
    # a pinned release keeps giving its released results: 1.0.0 and 2.0.0 leave out only the owl:Class declarations of
    # ADIRO IRIs, so the superclass the data gives is read, as it was, and nothing is reported as left out
    before, after, left_out = before_and_after(SUPERCLASS, monkeypatch, checks)
    assert after == before and left_out == []
    if checks == "2.0.0":  # 1.0.0 has no shape on inline references
        assert ("Violation", ONE_MENTION) in after
    declared = Graph().parse(data=PREFIXES + "@prefix owl: <http://www.w3.org/2002/07/owl#> .\n"
                             "adsym:Misspelt a owl:Class .\n", format="turtle")
    assert len(vd.without_adiro_class_declarations(declared)[0]) == 0


def test_which_filter_a_release_uses_is_decided_by_comparing_versions():
    # every release after 2.0.0 leaves out every statement about an ADIRO IRI, with no list of versions to keep up to date
    assert vd.leaves_out_every_suite_statement(None)
    for version in ("2.0.1", "2.1.0", "2.10.0", "3.0.0", "10.0.0"):
        assert vd.leaves_out_every_suite_statement(version), version
    for version in ("1.0.0", "1.9.9", "2.0.0"):
        assert not vd.leaves_out_every_suite_statement(version), version


def test_a_release_after_2_0_0_uses_the_new_filter(tmp_path, monkeypatch):
    # a release of the checks after 2.0.0, simulated as a copy of 2.0.0 under a later version number
    import shutil
    root = tmp_path / "repo"
    shutil.copytree(ROOT / vd.CHECKS_DIR / "2.0.0", root / vd.CHECKS_DIR / "3.0.0")
    shutil.copytree(ROOT / "versions", root / "versions", ignore=shutil.ignore_patterns("checks"), dirs_exist_ok=True)
    data = Graph().parse(data=PREFIXES + "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n" + SUPERCLASS,
                         format="turtle")
    results = vd.validate(data, root, checks="3.0.0")
    assert [(r["severity"], r["message"]) for r in results] == [
        ("Warning", f"{vd.LEFT_OUT}: 1 statement, with rdfs:subClassOf.")]


def test_the_data_cannot_deprecate_a_term_of_the_suite(monkeypatch):
    data = ("adsym:ReferenceSymbol owl:deprecated true ; dcterms:isReplacedBy adsym:StandaloneDrawingReference .\n"
            + type_assertion("adsym:ReferenceSymbol"))
    before, after, left_out = before_and_after(data, monkeypatch)
    assert before == [("Warning", DEPRECATED.format("https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbol",
                                                    "https://w3id.org/adiro/adiro_drawing_symbology#StandaloneDrawingReference"))]
    assert after == []
    # two statements about one term are one warning that names both predicates
    assert left_out == [("Warning", f"{vd.LEFT_OUT}: 2 statements, with dcterms:isReplacedBy, owl:deprecated.")]


def test_the_data_cannot_name_another_replacement_of_a_deprecated_term(monkeypatch):
    # the module records the replacement; the data's would be a second one, named in a second warning
    data = "admeta:DrawingIdentifierMention dcterms:isReplacedBy adsym:ReferenceSymbol .\n" + type_assertion("admeta:DrawingIdentifierMention")
    module = ("Warning", DEPRECATED.format("https://w3id.org/adiro/adiro_drawing_metadata#DrawingIdentifierMention",
                                           "https://w3id.org/adiro/adiro_drawing_symbology#DrawingIdentifierMention"))
    before, after, left_out = before_and_after(data, monkeypatch)
    assert module in before and len(before) == 2
    assert after == [module]
    assert left_out == [("Warning", f"{vd.LEFT_OUT}: 1 statement, with dcterms:isReplacedBy.")]


def test_an_iri_the_data_mints_under_the_suite_namespace_is_left_out_too(monkeypatch):
    # the namespace belongs to the suite: a drawing given an IRI under it is not checked, and is reported as left out
    data = "<https://w3id.org/adiro/my-project#d1> a admeta:DrawingSheet .\n"
    before, after, left_out = before_and_after(data, monkeypatch)
    assert before == [("Warning", AUTHOR)]
    assert after == []
    assert left_out == [("Warning", f"{vd.LEFT_OUT}: 1 statement, with rdf:type.")]
    # data that passed can fail: the layouts of a drawing named under the namespace are gone, so a layout target of it is
    # no longer a layout of the drawing the reference names
    edges = """:ref a adsym:InlineLayoutDrawingReference ; admeta:contains :dn , :l3 ; adsym:referencesLayout :S601-3 .
:dn a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet <https://w3id.org/adiro/my-project#S601> .
:l3 a adsym:LayoutIdentifierMention . <https://w3id.org/adiro/my-project#S601> admeta:hasLayout :S601-3 .
"""
    before, after, _ = before_and_after(edges, monkeypatch)
    assert [m for s, m in before if s == "Violation"] == []
    assert [m for s, m in after if s == "Violation"] == [WRONG_DRAWING_EDGE]


def test_an_iri_outside_the_suite_namespace_is_kept():
    # only IRIs under https://w3id.org/adiro/ (with its slash) belong to the suite; a term of the suite as an object is data
    # only https:// is the suite's namespace: an http://w3id.org/adiro/ IRI is the data's and is kept
    for subject in ("<https://w3id.org/adiro-data/d1>", "<https://w3id.org/adirox/d1>", ":d1", "[]",
                    "<http://w3id.org/adiro/my-project#d1>"):
        assert [(r["severity"], r["message"]) for r in check(f"{subject} a admeta:DrawingSheet .\n")] == [("Warning", AUTHOR)]


def test_the_repository_data_fixtures_mint_no_iri_under_the_suite_namespace():
    # the data the repository ships follows its own rule: nothing of it would be left out of the data checks
    for fixture in sorted((ROOT / "tests" / "fixtures" / "reasoning").glob("*.ttl")):
        assert vd.without_suite_statements(Graph().parse(str(fixture), format="turtle"))[1] == [], fixture.name


def test_a_triple_left_out_is_reported_on_its_subject_with_its_predicate_and_never_fails_a_run(tmp_path, capsys):
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + SUITE + "admeta:Titleblock rdfs:subClassOf adsym:InlineLayoutDrawingReference .\n"
                    ":tb a admeta:Titleblock .\n", encoding="utf-8")
    graph = Graph().parse(str(data), format="turtle")
    [result] = vd.validate(graph, ROOT)
    assert result == {"severity": "Warning", "focus": "https://w3id.org/adiro/adiro_drawing_metadata#Titleblock",
                      "path": "", "shape": "", "value": "", "component": "",
                      "message": f"{vd.LEFT_OUT}: 1 statement, with rdfs:subClassOf."}
    assert vd.main([str(data)]) == 0
    out = capsys.readouterr().out
    assert f"[Warning] https://w3id.org/adiro/adiro_drawing_metadata#Titleblock: {vd.LEFT_OUT}" in out
    assert "1 triple(s) of the data about 1 subject(s) under the suite's namespace (https://w3id.org/adiro/) were left out" in out


def test_what_is_left_out_is_one_warning_per_subject_listing_every_predicate(tmp_path, capsys):
    # data copied from a store that holds the ontology says many things of each term: one warning per term, not per triple
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + SUITE + """admeta:Titleblock rdfs:subClassOf adsym:InlineLayoutDrawingReference ;
    rdfs:label "Titleblock" ; rdfs:comment "one" , "two" ; <https://ex.org/vocab#note> "x" .
adsym:ReferenceSymbol owl:deprecated true .
""", encoding="utf-8")
    results = vd.validate(Graph().parse(str(data), format="turtle"), ROOT)
    assert results == [
        {"severity": "Warning", "focus": "https://w3id.org/adiro/adiro_drawing_metadata#Titleblock", "path": "", "shape": "",
         "value": "", "component": "", "message": f"{vd.LEFT_OUT}: 5 statements, with <https://ex.org/vocab#note>, rdfs:comment, rdfs:label, rdfs:subClassOf."},
        {"severity": "Warning", "focus": "https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbol", "path": "", "shape": "",
         "value": "", "component": "", "message": f"{vd.LEFT_OUT}: 1 statement, with owl:deprecated."},
    ]
    assert vd.main([str(data)]) == 0
    out = capsys.readouterr().out
    assert ("6 triple(s) of the data about 2 subject(s) under the suite's namespace (https://w3id.org/adiro/) were left out"
            " before the checks ran (warnings above).") in out
    assert "2 result(s), 0 violation(s)" in out


def messages_of(body):
    return [r["message"] for r in check_assertions(body)]


# --- a file records where it came from, itself or through the file it was derived from (#229) ---------------------------
PROV = "@prefix prov: <http://www.w3.org/ns/prov#> .\n@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"
NO_SOURCE = "A file records where it was obtained from (sourceLocation), or was derived from a file that does."


def check_files(body, public_hosts=None):
    return vd.validate(Graph().parse(data=PREFIXES + APROV + PROV + body, format="turtle"), ROOT, public_hosts)


def test_a_file_with_a_source_conforms():
    assert check_files(':f a adprov:DrawingFile ; adprov:sourceLocation "https://tile.loc.gov/a.tif"^^xsd:anyURI .\n') == []


def test_a_file_with_no_source_is_a_warning():
    results = check_files(":f a adprov:DrawingFile .\n")
    assert [(r["severity"], r["message"]) for r in results] == [("Warning", NO_SOURCE)]


def test_a_derived_file_finds_its_source_through_the_files_it_was_made_from():
    chain = """:png a adprov:DrawingFile ; prov:wasDerivedFrom :pdf .
:pdf a adprov:DrawingFile ; prov:wasDerivedFrom :original .
:original a adprov:DrawingFile ; adprov:sourceLocation "https://example.org/set.pdf"^^xsd:anyURI .
"""
    assert check_files(chain) == []
    no_origin = chain.replace(' ; adprov:sourceLocation "https://example.org/set.pdf"^^xsd:anyURI', "")
    assert sorted(r["focus"].rsplit("#", 1)[-1] for r in check_files(no_origin)) == ["original", "pdf", "png"]


# --- a public release names only addresses on a public host (#229) -------------------------------------------------------
NOT_PUBLIC = "is not on the allowlist."
HOSTS = ["loc.gov", "nomic-public-data.com"]


def released(body):
    return [r for r in check_files(body, HOSTS) if r["severity"] == "Violation"]


def test_addresses_on_a_public_host_or_its_subdomains_conform_in_a_release():
    public = """:f a adprov:DrawingFile ; adprov:sourceLocation "https://tile.loc.gov/storage-services/a.tif"^^xsd:anyURI ;
    adprov:sourcePage "https://www.loc.gov/item/x/"^^xsd:anyURI ;
    adprov:storageLocation "https://NOMIC-PUBLIC-DATA.com/set.pdf"^^xsd:anyURI .
"""
    assert released(public) == []


def test_an_address_off_the_allowlist_is_a_violation_in_a_release():
    internal = """:f a adprov:DrawingFile ; adprov:sourceLocation "https://tile.loc.gov/a.tif"^^xsd:anyURI ;
    adprov:storageLocation "https://intranet.example.com/sites/data/a.tif"^^xsd:anyURI .
"""
    results = released(internal)
    assert [(r["path"].rsplit("#", 1)[-1], r["message"].endswith(NOT_PUBLIC)) for r in results] == [("storageLocation", True)]


def test_a_look_alike_host_a_user_part_or_a_file_path_is_not_public():
    for address in ("https://evil-loc.gov/a.tif", "https://loc.gov.example.com/a.tif", "https://loc.gov@intranet.example.com/a.tif",
                    "file:///C:/data/a.tif", "C:/data/a.tif", "/mnt/share/loc.gov"):
        body = f':f a adprov:DrawingFile ; adprov:sourceLocation "{address}"^^xsd:anyURI .\n'
        assert len(released(body)) == 1, address


def test_a_backslash_a_space_or_a_line_break_never_passes_as_a_public_host():
    # A URL parser reads a backslash as a slash, so the real host of the first two is intranet.example.com
    for address in (r"https://intranet.example.com\\.loc.gov/a.tif", r"https://intranet\\@loc.gov/a.tif",
                    r"https://intranet.example.com/a\n.loc.gov", "https://intranet.example.com .loc.gov/a.tif",
                    r"https://loc.gov/a.tif\n"):
        body = f':f a adprov:DrawingFile ; adprov:sourceLocation "{address}"^^xsd:anyURI .\n'
        assert len(released(body)) == 1, address
    ok = ':f a adprov:DrawingFile ; adprov:sourceLocation "https://user@tile.loc.gov:443/a%20b.tif?x=1#p"^^xsd:anyURI .\n'
    assert released(ok) == []


def test_the_data_cannot_extend_the_allowlist():
    smuggled = """@prefix dvr: <https://w3id.org/adiro/data-validation/release#> .
[] a dvr:PublicHost ; dvr:host "example.com" .
:f a adprov:DrawingFile ; adprov:sourceLocation "https://intranet.example.com/a.tif"^^xsd:anyURI .
"""
    assert len(released(smuggled)) == 1


def test_an_acceptance_policy_off_the_allowlist_is_a_violation_in_a_release():
    policy = ':a a adprov:Assertion ; adprov:acceptedUnder "https://intranet.example.com/policies/v3"^^xsd:anyURI .\n'
    results = released(policy)
    assert [(r["focus"].rsplit("#", 1)[-1], r["path"].rsplit("#", 1)[-1]) for r in results] == [("a", "acceptedUnder")]
    assert released(policy.replace("intranet.example.com", "tile.loc.gov")) == []


def test_the_release_rule_runs_only_for_a_release():
    internal = ':f a adprov:DrawingFile ; adprov:sourceLocation "https://intranet.example.com/a.tif"^^xsd:anyURI .\n'
    assert check_files(internal) == []  # the organisation's own data may name its own storage
    assert len(released(internal)) == 1


def test_the_cli_reads_the_allowlist_file(tmp_path, capsys):
    hosts = tmp_path / "hosts.txt"
    hosts.write_text("# public hosts\nloc.gov  # the Library of Congress\n\n", encoding="utf-8")
    assert vd.read_public_hosts(hosts) == ["loc.gov"]
    data = tmp_path / "files.ttl"
    data.write_text(PREFIXES + APROV + PROV + """:ok a adprov:DrawingFile ; adprov:sourceLocation "https://tile.loc.gov/a.tif"^^xsd:anyURI .
:leak a adprov:DrawingFile ; adprov:sourceLocation "https://intranet.example.com/a.tif"^^xsd:anyURI .
""", encoding="utf-8")
    assert vd.main([str(data)]) == 0
    assert vd.main(["--public-hosts", str(hosts), str(data)]) == 1
    out = capsys.readouterr().out
    assert "[Violation] https://ex.org/d#leak:" in out and "d#ok:" not in out
    assert "1 result(s), 1 violation(s)" in out
    assert vd.main(["--public-hosts"]) == 2


# --- a configuration of a step: exactly one content, as a string (#237) ---------------------------------------------------
def test_a_configuration_with_one_content_conforms():
    assert check_assertions(':c a adprov:Configuration ; adprov:configurationContent "Read the title block." .\n') == []


@pytest.mark.parametrize("body", [
    ":c a adprov:Configuration .\n",
    ':c a adprov:Configuration ; adprov:configurationContent "Read the title block." , "Read every field." .\n',
    ":c a adprov:Configuration ; adprov:configurationContent 300 .\n",
])
def test_a_configuration_with_no_content_two_contents_or_a_number_is_reported(body):
    assert [r["message"] for r in check_assertions(body)] == [
        "A configuration has exactly one configurationContent, as a string."]


# --- a text reading: one thing read, its text or one outcome (#238) -----------------------------------------------------
TEXT_OR_OUTCOME = "A reading has a text or an outcome, never both and never neither."


@pytest.mark.parametrize("body", [
    ':r a adprov:TextReading ; adprov:isReadingOf :titleblock ; adprov:readText "GROUND FLOOR PLAN" .\n',
    ':r a adprov:TextReading ; adprov:isReadingOf :page ; adprov:readText "Erdgeschoss"@de .\n',
    ":r a adprov:TextReading ; adprov:isReadingOf :titleblock ; adprov:hasReadingOutcome adprov:Empty .\n",
    ':r a adprov:TextReading ; adprov:isReadingOf :page ; adprov:hasReadingOutcome adprov:Failed ; adprov:errorMessage "timeout" .\n',
])
def test_a_reading_with_a_text_or_an_outcome_conforms(body):
    assert check_assertions(body) == []


@pytest.mark.parametrize("body, message", [
    (":r a adprov:TextReading ; adprov:isReadingOf :page .\n", TEXT_OR_OUTCOME),
    (':r a adprov:TextReading ; adprov:isReadingOf :page ; adprov:readText "A" ; adprov:hasReadingOutcome adprov:Empty .\n',
     TEXT_OR_OUTCOME),
    (':r a adprov:TextReading ; adprov:readText "A" .\n', "A reading reads exactly one region or page."),
    (':r a adprov:TextReading ; adprov:isReadingOf :page , :titleblock ; adprov:readText "A" .\n',
     "A reading reads exactly one region or page."),
    (':r a adprov:TextReading ; adprov:isReadingOf :page ; adprov:readText "A" , "B" .\n',
     "A reading has at most one text, a string with or without a language tag."),
    (":r a adprov:TextReading ; adprov:isReadingOf :page ; adprov:readText 42 .\n",
     "A reading has at most one text, a string with or without a language tag."),
    (":r a adprov:TextReading ; adprov:isReadingOf :page ; adprov:hasReadingOutcome adprov:NotPrinted .\n",
     "A reading has at most one outcome: Empty, Illegible or Failed."),
    # the outcomes of a field assertion only (#352, #353): the OWL range of hasReadingOutcome is the whole list
    (":r a adprov:TextReading ; adprov:isReadingOf :page ; adprov:hasReadingOutcome adprov:Inconclusive .\n",
     "A reading has at most one outcome: Empty, Illegible or Failed."),
    (":r a adprov:TextReading ; adprov:isReadingOf :page ; adprov:hasReadingOutcome adprov:NotAttempted .\n",
     "A reading has at most one outcome: Empty, Illegible or Failed."),
])
def test_a_malformed_reading_is_reported(body, message):
    assert [r["message"] for r in check_assertions(body)] == [message]


# --- the frames a model saw: one resolution, one region, one frame per kept image (#239) ----------------------------------
GEOM = "@prefix adgeom: <https://w3id.org/adiro/adiro_geometry#> .\n@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"


def check_frames(body):
    graph = Graph().parse(data=PREFIXES + APROV + PROV + GEOM + body, format="turtle")
    return sorted({r["message"] for r in vd.validate(graph, ROOT)})  # a value can break two rules of one message


def test_a_pixel_frame_with_its_resolution_and_a_crop_of_one_region_conform():
    body = """:f300 a adgeom:CoordinateFrame ; adgeom:unit "px" ; adgeom:resolutionDpi 300 .
:small a adgeom:CoordinateFrame ; adgeom:unit "px" ; adgeom:resolutionDpi 42.35 .
:crop a adgeom:CoordinateFrame ; adgeom:unit "px" ; adgeom:resolutionDpi 300.0 ; adgeom:coversRegion :box .
:box a adgeom:BoundingBox .
:image a adprov:DrawingFile ; adgeom:imageOf :crop ; prov:wasDerivedFrom :pdf .
:pdf a adprov:DrawingFile ; adprov:sourceLocation "https://tile.loc.gov/a.pdf"^^xsd:anyURI .
:pt a adgeom:CoordinateFrame ; adgeom:unit "pt" .
"""
    assert check_frames(body) == []


@pytest.mark.parametrize("body, message", [
    (':f a adgeom:CoordinateFrame ; adgeom:unit "px" .\n', "A pixel frame (unit px) has a resolutionDpi."),
    (':f a adgeom:CoordinateFrame ; adgeom:resolutionDpi 300.0 , 150.0 .\n', "A frame has at most one resolutionDpi, a positive number (300 or 42.35)."),
    (':f a adgeom:CoordinateFrame ; adgeom:resolutionDpi 0.0 .\n', "A frame has at most one resolutionDpi, a positive number (300 or 42.35)."),
    (':f a adgeom:CoordinateFrame ; adgeom:resolutionDpi "300" .\n', "A frame has at most one resolutionDpi, a positive number (300 or 42.35)."),
    (":f a adgeom:CoordinateFrame ; adgeom:coversRegion :a , :b .\n:a a adgeom:BoundingBox . :b a adgeom:BoundingBox .\n",
     "A frame covers at most one region, a BoundingBox."),
    (':i a adprov:DrawingFile ; adgeom:imageOf :f , :g ; adprov:sourceLocation "https://tile.loc.gov/a.png"^^xsd:anyURI .\n:f a adgeom:CoordinateFrame . :g a adgeom:CoordinateFrame .\n',
     "A kept image is an image of exactly one frame."),
])
def test_a_malformed_frame_or_kept_image_is_reported(body, message):
    assert check_frames(body) == [message]


def test_a_relative_storage_location_conforms_but_is_never_released():
    body = (':image a adprov:DrawingFile ; adprov:sourceLocation "https://tile.loc.gov/a.tif"^^xsd:anyURI ;'
            ' adprov:storageLocation "crops/page-1-titleblock.png"^^xsd:anyURI .\n')
    assert check_files(body) == []
    assert [r["path"].rsplit("#", 1)[-1] for r in released(body)] == ["storageLocation"]


# --- the times of runs and steps: one start, not after the end (#249) -----------------------------------------------------
TIMES = "@prefix prov: <http://www.w3.org/ns/prov#> .\n@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"


def check_times(body):
    graph = Graph().parse(data=PREFIXES + APROV + TIMES + body, format="turtle")
    return sorted({r["message"] for r in vd.validate(graph, ROOT)})


def test_a_run_and_a_step_with_ordered_times_conform():
    body = """:run a prov:Activity ; prov:startedAtTime "2026-10-28T22:00:00+01:00"^^xsd:dateTime ; prov:endedAtTime "2026-10-28T21:30:00Z"^^xsd:dateTime .
:interrupted a prov:Activity ; prov:startedAtTime "2026-10-28T09:00:00Z"^^xsd:dateTime .
:step a adprov:InferenceMeta ; prov:startedAtTime "2026-10-28T21:00:00Z"^^xsd:dateTime ; adprov:inferredAt "2026-10-28T21:00:00Z"^^xsd:dateTime .
:endOnly a adprov:InferenceMeta ; adprov:inferredAt "2026-10-28T21:05:00Z"^^xsd:dateTime .
"""
    assert check_times(body) == []


@pytest.mark.parametrize("body, message", [
    (':r a prov:Activity ; prov:startedAtTime "2026-10-28T09:00:00Z"^^xsd:dateTime , "2026-10-28T10:00:00Z"^^xsd:dateTime .\n',
     "A run or a step has at most one prov:startedAtTime."),
    (':r a prov:Activity ; prov:startedAtTime "2026-10-28T09:00:00Z"^^xsd:dateTime ; prov:endedAtTime "2026-10-28T08:59:59Z"^^xsd:dateTime .\n',
     "A run does not end (prov:endedAtTime) before it starts (prov:startedAtTime)."),
    (':s a adprov:InferenceMeta ; prov:startedAtTime "2026-10-28T22:10:00+01:00"^^xsd:dateTime ; adprov:inferredAt "2026-10-28T21:05:00Z"^^xsd:dateTime .\n',
     "A step does not end (adprov:inferredAt) before it starts (prov:startedAtTime)."),
])
def test_a_run_or_step_with_two_starts_or_ending_before_it_starts_is_reported(body, message):
    assert check_times(body) == [message]


ZONE = "A time records its time zone (Z or an offset such as +01:00), so it can be compared with other times: {} has none."


def test_a_time_with_no_time_zone_is_a_warning_that_names_it():
    body = ':r a prov:Activity ; prov:startedAtTime "2026-10-28T09:00:00"^^xsd:dateTime ; prov:endedAtTime "2026-10-28T10:00:00"^^xsd:dateTime .\n'
    graph = Graph().parse(data=PREFIXES + APROV + TIMES + body, format="turtle")
    results = vd.validate(graph, ROOT)
    assert {(r["severity"], r["message"]) for r in results} == {
        ("Warning", ZONE.format("prov:startedAtTime")), ("Warning", ZONE.format("prov:endedAtTime"))}


def test_a_time_with_no_zone_against_one_with_a_zone_names_the_missing_zone():
    """sh:lessThanOrEquals reports two incomparable times as though out of order; the warning says why (review of #250)."""
    body = (':r a prov:Activity ; prov:startedAtTime "2026-10-28T09:00:00Z"^^xsd:dateTime ; prov:endedAtTime "2026-10-28T10:00:00"^^xsd:dateTime .\n'
            ':s a adprov:InferenceMeta ; adprov:inferredAt "2026-10-28T10:00:00"^^xsd:dateTime .\n')
    messages = check_times(body)
    assert ZONE.format("prov:endedAtTime") in messages and ZONE.format("adprov:inferredAt") in messages
    assert ZONE.format("prov:startedAtTime") not in messages


# --- UC-03: the target edges of a reference and their assertions (#355) ------------------------------------------------
TARGETS = """:S601 admeta:hasLayout :S601-3 , :S601-4 . :S602 admeta:hasLayout :S602-3 .
:ref a adsym:InlineLayoutDrawingReference ; admeta:contains :dn , :l3 , :l4 .
:dn a adsym:DrawingIdentifierMention . :l3 a adsym:LayoutIdentifierMention . :l4 a adsym:LayoutIdentifierMention .
:d1 a adprov:Assertion ; adprov:assertedAbout :dn ; adprov:hasSource :dn ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
    adprov:hasValueEntity :S601 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :rule .
:b3 a adprov:Assertion ; adprov:assertedAbout :ref ; adprov:hasSource :l3 ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :S601-3 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :rule .
:b4 a adprov:Assertion ; adprov:assertedAbout :ref ; adprov:hasSource :l4 ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :S601-4 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :rule .
"""
TWO_DRAWINGS = "A drawing identifier mention has at most one accepted ReferencedDrawingField assertion in force: supersede or reject the other."
WRONG_DRAWING = "An accepted ReferencedLayoutField assertion in force targets a Layout of the drawing the reference's drawing number is accepted as naming."
WRONG_DRAWING_EDGE = "A reference's referencesLayout target is a Layout of the drawing its drawing number denotes."
OTHER_NUMBER = "A ReferencedLayoutField assertion supersedes only one read from the same printed layout number (hasSource)."


def target_messages(body):
    return sorted(r["message"] for r in check_assertions(TARGETS + body) if r["severity"] == "Violation")


def test_a_reference_with_one_drawing_and_a_layout_target_per_number_conforms():
    assert target_messages("") == []


def test_two_accepted_drawing_targets_in_force_for_one_mention_are_reported():
    second = """:d2 a adprov:Assertion ; adprov:assertedAbout :dn ; adprov:hasSource :dn ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
    adprov:hasValueEntity :S602 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .
"""
    assert target_messages(second).count(TWO_DRAWINGS) == 2
    # Pending, the same drawing again, or superseding the first: no conflict.
    assert TWO_DRAWINGS not in target_messages(second.replace("adprov:Accepted ; adprov:acceptedBy :reviewer", "adprov:Pending"))
    assert target_messages(second.replace(":S602 ;", ":S601 ;")) == []
    assert TWO_DRAWINGS not in target_messages(second.replace(":S602 ;", ":S602 ; adprov:supersedes :d1 ;"))


def test_a_layout_target_left_on_a_drawing_the_reference_no_longer_names_is_reported():
    correction = """:d2 a adprov:Assertion ; adprov:assertedAbout :dn ; adprov:hasSource :dn ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;
    adprov:hasValueEntity :S602 ; adprov:supersedes :d1 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .
"""
    assert target_messages(correction) == [WRONG_DRAWING, WRONG_DRAWING]
    # Rejecting the layout assertions made within the old drawing clears it.
    rejected = (TARGETS + correction).replace("adprov:hasValueEntity :S601-3 ; adprov:hasAcceptance adprov:Accepted",
                                              "adprov:hasValueEntity :S601-3 ; adprov:hasAcceptance adprov:Rejected")
    rejected = rejected.replace("adprov:hasValueEntity :S601-4 ; adprov:hasAcceptance adprov:Accepted",
                                "adprov:hasValueEntity :S601-4 ; adprov:hasAcceptance adprov:Rejected")
    assert [r for r in check_assertions(rejected) if r["severity"] == "Violation"] == []


def test_the_edge_rule_reports_a_promoted_layout_of_another_drawing():
    edges = """:ref a adsym:InlineLayoutDrawingReference ; admeta:contains :dn , :l3 ; adsym:referencesLayout :S601-3 .
:dn a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :S602 . :l3 a adsym:LayoutIdentifierMention .
:S601 admeta:hasLayout :S601-3 . :S602 admeta:hasLayout :S602-3 .
"""
    assert [r["message"] for r in check(edges) if r["severity"] == "Violation"] == [WRONG_DRAWING_EDGE]
    assert [r for r in check(edges.replace("denotesDrawingSheet :S602", "denotesDrawingSheet :S601")) if r["severity"] == "Violation"] == []
    # A marker that names no drawing is not checked.
    marker = ":sym a adsym:ReferenceSymbol ; adsym:referencesLayout :S601-3 .\n:S601 admeta:hasLayout :S601-3 .\n"
    assert [r for r in check(marker) if r["severity"] == "Violation"] == []


def test_a_layout_target_supersedes_only_one_read_from_the_same_printed_number():
    other_number = TARGETS.replace("adprov:hasValueEntity :S601-4 ;", "adprov:hasValueEntity :S601-4 ; adprov:supersedes :b3 ;")
    assert [r["message"] for r in check_assertions(other_number) if r["severity"] == "Violation"] == [OTHER_NUMBER]
    # Data written with the deprecated assertedBy (#400) is checked for one release of the checks.
    old_name = other_number.replace("adprov:hasSource", "adprov:assertedBy")
    assert [r["message"] for r in check_assertions(old_name) if r["severity"] == "Violation"] == [OTHER_NUMBER]
    same_number = """:b3new a adprov:Assertion ; adprov:assertedAbout :ref ; adprov:hasSource :l3 ; adprov:hasAssertionKind adsym:ReferencedLayoutField ;
    adprov:hasValueEntity :S601-3 ; adprov:supersedes :b3 ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :reviewer .
"""
    assert target_messages(same_number) == []


# --- a region detection states what it looks for, a class of the suite (#379, item 4) ----------------------------------
NO_LOOKS_FOR = ("A region detection states the class it looks for (adprov:looksFor); without it, UC-01 CQ 11.4 does not read"
                " its pages as searched for a title block.")
NOT_A_CLASS_LOOKED_FOR = "What a step looks for (adprov:looksFor) is a class declared in an ADIRO module: {} is not."


def step_results(body):
    return [(r["severity"], r["message"]) for r in check_assertions(body)]


def test_a_region_detection_that_looks_for_a_class_of_the_suite_conforms():
    assert step_results(":s a adprov:InferenceMeta ; adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor admeta:Titleblock .\n") == []
    both = ":s a adprov:InferenceMeta ; adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor admeta:Titleblock , adsym:DrawingIdentifierMention .\n"
    assert step_results(both) == []
    # another kind of step need not state what it looks for
    assert step_results(":s a adprov:InferenceMeta ; adprov:hasStepKind adprov:TextRecognition .\n") == []


def test_a_region_detection_that_states_nothing_it_looks_for_is_a_warning_and_never_fails_a_run(tmp_path):
    # every region detection recorded before looksFor existed (adiro_provenance 2.3.x)
    body = ":s a adprov:InferenceMeta ; adprov:hasStepKind adprov:RegionDetection ; prov:used :p1 .\n"
    body = "@prefix prov: <http://www.w3.org/ns/prov#> .\n" + body
    assert step_results(body) == [("Warning", NO_LOOKS_FOR)]
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + APROV + body, encoding="utf-8")
    assert vd.main([str(data)]) == 0


@pytest.mark.parametrize("value, iri", [
    ("admeta:TitleBlock", "https://w3id.org/adiro/adiro_drawing_metadata#TitleBlock"),  # misspelt
    ("adprov:RegionDetection", "https://w3id.org/adiro/adiro_provenance#RegionDetection"),  # an individual of the suite
    ("owl:Thing", "http://www.w3.org/2002/07/owl#Thing"),  # a reserved IRI (condition 2 of #348)
    (":MyThing", "https://ex.org/d#MyThing"),  # a class the data declares outside the suite
])
def test_a_step_that_looks_for_what_is_not_a_class_of_the_suite_is_a_warning(value, iri):
    body = ("@prefix owl: <http://www.w3.org/2002/07/owl#> .\n:MyThing a owl:Class .\n"
            f":s a adprov:InferenceMeta ; adprov:hasStepKind adprov:RegionDetection ; adprov:looksFor {value} .\n")
    assert step_results(body) == [("Warning", NOT_A_CLASS_LOOKED_FOR.format(iri))]
