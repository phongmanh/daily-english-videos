"""Scene for: crisp. A crisp autumn morning in a park, with orange and red leaves drifting down from maple trees, a low golden sun, a wooden bench and soft puffs of morning mist."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (70, 46, 34)
LEAF_COLS = [(232, 96, 46), (246, 150, 50), (214, 64, 44), (250, 190, 70), (196, 84, 40)]
GROUND_Y = 1120


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def maple_leaf(d, x, y, r, a, col):
    """A small five-pointed maple leaf, centered at (x, y), turned by angle a."""
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        ang = a + k * math.pi / 5
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    d.polygon(pts, fill=col, outline=INK)
    d.line([(x, y), (x + r * 1.1 * math.cos(a + math.pi), y + r * 1.1 * math.sin(a + math.pi))], fill=INK, width=2)


class Crisp:
    WORD = "crisp"

    def __init__(self):
        random.seed(2712)
        img = vgrad(S, S, [(0, (150, 196, 228)), (0.45, (250, 226, 190)), (0.7, (252, 216, 170)), (1, (252, 216, 170))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 320 * (1 - k / 10)
            d.ellipse([820 - rr, 640 - rr, 820 + rr, 640 + rr], fill=(255, 248, 210, 20))
        ell(d, 820, 640, 90, 90, (255, 240, 190))
        # far hills
        d.polygon([(0, 900)] + [(x, 820 - 50 * math.sin(x / 260 + 0.5)) for x in range(0, 1601, 40)] + [(1600, 900), (1600, 1200), (0, 1200)], fill=(214, 170, 130))
        d.polygon([(0, 980)] + [(x, 920 - 40 * math.sin(x / 200 + 2)) for x in range(0, 1601, 40)] + [(1600, 980), (1600, 1200), (0, 1200)], fill=(196, 150, 106))
        # small far trees on the hills
        for x in range(60, 1600, 130):
            y = 930 - 40 * math.sin(x / 200 + 2)
            col = random.choice([(220, 120, 60), (200, 96, 56), (230, 160, 70)])
            d.rectangle([x - 4, y - 10, x + 4, y + 20], fill=(110, 76, 52))
            ell(d, x, y - 30, 34, 40, col)
        # grass
        d.polygon([(0, 1600), (0, GROUND_Y)] + [(x, GROUND_Y - 14 * math.sin(x / 180)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(170, 170, 90))
        d.polygon([(0, 1600), (0, 1300)] + [(x, 1300 - 18 * math.sin(x / 240 + 1)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(150, 152, 78))
        # path
        d.polygon([(640, 1600), (740, GROUND_Y + 10), (860, GROUND_Y + 10), (1100, 1600)], fill=(226, 196, 150))
        for _ in range(60):
            x, y = random.uniform(700, 1050), random.uniform(GROUND_Y + 40, 1580)
            ell(d, x, y, 5, 3, (200, 166, 120))
        # fallen leaves on the grass
        for _ in range(90):
            x, y = random.uniform(0, 1600), random.uniform(GROUND_Y + 20, 1590)
            maple_leaf(d, x, y, random.uniform(10, 20), random.uniform(0, 6.3), random.choice(LEAF_COLS))
        # two maple trees: trunks and branches
        self.crowns = []
        for tx, ty, h, sc in [(330, 1240, 620, 1.0), (1330, 1200, 520, 0.85)]:
            d.polygon([(tx - 40 * sc, ty), (tx - 22 * sc, ty - h), (tx + 22 * sc, ty - h), (tx + 40 * sc, ty)], fill=(116, 76, 50), outline=INK)
            for bx, by, ex, ey in [(0, -0.55, -160, -0.85), (0, -0.62, 170, -0.9), (0, -0.8, -90, -1.05), (0, -0.82, 100, -1.08)]:
                d.line([(tx, ty + by * h), (tx + ex * sc, ty + ey * h)], fill=(116, 76, 50), width=int(22 * sc))
            for k in range(26):
                a = random.uniform(0, 2 * math.pi)
                rr = random.uniform(0, 230 * sc)
                cx = tx + rr * math.cos(a) * 1.2
                cy = ty - h - 40 * sc + rr * math.sin(a) * 0.8
                self.crowns.append((cx, cy, random.uniform(70, 110) * sc, random.choice(LEAF_COLS), random.uniform(0, 6)))
        # bench under the left tree
        bx, by = 560, 1260
        for lx in (bx + 20, bx + 300):
            d.rectangle([lx, by, lx + 18, by + 90], fill=(90, 60, 40), outline=INK)
        for k in range(3):
            d.rounded_rectangle([bx - 10, by - 100 + k * 34, bx + 340, by - 78 + k * 34], 6, fill=(170, 112, 66), outline=INK, width=3)
        d.rounded_rectangle([bx - 20, by - 6, bx + 350, by + 16], 6, fill=(170, 112, 66), outline=INK, width=3)
        # a scarf left on the bench and a cup with steam spot
        d.rounded_rectangle([bx + 60, by - 22, bx + 170, by - 4], 8, fill=(200, 60, 60), outline=INK, width=3)
        for k in range(4):
            d.line([(bx + 170 + k * 6, by - 4), (bx + 172 + k * 6, by + 30)], fill=(200, 60, 60), width=4)
        d.rounded_rectangle([bx + 240, by - 60, bx + 282, by - 6], 6, fill=(250, 244, 230), outline=INK, width=3)
        d.rectangle([bx + 240, by - 44, bx + 282, by - 28], fill=(120, 150, 110))
        # a lamp post
        lx = 1060
        d.rectangle([lx - 8, 860, lx + 8, 1220], fill=(60, 60, 64))
        d.polygon([(lx - 30, 860), (lx + 30, 860), (lx + 20, 800), (lx - 20, 800)], fill=(250, 236, 180), outline=(60, 60, 64))
        d.polygon([(lx - 36, 800), (lx + 36, 800), (lx, 770)], fill=(60, 60, 64))
        self.cup = (bx + 261, by - 60)
        self.base = img
        self.falling = [(random.uniform(0, 1600), random.uniform(0, 1), random.uniform(14, 26), random.choice(LEAF_COLS), random.uniform(0, 6.3), random.uniform(0.04, 0.07)) for _ in range(22)]
        self.mist = [(random.uniform(0, 1600), random.uniform(960, 1180), random.uniform(160, 300), random.uniform(0.6, 1.4)) for _ in range(9)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # soft mist drifting low over the hills
        for x, y, r, sp in self.mist:
            xx = (x + t * 14 * sp) % 1900 - 150
            ell(d, xx, y, r, r * 0.22, (255, 250, 240, 70))
        # tree crowns, gently swaying
        for cx, cy, r, col, ph in self.crowns:
            sx = 6 * math.sin(t * 0.7 + ph)
            ell(d, cx + sx, cy, r, r * 0.85, col, INK, 3)
            ell(d, cx + sx - r * 0.3, cy - r * 0.3, r * 0.35, r * 0.25, (255, 220, 140, 90))
        # steam from the cup
        x0, y0 = self.cup
        for k in range(2):
            pts = [(x0 - 8 + 16 * k + 10 * math.sin(t * 1.4 + q / 6 + k), y0 - 10 - q * 6) for q in range(14)]
            d.line(pts, fill=(255, 255, 255, 170), width=5)
        # leaves drifting down, swinging side to side
        for x, p0, r, col, a0, sp in self.falling:
            p = (p0 + t * sp) % 1.0
            y = -60 + p * 1700
            xx = x + 70 * math.sin(t * 0.8 + a0) + 120 * p
            maple_leaf(d, xx % 1600, y, r, a0 + t * 0.9, col)
        return img
