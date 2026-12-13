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


ACCEPTED = "#2e7d32"
QUIET = "#777777"


def badge(ax, x, y, label, colour):
    """A status label: white text on a filled box of `colour`, its left edge at `x`."""
    width = 18 + 10 * len(label)
    ax.add_patch(Rectangle((x, y - 12), width, 24, facecolor=colour, edgecolor=colour, zorder=6))
    ax.text(x + width / 2, y, label, fontsize=10, fontweight="bold", ha="center", va="center", color="white", zorder=7)


def card(ax, x, y, w, h, lines, dashed=False):
    """An assertion as a card: a frame and its lines of (label, value) from the top."""
    ax.add_patch(Rectangle((x, y), w, h, fill=False, edgecolor=syn.INK, lw=1.2, ls="--" if dashed else "-"))
    for i, (label, value) in enumerate(lines):
        syn.text(ax, x + 12, y + h - 20 - i * 22, label, 9, "normal")
        syn.text(ax, x + 112, y + h - 20 - i * 22, value, 10, "bold", family=syn.MONO)


def arrow(ax, start, end, colour=syn.INK):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=14, color=colour, lw=1.4, zorder=5))


def uc01_review():
    """Drawing ST-102 read field by field: a value accepted by a rule, a misread value rejected and corrected, and an empty
    field recorded with its reason and accepted by a reviewer; only accepted values become facts that search reads, and
    the question why a drawing has no author is answered from the assertion."""
    fig, ax = syn.canvas(1300, 560)
    for x, heading in ((30, "1  Printed on drawing ST-102"), (440, "2  Recorded as assertions, with their review"),
                       (1000, "3  Facts that search reads")):
        syn.text(ax, x, 535, heading, 13, "bold")

    # 1: an excerpt of the title block, three fields
    tb, tw = 30, 330
    syn.box(ax, tb, 60, tw, 440, lw=1.6)
    for top in (500, 390, 230):
        syn.line(ax, [tb, tb + tw], [top, top], lw=0.9)
    syn.text(ax, tb + 10, 487, "DRAWING NUMBER", 8)
    syn.text(ax, tb + 10, 445, "ST-102", 16, "bold")
    syn.text(ax, tb + 10, 377, "DRAWING TITLE", 8)
    syn.text(ax, tb + 10, 340, "SECOND FLOOR", 13, "bold")
    framin = ax.text(tb + 10, 315, "FRAMIN", fontsize=13, fontweight="bold", va="center", color=syn.INK, family="DejaVu Sans")
    right = framin.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted()).x1
    syn.text(ax, right, 315, "G PLAN", 13, "bold")
    ax.add_patch(Circle((right + 7, 313), 9, facecolor="#9a9a9a", edgecolor="none", alpha=0.8, zorder=4))  # a smudge on the G
    syn.text(ax, tb + 10, 217, "DRAWN", 8)
    syn.text(ax, tb + 140, 217, "CHECKED", 8)
    syn.text(ax, tb + 140, 192, "A. Chen", 11, "bold")
    ring(ax, tb + 4, 394, tw - 8, 102)
    ring(ax, tb + 4, 234, tw - 8, 152)
    ring(ax, tb + 4, 172, 120, 54)

    # 2: one assertion per field, with its review; a call-out between each field and its assertion
    cx, cw = 440, 520
    card(ax, cx, 420, cw, 80, [("field kind", "drawing number"), ("read", '"ST-102"'), ("confidence", "0.97")])
    badge(ax, cx + 330, 478, "ACCEPTED", ACCEPTED)
    syn.text(ax, cx + 330, 450, "by a rule: confidence ≥ 0.90", 9)
    card(ax, cx, 300, cw, 80, [("field kind", "drawing title"), ("read", '"SECOND FLOOR FRAMINC PLAN"'), ("confidence", "0.71")])
    badge(ax, cx + 300, 318, "REJECTED", ACCENT)
    syn.text(ax, cx + 408, 318, "by a reviewer", 9)
    card(ax, cx, 210, cw, 60, [("correction", '"SECOND FLOOR FRAMING PLAN"'), ("entered by", "the reviewer")], dashed=True)
    badge(ax, cx + 400, 240, "ACCEPTED", ACCEPTED)
    arrow(ax, (cx + 60, 300), (cx + 60, 272))
    card(ax, cx, 70, cw, 80, [("field kind", "drawn by"), ("read", "no value"), ("reason", "Empty")])
    badge(ax, cx + 300, 128, "ACCEPTED", ACCEPTED)
    syn.text(ax, cx + 300, 100, "by a reviewer: the box is blank", 9)
    syn.text(ax, cx, 45, "Which drawings have no author, and why?  ST-102: Empty", 9, "bold")
    for letter, y_field, y_card in (("G", 445, 460), ("H", 310, 340), ("J", 199, 110)):
        callout(ax, letter, 400, y_field)
        pointer(ax, (400, y_field - 17) if letter == "J" else (417, y_field + 4), (cx - 4, y_card) if letter != "J" else (cx - 4, y_card + 20))

    # 3: the facts on the drawing, made from accepted values only
    fx = 1000
    syn.box(ax, fx, 60, 270, 440, lw=1.2)
    syn.text(ax, fx + 14, 475, "drawing ST-102", 11, "bold")
    syn.text(ax, fx + 14, 440, "number", 9)
    syn.text(ax, fx + 14, 420, '"ST-102"', 11, "bold", family=syn.MONO)
    syn.text(ax, fx + 14, 280, "title", 9)
    syn.text(ax, fx + 14, 260, '"SECOND FLOOR', 11, "bold", family=syn.MONO)
    syn.text(ax, fx + 14, 240, ' FRAMING PLAN"', 11, "bold", family=syn.MONO)
    syn.text(ax, fx + 14, 150, "drawn by", 9)
    syn.text(ax, fx + 14, 130, "no fact", 11, "normal")
    arrow(ax, (cx + cw + 4, 460), (fx - 4, 430), ACCEPTED)
    arrow(ax, (cx + cw + 4, 240), (fx - 4, 252), ACCEPTED)
    arrow(ax, (cx + cw + 4, 110), (fx - 4, 105), QUIET)
    return syn.finish(fig)


ILLUSTRATIONS = {
    "UC-01": {"uc01-drawing.png": uc01_drawing, "uc01-review.png": uc01_review},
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
