# UC-03 provenance application profile

This profile says how UC-03 records where each reference, each mention and each target came from. It uses the terms of
`adiro_provenance` that UC-01 uses, so that the two use cases describe the same facts in the same way, and adds no
competing module. The model was decided in [Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347);
the first version of this profile ([#96](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/96)) was written
before `adiro_provenance` had the file and the page, the runs and steps of an extraction, text readings and step kinds.
*(Amended in [Unreleased](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history).)*

Most of the newer terms named below are in the suite: the step kind `adprov:EntityLinking`
([#351](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/351)), the outcomes `adprov:Inconclusive` ([#352](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/352)) and `adprov:NotAttempted`
([#353](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353)), the wider `adprov:RegionDetection` and `adprov:FieldKind` ([#354](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/354)), and
the field kinds `adsym:ReferencedLayoutField` and `adsym:ReferencedDrawingField` ([#355](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/355)) and
`adsym:ReferenceIdentifiersField` ([#356](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/356)). Three are still open: the layout field kinds
([#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)), the field kind of a detection's type ([#382](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/382), to be named `DetectedType`
after [Discussion #386](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/386)) and the property `looksFor`, by which a step names the class of region it
looks for ([#383](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/383)), which steps 5 and 7 will use.

## Two layers: the statements and the records they come from

The **query layer** holds the direct statements a consumer queries: `adsym:referencesLayout`, `adsym:denotesDrawingSheet`,
`admeta:layoutIdentifier` and the other properties of a drawing and its layouts. The **record layer** holds the
`adprov:FieldAssertion`s they were promoted from: what was read or matched, by which step of which run, and whether it was
accepted, by whom and under which rule. The promotion query of the
[UC-01 ORSD](../../UC-01/UC-01-Titleblock-Based%20Drawing%20Search.md) (the block `# Promotion`) writes a direct statement
for every accepted assertion that has a value, and UC-03 uses it unchanged: a target edge is promoted as a title-block value
is.

## How each step is recorded

A reference is found and resolved in the steps below. Each step is an `adprov:InferenceMeta` that is part of its run
(`dcterms:isPartOf`), with its model (`inferredWith`), its agent (`inferredBy`), its step kind (`hasStepKind`) and the
configuration and inputs it used (`prov:used`).

| # | Step | Produces | Recorded as | Step kind |
|---|---|---|---|---|
| 1 | Read the text layer of each page | positioned text | `adprov:TextReading` of the page or region | `TextRecognition` |
| 2 | Extract the drawing's fields from the title block (number, title, scale) | field values | `FieldAssertion`s with the kinds of the `TitleblockFieldScheme` | `FieldExtraction` |
| 3 | Extract each layout's number, title and scale from its caption | field values | `FieldAssertion`s promoted to `admeta:layoutIdentifier`, `layoutTitle` and `layoutScale` (the layout field kinds, [#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)) | `FieldExtraction` |
| 4 | Review the drawing-set index (a person, or a rule that settles a conflict between pages) and freeze it | accepted index | `hasAcceptance`, `acceptedBy` and `acceptedUnder` on the assertions of steps 2 and 3; the accepted, promoted values are the index | — |
| 5 | Find each printed drawing number on every page by matching the page text against the accepted index | `DrawingIdentifierMention` with its box | an `adgeom:BoundingBox` produced by the step, which used the index (`prov:used`) | `RegionDetection` |
| 6 | Link each drawing number found to its drawing | target drawing | one `FieldAssertion` per mention, kind `ReferencedDrawingField`, promoted to `adsym:denotesDrawingSheet` | `EntityLinking` |
| 7 | Detect reference symbols, and assign each drawing-number mention to the symbol that contains it | `ReferenceSymbol` with its box; `admeta:contains` the mention | the symbol's box; the containment threshold is part of the step's `adprov:Configuration` | `RegionDetection` |
| 8 | Read the layout numbers of a symbol, or parse an inline reference: rules first, then two models when the rules cannot decide, which must agree | `LayoutIdentifierMention`s and their text | each mention with a `TextReading`; an abstention as one assertion about the reference (convention 10) | `FieldExtraction` |
| 9 | Link each layout number to a layout of the accepted drawing | target layout | one `FieldAssertion` per member, kind `ReferencedLayoutField`, promoted to `adsym:referencesLayout` | `EntityLinking` |
| 10 | Draw a layout's box by hand | layout box | a `BoundingBox` from a step `inferredBy` a person, as UC-01 allows | — |
| 11 | Export the graph, plan the navigation, write links into a PDF | links | outside this profile ([#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93)) | — |

UC-03 reuses these UC-01 terms unchanged:

| What UC-03 records | UC-01 terms |
|---|---|
| The file and page a reference is on | `adprov:DrawingFile`, `adprov:FilePage`, `admeta:isOnPage`, `contentHash` with `hashAlgorithm` |
| The run, its steps, their model and configuration | a run as a `prov:Activity`; each step an `adprov:InferenceMeta`; `adprov:Configuration` with `prov:used` |
| Boxes and frames | `adgeom:BoundingBox` (an `InferredEntity`) and `CoordinateFrame`; the page size and rotation on the `FilePage` (`displayWidthPt`, `displayHeightPt`, `pdfRotationDeg`) |
| The printed text of a mention | a `TextReading` that `isReadingOf` the mention, so `ReferenceSymbol` needs no datatype property for it ([#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20)) |
| A target edge, its review and its correction | `FieldAssertion` with `hasValueEntity`, `hasAcceptance`, `acceptedBy`, `acceptedAt`, `acceptedUnder` and `supersedes`, and the promotion query |
| Grouping | one named graph per run and one for corrections, queried through the union default graph |

## Conventions

1. **Every target edge goes through assertion, acceptance and promotion.** The query layer keeps `referencesLayout` and
   `denotesDrawingSheet` as the direct statements consumers query; the record layer holds the assertions they were promoted
   from.
2. **One assertion per member, `assertedBy` the printed number.** `assertedAbout` is the subject of the promoted edge (the
   reference, or the drawing-number mention); `assertedBy` is the `LayoutIdentifierMention` or `DrawingIdentifierMention` the
   value was read from. Which printed number gave which target is then queryable on the record layer, which
   [#342](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/342) takes as the reason to defer `denotesLayout`.
3. **Automatic checks are acceptance, not steps.** A validation gate, a rule that settles a conflict and a person who freezes
   the index are recorded with `hasAcceptance`, `acceptedBy` (a software agent or a person) and `acceptedUnder` (the IRI of
   the versioned rule).
4. **A linking step accepts a unique match automatically.** One candidate: one assertion with its value, `Accepted` under the
   linker's rule. Several candidates: one assertion per candidate, all `Pending`, for a person to choose; several pending
   assertions about one mention are themselves the sign of the ambiguity, so no outcome is needed. None: one assertion with
   the outcome `NotFound`.
5. **Candidate targets go into the graph; candidate model answers do not.** The candidates of a linking step are existing
   layouts or drawings, few in number, and reviewing them in the graph follows the UC-01 rule that conflicting assertions are
   surfaced, not merged. The answers of the models in step 8 have no mention to hang on; they stay in evidence.
6. **The index is an input of the linking.** A linking step records with `prov:used` the version of the accepted index it
   matched against, a `prov:Entity` with an IRI per version. Each version of the index records the version it revises with
   `prov:wasRevisionOf`, so when the index changes, the results that used an earlier version are found by following that
   chain, and linked again.
7. **A layout is linked within the accepted drawing.** The step records with `prov:used` the accepted assertion of the drawing
   it linked within. If that assertion is later superseded, the layout results that depended on it can be found.
8. **One match, two steps.** Where one operation both finds a mention and links it (steps 5 and 6), it is recorded as two
   `InferenceMeta` in the same run, `RegionDetection` and then `EntityLinking`, so that an outcome is read against the right
   step kind (see the example below).
9. **The delivery manifest is split.** The model, configuration, code, input file, page size and rotation are in the graph.
   Which runs make up a delivery stays in the pipeline's delivery file, outside the ontology; a historical query loads that
   delivery's graphs. Detailed evidence (the reasons for an abstention, each model's answer, crops, scores) stays in evidence
   records, and the assertion or step it belongs to carries the record's identifier (`dcterms:identifier`).
10. **An abstention is an assertion about the whole reference.** When step 8 abstains it does not know how many layout numbers
    the reference has, so there is no member mention to hang an assertion on. One assertion is written about the reference
    (`assertedAbout` and `assertedBy` the `ReferenceSymbol` or the inline reference), with the outcome `Inconclusive` and the
    field kind `adsym:ReferenceIdentifiersField`, which is never promoted. Which references need review is then one query over the
    graph, as a missing title-block field is in UC-01.
11. **A detection that the models reject is reviewed in the graph.** When the detector finds a symbol and the two models of
    step 8 agree that it is not a reference symbol, the same kind of assertion is written about the symbol, with the outcome
    `NotFound` and `Pending`, for a person to confirm or overturn. It is told apart from an abstention by its outcome.

## One match, two steps: an example

The data is made up. A run finds the printed number "S601" on a page by matching the page text against version 3 of the
accepted index (step 5), then links it to drawing S601 (step 6). The two steps use the same index; the linking's assertion is
accepted under the linker's rule, as its only candidate, and the promotion writes the edge.

```mermaid
flowchart LR
    IDX["index, version 3<br/>(prov:Entity)"]
    S5["step 5<br/>InferenceMeta<br/>hasStepKind RegionDetection"] -- prov:used --> IDX
    S6["step 6<br/>InferenceMeta<br/>hasStepKind EntityLinking"] -- prov:used --> IDX
    M["DrawingIdentifierMention<br/>'S601'"] -- adgeom:hasBoundingBox --> B["BoundingBox"]
    B -- hasInferenceMeta --> S5
    A["FieldAssertion<br/>assertsFieldKind ReferencedDrawingField<br/>hasAcceptance Accepted"] -- assertedAbout / assertedBy --> M
    A -- hasValueEntity --> D["DrawingSheet S601"]
    A -- hasInferenceMeta --> S6
    M -. "denotesDrawingSheet<br/>(promoted)" .-> D
```

```turtle
@prefix adprov: <https://w3id.org/adiro/adiro_provenance#> .
@prefix adgeom: <https://w3id.org/adiro/adiro_geometry#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <https://example.org/adiro/uc03-profile#> .

ex:step5 a adprov:InferenceMeta ; dcterms:isPartOf ex:run1 ;
    adprov:hasStepKind adprov:RegionDetection ; prov:used ex:index-v3 .
ex:step6 a adprov:InferenceMeta ; dcterms:isPartOf ex:run1 ;
    adprov:hasStepKind adprov:EntityLinking ; prov:used ex:index-v3 .

ex:mention-S601 a adsym:DrawingIdentifierMention ;
    adgeom:hasBoundingBox ex:box1 .
ex:box1 a adgeom:BoundingBox ; adprov:hasInferenceMeta ex:step5 .

ex:assertion1 a adprov:FieldAssertion ;
    adprov:assertedAbout ex:mention-S601 ;
    adprov:assertedBy ex:mention-S601 ;
    adprov:assertsFieldKind adsym:ReferencedDrawingField ;
    adprov:hasValueEntity ex:drawing-S601 ;
    adprov:hasInferenceMeta ex:step6 ;
    adprov:hasAcceptance adprov:Accepted ;
    adprov:acceptedBy ex:linker ;
    adprov:acceptedUnder "https://example.org/rules/unique-match/1"^^xsd:anyURI .

# written by the promotion query:
ex:mention-S601 adsym:denotesDrawingSheet ex:drawing-S601 .
```

Had no drawing S601 been in the index, step 5 would not have found the number at all: it matches only numbers the index
holds. A number that step 5 finds but step 6 cannot link (for example, a drawing withdrawn from the index between the two
steps) gets an assertion with the outcome `NotFound`, which after `EntityLinking` reads "read, but no such drawing".

## No target, and why

| Situation | Recorded |
|---|---|
| A number was read, but no drawing or layout with that number is in the index | one assertion with the outcome `NotFound` (convention 4) |
| Several drawings or layouts match | one `Pending` assertion per candidate, for a person to choose (convention 4) |
| The layout numbers of a reference whose drawing has no accepted target | one assertion per layout number with the outcome `NotAttempted`; the step records the drawing's assertion it depended on with `prov:used` (convention 7), so the cause is one hop away |
| Step 8 abstains | one assertion about the reference with the outcome `Inconclusive` (convention 10) |
| The models reject a detected symbol | one `Pending` assertion about the symbol with the outcome `NotFound` (convention 11) |
| The step did not complete | the outcome `Failed` |
| An identifier left unresolved by design, such as a bare drawing number on its own page ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)) | no assertion: it is a property of the step's scope, not of each identifier, so it is stated once in the step's `adprov:Configuration` |

`NotAttempted` is only for a value the step did not look for because a value it depends on is missing or not accepted. It is
not used for what a step leaves out by design.

## A detection later found wrong

A detector that finds a reference symbol types it at once (`a adsym:ReferenceSymbol`), as a title-block detection in UC-01
types its region. A type is not an assertion, so it cannot be rejected. Until the suite decides how a type is recorded
([#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348), for UC-01 and UC-03 together), UC-03 keeps the type
the detection gives, and a query for confirmed reference symbols excludes the symbols with an accepted negative assertion
through one shared query fragment, kept in the UC-03 ORSD:

- only an **accepted** negative excludes a symbol: a symbol the models reject stays a reference symbol until a person
  confirms it, and a query lists the ones waiting for review;
- the fragment matches the outcome `NotFound` **and** the field kind `adsym:ReferenceIdentifiersField`: not `Inconclusive` or `Failed`,
  which do not say that the detection is wrong, and not the outcome alone, because a layout number that matched no layout is
  also a `NotFound` assertion about the same reference (convention 2);
- a negative that a later accepted assertion supersedes is ignored, as the promotion query does.

An accepted `NotFound` is a confirmed absence: a person or a rule has confirmed it.

## Identity, revisions and geometry

Scope drawing and layout identities to their source document; matching printed numbers in two PDFs must not
merge their identities. Preserve the full upstream occurrence, member and target identifiers in evidence.
A revised annotation artifact gets its own hash and an explicit crosswalk supported by preserved record
identity and PDF hash. Never replace the linker's pinned index implicitly with a later annotation
snapshot (convention 6). Record changed titles and boxes as revision differences. Unchanged instances retain their earlier
lineage; a local rerun gets a new step and records which delivery adopts it.

Bounding boxes carry one exact artifact/page frame, `page_display_pt`, `pt`, top-left origin, x right and
y down. The effective page size and rotation are recorded on the `FilePage`; already upright points are not rotated twice.
*(Amended in [Unreleased](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history): they were in the manifest.)*
A title region and a drawing-view region are different
geometry roles. A title literal is never an OWL individual with its own BoundingBox. Source Layout
membership requires unambiguous evidence; overlap and nested candidate views remain unresolved.

An unlocalisable reconstructed text block may retain independently accepted drawing resolution and explicit
source-evidence status. It receives no invented precise text box, source Layout owner or clickable link.
This is an application-profile distinction between semantic acceptance and navigation eligibility, not a new geometry
cardinality axiom. Where the producer, parameters or timing of a historical step were not recorded, the step says so rather
than reconstructing an invented execution.

## Composition and validation rules for UC-03 references

These rules are checked on the data, not asserted as OWL axioms:

- An `InlineLayoutDrawingReference` has exactly one `DrawingIdentifierMention` and at least one
  `LayoutIdentifierMention`, attached with `contains`.
- A `ReferenceSymbol` has at most one `DrawingIdentifierMention`.
- A mention has at most one accepted `denotesDrawingSheet` target.

**Why not OWL.** OWL reasons under the open-world assumption and does not assume that different names are
different things. An existential restriction (`contains some DrawingIdentifierMention`) would not report a
missing mention; it would infer an anonymous one with no source text, box or evidence. A `max 1` or functional
axiom would not report a second mention or a second sheet; it would infer that the two are the same individual
and merge them, silently, including two different drawing sheets that share a printed number. A completeness or
cardinality rule on detections is a closed-world check, so it belongs in validation (NFR 2 of the ORSD, [#84](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/84)).

**Status of the checks.** The three rules are SHACL shapes in `data-validation/uc03-composition.shacl.ttl`
([#168](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/168)), run by `scripts/validate_data.py`; the
[data validation page](../../../../contribute/data-validation.md) says how. *(Amended in
[Unreleased](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history): this said they were not yet
implemented.)*

**Pairing of numbers and targets.** The query layer holds the accepted target set of an inline reference. Which printed
layout number produced which target is read from the record layer: each target's assertion is `assertedBy` the printed
number (convention 2). *(Amended in [Unreleased](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history):
the pairing was kept only in evidence records.)*

Review and correction are recorded with acceptance and supersession, as in UC-01. Candidate scores, processing crops and
intermediate transforms stay in evidence records (convention 9).
