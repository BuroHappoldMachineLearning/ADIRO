# Release Process

How a [Versioning](index.md) bump becomes a published, resolvable ontology release.

## The Release PR

An open pull request titled **Release cut: …** (branch `release/next`) means a release is pending. `release-pr.yml` maintains it:

- After every push to `main` it rebuilds the branch from `main` and updates the PR, so it always covers everything unreleased. When nothing is pending it closes the PR.
- Each module's next version is its last released version plus the bump `scripts/compat_diff.py` requires (a module never released keeps its declared version). The PR bumps `owl:versionInfo` and `owl:versionIRI`, collects the module's changelog entry files (`changelogs/unreleased/<module>/`) and its `[Unreleased]` section under a dated version heading in `changelogs/<module>.md` and deletes the files ([#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431)), and updates the `CHANGELOG.md` rollup, the README release-badge links and the versions line in `AGENTS.md`.
- The description has a **Pull requests in this release** section: for each module, the merged PRs that changed its ontology file since its last tagged release (a commit pushed straight to `main` is listed by its hash). It is the same list the GitHub Release notes will carry once the release is made, and it is rebuilt with the rest of the description, so a PR merged while the Release PR is open appears on the next rebuild. A first release, or a module whose previous release was never tagged, says there is no list to count from.
- The PR is a **draft** while any pending module has no changelog entry (no entry file and an empty `[Unreleased]` section): its release notes would be empty. Add the entry file on `main`; the PR updates itself.
- The PR is opened by the **ADIRO Bot** GitHub App, so it gets the normal PR checks (validation, reasoning, version-impact comment). The workflow also runs `validate_ontology.py` and `compat_diff.py --enforce` before pushing the branch, as a fail-fast check on its own output.
- The bump is the classifier's minimum unless an [override](#overriding-a-bump-or-holding-a-module) raises it. The branch is rebuilt on every merge, so a hand edit to it is overwritten.

### How the bump is chosen

Each module's bump is the **highest** one required by any of its unreleased changes:

| Change since the last release | Bump |
|---|---|
| A term is removed, or changes kind (class ↔ property) | MAJOR |
| A domain, range, superclass, superproperty or restriction is changed or tightened | MAJOR |
| A term is added, or a restriction is loosened or removed | MINOR |
| Only annotations change (labels, comments, definitions) | PATCH |

A change listed in `config/compat_exemptions.json` counts at the lower level its entry gives ([below](#lowering-one-change-a-per-term-exemption)).

### Example

How the Release PR evolves as changes reach `main`:

| Merged to `main` | The Release PR then shows |
|---|---|
| A PR adds a class to `adiro_drawing_symbology` and writes its changelog entry | Opens: `adiro_drawing_symbology` 3.0.0 → **3.1.0** (MINOR) |
| A PR removes a property from `adiro_drawing_symbology` | Same PR, updated: `adiro_drawing_symbology` → **4.0.0** (MAJOR replaces MINOR) |
| A PR adds `rdfs:comment` text to `adiro_discipline_core`, with no changelog entry | Same PR now lists both modules (`adiro_discipline_core` 2.0.0 → **2.0.1**, PATCH) and becomes a **draft**: its release notes would be empty |
| A PR adds the missing `adiro_discipline_core` changelog entry | Same PR, ready for review again |
| You merge the Release PR | Both modules are tagged and released; the PR is closed |
| The next ontology change reaches `main` | A new Release PR opens |

**Merging the Release PR is the release.** The next run of `release-pr.yml` completes each release whose cut has been merged (declared version has a dated changelog heading, but no snapshot under `versions/` yet): it publishes the GitHub Release, or re-dispatches `backup-version.yml` if the Release already exists. Because a release stays pending until its snapshot lands, a run that failed half way is picked up by the next push to `main`. Once nothing is pending, the run also deletes the `release/next` branch left behind by the merge. Both jobs run only on the default branch: a manual dispatch naming any other ref is skipped, so a feature branch can never publish tags or rewrite `release/next`. Publishing the Release (as the ADIRO Bot) fires the `release` event, which starts `backup-version.yml`; everything below then runs as before.

## Manual cut

The same cut can still be made by hand, for example when the bot is unavailable:

1. **Determine the bump** — classify the change per the [compatibility-diff spec](compatibility-diff-algorithm-spec.md) → MAJOR / MINOR / PATCH.
2. **Bump** `owl:versionInfo` **and** `owl:versionIRI` in that module's `src/<module>.ttl` on `main` (CI enforces tag == `versionInfo` == `versionIRI` tail).
3. **Move** that module's changelog entries under the new version heading of `changelogs/<module>.md`: its entry files in `changelogs/unreleased/<module>/` (deleted once moved) and its `[Unreleased]` entries, grouped by section as [the cut does](index.md#writing-a-changelog-entry).
4. **Name the earlier versions**: run `uv run python scripts/prepare_release.py priors`, which rewrites the `owl:priorVersion` lines of each module's header for its declared version, and its `owl:backwardCompatibleWith` or `owl:incompatibleWith` line naming the previous release (see [Naming earlier versions](index.md#naming-earlier-versions-with-owlpriorversion)). The bot does this for every module it releases.
5. **Tag** `<module>-v<semver>` (e.g. `aec_common_symbols-v1.2.0`) and publish a **GitHub Release** from that tag.

> Tag convention: `<module>-v<semver>`. Module names use `_` and never contain `-v`, so the tag parses unambiguously into module + version, and maps 1:1 to the versionIRI path `…/<module>/<semver>`.

Everything after step 5 is automatic.

## What runs automatically

**`backup-version.yml`** — triggered by the GitHub Release being published:

- Verifies the tag's module/version match what `src/<module>.ttl` declares at that tag.
- Snapshots `src/<module>.ttl` to `versions/<module>/<semver>/` and pushes the commit to `main`.
- Sets the Release notes (`scripts/release_notes.py`). They start with a summary line with the SemVer bump (MAJOR / MINOR / PATCH, or first release), the previous → this version and a compare link, followed directly (no header) by three links, in this order: the module's [published documentation page](https://burohappoldmachinelearning.github.io/ADIRO/ontologies/adiro_drawing_symbology/), `Ontology (latest)` and `This version` on `w3id.org/adiro`. Then the module's `changelogs/<module>.md` section; and the pull requests that changed `src/<module>.ttl` since the previous release (a bare commit is listed where there was no PR).

The job then dispatches **`generate-deploy-docs.yml`** explicitly (a push made with the default `GITHUB_TOKEN` does not start other workflows, so the snapshot push cannot trigger it). That workflow regenerates the docs, builds the MkDocs site (`--strict`, so a broken link would fail the build here), and deploys to GitHub Pages — publishing both the unversioned "latest" `…/<module>.ttl` and the new versioned snapshot `…/<module>/<semver>/<module>.ttl` as resolvable URLs.

The same job can be started by hand for an existing tag — `gh workflow run backup-version.yml -f tag=<module>-v<semver>` — which is what a Release published with `GITHUB_TOKEN` (and therefore not firing the `release` event) needs. The deploy dispatch is unconditional: it runs whether or not the job pushed a new snapshot, so re-running the job for a tag whose snapshot already exists repairs a release whose Pages deploy was missed. The cost of a re-run is one extra docs build, and the deploy publishes the current state of `main` (not the tagged commit), exactly as any push to `main` does.

If several modules changed together, cut **one tag per changed module** — each is an independent release, and each publishes through this same chain on its own.

Once the **last** snapshot of a release is in (the job that pushes it finds no released version without a snapshot), the same job dispatches **`quality-assessment.yml`**, which waits for a successful docs deploy that contains the release (and fails otherwise), assesses the new releases with OOPS! and FOOPS! ([#370](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/370), [#372](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/372)) and opens or updates the pull request with the results page (`docs/specification/quality-assessment.md`). When every finding is triaged and every module was assessed, the ADIRO Bot merges that pull request once its checks pass; otherwise it waits for a person and says why ([#455](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/455)). An assessment that finds a released version with no snapshot fails rather than recording it as "not assessed". Nothing is to do by hand at a release: triage any new finding in `config/quality_triage.json`, which the tracking issue "Quality assessment has untriaged findings" lists.

After the deploy, the `notify-downstream` job of `post-deploy-checks.yml` tells the repositories that vendor ADIRO
that a release is live ([#481](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/481)). It runs after a
successful deploy that was dispatched rather than pushed, which is how a release publishes, and sends each repository a
`repository_dispatch` event, `adiro-released`, with the latest release's tag in `client_payload.tag`. The event is a hint:
a receiver reads the current releases itself (the files are on `w3id.org/adiro` by then), so a manual deploy that sends
it again, or a deploy that sends none, does no harm, and a receiver keeps a slower scheduled check as a fallback. To
subscribe a repository:

1. Install the ADIRO Bot GitHub App on it, with permission to create dispatch events (Contents: write).
2. Add its `owner/name` to the secret `RELEASE_NOTIFY_REPOSITORIES` of this repository (names separated by commas,
   spaces or new lines). It must belong to the same owner as this repository: the bot's token is for that owner's
   installation, so a repository of another account or organisation cannot receive the event. It is a secret, not a variable, because a repository in it need not be public, and a secret is
   masked in this public repository's logs.
3. In the repository, start the workflow that picks up a release on `repository_dispatch: types: [adiro-released]`.

Without the secret the job does nothing; a repository that cannot be reached is a warning, and the run does not fail.

After the deploy, the `verify-prior-versions` job of `post-deploy-checks.yml` (run after each successful deploy, [#217](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/217)) requests every `owl:priorVersion` IRI of every module from the published site and fails the run if one does not resolve to the release it names (`scripts/check_prior_versions.py`). A failure also opens one tracking issue (opened as the ADIRO Bot, commented on while later deploys keep failing, closed by the first deploy that passes), because a red run on `main` only notifies whoever merged.

## Release badges

The README shows the latest released version of every module as a badge beside the banner. Each badge reads `badges/<module>.json` from the published site; `scripts/release_badges.py` (called by `generate_docs.py`) writes those files from the highest SemVer under `versions/<module>/`, so they refresh on every docs deploy, including the one dispatched after a release. They follow the shields.io endpoint schema (`schemaVersion`, `label`, `message`, `color`) and can feed anything else that needs the latest version of each module. A badge links to the release page of the module's latest version (`…/releases/tag/<module>-v<semver>`); the Release PR bumps those links at the release cut, and `tests/test_readme_badges.py` fails if a link does not match the module's declared version. A new module needs its badge in `README.md` (the same test enforces it).

## Overriding a bump or holding a module

The bump is the compat-diff minimum, and that tool compares the Turtle syntactically. Two cases need a human decision, and both are made in `config/release_overrides.json` on `main`, where the choice is reviewed like any other commit and survives every rebuild of the Release PR. The file maps a module to **one value**:

```json
{
  "adiro_discipline_core": "minor",
  "adiro_facade_discipline": "hold"
}
```

| Value | Effect |
|---|---|
| `"patch"`, `"minor"`, `"major"` | Raises the module's bump to at least that level. It never lowers it below what the changes require; a lower value has no effect, and the PR says so. Consumed by the release cut, so it applies to one release only. |
| `"hold"` | Leaves the module out of the Release PR (listed under "Held back") until the entry is deleted. |

The key `"checks"` does the same for the checks' Release PR ([below](#releasing-the-checks)). An unknown module or any other value
fails the workflow, so a typo cannot silently do nothing.

### When to use an override

The classifier reads the Turtle, not the meaning. An override is for the cases where the people making the release know something the syntax does not show, or want to release some modules and not others.

| Scenario | Set | What the Release PR shows | When it goes away |
|---|---|---|---|
| **A meaning changed with no structural footprint.** Ten term definitions in `adiro_discipline_core` are reworded and one changes what `Beam` means. The classifier sees annotation edits only (PATCH), but consumers should notice. | `"adiro_discipline_core": "minor"` (or `"major"` if consumers must change something) | The module's "Bump" column shows the raised level (`MINOR`), and its "Driven by" column ends with **override: raised from PATCH**. | At the release cut, automatically: a bump override applies to one release only. |
| **Release one module, keep another back.** `adiro_drawing_metadata` is needed now, while `adiro_discipline_core` holds unfinished work already merged to `main`. | `"adiro_discipline_core": "hold"` | `adiro_drawing_metadata` is in the table. A **Held back** line lists `adiro_discipline_core` with the version and bump it would get. | Never automatically. Delete the line when the module is ready; the next rebuild then includes it. |
| **Release nothing yet.** A set of related changes should ship together, but half of it is merged. | `"hold"` on each pending module | The Release PR is closed (and its branch deleted) with "No release is pending on `main` any more". | Delete the `hold` lines; the next push to `main` opens a new Release PR. |
| **Signal a bigger change than the classifier can see.** A class keeps its IRI but now means something different. | `"major"` for that module | **override: raised from MINOR** (or PATCH). | At the release cut. |

An override is **not** the tool for:

- **Lowering a bump.** A value below what the changes require has no effect; the row says **override: patch (no effect: the changes already require MAJOR)**. A breaking change cannot be released as a PATCH by an override; the one way to count a specific change lower is a [per-term exemption](#lowering-one-change-a-per-term-exemption).
- **A module's first release.** It keeps its declared version; the row says **no effect: first release keeps its declared version**.
- **A missing or poor release note.** Write the entry file (`changelogs/unreleased/<module>/<issue>-<slug>.md`) on `main` instead, or fix it there. A pending module with an empty entry keeps the Release PR a draft until it is filled in.

### Lowering one change: a per-term exemption

An override raises or holds a **module**. An exemption lowers one **change**: an entry of `config/compat_exemptions.json` names a module, a term (its full IRI), a change type (for example `TERM_REMOVED`), the level it counts as instead (`patch` or `minor`), a reason and the issue that decided it ([#498](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/498); the format is in [Bump rules](index.md#bump-rules-semver-per-module)). `scripts/compat_diff.py` applies it when it classifies the changes, so the version-impact comment, the validation log and the Release PR all carry the lowered bump, and each shows the change as exempted with its reason; in the Release PR the "Driven by" column says **exempted by `config/compat_exemptions.json`** and the level each change counts as.

| Scenario | Entry | When it goes away |
|---|---|---|
| **A deprecated typo nobody used is removed.** `Reflvet` and `UMPC` were deprecated misreadings in `adiro_facade_discipline`, and no data or consumer refers to them; their removal ([#495](https://github.com/BuroHappoldMachineLearning/ADIRO/pull/495)) would otherwise make the module MAJOR. | One entry per term: `TERM_REMOVED`, `"level": "patch"`, the reason and [#493](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/493). | With the module's new snapshot: the release cut keeps the entries, because the Release PR checks its own cut against the old snapshot, and the snapshot job (`backup-version.yml`) removes the entries whose change is released in the commit that adds `versions/<module>/<version>/` ([#503](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/503)). An entry whose change is not released yet stays, also when the job is re-run for an older tag, and a held module keeps its entries. An entry that lowers no change is reported by the compatibility diff as one to remove. |

Keep the rule strict: an exemption is for a change the maintainers know cannot affect any consumer, decided in an issue and stated per term with its reason. It is not a way to release a real breaking change as a smaller one. Only an exact match of module, term and change is lowered, and a faulty file (an unknown module or change type, a term outside the module, a level that does not lower the change, a missing reason or issue) fails the validation and the Release PR workflow.

### Applying an override, step by step

1. **Edit `config/release_overrides.json` on `main`**, through a PR like any other change. One value per module; leave `{}` when there are none. Do not edit the `release/next` branch: it is rebuilt from `main` on every merge and the edit is lost.
2. **Wait for the rebuild.** The merge triggers the Release PR workflow, which regenerates the PR within a minute or two. Read the table: the bump and the **override** note, or the **Held back** line.
3. **Check the changelog entries** in the PR body read well as release notes, then merge the Release PR when ready.
4. **Clean up.** A bump override is removed from the file by the release cut itself. A `hold` stays until it is deleted by hand, so a forgotten hold keeps a module out of every release; the **Held back** line on every Release PR is the reminder.

If the Release PR workflow fails with a message naming `config/release_overrides.json`, the file holds an unknown module name or a value other than `patch`, `minor`, `major` or `hold`.

## Releasing the checks

The data-validation shapes and the UC-01 competency queries are released as **the checks**, with their own version
([#240](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/240)); what a version number means for them is in
[Data validation](../data-validation.md#versioning-and-publication). They are not a module, so they have a Release PR of their own,
built like the modules' one by `.github/workflows/checks-release-pr.yml`
([#453](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/453)):

- **The branch and the PR.** After every push to `main`, the ADIRO Bot rebuilds the branch `release/checks-next` from `main` with
  `scripts/prepare_release.py checks --version <next>`, which collects the entry files of `changelogs/unreleased/checks/` and the
  `[Unreleased]` entries of `changelogs/checks.md` under a new heading `## [<next>] — <date>` and deletes the files
  ([#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431)), and opens or updates the PR "Release cut: checks
  <next>". Its description lists the pending entries and the merged PRs that changed the checks' changelog or entry files since the
  last `checks-v` tag. When nothing is pending, or a `"checks": "hold"` override holds the release, the PR is closed and its branch
  deleted. **An open checks Release PR means a release of the checks is pending.**
- **The version.** The compatibility diff cannot compare shapes and queries, so the bump is read from the pending entries
  (`checks_bump` in `scripts/prepare_release.py`), counted from the newest dated section of `changelogs/checks.md`:

  | The pending entries hold | Bump |
  |---|---|
  | an entry marked **`BREAKING:`** (`- **BREAKING: …**`), under any section | MAJOR |
  | otherwise, an entry under `### Added` | MINOR |
  | otherwise | PATCH |

  The author of a change marks it **`BREAKING:`** in its entry file when a query may answer differently for data that was valid before, or a shape rejects data
  that passed (the MAJOR cases of [Data validation](../data-validation.md#versioning-and-publication)); nothing detects it for them.
  A `"checks"` key in `config/release_overrides.json` raises the bump (`"patch"`, `"minor"`, `"major"`, never lowering it) or holds
  the release (`"hold"`), as for a module, and the cut consumes a bump override.
- **A draft while a module release is pending.** Each release of the checks writes into its `manifest.json` the version of every
  module in `src/` at that moment (`testedWithModules`) and the address of each of those released files (`moduleFiles`).
  Released before a pending module release, it would point consumers at module versions that lack terms its queries and shapes use
  (the stage, purpose and status queries of [#263](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/263), for one, read
  terms first released in `adiro_drawing_metadata` 10.0.0). So the PR is a draft, and its description says why, while the modules'
  plan has a release pending, while `release/next` is open, while a module with pending changes is held by a `"hold"` override
  (its file in `src/` then has terms its released version lacks, and the checks would name that version), or while a merged
  module cut has no snapshot under `versions/` yet (`checks_draft`). It becomes ready for review on the next run after that,
  which is why the workflow runs on every push to `main` (the merge of the modules' Release PR is one), not only on a change to
  the checks' entries. The snapshots land in commits marked `[skip actions]`, which start no workflow, so `backup-version.yml`
  dispatches `checks-release-pr.yml` after each module snapshot: the PR becomes ready once the last one lands, without waiting
  for another push.
- **On merge.** The next run tags `checks-v<version>` and publishes the GitHub Release, with the dated section of the changelog
  as its notes. The tag names the commit of `main` that brought the dated section, the merge of the cut (`cut_commit`), not the
  commit the run started from, so a run that publishes after a later change to the checks still releases the reviewed cut. The
  Release waits until 90 s after the newest Release, a module's included (`scripts/release_spacing.py`), so that Zenodo archives
  each one ([#275](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/275)); the publishing jobs of `release-pr.yml` and
  `checks-release-pr.yml` share the concurrency group `release-publish`, so no other Release is published while it waits. A dated section with no export under
  `versions/checks/<version>/` stays listed (`prepare_release.py checks-tags`), so a run that failed half way is completed by the
  next one, or by `gh workflow run checks-release-pr.yml`.
- **The rest is automatic.** `backup-version.yml` checks that `changelogs/checks.md` at the tag has the dated section, exports
  the checks as they are at the tag into `versions/checks/<version>/` with the tag's own `scripts/export_checks.py`, commits the snapshot, starts
  the docs deploy, which serves everything under `versions/checks/` at `https://w3id.org/adiro/checks/<version>/`, and sets the
  Release notes from the changelog section. A failed run is reported by the release-snapshot alert like a module's, and
  `gh workflow run backup-version.yml -f tag=checks-v<version>` repairs it. A snapshot that exists is never rebuilt: a repair
  only redeploys it and resets the notes, so a pinned release does not change. A failure of the checks' Release PR workflow itself
  opens the tracking issue "Checks Release PR automation fails".

`prepare_release.py checks --version <version>` still works by hand, for a cut the workflow cannot make; the workflow then tags it
on the next push.

The snapshot never holds a file named `checks.ttl`: the scripts that scan `versions/` read `versions/<name>/<version>/<name>.ttl` as a
module release.

## Design decisions

- **The workflow acts as the ADIRO Bot GitHub App, not as `GITHUB_TOKEN`.** Events created with `GITHUB_TOKEN` start no other workflows, so a bot PR would get no PR checks and a published Release would not start `backup-version.yml`; both needed workarounds. An app installation token has neither limit, and the bot gets its own name and logo. The app is registered at organisation level and installed on this repository; its credentials are the repository secrets `ADIRO_BOT_APP_ID` and `ADIRO_BOT_PRIVATE_KEY`, and the workflow requests a short-lived token from them on each run. The same identity is meant for other bot features ([#106](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/106)).
- **The Release PR is reasoned over like any ontology PR.** It changes `src/*.ttl` (version strings), so `ontology-reasoning.yml` runs on it. It cannot change entailments, so this adds no new coverage. The one real gap, that a PR's reasoner check is not repeated if another PR merges after its last push, is independent of releases and is closed by `reasoning-main.yml`: it reasons over `main` itself after every push that touches the ontology ([#104](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/104)).
- **A change to the ontology header counts as a PATCH.** The compatibility diff compares named terms only, so a header-only change, such as adding `owl:priorVersion` to every module, was invisible to it and produced no release. Header annotations other than the version and the imports are now compared as one pseudo-symbol (`ONTOLOGY_HEADER_CHANGED`, non-breaking, PATCH). A version bump is the release cut's own change, so it does not count. An added or removed `owl:imports` is its own non-breaking delta (`IMPORTS_CHANGED`, PATCH), so an imports-only change is released too.
- **PATCH-only (annotation) changes also open a Release PR.** Opening a PR forces nothing; merging does. The purpose is that a pending release is always visible, and hiding PATCH changes would leave them unreleased and unseen until something larger arrived.
- **A module with no changelog entry makes the PR a draft** rather than failing the job or only warning. A draft cannot be merged by accident with empty release notes, it still shows that a release is pending, and it becomes ready on its own once the changelog entry is added. This is the fallback: the earlier check belongs at PR time, where the author can write the entry while the change is fresh ([#105](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/105)).
- **The checks have a Release PR of their own, in a workflow of its own** ([#453](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/453)). A job of `release-pr.yml` would share its run: a failure of one cut would stop or redden the other, and the alert could not say which. A separate workflow has its own queue and its own alert, and reuses `prepare_release.py` (the collection, the override file, the merged-PR list of `release_notes.py`), so the two differ only in what they read.
- **The checks' bump is read from the entries**, because the compatibility diff compares Turtle terms and cannot tell whether a query answers differently or a shape rejects more. The **BREAKING:** marker is the one the module changelogs already use.
- **Overrides live in a file on `main`, not on the PR branch**, because the branch is regenerated from `main` on every merge. One value per module (a bump level or `hold`) keeps it to a single thing to remember, and a bump can only be raised so that a breaking change cannot be released as a PATCH.

