# Adding a module

A module is one Turtle file directly in `src/` (the validator and the documentation read `src/*.ttl`, not subfolders). The
documentation build finds it and generates its pages, but a new module also needs the steps below. Each one names what fails, or
what goes wrong, without it.

Renaming a module is a different change, with its own steps: see "Renaming a module" in [Versioning](versioning/index.md).

## 1. Write `src/<module>.ttl`

- **The header**, which `scripts/validate_ontology.py` checks for agreement:
    - the ontology IRI `https://w3id.org/adiro/<module>`;
    - `owl:versionIRI <https://w3id.org/adiro/<module>/<version>>` and `owl:versionInfo "<version>"`, the same version in both. A
      module never released before is first released at the version it declares, so declare the one it should start at.
- **`dcterms:title`** ("ADIRO … Ontology") and an **`rdfs:comment`** on the `owl:Ontology`. That comment is the introduction of
  the module's page: a short paragraph on the module's role, not a list of its terms.
- **What catalogues and FAIR checks read**, on the `owl:Ontology` ([#284](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/284),
  [#408](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/408)): the same text as `dcterms:description`,
  `vann:preferredNamespacePrefix` and `vann:preferredNamespaceUri`, `dcterms:issued` and `dcterms:created` (the date of the
  first release), `dcterms:modified` (the release cut sets it), a `dcterms:bibliographicCitation` (copy another module's and
  change the title), `bibo:doi` (the repository's Zenodo DOI) and `bibo:status`, `foaf:logo`, `dcterms:source` and one
  `dcterms:contributor` per author of `CITATION.cff` (copy them from another module;
  [#458](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/458)). The release cut writes the compatibility with the
  previous release (`owl:backwardCompatibleWith` or `owl:incompatibleWith`); a first release has none. `tests/test_module_headers.py` checks them.
- **The prefix of the module's names** is "ad" and its role (`adprov:`, `admeta:`, …). Declare only the prefixes the module uses.
- **`owl:imports`** only the modules whose terms it uses.
- **Every term** has one `rdfs:label` in English and a `skos:definition`. Its `rdfs:comment`, if any, is commentary (see
  `AGENTS.md`, "Every ADIRO term needs a `skos:definition`").

Validate it at once: `uv run python scripts/validate_ontology.py src/<module>.ttl`.

## 2. Pin its imports in `config/module_imports.json`

Add an entry for the module, with each module it imports and the reason, a sentence of at least five words that says which of
its terms use the import (`{}` when it imports none). `tests/test_module_imports.py` fails while the pin and the real `owl:imports`
differ, or when a reason is shorter.

## 3. Add it to `src/catalog-v001.xml`

Add a line `<uri name="https://w3id.org/adiro/<module>" uri="<module>.ttl"/>`, so the reasoner (`scripts/run_reasoning.sh`)
resolves an import of the module offline, as it does for the others.

## 4. Start `changelogs/<module>.md`

Copy the header of another module's changelog, with its empty `## [Unreleased]` heading, and write a first entry that says what
the module is as an entry file, `changelogs/unreleased/<module>/<issue>-<slug>.md` (starting with `### Added`; see
[Writing a changelog entry](versioning/index.md#writing-a-changelog-entry)). The validator warns on a pull request that changes
`src/<module>.ttl` without a changelog entry, and the Release PR collects the entries into the release notes.

## 5. Add a release badge to `README.md`

Copy another module's badge line in the release table and change the module name and the version. `tests/test_readme_badges.py`
fails without it, or when its link does not name the declared version.

## 6. Place it in the module order of `scripts/generate_docs.py`

Add the module to `dependency_order` in `sort_by_dependency`, after the modules it imports. The order drives the navigation of
the ontology pages, the index and the dependency diagrams. A module that is not listed is placed last.

## 7. Describe it in the specification

- The [modularization page](../specification/design-decisions/modularization/index.md): a row in its table and its imports in
  the diagram. `tests/test_modularization_page.py` fails until the page lists every module in `src/` with its namespace and imports.
- The module hierarchy of each use case that uses the module (§7 of UC-01 and UC-03), with an entry in that use case's `unreleased/` folder: the version is given after the merge ([#391](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/391)).
- The module list in `AGENTS.md` ("Purpose" and "Versioning").

## 8. Regenerate and check

```bash
uv run python scripts/generate_docs.py   # the module's pages, the index and the navigation
uv run pytest tests -q
uv run mkdocs build --strict
```

Optionally, add `src/<module>.display.json` for the module's layout in the interactive view; a module without one gets the
default layout.

Then open the pull request as `AGENTS.md` ("Contributor workflow") describes. Leave the release to the Release PR.
