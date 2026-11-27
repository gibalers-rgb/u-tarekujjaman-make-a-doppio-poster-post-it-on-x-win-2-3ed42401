#!/usr/bin/env python3
"""Build the Doppio poster (1200x675 PNG) with PIL.

The official Doppio logo is drawn from the exact geometry of the SVG in the
brief (viewBox 0 0 330 100): circle (42,46) r26, circle (62,58) r22, the
second circle's overlap filled #F4A47E clipped to the first circle, and the
wordmark "Doppio" in Outfit 700 at size 50 with the second "p" in #F0664A.
On the dark background the brief says to change every #3B2C56 to #F3EEE9.
All copy uses only facts from the brief.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 675
BG = (0x3B, 0x2C, 0x56)      # deep Doppio purple
CREAM = (0xF3, 0xEE, 0xE9)
CORAL = (0xF0, 0x66, 0x4A)
PEACH = (0xF4, 0xA4, 0x7E)
MUTED = (0xC9, 0xBF, 0xD6)   # soft lavender-grey for secondary text

FONT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Outfit-Bold.ttf")


def font(size, weight=700):
    f = ImageFont.truetype(FONT_PATH, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def text_width(draw, s, f):
    return draw.textlength(s, font=f)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")

# ---- subtle decorative sound-wave bars, top-right, below the site link ----
import random
random.seed(7)
for i in range(14):
    x = 1010 + i * 13
    hgt = random.randint(18, 60)
    d.rounded_rectangle([x, 150 - hgt // 2, x + 6, 150 + hgt // 2],
                        radius=3, fill=CORAL + (70,))

# ---- official logo, scaled 1.7x, top-left ----
s = 1.7
ox, oy = 72, 58  # top-left of the logo box

# first circle (dark-bg variant: cream instead of #3B2C56)
cx1, cy1, r1 = ox + 42 * s, oy + 46 * s, 26 * s
d.ellipse([cx1 - r1, cy1 - r1, cx1 + r1, cy1 + r1], fill=CREAM)
# second circle coral
cx2, cy2, r2 = ox + 62 * s, oy + 58 * s, 22 * s
d.ellipse([cx2 - r2, cy2 - r2, cx2 + r2, cy2 + r2], fill=CORAL)
# overlap of second circle inside first circle, peach
mask = Image.new("L", (W, H), 0)
md = ImageDraw.Draw(mask)
md.ellipse([cx1 - r1, cy1 - r1, cx1 + r1, cy1 + r1], fill=255)
peach = Image.new("RGB", (W, H), PEACH)
img.paste(peach, (0, 0), mask)
# re-draw second circle's non-overlap part? paste put peach over the whole
# first circle; restore: redraw first circle cream, then coral circle clipped
# by drawing peach only where both circles overlap.
d = ImageDraw.Draw(img, "RGBA")
d.ellipse([cx1 - r1, cy1 - r1, cx1 + r1, cy1 + r1], fill=CREAM)
# overlap mask = intersection of the two circles
inter = Image.new("L", (W, H), 0)
idraw = ImageDraw.Draw(inter)
idraw.ellipse([cx1 - r1, cy1 - r1, cx1 + r1, cy1 + r1], fill=255)
idraw2 = ImageDraw.Draw(Image.new("L", (W, H), 0))
tmp = Image.new("L", (W, H), 0)
td = ImageDraw.Draw(tmp)
td.ellipse([cx2 - r2, cy2 - r2, cx2 + r2, cy2 + r2], fill=255)
from PIL import ImageChops
inter = ImageChops.multiply(inter, tmp)
img.paste(peach, (0, 0), inter)
d = ImageDraw.Draw(img, "RGBA")
# coral circle outside the overlap: draw full coral circle, then re-apply
# the peach overlap on top (already done) -- but full coral would cover the
# cream circle's right edge outside the overlap only if drawn after; order:
# cream circle, coral circle, peach intersection. Redo in that order cleanly:
d.ellipse([cx1 - r1, cy1 - r1, cx1 + r1, cy1 + r1], fill=CREAM)
d.ellipse([cx2 - r2, cy2 - r2, cx2 + r2, cy2 + r2], fill=CORAL)
img.paste(peach, (0, 0), inter)
d = ImageDraw.Draw(img, "RGBA")

# wordmark: "Dop" cream + "p" coral + "io" cream, Outfit 700, size 50*s
wf = font(int(50 * s), 700)
tx, ty = ox + 100 * s, oy + 68 * s  # baseline y
d.text((tx, ty), "Dop", font=wf, fill=CREAM, anchor="ls")
w_dop = text_width(d, "Dop", wf)
d.text((tx + w_dop, ty), "p", font=wf, fill=CORAL, anchor="ls")
w_p = text_width(d, "p", wf)
d.text((tx + w_dop + w_p, ty), "io", font=wf, fill=CREAM, anchor="ls")

# ---- headline ----
hx, hy = 72, 300
f_head = font(76, 700)
d.text((hx, hy), "Every word of the meeting.", font=f_head, fill=CREAM)
d.text((hx, hy + 88), "None of the note-taking.", font=f_head, fill=CREAM)
# coral underline under second line, full width of the line
line2 = "None of the note-taking."
w_line2 = text_width(d, line2, f_head)
d.rounded_rectangle([hx, hy + 88 + 84, hx + w_line2, hy + 88 + 92], radius=4, fill=CORAL)

# ---- subline: Bangla-English mid-sentence ----
f_sub = font(34, 500)
d.text((hx, 512), "Bangla to English, mid-sentence. Doppio keeps up.",
       font=f_sub, fill=MUTED)

# ---- feature chips row ----
chips = ["60+ languages", "No bot joins", "Audio never kept", "2 hrs free / month"]
f_chip = font(28, 600)
cx = hx
cy = 566
for chip in chips:
    wch = text_width(d, chip, f_chip) + 36
    d.rounded_rectangle([cx, cy, cx + wch, cy + 52], radius=26,
                        outline=CORAL, width=2)
    d.text((cx + 18, cy + 26), chip, font=f_chip, fill=CREAM, anchor="lm")
    cx += wch + 16

# ---- bottom-right: site ----
f_site = font(30, 700)
site = "heydoppio.com"
w_site = text_width(d, site, f_site)
d.text((W - 72 - w_site, 62), site, font=f_site, fill=PEACH)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "doppio-poster.png")
img.save(out, "PNG")
print("saved", out)
