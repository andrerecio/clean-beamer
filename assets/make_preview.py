"""Render the README preview (demo-thumb.png) from demo.pdf.

Usage, from the repo root:  python3 assets/make_preview.py
Needs PyMuPDF (pip install pymupdf).
"""

from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
PAGES = [1, 3, 5, 6, 7, 15]  # 1-based pages of demo.pdf
COLUMNS = 2
WIDTH = 720  # px per slide
GAP = 16
GREY = (208, 215, 222)  # slide outline and nothing else: slides are white

doc = fitz.open(ROOT / "demo.pdf")
slides = []
for number in PAGES:
    page = doc[number - 1]
    zoom = WIDTH / page.rect.width
    slides.append(page.get_pixmap(matrix=fitz.Matrix(zoom, zoom)))

height = slides[0].height
rows = -(-len(slides) // COLUMNS)
sheet = fitz.Pixmap(
    fitz.csRGB,
    fitz.IRect(0, 0, COLUMNS * (WIDTH + GAP) + GAP, rows * (height + GAP) + GAP),
    False,
)
sheet.set_rect(sheet.irect, (255, 255, 255))
for i, slide in enumerate(slides):
    x = GAP + (i % COLUMNS) * (WIDTH + GAP)
    y = GAP + (i // COLUMNS) * (height + GAP)
    sheet.set_rect(fitz.IRect(x - 1, y - 1, x + WIDTH + 1, y + height + 1), GREY)
    slide.set_origin(x, y)
    sheet.copy(slide, slide.irect)

target = ROOT / "assets" / "demo-thumb.png"
sheet.save(target)
print(f"wrote {target.relative_to(ROOT)} ({sheet.width}x{sheet.height})")
