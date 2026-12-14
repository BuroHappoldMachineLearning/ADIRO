## 2026-12-14 - A Release PR for the checks ([#453](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/453))

The checks (shapes + UC-01 queries) get a Release PR like the modules': `release/checks-next`, "Release cut: checks <version>".

- New workflow `.github/workflows/checks-release-pr.yml` ("Checks Release PR"), not a job of `release-pr.yml`: its own queue and
  its own alert, and a failure of one cut does not stop the other. Jobs `tag` (a dated section of `changelogs/checks.md` with no
  `versions/checks/<v>/manifest.json`: publish `checks-v<v>` with `export_checks.py --notes` as notes, 90 s after the newest
  Release; re-dispatch `backup-version.yml` if the Release exists) and `release-pr` (plan, close when nothing pending or held,
  else rebuild the branch with `prepare_release.py checks --version <next>`, open/update the PR, draft handling as `release-pr.yml`).
- `scripts/prepare_release.py`: `checks_released` (newest dated heading), `checks_bump` (`**BREAKING:` MAJOR, else `### Added`
  MINOR, else PATCH), `checks_draft` (pure: draft while the modules' plan is non-empty, `release/next` is open, or a merged module
  cut has no snapshot; maintainer's requirement), `checks_plan`, `checks_to_complete`, `checks_changes`, `checks_body`; CLI
  `checks-plan`, `checks-body`, `checks-tags`. `load_overrides` accepts the key `checks`; `cut_checks` consumes a bump override.
  `release_notes.changes_since` split out of `collect_changes` and reused for the merged-PR list.
- Runs on EVERY push to `main` (the issue said only on changes to the checks' entries): the maintainer's draft rule needs the
  merge of the modules' Release PR to make it ready, and the modules' plan can change with any `src/` change. The draft decision
  reads the modules' plan computed from `main`, not only the PR state, so it does not race the modules' workflow closing `release/next`.
- `release/checks-next` treated like `release/next` by the bot-skip conditions (tests, validate, guidance), `pr_guidance.py` and
  `worklog_conflicts.py` (`RELEASE_BRANCHES`). Added to `alert-on-failure.yml` ("Checks Release PR automation fails").
- Entries marked **BREAKING:**: #378 (CQ 11.4 answers differently), #424's shape (`uc01-dates.shacl.ttl`, a new `sh:Violation`),
  and #420's entry in `[Unreleased]` of `changelogs/checks.md` (already described as MAJOR). Not #263 nor #424's CQ 3.2: new queries,
  absent from `versions/checks/2.0.0/`. Dry run on the repo: `checks: 2.0.0 -> 3.0.0 (major)`, not a draft (no module pending).
- Not done: detecting a missing **BREAKING:** automatically (the issue allows the author to mark it). Verified: new tests
  `tests/test_checks_release_pr.py` and the existing release/CI tests; actionlint. Not verifiable before merge: the workflow
  itself (runs only on `main`). After merge, the push starts it; `gh workflow run checks-release-pr.yml` re-runs it.
- Review 6332615523 (both medium, fixed as suggested): `backup-version.yml` dispatches `checks-release-pr.yml` after each module
  snapshot (bot token; the snapshot push is `[skip actions]`, so otherwise the draft would last until an unrelated push), and a
  module with pending changes held by a `"hold"` override also keeps the checks PR a draft, with its own reason. Tests for both.
- Review 6332984806 (three findings, all held against the code, fixed): the publishing jobs of `release-pr.yml` and
  `checks-release-pr.yml` share the concurrency group `release-publish`, and each Release waits until 90 s after the newest
  one (`scripts/release_spacing.py`, replacing the modules' sleep between their own Releases); the checks tag names the commit of
  `main` that merged the dated section (`cut_commit`: first-parent pickaxe, equal to the hand-made tags of 1.0.0 and 2.0.0);
  `cut_checks` validates the overrides before it changes anything. The modules' `tag` job has the same flaw as the checks had
  (it tags `$GITHUB_SHA`): left for an issue. A GitHub concurrency group keeps one pending job: a third publishing job queued
  while one runs and one waits cancels the waiting one, which the next run (or a dispatch) completes, since tagging is idempotent.
