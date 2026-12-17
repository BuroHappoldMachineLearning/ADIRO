# Adiro Facade Discipline

<div class="adiro-actions" markdown="span">
<details class="adiro-version">
<summary class="md-button">Version 6.0.0 (latest)</summary>
<ul>
<li><a href="./" class="adiro-version-current" aria-current="page">6.0.0 (latest)</a></li>
<li><a href="5.0.4/">5.0.4</a></li>
<li><a href="5.0.3/">5.0.3</a></li>
<li><a href="5.0.2/">5.0.2</a></li>
<li><a href="5.0.1/">5.0.1</a></li>
<li><a href="5.0.0/">5.0.0</a></li>
<li><a href="../adiro_facade_domain/">adiro_facade_domain 4.0.1</a></li>
<li><a href="../adiro_facade_domain/4.0.0/">adiro_facade_domain 4.0.0</a></li>
<li><a href="../aec_facade_domain/">aec_facade_domain 3.0.1</a></li>
<li><a href="../aec_facade_domain/3.0.0/">aec_facade_domain 3.0.0</a></li>
<li><a href="../aec_facade_domain/2.0.2/">aec_facade_domain 2.0.2</a></li>
<li><a href="../aec_facade_domain/2.0.1/">aec_facade_domain 2.0.1</a></li>
<li><a href="../aec_facade_domain/2.0.0/">aec_facade_domain 2.0.0</a></li>
<li><a href="../aec_facade_domain/1.0.0/">aec_facade_domain 1.0.0</a></li>
</ul>
</details>
[![OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/OntoCanvas.png){ .ontocanvas-icon } Open in OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_facade_discipline.html){ .md-button target=_blank }
[:material-file-document-outline: TTL source](https://w3id.org/adiro/adiro_facade_discipline.ttl){ .md-button }
[:material-file-code: pyLODE HTML](https://w3id.org/adiro/adiro_facade_discipline.html){ .md-button }
</div>

Facade-engineering concepts and symbols, such as curtain-wall systems and glazing units. It is a discipline-specific module at the end of the dependency chain, building on the drawing-metadata and discipline-core modules.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline`
- **Versioned IRI:** `https://w3id.org/adiro/adiro_facade_discipline/6.0.0`
- **Imports:** `adiro_discipline_core`, `adiro_drawing_metadata`

## Interactive view

<iframe src="https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_facade_discipline.html" title="Adiro Facade Discipline in OntoCanvas" loading="lazy" style="width: 100%; height: 480px; border: 1px solid var(--md-default-fg-color--lightest); border-radius: 4px;"></iframe>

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
    class adiro_provenance,adiro_geometry,adiro_drawing_metadata,adiro_drawing_symbology,adiro_discipline_core base;
    classDef current fill:#f58a1f,stroke:#16305f,stroke-width:3px,color:#16305f;
    class adiro_facade_discipline current;
```

## Classes

### Add-on {#AddOn}

A frame type in which the curtain-wall profiles are fixed onto a separate supporting structure, which carries the loads.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#AddOn`
- **Comment:** The supporting structure is typically of steel or timber sections.
- **Sub class of:** [Frame type](#FrameType)

### Backing wall {#BackingWall}

The inner wall behind a facade's cladding, to which the cladding is fixed and which usually carries the insulation and the airtight layer; a type of panel component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#BackingWall`
- **Sub class of:** [Panel component](#PanelComponent)

*Example images:*

![Backing wall — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/BackingWall_01.png)

### Blockwork {#Blockwork}

A backing wall built of concrete blocks laid in mortar, to which the cladding is fixed; a type of backing wall.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Blockwork`
- **Sub class of:** [Backing wall](#BackingWall)

*Example images:*

![Blockwork — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Blockwork_01.png)

### Bracket {#Bracket}

Connection element that fixes a facade component back to the building structure and carries its loads; a type of point component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Bracket`
- **Comment:** The component it fixes is, for example, a curtain-wall frame or a cladding panel.
- **Sub class of:** [Point component](#PointComponent)

*Example images:*

![Bracket — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Bracket_01.png)

### Breather {#BreatherMembrane}

A membrane that resists liquid water and wind but lets water vapour through, so that moisture can leave the wall; a type of membrane.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#BreatherMembrane`
- **Sub class of:** [Membrane](#Membrane)

*Example images:*

![Breather — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/BreatherMembrane_01.png)

### Capped {#Capped}

A glazing retention in which the glazing or panels are clamped along their edges by an outer pressure plate, covered by a cap that shows on the face of the wall.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Capped`
- **Sub class of:** [Glazing retention](#GlazingRetention)

*Example images:*

![Capped — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Capped_01.png)

### Capping {#Capping}

A cover profile fixed along the outer face of a frame member, over the joint between the glazing or panels, which finishes the joint and may hold the infill in place; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Capping`
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![Capping — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Capping_01.png)

### Cast-in channel {#CastInChannel}

A metal channel cast into the edge of a concrete slab or wall, to which brackets are bolted at positions that can be adjusted along it; a type of fixing.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#CastInChannel`
- **Sub class of:** [Fixing](#Fixing)

*Example images:*

![Cast-in channel — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/CastInChannel_01.png)

### Cavity barrier {#CavityBarrier}

Barrier fitted in a ventilated cavity to limit the spread of fire and smoke through the cavity; a type of gasket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#CavityBarrier`
- **Comment:** It is modelled here as a kind of gasket.
- **Sub class of:** [Gasket](#Gasket)

*Example images:*

![Cavity barrier — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/CavityBarrier_01.png)

### Cavity wall system {#CavityWallSystem}

A wall of two leaves separated by a cavity, the outer leaf usually of masonry and tied back to the inner leaf; a type of facade system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#CavityWallSystem`
- **Sub class of:** [Facade system](#FacadeSystem)

### Cementboard {#Cementboard}

A board of cement reinforced with fibres or mesh, which resists moisture; a type of board.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Cementboard`
- **Sub class of:** [Facade Board](#Board)

### Channel {#Channel}

A gasket with a U-shaped section in which the edge of the glass or panel sits; a type of gasket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Channel`
- **Sub class of:** [Gasket](#Gasket)

*Example images:*

![Channel — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Channel_01.png)

### Closed state {#ClosedState}

A cavity barrier that fills the cavity completely once it is installed; a type of cavity barrier.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#ClosedState`
- **Sub class of:** [Cavity barrier](#CavityBarrier)

### Curtain wall system {#CurtainWallSystem}

A non-loadbearing facade of a frame filled with glazing or panels, hung off the building structure, to which it passes only its own weight and the wind load on it; a type of facade system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#CurtainWallSystem`
- **Sub class of:** [Facade system](#FacadeSystem)

*Example images:*

![Curtain wall system — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/CurtainWallSystem_01.png)

### Curved {#Curved}

A facade shape that follows a continuous curve.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Curved`
- **Sub class of:** [Facade shape](#FacadeShape)

### CW frame member {#CWFrameMember}

A linear member of a curtain-wall frame, such as a mullion or a transom, which carries the glazing or panels; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#CWFrameMember`
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![CW frame member — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/CWFrameMember_01.png)

### CW frame member properties {#CWFrameMemberProperties}

Specific properties of curtain wall frame members

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#CWFrameMemberProperties`

### CW system {#CWSystem}

How a curtain wall is built: as a stick or a unitised system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#CWSystem`
- **Sub class of:** [CW frame member properties](#CWFrameMemberProperties)

### Dead Load Bracket {#DeadLoadBracket}

A bracket that carries the weight of a facade component to the building structure; a type of bracket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#DeadLoadBracket`
- **Sub class of:** [Bracket](#Bracket)

*Example images:*

![Dead Load Bracket — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/DeadLoadBracket_01.png)

### DGU {#DGU}

Double glazing unit: two panes of glass held apart by a spacer around a sealed gap.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#DGU`
- **Comment:** The gap gives the glazing its thermal and acoustic performance.
- **Sub class of:** [Facade cladding](#FacadeCladding)

*Example images:*

![DGU — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/DGU_01.png)

### Double laminated {#DoubleLaminated}

Glazing with two laminated panes, as when both panes of a double glazing unit are laminated.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#DoubleLaminated`
- **Sub class of:** [Glazing properties](#GlazingProperties)

### EPDM {#EPDM}

A membrane of EPDM (ethylene propylene diene monomer) synthetic rubber, which seals the joints and junctions of a facade against water and air; a type of membrane.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#EPDM`
- **Sub class of:** [Membrane](#Membrane)

### Extruded {#Extruded}

A frame type in which the frame member is a profile formed by extrusion, usually of aluminium.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Extruded`
- **Sub class of:** [Frame type](#FrameType)

### Fabricated {#Fabricated}

A frame type in which the frame member is built up from plates or sections, usually of steel, cut and welded together.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Fabricated`
- **Sub class of:** [Frame type](#FrameType)

### Facade Board {#Board}

A rigid flat sheet, such as cementboard or plasterboard, used as a lining or sheathing in the layers of a facade; a type of panel component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Board`
- **Sub class of:** [Panel component](#PanelComponent)

*Example images:*

![Facade Board — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Board_01.png)

### Facade cladding {#FacadeCladding}

The outer layer of a facade, which forms its visible face and protects the layers behind it from the weather; a type of panel component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#FacadeCladding`
- **Sub class of:** [Panel component](#PanelComponent)

### Facade component {#FacadeComponent}

Component of a facade system; a type of drawing element

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#FacadeComponent`
- **Sub class of:** [`admeta:DrawingElement`](adiro_drawing_metadata.md#DrawingElement)

### Facade Fin {#Fin}

A slender blade that projects from the face of a facade, either to shade it or to stiffen the glazing; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Fin`
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![Facade Fin — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Fin_01.png)

### Facade secondary structure {#FacadeSecondaryStructure}

Structure, such as a rail or a shelf angle, that carries a facade's loads to the building's primary structure; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#FacadeSecondaryStructure`
- **Sub class of:** [Linear component](#LinearComponent)

### Facade shape {#FacadeShape}

The overall form of a facade: planar, curved, faceted, serrated or zig-zag.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#FacadeShape`
- **Sub class of:** [`adcore:GeometricProperties`](adiro_discipline_core.md#GeometricProperties)

### Facade system {#FacadeSystem}

An assembly of facade components that forms all or part of a building's facade, such as a curtain wall; a type of drawing element.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#FacadeSystem`
- **Sub class of:** [`admeta:DrawingElement`](adiro_drawing_metadata.md#DrawingElement)
- **Restrictions:** [`admeta:contains`](adiro_drawing_metadata.md#contains) some [Facade component](#FacadeComponent)

### Faceted {#Faceted}

A facade shape that follows a curve with a series of flat panels set at an angle to each other.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Faceted`
- **Sub class of:** [Facade shape](#FacadeShape)

### Firestop {#Firestop}

Linear seal that closes a gap in a fire-rated construction to slow the passage of fire and smoke; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Firestop`
- **Comment:** The gap it closes is, for example, the joint between a facade and a floor slab.
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![Firestop — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Firestop_01.png)

### Fixing {#Fixing}

A fastener, such as a screw or a bolt, that connects a facade component to another or to the structure at a point; a type of point component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Fixing`
- **Sub class of:** [Point component](#PointComponent)

### Flipper {#Flipper}

A gasket with a flexible flap, or fin, that presses against the glass to seal the joint; a type of gasket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Flipper`
- **Sub class of:** [Gasket](#Gasket)

*Example images:*

![Flipper — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Flipper_01.png)

### Frame type {#FrameType}

How a curtain-wall frame member is made: extruded, fabricated or add-on.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#FrameType`
- **Sub class of:** [CW frame member properties](#CWFrameMemberProperties)

### Gasket {#Gasket}

Compressible strip, typically elastomeric, fitted between facade parts to seal the joint against air and water; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Gasket`
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![Gasket — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Gasket_01.png)

### Glazing properties {#GlazingProperties}

The properties that describe how glazing is made, such as whether it is monolithic, laminated or double laminated.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#GlazingProperties`

### Glazing retention {#GlazingRetention}

How the glazing or panels are held in a curtain-wall frame: capped, by structural silicone glazing, or by toggles.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#GlazingRetention`
- **Sub class of:** [CW frame member properties](#CWFrameMemberProperties)

### GRC {#GRC}

Glass-fibre reinforced concrete: a precast facade system of thin panels of cement-based concrete reinforced with glass fibres; a type of precast system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#GRC`
- **Sub class of:** [Precast system](#PrecastSystem)

### Helping hand {#HelpingHandBracket}

An L-shaped bracket fixed to the building structure that holds the rails of a cladding sub-frame off the wall; a type of bracket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#HelpingHandBracket`
- **Sub class of:** [Bracket](#Bracket)

*Example images:*

![Helping hand — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/HelpingHandBracket_01.png)

### Hollow gasket shape {#HollowGasketShape}

A gasket with a hollow section, which seals as its hollow core is compressed, such as an O-gasket or a P-gasket; a type of gasket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#HollowGasketShape`
- **Sub class of:** [Gasket](#Gasket)

*Example images:*

![Hollow gasket shape — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/HollowGasketShape_01.png)

### Insulation {#Insulation}

A layer of a facade whose role is to limit the flow of heat through it; a type of panel component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Insulation`
- **Sub class of:** [Panel component](#PanelComponent)

*Example images:*

![Insulation — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Insulation_01.png)

### Laminated {#Laminated}

Glazing of two or more panes of glass bonded together by a plastic interlayer, which holds the pieces in place if the glass breaks.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Laminated`
- **Sub class of:** [Glazing properties](#GlazingProperties)

### Linear component {#LinearComponent}

A facade component that is essentially linear, such as a frame member, a fin or a gasket; a type of facade component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#LinearComponent`
- **Sub class of:** [Facade component](#FacadeComponent)

### Localised penetration {#LocalisedPenetration}

A local place where an element passes through a layer of the facade and interrupts it; a type of point component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#LocalisedPenetration`
- **Comment:** The element is, for example, a service pipe, a duct or a bracket.
- **Sub class of:** [Point component](#PointComponent)

### Louvre {#Louvre}

Fixed or adjustable slatted opening that lets air pass while keeping out rain and direct view; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Louvre`
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![Louvre — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Louvre_01.png)

### Masonry {#Masonry}

Cladding built of units such as brick, block or stone laid in mortar; a type of facade cladding.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Masonry`
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Membrane {#Membrane}

A thin, flexible sheet in the layers of a facade that controls the passage of water, air or water vapour; a type of panel component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Membrane`
- **Sub class of:** [Panel component](#PanelComponent)

### Mineral wool {#MineralWool}

Insulation made of spun mineral fibres. In a facade it limits heat loss and, being non-combustible, supports fire performance; a type of insulation.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#MineralWool`
- **Comment:** It is typically placed behind spandrel panels.
- **Sub class of:** [Insulation](#Insulation)

*Example images:*

![Mineral wool — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/MineralWool_01.png)

### Monolithic {#Monolithic}

Glazing of a single pane of glass, with no interlayer.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Monolithic`
- **Sub class of:** [Glazing properties](#GlazingProperties)

### Mullion {#Mullion}

Vertical frame member of a curtain wall. It carries the glazing or panels and passes wind load to the building structure; a type of curtain-wall frame member.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Mullion`
- **Sub class of:** [CW frame member](#CWFrameMember)

*Example images:*

![Mullion — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Mullion_01.png)

### O-gasket {#OGasket}

A hollow gasket whose section is a closed ring, like the letter O; a type of hollow gasket shape.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#OGasket`
- **Sub class of:** [Hollow gasket shape](#HollowGasketShape)

*Example images:*

![O-gasket — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/OGasket_01.png)

### Open state {#OpenState}

A cavity barrier that leaves an air gap for the cavity's ventilation and closes it by swelling when exposed to fire; a type of cavity barrier.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#OpenState`
- **Sub class of:** [Cavity barrier](#CavityBarrier)

### Other insulation {#OtherInsulation}

Insulation of a material that the other kinds of insulation do not name; a type of insulation.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#OtherInsulation`
- **Sub class of:** [Insulation](#Insulation)

### P-gasket {#PGasket}

A hollow gasket whose section is a hollow bulb with a flat tail, like the letter P; the tail is held in the frame and the bulb is compressed; a type of hollow gasket shape.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#PGasket`
- **Sub class of:** [Hollow gasket shape](#HollowGasketShape)

*Example images:*

![P-gasket — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/PGasket_01.png)

### Panel component {#PanelComponent}

A facade component that is essentially a panel or sheet, such as cladding, insulation or a membrane; a type of facade component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#PanelComponent`
- **Sub class of:** [Facade component](#FacadeComponent)

### Planar {#Planar}

A facade shape that lies in a single flat plane.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Planar`
- **Sub class of:** [Facade shape](#FacadeShape)

### Plasterboard {#Plasterboard}

A board of gypsum plaster faced with paper, used as an internal lining; a type of board.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Plasterboard`
- **Sub class of:** [Facade Board](#Board)

### Point component {#PointComponent}

A facade component at a discrete point, such as a bracket, a fixing or a localised penetration; a type of facade component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#PointComponent`
- **Sub class of:** [Facade component](#FacadeComponent)

### Precast concrete {#PrecastConcrete}

Cladding of concrete panels cast off site and fixed to the building; a type of facade cladding.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#PrecastConcrete`
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Precast restraint {#PrecastRestraintBracket}

A bracket that restrains a precast concrete panel against movement and wind load without carrying its weight; a type of bracket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#PrecastRestraintBracket`
- **Sub class of:** [Bracket](#Bracket)

*Example images:*

![Precast restraint — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/PrecastRestraintBracket_01.png)

### Precast system {#PrecastSystem}

A facade built from panels cast off site in concrete or another cement-based material and fixed to the building structure; a type of facade system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#PrecastSystem`
- **Sub class of:** [Facade system](#FacadeSystem)

*Example images:*

![Precast system — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/PrecastSystem_01.png)

### Profiled metal {#ProfiledMetal}

Cladding of thin metal sheet formed into a repeating corrugated or trapezoidal profile; a type of facade cladding.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#ProfiledMetal`
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Push-in {#PushIn}

A solid gasket fitted by pushing its foot into a groove of the frame; a type of solid gasket shape.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#PushIn`
- **Sub class of:** [Solid gasket shape](#SolidGasketShape)

*Example images:*

![Push-in — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/PushIn_01.png)

### Rail {#Rail}

A linear member of a cladding sub-frame, fixed to brackets, to which the cladding is fixed; a type of facade secondary structure.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Rail`
- **Sub class of:** [Facade secondary structure](#FacadeSecondaryStructure)

*Example images:*

![Rail — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Rail_01.png)

### Rainscreen {#RainscreenSystem}

A facade whose outer cladding sheds most of the rain in front of a drained and ventilated cavity, with the airtight and watertight line on the backing wall behind it; a type of facade system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#RainscreenSystem`
- **Sub class of:** [Facade system](#FacadeSystem)

*Example images:*

![Rainscreen — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/RainscreenSystem_01.png)

### Rebate gasket {#RebateGasket}

A gasket in the glazing rebate of a curtain-wall frame, the channel the glass or infill panel sits in, that seals the glass or infill to the frame as part of the air and water barrier; a type of gasket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#RebateGasket`
- **Comment:** In windows and doors the term is also used for the seal in the rebate between an opening sash and its frame. Corresponds to the Uniclass 2015 product group Pr_35_90_33_20, Curtain wall glazing and panel gaskets (https://uniclass.thenbs.com/taxon/pr_35_90_33_20). It replaces [Reflvet](#Reflvet), a misread label of the original facade vocabulary (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87).
- **Sub class of:** [Gasket](#Gasket)

*Example images:*

![Rebate gasket — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/RebateGasket_01.png)

### Reflvet {#Reflvet}

Deprecated: a misread of the original facade vocabulary's label; use [RebateGasket](#RebateGasket) (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87). Everything typed with this class is also typed with that class.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Reflvet`
- **Sub class of:**
    - [Gasket](#Gasket)
    - [Rebate gasket](#RebateGasket)

### Roof cladding {#RoofCladding}

The outer, weather-resisting layer of a roof; a type of panel component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#RoofCladding`
- **Sub class of:** [Panel component](#PanelComponent)

### Screw {#Screw}

A threaded fastener driven into a material to fix a component to it; a type of fixing.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Screw`
- **Sub class of:** [Fixing](#Fixing)

*Example images:*

![Screw — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Screw_01.png)

### Sealant {#Sealant}

Soft material applied wet into a joint between facade parts. It cures to seal the joint against air and water; a type of linear component.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Sealant`
- **Sub class of:** [Linear component](#LinearComponent)

*Example images:*

![Sealant — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Sealant_01.png)

### Semi Unitised Curtain Wall {#SemiUnitisedCurtainWall}

A curtain wall whose frame is erected on site, as in a stick system, and whose glazing or panels are fitted as prefabricated units; a type of curtain-wall system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#SemiUnitisedCurtainWall`
- **Sub class of:** [Curtain wall system](#CurtainWallSystem)

*Example images:*

![Semi Unitised Curtain Wall — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/SemiUnitisedCurtainWall_01.png)

### Serrated/Sawtooth {#SerratedSawtooth}

A facade shape of repeated asymmetric folds, in which each panel is set at an angle to the facade line and meets the next at a step, like the teeth of a saw.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#SerratedSawtooth`
- **Sub class of:** [Facade shape](#FacadeShape)

### SFS {#SFS}

A backing wall framed from light-gauge steel studs and rails, to which the facade's cladding is fixed; a type of backing wall.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#SFS`
- **Comment:** SFS stands for steel frame system.
- **Sub class of:** [Backing wall](#BackingWall)

*Example images:*

![SFS — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/SFS_01.png)

### Shelf angle {#ShelfAngle}

Angle section fixed to the edge of a floor slab. It supports facade elements along the slab edge; a type of facade secondary structure.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#ShelfAngle`
- **Comment:** The elements it supports are, for example, spandrel insulation or a panel.
- **Sub class of:** [Facade secondary structure](#FacadeSecondaryStructure)

*Example images:*

![Shelf angle — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/ShelfAngle_01.png)

### Silicone {#Silicone}

A sealant based on silicone rubber, which cures to a flexible and durable seal; a type of sealant.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Silicone`
- **Sub class of:** [Sealant](#Sealant)

### Slide-in {#SlideIn}

A solid gasket fitted by sliding it lengthwise along a groove of the frame; a type of solid gasket shape.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#SlideIn`
- **Sub class of:** [Solid gasket shape](#SolidGasketShape)

*Example images:*

![Slide-in — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/SlideIn_01.png)

### Small panels {#SmallPanels}

Cladding made of small panels, where what counts as small depends on the cladding material; a type of facade cladding.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#SmallPanels`
- **Comment:** The thresholds come from practice, not from a standard: for a metal rainscreen, panels under about 500 mm in their longer dimension; for stone cladding, where 500 mm is a normal size, panels under about 300 mm.
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Solid gasket shape {#SolidGasketShape}

A gasket with a solid section, without a hollow core, such as a push-in, slide-in or wedge gasket; a type of gasket.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#SolidGasketShape`
- **Sub class of:** [Gasket](#Gasket)

*Example images:*

![Solid gasket shape — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/SolidGasketShape_01.png)

### SSG (Structural silicone glazing) {#SSG}

Structural silicone glazing: a glazing retention in which the glass is bonded to the frame with structural silicone, so that no cap shows on the outside.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#SSG`
- **Sub class of:** [Glazing retention](#GlazingRetention)

*Example images:*

![SSG (Structural silicone glazing) — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/SSG_01.png)

### Stick {#Stick}

The value of [CWSystem](#CWSystem) for a curtain wall assembled on site from individual mullions and transoms, as a [StickCurtainWall](#StickCurtainWall) is.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Stick`
- **Sub class of:** [CW system](#CWSystem)

### Stick Curtain Wall {#StickCurtainWall}

A curtain wall assembled on site from individual mullions and transoms, into which the glazing or panels are then fitted; a type of curtain-wall system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#StickCurtainWall`
- **Sub class of:** [Curtain wall system](#CurtainWallSystem)

*Example images:*

![Stick Curtain Wall — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/StickCurtainWall_01.png)

### TGU {#TGU}

Triple glazing unit: three panes of glass held apart by spacers around two sealed gaps.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#TGU`
- **Sub class of:** [Facade cladding](#FacadeCladding)

### Timber cassette {#TimberCassette}

A backing wall or infill of prefabricated timber-framed panels, or cassettes, that sits behind the cladding and typically restrains it; a type of backing wall.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#TimberCassette`
- **Sub class of:** [Backing wall](#BackingWall)

*Example images:*

![Timber cassette — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/TimberCassette_01.png)

### Toggle {#Toggle}

A glazing retention in which the glazing unit is held by small toggles that engage its edge and are fixed to the frame, leaving a narrow joint on the outside.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Toggle`
- **Sub class of:** [Glazing retention](#GlazingRetention)

*Example images:*

![Toggle — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Toggle_01.png)

### Transom {#Transom}

Horizontal frame member of a curtain wall. It spans between mullions and carries the glazing or panels above and below it; a type of curtain-wall frame member.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Transom`
- **Sub class of:** [CW frame member](#CWFrameMember)

*Example images:*

![Transom — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Transom_01.png)

### UHPC {#UHPC}

A precast facade system of ultra-high-performance concrete, whose panels are typically thinner than other precast units; a type of precast system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#UHPC`
- **Sub class of:** [Precast system](#PrecastSystem)

*Example images:*

![UHPC — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/UHPC_01.png)

### UMPC {#UMPC}

Deprecated: use [UHPC](#UHPC), the class that replaces it under its correct name: UMPC was a misreading of UHPC, ultra-high-performance concrete (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87). Everything typed with this class is also typed with that class.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#UMPC`
- **Sub class of:**
    - [Precast system](#PrecastSystem)
    - [UHPC](#UHPC)

### Unitised {#Unitised}

The value of [CWSystem](#CWSystem) for a curtain wall made of prefabricated, factory-glazed units, as a [UnitisedCurtainWall](#UnitisedCurtainWall) is.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Unitised`
- **Sub class of:** [CW system](#CWSystem)

### Unitised Curtain Wall {#UnitisedCurtainWall}

A curtain wall made of prefabricated, factory-glazed units that are hung on the building structure and joined to each other on site; a type of curtain-wall system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#UnitisedCurtainWall`
- **Sub class of:** [Curtain wall system](#CurtainWallSystem)

*Example images:*

![Unitised Curtain Wall — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/UnitisedCurtainWall_01.png)

### VCL (Vapour control layer) {#VCL}

Vapour control layer: a membrane that limits the passage of water vapour from the warm, inner side of a wall into its layers, where it could condense; a type of membrane.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#VCL`
- **Sub class of:** [Membrane](#Membrane)

*Example images:*

![VCL (Vapour control layer) — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/VCL_01.png)

### Waterproofing {#WaterproofingMembrane}

A membrane that keeps liquid water out of the construction behind it; a type of membrane.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#WaterproofingMembrane`
- **Sub class of:** [Membrane](#Membrane)

*Example images:*

![Waterproofing — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/WaterproofingMembrane_01.png)

### Wedge {#Wedge}

A solid gasket pushed in after the glazing, between the glazing and the frame, which wedges the glazing in place and compresses the seal; a type of solid gasket shape.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#Wedge`
- **Sub class of:** [Solid gasket shape](#SolidGasketShape)

*Example images:*

![Wedge — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/Wedge_01.png)

### Welded bolt {#WeldedBolt}

A threaded bolt or stud welded to a steel member, to which a component is fixed with a nut; a type of fixing.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#WeldedBolt`
- **Sub class of:** [Fixing](#Fixing)

*Example images:*

![Welded bolt — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/WeldedBolt_01.png)

### Window system {#WindowSystem}

An assembly of framed windows, their frames and glazing, fitted into openings of a facade; a type of facade system.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#WindowSystem`
- **Sub class of:** [Facade system](#FacadeSystem)

*Example images:*

![Window system — example](https://w3id.org/adiro/adiro_facade_discipline/exampleImage/WindowSystem_01.png)

### Wood fibre {#WoodFibre}

Insulation made of wood fibres pressed into boards or batts; a type of insulation.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#WoodFibre`
- **Sub class of:** [Insulation](#Insulation)

### Zig-zag {#ZigZag}

A facade shape of repeated symmetric folds, whose flat panels alternate in direction about the facade line.

- **IRI:** `https://w3id.org/adiro/adiro_facade_discipline#ZigZag`
- **Sub class of:** [Facade shape](#FacadeShape)
