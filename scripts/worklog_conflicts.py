"""Merge `main` into a pull request whose only conflicts are the worklog and the changelogs (#206, #296).

Pull requests opened before #430 and #431 add an entry at the top of `docs/ai/worklog.md` and under `[Unreleased]` in a
module's changelog, so two open pull requests conflict there as soon as one merges. Since #430 and #431 an entry is a file of
its own (`docs/ai/worklog/<date>-<issue>-<slug>.md`, `changelogs/unreleased/<module>/<issue>-<slug>.md`), which cannot
conflict; this script serves the pull requests that still write the old way, and can go once none is left open.

The worklog is frozen since #430 (its first line starts with `FROZEN_POINTER`): when `main` has the frozen file, the pull
request's entry is moved into a file of its own, named from its heading (`entry_name`), and the worklog is `main`'s. Before the
freeze, and for a module's changelog, both sides' additions are kept, except when both add the same heading (`### Changed`
under an empty `[Unreleased]`), which would be repeated.
`.github/workflows/worklog-conflicts.yml` runs this script in three steps:

- ``find``   lists the open same-repository pull requests into the default branch that GitHub reports as conflicting.
- ``merge``  merges the default branch into one of them in a scratch checkout. It acts only when every conflicting file is
             the worklog or a changelog and both sides only *add* lines to it; it then keeps both sides (the pull request's first,
             because it merges last), commits, and with ``--verify`` runs the validation and the tests on the merged tree.
             This step runs the pull request's code, so the workflow gives it no secrets.
- ``push``   is the same merge without ``--verify``, run from the default branch's copy of this script, with the default
             branch's commit that the ``merge`` step merged (#224: the docs deploy commits to the default branch about a minute
             after every merge, usually between the two steps, so merging the branch's tip by then gives a tree that was never
             verified). That commit comes from the ``merge`` step, which runs the pull request's code, so it is accepted only if
             it is a commit of the default branch. The step checks the tree equals the verified one, and the workflow then
             pushes it as the ADIRO Bot, leased on the head ``find`` saw, so a branch that moved meanwhile is left alone. A
             default branch that moved on is merged by the next run.

Any other conflict, a worklog or changelog edit that is not a pure addition (a release cut moves `[Unreleased]`), the
same heading added on both sides, or a failing check is left to the author, with a comment naming the files.
Standard library only, so the workflow runs it with the runner's ``python3``.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

WORKLOG = "docs/ai/worklog.md"
WORKLOG_DIR = "docs/ai/worklog"  # one file per entry since #430
FROZEN_POINTER = "> **Frozen archive"  # the start of the frozen worklog's first line (#430)
ENTRY_NAME_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})-\d+-[a-z0-9]+(?:-[a-z0-9]+)*\.md")
BOT_NAME = "adiro-bot[bot]"
BOT_EMAIL = "340218862+adiro-bot[bot]@users.noreply.github.com"

# The checks a pull request runs (`validate-ontology.yml`, and `tests.yml` for the tests, #316); tests/test_worklog_conflicts.py
# keeps the test command in step.
VERIFY = [
    ("dependencies", ["uv", "sync", "--python", "3.12", "--no-install-project"]),
    ("validation", ["uv", "run", "--python", "3.12", "--no-project", "python", "scripts/validate_ontology.py"]),
    ("tests", ["uv", "run", "--python", "3.12", "--no-project", "--with", "pytest", "--with", "pillow", "--with", "matplotlib", "--with", "rdflib",
               "--with", "pyshacl", "--with", "pylode==3.2.3", "python", "-m", "pytest", "tests", "-q"]),
]

# Statuses of `merge`: only "ready" is pushed.
READY, CLEAN, OTHER, EDITED, FAILED = "ready", "clean", "other-conflicts", "worklog-edited", "verify-failed"

# Why a pull request is not pushed, for the run summary (#224: a run that pushes nothing must say why).
REASONS = {
    CLEAN: "it no longer conflicts with the default branch",
    OTHER: "it conflicts in other files than the worklog and the changelogs; left to its author",
    EDITED: "a worklog or changelog change is not a pure addition, or both sides add the same heading; left to its author",
    FAILED: "a check fails on the merged tree; the comment on the pull request says which",
}
SHA_RE = re.compile(r"[0-9a-f]{40}")


def git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8", check=check)


# --- find -----------------------------------------------------------------------------------------------------------

PR_FIELDS = "number,headRefName,headRefOid,baseRefName,isCrossRepository,mergeable"


def gh_json(*args: str):
    out = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", check=True).stdout
    return json.loads(out)


def list_prs(base: str, number: int | None, gh=gh_json, sleep=time.sleep, attempts: int = 10) -> list[dict]:
    """The open pull requests into `base` (or just `number`), polled until GitHub has computed `mergeable` for each."""
    if number is None:
        prs = gh("pr", "list", "--state", "open", "--base", base, "--limit", "200", "--json", PR_FIELDS)
    else:
        pr = gh("pr", "view", str(number), "--json", PR_FIELDS + ",state")
        prs = [pr] if pr.get("state") == "OPEN" and pr["baseRefName"] == base else []
    for _ in range(attempts):
        unknown = [p for p in prs if p["mergeable"] == "UNKNOWN"]
        if not unknown:
            break
        sleep(6)  # GitHub computes `mergeable` lazily; asking again starts the computation
        for p in unknown:
            p["mergeable"] = gh("pr", "view", str(p["number"]), "--json", "mergeable")["mergeable"]
    return prs


def candidates(prs: list[dict]) -> tuple[list[dict], list[int]]:
    """The conflicting same-repository pull requests, and the conflicting fork ones (the bot cannot push to a fork)."""
    conflicting = [p for p in prs if p["mergeable"] == "CONFLICTING"]
    picked = [{"number": p["number"], "branch": p["headRefName"], "head_sha": p["headRefOid"]}
              for p in conflicting if not p["isCrossRepository"]]
    forks = [p["number"] for p in conflicting if p["isCrossRepository"]]
    return picked, forks


# --- merge ----------------------------------------------------------------------------------------------------------

HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", re.M)


CHANGELOG = re.compile(r"changelogs/[^/]+\.md")  # a module's changelog: pull requests add under [Unreleased] (#296)


def resolvable(path: str) -> bool:
    """A file whose conflict the bot resolves, when both sides only add lines: the worklog and the module changelogs."""
    return path == WORKLOG or bool(CHANGELOG.fullmatch(path))


def show(repo: Path, rev: str, path: str = WORKLOG) -> list[str]:
    return git(repo, "show", f"{rev}:{path}").stdout.splitlines(keepends=True)


def insertions(repo: Path, base: str, side: str, path: str = WORKLOG) -> dict[int, list[str]] | None:
    """The lines `side` adds to `path` since `base`, keyed by the base line they follow (0 = the top).

    None when `side` also removes or rewrites a line: then it is not a pure addition and the bot leaves it alone.
    """
    diff = git(repo, "diff", "--no-ext-diff", "--no-color", "-U0", base, side, "--", path).stdout
    lines = show(repo, side, path)
    added = {}
    for old_start, old_count, new_start, new_count in HUNK.findall(diff):
        if old_count != "0":
            return None
        start, count = int(new_start), int(new_count or 1)
        added[int(old_start)] = lines[start - 1:start - 1 + count]
    return added


ENTRY_HEADING = re.compile(r"^## (\d{4}-\d{2}-\d{2})\s*[-\u2013\u2014]\s*(.+)$", re.M)


def entry_name(text: str, branch: str = "") -> str | None:
    """The file name of a worklog entry written the old way (#430): `<date>-<issue>-<slug>.md`, from its first heading
    (`## 2026-12-12 - Title ([#430](...))`). The issue is the first `#N` of the heading, else the first number of `branch`;
    None when there is no heading or no issue."""
    m = ENTRY_HEADING.search(text)
    if not m:
        return None
    day, title = m.group(1), m.group(2)
    issue = re.search(r"#(\d+)", title) or re.search(r"(\d+)", branch)
    if not issue:
        return None
    words = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)  # a link's text, without its address
    words = re.sub(r"#\d+|[`*_]", " ", words).lower()
    slug = "-".join(re.findall(r"[a-z0-9]+", words)[:6]) or "entry"
    return f"{day}-{issue.group(1)}-{slug}.md"


def frozen(repo: Path, rev: str) -> bool:
    """Whether the worklog at `rev` is the frozen archive (#430)."""
    lines = git(repo, "show", f"{rev}:{WORKLOG}", check=False).stdout.splitlines()
    return bool(lines) and lines[0].startswith(FROZEN_POINTER)


RELEASE_HEADING = re.compile(r"## \[\d")  # `## [1.1.0]`: only a release cut adds one


def unsafe_changelog_merge(ours: dict[int, list[str]], theirs: dict[int, list[str]]) -> bool:
    """Keeping both sides' additions to a changelog would be wrong.

    Either side adds a version heading: a release cut, which can be a pure addition (it inserts `## [1.1.0]` above the
    entries it releases), so the other side's entry would land in the released section. Or both add the same heading
    (`### Changed` under an empty `[Unreleased]`), which would be repeated.
    """
    added = lambda side: [line for lines in side.values() for line in lines]
    if any(RELEASE_HEADING.match(line) for line in added(ours) + added(theirs)):
        return True
    headings = lambda side: {line.strip() for line in added(side) if line.startswith("#")}
    return bool(headings(ours) & headings(theirs))


def keep_both(base: list[str], ours: dict[int, list[str]], theirs: dict[int, list[str]], gap: bool = True) -> str:
    """The base file with both sides' additions, ours (the pull request's) first where both add at the same point.

    Built from the two sides' insertions rather than from `git merge-file`, which treats a line that ends both new entries
    (a blank line, or the same closing sentence) as shared and keeps it once, under the second entry. `gap` puts a blank
    line between two worklog entries; two changelog bullets at the same point stay one list.
    """
    out = []
    for i in range(len(base) + 1):
        a, b = ours.get(i, []), theirs.get(i, [])
        gap_line = ["\n"] if gap and a and b and a[-1].strip() else []
        out += a + gap_line + b
        if i < len(base):
            out.append(base[i])
    return "".join(out)


def merge(repo: Path, head: str, base: str, branch: str, verify=None, runner=subprocess.run) -> dict:
    """Merge `base` into `head` (a commit of the pull request `branch`), resolving a worklog-only conflict.

    Leaves `repo` at the merge commit when the status is "ready", and at `head` otherwise.
    """
    head_sha = git(repo, "rev-parse", head).stdout.strip()
    base_sha = git(repo, "rev-parse", base).stdout.strip()
    result = {"head_sha": head_sha, "base_sha": base_sha, "branch": branch}
    git(repo, "checkout", "--quiet", "--detach", head_sha)
    merged = git(repo, "-c", f"user.name={BOT_NAME}", "-c", f"user.email={BOT_EMAIL}",
                 "merge", "--no-ff", "--no-commit", base_sha, check=False)
    # NUL-separated: a file name may hold spaces (the UC pages do), and git quotes a name with unusual characters otherwise.
    conflicts = [name for name in git(repo, "diff", "--name-only", "--diff-filter=U", "-z").stdout.split("\0") if name]
    if merged.returncode == 0 and not conflicts:
        git(repo, "merge", "--abort", check=False)
        return {**result, "status": CLEAN}
    if not all(resolvable(path) for path in conflicts):
        git(repo, "merge", "--abort", check=False)
        return {**result, "status": OTHER, "files": conflicts}
    fork_point = git(repo, "merge-base", head_sha, base_sha).stdout.strip()
    resolved, moved = {}, []
    for path in conflicts:
        in_base = git(repo, "cat-file", "-e", f"{fork_point}:{path}", check=False).returncode == 0
        ours = insertions(repo, fork_point, head_sha, path) if in_base else None
        theirs = insertions(repo, fork_point, base_sha, path) if in_base else None
        if ours is None or theirs is None or (path != WORKLOG and unsafe_changelog_merge(ours, theirs)):
            git(repo, "merge", "--abort", check=False)
            return {**result, "status": EDITED, "files": conflicts}
        if path == WORKLOG and frozen(repo, base_sha):  # move the entry into a file of its own (#430)
            text = "".join(line for _, lines in sorted(ours.items()) for line in lines).replace("\r\n", "\n").strip()
            name = entry_name(text, branch)
            target = f"{WORKLOG_DIR}/{name}" if name else None
            if not target or (repo / target).exists():
                git(repo, "merge", "--abort", check=False)
                return {**result, "status": EDITED, "files": conflicts}
            resolved[path] = "".join(show(repo, base_sha, path))
            resolved[target] = text + "\n"
            moved.append(target)
            continue
        resolved[path] = keep_both(show(repo, fork_point, path), ours, theirs, gap=path == WORKLOG)

    for path, text in resolved.items():
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text(text, encoding="utf-8", newline="")
        git(repo, "add", path)
    names = ", ".join(conflicts)
    message = (f"Merge main into {branch}: keep both sides' additions\n\n"
               f"The only conflicts were in {names}, where both sides only add lines, so both are kept (#206, #296).")
    if moved:
        message += (f"\n\nThe worklog is frozen (#430): this pull request's entry is moved to {', '.join(moved)}, "
                    f"and {WORKLOG} is main's.")
        result["moved"] = moved
    git(repo, "-c", f"user.name={BOT_NAME}", "-c", f"user.email={BOT_EMAIL}", "commit", "--quiet", "-m", message)
    result["merge_sha"] = git(repo, "rev-parse", "HEAD").stdout.strip()
    result["tree"] = git(repo, "rev-parse", "HEAD^{tree}").stdout.strip()

    for name, command in verify or []:
        run = runner(command, cwd=repo, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if run.returncode != 0:
            print((run.stdout or "")[-4000:] + (run.stderr or "")[-4000:], file=sys.stderr)
            git(repo, "checkout", "--quiet", "--detach", head_sha)
            return {**result, "status": FAILED, "failed": name}
    return {**result, "status": READY}


# --- comment --------------------------------------------------------------------------------------------------------

RELEASE_BRANCHES = ("release/next", "release/checks-next")  # rebuilt by the Release PR workflows (#453): nobody merges into them by hand


def file_hint(path: str) -> str:
    """What to do with one conflicting file, for the comment: the bot's rule where it has one, else nothing."""
    if path == WORKLOG:
        return (f"the worklog is frozen ([#430](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/430)): take "
                f"`main`'s copy and move your entry into a file of its own, `{WORKLOG_DIR}/<date>-<issue>-<slug>.md`")
    if re.fullmatch(r"docs/[^/]+\.(html|ttl|display\.json)|docs/index\.md|docs/ontologies/.+", path):
        return "a generated page: take `main`'s copy, then run `uv run python scripts/generate_docs.py`"
    if re.fullmatch(r"changelogs/.+\.md", path):
        return ("take `main`'s copy and write your entries as files of their own, "
                "`changelogs/unreleased/<module>/<issue>-<slug>.md` "
                "([#431](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/431))")
    return ""


def comment(status: dict) -> str:
    """The sticky comment for a pull request the bot could not update, or "" (which removes the comment).

    No link to the run in the text: the sticky comment's footer has it, and a text that changes on every run would
    repost the comment, with a notification, on every push to `main`.
    """
    if status.get("status") in (OTHER, EDITED) and status.get("branch") not in RELEASE_BRANCHES:
        lines = []
        for path in status.get("files", []):
            hint = file_hint(path)
            lines.append(f"- `{path}`" + (f": {hint}" if hint else ""))
        why = ("the ADIRO Bot only merges when every conflicting file is the worklog or a changelog"
               if status["status"] == OTHER else
               "the ADIRO Bot merges the worklog and the changelogs only when both sides just add lines, and here one side "
               "also changes or moves lines (a release cut moves `[Unreleased]`), or both add the same heading")
        return (f"This pull request conflicts with `main`, and {why}, so it left the merge to you. The conflicting files:\n\n"
                + "\n".join(lines) + "\n\n"
                "Merge `main` into the branch, resolve these, and push "
                "(see [#206](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/206)).")
    if status.get("status") != FAILED:
        return ""
    check = status.get("failed") if status.get("failed") in dict(VERIFY) else "a check"
    return (f"This pull request conflicts with `main` only where both sides add lines (the worklog or a changelog), and the "
            f"ADIRO Bot can keep both, but on the "
            f"merged result **{check}** fails, so it did not push the merge. Something on `main` breaks this "
            f"pull request: merge `main` into the branch, fix what fails, and push. See "
            f"[#206](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/206).")


# --- command line ---------------------------------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find", help="print the pull requests to try, as JSON")
    f.add_argument("--base", default="main")
    f.add_argument("--pr", type=int)
    for name in ("merge", "push"):
        m = sub.add_parser(name)
        m.add_argument("--repo", type=Path, default=Path("."))
        m.add_argument("--head", required=True, help="the pull request's head commit")
        m.add_argument("--base", required=True, help="the default branch, e.g. origin/main")
        m.add_argument("--branch", required=True)
        m.add_argument("--out", type=Path, required=True, help="the status file to write (merge) or read (push)")
    c = sub.add_parser("comment", help="print the sticky comment for a status file")
    c.add_argument("status", type=Path)
    args = parser.parse_args(argv)

    if args.cmd == "find":
        picked, forks = candidates(list_prs(args.base, args.pr))
        for number in forks:
            print(f"#{number} is a fork pull request: the bot cannot push to it, left to its author.", file=sys.stderr)
        print(json.dumps(picked))
        return 0
    if args.cmd == "comment":
        status = json.loads(args.status.read_text(encoding="utf-8")) if args.status.exists() else {}
        print(comment(status))
        return 0
    if args.cmd == "merge":
        status = merge(args.repo, args.head, args.base, args.branch, verify=VERIFY)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(status), encoding="utf-8")
        print(json.dumps(status))
        return 0
    return push(args.repo, args.head, args.base, args.branch, args.out)


def push(repo: Path, head: str, base: str, branch: str, out: Path) -> int:
    """Redo the verified merge without running anything from the pull request; 0 if it is the verified tree.

    The merge uses the default branch's commit the `merge` step merged, not `base`'s tip, which may have moved since (#224).
    The status file was written by a job that runs the pull request's code, so its commit is accepted only if it is a
    commit of `base`: the pushed merge then holds only the pull request and the default branch's own history.
    """
    verified = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    state = verified.get("status")
    if state != READY:
        print(f"Not pushing: {REASONS.get(state, 'the merge step left no result (it failed or did not run)')}.")
        return 1
    base_sha = str(verified.get("base_sha", ""))
    if not SHA_RE.fullmatch(base_sha) or git(repo, "merge-base", "--is-ancestor", base_sha, base, check=False).returncode != 0:
        print(f"Not pushing: the verified merge names {base_sha or 'no commit'} as the default branch, which is not a commit of {base}.")
        return 1
    status = merge(repo, head, base_sha, branch)
    if status["status"] != READY or status.get("tree") != verified.get("tree") or status["head_sha"] != verified.get("head_sha"):
        print(f"Not pushing: the merge here ({status}) is not the one that was verified ({verified}).")
        return 1
    moved = git(repo, "rev-parse", base).stdout.strip() != base_sha
    print(f"Ready to push {status['merge_sha']} onto {branch}, with the default branch at {base_sha[:7]}"
          + (" (it has moved on since; the next run merges the rest)." if moved else "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
