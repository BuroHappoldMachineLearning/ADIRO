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

Exit code 1 when a result has severity Violation; a Warning or an Info is reported and never fails the run.
The ontology modules are read as background (merged into the data graph), so that a subclass counts as its superclass (a standalone reference
is a drawing identifier mention), and a shape can ask which classes the suite declares (the value of a type assertion, #377).
Only the modules declare ADIRO classes: an `owl:Class` declaration the data makes of an ADIRO IRI is left out, so a
misspelt class, an individual or a class an older copy of the ontology still holds does not pass as a class of the suite.

The engine (#421). By default the shapes run in Apache Jena's SHACL validator (`--engine jena`), which checks a drawing set of
1,000 drawings in seconds; pyshacl (`--engine pyshacl`) is kept for comparison, and gives the same results. Jena needs Java 17
or later on PATH; Jena itself (Apache-2.0) is downloaded on first use, at a pinned version checked against its SHA-512, into
the git-ignored `.tools/jena/` (JENA_HOME overrides it), and is never part of the released checks. Without Java the run stops
with an error; it never falls back to the other engine. A release of the checks published before the shapes were made
portable (#421) runs in pyshacl unless --engine says otherwise: its shapes give wrong results in Jena.

    uv run --with pyshacl python scripts/validate_data.py --engine pyshacl DATA.ttl
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

from rdflib import BNode, Graph, Literal, Namespace
from rdflib.namespace import OWL, RDF

ROOT = Path(__file__).resolve().parent.parent
SH = Namespace("http://www.w3.org/ns/shacl#")
SHAPES_DIR = "data-validation"
SHAPES_GLOB = "*.shacl.ttl"
RELEASE_DIR = "data-validation/release"
RELEASE = Namespace("https://w3id.org/adiro/data-validation/release#")
ADIRO = "https://w3id.org/adiro/"
CHECKS_DIR = "versions/checks"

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


class EngineUnavailable(RuntimeError):
    """The engine asked for cannot run here (no Java, no Jena). The run stops; it never switches to the other engine."""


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


def without_adiro_class_declarations(data):
    """A copy of the data graph without the triples that declare an ADIRO IRI an owl:Class.

    The classes of the suite are the ones its modules declare (the background); the data merged with them cannot add one (#377)."""
    graph = Graph()
    for triple in data:
        s, p, o = triple
        if not (p == RDF.type and o == OWL.Class and str(s).startswith(ADIRO)):
            graph.add(triple)
    return graph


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
    """The two graphs an engine runs on: (the data merged with the modules, the shapes).

    The data is filtered first (an owl:Class declaration of an ADIRO IRI is left out), and for a release run the allowlist
    is added to it, as data the release shapes query."""
    release = public_hosts is not None
    data = without_adiro_class_declarations(data)
    if release:
        data = with_public_hosts(data, public_hosts)
    # The modules are merged into the data graph, not passed as pyshacl's ont_graph: ont_graph carries only the RDFS and
    # OWL axioms, and loses what a shape reads beyond them, such as a field kind's mapsToProperty or a deprecated
    # class's dcterms:isReplacedBy (#377).
    return data + load_ontology(root, checks), load_shapes(root, release, checks)


def validate(data, root=ROOT, public_hosts=None, checks=None, engine=None):
    """Check an rdflib Graph; return a list of {severity, focus, path, value, message, shape, component} dicts, most severe
    first.

    public_hosts, a list of hosts, runs the release shapes as well, with that allowlist (None: not a release).
    checks, a version of the checks such as "2.0.0", runs that release's shapes with the module versions it names
    (None: the shapes of data-validation/ with the modules of src/).
    engine, "jena" or "pyshacl" (None: default_engine(checks)); both give the same results (#421)."""
    engine = engine or default_engine(checks)
    if engine not in ENGINES:
        raise ValueError(f"unknown engine {engine!r}: use one of {', '.join(ENGINES)}")
    data_graph, shapes_graph = prepare(data, root, public_hosts, checks)
    report = run_pyshacl(data_graph, shapes_graph) if engine == "pyshacl" else run_jena(data_graph, shapes_graph)
    return sort_results(results_from_report(report))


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


def java_command():
    """The java executable: on PATH, else under JAVA_HOME. EngineUnavailable when there is none."""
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
    return java


def jena_home(fetch=True):
    """The folder of the pinned Apache Jena: JENA_HOME if set, else .tools/jena/apache-jena-<version>, downloaded if missing."""
    if os.environ.get("JENA_HOME"):
        home = Path(os.environ["JENA_HOME"])
        if not (home / "lib").is_dir():
            raise EngineUnavailable(f"JENA_HOME is {home}, which holds no lib/ folder of an Apache Jena distribution")
        return home
    home = TOOLS_DIR / f"apache-jena-{JENA_VERSION}"
    if not (home / "lib").is_dir():
        if not fetch:
            raise EngineUnavailable(f"Apache Jena {JENA_VERSION} is not in {home}")
        fetch_jena(TOOLS_DIR)
    return home


def fetch_jena(folder, urls=JENA_URLS, sha512=JENA_SHA512):
    """Download the pinned Jena zip into `folder`, check its SHA-512 and unpack it there; return the unpacked folder.

    Each address is tried in turn; nothing is unpacked from a zip whose checksum does not match."""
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
        with zipfile.ZipFile(archive) as zipped:
            zipped.extractall(folder)
        archive.unlink()
        return folder / f"apache-jena-{JENA_VERSION}"
    if archive.exists():
        archive.unlink()
    raise EngineUnavailable(f"could not download Apache Jena {JENA_VERSION}: " + "; ".join(errors))


def jena_java_args(home):
    """The JVM options and class path of every Jena run. Jena's own log configuration sends its log to stderr, so stdout
    holds only the report."""
    home = Path(home)
    return ["-Dlog4j2.configurationFile=" + (home / "log4j2.properties").as_uri(), "-Dfile.encoding=UTF-8",
            "-cp", (home / "lib").as_posix() + "/*"]


REPORT_START = ("@prefix", "@base", "PREFIX", "BASE", "[", "<", "_:")


def report_from_jena_output(text):
    """Parse Jena's Turtle report; any line written before it (a log line that reached stdout) is cut off."""
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith(REPORT_START)), None)
    if start is None:
        raise RuntimeError("Jena wrote no SHACL report:\n" + text[-2000:])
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
        raise RuntimeError(f"Jena failed (exit {done.returncode}):\n" + done.stderr.decode("utf-8", "replace")[-4000:])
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
            raise RuntimeError(f"Jena batch failed (exit {done.returncode}):\n"
                               + done.stderr.decode("utf-8", "replace")[-4000:])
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
    for name in files:
        data.parse(name)
    engine = engine or default_engine(checks)
    try:
        results = validate(data, public_hosts=public_hosts, checks=checks, engine=engine)
    except EngineUnavailable as error:
        print(f"The checks did not run: {error}")
        return 2
    for r in results:
        print(f"[{r['severity']}] {r['focus']}: {r['message']}")
    violations = sum(1 for r in results if r["severity"] == "Violation")
    print(f"{len(results)} result(s), {violations} violation(s) ({len(shape_files(release=public_hosts is not None, checks=checks))} shape file(s)), engine {engine}.")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
