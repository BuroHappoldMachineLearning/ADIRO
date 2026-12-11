"""The workflows started by `pull_request_target` are the ones the repository's Actions event policy allows (#380).

GitHub blocks `pull_request_target` by default in public repositories since 2026-12-02; a blocked run ends in
startup_failure with no job and no reason in the API. The repository policy "Allow pull_request_target for the bot
workflows (#380)" (Settings > Actions > Policies) names the workflow files it allows, so a renamed or a new
`pull_request_target` workflow fails silently until the policy is edited. This test keeps the list in step: change the
policy, then this list.
"""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
ALLOWED_BY_THE_POLICY = {".github/workflows/worklog-conflicts.yml", ".github/workflows/pr-comments-fork.yml"}


def uses_pull_request_target(text):
    """Whether a workflow names the event: in the block form of `on:`, inline (`on: pull_request_target`,
    `on: [push, pull_request_target]`) or as a list item. Comments are left out, so a workflow that only mentions it
    in a comment does not count."""
    return re.search(r"^[^#\n]*\bpull_request_target\b", text, re.M) is not None


def test_only_the_workflows_the_policy_allows_use_pull_request_target():
    using = {f".github/workflows/{p.name}" for p in (ROOT / ".github" / "workflows").glob("*.y*ml")
             if uses_pull_request_target(p.read_text(encoding="utf-8"))}
    assert using == ALLOWED_BY_THE_POLICY, (
        "a workflow started by pull_request_target needs the repository Actions event policy of #380 to name it "
        f"(Settings > Actions > Policies); update the policy, then this list: {sorted(using)}")


@pytest.mark.parametrize("triggers", [
    "on:\n  pull_request_target:\n    types: [opened]\n",
    "on:\n  pull_request_target:\n",
    "on: pull_request_target\n",
    "on: [push, pull_request_target]\n",
    "on:\n  - push\n  - pull_request_target\n",
    "'on':\n  pull_request_target:\n",
])
def test_every_way_of_writing_the_trigger_is_found(triggers):
    """Review of #415: the block form only was found, so a new workflow written inline would have failed silently."""
    assert uses_pull_request_target(f"name: x\n{triggers}jobs: {{}}\n")


@pytest.mark.parametrize("text", [
    "name: x\non: [pull_request]\n",
    "name: x\n# pull_request_target is blocked by default (#380)\non: [push]\n",
    "name: x\non: [push]  # not pull_request_target\n",
])
def test_a_mention_in_a_comment_or_another_event_is_not_the_trigger(text):
    assert not uses_pull_request_target(text)
