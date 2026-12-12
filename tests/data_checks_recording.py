"""Every graph the tests check with pyshacl, recorded for the comparison of the engines (#421).

The tests of the data checks run their graphs in pyshacl (conftest.py makes it their engine: a JVM start per graph would
cost Jena 1-2 s each). conftest.py records each run here, at the engine's door: the merged data graph and the shapes exactly
as the engine received them, and pyshacl's results. tests/test_data_validation_engines.py then runs Jena on all of them in
one JVM and requires the same results. Recording at the engine, not at validate(), means a test that changes what reaches
the engine (by patching a filter, say) is compared on what pyshacl actually checked.

A result is compared on its severity, focus node, path, value, messages, source shape and constraint component, and the
results of a graph are compared as a multiset, so a duplicate counts. A blank node is compared as "_:": the engines name
blank nodes differently (a property shape, a complex path, a node of the data), and the other fields still tell the results
apart.
"""
import atexit
import hashlib
import json
import os
import re
import shutil
import tempfile
from pathlib import Path

from rdflib import BNode, Literal
from rdflib.namespace import RDF

SH = "http://www.w3.org/ns/shacl#"
RECORD_DIR = "ADIRO_RECORD_DIR"  # set: record into this folder and write index.json there at the end of the session
RECORDINGS = []  # {"data": path, "shapes": path, "checks": version or None, "expected": [result key, ...]}
_state = {"folder": None, "shapes": {}}


def folder():
    if _state["folder"] is None:
        if os.environ.get(RECORD_DIR):
            _state["folder"] = Path(os.environ[RECORD_DIR]).resolve()
            _state["folder"].mkdir(parents=True, exist_ok=True)
        else:
            _state["folder"] = Path(tempfile.mkdtemp(prefix="adiro-recorded-checks-"))
            atexit.register(shutil.rmtree, _state["folder"], True)
    return _state["folder"]


def term_key(node):
    if node is None:
        return ""
    if isinstance(node, BNode):
        return "_:"
    if isinstance(node, Literal):
        return node.n3()
    return str(node)


def report_key(report):
    """The results of a report graph, one comparable tuple each (as lists, so they survive JSON), sorted."""
    from rdflib import URIRef

    keys = []
    for result in report.subjects(RDF.type, URIRef(SH + "ValidationResult")):
        def one(name):
            return term_key(report.value(result, URIRef(SH + name)))
        messages = sorted(str(m) for m in report.objects(result, URIRef(SH + "resultMessage")))
        keys.append([one("resultSeverity"), one("focusNode"), one("resultPath"), one("value"), messages,
                     one("sourceShape"), one("sourceConstraintComponent")])
    return sorted(keys, key=json.dumps)


def shapes_file(shapes_graph):
    """The file the shapes are written to, one per distinct set of shapes (blank-node labels ignored), so that Jena parses
    each set once."""
    text = shapes_graph.serialize(format="nt")
    canonical = "\n".join(sorted(re.sub(r"_:\S+", "_:", line) for line in text.splitlines() if line.strip()))
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]
    if digest not in _state["shapes"]:
        path = folder() / f"shapes-{digest}.ttl"
        shapes_graph.serialize(destination=str(path), format="turtle", encoding="utf-8")
        _state["shapes"][digest] = path
    return _state["shapes"][digest]


def record(data_graph, shapes_graph, report, checks, test):
    data = folder() / f"data-{len(RECORDINGS):04d}.nt"
    data_graph.serialize(destination=str(data), format="nt", encoding="utf-8")
    RECORDINGS.append({"data": str(data), "shapes": str(shapes_file(shapes_graph)), "checks": checks, "test": test,
                       "expected": report_key(report)})


def write_index():
    if os.environ.get(RECORD_DIR) and RECORDINGS:
        (folder() / "index.json").write_text(json.dumps(RECORDINGS), encoding="utf-8")


def read_index(path):
    return json.loads(Path(path, "index.json").read_text(encoding="utf-8"))
