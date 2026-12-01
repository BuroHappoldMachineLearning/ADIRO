# Changelog — adiro_discipline_core

Per-module SemVer. See [../docs/contribute/versioning/](../docs/contribute/versioning/).
Format: [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

### Changed
- **A term's definition is a `skos:definition`, and `rdfs:comment` is its commentary** ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273)). For each of the module's 58 terms that still defined themselves in `rdfs:comment` (the material, section-shape, structural and discipline classes, the property categories and `hasDiscipline`), the opening sentence of its comment, which says what the term is, is now its `skos:definition`, and the rest of the comment stays in `rdfs:comment`; the 57 terms whose comment is only that sentence have a `skos:definition` and no `rdfs:comment`. No wording, IRI, axiom or label changes. Downstream consumers that read a term's `rdfs:comment` as its definition may need adjustments.

## [5.0.1] — 2026-11-30

### Changed
- **The module is licensed CC BY 4.0** ([#276](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/276)), not GPL-3.0: `dcterms:license` names <https://creativecommons.org/licenses/by/4.0/>. Reuse needs attribution only, so another ontology can import or extend its terms under its own licence. Every earlier release, which states GPL-3.0, is also licensed CC BY 4.0 ([#333](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/333)). `LICENSING.md` says what in the repository is under which licence. No IRI, axiom or term changes.
- **The header carries the metadata vocabulary catalogues read** ([#284](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/284)): `vann:preferredNamespacePrefix` and `vann:preferredNamespaceUri`, `dcterms:issued` (the first release under this name) and `dcterms:modified` (the latest release, which the release cut now keeps up to date). `dcterms:description` is the module's introduction, the same text as its `rdfs:comment`; it was an older, shorter text that said something else. No IRI, axiom or term changes.
- **The module's introduction names the module it builds on** ([#324](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/324)): it said the module "sits between the drawing symbology and the discipline-specific modules", but it imports only `adiro_drawing_metadata`. It now says it builds on the drawing-metadata module. No IRI, axiom or term changes.

## [5.0.0] — 2026-11-26

### Changed
- **BREAKING: renamed from `adiro_domain_common`** ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281)). The module, its ontology IRI and the IRI of every term it defines now use `adiro_discipline_core` (`https://w3id.org/adiro/adiro_discipline_core`) instead of `adiro_domain_common`, and the title says "ADIRO Discipline Core Ontology". Nothing else changes: the terms, their definitions and their axioms are those of the old module's final release, whose version this release follows with a MAJOR bump. Every release of the old module stays published at its own IRI and is named here with `owl:priorVersion`; its history is in [its changelog](adiro_domain_common.md), and the old module is deprecated for its final release (adiro_domain_common 4.0.1) and stays in `src/` for one release cycle. The example images are published under the new module's path. `migration/aec_to_adiro.ttl` maps each old term IRI, from `aec_*` and from the earlier `adiro_*` module, to the new one, and `scripts/migrate_aec_to_adiro.py` rewrites a graph or a list of links. Downstream consumers may need adjustments: the annotation tooling reads the class IRIs, so every class and property of the module has a new IRI.
