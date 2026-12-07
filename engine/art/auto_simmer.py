"""Scene for: simmer. A cozy kitchen at dusk, a pot of soup simmering on the stove with small bubbles and curls of steam rising."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (56, 38, 34)


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


class Simmer:
    WORD = "simmer"

    def __init__(self):
        random.seed(6161)
        img = vgrad(S, S, [(0, (244, 214, 170)), (1, (232, 190, 146))])
        d = ImageDraw.Draw(img, "RGBA")
        # tiled wall
        for r in range(0, 12):
            for c in range(0, 14):
                x, y = c * 120 + (60 if r % 2 else 0) - 60, 560 + r * 70
                d.rounded_rectangle([x + 4, y + 4, x + 116, y + 66], 8, fill=(250, 238, 214), outline=(220, 196, 160), width=3)
        # window with a dusk sky
        wx0, wy0, wx1, wy1 = 980, 120, 1480, 520
        sky = vgrad(wx1 - wx0, wy1 - wy0, [(0, (110, 96, 160)), (0.6, (240, 150, 130)), (1, (252, 200, 140))])
        img.paste(sky, (wx0, wy0))
        d = ImageDraw.Draw(img, "RGBA")
        d.ellipse([1300, 330, 1380, 410], fill=(255, 226, 170))
        d.polygon([(wx0, wy1), (wx0, 430), (1100, 400), (1220, 450), (1340, 410), (wx1, 440), (wx1, wy1)], fill=(90, 80, 120))
        for k in range(5):
            d.rectangle([1010 + k * 90, 460, 1030 + k * 90, 480], fill=(255, 220, 140))
        d.rectangle([wx0, wy0, wx1, wy1], outline=(140, 96, 64), width=24)
        d.line([((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], fill=(140, 96, 64), width=16)
        d.line([(wx0, (wy0 + wy1) / 2), (wx1, (wy0 + wy1) / 2)], fill=(140, 96, 64), width=16)
        d.rectangle([wx0 - 40, wy1, wx1 + 40, wy1 + 30], fill=(160, 110, 74), outline=INK, width=5)
        # little potted plant on the sill
        d.polygon([(1080, wy1), (1060, wy1 - 70), (1150, wy1 - 70), (1130, wy1)], fill=(206, 110, 70), outline=INK)
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.45
            ell(d, 1105 + 60 * math.cos(a), wy1 - 80 + 60 * math.sin(a), 26, 16, (90, 160, 90), INK, 3)
        # shelf with jars on the left
        d.rectangle([80, 500, 700, 530], fill=(160, 110, 74), outline=INK, width=5)
        for x, h, col in [(120, 120, (240, 200, 90)), (240, 160, (200, 90, 70)), (370, 110, (130, 170, 90)), (480, 140, (236, 150, 80)), (600, 100, (170, 130, 200))]:
            d.rounded_rectangle([x, 500 - h, x + 84, 500], 14, fill=(230, 240, 240), outline=INK, width=5)
            d.rounded_rectangle([x + 8, 500 - h * 0.7, x + 76, 492], 10, fill=col)
            d.rectangle([x + 6, 500 - h - 22, x + 78, 500 - h + 2], fill=(150, 100, 70), outline=INK, width=4)
        # hanging herbs
        d.line([(120, 120), (720, 120)], fill=(140, 96, 64), width=10)
        for k in range(5):
            x = 170 + k * 120
            d.line([(x, 120), (x, 200)], fill=INK, width=4)
            for j in range(7):
                a = math.pi / 2 + (j - 3) * 0.28
                ell(d, x + 70 * math.cos(a) * 0.6, 200 + 70 * math.sin(a), 16, 30, random.choice([(110, 160, 90), (90, 140, 80), (130, 176, 100)]), INK, 3)
        # counter and stove
        d.rectangle([0, 1180, 1600, 1600], fill=(170, 116, 80))
        d.rectangle([0, 1160, 1600, 1200], fill=(220, 210, 196), outline=INK, width=6)
        for k in range(4):
            d.rectangle([40 + k * 400, 1240, 380 + k * 400, 1560], fill=(186, 130, 92), outline=INK, width=6)
            d.rounded_rectangle([180 + k * 400, 1270, 240 + k * 400, 1290], 8, fill=(240, 220, 170), outline=INK, width=3)
        # stove top
        d.rounded_rectangle([420, 1090, 1180, 1180], 14, fill=(70, 66, 72), outline=INK, width=6)
        for k in range(4):
            ell(d, 520 + k * 190, 1215, 26, 18, (220, 220, 220), INK, 4)
        # cutting board with veggies on the right
        d.rounded_rectangle([1220, 1080, 1520, 1160], 20, fill=(214, 166, 110), outline=INK, width=6)
        for x, col in [(1280, (240, 130, 50)), (1330, (240, 130, 50)), (1380, (240, 130, 50))]:
            ell(d, x, 1100, 22, 12, col, INK, 3)
        ell(d, 1460, 1090, 40, 36, (120, 180, 80), INK, 4)
        ell(d, 160, 1110, 60, 50, (240, 200, 110), INK, 5)
        ell(d, 260, 1124, 44, 36, (200, 80, 70), INK, 5)
        self.base = img
        self.bubbles = [(random.uniform(-200, 200), random.uniform(-26, 26), random.uniform(8, 22), random.uniform(0, 1), random.uniform(0.3, 0.6)) for _ in range(28)]
        self.steam = [(random.uniform(-150, 150), random.uniform(0, 1), random.uniform(0, 6)) for _ in range(9)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        px, py = 800, 870
        # low blue flame under the pot
        for k in range(9):
            x = px - 200 + k * 50
            h = 22 + 8 * math.sin(t * 6 + k * 1.7)
            d.polygon([(x - 14, 1092), (x, 1092 - h), (x + 14, 1092)], fill=(90, 140, 240, 220))
            d.polygon([(x - 6, 1092), (x, 1092 - h * 0.5), (x + 6, 1092)], fill=(200, 230, 255))
        # the pot
        d.rounded_rectangle([px - 300, py, px + 300, py + 230], 60, fill=(200, 76, 60), outline=INK, width=8)
        d.rectangle([px - 300, py, px + 300, py + 40], fill=(200, 76, 60))
        d.rounded_rectangle([px - 270, py + 60, px - 200, py + 200], 30, fill=(230, 120, 100, 120))
        for x0 in (px - 370, px + 280):
            d.rounded_rectangle([x0, py + 40, x0 + 90, py + 80], 18, fill=(70, 66, 72), outline=INK, width=6)
        # rim and soup surface
        ell(d, px, py, 310, 60, (160, 56, 46), INK, 8)
        ell(d, px, py + 6, 280, 46, (236, 160, 70))
        ell(d, px - 40, py - 4, 200, 26, (248, 186, 96))
        # little bits of veg floating
        for k, (ox, oy) in enumerate([(-150, 10), (-60, 22), (40, -10), (130, 14), (200, -2), (-210, -4)]):
            dx = 6 * math.sin(t * 0.8 + k)
            col = (240, 120, 40) if k % 2 else (110, 170, 80)
            ell(d, px + ox + dx, py + 6 + oy, 14, 8, col, INK, 2)
        # bubbles rising and popping
        for ox, oy, r, ph, sp in self.bubbles:
            p = (ph + t * sp) % 1.0
            rr = r * math.sin(p * math.pi)
            if rr < 2:
                continue
            x, y = px + ox, py + 6 + oy
            ell(d, x, y, rr, rr * 0.7, (255, 210, 130), (190, 110, 50), 3)
            ell(d, x - rr * 0.3, y - rr * 0.25, rr * 0.3, rr * 0.2, (255, 244, 210))
        # wooden spoon resting in the pot
        sw = 0.04 * math.sin(t * 0.6)
        sx0, sy0 = px + 120, py + 10
        sx1, sy1 = sx0 + 330 * math.cos(-1.0 + sw), sy0 + 330 * math.sin(-1.0 + sw)
        d.line([(sx0, sy0), (sx1, sy1)], fill=INK, width=30)
        d.line([(sx0, sy0), (sx1, sy1)], fill=(214, 166, 110), width=20)
        # curls of steam
        for ox, ph, sp in self.steam:
            p = (ph + t * 0.07) % 1.0
            a = int(150 * math.sin(p * math.pi))
            pts = []
            for k in range(14):
                q = k / 13
                y = py - 40 - p * 420 - q * 220
                x = px + ox + 40 * math.sin(q * 5 + t * 0.9 + sp) * (0.4 + q)
                pts.append((x, y))
            d.line(pts, fill=(255, 255, 255, a), width=22)
            d.line(pts, fill=(255, 255, 255, min(255, a + 40)), width=8)
        return img
