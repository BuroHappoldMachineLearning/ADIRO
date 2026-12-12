"""The worklog is one file per entry, and the old single file is a frozen archive (#430).

`docs/ai/worklog.md` holds every entry written until the change; a pull request adds its own file to `docs/ai/worklog/`,
named `YYYY-MM-DD-<issue>-<slug>.md`, so two pull requests never conflict on the worklog. The archive is held by its hash,
which needs no git history.
"""
import datetime
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import worklog_conflicts as wc  # noqa: E402

ARCHIVE = ROOT / wc.WORKLOG
FOLDER = ROOT / wc.WORKLOG_DIR
FROZEN_SHA256 = "a6599063d745c447b162fc640dab36d2d00e65db28852274873b12aa6a11498b"
# The newest entry of the archive: anything above it, apart from the pointer, was added after the freeze.
NEWEST_ARCHIVED = "## 2026-12-11 - Data checks: the data may not state anything about the suite's own terms"


def added_entries(text: str) -> str:
    """What was added above the archive's newest entry, without the pointer line."""
    top = text.split(NEWEST_ARCHIVED, 1)[0] if NEWEST_ARCHIVED in text else ""
    return "\n".join(line for line in top.split("\n") if not line.startswith(wc.FROZEN_POINTER)).strip()


def freeze_message(text: str) -> str:
    """What to do when the archive changed: move each added entry into its own file, and take `main`'s archive."""
    added = added_entries(text)
    restore = f"restore it from main (`git checkout origin/main -- {wc.WORKLOG}`)"
    if not added:
        return f"{wc.WORKLOG} is a frozen archive (#430) and was changed: {restore}."
    name = wc.entry_name(added) or "YYYY-MM-DD-<issue>-<slug>.md"
    return (f"{wc.WORKLOG} is a frozen archive (#430), and an entry was added at its top. Move it to its own file, "
            f"{wc.WORKLOG_DIR}/{name}, then {restore}. The entry:\n\n{added[:600]}")


def test_the_archive_is_frozen():
    text = ARCHIVE.read_bytes().decode("utf-8").replace("\r\n", "\n")
    assert text.startswith(wc.FROZEN_POINTER), f"the first line of {wc.WORKLOG} says where new entries go"
    assert hashlib.sha256(text.encode("utf-8")).hexdigest() == FROZEN_SHA256, freeze_message(text)


def test_every_entry_file_is_named_by_date_issue_and_slug():
    assert FOLDER.is_dir()
    wrong = []
    for path in sorted(FOLDER.iterdir()):
        m = wc.ENTRY_NAME_RE.fullmatch(path.name) if path.is_file() else None
        try:
            ok = m is not None and datetime.date(*map(int, m.groups()))
        except ValueError:
            ok = False
        if not ok:
            wrong.append(path.name)
    assert not wrong, f"name each worklog entry YYYY-MM-DD-<issue>-<slug>.md (lower case), e.g. 2026-12-12-430-entry-files.md: {wrong}"


def test_the_message_names_the_file_to_move_an_old_style_entry_to():
    pointer, rest = ARCHIVE.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n", 1)
    entry = "## 2026-12-13 - Something new ([#999](https://github.com/o/r/issues/999))\n\nWhat changed.\n\n"
    message = freeze_message(pointer + "\n" + entry + rest.lstrip("\n"))
    assert f"{wc.WORKLOG_DIR}/2026-12-13-999-something-new.md" in message and "What changed." in message
    assert "restore it from main" in freeze_message(pointer + "\n" + rest.replace("Option C", "Option D", 1))


def test_entry_names():
    assert wc.entry_name("## 2026-12-12 - Worklog: one file per entry ([#430](https://x/430))\n") == \
        "2026-12-12-430-worklog-one-file-per-entry.md"
    assert wc.entry_name("## 2026-12-12 - `adprov:looksFor` for steps\n", "feat/379-looks-for") == \
        "2026-12-12-379-adprov-looksfor-for-steps.md"
    assert wc.entry_name("## 2026-12-12 - No issue anywhere\n", "docs/tidy") is None
    assert wc.entry_name("No heading\n") is None
    assert wc.ENTRY_NAME_RE.fullmatch(wc.entry_name("## 2026-01-02 — A, b & c! ([#1](u))\n"))
