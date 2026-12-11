#!/usr/bin/env python3
"""draw.py — draws the fridge at 3 a.m. in code (PIL) -> entry.png 1024x1024.

Scene: "The Great Egg-scape". One egg sneaks out of its carton at 3 a.m.
with a tiny suitcase while the other eggs sleep; the fridge bulb glows above
and a small wall clock reads 3:00. No words carry the joke.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1024
OUT = "entry.png"

# ---------- palette ----------
INK      = (10, 26, 32)      # darkest fridge corner
WALL_TOP = (24, 58, 68)      # upper wall
WALL_BOT = (9, 24, 30)       # lower wall
SHELF    = (44, 76, 85)      # shelf board
SHELF_HI = (86, 122, 130)    # shelf front edge
BULB     = (255, 214, 138)   # warm bulb light
EGG      = (255, 246, 224)   # egg shell
EGG_SH   = (232, 211, 168)   # egg shading
CARTON   = (198, 164, 102)   # kraft carton
CARTON_D = (164, 128, 72)    # carton dark
SUIT     = (122, 74, 33)     # suitcase brown
SUIT_D   = (90, 52, 22)
SCARF    = (198, 52, 44)     # little red scarf
CREAM    = (245, 239, 220)   # clock face
DARK     = (28, 32, 34)      # outlines / faces

def vgrad(top, bottom):
    """Vertical gradient as an RGB image."""
    t = np.linspace(0, 1, H)[:, None, None]
    a = np.array(top, dtype=float)[None, None, :]
    b = np.array(bottom, dtype=float)[None, None, :]
    arr = (a + (b - a) * t).astype(np.uint8)
    return Image.fromarray(np.repeat(arr, W, axis=1), "RGB")

def radial_glow(size, color, max_alpha):
    """Soft radial glow sprite (RGBA), brightest at centre."""
    y, x = np.mgrid[0:size, 0:size]
    d = np.sqrt((x - size / 2) ** 2 + (y - size / 2) ** 2) / (size / 2)
    a = np.clip(1 - d, 0, 1) ** 2.2 * max_alpha
    arr = np.zeros((size, size, 4), dtype=np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = color
    arr[..., 3] = a.astype(np.uint8)
    return Image.fromarray(arr, "RGBA")

def soft_shadow(base, box, blur=18, alpha=110):
    """Blurred black ellipse shadow pasted onto base (RGBA layer)."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(box, fill=(0, 0, 0, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(layer)

def egg_face(d, cx, cy, kind, s=1.0):
    """Face on an egg centred at (cx, cy); kind: 'sleep' | 'awake' | 'peek'."""
    if kind == "sleep":
        # closed eyes: downward arcs; tiny smile
        d.arc([cx - 26 * s, cy - 18 * s, cx - 6 * s, cy + 2 * s], 0, 180, fill=DARK, width=4)
        d.arc([cx + 6 * s, cy - 18 * s, cx + 26 * s, cy + 2 * s], 0, 180, fill=DARK, width=4)
        d.arc([cx - 10 * s, cy + 8 * s, cx + 10 * s, cy + 22 * s], 0, 180, fill=DARK, width=3)
    elif kind == "awake":
        # determined dot eyes, raised brows, confident smile
        d.ellipse([cx - 24 * s, cy - 16 * s, cx - 12 * s, cy - 4 * s], fill=DARK)
        d.ellipse([cx + 12 * s, cy - 16 * s, cx + 24 * s, cy - 4 * s], fill=DARK)
        d.line([cx - 28 * s, cy - 28 * s, cx - 10 * s, cy - 34 * s], fill=DARK, width=4)
        d.line([cx + 10 * s, cy - 34 * s, cx + 28 * s, cy - 28 * s], fill=DARK, width=4)
        d.arc([cx - 14 * s, cy + 6 * s, cx + 14 * s, cy + 26 * s], 0, 180, fill=DARK, width=4)
    elif kind == "peek":
        d.ellipse([cx - 14 * s, cy - 12 * s, cx - 4 * s, cy - 2 * s], fill=DARK)
        d.ellipse([cx + 4 * s, cy - 12 * s, cx + 14 * s, cy - 2 * s], fill=DARK)

def blush(d, cx, cy, s=1.0):
    d.ellipse([cx - 34 * s, cy + 2 * s, cx - 20 * s, cy + 12 * s], fill=(242, 160, 160))
    d.ellipse([cx + 20 * s, cy + 2 * s, cx + 34 * s, cy + 12 * s], fill=(242, 160, 160))

def draw_egg(d, cx, top, w, h, kind, s=1.0, shade=True):
    """Egg body (ellipse) + shading + face. Returns body bbox."""
    box = [cx - w / 2, top, cx + w / 2, top + h]
    d.ellipse(box, fill=EGG, outline=DARK, width=3)
    if shade:
        # crescent shading on the lower right
        d.arc([cx - w / 2 + 6, top + h * 0.35, cx + w / 2 - 2, top + h - 4],
              -40, 95, fill=EGG_SH, width=7)
    egg_face(d, cx, top + h * 0.42, kind, s)
    blush(d, cx, top + h * 0.42, s)
    return box

# ---------- canvas ----------
img = vgrad(WALL_TOP, WALL_BOT).convert("RGBA")
d = ImageDraw.Draw(img)

# vignette: darken the corners
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.rectangle([0, 0, W, H], fill=(0, 0, 0, 0))
for r in range(700, 200, -40):
    vd.ellipse([W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r],
               outline=(0, 0, 0, 10), width=40)
img.alpha_composite(vig)

# warm bulb glow, top centre
glow = radial_glow(760, BULB, 150)
img.alpha_composite(glow, (W // 2 - 380, -190))
# bulb fixture
d = ImageDraw.Draw(img)
d.rounded_rectangle([472, 18, 552, 62], radius=12, fill=(226, 222, 208), outline=DARK, width=3)
d.ellipse([486, 52, 538, 96], fill=(255, 236, 170), outline=DARK, width=3)
# light cone down to the shelf
cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(cone)
cd.polygon([(512, 96), (300, 640), (724, 640)], fill=(255, 214, 138, 26))
cone = cone.filter(ImageFilter.GaussianBlur(24))
img.alpha_composite(cone)

# ---------- upper background shelf (dim, out of focus feel) ----------
d = ImageDraw.Draw(img)
d.rectangle([0, 318, W, 348], fill=(30, 52, 59))
d.rectangle([0, 318, W, 322], fill=(58, 86, 94))
# dim milk carton, upper right
d.rounded_rectangle([716, 196, 792, 318], radius=6, fill=(52, 72, 80), outline=(24, 40, 46), width=3)
d.polygon([(716, 196), (754, 168), (792, 196)], fill=(44, 62, 70))
# dim jam jar, upper left
d.rounded_rectangle([228, 238, 306, 318], radius=10, fill=(46, 66, 56), outline=(24, 40, 46), width=3)
d.rectangle([238, 224, 296, 242], fill=(40, 58, 48), outline=(24, 40, 46), width=2)

# ---------- wall clock, 3:00, top right ----------
cx, cy, r = 898, 148, 56
d.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6], fill=(255, 214, 138, 60))
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CREAM, outline=DARK, width=5)
for ang in range(0, 360, 30):
    a = math.radians(ang)
    x1, y1 = cx + (r - 12) * math.sin(a), cy - (r - 12) * math.cos(a)
    x2, y2 = cx + (r - 4) * math.sin(a), cy - (r - 4) * math.cos(a)
    d.line([x1, y1, x2, y2], fill=DARK, width=3)
# hands: hour -> 3, minute -> 12
d.line([cx, cy, cx + 30, cy], fill=DARK, width=6)
d.line([cx, cy, cx, cy - 38], fill=DARK, width=5)
d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=DARK)

# ---------- main shelf ----------
d.rectangle([0, 640, W, 672], fill=SHELF)
d.rectangle([0, 640, W, 646], fill=SHELF_HI)

# soft shadows on the shelf
soft_shadow(img, [120, 620, 560, 664], blur=16, alpha=120)
soft_shadow(img, [620, 618, 920, 664], blur=16, alpha=130)
d = ImageDraw.Draw(img)

# ---------- pickle jar cameo, far left ----------
d.rounded_rectangle([58, 536, 138, 640], radius=14, fill=(74, 110, 52), outline=DARK, width=3)
d.rounded_rectangle([66, 548, 130, 632], radius=10, fill=(96, 138, 66))
d.rounded_rectangle([64, 518, 132, 542], radius=6, fill=(120, 128, 110), outline=DARK, width=3)
# two pickles peeking over the rim
d.ellipse([72, 478, 100, 542], fill=(110, 158, 74), outline=DARK, width=2)
d.ellipse([102, 484, 128, 542], fill=(100, 146, 66), outline=DARK, width=2)
egg_face(d, 86, 500, "peek", s=0.7)
egg_face(d, 115, 506, "peek", s=0.7)

# ---------- sleepy yogurt cup, far right (balances the jar) ----------
d.rounded_rectangle([936, 576, 1002, 640], radius=10, fill=(196, 84, 96), outline=DARK, width=3)
d.rounded_rectangle([930, 560, 1008, 582], radius=8, fill=(240, 228, 210), outline=DARK, width=3)
egg_face(d, 969, 600, "sleep", s=0.7)

# ---------- egg carton, lid open ----------
# lid leaning back: trapezoid hinged at the carton's back top edge
d.polygon([(150, 470), (128, 396), (492, 396), (540, 470)], fill=CARTON_D, outline=DARK, width=3)
d.line([128, 396, 492, 396], fill=CARTON, width=4)
# carton front wall
d.polygon([(150, 470), (540, 470), (540, 640), (150, 640)], fill=CARTON, outline=DARK, width=3)
d.line([150, 470, 540, 470], fill=DARK, width=3)
# carton label patch
d.rounded_rectangle([300, 540, 420, 600], radius=8, fill=(238, 224, 190), outline=DARK, width=2)
d.ellipse([352, 552, 368, 568], fill=EGG, outline=DARK, width=2)
# back row: 3 sleeping eggs (smaller, behind the front wall top edge)
for cx in (215, 330, 445):
    draw_egg(d, cx, 402, 92, 108, "sleep", s=0.8)
# front row: 3 sleeping eggs (bigger, in front of the wall)
for cx in (215, 330, 445):
    draw_egg(d, cx, 486, 108, 128, "sleep", s=0.95)
# carton divider ridges between front eggs
d.line([272, 470, 272, 560], fill=CARTON_D, width=4)
d.line([388, 470, 388, 560], fill=CARTON_D, width=4)

# ---------- the escapee egg ----------
ex, ey = 700, 640          # feet touch the shelf at y=640
# motion lines behind
d.line([560, 560, 606, 560], fill=(255, 246, 224), width=5)
d.line([548, 596, 600, 596], fill=(255, 246, 224), width=5)
# legs (mid-stride)
d.line([ex - 18, 606, ex - 30, 640], fill=DARK, width=8)
d.line([ex + 18, 606, ex + 34, 632], fill=DARK, width=8)
d.ellipse([ex - 42, 630, ex - 16, 644], fill=DARK)   # back foot
d.ellipse([ex + 22, 622, ex + 48, 636], fill=DARK)   # front foot
# body
draw_egg(d, ex, 448, 150, 176, "awake", s=1.15)
# little red scarf around the neck, trailing to the left
d.arc([ex - 64, 566, ex + 64, 614], 180, 360, fill=SCARF, width=18)
d.polygon([(ex - 60, 592), (ex - 122, 606), (ex - 112, 626), (ex - 54, 612)],
          fill=SCARF, outline=DARK, width=2)
# arm to the suitcase
d.line([ex + 62, 540, ex + 108, 566], fill=DARK, width=7)
d.ellipse([ex + 100, 556, ex + 116, 572], fill=EGG, outline=DARK, width=2)
# suitcase
sx, sy = 806, 560
d.rounded_rectangle([sx, sy, sx + 108, sy + 80], radius=10, fill=SUIT, outline=DARK, width=4)
d.line([sx, sy + 40, sx + 108, sy + 40], fill=SUIT_D, width=4)
d.rectangle([sx + 18, sy - 16, sx + 90, sy + 2], outline=DARK, width=5)  # handle
d.rectangle([sx + 20, sy + 8, sx + 32, sy + 26], fill=(212, 175, 105), outline=DARK, width=2)
d.rectangle([sx + 76, sy + 8, sx + 88, sy + 26], fill=(212, 175, 105), outline=DARK, width=2)
d.rectangle([sx + 48, sy + 32, sx + 60, sy + 48], fill=(212, 175, 105), outline=DARK, width=2)

# ---------- below the shelf: darker fridge, lower shelf ----------
d.rectangle([0, 672, W, 900], fill=(13, 30, 37))
d.rectangle([0, 900, W, 930], fill=(30, 52, 59))
d.rectangle([0, 900, W, 904], fill=(58, 86, 94))
# dim bottle silhouette on the lower shelf
d.rounded_rectangle([820, 800, 880, 900], radius=8, fill=(24, 44, 50), outline=(16, 30, 36), width=3)
d.rectangle([838, 772, 862, 802], fill=(24, 44, 50), outline=(16, 30, 36), width=3)
# faint reflection of the escapee on the shelf front: removed in v2 —
# it read as a floating white blob below the shelf.

# ---------- condensation dots ----------
import random
random.seed(3)
dot_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dd = ImageDraw.Draw(dot_layer)
for _ in range(70):
    x = random.randint(20, 1004)
    y = random.randint(120, 620)
    r = random.randint(2, 5)
    dd.ellipse([x - r, y - r, x + r, y + r], fill=(200, 230, 235, 26))
img.alpha_composite(dot_layer)

# ---------- save ----------
img.convert("RGB").save(OUT, optimize=True)
import os
print("saved", OUT, os.path.getsize(OUT), "bytes")
