Changes from v{previous}, made when the layout field kinds entered `adiro_drawing_metadata` ([#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)). MINOR: CQ 6.4 gets its query; no entity, attribute, relation or competency question changes what it means.

- **FR 10 names the terms it derives**: the `LayoutFieldScheme` and its kinds `LayoutNumberField`, `LayoutTitleField` and `LayoutScaleField`, no longer proposed. The table of terms in §7 follows.
- **CQ 6.4 has its query** (§5), tested in `tests/test_uc03_competency_queries.py`: the assertions in force about the layout whose kind is in the scheme, each with its step, its run and its review. The note in §4 that it waited for its terms is replaced.
- **The provenance profile** names the scheme in its list of terms in the suite and in step 3.
- **The term placement of §7** says that `adiro_drawing_metadata` holds the scheme and its kinds.
