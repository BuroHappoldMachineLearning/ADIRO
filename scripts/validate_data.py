#!/usr/bin/env python3
"""
Validate ADIRO data against the data-validation shapes (#168).

The ontology (`src/`) says what exists; the files in `data-validation/` (SHACL, `*.shacl.ttl`) say what a complete,
well-formed DATASET must contain: the closed-world conditions that OWL cannot state (see docs/contribute/data-validation.md).
This script checks one or more RDF files, the individuals an extraction pipeline produced, against them.

    uv run --with pyshacl python scripts/validate_data.py DATA.ttl [DATA2.ttl ...]
    uv run --with pyshacl python scripts/validate_data.py --public-hosts HOSTS.txt DATA.ttl   # a public release

With --public-hosts, the release shapes in `data-validation/release/` run as well: they check that every address a file
records (sourceLocation, sourcePage, storageLocation) is on a host of the allowlist, one host per line in HOSTS.txt (a
host also allows its subdomains; `#` starts a comment). The allowlist is supplied by whoever runs the release; it is
not part of the repository (#229).

With --checks VERSION, the data is checked against a release of the checks instead of the current files (#395): the shapes
of `versions/checks/VERSION/shapes/`, with the modules at the versions its `manifest.json` names (`testedWithModules`), read
from `versions/<module>/<version>/<module>.ttl`. Without it, the shapes of `data-validation/` run with the modules of `src/`.

    uv run --with pyshacl python scripts/validate_data.py --checks 2.0.0 DATA.ttl

Exit code 1 when a result has severity Violation; a Warning or an Info is reported and never fails the run.
The ontology modules are read as background (merged into the data graph), so that a subclass counts as its superclass (a standalone reference
is a drawing identifier mention), and a shape can ask which classes the suite declares (the value of a type assertion, #377).
Only the modules declare ADIRO classes: an `owl:Class` declaration the data makes of an ADIRO IRI is left out, so a
misspelt class, an individual or a class an older copy of the ontology still holds does not pass as a class of the suite.
"""
import json
import sys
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


def validate(data, root=ROOT, public_hosts=None, checks=None):
    """Check an rdflib Graph; return a list of {severity, focus, path, message, shape} dicts, most severe first.

    public_hosts, a list of hosts, runs the release shapes as well, with that allowlist (None: not a release).
    checks, a version of the checks such as "2.0.0", runs that release's shapes with the module versions it names
    (None: the shapes of data-validation/ with the modules of src/)."""
    from pyshacl import validate as shacl_validate  # a dependency of this script only

    release = public_hosts is not None
    data = without_adiro_class_declarations(data)
    if release:
        data = with_public_hosts(data, public_hosts)
    # The modules are merged into the data graph, not passed as pyshacl's ont_graph: ont_graph carries only the RDFS and
    # OWL axioms, and loses what a shape reads beyond them, such as a field kind's mapsToProperty or a deprecated
    # class's dcterms:isReplacedBy (#377).
    data = data + load_ontology(root, checks)
    # No inference: a subclass matches through SHACL itself (sh:targetClass and sh:class follow rdfs:subClassOf in the data
    # graph, which holds the modules), and the shapes' queries name both terms of a rename instead of relying on a
    # sub-property (#395).
    _, results, _ = shacl_validate(data, shacl_graph=load_shapes(root, release, checks), inference="none")
    found = []
    for result in results.subjects(RDF.type, SH.ValidationResult):
        severity = results.value(result, SH.resultSeverity)
        found.append({
            "severity": str(severity).rsplit("#", 1)[-1] if severity else "Violation",
            "focus": str(results.value(result, SH.focusNode)),
            "path": str(results.value(result, SH.resultPath) or ""),
            "message": str(results.value(result, SH.resultMessage) or ""),
            "shape": str(results.value(result, SH.sourceShape) or ""),
        })
    rank = {"Violation": 0, "Warning": 1, "Info": 2}
    return sorted(found, key=lambda r: (rank.get(r["severity"], 3), r["focus"], r["message"]))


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
        print("usage: validate_data.py [--checks VERSION] [--public-hosts HOSTS.txt] DATA.ttl [DATA2.ttl ...]")
        return 2
    data = Graph()
    for name in files:
        data.parse(name)
    results = validate(data, public_hosts=public_hosts, checks=checks)
    for r in results:
        print(f"[{r['severity']}] {r['focus']}: {r['message']}")
    violations = sum(1 for r in results if r["severity"] == "Violation")
    print(f"{len(results)} result(s), {violations} violation(s) ({len(shape_files(release=public_hosts is not None, checks=checks))} shape file(s)).")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
