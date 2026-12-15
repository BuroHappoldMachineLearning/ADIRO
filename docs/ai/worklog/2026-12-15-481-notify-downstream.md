## 2026-12-15 - Notify the repositories that vendor ADIRO when a release is live ([#481](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/481))

- **What changed:**
  - `post-deploy-checks.yml` has a third job, `notify-downstream`. After a successful deploy of `main` that was
    dispatched (how `backup-version.yml` publishes a release), the ADIRO Bot sends `repository_dispatch`
    (`adiro-released`, the latest release's tag in `client_payload.tag`) to each repository in the secret
    `RELEASE_NOTIFY_REPOSITORIES`.
  - Each name is masked again before it is used. Without the secret the job does nothing. A token or delivery failure
    is a warning, so `alert-on-failure.yml` raises nothing.
  - `AGENTS.md` and `docs/contribute/versioning/release-process.md` say how a repository subscribes.
- **Why after the deploy, not at the release event:** a receiver reads the release's files from w3id, and they are
  served only once the deploy has run.
- **Verified:** `tests/test_notify_downstream.py` (new; 3 of its 4 tests failed before the job was added),
  `test_workflow_tokens.py`, `test_internal_names.py`, `test_worklog.py`: 19 passed.
- **Not verified:** a real delivery, which needs the secret and the ADIRO Bot installed on a receiving repository.
- **Deferred:** a deploy that a push supersedes before it runs sends no event. The receivers' scheduled check covers it.
- **Next:** set `RELEASE_NOTIFY_REPOSITORIES` and install the ADIRO Bot on each receiving repository, then check that
  the next release reaches them.
- Review of #482 (2026-12-15): the release-tag lookup is guarded with `|| true`, so an API error sends an empty hint instead of failing the run under `bash -e`; the job comment and `release-process.md` say a receiving repository must belong to the same owner (the token is for that owner's installation). Tests for both.
