## 2026-12-12 - The current issue of a revision table is its latest-dated row ([#437](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/437))

The title-block survey found revision tables listed newest first in most projects and oldest first in some, and revision codes that do not sort by time (a C01 after a P04). UC-01's note on the current issue's date (added in v0.33 for #419) said "the latest dated row" without saying how to find it; it now says the row with the latest date, not its position or its code.
- Checked: no recorded UC-01 query picks a revision by its position or its code (ADIRO records no order of a drawing's revisions), so no query changes.
- Verified: `use_case_versions.py check`, `mkdocs build --strict`.
