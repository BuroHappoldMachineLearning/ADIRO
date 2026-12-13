Changes from v{previous}, made when CQ 7.5 was extended to inline references ([#444](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/444)). MAJOR: a competency question is re-scoped.

- **CQ 7.5** (§4, §5): which detections of a reference symbol **or an inline reference** have a type assertion that is pending or rejected. Before, the query matched `adsym:ReferenceSymbol` only, so an inline reference whose type was not yet accepted was listed by no query: CQ 7.1 leaves it out, as it does a symbol of unaccepted type, and says that CQ 7.5 lists it. The recorded query now takes the value of the type assertion from both classes.
- **A mention is not listed**: `adsym:DrawingIdentifierMention` and `adsym:LayoutIdentifierMention` are parts of a reference, and a reviewer reads the reference.
- **No term changes**: `adprov:DetectedType` already takes any class as its value.
