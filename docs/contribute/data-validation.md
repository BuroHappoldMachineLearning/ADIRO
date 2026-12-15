# Data validation

ADIRO has two kinds of check, and they answer different questions.

- **The ontology** (the `.ttl` files in `src/`) says what exists: classes, properties and the axioms between them.
  It is written in OWL, which reasons under the *open-world assumption*: what is not stated is unknown, not false.
  Because of that, OWL cannot say "every drawing must have an author". A minimum cardinality would not report a drawing
  with no author; it would infer one that nobody extracted (see [#84, "Model detections, not idealised drawings"](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/84)).
- **The data validation files** (the `*.shacl.ttl` files in `data-validation/`) say what a complete, well-formed
  *dataset* must contain: the individuals an extraction pipeline produces for one drawing or a set of drawings. They are
  written in [SHACL](https://www.w3.org/TR/shacl/) (the *Shapes Constraint Language*), which checks data under
  closed-world rules: what is required and absent is reported.

The ontology is validated by `scripts/validate_ontology.py` and the reasoner. Data is validated by
`scripts/validate_data.py` against the files in `data-validation/`.

## What is in `data-validation/`

| File | Rules |
|---|---|
| `uc01-authorship.shacl.ttl` | A drawing has at least one recorded author (a warning); a drawing that records none is read as authored by its revisions' authors, so an author on a revision counts. Only the author is required: the checker and the approver are optional, and no rule reports their absence. It answers competency question CQ 4.4 of the UC-01 ORSD. |
| `uc01-dates.shacl.ttl` | Every `issueDate` is a well-formed `xsd:date`, or an `xsd:gYearMonth` for a month and year printed with no day, and nothing else ([#424](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424)): a plain string, a date and time (an `xsd:dateTime`, or an `xsd:date` written with a time), a year alone, an ill-formed value such as "2024-13" or "2024-02-30", a time zone beyond 14:00 or a year outside 0001 to 9999 is a violation. The lexical forms are stated as patterns, so Jena and pyshacl report the same values, and `validate_data.py` reads the data's literals as written (rdflib would otherwise rewrite `"2024-01-15T00:00:00"^^xsd:date` as `"2024-01-15"` before the check). It supports competency questions CQ 3.2 and CQ 3.3 of the UC-01 ORSD, which compare dates by their datatype and would leave out a value of another one. |
| `assertions.shacl.ttl` | The rules for a field assertion ([#187](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/187), [#220](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/220)): it has at most one acceptance status (`Pending`, `Accepted` or `Rejected`) and at most one outcome (`Empty`, `Illegible`, `NotPrinted`, `NotFound`, `Failed`, `Inconclusive` or `NotAttempted`), so an assertion both accepted and rejected is reported before it is promoted, and a different result is recorded as a different assertion; it has a value or an outcome, never both; an accepted assertion has an `acceptedBy`; an assertion that supersedes another is about the same subject and the same field kind, and no assertion supersedes itself, directly or through others ([#221](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/221)); a `NotAttempted` assertion's step records, with `prov:used` or `inferredFrom`, the assertion it depended on (a warning, [#353](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353)): without it the assertion reads like a value left out by design, which gets no assertion; the value of a type assertion (one whose field kind is promoted to `rdf:type`, such as `DetectedType`) is a class declared in the current ADIRO modules, recorded with `hasValueEntity`, so a misspelt class, an individual, `owl:Thing`, a literal or a class of a module that has left `src/` is reported before it is promoted ([#377](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/377); [Migrating from earlier modules](../migrating-from-aec.md) moves data to the current IRIs), and a deprecated class is a warning naming its replacement. A `Rejected` assertion is not checked: it is never promoted. This rule needs the modules loaded with the data (below). |
| `release/public-locations.shacl.ttl` | Run only for a public release (below): every address an ADIRO term records is on an allowlisted public host. |
| `configuration.shacl.ttl` | A configuration (`Configuration`) has exactly one content (`configurationContent`), as a string: it is identified by that content, so with none a step cannot be repeated and with two the configuration is ambiguous ([#237](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/237)). It supports competency question CQ 10.1 of the UC-01 ORSD. |
| `readings.shacl.ttl` | A text reading (`TextReading`, [#238](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/238)) reads exactly one region or page (`isReadingOf`), and has either one text (`readText`, a string with or without a language tag) or one outcome (`hasReadingOutcome`: `Empty`, `Illegible` or `Failed`), never both and never neither. It supports competency questions CQ 11.1 to CQ 11.3 of the UC-01 ORSD. |
| `frames.shacl.ttl` | The frames a model saw ([#239](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/239)): a frame has at most one `resolutionDpi`, a positive decimal, and covers at most one region (`coversRegion`, a `BoundingBox`); a kept image is an image of exactly one frame (`imageOf`); a pixel frame (unit `px`) with no resolution is a warning. It supports competency question CQ 10.4 of the UC-01 ORSD. |
| `runs.shacl.ttl` | The times of extraction runs and their steps ([#249](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/249)): a run or a step has at most one `prov:startedAtTime`, a run does not end (`prov:endedAtTime`) before it starts, and a step does not end (`adprov:inferredAt`) before it starts; a start or an end with no time zone is a warning, since it cannot be ordered against a time that has one (and a pair that cannot be ordered is reported as though out of order). It supports competency questions CQ 10.5 and CQ 10.6 of the UC-01 ORSD. |
| `steps.shacl.ttl` | What a step looks for ([#379](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/379)), as warnings: a region detection states at least one class it looks for (`looksFor`), and each value of `looksFor` is a class declared in an ADIRO module, so a misspelt class, an individual or `owl:Thing` is reported. CQ 11.4 of the UC-01 ORSD reads a page as searched for a title block only through a step that states `looksFor admeta:Titleblock`, so a region detection that states nothing, such as one recorded before the property existed, drops out of its answer: the warning names it. Warnings, so data recorded before the property existed still passes. |
| `file-source.shacl.ttl` | A file records where it was obtained from (`sourceLocation`), itself or through the files it was derived from (`prov:wasDerivedFrom`), as a warning ([#229](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/229)). It answers competency question CQ 9.5 of the UC-01 ORSD. |
| `uc03-composition.shacl.ttl` | The composition rules of the UC-03 reference expressions: an inline layout and drawing reference contains exactly one drawing identifier mention and at least one layout identifier mention; a reference symbol contains at most one drawing identifier mention; a drawing identifier mention has at most one accepted `denotesDrawingSheet` target. A warning, not a violation: no two layouts of a drawing (`hasLayout`, or `contains` to a `Layout`) have the same `layoutIdentifier`, since a reference to that number is then ambiguous; a drawing may legitimately print two series that both start at "1", so it is raised for review, once per drawing and duplicated number, naming the number. The numbers are compared without the white space around them, but with their case and leading zeros ([#358](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/358)). |
| `uc03-bare-mentions.shacl.ttl` | A drawing number printed on its own drawing without being part of a reference has no target in the UC-03 application profile; one with a `denotesDrawingSheet` to the drawing it is on, or to a drawing on the same page, is a warning ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)). The page is read from the graph's identities, not from the printed number; a drawing is a `DrawingSheet` or anything with a `hasLayout`, and a mention inside a reference at any depth is not bare. |
| `uc03-targets.shacl.ttl` | The rules of the target edges of a UC-03 reference and the assertions they are promoted from ([#355](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/355)): a drawing identifier mention has at most one accepted `ReferencedDrawingField` assertion in force; a `ReferencedLayoutField` target in force, and a `referencesLayout` edge, is a Layout (`admeta:hasLayout`) of the drawing the reference's drawing number names, which reports the layout targets left by a correction of the drawing; a `ReferencedLayoutField` assertion supersedes only one read from the same printed layout number. Run over the data together with the index the targets were linked against. |

A file holds the rules of one use case or one topic, and is named `<topic>.shacl.ttl`. The suffix names the technology;
a `.ttl` in the folder without it is never run, and a test reports it.

## Severity

Each shape states `sh:severity`:

- **`sh:Violation`**: the graph is malformed. The UC-03 composition rules are violations.
- **`sh:Warning`**: the graph is incomplete or suspicious but usable, for example a drawing with no recorded author. A warning
  is reported and never fails a run.

## Run the checks

```bash
uv run python scripts/validate_data.py path/to/data.ttl
```

The shapes run in [Apache Jena](https://jena.apache.org/)'s SHACL validator (below). The script merges the ontology modules of `src/` into the data graph as background, so a subclass counts as its superclass (a standalone drawing reference is
a drawing identifier mention), and a shape can ask which classes the suite declares (the value of a type assertion). Only the
modules say what the suite's terms are, so the script leaves part of the data out before the merge (below).
It exits with **0** when no result is a violation (a warning or an info never fails a run), **1** when a result is a
violation, **2** when the command line is wrong (an unknown `--engine`, a `--checks` release that does not exist), and **3**
when the checks did not run, so nothing is known about the data: the engine is not available or it failed (below).

### What the data may not state

The data describes drawings; it may not state anything about the vocabulary it is written in. Before the merge, the script
leaves out **every triple of the data whose subject is an IRI under `https://w3id.org/adiro/`**
([#420](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/420)). Merged with the modules, such a statement would change
what the shapes report:

- an `owl:Class` declaration would make a misspelt class, or one an older copy of the ontology in the same store still holds,
  pass as a class of the suite;
- an `adprov:mapsToProperty` on a field kind would change which assertions the type-assertion rule reads as type assertions;
- an `rdfs:subClassOf` on a class of the suite would change which nodes a shape targets;
- an `owl:deprecated` or a `dcterms:isReplacedBy` on a term would add, remove or change a deprecation warning.

A term of the suite as the object of a triple (`:d1 a admeta:DrawingSheet`) or as its predicate is data, and is kept. The whole
namespace belongs to the suite: an IRI the data mints under `https://w3id.org/adiro/` (a drawing named
`<https://w3id.org/adiro/my-project#d1>`, say) is left out like a term, so the drawing it names is not checked. Mint the IRIs of
the data in a namespace of its own. Only `https://` is the suite's namespace: an IRI under `http://w3id.org/adiro/` is the data's,
and is kept.

What is left out is reported as **one warning per subject**: its message starts with "Left out of the data before the checks
ran" and gives the number of statements left out and their predicates, for example "…: 2 statements, with
dcterms:isReplacedBy, owl:deprecated." (a predicate of a common vocabulary or of the suite by its prefixed name, any other by its
full IRI), its `path` is empty, and, since no shape produced it, so is its `shape`. One warning per subject, not per triple, so
data copied from a store that holds the ontology does not bury the other results under thousands of warnings. The command line
prints these with the other results and says how many triples, about how many subjects under the suite's namespace, it left out.
A warning never fails a run, but a check the data relied on, through a statement it may not make, now runs without it: remove
such statements from the data.

**Which releases leave out what.** A pinned release keeps giving the results it was released with, so it keeps its own filter.
The current shapes and every release of the checks **after 2.0.0** leave out every statement about an IRI under the namespace,
as above. **1.0.0 and 2.0.0** leave out only the `owl:Class` declarations the data makes of an IRI under the namespace, and report
nothing as left out: `--checks 1.0.0` and `--checks 2.0.0` run with that filter. The script decides by comparing the version with
2.0.0, so a later release needs no change to it.

The run uses no inference (`inference="none"`): a subclass already counts as its superclass through SHACL itself, since
`sh:targetClass` and `sh:class` follow `rdfs:subClassOf` in the data graph, which holds the modules; and the shapes name both
terms of a renamed term (`mapsToProperty|mapsToFieldProperty`) rather than relying on the sub-property between them. RDFS
inference gives the same results and is slower ([#395](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/395)).

**Against a release of the checks.** `--checks <version>` checks the data against a release instead of the current files: the
shapes of `versions/checks/<version>/shapes/`, with each module at the version the release's `manifest.json` names
(`testedWithModules`), read from its archived file `versions/<module>/<version>/<module>.ttl`
([#395](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/395)):

```bash
uv run --with pyshacl python scripts/validate_data.py --checks 2.0.0 path/to/data.ttl   # 2.0.0 runs in pyshacl (below)
```

A version recorded in a manifest is the module's `owl:versionInfo` in `src/` when the checks were released; `src/` may then have
held unreleased changes on top of that release, so the archived file is the released module, not necessarily the exact file the
checks were tested with. A release or a module version that is not in `versions/` is refused.

### The engine

`scripts/validate_data.py` runs the shapes in one of two SHACL engines, chosen with `--engine`
([#421](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/421)):

- **`jena`** (the default): Apache Jena's SHACL validator, version 5.6.0. Jena 5.6.0 needs **Java 17 or later** on `PATH` (or under
  `JAVA_HOME`; the reasoner check needs only Java 11), and the comparison of the engines in the tests needs a **JDK**, whose
  compiler runs its batch runner; how to install one is in `AGENTS.md` ("Local ontology reasoning"). Jena itself is
  downloaded on the first run into `.tools/jena/`, which git ignores, from Maven Central (or Apache's archive), and is unpacked
  only if its SHA-512 is the one Apache publishes for that version, into a temporary folder that becomes `.tools/jena/apache-jena-5.6.0`
  only once the unpack has finished and holds every file Jena needs, so an interrupted unpack is never used (an incomplete
  folder is fetched again). `JENA_HOME` points the script at a Jena already installed; an incomplete one is refused.
  Jena is licensed Apache-2.0; it is fetched when the checks run and is never part of this repository or of a release of the
  checks, which stays CC BY 4.0.
- **`pyshacl`**: the Python engine, for comparison and where Java cannot be installed. It needs the `pyshacl` package:

  ```bash
  uv run --with pyshacl python scripts/validate_data.py --engine pyshacl path/to/data.ttl
  ```

The two engines report the same results: `tests/test_data_validation_engines.py` runs both on every graph the other tests
check and on a synthetic drawing set, and fails on any difference in a result's severity, focus node, path, value, message,
shape or constraint component, counting duplicates. What the script leaves out of the data (above) is left out before either
engine runs and reported alike, and the comparison includes data that states things about the suite's terms. When the engine
cannot run (no Java, a Java older than 17, an incomplete Jena) or fails, the run stops with an error that says so and exit code
3; it never switches to the other engine on its own. Jena reports an error it meets while evaluating a shape (a regular
expression it cannot compile, say) in its log and carries on, so a run whose log holds one stops in the same way, rather
than report results that may be wrong; Jena's ordinary log lines, and its parser's warnings about the data, are ignored. A release of the checks published before the shapes were made portable (1.0.0 and 2.0.0) runs in
pyshacl unless `--engine` says otherwise: in Jena, its address rule reports every address and its messages write an IRI in angle
brackets.

**Run time.** Measured on one laptop, with the release shapes and every rule finding something, on synthetic drawing sets
(`scripts/benchmark_data_validation.py`, about 70 triples a drawing), Jena checks 160 drawings in about 4.5 s, 640 in about
11 s and 1,000 in about 16 s, start of the JVM included; building the merged graph in Python adds about 0.5 s, 3 s and 5 s.
pyshacl runs each SPARQL rule once per focus node and parses its query each time, so it takes about a minute for 40 drawings
and hours for a few hundred. The whole store can be checked at once with Jena; checking one drawing set at a time remains possible, and is
how to use pyshacl on more than a few drawings. To time the engines on your machine:

```bash
uv run python scripts/benchmark_data_validation.py 160 640 1000
```

## Check data before a public release

Data kept inside an organisation may name its own storage: an internal file's origin is its internal address, and a public
file copied there has that copy as a `storageLocation`. Data that is published names only public addresses. The shapes in
`data-validation/release/` check that, and run only when an allowlist of public hosts is given:

```bash
uv run python scripts/validate_data.py --public-hosts public-hosts.txt path/to/data.ttl
```

`public-hosts.txt` lists one host per line (`#` starts a comment); a host also allows its subdomains, so `loc.gov` allows
`tile.loc.gov`. Every `sourceLocation`, `sourcePage`, `storageLocation` and `acceptedUnder` on another host, or that is not a URL
with a plainly written host (a file path, or a backslash, a space or a line break in it), is a violation
([#229](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/229)). The release must drop or replace each one before
publishing; the check only reports them. Any `dvr:` term in the data itself is ignored, so the data cannot extend the allowlist. The list is supplied by
whoever releases the data and is not kept in this repository: it names public hosts only, so no internal host name has to be
written down anywhere.

The check covers the addresses ADIRO's terms record, not everything in a dataset. ADIRO publishes only its ontology; the data
is published by whoever produces it, and its publication step owns the rest:

- it mints the IRIs of its individuals so that they are not storage addresses (a `urn:` or a public namespace), because an IRI
  built from an internal path would publish that path;
- it checks the other literals and files it publishes (a manifest, a README) itself.

## Add a rule

1. Put the shape in the file of its use case or topic, or in a new `<topic>.shacl.ttl`. Give it a `sh:message` that says what is
   wrong in plain words, and an explicit `sh:severity`.
2. Add tests to `tests/test_data_validation.py`: a graph that conforms and one that breaks the rule, so the rule is shown to
   accept and to reject.
3. Say in the shape file's header, or in the use case's ORSD, which competency question or requirement the rule serves. A rule
   that no use case needs is not added.
4. Update this page if the file is new.

Write a SPARQL rule so that every SHACL-SPARQL engine gives the same results, not only the one the script runs
([#421](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/421)):

- `SELECT DISTINCT`: an engine may report one result per solution row, so two identical rows (both branches of a `UNION`
  matching, say) would be two results in one engine and one in another.
- A message that names an IRI names `STR(?value)`, bound to a variable of its own (`BIND (STR(?value) AS ?valueText)`, then
  `{?valueText}`): engines write a bare IRI in a message differently. `?value` itself stays the IRI, the result's `sh:value`.
- A regular expression follows the SPARQL grammar (XPath's), not Python's: inside a character class, `[` and `]` are escaped.
- Start each pattern from `$this`: put a pattern about a node bound to `$this` inside the branch that binds it, so an engine that
  evaluates a `UNION` branch on its own does not pair every node of the graph.

`tests/test_data_validation_engines.py` runs the new tests in both engines and fails when they differ.

The tests also check that every ADIRO term a shape names is declared by the ontology, so a renamed term cannot leave a shape
that silently matches nothing.

## Versioning and publication

The shapes and the UC-01 competency queries are released together as **the checks**, an artefact with its own version
([#240](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/240)). They are not an ontology module: a shape checks data
against several modules at once, so it cannot follow one module's version. A system that writes ADIRO data and tests it against
the checks pins one version of them, so a later change to a shape or a query never silently changes what its tests accept.

**What a release holds.** Each release is served under `https://w3id.org/adiro/checks/<version>/`:

| Path | What |
|---|---|
| `manifest.json` | The version, every file below, the version of each module in `src/` when the checks were released (the versions they were tested with, `testedWithModules`) and, from the release after 2.0.0, the address of each of those modules' released file (`moduleFiles`, such as `https://w3id.org/adiro/adiro_provenance/3.0.0/adiro_provenance.ttl`). |
| `shapes/<topic>.shacl.ttl` | Every shape file of `data-validation/`, as in the repository. |
| `shapes/release/<topic>.shacl.ttl` | The shapes that run only for a public release. |
| `queries/uc01/<name>.rq` | Each competency query recorded in the UC-01 ORSD (`cq-10-1.rq`, `promotion.rq`, …), as written there. |

Point at a file, such as `https://w3id.org/adiro/checks/1.0.0/manifest.json`, never at the bare version address. The queries are
written once, in the ORSD: the tests read them there, and `scripts/export_checks.py` copies each block whose first comment line
names it (`# CQ 10.1: …`, `# Promotion: …`) into its own file, and a test runs each of them. A SPARQL block with no such line is
an illustration and is not released: in the UC-01 ORSD, only CQ-I 1, which needs a reasoner.

**Load the modules with the data.** A release holds the shapes, not the ontology modules they read. Run the shapes with the
modules at the versions `manifest.json` names merged into the data graph: the files its `moduleFiles` lists (for a release that
has no such list, `https://w3id.org/adiro/<module>/<version>/<module>.ttl` for each entry of `testedWithModules`), or, in this
repository, `scripts/validate_data.py --checks <version>`. pyshacl's `ont_graph` is not enough: it carries only
the RDFS and OWL axioms, and loses a field kind's `mapsToProperty` and a deprecated class's `dcterms:isReplacedBy`, which
the type-assertion rules read. Without the modules a shape loses its subclass matches, and the rule on the value of a type
assertion (`assertions.shacl.ttl`) reports every type assertion, because no class is declared. Leave out of the data every triple
whose subject is an IRI under `https://w3id.org/adiro/`, as `scripts/validate_data.py` does
([What the data may not state](#what-the-data-may-not-state)), so that the data cannot change what the suite's terms are; with
release 1.0.0 or 2.0.0, leave out only the `owl:Class` declarations of such IRIs, as those releases do.

**Any SHACL-SPARQL engine.** A release holds the shapes and names no engine. From the first release after 2.0.0, its shapes give
the same results in Jena and pyshacl (above); 1.0.0 and 2.0.0 give the expected results in pyshacl only.

**What a version number means.** The checks follow SemVer, read from the point of view of the data being checked:

- **MAJOR**: a dataset that passed may now fail, or a query may answer differently for data that was valid before: a rule tightened or added at `sh:Violation`, a
  query changed so that it answers such data differently, a query removed, a file renamed or removed.
- **MINOR**: nothing that passed fails, and a query answers as before for data that was valid before (it may add answers for terms or links that are new, as CQ 7.3 did for the stages of other plans of work, [#466](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/466)): a rule loosened, a new query, a new rule at `sh:Warning`, a new public-release rule.
- **PATCH**: a message, a comment or the wording of a file, with the same results.

Record each change as an entry file, `changelogs/unreleased/checks/<issue>-<slug>.md`, in the pull request that makes it; the
file holds the entry under its section heading (`### Added`, `### Changed`, …), as for a module
([Writing a changelog entry](versioning/index.md#writing-a-changelog-entry), [#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431)), and the release
collects it into `changelogs/checks.md`. **Mark a MAJOR change `BREAKING:`** in its entry, as a module's changelog does
(`- **BREAKING: CQ 11.4 counts …**`): the version of the next release is read from the entries, MAJOR for an entry so marked,
MINOR otherwise for an entry under `### Added`, PATCH otherwise, since no tool can tell from the files whether a query answers
differently. The checks' Release PR, `release/checks-next`, holds every pending entry with the version they give, and stays a
draft while a module release is pending, because a release of the checks names the module versions it was tested with
([#453](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/453)); it is described in
[Releasing the checks](versioning/release-process.md#releasing-the-checks). Between releases the files in the repository
are the current state, and a pinned release does not change, including what it leaves out of the data
([Which releases leave out what](#what-the-data-may-not-state)).
