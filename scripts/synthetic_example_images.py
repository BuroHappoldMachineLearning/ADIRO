#!/usr/bin/env python3
"""
Generate the synthetic example images of the ADIRO modules (#149, #151).

Every image is drawn by this script with fictional content ("Example Studio", "Sample Project"), so ADIRO owns it:
no third-party drawing, logo, seal or name is involved. The images follow the example-image convention (#145):
`assets/<module>/exampleImage/<LocalName>_NN.png`, small, cropped to the part they illustrate, with no embedded metadata.

    uv run --with matplotlib --with pillow python scripts/synthetic_example_images.py [ASSETS_DIR]

Each module's images go to <ASSETS_DIR>/<module>/exampleImage/ (default: assets/). The drawings are deterministic.
"""
import io
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Arc, Circle, Polygon, Rectangle  # noqa: E402
from PIL import Image, ImageChops  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import example_images  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ASSETS = ROOT / "assets"
INK = "#111111"


def canvas(width, height):
    """A white drawing area of `width` x `height` drawing units, one unit per pixel, y pointing up."""
    fig = plt.figure(figsize=(width / 100, height / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis("off")
    return fig, ax


def line(ax, xs, ys, lw=1.4, ls="-"):
    ax.plot(xs, ys, color=INK, lw=lw, ls=ls, solid_capstyle="butt")


def box(ax, x, y, w, h, lw=1.4, fill=None, hatch=None):
    ax.add_patch(Rectangle((x, y), w, h, fill=fill is not None, facecolor=fill or "none", edgecolor=INK, lw=lw, hatch=hatch))


def text(ax, x, y, s, size=11, weight="normal", ha="left", va="center", rotation=0, family="DejaVu Sans"):
    ax.text(x, y, s, fontsize=size, fontweight=weight, ha=ha, va=va, color=INK, rotation=rotation, family=family)


def finish(fig):
    """Render, crop to the content with a margin, reduce to a small palette (32 colours) and drop every metadata field."""
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=100, facecolor="white", metadata={"Software": None})
    plt.close(fig)
    image = Image.open(io.BytesIO(buffer.getvalue())).convert("RGB")
    bbox = ImageChops.difference(image, Image.new("RGB", image.size, "white")).getbbox()
    margin = 14
    box_ = (max(bbox[0] - margin, 0), max(bbox[1] - margin, 0), min(bbox[2] + margin, image.width), min(bbox[3] + margin, image.height))
    image = image.crop(box_).quantize(colors=32, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = io.BytesIO()
    image.save(out, format="PNG", optimize=True)  # no pnginfo: nothing but pixels is written
    return out.getvalue()


# --- the drawings -----------------------------------------------------------------------------------------------

def titleblock_side():
    fig, ax = canvas(430, 940)
    box(ax, 10, 10, 410, 920, lw=2.2)
    y = 930
    cells = [("", 110, None), ("PROJECT", 120, ["Sample Project", "Block A, Example Street"]), ("CLIENT", 80, ["Sample Client Ltd"]),
             ("REVISIONS", 190, None), ("SEAL", 130, None), ("SHEET TITLE", 90, ["GROUND FLOOR PLAN"])]
    for label, height, lines in cells:
        line(ax, [10, 420], [y, y], lw=1.4)
        if label == "":
            text(ax, 215, y - 40, "EXAMPLE", 20, "bold", "center")
            text(ax, 215, y - 70, "STUDIO", 13, "normal", "center")
        else:
            text(ax, 22, y - 16, label, 8.5)
        for i, content in enumerate(lines or []):
            text(ax, 22, y - 46 - 26 * i, content, 13.5 if label != "SHEET TITLE" else 15, "bold" if label == "SHEET TITLE" else "normal")
        if label == "REVISIONS":
            for i, row in enumerate([("REV", "DATE", "DESCRIPTION"), ("A", "15.01.26", "First issue"), ("B", "12.02.26", "Updated layout")]):
                yy = y - 48 - 34 * i
                line(ax, [10, 420], [yy - 17, yy - 17], lw=0.8)
                for x, value in zip((22, 80, 175), row):
                    text(ax, x, yy, value, 9.5, "bold" if i == 0 else "normal")
            line(ax, [66, 66], [y - 31, y - 150], lw=0.8)
            line(ax, [160, 160], [y - 31, y - 150], lw=0.8)
        if label == "SEAL":
            ax.add_patch(Circle((215, y - 75), 42, fill=False, edgecolor=INK, lw=1.0, ls="--"))
            text(ax, 215, y - 75, "SEAL", 10, ha="center")
        y -= height
    line(ax, [10, 420], [y, y], lw=1.4)
    rows = [("SCALE", "1:100"), ("DATE", "15.01.2026"), ("DRAWN", "AB"), ("CHECKED", "CD"), ("JOB NO.", "25-001")]
    for label, value in rows:
        text(ax, 22, y - 17, label, 8.5)
        text(ax, 130, y - 17, value, 12, "bold")
        y -= 34
        line(ax, [10, 420], [y, y], lw=0.8)
    line(ax, [10, 420], [y, y], lw=1.4)
    text(ax, 22, y - 17, "DRAWING NUMBER", 8.5)
    text(ax, 215, y - 58, "EX-A-101", 26, "bold", "center")
    text(ax, 360, y - 17, "REV", 8.5)
    text(ax, 385, y - 58, "B", 22, "bold", "center")
    return finish(fig)


def titleblock_strip():
    fig, ax = canvas(1500, 230)
    box(ax, 10, 10, 1480, 210, lw=2.2)
    xs = [10, 330, 880, 1060, 1180, 1490]
    for x in xs[1:-1]:
        line(ax, [x, x], [10, 220])
    text(ax, 22, 197, "EXAMPLE STUDIO", 17, "bold")
    text(ax, 22, 160, "architecture", 11)
    text(ax, 22, 40, "1 Example Street, Sampletown", 9)
    text(ax, 340, 197, "PROJECT", 8.5)
    text(ax, 340, 160, "Sample Project", 20, "bold")
    text(ax, 340, 128, "Block A", 13)
    line(ax, [330, 880], [100, 100], lw=0.8)
    text(ax, 340, 80, "DRAWING TITLE", 8.5)
    text(ax, 340, 45, "SECOND FLOOR PLAN", 20, "bold")
    for x, label, value in [(890, "SCALE", "1:100"), (1070, "DATE", "15.01.26"), (1190, "DRAWING NUMBER", "")]:
        text(ax, x, 197, label, 8.5)
    text(ax, 890, 160, "1:100", 16, "bold")
    text(ax, 1070, 160, "15.01.26", 16, "bold")
    line(ax, [880, 1180], [110, 110], lw=0.8)
    for x, label, value in [(890, "DRAWN", "AB"), (1070, "CHECKED", "CD")]:
        text(ax, x, 90, label, 8.5)
        text(ax, x, 50, value, 16, "bold")
    text(ax, 1335, 150, "EX-A-102", 30, "bold", "center")
    line(ax, [1180, 1490], [110, 110], lw=0.8)
    text(ax, 1190, 90, "REVISION", 8.5)
    text(ax, 1190, 50, "B", 18, "bold")
    return finish(fig)


def revision_table():
    fig, ax = canvas(980, 290)
    columns = [(10, 80, "REV"), (90, 190, "DATE"), (280, 560, "DESCRIPTION"), (840, 70, "BY"), (910, 70, "CHK")]
    box(ax, 10, 38, 970, 282, lw=2.0)
    rows = [("D", "28.03.2026", "Door positions coordinated with the structural engineer", "AB", "CD"),
            ("C", "02.03.2026", "Stair core widened; fire strategy comments incorporated", "AB", "CD"),
            ("B", "12.02.2026", "Ground floor layout updated after client review", "AB", "EF"),
            ("A", "15.01.2026", "First issue for coordination", "AB", "EF")]
    for x, w, label in columns:
        text(ax, x + w / 2 if label in ("REV", "BY", "CHK") else x + 12, 292, label, 11, "bold", "center" if label in ("REV", "BY", "CHK") else "left")
    for x in (90, 280, 840, 910):
        line(ax, [x, x], [38, 320], lw=1.0)
    line(ax, [10, 980], [270, 270], lw=1.6)
    for i, row in enumerate(rows):
        y = 240 - 58 * i
        for (x, w, label), value in zip(columns, row):
            text(ax, x + w / 2 if label in ("REV", "BY", "CHK") else x + 12, y, value, 12.5, "bold" if label == "REV" else "normal",
                 "center" if label in ("REV", "BY", "CHK") else "left")
        line(ax, [10, 980], [y - 29, y - 29], lw=0.8)
    return finish(fig)


def legend():
    fig, ax = canvas(760, 520)
    box(ax, 10, 10, 740, 500, lw=2.0)
    text(ax, 30, 480, "LEGEND", 17, "bold")
    line(ax, [10, 750], [455, 455], lw=1.4)
    rows = ["Existing wall to remain", "New wall", "Door with swing", "Window", "Section marker", "Grid line", "Level marker"]
    for i, label in enumerate(rows):
        y = 415 - 56 * i
        text(ax, 190, y, label, 13)
        if i == 0:
            box(ax, 30, y - 12, 130, 24, fill="#cccccc", lw=1.2)
        elif i == 1:
            box(ax, 30, y - 12, 130, 24, hatch="////", lw=1.2)
        elif i == 2:
            line(ax, [30, 30], [y - 22, y + 4], lw=2.2)
            ax.add_patch(Arc((30, y - 22), 52, 52, theta1=0, theta2=90, edgecolor=INK, lw=1.2))
            line(ax, [30, 82], [y - 22, y - 22], lw=1.2)
        elif i == 3:
            for dy in (-6, 0, 6):
                line(ax, [30, 160], [y + dy, y + dy], lw=1.2)
        elif i == 4:
            ax.add_patch(Circle((60, y), 17, fill=False, edgecolor=INK, lw=1.4))
            text(ax, 60, y, "A", 12, "bold", "center")
            ax.add_patch(Polygon([[84, y], [112, y + 8], [112, y - 8]], closed=True, facecolor=INK))
        elif i == 5:
            line(ax, [30, 160], [y, y], lw=1.2, ls="-.")
        else:
            ax.add_patch(Polygon([[60, y - 13], [44, y + 11], [76, y + 11]], closed=True, fill=False, edgecolor=INK, lw=1.4))
            line(ax, [30, 100], [y - 13, y - 13], lw=1.2)
    return finish(fig)


def plan():
    fig, ax = canvas(1280, 920)
    w0, h0 = 90, 150
    outer_w, outer_h = 1000, 640
    box(ax, w0, h0, outer_w, outer_h, lw=6)
    inner = [((w0 + 380, h0), (w0 + 380, h0 + 400)), ((w0, h0 + 400), (w0 + 640, h0 + 400)), ((w0 + 640, h0 + 220), (w0 + 640, h0 + outer_h)),
             ((w0 + 640, h0 + 220), (w0 + outer_w, h0 + 220)), ((w0 + 220, h0 + 400), (w0 + 220, h0 + outer_h))]
    for (x1, y1), (x2, y2) in inner:
        line(ax, [x1, x2], [y1, y2], lw=4)
    for x, y, rot, flip in [(w0 + 380, h0 + 90, 90, 0), (w0 + 150, h0 + 400, 0, 0), (w0 + 640, h0 + 480, 90, 0), (w0 + 760, h0 + 220, 0, 0)]:
        if rot == 90:
            ax.add_patch(Rectangle((x - 3, y), 6, 80, facecolor="white", edgecolor="none", zorder=3))
            ax.add_patch(Arc((x, y), 160, 160, theta1=0, theta2=90, edgecolor=INK, lw=1.2, zorder=4))
            line(ax, [x, x + 80], [y, y], lw=1.2)
        else:
            ax.add_patch(Rectangle((x, y - 3), 80, 6, facecolor="white", edgecolor="none", zorder=3))
            ax.add_patch(Arc((x, y), 160, 160, theta1=0, theta2=90, edgecolor=INK, lw=1.2, zorder=4))
            line(ax, [x, x], [y, y + 80], lw=1.2)
    for x in (w0 + 110, w0 + 440, w0 + 780):  # windows in the south wall
        ax.add_patch(Rectangle((x, h0 - 4), 140, 8, facecolor="white", edgecolor=INK, lw=1.4, zorder=3))
    for label, x, y in [("LIVING", w0 + 190, h0 + 200), ("KITCHEN", w0 + 510, h0 + 200), ("BEDROOM", w0 + 320, h0 + 520), ("BATH", w0 + 110, h0 + 520),
                        ("HALL", w0 + 820, h0 + 120), ("OFFICE", w0 + 820, h0 + 440)]:
        text(ax, x, y, label, 13, "bold", "center")
    for i, label in enumerate("1234"):
        x = w0 + [0, 380, 640, outer_w][i]
        ax.add_patch(Circle((x, h0 + outer_h + 70), 22, fill=False, edgecolor=INK, lw=1.4))
        text(ax, x, h0 + outer_h + 70, label, 13, "bold", "center")
        line(ax, [x, x], [h0 + outer_h + 92, h0 + outer_h + 28], lw=0.9, ls="-.")
    line(ax, [w0, w0 + outer_w], [h0 - 50, h0 - 50], lw=1.2)
    for x in (w0, w0 + 380, w0 + 640, w0 + outer_w):
        line(ax, [x - 8, x + 8], [h0 - 58, h0 - 42], lw=1.6)
    for x, label in [(w0 + 190, "3800"), (w0 + 510, "2600"), (w0 + 820, "3600")]:
        text(ax, x, h0 - 74, label, 11, ha="center")
    ax.add_patch(Circle((1190, 740), 30, fill=False, edgecolor=INK, lw=1.4))
    ax.add_patch(Polygon([[1190, 775], [1178, 725], [1190, 735], [1202, 725]], closed=True, facecolor=INK))
    text(ax, 1190, 800, "N", 13, "bold", "center")
    text(ax, w0, 40, "GROUND FLOOR PLAN", 17, "bold")
    text(ax, w0 + 300, 40, "1:100", 12)
    return finish(fig)


def section():
    fig, ax = canvas(900, 900)
    levels = [(150, "+0.00 GROUND"), (390, "+3.50 FIRST"), (630, "+7.00 SECOND"), (800, "+9.50 ROOF")]
    ax.add_patch(Rectangle((60, 60), 740, 90, facecolor="none", edgecolor=INK, hatch="///", lw=0))
    line(ax, [40, 840], [150, 150], lw=2.4)
    for y in (150, 390, 630):  # slabs
        box(ax, 150, y, 520, 22, fill="#bbbbbb", lw=1.6)
    box(ax, 150, 800 - 12, 520, 22, fill="#bbbbbb", lw=1.6)
    for x in (150, 648):  # walls
        box(ax, x, 172, 22, 640, lw=1.6, hatch="xxx")
    box(ax, 400, 172, 14, 218, lw=1.4, hatch="///")  # stair core wall
    for y0, y1 in [(172, 390), (394, 630), (652, 800)]:  # glazing
        if y1 - y0 > 100:
            line(ax, [640, 640], [y0 + 40, y1 - 40], lw=1.2)
    for y, label in levels:
        line(ax, [700, 800], [y, y], lw=1.2, ls="-.")
        ax.add_patch(Polygon([[748, y - 3], [736, y + 15], [760, y + 15]], closed=True, fill=False, edgecolor=INK, lw=1.2))
        text(ax, 770, y + 28, label, 10.5)
    line(ax, [100, 100], [150, 800], lw=1.2)
    for y in (150, 390, 630, 800):
        line(ax, [92, 108], [y - 8, y + 8], lw=1.6)
    for y, label in [(270, "3500"), (510, "3500"), (715, "2500")]:
        text(ax, 86, y, label, 10.5, ha="right", rotation=90, va="center")
    ax.add_patch(Circle((60, 860), 22, fill=False, edgecolor=INK, lw=1.4))
    text(ax, 60, 860, "A", 13, "bold", "center")
    text(ax, 100, 860, "SECTION A-A", 16, "bold")
    text(ax, 290, 860, "1:100", 12)
    return finish(fig)


def elevation():
    fig, ax = canvas(1220, 760)
    base, height, width = 120, 520, 900
    line(ax, [40, 1060], [base, base], lw=2.6)
    box(ax, 100, base, width, height, lw=2.0)
    for y in (base + 170, base + 340):
        line(ax, [100, 100 + width], [y, y], lw=1.0)
    for row in range(3):
        for col in range(6):
            x = 140 + col * 140
            y = base + 40 + row * 170
            if row == 0 and col == 2:  # entrance
                box(ax, x, base, 100, 150, lw=1.6, fill="#dddddd")
                continue
            box(ax, x, y, 100, 110, lw=1.4)
            line(ax, [x + 50, x + 50], [y, y + 110], lw=0.9)
            line(ax, [x, x + 100], [y + 55, y + 55], lw=0.9)
    line(ax, [100, 100 + width], [base + height + 12, base + height + 12], lw=2.0)
    for y, label in [(base, "+0.00"), (base + 170, "+3.50"), (base + 340, "+7.00"), (base + height, "+10.50")]:
        line(ax, [1010, 1060], [y, y], lw=1.0, ls="--")
        text(ax, 1068, y, label, 10.5)
    text(ax, 100, 60, "SOUTH ELEVATION", 17, "bold")
    text(ax, 360, 60, "1:100", 12)
    return finish(fig)


def detail():
    fig, ax = canvas(1100, 760)
    box(ax, 330, 120, 70, 520, lw=1.6, hatch="..")  # concrete wall
    box(ax, 400, 120, 110, 520, lw=1.4, hatch="\\\\\\\\")  # insulation
    box(ax, 510, 120, 20, 520, lw=1.4)  # air gap line
    box(ax, 530, 120, 70, 520, lw=1.6, hatch="++")  # brick
    box(ax, 150, 600, 250, 40, lw=1.6, hatch="..")  # slab
    box(ax, 150, 640, 250, 14, lw=1.2)
    for tx, y, label in [(565, 560, "Facing brick 102 mm"), (520, 470, "Ventilated cavity 25 mm"), (455, 380, "Mineral wool insulation 100 mm"),
                         (365, 290, "Reinforced concrete wall 200 mm")]:
        line(ax, [tx, 690], [y, y], lw=0.9)
        text(ax, 700, y, label, 12.5)
    line(ax, [200, 200], [620, 690], lw=0.9)
    text(ax, 150, 705, "Screed and floor finish", 12.5)
    text(ax, 330, 60, "TYPICAL WALL DETAIL", 17, "bold")
    text(ax, 720, 60, "1:5", 12)
    return finish(fig)


def table():
    fig, ax = canvas(1160, 460)
    headers = ["MARK", "TYPE", "WIDTH", "HEIGHT", "MATERIAL", "FIRE", "REMARKS"]
    widths = [90, 90, 100, 100, 190, 90, 400]
    rows = [("D01", "A", "900", "2100", "Timber", "FD30", "Main entrance, double leaf"), ("D02", "B", "800", "2100", "Timber", "-", "Bedroom"),
            ("D03", "B", "800", "2100", "Timber", "-", "Bedroom"), ("D04", "C", "700", "2100", "Timber", "-", "Bathroom, outward opening"),
            ("D05", "D", "1000", "2100", "Steel", "FD60", "Plant room"), ("D06", "A", "900", "2100", "Glass", "FD30", "Lobby")]
    x0, y0 = 10, 430
    box(ax, x0, 28, sum(widths), 402, lw=2.0)
    x = x0
    for header, w in zip(headers, widths):
        text(ax, x + 10, y0 - 25, header, 11.5, "bold")
        x += w
        if x < x0 + sum(widths):
            line(ax, [x, x], [28, 430], lw=1.0)
    line(ax, [x0, x0 + sum(widths)], [y0 - 50, y0 - 50], lw=1.8)
    for i, row in enumerate(rows):
        y = y0 - 80 - 58 * i
        x = x0
        for value, w in zip(row, widths):
            text(ax, x + 10, y, value, 12.5)
            x += w
        line(ax, [x0, x0 + sum(widths)], [y - 29, y - 29], lw=0.8)
    return finish(fig)


def textual_note():
    fig, ax = canvas(900, 560)
    box(ax, 10, 10, 880, 540, lw=2.0)
    text(ax, 30, 520, "GENERAL NOTES", 17, "bold")
    line(ax, [10, 890], [495, 495], lw=1.4)
    notes = ["All dimensions are in millimetres unless noted otherwise.",
             "Do not scale from this drawing; check dimensions on site.",
             "Levels are in metres above the project datum.",
             "Refer to the structural drawings for all structural members.",
             "Fire-rated walls and doors are shown on the fire strategy sheet.",
             "Report any discrepancy to the architect before proceeding."]
    for i, note in enumerate(notes):
        y = 455 - 66 * i
        text(ax, 30, y, f"{i + 1}.", 13, "bold")
        text(ax, 70, y, note, 13)
    return finish(fig)


RED = "#d62728"


def poly(ax, points, fill=None, lw=1.4, hatch=None):
    ax.add_patch(Polygon(points, closed=True, fill=fill is not None, facecolor=fill or "none", edgecolor=INK, lw=lw, hatch=hatch))


def dim_h(ax, x1, x2, y, label, size=12):
    """A horizontal dimension line with oblique ticks and its value above."""
    line(ax, [x1, x2], [y, y], lw=1.0)
    for x in (x1, x2):
        line(ax, [x - 6, x + 6], [y - 6, y + 6], lw=1.6)
    text(ax, (x1 + x2) / 2, y + 16, label, size, ha="center")


def dim_v(ax, x, y1, y2, label, size=12):
    line(ax, [x, x], [y1, y2], lw=1.0)
    for y in (y1, y2):
        line(ax, [x - 6, x + 6], [y - 6, y + 6], lw=1.6)
    text(ax, x - 14, (y1 + y2) / 2, label, size, ha="center", rotation=90)


def bubble(ax, x, y, label, r=26, size=13):
    ax.add_patch(Circle((x, y), r, fill=False, edgecolor=INK, lw=1.4))
    text(ax, x, y, label, size, "bold", "center")


# --- aec_drawing_metadata: the sheet-level concepts added in #151 ---------------------------------------------------

def key_plan():
    fig, ax = canvas(560, 430)
    box(ax, 10, 10, 540, 410, lw=2.0)
    text(ax, 30, 392, "KEY PLAN", 15, "bold")
    line(ax, [10, 550], [368, 368], lw=1.2)
    poly(ax, [(90, 80), (470, 80), (470, 210), (350, 210), (350, 320), (90, 320)], lw=3.0)
    poly(ax, [(90, 80), (350, 80), (350, 320), (90, 320)], hatch="////", lw=0)
    poly(ax, [(90, 80), (470, 80), (470, 210), (350, 210), (350, 320), (90, 320)], lw=3.0)
    line(ax, [350, 350], [80, 210], lw=1.4)
    ax.add_patch(Rectangle((170, 186), 100, 28, facecolor="white", edgecolor="none", zorder=3))
    ax.text(220, 200, "THIS SHEET", fontsize=12, fontweight="bold", ha="center", va="center", color=INK, zorder=4)
    text(ax, 410, 140, "WING B", 11, "normal", "center")
    for x, label in [(90, "A"), (350, "B"), (470, "C")]:
        bubble(ax, x, 345, label, 14, 10)
        line(ax, [x, x], [331, 322], lw=0.9, ls="-.")
    ax.add_patch(Circle((505, 100), 22, fill=False, edgecolor=INK, lw=1.4))
    poly(ax, [(505, 130), (495, 90), (505, 98), (515, 90)], fill=INK)
    text(ax, 505, 150, "N", 12, "bold", "center")
    return finish(fig)


def perspective():
    fig, ax = canvas(1000, 800)
    ox, oy, W, D, H = 300, 420, 380, 260, 300

    def P(x, y, z):
        return (ox + (x - y) * 0.866, oy - (x + y) * 0.5 + z)

    def quad(a, b, c, d, fill):
        poly(ax, [P(*a), P(*b), P(*c), P(*d)], fill=fill, lw=1.6)

    quad((0, D, 0), (W, D, 0), (W, D, H), (0, D, H), "#e6e6e6")  # left face
    quad((W, 0, 0), (W, D, 0), (W, D, H), (W, 0, H), "#bdbdbd")  # right face
    quad((0, 0, H), (W, 0, H), (W, D, H), (0, D, H), "#f5f5f5")  # roof
    for row in range(3):
        for col in range(4):
            x0, z0 = 30 + col * 85, 110 + row * 62
            if row == 0 and col == 1:  # entrance
                quad((x0, D, 0), (x0 + 60, D, 0), (x0 + 60, D, 90), (x0, D, 90), "#8a8a8a")
                continue
            quad((x0, D, z0), (x0 + 60, D, z0), (x0 + 60, D, z0 + 42), (x0, D, z0 + 42), "#cfe3f0")
    for row in range(3):
        for col in range(3):
            y0, z0 = 25 + col * 80, 30 + row * 95
            quad((W, y0, z0 + 25), (W, y0 + 55, z0 + 25), (W, y0 + 55, z0 + 80), (W, y0, z0 + 80), "#cfe3f0")
    text(ax, 80, 60, "PERSPECTIVE VIEW", 17, "bold")
    text(ax, 80, 30, "Sample Project, Block A", 12)
    return finish(fig)


def layout():
    fig, ax = canvas(1100, 790)
    box(ax, 10, 10, 1080, 770, lw=2.4)
    box(ax, 30, 30, 1040, 730, lw=1.2)
    line(ax, [880, 880], [30, 760], lw=1.4)  # title block column
    text(ax, 975, 722, "EXAMPLE STUDIO", 13, "bold", "center")
    for y, label, value in [(640, "PROJECT", "Sample Project"), (560, "SHEET TITLE", "THREE LAYOUTS"), (140, "DRAWING NUMBER", "EX-A-101")]:
        line(ax, [880, 1070], [y + 38, y + 38], lw=0.9)
        text(ax, 890, y + 22, label, 8)
        text(ax, 890, y - 8, value, 11, "bold")
    regions = [("LAYOUT 1", "plan", 50, 400, 400, 340), ("LAYOUT 2", "section", 470, 400, 390, 340), ("LAYOUT 3", "detail", 50, 50, 810, 330)]
    for name, kind, x, y, w, h in regions:
        line(ax, [x, x + w, x + w, x, x], [y, y, y + h, y + h, y], lw=1.6, ls="--")
        box(ax, x, y + h - 32, 130, 32, lw=1.2, fill="#dddddd")
        text(ax, x + 65, y + h - 16, name, 11, "bold", "center")
        text(ax, x + 145, y + h - 16, kind, 11)
    box(ax, 90, 460, 320, 190, lw=3.0)  # mini plan
    line(ax, [250, 250], [460, 650], lw=2.0)
    line(ax, [90, 250], [560, 560], lw=2.0)
    for x, label in zip((90, 250, 410), "ABC"):
        bubble(ax, x, 690, label, 13, 9)
    for y in (410, 520, 630):  # mini section: slabs and walls
        box(ax, 520, y, 240, 14, fill="#bbbbbb", lw=1.2)
    for x in (520, 746):
        box(ax, x, 410, 14, 234, lw=1.2, hatch="xxx")
    box(ax, 240, 90, 140, 200, lw=1.6, hatch="..")  # mini detail
    box(ax, 380, 90, 90, 200, lw=1.4, hatch="\\\\\\\\")
    box(ax, 470, 90, 40, 200, lw=1.6, hatch="++")
    for y, label in [(250, "Facing brick"), (190, "Insulation"), (130, "Concrete wall")]:
        line(ax, [490, 560], [y, y], lw=0.9)
        text(ax, 570, y, label, 11)
    return finish(fig)


# --- aec_common_symbols --------------------------------------------------------------------------------------------

def dimension():
    fig, ax = canvas(900, 520)
    box(ax, 100, 150, 700, 200, lw=5)
    for x in (380, 600):
        line(ax, [x, x], [150, 350], lw=3)
    for x in (100, 380, 600, 800):  # extension lines
        line(ax, [x, x], [360, 450], lw=0.9)
    line(ax, [100, 100], [360, 500], lw=0.9)
    line(ax, [800, 800], [360, 500], lw=0.9)
    dim_h(ax, 100, 380, 430, "2800")
    dim_h(ax, 380, 600, 430, "2200")
    dim_h(ax, 600, 800, 430, "2000")
    dim_h(ax, 100, 800, 485, "7000")
    line(ax, [810, 880], [150, 150], lw=0.9)
    line(ax, [810, 880], [350, 350], lw=0.9)
    dim_v(ax, 860, 150, 350, "2000")
    return finish(fig)


def grid():
    fig, ax = canvas(860, 640)
    xs, ys = [160, 400, 640], [150, 400]
    for x, label in zip(xs, "ABC"):
        line(ax, [x, x], [100, 540], lw=1.0, ls="-.")
        bubble(ax, x, 570, label)
        line(ax, [x, x], [544, 544], lw=1.0)
    for y, label in zip(ys, "12"):
        line(ax, [60, 760], [y, y], lw=1.0, ls="-.")
        bubble(ax, 40, y, label)
    for x in xs:
        for y in ys:
            box(ax, x - 12, y - 12, 24, 24, fill="#bbbbbb", lw=1.4)
    dim_h(ax, 160, 400, 90, "6000")
    dim_h(ax, 400, 640, 90, "6000")
    return finish(fig)


def reference_symbol():
    fig, ax = canvas(1100, 380)

    def marker(x, y, top, bottom):
        ax.add_patch(Circle((x, y), 38, fill=False, edgecolor=INK, lw=1.6))
        line(ax, [x - 38, x + 38], [y, y], lw=1.2)
        text(ax, x, y + 18, top, 14, "bold", "center")
        text(ax, x, y - 17, bottom, 10, "normal", "center")

    marker(90, 220, "1", "A-301")  # section marker: cut line and arrow
    poly(ax, [(90, 292), (70, 258), (110, 258)], fill=INK)
    line(ax, [128, 330], [220, 220], lw=3.0, ls="-.")
    ax.add_patch(Circle((520, 220), 85, fill=False, edgecolor=INK, lw=1.6, ls="--"))  # detail marker: ringed area and bubble
    box(ax, 480, 195, 80, 50, lw=1.4, hatch="////")
    marker(740, 300, "3", "A-501")
    line(ax, [592, 702], [275, 296], lw=1.2)
    marker(960, 220, "2", "A-201")  # elevation marker: bubble and arrow
    poly(ax, [(1000, 220), (1052, 190), (1052, 250)], fill=INK)
    for x, label in [(220, "SECTION MARKER"), (630, "DETAIL MARKER"), (990, "ELEVATION MARKER")]:
        text(ax, x, 70, label, 12, "bold", "center")
    return finish(fig)


# --- aec_domain_common: section profiles --------------------------------------------------------------------------

def profile_labels(ax, height_label, width_label, x1, x2, y1, y2):
    dim_v(ax, x1 - 34, y1, y2, height_label)
    dim_h(ax, x1, x2, y1 - 40, width_label)


def i_section():
    fig, ax = canvas(560, 520)
    poly(ax, [(160, 110), (360, 110), (360, 134), (267, 134), (267, 386), (360, 386), (360, 410), (160, 410), (160, 386), (253, 386), (253, 134), (160, 134)],
         fill="#dddddd", lw=2.4)
    profile_labels(ax, "h", "b", 160, 360, 110, 410)
    text(ax, 376, 122, "tf", 13)
    text(ax, 290, 260, "tw", 13)
    return finish(fig)


def chs():
    fig, ax = canvas(560, 520)
    ax.add_patch(Circle((260, 270), 150, facecolor="#dddddd", edgecolor=INK, lw=2.4))
    ax.add_patch(Circle((260, 270), 126, facecolor="white", edgecolor=INK, lw=2.4))
    dim_h(ax, 110, 410, 80, "d")
    line(ax, [412, 440], [296, 330], lw=0.9)
    text(ax, 446, 336, "t", 13)
    return finish(fig)


def rhs():
    fig, ax = canvas(560, 520)
    box(ax, 140, 110, 240, 300, fill="#dddddd", lw=2.4)
    box(ax, 164, 134, 192, 252, fill="white", lw=2.4)
    profile_labels(ax, "h", "b", 140, 380, 110, 410)
    line(ax, [382, 410], [382, 410], lw=0.9)
    text(ax, 416, 416, "t", 13)
    return finish(fig)


def section_channel():
    fig, ax = canvas(560, 520)
    poly(ax, [(180, 110), (340, 110), (340, 132), (196, 132), (196, 388), (340, 388), (340, 410), (180, 410)], fill="#dddddd", lw=2.4)
    profile_labels(ax, "h", "b", 180, 340, 110, 410)
    text(ax, 356, 121, "tf", 13)
    text(ax, 210, 260, "tw", 13)
    return finish(fig)


def top_hat():
    fig, ax = canvas(620, 400)
    poly(ax, [(100, 110), (212, 110), (212, 238), (348, 238), (348, 110), (460, 110), (460, 122), (360, 122), (360, 250), (200, 250), (200, 122), (100, 122)],
         fill="#dddddd", lw=2.4)
    dim_v(ax, 70, 110, 250, "h")
    dim_h(ax, 200, 360, 280, "w")
    dim_h(ax, 100, 460, 70, "b")
    text(ax, 480, 116, "t", 13)
    return finish(fig)


# --- aec_facade_domain: curtain-wall details with one term highlighted -------------------------------------------

def curtain_wall_section(hl, name):
    """A vertical section through a unitised curtain wall at a floor-slab edge; the term `hl` is filled red."""
    fig, ax = canvas(820, 800)
    ax.set_ylim(170, 800)

    def tone(kind, default):
        return RED if kind == hl else default

    box(ax, 40, 400, 280, 90, hatch="..", lw=1.6)  # floor slab
    text(ax, 60, 515, "INTERIOR", 10)
    text(ax, 540, 600, "EXTERIOR", 10)
    box(ax, 320, 400, 136, 40, fill=tone("Firestop", "#bbbbbb"), hatch="xx", lw=1.4)
    for y0, h in [(312, 88), (440, 80)]:
        box(ax, 340, y0, 116, h, fill=tone("MineralWool", None), hatch="\\\\\\\\", lw=1.4)
    poly(ax, [(322, 300), (380, 300), (380, 312), (334, 312), (334, 400), (322, 400)], fill=tone("ShelfAngle", "#888888"), lw=1.4)
    poly(ax, [(296, 490), (296, 544), (410, 544), (410, 530), (310, 530), (310, 490)], fill=tone("Bracket", "#888888"), lw=1.4)
    for y0, h in [(520, 70), (250, 50)]:  # transoms
        box(ax, 410, y0, 100, h, fill=tone("Transom", "#dddddd"), lw=1.6)
        box(ax, 424, y0 + 14, 72, h - 28, fill="white", lw=1.2)
    box(ax, 460, 300, 8, 220, fill="#bbbbbb", lw=1.2)  # spandrel pane
    for x in (440, 472):  # double glazing unit
        box(ax, x, 596, 8, 170, fill=tone("DGU", "#cfe3f0"), lw=1.2)
    box(ax, 448, 596, 24, 8, fill=tone("DGU", "#666666"), lw=1.0)
    for x in (430, 480):
        box(ax, x, 590, 10, 14, fill=tone("Gasket", INK), lw=1.0)
    poly(ax, [(490, 590), (508, 590), (490, 614)], fill=tone("Sealant", "#444444"), lw=1.0)
    line(ax, [430, 445, 455, 465, 475, 490], [766, 774, 760, 774, 760, 768], lw=1.4)  # break line
    text(ax, 40, 222, "CURTAIN WALL SECTION AT SLAB EDGE", 12, "bold")
    box(ax, 40, 182, 16, 16, fill=RED, lw=1.0)
    text(ax, 66, 190, name, 12)
    return finish(fig)


def mullion_plan():
    fig, ax = canvas(820, 520)
    box(ax, 340, 190, 120, 200, fill=RED, lw=1.6)
    box(ax, 356, 206, 88, 168, fill="white", lw=1.2)
    box(ax, 372, 390, 56, 10, fill="#888888", lw=1.2)
    box(ax, 364, 400, 72, 12, fill="#888888", lw=1.2)
    for side in (-1, 1):  # a glazing unit each side of the mullion
        x0 = 340 - 280 if side < 0 else 460
        for y in (330, 362):
            box(ax, x0, y, 280, 8, fill="#cfe3f0", lw=1.2)
        sx = 316 if side < 0 else 460
        box(ax, sx, 338, 24, 24, fill="#666666", lw=1.0)
        gx = 330 if side < 0 else 460
        box(ax, gx, 322, 10, 24, fill=INK, lw=1.0)
        box(ax, gx, 354, 10, 24, fill=INK, lw=1.0)
    text(ax, 60, 470, "EXTERIOR", 10)
    text(ax, 60, 150, "INTERIOR", 10)
    text(ax, 60, 100, "CURTAIN WALL PLAN AT MULLION", 14, "bold")
    box(ax, 60, 52, 16, 16, fill=RED, lw=1.0)
    text(ax, 86, 60, "Mullion", 12)
    return finish(fig)


# --- adiro_facade_discipline: the components, layers and systems added in #87 --------------------------------------
# Generic geometry drawn from scratch: which parts a cover-capped curtain wall has and roughly where they sit is common
# knowledge of the trade; no manufacturer's drawing is traced or reproduced. The part an image is about is filled red,
# and the key under the title names it, as in the curtain-wall images above.
GLASS = "#cfe3f0"
STEEL = "#888888"
GREY = "#bbbbbb"
DARK = "#444444"


def _key(ax, x, y, title, name):
    """The title of a detail and, under it, the red key square with the name of the highlighted term."""
    text(ax, x, y, title, 12, "bold")
    box(ax, x, y - 40, 16, 16, fill=RED, lw=1.0)
    text(ax, x + 26, y - 32, name, 12)


def _tone(hl):
    """`tone(kinds, default)`: red when `kinds` (a name or a set of names) includes one of the highlighted parts `hl`."""
    marked = {hl} if isinstance(hl, str) else set(hl)
    return lambda kinds, default: RED if marked & ({kinds} if isinstance(kinds, str) else set(kinds)) else default


def capped_plan(hl, name):
    """A plan section at the mullion of a cover-capped curtain wall: rebate gaskets on the mullion face, the glazing units,
    outer glazing gaskets, the pressure plate screwed to the mullion nose through an isolator, and the cover cap."""
    tone = _tone(hl)
    fig, ax = canvas(820, 600)
    ax.set_ylim(0, 560)
    box(ax, 350, 150, 120, 180, fill=tone("CWFrameMember", "#dddddd"), lw=1.6)  # mullion
    box(ax, 366, 166, 88, 148, fill="white", lw=1.2)
    box(ax, 398, 330, 24, 58, fill=tone("CWFrameMember", "#dddddd"), lw=1.2)  # screw port of the mullion nose
    for left, right in ((60, 386), (434, 760)):  # a glazing unit each side: inner pane, spacer, outer pane
        box(ax, left, 345, right - left, 8, fill=GLASS, lw=1.2)
        box(ax, left, 377, right - left, 8, fill=GLASS, lw=1.2)
        sx = 362 if left < 400 else 434
        box(ax, sx, 353, 24, 24, fill="#666666", lw=1.0)
    for x in (356, 442):  # rebate gaskets between the mullion face and the inner pane
        box(ax, x, 330, 22, 15, fill=tone("RebateGasket", INK), lw=1.0)
    for x in (356, 442):  # outer glazing gaskets between the outer pane and the pressure plate
        box(ax, x, 385, 22, 15, fill=tone("Gasket", INK), lw=1.0)
    box(ax, 392, 388, 36, 12, fill=tone("Isolator", "#999999"), lw=1.0)  # thermal isolator
    box(ax, 340, 400, 140, 12, fill=tone({"Capped"}, STEEL), lw=1.2)  # pressure plate
    poly(ax, [(332, 396), (332, 446), (488, 446), (488, 396), (480, 396), (480, 438), (340, 438), (340, 396)],
         fill=tone({"Capping", "Capped"}, "#dddddd"), lw=1.2)  # cover cap
    box(ax, 406, 352, 8, 62, fill=tone("Screw", DARK), lw=0.8)  # screw through the plate into the port
    box(ax, 398, 412, 24, 6, fill=tone("Screw", DARK), lw=0.8)
    text(ax, 60, 500, "EXTERIOR", 10)
    text(ax, 60, 120, "INTERIOR", 10)
    _key(ax, 60, 72, "CAPPED CURTAIN WALL PLAN AT MULLION", name)
    return finish(fig)


def ssg_plan():
    """A plan at the mullion of structurally glazed units: the glass is bonded to the frame, with no cap outside."""
    fig, ax = canvas(820, 560)
    ax.set_ylim(0, 520)
    box(ax, 350, 150, 120, 180, fill="#dddddd", lw=1.6)
    box(ax, 366, 166, 88, 148, fill="white", lw=1.2)
    for left, right in ((60, 402), (418, 760)):
        box(ax, left, 350, right - left, 8, fill=GLASS, lw=1.2)
        box(ax, left, 382, right - left, 8, fill=GLASS, lw=1.2)
        box(ax, 378 if left < 400 else 418, 358, 24, 24, fill="#666666", lw=1.0)
    for x in (352, 438):  # structural silicone bonding the inner pane to the frame
        box(ax, x, 330, 30, 20, fill=RED, lw=1.0)
    box(ax, 402, 340, 16, 50, fill=DARK, lw=1.0)  # weather seal in the joint, flush with the outer face
    text(ax, 60, 450, "EXTERIOR", 10)
    text(ax, 60, 120, "INTERIOR", 10)
    _key(ax, 60, 72, "STRUCTURALLY GLAZED PLAN AT MULLION", "Structural silicone glazing (SSG)")
    return finish(fig)


def toggle_plan():
    """A plan at the mullion of toggle-glazed units: toggles engage a groove in the unit edge and are screwed to the frame."""
    fig, ax = canvas(820, 560)
    ax.set_ylim(0, 520)
    box(ax, 350, 150, 120, 180, fill="#dddddd", lw=1.6)
    box(ax, 366, 166, 88, 148, fill="white", lw=1.2)
    box(ax, 398, 330, 24, 40, fill="#dddddd", lw=1.2)
    for left, right in ((60, 392), (428, 760)):
        box(ax, left, 344, right - left, 8, fill=GLASS, lw=1.2)
        box(ax, left, 382, right - left, 8, fill=GLASS, lw=1.2)
        sx = 364 if left < 400 else 428
        box(ax, sx, 352, 28, 30, fill="#666666", lw=1.0)
        gx = 380 if left < 400 else 428
        box(ax, gx, 360, 12, 14, fill="white", lw=0.8)  # the groove in the edge of the unit
    for x in (356, 452):  # setting pads on the mullion face
        box(ax, x, 330, 12, 14, fill=INK, lw=0.8)
    poly(ax, [(382, 362), (438, 362), (438, 372), (382, 372)], fill=RED, lw=1.0)  # the toggle bar across the joint
    box(ax, 404, 330, 12, 42, fill=RED, lw=1.0)  # its stem, screwed into the mullion
    box(ax, 404, 382, 12, 8, fill=DARK, lw=0.8)  # the narrow sealed joint outside
    text(ax, 60, 450, "EXTERIOR", 10)
    text(ax, 60, 120, "INTERIOR", 10)
    _key(ax, 60, 72, "TOGGLE-GLAZED PLAN AT MULLION", "Toggle glazing retention")
    return finish(fig)


GASKET_PROFILES = ["OGasket", "PGasket", "PushIn", "SlideIn", "Wedge", "Channel", "Flipper"]


def gasket_profiles(hl, name):
    """The cross-sections of common gasket shapes side by side, each named under it; the term `hl` is filled red."""
    tone = _tone(hl)
    fig, ax = canvas(1020, 420)
    captions = ["O-gasket", "P-gasket", "Push-in", "Slide-in", "Wedge", "Channel", "Flipper"]
    for i, (kind, caption) in enumerate(zip(GASKET_PROFILES, captions)):
        cx = 90 + i * 140
        fill = tone(kind, DARK)
        if kind == "OGasket":
            ax.add_patch(Circle((cx, 230), 34, facecolor=fill, edgecolor=INK, lw=1.2))
            ax.add_patch(Circle((cx, 230), 20, facecolor="white", edgecolor=INK, lw=1.0))
        elif kind == "PGasket":
            box(ax, cx - 34, 180, 14, 84, fill=fill, lw=1.2)
            ax.add_patch(Circle((cx, 240), 30, facecolor=fill, edgecolor=INK, lw=1.2))
            ax.add_patch(Circle((cx, 240), 17, facecolor="white", edgecolor=INK, lw=1.0))
        elif kind == "PushIn":
            pts = [(cx - 34, 262), (cx + 34, 262), (cx + 34, 246), (cx + 6, 246)]
            for y in (232, 214, 196):  # barbs on the foot
                pts += [(cx + 6, y + 6), (cx + 16, y), (cx + 6, y - 2)]
            pts += [(cx + 6, 186), (cx - 6, 186)]
            for y in (196, 214, 232):
                pts += [(cx - 6, y - 2), (cx - 16, y), (cx - 6, y + 6)]
            pts += [(cx - 6, 246), (cx - 34, 246)]
            poly(ax, pts, fill=fill, lw=1.2)
        elif kind == "SlideIn":
            poly(ax, [(cx - 34, 262), (cx + 34, 262), (cx + 34, 246), (cx + 6, 246), (cx + 6, 212), (cx + 24, 212), (cx + 24, 192),
                      (cx - 24, 192), (cx - 24, 212), (cx - 6, 212), (cx - 6, 246), (cx - 34, 246)], fill=fill, lw=1.2)
        elif kind == "Wedge":
            poly(ax, [(cx - 22, 186), (cx + 2, 186), (cx + 22, 268), (cx - 22, 268)], fill=fill, lw=1.2)
        elif kind == "Channel":
            poly(ax, [(cx - 30, 186), (cx + 30, 186), (cx + 30, 274), (cx + 16, 274), (cx + 16, 200), (cx - 16, 200), (cx - 16, 274),
                      (cx - 30, 274)], fill=fill, lw=1.2)
            box(ax, cx - 10, 206, 20, 88, fill=GLASS, lw=1.0)  # the edge of a pane sitting in it
        else:  # Flipper
            box(ax, cx - 34, 186, 30, 34, fill=fill, lw=1.2)
            poly(ax, [(cx - 8, 220), (cx - 2, 220), (cx + 24, 262), (cx + 18, 266)], fill=fill, lw=1.2)  # the flap
            box(ax, cx + 24, 186, 10, 104, fill=GLASS, lw=1.0)  # the glass it presses against
        text(ax, cx, 150, caption, 11, ha="center")
    _key(ax, 20, 80, "GASKET PROFILES (CROSS-SECTIONS)", name)
    return finish(fig)


def cw_elevation(kind, hl, name):
    """A curtain-wall elevation over three floors. `kind` is 'stick', 'unitised' or 'semi'; `hl` names what is red:
    'frame' (every member), 'members' (one mullion and one transom), 'unit' (one unit, being placed), 'panels' (the
    prefabricated glazed panels) or 'wall' (the whole wall)."""
    fig, ax = canvas(820, 820)
    x0, x1, floors = 100, 700, (180, 420, 660)
    bays = [x0 + 150 * i for i in range(5)]
    whole = RED if hl == "wall" else None
    for y in floors:  # the slab edges behind the wall
        line(ax, [60, 740], [y, y], lw=1.0, ls="--")
    for y in floors:
        text(ax, 750, y, "slab edge", 9)
    if kind == "unitised":
        for i in range(4):
            for j, y in enumerate(floors[:2]):
                lift = 70 if (hl == "unit" and i == 2 and j == 1) else 0
                fill = RED if (hl == "unit" and i == 2 and j == 1) else (whole or "#dddddd")
                ux, uy = bays[i] + 3, y + 3 + lift
                box(ax, ux, uy, 144, 234, fill=fill, lw=1.4)
                box(ax, ux + 10, uy + 10, 124, 214, fill=GLASS, lw=1.0)
                line(ax, [ux + 10, ux + 134], [uy + 140, uy + 140], lw=1.0)
        line(ax, [bays[2] + 75, bays[2] + 75], [floors[1] + 320, floors[1] + 300], lw=1.0)  # lifting arrow
        if hl == "unit":
            poly(ax, [(bays[2] + 75, floors[1] + 350), (bays[2] + 65, floors[1] + 330), (bays[2] + 85, floors[1] + 330)], fill=INK)
        title = "UNITISED CURTAIN WALL ELEVATION"
    else:
        for i in range(4):
            for y in floors[:2]:
                for y0, h in ((y + 10, 140), (y + 160, 70)):
                    if kind == "semi":
                        box(ax, bays[i] + 12, y0, 126, h, fill=RED if hl == "panels" else (whole or "#dddddd"), lw=1.2)
                        box(ax, bays[i] + 20, y0 + 8, 110, h - 16, fill=GLASS, lw=1.0)
                    else:
                        box(ax, bays[i] + 6, y0, 138, h, fill=whole or GLASS, lw=1.0)
        frame = RED if hl in ("frame", "wall") else "#dddddd"
        for i, x in enumerate(bays):  # mullions, continuous over the floors
            box(ax, x - 6, floors[0], 12, floors[2] - floors[0], fill=RED if (hl == "members" and i == 1) else frame, lw=1.2)
        for i in range(4):  # transoms between the mullions
            for y in floors[:2]:
                for ty in (y, y + 150):
                    red = hl == "members" and i == 2 and ty == floors[0] + 150
                    box(ax, bays[i] + 6, ty - 5, 138, 10, fill=RED if red else frame, lw=1.0)
            box(ax, bays[i] + 6, floors[2] - 5, 138, 10, fill=frame, lw=1.0)
        title = "SEMI-UNITISED CURTAIN WALL ELEVATION" if kind == "semi" else "CURTAIN WALL ELEVATION"
    _key(ax, x0, 110, title, name)
    return finish(fig)


def window_elevation():
    """A wall with two punched windows, each a frame and its glazing set into an opening."""
    fig, ax = canvas(820, 640)
    box(ax, 80, 180, 660, 400, fill=GREY, hatch="..", lw=1.6)
    for x in (170, 470):
        box(ax, x, 280, 180, 220, fill=RED, lw=1.4)
        box(ax, x + 14, 294, 152, 192, fill=GLASS, lw=1.0)
        box(ax, x + 88, 294, 4, 192, fill=RED, lw=0.8)  # the frame's central member
        box(ax, x - 10, 266, 200, 14, fill="#dddddd", lw=1.2)  # the sill
    _key(ax, 80, 120, "ELEVATION OF A WALL WITH WINDOWS", name="Window system")
    return finish(fig)


def rainscreen_section(hl, name, backing="SFS"):
    """A vertical section through a rainscreen wall between two floors: lining, vapour control layer, backing wall,
    sheathing board, breather membrane, insulation, cavity with brackets and rails, and the cladding panels."""
    tone = _tone(hl)
    fig, ax = canvas(820, 820)
    for y in (150, 650):  # floor slabs
        box(ax, 40, y, 260, 60, hatch="..", lw=1.6)
    wall = tone({"BackingWall", backing}, "white")
    if backing == "Blockwork":
        box(ax, 230, 210, 70, 440, fill=wall, lw=1.4)
        for y in range(210, 650, 44):
            line(ax, [230, 300], [y, y], lw=0.8)
    elif backing == "TimberCassette":
        box(ax, 230, 210, 70, 440, fill=wall, lw=1.4, hatch="\\\\")
        for y in (210, 640):
            box(ax, 230, y, 70, 10, fill=tone({"BackingWall", backing}, "#dddddd"), lw=1.0)
    else:  # SFS: a light-gauge steel stud, seen side on
        box(ax, 230, 210, 70, 440, fill=wall, lw=1.4)
        for x in (238, 292):
            line(ax, [x, x], [210, 650], lw=0.9)
    box(ax, 210, 210, 12, 440, fill="#dddddd", lw=1.0)  # plasterboard lining
    box(ax, 222, 210, 8, 440, fill=tone("VCL", DARK), lw=0.6)  # vapour control layer
    box(ax, 300, 210, 12, 440, fill=tone("Board", "#dddddd"), lw=1.0)  # sheathing board
    box(ax, 312, 210, 8, 440, fill=tone("BreatherMembrane", DARK), lw=0.6)  # breather membrane
    box(ax, 320, 210, 76, 440, fill=tone("Insulation", None), hatch="\\\\\\\\", lw=1.2)  # insulation
    box(ax, 320, 640, 104, 18, fill=tone("CavityBarrier", "#666666"), lw=1.0)  # cavity barrier, open to the cavity's air
    for y in (300, 520):  # helping-hand brackets: fixed to the wall, holding the rail off it
        poly(ax, [(300, y - 16), (308, y - 16), (308, y), (412, y), (412, y + 10), (300, y + 10)],
             fill=tone({"HelpingHandBracket", "RainscreenSystem"}, STEEL), lw=1.0)
    box(ax, 412, 220, 12, 410, fill=tone({"Rail", "RainscreenSystem"}, STEEL), lw=1.0)  # vertical rail
    for y0, h in ((214, 206), (428, 206)):  # cladding panels with an open joint between them
        box(ax, 436, y0, 16, h, fill=tone("RainscreenSystem", GREY), lw=1.2)
    poly(ax, [(300, 202), (308, 202), (308, 290), (300, 290)], fill=tone("WaterproofingMembrane", DARK), lw=0.6)  # at the foot,
    poly(ax, [(300, 202), (300, 194), (420, 194), (420, 202)], fill=tone("WaterproofingMembrane", DARK), lw=0.6)  # over the slab
    text(ax, 60, 740, "INTERIOR", 10)
    text(ax, 480, 740, "EXTERIOR", 10)
    _key(ax, 40, 100, "RAINSCREEN WALL SECTION", name)
    return finish(fig)


def precast_section(hl, name, thin=False):
    """A vertical section through a precast facade panel hung on the slab edge: a dead-load bracket bolted to a cast-in
    channel carries it, and a restraint bracket at the slab above holds it against wind."""
    tone = _tone(hl)
    fig, ax = canvas(820, 780)
    for y in (360, 660):
        box(ax, 40, y, 290, 70, hatch="..", lw=1.6)
    panel = tone({"PrecastSystem", "UHPC"}, "#dddddd")
    if thin:  # a thin skin, stiffened by ribs where the brackets hold it
        box(ax, 446, 200, 24, 540, fill=panel, hatch="..", lw=1.4)
        for y0 in (430, 680):
            box(ax, 414, y0, 32, 32, fill=panel, hatch="..", lw=1.4)
        support, restraint = 414, 414
    else:  # a solid panel with a nib on its back that sits on the bracket
        box(ax, 420, 200, 80, 540, fill=panel, hatch="..", lw=1.4)
        box(ax, 380, 430, 40, 32, fill=panel, hatch="..", lw=1.4)
        support, restraint = 380, 420
    for y in (374, 676):  # cast-in channels in the slab edges
        poly(ax, [(314, y), (330, y), (330, y + 42), (314, y + 42), (314, y + 34), (322, y + 34), (322, y + 8), (314, y + 8)],
             fill=tone("CastInChannel", DARK), lw=1.0)
    poly(ax, [(330, 370), (344, 370), (344, 416), (support, 416), (support, 430), (330, 430)], fill=tone("DeadLoadBracket", STEEL), lw=1.2)
    box(ax, 330, 690, restraint - 330, 14, fill=tone("PrecastRestraintBracket", STEEL), lw=1.2)
    for y in (395, 697):  # bolts into the channels
        box(ax, 318, y - 3, 34, 6, fill=DARK, lw=0.6)
    text(ax, 60, 470, "INTERIOR", 10)
    text(ax, 560, 470, "EXTERIOR", 10)
    _key(ax, 40, 150, "PRECAST FACADE PANEL SECTION", name)
    return finish(fig)


def welded_bolt():
    """A bracket fixed with a nut to a threaded stud welded to the flange of a steel edge beam."""
    fig, ax = canvas(760, 640)
    poly(ax, [(160, 300), (560, 300), (560, 322), (372, 322), (372, 440), (560, 440), (560, 462), (160, 462), (160, 440),
              (348, 440), (348, 322), (160, 322)], fill="#dddddd", lw=1.6)  # steel beam, in section
    box(ax, 470, 462, 12, 100, fill=RED, lw=1.0)  # the threaded stud, welded to the top flange
    for x, side in ((470, -1), (482, 1)):  # its fillet weld
        poly(ax, [(x, 462), (x + 10 * side, 462), (x, 472)], fill=RED, lw=0.8)
    box(ax, 400, 500, 200, 12, fill=STEEL, lw=1.2)  # the bracket plate, over the stud
    box(ax, 460, 512, 32, 16, fill=DARK, lw=1.0)  # the nut
    _key(ax, 160, 240, "BRACKET ON A STEEL EDGE BEAM", "Welded bolt")
    return finish(fig)


def fin_plan():
    """A plan of a glazed facade with shading fins projecting from its mullions."""
    fig, ax = canvas(860, 520)
    for i in range(5):
        x = 100 + 160 * i
        if i < 4:
            box(ax, x + 6, 250, 148, 10, fill=GLASS, lw=1.0)
        box(ax, x - 6, 236, 12, 36, fill="#dddddd", lw=1.2)
        poly(ax, [(x - 5, 272), (x + 5, 272), (x + 40, 420), (x + 30, 422)], fill=RED, lw=1.2)
    text(ax, 100, 460, "EXTERIOR", 10)
    text(ax, 100, 200, "INTERIOR", 10)
    _key(ax, 100, 150, "FACADE PLAN WITH SHADING FINS", "Fin")
    return finish(fig)


def louvre_section():
    """A vertical section through a louvre: angled blades in a frame let air through and shed rain."""
    fig, ax = canvas(700, 820)
    box(ax, 300, 180, 160, 14, fill="#dddddd", lw=1.4)
    box(ax, 300, 676, 160, 14, fill="#dddddd", lw=1.4)
    for i in range(8):
        y = 214 + 58 * i
        poly(ax, [(320, y + 40), (328, y + 48), (440, y + 6), (432, y)], fill=RED, lw=1.0)
    text(ax, 120, 430, "INTERIOR", 10)
    text(ax, 500, 430, "EXTERIOR", 10)
    _key(ax, 120, 120, "LOUVRE SECTION", "Louvre")
    return finish(fig)


def removed_placeholder(version):
    """The notice served at the address of a taken-down image: an old release shows it in place of the image (#154)."""
    fig, ax = canvas(640, 300)
    ax.add_patch(Rectangle((10, 10), 620, 280, fill=False, edgecolor=INK, lw=2.0, ls="--"))
    box(ax, 50, 120, 120, 130, lw=2.0)  # an image frame, crossed out
    line(ax, [50, 170], [120, 250], lw=1.6)
    line(ax, [50, 170], [250, 120], lw=1.6)
    text(ax, 200, 225, "IMAGE REMOVED", 21, "bold")
    text(ax, 200, 180, f"Removed after v{version}.", 14)
    text(ax, 200, 145, "No replacement image is available.", 14)
    text(ax, 50, 60, "This example image was taken down.", 11)
    return finish(fig)


# --- drawings, sheets and layouts (#177) --------------------------------------------------------------------------
def _mini(ax, kind, x, y, w, h):
    """A small drawing of `kind` ('plan', 'section' or 'detail'), fitted into the region and centred in it."""
    s = min(w / 480, h / 300)
    ox, oy = x + (w - 480 * s) / 2, y + (h - 300 * s) / 2

    def X(v):
        return ox + v * s

    def Y(v):
        return oy + v * s

    def lw(v):
        return max(0.8, v * s)

    if kind == "plan":
        box(ax, X(70), Y(30), 320 * s, 190 * s, lw=lw(3.0))
        line(ax, [X(230), X(230)], [Y(30), Y(220)], lw=lw(2.0))
        line(ax, [X(70), X(230)], [Y(130), Y(130)], lw=lw(2.0))
        for xx, label in zip((70, 230, 390), "ABC"):
            bubble(ax, X(xx), Y(262), label, 13 * s, max(6, 9 * s))
    elif kind == "section":
        for yy in (30, 140, 250):  # slabs
            box(ax, X(110), Y(yy), 240 * s, 14 * s, fill="#bbbbbb", lw=lw(1.2))
        for xx in (110, 336):  # walls
            box(ax, X(xx), Y(30), 14 * s, 234 * s, lw=lw(1.2), hatch="xxx")
    else:
        box(ax, X(20), Y(30), 140 * s, 200 * s, lw=lw(1.6), hatch="..")
        box(ax, X(160), Y(30), 90 * s, 200 * s, lw=lw(1.4), hatch="\\\\\\\\")
        box(ax, X(250), Y(30), 40 * s, 200 * s, lw=lw(1.6), hatch="++")
        for yy, label in [(190, "Facing brick"), (130, "Insulation"), (70, "Concrete wall")]:
            line(ax, [X(270), X(340)], [Y(yy), Y(yy)], lw=lw(0.9))
            text(ax, X(350), Y(yy), label, max(6, 11 * s))


def _layout_region(ax, name, kind, x, y, w, h):
    """One layout: a dashed region with its name tag, holding a drawing of `kind`."""
    line(ax, [x, x + w, x + w, x, x], [y, y, y + h, y + h, y], lw=1.6, ls="--")
    box(ax, x, y + h - 32, 130, 32, lw=1.2, fill="#dddddd")
    text(ax, x + 65, y + h - 16, name, 11, "bold", "center")
    text(ax, x + 145, y + h - 16, kind, 11)
    _mini(ax, kind, x, y, w, h - 40)


def _sheet(title, number):
    """A drawing sheet with its border and title-block column; the layouts are drawn by the caller."""
    fig, ax = canvas(1100, 790)
    box(ax, 10, 10, 1080, 770, lw=2.4)
    box(ax, 30, 30, 1040, 730, lw=1.2)
    line(ax, [880, 880], [30, 760], lw=1.4)  # title block column
    text(ax, 975, 722, "EXAMPLE STUDIO", 13, "bold", "center")
    for y, label, value in [(640, "PROJECT", "Sample Project"), (560, "SHEET TITLE", title), (140, "DRAWING NUMBER", number)]:
        line(ax, [880, 1070], [y + 38, y + 38], lw=0.9)
        text(ax, 890, y + 22, label, 8)
        text(ax, 890, y - 8, value, 11, "bold")
    return fig, ax


def sheet_one_layout():
    fig, ax = _sheet("ONE LAYOUT", "EX-A-100")
    _layout_region(ax, "LAYOUT 1", "plan", 50, 50, 810, 710)
    return finish(fig)


def sheet_six_layouts():
    fig, ax = _sheet("SIX LAYOUTS", "EX-A-103")
    for name, kind, x, y, w, h in [
        ("LAYOUT 1", "plan", 50, 420, 500, 340), ("LAYOUT 2", "section", 570, 420, 290, 340),
        ("LAYOUT 3", "detail", 50, 50, 250, 350), ("LAYOUT 4", "detail", 320, 50, 250, 350),
        ("LAYOUT 5", "plan", 590, 230, 270, 170), ("LAYOUT 6", "detail", 590, 50, 270, 160),
    ]:
        _layout_region(ax, name, kind, x, y, w, h)
    return finish(fig)


def _single_layout(number, kind):
    fig, ax = canvas(600, 420)
    _layout_region(ax, f"LAYOUT {number}", kind, 20, 20, 560, 380)
    return finish(fig)


def layout_plan():
    return _single_layout(1, "plan")


def layout_section():
    return _single_layout(2, "section")


def layout_detail():
    return _single_layout(3, "detail")


# --- reference expressions and their occurrences (#164) ------------------------------------------------------------
MONO = "DejaVu Sans Mono"


def _expression(note, marked, caption, colour=INK):
    """A drawing note in a fixed-width face with dashed boxes round the parts `marked` ((start, length) in characters)."""
    size = 24
    cw = size * 100 / 72 * 0.602  # one character, in drawing units: points to pixels at 100 dpi, times the face's advance
    x0, y0 = 40, 140
    fig, ax = canvas(900, 240)
    text(ax, x0, y0, note, size, family=MONO)
    for start, length in marked:
        ax.add_patch(Rectangle((x0 + start * cw - 2, y0 - 26), length * cw + 4, 52, fill=False, edgecolor=colour, lw=1.8, ls="--"))
    text(ax, x0, 60, caption, 15, "bold")
    return finish(fig)


NOTE = "SEE 1, 3, 5 & 7/S601 FOR TYPICAL DETAIL"
EXPRESSION = NOTE.index("1, 3, 5")


def inline_layout_drawing_reference(colour=INK):
    return _expression(NOTE, [(EXPRESSION, len("1, 3, 5 & 7/S601"))], "Inline Layout and Drawing Reference", colour)


def standalone_drawing_reference(colour=INK):
    return _expression("SEE S601 FOR TYPICAL DETAIL", [(4, len("S601"))], "Standalone Drawing Reference", colour)


def inline_layout_sheet_reference():  # the released picture of the old IRI, which an archived release still names
    return _expression(NOTE, [(EXPRESSION, len("1, 3, 5 & 7/S601"))], "Inline layout and sheet reference")


def standalone_sheet_reference():  # the released picture of the old IRI, which an archived release still names
    return _expression("SEE S601 FOR TYPICAL DETAIL", [(4, len("S601"))], "Standalone sheet reference")


def drawing_identifier_mention(colour=INK):
    return _expression(NOTE, [(NOTE.index("S601"), len("S601"))], "Drawing identifier mention", colour)


def layout_identifier_mention(colour=INK):
    return _expression(NOTE, [(NOTE.index(n, EXPRESSION), 1) for n in ("1", "3", "5", "7")], "Layout identifier mention", colour)


# --- adiro_drawing_symbology: the varieties of each reference form (#269) ------------------------------------------
# Drawn after the shapes that real drawings use (marker geometry, notes, tables, match lines); every number and word
# is fictional, and nothing is traced from a real drawing. The part an image is about is boxed in red.
HIGHLIGHT = "#d62728"

def _mark(ax, artist, start=0, length=None):
    """A dashed box round characters `start`..`start + length` of a text `artist` in the fixed-width face (all of it by default)."""
    fig = ax.figure
    extent = artist.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
    n = len(artist.get_text())
    length = n - start if length is None else length
    cw = extent.width / n
    x, y = extent.x0 + start * cw, extent.y0
    ax.add_patch(Rectangle((x - 3, y - 4), length * cw + 6, extent.height + 8, fill=False, edgecolor=HIGHLIGHT, lw=2.0, ls="--"))


def _mono(ax, x, y, s, size=18, ha="left", rotation=0):
    return ax.text(x, y, s, fontsize=size, ha=ha, va="center", color=INK, family=MONO, rotation=rotation)


def _mark_in(ax, artist, part):
    """A dashed box round the first occurrence of `part` in a fixed-width text `artist`."""
    _mark(ax, artist, artist.get_text().index(part), len(part))


def _ref_bubble(ax, x, y, top, bottom, r=34, size=13):
    """The split bubble of a reference marker: the layout number above the line, the drawing number below (or none)."""
    ax.add_patch(Circle((x, y), r, facecolor="white", edgecolor=INK, lw=1.6, zorder=3))
    ax.plot([x - r, x + r], [y, y], color=INK, lw=1.2, zorder=4)
    upper = ax.text(x, y + r * 0.45, top, fontsize=size + 2, ha="center", va="center", color=INK, zorder=5)
    lower = ax.text(x, y - r * 0.47, bottom, fontsize=size - 2, ha="center", va="center", color=INK, zorder=5) if bottom else None
    return upper, lower


def _caption(ax, x, y, s):
    text(ax, x, y, s, 15, "bold")


def reference_symbol_overview():
    """The three common markers of ReferenceSymbol_01, redrawn: the arrows are wedges on the bubble, pointing outwards."""
    fig, ax = canvas(1100, 380)
    x, y, r = 90, 220, 38  # section marker: the arrow is perpendicular to the cutting line, in the direction of view
    poly(ax, [(x - r, y), (x + r, y), (x, y + r + 36)], fill=INK)
    _ref_bubble(ax, x, y, "1", "A-301", r=r, size=14)
    line(ax, [x + r, 330], [y, y], lw=3.0, ls="-.")
    ax.add_patch(Circle((520, 220), 85, fill=False, edgecolor=INK, lw=1.6, ls="--"))  # detail marker: ringed area and bubble
    box(ax, 480, 195, 80, 50, lw=1.4, hatch="////")
    _ref_bubble(ax, 740, 300, "3", "A-501", r=r, size=14)
    line(ax, [592, 702], [275, 296], lw=1.2)
    x = 960  # elevation marker: the arrow points away from the bubble, towards the face it shows
    poly(ax, [(x, y + r), (x, y - r), (x + r + 36, y)], fill=INK)
    _ref_bubble(ax, x, y, "2", "A-201", r=r, size=14)
    for cx, label in [(220, "SECTION MARKER"), (630, "DETAIL MARKER"), (990, "ELEVATION MARKER")]:
        text(ax, cx, 70, label, 12, "bold", "center")
    return finish(fig)


def section_marker_on_cutting_line():
    fig, ax = canvas(900, 360)
    for x in (300, 330, 570, 600):  # two walls the section cuts through
        line(ax, [x, x], [80, 300], lw=1.0)
    line(ax, [142, 758], [190, 190], lw=3.0, ls="-.")
    for x in (100, 800):  # a bubble at each end, its arrow showing the direction of view
        poly(ax, [(x - 42, 190), (x + 42, 190), (x, 190 - 42 - 32)], fill=INK)
        _ref_bubble(ax, x, 190, "4", "A-310", r=42, size=15)
    _caption(ax, 40, 40, "Section marker on its cutting line")
    return finish(fig)


def elevation_marker():
    fig, ax = canvas(700, 360)
    box(ax, 120, 250, 460, 26, hatch="////")  # the wall the elevation looks at
    x, y, r = 350, 150, 36
    poly(ax, [(x - r - 24, y), (x + r + 24, y), (x, y + r + 26)], fill=INK)
    _ref_bubble(ax, x, y, "2", "A-401", r=r)
    _caption(ax, 40, 40, "Elevation marker")
    return finish(fig)


def interior_elevation_marker():
    fig, ax = canvas(700, 460)
    box(ax, 170, 100, 360, 310, lw=2.4)  # the room whose four walls are elevated
    x, y, big, r = 350, 255, 82, 44
    poly(ax, [(x, y + big), (x + big, y), (x, y - big), (x - big, y)], fill=INK)
    ax.add_patch(Circle((x, y), r + 4, facecolor="white", edgecolor=INK, lw=1.6, zorder=3))
    ax.text(x, y, "A-420", fontsize=14, ha="center", va="center", color=INK, zorder=5)
    for dx, dy, n in [(0, 1, "1"), (1, 0, "2"), (0, -1, "3"), (-1, 0, "4")]:  # one layout number per wall
        text(ax, x + dx * (big + 18), y + dy * (big + 18), n, 15, "bold", "center")
    _caption(ax, 40, 40, "Interior elevation marker")
    return finish(fig)


def detail_marker_with_leader():
    fig, ax = canvas(760, 400)
    box(ax, 110, 190, 260, 30, hatch="////")  # a slab edge and the angle the detail enlarges
    box(ax, 340, 120, 30, 70, lw=1.4)
    ax.add_patch(Circle((330, 200), 95, fill=False, edgecolor=INK, lw=1.6, ls="--"))
    line(ax, [397, 560], [267, 290], lw=1.2)
    _ref_bubble(ax, 596, 296, "7", "A-520", r=36)
    _caption(ax, 40, 40, "Detail marker with leader")
    return finish(fig)


def same_drawing_marker():
    fig, ax = canvas(900, 360)
    for x in (330, 570):
        line(ax, [x, x], [80, 300], lw=1.0)
    line(ax, [130, 770], [190, 190], lw=3.0, ls="-.")
    for x in (100, 800):  # the target is on this drawing, so the bubble prints the layout letter only
        poly(ax, [(x - 30, 190), (x + 30, 190), (x, 190 - 30 - 28)], fill=INK)
        ax.add_patch(Circle((x, 190), 30, facecolor="white", edgecolor=INK, lw=1.6, zorder=3))
        ax.text(x, 190, "B", fontsize=15, ha="center", va="center", color=INK, zorder=5)
    _caption(ax, 40, 40, "Same-drawing marker: no drawing number")
    return finish(fig)


def standalone_match_line():
    fig, ax = canvas(900, 330)
    line(ax, [60, 840], [180, 180], lw=3.4, ls="-.")
    _mark_in(ax, _mono(ax, 60, 222, "MATCH LINE - SEE A-102"), "A-102")
    _mono(ax, 60, 140, "MATCH LINE - SEE A-101")
    _caption(ax, 60, 50, "Standalone reference at a match line")
    return finish(fig)


def standalone_legend():
    fig, ax = canvas(900, 330)
    box(ax, 40, 90, 820, 200, lw=1.6)
    line(ax, [40, 860], [250, 250], lw=1.2)
    _mono(ax, 60, 270, "SYMBOL LEGEND", 16)
    line(ax, [70, 250], [170, 170], lw=3.4, ls="-.")
    _mark_in(ax, _mono(ax, 120, 202, "A-102", 14), "A-102")
    _mono(ax, 120, 140, "A-101", 14)
    _mono(ax, 290, 186, "MATCH LINE: CONTINUES ON THE", 14)
    _mono(ax, 290, 158, "DRAWING NAMED ON EACH SIDE", 14)
    _caption(ax, 40, 50, "Standalone reference in a legend")
    return finish(fig)


def standalone_general_notes():
    fig, ax = canvas(980, 330)
    _mono(ax, 40, 280, "GENERAL NOTES", 18)
    line(ax, [40, 250], [262, 262], lw=1.4)
    _mono(ax, 40, 225, "1. DIMENSIONS ARE IN MILLIMETRES.", 16)
    _mark_in(ax, _mono(ax, 40, 190, "2. SEE A-001 FOR ABBREVIATIONS.", 16), "A-001")
    _mono(ax, 40, 155, "3. DO NOT SCALE FROM THIS DRAWING.", 16)
    _caption(ax, 40, 80, "Standalone reference in general notes")
    return finish(fig)


def _table(ax, x, top, widths, rows, h=36, size=14, marked=None):
    """A ruled table; `marked` is the (row, column) of the cell whose text is boxed."""
    width = sum(widths)
    for i in range(len(rows) + 1):
        line(ax, [x, x + width], [top - i * h, top - i * h], lw=1.6 if i in (0, 1, len(rows)) else 0.9)
    edges = [x]
    for w in widths:
        edges.append(edges[-1] + w)
    for e in edges:
        line(ax, [e, e], [top, top - len(rows) * h], lw=1.2)
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            artist = _mono(ax, edges[j] + 10, top - i * h - h / 2, cell, size)
            if marked == (i, j):
                _mark(ax, artist)


def standalone_schedule():
    fig, ax = canvas(900, 330)
    rows = [("DOOR", "SIZE", "FRAME", "SEE"), ("D01", "900 x 2100", "F1", "A-610"), ("D02", "1000 x 2100", "F2", "A-611"),
            ("D03", "900 x 2100", "F1", "A-610")]
    _table(ax, 40, 280, [110, 220, 110, 130], rows, marked=(2, 3))
    _caption(ax, 40, 70, "Standalone reference in a schedule")
    return finish(fig)


def standalone_drawing_index():
    fig, ax = canvas(900, 370)
    rows = [("NUMBER", "TITLE"), ("A-001", "NOTES AND SYMBOLS"), ("A-101", "GROUND FLOOR PLAN"), ("A-102", "FIRST FLOOR PLAN"),
            ("A-301", "SECTIONS")]
    _table(ax, 40, 320, [130, 330], rows, marked=(3, 0))
    _caption(ax, 40, 90, "Standalone reference in a drawing index")
    return finish(fig)


def standalone_continuation_note():
    fig, ax = canvas(900, 330)
    line(ax, [60, 420], [230, 230], lw=2.0)  # a pipe run, broken where it leaves this drawing
    line(ax, [60, 420], [216, 216], lw=2.0)
    line(ax, [420, 432, 410, 422], [240, 226, 220, 206], lw=1.4)
    line(ax, [400, 470], [216, 160], lw=1.0)
    _mono(ax, 478, 172, "INCOMING SERVICE", 16)
    _mark_in(ax, _mono(ax, 478, 142, "(SEE M-201 FOR", 16), "M-201")
    _mono(ax, 478, 112, " CONTINUATION)", 16)
    _caption(ax, 60, 50, "Standalone reference: \"for continuation\" note")
    return finish(fig)


def inline_single_pair():
    note = "BRACKET FIXING AS DETAIL 4/A-520"
    return _expression(note, [(note.index("4/A-520"), len("4/A-520"))], "Inline reference: a single layout and drawing", HIGHLIGHT)


def _marker_mention(upper_marked, caption):
    fig, ax = canvas(560, 340)
    upper, lower = _ref_bubble(ax, 280, 200, "4", "A-310", r=80, size=28)
    artist = upper if upper_marked else lower
    extent = artist.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
    ax.add_patch(Rectangle((extent.x0 - 5, extent.y0 - 5), extent.width + 10, extent.height + 10, fill=False, edgecolor=HIGHLIGHT,
                           lw=2.2, ls="--", zorder=6))
    _caption(ax, 40, 50, caption)
    return finish(fig)


def drawing_identifier_mention_in_marker():
    return _marker_mention(False, "Drawing identifier mention in a marker")


def layout_identifier_mention_in_marker():
    return _marker_mention(True, "Layout identifier mention in a marker")


METADATA = {
    "Titleblock_01.png": titleblock_side,
    "Titleblock_02.png": titleblock_strip,
    "RevisionTable_01.png": revision_table,
    "Legend_01.png": legend,
    "Plan_01.png": plan,
    "Section_01.png": section,
    "Elevation_01.png": elevation,
    "Detail_01.png": detail,
    "Table_01.png": table,
    "TextualNote_01.png": textual_note,
    "KeyPlan_01.png": key_plan,
    "Perspective_01.png": perspective,
    "Layout_02.png": layout_plan,
    "Layout_03.png": layout_section,
    "Layout_04.png": layout_detail,
    "DrawingSheet_01.png": sheet_one_layout,
    "DrawingSheet_02.png": layout,  # the sheet with three layouts, which Layout_01.png has always shown
    "DrawingSheet_03.png": sheet_six_layouts,
}

# Images that no current term links but that an earlier release names, so their address must keep answering with
# the same picture ("a released version never changes", docs/contribute/example-images.md). Still drawn, so a
# regeneration reproduces them.
ARCHIVED = {  # module -> {file name -> function returning the PNG bytes}; the aec_* folders keep what their releases named (#171)
    "aec_drawing_metadata": {"Layout_01.png": layout},
    # The reference terms moved to adiro_drawing_symbology (#277); the files that adiro_drawing_metadata 7.0.x names stay.
    "adiro_drawing_metadata": {
        "InlineLayoutSheetReference_01.png": inline_layout_sheet_reference,
        "StandaloneSheetReference_01.png": standalone_sheet_reference,
        "DrawingIdentifierMention_01.png": drawing_identifier_mention,
        "LayoutIdentifierMention_01.png": layout_identifier_mention,
    },
}

COMMON_SYMBOLS = {  # adiro_common_symbols 5.0.x (#281): the folder stays, because the released versions name these three files
    "Dimension_01.png": dimension,
    "Grid_01.png": grid,
    "ReferenceSymbol_01.png": reference_symbol,
}

DRAWING_SYMBOLOGY = {
    **{name: draw for name, draw in COMMON_SYMBOLS.items() if name != "ReferenceSymbol_01.png"},  # _02 redraws it (#269)
    # #269: each term links a redrawing of its _01 as _02 (red boxes, outward arrows), then the varieties of its form;
    # the _01 files that adiro_drawing_symbology 6.0.0 names stay drawn under ARCHIVED
    "ReferenceSymbol_02.png": reference_symbol_overview,
    "ReferenceSymbol_03.png": section_marker_on_cutting_line,
    "ReferenceSymbol_04.png": elevation_marker,
    "ReferenceSymbol_05.png": interior_elevation_marker,
    "ReferenceSymbol_06.png": detail_marker_with_leader,
    "ReferenceSymbol_07.png": same_drawing_marker,
    "StandaloneDrawingReference_02.png": lambda: standalone_drawing_reference(HIGHLIGHT),
    "StandaloneDrawingReference_03.png": standalone_match_line,
    "StandaloneDrawingReference_04.png": standalone_legend,
    "StandaloneDrawingReference_05.png": standalone_general_notes,
    "StandaloneDrawingReference_06.png": standalone_schedule,
    "StandaloneDrawingReference_07.png": standalone_drawing_index,
    "StandaloneDrawingReference_08.png": standalone_continuation_note,
    "InlineLayoutDrawingReference_02.png": lambda: inline_layout_drawing_reference(HIGHLIGHT),
    "InlineLayoutDrawingReference_03.png": inline_single_pair,
    "DrawingIdentifierMention_02.png": lambda: drawing_identifier_mention(HIGHLIGHT),
    "DrawingIdentifierMention_03.png": drawing_identifier_mention_in_marker,
    "LayoutIdentifierMention_02.png": lambda: layout_identifier_mention(HIGHLIGHT),
    "LayoutIdentifierMention_03.png": layout_identifier_mention_in_marker,
}

DOMAIN_COMMON = {
    "ISection_01.png": i_section,
    "CHS_01.png": chs,
    "RHS_01.png": rhs,
    "SectionChannel_01.png": section_channel,
    "TopHat_01.png": top_hat,
}

FACADE_RELEASED = {  # the nine images adiro_facade_domain's final release names (archived below, unchanged)
    "DGU_01.png": lambda: curtain_wall_section("DGU", "Double glazing unit (DGU)"),
    "MineralWool_01.png": lambda: curtain_wall_section("MineralWool", "Mineral wool insulation"),
    "Transom_01.png": lambda: curtain_wall_section("Transom", "Transom"),
    "Gasket_01.png": lambda: curtain_wall_section("Gasket", "Gasket"),
    "Sealant_01.png": lambda: curtain_wall_section("Sealant", "Sealant"),
    "Bracket_01.png": lambda: curtain_wall_section("Bracket", "Bracket"),
    "ShelfAngle_01.png": lambda: curtain_wall_section("ShelfAngle", "Shelf angle"),
    "Firestop_01.png": lambda: curtain_wall_section("Firestop", "Firestop"),
    "Mullion_01.png": mullion_plan,
}

FACADE = {
    **FACADE_RELEASED,
    # #87: one image for each class a drawing can show
    "RebateGasket_01.png": lambda: capped_plan("RebateGasket", "Rebate gasket"),
    "Capping_01.png": lambda: capped_plan("Capping", "Capping (cover cap)"),
    "Capped_01.png": lambda: capped_plan("Capped", "Capped glazing retention: pressure plate and cap"),
    "Screw_01.png": lambda: capped_plan("Screw", "Screw"),
    "SSG_01.png": ssg_plan,
    "Toggle_01.png": toggle_plan,
    "OGasket_01.png": lambda: gasket_profiles("OGasket", "O-gasket"),
    "PGasket_01.png": lambda: gasket_profiles("PGasket", "P-gasket"),
    "HollowGasketShape_01.png": lambda: gasket_profiles({"OGasket", "PGasket"}, "Hollow gasket shapes"),
    "SolidGasketShape_01.png": lambda: gasket_profiles({"PushIn", "SlideIn", "Wedge"}, "Solid gasket shapes"),
    "PushIn_01.png": lambda: gasket_profiles("PushIn", "Push-in gasket"),
    "SlideIn_01.png": lambda: gasket_profiles("SlideIn", "Slide-in gasket"),
    "Wedge_01.png": lambda: gasket_profiles("Wedge", "Wedge gasket"),
    "Channel_01.png": lambda: gasket_profiles("Channel", "Channel gasket"),
    "Flipper_01.png": lambda: gasket_profiles("Flipper", "Flipper gasket"),
    "CurtainWallSystem_01.png": lambda: cw_elevation("stick", "wall", "Curtain wall system"),
    "StickCurtainWall_01.png": lambda: cw_elevation("stick", "frame", "Stick curtain wall: frame built from mullions and transoms"),
    "CWFrameMember_01.png": lambda: cw_elevation("stick", "members", "Curtain-wall frame members (a mullion and a transom)"),
    "UnitisedCurtainWall_01.png": lambda: cw_elevation("unitised", "unit", "Unitised curtain wall: one unit being placed"),
    "SemiUnitisedCurtainWall_01.png": lambda: cw_elevation("semi", "panels", "Semi-unitised: prefabricated panels in a stick frame"),
    "WindowSystem_01.png": window_elevation,
    "RainscreenSystem_01.png": lambda: rainscreen_section("RainscreenSystem", "Rainscreen: cladding, rails and brackets"),
    "Rail_01.png": lambda: rainscreen_section("Rail", "Rail"),
    "HelpingHandBracket_01.png": lambda: rainscreen_section("HelpingHandBracket", "Helping-hand bracket"),
    "BackingWall_01.png": lambda: rainscreen_section("BackingWall", "Backing wall"),
    "SFS_01.png": lambda: rainscreen_section("SFS", "SFS backing wall"),
    "Blockwork_01.png": lambda: rainscreen_section("Blockwork", "Blockwork backing wall", backing="Blockwork"),
    "TimberCassette_01.png": lambda: rainscreen_section("TimberCassette", "Timber cassette backing wall", backing="TimberCassette"),
    "VCL_01.png": lambda: rainscreen_section("VCL", "Vapour control layer (VCL)"),
    "BreatherMembrane_01.png": lambda: rainscreen_section("BreatherMembrane", "Breather membrane"),
    "WaterproofingMembrane_01.png": lambda: rainscreen_section("WaterproofingMembrane", "Waterproofing membrane"),
    "Insulation_01.png": lambda: rainscreen_section("Insulation", "Insulation"),
    "CavityBarrier_01.png": lambda: rainscreen_section("CavityBarrier", "Cavity barrier"),
    "Board_01.png": lambda: rainscreen_section("Board", "Sheathing board"),
    "PrecastSystem_01.png": lambda: precast_section("PrecastSystem", "Precast facade panel"),
    "UHPC_01.png": lambda: precast_section("UHPC", "UHPC panel: thin skin with edge ribs", thin=True),
    "DeadLoadBracket_01.png": lambda: precast_section("DeadLoadBracket", "Dead-load bracket"),
    "PrecastRestraintBracket_01.png": lambda: precast_section("PrecastRestraintBracket", "Precast restraint bracket"),
    "CastInChannel_01.png": lambda: precast_section("CastInChannel", "Cast-in channel"),
    "WeldedBolt_01.png": welded_bolt,
    "Fin_01.png": fin_plan,
    "Louvre_01.png": louvre_section,
}

DRAWINGS = {  # module -> {file name -> function returning the PNG bytes}
    "adiro_drawing_metadata": METADATA,
    "adiro_drawing_symbology": DRAWING_SYMBOLOGY,
    "adiro_discipline_core": DOMAIN_COMMON,
    "adiro_facade_discipline": FACADE,
}
ARCHIVED.update({  # the folders of the modules renamed in #281 keep what their final releases name (they are not drawn for a new term)
    "adiro_common_symbols": COMMON_SYMBOLS,
    "adiro_domain_common": DOMAIN_COMMON,
    "adiro_facade_domain": FACADE_RELEASED,
    # adiro_drawing_symbology 6.0.0 names these _01 files; each term now links its redrawing, _02 (#269)
    "adiro_drawing_symbology": {
        "ReferenceSymbol_01.png": reference_symbol,
        "InlineLayoutDrawingReference_01.png": inline_layout_drawing_reference,
        "StandaloneDrawingReference_01.png": standalone_drawing_reference,
        "DrawingIdentifierMention_01.png": drawing_identifier_mention,
        "LayoutIdentifierMention_01.png": layout_identifier_mention,
    },
})


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    assets = Path(argv[0]) if argv else DEFAULT_ASSETS
    for module in [*DRAWINGS, *(m for m in ARCHIVED if m not in DRAWINGS)]:
        out = assets / module / "exampleImage"
        out.mkdir(parents=True, exist_ok=True)
        for name, draw in {**DRAWINGS.get(module, {}), **ARCHIVED.get(module, {})}.items():
            data = draw()
            (out / name).write_bytes(data)
            print(f"wrote {module}/{name} ({len(data) // 1024} KB)")
        versions = sorted({v for _, v in example_images.load_takedown_entries(out).values() if v})
        for version in versions:  # one placeholder per removal version, published at each taken-down address
            holder = example_images.placeholder_file(out, version)
            holder.parent.mkdir(parents=True, exist_ok=True)
            holder.write_bytes(removed_placeholder(version))
            print(f"wrote {module}/{holder.relative_to(assets / module).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
