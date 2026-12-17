"""Scene for: hearty. A wooden table by a sunny window with a hearty breakfast: eggs and bacon in a pan, a stack of toast, a bowl of soup and a mug, with steam curling up and butter slowly melting."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (74, 46, 34)
TABLE_Y = 860


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def steam(d, x, y, t, ph, n=2, h=12, a=170):
    for k in range(n):
        pts = [(x - 14 * (n - 1) + 28 * k + 12 * math.sin(t * 1.3 + q / 5 + k + ph), y - q * 9) for q in range(h)]
        d.line(pts, fill=(255, 255, 255, a), width=6)


class Hearty:
    WORD = "hearty"

    def __init__(self):
        random.seed(6060)
        img = vgrad(S, S, [(0, (252, 236, 214)), (1, (246, 222, 196))])
        d = ImageDraw.Draw(img, "RGBA")
        # wallpaper stripes
        for x in range(0, 1600, 80):
            d.rectangle([x, 0, x + 36, TABLE_Y], fill=(250, 226, 200))
        # window with morning light
        d.rounded_rectangle([520, 80, 1080, 600], 24, fill=(250, 244, 232), outline=INK, width=6)
        d.rectangle([550, 110, 1050, 570], fill=(180, 222, 242))
        for k in range(8):
            rr = 200 * (1 - k / 8)
            d.ellipse([900 - rr, 230 - rr, 900 + rr, 230 + rr], fill=(255, 248, 210, 26))
        ell(d, 900, 230, 60, 60, (255, 248, 214))
        d.polygon([(550, 470), (700, 400), (840, 450), (1050, 380), (1050, 570), (550, 570)], fill=(150, 200, 130))
        d.line([(800, 110), (800, 570)], fill=(250, 244, 232), width=16)
        d.line([(550, 340), (1050, 340)], fill=(250, 244, 232), width=16)
        # curtains
        for x0, sgn in ((460, 1), (1140, -1)):
            pts = [(x0 - 70 * sgn, 60)] + [(x0 + sgn * (40 + 30 * math.sin(y / 60)), y) for y in range(60, 660, 30)] + [(x0 - 70 * sgn, 660)]
            d.polygon(pts, fill=(230, 120, 100), outline=INK)
        d.rectangle([400, 50, 1200, 70], fill=(150, 100, 60), outline=INK)
        # hanging plant and a shelf with jars
        d.rectangle([1260, 300, 1560, 322], fill=(170, 114, 70), outline=INK, width=4)
        for jx, col in [(1300, (250, 210, 120)), (1390, (240, 160, 140)), (1480, (200, 220, 160))]:
            d.rounded_rectangle([jx - 34, 200, jx + 34, 300], 12, fill=col, outline=INK, width=4)
            d.rectangle([jx - 38, 186, jx + 38, 206], fill=(160, 104, 64), outline=INK, width=3)
        d.polygon([(130, 320), (250, 320), (230, 400), (150, 400)], fill=(214, 120, 90), outline=INK)
        d.line([(190, 0), (130, 320)], fill=INK, width=3)
        d.line([(190, 0), (250, 320)], fill=INK, width=3)
        for k in range(9):
            a = math.pi * (0.1 + 0.8 * k / 8)
            x, y = 190 + 110 * math.cos(a), 350 + 140 * math.sin(a)
            ell(d, x, y, 22, 34, (100, 160, 80), (60, 110, 50), 3)
        # the table with a cloth
        d.rectangle([0, TABLE_Y, 1600, 1600], fill=(190, 128, 80))
        for y in range(TABLE_Y + 60, 1600, 90):
            d.line([(0, y), (1600, y)], fill=(160, 104, 62), width=4)
        d.polygon([(160, TABLE_Y + 40), (1440, TABLE_Y + 40), (1560, 1560), (40, 1560)], fill=(250, 246, 236), outline=INK)
        for x in range(160, 1440, 64):
            xb = 40 + (x - 160) * 1520 / 1280
            d.line([(x, TABLE_Y + 40), (xb, 1560)], fill=(240, 180, 170, 140), width=12)
        # big plate with eggs, bacon and sausages (center)
        px, py = 800, 1180
        ell(d, px + 10, py + 18, 330, 150, (120, 80, 50, 70))
        ell(d, px, py, 330, 150, (250, 250, 248), INK, 6)
        ell(d, px, py, 260, 112, (240, 240, 236))
        for ex, ey in ((px - 110, py - 20), (px + 40, py - 40)):
            pts = [(ex + (88 + 16 * math.sin(k * 1.9)) * math.cos(k * math.pi / 8), ey + (58 + 10 * math.sin(k * 2.3)) * math.sin(k * math.pi / 8)) for k in range(16)]
            d.polygon(pts, fill=(255, 255, 250), outline=INK)
            ell(d, ex + 6, ey - 4, 34, 28, (250, 180, 40), INK, 4)
            ell(d, ex - 4, ey - 12, 10, 7, (255, 230, 160))
        for k in range(2):
            y = py + 50 + k * 34
            pts = [(px - 40 + q * 16, y + 10 * math.sin(q * 0.9 + k)) for q in range(14)]
            d.line(pts, fill=INK, width=30)
            d.line(pts, fill=(200, 80, 70), width=22)
            d.line([(p[0], p[1] - 2) for p in pts], fill=(250, 200, 180), width=6)
        for k in range(2):
            d.rounded_rectangle([px + 120, py - 10 + k * 46, px + 250, py + 26 + k * 46], 18, fill=(170, 90, 50), outline=INK, width=4)
        # tomatoes
        for tx, ty in ((px - 220, py + 40), (px - 180, py + 70)):
            ell(d, tx, ty, 30, 26, (230, 70, 60), INK, 4)
            ell(d, tx - 8, ty - 8, 8, 5, (255, 180, 170))
        # stack of toast on a board (left)
        bx, by = 330, 1000
        d.rounded_rectangle([bx - 170, by + 30, bx + 170, by + 80], 16, fill=(170, 112, 66), outline=INK, width=4)
        for k in range(4):
            y = by + 10 - k * 34
            d.rounded_rectangle([bx - 120 + k * 4, y - 60, bx + 120 - k * 4, y + 20], 30, fill=(214, 150, 80), outline=INK, width=4)
            d.rounded_rectangle([bx - 104 + k * 4, y - 46, bx + 104 - k * 4, y + 10], 24, fill=(250, 216, 150))
        self.butter = (bx, by - 136)
        # soup bowl (right)
        sx, sy = 1270, 1010
        d.chord([sx - 150, sy - 80, sx + 150, sy + 140], 0, 180, fill=(80, 140, 170), outline=INK, width=5)
        ell(d, sx, sy + 30, 150, 40, (236, 150, 70), INK, 5)
        for _ in range(9):
            ell(d, sx + random.uniform(-110, 110), sy + 30 + random.uniform(-20, 20), 12, 8, random.choice([(250, 200, 90), (120, 170, 80), (230, 100, 60)]))
        d.line([(sx + 60, sy + 20), (sx + 200, sy - 110)], fill=(190, 190, 200), width=14)
        self.soup = (sx, sy)
        # mug of coffee
        mx, my = 1060, 880
        d.rounded_rectangle([mx - 60, my - 90, mx + 60, my + 30], 18, fill=(250, 246, 236), outline=INK, width=5)
        d.arc([mx + 30, my - 70, mx + 100, my], 270, 90, fill=INK, width=14)
        d.arc([mx + 30, my - 70, mx + 100, my], 270, 90, fill=(250, 246, 236), width=6)
        ell(d, mx, my - 88, 56, 12, (120, 70, 40), INK, 3)
        d.rectangle([mx - 60, my - 50, mx + 60, my - 34], fill=(230, 120, 100))
        self.mug = (mx, my - 96)
        # glass of orange juice
        jx, jy = 560, 900
        d.polygon([(jx - 50, jy - 130), (jx + 50, jy - 130), (jx + 40, jy + 20), (jx - 40, jy + 20)], fill=(250, 170, 50), outline=INK)
        d.polygon([(jx - 50, jy - 130), (jx + 50, jy - 130), (jx + 48, jy - 104), (jx - 48, jy - 104)], fill=(255, 230, 190))
        d.line([(jx - 30, jy - 100), (jx - 24, jy)], fill=(255, 220, 150), width=6)
        self.base = img
        self.motes = [(random.uniform(500, 1100), random.uniform(500, 1000), random.uniform(0, 6)) for _ in range(12)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # dust in the sunlight
        for x, y, ph in self.motes:
            ell(d, x + 30 * math.sin(t * 0.3 + ph), y + 20 * math.cos(t * 0.25 + ph), 5, 5, (255, 250, 220, int(120 + 80 * math.sin(t + ph))))
        # butter slowly melting on the top toast
        bx, by = self.butter
        m = 0.5 + 0.5 * math.sin(t * 0.3)
        w = 40 + 20 * m
        d.rounded_rectangle([bx - w, by - 20 + 8 * m, bx + w, by + 12], int(8 + 6 * m), fill=(255, 230, 120), outline=INK, width=3)
        d.ellipse([bx - w - 14, by + 4, bx + w + 14, by + 24], fill=(255, 230, 120, 160))
        # steam from the soup, the mug and the plate
        steam(d, self.soup[0], self.soup[1] - 20, t, 0.0, 3, 14)
        steam(d, self.mug[0], self.mug[1], t, 1.7, 2, 12)
        steam(d, 800, 1100, t, 3.1, 2, 10, 120)
        return img
