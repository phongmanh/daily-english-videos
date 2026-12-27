"""Scene for: snowflake. Big, lacy snowflakes drifting down over a quiet snowy village at dusk, with warm lit windows, snowy pine trees and smoke curling from chimneys."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (50, 56, 84)
SNOW = (244, 248, 255)
GROUND_Y = 1120


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def flake(d, x, y, r, a, col, w=4):
    """A six-armed snowflake with little side branches."""
    for k in range(6):
        ang = a + k * math.pi / 3
        ca, sa = math.cos(ang), math.sin(ang)
        d.line([(x, y), (x + r * ca, y + r * sa)], fill=col, width=w)
        for q, L in ((0.45, 0.3), (0.72, 0.22)):
            bx, by = x + r * q * ca, y + r * q * sa
            for s in (-1, 1):
                b2 = ang + s * 0.8
                d.line([(bx, by), (bx + r * L * math.cos(b2), by + r * L * math.sin(b2))], fill=col, width=max(2, w - 1))
    ell(d, x, y, w * 1.4, w * 1.4, col)


class Snowflake:
    WORD = "snowflake"

    def __init__(self):
        random.seed(1225)
        img = vgrad(S, S, [(0, (70, 80, 140)), (0.45, (150, 150, 200)), (0.7, (220, 200, 220)), (1, (220, 200, 220))])
        d = ImageDraw.Draw(img, "RGBA")
        # moon and faint stars
        for k in range(8):
            rr = 200 * (1 - k / 8)
            d.ellipse([1240 - rr, 260 - rr, 1240 + rr, 260 + rr], fill=(255, 250, 230, 18))
        ell(d, 1240, 260, 70, 70, (255, 250, 230))
        for _ in range(40):
            x, y = random.uniform(0, 1600), random.uniform(0, 500)
            ell(d, x, y, 2.5, 2.5, (255, 255, 255, 180))
        # snowy hills far away with tiny pines
        d.polygon([(0, 900)] + [(x, 780 - 60 * math.sin(x / 280 + 0.7)) for x in range(0, 1601, 40)] + [(1600, 900), (1600, 1300), (0, 1300)], fill=(200, 206, 236))
        for x in range(30, 1600, 60):
            y = 790 - 60 * math.sin(x / 280 + 0.7)
            d.polygon([(x - 18, y + 30), (x, y - 30), (x + 18, y + 30)], fill=(110, 140, 150))
        # snowy ground
        d.polygon([(0, 1600), (0, GROUND_Y)] + [(x, GROUND_Y - 30 * math.sin(x / 260 + 1)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=SNOW)
        for _ in range(40):
            x, y = random.uniform(0, 1600), random.uniform(GROUND_Y + 40, 1600)
            ell(d, x, y, random.uniform(40, 100), 10, (220, 228, 248))
        # houses
        self.chimneys = []
        for hx, w, h, col, roof in [(140, 300, 260, (200, 110, 90), (110, 70, 80)), (520, 340, 320, (230, 190, 120), (120, 80, 70)),
                                    (940, 280, 240, (140, 160, 200), (80, 80, 110)), (1270, 270, 280, (190, 140, 170), (100, 70, 100))]:
            base = GROUND_Y - 10
            top = base - h
            d.rectangle([hx, top, hx + w, base], fill=col, outline=INK, width=4)
            # chimney
            cx = hx + w * 0.7
            d.rectangle([cx, top - 120, cx + 40, top - 40], fill=(150, 90, 80), outline=INK, width=3)
            d.rectangle([cx - 6, top - 134, cx + 46, top - 116], fill=SNOW, outline=INK, width=2)
            self.chimneys.append((cx + 20, top - 134))
            # roof with snow on top
            d.polygon([(hx - 30, top), (hx + w / 2, top - 130), (hx + w + 30, top)], fill=roof, outline=INK)
            d.polygon([(hx - 34, top + 4), (hx + w / 2, top - 136), (hx + w + 34, top + 4), (hx + w + 20, top + 20)] + [(hx + w - k * w / 6, top + 10 + 14 * (k % 2)) for k in range(7)] + [(hx - 20, top + 20)], fill=SNOW, outline=INK)
            # warm windows
            for wx in (hx + 40, hx + w - 110):
                d.rectangle([wx, top + 60, wx + 70, top + 140], fill=(255, 220, 130), outline=INK, width=4)
                d.line([(wx + 35, top + 60), (wx + 35, top + 140)], fill=INK, width=3)
                d.line([(wx, top + 100), (wx + 70, top + 100)], fill=INK, width=3)
                d.rectangle([wx - 6, top + 140, wx + 76, top + 152], fill=SNOW, outline=INK, width=2)
                for k in range(6):
                    rr = 90 - k * 14
                    d.ellipse([wx + 35 - rr, top + 100 - rr, wx + 35 + rr, top + 100 + rr], fill=(255, 220, 140, 10))
            d.rounded_rectangle([hx + w / 2 - 34, base - 110, hx + w / 2 + 34, base], 16, fill=(120, 80, 60), outline=INK, width=4)
        # pine trees with snow
        for tx, ty, sc in [(60, 1260, 1.0), (470, 1300, 0.8), (1220, 1310, 0.9), (1540, 1260, 1.1)]:
            d.rectangle([tx - 12 * sc, ty, tx + 12 * sc, ty + 50 * sc], fill=(110, 76, 56))
            for k in range(3):
                w, h = (110 - k * 26) * sc, 120 * sc
                yb = ty - k * 70 * sc
                d.polygon([(tx - w, yb), (tx, yb - h), (tx + w, yb)], fill=(60, 120, 100), outline=INK)
                d.polygon([(tx - w * 0.5, yb - h * 0.5), (tx, yb - h), (tx + w * 0.5, yb - h * 0.5), (tx, yb - h * 0.62)], fill=SNOW)
        # a snowman-free sled resting in the snow
        d.rounded_rectangle([660, 1400, 960, 1440], 14, fill=(200, 60, 60), outline=INK, width=4)
        d.line([(640, 1470), (990, 1470)], fill=INK, width=8)
        d.arc([940, 1430, 1010, 1470], 270, 90, fill=INK, width=8)
        for x in (700, 920):
            d.line([(x, 1440), (x, 1470)], fill=INK, width=6)
        self.base = img
        self.flakes = [(random.uniform(0, 1600), random.uniform(0, 1), random.uniform(10, 26), random.uniform(0, 6.3), random.uniform(0.04, 0.08)) for _ in range(60)]
        self.big = [(360, 0.0, 0.05), (1100, 0.45, 0.04), (760, 0.75, 0.045)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # smoke from the chimneys
        for k, (cx, cy) in enumerate(self.chimneys):
            for j in range(4):
                p = (t * 0.15 + j / 4 + k * 0.3) % 1.0
                ell(d, cx + 40 * p + 10 * math.sin(t + j), cy - p * 200, 20 + 30 * p, 16 + 24 * p, (240, 236, 250, int(150 * (1 - p))))
        # many small snowflakes drifting down
        for x0, p0, r, a0, sp in self.flakes:
            p = (p0 + t * sp) % 1.0
            y = -40 + p * 1700
            x = (x0 + 50 * math.sin(t * 0.6 + a0) + 80 * p) % 1600
            if r < 16:
                ell(d, x, y, r * 0.35, r * 0.35, (255, 255, 255, 220))
            else:
                flake(d, x, y, r, a0 + t * 0.3, (255, 255, 255, 230), 3)
        # three big lacy snowflakes in front
        for x0, p0, sp in self.big:
            p = (p0 + t * sp) % 1.0
            y = -150 + p * 1900
            x = x0 + 90 * math.sin(t * 0.5 + p0 * 6)
            flake(d, x, y, 90, t * 0.2 + p0 * 3, (230, 240, 255), 9)
            flake(d, x, y, 90, t * 0.2 + p0 * 3, (255, 255, 255), 5)
        return img
