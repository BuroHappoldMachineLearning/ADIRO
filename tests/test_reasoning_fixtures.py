"""A reasoning fixture imports every module, so its properties parse as what they are (#348, condition 5; #376)."""
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph, URIRef  # noqa: E402
from rdflib.namespace import OWL  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = sorted((ROOT / "tests" / "fixtures" / "reasoning").glob("*.ttl"))
MODULES = {URIRef(f"https://w3id.org/adiro/{path.stem}") for path in (ROOT / "src").glob("*.ttl")}


def test_there_is_a_reasoning_fixture():
    assert FIXTURES


@pytest.mark.parametrize("fixture", FIXTURES, ids=lambda path: path.name)
def test_a_reasoning_fixture_imports_every_module(fixture):
    imported = set(Graph().parse(str(fixture), format="turtle").objects(None, OWL.imports))
    assert MODULES <= imported, f"{fixture.name} does not import {sorted(MODULES - imported)}"
