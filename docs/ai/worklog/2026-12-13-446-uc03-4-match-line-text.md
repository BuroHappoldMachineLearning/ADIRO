## 2026-12-13 - UC-03 UC03-4 separates match-line text from a graphical match-line marker ([#446](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/446))

- The UC03-4 row of §8 listed "Match Lines" as not covered, while `adsym:InlineLayoutDrawingReference` already corresponds to the match-line text of the A/E/C Graphics Standard (§5.8) and the semantic-references design note lists standalone references at a match line. The row now says the text is covered and a graphical match-line marker stays open (#37).
- Use-case history: `unreleased/446-uc03-4-match-line-text.md` (MINOR). No ontology term changes.
- Verified: `use_case_versions.py check --base origin/main`, `tests/test_docs_navigation.py`.
- Next: a comment on #37 with the narrowed scope.
- Review of #447: "Schedule references" had the same text-versus-graphic gap. A drawing number printed in a schedule is a `StandaloneDrawingReference` (its example image of a door schedule; the semantic-references design note), so the row and the entry now say it is covered, name both classes, and leave open only a graphical tag that points to a schedule row.
