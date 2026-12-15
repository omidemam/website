"""Make the CV preview image shown on phones (images/cv-preview.jpg).

Phones can't show a PDF inside a web page, so the CV page shows a picture of
the CV's first page there instead; tapping it opens the full PDF.

Run this from the website folder every time you replace cv/Omid_E_CV.pdf:

    pip install pymupdf pillow
    python tools/cv-preview/make_cv_preview.py
"""
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "cv" / "Omid_E_CV.pdf"
OUT = ROOT / "images" / "cv-preview.jpg"
WIDTH = 900  # pixels; sharp on phone screens, still small to download

page = pymupdf.open(PDF)[0]
zoom = WIDTH / page.rect.width
pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
img.save(OUT, quality=82, optimize=True, progressive=True)
print(f"Saved {OUT.relative_to(ROOT)} ({img.width} x {img.height})")
