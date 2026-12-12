> **Frozen archive** ([#430](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/430)): the worklog entries written until 2026-12-12. Each new entry is a file of its own in [`docs/ai/worklog/`](worklog/), named `YYYY-MM-DD-<issue>-<slug>.md`; nothing is added to this file.

## 2026-12-11 - The title-block and reference terms cite the A/E/C Graphics Standard ([#426](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/426))

Decided on [#262](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/262) (the author's decision, recorded in the comment there): US entries are now cited in the Turtle, in `rdfs:comment`, in the form of the ISO and UK entries. The reason they were kept out, that the National CAD Standard is not public, does not apply to the public A/E/C Graphics Standard (ERDC/ITL SR-23-1, Release 2.2, 2023), and its clauses have been checked against the text. The "US entries" bullet of [#262](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/262) and its sub-issue list were changed to match; [#426](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/426) is a sub-issue of [#262](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/262).
- `adiro_drawing_metadata`: a sentence appended to the `rdfs:comment` of `DrawingSheet`, `Titleblock`, `RevisionTable`, `DrawingRevision`, `drawingTitle`, `drawingIdentifier`, `sheetSize`, `isAuthoredBy`, `isCheckedBy`, `isApprovedBy`, `assertsClient`, `assertsOriginator`, `revisionCode` and `issueDate`; a new `rdfs:comment` on `projectName`, `projectNumber`, `packageName`, `LayoutContentType` and `Table` (none before). The drawing-view terms `Layout`, `LayoutContentType`, `Section`, `Detail`, `Table`, `layoutIdentifier` and `layoutScale` get the ISO sentence drafted in [#268](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/268) followed by the US sentence, and `layoutTitle` the US sentence only ([#268](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/268) found no ISO field for a view's title); `layoutIdentifier` also names a sheet-grid coordinate such as 'B3'. `adiro_drawing_symbology`: a sentence on `ReferenceExpression`, `ReferenceSymbol`, `InlineLayoutDrawingReference`, `StandaloneDrawingReference`, `DrawingIdentifierMention`, `LayoutIdentifierMention` and `referencesLayout`. Only `rdfs:comment` text changes: no IRI, axiom, label or definition. The existing text of every comment is kept.
- Where the US practice differs, the sentence says so and nothing more: `issueDate` (the management block's date is the month and year of advertisement, the revision block's the month and year of release) and `isApprovedBy` (the revision block has no approval column).
- Checked against the standard before writing: every clause number, in the text and in Figures 2-9 and 5-28. Five sentences drafted earlier were corrected by that check: `DrawingSheet` (the standard defines the border sheet, not "sheet"), `layoutIdentifier` (the standard calls it the drawing block title identification), `InlineLayoutDrawingReference` (the text does not say one view per match line), `layoutTitle` (reworded to the standard's own term) and the `Layout` citation of §3.1.2, which is about orientation, not the definition of a view (replaced by §2.1.5).
- Verified: `validate_ontology.py` (all modules valid; the 70 undefined facade terms are the existing warning of [#87](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87)); the full test suite with the CI command plus `pyyaml` (903 passed, 2 skipped; without `pyyaml`, `test_workflow_tokens` fails locally on `main` too); `compat_diff.py` reads the change as annotation changes only (the MINOR it asks for comes from the pending layout field kinds, not from this change); `generate_docs.py` run, its pages included (the reordering it also produced in `docs/aec_drawing_metadata.html` is unrelated and was not kept). Not run: the reasoner (ROBOT/HermiT), which a comment change cannot affect.
- The ISO sentences of the view terms are those of the [#268](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/268) table whose clauses could be read: ISO 128-3:2022 §3.1, §3.2, §4.1 and §4.12 and ISO 7519:2025 §4.1.3 and §4.2 were read in the iTeh Standards sample pages (§5.7.6 of ISO 7519 from its contents list, ISO 9431:1990 cl. 4 from its sample). Changed against the [#268](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/268) draft: the `Layout` sentence no longer says it is not a layout "in ISO 5457's sense" (not checked here), the `Section` sentence paraphrases §3.1 and §3.2 instead of "cut face", and the clause numbers are added where the draft gave none.
- `Elevation` and `DrawingRevision` cite ISO 10209:2022 (§3.2.15 and §3.11.13), read on the ISO Online Browsing Platform. The ISO 128-3 Annex E clauses for `Elevation` are not cited: the annex is sold and was read only in unofficial copies. The `DrawingRevision` sentence states the difference: ADIRO also records a revision that has not been approved.
- Review of [PR #427](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/427) fixed on the branch: the ISO 10209 sentence of `DrawingRevision` rewritten in ADIRO's own words (it followed the standard's definition too closely; only the clause number and the term name stay); `Table` no longer cites ISO 7519:2025 §5.7.6 (read only as a contents-list heading) and cites §4.2 instead, as a type of whole drawing that a `Table` layout differs from, as `Detail` does; its A/E/C §6.1 sentence paraphrased; `projectName` and `projectNumber` name only what §2.1.10 gives, and `layoutTitle` cites §4.2.3 (§4.2.3.2 sets only the text format); "drawing" for "sheet" in four sentences in ADIRO's voice; bare issue numbers linked. The `Elevation` sentence (§3.2.15) is unchanged: the reviewer could not read that clause, and the author is asked to confirm it is a paraphrase. Validated, reasoner run with `ENFORCE=1`, docs regenerated.
- Deferred: `Plan` and `Perspective` (open in [Discussion #267](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/267), where the evidence is posted): they stay with [#268](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/268); the date a drawing prints as a month and a year only is [#424](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424); the VA Drawing Deliverable Requirements are not cited (outside the sources [#262](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/262) lists), which is why `isApprovedBy` says only what the revision block does.
- Next: [#268](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/268) settles `Plan` and `Perspective`; after [#424](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424) is decided, the `issueDate` comment may say how a month-and-year date is recorded.

## 2026-12-11 - Data checks: Apache Jena as the default engine, and portable shapes ([#421](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/421))

The implementation of the plan in the measurement report on #421 (engine decided by the maintainer: Jena 5.6.0, Java 17, default; pyshacl kept as a selectable engine).
- Shapes (PATCH, `changelogs/checks.md` Fixed): `[`/`]` escaped in the URL pattern of `release/public-locations.shacl.ttl`; `BIND (STR(?value) AS ?valueText)` and `{?valueText}` in the three messages naming an IRI (`TypeValueIsAClassOfTheSuite` class value, `TypeValueIsNotDeprecated`, `LooksForAClassOfTheSuite`); `SELECT DISTINCT` in all 13 SPARQL rules; `LayoutNumbersUniqueWithinADrawing` with each `layoutIdentifier` inside its `$this`-bound branch. Proof that pyshacl's results do not change: a throwaway script ran pyshacl with the old and the new shapes on the 188 graphs the tests check with the current shapes (recorded through the new conftest recorder; 5 more use `--checks`, whose archived shapes are unchanged) and on the synthetic set at 20 and 40 drawings: identical everywhere.
- Projection kept as is: pyshacl dedupes a SPARQL result only when the whole row is identical (its `_validate_sparql_query` compares `(this, path, value, other vars)`), so `SELECT DISTINCT` over the same variables is the exact equivalent; dropping the unused `?other`/`?layout`/`?drawing` would have changed pyshacl's counts. A test with three accepted drawing targets in force (6 results in both engines) pins it.
- `scripts/validate_data.py`: `--engine jena|pyshacl` (default jena; `default_engine()` gives pyshacl for `--checks 1.0.0|2.0.0`, whose shapes are not portable); `prepare()` (filter + allowlist + modules) shared by both engines; `results_from_report()` for both report graphs, and a result dict gains `value` and `component`; `run_jena` runs `shacl.shacl validate` on N-Triples data and Turtle shapes in a temp folder (forward-slash paths, Jena's own log4j2.properties so the log goes to stderr, and any line before the Turtle cut off anyway); `fetch_jena` downloads from Maven Central (archive.apache.org as fallback, much slower), checks the SHA-512 Apache publishes, unpacks into `.tools/jena/` (git-ignored), `JENA_HOME` overrides; `EngineUnavailable` without Java or pyshacl, the CLI prints it and exits 2, never switching engine. The summary line names the engine.
- `run_jena_many` + `scripts/jena/ShaclBatch.java` (Java source launcher, so a JDK): many graphs in one JVM, validated as `shacl_validate.exec()` does (loadGraph, `Imports.withImports`, `ShaclValidator.get()`, report written as Turtle); a shapes file parsed once.
- Tests: `tests/conftest.py` makes pyshacl the engine of the tests and records each pyshacl run at the engine (`tests/data_checks_recording.py`: merged data as N-Triples, shapes deduplicated, pyshacl's results as keys with blank nodes as `_:`); a `compares_engines` marker moves the comparison to the end of the session; run on its own it re-runs the four test files that check data in a subprocess with `ADIRO_RECORD_DIR`. `tests/test_data_validation_engines.py`: Jena = pyshacl on every recorded graph (one JVM), on the synthetic set at 16 drawings (all 13 SPARQL shapes give a result) and on the three-targets graph; plumbing tests (download checksum, log cut, no Java, CLI, pinning, workflows). Skipped without Java locally, fails in CI (`CI` set).
- CI: setup-java 17 in `tests.yml` (plus a cache of `.tools/jena`, key `jena-5.6.0`), the deploy's `test-docs` job (cache too) and the worklog bot's `merge` job (no cache: it runs the PR's code).
- `scripts/benchmark_data_validation.py`: the synthetic generator of the report, rebuilt (15 defects on drawings 0-14 of every 50) and an opt-in timing table; never in CI. Two runs here (Jena, engine seconds incl. JVM / build seconds): 160 drawings 4.4-4.5 / 0.4, 640 10.0-11.7 / 3.1-3.4, 1,000 16.0-16.6 / 4.8-5.3. pyshacl on the synthetic set: 20 drawings 27-30 s, 40 drawings 55-65 s, old and new shapes alike (the layout rewrite matters only at larger sizes; the per-node query parse dominates).
- Verification: full `pytest tests` as CI runs it: all pass except `test_workflow_tokens.py`, which needs pyyaml that the local `--with` list lacks (passes with `--with pyyaml`; unrelated, same on main). The comparison costs about 24 s in a full run (one JVM, every recorded graph) and 26 s for the synthetic set (pyshacl at 16 drawings). Not run: the reasoner (no .ttl of src/ changed).
- Docs: `data-validation.md` (engine section, run time, the portability rules under "Add a rule", any engine for a release), AGENTS.md data-validation bullet and the Java prerequisite, the script's docstring.
- #423 (#420) was still open: this branch keeps `without_adiro_class_declarations` inside `prepare()`; when #423 merges, its filter goes there and its `left_out_results` are added to the engine's results in `validate()` (with `value`/`component` keys).
- Merged `main` after #423 (merge commit) and fixed the review of the PR. Integration: `prepare()` applies the filter of the release that runs (`without_suite_statements` for the current shapes and > 2.0.0, the class-only filter for 1.0.0/2.0.0, both still module-level so #423's monkeypatch tests disable them) and returns `(data graph, shapes, left-out triples)`; `validate()` adds `left_out_results` to either engine's results before `sort_results`; callers updated (`compare_on`, the benchmark; `recorded_prepare` passes the tuple through). Conflicts: the script's docstring (both paragraphs), `validate()` (this branch's engine dispatch with #423's left-out results), `main()` (#423's left-out line, then the summary with the engine), `changelogs/checks.md` (both Changed entries, #420's MAJOR one first; the Fixed note says its fixes alone are a PATCH and the next release is MAJOR), this file (both entries). New comparison test: data stating things about suite terms (a superclass, a deprecation, a minted IRI) gives identical `validate()` results in both engines, the same three left-out warnings, and identical engine reports; #423's tests are recorded and compared like the rest. Review fixes: Jena's stderr is read even on exit 0 (`jena_errors`: a WARN of any logger but riot, any ERROR/FATAL, a Java exception; INFO/DEBUG and riot's data warnings ignored) and an error raises `EngineFailed` (also in the batch runner, where no recorded graph produced one); `EngineFailed`/`EngineUnavailable` exit 3 (`EXIT_NOT_RUN`; 2 stays the usage error, 1 violations), with `java -version` checked (>= 17) and a JENA_HOME checked complete (required jars, every jar opens as a zip); the download unpacks into a temp folder next to `.tools/jena/apache-jena-5.6.0` and is moved into place once complete, and an incomplete folder there is fetched again; AGENTS.md installs `openjdk-17-jdk-headless`, `need_jena(jdk=True)` skips the batch comparisons on a JRE (fails in CI); `data-validation.md` gives the exit codes and says Jena needs 17 (the reasoner 11) and the comparison a JDK. Each new test failed against a throwaway mutation of the fix (stderr ignored, failure not caught, no version check, incomplete JENA_HOME accepted, unpack straight into place, partial folder used, exit 2, left-out results dropped), reverted.
- Next: release the checks (the shape fixes), consider offering pyshacl the parse cache upstream.

## 2026-12-11 - Data checks: the data may not state anything about the suite's own terms ([#420](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/420))

Point 4 of #395, option (c), as decided in #420.
- `scripts/validate_data.py`: `without_suite_statements` replaces `without_adiro_class_declarations` and leaves out every data triple whose subject is an IRI under `https://w3id.org/adiro/` (an IRI the data mints there too), before the merge with the modules, in the default run and with `--checks`. Reporting: what is left out is one result of `validate()` per subject (`left_out_results`), severity Warning, focus the subject, no path, message `LEFT_OUT` + the number of statements and the sorted distinct predicates (prefixed for rdf, rdfs, owl, skos, dcterms and the suite's prefixes, else the full IRI in angle brackets), e.g. `…: 2 statements, with dcterms:isReplacedBy, owl:deprecated.`, shape empty; `main()` prints them with the rest and adds a line with the number of triples and of terms left out. Chosen over a separate return value so every caller of `validate()` sees them with no signature change, and over a Violation because the data still checks (a warning never fails a run).
- Tests (`tests/test_data_validation.py`): each case of the issue (`mapsToProperty` on `DrawingTitleField`, `rdfs:subClassOf` on `Titleblock`, `owl:deprecated` + `isReplacedBy`, an extra `isReplacedBy`) and a drawing minted under the namespace, each run with the filter disabled (`before`, monkeypatched) and as the script runs (`after`): the result differs before and not after; the subclass case with `--checks 2.0.0` too; the minted-IRI case also shows passing data that now fails (a layout target). IRIs outside the namespace (`adiro-data/`, `adirox/`, a prefixed name, a blank node) are kept; the CLI prints the left-out lines. A throwaway script ran the five cases through `origin/main`'s `validate_data.py`: each changed the old result (not committed).
- The type-assertion test graphs no longer declare `adprov:DetectedType` (in `adiro_provenance` since #382; the declaration is now left out and reported); `test_without_the_modules_every_type_assertion_is_reported` gives the kind's mapping itself, since it runs without the modules.
- Docs: `data-validation.md` "What the data may not state"; the comment of `assertions.shacl.ttl`; `changelogs/checks.md` Changed, MAJOR.
- Decided with the maintainer, in review: one warning per subject, not per triple (the first version of this PR reported each triple). Data copied from a store that holds the ontology would otherwise give thousands of warnings that bury the real ones; per subject still names each term and the predicates the data used. Test `test_what_is_left_out_is_one_warning_per_subject_listing_every_predicate` (two terms, five statements on one, one with a predicate outside the common prefixes; plus the CLI's counts), and the deprecation case now expects one warning naming both predicates; a throwaway mutation reporting per triple failed both, reverted.
- Review of the PR (one medium, one minor; both decided with the maintainer): a pinned release keeps its released results, so `--checks 1.0.0` and `--checks 2.0.0` keep the class-only filter (`without_adiro_class_declarations`, as on main, no warnings) and the new filter runs for the current shapes and every release after 2.0.0 (`leaves_out_every_suite_statement`, a version comparison with `FILTER_ALL_AFTER = "2.0.0"`, no list of versions). A throwaway script ran the #420 cases, a class declaration and the fixture through `origin/main`'s `validate_data.py` and this branch's with `--checks 1.0.0` and `2.0.0`: identical results (blank-node ids aside). Tests: the superclass case with 1.0.0/2.0.0 is unchanged and reports nothing left out; the version comparison (2.0.1, 2.10.0, 3.0.0, 10.0.0 new; 1.0.0, 1.9.9, 2.0.0 old); a simulated release 3.0.0 (a copy of 2.0.0 in a temp `versions/checks/`) uses the new filter; mutation `>` to `>=` failed two tests, reverted. The reasoning fixture `type-assertion.ttl` now mints its IRIs under `https://example.org/adiro/type-assertion` (the repository's test-data convention), with a test that no fixture has a subject under the namespace; the summary line says "subject(s) under the suite's namespace (https://w3id.org/adiro/)"; an `http://w3id.org/adiro/` subject is recorded as kept (test, one clause in the docs). Left-out results carry `value` and `component` (empty) too.
- Next: #421 (speed) changes the same function; keep the reporting as is.

## 2026-12-11 - The suite ORSD and the use-case ORSDs name each other: a Suite ORSD CQ column in UC-01, UC-06 and UC-07, and an "Answered by" line under every suite CQ ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86))

Option C of #86, finished for the use cases other than UC-03 (which PR [#422](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/422) did), and the reverse direction added. Branched from [#422](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/422)'s branch, which renamed the suite ORSD to v1.8; it is not merged, so this keeps v1.8 and extends its history entry (if it merges first, the suite ORSD needs v1.9 and a rename).
- UC-01 §4: a Suite ORSD CQ column on all eleven groups and Group I, and a sentence at the head of §4. Title-block value questions answer CQ 1.1 in part; CQ 3.4 (the revision table read from) and CQ 1.4, 1.6, 1.7 (a layout's scale against its drawing's) none, after review: too weak a link to CQ 1.2 and CQ 4.2; CQ 2.4, 4.4 (closed-world author check), 8.4 CQ 2.3 in part; CQ 10.1 CQ 4.4, 10.3 CQ 4.4 in part (its query reads no rule, so not CQ 3.4), 10.4 CQ 3.1 in part; the rest none. `unreleased/86-suite-orsd-cq-column.md` (MINOR).
- UC-07 §4: the column and a sentence. CQ 3.3 answers CQ 1.3, the facing-direction filters and totals (3.1, 3.2, 5.1, 5.2, CQ-I 1-3) CQ 1.3 in part, CQ 2.3 CQ 1.2, CQ 1.2 (scale ratio) CQ 1.1 in part; length-only questions none. `unreleased/86-suite-orsd-cq-column.md` (MINOR).
- UC-06 §4: the column and a sentence. CQ 1.2 and 2.2 answer CQ 1.2 in part; nothing answers CQ 5.2, since `Material` and `HazardClassification` are UC-06's own classes. UC-06 has no version history section, so `use_case_versions.py` cannot number an `unreleased/` entry for it, and adding the section would fail `check` (it changes the history headings): the change is unversioned and has no marker; raised in the PR.
- Suite ORSD v1.8: an "Answered by" sub-bullet under every CQ of §b, a sentence before CQG 1, the note under §b rewritten (how the two levels meet; what is open: the numbering collision, the CQs no use case answers, 2.1, 2.2, 3.2, 3.3, 5.1, 5.2, and Decision 2), and the v1.8 history entry.
- UC-01 CQ 3.5 and 3.6 were rewritten by PR [#419](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/419) (merged, UC-01 v0.33); their rows keep its wording, with this PR's `—` cells. The mapping is a judgment the maintainer reviews in the PR.
- Review fixes (review on #425, 3 medium, 3 minor): merged #422's branch (with `main` and #419 in it); the Group 3 conflict resolved as above, the suite ORSD note kept in this PR's form, and #422's CQ 3.3 mapping carried into the *Answered by* lines (CQ 4.1 adds UC-03 CQ 3.3; CQ 4.3 is UC-03 CQ 3.3 in part). UC-01 cells now follow the §4 rule, reworded: CQ 2.1, 2.2, 8.1 and CQ-I 3 read only the filing (`belongsToProject`, `belongsToPackage`) or layout classes, CQ 1.1 (in part) to `—`; CQ 7.2 and 11.2 read title-block values, `—` to CQ 1.1 (in part); CQ 8.2 keeps CQ 1.1 (in part), since it reads the status as CQ 7.1 does. The closed-world checks CQ 1.5, 1.6 and 4.4 answer CQ 2.3 in part, the plain queries CQ 3.5 and 4.5 none (UC-01's own words, §2.2, §4 and v0.32), stated once in §4. UC-01 CQ 10.1 and UC-03 CQ 5.2 answer CQ 4.4 in part (one field, one kind of result), so CQ 4.3 and 4.4 have no full answer; UC-03 `unreleased/86-suite-orsd-cq-column.md` (MINOR). Suite ORSD *Answered by* lines and v1.8 history follow. UC-06 still has no version record: left to the maintainer, noted on the PR.

## 2026-12-11 - UC-03: a recorded query for every CQ of Groups 1-4 and I, and the Suite ORSD CQ column for them ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86))

Of the UC-03 competency questions, only CQ 4.2 of Groups 1-4 had a recorded query; CQ 2.1 and CQ 3.3 had untested examples, and the others none. Groups 5-7 named the Suite ORSD CQ each answers; Groups 1-4 and I did not, and the Suite ORSD still said that no use-case ORSD claims CQG 2, 3 or 4.
- UC-03 ORSD §5: recorded queries for CQ 1.1-1.4, 2.1, 2.2, 3.1-3.3, 4.1, 4.3, CQ-I 1 and CQ-I 2, with a paragraph on what they share (query layer only; the drawing-to-reference path of Groups 5-7; `?drawing admeta:hasLayout ?layout . ?layout (contains|hasReferenceSymbol)+ ?reference` from the target side, so a layout is never returned as a drawing; content type through `hasLayoutContentType|hasProperty`, since UC-01/FR 6 attaches it with `hasProperty` and the `Layout` cardinality is on it (a test with `hasProperty` data and a status-code distractor fails with `hasLayoutContentType` alone); a project by `projectName|projectNumber`, since a title block may print only one (a test with a project that has only a number fails with `projectName` alone); `ReferenceSymbol` only when the question is about symbols). After review in the session: CQ 4.1 shown for GA-001 (its question names no drawing); CQ 4.3 lists only numbers in a reference, as CQ 7.1, so an empty drawing is always a missing link (the title block's own number was listed with none); a note under CQ 1.2 that only accepted types count and CQ 7.5 lists the rest. §4: a Suite ORSD CQ column for Groups 1-4 and I (CQG 4), CQ 3.3 says "drawings". §2.1: the assertion kinds, `DetectedType` and `LayoutFieldScheme`, and the blank line that split the table removed. §6 and §8 follow. `unreleased/86-cq-groups-1-4-queries.md` (MINOR).
- Suite ORSD v1.8 (renamed, links in README, docs/index.md, mkdocs.yml, generate_docs.py): the note under §b says UC-03 names the suite CQ of each question, and what is left of the gap.
- The UC-03 page in plain words and the use-case README no longer say these questions have no query.
- Tests: `tests/test_uc03_competency_queries.py`, one network of six drawings in two projects for all the new queries, with the distractors each must exclude (inline and standalone references, a symbol to the drawing's own layout, a title-block drawing number, layouts of the same number on other drawings, a project Y drawing). Mutation checks, each caught by its test: CQ 3.3 without its filter, CQ 3.3 starting the incoming side from any node (returns a layout), CQ 1.1 through `hasReferenceSymbol` only, CQ-I 1 without the section check, CQ 4.1 from any container, CQ 4.1 unscoped, CQ 4.3 with bare numbers.
- Review fixes (review on #422, 2 medium, 1 minor): the incoming side of CQ 2.2, 3.2, 3.3 and CQ-I 2 now reads the outgoing path `(hasLayout|contains|hasReferenceSymbol)+` from a node with `drawingIdentifier|hasLayout` (CQ-I 2: `belongsToProject`; all three have domain `DrawingSheet`), so a symbol held through a note and a layout attached with `contains` are found from both drawings; CQ 3.2 returns a node stated with `hasLayout` or typed `Layout`; a target layout stays the one stated with `hasLayout`, as in CQ 4.2 and Groups 5-7. A new test with E-500 (symbol through a note), F-600 (layout through `contains`) and a drawing set fails on the previous queries. NETWORK gained D-400, F-600, z3, inl3 and std2, so the 10 mutations the review reported surviving are caught; 47 one-edit mutations of the new queries in all, every one caught. CQ 3.3 maps to suite CQ 4.1, and CQ 4.3 in part (one link; CQ 4.3 asks for every drawing reachable), in the §4 row, a CQ 3.3 note and the Suite ORSD v1.8 note.
- Not done: #378 is not listed in §8, since its UC-03 part (the §2.1 design note on a detection's type) landed in v0.18 and it stays open for UC-01 only; UC-01 still has no Suite ORSD CQ column.

## 2026-12-11 - UC-01 CQ 3.5 and CQ 3.6 read only the drawing's own issue date ([#401](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/401))

The design agreed for the issue-date CQs: they follow CQ 4.4 and CQ 4.6 with `IssueDateField` and `issueDate` in place of the author, but with no path through the revisions. The issue date of a drawing is the date of its current issue; an earlier revision's date does not say when the current issue was made, and ADIRO records no order of revisions, so "the latest revision's date" cannot be queried. As merged in [#404](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/404) (and numbered v0.32), both queries counted a revision's date.
- Changed: UC-01 ORSD §4: CQ 3.5 filter `FILTER NOT EXISTS { ?drawing admeta:issueDate ?date }`; CQ 3.6 the same filter and `?assertion adprov:assertedAbout ?drawing` (the `(admeta:hasRevision)? ?subject` path and the `?subject` column dropped; no consumer in the repo read it); the two table rows and the note under the queries; `unreleased/401-issue-date-own-only.md` (MAJOR, two CQs re-scoped; v0.32 was already numbered, so a new entry and `Unreleased` markers, not an edit of v0.32); the checks changelog's unreleased entry reworded. §6 names no `hasRevision` for CQ 3.5/3.6 (its `hasRevision` row says CQ 3.x, still true of CQ 3.1/3.3).
- Tests first: CQ 3.5 must list a drawing dated only through a revision; CQ 3.6 must not read an assertion about a revision (`viaRevision` is now `NotProcessed`); `revisionDated` is listed with reason `Illegible`. They failed against the merged queries (3 failures), pass after.
- Verified: the four test files the change touches; `use_case_versions.py check --base origin/main`; mutation: re-adding `|(admeta:hasRevision/admeta:issueDate)` to each filter, and the `(admeta:hasRevision)?` path in CQ 3.6, each fails a test.
- Review fixes (review on [#419](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/419)): the note under the CQ 3.5/3.6 queries now says that, when the title block prints its date only in an issue / revision table, the extraction records the current issue's date (the latest dated row) as an `IssueDateField` assertion about the drawing itself, which the promotion turns into its `issueDate`; added to the `unreleased/` entry. The queries are unchanged, so no new test and no checks-changelog change. The reversal of [#401](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/401)'s proposed answer (a revision row's date counts) is recorded in a comment on [#401](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/401).
- Next: the queries reach the checks release with the next one.

## 2026-12-11 - UC-01 and UC-03 in plain words, with annotated examples; the use-case README's status is current ([#92](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/92))

#92 (from the 2026-09-25 workshop) asked for explanations of each use case for readers new to ontologies, with annotated examples, UC-03 first. Narrowed, with the maintainer, to one page per use case built round one synthetic scenario, for the two use cases implemented in the suite (UC-01 and UC-03); this PR does both and closes #92. UC-06 and UC-07 are draft ORSDs and UC-02, UC-04, UC-05 have none, so they have nothing settled to explain yet; a page follows each when its ORSD is aligned.
- `docs/specification/use-cases/UC-01/uc01-in-plain-words.md`: one synthetic drawing, ST-101 (a full title block and two layouts: a framing plan at the drawing's 1:50 and an external wall detail with its own 1:5), call-outs A-F (number and revision, title, scale, revision table, people, a layout's own scale), the four steps (find and read, recognise the field, propose and accept, become a fact), eight CQs in plain words, a glossary; first in the UC-01 navigation, linked from the README and from the UC-03 page.
- `docs/specification/use-cases/UC-03/uc03-in-plain-words.md`: the problem, one reference followed end to end over two synthetic drawings (GA-001 with a detail marker "3 / S601" and a note "SEE DETAIL 3/S601"; S601 with four captioned details), lettered call-outs A-D, the five steps (index, find, look up, propose and accept, link) with each term linked to its entry, six CQs in plain words, a glossary and links onward. First in the UC-03 navigation; linked from the use-case README.
- `scripts/use_case_illustrations.py` draws the two images with the helpers of `synthetic_example_images.py` (fictional content, accent call-outs, small, no metadata) into `docs/specification/use-cases/UC-03/images/`. `tests/test_use_case_illustrations.py`: each committed image is shown by a page with a describing alt text, small and clean (runs without matplotlib, which CI does not install); with matplotlib, the script draws each committed image.
- `docs/specification/use-cases/README.md`: "Current Status (as of 2026-07-08)" replaced by current, dateless facts (UC-06/UC-07 are drafts, not "completed"; per-module SemVer, not "V1 through V4.x"; the CQs have tested queries; UC-03's three deferred issues linked); "Next steps" says the queries already run on small data and the next phase is the curated A-Box of #22. The deploy-managed cells are untouched.
- Verified: the new tests; `mkdocs build` (no warning for the page or the README; images and term links resolve; the page is in the nav); the full suite: the only failures are pre-existing local ones (`test_internal_names` from an agent worktree under `.claude/worktrees`, `test_pr_guidance` base-diff on Windows, and the synthetic-image comparison, which needs matplotlib and also fails on main).
- Review of the PR (one medium): "each with a query" was not true. Of the CQs, UC-01 has 25 with a recorded query and 23 without, UC-03 14 with and 12 without (7.4 is a data check). Both pages now say many have one, with a "Recorded query" column in their tables (UC-03's adds CQ 4.2, which has one); the glossary and the README (status and next steps) say which questions have queries and that the others have none yet. Whether every CQ should get a recorded query is a question for a follow-up issue.
- Next: a page in plain words for each later use case once its ORSD is aligned.

## 2026-12-11 - Data checks: how validate_data.py loads the modules with the data ([#395](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/395))

One answer per point of #395:
1. Guard: `test_no_shape_reports_the_modules_themselves` runs every shape, the release ones too (empty allowlist: the modules record no address), on the merged `src/` modules alone and expects nothing; the same for each release of the checks with its own modules. A throwaway shape targeting `skos:Concept` (not committed) made it fail.
2. `validate_data.py --checks <version>`: the release's shapes (`versions/checks/<v>/shapes/`) with the modules its manifest names, from `versions/<module>/<version>/`; default unchanged (current shapes, `src/`). Tests, docs, changelog (MINOR).
3. Recommended and done (small): the manifest names each module's released file (`moduleFiles`, `https://w3id.org/adiro/<m>/<v>/<m>.ttl`, checked to resolve) from the next release; no copies of the modules and no loader code in the release (the code is GPL, the checks CC BY, and the modules are already served at those addresses). Open for the maintainer.
4. Not implemented, recommendation in the PR: leave out every triple whose subject is an IRI under `https://w3id.org/adiro/` (statements about the suite's terms), not only `owl:Class` declarations. The shapes read from the modules `owl:Class`, `owl:deprecated`, `dcterms:isReplacedBy`, `mapsToProperty` and `rdfs:subClassOf`, and data can add each of them about a suite term today. It could make data that passed fail (a data-made subclass axiom on an ADIRO IRI), so MAJOR by the checks' rules: a maintainer decision.
5. Already done by #398: the type rules read `mapsToProperty|mapsToFieldProperty` (and both kind properties and classes); now pinned by a test of the four combinations.
6. `inference="none"` is right: subclass matches come from SHACL's own `rdfs:subClassOf` reading of `sh:targetClass`/`sh:class` on the merged graph; RDFS inference gave identical results on synthetic data (5 and 20 drawings) and was slower (5.1 s vs 2.0 s; 24.4 s vs 16.1 s). Cost: synthetic drawings of 38 triples each, whole run: 10 drawings 6.0 s, 20 16.9 s, 40 48.3 s, 80 213 s, 160 (6,080 triples) 2,076 s (the last two with other runs alongside): at least quadratic, from the SPARQL constraints (pyshacl runs each per focus node over the whole graph; at 40 drawings `LayoutNumbersUniqueWithinADrawing` 20 s, `TypeValueIsAClassOfTheSuite` 6 s). The merged modules add no measurable cost (40 drawings: 43.0 s with them, 46.3 s without). A ~50k-triple file (1,316 drawings, 50,008 triples) did not finish in 36 minutes and was stopped; the trend puts it at many hours or more.
- Verified: the full test suite (CI command), `validate_ontology.py`.
- Review of the PR (two minor test gaps), fixed: `test_the_command_line_runs_the_shapes_of_the_release_it_is_given` runs data with two run starts (a rule added in checks 2.0.0) through the command line: exit 1 with the current shapes and with `--checks 2.0.0`, exit 0 with `--checks 1.0.0` (fails if `main` stops passing `checks` to `validate`); the module-versions test asserts the loaded versions equal the manifest's, not a superset (fails for 1.0.0 if `load_ontology` also loads `src/`; for 2.0.0 that mutation loads the same files twice and is harmless).
- Next: the maintainer decides points 3 and 4; a follow-up issue for the quadratic run time of the SPARQL shapes (e.g. rewrite the hot constraints as one query each with `sh:targetNode`/SPARQL-based targets, or batch the data per drawing set) if a consumer validates large stores.

## 2026-12-11 - The layout field kinds: LayoutFieldScheme and three kinds ([#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357))

The review against the UC-01 design is recorded on #357 (confirmed by the maintainer, no change): UC-01's scale rules put a caption scale in `layoutScale` (never `drawingScale`); a scheme of its own keeps the unique-synonym rule ("drawing title", "view title" name both a drawing's and a layout's title); the subject is the `Layout` (domain of the three properties) and so is the source; no UC-01 CQ changes.
- `adiro_drawing_metadata`: `LayoutFieldScheme` (definition, comment, scope note and the unique-synonym note, parallel to `TitleblockFieldScheme`) and `LayoutNumberField` → `layoutIdentifier`, `LayoutTitleField` → `layoutTitle`, `LayoutScaleField` → `layoutScale` (`adprov:AssertionKind`, `mapsToProperty`, names, examples, `expectedRange xsd:string`); changelog Added (MINOR).
- Tests: `test_labellable_text_fields.py` checks that a layout kind fills each labelled `Layout` property (fails without the terms), that the kinds are assertion kinds in their own scheme promoted to `Layout` properties, and the unique-synonym rule in both schemes (no test held it before).
- UC-03: CQ 6.4 gets its query (§5) and test; FR 10, the §4 note, the §5 intro and the §7 table no longer say "proposed"; the provenance profile lists the scheme; `unreleased/357-layout-field-kinds.md` (MINOR).
- Verified: `validate_ontology.py`, `run_reasoning.sh` ENFORCE=1, the full suite, `use_case_versions.py check`, `compat_diff.py`.
- Review of the PR (one medium, three minor), fixed: names such as "scale" and "drawing title" now name a kind in each scheme, so the changelog and the scheme note say a consumer matches within the scheme it reads; the tests check the layout kinds' `expectedRange` and the scheme's type; a second CQ 6.4 test (an outcome, an assertion with no step, a pending correction, a chain of corrections) catches the five query changes that slipped past the tests in the review; the §7 term placement row names the scheme.
- Next: #350 closes once #357 and #360 are closed; tick #357's boxes after merge.

## 2026-12-11 - pull_request_target runs again, through a repository Actions event policy ([#380](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/380))

Cause: GitHub blocks `pull_request_target` by default in public repositories since 2026-12-02 (changelog 2026-11-02, "pull_request_target blocked by default December 2"; brownouts on 11-09 and 11-16). Both `worklog-conflicts.yml` and `pr-comments-fork.yml` ended in `startup_failure` with no job; `gh run view` said "a workflow file issue", the API gave nothing, and the repo/org Actions settings were unrelated. `repos/.../actions/policies` was empty.
- Fix (option A, chosen with the maintainer over a rewrite to `pull_request` + `workflow_run` and a more frequent schedule): the maintainer created the repository policy "Allow pull_request_target for the bot workflows (#380)" (id 29752, active), `workflow_path` include = the two files, `restrict_action_events` = every event (harmless, the two files declare only pull_request_target, push and schedule; could be narrowed to those three).
- Verified on the scratch PR #414 (closed): Worklog conflicts started (find and clear succeeded), PR comments for forks finished as skipped; #404's push started it too.
- This PR records it: a comment in both workflows, AGENTS.md, and `tests/test_pull_request_target.py` (the workflows using pull_request_target are exactly the two the policy names).
- Next: nothing; if the plan of the organisation changes or GitHub changes the policy model, recheck. Option B stays possible if the policy is ever unwanted.

## 2026-12-10 - UC-01 CQ 3.5 and CQ 3.6: drawings with no issue date, and why ([#401](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/401))

CQ 4.4 and CQ 4.6 ask why a drawing has no author, but on real drawing sets the author is missing from whole sets whose title block has no place for one, so nearly every reason is `NotPrinted`. The issue date is printed on most drawings, so its gaps show the other reasons. CQ 3.5 and CQ 3.6 ask the author questions of the issue date; no ontology term changes (`issueDate` and `IssueDateField` exist).

- Changed: UC-01 ORSD §4 (the two questions, their recorded queries, a note that a blank date line or an empty revision table is `Empty`), §6 (traceability rows); `unreleased/401-issue-date-cqs.md` (MAJOR, a CQ is added); two tests in `tests/test_uc01_competency_queries.py`.
- Decided: a revision's issue date counts when the drawing records none, as for the author (CQ 4.4). CQ 3.5 is a plain query, not a check with a shape: no requirement says every drawing carries an issue date.
- Verified: the full test suite as CI runs it; `scripts/use_case_versions.py check`; `scripts/validate_ontology.py`. `mkdocs build --strict` (the two table rows, the two query blocks and the note render).
- Next: the recorded queries reach the checks release with the next one (`scripts/export_checks.py` picks them up from the ORSD).

## 2026-12-10 - UC-03 ORSD: FR 9-11 and CQ Groups 5-7, and the recording of a detection's type ([#360](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/360), with the UC-03 part of [#378](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/378))

Writes the requirements and competency questions settled in Discussion #349 into the UC-03 ORSD, for option (b) of #348 (a refuted detection is never typed, so the shared query fragment of #349 is dropped). FR 9 of #349 is split in two as decided there: FR 9 (how a target was linked and reviewed), FR 10 (how a layout of the index was read), FR 11 (what is left for review). The UC-03 part of #378 (items 2 and 5: how a detection is recorded, and that step 8 reads `Accepted` or `Pending` type assertions) is in the same change, at the author's request, since it edits the same document and version; the UC-01 part of #378 (item 1) and the §7 diagrams of UC-01 stay with #378.
- §5 records a query for every new CQ except CQ 6.4 (waits for the layout field kinds of #357) and CQ 7.4 (the SHACL warning of #358). `tests/test_uc03_competency_queries.py` runs each on small data, plus CQ 4.2 on a four-way marker; `tests/test_index_revisions.py` now reads the CQ 6.2 query from the ORSD.
- The queries reach a reference through `(admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+`, so they need no sub-property entailment. They use only the renamed terms of #390/#400: no UC-03 producer writes assertions under the old names, unlike UC-01.
- CQ 7.1: "has an accepted target" is an accepted assertion in force, read from the number (`hasSource`), whose edge was promoted; the reasons are those of UC-01 CQ 4.6. For `NotAttempted`, the dependency is the drawing-number assertion of the SAME reference that the step `prov:used` (a step uses the assertions of many references). CQ 6.3 pairs the same way. A test mutation (removing the `NotAttempted` filter) fails the CQ 7.1 test.
- CQ 4.2 re-scoped to any reference with several layout numbers (comment on #360): the query drops its type pattern; the existing inline test still passes.
- CQ 7.3 counts a target as a person's when `acceptedBy` is an `adprov:Person`, otherwise a rule's.
- Four statements corrected (FR 7, FR 8, the CQ 4.2 note, §9 decision 1), and three in `uc03-semantic-references.md` that said pairings and candidates stay only in evidence.
- Verified: the full test suite with the CI command; `use_case_versions.py check`. Not run: the docs build (no ontology change).
- Next: review; update #360's body to the settled scope; #378 keeps the UC-01 ORSD and the §7 diagrams; CQ 6.4's query with #357.

## 2026-12-10 - Module headers state the creation date, citation, DOI and status ([#408](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/408))

FOOPS! (0.4.0, read from its source: `entities/Ontology.java`) found no creation date, citation, DOI or status in any header (OM2, OM3, OM5_1, triaged as fix in #411). Each of the six modules now states `dcterms:created` (= `dcterms:issued`), `dcterms:bibliographicCitation` (the six authors of `CITATION.cff`, the year 2026 (the concept DOI's publication year in DataCite, which no release changes; review of #412), the suite title, the module title, the Zenodo concept DOI), `bibo:doi "10.5281/zenodo.24319134"` and `bibo:status <http://purl.org/ontology/bibo/status/published>`; `@prefix bibo:` added. No version in the citation, so a release does not change it. Logo and source stay not applicable (#411).
- Changelogs: one `Changed` entry per module (PATCH, header only). `tests/test_module_headers.py` checks the four, and that the citation names every `CITATION.cff` author and the README's DOI; `adding-ontologies.md` and AGENTS.md list them.
- Verified: `validate_ontology.py`; `run_reasoning.sh` ENFORCE=1 (consistent, DL); the full suite (850 passed); `compat_diff.py` (PATCH for every module). FOOPS! itself only runs after the next release (it reads the published IRI).
- Next: the next release cut publishes them; the assessment after it should drop OM2, OM5_1 and the DOI/status part of OM3.

## 2026-12-10 - Triage the quality findings of the releases of 2026-12-10 ([#389](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/389))

The first assessment of provenance 3.0.0, metadata 9.0.0, symbology 7.0.0 and the 5.0.2 modules (after #407 fixed the workflow, #406) left 44 findings untriaged; `config/quality_triage.json` now triages each, and the page is regenerated. The branch is based on `quality/next` (#410), whose results it triages, so merging it merges #410's results too.
- fix: FOOPS! FIND2 (prefix in prefix.cc / LOV, #284), OM2, OM3, OM5_1 (header metadata, new issue #408; logo and source not applicable); OOPS! P04 for the property categories of discipline_core and facade and P30 (Discussion #409); P21 `OtherInsulation` (#87).
- intentional: P11 (open domains and ranges, and the stubs), P10 (no disjointness, closed-world rules are shapes, #84), P02 and P31 on provenance (the deprecated FieldAssertion/FieldKind stubs, #390), P04 on provenance (PROV and ICDD stubs, the agents).
- A `fix` may now link the Discussion deciding it while it is open (decided with the maintainer: an issue follows the decision): `tests/test_quality_assessment.py`, the page and issue text of `quality_assessment.py`, the triage file comment and AGENTS.md.
- P20 (four facade classes) is gone in this run; the comment on #87 is corrected.
- Verified: `tests/test_quality_assessment.py`; `quality_assessment.py report` leaves nothing untriaged.
- Next: #408 (headers) and Discussion #409.

## 2026-12-10 - The quality assessment sets up Java without a Maven cache ([#406](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/406))

The first run that assessed (after the release of provenance 3.0.0 and the others) failed in "Set up Java": `actions/setup-java` with `cache: maven` looks for a `pom.xml` in the checkout, and ADIRO has none (the OOPS! one is cloned later). Every earlier run passed only because the gate skipped the tools (no new release). The cache line is removed, with a comment, and `tests/test_quality_assessment.py` checks the step sets no cache.
- Verified: `tests/test_quality_assessment.py`. Not verifiable locally: the workflow itself; after merge, `gh workflow run quality-assessment.yml` assesses the new releases, and its passing run closes #406.
- Next: triage the fresh findings in `config/quality_triage.json` (#389), and the issues for the header metadata and the unconnected `*Properties` classes.

## 2026-12-10 - Date the checks release 2.0.0

The module release of #346 is merged (provenance 3.0.0, metadata 9.0.0, symbology 7.0.0, discipline_core and facade_discipline 5.0.2), so the checks are released with them: `changelogs/checks.md` moves its `[Unreleased]` entries under `[2.0.0] — 2026-12-10`. MAJOR because CQ 11.4, released in 1.0.0, now answers differently (#379); the rest is MINOR (new shapes and warnings, the renamed terms read under both names, #390/#400).
- Verified: `tests/test_export_checks.py`.
- Next: merge, then `gh release create checks-v2.0.0 --target main` on the merge commit; `backup-version.yml` exports `versions/checks/2.0.0/`. A later checks release drops the old assertion names.

## 2026-12-10 - Lift the release holds of the rename ([#390](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390), [#400](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/400))

PR #398 (the assertion rename and `hasSource`) is merged, so `config/release_overrides.json` loses the three `hold` lines that #397 set for `adiro_provenance`, `adiro_drawing_metadata` and `adiro_drawing_symbology`. The Release PR (#346) then rebuilds with them: expected provenance 3.0.0, metadata 9.0.0, symbology 7.0.0 (all MAJOR, from `compat_diff.py`), beside discipline_core and facade_discipline 5.0.2.
- Verified: `tests/test_prepare_release.py`.
- Next: merge this, check the rebuilt Release PR (versions, changelogs, not a draft), merge it; then a checks release (the shapes and queries that read both names).

## 2026-12-10 - Rename assertedBy to hasSource, under prov:wasDerivedFrom ([#400](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/400), in PR #398)

Addendum to the #390 rename, same PR and same held MAJOR release. `assertedBy` named the drawing element an assertion rests on as if it were an agent ("the title block asserts"); the agent is on the step. `assertedAbout` (the subject) stays. Names weighed in #400: `hasSource` chosen over `readFrom` (literal readings only), `basedOn`, `evidencedBy`, `derivedFrom` (confused with `inferredFrom`), `assertedInRegion` (not always a region).
- `prov:wasDerivedFrom` itself was considered and not used: the suite already uses it between two DrawingFiles, and it covers every entity an assertion is derived from, while the competency questions and the UC-03 supersession rule need the one element the value rests on. `hasSource` is `rdfs:subPropertyOf prov:wasDerivedFrom`, following `inferredFrom` ⊑ `prov:used` and `inferredBy` ⊑ `prov:wasAssociatedWith`.
- `assertedBy` stays deprecated: `owl:equivalentProperty` + `dcterms:isReplacedBy` `hasSource`, released label, domain `FieldAssertion`. `config/term_renames.json` and the migration mapping carry it; `uc03-targets.shacl.ttl` reads `(hasSource|assertedBy)` and its message names `hasSource`; metadata, symbology, the provenance layout, the UC-01/UC-03 specs (markers + `unreleased/` entries), the suite ORSD v1.7 note and history entry, the DAnO and coordinate-frame notes and the tests use the new name.
- Tests: `test_assertion_rename.py` adds the pair to RENAMES, the super-property check and the layout regex; `test_data_validation.py` checks the layout supersession rule on data written with `assertedBy`.
- Verified: `validate_ontology.py`; `run_reasoning.sh` ENFORCE=1; the full test suite; docs regenerated (the reorder-only `aec_drawing_metadata.html` reverted).
- Next: as for #390: merge #398, delete the three holds, release once.

## 2026-12-10 - Rename FieldAssertion to Assertion, and its terms with it ([#390](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390))

Decided in [Discussion #386](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/386): `FieldAssertion` -> `Assertion`, `FieldKind` -> `AssertionKind`, `assertsFieldKind` -> `hasAssertionKind`, `mapsToFieldProperty` -> `mapsToProperty` (`TypeField` became `DetectedType` in #382). "Kind" stays; "field" stays where the thing is a printed field (`TitleblockFieldScheme`, the title-block and reference kinds, `FieldExtraction`).
- `adiro_provenance`: the four new terms, `Assertion` with the agreed definition ("records a value an extraction step read from a drawing, so that a person or a rule can accept or reject it before it becomes a statement about the drawing") and a sentence setting it apart from OWL's assertion axioms; the old terms kept as deprecated stubs, `dcterms:isReplacedBy` the new one, `owl:equivalentClass` (classes) / `owl:equivalentProperty` (`assertsFieldKind`), and `rdfs:subPropertyOf` for `mapsToFieldProperty` (OWL 2 DL allows no equivalence between annotation properties). Every domain, kind and comment of the suite uses the new terms; generic "field kind" prose in `adiro_provenance` says "kind"; metadata and symbology keep "field kind" (their kinds are printed fields).
- The checks read both names for one release: `assertions.shacl.ttl` and `uc03-targets.shacl.ttl` target both classes and read both properties; the promotion query, CQ 4.6, CQ 10.1, 10.3 and 10.4 use `a ?assertionClass` + `VALUES`, and path alternatives. The supersession message says "the same kind".
- `config/term_renames.json` has the four renames (in-module, no `to_module`), so the migration mapping and `migrate_aec_to_adiro.py` carry them; `tests/test_rename_to_adiro.py`'s `MOVED` now holds only terms moved to ANOTHER module (#277), since a rename inside a module came after its first release.
- UC-01 and UC-03 specs (prose with `Unreleased` markers and `unreleased/390-rename-assertion.md` entries, #391), `AGENTS.md`, the data-validation and compatibility-diff docs, the DAnO, Croissant and coordinate-frame notes, the use-case README, two script comments. The suite ORSD is v1.7 (`ORSD_v1.7.md`, renamed, its references in `generate_docs.py`, `docs/index.md`, `README.md` and `mkdocs.yml` updated): its provenance note names `Assertion`. G12's resolution names `Assertion` (`FieldAssertion` when decided); the quality triage reason says `AssertionKind` (formerly `FieldKind`), page regenerated. Left as they are, on purpose: the version histories (they say what each version did, in its names), G11's struck-out title (the question as asked) and `ttl2md`'s test examples (generic names, not ADIRO documentation).
- Earlier release pages lose their links to `FieldKind`/`FieldAssertion`: the generator never links a deprecated term (#277), so they read as plain text there.
- Verified: `validate_ontology.py`; HermiT + the OWL 2 DL profile + the reasoning fixture (`run_reasoning.sh`, ENFORCE=1; the two new ROBOT errors are the stubs' own equivalences, which the QC comment leaves out); `compat_diff.py` (provenance 3.0.0, metadata 9.0.0, symbology 7.0.0, all MAJOR, held by #397); the full test suite (847 passed), with `tests/test_assertion_rename.py` (11) for the stubs, the absence of old IRIs in live terms, and the promotion and shapes on data written with the old names; `use_case_versions.py check`.
- Next: merge #397 (hold) before the Release PR; merge this; delete the three holds; then one release of the three modules, and a checks release. Downstream consumers migrate once.

## 2026-12-10 - Hold the three modules the rename of #390 changes ([#390](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390))

`config/release_overrides.json` holds `adiro_provenance`, `adiro_drawing_metadata` and `adiro_drawing_symbology` from the release cut. The Release PR would otherwise cut `adiro_provenance` 2.4.0, `adiro_drawing_metadata` 8.0.2 and `adiro_drawing_symbology` 7.0.0, and the rename of `FieldAssertion` and its terms (decided in [Discussion #386](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/386)) makes each MAJOR again, so a consumer would migrate twice. With the hold, each goes out once, with the rename. `adiro_discipline_core` and `adiro_facade_discipline` do not use the renamed terms and are released as they are.
- Next: the rename pull request (#390), then delete the three `hold` lines.

## 2026-12-10 - UC-03 provenance profile written for option (b) of [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348) ([#368](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/368))

The maintainer decided to apply the two findings left for the author here, after merging `main` (#369, #381–#385). In `uc03-provenance-profile.md`: the new-terms paragraph names `adprov:DetectedType` and `adprov:looksFor` as merged; steps 5 and 7 name the class they look for (`looksFor`) and record the detection's type as a `DetectedType` assertion; step 8 reads type assertions that are `Accepted` or `Pending` (item 4 of #348); a row for the type of a detection in the reused-terms table; convention 11 is now the type assertion and its rejection (no `NotFound` assertion of `ReferenceIdentifiersField`, which keeps only the abstention); the example's mention is an `adprov:InferredEntity` with a type assertion accepted at the confidence gate, and its `rdf:type` comes from promotion (diagram and Turtle); the "No target" row; "A detection later found wrong" rewritten for (b), the shared query fragment removed. `uc03-three-layer-model.md` data path and the unreleased entry follow. Covers item 3 of [#378](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/378); #378 keeps the UC-01 and UC-03 ORSDs and the §7 diagrams.
- Verified: the Turtle example parses with rdflib and every ADIRO IRI in it is declared in `src/`; the tests with the CI command; `use_case_versions.py check --base origin/main`.

## 2026-12-10 - Review of [#368](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/368) applied in part ([#359](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/359))

Applied for the maintainer on the author's branch ([review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/368#pullrequestreview-6266434779)), after merging `main`.
- `ReferenceMembersField` renamed to `adsym:ReferenceIdentifiersField` (as merged in [#362](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/362)).
- The paragraph on new terms names the merged ones with their module prefix, and lists the open ones: the layout field kinds ([#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)), the type field kind ([#382](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/382), to be named `DetectedType` after [Discussion #386](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/386)) and `looksFor` ([#383](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/383)).
- Convention 6: each index version records the version it revises with `prov:wasRevisionOf` ([#371](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/371)).
- Example: `acceptedUnder` typed `xsd:anyURI`.
- The docs-navigation failure on the unreleased entry's links is fixed on `main` by #394, merged in.
- Left for the author: the rewrite of "A detection later found wrong", convention 11, its table row and the unreleased entry for option (b) of [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348), together with the type assertions of steps 5 and 7, the rule that step 8 reads `Accepted` or `Pending` type assertions, and the example's type triple.
- Verified: the tests (CI command), `use_case_versions.py check --base origin/main`.

## 2026-12-07 - UC-03 provenance profile states the model decided in Discussion #347 ([#359](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/359))

`uc03-provenance-profile.md` rewritten around the decided model: the two layers (statements and the assertions they are promoted from), how each of the 11 steps is recorded and with which step kind, the UC-01 terms reused, conventions 1–11, an example with a Mermaid diagram and Turtle of one match recorded as `RegionDetection` and then `EntityLinking` (made-up data), what is recorded when a reference has no target and why (`NotFound`, pending candidates, `NotAttempted`, `Inconclusive`, `Failed`, and no assertion for what a step leaves out by design), and the interim treatment of a detection later found wrong (#348). The old sections on the accepted graph and the delivery manifest are replaced; "Status of the checks" corrected (the shapes exist since #168); the pairing of numbers and targets is now read from the record layer. `uc03-three-layer-model.md`: the provenance row, the data path and the evidence paragraph. An unreleased UC-03 MINOR entry (`UC-03/unreleased/359-uc03-provenance-profile.md`) records the change; it is numbered at deploy.
- Convention 2 now says what `assertedAbout` is for a drawing number: the mention itself, the subject of `denotesDrawingSheet`.
- The three details of the interim Q3 treatment are those proposed in #347 and await the maintainer's confirmation there.
- Verified: the tests; `mkdocs build --strict`.
- Next: link each new term once its pull request (#361–#367) is merged; then ready for review.

## 2026-12-08 - Review of [#383](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/383) applied ([#379](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/379))

Applied for the maintainer on the author's branch ([review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/383#pullrequestreview-6266339549)), after merging `main` (worklog and provenance changelog: both kept; `docs/adiro_provenance.html` regenerated; `main` merged again after #369, #384, #385, #382 and #381). Because of #385 ([#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339)), the examples in the definition of `looksFor` moved to its comment.
- `changelogs/checks.md`: CQ 11.4 changed, a MAJOR change of the checks (a changed released query), with what a consumer must change (state `looksFor admeta:Titleblock` on its title-block steps, re-record stored ones).
- Item 4 of #379: new `data-validation/steps.shacl.ttl`, two `sh:Warning` shapes: a `RegionDetection` step states at least one `looksFor`; each `looksFor` value is an `owl:Class` in the `w3id.org/adiro` namespace (the test of `dv:TypeValueIsAClassOfTheSuite` from [#381](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/381), applied to `looksFor`; its comment points there). Tests in `tests/test_data_validation.py`; `tests/test_text_readings.py` pins that a region detection with no `looksFor` drops out of CQ 11.4. Guide row, checks and provenance changelogs, UC-01 unreleased entry and design note follow.
- UC-01 readings design note: a reading reads a region, such as a `Titleblock`, or a whole `FilePage`.
- Verified: `validate_ontology.py`, `use_case_versions.py check --base origin/main`, the tests with the CI command.

## 2026-12-08 - `adiro_provenance`: a step names the class it looks for ([#379](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/379))

One commit on `feat/379-step-looks-for`, part of [#350](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/350), as decided on [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349#discussioncomment-20232630) (G13 option 1, Q1). New object property `adprov:looksFor` (domain `InferenceMeta`, no range on purpose, as `hasValueEntity`: a class as a value is punning, [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348) conditions 1 and 2), placed after `hasStepKind`, away from the field-kind individuals that [#376](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/376) edits in parallel. `StepKind`'s comment points to it. UC-01 ORSD v0.27 (MINOR, as decided): FR 11 widened to any detected region, CQ 11.4's query filters on `looksFor admeta:Titleblock`, G13 resolved, §6 and §7 rows. No version bump (release cut).
- Verified: `validate_ontology.py`; `ENFORCE=1 run_reasoning.sh` (HermiT consistent, DL profile clean apart from the standing undeclared-term lines); the tests as CI runs them, with a new CQ 11.4 case (a page searched only by a step looking for `adsym:DrawingIdentifierMention` is not listed; a step stating both classes is read as a title-block search); `generate_docs.py` (pyLODE order-only changes to untouched modules left out).
- Deferred: item 4 of #379 (a SHACL warning that a `RegionDetection` step states `looksFor`) is not implemented; asked of the reviewer on the PR. UC-03 CQ 5.5 uses the property when [#360](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/360) writes it. The property name is to confirm in review.
- Next: review; the same `adiro_provenance` MINOR release as #376.

## 2026-12-08 - Review of [#381](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/381) applied ([#377](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/377))

Applied for the maintainer on the author's branch ([review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/381#pullrequestreview-6266376267)), after merging `main` (worklog, `changelogs/checks.md`, the data-validation row and `assertions.shacl.ttl` conflicted with #353's `NotAttempted` rule; both kept). (1) A `Rejected` type assertion is not checked. (2) The shape header and `docs/contribute/data-validation.md` ("Load the modules with the data") say the modules, at the `manifest.json` versions, must be merged into the data graph. (3) `dv:TypeValueIsNotDeprecated`, a warning naming the `dcterms:isReplacedBy` replacement. (4) `validate_data.py` leaves out the `owl:Class` declarations the data makes of ADIRO IRIs. (5) The message says "the current ADIRO modules"; the docs row points to the migration page. (6) The changelog says why MINOR. (7) The PR description. Also, from the review of [#382](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/382): a literal value (`hasLiteralValue`) on a type assertion is a violation. The tests name the kind `DetectedType` ([#386](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/386)).
- Found while doing (2): pyshacl's `ont_graph` mixes in only the RDFS and OWL axioms of the modules; it dropped `dcterms:isReplacedBy` and every `mapsToFieldProperty`, so once #382 declares `DetectedType` in `src/` the shape would never have found a type assertion unless the data repeated the declaration. `validate_data.py` now merges the modules into the data graph instead (validating the merged modules alone gives no result, so no other shape changes); a test pins a kind declared only in the modules.
- Left open: a superseded (not rejected) type assertion is still checked.
- Verified: the tests with the CI command (798 passed); `validate_ontology.py`; `use_case_versions.py check` (no use case touched).

## 2026-12-08 - checks: the value of a type assertion is a class of the suite ([#377](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/377))

One commit on `claude/377-type-assertion-shape-d4a400`, work item 2 of [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348) (condition 4). A SPARQL constraint `dv:TypeValueIsAClassOfTheSuite` in `data-validation/assertions.shacl.ttl`, `sh:Violation`: a `FieldAssertion` whose field kind `mapsToFieldProperty rdf:type` has a `hasValueEntity` that is an `owl:Class` in the `https://w3id.org/adiro/` namespace. `scripts/validate_data.py` already passes the modules as `ont_graph`, which pyshacl merges into the data graph, so no script change was needed. Tests: `adsym:ReferenceSymbol` and `admeta:Titleblock` conform; a misspelt class, an individual of the suite, an individual of the data, `owl:Thing`, and a class the data declares outside the namespace are each one violation naming the value; a field kind promoted to another property is not checked. `docs/contribute/data-validation.md` and `changelogs/checks.md` follow.
- Decision: the shape selects type assertions by `mapsToFieldProperty rdf:type`, not by the IRI of the field kind of [#376](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/376) (proposed `adprov:TypeField`), so a rename in review of #376 does not touch the shape, and `test_every_adiro_term_a_shape_names_exists_in_the_ontology` holds before #376 lands. The tests declare `adprov:TypeField` locally until then.
- Limit: data that itself declares a misspelt IRI in an ADIRO namespace as an `owl:Class` passes (the background is merged with the data, so the shape cannot tell who declared it). Not guarded; no producer writes class declarations.
- Verified: the full test suite as CI runs it, with `pyyaml` (720 passed). No ontology change, so no reasoner run or regenerated pages.
- Next: draft until #376 merges; then remove the local declaration from the tests if wanted and mark ready.

## 2026-12-10 - `adiro_provenance`: review of [#382](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/382), `TypeField` renamed `DetectedType` ([#376](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/376))

The kind is renamed `DetectedType` (label "Detected Type") before it is released, as decided in [Discussion #386](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/386) (section 4) and carried by [#390](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390), which renames `FieldAssertion`, `FieldKind`, `assertsFieldKind` and `mapsToFieldProperty` across the suite; those keep their IRIs here. The four minor findings of the review: `mapsToFieldProperty`'s definition and comment cover `rdf:type` (a line under Changed); the `DetectedType` comment says the value is recorded with `hasValueEntity` only (the SHACL case for a literal value is added in [#381](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/381)); "cross-sheet" is "cross-drawing" in the `hasValueEntity` comment; the reasoning fixture follows the pattern of #348 (each detection an `InferredEntity` with `hasInferenceMeta`, and its box never given the detected class; a third detection accepted as a `Titleblock`), and `scripts/run_reasoning.sh` now reasons over every fixture (one ROBOT run each: HermiT, then the DL profile without the standing "Use of undeclared" rows), gating like the suite; both reasoning workflows also run when a fixture changes. `AGENTS.md` says so.
- Verified: `validate_ontology.py`; `ENFORCE=1 run_reasoning.sh` locally (75 s with two fixtures, one deliberately inconsistent, which failed the run with the reasoner's message; the real fixture passes); the tests as CI runs them.
- Next: #390 renames the remaining terms; #381 adds the literal-value shape case.

## 2026-12-08 - `adiro_provenance`: `DetectedType`, the type of a detection asserted and promoted ([#376](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/376))

Work item 1 of [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348) (option (b)). A new field kind `adprov:DetectedType` (`skos:Concept`, `FieldKind`), in no scheme, `expectedRange owl:Class`, `mapsToFieldProperty rdf:type`, with its definition and the conditions of #348 in its comment (condition 2: the value is a named class, "no class decided" is an outcome). The `hasValueEntity` comment says why it has no range (condition 1). Condition 5: `tests/fixtures/reasoning/type-assertion.ttl` (an accepted, a pending runner-up and a rejected type assertion, with the promoted type) imports every module, which `tests/test_reasoning_fixtures.py` checks. A UC-01 test runs the recorded promotion query over `src/adiro_provenance.ttl` and three type assertions: only the accepted one gives a type triple. Changelog: one Added, one Changed.
- Verified: `validate_ontology.py`; `ENFORCE=1 run_reasoning.sh` (consistent, DL, the ROBOT findings are the standing deprecation rows); ROBOT `reason` (HermiT) and `validate-profile DL` on the fixture (only the standing "Use of undeclared" rows); `compat_diff.py` (MINOR, `TERM_ADDED: TypeField`); the tests as CI runs them, except two local-only failures: `test_internal_names` reads the git-ignored `.claude/worktrees/` of parallel sessions, and `test_pr_guidance::test_a_failed_base_diff_is_reported_and_blocks_under_enforcement` fails on `main` too in this environment. Regenerated pages of `adiro_provenance` only (the pyLODE reorderings of untouched modules left out).
- Deferred: the UC-01 / UC-03 documentation is [#378](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/378), the SHACL check of condition 4 is [#377](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/377), UC-03 CQ 7.5 is written in [#360](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/360). The name was first `TypeField`; renamed before release to `DetectedType` (below).
- Open: this and the G13 property ([#379](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/379)) go into one `adiro_provenance` release; the Release PR now pending would ship 2.4.0 without them if merged first.

## 2026-12-10 - Review of [#385](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/385) applied ([#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339))

Applied for the maintainer on the author's branch ([review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/385#pullrequestreview-6266375469)), after merging `main` (generated docs only). (1) Medium: the examples of `FieldExtraction` and `EntityLinking` (instances of the field or identifier the step handles, kind 3) and `StandaloneDrawingReference`'s separate sentence (kind 5) move to the start of the `rdfs:comment`; `FieldExtraction` gets its first comment. (2) Minor: `hasInferenceMeta` (instances of what it links from, as `hasValueEntity`), `Configuration` (a list of four, and "a prompt is a configuration" fails the "is a" test) and `Grid`'s "in architectural drawings" (a typical place, kind 4) move too; `unit` keeps its two values, because each is stated with what it means, which defines the value rather than illustrating it. Each definition only loses its clause. Changelogs: the `adiro_provenance` entry names the new terms; a new `[Unreleased]` entry in `adiro_drawing_symbology`.
- Verified: `validate_ontology.py`; rdflib diff against `main` (graphs without definitions and comments isomorphic for the three modules; every changed definition is the old one minus its clause, every changed comment the old one with the example prepended); regenerated pages of the two modules only; the tests with the CI command.

## 2026-12-08 - examples in definitions: the last modules, and the rule stated ([#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339))

The closing PR of #339. Every `skos:definition` of `adiro_provenance`, `adiro_geometry` and `adiro_drawing_symbology` was read against the rule. `adiro_provenance`: eleven examples move to the start of the term's `rdfs:comment` as a sentence of their own (a new comment on `expectedRange`, `inferredFrom` and `mediaType`), each definition only losing the clause: `FieldKind` (the scheme named), `RegionDetection`, `TextReading`, `assertedBy` (the instances only; "typically the drawing region it was read from" stays, since it tells it apart from `inferredFrom`), `assertsFieldKind`, `expectedRange`, `hasValueEntity`, `inferredFrom`, `isReadingOf`, `capturedCaption`, `mediaType` (two values each, so "several", following the drawing-metadata precedent). Kept: `FieldKind`'s scale, client and author (kinds), `sourceLocation`, `sourcePage`, `supersedes` (kinds), `hashAlgorithm`, `readText` (one value form). `adiro_geometry` and `adiro_drawing_symbology`: every example names a kind or a value form (`bboxXYXY`, `unit`, `coversRegion`, `InlineLayoutDrawingReference`'s '1, 3, 5 & 7/S601', `LayoutIdentifierMention`), so no change. The rule is stated on the *Usage of annotation properties* page and in `AGENTS.md` (contributor step 3 and "Every ADIRO term needs a `skos:definition`").
- Verified: `validate_ontology.py`; `compat_diff.py` (annotation changes only); the tests as CI runs them. Not run: the reasoner (no axiom changes).
- Open: conflicts with [#382](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/382) (the `hasValueEntity` comment) and possibly [#383](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/383) in `adiro_provenance.ttl`; whichever lands later merges `main` and regenerates the pages. `assertsFieldKind`'s definition still says "a FieldKind in a field-kind scheme", which a kind kept out of every scheme (`UnidentifiedField`, `TypeField`) contradicts; not reworded here, since #339 only removes clauses.

## 2026-12-10 - Review of [#369](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/369) applied ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223))

Applied for the maintainer on the author's branch ([review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/369#pullrequestreview-6266391583)), after merging `main` (worklog and data-validation table: both kept).
- The examples and the test queries use `adsym:referencesLayout`, not the deprecated `inlineReferencesLayout`; the term test also rejects any term with `owl:deprecated true`.
- The design-note section carries a UC-03 `Unreleased` marker, the ORSD gains one bullet under FR 8 (bare drawing number, with its own marker), and `UC-03/unreleased/223-bare-drawing-numbers.md` records it (MINOR).
- The configuration rule is no longer claimed to be in the provenance profile: it is to be stated there by [#359](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/359) ([#368](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/368)).
- The shape counts an untyped drawing with `hasLayout`, and treats a mention inside a reference at any depth (`contains+`) as not bare; a test for each, both failing on the previous shape. The same-file regression test asserts a non-empty file set.
- Not decided here: the #223 rule "record unknown relationships explicitly" (left to the maintainer). The record layer of the examples waits for [#367](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/367).
- Verified: the profile and data-validation tests, the full suite with the CI command, `use_case_versions.py check` against `main`.

## 2026-12-07 - UC-03: same-page references and bare drawing numbers ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223))

The application profile of #223, with Q2 of Discussion #347 applied: a new section of `uc03-semantic-references.md` (same-page references are ordinary references; a bare drawing number on its own drawing is a mention only, left out by the linking step's configuration, not `NotAttempted`; "same page" is read from the drawing and its `FilePage`, never from the printed string; composition, linking and delivery stay separate). Synthetic examples in `docs/specification/use-cases/UC-03/uc03-profile-examples.ttl` (query layer only: graphical to another page, a marker to the same drawing, partly resolved inline, unresolved, ambiguous, and bare numbers in two files that print S601). One new check, `data-validation/uc03-bare-mentions.shacl.ttl`: a warning when a bare drawing number on its own page has a target (a SPARQL constraint; SHACL forbids `VALUES` in one, so the classes are matched with `IN`). `tests/test_uc03_profile_examples.py`: the examples pass every check with no warning, give exactly the expected target edges, keep every target in the file of its reference, keep the two S601 drawings distinct and use only defined terms; the warning is shown to report and not to report (own drawing, same page, another page, same number in another file, inside a reference, standalone, deprecated IRIs).
- Kept apart from #359 (the provenance profile): this PR does not touch the UC-03 version history, so the two do not conflict.
- The record layer of the examples (the assertions behind each edge, the pending candidates of the ambiguous case) needs the field kinds of #355; it can be added once that is merged.
- Verified: the tests; `mkdocs build --strict`.

## 2026-12-10 - Review of [#384](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/384) applied ([#374](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/374))

Applied for the maintainer on the author's branch ([review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/384#pullrequestreview-6266340584)), after merging `main` (worklog conflict only, both kept).
- `migration/aec_to_adiro.ttl` regenerated now that [#344](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/344) is in: the two `inlineReferencesLayout` rows go to `adsym:referencesLayout`, nothing else changed. The skip guard of the `inlineReferencesLayout` test is now an assertion that the term is deprecated.
- `replacements()` keeps every `isReplacedBy` target; `final_replacement()` fails on a term with more than one only when a chain reaches it (a split deprecation elsewhere no longer stops the tool). `owl:deprecated "true"` (a string) counts as deprecated, as in the validator, `pr_guidance.py` and `pylode_metadata.py`. Tests for both.
- `docs/migrating-from-aec.md`: the commands move only the old IRIs the mapping lists, not every term deprecated in the current modules (`adsym:inlineReferencesLayout` stays).
- Verified: the tests as CI runs them.

## 2026-12-08 - migration: the mapping follows `isReplacedBy` to the final replacement ([#374](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/374))

`scripts/migrate_aec_to_adiro.py`: `replacements()` reads every `owl:deprecated` term of `src/` with its `dcterms:isReplacedBy` (more than one fails), and `final_replacement()` follows it until a term that is not deprecated (a cycle fails with the chain). The mapping applies it to every target, and the `rewrite` and `links` commands use the same targets (`migration_terms()`), so the three agree; `config/term_renames.json` and `term_renames()` stay the history. `docs/migrating-from-aec.md` says so. Tests: no target of the mapping is deprecated; a chain A -> B -> C maps to C; a cycle fails; a term that is not deprecated is not followed; the two `inlineReferencesLayout` rows land on `adsym:referencesLayout` (skipped until [#344](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/344) deprecates the symbology property).
- Verified: on `main` the regenerated mapping is unchanged (no target is deprecated yet); in a throwaway worktree with #344 merged, the two rows move to `referencesLayout` and the skipped test runs and passes. The tests as CI runs them.
- Next: once #344 is merged, merge `main` here and regenerate `migration/aec_to_adiro.ttl` (or let whichever lands second do it); the published-mapping test fails until then, which is the reminder.

## 2026-12-08 - Review of [#367](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/367) applied ([#355](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/355))

Applied for the maintainer on the author's branch ([review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/367#pullrequestreview-6241526228)), after merging #344's branch (worklog conflict only, both kept).
- New shape file `data-validation/uc03-targets.shacl.ttl`: at most one accepted `ReferencedDrawingField` assertion in force per mention (two accepted drawings passed every shape and were promoted to two `denotesDrawingSheet` edges); a `ReferencedLayoutField` target in force, and a `referencesLayout` edge, is a Layout of the drawing the reference's drawing number names (a correction of the drawing left the old layout targets in force); a `ReferencedLayoutField` assertion supersedes only one read from the same printed number. The shared `SupersedesTheSameThing` is unchanged; the printed-number rule is a separate shape for this kind only (for `ReferencedDrawingField`, `assertedBy` is the subject, so the shared rule already covers it). No dependency link between assertions was added: the shape reports the stale targets, and the comment of `ReferencedLayoutField` says a correction leaves them to be rejected or superseded.
- Tests: conforming and violating graphs for each rule in `tests/test_data_validation.py`; the fixture of `tests/test_uc03_reference_targets.py` now passes the shapes (`acceptedBy`, containment, `:drawingNumber`) and covers two layout targets and a superseded one. Checks changelog, data-validation guide and the symbology changelog follow.
- Not here: `adprov:expectedRange` is still checked nowhere (a gap of every kind, not this PR's); the UC-03 provenance profile is rewritten by [#368](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/368).
- Verified: `validate_ontology.py`, `generate_docs.py` (symbology pages only), the tests with the CI command.

## 2026-12-07 - `adiro_drawing_symbology`: the reference-target field kinds ([#355](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/355))

Two commits on `feat/355-reference-target-field-kinds`, built on `feat/343-deprecate-inline-references-layout` ([#344](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/344)), because one `referencesLayout` for every reference is what makes two kinds enough; part of [#350](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/350). (1) `ReferencedLayoutField` (to `referencesLayout`, range `Layout`) and `ReferencedDrawingField` (to `denotesDrawingSheet`, range `DrawingSheet`), as decided in [Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347) (gap G2, conventions 1, 2 and 4). The drawing kind's assertion is about the mention, the subject of `denotesDrawingSheet`; the layout kind's is about the reference and `assertedBy` the layout mention. In no scheme: their values are linked to an index, not looked for on the drawing. The comments say "an entity-linking step" rather than naming `EntityLinking` ([#351](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/351)), so the pull requests can merge in any order. Tests in a new file, `tests/test_uc03_reference_targets.py`, so they do not meet the tests that [#356](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/356) adds to `tests/test_uc03_semantic.py`. (2) Regenerated pages.
- Names: `ReferencedLayoutField` and `ReferencedDrawingField`, chosen here (#347 left them open); "drawing", not "sheet", as AGENTS.md asks of a new term.
- Verified: `validate_ontology.py`; `compat_diff.py` (MAJOR, from #343; the two kinds are `TERM_ADDED`); the tests (697 passed); the reasoner (`run_reasoning.sh`: consistent, OWL 2 DL; the ROBOT errors are the standing `deprecated_class_reference` rows and one `deprecated_property_reference` that #343 itself introduces); the regenerated pages of `adiro_drawing_symbology`.
- Deferred: UC-03 CQ 6.1 to 6.3 and 7.3, proposed in [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349), once #349 is settled. Retarget the pull request to `main` once #344 is merged.

## 2026-12-08 - Review of #365: `NotAttempted` names what it depended on ([#353](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353))

Applied the [review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/365#pullrequestreview-6241524896) on `feat/353-not-attempted-outcome`, after merging `feat/352-inconclusive-outcome` (with its review fixes and `main`; the changelog and the worklog kept both sides). (1) Medium: `dv:NotAttemptedNamesWhatItDependedOn` in `data-validation/assertions.shacl.ttl`, a warning when the step of a `NotAttempted` assertion records no other field assertion with `prov:used` or `inferredFrom`; conforming and violating graphs in `tests/test_data_validation.py` (no step, a step that used only its configuration, a step that used the assertion itself), with `changelogs/checks.md` and the row of `docs/contribute/data-validation.md`. (2) Minor: `hasOutcome`'s definition and the section header of the outcomes say "or why it did not search"; the header no longer says every outcome follows the ground-truth statuses. (3) Minor: the malformed-reading test refuses `Inconclusive` and `NotAttempted` on a `TextReading`. (4) Minor: the UC-01 ORSD lists `NotAttempted` in the same v0.26 entry as `Inconclusive` (design note of §2.1, promotion paragraph, CQ 4.6 and its reasons, §6), and the CQ 4.6 test pins it.
- Verified: `validate_ontology.py`; the tests (716 passed); regenerated pages of `adiro_provenance` only.

## 2026-12-07 - `adiro_provenance`: the outcome `NotAttempted` ([#353](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353))

Two commits on `feat/353-not-attempted-outcome`, built on `feat/352-inconclusive-outcome` because both edit the outcome list, its definition, the field-assertion shape and their tests; part of [#350](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/350). (1) `NotAttempted` as decided in [Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347) (Q2, narrowed): only for a value whose prerequisite is missing or not accepted, with the UC-03 example, the `prov:used` link to the assertion it depended on, and the by-design case left to the step's `Configuration` with no assertion ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)). `AssertionOutcome`'s definition adds "or why it did not search". The shape, `changelogs/checks.md`, `docs/contribute/data-validation.md` and the tests follow, as for `Inconclusive`. (2) Regenerated pages.
- Version: MINOR (`TERM_ADDED`); see the note on #350.
- Verified: `validate_ontology.py`; `compat_diff.py`; the tests (693 passed); the reasoner (`run_reasoning.sh`: consistent, OWL 2 DL; the 14 standing `deprecated_class_reference` errors only); the regenerated pages of `adiro_provenance`.
- Deferred: UC-03 CQ 7.1, proposed in [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349), once #349 is settled.

## 2026-12-08 - Review of [#344](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/344) applied ([#343](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/343))

Applied for the maintainer on the author's branch ([review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/344#pullrequestreview-6240218653)). Merged `main` first (conflicts: this worklog, both entries kept; the UC-03/UC-01 row of the use-case README, v0.14 and v0.25).
- The CQ 2.1 query of the UC-03 ORSD §5 types `?sym a adsym:ReferenceSymbol`: with the wider domain of `referencesLayout` the untyped query also returned inline references, while CQ 2.1 asks for the symbol. Recorded in the v0.14 entry (no new version: v0.14 is this pull request's).
- `InlineLayoutDrawingReference`'s comment names `referencesLayout`, not the deprecated `inlineReferencesLayout`; changelog entry amended.
- The migration mapping, which still sends the old `inlineReferencesLayout` IRIs to the now deprecated symbology property, is [#374](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/374) (the generator follows `isReplacedBy` to the final replacement). The metadata stub points straight to `referencesLayout`, as decided.
- Verified: `validate_ontology.py`, `generate_docs.py` (only the symbology pages committed), the tests with the CI command.

## 2026-12-04 - `inlineReferencesLayout` is deprecated into `referencesLayout` ([#343](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/343))

Decided with the user in review of UC-03 (naming rule and deferrals in [#342](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/342)): `referencesLayout` and `inlineReferencesLayout` stated the same fact, that a whole reference points to a Layout, and differed only in the kind of reference they started from. `referencesLayout` now has the domain `ReferenceExpression` (it was `ReferenceSymbol`), with a definition and comment for every reference; `inlineReferencesLayout` is deprecated (`owl:deprecated`, `dcterms:isReplacedBy referencesLayout`, released label kept) and is a sub-property of `referencesLayout`, so data written with it is still read as `referencesLayout`. Not `owl:equivalentProperty`, as the deprecated classes use: an equivalent property would carry the domain `InlineLayoutDrawingReference` onto every `referencesLayout` statement, and a reasoner would type every marker as an inline reference. The deprecated `inlineReferencesLayout` of `adiro_drawing_metadata` (equivalent to the symbology one) now names `referencesLayout` as its replacement, so following `isReplacedBy` does not land on a deprecated term; its equivalence is kept. UC-03 is v0.14 (MAJOR in substance), with the semantic-references note, the use-cases README and `tests/test_uc03_semantic.py` (a new test checks the deprecation and the absence of an equivalence).
- Verified: `validate_ontology.py` (no new finding); the tests (`tests/`, the CI command, plus `pyyaml` for `test_workflow_tokens.py`, which the local ad-hoc environment lacked); `ENFORCE=1 run_reasoning.sh` (HermiT consistent, DL profile clean; ROBOT adds one `deprecated_property_reference`, the metadata stub's equivalence to the now deprecated symbology property, a deprecation-only finding); `compat_diff.py` (symbology MAJOR: `SUPERPROPERTY_CHANGED`, `DOMAIN_CHANGED`; metadata PATCH); `mkdocs build --strict`. The regenerated `aec_drawing_metadata.html` (only a reordering) is left out.
- Not done here: the two-level table and the deferral reasons of #342 in UC-03 §2.3 and the semantic-references note, which wait for the UC-03 provenance alignment; the CQ 3.x queries still name `hasReferenceSymbol` and so count markers only, as their questions ask.

## 2026-12-09 - Use-case numbering: a marker with no entry is reported, and angle-bracket links are numbered ([#391](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/391))

From the review of [#393](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/393#pullrequestreview-6266014250). `use_case_versions.py check` now fails a pull request that adds an `Unreleased` marker, in a use case's document (`MARKER`) or in one of its design notes (`NOTE_MARKER`), when that use case has no `unreleased/` entry: `number` reaches a use case only through an entry, so the marker would have stayed "Unreleased" on the published page. Only the markers the pull request adds count (more than on the base), so an old one does not block an unrelated change. `NOTE_MARKER` also accepts a link in angle brackets (`[Unreleased](<../UC-09 Example.md#9-version-history>)`). The new-use-case test's document no longer carries the fixture's marker (a new use case states its own first version, and the check would now report it, rightly). `AGENTS.md` says so.
- Verified: `tests/test_use_case_versions.py` (23, five new); `check --base origin/main` on this branch passes.

## 2026-12-09 - Use-case numbering also numbers the design notes' markers ([#391](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/391), follow-up of [#392](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/392))

Found while converting the open pull requests to #391: #344 and #368 mark amendments in UC-03's design notes with links to the document's history (`[v0.14](../UC-03-….md#10-version-history)`, and once `[UC-03 v0.14](…)`). `number` rewrote only the document's own `[Unreleased](#…)` markers, so these would have stayed "Unreleased". It now also rewrites, in the use case's other pages (not its `unreleased/` entries), `[Unreleased](…#N-version-history)` and `[UC-NN Unreleased](…)`. `AGENTS.md` says so.
- Verified: `tests/test_use_case_versions.py` (18; the new test fails without the change).

## 2026-12-09 - Use-case versions are numbered on merge, not in each pull request ([#391](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/391))

Two open pull requests that changed one use case each numbered its next version by hand, so both claimed the same one and conflicted on the header, the history and the README cells, which the worklog bot cannot resolve (#344 twice on the README row; #364 renumbered from v0.26 to v0.28 by hand). An `## Unreleased` section in the document would not have helped: the numbering on `main` and the next pull request's entry both insert at the top of the history, which git reports as a conflict. So each pull request writes its entry to a file of its own, `UC-NN/unreleased/<name>.md`, and marks its passages `[Unreleased](#N-version-history)`.
- `scripts/use_case_versions.py`: `number` (in `generate-deploy-docs.yml`, before the build, default branch only, committed on its own as the ADIRO Bot): next version per use case, the entries in file-name order into a new history entry (`{previous}` / `{version}` filled in), the old entry relabelled (`current — draft` → `draft`; UC-03's `current` / `previous` scheme moved along), the markers, the header and both README cells; `check --base` (in `tests.yml`): fails a pull request that changes a use case's version itself, or writes an entry that is empty or cannot be numbered. A new use case states its own first version.
- `unreleased/` is excluded from the site (`mkdocs.yml`); `AGENTS.md` and `docs/contribute/adding-ontologies.md` describe the rule.
- Checked: `number` on copies of UC-01, UC-03 and UC-07 (v0.28, v0.14, v0.4, labels, header and README cells right); `tests/test_use_case_versions.py` (16), and the docs-navigation, workflow, CI-split, pages-deploy and worklog-bot tests. Not checked: the deploy step on GitHub, which runs only from `main`.
- Next: convert the open pull requests that number a use-case version (#365, #368, #383; #344 and #364 if still open).

## 2026-12-08 - Review of #364: UC-01 names `Inconclusive` ([#352](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/352))

Applied the [review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/364#pullrequestreview-6241524242) on `feat/352-inconclusive-outcome`, after merging `main` (the changelog and the worklog kept both sides, the branch's entries first). (1) Medium: the UC-01 ORSD goes to v0.26 (MINOR): CQ 4.6 names the reason `Inconclusive`, reviewed like `Empty` and `Illegible`; the promotion paragraph lists every outcome-only assertion (`Failed` was missing since v0.18); the §6 `AssertionOutcome` row; the README row and milestone table. A parametrised test pins `Failed` and `Inconclusive` as CQ 4.6 reasons. (2) Minor: `Inconclusive`'s comment and its changelog entry say the assertion carries the evidence record's identifier as `dcterms:identifier` ([Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347), convention 9).
- [#365](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/365) (`NotAttempted`) adds to the same v0.26 entry, so the two land as one UC-01 version when merged in order.
- Verified: `validate_ontology.py`; the tests (708 passed); regenerated pages of `adiro_provenance` only (pyLODE shows no individuals, so its HTML is unchanged).

## 2026-12-07 - `adiro_provenance`: the outcome `Inconclusive` ([#352](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/352))

Two commits on `feat/352-inconclusive-outcome`, part of [#350](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/350). (1) `Inconclusive` as decided in [Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347) (gap G3): definition, a comment that sets it apart from `NotFound` and `Failed` and says where the reason is kept, added to the `owl:oneOf` of `AssertionOutcome`, whose definition reads "settled on no value" and whose comment says it is for a field assertion only. `data-validation/assertions.shacl.ttl` lists only the published outcomes, so it accepts `Inconclusive` too, with `changelogs/checks.md` and `docs/contribute/data-validation.md`; the reading shape is unchanged. The tests of the outcome list and of the shape name the new value. (2) Regenerated pages.
- [#353](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353) (`NotAttempted`) edits the same lines, so it is built on this branch.
- Version: MINOR (`TERM_ADDED`), as for `Failed` in 2.2.0; see the note on [#350](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/350).
- Verified: `validate_ontology.py`; `compat_diff.py`; the tests (693 passed); the reasoner (`run_reasoning.sh`: consistent, OWL 2 DL; the 14 standing `deprecated_class_reference` errors only); the regenerated pages of `adiro_provenance`.
- Deferred: UC-03 CQ 7.2, proposed in [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349), once #349 is settled.

## 2026-12-08 - `adiro_provenance`: the review of [#363](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/363) ([#351](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/351))

Applied for @alelom on `feat/351-entity-linking-step-kind` after merging `main` (with [#250](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/250); changelog and worklog conflicts kept both sides, this branch's first, in one `### Added` block). What `NotFound` means after a linking moved from `EntityLinking`'s comment to `StepKind`'s, as #351 item 3 asks (the identifier was read and no entity in the index matched it; still not confirmed, consistent with `NotFound`'s "not confirmed"), and `NotFound`'s comment says that what was searched for depends on the kind of the step. The earlier entry's claim that this branch and [#361](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/361) touch different lines was wrong: git reports a conflict in the `StepKind` block, to be resolved by hand by whichever merges second. `hasStepKind`'s definition refers to the values of `StepKind` instead of listing three. UC-01 ORSD v0.26 (MINOR): the `StepKind` row of §2.1 says which kinds UC-01 uses; no other open pull request edits UC-01.
- Not changed, pending a decision: the label case ("Entity linking", sentence case like the other step kinds, against "Entity Linking" in the #347 decision).
- CQs: UC-03 CQ 6.1 to 6.3 land in [#360](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/360) after [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348), per [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349#discussioncomment-20232630); the description says so.
- Verified: `validate_ontology.py`; the tests; the regenerated pages of `adiro_provenance` (other pyLODE pages left out).

## 2026-12-07 - `adiro_provenance`: the step kind `EntityLinking` ([#351](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/351))

Two commits on `feat/351-entity-linking-step-kind`, part of [#350](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/350). (1) `EntityLinking` as decided in [Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347): label "Entity linking", `skos:altLabel` "Entity resolution" and "Resolution", the definition as proposed there, and a comment on why it is not called entity resolution, on the index version recorded with `prov:used` (convention 6) and on what `NotFound` after it means; added to the `owl:oneOf` and the definition of `StepKind`. A test in `tests/test_assertion_vocabulary.py` pins the four kinds and the altLabels. (2) Regenerated pages.
- What `NotFound` after a linking means is in `EntityLinking`'s comment, not in `StepKind`'s, which [#354](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/354) also edits: the two pull requests touch different lines.
- Version: `compat_diff.py` reads the change as MINOR (`TERM_ADDED`), as the bump rules say for a new individual and as `Failed` was added to the outcomes in 2.2.0. #347 and #350 assumed that a new value of a closed list is MAJOR; the bump rules do not say so, since no existing data becomes invalid. Raised on #350.
- Verified: `validate_ontology.py`; `compat_diff.py`; the tests (694 passed); the reasoner (`run_reasoning.sh`: consistent, OWL 2 DL; the ROBOT report's 14 errors are the standing `deprecated_class_reference` rows); the regenerated pages of `adiro_provenance`.
- Deferred: UC-03 CQ 6.1 to 6.3, proposed in [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349), once #349 is settled; CQ 6.1 also needs [#355](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/355).

## 2026-12-09 - Quality assessment: a held results branch is not re-assessed after every deploy ([#372](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/372))

From the re-review of [#375](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/375#pullrequestreview-6260321566): while someone else's commit holds `quality/next`, the open PR's results stay behind, so `stale --also` kept answering `true` and every deploy re-ran both tools and repeated the "was not pushed" comment. Now the gate skips the tools after a deploy when `quality/next` carries another author's non-merge commits (a monthly or manual run still runs and reports it), and the push step comments only when the PR's latest comment is not already that notice. The bot's author name is one workflow-level `BOT`, shared by the gate and the push step.
- Verified: `tests/test_quality_assessment.py` (20, one new); every step's script passes `bash -n`. Not verified: the workflow on GitHub, which runs only from `main`.

## 2026-12-08 - [#375](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/375): the review of the quality-assessment workflow applied ([#370](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/370), [#372](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/372))

- The push to `quality/next`: the checkout keeps no credentials (`persist-credentials: false`), because git would send the stored read-only `GITHUB_TOKEN` header before the bot token in the URL and the push would be refused; it pushes to an explicit URL, leased on the head it saw, with the token masked in git's error. `fetch-depth: 0` so the branch can be compared with `main`.
- The branch is rebuilt from `main` and force-pushed, so the run now refuses to push when the branch carries a non-merge commit by anyone but the ADIRO Bot (a triage made there), and comments on the pull request instead. The pull request's body says to triage in a pull request of its own.
- After a release, `stale --also` reads the results of `quality/next` as well, so a release is assessed once, not on every deploy until the results pull request is merged.
- `run_foops` catches every `OSError` (a dropped connection is not a `URLError`) and `http.client.HTTPException`; `run_oops` records any failure, including a malformed output that rdflib cannot parse, as "not assessed".
- Verified: `tests/test_quality_assessment.py` (19, seven new); each step's script passes `bash -n`. The results do not change (no re-run of the tools). Not verified: the workflow on GitHub, which runs only from `main`.

## 2026-12-08 - OOPS! and FOOPS! assessment, re-run after each release ([#370](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/370), [#372](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/372))

`scripts/quality_assessment.py` runs both tools on every released module (the snapshot in `versions/`, at the module's `owl:versionInfo`), writes `docs/quality/results.json`, and generates `docs/specification/quality-assessment.md` from the results and `config/quality_triage.json`. `.github/workflows/quality-assessment.yml` re-runs it after a deploy that follows a release (it compares the released versions with the assessed ones), monthly and by hand, never on a pull request; the ADIRO Bot opens or updates one PR (`quality/next`) and one tracking issue while findings are untriaged; a push of the triage file re-counts them. Added to `alert-on-failure.yml`.
- Tools, checked by running them here: FOOPS! 0.4.0's release JAR is its server (it ignores `-ontURI`), so the job runs it locally and POSTs `/assessOntology`, the public API's endpoint (SHA-256 pinned). The hosted OOPS! did not answer at all on 2026-12-08 (HTTPS timed out, port 80 only redirects), so OOPS! is built from a pinned commit of its repository (`oeg-upm/OOPS`, Apache-2.0) and its command line run offline on each released file.
- Findings of the first run: OOPS! reads only RDF/XML, follows `owl:imports` over the network (it charged each module with its imports' pitfalls), and reads files in the platform's encoding; so each module is assessed without its imports (the merged suite covers them together), and Java runs with `-Dfile.encoding=UTF-8`. One OOPS! check crashes inside the tool (`ConcurrentModificationException`) on most inputs; the count is recorded and shown. P30 and P31 name only an opaque group IRI, so the page says their members are not listed.
- Result: 82 findings; 39 triaged (fix: #284 registries, #87 undescribed facade terms; intentional: #21 no inverses, the deprecated rename stubs' equivalences, the typing stubs; not applicable: terms of other modules read without the imports, SKOS classes). 43 left untriaged for a decision: FOOPS! FIND2, OM2, OM3, OM5_1 (all modules); OOPS! P04, P10, P11, P20, P21, P30.
- Verified: the assessment end to end on this machine (FOOPS! as a local server, OOPS! built with Maven 3.9.9 from the pinned commit); `tests/test_quality_assessment.py` (12); the workflow-token, docs-navigation and CI-split tests. Not verified: the workflow itself, which runs only on `main` (after merge: `gh workflow run quality-assessment.yml`).
- Next: the decisions on the untriaged findings; after merge, a manual run to check the bot PR and the tracking issue.

## 2026-12-08 - [#362](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/362): `ReferenceMembersField` renamed `ReferenceIdentifiersField`, and the review applied ([#356](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/356))

Applied the maintainer's [decision](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/362#issuecomment-7517815901) and the [review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/362#pullrequestreview-6241522594) on the author's branch, after merging `main` (no conflict).
- Renamed to `ReferenceIdentifiersField` ("Reference Identifiers Field"): the suite calls the printed parts of a reference identifiers. Under the [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348#issuecomment-7516780825) decision the kind keeps one use (the identifiers could not be settled); "a detected `ReferenceSymbol` is not a reference" is the rejection of its type assertion, so the definition, the `NotFound` sentence and the advice on leaving refuted symbols out of a query are gone. "Printed numbers" became "identifiers" (a number, a letter or a grid coordinate) in the definition, comment, banner and changelog.
- The second test now checks something of this kind: an accepted, value-bearing assertion of it about a `ReferenceSymbol` gives no `referencesLayout` edge, while the same assertion of a kind mapped to `referencesLayout` does. Checked by two mutants (the term removed; the term given a mapping): each fails it.
- The import pin of `adiro_drawing_symbology` now records the `adprov:FieldKind` use it gets through `adiro_drawing_metadata`. No direct `owl:imports` of `adiro_provenance` added: that is a decision left to the maintainer.
- Not here: naming `Inconclusive` in the comment. It is not on `main`; the PR should merge after [#364](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/364), and the comment can name it then. CQs served: UC-03 CQ 7.2 only (CQ 7.5 now covers type assertions under #348); the list comes from [#360](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/360).
- Verified: `validate_ontology.py`, the test suite, the regenerated pages of `adiro_drawing_symbology`.

## 2026-12-07 - `adiro_drawing_symbology`: `ReferenceMembersField` ([#356](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/356))

Two commits on `feat/356-reference-members-field`, part of the UC-03 provenance work tracked in [#350](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/350). (1) The new field kind, for an assertion about a whole reference when no single printed number can be asserted about ([Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347), conventions 10 and 11); no `mapsToFieldProperty`, in no scheme, as `UnidentifiedField`. The module declares `adprov:`. Two tests in `tests/test_uc03_semantic.py`: the kind is in no scheme and maps to no property, and the UC-01 promotion query writes nothing for an accepted assertion of it (checked by a mutant: with a mapping added, it promotes). (2) Regenerated pages.
- Name: `ReferenceMembersField`, after the wording accepted in #347 ("the field kind for the members of a reference"); `ReferenceContentField` was the alternative. #347 left the name open, so it is for review here.
- The comment does not name `Inconclusive` ([#352](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/352)), which is not in `adiro_provenance` yet, so the two can merge in either order; it can name it once both are in.
- Verified: `validate_ontology.py`; `compat_diff.py` (MINOR: `TERM_ADDED`); the tests (695 passed); the reasoner (`run_reasoning.sh`: consistent, OWL 2 DL; the ROBOT report's 14 errors are the standing `deprecated_class_reference` rows, none on the new term); the regenerated pages of `adiro_drawing_symbology` (the pyLODE pages of the untouched modules left out).
- Deferred: the CQs it serves (UC-03 CQ 7.2, 7.5 and the shared fragment, proposed in [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349)) go into the UC-03 ORSD once #349 is settled.

## 2026-12-08 - `adiro_provenance`: the review of [#361](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/361) ([#354](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/354))

Applied on the author's branch, by agreement. (1) The `NotFound` commit is reverted by a new commit (no history rewrite): its sentence overlapped `NotPrinted`, contradicted UC-01 CQ 4.6, and served only option (a) of [Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347) Q3, which [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348) replaced with the type assertion; the changelog entry goes with it, so the entry below no longer describes what the PR does. (2) `StepKind`'s comment no longer says the kind tells what a step looked for; the UC-01 ORSD goes to v0.26 (MINOR; v0.25 is the interrupted-runs change of #250, merged from `main`): markers on the FR 11 design note and the CQ 11.4 reading, and G13 records the decided property on the step naming the class looked for ([Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349#discussioncomment-20232630)), not added here. (3) The text-layer sentence is a rule for the data writer: a text-matching step records no `prov:used` of a page without a text layer. (4) `FieldKind` and the section header say "usually in a field-kind scheme" and name `UnidentifiedField`, kept out of every scheme. (5) `RegionDetection`'s definition reworded as the review suggested.
- Verified: `validate_ontology.py`; the tests (as CI runs them); the regenerated `adiro_provenance` pages (the pyLODE pages of untouched modules left out).
- Open: the release should not ship the widened `RegionDetection` without the G13 property; if that PR runs late, a `hold` for `adiro_provenance` in `config/release_overrides.json` (the maintainer's call). Merge order suggested by the review: #364, #365, #363, then #361 (conflicts in the `StepKind` lines and the changelog's `### Changed` heading).

## 2026-12-07 - `adiro_provenance`: `RegionDetection` and `FieldKind` widened, `NotFound` clarified ([#354](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/354))

Three commits on `feat/354-widen-region-detection-and-field-kind`, annotation-only, part of the UC-03 provenance work tracked in [#350](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/350). (1) `RegionDetection`'s definition says "by any method", and a new comment names matching the page's text against known numbers as one ([Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347), Q1); `StepKind`'s comment adds that a step that matches text has not searched a page without a text layer. `FieldKind`'s definition is "a kind of value read from a drawing", in a scheme "such as" the `TitleblockFieldScheme`, and the section header follows. (2) `NotFound`'s comment adds that an accepted assertion is a confirmed absence; it waits for the confirmation of the Q3 details in #347 and is a commit of its own so it can be dropped. (3) Regenerated pages.
- Verified: `validate_ontology.py`; `compat_diff.py` (PATCH: annotation changes on `FieldKind`, `RegionDetection`, `StepKind`, `NotFound`); the tests (692 passed; `test_workflow_tokens.py` needs `pyyaml`, which the local command lacked, and passes with it); the regenerated pages of `adiro_provenance` (the pyLODE pages of the untouched modules left out). Not run: the reasoner (no axiom changes).
- Deferred: the diagram of one match recorded as `RegionDetection` then `EntityLinking` goes into the UC-03 profile with [#359](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/359), once `EntityLinking` ([#351](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/351)) exists. The CQs this change serves (UC-03 CQ 5.5, 6.1, 6.4, proposed in [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349)) are added once #349 is settled.
- Open: UC-01 CQ 11.4 reads every page a region detection used as searched for a title block (UC-01 open point G13). With region detections that match text in the same store, that reading no longer holds; a step would need to say what it looked for. To raise in #349 or on G13.
- Next: review; then [#355](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/355) and [#356](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/356).

## 2026-12-08 - checks: review of the duplicate layout number warning ([#358](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/358), PR [#366](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/366))

The four minor findings of the review, applied on `feat/358-duplicate-layout-number-warning` for the author. (1) The message names the number (`{?value}`), so two duplicated numbers on one drawing give two distinct lines. (2) The shape also targets the subjects of `hasLayout` (an untyped drawing, since a run infers no domain), and a drawing's layouts include those it `contains` that are typed `Layout`. (3) The numbers are compared once the white space around them is removed; case and leading zeros stay distinct, a conservative choice the shape's comment states. (4) The 2026-12-07 entry below said "one result per pair" and the PR description "one result for the drawing": both now say one result per drawing and duplicated number (pyshacl merges identical results, and the query is `DISTINCT`), and a test pins three layouts sharing a number to one warning. Tests for each case; `changelogs/checks.md` and `docs/contribute/data-validation.md` follow.
- Verified: the full test suite locally; the PR checks after the push.
- Deferred: nothing new. UC-03 CQ 7.4 still waits on [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349).

## 2026-12-07 - checks: a warning on duplicate layout numbers within a drawing ([#358](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/358))

One commit on `feat/358-duplicate-layout-number-warning`, part of [#350](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/350). A SPARQL constraint in `data-validation/uc03-composition.shacl.ttl` on `DrawingSheet`, severity `sh:Warning`: two layouts (`hasLayout`) with the same `layoutIdentifier` (compared as strings) give one result per drawing and duplicated number, the number as the value ([Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347), convention 4). The file's header says it is the one warning among violations. Two tests: distinct numbers (and an unnumbered layout) conform; a duplicate on one drawing is one warning on that drawing, not on another drawing with the same number, and the run exits 0. The test drawings carry an author so the UC-01 authorship warning stays out of the results. `changelogs/checks.md` and `docs/contribute/data-validation.md` follow.
- Verified: the tests (695 passed). No ontology change, so no reasoner run or regenerated pages.
- Deferred: UC-03 CQ 7.4, proposed in [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349), points to this shape once #349 is settled; the UC-03 provenance profile names it with [#359](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/359).

## 2026-12-08 - Interrupted runs, job durations and index revisions: [#250](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/250) brought up to date ([#249](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/249), [#371](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/371))

The branch was 230 commits behind `main` (its one commit dates from 2026-10-29). Merged `main` taking `main`'s side of the nine conflicting files, then re-applied #249 to their current text in a separate commit: `adprov:` prefix, the module's split definitions (the sentences go in `InferenceMeta`'s `rdfs:comment`), UC-01 ORSD v0.25 (v0.24 is now on `main`; CQ 10.5 to 10.7 were still free). Added #371, decided on [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349#discussioncomment-20232630): the PROV-O stub `prov:wasRevisionOf`, for the index versions an entity-linking step matches against (UC-03 CQ 6.2).
- Decisions: `wasRevisionOf`, not a date or a parameterised CQ (each drawing set has its own index, so "the latest date" is not "the current version"; the graph alone must answer). The CQ 6.2 query is pinned by `tests/test_index_revisions.py` until the UC-03 ORSD records it with the other UC-03 CQs ([#360](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/360)); it needs `DISTINCT`, since a version revised twice is reached twice.
- Not here: the sentence for convention 6 of the UC-03 provenance profile, which [#368](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/368) rewrites (the profile on `main` predates #347 and has no convention 6).
- Verified: `validate_ontology.py`; the run-continuation, index-revision, UC-01 query, data-validation and docs-navigation tests (151 passed after the change below, pyshacl included as CI runs it); the regenerated pages.
- Then, after [Discussion #251](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/251) was decided (scope A and C: run state and quality signals from existing terms; B, how the process performed, out): CQ 10.7 (a job's elapsed and processing time) and its query are dropped, and an extraction job is a `prov:Activity` its runs are `dcterms:isPartOf`, as the data an extraction already writes has it, not "a first run and the runs that continue it". `prov:wasInformedBy` keeps its own meaning (this run skipped that run's pages): a run started again with the same settings after one that recorded nothing joins the job without it, and the previous CQ 10.6 would have counted it as a job of its own. A run with no job is read as a job of its own. No new term.
- Review of #250 ([review](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/250#pullrequestreview-6241959405)): a run stopped before its first step was in neither CQ 10.5 nor CQ 10.6, so both now also find a run by the job it shares with a run that recorded a step (never a step itself; after the re-review, as what is part of its job without being a step, so a job's only stepless run is found too); and a time with no time zone is a warning in `runs.shacl.ttl`, since `sh:lessThanOrEquals` reports a pair it cannot order as though out of order. Tests: run G in the fixture, two time-zone cases.
- Next: CI, review; after the release, the private pipeline vendors `adiro_provenance` 2.4.0 and checks 1.1.0 and uses CQ 10.5 and 10.6 (tracked internally).

## 2026-12-02 - adiro_drawing_metadata split, and the title-block terms cite their standards ([#264](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/264), [#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273), [#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339))

Four commits on `feat/264-split-and-cite-drawing-metadata`, all annotation-only. (1) The split: 68 terms, the opening sentence of each comment to `skos:definition` word for word (`scripts/split_definitions.py`; `TitleblockFieldScheme` by hand, the script does not handle a concept scheme); the five deprecated reference stubs keep their comment. (2) Definitions that only restated the name rewritten against the axioms (19 terms), and "sheet" to "drawing" where it meant the drawing ("drawings" to "layouts" where it meant the views on one drawing); kept for the paper (`sheetSize`, `SheetSizeField`). (3) The #264 citations on 14 terms. (4) The #339 rule: 15 definitions lose an example that is not a kind of the term or one value form; the example opens the comment, the citation stays last.
- Citations: the user checked every ISO clause against the standard text (ISO 7200:2004, ISO 9431:1990, ISO 5457:1999 with Amd 1:2010, ISO 19650-1:2018; all current on 2026-12-01). ISO 5457 §4.1 is cited "as amended by" the Amd, which replaced its text. The UK National Annex statements were checked against the UK BIM Framework Guidance Part 2, Edition 6, §3.1 (what the 2021 revision of the annex changed): only the P/C revision numbering holds and is cited (`revisionCode`); the container identifier (`drawingIdentifier`), the status codes (B deprecated, CR removed) and the role code (`DisciplineField`, now the discipline) were left out. `isCheckedBy` drops the issue draft's claim that most AEC title blocks name a checker (no survey cited).
- Deferred: `StatusCode` gets no citation until [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263) decides what it records; `DisciplineField` has no ISO clause. The issue #264 body still lists the dropped UK entries and is to be updated.
- Verified: `validate_ontology.py` (all modules), `compat_diff.py` (PATCH, annotation changes only), the tests (690 passed); the regenerated pages (the pyLODE pages that change order on every run left out). Not run: the reasoner (no axiom changes).
- Next: review; then the #273 and #339 checklists for this module, and the remaining modules (#338, #340).

## 2026-12-03 - `adiro_discipline_core`: the review of [#340](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/340)

Applied the reviewer's findings and decisions: `StructuralMember` is "a rigid linear structural component", no longer one "of a frame or truss" (which left out a simply supported or transfer beam); `FacingMaterial`'s definition no longer calls it a material (it is a root class, not a subclass of `Material`); `FireLifeSafety`'s ends "; a specialisation of architectural", as its axiom says; the comments of `Mechanical` and `Civil` are sentences ("It covers, for example, …"). The notes "Can be a standalone label." (`FacingMaterial`, contradicted by its `isComputerVisionLabel false`) and "Part of a support type." (`StructuralComponent`, no such term in the suite) are removed, not moved, by the reviewer's decision. The changelog's first two entries say so and no longer claim "no wording changes". Left as they are, by the same decision: `Square` (not made a subclass of `Rectangular`) and the eight "… as a construction material." definitions.
- Verified: `validate_ontology.py`; the tests (625 passed); the regenerated pages (the pyLODE reordering of untouched modules left out).
- Next: the same "part of support type" note on `FacadeSystem` in [#338](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/338).

## 2026-12-02 - `adiro_discipline_core`: the examples of `Metal`, `Slab` and `Upstand` stay in the definition ([#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339))

The user chose the plain reading of the "is a" test of #339 for every module: an example stays in the definition when "⟨example⟩ is a ⟨term⟩" holds, whether or not the example is modelled as a subclass. This reverses the earlier judgement call on `Metal` ("steel or aluminium"), `Slab` ("a floor or roof slab") and `Upstand` ("a parapet"), whose clauses return to the definition and whose comments are removed; it matches `adiro_drawing_metadata` ([#341](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/341)), which keeps `Table`'s schedule and `DrawingPackage`'s volume on the same reading. `ISection` keeps its example in the comment, as #339's own table places it.
- Verified: `validate_ontology.py`; a graph diff (only the definition and comment of the three terms change); the tests; the regenerated pages.
- Next: the rule's wording in `AGENTS.md` and on the annotation-properties page (the PR that closes #339) should say that a kind need not be modelled.

## 2026-12-02 - `adiro_discipline_core`: examples follow the rule of [#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339)

Applied the rule decided in [Discussion #337](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/337) to the split in progress: nine definitions (`Metal`, `Slab`, `Upstand`, `Polycarbonate`, `Clay`, `Mechanical`, `Civil`, `FireLifeSafety`, `Masterplan`) lose their example clause, which becomes a sentence of its own in `rdfs:comment`. Kept in the definition: the clauses that name modelled subclasses (`SectionShape`, `GenericShapeProperty`, `Linear`/`PanelStructuralComponent`, `StructuralComponent`, `StructuralMember`, `MEP`, `SectionProperties`, `StructuralProperties`), "used as a facing material" on the facing-material subclasses (defining), and `Architectural`'s "form, spaces and envelope" (the object of the definition). Judgement calls, confirmed by the user: `Metal`, `Slab` and `Upstand` move although "steel is a metal" holds, because the examples are not modelled as subclasses (as for `ISection`, which #339 lists as kind 3); `FireLifeSafety` and `Masterplan` move their colon lists.
- Verified: `validate_ontology.py`; the tests; the regenerated pages.
- Not done: the same pass on `adiro_drawing_metadata` (branch `feat/264-split-and-cite-drawing-metadata`). #339 stays open; it is closed by the pull request for the three modules already split.

## 2026-12-01 - `adiro_discipline_core`: definitions split from commentary, and definitions that say what a term is ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273))

The module's 58 terms that defined themselves in `rdfs:comment` were split the way `adiro_drawing_metadata` was (branch `feat/264-split-and-cite-drawing-metadata`, not yet merged): first mechanically with `scripts/split_definitions.py` (the whole comment became the definition except for `hasDiscipline`, which keeps its second sentence as the comment), then, in a second commit, 35 definitions that restated the name ("General property category", "A beam - …", "The architectural discipline.") were rewritten to say what the term is, in line with its axioms; acronym expansions and examples moved to the comment. The material classes ("Concrete as a construction material.") were left as they are: they say which sense of the word is meant.
- Verified: `validate_ontology.py`; the repository's tests (as `tests.yml` runs them); a graph diff of the second commit (only `skos:definition` and `rdfs:comment` of 35 terms change); the regenerated pages (the two pyLODE pages of the drawing metadata, whose order changes on every run, left out). No hand-written specification page quotes the changed definitions. Not run: the reasoner (no axiom changes).
- Next: the review of the PR; after it, `adiro_facade_discipline` is the last module to split.

## 2026-12-03 - `adiro_facade_discipline`: the review of [#338](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/338)

The reviewer found that the split hid the definitions that only echo the label: once they are `skos:definition`s, neither the "not yet split" warning nor the undescribed-term check of [#87](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87) lists them, while #340 and #341 reword theirs. The user chose to reword them here rather than open an issue: `FacadeSystem` (its note "part of support type" removed, as decided for `StructuralComponent` in #340), `LinearComponent`, `PanelComponent`, `PointComponent` (examples are their modelled subclasses), the three curtain-wall types, `TGU` (in the form of `DGU`'s), `SFS` (expansion in the comment), the three brackets and `GlazingProperties` (examples are its subclasses). Also from the review: `DGU`'s second sentence (rationale) moves to the comment, `CavityBarrier`'s definition says it is a type of gasket, and `Firestop`'s comment is a sentence that stands on its own.
- Verified: `validate_ontology.py`; the tests (625 passed); the regenerated pages (the pyLODE reordering of untouched modules left out).
- Not verified: the engineering wording of `HelpingHandBracket`, `PrecastRestraintBracket`, `SFS` and the curtain-wall types against a source; written from general practice, for the reviewer to check.

## 2026-12-02 - `adiro_facade_discipline`: `CavityBarrier`'s modelling note moves to the comment ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273))

From a check of the review points in the split PRs: `CavityBarrier`'s definition ended "modelled here as a kind of gasket", a note on how the term is modelled, which is commentary. It is now its `rdfs:comment`; the definition only loses the clause. `Gasket`'s "typically elastomeric" and `DGU`'s second sentence stay in the definition and are listed for the reviewer in the PR description, with the reworded comments of `Bracket` and `ShelfAngle`.
- Verified: `validate_ontology.py`; the tests; the regenerated pages.

## 2026-12-01 - `adiro_facade_discipline` split: definitions in `skos:definition` ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273))

The last module of #273 besides `adiro_discipline_core` (its own branch, `feat/273-split-discipline-core`). The 26 terms that defined themselves in `rdfs:comment` now carry that text as `skos:definition` (`@en`); every one of those comments only says what the term is (the two-sentence ones, such as `Mullion` and `DGU`, describe the thing in both sentences), so none keeps an `rdfs:comment`. Four definitions held an example that [#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339) (decided in [Discussion #337](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/337)) sends to `rdfs:comment`: `Firestop`, `Bracket` and `ShelfAngle` (instances of a related thing, kind 3) and `MineralWool`'s "typically behind spandrel panels" (a typical place, kind 4); each is now a comment sentence of its own and the definition only lost the clause. `Sealant`'s and `Firestop`'s functions stay in the definition (they tell the term apart). Otherwise wording, IRIs, axioms and labels unchanged; changelog entry under `[Unreleased]` (PATCH by `compat_diff.py`). Not touched, by the user's decision: the 70 terms with no description at all ([#87](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87)), and the short definitions that echo the label (`Stick curtain wall`, `Triple Glazed Unit`), which are #87-style rewording work.
- Verified: `validate_ontology.py` (no "not yet split" warning for the module); `pytest tests` as CI runs it; the regenerated pyLODE page shows 26 Definition rows (the other modules' pyLODE pages, which change on every run, left out).
- Next: once both splits merge, close #273.

## 2026-11-30 - Releases are published 90 s apart, for Zenodo ([#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275))

The release cut publishes one GitHub Release per module in a loop, a second apart. Zenodo archives each as a new version of one record and, given several at once, has lost some: `adiro_drawing_symbology-v6.0.0` on 2026-11-26 (accepted, never published), two of five on 2026-11-19 (redelivered by hand). `release-pr.yml` now waits `RELEASE_SPACING_SECONDS` (90) before each Release after the first; a Release that already exists (its snapshot re-dispatched) does not wait. A cut of six takes about 8 minutes instead of 6 seconds. Also removed: the sandbox Zenodo webhook of the 2026-11-17 test, which still received every real release.
- Verified: `tests/test_release_pr_workflow.py` (new test); the loop run in bash with a stub `gh` and a 1 s spacing. Not run: a real release cut; the next one is the test.

## 2026-11-30 - Zenodo failed every release of the 2026-11-30 cut: one licence in CITATION.cff ([#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275))

The release cut of [#326](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/326) published six releases; Zenodo accepted the six events and failed all six with "Citation metadata load failed." (read on the user's Zenodo page, account → GitHub → ADIRO). The only change to `CITATION.cff` since the last release that archived was [#331](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/331), which made `license` a list of two (`CC-BY-4.0`, `GPL-3.0-only`): valid CFF 1.2.0, but Zenodo's reader does not take it. `CITATION.cff` now names `CC-BY-4.0` alone, the licence of the ontologies people cite; `LICENSING.md` keeps the code as GPL-3.0. `tests/test_licensing.py` checks one value. The other option, a `.zenodo.json` beside the list, was set aside: it duplicates the authors and metadata in a second file.
- Next, after the merge: a `suite-2026-11-30` release so Zenodo archives the repository with the six new versions (retrying the six failed releases would read their tags, which hold the list). `adiro_drawing_symbology-v6.0.0` (2026-11-26) failed for another reason (the race between simultaneous releases) and is left: later archives contain it.
- Verified: `cffconvert --validate`, and `cffconvert -f zenodo` gives one licence; the tests.

## 2026-11-26 - The module headers carry what LOV reads ([#284](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/284))

Before submitting the modules to Linked Open Vocabularies, its own analysis (`lov.linkeddata.es/dataset/suggest?q=<module IRI>`, read-only) and its metadata recommendations (v1.1) were checked. The namespaces dereference correctly (Turtle by content negotiation through `w3id.org/adiro`). Found and fixed, decided with the user: no prefix (LOV takes it from `vann:preferredNamespacePrefix`), two disagreeing descriptions (an old `dcterms:description` beside the `rdfs:comment` introduction), no dates. Each live module now has `vann:preferredNamespacePrefix`/`Uri`, `dcterms:issued` (its first release under its name, from the tags) and `dcterms:modified` (its latest release), and `dcterms:description` is the introduction. `scripts/prepare_release.py` sets `dcterms:modified` at each cut. `tests/test_module_headers.py` and a release-cut test. Not done, by decision (the user's, after an explanation): `rdfs:isDefinedBy` on every own term (LOV recommends it; the hash namespaces already name each term's module). Recorded on `usage-of-annotation-properties.md`, a new section: ADIRO uses it on external stubs only, and when it would become worth adding.
- Verified: the tests; `validate_ontology.py`; the regenerated pages (the pyLODE page that changes on every run left out).
- Next: after the merge and the deploy, submit the six modules to LOV with the user's email (the user's choice), and record them on #284. The guide to adding a module (#304, PR #327) should name these header fields once both are merged.
## 2026-11-26 - Earlier releases are also licensed CC BY 4.0 ([#333](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/333))

Asked by the user, to reassure contributors and the catalogues (BE-OLS, LOV): every release of every module that states GPL-3.0 in its `dcterms:license`, `aec_*` included, is also CC BY 4.0, in addition to the GPL-3.0 it states. The user confirmed that the rights holders gave all permissions and that the wording is signed off. A granted licence cannot be withdrawn, so GPL-3.0 stays available too; the archived release files are not edited (a version's address serves what was released). `LICENSING.md` states the grant; the README and `AGENTS.md` follow; `scripts/release_notes.py` adds a Licence line to every future GitHub release. Tests in `tests/test_release_notes.py` and `tests/test_licensing.py`.
- 2026-11-27, review of [#334](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/334) by Tianyang: (1) "published before 2026-11-26" left out the six releases of 2026-11-26, which state GPL-3.0, so the latest release of every module was GPL-3.0 only; the grant now names every release that states GPL-3.0, with no date. (2) The `[Unreleased]` entry of #331 in the six changelogs said "Earlier releases keep the licence they were released under", which would have become the next release's notes (it is on `release/next`); it now says every earlier release is also CC BY 4.0. This PR must merge before the Release PR.
- Not done here: the descriptions of the releases already published (editing them is an outward change; asked separately), and the releases of the checks (`checks-v*`), which the signed-off wording does not name.

## 2026-11-26 - The ontologies are CC BY 4.0, the code stays GPL-3.0 ([#276](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/276))

Decided by the user, with the rights holder's approval: CC BY 4.0 for the ontologies and what is published with them, GPL-3.0 for the code, stated by two licence files and a map. `LICENSES/CC-BY-4.0.txt` (the official legal code), `LICENSING.md` (path by path; released versions keep their licence; no source drawing and no standard's text is licensed), the six live modules' `dcterms:license` (the three deprecated ones are not released again and keep GPL-3.0 with their final releases), a changelog entry each (PATCH by `compat_diff.py`), `CITATION.cff` lists both licences, a Licence section in the README, a paragraph in `AGENTS.md`, and `tests/test_licensing.py`. The internal tracker link was removed from #276's body.
- Verified: the tests; `validate_ontology.py`; the regenerated pages of the six modules (the pyLODE page that changes on every run left out).
- To check after the next release: that the Zenodo version shows both licences from `CITATION.cff`.
- 2026-11-26, review [6078740705](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/331#pullrequestreview-6078740705): (medium) the image guide let in an image licensed under other terms or cleared for publication only, which the map would have relicensed; the guide and `AGENTS.md` now admit only an image that can be published under CC BY 4.0 (own work, public domain, a compatible licence with its attribution, or cleared by its owner for CC BY 4.0). (minor) every path is on the map, with a default (anything not listed is GPL-3.0); the site's scripts and styles are code; the generated pyLODE pages carry pyLODE's styling and scripts under its licence (BSD 3-Clause, read from the installed package).

## 2026-11-26 - The three renamed modules leave `src/` ([#323](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/323))

One release cycle after their successors' first release (the release of 2026-11-26), `adiro_common_symbols`, `adiro_domain_common` and `adiro_facade_domain` leave `src/` with their display configs, and their entries leave `config/module_imports.json` and `src/catalog-v001.xml`. Their releases, tags, snapshots, changelogs and images stay; the PR's version-impact comment reads each as `MODULE_RETIRED`.
- **A gap found by regenerating:** `module_renames.retired` counted an old module as retired only while its immediate successor was in `src/`. With a chain of two renames, removing the middle module made `aec_common_symbols`, `aec_domain_common` and `aec_facade_domain` stop being retired: the generator stopped building their pages from their final releases, and they dropped out of the other pages' dependency diagrams. It now follows the chain to a later name in `src/`. `tests/test_module_chain_renames.py`: a new test, and one assertion of the old behaviour (`retired(["adiro_z"]) == {"adiro_a"}`) changed to include `aec_a`. The same function feeds the changelog check and the guidance bot, which now also leave the `aec_*` modules of the chain alone.
- Verified: the tests; `validate_ontology.py`; `generate_docs.py` regenerates every page as before (only the three pyLODE pages that change on every run differ, and are left out).

## 2026-11-26 - The Important checks read in the suite's order, whole, with the checks that are not modules apart ([#300](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/300))

Three changes to the Important checks section of the QC comment, all in `scripts/validate_ontology.py` (not `qc_comment.py`, which the issue named: the section is built by the validator). (1) The definition warnings name every term; the first eight and "... and N more" sat inside a collapsed block anyway. (2) The modules come in the order of the suite, read from `generate_docs.sort_by_dependency` so there is one list (the navigation's), with deprecated modules last (`suite_order`; alphabetical if the docs dependencies are missing). (3) The checks that are not modules (public-repo names, the example image budget, the changelog check when it cannot diff) are lines under the table; against the base ([#311](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/311)) they show only when they changed or have an error.
- Verified: `tests/test_validate_markdown.py` (4 new tests) and the related QC tests; the section rendered on `main`'s tree.
- Not run: the workflow (it runs on a pull request touching `src/` or the script; this one touches the script).

## 2026-11-26 - Documentation sweep: references, tracker keys, stale statements, "drawing", the modularization page and the guide to adding a module ([#304](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/304), [#305](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/305), [#306](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/306))

One pull request for the three issues, as the user asked, opened after [#303](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/303) merged (#306 item 4 edits the note #303 changed). Decisions taken with the user:
- **Tracker keys** in the published pages (about 25 bare and 13 YouTrack links, more than #306 listed): each is its public counterpart where one exists (RES-A-9 → [Discussion #61](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/61), RES-A-12 → [#74](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/74), the IRI move → [#53](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/53), the version check → [#6](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/6), the review's branch → [PR #66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66)), otherwise plain words. None is left in `docs/specification/` or `docs/contribute/`.
- **The dated UC-01 notes** (vocabulary review, field survey): links and keys only; their content stays a dated record.
- **"Drawing", not "sheet"**, in the prose of UC-01, UC-03 and the semantic references note, and UC-03 renamed "Reference Symbol Cross-Drawing Linking" with its file; every link in the repository follows. The page's old address on the site has no redirect (the site has no redirects plugin).
- **The NEW/REUSE column** stays (the LOT step), explained under each of the eight tables.
- **The modularization page** is hand-written, with `tests/test_modularization_page.py` (every live module, its namespace, its imports equal to the pin, the diagram's edges).
- **The guide to adding a module** is the full list of steps, `AGENTS.md` points to it, and `tests/test_adding_a_module_guide.py` checks that it names every step; every design-decisions index entry is free of status.

Also: 26 references linked; UC-01 v0.24 and UC-03 v0.13 (MINOR) with the corrections a whole re-read found (an agent compared both pages with `src/`): `Civil`, the `hasDiscipline` domain and G5, `Person` in `adiro_provenance`, the "NEW" module labels, `appearsOnLayout`, `ReferenceSymbol` REUSE/NEW, the "Design Debate" note; the semantic references note (#306 item 4): the `admeta:`/`adsym:` prefixes in its example, "drawing", present-tense wording and an Amended marker that says what `appearsOnLayout` was; the versioning page's IRI and "Current versions" statements; `release-process.md` calls definitions term definitions ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273)).
- Verified: the dry run of #304, a throwaway module added in a worktree by following only the guide: the tests and `mkdocs build --strict` pass. It found one gap (an import reason must be five words or more), now in the guide. On this branch: the full tests and `mkdocs build --strict`.
- Not checked: the Mermaid diagram of the modularization page rendered in a browser.

## 2026-11-26 - Three module introductions corrected ([#324](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/324))

Found while drafting the BE-OLS submissions of [#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275), which quote each module's introduction (the `rdfs:comment` of its `owl:Ontology`). `adiro_discipline_core` said it "sits between the drawing symbology and the discipline-specific modules", and `adiro_facade_discipline` that it builds on the symbology module; neither imports `adiro_drawing_symbology` (`config/module_imports.json`). `adiro_drawing_metadata` said "a drawing sheet". All three now say what is true; the changelogs record it (PATCH each, by `compat_diff.py`: `ONTOLOGY_HEADER_CHANGED`). The docs are regenerated; only the three modules' pages and the two index pages are committed (the pages that change on every run are left out).
- Verified: `validate_ontology.py` on the three modules; the tests. Not run: the reasoner (no axiom changes).
- Next: file the six BE-OLS submissions (drafts approved by the user) once this merges.

## 2026-11-23 - Split `adiro_drawing_symbology` and cite the standards of the reference terms ([#272](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/272), [#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273))

Branched from `docs/269-reference-model-diagrams` (PR [#303](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/303)), which edits the same Turtle and changelog. #272 was written before the renames of [#271](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/271)/[#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277)/[#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281): every term it names now lives in `adiro_drawing_symbology` (the `InlineLayoutSheetReference`/`StandaloneSheetReference` rows are `InlineLayoutDrawingReference`/`StandaloneDrawingReference`), and the deprecated stubs in `adiro_drawing_metadata` and `adiro_common_symbols` are left alone. Since the terms were being edited anyway, the module is split here as #273 plans (one module per PR): the ten terms that still defined themselves in `rdfs:comment` have a `skos:definition` (`@en`), the rest stays as commentary, and the citations of #272 are appended to the commentary. The maintainer then checked the clauses the issue left open, and the citations follow that check: ISO 128-3:2022 §6.2.4 (location information after the designation, Table 2) extends `ReferenceSymbol` to §6.2.1 to §6.2.4; ISO 128-3:2022 Annex F, F.4 keeps the slash form (designation, slash, drawing number), so `InlineLayoutDrawingReference` cites it instead of the withdrawn ISO 128-33:2018 §5 / ISO 8048:1984 cl. 4 (chain 128-33:2018 -> 128-3:2020 -> 128-3:2022); ISO 7519:2024 is superseded by ISO 7519:2025 (same clause numbers), so §4.3.1 is cited in the 2025 edition; ISO 7519 §6.7 is read only in part (a public DIN excerpt), so it is still not cited; the UK sentence of `DrawingIdentifierMention` is narrowed to what NA.2.2 and Figure NA.1 of the 2021 National Annex say (the composition of the file information container ID: Project, Originator, Functional Breakdown, Spatial Breakdown, Form, Discipline, Number), under the condition that a project uses that ID as its drawing number. `StandaloneDrawingReference` also cites ISO 7519:2025 §4.3.1 and says that a standalone identifier being a complete reference is ADIRO's rule, not ISO's. The US entries are not cited, as #272 says. The drawing-index sentence of #303 moved into `StandaloneDrawingReference`'s definition. No IRI, axiom or label changes.
- Verified: `validate_ontology.py` (no unsplit term left in `adiro_drawing_symbology`; the remaining warning for it is the five archived `_01` images of #303), the diff touches only `skos:definition`/`rdfs:comment` lines, docs regenerated.
- Expected failure until Release PR [#292](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/292) merges: `test_the_new_module_is_the_old_final_release_under_the_new_names[...adiro_drawing_symbology]`, as on #303. Merge order: #292, #303, then this.
- Not covered (no Turtle change; see #272 "Gaps" and [Discussion #270](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/270)): zone and sheet-grid references, a bare same-drawing layout reference, ISO 128-33's identical-details rule, ISO 7519 §4.1.5, the US back-reference. `Dimension` has no standard mapping (ISO 129-1) in any sub-issue of [#262](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/262).
- 2026-11-26, review [6077669547](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/309#pullrequestreview-6077669547) (minor): the end of `Grid`'s comment, "Grid is the building's grid of lines", read as settling what one `Grid` is, which [Discussion #270](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/270) leaves open. It now keeps to the contrast with the ISO 5457 sheet grid: "Grid is about the building's grid, not the sheet's."

## 2026-11-23 - Reference expressions: diagrams of the model and an example image for each variety ([#269](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/269))

Rebased the 2026-11-16 draft onto `main` after the renames of [#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281)/[#271](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/271)/[#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277) and redrew the four Mermaid diagrams of `uc03-semantic-references.md` with the new names (`adsym:`; every reference class is in `adiro_drawing_symbology`, `DrawingElement` in `adiro_drawing_metadata`). Choice for the images: **A, synthetic only** (decided by the maintainer). The candidate crops from public drawings collected on 2026-11-16 (UC-03 outputs, `adiro-example-image-candidates-2026-11-16`, every source `licence: none_stated`) were used only as visual references for the shapes; nothing was traced, every number and word is fictional, and none of them is committed. `scripts/synthetic_example_images.py` draws 14 new images in `adiro_drawing_symbology`: `ReferenceSymbol_03`-`_07` (section marker on its cutting line, elevation, interior elevation, detail with leader, same-drawing marker with no drawing number), `StandaloneDrawingReference_03`-`_08` (match line, legend, general notes, schedule, drawing index, "for continuation"), `InlineLayoutDrawingReference_03` (single pair), `DrawingIdentifierMention_03` and `LayoutIdentifierMention_03` (inside a marker). The part each new image is about is boxed in red (`HIGHLIGHT`), at the maintainer's request. The `_01` images are byte-identical (the generator was rerun and git shows no change). On review, the maintainer found the arrows of `ReferenceSymbol_01` unclear and the elevation arrow pointing the wrong way (back at the bubble): `ReferenceSymbol_02` redraws the same three markers with the section arrow as a wedge on its bubble, perpendicular to the cutting line, and the elevation arrow pointing away from the bubble, and the term links `_02` instead of `_01`. For the same reason the four other terms with a released `_01` (`InlineLayoutDrawingReference`, `StandaloneDrawingReference`, `DrawingIdentifierMention`, `LayoutIdentifierMention`) link a red-boxed redrawing of it as `_02`, so the latest page shows no black box. No `_01` can be redrawn in place, because `adiro_common_symbols` 5.0.x names it and `adiro_drawing_symbology` 6.0.0 (Release PR [#292](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/292), merged before this) will; they stay drawn under `ARCHIVED`, as `Layout_01.png` is ([#177](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/177)). `StandaloneDrawingReference`'s `rdfs:comment` now says that a drawing-index entry is one; changelog under `[Unreleased]`. Verified: `validate_ontology.py` (all OK), `mkdocs build --strict`, the built note viewed in a browser (four diagrams render), `pytest` 685 passed, 2 failed. One failure is pre-existing on `main` (`test_an_image_no_term_links_any_more_is_still_drawn_committed_and_unchanged`: `adiro_common_symbols` still links `Dimension_01.png` while `ARCHIVED` lists it). The other is caused by this change and is expected to clear by itself: `test_the_new_module_is_the_old_final_release_under_the_new_names[adiro_common_symbols-adiro_drawing_symbology]` compares `src/` with the old final release until `adiro_drawing_symbology` has its first release, so the new `ReferenceSymbol` images fail it; once Release PR [#292](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/292) publishes 6.0.0 it compares that snapshot. So this PR merges after [#292](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/292). pyLODE reordered three unrelated HTML pages on regeneration; those were reverted. Next: merge after [#292](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/292), then record choice A on #269.
- 2026-11-26, review [6077560178](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/303#pullrequestreview-6077560178) (minor): the changelog entry and the description said every new image has its subject boxed in red, but the `ReferenceSymbol` images have no box (the marker is the whole picture). Both now say the reference text is boxed in red in the standalone, inline and mention images, and that a marker image shows the marker itself. No image changes.

## 2026-11-25 - The QC comment shows only the findings a pull request changed ([#311](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/311))

Decided in [Discussion #301](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/301) (closed as resolved, linking #311): option 3's layout with "changed" decided against the base, as Tianyang proposed (a changed-file test fails on the Release PR, which edits every released module, and on a renamed module). `validate_ontology.py` gains `--json` (the findings per module) and `--base-findings`; `write_markdown` with base findings lists a module only when its findings differ from the base or it has an error, marks new findings, lists resolved ones, and puts the unchanged warnings in a collapsed "Backlog, unchanged by this pull request" block. A renamed module is compared with its predecessor (`config/module_renames.json`, names rewritten). `ontology-reasoning.yml` runs the base's own script in a worktree of the base first (`continue-on-error`); without its findings the table is as before and says the comparison did not run, which is what happens on this pull request itself (`main`'s script has no `--json` yet).
- Verified: `tests/test_validate_markdown.py` (9 new tests); a local run of the Release PR [#292](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/292) against `main` shows no row and the 9 standing warnings in the backlog block. Not run: the workflow itself.
- Known limit: a definition warning is one message per module with a count ("58 term(s) … and 50 more"), so adding one definition shows as one new and one resolved finding; the counts in the text say what moved.
- Next: [#300](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/300) after [#308](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/308) merges ([#307](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/307) and #308 also edit the QC scripts).
- 2026-11-26, review [6060803951](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/312#pullrequestreview-6060803951) (two minors): a base module the pull request removes (and that no renamed module replaces) gets a row with its findings marked gone, instead of the backlog shrinking without a word (a removal alone read as "no change"); the base-findings step of `ontology-reasoning.yml` moved above the comment that describes the markdown step. Two tests. `main` merged in by hand: besides the worklog, `tests/test_validate_markdown.py` conflicted (#298's tests and these, both appended), which the bot correctly left to the author with its comment naming both files.

## 2026-11-26 - The rename test holds after the renamed module's first release ([#321](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/321))

The release cut of [#292](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/292) published `adiro_drawing_symbology` 6.0.0, and the next docs deploy failed in `test-docs`: `tests/test_rename_to_adiro.py` compares a renamed module's first release with its predecessor's final release, and applies the reference terms #277 moved into `adiro_drawing_symbology` only "while the module is not released yet" (it compared `src/` then). Once `versions/adiro_drawing_symbology/6.0.0/` existed it compared that release without the moves, so `ReferenceSymbol rdfs:subClassOf ReferenceExpression` differed by the moved namespace. The moves now apply to the module that received moved terms, before and after its release. Verified: the test passes on `main` (31) and on the tree just before the snapshot.
- Why no pull request caught it: the snapshot reaches `main` from `backup-version.yml` (`[skip actions]`) after the Release PR merges, so the first run of the tests with the new `versions/` is the deploy. Not changed here.

## 2026-11-26 - The Pages deploy no longer races its own artifact ([#319](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/319))

Three of the five docs deploys of `main` on 2026-11-26 failed in `deploy-pages` with "No artifacts named github-pages were found" (alert issues [#317](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/317), closed by the next passing deploy, and #319). The artifact existed: the `deploy` job uploaded it with `upload-pages-artifact` about a second before `deploy-pages` asked for it, and GitHub's list of the run's artifacts did not show it yet ("Found 1 artifact(s)", the other one, `docs`). GitHub's status was operational. Now `generate-docs` uploads the Pages artifact after the `docs` one, a job earlier, and `deploy` only configures Pages and deploys, with a second try after 30 s if the first fails (the second failure fails the job, so the alert still opens). `tests/test_pages_deploy.py`.
- Not run: the workflow (it runs on a push to `main`). The PR says `Related #319`; the next passing deploy closes it.

## 2026-11-26 - The tests run in their own check; the ontology checks only when a PR changes what they read ([#316](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/316))

On [#315](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/315) (a badge in the README) a real test failure showed as a failing "Validate Ontology" check, because the tests were a step of that workflow. New `tests.yml` ("Tests") runs `tests/` on every pull request with the same command (and full history: a test compares a released changelog section with its tag). `validate-ontology.yml` keeps the validator and the compatibility diff, with a `paths` filter: `src/`, `versions/`, `assets/`, `changelogs/`, `config/`, the scripts they run and import, `pyproject.toml`, `uv.lock`, the workflow. The validator's internal-names check reads other files, but `tests/test_internal_names.py` already scans the real repository, so it still runs on every pull request. No ruleset requires a named check (checked), so the rename breaks no merge rule. The worklog bot's test-command check reads `tests.yml`. `tests/test_ci_split.py`: every local script the two entry points import (transitively) is in the filter; the tests run unfiltered and only in `tests.yml`.
- Verified: the new tests; both workflow files parse. Not run: the workflows themselves (this pull request changes `validate-ontology.yml`, so both run on it).
- Same PR, asked by the user: a merge commit the worklog bot pushes started Tests, Validate Ontology and PR guidance again (about 85 s of runner time per push, actor `adiro-bot[bot]`), although the bot runs the validator and the tests on that exact tree before pushing and pushes only if they pass. Those three jobs now skip when `github.actor` is the bot, except on `release/next` (the Release PR is also pushed by the bot). The bot's verification sets `ENFORCE_ARCHIVED_IMAGES=1` as `validate-ontology.yml` does, so the skip covers the same check; a test keeps the flags in step. Reasoning still runs: it is a gate the bot does not run.

## 2026-11-26 - The DOI badge uses Zenodo's DOI badge ([#314](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/314))

The post-deploy link check failed on one link: `https://zenodo.org/badge/1165500639.svg` (the badge by GitHub repository id) now redirects to `/badge/github/1165500639.svg`, which returns 500, checked several times on 2026-11-26, after the GitHub incident of 2026-11-25 had ended. The badge by DOI (`https://zenodo.org/badge/DOI/10.5281/zenodo.24319134.svg`) returns the image, so `README.md`, `scripts/generate_docs.py` and the line it writes in `docs/index.md` use it. The link target (`doi.org/10.5281/zenodo.24319134`, the concept DOI) is unchanged. The PR says `Related #314`: the next passing post-deploy run closes the alert issue.
- `tests/test_suite_release.py` required the badge by repository ID; it now requires the badge by DOI, showing the DOI it links to, and no badge by repository ID. It failed on the first push of this PR (the search for references matched the URL, not the test's regex).
- Not run: the link check itself (it runs after the deploy of `main`).

## 2026-11-23 - The definition checks skip deprecated terms and deprecated modules ([#298](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/298))

`validate_ontology.py` gains `is_deprecated` and `in_deprecated_module` (a term whose namespace is an `owl:Ontology` with `owl:deprecated true`). `find_unsplit_terms` skips a deprecated term and every term of a deprecated module; `find_undescribed_terms` and `pr_guidance.undescribed` skip the terms of a deprecated module. Decision on an ambiguity in the issue: its recommended solution skips deprecated terms in all three checks, while its "Not in this issue" keeps a stub with no text at all as a finding; the more specific statement wins, so a deprecated stub of a live module is still reported when it has no description (a stub should say what replaces it), and the two tests say so. Effect on `src/` today: undescribed 140 -> 70 (the 70 of `adiro_facade_domain` repeated `adiro_facade_discipline`'s), unsplit 256 -> 162 (`adiro_domain_common` 58, `adiro_facade_domain` 26, `adiro_common_symbols` 5 and the 5 deprecated stubs of `adiro_drawing_metadata`). Searched first: no other issue, PR or Discussion; Discussion [#301](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/301) (whether the QC comment shows the standing backlog at all) is left to that thread. Docs: `AGENTS.md` ("Every ADIRO term needs an `rdfs:comment`") and `usage-of-annotation-properties.md`. Verified: new tests in `test_validate_markdown.py` (3) and `test_pr_guidance.py` (2) failed before the change and pass after; `pytest` 677 passed, 1 failed, the failure pre-existing on `main` (`test_an_image_no_term_links_any_more_is_still_drawn_committed_and_unchanged`); `validate_ontology.py` all OK; `mkdocs build --strict` passes. Next: [#299](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/299).

## 2026-11-25 - The bot resolves changelog conflicts; a long comment is cut ([#296](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/296))

The rest of #296, as decided with the user: (1) `scripts/worklog_conflicts.py` resolves a conflict in a module changelog (`changelogs/*.md`, not the root `CHANGELOG.md`) like the worklog's, when both sides only add lines, without a blank line between two bullets added at one point. It refuses (status `worklog-edited`, now with the files, and a comment naming them) when either side adds a version heading (`## [1.1.0]`: a release cut can be a pure addition, and keeping both would put the pull request's entry in the released section; found by a test) or both add the same heading. (2) Generated pages stay committed in pull requests; the comment's hint (take `main`'s copy, regenerate) is the resolution. (3) `.github/actions/sticky-comment` cuts a report over 60,000 characters at a line, closes the `<details>` it left open, notes the cut without a run link (the text must not change between runs, or the comment is reposted) and writes the full report to the run summary.
- 2026-11-26: a daily `schedule` trigger for `worklog-conflicts.yml`. The push of [#308](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/308) to `main` started no workflow during a GitHub incident, so [#307](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/307) kept its worklog conflict (resolved by hand). A schedule runs `main`'s copy of the file, unlike a `workflow_dispatch`. Review [6076344313](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/313#pullrequestreview-6076344313): a `schedule` event has no `repository`, so `github.event.repository.default_branch` was empty there (`find` would list pull requests into every branch, `merge`/`push` would get `origin/`); every use now falls back to `github.ref_name`, with a test.
- Verified: `tests/test_worklog_conflicts.py` (4 new tests), `tests/test_sticky_comment.py` (runs the guard in Node; skipped without it).
- Known limit, not the bot's: when a release cut and a pull request touch lines far enough apart, git merges the changelog cleanly by itself and the pull request's entry can end up under the released heading; no conflict means the bot never sees it. `tests/test_module_imports.py::test_a_released_changelog_section_is_what_it_was_at_its_tag` then fails on the pull request, so it is caught there.

## 2026-11-23 - The QC comment no longer reports the deprecation cycle as problems ([#299](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/299))

The 36 ROBOT findings on the Release PR [#292](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/292) all came from the 7 deprecated stubs of `adiro_drawing_metadata` (the three superseded modules are already left out of the report by `run_reasoning.sh`). Step 1 of the issue, verified: ROBOT's `deprecated_class_reference.rq` (read from `.tools/robot.jar`) has five branches, and branch 1 (a deprecated class's own `subClassOf`) and branch 3 (another class that is a subclass of the deprecated one) produce the same row, deprecated class as subject; a run of ROBOT v1.9.10 (Temurin 17, installed for this) on a small test ontology confirmed it (`Old subClassOf LiveUser` for `LiveUser subClassOf Old`) and showed `equivalent_pair` reported from the replacement's side. So `scripts/qc_comment.py` (`leave_out_deprecation_cycle`) reads `src/` (`load_suite`, `--src`) and decides by the asserted triple: a row is left out when it is a deprecated term's own axiom, or another deprecated term's reference to it, or the equivalence or shared label of a term and its replacement (`owl:deprecated` + `dcterms:isReplacedBy`, as `pr_guidance.replaced_by`); a live class or a restriction (`blank node`) that refers to a deprecated class stays. The count left out goes in "About these checks" and beside "No findings", with a line that ROBOT's ERROR level is advisory. `missing_obsolete_label` is removed from `config/robot_report_profile.txt`, with the reason in `AGENTS.md` beside `missing_superclass`. Without the ontology (it cannot be read) nothing is left out. Verified: 9 new tests in `tests/test_qc_comment.py`; the test ontology through ROBOT and the filter (kept: the live subclass and the restriction; left out: 7); `bash scripts/run_reasoning.sh` locally (consistent, 29 findings, all left out: "No findings (29 ... left out)"); `pytest` with 1 failure, pre-existing on `main`. Next: none for this issue; the findings disappear anyway when the stubs leave `src/` ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281)), and the filter keeps working for the next deprecation.
- Review [6059936978](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/308#pullrequestreview-6059936978) (minor, reproduced with ROBOT v1.9.10): a stub's own restriction was still reported, as a `deprecated_class_reference` row whose value is a generated blank-node id and a `deprecated_property_reference` row. Both are left out now when the subject is deprecated and the value is not an IRI (`deprecated_property_reference` joins `CYCLE_RULES`). A row whose subject is `blank node`, or a property row with an IRI value, stays: either could be a live term's. Test added.

## 2026-11-20 - The bot's conflicts, and a collapsed list of changes ([#296](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/296), [#297](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/297))

[#296](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/296) found that the worklog bot works but refuses once a second file conflicts, and that `docs/specification/.pages` (which named the versioned ORSD file) was one such file on every ORSD bump. Done here: `.pages` takes the ORSD by `- ... | ORSD_*.md` (`mkdocs build --strict` passes and the ORSD stays first in the navigation); `scripts/worklog_conflicts.py` reads the conflicting files NUL-separated (a name with spaces was split into pieces in the status) and, for a pull request it leaves alone, posts a sticky comment naming each conflicting file with the rule for it (not on `release/next`); the status names the branch. [#297](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/297): `scripts/compat_diff.py` collapses a module's list of changes behind `<details>` when it has more than `COLLAPSE_OVER` (5, the guidance comment's number, checked by a test), keeping the module's line visible.
- Left open on #296 (decisions): `[Unreleased]` changelog additions as a "keep both" rule for the bot, and committing generated pages in a pull request. The 65,536-character limit of a comment is not guarded.
- Review [r4689041626](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/302#discussion_r4689041626): the comment was never removed, because `find` does not list a resolved pull request again and `push` (which removes it) never runs for it. A `clear` job in `worklog-conflicts.yml` removes it on a pull request's push when `find` returns `[]` and GitHub says the pull request is `MERGEABLE` (not `UNKNOWN`). Not covered: a conflict that ends because `main` changed, with no push to the branch. The same review: the comment's text no longer links the run (the sticky comment's footer does; a link that changes on every run reposted the comment on every push to `main`), so `comment()` and the `comment` command lose `run_url`; the changelog hint says to keep `main`'s released sections and put only the new entries under `[Unreleased]` (right after a release cut "keep both" was wrong); `docs/index.md` and `docs/*.display.json` count as generated pages.
- Verified: the new and changed tests pass; `mkdocs build --strict` passes with the new `.pages`. Not run: the workflow itself (it runs from `main` after the merge), the reasoner.
- Raised from the review of the Release PR: [#298](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/298), [#299](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/299), [#300](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/300) and [Discussion #301](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/301).

## 2026-11-20 - Review of the provenance split: the `mapsToFieldProperty` definition and the pyLODE page ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273), [#291](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/291))

Merged `main` (#294) into the branch: the conflicts were `docs/specification/.pages` (kept `ORSD_v1.6.md`) and the worklog (both entries kept). The new `tests/test_docs_navigation.py` from #294 passes on this branch, which checks the ORSD rename. The `mapsToFieldProperty` definition is now only its first sentence (a colon became a comma); the graph pattern that ended it starts the `rdfs:comment` as an example, as the review suggested. `docs/adiro_provenance.html` is regenerated and committed (the page the split changes most, which had no *Definition* row). The pages that change on every run (`docs/adiro_drawing_metadata.html`, `docs/aec_drawing_metadata.html`) are not.
- Verified: `validate_ontology.py` no errors, `tests/` 550 passed and 5 skipped. Not run: the reasoner.

## 2026-11-19 - Merge `main` into the provenance split and the prefix alignment ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273), [#289](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/289), [#291](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/291))

#287, #288 and #290 had merged. For the files both sides changed (`src/adiro_geometry.ttl`, `src/adiro_drawing_metadata.ttl`, the UC-03 shapes, `tests/test_data_validation.py`, the UC-01 and UC-03 pages, the visualisation files) I took `main`'s version and relabelled it again (`aprov:`, `geom:`, `metadata:` to `adprov:`, `adgeom:`, `admeta:`), so the geometry definitions as adjusted in #288 and everything #290 added are kept. The changelogs and the worklog keep both sides. `main` had already taken ORSD v1.5, UC-01 v0.22 and UC-03 v0.11 for the rename, so this PR's MINOR bumps became ORSD v1.6 (file renamed, references updated), UC-01 v0.23 and UC-03 v0.12 (and the README rows). The docs are regenerated; the pages that change on every run (`docs/adiro_provenance.html`, `docs/aec_drawing_metadata.html`) are not committed.
- Verified: a search finds no `aprov:`, `geom:` or `metadata:` left outside the deprecated modules, archives and released history; `validate_ontology.py` no errors, and `adiro_provenance` and `adiro_geometry` have no unsplit term; `tests/` 559 passed, 5 skipped. Not run: the reasoner.
- Next: [#250](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/250) edits `src/adiro_provenance.ttl` and will conflict; the `adiro_drawing_metadata` split and the three renamed modules follow.

## 2026-11-19 - Split `adiro_provenance` and align the prefixes ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273), [#289](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/289))

`adiro_provenance`: the 69 terms that had an `rdfs:comment` have its defining part (one to three sentences, a verbatim prefix of the comment ending at a full stop) as `skos:definition` and the rest as `rdfs:comment`, with `scripts/split_definitions.py` and a hand-made mapping (the end of each definition chosen term by term). The script's check compared triples as sets, so a blank node (the datatype restriction on `hasConfidence`) looked like a change; it now compares up to blank-node labels (test added). The ISO 21597-1 stubs are unchanged.

Prefixes: `aprov:`, `geom:` and `metadata:` became `adprov:`, `adgeom:` and `admeta:` in `adiro_provenance`, `adiro_geometry`, `adiro_drawing_metadata`, the SHACL files (including their `sh:prefix` declarations), the tests, the hand-written specification (ORSD v1.5, UC-01 v0.22, UC-03 v0.9) and `AGENTS.md`, which now states the convention. IRIs are unchanged. The three deprecated modules (`adiro_common_symbols`, `adiro_domain_common`, `adiro_facade_domain`) keep `metadata:`: they have had their final release, and the successors take `adsym:`, `adcore:` and `adfacade:` for their own names and `admeta:` when they copy them ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281)). Archived releases, released changelog sections and older worklog entries are not rewritten.
- Verified: `validate_ontology.py` (no prefix finding; the module no longer appears in the "still carry their definition" warning), `tests/` 487 passed and 5 skipped, docs regenerated.
- Open pull requests that touch the same files will conflict: [#250](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/250) (`src/adiro_provenance.ttl`) and [#280](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/280) (`src/adiro_drawing_metadata.ttl`, UC-03). Both are mechanical to rebase: run the split and the relabelling again.
- Next: `adiro_drawing_metadata` split after [#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277)/[#280](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/280); the three renamed modules after [#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281).

## 2026-11-19 - The navigation names the current ORSD, and tests for it ([#293](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/293), [#295](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/295))

The docs deploy failed on `main` after [#290](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/290) renamed the ORSD to `ORSD_v1.5.md`: `docs/specification/.pages` still listed `ORSD_v1.4.md`, and the awesome-pages plugin stops the build on a missing entry (`NavEntryNotFound`). The entry now names `ORSD_v1.5.md`, and `AGENTS.md` lists `.pages` among the references to fix when the ORSD is renamed.
- Tests that would have caught it ([#295](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/295)): `tests/test_docs_navigation.py` checks that every `.pages` entry exists, that the ORSD states one version in its file name, heading, version line and history, that every reference to the ORSD file is current, that each use case states one version in its header, history and README row, and that relative links in the hand-written pages reach a file inside `docs/` (a link that leaves it passes on disk and stops the build). A use case with no history section or no README row fails the test, except those listed in `NO_HISTORY_YET` (UC-06). It runs on the pull request, where the site build does not. A pull-request job running `mkdocs build --strict` was left out (minutes per pull request).
- Verified: the new tests pass (46), and two of them fail with the stale `.pages` entry restored. `generate_docs.py` and `mkdocs build` pass locally. The alert issue closes itself when the next deploy passes.

## 2026-11-19 - Another module's declaration is not a term to define ([#290](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/290))

A review of the PR found that `adiro_drawing_metadata` declares `adsym:denotesDrawingSheet` and `adsym:inlineReferencesLayout` bare, so a reader without `adiro_drawing_symbology` can read the `owl:equivalentProperty`, and that the validator and the guidance bot counted them as undefined terms of the module. `scripts/validate_ontology.py` (`is_own_term`, used by the undescribed and not-yet-split checks) and `scripts/pr_guidance.py` now skip a subject outside the module's own namespace; a graph with no `owl:Ontology` keeps every term. A test for each. The definitions added in the previous commit stay (the deprecated stubs and the live properties in `adiro_drawing_symbology`).
- Verified: `tests/` pass, `validate_ontology.py` no errors. Not run: the reasoner.

## 2026-11-19 - Definitions for `denotesDrawingSheet` and `inlineReferencesLayout` ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281), [#290](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/290))

The guidance bot asked for a `skos:definition` on the two deprecated stubs in `adiro_drawing_metadata`; they have one now, and so do the live properties in `adiro_drawing_symbology` (the first sentence of the old comment, rewritten as a definition, with the rest left as the comment; the module gains the `skos:` prefix). No IRI, axiom or label changes.
- Verified: `validate_ontology.py` no errors, `tests/` pass. Not run: the reasoner.

## 2026-11-19 - Prefixes `adsym:` and `adcore:`, and no label clash for a deprecated term ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281), [#290](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/290))

Merged `main` into the branch (conflicts only in the worklog and `tests/test_definition_links.py`, both sides kept). `dsym:` and `dcore:` became `adsym:` and `adcore:` (the agreed "ad" convention) in the new modules, `adiro_drawing_metadata`'s deprecated stubs, the SHACL file, the tests, the hand-written specification and `AGENTS.md`; the new modules also use `adprov:`, `adgeom:` and `admeta:` for the older prefixes. `adiro_drawing_metadata`'s own other prefixes are relabelled in [#291](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/291), after this PR.
- `scripts/pr_guidance.py`: `label_clashes` no longer reports a deprecated term that says `dcterms:isReplacedBy` the term it shares its label with (the 12 terms the bot listed here: seven stubs and their replacements); a clash with an unrelated term is still reported. Test added; `AGENTS.md` says so. The stubs keep their released labels (the question asked on this PR).
- Verified: `tests/` pass, `validate_ontology.py` no errors, docs regenerated. Not run: the reasoner.

## 2026-11-19 - Rename `adiro_common_symbols`, `adiro_domain_common` and `adiro_facade_domain`, with the reference terms defined in the new module ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281), step 2; [#271](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/271), [#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277))

Step 2 of [#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281), after the deprecated final releases (5.0.1, 4.0.1, 4.0.1) were published. `adiro_drawing_symbology`, `adiro_discipline_core` and `adiro_facade_discipline` enter `src/` as copies of those releases under the new names (ontology, version and prior-version lines, titles, prefixes `adsym:` and `adcore:`, display configs, example-image folders, catalog, import pins, `config/module_renames.json` as a chain). The old files stay in `src/` unchanged for one cycle.

The two issues that waited for the rename are in the same pull request, as agreed on [#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281): the seven UC-03 reference terms are defined directly in `adiro_drawing_symbology` (`ReferenceSymbol` specialises its `ReferenceExpression`), the two sheet classes are `InlineLayoutDrawingReference` and `StandaloneDrawingReference` ([#271](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/271), [#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277)), and the released IRIs in `adiro_drawing_metadata` are deprecated stubs pointing at `adiro_drawing_symbology#…`. The commits of the earlier draft pull request that carried them under `adiro_common_symbols` were cherry-picked and then retargeted: the old module is not changed, and `config/term_renames.json`, the SHACL shapes, the tests, the specification and the migration mapping name the new module.

- Tooling: `scripts/generate_docs.py` and `scripts/prepare_release.py` list the new names; `scripts/synthetic_example_images.py` draws the new folders and keeps the old ones (the released versions name them). `tests/test_rename_to_adiro.py` checks each module at its last rename, follows the chain in the mapping test, and compares an unreleased module with the terms moved to it.
- Documentation: the generated pages are regenerated; `AGENTS.md`, the migration page, the specification (ORSD v1.5, UC-01 v0.22, UC-03 v0.11, the design notes) and the README badges follow the new names; the changelogs of the new modules start with the rename entry, and the older changelogs are untouched.
- Verified: `tests/` pass, `scripts/validate_ontology.py` and `scripts/compat_diff.py` (each new module is `MODULE_RENAMED`, MAJOR).
- Prefixes: `adsym:` and `adcore:`, as agreed on [#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281) (a prefix is only a label). Next: the Release PR that cuts the new modules, then the Zenodo check in [#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275).
## 2026-11-19 - Split `adiro_geometry`: definitions in `skos:definition` ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273))

The first module split. The twelve ADIRO terms of `adiro_geometry` that had an `rdfs:comment` now have the first sentence (what the term is) as `skos:definition` and the rest as `rdfs:comment`; `profileRef`, whose comment is one sentence, has a `skos:definition` and no comment. The `geo:Geometry` stub is not ADIRO's term and is unchanged. The text is not rewritten: `scripts/split_definitions.py` (new, with `tests/test_split_definitions.py`) takes the definition as a JSON mapping from a term to the definition's text, requires it to be the start of the comment word for word, and refuses to write unless exactly the comment triples of the mapped terms changed and each definition plus its commentary gives back the original comment. The editorial part, where each comment divides, is in the mapping (the diff shows it); the next modules use the same script.
- Verified: `validate_ontology.py` (the module no longer appears in the "still carry their definition" warning), `compat_diff.py` (twelve ANNOTATION_CHANGED, PATCH, no bump pending beyond the changelog), the Markdown page regenerated (the definition, then a `Comment` row), `tests/` in full.
- The pyLODE page is regenerated by the deploy, not committed here: it shows the separate *Definition* and *Comment* rows only once [#287](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/287) is merged, so merge #287 first.
- Second review: three minor editorial points taken. The definitions of `CoordinateFrame` ("below" became the three property names), `BoundingBox` and `coversRegion` (their examples moved to the start of the comments) are adjusted, so the "no wording changes" claim of the first commit no longer holds for those three and the changelog says so; the `@en` on definitions only is intended (the comments of every module are untagged), now stated in the changelog.
- Review: a comment that began "In UC-01 this is …" lost its noun with the cut (as did `inCoordinateFrame`'s). Rewording is outside this PR's promise (no wording changes), so the changelog says a comment now continues its definition; the pyLODE page is committed again after [#287](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/287) merged, so it shows the two rows.
- Next: `adiro_provenance` (the same script), then `adiro_drawing_metadata` after the move of [#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277), and the three renamed modules after the rename.
## 2026-11-19 - pyLODE pages: a Definition row and a Comment row ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273))

Left alone, pyLODE shows `skos:definition` and `rdfs:comment` together in one list under a single *Description* label (sorted by text, so the commentary came first), which would have hidden the split on the pyLODE pages although the Markdown pages already separate them. The generated page now shows them apart: a labelled *Definition* row, then a labelled *Comment* row. `graph_for_pylode` marks each `skos:definition` with an invisible sequence before pyLODE runs (it survives pyLODE's Markdown rendering, so the text keeps pyLODE's own formatting) and `separate_definitions` (called by `maintain_page`) builds the two rows from the mark and removes it; a term with no `skos:definition` keeps its *Description* row, and running it again changes nothing. The links from the names in a definition (`link_html_definitions`) now reach every row, not only the first.
- No page of the site changes yet: no class or property of a real module has a `skos:definition` (the concepts of `adiro_drawing_metadata` have no entry on a pyLODE page). Checked by running the pipeline on `adiro_drawing_metadata` (mark removed, 72 *Description* rows unchanged) and by tests on a toy module with a definition and two comments, a definition alone, a comment alone and a marked page processed twice.
- The kept pages of earlier releases are untouched (their Turtle has no `skos:definition` on a term, and a page without the mark is never changed).
- Review: the *Comment* row also shows a `dc:description` or `sdo:description` on a term (pyLODE merges them into the same cell), under a label that links `rdfs:comment`. No term has one, so nothing is wrong today; the module docstring now says so, as a decision for whoever first gives a term another description property.
- Verified: `tests/` 480 passed, 5 skipped. Not run: `mkdocs build`, the reasoner.
- Next: split `adiro_provenance` and `adiro_geometry`, one pull request each.

## 2026-11-17 - Tests for a module renamed twice ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281))

[#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281) renames three modules a second time (`aec_*` to `adiro_*` in [#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171), now `adiro_*` to the new names), so one module's history runs through three names, while `tests/test_module_renames.py` covers one hop. `tests/test_module_chain_renames.py` is a toy suite midway through the second rename (`aec_a` 1.0.0 and 2.0.0, `adiro_a` 3.0.0 and its deprecated final 3.0.1, `adiro_z` entering at 3.0.1) and checks every tool that reads `config/module_renames.json`: the map (a chain is accepted; a cycle, a fork and two modules renamed to one are still refused), the compatibility baseline and the terms renamed twice, the release cut (4.0.0 from 3.0.1), the `owl:priorVersion` lines and their check (all four releases of both old names are required), the release notes and the tags they look for, the published check, the version dropdown and the generated page, the badges, and the migration of data and links. Result: no gap in the tooling; 20 tests pass, and cutting `lineage` to one hop makes 7 of them fail, so they do check the chain. Two things the tests record that were not obvious: the new module is a copy of the final release without its deprecation header, so the compatibility diff lists a non-breaking header change beside `MODULE_RENAMED`; and the release notes look for the previous release in the changelog as well as in the tags. No script changed. Not covered: a run on the real repository (the real rename is step 2 of #281), the Release PR workflow with real tags, and the reasoner (the toy modules have no logic worth reasoning over). Next: step 2, once [#285](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/285) and the Release PR [#260](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/260) are merged and the prefixes in #281 are settled.

## 2026-11-17 - Deprecate `adiro_common_symbols`, `adiro_domain_common` and `adiro_facade_domain` for their final release ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281), step 1)

Step 1 of the three module renames in [#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281), in the order the first rename followed ([#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171): deprecate, release, rename, retire). Each of the three says `owl:deprecated true` and `dcterms:isReplacedBy` its successor (`adiro_drawing_symbology`, `adiro_discipline_core`, `adiro_facade_discipline`) in its `owl:Ontology` header, with a `[Unreleased]` "Deprecated" entry, so the next Release PR publishes their final versions (the compatibility diff reads each as a PATCH). Nothing else in the three modules changes. Why first, from `main`: a renamed module's successor is a copy of the predecessor's final release, so the final release must hold nothing of [#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277), which [#280](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/280) puts in `adiro_common_symbols` and which the rename moves into the successor; #280 is therefore not merged before the rename. `AGENTS.md` names the plan in one paragraph and still lists the modules as they are. Generated pages: the three modules' own pages are regenerated (the warning on the Markdown page, the "Deprecated" row on the pyLODE page); the pages of a deprecated module link only within themselves, as the `aec_*` pages do. Review finding, fixed: `suite_terms` in `scripts/generate_docs.py` left every deprecated module out of the link targets, because its terms share their local names with its successor's, but here the successors are not in `src/` yet, so 19 links in pages of modules that are not deprecated (`Facade`, `Mechanical`, `ReferenceSymbol`, `hasReferenceSymbol`) and a set of in-page links in the archived `aec_*` pages would have changed on deploy, while this entry said only three pages lose links. A deprecated module is now left out only when its successor is among the modules (a test covers both cases); a full regeneration then changes only the two files that already drift on `main` (`adiro_drawing_metadata.html`, `aec_drawing_metadata.html`), which are not committed here. The ROBOT report carries one advisory `missing_obsolete_label` on the `adiro_common_symbols` header (ROBOT keeps the first input's header, so only one of the three shows); it is expected and goes away when the successors enter `src/`, and the versioning page now describes the state between the deprecation and the new module. Verified: `validate_ontology.py`, `compat_diff.py`, 630 tests. Not run: the HermiT/ROBOT gate (no Java on this machine); the change is header-only. Not done: the successors do not exist yet, so the `isReplacedBy` IRIs do not resolve until the rename is released; the Release PR [#260](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/260) should be merged only after this pull request, so one release carries the three final versions. Next: step 2, the rename pull request, after the prefixes in #281 are settled.

## 2026-11-17 - Review of the definition/commentary tooling PR ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273))

Review of PR #274 (two minor). The bot said "No `skos:definition`" but flagged only a term with no description at all, so a new term written the old way (an `rdfs:comment`, no `skos:definition`) added to the backlog of the split unnoticed: a finding for the terms a PR **adds** was written and then **dropped on the maintainer's decision**: it is a consequence of the move itself, and the new terms are handled in the sweep that splits each module (the validator's advisory "still carry their definition in `rdfs:comment`" line keeps the backlog visible). `AGENTS.md` says what the bot flags. The three descriptions of the old rule were corrected (the `pr_guidance.py` docstring, the header of `pr-guidance.yml`, `ttl2md/README.md`, which now says every term shows its definition first and its commentary as a `Comment` row).
- Verified: `tests/test_pr_guidance.py` and the full suite. Not run: `mkdocs build`, the reasoner.

## 2026-11-17 - Definition in `skos:definition`, commentary in `rdfs:comment`: tooling and conventions ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273))

[#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273) carries out option C of [Discussion #265](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/265): searched issues, PRs and Discussions for `skos:definition`, "definition commentary", "annotation properties" and found no earlier decision. This is the first of its pull requests: tooling and conventions, no Turtle change.
- `validate_ontology.py`: `skos:definition` is the definition; a term with only an `rdfs:comment` still counts as described while the modules are split, and a new advisory check lists those terms as "not yet split" (`ENFORCE_DEFINITIONS=1` blocks). Deliberate departure from the checklist in #273, which said the description check would require a `skos:definition`: that would have turned every current term into a finding before any module is split.
- `pr_guidance.py`: the finding says `skos:definition`. `compat_diff.py`: a term's definitions are compared for every kind of term and named in `ANNOTATION_CHANGED` (moving a text from comment to definition is one annotation change, PATCH; the language tag is compared). `ttl2md`: the definition first, the commentary as a `Comment` row, `rdfs:comment` shown as the definition when there is no `skos:definition`.
- pyLODE 3.2.3 shows both properties, but in one unlabelled *Description* list, the commentary before the definition: a rendering step in `generate_docs.py` that gives each its own row is the next change (the name links already reach both, since the linker works on the whole cell).
- Docs: `AGENTS.md` and `usage-of-annotation-properties.md` amended; the other pages that mention `rdfs:comment` (the import-axiom comments, DAnO's own use, the ontology header) stay true.
- Verified: `tests/` 450 passed, `ttl2md` 55 passed. Not run: `mkdocs build`, the docs regeneration (no ontology change), the reasoner.
- Next: the pyLODE rendering step; then `adiro_drawing_metadata` split, then the other modules; [#264](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/264) and [#268](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/268) append to `rdfs:comment` meanwhile.

## 2026-11-17 - The first suite release and the DOI badge ([#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275))

Published GitHub Release `suite-2026-11-17` (target `main`, real and sandbox Zenodo both on). Zenodo archived it: version DOI `10.5281/zenodo.24319135`, concept DOI `10.5281/zenodo.24319134` (the DOI of the repository, always the latest release), six creators, `gpl-3.0`, the reworded Notes. `backup-version.yml` was skipped by the new guard, so no alert issue. The record is *Software* (the integration's type, kept by decision).
- The DOI badge, `zenodo.org/badge/1165500639.svg` (keyed by the repository's ID, so it survives renames and releases) linking `doi.org/10.5281/zenodo.24319134`, is in the README (below the badge table) and the docs index (in `generate_docs.py`, mirrored in `docs/index.md` until the deploy regenerates it); `tests/test_suite_release.py` keeps the three in step.
- Not done: whether a release published by the ADIRO Bot is archived (the first module release after this shows it); the sandbox also holds a copy of this release, harmless; BE-OLS submissions wait for the module renames.

## 2026-11-17 - Zenodo sandbox test and the first suite release ([#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275))

Tested Zenodo's GitHub integration on the sandbox with the real Zenodo switched off (checked in the repository's webhooks first): a throwaway release `zenodo-test-1` was archived with the right creators, ORCID iDs, licence, description and keywords, as a *Software* record (the integration's type; Zenodo has no ontology type, so Software stays). GitHub sent three release events; Zenodo took the first and answered 409 to two. Release and tag deleted. `backup-version.yml` failed on the tag, as expected, and opened the alert issue [#279](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/279), closed by hand.
- This change: `CITATION.cff` message reworded (it shows as the record's Notes) and `type: software`; `backup-version.yml` skips a release tagged `suite-*` (a suite release archives the repository and snapshots no module), with `tests/test_suite_release.py`; `AGENTS.md` records the suite-release convention.
- Next: merge, publish the first suite release `suite-2026-11-17` (real Zenodo is on), confirm the DOI, then add the badge to the README and the documentation index. Whether a release published by the ADIRO Bot is archived is still untested.

## 2026-11-17 - `CITATION.cff` for the Zenodo DOI ([#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275))

Added `CITATION.cff` at the repository root, the metadata Zenodo's GitHub integration reads (no `.zenodo.json`, so it uses this file). One DOI for the repository, decided in [#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275).
- Creators: the six agreed on #275, with ORCID iDs and affiliations from the internal authors list (RES-A-60). Other contributors to the repository are not listed; the file says nothing about them and can be extended.
- Deliberately generic: no module names, no version and no release date, so the module renames and every release leave it correct (Zenodo takes the version and date from the GitHub Release). Licence `GPL-3.0-only`, from `LICENSE`.
- Verified: `cffconvert --validate` (schema 1.2.0) and its Zenodo conversion. Not done: enabling the integration (an organisation owner approves it; sandbox first), and confirming that a release published by the ADIRO Bot triggers Zenodo.
- Next: owner enables Zenodo; the first release after that, ideally the renaming release, is archived; then add the DOI to the README and docs and to the BE-OLS submissions.

## 2026-11-03 - Review of the field-kind PR: what a concept's consumers act on, grouping, wording ([#254](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/254), [#255](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/255))

Review of PR #258. Medium: every change to a concept besides its classes was ANNOTATION_CHANGED (PATCH), including taking it out of its scheme, changing `mapsToFieldProperty`/`expectedRange` and removing a name. Now `compat_diff` splits what is said of an individual: `skos:inScheme` (SCHEME_MEMBERSHIP_ADDED minor / _REMOVED major), names `skos:prefLabel`/`altLabel`/`hiddenLabel` with their language (NAME_ADDED minor / NAME_REMOVED potentially breaking), any other term-valued statement (LINK_ADDED minor / LINK_CHANGED potentially breaking), other literals ANNOTATION_CHANGED; literals compared by `n3()` (language and datatype; minor finding). Spec updated. Minor: `ttl2md` enters a concept in several schemes under the first and lists it under "Also includes" in the others; "Concepts in no scheme" is now "Other concepts" ("in no scheme of this ontology"). Minor: "the class the value belongs to" read as the range; now "the class of the subject (the value is about)" in `FieldKind`, `mapsToFieldProperty`, the scheme, both changelogs and UC-01. The compat diff of this PR is unchanged (only MEMBERSHIP_ADDED and annotation changes).

## 2026-11-03 - Field kinds: `aprov:FieldKind`, shorter scheme comments, concepts documented ([#257](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/257))

[#257](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/257) in one PR, closing [#254](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/254) and [#255](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/255); [#256](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/256) (which regions may assert a field kind) is left for when a consumer needs it, as the plan says, so [#257](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/257) stays open for it. Searched first: #75, #85, #166, #21, Discussion #72 and #252 (merged in #253) are the context the issues cite; nothing else.
- [#254](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/254): `aprov:FieldKind` (subclass of `skos:Concept`, which is declared as a typing stub so the subclass axiom names a declared class) in `adiro_provenance`; the 17 scheme members and `UnidentifiedField` typed with it, `skos:Concept` kept; `assertsFieldKind` range unchanged. Comments of the scheme (`rdfs:comment`, `skos:scopeNote`, `skos:note`), the sentinel's definition, `assertsFieldKind`, `expectedRange`, `mapsToFieldProperty` and the section headers rewritten shorter, saying how a kind relates to an assertion, the region it was read from and the mapped property's domain class. The scope note no longer names a consumer's configuration file or how a consumer joins to the scheme. (#255 says 18 field kinds; there are 17 plus the sentinel.)
- `compat_diff` did not see SKOS concepts at all (only OWL classes, properties and named individuals), so a change to a field kind, even a new one, was never pending and an override could not release it (`prepare_release._pending` only lists modules with a change). Now a `skos:Concept`/`skos:ConceptScheme` is an individual; an individual's classes are compared (`MEMBERSHIP_ADDED` MINOR, `MEMBERSHIP_REMOVED` MAJOR) and everything else said of it is an `ANNOTATION_CHANGED` named by predicate (`skos:definition`, …). Spec updated (`compatibility-diff-algorithm-spec.md`). Result: `adiro_provenance` MINOR, `adiro_drawing_metadata` MINOR.
- [#255](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/255): `ttl2md` Concepts section (each scheme, then its concepts at level 4, then "Concepts in no scheme"): definition (`skos:definition`, else `rdfs:comment`; a comment beside a definition is listed), classes besides `skos:Concept`, scheme, preferred/alternative labels with language, examples, notes, and any other statement by predicate, a property linked. A concept that is also an `owl:NamedIndividual` is listed once, among the concepts. `_ref` now links a term documented on another page (`external_links`), so `aprov:FieldKind` in a "Type" row is a link. Chose a dedicated section over typing the kinds `owl:NamedIndividual`: the individuals list would show none of the SKOS fields. pyLODE: a term with no pyLODE entry (individual, concept) links to its Markdown entry: the module's own page of the same version, or another module's latest page (`ontologies/<module>/[<version>/]#X`); the docs link check follows those links too.
- UC-01 ORSD v0.21 (design note, term placement, history); the draft #250 also uses v0.21 and will need renumbering when it moves. Verified: `tests/` 499 passed, `ttl2md` 52, `validate_ontology.py`, `compat_diff.py`; regenerated `docs/` (earlier releases' Markdown pages gain their Concepts sections). Not run locally: the reasoner (CI gate).

## 2026-11-03 - Review of the definition links: pyLODE ids, abbreviations ([#252](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/252))

Review of PR #253. Medium: pyLODE gives an entry an id made from its label when it can (`LayoutContentType` is `#Layoutcontenttype`), so 22 cross-module pyLODE links built from local names pointed at nothing. Now `generate_docs.link_pylode_pages` runs once every pyLODE page exists, reads the real ids from the pages (`pylode_ids`, the entry's IRI row) for the page itself and for each module's latest page, and links the latest and the kept earlier-release pages; `maintain_page` no longer links. The kept pages were restored from `main` first, since a name inside a link is never relinked. New checks over `docs/`: every link in a pyLODE definition and every Markdown ontology-page link reaches an entry (mkdocs reports a missing anchor only as information). Minor: the full stop of "e.g.", "i.e.", "etc.", "cf.", "vs." no longer starts a sentence. Verified: `tests/` 494 passed, `ttl2md` 47 passed; regenerated `docs/` differ from `main` by links only.

## 2026-11-03 - Links from the names of terms in a definition ([#252](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/252))

[#252](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/252): searched issues, PRs and Discussions ("cross link", "crosslink", "hyperlink definition", "autolink", "link terms in comment"): nothing. The maintainer asked for it on the Markdown pages and, mid-way, on the pyLODE pages in the same PR. `ttl2md/src/ttl2md/crosslinks.py` (`targets_for`, `link_names`, any link syntax): whole-word, case-sensitive, optional plural `s`; a name with an inner capital or a prefix always linked; a single capitalised word only mid-sentence and not next to another capitalised word; a single lowercase word never (a survey of the 313 terms found false links otherwise: "Ground Floor Plan", "Note this", "Detail Markers", "the unit"); first mention only; never the term being defined; URLs, code spans, tags and existing links untouched (so it is idempotent). Bare local names link only the module's own terms and other modules' terms; an external stub (prov:Activity) only by its prefixed name. `ttl2md` `MarkdownConverter(external_links=…)`; `generate_docs.py`: `suite_terms` (current, non-deprecated modules), `elsewhere_links`, `link_html_definitions` (applied in `maintain_page`, so kept earlier-release HTML gets the links without a pyLODE rerun; pyLODE has no entries for individuals, so the HTML links only classes and properties). Earlier releases link other modules' latest pages (like the dependency diagram); `aec_*` pages link within themselves. Verified: full `tests/` (491 passed), `ttl2md` tests, `mkdocs build --strict`; regenerated `docs/` diff is link additions only. Not done: the module intro (`owl:Ontology` comment) is not linked.

## 2026-10-29 - First release of the checks (1.0.0)

Released back to back with Release PR [#243](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/243) (`adiro_provenance` 2.2.0, `adiro_geometry` 3.1.0, `adiro_drawing_metadata` 7.0.1), as the maintainer chose over teaching the Release PR to cut the checks: `changelogs/checks.md` dated 1.0.0 here, then the GitHub Release `checks-v1.0.0` on this PR's merge commit, so the manifest records the module versions just released. `backup-version.yml` exports it to `versions/checks/1.0.0/` and the deploy serves it at `https://w3id.org/adiro/checks/1.0.0/`.

## 2026-10-29 - Housekeeping: a Turtle comment block, the archived-image check blocking (#216, #156)

[#216](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/216): removed the `#` comment block above the labelling annotations in `src/adiro_drawing_metadata.ttl` (archived releases untouched). Checked each sentence: the `owl:onProperty` route for datatype-property labels was already in `isComputerVisionLabel`'s `rdfs:comment`; the name history is in the `aec_drawing_metadata` changelog under #141; "named for the application they serve; another application gets its own pair" was missing, so both definitions now say it (an annotation change: the next release of the module carries it, PATCH). [#156](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/156): the release cycles after #154 (Release PRs #193, #234, and the open #243) showed no `archived-missing` finding, and `ENFORCE_ARCHIVED_IMAGES=1 validate_ontology.py` exits 0 locally, so the variable is set in `validate-ontology.yml`; AGENTS.md and `docs/contribute/example-images.md` say it blocks. Next: the releases (Release PR #243 and checks 1.0.0) when the maintainer says so.

## 2026-10-29 - The checks: shapes and UC-01 queries as a pinnable artefact (#240)

[#240](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/240), option chosen by the maintainer: the checks are their own versioned artefact (not inside each module's release, not git tags only). `scripts/export_checks.py` (standard library only: the snapshot job installs nothing) writes `manifest.json` (version, files, `owl:versionInfo` of each module in `src/`), `shapes/**` (all of `data-validation/`), `queries/uc01/<name>.rq` (each ORSD block whose first comment names it: `# CQ n.m:` or `# Promotion:`; the 5 unnamed §5 blocks are illustrations); `--notes VERSION` prints the Release notes; `--root` exports another tree (the tag). The ORSD stays the single source of the queries (the issue's premise that tests copy them was wrong: they read the ORSD). `backup-version.yml`: a `checks` branch in the verify step (the tag's `changelogs/checks.md` has `## [version]`), the snapshot step (export from a worktree of the tag) and the notes step. `generate-deploy-docs.yml`: the copy of `versions/` also takes every file under `versions/checks/`. Releases are cut by hand (Release PR untouched: `prepare_release.py` only knows `src/*.ttl`, and `release_overrides.json` would reject a `checks` key). SemVer for the checks read from the data's side (MAJOR: what passed may fail or a query answers differently). Docs: data-validation guide "Versioning and publication" rewritten, release-process "Releasing the checks", AGENTS.md. Verified: `tests/test_export_checks.py`, and a rehearsal on a scratch clone (date, tag, the workflow's verify and snapshot steps run as written, a wrong version rejected, the deploy copy serving `checks/1.0.0/` whole). Not verifiable before a real tag: the run on GitHub. Risk noted: the bare `w3id.org/adiro/checks/<v>` may hit the w3id `<module>/<semver>` rule, so the docs say to point at a file. First release: after this merges, date `changelogs/checks.md` 1.0.0 and publish `checks-v1.0.0`. Review of [#246](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/246): the five scale queries (CQ 1.3-1.7) had no marker line, so they were neither tested nor released; they are now named and tested (`tests/test_uc01_scale_queries.py`, the example §5 describes), UC-01 ORSD v0.20 (MINOR), and CQ-I 1 is stated as an illustration needing a reasoner. The snapshot step never rebuilds an existing `versions/checks/<v>/` (a repair only redeploys), uses the tag's own export script when it has one, and the verify step requires a dated heading.
## 2026-10-29 - Frames: what a model saw (#239)

[#239](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/239), decided on [Discussion #235](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/235) point 3. `adiro_geometry`: `resolutionDpi` (frame, decimal), `coversRegion` (frame -> `BoundingBox`), `imageOf` (`aprov:DrawingFile` -> frame); `CoordinateFrame`'s comment says every image fed to a model is a pixel frame and the step uses it. No crop class, no transform term (#93 keeps the general case). `adiro_provenance`: `storageLocation` may be a relative reference against the dataset root (not recorded); the release check already rejects it (now tested); the resolution sentence dropped from `Configuration` in #242 is back, pointing at `resolutionDpi`. UC-01 ORSD v0.19: FR 10 amended (what image a step saw), CQ 10.4 with its query (a frame recognised by its type), §2.3, §6, §7. Design notes: `file-and-page-metadata.md` "What a model saw", a line in `geometry-coordinate-frames.md`. Shape `frames.shacl.ttl` (one resolution > 0, one region, one frame per kept image; px frame without resolution = warning). Tests: `tests/test_frames.py`, frame and release cases in `tests/test_data_validation.py`; CQ 10.4 also runs over named graphs (conftest). Review of [#245](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/245): the shape rejected `resolutionDpi 300` (an `xsd:integer` in Turtle; `sh:datatype` matches one datatype exactly), now integer or decimal; the pixel formula is for a whole-page frame, a crop is offset by its region's corner; CQ 10.4's frame is `OPTIONAL`, so a value with no recorded frame is listed with empty columns. Next: #240.

## 2026-10-29 - Text readings, step kinds, the history of a value, named graphs (#238, #236, #241)

One PR for three issues decided on [Discussion #235](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/235), all in the UC-01 ORSD (v0.18). [#238](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/238), `adiro_provenance`: `TextReading` (`InferredEntity`) with `isReadingOf` (no range: a `Titleblock` or a `FilePage`), `readText` (range `rdfs:Literal`, language as the tag), `hasReadingOutcome`; outcome value `Failed` (also for field assertions) with `errorMessage` (domain `InferredEntity`); `StepKind` (`RegionDetection`, `TextRecognition`, `FieldExtraction`, values named so they do not clash with the class `TextReading`) with `hasStepKind`, as proposed on #238 after the review of #242. Decided: a reading's outcome is its own property, not `hasOutcome` with a widened domain (a domain change is potentially breaking, and a reading is not a field claim). FR 11 and CQ 11.1-11.4 (text search in title blocks, latest reading of a page and its title block, pages processed per run, pages searched with no title block); CQ 4.6 gains `Failed`; open point G13 (what a region detection looked for, when several kinds of region are detected). Shapes: `readings.shacl.ttl` (one target; a text or one outcome in Empty/Illegible/Failed, xone), `assertions.shacl.ttl` allows `Failed`. [#236](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/236): CQ 10.3 (the history of a value, existing terms only); its "pending" coverage CQs are answered by Group 11 instead of being recorded as pending. [#241](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/241): `tests/conftest.py` re-runs every recorded UC-01 query, whenever a test runs one, on the same triples spread over three named graphs with a union default graph, and asserts the same answer; `tests/test_uc01_named_graphs.py` shows the check catches a GRAPH-bound query and that every recorded query has a test. No query needed a change; the ORSD §5 states union default graph, no inference, ontology loaded as data for the promotion. Not taken here: [#240](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/240) (publishing the shapes and queries: release infrastructure with its own decision) and [#239](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/239) (frames, `adiro_geometry`). Verified: full `pytest` (453 passed, 4 skipped), `validate_ontology.py`. Review of [#244](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/244): a detection that failed was reported as "no title block", because a step that fails before producing anything had nowhere to record it; `errorMessage` (new here, unreleased) now has the domain `InferredEntity` or `InferenceMeta`, a step with one failed, CQ 11.4 leaves such steps out and CQ 11.3 reports `Failed`. CQ 11.2 no longer drops a run with no `prov:startedAtTime` (counted as the oldest). CQ 11.4 no longer returns `?run` (a title block is not tied to a run; G13 says so). The design note says a later failed reading hides an earlier text in CQ 11.2, while CQ 11.1 finds it. Next: #239, #240.

## 2026-10-29 - Review of #242 (runs, steps and configuration)

The review on [PR #242](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/242): FR 10 promised the ontology versions a run used but no CQ asked, so CQ 10.2 (the ADIRO versions each run used) is added, recognising a version by the form of its IRI (`https://w3id.org/adiro/<module>/<x.y.z>`, the `owl:versionIRI` form ADIRO enforces), not by loading the ontology beside the data (that works against one named graph per run, [#241](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/241)) nor by typing it in the data; the run is found through its steps. The rule for minting a configuration's IRI moved from the class comment to FR 10's design note as a recommendation (SHA-256 of the UTF-8 content, hex; settings as JSON with sorted keys), the hash not recorded; the content stays as text (a link to a file was rejected: it breaks when moved and needs a public host for a release). Dropped from the `Configuration` comment: the resolution sentence (it comes back with [#239](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/239)) and the `dcterms:conformsTo` mention (no CQ needs it). `configurationContent` says no credentials. CQ 10.1 also returns `inferredBy`. New shape `data-validation/configuration.shacl.ttl`: exactly one `configurationContent`, a string. The design note says one step can be several `InferenceMeta` (per-page configuration), so runs are compared by run and model. A second review: the hashed text is the recorded text with no normalisation, written with `\n` line endings and no trailing newline, under the producer's own namespace; `prov:used` is listed as REUSE (its stub was already on main). Verified: `tests/test_extraction_runs.py` now 7 tests (8 cases: the two above, CQ 10.2 on a run with other things used, against the version IRI of every module in `src/`, and a run found only through its steps), `tests/test_data_validation.py` 2 new tests (4 cases) for the shape. The kind of a step (detection, text reading, field extraction) is needed by [#238](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/238)'s "no title block detected" query and is decided there first: an enumeration (like the outcomes) rather than subclasses. My #237 entry below now cites only public items. Next: #238.

## 2026-10-28 - Runs, steps and their configuration (#237)

First of the issues decided on [Discussion #235](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/235): everything a run records is an ADIRO term. `adiro_provenance`: `Configuration` (`prov:Entity`) + `configurationContent`; typing stubs `dcterms:isPartOf` (step -> run) and `prov:startedAtTime`, no axioms; `InferenceMeta`'s comment describes steps and runs. A run is a plain `prov:Activity` (no ADIRO class), its steps are `InferenceMeta` with `inferredWith`; ontology versions are `prov:used` version IRIs; a configuration is identified by its content, and a per-page configuration goes on that page's `InferenceMeta` (prov:used has the domain Activity, so a reading cannot use a configuration itself). UC-01 ORSD v0.17 (MAJOR in substance): FR 10 "How a value was produced" with a design note, CQ Group 10 / CQ 10.1 with its query (no inference: the configuration is recognised by its type, so `inferredWith`, a sub-property of `prov:used`, is not mistaken for one); §2.1, §2.3, §6, §7 rows; use-case README v0.17. #236's history-of-a-value CQ fits Group 10 when it is done. Verified: `tests/test_extraction_runs.py` (the terms, the stubs carry no axioms, CQ 10.1 on a run and a hand-typed value, a model is not taken for a configuration). Next: #238 (readings and the failed outcome), #239 (frames), #240, #241.

## 2026-10-23 - OntoCanvas links use the organisation's deployment

[INFRA-59](https://bhmlrnd.youtrack.cloud/issue/INFRA-59) (private by the maintainer's decision: an exception to issue-first on GitHub, for this OntoCanvas case only; so the PR cites no issue and INFRA-59 is resolved by hand after the merge). Every OntoCanvas link, embed and icon now points at `https://burohappoldmachinelearning.github.io/OntoCanvas/` instead of the personal `alelom.github.io` deployment: `scripts/generate_docs.py` (one `ONTOCANVAS_URL` constant for the page link, the `<iframe>` and the icon, which the deployment serves as `OntoCanvas.png`), `scripts/pr_guidance.py` (the ADIRO Bot's preview link) and its test, `AGENTS.md` (the preview-link template) and `docs/contribute/versioning/index.md`; the generated pages regenerated (pyLODE drawing-metadata order noise and a line-ending-only `display.json` change reverted). Checked first: both deployments serve the same release (1.37.0); the mirror differs only in its baked repository link, so its bundle hash differs. Review: the deployment URL lives once, in `scripts/ontocanvas.py`, read by `generate_docs.py` and `pr_guidance.py` (and the test), so the pages and the bot cannot drift apart. Verified: no `alelom.github.io` left outside `site/`; full `tests/` 400 passed, 1 skipped; the repository's skills and the team plugin's cached skills carry no `alelom.github.io` link either.

## 2026-10-23 - Supersession takes effect on acceptance, through a chain (#221)

Review of #227: the meaning of `supersedes` changed with only an `rdfs:comment` edit, which the classifier rates PATCH; the maintainer chose MINOR (the old definition was silent on acceptance, all data stays valid, only tooling that copied the old ORSD query must update), so `config/release_overrides.json` sets `"adiro_provenance": "minor"` (consumed by the cut). The shapes file's header names the no-cycle rule. [#221](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/221), decided by the maintainer: replace on acceptance, transitively (the two options recommended). The promotion query and CQ 4.6 now filter `FILTER NOT EXISTS { ?newer aprov:supersedes+ ?assertion ; aprov:hasAcceptance aprov:Accepted }`: a pending or rejected superseder leaves the accepted value in force; an accepted one withdraws everything it supersedes, through intermediates never accepted; a known-wrong value is withdrawn by rejecting it. CQ 4.6 follows the same rule (an assertion superseded only by an unaccepted one keeps its row), an inference from the decision, flagged in the PR. New shape `dv:NoSupersessionCycle` (a cycle would withdraw itself). `supersedes` definition says when it takes effect (`changelogs/adiro_provenance.md` [Unreleased]; a definition change alone rates PATCH, and the override above raises the cut to MINOR). UC-01 ORSD v0.15 (MINOR) with the rule, a case table and a sentence on replacing, not adding to, a stored set of derived statements. Built on #226's branch (UC-01 v0.14), so merge #226 first. Verified: the new tests fail on the old filter (5 failures) and pass on the new; full `tests/` 406 passed; `validate_ontology.py` OK; `mkdocs build --strict` OK; docs regenerated (the drawing-metadata pyLODE pages reverted, order noise). Not done: no producer rule on when `supersedes` may be emitted beyond the definition; direct-property refresh is described, not implemented (no store in this repository).
## 2026-10-27 - Brainstorms start as a Discussion (#232)

[#232](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/232), asked by the maintainer: an open question with several answers goes in a GitHub Discussion (Ideas, `Brainstorm: …`), and the issue follows the decision, linking it. Rule in `AGENTS.md` ("Brainstorm in a Discussion, decide in an issue", after "Look before you write") and in the `check-existing-work` skill, with the `createDiscussion` command. First Discussion under it: [#231](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/231) (rights and redistribution of source drawings, the terms of a published set; direction: Croissant outside the TBox per [#91](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/91), terms recorded once per source item, not per file). Related internal tracking: [RES-190](https://bhmlrnd.youtrack.cloud/issue/RES-190) decisions, [DATA-106](https://bhmlrnd.youtrack.cloud/issue/DATA-106) (LoC counterpart of [DATA-104](https://bhmlrnd.youtrack.cloud/issue/DATA-104)). Doc-only; no test run needed beyond CI.

## 2026-10-27 - Release check: review of PR #230

Four findings (1 medium, 3 minor), all addressed. (1, medium) The release check promised "a public release names only public addresses" but reads only the values of ADIRO's address terms. Decided with the maintainer: ADIRO publishes only the T-box, so the data checks are a tool for whoever publishes data (the pipeline's publication step, [DATA-105](https://bhmlrnd.youtrack.cloud/issue/DATA-105)); ADIRO checks its own terms and the publication step owns the rest (IRIs minted as `urn:` or in a public namespace, other literals, the manifest). So: `acceptedUnder` (the module's other `xsd:anyURI`) joins the check, and the wording is narrowed in the shape, the guide (new paragraph on the publication step's part, a table row), AGENTS.md, the design note and the changelog. (2) The host regex now matches the whole value with URL characters only, so a backslash, a space or a line break fails closed (reproduced the two bypasses first). (3) `with_public_hosts` drops any `dvr:` triple of the data, so the data cannot extend the allowlist. (4) "the export drops it" -> "the release must drop it before publishing" (shape, design note, PR body). Verified: `tests/test_data_validation.py` 39 passed (three new tests). Next: note on DATA-105 about IRI minting and checking the rest of the export.

## 2026-10-27 - Where a file was obtained from: sourceLocation, sourcePage, derived files (#229)

[#229](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/229), from a question about the public datasets (Library of Congress TIFFs, Nomic aec-bench PDFs) staged in internal storage before annotation ([DATA-102](https://bhmlrnd.youtrack.cloud/issue/DATA-102), [DATA-103](https://bhmlrnd.youtrack.cloud/issue/DATA-103), [RES-190](https://bhmlrnd.youtrack.cloud/issue/RES-190); the pipeline side is [DATA-105](https://bhmlrnd.youtrack.cloud/issue/DATA-105)). `adiro_provenance` gains `sourceLocation` and `sourcePage` (`xsd:anyURI`, domain `DrawingFile`, `skos:closeMatch` only) and the PROV stub `prov:wasDerivedFrom` (a converted file points to its original; only the original has a source). Decided with the maintainer: one term for public and internal origins; confidentiality is enforced on the value at release time with an ALLOWLIST of public hosts (never a denylist, which would put the internal host in the public repo); a release drops every `storageLocation` unless it is on a public host. Data checks: `data-validation/file-source.shacl.ttl` (warning, follows `wasDerivedFrom+`) and `data-validation/release/public-locations.shacl.ttl` (SHACL-SPARQL, violation), run only with `validate_data.py --public-hosts FILE` (the allowlist is injected as `dvr:PublicHost` data; pyshacl rejects `VALUES` in a SPARQL constraint, hence `FILTER IN`). UC-01 ORSD v0.15 (MAJOR in substance: FR 9 amended, CQ 9.5 with its query); design note gets "Where a file came from" and its stale status box (said #192 was unreleased) fixed; data-validation guide and AGENTS.md updated. Verified: `validate_ontology.py` all OK; full `tests/` 411 passed (new: file source, derived chain, release allowlist incl. look-alike hosts, user-info and file paths, CLI; ontology structure; CQ 9.5 query). Not run locally: the reasoner (CI). Next: the pipeline work in DATA-105; no allowlist file is kept in the repo.

## 2026-10-23 - Field assertions: one allowed acceptance status and outcome (#220)

Review of #226: the UC-01 ORSD now says the promotion statement holds for data that passes `assertions.shacl.ttl` (v0.14, MINOR; README rows updated). [#220](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/220) (raised by a teammate, reproduced: an assertion `Accepted` and `Rejected` passed validation and the promotion query still promoted it). `data-validation/assertions.shacl.ttl` gains `dv:OneAllowedStatusAndOutcome`: `hasAcceptance` and `hasOutcome` each `sh:maxCount 1` and `sh:in` their `owl:oneOf` list, violations, one message per rule; no `sh:minCount` (no acceptance = Pending, a value has no outcome). `docs/contribute/data-validation.md` row updated. Verified: `tests/test_data_validation.py` 28 passed (six new: both statuses even with an agent, two outcomes, out-of-list IRIs and literals and a status used as an outcome, each allowed value, separate assertions may disagree, the issue's four cases through the CLI); full `tests/` 394 passed. Not done: no changelog entry, though the issue asked for one: the shapes are not part of a module (no version, no release, AGENTS.md), and no earlier shape change has one; an `[Unreleased]` entry would make the Release PR cut `adiro_provenance` with no ontology change. The promotion query is unchanged; it relies on validated data.

## 2026-10-23 - Worklog bot: review of PR #225

Four minor findings, all fixed. A failed `git push` was always reported as "the branch moved; the next run tries again", though only a lease rejection starts a new run: the summary now says so only when git says `stale info` (checked against a real lease rejection), and any other failure (ruleset, token, network) puts git's error in the summary, with the token stripped, and fails the job. If `push` raises, the summary line falls back to "the push step failed; see the job log". Fork pull requests, noted only in the `find` log, now go in the run summary too. `test_push_says_why_it_does_not_push` uses `tmp_path`. Verified: `tests/test_worklog_conflicts.py` and `tests/test_workflow_tokens.py` 21 passed, the workflow parses; the workflow path still runs only after the merge.

## 2026-10-23 - The worklog bot pushes the merge it verified, even when main moved on (#224)

[#224](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/224), option 1 of the issue (chosen by the maintainer). Seen on #222: the docs deploy's commit-back landed on `main` between the bot's `merge` and `push` jobs, the `push` job redid the merge against the new tip, got a different tree and refused, silently (green run, no comment), and the commit-back carries `[skip actions]`, so nothing retried. Now `worklog_conflicts.push()` redoes the merge with the `base_sha` the `merge` job recorded, accepted only if it is a 40-hex SHA and an ancestor of `origin/main` (the status file is written by the job that runs the pull request's code); the run summary gets one line per pull request, pushed or why not (`REASONS`). Verified: `tests/test_worklog_conflicts.py` 17 passed, three new (main moved meanwhile, a main commit not on main or not a SHA refused, the reasons). The workflow path itself runs only on `main` (a push to `main` or `pull_request_target`), so it is verified after the merge. Not done: options 2 to 6 of the issue (retry, run after the deploy, accept generated-only changes, stop committing `docs/`, one file per entry).

## 2026-10-22 - CQ 4.6 reads the acceptance and the revisions' assertions

[#219](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/219) (raised by a teammate, reproduced first): the recorded CQ 4.6 query reported a rejected value as `Pending`, a rejected `NotPrinted` as a finding, and a drawing whose revision's author was illegible as `NotProcessed`. The query now reads `hasAcceptance` (absent = Pending) and the assertions about the drawing or a revision (`(metadata:hasRevision)?`, the CQ 4.4 convention), one row per assertion with its subject, value, outcome and acceptance; new reasons `Rejected` and `AcceptedNotPromoted`. Doc-only for the ontology (no `.ttl` change). UC-01 ORSD v0.13 (MINOR, correction), use-case index updated. Verified: `tests/test_uc01_competency_queries.py` 12 passed, with two new tests for the issue's cases. Left out: [#221](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/221) (whether a pending assertion that supersedes an accepted one hides it) is a separate decision; CQ 4.6 keeps the promotion's current reading (a superseded assertion is not read). Review of the PR: an assertion with neither a value nor an outcome is now `NoValue` (it was `AcceptedNotPromoted` when accepted, which can never clear); the text says an assertion with two values or statuses (malformed) gives a row for each; the test helper returns a sorted list, not a set, so extra rows are seen (13 passed). The ADIRO Bot did not resolve this PR's worklog conflict (cause in the session report: `main` moved between its merge and push jobs); merged `main` in by hand.

## 2026-10-22 - Post-deploy checks: review of PR #218

Two findings from the review, both fixed. (1) A manual run reads the artifact of the latest successful deploy, but the deploy kept it one day, so a manual run after a quiet day failed with "Artifact not found" and opened the alert issue: `retention-days` is now 7. (2) The concurrency group is applied before the `if` of `deployed`, so a run for a failed or cancelled deploy cancelled the checks of the live site and then skipped everything (and the watcher ignores both conclusions): the group now carries the same condition, and a run that will check nothing gets a group of its own (`github.run_id`). `tests/test_workflow_tokens.py` asserts both. The `workflow_run` path still runs only after the merge.

## 2026-10-21 - Deploys no longer wait for the previous deploy's site checks (#217)

Reported by the user on a one-file push (8a9831b, a display config): the deploy was done in about 1.5 minutes, but the run went on with `check-links` (lychee, 3 to 7 minutes) and `verify-prior-versions` (about 1 minute), and the workflow is serialised without cancelling, so the next deploy queued behind them (on release day a deploy queued at 10:18 started at 10:27). Both checks moved, unchanged, to `post-deploy-checks.yml`: `workflow_run` on a successful deploy of the default branch (a `deployed` job resolves the run and its commit; `workflow_dispatch` takes the latest successful deploy), its own concurrency group with cancel-in-progress, the link check reading the deploy's `docs` artifact (`run-id`, `actions: read`). The alert watcher watches it ("Post-deploy checks fail on main"); the release-IRI check keeps its own tracking issue. README: a "site checks" badge, explained on the build-status page. Docs: AGENTS.md, release-process, versioning index, the check script's docstring. Test: `test_deploys_do_not_wait_for_the_checks_of_the_published_site`; the lychee-args test reads the new file.

Not verifiable before merge: `workflow_run` only starts from the workflow on the default branch, so the first real run is after the merge (check it on the next deploy: the checks run, read the artifact, and the deploy before it did not wait).

## 2026-10-21 - A replaced module's version dropdown no longer says "latest"

Reported by the user after step 4: the page of `aec_provenance` 1.1.0 said "Version 1.1.0 (latest)", because a module's dropdown only compared its own versions. `ontology_versions.later_names` gives the modules that replaced a module; on such a page the button says "<new module> <its latest> available", the new module's versions come first and the module's own last version is marked "(final)". The README's "Formerly aec_*" line is removed (the user's request). Verified: the regenerated pages (`aec_provenance`, `aec_geometry/1.0.0`, `adiro_provenance` checked by eye), a new test, suite 387 passed.

## 2026-10-21 - The ADIRO Bot resolves worklog-only conflicts on pull requests

Implemented option 1 of [#206](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/206) (chosen by the maintainer over one file per entry, a union merge driver and generated entries), with the
narrow filter and mitigation (a), verify before pushing. `.github/workflows/worklog-conflicts.yml` runs on a push to `main` and on `pull_request_target` opened/reopened/synchronize/ready_for_review;
logic in `scripts/worklog_conflicts.py` (standard library only). Three jobs, so the bot token never meets the pull request's code: `find` (read-only token; open same-repo PRs into `main` that are
`CONFLICTING`, polling while `mergeable` is `UNKNOWN`), `merge` (no secrets, no uv cache; acts only if the worklog is the sole conflict and both sides only add lines to it, keeps both, PR's entry
first, runs `uv sync`, `validate_ontology.py` and the same pytest command as `validate-ontology.yml`), `push` (bot token; main's script redoes the merge in a separate worktree, pushes only if the tree
equals the verified one, leased on the head `find` saw; a sticky comment reports a failing check and is removed after a successful push). The worklog is merged from each side's insertions against
the merge base, not with `git merge-file`, which runs two entries together and keeps a line that ends both (a blank line, a shared closing sentence) only once.

Review of [#209](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/209) (all three accepted): `pull_request` does not run while a PR conflicts and runs the PR's own copy of the workflow with
secrets, so the trigger is `pull_request_target` and `workflow_dispatch` is gone; a plain push fast-forwards a branch the author reset meanwhile, so the push is leased; the shared-ending loss led
to the insertion merge.

Verified: `tests/test_worklog_conflicts.py` (14 tests: a toy repository for the merge, the other-conflict, rewritten-entry, clean, shared-ending and failing-check cases, the push guard, a lease
against a reset branch on a bare remote, `find`'s polling and fork skip, the verify command matching CI, the triggers, no secrets in the merge job). The three review tests fail on the first version.
Replayed the real hand-resolved merge `3fab290` (fix/146 with main): the script produces the identical tree. Full suite 324 passed. Not run: the workflow itself (needs the app secrets and a real
conflicting PR); the first real conflict after merge is the test. Not done: adding it to `alert-on-failure.yml` (it is not a release or publishing workflow; a failure is visible on the run).

## 2026-10-21 - The aec_* modules leave src/ (#171, step 4)

After the `adiro_*` releases (Release PR #211: `adiro_provenance` 2.0.0, `adiro_geometry` 3.0.0, `adiro_drawing_metadata` 7.0.0, `adiro_common_symbols` 5.0.0, `adiro_domain_common` 4.0.0,
`adiro_facade_domain` 4.0.0; the post-deploy check resolved 192 IRIs, configs and images, the link check passed), the user asked to go straight to step 4 instead of waiting a cycle. `src/aec_*.ttl`
and their display configs are removed (each was byte-identical to its final release; the provenance display config differed in line endings only), with their catalog and import-pin entries.
`module_renames.retired()` names them. Their pages stay: `generate_docs.find_ttl_files` adds each final release as the module's latest file, so the latest page, the pyLODE page and the earlier-release
pages are still built, unlisted, with the deprecation notice (regenerating changed no page). `missing_changelog_modules` and the guidance bot skip a retired module (no "removed" finding, no
import or exampleImage caution, no changelog request); the version-impact report shows `MODULE_RETIRED` (no bump). Tests: a retired module is documented from its final release, needs no changelog
entry; the rename-equivalence test of the imports now compares the real `owl:imports` of the first release with the final one. Verified: suite 386 passed; `validate_ontology.py` clean; reasoning
passes; `mkdocs build --strict`; the guidance bot (local, vs `main`) reports nothing; `prepare_release.py plan`: no release pending.

Kept as they are: the old changelogs, tags, `versions/aec_*`, `assets/aec_*` (images served for the archived releases), `docs/badges/aec_*.json` (no longer regenerated, they say "(deprecated)"),
the README "formerly aec_*" line. Lost: the offline check of the archived images of the old modules (it ran per src module); the post-deploy check still checks every archived release.

## 2026-10-21 - The rename tests hold before and after the release cut

The Release PR for the `adiro_*` modules failed `validate`: a test of #210 asserted that each new module declares its predecessor's final version, which is true only until the cut bumps it to + 1
MAJOR (as decided). Two other tests would have failed later, once a new module gained a term. The three now compare the module as the rename made it (its first release once published, `src/` until
then) and accept the old final or the next version before the release. Run on `main` (before the cut), on `release/next` (after it) and on a copy of it with the snapshots taken (after the release):
28 passed each time.

## 2026-10-21 - The migration rewrite keeps JSON-LD named graphs (review of #210)

A review of [#210](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/210) (posted after the merge) found, and I reproduced, that `migrate_aec_to_adiro.py rewrite` read JSON-LD as a single graph:
a file holding only a named graph came out as `[]`, and a mixed file lost its named graph. JSON-LD (`.jsonld`, `.json`) is now read as a dataset like TriG and N-Quads: the default graph and every named graph are
rewritten, and a graph name that is an old IRI is renamed. Regressions in `tests/test_rename_to_adiro.py`: named-only and mixed, for both extensions, and TriG with a graph named by an old IRI; without the fix,
the four JSON-LD cases fail. Not tested: rdflib 6 (the repository allows `>=6.0.0`; the code falls back to `default_context` there, and the test helper reads the graph name either way).

## 2026-10-21 - The rename: the adiro_* modules (#171, step 3)

After the final `aec_*` releases (step 2, Release PR #193), `src/adiro_*.ttl` are the final releases under the new names (made by a one-off script, not kept: every `aec_<module>` name is mapped
except an old release's version IRI; `owl:priorVersion` rewritten by `prepare_release.py priors` across the rename; `dcterms:replaces` the old module; titles "ADIRO …"; version = the old final, so the cut gives old + 1 MAJOR:
2.0.0, 3.0.0, 7.0.0, 5.0.0, 4.0.0, 4.0.0). Also: display configs, example images copied to `assets/adiro_*/` (the old folders stay for the archived releases), new changelogs, catalog, import pin, README badges
(new modules only, a "formerly aec_*" line; the badge test skips a superseded module), the rollup (current and former tables), the data-validation shapes, the image generator, and the hand-written docs
(module names in the bodies; version histories and old-release mentions kept): ORSD 1.3 -> 1.4 (file renamed, references fixed), UC-01 0.11 -> 0.12, UC-03 0.7 -> 0.8, the use-case table.

Tooling for the cycle in which both sets are in `src/` (`module_renames.superseded`): the old modules' pages are built (deprecation warning, now linking the successor) but left out of the nav, index, diagrams and
search; `pr_guidance.py` compares a renamed module with its predecessor under the new names and leaves superseded modules out of the label comparison (without that it reported 70 undescribed terms, 314 label
clashes and 162 image suggestions, none caused by the PR); `run_reasoning.sh` reasons over all twelve but leaves them out of the advisory ROBOT report (628 duplicate_label otherwise); `example_images` and
`compat_diff` read the `exampleImage` property and the labelling flags under both namespaces; `rename_iri` also maps a module's image addresses. Migration for consumers: `migration/aec_to_adiro.ttl`
(published at w3id.org/adiro/migration/, `dcterms:isReplacedBy` per ontology and term) and `scripts/migrate_aec_to_adiro.py` (`mapping`, `rewrite` a graph in its own format, `links` in any text); guide
`docs/migrating-from-aec.md`.

Verified: `tests/test_rename_to_adiro.py` (each new module is its predecessor's final release under the new names, apart from the header and the module names its definitions mention; the version and
`dcterms:replaces`; no old name except history; the mapping is current and complete; the text and graph rewrites; the import pin); full suite 385 passed, ttl2md 30; `validate_ontology.py` clean;
`ENFORCE=1 run_reasoning.sh` passes (ROBOT report empty); `mkdocs build --strict` passes; the guidance bot run locally reports nothing; `compat_diff`/`prepare_release plan` give old + 1 MAJOR for all six.

Not done (said in the PR): the structural migration of data written against an `aec_*` release older than the final one (a frame with page properties, `Person` in the metadata namespace,
`hasCoordinateFrame`, `appearsOnLayout`); the plan on #171 listed it, but it is a migration between `aec_*` releases, not part of the rename. Mishap, no harm: a pathspec `git stash` during the guidance
comparison recorded the whole index; only that one file was reset, and it was restored. Next: merge this and the Release PR straight after; step 4 (the old files leave `src/`, their pages pinned to the
final releases).

## 2026-10-21 - The final, deprecated release of the aec_* modules (#171, step 2)

Each `src/aec_*.ttl` header gains `owl:deprecated true` and `dcterms:isReplacedBy <https://w3id.org/adiro/adiro_*>` (nothing else changes, terms included), and each changelog a "Deprecated"
entry at the top of `[Unreleased]`. The Release PR then releases all six: `aec_provenance` 1.1.0, `aec_geometry` 2.0.0, `aec_drawing_metadata` 6.0.0 (already pending) and `aec_common_symbols` 4.0.1,
`aec_domain_common` 3.0.1, `aec_facade_domain` 3.0.1 (a header change is a PATCH). The new modules will then be 2.0.0, 3.0.0, 7.0.0, 5.0.0, 4.0.0, 4.0.0, as the plan says. The docs show it, from the
header: a "Deprecated" warning on the Markdown page (`generate_docs.deprecation_notice`) and a "Deprecated" row in the pyLODE Metadata block (`pylode_metadata.add_deprecation`; pyLODE shows neither
annotation). The replacement is a link only when its page is generated in the same run, so nothing links to an `adiro_*` address before step 3 publishes it (the link check would fail the deploy).

Verified: full suite 341 passed (new tests for the notice, the pyLODE row and a guard that every old module still in `src/` is deprecated and names its successor from the map); `validate_ontology.py`
clean; `ENFORCE=1 run_reasoning.sh` passes; `mkdocs build --strict` passes. ROBOT's advisory `missing_obsolete_label` now flags `aec_common_symbols` (an OBO convention that a deprecated entity's
label starts with "obsolete"): left as it is, ADIRO marks deprecation with `owl:deprecated` and keeps the title. Not deprecated term by term: the step-3 mapping (old term IRI to new) carries that.

Next: merge this, then the Release PR (the final `aec_*` releases), then step 3 (the rename), merged together with the Release PR that follows it.

## 2026-10-21 - The rename map and the tooling that follows it (#171, step 1)

Step 1 of the plan on [#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171) (decided on the issue: `aec_` becomes `adiro_`, the numbering continues as the old final + 1 MAJOR,
two releases: the final deprecated `aec_*` release first, then the rename). No module is renamed yet. `config/module_renames.json` holds the six renames; `scripts/module_renames.py` loads and checks it
(no module renamed twice, no two renamed to one, no cycle) and maps IRIs (the ontology IRI and its `#` terms, through a chain of renames; a version IRI is left alone). Followed by:
`compat_diff.py` (baseline = the old module's last release when the new one has none, compared under the new names, one `MODULE_RENAMED` (breaking) plus what really changed; the old module leaving
`src/` while its successor is there is `MODULE_RETIRED`, no bump; the PR-diff section does the same against the base branch), `prepare_release.py` (`released_module`, `owl:priorVersion` across the lineage,
the PR list from the old module's tag, the order and the AGENTS versions line regex), `validate_ontology.py` (priorVersion IRIs of a module it replaced are accepted and required), `check_prior_versions.py`
(module taken from the IRI), `release_notes.py` (previous release and compare link across the rename, both files' commits), `ontology_versions.py` + `generate_docs.py` (the dropdown lists the old module's
releases after its own; the dependency order puts the new module in the old one's place) and `release_badges.py` ("(deprecated)" once the latest *released* file says `owl:deprecated true`). Docs:
`docs/contribute/versioning/index.md` "Renaming a module", the diff spec, `AGENTS.md`.

Verified: `tests/test_module_renames.py` (28 tests, a toy two-module rename end to end, including the generated page); reverting each changed script in turn makes at least one of them fail. Full suite 338 passed.
`compat_diff.py` and `prepare_release.py plan` give the same output on the real repository before and after (nothing is renamed yet). Not run: the workflows themselves (no change to them; the tag pattern
in `backup-version.yml` already accepts `adiro_*`).

Decisions in the code: a renamed module enters `src/` declaring the old module's last released version (its version IRI `…/adiro_x/<that version>` is transient, replaced by the release cut), so the cut
yields old + 1 MAJOR with no special case. Left for later steps: the deprecation of the old modules (step 2); the new files, `catalog-v001.xml`, the images, the migration mapping and script (step 3);
the old modules' pages once they leave `src/` (step 4: the generator only builds pages for modules in `src/`, and the dropdown links to `ontologies/<old>/`, so those pages must stay generated, pinned to
the final release).

## 2026-10-20 - The pyLODE Metadata block shows the module's own IRI and title

Implemented [#146](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/146). Cause, read in pyLODE's source: `OntPub._make_metadata` merges every `owl:Ontology`, `skos:ConceptScheme` and `prof:Profile` and keeps the last subject's IRI, so
`aec_drawing_metadata`, the only module with a scheme, showed `…#TitleblockFieldScheme`, two titles in the heading and a second schema.org block. Fix (`scripts/pylode_metadata.py`): pyLODE gets the module's graph without the type
`skos:ConceptScheme` (checked: pyLODE shows no section for the scheme or its concepts, so nothing is lost; the published Turtle is untouched). Every page also gets a TTL source row and a documentation row, and the build checks the IRI row,
the heading and the schema.org block of each page against its Turtle, including the kept pages of earlier releases, which are not regenerated but get the rows. The check flagged exactly the 4.0.0, 4.0.1 and 5.0.0 pages of
`aec_drawing_metadata`; they were refreshed once with the new `--refresh-module`. The 1.0.0 and 2.0.0 pages that show the legacy `github.io` IRI are right for their snapshot and were kept. CI's pytest commands now install pyLODE so the new tests run there.

## 2026-10-20 - The promotion as a documented query

Closed the last loose end of [#85](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85): the decision said ADIRO documents the promotion as a SPARQL `CONSTRUCT` that tooling runs. It is in the UC-01 ORSD §2.1 (v0.11) next to the design note: an accepted assertion that has a value, and that no later assertion supersedes, gives the direct statement
its field kind maps to; a pending, rejected, outcome-only or superseded one gives nothing. `tests/test_uc01_competency_queries.py` runs it on small data (accepted literal and entity values promoted; pending, rejected, `NotPrinted` and a superseded assertion not). Not done: a conflict rule for
two accepted, unsuperseded assertions that disagree about a single-valued field (both would be promoted; the field's cardinality is not in the ontology), and running it over real data ([#22](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/22)).

## 2026-10-20 - The first alert issues, and what they showed

The alert watcher ([#175](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/175)) opened its first real issues, #197 and #201. #197: the post-deploy link check found 404s on the ISO 21597-1 namespace address used by the new stubs (ISO publishes no page there, only `Container.rdf`); fixed in #199 (`isDefinedBy` points at the document, the namespace is ignored by the check).
#201: the next deploy failed again, on ten `503`/`504` from `github.com` itself (a transient GitHub problem, on our own issue and edit pages), and the issue was a duplicate because #199's `Closes #197` had closed #197 on merge, before the deploy that followed finished. The run after that passed and the watcher closed #201.
[#202](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/202): the link check accepts `502`-`504` as "could not verify" and limits its concurrency (a `404` still fails), a test keeps it, and `AGENTS.md` says a pull request that fixes the cause of an alert issue says `Related #N`, never a closing keyword. Not verified: a deploy that actually meets a 5xx from GitHub.

## 2026-10-20 - appearsOnLayout removed

Implemented [#170](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/170) (decided by the maintainer: remove, in the MAJOR cut): `appearsOnLayout` is gone from `aec_drawing_metadata`. The source layout of any reference expression is `contains` from the layout, read back with `^contains`. Amended the UC-03 design note
on semantic references and the UC-03 ORSD (v0.7: the relation table, FR 8 derived terms, the traceability matrix, the version history) and the use-cases README; `tests/test_uc03_semantic.py` checks the term is gone and that a standalone reference and a
marker are both found with `^contains`. No script or test used the term; the changelog of the released 5.0.0, which names it, is unchanged. Not verified: whether a downstream producer already emitted it (the question on the issue was not answered).

## 2026-10-20 - The outcome and the acceptance of a field assertion

Implemented [#187](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/187) with the maintainer's five decisions (recorded on the issue). `aec_provenance`: `AssertionOutcome` (`Empty`, `Illegible`, `NotPrinted`, `NotFound`; the values follow the ground-truth
observation statuses of Discussion #63, a value being its own outcome) with `hasOutcome`; `AcceptanceStatus` (`Pending`, `Accepted`, `Rejected`) with `hasAcceptance`, `acceptedBy`, `acceptedAt`, `acceptedUnder`; `supersedes`. Per assertion, a minimal
acceptance record, no list of attempted field kinds. `data-validation/assertions.shacl.ttl`: a value or an outcome, never both; an accepted assertion has an agent; a superseding assertion is about the same subject and kind. UC-01 ORSD v0.10:
the design note amended, G11 and G12 resolved, CQ 4.6 (why a drawing has no author) with its query, run on small data. The 'no author' shape of `uc01-authorship` still reports every such drawing as one warning; splitting that report by cause is the
query of CQ 4.6 for now, a shape per cause being a possible next step. Not done: the documented SPARQL CONSTRUCT that performs the promotion ([#85](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85) stays open for it), and acceptance of a
bounding box (the vocabulary is on `FieldAssertion` only).

## 2026-10-20 - Guard against removing what a warning flags

Implemented [#195](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/195) after an import was dropped as "unused" and the dependency behind it (UC-01 locates a title block with a `BoundingBox`, a
data pattern) was lost. The bot's own advice ("Drop the import") and the validator's warning had no hint to look first; the dependency was documented only in prose. Added: `config/module_imports.json` (each module's
imports and why) with `tests/test_module_imports.py` (the real imports must match; every pin has a reason); the corrected advice for the unused-import finding and a hint in the validator's warning; a red
caution in `pr_guidance.py` when a pull request removes an `owl:imports`; the `AGENTS.md` rule "A warning is a question" and the `check-before-removing` skill; and a check that a released changelog section
equals the one at its tag, with the six corrections made after a release listed with their reasons (it skips where the tags are absent). Stacked on #194, whose changelog fix the released-section check relies
on. Not verified: the new caution on a live pull request, and the released-section check in CI (it needs the tags in the checkout, otherwise it skips).

## 2026-10-20 - The file, the page and the agents in the ontology

Implemented [#192](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/192) in full (the maintainer asked for the whole issue, not only the design page). `aec_provenance` gains `DrawingFile`, `FilePage` and
the agents `Party`, `Person`, `Organisation` (moved from `aec_drawing_metadata`, new IRIs; `Party` is their disjoint union), with the file and page properties; the classes are subclasses of
local stubs of the ISO 21597-1 edition-1 terms, the properties are related to ICDD, Dublin Core and DCAT by `skos:closeMatch` only (every ICDD property is functional). `aec_geometry`: a `CoordinateFrame`
keeps only `coordinateSpace`, `unit`, `profileRef` and points to its page with `describesPage` (`pageIndex`, `frameArtifactRef`, `pdfRotationDeg`, `displayWidthPt`, `displayHeightPt` leave it:
BREAKING). `aec_drawing_metadata`: `isOnPage` added; `Person`, `Organisation` and `hasCoordinateFrame` removed; the import of `aec_geometry` is kept, and the `BoundingBox` is now an explicit `min 0` restriction on `MetadataContainer`, on `Layout` and on `DrawingElement` (the first inherited by the title block, revision table, legend, key plan and note; the maintainer's correction of my first, title-block-only version; a domain on `hasBoundingBox` would have been wrong, since a domain is an inference and geometry sits below the drawing module) (I had first dropped the import as "unused", which was wrong: the use was a data pattern, `hasBoundingBox` has no domain). UC-01 ORSD v0.9 (FR 9, CQ group 9);
`tests/test_file_and_page_model.py` pins the structure and the alignment rules, and the recorded queries CQ 9.1 and 9.3 run on small data. Display configs pruned of the removed terms.
Also fixed a changelog accident from the merge of #189: its entries had landed under the released `[5.0.1]` heading (the tag does not contain them) and are back under `[Unreleased]`.
Not verified: the IFC document-information IRI (open point on the design page), the rendering of the new pages in OntoCanvas, and the `uc01-merged-for-visualization.ttl` copy, which still shows the old structure.
Released with the module rename of [#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171).

## 2026-10-20 - Authorship on the drawing and the revision, and `assertsRevision`

Implemented the ontology half of [#179](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/179) and [#69](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/69)
(approved by the maintainer). `isAuthoredBy`, `isCheckedBy` and `isApprovedBy` now have the union domain `DrawingSheet` or `DrawingRevision`, since
the title block's author is the drawing's and a revision can be made by someone else; `assertsProject` and `assertsPackage` (`Titleblock` to `Project` / `DrawingPackage`, added at the maintainer's request: the title block's claim differs from `belongsToProject` / `belongsToPackage`, the filing; CQ 2.3, 2.4, 8.3, 8.4; a package is optional), `assertsRevision` (`RevisionTable` to `DrawingRevision`)
records which printed table a revision was read from. UC-01 ORSD v0.8 (CQ 3.4, 4.4, 4.5 with their queries, the amended "Person vs Role" note,
open issue G12); `tests/test_uc01_competency_queries.py` runs the recorded queries on small data. The version impact is MAJOR, because the
compatibility check reads any domain change as potentially breaking although a widening invalidates no statement; it goes into the MAJOR cut
planned with [#170](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/170) and [#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171).
`issueDate` widens the same way (decided with the maintainer; "date authored" is its `skos:altLabel`), and only the author is required (checker and approver are optional). A drawing that records no author is read as authored by its revisions' authors (decided with the maintainer; a path in CQ 4.4 and in the shape, not an OWL chain, which would add revision authors to a drawing that records its own); the fallback is for the author only. `data-validation/uc01-authorship.shacl.ttl` is the shape for CQ 4.4 (a Warning; its property shape carries its own severity, because SHACL does not pass a node shape's severity down). Not done: telling "the extraction missed the author" from "the drawing names none" (the vocabulary of [#187](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/187)). Merge the pending PATCH Release PR before this one: this change turns the next cut into a MAJOR.

## 2026-10-20 - The post-release deploy failed on a stale checkout and raised no alert

First release since [#173](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/173) was fixed: the snapshots were committed (the bot-token push works), but the
deploy dispatched by `backup-version.yml` failed (`Commit and push documentation`: add/add conflict on `docs/aec_drawing_metadata/5.0.0/aec_drawing_metadata.html`), so the site
and the badges stayed on the old versions. Cause: a `workflow_dispatch` run is queued behind the push run (concurrency group) but checks out the commit `main` had when it was
dispatched, so it regenerated pages the first run had already committed. Repaired by dispatching the deploy again from the current `main`. Second finding: the alert
watcher ([#175](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/175)) never saw the failure, because the run had been dispatched with `GITHUB_TOKEN` (actor `github-actions[bot]`) and GitHub starts
no `workflow_run` workflow for such a run; the runs started by a person or by the ADIRO Bot did reach it (compared by actor). Fix ([#190](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/190)): `generate-docs` checks out `github.ref_name`;
`backup-version.yml` dispatches with the ADIRO Bot token; `tests/test_workflow_tokens.py` keeps both (it fails without the fix). Not verified: the ADIRO Bot token's right to dispatch
workflows from `backup-version.yml` (the release workflow already dispatches that way), and an alert on a real post-release failure: both show at the next release.

## 2026-10-20 - Data validation: SHACL shapes outside the ontology modules

Implemented [#168](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/168). Decided with the maintainer: a root folder `data-validation/`
(not `shapes/`, which is SHACL jargon; not `src/`, whose top-level `*.ttl` are read as ontology modules by the docs generator, the validator,
the reasoner and the release scripts) with files named `<topic>.shacl.ttl`. First file: `uc03-composition.shacl.ttl` with the three UC-03
composition rules (severity Violation). `scripts/validate_data.py` runs them with pySHACL, reading the ontology as background so a subclass
counts as its superclass; `tests/test_data_validation.py` (14 tests) shows each rule accepting and rejecting, and checks every named ADIRO term
exists. `--with pyshacl` added to the two CI pytest commands. New page `docs/contribute/data-validation.md`, `AGENTS.md` entries.
Not done: the "no author" shapes of [#179](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/179) (they wait for its ontology half and
for [#187](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/187)), publishing the folder on the site, and a run over real data (there is
no ABox yet, [#22](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/22)).

## 2026-10-20 - Example images: DrawingSheet, one layout per Layout image, and the UC-03 reference classes

Implemented [#177](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/177) and [#164](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/164) in
`scripts/synthetic_example_images.py`. `DrawingSheet` gets three sheets (one, three and six layouts; the six-layout one mixes large and small
layouts, as a real sheet does), `Layout` gets three single-layout images (`Layout_02` to `_04`: plan, section, detail), and the four UC-03
classes each get a drawing note with the named part boxed. `Layout_01.png` is still drawn and committed (byte-identical to before) in a new
`ARCHIVED` registry, because an earlier release names it; it is no longer linked from `Layout`, and `DrawingSheet_02.png` is the same
picture. Verified: the image tests (84), the strict image validation (`ENFORCE_EXAMPLE_IMAGES=1`, `ENFORCE_ARCHIVED_IMAGES=1`), the version
impact (PATCH, annotation changes) and a look at the rendered images. Not verified: the rendering on the published pages. Changelog under
`[Unreleased]`.

## 2026-10-20 - Version-impact comment links each change to the PR diff

Implemented [#183](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/183). Each change in the comment now links to its line in the
PR's "Files changed" view (`.../pull/<n>/changes#diff-<sha256 of the path>R<line>`, `L<line>` on the old side for a removed term) as well as
to the file at the head commit. The anchor rule was checked against a real link from the user (SHA-256 of `docs/aec_geometry.ttl`). Two more
variables in both workflows carry the pull request number and the base repository (the fork flow's PR is in the base repository, the file in the
fork). Verified: 29 tests, and a run with `COMPAT_LINK_PR=180`. Not verified: GitHub opening the anchor for a line the diff does not show (an
unchanged first line of a term), or for a diff GitHub collapses as large; the file link is the fallback for both.

## 2026-10-20 - Version-impact comment names the changed annotation and links its line

Implemented [#181](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/181) in `scripts/compat_diff.py`: `annotation_details` names the
annotation behind an `ANNOTATION_CHANGED` (label, comment, example images; domain, range, superproperty of an annotation property),
`locate_lines` finds the term's line and each annotation's line by reading the Turtle text, and `to_markdown` renders a GitHub blob link
at the PR head commit. The classification and the bump are unchanged. Wired through `COMPAT_LINK_REPO` / `COMPAT_LINK_SHA` in
`compat-diff-comment.yml` and `pr-comments-fork.yml` (the fork flow points at the fork's repository). A removed term and a term whose line
is not found stay unlinked. Verified: 26 tests, and a run on the real `bboxXYXY` change gave a link to line 80. Not verified: the
comment on a live PR, and the fork flow. The lookup assumes the repository's Turtle style (the subject at the start of a line, the
rest indented); a different layout loses the link, not the report.

## 2026-10-20 - Navigation: Ontologies first, design decisions under Specification and use cases

Implemented [#176](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/176). The menu is Introduction, Ontologies, Specification,
Contribute. `docs/design-decisions/` moved to `docs/specification/design-decisions/` (suite-wide pages); the three UC-03 notes moved to
`UC-03/design-notes/` and the title-block review and field survey to `UC-01/design-notes/`. Files moved without redirects (decided by the
maintainer: nothing published cites the old addresses), so the old page addresses no longer open. Every internal link was rewritten;
`mkdocs build --strict` and `pytest tests` pass. The two repository paths in `src/aec_geometry.ttl` were replaced (the `bboxXYXY`
`rdfs:comment` now cites issue #91; changelog entry under `[Unreleased]`, an annotation change). Not verified: the rendered menu in a
browser (checked the built labels and order only). The use-case ORSDs were not re-versioned: no content changed.

## 2026-10-20 - Terminology: "drawing", not "sheet"

Recorded the maintainer's rule in `AGENTS.md` (ontology authoring conventions): say "drawing" for the thing ADIRO describes and
keep "sheet" for the paper format; `DrawingSheet` and the terms built on it keep their IRIs. Fixed the one line in the module
list that said "sheet". Not done: the other hand-written pages and the issues still say "sheet" in places; they are changed when
they are next edited. Whether `DrawingSheet` itself should be renamed is a separate, MAJOR decision, not made here.

## 2026-10-20 - Alert when a release or publishing workflow fails

Nothing reported the failed releases of 19 October ([#173](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/173)): the only
alert, in `verify-prior-versions`, depends on the deploy job that was skipped. Added `.github/workflows/alert-on-failure.yml`
(a `workflow_run` watcher of the docs deploy, `backup-version.yml` and the Release PR workflow) that opens one tracking issue per
workflow as the ADIRO Bot, comments while it keeps failing and closes the deploy and Release PR issues when a run passes.
The YAML parses; the workflow cannot run before it is on `main`, so the first real failure is the test. Decided: the snapshot
issue is closed by hand, because a success for one tag does not clear another. Not done: alerting on a failure that never
starts a run (a disabled workflow).
Also added a "Build status" column to the README (build & tests, release PR, snapshot, reasoning, and a count of open
`ci-alert` issues), each badge linking to its own section of `docs/contribute/build-status.md`, which explains what it
shows and what red means and links to the workflow's runs. The badge URLs were fetched from shields.io and render; the snapshot badge has no `branch=main`
because a snapshot started by a release reports the tag as its branch. Label `ci-alert` created on the repository.

## 2026-10-19 - Releases did not publish: CI pushes to `main` rejected by the ruleset

Investigated why the site and the README badges showed the previous versions after the 19 October cut ([#173](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/173)).
Cause: the ruleset "main PRs" (created 12:52 UTC, edited 13:02 UTC) requires a pull request and lists only a user as a bypass
actor, so the `Commit and push documentation` step and the five `Commit and push snapshot` steps are rejected with `GH013`.
The deploy is therefore skipped and `versions/` has no snapshot for any of the five releases. Verified from the run logs, the
site's `badges/aec_drawing_metadata.json` (still `4.0.1`) and the `versions/` listing. This change records the dependency in
`AGENTS.md`. Adding bypass actors (the ADIRO Bot, the admin roles, other apps) did not help: a re-run of `backup-version.yml`
for `aec_provenance-v1.0.1` was still rejected with `GH013`, because the default `GITHUB_TOKEN` (the GitHub Actions app)
cannot be a bypass actor. Fix: both workflows push with the ADIRO Bot app token (a bypass actor), and their commits carry
`[skip actions]`. Not verified until the PR is merged: that the app-token push is accepted (the workflow files on `main`
are what run).

## 2026-10-19 - Check existing issues and Discussions first

Add the rule "Look before you write" to `AGENTS.md` (team workflow) and the Claude Code skill
`check-existing-work`: search issues (open and closed), PRs and Discussions, and read the threads with their
comments, before a new task, when picking up an issue and before creating an issue or Discussion. The search
commands in the skill were run against this repository (issues, PRs and Discussions return hits; a Discussion
and an issue thread were read). The Cursor adapter inherits the rule through `AGENTS.md`. Docs-only change.

## 2026-10-19 - Merge with a merge commit only

Add the rule to `AGENTS.md` (contributor workflow, step 7): PRs are merged with a merge commit, never squashed or
rebased, the Release PR included. The reasons: squash and rebase discard the branch structure and rewrite the
hashes quoted in reviews, and the Release PR workflow (`release-pr.yml`) does not depend on the merge method (it
finds a merged cut from the declared version and tags `$GITHUB_SHA`). The repository settings were changed to
allow only merge commits (squash and rebase merging off). Docs-only change; no ontology touched.

## 2026-10-16 - Review changes to the UC-03 semantic references

Replace `hasSheetNoMention` / `hasLayoutNoMention` with `contains` and a typed mention, and rename the mention
classes `DrawingIdentifierMention` / `LayoutIdentifierMention` (an identifier is often alphanumeric, and `No`
reads as a negation). Mark the five new classes `isComputerVisionLabel`. Generalise `inlineAppearsOn` to
`appearsOnLayout` on `ReferenceExpression`. Write the composition rules in the provenance profile as validation
rules, not OWL axioms (open-world reasoning would infer an anonymous mention or merge distinct individuals);
the shapes are tracked in #168. Defer a bare layout-identifier reference class with #38 and #20. Tests and the
CQ 4.2 query lookup were tightened. Repository tests and ontology validation pass locally; the reasoning
check is not run locally.

## 2026-10-15 - Independent review corrections to the UC-03 export profile

Clarify that final accepted extraction branches determine expression admission and source geometry;
provisional/abstained observations stay in evidence. Keep accepted source number mentions when target
resolution fails. Require a distinct assembly activity for each execution, with actual timing and pinned
code/configuration. These are application-profile clarifications; no TTL axiom or release version changed.
Repository tests and strict documentation build are rerun for this follow-up.

## 2026-10-15 - UC-03 semantic occurrences and provenance profile

Port the approved semantic proposal onto current main, preserving later suite and annotation-tooling changes.
Add reference expressions, source number occurrences and direct accepted targets under #95; document the
batch/evidence profile under #96. Separate semantic resolution admission from precise navigation geometry:
unlocalisable reconstructed text blocks may retain an independently accepted sheet resolution without
invented geometry. Preserve existing graphical Layout relations and defer navigation vocabulary.

Parser, repository tests, regenerated documentation and strict site build passed locally.
HermiT consistency/unsatisfiable-class checks and ROBOT passed using an isolated official JRE;
the local environment initially lacked Java. Browser visual QA remains for review because no
browser surface was connected; generated HTML structure and strict links were checked. No private instance
data or client drawings are included in this repository. Module release versions remain unchanged.

# ADIRO worklog

A **running record of changes made to this repository by AI-assisted sessions** — what was done, how it was
verified, and what the next step is. It exists so that a change made in one session is legible to whoever picks
the work up next, without re-reading a transcript.

**Scope:** repo changes, and the external artefacts a repo change depends on (a GitHub Discussion published, a
YouTrack issue updated). ADIRO documentation authority now sits on GitHub — see the 2026-08-11 governance entry. Not a substitute for `git log` — this records *intent, verification and open
threads*, which commits do not carry.

## How to maintain this file

- **Newest entry first**, directly under this section.
- One entry per session or coherent change set. Keep the heading format: `## YYYY-MM-DD — <short title>`.
- Every entry states: the **issue** it belongs to, the **branch**, what **changed**, how it was **verified**
  (including anything that could *not* be verified, and why), and the **next step**.
- Record decisions that were *deferred or rejected*, not only work done — a rejected option is the most
  expensive thing to rediscover.
- When an entry's next step is completed in a later session, do not rewrite history: add the new entry and let
  the older one stand. Cross-reference by date.
- Keep it factual. If a gate was not run, say so plainly rather than implying it passed.

---

## 2026-10-17 — Rebase the UC-03 semantic profile after the text-field changes

**Issues:** [#95](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/95), [#96](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/96). **PR:** [#151](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/151). **Branch:** `codex/uc03-semantic-profile-20261015`.

**Changed:** rebased all four existing commits onto `main` at `8402f32`, including the merged text-field changes from [#163](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/163). Kept both sides of the metadata changelog conflict. The use-case index retains UC-01 v0.7 and UC-03 v0.6. The original tip, `b9c6533`, is preserved locally as `codex/backup-pr151-before-rebase-20261017`. No ontology changes beyond the existing branch and the updated base were introduced.

**Verified:** ontology validation; regenerated all six ontology documentation pages; 259 tests passed, one skipped; strict MkDocs build; enforced HermiT consistency/unsatisfiable-class and OWL 2 DL checks; ROBOT report found no violations. The source and test files match the automatic merge of the original branch and the new base. Existing missing-description and Pillow deprecation warnings remain.

**Next:** inspect remote checks on the updated PR before the maintainer's merge decision. Release versions and the deferred geometry/navigation scope are unchanged.

## 2026-10-16 — #162: rebased on `main`, YouTrack ID out of the commits, consumer-neutral wording ([#162](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/162))

**Branch:** `feat/162-labellable-text-fields`, rebased on `main` after [#165](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/165) (worklog conflict only: both entries kept, newest first) and force-pushed.

**Changed:**
- The two branch commits are reworded to carry only the GitHub issue number, as [#165](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/165) requires.
- Consumer-neutral wording, as [#165](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/165) requires: the changelog, the test docstring, `usage-of-restrictions-for-cardinality.md` and the 2026-10-15 entry below no longer name a downstream consumer, its display names or how it walks the graph. The changelog says that downstream consumers that derive labels from ADIRO may need adjustments, and the restrictions are justified by what they mean (the class names the properties it can carry).
- Review point on sub-property entailment: the claim that a `hasScale` query also returns `drawingScale` / `layoutScale` values now names its condition (with sub-property entailment). Without a reasoner a sheet's scale is read with `hasScale|drawingScale` and a layout's with `hasScale|layoutScale` (changelog, UC-01).
- Where a scale is printed, decided by the author: `drawingScale` is the scale of the sheet as a whole, usually in the title block and also in a general note outside any layout (judged from context at extraction, not by the ontology). A layout's scale is **not** copied into `drawingScale`: a sheet can gain layouts, and a scale copied from the first one detected would stop being true. A layout that prints no scale gets no `layoutScale`; "NTS" / "As shown" are recorded verbatim. The `drawingScale` and `layoutScale` comments and hints say so; UC-01 gets a "where a scale is printed" table in §2.2, CQ 1.4–1.7 (the scale that applies to a layout, sheets with no scale, layouts whose scale cannot be determined, layouts at a different scale from their sheet), the SPARQL for CQ 1.3–1.7 in §5, and the traceability rows. The fallback to the sheet's scale for a layout without one is a query result ("assumed from sheet"), never an asserted value.
- Review point on `ScaleField`, taken in this PR: `aprov:mapsToFieldProperty` of `ScaleField` is now `:drawingScale`, not `:hasScale`. `ScaleField` belongs to `TitleblockFieldScheme`, which covers title-block fields only, and a scale extracted from the title block is the sheet's. Mapping it to the parent left the labelled `drawingScale` never populated by extraction and let one fact be recorded under two properties. The reason given on 2026-10-15 (`aprov:assertedBy`'s comment cites a layout-corner scale) is an illustration in another module, not a use of `ScaleField` by a layout. Two new rule tests in `tests/test_labellable_text_fields.py` check that every labelled `DrawingSheet` property is the promotion target of a title-block field kind and that none is promoted to `hasScale`; both failed before the change, on the assertion. `compat_diff.py` reports no change for the mapping.
- Rule test (review): `test_every_labelled_datatype_property_is_named_by_a_restriction_on_its_owner` finds every datatype property marked `isComputerVisionLabel true` in the graph and checks that its owner class names it in a restriction, so a labelled property added without one fails; a second test adds one in memory and checks that the rule catches it.
- Review question "why these six": the selection rule is written in `usage-of-annotation-properties.md`. A datatype property is marked when a use case needs the printed field located on the drawing, not only its value read, decided per use case; `sheetSize`, the revision fields and the dates stay unmarked until a use case needs to locate them. No new property is marked here.
- Review question on `sheetSize`: its comment and `skos:altLabel "drawing size"@en` say why it keeps "sheet"; the UC-01 row and history note it. "Drawing size" is not added as a term.
- Review point on `UC-01/uc01-merged-for-visualization.ttl` and UC-01's v0.3 history line: checked. The visualisation file is a snapshot aligned with ORSD v0.3 (it has no `layoutIdentifier` / `layoutTitle`, and `hasScale` still has the pre-widening domain), so its content is not updated; a header comment now says so. The UC-01 line is a v0.3 history entry and is left as written.

**Deferred:** the scale in a layout's own caption has no field kind (it is not a title-block field), and a scale outside the title block may be the sheet's (a general note) or a layout's, which only the context decides. The maintainer decided on [#166](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/166) that no layout-caption field kind is added for now (option C: no use case needs promotion yet, and `layoutIdentifier` and `layoutTitle` have no field kind either); a new scheme for layout-caption fields, not a widened `TitleblockFieldScheme`, is the route if one is needed. The `aec_provenance` `assertedBy` comment, which cited a layout-corner scale, is reworded in this PR (a sentence, with an `[Unreleased]` entry in `changelogs/aec_provenance.md`), so this PR touches `aec_provenance` as well as `aec_drawing_metadata`. The issue lists `TitleblockFieldScheme` as out of scope: only an existing mapping is re-pointed, at a property this PR adds, and no field kind is added or renamed.

- Second review round: the "which properties are marked" paragraph names UC-03 (and no longer says "identity fields"; the detection method stays private); CQ 1.3 and CQ-I 2 state that they return only sheets with a sheet-level scale; the `assertedBy` example in `aec_provenance` is reworded, with an `[Unreleased]` entry. `compat_diff.py`: `aec_provenance` 1 change (`ANNOTATION_CHANGED` on `assertedBy`, PATCH, next version 1.0.1); `aec_drawing_metadata` 14 changes, as before.

**Verified:** `uv run python scripts/validate_ontology.py` `[OK]`; `uv run python scripts/generate_docs.py` 6/6 (the pyLODE page, `.ttl` and ontology page carry the new wording); `uv run --with pytest pytest -q` 252 passed, 4 skipped; `uv run mkdocs build --strict` OK. The five UC-01 scale queries were run once with rdflib, without a reasoner, on a small example (the script is not kept in the repository). **Not run:** `scripts/run_reasoning.sh` (no local Java; the PR's reasoning check covers it).

**Next step:** the reply to the second review round; [#166](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/166) is closed by the maintainer once the decision is recorded.

## 2026-10-16 — AGENTS.md: no YouTrack IDs in commits or branches, review labels, consumer wording

- Paragraph 4 of the PR-description rules now also covers commit messages and branch names: they carry the GitHub issue number, never a YouTrack ID (the YouTrack copy is an internal mirror, never edited; an internal issue linked to public work is not referenced). 25 earlier commits on `main` carry `RES-` IDs; history is not rewritten.
- "Downstream label consumers": the instruction to coordinate with the maintainers of a named pipeline is replaced by "say in the changelog that downstream consumers may need adjustments", without naming a consumer, its configuration or display names.
- "Reviewing a pull request": a finding verified by reading the code needs no confidence label; only *reproduced* and *suspected* are written.
- Not verified: nothing to run (documentation only). The same wording still has to be carried into the team's `tools:orientation` and `tools:public-repo-hygiene` skills (separate repository, not changed here).

## 2026-10-15 — Labellable text fields: `layoutScale`, `drawingScale`, and six properties marked as labels ([#162](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/162))

**Branch:** `feat/162-labellable-text-fields`, based on `main` at `2ff0acc`. Not committed yet.

**Changed:**
- `src/aec_drawing_metadata.ttl`: new `layoutScale` (domain `Layout`) and `drawingScale` (domain `DrawingSheet`), both `rdfs:subPropertyOf :hasScale`, range `xsd:string`, with a comment and an `extractionHint`. `isComputerVisionLabel true` on `drawingIdentifier`, `drawingTitle`, `drawingScale`, `layoutIdentifier`, `layoutTitle`, `layoutScale`; `hasScale` unmarked and otherwise unchanged. One "can have" restriction per property (`owl:minQualifiedCardinality 0`, `owl:onDataRange xsd:string`) on `DrawingSheet` and `Layout`. `isComputerVisionLabel`'s comment now covers "class or datatype property" (and the section comment above it says so); `isComputerVisionOptionalLabel`'s comment is left about classes, since no property carries it. `layoutTitle`'s extraction hint now says `layoutScale '1:5'` instead of `hasScale`.
- `changelogs/aec_drawing_metadata.md`: `[Unreleased]` Added (the two properties; the restrictions) and Changed (the annotation's scope, the six labels and the note that downstream consumers may need adjustments; the hint).
- `tests/test_labellable_text_fields.py`: the six are labelled datatype properties of their owner with range `xsd:string`, each named by a min-0 `owl:onDataRange xsd:string` restriction on the owner, and `hasScale` is unlabelled and the parent of both scales.

**Decided here:**
- `:ScaleField aprov:mapsToFieldProperty :hasScale` is **left as it is**. The field kind is not only a title-block field: `aprov:assertedBy`'s comment uses it for a scale asserted by the title block *and* by a layout corner, told apart by the asserting region, so mapping it to `drawingScale` would be wrong for the layout case. `hasScale` remains correct for both, and the issue puts `TitleblockFieldScheme` out of scope. A region-aware promotion (title block → `drawingScale`, layout → `layoutScale`) would be a separate issue. **Reversed in review on 2026-10-16** (see that entry): `ScaleField` is a title-block field, so it maps to `drawingScale`.
- `hasScale`'s comment does not mention the two sub-properties (the brief and the issue keep it unchanged). Adding one sentence pointing at them would be an annotation-only (PATCH-level) change if a reviewer asks for it.
- No script or test assumes `isComputerVisionLabel` is only on classes: `compat_diff.py` reads the flags on every term kind (it reports the four existing properties as `LABELLING_CHANGED`), and ttl2md renders the annotation and the `onDataRange` restrictions on a property's and a class's page (checked by rendering the module). Nothing changed there.

**Verified:** `uv run python scripts/validate_ontology.py` (also with `BASE_REF=origin/main`) — every module `[OK]`, only the standing facade #87 warning. `compat_diff.py --markdown --base-dir <main's src>` (as the PR comment workflow runs it): `aec_drawing_metadata` 13 changes, MAJOR-level — 6 `RESTRICTION_ADDED`, 4 `LABELLING_CHANGED`, 2 `TERM_ADDED`, 1 `ANNOTATION_CHANGED`; next version 5.0.0, as before this change. `compat_diff.py` (warn mode): no inconsistency. `uv run --with pytest --with pillow python -m pytest tests -q` 221 passed, 1 skipped; ttl2md tests 30 passed. **Not run:** `scripts/run_reasoning.sh` (HermiT + ROBOT DL profile) — no Java on this machine; the PR's reasoning check is the first run. Docs not regenerated (a later step), hand-written specification not updated (a later step).

**Deferred to the maintainers (open questions in the issue, implemented here with the issue's proposed defaults):**
1. Restriction form — `owl:minQualifiedCardinality 0` (adds only the class-to-property edge), rather than `someValuesFrom` (too strong) or `maxCardinality 1` (an unneeded constraint), or no restriction (the class would not name the property).
2. Annotation scope — `isComputerVisionLabel` extended to datatype properties, rather than a separate annotation for text fields.
3. Version impact — `LABELLING_CHANGED` and `RESTRICTION_ADDED` are potentially breaking (MAJOR unless review says otherwise); `[Unreleased]` is already MAJOR because of the [#141](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/141) rename, so this adds no further bump if released together.
4. `hasScale` kept, not deprecated, domain unchanged; narrowing it would be a `DOMAIN_CHANGED` in its own issue.

**Docs regen and spec sync (same day):** `src/aec_drawing_metadata.display.json` got diagram positions for `drawingScale` and `layoutScale` (next to `hasScale` / `layoutTitle`); `uv run python scripts/generate_docs.py` then changed only the `aec_drawing_metadata` generated files under `docs/` (page, pyLODE HTML, `.ttl`, `.display.json`). UC-01 is now v0.7 (MAJOR in substance, attributes added; 0.x draft): `drawingScale` / `layoutScale` added to the attributes table, FR 1 derived terms and traceability matrix, `hasScale` CQs left as they are (valid by sub-property entailment); `use-cases/README.md` rows updated. UC-03 needed no change (`layoutIdentifier` / `drawingIdentifier` are unchanged apart from the label flag). `usage-of-annotation-properties.md` and `usage-of-restrictions-for-cardinality.md` (the `owl:onDataRange` form) amended in place. `validate_ontology.py` OK, `mkdocs build --strict` OK, `pytest tests` 221 passed, 1 skipped. Remaining: open the PR (`Closes #162`).

**Next step:** open the PR (`Closes #162`), get the maintainers' answers to the four open questions in the issue, and check the reasoning CI (no local Java).

## 2026-10-15 — The two logos are shrunk (PR [#161](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/161))

- `docs/img/favicon.png` 1254 px, 888 KB → 256 px, 45 KB (site logo and favicon); `docs/img/adiro_banner.png` 1254 px, 1.2 MB → 640 px, 376 KB (shown at 320 px, so 2x for high-density screens). Same names, so no reference changed.
- Verified: `tests/test_diagram_colors.py` (brand colours read from the favicon) passes. Not looked at in a built site.
- Left for the author: whether `docs/brainstorming/ontology_modeling-object_properties.md` is obsolete; trimming old worklog entries.

## 2026-10-15 — The nine unlinked facade images are removed; the git history is left as it is ([#149](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/149))

**Decided (maintainer):** (3) the nine images under `docs/img/aec_facade_domain/` are removed, now that the synthetic curtain-wall sections of [#152](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/152) cover the same terms; (4) the git history is **not** rewritten: it would take too much effort and the images were open source.

**Changed:** `docs/img/aec_facade_domain/` deleted (nine PNGs; no term, page, script or archived release referenced them, checked by search). `docs/img/` keeps the banner and the favicon. No takedown entry: they were never an `exampleImage` value of any term.

**Verified:** a search for any reference to the folder or to its file names finds none outside this log. **Not verified:** the published site still serves them at the old addresses until the next deploy removes them.

**Next step:** with this merged, #149 is complete (steps 1 and 2 in #150 and #153, 3 here, 4 decided).

## 2026-10-15 — `exampleImage` becomes a sub-property of `foaf:depiction` ([#157](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/157))

**Branch:** `feat/157-foaf-depiction`, based on `main` after the [#154](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/154) PR merged.

**Changed:**
- `src/aec_drawing_metadata.ttl`: `@prefix foaf:`, `foaf:depiction a owl:AnnotationProperty` (with a label, so ROBOT's `missing_label` stays quiet) and `:exampleImage rdfs:subPropertyOf foaf:depiction`. FOAF is not imported.
- Guard 1, `scripts/validate_ontology.py` (`find_foaf_problems`): an error if a module imports FOAF or types `foaf:depiction` as anything but an annotation property; `tests/test_foaf_guard.py`.
- Guard 2, `scripts/run_reasoning.sh`: ROBOT `validate-profile --profile DL` over the merged modules. Found while testing: HermiT through ROBOT does **not** notice the punning (reason exit code 0 with FOAF's object property merged in), so the profile check is needed. The profile report also lists 181 standing "Use of undeclared ..." violations (SKOS and DCTERMS annotation properties, `skos:Concept`, `xsd:date`): a backlog of missing declarations, not punning. Those lines are filtered out; any other violation (here "Cannot pun between properties") is added to `reason.out`, fails the reasoner gate and shows in the QC comment. Declaring the SKOS / DCTERMS terms would let the filter go; not done here.
- `scripts/compat_diff.py`: a changed super-property of an **annotation** property is an `ANNOTATION_CHANGED` (PATCH), not a `SUPERPROPERTY_CHANGED` (MAJOR), like its domain and range (the spec line and a test updated). The new term `depiction` counts as `TERM_ADDED`; the module is MAJOR anyway because of the labelling rename pending since #141.
- Guidance page (a section on the standard property and on not importing FOAF), `AGENTS.md`, changelog.

**Verified:** `run_reasoning.sh` clean (rc 0, ROBOT report "No violations found"); with a FOAF `owl:ObjectProperty` injected into `src/` the script exits 1 under `ENFORCE=1` and names the three "Cannot pun" violations (the injected file removed afterwards); full pytest run. **Not verified:** the CI run of the reasoning workflow with the new step.

**Not done:** the claim in the issue that OMO / Cell Ontology use `foaf:depicted_by`-style declarations was taken from the request, not checked.

## 2026-10-15 — Archived releases keep their example images; a takedown serves a placeholder ([#154](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/154))

**Branch:** `feat/154-archived-example-images`, based on `feat/151-more-synthetic-images` (the [#152](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/152) PR, unmerged when this was written).

**Changed:**
- `scripts/example_images.py`: a removed term's image stays where it is (no `deletedAfterV…/` folder, no move); the unused-file check accepts a file that an archived release names (`snapshot_values` reads every `versions/<module>/*/<module>.ttl`, also the earliest ones, which declare the property under the Pages host and hold relative IRIs resolving to site paths). New findings: `archived-missing` (an address an archived release names that no file, rename or takedown would serve; advisory for the first release cycle, blocking once `ENFORCE_ARCHIVED_IMAGES=1` is set in `validate-ontology.yml`: flip it after the first Release PR passes with it), `name-reused` (a name an archived release gives to another term; blocking), `takedown-reuse` (a current file with a taken-down name; blocking), `takedown-placeholder` (a version with no placeholder; blocking), `takedown-version` (advisory).
- `takedowns.txt` lines are `<path> <reason> after=<x.y.z>`; `stage()` serves the placeholder `removed/after-v<x.y.z>.png` at each taken-down path, also a legacy site path (`docs/img/aec_drawing_ontology/` is git-ignored), and a rename no longer serves a taken-down name again. The twenty #149 entries carry `after=4.0.1`.
- `scripts/synthetic_example_images.py` draws the placeholder per removal version; `scripts/check_prior_versions.py` fetches every example image an archived release names after a deploy (image content type; the placeholder at a takedown), with retries, as it does for display configs.
- The bot's "removed term's image still in place" suggestion is gone (a removed term's image now stays, so there is nothing to ask).
- Guidance page, `AGENTS.md`, `assets/README.md`, tests (`tests/test_archived_example_images.py`).

**Verified:** full pytest run (245 tests with matplotlib and Pillow), `validate_ontology.py` (no example-image finding: all 80 archived values of `aec_drawing_metadata` are covered), `stage()` into a temporary folder (the legacy paths get the placeholder). **Not verified:** the post-deploy check against the live site (first run after the next deploy); `mkdocs build --strict`.

**Left for later:** a hash manifest per release to catch an image replaced in place under the same name.

## 2026-10-15 — Synthetic example images for more terms ([#152](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/152))

**Branch:** `feat/151-more-synthetic-images`, based on `main` once #148 and #150 had merged. Extends [#149](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/149).

**Changed:**
- `scripts/synthetic_example_images.py` now draws 30 images in four modules (the registry `DRAWINGS` is keyed by module; the output root is `assets/`). New: `KeyPlan`, `Perspective`, `Layout` (one sheet with three labelled layouts) in `aec_drawing_metadata`; `Dimension`, `Grid`, `ReferenceSymbol` in `aec_common_symbols`; `ISection`, `CHS`, `RHS`, `SectionChannel`, `TopHat` in `aec_domain_common`; `DGU`, `MineralWool`, `Transom`, `Gasket`, `Sealant`, `Bracket`, `ShelfAngle`, `Firestop` (one curtain-wall section at a slab edge, the term filled red) and `Mullion` (plan section) in `aec_facade_domain`. The palette went from 16 to 32 colours (a thin red part was quantised to brown), so the ten earlier PNGs changed bytes, not content.
- The four TTLs link them with `exampleImage` and an `img:` prefix per module. `rdfs:comment` added to `Mullion`, `Transom`, `MineralWool`, `Sealant`, `Bracket`, `ShelfAngle`; `DGU`'s comment (it repeated its label) rewritten.
- Changelogs of the four modules, `AGENTS.md` and `assets/README.md` (all modules' images are synthetic), tests made per-module.

**Decided / left out:** no image for `Note` (a superclass), `DrawingRevision` (a revision cloud would overlap `RevisionTable`), `Column`/`Beam`/`Slab` (generic), nor the abstract and metadata classes. `SingleGlazing` (named earlier in the discussion) is not a class of the suite. The nine unlinked images in `docs/img/aec_facade_domain/` are not removed: that is still the maintainers' decision on #149, now possible without losing coverage.

**Verified:** full pytest run (229 passed, with matplotlib and Pillow), `validate_ontology.py` (no example-image finding), `compat_diff.py` (only ANNOTATION_CHANGED for the new comments and images), `generate_docs.py` rerun (pyLODE HTML left as committed), every new image viewed. **Not verified:** `mkdocs build --strict` (skipped, memory); the staged copy in the deploy job.

**Next step:** merge the PR; then the maintainers decide the nine facade images and the git history on #149.

## 2026-10-14 — Take down the example images that broke the convention, and replace them ([#149](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/149))

**Branch:** `feat/149-synthetic-example-images`, stacked on `feat/145-example-image-convention` (PR #148, unmerged when this was written). It is the migration PR of [#145](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/145) decision 4, changed in scope by what was found.

**Found:** opening the twenty linked images before moving them showed that 18 of 20 are unredacted third-party drawings (firm logos, professional seals and names, client and project names and addresses, job numbers, CAD file paths in the margin, and in several a copyright notice that prohibits reuse); the other two are old title blocks, partly blacked out. None is cropped to the part it illustrates (the red box marks the part on a whole sheet), five are over 500 KB, and none has a recorded source. The nine unlinked images in `docs/img/aec_facade_domain/` are curtain-wall detail drawings with project drawing numbers, system codes and contractor references (five opened, four are the same family): source unknown, not taken down, left for review.

**Changed:**
- The twenty images are deleted from `docs/img/aec_drawing_ontology/`; their values are dropped; each old path is recorded in `assets/aec_drawing_metadata/exampleImage/takedowns.txt` (the reason codes are indicative).
- `scripts/synthetic_example_images.py` (new, tested): draws ten synthetic example images with fictional content (a title block in two layouts, revision table, legend, plan, section, elevation, detail, schedule, notes), 3 to 16 KB each, no embedded metadata, cropped to the content. They are committed at `assets/aec_drawing_metadata/exampleImage/<LocalName>_NN.png`, and `src/aec_drawing_metadata.ttl` links them with an `img:` prefix. The example-image checks now pass with no finding. The old image URLs no longer resolve, so the pages of earlier releases show no image for these terms (the changelog says so).

**Not done:** a decision on the nine facade images; a decision on the git history (the files remain in it: rewriting a public history affects forks, tags and releases, and is for the maintainers and whoever handles rights); a better set of images (the synthetic ones are plain, and are meant to be improved by editing the script).

**Verified:** full pytest run with and without matplotlib and Pillow (the new tests skip without them), `validate_ontology.py` (no example-image finding, no error), every generated image viewed. **Not verified:** the staged copy in the deploy job (first deploy that carries an image).

**Next step:** merge #148 first, then this; share the review list with the team.

## 2026-10-14 — The example-image convention ([#145](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/145))

**Branch:** `feat/145-example-image-convention`. The decisions are in the issue; this entry is what was built and what was not.

**Changed:**
- `scripts/example_images.py` (new, tested): the convention's checks (value is an absolute `https` IRI in `<module>/exampleImage/`, file name `<LocalName>_NN.<ext>` with a lower-case png/jpg/webp extension and characters valid in a prefixed name, file exists, orphans, case clashes, size 250 KB advised / 500 KB blocking, 1600 px, embedded metadata read from PNG/JPEG/WebP headers, rename entries, the 100/250 MB budget) and the build step `stage`, which copies `assets/<module>/exampleImage/` into `docs/<module>/exampleImage/`, serves each old name of `renames.json` as a copy, and skips takedowns. `generate_docs.py` calls it (replacing its unused `src/images` hook); `docs/*/exampleImage/` is git-ignored so the images are committed once.
- `validate_ontology.py` reports the checks, one message per kind with the guidance link: advisory for value and name findings (the older values), blocking for limits on files, and `ENFORCE_EXAMPLE_IMAGES=1` makes all of it blocking.
- `pr_guidance.py`: a **caution** registry (`Caution`, `cautions()`, red `[!CAUTION]` alert at the top; the first entry is removing or renaming `exampleImage`), a **Suggestions** level for issue types (an example image for each new class, linking the guidance page), and a required finding for the images of a removed term still in place. A caution or a suggestion alone posts the comment.
- `compat_diff.py`: `exampleImage` values count with the labels and comments, so a change of images is an annotation change (PATCH). A domain or range change on an **annotation property** is also an annotation change now (found on this PR's own version-impact comment: adding the range to `exampleImage` was reported as `RANGE_CHANGED`, potentially breaking, although an annotation property's range has no logical effect); object and datatype properties are unchanged.
- The `exampleImage` declaration in `aec_drawing_metadata`: `rdfs:range xsd:anyURI` and the convention in its comment, ending with "How to add an image: see https://w3id.org/adiro/contribute/example-images/". New page `docs/contribute/example-images.md` (linked from the contribute index), `assets/README.md`, the AGENTS.md bullet, the `[Unreleased]` changelog entry.

**Not done (decision 4):** the migration of the existing images and values (the 20 values still point at `…/adiro/img/aec_drawing_ontology/…` and the files are in `docs/img/aec_drawing_ontology/`), so the QC comment shows an advisory finding until then. The `img:` prefix is not declared in the TTL yet, for the same reason (an unused prefix is a finding). The page link in the declaration works once this is deployed.

**Verified:** full pytest run, `validate_ontology.py`, `mkdocs build --strict`, the bot run against a scratch repository. **Not verified:** the rendered caution and suggestions on GitHub (the next PR run shows them), and the staging in the deploy job (it runs in `generate-docs`, before `mkdocs build`, so the images exist when the site is built).

**Next step:** the migration PR (move `docs/img/<folder>/` to `assets/<module>/exampleImage/`, rename to `<LocalName>_NN`, add `renames.json` for the old names, add the `img:` prefix and switch the values); then `ENFORCE_EXAMPLE_IMAGES=1`.

## 2026-10-13 — Rename the labelling annotations ([#141](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/141), step 2 of [#89](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/89))

**Branch:** `feat/rename-labelling-annotations`, stacked on `fix/89-public-prose-and-guard` (PR #139, unmerged when this was written).

**Changed:** `labellableRoot` → `isComputerVisionLabel` and the tool-named property → `isComputerVisionOptionalLabel` in `src/` (all four modules that used them), the `.display.json` files and the two visualisation files under `docs/specification/use-cases/`. The names say which application they serve; another application gets its own pair (decided by the maintainer: qualifier in the name, not a context-valued property). The old properties are removed from `aec_drawing_metadata` rather than deprecated (maintainer decision, 2026-10-14: the never-delete rule is relaxed for annotation properties when the removal is justified, now stated in `docs/contribute/versioning/index.md`; the compat diff reports them as `TERM_REMOVED`, MAJOR). Released snapshots under `versions/` still declare them. All values are unchanged, including the explicit `false` on the eleven discipline classes of `aec_domain_common`.

**Compat diff:** the classifier did not look at annotation values, so the rename showed as MINOR for one module and nothing for the other three. New delta `LABELLING_CHANGED` (potentially breaking, so MAJOR): a boolean flag of the metadata namespace added, removed or changed on an existing term. All four modules require MAJOR with no override in `config/release_overrides.json`. Spec, report schema and tests updated.

**Rejected:** an implication "an optional label is labellable" with a validator check (first built, then removed: the old property meant "shown as an attribute", so the eleven discipline classes are optional labels that are deliberately not labellable; the implication contradicted real data); `rdfs:subPropertyOf` between the two; a context-valued property (`labellableIn` with annotation-context individuals), judged too complex to settle now; an override in `release_overrides.json`.

**Verified:** full pytest run, `validate_ontology.py`, `scripts/run_reasoning.sh`, `compat_diff.py` (MAJOR x4). **Not verified:** the annotation pipeline reading the new names.

**Left alone:** `SS/` (superseded, never edited).

**Decided:** `isComputerVisionOptionalLabel` is the right name for the discipline classes (maintainer): once a layout is identified it can be qualified as an architectural, engineering or other layout by picking a discipline. Recorded as the example in `usage-of-annotation-properties.md`. **Open:** the pipeline switch date.

## 2026-10-14 — Required improvements: group findings by issue type ([#144](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/144))

**Branch:** `feat/140-archive-display-config` (same PR as #140, at the maintainer's request).

**Changed:** `scripts/pr_guidance.py` no longer writes one bullet per term. A finding is a `(kind, item)` pair; `kinds(repo)` is the registry (title, advice, noun per issue type: no definition, shared label, removed module, missing changelog, unused prefix, unused import, closing keyword not linked) and `render` says each type's advice once, then lists the items, collapsed behind `<details><summary>Show the N terms</summary>` when there are more than `COLLAPSE_OVER` (5). A new check adds one `Kind`; an unregistered kind is an assertion error, not a silent drop. Items keep the module and the line link.

**Not changed:** the QC comment (the Important checks table), which already groups by module.

**Verified:** full pytest run (158 passed) with new tests for grouping, the 5/6 boundary, ordering, the unregistered-kind error and every registered kind rendering; the script run against a scratch repository with 7 undescribed terms (collapsed group, single changelog item, previews). **Not verified:** the rendered comment on GitHub (the next PR run shows it).

## 2026-10-14 — Archive each release's display config next to its TTL ([#140](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/140))

**Branch:** `feat/140-archive-display-config`.

**Changed:** `scripts/archive_display_config.py` (new, with tests): `archive` copies `src/<module>.display.json` as it was at the release tag into `versions/<module>/<semver>/`; `backfill` does the same for the existing archives (the tag when there is one, else the commit that archived the TTL, else the current config). `backup-version.yml` calls `archive` for each new release. The deploy workflow now publishes `*.display.json` from `versions/` as well as `*.ttl`. The post-deploy check (`check_prior_versions.py`, job `verify-prior-versions`) also requires every archived config to answer 200 with JSON at `w3id.org/adiro/<module>/<semver>/<module>.display.json`, retrying like the priorVersion check. All 18 existing releases are backfilled (14 from their tag, 4 from the commit that archived their TTL; none needed the current config).

**Decision:** the tracking issue is renamed "Published release IRIs and display configs do not resolve" (maintainer, 2026-10-14; no issue with the old title was open). The four untagged releases take their config from the commit that archived their TTL, not the current config: the current one describes terms and layout the release never had.

**Verified:** full pytest run (153 passed), every archived config parses as JSON. **Not verified:** the workflow changes themselves (no release was cut; `backup-version.yml` is exercised by the next release or by `gh workflow run backup-version.yml -f tag=<tag>`), and that the published URLs answer 200, which only the post-merge deploy shows. The viewer side (it also looks for the config in the wrong place for a version IRI) is alelom/OntoCanvas#136.

**Next step:** after the deploy, open `…/ADIRO/aec_drawing_metadata/4.0.0/aec_drawing_metadata.display.json`; then close the loop on #136.

## 2026-10-13 — Public repo: internal tool name out of the prose, and a guard ([#89](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/89))

**Branch:** `fix/89-public-prose-and-guard`. Steps 1 and 3 of the issue; step 2 (the rename) is open.

**Changed:** the tool name is gone from `AGENTS.md`, the published design and versioning pages, the UC-01 merged visualisation file's property definition, `scripts/run_reasoning.sh`, the released changelog entries and this worklog (history kept, wording made generic). `AGENTS.md` no longer cites the internal KB article or the pipeline's rule names; it keeps the behaviour (the label text comes from the IRI local name, `rdfs:label` only for enumeration values). New `find_internal_names` in `scripts/validate_ontology.py`: a match in a hand-written file is a blocking error and shows as a "public-repo names" row in the QC comment. The names are assembled from parts so the guard's own source does not hold them. `versions/` and generated pages are not scanned. The one identifier that still carries the name is on an allow-list until it is renamed.

**Not done:** step 2, renaming the published property (MAJOR for `aec_drawing_metadata` and a bump for `aec_domain_common`, deprecate-then-replace, snapshots untouched), which needs a name and the pipeline maintainers; and the generated pages and snapshots that still show the identifier.

**Verified:** full pytest run (144 passed), `validate_ontology.py` clean. **Next step:** decide the replacement name; then the rename PR also empties the allow-list.

## 2026-10-13 — AGENTS.md: reviewing a pull request, and issue first then PR ([#137](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/137))

**Branch:** `docs/agents-pr-review-and-issue-first`. Internal tracker item: MAN-37.

**Changed:** `AGENTS.md` gains "Reviewing a pull request" (in-depth review, minor/medium/major labels with an ontology-specific note, findings first, no repetition of the description or bots, public-repo disclosure rule, one review under the reviewer's account signed as the agent, `COMMENT` event) and the issue-first paragraph now says the PR that closes the issue follows. Written generically: no internal tool, client or tracker names. The `pr-review-feedback` skill still fits (it covers answering a review, the new section covers giving one), so it is unchanged.

**Not done here:** the register row in the team plugin repo (`docs/intentional-duplication.md`), which is the second PR of the task.

**Verified:** `mkdocs build --strict`. AGENTS.md is not published. **Next step:** the register PR.

## 2026-10-13 — How to pin a version when labelling data ([#121](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/121))

**Branch:** `docs/pin-a-version-guide`.

**Changed:** `docs/contribute/versioning/index.md` gains "Pinning a version when you label data": which IRI to use when labelling data, referring to a concept and importing a module, and where to get each. Point 4 of the issue, and the part of point 1 that #125 left.

**Decision:** a term has one unversioned IRI in ADIRO, so there is no "pinned term IRI" to copy; the version is pinned at module level by recording the module's versioned IRI with the data. That removes the per-term "copy pinned IRI" proposal (point 2). Not done, and left to the viewer-side work (alelom/OntoCanvas#128): copy buttons on the module page, the pinned IRIs in GitHub Release notes, a pinned column in the ontologies index.

**Verified:** `mkdocs build --strict`. **Not verified:** the rendered table layout.

**Next step:** none for ADIRO; #121 is closed by this PR.

## 2026-10-13 — Remove the unused `aec_common_symbols` import; classify import changes ([#134](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/134))

**Branch:** `fix/unused-common-symbols-imports`.

**Changed:**
- `src/aec_domain_common.ttl` and `src/aec_facade_domain.ttl` no longer `owl:imports` `aec_common_symbols` (neither uses one of its terms). Nothing in the suite imports `aec_common_symbols` now.
- `scripts/compat_diff.py`: an added or removed `owl:imports` is `IMPORTS_CHANGED` (non-breaking, PATCH). It was unclassified, so an imports-only change produced no release. Spec, report schema, versioning index and release-process updated; the old test that asserted "imports alone are no delta" is replaced.
- Changelog `[Unreleased]` entries for both modules; generated docs regenerated (dependency diagrams, landing page).
- Hand-written: UC-01 ORSD v0.5 → v0.6 and UC-03 ORSD v0.4 → v0.5 (§7 diagram corrected: it drew a linear chain through `aec_common_symbols` that was never the import graph; MINOR), the use-case README rows, and the import lines of the early modularization page.

**Versioning:** both modules already have a pending PATCH (`owl:priorVersion`), so one cut gives 2.0.1 → 2.0.2 each; two PATCH-level changes in one release are one increment.

**Verified:** full pytest run (139 passed), `validate_ontology.py` (the two unused-import warnings are gone), `mkdocs build --strict`. **Not verified:** the reasoner (`run_reasoning.sh`, left to CI), and the rendered page layout of the changed spec pages.

**Left alone:** `docs/aec_drawing_metadata.html` regenerated with only pyLODE ordering noise, so not committed.

**Next step:** merge before Release PR #127 is merged, so the change rides in the same cut.

## 2026-10-13 — The Release cut PR lists the merged PRs behind the release ([#132](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/132))

**Issue:** [#132](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/132). **Branch:** `feat/release-pr-merged-prs`. The maintainer asked for the Release PR to list every
PR that goes into the release, kept current as more PRs merge while it is open.
**Changed.** `scripts/prepare_release.py`: `merged_changes` gathers, per module, the PRs (or bare commits) that changed its ontology file since its last tagged
release, by reusing `release_notes.collect_changes` with the range ending at `HEAD` (the release is not tagged yet), and `body` renders a "Pull requests in this
release" section between the bump table and the checklist. A first release, or a previous release that was never tagged, says there is no list. `release-pr.yml`:
the "Plan the next release" step gets the bot token for the `gh api` lookups. **No new update mechanism was needed:** the workflow already rebuilds the description
from `main` and edits the PR on every push to `main`, so a PR merged while the Release PR is open appears on the next rebuild. A PR that changed several modules
is listed under each. Docs: `release-process.md`, `AGENTS.md`. **Verified:** 117 tests (new: the section, the empty and no-list cases, the gathering, `_tag_exists`
against a real git repo) and the real description generated from the repository today: each of the four pending modules lists
[#123](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/123). **Not verified:** the bot's rebuilt description on GitHub (it is rebuilt on the next push to `main`
after this merges), and the token's access to the PR lookups from the workflow. **Next step:** after the merge, open the rebuilt Release PR and check the list.

## 2026-10-13 — QC comment: findings inside the table, ROBOT by rule, no internal IDs ([#130](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/130))

**Issue:** [#130](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/130). **Branch:** `feat/qc-comment-table`. The maintainer asked for the `<details>` of each
finding to sit inside the "Repo-specific checks" table, and for a review of the rest of that comment.
**Changed.** `validate_ontology.py` `write_markdown`: each row has plain right-aligned Errors and Warnings counts and a separate left-aligned Findings column with one `Show` dropdown (errors, then warnings; the status icon is tied to the module name with a non-breaking space so a wide Findings cell cannot split them; the layout was checked by rendering the comment through GitHub's Markdown API and a GitHub stylesheet) (a `<details>` in the cell;
findings are escaped, since an IRI in angle brackets would be swallowed as an HTML tag and a pipe would end the cell), and the separate "Details" block is gone.
The undescribed-terms warning links the backlog ([#87](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87)) and says how to list every term.
New `scripts/qc_comment.py` composes the whole comment (it was ~50 lines of shell in `ontology-reasoning.yml`, untestable): the ROBOT report as a count per level
and rule instead of 25 raw TSV rows (the INFO `missing_superclass` rows are noise, so they are only counted), ERROR and WARN rows listed with readable
names and capped, the full report kept as a `reasoning-out` run artifact and linked, shorter header and footer. The internal tracker ID and link are gone from the
comment, and from the version-impact comment's footer. **Decisions.** Details per module row (the finding messages are plain strings; a per-warning headline/body
split would need every check to change its output). **Follow-up at the maintainer's request (same PR):** the sections are renamed and reordered (verdict, **Important checks** = the repo's own,
**Minor checks** = ROBOT, then the former introduction collapsed as "About these checks"), each with a one-line "executed via" note, and the "reasoner blocks"
and "ROBOT stays advisory" notes moved to the start of the sections they concern; the verbose count lines are gone (the tables say it); and the ROBOT table is one row
per rule with a `Show` preview in a left-aligned Findings column: near-duplicate subject-only rows are grouped by module (25 `missing_superclass` rows became five
lines, with a one-line explanation of the rule; rows that carry a value are listed one per row, capped). `missing_superclass` is ROBOT's INFO for a class with
no asserted superclass, expected for root classes. **Then, same PR:** `missing_superclass` removed from `config/robot_report_profile.txt` (a test ontology run through ROBOT with our profile showed that a class asserted
under `owl:Thing` does satisfy the rule, but that axiom says nothing and the compatibility diff would read an added superclass as a change, a MAJOR bump; the rule is an
OBO convention that does not fit ADIRO's by-design roots and the PROV/GeoSPARQL stubs, and only produced a standing list nobody acts on); `AGENTS.md` records the
decision next to the profile rules and `tests/test_robot_profile.py` keeps it out. The "Executed via `scripts/validate_ontology.py`. The reasoner blocks: …" note
moved into "About these checks" (the word "too" dropped). Locally ROBOT now reports no violations, so the Minor checks read "No findings". **Not done (ideas):** marking which warnings are new in the PR (needs a comparison with the base; the
"Required improvements" comment covers what a PR introduces); ordering modules with findings first; internal IDs remain in workflow *source* comments (not
posted anywhere). **Verified:** 125 tests (new: the table, the composer), the composer on the real local reasoning output, and the live comment on this PR
(see the PR). **Not verified:** fork PRs (they get the job summary, not the comment).

## 2026-10-13 — Release PR did not commit the README badge links ([#128](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/128))

**Issue:** [#128](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/128). **Branch:** `fix/release-pr-stages-readme`. The first Release PR cut after
the README badges existed ([#127](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/127)) failed `validate`: `test_each_badge_links_to_the_release_page_of_the_declared_version`.
Cause: `prepare_release.py apply` bumps the README badge links, but `release-pr.yml` staged `src changelogs CHANGELOG.md AGENTS.md config/release_overrides.json`
only, so `README.md` was changed in the bot's working tree and never committed; the PR shipped new versions with the old links. It surfaced now because the
badge links are new and the repository tests only recently began to run on PRs ([#120](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/120)).
**Changed:** `README.md` added to the `git add` line, and `tests/test_release_pr_workflow.py` fails when any file `apply_plan` changes is not covered by that
line (it failed on exactly `README.md` before the fix). **Verified:** the new test (red before, green after) and the full suite (111 passed). **Not verified:**
the bot's regenerated Release PR on GitHub (it is rebuilt on the next push to `main` after this merges). **Next step:** merge; check that #127 is rebuilt with the
README change and its `validate` passes; then merge the Release PR.

## 2026-10-13 — Version dropdown and a documentation page per ontology version ([#124](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/124))

**Issue:** [#124](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/124). **Branch:** `feat/versioned-ontology-docs` (a separate PR from
[#123](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/123), at the maintainer's request). The requirement: each ontology page has a top
dropdown listing every version, showing the selected version and "(latest)" or "(X available)", and the *whole page* follows the selected version, so
documentation pages are maintained per version, not just the ontology files.

**Changed.** `scripts/ontology_versions.py` (pure): the version list (archived releases plus the version declared in `src/`, numerically ordered), the
status label, the `<details>` dropdown with relative links, and the search-exclusion front matter. `scripts/generate_docs.py`: `_ontology_page` builds a
page for one version (latest from `src/`; each earlier release from its archived snapshot into `docs/ontologies/<module>/<version>.md`, with that
version's title, TTL/pyLODE/OntoCanvas links on its `w3id.org/adiro/<module>/<version>` IRI, term reference and dependency diagram), stale pages are
removed, and `generate_version_documentation` writes pyLODE HTML per earlier release to `docs/<module>/<version>/<module>.html` (next to the archived
Turtle). `docs/stylesheets/extra.css`: the dropdown, styled as an outlined `.md-button`. Eight earlier-release pages were generated (`aec_drawing_metadata` 2.0.0 and 3.0.0, and the 1.0.0 and 2.0.0 of `aec_common_symbols`, `aec_domain_common`, `aec_facade_domain`). `AGENTS.md` and the
versioning docs describe it. Follow-up at the maintainer's request: the dropdown shares **one row** with the three existing buttons (a
`div.adiro-actions` wrapper in Markdown span mode, so the icons and links still work; tighter padding, 0.66 rem text and a 0.4 rem gap so four buttons fit
the ~690 px content column, measured at 668 px; they still wrap on a narrow screen), and the metadata bullets show **Versioned IRI** instead of **Version**
(`ttl2md` renders the versioned IRI when the ontology declares one and keeps the bare version as the fallback, with a test; `ttl2md`'s own 30 tests pass).

**Decisions.** The version the latest page documents gets no duplicate page; a cut whose snapshot is not taken yet is the latest. Version pages are left
out of the nav, the ontologies index and the search. Links are relative so they work under any base path. Pure logic lives in its own module because the
CI test job has no pyLODE (the page-generation test stubs it). An earlier release's pyLODE HTML is generated once and then kept: the release never changes, and pyLODE does not
order some output stably (two runs on the same file, even with the same `PYTHONHASHSEED`, can swap two links), so regenerating would add noise to every deploy
commit; `generate_docs.py --refresh-versions` regenerates them (found when rebasing: three pages differed by one swapped pair of links). **Rejected:**
whole-site versioning (`mike`), because modules version independently.

**Verified.** Tests (generation, stale removal, nav/index, the selector, pyLODE calls); `mkdocs build --strict`; the selector HTML survives Markdown intact;
no earlier-version page is in the search index; screenshots (Chrome headless) of the latest page, an earlier page, and the dropdown open, light scheme.
**Not verified:** the deployed site, the post-deploy link check on the new pages, dark mode, and a narrow (mobile) viewport.

**Next step.** After merge, check the deployed page of one module (the dropdown links, the earlier page, its pyLODE HTML link). When #123's patch releases
land, each module's dropdown gains its new latest version on the next deploy.

## 2026-10-13 — Every release names all earlier versions with `owl:priorVersion` ([#122](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/122))

**Issue:** [#122](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/122). **Branch:** `feat/prior-versions`. Requested by the
maintainer so OntoCanvas (which reads only the open file and the latest release, and does not follow a chain) can list and open earlier versions.

**Changed.** `scripts/prepare_release.py`: `apply` writes one `owl:priorVersion` per earlier archived version (all of them, from
`versions/<module>/`, numerically ordered) into each released module's header, and a new `priors` command does the same for the declared
version (the one-time migration here, and the hand-made cut). `scripts/compat_diff.py`: header annotations other than versionIRI, versionInfo
and imports are one pseudo-symbol, `ONTOLOGY_HEADER_CHANGED` (non-breaking, PATCH), because a header-only change was invisible to the classifier and
produced no release. `scripts/validate_ontology.py` (blocking): each prior is a version IRI of the module, earlier than the file, archived with
a matching `owl:versionIRI`, and every earlier archive is listed. `scripts/check_prior_versions.py` + a `verify-prior-versions` job in
`generate-deploy-docs.yml`: after a deploy each IRI must answer 200 with Turtle and serve the release it names (retries for a lagging deploy). A failure also opens one tracking
issue ("Published owl:priorVersion IRIs do not resolve", opened as the ADIRO Bot with a `GITHUB_TOKEN` fallback, commented on while deploys keep failing, closed by
the first deploy that passes; not for a cancelled run or a non-default branch), the same pattern as the reasoner check on `main`, because a red run only notifies
whoever merged.
Applied to `aec_drawing_metadata`, `aec_common_symbols`, `aec_domain_common`, `aec_facade_domain` with `[Unreleased]` entries, so the bot's Release
PR will cut four PATCH releases (4.0.1, 3.0.1, 2.0.2, 2.0.2). Docs: `docs/contribute/versioning/` (new section "Naming earlier versions with
`owl:priorVersion`", manual-cut step, design decision), the compat spec and report schema, `AGENTS.md`.

**Decisions.** (1) PATCH release, as the maintainer asked. (2) `aec_provenance` and `aec_geometry` have no earlier release, so nothing to name and no
release. (3) `aec_drawing_metadata` 1.0.0 was never published (no archive; its w3id IRI and the old host IRI both 404; its header named a host IRI
that was never served), so it is not listed and not archived. (4) The four pre-w3id archives (`aec_common_symbols`, `aec_domain_common`,
`aec_facade_domain` 1.0.0; `aec_drawing_metadata` 2.0.0) declare a host-form `owl:versionIRI` that itself 404s, so "resolves" and "the target's
versionIRI equals it" cannot both hold literally: the w3id IRI (which resolves) is named, and validation accepts the legacy form as the declared IRI
of the same version. Archives are never edited. **Rejected:** naming the legacy host IRI (it does not resolve).

**Verified.** Full suite with the CI command (92 passed, including new tests for the writer, the validation and the resolution check); a simulated
cut on a throwaway copy gives `aec_drawing_metadata` 4.0.1 naming 2.0.0, 3.0.0 and 4.0.0 with validation 0 errors and nothing left pending;
`check_prior_versions.py` run live: all eight IRIs resolve; `mkdocs build --strict` passes; reasoner clean locally. The tracking issue was exercised end to end by running the job's exact steps from a
scratch workflow (a failing check opened the issue and still failed the job, a second failure commented, a passing run closed it as completed; the test issue was
mirrored to the tracker and resolved on close). **Not verified:** the `verify-prior-versions` job in its real post-deploy context (it only runs after a deploy
to `main`; the scratch copy dropped the deploy dependency and the default-branch guard), and the OntoCanvas acceptance until the patch release is deployed.

**Next step.** Merge; the Release PR bot then proposes the four patch releases; merge it; after the deploy confirm
`curl -sL -H "Accept: text/turtle" https://w3id.org/adiro/aec_drawing_metadata | grep priorVersion` lists 2.0.0, 3.0.0 and 4.0.0 and that OntoCanvas shows the
versions menu.

## 2026-10-09 — Agent guidance: contributor workflow in AGENTS.md; stale Cursor hold removed

**Issue:** none (requested by the maintainer while preparing the team announcement of the release process and the ADIRO Bot).
**Branch:** `docs/agent-contributor-workflow`.

A review of what the repo tells agents found: only two Claude Code skills exist (`deploy`, `pr-review-feedback`), the conventions
live in `AGENTS.md` (read by Claude Code through `CLAUDE.md` and by Cursor through its rule), neither skill mentioned the Release PR
bot, the PR comments or the override file, nothing told an agent to act on the bot's "Required improvements" or to leave versions and
overrides alone, and `.cursor/rules/general.mdc` still said TBox edits were on hold pending RES-27 although `AGENTS.md` lifted that hold.
Changed: a short "Contributor workflow" section in `AGENTS.md` (the order of work, including reading and acting on the bot's comments
and not touching versions or overrides by default, with an exception only for a good reason that follows clearly from the change and is
stated in the PR description, as the maintainer decided); a pointer to it in the `deploy` skill; the stale hold removed from the
Cursor rule. Follow-up in the same PR, after asking how the Cursor hold went stale: it was a summary copied into the Cursor rule on
2026-08-04 (the commit that made `AGENTS.md` canonical), not updated when the hold was lifted on 2026-08-06; and
`.cursor/rules/description.mdc` (March, always on) still described a pre-`AGENTS.md` five-layer structure. Now `general.mdc` is an
import plus one sentence, `description.mdc` is deleted (superseded by `AGENTS.md` "Purpose"; history keeps it), the `deploy` skill's
"In brief" paragraph is replaced by links to the `AGENTS.md` sections, the one Cursor-only rule (helper scripts under `scripts/`
with tests, `uv`) moved into `AGENTS.md`, and `tests/test_agent_adapters.py` fails if `CLAUDE.md` or a Cursor rule grows past 25 lines
or loses its `@AGENTS.md` import. Also, at the maintainer's request, the PR-description rules were deduplicated against the
shared team skills (`tools:pr-descriptions`, `tools:pr-issue-links`): `AGENTS.md` keeps the closing-keyword essentials (the repo is public
and the plugin is private, so outside contributors cannot read the skills) and every ADIRO-specific rule (bot comments, now three;
OntoCanvas preview link; keeping tracker IDs out of public text), and drops the generic style items; the `w3id.org/adiro` rule moved here
from the shared `youtrack` skill, whose repo-specific bullets were removed in the `ai-plugins` PR
([#14](https://github.com/BuroHappoldMachineLearning/ai-plugins/pull/14)), which now also fails CI if a shared skill names a repo.
Review fixes: the `w3id.org/adiro` rule keeps an explicit exception for a branch preview (which must use the raw branch URL);
the adapter test now requires every Cursor rule to import `AGENTS.md`; the `deploy` skill's restated steps (which had already drifted:
"new" terms where `AGENTS.md` says "new or edited") became a bare pointer; and `validate-ontology.yml` now runs `tests/` on the PR,
because they ran only on a push to `main` (a failing test, including the new guard, could merge first). **Verified:** the test suite with the
CI command (72 passed, including the 3 that need pillow); no gate covers the prose, and an agent's behaviour
was not tested. **Not done /
deferred:** a dedicated Claude Code skill for the contributor workflow (a section in `AGENTS.md` reaches every tool; add a skill only
if Claude Code agents still miss it). **Next step:** none planned; the maintainer decided not to trial an agent against the new section
and to trust it. If an agent is later seen skipping the changelog entry, the definition or the bot comments, add a dedicated skill.

## 2026-10-09 — README: latest-release badge per module

- **Branch:** `readme-release-badges`.
- **Changed:** the README header now shows the ADIRO banner on the left (`<img align="left">`, no table) and one badge per module on the right, each reading the latest GitHub Release for that module (`img.shields.io/github/v/release/…?filter=<module>-v*&sort=semver`), so they update themselves when a release is published. `tests/test_readme_badges.py` fails if a module in `src/` has no badge or a badge names a module that no longer exists; `AGENTS.md` lists the badge among the things a new module needs.
- **Decision:** dynamic shields.io badges over generated static ones — nothing to maintain on release. Trade-off: shields prints the whole tag (`aec_provenance-v1.0.0`) as the pill text, because the tags are prefixed; the label is omitted to avoid repeating the module name. The alternative (a generated JSON per module behind a shields "endpoint" badge, giving a clean `aec_provenance | 1.0.0`) was not built.
- **Revised after review:** the badges now read generated per-module JSON (`scripts/release_badges.py` → `docs/badges/<module>.json`, latest *released* version from `versions/`, shields endpoint schema) for a clean `aec_provenance | 1.0.0`; each badge links to the module's documentation page, not its release. The Release notes (`scripts/release_notes.py`, used by `backup-version.yml`) now carry the SemVer bump, previous → this version, a documentation link, a compare link, the changelog section and the PRs that changed `src/<module>.ttl` since the previous release.
- **Review fixes ([#110](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/110)):** (1) `backup-version.yml` gets `pull-requests: read` (the commit→PR lookup needs it; without it every lookup silently fell back to bare commits) and `release_notes.py` now prints a `::warning::` when a lookup fails or `gh` is missing instead of degrading silently; (2) mocked-`_run` tests for `collect_changes` (git range and ontology-file path, duplicate-PR suppression, bare-commit fallback, failed lookup warns, no `gh`, first release makes no calls); (3) the *Release badges* section moved after the whole *What runs automatically* section it had split. The permission itself is not verified on GitHub until the first release after the merge (the warning will show if it is not enough).
- **Verified:** tests pass (50). The endpoint badge renders `aec_provenance: 1.0.0` from the branch's raw JSON. `release_notes.py` run locally against real releases (`aec_facade_domain` 2.0.1, `aec_drawing_metadata` 4.0.0) produces correct output. **Not verified:** how GitHub renders the README layout; the badges' final URL (the JSON is on the site only after this merges and deploys); the changed `backup-version.yml` step on GitHub (the workflow checks out `main`, which lacks the new script until the merge). Centring: GitHub strips CSS, so a centred unit with left-aligned badges needs a table (GitHub draws thin cell borders on it) or a fixed `hspace` (not responsive); the maintainer chose the **centred table with borders**, so the README header is now `<table align="center">` (banner cell + badge cell, `align="left"` `valign="middle"`), replacing the floated-image layout.

---

## 2026-10-09 — Release process docs: scenarios and step-by-step for bump overrides

`docs/contribute/versioning/release-process.md`: the one-paragraph "Examples" under "Overriding a bump or holding a module" became two
linkable subsections, "When to use an override" (a scenarios table: meaning changed with no structural footprint, release one module
and hold another, hold everything, signal a bigger change; plus what an override is not for) and "Applying an override, step by step".
Wording checked against `scripts/prepare_release.py` (the Bump / Driven-by columns, the Held back line, the "no effect" notes, the
close-when-nothing-pending comment, what the cut consumes). Pushed directly to `main` at the maintainer's request (docs only). Not yet
exercised on GitHub: the maintainer plans to test the override file themselves.

## 2026-10-09 — Reasoner now runs on `main` after every ontology push ([#104](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/104))

**Issue:** [#104](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/104). **Branch:** `ci/reasoner-on-main`
([PR #118](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/118)).

New `.github/workflows/reasoning-main.yml`: on push to `main` touching `src/**.ttl` (or the catalog, the reasoning script, the ROBOT
profile, itself) and on manual dispatch, it runs `ENFORCE=1 bash scripts/run_reasoning.sh` over `main`, so two PRs that each passed
alone but conflict together are caught. Design choices: a separate small workflow rather than extending `ontology-reasoning.yml`
(that one is built around PR comments and the base ref); blocking from the start because the suite is clean (no backlog to tolerate),
where "blocking" can only mean a red run plus the failure notification, since the merge has happened; no comment (no PR), the result
goes to the job summary; `cancel-in-progress` because only the latest `main` matters. Verified locally (`ENFORCE=1` run, rc 0) and on
GitHub through a scratch branch that also triggers the workflow: a clean suite passes, and a deliberately unsatisfiable class fails
the run (HermiT named `ZzUnsat`, exit 1, summary step still wrote). Added at the maintainer's request: a failing run opens one tracking issue ("Ontology reasoning fails on
main", created with the ADIRO Bot token so the one-way issue mirror picks it up; falls back to `GITHUB_TOKEN` if the app token
cannot be created), comments on it while later runs keep failing, and closes it when a run passes; a cancelled run leaves it alone.
Verified end to end on a scratch branch (open on the first failure, comment on the second, closed as completed by the passing run;
the test issue was mirrored to the tracker and resolved on close). `AGENTS.md` and `release-process.md` updated. Review fixes: a manual
run is pinned to the default branch (a dispatch could otherwise reason over a feature branch while reporting on `main`), and the
tracking-issue steps use `!cancelled()` instead of `always()` (a run cancelled by a newer push can already have written `reason.rc` and
would overwrite the issue after the newer run recorded the current state).

**Not verified:** the `workflow_dispatch` path (it needs the workflow on `main` first), and the real `main` push path (only a scratch
branch trigger was exercised); the cancelled-run behaviour is reasoned from the Actions semantics, not exercised.
**Rejected:** a warn-only phase (no backlog to tolerate). **Next step:** merge #118; then watch the first push-to-`main` run, start one
manual dispatch and confirm it reports on `main`, and revisit whether the tracking issue is too noisy only if failures turn out frequent.

## 2026-10-09 — Bot work closed out: fork path verified, #106 closed, ideas moved to a Discussion

After [#111](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/111) merged, the fork workflow was tested on a real fork
(`alelom/ADIRO`, two throwaway PRs, both closed unmerged, fork branches deleted; the fork repo itself still exists under the
maintainer's account): a normal fork PR got the version-impact and "Required improvements" comments from the bot with the preview
link on the fork's branch, and the reasoner's report went to the job summary; a PR carrying a symlink as `src/x.ttl` was refused
at the data step and posted nothing. Result recorded on [#113](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/113)
(closed). Not exercised on GitHub: a fork that deletes a module (unit tests only), and removal of a legacy `github-actions[bot]`
comment. [#106](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/106) was closed with its body rewritten to state what
shipped; the remaining ideas are in [Discussion #116](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/116) for
public input. Guidance comment later changed to: title "Required improvements", plain bullets, no intro paragraph, and it exists
only while something needs fixing (previews ride along with the improvements).

## 2026-10-09 — ADIRO Bot posts all PR comments; new PR guidance comment ([#106](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/106))

Agreed with the maintainer: all three PR comments are authored by the ADIRO Bot, the guidance comment is one
summary comment (no inline threads yet), and the first slice includes preview links, the closing-reference check and
the changelog check ([#105](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/105)).

- `scripts/pr_guidance.py` + `.github/workflows/pr-guidance.yml`: flags only what the PR itself touches (graph diff
  against the base), so it never repeats the [#87](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87) backlog;
  skips the Release PR (`release/next`). Checks: no `rdfs:comment` (with a line link), duplicate `rdfs:label`, no
  `[Unreleased]` entry, newly unused `@prefix`/`owl:imports`, unregistered `Closes #N` (GraphQL, after a 10 s wait for
  GitHub's index), OntoCanvas link per touched module that declares classes.
- `.github/actions/sticky-comment`: the repost-on-change / edit-in-place logic that the two existing workflows each
  carried, now shared. Matches the comment by hidden marker and author; removes older `github-actions[bot]` copies
  best-effort so no duplicate remains. `compat-diff-comment.yml` and `ontology-reasoning.yml` now mint the app token
  (`continue-on-error`, so a token failure never fails the reasoner gate) and use it.
- `AGENTS.md`: new workflow bullet; the "one sticky QC comment" rule gets the guidance comment as an explicit exception.
- Fork PRs: `.github/workflows/pr-comments-fork.yml` (`pull_request_target`, forks only) posts the version-impact and
  guidance comments. Safety rules are in the file header: base-branch code only, fork `src/` + `changelogs/` taken as data
  after refusing symlinks, merge-base comparison, untrusted text only via env vars. The QC comment is not repeated for
  forks (Java reasoner on untrusted input in a privileged context was judged not worth it): the `reason` job still gates
  and its report goes to the job summary. `pr_guidance.py` gained `--head-repo` and `--worktree`; the sticky action
  gained `pr-number` / `head-sha` inputs. **Untestable before merge** (`pull_request_target` runs the base branch's copy):
  needs a real fork PR.
- Review round on PR #111 (Copilot, 8 findings, all valid): the sticky action now deletes only this bot's duplicates and
  the legacy `github-actions[bot]` copy (never another user's comment that quotes the marker); every app token is
  down-scoped (`permission-pull-requests: write`); `pr-guidance.yml` checks out the PR head, not the merge commit;
  touched-term detection now includes blank-node (restriction/list) subgraphs; deleted or renamed modules are no longer
  skipped; and the changelog check moved into `validate_ontology.py` as [#105](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/105)
  specifies (advisory, `ENFORCE_CHANGELOG=1` blocks, shown in the QC comment), with the guidance comment only rendering it.
  `validate-ontology.yml` / `ontology-reasoning.yml` now fetch full history and pass `BASE_REF`.
- Second review round on #111 (4 more, all valid): `compat-diff-comment.yml` / `ontology-reasoning.yml` now keep `GITHUB_TOKEN` read-only (the app token owns commenting); the fork workflow makes `src/` + `changelogs/` exactly the fork's trees (a path checkout only overlays, hiding deleted modules); the `release/next` skip applies only to this repository's branch, not a fork's.
- Third review round on #111 (2 more, both valid): a failed base diff in the changelog check is now a row in the QC results and an error under `ENFORCE_CHANGELOG=1` (it no longer fails open); `compat_diff.py` analyses a module the PR deleted or renamed as all-removed (MAJOR, verdict `MODULE_REMOVED`) and builds its module list from the base as well, and both comment workflows now list the BASE's `src/*.ttl` for the snapshot, so a deletion is no longer invisible (this also fixes the same gap in the same-repo version-impact comment).
- Fourth review round on #111 (1, valid): `pr_guidance.py` loaded the base content from the branch tip while listing changed files
  by merge-base, so edits that landed on the base after the PR branched were treated as the PR's own. It now resolves the merge base
  once and uses it for both (regression test with a real two-branch history).
- Verified: 61 unit tests pass; the script ran against a real past diff; all workflow/action YAML parses. **Not
  verified until the PR runs:** the app token's comment permission on PRs, deleting the old `github-actions` comments, the
  fork skip.
- Deferred (kept in #106): inline review comments/suggestions, specification-sync reminder, public-repo hygiene, stale
  Release PR nudge, plain-language version impact, LLM-drafted definitions.

## 2026-10-09 — Release notes: summary line first, link bullets straight after (no header)

Requested by the maintainer: the "PATCH release · 2.0.0 → 2.0.1 · Compare" line (or "First release") is now the
first text of every Release page, followed directly by the three link bullets with no "Relevant links" header.
`scripts/release_notes.py` `render` reordered; test and `release-process.md` updated. The bot needs no workflow
change: `backup-version.yml` already calls the script. Verified by the unit tests; all ten existing Releases were
regenerated with `gh release edit`. Supersedes the ordering in the entry below.

## 2026-10-09 — Release notes start with Relevant links; badges link to the release page

- **Changed (pushed directly to `main` at the maintainer's request):** each Release body now starts with a **Relevant links** block in this order — the module's documentation page (`…/ADIRO/ontologies/<module>/`), `Ontology (latest)`, `This version` (w3id) — with no "Canonical URLs" header, trailer or duplicate title; the summary line keeps the bump, previous → this and the compare link. The README badges link to the release page of the module's latest version again (reversing the earlier choice of the documentation page); `prepare_release.py` bumps those links at the release cut, and `tests/test_readme_badges.py` fails if a link does not match the module's declared version (compared with `src`, not `versions/`, so it holds in the window between merging a Release PR and the snapshot landing).
- **Back-edited:** the notes of all ten existing Releases were regenerated with `release_notes.py` and applied with `gh release edit` (no deploys triggered). That exposed a bug in my first version: the earliest *tagged* releases (e.g. `aec_drawing_metadata` 3.0.0, `aec_common_symbols` 2.0.0) were labelled "First release" because only git tags were consulted, although earlier versions existed. The previous version is now the highest of the tags **and** the changelog `## [x.y.z]` headings; the compare link and PR list appear only when the previous release is tagged, otherwise a one-line note says why. The ten Releases were then regenerated again with the fix.
- **Verified:** 54 tests pass; `release_notes.py` output checked locally for `aec_facade_domain` 2.0.1, `aec_drawing_metadata` 3.0.0, `aec_common_symbols` 2.0.0 and `aec_provenance` 1.0.0. Live Release notes are refreshed by re-running `backup-version.yml` for a tag.

---

## 2026-10-09 — Releases: let "Latest" follow the newest release

- **Changed:** removed `--latest=false` from `gh release create` in `release-pr.yml`, and marked `aec_facade_domain-v2.0.1` as Latest by hand. With one "Latest" slot for several independent module streams, `--latest=false` left the badge (and the repo front-page Releases box) stuck on `aec_facade_domain-v2.0.0` from August; it now means "most recent release". Pushed directly to `main` at the maintainer's explicit request (a one-flag change), not via a PR. Not yet seen in a real release: the next Release PR merge is the first run without the flag.

---

## 2026-10-09 — Describe four facade terms; first real run of the Release PR bot ([#87](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87), partial)

- **Branch:** `describe-facade-terms`.
- **Changed:** added `rdfs:comment` to `Gasket`, `Firestop`, `CavityBarrier` and `Louvre` in `aec_facade_domain` (plain-language, consistent with their place in the taxonomy; no standards text), with a changelog entry; regenerated `docs/`. Annotation-only → PATCH (2.0.1). Leaves 76 undescribed terms in this module.
- **Why now:** an innocuous real change to exercise the Release PR bot end to end ([#99](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/99)): after merge `release-pr.yml` should open "Release cut: aec_facade_domain 2.0.1" (ready, not draft, because the changelog entry exists); merging that PR should publish the Release, start `backup-version.yml` from the `release` event, push the snapshot and dispatch the Pages deploy ([#100](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/100)).
- **Verified:** `validate_ontology.py` valid (pre-existing warnings only); `compat_diff.py` requires PATCH and `prepare_release.py plan` shows `aec_facade_domain` 2.0.0 → 2.0.1. Reasoner/ROBOT not run locally (CI runs them on the PR).
- **Next step:** watch the bot run after merge; record what each step did, and close #100 if the deploy dispatch fires.

---

## 2026-10-09 — Release PR bot ([#99](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/99))

- **Branch:** `release-pr-bot`.
- **Added:** `scripts/prepare_release.py` (`plan` / `apply` / `body` / `tags`, reusing `compat_diff.analyze_module`), `tests/test_prepare_release.py` (8 tests), `.github/workflows/release-pr.yml` (job `tag` publishes merged release cuts and dispatches `backup-version.yml`; job `release-pr` rebuilds `release/next` and opens/updates/closes the PR, as a draft while a pending module's `[Unreleased]` is empty). `backup-version.yml` now retries the snapshot push up to 3 times (several tags are dispatched together). `release-process.md` and `AGENTS.md` describe the flow.
- **Identity (supersedes the `GITHUB_TOKEN`-only decision below):** after discussion the workflow acts as the **ADIRO Bot** GitHub App (org-level app installed on this repo; secrets `ADIRO_BOT_APP_ID`, `ADIRO_BOT_PRIVATE_KEY`; bot account `adiro-bot[bot]`, logo = the site favicon), via `actions/create-github-app-token`. App-token events start other workflows, so the Release PR gets the normal PR checks and a published Release starts `backup-version.yml`; the explicit dispatch was dropped, the in-job validation kept as a fail-fast check. Verified end to end on a scratch branch (since removed): PR authored by `adiro-bot`, commits by `adiro-bot[bot]`, `validate`/`reason`/`comment` checks ran on the PR, draft → ready on adding a changelog entry, closed with branch deleted on revert. Other bot features: [#106](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/106).
- **Original decisions (the first bullet's token reasoning is superseded):** `GITHUB_TOKEN` only (no PAT) — validation runs inside the job because the bot PR starts no PR checks, and `backup-version.yml` is dispatched explicitly. PATCH-only changes also open the PR. Empty changelog → draft, not a failure. The `AGENTS.md` versions line and the `CHANGELOG.md` rollup are rewritten by the script, not left as a checklist item.
- **Override added after review:** `config/release_overrides.json` maps a module to one value — `"patch"`/`"minor"`/`"major"` (raises the bump, never lowers it below the classifier; consumed by the cut) or `"hold"` (leaves the module out until deleted). Chosen over separate `bump`/`hold` keys so there is one thing to remember. Invalid entries fail the workflow. 8 further tests (16 in `tests/test_prepare_release.py`).
- **Empty `[Unreleased]`:** keep the draft as the fallback; the early check at PR time is tracked in [#105](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/105).
- **Decision recorded in docs:** the Release PR does not re-run the reasoner (see `release-process.md` → Design decisions); the real gap — a PR's reasoner check is not repeated after another PR merges — is tracked in [#104](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/104).
- **Verified:** 26 tests pass; `plan` and `tags` report nothing pending on current `main`. End to end on GitHub, using a scratch branch (workflow temporarily triggered on it, since `workflow_dispatch` needs the file on the default branch) with one annotation change in `aec_facade_domain` and then reverted: (1) pending change + empty changelog → draft PR `Release cut: aec_facade_domain 2.0.1` opened (#102, since closed), body correct, diff = version/IRI/changelog heading/rollup/`AGENTS.md` line; (2) changelog entry added → same PR updated, turned ready for review, warning gone; (3) change reverted → PR closed with a comment and `release/next` deleted. All three runs green. Scratch branch and PR #102 removed.
- **Review fixes ([#103](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/103) review):** (1) completion is idempotent — `tags` now lists every merged cut with no snapshot under `versions/` (not "no git tag"), and the workflow creates the Release or re-dispatches `backup-version.yml` if the Release exists; (2) `release/next` is deleted when nothing is pending even if its PR is already merged (verified on GitHub with a stray branch). The create-vs-re-dispatch shell branch has not been run on GitHub. (3) Both jobs now run only on the default branch (`if: github.ref == refs/heads/<default>`), so a manual `workflow_dispatch` on a feature branch cannot publish tags or force-push to `release/next`; verified on GitHub with a scratch branch whose push trigger was enabled — both jobs skipped, nothing published.
- **Process:** added the `pr-review-feedback` skill (`.claude/skills/pr-review-feedback/`) and an `AGENTS.md` section "Responding to PR review feedback": when a review link is pasted, evaluate each comment, ask when unsure, fix on the PR branch, reply with the commit, resolve fixed threads, leave declined ones open.
- **Not verified:** the `tag` job's real path (merge a Release PR → `gh release create` → dispatch `backup-version.yml` → snapshot → Pages deploy). `tags` is unit-tested and returns nothing on current `main`; the first real Release PR merge is the first run of it, and also the first real exercise of the [#100](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/100) deploy dispatch after a *new* snapshot.

---

## 2026-10-09 — Fix snapshot → Pages deploy in `backup-version.yml` ([#100](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/100))

- **Changed:** `backup-version.yml` now dispatches `generate-deploy-docs.yml` after pushing a snapshot (a `GITHUB_TOKEN` push does not trigger it); `git pull --rebase` before the snapshot push; new `workflow_dispatch` trigger with a `tag` input so the job can be started for an existing tag (needed by the Release PR bot, [#99](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/99)); `actions: write` permission; tag read via `env` instead of inline expression. `release-process.md` updated to match.
- **Follow-up in [#101](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/101):** the deploy dispatch was made **unconditional** (no longer only when a snapshot was pushed). *Considered and chosen:* a re-run for a tag with an existing snapshot then still redeploys Pages, which repairs a release whose deploy was missed (the 2026-08-10 situation) and makes the step testable without a new release; cost is one extra docs build per re-run, and the deploy publishes `main` HEAD rather than the tagged commit (same as any push). *Rejected:* dispatching only when a snapshot was pushed — a re-run would say "nothing to do" and leave a missed deploy broken. Restoring the condition is a one-line change (`if: steps.push.outputs.pushed == 'true'` plus the output) if re-runs prove frequent. Verified by running the job from the PR branch: [backup-version run 37945555974](https://github.com/BuroHappoldMachineLearning/ADIRO/actions/runs/37945555974) started [deploy run 37945620215](https://github.com/BuroHappoldMachineLearning/ADIRO/actions/runs/37945620215), green through `deploy` and `check-links`. `AGENTS.md` (Versioning → "Releases are per-module") now documents the dispatch, per its "This file ↔ CI" rule, after review feedback on #101.
- **Verified (partly, before the follow-up):** `workflow_dispatch -f tag=aec_domain_common-v2.0.1` ran green end to end (tag parse, tag/version check, snapshot, release-notes edit). The snapshot already existed, so nothing was pushed and the new "Publish the snapshot to GitHub Pages" step was **skipped** — the `GITHUB_TOKEN` dispatch of `generate-deploy-docs.yml` is **not yet exercised**. [#100](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/100) stays open until the next real release shows a deploy run started by the snapshot job.
- **Next step:** Release PR bot ([#99](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/99)).

---

## 2026-10-09 — Cut the backlog release (metadata 4.0.0, common_symbols 3.0.0, domain_common 2.0.1, provenance/geometry 1.0.0)

- **Why:** a UC-03 consumer (an annotation-tool import) needed `layoutTitle` and `hasScale` on `Layout`, merged on `main` but never tagged; `main` still declared `aec_drawing_metadata` 3.0.0, so two different files shared one version label. Tracked for automation in [#99](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/99); a related snapshot-deploy bug in [#100](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/100).
- **Changed:** bumped `owl:versionInfo` / `owl:versionIRI` per the compat-diff required bump (`aec_drawing_metadata` MAJOR — `isRevisionOf` removed; `aec_common_symbols` MAJOR — `appearsOn`/`isReferencedBy` removed; `aec_domain_common` PATCH — annotation-only; `aec_provenance` and `aec_geometry` first release at their declared 1.0.0); moved each `[Unreleased]` under a dated heading; updated the root `CHANGELOG.md` rollup and the versions line in `AGENTS.md`; regenerated `docs/`. `aec_facade_domain` has no pending change (required bump NONE) and is not released.
- **Fixed:** the stale "All additive → MINOR (3.1.0)" note in `changelogs/aec_drawing_metadata.md`, which contradicted the breaking removal recorded in the same section; reworded to MAJOR 4.0.0. Removed the "baseline, not yet cut" stub from `changelogs/aec_provenance.md`.
- **Verified:** `validate_ontology.py` clean (pre-existing warnings only), `compat_diff.py` reports every module `OK`, `pytest tests` 18 passed. The reasoner was not re-run: no axioms changed, only version strings and changelogs.
- **Known gap:** `backup-version.yml` pushes snapshots with `GITHUB_TOKEN`, which does not trigger the Pages deploy ([#100](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/100)); the deploy is dispatched by hand after the snapshots land.
- **Next step:** Release PR bot ([#99](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/99)) and the `backup-version.yml` fix ([#100](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/100)). Tell the UC-03 consumer the versions to import.

---

## 2026-10-06 — Fix the two failing "Generate and Deploy Documentation" runs

- **Issue:** none filed (CI maintenance). **Branch:** `main` (uncommitted at time of writing).
- **Failures:** run 37488574638 (`generate-docs`) — bot's `git push` rejected non-fast-forward because a second
  push to `main` (`a2ee7dc`) landed ~40 s after the first (`4884917`) while it was generating; deploy and
  check-links were skipped. Run 37488671653 (`check-links`) — lychee exit 2 solely from 5 timeouts on
  `https://www.gnu.org/licenses/gpl-3.0.html` (pyLODE footer on every page); 0 real errors.
- **Changed:** `generate-deploy-docs.yml` — added a `concurrency` group (no cancel) so runs serialise, and
  `git pull --rebase` before the bot push; lychee gets `--max-retries 3 --retry-wait-time 5 --timeout 30`;
  `.lycheeignore` excludes `www.gnu.org/licenses/` (flaky from runners, pyLODE-generated, not ours).
- **Verified:** diagnosis from run logs only; fixes **not** exercised — needs a push to `main` to confirm.
- **Next step:** after merging, confirm the next two back-to-back pushes both go green.

---

## 2026-10-02 — Describe the generic undescribed terms (#87, partial)

**Branch:** `describe-easy-terms` · **PR:** (draft) · partial progress on [#87](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87)

### What changed

Added `rdfs:comment` to the **50 generic undescribed terms** the validator flags — the 47 in
`aec_domain_common` (materials, facing materials, section shapes, generic shapes, symmetry, structural
properties/components/members, disciplines) and the 3 `OrientationValue` individuals in
`aec_drawing_metadata` (`Horizontal`/`Vertical`/`Undefined`). Each is a short plain-language definition
consistent with the term's place in the taxonomy. Inserted by a one-off script (each label matched exactly
once). Changelogs updated.

**Deliberately skipped:** the **80 specialised facade terms** (`aec_facade_domain`) — curtain-wall systems,
glazing units, framing members, etc. — which need domain knowledge to define accurately. Left for a facade
expert / a later pass.

Opened as a **draft** PR for review: some of the softer domain_common guesses (`Function`, `Restraint`,
`Chord/bracing`, `Upstand`, `Masterplan`) may want tweaking or removing.

### Verified

- `validate_ontology.py` → `aec_common_symbols`, `aec_domain_common`, `aec_drawing_metadata` now at **0**
  undescribed; only `aec_facade_domain` (80) remains. `generate_docs.py` → 6/6. `ENFORCE=1 run_reasoning.sh`
  → consistent + satisfiable, ERROR 0 / WARN 0 / INFO 25 (unchanged — annotation-only).

### Next step

Review the draft; adjust/remove any definitions; decide whether/when to tackle the facade terms.

## 2026-10-01 — Add `:ProjectNumberField` and `:SheetSizeField` to the title-block scheme

**Branch:** `add-projectnumber-sheetsize-fields` · **PR:** (open) · post-merge follow-up to #76

### Why

`aec_drawing_metadata` already declared `:projectNumber` and `:sheetSize` as datatype properties, but neither
had a `TitleblockFieldScheme` concept pointing at it (no `aprov:mapsToFieldProperty`), so an extraction pipeline
had no way to discover them. Both are common printed title-block fields (Project No. pairs with Project Title;
sheet size is a standard `A1`/`A0` field).

### What changed (`src/aec_drawing_metadata.ttl`, additive)

- Added `:ProjectNumberField` (→ `:projectNumber`) and `:SheetSizeField` (→ `:sheetSize`), following the exact
  pattern of the existing field concepts (`skos:definition`, `@en`/`@de` `prefLabel`/`altLabel`, `inScheme`,
  `expectedRange xsd:string`, `mapsToFieldProperty`; `skos:example` `A1`/`A0` for sheet size). Changelog updated.
- German synonyms (`Projektnummer`, `Blattgröße`, `Format`) are **provisional** — not verified against real
  sheets the way the existing ones are; flagged in the PR for review.

### Verified

- `validate_ontology.py` → metadata OK (only the pre-existing `Horizontal`/`Undefined`/`Vertical` enum
  warnings). `generate_docs.py` → 6/6. `ENFORCE=1 run_reasoning.sh` → consistent + satisfiable, ERROR 0 / WARN 0
  / INFO 25 (unchanged — the two new SKOS concepts add no violations). No altLabel collisions.

### Next step

Open the PR; it runs clean through `validate-ontology.yml` and the reasoner gate.

## 2026-09-28 — New `aec_geometry` module (bounding boxes + coordinate frames); Croissant evaluation

**Issue:** [#90](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/90), [#91](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/91) · **PR:** #76 · **Branch:** `aec-provenance-model`

### Why

MLE-364 needs title-block field **localisation** (bounding boxes), and the review of Tianyang's UC-03 three-layer
design (MLE-A-7: Semantic/Geometry/Provenance, GeoSPARQL-aligned geometry, `aec_provenance`-reusing provenance)
showed a clean shared model. Plus the Croissant evaluation (#91) concluded Croissant is dataset-level metadata
(complementary to per-assertion `aec_provenance`), with one near-term impact: borrow its bounding-box `format`
convention. The workshop decisions: new `aec_geometry` module; the bbox is a **provenance-bearing class** (who
made it — model vs human — and with what confidence, separate from the value's confidence).

### What changed

- **New `src/aec_geometry.ttl` (v1.0.0)** — `BoundingBox` (`⊑ geo:Geometry` and `aprov:InferredEntity`; shape as
  `bboxXYXY` string, `XYXY` aligned to Croissant), `CoordinateFrame` (unit, `coordinateSpace` = `page_display_pt`
  fixing origin/axes, artifact/page, rotation, profile), `inCoordinateFrame`, `hasBoundingBox`. GeoSPARQL reused
  as a local stub (option 1A; WKT/spatial queries deferred, #36). Imports `aec_provenance`.
- **`aec_provenance`** — added `:InferredEntity` (⊑ `prov:Entity`); `FieldAssertion ⊑ InferredEntity`; re-homed
  the domains of `hasInferenceMeta` and `hasConfidence` from `FieldAssertion` to `InferredEntity` so a bounding
  box carries the same provenance/confidence. Fixes the confidence-on-geometry domain concern UC-03 flagged.
- **`aec_drawing_metadata`** — imports `aec_geometry`; adds `hasCoordinateFrame` (`DrawingSheet` →
  `CoordinateFrame`). A field assertion links to its box via `aec_geometry:hasBoundingBox`.
- **Plumbing:** `catalog-v001.xml`, `generate_docs.py` sort order (geometry=1), `CHANGELOG.md` rollup, new
  `changelogs/aec_geometry.md`, `AGENTS.md` module + version lists.
- **New design doc** `docs/design-decisions/croissant-comparison.md` (#91) committed earlier this session and
  linked in the PR body.
- **New design doc** `docs/design-decisions/geometry-coordinate-frames.md` — a worked ABox example (title-block
  region → `BoundingBox` → `CoordinateFrame`; a `FieldAssertion` with its own confidence) plus a coordinate-frame
  explainer (page_display_pt vs native-PDF vs raster, origin/axes, rotation/DPI). Inspired by the presentation in
  Tianyang's UC-03 HTML (MLE-A-7). `mkdocs build --strict` clean. The idea of embedding an OntoCanvas iframe on
  every module page, and enriching the ontologies index with a responsibilities narrative, are filed as a docs
  follow-up rather than done here.
- **Scope:** UC-01 only. UC-03-specific geometry (CoordinateTransform, crop/symbol metrics, clickable/navigation
  geometry) deliberately left out; the module is named so UC-03 slots in without conflict.

### Verified

- `validate_ontology.py` → 6/6 valid (only pre-existing warnings). `generate_docs.py` → 6/6.
  `ENFORCE=1 run_reasoning.sh` (HermiT 17, 6 modules) → consistent + satisfiable, exit 0; ROBOT ERROR 0 / WARN 0
  / INFO 25.

### Next step

Update the PR body (add `aec_geometry` to the ontology changes + an OntoCanvas preview row). Then the inference
side can localise the title-block region (its bbox); and the UC-03 work extends `aec_geometry` with its transform/navigation
geometry.

## 2026-09-25 — Reverse the DAnO decision: remove the compatibility layer; comparison stays documentation-only

**Issue:** [#77](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/77) · **PR:** #76 · **Branch:** `aec-provenance-model`

### Why

At the 2026-09-25 BH/BCU workshop, Mohamed Ragab (@MohamedRagabAnas) argued that embedding a DAnO crosswalk
*in the ontology* risks confusing users, and that the comparison is better kept as GitHub documentation only.
@alelom agreed. This **reverses** the decision this PR had recorded (an optional `aec_dano_alignment.ttl`
annotation-level compatibility layer). Decision re-recorded on #77 and on the PR.

### What changed

- **Removed** `src/aec_dano_alignment.ttl` and its generated docs (`docs/aec_dano_alignment.{ttl,html}`,
  `docs/ontologies/aec_dano_alignment.md`) and `changelogs/aec_dano_alignment.md`.
- **Config:** dropped the module from `src/catalog-v001.xml`, the sort-order map in `scripts/generate_docs.py`,
  and the `CHANGELOG.md` rollup row. Regenerated docs (now 5 modules; mermaid diagrams + indexes no longer
  mention it).
- **Hand-written docs brought in line** (documentation-only comparison; no shipped artifact / module / minted
  `:closeMatch`): `docs/design-decisions/dano-comparison.md`, `external-ontology-imports.md`,
  `changelogs/aec_provenance.md`, `AGENTS.md`, `docs/specification/ORSD_v1.3.md`, and the UC-01/UC-03 module
  hierarchy diagrams + version-history entries. Spec-doc versions were **not** re-bumped — these are edits within
  the same unreleased PR, so the existing version-history entries were corrected in place. `#81` (staleness check
  for compatibility-layer mappings) is now **moot** → to be closed.

### Verified

- `validate_ontology.py` → 5/5 valid (only pre-existing warnings: an unused import and the #87 undescribed
  enums). `mkdocs build --strict` → clean. `ENFORCE=1 run_reasoning.sh` (HermiT 17, 5 modules) → consistent +
  satisfiable, exit 0; ROBOT report ERROR 0 / WARN 0 / INFO 23. Residual grep → no remaining claim that a
  layer/module/minted property ships.

### Next step

Continue the remaining PR #76 items. Then: the in-depth Croissant-vs-PROV-O comparison (#91) and reviewing
Tianyang's UC-03 three-layer overview (MLE-A-7) — several of its provenance ideas (bounding boxes, #90) are
shared with UC-01 and should be folded in before merge.

## 2026-09-24 — Close the inference-consumption gaps on the field scheme (G1–G3)

**Issue:** [MLE-364](https://bhmlrnd.youtrack.cloud/issue/MLE-364) epic (sub-tasks B4/MLE-376, B5/MLE-377; RES-108) · **PR:** #76 · **Branch:** `aec-provenance-model`

### Why

A review of PR #76 against the MLE-364 inference sub-tasks found the ontology core (`aec_provenance` +
`TitleblockFieldScheme`) directly consumable — concept IRI = `adiro_uri`, `prefLabel`/`altLabel`(`@en`/`@de`) =
`key_name`/`key_synonyms`, `skos:example` = `example_values`, `FieldAssertion` = the ABox target; all 14
`mapsToFieldProperty` targets and both `expectedRange` classes exist — but with three gaps that would have
forced a second ADIRO round-trip mid-inference:
- **G1** — B5 (MLE-377) binds unmatched keys to a `UnidentifiedField` red-flag kind that did not exist.
- **G2** — B4 (MLE-376) HALTs on a synonym colliding with an altLabel of a *different* field kind, but the
  scheme itself shipped a collision: `"Verfasser"@de` on both `:OriginatorField` and `:DrawnByField`.
- **G3** — MLE-364/RES-108 asks the public source basis of each synonym/example to be recorded; the TTL had none.

### What changed (`src/aec_drawing_metadata.ttl`, additive)

- **G1** — added `:UnidentifiedField` (`skos:Concept`, with `skos:definition`), deliberately **not**
  `skos:inScheme :TitleblockFieldScheme` so it is a valid `aprov:assertsFieldKind` target but never a field the
  pipeline searches for. It carries no `mapsToFieldProperty` (no promotion).
- **G2** — dropped `"Verfasser"@de` from `:OriginatorField` (kept `Planverfasser`@de there); `Verfasser` now
  denotes only `:DrawnByField`. Added a `skos:note` on the scheme stating the uniqueness contract B4 relies on.
- **G3** — added a `skos:scopeNote` on the scheme recording the public/private content policy and that per-item
  `dcterms:source` follows once the anonymised dataset (RES-108/RES-104) is public.
- Also added a one-line `skos:definition` to **every** field-kind concept (feeds B3's prompt `description`;
  clears them from the `#87` undescribed-terms backlog).
- Changelog `[Unreleased]` updated; still a **MINOR** (additive) bump on top of the pending 3.x line, except the
  breaking inverse removal already recorded (MAJOR 4.0.0 at the cut).

### Verified

- `validate_ontology.py` — all 6 modules OK; metadata now down to the 3 pre-existing enum individuals
  (`Horizontal`/`Undefined`/`Vertical`) as the only undescribed terms.
- `generate_docs.py` — 6/6 regenerated.
- `ENFORCE=1 run_reasoning.sh` (HermiT 17) — consistent + satisfiable, exit 0; ROBOT report ERROR 0 / WARN 0 /
  INFO 23 (advisory, unchanged).

### Next step

Re-anchor the PR #76 body to the MLE-364 epic and note advancement of #65/#67/#69 + the RES-108 classification
still owed off-repo. Then the inference side (ml-cad-assistant) can start B1 against the shipped scheme: `adiro_uri`
= the concept IRI, unmatched → `:UnidentifiedField`, confidence written directly to `aprov:hasConfidence`
(the interim JSON-envelope step in MLE-377 is now obsolete since the provenance module lands in this PR).

---

## 2026-09-21/22 — DAnO settled: no import, an optional compatibility layer; specification realigned

**Issue:** [#77](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/77) (mirrored to
[RES-110](https://bhmlrnd.youtrack.cloud/issue/RES-110)) · **PR:** #76 · **Branch:** `aec-provenance-model`

### Why

The published external-import rule listed DAnO as undecided, and
`docs/design-decisions/titleblock-vocabulary-review.md` recommended **aligning** ADIRO's provenance properties
to `dano:`. Meanwhile `aec_provenance` on this branch had **minted parallel terms** — the opposite. A published
page and a module in flight disagreed, and the review that made the recommendation had read DAnO from its
generated specification, explicitly flagging that domains and ranges needed confirming first.

### What changed

- **Verified against the raw `dano.ttl`** (fetched from `https://w3id.org/dano`, HTTP 200). The recommendation
  does not survive: no `rdfs:subPropertyOf` alignment to any DAnO provenance term is available. DAnO's
  `inferred*` are **datatype** properties while ADIRO's are **object** properties (ill-typed, non-DL, the gate
  rejects it); `dano:inferredAt` ranges over `xsd:date`, disjoint from ADIRO's `xsd:dateTime` (inconsistency);
  `dano:hasConfidence` carries `rdfs:domain dano:DrawingElement` (would entail every `FieldAssertion` is a
  drawing mark). Only the first fails locally — the other two are silent behind an undeclared stub and surface
  for anyone merging ADIRO with DAnO, which is the audience an external IRI serves.
- **New `src/aec_dano_alignment.ttl`** — an optional compatibility layer, seven `skos:closeMatch` mappings,
  imports the core, **nothing imports it**. No ADIRO core module mentions DAnO. Reason is lifecycle and scale,
  not logic (see the correction below).
- **Minted `metadata:depicts`, then withdrew it on 2026-09-22.** It was justified by suite ORSD CQ 5.2 /
  OI-1, which sits in CQG 5 and is traced to neither UC-01 nor UC-03, the two use cases this PR is scoped to.
  It also had no consumer and pre-empted two that exist: UC-06 specifies `depictsMaterial` and UC-07
  `depictsElement`, both with domain `Drawing` rather than the `DrawingElement` CQ 5.2 frames. OI-1 is open
  again. The conflation of the suite's CQ numbering with the use cases' own is what let it in - see #86.
- **New `docs/design-decisions/dano-comparison.md`** — per-term verdicts plus the reasoning, stated **per ADIRO
  module** rather than in the aggregate.
- **Corrected `external-ontology-imports.md`**: split option 1 into 1A (reuse the external IRI as a stub) and
  1B (mint our own and relate); fixed advice that re-imposed the problem it described (the MIREOT section told
  readers to escape a too-narrow domain with `rdfs:subPropertyOf`, which inherits that very domain); added the
  test for when a core module may reference an external vocabulary at all.
- **Corrected `titleblock-vocabulary-review.md`** — superseded-in-part banner and the three places its
  recommendation is reversed.
- **ORSD edited in place** (NFR 2, NFR 3) and **UC-07 gains §7.5**.
- **Specification realigned (2026-09-22).** Three documents contradicted or omitted what ships. **UC-03 design
  decision 1** said provenance lives "upstream/elsewhere" — a statement about one query-layer module read as
  though it settled the matter for the suite; amended, with the parsing/OCR half intact. **UC-01** described
  only one of the two ways a title-block value can now be carried; gained a design note, an `aec_provenance`
  row in §7 and open issue G11. **Both use-case module-hierarchy diagrams** were labelled "unchanged" and
  showed four modules. **ORSD** now records that CQG 2/3/4 are what justify `aec_provenance`, and the
  structural gap that the suite CQGs and per-use-case CQs never reference each other (#86).
- **`AGENTS.md`** gains the two conventions whose absence caused all of the above: **ADIRO is a suite** (with
  the module list corrected from "four"), and **Ontology ↔ specification** — the existing docs rule only ever
  covered *generated* pages, which is why pyLODE output was regenerated diligently while the ORSD and use
  cases went stale.

### Decisions taken

- **Mint, do not align.** Every DAnO mapping is annotation-level; the DAnO IRIs are declared nowhere in ADIRO
  and appear only as annotation values.
- **Crosswalks live in an optional layer, not the core.** Because an unreleased third-party vocabulary should
  not force a version bump on a module downstream consumers pin, and because crosswalks to DiCon, ifcOWL, BOT
  and GeoSPARQL would otherwise accumulate in two core files.
- **ADIRO individuals are detections, not idealised drawing constructs** (#84). `dano:Dimension`'s exact
  cardinalities would infer undetected parts into existence on clipped historical sheets, making CQ 2.1
  unanswerable. Completeness belongs in SHACL over a finished extraction, not in OWL over detections.

### Corrected mid-flight (recorded because the wrong version was briefly committed)

- **Two claims were overstated and then fixed.** The compatibility layer was justified partly by ADIRO's own
  "pin the core, not a merged alignment graph" advice. That does not hold for annotation-only mappings: SLME
  locality is defined over logical axioms and `skos:closeMatch` is not one, so inlining them would have
  endangered nobody. The honest reasons are lifecycle and scale. Separately, the layer was described as
  matching "the shape DAnO uses for GeoSPARQL" — DAnO *inlines* its GeoSPARQL stubs; GeoSPARQL is the one
  shipping core plus alignments.
- **An earlier framing of ADIRO and DAnO as occupying "different layers" was wrong for the suite.** It holds
  for the title-block vocabulary it was written about. `aec_common_symbols` sits squarely in DAnO's layer and
  is currently the **thinner** of the two (3 classes against 8). The comparison page says so.

### Verified

- `uv run python scripts/validate_ontology.py` — **all 6 modules valid**.
- `ENFORCE=1 bash scripts/run_reasoning.sh` — HermiT **consistent + satisfiable, exit 0**; ROBOT `report`
  **ERROR 0**, WARN 242, INFO 23. Identical to the pre-change run but for one new `missing_definition` row on
  `:depicts` (the repo-wide advisory). **No report row mentions `skos:closeMatch` or any `dano:` IRI** — the
  undeclared external IRIs are absorbed as annotation values exactly as intended.
- `uv run mkdocs build --strict` — passes, so every new cross-reference resolves.
- `uv run python scripts/generate_docs.py` — run; regenerated artefacts committed separately.

### Next step

Issues filed for everything deliberately not solved here: **#79** (does `aec_common_symbols` adopt a
drawing-mark decomposition, for UC-03/UC-07), **#80** (define the CQ 5.2 / OI-1 linking property when a
consumer needs it), **#85** (direct properties vs `FieldAssertion` — when is a value promoted, do the direct
properties deprecate), **#86** (suite ORSD and use-case ORSDs do not reference each other),
**#81** (staleness check for compatibility-layer mappings — a hazard the separation introduces), **#82**
(ORSD v1.2 reuse-justification section), **#83** (DisplayElement/DescriptionElement split), **#84**
(detections-not-drawings). [RES-68](https://bhmlrnd.youtrack.cloud/issue/RES-68) needs a note that its
SLME-extraction premise does not apply to DAnO.

---

## 2026-09-18 — External-import strategy clarified, ported to GitHub, and made normative in the repo

**Issue:** [RES-68](https://bhmlrnd.youtrack.cloud/issue/RES-68) / [RES-59](https://bhmlrnd.youtrack.cloud/issue/RES-59) · **Branch:** `docs/external-import-strategy`

### Why

Discussion [#71](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/71) ("External import strategy
discussion (MIREOT vs SLME)") read as if the MIREOT-vs-SLME question were still open. It is not — it was decided
on 2026-08-03 in KB RES-A-12 and has been normative in `docs/contribute/versioning/` since. #71 is in fact the
**review deliverable for RES-59**, answering the four open questions that the decision deliberately left open;
Zaalouk resolved RES-59 on 2026-09-17 pointing at Discussions #70 and #71. The title caused the confusion.

### What changed

**Off-repo (done first, because the repo docs cite them):**

- **KB RES-A-12 ported to [Discussion #74](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/74)**
  and closed as *resolved* (it records a decision, not an open question). Per MAN-8, GitHub is the source of
  truth for ADIRO decisions; the note contained no client/project/security-classification detail, so it could be
  published as-is. The ported version is **more current than the original**: decision marked ratified, the four
  open questions answered, the `BOT`/`STAR` correction folded in, and a third option added (below).
- **RES-A-12 frozen** in YouTrack with a pointer stub, matching the RES-A-9/21/22/23 precedent. *The YouTrack MCP
  exposes no delete operation, so the article is frozen rather than deleted* — flag if actual deletion is wanted.
- **Clarifying comment posted on #71** covering the three corrections below.
- **[#77](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/77) opened** — DAnO import-vs-align.
- **RES-68 unblocked**: `Backlog` → `Open`, description rewritten with the ratified rule and the cleared blockers.

**In-repo:**

- **New `docs/design-decisions/external-ontology-imports.md`** — the short normative rule, pointing at #74 for the
  reasoning. No `.pages` file in that folder, so awesome-pages picks it up automatically.
- **`docs/contribute/versioning/index.md`** §Imports and **`versioning-vs-odk.md`** retargeted off the now-frozen
  RES-A-12 and onto the new page + #74, and updated to name the stub-alignment option.
- **`versioning-vs-odk.md` §Import handling reassessed from "Par." to a deliberate divergence.** Adding
  stub-alignment as the *preferred* option moves us off ODK's norm, which treats an SLME extract as the normal
  reuse path and discourages definition-less terms. The row now says so, and names the cost, rather than
  claiming parity — the earlier "Par." predated the third option and would have hidden the amendment.

### Substantive corrections made to #71

1. **`BOT`/`STAR` were inverted.** #71 recommended `BOT` to avoid pulling BFO/PROV/CCO in behind a GeoSPARQL term.
   Per the ROBOT docs, `BOT` is the method that includes the seed's *super-classes*; `STAR` is the minimal one
   that does not. `STAR` is the mitigation, `BOT` is the risk. The `STAR` default therefore stands unchanged.
2. **SLME is not non-deterministic.** It is deterministic for a fixed input; the variable is *which graph you feed
   it*. Verified that **GeoSPARQL core (v1.1.1) has no `owl:imports` and none of the BFO/PROV/CCO/`locn:`/`schema:`
   alignment axioms** — those sit in a separate, non-imported file. The whole re-homing hazard in #71 §4 is
   conditional on merging a file we have no reason to merge. Encoded as "pin the core file, not a merged graph".
   Nuance retained: upward `subClassOf`/`subPropertyOf` alignments are ⊤-local and dropped by `STAR`, but
   `owl:equivalentClass` alignments are neither ⊥- nor ⊤-local and *would* survive `STAR`.
3. **MIREOT cannot fix a domain mismatch.** Its third URI asserts a local *superclass* only. The DAnO cases are
   therefore mint-and-align cases, not MIREOT cases.

### New: a third option that the original MIREOT-vs-SLME framing missed

The WIP `aec_provenance` module (branch `aec-provenance-model`) already uses **local typing stubs +
`rdfs:isDefinedBy`, with no `owl:imports` and no extraction**, so the module stays self-contained and the
reasoning CI resolves offline via `catalog-v001.xml`. This is the same conclusion the title-block review reached
independently for DAnO — *"align to `dano:`, do not import it"*. Added to #74 and the new docs page as **option 1**,
ahead of SLME and MIREOT.

### Verified

- `dano.ttl` fetched directly: `hasConfidence rdfs:domain dano:DrawingElement` (while `DrawingElementMeta`'s
  comment claims confidence) and `depicts rdfs:domain dano:DisplayElement` with no range — both #71 claims hold.
  This also closes the stated method caveat in `titleblock-vocabulary-review.md`, which read DAnO from its
  generated specification rather than its raw TTL.
- GeoSPARQL core fetched from `http://www.opengis.net/ont/geosparql` and checked for `owl:imports` and
  alignment terms — none present.
- `BOT`/`TOP`/`STAR` semantics taken from the ROBOT `extract` documentation, not from memory.

**Not run:** no `.ttl` changed, so `validate_ontology.py`, `generate_docs.py` and the reasoning gate were not
exercised. This is a docs-only change. The `aec_provenance` WIP on the other branch was **read but not touched**.

### Deferred / rejected

- **DATA-A-10 not ported.** It is an ABox-versioning proposal covering DVC, annotation-tool schemas and project datasets —
  private-pipeline material, and partly superseded by RES-27. Note that `AGENTS.md` cites it as the versioning
  "rationale", which is a questionable citation now; left alone as out of scope.
- **RES-A-13 / RES-A-17 / DATA-A-9 not ported.** Pipeline- and annotation-tool-internal; DATA-A-9 specifically documents how
  the private ml-pipeline parses ADIRO, which `AGENTS.md` keeps internal by design.
- Did **not** edit `docs/design-decisions/index.md` to list the new page — awesome-pages generates that nav.

### Next step

1. Merge this branch (docs-only).
2. Settle [#77](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/77): does `aec_provenance` supersede
   DAnO's provenance terms outright, reducing the DAnO question to `depicts`/`isDepictedBy` only?
3. RES-68 is now unblocked but has no external term to import yet — it stays `Open` until #77 lands or GeoSPARQL
   is un-deferred ([#36](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/36)).
## 2026-09-18 — New foundational module: aec_provenance (reified assertions + PROV-O provenance)

**Issue:** [Discussion #72](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/72) (field-kind +
assertion/provenance model); drives the ml-drawing-assistant epic
[MLE-364](https://bhmlrnd.youtrack.cloud/issue/MLE-364). · **Branch:** `aec-provenance-model`

### What changed
- Added `src/aec_provenance.ttl` — a new **foundational, domain-neutral** module (v1.0.0) for representing an
  inferred/extracted value as a first-class **`FieldAssertion`** carrying its own provenance: `assertedBy`
  (which region asserted it), `hasInferenceMeta` → `InferenceMeta` (`inferredBy`/`inferredWith`/`inferredFrom`/
  `inferredAt`), `hasConfidence` (decimal on the individual — no RDF-star), and `hasLiteralValue` /
  `hasValueEntity` / `capturedCaption`. **PROV-O-aligned** (`prov:wasAttributedTo` / `wasDerivedFrom` /
  `generatedAtTime` / `Agent`), with PROV-O terms declared locally (not `owl:imports`) so reasoning stays
  offline. PROV-O suggested by Tianyang Huang.
- Wired plumbing: `src/catalog-v001.xml` (IRI→file mapping, forward-looking for when the drawing modules import
  it), `scripts/generate_docs.py` `dependency_order` (`aec_provenance: 0`, sorts first), `changelogs/
  aec_provenance.md`, and the `CHANGELOG.md` rollup (also corrected `aec_drawing_metadata` 2.0.0→3.0.0 there).

### Design decisions taken (ahead of team consensus, per the epic owner's go-ahead)
- **Field-kind + reified assertion (Option 3)** over one generic `asserts` or many `assertsX` properties:
  synonyms live on the field-kind concept, provenance is data (per-occurrence `assertedBy`) not schema.
- **Two-module layering**: this generic module is separate from the (title-block-specific) field-kind scheme,
  which will live in `aec_drawing_metadata` and `owl:imports` this. Not yet done — next increment.
- Confidence on the **assertion individual** (DANO-style `hasConfidence`), not on a triple — sidesteps the
  RDF-star/reification question left open in Discussion #62.

### Verified
- `uv run python scripts/validate_ontology.py src/aec_provenance.ttl` → **valid** (parse + version-consistency).
- **Not yet run:** ROBOT/HermiT DL reasoning (`scripts/run_reasoning.sh`, needs Java) and
  `scripts/generate_docs.py` (docs regen). Additive standalone module, nothing imports it yet, so the merged
  suite is unchanged in practice — but both gates should run before PR.

### Next step
- Increment 2: add the SKOS `TitleblockFieldScheme` (field kinds with `@en`/`@de` labels/synonyms, generic
  public examples, `skos:closeMatch` to DANO/DiCon) to `aec_drawing_metadata`, make it `owl:imports`
  `aec_provenance`, add `owl:hasKey` on `Person`/`Organisation` (Discussion #73), keeping the shipped
  `asserts*` properties in place (hybrid; deprecate later). Then run docs regen + reasoning before opening a PR.

---

## 2026-09-17 — Design-decision docs rehomed; leftover links retargeted

**Issue:** docs tidy-up (no new YouTrack ticket) · **Branch:** `main`

### What changed

Published modelling notes moved out of `docs/contribute/design-decisions.md` and the old
`docs/modularization/` working-notes tree into `docs/design-decisions/` (including
`modularization/` as a *published* subsection). `mkdocs.yml` `exclude_docs` no longer lists
`modularization/` (that pattern would have excluded the new subsection as well).

Link retargets in the same change:

- Contribute index, README Pages URL, changelog `KeyPlan` evidence path
- `docs/uc-orsd/` → `docs/specification/use-cases/` in live design-decision / changelog citations
- Cross-links between the vocabulary review and the field survey
- `AGENTS.md` keep-in-sync note for what the docs site excludes

Historical worklog paths were left as written (they record what existed at the time).

### Verification

- `uv run mkdocs build --strict` (or equivalent) after the retargets
- Spot-check that Design decisions nests in the nav (index + children, including Modularization)

### Next step

None for links. Dropped files (`ontology-modularization-todo.md`, `titleblock-placement-option1-plan.md`,
`aec_titleblock-build-plan.md`) were already gone or not moved; the survey now says so instead of pointing
at a missing plan file.

---

## 2026-09-14 — `hasScale` extended to `Layout`

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### What changed

`hasScale`'s domain widened from `DrawingSheet` to `owl:unionOf (DrawingSheet Layout)`. A sheet routinely
carries several drawings at different scales — a detail at 1:5 beside a plan at 1:100 — which a single
sheet-level scale cannot express.

### Why the domain had to be widened rather than the property just reused

This is the part worth recording, because the wrong version of it would have passed every gate.

`rdfs:domain` in OWL is an **inference rule, not a constraint**. Leaving the domain as `DrawingSheet` and
asserting `someLayout hasScale "1:5"` does not raise an error — it makes a reasoner **infer
`someLayout a DrawingSheet`**. That layout would then inherit `DrawingSheet`'s restrictions and be required to
contain a `Titleblock` and a `Layout` of its own.

And it would **not** have been caught: nothing in the suite declares `Layout` and `DrawingSheet` disjoint, so
there is no inconsistency for HermiT to find. The suite would have reasoned cleanly while quietly typing every
scaled layout as a drawing sheet.

Used the `owl:unionOf` domain idiom already established in this file by `hasOrientation` (`Section ∪ Detail`),
rather than inventing a pattern.

### Two smaller things

**Non-breaking.** A *widened* domain permits strictly more than before; every existing `DrawingSheet hasScale`
assertion stays valid with identical entailments. (Contrast the `RevisionTable` relaxation in the entry below,
which was also non-breaking but did cost an entailment.)

**A stale hint fixed.** `layoutTitle`'s `extractionHint` said *"the number belongs to layoutIdentifier and the
scale is sheet-level"* — written yesterday, wrong as of today. Corrected, and the correction is a genuinely nice
outcome: the common caption line `3  MULLION HEAD  1:5` now decomposes **completely** across three properties on
a single `Layout` — `layoutIdentifier` `3`, `layoutTitle` `MULLION HEAD`, `hasScale` `1:5`. Nothing in that
caption is left unmodelled.

### Verification

| Check | Result |
| --- | --- |
| `validate_ontology.py` (all four) | pass |
| **HermiT** | pass — `reason exit code: 0`; checked specifically because a union domain is the kind of change that can go non-DL |
| ROBOT `report` | **0 ERROR**, WARN unchanged at 222 |
| `compat_diff.py` | Forecast unmoved (already MAJOR for unrelated reasons) |
| `generate_docs.py` | 4/4 clean |
| `mkdocs build` | not re-run — no nav or page added or removed |

### Note for later

UC-07 proposes `scaleRatio` (decimal, for arithmetic) alongside the string `hasScale`. It is **not in any shipped
module** — checked. If it lands, it will want the same union domain for the same reason, and the two should be
widened together rather than drifting apart.

---

## 2026-09-14 (resolution) — `DrawingSheet`'s `RevisionTable` cardinality relaxed to `min 0`

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### The decision

Option 1 of the three offered in the entry below. `DrawingSheet contains exactly 1 RevisionTable` becomes
`min 0`. A sheet is no longer required to contain a revision table **directly**, which is what the new
`Titleblock contains RevisionTable` restriction needed in order to be usable: `:contains` is direct and
non-transitive, so a revision table nested in the title block left the sheet with none of its own and the
`exactly 1` manufactured a phantom.

The constraint and the real-world layout were in conflict. The layout wins.

### Two things to be precise about

**`min 0` is logically vacuous.** It asserts nothing at all. The file uses it as a documentation idiom for "may
contain", so the honest description of this change is that **the constraint was removed**, not weakened.

**It is non-breaking by the repo's own spec, but an entailment is lost.**
`docs/governance/compatibility-diff-algorithm-spec.md` classifies `RESTRICTION_LOOSENED` as non-breaking, and
nothing previously valid becomes invalid. But you could previously infer, from `?x a DrawingSheet` alone, that
`?x` contains a `RevisionTable` — and you no longer can. A consumer relying on the *inference* rather than on
asserted data would notice, even though the classification says non-breaking.

**Checked before changing it, rather than asserting a risk vaguely:** I had flagged this as "weakens a
constraint UC-01 may rely on". Grepping `docs/uc-orsd/` and `ORSD_v1.1.md`, **no competency question or SPARQL
depends on the cardinality** — the only UC-01 mentions are a design note about `MetadataContainer` parentage and
a `hasRevisionTable` property that lives in UC-01's own working file, not in the shipped module. So the risk I
flagged does not appear to be real. Recording that I looked, since "may rely on" is cheap to write and expensive
to leave unresolved.

Incidentally the check turned up a **malformed restriction in
`docs/uc-orsd/uc01/uc01-merged-for-visualization.ttl` line 146** — one restriction node carrying
`minQualifiedCardinality 0`, `qualifiedCardinality 1` *and* `maxQualifiedCardinality 1` together. That file is a
visualisation artefact, not a source module, so it is out of scope here and untouched, but it is wrong and worth
someone's attention.

`Titleblock`'s own `exactly 1` on `DrawingSheet` is **unchanged** — every sheet still has exactly one title block.

### Verification

| Check | Result |
| --- | --- |
| `validate_ontology.py` (all four) | pass |
| **HermiT** | pass — `reason exit code: 0` |
| ROBOT `report` | **0 ERROR**, WARN unchanged at 222 |
| `compat_diff.py` | Forecast unmoved — `aec_drawing_metadata` was already MAJOR for unrelated accumulated reasons. `RESTRICTION_LOOSENED` is non-breaking by the spec, so this change would not have forced a MAJOR on its own |
| `generate_docs.py` | 4/4 clean |
| `mkdocs build` | not re-run — no nav or page added or removed |

### Next step

Unchanged: @alelom's `CHANGES_REQUESTED` (2026-08-13) still stands, and the survey's German-sampling gap would
settle three parked terms cheaply.

---

## 2026-09-14 (late) — `dimensionUnits` withdrawn; nine terms in the PR

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### What changed

Removed `dm:dimensionUnits` at Ahmed Elnagar's direction. The PR now adds **nine** terms, not ten.

It goes on the same grounds as `planKey`: a German-practice field (DIN 1356-1's `1:50 – m,cm`) appearing in none
of the four surveyed projects, so it does not clear the agreed `<40%-of-sheets` rule.

**Worth distinguishing from the other withdrawals, though.** The vocabulary review had separately confirmed
this concept is genuinely *not* covered by any other module or use case
(`titleblock-vocabulary-review.md` §2.3). So unlike `Discipline` or `scale`, this is **purely an evidence call,
not a redundancy one** — the concept is real and unclaimed, no sampled drawing printed it, and the sample is
UK/US. Of the five withdrawn terms it is the likeliest to return.

### A pattern now visible across the withdrawals, recorded in the survey doc

Three of the five withdrawn terms — `planKey`, `dimensionUnits`, and arguably `supplementaryTitle` — are
**German/DIN practice, and the survey contains no German project.** The `<40%` rule is behaving correctly on the
corpus it has, but the corpus has a known geographic gap. "Withdrawn" for these should be read as *not evidenced
by these four UK/US projects*, not *not a real title-block field*. **Sampling one German project would settle all
three at once** — that is now the single highest-value addition to the survey.

| File | Change |
| --- | --- |
| `src/aec_drawing_metadata.ttl` | Term removed |
| `changelogs/aec_drawing_metadata.md` | Relocated-terms list corrected to seven; withdrawal recorded |
| `docs/modularization/titleblock-field-survey-2026-09.md` | §7.3 gains the term and the German-sampling-gap note |
| `docs/modularization/titleblock-vocabulary-review.md` | §2.3 row struck through and corrected — it still said "Keep", which was live guidance pointing the wrong way |
| PR #66 title/body | Updated; body also corrected to the British `Organisation` spelling standardised in `fd75891` |

### Verification

| Check | Result |
| --- | --- |
| Terms added by this PR | **9** (was 10) |
| `validate_ontology.py` (all four) | pass |
| **HermiT** | pass — `reason exit code: 0` |
| ROBOT `report` | **0 ERROR**; WARN down by one, the removed property's `missing_definition` |
| `generate_docs.py` | 4/4 clean |
| `mkdocs build` | not re-run — no nav or page was added or removed this time |

### `Titleblock` can now contain `KeyPlan`, `Legend` and `RevisionTable`

Added three `min 0` `contains` restrictions to `Titleblock`, mirroring the `DrawingSheet` pattern. All three are
commonly printed inside the title-block strip rather than standing alone, so both placements are now expressible.
`KeyPlan`'s and `Titleblock`'s `rdfs:comment`s say so, since that is where an annotator or pipeline author looks.

#### ⚠️ One genuine trap this opens, flagged not fixed — `RevisionTable`

`:contains` is **direct** containment. Its own comment says so and it is not declared `owl:TransitiveProperty`.
And `DrawingSheet` requires **exactly 1** `RevisionTable` (`owl:qualifiedCardinality "1"`), not `min 0`.

So for a sheet whose revision table sits inside the title block, asserting the natural thing —
`sheet contains titleblock` and `titleblock contains revisionTable` — leaves the sheet with **no direct
`RevisionTable`**. The `exactly 1` then forces a reasoner to infer a *second, anonymous* revision table that the
sheet contains directly. A phantom.

**This does not show up in the gates**, which is why it is worth writing down: the TBox reasons cleanly (HermiT
exit 0, 0 ERROR) because the contradiction only materialises once individuals exist. It would surface as strange
inferences during the first real extraction run, at which point it is much more expensive to diagnose.

`KeyPlan` and `Legend` are **unaffected** — both are `min 0` on `DrawingSheet`, so nesting them costs nothing.

Three ways out were put to Ahmed Elnagar:

1. **Relax `DrawingSheet`'s `RevisionTable` to `min 0`** — simplest, but weakens a constraint UC-01 may rely on.
2. **Add a transitive super-property** (e.g. `containsTransitively`, with `contains rdfs:subPropertyOf` it) and
   hang the cardinality restrictions off that instead. Correct, and more work.
3. **Require the pipeline to always assert the sheet-level edge too**, treating the title-block edge as
   additional rather than alternative. No ontology change; pushes the burden onto every consumer, and nothing
   enforces it.

**Option 1 chosen and implemented** — see the entry above.

### Next step

Unchanged: @alelom's `CHANGES_REQUESTED` from 2026-08-13 still stands and now predates every structural decision
on the branch. Plus the survey's German-sampling gap above, which is cheap and would resolve three parked terms.
And the `RevisionTable` cardinality question above, which wants an answer before extraction data lands.

---

## 2026-09-14 (cleanup) — `aec_titleblock` module deleted; PR trimmed to what it needs

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### What this PR now is

Following the relocation in the entry below, `aec_titleblock` held nothing. It is now **deleted outright** —
closing the open question that entry left. The suite is back to **four modules**.

The PR is no longer "add a title-block module". It is: **add ten terms to `aec_drawing_metadata` and remove a
module that was never released.**

### Deleted

| Deleted | Why |
| --- | --- |
| `src/aec_titleblock.ttl`, `src/aec_titleblock.display.json` | The module |
| `src/catalog-v001.xml` entry | Otherwise imports resolve to a missing file — this breaks reasoning CI if missed |
| `scripts/generate_docs.py` dependency-order entry | Renumbered the remaining four |
| `mkdocs.yml` nav entry | The nav is curated, not auto-discovered |
| `changelogs/aec_titleblock.md`, `CHANGELOG.md` rollup row | Per-module changelog for a module that no longer exists |
| `docs/aec_titleblock.{ttl,html,display.json}`, `docs/ontologies/aec_titleblock.md` | Generated artefacts |
| `docs/modularization/aec_titleblock-build-plan.md` | A repo-side build plan — passes, PR sequence, plumbing checklists — for a deleted module. Moot in full |
| `docs/modularization/titleblock-placement-option1-plan.md` | Reasoned entirely about whether to mint `tb:` counterparts vs reuse `dm:`. That is no longer a choice that can be made |

### Rescued before deleting, because it existed in exactly one place

The `aec_titleblock.ttl` footer carried the **record of ~15 terms considered and rejected, with reasons** —
the Option 1 reuse table, the PR #66 withdrawals (`hasLegalOwner`, `DocumentType` trio), the survey-driven
withdrawals, the redundancy drops, and the parked organisation roles. None of it is carried in
`aec_drawing_metadata`, and deleting the file would have destroyed it.

Rehomed as **§7 of `docs/modularization/titleblock-field-survey-2026-09.md`**, which is the natural home: that
document is the evidence base, and most of the withdrawals are its findings. The operative conclusion of the
deleted Option 1 plan (extraction writes straight onto `dm:` with no staging layer, accepted explicitly) is
preserved in §7.1; its one still-open question — whether the "one document, many sheets can disagree" gap
should be tracked separately — is already recorded as a next step in the 2026-08-19 entry below.

### Kept, deliberately

- **`titleblock-field-survey-2026-09.md`** — the evidence for every term in the PR and every term withdrawn
  from it. A reviewer asking "why this term and not that one" needs it.
- **`titleblock-vocabulary-review.md`** — the review against the use cases and DANO. Untouched by the module
  restructuring, and its findings are still open and forward-looking: the UC-01 placement contradiction, the
  ~40-terms-without-a-competency-question traceability gap, and the DANO alignment evidence that bears on the
  not-yet-built provenance layer.

### Verification

| Check | Result |
| --- | --- |
| `validate_ontology.py` | pass — **4 modules** (was 5) |
| **HermiT** | pass — `reason exit code: 0`; merge input is now four files |
| ROBOT `report` | **0 ERROR.** WARN 223, unchanged — the terms moved namespace, they did not disappear |
| `generate_docs.py` | **4/4** clean |
| **`mkdocs build`** | **clean** — run this time specifically because the nav entry and a nav target were removed |
| Dangling references | None. The four remaining mentions of the name are all deliberate history: this worklog, the `dm:` changelog (recording where the terms came from), and the survey doc |

### Next step

The PR title and body still describe adding a title-block module, which is now the opposite of what it does —
they need rewriting before re-review is requested. Alessio's `CHANGES_REQUESTED` from 2026-08-13 is now seven
rounds stale and predates every structural decision in this branch.

---

## 2026-09-14 (team decision) — `aec_titleblock` emptied into `aec_drawing_metadata`; `layoutTitle` added

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### The decision

The team decided that **`aec_drawing_metadata` is the single repository for drawing metadata**, so new concepts
land there rather than in a parallel module. All eight remaining `aec_titleblock` terms were relocated, keeping
their local names. `aec_titleblock` now declares nothing.

This resolves, **in the strict direction**, the ambiguity flagged in the entry below after Zaalouk's 2026-09-10
comment. The loose reading was "`dm:` keeps what it already has, `tb:` mints the gaps"; the strict reading was
"new terms go to `dm:` too". The team took the strict one. Worth noting the flag was warranted — the two
readings did lead to materially different repositories.

| Term | Now |
| --- | --- |
| `Organisation`, `organisationName` | `dm:Organisation`, `dm:organisationName` |
| `assertsMetadataFor`, `assertsClient`, `assertsOriginator` | same names, `dm:` |
| `dimensionUnits`, `assertsCrossReferenceNumber`, `extractionHint` | same names, `dm:` |

### `layoutTitle` — new, and a modelling call worth recording

Added `dm:layoutTitle`: the caption naming an individual `Layout`, distinct from sheet-level `drawingTitle`. A
sheet routinely carries several drawings — details, sections, plans at different scales — each with its own
printed title; without this they all inherit one title and cannot be told apart. It pairs with the existing
`layoutIdentifier` as title-to-number.

**Modelled as a datatype property on `Layout`, not as a class**, despite being asked for as "LayoutTitle". The
reason is the same test that put `KeyPlan` in `dm:` as a region yesterday, applied in the other direction: a key
plan's value *is* a diagram, so it is a region; a title's value is *text*, so it is a property. The decisive
precedent is `drawingTitle` — the sheet's own title is a datatype property even though it too is visible text
inside a region. Named `layoutTitle` (lowerCamelCase) per the `AGENTS.md` property convention.

If what was actually wanted is a **labellable caption region** for annotators to box, that is a different term
(`LayoutTitle` as a `MetadataContainer` subclass, with a new annotation label) and is cheap to add alongside — say so
and it lands in one edit.

### What changed

| File | Change |
| --- | --- |
| `src/aec_drawing_metadata.ttl` | +8 relocated terms, +`layoutTitle`; new `skos:` prefix (first use in this module); two new section headers carrying the naming rationale |
| `src/aec_titleblock.ttl` | All terms removed. Header rewritten to record where each went; the withdrawal record (§a–d) **kept deliberately** |
| `changelogs/*.md` | Both updated; the `aec_titleblock` one gains a banner, and its term list is struck through rather than deleted |
| `docs/modularization/aec_titleblock-build-plan.md` | §1 superseded-banner + rewritten; new §1d on the relocation |
| `docs/**` | Regenerated |

### Two things flagged rather than decided unilaterally

1. **Whether `src/aec_titleblock.ttl` should exist at all.** It validates while declaring nothing, but publishes
   an empty docs page. Deleting it also means removing the `catalog-v001.xml` entry, the `generate_docs.py`
   dependency-order entry, the `mkdocs.yml` nav entry, its changelog, the display JSON and the generated
   artefacts — and it changes what PR #66 *is*, from "add a module" to "add terms to an existing module". **Not
   done**, because deletion was not part of the instruction and it is the reviewer's call. The file is kept with
   its header explaining why, and its record of rejected vocabulary intact — that record is not carried in
   `aec_drawing_metadata` and is the most expensive thing to rediscover.
2. **This reverses the 2026-08-11 separate-module decision** (Ahmed Elnagar + Alessio Lombardi), which rested on
   independent releasability and on volume. Neither concern has gone away — the volume one *sharpens* as the
   parked vocabulary lands, since the SKOS schemes, extension properties and provenance layer now all target
   `dm:`. The team has judged single-responsibility more valuable, which is a legitimate trade, but Alessio
   co-owned the decision being reversed and his `CHANGES_REQUESTED` is still standing.

### Verification

| Check | Result |
| --- | --- |
| `validate_ontology.py` (all five) | pass |
| **HermiT** | pass — `reason exit code: 0` |
| ROBOT `report` | **0 ERROR.** WARN 222 → 223 (+1, the new `layoutTitle`; the relocated terms carry their existing `missing_definition` warnings across unchanged) |
| **`duplicate_label`** | **none** — the namespace merge introduced no label collision, which was the specific risk of moving eight terms into a populated module |
| `compat_diff.py` | `aec_drawing_metadata` still forecasts `3.0.0` (MAJOR), unmoved — the relocated terms are all `TERM_ADDED` here. `aec_titleblock` still skipped, no released snapshot, so nothing published is invalidated |
| `generate_docs.py` | 5/5 clean |
| `mkdocs build` | not run this session |

### Next step

The PR now changes a **released** module substantially and an unreleased one down to nothing, which is a
materially different review from the one Alessio last looked at on 2026-08-13. His `CHANGES_REQUESTED` is now
six rounds stale. Re-review is the blocker, and the PR title/description no longer describe what the PR does —
both need updating before asking.

---

## 2026-09-14 — `sheetNumber` withdrawn (9 → 8); `KeyPlan` added to `aec_drawing_metadata`

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### What changed

Two changes at Ahmed Elnagar's direction, continuing the survey-led pruning of the entry below.

| File | Change |
| --- | --- |
| `src/aec_titleblock.ttl` | `sheetNumber` removed (8 terms left); footer §(a3) rewritten to cover the whole sheet-position pair |
| `src/aec_drawing_metadata.ttl` | **New class `KeyPlan`** (`MetadataContainer` subclass) + a `min 0` `contains` restriction on `DrawingSheet`, matching the `Legend`/`Note` pattern |
| `changelogs/aec_titleblock.md`, `changelogs/aec_drawing_metadata.md` | Both `[Unreleased]` sections updated |
| `docs/modularization/aec_titleblock-build-plan.md` | §1 table; §1b extended; new §1c on the `KeyPlan` placement |
| `docs/modularization/titleblock-field-survey-2026-09.md` | §2 row corrected — see below |
| `docs/**` | Regenerated |

### `KeyPlan` went to `dm:`, not `tb:` — and why that is the substantive decision here

`dm:` models **detectable visual regions**; `tb:` models **content a title block asserts as text**. A key plan's
value *is* the diagram, so it is a region, and it sits beside `Legend` and `RevisionTable`. Putting it in `tb:`
would have made it the first `tb:` term that is not an assertable string. This also matches Zaalouk's
2026-09-10 position on PR #66 that `aec_drawing_metadata` should be the metadata repository.

### Three things flagged rather than left to be discovered

1. **A new annotation label.** `KeyPlan` carries `labellableRoot true`, and annotation class labels derive from
   the IRI local name — so the annotation label set changes. Needs coordination per KB
   [DATA-A-9](https://bhmlrnd.youtrack.cloud/articles/DATA-A-9) before annotation work assumes the old set.
2. **This PR now touches a released module.** It was scoped to `aec_titleblock` (unreleased); `dm:` is at
   `2.0.0`. The addition is non-breaking (`TERM_ADDED`) and `dm:` was *already* forecast MAJOR for unrelated
   accumulated reasons, so the forecast does not move — but reviewers should be told, not left to notice. If
   Alessio would rather keep the PR single-module, backing `KeyPlan` out means reverting two source edits
   (`src/aec_drawing_metadata.ttl`, its changelog), dropping build-plan §1c and the survey-row correction, then
   regenerating — it is not a clean single-commit revert, because this commit also carries the `sheetNumber`
   removal and the shared narrative docs.
3. **ISO 7200 §5.1.6 is mandatory, and we have now dropped it.** With `sheetNumber` gone the sheet-position
   concept is absent entirely. That is defensible on the evidence (zero of four projects printed it) but it is a
   deliberate departure from a mandatory clause, so it is recorded as such in the footer and build plan. If ISO
   7200 conformance ever becomes a stated goal, this is the decision to revisit.

### A correction to my own earlier analysis

The survey doc's §2 filed "key plan" under *already covered by `dm:Note`/`dm:Legend`*. That was wrong, and the
row is now struck through and corrected in place. The error came from trusting Project B's description
("copyright statements, usage notes and disclaimers" — almost certainly a mislabelled cell) over Project D's
accurate one ("denotes the location of the drawing in plan", value type *Sketch*).

Stated honestly: the real evidence for `KeyPlan` is **one solid project plus one doubtful one**, not the clean
2-of-4 the raw frequency table suggests. Still far better than the four withdrawn terms (zero each), but the
distinction matters if anyone re-runs this reasoning.

### Verification

| Check | Result |
| --- | --- |
| Term counts | `aec_titleblock` **8** (was 9); `aec_drawing_metadata` +1 class |
| `validate_ontology.py` (all five) | pass |
| **HermiT** | pass — `reason exit code: 0` |
| ROBOT `report` | **0 ERROR.** WARN flat at 222 — −1 from the removed property, +1 from the added class |
| `compat_diff.py` | `aec_drawing_metadata` still forecasts `3.0.0` (MAJOR) — unchanged, the addition is `TERM_ADDED`. `aec_titleblock` still skipped, no released snapshot |
| `generate_docs.py` | 5/5 clean |
| `mkdocs build` | not run this session |

### Next step

Unchanged and now five rounds stale: **Alessio's `CHANGES_REQUESTED` from 2026-08-13 has never been
re-reviewed.** Also still open — the ambiguity in Zaalouk's 2026-09-10 comment about whether "`dm:` contains all
metadata" extends to newly minted terms. Note `KeyPlan` is the first term to land under the broad reading of
that, so it is a useful concrete case to put to him.

---

## 2026-09-11 — Three unevidenced terms withdrawn; 12 → 9

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### What changed

Removed `supplementaryTitle`, `numberOfSheets` and `planKey` from `aec_titleblock` at Ahmed Elnagar's
direction. The evidential basis: none of the three appears in **any** of the four projects in the field survey
(`docs/modularization/titleblock-field-survey-2026-09.md`), so none clears the agreed `<40%-of-sheets` rule.
All three were minted from a standards reading (ISO 7200 §5.2.3, §5.1.7; DIN SPEC 91391-1) rather than from
drawings — the same basis the `hasLegalOwner` withdrawal already rejected in review round 1: *"the standard is
not the evidence — the drawings are."*

This is the survey cutting **both** ways. The 2026-09-01 entry below used it to add a term; the same document
justifies subtracting three.

| File | Change |
| --- | --- |
| `src/aec_titleblock.ttl` | Three property blocks removed; new footer §(a3) recording each withdrawal with its standard reference and the reason |
| `changelogs/aec_titleblock.md` | Term count 12 → 9; new withdrawal paragraph above the 2026-08-13 one |
| `docs/modularization/aec_titleblock-build-plan.md` | Status line and §1 table updated; new §1b |
| `docs/**` | Regenerated (`generate_docs.py`) |

### Two things deliberately *not* done, and why

- **`sheetNumber` was kept** even though its partner `numberOfSheets` is gone. The extraction hint was rewritten
  so it no longer points at a term that does not exist, and the footer says plainly that the total is not
  modelled. Do not read the surviving half as an oversight — the pair was never evidenced *as a pair* on a real
  sheet, and `sheetNumber` alone did appear.
- **`planKey` is withdrawn as unevidenced, not as wrong.** The surveyed corpus is UK/US projects and the plan
  key is German practice (DIN SPEC 91391-1), so its absence is at least partly a **sampling gap in the survey**
  rather than a finding about the field. It is a plausible return once German projects are sampled, and the
  footer and changelog both say so — otherwise a future reader will re-derive the term and re-argue the case.

Also fixed two now-dangling references to `planKey` that would have survived the removal: one in
`assertsCrossReferenceNumber`'s `rdfs:comment` ("stored whole and verbatim, like planKey") and one in the build
plan §1a, plus the footer §(b) line that cross-referenced `numberOfSheets`.

### Verification

| Check | Result |
| --- | --- |
| Term count | **9** (was 12) |
| `validate_ontology.py` (module, then all five) | pass |
| **HermiT** | pass — `reason exit code: 0` on the merged 5-module suite |
| ROBOT `report` | **0 ERROR.** WARN 225 → 222 — exactly one fewer `missing_definition` per removed property, no new class of finding |
| `compat_diff.py` | `aec_titleblock` **skipped — no released snapshot to diff against.** So the removals raise no breaking-change flag: the module is pre-release and nothing downstream can have consumed these terms |
| `generate_docs.py` | 5/5 clean |
| `mkdocs build` | not run this session |

### Next step

Unchanged from the entry below — Alessio's `CHANGES_REQUESTED` from 2026-08-13 is still standing and has never
been re-reviewed, through three subsequent rounds of work. That, not further vocabulary work, is what the PR is
waiting on. Zaalouk's 2026-09-10 comment endorsed the Option 1 reuse design but left one ambiguity open (whether
"`aec_drawing_metadata` should contain *all* metadata" extends to newly minted terms, which would reopen the
settled separate-module decision) — worth one clarifying question.

---

## 2026-09-01 (decision) — `assertsCrossReferenceNumber` minted; organisation-role candidates parked

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### The decision

Reviewed the two candidates from the field-survey proposal below (same date, earlier entry) and decided: mint
`tb:assertsCrossReferenceNumber` now; park the four organisation-role candidates (`assertsContractor`,
`assertsEngineer`, `assertsArchitect`, `assertsConsultant`) for a future discussion, since `tb:assertsOriginator`
already covers the general case for a first pass.

Also anonymised the survey document at the same time: it named four real BH projects, and was rewritten to refer
to them only as Project A–D, consistently, so it can be cited outside project-restricted channels without a
mapping back to specific clients/projects appearing in this public repo.

### What changed

| File | Change |
| --- | --- |
| `src/aec_titleblock.ttl` | New datatype property `assertsCrossReferenceNumber` (domain `dm:Titleblock`, range `xsd:string`), following the `planKey`/`asserts*` conventions — stored whole and verbatim, `skos:altLabel`s for the observed labels, no controlled vocabulary for the issuing system |
| `changelogs/aec_titleblock.md` | `[Unreleased]` section updated: term count 11 → 12, new bullet recording the addition and the parked organisation-role candidates |
| `docs/modularization/aec_titleblock-build-plan.md` | Status line and §1 term table updated to 12 terms; new §1a summarising the addition |
| `docs/modularization/titleblock-field-survey-2026-09.md` | Rewritten: project names anonymised to Project A–D; §3.1 and §3.2 updated from "candidate" to "parked" / "decided, implemented"; §6 recommendation rewritten as an outcome |
| `docs/**` | Regenerated (`generate_docs.py`) |

### Verification

| Check | Result |
| --- | --- |
| Term count | **12** (was 11) |
| `validate_ontology.py` (module, then all five) | pass |
| **HermiT** | pass — `reason exit code: 0` on the merged 5-module suite |
| ROBOT `report` | **0 ERROR.** WARN/INFO counts rose by one `missing_definition` WARN, consistent with the existing pattern for every property in this module (advisory, not new practice) |
| `generate_docs.py` | 5/5 clean |
| `mkdocs build` | not run this session |

### Next steps

1. Team discussion on the four parked organisation-role names (shape: one property per role vs. one generic
   property + role annotation) — see the survey doc §3.1, §5.
2. Push this to PR #66 (or a follow-up PR, team's call) and update the extraction profile / `RES-A-13` to read
   the new field once merged.

---

## 2026-09-01 — Field-frequency survey analysed; two candidates proposed for the next pass

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### What happened

Ahmed Zaalouk collected a field-frequency spreadsheet from four real BH projects (Barbican, DDC – Project W,
Whiteleys, Fulham Riverside) — the survey the 2026-08-13 entry below and the TTL footer both said was still
pending before `hasLegalOwner` and the `<40%-of-sheets` acceptance criterion could be applied with real
evidence, and the same survey Zaalouk referenced on PR #66 (2026-08-19) as needed before he could review the
organisation properties in detail. Analysed it against the shipped `tb:` terms, the Option 1 `dm:` reuse
decision, and the original 73-term brainstorm (Discussion #61 §11.1).

**No `.ttl` edited — this is a proposal document only**, matching how decision 1 (Option 1) was drafted: a plan
for team review before implementation, not a unilateral mint.

### Findings, written up in `docs/modularization/titleblock-field-survey-2026-09.md`

- **Nine field groups need no new term** — the survey corroborates that `dm:Project`, `dm:DrawingPackage`,
  `dcommon:Discipline`, the shipped `tb:` terms, and the Option 1 `dm:` reuse already cover the majority of what
  real title blocks print.
- **Two genuine gaps, both crossing multiple independent projects, neither in the original 73-term list:**
  a contractor/consultant organisation role (4/4 projects, under five different labels) and a secondary
  drawing-reference number distinct from `dm:drawingIdentifier` (3/4 projects — an EDMS/Aconex number, a
  design-team-internal number, or a sketch/site-advice reference).
- Recommended starting narrow — `tb:assertsContractor` and `tb:assertsCrossReferenceNumber` — rather than
  minting every DDC-specific role split or reference-number label as its own term, for the same reason
  `DocumentType` was withdrawn in review round 1.
- Several surveyed fields explicitly **not** proposed (Level, Drawer Number, GHB.DRG.No., and six near-noise
  fields), with the reason recorded so the spreadsheet does not need re-reading to rediscover why.

### Verification

Not applicable — no ontology or code changed. Cross-checked proposed terms against `src/aec_drawing_metadata.ttl`
(current property/class list) and Discussion #61's raw term table (`gh api graphql`) to confirm neither gap was
already considered and rejected.

### Next step

Team decision on the two open shape questions in the proposal (§5): one property per organisation role vs one
generic property with the role left to `extractionHint`; and one generic cross-reference-number property vs
named properties per issuing system. Once decided, implementation is a small, single-purpose PR against the
already-open PR #66 branch or a follow-up.

---

## 2026-08-19 — Placement question resolved: Option 1 (reuse `dm:` directly)

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### The decision

For the 10 content properties that overlap `aec_drawing_metadata` (drawing number, title, scale, sheet size,
revision code, issue date, author/checker/approver, status) — **reuse `dm:` directly. No `tb:` counterpart is
minted for any of them, and no parallel assertion layer is built.** This resolves what Discussion #64 called
"the largest open decision in the whole plan" (§1.1, open question 6).

Concretely: the extraction pipeline writes these 10 values straight onto the existing `dm:DrawingSheet` /
`dm:DrawingRevision` properties — the same ones UC-01's search feature already reads. There is no `tb:`-level
"unvalidated claim" stage for them.

**Preceded by a proposal document** written for team review before implementing:
`docs/modularization/titleblock-placement-option1-plan.md`. It lays out what Option 1 buys (zero new terms, zero
migration risk to UC-01, and — a fact confirmed while drafting it — `aec_drawing_metadata` already restricts
every `DrawingSheet` to exactly one `Titleblock`, so the two are already the same fact at the schema level for
this piece), what it costs (no per-field quarantine before an extracted value becomes "official"; validation
must happen in the pipeline or via SHACL instead), and three questions put to the team before implementation.

### What this does NOT resolve

Flagged explicitly so it isn't conflated: ADIRO still has no `Document` class distinct from `DrawingSheet`, so
the separate concern in [RES-A-9 finding 2](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/61)
— *different sheets* in one document set disagreeing with each other — remains an open gap regardless of this
decision. Tracked as its own item, not folded into placement.

### Changes made

| Surface | Change |
| --- | --- |
| `docs/modularization/titleblock-placement-option1-plan.md` | **New.** The proposal document, written before implementation |
| `src/aec_titleblock.ttl` | Header's "unresolved question" note rewritten as "Decision 1 — Placement (resolved)"; footer section (a) rewritten from "pending decision 1" to "resolved: reuse `dm:` directly" for all 10 fields, each with its `dm:` target and attachment point named |
| [Discussion #64](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/64) | §1.1 gains a resolution banner; the old "A for classes + B for properties" recommendation is struck through as superseded for properties (A for classes stands); open question 6 closed |
| `docs/modularization/aec_titleblock-build-plan.md` | Status line, the "Reconciliation with existing terms" note, and the PR table updated — former PR 2 ("remaining core properties, once the placement decision lands") is dropped from the sequence entirely, since Option 1 means there is nothing left to build for those 10 fields. The separate `assertsMetadataFor`/`Document` provisional note is now explicitly distinguished from this resolved decision, not conflated with it |

### Verification

No new terms were minted — this was a documentation/decision change, not a vocabulary change. Re-ran every gate
to confirm nothing regressed:

| Check | Result |
| --- | --- |
| Term count | **11** (unchanged) |
| `validate_ontology.py` (module, then all five) | pass |
| **HermiT** | pass — `reason exit code: 0` |
| ROBOT `report` | 0 ERROR (unchanged) |
| `generate_docs.py` / `mkdocs build` | clean |

### Next steps

1. **Update the extraction pipeline / `build_extraction_profile.py`** to write the 10 fields onto `dm:` properties
   directly, per this decision — this is the actual remaining work, and it lives outside the ontology.
2. **Decide where pre-write validation for these 10 fields lives** — pipeline code or a SHACL shape run before
   the write. Option 1 does not supply this for free; it was an accepted trade-off, not a solved problem.
3. **Consider tracking the `Document`-vs-`DrawingSheet` gap as its own issue**, independent of this decision.
4. Pass 3 (SKOS enumerations), the extraction ORSD, and the field-frequency survey remain as previously recorded.

---

## 2026-08-13 (review round 1) — PR #66 changes requested; 14 terms → 11

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **PR:** [#66](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/66) · **Branch:** `res-89-aec-titleblock-tbox`

### CI came back green; the blocker was human

HermiT consistent, ROBOT 0 ERROR, compat-diff reported 14 non-breaking `TERM_ADDED` at MINOR level. **Alessio
Lombardi requested changes**, and separately Ahmed Zaalouk left five recommendations on
[Discussion #61](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/61) which Alessio agreed with in
full.

### What was asked, and what was done

| Request | Source | Action |
| --- | --- | --- |
| `DocumentType` definition is long and vague, and defines by reference to other concepts rather than saying what it is | PR review | **Withdrawn to a later pass**, with the trio `DocumentType` / `DocumentTypeScheme` / `hasDocumentType` |
| A controlled vocabulary with no values listed is unusable — *"otherwise how do we use this?"* | PR review | Same withdrawal. Agreed as a general rule: **a scheme ships with its concepts or it does not ship.** Recorded in §10 acceptance criteria |
| Are all three organisation properties needed? `hasLegalOwner` is probably not something a title block expresses | PR review (Alessio + Tianyang Huang) | **`hasLegalOwner` withdrawn**, deferred pending the field-frequency survey |
| Consider `describes` / `defines` / **`asserts`** instead of `has*` | PR review | **Adopted.** `hasClient` → `assertsClient`, `hasOriginator` → `assertsOriginator`, recorded as the naming convention for all future value-bearing properties |
| Why not list values as classes, like `dm:LayoutContentType`? | PR review | Answered in **Discussion #64 §6** with a three-way comparison (classes / `owl:oneOf` / SKOS) rather than the two-way one that was there |
| Defer any field appearing on <~40% of sampled sheets | Discussion #61 (Zaalouk 1, Alessio agreed) | **Adopted as an acceptance criterion** (§10). Makes the survey a gating input, not a nice-to-have |
| Don't implement the manufacturing-heritage fields | Discussion #61 (Zaalouk 2) | Already 🟠 in the assessment; now recorded as **do not implement** in §11.2 |
| Minimal standards per use case; ICDD as the anchor for cross-sheet document links | Discussion #61 (Zaalouk 3) | Recorded in §10. **Note this changes ICDD's status** — see below |
| Use ROBOT to catch conflicting/redundant terms | Discussion #61 (Zaalouk 3) | Already in place and run: 0 duplicate labels across the merged suite |
| Separate Titleblock ontology linked to `aec_drawing_metadata` | Discussion #61 (Zaalouk 4) | Already the shipped design |
| Target the 29 🟢 Core terms, defer the 20 marginal; use `dano:depicts` to link out rather than import | Discussion #61 (Zaalouk 5, Ahmed agreed) | See the stale-ratings problem below |

### Two things worth recording beyond the mechanical changes

**1. "Build the 29 🟢 Core terms" was an instruction pointing at stale ratings.** Ahmed's reply on #61 says to
build the first pass from the 🟢 Core set. But the use-case/DANO review had already downgraded three of those
rows to 🔴 Redundant — `Discipline`, `scale` and `hasNorthPointOrientation` — and §11.1 had **not** been
updated. Building "the 29 core" as #61 then read would have minted three duplicates, which is precisely what
Zaalouk's own point 3 warns against.

Fixed: #61 now carries a **red banner** at the top of §11.1 and a new **§11.2 "Revisions to the assessment —
current position"** listing every change with its driver. The original emoji are kept for traceability but §11.2
is marked authoritative. *A rating table that people build from is a live instruction, and it has to be corrected
the moment the assessment moves.*

**2. ICDD's status has flipped, and this is not yet reflected in the decision record.** The demotion said
alignment was "conditional on a stated ICDD/openCDE deliverable requirement". Zaalouk point 3b makes ISO 21597-1
the anchor for the document-to-document links UC-03 needs, and Alessio agreed — **so the condition has been
met.** The ~4 alignment axioms should now be scheduled rather than deferred. Left as a next step rather than
changed unilaterally, because it is a scope addition.

### Also unaddressed by the review

Neither reviewer engaged with the two structural findings in the PR body: the **UC-01 placement contradiction**
(Alessio's *"isn't this already what we proposed?"* on Zaalouk's point 4 suggests he read it as agreement, but the
finding is that UC-01's *implementation* puts the data on the sheet, accepted in his own G2 review) and the
**~40-terms-without-a-competency-question** traceability gap. Both remain open and both are more consequential
than anything fixed in this round.

### Verification after the changes

| Check | Result |
| --- | --- |
| `validate_ontology.py` (module, then all five) | pass |
| Term count / completeness | **11 terms**; every property has label + domain + range + comment; no dangling references to removed terms |
| **HermiT** | **pass — `reason exit code: 0`** |
| ROBOT `report` | **0 ERROR**; 11 `missing_definition` WARN + 1 INFO, matching pre-existing practice |
| `generate_docs.py` / `mkdocs build` | clean |

### Next steps

**Not done deliberately:** no reply was posted to the PR review — Ahmed will handle that conversation.

1. **Post the review reply**, covering the five actions above, the SKOS three-way answer, and resurfacing the two
   unaddressed structural findings. Tag Zaalouk and Tianyang, whom Alessio asked for opinions.
2. **The placement decision** — still the highest-value open item; determines whether the first pass stays at 11
   terms or grows to ~29.
3. **Schedule the ICDD alignment axioms** now that UC-03 supplies the requirement.
4. **Run the field-frequency survey** — now formally gating every marginal term under the <40% rule.
5. **Pass 3:** `DocumentType` and the remaining schemes, landing complete with their concept values.
6. **Extraction ORSD**, or cut to use-case demand.

---

## 2026-08-11 (implementation) — initial `aec_titleblock.ttl`; PR policy changed

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **Branch:** `res-89-aec-titleblock-tbox`

### Policy change

**No PR is opened until `src/aec_titleblock.ttl` carries an initial version of the vocabulary.** Decided by
Ahmed. Rationale: a docs-and-plumbing-only PR cannot be judged — a reviewer has no terms to look at — and
invites a rubber stamp, which is the failure the one-PR-per-pass rule exists to prevent. The first PR now
bundles the documents, the pass-1 plumbing and the initial terms; later PRs stay one per pass.

### What was written — 14 terms

| Kind | Terms |
| --- | --- |
| Classes | `Organisation`, `DocumentType` (+ `DocumentTypeScheme` as a `skos:ConceptScheme`) |
| Object properties | `assertsMetadataFor`, `hasClient`, `hasLegalOwner`, `hasOriginator`, `hasDocumentType` |
| Datatype properties | `organisationName`, `supplementaryTitle`, `sheetNumber`, `numberOfSheets`, `planKey`, `dimensionUnits` |
| Annotation property | `extractionHint` |

### The selection rule, and why it matters

**A term is in this version only if it has no counterpart anywhere in `aec_drawing_metadata`.** Everything that
overlaps an existing `dm:` term — identifier, title, scale, paper size, revision code, issue date, the three
person roles, the status properties — is **deferred, and listed in the TTL's own footer** rather than minted.

This is what lets an initial version exist *without* pre-empting the unresolved §1.1 placement decision. Nothing
in this file is a second vocabulary for an existing concept, so nothing needs withdrawing whichever way that
decision goes. The footer also records the five terms dropped as redundant and why, so the omissions are legible
to someone reading the module rather than only to someone reading the plan — which matters, because "why is
`scale` missing?" is otherwise a reasonable and time-wasting question.

**Provisional choices, flagged in the file header rather than buried:**

- Domains are `dm:Titleblock`, consistent with the module's stated purpose.
- `assertsMetadataFor` ranges over `dm:DrawingSheet`, **not** a newly minted `Document` class — minting a
  competing `Document` would deepen the UC-01 placement conflict rather than settle it, and the sheet is the unit
  UC-01 established as searchable.
- At `0.1.0` a reversal costs a rename, not a migration. That is what the pre-1.0 version is for.

**One consequence worth recording:** `Discipline` was dropped in favour of `dcommon:Discipline`, but nothing in
the TTL references `dcommon:` — doing so needs an `owl:imports` of `aec_domain_common`, which would pull the
whole module chain (`domain_common` → `common_symbols` → `drawing_metadata`) into a module that currently sits
directly below `drawing_metadata`. **That import question is unresolved and is noted in the TTL footer.** It was
not visible until the term was actually dropped.

### Verification

| Check | Result |
| --- | --- |
| `validate_ontology.py` on the module | **pass** |
| `validate_ontology.py` on all five | **pass** — no regression |
| Every property has label + domain + range + comment | **pass** — checked programmatically via rdflib, 0 incomplete |
| Duplicate `rdfs:label` across the merged suite | **0** — the ROBOT `duplicate_label` signal that would flag accidental `dm:` overlap is clean *by construction*, which is the selection rule paying off |
| `generate_docs.py` | **5/5 clean** |
| `mkdocs build` | **clean** |
| **`run_reasoning.sh` (HermiT)** | **PASS — `reason exit code: 0`.** Java 17 (Temurin) installed to run it; merged 5-module suite is consistent with no unsatisfiable classes. The blocking gate is now green |
| ROBOT `report` | **0 ERROR** after a fix (below). Remaining from this module: 14 `missing_definition` WARN + 1 `missing_superclass` INFO — both types match 213 / 19 pre-existing rows, so this module follows existing repo practice rather than diverging |

### The reasoner caught a defect in the plan, not the module

Worth recording because it would have scaled. The first draft of the TTL followed the property template in
Discussion #64 §7, which showed `rdfs:label "checked by"@en, "geprüft von"@de`. ROBOT's `report` raises
**`multiple_labels` as an ERROR** for any term with more than one `rdfs:label` — 4 ERRORs from just two
properties.

Fixed in three places rather than one, because fixing only the file would have left the trap in place:

- **the module** — one English `rdfs:label`; German moved to `skos:altLabel`, where the extractor wants it
  anyway, so nothing is lost;
- **Discussion #64 §7** — the template corrected, with the rule added to the "easy to get wrong" list. Written
  the old way, the full ~40-property vocabulary would have produced roughly **80 ERRORs**;
- **`AGENTS.md`** — the authoring conventions now state the one-label rule explicitly, next to the existing
  label-uniqueness rule it complements.

This is the first thing the reasoning gate has caught that static validation could not, which is a small
argument for running it before every PR rather than relying on CI.

### Changes made

| Surface | Change |
| --- | --- |
| `src/aec_titleblock.ttl` | 14 terms; header records the provisional choices and the UC-01 conflict; footer lists deferred, dropped and later-pass terms |
| `changelogs/aec_titleblock.md` | `[Unreleased]` rewritten from "no domain terms yet" to the actual term list, the selection rule and the dropped terms |
| `docs/modularization/aec_titleblock-build-plan.md` | New §1 "Current state of `src/aec_titleblock.ttl`"; PR table rebuilt around the new policy (PR 0 + PR 1 merged); stale "before any `.ttl` is written" status and pass-0 wording corrected; sections renumbered |
| [Discussion #64](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/64) | Status line updated; §5 gains the initial-version block and the PR policy; pass-0 row now records that §1.1 is a choice between two *reviewed* architectures because of the UC-01 finding |
| [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) | Progress comment with the term list, the selection rule, the verification table and the open §1.1 question |
| `AGENTS.md`, [Discussion #64](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/64) §7 | One-`rdfs:label` rule added / property template corrected after the ROBOT finding |

### Next steps

1. ~~Run HermiT~~ — **done, passes.** Temurin 17 installed; `bash scripts/run_reasoning.sh` reproduces CI locally.
2. **Open the first PR** (documents + plumbing + these 14 terms). File the GitHub issue first, per MAN-A-3.
3. **§1.1 with UC-01's owner and Alessio** — blocks pass 2 (the overlapping core properties), not this PR.
4. Then pass 3 (SKOS concepts for `DocumentType` and the other schemes), which depends on nothing open.
5. Apply the vocabulary-review deltas to [Discussion #61](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/61) §11.1 — still outstanding from the review entry below.

---

## 2026-08-11 (review) — title-block vocabulary vs the use cases and DANO

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **Branch:** `res-89-aec-titleblock-tbox`
**Deliverable:** `docs/modularization/titleblock-vocabulary-review.md`

Two external tests of the 73 proposed terms that the internal §11.1 assessment could not apply: do they serve
the use cases in `docs/uc-orsd/`, and has [DANO](https://rub-informatik-im-bauwesen.github.io/dano/) already
built the drawing-analysis half.

### The finding that matters most — it is not a redundancy question

**UC-01 is "Titleblock-Based Drawing Search", it is already implemented, and it made the opposite architectural
decision to RES-A-9 finding 2 — deliberately and under review.** Its ORSD design note states that
`metadata:Titleblock` models the *visual region* while the information goes on `DrawingSheet` as datatype
properties, and that "the two layers coexist independently". Change G2 in v0.3 records this as an alignment
decision accepted in Alessio's PR review.

So the ~12 `dm:` term overlaps that Discussion #64 §1.1 treats as an accidental collision **are the UC-01
deliverable**. §1.1 is not "reconcile with terms that drifted in" — it is "choose between two reviewed
architectures", and option C would break UC-01's CQ SPARQL. The review proposes a **fourth option**: keep
sheet-level as the *validated* layer and use titleblock-level only for unvalidated extraction output, promoting
sheet-ward on validation — a pipeline stage rather than a permanent parallel vocabulary, which is arguably what
finding 2 actually described. **Needs UC-01's owner in the room before pass 1.**

### The second structural finding

**~40 of the 73 terms have no competency question behind them, from any written use case.** Every title-block
field a current use case needs is already implemented in `dm:`. The demand for the rest comes from the RES-A-13
extraction experiment, which the LOT pipeline does not model — so the repo's own stated rule ("every OWL term
traces back to a use case need", `docs/uc-orsd/README.md`) cannot justify them. Two honest fixes: write an
extraction ORSD with real CQs (recommended — it legitimises the provenance layer and `conflictsWith` in one
stroke), or cut to use-case demand.

### Three new redundancies, and one gap

| Term | Was | Now | Why |
| --- | --- | --- | --- |
| `Discipline` | 🟢 Core | 🔴 Redundant | `dcommon:Discipline` is a full hierarchy UC-01 reuses; UC-01 **dropped** a `disciplineCode` string (G3) because `rdf:type` checks give automatic sub-discipline rollup. A flat SKOS scheme loses that |
| `scale` | 🟢 Core | 🔴 Redundant | `dm:hasScale` (string, UC-01) + UC-07 `scaleRatio` (decimal) already cover it. The field stays core; the term is duplication |
| `hasNorthPointOrientation` | 🟠 Marginal | 🔴 Redundant | UC-07's `northArrowAngle` is the same measurement, better specified (datum stated), and UC-07 explicitly rejects modelling the arrow as an entity |
| *extraction timestamp* | absent | 🟢 **Core — add** | `dano:inferredAt`. Re-extraction comparison is impossible without one |

Also: `DocumentType` must state in its comment that it is **not** `LayoutContentType` — UC-01 deleted its own
`DrawingType` for exactly that duplication (G4), and this would repeat it. And the three-way status split is
**standards-driven, not CQ-driven**: UC-01 answers its status CQs with a single `StatusCode`. Legitimate, but say
so rather than presenting it as a requirement.

### DANO

`https://w3id.org/dano`, CC BY 4.0, RUB (same group as `exdoc`). 16 classes / 12 object / 7 datatype properties,
scoped to CV-based drawing analysis. **Maintenance: created 2025-03-11, last pushed 2025-07-15** — quiet ~13
months, 5 stars, no releases, but a permanent `w3id.org` IRI. **Borrowable, not dependable.**

It covers the §10 provenance layer substantially: `hasConfidence`, `inferredFrom`, `inferredBy` +
`inferredWith` (actor split from algorithm — a better decomposition than ADIRO's single `extractedByModel`),
`inferredAt`, `hasGeometry`, `hasIfcRepresentation`. All the `inferred*` properties are **strings**, which
independently corroborates the §11.1 verdict that `MLModel` is over-modelled — and suggests `SourceFile` may be
too. `hasValidationStatus` and `conflictsWith` have no DANO equivalent and stay ADIRO-unique.

**`dano:DrawingElementMeta` + `hasMeta` is a worked reification pattern** — direct evidence for the pass-5
RDF-star-vs-reification decision, from a peer group that hit the same problem and chose reification. Note its
asymmetry: confidence on the element, inference metadata on the meta-object. Worth copying or rejecting
deliberately, not by accident.

**Recommendation: align to `dano:`, do not import it** — importing drags 16 drawing-element classes into a suite
with a blocking DL gate for the sake of seven datatype properties.

DANO also matters **outside** RES-89 and this should not be lost: `SectionSymbol` / `refersTo` /
`isReferredToBy` overlap **UC-03**; `Dimension` / `DimensionLine` / `hasGeometry` overlap **UC-07**; `depicts` /
`isDepictedBy` could parent **UC-06**'s `depictsMaterial`; and `TextField` / `TextElement` / `isText` are
complementary to the title-block work — `dano:` for what the CV saw, `tb:` for what it means.

### Consequences

- Mint shrinks from ~48 to roughly **44**, plus a new timestamp term.
- **Discussion #61 §11.1 has NOT been updated** with these deltas — they are listed in §4 of the review
  document. Apply before #61 is used for pass-0 review, or the ratings there will mislead.
- Seven decisions requested, listed in §5 of the review. Two need Alessio and UC-01's owner; the rest are
  mechanical.

### Method limits, stated in the document

UC-01 and UC-06 ORSDs read in full; UC-03 and UC-07 via their entity and traceability sections; DANO from its
generated specification, **not** its raw TTL — confirm domains/ranges before writing any alignment axiom.
**UC-02, UC-04 and UC-05 have no ORSD at all**, so "no use case needs this" means *no written use case*. UC-05
(contractor design comparison) could plausibly need `conflictsWith` and the assertion-level model — so this
review can under-state demand, not over-state it.

---

## 2026-08-11 (governance) — GitHub becomes the source of truth for ADIRO documentation

**Decision by:** Ahmed Elnagar · **Branch:** `res-89-aec-titleblock-tbox`
Prompted by not wanting to maintain two copies of the same document — a drift risk flagged when the Discussions
were first published earlier the same day.

### The decision

**GitHub is the source of truth for everything ADIRO-related.** Design notes and research write-ups are
maintained as **GitHub Discussions**; repo documentation under `docs/`. YouTrack remains the **issue tracker**,
and the KB for material that must stay internal.

The four YouTrack articles are **frozen, not deleted** — deletion was considered and rejected: it would have
destroyed content, orphaned `RES-A-13`'s children, and broken every link created earlier the same day. Each is
retained so links resolve, with its title prefixed `[FROZEN → GitHub Discussion #NN]` and a notice appended.

| Frozen article | Maintained at |
| --- | --- |
| `RES-A-9` | [Discussion #61](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/61) |
| `RES-A-21` | [Discussion #62](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/62) |
| `RES-A-22` | [Discussion #63](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/63) |
| `RES-A-23` | [Discussion #64](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/64) |

**`RES-A-13` (extraction test plan) stays internal and stays maintained in YouTrack.** It carries client and
project names, corpus statistics and security-classification material, so it is not publishable. It remains the
parent of the notes now published as #62 and #63.

### The licensing reversal — read this before publishing standards content

The published copies were originally **trimmed**: `RES-A-9` §6 reproduced the ISO 7200 field list, and ISO text
is licensed while this repo is public. That trim has been **reversed on instruction** — #61 now carries the full
ISO 7200 mapping with **field names and obligation status**, under an explicit licensing notice at the top of the
page stating that only clause numbers, field names and obligation status are reproduced, that no normative text,
definition, figure, dimension or layout is, and inviting a rights holder to open an issue.

**Two things to be honest about:**

1. **A notice is not a licence.** Whether this is fair use is a judgement for Buro Happold, not something a
   disclaimer settles. **Worth Alessio confirming.** If the answer is no, the fix is to restore the reduced
   table (clause number → ADIRO property → type → range), which is what #61 carried before.
2. **The repo rule had to change to match.** `AGENTS.md` and the design note both said "paraphrase and cite,
   never reproduce, because ADIRO is public". `AGENTS.md` now carries a narrower rule: published pages may cite
   clause numbers and reproduce field names and obligation status under a licensing notice, but never normative
   text, definitions, figures, dimensions or layouts — and `rdfs:comment` in the TTL still paraphrases, never
   quotes. Policy and practice now agree; they briefly did not.

### What was NOT restored, deliberately

The instruction quoted the ISO-table point. The other redactions are a **different risk class** —
client confidentiality rather than standards licensing — so they were left out of the public copies and remain
only in the frozen YouTrack articles:

- the named client organisation used as the worked example in #62 / #63;
- the internal job-number reference;
- the German VS grades stated as governing specific project drawing stock;
- a named reviewer's handle in the #63 decision record.

Restoring these is a client-disclosure decision, not a formatting one. **Not done without an explicit
instruction naming them.** Flagged to Ahmed.

### Changes made

| Surface | Change |
| --- | --- |
| Discussion #61 | §11.1 inventory extended with a fourth column **critically assessing every term** (🟢 core / 🟡 useful / 🟠 marginal / 🔴 redundant). Result: of **73** terms only **29 are core**, 19 useful, **20 marginal** and **5 redundant** — so the real mint is ~48, not 73. Five to drop outright: `Sheet`, `hasAnnotationBlock`, `pageNumber`, `numberOfPages`, `paperSize`. The marginal set clusters in three groups (ISO 7200 manufacturing heritage; IFC completeness; identifier fragments that are parser output rather than extraction targets), plus `ContainerState`, which is never printed on a sheet. Ratings are flagged as a **pre-registered prediction** for next step 3 to test, not a decision taken |
| Discussion #61 | New **§11.1 consolidated inventory** — every class and property in one table with its source (standard clause / external vocabulary / **ADIRO**-minted) and what it denotes in ADIRO's own words: 18 classes, 29 object properties, 24 data properties. Also reconciled the §11 headline counts, which said “~20 / ~20 / 13” — an estimate that predated writing out §4 and §10 |
| Discussions #61–#64 | Mirror headers **inverted** — each now states it is the authoritative version and that the YouTrack copy is frozen. #61 gains the standards-licensing notice and the restored ISO 7200 table (19 rows, field names + `Obl.`) and the "8 mandatory + 11 optional" detail |
| `RES-A-9`, `RES-A-21`, `RES-A-22`, `RES-A-23` | Title prefixed `[FROZEN → GitHub Discussion #NN]`; freeze notice appended naming the replacement, what still differs, and (for #62/#63) which decisions are still open and where to answer them |
| `AGENTS.md` | New **Team workflow** preamble: GitHub is the source of truth for ADIRO docs; the four articles are frozen; YouTrack stays the tracker and the internal KB. Plus the narrowed standards-publishing rule |
| `docs/modularization/aec_titleblock-build-plan.md` | Every "design authority" reference repointed from `RES-A-23`/`RES-A-9` to Discussions #64/#61; source-of-truth note added |
| `changelogs/aec_titleblock.md`, `src/aec_titleblock.ttl` | Design-authority pointers repointed to Discussion #64 |
| [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) | Header repointed to the Discussions; note that the articles are frozen |

### Known consequences

- **The MCP cannot delete YouTrack articles** (create / get / update / search only), so deletion was never
  available here anyway. Freezing is the better outcome regardless.
- **The freeze notices sit at the *end* of each article body**, because `update_article` can only replace the
  whole content or append. The `[FROZEN → …]` **title prefix** is the reliable signal — it shows in the KB tree,
  in search results and anywhere the article is linked in YouTrack. If a top-of-page banner is wanted, each
  article needs a full-content rewrite.
- **Discussions cannot carry an assignee or a review state.** Reviews of the §1.1 reconciliation are still
  tracked through RES-89; only the document text moved.
- Historical entries in this worklog still cite `RES-A-23 §N` — accurate as written; the freeze notices route a
  reader onward.

---

## 2026-08-11 (latest) — DiCon evaluated: mint, not align

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **Branch:** `res-89-aec-titleblock-tbox`
No `src/` changes. Closes the DiCon next-step opened in the entry below, and with it the last external dependency
in the build plan.

### Method, stated because it bounds the conclusion

**Read:** the `dici:` Information module documentation, the `dica:` Agents module documentation, the DiCon↔ICDD
alignment TTL, and the source repository's commit activity. **Not read:** the raw `Information.ttl` / `Agents.ttl`.

So the "exact match" and "partial" judgements below are solid; the **"absent" judgements mean *absent from the
module documentation*** — strong, but not proof. **If the container-state borrow ever becomes a real
`skos:exactMatch` axiom, read the raw TTL first.**

### What DiCon is

An Aalto University / EU **BIM4EEB** ontology suite (also published as DICO): 10 modules under
`https://w3id.org/digitalconstruction/0.5/`, CC BY 4.0, **BFO-aligned** (classes organised under Basic Formal
Ontology / IAO). It formalises ISO 19650 information management.

**It is dormant:** source repo last pushed **2022-06-30**, still at **v0.5**, never reached 1.0.

### Scored against RES-A-9 §7

| §7 field | In DiCon? |
| --- | --- |
| Container state | ✅ **Exact match** — `dici:hasContainerState` → `dici:InformationContainerState`, named individuals `Initial` / `WorkInProgress` / `Shared` / `Published` / `Archived` |
| Originator | 🟡 Partial — `dici:isCreatedBy` / `isProducedBy`, generic; does not disambiguate originator vs legal owner vs client, which is the hard part |
| Volume/System, Level/Location | 🟡 Conceptual analogues only — `ProductBreakdownStructure`, `LocationBreakdownStructure`; not the printed code strings |
| Suitability S0–S7 | ❌ Absent |
| Discipline | ❌ Absent — `dica:` has role classes (`ProjectLeaderRole`, `SiteManagerRole`, …) but explicitly no discipline vocabulary |
| Type, sequential number | ❌ Absent |

Nothing title-block-specific at all: no title-block region model, **no `Revision` class** (so none of RES-A-9 §5 —
index, date of issue, description, supersession), no scale, paper size, projection method, plan key,
confidentiality, or checked/approved-by. Its one "title-like" property, `hasMessageSubject`, belongs to `Message`.
Its ICDD alignment also makes `ct:Document` a superclass of `dici:Dataset`, which is not a reading to inherit.

### Decision — mint our own

Two costs settle it. Importing DiCon pulls **BFO/IAO into a suite governed by a blocking OWL 2 DL gate**
([RES-36](https://bhmlrnd.youtrack.cloud/issue/RES-36)) — a large, hard-to-debug addition to exactly what that gate
checks, in exchange for one field. And it would be a permanent dependency on a research project finished four
years ago.

**What to take:** the container-state **modelling pattern** only. DiCon represents the four ISO 19650 states as
*named individuals* of a state class — the same shape ADIRO proposed, arrived at independently from the same
clause. Worth citing at review as evidence that individuals-not-enum is the normal reading; now recorded in
RES-A-23 §6. Optionally two or three `skos:exactMatch` axioms later *if* DiCon interop is ever required — the same
on-demand treatment as ICDD. DiCon also carries an `Initial` state that ISO 19650's four do not: noted as a
question, **not** adopted just because DiCon has it.

**Also recorded, because it will be re-asked:** no OWL vocabulary models a title block as the region that asserts
document metadata. Published title-block work is detection/extraction, not semantics. Written up as RES-A-9 §1.4
so the question is not re-opened from scratch.

### Consequences

- **RES-A-23 §11 q9 answered; pass 4 ungated.**
- **Passes 1–4 now have no remaining external dependency.** The only blocks left in the whole plan are internal:
  the §1.1 reconciliation ahead of pass 1, and RDF-star vs reification ahead of pass 5.
- Reuse position, final: **IFC** is the alignment that pays (13 correspondences, vs ~4 for `ct:` and ~1 for
  DiCon); `dcterms:` / `skos:` / `prov:` / lexvo are direct reuse; **ICDD and DiCon are optional on-demand
  alignments** — neither a foundation nor an acceptance criterion.
- The highest-value open *research* task is now RES-A-9 next step 3: sample 20–30 real title blocks and record
  which fields actually appear.

### Changes made

| Surface | Change |
| --- | --- |
| [RES-A-9](https://bhmlrnd.youtrack.cloud/articles/RES-A-9) | DiCon row in §1.2 rewritten with the full evaluation and the method caveat; new **§1.4 "There is no title-block ontology"**; finding 4 notes no external ontology models a revision history; §7 changed from "check DiCon first" to "mint this section"; §8 notes none of these fields exist externally; §9 states IFC is the alignment to build if only one is; §11 summary and next step 2 closed |
| [RES-A-23](https://bhmlrnd.youtrack.cloud/articles/RES-A-23) | §4 split into 4.1 ICDD / 4.2 DiCon (full evaluation, costs, method caveat) / 4.3 reuse priority; §5 pass 4 **ungated** plus a statement that passes 1–4 have no external dependency; §6 gains the container-state corroboration note and the `Initial`-state question; §10 extends "not an acceptance criterion" to DiCon and IFC; §11 q9 struck as answered |
| [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) | DiCon moved from open question to settled; pass 4 ungated; estimate note trimmed |
| Discussions [#61](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/61), [#64](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/64) | Same changes in the redacted public copies |

### Next steps

As in the entry below, minus the DiCon item. The critical path is now entirely internal: **sign off the §1.1
reconciliation (pass 0)**, answer q7 (`dm:DrawingRevision` sufficiency) and q8 (SHACL shapes location), then open
PR 0. The un-run HermiT gate (no Java on this machine) remains the one verification gap before a PR.

---

## 2026-08-11 (later) — prior-art check: ICDD demoted, module separation confirmed

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) · **Branch:** `res-89-aec-titleblock-tbox`
No `src/` changes — this entry is a **decision and documentation** round following a prior-art review.

### What prompted it

The question "are there title block ontologies already?" — asked before ~40 properties get minted. Worth
recording the answer, because it is the kind of thing that gets re-asked.

### Findings

**There is no dedicated title-block ontology.** Nothing models a title block as *a region that asserts document
metadata* — the [RES-A-9](https://bhmlrnd.youtrack.cloud/articles/RES-A-9) finding-2 distinction. Published work
on title blocks is detection/extraction, not semantics. The decision to mint stands.

Three things that *do* exist, and how they changed the plan:

| Candidate | Verdict |
| --- | --- |
| **ISO 21597-1 (ICDD)** `ct:` | **Demoted.** The normative `Container.rdf` is publicly resolvable at `https://standards.iso.org/iso/21597/-1/ed-1/en/Container.rdf` — it was never an acquisition problem. More importantly it is **container and file mechanics plus party provenance**: `Party`/`Person`/`Organisation`, `Document` + 5 subclasses, `ContainerDescription`, `Linkset`, and `filename`/`filetype`/`format`/`checksum`/`creationDate`/`modificationDate`/`priorVersion`/`nextVersion`/`createdBy`/`modifiedBy`/`publishedBy`. **No `title`/`identifier`/`description` of its own** (those come from `dcterms:`), no `checkedBy`/`approvedBy`, and it spells `Organisation`. It supplies almost none of the ~40 content fields. |
| **DiCon** — Digital Construction Ontologies, `dici:` Information module, CC BY 4.0 | **New candidate.** Formalises ISO 19650 information containers, aligned to ISO 21597-1 / IFC / BFO / PROV-O. May already cover the [RES-A-9 §7](https://bhmlrnd.youtrack.cloud/articles/RES-A-9) ISO 19650 layer that ADIRO would otherwise mint by hand. *Assessed from the specification landing page only at this point — evaluated properly in the entry above.* |
| **RUB `exdoc`** — ICDD extension | **Not relevant.** Extends ICDD with database-connectivity document types (relational, InfluxDB). Nothing about drawings. |

### Decisions taken

1. **ICDD demoted from "primary source" to "export contract", and de-blocked.** RES-A-9 §1.2 called it "the
   single most important one for ADIRO" and finding 1 said "do not reinvent — subclass and align". That
   overstatement had a real cost: it parked the alignment work behind "obtain the standards" while implying ICDD
   would deliver fields it does not contain. Its genuine value is interchange — a published ICDD ↔ DIN SPEC
   91391-2 mapping means it is what the German CDE ecosystem maps to — so alignment is worth ~4 class axioms
   **when a real ICDD/openCDE deliverable requirement exists**, and not before. **No build pass is blocked on it,
   and it is explicitly not an acceptance criterion.**
2. **Reuse priority reordered:** internal (`aec_drawing_metadata`) → `dcterms:`/`skos:`/`prov:`/lexvo → **DiCon**
   (evaluate before pass 4) → **IFC** (the alignment that pays — 13 usable correspondences in RES-A-9 §9 against
   ~4 for `ct:`) → ICDD last and on demand.
3. **✅ SETTLED — `aec_titleblock` stays a separate module**, agreed by **Ahmed Elnagar and Alessio Lombardi**.
   Two reasons beyond the original three: **ease of publishing** (independently releasable and documented, own
   SemVer line, so a title-block release does not drag the region ontology's version along) and **volume** (the
   supporting classes plus seven SKOS schemes and their concept individuals do not belong in a module describing
   six page regions). This closes the decision RES-A-23 called hardest to reverse. **Corollary:** any ICDD
   class-alignment axioms live in `aec_titleblock`, not pushed back into `aec_drawing_metadata`.
   - *Note:* this does **not** decide the §1.1 reconciliation. Option A reuses `dm:` classes across the module
     boundary via `owl:imports` — normal layering, not a merge. But reason 5 (volume) is worth weighing when
     reviewing §1.1, and that tension is flagged in the article.

### Changes made

| Surface | Change |
| --- | --- |
| [RES-A-9](https://bhmlrnd.youtrack.cloud/articles/RES-A-9) | §1.2 ICDD row rewritten with verified `ct:` local names and an honest scope assessment; new DiCon row; finding 1 rewritten as "align for interchange, not coverage" with the original wording quoted so the change is auditable; §7 gated on the DiCon check; §9 notes IFC is the richer alignment; §11 summary and next steps reordered — next step 1 closed, DiCon added as the new step 2 |
| [RES-A-23](https://bhmlrnd.youtrack.cloud/articles/RES-A-23) | Second revision note; §2 gains reasons 4–5 and a **DECIDED** box; §4 rewritten (ICDD demoted/de-blocked, reuse priority list); §5 drops the deferred alignment pass and gates pass 4 on DiCon; §10 adds "ICDD alignment is not an acceptance criterion" and the compat-diff caveat; §11 q1 struck as settled, q9 (DiCon) and q10 (is there an actual ICDD requirement?) added |
| [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) | Description restructured into settled ✅ / open ⬜ decisions; reuse section reprioritised; pass 4 gated on DiCon; alignment removed from the pass list; estimate note extended to cover the DiCon work |
| Discussions [#61](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/61), [#64](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/64) | Same changes, in the redacted public copies. #62 / #63 touched only for the date fix below |
| `docs/modularization/aec_titleblock-build-plan.md` | New "Settled decisions (do not relitigate here)" block; PR table drops PR 7 (alignment) and gates PR 5 on DiCon |

Also fixed: the `2026-08-10` date stamps in the revised articles and their published copies were wrong by a day —
all work happened `2026-08-11`. Corrected across all four discussions and both articles. This closes the open
thread logged in the previous entry.

### Next steps

Unchanged from the previous entry, with two additions and one removal:

- **Added:** read DiCon's `dici:` module file and decide align-vs-mint for the ISO 19650 layer. Blocks pass 4
  only; passes 1–3 are unaffected. *(Done later the same day — see the entry above.)*
- **Added:** establish whether any ICDD / openCDE deliverable requirement actually exists. If not, the alignment
  axioms stay unbuilt — nobody should build them speculatively.
- **Removed:** "obtain the normative `Container.rdf`" as a blocker, anywhere.

---

## 2026-08-11 — `aec_titleblock` module: plan + pass-1 plumbing

**Issue:** [RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) (State: `Backlog` — deliberately not moved to
`In Progress`; see *Open threads*) · **Branch:** `res-89-aec-titleblock-tbox` (off `origin/main` @ `0246450`)
**Design authority:** [RES-A-23](https://bhmlrnd.youtrack.cloud/articles/RES-A-23)

### 1. Discovered that the build spec was out of date

The starting point was [RES-A-23](https://bhmlrnd.youtrack.cloud/articles/RES-A-23), which described this work
as greenfield. Reading the repo contradicted three of its premises:

| RES-A-23 said | Reality in the repo | Consequence |
| --- | --- | --- |
| `aec_drawing_metadata.ttl` is 195 lines, declares `:Titleblock` "and nothing more" — greenfield | **422 lines**, and already declares `:Person`, `:Project`, `:DrawingSheet`, `:DrawingRevision`, `:StatusCode`, `:DrawingPackage` plus ~12 title-block-adjacent properties | ~⅓ of the planned core-field list already exists. Passes 1–2 as specified could not satisfy the "no duplicate terms" acceptance criterion |
| Mint under `github.io`, let the deferred migration sweep it | Already migrated to `w3id.org/adiro` ([RES-98](https://bhmlrnd.youtrack.cloud/issue/RES-98), commit `de857bc`, PR #60) | Mint under w3id directly |
| Incidental defect: `versionIRI` 1.0.0 vs `versionInfo` 2.0.0 | Both read `2.0.0`; agreement is CI-enforced ([RES-66](https://bhmlrnd.youtrack.cloud/issue/RES-66)) | Dropped from scope |

Two further corrections: there is **no `aec_core` module** (referenced by RES-A-23 §2 and §10), and a
**blocking** OWL 2 DL reasoning gate ([RES-36](https://bhmlrnd.youtrack.cloud/issue/RES-36)) has been added
since the spec was written.

**The material finding** is not the stale line counts — it is that the existing properties hang off
`:DrawingSheet` / `:DrawingRevision`, **not** `:Titleblock`. That is the opposite of the domain rule in
[RES-A-9](https://bhmlrnd.youtrack.cloud/articles/RES-A-9) finding 2. The repo therefore holds a *competing
model of the same information*, which makes this a reconciliation exercise rather than a naming clash.

### 2. Updated the authorities to match

- **[RES-A-23](https://bhmlrnd.youtrack.cloud/articles/RES-A-23) revised** — added a revision note listing the
  wrong premises, a new §1.1 carrying the overlap table and three reconciliation options, a **pass 0**, the
  corrected IRI base, the blocking reasoner in §10, and the SHACL/`src/*.ttl` trap in §9. Changed decisions are
  tagged `[revised 2026-08-10]` inline; settled open questions are struck through rather than deleted.
- **[RES-89](https://bhmlrnd.youtrack.cloud/issue/RES-89) description updated** to match, with the corrections
  marked as corrections so the change is auditable.
- **`docs/modularization/aec_titleblock-build-plan.md` added** (new) — the repo-side execution plan. Initially
  it duplicated the reconciliation argument; **trimmed to defer to RES-A-23** as the single design authority,
  keeping only repo mechanics (file checklist, CI gates, PR sequence). 229 → 117 lines.

### 3. Implemented pass-1 plumbing

**Deliberate scope call:** RES-A-23 §5 places **pass 0** (the §1.1 reconciliation) before any TTL, because it
determines which terms get minted. So the module skeleton contains **zero domain terms** — two labelled
placeholder sections mark where classes and properties go and state what is pending. This makes all of the
plumbing testable now without pre-empting sign-off; if the reconciliation lands differently, nothing here needs
withdrawing, only adding to.

*New*

| File | Content |
| --- | --- |
| `src/aec_titleblock.ttl` | Ontology declaration at `https://w3id.org/adiro/aec_titleblock`, `versionIRI …/0.1.0` + `versionInfo "0.1.0"`, `dcterms:*` provenance matching siblings, `owl:imports aec_drawing_metadata`, and `:extractionHint` (the one annotation property the extraction profile needs) |
| `src/aec_titleblock.display.json` | `{"version": 1, "nodePositions": {}}` — populated when classes exist |
| `changelogs/aec_titleblock.md` | `[Unreleased]` skeleton entry, plus an explicit "no domain terms yet, and why" |

*Modified*

| File | Change | Why it matters |
| --- | --- | --- |
| `src/catalog-v001.xml` | added the `aec_titleblock` → local-file mapping | **omitting it breaks offline import resolution in the reasoning CI** |
| `scripts/generate_docs.py` | `'aec_titleblock': 2`, siblings renumbered 3–6 | otherwise it sorts to `999` and the docs order is wrong |
| `mkdocs.yml` | nav entry under `Ontologies:`; `ai/` added to `exclude_docs` | the nav is curated; this worklog is dev docs, not published site content |
| `CHANGELOG.md` | rollup row `aec_titleblock` \| `0.1.0` | |
| `docs/**` | regenerated | mandatory per `AGENTS.md` "Keep in sync"; never hand-edited |

### 4. Verification

| Check | Result |
| --- | --- |
| `validate_ontology.py src/aec_titleblock.ttl` | **pass** |
| `validate_ontology.py` (all 5 modules) | **pass** — no regression |
| `generate_docs.py` | **5/5 clean, no warnings**; emit order confirmed metadata → titleblock → common → domain-common → facade |
| `mkdocs build` | **clean** (only Material's generic MkDocs-2.0 notice) |
| `compat_diff.py --markdown` | new module correctly **skipped** — "no released snapshot to diff against yet" |
| `run_reasoning.sh` (HermiT) | **NOT RUN — no Java runtime on the dev machine.** This is the *blocking* gate. The skeleton is an annotation property plus an import, so it is almost certainly consistent, but this was **not verified**. Install `EclipseAdoptium.Temurin.17.JDK` and run before opening the PR |

Two notes on the verification, both worth carrying forward:

- **"compat-diff reports additive" is not assertable for a brand-new module** — there is no released snapshot to
  diff against. That acceptance criterion only becomes meaningful from PR 2 onward. Do not read the skip as a
  failure. (The forecast also shows all four existing modules heading to MAJOR — that is the pre-existing w3id
  migration, unrelated to this work.)
- **`generate_docs.py` output is not byte-stable.** Regenerating swapped `Detail`/`Section` inside a union class
  in `docs/aec_drawing_metadata.html` — pyLODE set-ordering, semantically identical. It means CI's commit-back
  can produce phantom diffs. Not caused by this work; **worth its own GitHub issue.**

### 5. Published four research notes to GitHub Discussions

Separate task, same session. Copies of the internal ADIRO knowledge-base articles, in the **Ideas** category:

| Discussion | Source article |
| --- | --- |
| [#61](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/61) ADIRO title-block properties — Data vs Object property design | `RES-A-9`, **trimmed** |
| [#62](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/62) Evaluating a predicted KG against a ground-truth KG | `RES-A-21` |
| [#63](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/63) Ground-truth labelling: ontology-bound keys or verbatim captions? | `RES-A-22` |
| [#64](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/64) Building the ADIRO title-block TBox | `RES-A-23` (the revised version) |

Because **this repository is public**, each copy was processed before publishing:

- **Redacted** (verified absent from all four): client and project names, real source filenames, corpus
  statistics, applied security classifications, the InfoSec-concept pointers, the private LLM deployment
  reference, a reviewer's handle, and every `youtrack.cloud` URL.
- **Kept deliberately:** the *name* of the German VS classification scheme, because the
  `ConfidentialityClassification` scheme has to hold those values — what was removed is any statement that BH
  drawing stock is governed by it.
- **`RES-A-9` trimmed** — its ISO 7200 table now maps *clause number → ADIRO property → type → range*, dropping
  the reproduced field names and obligation column, since ISO texts are licensed and this repo is public. A
  header note states the reduction and points to the standards list.
- **Mirror header on each**, naming the source article, the as-of date, and that the canonical version is
  internal — so no one treats the GitHub copy as authoritative.
- Internal IDs left as plain text (not dead links); the four cross-link each other with real URLs.

**`RES-A-13` (the extraction test plan) was deliberately NOT published** — it carries client/project names and
classification material and needs a redaction pass plus sign-off from Alessio. The work, if wanted later, is a
scoped redaction of its dataset sections, not a rewrite.

### 6. Git state

**Everything above is staged but NOT committed** on `res-89-aec-titleblock-tbox`. 19 paths. Nothing pushed; no
PR opened.

### Next steps

**Blocking — before any domain terms are minted**

1. **Sign off the [RES-A-23 §1.1](https://bhmlrnd.youtrack.cloud/articles/RES-A-23) reconciliation (pass 0).**
   Proposal on the table: reuse `dm:` classes as ranges (A) + mint properties as a parallel assertion layer (B)
   + reject deprecate-and-migrate (C). Reviewers on RES-89: `alelom`, `Zaalouk`, `tianyang.huang`.
2. **Answer §11 q7** — is `dm:DrawingRevision` sufficient, or does the fuller
   [RES-A-9 §5](https://bhmlrnd.youtrack.cloud/articles/RES-A-9) revision model need its own class? Two revision
   classes in one imported suite is a real cost.
3. **Answer §11 q8** — where the SHACL shapes live, given that anything matching `src/*.ttl` is treated as an
   ontology module and a SHACL file would fail validation. Cheap to decide now.

**Then**

4. **PR 0** — this branch: worklog + repo plan + skeleton plumbing + the §1.1 decision record. File the GitHub
   issue first (ADIRO is open-source; GitHub → YouTrack is one-way, per
   [MAN-A-3](https://bhmlrnd.youtrack.cloud/articles/MAN-A-3)). Install Java and run the reasoner first if the
   PR should show a green gate.
5. **PR 1** — fill the two placeholder sections: `Organisation`, `SourceFile`, `BoundingBox` (if the proposal
   holds) and `assertsMetadataFor`. Note that needs a `Document` concept and `aec_drawing_metadata` has
   `DrawingSheet` but no `Document` — one more thing the reconciliation should settle.
6. **PRs 2 and 3 in parallel** (both depend only on PR 1) — the 17 core properties, and the SKOS enumerations.
   Watch ROBOT `duplicate_label` against `dm:` labels: a hit is the §1.1 signal, not noise.
7. **PR 4** — `scripts/build_extraction_profile.py` with the `tb:`-only filter as a *tested* behaviour, plus the
   shapes. The extraction experiment cannot properly start without this.

### Open threads / caveats

- **RES-89 is still `Backlog`.** Not moved to `In Progress` on purpose: its 16 h / `L` estimate predates the
  §1.1 reconciliation, so it should be re-estimated or the reconciliation split out as its own issue at Sprint
  planning. That is a planning decision, not an implementation one.
- **The blocking reasoning gate has not been run locally** (§4). Highest-priority verification gap.
- **`generate_docs.py` non-determinism** (§4) — unticketed.
- **Date stamps in the revised RES-A-23 and its published copy read `2026-08-10`**; the work was done
  `2026-08-11`. Cosmetic, but it is a factual stamp in published content — worth correcting on the next edit of
  those artefacts.
- **The `aec_titleblock` skeleton is deliberately term-free.** If a future session finds an "empty" module and
  assumes it was left unfinished, read §3 above before adding anything: the emptiness is the pass-0 gate.
