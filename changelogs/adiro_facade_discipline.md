# Changelog — adiro_facade_discipline

Per-module SemVer. See [../docs/contribute/versioning/](../docs/contribute/versioning/).
Format: [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

## [5.0.4] — 2026-12-14

### Changed
- **The header states a logo, the source, the contributors and the compatibility with the previous release** ([#458](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/458)), the detailed metadata the FAIR checks of FOOPS! read: `foaf:logo` (the site's logo, `https://w3id.org/adiro/img/favicon.png`), `dcterms:source` (the repository, which holds the documentation, issues, Discussions and decisions the module comes from), `dcterms:contributor` (each author of `CITATION.cff`, by their ORCID IRI) and, written by the release cut beside `owl:priorVersion`, `owl:backwardCompatibleWith` the previous version IRI after a MINOR or PATCH release or `owl:incompatibleWith` it after a MAJOR one. Header only; no term changes.

## [5.0.3] — 2026-12-13

### Changed
- **The header states the creation date, a citation, the DOI and the status** ([#408](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/408)), the metadata the FAIR checks of FOOPS! read: `dcterms:created` (the date of the first release under the module's name, as `dcterms:issued`), `dcterms:bibliographicCitation` (the authors, the year of the DOI, the suite and the module, with the DOI), `bibo:doi` (the repository's Zenodo concept DOI, `10.5281/zenodo.24319134`, of which every release is a version) and `bibo:status` (published). Header only; no term changes.

## [5.0.2] — 2026-12-10

### Changed
- **A term's definition is a `skos:definition`, and `rdfs:comment` is its commentary** ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273)). The module's 26 terms that defined themselves in `rdfs:comment` (the facade component and system classes, the curtain-wall types, the brackets, the glazing units, the sealing and fire-stopping components and the two property categories) now carry their definition as `skos:definition`. Four definitions held an example, which moves to `rdfs:comment` as a sentence of its own, following [#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339): the joint a `Firestop` closes, the components a `Bracket` fixes and a `ShelfAngle` supports, and where `MineralWool` is typically placed. `CavityBarrier`'s note that it is modelled as a kind of gasket is commentary, so it moves to `rdfs:comment` too. `DGU`'s second sentence, on what the sealed gap gives the glazing, is rationale and moves to `rdfs:comment` too. The others have no `rdfs:comment`. No IRI, axiom or label changes. Downstream consumers that read a term's `rdfs:comment` as its definition may need adjustments. The module's other 70 terms have no description yet ([#87](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87)).
- **Definitions that only restated a term's name now say what the term is** ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273)). `FacadeSystem`, `LinearComponent`, `PanelComponent`, `PointComponent`, the three curtain-wall types (`StickCurtainWall`, `UnitisedCurtainWall`, `SemiUnitisedCurtainWall`), `TGU`, `SFS`, the three brackets (`DeadLoadBracket`, `HelpingHandBracket`, `PrecastRestraintBracket`) and `GlazingProperties` were defined by their label or by "Element category - …"; each definition now says what the term is, in line with its axioms. `FacadeSystem`'s note "part of support type" is removed: the suite has no term called "support type". `SFS`'s expansion is in the comment. `CavityBarrier`'s definition now says it is a type of gasket, its only axiom. No IRI, axiom or label changes.

## [5.0.1] — 2026-11-30

### Changed
- **The module is licensed CC BY 4.0** ([#276](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/276)), not GPL-3.0: `dcterms:license` names <https://creativecommons.org/licenses/by/4.0/>. Reuse needs attribution only, so another ontology can import or extend its terms under its own licence. Every earlier release, which states GPL-3.0, is also licensed CC BY 4.0 ([#333](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/333)). `LICENSING.md` says what in the repository is under which licence. No IRI, axiom or term changes.
- **The header carries the metadata vocabulary catalogues read** ([#284](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/284)): `vann:preferredNamespacePrefix` and `vann:preferredNamespaceUri`, `dcterms:issued` (the first release under this name) and `dcterms:modified` (the latest release, which the release cut now keeps up to date). `dcterms:description` is the module's introduction, the same text as its `rdfs:comment`; it was an older, shorter text that said something else. No IRI, axiom or term changes.
- **The module's introduction names the modules it builds on** ([#324](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/324)): it named the symbology module, which it does not import. It now says it builds on the drawing-metadata and discipline-core modules. No IRI, axiom or term changes.

## [5.0.0] — 2026-11-26

### Changed
- **BREAKING: renamed from `adiro_facade_domain`** ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281)). The module, its ontology IRI and the IRI of every term it defines now use `adiro_facade_discipline` (`https://w3id.org/adiro/adiro_facade_discipline`) instead of `adiro_facade_domain`, and the title says "ADIRO Facade Discipline Ontology". Nothing else changes: the terms, their definitions and their axioms are those of the old module's final release, whose version this release follows with a MAJOR bump. Its import and its prefix follow `adiro_discipline_core`. Every release of the old module stays published at its own IRI and is named here with `owl:priorVersion`; its history is in [its changelog](adiro_facade_domain.md), and the old module is deprecated for its final release (adiro_facade_domain 4.0.1) and stays in `src/` for one release cycle. The example images are published under the new module's path. `migration/aec_to_adiro.ttl` maps each old term IRI, from `aec_*` and from the earlier `adiro_*` module, to the new one, and `scripts/migrate_aec_to_adiro.py` rewrites a graph or a list of links. Downstream consumers may need adjustments: the annotation tooling reads the class IRIs, so every class and property of the module has a new IRI.
