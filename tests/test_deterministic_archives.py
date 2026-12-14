"""Archives a test builds do not depend on the clock (#463).

`ZipFile.writestr(name, ...)` with a plain name stamps the entry with the current time (to 2 seconds), and gzip writes the
current time into its header unless given `mtime`. A test that builds the same archive twice, or hashes one it built, then
fails when the two builds straddle a tick: `test_jena_is_unpacked_only_when_its_checksum_is_the_pinned_one` did on CI. A
fixed `zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))`, and `mtime=0` for gzip, make them deterministic.
"""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEST_DIRS = (ROOT / "tests", ROOT / "ttl2md" / "tests")


def _name(node):
    """The dotted name of a call's function: `zipped.writestr`, `gzip.GzipFile`."""
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
    return ".".join(reversed(parts))


def clock_dependent_archives(source):
    """(line, why) for each call in `source` that writes an archive stamped with the current time."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call):
            continue
        name = _name(node.func)
        keywords = {k.arg for k in node.keywords}
        first = node.args[0] if node.args else None
        if name.endswith(".writestr") and isinstance(first, (ast.Constant, ast.JoinedStr, ast.BinOp)):
            found.append((node.lineno, "writestr with a plain name stamps the current time: pass a ZipInfo with a fixed date_time"))
        elif name in ("gzip.GzipFile", "GzipFile", "gzip.compress") and "mtime" not in keywords:
            found.append((node.lineno, f"{name} without mtime stamps the current time: pass mtime=0"))
        elif name == "gzip.open":
            found.append((node.lineno, "gzip.open cannot fix the time it stamps: use gzip.GzipFile(..., mtime=0)"))
    return found


def test_the_scan_finds_a_clock_dependent_archive_and_accepts_a_fixed_one():
    bad = ('import gzip, zipfile\n'
           'z.writestr("a.txt", "x")\n'
           'z.writestr(f"{top}/b.txt", "x")\n'
           'gzip.GzipFile(fileobj=buf, mode="wb")\n'
           'gzip.compress(b"x")\n'
           'gzip.open("f.gz", "wb")\n')
    assert [line for line, _ in clock_dependent_archives(bad)] == [2, 3, 4, 5, 6]
    good = ('import gzip, zipfile\n'
            'z.writestr(zipfile.ZipInfo("a.txt", date_time=(1980, 1, 1, 0, 0, 0)), "x")\n'
            'z.writestr(entry("b.txt"), "x")\n'
            'gzip.GzipFile(fileobj=buf, mode="wb", mtime=0)\n'
            'gzip.compress(b"x", mtime=0)\n'
            'gzip.decompress(data)\n')
    assert clock_dependent_archives(good) == []


def test_no_test_builds_an_archive_that_depends_on_the_clock():
    offenders = []
    for folder in TEST_DIRS:
        for path in sorted(folder.rglob("*.py")):
            for line, why in clock_dependent_archives(path.read_text(encoding="utf-8")):
                offenders.append(f"{path.relative_to(ROOT).as_posix()}:{line}: {why}")
    assert offenders == [], "\n".join(offenders)
