# Code lists that mean similar things

How ADIRO relates two code lists whose values mean similar things: the status codes of the UK National Annex and
ADIRO's review states, and the stages of three plans of work. The code lists themselves are in
`adiro_drawing_metadata`; the use case that reads the links is
[UC-01](../use-cases/UC-01/UC-01-Titleblock-Based%20Drawing%20Search.md) (CQ 7.2, CQ 7.3 and CQ 8.2).

## The rule

A value printed on a drawing is a concept of the code list it comes from (`skos:inScheme`), so the same printed code in
two conventions stays two values ("S4" means different things in the 2018 and the 2021 National
Annex). A code (`skos:notation`) is therefore unique only within its list, never across lists: the HOAI work stages 1 to
7 and the RIBA 2020 stages 1 to 7 share their numbers, so a bare "Stage 3" names a stage of either. A consumer that
places a printed code chooses the list from the context (the plan of work the project follows, a prefix printed with the
code such as "LPH", "LP" or "RIBA", or the caption), and leaves a code the context does not settle for review. Where a
value of one list means nearly what a value of another means, ADIRO links the two:

- **`skos:closeMatch`, never `skos:exactMatch`.** `skos:exactMatch` is transitive: two values matched exactly to one
  value would be equal to each other. HOAI LPH 3 and LPH 4 are both close to RIBA Stage 3, and S3 is close to both For
  Comment and For Review; exact matches would make LPH 3 equal to LPH 4 and For Comment equal to For Review. A close
  match states only that the pair is near enough to answer a question with, and carries no logical consequence.
- **One target per stage.** A stage of the HOAI or the AIA list is linked to exactly one RIBA Plan of Work 2020 stage, so
  the RIBA rank it is compared by is never ambiguous. A status code may be close to two review states (S3), because a
  status question asks whether a code matches a state, not where it ranks.
- **The links are stated on the value of the other list.** The HOAI and AIA stages carry their link to a RIBA stage, and
  the National Annex codes carry theirs to a review state; neither ADIRO list is edited when another list is linked to it.
- **Queries follow the links explicitly.** ADIRO's recorded queries use no inference, so a query that compares across
  lists names the link, in either direction: `?stage (skos:closeMatch|^skos:closeMatch)? ?riba` for a stage (CQ 7.3),
  `?code (skos:closeMatch|^skos:closeMatch)? admeta:ForCommentStatus` for a status (CQ 8.2). The link and the code lists
  are read from the ontology, loaded into the store as data.
- **A value with no link is left out, not ranked.** A stage linked to no RIBA stage is not compared with one: CQ 7.3
  leaves it out, as not comparable, not as earlier.

## The pairs are judgement

None of the sources states a correspondence with another list: the HOAI, the AIA and the RIBA Plan of Work each describe
their own stages, and the National Annex its own codes. Every pair is ADIRO's judgement, and the `rdfs:comment` of each
scheme says so and lists its pairs:

| Code list | Linked to | Where the pairs are listed |
|---|---|---|
| `HOAI2021WorkStageScheme` (LPH 1 to 9) | the RIBA Plan of Work 2020 stages | the scheme's comment; the table in UC-01's design note on stages of different plans of work, under FR 7 |
| `AIAPhaseScheme` (schematic design to construction administration) | the RIBA Plan of Work 2020 stages | the same |
| `UKNationalAnnex2021SuitabilityScheme` (S0 to S5, A, B) | the `ReviewStateScheme` | the scheme's comment; UC-01's note under CQ Group 7 |

The stage pairs that are least obvious are those of a step the RIBA plan does not make a stage: the permit planning
(LPH 4) is close to Stage 3, at whose end a planning application is often made, and the tender stages (LPH 6, LPH 7,
bidding or negotiation) are close to Stage 4, in which the information to build from is completed, since the RIBA plan
treats procurement as a task that can fall in more than one stage. The stages were added and linked in
[#466](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/466), the status codes in
[#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263).

## Changing a pair, or linking another list

A pair that gives a wrong answer is changed through an issue that names the pair, the drawings or the source that show
it is wrong, and the question whose answer changes; a changed link is a change to the module, recorded in its changelog.
A project's own code list (an earlier RIBA plan, a client's framework of stages) is linked in the same way, in the
project's own namespace: each of its stages carries one `skos:closeMatch` to a RIBA 2020 stage, and its drawings then
answer the questions that compare stages across plans of work, such as CQ 7.3, with no change to the query.
