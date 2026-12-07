# Chain owed — WishPics launch

Repo-complete 7 Dec 2026; not live yet. All steps below need the owner's
signed-in Chrome sitting (the launch sitting already in progress for the
fleet) — batch with the other new sites.

1. **GitHub repo** `imadu020/wishes-images` — create + push `main`
   (the fleet PAT cannot create repos).
2. **Cloudflare Pages** project `wishes-images` — legacy Git-import flow;
   production branch `main`, framework None, build command empty, output `/`.
   Confirms the live URL — `build.py` assumes https://wishpics.pages.dev;
   if a suffixed URL is issued, update `BASE` in `build.py` and rebuild.
3. **IndexNow** — run `tools/submit_indexnow.py` once live
   (key `57b7661f6331eea6d0f602eaa39fae1c`, key file already at repo root).
4. **Google Search Console** — add property + submit sitemap
   (verification meta already in every head).
5. **Bing Webmaster** — add + verify + sitemap (meta already in every head).
6. **GA4** — create property → paste the measurement ID as a gtag block in
   `build.py`'s `head()` at the marked comment → rebuild.
7. **Adsterra** — register the site (adult OFF; Native + 300×250 + 728×90 +
   labelled Smartlink; **no popunder, no social bar**) → paste invoke keys
   into `assets/js/ads.js` and the Smartlink into the footer per the fleet
   pattern.
8. **WebMint hub card** — add WishPics (`#FF8F00`) to the hub.
9. **Sibling fleet directories** — WishPics is already listed in this site's
   own directory; add it to sibling sites' directories on their next rebuild.
10. **Pinterest pack** — greeting images are a natural Pinterest fit; prepare
    a pin pack (title/board/description/alt per image) as a growth follow-up.
