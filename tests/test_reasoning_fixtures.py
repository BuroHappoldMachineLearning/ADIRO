"""A reasoning fixture imports every module, so its properties parse as what they are (#348, condition 5; #376), and CI reasons over it."""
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


def test_the_reasoning_script_reasons_over_every_fixture():
    """CI reasons over the fixtures with the suite (consistency and the OWL 2 DL profile), and runs when one changes (#376)."""
    script = (ROOT / "scripts" / "run_reasoning.sh").read_text(encoding="utf-8")
    assert "for fixture in tests/fixtures/reasoning/*.ttl" in script
    for workflow in ("ontology-reasoning.yml", "reasoning-main.yml"):
        text = (ROOT / ".github" / "workflows" / workflow).read_text(encoding="utf-8")
        assert "tests/fixtures/reasoning/*.ttl" in text, f"{workflow} does not run when a reasoning fixture changes"
