"""Render page images for the scan panel: docs/scans/<stem>.jpg (900 px wide, greyscale) from the source PDFs.

  py -3.13 -I scripts/make_scans.py v1_p113 v1_p114 ...   (existing files are kept)
"""
import io
import sys
from pathlib import Path

import pymupdf
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config  # noqa: E402

OUT = ROOT / "docs" / "scans"
OUT.mkdir(parents=True, exist_ok=True)

_DOCS = {}
for stem in sys.argv[1:]:
    out = OUT / f"{stem}.jpg"
    if out.exists():
        continue
    vol, pg = stem.split("_p")
    if vol not in _DOCS:
        _DOCS[vol] = pymupdf.open(str(config.PDFS[vol]))
    pix = _DOCS[vol][int(pg) - 1].get_pixmap(dpi=150)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")
    if im.width > 900:
        im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
    im.save(out, quality=70, optimize=True, progressive=True)
    print(out.name, im.size, f"{out.stat().st_size // 1024} KB")
