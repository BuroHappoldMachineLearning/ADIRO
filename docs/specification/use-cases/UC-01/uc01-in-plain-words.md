# UC-01 in plain words

This page explains UC-01 for a reader who knows drawings but not ontologies. The
[UC-01 specification](<UC-01-Titleblock-Based Drawing Search.md>) states the same use case formally, with its requirements, its
competency questions and the queries that answer them.

## The problem

Every drawing carries a title block: its number, its title, the project, who drew and checked it, its revisions, its status
and its scale. An engineer looking for "the structural drawings of project SP-400 issued for construction" reads title blocks,
one drawing after another. A computer that has only the pages cannot: to it, a title block is lines and text in a corner, and
it does not know that "ST-101" is the drawing's number or that "1:50" is its scale.

UC-01 records what a title block says, field by field, so that the drawings can be searched and filtered by it, alone or in
combination, across a whole drawing set.

## One drawing, read field by field

The drawing below is synthetic: the studio, the project, the people and the values are invented.

![Drawing ST-101, a first floor framing plan with a title block on the right. Call-out A frames the drawing number ST-101 and revision C; call-out B the drawing title, First floor framing plan; call-out C the scale, 1:50 at A1; call-out D the revision table, revisions A, B and C with their dates; call-out E the people who drew, checked and approved it. On the left, layout 1 is the framing plan, with no scale in its caption, and layout 2 is an external wall detail whose caption prints its own scale, 1:5, framed as call-out F.](images/uc01-drawing.png)

*Drawing ST-101.*

**What is printed, and what ADIRO calls it.**

- **A** is the [drawing number](../../../ontologies/adiro_drawing_metadata.md#drawingIdentifier), "ST-101", with its current revision, "C".
- **B** is the [drawing title](../../../ontologies/adiro_drawing_metadata.md#drawingTitle).
- **C** is the [scale of the drawing](../../../ontologies/adiro_drawing_metadata.md#drawingScale), "1:50".
- **D** is the revision table: each [revision](../../../ontologies/adiro_drawing_metadata.md#DrawingRevision) has its
  [code](../../../ontologies/adiro_drawing_metadata.md#revisionCode) and its
  [issue date](../../../ontologies/adiro_drawing_metadata.md#issueDate).
- **E** names the people: who [drew](../../../ontologies/adiro_drawing_metadata.md#isAuthoredBy),
  [checked](../../../ontologies/adiro_drawing_metadata.md#isCheckedBy) and
  [approved](../../../ontologies/adiro_drawing_metadata.md#isApprovedBy) it.
- The other fields name the [project](../../../ontologies/adiro_drawing_metadata.md#Project), the client and the
  [purpose of issue](../../../ontologies/adiro_drawing_metadata.md#PurposeOfIssue) of the current revision, "Issued for
  Construction". A title block may also print the [stage](../../../ontologies/adiro_drawing_metadata.md#Stage) of the
  project, such as RIBA Stage 5, and a [status](../../../ontologies/adiro_drawing_metadata.md#StatusCode), such as S2;
  ADIRO records the three apart, each from its own code list.
- **F** is not in the title block: it is the scale printed in the caption of one [layout](../../../ontologies/adiro_drawing_metadata.md#Layout),
  the external wall detail, drawn at 1:5. It is that layout's [own scale](../../../ontologies/adiro_drawing_metadata.md#layoutScale).
  The framing plan prints no scale of its own, so the drawing's 1:50 applies to it.

**What ADIRO records, step by step.**

1. **The title block is found and read.** A step finds the [title block](../../../ontologies/adiro_drawing_metadata.md#Titleblock)
   on the page and reads its text, remembering the [file and the page](../../../ontologies/adiro_provenance.md#FilePage) the
   drawing came from. That what it found is a title block is itself a proposal, accepted or rejected like a value (step 3).
2. **Each field is recognised.** A value is matched to the kind of field it fills, by the names it is printed under
   ("Dwg No.", "Zeichnungsnummer", …). The kinds are listed in the
   [title-block field scheme](../../../ontologies/adiro_drawing_metadata.md#TitleblockFieldScheme).
3. **Each value is a proposal until it is accepted.** Reading by machine can go wrong: a smudged "8" read as "3", the client
   read where the project is. So each value is recorded as an [assertion](../../../ontologies/adiro_provenance.md#Assertion):
   what was read, from which region, by which step and with what confidence. A field that was looked for and not found, or
   could not be read, is recorded too, with the [reason](../../../ontologies/adiro_provenance.md#hasOutcome). A rule (for
   example, a confidence threshold) or a person [accepts](../../../ontologies/adiro_provenance.md#hasAcceptance) the value, or
   rejects it.
4. **An accepted value becomes a plain fact about the drawing.** Only then does the graph say directly that drawing ST-101 has
   the title "First floor framing plan" and the scale 1:50. Search reads these facts, so it never returns a value nobody
   has accepted.

The evidence stays: every value can be traced back to the page it was read from, the step that read it and who accepted it,
and a value that was wrong can be corrected without losing what was first read.

## What can then be asked

The specification lists the questions UC-01 must answer. Many of them have a recorded query, run by a test on small data;
the others are stated in the specification without one yet. Among them:

| A question, in plain words | In the specification | Recorded query |
|---|---|:---:|
| Which drawings have a number starting with "ST-"? | CQ 1.1 | not yet |
| Which drawings are drawn at 1:50? | CQ 1.3 | yes |
| What scale applies to the wall detail: its own, or the drawing's? | CQ 1.4 | yes |
| What is the latest revision of ST-101, and when was each revision issued? | CQ 3.1, CQ 3.3 | not yet |
| Which drawings did J. Smith draw? | CQ 4.1 | not yet |
| Which drawings are issued for construction in their latest revision? | CQ 7.1 | yes |
| Which drawings were issued at RIBA Stage 4 or later? | CQ 7.3 | yes |
| Which drawings have no recorded issue date, and why? | CQ 3.5, CQ 3.6 | yes |
| For the title of ST-101: which step read it, with which model, and who accepted it? | CQ 10.1, CQ 10.3 | yes |

## Words used on the other UC-01 pages

| Word | Meaning |
|---|---|
| Drawing | One drawing of the set, with its title block. ADIRO's class for it is [`DrawingSheet`](../../../ontologies/adiro_drawing_metadata.md#DrawingSheet); "sheet" otherwise means only the paper size. |
| Title block | The panel of a drawing that holds its number, title, project, people, revisions, status and scale. |
| Layout | One plan, section, elevation or detail drawn on a drawing, with its own caption. |
| Field kind | A kind of field printed in a title block (the scale, the client, who drew it), with the names it is printed under. |
| Assertion | A value read by a machine (or entered by a person), kept with its evidence until it is accepted or rejected. |
| Accepted, pending | Whether a person or a rule has accepted an assertion; only accepted values become facts about the drawing. |
| Competency question (CQ) | A question the ontology must be able to answer. Many have a recorded query that answers it, tested on small data. |

## Read further

- The [UC-01 specification](<UC-01-Titleblock-Based Drawing Search.md>): requirements, competency questions and their queries.
- [UC-03 in plain words](<../UC-03/uc03-in-plain-words.md>): how the drawings of a set point to one another.
- The terms themselves: [`adiro_drawing_metadata`](../../../ontologies/adiro_drawing_metadata.md) (drawings, title-block fields,
  revisions, people) and [`adiro_provenance`](../../../ontologies/adiro_provenance.md) (files and pages, assertions and their
  review).
