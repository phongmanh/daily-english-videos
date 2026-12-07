"""Scene for: vivid. Hot air balloons in vivid colors rising slowly over a tulip farm, with small birds flying past."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (50, 36, 50)
ROWS = [(236, 52, 70), (252, 196, 40), (240, 110, 170), (250, 130, 40), (140, 80, 200), (236, 52, 70)]


def balloon(d, x, y, r, cols):
    """A hot air balloon: striped envelope, ropes and a basket."""
    top = y - r * 1.05
    # envelope outline then stripes (vertical gores clipped to an egg shape)
    pts = []
    for i in range(41):
        a = math.pi * 2 * i / 40
        sx = math.sin(a)
        cy = -math.cos(a)
        k = 1.0 if cy < 0.2 else 1.0 - (cy - 0.2) * 0.55
        pts.append((x + r * sx * k, y + r * 1.05 * cy))
    d.polygon(pts, fill=cols[0], outline=INK)
    n = len(cols)
    for g in range(1, 8, 2):
        left, right = [], []
        for i in range(21):
            cy = -1 + i / 10
            k = math.sqrt(max(0.0, 1 - cy * cy)) * (1.0 if cy < 0.2 else 1.0 - (cy - 0.2) * 0.55)
            left.append((x + r * k * math.sin(-math.pi / 2 + math.pi * g / 8), y + r * 1.05 * cy))
            right.append((x + r * k * math.sin(-math.pi / 2 + math.pi * (g + 1) / 8), y + r * 1.05 * cy))
        d.polygon(left + right[::-1], fill=cols[1] if g in (1, 5) else cols[3])
    d.line(pts + [pts[0]], fill=INK, width=max(3, int(r * 0.04)))
    # light highlight
    d.ellipse([x - r * 0.62, top + r * 0.3, x - r * 0.3, top + r * 0.85], fill=(255, 255, 255, 70))
    # band at the bottom of the envelope
    by = y + r * 0.82
    bw = r * 0.48
    d.rectangle([x - bw, by - r * 0.06, x + bw, by + r * 0.06], fill=cols[-1], outline=INK, width=max(2, int(r * 0.03)))
    # ropes and basket
    ky = y + r * 1.45
    kw = r * 0.22
    for sx in (-1, 1):
        d.line([(x + sx * bw * 0.9, by + r * 0.06), (x + sx * kw, ky)], fill=INK, width=max(2, int(r * 0.025)))
    d.rounded_rectangle([x - kw, ky, x + kw, ky + r * 0.28], max(2, int(r * 0.05)), fill=(176, 116, 64), outline=INK, width=max(2, int(r * 0.03)))
    d.line([(x - kw, ky + r * 0.1), (x + kw, ky + r * 0.1)], fill=(130, 80, 44), width=max(2, int(r * 0.025)))


class Vivid:
    WORD = "vivid"

    def __init__(self):
        random.seed(2718)
        img = vgrad(S, S, [(0, (120, 190, 240)), (0.55, (200, 232, 250)), (1, (200, 232, 250))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 300 * (1 - k / 10)
            d.ellipse([1320 - rr, 220 - rr, 1320 + rr, 220 + rr], fill=(255, 250, 220, 18))
        d.ellipse([1260, 160, 1380, 280], fill=(255, 248, 210))
        # soft clouds
        for cx, cy, sc in [(260, 240, 1.0), (980, 150, 0.8), (620, 520, 0.7)]:
            for ox, oy, r in [(-70, 10, 50), (0, -20, 70), (70, 10, 55), (0, 20, 50)]:
                d.ellipse([cx + (ox - r) * sc, cy + (oy - r) * sc, cx + (ox + r) * sc, cy + (oy + r) * sc], fill=(255, 255, 255, 210))
        # far hills
        d.polygon([(0, 1000)] + [(x, 930 - 70 * math.sin(x / 300 + 1)) for x in range(0, 1601, 40)] + [(1600, 1600), (0, 1600)], fill=(160, 200, 150))
        d.polygon([(0, 1600), (0, 1040)] + [(x, 1030 - 30 * math.sin(x / 400 + 2)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(110, 170, 100))
        # a little red barn and windmill on the far hill
        d.rectangle([1180, 880, 1300, 960], fill=(200, 70, 60), outline=INK, width=5)
        d.polygon([(1166, 884), (1240, 830), (1314, 884)], fill=(130, 60, 56), outline=INK)
        d.rectangle([1226, 910, 1256, 960], fill=(250, 236, 210), outline=INK, width=4)
        d.polygon([(320, 960), (360, 960), (350, 820), (330, 820)], fill=(246, 240, 230), outline=INK)
        self.mill = (340, 820)
        # tulip rows in perspective, converging to a point on the horizon
        vx, vy = 800, 1000
        nrows = 12
        for i in range(nrows):
            x0 = -900 + i * (3400 / nrows)
            x1 = -900 + (i + 1) * (3400 / nrows)
            col = ROWS[i % len(ROWS)] if i % 2 == 0 else (96, 160, 80)
            d.polygon([(vx + (x0 - vx) * 0.02, 1040), (vx + (x1 - vx) * 0.02, 1040), (x1, 1600), (x0, 1600)], fill=col)
        # tulip heads on the near rows
        self.tulips = []
        for i in range(0, nrows, 2):
            col = ROWS[i % len(ROWS)]
            for _ in range(26):
                p = random.uniform(0.15, 1.0)
                y = 1040 + p * p * 560
                u = random.uniform(0, 1)
                x0 = -900 + i * (3400 / nrows)
                x1 = -900 + (i + 1) * (3400 / nrows)
                xa = vx + (x0 - vx) * (0.02 + 0.98 * p * p)
                xb = vx + (x1 - vx) * (0.02 + 0.98 * p * p)
                self.tulips.append((xa + (xb - xa) * u, y, 6 + 22 * p * p, col))
        self.tulips.sort(key=lambda q: q[1])
        for x, y, r, col in self.tulips:
            d.line([(x, y), (x, y + r * 1.6)], fill=(60, 120, 60), width=max(2, int(r * 0.25)))
            dark = tuple(max(0, c - 50) for c in col)
            d.polygon([(x - r, y - r * 0.2), (x - r * 0.5, y - r * 1.2), (x, y - r * 0.5), (x + r * 0.5, y - r * 1.2), (x + r, y - r * 0.2), (x + r * 0.6, y + r * 0.6), (x - r * 0.6, y + r * 0.6)], fill=col, outline=dark)
        self.base = img
        self.balloons = [
            (800, 520, 210, [(236, 52, 70), (252, 206, 50), (236, 52, 70), (40, 110, 200)], 0.0),
            (330, 380, 120, [(40, 160, 200), (252, 240, 120), (40, 160, 200), (240, 110, 170)], 1.7),
            (1290, 470, 140, [(250, 130, 40), (140, 80, 200), (250, 130, 40), (252, 206, 50)], 3.1),
            (560, 160, 70, [(240, 110, 170), (255, 255, 255), (240, 110, 170), (40, 110, 200)], 4.4),
            (1060, 120, 56, [(90, 190, 110), (252, 206, 50), (90, 190, 110), (236, 52, 70)], 5.2),
        ]
        self.birds = [(random.uniform(0, 1), random.uniform(560, 760), random.uniform(0, 6)) for _ in range(5)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # windmill blades turning slowly
        mx, my = self.mill
        for k in range(4):
            a = t * 0.6 + k * math.pi / 2
            ex, ey = mx + 80 * math.cos(a), my + 80 * math.sin(a)
            px, py = -math.sin(a) * 12, math.cos(a) * 12
            d.polygon([(mx, my), (ex, ey), (ex + px, ey + py), (mx + px * 0.3, my + py * 0.3)], fill=(250, 246, 236), outline=INK)
        d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=INK)
        # balloons rising and swaying, smallest (farthest) first
        for x, y, r, cols, ph in sorted(self.balloons, key=lambda b: b[2]):
            bx = x + 26 * math.sin(t * 0.25 + ph)
            byy = y + 22 * math.sin(t * 0.35 + ph)
            balloon(d, bx, byy, r, cols)
            # burner flame flickering in the big one
            if r > 200:
                fy = byy + r * 0.95
                fl = 0.6 + 0.4 * abs(math.sin(t * 5))
                d.polygon([(bx - 14, fy + 24), (bx, fy - 30 * fl), (bx + 14, fy + 24)], fill=(255, 180, 60, 220))
                d.polygon([(bx - 6, fy + 24), (bx, fy - 12 * fl), (bx + 6, fy + 24)], fill=(255, 240, 160))
        # small birds gliding across
        for u, y, ph in self.birds:
            p = (u + t * 0.02) % 1.0
            x = -100 + p * 1800
            yy = y + 20 * math.sin(t * 0.6 + ph)
            fl = 14 * math.sin(t * 5 + ph)
            d.line([(x - 26, yy - fl), (x, yy), (x + 26, yy - fl)], fill=INK, width=5)
        return img
