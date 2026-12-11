"""The workflows started by `pull_request_target` are the ones the repository's Actions event policy allows (#380).

GitHub blocks `pull_request_target` by default in public repositories since 2026-12-02; a blocked run ends in
startup_failure with no job and no reason in the API. The repository policy "Allow pull_request_target for the bot
workflows (#380)" (Settings > Actions > Policies) names the workflow files it allows, so a renamed or a new
`pull_request_target` workflow fails silently until the policy is edited. This test keeps the list in step: change the
policy, then this list.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED_BY_THE_POLICY = {".github/workflows/worklog-conflicts.yml", ".github/workflows/pr-comments-fork.yml"}


def test_only_the_workflows_the_policy_allows_use_pull_request_target():
    using = {f".github/workflows/{p.name}" for p in (ROOT / ".github" / "workflows").glob("*.y*ml")
             if re.search(r"^\s+pull_request_target:", p.read_text(encoding="utf-8"), re.M)}
    assert using == ALLOWED_BY_THE_POLICY, (
        "a workflow started by pull_request_target needs the repository Actions event policy of #380 to name it "
        f"(Settings > Actions > Policies); update the policy, then this list: {sorted(using)}")
