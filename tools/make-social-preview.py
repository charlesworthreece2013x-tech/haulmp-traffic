#!/usr/bin/env python3
"""Build social-preview.jpg (1280 x 640) from hero-2.webp.

Needs Pillow:  python3 -m pip install pillow
Run from anywhere:  python3 tools/make-social-preview.py

The card uses the Barlow font (SIL Open Font License, Google Fonts).
The script downloads the font files to a temporary folder when
tools/fonts/ does not hold them.
"""

import os
import tempfile
import urllib.request

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_URL = "https://github.com/google/fonts/raw/main/ofl/barlow/"
FONT_FILES = ["Barlow-ExtraBold.ttf", "Barlow-SemiBold.ttf", "Barlow-Medium.ttf"]
OUT = os.path.join(ROOT, "social-preview.jpg")
W, H = 1280, 640


def font_dir():
    local = os.path.join(ROOT, "tools", "fonts")
    if all(os.path.exists(os.path.join(local, name)) for name in FONT_FILES):
        return local
    folder = tempfile.mkdtemp(prefix="barlow-")
    for name in FONT_FILES:
        print("Downloading", name)
        urllib.request.urlretrieve(FONT_URL + name, os.path.join(folder, name))
    return folder


def build():
    folder = font_dir()

    def font(name, size):
        return ImageFont.truetype(os.path.join(folder, name), size)

    bg = Image.open(os.path.join(ROOT, "hero-2.webp")).convert("RGB")
    scale = max(W / bg.width, H / bg.height)
    bg = bg.resize((round(bg.width * scale), round(bg.height * scale)), Image.LANCZOS)
    # Keep the trucks a little to the right so the text on the left stays clear.
    left = int((bg.width - W) * 0.62)
    top = (bg.height - H) // 2
    bg = bg.crop((left, top, left + W, top + H))

    # Dark overlay: strong on the left, light on the right, a soft fade at the bottom.
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for x in range(W):
        t = min(1.0, x / 920.0)
        a = int(232 * (1 - t) ** 1.25) + 46
        d.line([(x, 0), (x, H)], fill=(16, 20, 24, min(255, a)))
    for y in range(H - 120, H):
        a = int(120 * (y - (H - 120)) / 120)
        d.line([(0, y), (W, y)], fill=(10, 13, 16, a))
    img = Image.alpha_composite(bg.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(img)

    ink, muted, blue, link, green = "#edf1f5", "#d5dee8", "#2f9bf0", "#9fd0ff", "#8fe3a4"

    # Top pill: green live dot and label.
    label = "LIVE  ·  HAULMP FAN DASHBOARD"
    f_pill = font("Barlow-SemiBold.ttf", 23)
    tw = d.textlength(label, font=f_pill)
    x0, y0 = 64, 78
    d.rounded_rectangle([x0, y0, x0 + tw + 74, y0 + 46], radius=23, fill=(21, 27, 33), outline="#2b6a44", width=2)
    d.ellipse([x0 + 20, y0 + 17, x0 + 32, y0 + 29], fill="#3fb950")
    d.text((x0 + 44, y0 + 8), label, font=f_pill, fill=green)

    # Title.
    f_title = font("Barlow-ExtraBold.ttf", 88)
    d.text((60, 150), "HaulMP traffic,", font=f_title, fill=ink)
    d.text((60, 240), "live from the road", font=f_title, fill=blue)

    # Subtitle.
    f_sub = font("Barlow-Medium.ttf", 29)
    d.text((64, 372), "Drivers online now  ·  servers  ·  24h to 30-day charts", font=f_sub, fill=muted)
    d.text((64, 412), "busiest hours of the week  ·  cities  ·  companies", font=f_sub, fill=muted)

    # Link.
    f_url = font("Barlow-SemiBold.ttf", 25)
    d.text((64, 536), "charlesworthreece2013x-tech.github.io/haulmp-traffic", font=f_url, fill=link)

    # Small chips at the bottom right.
    f_chip = font("Barlow-SemiBold.ttf", 21)
    cx = W - 64
    for text in reversed(["Fan-made", "Free", "No sign-in"]):
        cw = int(d.textlength(text, font=f_chip)) + 30
        cx -= cw
        d.rounded_rectangle([cx, 536, cx + cw, 574], radius=19, fill=(16, 20, 24), outline="#303942", width=2)
        d.text((cx + 15, 543), text, font=f_chip, fill=muted)
        cx -= 10

    # Bottom colour bar in the page footer colours.
    seg = W // 4
    for i, colour in enumerate(["#e0524b", "#f2c14e", "#3fb950", "#1689e8"]):
        d.rectangle([i * seg, H - 7, (i + 1) * seg if i < 3 else W, H], fill=colour)

    img.save(OUT, "JPEG", quality=90, optimize=True, progressive=True, subsampling=1)
    print("Saved", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
