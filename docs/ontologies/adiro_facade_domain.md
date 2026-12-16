---
search:
  exclude: true
---

# Adiro Facade Domain

<div class="adiro-actions" markdown="span">
<details class="adiro-version">
<summary class="md-button">Version 4.0.1 (adiro_facade_discipline 6.0.0 available)</summary>
<ul>
<li><a href="../adiro_facade_discipline/">adiro_facade_discipline 6.0.0 (latest)</a></li>
<li><a href="../adiro_facade_discipline/5.0.4/">adiro_facade_discipline 5.0.4</a></li>
<li><a href="../adiro_facade_discipline/5.0.3/">adiro_facade_discipline 5.0.3</a></li>
<li><a href="../adiro_facade_discipline/5.0.2/">adiro_facade_discipline 5.0.2</a></li>
<li><a href="../adiro_facade_discipline/5.0.1/">adiro_facade_discipline 5.0.1</a></li>
<li><a href="../adiro_facade_discipline/5.0.0/">adiro_facade_discipline 5.0.0</a></li>
<li><a href="./" class="adiro-version-current" aria-current="page">4.0.1 (final)</a></li>
<li><a href="4.0.0/">4.0.0</a></li>
<li><a href="../aec_facade_domain/">aec_facade_domain 3.0.1</a></li>
<li><a href="../aec_facade_domain/3.0.0/">aec_facade_domain 3.0.0</a></li>
<li><a href="../aec_facade_domain/2.0.2/">aec_facade_domain 2.0.2</a></li>
<li><a href="../aec_facade_domain/2.0.1/">aec_facade_domain 2.0.1</a></li>
<li><a href="../aec_facade_domain/2.0.0/">aec_facade_domain 2.0.0</a></li>
<li><a href="../aec_facade_domain/1.0.0/">aec_facade_domain 1.0.0</a></li>
</ul>
</details>
[![OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/OntoCanvas.png){ .ontocanvas-icon } Open in OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_facade_domain.html){ .md-button target=_blank }
[:material-file-document-outline: TTL source](https://w3id.org/adiro/adiro_facade_domain.ttl){ .md-button }
[:material-file-code: pyLODE HTML](https://w3id.org/adiro/adiro_facade_domain.html){ .md-button }
</div>

!!! warning "Deprecated"

    This module is deprecated and receives no further changes. It is replaced by [`adiro_facade_discipline`](adiro_facade_discipline.md), which continues its version numbering. Every release of it stays published at its own IRI.

Facade-engineering concepts and symbols, such as curtain-wall systems and glazing units. It is a discipline-specific module at the end of the dependency chain, building on the shared drawing, symbol, and domain vocabularies.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain`
- **Versioned IRI:** `https://w3id.org/adiro/adiro_facade_domain/4.0.1`
- **Imports:** `adiro_domain_common`, `adiro_drawing_metadata`

## Interactive view

<iframe src="https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_facade_domain.html" title="Adiro Facade Domain in OntoCanvas" loading="lazy" style="width: 100%; height: 480px; border: 1px solid var(--md-default-fg-color--lightest); border-radius: 4px;"></iframe>

## Dependencies

Arrows point from an ontology to the ontologies it imports; the current ontology is highlighted.

```mermaid
%%{init: {"themeCSS": ".base .nodeLabel,.base .nodeLabel p,.base text,.base tspan{fill:#9ecbff !important;color:#9ecbff !important}.current .nodeLabel,.current .nodeLabel p,.current text,.current tspan{fill:#16305f !important;color:#16305f !important}"} }%%
graph BT
    aec_provenance["Aec Provenance"]
    aec_geometry["Aec Geometry"]
    aec_drawing_metadata["Aec Drawing Metadata"]
    adiro_common_symbols["Adiro Common Symbols"]
    aec_common_symbols["Aec Common Symbols"]
    adiro_domain_common["Adiro Domain Common"]
    aec_domain_common["Aec Domain Common"]
    adiro_facade_domain["Adiro Facade Domain"]
    aec_facade_domain["Aec Facade Domain"]
    aec_geometry --> aec_provenance
    aec_drawing_metadata --> aec_geometry
    aec_drawing_metadata --> aec_provenance
    aec_common_symbols --> aec_drawing_metadata
    aec_domain_common --> aec_drawing_metadata
    adiro_facade_domain --> adiro_domain_common
    aec_facade_domain --> aec_domain_common
    aec_facade_domain --> aec_drawing_metadata
    click aec_provenance "../aec_provenance/" "Aec Provenance reference page"
    click aec_geometry "../aec_geometry/" "Aec Geometry reference page"
    click aec_drawing_metadata "../aec_drawing_metadata/" "Aec Drawing Metadata reference page"
    click adiro_common_symbols "../adiro_common_symbols/" "Adiro Common Symbols reference page"
    click aec_common_symbols "../aec_common_symbols/" "Aec Common Symbols reference page"
    click adiro_domain_common "../adiro_domain_common/" "Adiro Domain Common reference page"
    click aec_domain_common "../aec_domain_common/" "Aec Domain Common reference page"
    click adiro_facade_domain "../adiro_facade_domain/" "Adiro Facade Domain reference page"
    click aec_facade_domain "../aec_facade_domain/" "Aec Facade Domain reference page"
    classDef base fill:#16305f,stroke:#0e2247,stroke-width:2px,color:#9ecbff;
    class aec_provenance,aec_geometry,aec_drawing_metadata,adiro_common_symbols,aec_common_symbols,adiro_domain_common,aec_domain_common,aec_facade_domain base;
    classDef current fill:#f58a1f,stroke:#16305f,stroke-width:3px,color:#16305f;
    class adiro_facade_domain current;
```

## Classes

### Add-on {#AddOn}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#AddOn`
- **Sub class of:** [Frame type](#FrameType)

### Backing wall {#BackingWall}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#BackingWall`
- **Sub class of:** [Panel component](#PanelComponent)

### Blockwork {#Blockwork}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Blockwork`
- **Sub class of:** [Roof cladding](#RoofCladding)

### Board {#Board}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Board`
- **Sub class of:** [Panel component](#PanelComponent)

### Bracket {#Bracket}

Connection element that fixes a facade component, such as a curtain-wall frame or a cladding panel, back to the building structure and carries its loads; a type of point component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Bracket`
- **Sub class of:** [Point component](#PointComponent)

*Example images:*

![Bracket — example](https://w3id.org/adiro/adiro_facade_domain/exampleImage/Bracket_01.png)

### Breather {#BreatherMembrane}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#BreatherMembrane`
- **Sub class of:** [Membrane](#Membrane)

### Capped {#Capped}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Capped`
- **Sub class of:** [Glazing retention](#GlazingRetention)

### Capping {#Capping}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Capping`
- **Sub class of:** [Linear component](#LinearComponent)

### Cast-in channel {#CastInChannel}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#CastInChannel`
- **Sub class of:** [Fixing](#Fixing)

### Cavity barrier {#CavityBarrier}

Barrier fitted in a ventilated cavity to limit the spread of fire and smoke through the cavity; modelled here as a kind of gasket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#CavityBarrier`
- **Sub class of:** [Gasket](#Gasket)

### Cavity wall system {#CavityWallSystem}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#CavityWallSystem`
- **Sub class of:** [Facade system](#FacadeSystem)

### Cementboard {#Cementboard}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Cementboard`
- **Sub class of:** [Board](#Board)

### Channel {#Channel}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Channel`
- **Sub class of:** [Gasket](#Gasket)

### Closed state {#ClosedState}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#ClosedState`
- **Sub class of:** [Cavity barrier](#CavityBarrier)

### Curtain wall system {#CurtainWallSystem}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#CurtainWallSystem`
- **Sub class of:** [Facade system](#FacadeSystem)

### Curved {#Curved}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Curved`
- **Sub class of:** [Facade shape](#FacadeShape)

### CW frame member {#CWFrameMember}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#CWFrameMember`
- **Sub class of:** [Linear component](#LinearComponent)

### CW frame member properties {#CWFrameMemberProperties}

Specific properties of curtain wall frame members

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#CWFrameMemberProperties`

### CW system {#CWSystem}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#CWSystem`
- **Sub class of:** [CW frame member properties](#CWFrameMemberProperties)

### Dead Load Bracket {#DeadLoadBracket}

Dead load bracket

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#DeadLoadBracket`
- **Sub class of:** [Bracket](#Bracket)

### DGU {#DGU}

Double glazing unit: two panes of glass held apart by a spacer around a sealed gap. The gap gives the glazing its thermal and acoustic performance.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#DGU`
- **Sub class of:** [Facade cladding](#FacadeCladding)

*Example images:*

![DGU — example](https://w3id.org/adiro/adiro_facade_domain/exampleImage/DGU_01.png)

### Double laminated {#DoubleLaminated}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#DoubleLaminated`
- **Sub class of:** [Glazing properties](#GlazingProperties)

### EPDM {#EPDM}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#EPDM`
- **Sub class of:** [Membrane](#Membrane)

### Extruded {#Extruded}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Extruded`
- **Sub class of:** [Frame type](#FrameType)

### Fabricated {#Fabricated}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Fabricated`
- **Sub class of:** [Frame type](#FrameType)

### Facade cladding {#FacadeCladding}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#FacadeCladding`
- **Sub class of:** [Panel component](#PanelComponent)

### Facade component {#FacadeComponent}

Component of a facade system; a type of drawing element

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#FacadeComponent`
- **Sub class of:** `metadata:DrawingElement`

### Facade secondary structure {#FacadeSecondaryStructure}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#FacadeSecondaryStructure`
- **Sub class of:** [Linear component](#LinearComponent)

### Facade shape {#FacadeShape}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#FacadeShape`
- **Sub class of:** `dcommon:GeometricProperties`

### Facade system {#FacadeSystem}

Facade system - part of support type; a type of drawing element

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#FacadeSystem`
- **Sub class of:** `metadata:DrawingElement`
- **Restrictions:** `metadata:contains` some [Facade component](#FacadeComponent)

### Faceted {#Faceted}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Faceted`
- **Sub class of:** [Facade shape](#FacadeShape)

### Fin {#Fin}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Fin`
- **Sub class of:** [Linear component](#LinearComponent)

### Firestop {#Firestop}

Linear seal that closes a gap in a fire-rated construction, such as the joint between a facade and a floor slab, to slow the passage of fire and smoke; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Firestop`
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![Firestop — example](https://w3id.org/adiro/adiro_facade_domain/exampleImage/Firestop_01.png)

### Fixing {#Fixing}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Fixing`
- **Sub class of:** [Point component](#PointComponent)

### Flipper {#Flipper}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Flipper`
- **Sub class of:** [Gasket](#Gasket)

### Frame type {#FrameType}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#FrameType`
- **Sub class of:** [CW frame member properties](#CWFrameMemberProperties)

### Gasket {#Gasket}

Compressible strip, typically elastomeric, fitted between facade parts to seal the joint against air and water; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Gasket`
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![Gasket — example](https://w3id.org/adiro/adiro_facade_domain/exampleImage/Gasket_01.png)

### Glazing properties {#GlazingProperties}

Specific properties of glazing elements

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#GlazingProperties`

### Glazing retention {#GlazingRetention}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#GlazingRetention`
- **Sub class of:** [CW frame member properties](#CWFrameMemberProperties)

### GRC {#GRC}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#GRC`
- **Sub class of:** [Precast system](#PrecastSystem)

### Helping hand {#HelpingHandBracket}

Helping hand bracket

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#HelpingHandBracket`
- **Sub class of:** [Bracket](#Bracket)

### Hollow gasket shape {#HollowGasketShape}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#HollowGasketShape`
- **Sub class of:** [Gasket](#Gasket)

### Insulation {#Insulation}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Insulation`
- **Sub class of:** [Panel component](#PanelComponent)

### Laminated {#Laminated}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Laminated`
- **Sub class of:** [Glazing properties](#GlazingProperties)

### Linear component {#LinearComponent}

Element category - linear facade component

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#LinearComponent`
- **Sub class of:** [Facade component](#FacadeComponent)

### Localised penetration {#LocalisedPenetration}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#LocalisedPenetration`
- **Sub class of:** [Point component](#PointComponent)

### Louvre {#Louvre}

Fixed or adjustable slatted opening that lets air pass while keeping out rain and direct view; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Louvre`
- **Sub class of:** [Linear component](#LinearComponent)

### Masonry {#Masonry}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Masonry`
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Membrane {#Membrane}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Membrane`
- **Sub class of:** [Panel component](#PanelComponent)

### Mineral wool {#MineralWool}

Insulation made of spun mineral fibres. In a facade it limits heat loss and, being non-combustible, supports fire performance, typically behind spandrel panels; a type of insulation.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#MineralWool`
- **Sub class of:** [Insulation](#Insulation)

*Example images:*

![Mineral wool — example](https://w3id.org/adiro/adiro_facade_domain/exampleImage/MineralWool_01.png)

### Monolithic {#Monolithic}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Monolithic`
- **Sub class of:** [Glazing properties](#GlazingProperties)

### Mullion {#Mullion}

Vertical frame member of a curtain wall. It carries the glazing or panels and passes wind load to the building structure; a type of curtain-wall frame member.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Mullion`
- **Sub class of:** [CW frame member](#CWFrameMember)

*Example images:*

![Mullion — example](https://w3id.org/adiro/adiro_facade_domain/exampleImage/Mullion_01.png)

### O-gasket {#OGasket}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#OGasket`
- **Sub class of:** [Hollow gasket shape](#HollowGasketShape)

### Open state {#OpenState}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#OpenState`
- **Sub class of:** [Cavity barrier](#CavityBarrier)

### Other insulation {#OtherInsulation}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#OtherInsulation`
- **Sub class of:** [Insulation](#Insulation)

### P-gasket {#PGasket}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#PGasket`
- **Sub class of:** [Hollow gasket shape](#HollowGasketShape)

### Panel component {#PanelComponent}

Element category - panel-type facade component

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#PanelComponent`
- **Sub class of:** [Facade component](#FacadeComponent)

### Planar {#Planar}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Planar`
- **Sub class of:** [Facade shape](#FacadeShape)

### Plasterboard {#Plasterboard}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Plasterboard`
- **Sub class of:** [Board](#Board)

### Point component {#PointComponent}

Element category - point-type facade component

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#PointComponent`
- **Sub class of:** [Facade component](#FacadeComponent)

### Precast concrete {#PrecastConcrete}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#PrecastConcrete`
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Precast restraint {#PrecastRestraintBracket}

Precast restraint bracket

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#PrecastRestraintBracket`
- **Sub class of:** [Bracket](#Bracket)

### Precast system {#PrecastSystem}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#PrecastSystem`
- **Sub class of:** [Facade system](#FacadeSystem)

### Profiled metal {#ProfiledMetal}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#ProfiledMetal`
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Push-in {#PushIn}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#PushIn`
- **Sub class of:** [Solid gasket shape](#SolidGasketShape)

### Rail {#Rail}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Rail`
- **Sub class of:** [Facade secondary structure](#FacadeSecondaryStructure)

### Rainscreen {#RainscreenSystem}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#RainscreenSystem`
- **Sub class of:** [Facade system](#FacadeSystem)

### Reflvet {#Reflvet}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Reflvet`
- **Sub class of:** [Gasket](#Gasket)

### Roof cladding {#RoofCladding}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#RoofCladding`
- **Sub class of:** [Panel component](#PanelComponent)

### Screw {#Screw}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Screw`
- **Sub class of:** [Fixing](#Fixing)

### Sealant {#Sealant}

Soft material applied wet into a joint between facade parts. It cures to seal the joint against air and water; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Sealant`
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![Sealant — example](https://w3id.org/adiro/adiro_facade_domain/exampleImage/Sealant_01.png)

### Semi Unitised Curtain Wall {#SemiUnitisedCurtainWall}

Semi-unitised curtain wall

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#SemiUnitisedCurtainWall`
- **Sub class of:** [Curtain wall system](#CurtainWallSystem)

### Serrated/Sawtooth {#SerratedSawtooth}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#SerratedSawtooth`
- **Sub class of:** [Facade shape](#FacadeShape)

### SFS {#SFS}

Steel Frame System

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#SFS`
- **Sub class of:** [Backing wall](#BackingWall)

### Shelf angle {#ShelfAngle}

Angle section fixed to the edge of a floor slab. It supports facade elements, such as spandrel insulation or a panel, along the slab edge; a type of facade secondary structure.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#ShelfAngle`
- **Sub class of:** [Facade secondary structure](#FacadeSecondaryStructure)

*Example images:*

![Shelf angle — example](https://w3id.org/adiro/adiro_facade_domain/exampleImage/ShelfAngle_01.png)

### Silicone {#Silicone}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Silicone`
- **Sub class of:** [Sealant](#Sealant)

### Slide-in {#SlideIn}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#SlideIn`
- **Sub class of:** [Solid gasket shape](#SolidGasketShape)

### Small panels {#SmallPanels}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#SmallPanels`
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Solid gasket shape {#SolidGasketShape}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#SolidGasketShape`
- **Sub class of:** [Gasket](#Gasket)

### SSG (Structural silicone glazing) {#SSG}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#SSG`
- **Sub class of:** [Glazing retention](#GlazingRetention)

### Stick {#Stick}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Stick`
- **Sub class of:** [CW system](#CWSystem)

### Stick Curtain Wall {#StickCurtainWall}

Stick curtain wall

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#StickCurtainWall`
- **Sub class of:** [Curtain wall system](#CurtainWallSystem)

### TGU {#TGU}

Triple Glazed Unit

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#TGU`
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Timber cassette {#TimberCassette}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#TimberCassette`
- **Sub class of:** [Roof cladding](#RoofCladding)

### Toggle {#Toggle}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Toggle`
- **Sub class of:** [Glazing retention](#GlazingRetention)

### Transom {#Transom}

Horizontal frame member of a curtain wall. It spans between mullions and carries the glazing or panels above and below it; a type of curtain-wall frame member.

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Transom`
- **Sub class of:** [CW frame member](#CWFrameMember)

*Example images:*

![Transom — example](https://w3id.org/adiro/adiro_facade_domain/exampleImage/Transom_01.png)

### UMPC {#UMPC}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#UMPC`
- **Sub class of:** [Precast system](#PrecastSystem)

### Unitised {#Unitised}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Unitised`
- **Sub class of:** [CW system](#CWSystem)

### Unitised Curtain Wall {#UnitisedCurtainWall}

Unitised curtain wall

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#UnitisedCurtainWall`
- **Sub class of:** [Curtain wall system](#CurtainWallSystem)

### VCL (Vapour control layer) {#VCL}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#VCL`
- **Sub class of:** [Insulation](#Insulation)

### Waterproofing {#WaterproofingMembrane}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#WaterproofingMembrane`
- **Sub class of:** [Membrane](#Membrane)

### Wedge {#Wedge}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#Wedge`
- **Sub class of:** [Solid gasket shape](#SolidGasketShape)

### Welded bolt {#WeldedBolt}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#WeldedBolt`
- **Sub class of:** [Fixing](#Fixing)

### Window system {#WindowSystem}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#WindowSystem`
- **Sub class of:** [Linear component](#LinearComponent)

### Wood fibre {#WoodFibre}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#WoodFibre`
- **Sub class of:** [Insulation](#Insulation)

### Zig-zag {#ZigZag}

- **IRI:** `https://w3id.org/adiro/adiro_facade_domain#ZigZag`
- **Sub class of:** [Facade shape](#FacadeShape)
