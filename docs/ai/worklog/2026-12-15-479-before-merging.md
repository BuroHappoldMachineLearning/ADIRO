## 2026-12-15 - A short "Before merging" checklist in the Release PRs ([#479](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/479))

- The maintainer found the checklist of both Release PRs verbose and confusingly worded (#478). Each now has two items: the version in the table is right, with how to change it, and the changelog reads well. The checks' item links the BREAKING rule of data validation instead of restating it, and neither repeats that the branch is rebuilt (the description says so).
- Verified: checks Release PR, prepare_release and Release PR workflow tests (72). The two Release PRs pick it up on their next rebuild.
