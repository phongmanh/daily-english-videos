"""Scene for: drift. A small rowing boat drifting across a calm lake at golden hour, with lily pads and floating leaves."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (38, 40, 52)
HORIZON = 720


class Drift:
    WORD = "drift"

    def __init__(self):
        random.seed(628)
        img = vgrad(S, S, [(0, (130, 160, 210)), (0.3, (244, 190, 160)), (0.45, (252, 214, 160)),
                           (0.451, (150, 190, 200)), (1, (70, 130, 150))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 416 * (1 - k / 10)
            d.ellipse([980 - rr, 620 - rr, 980 + rr, 620 + rr], fill=(255, 220, 150, 19))
        d.ellipse([900, 540, 1060, 700], fill=(255, 232, 170))
        # far hills and pines
        far = [(0, HORIZON)] + [(x, HORIZON - 110 - 60 * math.sin(x / 260 + 0.5) - 40 * math.sin(x / 90)) for x in range(0, 1601, 40)] + [(1600, HORIZON)]
        d.polygon(far, fill=(150, 140, 176))
        near = [(0, HORIZON)] + [(x, HORIZON - 40 - 30 * math.sin(x / 200 + 2)) for x in range(0, 1601, 40)] + [(1600, HORIZON)]
        d.polygon(near, fill=(104, 116, 150))
        for k in range(22):
            px = random.uniform(0, 1600)
            if 700 < px < 1250:
                continue
            ph = random.uniform(60, 130)
            d.polygon([(px - ph * 0.28, HORIZON - 30), (px, HORIZON - 30 - ph), (px + ph * 0.28, HORIZON - 30)], fill=(76, 96, 120))
        # reflections of hills
        d.polygon([(x, 2 * HORIZON - y) for x, y in far], fill=(150, 140, 176, 70))
        d.polygon([(x, 2 * HORIZON - y) for x, y in near], fill=(104, 116, 150, 110))
        d.rectangle([0, HORIZON - 3, 1600, HORIZON + 3], fill=(255, 236, 200, 150))
        # sun path on water
        for k in range(18):
            y = HORIZON + 20 + k * 30
            w = 60 + k * 10
            d.rounded_rectangle([980 - w, y, 980 + w, y + 8], 4, fill=(255, 228, 170, 110 - k * 5))
        # reeds and shore at bottom left
        d.polygon([(0, 1600), (0, 1330), (180, 1360), (360, 1460), (460, 1600)], fill=(90, 120, 80))
        for k in range(26):
            rx = random.uniform(0, 380)
            ry = random.uniform(1380, 1600)
            h = random.uniform(140, 300)
            d.line([(rx, ry), (rx + random.uniform(-20, 20), ry - h)], fill=(70, 100, 64), width=7)
            if k % 3 == 0:
                d.rounded_rectangle([rx - 10, ry - h - 10, rx + 10, ry - h + 60], 10, fill=(130, 84, 56))
        # lily pads
        self.pads = []
        for px, py, r in [(1200, 1300, 90), (1340, 1390, 70), (1080, 1440, 80), (1450, 1220, 60), (540, 1480, 70), (300, 1040, 50)]:
            d.ellipse([px - r, py - r * 0.42, px + r, py + r * 0.42], fill=(80, 150, 90), outline=INK, width=5)
            d.polygon([(px, py), (px + r, py - r * 0.1), (px + r, py + r * 0.15)], fill=(70, 130, 150))
            d.line([(px, py), (px - r * 0.7, py - r * 0.2)], fill=(60, 120, 70), width=4)
            self.pads.append((px, py, r))
        # lotus flowers on two pads
        for px, py in [(1210, 1280), (1080, 1420)]:
            for a in (-0.7, -0.35, 0, 0.35, 0.7):
                tx, ty = px + 50 * math.sin(a), py - 50 * math.cos(a)
                d.polygon([(px - 14, py), (tx - 16, ty + 10), (tx, ty - 12), (tx + 16, ty + 10), (px + 14, py)], fill=(250, 186, 200), outline=INK)
            d.ellipse([px - 14, py - 24, px + 14, py - 4], fill=(250, 210, 90))
        self.base = img
        self.ripples = [(random.uniform(0, 1600), random.uniform(HORIZON + 40, 1600), random.uniform(40, 120), random.uniform(0, 6)) for _ in range(46)]
        self.leaves = [(random.uniform(0, 1), random.uniform(HORIZON + 80, 1550), random.choice([(230, 150, 70), (210, 110, 70), (240, 190, 90)]), random.uniform(0, 6)) for _ in range(7)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # shimmering ripples
        for x, y, ln, ph in self.ripples:
            dx = 26 * math.sin(t * 0.6 + ph)
            a = int(70 + 50 * math.sin(t * 1.1 + ph))
            sc = 0.4 + (y - HORIZON) / 900
            d.line([(x + dx, y), (x + dx + ln * sc, y)], fill=(230, 245, 250, a), width=max(2, int(5 * sc)))
        # floating leaves
        for u, y, col, ph in self.leaves:
            x = ((u + t * 0.006) % 1.1) * 1600 - 80
            rot = 0.4 * math.sin(t * 0.5 + ph)
            ca, sa = math.cos(rot), math.sin(rot)
            pts = [(x + 28 * ca * c - 12 * sa * s, y + 28 * sa * c * 0.4 + 12 * ca * s * 0.6) for c, s in [(-1, 0), (0, -1), (1, 0), (0, 1)]]
            d.polygon(pts, fill=col, outline=INK)
        # the drifting boat
        bx = 700 + 160 * math.sin(t * 0.04 - 0.8)
        by = 1080 + 10 * math.sin(t * 1.2)
        tilt = 4 * math.sin(t * 0.9)
        # ripple rings around the boat
        for k in range(3):
            p = (t * 0.25 + k / 3) % 1.0
            rw, rh = 260 + 200 * p, 50 + 40 * p
            d.ellipse([bx - rw, by + 40 - rh, bx + rw, by + 40 + rh], outline=(240, 250, 255, int(150 * (1 - p))), width=5)
        # reflection
        d.polygon([(bx - 240, by + 50), (bx + 240, by + 50), (bx + 180, by + 120), (bx - 180, by + 120)], fill=(60, 50, 60, 70))
        hull = [(bx - 260, by - 40 - tilt), (bx + 260, by - 40 + tilt), (bx + 200, by + 50 + tilt), (bx - 200, by + 50 - tilt)]
        d.polygon(hull, fill=(176, 96, 64), outline=INK)
        d.line(hull + [hull[0]], fill=INK, width=8)
        d.line([(bx - 240, by - 10 - tilt), (bx + 240, by - 10 + tilt)], fill=(236, 220, 190), width=12)
        d.polygon([(bx - 250, by - 46 - tilt), (bx + 250, by - 46 + tilt), (bx + 230, by - 30 + tilt), (bx - 230, by - 30 - tilt)], fill=(120, 66, 46))
        # oars resting
        d.line([(bx - 120, by - 40), (bx - 340, by + 70)], fill=(140, 100, 70), width=12)
        d.ellipse([bx - 380, by + 50, bx - 300, by + 90], fill=(140, 100, 70), outline=INK, width=4)
        d.line([(bx + 120, by - 40), (bx + 340, by + 70)], fill=(140, 100, 70), width=12)
        d.ellipse([bx + 300, by + 50, bx + 380, by + 90], fill=(140, 100, 70), outline=INK, width=4)
        # straw hat and a basket left in the boat
        d.ellipse([bx - 150, by - 80 - tilt, bx - 10, by - 40 - tilt], fill=(236, 200, 120), outline=INK, width=5)
        d.ellipse([bx - 115, by - 120 - tilt, bx - 45, by - 60 - tilt], fill=(236, 200, 120), outline=INK, width=5)
        d.line([(bx - 112, by - 80 - tilt), (bx - 48, by - 80 - tilt)], fill=(210, 80, 80), width=8)
        d.rounded_rectangle([bx + 40, by - 100 + tilt, bx + 150, by - 40 + tilt], 12, fill=(196, 140, 80), outline=INK, width=5)
        d.arc([bx + 50, by - 150 + tilt, bx + 140, by - 60 + tilt], 180, 360, fill=INK, width=7)
        # a dragonfly
        fx = 1160 + 160 * math.sin(t * 0.3)
        fy = 900 + 50 * math.sin(t * 0.8)
        d.line([(fx - 50, fy), (fx + 20, fy)], fill=(50, 110, 160), width=9)
        w = 0.5 + 0.5 * abs(math.sin(t * 9))
        for s in (-1, 1):
            d.ellipse([fx - 30, fy + s * 8 - (2 + 34 * w) * (s < 0), fx + 10, fy + s * 8 + (2 + 34 * w) * (s > 0)], fill=(220, 240, 255, 160), outline=INK, width=2)
        d.ellipse([fx + 10, fy - 9, fx + 28, fy + 9], fill=(50, 110, 160))
        return img
