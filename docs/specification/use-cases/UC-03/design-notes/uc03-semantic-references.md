# UC-03 semantic references: expressions, occurrences and accepted targets

This page explains the UC-03 semantic extension tracked in
[#95](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/95). It complements the
[UC-03 specification](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md).
A reference is one of three forms: the graphical `adsym:ReferenceSymbol` with its Layout-to-Layout link, an inline reference and a standalone one. Every reference term is defined in `adiro_drawing_symbology` ([#277](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/277)); `DrawingElement`, `Layout` and `DrawingSheet` stay in `adiro_drawing_metadata`. Besides the
expressions, the terms describe the source text occurrences a reference is made of, which a symbol alone could not tell
apart.

## One source occurrence is not its target

| Source individual | Meaning | Accepted target edge |
|---|---|---|
| `adsym:DrawingIdentifierMention` | One occurrence of drawing-number text | `adsym:denotesDrawingSheet` to a `DrawingSheet`, when resolved |
| `adsym:LayoutIdentifierMention` | One occurrence of layout-number text | No direct target edge; it is a component of a complete expression |
| `adsym:ReferenceSymbol` | One graphical marker | `adsym:referencesLayout` to an accepted target `Layout` |
| `adsym:InlineLayoutDrawingReference` | One complete inline expression | `adsym:referencesLayout` to each accepted target `Layout` |
| `adsym:StandaloneDrawingReference` | One drawing-number occurrence that is itself a complete reference | Inherited `adsym:denotesDrawingSheet` |

The classes and their superclasses; all of them are in `adiro_drawing_symbology` except `DrawingElement`, which is in
`adiro_drawing_metadata`:

```mermaid
flowchart BT
    RS[ReferenceSymbol] -- subClassOf --> RE[ReferenceExpression]
    IR[InlineLayoutDrawingReference] -- subClassOf --> RE
    SR[StandaloneDrawingReference] -- subClassOf --> RE
    SR -- subClassOf --> DM[DrawingIdentifierMention]
    LM[LayoutIdentifierMention]
    RE -- subClassOf --> DE[DrawingElement]
    DM -- subClassOf --> DE
    LM -- subClassOf --> DE
```

`adsym:ReferenceExpression` groups the three complete forms for queries. A standalone reference has both
`DrawingIdentifierMention` and `ReferenceExpression` types through subclassing: **one occurrence, one individual**. It
does not need an outer wrapper, a self-directed `contains` edge or a duplicate box. An embedded drawing
number remains a component of its symbol or inline expression; absence of a known parent does not prove that
it is standalone.

This is the Semantic part of the [three-layer UC-03 model](uc03-three-layer-model.md); page regions and
processing history have separate responsibilities.

`admeta:contains`, with a typed mention as its object, expresses accepted composition, not target
resolution. `admeta:hasLayout` states which Layout belongs to a DrawingSheet; a layout number
alone is not a globally unique Layout identity. The evidenced source Layout of any reference expression, inline or
standalone, is stated with `admeta:contains` from that Layout (a graphical marker through `adsym:hasReferenceSymbol`,
a sub-property of `contains`), and read from the expression's side with the inverse path `^admeta:contains`, as ADIRO
declares no named inverse properties ([#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21)). One property, `adsym:referencesLayout`, states the
accepted target Layout of every reference expression; its domain is `ReferenceExpression`, so stating the target of an
inline reference with it does not infer that the reference is a graphical symbol. `adsym:inlineReferencesLayout`, which
stated it for an inline reference only, is deprecated into it and is its sub-property. *(Amended in [UC-03 v0.14](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history).)* Source membership is left unset when the evidence supports only a page location. *(Amended in
[UC-03 v0.7](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history): a second source-membership property, `appearsOnLayout`, was removed, as `contains` already states it.)*

## Worked examples

The three diagrams below show one reference of each form. A solid arrow is composition: `contains` and its
sub-property `hasReferenceSymbol`, and `hasLayout`. A dashed arrow is an accepted target edge, asserted only once the
target has been resolved and accepted; before that, the source individuals exist without it. No
`LayoutIdentifierMention` has a target edge of its own: the Layout a reference points to is recorded on the complete
expression.

**A graphical marker, `2/ST-201`.** The upper text of the marker is the layout number, the lower text the drawing
number.

```mermaid
flowchart TB
    SL["Layout<br/>(where the marker is drawn)"] -- hasReferenceSymbol --> RS["ReferenceSymbol<br/>2/ST-201"]
    RS -- contains --> LM["LayoutIdentifierMention<br/>'2'"]
    RS -- contains --> DM["DrawingIdentifierMention<br/>'ST-201'"]
    RS -. referencesLayout .-> TL["Layout 2"]
    DM -. denotesDrawingSheet .-> SH["DrawingSheet ST-201"]
    SH -- hasLayout --> TL
```

A marker whose target is on the same drawing may print no drawing number; it then contains no
`DrawingIdentifierMention`, and at most one in any case (`data-validation/uc03-composition.shacl.ttl`).

**An inline reference, `1, 3, 5 & 7/S601`.** One drawing number is shared by four layout numbers; two of the four
are shown, with both of their targets accepted.

```mermaid
flowchart TB
    SL["Layout<br/>(where the note is printed)"] -- contains --> IR["InlineLayoutDrawingReference<br/>1, 3, 5 & 7/S601"]
    IR -- contains --> DM["DrawingIdentifierMention<br/>'S601'"]
    IR -- contains --> L1["LayoutIdentifierMention<br/>'1'"]
    IR -- contains --> L3["LayoutIdentifierMention<br/>'3'"]
    IR -. referencesLayout .-> T1["Layout 1"]
    IR -. referencesLayout .-> T3["Layout 3"]
    DM -. denotesDrawingSheet .-> SH["DrawingSheet S601"]
    SH -- hasLayout --> T1
    SH -- hasLayout --> T3
```

**A standalone reference, `SEE S601`.** The drawing number is the whole reference, so one individual is both the
mention and the expression, and its target is the drawing, not a Layout.

```mermaid
flowchart LR
    SL["Layout<br/>(where the note is printed)"] -- contains --> SR["StandaloneDrawingReference<br/>(also a DrawingIdentifierMention)<br/>'S601'"]
    SR -. denotesDrawingSheet .-> SH["DrawingSheet S601"]
```

Each form has example images of its common varieties on the
[`adiro_drawing_symbology` page](../../../../ontologies/adiro_drawing_symbology.md): graphical markers of several
shapes, standalone references at a match line, in a legend, general notes, a schedule, a drawing index and a
"for continuation" note, and the mentions both inside a marker and inside inline text.

| Source | Individuals and relationships | What remains outside the accepted graph |
|---|---|---|
| Two separate printed `S601` references | Two distinct `StandaloneDrawingReference` individuals may each `denotesDrawingSheet` the same drawing | Their raw glyphs, text spans and selection histories remain separate evidence records |
| Marker `2/ST-201` | One `ReferenceSymbol`, with a `DrawingIdentifierMention` and `LayoutIdentifierMention`; the symbol `referencesLayout` only after the target Layout is resolved | Reading `2/ST-201` does not by itself prove target identity |
| Inline `1, 3, 5 & 7/S601` | One `InlineLayoutDrawingReference`, one shared `DrawingIdentifierMention` for `S601`, and up to four independently evidenced `LayoutIdentifierMention` individuals; each supported target uses `referencesLayout` | Which printed number gave which target, the unresolved members and the rejected candidates are assertions on the record layer, one per number ([provenance profile](uc03-provenance-profile.md), convention 2) *(Amended in [UC-03 Unreleased](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history).)* |

For example, after one inline member has been accepted:

```turtle
@prefix admeta: <https://w3id.org/adiro/adiro_drawing_metadata#> .
@prefix adsym: <https://w3id.org/adiro/adiro_drawing_symbology#> .
@prefix ex: <https://example.org/adiro/demo#> .

ex:drawing-S601 a admeta:DrawingSheet ;
    admeta:hasLayout ex:layout-1-S601 .

ex:drawing-number-S601 a adsym:DrawingIdentifierMention ;
    adsym:denotesDrawingSheet ex:drawing-S601 .

ex:inline-reference-1 a adsym:InlineLayoutDrawingReference ;
    admeta:contains ex:drawing-number-S601 ;
    adsym:referencesLayout ex:layout-1-S601 .

ex:standalone-reference-2 a adsym:StandaloneDrawingReference ;
    adsym:denotesDrawingSheet ex:drawing-S601 .
```

No `contains` self-link or extra DrawingIdentifierMention individual is added for the standalone reference.
The inline's other printed members receive target edges only if their resolutions are accepted.

The expression `3/A6.02 AND 5/A7.01` is commonly recognised as two independent inline references in the
current UC-03 pipeline. Adjacency or the word “AND” alone does not make it one multi-drawing expression. That
pipeline example is not a global OWL cardinality rule.

Only an accepted resolution creates a target edge. An evidenced occurrence may exist while its target is
unknown. Admission requires source-text evidence and an immutable PDF/page/token identity. Precise text
localisation is a separate navigation requirement: an unlocalisable reconstructed text block may retain
an independently accepted drawing resolution with explicit geometry status and evidence, without a fabricated
BoundingBox or a clickable link. Such an occurrence is not automatically a StandaloneDrawingReference.
Rejected or ambiguous target candidates are assertions on the record layer, not target edges ([provenance profile](uc03-provenance-profile.md), convention 4). *(Amended in [UC-03 Unreleased](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history).)* These are application-profile validation rules,
not OWL geometry cardinality axioms. Geometry roles remain tracked in
[#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93).

## Same-page references and bare drawing numbers

These rules of the application profile come from [#223](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/223)
and Q2 of [Discussion #347](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/347). They add no term.
*(Added in [UC-03 v0.15](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history).)*

- **A reference to the same drawing or the same page is an ordinary reference.** A marker that points to another layout of
  the drawing it is drawn on is a `ReferenceSymbol`, usually with no `DrawingIdentifierMention`; an inline or standalone
  reference is typed by its form, wherever its target is. No same-page subclass is needed.
- **A bare drawing number is kept as a mention only.** A drawing number printed on its own drawing without being part of a
  reference (an echo of the title block, a note that names the drawing itself) is a `DrawingIdentifierMention` with no
  `denotesDrawingSheet` and no navigation link. The linking step leaves it out by design: that is to be stated once in the step's
  `adprov:Configuration`, not as an assertion per mention, so it is not `NotAttempted`; the
  [provenance profile](uc03-provenance-profile.md) does not state it yet, and
  [#359](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/359)
  ([#368](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/368)) adds it. That no parent expression was found does not make it a
  `StandaloneDrawingReference`.
- **"Same page" is read from identities, never from the printed string.** A mention is on the page of the drawing that
  contains it (through its layout), and that drawing `isOnPage` a `FilePage` of one file. Two drawings that print the same
  number in two files, or in two issues of a set, are two drawings, so a mention on one is not on the page of the other.
- **Composition, linking and delivery stay separate.** A reference keeps its composition when a target is missing; a partly
  resolved inline reference has an edge only for the members whose target was accepted; an ambiguous number has no edge
  until a person chooses among the candidates. A target edge does not prove that a link was written into a PDF
  ([#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93)).

`data-validation/uc03-bare-mentions.shacl.ttl` warns when a bare drawing number on its own page has a target anyway. The
synthetic examples in [`uc03-profile-examples.ttl`](../uc03-profile-examples.ttl) show each case (a graphical reference to
another page, a marker to the same drawing, a partly resolved inline reference, an unresolved one, an ambiguous one, and bare
numbers in two files that print the same number); `tests/test_uc03_profile_examples.py` checks them.

## Related terms and deliberate limits

- `admeta:TextualNote.refersToDrawingId` stores an identifier string on a free-form note. A
  `StandaloneDrawingReference` identifies a particular evidenced text occurrence and may have an accepted
  `DrawingSheet` identity. The two coexist for different query needs; neither replaces the other, and no target drawing is
  inferred from the note's string.
- ADIRO has **no** general `referencesSheet` property. Graphical markers targeting a whole
  drawing are the narrower open case in [#38](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/38).
  `denotesDrawingSheet` already expresses the accepted identity of an evidenced drawing-number occurrence.
- A bare layout identifier that is a complete reference by itself (for example a same-drawing "see detail 3") has no
  reference class yet. A layout counterpart of `StandaloneDrawingReference` is deferred with [#38](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/38) and [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20).
- ADIRO has no `ReferenceTargetBinding` class. Direct accepted target edges answer target-set queries;
  which printed number gave which target is the assertion the edge was promoted from, whose `hasSource` is the number
  (UC-03 CQ 6.1), rather than an RDF node per pairing. A partial resolution asserts only its supported edges. *(Amended in [UC-03 Unreleased](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#10-version-history).)*
- `ReferenceSymbol` still has no raw-text datatype property. Whether raw extracted text belongs in that class
  remains under [#20](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/20). Source text and its
  extraction history can be retained in immutable evidence without altering the symbol's resolved identity.
- `NavigationLink` remains an open delivery-model question. A semantic target is not proof that a clickable
  link was written to an output PDF; [#93](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/93)
  covers its geometry and [#96](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/96) covers output
  provenance. ADIRO has no navigation-link class and makes no claim that a link was emitted.

The reference terms address the UC-03 occurrence and multi-reference questions in the
[specification](../UC-03-Reference%20Symbol%20Cross-Drawing%20Linking.md#4-competency-questions).
They are schema terms, not a deployed exporter, populated knowledge graph or successful PDF navigation run.

## Source admission follows the final branch

The final accepted extraction branch determines an occurrence's expression type and selected source region.
An earlier detector box does not override a later inline acceptance or non-symbol decision. A branch that
abstains, remains provisional or is rejected retains its observations in evidence; it is not promoted to
an accepted ReferenceSymbol or InlineLayoutDrawingReference. Independently accepted DrawingIdentifierMention facts
and drawing resolution may remain. An accepted source LayoutIdentifierMention is retained even when its target is
missing or ambiguous; only its accepted target edge is withheld. Source composition and target resolution
are separate decisions.
