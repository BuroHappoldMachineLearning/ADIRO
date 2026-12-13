## 2026-12-13 - `Elevation`: the ISO 10209 sentence names the clause and says how ADIRO differs ([#426](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/426))

The review of [#427](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/427) left one check open: whether `Elevation`'s ISO 10209:2022 §3.2.15 sentence ("a view on a vertical projection plane") paraphrases the standard or restates its definition. The reviewer could not read the clause, and it was not re-read here either (the ISO Online Browsing Platform asks to accept its terms first). The sentence is rewritten in the form `DrawingRevision` got in #427, which needs no comparison with the clause text: the clause number and the term name, then how ADIRO's term differs, in ADIRO's own words (narrower: one layout showing a building facade or an interior face; the ISO term is set by the projection plane, as recorded in the earlier reading of the clause).

- `src/adiro_drawing_metadata.ttl`: `Elevation` `rdfs:comment`, first sentence only. Docs regenerated.
- Changelog entry `changelogs/unreleased/adiro_drawing_metadata/426-elevation-iso-sentence.md` (an annotation change, PATCH).
- The `Elevation` row of #426's table is brought into line with the Turtle.
- Next: none.
