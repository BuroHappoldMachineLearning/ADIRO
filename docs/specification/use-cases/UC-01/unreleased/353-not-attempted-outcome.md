Changes from v{previous}, made when the outcome `NotAttempted` was added to `adiro_provenance` ([#353](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353)). MINOR: the released CQ 4.6 query already returns any outcome as its reason, so no requirement or question changes what it asks; the page now names the new value.

- **CQ 4.6 gains the reason `NotAttempted`** (§4): a step that did not search because a value it depends on is missing or not accepted, looked for again once that value is accepted. A test pins it (`tests/test_uc01_competency_queries.py`).
- **The outcome-only assertions the promotion leaves out** (§2.1) list `NotAttempted`, and the design note of §2.1 lists the seven outcomes.
- **The `AssertionOutcome` row of §6** lists `NotAttempted`.
