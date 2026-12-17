# Adiro Drawing Metadata

<div class="adiro-actions" markdown="span">
<details class="adiro-version">
<summary class="md-button">Version 11.0.0 (latest)</summary>
<ul>
<li><a href="./" class="adiro-version-current" aria-current="page">11.0.0 (latest)</a></li>
<li><a href="10.1.0/">10.1.0</a></li>
<li><a href="10.0.1/">10.0.1</a></li>
<li><a href="10.0.0/">10.0.0</a></li>
<li><a href="9.0.0/">9.0.0</a></li>
<li><a href="8.0.1/">8.0.1</a></li>
<li><a href="8.0.0/">8.0.0</a></li>
<li><a href="7.1.0/">7.1.0</a></li>
<li><a href="7.0.1/">7.0.1</a></li>
<li><a href="7.0.0/">7.0.0</a></li>
<li><a href="../aec_drawing_metadata/">aec_drawing_metadata 6.0.0</a></li>
<li><a href="../aec_drawing_metadata/5.0.1/">aec_drawing_metadata 5.0.1</a></li>
<li><a href="../aec_drawing_metadata/5.0.0/">aec_drawing_metadata 5.0.0</a></li>
<li><a href="../aec_drawing_metadata/4.0.1/">aec_drawing_metadata 4.0.1</a></li>
<li><a href="../aec_drawing_metadata/4.0.0/">aec_drawing_metadata 4.0.0</a></li>
<li><a href="../aec_drawing_metadata/3.0.0/">aec_drawing_metadata 3.0.0</a></li>
<li><a href="../aec_drawing_metadata/2.0.0/">aec_drawing_metadata 2.0.0</a></li>
</ul>
</details>
[![OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/OntoCanvas.png){ .ontocanvas-icon } Open in OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_drawing_metadata.html){ .md-button target=_blank }
[:material-file-document-outline: TTL source](https://w3id.org/adiro/adiro_drawing_metadata.ttl){ .md-button }
[:material-file-code: pyLODE HTML](https://w3id.org/adiro/adiro_drawing_metadata.html){ .md-button }
</div>

The core drawing vocabulary. It describes the structure of a drawing: its layouts, title block, revisions, and the fields read from them. It imports the provenance module (which also holds the file, the page and the agents) and the geometry module (where a title block's region is located), and the discipline modules build on it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata`
- **Versioned IRI:** `https://w3id.org/adiro/adiro_drawing_metadata/11.0.0`
- **Imports:** `adiro_geometry`, `adiro_provenance`

## Interactive view

<iframe src="https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_drawing_metadata.html" title="Adiro Drawing Metadata in OntoCanvas" loading="lazy" style="width: 100%; height: 480px; border: 1px solid var(--md-default-fg-color--lightest); border-radius: 4px;"></iframe>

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
    class adiro_provenance,adiro_geometry,adiro_drawing_symbology,adiro_discipline_core,adiro_facade_discipline base;
    classDef current fill:#f58a1f,stroke:#16305f,stroke-width:3px,color:#16305f;
    class adiro_drawing_metadata current;
```

## Classes

### Concept Scheme {#ConceptScheme}

Typing stub for the SKOS class of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative definition lives at the source that rdfs:isDefinedBy points at. ADIRO uses it as the type of the schemes of this module (the field kinds, the plans of work, the purposes of issue and the status codes); without the declaration it is a class used but not declared (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/493).

- **IRI:** `http://www.w3.org/2004/02/skos/core#ConceptScheme`

### Detail {#Detail}

A large-scale view of a specific construction assembly or connection, showing how individual components fit together with dense material callouts and dimensions.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Detail`
- **Comment:** Can be vertical or horizontal. Corresponds to an enlarged view in ISO 128-3:2022 §4.12. It is one layout, not the detail drawing of ISO 7519:2025 §4.2, which is a whole drawing. Close to the detail of A/E/C Graphics Standard 2.2:2023 §4.2.4.4 (detail indicator symbol), which points to a detail shown on a details sheet; enlarged areas have a sheet type of their own.
- **Sub class of:** [Layout content type](#LayoutContentType)
- **Restrictions:** [hasOrientation](#hasOrientation) exactly 1 [Orientation](#OrientationValue)
- **isComputerVisionLabel:** true

*Example images:*

![Detail — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Detail_01.png)

### Drawing element {#DrawingElement}

Something depicted within a [Layout](#Layout) of a drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DrawingElement`
- **Comment:** Contained by [Layout](#Layout). Can be a [Facade](adiro_discipline_core.md#Facade) system or Facade component, or other domain-specific symbols, or generic symbols like dimensions, grids, etc. It may carry a [BoundingBox](adiro_geometry.md#BoundingBox), its region on the page ([adgeom:hasBoundingBox](adiro_geometry.md#hasBoundingBox)).
- **Restrictions:** [`adgeom:hasBoundingBox`](adiro_geometry.md#hasBoundingBox) min 0 [`adgeom:BoundingBox`](adiro_geometry.md#BoundingBox)
- **isComputerVisionLabel:** false

### Drawing identifier mention {#DrawingIdentifierMention}

Deprecated: use DrawingIdentifierMention of adiro_drawing_symbology, the class that replaces it, defined in the module that holds the reference symbol. Everything typed with this class is also typed with that class.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DrawingIdentifierMention`
- **Sub class of:**
    - [Drawing element](#DrawingElement)
    - `adsym:DrawingIdentifierMention`

### Drawing Sheet {#DrawingSheet}

A drawing as issued: the top-level container that holds its title block and its layouts, with any notes, legends, key plans and revision tables printed on it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DrawingSheet`
- **Comment:** Corresponds to the sheet of ISO 7200:2004 §3.5, and is close to the information container of ISO 19650-1:2018 §3.3.12, which need not be a whole file. ISO 7200 identifies a document and numbers its sheets; ADIRO identifies each drawing. Close to the border sheet of A/E/C Graphics Standard 2.2:2023 §2.1.3 (border sheet). Each drawing has its own sheet identifier (§2.1.11).
- **Restrictions:**
    - [contains](#contains) exactly 1 [Titleblock](#Titleblock)
    - [contains](#contains) min 0 [Key Plan](#KeyPlan)
    - [contains](#contains) min 0 [Legend](#Legend)
    - [contains](#contains) min 0 [Note](#Note)
    - [contains](#contains) min 0 [Revision table](#RevisionTable)
    - [contains](#contains) min 1 [Layout](#Layout)
    - [drawingIdentifier](#drawingIdentifier) min 0 `xsd:string`
    - [drawingScale](#drawingScale) min 0 `xsd:string`
    - [drawingTitle](#drawingTitle) min 0 `xsd:string`
- **isComputerVisionLabel:** false

*Example images:*

![Drawing Sheet — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/DrawingSheet_01.png)

![Drawing Sheet — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/DrawingSheet_02.png)

![Drawing Sheet — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/DrawingSheet_03.png)

### DrawingPackage {#DrawingPackage}

A grouping of [DrawingSheet](#DrawingSheet)s within a [Project](#Project), e.g. a volume or submission package.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DrawingPackage`
- **isComputerVisionLabel:** false

### DrawingRevision {#DrawingRevision}

A specific revision of a [DrawingSheet](#DrawingSheet).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DrawingRevision`
- **Comment:** Carries revision-specific metadata: code, issue date, status, and role-differentiated person attribution. The nearest ISO term is ISO 10209:2022 §3.11.13 (document revision), which counts a revision only once it has been approved; ADIRO records every revision a drawing shows, approved or not. Corresponds to the amendment (during contract advertisement) and the modification (after contract award) of A/E/C Graphics Standard 2.2:2023 §§7.1–7.3 (revision). ADIRO does not tie a revision to a contract stage.
- **isComputerVisionLabel:** false

### Elevation {#Elevation}

A flat, frontal orthographic view of a building facade or interior face, showing surface appearance, window positions, and heights without revealing internal construction.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Elevation`
- **Comment:** The nearest ISO term is ISO 10209:2022 §3.2.15 (elevation), which is set by the plane a view is projected onto; ADIRO's Elevation is narrower, one layout that shows a building facade or an interior face. Close to the elevation of A/E/C Graphics Standard 2.2:2023 §4.2.4.2 (elevation indicator symbol), which points to an elevation shown on an elevations sheet.
- **Sub class of:** [Layout content type](#LayoutContentType)
- **isComputerVisionLabel:** true

*Example images:*

![Elevation — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Elevation_01.png)

### Image {#Image}

An image embedded within a note region on a drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Image`
- **Sub class of:** [Note](#Note)
- **isComputerVisionLabel:** true

### Inline layout and sheet reference {#InlineLayoutSheetReference}

Deprecated: use [InlineLayoutDrawingReference](adiro_drawing_symbology.md#InlineLayoutDrawingReference) of adiro_drawing_symbology, the class that replaces it under a name that says drawing, not sheet, defined in the module that holds the reference symbol. Everything typed with this class is also typed with that class.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#InlineLayoutSheetReference`
- **Sub class of:**
    - [Reference expression](#ReferenceExpression)
    - [`adsym:InlineLayoutDrawingReference`](adiro_drawing_symbology.md#InlineLayoutDrawingReference)

### Key Plan {#KeyPlan}

A small locator diagram on a drawing showing where the drawing's subject sits within the wider building or site.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#KeyPlan`
- **Comment:** The relevant area is typically hatched or outlined. A graphical region rather than a text field: its value is the diagram, so it is modelled here as a detectable region alongside [Legend](#Legend) and [RevisionTable](#RevisionTable), not as an asserted title-block property. Contained either by a [Titleblock](#Titleblock), where it is printed inside the title-block strip, or directly by a [DrawingSheet](#DrawingSheet) where it stands alone on the page; both placements occur and both are optional. Corresponds to the location figure of ISO 9431:1990 §5.2.5.
- **Sub class of:** [MetadataContainer](#MetadataContainer)
- **isComputerVisionLabel:** true

*Example images:*

![Key Plan — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/KeyPlan_01.png)

### Layout {#Layout}

One view printed on a drawing, such as a plan, a section or a detail, with its own content type and, where printed, its own identifier, title and scale.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Layout`
- **Comment:** Contained by a [DrawingSheet](#DrawingSheet). Contains [DrawingElement](#DrawingElement)(s), annotations, drawing type, and content. It may carry a [BoundingBox](adiro_geometry.md#BoundingBox), its region on the page ([adgeom:hasBoundingBox](adiro_geometry.md#hasBoundingBox)). Corresponds to a view in ISO 128-3:2022 §4.1 and to a figure in ISO 9431:1990 cl. 4. It is not a paper-space layout of CAD software. Close to the drawing block of A/E/C Graphics Standard 2.2:2023 §2.1.5 (drawing block), the grid-aligned area in which a view is placed, with its own drawing block title (§4.2.3).
- **Restrictions:**
    - [`adgeom:hasBoundingBox`](adiro_geometry.md#hasBoundingBox) min 0 [`adgeom:BoundingBox`](adiro_geometry.md#BoundingBox)
    - [contains](#contains) min 0 [Drawing element](#DrawingElement)
    - [hasProperty](#hasProperty) exactly 1 [Layout content type](#LayoutContentType)
    - [layoutIdentifier](#layoutIdentifier) min 0 `xsd:string`
    - [layoutScale](#layoutScale) min 0 `xsd:string`
    - [layoutTitle](#layoutTitle) min 0 `xsd:string`
- **isComputerVisionLabel:** true

*Example images:*

![Layout — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Layout_02.png)

![Layout — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Layout_03.png)

![Layout — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Layout_04.png)

### Layout content type {#LayoutContentType}

The kind of view a [Layout](#Layout) shows, such as a plan, a section, an elevation, a detail, a perspective or a table.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#LayoutContentType`
- **Comment:** The drawing types of ISO 7519:2025 §4.2 (site plan, general arrangement drawing, detail drawing, …) classify a whole drawing; a LayoutContentType classifies one layout on it. The sheet type designator of A/E/C Graphics Standard 2.2:2023 §2.1.11 (sheet type designator) likewise classifies a whole drawing, for example 2 for elevations, 3 for sections and 5 for details (§§4.2.4.2–4.2.4.4).
- **isComputerVisionLabel:** false

### Layout identifier mention {#LayoutIdentifierMention}

Deprecated: use LayoutIdentifierMention of adiro_drawing_symbology, the class that replaces it, defined in the module that holds the reference symbol. Everything typed with this class is also typed with that class.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#LayoutIdentifierMention`
- **Sub class of:**
    - [Drawing element](#DrawingElement)
    - `adsym:LayoutIdentifierMention`

### Legend {#Legend}

A region of a drawing that explains the symbols used on it, each beside the text that says what it means.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Legend`
- **Sub class of:** [MetadataContainer](#MetadataContainer)
- **isComputerVisionLabel:** true

*Example images:*

![Legend — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Legend_01.png)

### MetadataContainer {#MetadataContainer}

A supporting visual region on a drawing, such as the title block or a legend.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#MetadataContainer`
- **Comment:** Renamed from :Metadata to avoid confusion with semantic metadata properties on [DrawingSheet](#DrawingSheet). Every container (the title block, a revision table, a legend, a key plan, a note) may carry a [BoundingBox](adiro_geometry.md#BoundingBox), its region on the page, which what is read from it is located by ([adgeom:hasBoundingBox](adiro_geometry.md#hasBoundingBox)); each subclass inherits this.
- **Restrictions:** [`adgeom:hasBoundingBox`](adiro_geometry.md#hasBoundingBox) min 0 [`adgeom:BoundingBox`](adiro_geometry.md#BoundingBox)
- **isComputerVisionLabel:** false

### Note {#Note}

Superclass for annotations on a drawing that are not part of the drawing geometry, including textual notes and images.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Note`
- **Sub class of:** [MetadataContainer](#MetadataContainer)
- **isComputerVisionLabel:** true

### Orientation {#OrientationValue}

The orientation of a view, given with [hasOrientation](#hasOrientation); its values are [Horizontal](#Horizontal), [Vertical](#Vertical) and [Undefined](#Undefined).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#OrientationValue`
- **One of:**
    - [Undefined](#Undefined)
    - [Horizontal](#Horizontal)
    - [Vertical](#Vertical)
- **isComputerVisionLabel:** false

### Perspective {#Perspective}

A three-dimensional pictorial view of a building or assembly showing depth and spatial relationships, used where orthographic views cannot convey form.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Perspective`
- **Sub class of:** [Layout content type](#LayoutContentType)
- **isComputerVisionLabel:** true

*Example images:*

![Perspective — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Perspective_01.png)

### Plan {#Plan}

A horizontal cut through a building viewed from above, showing the arrangement of spaces, walls, doors, and openings at a given floor level.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Plan`
- **Sub class of:** [Layout content type](#LayoutContentType)
- **isComputerVisionLabel:** true

*Example images:*

![Plan — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Plan_01.png)

### Project {#Project}

A project under which [DrawingSheet](#DrawingSheet)s are grouped.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Project`
- **isComputerVisionLabel:** false

### Purpose Of Issue {#PurposeOfIssue}

What an issue of a drawing is for, such as planning, tender or construction, as a code from a code list.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#PurposeOfIssue`
- **Comment:** Not a stage: the same purpose can be issued at more than one stage, and a tender can be issued at RIBA Stage 3 or [Stage](#Stage) 4. Not a status: a purpose says what the issue is for, a status how far it may be relied on. ADIRO defines the [PurposeOfIssueScheme](#PurposeOfIssueScheme), since no standard code list of purposes exists; a project with purposes of its own records them as a [skos:ConceptScheme](#ConceptScheme) of its own, in its own namespace, whose concepts are typed PurposeOfIssue (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Sub class of:** `skos:Concept`
- **isComputerVisionLabel:** false

### Reference expression {#ReferenceExpression}

Deprecated: use ReferenceExpression of adiro_drawing_symbology, the class that replaces it, defined in the module that holds the reference symbol. Everything typed with this class is also typed with that class.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ReferenceExpression`
- **Sub class of:**
    - [Drawing element](#DrawingElement)
    - `adsym:ReferenceExpression`

### Revision table {#RevisionTable}

A table recording the documented change history of the drawing, with columns for revision number, date, and description of each amendment.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RevisionTable`
- **Comment:** Corresponds to the revision table of ISO 9431:1990 §5.2.6. Corresponds to the revision (issue) block of A/E/C Graphics Standard 2.2:2023 §7.3 (revision (issue) block), which has no approval column.
- **Sub class of:** [MetadataContainer](#MetadataContainer)
- **isComputerVisionLabel:** true

*Example images:*

![Revision table — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/RevisionTable_01.png)

### Section {#Section}

A layout content type: a view of a building or assembly cut by a plane, showing what lies on and beyond the cut.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Section`
- **Comment:** Has a required property of orientation, which can be vertical or horizontal. Corresponds to a cut in ISO 128-3:2022 §3.1, which shows the outlines in the cutting plane and those beyond it; §3.2 calls a section only what lies in the cutting plane. Not the cross-section of a structural member ([SectionShape](adiro_discipline_core.md#SectionShape)). Close to the section of A/E/C Graphics Standard 2.2:2023 §4.2.4.3 (section indicator symbol), which points to a section shown on a sections sheet.
- **Sub class of:** [Layout content type](#LayoutContentType)
- **Restrictions:** [hasOrientation](#hasOrientation) exactly 1 [Orientation](#OrientationValue)
- **isComputerVisionLabel:** true

*Example images:*

![Section — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Section_01.png)

### Stage {#Stage}

A work stage of a project in a plan of work, such as RIBA Plan of Work 2020 Stage 4, Technical Design, as a code from a code list.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Stage`
- **Comment:** A drawing prints the stage at which it was issued, in a field of its own or within another value ('RIBA Stage 3, Planning'). Each stage is a skos:Concept in the scheme of its plan of work (skos:inScheme), with its rank in that plan ([stageRank](#stageRank)), so 'Stage 3' of two plans of work stays two values. ADIRO defines the [RIBAPlanOfWork2020StageScheme](#RIBAPlanOfWork2020StageScheme), the [HOAI2021WorkStageScheme](#HOAI2021WorkStageScheme) of German practice and the [AIAPhaseScheme](#AIAPhaseScheme) of US practice, whose stages are each linked with skos:closeMatch to one RIBA stage, so stages of different plans of work can be compared (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/466); a project whose drawings use another plan of work (an earlier RIBA plan, a client's project framework, another country's work stages) records it as a [skos:ConceptScheme](#ConceptScheme) of its own, in its own namespace, whose concepts are typed Stage and carry their rank (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Sub class of:** `skos:Concept`
- **isComputerVisionLabel:** false

### Standalone sheet reference {#StandaloneSheetReference}

Deprecated: use [StandaloneDrawingReference](adiro_drawing_symbology.md#StandaloneDrawingReference) of adiro_drawing_symbology, the class that replaces it under a name that says drawing, not sheet, defined in the module that holds the reference symbol. Everything typed with this class is also typed with that class.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#StandaloneSheetReference`
- **Sub class of:**
    - [Drawing identifier mention](#DrawingIdentifierMention)
    - [Reference expression](#ReferenceExpression)
    - [`adsym:StandaloneDrawingReference`](adiro_drawing_symbology.md#StandaloneDrawingReference)

### StatusCode {#StatusCode}

The status or suitability of an issue of a drawing: how far the issue may be relied on, or what review it awaits, as a code from a code list.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#StatusCode`
- **Comment:** For example, S2 (suitable for information) of the UK National Annex suitability codes, or For Comment of the [ReviewStateScheme](#ReviewStateScheme). It is neither the stage of the project ([Stage](#Stage)) nor what the issue is for ([PurposeOfIssue](#PurposeOfIssue)): 'Issued for Construction' is a purpose of issue. Each value is a skos:Concept in the scheme of its code list (skos:inScheme), so a code printed alike in two conventions stays two values. ADIRO defines the [UKNationalAnnex2021SuitabilityScheme](#UKNationalAnnex2021SuitabilityScheme) and the ReviewStateScheme; a project whose drawings use another code list records it as a [skos:ConceptScheme](#ConceptScheme) of its own, in its own namespace, whose concepts are typed StatusCode. Re-scoped, keeping its IRI, when stage and purpose of issue became values of their own; its examples were purposes of issue before (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Sub class of:** `skos:Concept`
- **isComputerVisionLabel:** false

### Table {#Table}

A table containing structured information, for example a schedule of elements.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Table`
- **Comment:** ISO 7519:2025 §4.2 lists a drawing of schedules and lists among its drawing types, which classify a whole drawing; a Table is one layout on a drawing, which may carry other layouts beside it. Close to the schedule (or table) of A/E/C Graphics Standard 2.2:2023 §6.1 (schedule), which gives further information about items in the drawing set.
- **Sub class of:** [Layout content type](#LayoutContentType)
- **isComputerVisionLabel:** true

*Example images:*

![Table — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Table_01.png)

### Text {#TextualNote}

A free-form block of text, such as numbered lists or paragraphs, containing general requirements, assumptions, or keyed notes that apply to the drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#TextualNote`
- **Sub class of:** [Note](#Note)
- **isComputerVisionLabel:** true

*Example images:*

![Text — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/TextualNote_01.png)

### Titleblock {#Titleblock}

The region of a drawing that prints the information about the drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Titleblock`
- **Comment:** For example, it prints the project name, the drawing title and the drawing number. May itself contain a [KeyPlan](#KeyPlan), [Legend](#Legend) or [RevisionTable](#RevisionTable), which are commonly printed inside the title-block strip rather than standing alone on the page; all three are optional, and each may alternatively be contained directly by the [DrawingSheet](#DrawingSheet). Corresponds to the title block of ISO 9431:1990 cl. 3; ISO 7200:2004 specifies its data fields. ISO 5457:1999 §4.1, as amended by ISO 5457:1999/Amd 1:2010, specifies the position of the title block on the drawing sheet. Corresponds to the title block area of A/E/C Graphics Standard 2.2:2023 §2.1.6 (title block area), which divides it into five blocks.
- **Sub class of:** [MetadataContainer](#MetadataContainer)
- **Restrictions:**
    - [contains](#contains) min 0 [Key Plan](#KeyPlan)
    - [contains](#contains) min 0 [Legend](#Legend)
    - [contains](#contains) min 0 [Revision table](#RevisionTable)
- **isComputerVisionLabel:** true

*Example images:*

![Titleblock — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Titleblock_01.png)

![Titleblock — example](https://w3id.org/adiro/adiro_drawing_metadata/exampleImage/Titleblock_02.png)

## Object Properties

### asserts client {#assertsClient}

The organisation commissioning the work — the client or employer — as named by this title block.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#assertsClient`
- **Comment:** Universal on AEC title blocks and absent from ISO 7200, which provides only a legal-owner field. Distinct from [assertsOriginator](#assertsOriginator), which names the organisation that produced the drawing: on an in-house drawing both may print the same name, so the distinction is carried by the property, not by the value. Corresponds to the client of ISO 19650-1:2018 §3.2.5. The owner entry of A/E/C Graphics Standard 2.2:2023 §2.1.9 (owner) names the issuing agency that owns the information; that agency is the client only where it also commissioned the work.
- **Domain:** [Titleblock](#Titleblock)
- **Range:** [`adprov:Organisation`](adiro_provenance.md#Organisation)
- **extraction hint:** Often the most prominent organisation name on the sheet, sometimes a logo rather than text. Frequently in its own cell above or beside the originator's block.

### asserts metadata for {#assertsMetadataFor}

Links a titleblock region to the drawing whose metadata it asserts.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#assertsMetadataFor`
- **Comment:** Range is [DrawingSheet](#DrawingSheet) rather than a separate Document class: the drawing is the unit UC-01 established as searchable, and introducing a competing Document class would deepen an unresolved placement question rather than settle it.
- **Domain:** [Titleblock](#Titleblock)
- **Range:** [Drawing Sheet](#DrawingSheet)
- **extraction hint:** Not extracted. Asserted by the pipeline when a titleblock region is detected on a sheet.

### asserts originator {#assertsOriginator}

The organisation that produced the drawing, as named by this title block.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#assertsOriginator`
- **Comment:** It is the originator in ISO 19650-2 terms, and one segment of the information-container identifier. This is the practice or consultancy whose name and logo appear as author of the drawing. Distinct from [assertsClient](#assertsClient), which names who commissioned the work. It is not the legal owner of ISO 7200:2004 §5.1.2, which names who owns the document. Close to the design firm entry of A/E/C Graphics Standard 2.2:2023 §2.1.9 (design firm), which may be left blank for in-house design.
- **Domain:** [Titleblock](#Titleblock)
- **Range:** [`adprov:Organisation`](adiro_provenance.md#Organisation)
- **extraction hint:** Usually the organisation whose logo sits in or beside the title block, and whose code appears in the drawing-number originator segment.

### assertsPackage {#assertsPackage}

The drawing package this title block names, when it names one: a claim read off the printed region.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#assertsPackage`
- **Comment:** It is a claim of the same kind as [assertsProject](#assertsProject). Optional: a title block may or may not name a package, so there is no cardinality. The fact that a drawing is filed in a package is [belongsToPackage](#belongsToPackage); the two can differ, and the difference is what a query can report.
- **Domain:** [Titleblock](#Titleblock)
- **Range:** [DrawingPackage](#DrawingPackage)
- **extraction hint:** Present on some title blocks only: a package, volume or submission cell, often next to the project. Do not invent one when the cell is absent.

### assertsProject {#assertsProject}

The project this title block names: a claim read off the printed region.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#assertsProject`
- **Comment:** It is a claim of the same kind as [assertsClient](#assertsClient). The fact that a drawing is filed under a project is [belongsToProject](#belongsToProject); the two can differ (a drawing filed under another project than its title block names), and the difference is what a query can report.
- **Domain:** [Titleblock](#Titleblock)
- **Range:** [Project](#Project)
- **extraction hint:** The project cell of the title block, a name, a number or both; the same project is named on every drawing of the project.

### assertsRevision {#assertsRevision}

A revision that this revision table lists: a claim read off the printed table, one link per row, so a table listing revisions A, B and C asserts three.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#assertsRevision`
- **Comment:** It does not say which revision is the latest, and it does not replace [hasRevision](#hasRevision), which states that a drawing has the revision; assertsRevision records which printed table a revision was read from. Reach the table from a revision with the inverse path ^assertsRevision.
- **Domain:** [Revision table](#RevisionTable)
- **Range:** [DrawingRevision](#DrawingRevision)
- **extraction hint:** One assertion per row of the table. Do not infer the latest revision from the order of the rows: it differs between drawings.

### belongsToPackage {#belongsToPackage}

Associates a [DrawingSheet](#DrawingSheet) with the [DrawingPackage](#DrawingPackage) it belongs to.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#belongsToPackage`
- **Domain:** [Drawing Sheet](#DrawingSheet)
- **Range:** [DrawingPackage](#DrawingPackage)

### belongsToProject {#belongsToProject}

Associates a [DrawingSheet](#DrawingSheet) with the [Project](#Project) it belongs to.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#belongsToProject`
- **Domain:** [Drawing Sheet](#DrawingSheet)
- **Range:** [Project](#Project)

### contains {#contains}

Direct containment: indicates physical containment of something within a parent thing, or the containment of a text part within a text expression.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#contains`
- **Comment:** For example, an object in a box, or a drawing-identifier mention inside an inline reference. Min cardinality 0 by default (can contain).
- **Domain:** `owl:Thing`
- **Range:** `owl:Thing`

### denotesDrawingSheet {#denotesDrawingSheet}

The drawing that a reference in a drawing names. Deprecated: a sub-property of denotesDrawingSheet of adiro_drawing_symbology, which replaces it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#denotesDrawingSheet`
- **Comment:** Deprecated: use denotesDrawingSheet of adiro_drawing_symbology, the property that replaces it, defined in the module that holds the reference symbol. A statement made with this property is also a statement of that property.
- **Sub property of:** [denotesDrawingSheet](#denotesDrawingSheet)
- **Domain:** [Drawing identifier mention](#DrawingIdentifierMention)
- **Range:** [Drawing Sheet](#DrawingSheet)

### denotesDrawingSheet {#denotesDrawingSheet}

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#denotesDrawingSheet`

### hasLayout {#hasLayout}

Named containment: a [DrawingSheet](#DrawingSheet) contains one or more [Layout](#Layout)s.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#hasLayout`
- **Sub property of:** [contains](#contains)
- **Domain:** [Drawing Sheet](#DrawingSheet)
- **Range:** [Layout](#Layout)

### hasLayoutContentType {#hasLayoutContentType}

Named characterisation: a [Layout](#Layout) has exactly one [LayoutContentType](#LayoutContentType).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#hasLayoutContentType`
- **Sub property of:** [hasProperty](#hasProperty)
- **Domain:** [Layout](#Layout)
- **Range:** [Layout content type](#LayoutContentType)

### hasOrientation {#hasOrientation}

The orientation (an [OrientationValue](#OrientationValue)) of a layout's view, for the content types where it applies.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#hasOrientation`
- **Comment:** It applies, for example, to a section or a detail.
- **Domain:** ([Section](#Section) or [Detail](#Detail))
- **Range:** [Orientation](#OrientationValue)

### hasProperty {#hasProperty}

Subject is characterised by a property, or quality.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#hasProperty`
- **Comment:** Used for example to indicate qualitative things like 'it is vertical' or 'it has a colour blue'.
- **Domain:** `owl:Thing`
- **Range:** `owl:Thing`

### hasPurposeOfIssue {#hasPurposeOfIssue}

What a [DrawingRevision](#DrawingRevision) was issued for: a [PurposeOfIssue](#PurposeOfIssue), such as planning, tender or construction.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#hasPurposeOfIssue`
- **Comment:** One of the three values a revision is issued with, beside its stage ([hasStage](#hasStage)) and its status ([hasStatusCode](#hasStatusCode)). A purpose says what the issue is for, a status how far it may be relied on or what review it awaits; a construction issue is a purpose. Recorded on the revision, since it changes from one issue to the next (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Sub property of:** [hasProperty](#hasProperty)
- **Domain:** [DrawingRevision](#DrawingRevision)
- **Range:** [Purpose Of Issue](#PurposeOfIssue)

### hasRevision {#hasRevision}

A [DrawingSheet](#DrawingSheet) compositionally contains its [DrawingRevision](#DrawingRevision)s.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#hasRevision`
- **Comment:** To navigate from a revision back to its drawing, use the SPARQL inverse path ^admeta:hasRevision - ADIRO declares no named inverse properties and no owl:inverseOf axioms (see GitHub issue #21).
- **Sub property of:** [contains](#contains)
- **Domain:** [Drawing Sheet](#DrawingSheet)
- **Range:** [DrawingRevision](#DrawingRevision)

### hasStage {#hasStage}

The work stage of the project at which a [DrawingRevision](#DrawingRevision) was issued: a [Stage](#Stage) from a plan of work, such as RIBA Plan of Work 2020 Stage 4.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#hasStage`
- **Comment:** One of the three values a revision is issued with, beside its purpose of issue ([hasPurposeOfIssue](#hasPurposeOfIssue)) and its status ([hasStatusCode](#hasStatusCode)). A stage is not a purpose: the same purpose, such as a tender, can be issued at more than one stage. Recorded on the revision, not on the drawing, because it changes from one issue to the next; a drawing's current stage is that of its latest revision (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Sub property of:** [hasProperty](#hasProperty)
- **Domain:** [DrawingRevision](#DrawingRevision)
- **Range:** [Stage](#Stage)

### hasStatusCode {#hasStatusCode}

The status or suitability a [DrawingRevision](#DrawingRevision) was issued with: a [StatusCode](#StatusCode) from a code list, such as a suitability code of the UK National Annex or a review state.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#hasStatusCode`
- **Comment:** One of the three values a revision is issued with, beside its stage ([hasStage](#hasStage)) and its purpose of issue ([hasPurposeOfIssue](#hasPurposeOfIssue)); a title block may print any of them, in one field or in several, and the code list a printed value is found in decides which of the three it is (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263). Its domain and range are unchanged.
- **Sub property of:** [hasProperty](#hasProperty)
- **Domain:** [DrawingRevision](#DrawingRevision)
- **Range:** [StatusCode](#StatusCode)

### inlineReferencesLayout {#inlineReferencesLayout}

The layout that a reference placed in the running text of a drawing names. Deprecated: a sub-property of inlineReferencesLayout of adiro_drawing_symbology.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#inlineReferencesLayout`
- **Comment:** Deprecated: use [referencesLayout](adiro_drawing_symbology.md#referencesLayout) of adiro_drawing_symbology. This property is a sub-property of inlineReferencesLayout of that module, which is itself deprecated into referencesLayout (see GitHub issue #343), so a statement made with it is also a statement of referencesLayout.
- **Sub property of:** [inlineReferencesLayout](#inlineReferencesLayout)
- **Domain:** [Inline layout and sheet reference](#InlineLayoutSheetReference)
- **Range:** [Layout](#Layout)

### inlineReferencesLayout {#inlineReferencesLayout}

- **IRI:** `https://w3id.org/adiro/adiro_drawing_symbology#inlineReferencesLayout`

### isApprovedBy {#isApprovedBy}

The Person who approved a drawing or a revision of it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#isApprovedBy`
- **Comment:** On a [DrawingSheet](#DrawingSheet) it is the person the drawing names as having approved it; on a [DrawingRevision](#DrawingRevision) it is the person who approved that revision, who can differ from the one named for the drawing. No cardinality: a drawing may name several people and an extraction may find none, so a drawing with no recorded person is reported by a data-validation check, not by an OWL axiom (see GitHub issue #179). Corresponds to ISO 7200:2004 §5.3.4 (approval person). A/E/C Graphics Standard 2.2:2023 differs for a revision: its revision block (§7.3) has no approval column.
- **Domain:** ([Drawing Sheet](#DrawingSheet) or [DrawingRevision](#DrawingRevision))
- **Range:** [`adprov:Person`](adiro_provenance.md#Person)

### isAuthoredBy {#isAuthoredBy}

The Person who authored a drawing or a revision of it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#isAuthoredBy`
- **Comment:** On a [DrawingSheet](#DrawingSheet) it is the person the drawing names as having drawn it; on a [DrawingRevision](#DrawingRevision) it is the person who authored that revision, who can differ from the one named for the drawing. A drawing that records no author of its own is read as authored by the authors of its revisions (the property path isAuthoredBy | [hasRevision](#hasRevision)/isAuthoredBy); this is a reading convention, not an entailment, so a drawing that records its own author keeps just that author. No cardinality: a drawing may name several people and an extraction may find none, so a drawing with no recorded person is reported by a data-validation check, not by an OWL axiom (see GitHub issue #179). Corresponds to ISO 7200:2004 §5.3.5 (creator). For a DrawingSheet, also corresponds to A/E/C Graphics Standard 2.2:2023 §2.1.9 (drawn by). That standard has a separate designed-by entry.
- **Domain:** ([Drawing Sheet](#DrawingSheet) or [DrawingRevision](#DrawingRevision))
- **Range:** [`adprov:Person`](adiro_provenance.md#Person)

### isCheckedBy {#isCheckedBy}

The Person who checked a drawing or a revision of it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#isCheckedBy`
- **Comment:** On a [DrawingSheet](#DrawingSheet) it is the person the drawing names as having checked it; on a [DrawingRevision](#DrawingRevision) it is the person who checked that revision, who can differ from the one named for the drawing. No cardinality: a drawing may name several people and an extraction may find none, so a drawing with no recorded person is reported by a data-validation check, not by an OWL axiom (see GitHub issue #179). ISO 7200:2004 defines no separate checker field. Under §5.3.4, specialists who checked the document may be identified in the title block or elsewhere in the document. A/E/C Graphics Standard 2.2:2023 §2.1.9 (checked by) has an entry for the person who verified the sheet against the design intent.
- **Domain:** ([Drawing Sheet](#DrawingSheet) or [DrawingRevision](#DrawingRevision))
- **Range:** [`adprov:Person`](adiro_provenance.md#Person)

### isOnPage {#isOnPage}

The page of a file that a drawing is on (an [adprov:FilePage](adiro_provenance.md#FilePage)).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#isOnPage`
- **Comment:** One drawing can be on a page of several files (the PDF export, a scan, an earlier version) and one file holds many drawings, so the page belongs to this link, not to the drawing and not to the file. The coordinate frames that read the page are reached with the inverse path ^[describesPage](adiro_geometry.md#describesPage) of adiro_geometry (ADIRO declares no named inverse properties).
- **Domain:** [Drawing Sheet](#DrawingSheet)
- **Range:** [`adprov:FilePage`](adiro_provenance.md#FilePage)

## Datatype Properties

### assertsCrossReferenceNumber {#assertsCrossReferenceNumber}

A second (or third) identifier the title block prints for the same drawing, issued by a system other than the one [drawingIdentifier](#drawingIdentifier) is read from — a design-team-internal number, a client/EDMS document number, or a sketch/site-advice reference.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#assertsCrossReferenceNumber`
- **Comment:** Stored whole and verbatim, not parsed into segments; which system issued it is not modelled as a controlled vocabulary here, so that distinction is carried by [extractionHint](#extractionHint) only.
- **Domain:** [Titleblock](#Titleblock)
- **Range:** `xsd:string`
- **extraction hint:** A second coded number near or below the primary drawing number, often prefixed by the issuing system's initials (e.g. a sketch/site-advice code, or an EDMS platform's own document ID). Do not conflate with drawingIdentifier — capture only when a sheet prints more than one numbering system.

### drawingIdentifier {#drawingIdentifier}

The identifier of a drawing, e.g. 'ST-201'.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#drawingIdentifier`
- **Comment:** Also known as 'drawing number'. Corresponds to the identification number of ISO 7200:2004 §5.1.3, which identifies a document rather than a drawing. Also corresponds to the sheet identifier of A/E/C Graphics Standard 2.2:2023 §2.1.11 (sheet identifier), which combines a discipline designator, a sheet type designator and a sheet sequence number. ADIRO accepts any numbering scheme.
- **Domain:** [Drawing Sheet](#DrawingSheet)
- **Range:** `xsd:string`
- **isComputerVisionLabel:** true

### drawingScale {#drawingScale}

The scale of a [DrawingSheet](#DrawingSheet) as a whole, e.g. '1:50', or a note such as 'NTS' or 'As shown'.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#drawingScale`
- **Comment:** It is most often printed in the title block, and can also appear in a general note or another area outside any layout. It is the drawing's nominal or predominant scale, not a claim about every layout on it: where a [Layout](#Layout) prints its own scale, that [layoutScale](#layoutScale) is the more specific value for that drawing. A layout's scale is not copied into drawingScale, because a drawing can gain layouts and the scale of one of them would then no longer describe the drawing. A sub-property of [hasScale](#hasScale), so every drawingScale value is also a hasScale value of the drawing.
- **Sub property of:** [hasScale](#hasScale)
- **Domain:** [Drawing Sheet](#DrawingSheet)
- **Range:** `xsd:string`
- **extraction hint:** Most often read from the title block, in the cell captioned 'Scale' (German 'Maßstab'), sometimes given together with the sheet size ('1:50 @ A1'). It can also be printed in a general note or another area outside any layout (for example 'ALL DRAWINGS 1:50 UNLESS NOTED'); decide from the context that it applies to the sheet as a whole. Capture only the scale ('1:50'); where it prints 'NTS' or 'As shown' instead of a ratio, capture that verbatim. A scale printed beside an individual drawing is that layout's layoutScale, not this, and is not repeated here.
- **isComputerVisionLabel:** true

### drawingTitle {#drawingTitle}

The title of a drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#drawingTitle`
- **Comment:** Corresponds to ISO 7200:2004 §5.2.2 (title). Also corresponds to the sheet title of A/E/C Graphics Standard 2.2:2023 §2.1.10 (sheet title).
- **Domain:** [Drawing Sheet](#DrawingSheet)
- **Range:** `xsd:string`
- **isComputerVisionLabel:** true

### hasScale {#hasScale}

Scale notation, e.g. '1:50'.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#hasScale`
- **Comment:** Applies to a [DrawingSheet](#DrawingSheet) where one scale governs the whole drawing, and to a [Layout](#Layout) where the drawing carries several layouts at different scales — a detail at 1:5 beside a plan at 1:100 is ordinary. Where a Layout carries its own value it is the more specific one and describes that layout; the drawing-level value, where both are present, is the drawing's nominal or predominant scale rather than a claim about every layout on it.
- **Domain:** ([Drawing Sheet](#DrawingSheet) or [Layout](#Layout))
- **Range:** `xsd:string`

### issueDate {#issueDate}

The date a drawing or a revision of it was issued, as printed: a full date is an xsd:date, and a month and year printed with no day is an xsd:gYearMonth, never completed with a day.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#issueDate`
- **Comment:** On a [DrawingSheet](#DrawingSheet) it is the date the title block prints for the drawing (the date of its current issue); on a [DrawingRevision](#DrawingRevision) it is the date that revision was issued. It is also the date authored: ADIRO has no separate authoring-date property. Corresponds to ISO 7200:2004 §5.1.5 (date of issue). A/E/C Graphics Standard 2.2:2023 differs: the issue date of its management block (§2.1.9) is the month and year the project goes to advertisement, and the date of its revision block (§7.3) is the month and year a change was released; such a date is recorded as an xsd:gYearMonth, such as '2014-10'. A month is an interval: compared with a full date, it is after that date only when the whole month is, and a month that contains the date may or may not be after it (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424). Neither xsd:date nor xsd:gYearMonth is in the OWL 2 datatype map: a reasoner accepts their values, and an OWL 2 DL profile check reports every such data value.
- **Domain:** ([Drawing Sheet](#DrawingSheet) or [DrawingRevision](#DrawingRevision))
- **Range:** (`xsd:date` or `xsd:gYearMonth`)

### layoutIdentifier {#layoutIdentifier}

Identifier for a [Layout](#Layout) within its parent [DrawingSheet](#DrawingSheet).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#layoutIdentifier`
- **Comment:** Also known as 'layout number'. Typically a small integer or letter ('1', '2', 'A'), or a sheet-grid coordinate such as 'B3'. Corresponds to the designation of a view in ISO 128-3:2022 §4.1, a capital letter repeated at the reference and above the view. Also corresponds to the drawing block title identification of A/E/C Graphics Standard 2.2:2023 §4.2.3.1: the row letter and column number of the sheet-grid intersection at the lower left corner of the drawing block.
- **Domain:** [Layout](#Layout)
- **Range:** `xsd:string`
- **isComputerVisionLabel:** true

### layoutScale {#layoutScale}

The scale printed in an individual [Layout](#Layout)'s own caption, e.g. '1:5', or a note such as 'NTS' or 'As shown'.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#layoutScale`
- **Comment:** A typical case is a detail at '1:5' on a drawing whose plan is drawn at 1:100. Where a [Layout](#Layout) carries one, it is the more specific value and describes that layout; the drawing-level [drawingScale](#drawingScale) is only the drawing's nominal scale. Where a Layout prints no scale, no layoutScale is recorded: it is left empty, not filled from the drawing. A sub-property of [hasScale](#hasScale), so every layoutScale value is also a hasScale value of the layout. Corresponds to ISO 7519:2025 §4.1.3, which asks that each view state its scale. Also corresponds to the text scale below the drawing block title line of A/E/C Graphics Standard 2.2:2023 §4.2.3.3 (text scale), which gives 'SCALE: NTS' for a drawing not drawn to scale.
- **Sub property of:** [hasScale](#hasScale)
- **Domain:** [Layout](#Layout)
- **Range:** `xsd:string`
- **extraction hint:** Printed beside its layout rather than in the title block, usually at the end of the caption line after the title ('3  MULLION HEAD  1:5') or on a line beneath it ('SCALE 1:5'). Capture only the scale: that caption decomposes across three properties on the same Layout — layoutIdentifier '3', layoutTitle 'MULLION HEAD', layoutScale '1:5'. Where the caption prints 'NTS' or 'As shown' instead of a ratio, capture that verbatim; where it prints no scale, record nothing. Do not confuse with drawingScale, the scale of the sheet as a whole, and do not repeat this value there.
- **isComputerVisionLabel:** true

### layoutTitle {#layoutTitle}

The caption naming an individual [Layout](#Layout), distinct from the drawing-level [drawingTitle](#drawingTitle).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#layoutTitle`
- **Comment:** A drawing routinely carries several layouts — details, sections, plans at different scales — each with its own printed title such as 'Mullion Head Detail' or 'Ground Floor Plan'. Pairs with [layoutIdentifier](#layoutIdentifier) as title-to-number: the identifier says which layout, this says what it depicts. Corresponds to the title text of the drawing block title of A/E/C Graphics Standard 2.2:2023 §4.2.3.
- **Domain:** [Layout](#Layout)
- **Range:** `xsd:string`
- **extraction hint:** Printed adjacent to its layout rather than in the title block — usually directly beneath or above the drawing, often with the layout number and scale in the same caption line ('3  MULLION HEAD  1:5'). Capture only the descriptive part: that caption decomposes across three properties on the same Layout — layoutIdentifier '3', layoutTitle 'MULLION HEAD', layoutScale '1:5'. Do not confuse with drawingTitle, which is the single sheet-level title inside the title block.
- **isComputerVisionLabel:** true

### organisationName {#organisationName}

The name of an organisation as printed.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#organisationName`
- **Comment:** Parallels [personName](#personName). Verbatim: not normalised, expanded or translated at extraction time.
- **Domain:** [`adprov:Organisation`](adiro_provenance.md#Organisation)
- **Range:** `xsd:string`
- **extraction hint:** Transcribe exactly as printed, including any legal suffix.

### packageName {#packageName}

The name of a drawing package.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#packageName`
- **Comment:** Close to the volume of A/E/C Graphics Standard 2.2:2023 §2.2.4 (volume), an optional entry on the cover sheet for a contract with more than one volume of drawings.
- **Domain:** [DrawingPackage](#DrawingPackage)
- **Range:** `xsd:string`

### personName {#personName}

The name of a person.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#personName`
- **Domain:** [`adprov:Person`](adiro_provenance.md#Person)
- **Range:** `xsd:string`

### projectName {#projectName}

The name of a project.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#projectName`
- **Comment:** Close to the description of the project given in A/E/C Graphics Standard 2.2:2023 §2.1.10.
- **Domain:** [Project](#Project)
- **Range:** `xsd:string`

### projectNumber {#projectNumber}

The number that identifies a project.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#projectNumber`
- **Comment:** Close to the project identifier given in A/E/C Graphics Standard 2.2:2023 §2.1.10.
- **Domain:** [Project](#Project)
- **Range:** `xsd:string`

### refersToDrawingId {#refersToDrawingId}

References another Drawing by using a drawing identifier, like a drawing number.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#refersToDrawingId`
- **Domain:** [Text](#TextualNote)
- **Range:** `xsd:string`

### revisionCode {#revisionCode}

The code identifying a specific revision.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#revisionCode`
- **Comment:** For example, 'A', 'B' or 'P01'. Corresponds to the revision index of ISO 7200:2004 §5.1.4. The UK guidance on BS EN ISO 19650-2 illustrates preliminary revisions with P01, P02 and contractual revisions with C01, C02. Also corresponds to the mark of A/E/C Graphics Standard 2.2:2023 §7.3 (mark), which uses numbers for amendments and capital letters for modifications.
- **Domain:** [DrawingRevision](#DrawingRevision)
- **Range:** `xsd:string`

### sheetSize {#sheetSize}

Sheet size designation.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#sheetSize`
- **Comment:** For example, 'A1' or 'A0'. Named for the sheet of paper, which has a size; the printed fields of the drawing itself say 'drawing' ([drawingIdentifier](#drawingIdentifier), [drawingTitle](#drawingTitle), [drawingScale](#drawingScale)). 'Drawing size' is a synonym of this term, not a second term. Corresponds to ISO 7200:2004 §5.3.11 (paper size); the sizes are those of ISO 5457:1999 cl. 3. Also corresponds to the size entry of A/E/C Graphics Standard 2.2:2023 §2.1.9 (size).
- **Domain:** [Drawing Sheet](#DrawingSheet)
- **Range:** `xsd:string`

### stageRank {#stageRank}

The position of a [Stage](#Stage) in the order of its plan of work, a whole number that is larger for a later stage.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#stageRank`
- **Comment:** Ranks compare only within one code list (skos:inScheme): [Stage](#Stage) 4 of RIBA Plan of Work 2020 has rank 4, and a stage of another plan of work is not ordered against it. A rank makes 'issued at Stage 4 or later' a numeric filter, where an ordered collection would need a list to be walked (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263). A stage of a project's own code list carries a rank of its own when its order is known. To compare stages of two plans of work, a query follows the skos:closeMatch link of a stage to a stage of the RIBA Plan of Work 2020 and compares the rank of that stage, as UC-01's CQ 7.3 does (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/466).
- **Domain:** [Stage](#Stage)
- **Range:** `xsd:integer`

### statusLabel {#statusLabel}

The text a [StatusCode](#StatusCode) is printed as on a drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#statusLabel`
- **Comment:** For example, 'S2', 'IFC' or 'For Comment'. It belongs to the code, not to one drawing: a revision records its status as the [StatusCode](#StatusCode) ([hasStatusCode](#hasStatusCode)), and the code carries the text it is printed as. The status codes ADIRO defines carry their code as skos:notation and their meaning as skos:prefLabel; statusLabel records the printed text of a code of a project's own code list.
- **Domain:** [StatusCode](#StatusCode)
- **Range:** `xsd:string`

## Annotation Properties

### depiction {#depiction}

- **IRI:** `http://xmlns.com/foaf/0.1/depiction`

### example image {#exampleImage}

Links a class or relationship to an image that shows it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#exampleImage`
- **Comment:** The value is the absolute https IRI of an image file in the module's exampleImage folder (https://w3id.org/adiro/<module>/exampleImage/<LocalName>_NN.<ext>, NN being the two-digit order starting at 01). Carries no reasoning weight, but can be used by downstream consumers like machine-learning workflows or annotation tools. How to add an image: see https://w3id.org/adiro/contribute/example-images/
- **Sub property of:** [depiction](#depiction)
- **Range:** `xsd:anyURI`

### extraction hint {#extractionHint}

Free-text guidance for an information-extraction model on where and how a field typically appears on a drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#extractionHint`
- **Comment:** For example, adjacent captions, cell grouping or formatting. Consumed by the generated extraction profile, not by reasoning.
- **Range:** `xsd:string`

### isComputerVisionLabel {#isComputerVisionLabel}

When true, this class or datatype property can be used as a label by annotators in computer-vision annotation tooling; when false, it cannot.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#isComputerVisionLabel`
- **Comment:** A class label is a shape drawn around what the class depicts (solid contour in the diagram when true, dashed when false). A datatype-property label is a box drawn around the printed text of that field, such as a layout's title; the box belongs to the class that names the property in an owl:onProperty restriction, which is also how the property is reached from that class. Says nothing about other applications: it is named for the application it serves, and another application gets its own pair of annotations. Carries no reasoning weight.
- **Range:** `xsd:boolean`

### isComputerVisionOptionalLabel {#isComputerVisionOptionalLabel}

Presentation hint for computer-vision annotation tooling: when true, the class is presented apart from the required labels (on the trailing side of the label panel rather than the default leading side) and may be left out by annotators.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#isComputerVisionOptionalLabel`
- **Comment:** For example, a discipline picked as an attribute of a drawing rather than drawn as a shape. Independent of [isComputerVisionLabel](#isComputerVisionLabel). Named for the application it serves, like isComputerVisionLabel: another application gets its own pair of annotations. Carries no reasoning weight.
- **Range:** `xsd:boolean`

## Named Individuals

### Horizontal {#Horizontal}

An [OrientationValue](#OrientationValue): the view is taken on a horizontal plane.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Horizontal`
- **Type:** [Orientation](#OrientationValue)
- **isComputerVisionLabel:** true

### Undefined {#Undefined}

An [OrientationValue](#OrientationValue) for a view whose orientation is not specified.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Undefined`
- **Type:** [Orientation](#OrientationValue)
- **isComputerVisionLabel:** true

### Vertical {#Vertical}

An [OrientationValue](#OrientationValue): the view is taken on a vertical plane.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#Vertical`
- **Type:** [Orientation](#OrientationValue)
- **isComputerVisionLabel:** true

## Concepts

### AIA Phase Scheme {#AIAPhaseScheme}

The five phases of an architect's basic services in US practice, as the American Institute of Architects (AIA) names them, from schematic design to construction administration, as a code list of [Stage](#Stage)s.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#AIAPhaseScheme`
- **Comment:** Each phase carries its rank as [stageRank](#stageRank), 1 to 5 in the order of the phases, so 'issued at construction documents or later' compares ranks within this list. The phases have no numbers; US drawings print them by name or abbreviation (SD, DD, CD), often as the name of the set ('DD Set', 'Bid Set') in an 'Issued for' field. The AIA's owner-architect agreement of 2017 names the fourth phase procurement and the fifth construction, which are alternative labels here. Each phase is linked with skos:closeMatch to one stage of the [RIBAPlanOfWork2020StageScheme](#RIBAPlanOfWork2020StageScheme): schematic design to [Stage](#Stage) 2, design development to Stage 3, construction documents and bidding or negotiation to Stage 4, and construction administration to Stage 5. The pairs are ADIRO's judgement, stated by neither the AIA nor the RIBA Plan of Work. They are close matches, not exact ones: skos:exactMatch is transitive, so two phases close to Stage 4 would be made equal. A query that compares stages across plans of work follows the links explicitly, in either direction, since ADIRO's queries use no inference (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/466).
- **Scope note:** Cites the names of the phases of basic services in the AIA's standard owner-architect agreements (AIA Document B101); 'construction administration' is the name US practice gives the construction phase. The definitions are ADIRO's own words.

#### AIA Bidding Or Negotiation Phase {#AIABiddingOrNegotiationPhase}

The fourth phase of an architect's basic services in AIA practice, in which the owner is helped to obtain bids or negotiated proposals and to select a contractor.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#AIABiddingOrNegotiationPhase`
- **Type:** [Stage](#Stage)
- **In scheme:** [AIA Phase Scheme](#AIAPhaseScheme)
- **Preferred labels:** "Bidding or Negotiation" (en)
- **Alternative labels:** "Bidding" (en), "Procurement" (en)
- **closeMatch:** [RIBA 2020 Stage 4](#RIBA2020Stage4)
- **stageRank:** "4"

#### AIA Construction Administration Phase {#AIAConstructionAdministrationPhase}

The fifth phase of an architect's basic services in AIA practice, in which the architect administers the construction contract while the project is built.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#AIAConstructionAdministrationPhase`
- **Type:** [Stage](#Stage)
- **In scheme:** [AIA Phase Scheme](#AIAPhaseScheme)
- **Preferred labels:** "Construction Administration" (en)
- **Alternative labels:** "CA" (en), "Construction Phase" (en)
- **closeMatch:** [RIBA 2020 Stage 5](#RIBA2020Stage5)
- **stageRank:** "5"

#### AIA Construction Documents Phase {#AIAConstructionDocumentsPhase}

The third phase of an architect's basic services in AIA practice, in which the drawings and specifications the project is bid and built from are completed.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#AIAConstructionDocumentsPhase`
- **Type:** [Stage](#Stage)
- **In scheme:** [AIA Phase Scheme](#AIAPhaseScheme)
- **Preferred labels:** "Construction Documents" (en)
- **Alternative labels:** "CD" (en)
- **closeMatch:** [RIBA 2020 Stage 4](#RIBA2020Stage4)
- **stageRank:** "3"

#### AIA Design Development Phase {#AIADesignDevelopmentPhase}

The second phase of an architect's basic services in AIA practice, in which the approved scheme is developed, with its systems and materials fixed.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#AIADesignDevelopmentPhase`
- **Type:** [Stage](#Stage)
- **In scheme:** [AIA Phase Scheme](#AIAPhaseScheme)
- **Preferred labels:** "Design Development" (en)
- **Alternative labels:** "DD" (en)
- **closeMatch:** [RIBA 2020 Stage 3](#RIBA2020Stage3)
- **stageRank:** "2"

#### AIA Schematic Design Phase {#AIASchematicDesignPhase}

The first phase of an architect's basic services in AIA practice, in which the layout, scale and form of the project are set out for the owner's approval.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#AIASchematicDesignPhase`
- **Type:** [Stage](#Stage)
- **In scheme:** [AIA Phase Scheme](#AIAPhaseScheme)
- **Preferred labels:** "Schematic Design" (en)
- **Alternative labels:** "SD" (en)
- **closeMatch:** [RIBA 2020 Stage 2](#RIBA2020Stage2)
- **stageRank:** "1"

### HOAI 2021 Work Stage Scheme {#HOAI2021WorkStageScheme}

The nine work stages (Leistungsphasen) of the German fee regulation for architects and engineers, HOAI 2021, numbered 1 to 9, as a code list of [Stage](#Stage)s.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021WorkStageScheme`
- **Comment:** Each stage carries its number as skos:notation and its rank as [stageRank](#stageRank), equal to its number, so 'issued at LPH 5 or later' compares ranks within this list. German drawings print the stage as 'LPH 5', 'LP 5' or 'Leistungsphase 5', or by its name. The names are those the HOAI gives the stages for buildings and interiors; its other service profiles number their stages the same way and name some of them differently, and a stage of any profile is recorded with the stage of this list that has its number. A notation is unique only within its list: the numbers 1 to 7 are also those of the RIBA Plan of Work 2020 stages, so a bare stage number ('[Stage](#Stage) 3', '3') does not say which plan of work it belongs to. A consumer chooses the list from the context: the plan of work the project follows, a prefix printed with the number ('LPH', 'LP', 'RIBA') or the caption ('Leistungsphase'); a number whose list the context does not settle is not placed in a list and its assertion stays [Pending](adiro_provenance.md#Pending). Each stage is linked with skos:closeMatch to one stage of the [RIBAPlanOfWork2020StageScheme](#RIBAPlanOfWork2020StageScheme): LPH 1 to Stage 1, LPH 2 to Stage 2, LPH 3 and LPH 4 to Stage 3, LPH 5, LPH 6 and LPH 7 to Stage 4, LPH 8 to Stage 5 and LPH 9 to Stage 6. The pairs are ADIRO's judgement, stated by neither the HOAI nor the RIBA Plan of Work. They are close matches, not exact ones: skos:exactMatch is transitive, so LPH 3 and LPH 4, both close to Stage 3, would be made equal. A query that compares stages across plans of work follows the links explicitly, in either direction, since ADIRO's queries use no inference (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/466).
- **Scope note:** Cites the numbers and names of the work stages of the HOAI 2021 (Honorarordnung für Architekten und Ingenieure) for buildings and interiors; the English names and the definitions are ADIRO's own words.

#### HOAI 2021 LPH 1 {#HOAI2021LPH1}

Work stage 1 of the HOAI 2021, in which the task is clarified and what the client needs from the project is established.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021LPH1`
- **Type:** [Stage](#Stage)
- **In scheme:** [HOAI 2021 Work Stage Scheme](#HOAI2021WorkStageScheme)
- **Preferred labels:** "Grundlagenermittlung" (de)
- **Alternative labels:** "Establishing the Basis" (en), "LP 1" (de), "LPH 1" (de), "Leistungsphase 1" (de)
- **closeMatch:** [RIBA 2020 Stage 1](#RIBA2020Stage1)
- **notation:** "1"
- **stageRank:** "1"

#### HOAI 2021 LPH 2 {#HOAI2021LPH2}

Work stage 2 of the HOAI 2021, in which a first design is drawn up and its options are weighed.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021LPH2`
- **Type:** [Stage](#Stage)
- **In scheme:** [HOAI 2021 Work Stage Scheme](#HOAI2021WorkStageScheme)
- **Preferred labels:** "Vorplanung" (de)
- **Alternative labels:** "Preliminary Design" (en), "LP 2" (de), "LPH 2" (de), "Leistungsphase 2" (de)
- **closeMatch:** [RIBA 2020 Stage 2](#RIBA2020Stage2)
- **notation:** "2"
- **stageRank:** "2"

#### HOAI 2021 LPH 3 {#HOAI2021LPH3}

Work stage 3 of the HOAI 2021, in which the design is worked out in full, with its cost estimated.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021LPH3`
- **Type:** [Stage](#Stage)
- **In scheme:** [HOAI 2021 Work Stage Scheme](#HOAI2021WorkStageScheme)
- **Preferred labels:** "Entwurfsplanung" (de)
- **Alternative labels:** "Design Planning" (en), "Final Design" (en), "LP 3" (de), "LPH 3" (de), "Leistungsphase 3" (de)
- **closeMatch:** [RIBA 2020 Stage 3](#RIBA2020Stage3)
- **notation:** "3"
- **stageRank:** "3"

#### HOAI 2021 LPH 4 {#HOAI2021LPH4}

Work stage 4 of the HOAI 2021, in which the documents for the building permit and other public approvals are prepared and submitted.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021LPH4`
- **Type:** [Stage](#Stage)
- **In scheme:** [HOAI 2021 Work Stage Scheme](#HOAI2021WorkStageScheme)
- **Preferred labels:** "Genehmigungsplanung" (de)
- **Alternative labels:** "Approval Planning" (en), "LP 4" (de), "LPH 4" (de), "Leistungsphase 4" (de)
- **closeMatch:** [RIBA 2020 Stage 3](#RIBA2020Stage3)
- **notation:** "4"
- **stageRank:** "4"

#### HOAI 2021 LPH 5 {#HOAI2021LPH5}

Work stage 5 of the HOAI 2021, in which the drawings and details the building is constructed from are prepared.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021LPH5`
- **Type:** [Stage](#Stage)
- **In scheme:** [HOAI 2021 Work Stage Scheme](#HOAI2021WorkStageScheme)
- **Preferred labels:** "Ausführungsplanung" (de)
- **Alternative labels:** "Detailed Design" (en), "Execution Planning" (en), "LP 5" (de), "LPH 5" (de), "Leistungsphase 5" (de)
- **closeMatch:** [RIBA 2020 Stage 4](#RIBA2020Stage4)
- **notation:** "5"
- **stageRank:** "5"

#### HOAI 2021 LPH 6 {#HOAI2021LPH6}

Work stage 6 of the HOAI 2021, in which the quantities are taken off and the tender documents for the construction work are prepared.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021LPH6`
- **Type:** [Stage](#Stage)
- **In scheme:** [HOAI 2021 Work Stage Scheme](#HOAI2021WorkStageScheme)
- **Preferred labels:** "Vorbereitung der Vergabe" (de)
- **Alternative labels:** "Preparation of Contract Award" (en), "LP 6" (de), "LPH 6" (de), "Leistungsphase 6" (de)
- **closeMatch:** [RIBA 2020 Stage 4](#RIBA2020Stage4)
- **notation:** "6"
- **stageRank:** "6"

#### HOAI 2021 LPH 7 {#HOAI2021LPH7}

Work stage 7 of the HOAI 2021, in which the bids are compared and the client is helped to award the construction contracts.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021LPH7`
- **Type:** [Stage](#Stage)
- **In scheme:** [HOAI 2021 Work Stage Scheme](#HOAI2021WorkStageScheme)
- **Preferred labels:** "Mitwirkung bei der Vergabe" (de)
- **Alternative labels:** "Assistance with Contract Award" (en), "LP 7" (de), "LPH 7" (de), "Leistungsphase 7" (de)
- **closeMatch:** [RIBA 2020 Stage 4](#RIBA2020Stage4)
- **notation:** "7"
- **stageRank:** "7"

#### HOAI 2021 LPH 8 {#HOAI2021LPH8}

Work stage 8 of the HOAI 2021, in which the construction is supervised on site against the design and the contracts, and documented.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021LPH8`
- **Type:** [Stage](#Stage)
- **In scheme:** [HOAI 2021 Work Stage Scheme](#HOAI2021WorkStageScheme)
- **Preferred labels:** "Objektüberwachung – Bauüberwachung und Dokumentation" (de)
- **Alternative labels:** "Site Supervision and Documentation" (en), "Bauüberwachung" (de), "LP 8" (de), "LPH 8" (de), "Leistungsphase 8" (de), "Objektüberwachung" (de)
- **closeMatch:** [RIBA 2020 Stage 5](#RIBA2020Stage5)
- **notation:** "8"
- **stageRank:** "8"

#### HOAI 2021 LPH 9 {#HOAI2021LPH9}

Work stage 9 of the HOAI 2021, in which the completed building is inspected for defects before the warranty periods end.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#HOAI2021LPH9`
- **Type:** [Stage](#Stage)
- **In scheme:** [HOAI 2021 Work Stage Scheme](#HOAI2021WorkStageScheme)
- **Preferred labels:** "Objektbetreuung" (de)
- **Alternative labels:** "Project Aftercare" (en), "LP 9" (de), "LPH 9" (de), "Leistungsphase 9" (de)
- **closeMatch:** [RIBA 2020 Stage 6](#RIBA2020Stage6)
- **notation:** "9"
- **stageRank:** "9"

### Layout Field Scheme {#LayoutFieldScheme}

The kinds of field an extraction looks for in the caption of a layout: its number, its title and its scale; each member is an [adprov:AssertionKind](adiro_provenance.md#AssertionKind).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#LayoutFieldScheme`
- **Comment:** An extracted value is an [Assertion](adiro_provenance.md#Assertion) about the [Layout](#Layout) ([adprov:assertedAbout](adiro_provenance.md#assertedAbout)) that names its kind ([adprov:hasAssertionKind](adiro_provenance.md#hasAssertionKind)) and what it was read from ([adprov:hasSource](adiro_provenance.md#hasSource), the Layout whose caption prints it). Once accepted, the value is promoted to the property its kind maps to ([adprov:mapsToProperty](adiro_provenance.md#mapsToProperty)), whose domain is Layout. A scheme of its own, beside the [TitleblockFieldScheme](#TitleblockFieldScheme), for two reasons: a caption is not in the title block, so a different extraction looks for it; and a layout's title is printed under names a drawing's title also has ('drawing title', 'view title'), which one scheme with unique synonyms could not keep apart. UC-03 reads these values to build the index of the layouts a reference can target (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357).
- **Scope note:** Public content. Every name, synonym and example in this scheme is generic: standard AEC caption names, their common German equivalents, and example values that identify nothing.
- **Note:** Unique synonyms. Within this scheme, an alternative name (skos:altLabel) in a given language names at most one field kind, as in the [TitleblockFieldScheme](#TitleblockFieldScheme). A name may also name a kind of the TitleblockFieldScheme ('scale', 'drawing title', 'Maßstab'), so a printed name is matched to a kind within the scheme of the region read (skos:inScheme), never across all field kinds.

#### Layout Number Field {#LayoutNumberField}

The number or letter that identifies a layout within its drawing, as printed in the layout's caption.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#LayoutNumberField`
- **Comment:** Printed at the start of the caption line or in a circle beside it ('3  MULLION HEAD  1:5'); a reference to the layout prints the same number ('3/S601').
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Layout Field Scheme](#LayoutFieldScheme)
- **Preferred labels:** "Layout Number" (en)
- **Alternative labels:** "Detail No." (en), "Ref." (en), "detail number" (en), "view number" (en)
- **Examples:** "3", "A"
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [layoutIdentifier](#layoutIdentifier)

#### Layout Scale Field {#LayoutScaleField}

The scale printed in a layout's caption - a ratio such as 1:5, or a note such as NTS ('not to scale') or 'as shown'.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#LayoutScaleField`
- **Comment:** Promoted to [layoutScale](#layoutScale) on the [Layout](#Layout), never to [drawingScale](#drawingScale): the scale of the title block is the [ScaleField](#ScaleField). A layout that prints no scale gets no assertion of this kind with a value.
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Layout Field Scheme](#LayoutFieldScheme)
- **Preferred labels:** "Layout Scale" (en), "Maßstab" (de)
- **Alternative labels:** "NTS" (en), "as shown" (en), "scale" (en)
- **Examples:** "1:20", "1:5", "NTS"
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [layoutScale](#layoutScale)

#### Layout Title Field {#LayoutTitleField}

The descriptive title of a layout, as printed in its caption.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#LayoutTitleField`
- **Comment:** Distinct from the [DrawingTitleField](#DrawingTitleField) of the title block, which is the title of the drawing as a whole, although both are printed under names such as 'drawing title'.
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Layout Field Scheme](#LayoutFieldScheme)
- **Preferred labels:** "Layout Title" (en), "Zeichnungstitel" (de)
- **Alternative labels:** "detail title" (en), "drawing title" (en), "view title" (en)
- **Examples:** "Ground Floor Plan", "Mullion Head Detail"
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [layoutTitle](#layoutTitle)

### Purpose Of Issue Scheme {#PurposeOfIssueScheme}

ADIRO's code list of what an issue of a drawing is for: planning, building control or a permit, a statutory submission, tender, construction, manufacture, or the record of what was built.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#PurposeOfIssueScheme`
- **Comment:** No standard code list of purposes of issue exists, so ADIRO defines this one from the purposes title blocks print (the survey of https://github.com/BuroHappoldMachineLearning/ADIRO/issues/437). The purposes are not ordered: a tender can be issued before or after a planning application. Each purpose carries the phrases it is printed as (skos:altLabel), such as 'Issued for Construction' or 'IFC'.

#### Building Control Issue {#BuildingControlIssue}

An issue of a drawing for building control approval, or for a building permit.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#BuildingControlIssue`
- **Type:** [Purpose Of Issue](#PurposeOfIssue)
- **In scheme:** [Purpose Of Issue Scheme](#PurposeOfIssueScheme)
- **Preferred labels:** "Building Control" (en)
- **Alternative labels:** "Building Regulations" (en), "For Building Control" (en), "Issued for Permit" (en), "Permit" (en)

#### Construction Issue {#ConstructionIssue}

An issue of a drawing for the work to be built from it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ConstructionIssue`
- **Type:** [Purpose Of Issue](#PurposeOfIssue)
- **In scheme:** [Purpose Of Issue Scheme](#PurposeOfIssueScheme)
- **Preferred labels:** "Construction" (en)
- **Alternative labels:** "For Construction" (en), "IFC" (en), "Issued for Construction" (en)

#### Manufacture Issue {#ManufactureIssue}

An issue of a drawing for components to be manufactured or fabricated from it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ManufactureIssue`
- **Type:** [Purpose Of Issue](#PurposeOfIssue)
- **In scheme:** [Purpose Of Issue Scheme](#PurposeOfIssueScheme)
- **Preferred labels:** "Manufacture" (en)
- **Alternative labels:** "Fabrication" (en), "For Fabrication" (en), "For Manufacture" (en)

#### Planning Issue {#PlanningIssue}

An issue of a drawing for an application for planning permission.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#PlanningIssue`
- **Type:** [Purpose Of Issue](#PurposeOfIssue)
- **In scheme:** [Purpose Of Issue Scheme](#PurposeOfIssueScheme)
- **Preferred labels:** "Planning" (en)
- **Alternative labels:** "For Planning" (en), "Planning Application" (en), "Planning Submission" (en)

#### Record Issue {#RecordIssue}

An issue of a drawing that records the work as it was built.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RecordIssue`
- **Type:** [Purpose Of Issue](#PurposeOfIssue)
- **In scheme:** [Purpose Of Issue Scheme](#PurposeOfIssueScheme)
- **Preferred labels:** "Record" (en)
- **Alternative labels:** "As Built" (en), "As Constructed" (en), "Record Drawing" (en)

#### Statutory Submission Issue {#StatutorySubmissionIssue}

An issue of a drawing for a statutory application or approval other than planning permission and building control.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#StatutorySubmissionIssue`
- **Comment:** For example, an application for a consent of a highway or a utility authority.
- **Type:** [Purpose Of Issue](#PurposeOfIssue)
- **In scheme:** [Purpose Of Issue Scheme](#PurposeOfIssueScheme)
- **Preferred labels:** "Statutory Submission" (en)
- **Alternative labels:** "Statutory Application" (en), "Statutory Approval" (en)

#### Tender Issue {#TenderIssue}

An issue of a drawing for tender, or for bid, to price the work.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#TenderIssue`
- **Type:** [Purpose Of Issue](#PurposeOfIssue)
- **In scheme:** [Purpose Of Issue Scheme](#PurposeOfIssueScheme)
- **Preferred labels:** "Tender" (en)
- **Alternative labels:** "Bid" (en), "Bid Set" (en), "For Tender" (en), "IFT" (en), "Issued for Tender" (en)

### Review State Scheme {#ReviewStateScheme}

ADIRO's code list of the review states a drawing is issued with: preliminary, for information, for comment, for review, for approval, approved.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ReviewStateScheme`
- **Comment:** Review states recur at every stage and with every purpose, so they are statuses ([StatusCode](#StatusCode)), not stages. They are the statuses a drawing prints in words; a project that uses the UK National Annex suitability codes prints those instead ([UKNationalAnnex2021SuitabilityScheme](#UKNationalAnnex2021SuitabilityScheme)). The codes whose meaning is close to a review state are linked to it with skos:closeMatch, stated on the codes; the pairs are ADIRO's judgement (see UKNationalAnnex2021SuitabilityScheme).

#### Approved Status {#ApprovedStatus}

A review state: the issue has been approved.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ApprovedStatus`
- **Comment:** 'Approved for Construction' gives two values: this status, and the purpose of issue [ConstructionIssue](#ConstructionIssue).
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [Review State Scheme](#ReviewStateScheme)
- **Preferred labels:** "Approved" (en)

#### For Approval Status {#ForApprovalStatus}

A review state: the issue is submitted to be approved.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ForApprovalStatus`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [Review State Scheme](#ReviewStateScheme)
- **Preferred labels:** "For Approval" (en)
- **Alternative labels:** "IFA" (en), "Issued for Approval" (en)

#### For Comment Status {#ForCommentStatus}

A review state: the issue is shared for the recipients to comment on.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ForCommentStatus`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [Review State Scheme](#ReviewStateScheme)
- **Preferred labels:** "For Comment" (en)
- **Alternative labels:** "Issued for Comment" (en)

#### For Information Status {#ForInformationStatus}

A review state: the issue is shared for information, and no response is expected.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ForInformationStatus`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [Review State Scheme](#ReviewStateScheme)
- **Preferred labels:** "For Information" (en)
- **Alternative labels:** "IFI" (en), "Issued for Information" (en)

#### For Review Status {#ForReviewStatus}

A review state: the issue is shared to be reviewed.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ForReviewStatus`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [Review State Scheme](#ReviewStateScheme)
- **Preferred labels:** "For Review" (en)
- **Alternative labels:** "IFR" (en), "Issued for Review" (en)

#### Preliminary Status {#PreliminaryStatus}

A review state: the issue is a draft, not to be relied on.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#PreliminaryStatus`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [Review State Scheme](#ReviewStateScheme)
- **Preferred labels:** "Preliminary" (en)
- **Alternative labels:** "Draft" (en)

### RIBA Plan of Work 2020 Stage Scheme {#RIBAPlanOfWork2020StageScheme}

The eight work stages of the RIBA Plan of Work 2020, numbered 0 to 7, as a code list of [Stage](#Stage)s.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RIBAPlanOfWork2020StageScheme`
- **Comment:** Each stage carries its number as skos:notation and its rank as [stageRank](#stageRank), equal to its number, so 'issued at [Stage](#Stage) 4 or later' compares ranks. The Plan of Work is procurement-neutral: it does not tie tendering or a planning application to one stage, so a purpose of issue is recorded apart from the stage. The stages of the RIBA Plan of Work 2013, still printed on some drawings, are a different code list and are not in this scheme. The stages of the [HOAI2021WorkStageScheme](#HOAI2021WorkStageScheme) and the [AIAPhaseScheme](#AIAPhaseScheme) are each linked with skos:closeMatch to one stage of this scheme, stated on those stages, so a drawing issued at another plan's stage can be compared with a RIBA stage (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/466).
- **Scope note:** Cites the stage numbers and names of the RIBA Plan of Work 2020 (Overview); the definitions are ADIRO's own words.

#### RIBA 2020 Stage 0 {#RIBA2020Stage0}

Stage 0 of the RIBA Plan of Work 2020, in which the client's need and the case for the project are set out.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RIBA2020Stage0`
- **Type:** [Stage](#Stage)
- **In scheme:** [RIBA Plan of Work 2020 Stage Scheme](#RIBAPlanOfWork2020StageScheme)
- **Preferred labels:** "Strategic Definition" (en)
- **Alternative labels:** "RIBA Stage 0" (en), "Stage 0" (en)
- **notation:** "0"
- **stageRank:** "0"

#### RIBA 2020 Stage 1 {#RIBA2020Stage1}

Stage 1 of the RIBA Plan of Work 2020, in which the brief of the project is prepared.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RIBA2020Stage1`
- **Type:** [Stage](#Stage)
- **In scheme:** [RIBA Plan of Work 2020 Stage Scheme](#RIBAPlanOfWork2020StageScheme)
- **Preferred labels:** "Preparation and Briefing" (en)
- **Alternative labels:** "RIBA Stage 1" (en), "Stage 1" (en)
- **notation:** "1"
- **stageRank:** "1"

#### RIBA 2020 Stage 2 {#RIBA2020Stage2}

Stage 2 of the RIBA Plan of Work 2020, in which the design concept is developed.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RIBA2020Stage2`
- **Type:** [Stage](#Stage)
- **In scheme:** [RIBA Plan of Work 2020 Stage Scheme](#RIBAPlanOfWork2020StageScheme)
- **Preferred labels:** "Concept Design" (en)
- **Alternative labels:** "RIBA Stage 2" (en), "Stage 2" (en)
- **notation:** "2"
- **stageRank:** "2"

#### RIBA 2020 Stage 3 {#RIBA2020Stage3}

Stage 3 of the RIBA Plan of Work 2020, in which the design of the disciplines is coordinated in space.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RIBA2020Stage3`
- **Comment:** A planning application is often made at the end of this stage.
- **Type:** [Stage](#Stage)
- **In scheme:** [RIBA Plan of Work 2020 Stage Scheme](#RIBAPlanOfWork2020StageScheme)
- **Preferred labels:** "Spatial Coordination" (en)
- **Alternative labels:** "RIBA Stage 3" (en), "Stage 3" (en)
- **notation:** "3"
- **stageRank:** "3"

#### RIBA 2020 Stage 4 {#RIBA2020Stage4}

Stage 4 of the RIBA Plan of Work 2020, in which the information needed to manufacture and construct the project is completed.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RIBA2020Stage4`
- **Type:** [Stage](#Stage)
- **In scheme:** [RIBA Plan of Work 2020 Stage Scheme](#RIBAPlanOfWork2020StageScheme)
- **Preferred labels:** "Technical Design" (en)
- **Alternative labels:** "RIBA Stage 4" (en), "Stage 4" (en)
- **notation:** "4"
- **stageRank:** "4"

#### RIBA 2020 Stage 5 {#RIBA2020Stage5}

Stage 5 of the RIBA Plan of Work 2020, in which the building is manufactured and constructed.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RIBA2020Stage5`
- **Type:** [Stage](#Stage)
- **In scheme:** [RIBA Plan of Work 2020 Stage Scheme](#RIBAPlanOfWork2020StageScheme)
- **Preferred labels:** "Manufacturing and Construction" (en)
- **Alternative labels:** "RIBA Stage 5" (en), "Stage 5" (en)
- **notation:** "5"
- **stageRank:** "5"

#### RIBA 2020 Stage 6 {#RIBA2020Stage6}

Stage 6 of the RIBA Plan of Work 2020, in which the building is handed over and the contract concluded.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RIBA2020Stage6`
- **Type:** [Stage](#Stage)
- **In scheme:** [RIBA Plan of Work 2020 Stage Scheme](#RIBAPlanOfWork2020StageScheme)
- **Preferred labels:** "Handover" (en)
- **Alternative labels:** "RIBA Stage 6" (en), "Stage 6" (en)
- **notation:** "6"
- **stageRank:** "6"

#### RIBA 2020 Stage 7 {#RIBA2020Stage7}

Stage 7 of the RIBA Plan of Work 2020, in which the building is in use.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RIBA2020Stage7`
- **Type:** [Stage](#Stage)
- **In scheme:** [RIBA Plan of Work 2020 Stage Scheme](#RIBAPlanOfWork2020StageScheme)
- **Preferred labels:** "Use" (en)
- **Alternative labels:** "RIBA Stage 7" (en), "Stage 7" (en)
- **notation:** "7"
- **stageRank:** "7"

### Titleblock Field Scheme {#TitleblockFieldScheme}

The kinds of field an extraction looks for in a title block, such as the scale, the client or who drew the drawing; each member is an [adprov:AssertionKind](adiro_provenance.md#AssertionKind).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#TitleblockFieldScheme`
- **Comment:** An extracted value is an [Assertion](adiro_provenance.md#Assertion) that names its kind ([adprov:hasAssertionKind](adiro_provenance.md#hasAssertionKind)) and the region it was read from ([adprov:hasSource](adiro_provenance.md#hasSource), usually a [Titleblock](#Titleblock)). Once accepted, the value is promoted to the property its kind maps to ([adprov:mapsToProperty](adiro_provenance.md#mapsToProperty)), whose domain is the class of the subject the value is about, such as Titleblock for [assertsClient](#assertsClient) or [Project](#Project) for [projectNumber](#projectNumber). The scheme names no class itself: a region and a field kind meet only through assertions. A caption that names two kinds at once, such as 'Drawing No & Revision', 'Drawn/Designed By.', 'BY/CHK'D' or 'DATUM / BEARBEITER', is a composite caption: it is a name of neither kind, and an extraction splits it into one field of each kind (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/438).
- **Scope note:** Public content. Every name, synonym and example in this scheme is generic: standard AEC field names, their common German equivalents, and example values that identify nothing (scales, status, revision and discipline codes). A name that only one project uses stays outside ADIRO and refers to a field kind by its IRI.
- **Note:** Status, stage and purpose of issue are matched by value, not by caption. A title block prints any of the three under any of their captions ('Status', 'Suitability', 'Purpose of Issue', 'Status of Drawing'), so for [StatusField](#StatusField), [StageField](#StageField) and [PurposeOfIssueField](#PurposeOfIssueField) the kind of an assertion is the one whose code list holds the value read: a value in a code list of [StatusCode](#StatusCode)s is a StatusField assertion, of [Stage](#Stage)s a StageField assertion, of purposes of issue a PurposeOfIssueField assertion. One printed value can give two assertions, each of its own kind: 'RIBA Stage 3, Planning' gives a stage and a purpose of issue, and a UK National Annex code A3 gives the status A and, through the project's mapping, a stage. A value found in no code list of the project, such as a client's own 'Issued for Coordination', is still recorded, as a claim: the kind is the one the caption names (its skos:prefLabel or skos:altLabel, so 'Status' gives StatusField), the text stays in the reading of the region ([adprov:readText](adiro_provenance.md#readText)), and the assertion has no value and stays [Pending](adiro_provenance.md#Pending), so it is not promoted. Once someone places the value in a code list, ADIRO's or one of the project's own, an assertion of the kind that list gives, with that concept as its value, is accepted and promoted. When that kind is the caption's, the new assertion supersedes the claim ([adprov:supersedes](adiro_provenance.md#supersedes)); when it is another (a value printed under 'Status' that proves to be a purpose of issue), the claim is rejected and the new assertion stands beside it, since an assertion supersedes only one about the same subject and of the same kind (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Note:** Unique synonyms. Within this scheme, an alternative name (skos:altLabel) in a given language names at most one field kind, so a project's synonym that matches a name of another kind is a real conflict, not an ambiguity in ADIRO. Names are compared ignoring case, punctuation and spacing ('Approved By.', 'APPROVED BY:' and 'Approved by' are one name), so a caption that differs from a name only in case, punctuation or spacing adds no name, and a caption printed for two kinds on different drawings, such as 'Issue' (a revision, a status or a purpose of issue), is kept as a name of at most one. The sentinel [UnidentifiedField](#UnidentifiedField) is not a member, so it is never looked for.

#### Approved By Field {#ApprovedByField}

The individual who approved/authorised the drawing for issue.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ApprovedByField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Approved By" (en), "Genehmigt" (de)
- **Alternative labels:** "Ap By" (en), "App'd" (en), "approved" (en), "authorised" (en)
- **expectedRange:** [`adprov:Person`](adiro_provenance.md#Person)
- **mapsToProperty:** [isApprovedBy](#isApprovedBy)

#### Checked By Field {#CheckedByField}

The individual who checked the drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#CheckedByField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Checked By" (en), "Geprüft" (de)
- **Alternative labels:** "Ch'd" (en), "Chk" (en), "Chk'd" (en), "Rev'd" (en), "checked" (en), "Gepr." (de)
- **expectedRange:** [`adprov:Person`](adiro_provenance.md#Person)
- **mapsToProperty:** [isCheckedBy](#isCheckedBy)

#### Client Field {#ClientField}

The party commissioning the works - the organisation the drawing is produced for.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ClientField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Client" (en), "Auftraggeber" (de)
- **Alternative labels:** "Customer" (en), "Prepared For" (en), "employer" (en), "for" (en), "Bauherr" (de), "Bauherr/Maßnahmenträger" (de), "Bauherrin/Maßnahmenträgerin" (de)
- **expectedRange:** [`adprov:Organisation`](adiro_provenance.md#Organisation)
- **mapsToProperty:** [asserts client](#assertsClient)

#### Cross Reference Number Field {#CrossReferenceNumberField}

An alternative or external identifier for the drawing - e.g. a client, design-team or document-management-system (EDMS) reference number, distinct from the drawing's own number.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#CrossReferenceNumberField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Cross-Reference Number" (en)
- **Alternative labels:** "Alternative Ref. No." (en), "Design Team Drawing Number" (en), "EDMS document number" (en), "ISO File Number" (en), "SA/SK No." (en), "client reference number" (en)
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [assertsCrossReferenceNumber](#assertsCrossReferenceNumber)

#### Discipline Field {#DisciplineField}

The engineering/design discipline the drawing belongs to.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DisciplineField`
- **Comment:** For example, Architecture, Structures or [Mechanical](adiro_discipline_core.md#Mechanical). No dedicated ADIRO property yet (no [mapsToProperty](adiro_provenance.md#mapsToProperty)); a candidate to model - possibly reusing adiro_discipline_core:Discipline - tracked with the wider title-block relationship work (GitHub issue #69).
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Discipline" (en), "Fachbereich" (de)
- **Alternative labels:** "Gewerk" (de)
- **Examples:** "A", "M", "S"
- **expectedRange:** `xsd:string`

#### Drawing Number Field {#DrawingNumberField}

The identifier assigned to the drawing within its numbering system.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DrawingNumberField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Drawing Number" (en), "Zeichnungsnummer" (de)
- **Alternative labels:** "Document Number" (en), "Drawing No." (en), "Drawing Sheet Number" (en), "Drg No." (en), "Drw. No." (en), "Dwg No." (en), "Dwg Ref." (en), "Plan-Nr." (de), "Plan-Nummer" (de)
- **Examples:** "ST-201"
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [drawingIdentifier](#drawingIdentifier)

#### Drawing Package Field {#DrawingPackageField}

The package, volume or submission grouping the drawing belongs to.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DrawingPackageField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Drawing Package" (en)
- **Alternative labels:** "Component / Package" (en), "Lot No." (en), "Package" (en), "volume" (en), "Baumaßnahme" (de)
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [packageName](#packageName)

#### Drawing Title Field {#DrawingTitleField}

The descriptive title of the drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DrawingTitleField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Drawing Title" (en), "Zeichnungstitel" (de)
- **Alternative labels:** "Drawing Name" (en), "Drawing Sheet Title" (en), "Drg Title" (en), "Sheet Title" (en), "title" (en), "view title" (en), "Betrifft" (de), "Planinhalt" (de)
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [drawingTitle](#drawingTitle)

#### Drawn By Field {#DrawnByField}

The individual who drew/authored the drawing, as distinct from the originating organisation (see Originator Field).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#DrawnByField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Drawn By" (en), "Gezeichnet" (de)
- **Alternative labels:** "Author" (en), "Authored By" (en), "Dr By" (en), "Drn" (en), "Drw" (en), "Prepared By" (en), "drawn" (en), "Bearb." (de), "Bearb./Gez." (de), "Gez." (de), "Verfasser" (de), "Zeichner" (de)
- **expectedRange:** [`adprov:Person`](adiro_provenance.md#Person)
- **mapsToProperty:** [isAuthoredBy](#isAuthoredBy)

#### Issue Date Field {#IssueDateField}

The date the drawing (or its current revision) was issued.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#IssueDateField`
- **Comment:** Its value is an xsd:date when the drawing prints a full date, and an xsd:gYearMonth when it prints a month and year with no day, as [issueDate](#issueDate) records it; the promotion writes it unchanged, and no day is filled in (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424).
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Issue Date" (en), "Datum" (de)
- **Alternative labels:** "Date" (en), "Date of Issue" (en), "Drawing Date" (en), "First Date of Issue" (en), "Rev. Date" (en), "issued" (en)
- **expectedRange:**
    - `xsd:date`
    - `xsd:gYearMonth`
- **mapsToProperty:** [issueDate](#issueDate)

#### Originator Field {#OriginatorField}

The organisation that authored/produced the drawing (the consultant or design practice), as distinct from the individual who drew it (see Drawn By Field).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#OriginatorField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Originator" (en), "Planverfasser" (de)
- **Alternative labels:** "Drawing Originator" (en), "Lead Design Consultant" (en), "consultant" (en), "drawn by (company)" (en)
- **expectedRange:** [`adprov:Organisation`](adiro_provenance.md#Organisation)
- **mapsToProperty:** [asserts originator](#assertsOriginator)

#### Project Number Field {#ProjectNumberField}

The number assigned to the project the drawing belongs to.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ProjectNumberField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Project Number" (en), "Projektnummer" (de)
- **Alternative labels:** "Contract No." (en), "Contract Number" (en), "Internal Job No." (en), "Job No." (en), "Origin. Job No." (en), "Proj. No." (en), "Project No." (en), "Auftrag-Nr." (de), "Auftragsnr." (de), "Baumaßnahmennummer" (de), "Maßnahmennummer" (de), "Proj.-Nr." (de)
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [projectNumber](#projectNumber)

#### Project Title Field {#ProjectTitleField}

The name of the project the drawing belongs to.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ProjectTitleField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Project Title" (en), "Bauvorhaben" (de)
- **Alternative labels:** "Project" (en), "Project Name" (en), "Projekt" (de), "Projektbezeichnung" (de)
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [projectName](#projectName)

#### Purpose Of Issue Field {#PurposeOfIssueField}

What the drawing (or its current revision) is issued for, as a code from a code list of purposes.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#PurposeOfIssueField`
- **Comment:** For example, planning, tender or construction. A value is of this kind when it is found in a code list of purposes of issue ([PurposeOfIssue](#PurposeOfIssue)), whatever its caption: a 'Status' field that prints 'For Tender' gives an assertion of this kind (see the scheme's note). Its value is the PurposeOfIssue ([adprov:hasValueEntity](adiro_provenance.md#hasValueEntity)), promoted to [hasPurposeOfIssue](#hasPurposeOfIssue) on the revision (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Purpose of Issue" (en)
- **Alternative labels:** "Issue Purpose" (en), "Issued For" (en), "Reason for Issue" (en)
- **Examples:** "For Tender", "Issued for Construction", "Planning"
- **expectedRange:** [Purpose Of Issue](#PurposeOfIssue)
- **mapsToProperty:** [hasPurposeOfIssue](#hasPurposeOfIssue)

#### Revision Code Field {#RevisionCodeField}

The revision identifier of the drawing (or its current revision).

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#RevisionCodeField`
- **Comment:** For example, 'A', 'P01' or '00'.
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Revision Code" (en), "Revisionsstand" (de)
- **Alternative labels:** "Issue" (en), "Rev." (en), "Revision" (en), "Revision No." (en), "Index" (de)
- **Examples:** "00", "A", "P01"
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [revisionCode](#revisionCode)

#### Scale Field {#ScaleField}

The drawing scale - a ratio such as 1:50, or a note such as NTS ('not to scale') or 'as shown'.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#ScaleField`
- **Comment:** A caption such as 'Scale @ A1' names this field: a drawing prints one scale, and the paper size in the caption says the scale holds when the drawing is printed on that size. A drawing printed smaller, such as an A1 drawing on A3, keeps the caption of its full size (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/438).
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Scale" (en), "Maßstab" (de)
- **Alternative labels:** "NTS" (en), "Scale (A0 Size)" (en), "Scale @ A0" (en), "Scale @ A1" (en), "Scale @ A3" (en), "Scale A0 (841x1189)" (en), "Scales" (en), "Scales @ A1" (en), "as shown" (en), "Maszstab" (de)
- **Examples:** "1:100", "1:50", "NTS"
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [drawingScale](#drawingScale)

#### Sheet Size Field {#SheetSizeField}

The paper/sheet size designation of the drawing.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#SheetSizeField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Sheet Size" (en), "Blattgröße" (de)
- **Alternative labels:** "Format" (en), "Original Paper Size" (en), "Print Size" (en), "Size" (en), "Format" (de), "Plangröße" (de)
- **Examples:** "A0", "A1"
- **expectedRange:** `xsd:string`
- **mapsToProperty:** [sheetSize](#sheetSize)

#### Stage Field {#StageField}

The work stage of the project at which the drawing (or its current revision) is issued, as a code from a plan of work.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#StageField`
- **Comment:** For example, RIBA Stage 4. A value is of this kind when it is found in a code list of [Stage](#Stage)s, whatever its caption: a 'Project Status' field that prints 'Stage 3' gives an assertion of this kind (see the scheme's note). Its value is the Stage ([adprov:hasValueEntity](adiro_provenance.md#hasValueEntity)), promoted to [hasStage](#hasStage) on the revision (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Stage" (en), "Leistungsphase" (de)
- **Alternative labels:** "Design Stage" (en), "Project Stage" (en), "RIBA Stage" (en), "Work Stage" (en), "Bearbeitungsphase" (de), "LPH" (de)
- **Examples:** "RIBA Stage 4", "Stage 3"
- **expectedRange:** [Stage](#Stage)
- **mapsToProperty:** [hasStage](#hasStage)

#### Status Field {#StatusField}

The status or suitability the drawing (or its current revision) is issued with, as a code from a code list of statuses.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#StatusField`
- **Comment:** For example, S2 (suitable for information) or For Comment. A value is of this kind when it is found in a code list of [StatusCode](#StatusCode)s, whatever its caption: a 'Status' field that prints 'Tender' gives a [PurposeOfIssueField](#PurposeOfIssueField) assertion (see the scheme's note). Its value is the StatusCode ([adprov:hasValueEntity](adiro_provenance.md#hasValueEntity)), promoted to [hasStatusCode](#hasStatusCode) on the revision (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
- **In scheme:** [Titleblock Field Scheme](#TitleblockFieldScheme)
- **Preferred labels:** "Status" (en)
- **Alternative labels:** "Document Status" (en), "Drawing Approval Status" (en), "Drawing Status" (en), "Issue Status" (en), "Status of Drawing" (en), "Suitability" (en), "Suitability Description" (en), "status code" (en), "Status" (de)
- **Examples:** "For Comment", "S2", "S3"
- **expectedRange:** [StatusCode](#StatusCode)
- **mapsToProperty:** [hasStatusCode](#hasStatusCode)

### UK National Annex 2021 Suitability Scheme {#UKNationalAnnex2021SuitabilityScheme}

The status codes of the UK National Annex to BS EN ISO 19650-2, 2021 edition: the suitability codes S0 to S5 and the published codes A and B, as a code list of [StatusCode](#StatusCode)s.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#UKNationalAnnex2021SuitabilityScheme`
- **Comment:** Each code carries its code as skos:notation. The 2021 edition changed the codes of the 2018 edition (it removed S6, S7 and CR, and gave S4 and S5 new meanings), so the same code can mean different things in the two editions, and the 2018 edition's codes are a different code list, not in this scheme. A published code is printed with a number (A1, A2, ..., B1, ...); the letter is the status, and the number is what the project's information standard says it is, often a stage, recorded as a stage of the project's code list when it is one. Under the National Annex an S code goes with a preliminary revision (P01) and an A code with a contractual one (C01); the revision code is recorded as printed ([revisionCode](#revisionCode)). Five codes are linked with skos:closeMatch to the review state of the [ReviewStateScheme](#ReviewStateScheme) whose meaning is close: S2 to [ForInformationStatus](#ForInformationStatus), S3 to [ForCommentStatus](#ForCommentStatus) and [ForReviewStatus](#ForReviewStatus), S4 and S5 to [ForApprovalStatus](#ForApprovalStatus), and A to [ApprovedStatus](#ApprovedStatus); S0, S1 and B are linked to none. The pairs are ADIRO's judgement, not stated by the National Annex. They are close matches, not exact ones: skos:exactMatch is transitive, so S3 matched exactly to two review states would make those two equal. A query that asks for a review state follows the links explicitly, in either direction, since ADIRO's queries use no inference (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).
- **Scope note:** Cites the codes of the UK National Annex to BS EN ISO 19650-2, 2021 edition, as reproduced in the UK BIM Framework guidance (Guidance Part 2, 6th edition; Guidance Part C, 1st edition); the meanings are paraphrased in ADIRO's own words.

#### UK National Annex 2021 A {#NA2021A}

Published code A of the UK National Annex, 2021 edition: the information has been authorised and accepted, and is published as contractual.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#NA2021A`
- **Comment:** Printed with a number (A1, A2, ...); what the number means is set by the project's information standard, not by the National Annex.
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [UK National Annex 2021 Suitability Scheme](#UKNationalAnnex2021SuitabilityScheme)
- **Preferred labels:** "Authorised and accepted" (en)
- **closeMatch:** [Approved Status](#ApprovedStatus)
- **notation:** "A"

#### UK National Annex 2021 B {#NA2021B}

Published code B of the UK National Annex, 2021 edition: the information has been authorised and accepted in part, with comments to be resolved.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#NA2021B`
- **Comment:** Printed with a number (B1, B2, ...), as an A code is. The 2021 edition advises against its use; it is kept so that a drawing that prints it records it.
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [UK National Annex 2021 Suitability Scheme](#UKNationalAnnex2021SuitabilityScheme)
- **Preferred labels:** "Partially authorised and accepted" (en)
- **notation:** "B"

#### UK National Annex 2021 S0 {#NA2021S0}

Suitability code S0 of the UK National Annex, 2021 edition: work in progress within a task team, not yet shared.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#NA2021S0`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [UK National Annex 2021 Suitability Scheme](#UKNationalAnnex2021SuitabilityScheme)
- **Preferred labels:** "Work in progress" (en)
- **notation:** "S0"

#### UK National Annex 2021 S1 {#NA2021S1}

Suitability code S1 of the UK National Annex, 2021 edition: shared for other task teams to coordinate their work with it.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#NA2021S1`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [UK National Annex 2021 Suitability Scheme](#UKNationalAnnex2021SuitabilityScheme)
- **Preferred labels:** "Suitable for coordination" (en)
- **notation:** "S1"

#### UK National Annex 2021 S2 {#NA2021S2}

Suitability code S2 of the UK National Annex, 2021 edition: shared for information only.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#NA2021S2`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [UK National Annex 2021 Suitability Scheme](#UKNationalAnnex2021SuitabilityScheme)
- **Preferred labels:** "Suitable for information" (en)
- **closeMatch:** [For Information Status](#ForInformationStatus)
- **notation:** "S2"

#### UK National Annex 2021 S3 {#NA2021S3}

Suitability code S3 of the UK National Annex, 2021 edition: shared for review and comment.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#NA2021S3`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [UK National Annex 2021 Suitability Scheme](#UKNationalAnnex2021SuitabilityScheme)
- **Preferred labels:** "Suitable for review and comment" (en)
- **closeMatch:**
    - [For Comment Status](#ForCommentStatus)
    - [For Review Status](#ForReviewStatus)
- **notation:** "S3"

#### UK National Annex 2021 S4 {#NA2021S4}

Suitability code S4 of the UK National Annex, 2021 edition: shared for review and authorisation by the lead appointed party.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#NA2021S4`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [UK National Annex 2021 Suitability Scheme](#UKNationalAnnex2021SuitabilityScheme)
- **Preferred labels:** "Suitable for review and authorisation" (en)
- **closeMatch:** [For Approval Status](#ForApprovalStatus)
- **notation:** "S4"

#### UK National Annex 2021 S5 {#NA2021S5}

Suitability code S5 of the UK National Annex, 2021 edition: shared for review and acceptance by the appointing party.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#NA2021S5`
- **Type:** [StatusCode](#StatusCode)
- **In scheme:** [UK National Annex 2021 Suitability Scheme](#UKNationalAnnex2021SuitabilityScheme)
- **Preferred labels:** "Suitable for review and acceptance" (en)
- **closeMatch:** [For Approval Status](#ForApprovalStatus)
- **notation:** "S5"

### Other concepts

Concepts in no scheme of this ontology.

#### Unidentified Field {#UnidentifiedField}

The field kind of an extracted title-block field whose kind matched no member of the [TitleblockFieldScheme](#TitleblockFieldScheme). Its assertion keeps the caption as printed ([adprov:capturedCaption](adiro_provenance.md#capturedCaption)) and the value, so nothing is lost, and is never promoted (this kind has no [adprov:mapsToProperty](adiro_provenance.md#mapsToProperty)). It is not a member of the scheme, so it is never looked for. A high share of assertions bound to it points to a field ADIRO does not cover yet, or to a failure in extraction.

- **IRI:** `https://w3id.org/adiro/adiro_drawing_metadata#UnidentifiedField`
- **Type:** [`adprov:AssertionKind`](adiro_provenance.md#AssertionKind)
