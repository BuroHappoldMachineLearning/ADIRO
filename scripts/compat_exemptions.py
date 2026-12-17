#!/usr/bin/env python3
"""Remove a released module's entries from config/compat_exemptions.json (#498, #503).

An exemption lowers a change of a module against its last released snapshot (scripts/compat_diff.py). It must stay
until the module's NEW snapshot exists: the release cut and its own check still diff against the old one. The snapshot
job (.github/workflows/backup-version.yml) runs this in the same commit as `versions/<module>/<semver>/`: from then on
the diff is against the new snapshot and the module's entries lower nothing.

Standard library only: the snapshot job runs it with the runner's python3.

    python3 scripts/compat_exemptions.py release <module>
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXEMPTIONS_FILE = Path("config") / "compat_exemptions.json"  # the same file compat_diff.EXEMPTIONS_FILE names


def release(root, module):
    """Drop the entries of `module`; return how many were dropped. The file, its other entries and their order stay."""
    path = Path(root) / EXEMPTIONS_FILE
    if not path.is_file():
        return 0
    entries = json.loads(path.read_text(encoding="utf-8") or "[]")
    if not isinstance(entries, list):
        raise ValueError(f"{EXEMPTIONS_FILE.as_posix()}: must be a JSON list of entries")
    kept = [e for e in entries if not (isinstance(e, dict) and e.get("module") == module)]
    if len(kept) != len(entries):
        path.write_bytes((json.dumps(kept, indent=2) + "\n").encode("utf-8"))
    return len(entries) - len(kept)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2 or argv[0] != "release":
        print(__doc__, file=sys.stderr)
        return 2
    dropped = release(ROOT, argv[1])
    print(f"{EXEMPTIONS_FILE.as_posix()}: {dropped} entr{'y' if dropped == 1 else 'ies'} of {argv[1]} removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
