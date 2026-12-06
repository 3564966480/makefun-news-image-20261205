#!/usr/bin/env python3
"""Build the 1024x1024 news poster for 5 Dec 2026. Deterministic, no network."""
from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
OUT = "/home/hatch/workspace/make-fun/news-image-20261205/entry.png"

def font(name, size):
    paths = [
        f"/usr/share/fonts/truetype/dejavu/{name}",
        f"/usr/share/fonts/truetype/noto/NotoSans-{name}",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()

BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
REG = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), (247, 243, 232))
d = ImageDraw.Draw(img)

# Header
d.rectangle([0, 0, W, 148], fill=(15, 31, 61))
d.text((32, 22), "WORLD NEWS", font=BOLD(64), fill=(255, 255, 255))
d.text((32, 98), "SATURDAY  5  DECEMBER  2026", font=BOLD(30), fill=(255, 200, 60))
d.rectangle([0, 148, W, 156], fill=(200, 40, 40))

panels = [
    # (accent, kicker, headline, big, sub, icon)
    ((170, 25, 25), "PAKISTAN", "HOSTAGE SIEGE\nAT MINE", "8 KILLED", "Reko Diq, Balochistan", "flame"),
    ((90, 40, 160), "UNITED STATES", "FORT HOOD\nEXECUTION", "FIRING SQUAD", "First in decades", "gavel"),
    ((30, 90, 160), "STRAIT OF HORMUZ", "F-16 DOWN\nNEAR HORMUZ", "PILOT RESCUED", "Iran: friendly fire", "jet"),
    ((200, 40, 40), "UKRAINE", "RUSSIA STRIKES\nKYIV", "12+ KILLED", "Missiles, Dnipro dam", "blast"),
    ((200, 90, 20), "CHINA", "TUNNEL TRUCK\nFIRE", "26 KILLED", "Fujian highway tunnel", "flame"),
    ((0, 110, 110), "SPACE", "CHINA SAMPLES\nASTEROID", "TIANWEN-2", "Smallest body sampled", "asteroid"),
]

# grid: 3 cols x 2 rows, margins 24, gaps 16
mx, my, gap = 24, 172, 16
pw = (W - 2*mx - 2*gap) // 3
ph = 380
for i, (accent, kicker, headline, big, sub, icon) in enumerate(panels):
    col, row = i % 3, i // 3
    x0 = mx + col * (pw + gap)
    y0 = my + row * (ph + gap)
    x1, y1 = x0 + pw, y0 + ph
    d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=(255, 255, 255), outline=(200, 195, 180), width=2)
    d.rectangle([x0, y0, x1, y0+44], fill=accent)
    # kicker text centred in strip
    d.text((x0+pw/2, y0+10), kicker, font=BOLD(22), fill=(255,255,255), anchor="ma")
    cx, cy = x0+pw/2, y0+150
    # icons, drawn simply and boldly
    if icon == "blast":
        pts = []
        for k in range(16):
            r = 62 if k % 2 == 0 else 28
            a = math.pi*k/8 - math.pi/2
            pts.append((cx + r*math.cos(a), cy + r*math.sin(a)))
        d.polygon(pts, fill=(255, 170, 0), outline=(200,40,40), width=3)
        d.ellipse([cx-18, cy-18, cx+18, cy+18], fill=(200,40,40))
    elif icon == "flame":
        d.polygon([(cx, cy-62), (cx+42, cy+20), (cx+18, cy+20), (cx+34, cy+52), (cx-34, cy+52), (cx-18, cy+20), (cx-42, cy+20)], fill=(220, 60, 30))
        d.ellipse([cx-14, cy+18, cx+14, cy+46], fill=(255, 200, 60))
    elif icon == "gavel":
        # gavel head (thick bar perpendicular to handle) + handle + base
        d.line([(cx+8, cy-56), (cx+60, cy-4)], fill=(140, 80, 30), width=26)
        d.line([(cx-46, cy+46), (cx+34, cy-34)], fill=(90, 50, 20), width=14)
        d.line([(cx-58, cy+58), (cx+58, cy+58)], fill=(90, 40, 160), width=8)
    elif icon == "jet":
        # simple jet silhouette, nose to the right
        d.polygon([(cx-64, cy), (cx+10, cy-16), (cx+68, cy), (cx+10, cy+16)], fill=(30, 90, 160))
        d.polygon([(cx-16, cy-8), (cx-44, cy-52), (cx-58, cy-50), (cx-34, cy-8)], fill=(30, 90, 160))
        d.polygon([(cx-16, cy+8), (cx-44, cy+52), (cx-58, cy+50), (cx-34, cy+8)], fill=(30, 90, 160))
        d.polygon([(cx-64, cy), (cx-80, cy-28), (cx-80, cy+28)], fill=(20, 60, 120))
    elif icon == "asteroid":
        d.ellipse([cx-58, cy-58, cx+58, cy+58], fill=(120, 110, 100))
        d.ellipse([cx-38, cy-30, cx-12, cy-4], fill=(90, 82, 74))
        d.ellipse([cx+8, cy+14, cx+34, cy+40], fill=(90, 82, 74))
        d.ellipse([cx+18, cy-44, cx+36, cy-26], fill=(90, 82, 74))
        d.ellipse([cx-88, cy-88, cx+88, cy+88], outline=(0, 110, 110), width=4)
        for sx, sy in ((-78, -20), (80, -52), (70, 62)):
            d.ellipse([sx-5, sy-5, sx+5, sy+5], fill=(255, 200, 60))
    # headline
    y = y0 + 228
    for line in headline.split("\n"):
        d.text((x0+pw/2, y), line, font=BOLD(30), fill=(20,20,20), anchor="ma")
        y += 38
    # big number / fact
    d.text((x0+pw/2, y+6), big, font=BOLD(34), fill=accent, anchor="ma")
    d.text((x0+pw/2, y+52), sub, font=REG(21), fill=(90,85,75), anchor="ma")

# footer
d.text((W/2, 972), "S&P 500 -1.5%  ·  Bitcoin below $41,000  ·  Sources: AP  •  Reuters  •  5 Dec 2026",
       font=REG(20), fill=(90,85,75), anchor="ma")

img.save(OUT, format="PNG", optimize=True)
print(OUT)
import os
print("bytes:", os.path.getsize(OUT), "size:", img.size)
