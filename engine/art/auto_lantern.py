"""Scene for: lantern. Round paper lanterns hanging across an old town street at dusk, gently swaying and glowing."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (44, 30, 36)
COLS = [(230, 70, 60), (246, 140, 50), (250, 196, 70), (226, 92, 120), (240, 110, 60)]


class Lantern:
    WORD = "lantern"

    def __init__(self):
        random.seed(733)
        img = vgrad(S, S, [(0, (60, 54, 110)), (0.45, (190, 110, 130)), (0.62, (244, 170, 130)), (1, (244, 170, 130))])
        d = ImageDraw.Draw(img, "RGBA")
        for _ in range(30):
            x, y = random.uniform(0, 1600), random.uniform(0, 420)
            r = random.uniform(2, 5)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 245, 220, 200))
        d.ellipse([1180, 150, 1270, 240], fill=(255, 244, 214))
        # old shophouses on both sides, in perspective
        def house(x0, x1, top, wall, roof, side):
            d.rectangle([x0, top, x1, 1600], fill=wall, outline=INK, width=6)
            # tiled roof
            d.polygon([(x0 - 30, top + 10), (x1 + 30, top + 10), (x1 + 10, top - 60), (x0 - 10, top - 60)], fill=roof, outline=INK)
            for k in range(8):
                xx = x0 - 20 + k * (x1 - x0 + 40) / 7
                d.line([(xx, top + 8), (xx + 6, top - 56)], fill=INK, width=3)
            # warm windows with shutters
            for wy in (top + 70, top + 330):
                wx0, wx1 = x0 + (x1 - x0) * 0.25, x0 + (x1 - x0) * 0.75
                d.rectangle([wx0, wy, wx1, wy + 170], fill=(255, 214, 130), outline=INK, width=5)
                d.line([((wx0 + wx1) / 2, wy), ((wx0 + wx1) / 2, wy + 170)], fill=INK, width=4)
                d.rectangle([wx0 - 50, wy, wx0, wy + 170], fill=(70, 120, 110), outline=INK, width=4)
                d.rectangle([wx1, wy, wx1 + 50, wy + 170], fill=(70, 120, 110), outline=INK, width=4)
            # shop awning
            ay = top + 600
            d.polygon([(x0 - 20, ay), (x1 + 20, ay), (x1 + 50, ay + 80), (x0 - 50, ay + 80)], fill=(196, 70, 60), outline=INK)
            for k in range(6):
                xx = x0 - 40 + k * (x1 - x0 + 80) / 5
                d.line([(xx, ay + 80), (xx + 10, ay)], fill=(250, 230, 200), width=10)
            d.rectangle([x0 + 20, ay + 80, x1 - 20, 1600], fill=(110, 70, 50), outline=INK, width=5)
            d.rectangle([x0 + 50, ay + 120, x1 - 50, ay + 400], fill=(255, 200, 120))
        # far street end
        d.rectangle([0, 1060, 1600, 1600], fill=(140, 104, 104))
        d.polygon([(200, 1600), (700, 1060), (900, 1060), (1400, 1600)], fill=(170, 128, 120))
        d.rectangle([520, 960, 1080, 1060], fill=(120, 96, 120))
        for k in range(6):
            d.rectangle([540 + k * 90, 990, 560 + k * 90, 1020], fill=(255, 220, 150))
        # cobblestones
        for r in range(9):
            y = 1080 + r * r * 7 + r * 10
            for c in range(-r - 2, r + 3):
                x = 800 + c * (30 + r * 10)
                w = 12 + r * 4
                d.rounded_rectangle([x - w, y, x + w, y + 6 + r * 2], 4, fill=(196, 150, 136))
        house(330, 520, 600, (226, 176, 110), (130, 60, 50), -1)
        house(1080, 1270, 600, (240, 200, 120), (130, 60, 50), 1)
        house(-60, 300, 360, (238, 196, 96), (150, 70, 56), -1)
        house(1300, 1660, 360, (232, 180, 90), (150, 70, 56), 1)
        # river of warm light on the ground
        for k in range(8):
            rr = 380 * (1 - k / 8)
            d.ellipse([800 - rr, 1300 - rr * 0.35, 800 + rr, 1300 + rr * 0.35], fill=(255, 210, 150, 16))
        self.base = img
        # strings of lanterns: (x0, y0, x1, y1, sag, count, size)
        self.strings = [(300, 380, 1300, 380, 170, 4, 92), (520, 640, 1080, 640, 70, 5, 46)]
        self.lan = []
        for si, (x0, y0, x1, y1, sag, n, sz) in enumerate(self.strings):
            for i in range(n):
                s = (i + 1) / (n + 1)
                self.lan.append((si, s, sz * random.uniform(0.9, 1.1), random.choice(COLS), random.uniform(0, 6)))
        self.lan.sort(key=lambda l: -l[0])
        self.fire = [(random.uniform(200, 1400), random.uniform(0, 1), random.uniform(0, 6)) for _ in range(16)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        for si, (x0, y0, x1, y1, sag, n, sz) in enumerate(self.strings):
            sg = sag + 8 * math.sin(t * 0.7 + si)
            pts = [(x0 + (x1 - x0) * s, y0 + 4 * sg * s * (1 - s)) for s in [i / 30 for i in range(31)]]
            d.line(pts, fill=INK, width=5)
        for si, s, sz, col, ph in self.lan:
            x0, y0, x1, y1, sag, n, _ = self.strings[si]
            sg = sag + 8 * math.sin(t * 0.7 + si)
            ax, ay = x0 + (x1 - x0) * s, y0 + 4 * sg * s * (1 - s)
            sw = 0.09 * math.sin(t * 0.9 + ph)
            L = sz * 0.6
            cx, cy = ax + (L + sz) * math.sin(sw), ay + (L + sz) * math.cos(sw)
            fl = 0.85 + 0.15 * math.sin(t * 3 + ph * 2)
            for k in range(4):
                rr = sz * (2.4 - k * 0.35)
                d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(255, 200, 120, int(18 * fl)))
            d.line([(ax, ay), (cx, cy - sz)], fill=INK, width=4)
            d.rectangle([cx - sz * 0.35, cy - sz * 1.1, cx + sz * 0.35, cy - sz * 0.85], fill=(70, 50, 40), outline=INK, width=3)
            d.ellipse([cx - sz, cy - sz * 0.95, cx + sz, cy + sz * 0.95], fill=col, outline=INK, width=5)
            glowc = tuple(min(255, c + 70) for c in col) + (int(170 * fl),)
            d.ellipse([cx - sz * 0.6, cy - sz * 0.6, cx + sz * 0.6, cy + sz * 0.6], fill=glowc)
            rib = (120, 40, 30, 90)
            d.arc([cx - sz * 0.55, cy - sz * 0.95, cx + sz * 0.55, cy + sz * 0.95], 90, 270, fill=rib, width=3)
            d.arc([cx - sz * 0.55, cy - sz * 0.95, cx + sz * 0.55, cy + sz * 0.95], 270, 90, fill=rib, width=3)
            d.line([(cx, cy - sz * 0.95), (cx, cy + sz * 0.95)], fill=rib, width=3)
            d.rectangle([cx - sz * 0.35, cy + sz * 0.85, cx + sz * 0.35, cy + sz * 1.1], fill=(70, 50, 40), outline=INK, width=3)
            tx = cx + 6 * math.sin(t * 1.3 + ph)
            for k in range(3):
                d.line([(cx - sz * 0.15 + k * sz * 0.15, cy + sz * 1.1), (tx - sz * 0.15 + k * sz * 0.15, cy + sz * 1.7)], fill=(250, 210, 90), width=4)
        # fireflies / floating sparks
        for x, ph, sp in self.fire:
            p = (ph + t * 0.03) % 1.0
            fx = x + 40 * math.sin(t * 0.7 + sp)
            fy = 1300 - p * 900
            a = int(200 * math.sin(p * math.pi) * (0.6 + 0.4 * math.sin(t * 4 + sp)))
            d.ellipse([fx - 12, fy - 12, fx + 12, fy + 12], fill=(255, 220, 140, a // 3))
            d.ellipse([fx - 5, fy - 5, fx + 5, fy + 5], fill=(255, 240, 190, a))
        return img
