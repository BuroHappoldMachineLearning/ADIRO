# Adiro Provenance

<div class="adiro-actions" markdown="span">
<details class="adiro-version">
<summary class="md-button">Version 4.0.0 (latest)</summary>
<ul>
<li><a href="./" class="adiro-version-current" aria-current="page">4.0.0 (latest)</a></li>
<li><a href="3.0.2/">3.0.2</a></li>
<li><a href="3.0.1/">3.0.1</a></li>
<li><a href="3.0.0/">3.0.0</a></li>
<li><a href="2.3.2/">2.3.2</a></li>
<li><a href="2.3.1/">2.3.1</a></li>
<li><a href="2.3.0/">2.3.0</a></li>
<li><a href="2.2.0/">2.2.0</a></li>
<li><a href="2.1.0/">2.1.0</a></li>
<li><a href="2.0.0/">2.0.0</a></li>
<li><a href="../aec_provenance/">aec_provenance 1.1.0</a></li>
<li><a href="../aec_provenance/1.0.1/">aec_provenance 1.0.1</a></li>
<li><a href="../aec_provenance/1.0.0/">aec_provenance 1.0.0</a></li>
</ul>
</details>
[![OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/OntoCanvas.png){ .ontocanvas-icon } Open in OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_provenance.html){ .md-button target=_blank }
[:material-file-document-outline: TTL source](https://w3id.org/adiro/adiro_provenance.ttl){ .md-button }
[:material-file-code: pyLODE HTML](https://w3id.org/adiro/adiro_provenance.html){ .md-button }
</div>

Foundational, domain-neutral module for provenance. It lets any value inferred from a drawing be recorded as an assertion that carries its own source, confidence, and how it was produced, aligned to W3C PROV-O. The drawing modules import it.

- **IRI:** `https://w3id.org/adiro/adiro_provenance`
- **Versioned IRI:** `https://w3id.org/adiro/adiro_provenance/4.0.0`

## Interactive view

<iframe src="https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=https://w3id.org/adiro/adiro_provenance.html" title="Adiro Provenance in OntoCanvas" loading="lazy" style="width: 100%; height: 480px; border: 1px solid var(--md-default-fg-color--lightest); border-radius: 4px;"></iframe>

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
    class adiro_geometry,adiro_drawing_metadata,adiro_drawing_symbology,adiro_discipline_core,adiro_facade_discipline base;
    classDef current fill:#f58a1f,stroke:#16305f,stroke-width:3px,color:#16305f;
    class adiro_provenance current;
```

## Classes

### Acceptance Status {#AcceptanceStatus}

Whether an assertion was taken into the direct properties of its subject: [Pending](#Pending) (not yet decided), [Accepted](#Accepted) or [Rejected](#Rejected).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#AcceptanceStatus`
- **Comment:** Only an [Accepted](#Accepted) assertion that has a value is promoted by [mapsToProperty](#mapsToProperty).
- **One of:**
    - [Pending](#Pending)
    - [Accepted](#Accepted)
    - [Rejected](#Rejected)

### Activity {#Activity}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. Disjoint with [prov:Entity](#Entity) in PROV-O - see prov:Entity above.

- **IRI:** `http://www.w3.org/ns/prov#Activity`

### Agent {#Agent}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at.

- **IRI:** `http://www.w3.org/ns/prov#Agent`

### Assertion {#Assertion}

Records a value an extraction step read from a drawing, so that a person or a rule can accept or reject it before it becomes a statement about the drawing.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Assertion`
- **Comment:** It can also record that no value was settled on, with an outcome ([hasOutcome](#hasOutcome)) instead of a value. Not to be confused with the assertion axioms of OWL (a class or property assertion), which are statements of the ontology itself: an Assertion is a reified claim held in the data for review. Reifying the claim (rather than attaching the value straight to a subject) lets each printed occurrence carry its own provenance - which region asserted it ([hasSource](#hasSource)), what produced it ([hasInferenceMeta](#hasInferenceMeta)), and with what confidence ([hasConfidence](#hasConfidence)) - independently of the value it states. The value is a literal ([hasLiteralValue](#hasLiteralValue)) for datatype-valued kinds or an entity ([hasValueEntity](#hasValueEntity)) for object-valued kinds. It becomes a direct statement on its subject only once it is [Accepted](#Accepted) ([hasAcceptance](#hasAcceptance)), by tooling and never by reasoning. Conflicting assertions across sources are surfaced, not silently merged, and a later one that replaces an earlier says so with supersedes. A kind of [InferredEntity](#InferredEntity), so it carries the shared provenance/confidence; in PROV-O terms the [prov:Entity](#Entity) an extraction produced, which is why the PROV alignment is seated across two classes rather than all on one. It replaces [FieldAssertion](#FieldAssertion) (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390).
- **Sub class of:** [Inferred Entity](#InferredEntity)

### Assertion Kind {#AssertionKind}

What an assertion states of its subject, kept as data: the property of its subject that the assertion fills, the names it is printed under and the type of its value. Each kind is an individual of this class, usually in a scheme of kinds, so a new kind is a new individual and not a new class or property.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#AssertionKind`
- **Comment:** For example, the scale, the client or who drew a drawing (title-block fields, in the [TitleblockFieldScheme](adiro_drawing_metadata.md#TitleblockFieldScheme) of adiro_drawing_metadata), a reference's target, or a detection's type ([DetectedType](#DetectedType)). An Assertion names its kind with [hasAssertionKind](#hasAssertionKind). A kind carries the names it is printed under (skos:prefLabel and skos:altLabel, in each language), examples of values (skos:example), the type of its value ([expectedRange](#expectedRange)) and the property an accepted value becomes ([mapsToProperty](#mapsToProperty)), whose domain is the class of the subject the value is about. A kind can be kept out of every scheme, so that it is never looked for, as [UnidentifiedField](adiro_drawing_metadata.md#UnidentifiedField) is in adiro_drawing_metadata. Called a kind, not a type: rdf:type means membership of a class, and a kind is an individual. It replaces [FieldKind](#FieldKind) (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390).
- **Sub class of:** [Concept](#Concept)

### Assertion Outcome {#AssertionOutcome}

What a search for a field found, when it settled on no value, or why it did not search: [Empty](#Empty), [Illegible](#Illegible), [NotPrinted](#NotPrinted), [NotFound](#NotFound), [Failed](#Failed), [Inconclusive](#Inconclusive) or [NotAttempted](#NotAttempted).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#AssertionOutcome`
- **Comment:** An assertion that has a value needs no outcome (the value is its outcome), and an assertion has a value or an outcome, never both. A [TextReading](#TextReading) that read no text has an outcome from the same list ([hasReadingOutcome](#hasReadingOutcome)); [Inconclusive](#Inconclusive) and [NotAttempted](#NotAttempted) are for an assertion only.
- **One of:**
    - [Empty](#Empty)
    - [Illegible](#Illegible)
    - [Not printed](#NotPrinted)
    - [Not found](#NotFound)
    - [Failed](#Failed)
    - [Inconclusive](#Inconclusive)
    - [Not attempted](#NotAttempted)

### Concept {#Concept}

Typing stub for the SKOS class of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative definition lives at the source that rdfs:isDefinedBy points at. ADIRO uses it as the superclass of [AssertionKind](#AssertionKind) and as the range of [hasAssertionKind](#hasAssertionKind).

- **IRI:** `http://www.w3.org/2004/02/skos/core#Concept`

### Configuration {#Configuration}

The settings a step of an extraction used, kept as text ([configurationContent](#configurationContent)).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Configuration`
- **Comment:** For example, a prompt, rendering settings, size limits and model parameters. ADIRO does not model what is inside, so any setting can be recorded without a new term. A configuration is identified by its content: the same content used on thousands of pages should be one individual. A step records that it used a configuration with [prov:used](#used); where the configuration varies from page to page, as a prompt can, the [InferenceMeta](#InferenceMeta) of that page records it. A resolution is not a configuration: coordinates depend on it, so it is recorded on the coordinate frame it gives ([resolutionDpi](adiro_geometry.md#resolutionDpi), in adiro_geometry).
- **Sub class of:** [Entity](#Entity)

### Document (ISO 21597-1) {#Document}

Typing stub for the ISO 21597-1 (ICDD) term Document, edition 1: an abstract reference to a document inside or outside a container. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at.

- **IRI:** `https://standards.iso.org/iso/21597/-1/ed-1/en/Container#Document`

### Drawing File {#DrawingFile}

A reference to a document in which drawings are stored: not the bytes, but what identifies and locates them (name, media type, content hash, where it was obtained from, where it is stored, when and by whom it was made and last changed, how many pages it has).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#DrawingFile`
- **Comment:** The content hash is its identity; the storage location is a fact that changes when the file is moved, and more than one is allowed (copies), while the source location is where the file came from. A subclass of the ISO 21597-1 Document, which is likewise a reference.
- **Sub class of:**
    - [Document (ISO 21597-1)](#Document)
    - [Entity](#Entity)

### Entity {#Entity}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. PROV-O declares prov:Entity owl:disjointWith [prov:Activity](#Activity), which is why the alignment below is seated carefully: an [Assertion](#Assertion) is the Entity produced, an [InferenceMeta](#InferenceMeta) is the Activity that produced it, and nothing may be both.

- **IRI:** `http://www.w3.org/ns/prov#Entity`

### Field Assertion {#FieldAssertion}

Deprecated: use [Assertion](#Assertion), the class that replaces it under a name that does not presuppose a field: an assertion also records a reference's target or a detection's type (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390). Everything typed with this class is also typed with that class.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#FieldAssertion`
- **Sub class of:** [Assertion](#Assertion)

### Field Kind {#FieldKind}

Deprecated: use [AssertionKind](#AssertionKind), the class that replaces it under a name that does not presuppose a field: a kind also names a reference's target or a detection's type (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390). Everything typed with this class is also typed with that class.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#FieldKind`
- **Sub class of:** [Assertion Kind](#AssertionKind)

### File Page {#FilePage}

One page of one [DrawingFile](#DrawingFile), counted from 1; a single-page or raster file has page 1.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#FilePage`
- **Comment:** It holds what is true of the page itself: its number, the file it belongs to, its rotation and its display size in points. A drawing is linked to the page it is on, and a coordinate frame reads the page in one coordinate convention.
- **Sub class of:** [Entity](#Entity)

### Inference Meta {#InferenceMeta}

Provenance metadata for an inferred or extracted assertion: what produced it ([inferredBy](#inferredBy) / [inferredWith](#inferredWith)), the source it was derived from ([inferredFrom](#inferredFrom)), and when ([inferredAt](#inferredAt)).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#InferenceMeta`
- **Comment:** Modelled as a separate object so several assertions can share one inference record and so provenance can be added without touching the value. Analogous to DANO's DrawingElementMeta, but aligned to PROV-O: this is the [prov:Activity](#Activity) that produced the assertion, NOT a [prov:Entity](#Entity). PROV-O declares those two owl:disjointWith, so the distinction is load-bearing rather than stylistic. In an extraction run, each step (detecting a region, reading text, extracting fields) is an InferenceMeta with the model that step used, and is part of the run ([dcterms:isPartOf](#isPartOf)), itself a prov:Activity; the [Configuration](#Configuration) a step used (a prompt, rendering settings) is recorded with [prov:used](#used). A step may record when it started ([prov:startedAtTime](#startedAtTime)) as well as when it ended ([inferredAt](#inferredAt)). A run records [prov:endedAtTime](#endedAtTime) only when it completed its work, a run that continues an interrupted one is [prov:wasInformedBy](#wasInformedBy) it, and each run is part of (dcterms:isPartOf) the extraction job it belongs to.
- **Sub class of:** [Activity](#Activity)

### Inferred Entity {#InferredEntity}

Anything ADIRO infers or extracts that carries its own provenance and confidence - the shared superclass of everything an inference/extraction step produces as a first-class, provenance-bearing individual.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#InferredEntity`
- **Comment:** A value claim ([Assertion](#Assertion), here) is one; a spatial localisation (a [BoundingBox](adiro_geometry.md#BoundingBox), in adiro_geometry) is another. It exists so that [hasInferenceMeta](#hasInferenceMeta) and [hasConfidence](#hasConfidence) apply uniformly to any such product, not only to a value claim: a detected box is an inferred entity with its own producer and score, distinct from the confidence in the value read at that box. In PROV-O terms this is the [prov:Entity](#Entity) an inference activity generated. The producing step can be a model or a person: a human annotation (a box drawn by hand, a field typed in) is an inference step performed by a person, recorded with [inferredBy](#inferredBy) that person (an adprov:Person) and no [inferredWith](#inferredWith), and it carries a confidence only if one is given. A model's output and a person's label are told apart by who inferredBy is.
- **Sub class of:** [Entity](#Entity)

### Organisation {#Organisation}

A legal entity: the client, the originator, a legal owner or a responsible department named on a drawing, or the organisation that made or saved a file.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Organisation`
- **Comment:** Modelled as a class rather than a string so that one organisation recurring across many drawings is a single individual, which is what makes cross-drawing questions answerable.
- **Sub class of:**
    - [Organisation (ISO 21597-1)](#Organisation)
    - [Party](#Party)

### Organisation (ISO 21597-1) {#Organisation}

Typing stub for the ISO 21597-1 (ICDD) term Organisation, edition 1. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at.

- **IRI:** `https://standards.iso.org/iso/21597/-1/ed-1/en/Container#Organisation`

### Party {#Party}

A person or an organisation: whoever made, saved or is named on something.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Party`
- **Comment:** Abstract: every party is exactly a [Person](#Person) or an [Organisation](#Organisation), never both and never neither (their disjoint union), as in ISO 21597-1. Software that produced a file is not a party; a PROV activity records it.
- **Sub class of:**
    - [Agent](#Agent)
    - [Party (ISO 21597-1)](#Party)

### Party (ISO 21597-1) {#Party}

Typing stub for the ISO 21597-1 (ICDD) term Party, edition 1: the generalisation of an organisation and a person. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at.

- **IRI:** `https://standards.iso.org/iso/21597/-1/ed-1/en/Container#Party`

### Person {#Person}

A named individual: a person named on a drawing (the author, a checker, an approver) or who made or saved a file.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Person`
- **Comment:** Transcribed as printed, so possibly only initials. The role is expressed by the property that points to the person, not by subclassing.
- **Sub class of:**
    - [Party](#Party)
    - [Person (ISO 21597-1)](#Person)

### Person (ISO 21597-1) {#Person}

Typing stub for the ISO 21597-1 (ICDD) term Person, edition 1. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at.

- **IRI:** `https://standards.iso.org/iso/21597/-1/ed-1/en/Container#Person`

### Step Kind {#StepKind}

What a step of an extraction did: [RegionDetection](#RegionDetection), [TextRecognition](#TextRecognition), [FieldExtraction](#FieldExtraction) or [EntityLinking](#EntityLinking).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#StepKind`
- **Comment:** A closed list, so a new kind of step is a new value and not a new class. It tells steps apart when they use the same model. It does not tell what a step looked for: a region detection may look for a title block or for a printed number, which the step states with [looksFor](#looksFor). A page that a region detection used, with nothing it looked for found on it, was searched by that step for that class and has none, unless the step failed (an [errorMessage](#errorMessage) on the step). A region detection that matches the page's text does not use a page that has no text layer (it records no [prov:used](#used) of it), so such a page is not counted as searched. After an [EntityLinking](#EntityLinking) step, [NotFound](#NotFound) means that the identifier was read and no entity in the index matched it, not that nothing was read; it is no more confirmed than after another step, since the index may lack the entity or the match may have been missed.
- **One of:**
    - [Region detection](#RegionDetection)
    - [Text recognition](#TextRecognition)
    - [Field extraction](#FieldExtraction)
    - [Entity linking](#EntityLinking)

### Text Reading {#TextReading}

The text a step read from one region, or from a whole page ([isReadingOf](#isReadingOf)), as it is printed and whether or not any of it was read as a field, so a drawing can be found by any word on it.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#TextReading`
- **Comment:** The region is, for example, a title block. The text is [readText](#readText), with the language as the literal's language tag when it is known. A reading that read nothing has an outcome instead ([hasReadingOutcome](#hasReadingOutcome)): the region holds no text ([Empty](#Empty)), it cannot be read ([Illegible](#Illegible)), or the step failed ([Failed](#Failed), with its [errorMessage](#errorMessage)). A kind of [InferredEntity](#InferredEntity): each reading has the step that produced it ([hasInferenceMeta](#hasInferenceMeta)), so two runs that read the same region keep two readings.
- **Sub class of:** [Inferred Entity](#InferredEntity)

## Object Properties

### acceptedBy {#acceptedBy}

The agent that accepted or rejected this assertion: a person for a review, or a software agent for a pipeline rule.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#acceptedBy`
- **Domain:** [Assertion](#Assertion)
- **Range:** [Agent](#Agent)

### assertedAbout {#assertedAbout}

The subject the claim is ABOUT - the thing a validated assertion is promoted onto.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#assertedAbout`
- **Comment:** Distinct from [hasSource](#hasSource), which records where the claim was read FROM: a drawn-by name is read from a title-block region (hasSource) but is a claim about a particular [DrawingRevision](adiro_drawing_metadata.md#DrawingRevision) (assertedAbout), and a sheet has many revisions, so the subject cannot be recovered from the region alone. Without it, [mapsToProperty](#mapsToProperty) names a property but nothing names the individual to hang it on, and promotion is not expressible. No rdfs:range is asserted: the subjects differ per kind - [Titleblock](adiro_drawing_metadata.md#Titleblock), [DrawingSheet](adiro_drawing_metadata.md#DrawingSheet), DrawingRevision, [DrawingPackage](adiro_drawing_metadata.md#DrawingPackage), [Project](adiro_drawing_metadata.md#Project) - and a narrower range would entail those subjects are of a type they are not.
- **Domain:** [Assertion](#Assertion)

### assertedBy {#assertedBy}

Deprecated: use [hasSource](#hasSource), the property that replaces it under a name that does not suggest an agent: the element states the value, it does not assert it (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/400). A statement made with this property is also a statement of that property.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#assertedBy`
- **Sub property of:** [hasSource](#hasSource)
- **Domain:** [Field Assertion](#FieldAssertion)

### assertsFieldKind {#assertsFieldKind}

Deprecated: use [hasAssertionKind](#hasAssertionKind), the property that replaces it under a name that does not presuppose a field (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390). A statement made with this property is also a statement of that property.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#assertsFieldKind`
- **Sub property of:** [hasAssertionKind](#hasAssertionKind)
- **Domain:** [Field Assertion](#FieldAssertion)
- **Range:** [Concept](#Concept)

### belongsToFile {#belongsToFile}

The [DrawingFile](#DrawingFile) that a [FilePage](#FilePage) is a page of.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#belongsToFile`
- **Comment:** To go from a file to its pages, use the inverse path ^adprov:belongsToFile (ADIRO declares no named inverse properties).
- **Domain:** [File Page](#FilePage)
- **Range:** [Drawing File](#DrawingFile)

### fileCreatedBy {#fileCreatedBy}

The party that made the file in the storage system, usually whoever saved it.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#fileCreatedBy`
- **Comment:** Not the drawing's author, which is [isAuthoredBy](adiro_drawing_metadata.md#isAuthoredBy) in adiro_drawing_metadata; a close match to, not the same as, Dublin Core creator and ICDD createdBy.
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** [Party](#Party)

### fileModifiedBy {#fileModifiedBy}

A party that modified the file in the storage system. More than one is allowed.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#fileModifiedBy`
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** [Party](#Party)

### hasAcceptance {#hasAcceptance}

Whether this assertion was taken into the direct properties of its subject (an [AcceptanceStatus](#AcceptanceStatus)).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasAcceptance`
- **Comment:** An assertion with no acceptance recorded is as good as [Pending](#Pending).
- **Domain:** [Assertion](#Assertion)
- **Range:** [Acceptance Status](#AcceptanceStatus)

### hasAssertionKind {#hasAssertionKind}

The kind of this assertion: an [AssertionKind](#AssertionKind), usually in a scheme of kinds.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasAssertionKind`
- **Comment:** For example, the title-block field for the scale or for the client. Keeping the kind as data, rather than a property per kind, lets the names and synonyms of a field live on its kind and keeps the number of properties small. The range is [skos:Concept](#Concept), the superclass of [AssertionKind](#AssertionKind). It replaces [assertsFieldKind](#assertsFieldKind) (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390).
- **Domain:** [Assertion](#Assertion)
- **Range:** [Concept](#Concept)

### hasInferenceMeta {#hasInferenceMeta}

Links an inferred entity to the [InferenceMeta](#InferenceMeta) describing what produced it, from where, and when. Aligned to [prov:wasGeneratedBy](#wasGeneratedBy): the entity (a [prov:Entity](#Entity)) was generated by the inference (a [prov:Activity](#Activity)).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasInferenceMeta`
- **Comment:** For example, an [Assertion](#Assertion) or a [BoundingBox](adiro_geometry.md#BoundingBox).
- **Sub property of:** [wasGeneratedBy](#wasGeneratedBy)
- **Domain:** [Inferred Entity](#InferredEntity)
- **Range:** [Inference Meta](#InferenceMeta)

### hasOutcome {#hasOutcome}

What the search for this field found, when it settled on no value, or why it did not search (an [AssertionOutcome](#AssertionOutcome)).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasOutcome`
- **Comment:** An assertion with a [hasLiteralValue](#hasLiteralValue) or a [hasValueEntity](#hasValueEntity) has no outcome.
- **Domain:** [Assertion](#Assertion)
- **Range:** [Assertion Outcome](#AssertionOutcome)

### hasReadingOutcome {#hasReadingOutcome}

Why a [TextReading](#TextReading) holds no text (an [AssertionOutcome](#AssertionOutcome)): the region holds none ([Empty](#Empty)), it cannot be read ([Illegible](#Illegible)), or the step failed ([Failed](#Failed)).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasReadingOutcome`
- **Comment:** A reading with [readText](#readText) has no outcome. A property of its own rather than [hasOutcome](#hasOutcome), whose domain is [Assertion](#Assertion): a reading is not a claim about a field.
- **Domain:** [Text Reading](#TextReading)
- **Range:** [Assertion Outcome](#AssertionOutcome)

### hasSource {#hasSource}

The drawing element the assertion rests on: what on the drawing states the value, such as the region it was read from, the printed identifier a step matched or the detection whose type is asserted.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasSource`
- **Comment:** The region is, for example, a [Titleblock](adiro_drawing_metadata.md#Titleblock) or a [Layout](adiro_drawing_metadata.md#Layout). This is the provenance that lets the same kind asserted from different sources be distinguished (e.g. a drawing's scale read from the title block versus the same drawing's scale read from a general note), which a fixed domain on a per-field property cannot express. The source is not the subject ([assertedAbout](#assertedAbout): whose value it is) nor the agent ([inferredBy](#inferredBy) and [inferredWith](#inferredWith), on the step). It specialises [prov:wasDerivedFrom](#wasDerivedFrom): the assertion was derived from the element, which the step that made it used ([inferredFrom](#inferredFrom), a sub-property of [prov:used](#used)); of all the entities an assertion is derived from, it names the one its value rests on. It replaces [assertedBy](#assertedBy), a name that suggested an agent (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/400).
- **Sub property of:** [wasDerivedFrom](#wasDerivedFrom)
- **Domain:** [Assertion](#Assertion)

### hasStepKind {#hasStepKind}

What kind of step of an extraction this [InferenceMeta](#InferenceMeta) is: one of the values of [StepKind](#StepKind).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasStepKind`
- **Domain:** [Inference Meta](#InferenceMeta)
- **Range:** [Step Kind](#StepKind)

### hasValueEntity {#hasValueEntity}

For object-valued kinds, the entity that is the asserted value.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasValueEntity`
- **Comment:** For example, a [Person](#Person) or an [Organisation](#Organisation). Used instead of [hasLiteralValue](#hasLiteralValue) when the field references a thing rather than states a string, which is what makes cross-drawing questions ('everything checked by X') answerable. No rdfs:range is asserted, on purpose: the value can be a class, as in an assertion of [DetectedType](#DetectedType), whose value is the class of a detected entity (the class IRI is then also used as an individual, which OWL 2 allows), and a range would make a reasoner infer that every such class is an individual of the range (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348).
- **Domain:** [Assertion](#Assertion)

### inferredBy {#inferredBy}

The actor, organisation or software that produced this inference: a person (an adprov:Person) when a human annotated, a software agent when a model predicted.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#inferredBy`
- **Comment:** Aligned to [prov:wasAssociatedWith](#wasAssociatedWith) - the agent the inference activity was associated with.
- **Sub property of:** [wasAssociatedWith](#wasAssociatedWith)
- **Domain:** [Inference Meta](#InferenceMeta)
- **Range:** [Agent](#Agent)

### inferredFrom {#inferredFrom}

The source the value was derived from. Aligned to [prov:used](#used) - the activity used this source.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#inferredFrom`
- **Comment:** For example, the origin file, page or region.
- **Sub property of:** [used](#used)
- **Domain:** [Inference Meta](#InferenceMeta)

### inferredWith {#inferredWith}

The algorithm or model (ideally with version) used to produce this inference. Distinct from [inferredBy](#inferredBy), which names the responsible actor; inferredWith names the tool.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#inferredWith`
- **Comment:** Aligned to [prov:used](#used) - the activity used this model.
- **Sub property of:** [used](#used)
- **Domain:** [Inference Meta](#InferenceMeta)

### isPartOf {#isPartOf}

Typing stub for the DCMI Metadata Terms property of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative definition lives at the source that rdfs:isDefinedBy points at. ADIRO uses it between the steps of an extraction run and the run: each step (an [InferenceMeta](#InferenceMeta), such as detecting the title block or reading its text) is part of the run (a [prov:Activity](#Activity)) it was performed in. A run is in turn part of the extraction job it belongs to (a prov:Activity): the runs that together extract one input with the same settings, a run that continues an interrupted one included, as does a run started again with the same settings after one that recorded nothing.

- **IRI:** `http://purl.org/dc/terms/isPartOf`

### isReadingOf {#isReadingOf}

What a [TextReading](#TextReading) read: a region, or a whole page (a [FilePage](#FilePage)).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#isReadingOf`
- **Comment:** The region is, for example, a title block (admeta:Titleblock). No range is declared, because the regions are defined by the modules that use this one.
- **Domain:** [Text Reading](#TextReading)

### looksFor {#looksFor}

The class of region or thing a step of an extraction looks for, so that a page the step used and on which none was found can be read as searched for that class.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#looksFor`
- **Comment:** Its value is, for example, admeta:Titleblock or adsym:ReferenceSymbol. The value is a named class, used as a value (punning), never owl:Thing or another reserved IRI. No rdfs:range is declared, on purpose, for the reason given on [hasValueEntity](#hasValueEntity): a range would make every class used as a value an instance of it. A step that looks for several classes states each, one looksFor per class. It is what lets a query tell a search for a title block from a search for a printed number when both are region detections ([hasStepKind](#hasStepKind)).
- **Domain:** [Inference Meta](#InferenceMeta)

### supersedes {#supersedes}

The earlier assertion that this one replaces about the same field of the same subject: a person's correction of a model's value, or a later value after a not-found.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#supersedes`
- **Comment:** It takes effect when this assertion is accepted: until then the earlier one stays in force, and an accepted assertion replaces every one it supersedes, directly or through others. The earlier one stays as a record. Explicit, so a query does not depend on timestamps.
- **Domain:** [Assertion](#Assertion)
- **Range:** [Assertion](#Assertion)

### used {#used}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. (rdfs:domain [prov:Activity](#Activity), rdfs:range [prov:Entity](#Entity))

- **IRI:** `http://www.w3.org/ns/prov#used`

### wasAssociatedWith {#wasAssociatedWith}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. (rdfs:domain [prov:Activity](#Activity), rdfs:range [prov:Agent](#Agent))

- **IRI:** `http://www.w3.org/ns/prov#wasAssociatedWith`

### wasDerivedFrom {#wasDerivedFrom}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. (rdfs:domain [prov:Entity](#Entity), rdfs:range prov:Entity). ADIRO uses it between two [DrawingFile](#DrawingFile)s: a file made from another one (a format conversion, a page split out of a PDF) was derived from it, and only the original records a [sourceLocation](#sourceLocation). Its sub-property [hasSource](#hasSource) links an assertion to the drawing element its value rests on.

- **IRI:** `http://www.w3.org/ns/prov#wasDerivedFrom`

### wasGeneratedBy {#wasGeneratedBy}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. (rdfs:domain [prov:Entity](#Entity), rdfs:range [prov:Activity](#Activity))

- **IRI:** `http://www.w3.org/ns/prov#wasGeneratedBy`

### wasInformedBy {#wasInformedBy}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. (rdfs:domain [prov:Activity](#Activity), rdfs:range prov:Activity). ADIRO uses it between two extraction runs: a run that continues an interrupted one was informed by it, because it used what the earlier run recorded to decide what to skip. It links two runs, each a whole; a step is part of its run ([dcterms:isPartOf](#isPartOf)), not informed by it.

- **IRI:** `http://www.w3.org/ns/prov#wasInformedBy`

### wasRevisionOf {#wasRevisionOf}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. (rdfs:domain [prov:Entity](#Entity), rdfs:range prov:Entity; in PROV-O a sub-property of [prov:wasDerivedFrom](#wasDerivedFrom)). ADIRO uses it between two versions of an accepted index that an entity-linking step matches against, such as the drawing-set index of UC-03: a new version records the version it revises, so the results linked against an earlier version, which may now be wrong, can be found and linked again (GitHub issue #371). A version that no other version revises is the latest.

- **IRI:** `http://www.w3.org/ns/prov#wasRevisionOf`

## Datatype Properties

### acceptedAt {#acceptedAt}

When this assertion was accepted or rejected.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#acceptedAt`
- **Domain:** [Assertion](#Assertion)
- **Range:** `xsd:dateTime`

### acceptedUnder {#acceptedUnder}

An IRI naming the versioned policy under which this assertion was accepted: a confidence-threshold rule of the pipeline, or the annotation protocol and mapping version of a ground-truth campaign.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#acceptedUnder`
- **Comment:** The threshold itself lives in the policy, not on each assertion, so a policy can be re-evaluated later.
- **Domain:** [Assertion](#Assertion)
- **Range:** `xsd:anyURI`

### capturedCaption {#capturedCaption}

The caption/label text exactly as printed on the drawing for this assertion.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#capturedCaption`
- **Comment:** For example, 'Verfasser' or 'Dwg. Desc.'. Retained even when the kind is uncertain, so the ground truth of what was on the sheet is never lost and mapping can be revisited later.
- **Domain:** [Assertion](#Assertion)
- **Range:** `xsd:string`

### configurationContent {#configurationContent}

The content of a [Configuration](#Configuration), as text: the prompt as sent, or the settings serialised in the format the step reads them in, kept verbatim so a step can be repeated with exactly the same settings.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#configurationContent`
- **Comment:** It is published with the data, so it carries no credentials: keys, tokens and private endpoints are removed before it is recorded.
- **Domain:** [Configuration](#Configuration)
- **Range:** `xsd:string`

### contentHash {#contentHash}

The hash of the bytes of the file, as a hexadecimal string.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#contentHash`
- **Comment:** It identifies the content: two files with the same hash and algorithm are the same bytes, wherever they are stored, and a hash that no longer matches means an extraction was made from other bytes.
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:string`

### displayHeightPt {#displayHeightPt}

The effective height of the page in points after the recorded page mapping (rotation and cropping); supports bounds checks on coordinates.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#displayHeightPt`
- **Comment:** The measured size of this page of this file, not the paper format the drawing is meant for ([sheetSize](adiro_drawing_metadata.md#sheetSize)).
- **Domain:** [File Page](#FilePage)
- **Range:** `xsd:decimal`

### displayWidthPt {#displayWidthPt}

The effective width of the page in points after the recorded page mapping (rotation and cropping); supports bounds checks on coordinates.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#displayWidthPt`
- **Comment:** The measured size of this page of this file, not the paper format the drawing is meant for ([sheetSize](adiro_drawing_metadata.md#sheetSize)).
- **Domain:** [File Page](#FilePage)
- **Range:** `xsd:decimal`

### endedAtTime {#endedAtTime}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. (rdfs:domain [prov:Activity](#Activity), rdfs:range xsd:dateTime). ADIRO's own :inferredAt declares rdfs:range xsd:dateTime, so the precision is asserted where it belongs - on the term this suite owns.

- **IRI:** `http://www.w3.org/ns/prov#endedAtTime`

### errorMessage {#errorMessage}

The error that stopped a step, as the step reported it.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#errorMessage`
- **Comment:** On an inferred entity whose outcome is [Failed](#Failed) (a reading, an assertion), it is the error that stopped the step producing it. On a step (an [InferenceMeta](#InferenceMeta)), it says that the step itself failed before it produced anything, so a page it used was not searched: a region detection that timed out is a failure, not a page with no region on it. It is published with the data, so credentials, keys and private addresses are removed before it is recorded.
- **Domain:** ([Inferred Entity](#InferredEntity) or [Inference Meta](#InferenceMeta))
- **Range:** `xsd:string`

### fileCreatedAt {#fileCreatedAt}

When the file was created, as the storage system records it.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#fileCreatedAt`
- **Comment:** Not the drawing's issue date ([issueDate](adiro_drawing_metadata.md#issueDate)).
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:dateTime`

### fileModifiedAt {#fileModifiedAt}

When the file was last modified, as the storage system records it.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#fileModifiedAt`
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:dateTime`

### fileName {#fileName}

The name of the file, with its extension, as the storage system gives it.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#fileName`
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:string`

### fileSize {#fileSize}

The size of the file in bytes.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#fileSize`
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:nonNegativeInteger`

### hasConfidence {#hasConfidence}

Confidence of the inference behind an inferred entity, as a decimal in [0,1]: the score a model gives, or, for a human annotation, absent (or 1 when the annotator is taken as certain).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasConfidence`
- **Comment:** Applies to any [InferredEntity](#InferredEntity) - the confidence in a value claim ([Assertion](#Assertion)) and the confidence in a detected localisation (a [BoundingBox](adiro_geometry.md#BoundingBox) in adiro_geometry) are separate values, each carried on the individual it belongs to. Carried on the individual rather than on a triple, which keeps confidence in the graph without requiring RDF-star or statement reification. The range is an OWL 2 datatype restriction on xsd:decimal with minInclusive 0 and maxInclusive 1, so the [0,1] bound is asserted rather than only described in prose. Note this cannot fire in CI today: the reasoning gate runs over the T-Box in src/ and the repository holds no instance data, so the bound becomes enforceable when an A-Box exists (GitHub issue #22).
- **Domain:** [Inferred Entity](#InferredEntity)
- **Range:** _anonymous class_

### hashAlgorithm {#hashAlgorithm}

The algorithm that produced the [contentHash](#contentHash), for example sha256.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hashAlgorithm`
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:string`

### hasLiteralValue {#hasLiteralValue}

For datatype-valued kinds, the literal value asserted, kept verbatim (not normalised, expanded or translated at extraction time).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#hasLiteralValue`
- **Domain:** [Assertion](#Assertion)
- **Range:** `rdfs:Literal`

### inferredAt {#inferredAt}

The time the inference was produced. Aligned to [prov:endedAtTime](#endedAtTime) - when the inference activity ended.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#inferredAt`
- **Sub property of:** [endedAtTime](#endedAtTime)
- **Domain:** [Inference Meta](#InferenceMeta)
- **Range:** `xsd:dateTime`

### mediaType {#mediaType}

The IANA media type of the file.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#mediaType`
- **Comment:** For example, application/pdf or image/tiff.
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:string`

### pageCount {#pageCount}

The number of pages of the file: 1 for a single-page or raster file.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#pageCount`
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:positiveInteger`

### pageNumber {#pageNumber}

The number of the page within its file, counted from 1; a single-page or raster file has page 1.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#pageNumber`
- **Comment:** A page can be written as an address with the page fragment of RFC 3778 (the file's address followed by #page=3), which counts from 1 as well. A zero-based index, where a program needs one, is this number minus one.
- **Domain:** [File Page](#FilePage)
- **Range:** `xsd:positiveInteger`

### pdfRotationDeg {#pdfRotationDeg}

The rotation recorded for the page, in degrees.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#pdfRotationDeg`
- **Comment:** The page_display_pt coordinates of a coordinate frame already include the recorded page mapping, so this is for interpretation and validation: do not apply the rotation to the coordinates again.
- **Domain:** [File Page](#FilePage)
- **Range:** `xsd:integer`

### readText {#readText}

The text a [TextReading](#TextReading) read, as printed, in reading order. The language, when known, is the literal's language tag ("Erdgeschoss"@de); text whose language is not known is a plain string.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#readText`
- **Domain:** [Text Reading](#TextReading)
- **Range:** `rdfs:Literal`

### sourceLocation {#sourceLocation}

Where the file was obtained from: the address its bytes were fetched from, such as a public archive's download address, or the address in an organisation's own storage when that is the only known origin.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#sourceLocation`
- **Comment:** Unlike [storageLocation](#storageLocation), it does not change when copies are moved. A file made from another file (converted, split into pages) records its origin through [prov:wasDerivedFrom](#wasDerivedFrom) to that file, not a sourceLocation of its own.
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:anyURI`

### sourcePage {#sourcePage}

The page at the file's origin that describes it, such as a catalogue record or a landing page, which is often a more lasting address than the file's own [sourceLocation](#sourceLocation).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#sourcePage`
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:anyURI`

### startedAtTime {#startedAtTime}

Typing stub for the PROV-O term of the same name, declared locally so this module stays self-contained and the reasoning CI resolves offline. A stub is a name, not a definition: the authoritative axioms live at the source that rdfs:isDefinedBy points at. (rdfs:domain [prov:Activity](#Activity), rdfs:range xsd:dateTime). ADIRO uses it for when an extraction run started, and for when an extraction job started; a step may record it too, as PROV-O allows, and records when it ended with [inferredAt](#inferredAt).

- **IRI:** `http://www.w3.org/ns/prov#startedAtTime`

### storageLocation {#storageLocation}

Where a copy of the file is stored: an address in a document-management or cloud storage system, or a path as a file address.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#storageLocation`
- **Comment:** More than one is allowed, and a location changes when the file is moved; the [contentHash](#contentHash) is what stays the same. It may be a relative reference (RFC 3986, such as crops/page-1-titleblock.png), resolved against the root of the dataset the data belongs to, which the data does not record: a dataset that is moved keeps its relative locations. A public release accepts only absolute addresses on its allowed hosts, so a relative location is resolved before release.
- **Domain:** [Drawing File](#DrawingFile)
- **Range:** `xsd:anyURI`

## Annotation Properties

### expectedRange {#expectedRange}

On an [AssertionKind](#AssertionKind): a type its value may have, a datatype or a class. It says whether an assertion of this kind records its value with [hasLiteralValue](#hasLiteralValue) or with [hasValueEntity](#hasValueEntity).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#expectedRange`
- **Comment:** For example, the datatype xsd:string or xsd:date, or the class [Person](#Person) or [Organisation](#Organisation). A kind may state several expected ranges, such as [IssueDateField](adiro_drawing_metadata.md#IssueDateField) (xsd:date and xsd:gYearMonth): each one is a type its value may have, not a type it must have as well (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424).

### mapsToFieldProperty {#mapsToFieldProperty}

Deprecated: use [mapsToProperty](#mapsToProperty), the same annotation under a name that does not presuppose a field (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390). It is a sub-property of mapsToProperty; an annotation property cannot be declared equivalent to another in OWL 2 DL, so a query without inference reads both names until its data is migrated.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#mapsToFieldProperty`
- **Sub property of:** [mapsToProperty](#mapsToProperty)

### mapsToProperty {#mapsToProperty}

On an [AssertionKind](#AssertionKind), the property that an accepted assertion of this kind ([hasAcceptance](#hasAcceptance) Accepted) that has a value becomes, on the subject of the assertion ([assertedAbout](#assertedAbout)): an ADIRO property, or rdf:type for [DetectedType](#DetectedType).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#mapsToProperty`
- **Comment:** For example, ?a [assertedAbout](#assertedAbout) ?s ; [hasAssertionKind](#hasAssertionKind) ?k . ?k mapsToProperty ?p gives ?s ?p with the value. The domain of an ADIRO property it names is the class of the subject, such as [Titleblock](adiro_drawing_metadata.md#Titleblock) for [assertsClient](adiro_drawing_metadata.md#assertsClient) or [Project](adiro_drawing_metadata.md#Project) for [projectNumber](adiro_drawing_metadata.md#projectNumber). When it names rdf:type, as for [DetectedType](#DetectedType), the value is the class that the subject becomes an individual of. Annotation only: the promotion is a query that tooling runs on acceptance, not reasoning. It replaces [mapsToFieldProperty](#mapsToFieldProperty) (https://github.com/BuroHappoldMachineLearning/ADIRO/issues/390).

## Named Individuals

### Accepted {#Accepted}

Taken in, by a pipeline rule (a confidence threshold, named by [acceptedUnder](#acceptedUnder)) or by a person. An accepted assertion that has a value is promoted to a direct property.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Accepted`
- **Type:** [Acceptance Status](#AcceptanceStatus)

### Empty {#Empty}

The field is printed on the drawing but holds no value (a blank cell). The ground-truth observation status 'empty'.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Empty`
- **Type:** [Assertion Outcome](#AssertionOutcome)

### Entity linking {#EntityLinking}

A step that matches a printed identifier to the entity it names in an accepted index, each match recorded as an [Assertion](#Assertion) with [hasValueEntity](#hasValueEntity).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#EntityLinking`
- **Comment:** The identifier is, for example, a drawing number, a layout number or a client name. Not called entity resolution, a name that in the literature usually means finding which records refer to the same thing (deduplication): this step links a mention to an entity that already exists, as entity linking does in natural-language processing. The step records the version of the index it matched against with [prov:used](#used), so that its results can be found and linked again when the index changes. What [NotFound](#NotFound) after it means is in the comment of [StepKind](#StepKind).
- **Type:** [Step Kind](#StepKind)

### Failed {#Failed}

The step did not complete: an error, a timeout or an unreadable input stopped it, so it searched nothing and says nothing about the drawing.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Failed`
- **Comment:** It is retried. The error is recorded with [errorMessage](#errorMessage). Not a ground-truth observation status: it is the extraction's own.
- **Type:** [Assertion Outcome](#AssertionOutcome)

### Field extraction {#FieldExtraction}

A step that turns text or an image into the values of fields, each recorded as an [Assertion](#Assertion).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#FieldExtraction`
- **Comment:** For example, the title, the author and the drawing number.
- **Type:** [Step Kind](#StepKind)

### Illegible {#Illegible}

The field is printed on the drawing but cannot be read. The ground-truth observation status 'illegible'.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Illegible`
- **Type:** [Assertion Outcome](#AssertionOutcome)

### Inconclusive {#Inconclusive}

The step found something but could not settle on a value.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Inconclusive`
- **Comment:** Unlike [NotFound](#NotFound), something was found; unlike [Failed](#Failed), the step completed. Two models that disagree, an answer below the confidence the step requires, or an answer that does not match the printed text are examples; the detailed reason is kept in a record outside the graph, whose identifier the assertion carries (dcterms:identifier). It is reviewed. Not a ground-truth observation status: it is the extraction's own.
- **Type:** [Assertion Outcome](#AssertionOutcome)

### Not attempted {#NotAttempted}

The step did not look for the value, because a value it depends on is missing or not accepted.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#NotAttempted`
- **Comment:** For example, a layout number is looked up only within the drawing its reference names, so it is not looked up while that drawing number has no accepted target. The step records the assertion it depended on with [prov:used](#used), so the cause is one step away, and the value is looked for again once that assertion is accepted. Not used for a value that a step leaves out by design: that scope is part of the step's [Configuration](#Configuration), and no assertion is written for such a value. Not a ground-truth observation status: it is the extraction's own.
- **Type:** [Assertion Outcome](#AssertionOutcome)

### Not found {#NotFound}

A model searched where the field is expected and matched nothing.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#NotFound`
- **Comment:** Not confirmed: the field may be missing from the drawing or merely missed, so it is retried or reviewed; it says nothing yet about the drawing. What was searched for depends on the kind of the step ([hasStepKind](#hasStepKind)): after an [EntityLinking](#EntityLinking) step, it is an entry of the index, not the field on the drawing.
- **Type:** [Assertion Outcome](#AssertionOutcome)

### Not printed {#NotPrinted}

The drawing does not print the field at all, confirmed by a person (a reviewer or a ground-truth label).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#NotPrinted`
- **Comment:** The ground-truth observation status 'absent'. For a field every drawing must have, such as the author, this is a defect of the drawing and not of the extraction.
- **Type:** [Assertion Outcome](#AssertionOutcome)

### Pending {#Pending}

Not yet accepted or rejected: the assertion is the extraction's record and its value is not yet a direct property.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Pending`
- **Type:** [Acceptance Status](#AcceptanceStatus)

### Region detection {#RegionDetection}

A step that finds regions on a page by any method, and gives each its bounding box.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#RegionDetection`
- **Comment:** The regions it finds are, for example, the title block or a printed number. A detector that reads the page image is one method. Matching the page's text against a list of known numbers, such as the numbers of the drawings in a set, is another: each match is a region, the box of the printed text. Deciding which entity a matched number names is not part of this step.
- **Type:** [Step Kind](#StepKind)

### Rejected {#Rejected}

Decided against: the assertion stays as a record but is not promoted.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#Rejected`
- **Type:** [Acceptance Status](#AcceptanceStatus)

### Text recognition {#TextRecognition}

A step that reads the text of a region or of a whole page, as it is printed, into a [TextReading](#TextReading).

- **IRI:** `https://w3id.org/adiro/adiro_provenance#TextRecognition`
- **Type:** [Step Kind](#StepKind)

## Concepts

### Other concepts

Concepts in no scheme of this ontology.

#### Detected Type {#DetectedType}

The kind of an assertion that the entity it is about ([assertedAbout](#assertedAbout)) is an individual of a class, the class being the assertion's value ([hasValueEntity](#hasValueEntity)); an accepted assertion of this kind is promoted to rdf:type.

- **IRI:** `https://w3id.org/adiro/adiro_provenance#DetectedType`
- **Comment:** Decided in https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348. A step that detects something writes the detected entity, its box, and an assertion of this kind with its confidence; before acceptance the entity is only an [InferredEntity](#InferredEntity), and the box itself is not given the detected class. The value is a named class of the suite, recorded with [hasValueEntity](#hasValueEntity) only, never with [hasLiteralValue](#hasLiteralValue) (a class name written as a literal is not a type), and never owl:Thing or another reserved IRI: when no class could be decided, the assertion records an outcome ([hasOutcome](#hasOutcome)) and no value. An uncertain detection may keep its runner-up class as a second, [Pending](#Pending) assertion. A later step that reads detected types reads the assertions that are [Accepted](#Accepted) or Pending. The kind is kept out of every scheme of kinds, as [UnidentifiedField](adiro_drawing_metadata.md#UnidentifiedField) is, so an extraction never looks for it on a drawing.
- **Type:** [Assertion Kind](#AssertionKind)
- **expectedRange:** `owl:Class`
- **mapsToProperty:** `rdf:type`
