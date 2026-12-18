# Design decisions

The decisions on this page apply to the whole ADIRO suite. A decision that belongs to one use case sits with that
use case, under its **Design notes**:

- [UC-01 design notes](../use-cases/UC-01/design-notes/titleblock-vocabulary-review.md): the title-block vocabulary and its field surveys ([2026-09](../use-cases/UC-01/design-notes/titleblock-field-survey-2026-09.md), [2026-12](../use-cases/UC-01/design-notes/titleblock-field-survey-2026-12.md)).
- [UC-03 design notes](../use-cases/UC-03/design-notes/uc03-three-layer-model.md): the semantic, geometry and provenance layers, the reference expressions and the provenance profile.

The [main design decisions](#main-design-decisions) of the suite, wherever they are recorded, are summarised in one table
below, each with the alternative it rejected, the questions it serves and where it was settled.

## Main design decisions

Each row has a stable anchor, `#d1` to `#d8`, so a decision can be cited on its own
(for example `https://w3id.org/adiro/specification/design-decisions/#d5`). "Serves" names the competency questions (CQ)
and requirements (NFR) the decision is needed for, on the page that defines them.

| ID | Decision | Alternative rejected, and why | Serves | Settled in | Modules |
|---|---|---|---|---|---|
| <a id="d1"></a>D1 | A drawing, its revisions, the layouts on it, the file it is stored in and the page of that file it is on are individuals of their own (`DrawingSheet`, `DrawingRevision`, `Layout`, `DrawingFile`, `FilePage`). | One node per drawing that carries all of it: a file holds many drawings, and a drawing exists in many files (the PDF export, a scan, an earlier version). | [UC-01 CQ 9.1, CQ 9.3][uc01-g9] | [The file a drawing is stored in](file-and-page-metadata.md), [#192][i192] | `adiro_drawing_metadata`, `adiro_provenance` |
| <a id="d2"></a>D2 | Each reading of a field is a claim of its own, an `Assertion`: what was read, from which region, by which step, with what confidence, and how it was reviewed. | Storing only the value of each field: the provenance and the review history of each reading are lost, and readings that disagree cannot all be kept. | [UC-01 CQ 10.1, CQ 10.3][uc01-g10] | [#85][i85]; the class renamed from `FieldAssertion` in [#390][i390] ([Discussion #386][d386]) | `adiro_provenance` |
| <a id="d3"></a>D3 | A field with no value is still recorded: a claim with no value and one of seven outcomes (`AssertionOutcome`: `NotPrinted`, `Empty`, `Illegible`, `NotFound`, `Failed`, `Inconclusive`, `NotAttempted`). | Writing no triple: under the open-world assumption, a field that is not printed cannot then be told from one that was not found or not looked for. | [UC-01 CQ 4.6][uc01-g4], [CQ 3.6][uc01-g3] | [#187][i187], decided in [#85][i85] and [#179][i179]; `NotAttempted` in [#353][i353] | `adiro_provenance` |
| <a id="d4"></a>D4 | A correction is an assertion that `supersedes` an earlier one, and takes effect only once it is accepted (`hasAcceptance` `Accepted`); until then the earlier value stays in force. | A correction that takes effect at once: an unreviewed re-extraction would hide a value a person has accepted. | [UC-01 CQ 10.3][uc01-g10]; [UC-03 CQ 6.3][uc03-g6] | [#221][i221] | `adiro_provenance` |
| <a id="d5"></a>D5 | A region (a `BoundingBox`) is anchored to a page of a file in a declared `CoordinateFrame`: a named coordinate space, a unit and a profile. Each image of the page that a model sees is a pixel frame of its own, with its resolution. | The pixels of the image a model saw: every rendering at another resolution, and every crop, gives the same region new coordinates. | [UC-01 CQ 10.4][uc01-g10]; [UC-03 CQ 5.3][uc03-g5] | [Bounding boxes, coordinate frames and provenance](geometry-coordinate-frames.md), [#90][i90], [#239][i239] ([Discussion #235][d235]) | `adiro_geometry`, `adiro_provenance` |
| <a id="d6"></a>D6 | The statements queried (a drawing's `drawingTitle`, a detection's type) are derived from the assertions by one recorded SPARQL `CONSTRUCT`, the [promotion][uc01-entities]: each accepted assertion with a value that no accepted assertion supersedes gives one statement, with the property its kind maps to (`mapsToProperty`). | A filter on review status in every query, which every query must repeat; or inference at query time, which cannot conclude that no accepted correction exists under the open-world assumption. | [UC-01 CQ 3.5][uc01-g3], answered with no status filter, as are the other questions on direct statements | [#85][i85] | `adiro_provenance`, with the properties it writes in `adiro_drawing_metadata` and `adiro_drawing_symbology` |
| <a id="d7"></a>D7 | A printed reference (an `adsym:ReferenceExpression`, and each drawing number printed in it, a `DrawingIdentifierMention`) is an individual of its own, apart from the drawings and layouts it points to, and is linked to each target (`referencesLayout`, `denotesDrawingSheet`) only through an accepted assertion of that link. | The resolver writes the links directly: a wrong match becomes a link, and a number that matched nothing leaves no trace of why. | [UC-03 CQ 4.2, CQ 4.3][uc03-g4], [CQ 7.1][uc03-g7] | [UC-03 semantic references](../use-cases/UC-03/design-notes/uc03-semantic-references.md), [#95][i95] | `adiro_drawing_symbology`, `adiro_provenance` |
| <a id="d8"></a>D8 | The terms of PROV-O, GeoSPARQL, ISO 21597-1 (ICDD) and SKOS that ADIRO refers to are declared locally, as typing stubs or linked by `skos:closeMatch`; no external ontology is imported. | Importing them (`owl:imports`): their axioms, and those of their own imports, enter the blocking reasoning check of the suite. | [ORSD NFR 2, NFR 3][orsd-nfr] | [External ontology imports](external-ontology-imports.md), [Discussion #74][d74] | `adiro_provenance`, `adiro_geometry`, `adiro_drawing_metadata` |

[uc01-entities]: ../use-cases/UC-01/UC-01-Titleblock-Based%20Drawing%20Search.md#21-entities
[uc01-g3]: ../use-cases/UC-01/UC-01-Titleblock-Based%20Drawing%20Search.md#cq-group-3-revision-history-validates-fr-3
[uc01-g4]: ../use-cases/UC-01/UC-01-Titleblock-Based%20Drawing%20Search.md#cq-group-4-role-differentiated-persons-validates-fr-4
[uc01-g9]: ../use-cases/UC-01/UC-01-Titleblock-Based%20Drawing%20Search.md#cq-group-9-source-file-and-page-validates-fr-9
[uc01-g10]: ../use-cases/UC-01/UC-01-Titleblock-Based%20Drawing%20Search.md#cq-group-10-how-a-value-was-produced-validates-fr-10
[uc03-g4]: ../use-cases/UC-03/UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#cq-group-4-source-reference-occurrences-validates-fr-7-fr-8
[uc03-g5]: ../use-cases/UC-03/UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#cq-group-5-how-a-reference-was-found-and-read-validates-uc-01fr-9-fr-10-fr-11
[uc03-g6]: ../use-cases/UC-03/UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#cq-group-6-how-a-target-was-linked-and-reviewed-validates-fr-9-fr-10
[uc03-g7]: ../use-cases/UC-03/UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#cq-group-7-what-is-left-for-review-validates-fr-11
[orsd-nfr]: ../ORSD_v1.8.md#a-non-functional-requirements
[i85]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85
[i90]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/90
[i95]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/95
[i179]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/179
[i187]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/187
[i192]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/192
[i221]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/221
[i239]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/239
[i353]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353
[i390]: https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390
[d74]: https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/74
[d235]: https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/235
[d386]: https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/386

## Suite-wide decisions

- [The file a drawing is stored in](file-and-page-metadata.md): the file, the page and the coordinate frame kept apart, and their alignment to ISO 21597-1 and other vocabularies.
- [External ontology imports](external-ontology-imports.md): how ADIRO brings in terms from external vocabularies, and when it does not.
- [DAnO comparison](dano-comparison.md): where ADIRO overlaps DAnO, and why ADIRO mints its own terms.
- [Croissant, PROV-O and DAnO](croissant-comparison.md): what each does, and where Croissant fits ADIRO.
- [Bounding boxes, coordinate frames and provenance](geometry-coordinate-frames.md): a worked example that locates a title block.
- [Code lists that mean similar things](code-list-mappings.md): how the stages of different plans of work, and status codes and review states, are linked with `skos:closeMatch`.
- [Usage of annotation properties](usage-of-annotation-properties.md): annotation properties for pipeline-specific workflows.
- [Usage of restrictions for cardinality](usage-of-restrictions-for-cardinality.md): how class-level containment is expressed.
- [Ontology modularization](modularization/index.md): the module layout and its import hierarchy.
