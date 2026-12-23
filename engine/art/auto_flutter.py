"""Scene for: flutter. Colorful butterflies fluttering over a flower garden full of daisies and lavender, wings opening and closing, with soft clouds drifting in a sunny sky."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (60, 50, 70)
GROUND_Y = 1000
WINGS = [((250, 150, 50), (250, 210, 90)), ((110, 160, 240), (190, 220, 250)), ((240, 110, 170), (250, 200, 220)), ((170, 120, 220), (220, 200, 250))]


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def daisy(d, x, y, r):
    for k in range(10):
        a = k * math.pi / 5
        ell(d, x + r * 0.7 * math.cos(a), y + r * 0.7 * math.sin(a), r * 0.42, r * 0.22 + r * 0.2 * abs(math.sin(a)), (255, 255, 255), (200, 200, 210), 2)
    ell(d, x, y, r * 0.35, r * 0.35, (250, 200, 50), INK, 2)


def butterfly(d, x, y, sc, flap, cols, tilt):
    """Wings seen from the front: flap = 1 open, 0 closed (thin)."""
    big, small = cols
    o = 0.15 + 0.85 * flap
    for s in (-1, 1):
        # upper wing
        d.polygon([(x, y - 6 * sc), (x + s * 110 * sc * o, y - 90 * sc + tilt * s), (x + s * 130 * sc * o, y - 20 * sc + tilt * s), (x + s * 20 * sc * o, y + 6 * sc)], fill=big, outline=INK)
        ell(d, x + s * 80 * sc * o, y - 50 * sc + tilt * s * 0.6, 18 * sc * o + 1, 14 * sc, (255, 255, 255, 200))
        # lower wing
        d.polygon([(x, y + 4 * sc), (x + s * 90 * sc * o, y + 20 * sc), (x + s * 70 * sc * o, y + 80 * sc), (x + s * 14 * sc * o, y + 40 * sc)], fill=small, outline=INK)
    d.rounded_rectangle([x - 8 * sc, y - 40 * sc, x + 8 * sc, y + 50 * sc], int(8 * sc), fill=INK)
    for s in (-1, 1):
        d.line([(x, y - 40 * sc), (x + s * 26 * sc, y - 84 * sc)], fill=INK, width=max(2, int(4 * sc)))
        ell(d, x + s * 26 * sc, y - 84 * sc, 6 * sc, 6 * sc, INK)


class Flutter:
    WORD = "flutter"

    def __init__(self):
        random.seed(2244)
        img = vgrad(S, S, [(0, (160, 210, 244)), (0.6, (236, 236, 250)), (1, (236, 236, 250))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 260 * (1 - k / 10)
            d.ellipse([260 - rr, 220 - rr, 260 + rr, 220 + rr], fill=(255, 250, 210, 22))
        ell(d, 260, 220, 76, 76, (255, 246, 190))
        # far hills
        d.polygon([(0, GROUND_Y)] + [(x, 820 - 60 * math.sin(x / 260 + 1)) for x in range(0, 1601, 40)] + [(1600, GROUND_Y)], fill=(176, 214, 150))
        d.polygon([(0, GROUND_Y)] + [(x, 900 - 40 * math.sin(x / 200 + 3)) for x in range(0, 1601, 40)] + [(1600, GROUND_Y)], fill=(150, 198, 124))
        # meadow
        d.rectangle([0, GROUND_Y - 20, 1600, 1600], fill=(124, 184, 96))
        for _ in range(240):
            x, y = random.uniform(0, 1600), random.uniform(GROUND_Y, 1600)
            d.line([(x, y), (x + random.uniform(-5, 5), y - random.uniform(14, 28))], fill=(96, 158, 74), width=4)
        # lavender rows at the back
        for x in range(20, 1600, 46):
            base = GROUND_Y + 40 + 10 * math.sin(x)
            h = random.uniform(120, 170)
            d.line([(x, base), (x + 4, base - h)], fill=(100, 150, 90), width=4)
            for k in range(7):
                ell(d, x + 4 + (4 if k % 2 else -4), base - h + k * 12, 8, 9, (160, 120, 210))
        # daisies and other flowers in front
        for _ in range(26):
            x, y = random.uniform(0, 1600), random.uniform(GROUND_Y + 160, 1580)
            r = 24 + (y - GROUND_Y) / 20
            d.line([(x, y + r), (x, y + r + 60)], fill=(80, 140, 60), width=5)
            if random.random() < 0.6:
                daisy(d, x, y, r)
            else:
                col = random.choice([(250, 120, 140), (250, 200, 60), (250, 150, 80)])
                for k in range(5):
                    a = k * 2 * math.pi / 5
                    ell(d, x + r * 0.55 * math.cos(a), y + r * 0.55 * math.sin(a), r * 0.45, r * 0.45, col, INK, 2)
                ell(d, x, y, r * 0.3, r * 0.3, (250, 230, 120), INK, 2)
        self.base = img
        self.flies = [(random.uniform(0, 6.3), random.uniform(0.1, 0.18), cols, sc, cx, cy)
                      for cols, sc, cx, cy in [(WINGS[0], 1.3, 760, 700), (WINGS[1], 1.0, 400, 860), (WINGS[2], 0.9, 1160, 820), (WINGS[3], 0.7, 1050, 480)]]
        self.clouds = [(500, 160, 1.0), (1150, 260, 0.8), (1500, 120, 0.6)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        for cx, cy, sc in self.clouds:
            x = (cx + t * 8) % 1900 - 150
            for ox, oy, r in [(-80, 10, 50), (0, -20, 74), (80, 10, 56), (0, 22, 52)]:
                d.ellipse([x + (ox - r) * sc, cy + (oy - r) * sc, x + (ox + r) * sc, cy + (oy + r) * sc], fill=(255, 255, 255, 230))
        # butterflies wandering in loops, wings beating
        for ph, sp, cols, sc, cx, cy in self.flies:
            x = cx + 220 * math.sin(t * sp + ph) + 60 * math.sin(t * sp * 3 + ph)
            y = cy + 90 * math.sin(t * sp * 2 + ph * 1.3) + 20 * math.sin(t * 3 + ph)
            flap = 0.5 + 0.5 * math.sin(t * 7 + ph * 3)
            butterfly(d, x, y, sc, flap, cols, 6 * math.sin(t * 2 + ph))
        return img
