## 2026-12-13 - UC-01 in plain words: what happens when a value is misread or missing ([#92](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/92))

The UC-01 page in plain words showed a title block read cleanly; the review of values (the core of UC-01's provenance) was only described in words. A second illustration, `UC-01/images/uc01-review.png`, follows a synthetic drawing ST-102 from what is printed, through its assertions, to the facts search reads: a value accepted by a confidence rule (G), a misread title rejected by a reviewer and replaced by an accepted correction (H, `adprov:supersedes`), and an empty author box recorded with the reason `Empty`, accepted by a reviewer, and no fact (J). A new section of the page explains the three paths and links the terms; the question table gains CQ 4.4/4.6 (no author, and why), which have recorded queries.

- `scripts/use_case_illustrations.py`: `uc01_review()`, registered in `ILLUSTRATIONS`; the other illustrations regenerate byte for byte.
- No ontology or specification change; the UC-01 ORSD is untouched.
- Verified: `tests/test_use_case_illustrations.py`, `tests/test_docs_navigation.py`, the worklog test; full suite as CI runs it (see the PR).
- The UC-03 page was not changed. The earlier BCU presentation covered UC-03 only, so it has no UC-01 material to reuse (answer to #92).
- Review (@alelom): J is reviewed like a value (the CQ 4.6 reasons say `Empty` is reviewed), so its card shows `ACCEPTED` by a reviewer, not "nothing to accept"; the question "why no author" is drawn under the J card, since CQ 4.6 reads the assertions (column 2), and the page says which questions read column 2; the checker field is named.
