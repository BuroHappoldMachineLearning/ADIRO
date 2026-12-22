# Versioning

ADIRO is a suite of **four independently-versioned OWL modules** (dependency order):

1. `aec_drawing_metadata`
2. `aec_common_symbols`
3. `aec_domain_common`
4. `aec_facade_domain`

Each module carries **its own [SemVer](https://semver.org/) version** and is released on its own cadence — there is **no single umbrella version**.

Each module's current version is its `owl:versionInfo`, shown by its release badge in the README and on its page; there is no suite version.

## IRIs

Each module declares three kinds of IRI, all on the canonical **`w3id.org/adiro`** namespace (since the [#53](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/53) migration; the files are physically served from GitHub Pages — see [Resolvability](#resolvability)):

| Kind | Example | Stability |
|---|---|---|
| **Unversioned ontology IRI** ("latest") | `https://w3id.org/adiro/aec_drawing_metadata` | Identifies the current release |
| **Versioned IRI** (`owl:versionIRI`) | `https://w3id.org/adiro/aec_drawing_metadata/2.0.0` | Immutable — a specific release |
| **Term namespace** (`#`) | `https://w3id.org/adiro/aec_drawing_metadata#Titleblock` | **Unversioned / stable** — what consumers depend on |

- The `owl:versionIRI` **must** equal the unversioned ontology IRI + `/` + `owl:versionInfo` (enforced in CI — see [Validation](#validation)).
- **Filenames stay unversioned** (`aec_drawing_metadata.ttl`, never `aec_drawing_metadata_v2.ttl`). Versioned copies live under `versions/` (see [Releases](#releases)).
- **Term IRIs never carry a version** — term stability across releases is exactly what downstream consumers (e.g. downstream pipelines and annotation labels) rely on.

### Resolvability

Ontology files must be **resolvable** — the annotation pipeline pins a specific ontology version and must dereference the exact version it was built against. Served from GitHub Pages:

- **Latest:** `…/ADIRO/<module>.ttl` (e.g. `…/ADIRO/aec_drawing_metadata.ttl`).
- **Documentation per version:** each ontology's documentation page has a version dropdown at the top, and every release is documented on its own page: the latest at `…/ontologies/<module>/`, each earlier one at `…/ontologies/<module>/<version>/`, generated from the archived release so that its terms, links and dependency diagram are that version's. A release appears in the dropdown, with its own page, on the next deploy after its snapshot is archived.
- **Versioned:** `…/ADIRO/<module>/<semver>/<module>.ttl` (e.g. `…/ADIRO/aec_drawing_metadata/2.0.0/aec_drawing_metadata.ttl`) — published from `versions/` by the deploy workflow. Consumers that pin a version (e.g. the pipeline) reference this URL. The release's display config (`<module>.display.json`, the layout and colours the graph viewer applies) is archived and served beside it, at `…/ADIRO/<module>/<semver>/<module>.display.json`, so an earlier release opens with the layout it had ([#140](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/140)).

The ontology IRIs are `w3id.org/adiro/…` **identifiers**, distinct from the physical `.ttl` fetch URLs above. Through w3id they **content-negotiate** (bare IRI → the `.ttl` for RDF clients, or the HTML docs for browsers); the raw GitHub Pages `.ttl` URLs remain the direct-fetch fallback (Pages itself can't content-negotiate).

#### `w3id.org/adiro` (live — content-negotiating front door)

**`https://w3id.org/adiro/…` is live** ([perma-id/w3id.org#6514](https://github.com/perma-id/w3id.org/pull/6514)) and *does* content-negotiate, redirecting (302) to the Pages files above:

| Request | Resolves to |
|---|---|
| `w3id.org/adiro/<module>` + `Accept: text/turtle` | latest `…/ADIRO/<module>.ttl` |
| `w3id.org/adiro/<module>` + `Accept: text/html` | the pyLODE HTML docs page |
| `w3id.org/adiro/<module>/<semver>` | that version's `.ttl` |
| `w3id.org/adiro/<any path>` | passthrough to `…/ADIRO/<any path>` |

w3id is a **host-independent** front door: it redirects *to* github.io today, so if hosting ever moves only the `.htaccess` changes and pinned `w3id` URLs keep working. **The ontology's own IRIs are `w3id.org/adiro` IRIs too** ([#53](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/53)): an IRI and the address that serves it are one name, and `github.io` is only the host the files are fetched from.

## Pinning a version when you label data

Labelled data keeps its meaning only if it records **which release** of a module it was labelled against, because the unversioned IRI always resolves to the latest release, which may later change.

**A term has one IRI, with no version in it** (`https://w3id.org/adiro/aec_drawing_metadata#Titleblock`), so there is no "pinned term IRI" to copy. The version is pinned at the **module** level, by recording the versioned IRI next to the data.

| You are | Use | Where to get it |
|---|---|---|
| **Labelling or storing data** that must stay interpretable | the term IRI, **plus** the module's versioned IRI (`https://w3id.org/adiro/<module>/<semver>`) recorded once per dataset, export or graph | the **Versioned IRI** bullet at the top of the module's documentation page (every earlier release has its own page, reached from the version dropdown) |
| **Referring to a concept** in general (a query, a mapping, a document) | the term IRI alone | the term's entry in the module's documentation page |
| **Importing** a module into another ontology | the unversioned module IRI (see [Imports](#imports)) | the **IRI** bullet at the top of the module's documentation page |

The versioned IRI of a release is immutable and resolves to that release's Turtle file (`https://w3id.org/adiro/<module>/<semver>`), so it is also what to give a tool that must fetch exactly the vocabulary the data was labelled with. The release notes of each GitHub Release name the module and its version, and a module's `owl:priorVersion` lines list every earlier release.

When data is labelled against more than one module, record one versioned IRI per module.

## Bump rules (SemVer, per module)

The bump for a module is decided by classifying its change against **that module's last released version**, per the [compatibility-diff spec](compatibility-diff-algorithm-spec.md):

| Bump | When | Examples |
|---|---|---|
| **MAJOR** (`x.0.0`) | Any **breaking** change | Term removed/renamed, namespace moved, type changed, a restriction tightened so existing data becomes invalid, **deprecation** (see below) |
| **MINOR** (`x.y.0`) | **Non-breaking** additions | New class/property/individual, a loosened restriction |
| **PATCH** (`x.y.z`) | Annotation-only | Labels, comments, `rdfs:seeAlso`, metadata |

*Potentially-breaking* changes (domain/range/superclass changes) default to **MAJOR** unless review confirms they're safe.

**A per-term exemption lowers one listed change** ([#498](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/498)). `config/compat_exemptions.json` lists entries of a module, a term (its full IRI), a change type of the compatibility diff (for example `TERM_REMOVED`), the level it counts as instead (`patch` or `minor`, lower than its default), a reason and the issue that decided it:

```json
[
  {
    "module": "adiro_facade_discipline",
    "term": "https://w3id.org/adiro/adiro_facade_discipline#UMPC",
    "change": "TERM_REMOVED",
    "level": "patch",
    "reason": "deprecated misread typo, removed in #495; no data or consumer uses it",
    "issue": 493
  }
]
```

Only that change of that term of that module is lowered; any other change, of that term or another, is classified as the table says. An exemption is allowed only for a change the maintainers know cannot affect any consumer (a deprecated typo that no data or consumer uses, removed), decided in an issue and stated per term with its reason. The file is validated (an unknown module or change type, a term outside the module, a level that does not lower the change, a missing reason or issue fails the check), every report of the compatibility diff shows an exempted change as exempted with its reason, and the entries stay through the release cut (its own check still compares with the old release) and are removed with the module's new snapshot, in the snapshot commit, since the change is then in the baseline ([#503](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/503)); an entry whose change is not in that snapshot stays; an entry that lowers no change is reported as one to remove.

## Imports

- **Internal imports default to "latest"** — modules import each other via the **unversioned** IRI (`owl:imports <…/aec_drawing_metadata>`). The working norm is to keep every module functioning against every other module's *latest*.
- **Version-pinned imports are allowed only for WIP / specific cases**, and each pinned import **must be documented and justified**: an `rdfs:comment` on the `owl:imports` axiom **plus** a note in the module's changelog. Treat a pin as **temporary** unless the justification is permanent.
- **External-ontology imports** (geometry, PROV-O, DAnO, …) follow a separate strategy — prefer a **local stub + alignment** with no import at all; where the source's entailments are actually needed, **SLME extraction** (`robot extract --method STAR`) from the **version-pinned core file**, with the reasoner gate as the safeguard. A pinned external source is subject to the same document-and-justify rule as above. Full rule: **[External ontology imports](../../specification/design-decisions/external-ontology-imports.md)**; decision record in [Discussion #74](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions/74).

### Root change that could break dependents

Because dependents import a root (e.g. `aec_drawing_metadata`) at **latest**, a **MAJOR** bump on a root can break them at latest. Rule: after any module bump, the OWL reasoner should be run across the **whole suite at latest** to catch this — **now automated as a blocking CI gate** (`ontology-reasoning.yml`): every ontology PR is reasoned (HermiT) over the merged suite at latest and fails if it becomes inconsistent or gains an unsatisfiable class. Any dependent that breaks gets **its own follow-up release** (bumped per its own compat classification). As a temporary WIP measure, a dependent may pin the prior root version (the documented+justified exception above) until updated.

## Deprecation — never delete

Never delete or re-use a term IRI. To remove a term: mark it `owl:deprecated true`, add a history note, and provide a replacement mapping per the compatibility-diff spec: `dcterms:isReplacedBy` the new term, and `rdfs:subClassOf` / `rdfs:subPropertyOf` it, so data typed with the old IRI is also typed with the new term. Not `owl:equivalentClass` / `owl:equivalentProperty`, which OOPS! reads as a critical pitfall ([#493](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/493)). Deprecation counts as a **MAJOR** change. This keeps consumers' data valid across releases. Removing a deprecated term later is a `TERM_REMOVED`, MAJOR too; when no data or consumer can use the term (a misread typo kept only as a deprecated stub), the removal may be lowered by a [per-term exemption](#bump-rules-semver-per-module), with its reason.

**Annotation properties are the exception.** An annotation property carries no logical meaning, so removing one cannot make data inconsistent; it can only stop a consumer reading it. An annotation property may therefore be removed outright, without a deprecation period, **when the removal is justified** (for example it is unused, it carries a tool name, or another property replaces it). State the justification in the module's changelog entry. The compatibility diff still reports it as `TERM_REMOVED`, so it is a **MAJOR** change. Classes, object properties, datatype properties and individuals keep the rule above.

## Changelogs

Every change is recorded in **Keep-a-Changelog** style:

- **Per-module changelog** — `changelogs/<module>.md` is the **source of truth** for that module (so a leaf ontology stays independently extractable with its own history). Its released sections are written by the release cut.
- **One file per unreleased entry** ([#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431)) — a pull request writes its entry as a file of its own, `changelogs/unreleased/<module>/<issue>-<slug>.md` (`changelogs/unreleased/checks/…` for the [checks](../data-validation.md)), and never edits `changelogs/<module>.md`, so two pull requests on one module never conflict there. See [Writing a changelog entry](#writing-a-changelog-entry).
- **Top-level rollup** — `CHANGELOG.md` links the modules and their latest entries.

`owl:versionInfo` / `owl:versionIRI` are **only** bumped at a release cut (below) — *not* on every edit. In-flight edits live in the entry files (and, for entries written before [#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431), under `[Unreleased]`).

### Writing a changelog entry

Name the file after the issue the change closes and a few words of it, in lower case with hyphens:
`changelogs/unreleased/adiro_provenance/431-entry-files.md`. The file holds the entry under the heading of its section,
exactly as it will read in the changelog; the section is one of `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` and
`Security`, and nothing comes before the first heading:

```markdown
### Added
- **The new thing** ([#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431)). What it is, and what a consumer must do.
```

A change that is also a deprecation, say, puts both sections in the one file (`### Changed`, then `### Deprecated`). The entry
becomes the release notes, so write it for a reader of the release. `scripts/validate_ontology.py` rejects a file the cut could not
read (a wrong name, an unknown section, a folder that names no module) and counts an entry file as the changelog change a
`.ttl` change needs ([#105](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/105)).

**How the cut collects them.** `scripts/prepare_release.py` folds a module's entry files into its `[Unreleased]` section, next to
any entry written there directly, moves the section under the new version's heading and deletes the files. The sections come in
the order above; within a section the entries written under `[Unreleased]` come first, then the files by issue number and name.
The result is what the same entries written by hand under `[Unreleased]` would give, so the rollup and the release notes are
built as before.

## Releases

A release affects **only the changed module(s)**: determine the bump (compat-diff spec), bump `owl:versionInfo`/`owl:versionIRI`, move that module's unreleased changelog entries (its entry files and its `[Unreleased]` section) under the new version heading, then tag `<module>-v<semver>` (e.g. `aec_common_symbols-v1.2.0`) and publish a **GitHub Release** from that tag. Snapshotting to `versions/<module>/<semver>/` and publishing to Pages then happen automatically — see **[Release process](release-process.md)** for the step-by-step and which GitHub Action does what.

If several modules changed together, cut **one tag per changed module** — each is an independent release.

## Naming earlier versions with `owl:priorVersion`

Every release names **all** of its earlier published versions with `owl:priorVersion`, one line per version IRI, in the `owl:Ontology` header of the module:

```turtle
<https://w3id.org/adiro/aec_drawing_metadata> a owl:Ontology ;
    owl:priorVersion <https://w3id.org/adiro/aec_drawing_metadata/2.0.0> ;
    owl:priorVersion <https://w3id.org/adiro/aec_drawing_metadata/3.0.0> ;
    owl:priorVersion <https://w3id.org/adiro/aec_drawing_metadata/4.0.0> ;
    owl:versionIRI <https://w3id.org/adiro/aec_drawing_metadata/4.0.1> ;
    owl:versionInfo "4.0.1" .
```

The list is complete, not just the previous version, because a tool such as [OntoCanvas](https://burohappoldmachinelearning.github.io/OntoCanvas/) reads the open file and the latest release (fetched from the ontology IRI) and does not follow a chain of releases: the latest release has to say which versions exist, so that a person can list and open each of them.

- **The release cut writes it.** `scripts/prepare_release.py` rewrites the lines for each module it releases, from the releases archived under `versions/<module>/`. They are not edited by hand, and a hand-made release runs `uv run python scripts/prepare_release.py priors` after bumping the version.
- **Only published releases are named.** A version is listed when it is archived under `versions/`, which is what the deploy publishes, so its IRI resolves. A module's first release has nothing to list. `aec_drawing_metadata` 1.0.0 was never published under a resolvable version IRI (no archive, and neither its `w3id.org` nor its old host IRI answers), so it is not listed.
- **The IRI named is the `w3id.org/adiro` one.** Releases made before the `w3id.org` front door existed (`aec_common_symbols`, `aec_domain_common` and `aec_facade_domain` 1.0.0, and `aec_drawing_metadata` 2.0.0) declare their `owl:versionIRI` on the physical host, and that host form does not itself resolve. Archived releases are never edited, so the `w3id.org` IRI of the same version is named, and validation accepts the legacy form as that release's declared IRI.
- **Archived releases are never edited.** The list in the latest release is the one place that names them.
- **The previous release is also named by its compatibility** ([#458](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/458)). Beside the `owl:priorVersion` lines, the release cut (and `prepare_release.py priors`) writes one line: `owl:backwardCompatibleWith` the previous version IRI after a MINOR or PATCH release, `owl:incompatibleWith` it after a MAJOR one. A renamed module's first release is MAJOR (`MODULE_RENAMED`), so it is incompatible with its predecessor's last release. A first release has neither.
- **A change to the header is a PATCH.** The compatibility diff treats a changed header annotation (anything except `owl:versionIRI`, `owl:versionInfo` and `owl:imports`) as `ONTOLOGY_HEADER_CHANGED`, and an added or removed `owl:imports` as `IMPORTS_CHANGED`. Both are non-breaking and require a PATCH, so a header-only or imports-only change produces a release like any other. An import that nothing in the module uses is removed in a PATCH; a module that starts to use a term of another module imports it in the same change that adds the term.

Two checks keep the lists true. `scripts/validate_ontology.py` (every PR, blocking) requires each `owl:priorVersion` to be a version IRI of the same module (or of a module it replaced, see [Renaming a module](#renaming-a-module)), earlier than the file's own version and archived with a matching `owl:versionIRI`, and every earlier archived release to be listed. After each deploy, the `verify-prior-versions` job of `post-deploy-checks.yml` runs `scripts/check_prior_versions.py`: each IRI is requested with `Accept: text/turtle`, must answer HTTP 200 after redirects, and must serve the release whose `owl:versionIRI` it names. A failure opens one tracking issue, which the next passing deploy closes.

## Renaming a module

A module's name is part of every term IRI it defines, so a rename is a new ontology IRI and a **MAJOR** change. ADIRO keeps one version history across a rename instead of starting the new name at 1.0.0 ([#171](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/171)):

- **The map.** `config/module_renames.json` lists each rename (`from` the old module, `to` the new one, with the reason). A module is renamed once at a time, two modules are never renamed to one, and the map has no cycle; `scripts/module_renames.py` reads and checks it.
- **The numbering continues.** The new module's first release is the old module's last release plus a MAJOR bump. The new module enters `src/` declaring the old module's last released version, and the compatibility diff takes that release as its baseline: it maps the old IRIs to the new ones before comparing, so the rename is one `MODULE_RENAMED` change, listed with whatever else changed, and not a list of every term removed and added. The Release PR then sets the next version as for any other module.
- **The old releases stay as they were.** Their IRIs, tags, snapshots under `versions/<old module>/` and pages keep the old name. The new module's `owl:priorVersion` lines name them by their own IRIs (`…/<old module>/<version>`), next to its own earlier releases; the validation accepts and requires them, and the post-deploy check resolves each under its own name. `owl:priorVersion` between two ontology IRIs is an annotation and is read as "the history continues", not as a statement that the two are one ontology.
- **What else follows the map.** The release notes compare with the old module's last tag and list the pull requests that changed either file; the version dropdown of the new module's pages lists the old module's releases after its own, linking to their pages; the documentation keeps the new module in the old one's place in the dependency order.
- **Both in `src/` for one cycle.** The new module is a copy of the old one's final release under the new names, and the old file stays, unchanged, until the cycle after. Meanwhile the old module's pages are built but kept out of the navigation, the index, the diagrams and the search; it gets no README badge; and it is left out of the guidance bot's label comparison and of the advisory ROBOT report, where each of its terms would repeat its successor's label. The reasoner still covers it. A pull request that adds the new module is compared with the old one under the new names, so its comments list only what the rename really changed.
- **Between the deprecation and the new module.** A module can be deprecated for its final release first, in a pull request of its own ([#281](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/281)), and the successor enters `src/` only after that release. In between, the old module says `owl:deprecated true` and `dcterms:isReplacedBy` a module that is not in `src/` yet, and the tools treat it as deprecated only as far as that is true: the documentation generator keeps its terms linkable from the pages of other modules (nothing else has them yet) and leaves them out once the successor is there; the ROBOT report still lists it, and may raise `missing_obsolete_label` on its ontology header, which is expected and goes away when the successor enters; its badge follows the released snapshot, so it says "(deprecated)" once the deprecated release is out.
- **The old module.** It gets a final release that says it is deprecated (`owl:deprecated true` and `dcterms:isReplacedBy` on its `owl:Ontology`), and its badge then shows the version with "(deprecated)". A cycle later its file leaves `src/`: the compatibility diff reports it as `MODULE_RETIRED`, which needs no release and no changelog entry, and the guidance bot does not report it as removed. Its pages stay, generated from its final release, and every release of it stays published.

## Validation

Every PR that changes the ontology or what the validator reads runs `scripts/validate_ontology.py` (via `validate-ontology.yml`), which checks TTL parsing, circular subclass hierarchies, an `owl:Ontology` declaration, **and per-module version consistency** ([#6](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/6)): each module must carry exactly one `owl:versionInfo` and one `owl:versionIRI`, and the versionIRI must equal the unversioned ontology IRI + `/` + the versionInfo.

The same `validate-ontology.yml` run also runs `scripts/compat_diff.py` (**warn** mode): it classifies each module's change against its last released snapshot (per the [compatibility-diff spec](compatibility-diff-algorithm-spec.md)) and flags when the **declared** version bump is smaller than the change requires. It's advisory for now; the entailment-based upgrade and `enforce` mode are planned.

On any PR that touches an ontology, a second workflow (`compat-diff-comment.yml`) posts a **sticky comment** with two parts: **Changes in this PR** (deltas diffed against the base branch — what the PR itself touches; an annotation change names the annotation, and each change links to its line in the PR diff and in the PR's head commit) and **Next version if released** (the cumulative forecast — each module's `src/` vs its last released snapshot, i.e. the running total of *all* unreleased changes). Because `owl:versionInfo` is only bumped at the release cut, the forecast spans every unreleased PR, not just this one; an under-bump warning appears only on a release-cut PR that bumped `owl:versionInfo` by less than the change requires.

Ontology PRs also run **`ontology-reasoning.yml`**: HermiT reasons over the whole suite at latest — a **blocking gate** on inconsistency / unsatisfiable classes / non-OWL-2-DL — plus ROBOT `report` for structural QC (**advisory**; e.g. `duplicate_label` is a warning). This backs the root-change reasoner gate above. Reproduce it locally with `scripts/run_reasoning.sh` (see the repo `AGENTS.md`).

## How ADIRO versioning compares to ODK / OBO Foundry

See **[Versioning vs. ODK / OBO Foundry](versioning-vs-odk.md)** — a side-by-side comparison of ADIRO's scheme with the OBO Foundry / ODK standard, and where we do better or worse. In short: we deliberately chose SemVer plus an enforced compatibility contract over OBO's date-based releases, because our downstream consumers *pin* a version and need to know when a release breaks them.
