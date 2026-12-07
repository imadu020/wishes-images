#!/usr/bin/env python3
"""Create the -sm thumbnails for every catalogue image (PIL).
Full-size images stay untouched for downloads; pages load the thumbs.
Re-runnable: skips thumbs that already exist and are newer than the source."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from data_images import IMAGES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
made = skipped = missing = 0
for im in IMAGES:
    src = os.path.join(ROOT, "assets", "img", im[2], im[0] + ".jpg")
    dst = os.path.join(ROOT, "assets", "img", im[2], im[0] + "-sm.jpg")
    if not os.path.exists(src):
        print("MISSING full image:", src)
        missing += 1
        continue
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        skipped += 1
        continue
    with Image.open(src) as pic:
        pic = pic.convert("RGB")
        w, h = pic.size
        nw = 540
        nh = round(h * nw / w)
        pic.resize((nw, nh), Image.LANCZOS).save(dst, "JPEG", quality=72, optimize=True)
    made += 1
print(f"thumbs: {made} made, {skipped} up to date, {missing} missing sources")
