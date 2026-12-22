# AGENTS.md — ADIRO

Shared, **tool-agnostic** working guide for AI assistants (Claude Code, Cursor, and any other agent) and
humans. This is the **single source of truth** for how to work in this repo; each tool's native entry file
points here instead of restating it, and a skill links to the relevant section instead of summarising it:
- **Claude Code** → `CLAUDE.md` imports this file; the `deploy` skill (`.claude/skills/deploy/`) points here.
- **Cursor** → `.cursor/rules/general.mdc` references this file and adds only Cursor-specific rules.

Keep this in sync with the code: if a convention here changes, change it **here** and let the adapters
inherit it. On any conflict between this file and the CI/build files (`.github/workflows/`, `mkdocs.yml`,
`pyproject.toml`, `scripts/`), **the CI/build files win — fix this file.**

## Purpose
ADIRO (*AEC Drawing Information Representation Ontologies*) is a bundle of OWL/TTL ontologies for AEC
(Architecture, Engineering & Construction) drawing representation, built to support machine-learning tasks —
in particular information-extraction workflows. It defines concepts for drawing metadata, common symbols,
domain-common symbols, and domain-specific symbols so AEC drawings can be made machine-readable and drive
graph databases / knowledge graphs.

**ADIRO is a SUITE of ontologies, not one ontology.** Every module has its own scope, its own version and
its own competency questions, and a statement that is true of one is routinely false of another. Read the
whole `src/` listing before generalising, and say *which module* you mean.

Ontology sources live in `src/` as independently versioned modules (dependency order):
1. `adiro_provenance` — foundational, domain-neutral: reified `Assertion` + `InferenceMeta` carrying
   extraction provenance and confidence; PROV-O-aligned. Also defines `InferredEntity`, the superclass of
   anything ADIRO infers that bears provenance/confidence. Also holds the file a drawing is stored in (`DrawingFile`,
   `FilePage`) and the agents (`Party`, `Person`, `Organisation`), aligned to ISO 21597-1 (ICDD). Imported by the drawing modules.
2. `adiro_geometry` — foundational, domain-neutral: `BoundingBox` (a provenance-bearing `InferredEntity`, and a
   GeoSPARQL `geo:Geometry`) + `CoordinateFrame` (a page of a file read in one coordinate convention: named space, unit, profile). Imports
   `adiro_provenance`, which holds the page; used by UC-01 and UC-03.
3. `adiro_drawing_metadata` — drawing/layout/document structure (titleblock, legend, revision table, drawing types…).
4. `adiro_drawing_symbology` — the symbols, marks and text a drawing uses, shared by every discipline (dimensions, grids, the reference symbol and the reference expressions, levels…).
5. `adiro_discipline_core` — the shared base of the discipline modules: materials, section shapes, structural components and loads, and the `Discipline` classes.
6. `adiro_facade_discipline` — facade-engineering discipline-specific concepts (`:FacadeComponent`, `:DGU`, …).

The modules were called `aec_*` until their final releases (`aec_provenance` 1.1.0, `aec_geometry` 2.0.0,
`aec_drawing_metadata` 6.0.0, `aec_common_symbols` 4.0.1, `aec_domain_common` 3.0.1, `aec_facade_domain` 3.0.1), which are
deprecated and replaced by the `adiro_*` modules ([#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171)). The
`aec_*` files have left `src/`; their releases, tags, snapshots, changelogs and example images stay. Their pages stay on the
site, generated from each final release (`generate_docs.find_ttl_files` adds it as the module's latest file), with a
"Deprecated" warning and row, out of the navigation, the index, the diagrams and the search. `migration/aec_to_adiro.ttl` and
`scripts/migrate_aec_to_adiro.py` move data and links to the new IRIs (`docs/migrating-from-aec.md`), and
`tests/test_rename_to_adiro.py` checks that each new module is its predecessor's final release under the new names.

Three of the `adiro_*` modules were renamed in turn ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281)): `adiro_common_symbols` to `adiro_drawing_symbology`, `adiro_domain_common` to
`adiro_discipline_core` and `adiro_facade_domain` to `adiro_facade_discipline`. Each was released once more as deprecated (`owl:deprecated true`,
`dcterms:isReplacedBy` its successor), and its successor entered `src/` as a copy of that final release under the new names (the history of each
module now runs through three names, `aec_*`, `adiro_*` and the new one, which `config/module_renames.json` allows as a chain). The old files stayed in
`src/` for one release cycle and then left it ([#323](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/323)); their releases stay, and their pages are generated from each final release, as
for the `aec_*` modules (`module_renames.retired` follows the chain, so the `aec_*` predecessors of the three stay retired too). The compatibility diff reads a successor as a MAJOR change of its predecessor
(`MODULE_RENAMED`) and the old module, when it leaves `src/`, as `MODULE_RETIRED`. The prefixes follow: `adsym:` for `adiro_drawing_symbology` (formerly
`csymbol:`) and `adcore:` for `adiro_discipline_core` (formerly `dcommon:`). `docs/migrating-from-aec.md` explains how to move data and links.

DAnO is **not** part of the suite: ADIRO ships no DAnO artifact — no module, no import, no annotation-level
crosswalk. The comparison with DAnO, and the reasons ADIRO mints its own terms rather than importing or aligning
to it, are **documentation only** — see `docs/specification/design-decisions/dano-comparison.md` and
`external-ontology-imports.md` (the latter also states when an external reference may sit in a core module at
all, and the optional-compatibility-layer pattern ADIRO does not currently use).

**Reasoning rule that follows.** A claim about "ADIRO" is a claim about the suite. Before writing one — in a
doc, a PR description, a comparison with another ontology, or an answer to a question — check it against
**every** module, not the one in front of you. Two real errors came from ignoring this: a DAnO comparison
asserted that ADIRO and DAnO occupy "different layers", true of the title-block vocabulary it was written
about but false for `aec_common_symbols` (now `adiro_drawing_symbology`); and UC-03's design decision 1 placed provenance "upstream/elsewhere",
a correct statement about one query-layer module read as though it settled the matter for the whole suite.

## Stack
- **Python** (3.10–3.13; CI runs 3.12), managed with **uv** (single root `pyproject.toml`).
- **pyLODE** (`pylode==3.2.3`), **rdflib** (`>=6.0.0`), **Material for MkDocs** (`mkdocs-material>=9.5.0`).
- In-repo **`ttl2md/`** package (separate `src/` tree + own tests) renders native Markdown from the TTL.
- **pytest** for tests. Write any helper script (with tests) under `scripts/`, with `uv` for dependencies.

## Docs build & publish
Material-for-MkDocs static site → GitHub Pages at **https://burohappoldmachinelearning.github.io/ADIRO/**.

- **Deploy workflow:** `.github/workflows/generate-deploy-docs.yml`. Triggers on push to `main`/`master` and
  manual `workflow_dispatch`. Jobs: `validate` + `test-ttl2md` + `test-docs` → `generate-docs` → `deploy`. `generate-docs` uploads the Pages artifact, a job
  before `deploy` uses it, and `deploy` tries `deploy-pages` a second time after a pause: uploaded a second earlier, the artifact was sometimes
  not yet listed ([#319](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/319)). Its runs are
  serialised; the checks of the published site run after it in **`post-deploy-checks.yml`** ([#217](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/217)): started by
  `workflow_run` when a deploy of `main` succeeds, with its own queue (a newer successful deploy cancels the checks of an older one; a failed one cancels nothing), so a
  deploy never waits for the previous deploy's checks. Its jobs are `check-links` (lychee, external links of the built site,
  read from the deploy's artifact; `.lycheeignore` lists what it skips, among them the OOPS! and FOOPS! home pages, which often
  time out, [#463](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/463)) and `verify-prior-versions` (below), and
  `notify-downstream` ([#481](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/481)): after a dispatched deploy
  (how a release publishes), the ADIRO Bot sends a `repository_dispatch` event `adiro-released` to each repository in the
  secret `RELEASE_NOTIFY_REPOSITORIES`, so a repository that vendors ADIRO picks up a release without polling. A secret,
  not a variable, because not every repository in it is public; a failure is a warning, never a failed run.
- **Direct pushes to `main` need a ruleset bypass** ([#173](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/173)).
  Two workflows commit straight to `main`: `generate-deploy-docs.yml` commits the regenerated `docs/` back, and
  `backup-version.yml` commits a release snapshot to `versions/`. A repository ruleset on the default branch that requires a
  pull request (or restricts updates) rejects such a push with `GH013: Changes must be made through a pull request`, so the docs
  deploy is skipped and a release never publishes its snapshot, site pages or badges. The default `GITHUB_TOKEN` (the GitHub
  Actions app) cannot be added as a bypass actor, so both workflows push with the **ADIRO Bot** app token, and the ruleset lists
  the ADIRO Bot as a bypass actor (mode "always"). Their commits carry `[skip actions]` so the push does not start the other
  workflows again. Check this before changing the ruleset, and after a failed release run
  `gh workflow run backup-version.yml -f tag=<module>-v<semver>` for each tag of the release.
- **A term's definition and commentary on the pyLODE page** ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273)): left alone, pyLODE shows `skos:definition` and `rdfs:comment` together under a single *Description* label, so `scripts/pylode_metadata.py` shows them apart: a labelled *Definition* row, then a labelled *Comment* row (it marks each `skos:definition` before pyLODE runs and builds the two rows from the mark; a term with no `skos:definition` keeps *Description*); the links from names in a definition reach both rows.
- **The pyLODE Metadata block** ([#146](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/146)): pyLODE reads a `skos:ConceptScheme` as a second ontology and would show
  its IRI and title, so `scripts/pylode_metadata.py` hands it the module's graph without that type (the Turtle is untouched), adds a **TTL source** and a **Documentation** row
  (`w3id.org/adiro/<module>.ttl`, `w3id.org/adiro/ontologies/<module>/`; an earlier release's own files) to every page, and checks that the IRI row and the heading are the
  module's own `owl:Ontology` IRI and title, for the latest page and every kept page of an earlier release: a wrong page fails the build. To correct kept pages once, run
  `generate_docs.py --refresh-module <module>` (or `--refresh-versions` for all).
- **Doc generation:** `scripts/generate_docs.py` reads every `src/*.ttl`, emits a pyLODE HTML reference page
  per ontology, emits native Markdown pages (via `ttl2md/`) into `docs/ontologies/`, copies the `.ttl` and
  `*.display.json` sources into `docs/`, and regenerates the MkDocs landing page `docs/index.md` (including
  the auto-discovered ontology list). It hard-codes a dependency sort order for the modules, and that same order
  drives: the landing/index listings, the per-page dependency diagrams, **and the left-nav sidebar** — it writes
  `docs/ontologies/.pages` (for the `awesome-pages` plugin) so the nav follows the `owl:imports` chain rather
  than alphabetical order. Each ontology page also embeds an **OntoCanvas `<iframe>`** (`## Interactive view`,
  after the intro, before `## Dependencies`); the page's intro is the module's `owl:Ontology` `rdfs:comment`,
  which should be a short, plain-language paragraph about the module's *role* (not a list of its classes).
  **The names of terms in a definition are links** ([#252](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/252)): a name written in a term's `skos:definition` or `rdfs:comment` (its local name, or a
  prefixed name) links to the term's entry on the page, or to the latest page of the module that defines it, on the Markdown
  page and on the pyLODE page alike. One implementation, `ttl2md/src/ttl2md/crosslinks.py`, holds the rules (which words are
  not linked, so an ordinary word is not); `generate_docs.py` applies it to the pyLODE HTML (`link_pylode_pages`, once every page exists,
  with the ids pyLODE gave the entries: it makes them from labels, so they are read from the pages, never computed), including
  the kept pages of earlier releases. `tests/test_definition_links.py` checks that every such link in `docs/` reaches an entry. The Turtle stays plain text: write a term's name exactly as its IRI's local name and it is linked. pyLODE shows no entry for a named
  individual or a SKOS concept, so a pyLODE page links those to their entry on the Markdown page, where `ttl2md` documents SKOS
  concepts in a **Concepts** section, each scheme followed by its concepts ([#255](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/255)). The
  external resource links (TTL source, pyLODE HTML, OntoCanvas) point at the permanent **`w3id.org/adiro`** front
  door — which 302-redirects to the Pages host with permissive CORS — not the `github.io` host directly. Do the same when you reference an ontology IRI, a versioned IRI (`…/adiro/<module>/<semver>`)
or the docs in an issue, PR, changelog, release note or message: use `w3id.org/adiro`; the `github.io` host is only the
physical fetch host. The one exception is the **preview of a branch** (the OntoCanvas link in the PR description, below),
which must point at the branch's raw file, because `w3id.org/adiro` resolves to the released version. CI
  commits the regenerated `docs/` back, then runs `mkdocs build` (output `site/`, git-ignored) and deploys the artifact.
- **A documentation page per version** ([#124](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/124)): every ontology page
  opens with a **version dropdown** (the selected version and its status, "latest" or "<newest> available", then every version,
  newest first). The latest page stays at `docs/ontologies/<module>.md` (generated from `src/`). Each earlier release archived
  under `versions/<module>/<version>/` gets its own page `docs/ontologies/<module>/<version>.md` and pyLODE HTML
  `docs/<module>/<version>/<module>.html`, generated from that snapshot, so everything on it (terms, links, OntoCanvas view, dependency
  diagram) is that version's. The Markdown pages are regenerated on every run (an earlier release's pyLODE HTML is generated once and kept, because the release never changes and pyLODE's output order is not stable; `generate_docs.py --refresh-versions` redoes it), committed with the rest of `docs/`, and kept out of the nav and the
  search. The version logic is `scripts/ontology_versions.py` (pure, unit-tested); the generator removes the pages of a version that
  is now the latest or no longer exists.
- **Local preview (uses `uv`):**
  ```bash
  uv sync                                    # install deps (once)
  uv run python scripts/generate_docs.py     # regenerate ontology pages + docs/index.md
  uv run mkdocs serve                         # live preview at http://127.0.0.1:8000/ADIRO/
  # or: uv run mkdocs build                   # produce the static site into site/
  ```
- `docs/brainstorming/` and `docs/ai/` are excluded from the built site (`exclude_docs` in `mkdocs.yml`) —
  verify before assuming a docs page publishes. Design-decision notes live under `docs/specification/` and **are** published: a note about one use case
  in that use case's `design-notes/` folder (`docs/specification/use-cases/UC-*/design-notes/`), a suite-wide note (including
  modularization write-ups) in `docs/specification/design-decisions/`.

## Validation & YouTrack-sync CI
- **`.github/workflows/validate-ontology.yml`** — on PRs to any branch that change what it reads (`src/`, `versions/`, `assets/`,
  `changelogs/`, `config/`, the scripts it runs and imports, the dependencies; [#316](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/316)); runs `scripts/validate_ontology.py`
  over `src/*.ttl` (parse check, circular-subclass detection, ensures an `owl:Ontology` declaration, and
  per-module version consistency — `owl:versionInfo` == `owl:versionIRI` tail == ontology IRI + version), plus
  `scripts/compat_diff.py` (RES-67, *warn* mode) which flags when a module's declared SemVer bump is smaller
  than its change requires. It compares SKOS concepts and schemes too, as individuals: their classes and everything said of
  them, so a change to a field kind is released ([#254](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/254)). The same validate step gates the deploy workflow. The repository's `tests/` (`pytest`) run on **every** PR in their own
  check, **`tests.yml`** ("Tests", [#316](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/316)); they used to run only on a push to `main`, after a failing test could already have merged, and then as a step of
  this workflow, where a failing test read as an ontology failure. The validator's check for internal tool names, which reads files outside
  the paths above, is also a test of the real repository (`tests/test_internal_names.py`), so it runs on every PR. On a PR (`BASE_REF` set) it also
  warns when `src/<module>.ttl` changed but the module has no changelog change: no entry file in `changelogs/unreleased/<module>/`
  and no change to `changelogs/<module>.md` ([#105](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/105), [#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431)); advisory, and `ENFORCE_CHANGELOG=1`
  makes it blocking. It rejects (blocking) an entry file the release cut could not collect: a wrong name, an unknown section, a folder that names no module. The warning appears in the QC comment (`ontology-reasoning.yml`). It also requires every module's
  `owl:priorVersion` list to name all earlier archived releases ([#122](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/122)),
  and after each deploy `scripts/check_prior_versions.py` (`post-deploy-checks.yml`) confirms those IRIs resolve and that every archived release's
  display config is served ([#140](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/140); see `docs/contribute/versioning/`), and that every example image an archived release names is served, a taken-down one as its placeholder ([#154](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/154)); a failure
  also opens one tracking issue, "Published release IRIs and display configs do not resolve", which the next passing deploy closes.
- **`.github/workflows/compat-diff-comment.yml`** — on PRs touching `src/**.ttl` or `config/compat_exemptions.json` (RES-67), posts a sticky
  comment with each changed module's **prospective next version** (`compat_diff.py --markdown`). Report-only;
  the gate is the warn step above. Each listed change names what changed (for an annotation change, which annotation)
  and links to its line in the PR diff (`diff`) and in `src/<module>.ttl` at the PR's head commit (`file`)
  ([#181](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/181), [#183](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/183));
  the link context comes from `COMPAT_LINK_REPO` / `COMPAT_LINK_SHA` / `COMPAT_LINK_PR` / `COMPAT_LINK_BASE_REPO`, so a local run lists the changes without links. A module with more than 5 changes has its list collapsed behind `<details>` (the module's line, its count and its bump level stay visible; the threshold is the guidance comment's, [#297](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/297)).
- **`.github/workflows/ontology-reasoning.yml`** — on PRs touching `src/**.ttl` (RES-36), runs an OWL 2 DL
  reasoner (**HermiT**) + ROBOT `report` over the whole suite at latest and posts a sticky comment (built by `scripts/qc_comment.py`: the verdict, then **Important checks** (the repository's own, from `validate_ontology.py`, with each module's findings in an expandable Findings column, every name listed, the modules in the order of the suite (`generate_docs.py`'s, deprecated ones last) and the checks that are not modules (public-repo names, the image budget) on lines of their own under the table, [#300](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/300); compared with the base branch, whose findings the workflow computes with the base's own script (`--json`), so the table lists only the modules whose findings the pull request changed (new ones marked, resolved ones listed) and every error, and the unchanged warnings go into a collapsed "Backlog" block; a renamed module is compared with its predecessor, and without base findings every module is listed, [#311](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/311)), then **Minor checks** (ROBOT: a row per rule with a grouped preview, the full rows kept as a run artifact), and the introduction collapsed at the bottom, with no internal tracker IDs). The
  **reasoner is a blocking gate** — a PR that makes the merged suite inconsistent / unsatisfiable / non-DL (the script also validates the OWL 2 DL profile with ROBOT, because the reasoner accepts illegal punning; the standing "undeclared term" violations are left out, [#157](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/157))
  fails the check; ROBOT `report` stays **advisory** (warn-only). It calls `scripts/run_reasoning.sh` — the
  *same* script you run locally (below) — so CI and local match. Imports resolve offline via `src/catalog-v001.xml`.
- **`.github/workflows/reasoning-main.yml`** — on every push to `main` that touches `src/**.ttl`
  ([#104](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/104)), runs the same `scripts/run_reasoning.sh` over
  `main` itself with `ENFORCE=1`. The PR check reasons over a PR merged into the base **as it was at the PR's last
  push**, so two PRs that each pass can still conflict once both are in; this run catches that. A merge cannot be blocked
  after the fact, so a failure is a red run on `main` (and a notification to whoever merged): fix forward in a PR. No
  comment is posted; the result is in the job summary. A failure also opens **one** issue, "Ontology reasoning fails on
  main" (as the ADIRO Bot, so the issue mirror sees it), comments on it while later runs keep failing, and closes it when
  a run passes.
- **`.github/workflows/alert-on-failure.yml`** ([#173](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/173)) — watches
  the docs deploy, the post-deploy checks, the release snapshot (`backup-version.yml`) and the Release PR workflows (the modules' and the checks') from outside, so a failure that
  the workflow itself would not report (a skipped later job, a failed push) is still visible. A failed run on `main` opens
  **one** tracking issue per workflow ("Docs deploy fails on main", "Post-deploy checks fail on main", "Release snapshot
  fails", "Release PR automation fails", "Checks Release PR automation fails"; as the ADIRO Bot) and comments on it while later runs fail. A later passing run closes the deploy and Release PR
  issues; the snapshot issue is closed by hand once every failed tag is published, because one tag's success says nothing
  about another's. A new release or publishing workflow is added to its `workflows:` list. **A workflow dispatched with
  `GITHUB_TOKEN` is invisible to the watcher** (GitHub starts no `workflow_run` workflow for a run created that way), so a
  step that runs `gh workflow run` uses the ADIRO Bot token; `tests/test_workflow_tokens.py` enforces it ([#190](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/190)). **A pull request that fixes the cause of an alert
  issue says `Related #N`, never a closing keyword**: the watcher closes the issue when a later run passes, and a keyword closes it on merge, while the deploy that
  follows may still fail, which hides the failure and opens a duplicate ([#202](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/202)). Each issue carries the `ci-alert`
  label, which the README's "Build status" column counts (`docs/contribute/build-status.md` explains each badge).
- **`.github/workflows/worklog-conflicts.yml`** ([#206](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/206)) — **transitional**:
  a pull request opened before [#430](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/430) and [#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431) adds its worklog entry at the top of `docs/ai/worklog.md` and its
  changelog entry under `[Unreleased]` in `changelogs/<module>.md`, so two open pull requests conflict there once one merges; an entry
  written as a file (below) cannot conflict. **Remove the workflow, `scripts/worklog_conflicts.py` and its tests once no open pull request
  writes the old way** (no open pull request changes `docs/ai/worklog.md` or adds under `[Unreleased]`). Since the worklog is frozen, the bot moves a
  pull request's worklog entry into a file of its own in `docs/ai/worklog/`, named from its heading (`<date>-<issue>-<slug>.md`, the issue from the
  heading or else the branch name), and keeps `main`'s `docs/ai/worklog.md`; an entry with no issue number is left to the author. After
  every push to `main` (once a day too, in case GitHub drops an event, [#296](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/296); and when a pull request is opened or pushed to, through `pull_request_target`, which runs even on a conflicting pull
  request and always runs `main`'s copy of the workflow), the **ADIRO Bot** merges `main` into each open same-repository
  pull request whose **only** conflicting files are the worklog and the module changelogs (`changelogs/*.md`, [#296](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/296)) and whose two sides only *add* lines to them, keeping both changelog entries (the pull
  request's first; not in a changelog where either side adds a version heading, a release cut, or both add the same heading), and pushes the merge commit, which starts the checks again. It pushes only after the validation and the tests pass on
  the merged tree; if one fails, it pushes nothing and says so in a comment on the pull request. So **Tests**, **Validate Ontology** and the
  guidance comment skip its merge commits (`github.actor` is the bot, except on `release/next`, and for **Tests** on `quality/next`), and its verification runs the validator
  with the same `ENFORCE_*` flags as `validate-ontology.yml` (`tests/test_ci_split.py`, [#316](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/316)); the reasoner, a gate the bot does not run,
  still runs. It pushes the merge with the `main`
  commit it verified, even when `main` has moved on since, because the docs deploy commits to `main` about a minute after every merge
  ([#224](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/224)), and accepts that commit only if it is a commit of `main`;
  the next run merges the rest. The run summary says, for each pull request (forks included), what it did or why it did not push; a push that fails for another reason than a moved branch fails the job, with git's error. Any other conflict (the bot then comments on the pull request with the conflicting files and, for the worklog, a generated page and a changelog, what to do with each, and removes the comment when a push to the branch leaves it mergeable; not on `release/next`, [#296](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/296)), a fork pull request
  and a branch that moved during the run are left to the author (the push is leased on the head the run saw). The job that runs the pull request's code
  has no secrets; the job that pushes runs only `main`'s `scripts/worklog_conflicts.py` and pushes only the tree that was verified.
- **`pull_request_target` needs a repository Actions event policy** ([#380](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/380)). Since 2026-12-02 GitHub blocks it by default in public
  repositories: the run ends in `startup_failure` with no job, and `gh run view` blames "a workflow file issue". The policy
  "Allow pull_request_target for the bot workflows (#380)" (Settings → Actions → Policies, active) allows it for `worklog-conflicts.yml`
  and `pr-comments-fork.yml` only, the two workflows that use it. A policy is an allowlist for the files it targets, so it must keep
  every event those files use (`worklog-conflicts.yml` also runs on `push` and `schedule`), and it must never target every workflow.
  Renaming either file or adding a `pull_request_target` workflow means editing the policy; `tests/test_pull_request_target.py` lists the
  files it names.

- **`.github/workflows/quality-assessment.yml`** ([#370](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/370), [#372](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/372)) — assesses every released module with OOPS! (modelling pitfalls, on each module's released file without its imports, and once on the merged suite) and FOOPS! (FAIR checks on each module's `w3id.org/adiro` IRI), both from pinned versions run inside the job (OOPS! built from a commit of its repository, FOOPS! as its released server, checked by SHA-256), through `scripts/quality_assessment.py`. It runs after a release, once a month and by hand, **never on a pull request and never as a gate**: both tools judge what is published, and some findings are deliberate choices. After a release, `backup-version.yml` dispatches it (ADIRO Bot token, `after_release`) once the **last** snapshot of the release is in, that is when `quality_assessment.py pending` finds no release cut merged without its `versions/<module>/<version>/` snapshot ([#455](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/455)); such a run waits for a successful docs deploy of `main` that contains the release (a failed or cancelled deploy, or none within 30 minutes, fails the run: nothing is assessed or merged) and assesses only when the released versions differ from those in `docs/quality/results.json` on `main` and on `quality/next`, so a release is assessed once. A run that still finds a released version with no snapshot **fails** (the snapshot that completes the release starts it again) instead of recording it as "not assessed". It opens or updates ONE pull request (`quality/next`, as the ADIRO Bot) with the results and the generated page `docs/specification/quality-assessment.md`; the branch is rebuilt from `main` on each run, which refuses to push over a commit someone else made on it, so triage goes in a pull request of its own. Its description says what the run changed; each resolved finding shows its triage entry and the merged pull requests that closed the entry's issue (looked up by the workflow with the bot token; a failed lookup leaves them out and never fails the run), with the modules that share a triage key on one row, and the triage entries no finding matches any more are listed for the next triage pull request. When the bot merges a clean result, it re-runs a failed check once (as the bot) before it leaves the pull request to a person with a comment naming the check ([#463](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/463)). Its description lists what the run changed compared with the results on `main` (`compare`: the untriaged findings first, then collapsed blocks of the new, resolved and changed findings, keyed `<tool>:<check>:<module>`, and of the scores and what is newly or no longer assessed). When the run has nothing untriaged and nothing "not assessed" (`merge-decision`), the ADIRO Bot merges that pull request itself, with a merge commit, once its checks pass (the **Tests** check runs on `quality/next` although the bot pushes it; auto-merge is not enabled on the repository, so the job waits up to 30 minutes and merges through the bot's ruleset bypass), pinned to the commit the run generated: it reads that commit's checks and merges with `--match-head-commit`, so a branch that moved is left for review; otherwise the pull request waits for a person and its description says why. Every finding is triaged in `config/quality_triage.json` (`<tool>:<check>:<module>`, `*` for every module) as `fix` (its issue, or the Discussion deciding it while it is open), `intentional` (the design decision) or `not-applicable` (why); while any is untriaged, ONE tracking issue ("Quality assessment has untriaged findings") lists them, and a push of the triage file to `main` re-counts them and closes it when none is left. After editing the triage file, regenerate the page (`uv run python scripts/quality_assessment.py report`); `tests/test_quality_assessment.py` fails otherwise. A tool that cannot run records "not assessed", never a pass.

- **`data-validation/` + `scripts/validate_data.py`** ([#168](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/168)) — SHACL files
  (`<topic>.shacl.ttl`) that check **data** (the individuals a pipeline extracts) against closed-world rules the ontology cannot state
  under the open-world assumption, for example the UC-03 composition rules. They are not ontology modules: no version, no release,
  and nothing in `src/`. `uv run python scripts/validate_data.py DATA.ttl` runs them, in **Apache Jena**'s SHACL validator by default
  (5.6.0, pinned with its SHA-512, downloaded like ROBOT into the git-ignored `.tools/jena/`; needs Java 17+; Apache-2.0, never shipped
  in the checks), or in pyshacl with `--engine pyshacl` ([#421](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/421)): Jena
  checks 1,000 drawings in seconds, pyshacl takes hours. Without a usable engine (no Java, Java older than 17, an incomplete Jena), or
  when Jena reports an error evaluating a shape, the run stops with exit code 3 (1 means violations); it never switches engine. `tests/test_data_validation.py`
  proves each rule accepts a conforming graph and rejects a violating one; the tests run the shapes in pyshacl (`tests/conftest.py`),
  record every graph, and `tests/test_data_validation_engines.py`, run last, requires Jena to give identical results on all of them, so
  every workflow that runs the tests sets up Java 17 (and `tests.yml` caches `.tools/jena`). `scripts/benchmark_data_validation.py`
  times the engines on a synthetic drawing set (opt-in, never in CI). The shapes in `data-validation/release/` run only for a
  public release (`--public-hosts FILE`, an allowlist of public hosts the releaser supplies and the repository never holds): every
  address an ADIRO term records (a file's source, page and storage, an assertion's policy) must be on one of them ([#229](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/229)). The shapes and the
  UC-01 competency queries are released together as **the checks**, with their own SemVer, changelog (`changelogs/checks.md`) and tag
  (`checks-v<semver>`), so a consumer can pin them ([#240](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/240)). A release is
  cut by **the checks' Release PR** (`.github/workflows/checks-release-pr.yml`, [#453](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/453)): after every push to `main`
  the ADIRO Bot rebuilds one PR, `release/checks-next` ("Release cut: checks <semver>"), with `scripts/prepare_release.py checks --version <next>`
  (the entries collected under a dated heading, [#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431)), its description listing
  the pending entries and the merged PRs behind them, or closes it when nothing is pending. The compatibility diff cannot compare shapes and
  queries, so the bump is read from the entries (`checks_bump`): an entry marked **`BREAKING:`** (a query that may answer differently for data that was valid before, a
  shape that rejects data that passed) gives MAJOR, otherwise one under `### Added` MINOR, otherwise PATCH; a `"checks"` key in
  `config/release_overrides.json` raises it or holds it, as for a module. **It is a draft while a module release is pending** (a
  pending module cut or an open `release/next`, a module with pending changes held by a `"hold"` override, or a merged module cut whose
  snapshot has not landed; `backup-version.yml` dispatches the workflow after each module snapshot, since that push is `[skip actions]`),
  and its description says why: a
  release of the checks writes into its `manifest.json` the module versions in `src/` (`testedWithModules`) and the addresses of those
  released files (`moduleFiles`), so it follows the module releases; it becomes ready on the next push to `main` after them, which is why
  the workflow runs on every push. Merging it tags `checks-v<semver>` on the commit of `main` that merged the cut (`cut_commit`, so a later
  retry still tags the reviewed cut) and publishes the Release (notes from the dated section, 90 s after the newest Release,
  [#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275)); `backup-version.yml` exports it with `scripts/export_checks.py` into
  `versions/checks/<semver>/`, and the deploy serves it at `w3id.org/adiro/checks/<semver>/`. Full guide: `docs/contribute/data-validation.md`.

**After any `.ttl` edit, validate immediately:**
`uv run python scripts/validate_ontology.py src/<file>.ttl` (or with no arg to validate all of `src/`).
Never skip it — a missing period or malformed RDF fails parsing and must be caught at once.

### Local ontology reasoning / QC (ROBOT)
The reasoning CI and humans run the **same** script — `scripts/run_reasoning.sh` — so a local run reproduces
CI exactly (handy when an LLM/agent is iterating). It merges `src/*.ttl` at latest, runs HermiT for
**consistency + unsatisfiable-class** detection, then ROBOT `report`. It also reasons over each **reasoning fixture**
(`tests/fixtures/reasoning/*.ttl`: a small data graph that imports every module and records a data pattern a decision relies
on, such as the detection of [#348](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/348) that is an `InferredEntity`
and its promoted class), for consistency and the OWL 2 DL profile; a failure gates like one of the suite, and a change to a fixture
starts the reasoning workflows ([#376](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/376)). ROBOT is fetched automatically to
`.tools/robot.jar` (git-ignored) on first run; outputs land in `.tools/reasoning-out/`.

Prerequisite — a **Java 11+ runtime (JRE or JDK)** on `PATH` (OWL DL reasoners + ROBOT are JVM tools; there is
no pure-Python equivalent for DL consistency/unsat). The data checks need **Java 17+** (Jena 5), and the comparison of their engines in
the tests a JDK, so install the JDK below. Install once, then open a new terminal:
- **Windows (org standard):** `winget install EclipseAdoptium.Temurin.17.JDK`
- **Linux (Debian/Ubuntu):** `sudo apt-get install -y openjdk-17-jdk-headless` — distro-agnostic alternative:
  SDKMAN (`curl -s https://get.sdkman.io | bash` → `sdk install java 17.0.20-tem`)
- **macOS:** `brew install temurin@17`

Run: `bash scripts/run_reasoning.sh` (warn mode, always exits 0). `ENFORCE=1 bash scripts/run_reasoning.sh`
exits non-zero on inconsistency/unsatisfiable classes. Override defaults with `REASONER=` / `ROBOT_VERSION=`
/ `ROBOT_JAR=`.

**Shell:** the script is bash. On **Windows** run it in **Git Bash** (ships with Git for Windows) — **WSL is
not required** (it drives the native Windows `java.exe` fine; MSYS2 and WSL also work). Pure-PowerShell users
who won't use bash can instead run the two underlying `java -jar robot.jar merge … reason …` / `… report …`
commands directly, but Git Bash is simpler.
- **`.github/workflows/pr-guidance.yml`** — on every same-repo PR (opened/edited/pushed), the **ADIRO Bot** posts a
  separate, human-readable sticky comment ([#106](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/106)),
  built by `scripts/pr_guidance.py`: a to-do list for **this PR's own changes**, grouped by issue type ([#144](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/144): each type's advice is said once, and more than 5 items are collapsed; a new check adds one `Kind` in the script) (a touched term with no
  description (a `skos:definition`, or an `rdfs:comment` until its module is split), a label shared with another term, a `.ttl` change with no changelog change (the
  `validate_ontology.py` check below, rendered in plain language), an unused `@prefix`/`owl:imports` the PR
  introduced, a `Closes #N` GitHub did not register), titled "Required improvements", with an OntoCanvas preview link
  per touched module that declares classes listed beneath it. **The comment exists only while something needs fixing**
  (it is removed when nothing does, so the preview links go with it: the PR description still carries them). It never
  lists the standing backlog. It also carries **suggestions** (an example image for each class the PR adds without one,
  [#145](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/145), under "Suggestions", never a requirement) and, at the very top, **cautions**:
  rare, serious findings rendered as a red `[!CAUTION]` alert (the first one is removing or renaming the `exampleImage`
  property), a registry in `scripts/pr_guidance.py` like the issue types; a caution or a suggestion alone is enough for
  the comment to exist. All three PR comments (version impact, QC, guidance) are posted as the
  ADIRO Bot through `.github/actions/sticky-comment` (a report over GitHub's 65,536-character limit is cut at a line, with the full report in the run summary, [#296](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/296)); a same-repo PR is handled by each workflow itself; a **fork PR** (no access to the app secrets) is handled by
  `.github/workflows/pr-comments-fork.yml` (`pull_request_target`), which posts the version-impact and guidance
  comments from **base-branch code only**, reading the fork's `src/` and `changelogs/` as data (never run
  anything from the fork there). The QC report for a fork PR is in the `reason` job's summary; the reasoner still gates.
- **`.github/workflows/sync-issues-to-youtrack.yml`** — one-way mirror of GitHub issue events → YouTrack
  **RES** project via `scripts/sync_issue_to_youtrack.py` (inbox model; YouTrack is never pushed back).
- **`.github/workflows/backfill-issues-to-youtrack.yml`** — manual one-shot backfill (`dry_run` defaults
  true), idempotent via a youtrack-id marker comment (`scripts/backfill_issues_to_youtrack.py`).
- **No secrets in this repo:** YouTrack sync reads `secrets.YOUTRACK_URL` / `secrets.YOUTRACK_TOKEN` plus
  `vars.*` from repo settings.

## Versioning
**Per-module SemVer** — each `src/*.ttl` is versioned independently via its own `owl:versionIRI` +
`owl:versionInfo` (currently `adiro_provenance` 4.0.0; `adiro_geometry` 3.1.4; `adiro_drawing_metadata` 11.0.0; `adiro_drawing_symbology` 7.0.2; `adiro_discipline_core` 5.0.4; `adiro_facade_discipline` 6.0.0). The full scheme — IRI
strategy, bump rules (compatibility-diff spec), imports policy, deprecation, the tag-driven release flow, and
changelogs — is in **`docs/contribute/versioning/`**; rationale in KB
[DATA-A-10](https://bhmlrnd.youtrack.cloud/articles/DATA-A-10); plan/decisions in
[RES-27](https://bhmlrnd.youtrack.cloud/issue/RES-27).
- **Release PR (`.github/workflows/release-pr.yml`, [#99](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/99)):**
  after every push to `main` it rebuilds one PR, `release/next` ("Release cut: …"), holding the release cut for
  everything unreleased — bumps from `scripts/compat_diff.py`, `owl:versionInfo`/`owl:versionIRI`, changelog
  moves (each module's entry files in `changelogs/unreleased/<module>/` and its `[Unreleased]` entries, collected under the new
  version's heading, the files deleted, [#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431)), the `CHANGELOG.md` rollup, the README release-badge links, the `owl:priorVersion` lines naming every earlier version and the versions line below, all done by `scripts/prepare_release.py`. Its description also lists, per module, the merged PRs behind the release (since the module's last tagged release), rebuilt on every push to `main` ([#132](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/132)). **An
  open Release PR means a release is pending**; merging it releases (the workflow then tags each module and
  publishes its GitHub Release, which starts `backup-version.yml`; each Release waits until 90 s after the newest one, a module's or the checks' (`RELEASE_SPACING_SECONDS`, `scripts/release_spacing.py`; the publishing jobs of `release-pr.yml` and `checks-release-pr.yml` share the concurrency group `release-publish`), because Zenodo loses some Releases published together, [#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275)). It is a draft while a pending module has no
  changelog entry (no entry file, and an empty `[Unreleased]`). It runs as the **ADIRO Bot** GitHub App (secrets `ADIRO_BOT_APP_ID` /
  `ADIRO_BOT_PRIVATE_KEY`), not `GITHUB_TOKEN`, so it gets the normal PR checks. Do not hand-edit the
  branch (it is regenerated); do not bump versions by hand except in a manual cut. To raise a module's bump or
  leave it out of the next release, set `"minor"`/`"major"`/`"patch"` or `"hold"` for it in
  `config/release_overrides.json` on `main` (a bump override is consumed by the cut; see `release-process.md`). An override
  never lowers a bump; to count one specific change of one term lower (a change the maintainers know cannot affect any consumer,
  such as removing a deprecated typo nobody used), add an entry with its reason and issue to `config/compat_exemptions.json`, which
  `compat_diff.py` applies and shows in every report, and whose entries stay through the release cut: the snapshot job removes those whose change is released in the commit of the module's new snapshot, and keeps the others ([#498](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/498), [#503](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/503)).
  The checks have a Release PR of their own, `release/checks-next` (`checks-release-pr.yml`, [#453](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/453),
  under "Data validation" above), a draft while this one is open; **Tests**, **Validate Ontology**, the guidance comment and the worklog bot
  treat both branches as the bot's own Release PRs.
- **A renamed module continues the old one's history** ([#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171)).
  `config/module_renames.json` (read by `scripts/module_renames.py`) maps each new module to the one it replaces. The compatibility
  diff, the release cut, the `owl:priorVersion` checks, the release notes, the version dropdown, the docs order and the badges follow
  it: the new module enters `src/` at the old module's last released version and is released at that + 1 MAJOR (one `MODULE_RENAMED`
  change, its terms compared under the new names), its `owl:priorVersion` lines name the old module's releases by their own IRIs, and
  the old module, released once more as deprecated, is `MODULE_RETIRED` when it leaves `src/`. Full rules:
  `docs/contribute/versioning/index.md` ("Renaming a module").
- **Releases are per-module:** tag `<module>-v<semver>` (e.g. `adiro_drawing_symbology-v5.1.0`) →
  `.github/workflows/backup-version.yml` snapshots that module to `versions/<module>/<semver>/` (the `.ttl` and its
  `<module>.display.json` at the tag, via `scripts/archive_display_config.py`,
  [#140](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/140)), then
  **dispatches** `generate-deploy-docs.yml` (a push made with `GITHUB_TOKEN` does not trigger other workflows),
  which serves it at `…/ADIRO/<module>/<semver>/<module>.ttl` (alongside the latest `…/ADIRO/<module>.ttl`).
  The dispatch is **unconditional** — it also runs when the snapshot already exists, so re-running the job for a
  tag (`gh workflow run backup-version.yml -f tag=<module>-v<semver>`) repairs a release whose deploy was missed;
  the cost is one extra docs build, and the deploy publishes `main`, not the tagged commit.
- **A suite release archives the repository on Zenodo** ([#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275)).
  Zenodo's GitHub integration archives the whole repository at each published GitHub Release, under one concept DOI for the
  repository (`CITATION.cff` holds its metadata and names no module or version, so renames and releases leave it correct).
  A release that exists only to archive the repository is tagged `suite-<date>` (not `<module>-v<semver>`) and is skipped by
  `backup-version.yml`, which snapshots modules; a module release is archived by the same integration as a version of the same DOI.
- **Changelogs:** per-module `changelogs/<module>.md` (source of truth; its released sections are written by the release cut) + a top-level
  `CHANGELOG.md` rollup. **An unreleased entry is a file of its own** ([#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431)): `changelogs/unreleased/<module>/<issue>-<slug>.md`
  (`changelogs/unreleased/checks/…` for the checks), holding the entry under its section heading (`### Added`, `### Changed`, `### Deprecated`,
  `### Removed`, `### Fixed` or `### Security`; one file may hold several), exactly as it will read in the changelog. A pull request never edits
  `changelogs/<module>.md`, so two never conflict there. The cut (`scripts/changelog_entries.py`, through `prepare_release.py`) folds the files
  into `[Unreleased]`, next to entries written there before #431 (still read), grouped by section in that order, the `[Unreleased]` ones first and
  then the files by issue number; `docs/contribute/versioning/` ("Writing a changelog entry") has the form. Bump `owl:versionInfo` / `owl:versionIRI` **only at a release cut**, not per edit.
- **CI enforces per-module version consistency** (`scripts/validate_ontology.py`, [RES-66](https://bhmlrnd.youtrack.cloud/issue/RES-66)).
- **TBox `.ttl` edits:** the scheme is agreed ([RES-27](https://bhmlrnd.youtrack.cloud/issue/RES-27)) and the repo now has the Phase-0 docs + version-consistency
  CI, so **additive TBox edits may resume** — record them in a changelog entry file of the module; the next
  release cut performs the bump. *(Supersedes the earlier "hold pending ratification".)*

## Ontology authoring conventions
- **A module's prefix is "ad" and its role** ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281), [#289](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/289)): `adprov:` (`adiro_provenance`), `adgeom:` (`adiro_geometry`), `admeta:` (`adiro_drawing_metadata`), and `adsym:`, `adcore:` and `adfacade:` for the three modules being renamed. A prefix is only a label, so changing one changes no IRI; "ad" marks a name as ADIRO's in a query that mixes vocabularies, and `dcore:` would read as Dublin Core. A module declares in its Turtle only the prefixes it uses.
- **A module's header carries what catalogues read** ([#284](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/284)): `dcterms:title`, an `rdfs:comment` introduction and the same text as `dcterms:description`, `vann:preferredNamespacePrefix` (its prefix) and `vann:preferredNamespaceUri` (its namespace), `dcterms:issued` and `dcterms:created` (its first release under its name; FOOPS! reads only the second as a creation date) and `dcterms:modified` (its latest release, which the release cut, `scripts/prepare_release.py`, sets), and the metadata the FAIR checks read ([#408](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/408)): a `dcterms:bibliographicCitation` naming the authors of `CITATION.cff`, the module and the DOI, `bibo:doi` (the repository's Zenodo concept DOI) and `bibo:status`, and the detailed metadata ([#458](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/458)): `foaf:logo` (the site's logo, `w3id.org/adiro/img/favicon.png`), `dcterms:source` (the repository), `dcterms:contributor` (each author of `CITATION.cff` by their ORCID IRI, the same list as that file) and the compatibility with the previous release, which the release cut writes beside `owl:priorVersion` (`owl:backwardCompatibleWith` the previous version IRI after a MINOR or PATCH release, `owl:incompatibleWith` it after a MAJOR one, a renamed module's first release included, against its predecessor's last release; `prepare_release.py priors` rewrites it too). `tests/test_module_headers.py` checks them.
- **Three rules that keep OOPS! pitfalls out** ([#493](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/493); `docs/contribute/index.md`, "Authoring rules"). (a) A deprecated term sits *under* its
  replacement (`rdfs:subClassOf` / `rdfs:subPropertyOf`, with `dcterms:isReplacedBy`), never `owl:equivalentClass` /
  `owl:equivalentProperty`: OOPS! reads that equivalence as P31 / P27, both CRITICAL (`tests/test_deprecated_replacement_links.py`).
  (b) A class named by one common word that WordNet relates to another class's name (Fin and Louvre, Board and Table) gets a
  qualified label ("Facade Fin"), with the short name as `skos:altLabel`: P30 compares the English labels through WordNet
  synonyms. Tag new labels `@en`, since a tool that reads English labels skips an untagged one and falls back to the local name
  (not testable without WordNet; check new class names by eye). (c) Every class an axiom uses (a superclass, a domain or range,
  the type of an individual), external ones included, is declared in the suite, an external one with a local typing stub:
  a class used but not declared is P34 (`tests/test_classes_declared.py`).
- **Say "drawing", not "sheet".** In prose, in a definition, in a competency question and in a PR or an issue, the thing
  ADIRO describes is a *drawing*. "Sheet" means only the paper format (an A1 sheet, a sheet of paper). The existing class
  `DrawingSheet` and the names built on it (`denotesDrawingSheet`, `assertsMetadataFor` with range `DrawingSheet`) keep their
  names, which are IRIs, and are written in code font when cited; do not coin a new term with "sheet" in it for a drawing.
- **`rdfs:label` is the human-readable name.** Give every class a clear label that **contains** the class's
  PascalCase local name split into words (Title Case) — `:UnitisedCurtainWall` → `"Unitised Curtain Wall"` —
  but the label *is* a human name, so it may **expand acronyms** (`:DGU` → `"Double Glazing Unit"`) or add a
  qualifier; keep the short form as `skos:altLabel` (`:DGU skos:altLabel "DGU"`). Object/data **properties**
  keep their lowerCamelCase name as the label.
- **Exactly one `rdfs:label` per term, in English.** ROBOT `report` raises **`multiple_labels` as an
  ERROR** for any term with more than one, so multilingual naming goes in `skos:altLabel`, not in a second
  `rdfs:label`. German and abbreviated drawing captions therefore live in `skos:altLabel` — which is also
  where extraction tooling looks for them.
- **Keep labels unique across classes** — but note this is a **docs-quality convention, *not* an RDF/OWL
  requirement** (RDF is fine with duplicate labels; the IRI is the identifier). We enforce it because the
  published docs (pyLODE / ttl2md) and label-based search display `rdfs:label`, so duplicates confuse a human
  reader — and because for `owl:oneOf` **enumeration values** the `rdfs:label` *is* the option a
  person picks in the annotation tool. Enforced by ROBOT `report` `duplicate_label` ([RES-36](https://bhmlrnd.youtrack.cloud/issue/RES-36)),
  as a **warning** (exceptions allowed; a deprecated term and the term that replaces it share their label on purpose, and the guidance bot and the QC comment do not list that pair, linked by `dcterms:isReplacedBy` or as a sub-class or sub-property of it, even when both are deprecated, [#290](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/290), [#493](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/493)). Legacy-label conformance is tracked in
  [RES-92](https://bhmlrnd.youtrack.cloud/issue/RES-92).
- **Annotation label text comes from the IRI, not `rdfs:label`.** The downstream annotation pipeline builds each
  *class* label from the class **IRI local name** (fragment after `#`), normalised by its own rules; it does **not**
  read the class's `rdfs:label`. `rdfs:label` reaches the annotation tool only for `owl:oneOf` enumeration values
  (the options a person picks). So class identity there is guaranteed by the (unique) IRI — `rdfs:label` uniqueness
  is for humans and docs, not for the tool.
- **Example images** ([#145](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/145)). `exampleImage` (a sub-property of `foaf:depiction`: FOAF is never imported and `foaf:depiction` stays an annotation
  property, which `validate_ontology.py` enforces, [#157](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/157)) links a class
  or relationship to an image, as the full `https` IRI of a file in `assets/<module>/exampleImage/<LocalName>_NN.<ext>`
  (published at `https://w3id.org/adiro/<module>/exampleImage/…`; `NN` is a two-digit number, always present). The image is
  cleared for publication, shows nothing private, carries no embedded metadata, and is small (250 KB advised, 500 KB hard)
  and cropped to the part it shows. A renamed term's images are renamed and listed in `renames.json`, a removed term's images stay
  (an archived release names them), and a takedown goes in `takedowns.txt` (`<path> <reason> after=<x.y.z>`; the site serves the
  placeholder `removed/after-v<x.y.z>.png` there, [#154](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/154)). The images are committed once, in `assets/`; the docs
  build stages a git-ignored copy into `docs/<module>/exampleImage/`. The images of every module are synthetic,
  drawn by `scripts/synthetic_example_images.py` ([#149](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/149), [#152](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/152));
  never publish a drawing from a real project unless its owner has cleared it for publication under CC BY 4.0 (the licence of
  the images, `LICENSING.md`) and every name, logo and seal is removed. `scripts/example_images.py` holds the checks that
  `validate_ontology.py` reports (advisory for the older values, blocking for the limits on files; `ENFORCE_EXAMPLE_IMAGES=1`
  makes all of it blocking; the check that every address an archived release names is still served is blocking, via
  `ENFORCE_ARCHIVED_IMAGES=1` in `validate-ontology.yml`, since the first release cycle after [#154](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/154)
  passed without a finding, [#156](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/156)) and the staging. The full guidance is the published page
  `docs/contribute/example-images.md`; write the "Example images" statement (source and rights, what was obscured) in the
  PR description when you add one.

## Contributor workflow
For anyone changing an ontology, agent or person. The sections below give the detail; this is the order of work.

1. **Edit `src/<module>.ttl`** and validate it straight away (`uv run python scripts/validate_ontology.py`).
2. **Record the change** as a changelog entry file, `changelogs/unreleased/<module>/<issue>-<slug>.md`, in the same PR
   (see "Changelogs" under Versioning; never edit `changelogs/<module>.md`). That entry becomes the release notes, so write it
   for a reader of the release.
3. **Give every new or edited term a `skos:definition`**, in your own words, and keep `rdfs:comment` for commentary (see "Every ADIRO term needs a `skos:definition`"). A definition keeps an inline example only when it names kinds of the term or the form of a value; other examples go in `rdfs:comment` ([#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339)).
4. **Regenerate the docs and bring the hand-written specification into line**, as the "Keep in sync" rules say.
5. **Open the PR** following "Pull-request description", then **read the ADIRO Bot's comments and act on them**. "Required
   improvements" lists what to fix in this PR's own changes (a missing definition, a missing changelog change, a
   `Closes #N` that did not register) and disappears when nothing is left; the version-impact and QC comments report
   what the change does. Do not copy those comments into the description.
6. **Leave releasing to the Release PR by default.** Do not edit the `release/next` branch (it is regenerated), and do not
   bump `owl:versionInfo` / `owl:versionIRI`, write `owl:priorVersion` lines, move changelog entries under a version heading or edit
   `config/release_overrides.json`, unless there is a good reason that follows clearly from the change you are making. In
   that case, state the reason explicitly in the PR description and explain why the default does not fit. An override is
   rarely needed; `docs/contribute/versioning/release-process.md` ("When to use an override") lists the few cases.
7. **Merge with a merge commit, never a squash or a rebase.** `gh pr merge <N> --merge`. Squashing discards the
   branch's commits and their structure, and a squash or a rebase gives them new hashes, so a commit quoted in a
   review or an issue stops existing on `main`. A merge commit keeps the commits as written and records the PR as one
   marker in `git log --first-parent`. The same holds for the Release PR, whose single commit is kept as the bot built
   it. The repository settings allow only merge commits, so a squash or a rebase is not offered.

## Keep in sync (mandatory)
- **Worklog.** Record any non-trivial change you make as **a file of its own in `docs/ai/worklog/`**, named
  `YYYY-MM-DD-<issue>-<slug>.md` (lower case, e.g. `2026-12-12-430-entry-files.md`, so the names sort by date;
  [#430](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/430)) — what changed, how it was verified (including gates you could *not* run), decisions deferred or
  rejected, and the next step. It is the handover record between sessions; `git log` does not carry intent or open threads.
  Excluded from the built site (`exclude_docs`). A pull request adds its own file and never edits another's, so two pull
  requests never conflict on the worklog. **`docs/ai/worklog.md` is the frozen archive** of the entries written until then:
  never add to it. `tests/test_worklog.py` fails when it changes (and says which file to move an added entry to) or when a
  file in `docs/ai/worklog/` is misnamed.
- **Ontology ↔ docs (generated pages).** Docs under `docs/` come in two kinds, maintained differently:
  **generated** pages, which you regenerate and never hand-edit (this rule), and **hand-written**
  specification pages, which you edit deliberately (next rule). Confusing the two is how a `.ttl` change
  ends up with perfectly regenerated reference pages and a stale ORSD.
  The published docs are generated from `src/*.ttl` by `scripts/generate_docs.py`, which
  (re)creates, per module, the **per-ontology reference page `docs/ontologies/<module>.md`** (the one humans
  read) plus the pyLODE HTML, the copied `.ttl`/`.display.json`, and the `docs/ontologies/index.md` +
  `docs/index.md` landing pages. Whenever a `.ttl` changes — and **especially when you add a new `src/*.ttl`
  module, which MUST get its own `docs/ontologies/<module>.md`** (and an entry in the ontologies index +
  dependency diagram, **and a latest-release badge in `README.md`** — `tests/test_readme_badges.py` fails without
  it; every step a new module needs, and what fails without each, is in `docs/contribute/adding-ontologies.md`, which `tests/test_adding_a_module_guide.py` keeps complete, [#304](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/304)) — regenerate in the same change: `uv run python scripts/generate_docs.py`, and let
  `generate-deploy-docs.yml` publish. Do **not** hand-edit any generated page under `docs/` (including
  `docs/ontologies/`) — they are overwritten on the next run; change the `.ttl` (or the generator) instead.
- **A closed-world rule needs a shape.** A competency question or requirement that the ontology cannot enforce (a required field, a
  cardinality over detections) is written as a shape in `data-validation/`, with a conforming and a violating test graph, not as an
  OWL cardinality axiom ([#84](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/84)).
- **Ontology ↔ specification (hand-written docs).** The rule above covers *generated* pages. The
  **hand-written** specification does not regenerate and is the one people forget: `docs/specification/ORSD_*.md`,
  the per-use-case ORSDs under `docs/specification/use-cases/UC-*/`, and the design notes (`docs/specification/design-decisions/*.md` and `UC-*/design-notes/*.md`). When a
  `.ttl` change alters what the suite can represent, bring them into line **in the same PR**:
  - **Does a use-case ORSD now describe only part of the picture?** A new mechanism sitting alongside an
    existing one must be recorded where the existing one is documented, or a reader will not know it exists.
  - **Does a published statement now contradict the code?** Amend it in place with a dated note saying what
    changed and why — never leave a page asserting the opposite of what ships. Worked examples:
    `titleblock-vocabulary-review.md` Decision 5 and UC-03 Design Decision 1, both amended in PR #76.
  - **Which competency question does the change serve?** Name it. If none does, say so explicitly rather than
    silently adding untraceable terms — see `titleblock-vocabulary-review.md` §2.4.
  - **Do the module-hierarchy diagrams still hold?** UC-01 §7 and UC-03 §7 each embed one.
  - **Version the document you edited.** The specification documents are versioned in their own text, and a
    change that is not versioned is invisible to anyone reading the published site (`tests/test_docs_navigation.py`
    checks, on the pull request, that the navigation names existing files, that the ORSD and each use case state one
    version everywhere they state it, that every reference to the ORSD file is current and that relative links reach a
    file, [#295](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/295)):
      - **ORSD** — bump the semantic version and **rename the file to match** (`ORSD_v<major>.<minor>.md`;
        the version is part of the filename, and renaming on a bump is the established convention). Update the
        `# …  — vX.Y` heading and the `**Version:**` line, add an entry to its **Version history** section
        saying what changed and why, and fix every reference to the old filename —
        `scripts/generate_docs.py` (it writes the landing-page link), `README.md`, and any doc that links it (`docs/specification/.pages` names the ORSD by the pattern `ORSD_*.md`, so a rename needs no edit there, [#296](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/296)).
      - **Use-case ORSDs** (`UC-*/UC-*.md`) — **never number the version in a pull request**
        ([#391](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/391)). Write the history entry, listing the
        changes and stating whether the revision is MAJOR or MINOR, to a file of its own next to the document:
        `docs/specification/use-cases/UC-NN/unreleased/<name>.md` (the body of the entry, no `###` heading; name it
        after the issue or branch, e.g. `352-inconclusive.md`). It may say `{previous}` and `{version}`, e.g.
        "Changes from v{previous}, made when …". Mark the passages you changed `*(Amended in [Unreleased](#9-version-history).)*`
        (the anchor of that document's history section); in a design note of the use case, link the marker to the
        document's history, `[Unreleased](../UC-NN-….md#9-version-history)` or `[UC-NN Unreleased](…)`, and it is numbered
        with the document. Leave the `**Version:**` line, the existing history entries and
        the use case's cells in `docs/specification/use-cases/README.md` alone: after the merge, the deploy
        (`scripts/use_case_versions.py number`, in `generate-deploy-docs.yml`) gives the next version, moves the entry into
        the history, turns the `Unreleased` markers into it and sets the header and both README cells. Two open pull
        requests then never claim the same version, and never conflict on it. The **Tests** check
        (`use_case_versions.py check`) fails a pull request that changes a use case's version itself, and one that adds an
        `Unreleased` marker (in the document or a design note) to a use case with no `unreleased/` entry, which the deploy
        would never number. A **new** use case states its own first version as before.
      - MAJOR when an entity, attribute, relation or competency question is added, removed, renamed or
        re-scoped; MINOR for clarifications, design notes, corrections and new open issues.
      - **Keep the amendment story OUT of the body.** The body of a specification page must stay readable as
        a statement of what is true *now*. Where a passage changed, leave a **short marker only** —
        `*(Amended in [v0.3](#10-version-history).)*` or `*(Added in [v0.4](#9-version-history).)*`, and in a
        use case `[Unreleased](#9-version-history)` until the deploy numbers it — and put the full explanation (what it
        said before, what changed, why) in that version's entry in the version history (in a use case, its
        `unreleased/` entry). Never inline a dated paragraph, a "superseded" essay or a quoted previous wording into the
        body. For a page with no version history (e.g. `docs/specification/design-decisions/`), the marker links to the
        document that supersedes it instead. Rewrite the surrounding prose so it reads as current fact, not as
        a diff: "a second parallel path exists", not "PR #NN adds a second path".
      - **Mind the Markdown when you add a marker.** A blockquote or admonition indented inside a numbered
        list item breaks Material for MkDocs rendering — it swallows the rest of the list into one quote. Keep
        an in-list marker to inline italics on the same line, and **check the built page**, not just that
        `mkdocs build --strict` exits 0: strict mode validates links, not layout. `uv run mkdocs serve` and
        look at it.
  - **Re-read the whole page you are editing, not just the passage you came for.** A change that lands in
    one section routinely invalidates another on the same page: an open-issues table listing something that is
    now decided, a "(unchanged)" diagram that changed, a status or version column that moved, a rollup table
    whose other rows went stale. Before committing an edit to any page, check every list, table and status
    marker on it and fix what no longer holds. Two found this way in PR #76: UC-03's open-issues table still
    listed the inverse-property convention as pending months after it was decided, and the root `CHANGELOG.md`
    rollup showed `1.0.0` for three modules whose `.ttl` had said `2.0.0` since the w3id migration.
  - **Write in ADIRO's own voice — authored, present-tense, current state.** Published docs state what ADIRO
    *is* and *does*; they are not an agent's analysis of it. Write a settled choice as fact ("ADIRO uses X"),
    not as advice ("we recommend X"): no "recommendation" / "implementation ideas" / "what not to do" framing,
    no first-person ("I", "let me"), no meta-commentary about the writing process, and no stale "proposed"/"idea"
    wording once the thing has shipped. Genuinely open items go in a short neutral "Open points" list or an
    issue. Dated surveys/reviews may keep review framing but must be marked as such. (Full guidance: the `deploy`
    skill, "Documentation voice".)
  - **Link every issue and article you mention.** A bare `#21` or `RES-46` is dead text on the published site
    and in anything copied out of it. Write GitHub issues as
    `[#21](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/21)` and YouTrack items as
    `[RES-46](https://bhmlrnd.youtrack.cloud/issue/RES-46)` (articles: `/articles/<ID>`). This holds
    everywhere — use-case ORSDs, the ORSD, design decisions, changelogs and the worklog. If you are not
    certain an ID is correct, look it up before linking rather than constructing a URL from memory.
  - **An issue reference is a claim about current state — verify it.** When a page says an issue is open,
    tracked or pending, check the issue before leaving the sentence in place; decisions are often recorded in
    a comment rather than by closing the issue.
  - **Do not add terms no in-scope use case needs.** A public `w3id.org` IRI is hard to withdraw; an issue is
    cheap. PR #76 minted and then withdrew `admeta:depicts` for exactly this reason.
- **Adding a quality check? It must surface in the PR comment.** A check whose output only reaches a CI job
  log is a check nobody reads — we already had 130 undescribed terms sitting invisibly in one while a
  different job's comment showed 23 rows of something else. There is **one** sticky comment for ontology QC,
  posted by `ontology-reasoning.yml`, and it carries both the ROBOT/HermiT results and the repo-specific
  checks. (The ADIRO Bot's `pr-guidance.yml` comment is a deliberate, separate exception: it is the plain-language
  to-do list for a PR's own changes, not a second QC report.)
  - **Put the check in `scripts/validate_ontology.py`**, appending to that file's `errors` (blocking) or
    `warnings` (advisory) list. Nothing else is needed: `--markdown` renders whatever the script reports, the
    workflow embeds it, and the new check appears in the comment automatically. Do not add a second script,
    a second workflow or a second comment.
  - **Blocking or advisory?** Advisory while a backlog is being cleared, gated behind an env var that flips it
    to blocking (`ENFORCE_DESCRIPTIONS=1` is the worked example). A check that fails on day one for
    pre-existing reasons gets disabled, not fixed.
  - **Do not add a rule to `config/robot_report_profile.txt`** for something ADIRO-specific. That profile
    selects from ROBOT's OBO-oriented built-ins; our own rules belong in our own script, where they can be
    namespace-aware and can exempt external stubs. The profile format is strict TSV and rejects comment
    lines, so it cannot even explain itself.
  - **`missing_superclass` is deliberately absent from that profile.** It is an OBO convention (every class sits under
    one upper-ontology root) that does not apply here: ADIRO's modules have root classes by design, and the external
    classes declared as local stubs (PROV, GeoSPARQL) are not ours to classify. It only produced a standing list of root
    classes nobody acts on. **Do not assert `rdfs:subClassOf owl:Thing` to silence it**: `owl:Thing` is implicit for every
    class, and the compatibility diff reads an added superclass as a change (a potentially breaking, MAJOR one).
  - **`missing_obsolete_label` is deliberately absent too** ([#299](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/299)).
    It is an OBO convention (a deprecated term's label starts with "obsolete") that ADIRO's deprecation policy does not
    follow: a deprecated term keeps its released label, beside `owl:deprecated` and `dcterms:isReplacedBy`. For the same
    reason `scripts/qc_comment.py` leaves out of the QC comment, and counts in its "About these checks" note, the
    findings that only record a deprecation: a stub's own axioms, its restrictions included (`deprecated_class_reference`,
    `deprecated_property_reference`, which also covers a deprecated property under another deprecated property), an
    equivalence to its replacement (`equivalent_pair`) and their shared label (`duplicate_label`). A live term that refers
    to a deprecated class is still shown. A deprecated term of a live module is a sub-class or sub-property of its
    replacement, never an equivalent: OOPS! reads that equivalence as a critical pitfall ([#493](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/493);
    `tests/test_deprecated_replacement_links.py`).
- **Every ADIRO term needs a `skos:definition`.** A term's **definition** (what it is, one to three sentences, in your
  own words, `@en`) is a `skos:definition`, and **`rdfs:comment` is the commentary**: rationale, examples, the standard a
  term corresponds to and how it differs, links to issues ([#273](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/273), decided in
  [Discussion #265](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/265)). A definition keeps an inline example only
  when it names kinds of the term itself or the form of a value and is complete without it; any other example (an instance of a
  related thing, a typical use or place) goes in `rdfs:comment` as a sentence of its own ([#339](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/339), decided in
  [Discussion #337](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/337); the two tests for borderline cases are on the
  `usage-of-annotation-properties.md` design-decision page). The modules are split one at a time:
  until a module is, a term whose definition is still an `rdfs:comment` counts as described, and the validator lists it
  as "not yet split" (`ENFORCE_DEFINITIONS=1` makes that blocking). The definition is deliberately
  **not** the OBO `IAO:0000115` that ROBOT's `missing_definition` rule looks for, which is why that rule is
  **absent** from `config/robot_report_profile.txt` (a profile lists the checks that run; omitting one
  disables it, and the file format accepts no comments to say so). Reasons in
  `docs/specification/design-decisions/usage-of-annotation-properties.md`. `scripts/validate_ontology.py` reports
  ADIRO-namespace terms that lack a description (external stubs exempt — their definitions live at the source; so are
  the terms of a deprecated module, and a deprecated stub is not asked to split its "Deprecated: use …" comment,
  [#298](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/298)). It is
  advisory while the backlog in [#87](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/87) is
  cleared; `ENFORCE_DESCRIPTIONS=1` makes it blocking, `LIST_UNDESCRIBED=1` lists every term.
- **Versioning.** Record any change to a module's semantics in a changelog entry file,
  `changelogs/unreleased/<module>/<issue>-<slug>.md`; bump its `owl:versionIRI` / `owl:versionInfo` **only at a release cut** (tag
  `<module>-v<semver>`), per `docs/contribute/versioning/`.
- **Downstream label consumers (annotation tooling).** The metadata module defines the `isComputerVisionLabel` and
  `isComputerVisionOptionalLabel` annotations (they replace `labellableRoot` and an earlier tool-named property,
  [#141](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/141)), and domain modules mark labellable classes with
  them, so the ontology **drives the labels of the
  annotation tooling**. The label *text* is the class **IRI local name**, **not** `rdfs:label`; `rdfs:label` reaches
  the tool only for `owl:oneOf` enumeration values (see "Ontology authoring conventions" above). Changes to labellable
  classes or to that annotation's usage affect those consumers: say in the changelog entry that downstream consumers may
  need adjustments, without naming a consumer, its configuration or the display names it uses. The two annotations are independent presentation hints for computer-vision annotation tooling and are named
  for that application; a class may be an optional label without being `isComputerVisionLabel`. A different application
  gets its own pair.
- **Do not name internal tools in this public repository.** Describe the behaviour generically ("the downstream
  annotation tooling") and keep the product name out of prose, term names and definitions. `validate_ontology.py`
  fails on a match in the hand-written files, so a name does not creep back in ([#89](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/89)).
- **This file ↔ CI.** If you change CI, docs generation, or versioning, update the relevant section here in
  the same PR. CI wins on conflicts.

## Team workflow
**Documentation lives on GitHub.** As of 2026-08-11, **GitHub is the source of truth for everything
ADIRO-related** — design notes and research write-ups are maintained as **GitHub Discussions**, and repo docs
under `docs/`. The former YouTrack KB articles for the title-block work (`RES-A-9`, `RES-A-21`, `RES-A-22`,
`RES-A-23`) are **frozen**, each carrying a pointer to its Discussion; do not edit or cite them. YouTrack
remains the **issue tracker** (and the KB for material that must stay internal — e.g. anything carrying client,
project or security-classification detail, which must not be published to this public repo).

**Licensing** ([#276](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/276)). The ontologies and what is published with them (the documentation, the data checks, the migration mapping, the example images, the display configurations) are CC BY 4.0 (`LICENSES/CC-BY-4.0.txt`); the code (`scripts/`, `ttl2md/`, `tests/`, `.github/`) is GPL-3.0 (`LICENSE`). `LICENSING.md` holds the map; each module's `dcterms:license` follows it, `CITATION.cff` names CC BY 4.0 alone (Zenodo reads that file at
  each release and fails on a list of licences, so the code's GPL-3.0 is stated in `LICENSING.md` only), and `tests/test_licensing.py` keeps them in step. Every earlier release of a module is also licensed CC BY 4.0, in addition to the GPL-3.0 it states ([#333](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/333));
  its file is not edited (a version's address serves what was released), `LICENSING.md` states the grant, and every
  GitHub release says so (`scripts/release_notes.py`). A new module declares CC BY 4.0.

**Publishing standards content.** ISO / DIN / IEC / ASME documents are licensed. Published pages may cite clause
numbers and reproduce **field names and obligation status** where that is the minimum needed to record how ADIRO
maps to a standard, under an explicit licensing notice — but **never** normative text, definitions, figures,
dimensions or layouts. `rdfs:comment` in the TTL still paraphrases and cites; it does not quote.

### Look before you write

Before you start a task, when you pick up an existing issue, and before you create an issue or a Discussion, search
the repository's **issues (open and closed), pull requests and Discussions** for the same topic, and read the threads
you find, comments included. ADIRO's decisions are often recorded in a comment and not by closing the issue, and
design notes and research live in Discussions. The point is to avoid duplicating work and to reuse a conclusion
already reached:

- An open issue or Discussion on the same thing: work on it or comment there; do not open another.
- A closed one with a decision: follow it and cite it. Disagree on that thread, with a reason; do not silently build
  the opposite.
- A related one: link it (`Related: #N`) and reuse what it settled.
- Nothing found: say so, and say what you searched for.

Tell the person you work with what you found, as a short list of `#N` and one line each. Claude Code: the
`check-existing-work` skill (`.claude/skills/check-existing-work/`) holds the search commands.

### Brainstorm in a Discussion, decide in an issue

An open question with several possible answers (what to model, where it belongs, which option to take) starts as a
**GitHub Discussion** in the **Ideas** category, titled `Brainstorm: …`: the motivation, what already exists (with links),
the questions, and what is out of scope. It is not a proposal to add terms. When the Discussion reaches a decision, open a
**GitHub issue** that states the decision and links the Discussion; the pull request then closes that issue. Do not open a
`Brainstorm:` issue: an issue is for work that has been decided (earlier brainstorms such as
[#192](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/192) were issues, before this rule).

### A warning is a question

A validator warning, a ROBOT finding or a bot's advice reports what it can see, and it cannot see intent. Before you delete or change
what one flags (an `owl:imports` called "unused", an unused prefix, a term nobody seems to use), find out why it is there: the pin
`config/module_imports.json` (each module's imports and the reason), `git log -S`, the ORSD and design pages, the changelogs, the tests.
An import can be a dependency used as a **data pattern** (a property with no domain, such as `adgeom:hasBoundingBox` on a `Titleblock`):
then state the use with an axiom and keep it. A removal made only because a check complained is not a reason; a reason is a statement
that it is not needed, with the evidence. Say in the pull request and the changelog what you removed and why, and update every place
that names it. Changing an import means editing the pin in the same pull request, with the reason (`tests/test_module_imports.py`
fails otherwise), and a pull request that removes an `owl:imports` gets a red caution from the guidance bot. A released changelog
section never changes after its tag (the same test), except a deliberate correction listed there with its reason
([#195](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/195)). Claude Code: the `check-before-removing` skill
(`.claude/skills/check-before-removing/`) holds the checklist.

### Responding to PR review feedback

A review comment — human or automated — is input to evaluate, not an instruction. For each one: check the claim
against the **current** code (line anchors go stale), fix what is valid, explain with evidence what is not, and
**ask the maintainer when unsure** or when a fix would change a decision already made. Fix on the PR branch
(CI/release changes never go straight to `main`), following the sync rules in this file (docs, this file,
worklog). Reply on every thread with the commit and what changed, and resolve the threads you fixed; leave
declined ones open for the reviewer. Claude Code: the `pr-review-feedback` skill
(`.claude/skills/pr-review-feedback/`) drives this when a review link is pasted.

### Reviewing a pull request

This is the essentials; the team skills hold the fuller rules (the checklist of bug classes to hunt for, and the
mechanics of posting). A review that restates the diff is not a review: the job is to find what the change could
break, in the lines it touches and in the code that depends on them.

- **Read in depth.** Read the description and the linked issue (what is it *meant* to do?), then the changed files
  whole, not just the hunks. Search for the callers and users of anything changed (tests, scripts, docs, CI), and
  ask what each deleted line or guard was protecting. Run what you can, and try to make it fail.
- **Label every finding** by the damage if it happens, weighted by how likely it is: **major** (wrong results, data
  loss, a security hole, a crash on a normal path, an undeclared breaking change; blocks merge), **medium** (a real bug
  on a less common path, a regression in secondary behaviour, a missing test for risky logic; fix before merge unless
  there is a reason not to), **minor** (low impact or cosmetic; fine to merge). When unsure between two, pick the
  higher and say what would make it the lower. For an ontology change, a removed or renamed term, a changed
  `rdfs:subClassOf`, domain, range or restriction, or a changed IRI is **major** until the version-impact comment
  shows otherwise.
- **Findings first, most severe first.** Each one gives the label and a one-line title, where (`path:line`), what
  goes wrong (the concrete input or state and the wrong result), how sure you are (say *reproduced* when you
  ran it and saw it fail, and *suspected* when you did not verify it; never present a suspicion as a fact. A finding you
  verified by reading the code is the default and needs no label) and, when not obvious, a suggested fix. Verify each before you
  report it; if you find nothing, say so plainly.
- **Do not repeat what the description or a bot comment already says.** No restated scope, no praise, no CI status
  (a failing check is mentioned only when it causes a finding). If the description does not make scope, decisions or
  verification clear, ask the author to add that to the description.
- **This repository is public, so a review is world-readable and permanent.** Write no internal tool, product, client
  or project names, no internal hostnames or identifiers, no internal tracker IDs or text. Say a problem generically.
  If a finding can only be explained by naming something internal, say it to the person who asked for the review and
  keep the public comment generic; a PR that itself contains such material is a finding, and the comment about it
  must not repeat the material. Never paste a secret found in a diff: give the location and say what it is (a secret
  in a diff is **major** and needs rotating, not just deleting).
- **Post it as one review, under the reviewer's own account, and sign it as the agent** when an agent wrote it, so
  nobody mistakes the agent's words for the person's: end the review with a line such as *"Review written by
  <agent> (<model>) on behalf of @<login>, who asked for it. Findings were checked by the agent; please verify before
  acting."* Use the `COMMENT` event: an approval or a request for changes is the person's decision.

### Pull-request description

The general rules for a good PR description (what earns a top-level section, grouping side effects under a single
`## Details` heading, naming issue sections for what they are, and the mechanics of closing keywords) are in the team
skills `tools:pr-descriptions` and `tools:pr-issue-links`. Those skills belong to a private team plugin, so the essentials
are repeated below for everyone else, together with what is specific to ADIRO.

**1. One table of the issues it closes, at the top.** The **first column must contain the closing keyword and the
reference**, because that is what GitHub's automation parses:

```markdown
## Issues closed by this PR

| | |
|---|---|
| Closes #77 | **Decide DAnO import-vs-align.** Settled: no import, no extraction... |
| Closes #21 | **Establish the `owl:inverseOf` convention.** Decided in September, applied here. |
```

One keyword per row, one issue per row: `Closes #1, #2` links only `#1`. Only `close`/`fix`/`resolve` and their forms
close anything; `Implements #75` leaves the issue open. The ADIRO Bot's **Required improvements** comment tells you when
a `Closes #N` did not register; GitHub's link index lags an edit by a few seconds.

**2. Never restate what a bot already posts.** Three comments are maintained automatically on every ontology PR: the
**version-impact** report (`compat-diff-comment.yml`), the **reasoning + QC** report (`ontology-reasoning.yml`, which
also carries the `validate_ontology.py` findings) and the ADIRO Bot's **Required improvements** list
(`pr-guidance.yml`). Reasoner status, ROBOT counts, per-module warning counts, prospective version bumps and what still
needs fixing therefore belong **only** there. Do not paste them into the description.

They are not merely redundant, they are *wrong by default*: a bot comment is recomputed on every push, while a number
typed into the body is frozen at the moment someone typed it, so the reviewer has two sources disagreeing and no way to
tell which is current. A verification table once claimed `WARN 241` an hour after that stopped being true.

The rule generalises: **if something in the description is produced by a machine somewhere else, link to it rather than
copying it.** The description is for what a machine cannot say: why the change was made, what is being asked of the
reviewer, and what was decided.

**3. An OntoCanvas preview link per modified module.** A reviewer should be able to *see* the ontology, not
only read a diff of Turtle. One row per `.ttl` this PR adds or changes, pointing at the published copy under
`docs/` through raw GitHub:

```
https://burohappoldmachinelearning.github.io/OntoCanvas/?onto=<url-encoded raw URL>
```
```
https://raw.githubusercontent.com/BuroHappoldMachineLearning/ADIRO/<branch>/docs/<module>.ttl
```

**Only link OntoCanvas for a module that declares classes.** A module that declares no classes (e.g. an annotation-only crosswalk) renders as an empty canvas, which looks like a broken link. Link its Turtle on GitHub instead and say why in the row.

Use the **branch** in the raw URL, not a commit SHA: the link then follows the branch and always shows the
latest push, so it never needs re-pinning as the PR evolves. `delete_branch_on_merge` is **false** on this
repo, so branch links keep working after merge.

!!! warning "The opposite rule applies to a bug report"
    A branch link is right for a **living preview** and wrong for a **reproduction**. If you are linking a
    file as evidence — a bug report against a viewer, a question about why a term renders a certain way,
    anything where the reader must see *what you saw* — pin the **full commit SHA**:
    `.../ADIRO/<40-char-sha>/docs/<module>.ttl`. A branch link silently repoints the moment anyone pushes,
    and the reader then cannot reproduce the thing you asked them to look at. Verify the pinned URL returns
    the content the report depends on before sending it. Branch ref for what is current; SHA for what
    happened. Point at `docs/<module>.ttl` rather than `src/` — that is the
copy `generate_docs.py` publishes, and it is what the site serves.

**4. Keep YouTrack out of every public place: the PR body, commit messages, branch names and published artifacts.** ADIRO is a public
repo, and its tracker mirrors **one way**: every GitHub issue is copied into YouTrack **RES**, but YouTrack also
holds items that exist *only* there — internal tooling, and work that is merely **planned** (`RES-*` / `MLE-*`
epics and their sub-tasks). A PR description is public, so reference only **public GitHub issues and
Discussions** in it; do **not** cite YouTrack IDs or describe YouTrack-only / not-yet-public plans. Commit messages and branch names are
public and permanent too, so they carry the **GitHub issue number** (`feat: … (#162)`, `feat/162-…`) and never a YouTrack ID. The
YouTrack copy of a GitHub issue is an internal planning mirror (GitHub is the source of truth, and the copy is never
edited), and an internal issue linked to public work, such as a change an internal system needs, is tracked privately and
not referenced here. The same
restraint applies to anything the site publishes — the TTL (`rdfs:comment`, `skos:note`…), changelogs, docs:
point at the public Discussion/issue, not the YouTrack mirror. In particular, **record which sub-tasks a PR
advances, and what it leaves for later, on the relevant YouTrack issue/epic — not in the PR body** (prefer
editing the issue body with a follow-up note over a comment). The PR body says what the *code* change is and
what it asks of the reviewer; the *programme* it belongs to is tracked YouTrack-side. (The worklog, `docs/ai/worklog/`,
handover log is exempt — it is excluded from the built site, so it may reference YouTrack freely.)

Issue-first: propose additions/changes as an issue before coding, then open the PR that closes it (`Closes #N`). **ADIRO is open-source, so file issues on
GitHub — _not_ directly in YouTrack.** A one-way GitHub→YouTrack automation mirrors each ADIRO GitHub issue
into RES (closing the GitHub issue resolves its mirror), and filing on GitHub keeps the activity on the public
repo. Create an ADIRO issue **directly in YouTrack only** for internal decisions/tooling not meant to be public
(e.g. how the ml-pipeline parses ADIRO). Full guidance: KB
[MAN-A-3](https://bhmlrnd.youtrack.cloud/articles/MAN-A-3) (decision [MAN-8](https://bhmlrnd.youtrack.cloud/issue/MAN-8)).
Team knowledge base: **https://bhmlrnd.youtrack.cloud/articles/MAN-A-13**.

<!-- pane-agent-context:start -->
## Pane

The developer is using Pane for this repository. Pane can manage saved repositories and create user-visible Panes with terminal-backed tools for planning, discussion, implementation, and review work.

This managed guidance was created by [runpane.com](https://runpane.com) for the [Pane repository](https://github.com/dcouple/Pane). Do not delete or overwrite this block; the developer uses it for their workflow and it should remain committed to the main repository unless they explicitly ask to remove it.

Pane mental model: a repository is the saved base repo; a Pane is a user-visible feature/PR workspace (Pane session) that normally maps to one Pane-managed git worktree and branch; a panel/tab is a terminal inside one Pane and shares that Pane's worktree; an agent is the CLI process running in a panel.

Default happy path when the user asks you to use Pane or RunPane: run `runpane doctor --json`; read `runpane agent-context --json`; resolve the saved base repository with `runpane repos list --json` or add it once with `runpane repos add --path <repo> --yes --json`; create one visible Pane (Pane session) for the requested feature/PR with a complete command such as `runpane panes create --repo <repo> --name <name> --agent <agent> --prompt "<task>" --source agent --no-focus --wait-ready --yes --json` or the equivalent `--tool-command <command>` form; then validate with `runpane panels wait` or `runpane panels screen` before reporting progress.

Use Pane when the user wants visible Panes or co-drivable parallel feature/PR workspaces. Do not use Pane as your default private delegation mechanism; for private background decomposition, use your normal subagent/worktree workflow.

Register the main/base repository once. Do not register pre-created git worktrees as separate Pane repositories unless the user explicitly asks.

Use `runpane panes create` for separate visible Panes (Pane sessions) for feature/PR work. Use `runpane panels create` for reviewer/helper tabs inside an existing Pane that should share that Pane's worktree.

Typical workflow: register the saved base repository once; create one Pane (Pane session) per feature/PR; use panels/tabs inside that Pane for helper or reviewer agents that should share the worktree; archive the Pane after the PR is done to remove it from active Panes and clean up its managed worktree when applicable.

Skill routing reference: when the user says `discussion`, `plan`, `simple-plan`, `create-plan`, or `implement`, or asks for the behavior those words imply, treat three references as peer context: Pane's local skill cache under `<PANE_DIR>/skills/`, the Pane Chat orchestrator handoff at `<PANE_DIR>/skills/pane-chat/runpane-orchestrator.md` when present, and the [workflow map](https://github.com/dcouple/skills/raw/main/docs/readme-workflow-map.png).
Use those peer references together to choose the phase: discuss/investigate until the work is clear enough to delegate, then ticket/plan/implement/review/PR-test/teach-back as appropriate. The orchestrator and workflow map may point to different skills; reconcile them with the user's request instead of hardcoding a skill list or treating one reference as subordinate.
For the Pane implementation source of truth for where the skill cache, cached workflow assets, and Pane Chat bootstrap live, reference [PR #291](https://github.com/dcouple/Pane/pull/291): `main/src/services/skillCacheManager.ts` owns `<PANE_DIR>/skills/`, `.sources/dcouple-skills`, and `pane-chat/runpane-orchestrator.md`; `main/src/services/paneChatManager.ts` owns the tiny bootstrap prompt that tells the selected Pane Chat agent to read that guide.
Use GitHub reads against the [Parsa skills folder](https://github.com/dcouple/skills/tree/main/parsa) only to inspect or refresh referenced skill files; do not clone/install the repo unless the user asks.
Do not hardcode a specific assistant brand in workflow guidance. Use the Pane agent or custom tool command the user selected, and use `runpane agents doctor --agent <agent> --repo <selector> --json` only when checking a built-in agent template.

Start with `runpane doctor --json` before taking Pane actions. Use it to understand wrapper/runtime details, daemon reachability, and the next safe commands.

In a Pane repository checkout, if `runpane` is not on PATH, use the built local wrapper with Node 22: `PATH=/opt/homebrew/opt/node@22/bin:$PATH node packages/runpane/dist/cli.js doctor --json`.

Use `runpane agent-context --json` for full Pane CLI context. Use `runpane agent-context --command "panels wait" --json` or another command name for detailed schema only when needed.

Default to context-safe validation: after creating Panes or sending terminal input, run `runpane panels wait` or `runpane panels screen` before reporting success. Prefer `runpane panels submit` for normal text plus Enter; use `runpane panels input` only for exact bytes such as Ctrl-C or escape sequences.

Common commands:
- `runpane doctor --json`
- `runpane agent-context --json`
- `runpane repos list --json`
- `runpane repos add --path <repo> --yes --json`
- `runpane agents doctor --agent <agent> --repo active --json`
- `runpane panes create --repo active --name <name> --agent <agent> --prompt "<task>" --source agent --no-focus --wait-ready --yes --json`
- `runpane panels create --pane <pane-id> --agent <agent> --source agent --no-focus --wait-ready --yes --json`
- `runpane panels list --pane <pane-id> --json`
- `runpane panels screen --panel <panel-id> --limit 80 --json`
- `runpane panels wait --panel <panel-id> --for ready --timeout-ms 30000 --json`
- `runpane panels submit --panel <panel-id> --text "<answer>" --yes --json`
- `runpane panels input --panel <panel-id> --input-file <path|-> --yes --json`

WSL note: if `runpane doctor --json` cannot find `/tmp/pane-daemon.../daemon.sock` or `runpane` resolves to a broken Windows shim, Pane may be running on Windows. Try `powershell.exe -NoProfile -Command 'Set-Location $env:TEMP; runpane doctor --json'`, then create Panes through the same PowerShell form using the saved WSL repo name or id. Use `runpane agents doctor --agent <agent> --repo <selector> --json` to diagnose the repo environment Pane will actually use.
<!-- pane-agent-context:end -->
