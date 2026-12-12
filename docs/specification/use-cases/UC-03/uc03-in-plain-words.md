# UC-03 in plain words

This page explains UC-03 for a reader who knows drawings but not ontologies. The
[UC-03 specification](<UC-03-Reference Symbol Cross-Drawing Linking.md>) states the same use case formally, with its requirements,
its competency questions and the queries that answer them.

## The problem

A set of construction drawings points from one drawing to another all the time. A plan shows a wall at a small scale and
marks the place where a larger detail of it is drawn; a note says "see detail 3 on drawing S601". A person follows these
pointers by eye. A computer that has only the pages cannot: it does not know that the "3" and the "S601" printed in a bubble
mean "layout 3 of drawing S601", nor which page that is.

UC-03 records these pointers, so that a question such as "where is the detail of this mullion drawn?" or "which drawings
point to S601?" can be answered across the whole set.

## One reference, followed from end to end

The two drawings below are synthetic: the studio, the project and the numbers are invented.

![Drawing GA-001, a ground floor plan. A detail marker on the plan, a circle split by a line with 3 above and S601 below, is call-out A. A note at the bottom of the plan, "FOR THE MULLION HEAD SEE DETAIL 3/S601", has its last part, "3/S601", framed as call-out B.](images/uc03-source-drawing.png)

*Drawing GA-001, the plan that points.*

![Drawing S601, facade details. Four details, each with a caption giving its number, title and scale: 1 Mullion base 1:5, 2 Transom 1:5, 3 Mullion head 1:5, 4 Sill 1:10. Detail 3 is framed as call-out C. The drawing number S601 in the title block is framed as call-out D.](images/uc03-target-drawing.png)

*Drawing S601, the details pointed to.*

**What is printed.**

- **A**, on GA-001, is a *detail marker*: a dashed circle round part of the plan, and a bubble that names the detail drawn
  elsewhere, 3 above the line and S601 below it. ADIRO calls a printed marker of this kind a
  [reference symbol](../../../ontologies/adiro_drawing_symbology.md#ReferenceSymbol).
- **B** says the same in words, in a note: "SEE DETAIL 3/S601". A reference written in the text of a note is an
  [inline reference](../../../ontologies/adiro_drawing_symbology.md#InlineLayoutDrawingReference).
- Both contain two printed numbers: the drawing's, "S601" (a
  [drawing number mention](../../../ontologies/adiro_drawing_symbology.md#DrawingIdentifierMention)), and the detail's, "3" (a
  [layout number mention](../../../ontologies/adiro_drawing_symbology.md#LayoutIdentifierMention)).
- **C** is what they point to: detail 3 on drawing S601. Each separate drawing on a page, a plan, a section or a detail, is a
  [layout](../../../ontologies/adiro_drawing_metadata.md#Layout), and its caption prints its number, title and scale.
- **D** is the drawing number of S601 in its title block.

**What ADIRO records, step by step.**

1. **The drawing set is indexed.** Each drawing's number is read from its title block (D), and each layout's number, title and
   scale from its caption (C): the
   [title-block fields](../../../ontologies/adiro_drawing_metadata.md#TitleblockFieldScheme) and the
   [layout fields](../../../ontologies/adiro_drawing_metadata.md#LayoutFieldScheme). Once someone accepts them, they are the
   index: "S601 is this drawing, and its layout 3 is this detail".
2. **The pointers are found.** The marker (A) and the note (B) are detected on GA-001, and the numbers printed in them are read.
3. **Each printed number is looked up in the index.** "S601" is matched to the drawing S601, and "3" to layout 3 *of that
   drawing*: a layout number means nothing without its drawing, since every drawing has a layout 1.
4. **Each match is a proposal until it is accepted.** Reading a drawing by machine can go wrong: a smudged "8" read as "3", a
   drawing that is not in the set. So each match is recorded as an [assertion](../../../ontologies/adiro_provenance.md#Assertion)
   that says what was read, from where, by which step and with what confidence. A rule (for example, "one exact match in the
   index") or a person [accepts](../../../ontologies/adiro_provenance.md#hasAcceptance) it, or rejects it.
5. **An accepted match becomes the link.** Only then does the graph say plainly that the marker
   [points to](../../../ontologies/adiro_drawing_symbology.md#referencesLayout) layout 3 of S601, and that the printed "S601"
   [names](../../../ontologies/adiro_drawing_symbology.md#denotesDrawingSheet) the drawing S601.

The evidence stays: every link can be traced back to the printed numbers it came from, the step that matched them and who
accepted it, and a link that was wrong can be corrected without losing what was first read.

## What can then be asked

The specification lists the questions UC-03 must answer. Each has a recorded query, run by a test on small data, except
one that a data check answers (two layouts of a drawing with the same number). Among them:

| A question, in plain words | In the specification | Recorded query |
|---|---|:---:|
| Which reference symbols appear on drawing GA-001? | CQ 1.1 | yes |
| Which drawings point to the detail at 3/S601? | CQ 2.2 | yes |
| Which layouts does GA-001 point to, and which layouts point into S601? | CQ 3.1, CQ 3.2 | yes |
| For a reference that names several details of one drawing, which details does it point to? | CQ 4.2 | yes |
| For the reference "3/S601": which step found its numbers, which step matched them, and who accepted the match? | CQ 6.1 | yes |
| From which reading did the index learn that S601 has a layout 3, and who accepted it? | CQ 6.4 | yes |
| Which printed numbers on GA-001 have no accepted target, and why? | CQ 7.1 | yes |

## Words used on the other UC-03 pages

| Word | Meaning |
|---|---|
| Drawing | One drawing of the set, with its title block. ADIRO's class for it is [`DrawingSheet`](../../../ontologies/adiro_drawing_metadata.md#DrawingSheet); "sheet" otherwise means only the paper size. |
| Layout | One plan, section, elevation or detail drawn on a drawing, with its own caption. |
| Reference symbol | A printed marker that points to a layout elsewhere: a detail, section or elevation marker. |
| Inline reference | A reference written in a note, such as "SEE 3/S601". |
| Mention | One printed number inside a reference, the drawing's or the layout's. |
| Index | The accepted drawing and layout numbers of the drawing set, against which printed numbers are matched. |
| Assertion | A value read by a machine (or entered by a person), kept with its evidence until it is accepted or rejected. |
| Accepted, pending | Whether a person or a rule has accepted an assertion; only accepted ones become links. |
| Competency question (CQ) | A question the ontology must be able to answer. Many have a recorded query that answers it, tested on small data. |

## Read further

- The [UC-03 specification](<UC-03-Reference Symbol Cross-Drawing Linking.md>): requirements, competency questions and their
  queries.
- [UC-01 in plain words](<../UC-01/uc01-in-plain-words.md>): how a drawing's title block is read and searched, which gives UC-03
  its index.
- [How references are modelled](design-notes/uc03-semantic-references.md), with worked examples, and
  [how a link is recorded and reviewed](design-notes/uc03-provenance-profile.md), step by step.
- The terms themselves: [`adiro_drawing_symbology`](../../../ontologies/adiro_drawing_symbology.md) (references),
  [`adiro_drawing_metadata`](../../../ontologies/adiro_drawing_metadata.md) (drawings, layouts and their fields) and
  [`adiro_provenance`](../../../ontologies/adiro_provenance.md) (assertions and their review).
