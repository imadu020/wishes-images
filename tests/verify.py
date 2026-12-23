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
# Wave 4: favourites / recent strips, maker promo, in-content ad slot
for needle in ("data-fav-strip", "data-recent-strip", "data-fav-wrap", "data-recent-wrap",
               'data-slot="native"', "maker-promo", "My favourites", "Recently downloaded",
               "favourites.js", "device only"):
    if needle not in home:
        fails.append(f"home: Wave 4 needle '{needle}' missing")
for c in CATEGORIES:
    html = read(f"{c[0]}/index.html")
    if html.count('data-slot="native"') != 1:
        fails.append(f"{c[0]}: expected exactly 1 native ad slot")
    if "data-fav" not in html:
        fails.append(f"{c[0]}: favourite buttons missing")
    for im in BY_CAT[c[0]]:
        if f"/{c[0]}/{im[0]}/" not in html:
            fails.append(f"{c[0]}: card link missing for {im[0]}")
        page = read(f"{c[0]}/{im[0]}/index.html")
        for needle in ("download", "wa.me/?text=", "data-copy", "ImageObject",
                       "data-fav", "data-dl", 'data-slot="native"', "favourites.js"):
            if needle not in page:
                fails.append(f"{c[0]}/{im[0]}: '{needle}' missing on image page")
# Wave 4 JS: device-only persistence, no invented ad keys / Smartlink
fav_js = read("assets/js/favourites.js")
for needle in ("wpFavsV1", "wpRecentV1", "localStorage"):
    if needle not in fav_js:
        fails.append(f"favourites.js: '{needle}' missing")
nc_js = read("assets/js/namecard.js")
if "wpNameCardV1" not in nc_js or "localStorage" not in nc_js:
    fails.append("namecard.js: state persistence missing")
ads_js = read("assets/js/ads.js")
# 20 Dec 2026 ads order: one Native slot/page, no key invented for this
# missing-key site, no other ad formats anywhere in the loader.
if "PASTE_NATIVE_KEY" not in ads_js:
    fails.append("ads.js: PASTE_NATIVE_KEY placeholder missing")
for bad in ("popunder", "social-bar", "socialbar", "smartlink", "page-top",
            "page-bottom", "home-mid", "collection-mid", "image-below",
            "728x90", "300x250"):
    if bad in ads_js.lower():
        fails.append(f"ads.js: forbidden/removed format reference '{bad}'")
if ads_js.count("invoke.js") != 1:
    fails.append("ads.js: expected exactly one (placeholder) invoke reference")
# Devanagari integrity (spelling): the three checked Hindi greetings must
# survive byte-for-byte in the catalogue and on the built Hindi pages.
for word in ("सुप्रभात", "शुभ रात्रि", "जन्मदिन मुबारक"):
    if word not in open(os.path.join(ROOT, "data_images.py"), encoding="utf-8").read():
        fails.append(f"catalogue: Devanagari '{word}' altered")
for rel, word in (("suprabhat/index.html", "सुप्रभात"), ("shubh-ratri/index.html", "शुभ रात्रि"),
                  ("janmdin-mubarak/index.html", "जन्मदिन मुबारक")):
    if word not in read(rel):
        fails.append(f"{rel}: Devanagari '{word}' missing/corrupted")
sm = read("sitemap.xml")
n_urls = sm.count("<loc>")
expected = 1 + len(CATEGORIES) + TOTAL_IMAGES + 5  # home + cats + images + name-card/about/privacy/wishes-text/christmas-wishes
if n_urls != expected:
    fails.append(f"sitemap: {n_urls} URLs, expected {expected}")
nc = read("name-card/index.html")
if "nc-canvas" not in nc or "namecard.js" not in nc:
    fails.append("name-card tool incomplete")
# 23 Dec 2026 slot: occasion name cards + copy-ready wishes pages
for needle in ("nc-occasion", "nc-size", "nc-share", 'value="happy-birthday"',
               'value="merry-christmas"', "Merry Christmas &amp; Happy New Year",
               "WhatsApp Status", "1120 × 1120"):
    if needle not in nc:
        fails.append(f"name-card: '{needle}' missing")
for rel, needles in (
    ("merry-christmas-wishes/index.html",
     ("Friday 25 December 2026", "data-copy-text", "wa.me/?text=",
      "/name-card/?occasion=merry-christmas", "Answer in 10 seconds")),
    ("good-morning-wishes-text/index.html",
     ("data-copy-text", "सुप्रभात", "Answer in 10 seconds", "/name-card/")),
    ("merry-christmas/index.html",
     ("/merry-christmas-wishes/", "/name-card/?occasion=merry-christmas")),
    ("happy-birthday/index.html", ("/name-card/?occasion=happy-birthday",)),
):
    _h = read(rel)
    for needle in needles:
        if needle not in _h:
            fails.append(f"{rel}: '{needle}' missing")
if "occasion" not in nc_js or "canShare" not in nc_js:
    fails.append("namecard.js: occasion/share support missing")
# Wave D: birthday & occasion calendar, coming-up strip, .ics export,
# next-occasion card. Occasion matching uses only existing collection
# tags, and NO occasion may carry an invented explicit date.
for needle in ("occ-form", "occ-name", "occ-date", "occ-occasion", "data-occ-list",
               "data-ics-export", "data-coming-wrap", "data-coming-strip",
               "Birthday &amp; occasion calendar", "Coming up", "WP_OCCASIONS",
               "calendar.js", "device only"):
    if needle not in home:
        fails.append(f"home: Wave D needle '{needle}' missing")
for needle in ("data-next-occasion", "WP_OCCASIONS", "calendar.js"):
    if needle not in nc:
        fails.append(f"name-card: Wave D needle '{needle}' missing")
import json as _json
_m = re.search(r"window\.WP_OCCASIONS=(\[.*?\]);", home, re.S)
if not _m:
    fails.append("home: WP_OCCASIONS payload missing")
else:
    occ = _json.loads(_m.group(1))
    if [o["slug"] for o in occ] != [c[0] for c in CATEGORIES]:
        fails.append("WP_OCCASIONS: slugs are not exactly the existing collection tags")
    if any(o["date"] is not None for o in occ):
        fails.append("WP_OCCASIONS: an occasion carries an explicit date — none is published in the catalogue")
    for o in occ:
        first = BY_CAT[o["slug"]][0]
        if o["greeting"] != first[5] or o["full"] != "/assets/img/" + first[2] + "/" + first[0] + ".jpg":
            fails.append(f"WP_OCCASIONS {o['slug']}: image/greeting not the collection's existing first image")
cal_js = read("assets/js/calendar.js")
for needle in ("wpOccasionsV1", "localStorage", "RRULE:FREQ=YEARLY", "text/calendar",
               "wishpics-occasions.ics"):
    if needle not in cal_js:
        fails.append(f"calendar.js: '{needle}' missing")
if "window.open" in cal_js or "ADS_CONFIG" in cal_js:
    fails.append("calendar.js: download must stay clean — no ad wiring")
privacy = read("privacy/index.html")
if "Occasion Calendar" not in privacy:
    fails.append("privacy: occasion calendar localStorage disclosure missing")

# 20 Dec 2026: exactly 1 native slot on content pages, 0 + no ads.js on
# privacy/about/404; skip link + og:image:alt everywhere built.
import glob as _glob
_ad_free = {"about/index.html", "privacy/index.html", "404.html"}
_pages = sorted(_glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True))
_pages.append(os.path.join(ROOT, "404.html"))
_n_content = 0
for _p in _pages:
    _rel = os.path.relpath(_p, ROOT)
    if _rel == "fleet-search-snippet.html":
        continue
    _h = open(_p, encoding="utf-8").read()
    if 'class="skip-link" href="#main"' not in _h or 'id="main"' not in _h:
        fails.append(f"{_rel}: skip link / main id missing")
    if 'property="og:image:alt"' not in _h:
        fails.append(f"{_rel}: og:image:alt missing")
    if _rel in _ad_free:
        if "ad-slot" in _h or "ads.js" in _h:
            fails.append(f"{_rel}: must be ad-free (no slot, no ads.js)")
    else:
        _n_content += 1
        if _h.count('data-slot="native"') != 1 or _h.count("ad-slot") != 1:
            fails.append(f"{_rel}: expected exactly 1 native ad slot")
        if _h.count("/assets/js/ads.js") != 1:
            fails.append(f"{_rel}: expected exactly 1 ads.js include")
print(f"slot audit: {_n_content} content pages x1 native, {len(_ad_free)} ad-free")
_title = re.search(r"<title>([^<]+)</title>", home).group(1)
if len(_title) > 60:
    fails.append(f"home title {len(_title)} chars > 60")

if fails:
    print("\nFAILURES:")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print(f"\nAll checks passed: {expected} sitemap URLs, share/download/copy present on every image page.")
