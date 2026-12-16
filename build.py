#!/usr/bin/env python3
"""WishPics — Good Morning & Wishes Images.
Static build, fleet pattern. Colour #FF8F00 (hard marigold saffron) on pure white.
Launched 7 December 2026.

Every image on this site was generated in-house for WishPics — no scraping,
no copied stock. Greeting text is baked into each image; the Hindi
(Devanagari) text was sample-verified by eye before batching and renders
correctly (सुप्रभात / शुभ रात्रि / जन्मदिन मुबारक). No fortune, luck or
astrology content anywhere — greetings only.
"""
import json, os, urllib.parse
import re
from data_images import CATEGORIES, CAT_BY_SLUG, IMAGES, BY_CAT, BY_SLUG, TOTAL_IMAGES

BASE = "https://wishes-images.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "7 December 2026"
INDEXNOW_KEY = "57b7661f6331eea6d0f602eaa39fae1c"
BRAND = "WishPics"
N_CATS = len(CATEGORIES)

NAV = [("Good Morning", "/good-morning/"), ("Suprabhat", "/suprabhat/"),
       ("Good Night", "/good-night/"), ("Birthday", "/happy-birthday/"),
       ("Diwali", "/happy-diwali/"), ("Name Card Maker", "/name-card/")]

WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]

# Explicit occasion dates ("MM-DD") published in the catalogue's occasion
# data. The catalogue publishes NO festival dates anywhere today, so this
# stays EMPTY: an occasion with no explicit date here is never auto-picked
# by the Next-Occasion Card. Never invent a festival date to fill this in.
OCCASION_DATES = {}


def occasions_json():
    """Collection occasion tags for the calendar / next-occasion features:
    slug, name, the greeting baked into the collection's first image, a
    fitting image (that same first image) and its explicit date or None."""
    out = []
    for c in CATEGORIES:
        ims = BY_CAT.get(c[0], [])
        if not ims:
            continue
        im = ims[0]
        out.append({"slug": c[0], "name": c[1], "greeting": im[5],
                    "thumb": thumb_url(im), "full": img_url(im),
                    "page": f"/{c[0]}/", "imagePage": page_url(im),
                    "date": OCCASION_DATES.get(c[0])})
    return json.dumps(out, ensure_ascii=False)


def occasions_script():
    return f"<script>window.WP_OCCASIONS={occasions_json()};</script>"


def img_url(im):
    return f"/assets/img/{im[2]}/{im[0]}.jpg"


def thumb_url(im):
    return f"/assets/img/{im[2]}/{im[0]}-sm.jpg"


def page_url(im):
    return f"/{im[1]}/{im[0]}/"


def wa_link(im):
    text = f"{im[3]} — download & share free: {BASE}{page_url(im)}"
    return "https://wa.me/?text=" + urllib.parse.quote(text)


def head(title, desc, path, ld_extra="", noindex=False, og_image=None):
    url = BASE + path
    ld = ('{"@context":"https://schema.org","@type":"WebSite","name":"WishPics","url":"' + BASE + '/"}')
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    og = og_image or (BASE + "/assets/og.png")
    # GA property is created in the launch chain; the gtag block is added then (fleet pattern).
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canon}
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="WishPics">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">{ld}</script>
{ld_extra}
</head>
<body>
<header class="site-head">
  <div class="head-in">
    <a class="brand" href="/"><img class="logo-img" src="/logo.svg" alt="" width="38" height="38">Wish<span>Pics</span></a>
    <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
  </div>
</header>
<main>
"""


SISTERS = [
    ("Mehndi Studio", "M", "#7F1D1D", "https://mehndi-studio-bh9.pages.dev", "Mehndi designs for every occasion — bridal, Eid, festivals"),
    ("Figurinhas", "F", "#D500F9", "https://figurinhas-2yt.pages.dev", "WhatsApp stickers & a free sticker maker (Brazil)"),
    ("Party Questions Hub", "?", "#E91E63", "https://party-questions.pages.dev", "Clean party question games for family & friends"),
]


def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters">
  <p class="eyebrow">More from the fleet</p>
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""


DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire', 'https://scholarship-deadline-wire.pages.dev', 'Verified scholarship deadlines, dated'),
   ('Test Arena', 'https://test-arena-1nz.pages.dev', 'Every type of test, every level — timed mocks'),
   ('Result Hub', 'https://result-hub.pages.dev', 'Board notifications, past papers & study PDFs'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses'),
   ('Times Tables World', 'https://times-tables-world.pages.dev', 'Times tables in 5 languages — practice & printable charts'),
   ('Verb Conjugator', 'https://verb-conjugator.pages.dev', 'Spanish, French & Portuguese verb conjugations'),
   ('FundsProof', 'https://fundsproof.pages.dev', 'Proof-of-funds calculator for visas')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire', 'https://gulf-settlement-wire.pages.dev', 'Gulf gratuity & settlement rights'),
   ('PaperChain', 'https://paperchain.pages.dev', 'Apostille & attestation chain builder'),
   ('CanIPackIt', 'https://canipackit.pages.dev', 'Food & customs packing checker'),
   ('Family Rights Atlas', 'https://family-rights-atlas.pages.dev', 'Spouse & dependant rights abroad')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Word Solver', 'https://word-solver-94j.pages.dev', 'Unscrambler, anagram solver & Wordle helper'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker'),
   ('Baby Name Meanings', 'https://baby-names-e4f.pages.dev', 'Baby name meanings & origins — no fortune-telling'),
   ('Nomes do Brasil', 'https://nomes-brasil.pages.dev', 'Significado dos nomes — Brazilian name meanings')]),
 ('Fun, Food & Entertainment',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire', 'https://anime-watch-order-wire.pages.dev', 'Anime watch orders & filler skips'),
   ('Mehndi Studio', 'https://mehndi-studio-bh9.pages.dev', 'Mehndi designs for every occasion'),
   ('Can Dogs Eat?', 'https://can-dogs-eat.pages.dev', 'Which foods are safe for dogs — instant verdicts'),
   ('CookTimes', 'https://cooking-times-alh.pages.dev', 'Cooking times & temperatures, answered instantly'),
   ('Party Questions Hub', 'https://party-questions.pages.dev', 'Clean party question games — every deck labelled & family-safe'),
   ('Crochet Library', 'https://crochet-library.pages.dev', 'Crochet stitch dictionary & free patterns'),
   ('Figurinhas', 'https://figurinhas-2yt.pages.dev', 'WhatsApp stickers & sticker maker'),
   ('WishPics', 'https://wishes-images.pages.dev', 'Good morning & wishes images for WhatsApp'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    def e(s):
        return s.replace("&", "&amp;")
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{e(n)}</strong> — {e(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{e(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <p class="eyebrow">The WebMint fleet</p>\n'
            '  <h2>All our websites</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')


def foot(extra_scripts=""):
    # Smartlink: when this site's Adsterra Smartlink key exists, add the labelled
    # "Sponsored" footer link here (fleet pattern — see assets/js/ads.js config).
    return f"""<div class="ad-slot" data-slot="page-bottom"></div>
</main>
{sisters()}
<footer class="site-foot">
  <div class="site-foot-in">
  <p><strong>WishPics</strong> — {TOTAL_IMAGES} original good morning &amp; wishes images in {N_CATS} collections. Every picture was made for this site, and every one is free to download and share.</p>
  <p class="foot-note">Greetings only — for every festival and every faith, shared with respect. No fortune-telling, no luck claims, no astrology, ever. Image library checked {CHECKED}.</p>
  <p class="small"><a href="/about/">About WishPics</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a></p>
  </div>
</footer>
<script src="/assets/js/ads.js" defer></script>
<script src="/assets/js/share.js" defer></script>
<script src="/assets/js/favourites.js" defer></script>
{extra_scripts}
</body>
</html>
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def breadcrumb_ld(items):
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p}
                                for i, (n, p) in enumerate(items)]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


# 16 Dec 2026 ads audit: the 728x90 leader sits BELOW the hero, never
# above it (fleet pattern). head() no longer emits it; page() inserts
# it after the hero section, or at the top of the body on hero-less
# pages. The loader viewport-gates it on phones.
LEADER_SLOT = '<div class="ad-slot leader-slot" data-slot="page-top"></div>\n'


def _leader_below_hero(body):
    i = body.find('class="hero')
    if i == -1:
        i = body.find("hero-band")
    if i == -1:
        return LEADER_SLOT + body
    start = body.rfind("<section", 0, i)
    if start == -1:
        return LEADER_SLOT + body
    depth = 0
    for m in re.finditer(r"</?section\b[^>]*>", body[start:]):
        depth += -1 if m.group(0).startswith("</") else 1
        if depth == 0:
            end = start + m.end()
            return body[:end] + "\n" + LEADER_SLOT + body[end:]
    return LEADER_SLOT + body


def page(title, desc, path, body, ld_extra="", scripts="", og_image=None):
    body = _leader_below_hero(body)
    return head(title, desc, path, ld_extra, og_image=og_image) + body + \
        (directory() if path == "/" else "") + foot(scripts)


def faq_ld(faqs):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def faq_html(faqs):
    return "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faqs)


# ------------------------------------------------------------ cards
def track_attrs(im):
    return (f'data-slug="{im[0]}" data-cat="{im[1]}" data-title="{esc(im[3])}" '
            f'data-thumb="{thumb_url(im)}" data-page="{page_url(im)}"')


def img_card(im, heading_level="h3"):
    return f"""<figure class="img-card">
  <a class="img-link" href="{page_url(im)}"><img src="{thumb_url(im)}" alt="{esc(im[4])}" loading="lazy" width="540" height="1080"></a>
  <figcaption>{esc(im[3])}</figcaption>
  <div class="card-actions">
    <a class="btn small" href="{img_url(im)}" download data-dl {track_attrs(im)}>Download</a>
    <a class="btn small wa" href="{wa_link(im)}" target="_blank" rel="noopener">WhatsApp</a>
    <a class="btn small ghost" href="{page_url(im)}">View</a>
    <button type="button" class="btn small ghost fav-btn" data-fav {track_attrs(im)}>Save</button>
  </div>
</figure>"""


def cat_card(cat):
    slug, name = cat[0], cat[1]
    imgs = BY_CAT[slug]
    cover = imgs[0]
    return (f'<a class="card" href="/{slug}/">'
            f'<img class="card-img" src="{thumb_url(cover)}" alt="{esc(cover[4])}" loading="lazy" width="540" height="360">'
            f'<span class="card-title">{esc(name)}</span>'
            f'<span class="chip-row"><span class="chip chip-count">{len(imgs)} images</span></span>'
            f'<span class="card-go">Open collection →</span></a>')


# ------------------------------------------------------------ category pages
def cat_faqs(cat):
    name = cat[1]
    return [
        (f"Are these {name.lower()} free to download and share?",
         "Yes. Every image on WishPics is free to download at full size and share on WhatsApp, Facebook, Instagram or anywhere else — for personal use, as many times as you like."),
        (f"How do I share a {name.lower().replace(' images', '')} image on WhatsApp?",
         "Open the image, tap the green WhatsApp button, and choose the person or group. Or tap Download to save the full-size picture to your phone first, then attach it in any chat."),
        ("Where do these images come from?",
         "Every picture on WishPics was created for this site — they are original images, not copied from other websites, so the words on them are spelled correctly and the quality is high."),
    ]


def category_page(cat):
    slug, name, _, intro = cat
    imgs = BY_CAT[slug]
    half = (len(imgs) + 1) // 2
    cards_top = "".join(img_card(im) for im in imgs[:half])
    cards_bottom = "".join(img_card(im) for im in imgs[half:])
    cards = cards_top  # kept for any other use
    items_ld = {"@context": "https://schema.org", "@type": "ItemList",
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": im[3],
                                     "url": BASE + page_url(im)} for i, im in enumerate(imgs)]}
    rel = [c for c in CATEGORIES if c[0] != slug][:3]
    rel_cards = "".join(cat_card(c) for c in rel)
    body = f"""
<section class="hero hero-compact">
  <p class="kicker">Free images to download &amp; share</p>
  <h1>{esc(name)}</h1>
  <p class="lede">{esc(intro)}</p>
  <p class="chip-row"><span class="chip chip-big">{len(imgs)} images</span>
  <span class="chip chip-big chip-clean">Free · No sign-up · Full size</span></p>
</section>
<section>
  <div class="img-grid">{cards_top}</div>
  <div class="ad-slot" data-slot="collection-mid"></div>
  <div class="img-grid">{cards_bottom}</div>
</section>
<section>
  <p class="eyebrow">Good to know</p>
  <h2>Questions</h2>
  {faq_html(cat_faqs(cat))}
</section>
<section>
  <p class="eyebrow">Keep browsing</p>
  <h2>More collections</h2>
  <div class="cards">{rel_cards}</div>
</section>
"""
    ld = faq_ld(cat_faqs(cat)) + \
        '<script type="application/ld+json">' + json.dumps(items_ld) + '</script>' + \
        breadcrumb_ld([("WishPics", "/"), (name, f"/{slug}/")])
    return page(f"{name} — Free Download & WhatsApp Share — WishPics",
                f"{len(imgs)} {name.lower()} — original pictures, free to download at full size and share on WhatsApp. {intro}",
                f"/{slug}/", body, ld, og_image=BASE + img_url(imgs[0]))


# ------------------------------------------------------------ image pages
def image_page(im):
    slug, cat_slug = im[0], im[1]
    cat = CAT_BY_SLUG[cat_slug]
    path = page_url(im)
    siblings = BY_CAT[cat_slug]
    idx = siblings.index(im)
    prev_im = siblings[idx - 1] if idx > 0 else None
    next_im = siblings[idx + 1] if idx < len(siblings) - 1 else None
    others = [o for o in siblings if o[0] != slug][:4]
    rel_cards = "".join(img_card(o) for o in others)
    nav_links = ""
    if prev_im:
        nav_links += f'<a class="btn ghost" href="{page_url(prev_im)}">← Previous image</a> '
    if next_im:
        nav_links += f'<a class="btn ghost" href="{page_url(next_im)}">Next image →</a>'
    ld_img = {"@context": "https://schema.org", "@type": "ImageObject",
              "name": im[3], "caption": im[4], "contentUrl": BASE + img_url(im),
              "url": BASE + path, "width": 1120, "height": 2240,
              "encodingFormat": "image/jpeg",
              "license": BASE + "/about/", "acquireLicensePage": BASE + "/about/"}
    body = f"""
<section class="hero hero-compact">
  <p class="kicker"><a href="/{cat_slug}/">{esc(cat[1])}</a></p>
  <h1>{esc(im[3])}</h1>
  <p class="lede">The words on this picture say: <strong>{esc(im[5])}</strong>. Download it at full size, or send it straight to WhatsApp.</p>
</section>
<section class="single-img">
  <img class="full-img" src="{img_url(im)}" alt="{esc(im[4])}" width="1120" height="2240">
  <div class="share-row">
    <a class="btn" href="{img_url(im)}" download data-dl {track_attrs(im)}>Download full size</a>
    <a class="btn wa" href="{wa_link(im)}" target="_blank" rel="noopener">Share on WhatsApp</a>
    <button type="button" class="btn ghost" data-copy="{BASE}{path}">Copy link</button>
    <button type="button" class="btn ghost fav-btn" data-fav {track_attrs(im)}>Save</button>
  </div>
  <p class="small copy-note" data-copy-note></p>
  <p class="img-nav">{nav_links}</p>
  <div class="ad-slot" data-slot="image-below"></div>
</section>
<section>
  <p class="eyebrow">Same collection</p>
  <h2>More in {esc(cat[1])}</h2>
  <div class="img-grid">{rel_cards}</div>
  <p><a class="btn ghost" href="/{cat_slug}/">See the whole {esc(cat[1])} collection</a></p>
</section>
"""
    ld = '<script type="application/ld+json">' + json.dumps(ld_img) + '</script>' + \
        breadcrumb_ld([("WishPics", "/"), (cat[1], f"/{cat_slug}/"), (im[3], path)])
    return page(f"{im[3]} — WishPics",
                f"{im[4]}. Free full-size download and one-tap WhatsApp sharing from WishPics.",
                path, body, ld, og_image=BASE + img_url(im))


# ------------------------------------------------------------ home / static
HOME_FAQS = [
    ("What is WishPics?",
     f"WishPics is a free library of {TOTAL_IMAGES} original greeting images: good morning, good night, happy birthday, festival wishes and more — in English and Hindi — made to download and share on WhatsApp."),
    ("Are the images really free?",
     "Yes. Download any image at full size and share it as often as you like, for personal use. There is no account, no watermark and no payment."),
    ("How do I send an image on WhatsApp?",
     "Tap the green WhatsApp button on any image and pick the chat — or download the picture first and attach it yourself. Both work on phone and computer."),
    ("Do you have good morning images in Hindi?",
     "Yes — the Suprabhat collection has good morning images with सुप्रभात written on the picture, and there are Hindi collections for good night (शुभ रात्रि) and birthdays (जन्मदिन मुबारक) too."),
    ("Can I put my name on a good morning card?",
     "Yes — the free Name Card Maker on this site lets you choose a morning picture, type any name, and download a personal card. It runs in your browser; nothing is uploaded."),
    ("Where do the images come from?",
     "Every image was created for WishPics. They are not copied from other sites, which is why the spelling on them is correct — including the Hindi text, which was checked letter by letter."),
]


def home_page():
    gm = BY_CAT["good-morning"]
    # deterministic "today" pick at build time; share.js re-picks daily in the browser
    import datetime
    today_pick = gm[datetime.date.today().timetuple().tm_yday % len(gm)]
    _ti = gm.index(today_pick)
    side_a = gm[(_ti + 1) % len(gm)]
    side_b = BY_CAT["suprabhat"][0]
    gm_cards = "".join(img_card(im) for im in gm[:8])
    cat_cards = "".join(cat_card(c) for c in CATEGORIES)
    fest = [c for c in CATEGORIES if c[0] in ("happy-diwali", "eid-mubarak", "merry-christmas", "happy-holi",
                                             "raksha-bandhan", "pongal-makar-sankranti", "guru-nanak-jayanti")]
    fest_cards = "".join(cat_card(c) for c in fest)
    gm_slugs = json.dumps([im[0] for im in gm])
    occ_options = "".join(
        f'<option value="{c[0]}"{" selected" if c[0] == "happy-birthday" else ""}>{esc(c[1])}</option>'
        for c in CATEGORIES)
    body = f"""
<section class="hero hero-home bleed">
  <div class="hero-grid">
    <div class="hero-copy">
      <p class="eyebrow eyebrow-on-deep">Free greeting images for WhatsApp</p>
      <h1>Good morning &amp; wishes images, <span>made to share.</span></h1>
      <p class="lede">{TOTAL_IMAGES} original pictures in {N_CATS} collections — good morning, सुप्रभात, good night, birthdays and every big festival. Download at full size or send straight to WhatsApp. No sign-up, no watermark.</p>
      <p class="hero-cta"><a class="btn btn-white" href="/good-morning/">Browse Good Morning images</a>
      <a class="btn btn-ghost-deep" href="/name-card/">Put your name on a card</a></p>
      <p class="hero-note">Free, plainly: every image is free for personal sharing. One honest limit — please do not resell the pictures or claim them as your own work.</p>
      <div class="proof-row">
        <div class="stat"><span class="stat-num">{TOTAL_IMAGES}</span><span class="stat-label">Original images</span></div>
        <div class="stat"><span class="stat-num">{N_CATS}</span><span class="stat-label">Collections</span></div>
        <div class="stat"><span class="stat-num">2</span><span class="stat-label">Languages — English &amp; Hindi</span></div>
        <div class="stat"><span class="stat-num">Full size</span><span class="stat-label">Downloads, no watermark</span></div>
      </div>
    </div>
    <div class="hero-collage">
      <figure class="hero-main">
        <a href="{page_url(today_pick)}"><img src="{thumb_url(today_pick)}" alt="{esc(today_pick[4])}" width="540" height="1080"></a>
        <figcaption>Today's pick — {esc(today_pick[3])}</figcaption>
      </figure>
      <div class="hero-side">
        <a href="{page_url(side_a)}"><img src="{thumb_url(side_a)}" alt="{esc(side_a[4])}" loading="lazy" width="540" height="1080"></a>
        <a href="{page_url(side_b)}"><img src="{thumb_url(side_b)}" alt="{esc(side_b[4])}" loading="lazy" width="540" height="1080"></a>
      </div>
      <div class="hero-actions">
        <a class="btn btn-white" href="{img_url(today_pick)}" download data-dl {track_attrs(today_pick)}>Download today's image</a>
        <a class="btn wa" href="{wa_link(today_pick)}" target="_blank" rel="noopener">Share on WhatsApp</a>
      </div>
    </div>
  </div>
</section>
<section class="today">
  <p class="eyebrow">Fresh every morning</p>
  <h2>Today's Good Morning image</h2>
  <div class="today-wrap" data-today data-slugs='{gm_slugs}'>
    {img_card(today_pick)}
  </div>
  <p class="small">A fresh pick every day — come back tomorrow for a new one.</p>
</section>
<section class="maker-promo">
  <p class="eyebrow">Name Card Maker</p>
  <h2>Make it personal — a name card in under 30 seconds</h2>
  <p>Pick a morning picture, type any name — English or हिंदी — and download a personal good morning card, ready for WhatsApp. It runs entirely in your browser, and your last picture, greeting and name are remembered on this device only, so tomorrow's card takes seconds.</p>
  <p><a class="btn" href="/name-card/">Open the free Name Card Maker</a></p>
</section>
<section class="occ-calendar">
  <p class="eyebrow">Never miss a date</p>
  <h2>Birthday &amp; occasion calendar</h2>
  <p>Never miss a birthday again: save the names and dates that matter to you and WishPics keeps them here, shows what is coming up next with a fitting picture, and exports them to your own calendar app. <strong>Saved on this device only</strong> — the names and dates live in your browser (localStorage), are never uploaded, and clearing your browser data removes them.</p>
  <form id="occ-form" class="occ-form">
    <label for="occ-name">Name</label>
    <input id="occ-name" type="text" maxlength="40" placeholder="e.g. Priya, Mummy, Ahmed…" required>
    <label for="occ-date">Date</label>
    <input id="occ-date" type="date" required>
    <label for="occ-occasion">Occasion</label>
    <select id="occ-occasion">{occ_options}</select>
    <button type="submit" class="btn">Save this date</button>
  </form>
  <ul class="occ-list" data-occ-list></ul>
  <p><button type="button" class="btn ghost" data-ics-export>Export my dates (.ics)</button>
  <span class="small">One file with every saved date as a yearly reminder — open it in Google Calendar, Apple Calendar or Outlook and your own calendar will remind you every year.</span></p>
</section>
<section data-coming-wrap hidden>
  <p class="eyebrow">Your calendar</p>
  <h2>Coming up</h2>
  <p class="small">Your next saved occasions, soonest first — each with a fitting picture from its collection, ready to send or turn into a name card.</p>
  <div class="img-grid saved-grid" data-coming-strip></div>
</section>
<section data-fav-wrap hidden>
  <p class="eyebrow">Saved by you</p>
  <h2>My favourites</h2>
  <p class="small">Your saved images — stored on this device only. Nothing is uploaded and no account is needed; tap Save on any image to add it here.</p>
  <div class="img-grid saved-grid" data-fav-strip></div>
</section>
<section data-recent-wrap hidden>
  <p class="eyebrow">Your history</p>
  <h2>Recently downloaded</h2>
  <p class="small">Your download history on this device only. <button type="button" class="link-btn" data-clear-recent>Clear history</button></p>
  <div class="img-grid saved-grid" data-recent-strip></div>
</section>
<section>
  <p class="eyebrow">The favourite</p>
  <h2>Good Morning images</h2>
  <div class="img-grid">{gm_cards}</div>
  <p><a class="btn ghost" href="/good-morning/">See all {len(gm)} good morning images</a></p>
</section>
<section class="band-tint bleed">
  <p class="eyebrow">Every festival</p>
  <h2>Festival wishes</h2>
  <div class="cards">{fest_cards}</div>
</section>
<div class="ad-slot" data-slot="home-mid"></div>
<section>
  <p class="eyebrow">Browse all</p>
  <h2>All collections</h2>
  <div class="cards">{cat_cards}</div>
</section>
<section class="band-tint bleed">
  <p class="eyebrow">How it works</p>
  <h2>How sharing works</h2>
  <div class="steps">
    <div class="step"><strong>1. Pick a picture</strong>Choose a collection — morning, night, birthday or a festival — and open the image you like.</div>
    <div class="step"><strong>2. Download or WhatsApp it</strong>Every image has a Download button (full size) and a WhatsApp button that opens your chats with the image page ready to send.</div>
    <div class="step"><strong>3. Make it personal</strong>Use the free Name Card Maker to put a name on a morning card — it takes ten seconds and runs entirely in your browser.</div>
    <div class="step"><strong>4. Come back tomorrow</strong>A new Today's Image every morning, and festival collections ready before every big day.</div>
  </div>
</section>
<section>
  <p class="eyebrow">Good to know</p>
  <h2>Questions</h2>
  {faq_html(HOME_FAQS)}
</section>
<section class="closing-band bleed">
  <p class="eyebrow">WishPics</p>
  <h2>Send someone a good morning.</h2>
  <p>{TOTAL_IMAGES} original images in {N_CATS} collections — free to download at full size and share on WhatsApp, in English and Hindi.</p>
  <p><a class="btn btn-white" href="/good-morning/">Browse Good Morning images</a></p>
  <p class="closing-note">Free for personal sharing — please do not resell the pictures or claim them as your own work.</p>
</section>
{occasions_script()}
"""
    return page("Good Morning & Wishes Images — Free Download & WhatsApp Share — WishPics",
                f"{TOTAL_IMAGES} original good morning, good night, birthday and festival wishes images in English and Hindi. Free full-size downloads and one-tap WhatsApp sharing.",
                "/", body, faq_ld(HOME_FAQS), '<script src="/assets/js/calendar.js" defer></script>')


def name_card_page():
    templates = BY_CAT["good-morning"][:6]
    tpl = "".join(
        f'<button type="button" class="tpl" data-tpl="{img_url(im)}"><img src="{thumb_url(im)}" alt="{esc(im[4])}" loading="lazy" width="120" height="240"></button>'
        for im in templates)
    body = f"""
<section class="hero hero-compact">
  <p class="kicker">Free tool</p>
  <h1>Put your name on a <span>good morning card</span></h1>
  <p class="lede">Choose a picture, type a name, download a personal good morning card — free. Everything happens in your browser: your name is never uploaded anywhere.</p>
</section>
<p class="next-occasion" data-next-occasion hidden></p>
<section class="tool">
  <div class="tool-controls">
    <label>1. Choose a picture</label>
    <div class="tpl-row">{tpl}</div>
    <label for="nc-greeting">2. Choose the greeting</label>
    <select id="nc-greeting">
      <option>Good Morning</option>
      <option>सुप्रभात</option>
      <option>Good Night</option>
      <option>शुभ रात्रि</option>
      <option>Happy Birthday</option>
      <option>जन्मदिन मुबारक</option>
    </select>
    <label for="nc-name">3. Type the name</label>
    <input id="nc-name" type="text" maxlength="30" placeholder="e.g. Priya, Mummy, Sir…">
    <button type="button" class="btn" id="nc-download">Download my card</button>
    <p class="small">The card is made on your device at full size (1120 × 2240) — ready to send on WhatsApp. Your picture choice, greeting and name are remembered on this device only, so your next card is even quicker — nothing is uploaded.</p>
  </div>
  <div class="tool-preview">
    <canvas id="nc-canvas" width="1120" height="2240"></canvas>
  </div>
</section>
"""
    body += occasions_script()
    ld = breadcrumb_ld([("WishPics", "/"), ("Name Card Maker", "/name-card/")])
    return page("Name Card Maker — Put Your Name on a Good Morning Card — WishPics",
                "Free name card maker: choose a good morning picture, add any name, and download a personal greeting card. Runs in your browser — nothing is uploaded.",
                "/name-card/", body, ld, '<script src="/assets/js/calendar.js" defer></script><script src="/assets/js/namecard.js" defer></script>')


def about_page():
    body = f"""
<section class="hero hero-compact"><h1>About <span>WishPics</span></h1></section>
<section>
<p>WishPics is a free library of greeting images made for the way India actually says good morning:
on WhatsApp, every day, to family and friends. It holds {TOTAL_IMAGES} original pictures in
{N_CATS} collections — mornings, nights, birthdays, thank-yous, and the festivals of every faith,
shared with respect.</p>
<h2>How the images are made</h2>
<ul class="notes">
<li><strong>Original, never copied.</strong> Every picture was created for this site. We do not scrape other websites' images — that is also a copyright line, and it is why our pictures are sharp and our spelling is right.</li>
<li><strong>Checked by eye.</strong> The words on every featured image were read and checked — including the Hindi text (सुप्रभात, शुभ रात्रि, जन्मदिन मुबारक), which was verified letter by letter before the collections were published.</li>
<li><strong>Free for personal use.</strong> Download and share any image for personal, non-commercial use — family groups, friends, status updates. Please do not resell the images or claim them as your own work.</li>
</ul>
<h2>What WishPics will never publish</h2>
<p>No fortune-telling, no "lucky day" or lucky-number claims, no astrology, no gambling or
alcohol content. A greeting is a kind wish — nothing more, and nothing less. Festival greetings
are presented as greetings, with respect for every community that celebrates them.</p>
<h2>Privacy in one line</h2>
<p>The Name Card Maker runs entirely in your browser — names you type are never sent to us or
anyone else. See the <a href="/privacy/">privacy page</a> for the short full story.</p>
<p class="small">Library checked {CHECKED}.</p>
</section>"""
    return page("About WishPics — Original Greeting Images, Made to Share",
                "WishPics is a free library of original good morning and wishes images in English and Hindi, made for WhatsApp sharing. No copied images, no fortune content.",
                "/about/", body)


def privacy_page():
    body = """
<section class="hero hero-compact"><h1>Privacy</h1></section>
<section>
<p>Browsing WishPics asks for nothing: no account, no name, no phone number. The Name Card Maker
runs entirely in your browser — the name you type and the card you make never leave your device.
Downloads are ordinary image files. Favourites, your recent-downloads list, your Name Card
Maker choices and your Birthday &amp; Occasion Calendar (the names and dates you save there) are
stored only in your own browser (localStorage) so the site remembers them for
you — they are never sent to us, and clearing your browser data removes them. The .ics calendar
export is a file your browser generates on your device from those saved dates. This site shows ads
served by Adsterra; ad partners may use cookies to show and measure ads.</p>
</section>"""
    return page("Privacy — WishPics",
                "WishPics needs no account and collects no personal details. The name card maker runs in your browser only.",
                "/privacy/", body)


def not_found():
    return head("Page not found — WishPics", "That page is not here.", "/404.html", noindex=True) + """
<section class="hero hero-compact"><h1>404 — <span>that picture is not in the album</span></h1>
<p class="lede">The page does not exist, but the pictures do:</p>
<p><a class="btn" href="/">See all collections</a></p></section>""" + foot()


PAGES = {}
PAGES["index.html"] = home_page()
for _c in CATEGORIES:
    PAGES[f"{_c[0]}/index.html"] = category_page(_c)
for _im in IMAGES:
    PAGES[f"{_im[1]}/{_im[0]}/index.html"] = image_page(_im)
PAGES["name-card/index.html"] = name_card_page()
PAGES["about/index.html"] = about_page()
PAGES["privacy/index.html"] = privacy_page()
PAGES["404.html"] = not_found()


def build():
    for rel, html in PAGES.items():
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
    urls = [BASE + ("/" if rel == "index.html" else "/" + rel.replace("index.html", "")) for rel in PAGES if rel != "404.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{u}</loc></url>" for u in sorted(urls)]
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    with open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w", encoding="utf-8") as f:
        f.write(INDEXNOW_KEY + "\n")
    manifest = {"name": "WishPics", "short_name": "WishPics", "start_url": "/",
                "display": "standalone", "background_color": "#ffffff", "theme_color": "#FF8F00",
                "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                          {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}
    with open(os.path.join(ROOT, "site.webmanifest"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    print(f"WishPics built: {len(PAGES)} pages (incl. 404), {N_CATS} categories, {TOTAL_IMAGES} images")


if __name__ == "__main__":
    build()
