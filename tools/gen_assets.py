#!/usr/bin/env python3
"""Generate WishPics' og.png + favicon/icon PNGs (PIL).
Run once; outputs are committed. Colour #FF8F00 on pure white.
The logo mark is a sun: a white disc with rays on a marigold tile."""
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


def draw_sun(d, cx, cy, r, colour, ray_len=None, width=9):
    import math
    ray_len = ray_len or r * 0.55
    for i in range(8):
        a = math.pi / 4 * i
        x1 = cx + (r + r * 0.18) * math.cos(a)
        y1 = cy + (r + r * 0.18) * math.sin(a)
        x2 = cx + (r + r * 0.18 + ray_len) * math.cos(a)
        y2 = cy + (r + r * 0.18 + ray_len) * math.sin(a)
        d.line([x1, y1, x2, y2], fill=colour, width=width)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)


def make_og():
    img = Image.new("RGB", (1200, 630), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1200, 26], fill=ACCENT)
    d.rectangle([0, 604, 1200, 630], fill=ACCENT)
    d.rounded_rectangle([70, 70, 190, 190], radius=26, fill=ACCENT)
    draw_sun(d, 130, 130, 30, WHITE, width=7)
    d.text((215, 105), "WishPics", font=font(64), fill=INK)
    d.text((218, 168), "Good morning & wishes images — free to share", font=font(33), fill=DARK)
    d.text((70, 268), "Good Morning · सुप्रभात · Happy Birthday", font=font(48), fill=INK)
    stats = [("123", "original images"), ("23", "collections"), ("2", "languages — EN + Hindi")]
    x = 70
    for big, small in stats:
        d.rounded_rectangle([x, 380, x + 330, 520], radius=18, fill=ACCENT)
        d.text((x + 26, 408), big, font=font(54), fill=WHITE)
        d.text((x + 26, 472), small, font=font(27), fill=WHITE)
        x += 360
    d.text((70, 552), "Download full size · Share on WhatsApp · Put your name on a card",
           font=font(28), fill=(138, 106, 74))
    img.save(os.path.join(ROOT, "assets", "og.png"))
    print("og.png written")


def make_icon(size, path):
    img = Image.new("RGB", (size, size), ACCENT)
    d = ImageDraw.Draw(img)
    draw_sun(d, size / 2, size / 2, size * 0.21, WHITE, width=max(3, int(size * 0.045)))
    img.save(os.path.join(ROOT, path))
    print(path, "written")


if __name__ == "__main__":
    make_og()
    make_icon(16, "favicon-16.png")
    make_icon(32, "favicon-32.png")
    make_icon(180, "apple-touch-icon.png")
    make_icon(192, "icon-192.png")
    make_icon(512, "icon-512.png")
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           '<rect width="64" height="64" rx="13" fill="#FF8F00"/>'
           '<circle cx="32" cy="32" r="10" fill="#ffffff"/>'
           '<g stroke="#ffffff" stroke-width="4" stroke-linecap="round">'
           '<line x1="32" y1="8" x2="32" y2="15"/><line x1="32" y1="49" x2="32" y2="56"/>'
           '<line x1="8" y1="32" x2="15" y2="32"/><line x1="49" y1="32" x2="56" y2="32"/>'
           '<line x1="15" y1="15" x2="20" y2="20"/><line x1="44" y1="44" x2="49" y2="49"/>'
           '<line x1="49" y1="15" x2="44" y2="20"/><line x1="20" y1="44" x2="15" y2="49"/>'
           '</g></svg>')
    with open(os.path.join(ROOT, "assets", "img", "favicon.svg"), "w") as fh:
        fh.write(svg)
    print("favicon.svg written")
