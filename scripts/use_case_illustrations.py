#!/usr/bin/env python3
"""
Draw the illustrations of the use-case pages written for readers new to ontologies (#92).

Each picture is a synthetic drawing, drawn with the helpers of `synthetic_example_images.py`: fictional content only
("Example Studio", "Sample Project"), so ADIRO owns it. Unlike an example image, which shows one term, an illustration
shows a use case's scenario across a drawing set, with lettered call-outs that the page explains.

    uv run --with matplotlib --with pillow python scripts/use_case_illustrations.py [DOCS_DIR]

The images go to <DOCS_DIR>/specification/use-cases/<UC>/images/ (default: docs/). The drawings are deterministic.
"""
import sys
from pathlib import Path

from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synthetic_example_images as syn  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DOCS = ROOT / "docs"
ACCENT = "#c0392b"


def callout(ax, letter, x, y, r=17):
    """A lettered call-out: a filled accent disc with a white letter."""
    ax.add_patch(Circle((x, y), r, facecolor=ACCENT, edgecolor=ACCENT, zorder=6))
    ax.text(x, y, letter, fontsize=13, fontweight="bold", ha="center", va="center", color="white", zorder=7)


def pointer(ax, start, end):
    """An accent arrow from a call-out to what it names."""
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=14, color=ACCENT, lw=1.8, zorder=5))


def ring(ax, x, y, w, h):
    """An accent frame round what a call-out names."""
    ax.add_patch(Rectangle((x, y), w, h, fill=False, edgecolor=ACCENT, lw=2.2, zorder=5))


def ring_text(ax, artist, part):
    """An accent frame round `part` of a fixed-width text `artist`; returns the frame's top centre."""
    extent = artist.get_window_extent(ax.figure.canvas.get_renderer()).transformed(ax.transData.inverted())
    width = extent.width / len(artist.get_text())
    x = extent.x0 + artist.get_text().index(part) * width
    ring(ax, x - 4, extent.y0 - 5, len(part) * width + 8, extent.height + 10)
    return x + len(part) * width / 2, extent.y1 + 5


def uc03_source_drawing():
    """Drawing GA-001: a plan with a detail marker "3 / S601" and a note that says the same in words."""
    fig, ax = syn._sheet("GROUND FLOOR PLAN", "GA-001")
    syn.line(ax, [50, 860, 860, 50, 50], [50, 50, 760, 760, 50], lw=1.6, ls="--")  # the plan's layout
    syn.box(ax, 50, 728, 130, 32, lw=1.2, fill="#dddddd")
    syn.text(ax, 115, 744, "LAYOUT 1", 11, "bold", "center")
    syn.text(ax, 195, 744, "plan", 11)
    syn.box(ax, 130, 200, 560, 380, lw=4.0)  # the plan: an outer wall and two inner walls
    syn.line(ax, [430, 430], [200, 580], lw=2.6)
    syn.line(ax, [130, 430], [400, 400], lw=2.6)
    # the detail marker: the ringed area of the plan and the split bubble that names detail 3 on drawing S601
    ax.add_patch(Circle((610, 330), 70, fill=False, edgecolor=syn.INK, lw=1.6, ls="--"))
    syn.line(ax, [670, 735], [365, 410], lw=1.2)
    syn._ref_bubble(ax, 770, 430, "3", "S601", r=38, size=14)
    note = syn._mono(ax, 70, 110, "FOR THE MULLION HEAD SEE DETAIL 3/S601", size=15)
    callout(ax, "A", 830, 520)
    pointer(ax, (818, 505), (795, 465))
    x, top = ring_text(ax, note, "3/S601")
    callout(ax, "B", x, top + 45)
    pointer(ax, (x, top + 28), (x, top + 2))
    return syn.finish(fig)


def uc03_target_drawing():
    """Drawing S601: four details, each with its caption; detail 3 is the one GA-001 points to."""
    fig, ax = syn._sheet("FACADE DETAILS", "S601")
    details = [(1, "MULLION BASE", "1:5", 50, 420), (2, "TRANSOM", "1:5", 460, 420),
               (3, "MULLION HEAD", "1:5", 50, 50), (4, "SILL", "1:10", 460, 50)]
    for number, title, scale, x, y in details:
        syn.line(ax, [x, x + 400, x + 400, x, x], [y, y, y + 340, y + 340, y], lw=1.4, ls="--")
        syn._mini(ax, "detail", x + 10, y + 70, 380, 260)
        syn.bubble(ax, x + 40, y + 36, str(number), r=22, size=13)  # the caption: number, title, scale
        syn.text(ax, x + 76, y + 36, title, 13, "bold")
        syn.text(ax, x + 390, y + 36, scale, 12, "normal", "right")
    ring(ax, 44, 44, 412, 352)
    callout(ax, "C", 44, 396)
    ring(ax, 884, 116, 182, 58)
    callout(ax, "D", 862, 145)
    return syn.finish(fig)


def uc01_drawing():
    """Drawing ST-101: a full title block, a framing plan at the drawing's scale and a detail with a scale of its own."""
    fig, ax = syn.canvas(1300, 860)
    syn.box(ax, 10, 10, 1280, 840, lw=2.4)
    syn.box(ax, 30, 30, 1240, 800, lw=1.2)
    tb = 960  # the title-block column
    syn.line(ax, [tb, tb], [30, 830], lw=1.4)
    syn.text(ax, (tb + 1270) / 2, 800, "EXAMPLE STUDIO", 14, "bold", "center")

    def cell(top, height, label, lines, size=11):
        syn.line(ax, [tb, 1270], [top, top], lw=0.9)
        syn.text(ax, tb + 10, top - 13, label, 8)
        for i, value in enumerate(lines):
            syn.text(ax, tb + 10, top - 36 - i * 20, value, size, "bold")
        return top - height

    y = cell(775, 70, "PROJECT", ["Sample Project  SP-400"])
    y = cell(y, 60, "CLIENT", ["Sample Client Ltd"])
    revisions_top = y
    syn.line(ax, [tb, 1270], [y, y], lw=0.9)
    syn.text(ax, tb + 10, y - 13, "REVISIONS", 8)
    for i, (rev, date, note) in enumerate([("A", "2026-03-02", "First issue"), ("B", "2026-05-11", "Beams revised"),
                                           ("C", "2026-07-20", "For construction")]):
        syn.text(ax, tb + 10, y - 38 - i * 22, rev, 10, "bold")
        syn.text(ax, tb + 40, y - 38 - i * 22, date, 10)
        syn.text(ax, tb + 150, y - 38 - i * 22, note, 10)
    y -= 110
    people_top = y
    syn.line(ax, [tb, 1270], [y, y], lw=0.9)
    for i, (role, name) in enumerate([("DRAWN", "J. Smith"), ("CHECKED", "A. Chen"), ("APPROVED", "R. Patel")]):
        syn.text(ax, tb + 10 + i * 103, y - 13, role, 8)
        syn.text(ax, tb + 10 + i * 103, y - 36, name, 10, "bold")
    y -= 55
    y = cell(y, 60, "STATUS", ["Issued for Construction"])
    scale_top = y
    y = cell(y, 60, "SCALE", ["1:50 @ A1"])
    title_top = y
    y = cell(y, 90, "DRAWING TITLE", ["FIRST FLOOR", "FRAMING PLAN"])
    number_top = y
    cell(y, 70, "DRAWING NUMBER   REV", ["ST-101         C"], 13)

    # layout 1: the plan, drawn at the drawing's scale (no scale in its caption)
    syn.line(ax, [50, 940, 940, 50, 50], [330, 330, 810, 810, 330], lw=1.4, ls="--")
    syn.box(ax, 130, 400, 720, 340, lw=3.6)
    for x in (310, 490, 670):
        syn.line(ax, [x, x], [400, 740], lw=1.6, ls="-.")
    syn.line(ax, [130, 850], [570, 570], lw=1.6, ls="-.")
    syn.bubble(ax, 90, 360, "1", r=20, size=12)
    syn.text(ax, 122, 360, "FIRST FLOOR FRAMING PLAN", 13, "bold")
    # layout 2: a detail, with its own scale in its caption
    syn.line(ax, [50, 940, 940, 50, 50], [50, 50, 310, 310, 50], lw=1.4, ls="--")
    syn._mini(ax, "detail", 300, 110, 400, 190)
    syn.bubble(ax, 90, 80, "2", r=20, size=12)
    syn.text(ax, 122, 80, "EXTERNAL WALL DETAIL", 13, "bold")
    syn.text(ax, 930, 80, "1:5", 13, "normal", "right")

    ring(ax, tb + 3, number_top - 68, 304, 66)
    callout(ax, "A", tb - 18, number_top - 35)
    ring(ax, tb + 3, title_top - 88, 304, 86)
    callout(ax, "B", tb - 18, title_top - 45)
    ring(ax, tb + 3, scale_top - 58, 304, 56)
    callout(ax, "C", tb - 18, scale_top - 29)
    ring(ax, tb + 3, revisions_top - 108, 304, 106)
    callout(ax, "D", tb - 18, revisions_top - 54)
    ring(ax, tb + 3, people_top - 53, 304, 51)
    callout(ax, "E", tb - 18, people_top - 27)
    ring(ax, 895, 64, 44, 32)
    callout(ax, "F", 917, 125)
    pointer(ax, (917, 108), (917, 98))
    return syn.finish(fig)


ILLUSTRATIONS = {
    "UC-01": {"uc01-drawing.png": uc01_drawing},
    "UC-03": {"uc03-source-drawing.png": uc03_source_drawing, "uc03-target-drawing.png": uc03_target_drawing},
}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    docs = Path(argv[0]) if argv else DEFAULT_DOCS
    for use_case, drawings in ILLUSTRATIONS.items():
        out = docs / "specification" / "use-cases" / use_case / "images"
        out.mkdir(parents=True, exist_ok=True)
        for name, draw in drawings.items():
            data = draw()
            (out / name).write_bytes(data)
            print(f"wrote {use_case}/images/{name} ({len(data) // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
