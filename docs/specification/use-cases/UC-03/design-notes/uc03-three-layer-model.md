# UC-03: Semantic, Geometry and Provenance

UC-03 represents cross-sheet references through three complementary responsibilities. These are **views of
one ADIRO suite**, not three databases or three new UC-03 ontology modules.

| Responsibility | Question it answers | ADIRO location and current state |
|---|---|---|
| Semantic | Which evidenced source reference exists, how is it composed, and which Sheet or Layout target has been accepted? | Existing `adiro_drawing_metadata` and `adiro_drawing_symbology`, extended under [#95](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/95); see [semantic references](uc03-semantic-references.md) |
| Geometry | Where are the source text, whole symbol, and actual output link region, and which artifact/page/coordinate frame interprets their numbers? | Shared `adiro_geometry` foundation in [PR #76](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/76); UC-03 roles and transforms tracked in [#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93) |
| Provenance | Which exact input, run, step, rule and revision produced or accepted the result? | The `adiro_provenance` terms UC-01 uses (files and pages, runs and steps, field assertions and their acceptance), as decided in [Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347); see the UC-03 [application profile](uc03-provenance-profile.md) *(amended in [Unreleased](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history))* |

An accepted target relationship belongs to Semantic. A bounding box alone does not resolve a target; a
resolved target alone does not prove that a clickable link was written to an output PDF. A detector's box
confidence differs from confidence in a text value or target interpretation.

The intended data path is:

```text
exact source PDF + page (DrawingFile, FilePage)
  -> steps of a run: text read, regions detected, numbers linked (InferenceMeta)
  -> field assertions for each value, each detected type and each candidate target, with their acceptance (record layer)
  -> accepted types, reference occurrences, composition and targets, promoted (query layer)
  -> selected geometry in a declared coordinate frame
  -> output artifact and actual link-emission evidence, if a link is delivered
```

Every target edge is promoted from an accepted field assertion, and the candidate targets of a linking step, an
abstention and the type of each detection, rejected or not, are assertions in the graph too, so what needs review is one query. The graph does
not contain an individual for each model answer or processing crop: those stay in evidence records, which the assertion
or step they belong to identifies. *(Amended in [Unreleased](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history): the candidates, abstentions and corrections were kept only
in evidence files.)* This is the UC-03 operating profile under [#96](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/96), not a claim that an exporter or end-to-end navigation pipeline has already populated the graph.

The Semantic extension can be reviewed independently of the remaining UC-03 Geometry and Provenance work.
The shared `BoundingBox`, `CoordinateFrame`, `InferredEntity` and `InferenceMeta` from [PR #76](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/76) are reused rather
than copied into a parallel UC-03 namespace.
