# Adiro Drawing Symbology

<div class="adiro-actions" markdown="span">
<details class="adiro-version">
<summary class="md-button">Version 7.0.2 (latest)</summary>
<ul>
<li><a href="./" class="adiro-version-current" aria-current="page">7.0.2 (latest)</a></li>
<li><a href="7.0.1/">7.0.1</a></li>
<li><a href="7.0.0/">7.0.0</a></li>
<li><a href="6.0.1/">6.0.1</a></li>
<li><a href="6.0.0/">6.0.0</a></li>
<li><a href="../adiro_common_symbols/">adiro_common_symbols 5.0.1</a></li>
<li><a href="../adiro_common_symbols/5.0.0/">adiro_common_symbols 5.0.0</a></li>
<li><a href="../aec_common_symbols/">aec_common_symbols 4.0.1</a></li>
<li><a href="../aec_common_symbols/4.0.0/">aec_common_symbols 4.0.0</a></li>
<li><a href="../aec_common_symbols/3.0.1/">aec_common_symbols 3.0.1</a></li>
<li><a href="../aec_common_symbols/3.0.0/">aec_common_symbols 3.0.0</a></li>
<li><a href="../aec_common_symbols/2.0.0/">aec_common_symbols 2.0.0</a></li>
<li><a href="../aec_common_symbols/1.0.0/">aec_common_symbols 1.0.0</a></li>
</ul>
</details>
[![OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/OntoCanvas.png){ .ontocanvas-icon } Open in OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_drawing_symbology.html){ .md-button target=_blank }
[:material-file-document-outline: TTL source](https://w3id.org/adiro/adiro_drawing_symbology.ttl){ .md-button }
[:material-file-code: pyLODE HTML](https://w3id.org/adiro/adiro_drawing_symbology.html){ .md-button }
</div>

The symbols and marks a drawing uses, shared by every discipline: reusable symbols and text that appear across disciplines, such as dimensions, grids, levels and references to another layout or drawing: the graphical reference symbol, the inline and standalone reference expressions, and the occurrences of drawing and layout identifiers they are made of. Every one is a kind of drawing element from the drawing-metadata module. The discipline modules build on them.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology`
- **Versioned IRI:** `https://w3id.org/adiro/adiro_drawing_symbology/7.0.2`
- **Imports:** `adiro_drawing_metadata`

## Interactive view

<iframe src="https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_drawing_symbology.html" title="Adiro Drawing Symbology in OntoCanvas" loading="lazy" style="width: 100%; height: 480px; border: 1px solid var(--md-default-fg-color--lightest); border-radius: 4px;"></iframe>

## Dependencies

Arrows point from an ontology to the ontologies it imports; the current ontology is highlighted.

```mermaid
%%{init: {"themeCSS": ".base .nodeLabel,.base .nodeLabel p,.base text,.base tspan{fill:#9ecbff !important;color:#9ecbff !important}.current .nodeLabel,.current .nodeLabel p,.current text,.current tspan{fill:#16305f !important;color:#16305f !important}"} }%%
graph BT
    adiro_provenance["Adiro Provenance"]
    adiro_geometry["Adiro Geometry"]
    adiro_drawing_metadata["Adiro Drawing Metadata"]
    adiro_drawing_symbology["Adiro Drawing Symbology"]
    adiro_discipline_core["Adiro Discipline Core"]
    adiro_facade_discipline["Adiro Facade Discipline"]
    adiro_geometry --> adiro_provenance
    adiro_drawing_metadata --> adiro_geometry
    adiro_drawing_metadata --> adiro_provenance
    adiro_drawing_symbology --> adiro_drawing_metadata
    adiro_discipline_core --> adiro_drawing_metadata
    adiro_facade_discipline --> adiro_discipline_core
    adiro_facade_discipline --> adiro_drawing_metadata
    click adiro_provenance "../adiro_provenance/" "Adiro Provenance reference page"
    click adiro_geometry "../adiro_geometry/" "Adiro Geometry reference page"
    click adiro_drawing_metadata "../adiro_drawing_metadata/" "Adiro Drawing Metadata reference page"
    click adiro_drawing_symbology "../adiro_drawing_symbology/" "Adiro Drawing Symbology reference page"
    click adiro_discipline_core "../adiro_discipline_core/" "Adiro Discipline Core reference page"
    click adiro_facade_discipline "../adiro_facade_discipline/" "Adiro Facade Discipline reference page"
    classDef base fill:#16305f,stroke:#0e2247,stroke-width:2px,color:#9ecbff;
    class adiro_provenance,adiro_geometry,adiro_drawing_metadata,adiro_discipline_core,adiro_facade_discipline base;
    classDef current fill:#f58a1f,stroke:#16305f,stroke-width:3px,color:#16305f;
    class adiro_drawing_symbology current;
```

## Classes

### Dimension {#Dimension}

A dimension line or dimension annotation on a drawing, indicating measurements or distances.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#Dimension`
- **Sub class of:** [`admeta:DrawingElement`](adiro_drawing_metadata.md#DrawingElement)

*Example images:*

![Dimension — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/Dimension_01.png)

### Drawing identifier mention {#DrawingIdentifierMention}

One evidenced occurrence of drawing-identifier text on a source drawing, distinct from the [DrawingSheet](adiro_drawing_metadata.md#DrawingSheet) that the text may denote.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#DrawingIdentifierMention`
- **Comment:** Source-text evidence and an immutable source identity are admission requirements for exported UC-03 mentions. Precise localisation is required for navigation, not for an independently accepted resolution to a [DrawingSheet](adiro_drawing_metadata.md#DrawingSheet): an unlocalisable text block may retain its accepted [denotesDrawingSheet](#denotesDrawingSheet) edge without a fabricated bounding box or clickable link. Unresolved candidates remain in extraction evidence; no geometry cardinality axiom is imposed. The text it records is a drawing's identification number (ISO 7200:2004 §5.1.3). Where a project uses its file information container ID as the drawing number, a drawing identifier mention may reproduce that ID; the UK National Annex to BS EN ISO 19650-2:2018 (2021 revision), NA.2.2 and Figure NA.1, describes the composition of that ID. The sheet number in the lower part of an indicator symbol (A/E/C Graphics Standard 2.2:2023 §§4.2.4.2–4.2.4.4) is one such occurrence.
- **Sub class of:** [`admeta:DrawingElement`](adiro_drawing_metadata.md#DrawingElement)

*Example images:*

![Drawing identifier mention — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/DrawingIdentifierMention_02.png)

![Drawing identifier mention — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/DrawingIdentifierMention_03.png)

### Grid {#Grid}

A grid line or grid system used for alignment and reference.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#Grid`
- **Comment:** Grids are typical of architectural drawings. Not the grid reference system of ISO 5457:1999 §4.4, which divides the sheet into lettered and numbered fields; Grid is about the building's grid, not the sheet's.
- **Sub class of:** [`admeta:DrawingElement`](adiro_drawing_metadata.md#DrawingElement)

*Example images:*

![Grid — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/Grid_01.png)

### Inline Layout and Drawing Reference {#InlineLayoutDrawingReference}

A complete inline textual expression relating layout identifier(s) to a drawing identifier, such as '1, 3, 5 & 7/S601'.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#InlineLayoutDrawingReference`
- **Comment:** The component mentions retain their own identities; accepted [Layout](adiro_drawing_metadata.md#Layout) targets are connected separately by [referencesLayout](#referencesLayout). Expected composition: one [DrawingIdentifierMention](#DrawingIdentifierMention) and at least one [LayoutIdentifierMention](#LayoutIdentifierMention), attached with contains; this is checked as an application-profile condition, not asserted as an OWL restriction. Corresponds to the designation of a view or section supplemented by a slash and the drawing number, which ISO 128-3:2022 Annex F, F.4, allows. ISO shows one designation per reference; ADIRO also allows several layouts on one drawing. Corresponds to the match-line text of A/E/C Graphics Standard 2.2:2023 §5.8 (match line): a grid location, a slash and the sheet identifier, used where the target drawing has several views.
- **Sub class of:** [Reference expression](#ReferenceExpression)

*Example images:*

![Inline Layout and Drawing Reference — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/InlineLayoutDrawingReference_02.png)

![Inline Layout and Drawing Reference — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/InlineLayoutDrawingReference_03.png)

### Layout identifier mention {#LayoutIdentifierMention}

One evidenced occurrence of layout-identifier text (a short identifier, such as a number, a letter or a sheet-grid coordinate), distinct from a target [Layout](adiro_drawing_metadata.md#Layout).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#LayoutIdentifierMention`
- **Comment:** A complete inline reference may contain several such occurrences, attached with contains; no target is inferred from matching text alone. The text it records is the designation of a view in ISO 128-3:2022 §4.1. The grid-based identification in the upper part of an indicator symbol (A/E/C Graphics Standard 2.2:2023 §§4.2.3.1 and 4.2.4.1) is one such occurrence.
- **Sub class of:** [`admeta:DrawingElement`](adiro_drawing_metadata.md#DrawingElement)

*Example images:*

![Layout identifier mention — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/LayoutIdentifierMention_02.png)

![Layout identifier mention — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/LayoutIdentifierMention_03.png)

### Reference expression {#ReferenceExpression}

A complete source reference expression, whether graphical, inline or a standalone drawing-identifier reference.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#ReferenceExpression`
- **Comment:** This superclass groups those forms for queries; it does not require a second individual around any of them. ISO 7519:2025 §4.3.1 asks that a set of drawings reference the views and details that give further information, and allows hyperlinks to other drawings, files or digital objects, and ISO 128-3:2022 §5.1 allows the designation on a construction drawing to be complemented by a reference to other drawings; neither records whether a reference has been resolved to its target, which ADIRO records as a separate accepted edge. A/E/C Graphics Standard 2.2:2023 gives both a graphical form (§4.2.4.1, indicator symbol) and a textual form (§5.8, match line).
- **Sub class of:** [`admeta:DrawingElement`](adiro_drawing_metadata.md#DrawingElement)

### ReferenceSymbol {#ReferenceSymbol}

A symbol drawn on a [Layout](adiro_drawing_metadata.md#Layout) that references another Layout (on the same or a different [DrawingSheet](adiro_drawing_metadata.md#DrawingSheet)).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#ReferenceSymbol`
- **Comment:** Replaces the earlier Callout class. Typical instances include Detail Markers, Section Markers, and Elevation Markers. The marker type is not modelled — it is derivable from the target [Layout](adiro_drawing_metadata.md#Layout)'s [LayoutContentType](adiro_drawing_metadata.md#LayoutContentType). Corresponds to a view designation with its reference arrow or cutting-plane line in ISO 128-3:2022 (§4.1, §4.12, §6.2.1 to §6.2.4) and to a callout in ISO 7519:2025 §4.3.1. Close to the elevation, section and detail indicator symbols of A/E/C Graphics Standard 2.2:2023 §§4.2.4.1–4.2.4.4, which print the target view identification above the target sheet number.
- **Sub class of:** [Reference expression](#ReferenceExpression)

*Example images:*

![ReferenceSymbol — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/ReferenceSymbol_02.png)

![ReferenceSymbol — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/ReferenceSymbol_03.png)

![ReferenceSymbol — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/ReferenceSymbol_04.png)

![ReferenceSymbol — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/ReferenceSymbol_05.png)

![ReferenceSymbol — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/ReferenceSymbol_06.png)

![ReferenceSymbol — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/ReferenceSymbol_07.png)

### Standalone Drawing Reference {#StandaloneDrawingReference}

A drawing-identifier occurrence that itself constitutes a complete reference to a drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#StandaloneDrawingReference`
- **Comment:** An entry naming a drawing in a drawing index is one. One individual is both the [DrawingIdentifierMention](#DrawingIdentifierMention) and the [ReferenceExpression](#ReferenceExpression): no duplicate wrapper, self-directed contains edge or second geometry is needed. An ungrouped mention is not automatically standalone merely because its parent has not been identified. Corresponds to a reference to another drawing in ISO 9431:1990 §5.2.4, and more generally to the references between the drawings of a set in ISO 7519:2025 §4.3.1. That an identifier standing alone is a complete reference is ADIRO's rule, not a requirement of either standard. Corresponds to the match-line text of A/E/C Graphics Standard 2.2:2023 §5.8 (match line) that gives the sheet identifier alone when the target drawing has a single view.
- **Sub class of:**
    - [Drawing identifier mention](#DrawingIdentifierMention)
    - [Reference expression](#ReferenceExpression)

*Example images:*

![Standalone Drawing Reference — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/StandaloneDrawingReference_02.png)

![Standalone Drawing Reference — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/StandaloneDrawingReference_03.png)

![Standalone Drawing Reference — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/StandaloneDrawingReference_04.png)

![Standalone Drawing Reference — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/StandaloneDrawingReference_05.png)

![Standalone Drawing Reference — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/StandaloneDrawingReference_06.png)

![Standalone Drawing Reference — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/StandaloneDrawingReference_07.png)

![Standalone Drawing Reference — example](https://w3id.org/adiro/adiro_drawing_symbology/exampleImage/StandaloneDrawingReference_08.png)

## Object Properties

### denotesDrawingSheet {#denotesDrawingSheet}

The [DrawingSheet](adiro_drawing_metadata.md#DrawingSheet) that one occurrence of a drawing number on a drawing has been accepted as naming.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#denotesDrawingSheet`
- **Comment:** It does not assert that a [Layout](adiro_drawing_metadata.md#Layout) target or an output-PDF navigation link was resolved. A mention is expected to have at most one accepted [DrawingSheet](adiro_drawing_metadata.md#DrawingSheet); this is an application-profile condition, not an OWL functional axiom, because a functional axiom would make a reasoner merge two drawings instead of reporting the conflict.
- **Domain:** [Drawing identifier mention](#DrawingIdentifierMention)
- **Range:** [`admeta:DrawingSheet`](adiro_drawing_metadata.md#DrawingSheet)

### hasReferenceSymbol {#hasReferenceSymbol}

A [ReferenceSymbol](#ReferenceSymbol) drawn on this [Layout](adiro_drawing_metadata.md#Layout).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#hasReferenceSymbol`
- **Comment:** A Layout may contain several. To navigate from a symbol back to the [Layout](adiro_drawing_metadata.md#Layout) it is drawn on, use the SPARQL inverse path ^adsym:hasReferenceSymbol - ADIRO declares no named inverse properties and no owl:inverseOf axioms (see GitHub issue #21).
- **Sub property of:** [`admeta:contains`](adiro_drawing_metadata.md#contains)
- **Domain:** [`admeta:Layout`](adiro_drawing_metadata.md#Layout)
- **Range:** [ReferenceSymbol](#ReferenceSymbol)

### inlineReferencesLayout {#inlineReferencesLayout}

An accepted target [Layout](adiro_drawing_metadata.md#Layout) of an inline reference to layouts and a drawing. Deprecated: use [referencesLayout](#referencesLayout), which states the target Layout of every reference.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#inlineReferencesLayout`
- **Comment:** Deprecated: use [referencesLayout](#referencesLayout), whose domain is every [ReferenceExpression](#ReferenceExpression), so one property states the target [Layout](adiro_drawing_metadata.md#Layout) of a graphical marker and of an inline reference (see GitHub issue #343). This property is a sub-property of referencesLayout, so a statement made with it is also a referencesLayout statement. It is not declared equivalent to referencesLayout: an equivalent property would give every referencesLayout statement this property's domain, and a reasoner would infer that every graphical marker is an inline reference.
- **Sub property of:** [referencesLayout](#referencesLayout)
- **Domain:** [Inline Layout and Drawing Reference](#InlineLayoutDrawingReference)
- **Range:** [`admeta:Layout`](adiro_drawing_metadata.md#Layout)

### referencesLayout {#referencesLayout}

An accepted target [Layout](adiro_drawing_metadata.md#Layout) of this reference, whether the reference is a graphical marker or an inline reference to layouts and a drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#referencesLayout`
- **Comment:** A reference may have several accepted targets: an inline reference that names several layouts has one for each layout identifier that was resolved, and an unresolved identifier gives no edge. The property starts from the whole reference; the drawing named by a drawing number is stated on that number with [denotesDrawingSheet](#denotesDrawingSheet). The target is Layout-level, not DrawingSheet-level. To find the references pointing AT a [Layout](adiro_drawing_metadata.md#Layout), use the SPARQL inverse path ^adsym:referencesLayout - ADIRO declares no named inverse properties and no owl:inverseOf axioms (see GitHub issue #21). In ISO 128-3:2022 §4.1 a reference and the view it points to are linked only by carrying the same designation; ADIRO records the accepted target as an edge. In A/E/C Graphics Standard 2.2:2023 §§4.2.3.1 and 4.2.4.1 the printed indicator symbol names its target view by repeating the grid identification of the target drawing block, together with the target sheet number.
- **Domain:** [Reference expression](#ReferenceExpression)
- **Range:** [`admeta:Layout`](adiro_drawing_metadata.md#Layout)

## Concepts

### Other concepts

Concepts in no scheme of this ontology.

#### Reference Identifiers Field {#ReferenceIdentifiersField}

The field kind of an assertion about the identifiers printed in a reference as a whole, made when the step that reads them could not settle on any single identifier.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#ReferenceIdentifiersField`
- **Comment:** An identifier printed in a reference may be a number, a letter or a grid coordinate (see [LayoutIdentifierMention](#LayoutIdentifierMention) and [DrawingIdentifierMention](#DrawingIdentifierMention)). An assertion of this kind is [assertedAbout](adiro_provenance.md#assertedAbout) and [hasSource](adiro_provenance.md#hasSource) the reference (a [ReferenceSymbol](#ReferenceSymbol) or an [InlineLayoutDrawingReference](#InlineLayoutDrawingReference)) and has, instead of a value, an outcome that says the step could not settle on the identifiers, for a person to confirm or overturn. It is never promoted (this kind has no [adprov:mapsToProperty](adiro_provenance.md#mapsToProperty)) and is in no scheme of kinds, so no extraction looks for it, as with [UnidentifiedField](adiro_drawing_metadata.md#UnidentifiedField).
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)

#### Referenced Drawing Field {#ReferencedDrawingField}

The field kind of an assertion that a printed drawing number names a [DrawingSheet](adiro_drawing_metadata.md#DrawingSheet), promoted to [denotesDrawingSheet](#denotesDrawingSheet) once accepted.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#ReferencedDrawingField`
- **Comment:** It is [assertedAbout](adiro_provenance.md#assertedAbout) and [hasSource](adiro_provenance.md#hasSource) the [DrawingIdentifierMention](#DrawingIdentifierMention), the subject of [denotesDrawingSheet](#denotesDrawingSheet), and records the [DrawingSheet](adiro_drawing_metadata.md#DrawingSheet) with [adprov:hasValueEntity](adiro_provenance.md#hasValueEntity). It is usually made by an entity-linking step against the accepted index of a drawing set. A unique match is accepted by the linking rule; several candidates are several pending assertions, for a person to choose; none is one assertion with the outcome [adprov:NotFound](adiro_provenance.md#NotFound). A mention has at most one accepted assertion of this kind in force: a second drawing supersedes the first, or one of them is rejected.
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **expectedRange:** [`admeta:DrawingSheet`](adiro_drawing_metadata.md#DrawingSheet)
- **mapsToProperty:** [denotesDrawingSheet](#denotesDrawingSheet)

#### Referenced Layout Field {#ReferencedLayoutField}

The field kind of an assertion that a reference points to a [Layout](adiro_drawing_metadata.md#Layout), promoted to [referencesLayout](#referencesLayout) once accepted.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#ReferencedLayoutField`
- **Comment:** One assertion per printed layout number: it is [assertedAbout](adiro_provenance.md#assertedAbout) the reference (a [ReferenceExpression](#ReferenceExpression)) and [hasSource](adiro_provenance.md#hasSource) the [LayoutIdentifierMention](#LayoutIdentifierMention) it was read from, so which printed number gave which target stays queryable, and it records the [Layout](adiro_drawing_metadata.md#Layout) with [adprov:hasValueEntity](adiro_provenance.md#hasValueEntity). It is usually made by an entity-linking step, within the drawing that the reference's drawing number was accepted as naming. Several candidates are several pending assertions, for a person to choose. Because one subject has one target per printed number, an assertion of this kind supersedes only one read from the same printed number. A correction of the drawing leaves these assertions in force until they are rejected or superseded; the data checks report a target that is not a Layout of the drawing in force.
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **expectedRange:** [`admeta:Layout`](adiro_drawing_metadata.md#Layout)
- **mapsToProperty:** [referencesLayout](#referencesLayout)
