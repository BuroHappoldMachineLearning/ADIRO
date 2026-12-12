#!/usr/bin/env python3
"""
Validate ADIRO data against the data-validation shapes (#168).

The ontology (`src/`) says what exists; the files in `data-validation/` (SHACL, `*.shacl.ttl`) say what a complete,
well-formed DATASET must contain: the closed-world conditions that OWL cannot state (see docs/contribute/data-validation.md).
This script checks one or more RDF files, the individuals an extraction pipeline produced, against them.

    uv run python scripts/validate_data.py DATA.ttl [DATA2.ttl ...]
    uv run python scripts/validate_data.py --public-hosts HOSTS.txt DATA.ttl   # a public release

With --public-hosts, the release shapes in `data-validation/release/` run as well: they check that every address a file
records (sourceLocation, sourcePage, storageLocation) is on a host of the allowlist, one host per line in HOSTS.txt (a
host also allows its subdomains; `#` starts a comment). The allowlist is supplied by whoever runs the release; it is
not part of the repository (#229).

With --checks VERSION, the data is checked against a release of the checks instead of the current files (#395): the shapes
of `versions/checks/VERSION/shapes/`, with the modules at the versions its `manifest.json` names (`testedWithModules`), read
from `versions/<module>/<version>/<module>.ttl`. Without it, the shapes of `data-validation/` run with the modules of `src/`.

    uv run --with pyshacl python scripts/validate_data.py --checks 2.0.0 DATA.ttl   # 2.0.0 runs in pyshacl (below)

Exit code 0 when no result has severity Violation; a Warning or an Info is reported and never fails the run.
Exit code 1 when a result has severity Violation.
Exit code 2 when the command line is wrong (a missing file of hosts, an unknown --engine or --checks version).
Exit code 3 when the checks did not run, so nothing is known about the data: the engine is not available (no Java, a Java
older than 17, an incomplete JENA_HOME, Jena could not be downloaded, pyshacl not installed) or it failed (Jena exited with
an error, wrote no report, or reported an error evaluating a shape on stderr, #421).
The ontology modules are read as background (merged into the data graph), so that a subclass counts as its superclass (a standalone reference
is a drawing identifier mention), and a shape can ask which classes the suite declares (the value of a type assertion, #377).
Only the modules say anything about the suite's own terms: every triple of the data whose subject is an IRI under
https://w3id.org/adiro/ is left out before the merge (#420), so the data cannot declare a class of the suite, map a field
kind to another property, add a superclass or deprecate a term, and so change what the shapes report. What was left out
is reported as one Warning per subject (its message starts with LEFT_OUT and gives the number of statements and their
predicates), so the author of the data sees it; a Warning never fails the run.
A release of the checks keeps the filter it was released with: --checks 1.0.0 and --checks 2.0.0 leave out only the
owl:Class declarations the data makes of an ADIRO IRI, with no warning; the current shapes and every release after 2.0.0
leave out every statement about an ADIRO IRI (FILTER_ALL_AFTER).

The engine (#421). By default the shapes run in Apache Jena's SHACL validator (`--engine jena`), which checks a drawing set of
1,000 drawings in seconds; pyshacl (`--engine pyshacl`) is kept for comparison, and gives the same results. Jena needs Java 17
or later on PATH; Jena itself (Apache-2.0) is downloaded on first use, at a pinned version checked against its SHA-512, into
the git-ignored `.tools/jena/` (JENA_HOME overrides it), and is never part of the released checks. Without Java the run stops
with an error; it never falls back to the other engine. A release of the checks published before the shapes were made
portable (#421) runs in pyshacl unless --engine says otherwise: its shapes give wrong results in Jena.

    uv run --with pyshacl python scripts/validate_data.py --engine pyshacl DATA.ttl
"""
import contextlib
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile
from pathlib import Path

from rdflib import BNode, Graph, Literal, Namespace, URIRef
from rdflib.namespace import OWL, RDF

ROOT = Path(__file__).resolve().parent.parent
SH = Namespace("http://www.w3.org/ns/shacl#")
SHAPES_DIR = "data-validation"
SHAPES_GLOB = "*.shacl.ttl"
RELEASE_DIR = "data-validation/release"
RELEASE = Namespace("https://w3id.org/adiro/data-validation/release#")
ADIRO = "https://w3id.org/adiro/"
# The start of the message of a triple left out of the data because its subject is a term of the suite (#420).
# Prefixes used to name a predicate in that message; any other predicate is written as a full IRI in angle brackets.
COMPACT_PREFIXES = {
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "owl": "http://www.w3.org/2002/07/owl#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "adprov": "https://w3id.org/adiro/adiro_provenance#",
    "admeta": "https://w3id.org/adiro/adiro_drawing_metadata#",
    "adsym": "https://w3id.org/adiro/adiro_drawing_symbology#",
    "adgeom": "https://w3id.org/adiro/adiro_geometry#",
    "adcore": "https://w3id.org/adiro/adiro_discipline_core#",
    "adfacade": "https://w3id.org/adiro/adiro_facade_discipline#",
}
LEFT_OUT = "Left out of the data before the checks ran, because the data may not state anything about a term of the suite"
CHECKS_DIR = "versions/checks"
# The last release of the checks that leaves out only the owl:Class declarations the data makes of an ADIRO IRI (#377); every
# later release, and the current shapes, leave out every triple whose subject is an ADIRO IRI (#420). A pinned release keeps
# giving the results it was released with.
FILTER_ALL_AFTER = "2.0.0"

# The engines that run the shapes (#421). Jena is the default; pyshacl gives the same results, much more slowly.
ENGINES = ("jena", "pyshacl")
DEFAULT_ENGINE = "jena"
# Releases of the checks published before the shapes were made portable (#421): their URL pattern is not valid in the SPARQL
# regular-expression grammar, so Jena reports every address of a release run, and their messages name an IRI differently.
# They run in pyshacl unless --engine says otherwise.
PYSHACL_RELEASES = ("1.0.0", "2.0.0")
# Apache Jena, pinned. 5.x runs on Java 17 (6.x needs Java 21). The SHA-512 is the one Apache publishes for the zip
# (apache-jena-5.6.0.zip.sha512); Maven Central serves the same file, faster than Apache's archive.
JENA_VERSION = "5.6.0"
JENA_SHA512 = ("62eee6ad2a27647bca15bc7fd8a49bb9f105b4969ccec2b2550563da37a1e51d"
               "f4b90bca59fcb50925b0b23161365959e4ca3c62008aaf6f998ed6854d8bf8a6")
JENA_URLS = (
    f"https://repo1.maven.org/maven2/org/apache/jena/apache-jena/{JENA_VERSION}/apache-jena-{JENA_VERSION}.zip",
    f"https://archive.apache.org/dist/jena/binaries/apache-jena-{JENA_VERSION}.zip",
)
TOOLS_DIR = ROOT / ".tools" / "jena"
JENA_BATCH = Path(__file__).resolve().parent / "jena" / "ShaclBatch.java"


EXIT_NOT_RUN = 3  # the exit code of a run whose engine could not run or failed (EngineUnavailable, EngineFailed)
JAVA_MIN = 17  # Jena 5 needs Java 17
# The files a complete Jena distribution holds (besides every jar of lib/, each checked to open as a zip).
JENA_REQUIRED = ("log4j2.properties",
                 *(f"lib/{name}-{JENA_VERSION}.jar" for name in ("jena-base", "jena-core", "jena-arq", "jena-shacl", "jena-cmds")))


class EngineUnavailable(RuntimeError):
    """The engine asked for cannot run here (no Java, Java older than 17, no complete Jena, no pyshacl). The run stops,
    with EXIT_NOT_RUN; it never switches to the other engine."""


class EngineFailed(RuntimeError):
    """The engine ran and failed: Jena exited with an error, wrote no report, or reported on stderr an error evaluating a
    shape (it carries on after one, so its report cannot be trusted). The run stops with EXIT_NOT_RUN."""


def checks_release(version, root=ROOT):
    """The folder of a release of the checks, `versions/checks/<version>/`, and its manifest.json, read."""
    folder = Path(root) / CHECKS_DIR / version
    manifest = folder / "manifest.json"
    if not manifest.is_file():
        raise FileNotFoundError(f"no release {version} of the checks: {manifest} does not exist")
    return folder, json.loads(manifest.read_text(encoding="utf-8"))


def module_files(modules, root=ROOT):
    """The archived file of each module at a version, {module: version} -> [versions/<module>/<version>/<module>.ttl]."""
    files = []
    for module, version in sorted(modules.items()):
        path = Path(root) / "versions" / module / version / f"{module}.ttl"
        if not path.is_file():
            raise FileNotFoundError(f"{module} {version} is not archived: {path} does not exist")
        files.append(path)
    return files


def shape_files(root=ROOT, release=False, checks=None):
    """The shape files: those of data-validation/, or of the release `checks` of the checks (its shapes/ folder)."""
    if checks is None:
        base, release_base = Path(root) / SHAPES_DIR, Path(root) / RELEASE_DIR
    else:
        base = checks_release(checks, root)[0] / "shapes"
        release_base = base / "release"
    files = sorted(base.glob(SHAPES_GLOB))
    if release:
        files += sorted(release_base.glob(SHAPES_GLOB))
    return files


def load_shapes(root=ROOT, release=False, checks=None):
    graph = Graph()
    for path in shape_files(root, release, checks):
        graph.parse(str(path), format="turtle")
    return graph


def read_public_hosts(path):
    """The allowlist of public hosts: one per line, lower-cased; blank lines and `#` comments are skipped."""
    hosts = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        host = line.split("#", 1)[0].strip().lower()
        if host:
            hosts.append(host)
    return hosts


def with_public_hosts(data, hosts):
    """A copy of the data graph with the allowlist added as data, which the release shapes query.

    Any triple of the data that uses a term of the release namespace is left out, so the data cannot extend the allowlist."""
    graph = Graph()
    for triple in data:
        if not any(str(term).startswith(str(RELEASE)) for term in triple):
            graph.add(triple)
    for host in hosts:
        node = BNode()
        graph.add((node, RDF.type, RELEASE.PublicHost))
        graph.add((node, RELEASE.host, Literal(host)))
    return graph


def version_key(version):
    """A version of the checks, "2.0.0", as a tuple of numbers to compare, (2, 0, 0)."""
    return tuple(int(part) for part in version.split("."))


def leaves_out_every_suite_statement(checks):
    """Whether a run of the checks `checks` (None: the current shapes) leaves out every statement about an ADIRO IRI
    (#420), or only the owl:Class declarations, as the releases up to FILTER_ALL_AFTER do (#377). Decided by comparing
    versions, so a later release needs no change here."""
    return checks is None or version_key(checks) > version_key(FILTER_ALL_AFTER)


@contextlib.contextmanager
def literals_as_written():
    """Within it, rdflib keeps a typed literal's lexical form as written. By default it rewrites the form from the value it
    reads, so "2024-01-15T00:00:00"^^xsd:date becomes "2024-01-15" and "2024-01-15+15:00" loses its time zone, and a shape
    that checks the lexical form (uc01-dates.shacl.ttl, #424) would pass a value the data does not hold. main() reads the
    data files within it; a caller that builds its own Graph parses within it too."""
    import rdflib

    saved = rdflib.NORMALIZE_LITERALS
    rdflib.NORMALIZE_LITERALS = False
    try:
        yield
    finally:
        rdflib.NORMALIZE_LITERALS = saved


def without_adiro_class_declarations(data):
    """Split the data graph as the releases up to FILTER_ALL_AFTER do: (a copy without the triples that declare an ADIRO
    IRI an owl:Class, []). Nothing is reported as left out, as in those releases (#377)."""
    graph = Graph()
    for triple in data:
        s, p, o = triple
        if not (p == RDF.type and o == OWL.Class and str(s).startswith(ADIRO)):
            graph.add(triple)
    return graph, []


def without_suite_statements(data):
    """Split the data graph: (a copy without the triples whose subject is an ADIRO IRI, those triples, sorted).

    What the suite's terms are is said by its modules (the background), never by the data merged with them (#377, #420):
    a statement about a term of the suite (a class declaration, a field kind's mapsToProperty, a superclass, owl:deprecated
    or dcterms:isReplacedBy) would change what the shapes report. The whole namespace belongs to the suite, so an IRI the
    data mints under it is left out too."""
    graph, left_out = Graph(), []
    for triple in data:
        if is_suite_iri(triple[0]):
            left_out.append(triple)
        else:
            graph.add(triple)
    return graph, sorted(left_out)


def is_suite_iri(node):
    """Whether a node is an IRI under the suite's namespace, https://w3id.org/adiro/ (#420)."""
    return isinstance(node, URIRef) and str(node).startswith(ADIRO)


def compact(iri):
    """A predicate as a prefixed name when its namespace is one of COMPACT_PREFIXES, else as a full IRI in angle brackets."""
    for prefix, namespace in COMPACT_PREFIXES.items():
        local = str(iri)[len(namespace):]
        if str(iri).startswith(namespace) and local and "/" not in local and "#" not in local:
            return f"{prefix}:{local}"
    return f"<{iri}>"


def left_out_results(triples):
    """The report of the triples left out of the data: one Warning per subject (#420), with no path and no shape, whose
    message gives the number of statements left out and their distinct predicates, sorted. One result per subject, not
    per triple, so data copied from a store that holds the ontology does not bury the real results under thousands of
    warnings; each term is still named, with what the data said of it."""
    by_subject = {}
    for s, p, _ in triples:
        by_subject.setdefault(s, []).append(p)
    results = []
    for subject, predicates in sorted(by_subject.items()):
        count = len(predicates)
        names = ", ".join(sorted({compact(p) for p in predicates}))
        results.append({
            "severity": "Warning",
            "focus": str(subject),
            "path": "",
            "message": f"{LEFT_OUT}: {count} statement{'' if count == 1 else 's'}, with {names}.",
            "shape": "",
            "value": "",
            "component": "",
        })
    return results


def load_ontology(root=ROOT, checks=None):
    """All ontology modules, merged: the background that gives subclasses to the shapes' classes.

    The modules of src/, or, for a release `checks` of the checks, each module at the version its manifest names."""
    if checks is None:
        paths = sorted((Path(root) / "src").glob("*.ttl"))
    else:
        paths = module_files(checks_release(checks, root)[1]["testedWithModules"], root)
    graph = Graph()
    for path in paths:
        graph.parse(str(path), format="turtle")
    return graph


def default_engine(checks=None):
    """The engine a run uses when none is named: pyshacl for a release of the checks in PYSHACL_RELEASES, else DEFAULT_ENGINE."""
    return "pyshacl" if checks in PYSHACL_RELEASES else DEFAULT_ENGINE


def prepare(data, root=ROOT, public_hosts=None, checks=None):
    """What an engine runs on: (the data merged with the modules, the shapes, the triples left out of the data).

    The data is filtered first, with the filter of the release that runs: the current shapes and every release after
    FILTER_ALL_AFTER leave out every triple whose subject is an ADIRO IRI (without_suite_statements, #420), and the
    releases up to it only the owl:Class declarations of ADIRO IRIs (without_adiro_class_declarations, nothing reported).
    For a release run the allowlist is then added, as data the release shapes query. The left-out triples are those the
    filter returned, which validate() reports (left_out_results) whichever engine runs."""
    release = public_hosts is not None
    if leaves_out_every_suite_statement(checks):
        data, left_out = without_suite_statements(data)
    else:
        data, left_out = without_adiro_class_declarations(data)
    if release:
        data = with_public_hosts(data, public_hosts)
    # The modules are merged into the data graph, not passed as pyshacl's ont_graph: ont_graph carries only the RDFS and
    # OWL axioms, and loses what a shape reads beyond them, such as a field kind's mapsToProperty or a deprecated
    # class's dcterms:isReplacedBy (#377).
    return data + load_ontology(root, checks), load_shapes(root, release, checks), left_out


def validate(data, root=ROOT, public_hosts=None, checks=None, engine=None):
    """Check an rdflib Graph; return a list of {severity, focus, path, value, message, shape, component} dicts, most severe
    first.

    public_hosts, a list of hosts, runs the release shapes as well, with that allowlist (None: not a release).
    checks, a version of the checks such as "2.0.0", runs that release's shapes with the module versions it names
    (None: the shapes of data-validation/ with the modules of src/).
    engine, "jena" or "pyshacl" (None: default_engine(checks)); both give the same results (#421).

    A triple of the data whose subject is an ADIRO IRI is left out before the shapes run (without_suite_statements) and is
    reported among the results, one Warning per subject (left_out_results), with either engine: its focus is the subject,
    its path, value, shape and component are empty (no shape produced it), and its message starts with LEFT_OUT and gives
    the number of statements and their predicates. A release of the checks up to FILTER_ALL_AFTER keeps its own filter
    instead (without_adiro_class_declarations): only the owl:Class declarations of ADIRO IRIs are left out, and nothing is
    reported."""
    engine = engine or default_engine(checks)
    if engine not in ENGINES:
        raise ValueError(f"unknown engine {engine!r}: use one of {', '.join(ENGINES)}")
    data_graph, shapes_graph, left_out = prepare(data, root, public_hosts, checks)
    report = run_pyshacl(data_graph, shapes_graph) if engine == "pyshacl" else run_jena(data_graph, shapes_graph)
    return sort_results(left_out_results(left_out) + results_from_report(report))


def sort_results(found):
    """The results, most severe first, then by focus node and message (the rest of a result only breaks ties)."""
    rank = {"Violation": 0, "Warning": 1, "Info": 2}
    return sorted(found, key=lambda r: (rank.get(r["severity"], 3), r["focus"], r["message"], r["path"], r["value"],
                                        r["shape"], r["component"]))


def results_from_report(report):
    """The results of a SHACL validation report graph, whichever engine wrote it, as unsorted dicts."""
    found = []
    for result in report.subjects(RDF.type, SH.ValidationResult):
        severity = report.value(result, SH.resultSeverity)
        messages = sorted(str(m) for m in report.objects(result, SH.resultMessage))
        found.append({
            "severity": str(severity).rsplit("#", 1)[-1] if severity else "Violation",
            "focus": str(report.value(result, SH.focusNode)),
            "path": str(report.value(result, SH.resultPath) or ""),
            "value": str(report.value(result, SH.value) or ""),
            "message": messages[0] if messages else "",
            "shape": str(report.value(result, SH.sourceShape) or ""),
            "component": str(report.value(result, SH.sourceConstraintComponent) or ""),
        })
    return found


def run_pyshacl(data_graph, shapes_graph):
    """Run the shapes in pyshacl; return its report graph."""
    try:
        from pyshacl import validate as shacl_validate  # a dependency of this engine only
    except ImportError:
        raise EngineUnavailable("the pyshacl engine needs the pyshacl package: uv run --with pyshacl python "
                                "scripts/validate_data.py ...") from None

    # No inference: a subclass matches through SHACL itself (sh:targetClass and sh:class follow rdfs:subClassOf in the data
    # graph, which holds the modules), and the shapes' queries name both terms of a rename instead of relying on a
    # sub-property (#395).
    _, report, _ = shacl_validate(data_graph, shacl_graph=shapes_graph, inference="none")
    return report


def java_major_version(text):
    """The major version in the output of `java -version` ('openjdk version "17.0.20"' -> 17, '"1.8.0_392"' -> 8), or None."""
    import re

    found = re.search(r'version "(\d+)(?:\.(\d+))?', text)
    if not found:
        return None
    major = int(found.group(1))
    return int(found.group(2) or 0) if major == 1 else major


def java_version(java):
    """The major version of the Java of `java` (None when `java -version` does not say)."""
    try:
        done = subprocess.run([java, "-version"], capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError) as error:
        raise EngineUnavailable(f"could not run {java} -version: {error}") from None
    return java_major_version((done.stderr + done.stdout).decode("utf-8", "replace"))


def java_command():
    """The java executable: on PATH, else under JAVA_HOME, at Java 17 or later. EngineUnavailable when there is none, or
    when it is older (Jena 5 needs Java 17)."""
    java = shutil.which("java")
    if not java and os.environ.get("JAVA_HOME"):
        for name in ("java", "java.exe"):
            candidate = Path(os.environ["JAVA_HOME"]) / "bin" / name
            if candidate.is_file():
                java = str(candidate)
                break
    if not java:
        raise EngineUnavailable("the Jena engine needs Java 17 or later on PATH (or under JAVA_HOME), and none was found: "
                                "install a Java runtime (docs/contribute/data-validation.md), or run with --engine pyshacl")
    major = java_version(java)
    if major is not None and major < JAVA_MIN:
        raise EngineUnavailable(f"the Jena engine needs Java {JAVA_MIN} or later, and {java} is Java {major}: install Java "
                                f"{JAVA_MIN} (docs/contribute/data-validation.md), or run with --engine pyshacl")
    return java


def jena_is_complete(home):
    """Whether `home` holds a complete Jena distribution: the files of JENA_REQUIRED, and every jar of lib/ opens as a zip
    (a truncated jar does not: its central directory, at the end of the file, is missing)."""
    home = Path(home)
    if not all((home / name).is_file() for name in JENA_REQUIRED):
        return False
    for jar in (home / "lib").glob("*.jar"):
        try:
            with zipfile.ZipFile(jar):
                pass
        except (OSError, zipfile.BadZipFile):
            return False
    return True


def jena_home(fetch=True):
    """The folder of the pinned Apache Jena: JENA_HOME if set, else .tools/jena/apache-jena-<version>, downloaded if missing
    or incomplete (jena_is_complete). An incomplete JENA_HOME is refused, never repaired."""
    if os.environ.get("JENA_HOME"):
        home = Path(os.environ["JENA_HOME"])
        if not jena_is_complete(home):
            raise EngineUnavailable(f"JENA_HOME is {home}, which is not a complete Apache Jena {JENA_VERSION} distribution "
                                    f"(it needs {', '.join(JENA_REQUIRED)}, and every jar of lib/ readable)")
        return home
    home = TOOLS_DIR / f"apache-jena-{JENA_VERSION}"
    if not jena_is_complete(home):
        if not fetch:
            raise EngineUnavailable(f"Apache Jena {JENA_VERSION} is not in {home}")
        fetch_jena(TOOLS_DIR)
    return home


def fetch_jena(folder, urls=JENA_URLS, sha512=JENA_SHA512):
    """Download the pinned Jena zip into `folder`, check its SHA-512 and unpack it there; return the unpacked folder.

    Each address is tried in turn; nothing is unpacked from a zip whose checksum does not match. The zip is unpacked into
    a temporary folder next to the target and moved into place only once the unpack has finished and jena_is_complete, so
    an interrupted unpack (Ctrl-C, a full disk) never leaves a folder that would be used."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    archive = folder / f"apache-jena-{JENA_VERSION}.zip"
    errors = []
    for url in urls:
        print(f"Downloading Apache Jena {JENA_VERSION} from {url}", file=sys.stderr)
        try:
            with urllib.request.urlopen(url, timeout=300) as response, open(archive, "wb") as out:
                shutil.copyfileobj(response, out)
        except OSError as error:
            errors.append(f"{url}: {error}")
            continue
        digest = hashlib.sha512(archive.read_bytes()).hexdigest()
        if digest != sha512:
            archive.unlink()
            errors.append(f"{url}: its SHA-512 is {digest}, not the pinned {sha512}")
            continue
        target = folder / f"apache-jena-{JENA_VERSION}"
        staging = Path(tempfile.mkdtemp(prefix=f".apache-jena-{JENA_VERSION}-", dir=folder))
        try:
            with zipfile.ZipFile(archive) as zipped:
                zipped.extractall(staging)
            unpacked = staging / target.name
            if not jena_is_complete(unpacked):
                raise EngineUnavailable(f"the Apache Jena {JENA_VERSION} zip from {url} does not hold a complete distribution")
            if target.exists():  # an incomplete folder an older run left
                shutil.rmtree(target)
            move_into_place(unpacked, target)
        finally:
            for attempt in range(20):  # the same brief lock as in move_into_place
                shutil.rmtree(staging, ignore_errors=True)
                if not staging.exists():
                    break
                time.sleep(0.25)
            archive.unlink(missing_ok=True)
        return target
    if archive.exists():
        archive.unlink()
    raise EngineUnavailable(f"could not download Apache Jena {JENA_VERSION}: " + "; ".join(errors))


def move_into_place(source, target, attempts=20):
    """Rename `source` to `target`. On Windows a folder just unpacked can be held for a moment by another process (a virus
    scanner, the indexer), which makes the rename fail with "access denied": it is tried again, for up to about 5 s."""
    for attempt in range(attempts):
        try:
            Path(source).replace(target)
            return
        except PermissionError:
            if attempt == attempts - 1:
                raise
            time.sleep(0.25)


def jena_java_args(home):
    """The JVM options and class path of every Jena run. Jena's own log configuration sends its log to stderr, so stdout
    holds only the report."""
    home = Path(home)
    return ["-Dlog4j2.configurationFile=" + (home / "log4j2.properties").as_uri(), "-Dfile.encoding=UTF-8",
            "-cp", (home / "lib").as_posix() + "/*"]


REPORT_START = ("@prefix", "@base", "PREFIX", "BASE", "[", "<", "_:")


# A line of Jena's log (its log4j2.properties): "HH:MM:SS LEVEL logger :: message".
JENA_LOG_LINE = r"^\d\d:\d\d:\d\d\s+(TRACE|DEBUG|INFO|WARN|ERROR|FATAL)\s+(\S+)\s+::"


def jena_errors(text):
    """The errors in what Jena wrote on stderr, each with the lines that follow it (a pattern, a stack trace).

    Jena reports an error evaluating a shape (a regular expression it cannot compile, an expression it cannot evaluate)
    as a WARN or ERROR line of its log and carries on, with exit code 0, so the report it then writes can be wrong: such a
    line is an error. So is an ERROR of any logger, and a Java exception. Its ordinary log is not: TRACE, DEBUG and INFO
    lines, and a WARN of the parser (riot) about the data, such as an ill-formed literal, which the shapes report on their
    own terms, as pyshacl does."""
    import re

    errors, current = [], None
    for line in text.splitlines():
        logged = re.match(JENA_LOG_LINE, line)
        if logged:
            level, logger = logged.groups()
            is_error = level in ("ERROR", "FATAL") or (level == "WARN" and logger != "riot")
            current = [line] if is_error else None
            if current:
                errors.append(current)
        elif "Exception" in line and not line.startswith((" ", "\t")) and current is None:
            current = [line]
            errors.append(current)
        elif current is not None and line.strip():
            current.append(line)
    return ["\n".join(lines) for lines in errors]


def check_jena_stderr(stderr):
    """Raise EngineFailed when Jena's stderr (bytes) holds an error (jena_errors); its ordinary log is ignored."""
    errors = jena_errors(stderr.decode("utf-8", "replace"))
    if errors:
        raise EngineFailed("Jena reported an error while it ran the shapes, so its results cannot be trusted:\n"
                           + "\n".join(errors)[-4000:])


def report_from_jena_output(text):
    """Parse Jena's Turtle report; any line written before it (a log line that reached stdout) is cut off."""
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith(REPORT_START)), None)
    if start is None:
        raise EngineFailed("Jena wrote no SHACL report:\n" + text[-2000:])
    with literals_as_written():  # a value is reported as the data holds it, as pyshacl reports it
        return Graph().parse(data="\n".join(lines[start:]), format="turtle")


def write_inputs(folder, data_graph, shapes_graph, name="data"):
    """Write the data as N-Triples and the shapes as Turtle into `folder`; return their paths."""
    data_file, shapes_file = Path(folder) / f"{name}.nt", Path(folder) / f"{name}.shapes.ttl"
    data_graph.serialize(destination=str(data_file), format="nt", encoding="utf-8")
    shapes_graph.serialize(destination=str(shapes_file), format="turtle", encoding="utf-8")
    return data_file, shapes_file


def run_jena(data_graph, shapes_graph):
    """Run the shapes in Apache Jena's SHACL validator (`shacl validate`); return its report graph."""
    java, home = java_command(), jena_home()
    with tempfile.TemporaryDirectory(prefix="adiro-shacl-") as folder:
        data_file, shapes_file = write_inputs(folder, data_graph, shapes_graph)
        # Jena reads a file name as an IRI, so a Windows path is given with forward slashes (C:/...), never backslashes.
        done = subprocess.run([java, *jena_java_args(home), "shacl.shacl", "validate",
                               "--shapes", shapes_file.as_posix(), "--data", data_file.as_posix()], capture_output=True)
    if done.returncode != 0:
        raise EngineFailed(f"Jena failed (exit {done.returncode}):\n" + done.stderr.decode("utf-8", "replace")[-4000:])
    check_jena_stderr(done.stderr)
    return report_from_jena_output(done.stdout.decode("utf-8"))


def run_jena_many(pairs):
    """Run Jena on many (data file, shapes file) pairs in one JVM; return one report graph per pair, in order.

    For the tests, which compare the engines on hundreds of graphs, where a JVM start per graph would cost 1-2 s each. It
    runs scripts/jena/ShaclBatch.java, which validates as `shacl validate` does, through Java's source launcher, so it
    needs a JDK (a JRE has no compiler)."""
    java, home = java_command(), jena_home()
    with tempfile.TemporaryDirectory(prefix="adiro-shacl-batch-") as folder:
        manifest, outputs, lines = Path(folder) / "batch.tsv", [], []
        for number, (data_file, shapes_file) in enumerate(pairs):
            out = Path(folder) / f"report-{number}.ttl"
            outputs.append(out)
            lines.append("\t".join((Path(shapes_file).as_posix(), Path(data_file).as_posix(), out.as_posix())))
        manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
        done = subprocess.run([java, *jena_java_args(home), str(JENA_BATCH), manifest.as_posix()], capture_output=True)
        if done.returncode != 0:
            raise EngineFailed(f"Jena batch failed (exit {done.returncode}):\n"
                               + done.stderr.decode("utf-8", "replace")[-4000:])
        check_jena_stderr(done.stderr)
        with literals_as_written():
            return [Graph().parse(str(out), format="turtle") for out in outputs]


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    public_hosts = None
    checks = None
    if "--checks" in argv:
        at = argv.index("--checks")
        if at + 1 >= len(argv):
            print("--checks needs a version of the checks, such as 2.0.0")
            return 2
        checks = argv[at + 1]
        del argv[at:at + 2]
        try:
            checks_release(checks)
        except FileNotFoundError as error:
            print(error)
            return 2
    engine = None
    if "--engine" in argv:
        at = argv.index("--engine")
        if at + 1 >= len(argv) or argv[at + 1] not in ENGINES:
            print(f"--engine needs one of: {', '.join(ENGINES)}")
            return 2
        engine = argv[at + 1]
        del argv[at:at + 2]
    if "--public-hosts" in argv:
        at = argv.index("--public-hosts")
        if at + 1 >= len(argv):
            print("--public-hosts needs a file")
            return 2
        public_hosts = read_public_hosts(argv[at + 1])
        del argv[at:at + 2]
    files = [a for a in argv if not a.startswith("-")]
    if not files:
        print(__doc__.strip().splitlines()[0])
        print("usage: validate_data.py [--engine jena|pyshacl] [--checks VERSION] [--public-hosts HOSTS.txt] DATA.ttl [DATA2.ttl ...]")
        return 2
    data = Graph()
    with literals_as_written():
        for name in files:
            data.parse(name)
    engine = engine or default_engine(checks)
    try:
        results = validate(data, public_hosts=public_hosts, checks=checks, engine=engine)
    except (EngineUnavailable, EngineFailed) as error:
        print(f"The checks did not run: {error}")
        return EXIT_NOT_RUN
    for r in results:
        print(f"[{r['severity']}] {r['focus']}: {r['message']}")
    violations = sum(1 for r in results if r["severity"] == "Violation")
    subjects = sum(1 for r in results if r["message"].startswith(LEFT_OUT))
    if subjects:
        left_out = sum(1 for s, _, _ in data if is_suite_iri(s))
        print(f"{left_out} triple(s) of the data about {subjects} subject(s) under the suite's namespace ({ADIRO}) were "
              "left out before the checks ran (warnings above).")
    print(f"{len(results)} result(s), {violations} violation(s) ({len(shape_files(release=public_hosts is not None, checks=checks))} shape file(s)), engine {engine}.")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
