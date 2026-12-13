"""Scene for: pebble. A clear stream flowing over smooth, colorful pebbles, with gentle ripples, reeds swaying on the bank and a small leaf floating by."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (50, 62, 64)
STONES = [(196, 186, 172), (170, 160, 150), (214, 190, 160), (150, 160, 166), (226, 214, 196), (188, 140, 116), (130, 140, 132), (236, 226, 210)]


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def bank_top(x):
    return 360 + 40 * math.sin(x / 230 + 0.4)


def bank_bottom(x):
    return 1300 + 36 * math.sin(x / 260 + 2.0)


class Pebble:
    WORD = "pebble"

    def __init__(self):
        random.seed(8086)
        img = vgrad(S, S, [(0, (160, 204, 150)), (1, (140, 190, 130))])
        d = ImageDraw.Draw(img, "RGBA")
        # far grassy bank with small flowers
        for _ in range(120):
            x, y = random.uniform(0, 1600), random.uniform(0, 330)
            d.line([(x, y), (x + random.uniform(-6, 6), y - random.uniform(14, 30))], fill=(110, 160, 96), width=4)
        for _ in range(40):
            x, y = random.uniform(0, 1600), random.uniform(20, 320)
            ell(d, x, y, 8, 8, random.choice([(255, 255, 255), (250, 220, 90), (240, 170, 190)]))
        # near bank
        for _ in range(120):
            x, y = random.uniform(0, 1600), random.uniform(1360, 1600)
            d.line([(x, y), (x + random.uniform(-6, 6), y - random.uniform(16, 34))], fill=(104, 154, 90), width=5)
        # stream bed: sandy color under the water
        top = [(x, bank_top(x)) for x in range(0, 1601, 40)]
        bot = [(x, bank_bottom(x)) for x in range(1600, -1, -40)]
        d.polygon(top + bot, fill=(206, 214, 190))
        # edge stones along both banks
        for x in range(-20, 1640, 46):
            for edge, sgn in ((bank_top, 1), (bank_bottom, -1)):
                y = edge(x) + sgn * random.uniform(-6, 10)
                r = random.uniform(22, 34)
                ell(d, x + random.uniform(-10, 10), y, r * 1.3, r, random.choice(STONES[:5]), INK, 3)
        # pebbles on the bed: smooth ovals with a soft highlight
        placed = []
        for _ in range(600):
            if len(placed) > 120:
                break
            x = random.uniform(30, 1570)
            y = random.uniform(bank_top(x) + 60, bank_bottom(x) - 60)
            rx = random.uniform(30, 64)
            ry = rx * random.uniform(0.6, 0.85)
            if any((x - px) ** 2 + (y - py) ** 2 < (rx + pr) ** 2 * 0.8 for px, py, pr in placed):
                continue
            placed.append((x, y, rx))
            col = random.choice(STONES)
            a = random.uniform(-0.4, 0.4)
            ell(d, x + 6, y + 8, rx, ry, (120, 140, 120, 90))
            ell(d, x, y, rx, ry, col, INK, 3)
            ell(d, x - rx * 0.3, y - ry * 0.35, rx * 0.35, ry * 0.22, (255, 255, 255, 110))
            if random.random() < 0.3:
                d.arc([x - rx * 0.7, y - ry * 0.5, x + rx * 0.7, y + ry * 0.5], 200 + a * 40, 330 + a * 40, fill=(255, 255, 255, 120), width=3)
        # the water: a clear blue tint over the bed
        water = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        wd = ImageDraw.Draw(water)
        wd.polygon([(x, y + 26) for x, y in top] + [(x, y - 26) for x, y in bot], fill=(70, 160, 220, 70))
        img = img.convert("RGBA")
        img.alpha_composite(water)
        img = img.convert("RGB")
        d = ImageDraw.Draw(img, "RGBA")
        # one big special pebble in the middle, sitting on a rock above the water
        ell(d, 800, 830, 150, 104, (100, 120, 110, 90))
        ell(d, 790, 816, 150, 104, (232, 198, 168), INK, 6)
        for k in range(3):
            d.arc([790 - 120 + k * 22, 816 - 80 + k * 16, 790 + 120 - k * 22, 816 + 80 - k * 16], 190, 340, fill=(255, 246, 230), width=5)
        ell(d, 740, 780, 44, 22, (255, 255, 255, 140))
        self.base = img
        self.reeds = []
        for x0, y0 in [(80, 1440), (150, 1470), (210, 1430), (1380, 1450), (1450, 1420), (1510, 1470), (1300, 310), (1350, 290), (260, 300)]:
            self.reeds.append((x0, y0, random.uniform(200, 320), random.uniform(0, 6)))
        self.ripples = [(random.uniform(0, 1600), random.uniform(0, 1), random.uniform(0.4, 1.0)) for _ in range(26)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # light lines moving downstream over the water
        for x0, yq, sp in self.ripples:
            x = (x0 + t * 60 * sp) % 1800 - 100
            y = bank_top(x) + 60 + yq * (bank_bottom(x) - bank_top(x) - 120)
            if abs(x - 790) < 170 and abs(y - 816) < 120:
                continue
            w = 50 + 30 * sp
            pts = [(x + k * w / 6, y + 5 * math.sin(k + t * 2 + x0)) for k in range(7)]
            d.line(pts, fill=(255, 255, 255, 150), width=5)
        # rings of water around the big pebble
        for k in range(3):
            p = (t * 0.25 + k / 3) % 1.0
            a = int(170 * (1 - p))
            r = 160 + p * 120
            d.ellipse([790 - r, 830 - r * 0.62, 790 + r, 830 + r * 0.62], outline=(255, 255, 255, a), width=5)
        # redraw the big pebble's top so the rings sit behind it
        ell(d, 790, 816, 150, 104, (232, 198, 168), INK, 6)
        for k in range(3):
            d.arc([790 - 120 + k * 22, 816 - 80 + k * 16, 790 + 120 - k * 22, 816 + 80 - k * 16], 190, 340, fill=(255, 246, 230), width=5)
        ell(d, 740, 780, 44, 22, (255, 255, 255, 140))
        # a small leaf floating downstream
        p = (t * 0.035) % 1.0
        lx = -80 + p * 1760
        ly = 560 + 50 * math.sin(p * 6 + 1)
        a = 0.4 * math.sin(t * 0.8)
        ca, sa = math.cos(a), math.sin(a)
        pts = [(lx + 80 * ca, ly + 80 * sa), (lx - 34 * sa, ly + 34 * ca), (lx - 80 * ca, ly - 80 * sa), (lx + 34 * sa, ly - 34 * ca)]
        d.polygon(pts, fill=(236, 170, 70), outline=INK)
        d.line([pts[0], pts[2]], fill=INK, width=3)
        # reeds swaying on the banks
        for x0, y0, h, ph in self.reeds:
            sw = 16 * math.sin(t * 0.9 + ph)
            tip = (x0 + sw, y0 - h)
            d.line([(x0, y0), (x0 + sw * 0.4, y0 - h * 0.5), tip], fill=(80, 130, 70), width=8)
            d.rounded_rectangle([tip[0] - 12, tip[1] - 10, tip[0] + 12, tip[1] + 60], 12, fill=(140, 92, 60), outline=INK, width=3)
            d.line([(x0, y0 - 20), (x0 - 50 + sw * 0.5, y0 - h * 0.45)], fill=(96, 150, 80), width=6)
        return img
