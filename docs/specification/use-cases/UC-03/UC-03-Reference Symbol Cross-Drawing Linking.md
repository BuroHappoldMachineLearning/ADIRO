# UC-03: Reference Symbol Cross-Drawing Linking

> **Methodology:** LOT (Linked Open Terms) · **Use Case ID:** UC-03 · **Version:** 0.17 (semantic extension in the ontology; geometry and navigation cases deferred — see [§8](#8-open-issues-pending-team-discussion) for deferred items, [§10](#10-version-history) for changelog)

---

## 1. Use Case

| Field             | Content                                                                                                                                                                                                                                              |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **ID**            | UC-03                                                                                                                                                                                                                                                |
| **Title**         | Reference Symbol Cross-drawing Linking                                                                                                                                                                                                                 |
| **Statement**     | As a designer, I want to discover accepted connections between drawings through graphical reference symbols and evidenced inline or standalone drawing references, so that I can trace how a building element is documented across drawings and drawing sets in both directions. |
| **Primary Actor** | Designer                                                                                                                                                                                                                                             |
| **Goal**          | Given a drawing or Layout, retrieve accepted target Layouts reached through graphical markers and accepted drawing/layout targets reached through evidenced textual references; keep outgoing and incoming source relationships queryable. |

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

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

> **Design note — graphical symbols and text.** `adsym:ReferenceSymbol` is the established class for graphical cross-drawing markers. `adsym:ReferenceExpression` now groups it with inline and standalone textual forms for source-reference queries. A graphical marker is still a `admeta:DrawingElement`; its accepted `adsym:referencesLayout` target remains Layout-level. *(Amended in [v0.6](#10-version-history) and [v0.10](#10-version-history).)*

> **Design note — Layout-level mounting.** v0.1 had ReferenceSymbol link `Drawing → Drawing`. v0.2 links `Layout → Layout`: a marker like "2/ST-201" specifies view 2 on drawing ST-201, a specific Layout. Layout-level mounting also keeps ReferenceSymbol architecturally consistent with `Dimension`, `Grid`, and other `DrawingElement` subclasses, which are all contained by Layout, not Drawing.

> **Design note — resolved identity and source evidence.** `ReferenceSymbol` still has no raw-text datatype property. Its accepted target can supply a display label, but that derived label does not replace the text actually printed on the source. Keep source text, localisation and extraction decisions in evidence; whether a direct raw-text term belongs on the symbol remains open in [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20). Separate source occurrences retain separate RDF identities even when they display the same number. *(Amended in [v0.6](#10-version-history).)*

> **Design note — localisation.** Source occurrences need immutable PDF/page/text evidence. An independently accepted drawing resolution may be retained for an unlocalisable reconstructed block, but precise localisation remains required for a clickable link; no bounding box is fabricated. The shared `adiro_geometry` module supplies `BoundingBox` and `CoordinateFrame`; UC-03 geometry roles and output navigation regions are tracked in [#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93). The semantic classes here do not invent a `LayoutRegion` or require a geometry by OWL cardinality. *(Amended in [v0.6](#10-version-history).)*

### 2.2 Attributes — Datatype Properties

| Attribute       | Entity            | Module                 | Action | Expected Type | Notes                                                                                              |
| --------------- | ----------------- | ---------------------- | ------ | ------------- | -------------------------------------------------------------------------------------------------- |
| `drawingIdentifier` | `DrawingSheet`    | `adiro_drawing_metadata` | REUSE  | `xsd:string`  | Owned by UC-01 v0.3.                                                                                |
| `layoutIdentifier`  | `Layout`          | `adiro_drawing_metadata` | REUSE | `xsd:string` | The number assigned to a Layout in its title strip (e.g. the "2" in "SECTION 2 — SCALE 1:50"); interpreted in the context of its parent DrawingSheet. |

*Action* is the LOT step for the term: NEW, introduced by this use case (it may since have been released); REUSE, an existing term this use case reuses.

`layoutIdentifier` already exists in `adiro_drawing_metadata`; UC-03 reuses it to distinguish Layouts within a target DrawingSheet.

**ReferenceSymbol currently has no datatype properties.** Direct storage of source text remains under discussion in [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20); the target-derived display label is not a substitute for original evidence.

The new mention classes likewise add no raw-text datatype property. Text, character spans and candidate
decisions remain in immutable source evidence; an accepted target edge is asserted only after resolution.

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
  and no navigation link. Unresolved target candidates remain in extraction evidence; OWL subclassing
  does not itself verify these application-profile conditions.

---

**FR 8 — Accepted Textual Targets** — MUST

> The ontology MUST relate a resolved drawing-number occurrence to its accepted DrawingSheet and an inline
> expression to its accepted Layout targets, while allowing unresolved members to have no target edge.

- Source: UC-03 source-to-target traceability ([#95](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/95))
- Derived terms: `adsym:denotesDrawingSheet`, `adsym:referencesLayout` *(Amended in [v0.14](#10-version-history).)*
- Detailed component-to-target pairing stays in structured evidence; the graph contains the supported
  target set. This does not add the graphical whole-sheet relation deferred in
  [#38](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/38) or claim that a PDF hyperlink was emitted.
- **Deferred: bare layout-identifier reference.** A layout identifier that is a complete reference by itself (for example a same-drawing "see detail 3") is a `LayoutIdentifierMention` but not yet a `ReferenceExpression`, so it has no class. A dedicated reference class for it, the layout counterpart of `StandaloneDrawingReference`, is deferred together with [#38](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/38) and [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20).
- **Bare drawing number: no target.** A drawing number printed on its own drawing without being part of a reference (an echo of the title block, a note that names the drawing itself) stays a `DrawingIdentifierMention` with no `denotesDrawingSheet`; "same page" is read from the drawing and its `FilePage`, never from the printed string. The rules of this profile are in the [semantic-references design note](design-notes/uc03-semantic-references.md#same-page-references-and-bare-drawing-numbers), and `data-validation/uc03-bare-mentions.shacl.ttl` warns when such a mention has a target ([#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)). *(Added in [v0.15](#10-version-history).)*

---

*(FR 2 from v0.1 — Symbol Type Classification — was removed in v0.2. Symbol type can be derived when the target Layout and its `LayoutContentType` are known. See decision §3 below.)*

---

## 4. Competency Questions

CQs are grouped by query shape. The original three symbol-focused groups remain; Group 4 covers the new source-occurrence forms. *(Amended in [v0.6](#10-version-history).)*

### CQ Group 1 — Discovery (validates FR 1, FR 2)

What reference symbols exist on a given source, and what (broadly) do they point to?

| ID     | Competency Question                                                              |
| ------ | -------------------------------------------------------------------------------- |
| CQ 1.1 | What reference symbols appear on drawing "GA-001"?                                 |
| CQ 1.2 | How many reference symbols appear on drawing "GA-001"?                             |
| CQ 1.3 | What Detail Markers (i.e. symbols whose target Layout is a `Detail`) appear on drawing "GA-001"? |
| CQ 1.4 | What types of reference symbols are used across project "X"? (i.e. what `LayoutContentType`s do its symbols target?) |

### CQ Group 2 — Navigation (validates FR 3, FR 5)

Given a marker (or its composite label), where does it lead?

| ID     | Competency Question                                                                                |
| ------ | -------------------------------------------------------------------------------------------------- |
| CQ 2.1 | Which Layout is referenced by the symbol whose composite label is "2/ST-201"?                      |
| CQ 2.2 | Which drawings reference the Detail at "2/ST-201"? *(rephrased per @AhmedElnagar1: "Which drawings reference this detail drawing?")* |

### CQ Group 3 — Network (validates FR 4)

Bidirectional reachability around a given Drawing or Layout.

| ID     | Competency Question                                                                                                |
| ------ | ------------------------------------------------------------------------------------------------------------------ |
| CQ 3.1 | What Layouts are referenced by drawing "GA-001" through its reference symbols? (outgoing)                            |
| CQ 3.2 | Which Layouts contain a reference symbol pointing to a Layout on drawing "ST-201"? (incoming)                        |
| CQ 3.3 | What is the complete set of Sheets connected to drawing "GA-001" through reference symbols in either direction?      |

### CQ Group 4 — Source reference occurrences (validates FR 7, FR 8)

| ID | Competency Question |
|---|---|
| CQ 4.1 | Which distinct drawing-number occurrences are embedded in a symbol or inline reference, and which are standalone references? |
| CQ 4.2 | For `1, 3, 5 & 7/S601`, which accepted target Layouts belong to S601? |
| CQ 4.3 | Which accepted DrawingSheet does a given evidenced drawing-number occurrence denote, if any? |

### CQ Group I — Integration / Multi-field Queries

| ID     | Competency Question                                                                          | FRs exercised                       |
| ------ | -------------------------------------------------------------------------------------------- | ----------------------------------- |
| CQ-I 1 | What Section views in project "X" are referenced from drawing "GA-001"?                        | FR 3, UC-01/FR 2, UC-01/FR 6        |
| CQ-I 2 | Which drawings in project "X" contain markers pointing at any Detail on drawing "ST-201"?         | FR 2, FR 3, UC-01/FR 2              |

---

## 5. SPARQL Validation

**CQ 3.3:** *What is the complete set of drawings connected to drawing "GA-001" through reference symbols in either direction?*

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

SELECT DISTINCT ?connectedSheet WHERE {
  ?GA001 admeta:drawingIdentifier "GA-001" ;
         admeta:hasLayout     ?sourceLayout .

  {
    # Outgoing: layouts on GA-001 that reference something
    ?sourceLayout adsym:hasReferenceSymbol ?sym .
    ?sym          adsym:referencesLayout  ?targetLayout .
    ?connectedSheet admeta:hasLayout       ?targetLayout .
  }
  UNION
  {
    # Incoming: someone else's layout has a symbol pointing into GA-001
    ?sym          adsym:referencesLayout   ?sourceLayout .
    ?otherLayout  adsym:hasReferenceSymbol ?sym .
    ?connectedSheet admeta:hasLayout       ?otherLayout .
  }

  FILTER(?connectedSheet != ?GA001)
}
```

Notes:
- The query uses the current `w3id.org` module namespaces and the existing `admeta:hasLayout` relationship.
- Both directions are expressible using the defined forward properties; no named inverse property is required.
- The query traverses Drawing → Layout → ReferenceSymbol → Layout → Drawing at both ends, demonstrating that Layout-level mounting (decision §2) does not obstruct drawing-level user queries — drawing-level results emerge from a single extra hop.

**CQ 2.1 (composite-label resolution) example:**

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym:  <https://w3id.org/adiro/adiro_drawing_symbology#>

# Given composite label "2/ST-201":
SELECT ?sym ?targetLayout WHERE {
  ?targetSheet  admeta:drawingIdentifier "ST-201" ;
                admeta:hasLayout     ?targetLayout .
  ?targetLayout admeta:layoutIdentifier  "2" .
  ?sym a adsym:ReferenceSymbol ;
       adsym:referencesLayout ?targetLayout .
}
```

This demonstrates FR 5: parse the composite label into drawing and layout identifiers, then retrieve symbols
with an **accepted** edge to the resolved Layout. The type pattern keeps the answer to graphical markers, since
`referencesLayout` also states the targets of an inline reference. *(Amended in [v0.14](#10-version-history).)* The query does not prove what text was printed inside any
particular symbol; inspect that symbol's source evidence for a text comparison.

**CQ 4.2 (accepted inline targets) example:**

```sparql
PREFIX admeta: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX adsym: <https://w3id.org/adiro/adiro_drawing_symbology#>

SELECT DISTINCT ?targetLayout WHERE {
  ?inline a adsym:InlineLayoutDrawingReference ;
          admeta:contains ?sheetMention ;
          adsym:referencesLayout ?targetLayout .
  ?sheetMention a adsym:DrawingIdentifierMention ;
                adsym:denotesDrawingSheet ?sheet .
  ?sheet admeta:drawingIdentifier "S601" ;
         admeta:hasLayout ?targetLayout .
}
```

The query names the same `referencesLayout` as the queries for graphical markers, so one property answers for both kinds of reference. *(Amended in [v0.14](#10-version-history).)* The query returns only asserted target edges. It does not invent an edge for every number in the source
string; member-level pairings and unresolved decisions require the indexed evidence record. A consumer holding only the graph cannot tell which printed layout number produced which target; the evidence record is intended to be delivered alongside the graph (delivery policy to be confirmed).

---

## 6. Traceability Matrix

| OWL Term                       | Module                 | Action | CQ(s)                                | FR(s)            |
| ------------------------------ | ---------------------- | ------ | ------------------------------------ | ---------------- |
| `admeta:DrawingSheet`        | `adiro_drawing_metadata` | REUSE  | CQ 1.x, CQ 3.x, CQ-I 1, CQ-I 2       | (structural)     |
| `admeta:Layout`              | `adiro_drawing_metadata` | REUSE  | CQ 1.x, CQ 2.x, CQ 3.x, CQ-I 1, CQ-I 2 | FR 2, FR 3, FR 5 |
| `admeta:LayoutContentType`   | `adiro_drawing_metadata` | REUSE  | CQ 1.3, CQ 1.4, CQ-I 1               | (derives type)   |
| `adsym:ReferenceSymbol`      | `adiro_drawing_symbology`   | NEW    | CQ 1.x, CQ 2.x, CQ 3.x, CQ-I 1, CQ-I 2 | FR 1             |
| `admeta:hasLayout`           | `adiro_drawing_metadata` | REUSE  | CQ 1.x, CQ 3.x, CQ 4.2, CQ-I 1, CQ-I 2 | (structural)     |
| `adsym:hasReferenceSymbol`   | `adiro_drawing_symbology`   | NEW    | CQ 1.x, CQ 3.x                       | FR 2             |
| `adsym:referencesLayout`    | `adiro_drawing_symbology`   | NEW    | CQ 2.x, CQ 3.x, CQ 4.2, CQ-I 1, CQ-I 2 | FR 3, FR 8       |
| `admeta:drawingIdentifier`       | `adiro_drawing_metadata` | REUSE  | CQ 2.x                               | FR 5 (UC-01 v0.3) |
| `admeta:layoutIdentifier`        | `adiro_drawing_metadata` | REUSE | CQ 2.x | FR 5 |
| `adsym:ReferenceExpression` | `adiro_drawing_symbology` | NEW | CQ 4.1 | FR 7 |
| `adsym:DrawingIdentifierMention` / `LayoutIdentifierMention` | `adiro_drawing_symbology` | NEW | CQ 4.1–4.3 | FR 7, FR 8 |
| `adsym:InlineLayoutDrawingReference` / `StandaloneDrawingReference` | `adiro_drawing_symbology` | NEW | CQ 4.1–4.3 | FR 7 |
| `adsym:denotesDrawingSheet` | `adiro_drawing_symbology` | NEW | CQ 4.2, CQ 4.3 | FR 8 |
| `adsym:inlineReferencesLayout` (deprecated; replaced by `referencesLayout`) | `adiro_drawing_symbology` | NEW | — | — |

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
| `adiro_drawing_metadata` | Reuses `DrawingSheet`, `Layout`, `hasLayout`, `layoutIdentifier` and `drawingIdentifier`; it defines no reference term itself. The IRIs that held the reference expression terms before v0.10 stay there, deprecated and equivalent to the terms of `adiro_drawing_symbology`. |
| `adiro_drawing_symbology`   | Defines every reference term: `ReferenceSymbol` (graphical), `InlineLayoutDrawingReference` and `StandaloneDrawingReference`, their superclass `ReferenceExpression`, the `DrawingIdentifierMention` and `LayoutIdentifierMention` occurrences, and the properties `hasReferenceSymbol`, `referencesLayout` and `denotesDrawingSheet`, and the deprecated `inlineReferencesLayout` (FR 1–3, FR 7–8). *(Amended in [v0.14](#10-version-history).)* |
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

These items were raised during UC-03 drafting. **UC03-1 and UC03-2 are resolved** in `src/`. **UC03-3, UC03-4 and the graphical whole-sheet case in UC03-5 remain tracked separately.** The inverse-property convention is decided. The textual occurrence model in FR 7–8 does not settle those deferred cases. *(Amended in [v0.6](#10-version-history).)*

| ID    | Issue                                                                                                                                                                                                                                       |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| UC03-1 | **✅ RESOLVED (implemented).** Adopted `ReferenceSymbol` and removed the earlier `Callout` class (option b) — see `src/adiro_drawing_symbology.ttl`. *(Original question: name/relationship of the cross-drawing linking class vs `Callout`; scope was agreed, name was open.)* |
| UC03-2 | **✅ RESOLVED (implemented).** `admeta:layoutIdentifier` is now declared in `adiro_drawing_metadata` (`src/`). *(Original: UC-03 introduced it provisionally, pending UC-01 formally adopting it as an identity field.)* |
| UC03-3 | **→ Tracked as [#36](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/36) (deferred).** A GeoSPARQL WKT/CRS profile and source-Layout spatial containment queries remain optional. The shared `BoundingBox` / `CoordinateFrame` already exist in [PR #76](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/76); UC-03 localisation and navigation geometry are separately tracked in [#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93). A title/number strip is not a full Layout polygon, and spatial overlap alone does not establish accepted source membership. |
| UC03-4 | **→ Tracked as [#37](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/37) (backlog; out of UC-03 core scope).** Match Lines and other reference symbol types. Industry usage extends beyond Detail/Section/Elevation markers (Match Lines for split-sheet continuation, Schedule references, Key Plan references, etc.). UC-03's current scope covers the three primary types; broader coverage may need additional modelling if a CQ requires it. |
| UC03-5 | **→ Tracked as [#38](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/38) (backlog).** A graphical marker targeting an entire DrawingSheet remains an open case; the existing `adsym:referencesLayout` is Layout-level and no general `referencesSheet` property is introduced here. For textual sources, `admeta:TextualNote.refersToDrawingId` remains available for a note's identifier string. `StandaloneDrawingReference` instead represents one evidenced drawing-number occurrence whose accepted drawing identity may be expressed by `denotesDrawingSheet`; it does not change the graphical-marker question. |
| —     | **✅ RESOLVED — [#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21).** Inverse-property convention (project-wide, not UC-03-specific). Decided: ADIRO declares **no** named inverse properties and no `owl:inverseOf` axioms; reverse navigation uses SPARQL inverse paths. `appearsOn` and `isReferencedBy` removed from the symbols module (then `aec_common_symbols`); `isRevisionOf` removed from `adiro_drawing_metadata`. *(Applied in [v0.3](#10-version-history).)* |

---

## 9. Design Decisions — Reasoning Index

For the full design-debate reasoning behind the v0.2 modelling choices, see the design notes of this use case ([semantic references](design-notes/uc03-semantic-references.md), [three-layer model](design-notes/uc03-three-layer-model.md), [provenance profile](design-notes/uc03-provenance-profile.md)). The key decisions, in summary:

1. **§1 — Ontology role:** The semantic terms hold accepted reference identities, composition and targets. Parsing, candidate decisions and original-text evidence remain in referenced extraction records. *(Amended in [v0.6](#10-version-history).)*
2. **§2 — Layout-level mounting:** Both ends of a ReferenceSymbol link `Layout → Layout`, not `Sheet → Sheet`. Better precision; aligns with the existing DrawingElement architecture.
3. **§3 — No `SymbolType`:** Marker type (Detail / Section / Elevation) can be derived from an accepted target Layout's `LayoutContentType` when known. FR 2 from v0.1 removed.
4. **§4 — No `symbolLabel`:** An accepted target can provide a display label, but it is not evidence of the original printed text. Raw-text placement remains open in [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20). *(Amended in [v0.6](#10-version-history).)*
5. **§5 — No `symbolNumber`:** The accepted target Layout provides a number for navigation; the source occurrence is retained separately in evidence. The present `ReferenceSymbol` still has no datatype property. *(Amended in [v0.6](#10-version-history).)*
6. **§6 — Reusable principle:** *"The ontology models facts, not their display derivatives."* Three-step check for any new datatype property — derivability test, independent-assertion test, optimisation warning.
7. **§7 — RDF identity ≠ domain identity:** Instance uniqueness is provided by RDF URI, never by adding a datatype property. Multiple identical markers are distinct URIs, not distinct values.

---

## 10. Version History

### v0.17 (current)

Changes from v0.16, made when the assertion terms of `adiro_provenance` were renamed so that they no longer presuppose a field ([#390](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390), decided in [Discussion #386](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/386)). MINOR: no entity, attribute, relation or competency question changes what it means.

- **The provenance profile names the new terms**: `Assertion` (was `FieldAssertion`), `AssertionKind` (was `FieldKind`) and `hasAssertionKind` (was `assertsFieldKind`), in the step table, the reused terms, the example and its diagram. The old terms stay in `adiro_provenance`, deprecated and equivalent. The kinds of a reference (`ReferencedLayoutField`, `ReferencedDrawingField`, `ReferenceIdentifiersField`) keep their names: they are fields of a printed reference.
- **`hasSource` replaces `assertedBy`** ([#400](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/400)): the property that links an assertion to the drawing element its value rests on. "By" suggested an agent; the agent is recorded on the step. `hasSource` is a sub-property of `prov:wasDerivedFrom`. `assertedBy` stays in `adiro_provenance`, deprecated and equivalent. The provenance profile names it, and the rule that a layout target supersedes only one read from the same printed number reads both names.

### v0.16 (previous)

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
