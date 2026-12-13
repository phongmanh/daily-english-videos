"""Scene for: sturdy. A sturdy wooden table under a big old oak tree in a sunny garden, with a teapot and cups on top, leaves swaying and a wooden swing gently moving from a branch."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (62, 44, 32)
WOOD = (168, 112, 66)
WOOD_D = (134, 86, 50)
GREENS = [(96, 156, 76), (118, 176, 86), (80, 138, 66), (140, 190, 96)]
GROUND_Y = 1150


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


class Sturdy:
    WORD = "sturdy"

    def __init__(self):
        random.seed(4242)
        img = vgrad(S, S, [(0, (150, 206, 236)), (0.6, (232, 244, 236)), (1, (232, 244, 236))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 300 * (1 - k / 10)
            d.ellipse([1340 - rr, 230 - rr, 1340 + rr, 230 + rr], fill=(255, 250, 220, 20))
        ell(d, 1340, 230, 70, 70, (255, 248, 214))
        # garden fence and far bushes
        d.polygon([(0, GROUND_Y)] + [(x, 980 - 40 * math.sin(x / 200)) for x in range(0, 1601, 40)] + [(1600, GROUND_Y)], fill=(150, 196, 120))
        for x in range(-20, 1640, 60):
            d.rounded_rectangle([x, 1000, x + 36, 1160], 10, fill=(246, 240, 226), outline=INK, width=3)
        d.rectangle([0, 1040, 1600, 1056], fill=(246, 240, 226), outline=INK)
        d.rectangle([0, 1110, 1600, 1126], fill=(246, 240, 226), outline=INK)
        # lawn
        d.polygon([(0, 1600), (0, GROUND_Y)] + [(x, GROUND_Y - 10 * math.sin(x / 160)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(132, 184, 96))
        for _ in range(220):
            x, y = random.uniform(0, 1600), random.uniform(GROUND_Y + 20, 1600)
            d.line([(x, y), (x + random.uniform(-5, 5), y - random.uniform(12, 24))], fill=(104, 160, 78), width=4)
        for _ in range(40):
            x, y = random.uniform(0, 1600), random.uniform(GROUND_Y + 40, 1580)
            ell(d, x, y, 8, 8, random.choice([(255, 255, 255), (250, 220, 90), (246, 168, 190)]))
        # shade under the tree and table
        ell(d, 760, 1400, 600, 90, (60, 110, 50, 70))
        # the oak trunk, thick with roots
        tx = 300
        d.polygon([(tx - 130, 1300), (tx - 70, 1180), (tx - 60, 560), (tx + 60, 560), (tx + 70, 1180), (tx + 140, 1300)], fill=(118, 82, 56), outline=INK)
        for k in range(7):
            y = 640 + k * 90
            d.arc([tx - 50, y, tx + 10, y + 60], 200, 340, fill=(86, 58, 40), width=4)
            d.arc([tx + 0, y + 40, tx + 50, y + 90], 20, 160, fill=(86, 58, 40), width=4)
        # the long branch that holds the swing
        d.polygon([(tx + 40, 620), (1320, 470), (1330, 500), (tx + 40, 690)], fill=(118, 82, 56), outline=INK)
        d.line([(tx - 40, 640), (60, 480)], fill=(118, 82, 56), width=46)
        # back layer of leaves
        self.crown = []
        for _ in range(60):
            x = random.uniform(-60, 1460)
            y = random.uniform(80, 520) + (0 if x < 1100 else 80 * (x - 1100) / 360)
            self.crown.append((x, y, random.uniform(80, 140), random.choice(GREENS), random.uniform(0, 6)))
        self.crown.sort(key=lambda c: c[1])
        for x, y, r, col, ph in self.crown:
            ell(d, x, y + 20, r, r * 0.8, tuple(int(c * 0.8) for c in col))
        # the sturdy table: thick top and four thick legs with cross bars
        x0, x1, ty = 470, 1070, 1120
        for lx in (x0 + 30, x1 - 90):
            d.rectangle([lx, ty, lx + 60, ty + 230], fill=WOOD_D, outline=INK, width=4)
        d.polygon([(x0 + 90, ty + 160), (x1 - 90, ty + 160), (x1 - 90, ty + 190), (x0 + 90, ty + 190)], fill=WOOD_D, outline=INK)
        for lx in (x0 + 90, x1 - 150):
            d.rectangle([lx, ty + 10, lx + 54, ty + 260], fill=WOOD, outline=INK, width=4)
        d.rounded_rectangle([x0 - 30, ty - 50, x1 + 30, ty + 20], 12, fill=WOOD, outline=INK, width=5)
        for k in range(1, 5):
            xx = x0 - 30 + k * (x1 - x0 + 60) / 5
            d.line([(xx, ty - 48), (xx, ty + 18)], fill=WOOD_D, width=4)
        d.line([(x0 - 26, ty - 40), (x1 + 26, ty - 40)], fill=(196, 144, 96), width=5)
        # teapot, cups and a plate of cookies
        px, py = 690, ty - 50
        ell(d, px, py - 70, 90, 74, (90, 150, 180), INK, 5)
        d.rectangle([px - 70, py - 12, px + 70, py], fill=(90, 150, 180), outline=INK, width=4)
        ell(d, px, py - 150, 40, 14, (90, 150, 180), INK, 4)
        ell(d, px, py - 166, 14, 12, (250, 236, 210), INK, 4)
        d.polygon([(px + 80, py - 80), (px + 150, py - 130), (px + 162, py - 120), (px + 86, py - 50)], fill=(90, 150, 180), outline=INK)
        d.arc([px - 140, py - 120, px - 60, py - 30], 90, 270, fill=INK, width=12)
        d.arc([px - 140, py - 120, px - 60, py - 30], 90, 270, fill=(90, 150, 180), width=6)
        d.arc([px - 60, py - 110, px + 60, py - 40], 20, 160, fill=(250, 236, 210), width=6)
        self.spout = (px + 156, py - 128)
        for cx in (880, 990):
            ell(d, cx, py - 4, 60, 12, (250, 246, 236), INK, 3)
            d.polygon([(cx - 40, py - 70), (cx + 40, py - 70), (cx + 30, py - 10), (cx - 30, py - 10)], fill=(250, 246, 236), outline=INK)
            d.arc([cx + 26, py - 62, cx + 62, py - 26], 270, 90, fill=INK, width=8)
            ell(d, cx, py - 70, 40, 10, (170, 110, 60), INK, 3)
        ell(d, 560, py - 6, 70, 14, (250, 246, 236), INK, 3)
        for ox in (-30, 0, 30):
            ell(d, 560 + ox, py - 18 - (10 if ox == 0 else 0), 24, 12, (214, 160, 100), INK, 3)
        self.cups = [(880, py - 70), (990, py - 70)]
        self.base = img
        self.flowers = [(random.uniform(0, 1600), random.uniform(GROUND_Y + 60, 1560), random.uniform(0, 6)) for _ in range(10)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # the wooden swing hanging from the branch, rocking slowly
        hx = 1250
        hy = 486
        a = 0.12 * math.sin(t * 0.9)
        L = 520
        cx, cy = hx + L * math.sin(a), hy + L * math.cos(a)
        ca, sa = math.cos(a), math.sin(a)
        for off in (-70, 70):
            top = (hx + off, hy)
            bot = (cx + off * ca, cy - off * sa)
            d.line([top, bot], fill=(160, 120, 80), width=6)
        d.polygon([(cx - 90 * ca, cy + 90 * sa), (cx + 90 * ca, cy - 90 * sa), (cx + 90 * ca + 26 * sa, cy - 90 * sa + 26 * ca), (cx - 90 * ca + 26 * sa, cy + 90 * sa + 26 * ca)],
                  fill=WOOD, outline=INK)
        # steam from the teapot and cups
        for (x0, y0), n in ((self.spout, 1), (self.cups[0], 1), (self.cups[1], 1)):
            for k in range(2):
                pts = [(x0 - 10 + 20 * k + 10 * math.sin(t * 1.3 + q / 5 + k), y0 - 10 - q * 7) for q in range(12)]
                d.line(pts, fill=(255, 255, 255, 170), width=5)
        # the leafy crown, gently moving in the breeze
        for x, y, r, col, ph in self.crown:
            sx = 6 * math.sin(t * 0.7 + ph + x / 300)
            sy = 3 * math.cos(t * 0.6 + ph)
            ell(d, x + sx, y + sy, r, r * 0.8, col, (60, 104, 50), 3)
            ell(d, x + sx - r * 0.3, y + sy - r * 0.3, r * 0.35, r * 0.22, (200, 230, 150, 90))
        # a few flowers nodding in the grass
        for x, y, ph in self.flowers:
            sw = 6 * math.sin(t * 1.1 + ph)
            d.line([(x, y), (x + sw, y - 50)], fill=(80, 130, 60), width=5)
            for k in range(5):
                ang = k * 2 * math.pi / 5 + t * 0.2
                ell(d, x + sw + 14 * math.cos(ang), y - 50 + 14 * math.sin(ang), 10, 10, (255, 255, 255), INK, 2)
            ell(d, x + sw, y - 50, 8, 8, (250, 200, 60))
        return img
