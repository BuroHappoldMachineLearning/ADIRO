# Adiro Discipline Core

<div class="adiro-actions" markdown="span">
<details class="adiro-version">
<summary class="md-button">Version 5.0.4 (latest)</summary>
<ul>
<li><a href="./" class="adiro-version-current" aria-current="page">5.0.4 (latest)</a></li>
<li><a href="5.0.3/">5.0.3</a></li>
<li><a href="5.0.2/">5.0.2</a></li>
<li><a href="5.0.1/">5.0.1</a></li>
<li><a href="5.0.0/">5.0.0</a></li>
<li><a href="../adiro_domain_common/">adiro_domain_common 4.0.1</a></li>
<li><a href="../adiro_domain_common/4.0.0/">adiro_domain_common 4.0.0</a></li>
<li><a href="../aec_domain_common/">aec_domain_common 3.0.1</a></li>
<li><a href="../aec_domain_common/3.0.0/">aec_domain_common 3.0.0</a></li>
<li><a href="../aec_domain_common/2.0.2/">aec_domain_common 2.0.2</a></li>
<li><a href="../aec_domain_common/2.0.1/">aec_domain_common 2.0.1</a></li>
<li><a href="../aec_domain_common/2.0.0/">aec_domain_common 2.0.0</a></li>
<li><a href="../aec_domain_common/1.0.0/">aec_domain_common 1.0.0</a></li>
</ul>
</details>
[![OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/OntoCanvas.png){ .ontocanvas-icon } Open in OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_discipline_core.html){ .md-button target=_blank }
[:material-file-document-outline: TTL source](https://w3id.org/adiro/adiro_discipline_core.ttl){ .md-button }
[:material-file-code: pyLODE HTML](https://w3id.org/adiro/adiro_discipline_core.html){ .md-button }
</div>

The vocabulary that several discipline modules share: materials, section shapes and properties, structural components and loads, and the discipline classes. It builds on the drawing-metadata module and holds the abstractions that more than one discipline reuses, so they are defined once.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core`
- **Versioned IRI:** `https://w3id.org/adiro/adiro_discipline_core/5.0.4`
- **Imports:** `adiro_drawing_metadata`

## Interactive view

<iframe src="https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_discipline_core.html" title="Adiro Discipline Core in OntoCanvas" loading="lazy" style="width: 100%; height: 480px; border: 1px solid var(--md-default-fg-color--lightest); border-radius: 4px;"></iframe>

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
    class adiro_provenance,adiro_geometry,adiro_drawing_metadata,adiro_drawing_symbology,adiro_facade_discipline base;
    classDef current fill:#f58a1f,stroke:#16305f,stroke-width:3px,color:#16305f;
    class adiro_discipline_core current;
```

## Classes

### Aluminium {#Aluminium}

Aluminium as a construction material.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Aluminium`
- **Sub class of:** [Material](#Material)

### Architectural {#Architectural}

The discipline that designs a building's form, spaces and envelope.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Architectural`
- **Sub class of:** [Discipline](#Discipline)

### Asymmetrical {#Asymmetrical}

An asymmetrical section or shape, without an axis of symmetry.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Asymmetrical`
- **Sub class of:** [Symmetry](#Symmetry)

### Beam {#Beam}

A structural member that carries load across a span, usually horizontally.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Beam`
- **Sub class of:** [Structural member](#StructuralMember)

### Brick {#Brick}

Brick used as a facing material.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Brick`
- **Sub class of:** [Facing material](#FacingMaterial)

### Cable {#Cable}

A linear structural component that carries load in tension only.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Cable`
- **Sub class of:** [Linear structural component](#LinearStructuralComponent)

### Channel (section) {#SectionChannel}

A structural section with a C-shaped (channel) profile.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#SectionChannel`
- **Sub class of:** [Section shape](#SectionShape)

*Example images:*

![Channel (section) — example](https://w3id.org/adiro/adiro_discipline_core/exampleImage/SectionChannel_01.png)

### Chord/bracing {#ChordBracing}

A chord or bracing member of a truss or braced frame.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#ChordBracing`
- **Sub class of:** [Structural member](#StructuralMember)

### CHS {#CHS}

A hollow structural section with a circular profile.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#CHS`
- **Comment:** CHS stands for circular hollow section.
- **Sub class of:** [Section shape](#SectionShape)

*Example images:*

![CHS — example](https://w3id.org/adiro/adiro_discipline_core/exampleImage/CHS_01.png)

### Circular {#Circular}

A generic shape whose outline is a circle.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Circular`
- **Sub class of:** [Generic shape property](#GenericShapeProperty)

### Civil {#Civil}

The discipline that designs infrastructure and site works.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Civil`
- **Comment:** It covers, for example, roads, drainage and earthworks.
- **Sub class of:** [Discipline](#Discipline)

### Clay {#Clay}

Clay as a construction material.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Clay`
- **Comment:** It is used, for example, for bricks or tiles.
- **Sub class of:** [Material](#Material)

### Column {#Column}

A vertical structural member that carries load in compression.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Column`
- **Sub class of:** [Structural member](#StructuralMember)

### Concrete {#Concrete}

Concrete as a construction material.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Concrete`
- **Sub class of:** [Material](#Material)

### Dead Load {#DeadLoad}

The permanent, static load of a structure's own weight and of its fixed components.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#DeadLoad`
- **Sub class of:** [Structural properties](#StructuralProperties)

### Discipline {#Discipline}

The engineering or architectural discipline associated with a [Layout](adiro_drawing_metadata.md#Layout).

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Discipline`

### Electrical {#Electrical}

The discipline that designs a building's electrical power and its distribution; part of [MEP](#MEP).

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Electrical`
- **Sub class of:** [MEP](#MEP)

### Facade {#Facade}

The discipline that designs a building's facade, its external envelope; a specialisation of architectural.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Facade`
- **Sub class of:** [Architectural](#Architectural)

### Facing material {#FacingMaterial}

What the facing of a wall or facade, its visible outer layer, is made of.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#FacingMaterial`

### Fire life safety {#FireLifeSafety}

The discipline that protects a building's occupants from fire; a specialisation of architectural.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#FireLifeSafety`
- **Comment:** It covers means of escape, compartmentation and fire protection.
- **Sub class of:** [Architectural](#Architectural)

### Function {#Function}

The functional role of a drawing element.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Function`
- **Sub class of:** [Functional properties](#FunctionalProperties)

### Functional properties {#FunctionalProperties}

A category of properties of a drawing element that concern the role it performs.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#FunctionalProperties`

### Generic shape property {#GenericShapeProperty}

A generic shape descriptor, such as circular, rectangular or square.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#GenericShapeProperty`
- **Sub class of:** [Section properties](#SectionProperties)

### Geometric properties {#GeometricProperties}

A category of properties of a drawing element that concern its geometry.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#GeometricProperties`

### Glass {#Glass}

Glass as a construction material.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Glass`
- **Sub class of:** [Material](#Material)

### I-section {#ISection}

A structural section with an I- or H-shaped profile.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#ISection`
- **Comment:** Universal beams and universal columns are I-sections.
- **Sub class of:** [Section shape](#SectionShape)

*Example images:*

![I-section — example](https://w3id.org/adiro/adiro_discipline_core/exampleImage/ISection_01.png)

### Lighting {#Lighting}

The discipline that designs a building's lighting; a specialisation of electrical.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Lighting`
- **Sub class of:** [Electrical](#Electrical)

### Linear structural component {#LinearStructuralComponent}

A structural component that is essentially linear, such as a beam, column or cable.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#LinearStructuralComponent`
- **Sub class of:** [Structural component](#StructuralComponent)

### Masterplan {#Masterplan}

The discipline that plans a site or district as a whole.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Masterplan`
- **Comment:** It covers the arrangement of buildings, spaces and routes.
- **Sub class of:** [Discipline](#Discipline)

### Material {#Material}

A construction material a drawing element is made of.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Material`
- **Sub class of:** [Material properties](#MaterialProperties)

### Material properties {#MaterialProperties}

A category of properties of a drawing element that concern what it is made of.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#MaterialProperties`

### Mechanical {#Mechanical}

The discipline that designs a building's mechanical services; part of [MEP](#MEP).

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Mechanical`
- **Comment:** It covers, for example, heating, ventilation and air conditioning.
- **Sub class of:** [MEP](#MEP)

### MEP {#MEP}

The building-services disciplines: mechanical, electrical and plumbing engineering.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#MEP`
- **Comment:** MEP stands for mechanical, electrical and plumbing.
- **Sub class of:** [Discipline](#Discipline)

### Metal {#Metal}

Metal as a construction material, such as steel or aluminium.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Metal`
- **Sub class of:** [Material](#Material)

### Panel structural component {#PanelStructuralComponent}

A structural component that is essentially a panel or plate, such as a slab or wall.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#PanelStructuralComponent`
- **Sub class of:** [Structural component](#StructuralComponent)

### Plumbing {#Plumbing}

The discipline that designs a building's water supply and drainage; part of [MEP](#MEP).

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Plumbing`
- **Sub class of:** [MEP](#MEP)

### Polycarbonate {#Polycarbonate}

Polycarbonate, a transparent plastic.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Polycarbonate`
- **Comment:** It is used as a glazing material.
- **Sub class of:** [Material](#Material)

### Precast {#Precast}

Precast concrete, cast off-site in reusable moulds before installation.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Precast`
- **Sub class of:** [Material](#Material)

### Rectangular {#Rectangular}

A generic shape whose outline is a rectangle.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Rectangular`
- **Sub class of:** [Generic shape property](#GenericShapeProperty)

### Restraint {#Restraint}

A support that limits the movement of a structural member.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Restraint`
- **Sub class of:** [Structural properties](#StructuralProperties)

### RHS {#RHS}

A hollow structural section with a rectangular profile.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#RHS`
- **Comment:** RHS stands for rectangular hollow section.
- **Sub class of:** [Section shape](#SectionShape)

*Example images:*

![RHS — example](https://w3id.org/adiro/adiro_discipline_core/exampleImage/RHS_01.png)

### Section properties {#SectionProperties}

A category of properties of a structural section that concern its cross-section: its shape and its symmetry.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#SectionProperties`

### Section shape {#SectionShape}

The cross-sectional profile of a structural section, such as an I-section, [CHS](#CHS) or [RHS](#RHS).

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#SectionShape`
- **Sub class of:** [Section properties](#SectionProperties)

### Slab {#Slab}

A flat, horizontal structural panel, such as a floor or roof slab.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Slab`
- **Sub class of:** [Panel structural component](#PanelStructuralComponent)

### Square {#Square}

A generic shape whose outline is a square, a rectangle with four equal sides.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Square`
- **Sub class of:** [Generic shape property](#GenericShapeProperty)

### Stone {#Stone}

Stone used as a facing material.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Stone`
- **Sub class of:** [Facing material](#FacingMaterial)

### Structural {#Structural}

The discipline that designs the parts of a building that carry its loads.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Structural`
- **Sub class of:** [Discipline](#Discipline)

### Structural component {#StructuralComponent}

A part of a structure that carries or transfers load, such as a member, a cable or a panel.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#StructuralComponent`

### Structural member {#StructuralMember}

A rigid linear structural component, such as a beam, a column or a brace.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#StructuralMember`
- **Sub class of:** [Linear structural component](#LinearStructuralComponent)

### Structural properties {#StructuralProperties}

A category of properties that concern how a structure behaves: the loads it carries and how its members are restrained.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#StructuralProperties`

### Symmetrical {#Symmetrical}

A symmetrical section or shape, with an axis of symmetry.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Symmetrical`
- **Sub class of:** [Symmetry](#Symmetry)

### Symmetry {#Symmetry}

Whether a section or shape is symmetrical or asymmetrical.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Symmetry`
- **Sub class of:** [Section properties](#SectionProperties)

### Terracotta {#Terracotta}

Terracotta (fired clay) used as a facing material.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Terracotta`
- **Sub class of:** [Facing material](#FacingMaterial)

### Timber {#Timber}

Timber (wood) as a construction material.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Timber`
- **Sub class of:** [Material](#Material)

### Top hat {#TopHat}

A cold-formed section with a profile shaped like a top hat.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#TopHat`
- **Sub class of:** [Section shape](#SectionShape)

*Example images:*

![Top hat — example](https://w3id.org/adiro/adiro_discipline_core/exampleImage/TopHat_01.png)

### Upstand {#Upstand}

An upward projection at the edge of a slab or panel, such as a parapet.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Upstand`
- **Sub class of:** [Panel structural component](#PanelStructuralComponent)

### Wall {#Wall}

A vertical structural panel.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#Wall`
- **Sub class of:** [Panel structural component](#PanelStructuralComponent)

## Object Properties

### hasDiscipline {#hasDiscipline}

Links a [Layout](adiro_drawing_metadata.md#Layout) to an AEC discipline.

- **IRI:** `https://w3id.org/adiro/adiro_discipline_core#hasDiscipline`
- **Comment:** Discipline characterises the [Layout](adiro_drawing_metadata.md#Layout) itself, not its content type — the two are orthogonal axes.
- **Domain:** [`admeta:Layout`](adiro_drawing_metadata.md#Layout)
- **Range:** [Discipline](#Discipline)
