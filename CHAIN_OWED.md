# Chain owed — WishPics launch

Repo-complete 7 Dec 2026; **LIVE 7 Dec 2026 at
https://wishes-images.pages.dev**. Remaining steps below need the owner's
signed-in Chrome sitting — batch with the other new sites.

1. **GitHub repo** `imadu020/wishes-images` — DONE (created + `main` pushed).
2. **Cloudflare Pages** project `wishes-images` — DONE. **Live URL
   confirmed: https://wishes-images.pages.dev** (the plain project name,
   not the assumed wishpics domain). `BASE` in `build.py` updated from
   https://wishes-images.pages.dev and the site rebuilt (151 pages; sitemap/
   canonical/OG all on the real domain).
3. **IndexNow** — run `tools/submit_indexnow.py` once live
   (key `57b7661f6331eea6d0f602eaa39fae1c`, key file already at repo root).
4. **Google Search Console** — add property + submit sitemap
   (verification meta already in every head).
5. **Bing Webmaster** — add + verify + sitemap (meta already in every head).
6. **GA4** — create property → paste the measurement ID as a gtag block in
   `build.py`'s `head()` at the marked comment → rebuild.
7. **Adsterra — OWED, itemised (Wave 4, 7 Dec 2026).** Nothing is wired:
   `assets/js/ads.js` holds only commented PASTE_ placeholders and
   `smartlink: ""`; no key, host or Smartlink URL has been invented.
   Owed in the owner's signed-in sitting, in this order:
   a. **Registration** — register wishes-images.pages.dev on Adsterra, adult OFF.
      **No popunder, no social bar — ever.**
   b. **Units to create** — 728×90 (slot `page-top`), 300×250 (slot
      `page-bottom`), Native banner (slot `page-bottom`).
   c. **In-content slot structures — ALREADY BUILT (Wave 4)** — labelled
      ("Advertisement" label is added by ads.js when a slot fills), in-flow,
      never covering an image and never styled like a greeting card:
      `home-mid` (homepage, between Festival wishes and All collections),
      `collection-mid` (every collection page, mid-grid), `image-below`
      (every image page, below the image + share row). Each needs its own
      300×250 invoke key (or one shared 300×250 key, owner's call) pasted
      into the matching commented line in `assets/js/ads.js`.
   d. **Smartlink** — create the Smartlink unit → paste the real URL into
      the footer as the labelled "Sponsored" link per the fleet pattern
      AND set `smartlink:` in `assets/js/ads.js` (see item 11).
8. **WebMint hub card** — add WishPics (`#FF8F00`) to the hub.
9. **Sibling fleet directories** — WishPics is already listed in this site's
   own directory; add it to sibling sites' directories on their next rebuild.
10. **Pinterest pack** — greeting images are a natural Pinterest fit; prepare
    a pin pack (title/board/description/alt per image) as a growth follow-up.
11. **DOWNLOAD PATTERN — owed-with-keys, do NOT wire early (Wave 4).**
    Image downloads on WishPics are GENUINE (a real full-size .jpg via the
    `download` attribute). No real Adsterra Smartlink URL exists in this
    repo today, so **no Smartlink is wired to any download button** and no
    download is intercepted, delayed or redirected. When the real Smartlink
    URL lands (item 7d), wire it in the SAME pass, exactly like this:
    once per browser session only, the first download click also opens the
    Smartlink in a new tab; the download itself proceeds untouched and
    immediately, and every later download in that session is plain. Until
    that pass, downloads stay 100% direct.
    **Wave D addition (7 Dec 2026):** the Birthday & Occasion Calendar's
    .ics export (`wishpics-occasions.ics`, generated in the browser from
    the visitor's saved dates) is a second GENUINE download, also left
    100% direct and unwired — wire it in the same keys pass, same
    once-per-session pattern, download first and untouched.
