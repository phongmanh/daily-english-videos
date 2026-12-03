"""Scene for: fluffy. Big fluffy clouds over green hills, a fluffy sheep grazing and a kite bobbing in the wind."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (40, 44, 60)


def puff(d, x, y, sc, parts, shade=True):
    """A cloud made of overlapping circles, with a soft shadow underneath."""
    if shade:
        for ox, oy, r in parts:
            rr = r * sc
            d.ellipse([x + ox * sc - rr, y + (oy + 16) * sc - rr, x + ox * sc + rr, y + (oy + 16) * sc + rr], fill=(196, 214, 238))
    for ox, oy, r in parts:
        rr = r * sc
        d.ellipse([x + ox * sc - rr, y + oy * sc - rr, x + ox * sc + rr, y + oy * sc + rr], fill=(255, 255, 255))
    for ox, oy, r in parts[:3]:
        rr = r * sc * 0.45
        d.ellipse([x + (ox - r * 0.3) * sc - rr, y + (oy - r * 0.35) * sc - rr, x + (ox - r * 0.3) * sc + rr, y + (oy - r * 0.35) * sc + rr], fill=(255, 255, 255))


class Fluffy:
    WORD = "fluffy"

    def __init__(self):
        random.seed(519)
        img = vgrad(S, S, [(0, (110, 170, 232)), (0.6, (198, 226, 248)), (1, (198, 226, 248))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 320 * (1 - k / 10)
            d.ellipse([260 - rr, 240 - rr, 260 + rr, 240 + rr], fill=(255, 250, 214, 19))
        d.ellipse([190, 170, 330, 310], fill=(255, 246, 200))
        # hills
        d.polygon([(0, 1000)] + [(x, 930 - 90 * math.sin(x / 420 + 0.4)) for x in range(0, 1601, 40)] + [(1600, 1600), (0, 1600)], fill=(150, 204, 130))
        d.polygon([(0, 1150)] + [(x, 1080 - 60 * math.sin(x / 300 + 2.2)) for x in range(0, 1601, 40)] + [(1600, 1600), (0, 1600)], fill=(118, 184, 104))
        d.polygon([(0, 1600), (0, 1300)] + [(x, 1290 - 40 * math.sin(x / 500 + 1)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(96, 166, 92))
        # tiny far sheep
        for _ in range(6):
            x = random.uniform(100, 1500)
            y = 930 - 90 * math.sin(x / 420 + 0.4) + random.uniform(30, 120)
            d.ellipse([x - 22, y - 14, x + 22, y + 14], fill=(250, 250, 246))
            d.ellipse([x + 14, y - 12, x + 30, y + 4], fill=(70, 66, 70))
        # little flowers
        for _ in range(140):
            x, y = random.uniform(0, 1600), random.uniform(1180, 1600)
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=random.choice([(255, 255, 255), (255, 224, 110), (250, 170, 190)]))
        # a tree on the right
        d.polygon([(1340, 1180), (1390, 1180), (1380, 900), (1350, 900)], fill=(120, 86, 60), outline=INK)
        for ox, oy, r in [(0, -60, 110), (-80, 0, 90), (80, 0, 90), (0, 30, 100)]:
            d.ellipse([1365 + ox - r, 880 + oy - r, 1365 + ox + r, 880 + oy + r], fill=(80, 150, 84), outline=INK, width=5)
        for ox, oy, r in [(0, -60, 104), (-80, 0, 84), (80, 0, 84), (0, 30, 94)]:
            d.ellipse([1365 + ox - r, 880 + oy - r, 1365 + ox + r, 880 + oy + r], fill=(80, 150, 84))
        d.ellipse([1180, 1160, 1540, 1220], fill=(80, 140, 80, 120))
        self.base = img
        self.clouds = [
            (1180, 250, 0.95, [(-100, 10, 70), (0, -20, 95), (100, 10, 80), (0, 30, 70)]),
            (560, 400, 1.45, [(-140, 30, 90), (-50, -10, 120), (70, -40, 140), (180, 20, 100), (40, 50, 110), (-80, 60, 80)]),
            (180, 640, 0.85, [(-120, 20, 80), (-20, -30, 110), (100, 0, 100), (20, 40, 90)]),
        ]
        self.wool = [(random.uniform(-150, 150), random.uniform(-80, 70), random.uniform(40, 62)) for _ in range(26)]
        self.grass = [(random.uniform(0, 1600), random.uniform(1300, 1600), random.uniform(26, 50), random.uniform(0, 6)) for _ in range(80)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        for i, (x0, y, sc, parts) in enumerate(self.clouds):
            x = x0 + 70 * math.sin(t * 0.08 + i * 2)
            puff(d, x, y + 10 * math.sin(t * 0.4 + i), sc, parts)
        # kite on a string from the bottom left
        kx = 1090 + 50 * math.sin(t * 0.7)
        ky = 640 + 40 * math.sin(t * 1.1)
        ang = 0.25 * math.sin(t * 0.9)
        pts = []
        for a, r in [(0, 90), (math.pi / 2, 60), (math.pi, 140), (3 * math.pi / 2, 60)]:
            pts.append((kx + r * math.sin(a + ang), ky - r * math.cos(a + ang)))
        sx, sy = 1180, 1600
        mx, my = (kx + sx) / 2 - 80, (ky + sy) / 2 + 60
        line = [((1 - s) ** 2 * kx + 2 * (1 - s) * s * mx + s * s * sx, (1 - s) ** 2 * ky + 2 * (1 - s) * s * my + s * s * sy) for s in [i / 20 for i in range(21)]]
        d.line(line, fill=(80, 80, 90), width=3)
        d.polygon(pts, fill=(240, 96, 90), outline=INK)
        d.polygon([pts[0], pts[1], (kx, ky)], fill=(250, 200, 80))
        d.polygon([pts[2], pts[3], (kx, ky)], fill=(250, 200, 80))
        d.line(pts + [pts[0]], fill=INK, width=6)
        tail = [(pts[2][0] + i * 18 + 16 * math.sin(t * 3 + i), pts[2][1] + i * 30) for i in range(8)]
        d.line(tail, fill=INK, width=4)
        for i in (2, 4, 6):
            bx, by = tail[i]
            d.polygon([(bx - 16, by - 10), (bx + 16, by + 10), (bx + 16, by - 10), (bx - 16, by + 10)], fill=(90, 150, 230))
        # grass tufts
        for x, y, h, ph in self.grass:
            sw = 8 * math.sin(t * 1.5 + ph)
            d.line([(x, y), (x + sw, y - h)], fill=(70, 140, 70), width=6)
        # the fluffy sheep, grazing, head bobbing
        cx, cy, Z = 760, 1180, 1.4
        b = 1 + 0.015 * math.sin(t * 1.5)
        d.ellipse([cx - 200 * Z, cy + 150 * Z, cx + 210 * Z, cy + 200 * Z], fill=(70, 130, 70, 120))
        for lx in (-100, -40, 60, 120):
            d.rounded_rectangle([cx + (lx - 16) * Z, cy + 40 * Z, cx + (lx + 16) * Z, cy + 175 * Z], 14, fill=(60, 56, 64), outline=INK, width=5)
        for ox, oy, r in self.wool:
            rr = (r + 7) * b * Z
            d.ellipse([cx + ox * b * Z - rr, cy + oy * b * Z - rr, cx + ox * b * Z + rr, cy + oy * b * Z + rr], fill=INK)
        for ox, oy, r in self.wool:
            rr = r * b * Z
            d.ellipse([cx + ox * b * Z - rr, cy + oy * b * Z - rr, cx + ox * b * Z + rr, cy + oy * b * Z + rr], fill=(250, 248, 240))
        for ox, oy, r in self.wool[:12]:
            rr = r * 0.4 * Z
            px, py = cx + (ox - r * 0.3) * b * Z, cy + (oy - r * 0.3) * b * Z
            d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(255, 255, 255))
        # head lowered to the grass (no face)
        dip = 18 * (0.5 + 0.5 * math.sin(t * 0.8))
        hx, hy = cx - 210 * Z, cy + 60 * Z + dip
        d.polygon([(cx - 150 * Z, cy - 30 * Z), (hx + 30 * Z, hy - 50 * Z), (hx + 50 * Z, hy + 30 * Z), (cx - 130 * Z, cy + 40 * Z)], fill=(60, 56, 64))
        d.ellipse([hx - 55 * Z, hy - 50 * Z, hx + 55 * Z, hy + 75 * Z], fill=(60, 56, 64), outline=INK, width=6)
        d.ellipse([hx + 25 * Z, hy - 52 * Z, hx + 105 * Z, hy - 18 * Z], fill=(80, 74, 84), outline=INK, width=5)
        d.ellipse([hx - 105 * Z, hy - 52 * Z, hx - 25 * Z, hy - 18 * Z], fill=(80, 74, 84), outline=INK, width=5)
        for ox, oy, r in [(-30, -50, 30), (10, -60, 34), (40, -42, 26), (-10, -30, 26)]:
            d.ellipse([hx + (ox - r) * Z, hy + (oy - r) * Z, hx + (ox + r) * Z, hy + (oy + r) * Z], fill=INK)
        for ox, oy, r in [(-30, -50, 26), (10, -60, 30), (40, -42, 22), (-10, -30, 22)]:
            d.ellipse([hx + (ox - r) * Z, hy + (oy - r) * Z, hx + (ox + r) * Z, hy + (oy + r) * Z], fill=(250, 248, 240))
        # grass in front of the mouth
        for k in range(5):
            gx = hx - 40 * Z + k * 20 * Z
            d.line([(gx, hy + 110 * Z), (gx + 8 * math.sin(t * 1.5 + k), hy + 50 * Z)], fill=(70, 140, 70), width=7)
        # tail wiggle
        tx = cx + 205 * Z + 6 * math.sin(t * 4)
        d.ellipse([tx - 36 * Z, cy - 50 * Z, tx + 30 * Z, cy + 10 * Z], fill=INK)
        d.ellipse([tx - 30 * Z, cy - 44 * Z, tx + 24 * Z, cy + 4 * Z], fill=(250, 248, 240))
        return img
