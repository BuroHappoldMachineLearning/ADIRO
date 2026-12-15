# UC-01: Titleblock-Based Drawing Search

> **Methodology:** LOT (Linked Open Terms) · **Use Case ID:** UC-01 · **Version:** 0.40 (draft) — see [§9 Version History](#9-version-history)

---

## 1. Use Case

| Field             | Content                                                                                                       |
| ----------------- | ------------------------------------------------------------------------------------------------------------- |
| **ID**            | UC-01                                                                                                         |
| **Title**         | Titleblock-Based Drawing Search                                                                               |
| **Statement**     | As an engineer, I want to search and filter drawings based on the information in the titleblock.              |
| **Primary Actor** | Engineer                                                                                                      |
| **Goal**          | Retrieve a set of drawings matching one or more titleblock metadata criteria, individually or in combination. |

> **Terminology note:** Throughout this ORSD, the user-facing term "drawing" refers to a `admeta:DrawingSheet` — the top-level, titleblock-bearing, searchable unit in the existing ontology. A drawing contains one or more `Layout`s, each of which carries its content type (Plan / Section / Detail / …) and discipline classification.

---

## 2. Information Needs Analysis

### 2.1 Entities

Things that exist independently and will become OWL Classes.

| Entity              | Module                              | Action | Rationale                                                                                |
| ------------------- | ----------------------------------- | ------ | ---------------------------------------------------------------------------------------- |
| `DrawingSheet`      | `adiro_drawing_metadata`              | REUSE  | The primary object being searched. UC-01 "Drawing" maps here.                            |
| `Layout`            | `adiro_drawing_metadata`              | REUSE  | A view region within a DrawingSheet; carries discipline and content-type classification. |
| `LayoutContentType` | `adiro_drawing_metadata`              | REUSE  | View type (Plan / Section / Elevation / Detail / Table / Perspective).                   |
| `DrawingRevision`   | `adiro_drawing_metadata`              | NEW    | Titleblock data (status, date, persons) changes per revision.                            |
| `Project`           | `adiro_drawing_metadata`              | NEW    | Drawings are grouped under a project.                                                    |
| `Person`            | `adiro_provenance`                    | NEW    | Authors, checkers, and approvers appear in the titleblock. *(Moved from `adiro_drawing_metadata` in [v0.9](#9-version-history).)* |
| `DrawingFile`       | `adiro_provenance`                    | NEW    | The file a drawing is stored in: a reference to a document, identified by its content hash. *(Added in [v0.9](#9-version-history).)* |
| `FilePage`          | `adiro_provenance`                    | NEW    | One page of a file, counted from 1; the drawing is on a page, not on a file. *(Added in [v0.9](#9-version-history).)* |
| `Configuration`     | `adiro_provenance`                    | NEW    | The settings a step of an extraction used (a prompt, rendering settings), kept as text. *(Added in [v0.17](#9-version-history).)* |
| `TextReading`       | `adiro_provenance`                    | NEW    | The text a step read from a title block or a whole page, or why it read none. *(Added in [v0.18](#9-version-history).)* |
| `StepKind`          | `adiro_provenance`                    | NEW    | What a step of an extraction did. UC-01 uses region detection, text recognition and field extraction; the list has other values, such as entity linking, which UC-01 does not use. *(Added in [v0.18](#9-version-history); amended in [v0.27](#9-version-history).)* |
| `DetectedType`      | `adiro_provenance`                    | REUSE  | The assertion kind of a detection's type: a detected title block is typed `Titleblock` by promotion once this assertion is accepted (design note below). *(Added in [v0.35](#9-version-history).)* |
| `Discipline`        | `adiro_discipline_core`                 | REUSE  | Existing class hierarchy (`Structural`, `MEP`, `Architectural`, …).                      |
| `StatusCode`        | `adiro_drawing_metadata`              | NEW    | The status or suitability a revision is issued with (S2, For Comment…), a concept of a code list. *(Amended in [v0.38](#9-version-history).)* |
| `Stage`             | `adiro_drawing_metadata`              | NEW    | The work stage a revision is issued at (RIBA Stage 4…), a concept of a plan of work, with its rank. *(Added in [v0.38](#9-version-history).)* ADIRO defines the stages of three plans of work, the RIBA Plan of Work 2020, the HOAI 2021 and the AIA phases, and links each HOAI and AIA stage to one RIBA stage (`skos:closeMatch`); a project may add a plan of its own. *(Amended in [v0.39](#9-version-history).)* |
| `PurposeOfIssue`    | `adiro_drawing_metadata`              | NEW    | What a revision is issued for (planning, tender, construction…), a concept of a code list. *(Added in [v0.38](#9-version-history).)* |
| `DrawingPackage`    | `adiro_drawing_metadata`              | NEW    | Drawings are grouped into volumes or packages within a project.                          |

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

> **Design note — DrawingSheet vs Layout:** A `DrawingSheet` may contain multiple `Layout`s, each with its own `LayoutContentType` and `Discipline`. Queries for "Structural Plan drawings" filter for drawings containing at least one Layout whose content type is `Plan` and whose discipline is (a subclass of) `Structural`.

> **Design note — Titleblock as visual region vs titleblock data:** The existing `admeta:Titleblock` class models the *visual region* on a drawing (for CV annotation). The *information* conventionally found inside it (`drawingIdentifier`, `drawingTitle`, …) is attached as datatype properties directly on `DrawingSheet`. The two layers coexist independently: a drawing has a drawing number whether or not its visual Titleblock region has been bounded in annotation.

> **Design note — `:Metadata` → `:MetadataContainer`:** The existing `:Metadata` class has been renamed to `:MetadataContainer` (team decision). It is the parent of `Titleblock`, `RevisionTable`, `Legend`, and `Note` — i.e. it models *visual supporting regions*, not semantic metadata. The rename avoids confusion with UC-01's datatype properties (`drawingIdentifier`, `drawingTitle`, etc.) on `DrawingSheet`.

> **Design note — DrawingType deprecated:** UC-01 v0.2 introduced `:DrawingType` (Plan, Section, Elevation, Detail, Schedule). This is the same axis as `admeta:LayoutContentType` (Plan, Section, Elevation, Detail, Table, Perspective). "Schedule" maps to `Table`. `DrawingType` is removed in v0.3 — `LayoutContentType` is reused.

> **Design note — Discipline reuse:** UC-01 v0.2 introduced `:Discipline` plus a `:disciplineCode` string property. The existing `adcore:Discipline` is already a full class hierarchy (`Structural`, `MEP` (`Mechanical`, `Electrical` > `Lighting`, `Plumbing`), `Architectural` (`Facade`, `FireLifeSafety`), `Masterplan`, `Civil`). v0.3 reuses it and drops `:disciplineCode` — discipline filtering uses `rdf:type` checks against the class hierarchy (e.g. `?disc a adcore:MEP`), which automatically rolls up sub-disciplines via `rdfs:subClassOf` reasoning.

> **Design note — curated values vs extracted assertions:** UC-01 attaches title-block information as datatype properties **directly on `DrawingSheet`** (`drawingIdentifier`, `drawingTitle`, …). That remains correct for a *validated* value. A second, parallel path exists for values that have been **machine-extracted and not yet validated**: an `adprov:Assertion` reifies the claim - what was read, from which region (`hasSource`), by what (`hasInferenceMeta`), with what confidence, and with the caption exactly as printed (`capturedCaption`) - bound to a field kind (`adprov:AssertionKind`) in the `TitleblockFieldScheme`. `adprov:mapsToProperty` names the UC-01 property a validated assertion is promoted to, and that property's domain is the class of the subject the value is about (`DrawingSheet`, `Titleblock`, `Project`, …): a region and a field kind meet only through assertions. The two coexist: UC-01's properties are the query surface, the assertion layer is the extraction and provenance record. A value moves from the assertion to the direct property when its assertion is **accepted** (`adprov:hasAcceptance` `Accepted`), by a pipeline rule (a confidence threshold, named by `adprov:acceptedUnder`) or by a person, and the acceptance records who and when (`acceptedBy`, `acceptedAt`). The assertions are never deleted, and the direct properties stay as the permanent query surface of accepted values ([#85](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85)). When a search settles on no value, or a step does not search, the assertion carries an outcome instead (`adprov:hasOutcome`: `Empty`, `Illegible`, `NotPrinted`, `NotFound`, `Failed`, `Inconclusive`, `NotAttempted`), and is never promoted. *(Added in [v0.4](#9-version-history); amended in [v0.10](#9-version-history), [v0.18](#9-version-history), [v0.21](#9-version-history) and [v0.29](#9-version-history).)* *(Amended in [v0.31](#9-version-history).)*

The promotion is a query that tooling runs on accepted assertions, not an inference. Each accepted assertion that has a value, and that no accepted assertion supersedes, directly or through a chain of corrections, gives one direct statement on its subject, with the property its field kind maps to (`adprov:mapsToProperty`). *(Amended in [v0.16](#9-version-history).)* *(Amended in [v0.31](#9-version-history).)*

```sparql
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>

# Promotion: the direct statements that accepted assertions give
CONSTRUCT { ?subject ?property ?value }
WHERE {
  ?assertion a ?assertionClass ;
             adprov:assertedAbout   ?subject ;
             adprov:hasAssertionKind|adprov:assertsFieldKind ?kind ;
             adprov:hasAcceptance   adprov:Accepted .
  VALUES ?assertionClass { adprov:Assertion adprov:FieldAssertion }   # the old class too, until stored data is migrated (#390)
  ?kind adprov:mapsToProperty|adprov:mapsToFieldProperty ?property .
  { ?assertion adprov:hasLiteralValue ?value } UNION { ?assertion adprov:hasValueEntity ?value }
  FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
}
```

An assertion that is pending, rejected, outcome-only (`NotPrinted`, `Empty`, `Illegible`, `NotFound`, `Failed`, `Inconclusive`, `NotAttempted`) or superseded by an accepted assertion gives nothing. This holds for data that passes [`assertions.shacl.ttl`](https://github.com/BuroHappoldMachineLearning/ADIRO/blob/main/data-validation/assertions.shacl.ttl), which allows an assertion one acceptance status and at most one outcome: the query itself promotes an assertion that carries `Accepted` among several statuses. The query reads the field-kind concepts too, so it runs over the data together with the ontology. *(Added in [v0.11](#9-version-history), amended in [v0.14](#9-version-history), [v0.28](#9-version-history) and [v0.29](#9-version-history).)*

**Supersession takes effect when the superseding assertion is accepted.** An assertion that `supersedes` another proposes to replace it; until it is accepted, the earlier one stays in force, so an unreviewed re-extraction does not remove a reviewed value. A person's correction is an assertion that person accepts, so it takes effect at once. A value known to be wrong is withdrawn by rejecting its own assertion, whether or not a replacement is ready. An accepted assertion withdraws every assertion it supersedes, directly or through a chain, even when an assertion in between was never accepted, so a chain gives at most one value. Every assertion stays as a record, and no timestamp decides. *(Added in [v0.16](#9-version-history).)*

| A, the earlier assertion | B, which supersedes A | Promoted |
|---|---|---|
| Accepted, with a value | Pending | A's value |
| Accepted, with a value | Rejected | A's value |
| Accepted, with a value | Accepted, with a value | B's value |
| Accepted, with a value | Accepted, outcome-only (such as `NotPrinted`) | nothing |
| Rejected | Pending | nothing |

The query gives the whole current set of direct statements. A store that keeps them replaces the statements it derived before with this set: adding the new set to the old one would leave a withdrawn value in place.

> **Design note — a detection and its type.** A step that detects a region, such as the title block, writes the detected entity as an individual of its own, linked to its box by `adgeom:hasBoundingBox`, and an assertion of kind `adprov:DetectedType` about it, whose value (`hasValueEntity`) is the class detected, such as `admeta:Titleblock`, with its confidence (`hasConfidence`) and the step that made it (`hasInferenceMeta`). Until that assertion is accepted, the entity is only an `adprov:InferredEntity`. The box itself is never typed with the detected class: the box and the title block drawn in it stay two individuals. `DetectedType` maps to `rdf:type`, so the promotion query above writes `a admeta:Titleblock` once the assertion is `Accepted`, at the confidence gate (`acceptedUnder`) or by a person, as it does for a value. A detection below the gate stays `Pending`, and untyped, until a person accepts or rejects it; a rejected detection is never typed. The questions that find a title block by its type (CQ 2.4, CQ 8.4, CQ 11.1 and CQ 11.2) therefore read only accepted detections, with no filter, and their queries are unchanged. CQ 11.4, which asks where no title block was found, also counts a detection whose type assertion is pending, as UC-03's CQ 5.5 does (note under the CQ Group 11 queries). A later step that works on a detection, such as reading the text of a detected title block, reads the type assertions that are `Accepted` or `Pending`, as it does for values. The value is a named class of the suite, never a literal and never `owl:Thing`; a detection whose class could not be decided records an outcome and no value. Decided in [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348); UC-03 records its detections in the same way ([UC-03 §2.1](../UC-03/UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#21-entities)). *(Added in [v0.35](#9-version-history).)*

> **Design note — Person vs Role:** `Person` models what an individual *is*, not the role they play. Roles (Author, Checker, Approver) are expressed as distinct Object Properties, not as subclasses of `Person`. Each applies to a `DrawingSheet` (the person the drawing names, for example the title block's "drawn by") and to a `DrawingRevision` (the person who made, checked or approved that revision, who can differ from the one named for the drawing). This keeps `Person` reusable across roles. A drawing that records no author of its own is read as authored by the authors of its revisions (the path `admeta:isAuthoredBy|admeta:hasRevision/admeta:isAuthoredBy`); a drawing that records its own author keeps just that author, so this is a reading convention and not an OWL entailment. It applies to the author only. *(Amended in [v0.8](#9-version-history).)*

### 2.2 Attributes — Datatype Properties

Characteristics of a single entity. **Datatype properties on `DrawingSheet` are attached directly — no intermediate "metadata container" entity.**

| Attribute        | Entity            | Module                 | Action | Expected Type | Notes |
| ---------------- | ----------------- | ---------------------- | ------ | ------------- | ----- |
| `drawingIdentifier`  | `DrawingSheet`    | `adiro_drawing_metadata` | NEW    | `xsd:string`  | Also known as "drawing number". |
| `drawingTitle`   | `DrawingSheet`    | `adiro_drawing_metadata` | NEW    | `xsd:string`  | |
| `hasScale`       | `DrawingSheet`, `Layout` | `adiro_drawing_metadata` | NEW    | `xsd:string`  | The general scale property; `drawingScale` and `layoutScale` are its sub-properties. With sub-property entailment a query on `hasScale` returns values recorded with either; without it, a drawing's scale is read with the path `admeta:hasScale\|admeta:drawingScale` and a layout's with `admeta:hasScale\|admeta:layoutScale`. *(Amended in [v0.7](#9-version-history).)* |
| `drawingScale`     | `DrawingSheet`    | `adiro_drawing_metadata` | NEW    | `xsd:string`  | The scale of the drawing as a whole: most often printed in the title block, also in general notes or other areas outside any layout. Never copied from a layout. Sub-property of `hasScale`. *(Added in [v0.7](#9-version-history).)* |
| `layoutScale`    | `Layout`          | `adiro_drawing_metadata` | NEW    | `xsd:string`  | The scale printed in a layout's own caption (or 'NTS' / 'As shown', verbatim); more specific than `drawingScale`; left empty when the layout prints none. Sub-property of `hasScale`. *(Added in [v0.7](#9-version-history).)* |
| `sheetSize`      | `DrawingSheet`    | `adiro_drawing_metadata` | NEW    | `xsd:string`  | Named for the drawing of paper, which has a size; also known as "drawing size". *(Noted in [v0.7](#9-version-history).)* |
| `revisionCode`   | `DrawingRevision` | `adiro_drawing_metadata` | NEW    | `xsd:string`  | |
| `issueDate`      | `DrawingSheet` or `DrawingRevision` | `adiro_drawing_metadata` | NEW    | `xsd:date` or `xsd:gYearMonth` | The date a drawing, or a revision of it, was issued; the title block's date is the drawing's, and "date authored" is the same property. *(Amended in [v0.8](#9-version-history).)* A month and year printed with no day is an `xsd:gYearMonth` (design note below). *(Amended in [v0.36](#9-version-history).)* |
| `personName`     | `Person`          | `adiro_drawing_metadata` | NEW    | `xsd:string`  | |
| `projectName`    | `Project`         | `adiro_drawing_metadata` | NEW    | `xsd:string`  | |
| `projectNumber`  | `Project`         | `adiro_drawing_metadata` | NEW    | `xsd:string`  | |
| `packageName`    | `DrawingPackage`  | `adiro_drawing_metadata` | NEW    | `xsd:string`  | |
| `statusLabel`    | `StatusCode`      | `adiro_drawing_metadata` | NEW    | `xsd:string`  | The text a status code of a project's own code list is printed as; the codes ADIRO defines carry theirs as `skos:notation`. *(Amended in [v0.38](#9-version-history).)* |
| `stageRank`      | `Stage`           | `adiro_drawing_metadata` | NEW    | `xsd:integer` | The position of a stage in its plan of work, compared only within one code list. *(Added in [v0.38](#9-version-history).)* Stages of two plans of work are compared by the rank of the RIBA 2020 stage each is linked to (`skos:closeMatch`). *(Amended in [v0.39](#9-version-history).)* |

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

> **Design note — issue dates printed as a month and year:** A drawing records its issue date as printed. A full date is an `xsd:date` (`"2024-01-15"`); a month and year printed with no day, as the A/E/C Graphics Standard 2.2 prints the issue date of its management block and the dates of its revision block (§2.1.9, §7.3), is an `xsd:gYearMonth` (`"2014-10"`), and is never completed with a day: a stored `2014-10-01` could not be told from a printed "1 October 2014" afterwards ([#424](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424)). An `IssueDateField` assertion records the value with the same datatype, and the [promotion](#21-entities) writes it unchanged. A month is a recorded date, so a drawing dated with one is not listed by CQ 3.5; compared with a day, it is an interval, which CQ 3.2 reads (§4). A data check reports an `issueDate` of any other datatype (`uc01-dates.shacl.ttl`). Neither datatype is in the OWL 2 datatype map: a reasoner accepts the values, and an OWL 2 DL profile check reports every such data value, a full date as much as a month. *(Added in [v0.36](#9-version-history).)*

#### Where a scale is printed, and which property records it

| Where the scale is printed | Recorded as | Note |
| -------------------------- | ----------- | ---- |
| In the title block (the "Scale" cell), the usual place | `drawingScale` on the `DrawingSheet` | The drawing's nominal scale. |
| In a general note or another area of the drawing outside the title block and outside any layout ("all drawings 1:50 unless noted") | `drawingScale` on the `DrawingSheet` | Whether such a scale applies to the whole drawing is judged from its context when the value is extracted; that is a matter for extraction, not for the ontology. |
| In a layout's own caption | `layoutScale` on that `Layout` | More specific than the drawing's, and may differ from it (a 1:500 plan on a 1:50 drawing). |
| In the caption of the only layout detected on the drawing | `layoutScale` on that `Layout`, and nothing on the drawing | Not repeated as `drawingScale`. A scale belongs to a drawing view: if more layouts are detected later, a `drawingScale` copied from the first would no longer be true of the drawing. |
| A layout printing "NTS" or "As shown" instead of a ratio | `layoutScale` with that text, verbatim | Tells a layout drawn out of scale apart from one that prints no scale. |
| A layout printing no scale | nothing | `layoutScale` stays empty; the drawing's scale is not written into it. |

What scale applies to a layout is answered by a query (CQ 1.4), not by a stored value: the layout's own `layoutScale` if it has one, otherwise the drawing's scale, reported as "assumed from drawing". The fallback is an assumption (a scale can be missing by mistake), so it is never asserted as a `layoutScale`, which would present an assumption as a printed value. "No scale" (CQ 1.5, CQ 1.6) is a closed-world check: OWL reads a missing value as "not stated", never as an error, so a `someValuesFrom` restriction would only make a reasoner infer that a scale exists. Such checks are queries, or SHACL shapes in `data-validation/` ([#168](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/168)); there is none for scale yet. *(Amended in [v0.24](#9-version-history).)*

### 2.3 Relations — Object Properties

Links between two entities. New properties are wired into the existing generic top-level properties via `rdfs:subPropertyOf`.

| Relation              | Domain            | Range               | Module                 | Action | `subPropertyOf`         |
| --------------------- | ----------------- | ------------------- | ---------------------- | ------ | ----------------------- |
| `contains` (drawing)    | `DrawingSheet`    | `Layout` (1..*)     | `adiro_drawing_metadata` | REUSE  | —                       |
| `hasProperty`         | `Layout`          | `LayoutContentType` | `adiro_drawing_metadata` | REUSE  | —                       |
| `hasDiscipline`       | `Layout`          | `Discipline` (min 1)| `adiro_discipline_core`    | REUSE¹ | —                       |
| `hasRevision`         | `DrawingSheet`    | `DrawingRevision`   | `adiro_drawing_metadata` | NEW    | `admeta:contains`     |
| `belongsToProject`    | `DrawingSheet`    | `Project`           | `adiro_drawing_metadata` | NEW    | (top-level)             |
| `assertsProject`      | `Titleblock`      | `Project`           | `adiro_drawing_metadata` | NEW    | (top-level)             |
| `belongsToPackage`    | `DrawingSheet`    | `DrawingPackage`    | `adiro_drawing_metadata` | NEW    | (top-level)             |
| `assertsPackage`      | `Titleblock`      | `DrawingPackage`    | `adiro_drawing_metadata` | NEW    | (top-level)             |
| `isAuthoredBy`           | `DrawingSheet` or `DrawingRevision` | `Person` | `adiro_drawing_metadata` | NEW    | (top-level)             |
| `isCheckedBy`          | `DrawingSheet` or `DrawingRevision` | `Person` | `adiro_drawing_metadata` | NEW    | (top-level)             |
| `isApprovedBy`         | `DrawingSheet` or `DrawingRevision` | `Person` | `adiro_drawing_metadata` | NEW    | (top-level)             |
| `assertsRevision`      | `RevisionTable`   | `DrawingRevision`   | `adiro_drawing_metadata` | NEW    | (top-level)             |
| `isOnPage`            | `DrawingSheet`    | `FilePage`          | `adiro_drawing_metadata` | NEW    | (top-level)             |
| `belongsToFile`       | `FilePage`        | `DrawingFile`       | `adiro_provenance`       | NEW    | (top-level)             |
| `dcterms:isPartOf`    | `InferenceMeta` (a step) | `prov:Activity` (a run) | `adiro_provenance` (typing stub) | NEW | (external) *(Added in [v0.17](#9-version-history).)* |
| `isReadingOf`         | `TextReading`     | `Titleblock` or `FilePage` | `adiro_provenance` | NEW | (top-level) *(Added in [v0.18](#9-version-history).)* |
| `coversRegion`        | `CoordinateFrame` (a crop) | `BoundingBox` | `adiro_geometry` | NEW | (top-level) *(Added in [v0.19](#9-version-history).)* |
| `imageOf`             | `DrawingFile` (a kept image) | `CoordinateFrame` | `adiro_geometry` | NEW | (top-level) *(Added in [v0.19](#9-version-history).)* |
| `hasStatusCode`       | `DrawingRevision` | `StatusCode`        | `adiro_drawing_metadata` | NEW    | `admeta:hasProperty`  |
| `hasStage`            | `DrawingRevision` | `Stage`             | `adiro_drawing_metadata` | NEW    | `admeta:hasProperty` *(Added in [v0.38](#9-version-history).)* |
| `hasPurposeOfIssue`   | `DrawingRevision` | `PurposeOfIssue`    | `adiro_drawing_metadata` | NEW    | `admeta:hasProperty` *(Added in [v0.38](#9-version-history).)* |

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

¹ `adcore:hasDiscipline` has `rdfs:domain admeta:Layout`, with a `min 1` restriction on `Layout` (G5, resolved). *(Amended in [v0.24](#9-version-history).)* Discipline characterises the layout itself, not its content type — and the two are orthogonal axes (see design note below). Pending @alelom / @m-asakihattori sign-off.

> **Design note — two orthogonal axes on Layout:**
>
> ```
> Layout
>   ├── hasProperty   → LayoutContentType  (exactly 1: Plan / Section / Detail / …)
>   └── hasDiscipline → Discipline         (min 1: Structural / Facade / MEP / …)
> ```
>
> Content type describes the view nature; discipline describes the engineering domain. A Layout carries one independent value on each axis.

---

## 3. Functional Requirements

Each FR describes one representational capability the ontology must have, in implementation-neutral language.

**Obligation levels:** MUST = mandatory for current scope; SHOULD = important but deferrable; MAY = optional extension.

---

**FR 1 — Drawing Identity Fields**

> The ontology MUST represent the core identity fields of a drawing — drawing number, title, scale, and sheet size — such that drawings can be retrieved and distinguished by these fields.

- Source: UC-01
- Derived terms: `admeta:DrawingSheet` (REUSE), `admeta:drawingIdentifier`, `admeta:drawingTitle`, `admeta:hasScale`, `admeta:drawingScale`, `admeta:sheetSize` (NEW datatype properties on `DrawingSheet`); `admeta:layoutScale` (NEW, on `Layout`). `drawingScale` and `layoutScale` are sub-properties of `hasScale`. *(Amended in [v0.7](#9-version-history).)*

---

**FR 2 — Project Membership**

> The ontology MUST represent the relationship between a drawing and the project it belongs to, such that all drawings within a given project can be retrieved as a set.

- Source: UC-01
- Derived terms: `admeta:Project` (NEW), `admeta:belongsToProject` (NEW), `admeta:assertsProject` (NEW, from a `Titleblock` to the project it names), `admeta:projectName`, `admeta:projectNumber` (NEW datatype properties on `Project`)

---

**FR 3 — Revision History and Temporal Metadata**

> The ontology MUST represent multiple revisions of the same drawing as distinct entities, each carrying a revision code, an issue date, and the stage, purpose of issue and status it was issued with, such that both the current state and the full revision history of a drawing can be queried.

- Source: UC-01
- Derived terms: `admeta:DrawingRevision` (NEW), `admeta:hasRevision` (NEW, `subPropertyOf admeta:contains`), `admeta:assertsRevision` (NEW, from a `RevisionTable` to each revision it lists), `admeta:revisionCode`, `admeta:issueDate` (NEW); the stage, purpose of issue and status are FR 7's. *(Amended in [v0.38](#9-version-history).)*

---

**FR 4 — Role-Differentiated Person Attribution**

> The ontology MUST distinguish between the roles of Author, Checker, and Approver as separate relationships between a person and a drawing, and between a person and a revision of it, such that drawings can be filtered by a specific person in a specific role, and a drawing with no recorded person in a required role can be found.

- Source: UC-01
- Derived terms: `adprov:Person` (NEW; in `adiro_provenance`), `admeta:isAuthoredBy`, `admeta:isCheckedBy`, `admeta:isApprovedBy` (NEW, top-level), `admeta:personName` (NEW)

> **Design note — inverse properties:** ADIRO declares **no** named inverse properties and no `owl:inverseOf` axioms. Only forward properties are modelled; reverse navigation uses the SPARQL inverse path, e.g. `?rev ^admeta:hasRevision ?sheet`. Decided project-wide in [#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21). *(Changed in [v0.4](#9-version-history).)*

---

**FR 5 — Discipline Classification**

> The ontology MUST support filtering drawings by engineering discipline, reusing the existing `adcore:Discipline` class hierarchy (`Structural`, `MEP`, `Architectural`, `Facade`, `FireLifeSafety`, `Masterplan`, plus their sub-disciplines), attached at the `Layout` level via `adcore:hasDiscipline`.

- Source: UC-01
- Derived terms: `adcore:Discipline` (REUSE), `adcore:hasDiscipline` (REUSE; its domain is `admeta:Layout`) *(Amended in [v0.24](#9-version-history).)*
- Note: `disciplineCode` from v0.2 is **removed** — filtering uses `rdf:type` against the class hierarchy, which gives automatic sub-discipline rollup (querying `adcore:MEP` auto-includes `Mechanical`, `Electrical`, `Plumbing`).
- Note: `Civil` is a direct subclass of `adcore:Discipline`. *(Amended in [v0.24](#9-version-history).)*

---

**FR 6 — Layout Content Type Classification**

> The ontology MUST support filtering drawings by view type, reusing the existing `admeta:LayoutContentType` controlled vocabulary (`Plan`, `Section`, `Elevation`, `Detail`, `Table`, `Perspective`), attached at the `Layout` level via `admeta:hasProperty`.

- Source: UC-01
- Derived terms: `admeta:LayoutContentType` (REUSE), `admeta:Layout` (REUSE), `admeta:hasProperty` (REUSE)
- Note: UC-01 v0.2's `:DrawingType` (with subclasses Plan / Section / Elevation / Detail / Schedule) is **removed** — `admeta:LayoutContentType` already provides this. "Schedule" maps to the existing `admeta:Table` subclass.

---

**FR 7 — Stage, Purpose of Issue and Status** *(Amended in [v0.38](#9-version-history).)*

> The ontology MUST represent the stage, the purpose of issue and the status of each drawing revision, each as a value of a code list, such that drawings can be filtered by the stage, purpose or status of their latest revision or of any earlier one, and stages can be compared by their order in a plan of work.

- Source: UC-01
- Derived terms: `admeta:Stage`, `admeta:hasStage`, `admeta:stageRank` (NEW); `admeta:PurposeOfIssue`, `admeta:hasPurposeOfIssue` (NEW); `admeta:StatusCode` (NEW, re-scoped to the status or suitability of an issue), `admeta:hasStatusCode` (NEW, `subPropertyOf admeta:hasProperty`), `admeta:statusLabel` (NEW); the code lists `RIBAPlanOfWork2020StageScheme`, `PurposeOfIssueScheme`, `ReviewStateScheme` and `UKNationalAnnex2021SuitabilityScheme`, and the field kinds `StatusField`, `StageField` and `PurposeOfIssueField` (NEW). `hasStage` and `hasPurposeOfIssue` are sub-properties of `admeta:hasProperty`, as `hasStatusCode` is.

> **Design note — three values of a revision.** A title block can print where the project is in its plan of work (the *stage*, such as RIBA Stage 4), what the issue is for (the *purpose of issue*, such as tender) and how far it may be relied on or what review it awaits (the *status*, such as the suitability code S3 or "For Comment"). They are three values, not one: UK drawings print a stage and a separate purpose on the same drawing, a tender can be issued at RIBA Stage 3 or Stage 4, and review states recur at every stage ([#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263), from the desk research and the survey of [#437](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/437)). Each is recorded on the `DrawingRevision`, since each changes from one issue to the next, and each is a `skos:Concept` in the scheme of its code list (`skos:inScheme`), typed with the class its property ranges over (`Stage`, `PurposeOfIssue`, `StatusCode`), so the same printed code in two conventions ("CD" as a US phase and as a RIBA stage) stays two values. ADIRO defines the code lists UC-01's questions use: the stages of three plans of work, the RIBA Plan of Work 2020 (UK), the work stages (Leistungsphasen) of the HOAI 2021 (Germany) and the phases of an architect's services as the AIA names them (US), each stage with its rank in its plan (`stageRank`), so "Stage 4 or later" is a numeric filter *(Amended in [v0.39](#9-version-history).)*; a list of purposes of issue; a list of review states (preliminary, for information, for comment, for review, for approval, approved); and the suitability codes of the UK National Annex to BS EN ISO 19650-2, 2021 edition. A project whose drawings use another code list (an earlier RIBA plan, a client's framework) records it as a `skos:ConceptScheme` of its own, in its own namespace, with its concepts typed with the same classes and its stages ranked. The caption does not tell which of the three a value is: "Status", "Suitability" and "Purpose of Issue" each hold all three kinds of value in practice, so an extraction chooses the field kind (`StatusField`, `StageField`, `PurposeOfIssueField`) by the code list that holds the value read, and one printed value can give two assertions, each of its own kind ("RIBA Stage 3, Planning" gives a stage and a purpose; "Approved for Construction" gives the status Approved and the purpose construction). A value that no code list of the project holds, such as a client's own "Issued for Coordination", is still recorded, as a claim: its kind is the one its caption names ("Status" gives `StatusField`), its text stays in the reading of the region (`readText`), and the assertion has no value and stays `Pending`, so it is not promoted; once someone places the value in a code list, an assertion of the kind that list gives, with that concept as its value, is accepted and promoted. It supersedes the claim when its kind is the caption's; otherwise the claim is rejected and the new assertion stands beside it, since an assertion supersedes only one about the same subject and of the same kind (`dv:SupersedesTheSameThing`). *(Added in [v0.38](#9-version-history).)* The P or C prefix of a revision code is part of `revisionCode`, not a fourth value. *(Added in [v0.38](#9-version-history).)*

> **Design note — stages of different plans of work.** A stage is ranked within its own plan of work, and the plans do not divide a project alike: the HOAI separates the permit application (LPH 4) from the design, and the tender into its preparation (LPH 6) and the award (LPH 7); the AIA phases start with the design; the RIBA Plan of Work 2020 treats a planning application and procurement as tasks that can fall in more than one stage, not as stages. Each HOAI and AIA stage is therefore linked with `skos:closeMatch` to the one RIBA 2020 stage it is closest to, and a question about stages across plans of work, such as CQ 7.3, compares the ranks of those RIBA stages. The pairs are ADIRO's judgement, stated by none of the three sources ([#466](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/466)):
>
> | HOAI 2021 | AIA | RIBA Plan of Work 2020 |
> |---|---|---|
> | LPH 1 Grundlagenermittlung | – | Stage 1 Preparation and Briefing |
> | LPH 2 Vorplanung | Schematic Design (SD) | Stage 2 Concept Design |
> | LPH 3 Entwurfsplanung, LPH 4 Genehmigungsplanung | Design Development (DD) | Stage 3 Spatial Coordination |
> | LPH 5 Ausführungsplanung, LPH 6 Vorbereitung der Vergabe, LPH 7 Mitwirkung bei der Vergabe | Construction Documents (CD), Bidding or Negotiation | Stage 4 Technical Design |
> | LPH 8 Objektüberwachung | Construction Administration | Stage 5 Manufacturing and Construction |
> | LPH 9 Objektbetreuung | – | Stage 6 Handover |
>
> Two kinds of pair are judgement calls. The permit planning (LPH 4) is matched to Stage 3, at whose end a planning application is often made, since the RIBA plan has no permit stage. The tender stages (LPH 6 and LPH 7) and bidding or negotiation are matched to Stage 4, in which the information to build from is completed, since the RIBA plan has no procurement stage. No stage of the other two plans is matched to Stage 0 or Stage 7. The links are close matches, not exact ones: `skos:exactMatch` is transitive, so LPH 3 and LPH 4, both close to Stage 3, would become equal. Each stage has one link, so the RIBA rank it is compared by is never ambiguous. A stage's number (`skos:notation`) is unique only within its list: the HOAI numbers 1 to 7 are also RIBA numbers, so a bare "Stage 3" does not say which plan of work it belongs to. An extraction chooses the list from the context (the plan of work the project follows, an "LPH", "LP" or "RIBA" prefix printed with the number, or the caption) and leaves a number the context does not settle `Pending`, as a value in no code list is. The status follows the same pattern: five UK National Annex codes are linked by `skos:closeMatch` to the review states, and CQ 7.2 and CQ 8.2 follow those links. The queries follow the links explicitly, in either direction, as they use no inference (§5). A project's own plan of work can be linked to the RIBA stages the same way, and its drawings then answer CQ 7.3 too; the suite-wide convention is on [Code lists that mean similar things](../../design-decisions/code-list-mappings.md). *(Added in [v0.39](#9-version-history).)*

---

**FR 8 — Package / Volume Grouping** — *Lowest priority*

> The ontology SHOULD represent the grouping of drawings into packages or volumes within a project, such that project-scoped and package-scoped searches can both be supported.

- Source: UC-01
- Derived terms: `admeta:DrawingPackage` (NEW), `admeta:belongsToPackage` (NEW), `admeta:assertsPackage` (NEW, from a `Titleblock` to the package it names, when it names one), `admeta:packageName` (NEW)

---

**FR 9 — Source File and Page**

> The ontology MUST say in which file, and on which page of it, a drawing is stored, identify and locate that file, and say where the file was obtained from, such that a drawing can be traced to its source, the drawings of a file can be listed, and a file can be found again. *(Amended in [v0.15](#9-version-history).)*

- Source: UC-01 (and every use case that must return to the source of an extraction)
- Derived terms: `adprov:DrawingFile` (NEW), `adprov:FilePage` (NEW), `admeta:isOnPage` (NEW), `adprov:belongsToFile` (NEW), `adprov:pageNumber` (NEW, from 1); the description of a file: `adprov:fileName`, `adprov:storageLocation`, `adprov:contentHash` and `adprov:hashAlgorithm`, `adprov:mediaType`, `adprov:fileCreatedAt`, `adprov:fileModifiedAt`, `adprov:fileCreatedBy`, `adprov:fileModifiedBy`, `adprov:pageCount`, `adprov:fileSize` (all NEW); where it was obtained from: `adprov:sourceLocation`, `adprov:sourcePage` (NEW in [v0.15](#9-version-history)), with `prov:wasDerivedFrom` from a file made from another; and of a page: `adprov:displayWidthPt`, `adprov:displayHeightPt`, `adprov:pdfRotationDeg` (moved from the coordinate frame)

> **Design note — drawing, file, page.** A PDF holds many drawings and one drawing can exist in several files, so a drawing is linked to the *page* it is on (`isOnPage`), and the page to its file (`belongsToFile`). The coordinate frame of `adiro_geometry` reads a page in one convention (`describesPage`). The measured size of a page is not `sheetSize`, which is the paper format the drawing is meant for. See [the file a drawing is stored in](../../design-decisions/file-and-page-metadata.md). *(Added in [v0.9](#9-version-history).)*

---

**FR 10 — How a Value Was Produced** *(Added in [v0.17](#9-version-history).)*

> The ontology MUST say which run of an extraction produced a recorded value, which step of that run and which model, with which configuration, what image of the page it saw (its resolution, and the region when it saw only part of the page), and which versions of the ontology the run used; and whether each run completed its work or was interrupted, which earlier run it continues, which extraction job it belongs to, and when each run started and ended; such that a value can be traced to the process that produced it, two runs can be compared, and the runs of one extraction can be gathered. *(Amended in [v0.19](#9-version-history) and [v0.25](#9-version-history).)*

- Source: UC-01 (every value read from a title block is produced by an extraction, and a reviewer must be able to see how)
- Derived terms: `adprov:InferenceMeta` (REUSE: a step), `adprov:inferredWith` (REUSE: the model of a step), `adprov:Configuration` and `adprov:configurationContent` (NEW), with the typing stubs `dcterms:isPartOf` (NEW: a step is part of its run), `prov:startedAtTime` (NEW: when a run started) and `prov:used` (REUSE: the configuration and the frame a step used, and the ontology versions a run used); `adgeom:CoordinateFrame` (REUSE: the image a step saw), `adgeom:resolutionDpi`, `adgeom:coversRegion` and `adgeom:imageOf` (NEW); `prov:wasInformedBy` (NEW typing stub: a run that continues an interrupted one), `prov:endedAtTime` (REUSE: when a run completed), `adprov:inferredAt` (REUSE: when a step ended) and `dcterms:isPartOf` (REUSE: a run is part of its extraction job) *(Amended in [v0.25](#9-version-history).)*

> **Design note — runs and steps.** An extraction run is a `prov:Activity`. Each of its steps (detecting the title block, reading its text, extracting the fields) is an `InferenceMeta` with the model it used (`inferredWith`), and is part of the run (`dcterms:isPartOf`). A value's assertion points to the step that produced it (`hasInferenceMeta`). What the step used besides its model is a `Configuration` (`prov:used`): a prompt, rendering settings, size limits, kept as text whose format ADIRO does not model, with no credentials in it. A configuration is identified by its content, so one used on every page of a run is one individual. The recommended IRI is built from a hash of the content: the SHA-256 of the UTF-8 bytes of `configurationContent` exactly as recorded, with no normalisation, in lowercase hexadecimal, appended to the producer's own namespace (for example `<producer namespace>/configuration/sha256-9f2c…`). So that the same configuration gives the same text, and the same IRI, whichever producer writes it, the producer writes the text with `\n` line endings and no trailing newline, and writes settings as JSON with sorted keys and no insignificant whitespace. The hash is not recorded: the content is, and anyone can compute it again. Where a configuration varies from page to page, the `InferenceMeta` of that page records it, so one step of a run can be several `InferenceMeta` with the same model; two runs are compared by run and model, not by the IRI of a step. The run records the ADIRO versions it used as `prov:used` their version IRIs (for example `<https://w3id.org/adiro/adiro_provenance/2.1.0>`), written in that form, which is how a query tells them from anything else the run used. The resolution a page was rendered at is not a configuration: coordinates depend on it, so it is recorded on the coordinate frame it gives. Every image a step feeds to its model is a pixel `CoordinateFrame` of the page with its resolution (`resolutionDpi`), and a crop is a frame limited to a region (`coversRegion`, a `BoundingBox` in another frame of the page); the step records the frame it used (`prov:used`), so the data says what each model saw without the image being kept. Between a frame and the page there is only a uniform scale, so no transform is recorded ([#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93) holds the general case). An image that is kept, for a viewer, is a `DrawingFile` that is an image of its frame (`imageOf`), with its `contentHash`, `mediaType` and a `storageLocation` that may be relative to the root of the dataset. *(Amended in [v0.19](#9-version-history).)* UC-03's provenance profile ([#96](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/96)) uses the same pattern. *(Added in [v0.17](#9-version-history).)*

> **Design note — interrupted runs and extraction jobs.** A long extraction can be interrupted by a cause outside it (a machine stops, a connection is lost) and is then restarted as a new run, which skips the pages the interrupted run had already recorded. The new run records that it continues the earlier one with `prov:wasInformedBy`: it used what that run recorded to decide what to skip. That links two runs, each a whole; a step stays part of its run (`dcterms:isPartOf`). A run records `prov:startedAtTime`, and `prov:endedAtTime` **only when it completed its work**, so a run with no end was interrupted or is still running, and the time of its last recorded work is the latest `inferredAt` of its steps. This reads the data as written, as the other UC-01 queries read an absence. An **extraction job** is the work of one extraction on its input with the same settings: a `prov:Activity` with its own start, which each of its runs is part of (`dcterms:isPartOf`). It holds a run that continues an interrupted one, and also a run started again with the same settings after a run that was stopped before it recorded anything, which therefore continues no run. A run that records no job is read as a job of its own. A step may record when it started (`prov:startedAtTime`) as well as when it ended (`inferredAt`), as PROV-O allows. How long a job or a step took is not asked here: durations, cost and failure rates describe how the process performed, which is outside ADIRO's scope ([Discussion #251](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/251)) and is left to the tools that run the extraction. A shape checks that a run or a step has at most one start, not after its end (`data-validation/runs.shacl.ttl`). *(Added in [v0.25](#9-version-history).)*

---

**FR 11 — Text Read from a Drawing** *(Added in [v0.18](#9-version-history); amended in [v0.30](#9-version-history))*

> The ontology MUST hold the text an extraction read from any region it detected, such as a title block, and from a whole page, with its language when it is known and whether or not any of it was read as a field, and why none was read (empty, illegible, or a step that failed, with its error); and it MUST say what kind of step each step of a run was and what a step looked for, such that a drawing can be found by any text of its title block, and the pages a run processed, and those on which a step detected none of what it looked for, can be listed.

- Source: UC-01 (a drawing is searched for by any word of its title block, not only by the fields read from it; a reviewer checks what a run covered)
- Derived terms: `adprov:TextReading`, `adprov:isReadingOf`, `adprov:readText`, `adprov:hasReadingOutcome`, `adprov:errorMessage`, `adprov:StepKind` (`RegionDetection`, `TextRecognition`, `FieldExtraction`) with `adprov:hasStepKind`, `adprov:looksFor`, and the outcome value `adprov:Failed` (all NEW)

> **Design note — readings and coverage.** A `TextReading` is an `InferredEntity`, so each has the step that produced it, and two runs that read the same title block keep two readings; the latest is the one whose run started last. It reads one thing (`isReadingOf`): a region, such as a `Titleblock`, or a whole `FilePage`. Its text is `readText`, with the language as the literal's language tag (`"Erdgeschoss"@de`) when it is known. A reading that read nothing has one outcome instead: `Empty`, `Illegible`, or `Failed` with its `errorMessage`; `Failed` is also an outcome of a field assertion. A step that failed before producing anything records its `errorMessage` on itself, so a detection that timed out is not read as a page with no title block. The latest reading of a target is the latest, whatever its outcome: a later failed reading hides an earlier text in CQ 11.2, which answers what the latest run read, while CQ 11.1 still finds the earlier text. A run with no recorded start counts as the oldest. The outcome of a reading is a property of its own (`hasReadingOutcome`), not `hasOutcome`, whose domain is `Assertion`: widening that domain would change what an existing property implies, and a reading is not a claim about a field. Every step says what kind of step it is (`hasStepKind`), and a step says what it looks for (`looksFor`), one value per class, such as `admeta:Titleblock`; a region detection of another use case, such as one that looks for printed drawing numbers, says so too. A region detection that states nothing it looks for is not read as a search for a title block, and the data checks warn of it (`steps.shacl.ttl`). "No title block detected" needs no term of its own: it is a page that a region detection that looks for a title block and did not fail used, with no title block on it; "not processed" is a page no step used. *(Added in [v0.18](#9-version-history); amended in [v0.30](#9-version-history).)* *(Amended in [v0.31](#9-version-history).)*

---

## 4. Competency Questions

CQs are grouped by the FR they validate. Each must be translatable directly into a SPARQL query against the term inventory above. Every group names, in its last column, the CQ of the [Suite ORSD](../../ORSD_v1.8.md) that each question answers for UC-01 ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86)): "(in part)" when the question answers only part of it, and "—" when it answers none. A question that reads a value printed in the title block answers CQ 1.1 (which descriptive elements were extracted from it) in part; one that reads only how a drawing is filed (`belongsToProject`, `belongsToPackage`) or how its layouts are classified does not. The questions on how a value was produced answer CQ 3.1 and CQ 4.4 in part, since each asks about one field of one drawing. CQ 2.3 (inconsistencies) is answered in part by the questions that compare a title block with how its drawing is filed, and by the closed-world checks, which report a value a drawing should have and lacks: CQ 1.5 and CQ 1.6 (the scale) and CQ 4.4 (the author). CQ 3.5 and CQ 4.5 are plain queries, not checks, and answer none. UC-01 answers none of CQG 5. *(Amended in [v0.34](#9-version-history).)*

### CQ Group 1 — Drawing Identity (validates FR 1)

| ID     | Competency Question                                              | Suite ORSD CQ |
| ------ | ---------------------------------------------------------------- | --- |
| CQ 1.1 | What drawings have a drawing number beginning with "ST-"?  | CQ 1.1 (in part) |
| CQ 1.2 | What is the title of the drawing with drawing number "ST-101"?     | CQ 1.1 (in part) |
| CQ 1.3 | What drawings are drawn at scale 1:50? (Only drawings with a drawing-level scale are returned; a drawing whose only scale is in its single layout's caption is not.) | CQ 1.1 (in part) |
| CQ 1.4 | What scale applies to this layout: its own, or otherwise its drawing's? | — |
| CQ 1.5 | Which drawings state no scale at all? | CQ 2.3 (in part) |
| CQ 1.6 | Which layouts have no scale of their own and sit on a drawing with no scale, so that their scale cannot be determined? | CQ 2.3 (in part) |
| CQ 1.7 | Which layouts are drawn at a different scale from their drawing? | — |

### CQ Group 2 — Project Membership (validates FR 2)

| ID     | Competency Question                                                 | Suite ORSD CQ |
| ------ | ------------------------------------------------------------------- | --- |
| CQ 2.1 | What drawings belong to project "HS 2-N 400"?                 | — |
| CQ 2.2 | How many drawings are currently registered under project "X"? | — |
| CQ 2.3 | Which project does the title block of drawing "ST-101" name? *(Added in [v0.8](#9-version-history).)* | CQ 1.1 (in part) |
| CQ 2.4 | Which drawings are filed under a project other than the one their title block names? *(Added in [v0.8](#9-version-history).)* | CQ 2.3 (in part) |

CQ 2.4 as a query (`assertsProject` is the title block's claim, `belongsToProject` the filing):

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 2.4: the drawings filed under another project than their title block names
SELECT ?drawing ?named ?filed WHERE {
  ?titleblock a admeta:Titleblock ;
              admeta:assertsMetadataFor ?drawing ;
              admeta:assertsProject     ?named .
  ?drawing admeta:belongsToProject ?filed .
  FILTER (?named != ?filed)
}
```

### CQ Group 3 — Revision History (validates FR 3)

| ID     | Competency Question                                                                         | Suite ORSD CQ |
| ------ | ------------------------------------------------------------------------------------------- | --- |
| CQ 3.1 | What is the latest revision code of the drawing with drawing number "ST-101"?                 | CQ 1.1 (in part) |
| CQ 3.2 | What drawings were issued after 1 January 2024, and which were issued in a month that contains that day, so may have been? *(Amended in [v0.36](#9-version-history).)* | CQ 1.1 (in part) |
| CQ 3.3 | How many revisions has drawing "ST-101" gone through, and what were their issue dates?        | CQ 1.1 (in part) |
| CQ 3.4 | From which revision table was revision "B" of drawing "ST-101" read? *(Added in [v0.8](#9-version-history).)* | — |
| CQ 3.5 | Which drawings have no recorded issue date of their own? *(Added in [v0.32](#9-version-history), amended in [v0.33](#9-version-history).)* | — |
| CQ 3.6 | For each drawing with no recorded issue date of its own, why: not printed, empty, illegible, not found, failed, inconclusive, not attempted, awaiting acceptance, rejected, accepted and not yet promoted, or recorded with no value? *(Added in [v0.32](#9-version-history), amended in [v0.33](#9-version-history).)* | — |

CQ 3.2 reads the drawing's own issue date, as CQ 3.5 does. A date printed as a month and year with no day is recorded as an `xsd:gYearMonth` (see the design note on issue dates under §2.2) and is read as an interval: it counts when the whole month lies after the day asked about, and a month that contains that day is returned apart, with `?possibly` true, since the drawing may have been issued on either side of it. No day is guessed. The query is given the first day it counts (2 January 2024 for "after 1 January 2024"), so a month that begins on that day counts in full, and it compares the dates as text (`YYYY-MM-DD`, `YYYY-MM`, without a time zone), which reads the two datatypes alike in every SPARQL engine; a comparison of typed values would drop every month, since a month and a date cannot be compared. Nothing limits a drawing to one issue date, so the query returns one row per drawing: a drawing with any own date or month definitely after the day is counted, with `?possibly` false, even when another of its dates is a month that contains the day; `?possibly` is true only when its sole dates after the day are months that contain it. `?issueDate` is the date that decided the row: the earliest, by its text, of the dates definitely after the day, or else the month that contains it. CQ 3.3 lists each revision's issue date as recorded, a month included; ordered by `STR(?date)`, a month comes before the dates within it. *(Added in [v0.36](#9-version-history).)*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX xsd:    <http://www.w3.org/2001/XMLSchema#>

# CQ 3.2: the drawings issued after 1 January 2024, one row each; ?possibly marks a drawing whose only own issue dates
# after that day are months that contain it; ?issueDate is the own issue date that decided the row
SELECT ?drawing ?issueDate ?possibly WHERE {
  {
    SELECT ?drawing (MIN(?key) AS ?decided) WHERE {
      ?drawing a admeta:DrawingSheet ; admeta:issueDate ?date .
      BIND ("2024-01-02" AS ?from)                     # the first day counted: the day after 1 January 2024, as YYYY-MM-DD
      BIND (DATATYPE(?date) AS ?type)
      BIND (SUBSTR(STR(?date), 1, 10) AS ?day)         # a date's YYYY-MM-DD, without its time zone
      BIND (SUBSTR(STR(?date), 1, 7) AS ?month)        # a month's (or a date's) YYYY-MM
      FILTER ((?type = xsd:date && ?day >= ?from) || (?type = xsd:gYearMonth && ?month >= SUBSTR(?from, 1, 7)))
      # "0" for a date or a month after the day, "1" for a month that contains it; the least key is the earliest date
      # definitely after the day, or, when there is none, the month that contains it
      BIND (IF(?type = xsd:gYearMonth && CONCAT(?month, "-01") < ?from, "1", "0") AS ?flag)
      BIND (CONCAT(?flag, " ", STR(?date), " ", STR(?type)) AS ?key)
    } GROUP BY ?drawing
  }
  ?drawing admeta:issueDate ?issueDate .
  FILTER (CONCAT(STR(?issueDate), " ", STR(DATATYPE(?issueDate))) = SUBSTR(?decided, 3))
  BIND (STRSTARTS(?decided, "1") AS ?possibly)
}
```

CQ 3.5 and CQ 3.6 ask CQ 4.4 and CQ 4.6 of the issue date *(Added in [v0.32](#9-version-history).)*. The reason tells a defect of the drawing from a gap in its reading. Unlike the author (CQ 4.4, where a revision's author counts), only the drawing's own issue date counts: it is the date of the drawing's current issue, a revision's date is that revision's, and the revisions recorded for a drawing may be incomplete or undated, so the latest dated of them need not be its current issue. *(Amended in [v0.37](#9-version-history).)* CQ 7.1, CQ 7.2 and CQ 8.2, which ask about revisions, read the latest one and mark an answer that an undated revision makes doubtful, as the note under CQ Group 7 says. *(Added in [v0.38](#9-version-history).)* *(Amended in [v0.40](#9-version-history).)* A drawing whose own date is missing is listed even when a revision is dated, and CQ 3.6 reads only the assertions about the drawing itself; CQ 3.3 lists each revision with its issue date. *(Amended in [v0.33](#9-version-history).)*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 3.5: the drawings with no recorded issue date of their own (a revision's issue date does not count)
SELECT ?drawing WHERE {
  ?drawing a admeta:DrawingSheet .
  FILTER NOT EXISTS { ?drawing admeta:issueDate ?date }
}
```

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>

# CQ 3.6: why a drawing has no recorded issue date of its own, one row per assertion about the drawing itself
SELECT ?drawing ?assertion ?value ?outcome ?acceptance ?reason WHERE {
  ?drawing a admeta:DrawingSheet .
  FILTER NOT EXISTS { ?drawing admeta:issueDate ?date }
  OPTIONAL {
    ?assertion adprov:assertedAbout ?drawing ; adprov:hasAssertionKind|adprov:assertsFieldKind admeta:IssueDateField .
    FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
    OPTIONAL { ?assertion adprov:hasLiteralValue|adprov:hasValueEntity ?value }
    OPTIONAL { ?assertion adprov:hasOutcome ?o }
    OPTIONAL { ?assertion adprov:hasAcceptance ?s }
    BIND (STRAFTER(STR(?o), "#") AS ?outcome)
    BIND (STRAFTER(STR(COALESCE(?s, adprov:Pending)), "#") AS ?acceptance)
  }
  BIND (IF(!BOUND(?assertion), "NotProcessed",
        IF(?acceptance = "Rejected", "Rejected",
        IF(BOUND(?outcome), ?outcome,
        IF(!BOUND(?value), "NoValue",
        IF(?acceptance = "Accepted", "AcceptedNotPromoted", "Pending"))))) AS ?reason)
}
```

CQ 3.6 reads the assertions of kind `IssueDateField` as CQ 4.6 reads those of kind `DrawnByField`, and its reasons are those of CQ 4.6; `AcceptedNotPromoted` is an accepted date that the promotion has not yet turned into `issueDate`. When the title block prints the date only in an issue / revision table, the extraction records the date of the current issue (its latest dated row: the extraction reads every row of the table, while the revisions recorded from it may be incomplete or undated, so a query over them may miss the current one) *(Amended in [v0.37](#9-version-history).)* as an `IssueDateField` assertion about the drawing itself, and its promotion gives the drawing's `issueDate`; the rows read as `DrawingRevision`s keep their own dates. *(Added in [v0.33](#9-version-history).)* The latest row is the one with the latest date, not the first or the last row: tables list their rows newest first or oldest first, and a revision code does not sort by time (a C01 can follow a P04), so neither the position of a row nor its code tells which is current ([#437](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/437)). *(Added in [v0.37](#9-version-history).)* Dates are compared as the note under CQ Group 7 says: a month printed with no day is the whole month, surely after another row's date only when the two do not overlap, so a month that contains another row's date, or two rows in the same month, do not settle which row is the latest; two rows with the same day are both latest. *(Added in [v0.38](#9-version-history).)* *(Amended in [v0.40](#9-version-history).)* A date line or a revision table printed with no entry is `Empty`; `NotPrinted` is a title block with no place for a date. Unlike CQ 4.4, CQ 3.5 is a plain query and not a check: whether every drawing must carry an issue date is not a requirement of this use case.

### CQ Group 4 — Role-Differentiated Persons (validates FR 4)

| ID     | Competency Question                                          | Suite ORSD CQ |
| ------ | ------------------------------------------------------------ | --- |
| CQ 4.1 | What drawings were authored by "J. Smith"?                     | CQ 1.1 (in part) |
| CQ 4.2 | What drawings were checked by "A. Chen"?                       | CQ 1.1 (in part) |
| CQ 4.3 | For drawing "ST-101 Rev C", who was the approving authority?   | CQ 1.1 (in part) |
| CQ 4.4 | Which drawings have no recorded author, neither their own nor a revision's? *(Added in [v0.8](#9-version-history).)* | CQ 2.3 (in part) |
| CQ 4.5 | Which drawings have no recorded checker, or no recorded approver? *(Added in [v0.8](#9-version-history).)* | — |
| CQ 4.6 | For each drawing with no recorded author, why: not printed, empty, illegible, not found, failed, inconclusive, not attempted, awaiting acceptance, rejected, accepted and not yet promoted, or recorded with no value? *(Added in [v0.10](#9-version-history), amended in [v0.13](#9-version-history), [v0.18](#9-version-history), [v0.28](#9-version-history) and [v0.29](#9-version-history).)* | — |

CQ 3.4 and CQ 4.4 as queries (CQ 4.5 is the same pattern with `isCheckedBy` or `isApprovedBy` alone, without the path through the revisions, which is for the author only):

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 3.4: the table a revision was read from
SELECT ?table WHERE {
  ?table a admeta:RevisionTable ;
         admeta:assertsRevision ?revision .
  ?revision admeta:revisionCode "B" .
}
```

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 4.4: the drawings with no recorded author (a revision's author counts when the drawing records none)
SELECT ?drawing WHERE {
  ?drawing a admeta:DrawingSheet .
  FILTER NOT EXISTS { ?drawing admeta:isAuthoredBy|(admeta:hasRevision/admeta:isAuthoredBy) ?person }
}
```

A drawing must have an author; whether it was checked or approved varies, so CQ 4.5 is a plain query and not a check. CQ 4.4 is a closed-world check: the ontology cannot state "every drawing has an author" (an OWL cardinality would infer an author, not report its absence), so the same rule is also a data-validation shape ([#179](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/179)). The query lists the drawings with no recorded person; it cannot say whether the extraction missed the author or the drawing names none; CQ 4.6 does.

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>

# CQ 4.6: why a drawing has no recorded author, one row per assertion about it or one of its revisions
SELECT ?drawing ?subject ?assertion ?value ?outcome ?acceptance ?reason WHERE {
  ?drawing a admeta:DrawingSheet .
  FILTER NOT EXISTS { ?drawing admeta:isAuthoredBy|(admeta:hasRevision/admeta:isAuthoredBy) ?person }
  OPTIONAL {
    ?drawing (admeta:hasRevision)? ?subject .
    ?assertion adprov:assertedAbout ?subject ; adprov:hasAssertionKind|adprov:assertsFieldKind admeta:DrawnByField .
    FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
    OPTIONAL { ?assertion adprov:hasLiteralValue|adprov:hasValueEntity ?value }
    OPTIONAL { ?assertion adprov:hasOutcome ?o }
    OPTIONAL { ?assertion adprov:hasAcceptance ?s }
    BIND (STRAFTER(STR(?o), "#") AS ?outcome)
    BIND (STRAFTER(STR(COALESCE(?s, adprov:Pending)), "#") AS ?acceptance)
  }
  BIND (IF(!BOUND(?assertion), "NotProcessed",
        IF(?acceptance = "Rejected", "Rejected",
        IF(BOUND(?outcome), ?outcome,
        IF(!BOUND(?value), "NoValue",
        IF(?acceptance = "Accepted", "AcceptedNotPromoted", "Pending"))))) AS ?reason)
}
```

The query reads the assertions about the drawing and about each of its revisions, following the reading convention of CQ 4.4, and gives one row per assertion, with its subject, so the causes of several revisions stay apart. An assertion has one value or one outcome, and one acceptance; one that records two (malformed data) gives a row for each, so the disagreement is visible. An assertion superseded by an accepted one is not read, as in the promotion; one superseded only by a pending or rejected assertion is still in force and has its row. The acceptance and the outcome are separate columns; an assertion with no acceptance recorded is `Pending`. The reason:

- `NotPrinted` is a defect of the drawing; `NotFound` and `Failed` (a step that did not complete) are retried; `Empty`, `Illegible` and `Inconclusive` (a step that found something but settled on no value) are reviewed; `NotAttempted` (a step that did not search because a value it depends on is missing or not accepted) is looked for again once that value is accepted. The acceptance column says whether that finding was accepted or still awaits review.
- `Pending` is a value found and awaiting acceptance.
- `Rejected` is an assertion a person or a rule rejected; its value or outcome is in its columns for inspection, and it is neither a finding nor awaiting review.
- `AcceptedNotPromoted` is an accepted value that the [promotion](#21-entities) has not yet turned into `isAuthoredBy`.
- `NoValue` is an assertion with neither a value nor an outcome (malformed data): nothing can be promoted from it, so it is corrected, not awaited.
- `NotProcessed` means no assertion about the author of the drawing or its revisions exists, so the field was not looked at.

*(Amended in [v0.13](#9-version-history), [v0.16](#9-version-history) and [v0.18](#9-version-history).)*

### CQ Group 5 — Discipline (validates FR 5)

| ID     | Competency Question                                                                 | Suite ORSD CQ |
| ------ | ----------------------------------------------------------------------------------- | --- |
| CQ 5.1 | What drawings contain at least one Layout classified under the `Structural` discipline? | — |
| CQ 5.2 | What disciplines are represented across the Layouts of project "X"?                 | — |

### CQ Group 6 — Layout Content Type (validates FR 6)

| ID     | Competency Question                                                          | Suite ORSD CQ |
| ------ | ---------------------------------------------------------------------------- | --- |
| CQ 6.1 | What drawings contain a Layout of content type `Section`?                       | — |
| CQ 6.2 | What content types are used across the Layouts of project "X"?               | — |

### CQ Group 7 — Stage, Purpose of Issue and Status (validates FR 7)

| ID     | Competency Question                                                                                     | Suite ORSD CQ |
| ------ | ------------------------------------------------------------------------------------------------------- | --- |
| CQ 7.1 | What drawings are currently issued for construction, that is, whose latest revision has the purpose of issue construction? *(Amended in [v0.38](#9-version-history).)* | CQ 1.1 (in part) |
| CQ 7.2 | Which drawings changed status from "For Review" to "Approved" from one revision to the next? *(Amended in [v0.38](#9-version-history).)* | CQ 1.1 (in part) |
| CQ 7.3 | Which drawings were issued at Stage 4 of the RIBA Plan of Work 2020 or later, or at a stage of another plan of work linked to one? *(Added in [v0.38](#9-version-history).)* *(Amended in [v0.39](#9-version-history).)* | CQ 1.1 (in part) |

The latest revision of a drawing is the one with the latest issue date. A full date is one day and a month printed with no day is the whole month, as CQ 3.2 reads it: one revision is surely after another only when its date starts after the other's ends. The queries compare the first and last days as text (`YYYY-MM-DD`; a month runs from its day 01 to a day 31, which no day of the month comes after), which reads the two datatypes alike in every SPARQL engine. Two revisions issued on the same day are both latest. A revision that is surely later rules an answer out. One that may be later makes it doubtful: its date overlaps the other's (a month that contains a date, or two revisions in the same month), or it records no issue date, which is a normal case (a date read as `Illegible`, or not yet accepted, gives none). CQ 7.1, CQ 7.2 and CQ 8.2 mark a doubtful answer as CQ 3.2 does: they return it, with `?possibly` true and a `?reason` naming each revision that makes it doubtful, by its revision code (or, with none, its IRI's local name), such as "P04 (2024-01) may be later than P03 (2024-01-15)" or "P05 has no issue date", joined by "; " in the order of their text. A certain answer has `?possibly` false and an empty `?reason`. CQ 7.1 and CQ 8.2 return a drawing whose matching revision no other revision is surely later than; CQ 7.2 returns a change from one revision to another when the second is not surely before the first nor on the same day, and no revision lies surely between them, and it is doubtful when the two dates overlap, or when another revision may lie between them or has no issue date. An answer is not guessed from the dated revisions, and a doubtful one is not dropped as not matching. *(Amended in [v0.40](#9-version-history).)* CQ 7.1 reads the purpose of issue: on a project that prints only the UK National Annex codes, construction is an A code that the project's information standard maps to construction, which the project records as the purpose. "Approved for Construction" is recorded as two values, the status `ApprovedStatus` and the purpose `ConstructionIssue`, so CQ 7.2 asks about the status, and a query adds `?after admeta:hasPurposeOfIssue admeta:ConstructionIssue` to ask about both. CQ 7.2 and CQ 8.2 ask for a review state and also find a code linked to it by `skos:closeMatch`, in either direction: a UK National Annex code whose meaning is close to the review state (S2 For Information; S3 For Comment and For Review; S4 and S5 For Approval; A Approved; S0, S1 and B none), so S3 → A is a change from For Review to Approved. The links are ADIRO's judgement, not stated by the National Annex, and they are read from the ontology loaded as data (§5). *(Amended in [v0.38](#9-version-history).)* CQ 7.3 compares the ranks of RIBA Plan of Work 2020 stages: a stage of the RIBA plan by its own rank, and a stage of another plan of work (the HOAI, the AIA phases, or a project's own) by the rank of the RIBA stage it is linked to by `skos:closeMatch`, followed in either direction. A drawing issued at LPH 5 or at construction documents is found, and one issued at LPH 3 or at design development is not. The links are ADIRO's judgement (the design note on stages of different plans of work, under FR 7). A stage linked to no RIBA stage is left out, as not comparable, not as earlier. A question within one plan of work ("LPH 5 or later") compares `stageRank` within that plan's scheme, as the query would with the scheme and the rank changed and the link left out. It reads the code lists and the links from the ontology, loaded as data (§5). *(Amended in [v0.39](#9-version-history).)*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX xsd:    <http://www.w3.org/2001/XMLSchema#>

# CQ 7.1: the drawings whose latest revision was issued for construction, one row per such revision; ?possibly marks a
# revision that another revision of the drawing may follow, and ?reason names that revision and why
SELECT ?drawing ?revision ?possibly ?reason WHERE {
  {
    SELECT ?drawing ?revision (GROUP_CONCAT(DISTINCT ?doubt; separator="; ") AS ?doubts) WHERE {
      # the doubts in the order of their text, so that the reason reads the same in every run
      {
        SELECT ?drawing ?revision ?doubt WHERE {
          ?drawing  admeta:hasRevision       ?revision , ?other .
          ?revision admeta:hasPurposeOfIssue admeta:ConstructionIssue ;
                    admeta:issueDate         ?date .
          OPTIONAL { ?revision admeta:revisionCode ?code }
          OPTIONAL { ?other    admeta:issueDate    ?otherDate }
          OPTIONAL { ?other    admeta:revisionCode ?otherCode }
          # the first and the last day of each date, as YYYY-MM-DD: a day is both; a month runs from its day 01 to its
          # "day 31", which no day of the month comes after as text
          BIND (IF(DATATYPE(?date) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?date), 1, 7), "-01"), SUBSTR(STR(?date), 1, 10)) AS ?start)
          BIND (IF(DATATYPE(?date) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?date), 1, 7), "-31"), SUBSTR(STR(?date), 1, 10)) AS ?end)
          BIND (IF(DATATYPE(?otherDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?otherDate), 1, 7), "-01"), SUBSTR(STR(?otherDate), 1, 10)) AS ?otherStart)
          BIND (IF(DATATYPE(?otherDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?otherDate), 1, 7), "-31"), SUBSTR(STR(?otherDate), 1, 10)) AS ?otherEnd)
          BIND (COALESCE(?code, REPLACE(STR(?revision), "^.*[#/]", "")) AS ?name)
          BIND (COALESCE(?otherCode, REPLACE(STR(?other), "^.*[#/]", "")) AS ?otherName)
          # no revision is surely later: one that starts after this one ends
          FILTER NOT EXISTS {
            ?drawing admeta:hasRevision ?later .
            ?later   admeta:issueDate   ?laterDate .
            BIND (IF(DATATYPE(?laterDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?laterDate), 1, 7), "-01"), SUBSTR(STR(?laterDate), 1, 10)) AS ?laterStart)
            FILTER (?laterStart > ?end)
          }
          # a doubt for each other revision that may be later: one with no issue date, or one whose date overlaps this
          # one's (a month that contains the date, two revisions in the same month), unless both are the same day;
          # ?doubt is "" for a revision that raises none
          BIND (IF(?other = ?revision, "",
                IF(!BOUND(?otherDate), CONCAT(?otherName, " has no issue date"),
                IF(?otherEnd >= ?start && !(?otherStart = ?end && ?otherEnd = ?start),
                   CONCAT(?otherName, " (", STR(?otherDate), ") may be later than ", ?name, " (", STR(?date), ")"),
                   ""))) AS ?doubt)
        } ORDER BY ?doubt
      }
    } GROUP BY ?drawing ?revision
  }
  # the doubts, without the empty one; ?reason is empty when nothing is in doubt
  BIND (REPLACE(REPLACE(?doubts, "; ; ", "; "), "^; |; $", "") AS ?reason)
  BIND (?reason != "" AS ?possibly)
}
```

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX skos:   <http://www.w3.org/2004/02/skos/core#>
PREFIX xsd:    <http://www.w3.org/2001/XMLSchema#>

# CQ 7.2: the drawings whose status changed from For Review to Approved from one revision to the next, one row per pair;
# ?possibly marks a pair whose order the dates do not settle, or with a revision that may lie between, and ?reason says why
SELECT ?drawing ?before ?after ?possibly ?reason WHERE {
  {
    SELECT ?drawing ?before ?after (GROUP_CONCAT(DISTINCT ?doubt; separator="; ") AS ?doubts) WHERE {
      # the doubts in the order of their text, so that the reason reads the same in every run
      {
        SELECT ?drawing ?before ?after ?doubt WHERE {
          ?drawing    admeta:hasRevision   ?before , ?after , ?other .
          ?before     admeta:hasStatusCode ?beforeStatus ;
                      admeta:issueDate     ?beforeDate .
          ?beforeStatus (skos:closeMatch|^skos:closeMatch)? admeta:ForReviewStatus .
          ?after      admeta:hasStatusCode ?afterStatus ;
                      admeta:issueDate     ?afterDate .
          ?afterStatus  (skos:closeMatch|^skos:closeMatch)? admeta:ApprovedStatus .
          OPTIONAL { ?before admeta:revisionCode ?beforeCode }
          OPTIONAL { ?after  admeta:revisionCode ?afterCode }
          OPTIONAL { ?other  admeta:issueDate    ?otherDate }
          OPTIONAL { ?other  admeta:revisionCode ?otherCode }
          # the first and the last day of each date, as CQ 7.1 reads them
          BIND (IF(DATATYPE(?beforeDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?beforeDate), 1, 7), "-01"), SUBSTR(STR(?beforeDate), 1, 10)) AS ?beforeStart)
          BIND (IF(DATATYPE(?beforeDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?beforeDate), 1, 7), "-31"), SUBSTR(STR(?beforeDate), 1, 10)) AS ?beforeEnd)
          BIND (IF(DATATYPE(?afterDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?afterDate), 1, 7), "-01"), SUBSTR(STR(?afterDate), 1, 10)) AS ?afterStart)
          BIND (IF(DATATYPE(?afterDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?afterDate), 1, 7), "-31"), SUBSTR(STR(?afterDate), 1, 10)) AS ?afterEnd)
          BIND (IF(DATATYPE(?otherDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?otherDate), 1, 7), "-01"), SUBSTR(STR(?otherDate), 1, 10)) AS ?otherStart)
          BIND (IF(DATATYPE(?otherDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?otherDate), 1, 7), "-31"), SUBSTR(STR(?otherDate), 1, 10)) AS ?otherEnd)
          BIND (COALESCE(?beforeCode, REPLACE(STR(?before), "^.*[#/]", "")) AS ?beforeName)
          BIND (COALESCE(?afterCode, REPLACE(STR(?after), "^.*[#/]", "")) AS ?afterName)
          BIND (COALESCE(?otherCode, REPLACE(STR(?other), "^.*[#/]", "")) AS ?otherName)
          # the approval is not surely before the review, nor on the same day
          FILTER (?before != ?after && ?afterEnd >= ?beforeStart && !(?afterStart = ?beforeEnd && ?afterEnd = ?beforeStart))
          # no revision lies surely between them
          FILTER NOT EXISTS {
            ?drawing admeta:hasRevision ?between .
            ?between admeta:issueDate   ?betweenDate .
            BIND (IF(DATATYPE(?betweenDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?betweenDate), 1, 7), "-01"), SUBSTR(STR(?betweenDate), 1, 10)) AS ?betweenStart)
            BIND (IF(DATATYPE(?betweenDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?betweenDate), 1, 7), "-31"), SUBSTR(STR(?betweenDate), 1, 10)) AS ?betweenEnd)
            FILTER (?betweenStart > ?beforeEnd && ?betweenEnd < ?afterStart)
          }
          # a doubt: the approval's date overlaps the review's, so it may be the earlier; or another revision has no issue
          # date, or a date that may lie between them (not the same day as either); "" when none
          BIND (IF(?other = ?before, "",
                IF(?other = ?after,
                   IF(?afterStart > ?beforeEnd, "", CONCAT(?afterName, " (", STR(?afterDate), ") may be earlier than ",
                                                           ?beforeName, " (", STR(?beforeDate), ")")),
                IF(!BOUND(?otherDate), CONCAT(?otherName, " has no issue date"),
                IF(?otherEnd >= ?beforeStart && !(?otherStart = ?beforeEnd && ?otherEnd = ?beforeStart)
                   && ?otherStart <= ?afterEnd && !(?otherStart = ?afterEnd && ?otherEnd = ?afterStart),
                   CONCAT(?otherName, " (", STR(?otherDate), ") may lie between ", ?beforeName, " and ", ?afterName),
                   "")))) AS ?doubt)
        } ORDER BY ?doubt
      }
    } GROUP BY ?drawing ?before ?after
  }
  # the doubts, without the empty one; ?reason is empty when nothing is in doubt
  BIND (REPLACE(REPLACE(?doubts, "; ; ", "; "), "^; |; $", "") AS ?reason)
  BIND (?reason != "" AS ?possibly)
}
```

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX skos:   <http://www.w3.org/2004/02/skos/core#>

# CQ 7.3: the drawings with a revision issued at Stage 4 of the RIBA Plan of Work 2020 or later,
# or at a stage of another plan of work linked to one by skos:closeMatch
SELECT DISTINCT ?drawing WHERE {
  ?drawing  admeta:hasRevision ?revision .
  ?revision admeta:hasStage    ?stage .
  ?stage    (skos:closeMatch|^skos:closeMatch)? ?riba .
  ?riba     skos:inScheme      admeta:RIBAPlanOfWork2020StageScheme ;
            admeta:stageRank   ?rank .
  FILTER (?rank >= 4)
}
```

### CQ Group 8 — Package Grouping (validates FR 8)

| ID     | Competency Question                                                              | Suite ORSD CQ |
| ------ | -------------------------------------------------------------------------------- | --- |
| CQ 8.1 | What drawings belong to package "Volume 3"?                                        | — |
| CQ 8.2 | Which drawings in package "Volume 3" still have the status "For Comment", in their latest revision? *(Amended in [v0.38](#9-version-history).)* | CQ 1.1 (in part) |
| CQ 8.3 | Which package does the title block of drawing "ST-101" name, if it names one? *(Added in [v0.8](#9-version-history).)* | CQ 1.1 (in part) |
| CQ 8.4 | Which drawings are filed in a package other than the one their title block names? *(Added in [v0.8](#9-version-history).)* | CQ 2.3 (in part) |

CQ 8.2 reads the status of the latest revision, as CQ 7.1 reads its purpose (the note under CQ Group 7). "For Comment" is a review state; a drawing whose latest revision prints the UK National Annex code S3 (`admeta:NA2021S3`), linked to it by `skos:closeMatch`, is found too, and a drawing whose latest revision an undated revision, or one whose date overlaps it, may follow is returned with `?possibly` true and the reason, as under CQ Group 7. *(Added in [v0.38](#9-version-history).)* *(Amended in [v0.40](#9-version-history).)*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX skos:   <http://www.w3.org/2004/02/skos/core#>
PREFIX xsd:    <http://www.w3.org/2001/XMLSchema#>

# CQ 8.2: the drawings in package "Volume 3" whose latest revision is still for comment, one row each; ?possibly marks a
# drawing whose revision for comment another revision may follow, and ?reason names that revision and why
SELECT ?drawing ?possibly ?reason WHERE {
  {
    SELECT ?drawing (GROUP_CONCAT(DISTINCT ?doubt; separator="; ") AS ?doubts) WHERE {
      # the doubts in the order of their text, so that the reason reads the same in every run
      {
        SELECT ?drawing ?doubt WHERE {
          ?drawing  admeta:belongsToPackage ?package ;
                    admeta:hasRevision      ?revision , ?other .
          ?package  admeta:packageName      "Volume 3" .
          ?revision admeta:hasStatusCode    ?status ;
                    admeta:issueDate        ?date .
          ?status   (skos:closeMatch|^skos:closeMatch)? admeta:ForCommentStatus .
          OPTIONAL { ?revision admeta:revisionCode ?code }
          OPTIONAL { ?other    admeta:issueDate    ?otherDate }
          OPTIONAL { ?other    admeta:revisionCode ?otherCode }
          # the first and the last day of each date, as YYYY-MM-DD: a day is both; a month runs from its day 01 to its
          # "day 31", which no day of the month comes after as text
          BIND (IF(DATATYPE(?date) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?date), 1, 7), "-01"), SUBSTR(STR(?date), 1, 10)) AS ?start)
          BIND (IF(DATATYPE(?date) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?date), 1, 7), "-31"), SUBSTR(STR(?date), 1, 10)) AS ?end)
          BIND (IF(DATATYPE(?otherDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?otherDate), 1, 7), "-01"), SUBSTR(STR(?otherDate), 1, 10)) AS ?otherStart)
          BIND (IF(DATATYPE(?otherDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?otherDate), 1, 7), "-31"), SUBSTR(STR(?otherDate), 1, 10)) AS ?otherEnd)
          BIND (COALESCE(?code, REPLACE(STR(?revision), "^.*[#/]", "")) AS ?name)
          BIND (COALESCE(?otherCode, REPLACE(STR(?other), "^.*[#/]", "")) AS ?otherName)
          # no revision is surely later: one that starts after this one ends
          FILTER NOT EXISTS {
            ?drawing admeta:hasRevision ?later .
            ?later   admeta:issueDate   ?laterDate .
            BIND (IF(DATATYPE(?laterDate) = xsd:gYearMonth, CONCAT(SUBSTR(STR(?laterDate), 1, 7), "-01"), SUBSTR(STR(?laterDate), 1, 10)) AS ?laterStart)
            FILTER (?laterStart > ?end)
          }
          # a doubt for each other revision that may be later: one with no issue date, or one whose date overlaps this
          # one's (a month that contains the date, two revisions in the same month), unless both are the same day;
          # ?doubt is "" for a revision that raises none
          BIND (IF(?other = ?revision, "",
                IF(!BOUND(?otherDate), CONCAT(?otherName, " has no issue date"),
                IF(?otherEnd >= ?start && !(?otherStart = ?end && ?otherEnd = ?start),
                   CONCAT(?otherName, " (", STR(?otherDate), ") may be later than ", ?name, " (", STR(?date), ")"),
                   ""))) AS ?doubt)
        } ORDER BY ?doubt
      }
    } GROUP BY ?drawing
  }
  # the doubts, without the empty one; ?reason is empty when nothing is in doubt
  BIND (REPLACE(REPLACE(?doubts, "; ; ", "; "), "^; |; $", "") AS ?reason)
  BIND (?reason != "" AS ?possibly)
}
```

CQ 8.4 as a query (a title block that names no package is not compared):

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 8.4: the drawings filed in another package than their title block names
SELECT ?drawing ?named ?filed WHERE {
  ?titleblock a admeta:Titleblock ;
              admeta:assertsMetadataFor ?drawing ;
              admeta:assertsPackage     ?named .
  ?drawing admeta:belongsToPackage ?filed .
  FILTER (?named != ?filed)
}
```

### CQ Group 9 — Source File and Page (validates FR 9)

| ID     | Competency Question                                                                  | Suite ORSD CQ |
| ------ | ------------------------------------------------------------------------------------ | --- |
| CQ 9.1 | In which file, and on which page, is drawing "ST-101" stored? *(Added in [v0.9](#9-version-history).)* | — |
| CQ 9.2 | Which drawings are in file "A101-ground-floor.pdf"? *(Added in [v0.9](#9-version-history).)* | — |
| CQ 9.3 | Which files hold more than one drawing? *(Added in [v0.9](#9-version-history).)* | — |
| CQ 9.4 | Which drawings are in files last modified after 1 January 2026? *(Added in [v0.9](#9-version-history).)* | — |
| CQ 9.5 | Where was the file that drawing "ST-101" is stored in obtained from, including when that file was made from another file? *(Added in [v0.15](#9-version-history).)* | — |

CQ 9.1, CQ 9.3 and CQ 9.5 as queries:

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>

# CQ 9.1: the file and the page of a drawing
SELECT ?fileName ?pageNumber WHERE {
  ?drawing admeta:drawingIdentifier "ST-101" ;
           admeta:isOnPage          ?page .
  ?page adprov:pageNumber ?pageNumber ;
        adprov:belongsToFile ?file .
  ?file adprov:fileName ?fileName .
}
```

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>

# CQ 9.3: the files that hold more than one drawing
SELECT ?file (COUNT(DISTINCT ?drawing) AS ?drawings) WHERE {
  ?drawing admeta:isOnPage ?page .
  ?page adprov:belongsToFile ?file .
}
GROUP BY ?file HAVING (COUNT(DISTINCT ?drawing) > 1)
```

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:     <http://www.w3.org/ns/prov#>

# CQ 9.5: where the file of a drawing was obtained from, following the files it was made from
SELECT ?file ?origin ?sourceLocation ?sourcePage WHERE {
  ?drawing admeta:drawingIdentifier "ST-101" ;
           admeta:isOnPage          ?page .
  ?page adprov:belongsToFile ?file .
  ?file prov:wasDerivedFrom* ?origin .
  ?origin adprov:sourceLocation ?sourceLocation .
  OPTIONAL { ?origin adprov:sourcePage ?sourcePage }
}
```

### CQ Group 10 — How a Value Was Produced (validates FR 10)

| ID      | Competency Question | Suite ORSD CQ |
| ------- | ------------------- | --- |
| CQ 10.1 | For the title of drawing "ST-101": which run produced each value recorded for it, when the run started, which step, which model or person, and with which configuration? *(Added in [v0.17](#9-version-history).)* | CQ 4.4 (in part) |
| CQ 10.2 | Which versions of the ADIRO ontologies did each extraction run use, and when did it start? *(Added in [v0.17](#9-version-history).)* | — |
| CQ 10.3 | For the title of drawing "ST-101": which assertions were made, by which model or person, when, and how was each reviewed (pending, accepted, rejected, superseded by a correction)? *(Added in [v0.18](#9-version-history).)* | CQ 4.4 (in part) |
| CQ 10.4 | For the title of drawing "ST-101": what image did the step that read each value see: at which resolution, which region of the page, and where is the image kept, if it is? *(Added in [v0.19](#9-version-history).)* | CQ 3.1 (in part) |
| CQ 10.5 | Which runs were interrupted or are still running (no end recorded), when was their last recorded work, and which run continued them? *(Added in [v0.25](#9-version-history).)* | — |
| CQ 10.6 | Which runs make up each extraction job, with each run's start, its end or last recorded work, whether it completed, and which run it continues? *(Added in [v0.25](#9-version-history).)* | — |

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:     <http://www.w3.org/ns/prov#>
PREFIX dcterms:  <http://purl.org/dc/terms/>

# CQ 10.1: the run, the step, the model and the configuration behind each value of a field of a drawing
SELECT ?assertion ?value ?run ?started ?step ?model ?agent ?configuration WHERE {
  ?drawing admeta:drawingIdentifier "ST-101" .
  ?assertion adprov:assertedAbout    ?drawing ;
             adprov:hasAssertionKind|adprov:assertsFieldKind admeta:DrawingTitleField ;
             adprov:hasInferenceMeta ?step .
  OPTIONAL { ?assertion adprov:hasLiteralValue|adprov:hasValueEntity ?value }
  OPTIONAL { ?step adprov:inferredWith ?model }
  OPTIONAL { ?step adprov:inferredBy ?agent }
  OPTIONAL { ?step dcterms:isPartOf ?run . OPTIONAL { ?run prov:startedAtTime ?started } }
  OPTIONAL { ?step prov:used ?configuration . ?configuration a adprov:Configuration }
}
```

The query reads the data as written, with no inference: the configuration is recognised by its type, and the model by `inferredWith`. A value typed by a person has a step with no model and no run, and is listed with the person (`inferredBy`) and those left empty.

```sparql
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:     <http://www.w3.org/ns/prov#>
PREFIX dcterms:  <http://purl.org/dc/terms/>

# CQ 10.2: the ADIRO versions each extraction run used
SELECT DISTINCT ?run ?started ?version WHERE {
  ?step a adprov:InferenceMeta ;
        dcterms:isPartOf ?run .
  ?run prov:used ?version .
  FILTER(REGEX(STR(?version), "^https://w3id[.]org/adiro/[a-z_]+/[0-9]+[.][0-9]+[.][0-9]+$"))
  OPTIONAL { ?run prov:startedAtTime ?started }
}
```

A version is recognised by the form of its IRI, `https://w3id.org/adiro/<module>/<major>.<minor>.<patch>`, which is the `owl:versionIRI` of every ADIRO release, so a run's data answers the question without the ontology loaded beside it. The run is found through its steps, because `dcterms:isPartOf` has no domain and is used for other things too.

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>

# CQ 10.3: the history of the values of a field of a drawing, oldest first
SELECT ?assertion ?value ?outcome ?model ?agent ?at ?acceptance ?acceptedBy ?supersededBy WHERE {
  ?drawing admeta:drawingIdentifier "ST-101" .
  ?assertion adprov:assertedAbout    ?drawing ;
             adprov:hasAssertionKind|adprov:assertsFieldKind admeta:DrawingTitleField .
  OPTIONAL { ?assertion adprov:hasLiteralValue|adprov:hasValueEntity ?value }
  OPTIONAL { ?assertion adprov:hasOutcome ?outcome }
  OPTIONAL {
    ?assertion adprov:hasInferenceMeta ?step .
    OPTIONAL { ?step adprov:inferredWith ?model }
    OPTIONAL { ?step adprov:inferredBy ?agent }
    OPTIONAL { ?step adprov:inferredAt ?at }
  }
  OPTIONAL { ?assertion adprov:hasAcceptance ?status }
  BIND (COALESCE(?status, adprov:Pending) AS ?acceptance)
  OPTIONAL { ?assertion adprov:acceptedBy ?acceptedBy }
  OPTIONAL { ?supersededBy adprov:supersedes ?assertion }
}
ORDER BY ?at ?assertion
```

Every assertion is listed, the superseded ones included, oldest first: a model's value and a person's correction that supersedes it appear one after the other, with who accepted each. An assertion with no acceptance recorded is `Pending`, as in CQ 4.6. It uses only terms that CQ 4.6 and CQ 10.1 already use.

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>
PREFIX adgeom:     <https://w3id.org/adiro/adiro_geometry#>
PREFIX prov:     <http://www.w3.org/ns/prov#>

# CQ 10.4: the image of the page that the step behind each value of a field saw
SELECT ?assertion ?value ?step ?frame ?dpi ?region ?box ?image ?location WHERE {
  ?drawing admeta:drawingIdentifier "ST-101" .
  ?assertion adprov:assertedAbout    ?drawing ;
             adprov:hasAssertionKind|adprov:assertsFieldKind admeta:DrawingTitleField ;
             adprov:hasInferenceMeta ?step .
  OPTIONAL { ?assertion adprov:hasLiteralValue|adprov:hasValueEntity ?value }
  OPTIONAL {
    ?step prov:used|adprov:inferredFrom ?frame .
    ?frame a adgeom:CoordinateFrame .
    OPTIONAL { ?frame adgeom:resolutionDpi ?dpi }
    OPTIONAL { ?frame adgeom:coversRegion ?region . OPTIONAL { ?region adgeom:bboxXYXY ?box } }
    OPTIONAL { ?image adgeom:imageOf ?frame . OPTIONAL { ?image adprov:storageLocation ?location } }
  }
}
```

A frame is recognised by its type, so the page, the configuration and the model, which the step also used, are not taken for one. A frame with no region shows the whole page; `?box` is the region in the coordinates of its own frame (usually `page_display_pt`). A frame whose image was not kept has no `?image`: what the model saw is recorded either way. A value whose step recorded no frame (typed by a person, or read by a step that does not record one) is listed with the frame columns empty, as CQ 10.1 lists a value with no run.

```sparql
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:     <http://www.w3.org/ns/prov#>
PREFIX dcterms:  <http://purl.org/dc/terms/>

# CQ 10.5: the runs with no end recorded, their last recorded work, and the run that continued each
SELECT DISTINCT ?run ?started ?lastWork ?continuedBy WHERE {
  # a run: what a step is part of, or, when it recorded no step, what is part of a job without being a step
  { ?step a adprov:InferenceMeta ;
          dcterms:isPartOf ?run . }
  UNION
  { ?run dcterms:isPartOf ?parent .
    ?parent a prov:Activity .
    FILTER NOT EXISTS { ?run a adprov:InferenceMeta } }
  FILTER NOT EXISTS { ?run prov:endedAtTime ?ended }
  OPTIONAL { ?run prov:startedAtTime ?started }
  OPTIONAL {
    SELECT ?run (MAX(?at) AS ?lastWork) WHERE {
      ?s a adprov:InferenceMeta ;
         dcterms:isPartOf ?run ;
         adprov:inferredAt ?at .
    }
    GROUP BY ?run
  }
  OPTIONAL { ?continuedBy prov:wasInformedBy ?run }
}
```

```sparql
PREFIX adprov:   <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:     <http://www.w3.org/ns/prov#>
PREFIX dcterms:  <http://purl.org/dc/terms/>

# CQ 10.6: the runs of each extraction job, each with its start, its end or last recorded work, whether it completed, and the run it continues
SELECT DISTINCT ?job ?run ?started ?end ?completed ?continues WHERE {
  # a run: what a step is part of, or, when it recorded no step, what is part of a job without being a step
  { ?step a adprov:InferenceMeta ;
          dcterms:isPartOf ?run . }
  UNION
  { ?run dcterms:isPartOf ?parent .
    ?parent a prov:Activity .
    FILTER NOT EXISTS { ?run a adprov:InferenceMeta } }
  # the job a run is part of; a run that records none is a job of its own
  OPTIONAL { ?run dcterms:isPartOf ?jobOfRun }
  BIND (COALESCE(?jobOfRun, ?run) AS ?job)
  OPTIONAL { ?run prov:startedAtTime ?started }
  OPTIONAL { ?run prov:endedAtTime ?ended }
  OPTIONAL {
    SELECT ?run (MAX(?at) AS ?last) WHERE {
      ?s a adprov:InferenceMeta ;
         dcterms:isPartOf ?run ;
         adprov:inferredAt ?at .
    }
    GROUP BY ?run
  }
  OPTIONAL { ?run prov:wasInformedBy ?continues }
  BIND (COALESCE(?ended, ?last) AS ?end)
  BIND (BOUND(?ended) AS ?completed)
}
ORDER BY ?job ?started
```

The queries read the data as written, with no inference. A run is recognised by its steps, as in CQ 10.2, or, when it was stopped before it recorded a step (a model that would not load, refused credentials), as what is part of its job without being a step, which also finds the only run of a job that failed at once; such a run is listed with no last work and as not completed. This relies on a job being typed `prov:Activity`, and on nothing but a step or a run being `dcterms:isPartOf` an activity. A step, which may also record `prov:startedAtTime`, is never taken for a run, nor is a job, which has runs and no steps of its own. A run's job is read from `dcterms:isPartOf` and not from `prov:wasInformedBy`, so a run started again with the same settings after one that recorded nothing is in the job too, and a run that records no job is listed as a job of its own.

### CQ Group 11 — Text Read from a Drawing (validates FR 11)

| ID      | Competency Question | Suite ORSD CQ |
| ------- | ------------------- | --- |
| CQ 11.1 | Which drawings mention "ground floor" anywhere in their title block, whether or not it was read as a field? *(Added in [v0.18](#9-version-history).)* | CQ 1.1 (in part) |
| CQ 11.2 | For page 1 of file "A101-ground-floor.pdf": what text did the latest run read from its title block and from the whole page, in which language, and if it read none, why (empty, illegible, failed, with the error)? *(Added in [v0.18](#9-version-history).)* | CQ 1.1 (in part) |
| CQ 11.3 | Which pages of file "A101-ground-floor.pdf" did each run process, and with what outcome? *(Added in [v0.18](#9-version-history).)* | — |
| CQ 11.4 | Which pages were searched for a title block by a detection that did not fail, and the store holds no title block on them? *(Added in [v0.18](#9-version-history).)* | — |

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>

# CQ 11.1: the drawings whose title block mentions a text, in any reading of it
SELECT DISTINCT ?drawing ?identifier WHERE {
  ?drawing admeta:contains ?titleblock .
  ?titleblock a admeta:Titleblock .
  ?reading adprov:isReadingOf ?titleblock ;
           adprov:readText    ?text .
  FILTER (CONTAINS(LCASE(STR(?text)), "ground floor"))
  OPTIONAL { ?drawing admeta:drawingIdentifier ?identifier }
}
```

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:     <http://www.w3.org/ns/prov#>
PREFIX dcterms:  <http://purl.org/dc/terms/>

# CQ 11.2: what the latest run read from the title block and from the whole of a page, or why it read nothing
SELECT ?target ?text ?language ?outcome ?error ?run WHERE {
  ?file adprov:fileName "A101-ground-floor.pdf" .
  ?page adprov:belongsToFile ?file ;
        adprov:pageNumber    ?number .
  FILTER (?number = 1)
  ?page (^admeta:isOnPage/admeta:contains)? ?target .
  FILTER (?target = ?page || EXISTS { ?target a admeta:Titleblock })
  ?reading adprov:isReadingOf ?target ;
           adprov:hasInferenceMeta/dcterms:isPartOf ?run .
  OPTIONAL { ?run prov:startedAtTime ?started }
  FILTER NOT EXISTS {
    ?later adprov:isReadingOf ?target ;
           adprov:hasInferenceMeta/dcterms:isPartOf/prov:startedAtTime ?laterStart .
    FILTER (!BOUND(?started) || ?laterStart > ?started)
  }
  OPTIONAL { ?reading adprov:readText ?text }
  OPTIONAL { ?reading adprov:hasReadingOutcome ?outcome }
  OPTIONAL { ?reading adprov:errorMessage ?error }
  BIND (LANG(?text) AS ?language)
}
```

```sparql
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:     <http://www.w3.org/ns/prov#>
PREFIX dcterms:  <http://purl.org/dc/terms/>

# CQ 11.3: each page of a file, the runs that processed it, and the outcome of its reading
SELECT DISTINCT ?number ?run ?status WHERE {
  ?file adprov:fileName "A101-ground-floor.pdf" .
  ?page adprov:belongsToFile ?file ;
        adprov:pageNumber    ?number .
  OPTIONAL {
    ?step a adprov:InferenceMeta ;
          prov:used|adprov:inferredFrom ?page ;
          dcterms:isPartOf ?run .
    OPTIONAL { ?step adprov:errorMessage ?stepError }
  }
  OPTIONAL {
    ?reading adprov:isReadingOf ?page ;
             adprov:hasInferenceMeta/dcterms:isPartOf ?run .
    OPTIONAL { ?reading adprov:readText ?text }
    OPTIONAL { ?reading adprov:hasReadingOutcome ?o }
  }
  BIND (IF(!BOUND(?run), "NotProcessed",
        IF(BOUND(?o), STRAFTER(STR(?o), "#"),
        IF(BOUND(?stepError), "Failed",
        IF(BOUND(?text), "Read", "Processed")))) AS ?status)
}
ORDER BY ?number ?run
```

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:    <https://w3id.org/adiro/adiro_provenance#>
PREFIX adgeom:   <https://w3id.org/adiro/adiro_geometry#>
PREFIX prov:     <http://www.w3.org/ns/prov#>
PREFIX dcterms:  <http://purl.org/dc/terms/>

# CQ 11.4: the pages a region detection searched for a title block, on which none was detected
SELECT DISTINCT ?file ?number WHERE {
  ?step adprov:hasStepKind adprov:RegionDetection ;
        adprov:looksFor      admeta:Titleblock ;
        prov:used|adprov:inferredFrom ?page .
  FILTER NOT EXISTS { ?step adprov:errorMessage ?error }
  ?page adprov:belongsToFile ?file ;
        adprov:pageNumber    ?number .
  FILTER NOT EXISTS {
    # a title block on the page: typed, or detected with a type assertion not rejected
    { ?titleblock a admeta:Titleblock }
    UNION
    { ?type adprov:assertedAbout ?titleblock ;
            adprov:hasAssertionKind|adprov:assertsFieldKind adprov:DetectedType ;
            adprov:hasValueEntity admeta:Titleblock .
      FILTER NOT EXISTS { ?type adprov:hasAcceptance adprov:Rejected } }
    { ?drawing admeta:isOnPage ?page ;
               admeta:contains ?titleblock }
    UNION
    { ?titleblock adgeom:hasBoundingBox/adgeom:inCoordinateFrame/adgeom:describesPage ?page }
  }
}
```

The queries read the data as written, with no inference. A step records a page it used with `prov:used`, or with `inferredFrom`, its sub-property, so both are read. In CQ 11.3 a page is `NotProcessed` when no step of any run used it and nothing read it; its reading's outcome when a reading of it has one; `Failed` when a step of the run that used it failed; `Read` when it has text; otherwise `Processed` (used without its text being read). CQ 11.4 reads only the region detections that look for a title block (`looksFor admeta:Titleblock`), leaves out one that failed, and reads every page such a step used as searched for a title block; a page searched only by a step that looks for another class is not listed, nor is a page searched only by a region detection that states no `looksFor`, such as one recorded before the property existed. *(Amended in [v0.30](#9-version-history).)* It answers for the pages as the store now holds them, not per run: a title block is not tied to the run that detected it, so a later run that misses a title block an earlier run found does not list the page. A title block is on the page when a drawing on the page contains it or its box is on the page, as in UC-03's CQ 5.5. A detection whose type assertion is pending counts as found, as in UC-03's CQ 5.5: the page has something to review, so CQ 11.4 lists a page only when every title-block detection on it is rejected, or when it has none (§2.1, design note on a detection and its type). UC-01 has no counterpart of UC-03's CQ 7.5, which lists the detections awaiting review; a list of the pending title-block detections would be a new competency question. CQ 11.1 and CQ 11.2 read only a title block whose type is accepted, so they do not read the text of a pending or rejected detection. *(Added in [v0.35](#9-version-history).)*

### CQ Group I — Integration / Multi-field Queries

| ID     | Competency Question                                                                                  | FRs exercised               | Suite ORSD CQ |
| ------ | ---------------------------------------------------------------------------------------------------- | --------------------------- | --- |
| CQ-I 1 | What drawings in project "X" contain a `MEP` Layout and were approved by "R. Jones" after March 2024?  | FR 2, FR 4, FR 5, FR 7      | CQ 1.1 (in part) |
| CQ-I 2 | What drawings at scale 1:50 contain a `Structural` Layout and belong to project "Y"? (Only drawings with a drawing-level scale are returned; see CQ 1.3.) | FR 1, FR 2, FR 5            | CQ 1.1 (in part) |
| CQ-I 3 | What drawings in project "X" contain a `Structural` Layout of content type `Detail`?                   | FR 2, FR 5, FR 6            | — |

---

## 5. SPARQL Validation

**How the recorded queries are run.** *(Added in [v0.18](#9-version-history).)* Every query recorded in this document is written for a store in which each run's data is a named graph of its own, corrections are in another, and nothing is inferred:

- **Union default graph.** The queries name no graph: they read the union of the named graphs, so a value, the step that produced it and the run it is part of are found together wherever each was written, and a correction in its own graph supersedes an assertion of a run. A store whose default graph is not the union of its named graphs is configured so, or each query is given its graphs with `FROM`. A question about one run selects it by its IRI (CQ 10.2, CQ 11.3), not by its graph.
- **No inference.** The queries read the data as written: a class or a property is matched as stated, never through `rdfs:subClassOf` or `rdfs:subPropertyOf`, and where a sub-property can carry the same fact both are named (`prov:used|adprov:inferredFrom` in CQ 11.3 and CQ 11.4). The facts the queries take from the ontology, the property a field kind is promoted to (`adprov:mapsToProperty`, read by the promotion) and the code lists of stages, purposes and statuses (`skos:inScheme`, `admeta:stageRank` and the `skos:closeMatch` links of the HOAI and AIA stages to the RIBA stages, read by CQ 7.3, and the `skos:closeMatch` links between status codes, read by CQ 7.2 and CQ 8.2), are read from the ontology modules loaded into the store as data, in a graph of their own. *(Amended in [v0.38](#9-version-history).)* *(Amended in [v0.39](#9-version-history).)* For the same reason, the old and the new names of the renamed assertion terms are both read (`adprov:Assertion` and `adprov:FieldAssertion`, `hasAssertionKind|assertsFieldKind`, `mapsToProperty|mapsToFieldProperty`, [#390](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390)): the old terms are deprecated and equivalent, but without inference only a query that names both finds data written before the rename. *(Amended in [v0.31](#9-version-history).)*

The tests run every recorded query twice: on the case's data as one graph, and on the same triples spread over several named graphs through the union default graph, and the answers must be the same ([#241](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/241); `tests/conftest.py`). No test loads a reasoner.

The following example demonstrates that the term inventory is sufficient to answer integration query CQ-I 1.

**CQ-I 1:** *What drawings in project "X" contain a MEP Layout and were approved by "R. Jones" after March 2024?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adcore:  <https://w3id.org/adiro/adiro_discipline_core#>

SELECT ?sheet ?drawingIdentifier WHERE {
  ?sheet  a                          admeta:DrawingSheet ;
          admeta:drawingIdentifier     ?drawingIdentifier ;
          admeta:belongsToProject  admeta:ProjectX ;
          admeta:hasRevision       ?rev ;
          admeta:contains          ?layout .

  ?layout a                          admeta:Layout ;
          adcore:hasDiscipline      ?disc .
  ?disc   a                          adcore:MEP .

  ?rev    admeta:isApprovedBy       ?person ;
          admeta:issueDate         ?date .
  ?person admeta:personName        "R. Jones" .

  FILTER (SUBSTR(STR(?date), 1, 7) >= "2024-04")   # after March 2024: a date, or a month, from April on
}
```

Every filter condition maps to a defined property:

- `admeta:DrawingSheet`, `admeta:drawingIdentifier`, `admeta:belongsToProject`, `admeta:hasRevision`, `admeta:contains` — reused / new in `adiro_drawing_metadata`.
- `admeta:Layout`, `adcore:hasDiscipline`, `adcore:MEP` — reused; note the `rdf:type` check against the class hierarchy automatically matches `Mechanical`, `Electrical`, `Plumbing`, `Lighting` via `rdfs:subClassOf` reasoning.
- `admeta:isApprovedBy`, `admeta:issueDate`, `admeta:personName` — new in `adiro_drawing_metadata`.

The query is fully expressible, confirming that CQ-I 1 is covered by the current term inventory. It reads the discipline through the class hierarchy, so it needs subclass reasoning: it illustrates the term inventory and is not one of the recorded queries, which run without inference (see above). For a store without a reasoner, the discipline pattern is `?disc a/rdfs:subClassOf* adcore:MEP`, with the ontology loaded as data. *(Amended in [v0.20](#9-version-history).)* It compares the issue date as text, as CQ 3.2 does, so a date and a month printed with no day are read alike: after March 2024 is any date or month from April 2024 on. *(Amended in [v0.36](#9-version-history).)* The previous v0.2 placeholder prefix (`https://example.org/aec-ontology#`) is retired in favour of the real module namespaces.

### Scale competency questions

CQ 1.3 and the scale questions CQ 1.4–1.7 are expressible without a reasoner. Each path lists the parent property together with its sub-property, so values written with either are found whether or not sub-property entailment has been applied: a drawing's scale is read with `(admeta:drawingScale|admeta:hasScale)` and a layout's with `(admeta:layoutScale|admeta:hasScale)`. A drawing's layouts are reached with `admeta:contains`, as in CQ-I 1. The queries were run with rdflib, without a reasoner, on a small example: a drawing with a title-block scale and three layouts (one with its own scale, one with none, one marked "NTS"), a drawing whose scale was written with `hasScale`, a drawing with no scale, and a drawing with a single detected layout.

**CQ 1.3:** *What drawings are drawn at scale 1:50?* Only a drawing with a drawing-level scale is returned: a layout's scale is never copied to its drawing, so a drawing whose only scale is in the caption of its single layout is not returned.

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 1.3: the drawings drawn at scale 1:50
SELECT ?sheet WHERE {
  ?sheet  a                                         admeta:DrawingSheet ;
          (admeta:drawingScale|admeta:hasScale) "1:50" .
}
```

**CQ 1.4:** *What scale applies to this layout: its own, or otherwise its drawing's?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 1.4: the scale of each layout, its own or otherwise its drawing's
SELECT ?layout ?scale ?basis WHERE {
  ?sheet  a admeta:DrawingSheet ;
          admeta:contains ?layout .
  ?layout a admeta:Layout .
  OPTIONAL { ?layout (admeta:layoutScale|admeta:hasScale)  ?own }
  OPTIONAL { ?sheet  (admeta:drawingScale|admeta:hasScale) ?nominal }
  BIND(COALESCE(?own, ?nominal) AS ?scale)
  BIND(IF(BOUND(?own), "own",
          IF(BOUND(?nominal), "assumed from sheet", "none")) AS ?basis)
}
```

**CQ 1.5:** *Which drawings state no scale at all?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 1.5: the drawings that state no scale
SELECT ?sheet WHERE {
  ?sheet a admeta:DrawingSheet .
  FILTER NOT EXISTS { ?sheet (admeta:drawingScale|admeta:hasScale) ?scale }
}
```

**CQ 1.6:** *Which layouts have no scale of their own and sit on a drawing with no scale, so that their scale cannot be determined?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 1.6: the layouts whose scale cannot be determined
SELECT ?layout WHERE {
  ?sheet  a admeta:DrawingSheet ;
          admeta:contains ?layout .
  ?layout a admeta:Layout .
  FILTER NOT EXISTS { ?layout (admeta:layoutScale|admeta:hasScale)  ?own }
  FILTER NOT EXISTS { ?sheet  (admeta:drawingScale|admeta:hasScale) ?nominal }
}
```

**CQ 1.7:** *Which layouts are drawn at a different scale from their drawing?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>

# CQ 1.7: the layouts drawn at another scale than their drawing
SELECT ?layout ?own ?nominal WHERE {
  ?sheet  a admeta:DrawingSheet ;
          (admeta:drawingScale|admeta:hasScale) ?nominal ;
          admeta:contains ?layout .
  ?layout a admeta:Layout ;
          (admeta:layoutScale|admeta:hasScale) ?own .
  FILTER (?own != ?nominal)
}
```

CQ 1.5 and CQ 1.6 are the closed-world checks for a missing scale (see §2.2).

---

## 6. Traceability Matrix

| OWL Term                       | Module                 | Action | CQ(s)                                          | FR(s)                              |
| ------------------------------ | ---------------------- | ------ | ---------------------------------------------- | ---------------------------------- |
| `admeta:DrawingSheet`        | `adiro_drawing_metadata` | REUSE  | CQ 1.x, CQ 2.x, CQ 3.x, CQ 5.x, CQ 6.x, CQ 8.x | FR 1, FR 2, FR 3, FR 5, FR 6, FR 8 |
| `admeta:Layout`              | `adiro_drawing_metadata` | REUSE  | CQ 1.4, CQ 1.6, CQ 1.7, CQ 5.x, CQ 6.x, CQ-I 1, CQ-I 2, CQ-I 3         | FR 5, FR 6                         |
| `admeta:LayoutContentType`   | `adiro_drawing_metadata` | REUSE  | CQ 6.x, CQ-I 3                                 | FR 6                               |
| `admeta:DrawingRevision`     | `adiro_drawing_metadata` | NEW    | CQ 3.x, CQ 4.x, CQ 7.x                         | FR 3, FR 4, FR 7                   |
| `admeta:Project`             | `adiro_drawing_metadata` | NEW    | CQ 2.x, CQ-I 1                                 | FR 2                               |
| `adcore:Discipline`           | `adiro_discipline_core`    | REUSE  | CQ 5.x, CQ-I 1, CQ-I 2, CQ-I 3                 | FR 5                               |
| `admeta:StatusCode`          | `adiro_drawing_metadata` | NEW    | CQ 7.2, CQ 8.2                                 | FR 7                               |
| `admeta:Stage`, `admeta:stageRank`, `admeta:RIBAPlanOfWork2020StageScheme` | `adiro_drawing_metadata` | NEW | CQ 7.3 | FR 7 *(Added in [v0.38](#9-version-history).)* |
| `admeta:HOAI2021WorkStageScheme`, `admeta:AIAPhaseScheme`, with their links to the RIBA stages (`skos:closeMatch`) | `adiro_drawing_metadata` | NEW | CQ 7.3 | FR 7 *(Added in [v0.39](#9-version-history).)* |
| `admeta:PurposeOfIssue`, `admeta:PurposeOfIssueScheme` | `adiro_drawing_metadata` | NEW | CQ 7.1 | FR 7 *(Added in [v0.38](#9-version-history).)* |
| `admeta:ReviewStateScheme` | `adiro_drawing_metadata` | NEW | CQ 7.2, CQ 8.2 | FR 7 *(Added in [v0.38](#9-version-history).)* |
| `admeta:UKNationalAnnex2021SuitabilityScheme` | `adiro_drawing_metadata` | NEW | CQ 7.2, CQ 8.2 (by `skos:closeMatch` to the review states) | FR 7 *(Added in [v0.38](#9-version-history).)* |
| `admeta:DrawingPackage`      | `adiro_drawing_metadata` | NEW    | CQ 8.x                                         | FR 8                               |
| `admeta:contains`            | `adiro_drawing_metadata` | REUSE  | CQ 1.4, CQ 1.6, CQ 1.7, CQ-I 1, CQ-I 2, CQ-I 3                         | (structural)                       |
| `admeta:hasRevision`         | `adiro_drawing_metadata` | NEW    | CQ 3.x                                         | FR 3                               |
| `admeta:isAuthoredBy`           | `adiro_drawing_metadata` | NEW    | CQ 4.1, CQ 4.4                                 | FR 4                               |
| `admeta:isCheckedBy`          | `adiro_drawing_metadata` | NEW    | CQ 4.2, CQ 4.5                                 | FR 4                               |
| `admeta:isApprovedBy`         | `adiro_drawing_metadata` | NEW    | CQ 4.3, CQ 4.5, CQ-I 1                         | FR 4                               |
| `admeta:assertsRevision`      | `adiro_drawing_metadata` | NEW    | CQ 3.4                                         | FR 3                               |
| `admeta:hasStatusCode`       | `adiro_drawing_metadata` | NEW    | CQ 7.2, CQ 8.2                                 | FR 7                               |
| `admeta:hasStage`            | `adiro_drawing_metadata` | NEW    | CQ 7.3                                         | FR 7 *(Added in [v0.38](#9-version-history).)* |
| `admeta:hasPurposeOfIssue`   | `adiro_drawing_metadata` | NEW    | CQ 7.1                                         | FR 7 *(Added in [v0.38](#9-version-history).)* |
| `admeta:belongsToProject`    | `adiro_drawing_metadata` | NEW    | CQ 2.x, CQ-I 1, CQ-I 2, CQ-I 3                 | FR 2                               |
| `admeta:assertsProject`      | `adiro_drawing_metadata` | NEW    | CQ 2.3, CQ 2.4                                 | FR 2                               |
| `adcore:hasDiscipline`        | `adiro_discipline_core`    | REUSE  | CQ 5.x, CQ-I 1, CQ-I 2, CQ-I 3                 | FR 5                               |
| `admeta:hasProperty`         | `adiro_drawing_metadata` | REUSE  | CQ 6.x, CQ-I 3                                 | FR 6                               |
| `admeta:belongsToPackage`    | `adiro_drawing_metadata` | NEW    | CQ 8.x                                         | FR 8                               |
| `adprov:DrawingFile`            | `adiro_provenance`       | NEW    | CQ 9.2, CQ 9.3                                 | FR 9                               |
| `adprov:FilePage`               | `adiro_provenance`       | NEW    | CQ 9.1, CQ 9.3                                 | FR 9                               |
| `admeta:isOnPage`            | `adiro_drawing_metadata` | NEW    | CQ 9.1, CQ 9.2, CQ 9.3, CQ 9.4                 | FR 9                               |
| `adprov:belongsToFile`          | `adiro_provenance`       | NEW    | CQ 9.1, CQ 9.2, CQ 9.3, CQ 9.4                 | FR 9                               |
| `adprov:fileName`, `adprov:pageNumber` | `adiro_provenance` | NEW    | CQ 9.1, CQ 9.2                                 | FR 9                               |
| `adprov:fileModifiedAt`         | `adiro_provenance`       | NEW    | CQ 9.4                                         | FR 9                               |
| `adprov:storageLocation`, `adprov:contentHash`, `adprov:hashAlgorithm`, `adprov:mediaType`, `adprov:fileCreatedAt`, `adprov:fileCreatedBy`, `adprov:fileModifiedBy`, `adprov:pageCount`, `adprov:fileSize` | `adiro_provenance` | NEW | none yet: they identify, locate and describe the file (the first set of the file brainstorm) | FR 9 |
| `adprov:sourceLocation`, `adprov:sourcePage`, `prov:wasDerivedFrom` (a typing stub) | `adiro_provenance` | NEW | CQ 9.5 | FR 9 |
| `adprov:InferenceMeta`, `adprov:inferredWith`, `adprov:inferredBy` | `adiro_provenance` | REUSE | CQ 10.1, CQ 10.2, CQ 10.3 | FR 10 |
| `adprov:inferredAt`, `adprov:hasAcceptance`, `adprov:supersedes` | `adiro_provenance` | REUSE | CQ 10.3 | FR 10 |
| `adgeom:CoordinateFrame`, `adgeom:bboxXYXY`, `adprov:storageLocation` | `adiro_geometry`, `adiro_provenance` | REUSE | CQ 10.4 | FR 10 |
| `adgeom:resolutionDpi`, `adgeom:coversRegion`, `adgeom:imageOf` | `adiro_geometry` | NEW | CQ 10.4 | FR 10 |
| `prov:wasInformedBy` (typing stub) | `adiro_provenance` | NEW | CQ 10.5, CQ 10.6 | FR 10 |
| `prov:endedAtTime` (typing stub), `adprov:inferredAt`, `dcterms:isPartOf` between a run and its job | `adiro_provenance` | REUSE | CQ 10.5, CQ 10.6 | FR 10 |
| `adprov:TextReading`, `adprov:isReadingOf`, `adprov:readText`, `adprov:hasReadingOutcome`, `adprov:errorMessage` | `adiro_provenance` | NEW | CQ 11.1, CQ 11.2, CQ 11.3 | FR 11 |
| `adprov:StepKind` (`RegionDetection`, `TextRecognition`, `FieldExtraction`), `adprov:hasStepKind` | `adiro_provenance` | NEW | CQ 11.4 | FR 11 |
| `adprov:looksFor` | `adiro_provenance` | NEW | CQ 11.4 | FR 11 |
| `adprov:DetectedType`, `adprov:InferredEntity` | `adiro_provenance` | REUSE | CQ 2.4, CQ 8.4, CQ 11.1, CQ 11.2 (through the promoted type `admeta:Titleblock`); CQ 11.4 (the promoted type, and a type assertion not rejected) | FR 11 *(Added in [v0.35](#9-version-history).)* |
| `adprov:Configuration`, `adprov:configurationContent` | `adiro_provenance` | NEW | CQ 10.1 | FR 10 |
| `dcterms:isPartOf`, `prov:startedAtTime` (typing stubs) | `adiro_provenance` | NEW | CQ 10.1, CQ 10.2 | FR 10 |
| `prov:used` (typing stub) | `adiro_provenance` | REUSE | CQ 10.1, CQ 10.2 | FR 10 |
| `admeta:assertsPackage`      | `adiro_drawing_metadata` | NEW    | CQ 8.3, CQ 8.4                                 | FR 8                               |
| `admeta:drawingIdentifier`       | `adiro_drawing_metadata` | NEW    | CQ 1.1, CQ 1.2                                 | FR 1                               |
| `admeta:drawingTitle`        | `adiro_drawing_metadata` | NEW    | CQ 1.2                                         | FR 1                               |
| `admeta:hasScale`            | `adiro_drawing_metadata` | NEW    | CQ 1.3–1.7, CQ-I 2                                 | FR 1                               |
| `admeta:drawingScale`          | `adiro_drawing_metadata` | NEW    | CQ 1.3–1.7, CQ-I 2 (directly, or through `hasScale` with entailment) | FR 1                               |
| `admeta:layoutScale`         | `adiro_drawing_metadata` | NEW    | CQ 1.4, CQ 1.6, CQ 1.7 (directly, or through `hasScale` with entailment) | FR 1                               |
| `admeta:sheetSize`           | `adiro_drawing_metadata` | NEW    | —                                              | FR 1                               |
| `admeta:revisionCode`        | `adiro_drawing_metadata` | NEW    | CQ 3.1, CQ 3.3, CQ 7.1, CQ 7.2, CQ 8.2 (in the reason) | FR 3 *(Amended in [v0.40](#9-version-history).)* |
| `admeta:issueDate`           | `adiro_drawing_metadata` | NEW    | CQ 3.2, CQ 3.3, CQ 3.5, CQ 3.6, CQ 7.1, CQ 7.2, CQ 8.2, CQ-I 1 | FR 3                               |
| `adprov:Person`                 | `adiro_provenance`       | NEW    | CQ 4.x, CQ-I 1                                 | FR 4                               |
| `adprov:AssertionOutcome` (`Empty`, `Illegible`, `NotPrinted`, `NotFound`, `Failed`, `Inconclusive`, `NotAttempted`), `adprov:hasOutcome` | `adiro_provenance` | NEW | CQ 3.6, CQ 4.6, CQ 10.3, CQ 11.2, CQ 11.3 | FR 3, FR 4, FR 11 |
| `adprov:AcceptanceStatus` (`Pending`, `Accepted`, `Rejected`), `adprov:hasAcceptance` | `adiro_provenance` | NEW | CQ 3.6, CQ 4.6 | FR 3, FR 4 |
| `adprov:supersedes`             | `adiro_provenance`       | NEW    | CQ 3.6, CQ 4.6                                 | FR 3, FR 4                         |
| `adprov:acceptedBy` | `adiro_provenance` | NEW | CQ 10.3 | FR 4 |
| `adprov:acceptedAt`, `adprov:acceptedUnder` | `adiro_provenance` | NEW | none yet: the record of an acceptance (the decision of [#85](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85)), not asked by a question | FR 4 |
| `admeta:personName`          | `adiro_drawing_metadata` | NEW    | CQ 4.x, CQ-I 1                                 | FR 4                               |
| `admeta:statusLabel`         | `adiro_drawing_metadata` | NEW    | none: the printed text of a code of a project's own code list *(Amended in [v0.38](#9-version-history).)* | FR 7                               |
| `admeta:projectName`         | `adiro_drawing_metadata` | NEW    | CQ 2.x                                         | FR 2                               |
| `admeta:projectNumber`       | `adiro_drawing_metadata` | NEW    | CQ 2.x                                         | FR 2                               |
| `admeta:packageName`         | `adiro_drawing_metadata` | NEW    | CQ 8.x                                         | FR 8                               |

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

---

## 7. Module Alignment Summary

This section makes the placement of every UC-01 term in the existing module hierarchy explicit, per [PR #15](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/15) review point #2 (@alelom).

**Module hierarchy** *(updated in [v0.6](#9-version-history))*:

```
adiro_provenance                      (foundational, domain-neutral: provenance and confidence, files, agents)
        |
        +---- adiro_geometry          (foundational: BoundingBox + CoordinateFrame; imports adiro_provenance)
                |
                +---- adiro_drawing_metadata  (imports adiro_geometry and adiro_provenance)
                        |
                        +---- adiro_drawing_symbology       (imports adiro_drawing_metadata only)
                        |
                        +---- adiro_discipline_core        (imports adiro_drawing_metadata only)
                                |
                                +---- adiro_facade_discipline   (also imports adiro_drawing_metadata)
```

**Term placement:**

| Module                 | UC-01 contribution                                                                                                                                                          |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `adiro_drawing_metadata` | **New classes:** `DrawingRevision`, `Project`, `StatusCode`, `Stage`, `PurposeOfIssue`, `DrawingPackage`. **New properties:** all UC-01 datatype properties; `hasRevision` (⊂ `contains`), `hasStatusCode`, `hasStage` and `hasPurposeOfIssue` (⊂ `hasProperty`), `belongsToProject`, `belongsToPackage`, `isAuthoredBy`, `isCheckedBy`, `isApprovedBy`, `isOnPage`. **New code lists:** the stages of the RIBA Plan of Work 2020, the purposes of issue, the review states and the UK National Annex suitability codes (2021 edition). *(Amended in [v0.38](#9-version-history).)* |
| `adiro_provenance`       | **New classes:** `AssertionKind` (the class of the field kinds of the `TitleblockFieldScheme`), `Configuration` (FR 10, with `configurationContent`), `TextReading` and `StepKind` (FR 11, with the outcome value `Failed` and the property `looksFor`), `DrawingFile`, `FilePage`, and the agents `Party`, `Person` and `Organisation` (moved here from `adiro_drawing_metadata`), with the file and page properties of FR 9. **Reused:** `Assertion`, `InferenceMeta`, `hasConfidence`, `capturedCaption`, `hasSource`, `inferredBy`/`inferredWith`/`inferredFrom`/`inferredAt`, the `TitleblockFieldScheme` binding via `hasAssertionKind`, and `InferredEntity` with the assertion kind `DetectedType`, which record a detected title block before its type is accepted. Carries **extracted** title-block values, and the types of detections, before validation - see the design notes in §2.1. *(Amended in [v0.31](#9-version-history).)* *(Amended in [v0.35](#9-version-history).)* |
| `adiro_geometry`         | **Reused:** the `Titleblock` region may carry a `BoundingBox` (via `hasBoundingBox`; the box is never itself typed `Titleblock`, §2.1) interpreted by a `CoordinateFrame` (which reads the page the drawing is on, via `describesPage`) — i.e. *where the title block sits on the page*. The extracted field values are read from within that one region and are **not** individually localised. **New:** `resolutionDpi`, `coversRegion` and `imageOf` (FR 10): the image of the page, or of a region of it, that a step saw, at its resolution, and the kept image file. *(Added in [v0.5](#9-version-history); amended in [v0.19](#9-version-history).)* *(Amended in [v0.35](#9-version-history).)* |
| `adiro_drawing_symbology`   | No UC-01 contribution.                                                                                                                                                      |
| `adiro_discipline_core`    | **Reused:** `Discipline` and its subclasses; `hasDiscipline`, whose domain is `admeta:Layout` (G5). *(Amended in [v0.24](#9-version-history).)*                                   |
| `adiro_facade_discipline`    | No UC-01 contribution.                                                                                                                                                      |

**SubProperty wiring:**

```
admeta:contains (already exists)
  └── admeta:hasRevision (NEW)

admeta:hasProperty (already exists)
  ├── admeta:hasStatusCode (NEW)
  ├── admeta:hasStage (NEW)
  └── admeta:hasPurposeOfIssue (NEW)
```

All other new object properties (`belongsToProject`, `belongsToPackage`, `isAuthoredBy`, `isCheckedBy`, `isApprovedBy`, `assertsRevision`, `assertsProject`, `assertsPackage`) are declared at the top level — they are associative or role-differentiated and do not fit the "containment" or "characterising property" generalisations.

---

## 8. Open Issues — Pending Team Discussion

These items affect UC-01 but cannot be unilaterally decided in the ORSD; recording for review.

| ID  | Issue                                                                                                                                                              |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| G5  | ~~Should `hasDiscipline` domain move from `LayoutContentType` to `Layout`?~~ **Resolved**: its domain is `admeta:Layout`; discipline characterises the layout, not its content type. |
| G13 | ~~**What a region detection looked for.**~~ **Resolved** ([#379](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/379), decided in [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349#discussioncomment-20232630)): each step names the class it looks for (`adprov:looksFor`), and CQ 11.4 reads only the steps that look for a title block, so a page that a region detection of another use case searched is not listed. A region is still not tied to the run that detected it, so CQ 11.4 cannot say which run missed a title block another run found. *(Added in [v0.18](#9-version-history); resolved in [v0.30](#9-version-history).)* |
| G5b | Should `DrawingSheet` itself carry a `hasDiscipline` (a "primary discipline" for the whole drawing) in addition to Layout-level discipline?                          |
| G11 | ~~**Direct properties vs `FieldAssertion`.**~~ **Resolved** ([#85](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85), [#187](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/187)): a value is promoted when its assertion is accepted, by a pipeline rule or a person, with the acceptance recorded on the assertion; both layers are kept, and the direct properties are permanent. See the design note in §2.1. |
| G12 | ~~**A missing person is two different facts.**~~ "The extraction did not find the author" and "the drawing names none" must be told apart (the first is retried or reviewed, the second is a defect of the drawing). Decided: record absence as a value-less `Assertion` (`FieldAssertion` when it was decided) with an outcome. *(Amended in [v0.31](#9-version-history).)* **Resolved**: the vocabulary is in `adiro_provenance` (`hasOutcome`, `hasAcceptance`, [#187](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/187)), and CQ 4.6 reports a drawing by cause. |
| G10 | ~~`:Metadata` class name misleading~~ — **resolved**: renamed to `:MetadataContainer` (team decision). The class models visual supporting regions (titleblock, legend, etc.), not semantic metadata. |
| —   | ~~Project-wide convention for `owl:inverseOf`~~ — **resolved** in [#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21): ADIRO does not declare inverse properties. `isRevisionOf` removed; use `^admeta:hasRevision`. |
| —   | ~~"Civil" discipline~~ — **resolved**: `Civil` is a direct subclass of `adcore:Discipline` (team decision).                                           |

---

## 9. Version History

### v0.40 (current — draft)

Changes from v0.39, made when two issue dates became ordered only when they do not overlap, and a doubtful answer became marked rather than left out ([#476](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/476)). MAJOR: competency questions CQ 7.1, CQ 7.2 and CQ 8.2 are re-scoped. Their wording is unchanged, but what they return is not: a drawing they left out is now returned, marked, and their answers gain two columns, `?possibly` and `?reason`, as CQ 3.2's re-scoping in v0.36 gave it `?possibly`.

- **Two issue dates are ordered only when they do not overlap** (§4, the note under CQ Group 7, and the queries of CQ 7.1, CQ 7.2 and CQ 8.2). Until v0.39 the queries compared the dates as text, so within the same month a full date counted as later than the month printed with no day, and two revisions dated by the same month were both latest (decided in the review of [#440](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/440#discussion_r4904692990)). A revision dated "January 2024" may have been issued after the one dated 15 January, so that order was a guess. A full date is now one day and a month the whole month, as CQ 3.2 reads it: a revision is surely after another only when its date starts after the other's ends. Two revisions issued on the same day are still both latest.
- **A doubtful answer is returned and marked, not left out** (§4, the note under CQ Group 7 and the notes under CQ 3.5 and CQ 8.2). Until v0.39 CQ 7.1, CQ 7.2 and CQ 8.2 left out a drawing with a revision that records no issue date, as not decidable (decision C in the review of [#443](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/443)). That decision is revised: a revision with no issue date, or one whose date overlaps the matching revision's, may be later, so it makes the answer doubtful, and the three queries return it as CQ 3.2 returns a month that contains the day it asks about: with `?possibly` true and a `?reason` naming each such revision by its revision code ("P04 (2024-01) may be later than P03 (2024-01-15)", "P05 has no issue date"). For CQ 7.2, a change is doubtful when the two revisions' dates overlap, or when another revision may lie between them or has no issue date. A revision that is surely later, or surely between the two that CQ 7.2 compares, still rules an answer out. A certain answer has `?possibly` false and an empty `?reason`.
- **The note on the latest row of an issue / revision table** (§4, under the CQ 3.5 and CQ 3.6 queries) points to the new rule: a month that contains another row's date, or two rows in the same month, do not settle which row is the latest.
- **§6** names CQ 7.1, CQ 7.2 and CQ 8.2 beside `revisionCode`, which their reason reads.

### v0.39 (draft)

Changes from v0.38, made when the stages of German and US practice were added and linked to the RIBA stages ([#466](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/466), from the survey of [#437](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/437)). MINOR: no requirement, term or competency question is added or removed; two code lists of values are added, and CQ 7.3 asks the same question of the stages of other plans of work.

- **Two code lists of stages are added** (§2.1, the design note "three values of a revision" under FR 7, §6): `HOAI2021WorkStageScheme`, the work stages (Leistungsphasen) 1 to 9 of the HOAI 2021, and `AIAPhaseScheme`, the five phases of an architect's services as the AIA names them (schematic design, design development, construction documents, bidding or negotiation, construction administration), each stage typed `Stage` and ranked within its list. Until v0.38, the FR 7 design note said that a project whose drawings print the US phases or the German work phases records them as a code list of its own; until someone made that list, a stage printed on such a drawing stayed a `Pending` claim and was never promoted.
- **Each HOAI and AIA stage is linked to one RIBA Plan of Work 2020 stage** with `skos:closeMatch` (a new design note under FR 7, "stages of different plans of work", with the table of pairs). The pairs are ADIRO's judgement, stated by none of the sources: LPH 4 (permit planning) is matched to Stage 3, and the tender stages (LPH 6, LPH 7, bidding or negotiation) to Stage 4, since the RIBA plan makes a planning application and procurement tasks, not stages. Close matches, not exact ones, since `skos:exactMatch` is transitive and would make two stages close to one RIBA stage equal. The `stageRank` row (§2.2) says that stages of two plans of work are compared through these links.
- **CQ 7.3 reaches the stages of other plans of work** (§4, §5): "Which drawings were issued at Stage 4 of the RIBA Plan of Work 2020 or later, or at a stage of another plan of work linked to one?" Until v0.38 it compared the ranks of RIBA stages only. The recorded query now follows the `skos:closeMatch` link of a stage to a RIBA stage, in either direction, and compares that stage's rank, so a drawing issued at LPH 5 or at construction documents is found and one at LPH 3 or design development is not; a stage linked to no RIBA stage is left out. The "No inference" convention (§5) names the new links among the facts read from the ontology.
- **A stage number is unique only within its list** (the design note "stages of different plans of work"): the HOAI numbers 1 to 7 are also RIBA numbers, so an extraction chooses the list of a bare "Stage 3" from the context (the project's plan of work, an "LPH", "LP" or "RIBA" prefix, or the caption) and leaves a number the context does not settle `Pending`.

### v0.38 (draft)

Changes from v0.37, made when the status of a revision was split into its stage, its purpose of issue and its status ([#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263), option E′, from the desk research on that issue and the survey of [#437](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/437)). MAJOR: two entities (`Stage`, `PurposeOfIssue`), an attribute (`stageRank`) and two relations (`hasStage`, `hasPurposeOfIssue`) are added, an entity (`StatusCode`) is re-scoped, competency questions CQ 7.1, CQ 7.2 and CQ 8.2 are re-scoped and CQ 7.3 is added.

- **FR 7 is the stage, the purpose of issue and the status of each revision** (§3, with a new design note). Until v0.37 it asked for "the approval status" of each revision, as one controlled vocabulary of status codes whose examples were purposes of issue (Issued for Construction, Issued for Review, Approved for Construction). Drawings print three different values, often in separate fields: UK drawings print a stage and a separate purpose on the same drawing, a tender can be issued at RIBA Stage 3 or Stage 4, and review states recur at every stage. Each is now a concept of a code list on the revision. FR 3 names the three values among what a revision carries.
- **`StatusCode` is re-scoped** (§2.1) to the status or suitability of an issue, keeping its IRI; `Stage` and `PurposeOfIssue` are added beside it (§2.1), with `hasStage` and `hasPurposeOfIssue` (§2.3) and `stageRank` (§2.2), the position of a stage in its plan of work. `statusLabel` is the printed text of a code of a project's own code list (§2.2).
- **The code lists** (§3, the design note): the RIBA Plan of Work 2020 stages, a list of purposes of issue, a list of review states and the UK National Annex suitability codes, 2021 edition, are defined in `adiro_drawing_metadata`; any other code list is a scheme of the project's own. The field kind of a value is chosen by the code list that holds it, not by its caption, and one printed value can give two assertions.
- **A value that no code list holds is kept as a claim** (§3, the design note on FR 7): its kind is taken from its caption, its text stays in the reading, and its assertion stays `Pending` with no value, so it is not promoted until someone places the value in a code list. The assertion then made, of the kind that list gives, supersedes the claim when that kind is the caption's; otherwise the claim is rejected and the new assertion stands beside it, since an assertion supersedes only one of the same kind.
- **CQ 7.1 reads the purpose of issue of the latest revision** (§4): "currently Issued for Construction" is the purpose construction, and the latest revision is the one with the latest issue date. Recorded as a query.
- **CQ 7.2 reads a change of status from one revision to the next** (§4): from "For Review" to "Approved"; "Approved for Construction" is recorded as the status Approved and the purpose construction. Recorded as a query.
- **The notes under CQ 3.5 and CQ 3.6 give the reason that still holds** (§4). They said that ADIRO records no order of a drawing's revisions, so a query cannot pick the current one; CQ 7.1, CQ 7.2 and CQ 8.2 now pick the latest revision by its issue date. CQ 3.5 still reads only the drawing's own issue date, because that is the date the title block gives for the current issue, and the latest dated revision is not always the current one: the current issue's row may not have been read, or its date may be missing.
- **CQ 7.1, CQ 7.2 and CQ 8.2 leave out a drawing with an undated revision** (§4, their queries and the note under CQ Group 7), as not decidable, not as not matching: the undated revision may be the newest, or lie between the two that CQ 7.2 compares, so an answer from the dated ones could be wrong. A revision with no issue date is a normal case (a date read as `Illegible`, or not yet accepted), and the note gives the condition that lists the drawings left out (review of [#443](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/443)).
- **CQ 7.2 and CQ 8.2 follow `skos:closeMatch` from a review state to the UK National Annex codes close to it** (§4, their queries and notes; §5; §6). `adiro_drawing_metadata` links S2 to For Information, S3 to For Comment and For Review, S4 and S5 to For Approval and A to Approved, and S0, S1 and B to none; the pairs are ADIRO's judgement, not stated by the National Annex. The queries follow the links explicitly, in either direction, read from the ontology loaded as data, so a drawing that prints S3 is found by CQ 8.2, and S3 → A is a change from For Review to Approved for CQ 7.2. The note under CQ 8.2 no longer asks a project that prints the National Annex codes to ask for S3 instead (review of [#443](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/443)).
- **The note on the latest row of an issue / revision table points to the rule for comparing dates** (§4, the note under the CQ 3.5 and CQ 3.6 queries): within a month, a full date counts as later than the month printed with no day, and two rows with the same date are both latest, as the note under CQ Group 7 states.
- **The 2026-12 title-block survey** (design note, §4.1) says that, since the survey, the stage and the purpose of issue have field kinds and properties of their own.
- **CQ 7.3 is added** (§4): the drawings issued at RIBA Stage 4 or later, by the rank of the stage. Recorded as a query; it reads the code list from the ontology loaded as data, which §5 now names beside the field kinds.
- **CQ 8.2 reads the status "For Comment" of the latest revision** (§4), a review state, or a National Annex code close to it. Recorded as a query.
- **§6 and §7** list the new terms and code lists, and the sub-properties of `hasProperty`.

### v0.37 (draft)

Changes from v0.36, made when the title-block field survey ([#437](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/437)) found that revision tables list their rows in either order. MINOR: a clarification; no entity, attribute, relation or competency question changes.

- **The current issue of a revision table is its row with the latest date** (§4, the note under the CQ 3.5 and CQ 3.6 queries): not the first or the last row, since tables list their rows newest first or oldest first, and not the highest revision code, since codes do not sort by time.
- **Why only the drawing's own issue date counts** (§4, the note under the CQ 3.5 query, and the note under the CQ 3.5 and CQ 3.6 queries): the reason was that ADIRO records no order of a drawing's revisions, so the current one could not be picked from them, and that the extraction sees the latest dated row, which a query cannot. With the current issue found by its date, a query can pick the latest dated of the recorded revisions; the reason that still holds is that the recorded revisions may be incomplete or undated, so the latest dated of them need not be the current issue, while the extraction reads every row of the table. What CQ 3.5 and CQ 3.6 read is unchanged.

Changes from v0.36, made when the second edition of the title-block field survey was published ([#437](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/437)). MINOR: a design note added; no entity, attribute, relation, requirement or competency question changes.

- **A design note, the [title-block field survey, second edition (2026-12)](design-notes/titleblock-field-survey-2026-12.md).** 196 title blocks from 39 projects (UK, Middle East, US, Germany; designers and facade contractors), read with the method and the 40% rule of the 2026-09 edition, with every caption as printed and the form of each value; the 30 UK and 13 US public drawings of the desk research on [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263) as a separate source. Its findings bear on stage, status and purpose of issue ([#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263), pending at the survey date), dates ([#424](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424)), the names of the field kinds ([#438](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/438)), the scale rules, revision tables (the latest row is found by its date, not its position), people, project and package, terms no drawing prints ([Discussion #433](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/433)), the terms the 2026-09 edition withdrew, values printed outside the title block ([#256](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/256)), view captions and names ([Discussion #267](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/267)) and organisation roles ([Discussion #439](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/439)).
- **The 2026-09 edition is kept as written**, with a line at its top pointing to the second edition.

### v0.36 (draft)

Changes from v0.35, made when an issue date printed as a month and year with no day became an `xsd:gYearMonth` ([#424](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424)). MAJOR: an attribute (`issueDate`) is re-scoped and a competency question (CQ 3.2) is re-scoped.

- **`issueDate` is an `xsd:date` or an `xsd:gYearMonth`** (§2.2, the attribute table and a new design note). Until v0.35 its type was `xsd:date` alone, so a drawing whose title block prints only a month and year (as the A/E/C Graphics Standard 2.2 prints its issue and revision dates, §2.1.9 and §7.3) could record no issue date without inventing a day. It now records the month as printed (`"2014-10"`), never completed with a day: a stored first day of the month could not be told from a printed one. An `IssueDateField` assertion records it with the same datatype and the promotion writes it unchanged. The note also says that neither datatype is in the OWL 2 datatype map: a reasoner accepts the values, and an OWL 2 DL profile check reports every such data value, as it already did for every `xsd:date`.
- **CQ 3.2 reads a month as an interval, and is recorded as a query** (§4). It had no recorded query. A month counts as issued after the day asked about when the whole month lies after it; a month that contains that day is returned apart, with `?possibly` true, and no day is guessed. The query is given the first day it counts and compares the dates as text, which reads the two datatypes alike in every SPARQL engine (a comparison of typed values would drop every month). It returns one row per drawing: a drawing with any own date or month definitely after the day is counted even when another of its dates is a month that contains the day, and `?issueDate` is the date that decided the row. The question's wording names the second group.
- **CQ 3.3, CQ 3.5 and CQ 3.6** (§4, the note under CQ 3.2): a month is a recorded date, so a drawing dated with one is not listed by CQ 3.5 or CQ 3.6; CQ 3.3 lists it as recorded, and ordered by its text a month comes before the dates within it. Their queries are unchanged.
- **CQ-I 1 compares its issue date as text** (§5): "after March 2024" is a date or a month from April 2024 on. Its filter compared typed dates, which would have dropped every month, and also counted the days of March after the first.
- **A data check** (`uc01-dates.shacl.ttl`, named in the design note): an `issueDate` of any other datatype, or an ill-formed one, is a violation.

### v0.35 (draft)

Changes from v0.34, made when the type of a detection became an assertion that is promoted once accepted ([#378](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/378), decided in [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348)). MINOR: a clarification of how a detection is recorded, and a correction of CQ 11.4's query. No competency question is added, removed or re-scoped: CQ 11.4 asks the same question, and its query now answers it as UC-03's CQ 5.5 answers the same question for reference symbols.

- **How a detection is recorded** (§2.1, a new design note). The detected title block is an individual of its own with its box (`adgeom:hasBoundingBox`), only an `adprov:InferredEntity` until an assertion of kind `adprov:DetectedType`, whose value is `admeta:Titleblock`, is accepted; the promotion query then writes its type, unchanged, since `DetectedType` maps to `rdf:type`. The box is never typed with the detected class. A detection below the confidence gate stays pending and untyped, and a rejected one is never typed. UC-01 did not say this before, so a detected region could be read as typed `Titleblock` straight away.
- **The questions that read a title block read only accepted detections** (§2.1): CQ 2.4, CQ 8.4, CQ 11.1 and CQ 11.2. Their queries are unchanged: they read `a admeta:Titleblock`, which the promotion writes for an accepted detection, so no filter is needed, and CQ 11.1 and CQ 11.2 do not read the text of a pending or rejected detection. The test of the promotion already covers a type assertion (`tests/test_uc01_competency_queries.py`).
- **CQ 11.4 counts a pending title-block detection as found** (its query, and the note under the CQ Group 11 queries). A page whose title-block detection is pending or accepted is not listed; a page whose title-block detections are all rejected, or that has none, is. A title block is on the page when a drawing on the page contains it or its box is on the page. This follows UC-03's CQ 5.5: a pending detection is something to review, not a page where nothing was found. Before, the query read only the promoted type, so it would have listed a page whose only detection was pending. UC-01 has no counterpart of UC-03's CQ 7.5, which lists the detections awaiting review; such a list would be a new competency question. Tested in `tests/test_uc01_competency_queries.py`.
- **`DetectedType` added** to the entities of §2.1 (REUSE), and with `InferredEntity` to the traceability matrix (§6) and the module alignment (§7). The module hierarchy of §7 is unchanged: `adiro_provenance` already holds both terms.

### v0.34 (draft)

Changes from v0.33, made when every competency question was given the Suite ORSD CQ it answers ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86)). MINOR: a column and a sentence; no entity, attribute, relation or competency question changes what it means.

- **A Suite ORSD CQ column on every CQ group of §4**, Group I included, as UC-03 has: each question names the CQ of the Suite ORSD it answers, "(in part)" when it answers only part of it, or "—". The questions that read a title-block value answer CQ 1.1 in part (CQ 7.2, the status codes of the revisions, and CQ 11.2, the text read from the title block, among them); those that read only how a drawing is filed (CQ 2.1, 2.2, 8.1 and CQ-I 3) answer none. CQ 2.4 and 8.4 (a title block against the filing) and the closed-world checks CQ 1.5, 1.6 (the scale) and CQ 4.4 (the author) answer CQ 2.3 in part; CQ 3.5 and 4.5, plain queries and not checks, answer none. CQ 10.1 and 10.3 answer CQ 4.4 in part and CQ 10.4 CQ 3.1 in part, each for one field of one drawing. The others answer none.
- **The introduction of §4** says what the column is, and that UC-01 answers none of CQG 5.

### v0.33 (draft)

Changes from v0.32, made when CQ 3.5 and CQ 3.6 were restricted to the drawing's own issue date ([#401](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/401)). MAJOR: two competency questions are re-scoped.

- **CQ 3.5 and CQ 3.6 read only the drawing's own issue date** (§4, the two questions, their queries and the note under them). In v0.32 a revision's issue date counted when the drawing recorded none, as for the author (CQ 4.4), and CQ 3.6 read the assertions about the drawing and each of its revisions. The issue date of a drawing is the date of its current issue; a revision's date is that revision's, and ADIRO records no order of a drawing's revisions, so the current one cannot be picked from them. A drawing whose own date is missing is now listed even when a revision is dated, and CQ 3.6 reads only the assertions about the drawing itself (its `?subject` column is removed). CQ 3.3 still lists each revision with its issue date.
- **A drawing whose title block prints its date only in an issue / revision table** (§4, the note under the CQ 3.5 and CQ 3.6 queries). The extraction records the date of the current issue, the latest dated row, as an `IssueDateField` assertion about the drawing itself, and its promotion gives the drawing's `issueDate`: the extraction sees the order of the rows, which a query cannot. Without it, such a drawing would be listed by CQ 3.5, and CQ 3.6 would report it `NotProcessed` although its date was read.

### v0.32 (draft)

Changes from v0.31, made when competency questions about drawings with no issue date were added ([#401](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/401)). MAJOR: two competency questions are added.

- **CQ 3.5 and CQ 3.6** (§4): which drawings have no recorded issue date, neither their own nor a revision's, and why. They ask CQ 4.4 and CQ 4.6 of the issue date: CQ 3.6 reads the assertions of kind `IssueDateField` and gives the reasons of CQ 4.6. The author is missing from a whole drawing set when its title block has no place for one, so its reasons are nearly all `NotPrinted`; the issue date is printed on most drawings, so a missing one shows the other reasons, a value read and awaiting acceptance, rejected or empty. Both queries are recorded and tested (`tests/test_uc01_competency_queries.py`).
- **Any revision's date counts** (§4, under the queries): ADIRO records no order of a drawing's revisions, so CQ 3.5 cannot single out the latest one; a drawing whose earlier revision is dated and whose latest one's date was not read is not listed, and the note says so.
- **A blank date is `Empty`** (§4, under the queries): a date line or a revision table printed with no entry is `Empty`, as the outcome is defined in `adiro_provenance`; `NotPrinted` is a title block with no place for a date.
- **CQ 3.5 is a plain query, not a check**: no requirement of this use case says every drawing carries an issue date, so it has no data-validation shape.
- **The traceability matrix** (§6) names CQ 3.5 and CQ 3.6 on `issueDate`, and CQ 3.6 and FR 3 on the outcomes, the acceptance and `supersedes`.

### v0.31 (draft)

Changes from v0.30, made when the assertion terms of `adiro_provenance` were renamed so that they no longer presuppose a field ([#390](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390), decided in [Discussion #386](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/386)). MINOR: no entity, attribute, relation or competency question changes what it means; the terms keep their meaning under new names.

- **`FieldAssertion` is `Assertion`, `FieldKind` is `AssertionKind`, `assertsFieldKind` is `hasAssertionKind` and `mapsToFieldProperty` is `mapsToProperty`** in the design notes of §2.1, the note under the queries, §7 and the resolution of G12 (§8; G11's struck-out title keeps the question as it was asked). The old terms stay in `adiro_provenance`, deprecated and equivalent (`mapsToFieldProperty` as a sub-property, the link OWL 2 DL allows between annotation properties).
- **`hasSource` replaces `assertedBy`** ([#400](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/400)): the property that links an assertion to the drawing element its value rests on. "By" suggested an agent; the agent is recorded on the step. `hasSource` is a sub-property of `prov:wasDerivedFrom`. `assertedBy` stays in `adiro_provenance`, deprecated and equivalent. The design note of §2.1 and §7 use the new name.
- **The recorded queries read the old and the new names** (the promotion, CQ 4.6, CQ 10.1, CQ 10.3 and CQ 10.4): the queries use no inference, so data written before the rename is found only by naming both. A later release of the checks reads the new names only.

### v0.30 (draft)

Changes from v0.29, made when `adiro_provenance` gained a property that names the class a step looks for ([#379](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/379)), as decided on [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349#discussioncomment-20232630) (G13 option 1, and Q1). MINOR, as decided there: CQ 11.4 asks the same question, and its query now reads what the question already said.

- **FR 11 widened** (§3): the text read from any region a step detected, not only from a title block, and the pages on which a step detected none of what it looked for, not only those with no title block. `adprov:looksFor` is a derived term, and the design note says that a step names what it looks for.
- **CQ 11.4's query filters on `looksFor admeta:Titleblock`** (§4): a page that only a step looking for another class searched, such as a region detection that matches printed drawing numbers, is no longer listed as searched for a title block. Nor is a page searched only by a region detection that states no `looksFor`, which is every region detection recorded before the property existed: such data drops out of CQ 11.4 until each step states what it looked for, and the data checks warn of a region detection that states nothing (`steps.shacl.ttl`). The query is released with the checks, so the change is a MAJOR change of the checks (`changelogs/checks.md`). The note under the queries says so.
- **The readings design note** (§3) says a reading reads a region, such as a `Titleblock`, or a whole `FilePage`, as FR 11 now does, and that a region detection that states nothing it looks for is not read as a search for a title block.
- **G13 resolved** (§8). Its remaining point, that a region is not tied to the run that detected it, stays as stated under the queries.
- **`adprov:looksFor` added** to the traceability matrix (§6) and the module alignment (§7).

### v0.29 (draft)

Changes from v0.28, made when the outcome `NotAttempted` was added to `adiro_provenance` ([#353](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/353)). MINOR: the released CQ 4.6 query already returns any outcome as its reason, so no requirement or question changes what it asks; the page now names the new value.

- **CQ 4.6 gains the reason `NotAttempted`** (§4): a step that did not search because a value it depends on is missing or not accepted, looked for again once that value is accepted. A test pins it (`tests/test_uc01_competency_queries.py`).
- **The outcome-only assertions the promotion leaves out** (§2.1) list `NotAttempted`, and the design note of §2.1 lists the seven outcomes.
- **The `AssertionOutcome` row of §6** lists `NotAttempted`.

### v0.28 (draft)

Changes from v0.27, made when the outcome `Inconclusive` was added to `adiro_provenance` ([#352](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/352)). MINOR: the released CQ 4.6 query already returns any outcome as its reason, so no requirement or question changes what it asks; the page now names the new value.

- **CQ 4.6 gains the reason `Inconclusive`** (§4): a step that found something but settled on no value, reviewed like `Empty` and `Illegible`. A test pins it (`tests/test_uc01_competency_queries.py`).
- **The outcome-only assertions the promotion leaves out** (§2.1) are listed in full: `Failed`, missing since v0.18, and `Inconclusive`.
- **The `AssertionOutcome` row of §6** lists `Inconclusive`.

### v0.27 (draft)

Correction from v0.26, made when the step kind `EntityLinking` was added to `adiro_provenance` ([#351](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/351)). MINOR: no entity, attribute, relation or competency question changes.

- **The `StepKind` row of §2.1** read as the full list of step kinds (region detection, text recognition, field extraction). It now says these are the kinds UC-01 uses and that the list has others, such as entity linking, which UC-03 uses. The terms UC-01 derives (FR 11, §6) are unchanged.

### v0.26 (draft)

Corrections from v0.25, made when `adiro_provenance` widened `RegionDetection` to any method of finding a region, matching the page's text included ([#354](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/354)). MINOR: no entity, attribute, relation or competency question changes.

- **The step kind no longer tells what a step looked for.** The design note of FR 11 said that, because every step has a kind, a step that found nothing "is still known for what it looked for", and §4 read every page a region detection used as searched for a title block. A region detection may now look for a printed number instead, so both say that the reading holds while the region detections in the store look only for title blocks. CQ 11.4 and its query are unchanged.
- **G13** (§8) records the decision ([Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349#discussioncomment-20232630)): each step is to name the class of region it looks for with a property of its own, which CQ 11.4 will read once it exists.

### v0.25 (draft)

Changes from v0.24, made when interrupted runs and their continuation were modelled for UC-01 ([#249](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/249)). MAJOR in substance (a requirement amended and competency questions added); the number stays in the 0.x series because the document is still a draft:

- **FR 10 amended** (§3): whether a run completed or was interrupted, which run it continues, which extraction job it belongs to, and when runs started and ended. A design note under FR 10 states the reading: a run records `prov:endedAtTime` only when it completed, a run that continues an interrupted one is `prov:wasInformedBy` it, a job is a `prov:Activity` its runs are part of (`dcterms:isPartOf`), as the data an extraction writes already has it, and a step may record its start.
- **CQ 10.5 and CQ 10.6 added** (§4), with their queries: interrupted runs and their last recorded work, and the runs of each job.
- **Durations are out of scope** ([Discussion #251](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/251)): how long a job or a step took describes how the process performed, which is left to the tools that run the extraction, so no question asks it.
- **`prov:wasInformedBy` added** as a typing stub (§6); a shape checks the start and the end of runs and steps (`data-validation/runs.shacl.ttl`).

### v0.24 (draft)

Corrections from v0.23, found in a consistency sweep of the documentation ([#306](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/306)). MINOR: no entity, attribute, relation or competency question changes.

- **Statements the ontology had overtaken**: §3 said `Civil` "is to be added" to `adcore:Discipline` and that the domain of `adcore:hasDiscipline` was "proposed to move" to `Layout`; both are in `adiro_discipline_core`. Open point G5 and the "Civil" row of §8 are marked resolved.
- **The module hierarchy of §7** no longer labels `adiro_provenance` and `adiro_geometry` "NEW" (both have been released for several versions); each says what it holds, and `adiro_drawing_metadata` names its two imports.
- **Every issue and pull request named on the page is a link.**
- **More statements the ontology had overtaken**: the `hasDiscipline` row of §2.3 and its footnote, and §7, still called its domain a pending change; `Person` is `adprov:Person` in `adiro_provenance` (FR 4 named it `admeta:Person`, and the §6 matrix listed it twice, once under the wrong module); the discipline hierarchy of the design note in §2.1 shows `Plumbing` under `MEP` and includes `Civil`; §7 no longer calls `adiro_provenance` and `adiro_geometry` "new"; the closed-world checks of §2.2 are SHACL shapes in `data-validation/`, not "the wider ABox validation work".
- **"Drawing", not "sheet"**, in the prose, the requirements and the competency questions, by the convention of `AGENTS.md`: a sheet is only the paper format ("sheet size"); the class `DrawingSheet` keeps its name. No question changes what it asks.
- **The *Action* column is explained** under each table: NEW is the LOT step "introduced by this use case", not a release status.

### v0.23 (draft)

Change from v0.22, made when the prefixes were aligned ([#289](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/289)). MINOR: no entity, attribute, relation or competency question changes. The queries and the text name the terms with `admeta:`, `adprov:` and `adgeom:` (before `metadata:`, `aprov:` and `geom:`); a prefix is a label, so no IRI changes.

### v0.22 (draft)

Changes from v0.21, made when three modules were renamed ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281)). MAJOR in substance (the modules and the IRIs of every term they define change); the number stays in the 0.x series because the document is still a draft:

- **The module names and prefixes follow the renames**: `adiro_domain_common` is `adiro_discipline_core` (prefix `adcore:`, formerly `dcommon:`), `adiro_common_symbols` is `adiro_drawing_symbology` and `adiro_facade_domain` is `adiro_facade_discipline`, in the term tables, the CQ-I 1 query and the module-hierarchy diagram.
- Nothing else changes: the requirements, competency questions, terms and their definitions are those of v0.21. The entries below keep the names of their time.

### v0.21 (draft)

Changes from v0.20, made when field kinds were given a class of their own and their scheme was documented ([#254](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/254), [#255](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/255), planned in [#257](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/257)). MAJOR in substance (an entity added); the number stays in the 0.x series because the document is still a draft:

- **`adprov:FieldKind` added** (§2.1 design note, §7): the field kinds of the `TitleblockFieldScheme` and the sentinel `UnidentifiedField` are individuals of it as well as of `skos:Concept`. It serves the questions that read an assertion's field kind (CQ Group 10, the promotion in §2.1); none of them changes, since they select field kinds by IRI or by scheme.
- **The design note on curated values and extracted assertions** (§2.1) says how a field kind relates to a region: through assertions, and through the domain of the property the kind maps to.

### v0.20 (draft)

Changes from v0.19, made when the recorded queries were released as a pinnable artefact ([#240](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/240)). MINOR: no entity, attribute, relation or competency question changes:

- **The scale queries are recorded** (§5): the queries of CQ 1.3 to CQ 1.7 now open with the comment line that names a recorded query (`# CQ 1.3: …`), so they are tested and released with the others.
- **CQ-I 1 is an illustration** (§5): it reads the discipline through the class hierarchy, which needs a reasoner, so it is not a recorded query; the text gives the pattern for a store without one.

### v0.19 (draft)

Changes from v0.18, made when the images a model sees were modelled for UC-01 ([#239](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/239), decided on [Discussion #235](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/235)). MAJOR in substance (a requirement amended, attributes, relations and a competency question added); the number stays in the 0.x series because the document is still a draft:

- **FR 10 amended** (§3): a value is traced to the image of the page its step saw, at its resolution and, for a crop, the region. The design note under FR 10 states the pattern: every image fed to a model is a pixel `CoordinateFrame` with `resolutionDpi`, a crop covers a region (`coversRegion`), the step uses the frame (`prov:used`), and a kept image is a `DrawingFile` that is an image of its frame (`imageOf`), stored at a location that may be relative to the root of the dataset. No transform is recorded.
- **CQ 10.4 added** (§4), with its query.
- **`resolutionDpi`, `coversRegion` and `imageOf` added** (§2.3, §6, §7) in `adiro_geometry`; a shape checks frames and kept images (`data-validation/frames.shacl.ttl`).

### v0.18 (draft)

Changes from v0.17, made when text readings were modelled for UC-01 ([#238](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/238), decided on [Discussion #235](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/235)) the history of a value was asked for ([#236](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/236)), and the queries were checked over named graphs ([#241](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/241)). MAJOR in substance (a functional requirement, classes, attributes and competency questions added); the number stays in the 0.x series because the document is still a draft:

- **FR 11 and CQ Group 11 added** (§3, §4): the text read from a title block or a page, its language and why none was read (CQ 11.1, CQ 11.2), which pages a run processed (CQ 11.3) and on which it detected no title block (CQ 11.4). The coverage questions that [#236](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/236) would have recorded as pending in §8 are answered here instead.
- **CQ 10.3 added** (§4): the history of the values of a field, by model or person, with how each was reviewed, from existing terms only. `acceptedBy` is now asked by a question (§6).
- **`TextReading`, `StepKind` and the outcome `Failed` added** (§2.1, §2.3, §6, §7), with `isReadingOf`, `readText`, `hasReadingOutcome`, `errorMessage` and `hasStepKind`; a shape checks that a reading has a text or an outcome (`data-validation/readings.shacl.ttl`). The design note under FR 11 says why a reading has its own outcome property.
- **CQ 4.6 gains the reason `Failed`**, retried like `NotFound`.
- **G13 added** (§8): what a region detection looked for, when a run detects several kinds of region.
- **How the recorded queries are run** (§5, [#241](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/241)): over named graphs, one per run and one for corrections, through the union default graph, with no inference; the ontology is loaded as data where the promotion needs it. Every recorded query is tested both ways, and none needed a change.

### v0.17 (draft)

Changes from v0.16, made when runs were modelled for UC-01 ([#237](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/237), decided on [Discussion #235](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/235)). MAJOR in substance (a functional requirement, a class, an attribute and a competency question added); the number stays in the 0.x series because the document is still a draft:

- **FR 10 and CQ Group 10 added** (§3, §4): which run, step and model produced a value, with which configuration, and which ontology versions the run used. CQ 10.1 and CQ 10.2 are recorded as queries, run without inference; CQ 10.2 recognises a version by the form of its IRI. The design note recommends how a configuration's IRI is built from its content.
- **`Configuration` and `configurationContent` added** (§2.1, §6), with the typing stubs `dcterms:isPartOf` (a step is part of its run, §2.3) and `prov:startedAtTime`; a shape checks that a configuration has exactly one content (`data-validation/configuration.shacl.ttl`). The design note under FR 10 states the pattern: a run is a `prov:Activity`, its steps are `InferenceMeta`, as UC-03's provenance profile ([#96](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/96)) does.

### v0.16 (draft)

Change from v0.15, made when the meaning of supersession was decided ([#221](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/221)). MINOR: the rule of a recorded query, no entity, attribute, relation or competency question changes; the number stays in the 0.x series because the document is still a draft:

- **Supersession takes effect on acceptance.** The promotion query withdrew any assertion that another one supersedes, whatever that one's acceptance, so a pending re-extraction that superseded an accepted title left the drawing with no title until it was reviewed, and a rejected one left it with none for good. Only an accepted assertion now withdraws the ones it supersedes. A correction by a person, who accepts it, still takes effect at once, and a value known to be wrong is withdrawn by rejecting it. The section after the promotion query states the rule and its cases.
- **Through a chain.** The withdrawal follows `supersedes` transitively (`adprov:supersedes+`), so an accepted correction of a correction withdraws the original even when the one in between was never accepted, and a chain gives at most one value. A cycle of `supersedes` is a validation error.
- **CQ 4.6 reads the same rule.** It no longer hides an assertion superseded only by a pending or rejected one, so a drawing with two unreviewed attempts shows both.
- **Keeping the derived statements.** A store that keeps the promoted statements replaces the earlier set; it does not add to it.

### v0.15 (draft)

Changes from v0.14, made when the place a file was obtained from was modelled ([#229](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/229)). MAJOR in substance (attributes, a relation and a competency question added); the number stays in the 0.x series because the document is still a draft:

- **FR 9 says where a file was obtained from** (§3). Before, it asked to identify and locate a file, and `storageLocation` recorded only where copies are kept, so a public drawing copied into internal storage before processing kept only internal addresses. `sourceLocation` (the address the bytes were obtained from) and `sourcePage` (the page describing the file at its origin) are new (§3, §6). A file made from another file points back to it with `prov:wasDerivedFrom`, and only the original records a source.
- **CQ 9.5 added** (§4), with its query: where the file of a drawing was obtained from, following the files it was made from. A data check warns about a file with no recorded origin, and, for a public release, reports an address that is not on a public host ([the file a drawing is stored in](../../design-decisions/file-and-page-metadata.md#where-a-file-came-from)).
### v0.14 (draft)

Change from v0.13, made when the data checks of an assertion's status and outcome were added ([#220](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/220)). MINOR: a clarification, no entity, attribute, relation or competency question changes; the number stays in the 0.x series because the document is still a draft:

- **The promotion statement is tied to validated data.** The sentence after the promotion query said that a pending, rejected, outcome-only or superseded assertion gives nothing, without condition. The query promotes any assertion that has `Accepted` among its statuses, so an assertion both `Accepted` and `Rejected` was promoted. The shapes now report such an assertion, and the sentence says it holds for data that passes them.

### v0.13 (draft)

Change from v0.12, made when the CQ 4.6 query was found to misreport two cases ([#219](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/219)). MINOR: a correction of a recorded query, no entity, attribute or relation changes; the number stays in the 0.x series because the document is still a draft:

- **CQ 4.6 reads the acceptance.** It reported a rejected value as `Pending`, because it took any assertion without an outcome to be awaiting acceptance, and a rejected `NotPrinted` as a finding that the drawing names no author. A rejected assertion is now `Rejected`, and an accepted value not yet promoted is `AcceptedNotPromoted`; an assertion with neither a value nor an outcome, which can never be promoted, is `NoValue`. The acceptance and the outcome are separate columns.
- **CQ 4.6 reads the assertions about the revisions.** CQ 4.4 counts a revision's author, but CQ 4.6 looked only at the assertions about the drawing, so a drawing whose revision's author was illegible was `NotProcessed`. It now gives one row per assertion about the drawing or one of its revisions, with its subject.

### v0.12 (draft)

Change from v0.11, made when the modules were renamed from `aec_*` to `adiro_*` ([#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171)). MINOR: no entity, attribute, relation or competency question changes, only the module names and the namespaces of the IRIs this document cites (the competency-question queries now use the `adiro_*` namespaces); the number stays in the 0.x series because the document is still a draft. The entries below keep the names of their time.

### v0.11 (draft)

Change from v0.10, made when the promotion rule was written down ([#85](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85)). MINOR: an example added; the number stays in the 0.x series because the document is still a draft:

- **The promotion is recorded as a SPARQL `CONSTRUCT`** after the design note in §2.1: an accepted assertion that has a value, and that no later assertion supersedes, gives the direct statement its field kind maps to. It runs on small data in `tests/test_uc01_competency_queries.py`. This is the "documented rule that the tooling runs" of the decision on [#85](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85).

### v0.10 (draft)

Changes from v0.9, made when the outcome and the acceptance of an assertion were modelled ([#187](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/187), decided in [#85](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85) and [#179](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/179)). MINOR: a design note amended, open issues resolved, one competency question added; the number stays in the 0.x series because the document is still a draft:

- **The design note "curated values vs extracted assertions" (§2.1) is amended**: a value is promoted when its assertion is accepted, the assertions are kept, the direct properties are permanent. G11 is resolved.
- **`AssertionOutcome`, `AcceptanceStatus` and their properties added in `aec_provenance`** (§6): `hasOutcome` (`Empty`, `Illegible`, `NotPrinted`, `NotFound`, following the ground-truth observation statuses), `hasAcceptance` (`Pending`, `Accepted`, `Rejected`), `acceptedBy`, `acceptedAt`, `acceptedUnder` and `supersedes`. G12 is resolved.
- **CQ 4.6 added**, with its query: a drawing with no recorded author, by cause.

### v0.9 (draft)

Changes from v0.8, made when the file a drawing is stored in was modelled ([#192](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/192)). MAJOR in substance (entities and relations added, one moved, one removed); the number stays in the 0.x series because the document is still a draft:

- **FR 9 and CQ Group 9 added** (§3, §4): the file a drawing is stored in, and the page of it. `DrawingFile`, `FilePage`, `isOnPage` and `belongsToFile` are new (§2.1, §2.3, §6), with the properties that describe a file and a page; CQ 9.1 and CQ 9.3 are recorded as queries. The design is in [the file a drawing is stored in](../../design-decisions/file-and-page-metadata.md).
- **`Person` moved to `aec_provenance`** (§2.1, §6), with its new parent `Party` and `Organisation`: they are domain-neutral, and a file's creator needs them too. `personName` stays in `aec_drawing_metadata`.
- **`hasCoordinateFrame` removed**: the coordinate frames of a drawing are reached with `isOnPage` and `describesPage`. A region of the drawing stays a `BoundingBox` (`hasBoundingBox`), now stated as a restriction on `MetadataContainer`, on `Layout` and on `DrawingElement`, so the title block, a revision table, a legend, a key plan, a note, a layout and any symbol or component may each carry one.

### v0.8 (draft)

Changes from v0.7, made when the person roles were extended to the drawing and the revision table was linked to its revisions ([#179](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/179), [#69](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/69)). MAJOR in substance (relations re-scoped and added, competency questions added); the number stays in the 0.x series because the document is still a draft:

- **`isAuthoredBy`, `isCheckedBy` and `isApprovedBy` now apply to a `DrawingSheet` as well as a `DrawingRevision`** (§2.3, FR 4, §6). The title block names who drew, checked and approved the drawing; a revision can be made by other people, so the two are different facts and both are kept. The "Person vs Role" note is amended. The domain is the union of the two classes; no cardinality, because an extraction may find nobody ([#84](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/84)). A drawing that records no author is read as authored by its revisions' authors (a path, not an entailment).
- **`assertsRevision` added** (`RevisionTable` to `DrawingRevision`, §2.3, FR 3, §6): one link per row of a printed revision table, so a table with revisions A, B and C asserts three. It records which table a revision was read from; it does not say which revision is the latest (that is read from `issueDate`).
- **`issueDate` applies to a `DrawingSheet` as well as a `DrawingRevision`** (§2.2): the title block's date is the drawing's, and "date authored" is the same property, not a second one.
- **`assertsProject` added** (`Titleblock` to `Project`, §2.3, FR 2, §6) with CQ 2.3 and CQ 2.4: the project a title block names is a claim, and the project a drawing is filed under (`belongsToProject`) is a fact; the two can differ, and CQ 2.4 finds the drawings where they do.
- **`assertsPackage` added** (`Titleblock` to `DrawingPackage`, §2.3, FR 8, §6) with CQ 8.3 and CQ 8.4, on the pattern of `assertsProject`. A title block may or may not name a package, so it is optional (no cardinality, nothing to compare when it names none).
- **CQ 3.4, CQ 4.4 and CQ 4.5 added**, with the queries for CQ 3.4 and CQ 4.4. A drawing must have an author; a checker and an approver are optional. CQ 4.4 is a closed-world check, and the same rule is a data-validation shape.
- **Open issue G12 added**: a missing person is two different facts (not found, not printed); decided in principle, vocabulary open.

### v0.7 (draft)

Changes from v0.6, made when the scale was split into a sheet-level and a layout-level property ([#162](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/162)). MAJOR in substance (attributes added); the number stays in the 0.x series because the document is still a draft:

- **`admeta:drawingScale` (on `DrawingSheet`) and `admeta:layoutScale` (on `Layout`) added** as sub-properties of `admeta:hasScale`, in the §2.2 attributes table, the FR 1 derived terms and the §6 traceability matrix. `drawingScale` is the scale of the sheet as a whole (usually in the title block); `layoutScale` is the scale in a layout's own caption.
- **`hasScale` is unchanged; CQ 1.3 and CQ-I 2 are about the sheet's scale and are answered with or without entailment**: with sub-property entailment a value asserted with `drawingScale` is also a `hasScale` value; without it, the sheet's scale is read with the property path `admeta:hasScale|admeta:drawingScale`. CQ 1.3 and CQ-I 2 are unchanged in substance; their text now states that they return only sheets with a sheet-level scale, so a sheet whose only scale is in its single layout's caption is not returned.
- **Where a scale is printed.** §2.2 gains a table of where a scale is printed and which property records it. `drawingScale` is the scale of the sheet as a whole (the title block is the usual place, and a general note outside any layout also counts, judged from context at extraction); `layoutScale` is the scale in a layout's own caption, "NTS" / "As shown" are recorded verbatim, and a layout that prints no scale gets none. A layout's scale is not copied to the sheet: a scale belongs to a drawing view, and a `drawingScale` taken from the only layout detected would stop being true once more layouts are detected.
- **CQ 1.4–1.7 added** (Group 1): the scale that applies to a layout, sheets with no scale, layouts whose scale cannot be determined, and layouts at a different scale from their sheet. `layoutScale` is now named by CQ 1.4, 1.6 and 1.7. A missing scale is a closed-world check, answered by a query and not by an OWL restriction. §5 gives the SPARQL for CQ 1.3–1.7, run without a reasoner.
- **`sheetSize` naming noted.** `sheetSize` keeps "sheet" because a sheet of paper has a size, while the printed fields say "drawing"; "drawing size" is recorded as a synonym (`skos:altLabel`) so that a second term is not added. No requirement changed.
- **Labelling.** `drawingIdentifier`, `drawingTitle` and `drawingScale` are marked `isComputerVisionLabel`, so annotation tooling can box each as a text field. No requirement changed.

### v0.6 (draft)

Changes from v0.5, made when the unused `owl:imports` of `aec_common_symbols` was removed from `aec_domain_common` and `aec_facade_domain` ([#134](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/134)). MINOR — suite-accuracy only, no UC-01 term changes:

- **§7 module hierarchy corrected.** `aec_common_symbols` and `aec_domain_common` each import `aec_drawing_metadata` only, and `aec_facade_domain` imports `aec_drawing_metadata` and `aec_domain_common`; the earlier diagram drew a single linear chain through `aec_common_symbols`, which was never the import graph.

### v0.5 (draft)

Changes from v0.4, made in [PR #76](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/76) when the `aec_geometry` module was added ([#90](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/90)). MINOR:

- **New foundational module `aec_geometry` added to the §7 module hierarchy** — a second foundational root
  (imports `aec_provenance`), which `aec_drawing_metadata` now imports.
- **`aec_geometry` row added to the §7 term-placement table:** the `Titleblock` region may carry a page
  `BoundingBox` (via `hasBoundingBox`) interpreted by a `CoordinateFrame` (owned by the sheet via
  `hasCoordinateFrame`). Title-block **fields are not individually localised** — only the title block itself
  carries a box.

### v0.4 (draft)

Changes from v0.3, made in [PR #76](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/76) when `aec_provenance` was added to the suite:

- **New design note in §2.1, "curated values vs extracted assertions."** UC-01's datatype properties on
  `DrawingSheet` remain the query surface for a *validated* value; a machine-extracted, not-yet-validated
  value now travels as an `adprov:FieldAssertion` carrying `capturedCaption`, `assertedBy`,
  `hasInferenceMeta` and `hasConfidence`, and is promoted via `adprov:mapsToFieldProperty`.
- **`aec_provenance` row added to the §7 term-placement table.**
- **§7 module hierarchy updated** — `aec_provenance` is a new foundational root above
  `aec_drawing_metadata`.
- **New open issue G11** — when a value is promoted from an assertion to a direct property, and whether the
  direct properties eventually deprecate
  ([#85](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/85)).

- **BREAKING — `admeta:isRevisionOf` removed.** [#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21) decided project-wide that ADIRO declares no
  named inverse properties and no `owl:inverseOf` axioms. Navigate from a revision to its sheet with the
  SPARQL inverse path `^admeta:hasRevision`. The §2.3 relations table, the FR 3 derived terms, the
  traceability matrix and the §7 module table are updated; no competency question changed, and no SPARQL
  validation query in this document used the removed property.

A relation was removed, so this is a **MAJOR** revision in substance; the number stays in the 0.x series
because the document is still a draft and v0.4 was never released.

### v0.3

Aligned with the existing ontology modules (`aec_drawing_metadata`, `aec_domain_common`) per [PR #15](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/15) review (@alelom):

- `Drawing` → `admeta:DrawingSheet`; `Layout` added as a first-class entity (G1).
- `dcommon:hasDiscipline` proposed to move from `LayoutContentType` to `Layout` (G5 — open issue).
- Reuse `dcommon:Discipline` class hierarchy; drop `disciplineCode` string property (G3).
- Reuse `admeta:LayoutContentType`; drop `DrawingType` / `hasDrawingType` / `typeLabel` (G4).
- Datatype properties (`drawingIdentifier`, `drawingTitle`, `hasScale`, `sheetSize`) attached directly to `DrawingSheet` — no intermediate entity (G2).
- New object properties wired into `admeta:contains` / `admeta:hasProperty` via `rdfs:subPropertyOf` (G6).
- SPARQL placeholder namespace replaced with real module prefixes (G8).
- Only `isRevisionOf` materialised as `owl:inverseOf`; other inverses deferred (G9). *(Reversed in v0.4 — no inverse properties are declared at all.)*
- Stray editing artifact on FR 4 removed.
- New §7 Module Alignment Summary added.

### v0.2 and earlier

Predate this changelog.

---

*End of ORSD — UC-01 v 0.3*
