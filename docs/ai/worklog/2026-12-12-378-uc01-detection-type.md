## 2026-12-12 - UC-01 records the type of a detection through assertion and acceptance ([#378](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/378))

The last documentation item of [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348): UC-01 now says how a detection is recorded, as UC-03 already did.

- UC-01 ORSD: a design note in §2.1 (the detected title block is an `InferredEntity` with its box until its `DetectedType` assertion is accepted; the promotion writes `rdf:type`; the box is never typed; below the gate it stays pending, rejected it is never typed; a later step reads `Accepted` or `Pending`), `DetectedType` in the §2.1 table, a §6 row, the §7 provenance and geometry rows, and a sentence under the CQ Group 11 queries. History entry in `UC-01/unreleased/378-detection-type.md` (MINOR); the deploy numbers it.
- No query changes: CQ 2.4, 8.4, 11.1, 11.2 and 11.4 read `a admeta:Titleblock`, which the unchanged promotion writes for an accepted detection; `test_the_promotion_writes_the_type_of_a_detection_only_from_an_accepted_type_assertion` already covers it. The effect is on data only: a pending or rejected detection is not typed, so CQ 11.4 lists its page and CQ 11.1/11.2 skip its text (stated in the ORSD).
- `uc01-in-plain-words.md`: step 1 says that the title block found is itself a proposal.
- UC-03 re-checked (ORSD §2.1 note, the CQ 1.1/1.2 note, CQ 7.5, the provenance profile, plain words, design notes): nothing stale, no change.
- §7 module diagram unchanged (it shows the module hierarchy only).
- Verified: `use_case_versions.py check`, `mkdocs build --strict`, the UC-01 query, docs-navigation, use-case-versions and worklog tests. Full suite left to CI.
- Next: none for #378; #348's work items are all done once this merges.
