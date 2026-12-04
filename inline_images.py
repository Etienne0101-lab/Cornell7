#!/usr/bin/env python3
"""Build index.html from index.src.html, inlining local images as base64 data URIs.

Snapshot-push accepts UTF-8 text only (no binary), so the hero QR must be
embedded in the page. Originals stay in qr/ (and are also the print assets).
Run:  python3 inline_images.py   (from ~/workspace/cornell7/)
"""
import base64
import mimetypes
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "index.src.html")
OUT = os.path.join(HERE, "index.html")

html = open(SRC, encoding="utf-8").read()

def inline(match):
    path = match.group(1)
    full = os.path.join(HERE, path)
    mime, _ = mimetypes.guess_type(full)
    data = base64.b64encode(open(full, "rb").read()).decode("ascii")
    return f'src="data:{mime or "image/png"};base64,{data}"'

# Only inline local file refs (not http/data:).
html2, n = re.subn(r'src="(qr/[^"]+)"', lambda m: inline(m), html)
open(OUT, "w", encoding="utf-8").write(html2)
print(f"index.html built: {len(html2)} bytes ({n} image(s) inlined)")
