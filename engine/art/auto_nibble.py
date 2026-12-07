"""Scene for: nibble. A soft brown rabbit in a vegetable garden nibbling a carrot, ears twitching, with butterflies fluttering by."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (52, 40, 36)
FUR = (176, 128, 90)
FUR_LIGHT = (214, 176, 136)


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def lettuce(d, x, y, r):
    """A round lettuce head made of overlapping leaves."""
    ell(d, x, y + r * 0.3, r * 1.1, r * 0.35, (70, 110, 60, 110))
    for k in range(7):
        a = k / 7 * math.pi * 2
        ell(d, x + r * 0.45 * math.cos(a), y + r * 0.3 * math.sin(a), r * 0.6, r * 0.5, (110, 176, 80), INK, 4)
    ell(d, x, y - r * 0.1, r * 0.5, r * 0.4, (170, 214, 110), INK, 4)
    ell(d, x - r * 0.1, y - r * 0.2, r * 0.2, r * 0.15, (210, 236, 150))


class Nibble:
    WORD = "nibble"

    def __init__(self):
        random.seed(9090)
        img = vgrad(S, S, [(0, (170, 214, 240)), (0.45, (232, 240, 220)), (1, (232, 240, 220))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 300 * (1 - k / 10)
            d.ellipse([1300 - rr, 210 - rr, 1300 + rr, 210 + rr], fill=(255, 248, 210, 18))
        d.ellipse([1240, 150, 1360, 270], fill=(255, 246, 206))
        # far hills and a tree line
        d.polygon([(0, 800)] + [(x, 690 - 60 * math.sin(x / 280 + 0.6)) for x in range(0, 1601, 40)] + [(1600, 800)], fill=(170, 206, 150))
        for _ in range(14):
            x = random.uniform(0, 1600)
            y = 690 - 60 * math.sin(x / 280 + 0.6) + 20
            r = random.uniform(40, 70)
            ell(d, x, y - r * 0.6, r, r, (110, 166, 100))
        # the garden soil
        d.rectangle([0, 780, 1600, 1600], fill=(150, 196, 110))
        for i in range(4):
            y0 = 840 + i * 190
            d.rounded_rectangle([-40, y0, 1640, y0 + 110 + i * 14], 50, fill=(150, 104, 72))
            d.rounded_rectangle([-40, y0, 1640, y0 + 30], 20, fill=(170, 122, 86))
        # lettuce and carrot tops along the rows
        for i in range(4):
            y0 = 840 + i * 190
            sc = 0.6 + i * 0.25
            step = 150 * sc
            x = random.uniform(-40, 40)
            while x < 1680:
                if i >= 2 and 480 < x < 1160:
                    x += step
                    continue
                if (int(x / step) + i) % 2 == 0:
                    lettuce(d, x, y0 + 30, 52 * sc)
                else:
                    for k in range(5):
                        a = -math.pi / 2 + (k - 2) * 0.35
                        d.line([(x, y0 + 40), (x + 70 * sc * math.cos(a), y0 + 40 + 70 * sc * math.sin(a))], fill=(80, 150, 70), width=max(3, int(8 * sc)))
                    d.polygon([(x - 14 * sc, y0 + 40), (x + 14 * sc, y0 + 40), (x, y0 + 60)], fill=(240, 130, 50))
                x += step
        # wooden fence in the back
        for x in range(-20, 1640, 110):
            d.polygon([(x, 800), (x, 640), (x + 25, 615), (x + 50, 640), (x + 50, 800)], fill=(236, 214, 180), outline=INK)
            d.line([(x, 800), (x, 640), (x + 25, 615), (x + 50, 640), (x + 50, 800)], fill=INK, width=4)
        for y in (670, 750):
            d.rectangle([0, y, 1600, y + 22], fill=(220, 194, 156), outline=INK, width=4)
        # flowers along the fence
        for _ in range(40):
            x, y = random.uniform(0, 1600), random.uniform(790, 830)
            ell(d, x, y, 9, 9, random.choice([(250, 220, 90), (250, 160, 190), (255, 255, 255)]))
        # grass patch where the rabbit sits
        ell(d, 840, 1460, 470, 140, (120, 176, 90))
        self.base = img
        self.flies = [((240, 170, 210), 0.0, 380, 0.11), ((250, 200, 80), 2.1, 520, 0.08), ((140, 190, 250), 4.0, 300, 0.13)]
        self.blades = [(random.uniform(380, 1260), random.uniform(1480, 1580), random.uniform(30, 60), random.uniform(0, 6)) for _ in range(46)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        cx, cy, Z = 860, 1210, 1.35
        # ground shadow
        ell(d, cx, cy + 165 * Z, 260 * Z, 36 * Z, (70, 110, 60, 130))
        breathe = 1 + 0.012 * math.sin(t * 1.6)
        # tail
        ell(d, cx + 205 * Z, cy + 30 * Z, 42 * Z, 40 * Z, (250, 246, 238), INK, 6)
        # back leg and body
        ell(d, cx + 120 * Z, cy + 105 * Z, 110 * Z, 70 * Z, FUR, INK, 7)
        ell(d, cx + 20 * Z, cy + 40 * Z, 200 * Z * breathe, 130 * Z * breathe, FUR, INK, 7)
        ell(d, cx + 120 * Z, cy + 105 * Z, 104 * Z, 64 * Z, FUR)
        ell(d, cx - 20 * Z, cy + 80 * Z, 120 * Z, 70 * Z, FUR_LIGHT)
        ell(d, cx + 60 * Z, cy - 30 * Z, 90 * Z, 40 * Z, (196, 150, 110))
        # big back foot
        d.rounded_rectangle([cx + 40 * Z, cy + 150 * Z, cx + 190 * Z, cy + 180 * Z], int(15 * Z), fill=FUR_LIGHT, outline=INK, width=6)
        # head bobbing as it nibbles
        nib = 8 * Z * max(0.0, math.sin(t * 6.0)) * (0.5 + 0.5 * math.sin(t * 0.7))
        hx, hy = cx - 190 * Z, cy - 10 * Z + nib
        # ears, twitching now and then
        tw = 0.1 * math.sin(t * 1.3) + 0.18 * max(0.0, math.sin(t * 0.9)) ** 8 * math.sin(t * 14)
        for k, (base_a, length) in enumerate([(-1.95, 230), (-1.6, 220)]):
            a = base_a + tw * (1 if k else -0.6)
            ex, ey = hx + 20 * Z + length * Z * math.cos(a), hy - 40 * Z + length * Z * math.sin(a)
            mx, my = hx + 20 * Z + length * 0.5 * Z * math.cos(a), hy - 40 * Z + length * 0.5 * Z * math.sin(a)
            px, py = -math.sin(a) * 34 * Z, math.cos(a) * 34 * Z
            pts = [(hx + 20 * Z - px * 0.6, hy - 40 * Z - py * 0.6), (mx - px, my - py), (ex, ey), (mx + px, my + py), (hx + 20 * Z + px * 0.6, hy - 40 * Z + py * 0.6)]
            d.polygon(pts, fill=FUR, outline=INK)
            d.line(pts, fill=INK, width=6)
            d.polygon([(mx - px * 0.45, my - py * 0.45), (ex - (ex - mx) * 0.15, ey - (ey - my) * 0.15), (mx + px * 0.45, my + py * 0.45), (hx + 20 * Z, hy - 40 * Z)], fill=(240, 170, 170))
        # head (no face, just a soft muzzle and a pink nose)
        ell(d, hx, hy, 100 * Z, 82 * Z, FUR, INK, 7)
        ell(d, hx - 50 * Z, hy + 30 * Z, 48 * Z, 38 * Z, FUR_LIGHT)
        ell(d, hx - 92 * Z, hy + 14 * Z, 12 * Z, 9 * Z, (236, 130, 140))
        # front paws holding the carrot
        ell(d, hx + 10 * Z, hy + 130 * Z, 30 * Z, 50 * Z, FUR_LIGHT, INK, 6)
        ell(d, hx + 60 * Z, hy + 136 * Z, 28 * Z, 46 * Z, FUR_LIGHT, INK, 6)
        # the carrot, getting shorter bit by bit and growing back on a loop
        bite = (t * 0.06) % 1.0
        L = 200 * Z * (1 - 0.45 * bite)
        ca = 0.5
        tipx, tipy = hx - 80 * Z, hy + 70 * Z
        endx, endy = tipx + L * math.cos(ca), tipy + L * math.sin(ca)
        nx, ny = -math.sin(ca), math.cos(ca)
        w0 = 30 * Z
        d.polygon([(tipx + nx * w0 * 0.9, tipy + ny * w0 * 0.9), (endx + nx * 8, endy + ny * 8), (endx - nx * 8, endy - ny * 8), (tipx - nx * w0 * 0.9, tipy - ny * w0 * 0.9)], fill=(244, 134, 44), outline=INK)
        d.line([(tipx + nx * w0 * 0.9, tipy + ny * w0 * 0.9), (endx, endy), (tipx - nx * w0 * 0.9, tipy - ny * w0 * 0.9)], fill=INK, width=5)
        for k in range(1, 4):
            q = k / 4
            lx, ly = tipx + (endx - tipx) * q, tipy + (endy - tipy) * q
            d.line([(lx + nx * 10, ly + ny * 10), (lx - nx * 4, ly - ny * 4)], fill=(200, 96, 30), width=4)
        ell(d, tipx, tipy, w0 * 0.9, w0 * 0.9, (250, 170, 90), INK, 5)
        # carrot leaves at the far end
        for k in range(4):
            a = ca + (k - 1.5) * 0.35
            d.line([(endx, endy), (endx + 70 * Z * math.cos(a), endy + 70 * Z * math.sin(a) + 6 * math.sin(t * 2 + k))], fill=(70, 150, 60), width=int(9 * Z))
        # tiny crumbs falling
        for k in range(3):
            p = (t * 0.8 + k / 3) % 1.0
            ell(d, tipx - 10 * Z + k * 12, tipy + 30 * Z + p * 120 * Z, 5, 5, (244, 150, 60, int(255 * (1 - p))))
        # grass blades in front
        for x, y, h, ph in self.blades:
            sw = 8 * math.sin(t * 1.3 + ph)
            d.line([(x, y), (x + sw, y - h)], fill=(80, 150, 70), width=6)
        # butterflies
        for col, ph, rad, sp in self.flies:
            a = t * sp * 2 * math.pi + ph
            bx = 800 + rad * 1.6 * math.sin(a)
            by = 470 + rad * 0.5 * math.sin(2 * a) + 40 * math.sin(t * 0.7 + ph)
            fl = abs(math.sin(t * 9 + ph))
            w = 50 * (0.25 + 0.75 * fl)
            dark = tuple(max(0, c - 60) for c in col)
            ell(d, bx - w * 0.7, by - 20, w * 0.7, 38, col, dark, 3)
            ell(d, bx + w * 0.7, by - 20, w * 0.7, 38, col, dark, 3)
            ell(d, bx - w * 0.5, by + 22, w * 0.5, 26, col, dark, 3)
            ell(d, bx + w * 0.5, by + 22, w * 0.5, 26, col, dark, 3)
            d.line([(bx, by - 36), (bx, by + 36)], fill=INK, width=7)
        return img
