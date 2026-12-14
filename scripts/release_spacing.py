#!/usr/bin/env python3
"""Wait until the newest published GitHub Release is at least N seconds old (#275, #453).

Zenodo archives every published Release as a version of one record, and it has lost Releases published close together.
Both release workflows (`release-pr.yml` for the modules, `checks-release-pr.yml` for the checks) call this just before
`gh release create`, inside the publishing job they share a concurrency group for, so the spacing holds across them:

    python3 scripts/release_spacing.py --seconds "$RELEASE_SPACING_SECONDS"

The time of the newest Release is read with `gh release list` (drafts left out). Standard library only.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime, timezone


def seconds_to_wait(published, now, spacing):
    """Seconds still to wait so that `spacing` seconds separate the newest of the `published` times (ISO 8601) from `now`."""
    times = [datetime.fromisoformat(p.replace("Z", "+00:00")) for p in published if p]
    if not times:
        return 0
    return max(0, int(round(spacing - (now - max(times)).total_seconds())))


def published_times(limit=20):
    """`publishedAt` of the newest Releases, drafts left out."""
    run = subprocess.run(["gh", "release", "list", "--exclude-drafts", "--limit", str(limit), "--json", "publishedAt"],
                         capture_output=True, text=True, check=True)
    return [r.get("publishedAt") for r in json.loads(run.stdout or "[]")]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seconds", type=int, required=True)
    args = ap.parse_args(argv)
    wait = seconds_to_wait(published_times(), datetime.now(timezone.utc), args.seconds)
    if wait:
        print(f"Waiting {wait}s: the newest Release was published less than {args.seconds}s ago.", file=sys.stderr)
        time.sleep(wait)


if __name__ == "__main__":
    main()
