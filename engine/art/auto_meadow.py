"""Scene for: meadow. A sunny meadow of tall grass and wild flowers, with butterflies and drifting clouds."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (36, 40, 34)
FLOWER = [(250, 250, 245), (250, 214, 80), (236, 110, 120), (170, 140, 230), (250, 160, 70)]


class Meadow:
    WORD = "meadow"

    def __init__(self):
        random.seed(342)
        img = vgrad(S, S, [(0, (126, 190, 236)), (0.55, (214, 236, 244)), (1, (214, 236, 244))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 416 * (1 - k / 10)
            d.ellipse([1250 - rr, 300 - rr, 1250 + rr, 300 + rr], fill=(255, 246, 200, 22))
        d.ellipse([1170, 220, 1330, 380], fill=(255, 240, 170))
        # far hills with a line of trees
        d.polygon([(0, 760)] + [(x, 690 - 60 * math.sin(x / 380 + 1.2)) for x in range(0, 1601, 40)] + [(1600, 1600), (0, 1600)], fill=(150, 196, 150))
        for k in range(14):
            tx = 60 + k * 112 + random.uniform(-20, 20)
            ty = 690 - 60 * math.sin(tx / 380 + 1.2)
            r = random.uniform(30, 50)
            d.ellipse([tx - r, ty - 2.2 * r, tx + r, ty + 6], fill=(98, 150, 104))
        d.polygon([(0, 860)] + [(x, 800 - 50 * math.sin(x / 260 + 3)) for x in range(0, 1601, 40)] + [(1600, 1600), (0, 1600)], fill=(170, 210, 120))
        # main meadow
        img.paste(vgrad(S, 760, [(0, (156, 206, 104)), (1, (104, 170, 80))]), (0, 840))
        d = ImageDraw.Draw(img, "RGBA")
        d.polygon([(0, 840)] + [(x, 840 - 30 * math.sin(x / 300)) for x in range(0, 1601, 40)] + [(1600, 840)], fill=(156, 206, 104))
        # a small winding path
        pts_l, pts_r = [], []
        for i in range(21):
            s = i / 20
            y = 860 + s * 740
            x = 820 + 220 * math.sin(s * 3) * (1 - s * 0.4) - 80 * s
            w = 10 + 130 * s * s
            pts_l.append((x - w, y))
            pts_r.append((x + w, y))
        d.polygon(pts_l + pts_r[::-1], fill=(226, 208, 160))
        d.line(pts_l, fill=(190, 170, 120), width=5)
        d.line(pts_r, fill=(190, 170, 120), width=5)
        # far flower dots
        for _ in range(500):
            x, y = random.uniform(0, 1600), random.uniform(850, 1050)
            r = 3 + (y - 850) / 60
            d.ellipse([x - r, y - r, x + r, y + r], fill=random.choice(FLOWER) + (220,))
        # a wooden fence on the left
        for k in range(5):
            fx = 70 + k * 120
            fy = 940 + k * 14
            d.rectangle([fx, fy - 130, fx + 22, fy + 20], fill=(150, 110, 76), outline=INK, width=4)
        d.line([(70, 850), (580, 906)], fill=(150, 110, 76), width=16)
        d.line([(70, 900), (580, 956)], fill=(150, 110, 76), width=16)
        self.base = img
        # moving parts
        self.grass = []
        for _ in range(240):
            y = random.uniform(1000, 1640)
            self.grass.append((random.uniform(-20, 1620), y, random.uniform(60, 150) * (0.6 + (y - 1000) / 900), random.uniform(0, 6)))
        self.grass.sort(key=lambda g: g[1])
        self.flowers = []
        for _ in range(46):
            y = random.uniform(1040, 1580)
            self.flowers.append((random.uniform(40, 1560), y, random.uniform(14, 26) * (0.6 + (y - 1000) / 700), random.choice(FLOWER), random.uniform(0, 6)))
        self.flowers.sort(key=lambda f: f[1])
        self.clouds = [(random.uniform(0, 1), random.uniform(130, 420), random.uniform(0.7, 1.2)) for _ in range(4)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # clouds drifting
        for u, y, sc in self.clouds:
            x = ((u + t * 0.008 * sc) % 1.3) * 1600 * 1.0 - 250
            for ox, oy, r in [(-90, 20, 60), (0, 0, 85), (90, 15, 65), (40, 40, 60), (-40, 40, 55)]:
                rr = r * sc
                d.ellipse([x + ox * sc - rr, y + oy * sc - rr, x + ox * sc + rr, y + oy * sc + rr], fill=(255, 255, 255, 235))
        # swaying grass and flowers, back to front
        gi = fi = 0
        while gi < len(self.grass) or fi < len(self.flowers):
            if fi >= len(self.flowers) or (gi < len(self.grass) and self.grass[gi][1] < self.flowers[fi][1]):
                x, y, h, ph = self.grass[gi]
                gi += 1
                sw = (8 + h * 0.12) * math.sin(t * 1.2 + ph + x / 300)
                g = int(110 + (y - 1000) / 640 * -40)
                d.line([(x, y), (x + sw * 0.5, y - h * 0.5), (x + sw, y - h)], fill=(70, g + 50, 64), width=max(4, int(h / 22)))
            else:
                x, y, r, col, ph = self.flowers[fi]
                fi += 1
                h = r * 5
                sw = 0.5 * r * math.sin(t * 1.2 + ph + x / 300)
                tx, ty = x + sw, y - h
                d.line([(x, y), (tx, ty)], fill=(70, 130, 60), width=max(4, int(r / 4)))
                d.ellipse([x + sw * 0.4 - r * 0.9, y - h * 0.45 - r * 0.3, x + sw * 0.4, y - h * 0.45 + r * 0.3], fill=(90, 160, 70))
                for k in range(6):
                    a = k * math.pi / 3 + ph
                    px, py = tx + r * 0.8 * math.cos(a), ty + r * 0.8 * math.sin(a)
                    d.ellipse([px - r * 0.6, py - r * 0.6, px + r * 0.6, py + r * 0.6], fill=col, outline=INK if r > 20 else None)
                d.ellipse([tx - r * 0.45, ty - r * 0.45, tx + r * 0.45, ty + r * 0.45], fill=(250, 190, 60) if col != (250, 214, 80) else (190, 110, 40))
        # butterflies
        for i, (bx0, by0, col) in enumerate([(600, 760, (250, 170, 60)), (1050, 880, (150, 180, 250)), (300, 640, (250, 150, 190))]):
            bx = bx0 + 220 * math.sin(t * 0.25 + i * 2)
            by = by0 + 70 * math.sin(t * 0.6 + i) - 30 * math.cos(t * 1.1 + i)
            f = 0.3 + 0.7 * abs(math.sin(t * 5 + i))
            for s in (-1, 1):
                d.ellipse([bx + min(0, s * 50 * f), by - 40, bx + max(0, s * 50 * f), by + 4], fill=col, outline=INK, width=4)
                d.ellipse([bx + min(0, s * 36 * f), by - 4, bx + max(0, s * 36 * f), by + 30], fill=col, outline=INK, width=4)
            d.line([(bx, by - 34), (bx, by + 28)], fill=INK, width=6)
        # birds far away
        for i in range(3):
            x = (300 + i * 70 + t * 18) % 1800 - 100
            y = 330 + i * 30 + 8 * math.sin(t * 2 + i)
            w = 16 + 6 * math.sin(t * 6 + i)
            d.line([(x - 26, y - w * 0.5), (x, y), (x + 26, y - w * 0.5)], fill=(70, 80, 100), width=5)
        return img
