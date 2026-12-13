# AEC Drawing Ontologies

<!-- Latest-release badges: one per module in src/ (not a module a renamed one replaces) (checked by tests/test_readme_badges.py). Each reads
     badges/<module>.json from the docs site (scripts/release_badges.py), which every docs deploy refreshes
     from versions/, so the badges update after a release is published. Each badge links to its latest
     release page; the Release PR (scripts/prepare_release.py) bumps those links at the release cut.
     The Build status column shows the latest run of the release and publishing workflows (docs/contribute/build-status.md); each badge links to its section there. -->
<table align="center">
  <tr>
    <td><img src="docs/img/adiro_banner.png" alt="ADIRO" width="320"></td>
    <td align="left" valign="middle">
      <b>Latest releases</b><br>
      <a href="https://github.com/BuroHappoldMachineLearning/ADIRO/releases/tag/adiro_provenance-v3.0.1"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fburohappoldmachinelearning.github.io%2FADIRO%2Fbadges%2Fadiro_provenance.json" alt="adiro_provenance"></a><br>
      <a href="https://github.com/BuroHappoldMachineLearning/ADIRO/releases/tag/adiro_geometry-v3.1.3"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fburohappoldmachinelearning.github.io%2FADIRO%2Fbadges%2Fadiro_geometry.json" alt="adiro_geometry"></a><br>
      <a href="https://github.com/BuroHappoldMachineLearning/ADIRO/releases/tag/adiro_drawing_metadata-v10.0.0"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fburohappoldmachinelearning.github.io%2FADIRO%2Fbadges%2Fadiro_drawing_metadata.json" alt="adiro_drawing_metadata"></a><br>
      <a href="https://github.com/BuroHappoldMachineLearning/ADIRO/releases/tag/adiro_drawing_symbology-v7.0.1"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fburohappoldmachinelearning.github.io%2FADIRO%2Fbadges%2Fadiro_drawing_symbology.json" alt="adiro_drawing_symbology"></a><br>
      <a href="https://github.com/BuroHappoldMachineLearning/ADIRO/releases/tag/adiro_discipline_core-v5.0.3"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fburohappoldmachinelearning.github.io%2FADIRO%2Fbadges%2Fadiro_discipline_core.json" alt="adiro_discipline_core"></a><br>
      <a href="https://github.com/BuroHappoldMachineLearning/ADIRO/releases/tag/adiro_facade_discipline-v5.0.3"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fburohappoldmachinelearning.github.io%2FADIRO%2Fbadges%2Fadiro_facade_discipline.json" alt="adiro_facade_discipline"></a><br>
      <sub>Renamed from <code>adiro_common_symbols</code>, <code>adiro_domain_common</code> and <code>adiro_facade_domain</code> (<a href="https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281">#281</a>); the old releases stay published.</sub><br>
    </td>
    <td align="left" valign="middle">
      <b>Build status</b><br>
      <a href="https://burohappoldmachinelearning.github.io/ADIRO/contribute/build-status/#build-and-tests"><img src="https://img.shields.io/github/actions/workflow/status/BuroHappoldMachineLearning/ADIRO/generate-deploy-docs.yml?branch=main&label=build%20%26%20tests" alt="build and tests"></a><br>
      <a href="https://burohappoldmachinelearning.github.io/ADIRO/contribute/build-status/#post-deploy-checks"><img src="https://img.shields.io/github/actions/workflow/status/BuroHappoldMachineLearning/ADIRO/post-deploy-checks.yml?branch=main&label=site%20checks" alt="site checks"></a><br>
      <a href="https://burohappoldmachinelearning.github.io/ADIRO/contribute/build-status/#release-pr"><img src="https://img.shields.io/github/actions/workflow/status/BuroHappoldMachineLearning/ADIRO/release-pr.yml?branch=main&label=release%20PR" alt="release PR"></a><br>
      <a href="https://burohappoldmachinelearning.github.io/ADIRO/contribute/build-status/#snapshot"><img src="https://img.shields.io/github/actions/workflow/status/BuroHappoldMachineLearning/ADIRO/backup-version.yml?label=snapshot" alt="release snapshot"></a><br>
      <a href="https://burohappoldmachinelearning.github.io/ADIRO/contribute/build-status/#reasoning"><img src="https://img.shields.io/github/actions/workflow/status/BuroHappoldMachineLearning/ADIRO/reasoning-main.yml?branch=main&label=reasoning" alt="reasoning"></a><br>
      <a href="https://burohappoldmachinelearning.github.io/ADIRO/contribute/build-status/#ci-alert-issues"><img src="https://img.shields.io/github/issues/BuroHappoldMachineLearning/ADIRO/ci-alert" alt="open CI alerts"></a><br>
      <sub><a href="https://burohappoldmachinelearning.github.io/ADIRO/contribute/build-status/">What do these mean?</a></sub>
    </td>
  </tr>
</table>

<p align="center"><a href="https://doi.org/10.5281/zenodo.24319134"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.24319134.svg" alt="DOI"></a></p>

ADIRO (*AEC Drawing Information Representation Ontologies*) is a set of ontologies for AEC (*Architecture, Engineering, and Construction*) drawing representation, designed to support machine learning tasks, in particular information extraction workflows.

The ontologies include concepts for drawing metadata, common symbols, domain-common symbols, and domain-specific symbols.  
They can be used to represent the information in AEC drawings, to make them machine-readable, and to support the creation of graph databases and knowledge graphs.

## Documentation

Find the docs here: https://burohappoldmachinelearning.github.io/ADIRO/.

<details>
<summary>
     How is the documentation implemented
</summary>


### Documentation technology

The documentation site is built with **[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)** and deployed to GitHub Pages whenever:
- Changes are pushed to the `main` or `master` branch
- The workflow is manually triggered from the GitHub Actions tab

The site provides a landing page (`docs/index.md`), a **Use Cases** page (`docs/specification/use-cases/README.md`), an **Ontology Requirements (ORSD)** page (`docs/specification/ORSD_v1.8.md`), and a detailed per-ontology reference page for each ontology, generated with **[pyLODE](https://github.com/RDFLib/pyLODE)**.


### Documentation website automation

- `scripts/generate_docs.py` reads every `.ttl` in `src/`, generates a pyLODE HTML reference page for each into `docs/`, copies the `.ttl` and `*.display.json` sources into `docs/`, and (re)generates the MkDocs landing page `docs/index.md` (including the auto-discovered list of ontologies).
- `mkdocs.yml` configures the Material site. It uses `docs/` as its source directory, so the generated pyLODE HTML pages, the `.ttl` sources, and the `.display.json` files are copied verbatim into the built site alongside the Markdown pages.
- The site is built into `site/` (git-ignored) and deployed to GitHub Pages.


### Preview the site locally

To view the documentation site on your machine with live reload:

```bash
# 1. Install dependencies (once)
uv sync

# 2. Generate the pyLODE ontology pages + the MkDocs landing page (docs/index.md)
uv run python scripts/generate_docs.py

# 3. Start the live-reloading preview server
uv run mkdocs serve
```

Then open **http://127.0.0.1:8000/ADIRO/** in your browser. The server rebuilds automatically whenever you edit a file under `docs/` or `mkdocs.yml`.

> Tip: to serve on a different address/port, use e.g. `uv run mkdocs serve -a localhost:8001`.

### Building the static site

To produce the deployable static site (what CI publishes to GitHub Pages):


```bash
uv run python scripts/generate_docs.py   # regenerate ontology pages + index.md
uv run mkdocs build                       # outputs the static site into site/
```

Each `.ttl` file in `src/` gets a corresponding `.html` reference page in `docs/`, and any `*.display.json` files are copied to `docs/` for public access via GitHub Pages. The final static site is produced in `site/` (git-ignored).


</details>


## Licence

The ontologies, their documentation, the data checks and the example images are licensed [CC BY 4.0](LICENSES/CC-BY-4.0.txt); the code (scripts, `ttl2md`, tests, workflows) is licensed [GPL-3.0](LICENSE). [`LICENSING.md`](LICENSING.md) says which file is under which licence; every earlier release of a module is also licensed CC BY 4.0, in addition to the GPL-3.0 it states.

## Contributing

Contributions are welcome — please propose additions or changes as a
**[GitHub issue](https://github.com/BuroHappoldMachineLearning/ADIRO/issues)**.

See the **[Contribute](https://burohappoldmachinelearning.github.io/ADIRO/contribute/)** section of the documentation site for details:

- **[Adding New Ontologies](https://burohappoldmachinelearning.github.io/ADIRO/contribute/adding-ontologies/)** — how to add a new `.ttl` and have it documented automatically.
- **[Versioning](https://burohappoldmachinelearning.github.io/ADIRO/contribute/versioning/)** — versioned/unversioned IRIs, version backups, and how to cut a new version.
- **[Design Decisions](https://burohappoldmachinelearning.github.io/ADIRO/specification/design-decisions/)** — rationale behind OWL restrictions, annotation properties, and relationship modelling.
