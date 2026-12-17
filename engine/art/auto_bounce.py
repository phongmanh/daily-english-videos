"""Scene for: bounce. A sunny garden where a red ball and a little bunny bounce up and down on the grass, with flowers nodding, a butterfly fluttering and small clouds drifting by."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (54, 60, 50)
GROUND_Y = 1200


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def hop(t, period, ph):
    """Height of a bounce (0 on the ground, 1 at the top) and how squashed it is."""
    p = ((t + ph) / period) % 1.0
    h = 4 * p * (1 - p)
    squash = max(0.0, 1 - abs(p - 0.0) * 12) + max(0.0, 1 - abs(p - 1.0) * 12)
    return h, squash


class Bounce:
    WORD = "bounce"

    def __init__(self):
        random.seed(4848)
        img = vgrad(S, S, [(0, (150, 206, 240)), (0.65, (226, 244, 240)), (1, (226, 244, 240))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 280 * (1 - k / 10)
            d.ellipse([1300 - rr, 240 - rr, 1300 + rr, 240 + rr], fill=(255, 250, 210, 20))
        ell(d, 1300, 240, 80, 80, (255, 244, 180))
        # rolling hills
        d.polygon([(0, GROUND_Y)] + [(x, 900 - 80 * math.sin(x / 300 + 0.6)) for x in range(0, 1601, 40)] + [(1600, GROUND_Y)], fill=(170, 214, 140))
        d.polygon([(0, GROUND_Y)] + [(x, 1020 - 50 * math.sin(x / 220 + 2.5)) for x in range(0, 1601, 40)] + [(1600, GROUND_Y)], fill=(146, 198, 118))
        # a small tree and a fence on the hills
        d.rectangle([1210, 760, 1236, 900], fill=(120, 84, 56), outline=INK)
        for ox, oy, r in [(-50, -20, 60), (40, -30, 64), (0, -80, 70)]:
            ell(d, 1223 + ox, 760 + oy, r, r, (110, 170, 90), (70, 120, 60), 3)
        for x in range(60, 700, 70):
            y = 1010 - 50 * math.sin(x / 220 + 2.5)
            d.rectangle([x, y - 70, x + 16, y], fill=(250, 244, 230), outline=INK, width=3)
        d.line([(60, 960), (700, 960)], fill=(250, 244, 230), width=10)
        # lawn
        d.polygon([(0, 1600), (0, GROUND_Y)] + [(x, GROUND_Y - 8 * math.sin(x / 140)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(124, 184, 96))
        for _ in range(260):
            x, y = random.uniform(0, 1600), random.uniform(GROUND_Y + 10, 1600)
            d.line([(x, y), (x + random.uniform(-5, 5), y - random.uniform(12, 26))], fill=(96, 158, 74), width=4)
        # path of stepping stones
        for k in range(6):
            x, y = 1000 + k * 60 - k * k * 6, 1560 - k * 70
            ell(d, x, y, 70 - k * 6, 24 - k * 2, (220, 214, 200), INK, 3)
        self.base = img
        self.flowers = [(x, random.uniform(GROUND_Y + 40, 1560), random.choice([(250, 120, 140), (250, 200, 60), (180, 140, 230), (255, 255, 255)]), random.uniform(0, 6))
                        for x in (120, 260, 420, 1180, 1340, 1480, 90, 1540)]
        self.clouds = [(300, 220, 1.0), (800, 160, 0.8), (1500, 400, 0.6)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # clouds drifting
        for cx, cy, sc in self.clouds:
            x = (cx + t * 10) % 1900 - 150
            for ox, oy, r in [(-80, 10, 50), (0, -20, 74), (80, 10, 56), (0, 22, 52)]:
                d.ellipse([x + (ox - r) * sc, cy + (oy - r) * sc, x + (ox + r) * sc, cy + (oy + r) * sc], fill=(255, 255, 255, 230))
        # the red ball bouncing
        h, sq = hop(t, 1.4, 0.0)
        bx = 1000
        r = 110
        by = GROUND_Y + 160 - r - h * 420
        sh = 1 - 0.4 * h
        ell(d, bx, GROUND_Y + 170, 120 * sh, 22 * sh, (60, 110, 50, 90))
        rx, ry = r * (1 + 0.18 * sq), r * (1 - 0.18 * sq)
        by += 0.18 * sq * r
        ell(d, bx, by, rx, ry, (230, 70, 64), INK, 6)
        d.chord([bx - rx, by - ry, bx + rx, by + ry], 200, 340, fill=(250, 230, 120), outline=INK, width=5)
        d.chord([bx - rx * 0.96, by - ry * 0.3, bx + rx * 0.96, by + ry * 0.3], 0, 180, fill=(250, 250, 246))
        d.ellipse([bx - rx, by - ry, bx + rx, by + ry], outline=INK, width=6)
        ell(d, bx - rx * 0.4, by - ry * 0.45, rx * 0.2, ry * 0.12, (255, 255, 255, 170))
        # the bunny hopping (side view, simple dot eye)
        h2, sq2 = hop(t, 1.1, 0.5)
        ux = 520 + 40 * math.sin(t * 0.3)
        uy = GROUND_Y + 150 - h2 * 260 + 14 * sq2
        st = 1 + 0.12 * h2  # stretches a bit in the air
        ell(d, ux, GROUND_Y + 170, 130 * (1 - 0.3 * h2), 20, (60, 110, 50, 90))
        # back foot
        ell(d, ux - 70, uy + 20, 60, 22, (246, 242, 236), INK, 5)
        # body
        ell(d, ux - 30, uy - 60 * st, 110, 90 * st, (246, 242, 236), INK, 6)
        ell(d, ux - 150, uy - 80 * st, 30, 30, (255, 255, 255), INK, 5)
        # head and ears
        hx, hy = ux + 70, uy - 150 * st
        ear_a = 0.25 + 0.25 * h2
        for k, off in enumerate((-12, 18)):
            a = -math.pi / 2 - ear_a + k * 0.25
            ex, ey = hx + off + 120 * math.cos(a), hy - 20 + 120 * math.sin(a)
            d.polygon([(hx + off - 20, hy - 30), (ex - 24, ey), (ex + 24, ey), (hx + off + 20, hy - 30)], fill=(246, 242, 236))
            ell(d, (hx + off + ex) / 2, (hy - 30 + ey) / 2, 26, 64, (246, 242, 236), INK, 5)
            ell(d, (hx + off + ex) / 2, (hy - 30 + ey) / 2, 12, 46, (246, 190, 200))
        ell(d, hx, hy, 70, 60, (246, 242, 236), INK, 6)
        ell(d, hx + 30, hy - 12, 9, 10, INK)
        ell(d, hx + 66, hy + 6, 10, 8, (240, 150, 160))
        ell(d, hx + 26, hy + 24, 16, 10, (250, 200, 200, 160))
        # front paw
        ell(d, ux + 40, uy + 6, 30, 18, (246, 242, 236), INK, 5)
        # flowers nodding
        for x, y, col, ph in self.flowers:
            sw = 8 * math.sin(t * 1.1 + ph)
            d.line([(x, y), (x + sw, y - 70)], fill=(70, 130, 60), width=6)
            for k in range(6):
                a = k * math.pi / 3
                ell(d, x + sw + 18 * math.cos(a), y - 70 + 18 * math.sin(a), 13, 13, col, INK, 2)
            ell(d, x + sw, y - 70, 10, 10, (250, 210, 70))
        # a butterfly fluttering around
        fx = 800 + 360 * math.sin(t * 0.25)
        fy = 620 + 120 * math.sin(t * 0.5)
        flap = abs(math.sin(t * 6))
        for sgn in (-1, 1):
            d.ellipse([fx + sgn * 6 - (80 * flap if sgn < 0 else 0), fy - 80, fx + sgn * 6 + (80 * flap if sgn > 0 else 0), fy], fill=(250, 170, 60), outline=INK, width=3)
            d.ellipse([fx + sgn * 6 - (60 * flap if sgn < 0 else 0), fy - 6, fx + sgn * 6 + (60 * flap if sgn > 0 else 0), fy + 50], fill=(250, 210, 90), outline=INK, width=3)
        d.line([(fx, fy - 60), (fx, fy + 40)], fill=INK, width=6)
        return img
