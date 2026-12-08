"""Interrupted runs, a run that continues another, and the runs of an extraction job (#249): CQ 10.5 and CQ 10.6.

How long a job or a step took is out of scope (Discussion #251), so no question asks it."""
import sys
from pathlib import Path

import pytest

pytest.importorskip("rdflib")
from rdflib import Graph, Namespace, URIRef  # noqa: E402
from rdflib.namespace import OWL, RDF, RDFS  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_uc01_competency_queries import ORSD, PREFIXES, recorded_query  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PROV = Namespace("http://www.w3.org/ns/prov#")
PROVENANCE = Graph().parse(ROOT / "src" / "adiro_provenance.ttl", format="turtle")


def test_was_informed_by_is_a_stub_with_no_axioms():
    assert (PROV.wasInformedBy, RDF.type, OWL.ObjectProperty) in PROVENANCE
    assert PROVENANCE.value(PROV.wasInformedBy, RDFS.isDefinedBy) == URIRef("http://www.w3.org/ns/prov#")
    assert not [p for p, _ in PROVENANCE.predicate_objects(PROV.wasInformedBy) if p in (RDFS.domain, RDFS.range, RDFS.subPropertyOf)]


# Job A: one run that completed. Job B: run B was interrupted, run C continued it and completed, run D continues C and is
# still running, across the end of a month; run B's times mix two time zones. Run F joined job B with the same settings
# after a run that was stopped before it recorded anything, so it continues no run; that run, G, recorded its start and its
# job, then failed before its first step. Job H's only run failed before its first step and was not restarted. Run E
# records no job: a job of its own.
JOBS = """@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:jobA a prov:Activity ; prov:startedAtTime "2026-10-28T09:00:00Z"^^xsd:dateTime .
:runA a prov:Activity ; dcterms:isPartOf :jobA ; prov:startedAtTime "2026-10-28T09:00:00Z"^^xsd:dateTime ; prov:endedAtTime "2026-10-28T09:30:00Z"^^xsd:dateTime .
:a1 a adprov:InferenceMeta ; dcterms:isPartOf :runA ; prov:startedAtTime "2026-10-28T09:00:10Z"^^xsd:dateTime ; adprov:inferredAt "2026-10-28T09:00:40Z"^^xsd:dateTime .
:a2 a adprov:InferenceMeta ; dcterms:isPartOf :runA ; adprov:inferredAt "2026-10-28T09:20:00Z"^^xsd:dateTime .

:jobB a prov:Activity ; prov:startedAtTime "2026-10-28T21:00:00Z"^^xsd:dateTime .
:runB a prov:Activity ; dcterms:isPartOf :jobB ; prov:startedAtTime "2026-10-28T22:00:00+01:00"^^xsd:dateTime .
:b1 a adprov:InferenceMeta ; dcterms:isPartOf :runB ; prov:startedAtTime "2026-10-28T21:00:00Z"^^xsd:dateTime ; adprov:inferredAt "2026-10-28T21:05:00Z"^^xsd:dateTime .
:b2 a adprov:InferenceMeta ; dcterms:isPartOf :runB ; prov:startedAtTime "2026-10-28T22:10:00+01:00"^^xsd:dateTime ; adprov:inferredAt "2026-10-28T21:12:00Z"^^xsd:dateTime .
:runC a prov:Activity ; dcterms:isPartOf :jobB ; prov:wasInformedBy :runB ; prov:startedAtTime "2026-10-28T23:00:00Z"^^xsd:dateTime ; prov:endedAtTime "2026-10-28T23:30:00Z"^^xsd:dateTime .
:c1 a adprov:InferenceMeta ; dcterms:isPartOf :runC ; adprov:inferredAt "2026-10-28T23:02:00Z"^^xsd:dateTime .
:runD a prov:Activity ; dcterms:isPartOf :jobB ; prov:wasInformedBy :runC ; prov:startedAtTime "2026-10-31T23:59:30Z"^^xsd:dateTime .
:d1 a adprov:InferenceMeta ; dcterms:isPartOf :runD ; adprov:inferredAt "2026-11-01T00:00:20Z"^^xsd:dateTime .
:runF a prov:Activity ; dcterms:isPartOf :jobB ; prov:startedAtTime "2026-11-02T08:00:00Z"^^xsd:dateTime ; prov:endedAtTime "2026-11-02T08:30:00Z"^^xsd:dateTime .
:f1 a adprov:InferenceMeta ; dcterms:isPartOf :runF ; adprov:inferredAt "2026-11-02T08:10:00Z"^^xsd:dateTime .
:runG a prov:Activity ; dcterms:isPartOf :jobB ; prov:startedAtTime "2026-11-02T07:55:00Z"^^xsd:dateTime .

:jobH a prov:Activity ; prov:startedAtTime "2026-11-03T08:00:00Z"^^xsd:dateTime .
:runH a prov:Activity ; dcterms:isPartOf :jobH ; prov:startedAtTime "2026-11-03T08:00:00Z"^^xsd:dateTime .

:runE a prov:Activity ; prov:startedAtTime "2028-02-28T23:00:00Z"^^xsd:dateTime ; prov:endedAtTime "2028-03-01T01:00:00Z"^^xsd:dateTime .
:e1 a adprov:InferenceMeta ; dcterms:isPartOf :runE ; adprov:inferredAt "2028-03-01T00:30:00Z"^^xsd:dateTime .
"""


def query(marker, data=JOBS):
    return list(Graph().parse(data=PREFIXES + data, format="turtle").query(recorded_query(marker)))


def local(value):
    return None if value is None else str(value).rsplit("#", 1)[-1]


def when(value):
    """A time as an instant in UTC, however the engine writes the time zone."""
    from datetime import timezone
    return None if value is None else value.toPython().astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def test_cq_10_5_lists_the_runs_with_no_end_their_last_work_and_who_continued_them():
    rows = {(local(r.run), when(r.lastWork), local(r.continuedBy)) for r in query("# CQ 10.5")}
    # the latest inferredAt is compared as an instant, whatever the time zone it is written in
    # runs G and H recorded no step, so they have no last work, and they are listed all the same
    assert rows == {("runB", "2026-10-28T21:12:00Z", "runC"), ("runD", "2026-11-01T00:00:20Z", None),
                    ("runG", None, None), ("runH", None, None)}


def test_cq_10_6_reads_each_job_from_is_part_of_with_each_run_and_the_run_it_continues():
    rows = {(local(r.job), local(r.run), when(r.end), r.completed.toPython(), local(r.continues)) for r in query("# CQ 10.6")}
    assert rows == {
        ("jobA", "runA", "2026-10-28T09:30:00Z", True, None),
        ("jobB", "runB", "2026-10-28T21:12:00Z", False, None),   # interrupted: measured to its last recorded step
        ("jobB", "runC", "2026-10-28T23:30:00Z", True, "runB"),
        ("jobB", "runD", "2026-11-01T00:00:20Z", False, "runC"),  # still running
        ("jobB", "runF", "2026-11-02T08:30:00Z", True, None),    # same settings after a run that recorded nothing
        ("jobB", "runG", None, False, None),                     # stopped before its first step: no end, not completed
        ("jobH", "runH", None, False, None),                     # a job's only run, stopped before its first step
        ("runE", "runE", "2028-03-01T01:00:00Z", True, None),    # no job recorded: a job of its own
    }


def test_neither_a_step_nor_a_job_is_ever_taken_for_a_run():
    runs = {local(r.run) for r in query("# CQ 10.6")}
    # steps record a start and jobs have runs, and neither is a run; runs G and H, with no step, are found through their job
    assert runs == {"runA", "runB", "runC", "runD", "runE", "runF", "runG", "runH"}


def test_no_question_asks_how_long_a_job_or_a_step_took():
    """Durations describe how the process performed, which is out of ADIRO's scope (Discussion #251)."""
    assert "# CQ 10.7" not in ORSD.read_text(encoding="utf-8")
