"""Scene for: amble. A mother duck and her ducklings ambling slowly along a path by a pond at golden hour, with lamp posts, reeds swaying and a few leaves drifting."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (66, 54, 40)
PATH_Y = 1250
POND_Y = 880


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def duck(d, x, y, sc, step, body, face_right=True):
    """A duck seen from the side, waddling: step moves the feet and tilts the body."""
    s = 1 if face_right else -1
    tilt = 6 * math.sin(step) * sc
    # feet
    for k in (0, 1):
        ph = step + k * math.pi
        fx = x + s * 10 * sc * math.sin(ph) - 10 * sc + 20 * sc * k
        fy = y + 70 * sc
        d.line([(x - 6 * sc + 12 * sc * k, y + 40 * sc), (fx, fy - 6 * sc * max(0.0, math.sin(ph)))], fill=(230, 140, 40), width=max(3, int(6 * sc)))
        d.polygon([(fx - 14 * sc, fy), (fx + s * 22 * sc, fy), (fx, fy - 10 * sc)], fill=(240, 150, 40), outline=INK)
    # body
    d.polygon([(x - s * 70 * sc, y - 20 * sc + tilt), (x - s * 96 * sc, y - 46 * sc + tilt), (x - s * 60 * sc, y - 40 * sc + tilt)], fill=body, outline=INK)
    ell(d, x, y + tilt * 0.3, 80 * sc, 52 * sc, body, INK, max(2, int(4 * sc)))
    d.chord([x - 50 * sc, y - 30 * sc + tilt * 0.3, x + 40 * sc, y + 30 * sc + tilt * 0.3], 0, 180, fill=tuple(int(c * 0.9) for c in body), outline=INK, width=max(2, int(3 * sc)))
    # neck and head
    hx, hy = x + s * 56 * sc, y - 60 * sc - tilt * 0.5
    d.line([(x + s * 40 * sc, y - 20 * sc), (hx, hy)], fill=body, width=int(34 * sc))
    ell(d, hx, hy, 34 * sc, 30 * sc, body, INK, max(2, int(4 * sc)))
    d.polygon([(hx + s * 26 * sc, hy - 4 * sc), (hx + s * 62 * sc, hy + 2 * sc), (hx + s * 58 * sc, hy + 12 * sc), (hx + s * 24 * sc, hy + 10 * sc)], fill=(240, 150, 40), outline=INK)
    ell(d, hx + s * 10 * sc, hy - 8 * sc, 5 * sc, 5 * sc, INK)


class Amble:
    WORD = "amble"

    def __init__(self):
        random.seed(4545)
        img = vgrad(S, S, [(0, (250, 200, 150)), (0.45, (252, 228, 180)), (1, (252, 228, 180))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 300 * (1 - k / 10)
            d.ellipse([1200 - rr, 400 - rr, 1200 + rr, 400 + rr], fill=(255, 240, 190, 22))
        ell(d, 1200, 400, 90, 90, (255, 236, 170))
        # far trees
        for x in range(-40, 1700, 120):
            h = random.uniform(160, 260)
            ell(d, x, 800 - h / 2, 90, h / 2 + 30, random.choice([(150, 170, 100), (190, 150, 80), (170, 130, 70)]))
        d.rectangle([0, 780, 1600, 900], fill=(160, 180, 100))
        # pond reflecting the sky
        pond = vgrad(1600, 260, [(0, (240, 200, 150)), (1, (150, 190, 190))])
        img.paste(pond, (0, POND_Y))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(6):
            y = POND_Y + 40 + k * 36
            d.line([(1200 - 100 + k * 10, y), (1200 + 100 - k * 10, y)], fill=(255, 236, 180, 150), width=6)
        # lily pads
        for x, y, r in [(260, POND_Y + 160, 50), (420, POND_Y + 200, 40), (880, POND_Y + 150, 46)]:
            d.pieslice([x - r, y - r * 0.4, x + r, y + r * 0.4], 20, 340, fill=(100, 160, 90), outline=(60, 110, 60), width=3)
        # grassy bank and the path
        d.polygon([(0, 1140), (1600, 1120), (1600, 1600), (0, 1600)], fill=(140, 180, 90))
        d.polygon([(0, PATH_Y - 60), (1600, PATH_Y - 80), (1600, PATH_Y + 140), (0, PATH_Y + 160)], fill=(226, 200, 160), outline=INK)
        for _ in range(70):
            x = random.uniform(0, 1600)
            ell(d, x, random.uniform(PATH_Y - 40, PATH_Y + 130), 6, 4, (200, 170, 130))
        for _ in range(160):
            x, y = random.uniform(0, 1600), random.uniform(PATH_Y + 170, 1600)
            d.line([(x, y), (x + random.uniform(-5, 5), y - random.uniform(12, 24))], fill=(110, 156, 70), width=4)
        for _ in range(20):
            ell(d, random.uniform(0, 1600), random.uniform(PATH_Y + 200, 1580), 8, 8, random.choice([(255, 255, 255), (250, 220, 90)]))
        # lamp posts
        for lx in (180, 1420):
            d.rectangle([lx - 10, 780, lx + 10, PATH_Y - 60], fill=(60, 56, 56))
            d.polygon([(lx - 34, 780), (lx + 34, 780), (lx + 24, 720), (lx - 24, 720)], fill=(255, 236, 170), outline=(60, 56, 56))
            d.polygon([(lx - 40, 720), (lx + 40, 720), (lx, 690)], fill=(60, 56, 56))
        self.base = img
        self.reeds = [(x, 1150 - random.uniform(0, 20), random.uniform(160, 240), random.uniform(0, 6)) for x in (40, 80, 120, 560, 600, 640, 1520, 1560)]
        self.leaves = [(random.uniform(0, 1600), random.uniform(0, 1), random.uniform(0, 6), random.choice([(230, 140, 60), (210, 100, 50), (240, 190, 80)])) for _ in range(8)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # reeds swaying by the water
        for x0, y0, h, ph in self.reeds:
            sw = 12 * math.sin(t * 0.9 + ph)
            tip = (x0 + sw, y0 - h)
            d.line([(x0, y0), (x0 + sw * 0.4, y0 - h * 0.5), tip], fill=(80, 130, 60), width=7)
            d.rounded_rectangle([tip[0] - 10, tip[1] - 8, tip[0] + 10, tip[1] + 50], 10, fill=(130, 86, 56), outline=INK, width=3)
        # the duck family ambling along the path, slowly looping across
        lead = (t * 22 + 1100) % 2100 - 300
        y = PATH_Y + 10
        duck(d, lead, y, 1.3, t * 3.0, (250, 250, 244))
        for k in range(4):
            x = lead - 190 - k * 110
            duck(d, x, y + 36, 0.6, t * 3.6 + k * 1.2, (252, 220, 90))
        # leaves drifting down
        for x0, p0, a0, col in self.leaves:
            p = (p0 + t * 0.05) % 1.0
            ly = -40 + p * 1500
            lx = (x0 + 60 * math.sin(t * 0.7 + a0) + 100 * p) % 1600
            a = a0 + t
            ca, sa = math.cos(a), math.sin(a)
            pts = [(lx + 24 * ca, ly + 24 * sa), (lx - 10 * sa, ly + 10 * ca), (lx - 24 * ca, ly - 24 * sa), (lx + 10 * sa, ly - 10 * ca)]
            d.polygon(pts, fill=col, outline=INK)
        return img
