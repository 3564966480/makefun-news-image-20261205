#!/usr/bin/env python3
"""Build entry.png: a 1024x1024 poster summing up Friday 5 December 2026
world news in six panels, plus a markets footer.

Run:  python3 build_image.py
Writes entry.png next to this script. Fully deterministic: no timestamps,
no randomness, fixed fonts, fixed layout.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

BG = (13, 22, 38)          # deep navy
PANEL = (24, 37, 58)       # panel navy
PANEL_EDGE = (58, 92, 130) # panel border
HEADER_BG = (176, 32, 40)  # red header band
FOOTER_BG = (10, 16, 28)   # footer band
ACCENT_RULE = (232, 122, 54)  # accent rule under the subtitle
WHITE = (240, 244, 248)
MUTED = (168, 184, 202)
ACCENTS = [
    (232, 122, 54),   # orange
    (64, 160, 220),   # blue
    (96, 196, 120),   # green
    (226, 92, 110),   # rose
    (240, 200, 80),   # amber
    (150, 120, 220),  # violet
]

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def load(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = load(44, bold=True)
F_TAG = load(24, bold=True)
F_HEAD = load(30, bold=True)
F_BODY = load(26)
F_FOOT = load(24, bold=True)

STORIES = [
    ("PAKISTAN", "Hostage crisis at Reko Diq mine",
     "Gunmen seized the remote copper-and-gold mine; eight people were killed."),
    ("UNITED STATES", "Fort Hood shooter executed",
     "The military carried out the execution of the soldier behind the Fort Hood shooting."),
    ("STRAIT OF HORMUZ", "F-16 fighter jet crashes",
     "A US F-16 went down in the Strait of Hormuz; the pilot's fate was under investigation."),
    ("UKRAINE", "Russian strike hits Kyiv",
     "Missiles struck the Ukrainian capital, killing at least twelve people."),
    ("CHINA", "Tunnel truck fire in Fujian",
     "A truck caught fire inside a Fujian tunnel; twenty-six people died."),
    ("CHINA", "Tianwen-2 samples an asteroid",
     "China's Tianwen-2 probe began collecting material from a distant asteroid."),
]


def wrap(draw, text, font, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_panel(draw, idx, x, y, pw, ph):
    tag, head, body = STORIES[idx]
    accent = ACCENTS[idx]
    draw.rounded_rectangle([x, y, x + pw, y + ph], radius=18,
                           fill=PANEL, outline=PANEL_EDGE, width=2)
    # number badge
    cx, cy, r = x + 46, y + 46, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=accent)
    num = str(idx + 1)
    tw = draw.textlength(num, font=F_TAG)
    draw.text((cx - tw / 2, cy - 15), num, font=F_TAG, fill=(16, 20, 30))
    # country tag
    draw.text((x + 88, y + 30), tag, font=F_TAG, fill=accent)
    # headline, wrapped
    inner = pw - 56
    lines = wrap(draw, head, F_HEAD, inner)
    ty = y + 84
    for line in lines:
        draw.text((x + 28, ty), line, font=F_HEAD, fill=WHITE)
        ty += 38
    # body, wrapped
    blines = wrap(draw, body, F_BODY, inner)
    by = ty + 10
    for line in blines:
        draw.text((x + 28, by), line, font=F_BODY, fill=MUTED)
        by += 34


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # header band
    draw.rectangle([0, 0, W, 118], fill=HEADER_BG)
    title = "WORLD NEWS  —  FRIDAY 5 DECEMBER 2026"
    tw = draw.textlength(title, font=F_TITLE)
    draw.text(((W - tw) / 2, 34), title, font=F_TITLE, fill=WHITE)
    draw.text((28, 128), "Six stories that defined the day",
              font=F_BODY, fill=MUTED)
    # thin accent rule under the subtitle
    draw.line([28, 166, W - 28, 166], fill=ACCENT_RULE, width=3)

    # six panels: 2 columns x 3 rows
    gap, margin = 24, 28
    pw = (W - 2 * margin - gap) // 2
    ph = 236
    top = 176
    for i in range(6):
        col, row = i % 2, i // 2
        x = margin + col * (pw + gap)
        y = top + row * (ph + gap)
        draw_panel(draw, i, x, y, pw, ph)

    # footer band
    fy = H - 74
    draw.rectangle([0, fy, W, H], fill=FOOTER_BG)
    foot = "MARKETS:  S&P 500  -1.5%      BITCOIN  below $41,000"
    fw = draw.textlength(foot, font=F_FOOT)
    draw.text(((W - fw) / 2, fy + 22), foot, font=F_FOOT, fill=(240, 200, 80))

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
