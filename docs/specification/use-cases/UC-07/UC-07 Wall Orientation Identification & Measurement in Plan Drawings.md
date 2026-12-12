# UC-07: Wall Orientation Identification & Measurement in Plan Drawings

> **⚠️ Draft v0.2 — not yet aligned with the current ontology. This use case will be revised in a follow-up PR.**
>
> **Methodology:** LOT (Linked Open Terms) · **Use Case ID:** UC-07 · **Version:** 0.4 (draft) — see [§8 Version History](#8-version-history)

---

## 1. Use Case

|Field|Content|
|---|---|
|**ID**|UC-07|
|**Title**|Wall Orientation Identification & Measurement in Plan Drawings|
|**Statement**|As an engineer, I want to identify all walls that are facing north or east in a plan drawing and retrieve their dimensional measurements — both as measured on the drawing and as real-world dimensions.|
|**Primary Actor**|Engineer|
|**Goal**|Given a plan drawing, use its North Arrow (orientation datum) and scale (dimension datum) to determine each wall's real-world facing direction and real-world dimensions, filter by orientation criteria, and return results.|

---

## 2. Information Needs Analysis

### 2.1 Entities

|Entity|Rationale|
|---|---|
|Drawing|The carrier on which walls appear; already defined in UC-01. This use case adds orientation and scale properties to it.|
|BuildingElement|Generic superclass for building components depicted on a drawing.|
|Wall|Subclass of `BuildingElement`, carrying orientation and dimensional properties.|
|FacingDirection|Controlled vocabulary for the real-world outward-facing direction of a wall surface.|

> **Design note — Two datums: North Arrow and Scale**
> 
> All geometric information on a plan drawing must be calibrated through two datums before it becomes real-world semantics:
> 
> |Datum|On-drawing raw value|Transform|Real-world semantics|
> |---|---|---|---|
> |**North Arrow**|Wall angle on page|+ North Arrow rotation|Wall's real-world facing direction|
> |**Scale**|Wall line length on page|× scale ratio|Wall's real-world length|
> 
> Thus, `NorthArrow` is to direction what `Scale` is to dimension — they are two independent transformation axes from drawing coordinate space to real-world coordinate space.

> **Design note — Modelling the North Arrow**
> 
> The North Arrow is modelled as a datatype property `:northArrowAngle` on `Drawing` (`xsd:decimal`, in degrees, measured clockwise from page-up). For example: North Arrow pointing straight up → `0.0`; pointing upper-right at 45° → `45.0`. This is a drawing-level property, not belonging to any individual wall.
> 
> The North Arrow is not modelled as a separate entity because it carries no attributes of its own beyond a single angle value and has no relation network. A datatype property is sufficient to satisfy all current CQs.

> **Design note — Enhanced Scale representation**
> 
> UC-01 already defines `:hasScale` as `xsd:string` (e.g. `"1:50"`). This use case adds `:scaleRatio` (`xsd:decimal`), storing the numerical denominator of the scale (e.g. `50.0` for `1:50`). This allows SPARQL queries to perform multiplication directly: `realWorldLength = onDrawingLength × scaleRatio`. The string `:hasScale` is retained as a human-readable label.

> **Design note — FacingDirection: stored or derived?**
> 
> Strictly speaking, a wall's real-world facing direction is fully derivable from two raw values: `wallAngleOnDrawing` (wall's angle on the page) + `northArrowAngle` (the drawing's orientation datum) → real-world direction. This is perfectly parallel to "real-world length = on-drawing length × scale ratio."
> 
> However, **also storing the derived classification `FacingDirection` ** in the ontology remains justified: (1) the user's query language is "north-facing walls," not "walls with azimuth 350°–10°" — a controlled vocabulary directly matches query intent; (2) the eight-direction classification provides discretisation buckets for continuous angles, simplifying SPARQL; (3) storing derived values avoids trigonometric computation in every query.
> 
> This design therefore adopts a **dual-layer model**: raw geometric values (`wallAngleOnDrawing`) + derived semantic classification (`hasFacingDirection`). Both coexist without conflict.

### 2.2 Attributes

#### Drawing-level Properties

|Attribute|Entity|Expected Type|Notes|
|---|---|---|---|
|North Arrow angle|Drawing|xsd:decimal|Degrees clockwise from page-up to the North Arrow. 0 = north is straight up.|
|Scale ratio|Drawing|xsd:decimal|Numerical denominator of the scale, e.g. `1:50` → `50.0`.|

#### Element-level Properties

|Attribute|Entity|Expected Type|Notes|
|---|---|---|---|
|Element label|BuildingElement|xsd:string|Element identifier on the drawing, e.g. `"W-03"` |
|Wall length on drawing|Wall|xsd:decimal|Wall length as measured on the drawing (mm on paper)|
|Wall thickness on drawing|Wall|xsd:decimal|Wall thickness as measured on the drawing (mm on paper)|
|Wall real-world length|Wall|xsd:decimal|Real-world length (mm) = on-drawing length × scale ratio|
|Wall real-world thickness|Wall|xsd:decimal|Real-world thickness (mm) = on-drawing thickness × scale ratio|
|Wall angle on drawing|Wall|xsd:decimal|Angle of wall's outward normal on the page (degrees, clockwise from page-up)|
|Direction label|FacingDirection|xsd:string|e.g. `"North"`, `"East"`, `"NE"` |

> **Design note — Why store both on-drawing and real-world values**
> 
> On-drawing values are the direct output of the CV pipeline (detected line lengths, angles) — they are traceable raw data. Real-world values are the semantic data engineers care about. They are linked through scale and North Arrow. Benefits of storing both layers: (1) traceability — the provenance of real-world values can be verified; (2) if the scale is corrected, real-world values can be recomputed without re-running CV; (3) on-drawing values from different drawings are not directly comparable (different scales), but real-world values are.

### 2.3 Relations

|Relation|Domain|Range|Notes|
|---|---|---|---|
|depicts element|Drawing|BuildingElement|The drawing depicts this building element|
|is depicted on|BuildingElement|Drawing|Inverse of `depictsElement` |
|has facing direction|Wall|FacingDirection|Real-world outward-facing direction (derived from wallAngleOnDrawing + northArrowAngle)|

---

## 3. Functional Requirements

**Obligation levels:** MUST = mandatory for current scope; SHOULD = important but deferrable; MAY = optional extension.

---

**FR 1 — Drawing Orientation Datum (North Arrow)**

> The ontology MUST represent the North Arrow angle of a plan drawing, such that directional information on the drawing can be transformed into real-world orientation.

- Source: UC-07
- Derived terms: `:northArrowAngle`

---

**FR 2 — Numeric Scale Representation**

> The ontology MUST represent the numerical ratio of a drawing's scale (in addition to the string representation already defined in UC-01), such that on-drawing measurements can be converted to real-world dimensions via multiplication.

- Source: UC-07
- Derived terms: `:scaleRatio`

---

**FR 3 — Wall as a First-Class Entity**

> The ontology MUST represent walls as distinct entities (as a subclass of `BuildingElement`), each carrying a label, such that walls can be retrieved at the drawing level.

- Source: UC-07
- Derived terms: `:BuildingElement`, `:Wall`, `:elementLabel`

---

**FR 4 — Drawing–Element Association**

> The ontology MUST represent the relationship between a drawing and the building elements depicted on it, such that all elements on a given drawing can be retrieved.

- Source: UC-07
- Derived terms: `:depictsElement`, `:isDepictedOnDrawing`

---

**FR 5 — Dual-Layer Dimensional Representation**

> The ontology MUST represent both the on-drawing measurements (length, thickness) and the real-world dimensions (length, thickness) of each wall, such that both layers of dimensional information can be queried and the real-world dimensions can be verified against the scale.

- Source: UC-07
- Derived terms: `:wallLengthOnDrawing`, `:wallThicknessOnDrawing`, `:wallLengthRealWorld`, `:wallThicknessRealWorld`

---

**FR 6 — Wall Facing Direction Classification**

> The ontology MUST represent the real-world facing direction of each wall using a controlled vocabulary (North, NE, East, SE, South, SW, West, NW), such that walls can be filtered by orientation criteria.

- Source: UC-07
- Derived terms: `:FacingDirection`, `:hasFacingDirection`, `:directionLabel`

---

**FR 7 — Wall On-Drawing Angle**

> The ontology SHOULD represent the on-drawing normal angle of each wall (raw geometric data), such that the derivation of real-world facing direction can be traced and verified (on-drawing angle + North Arrow angle → real-world bearing).

- Source: UC-07
- Obligation: SHOULD
- Derived terms: `:wallAngleOnDrawing`

---

**FR 8 — Multi-Orientation Filtering**

> The ontology MUST support filtering walls by one or more facing direction values (e.g. "north or east"), such that engineers can retrieve all walls matching compound orientation criteria in a single query.

- Source: UC-07
- Note: No new terms; implemented via SPARQL `VALUES` clause.

---

**FR 9 — Plan Drawing Type Filtering**

> The ontology MUST support restricting wall queries to a specific drawing type (e.g. "Plan").

- Source: UC-07
- Note: Satisfied by reusing `:hasDrawingType` from UC-01.

---

**FR 10 — Wall Dimension Aggregation**

> The ontology SHOULD support dimensional aggregation over walls matching given criteria (e.g. computing total real-world length), such that engineers can obtain summary information like "total real-world length of all north-facing walls."

- Source: UC-07
- Obligation: SHOULD
- Note: Implemented via SPARQL `SUM` on `:wallLengthRealWorld`.

---

## 4. Competency Questions

Every group names, in its last column, the CQ of the [Suite ORSD](../../ORSD_v1.8.md) that each question answers for UC-07 ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86)): "(in part)" when the question answers only part of it, and "—" when it answers none. The questions on the facing direction of walls answer CQ 1.3 (orientation attributes of walls), CQ 2.3 answers CQ 1.2 (the origin drawing of a wall), and the scale ratio, read from the title block's scale, answers CQ 1.1 in part. The questions on wall lengths alone answer no Suite ORSD CQ. *(Amended in [v0.4](#8-version-history).)*

### CQ Group 1 — Drawing Datums (validates FR 1, FR 2)

|ID|Competency Question|Suite ORSD CQ|
|---|---|---|
|CQ 1.1|What is the North Arrow angle of drawing "PL-001"?|—|
|CQ 1.2|What is the scale ratio of drawing "PL-001"?|CQ 1.1 (in part)|
|CQ 1.3|Which Plan drawings in project "X" have a non-zero North Arrow angle (i.e. north is not straight up)?|—|

---

### CQ Group 2 — Wall Discovery (validates FR 3, FR 4)

|ID|Competency Question|Suite ORSD CQ|
|---|---|---|
|CQ 2.1|What walls are depicted on drawing "PL-001"?|—|
|CQ 2.2|How many walls are depicted on drawing "PL-001"?|—|
|CQ 2.3|On which drawings does wall "W-03" appear?|CQ 1.2|

---

### CQ Group 3 — Orientation Filtering (validates FR 6, FR 7, FR 8)

|ID|Competency Question|Suite ORSD CQ|
|---|---|---|
|CQ 3.1|What north-facing walls are on drawing "PL-001"?|CQ 1.3 (in part)|
|CQ 3.2|What walls on drawing "PL-001" face north or east?|CQ 1.3 (in part)|
|CQ 3.3|What is the real-world facing direction of wall "W-03"? What is its on-drawing angle?|CQ 1.3|

---

### CQ Group 4 — Dual-Layer Dimensional Query (validates FR 5)

|ID|Competency Question|Suite ORSD CQ|
|---|---|---|
|CQ 4.1|What are the on-drawing length and real-world length of wall "W-03" on drawing "PL-001"?|—|
|CQ 4.2|Which walls on drawing "PL-001" have a real-world length exceeding 3000 mm?|—|
|CQ 4.3|Does the real-world length of wall "W-03" equal its on-drawing length multiplied by the drawing's scale ratio?|—|

---

### CQ Group 5 — Dimensional Aggregation (validates FR 10)

|ID|Competency Question|Suite ORSD CQ|
|---|---|---|
|CQ 5.1|What is the total real-world length of all north-facing walls on drawing "PL-001"?|CQ 1.3 (in part)|
|CQ 5.2|What is the total real-world wall length per facing direction for north- and east-facing walls on drawing "PL-001"?|CQ 1.3 (in part)|

---

### CQ Group I — Integration / Multi-field Queries

|ID|Competency Question|FRs exercised|Suite ORSD CQ|
|---|---|---|---|
|CQ-I 1|What are all north- or east-facing walls and their real-world dimensions on Structural Plan drawings in project "X"?|FR 3, FR 4, FR 5, FR 6, FR 8, FR 9, UC-01/FR 2, UC-01/FR 5, UC-01/FR 6|CQ 1.3 (in part)|
|CQ-I 2|In project "X", what is the total real-world wall length grouped by facing direction?|FR 5, FR 6, FR 10, UC-01/FR 2|CQ 1.3 (in part)|
|CQ-I 3|Verification query: does the on-drawing angle of wall "W-03" on drawing "PL-001" plus the North Arrow angle fall within the angular range of its labelled facing direction?|FR 1, FR 6, FR 7|CQ 1.3 (in part)|

---

## 5. SPARQL Validation

**CQ 3.2:** _What walls on drawing "PL-001" face north or east?_

```sparql
PREFIX : <https://example.org/aec-ontology#>

SELECT ?wall ?label ?dirLabel ?lengthRW ?thicknessRW
WHERE {
  :PL001  :depictsElement      ?wall ;
          :northArrowAngle     ?northAngle ;
          :scaleRatio          ?scaleRatio .

  ?wall   a                    :Wall ;
          :elementLabel        ?label ;
          :wallLengthRealWorld ?lengthRW ;
          :wallThicknessRealWorld ?thicknessRW ;
          :hasFacingDirection  ?dir .

  ?dir    :directionLabel      ?dirLabel .

  VALUES ?dirLabel { "North" "East" }
}
```

---

**CQ 4.3:** _Does the real-world length of wall "W-03" equal its on-drawing length multiplied by the scale ratio?_

```sparql
PREFIX : <https://example.org/aec-ontology#>

SELECT ?wall ?onDrawingLen ?scaleRatio ?realWorldLen
       ((?onDrawingLen * ?scaleRatio) AS ?computed)
       (ABS(?realWorldLen - ?onDrawingLen * ?scaleRatio) AS ?delta)
WHERE {
  ?drawing  :depictsElement        ?wall ;
            :scaleRatio            ?scaleRatio .

  ?wall     :elementLabel          "W-03" ;
            :wallLengthOnDrawing   ?onDrawingLen ;
            :wallLengthRealWorld   ?realWorldLen .
}
```

This query demonstrates the traceability of the dual-layer model: on-drawing value × scale ratio = real-world value, and any discrepancy (`?delta`) can be detected.

---

**CQ-I 1:** _North- or east-facing walls on Structural Plan drawings in project "X"_

```sparql
PREFIX : <https://example.org/aec-ontology#>

SELECT ?drawing ?drawingNumber ?wall ?label ?dirLabel
       ?lengthRW ?thicknessRW ?northAngle
WHERE {
  ?drawing  :belongsToProject      :ProjectX ;
            :hasDiscipline         ?disc ;
            :hasDrawingType        ?dtype ;
            :depictsElement        ?wall ;
            :drawingNumber         ?drawingNumber ;
            :northArrowAngle       ?northAngle .

  ?disc     :disciplineCode        "Structural" .
  ?dtype    :typeLabel             "Plan" .

  ?wall     a                      :Wall ;
            :elementLabel          ?label ;
            :wallLengthRealWorld   ?lengthRW ;
            :wallThicknessRealWorld ?thicknessRW ;
            :hasFacingDirection    ?dir .

  ?dir      :directionLabel        ?dirLabel .

  VALUES ?dirLabel { "North" "East" }
}
ORDER BY ?drawingNumber ?label
```

---

## 6. Traceability Matrix

|OWL Term|CQ(s)|FR(s)|UC|
|---|---|---|---|
|`:northArrowAngle`|CQ 1.1, CQ 1.3, CQ-I 3|FR 1|UC-07|
|`:scaleRatio`|CQ 1.2, CQ 4.1, CQ 4.3|FR 2|UC-07|
|`:BuildingElement`|CQ 2.x|FR 3, FR 4|UC-07|
|`:Wall`|CQ 2.x, CQ 3.x, CQ 4.x, CQ 5.x, CQ-I x|FR 3, FR 4, FR 5, FR 6|UC-07|
|`:FacingDirection`|CQ 3.x, CQ 5.x, CQ-I x|FR 6|UC-07|
|`:depictsElement`|CQ 2.x, CQ 3.x, CQ 4.x, CQ 5.x, CQ-I x|FR 4|UC-07|
|`:isDepictedOnDrawing`|CQ 2.3|FR 4|UC-07|
|`:hasFacingDirection`|CQ 3.x, CQ 5.x, CQ-I x|FR 6, FR 8|UC-07|
|`:elementLabel`|CQ 2.3, CQ 3.3, CQ 4.1|FR 3|UC-07|
|`:wallLengthOnDrawing`|CQ 4.1, CQ 4.3|FR 5|UC-07|
|`:wallThicknessOnDrawing`|CQ 4.1|FR 5|UC-07|
|`:wallLengthRealWorld`|CQ 4.1, CQ 4.2, CQ 4.3, CQ 5.x, CQ-I 1, CQ-I 2|FR 5, FR 10|UC-07|
|`:wallThicknessRealWorld`|CQ 4.1, CQ-I 1|FR 5|UC-07|
|`:wallAngleOnDrawing`|CQ 3.3, CQ-I 3|FR 7|UC-07|
|`:directionLabel`|CQ 3.x, CQ 5.2, CQ-I 2|FR 6|UC-07|

---

## 7. Future Extension Notes

### 7.1 Cross-Drawing Element Identity Resolution

Each `Wall` instance is currently bound to one drawing. A future `owl:SymmetricProperty` `:sameElementAs` could link the same physical wall across drawings.

### 7.2 Precise Azimuth

The current design uses eight directions plus optional `wallAngleOnDrawing`. A future `:realWorldAzimuth` (`xsd:decimal`, 0–360°) could store the computed precise bearing directly.

### 7.3 Other Building Element Types

The `BuildingElement` superclass provides an extension point for `:Column`, `:Beam`, `:Slab`, `:Door`, `:Window` and other subclasses in future use cases.

### 7.4 Measurement Ontology Integration

Currently uses `xsd:decimal` (mm by convention). A future extension may integrate QUDT / OM for multi-unit support and unit-conversion reasoning.

### 7.5 Partial, Clipped and Incompletely Detected Dimensions

ADIRO is intended for historical drawings as well as modern ones, and a scanned historical sheet is routinely **cut at the sheet edge, torn, faded or partially legible**. A dimension read off such a sheet may be missing a terminator, its text, or the line itself. The same is true of any modern drawing where the detector simply did not find every part.

This constrains how a dimension may be modelled. It is tempting to reuse a published composite definition such as `dano:Dimension`, which asserts exact qualified cardinalities: `=1 contains.DimensionLine`, `=2 contains.Terminator`, `=1 contains.TextElement`. Under OWL's open-world assumption those axioms do not reject an incomplete dimension - they **infer the missing parts into existence**. A reasoner asked afterwards which dimensions are incomplete would answer "none", because it has already supplied what the detector never saw.

That is the wrong behaviour for this use case, whose CQ Groups 4 and 5 aggregate measured lengths and would silently include dimensions whose measurement was never actually read.

**Potential implementation when this use case is picked up:**

- Model a dimension's parts with **`min 0`** cardinality, or none at all, so that absence is recorded rather than repaired.
- Keep well-formedness (*"a complete dimension has exactly two terminators"*) as a **SHACL shape** evaluated over a finished extraction under closed-world semantics, not as an OWL axiom over detections. Completeness is a validation question, not an entailment.
- Consider an explicit completeness or legibility flag on the extracted dimension, so that a partially-read dimension can be excluded from aggregation by query rather than by inference.
- Mint ADIRO's own terms rather than reusing `dano:` IRIs, so that these cardinality choices are ADIRO's to make. See [#79](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/79) and the [DAnO comparison](../../design-decisions/dano-comparison.md).

This generalises beyond dimensions: **ADIRO individuals are detections, not idealised drawing constructs**, and structural axioms that are true of a well-formed drawing can be false of what was actually found on a damaged one.

---

## 8. Version History

### v0.4 (current — draft)

Changes from v0.3, made when every competency question was given the Suite ORSD CQ it answers ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86)). MINOR: a column and a sentence; no entity, attribute, relation or competency question changes what it means.

- **A Suite ORSD CQ column on every CQ group of §4**, Group I included, as UC-01 and UC-03 have: each question names the CQ of the Suite ORSD it answers, "(in part)" when it answers only part of it, or "—". CQ 3.3 (a wall's facing direction and its angle on the drawing) answers CQ 1.3, and CQ 3.1, 3.2, 5.1, 5.2 and CQ-I 1–3, which filter or total walls by facing direction, answer it in part; CQ 2.3 (on which drawings a wall appears) answers CQ 1.2; CQ 1.2 (the scale ratio) answers CQ 1.1 in part. The North Arrow and the wall lengths alone answer none.
- **A sentence at the head of §4** says what the column is.

### v0.3 (draft)

Changes from v0.2, made in [PR #76](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/76):

- **New §7.5, "Partial, Clipped and Incompletely Detected Dimensions."** ADIRO targets historical drawings,
  which are routinely cut at the sheet edge, torn or partially legible, so a detected dimension may be missing
  a terminator, its text, or the line itself. Records why a published composite definition with exact
  cardinalities (such as `dano:Dimension`) must not be reused as-is — under the open-world assumption it
  **infers the missing parts into existence**, which would make CQ Groups 4 and 5 aggregate measurements that
  were never read — and what to do instead (`min 0` cardinality, well-formedness as a SHACL shape over a
  finished extraction, a completeness flag).
  Tracked in [#84](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/84).

Documentation only; no entity, attribute, relation or competency question changed. MINOR revision.

### v0.2 (draft)

Changes from v0.1:

- Introduced North Arrow as a drawing-level orientation datum.
- Introduced a numeric scale ratio.
- Distinguished on-drawing measurements from real-world dimensions.
- Repositioned `FacingDirection` from a primary assertion to a classification derivable from geometric data.

### v0.1

Predates this changelog.

---

_End of ORSD — UC-07 v 0.2_