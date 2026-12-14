"""Jena and pyshacl report the same thing (#421).

scripts/validate_data.py runs the shapes in Apache Jena by default and keeps pyshacl as a second engine. The shapes are the
specification, so the engine must not change what is reported: on every graph the other tests check (recorded by
conftest.py, see data_checks_recording.py) and on the synthetic drawing set of scripts/benchmark_data_validation.py, Jena's
results must be pyshacl's, field for field and duplicate for duplicate. The rest checks the Jena engine's plumbing: the
download, the log on stdout, the error without Java, the command line.

Jena needs Java (a JDK, for the batch runner). Without it these tests are skipped locally, and fail in CI (CI is set).
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import zipfile
from collections import Counter
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
pytest.importorskip("pyshacl")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from rdflib import Graph  # noqa: E402

import benchmark_data_validation as bench  # noqa: E402
import data_checks_recording as recording  # noqa: E402
import validate_data as vd  # noqa: E402

PREFIXES = """@prefix : <https://ex.org/d#> .
@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
"""
# The test files that check data; run in a subprocess to record their graphs when this file runs on its own.
CHECKING_TESTS = sorted(p.name for p in (ROOT / "tests").glob("test_*.py")
                        if p.name != Path(__file__).name and "validate_data" in p.read_text(encoding="utf-8"))


def need_jena(jdk=False):
    """Skip (fail in CI) unless Java and the pinned Jena are available, and, with jdk, a Java compiler: the batch runner
    (vd.run_jena_many) runs scripts/jena/ShaclBatch.java through Java's source launcher, which a JRE does not have."""
    try:
        java = vd.java_command()
        vd.jena_home()
        if jdk and not has_compiler(java):
            raise vd.EngineUnavailable(f"comparing the engines needs a JDK, and {java} has no javac next to it (a JRE)")
    except vd.EngineUnavailable as error:
        if os.environ.get("CI"):
            pytest.fail(f"CI must run the Jena engine: {error}")
        pytest.skip(str(error))


def has_compiler(java):
    """Whether the Java installation of `java` is a JDK (its bin/ holds javac)."""
    names = ("javac.exe", "javac") if os.name == "nt" else ("javac",)
    return any((Path(java).resolve().parent / name).is_file() for name in names)


def recordings(tmp_path_factory):
    """The graphs the other tests checked with pyshacl in this session, or, when this file runs on its own, those of a
    subprocess that runs the test files that check data."""
    others = [r for r in recording.RECORDINGS if Path(__file__).name not in r["test"]]
    if others:
        return others
    folder = tmp_path_factory.mktemp("recorded")
    env = dict(os.environ, **{recording.RECORD_DIR: str(folder)})
    subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *CHECKING_TESTS],
                   cwd=ROOT / "tests", env=env, check=False, capture_output=True)
    return recording.read_index(folder)


def differences(expected, actual):
    """The results only one engine reported, each with how many more times it reported it."""
    want = Counter(json.dumps(k) for k in expected)
    got = Counter(json.dumps(k) for k in actual)
    return {"only pyshacl": dict(want - got), "only jena": dict(got - want)}


@pytest.mark.compares_engines
def test_jena_reports_what_pyshacl_reports_on_every_graph_the_tests_check(tmp_path_factory):
    need_jena(jdk=True)
    recorded = recordings(tmp_path_factory)
    # A release of the checks published before #421 is run in pyshacl (vd.PYSHACL_RELEASES): its shapes are not portable.
    current = [r for r in recorded if r["checks"] not in vd.PYSHACL_RELEASES]
    assert len(current) > 100, f"only {len(current)} recorded graphs: the recording in conftest.py is not working"
    reports = vd.run_jena_many([(r["data"], r["shapes"]) for r in current])
    found = {}
    for run, report in zip(current, reports):
        diff = differences(run["expected"], recording.report_key(report))
        if diff["only pyshacl"] or diff["only jena"]:
            found[run["test"]] = diff
    assert found == {}, f"Jena and pyshacl differ on {len(found)} of {len(current)} graphs:\n{json.dumps(found, indent=1)[:6000]}"
    # The recorded graphs give results of every kind, so the comparison is not vacuous.
    components = {key[6].rsplit("#", 1)[-1] for run in current for key in run["expected"]}
    assert {"SPARQLConstraintComponent", "MaxCountConstraintComponent", "QualifiedMinCountConstraintComponent"} <= components


def compare_on(graph, folder, public_hosts):
    data_graph, shapes_graph, _ = vd.prepare(graph, public_hosts=public_hosts)
    data_file, shapes_file = vd.write_inputs(folder, data_graph, shapes_graph)
    expected = recording.report_key(vd.run_pyshacl(data_graph, shapes_graph))
    [report] = vd.run_jena_many([(data_file, shapes_file)])
    return expected, recording.report_key(report)


@pytest.mark.compares_engines
def test_jena_reports_what_pyshacl_reports_on_a_synthetic_drawing_set(tmp_path):
    need_jena(jdk=True)
    # 15 drawings carry the 15 defects, so every SPARQL rule has a result; the release shapes run with an allowlist.
    expected, actual = compare_on(bench.generate(16), tmp_path, bench.PUBLIC_HOSTS)
    assert differences(expected, actual) == {"only pyshacl": {}, "only jena": {}}
    sparql_rules = {key[5] for key in expected if key[6].endswith("SPARQLConstraintComponent")}
    assert len(sparql_rules) == 13  # every shape with a SPARQL rule (TypeValueIsAClassOfTheSuite has two)
    # Only the address that is not on the allowlist is reported (the shapes before #421 reported every address in Jena).
    addresses = [key for key in expected if key[5].endswith("#PublicLocations")]
    assert [key[3] for key in addresses] == ['"https://intranet.example.com/set/12.pdf"^^<http://www.w3.org/2001/XMLSchema#anyURI>']
    duplicates = Counter(json.dumps(key) for key in expected)
    assert max(duplicates.values()) == 1, "pyshacl and DISTINCT both give one result per distinct row"


@pytest.mark.compares_engines
def test_both_engines_report_every_issue_date_alike(tmp_path):
    # The values of tests/test_data_validation.py, read as written, in one JVM: before the patterns of uc01-dates.shacl.ttl
    # stated XSD's lexical forms, the engines disagreed on "2024-01+15:00", "02024-01" and "12024-01-15" among others (#424).
    import test_data_validation as tdv

    need_jena(jdk=True)
    values = tdv.ISSUE_DATES_CONFORMING + tdv.ISSUE_DATES_VIOLATING
    pairs, expected = [], []
    for number, value in enumerate(values):
        with vd.literals_as_written():
            graph = Graph().parse(data=PREFIXES + tdv.dated(value), format="turtle")
        data_graph, shapes_graph, _ = vd.prepare(graph)
        pairs.append(vd.write_inputs(tmp_path, data_graph, shapes_graph, name=f"date-{number}"))
        expected.append(recording.report_key(vd.run_pyshacl(data_graph, shapes_graph)))
    reports = vd.run_jena_many(pairs)
    found = {value: differences(want, recording.report_key(report))
             for value, want, report in zip(values, expected, reports) if want != recording.report_key(report)}
    assert found == {}
    assert [bool(want) for want in expected] == [False] * len(tdv.ISSUE_DATES_CONFORMING) + [True] * len(tdv.ISSUE_DATES_VIOLATING)


@pytest.mark.compares_engines
def test_a_rule_whose_rows_differ_in_a_variable_the_result_does_not_carry_gives_a_result_per_row_in_both_engines(tmp_path):
    # Three accepted drawing targets in force for one mention: each assertion conflicts with two others, and the rule selects
    # ?other, which its result does not carry. Both engines report one result per distinct row (pyshacl keeps rows that
    # differ in any variable; SELECT DISTINCT removes only identical rows), so each assertion is reported twice.
    body = "@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .\n" + "".join(
        f":t{n} a adprov:Assertion ; adprov:assertedAbout :dn ; adprov:hasAssertionKind adsym:ReferencedDrawingField ;"
        f" adprov:hasValueEntity :S60{n} ; adprov:hasAcceptance adprov:Accepted ; adprov:acceptedBy :rule .\n" for n in (1, 2, 3))
    need_jena(jdk=True)
    expected, actual = compare_on(Graph().parse(data=PREFIXES + body, format="turtle"), tmp_path, None)
    assert differences(expected, actual) == {"only pyshacl": {}, "only jena": {}}
    assert len(expected) == 6


# Statements the data makes about terms of the suite (#420): left out before either engine runs, and reported alike.
SUITE_STATEMENTS = """@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
admeta:Titleblock rdfs:subClassOf adsym:InlineLayoutDrawingReference .
:tb a admeta:Titleblock .
adsym:ReferenceSymbol owl:deprecated true ; dcterms:isReplacedBy adsym:StandaloneDrawingReference .
<https://w3id.org/adiro/my-project#d1> a admeta:DrawingSheet .
:m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :s1 , :s2 .
"""


def comparable(results):
    """validate()'s results with a blank-node shape written as "_:" (the engines name blank nodes differently)."""
    return [{**r, "shape": r["shape"] if r["shape"].startswith("http") or not r["shape"] else "_:"} for r in results]


@pytest.mark.compares_engines
def test_both_engines_leave_out_what_the_data_says_about_the_suite_and_report_it_alike(tmp_path):
    need_jena(jdk=True)
    graph = Graph().parse(data=PREFIXES + SUITE_STATEMENTS, format="turtle")
    jena, pyshacl = vd.validate(graph, ROOT, engine="jena"), vd.validate(graph, ROOT, engine="pyshacl")
    assert comparable(jena) == comparable(pyshacl)
    left_out = [(r["focus"], r["message"]) for r in jena if r["message"].startswith(vd.LEFT_OUT)]
    assert left_out == [
        ("https://w3id.org/adiro/adiro_drawing_metadata#Titleblock", f"{vd.LEFT_OUT}: 1 statement, with rdfs:subClassOf."),
        ("https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbol",
         f"{vd.LEFT_OUT}: 2 statements, with dcterms:isReplacedBy, owl:deprecated."),
        ("https://w3id.org/adiro/my-project#d1", f"{vd.LEFT_OUT}: 1 statement, with rdf:type.")]
    # what is left is checked: the mention's two targets are a violation, the title block is no inline reference
    assert [(r["focus"], r["severity"]) for r in jena if r["severity"] == "Violation"] == [("https://ex.org/d#m", "Violation")]
    # and at the engine's door, on the data as filtered, the two engines' reports are the same
    expected, actual = compare_on(graph, tmp_path, None)
    assert differences(expected, actual) == {"only pyshacl": {}, "only jena": {}}


# --- the Jena engine ---------------------------------------------------------------------------------------------------
def test_validate_and_the_command_line_run_jena_by_default(tmp_path, capsys, monkeypatch):
    need_jena()
    monkeypatch.setattr(vd, "DEFAULT_ENGINE", "jena")  # conftest.py makes pyshacl the default of the tests
    body = ":m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :s1 , :s2 .\n"
    graph = Graph().parse(data=PREFIXES + body, format="turtle")
    jena = vd.validate(graph, ROOT)
    assert [(r["severity"], r["focus"], r["message"]) for r in jena] == [
        ("Violation", "https://ex.org/d#m", "A drawing identifier mention has at most one accepted denotesDrawingSheet target.")]
    assert [{**r, "shape": ""} for r in jena] == [{**r, "shape": ""} for r in vd.validate(graph, ROOT, engine="pyshacl")]
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + body, encoding="utf-8")
    assert vd.main([str(data)]) == 1
    out = capsys.readouterr().out
    assert "1 result(s), 1 violation(s)" in out and "shape file(s)), engine jena." in out
    assert vd.main(["--engine", "pyshacl", str(data)]) == 1
    assert "shape file(s)), engine pyshacl." in capsys.readouterr().out


def test_an_unknown_engine_is_refused(tmp_path, capsys):
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES, encoding="utf-8")
    assert vd.main(["--engine", "rdf4j", str(data)]) == 2
    assert "--engine needs one of: jena, pyshacl" in capsys.readouterr().out
    with pytest.raises(ValueError):
        vd.validate(Graph(), ROOT, engine="rdf4j")


def test_without_java_the_run_stops_and_never_switches_engine(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(vd.shutil, "which", lambda name: None)
    monkeypatch.delenv("JAVA_HOME", raising=False)
    monkeypatch.setattr(vd, "run_pyshacl", lambda *a: pytest.fail("fell back to pyshacl"))
    with pytest.raises(vd.EngineUnavailable, match="Java 17"):
        vd.validate(Graph(), ROOT, engine="jena")
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES, encoding="utf-8")
    assert vd.main(["--engine", "jena", str(data)]) == vd.EXIT_NOT_RUN == 3
    out = capsys.readouterr().out
    assert "The checks did not run" in out and "--engine pyshacl" in out


ALLOWED_ADDRESS = PREFIXES + """@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:f a adprov:DrawingFile ; adprov:sourceLocation "https://tile.loc.gov/x"^^xsd:anyURI .
"""


def test_a_shape_jena_cannot_evaluate_stops_the_run_instead_of_giving_a_wrong_result(tmp_path, capsys):
    need_jena()
    # The address pattern of 2.0.0 has a bare "]" in a character class, which Jena cannot compile: Jena writes the error on
    # stderr, carries on, exits 0 and reports the address, which is on the allowlist, as a violation.
    graph = Graph().parse(data=ALLOWED_ADDRESS, format="turtle")
    with pytest.raises(vd.EngineFailed, match="E_Regex"):
        vd.validate(graph, ROOT, public_hosts=["tile.loc.gov"], checks="2.0.0", engine="jena")
    data, hosts = tmp_path / "d.ttl", tmp_path / "hosts.txt"
    data.write_text(ALLOWED_ADDRESS, encoding="utf-8")
    hosts.write_text("tile.loc.gov\n", encoding="utf-8")
    assert vd.main(["--checks", "2.0.0", "--engine", "jena", "--public-hosts", str(hosts), str(data)]) == vd.EXIT_NOT_RUN
    out = capsys.readouterr().out
    assert "The checks did not run" in out and "Regex pattern exception" in out and "[Violation]" not in out
    # the current, portable pattern runs in Jena with no error, and the address passes
    results = vd.validate(graph, ROOT, public_hosts=["tile.loc.gov"], engine="jena")
    assert [r for r in results if r["shape"].endswith("#PublicLocations")] == []


def test_jena_log_lines_are_ignored_and_an_evaluation_error_is_not():
    log = ("12:00:01 INFO  shacl           :: started\n"
           "12:00:02 WARN  riot            :: [line: 3, col: 9 ] Lexical form 'x' not valid for datatype XSD date\n"
           "12:00:03 DEBUG org.apache.jena :: loaded\n")
    assert vd.jena_errors(log) == []
    regex = ("17:00:37 WARN  E_Regex         :: Regex pattern exception: java.util.regex.PatternSyntaxException: "
             "Unclosed character class near index 3\n^[]a\n   ^\n")
    assert vd.jena_errors(log + regex) == [regex.rstrip("\n")]
    for line in ("12:00:04 ERROR riot            :: [line: 1] Bad input", "12:00:05 WARN  NodeValue       :: Not a date",
                 "Exception in thread \"main\" java.lang.NoClassDefFoundError: shacl/shacl"):
        assert vd.jena_errors(line + "\n") == [line]
    with pytest.raises(vd.EngineFailed, match="E_Regex"):
        vd.check_jena_stderr((log + regex).encode("utf-8"))


def test_java_older_than_17_is_refused():
    for text, major in (('openjdk version "17.0.20" 2026-07-21', 17), ('java version "1.8.0_392"', 8),
                        ('openjdk version "11.0.2" 2019-01-15', 11), ('openjdk version "21" 2023-09-19', 21)):
        assert vd.java_major_version(text) == major, text
    assert vd.java_major_version("no version here") is None


def test_an_engine_that_cannot_run_or_fails_has_its_own_exit_code(tmp_path, capsys, monkeypatch):
    data = tmp_path / "d.ttl"
    data.write_text(PREFIXES + ":m a adsym:DrawingIdentifierMention ; adsym:denotesDrawingSheet :s1 , :s2 .\n",
                    encoding="utf-8")
    assert vd.main(["--engine", "pyshacl", str(data)]) == 1  # the data has a violation
    capsys.readouterr()
    monkeypatch.setattr(vd.shutil, "which", lambda name: "java")
    monkeypatch.setattr(vd, "java_version", lambda java: 17)
    # a JENA_HOME whose lib/ is empty, as a half-unpacked Jena leaves it
    broken = tmp_path / "jena"
    (broken / "lib").mkdir(parents=True)
    monkeypatch.setenv("JENA_HOME", str(broken))
    assert vd.main(["--engine", "jena", str(data)]) == vd.EXIT_NOT_RUN
    out = capsys.readouterr().out
    assert "The checks did not run" in out and "JENA_HOME" in out and "[Violation]" not in out
    # a Java older than 17
    monkeypatch.delenv("JENA_HOME")
    monkeypatch.setattr(vd, "java_version", lambda java: 11)
    assert vd.main(["--engine", "jena", str(data)]) == vd.EXIT_NOT_RUN
    out = capsys.readouterr().out
    assert "The checks did not run" in out and "Java 17" in out and "Java 11" in out
    # an error of the engine itself
    monkeypatch.setattr(vd, "java_command", lambda: "java")
    monkeypatch.setattr(vd, "jena_home", lambda: broken)
    monkeypatch.setattr(vd.subprocess, "run", lambda args, **k: subprocess.CompletedProcess(
        args, 1, b"", b"Error: Could not find or load main class shacl.shacl\n"))
    assert vd.main(["--engine", "jena", str(data)]) == vd.EXIT_NOT_RUN
    out = capsys.readouterr().out
    assert "The checks did not run: Jena failed (exit 1)" in out and "shacl.shacl" in out
    # the exit codes are documented where a user reads them
    assert "Exit code 3" in vd.__doc__


def test_a_release_published_before_the_shapes_were_portable_runs_in_pyshacl_by_default(monkeypatch):
    monkeypatch.setattr(vd, "DEFAULT_ENGINE", "jena")
    assert vd.default_engine(None) == "jena"
    assert [vd.default_engine(v) for v in ("1.0.0", "2.0.0")] == ["pyshacl", "pyshacl"]
    assert set(vd.PYSHACL_RELEASES) <= {p.name for p in (ROOT / vd.CHECKS_DIR).iterdir()}


def test_log_lines_before_the_report_are_cut_off():
    text = ("12:00:01 WARN  riot :: something\n12:00:02 INFO  shacl :: started\n"
            "@prefix sh: <http://www.w3.org/ns/shacl#> .\n[ a sh:ValidationReport ; sh:conforms true ] .\n")
    report = vd.report_from_jena_output(text)
    assert len(report) == 2
    with pytest.raises(RuntimeError, match="no SHACL report"):
        vd.report_from_jena_output("12:00:01 ERROR shacl :: failed\n")


def entry(name):
    """A zip entry with a fixed date: `writestr(name, ...)` stamps the current time (to 2 seconds), so two zips built
    across a boundary would differ and a test comparing them would depend on the clock (#463)."""
    return zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))


def jar_bytes():
    import io

    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as jar:
        jar.writestr(entry("META-INF/MANIFEST.MF"), "Manifest-Version: 1.0\n")
    return buffer.getvalue()


def fake_jena_zip(folder):
    """A zip laid out as Jena's distribution: the jars it must hold (each a valid zip) and the log configuration."""
    archive = Path(folder) / "served.zip"
    top = f"apache-jena-{vd.JENA_VERSION}"
    with zipfile.ZipFile(archive, "w") as zipped:
        zipped.writestr(entry(f"{top}/log4j2.properties"), "status = error\n")
        for name in ("jena-base", "jena-core", "jena-arq", "jena-shacl", "jena-cmds", "other-lib"):
            zipped.writestr(entry(f"{top}/lib/{name}-{vd.JENA_VERSION}.jar"), jar_bytes())
    return archive


def test_the_fake_jars_do_not_depend_on_the_clock(tmp_path, monkeypatch):
    import time

    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    first, archive = jar_bytes(), fake_jena_zip(tmp_path / "a").read_bytes()
    later = time.time() + 3600
    monkeypatch.setattr(time, "time", lambda: later)
    monkeypatch.setattr(time, "localtime", lambda secs=None: time.gmtime(later if secs is None else secs))
    assert jar_bytes() == first and fake_jena_zip(tmp_path / "b").read_bytes() == archive


def test_jena_is_unpacked_only_when_its_checksum_is_the_pinned_one(tmp_path):
    archive = fake_jena_zip(tmp_path)
    good = hashlib.sha512(archive.read_bytes()).hexdigest()
    target = tmp_path / "tools"
    with pytest.raises(vd.EngineUnavailable, match="not the pinned"):
        vd.fetch_jena(target, urls=[archive.as_uri()], sha512="0" * 128)
    assert not (target / f"apache-jena-{vd.JENA_VERSION}").exists() and list(target.iterdir()) == []
    # the first address fails, the second serves the pinned file
    home = vd.fetch_jena(target, urls=[(tmp_path / "missing.zip").as_uri(), archive.as_uri()], sha512=good)
    assert (home / "lib" / f"jena-shacl-{vd.JENA_VERSION}.jar").read_bytes() == jar_bytes()
    assert [p.name for p in target.iterdir()] == [f"apache-jena-{vd.JENA_VERSION}"]


def test_an_interrupted_unpack_is_never_used(tmp_path, monkeypatch):
    archive = fake_jena_zip(tmp_path)
    good = hashlib.sha512(archive.read_bytes()).hexdigest()
    target = tmp_path / "tools"
    home = target / f"apache-jena-{vd.JENA_VERSION}"
    extractall = zipfile.ZipFile.extractall

    def interrupted(self, path=None, members=None, pwd=None):
        self.extract(self.namelist()[1], path)  # one file is written, then the disk is full
        raise OSError(28, "No space left on device")

    monkeypatch.setattr(zipfile.ZipFile, "extractall", interrupted)
    with pytest.raises((OSError, vd.EngineUnavailable), match="No space left"):
        vd.fetch_jena(target, urls=[archive.as_uri()], sha512=good)
    assert not home.exists() and list(target.iterdir()) == []
    monkeypatch.setattr(zipfile.ZipFile, "extractall", extractall)
    # a partial folder an older run left in place (a truncated jar) is not used: it is fetched again
    (home / "lib").mkdir(parents=True)
    (home / "lib" / f"jena-cmds-{vd.JENA_VERSION}.jar").write_bytes(jar_bytes()[:20])
    monkeypatch.delenv("JENA_HOME", raising=False)
    monkeypatch.setattr(vd, "TOOLS_DIR", target)
    fetched, fetch = [], vd.fetch_jena
    monkeypatch.setattr(vd, "fetch_jena", lambda folder: fetched.append(folder) or fetch(folder, urls=[archive.as_uri()],
                                                                                          sha512=good))
    assert vd.jena_home() == home and fetched == [target]
    assert (home / "lib" / f"jena-cmds-{vd.JENA_VERSION}.jar").read_bytes() == jar_bytes()
    assert sorted(p.name for p in target.iterdir()) == [home.name]
    # a JENA_HOME that is not complete is refused, never repaired
    monkeypatch.setenv("JENA_HOME", str(home))
    (home / "lib" / f"jena-shacl-{vd.JENA_VERSION}.jar").unlink()
    with pytest.raises(vd.EngineUnavailable, match="JENA_HOME"):
        vd.jena_home()


def test_jena_is_pinned_and_kept_out_of_the_repository():
    assert vd.JENA_VERSION.split(".")[0] == "5", "Jena 6 needs Java 21; CI and the docs ask for Java 17"
    assert len(vd.JENA_SHA512) == 128 and all(url.endswith(f"apache-jena-{vd.JENA_VERSION}.zip") for url in vd.JENA_URLS)
    assert ".tools/" in (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert vd.TOOLS_DIR.relative_to(ROOT).parts[0] == ".tools"
    if shutil.which("git"):
        tracked = subprocess.run(["git", "ls-files", ".tools"], cwd=ROOT, capture_output=True, text=True).stdout
        assert tracked == ""


def test_the_synthetic_set_carries_every_defect_and_grows_linearly(tmp_path):
    small, large = bench.generate(15), bench.generate(30)
    assert len(bench.DEFECTS) == 15 and [bench.defect(i) for i in range(16)] == list(range(15)) + [None]
    assert bench.defect(50) == 0 and bench.defect(65) is None
    assert 50 < len(small) / 15 < 80  # triples per drawing
    assert len(large) - len(small) < len(small) * 1.2
    written = tmp_path / "set.ttl"
    assert bench.main(["--write", str(written), "15"]) == 0
    assert len(Graph().parse(str(written), format="turtle")) == len(small)


# The workflows that run the tests: tests.yml, the deploy's test job and the worklog bot's verification of a merge.
TEST_WORKFLOWS = ("tests.yml", "generate-deploy-docs.yml", "worklog-conflicts.yml")


def test_every_workflow_that_runs_the_tests_sets_up_java_17():
    for name in TEST_WORKFLOWS:
        text = (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")
        assert "actions/setup-java" in text and "java-version: '17'" in text, f"{name} runs the tests without Java 17"


def test_the_jena_the_workflows_cache_is_the_pinned_one():
    import re

    tests = (ROOT / ".github" / "workflows" / "tests.yml").read_text(encoding="utf-8")
    assert re.search(r'JENA_VERSION: "([^"]+)"', tests).group(1) == vd.JENA_VERSION
    deploy = (ROOT / ".github" / "workflows" / "generate-deploy-docs.yml").read_text(encoding="utf-8")
    assert re.findall(r"key: jena-(\S+)", deploy) == [vd.JENA_VERSION]
