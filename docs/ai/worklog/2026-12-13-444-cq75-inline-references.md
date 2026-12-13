## 2026-12-13 - UC-03 CQ 7.5 also lists pending or rejected inline references ([#444](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/444))

- CQ 7.5 asked about type assertions whose value is `adsym:ReferenceSymbol` only; an inline reference is typed by the same assertion and promotion (convention 11), so one left `Pending` or `Rejected` was listed by no query, while CQ 7.1's note says CQ 7.5 lists it. The recorded query (`VALUES ?type { ReferenceSymbol InlineLayoutDrawingReference }`), the question, the §4 row and the sentence under the query now cover both. No ontology term changes.
- `tests/test_uc03_competency_queries.py`: the CQ 7.5 test gains a pending and a rejected inline reference (listed), an accepted one, one whose rejection was overturned, and a pending mention (not listed).
- Use-case history: `unreleased/444-cq75-inline-references.md` (MAJOR, a question re-scoped).
- Deferred: whether CQ 7.5 should also list pending detections of a mention; the issue leaves it open, since a reviewer reads the reference.
