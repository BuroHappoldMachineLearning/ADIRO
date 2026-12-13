# Title-block field survey, second edition (2026-12)

*(Added in [UC-01 Unreleased](../UC-01-Titleblock-Based%20Drawing%20Search.md#9-version-history).)*

- **Date:** 2026-12-12
- **Tracked in:** [#437](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/437)
- **First edition:** [title-block field survey of 2026-09](titleblock-field-survey-2026-09.md), kept as written

This survey records what real drawings print in their title blocks: which fields, under which captions, with values
of which form. It is evidence for decisions about ADIRO's title-block vocabulary, read from drawings rather than from
standards. The data and the drawings stay with the authors; this page publishes the method, the sample described by
kind, the findings as counts, and the limits. What it says of ADIRO itself (which field kinds exist, their names, which
decisions are open) is ADIRO as it was on the survey date, 2026-12-12.

---

## 1. Purpose and scope

The survey answers the questions below, each for the issue or Discussion where it is decided.

| Question | Where it is decided | Section |
|---|---|---|
| Stage, status or suitability, and purpose of issue: how many values, and does the caption tell which? | [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263) | [4.1](#41-stage-status-and-purpose-of-issue) |
| How many title blocks print a month and year only, and which date formats are printed | [#424](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424), [#436](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/436) | [4.2](#42-dates) |
| The captions each field kind is printed under | `TitleblockFieldScheme`, [#438](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/438) | [4.3](#43-the-names-of-the-field-kinds) |
| The forms of a scale, and layouts with a scale of their own | UC-01's [scale rules](../UC-01-Titleblock-Based%20Drawing%20Search.md#where-a-scale-is-printed-and-which-property-records-it) | [4.4](#44-scale) |
| Revision tables: columns, dated rows, row order, revision codes | [#419](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/419) (the latest dated row) | [4.5](#45-revision-tables) |
| The people printed (drawn, designed, checked, approved) | [#179](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/179), UC-01 CQ group 4 | [4.6](#46-people) |
| Project, project number and package | UC-01 CQ groups 2 and 8 | [4.7](#47-project-and-package) |
| Terms of the suite that no sampled drawing prints | [Discussion #433](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/433) | [4.8](#48-terms-no-drawing-prints) |
| Do the terms withdrawn in the first edition (§7.3) return? | the [first edition](titleblock-field-survey-2026-09.md) | [4.9](#49-the-terms-withdrawn-in-the-first-edition) |
| Values printed outside the title block | [#256](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/256) | [4.10](#410-values-printed-outside-the-title-block) |
| The format of view captions, and the names views are given | [Discussion #267](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/267), [#434](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/434), [#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357) | [4.11](#411-view-captions-and-names) |
| Organisation roles beyond the client and the originator | [Discussion #439](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/439) | [4.12](#412-organisation-roles) |

**Relation to the first edition.** The [2026-09 edition](titleblock-field-survey-2026-09.md) sampled four projects
(A–D), all from the UK and the Middle East and none from Germany, and said itself that the terms it withdrew for lack
of evidence might return with a wider sample (its §7.3). This edition reads 39 projects with the same method and the
same rule, and adds every caption as printed and the form of each value. The first edition used the module names of
its time (`aec_*`, the prefixes `dm:` and `tb:`); this page uses the current ones (`adiro_drawing_metadata`,
`admeta:`).

**Relation to the standards survey.** [#262](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/262) surveys
what the ISO, EN, UK and US drawing standards prescribe. This survey is its practice-side counterpart: what drawings
actually print. Where a standard is named here, it is cited by clause, never quoted.

---

## 2. Data and method

### 2.1 The sample

196 title blocks from 38 projects were read; with project A, whose 2026-09 data is reused, the field breadths below
count 39 projects. 180 title blocks come from 35 new projects and 16 from projects B, C and D of the first
edition, re-read for the fields its spreadsheet did not record.

| Group | Projects | Title blocks | Disciplines | Issuer | Years |
|---|---|---|---|---|---|
| UK designers | 8 | 52 | civil (4), structural (4) | designer | 2019–2025 |
| Middle East designers | 9 + B | 53 + 10 | civil, structural, MEP; B: MEP, audio-visual, ICT and infrastructure | designer | 2023–2025 |
| US | 5 | 28 | architecture, structural, MEP, civil | designer | 2015–2024 |
| Germany, one campus | 6 | 25 | architecture, the client body's own drawings, engineering consultants, surveyors, MEP, a contractor's as-built drawings | designer; one contractor | 2017–2026 |
| Facade contractors | 7 + C, D | 22 + 6 | facade | contractor | 1999–2023 |
| **Total** | **35 new + 3 re-read** (+ A) | **180 + 16 = 196** | | | |

- **A** (UK, mixed incoming drawings) is scans only and was not re-read; its 2026-09 frequencies are reused.
- **The US group** is four public bid sets and one benchmark set, the latter a US site drawn by a UK practice on an
  ISO 19650 template. One further public set was scans only and gave no title block.
- **The contractors** are UK facade contractors, with one contractor based elsewhere in Europe.
- **Files:** 177 drawing files were opened; 24 were scans with no text layer and were skipped (no OCR was run), and
  7 were skipped for other reasons (duplicates, documents that are not drawings, a page with no title block). Three
  contractor projects were scans only and gave no title block.

!!! warning "Shared templates"
    A project printed from one template is close to one data point, however many title blocks it has, and several
    projects share a template: one consultant's template covers ten projects (seven as it is, three in a variant); one architect's template
    family covers two Middle East projects; and the six German projects use about three templates, one of them the
    client body's (four projects). A frequency below therefore counts templates as much as
    independent drawings, and breadth (the number of projects) overstates the number of independent designs.

### 2.2 Method

The method is the first edition's:

- **Per title block:** the first page of each file, and in a combined set, pages spread across the set (different
  drawing types; a later page that is a later issue counts). The text of the title-block region was extracted from
  the file's text layer, together with the body lines that look like view captions, scales and banners; one or two
  title blocks of each project were checked on a rendered image, and three projects whose captions are drawn as
  vector lines or carry noisy OCR were read by eye. **Every caption was recorded as printed**, with the kind of value
  it holds, and for each field the **form** of its value (for example "dd.mm.yyyy", "1:n @ A1", "P01"), never the
  value itself.
- **Per field:** its **frequency** on each project, as a share of that project's own sampled title blocks (for A–D,
  frequency divided by the project's maximum frequency, as in 2026-09), and its **breadth**: in how many projects
  the field, or an obvious synonym, appears.
- **The rule** of the first edition, agreed in
  [Discussion #61](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/61): *defer a field printed on
  fewer than about 40% of sampled title blocks*, read per project, with breadth as the cross-check. Below, the share
  is that of the 180 new title blocks.
- **One reading changed:** project B's "Design Team Drawing Number" is the drawing's own number (seen on the re-read
  drawings), so it is counted here as a drawing number. The first edition counted it as a cross-reference number
  (its §3.2), and `CrossReferenceNumberField` lists it among its names (see [4.3](#43-the-names-of-the-field-kinds)).

### 2.3 The public desk-research sample

A separate source, from [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263): **30 UK title blocks**
from 30 different practices (2021–2025: 12 architecture, 8 landscape, 5 civil or infrastructure, 3 structural, 2 MEP)
and **13 US title blocks** from 12 public bid and review sets (2016–2025), found on public planning and consenting
portals and in published scheme documents. It answers only the stage, status and purpose question
([4.1](#41-stage-status-and-purpose-of-issue)) and is not counted in the tables of section 3. Its searches were aimed
at the captions being tested, so it shows that a pattern exists, not how common it is.

### 2.4 What is published, and what is not

| Published here | Kept by the authors |
|---|---|
| The method | The drawings, their images and crops |
| The sample by group: number of projects and title blocks, country or region, discipline, designer or contractor, year range | The list of projects and the location of their files |
| The findings as counts and frequencies, captions as printed where they identify nothing | The per-title-block table, the caption table and the field table |
| What each convention prescribes, cited by clause | The text of any licensed standard |
| The limits | Anything that names or locates a project, client, practice, place or person |

The projects of the first edition keep its letters A–D; the new projects are not named, even by letter, and appear only as counts within their groups. The public drawings of the desk research are
described by discipline and year only.

---

## 3. Fields by breadth

Breadth is the number of projects, of 39, that print the field; the share is that of the 180 new title blocks. The
"2026-09" column gives the first edition's breadth, of 4 projects. A field kind is a member of
`TitleblockFieldScheme`; a region is a class of `adiro_drawing_metadata` found by detection, not read as text.

| Field | Field kind or term | 2026-09 → now | Share | Against the 40% rule |
|---|---|---|---|---|
| Drawing title, project name, drawing number, revision table | `DrawingTitleField`, `ProjectTitleField`, `DrawingNumberField`, `RevisionTable` (region) | 3–4/4 → 38–39 | ~100% | clears |
| Client | `ClientField` | 2/4 → 35 | 94% | clears |
| Scale | `ScaleField` | 3/4 → 35 (none in 3 US projects) | 91% | clears |
| Revision code, drawn by, date | `RevisionCodeField`, `DrawnByField`, `IssueDateField` | 3/4 → 32–34 | 81–88% | clears |
| Project number | `ProjectNumberField` | 0/4 → 29 | 84% | clears |
| Checked by | `CheckedByField` | 3/4 → 30 | 75% | clears |
| Originator (mostly a logo with no caption) | `OriginatorField` | 0/4 → 25 | 72% | clears |
| Approved by | `ApprovedByField` | 0/4 → 24 (none in US title blocks) | 69% | clears |
| Key plan | `KeyPlan` (region) | 2/4 → 26 | 66% | clears |
| Notes | `Note` (region) | 3/4 → 25 | 65% | clears |
| Copyright statement | none | 0/4 → 20 | 62% | clears; no competency question reads it |
| Status / suitability | `StatusField` | 1/4 → 21 | 61% | clears |
| **Architect** | **none** | 2/4 → 21 | 59% | **clears; no field kind** ([4.12](#412-organisation-roles)) |
| **Stage** | **none** (on 2026-12-12) | 0/4 → 17 | 52% | **clears; no field kind** ([4.1](#41-stage-status-and-purpose-of-issue)) |
| CAD file or model reference | none | 0/4 → 16 | 45% | clears; no competency question reads it |
| Zone, level or location | none | 1/4 → 17 | 39% | at the line |
| Paper size as a field of its own | `SheetSizeField` | 0/4 → 12 (and 20 of 38 projects print, with the scale, the paper size it holds at) | 30% | below as a field; with the scale, part of the scale |
| Cross-reference number | `CrossReferenceNumberField` | 3/4 → 11 | 21% | below |
| Package | `DrawingPackageField` | 1/4 → 9 | 19% | below |
| Designed by | none | 0/4 → 8 | 19% | below |
| Contractor | none | 2/4 → 8 (contractors' drawings only) | 10% | below |
| Discipline | `DisciplineField` | 2/4 → 7 (mostly a code in the drawing number) | 10% | below |
| Purpose of issue as a caption of its own | none (on 2026-12-12) | 0/4 → 6 | 12% | below |

The rule decides whether a field **without** a term is worth one. A field kind below the line is not withdrawn on
that ground: each of the four is printed on at least seven projects, and the question of terms that drawings do not
support is [Discussion #433](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/433)'s
([4.8](#48-terms-no-drawing-prints)).

---

## 4. Findings by question

### 4.1 Stage, status and purpose of issue

*For [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263), whose options are compared there. The
decision was pending there on the survey date; this section records the evidence.*

*Since the survey, the stage and the purpose of issue have field kinds (`StageField`, `PurposeOfIssueField`) and
properties (`hasStage`, `hasPurposeOfIssue`) of their own, beside the status (option E′ of
[#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263)).* *(Added in [UC-01 Unreleased](../UC-01-Titleblock-Based%20Drawing%20Search.md#9-version-history).)*

The question is whether a drawing's issue carries one value (stage and purpose being one ordered sequence, with review
states apart: option E on [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263)) or more, and whether the caption tells which kind a value is.

#### What the UK conventions prescribe

Cited by clause; nothing is quoted.

- **RIBA Plan of Work 2020** (Overview): stages 0 to 7. It is procurement-neutral and puts tendering on a separate
  task bar, so a tender or a planning application can fall in more than one stage. It says nothing about title
  blocks.
- **PAS 1192-2:2013** (withdrawn), Table 3: status codes as "suitable for" values, among them the D codes for costing,
  tender, contractor design and manufacture. Its Note 3 states that the codes are not related to the plan-of-work
  stages: purpose sat inside the status code, independent of stage.
- **UK National Annex to BS EN ISO 19650-2**, as reproduced in the UK BIM Framework guidance (Guidance Part 2,
  3rd and 6th editions; Guidance Part C, edition 1): suitability codes S0 to S5 and the published An codes, with n a
  project stage; revision codes of the forms P01.01, P01 and C01; Guidance Part C §6.1 distinguishes a status code
  from a purpose of issue, though they are linked. The 2021 edition of the annex changed the codes (some removed,
  some redefined), so the same code can mean different things in the two editions.
- **National Highways DMRB GG 184** (2020): its minimum title-block content lists Status, State (preliminary or
  construction), Revision, and the project stage or design fix as separate fields. It is the clearest official
  requirement that a UK title block print stage and status apart.
- Client standards vary: a university estates CAD standard (2020) has one drawing-status field and no stage; a
  university's information requirements (2022) treat purpose of issue and suitability as one thing.

#### What public UK drawings print

The 30 UK drawings of the desk research ([2.3](#23-the-public-desk-research-sample)), captions as printed; nine rows
were checked against an image of the title block, the others rely on the order of the extracted text.

| # | Stage | Status / suitability | Purpose of issue | Revision | Stage **and** separate purpose? | Review-type value? |
|---|---|---|---|---|---|---|
| 1 | – | "Suitability" A3; "Drawing Status" stage completed | in the revision text | C01 | no | no |
| 2 | in the revision text | – | "Purpose of Issue" = Preliminary | P04 | no | yes |
| 3 | in the drawing number | status / suitability = S2 (non-standard description) | – | P02 | no | yes |
| 4 | "Project Status" = RIBA Stage 3 | "Suitability" S3 | in the revision text: planning | P03 | partly | no |
| 5 | – | "Suitability" S4 | "Purpose of Issue" = S4 for construction | C01 (history P, T) | no | yes |
| 6 | one field: "RIBA Stage 3, Planning" | – | – | P01 | in one field | no |
| 7 | "Stage" = Stage 3 | – | "Status" = For Planning | – | **yes** | no |
| 8 | "Project Stage" = client framework stage 4 | S4 / suitable for stage approval | in the revision text: for review and comment | P02 after C01 | no | yes |
| 9 | – | – | "Purpose of Issue" = statutory application | C02 | no | no |
| 10 | – | "Suitability" (non-standard code) | "Purpose of issue" = statutory application | P08 | no | no |
| 11 | – | "Suitability" S0 | "Purpose of Issue" = for planning consent | A | no | no |
| 12 | – | "Status Code" S2 | in the revision text: planning | PL01 | no | yes |
| 13 | – | "Status Code" S2 | "Revision Status" = For Planning | P02 | no | yes |
| 14 | through the A code (A3, a stage) | "Suitability Status" A3 | in the revision text: planning | C05 | partly | no |
| 15 | – | "Status code" S2 | – | P02 | no | yes |
| 16 | – | – | box without caption: building control | P01 | no | no |
| 17 | – | "Suitability" S2 | – | P02 | no | yes |
| 18 | – | "Status", "Suitability description" (blank); tick boxes For Information / Comment / Approval / Construction | banner: planning | B | no | yes |
| 19 | "Stage" = Stage 5 | "Suitability Code" A4 | in the revision text: construction | C01 | partly | no |
| 20 | – | "Status" = Preliminary | – | – | no | no |
| 21 | "Design Stage" = scheme design | "Design Status / Suitability" A3 | stamp: statutory approval submission | C02 | **yes** | no |
| 22 | (a key of work stages in the notes) | "Suitability" S2 | in the revision text: for information | P1 | no | yes |
| 23 | "Project Status" = Stage 5 | "Status" S4 | "Drawing Status" = For Approval | P11 | **yes** | yes |
| 24 | – | "Drawing Status" A4, stage complete | – | C01 | no | yes |
| 25 | "RIBA Stage" = Stage 4 | "Suitability" A3 (the drawing reference prints S3) | "Status" = Tender | T01 | **yes** | no |
| 26 | "RIBA Stage" = 3 | "Drawing Status" S2 | "Purpose of Issue" = planning submission | P02 | **yes** | yes |
| 27 | "drawing stage" = RIBA Stage 4 | "Status" S4 | "Purpose of Issue" = For Approval | P02 | **yes** | yes |
| 28 | in the revision text | "Status" = D | "Purpose of Issue" = Planning | P10 after C1 | no | yes |
| 29 | in the revision text | "Status" A5 | "Purpose of Issue" = approved and accepted | C03 | no | yes |
| 30 | "RIBA Stage" = 03 | "Drawing Suitability Code" S04 | "Drawing Suitability Description" = Planning | P01 | **yes** | no |

**Public US drawings, for contrast** (13 title blocks): stage and purpose share one field ("Issued for", "Issue", or a
list of issues such as SD, DD, CD, bid set, addendum, "issued for permit", "90% submittal"); "not for construction",
"preliminary" and "progress print" appear as banners or stamps; no review-type value appears in a title block. This
agrees with the A/E/C Graphics Standard Release 2.2 (§2.1.12: one status field, whose examples are positions in the
submittal sequence), read on [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).

#### What the desk research shows

- **(a) Stage is printed, and in the UK apart from purpose.** 17 of 30 UK drawings show a stage: 10 in a field of its
  own ("Stage", "Project Stage", "Design Stage", "RIBA Stage", "drawing stage", twice "Project Status"), one in a
  field it shares with the purpose (row 6), two inside another code (the drawing number, an A code), three in the
  revision text and one as a key in the notes. Rows 1 and 24 also print an An code (A3, A4) but are not counted in
  the table as posted on [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263); read as carrying a
  stage, as row 14's is, they make 19 of 30. 7 of 30 print a stage and a separate purpose that is not a status
  (rows 7, 21, 23, 25, 26, 27, 30); row 25 prints RIBA Stage 4 and "Tender".
- **(b) Suitability plays a third role, "permitted use".** S1 to S3 are review states, S4 and S5 approval states, and
  an An code joins "authorised and accepted" with a stage number; the older D codes and an A code "for construction"
  were purposes.
- **(c) The P/C prefix of a revision code encodes, in principle, the container state** (preliminary or contractual;
  GG 184 prints it as "State"). In practice it is overloaded (T01 for tender, PL01 for planning, a P revision issued
  after a C revision), so it is part of the revision code, not a reliable value.
- **(d) Review-type values recur across stages** (16 of 30: for information, for comment, for review and comment, for
  coordination, for approval).
- **(e) The caption does not tell what a value is.** "Status", "Purpose of Issue" and "Suitability" each hold stage,
  purpose and suitability values ("Purpose of Issue" holds a status or suitability value in 3 of its 9 uses).

#### What the surveyed drawings show

- **Stage is a field in practice:** printed in 17 of 39 projects (52% of the new title blocks), which clears the 40%
  rule; on the survey date ADIRO had no field kind for it. By group: 6 of 8 UK designers, 5 of 10 Middle East designers, 5 of 6 German
  projects, 1 of 9 contractors, no US project.
- **The authors' own consultant template prints stage and status in two fields:** a project-stage box (for example
  "RIBA Stage 4") and a separate status box; the purpose of issue is written in the revision description ("Issued
  for Tender"). An older version of the template has no stage box, and the stage then sits inside the status
  ("D1 – Stage 4a").
- **The case that would falsify option E occurs in UK designers' drawings:** one prints RIBA Stage 4, the suitability
  S3 (review and comment) and "For Tender" in its revisions, all at once; others print Stage 4 with "Tender" or
  "D2 – Tender"; one tender was issued at Stage 3.
- **The caption does not tell what kind of value it holds:** "Status of Drawing", "Status", "Suitability" and
  "Purpose of Issue" each hold purpose phrases, ISO 19650 S codes, the older D codes or review states, depending on
  the project. One caption holds two values (a purpose on its first line, a stage on its second); one value combines
  two ("construction documentation for tender").
- **German drawings** print a stage (the "Bearbeitungsphase", which sometimes holds a content type instead) and no
  status field: the status appears only as a "preliminary print" banner.
- **Facade contractors** print one status field (a purpose or a review state) and no stage, even on a project with
  ISO 19650 naming; some carry a box for the reviewer's A/B/C status.
- **US title blocks** print one dimension at most, as the name of the set, as in the desk research.

#### Bearing on the options

Together, the two sources show three things a revision can carry in UK practice (a stage, a purpose of issue, and a
status or suitability), each from its own code list, while US practice prints one. They also show that a value's code
list, not the caption it was printed under, decides what kind of value it is, which bears on how `StatusField` and any
new field kind are defined. The options built on this evidence (E′, three values of a revision; B, with or without a
stage term) are compared on [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263), where the decision
was pending on the survey date. Still missing: UK designers' drawings at the construction stage (RIBA Stage 5) and main-contractor
drawings ([5](#5-limits)).

### 4.2 Dates

*For [#424](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/424), decided and implemented in
[#436](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/436).*

- **17 title blocks in 6 projects print a date of a month and a year only**, with an eighteenth case on a US cover
  page, outside the title block. The usual pattern: the title block's "Date" or "Issue Date" is a month and a year
  while the revision rows carry full dates. In one German project it is the date of the people block; in one old
  contractor set, the date under the drafter's name, and some of its revision rows too.
- **Date formats printed:** dd.mm.yyyy, dd.mm.yy, dd/mm/yyyy, dd/mm/yy, dd-mm-yyyy, yyyy/mm/dd, yyyy-mm-dd,
  mm/dd/yyyy (US, and on two UK drawings), "Mon yyyy" and "Month yyyy", the German abbreviated month and year
  ("Mrz. 2024"), and unfilled placeholders ("dd.mm.yyyy").
- **The title-block date is not always the current issue's:** in some projects it is the date of the first issue,
  while the revision table holds the later ones.

Month-and-year dates are not rare, which confirms the choice of [#436](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/436): `issueDate` is an `xsd:date` or an
`xsd:gYearMonth`. The formats above are a test set for the extraction of `IssueDateField` and for CQ 3.2.

### 4.3 The names of the field kinds

*For `TitleblockFieldScheme` and [#438](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/438).*

The survey records 428 distinct pairs of a caption as printed and the kind of value it holds (395 distinct caption
texts). Compared with the names of the field kinds (`skos:prefLabel` and `skos:altLabel`, ignoring case, punctuation and spacing, before the names added for
[#438](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/438)):

| | Captions |
|---|---|
| Already a name of the field kind they record | 46 |
| Record a field kind, but are not among its names | 168 |
| Record no field kind (stage, architect and other roles, file and model references, copyright, seals, zone and level) | 214 |

- **Missing English names**, for example: "Drg Title", "Job No.", "Status of Drawing", "App'd".
- **Missing German names**, for example: "GEZ" (drawn by), "PLAN-NR" (drawing number), "PLANINHALT" (drawing
  title). The first edition had no German project, so this gap was invisible
  to it.
- **Captions in capitals spell ß as SS:** "MASSSTAB" is `Maßstab`, already a name of `ScaleField`. Matching a caption
  to a name therefore needs Unicode case folding, not only lower case.
- **A caption can name two kinds at once:** "Drawn/Designed By.", "Drawing No & Revision".
- **"Scale@A1" and its family name the scale only:** a drawing prints one scale, and the paper size in the caption is
  the size the scale holds at, not a second field. A reduced print keeps the caption of its full size.
- **A name of one kind is printed for another:** 22 captions are a name of a kind other than the one they hold. Nine
  are column headings of the revision table ("Rev", "Date", "Datum", "Index", "Drawn", "Checked"); others caption
  the segments of a drawing number ("Project", "Originator", "Volume"), or another field ("Project" over a project
  number, "Consultant" over an engineer, "Issue" over a revision code).
- **"Design Team Drawing Number"** is a name of `CrossReferenceNumberField`, but on the drawings re-read for project B
  it is the drawing's own number ([2.2](#22-method)).

Adding the missing names is [#438](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/438).

### 4.4 Scale

*For UC-01's [scale rules](../UC-01-Titleblock-Based%20Drawing%20Search.md#where-a-scale-is-printed-and-which-property-records-it).*

- **20 of 38 projects print, with the scale, the paper size it holds at**, either in the caption ("Scale@A1") or in
  the value ("1:100 @ A1"). It is part of the scale, not a second field: a reduced print keeps the size of the full
  print.
- **Forms of the value:** a ratio ("1:50", the German "1:1.000" with a thousands separator), "As indicated",
  "As shown", "NTS", the German "OHNE" (none), imperial scales, and an empty field on a schedule.
- **Layouts print their own scale in 27 projects**, so a drawing's scale and its layouts' scales are both common.
- **Three US projects print no title-block scale at all**; the scale is in the layout captions only.
- **A pipe gradient ("@ 1:200") looks like a scale**, an extraction pitfall.

### 4.5 Revision tables

*For the latest dated row of [#419](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/419).*

- **A revision table is on 38 of 39 projects.** Its filled rows are dated almost everywhere; the exceptions are
  unfilled template placeholders, dates written inside the description text, and month-and-year dates.
- **The order of the rows differs:** the newest row is on top in most projects, but at the bottom in three. **The
  latest row is therefore found by its date, not by its position.**
- **Revision code forms:** P01–P06, C01–C04, T01–T03, P01.1, 00/01/02, A–D, a–g, and a dash for a first issue;
  sequences mix them (P01, P02, then C01; 00 to 02, then T0 for tender).
- **The title block's revision sometimes disagrees with the table** (for example a row P1 under a title-block
  revision of another form), and some title blocks have no revision field, the table alone holding it.

### 4.6 People

*For [#179](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/179) and UC-01 CQ group 4.*

| Role | Projects, of 39 | Field kind |
|---|---|---|
| Drawn by | 32 | `DrawnByField` |
| Checked by | 30 | `CheckedByField` |
| Approved by | 24 (none in a US title block) | `ApprovedByField` |
| Designed by | 8 | none |

Values are initials, full names, or template placeholders left unfilled. "Designed by" names a person, and is part of
the roles question of [Discussion #439](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/439)
([4.12](#412-organisation-roles)).

### 4.7 Project and package

*For UC-01 CQ groups 2 and 8.*

- **The project name is printed everywhere** (38 of 39 projects).
- **The project number** (29 projects, 84%) is printed under more than ten different captions, and sometimes twice on
  one title block (for example the originator's and the client's).
- **A package** is printed in 9 projects, none of them on a UK designer's template.

### 4.8 Terms no drawing prints

*For [Discussion #433](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/433).*

- **Every field kind of `TitleblockFieldScheme` appears on some drawing.** The weakest are `DisciplineField`
  (7 projects, mostly as a code inside the drawing number), `DrawingPackageField` (9) and
  `CrossReferenceNumberField` (11, fewer than the first edition suggested once project B's number is read as the
  drawing's own).
- **The opposite gap is larger:** fields that drawings print and ADIRO had no field kind for on the survey date: stage (17 projects),
  architect (21), other organisation roles, designed by (8), file and model references (16), copyright (20), zone,
  level and location (17).

For the title block, cutting the vocabulary to what drawings print would cut nothing. This says nothing about terms
outside the title block.

### 4.9 The terms withdrawn in the first edition

*For §7.3 of the [first edition](titleblock-field-survey-2026-09.md).*

| Withdrawn term | Now |
|---|---|
| `planKey` (the DIN SPEC 91391-1 composite plan code) | **Returns:** 5 of the 6 German projects fill the drawing number with it; one of them also prints a legend that captions each segment of the code. |
| `sheetNumber` and `numberOfSheets` (the drawing's position in a set, ISO 7200 §5.1.6 and §5.1.7) | **Common but rarely captioned:** 15 projects print a number in the set, mostly as the last line of the title or inside it; 2 print "x of y" as a field. |
| `dimensionUnits` (the DIN 1356-1 units after the scale) | **Does not return**, even with German drawings: units appear in the notes, and once as a banner in the body of a facade contractor's drawing, never in a title block. |
| `supplementaryTitle` (ISO 7200 §5.2.3) | One German project prints a second title line; no drawing separates it as a field. |

The first edition expected the German sample to settle `planKey` and `dimensionUnits`; it settles them in opposite
directions.

### 4.10 Values printed outside the title block

*For [#256](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/256).*

- **Status:** banners and stamps ("Draft", "Not for construction", the German "Vorabzug", a reviewer's A/B/C stamp);
  in German drawings, the only place the status appears.
- **Stage, purpose or revision encoded in the drawing number;** in one German case the encoded phase was out of date.
- **Purpose of issue in the revision description**, not in a field.
- **Scale:** graphic scale bars, scales in layout captions (27 projects), and "do not scale" notes.
- **Paper size** on a line outside the border; CAD file paths and plot stamps along the border.

For several field kinds, the title block is not the only region that states the value: this is the evidence an
expected-source annotation, proposed on [#256](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/256), would encode.

### 4.11 View captions and names

*For [Discussion #267](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/267),
[#434](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/434) and
[#357](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/357).*

| View named in a layout caption | Projects, of 39 |
|---|---|
| Plan | 28 |
| Section | 27 |
| Detail | 25 |
| Elevation | 15 |
| Schedule | 9 |
| Schematic | 4 |
| 3D view | 3 |
| Isometric | 2 |
| Perspective, axonometric | **0** |

- German drawings name Lageplan, Grundriss, Schnitt, Ansicht and Isometrie.
- **No sampled drawing names a perspective or an axonometric view;** a 3D view is called "3D view" or "isometric".
  Separating perspective from axonometric has no evidence in this sample.
- **Caption formats:** most often a number in a bubble, the title, and "SCALE 1:n" beneath; also "TITLE 1:5";
  captions with no scale; the German "Schnitt nn-nn / Maßstab 1:50"; long sections with separate horizontal and
  vertical scales.
- **"REF."** is printed as the caption of a layout's number, and is not yet a name of `LayoutNumberField`
  ([#438](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/438)).

### 4.12 Organisation roles

*For [Discussion #439](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/439), which takes up the roles
the first edition parked (its §3.1).*

- **Architect: 21 of 39 projects** (59% of the new title blocks), above the 40% rule; no field kind or property
  records it. By group: all 8 UK designers, 9 of 10 Middle East designers, 3 contractors and project A; no US or German project.
- **Other roles:** contractor (8 projects, only on contractors' drawings), engineer (7), up to nine organisation
  roles on one title block in one Middle East project; German title blocks name the client body and the drawing's
  author office ("Planverfasser").
- **The originator** is printed on 25 projects, mostly as a logo with no caption; `OriginatorField` and
  `assertsOriginator` record it.

Whether a use case needs the architect or the contractor, and in what shape (one property per role, or one property
with the role as a value), is open on [Discussion #439](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/439).

---

## 5. Limits

- **Small samples per project:** 3 to 12 title blocks each, mostly from one issue; combined sets were sampled at 5 to
  7 pages.
- **Shared templates** (see the caution in [2.1](#21-the-sample)): frequencies measure templates as much as
  drawings; the German group is one campus with about three independent templates.
- **Scans skipped:** 24 files; four projects that gave no title block and are not counted (one US public set, three
  contractor projects); and project A, scans only, counted from its 2026-09 data and not re-read.
- **Mostly the first page of a file**, so later issues of a drawing were rarely seen.
- **Text-layer reading:** fields were read from the text layer, with image checks on some title blocks; layout
  captions mainly from text.
- **Gaps in the sample:** UK designers' drawings at the construction stage (RIBA Stage 5), and main-contractor or
  design-and-build drawings, are still missing. The public desk research is mostly planning and consenting
  submissions (largely RIBA Stage 3); only 4 of its 30 UK drawings are tender or construction issues.
- **Standards not read** for [4.1](#41-stage-status-and-purpose-of-issue): BS EN ISO 19650-2 and its National Annex
  themselves (only as reproduced in the UK BIM Framework guidance), BS 1192:2007+A2:2016, BS 8536, and rail-sector
  information standards, which are not public. The copy of GG 184 read is marked superseded.

---

## 6. What changed since the 2026-09 edition

- **The sample:** 39 projects and 196 title blocks, instead of 4 projects; Germany, the US and facade contractors are
  groups of their own, and every caption is recorded as printed, with the form of its value.
- **Fields the first edition found on no project now clear the 40% rule:** project number, originator, approved by,
  status, and two fields with no field kind on the survey date, stage and architect.
- **Cross-reference number** is weaker than the first edition found (11 projects, 21%), once project B's "Design Team
  Drawing Number" is read as the drawing's own number.
- **The withdrawn terms of §7.3:** the composite plan code returns, inside the drawing number; the number of a
  drawing in its set is common but rarely captioned; dimension units do not return.
- **New questions answered:** stage, status and purpose; dates; the names of the field kinds; scale forms; revision
  tables; values outside the title block; view captions and names.
