# Changelog — checks

The data-validation shapes (`data-validation/`) and the UC-01 competency queries, released together as their own versioned
artefact ([#240](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/240)): tag `checks-v<semver>`, served under
`https://w3id.org/adiro/checks/<semver>/`. How to pin them, and what a version bump means here, is in
[../docs/contribute/data-validation.md](../docs/contribute/data-validation.md).
Format: [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

### Added
- **A `NotAttempted` assertion names the assertion it depended on** ([#353](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353)): a warning in `assertions.shacl.ttl` when the step of a `NotAttempted` assertion records no other field assertion with `prov:used` (or `inferredFrom`). That link is what keeps `NotAttempted` to a missing or not-accepted prerequisite; without it the assertion reads like a value left out by design. A warning, so data from a pipeline that cannot record the link yet still passes.
- **A warning when two layouts of a drawing have the same layout number** ([#358](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/358)), in `uc03-composition.shacl.ttl`. A layout reference such as "3/S601" is resolved within drawing S601, so two layouts numbered "3" make it ambiguous. A drawing may print two series that both start at "1", so it is a warning, raised when the drawing-set index is reviewed, and never fails a run ([#347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347), convention 4). A drawing is a `DrawingSheet` or anything with a `hasLayout`; its layouts are those linked by `hasLayout`, or by `contains` to a node typed `Layout`. Two numbers are the same when they are equal once the white space around them is removed (" 3" and "3"); case and leading zeros are kept ("A" and "a", "03" and "3" are different numbers). There is one warning per drawing and duplicated number, however many layouts share it, and it names the number.
- **Interrupted runs and the runs of an extraction job** ([#249](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/249)). Queries `cq-10-5.rq` (the runs with no end recorded, their last recorded work and the run that continued each) and `cq-10-6.rq` (the runs of each extraction job, read from `dcterms:isPartOf`, with the run each continues), and the shape file `runs.shacl.ttl` (a run or a step has at most one start, not after its end; a start or an end with no time zone is a warning). A run that recorded no step is found as what is part of its job without being a step, so the only run of a job that failed at once is listed too. Nothing that passed fails, except data with two starts or an end before the start.

### Changed
- **An assertion's outcome may be `NotAttempted`** ([#353](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353)): the field-assertion shapes accept the new outcome of `adiro_provenance`, and their message lists it.
- **An assertion's outcome may be `Inconclusive`** ([#352](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/352)): the field-assertion shapes accept the new outcome of `adiro_provenance`, and their message lists it. Data with an `Inconclusive` assertion was reported before. A reading's outcome is unchanged (`Empty`, `Illegible` or `Failed`).
- **The UC-03 composition shapes follow the reference terms to `adiro_drawing_symbology`** ([#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277), with [#271](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/271)): the inline-reference shape targets `InlineLayoutDrawingReference` of `adiro_drawing_symbology` and, still, the `InlineLayoutSheetReference` of `adiro_drawing_metadata`; the mention counts and the `denotesDrawingSheet` limit read the classes and the property from either module, so data typed with the IRIs the terms had in `adiro_drawing_metadata` is checked as before. Its two messages say "inline layout and drawing reference" instead of "inline layout and sheet reference".

## [1.0.0] — 2026-10-29

### Added
- **The first release of the checks** ([#240](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/240)). Every shape file of `data-validation/`, the public-release shapes included, and every recorded UC-01 competency query (CQ 1.3 to CQ 11.4, and the promotion; the integration example CQ-I 1 needs a reasoner and is not one), each in its own `.rq` file, with a `manifest.json` naming the module versions they were tested with.
