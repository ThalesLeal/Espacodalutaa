from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph

# Dimensions
PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN = 15 * mm

# Helpers
def draw_text(c, x, y, text, size=10, bold=False):
    font = "Helvetica-Bold" if bold else "Helvetica"
    c.setFont(font, size)
    c.drawString(x, y, text)


def draw_box(c, x, y, w, h, strokew=1):
    c.setLineWidth(strokew)
    c.rect(x, y, w, h)


def draw_line(c, x1, y1, x2, y2, strokew=1):
    c.setLineWidth(strokew)
    c.line(x1, y1, x2, y2)


def draw_circle_placeholder(c, cx, cy, r):
    c.setLineWidth(1.2)
    c.circle(cx, cy, r)


def draw_labeled_field(c, x, y, label, width=110*mm, height=10*mm):
    draw_text(c, x, y + height + 2, label, size=9, bold=True)
    draw_box(c, x, y, width, height, strokew=1.5)


def draw_scoring_block(c, x, y, title):
    # Title
    draw_text(c, x, y + 120, title, size=10, bold=True)

    left = x
    top = y + 112

    # Criteria list and multiplier lines
    criteria = [
        ("Two Identical", "0-3", "×4"),
        ("Visual Surface", "0-3", "×2"),
        ("Contrast/definition", "0-6", "×2"),
        ("Harmony", "0-3", "×2"),
        ("Successfully Achieved", "0-6", "×2"),
        ("Overall Appeal", "0-6", "×4"),
    ]

    # Right notes lines
    notes_x = left + 95 * mm
    notes_w = 105 * mm
    for i, (label, rng, mult) in enumerate(criteria):
        y_row = top - i * 18
        # label
        draw_text(c, left + 30 * mm, y_row, f"{label} {rng}", size=8)
        # multiplier
        draw_text(c, left + 65 * mm, y_row, mult, size=8)
        # notes line
        draw_line(c, notes_x, y_row + 2, notes_x + notes_w, y_row + 2, 0.6)

    # Score bar (stacked boxes)
    bar_x = left + 58 * mm
    bar_y = top - 6
    box_w = 10 * mm
    box_h = 14
    for i in range(6):
        draw_box(c, bar_x, bar_y - i * 18, box_w, box_h, 1.7)

    # Total small box
    total_x = left + 35 * mm
    total_y = y + 2
    draw_box(c, total_x, total_y, 22 * mm, 12 * mm, 2)
    draw_text(c, total_x + 24 * mm, total_y + 2, "Total", size=7)


def draw_barista_block(c, x, y):
    draw_text(c, x, y + 110, "Barista Evaluation", size=10, bold=True)

    criteria = [
        ("Hospitality", "0-3", "×3"),
        ("Use of equipment", "0-3", "×3"),
        ("Overall", "0-6", "×4"),
    ]

    left = x
    top = y + 100

    # Right notes lines and labels
    notes_x = left + 95 * mm
    notes_w = 120 * mm

    # Score bar
    bar_x = left + 58 * mm
    bar_y = top - 6
    box_w = 10 * mm
    box_h = 14

    for i, (label, rng, mult) in enumerate(criteria):
        y_row = top - i * 18
        draw_text(c, left + 30 * mm, y_row, f"{label} {rng}", size=8)
        draw_text(c, left + 65 * mm, y_row, mult, size=8)
        draw_line(c, notes_x, y_row + 2, notes_x + notes_w, y_row + 2, 0.6)
        draw_box(c, bar_x, bar_y - i * 18, box_w, box_h, 1.7)

    total_x = left + 35 * mm
    total_y = y + 2
    draw_box(c, total_x, total_y, 22 * mm, 12 * mm, 2)
    draw_text(c, total_x + 24 * mm, total_y + 2, "Total", size=7)


def draw_totals_row(c, x, y):
    draw_text(c, x, y + 30, "Beverage 1\n(0–72 pts)", size=8)
    draw_text(c, x + 50 * mm, y + 30, "Beverage 2\n(0–72 pts)", size=8)
    draw_text(c, x + 100 * mm, y + 30, "Barista\nEvaluation\n(0–42 pts)", size=8)
    draw_text(c, x + 160 * mm, y + 38, "TOTAL SCORE", size=12, bold=True)
    draw_text(c, x + 160 * mm, y + 24, "(0–186 pts)", size=8)

    draw_box(c, x, y, 35 * mm, 15 * mm, 2)
    draw_box(c, x + 50 * mm, y, 35 * mm, 15 * mm, 2)
    draw_box(c, x + 100 * mm, y, 35 * mm, 15 * mm, 2)
    draw_text(c, x + 140 * mm, y + 7, "=", size=14, bold=True)
    draw_box(c, x + 160 * mm, y, 40 * mm, 20 * mm, 2)


def draw_header(c):
    # Title and meta boxes
    draw_text(c, MARGIN, PAGE_HEIGHT - MARGIN - 10, "World Latte Art Championship", size=14, bold=True)
    draw_text(c, MARGIN, PAGE_HEIGHT - MARGIN - 24, "VISUAL SCORESHEET - Preliminary Round", size=9)

    # Judge field
    draw_text(c, MARGIN, PAGE_HEIGHT - MARGIN - 45, "Judge", size=9, bold=True)
    draw_box(c, MARGIN, PAGE_HEIGHT - MARGIN - 70, 120 * mm, 12 * mm, 1.5)

    # Competitor and Representing
    right_x = PAGE_WIDTH/2 + 5 * mm
    draw_text(c, right_x, PAGE_HEIGHT - MARGIN - 45, "Competitor", size=9, bold=True)
    draw_box(c, right_x, PAGE_HEIGHT - MARGIN - 58, 85 * mm, 12 * mm, 1.5)

    draw_text(c, right_x, PAGE_HEIGHT - MARGIN - 75, "Representing", size=9, bold=True)
    draw_box(c, right_x, PAGE_HEIGHT - MARGIN - 88, 85 * mm, 12 * mm, 1.5)

    # Left large circle placeholder for art
    circle_cx = MARGIN + 35 * mm
    circle_cy = PAGE_HEIGHT - MARGIN - 130
    draw_circle_placeholder(c, circle_cx, circle_cy, 22 * mm)


def draw_mid_separator(c, y):
    draw_line(c, MARGIN, y, PAGE_WIDTH - MARGIN, y, 1)


def build_pdf(output_path: str):
    c = canvas.Canvas(output_path, pagesize=A4)

    # Header and Beverage 1
    draw_header(c)
    b1_x = MARGIN + 60 * mm
    b1_y = PAGE_HEIGHT - MARGIN - 220
    draw_scoring_block(c, b1_x, b1_y, "Beverage 1")

    # Middle section separator and Beverage 2 area
    mid_y = PAGE_HEIGHT/2 - 10 * mm
    draw_mid_separator(c, mid_y)

    # Left circle for Beverage 2
    circle2_cx = MARGIN + 35 * mm
    circle2_cy = mid_y - 60
    draw_circle_placeholder(c, circle2_cx, circle2_cy, 22 * mm)

    # Beverage 2 scoring
    b2_x = MARGIN + 60 * mm
    b2_y = mid_y - 140
    draw_scoring_block(c, b2_x, b2_y, "Beverage 2")

    # Separator before barista evaluation
    low_sep_y = 120
    draw_mid_separator(c, low_sep_y + 70)

    # Barista evaluation
    barista_x = MARGIN + 10 * mm
    barista_y = 40
    draw_barista_block(c, barista_x, barista_y)

    # Totals row
    draw_totals_row(c, MARGIN + 60 * mm, 20)

    # Footnote scales
    c.setFont("Helvetica", 7)
    c.drawString(MARGIN + 60, 10, 
        "Evaluate on scales: Numeric impression 0–3: None to evaluate=0  Not very=1  Somewhat=2  Very=3 | "
        "Numeric scores 0–6: Unacceptable=0  Acceptable=1  Average=2  Good=3  Very Good=4  Excellent=5  Extraordinary=6")

    c.showPage()
    c.save()


if __name__ == "__main__":
    build_pdf("/workspace/scoresheet.pdf")
