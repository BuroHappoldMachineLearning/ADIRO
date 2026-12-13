# UC-03: Reference Symbol Cross-Drawing Linking

> **Methodology:** LOT (Linked Open Terms) · **Use Case ID:** UC-03 · **Version:** 0.21 (semantic extension in the ontology; geometry and navigation cases deferred — see [§8](#8-open-issues-pending-team-discussion) for deferred items, [§10](#10-version-history) for changelog)

---

## 1. Use Case

| Field             | Content                                                                                                                                                                                                                                              |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **ID**            | UC-03                                                                                                                                                                                                                                                |
| **Title**         | Reference Symbol Cross-drawing Linking                                                                                                                                                                                                                 |
| **Statement**     | As a designer, I want to discover accepted connections between drawings through graphical reference symbols and evidenced inline or standalone drawing references, so that I can trace how a building element is documented across drawings and drawing sets in both directions. |
| **Primary Actor** | Designer                                                                                                                                                                                                                                             |
| **Supporting Actor** | Reviewer, who accepts, corrects or rejects the targets a linking step proposes, and works through what the steps left open. *(Added in [v0.18](#10-version-history).)* |
| **Goal**          | Given a drawing or Layout, retrieve accepted target Layouts reached through graphical markers and accepted drawing/layout targets reached through evidenced textual references; keep outgoing and incoming source relationships queryable. For every target, show which printed number it came from and who accepted it, and list what is left for review. *(Amended in [v0.18](#10-version-history).)* |

> **Terminology note:** A `DrawingSheet` and its `Layout` are target identities, while a `DrawingIdentifierMention` is one occurrence of source text. Graphical symbols normally reference a specific Layout, such as view 2 on ST-201. An evidenced standalone drawing-number reference may denote a DrawingSheet without claiming a Layout target or an emitted PDF link. *(Amended in [v0.6](#10-version-history).)*

---

## 2. Information Needs Analysis

### 2.1 Entities

| Entity                   | Module                 | Action | Rationale                                                                                                                              |
| ------------------------ | ---------------------- | ------ | -------------------------------------------------------------------------------------------------------------------------------------- |
| `DrawingSheet`           | `adiro_drawing_metadata` | REUSE  | Parent container of the Layouts being linked. Carries `drawingIdentifier`. UC-01 owns this.                                                |
| `Layout`                 | `adiro_drawing_metadata` | REUSE  | The source/target view for a graphical symbol and an accepted target for an inline reference. Carries `layoutIdentifier`. |
| `LayoutContentType`      | `adiro_drawing_metadata` | REUSE  | Plan / Section / Detail / Elevation / Table / Perspective. UC-03 can derive a ReferenceSymbol's type when its target Layout is accepted. |
| `ReferenceSymbol`        | `adiro_drawing_symbology`   | NEW   | A graphical linking entity drawn on a source Layout and pointing to an accepted target Layout. |
| `ReferenceExpression` | `adiro_drawing_symbology` | NEW | Common type for a complete graphical, inline or standalone reference; no extra wrapper individual is required. |
| `DrawingIdentifierMention` / `LayoutIdentifierMention` | `adiro_drawing_symbology` | NEW | Distinct, evidenced occurrences of source number text, separate from target identities. |
| `InlineLayoutDrawingReference` | `adiro_drawing_symbology` | NEW | One complete inline expression, possibly with several layout-number components and accepted target Layouts. |
| `StandaloneDrawingReference` | `adiro_drawing_symbology` | NEW | One occurrence typed as both `DrawingIdentifierMention` and `ReferenceExpression`. |
| `ReferencedDrawingField`, `ReferencedLayoutField`, `ReferenceIdentifiersField` | `adiro_drawing_symbology` | NEW | The assertion kinds of a reference: the drawing and the layout a printed number was linked to (FR 9), and, when its numbers could not be read, the reference as a whole (FR 11). *(Added in [v0.20](#10-version-history).)* |
| `DetectedType` | `adiro_provenance` | NEW | The assertion kind of a detection's type: a detected reference symbol or drawing number is typed by promotion once this assertion is accepted (design note below). *(Added in [v0.20](#10-version-history).)* |
| `LayoutFieldScheme` | `adiro_drawing_metadata` | NEW | The field kinds of a layout's caption, by which its number, title and scale are read (FR 10). *(Added in [v0.20](#10-version-history).)* |
| `Assertion`, `InferenceMeta`, `TextReading`, `InferredEntity` | `adiro_provenance` | REUSE | The record layer that FR 9–11 ask about: what a step read, matched or detected, in which run, and how it was reviewed. UC-01 owns these (UC-01/FR 9–11); the [provenance profile](design-notes/uc03-provenance-profile.md) says how UC-03 uses them. *(Added in [v0.18](#10-version-history).)* |
| `BoundingBox`, `CoordinateFrame` | `adiro_geometry` | REUSE | Where a detected reference or printed number is on its page. *(Added in [v0.18](#10-version-history).)* |

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

> **Design note — a detection and its type.** A step that detects a reference symbol or a printed drawing number writes the detected individual, linked to its box by `adgeom:hasBoundingBox`, and an assertion of kind `adprov:DetectedType` about it, whose value is the class. Before that assertion is accepted, the individual is only an `adprov:InferredEntity`; the promotion query writes `a adsym:ReferenceSymbol` (or `a adsym:DrawingIdentifierMention`) once it is `Accepted`, automatically at the confidence gate or by a person. The box itself is never typed with the detected class. A detection whose type assertion is rejected, by the reading step or by a person, is never typed, so a query for reference symbols needs no filter. A later step that reads detected types, such as reading the numbers of a symbol, reads the type assertions that are `Accepted` or `Pending`, as it does for values. Decided in [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348); the [provenance profile](design-notes/uc03-provenance-profile.md#a-detection-later-found-wrong) gives the details. *(Added in [v0.18](#10-version-history).)*

> **Design note — graphical symbols and text.** `adsym:ReferenceSymbol` is the established class for graphical cross-drawing markers. `adsym:ReferenceExpression` now groups it with inline and standalone textual forms for source-reference queries. A graphical marker is still a `admeta:DrawingElement`; its accepted `adsym:referencesLayout` target remains Layout-level. *(Amended in [v0.6](#10-version-history) and [v0.10](#10-version-history).)*

> **Design note — Layout-level mounting.** v0.1 had ReferenceSymbol link `Drawing → Drawing`. v0.2 links `Layout → Layout`: a marker like "2/ST-201" specifies view 2 on drawing ST-201, a specific Layout. Layout-level mounting also keeps ReferenceSymbol architecturally consistent with `Dimension`, `Grid`, and other `DrawingElement` subclasses, which are all contained by Layout, not Drawing.

> **Design note — resolved identity and source evidence.** `ReferenceSymbol` still has no raw-text datatype property. Its accepted target can supply a display label, but that derived label does not replace the text actually printed on the source. The printed text of each number is a `TextReading` of its mention, and the decisions of each step are assertions on the record layer (FR 9–11); whether a direct raw-text term belongs on the symbol remains open in [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20). Separate source occurrences retain separate RDF identities even when they display the same number. *(Amended in [v0.6](#10-version-history) and [v0.18](#10-version-history).)*

> **Design note — localisation.** Source occurrences need immutable PDF/page/text evidence. An independently accepted drawing resolution may be retained for an unlocalisable reconstructed block, but precise localisation remains required for a clickable link; no bounding box is fabricated. The shared `adiro_geometry` module supplies `BoundingBox` and `CoordinateFrame`; UC-03 geometry roles and output navigation regions are tracked in [#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93). The semantic classes here do not invent a `LayoutRegion` or require a geometry by OWL cardinality. *(Amended in [v0.6](#10-version-history).)*

### 2.2 Attributes — Datatype Properties

| Attribute       | Entity            | Module                 | Action | Expected Type | Notes                                                                                              |
| --------------- | ----------------- | ---------------------- | ------ | ------------- | -------------------------------------------------------------------------------------------------- |
| `drawingIdentifier` | `DrawingSheet`    | `adiro_drawing_metadata` | REUSE  | `xsd:string`  | Owned by UC-01 v0.3.                                                                                |
| `layoutIdentifier`  | `Layout`          | `adiro_drawing_metadata` | REUSE | `xsd:string` | The number assigned to a Layout in its title strip (e.g. the "2" in "SECTION 2 — SCALE 1:50"); interpreted in the context of its parent DrawingSheet. |

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

`layoutIdentifier` already exists in `adiro_drawing_metadata`; UC-03 reuses it to distinguish Layouts within a target DrawingSheet.

**ReferenceSymbol currently has no datatype properties.** Direct storage of source text remains under discussion in [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20); the target-derived display label is not a substitute for original evidence.

The new mention classes likewise add no raw-text datatype property. The text read for a mention is an
`adprov:TextReading` of it (UC-01/FR 11); character spans and the answers of each model remain in source evidence.
Candidate targets are assertions on the record layer (FR 9), and a target edge is promoted only once its assertion
is accepted. *(Amended in [v0.18](#10-version-history).)*

### 2.3 Relations — Object Properties

| Relation              | Domain            | Range             | Module                 | Action | `subPropertyOf`         |
| --------------------- | ----------------- | ----------------- | ---------------------- | ------ | ----------------------- |
| `hasLayout`            | `DrawingSheet`    | `Layout`          | `adiro_drawing_metadata` | REUSE  | `admeta:contains`     |
| `hasReferenceSymbol`  | `Layout`          | `ReferenceSymbol` | `adiro_drawing_symbology`   | NEW    | `admeta:contains`     |
| `referencesLayout`    | `ReferenceExpression` | `Layout`          | `adiro_drawing_symbology`   | NEW    | (top-level)             |
| `denotesDrawingSheet` | `DrawingIdentifierMention` | `DrawingSheet` | `adiro_drawing_symbology` | NEW | (top-level) |
| `inlineReferencesLayout` (deprecated) | `InlineLayoutDrawingReference` | `Layout` | `adiro_drawing_symbology` | NEW | `adsym:referencesLayout` |

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

> **Design note — inverse properties.** ADIRO declares **no** named inverse properties and no `owl:inverseOf` axioms. Only the forward direction of each pair is modelled: `hasReferenceSymbol` (Layout → ReferenceSymbol, ⊂ `admeta:contains`) and `referencesLayout` (ReferenceExpression → Layout). Reverse navigation uses the SPARQL inverse path, e.g. `?sym ^adsym:hasReferenceSymbol ?layout`, or simply reads the forward triple in the other direction. Decided project-wide in [#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21). *(Changed in [v0.3](#10-version-history).)*

`adsym:referencesLayout` states the accepted target Layout of every reference expression, a graphical marker or an
inline reference; `adsym:inlineReferencesLayout`, which stated it for an inline reference only, is deprecated into it
and is its sub-property, so data written with it is read as `referencesLayout`. *(Amended in [v0.14](#10-version-history).)*
`adsym:denotesDrawingSheet` resolves a text occurrence's drawing identity without introducing the general
`referencesSheet` relation deferred in [#38](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/38).
See the [semantic design note](design-notes/uc03-semantic-references.md) for the model boundaries.

---

## 3. Functional Requirements

**Obligation levels:** MUST = mandatory for current scope; SHOULD = important but deferrable; MAY = optional extension.

---

**FR 1 — Reference Symbol as a First-Class Entity**

> The ontology MUST represent Reference Symbols as distinct entities, each a subclass of `adsym:ReferenceExpression` and therefore `admeta:DrawingElement`, such that an accepted linking relationship between Layouts is expressed through an intermediate node rather than a direct property between two Layouts (or two Sheets).

- Source: UC-03
- Derived terms: existing `adsym:ReferenceSymbol` (its additional superclass is part of FR 7)
- Note: ReferenceSymbol carries no datatype properties. Its accepted target and display label are queryable from relational links; the actual printed text and extraction decisions stay in source evidence.

---

**FR 2 — Source Layout Association**

> The ontology MUST represent the relationship between a Reference Symbol and the Layout on which it is drawn, such that all reference symbols present on a given Layout (and, transitively, on a given DrawingSheet) can be retrieved.

- Source: UC-03
- Derived terms: `adsym:hasReferenceSymbol` (NEW; ⊂ `admeta:contains`)

---

**FR 3 — Target Layout Association**

> The ontology MUST represent the relationship between a Reference Symbol and the Layout it references, such that the target Layout (and, transitively, the target Drawing) can be identified from any given Reference Symbol.

- Source: UC-03
- Derived terms: `adsym:referencesLayout` (NEW)
- The same property states the accepted targets of an inline reference (FR 8). *(Amended in [v0.14](#10-version-history).)*

---

**FR 4 — Bidirectional Navigation**

> The ontology MUST support navigation in both directions: from a source Layout/Drawing to all Layouts it references through its symbols, and from a referenced Layout/Drawing back to all source Layouts/Sheets that contain a symbol pointing to it.

- Source: UC-03
- Derived terms: none — reverse navigation uses SPARQL inverse paths rather than declared inverse properties ([#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21))

---

**FR 5 — Composite-Label Resolution**

> The ontology MUST support resolving a composite marker label of the form `"<symbol number>/<sheet number>"` (e.g. `"2/ST-201"`) to a specific target Layout, given the existence of `admeta:layoutIdentifier` (per UC-01 v0.4) and `admeta:drawingIdentifier` (per UC-01 v0.3).

- Source: UC-03
- Derived terms: none new — uses existing identity fields
- Note: The composite label itself is not stored. Resolution is performed at query time: parse the label, look up the DrawingSheet by `drawingIdentifier`, then locate the Layout within it by `layoutIdentifier`.

---

**FR 6 — Cross-Package Linking** — MAY

> The ontology MAY support linking across drawing packages, such that a reference symbol on a Layout in one package can reference a Layout that belongs to a different package.

- Source: UC-03
- Obligation: MAY — optional extension
- Note: `DrawingPackage` is already a first-class entity in UC-01 v0.3 (FR 8), and `DrawingSheet` carries `belongsToPackage`. This FR is therefore **passively satisfied**: `adsym:referencesLayout` has no same-package restriction. No additional modelling is required. Cross-package navigation is available via the existing traversal `ReferenceSymbol → referencesLayout → Layout ← contains ← DrawingSheet → belongsToPackage → DrawingPackage`.

---

**FR 7 — Source Reference Occurrences** — MUST

> The ontology MUST distinguish each evidenced drawing/layout-number text occurrence from its target identity,
> group graphical, inline and standalone complete references for queries, and avoid creating a duplicate
> wrapper for a standalone drawing-number reference.

- Source: UC-03 reference extraction and cross-drawing linking ([#95](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/95))
- Derived terms: `adsym:ReferenceExpression`, `DrawingIdentifierMention`, `LayoutIdentifierMention`,
  `InlineLayoutDrawingReference`, `StandaloneDrawingReference`
- Export condition: a semantic Mention has source-text and immutable PDF/page evidence. An unlocalisable
  reconstructed block may retain an independently accepted Drawing resolution with explicit source status
  and no navigation link. Unresolved target candidates are pending assertions on the record layer (FR 9, FR 11); OWL subclassing
  does not itself verify these application-profile conditions. *(Amended in [v0.18](#10-version-history).)*

---

**FR 8 — Accepted Textual Targets** — MUST

> The ontology MUST relate a resolved drawing-number occurrence to its accepted DrawingSheet and an inline
> expression to its accepted Layout targets, while allowing unresolved members to have no target edge.

- Source: UC-03 source-to-target traceability ([#95](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/95))
- Derived terms: `adsym:denotesDrawingSheet`, `adsym:referencesLayout` *(Amended in [v0.14](#10-version-history).)*
- The query layer holds the accepted target set. Which printed number gave which target is on the record layer:
  one assertion per number, whose `hasSource` is the number (FR 9, CQ 6.1). *(Amended in [v0.18](#10-version-history).)*
  This does not add the graphical whole-sheet relation deferred in
  [#38](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/38) or claim that a PDF hyperlink was emitted.
- **Deferred: bare layout-identifier reference.** A layout identifier that is a complete reference by itself (for example a same-drawing "see detail 3") is a `LayoutIdentifierMention` but not yet a `ReferenceExpression`, so it has no class. A dedicated reference class for it, the layout counterpart of `StandaloneDrawingReference`, is deferred together with [#38](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/38) and [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20).
- **Bare drawing number: no target.** A drawing number printed on its own drawing without being part of a reference (an echo of the title block, a note that names the drawing itself) stays a `DrawingIdentifierMention` with no `denotesDrawingSheet`; "same page" is read from the drawing and its `FilePage`, never from the printed string. The rules of this profile are in the [semantic-references design note](design-notes/uc03-semantic-references.md#same-page-references-and-bare-drawing-numbers), and `data-validation/uc03-bare-mentions.shacl.ttl` warns when such a mention has a target ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)). *(Added in [v0.15](#10-version-history).)*

---

UC-03 does not restate how a reference was found and read. UC-01/FR 9–11 state what the graph says about the file and
page, the run and step, and the text read, for any region a step detected; CQ Group 5 validates them for a reference.
FR 9–11 below state only what is new in UC-03: linking a printed number to its target, reading the layouts of the
index it is linked against, and the review work that linking leaves ([Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349)).
The [provenance profile](design-notes/uc03-provenance-profile.md) says how each step is recorded. *(Added in [v0.18](#10-version-history).)*

---

**FR 9 — How a Target Was Linked and Reviewed** — MUST *(Added in [v0.18](#10-version-history).)*

> The ontology MUST record, for each printed drawing or layout number of a reference, the step that found it, the
> step that linked it, the target it was linked to or that none was found, the version of the drawing-set index it
> was linked against, and whether and by whom (a person, or a rule with its version) the target was accepted,
> corrected or rejected, such that every target edge can be traced to the printed number it came from and to the
> review that accepted it, and the targets affected by a change of the index can be found.

- Source: UC-03 (a target edge is a claim: a reviewer must see which printed number gave it, and link it again when the index changes)
- Derived terms: the step kind `adprov:EntityLinking`, the widened `adprov:RegionDetection` with `adprov:looksFor`, the
  assertion kinds `adsym:ReferencedDrawingField` and `adsym:ReferencedLayoutField`, and `prov:wasRevisionOf` between
  versions of the index; reused: `adprov:Assertion`, `assertedAbout`, `hasSource`, `hasValueEntity`, `hasAcceptance`,
  `acceptedBy`, `acceptedUnder`, `supersedes`, `prov:used`, and the promotion query of UC-01
- One assertion per printed number, `hasSource` the number; a unique match is accepted under the linker's rule, several
  candidates are one pending assertion each, and none is the outcome `NotFound` (profile, conventions 2 and 4).

---

**FR 10 — How a Layout of the Index Was Read** — MUST *(Added in [v0.18](#10-version-history).)*

> The ontology MUST record how the number, title and scale of each layout in the drawing-set index were read: by
> which step of which run, and whether and by whom they were accepted, such that a target layout can be traced to the
> reading that put it in the index.

- Source: UC-03 (a target is only as good as the index entry it was matched against)
- Derived terms: `admeta:LayoutFieldScheme` and its three field kinds (`LayoutNumberField`, `LayoutTitleField`,
  `LayoutScaleField`, [#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)), promoted to `admeta:layoutIdentifier`, `layoutTitle` and `layoutScale`;
  reused: the UC-01 terms of FR 10 *(Amended in [v0.19](#10-version-history).)*

---

**FR 11 — What Is Left for Review** — MUST *(Added in [v0.18](#10-version-history).)*

> The ontology MUST record, in the graph, every reference an automatic step could not settle: a printed number with no
> target, with several candidates, or not looked up because a number it depends on has no accepted target; a reference
> whose numbers could not be read; and a detection whose type was rejected or waits for review; and it MUST tell apart
> what a rule accepted from what waits for a person, such that the open review work of a drawing set can be listed by
> query.

- Source: UC-03 (the steps abstain rather than guess; what they leave open must be found)
- Derived terms: the outcomes `adprov:Inconclusive` and `adprov:NotAttempted`, the assertion kind
  `adsym:ReferenceIdentifiersField` (never promoted), the assertion kind `adprov:DetectedType`; reused: the outcomes
  `NotFound` and `Failed`, the acceptance values `Pending` and `Rejected`; the warning on layout numbers that repeat
  within a drawing (`data-validation/uc03-composition.shacl.ttl`, [#358](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/358))
- A number left unresolved by design, such as a bare drawing number on its own drawing ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)),
  gets no assertion: it is stated once, in the step's `adprov:Configuration`, and is not review work.

---

*(FR 2 from v0.1 — Symbol Type Classification — was removed in v0.2. Symbol type can be derived when the target Layout and its `LayoutContentType` are known. See decision §3 below.)*

---

## 4. Competency Questions

CQs are grouped by query shape. The original three symbol-focused groups remain; Group 4 covers the new source-occurrence forms. *(Amended in [v0.6](#10-version-history).)* Groups 1–4 ask about accepted targets, on the query layer. Group 5 validates UC-01/FR 9–11 for a reference, and Groups 6 and 7 ask about the record layer: how a target was linked and reviewed, and what is left for review. *(Amended in [v0.18](#10-version-history).)* Every group names, in its last column, the CQ of the [Suite ORSD](../../ORSD_v1.8.md) that each question answers for UC-03 ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86)); Groups 1–4 and I answer CQG 4 (drawings connected through reference symbols) and Groups 5–7 CQG 2–4 (provenance). *(Amended in [v0.20](#10-version-history).)*

### CQ Group 1 — Discovery (validates FR 1, FR 2)

What reference symbols exist on a given source, and what (broadly) do they point to?

| ID     | Competency Question                                                              | Suite ORSD CQ |
| ------ | -------------------------------------------------------------------------------- | --- |
| CQ 1.1 | What reference symbols appear on drawing "GA-001"?                                 | — |
| CQ 1.2 | How many reference symbols appear on drawing "GA-001"?                             | — |
| CQ 1.3 | What Detail Markers (i.e. symbols whose target Layout is a `Detail`) appear on drawing "GA-001"? | — |
| CQ 1.4 | What types of reference symbols are used across project "X"? (i.e. what `LayoutContentType`s do its symbols target?) | — |

### CQ Group 2 — Navigation (validates FR 3, FR 5)

Given a marker (or its composite label), where does it lead?

| ID     | Competency Question                                                                                | Suite ORSD CQ |
| ------ | -------------------------------------------------------------------------------------------------- | --- |
| CQ 2.1 | Which Layout is referenced by the symbol whose composite label is "2/ST-201"?                      | — |
| CQ 2.2 | Which drawings reference the Detail at "2/ST-201"? *(rephrased per @AhmedElnagar1: "Which drawings reference this detail drawing?")* | CQ 4.1 (incoming, to one layout) |

### CQ Group 3 — Network (validates FR 4)

Bidirectional reachability around a given Drawing or Layout.

| ID     | Competency Question                                                                                                | Suite ORSD CQ |
| ------ | ------------------------------------------------------------------------------------------------------------------ | --- |
| CQ 3.1 | What Layouts are referenced by drawing "GA-001" through its reference symbols? (outgoing)                            | CQ 4.1 (outgoing) |
| CQ 3.2 | Which Layouts contain a reference symbol pointing to a Layout on drawing "ST-201"? (incoming)                        | CQ 4.1 (incoming) |
| CQ 3.3 | What is the complete set of drawings connected to drawing "GA-001" through reference symbols in either direction? *(Amended in [v0.20](#10-version-history).)* | CQ 4.1; CQ 4.3 (in part, one link) |

### CQ Group 4 — Source reference occurrences (validates FR 7, FR 8)

| ID | Competency Question | Suite ORSD CQ |
|---|---|---|
| CQ 4.1 | Which distinct drawing-number occurrences are embedded in a symbol or inline reference, and which are standalone references? | CQ 4.2 (in part) |
| CQ 4.2 | For a reference with several layout numbers on one drawing, such as `1, 3, 5 & 7/S601` or a four-way elevation marker, which accepted target Layouts does it have on that drawing? *(Amended in [v0.18](#10-version-history).)* | CQ 4.1 (in part) |
| CQ 4.3 | Which accepted DrawingSheet does a given evidenced drawing-number occurrence denote, if any? | CQ 4.2 (in part) |

### CQ Group 5 — How a reference was found and read (validates UC-01/FR 9, FR 10, FR 11)

*(Added in [v0.18](#10-version-history).)*

| ID | Competency Question | Validates | Suite ORSD CQ |
|---|---|---|---|
| CQ 5.1 | In which file and on which page was the reference "1, 3/S601" on drawing "GA-001" read? | UC-01/FR 9 (as UC-01 CQ 9.1) | — |
| CQ 5.2 | Which run and step found each reference symbol on drawing "GA-001", with which model or person and which configuration? | UC-01/FR 10 (as UC-01 CQ 10.1) | CQ 4.4 (in part) *(Amended in [v0.20](#10-version-history).)* |
| CQ 5.3 | For a given reference symbol: with what confidence was it detected, and in which box of which frame? | UC-01/FR 10 | CQ 3.1 |
| CQ 5.4 | For the reference "1, 3/S601": what text was read for each printed number in it, and by which step? | UC-01/FR 11 (as UC-01 CQ 11.2) | — |
| CQ 5.5 | Which pages of file "A101.pdf" were searched for reference symbols, or for printed drawing numbers, by a step that did not fail, and have none in the store? | UC-01/FR 11 (as UC-01 CQ 11.4) | — |

### CQ Group 6 — How a target was linked and reviewed (validates FR 9, FR 10)

*(Added in [v0.18](#10-version-history).)*

| ID | Competency Question | Validates | Suite ORSD CQ |
|---|---|---|---|
| CQ 6.1 | For the reference "1, 3/S601": which step found each printed number and which step linked it, which target each was linked to, and was each target accepted, by whom, and under which rule? | FR 9 | CQ 3.4 (in part) |
| CQ 6.2 | Which targets were linked against an index version that has since been revised? | FR 9 | — |
| CQ 6.3 | Which layout targets were linked within a drawing-number assertion that has since been superseded? | FR 9 | — |
| CQ 6.4 | For layout "3" of drawing "S601": from which run and step were its number, title and scale read, and who accepted them? | FR 10 | — |

### CQ Group 7 — What is left for review (validates FR 11)

*(Added in [v0.18](#10-version-history).)*

| ID | Competency Question | Validates | Suite ORSD CQ |
|---|---|---|---|
| CQ 7.1 | For each printed drawing or layout number in a reference symbol or an inline reference on drawing "GA-001" that has no accepted target, why: no such drawing or layout, several candidates, not looked up (and why the number it depends on has no target), awaiting acceptance, rejected, accepted and not yet promoted, failed, or not processed? | FR 11 | — |
| CQ 7.2 | Which references on drawing "GA-001" have numbers that could not be read? | FR 11 | — |
| CQ 7.3 | Of the targets of the references in drawing set "X", which were accepted by a rule, which by a person, and which wait for a person? | FR 11 | CQ 2.4 |
| CQ 7.4 | Which drawings have two accepted layouts with the same number? | FR 11 | — |
| CQ 7.5 | Which detections of a reference symbol or a printed drawing number have a type assertion that is pending or rejected? *(Amended in [v0.21](#10-version-history).)* | FR 11 | — |

Notes on Groups 5–7:

- **The Suite ORSD CQ column** names the CQ of the [Suite ORSD](../../ORSD_v1.8.md) that each question answers for UC-03, as [#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86) asks. UC-03 does not claim suite CQ 3.2 (predictions against ground truth), which belongs to an evaluation, nor CQ 3.3 (refining uncertain classifications by context). CQ 6.1 answers suite CQ 3.4 only in part: it names the rule (`acceptedUnder`), but the rule's label and description are not in the graph.
- **CQ 7.1 follows UC-01 CQ 4.6**: one row per assertion read from the number, the reason taken from its outcome and its acceptance. Several `Pending` rows for one number are several candidates (profile, convention 4). For a number that was not looked up (`NotAttempted`), the row also gives the assertion about the reference's drawing number that the linking step depended on (`prov:used`, convention 7) and that assertion's reason, so one row reads "not looked up, because the drawing number has two candidates".
- **CQ 7.1 asks only about numbers inside a reference symbol or an inline reference**, so that a bare drawing number left unresolved by design ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)) is not reported. A number inside a detection whose type is not yet accepted is not listed either; CQ 7.5 lists that detection.
- **CQ 7.3 counts a target as a person's** when `acceptedBy` is an `adprov:Person`, and as a rule's otherwise: a software agent accepting under the versioned rule it names with `acceptedUnder` (profile, convention 3). A drawing set is a `DrawingPackage`, named by `packageName`.
- **CQ 7.4 is answered by a data check, not a query**: the warning in `data-validation/uc03-composition.shacl.ttl` ([#358](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/358)) reports each drawing that prints two layouts with the same number.
- **CQ 6.4 reads the layout's caption fields** ([#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)): the assertions about the layout whose kind is in the `LayoutFieldScheme`, each with its step, its run and its review, as the UC-01 queries of FR 10 read a title-block value. *(Amended in [v0.19](#10-version-history).)*

### CQ Group I — Integration / Multi-field Queries

| ID     | Competency Question                                                                          | FRs exercised                       | Suite ORSD CQ |
| ------ | -------------------------------------------------------------------------------------------- | ----------------------------------- | --- |
| CQ-I 1 | What Section views in project "X" are referenced from drawing "GA-001"?                        | FR 3, UC-01/FR 2, UC-01/FR 6        | CQ 4.1 (in part) |
| CQ-I 2 | Which drawings in project "X" contain markers pointing at any Detail on drawing "ST-201"?         | FR 2, FR 3, UC-01/FR 2              | CQ 4.1 (in part) |

---

## 5. SPARQL Validation

**Queries of CQ Groups 1–4 and I.** *(Added in [v0.20](#10-version-history).)* They read the query layer: accepted types and accepted target edges only. A reference on a drawing is reached from the drawing with one path in both directions, `(admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+`, as in the queries of Groups 5–7: through its layouts, whether attached with `admeta:hasLayout` or with its super-property `admeta:contains`, and through anything else the drawing contains, such as a note, so that no sub-property entailment is needed. A query that starts from the target asks for the node that holds the reference by that path and has an `admeta:drawingIdentifier` or an `admeta:hasLayout`, whose domain is `DrawingSheet`, `?drawing admeta:drawingIdentifier|admeta:hasLayout [] ; (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?reference`, so that a layout, a note or a drawing set is never returned as a drawing (in CQ-I 2, `admeta:belongsToProject`, whose domain is `DrawingSheet` too, does it); CQ 3.3 run from either of two drawings then finds the other. A target layout is the one its drawing states with `admeta:hasLayout`, as in CQ 4.2 and the queries of Groups 5–7. *(Amended in [v0.20](#10-version-history).)* The kind of view a target is comes from `admeta:hasLayoutContentType` or its super-property `admeta:hasProperty`, which UC-01 names for it (UC-01/FR 6) and on which the cardinality of `Layout` is stated; its value is an individual of `Plan`, `Section`, `Elevation`, `Detail`, `Table` or `Perspective`, and the type pattern on it keeps out the other values of `hasProperty`, such as a status code; and a project "X" is the one whose `admeta:projectName` or `admeta:projectNumber` is "X", since a title block may print only one of them. A question about reference symbols keeps the type pattern `adsym:ReferenceSymbol`, since `referencesLayout` also states the targets of an inline reference; a question about any reference (CQ 2.2, CQ 4.2, CQ-I 1) has none. Each has a test on small data in `tests/test_uc03_competency_queries.py`.

**CQ 1.1:** *What reference symbols appear on drawing "GA-001"?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 1.1: the reference symbols on drawing GA-001
SELECT DISTINCT ?symbol WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
  ?symbol a adsym:ReferenceSymbol .
}
```

**CQ 1.2:** *How many reference symbols appear on drawing "GA-001"?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 1.2: the number of reference symbols on drawing GA-001
SELECT (COUNT(DISTINCT ?symbol) AS ?symbols) WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
  ?symbol a adsym:ReferenceSymbol .
}
```

CQ 1.1 and CQ 1.2 count only the symbols whose type is accepted: a detection whose `DetectedType` assertion is pending or rejected is not yet typed `adsym:ReferenceSymbol` (§2.1, design note on a detection and its type). CQ 7.5 lists those detections, so CQ 1.2 can be lower than the number of symbols printed on the drawing.

**CQ 1.3:** *What detail markers appear on drawing "GA-001"?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 1.3: the detail markers on drawing GA-001: its reference symbols whose accepted target layout is a detail
SELECT DISTINCT ?symbol ?targetLayout WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
  ?symbol a adsym:ReferenceSymbol ;
          adsym:referencesLayout ?targetLayout .
  ?targetLayout admeta:hasLayoutContentType|admeta:hasProperty ?contentType .
  ?contentType a admeta:Detail .
}
```

A symbol is a detail marker by its accepted target, not by its own type (§9, decision 3): a symbol with no accepted target is not listed, and CQ 7.1 says why it has none.

**CQ 1.4:** *What types of reference symbols are used across project "X"?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 1.4: the content types of the layouts that the reference symbols on the drawings of project X target, and how many
# symbols target each
SELECT ?type (COUNT(DISTINCT ?symbol) AS ?symbols) WHERE {
  VALUES ?type { admeta:Plan admeta:Section admeta:Elevation admeta:Detail admeta:Table admeta:Perspective }
  ?project admeta:projectName|admeta:projectNumber "X" .
  ?drawing admeta:belongsToProject ?project ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
  ?symbol a adsym:ReferenceSymbol ;
          adsym:referencesLayout ?targetLayout .
  ?targetLayout admeta:hasLayoutContentType|admeta:hasProperty ?contentType .
  ?contentType a ?type .
}
GROUP BY ?type
```

A symbol with several targets of different kinds, such as an elevation marker that also points to a section, is counted under each kind.

**CQ 2.1:** *Which layout is referenced by the symbol whose composite label is "2/ST-201"?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 2.1: given the composite label "2/ST-201", the reference symbols whose accepted target is layout 2 of drawing ST-201
SELECT DISTINCT ?symbol ?targetLayout WHERE {
  ?targetDrawing admeta:drawingIdentifier "ST-201" ;
                 admeta:hasLayout ?targetLayout .
  ?targetLayout admeta:layoutIdentifier "2" .
  ?symbol a adsym:ReferenceSymbol ;
          adsym:referencesLayout ?targetLayout .
}
```

This demonstrates FR 5: parse the composite label into drawing and layout identifiers, then retrieve symbols
with an **accepted** edge to the resolved Layout. The type pattern keeps the answer to graphical markers, since
`referencesLayout` also states the targets of an inline reference. *(Amended in [v0.14](#10-version-history).)* The query does not prove what text was printed inside any
particular symbol; inspect that symbol's source evidence for a text comparison. The query is recorded and tested. *(Amended in [v0.20](#10-version-history).)*

**CQ 2.2:** *Which drawings reference the detail at "2/ST-201"?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 2.2: the drawings that hold a reference, a symbol or an inline reference, whose accepted target is layout 2 of
# drawing ST-201
SELECT DISTINCT ?drawing ?drawingIdentifier WHERE {
  ?targetDrawing admeta:drawingIdentifier "ST-201" ;
                 admeta:hasLayout ?targetLayout .
  ?targetLayout admeta:layoutIdentifier "2" .
  ?reference adsym:referencesLayout ?targetLayout .
  ?drawing admeta:drawingIdentifier|admeta:hasLayout [] ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?reference .
  OPTIONAL { ?drawing admeta:drawingIdentifier ?drawingIdentifier }
}
```

The composite label names the layout; whether it is a detail is its content type, which CQ 1.3 and CQ-I 2 read.

**CQ 3.1:** *What layouts are referenced by drawing "GA-001" through its reference symbols? (outgoing)*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 3.1: the layouts that the reference symbols on drawing GA-001 target (outgoing)
SELECT DISTINCT ?targetLayout WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
  ?symbol a adsym:ReferenceSymbol ;
          adsym:referencesLayout ?targetLayout .
}
```

**CQ 3.2:** *Which layouts contain a reference symbol pointing to a layout on drawing "ST-201"? (incoming)*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 3.2: the layouts that hold a reference symbol whose accepted target is a layout of drawing ST-201 (incoming)
SELECT DISTINCT ?sourceLayout WHERE {
  ?targetDrawing admeta:drawingIdentifier "ST-201" ;
                 admeta:hasLayout ?targetLayout .
  ?symbol a adsym:ReferenceSymbol ;
          adsym:referencesLayout ?targetLayout .
  ?sourceLayout (admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
  # a layout: stated with hasLayout, or attached with contains and typed Layout
  { [] admeta:hasLayout ?sourceLayout } UNION { ?sourceLayout a admeta:Layout }
}
```

A symbol that a drawing holds outside any layout, through a note for example, is on no layout, so CQ 3.2 does not list it; CQ 2.2 and CQ 3.3 still find its drawing. *(Added in [v0.20](#10-version-history).)*

**CQ 3.3:** *What is the complete set of drawings connected to drawing "GA-001" through reference symbols in either direction?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 3.3: the drawings connected to drawing GA-001 through reference symbols, in either direction
SELECT DISTINCT ?connectedDrawing WHERE {
  ?ga001 admeta:drawingIdentifier "GA-001" .
  {
    # outgoing: a symbol on GA-001 targets a layout of the connected drawing
    ?ga001 (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
    ?symbol a adsym:ReferenceSymbol ;
            adsym:referencesLayout ?targetLayout .
    ?connectedDrawing admeta:hasLayout ?targetLayout .
  }
  UNION
  {
    # incoming: a symbol on the connected drawing targets a layout of GA-001
    ?ga001 admeta:hasLayout ?targetLayout .
    ?symbol a adsym:ReferenceSymbol ;
            adsym:referencesLayout ?targetLayout .
    ?connectedDrawing admeta:drawingIdentifier|admeta:hasLayout [] ;
                      (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
  }
  FILTER(?connectedDrawing != ?ga001)
}
```

Notes:
- The query uses the current `w3id.org` module namespaces and the existing `admeta:hasLayout` relationship.
- Both directions are expressible using the defined forward properties; no named inverse property is required.
- The query traverses Drawing → Layout → ReferenceSymbol → Layout → Drawing at both ends, demonstrating that Layout-level mounting (decision §2) does not obstruct drawing-level user queries — drawing-level results emerge from a single extra hop.
- It reaches a symbol through the path of the other queries, the same in both directions, so that run from either of two drawings it finds the other, and was an untested example until now. *(Amended in [v0.20](#10-version-history).)*
- It gives the drawings one link away. Suite ORSD CQ 4.3 asks for every drawing reachable through any number of links, so CQ 3.3 answers it in part, and suite CQ 4.1 in full. *(Added in [v0.20](#10-version-history).)*

**CQ 4.1:** *Which distinct drawing-number occurrences are embedded in a symbol or inline reference, and which are standalone references?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 4.1: each printed drawing number on drawing GA-001, whether it is embedded in a reference symbol or an inline
# reference, or is a standalone reference
SELECT DISTINCT ?occurrence ?form ?reference WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?occurrence .
  {
    VALUES ?referenceClass { adsym:ReferenceSymbol adsym:InlineLayoutDrawingReference }
    ?reference a ?referenceClass ;
               admeta:contains ?occurrence .
    ?occurrence a adsym:DrawingIdentifierMention .
    BIND("embedded" AS ?form)
  }
  UNION
  {
    ?occurrence a adsym:StandaloneDrawingReference .
    BIND("standalone" AS ?form)
  }
}
```

A drawing number that is neither, such as the drawing's own number in its title block, is not listed. The question names no drawing; the query is shown for drawing GA-001, as the others are, and without its first pattern it classifies every drawing number in the store.

**CQ 4.2 (accepted targets of a reference with several layout numbers) example:**

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym: <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 4.2: the accepted target layouts that a reference to drawing S601 has on it, whether a symbol or an inline reference
SELECT DISTINCT ?targetLayout WHERE {
  ?reference admeta:contains ?sheetMention ;
             adsym:referencesLayout ?targetLayout .
  ?sheetMention a adsym:DrawingIdentifierMention ;
                adsym:denotesDrawingSheet ?sheet .
  ?sheet admeta:drawingIdentifier "S601" ;
         admeta:hasLayout ?targetLayout .
}
```

The query names the same `referencesLayout` as the queries for graphical markers, so one property answers for both kinds of reference. *(Amended in [v0.14](#10-version-history).)* It has no type pattern, so it answers for a reference symbol with several layout numbers, such as a four-way elevation marker, as for an inline reference. *(Amended in [v0.18](#10-version-history).)* The query returns only accepted target edges. It does not invent an edge for every number in the source
string. Which printed layout number gave which target, and why a number has none, are on the record layer: CQ 6.1 and CQ 7.1. *(Amended in [v0.18](#10-version-history).)*

**CQ 4.3:** *Which accepted drawing does a given evidenced drawing-number occurrence denote, if any?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ 4.3: for each printed drawing number on drawing GA-001 in a reference symbol or an inline reference, or standing
# alone as a reference, the drawing it denotes, if one is accepted
SELECT DISTINCT ?occurrence ?drawing ?drawingIdentifier WHERE {
  ?source admeta:drawingIdentifier "GA-001" ;
          (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?occurrence .
  {
    VALUES ?referenceClass { adsym:ReferenceSymbol adsym:InlineLayoutDrawingReference }
    ?reference a ?referenceClass ;
               admeta:contains ?occurrence .
    ?occurrence a adsym:DrawingIdentifierMention .
  }
  UNION
  {
    ?occurrence a adsym:StandaloneDrawingReference .
  }
  OPTIONAL {
    ?occurrence adsym:denotesDrawingSheet ?drawing .
    OPTIONAL { ?drawing admeta:drawingIdentifier ?drawingIdentifier }
  }
}
```

A number with no accepted drawing is listed with none, and CQ 7.1 says why. A drawing number that is in no reference, such as the drawing's own number in its title block or a bare number left unresolved by design ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)), is not listed, as in CQ 7.1: so a row with none is always a link that is missing.

**CQ-I 1:** *What section views in project "X" are referenced from drawing "GA-001"?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ-I 1: the sections of project X that a reference on drawing GA-001, a symbol or an inline reference, targets
SELECT DISTINCT ?targetLayout WHERE {
  ?source admeta:drawingIdentifier "GA-001" ;
          (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?reference .
  ?reference adsym:referencesLayout ?targetLayout .
  ?targetLayout admeta:hasLayoutContentType|admeta:hasProperty ?contentType .
  ?contentType a admeta:Section .
  ?targetDrawing admeta:hasLayout ?targetLayout ;
                 admeta:belongsToProject ?project .
  ?project admeta:projectName|admeta:projectNumber "X" .
}
```

**CQ-I 2:** *Which drawings in project "X" contain markers pointing at any detail on drawing "ST-201"?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# CQ-I 2: the drawings of project X that hold a reference symbol whose accepted target is a detail on drawing ST-201
SELECT DISTINCT ?drawing WHERE {
  ?targetDrawing admeta:drawingIdentifier "ST-201" ;
                 admeta:hasLayout ?targetLayout .
  ?targetLayout admeta:hasLayoutContentType|admeta:hasProperty ?contentType .
  ?contentType a admeta:Detail .
  ?symbol a adsym:ReferenceSymbol ;
          adsym:referencesLayout ?targetLayout .
  ?drawing admeta:belongsToProject ?project ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
  ?project admeta:projectName|admeta:projectNumber "X" .
}
```

**Queries of CQ Groups 5–7.** *(Added in [v0.18](#10-version-history).)* They read the record layer as the UC-01 queries of FR 9–11 do, and use the same convention: an assertion is in force unless an accepted assertion `supersedes` it, and an assertion with no `hasAcceptance` is `Pending`. Each has a test on small data in `tests/test_uc03_competency_queries.py`. CQ 7.4 is answered by a data check (Section 4). *(Amended in [v0.19](#10-version-history).)* A reference on a drawing is reached through its layouts, `(admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+`, so that the queries need no sub-property entailment.

**CQ 5.1:** *In which file and on which page was the reference "1, 3/S601" on drawing "GA-001" read?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>
PREFIX adgeom: <https://w3id.org/adiro/adiro_geometry#>

# CQ 5.1: the file and the page of each reference to drawing S601 on drawing GA-001
SELECT DISTINCT ?reference ?fileName ?pageNumber WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?reference .
  # a reference symbol or an inline reference: not a layout, which contains its references, nor a mention in one
  ?reference a ?referenceClass .
  FILTER (?referenceClass IN (adsym:ReferenceSymbol, adsym:InlineLayoutDrawingReference))
  ?reference admeta:contains ?drawingNumber .
  ?reading adprov:isReadingOf ?drawingNumber ;
           adprov:readText    ?printed .
  FILTER (STR(?printed) = "S601")
  # the box of the reference, or of a number in it, gives the page
  ?reference admeta:contains? ?located .
  ?located adgeom:hasBoundingBox/adgeom:inCoordinateFrame/adgeom:describesPage ?page .
  ?page adprov:pageNumber    ?pageNumber ;
        adprov:belongsToFile ?file .
  ?file adprov:fileName ?fileName .
}
```

**CQ 5.2:** *Which run and step found each reference symbol on drawing "GA-001", with which model or person and which configuration?*

```sparql
PREFIX admeta:  <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:   <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov:  <https://w3id.org/adiro/adiro_provenance#>
PREFIX adgeom:  <https://w3id.org/adiro/adiro_geometry#>
PREFIX prov:    <http://www.w3.org/ns/prov#>
PREFIX dcterms: <http://purl.org/dc/terms/>

# CQ 5.2: the run, the step, the model and the configuration that detected each reference symbol on drawing GA-001
SELECT ?symbol ?run ?started ?step ?model ?agent ?configuration WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?symbol .
  ?symbol a adsym:ReferenceSymbol ;
          adgeom:hasBoundingBox/adprov:hasInferenceMeta ?step .
  OPTIONAL { ?step adprov:inferredWith ?model }
  OPTIONAL { ?step adprov:inferredBy ?agent }
  OPTIONAL { ?step dcterms:isPartOf ?run . OPTIONAL { ?run prov:startedAtTime ?started } }
  OPTIONAL { ?step prov:used ?configuration . ?configuration a adprov:Configuration }
}
```

**CQ 5.3:** *For a given reference symbol: with what confidence was it detected, and in which box of which frame?*

```sparql
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>
PREFIX adgeom: <https://w3id.org/adiro/adiro_geometry#>

# CQ 5.3: the confidence of the detection of a reference symbol, and its box in its frame
SELECT ?confidence ?box ?xyxy ?frame ?space ?unit WHERE {
  VALUES ?symbol { <https://example.org/adiro/uc03#symbol-1> }   # the symbol asked about
  ?symbol adgeom:hasBoundingBox ?box .
  OPTIONAL { ?box adgeom:bboxXYXY ?xyxy }
  OPTIONAL {
    ?box adgeom:inCoordinateFrame ?frame .
    OPTIONAL { ?frame adgeom:coordinateSpace ?space }
    OPTIONAL { ?frame adgeom:unit ?unit }
  }
  # the confidence is that of the assertion of its type, in force
  OPTIONAL {
    ?type adprov:assertedAbout    ?symbol ;
          adprov:hasAssertionKind adprov:DetectedType ;
          adprov:hasValueEntity   adsym:ReferenceSymbol ;
          adprov:hasConfidence    ?confidence .
    FILTER NOT EXISTS { ?newer adprov:supersedes+ ?type ; adprov:hasAcceptance adprov:Accepted }
  }
}
```

**CQ 5.4:** *For the reference "1, 3/S601": what text was read for each printed number in it, and by which step?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>

# CQ 5.4: the text read for each printed number of a reference to drawing S601 on drawing GA-001, and the step that read it
SELECT ?reference ?number ?text ?step WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?reference .
  # a reference symbol or an inline reference: not a layout, which contains its references, nor a mention in one
  ?reference a ?referenceClass .
  FILTER (?referenceClass IN (adsym:ReferenceSymbol, adsym:InlineLayoutDrawingReference))
  ?reference admeta:contains ?drawingNumber .
  ?drawingReading adprov:isReadingOf ?drawingNumber ;
                  adprov:readText    ?printed .
  FILTER (STR(?printed) = "S601")
  ?reference admeta:contains ?number .
  ?reading adprov:isReadingOf ?number ;
           adprov:readText    ?text .
  OPTIONAL { ?reading adprov:hasInferenceMeta ?step }
}
```

**CQ 5.5:** *Which pages of file "A101.pdf" were searched for reference symbols, or for printed drawing numbers, by a step that did not fail, and have none in the store?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>
PREFIX adgeom: <https://w3id.org/adiro/adiro_geometry#>
PREFIX prov:   <http://www.w3.org/ns/prov#>

# CQ 5.5: the pages a detection searched for reference symbols or printed drawing numbers, on which none is in the store
SELECT DISTINCT ?number ?lookedFor WHERE {
  VALUES ?lookedFor { adsym:ReferenceSymbol adsym:DrawingIdentifierMention }
  ?file adprov:fileName "A101.pdf" .
  ?step adprov:hasStepKind adprov:RegionDetection ;
        adprov:looksFor    ?lookedFor ;
        prov:used|adprov:inferredFrom ?page .
  FILTER NOT EXISTS { ?step adprov:errorMessage ?error }
  ?page adprov:belongsToFile ?file ;
        adprov:pageNumber    ?number .
  FILTER NOT EXISTS {
    # one of them on the page: typed, or detected with a type assertion not rejected
    { ?found a ?lookedFor }
    UNION
    { ?type adprov:assertedAbout    ?found ;
            adprov:hasAssertionKind adprov:DetectedType ;
            adprov:hasValueEntity   ?lookedFor .
      FILTER NOT EXISTS { ?type adprov:hasAcceptance adprov:Rejected } }
    { ?found adgeom:hasBoundingBox/adgeom:inCoordinateFrame/adgeom:describesPage ?page }
    UNION
    { ?drawing admeta:isOnPage ?page ;
               (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?found }
  }
}
```

The step names what it looked for (`adprov:looksFor`), so a page that only a title-block detection searched is not listed here, and a page that only a UC-03 detection searched is not listed by UC-01 CQ 11.4. A detection whose type assertion is pending counts as found: the page has something to review, which CQ 7.5 lists.

**CQ 6.1:** *For the reference "1, 3/S601": which step found each printed number and which step linked it, which target each was linked to, and was each target accepted, by whom, and under which rule?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>
PREFIX adgeom: <https://w3id.org/adiro/adiro_geometry#>

# CQ 6.1: for each printed number of a reference to drawing S601 on drawing GA-001: the step that found it, the step that
# linked it, its target, and its review
SELECT ?number ?text ?foundBy ?assertion ?linkedBy ?target ?outcome ?acceptance ?acceptedBy ?rule WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?reference .
  # a reference symbol or an inline reference: not a layout, which contains its references, nor a mention in one
  ?reference a ?referenceClass .
  FILTER (?referenceClass IN (adsym:ReferenceSymbol, adsym:InlineLayoutDrawingReference))
  ?reference admeta:contains ?drawingNumber .
  ?drawingReading adprov:isReadingOf ?drawingNumber ;
                  adprov:readText    ?printed .
  FILTER (STR(?printed) = "S601")
  ?reference admeta:contains ?number .
  # a drawing number was found by the detection that drew its box; a layout number by the step that read it
  OPTIONAL { ?number adgeom:hasBoundingBox/adprov:hasInferenceMeta ?detectedBy }
  OPTIONAL { ?reading adprov:isReadingOf ?number ;
                      adprov:hasInferenceMeta ?readBy .
             OPTIONAL { ?reading adprov:readText ?text } }
  BIND (COALESCE(?detectedBy, ?readBy) AS ?foundBy)
  OPTIONAL {
    ?assertion adprov:hasSource        ?number ;
               adprov:hasAssertionKind ?kind ;
               adprov:hasInferenceMeta ?linkedBy .
    FILTER (?kind IN (adsym:ReferencedDrawingField, adsym:ReferencedLayoutField))
    FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
    OPTIONAL { ?assertion adprov:hasValueEntity ?target }
    OPTIONAL { ?assertion adprov:hasOutcome ?outcome }
    OPTIONAL { ?assertion adprov:hasAcceptance ?status }
    OPTIONAL { ?assertion adprov:acceptedBy ?acceptedBy }
    OPTIONAL { ?assertion adprov:acceptedUnder ?rule }
    BIND (COALESCE(?status, adprov:Pending) AS ?acceptance)
  }
}
```

**CQ 6.2:** *Which targets were linked against an index version that has since been revised?*

```sparql
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:   <http://www.w3.org/ns/prov#>

# CQ 6.2: the targets linked against a version of the index that has since been revised
SELECT DISTINCT ?assertion ?target ?usedVersion WHERE {
  ?step adprov:hasStepKind adprov:EntityLinking ;
        prov:used          ?usedVersion .
  ?newer prov:wasRevisionOf+ ?usedVersion .
  ?assertion adprov:hasInferenceMeta ?step .
  OPTIONAL { ?assertion adprov:hasValueEntity ?target }
}
```

Each version of the index records the version it revises (`prov:wasRevisionOf`, profile convention 6), so a version that some other version revises is no longer the latest.

**CQ 6.3:** *Which layout targets were linked within a drawing-number assertion that has since been superseded?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:   <http://www.w3.org/ns/prov#>

# CQ 6.3: the layout targets linked within a drawing-number assertion that an accepted correction has since superseded
SELECT ?assertion ?reference ?target ?drawingAssertion ?supersededBy WHERE {
  ?assertion adprov:hasAssertionKind adsym:ReferencedLayoutField ;
             adprov:assertedAbout    ?reference ;
             adprov:hasInferenceMeta/prov:used ?drawingAssertion .
  # the assertion the step used about the drawing number of the same reference (profile, convention 7)
  ?drawingAssertion adprov:hasAssertionKind adsym:ReferencedDrawingField ;
                    adprov:hasSource        ?drawingNumber .
  ?reference admeta:contains ?drawingNumber .
  ?supersededBy adprov:supersedes ?drawingAssertion ;
                adprov:hasAcceptance adprov:Accepted .
  FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
  OPTIONAL { ?assertion adprov:hasValueEntity ?target }
}
```

A layout result that a later linking has already superseded is not listed: it has been redone.

**CQ 6.4:** *For layout "3" of drawing "S601": from which run and step were its number, title and scale read, and who accepted them?* *(Amended in [v0.19](#10-version-history).)*

```sparql
PREFIX admeta:  <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adprov:  <https://w3id.org/adiro/adiro_provenance#>
PREFIX dcterms: <http://purl.org/dc/terms/>

# CQ 6.4: how the number, title and scale of layout 3 of drawing S601 were read (the step and its run) and reviewed
SELECT ?layout ?assertion ?kind ?value ?outcome ?step ?run ?acceptance ?acceptedBy ?rule WHERE {
  ?drawing admeta:drawingIdentifier "S601" ;
           admeta:hasLayout ?layout .
  ?layout admeta:layoutIdentifier "3" .
  ?assertion adprov:assertedAbout    ?layout ;
             adprov:hasAssertionKind ?kind .
  FILTER (?kind IN (admeta:LayoutNumberField, admeta:LayoutTitleField, admeta:LayoutScaleField))
  FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
  OPTIONAL { ?assertion adprov:hasLiteralValue ?value }
  OPTIONAL { ?assertion adprov:hasOutcome ?outcome }
  OPTIONAL { ?assertion adprov:hasInferenceMeta ?step . OPTIONAL { ?step dcterms:isPartOf ?run } }
  OPTIONAL { ?assertion adprov:hasAcceptance ?status }
  OPTIONAL { ?assertion adprov:acceptedBy ?acceptedBy }
  OPTIONAL { ?assertion adprov:acceptedUnder ?rule }
  BIND (COALESCE(?status, adprov:Pending) AS ?acceptance)
}
```

The layout is found by the values the index holds: its accepted, promoted number and its drawing's. One row per assertion in force about it, so a value read and then corrected shows only the correction, and a caption that printed no scale shows the assertion with its outcome, or no scale row at all.

**CQ 7.1:** *For each printed drawing or layout number in a reference symbol or an inline reference on drawing "GA-001" that has no accepted target, why?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>
PREFIX prov:   <http://www.w3.org/ns/prov#>

# CQ 7.1: why a printed number in a reference on drawing GA-001 has no accepted target, one row per assertion read from it
SELECT ?reference ?number ?assertion ?value ?reason ?dependsOn ?dependencyReason WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?reference .
  ?reference a ?referenceClass ;
             admeta:contains ?number .
  FILTER (?referenceClass IN (adsym:ReferenceSymbol, adsym:InlineLayoutDrawingReference))
  ?number a ?numberClass .
  FILTER (?numberClass IN (adsym:DrawingIdentifierMention, adsym:LayoutIdentifierMention))
  # an accepted target: an accepted assertion read from the number, in force, whose edge was promoted
  FILTER NOT EXISTS {
    ?accepted adprov:hasSource      ?number ;
              adprov:assertedAbout  ?subject ;
              adprov:hasValueEntity ?target ;
              adprov:hasAcceptance  adprov:Accepted .
    { ?accepted adprov:hasAssertionKind adsym:ReferencedDrawingField . ?subject adsym:denotesDrawingSheet ?target }
    UNION
    { ?accepted adprov:hasAssertionKind adsym:ReferencedLayoutField . ?subject adsym:referencesLayout ?target }
    FILTER NOT EXISTS { ?newer adprov:supersedes+ ?accepted ; adprov:hasAcceptance adprov:Accepted }
  }
  OPTIONAL {
    ?assertion adprov:hasSource        ?number ;
               adprov:hasAssertionKind ?kind .
    FILTER (?kind IN (adsym:ReferencedDrawingField, adsym:ReferencedLayoutField))
    FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
    OPTIONAL { ?assertion adprov:hasValueEntity ?value }
    OPTIONAL { ?assertion adprov:hasOutcome ?o }
    OPTIONAL { ?assertion adprov:hasAcceptance ?s }
    BIND (STRAFTER(STR(?o), "#") AS ?outcome)
    BIND (STRAFTER(STR(COALESCE(?s, adprov:Pending)), "#") AS ?acceptance)
    # not looked up: the assertion about the reference's drawing number that the step depended on, and why it has no target
    OPTIONAL {
      ?assertion adprov:hasInferenceMeta/prov:used ?dependsOn .
      ?dependsOn adprov:hasAssertionKind adsym:ReferencedDrawingField ;
                 adprov:hasSource        ?drawingNumber .
      ?reference admeta:contains ?drawingNumber .
      FILTER (?o = adprov:NotAttempted)
      FILTER NOT EXISTS { ?newerDependency adprov:supersedes+ ?dependsOn ; adprov:hasAcceptance adprov:Accepted }
      OPTIONAL { ?dependsOn adprov:hasOutcome ?dependencyOutcome }
      OPTIONAL { ?dependsOn adprov:hasAcceptance ?dependencyStatus }
      BIND (STRAFTER(STR(COALESCE(?dependencyOutcome, ?dependencyStatus, adprov:Pending)), "#") AS ?dependencyReason)
    }
  }
  BIND (IF(!BOUND(?assertion), "NotProcessed",
        IF(?acceptance = "Rejected", "Rejected",
        IF(BOUND(?outcome), ?outcome,
        IF(!BOUND(?value), "NoValue",
        IF(?acceptance = "Accepted", "AcceptedNotPromoted", "Pending"))))) AS ?reason)
}
```

The reasons are those of UC-01 CQ 4.6: an outcome (`NotFound`, `NotAttempted`, `Inconclusive`, `Failed`), `Rejected`, `Pending` (several `Pending` rows for one number are several candidates), `AcceptedNotPromoted` (the promotion query has not run), `NoValue`, and `NotProcessed` (no assertion was read from the number, which points to a fault). A row with `NotAttempted` also names the assertion it depended on and its reason, such as `Pending` when the drawing number has two candidates.

**CQ 7.2:** *Which references on drawing "GA-001" have numbers that could not be read?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>

# CQ 7.2: the references on drawing GA-001 whose numbers the reading step could not read
SELECT ?reference ?assertion ?step WHERE {
  ?drawing admeta:drawingIdentifier "GA-001" ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?reference .
  ?assertion adprov:assertedAbout    ?reference ;
             adprov:hasAssertionKind adsym:ReferenceIdentifiersField ;
             adprov:hasOutcome       adprov:Inconclusive .
  FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
  OPTIONAL { ?assertion adprov:hasInferenceMeta ?step }
}
```

An abstention is one assertion about the whole reference, since the step does not know how many numbers it has (profile, convention 10).

**CQ 7.3:** *Of the targets of the references in drawing set "X", which were accepted by a rule, which by a person, and which wait for a person?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>

# CQ 7.3: the targets of the references in drawing set X, accepted by a rule, accepted by a person, or waiting for a person
SELECT DISTINCT ?reference ?assertion ?target ?review WHERE {
  ?set admeta:packageName "X" .
  ?drawing admeta:belongsToPackage ?set ;
           (admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+ ?reference .
  # a reference symbol or an inline reference: not a layout, which contains its references, nor a mention in one
  ?reference a ?referenceClass .
  FILTER (?referenceClass IN (adsym:ReferenceSymbol, adsym:InlineLayoutDrawingReference))
  # a layout target is asserted about the reference, a drawing target about the drawing number in it
  ?reference admeta:contains? ?subject .
  ?assertion adprov:assertedAbout    ?subject ;
             adprov:hasAssertionKind ?kind ;
             adprov:hasValueEntity   ?target .
  FILTER (?kind IN (adsym:ReferencedDrawingField, adsym:ReferencedLayoutField))
  FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
  OPTIONAL { ?assertion adprov:hasAcceptance ?status }
  OPTIONAL { ?assertion adprov:acceptedBy ?acceptedBy }
  BIND (COALESCE(?status, adprov:Pending) AS ?acceptance)
  FILTER (?acceptance IN (adprov:Accepted, adprov:Pending))
  BIND (IF(?acceptance = adprov:Pending, "WaitsForPerson",
        IF(EXISTS { ?acceptedBy a adprov:Person }, "AcceptedByPerson", "AcceptedByRule")) AS ?review)
}
```

**CQ 7.5:** *Which detections of a reference symbol or a printed drawing number have a type assertion that is pending or rejected?* *(Amended in [v0.21](#10-version-history).)*

```sparql
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>
PREFIX adprov: <https://w3id.org/adiro/adiro_provenance#>

# CQ 7.5: the detections of a reference symbol or a printed drawing number whose type assertion, in force, is pending or rejected
SELECT ?detection ?assertion ?acceptance ?confidence ?step WHERE {
  VALUES ?type { adsym:ReferenceSymbol adsym:DrawingIdentifierMention }
  ?assertion adprov:assertedAbout    ?detection ;
             adprov:hasAssertionKind adprov:DetectedType ;
             adprov:hasValueEntity   ?type .
  FILTER NOT EXISTS { ?newer adprov:supersedes+ ?assertion ; adprov:hasAcceptance adprov:Accepted }
  OPTIONAL { ?assertion adprov:hasAcceptance ?status }
  BIND (COALESCE(?status, adprov:Pending) AS ?acceptance)
  FILTER (?acceptance IN (adprov:Pending, adprov:Rejected))
  OPTIONAL { ?assertion adprov:hasConfidence ?confidence }
  OPTIONAL { ?assertion adprov:hasInferenceMeta ?step }
}
```

A rejected detection is never typed, so it is not a `ReferenceSymbol` or a `DrawingIdentifierMention` in any other query (Section 2.1); this query is how it is found. The two classes are the ones a step detects and types by assertion (the design note on a detection and its type; profile, steps 5 and 7 and convention 11). An inline reference is not detected: step 8 parses it around a printed drawing number, so a drawing number in it whose type is not yet accepted is listed here as a mention, as is one in no reference, and the page that CQ 5.5 counts as having something to review has a row here. *(Amended in [v0.21](#10-version-history).)*

---

## 6. Traceability Matrix

| OWL Term                       | Module                 | Action | CQ(s)                                | FR(s)            |
| ------------------------------ | ---------------------- | ------ | ------------------------------------ | ---------------- |
| `admeta:DrawingSheet`        | `adiro_drawing_metadata` | REUSE  | CQ 1.x, CQ 3.x, CQ-I 1, CQ-I 2       | (structural)     |
| `admeta:Layout`              | `adiro_drawing_metadata` | REUSE  | CQ 1.x, CQ 2.x, CQ 3.x, CQ-I 1, CQ-I 2 | FR 2, FR 3, FR 5 |
| `admeta:LayoutContentType`   | `adiro_drawing_metadata` | REUSE  | CQ 1.3, CQ 1.4, CQ-I 1, CQ-I 2 *(Amended in [v0.20](#10-version-history).)* | (derives type)   |
| `adsym:ReferenceSymbol`      | `adiro_drawing_symbology`   | NEW    | CQ 1.x, CQ 2.x, CQ 3.x, CQ-I 1, CQ-I 2 | FR 1             |
| `admeta:hasLayout`           | `adiro_drawing_metadata` | REUSE  | CQ 1.x–4.x, CQ-I 1, CQ-I 2 *(Amended in [v0.20](#10-version-history).)* | (structural)     |
| `adsym:hasReferenceSymbol`   | `adiro_drawing_symbology`   | NEW    | CQ 1.x, CQ 3.x                       | FR 2             |
| `adsym:referencesLayout`    | `adiro_drawing_symbology`   | NEW    | CQ 2.x, CQ 3.x, CQ 4.2, CQ-I 1, CQ-I 2 | FR 3, FR 8       |
| `admeta:drawingIdentifier`       | `adiro_drawing_metadata` | REUSE  | CQ 1.x–4.x, CQ-I 1, CQ-I 2 *(Amended in [v0.20](#10-version-history).)* | FR 5 (UC-01 v0.3) |
| `admeta:layoutIdentifier`        | `adiro_drawing_metadata` | REUSE | CQ 2.x | FR 5 |
| `adsym:ReferenceExpression` | `adiro_drawing_symbology` | NEW | CQ 2.2, CQ 4.1, CQ 4.2, CQ-I 1 *(Amended in [v0.20](#10-version-history).)* | FR 7 |
| `adsym:DrawingIdentifierMention` / `LayoutIdentifierMention` | `adiro_drawing_symbology` | NEW | CQ 4.1–4.3 | FR 7, FR 8 |
| `adsym:InlineLayoutDrawingReference` / `StandaloneDrawingReference` | `adiro_drawing_symbology` | NEW | CQ 4.1–4.3 | FR 7 |
| `adsym:denotesDrawingSheet` | `adiro_drawing_symbology` | NEW | CQ 4.2, CQ 4.3 | FR 8 |
| `adsym:inlineReferencesLayout` (deprecated; replaced by `referencesLayout`) | `adiro_drawing_symbology` | NEW | — | — |
| `adsym:ReferencedDrawingField`, `adsym:ReferencedLayoutField` | `adiro_drawing_symbology` | NEW | CQ 6.1–6.3, CQ 7.1, CQ 7.3 | FR 9, FR 11 *(Added in [v0.18](#10-version-history).)* |
| `adsym:ReferenceIdentifiersField` | `adiro_drawing_symbology` | NEW | CQ 7.2 | FR 11 *(Added in [v0.18](#10-version-history).)* |
| `adprov:EntityLinking` | `adiro_provenance` | NEW | CQ 6.1, CQ 6.2 | FR 9 *(Added in [v0.18](#10-version-history).)* |
| `adprov:RegionDetection` (widened), `adprov:looksFor` | `adiro_provenance` | NEW | CQ 5.2, CQ 5.5, CQ 6.1 | FR 9, UC-01/FR 11 *(Added in [v0.18](#10-version-history).)* |
| `adprov:NotAttempted`, `adprov:Inconclusive` | `adiro_provenance` | NEW | CQ 7.1, CQ 7.2 | FR 11 *(Added in [v0.18](#10-version-history).)* |
| `adprov:DetectedType` | `adiro_provenance` | NEW | CQ 5.3, CQ 5.5, CQ 7.5 | FR 11 *(Added in [v0.18](#10-version-history).)* |
| `prov:wasRevisionOf` (typing stub) | `adiro_provenance` | NEW | CQ 6.2 | FR 9 *(Added in [v0.18](#10-version-history).)* |
| `adprov:Assertion`, `assertedAbout`, `hasSource`, `hasValueEntity`, `hasOutcome`, `hasAcceptance`, `acceptedBy`, `acceptedUnder`, `supersedes`, `hasConfidence` | `adiro_provenance` | REUSE | CQ 5.3, CQ 6.1–6.3, CQ 7.1–7.3, CQ 7.5 | FR 9, FR 11 *(Added in [v0.18](#10-version-history).)* |
| `adprov:InferenceMeta`, `inferredWith`, `inferredBy`, `adprov:Configuration`, `dcterms:isPartOf`, `prov:used` | `adiro_provenance` | REUSE | CQ 5.2, CQ 6.2, CQ 6.3, CQ 7.1 | UC-01/FR 10, FR 9 *(Added in [v0.18](#10-version-history).)* |
| `adprov:TextReading`, `isReadingOf`, `readText` | `adiro_provenance` | REUSE | CQ 5.1, CQ 5.4, CQ 6.1 | UC-01/FR 11 *(Added in [v0.18](#10-version-history).)* |
| `adprov:DrawingFile`, `adprov:FilePage`, `fileName`, `pageNumber`, `belongsToFile`, `admeta:isOnPage` | `adiro_provenance`, `adiro_drawing_metadata` | REUSE | CQ 5.1, CQ 5.5 | UC-01/FR 9 *(Added in [v0.18](#10-version-history).)* |
| `adgeom:BoundingBox`, `hasBoundingBox`, `inCoordinateFrame`, `describesPage`, `bboxXYXY` | `adiro_geometry` | REUSE | CQ 5.1–5.3, CQ 5.5, CQ 6.1 | UC-01/FR 9, UC-01/FR 10 *(Added in [v0.18](#10-version-history).)* |
| `admeta:LayoutFieldScheme` and its field kinds (`LayoutNumberField`, `LayoutTitleField`, `LayoutScaleField`, [#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)) | `adiro_drawing_metadata` | NEW | CQ 6.4 | FR 10 *(Added in [v0.18](#10-version-history).)* *(Amended in [v0.19](#10-version-history).)* |
| `admeta:DrawingPackage`, `packageName`, `belongsToPackage` | `adiro_drawing_metadata` | REUSE | CQ 7.3 | FR 11 *(Added in [v0.18](#10-version-history).)* |
| `admeta:hasLayoutContentType`, `hasProperty` | `adiro_drawing_metadata` | REUSE | CQ 1.3, CQ 1.4, CQ-I 1, CQ-I 2 | (derives type) *(Added in [v0.20](#10-version-history).)* |
| `admeta:Project`, `projectName`, `projectNumber`, `belongsToProject` | `adiro_drawing_metadata` | REUSE | CQ 1.4, CQ-I 1, CQ-I 2 | UC-01/FR 2 *(Added in [v0.20](#10-version-history).)* |
| `admeta:contains` | `adiro_drawing_metadata` | REUSE | CQ 1.x, CQ 2.2, CQ 3.x, CQ 4.1, CQ 4.3, CQ-I 1, CQ-I 2, CQ 5.x–7.x | (structural) *(Added in [v0.20](#10-version-history).)* |

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

---

## 7. Module Alignment Summary

Per the project's import hierarchy and [PR #15](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/15) review point #2 (@alelom), every UC-03 term is placed in its proper module.

**Module hierarchy** *(updated in [v0.6](#10-version-history))*:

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

**UC-03 term placement:**

| Module                 | UC-03 contribution                                                                                                                                                  |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `adiro_drawing_metadata` | Reuses `DrawingSheet`, `Layout`, `hasLayout`, `layoutIdentifier` and `drawingIdentifier`; it defines no reference term itself. It holds the `LayoutFieldScheme` and its three field kinds, by which a layout's number, title and scale are read from its caption ([#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)). *(Amended in [v0.19](#10-version-history).)* The IRIs that held the reference expression terms before v0.10 stay there, deprecated and equivalent to the terms of `adiro_drawing_symbology`. |
| `adiro_drawing_symbology`   | Defines every reference term: `ReferenceSymbol` (graphical), `InlineLayoutDrawingReference` and `StandaloneDrawingReference`, their superclass `ReferenceExpression`, the `DrawingIdentifierMention` and `LayoutIdentifierMention` occurrences, and the properties `hasReferenceSymbol`, `referencesLayout` and `denotesDrawingSheet`, and the deprecated `inlineReferencesLayout` (FR 1–3, FR 7–8). *(Amended in [v0.14](#10-version-history).)* It also holds the assertion kinds of a reference: `ReferencedDrawingField` and `ReferencedLayoutField`, promoted to `denotesDrawingSheet` and `referencesLayout`, and `ReferenceIdentifiersField`, never promoted (FR 9, FR 11). *(Amended in [v0.18](#10-version-history).)* |
| `adiro_provenance` | Records how each reference was found, read, linked and reviewed (FR 9–11): the step kind `EntityLinking`, the widened `RegionDetection` with `looksFor`, the outcomes `NotAttempted` and `Inconclusive`, the assertion kind `DetectedType`, and the `prov:wasRevisionOf` stub between versions of the index; UC-03 reuses the record layer of UC-01 for the rest. *(Added in [v0.18](#10-version-history).)* |
| `adiro_discipline_core`    | No UC-03 contribution.                                                                                                                                              |
| `adiro_facade_discipline`    | No UC-03 contribution.                                                                                                                                              |

**Subproperty wiring:**

```
admeta:contains (existing)
  ├── admeta:hasLayout
  └── adsym:hasReferenceSymbol

adsym:referencesLayout
  └── adsym:inlineReferencesLayout (deprecated)
```

`referencesLayout` and `denotesDrawingSheet` remain top-level target relations, not
containment; the deprecated `inlineReferencesLayout` sits under `referencesLayout`. *(Amended in [v0.14](#10-version-history).)* Because `contains` is the one composition relation (`hasLayout` and `hasReferenceSymbol` specialise it), everything on a layout, including a mention inside a reference symbol or an inline reference, is `?layout admeta:contains+ ?x`; with sub-property entailment the same holds through the specialised properties. The source Layout of any reference expression is read with the inverse path `^admeta:contains`; `hasReferenceSymbol` is its specialisation for a marker. *(Amended in [v0.13](#10-version-history).)*

---

## 8. Open Issues — Pending Team Discussion

These items were raised during UC-03 drafting. **UC03-1 and UC03-2 are resolved** in `src/`. **UC03-3, UC03-4 and the graphical whole-sheet case in UC03-5 remain tracked separately, as do UC03-6 to UC03-8.** *(Amended in [v0.20](#10-version-history).)* The inverse-property convention is decided. The textual occurrence model in FR 7–8 does not settle those deferred cases. *(Amended in [v0.6](#10-version-history).)*

| ID    | Issue                                                                                                                                                                                                                                       |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| UC03-1 | **✅ RESOLVED (implemented).** Adopted `ReferenceSymbol` and removed the earlier `Callout` class (option b) — see `src/adiro_drawing_symbology.ttl`. *(Original question: name/relationship of the cross-drawing linking class vs `Callout`; scope was agreed, name was open.)* |
| UC03-2 | **✅ RESOLVED (implemented).** `admeta:layoutIdentifier` is now declared in `adiro_drawing_metadata` (`src/`). *(Original: UC-03 introduced it provisionally, pending UC-01 formally adopting it as an identity field.)* |
| UC03-3 | **→ Tracked as [#36](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/36) (deferred).** A GeoSPARQL WKT/CRS profile and source-Layout spatial containment queries remain optional. The shared `BoundingBox` / `CoordinateFrame` already exist in [PR #76](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/76); UC-03 localisation and navigation geometry are separately tracked in [#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93). A title/number strip is not a full Layout polygon, and spatial overlap alone does not establish accepted source membership. |
| UC03-4 | **→ Tracked as [#37](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/37) (backlog; out of UC-03 core scope).** Other reference symbol types. Industry usage extends beyond Detail/Section/Elevation markers (a graphical match-line marker for split-sheet continuation, a graphical tag that points to a row of a schedule, Key Plan references, etc.). **Text** that prints a drawing number is not part of this item and is covered: the text along a match line (a grid location or a layout number, a slash and a drawing number) is an inline reference (`adsym:InlineLayoutDrawingReference`), and a drawing number printed alone, along a match line or in a column of a schedule such as SEE, is a standalone reference (`adsym:StandaloneDrawingReference`); a schedule entry such as `3/S601` is an inline reference. UC-03's current scope covers the three primary types; broader coverage may need additional modelling if a CQ requires it. *(Amended in [v0.21](#10-version-history).)* |
| UC03-5 | **→ Tracked as [#38](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/38) (backlog).** A graphical marker targeting an entire DrawingSheet remains an open case; the existing `adsym:referencesLayout` is Layout-level and no general `referencesSheet` property is introduced here. For textual sources, `admeta:TextualNote.refersToDrawingId` remains available for a note's identifier string. `StandaloneDrawingReference` instead represents one evidenced drawing-number occurrence whose accepted drawing identity may be expressed by `denotesDrawingSheet`; it does not change the graphical-marker question. |
| UC03-6 | **→ Tracked as [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20) (open).** Whether `ReferenceSymbol` should carry datatype properties of its own (§9, decisions 4 and 5): the text of a number is a `TextReading` of its mention today. *(Added in [v0.20](#10-version-history).)* |
| UC03-7 | **→ Tracked as [#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93) (open).** Geometry UC-03 may need beyond `BoundingBox` and `CoordinateFrame`: transforms between frames, crop geometry, and the clickable area and anchor of a link. *(Added in [v0.20](#10-version-history).)* |
| UC03-8 | **→ Tracked as [#342](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/342) (open).** Naming the target properties of a reference by level, and why a per-number target property (`denotesLayout`) and a reference to a whole drawing (`referencesDrawingSheet`, see UC03-5) are deferred; `inlineReferencesLayout` is already deprecated into `referencesLayout` ([#343](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/343)). *(Added in [v0.20](#10-version-history).)* |
| —     | **✅ RESOLVED — [#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21).** Inverse-property convention (project-wide, not UC-03-specific). Decided: ADIRO declares **no** named inverse properties and no `owl:inverseOf` axioms; reverse navigation uses SPARQL inverse paths. `appearsOn` and `isReferencedBy` removed from the symbols module (then `aec_common_symbols`); `isRevisionOf` removed from `adiro_drawing_metadata`. *(Applied in [v0.3](#10-version-history).)* |

---

## 9. Design Decisions — Reasoning Index

For the full design-debate reasoning behind the v0.2 modelling choices, see the design notes of this use case ([semantic references](design-notes/uc03-semantic-references.md), [three-layer model](design-notes/uc03-three-layer-model.md), [provenance profile](design-notes/uc03-provenance-profile.md)). The key decisions, in summary:

1. **§1 — Ontology role:** The semantic terms hold accepted reference identities, composition and targets, on the query layer. How each was found, read, linked and reviewed, including the candidates and what is left open, is on the record layer of `adiro_provenance`, as for UC-01 (FR 9–11, [provenance profile](design-notes/uc03-provenance-profile.md)). The answers of each model, crops and scores remain in evidence records. *(Amended in [v0.6](#10-version-history) and [v0.18](#10-version-history).)*
2. **§2 — Layout-level mounting:** Both ends of a ReferenceSymbol link `Layout → Layout`, not `Sheet → Sheet`. Better precision; aligns with the existing DrawingElement architecture.
3. **§3 — No `SymbolType`:** Marker type (Detail / Section / Elevation) can be derived from an accepted target Layout's `LayoutContentType` when known. FR 2 from v0.1 removed.
4. **§4 — No `symbolLabel`:** An accepted target can provide a display label, but it is not evidence of the original printed text. Raw-text placement remains open in [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20). *(Amended in [v0.6](#10-version-history).)*
5. **§5 — No `symbolNumber`:** The accepted target Layout provides a number for navigation; the source occurrence is retained separately in evidence. The present `ReferenceSymbol` still has no datatype property. *(Amended in [v0.6](#10-version-history).)*
6. **§6 — Reusable principle:** *"The ontology models facts, not their display derivatives."* Three-step check for any new datatype property — derivability test, independent-assertion test, optimisation warning.
7. **§7 — RDF identity ≠ domain identity:** Instance uniqueness is provided by RDF URI, never by adding a datatype property. Multiple identical markers are distinct URIs, not distinct values.

---

## 10. Version History

### v0.21 (current)

Changes from v0.20, made when CQ 7.5 was extended to printed drawing numbers ([#444](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/444)). MAJOR: a competency question is re-scoped.

- **CQ 7.5** (§4, §5): which detections of a reference symbol **or a printed drawing number** have a type assertion that is pending or rejected. Before, the query matched `adsym:ReferenceSymbol` only, so a `DrawingIdentifierMention` whose type was not yet accepted was listed by no query: CQ 5.5 counts it as found and says that CQ 7.5 lists it, and CQ 7.1 leaves out a number inside a reference while its type is not accepted. The recorded query now takes the value of the type assertion from both classes, the two that a step detects and types by assertion (§2.1, the design note on a detection and its type; provenance profile, steps 5 and 7 and convention 11).
- **An inline reference is not listed**: it is not detected. Step 8 parses it around a printed drawing number, so a drawing number in it whose type is not yet accepted is listed as a mention. #444 had proposed listing the inline reference itself, on the assumption that it is typed by assertion as a symbol is; the specification does not say so.
- **No term changes**: `adprov:DetectedType` already takes any class as its value.

Changes from v0.20, made to clarify open issue UC03-4 ([#446](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/446)). MINOR: a clarification of an open issue.

- **UC03-4** (§8): the open issue named "Match Lines" and "Schedule references" as not covered. Text that prints a drawing number is covered in both places. The text along a match line (a grid location or a layout number, a slash and a drawing number) is an `adsym:InlineLayoutDrawingReference`, as its comment says. A drawing number printed alone, along a match line or in a column of a schedule such as SEE, is an `adsym:StandaloneDrawingReference`, as its comment and example images say; a schedule entry such as `3/S601` is an inline reference. What stays open is a graphical match-line marker, a graphical tag that points to a row of a schedule, and the key-plan references. [#37](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/37) keeps tracking them.

### v0.20 (previous)

Changes from v0.19, made when every competency question of Groups 1–4 and I got a recorded query, and every group a column naming the Suite ORSD CQ it answers ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86)). MINOR: queries, a column and corrections; no entity, attribute, relation or competency question changes what it means.

- **A query for every CQ of Groups 1–4 and I** (§5): CQ 1.1–1.4, 2.1, 2.2, 3.1–3.3, 4.1, 4.3, CQ-I 1 and CQ-I 2, each tested on small data in `tests/test_uc03_competency_queries.py`. Before, only CQ 4.2 had one; CQ 2.1 and CQ 3.3 had untested examples, which the recorded queries replace (CQ 3.3 now reaches a symbol through `admeta:contains` too, and returns only drawings). A paragraph at the head of §5 states what they share: the query layer only, the path from a drawing to a reference that the queries of Groups 5–7 use, the content type through `hasLayoutContentType` or `hasProperty` (UC-01 attaches it with the latter), a project by its name or its number (a title block may print only one), and the type pattern `ReferenceSymbol` only where the question asks about symbols. CQ 4.1 names no drawing; its query is shown for GA-001, as the others are. CQ 4.3 lists only drawing numbers in a reference, as CQ 7.1 does, so a row with no drawing is always a missing link. A note under CQ 1.2 says that it counts only symbols whose type is accepted, and that CQ 7.5 lists the detections still waiting.
- **The incoming and the outgoing side read the same path** (§5): from the target, CQ 2.2, CQ 3.3 and CQ-I 2 find the drawing that holds the reference through `(admeta:hasLayout|admeta:contains|adsym:hasReferenceSymbol)+`, as the outgoing side does, instead of through a layout attached with `hasLayout` only; a pattern only a drawing has (`drawingIdentifier` or `hasLayout`, or `belongsToProject` in CQ-I 2) keeps a layout, a note or a drawing set out. So a symbol a drawing holds through a note, or a layout attached with `contains`, is found from both drawings, and CQ 3.3 run from either of two drawings finds the other. CQ 3.2 lists a layout attached with `contains` when it is typed `Layout`. The tests gained distractors, so that each query fails them when it loses its target, its source or its type pattern.
- **A Suite ORSD CQ column for Groups 1–4 and I** (§4), as Groups 5–7 already have: they answer CQG 4 (drawings connected through reference symbols). CQ 3.3 answers suite CQ 4.1, and CQ 4.3 only in part: it gives the drawings one link away, and CQ 4.3 asks for every drawing reachable. The introduction of §4 says so and links the Suite ORSD v1.8, whose note on the gap no longer says that no use-case ORSD claims CQG 2, 3 or 4.
- **CQ 3.3 says "drawings"**, not "Sheets", as §5 already did.
- **§2.1** lists the assertion kinds of a reference (`ReferencedDrawingField`, `ReferencedLayoutField`, `ReferenceIdentifiersField`), `DetectedType` and `LayoutFieldScheme`, which only §6 and §7 named; a blank line that split the table in two is removed.
- **§6** names `hasLayoutContentType`, `hasProperty`, `Project`, `projectName`, `projectNumber`, `belongsToProject` and `contains` against the queries that read them, and the CQs of `ReferenceExpression` and `LayoutContentType` follow.
- **§8** lists the open issues that concern UC-03 today: [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20), [#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93) and [#342](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/342). [#378](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/378) is not listed: its UC-03 part, how a detection's type is recorded, is in §2.1 since v0.18, and it stays open for UC-01.
- **The page in plain words** and the use-case README say that every UC-03 question has a recorded query, except the one a data check answers.

Changes from v0.19, made when the suite ORSD named the use-case questions that answer each of its CQs ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86)). MINOR: a correction to a column; no competency question changes what it means.

- **CQ 5.2 answers suite CQ 4.4 in part**, not in full: it asks which run and step found the reference symbols of one drawing, and suite CQ 4.4 asks for every result aggregated into a drawing's representation, of any kind. UC-01 CQ 10.1, its counterpart for the title, is mapped the same way.

### v0.19

Changes from v0.18, made when the layout field kinds entered `adiro_drawing_metadata` ([#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)). MINOR: CQ 6.4 gets its query; no entity, attribute, relation or competency question changes what it means.

- **FR 10 names the terms it derives**: the `LayoutFieldScheme` and its kinds `LayoutNumberField`, `LayoutTitleField` and `LayoutScaleField`, no longer proposed. The table of terms in §7 follows.
- **CQ 6.4 has its query** (§5), tested in `tests/test_uc03_competency_queries.py`: the assertions in force about the layout whose kind is in the scheme, each with its step, its run and its review. The note in §4 that it waited for its terms is replaced.
- **The provenance profile** names the scheme in its list of terms in the suite and in step 3.
- **The term placement of §7** says that `adiro_drawing_metadata` holds the scheme and its kinds.

### v0.18

Changes from v0.17, made when the requirements and competency questions of how a reference was found, linked and reviewed were settled ([#360](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/360), decided in [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349)), together with the recording of a detection's type decided in [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348) ([#378](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/378), its UC-03 part). MAJOR in substance (requirements and competency questions added, one competency question re-scoped); the number stays in the 0.x series because the document is still a draft. No term changes: every term the new questions need is in the suite, except the layout field kinds of CQ 6.4 ([#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357)).

- **FR 9–11 added** (§3): how a target was linked and reviewed; how a layout of the index was read (FR 9 of [Discussion #349](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/349), split in two as decided); and what is left for review. A paragraph before them says why UC-03 does not restate how a reference was found and read: UC-01/FR 9–11 state it for any detected region, and CQ Group 5 validates them for a reference.
- **CQ Groups 5–7 added** (§4), with a column naming the Suite ORSD CQ each answers ([#86](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/86)), and notes on CQ 7.1 (one row per assertion, as UC-01 CQ 4.6; for a number not looked up, the assertion it depended on and its reason), CQ 7.3, CQ 7.4 (answered by the warning of [#358](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/358)) and CQ 6.4 (no query until [#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357) lands). The introduction of §4 says which groups ask about the query layer and which about the record layer. Under option (b) of [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348) a refuted detection is never typed, so the shared query fragment proposed in #349 is not needed, and CQ 7.5 asks for type assertions that are pending or rejected.
- **A query for every new CQ except CQ 6.4 and CQ 7.4** (§5), each tested on small data in `tests/test_uc03_competency_queries.py`. The CQ 6.2 query is the one of [#371](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/371), restricted to linking steps; `tests/test_index_revisions.py` now reads it from §5.
- **CQ 4.2 re-scoped** to any reference with several layout numbers, a reference symbol such as a four-way elevation marker as well as an inline reference: its query drops the `InlineLayoutDrawingReference` pattern, since `referencesLayout` states the targets of both. Its note no longer says that a consumer holding only the graph cannot tell which printed number gave which target: CQ 6.1 answers that.
- **Four statements corrected to the decided model**: the export condition of FR 7 and the note of FR 8 (candidates and the pairing of a number with its target are assertions on the record layer, not only evidence), the note under the CQ 4.2 query, and decision 1 of §9. §2.2 and the design note on resolved identity say where the printed text of a number is recorded (a `TextReading` of its mention).
- **How a detection is recorded** (§2.1, a new design note): the detected individual is an `InferredEntity` with its box until its `DetectedType` assertion is accepted, the box is never typed, a rejected detection is never typed, and a step that reads detected types reads type assertions that are `Accepted` or `Pending`.
- **§1** names the reviewer as a supporting actor and widens the goal to tracing each target and listing what is left for review. **§2.1** lists the record-layer terms UC-03 reuses.
- **§6 and §7**: the traceability matrix lists the terms of FR 9–11 against their CQs, and the module placement gains a row for `adiro_provenance` and the assertion kinds of `adiro_drawing_symbology`.
- **The semantic-references design note** no longer says that the pairing of a number with its target, unresolved members and rejected candidates stay only in evidence.

### v0.17

Changes from v0.16, made when the assertion terms of `adiro_provenance` were renamed so that they no longer presuppose a field ([#390](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390), decided in [Discussion #386](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/386)). MINOR: no entity, attribute, relation or competency question changes what it means.

- **The provenance profile names the new terms**: `Assertion` (was `FieldAssertion`), `AssertionKind` (was `FieldKind`) and `hasAssertionKind` (was `assertsFieldKind`), in the step table, the reused terms, the example and its diagram. The old terms stay in `adiro_provenance`, deprecated and equivalent. The kinds of a reference (`ReferencedLayoutField`, `ReferencedDrawingField`, `ReferenceIdentifiersField`) keep their names: they are fields of a printed reference.
- **`hasSource` replaces `assertedBy`** ([#400](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/400)): the property that links an assertion to the drawing element its value rests on. "By" suggested an agent; the agent is recorded on the step. `hasSource` is a sub-property of `prov:wasDerivedFrom`. `assertedBy` stays in `adiro_provenance`, deprecated and equivalent. The provenance profile names it, and the rule that a layout target supersedes only one read from the same printed number reads both names.

### v0.16

Change from v0.15, made when the provenance of UC-03 was aligned with UC-01 ([Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347), [#359](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/359)). MINOR: no entity, attribute, relation or competency question of this document changes; the requirements and questions that follow from the decided model are [#360](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/360).

- **The [provenance profile](design-notes/uc03-provenance-profile.md) states the decided model**: how each step of finding and linking a reference is recorded with the `adiro_provenance` terms UC-01 uses, conventions 1–11 of [Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347) (convention 11 as [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348) settled it), what is recorded when a reference has no target and why, and how the type of a detection is recorded, as #348 decided for the suite: a detected symbol or mention is an `adprov:InferredEntity` whose type is an assertion of kind `adprov:DetectedType`, promoted to `rdf:type` once it is `Accepted`, so a detection that the models or a person reject is never typed and no query needs a filter; step 8 reads the type assertions that are `Accepted` or `Pending`, and the steps that find regions state the class they look for with `adprov:looksFor`. It has an example, with a diagram, of one match recorded as `RegionDetection` and then `EntityLinking`, the mention's type promoted from its type assertion. Its sections on the accepted graph, the evidence and the delivery manifest are replaced: target edges are promoted from accepted field assertions, and the model, configuration, input file, page size and rotation are in the graph.
- **"Status of the checks"** in the profile no longer says the composition shapes are not implemented; they are, since [#168](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/168).
- **The [three-layer model](design-notes/uc03-three-layer-model.md)** names the provenance terms and the record layer, the type assertions of detections included, in its table and its data path.

### v0.15

Changes from v0.14: the application profile for same-page references and bare drawing numbers ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)). MINOR: no entity, attribute, relation or competency question changes; the profile adds no term.

- **A bare drawing number has no target** (FR 8): a drawing number printed on its own drawing outside any reference stays a `DrawingIdentifierMention` with no `denotesDrawingSheet`, and "same page" is read from the drawing and its `FilePage`, not from the printed string. `data-validation/uc03-bare-mentions.shacl.ttl` warns when such a mention has a target.
- **The semantic-references design note** gains the section "Same-page references and bare drawing numbers": a reference to the same drawing or page is an ordinary reference, a bare drawing number is kept as a mention only, "same page" is read from identities, and composition, linking and delivery stay separate. Synthetic examples of each case are in `uc03-profile-examples.ttl`, checked by `tests/test_uc03_profile_examples.py`.

### v0.14

Change from v0.13: one property states the target Layout of every reference ([#343](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/343)). MAJOR in substance (a relation is re-scoped and another deprecated); the number stays in the 0.x series because the document is still a draft.

- **`referencesLayout` has the domain `ReferenceExpression`** (it was `ReferenceSymbol`), in §2.3, §6 and §7, so it states the accepted target Layout of an inline reference as well as of a graphical marker. FR 3 says so, FR 8 derives it in place of `inlineReferencesLayout`, and the CQ 4.2 query of §5 names it. The two properties stated the same fact and differed only in the kind of reference they started from; §2.3 had said that `referencesLayout` kept its symbol-only domain, which no longer holds.
- **`inlineReferencesLayout` is deprecated**, replaced by `referencesLayout`, of which it is a sub-property (§2.3, §6, the sub-property wiring of §7). Data written with it is still read as `referencesLayout`; it is not equivalent to it, because an equivalent property would give every marker the domain of an inline reference.
- **The CQ 2.1 query of §5 types `?sym` as a `ReferenceSymbol`**: with the wider domain, the untyped query would also return an inline reference whose accepted target is the same Layout, while CQ 2.1 asks for the symbol.
- No competency question changes: CQ 4.2 asks the same question, answered with one property instead of two, and CQ 2.1 still asks for the symbol.

### v0.13

Corrections from v0.12, found in a consistency sweep of the documentation ([#306](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/306)). MINOR: no entity, attribute, relation or competency question changes.

- **The version line** said the semantic extension was "implemented on this branch, pending review"; it is in the ontology, and the geometry and navigation cases stay deferred (§8).
- **The module hierarchy of §7** no longer labels `adiro_provenance` and `adiro_geometry` "NEW"; each says what it holds, and `adiro_drawing_metadata` names its two imports.
- **Every pull request named on the page is a link.**
- **The title is "Reference Symbol Cross-Drawing Linking"** (it was "Cross-Sheet"), and the file is renamed with it; every link in the repository follows. In the prose, the requirements and the competency questions, "drawing" replaces "sheet" by the convention of `AGENTS.md` (the class `DrawingSheet` keeps its name). No question changes what it asks.
- **Statements the ontology had overtaken**: §7 described `appearsOnLayout`, removed in v0.7; the source Layout of any reference expression is read with `^admeta:contains`. `ReferenceSymbol` is NEW in §2.1, as in §6 (the class was added for this use case). "The new `StandaloneDrawingReference`" is no longer new. `appearsOn` and `isReferencedBy` were removed from the symbols module when it was `aec_common_symbols`. The "UC-03 Design Debate" note §9 pointed at is the design notes of this use case, now linked.
- **The *Action* column is explained** under each table: NEW is the LOT step "introduced by this use case", not a release status.

### v0.12

Change from v0.11, made when the prefixes were aligned ([#289](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/289)). MINOR: no entity, attribute, relation or competency question changes. The text names the terms with `admeta:`, `adprov:` and `adgeom:` (before `metadata:`, `aprov:` and `geom:`); a prefix is a label, so no IRI changes.

### v0.11

Change from v0.10, made when `adiro_common_symbols` was renamed `adiro_drawing_symbology` ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281)). MAJOR in substance (the module and the IRIs of every term it defines change); the number stays in the 0.x series because the document is still a draft:

- **The module that defines every reference term is `adiro_drawing_symbology`**, with the prefix `adsym:` (formerly `csymbol:`), and the document names it throughout: the class and property tables, FR 7, FR 8, the queries, the traceability table and the module-hierarchy diagram. The seven terms of v0.10 are defined in it directly: `adiro_common_symbols`, whose final release is deprecated, never held them in a release, so the IRIs released in `adiro_drawing_metadata` are deprecated in favour of `adiro_drawing_symbology#…`. `adiro_domain_common` and `adiro_facade_domain` are `adiro_discipline_core` and `adiro_facade_discipline`.
- Nothing else changes: definitions, superclasses, example images, labels and the application-profile conditions are those of v0.10. The entries below keep the names of their time.

### v0.10

Change from v0.9, made when the reference expression terms moved from `adiro_drawing_metadata` to `adiro_common_symbols` ([#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277)). MAJOR in substance (seven terms change namespace); the number stays in the 0.x series because the document is still a draft:

- **Every reference term is defined in `adiro_common_symbols`**: `ReferenceExpression`, `DrawingIdentifierMention`, `LayoutIdentifierMention`, `InlineLayoutDrawingReference`, `StandaloneDrawingReference`, `denotesDrawingSheet` and `inlineReferencesLayout` (the class tables, FR 7, FR 8, CQ 4.2, the traceability table and the term-placement table). A reference expression is something drawn or written on a drawing, as a dimension or a grid line is, and the family was split from its graphical form `ReferenceSymbol` only by the direction of the import. The drawing-structure terms it uses (`DrawingElement`, `Layout`, `DrawingSheet`) stay in `adiro_drawing_metadata`, and the import direction is unchanged.
- **The IRIs released in `adiro_drawing_metadata` stay**, deprecated and equivalent to the new terms, so data typed with them is read as the new terms. `InlineLayoutDrawingReference` and `StandaloneDrawingReference` never were released there (v0.9 named them in the unreleased module), so each exists once, in `adiro_common_symbols`, and the old `…SheetReference` IRIs point straight to it.
- Nothing else changes: definitions, superclasses, example images, labels and the application-profile conditions are those of v0.9.

### v0.9

Change from v0.8, made when the two reference classes lost "sheet" from their names ([#271](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/271)). MAJOR in substance (two terms renamed); the number stays in the 0.x series because the document is still a draft:

- **`InlineLayoutSheetReference` is now `InlineLayoutDrawingReference` and `StandaloneSheetReference` is now `StandaloneDrawingReference`** wherever this document names them (the class tables, FR 7, CQ 4.2 and the traceability table). A thing ADIRO describes is a drawing; "sheet" stays for the paper format and in the name `DrawingSheet`. The old IRIs stay in `adiro_drawing_metadata`, deprecated and equivalent to the new classes, so data typed with them is read as the new classes. Nothing else changes: definitions, superclasses and the properties that use them are the same.

### v0.8

Change from v0.7, made when the modules were renamed from `aec_*` to `adiro_*` ([#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171)). MINOR: no entity, attribute, relation or competency question changes, only the module names and the namespaces of the IRIs this document cites (the CQ 4.2 query now uses the `adiro_*` namespaces). The entries below keep the names of their time.

### v0.7

Change from v0.6, made when the duplicate of `contains` was removed ([#170](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/170)). MAJOR in substance (a term removed); the number stays in the 0.x series because the document is still a draft:

- **`appearsOnLayout` removed** (§2.3, FR 8, §6). The evidenced source Layout of a reference expression, inline, standalone or graphical, is stated with `contains` from that Layout (`hasReferenceSymbol` specialises it for a marker) and read from the expression's side with the inverse path `^admeta:contains`; a term that said the same fact a second way is not kept. The design note on semantic references is amended. No script or test used the term.

### v0.6

Substantive UC-03 semantic extension under [#95](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/95):
FR 7–8 and CQ Group 4 add source-number occurrences, complete inline/standalone expressions, and accepted
textual target relations. `ReferenceSymbol` now subclasses `ReferenceExpression`; its original Layout-level
target relation remains unchanged. This is a **MAJOR scope change within the pre-release 0.x series**.

The earlier document represented UC-03 solely through graphical markers and said that textual whole-sheet
references were outside scope. The new model distinguishes an evidenced text occurrence from its target
DrawingSheet while retaining `TextualNote.refersToDrawingId` for note-level identifier strings. It does not
add a general graphical `referencesSheet` property, a Binding node, a raw-text datatype property, or a
NavigationLink class. Geometry and provenance extensions remain in
[#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93) and
[#96](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/96).

The SPARQL examples now use the current `w3id.org` IRIs, existing `hasLayout`, and accepted target edges.
Their query shapes are illustrative until ABox/SPARQL validation under
[#22](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/22) is performed.

### v0.5 (previous — reviewed & implemented)

Changes from v0.4, made when the unused `owl:imports` of `aec_common_symbols` was removed from `aec_domain_common` and `aec_facade_domain` ([#134](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/134)). MINOR — suite-accuracy only, no UC-03 term changes:

- **§7 module hierarchy corrected.** `aec_common_symbols` and `aec_domain_common` each import `aec_drawing_metadata` only, and `aec_facade_domain` imports `aec_drawing_metadata` and `aec_domain_common`; the earlier diagram drew a single linear chain through `aec_common_symbols`, which was never the import graph.

### v0.4 (reviewed & implemented)

Changes from v0.3, made in [PR #76](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/76) when the `aec_geometry` module was added ([#90](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/90)). MINOR — suite-accuracy only, no UC-03 term change:

- **§7 module hierarchy updated** — the new foundational `aec_geometry` module (bounding boxes + coordinate
  frames; imports `aec_provenance`) is shown as a second foundational root that `aec_drawing_metadata` imports.
  UC-03 gains no geometry terms here; its own geometry extension (reference-symbol boxes, coordinate transforms,
  clickable/navigation geometry) remains future work on `aec_geometry`.

### v0.3 (reviewed & implemented)

Changes from v0.2, made in [PR #76](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/76) when `aec_provenance` was added to the suite:

- **§9 Design Decision 1 amended — provenance removed from the exclusion.** The decision previously read
  *"this ontology is a query layer, not a raw-storage layer. Parsing, OCR clean-up, **and provenance** live
  upstream/elsewhere."* The parsing and OCR-clean-up half stands unchanged. The provenance half was a
  statement about **one module** read as though it settled the matter for **ADIRO, which is a suite**: a
  decision that a query-layer module should not store OCR intermediates says nothing about whether the suite
  models provenance at all. ADIRO now does, in the foundational `aec_provenance` module — reified
  assertions carrying `assertedBy`, `hasInferenceMeta`, `hasConfidence` and `capturedCaption` — which serves
  suite ORSD **CQ 2.4, 3.1, 3.2 and 4.4**. Whether `ReferenceSymbol` specifically should carry as-extracted
  text and provenance remains open in
  [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20); `adprov:capturedCaption` is the pattern
  that answers *where* the raw value lives — on the assertion, not on the semantic property.
- **§7 module hierarchy updated** — `aec_provenance` is a new foundational root.

- **BREAKING — `csymbol:appearsOn` and `csymbol:isReferencedBy` removed.** [#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21) decided project-wide
  that ADIRO declares no named inverse properties and no `owl:inverseOf` axioms. Only the forward direction
  of each pair survives: `hasReferenceSymbol` (Layout → ReferenceSymbol, ⊂ `admeta:contains`) and
  `referencesLayout` (ReferenceSymbol → Layout). The §2.3 relations table, the FR 2 / FR 4 derived terms, the
  §6 traceability matrix and the §7 module table are updated, and **the CQ 3.3 SPARQL query is rewritten** to
  read the two surviving properties in the other direction. No competency question changed — CQ 3.1, 3.2 and
  3.3 are direction-agnostic and remain answerable.
- **§8 open issues revised**: every GitHub issue reference is now a link, and the inverse-property row is
  marked resolved. UC03-3 / UC03-4 / UC03-5 were re-checked against their issues and still stand.

A relation was removed, so this is a **MAJOR** revision in substance; the number stays in the 0.x series
because v0.3 was never released.

### v0.2 (reviewed & implemented)

Aligned with the existing ontology modules (`aec_drawing_metadata`, `aec_common_symbols`) per [PR #15](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/15) review (@alelom, @AhmedElnagar1):

- Fixed: all internal `UC-02` references corrected to `UC-03` (v0.1 used the wrong ID throughout).
- `Drawing` → `admeta:DrawingSheet`; ReferenceSymbol now mounts on `admeta:Layout` (not on Sheet) — see G1, [§2](#2-information-needs-analysis).
- The class for cross-sheet linking symbols is introduced in `aec_common_symbols`. Its **scope** is confirmed (Detail / Section / Elevation markers and similar cross-sheet linkers); its **name** (`ReferenceSymbol`, `Callout`, or an alternative) and its relationship to the existing `csymbol:Callout` class are left for team review — see Open Issue UC03-1.
- **ReferenceSymbol is a pure relational node** — zero datatype properties. v0.1's `symbolLabel`, `symbolNumber`, and `SymbolType` / `hasSymbolType` / `typeLabel` all removed; see [§9 Design Decisions](#9-design-decisions-reasoning-index) §3–§5 and the *design-debate* note.
- `hasReferenceSymbol` wired via `rdfs:subPropertyOf admeta:contains` (G6).
- SPARQL placeholder namespace replaced with real module prefixes (G8).
- CQ groups consolidated from 5 → 3 (Discovery / Navigation / Network) per @AhmedElnagar1's "competency questions repeat themselves".
- Identified cross-UC dependency: UC-03 needs `admeta:layoutIdentifier`, which properly belongs in UC-01 v0.4 — flagged in Open Issues.

### v0.1

Predates this changelog.

---

*End of ORSD — UC-03 v 0.2*
