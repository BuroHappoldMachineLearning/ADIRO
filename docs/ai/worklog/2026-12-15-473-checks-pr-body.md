## 2026-12-15 - The checks' Release PR description is accurate under an override ([#473](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/473))

- "Driven by" gave the reason of the bump after the override ("an entry under `### Added`" for checks 3.1.0, which has none). `checks_body` now gives what the entries give, with its level, and that `config/release_overrides.json` raised it: "no entry added or marked **BREAKING:** (PATCH) — **raised to MINOR** by …".
- The "Before merging" checklist uses the rule of [#472](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/472): BREAKING for a query that answers differently for data that was valid before.
- The CQ 7.3 entry names `adiro_drawing_metadata` 10.1.0 (released 2026-12-15) and links `data-validation` by its published address, since a relative link breaks in the GitHub Release notes.
- Verified: the checks Release PR, prepare_release and changelog-entry tests (85). The Release PR (#468) is rebuilt from main after the merge.
- The "Before merging" item is split into short sub-points (what set the bump, when to mark **BREAKING:**, where an override goes), since as one paragraph it read as a wall of rules (maintainer).
