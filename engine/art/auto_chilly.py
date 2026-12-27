"""Scene for: chilly. A chilly winter morning seen from a cozy window, with frost on the glass, a knitted scarf and mittens on a hook, a steaming mug and pale sun over bare trees."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (56, 62, 80)
WX0, WY0, WX1, WY1 = 420, 200, 1380, 1060


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def bare_tree(d, x, y, h, a, depth, col, w):
    if depth == 0 or h < 12:
        return
    x2, y2 = x + h * math.cos(a), y + h * math.sin(a)
    d.line([(x, y), (x2, y2)], fill=col, width=max(2, int(w)))
    for s in (-1, 1):
        bare_tree(d, x2, y2, h * 0.7, a + s * 0.45, depth - 1, col, w * 0.65)


class Chilly:
    WORD = "chilly"

    def __init__(self):
        random.seed(1717)
        img = vgrad(S, S, [(0, (232, 222, 210)), (1, (220, 206, 190))])
        d = ImageDraw.Draw(img, "RGBA")
        # wallpaper stripes
        for x in range(0, 1600, 90):
            d.rectangle([x, 0, x + 40, 1600], fill=(226, 214, 200))
        # view outside: pale winter sky, sun, frosty field and bare trees
        sky = vgrad(WX1 - WX0, WY1 - WY0, [(0, (190, 212, 232)), (0.6, (236, 236, 240)), (1, (236, 236, 240))])
        img.paste(sky, (WX0, WY0))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(8):
            rr = 180 * (1 - k / 8)
            d.ellipse([1100 - rr, 400 - rr, 1100 + rr, 400 + rr], fill=(255, 250, 230, 24))
        ell(d, 1100, 400, 60, 60, (255, 248, 226))
        d.polygon([(WX0, 820), (700, 760), (1000, 800), (WX1, 750), (WX1, WY1), (WX0, WY1)], fill=(236, 240, 246))
        d.polygon([(WX0, 900), (800, 870), (WX1, 900), (WX1, WY1), (WX0, WY1)], fill=(246, 248, 252))
        for tx, ty, h in [(560, 860, 140), (780, 820, 110), (1220, 830, 130), (980, 860, 90)]:
            bare_tree(d, tx, ty, h, -math.pi / 2, 6, (110, 96, 96), 14)
        for x in range(WX0, WX1, 70):
            d.line([(x, 940), (x, 990)], fill=(140, 120, 110), width=6)
        d.line([(WX0, 955), (WX1, 955)], fill=(140, 120, 110), width=5)
        # frost in the corners of the glass
        for cx, cy in ((WX0, WY0), (WX1, WY0), (WX0, WY1), (WX1, WY1)):
            for k in range(30):
                a = random.uniform(0, 2 * math.pi)
                r = random.uniform(0, 170)
                x, y = cx + r * math.cos(a), cy + r * math.sin(a)
                if WX0 < x < WX1 and WY0 < y < WY1:
                    for j in range(3):
                        b = random.uniform(0, 6.3)
                        d.line([(x, y), (x + 26 * math.cos(b), y + 26 * math.sin(b))], fill=(255, 255, 255, 170), width=3)
            for k in range(6):
                rr = 200 - k * 30
                d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(255, 255, 255, 18))
        # window frame
        d.rectangle([WX0, WY0, WX1, WY1], outline=(250, 246, 240), width=30)
        d.rectangle([WX0 - 15, WY0 - 15, WX1 + 15, WY1 + 15], outline=INK, width=5)
        d.line([((WX0 + WX1) / 2, WY0), ((WX0 + WX1) / 2, WY1)], fill=(250, 246, 240), width=26)
        d.line([(WX0, (WY0 + WY1) / 2), (WX1, (WY0 + WY1) / 2)], fill=(250, 246, 240), width=26)
        # window sill
        d.rectangle([WX0 - 60, WY1 + 10, WX1 + 60, WY1 + 60], fill=(250, 246, 240), outline=INK, width=5)
        # a coat hook rail on the left wall
        d.rectangle([60, 300, 360, 330], fill=(150, 100, 64), outline=INK, width=4)
        for hx in (110, 210, 310):
            d.arc([hx - 20, 330, hx + 20, 380], 0, 180, fill=INK, width=8)
        # knitted scarf hanging
        sx = 120
        d.polygon([(sx - 20, 350), (sx + 40, 350), (sx + 50, 900), (sx - 20, 900)], fill=(200, 70, 70), outline=INK)
        d.polygon([(sx + 30, 350), (sx + 90, 350), (sx + 110, 820), (sx + 40, 820)], fill=(220, 90, 80), outline=INK)
        for y in range(380, 900, 60):
            d.line([(sx - 20, y), (sx + 48, y)], fill=(250, 240, 230), width=8)
        for x in range(sx - 16, sx + 50, 12):
            d.line([(x, 900), (x, 950)], fill=(200, 70, 70), width=5)
        # mittens on a string
        d.line([(310, 360), (250, 520)], fill=INK, width=3)
        d.line([(310, 360), (360, 540)], fill=INK, width=3)
        for mx, my, col in ((250, 600, (90, 140, 200)), (360, 620, (90, 140, 200))):
            d.rounded_rectangle([mx - 50, my - 90, mx + 50, my + 70], 40, fill=col, outline=INK, width=4)
            ell(d, mx + 52, my - 20, 22, 36, col, INK, 4)
            d.rectangle([mx - 52, my + 50, mx + 52, my + 80], fill=(250, 246, 240), outline=INK, width=3)
            for k in range(3):
                d.line([(mx - 30 + k * 30, my - 60), (mx - 30 + k * 30, my + 40)], fill=(130, 180, 230), width=4)
        # table in front with a mug and a book
        d.rectangle([0, 1250, 1600, 1600], fill=(170, 116, 76))
        d.rectangle([0, 1250, 1600, 1280], fill=(196, 140, 96), outline=INK, width=4)
        mx, my = 1000, 1260
        d.rounded_rectangle([mx - 80, my - 160, mx + 80, my], 22, fill=(250, 244, 232), outline=INK, width=5)
        d.arc([mx + 50, my - 130, mx + 130, my - 40], 270, 90, fill=INK, width=16)
        d.arc([mx + 50, my - 130, mx + 130, my - 40], 270, 90, fill=(250, 244, 232), width=8)
        ell(d, mx, my - 158, 76, 16, (130, 80, 50), INK, 3)
        for k in range(4):
            d.line([(mx - 60 + k * 40, my - 120), (mx - 50 + k * 40, my - 30)], fill=(120, 170, 210), width=10)
        self.mug = (mx, my - 170)
        d.polygon([(500, 1270), (820, 1270), (840, 1220), (520, 1220)], fill=(120, 150, 110), outline=INK)
        d.polygon([(520, 1220), (840, 1220), (840, 1200), (520, 1200)], fill=(250, 246, 236), outline=INK)
        # wood grain, a plaid blanket hanging over the table edge and a plate of cookies
        for y in range(1340, 1600, 70):
            d.line([(0, y), (1600, y)], fill=(150, 100, 64), width=4)
        d.polygon([(160, 1280), (520, 1280), (540, 1600), (140, 1600)], fill=(90, 130, 110), outline=INK)
        for x in range(170, 530, 60):
            d.line([(x, 1280), (x - 4 + (x - 340) * 0.05, 1600)], fill=(220, 200, 120), width=8)
        for y in range(1310, 1600, 60):
            d.line([(150, y), (535, y)], fill=(200, 80, 70), width=10)
        ell(d, 1300, 1300, 170, 36, (250, 250, 246), INK, 4)
        for k, (dx, dy) in enumerate([(-80, -16), (10, -24), (90, -14), (-30, -50), (50, -52)]):
            ell(d, 1300 + dx, 1300 + dy, 50, 22, (214, 160, 96), INK, 3)
            for j in range(3):
                ell(d, 1300 + dx - 18 + j * 18, 1300 + dy - 2 + (j % 2) * 6, 5, 4, (110, 66, 40))
        # a candle in a jar
        d.rounded_rectangle([1460, 1150, 1540, 1270], 14, fill=(240, 230, 210, 220), outline=INK, width=4)
        d.rectangle([1478, 1180, 1522, 1260], fill=(250, 240, 220))
        self.candle = (1500, 1180)
        self.base = img
        self.flakes = [(random.uniform(WX0 + 30, WX1 - 30), random.uniform(0, 1), random.uniform(0.04, 0.07)) for _ in range(24)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # a few light snowflakes falling outside the window
        for x0, p0, sp in self.flakes:
            p = (p0 + t * sp) % 1.0
            y = WY0 + 30 + p * (WY1 - WY0 - 60)
            x = x0 + 20 * math.sin(t * 0.8 + x0)
            if abs(x - (WX0 + WX1) / 2) > 16 and abs(y - (WY0 + WY1) / 2) > 16:
                ell(d, x, y, 6, 6, (255, 255, 255, 230))
        # steam from the mug
        x, y = self.mug
        for k in range(3):
            pts = [(x - 30 + 30 * k + 12 * math.sin(t * 1.3 + q / 5 + k), y - q * 10) for q in range(14)]
            d.line(pts, fill=(255, 255, 255, 190), width=7)
        cx, cy = self.candle
        fl = 1 + 0.15 * math.sin(t * 6)
        ell(d, cx, cy - 20 * fl, 10, 20 * fl, (255, 200, 80))
        ell(d, cx, cy - 14 * fl, 4, 9 * fl, (255, 246, 200))
        # the scarf ends and mittens swaying a little in a draft
        sw = 6 * math.sin(t * 0.7)
        for x0 in range(104, 170, 12):
            d.line([(x0, 900), (x0 + sw, 952)], fill=(200, 70, 70), width=5)
        return img
