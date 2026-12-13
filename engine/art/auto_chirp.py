"""Scene for: chirp. Three little round birds on a blossoming branch in spring, hopping and opening their beaks to chirp, with tiny music notes floating up, falling petals and a soft sunny sky."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (56, 50, 48)
BARK = (122, 84, 58)
PINK = [(250, 190, 206), (246, 168, 190), (252, 214, 222)]


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def branch_y(x):
    """Height of the main branch at x (it rises gently from left to right)."""
    return 1080 - 0.1 * (x - 200) - 30 * math.sin(x / 260)


def blossom(d, x, y, r, col):
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2
        ell(d, x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a), r * 0.5, r * 0.5, col, (214, 120, 150), 2)
    ell(d, x, y, r * 0.28, r * 0.28, (250, 210, 90))


def note(d, x, y, sc, col):
    """A small music note."""
    ell(d, x, y, 16 * sc, 12 * sc, col)
    d.line([(x + 14 * sc, y), (x + 14 * sc, y - 54 * sc)], fill=col, width=max(2, int(6 * sc)))
    d.line([(x + 14 * sc, y - 54 * sc), (x + 34 * sc, y - 40 * sc)], fill=col, width=max(2, int(6 * sc)))


BIRDS = [
    # x on the branch, body color, belly color, size, phase
    (440, (240, 150, 70), (252, 222, 170), 1.4, 0.0),
    (820, (90, 150, 210), (220, 236, 250), 1.55, 2.1),
    (1180, (240, 196, 70), (252, 240, 196), 1.35, 4.0),
]


class Chirp:
    WORD = "chirp"

    def __init__(self):
        random.seed(5150)
        img = vgrad(S, S, [(0, (170, 214, 240)), (0.6, (226, 240, 236)), (1, (236, 244, 220))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 320 * (1 - k / 10)
            d.ellipse([1260 - rr, 300 - rr, 1260 + rr, 300 + rr], fill=(255, 248, 210, 20))
        ell(d, 1260, 300, 80, 80, (255, 248, 210))
        for cx, cy, sc in [(380, 260, 1.0), (900, 180, 0.7), (640, 520, 0.6)]:
            for ox, oy, r in [(-80, 10, 50), (0, -20, 74), (80, 10, 56), (0, 22, 52)]:
                d.ellipse([cx + (ox - r) * sc, cy + (oy - r) * sc, cx + (ox + r) * sc, cy + (oy + r) * sc], fill=(255, 255, 255, 210))
        # soft green hills far below
        d.polygon([(0, 1600), (0, 1280)] + [(x, 1280 - 60 * math.sin(x / 300 + 1)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(176, 210, 150))
        d.polygon([(0, 1600), (0, 1420)] + [(x, 1420 - 40 * math.sin(x / 220 + 3)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(150, 192, 126))
        for _ in range(50):
            x, y = random.uniform(0, 1600), random.uniform(1440, 1590)
            ell(d, x, y, 6, 6, random.choice([(255, 255, 255), (250, 220, 90), (246, 168, 190)]))
        # the main branch, coming in from the left edge
        pts = [(x, branch_y(x)) for x in range(-40, 1500, 20)]
        for k in range(len(pts) - 1):
            w = 54 - 34 * k / len(pts)
            d.line([pts[k], pts[k + 1]], fill=INK, width=int(w + 8))
        for k in range(len(pts) - 1):
            w = 54 - 34 * k / len(pts)
            d.line([pts[k], pts[k + 1]], fill=BARK, width=int(w))
        # twigs
        self.twigs = []
        for x0, ang, L in [(230, -2.3, 200), (1420, -1.0, 170), (620, 1.2, 150), (1000, 1.4, 130), (1340, 0.7, 120)]:
            y0 = branch_y(x0)
            x1, y1 = x0 + L * math.cos(ang), y0 + L * math.sin(ang)
            d.line([(x0, y0), (x1, y1)], fill=INK, width=18)
            d.line([(x0, y0), (x1, y1)], fill=BARK, width=12)
            self.twigs.append((x1, y1))
        # blossoms and leaves along the branch and twigs
        for _ in range(48):
            if random.random() < 0.5:
                x = random.uniform(80, 1460)
                y = branch_y(x) + random.uniform(-40, 30)
            else:
                tx, ty = random.choice(self.twigs)
                x, y = tx + random.uniform(-60, 60), ty + random.uniform(-60, 60)
            if any(abs(x - bx) < 160 for bx, *_ in BIRDS) and y < branch_y(x) - 10:
                continue
            if random.random() < 0.3:
                a = random.uniform(0, 6.3)
                d.polygon([(x, y), (x + 40 * math.cos(a) - 14 * math.sin(a), y + 40 * math.sin(a) + 14 * math.cos(a)),
                           (x + 60 * math.cos(a), y + 60 * math.sin(a)), (x + 40 * math.cos(a) + 14 * math.sin(a), y + 40 * math.sin(a) - 14 * math.cos(a))],
                          fill=(120, 180, 96), outline=(70, 124, 60))
            else:
                blossom(d, x, y, random.uniform(24, 36), random.choice(PINK))
        self.base = img
        self.petals = [(random.uniform(0, 1600), random.uniform(0, 1), random.uniform(0, 6.3), random.uniform(0.03, 0.06), random.choice(PINK)) for _ in range(18)]

    def bird(self, d, x, col, belly, sc, ph, t):
        hop = max(0.0, math.sin(t * 1.6 + ph)) ** 2 * 26 * sc
        y = branch_y(x) - 26 - 70 * sc - hop
        sing = math.sin(t * 2.4 + ph * 1.7) > 0.2
        tilt = -6 * sc if sing else 0
        # tail
        d.polygon([(x - 70 * sc, y + 10 * sc), (x - 150 * sc, y - 30 * sc), (x - 140 * sc, y + 20 * sc)], fill=col, outline=INK)
        # feet
        fy = branch_y(x) - 24
        for fx in (x - 18 * sc, x + 18 * sc):
            d.line([(fx, y + 60 * sc), (fx, fy - hop * 0.2)], fill=(200, 120, 60), width=5)
        # body and belly
        ell(d, x, y, 82 * sc, 74 * sc, col, INK, 5)
        ell(d, x + 18 * sc, y + 22 * sc, 52 * sc, 44 * sc, belly)
        # wing, flicking a little
        wf = 8 * math.sin(t * 3 + ph) * sc
        d.chord([x - 60 * sc, y - 20 * sc - wf, x + 30 * sc, y + 50 * sc], 160, 360, fill=tuple(int(c * 0.8) for c in col), outline=INK, width=4)
        # head with a beak that opens when it chirps
        hx, hy = x + 52 * sc, y - 56 * sc + tilt
        ell(d, hx, hy, 46 * sc, 44 * sc, col, INK, 5)
        ell(d, hx + 14 * sc, hy - 6 * sc, 7 * sc, 7 * sc, INK)
        ell(d, hx - 6 * sc, hy + 14 * sc, 10 * sc, 7 * sc, (250, 160, 150, 160))
        bx, by = hx + 42 * sc, hy + 4 * sc
        if sing:
            d.polygon([(bx, by - 10 * sc), (bx + 36 * sc, by - 22 * sc), (bx + 6 * sc, by)], fill=(250, 170, 60), outline=INK)
            d.polygon([(bx, by + 2 * sc), (bx + 32 * sc, by + 14 * sc), (bx + 4 * sc, by + 12 * sc)], fill=(240, 150, 50), outline=INK)
        else:
            d.polygon([(bx, by - 10 * sc), (bx + 34 * sc, by), (bx, by + 10 * sc)], fill=(250, 170, 60), outline=INK)
        return bx + 30 * sc, by - 30 * sc

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        for x, col, belly, sc, ph in BIRDS:
            mx, my = self.bird(d, x, col, belly, sc, ph, t)
            # music notes floating up from each bird
            for k in range(2):
                p = (t * 0.22 + k * 0.5 + ph / 6.3) % 1.0
                nx = mx + 30 + 40 * p + 14 * math.sin(t * 2 + k + ph)
                ny = my - 30 - p * 260
                a = int(230 * math.sin(p * math.pi))
                note(d, nx, ny, 0.8 + 0.3 * k, (90, 80, 120, a))
        # petals drifting down
        for x, p0, a0, sp, col in self.petals:
            p = (p0 + t * sp) % 1.0
            y = -40 + p * 1680
            xx = (x + 80 * math.sin(t * 0.9 + a0) + 160 * p) % 1600
            r = 14
            a = a0 + t
            d.ellipse([xx - r, y - r * 0.6, xx + r, y + r * 0.6], fill=col, outline=(214, 120, 150))
        return img
