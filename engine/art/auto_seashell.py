"""Scene for: seashell. A sunny beach with pretty seashells and a starfish on the wet sand, gentle waves sliding in and out, a little crab walking by and a sailboat far away."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (60, 64, 76)
SEA_Y = 600


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def scallop(d, x, y, r, col, a=0.0):
    """A fan-shaped scallop shell with ridges, opening upward and turned by a."""
    ca, sa = math.cos(a), math.sin(a)

    def P(px, py):
        return (x + px * ca - py * sa, y + px * sa + py * ca)

    pts = [P(0, r * 0.2)]
    for k in range(25):
        ang = math.pi + k * math.pi / 24
        bump = 1 + 0.05 * math.cos(k * math.pi)
        pts.append(P(r * bump * math.cos(ang), r * 0.95 * bump * math.sin(ang)))
    d.polygon(pts, fill=col, outline=INK)
    for k in range(1, 8):
        ang = math.pi + k * math.pi / 8
        d.line([P(0, r * 0.2), P(r * 0.92 * math.cos(ang), r * 0.88 * math.sin(ang))], fill=tuple(int(c * 0.82) for c in col), width=4)
    d.polygon([P(-r * 0.3, r * 0.2), P(r * 0.3, r * 0.2), P(r * 0.2, r * 0.42), P(-r * 0.2, r * 0.42)], fill=col, outline=INK)


def spiral(d, x, y, r, col):
    """A spiral sea snail shell, pointing up-right."""
    for k in range(5):
        rr = r * (1 - k * 0.18)
        cx, cy = x + k * r * 0.22, y - k * r * 0.2
        ell(d, cx, cy, rr, rr * 0.8, tuple(min(255, c + k * 10) for c in col), INK, 4)
    d.arc([x - r * 0.6, y - r * 0.4, x + r * 0.4, y + r * 0.5], 90, 270, fill=INK, width=4)
    ell(d, x - r * 0.4, y + r * 0.2, r * 0.3, r * 0.4, (250, 230, 220), INK, 3)


class Seashell:
    WORD = "seashell"

    def __init__(self):
        random.seed(2468)
        img = vgrad(S, S, [(0, (130, 200, 236)), (0.37, (214, 238, 246)), (1, (214, 238, 246))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 260 * (1 - k / 10)
            d.ellipse([1260 - rr, 200 - rr, 1260 + rr, 200 + rr], fill=(255, 250, 220, 20))
        ell(d, 1260, 200, 76, 76, (255, 248, 214))
        for cx, cy, sc in [(300, 180, 1.0), (760, 120, 0.7), (520, 330, 0.55)]:
            for ox, oy, r in [(-80, 10, 50), (0, -20, 74), (80, 10, 56), (0, 22, 52)]:
                d.ellipse([cx + (ox - r) * sc, cy + (oy - r) * sc, cx + (ox + r) * sc, cy + (oy + r) * sc], fill=(255, 255, 255, 230))
        # sea in bands
        sea = vgrad(S, 340, [(0, (40, 130, 180)), (0.5, (60, 170, 200)), (1, (110, 210, 210))])
        img.paste(sea, (0, SEA_Y))
        d = ImageDraw.Draw(img, "RGBA")
        for _ in range(30):
            x, y = random.uniform(0, 1600), random.uniform(SEA_Y + 20, SEA_Y + 300)
            d.line([(x - 30, y), (x + 30, y)], fill=(220, 244, 250, 120), width=4)
        # island far away
        d.polygon([(100, SEA_Y), (160, SEA_Y - 40), (260, SEA_Y - 56), (330, SEA_Y)], fill=(90, 150, 130))
        # sand: wet near the water, dry further down
        d.polygon([(0, 1600), (0, 900)] + [(x, 920 - 20 * math.sin(x / 240)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(228, 204, 160))
        d.polygon([(0, 1600), (0, 1120)] + [(x, 1120 - 30 * math.sin(x / 300 + 1)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(246, 226, 184))
        for _ in range(220):
            x, y = random.uniform(0, 1600), random.uniform(930, 1600)
            ell(d, x, y, 3, 2, (210, 180, 130))
        # shells on the sand
        scallop(d, 800, 1250, 170, (250, 190, 170), 0.1)
        scallop(d, 420, 1420, 90, (250, 236, 210), -0.4)
        scallop(d, 1220, 1480, 80, (240, 200, 230), 0.5)
        spiral(d, 1150, 1180, 70, (230, 170, 120))
        spiral(d, 260, 1180, 50, (220, 200, 180))
        # small clam halves
        for x, y, col in [(600, 1500, (200, 210, 230)), (1000, 1420, (250, 220, 180)), (1400, 1260, (230, 230, 240)), (180, 1500, (240, 210, 200))]:
            d.pieslice([x - 34, y - 30, x + 34, y + 30], 180, 360, fill=col, outline=INK, width=3)
            for k in range(3):
                d.line([(x, y), (x - 24 + k * 24, y - 26)], fill=INK, width=2)
        # starfish
        pts = []
        for k in range(10):
            r = 80 if k % 2 == 0 else 32
            a = -math.pi / 2 + k * math.pi / 5 + 0.2
            pts.append((560 + r * math.cos(a), 1120 + r * math.sin(a)))
        d.polygon(pts, fill=(244, 140, 90), outline=INK)
        for _ in range(10):
            ell(d, 560 + random.uniform(-30, 30), 1120 + random.uniform(-30, 30), 4, 4, (255, 200, 160))
        self.base = img
        self.crab_y = 1350

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # sailboat drifting far away
        bx = 500 + (t * 8) % 900
        d.polygon([(bx - 40, SEA_Y + 40), (bx + 40, SEA_Y + 40), (bx + 28, SEA_Y + 56), (bx - 28, SEA_Y + 56)], fill=(250, 250, 250), outline=INK)
        d.polygon([(bx, SEA_Y + 38), (bx, SEA_Y - 40), (bx + 36, SEA_Y + 32)], fill=(250, 250, 250), outline=INK)
        # gentle waves sliding up the sand and back
        p = 0.5 + 0.5 * math.sin(t * 0.5)
        edge = [(x, 900 + 90 * p + 16 * math.sin(x / 110 + t)) for x in range(0, 1601, 40)]
        d.polygon([(0, 880)] + edge + [(1600, 880)], fill=(120, 210, 214, 150))
        d.line(edge, fill=(255, 255, 255, 220), width=10)
        for k in range(2):
            q = (t * 0.2 + k / 2) % 1.0
            y = SEA_Y + 120 + q * 160
            d.line([(x, y + 8 * math.sin(x / 80 + t)) for x in range(0, 1601, 40)], fill=(255, 255, 255, int(160 * math.sin(q * math.pi))), width=6)
        # a little crab walking sideways across the sand
        cx = (t * 40) % 2000 - 200
        cy = self.crab_y + 6 * abs(math.sin(t * 4))
        for s in (-1, 1):
            for k in range(3):
                lx = cx + s * (40 + k * 16)
                d.line([(cx + s * 30, cy + 10 + k * 6), (lx, cy + 34 + 8 * math.sin(t * 8 + k + s))], fill=INK, width=6)
        ell(d, cx, cy, 56, 38, (230, 90, 70), INK, 5)
        for s in (-1, 1):
            d.line([(cx + s * 30, cy - 20), (cx + s * 60, cy - 60)], fill=INK, width=6)
            d.pieslice([cx + s * 60 - 22, cy - 84, cx + s * 60 + 22, cy - 40], 200 if s < 0 else -20, 380 if s < 0 else 160, fill=(230, 90, 70), outline=INK, width=4)
        for s in (-1, 1):
            d.line([(cx + s * 12, cy - 30), (cx + s * 16, cy - 56)], fill=INK, width=4)
            ell(d, cx + s * 16, cy - 58, 8, 8, INK)
        # sparkle on the big shell
        a = int(200 * max(0.0, math.sin(t * 1.3)))
        x, y = 740, 1140
        d.line([(x - 20, y), (x + 20, y)], fill=(255, 255, 255, a), width=5)
        d.line([(x, y - 20), (x, y + 20)], fill=(255, 255, 255, a), width=5)
        return img
