#!/usr/bin/env python3
"""Regenerate WishPics' og.png (1200x630) with the gift-box logo.

The logo mark (logo.svg / favicon.svg, repo root) is a white gift box
with a bow and an amber ribbon on a #FF8F00 tile. Icon PNGs and
favicon.ico are rendered from logo.svg with the fleet tool
~/workspace/product-hunt-launch/logo-programme/render_icons.py; this
script only rebuilds the OG card, pasting icon-512.png as the mark.
No Devanagari text is drawn here (the PIL system fonts render it as
tofu boxes, which broke the previous OG card)."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACCENT = (255, 143, 0)       # #FF8F00
DARK = (230, 81, 0)          # #E65100
INK = (43, 26, 8)
WHITE = (255, 255, 255)

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
FONT = next((f for f in FONT_CANDIDATES if os.path.exists(f)), None)


def font(size):
    return ImageFont.truetype(FONT, size) if FONT else ImageFont.load_default()


def make_og():
    img = Image.new("RGB", (1200, 630), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1200, 26], fill=ACCENT)
    d.rectangle([0, 604, 1200, 630], fill=ACCENT)
    mark = Image.open(os.path.join(ROOT, "icon-512.png")).convert("RGBA").resize((120, 120))
    img.paste(mark, (70, 70), mark)
    d.text((215, 92), "WishPics", font=font(64), fill=INK)
    d.text((218, 162), "Good morning & wishes images - free to share", font=font(32), fill=DARK)
    d.text((70, 262), "Good Morning - Happy Birthday - Good Night", font=font(44), fill=INK)
    stats = [("123", "original images"), ("23", "collections"), ("2", "EN + Hindi")]
    x = 70
    for big, small in stats:
        d.rounded_rectangle([x, 370, x + 330, 510], radius=18, fill=ACCENT)
        d.text((x + 26, 396), big, font=font(54), fill=WHITE)
        d.text((x + 26, 462), small, font=font(27), fill=WHITE)
        x += 360
    d.text((70, 548), "Download full size - Share on WhatsApp - Put your name on a card",
           font=font(27), fill=(138, 106, 74))
    img.save(os.path.join(ROOT, "assets", "og.png"))
    print("og.png written")


if __name__ == "__main__":
    make_og()
