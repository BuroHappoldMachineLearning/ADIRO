#!/usr/bin/env python3
"""Remove a module's released entries from config/compat_exemptions.json (#498, #503).

An exemption lowers a change of a module against its last released snapshot (scripts/compat_diff.py). It must stay
until the module's NEW snapshot exists: the release cut and its own check still diff against the old one. The snapshot
job (.github/workflows/backup-version.yml) runs this in the same commit as `versions/<module>/<semver>/`: from then on
the diff is against the new snapshot and the entries of the changes it released lower nothing.

Only those entries go. An entry whose change is not released yet (the job re-run for an older tag, or an entry merged
between the release cut and the snapshot) still lowers a change against the latest snapshot, and stays.

    uv run --no-project --with rdflib python scripts/compat_exemptions.py release <module>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compat_diff as cd  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def release(root, module):
    """Drop the entries of `module` that lower no change against its latest snapshot; return how many were dropped.

    The other entries and their order stay, and the file is not rewritten when nothing is dropped."""
    entries = cd.load_exemptions(root)
    if not any(e["module"] == module for e in entries):
        return 0
    stale = cd.stale_exemptions([cd.analyze_module(root, module, entries)], entries)
    if stale:
        kept = [e for e in entries if e not in stale]
        (Path(root) / cd.EXEMPTIONS_FILE).write_bytes((json.dumps(kept, indent=2) + "\n").encode("utf-8"))
    return len(stale)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2 or argv[0] != "release":
        print(__doc__, file=sys.stderr)
        return 2
    dropped = release(ROOT, argv[1])
    print(f"{cd.EXEMPTIONS_FILE.as_posix()}: {dropped} released entr{'y' if dropped == 1 else 'ies'} of {argv[1]} removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
