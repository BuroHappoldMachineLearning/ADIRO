"""The illustrations of the use-case pages in plain words (#92): small, clean, committed, and shown with a description."""
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
USE_CASES = ROOT / "docs" / "specification" / "use-cases"
sys.path.insert(0, str(ROOT / "scripts"))
COMMITTED = sorted(USE_CASES.glob("*/images/*.png"))


def test_the_use_cases_have_illustrations():
    assert COMMITTED, "expected the committed illustrations of UC-03"


@pytest.mark.parametrize("path", COMMITTED, ids=lambda p: p.name)
def test_each_committed_illustration_is_shown_on_a_page_with_a_description(path):
    """Read without drawing anything, so it runs where matplotlib is not installed. A page of the use case shows the image,
    and describes it in its alternative text, which a reader who cannot see the image relies on."""
    import example_images as ei

    shown = [m for page in path.parent.parent.glob("*.md")
             for m in re.finditer(r"!\[([^\]]*)\]\(images/" + re.escape(path.name) + r"\)", page.read_text(encoding="utf-8"))]
    assert shown, f"no page of {path.parent.parent.name} shows {path.name}"
    assert all(len(m.group(1)) > 40 for m in shown), "the alternative text describes the drawing"
    width, height, metadata = ei.image_info(path)
    assert path.stat().st_size <= ei.SOFT_BYTES and not metadata, "small, and nothing but pixels (#145)"
    assert width and height and max(width, height) <= ei.SOFT_PIXELS


def test_every_drawing_of_the_script_is_committed(tmp_path):
    """The script draws each committed image, and each drawing is small and clean (needs matplotlib)."""
    pytest.importorskip("matplotlib")
    pytest.importorskip("PIL")
    import example_images as ei
    import use_case_illustrations as uci

    for use_case, drawings in uci.ILLUSTRATIONS.items():
        for name, draw in drawings.items():
            assert (USE_CASES / use_case / "images" / name).is_file(), f"run scripts/use_case_illustrations.py and commit {name}"
            path = tmp_path / name
            path.write_bytes(draw())
            width, height, metadata = ei.image_info(path)
            assert path.stat().st_size <= ei.SOFT_BYTES and not metadata and max(width, height) <= ei.SOFT_PIXELS
    assert uci.uc03_target_drawing() == uci.uc03_target_drawing(), "deterministic"
