#!/usr/bin/env python3
"""Submit all WishPics sitemap URLs to IndexNow. Run ONLY after
the site is live and the key file is reachable at the site root."""
import re, urllib.request, json
BASE = "https://wishes-images.pages.dev"
KEY = "57b7661f6331eea6d0f602eaa39fae1c"
sm = urllib.request.urlopen(BASE + "/sitemap.xml", timeout=30).read().decode()
urls = re.findall(r"<loc>(.*?)</loc>", sm)
payload = {"host": "wishes-images.pages.dev", "key": KEY,
           "keyLocation": f"{BASE}/{KEY}.txt", "urlList": urls}
req = urllib.request.Request("https://api.indexnow.org/indexnow",
                             data=json.dumps(payload).encode(),
                             headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=30) as r:
    print("IndexNow:", r.status, f"({len(urls)} URLs)")
