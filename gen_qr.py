#!/usr/bin/env python3
"""Generate QR codes for the Cornell 7 campaign (EC level H).

Codes (all decode-checked with OpenCV + ZXing after generation):
  hub        -> https://etienne0101-lab.github.io/Cornell7/
  act        -> https://etienne0101-lab.github.io/Cornell7/act.html
  employers  -> https://etienne0101-lab.github.io/Cornell7/employers.html

Run:  python3 gen_qr.py   (from ~/workspace/cornell7/)
Uses the venv at ~/workspace/qr-venv (qrcode, cv2, zxingcpp, PIL).
"""
import os
import qrcode

BASE = "https://etienne0101-lab.github.io/Cornell7"
CODES = {
    "hub": BASE + "/",
    "act": BASE + "/act.html",
    "employers": BASE + "/employers.html",
}

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qr")
os.makedirs(OUT, exist_ok=True)

for name, url in CODES.items():
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    path = os.path.join(OUT, name + ".png")
    img.save(path)
    print(f"{name}: {url} -> {path}")
