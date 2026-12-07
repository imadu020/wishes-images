#!/usr/bin/env python3
"""WishPics verification: catalogue integrity, image files on disk,
built-page link/share checks. Run after build.py + tools/make_thumbs.py."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data_images import CATEGORIES, CAT_BY_SLUG, IMAGES, BY_CAT, TOTAL_IMAGES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails = []

# catalogue integrity
slugs = [im[0] for im in IMAGES]
if len(slugs) != len(set(slugs)):
    fails.append("duplicate image slugs")
for im in IMAGES:
    if im[1] not in CAT_BY_SLUG:
        fails.append(f"{im[0]}: unknown category {im[1]}")
    for part in ("assets/img/" + im[2] + "/" + im[0] + ".jpg",
                 "assets/img/" + im[2] + "/" + im[0] + "-sm.jpg"):
        if not os.path.exists(os.path.join(ROOT, part)):
            fails.append(f"{im[0]}: missing file {part}")
print(f"catalogue: {TOTAL_IMAGES} images, {len(CATEGORIES)} categories")
for c in CATEGORIES:
    print(f"  {c[0]}: {len(BY_CAT.get(c[0], []))}")

# built pages
def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()

home = read("index.html")
if "Today's Good Morning image" not in home:
    fails.append("home: today's pick section missing")
if "wa.me/?text=" not in home:
    fails.append("home: no WhatsApp share links")
for c in CATEGORIES:
    html = read(f"{c[0]}/index.html")
    for im in BY_CAT[c[0]]:
        if f"/{c[0]}/{im[0]}/" not in html:
            fails.append(f"{c[0]}: card link missing for {im[0]}")
        page = read(f"{c[0]}/{im[0]}/index.html")
        for needle in ("download", "wa.me/?text=", "data-copy", "ImageObject"):
            if needle not in page:
                fails.append(f"{c[0]}/{im[0]}: '{needle}' missing on image page")
sm = read("sitemap.xml")
n_urls = sm.count("<loc>")
expected = 1 + len(CATEGORIES) + TOTAL_IMAGES + 3  # home + cats + images + name-card/about/privacy
if n_urls != expected:
    fails.append(f"sitemap: {n_urls} URLs, expected {expected}")
nc = read("name-card/index.html")
if "nc-canvas" not in nc or "namecard.js" not in nc:
    fails.append("name-card tool incomplete")

if fails:
    print("\nFAILURES:")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print(f"\nAll checks passed: {expected} sitemap URLs, share/download/copy present on every image page.")
