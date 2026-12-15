"""A release that is live notifies the repositories that vendor ADIRO (#481)."""
import re
from pathlib import Path

WORKFLOW = (Path(__file__).resolve().parent.parent / ".github" / "workflows" / "post-deploy-checks.yml").read_text(encoding="utf-8")


def job(name):
    start = WORKFLOW.index(f"\n  {name}:\n", WORKFLOW.index("\njobs:\n"))
    following = re.search(r"\n  [a-z-]+:\n", WORKFLOW[start + 1:])
    return WORKFLOW[start:start + 1 + following.start()] if following else WORKFLOW[start:]


def code(text):
    "The text without its comment lines."
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))


def test_only_a_dispatched_deploy_of_main_notifies():
    """A release publishes through a deploy that backup-version.yml dispatches; a push to main deploys too, but releases
    nothing, so it must not wake every downstream repository."""
    notify = code(job("notify-downstream"))
    assert "needs: deployed" in notify, "only a successful deploy of the default branch (the `deployed` job)"
    assert "github.event.workflow_run.event == 'workflow_dispatch'" in notify


def test_the_event_is_sent_as_the_adiro_bot_to_the_repositories_in_a_secret():
    notify = code(job("notify-downstream"))
    assert "actions/create-github-app-token@" in notify and "permission-contents: write" in notify
    assert "GH_TOKEN: ${{ steps.app-token.outputs.token }}" in notify
    assert "event_type=adiro-released" in notify and "client_payload[tag]" in notify
    assert "secrets.RELEASE_NOTIFY_REPOSITORIES" in notify and "vars." not in notify, \
        "the targets are not all public: a variable would show them in this public repository's logs"
    assert '::add-mask::$REPO' in notify, "each name is masked on its own, not only the whole secret"


def test_a_failure_to_notify_never_fails_the_run():
    """alert-on-failure.yml watches this workflow: a downstream repository that cannot be reached is a warning, and the
    receivers keep a scheduled check as a fallback."""
    notify = code(job("notify-downstream"))
    assert "continue-on-error: true" in notify
    assert "exit 1" not in notify and "::warning::" in notify
    # every command whose failure would end the step under bash -e is guarded (review of #482)
    assert "gh release list" in notify and "'.[0].tagName // \"\"' || true)" in notify


def test_the_other_checks_do_not_wait_for_it():
    assert "notify-downstream" not in job("check-links") and "notify-downstream" not in job("verify-prior-versions")


def test_the_receivers_belong_to_this_repositorys_owner():
    """The token is minted for this owner's installation, so the docs say so (review of #482)."""
    assert "owner: ${{ github.repository_owner }}" in job("notify-downstream")
    doc = (Path(__file__).resolve().parent.parent / "docs" / "contribute" / "versioning" / "release-process.md").read_text(encoding="utf-8")
    assert "same owner" in doc
