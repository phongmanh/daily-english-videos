"""Scene for: puddle. A quiet street after rain with a big puddle reflecting the sky, raindrops making rings in it, yellow rubber boots beside it and a little paper boat floating across."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (46, 56, 72)
PX, PY, PRX, PRY = 800, 1180, 520, 190


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def puddle_pts(cx, cy, rx, ry):
    pts = []
    for k in range(48):
        a = k * 2 * math.pi / 48
        w = 1 + 0.08 * math.sin(3 * a) + 0.05 * math.sin(5 * a + 1)
        pts.append((cx + rx * w * math.cos(a), cy + ry * w * math.sin(a)))
    return pts


class Puddle:
    WORD = "puddle"

    def __init__(self):
        random.seed(1212)
        img = vgrad(S, S, [(0, (170, 200, 226)), (0.5, (214, 228, 240)), (1, (214, 228, 240))])
        d = ImageDraw.Draw(img, "RGBA")
        # sun coming out after the rain, and a rainbow
        for k, col in enumerate([(240, 120, 120), (250, 190, 110), (250, 236, 130), (150, 210, 140), (130, 170, 230), (170, 140, 220)]):
            r = 620 - k * 26
            d.arc([1200 - r, 700 - r, 1200 + r, 700 + r], 190, 300, fill=col + (110,), width=26)
        for cx, cy, sc in [(330, 200, 1.0), (900, 140, 0.8), (1350, 300, 0.7)]:
            for ox, oy, r in [(-90, 10, 56), (0, -24, 80), (90, 10, 60), (0, 24, 58)]:
                d.ellipse([cx + (ox - r) * sc, cy + (oy - r) * sc, cx + (ox + r) * sc, cy + (oy + r) * sc], fill=(250, 252, 255, 230))
        # houses along the street
        for hx, w, h, col, roof in [(40, 300, 360, (240, 200, 170), (180, 90, 80)), (360, 260, 300, (200, 220, 200), (90, 120, 110)),
                                    (640, 320, 400, (250, 226, 170), (170, 110, 70)), (980, 280, 320, (210, 200, 230), (110, 100, 150)),
                                    (1280, 300, 380, (240, 210, 210), (170, 90, 100))]:
            top = 820 - h
            d.rectangle([hx, top, hx + w, 820], fill=col, outline=INK, width=4)
            d.polygon([(hx - 20, top), (hx + w / 2, top - 110), (hx + w + 20, top)], fill=roof, outline=INK)
            for wx in (hx + 40, hx + w - 110):
                for wy in (top + 50, top + 170):
                    if wy + 80 < 800:
                        d.rectangle([wx, wy, wx + 70, wy + 80], fill=(250, 236, 180), outline=INK, width=3)
                        d.line([(wx + 35, wy), (wx + 35, wy + 80)], fill=INK, width=2)
            d.rectangle([hx + w / 2 - 34, 700, hx + w / 2 + 34, 820], fill=roof, outline=INK, width=3)
        # sidewalk and road
        d.rectangle([0, 820, 1600, 900], fill=(200, 200, 204), outline=INK)
        for x in range(0, 1600, 120):
            d.line([(x, 820), (x - 20, 900)], fill=(170, 170, 176), width=3)
        d.rectangle([0, 900, 1600, 1600], fill=(140, 146, 156))
        for _ in range(200):
            x, y = random.uniform(0, 1600), random.uniform(910, 1600)
            ell(d, x, y, 3, 2, (120, 126, 136))
        # a lamp post and a tree in a planter
        d.rectangle([1450, 520, 1466, 860], fill=(60, 66, 76))
        d.polygon([(1430, 520), (1486, 520), (1474, 470), (1442, 470)], fill=(250, 240, 190), outline=INK)
        d.rectangle([140, 780, 200, 870], fill=(120, 84, 56), outline=INK)
        for ox, oy, r in [(-60, -60, 70), (40, -80, 80), (0, -150, 80), (-20, -20, 60), (60, -10, 60)]:
            ell(d, 170 + ox, 780 + oy, r, r, (110, 170, 96), (60, 110, 60), 3)
        # the puddle: a mirror of the sky
        pts = puddle_pts(PX, PY, PRX, PRY)
        d.polygon([(x + 8, y + 10) for x, y in pts], fill=(110, 116, 126))
        d.polygon(pts, fill=(150, 190, 226), outline=(90, 100, 116))
        d.polygon(puddle_pts(PX, PY - 30, PRX * 0.8, PRY * 0.6), fill=(180, 210, 236))
        for ox, oy, r in [(-200, -40, 50), (-140, -60, 70), (-70, -40, 50)]:
            ell(d, PX + ox, PY + oy, r, r * 0.35, (240, 246, 252, 220))
        for k in range(3):
            ell(d, PX + 220 - k * 30, PY + 40, 80, 16, (250, 236, 160, 70 - 15 * k))
        # rubber boots beside it
        for bx in (190, 300):
            by = 1300
            d.rounded_rectangle([bx - 50, by - 220, bx + 50, by], 26, fill=(250, 200, 40), outline=INK, width=6)
            d.rounded_rectangle([bx - 50, by - 60, bx + 110, by + 6], 30, fill=(250, 200, 40), outline=INK, width=6)
            d.rectangle([bx - 54, by - 236, bx + 54, by - 210], fill=(230, 160, 30), outline=INK, width=4)
            d.line([(bx - 30, by - 190), (bx - 30, by - 90)], fill=(255, 236, 160), width=8)
        # an umbrella left open on the right
        ux, uy = 1380, 1380
        d.pieslice([ux - 190, uy - 170, ux + 190, uy + 170], 200, 340, fill=(80, 150, 210), outline=INK, width=6)
        for k in range(4):
            a = math.radians(200 + 35 * k)
            d.line([(ux, uy), (ux + 190 * math.cos(a), uy + 170 * math.sin(a))], fill=(50, 110, 170), width=4)
        d.line([(ux, uy - 170), (ux + 20, uy + 60)], fill=INK, width=8)
        d.arc([ux + 20, uy + 30, ux + 70, uy + 90], 0, 180, fill=INK, width=8)
        self.base = img
        self.drops = [(random.uniform(-0.8, 0.8), random.uniform(-0.7, 0.7), random.uniform(0, 1)) for _ in range(9)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # last raindrops making rings in the puddle
        for u, v, ph in self.drops:
            p = (t * 0.35 + ph) % 1.0
            x, y = PX + u * PRX * 0.85, PY + v * PRY * 0.7
            for k in range(2):
                q = p - k * 0.18
                if q <= 0:
                    continue
                r = 16 + q * 90
                a = int(200 * (1 - q))
                d.ellipse([x - r, y - r * 0.36, x + r, y + r * 0.36], outline=(255, 255, 255, a), width=4)
            if p < 0.08:
                d.line([(x, y - 60 + p * 600), (x, y - 30 + p * 600)], fill=(255, 255, 255, 200), width=4)
        # a few drops still falling from the sky
        for k in range(14):
            p = (t * 0.6 + k * 0.071) % 1.0
            x = (k * 233 + 90) % 1600
            y = -40 + p * 900
            d.line([(x, y), (x - 6, y + 30)], fill=(255, 255, 255, 120), width=4)
        # the paper boat floating slowly across the puddle
        p = 0.5 + 0.5 * math.sin(t * 0.22)
        bx = PX - 330 + 660 * p
        by = PY + 30 * math.sin(t * 0.5) - 10
        rock = 0.08 * math.sin(t * 1.3)
        ca, sa = math.cos(rock), math.sin(rock)

        def rot(px, py):
            return (bx + px * ca - py * sa, by + px * sa + py * ca)

        ell(d, bx, by + 26, 120, 16, (90, 120, 150, 80))
        d.polygon([rot(-110, -30), rot(110, -30), rot(70, 20), rot(-70, 20)], fill=(250, 250, 246), outline=INK)
        d.polygon([rot(-50, -30), rot(0, -130), rot(50, -30)], fill=(236, 236, 230), outline=INK)
        d.polygon([rot(0, -130), rot(0, -30), rot(50, -30)], fill=(250, 250, 246), outline=INK)
        d.line([rot(-110, -30), rot(110, -30)], fill=INK, width=4)
        return img
