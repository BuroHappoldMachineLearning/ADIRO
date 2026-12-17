"""Per-term exemptions of the compatibility diff (config/compat_exemptions.json, #498).

A listed change of a listed term counts at a lower level than its default; anything else is classified as before. The file
is validated, every report shows an exempted change with its reason, and the release cut uses and then removes the entries.
"""
import json
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import compat_diff as cd  # noqa: E402
import prepare_release as pr  # noqa: E402
from test_prepare_release import HEADER, make_repo  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
NS = "https://w3id.org/adiro/aec_x#"
REASON = "deprecated misread typo; no data or consumer uses it"


def entry(term="B", change="TERM_REMOVED", level="patch", **extra):
    return {"module": "aec_x", "term": NS + term, "change": change, "level": level, "reason": REASON, "issue": 493, **extra}


def exempt(repo, *entries):
    (repo / "config").mkdir(exist_ok=True)
    (repo / cd.EXEMPTIONS_FILE).write_text(json.dumps(list(entries), indent=2), encoding="utf-8")


def released_with(tmp_path, released_extra, src_extra=""):
    """A module whose last release had `released_extra` and whose src/ has `src_extra` instead."""
    repo = make_repo(tmp_path, src_extra)
    (repo / "versions" / "aec_x" / "1.0.0" / "aec_x.ttl").write_text(HEADER + released_extra, encoding="utf-8")
    return repo


def test_an_exempted_removal_counts_at_its_lowered_level(tmp_path):
    repo = released_with(tmp_path, ":B a owl:Class .\n")
    assert cd.analyze_module(repo, "aec_x")["required_bump"] == cd.BUMP_MAJOR  # the default
    exempt(repo, entry())
    res = cd.analyze_module(repo, "aec_x")
    assert (res["required_bump"], res["prospective_version"]) == (cd.BUMP_PATCH, "1.0.1")
    assert set(res["exempted"]) == {("TERM_REMOVED", NS + "B")}


def test_the_highest_level_of_the_other_changes_still_counts(tmp_path):
    repo = released_with(tmp_path, ":B a owl:Class .\n", ":C a owl:Class .\n")  # B removed (exempt), C added (MINOR)
    exempt(repo, entry())
    assert cd.analyze_module(repo, "aec_x")["required_bump"] == cd.BUMP_MINOR


def test_another_change_of_the_same_term_is_not_lowered(tmp_path):
    repo = released_with(tmp_path, ":p a owl:ObjectProperty .\n", ":p a owl:DatatypeProperty .\n")  # TYPE_CHANGED
    exempt(repo, entry("p"))  # only its removal is exempted
    res = cd.analyze_module(repo, "aec_x")
    assert res["required_bump"] == cd.BUMP_MAJOR and res["exempted"] == {}


def test_the_change_of_another_term_is_not_lowered(tmp_path):
    repo = released_with(tmp_path, ":B a owl:Class .\n:C a owl:Class .\n")  # B and C removed
    exempt(repo, entry("B"))
    res = cd.analyze_module(repo, "aec_x")
    assert res["required_bump"] == cd.BUMP_MAJOR and set(res["exempted"]) == {("TERM_REMOVED", NS + "B")}


def test_the_same_change_in_another_module_is_not_lowered(tmp_path):
    repo = released_with(tmp_path, ":B a owl:Class .\n")
    exempt(repo, entry())
    deltas = [("TERM_REMOVED", NS + "B")]
    assert cd.exempted_changes("aec_y", deltas, cd.load_exemptions(repo)) == {}


@pytest.mark.parametrize("bad, message", [
    ({"module": "aec_nope"}, "not a module in src/"),
    ({"change": "TERM_DELETED"}, "not a change type"),
    ({"reason": "  "}, "a reason is required"),
    ({"issue": "#493"}, "issue must be a GitHub issue number"),
    ({"term": "B"}, "not the full IRI"),
    ({"term": "https://w3id.org/adiro/aec_y#B"}, "not the full IRI"),
    ({"level": "major"}, "is not one of"),
    ({"change": "ANNOTATION_CHANGED"}, "does not lower it"),
    ({"surplus": 1}, "unknown keys"),
])
def test_an_invalid_entry_fails_loudly(tmp_path, bad, message):
    repo = released_with(tmp_path, ":B a owl:Class .\n")
    exempt(repo, {**entry(), **bad})
    with pytest.raises(ValueError, match=message):
        cd.load_exemptions(repo)


def test_a_missing_key_or_a_duplicate_fails(tmp_path):
    repo = make_repo(tmp_path)
    broken = entry()
    del broken["reason"]
    exempt(repo, broken)
    with pytest.raises(ValueError, match="missing"):
        cd.load_exemptions(repo)
    exempt(repo, entry(), entry())
    with pytest.raises(ValueError, match="a second entry"):
        cd.load_exemptions(repo)


def test_no_file_means_no_exemptions(tmp_path):
    assert cd.load_exemptions(make_repo(tmp_path)) == []


def test_every_report_shows_the_exemption_and_its_reason(tmp_path, capsys):
    repo = released_with(tmp_path, ":B a owl:Class .\n")
    exempt(repo, entry())
    res = cd.analyze_module(repo, "aec_x")
    cd.print_report(res)
    text = capsys.readouterr().out
    assert "TERM_REMOVED: B (exempted, counts as PATCH: " + REASON + " (#493))" in text

    base = tmp_path / "base"
    base.mkdir()
    (base / "aec_x.ttl").write_text(HEADER + ":B a owl:Class .\n", encoding="utf-8")
    md = cd.to_markdown([res], [cd.analyze_pr_change(repo, base, "aec_x")])
    assert "TERM_REMOVED — `B` — exempted, counts as PATCH: " + REASON in md  # the PR's change
    assert "Lowered on purpose by `config/compat_exemptions.json`" in md  # the forecast
    assert "**`1.0.1`** (PATCH)" in md


def test_an_entry_that_lowers_nothing_is_reported_as_stale(tmp_path):
    repo = make_repo(tmp_path)  # B is in neither the release nor src/: its removal is released
    exempt(repo, entry())
    results = [cd.analyze_module(repo, "aec_x")]
    stale = cd.stale_exemptions(results, cd.load_exemptions(repo))
    assert [e["term"] for e in stale] == [NS + "B"]
    assert "no longer lower any change" in cd.to_markdown(results, stale=stale)


def test_the_release_cut_uses_the_lowered_bump_names_it_and_removes_the_entries(tmp_path):
    repo = released_with(tmp_path, ":B a owl:Class .\n")
    exempt(repo, entry())
    (e,) = pr.plan(repo)
    assert (e["next"], e["bump"]) == ("1.0.1", "patch")
    assert "exempted by `config/compat_exemptions.json`: `" + NS + "B` (TERM_REMOVED, counts as PATCH)" in pr.body([e], repo)
    pr.apply_plan(repo, [e], "2026-12-17")
    assert cd.load_exemptions(repo) == []  # released: the entry lowers nothing any more


def test_a_held_module_keeps_its_entries(tmp_path):
    repo = released_with(tmp_path, ":B a owl:Class .\n")
    exempt(repo, entry())
    pr.consume_exemptions(repo, {"aec_other"})
    assert len(cd.load_exemptions(repo)) == 1


def test_the_repository_file_is_valid_and_every_entry_lowers_a_change():
    exemptions = cd.load_exemptions(ROOT)
    modules = sorted({e["module"] for e in exemptions})
    results = [cd.analyze_module(ROOT, m, exemptions) for m in modules]
    assert cd.stale_exemptions(results, exemptions) == []  # the cut removes them once released


def test_the_facade_typo_removals_count_as_patch():
    exemptions = [e for e in cd.load_exemptions(ROOT) if e["module"] == "adiro_facade_discipline"]
    if not exemptions:
        pytest.skip("the facade exemptions were released and removed by the cut")
    res = cd.analyze_module(ROOT, "adiro_facade_discipline", exemptions)
    assert {t.rsplit("#", 1)[1] for _, t in res["exempted"]} == {"Reflvet", "UMPC"}
    others = [d for d in res["deltas"] if d not in res["exempted"]]
    assert res["required_bump"] == max(cd.required_bump(others), cd.BUMP_PATCH, key=cd.BUMP_RANK.__getitem__)
