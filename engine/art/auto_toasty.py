"""Scene for: toasty. A cozy fireplace with crackling flames, a pair of wool socks drying on the mantel, a cat curled up asleep on a rug and a mug of cocoa steaming on a stool."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (70, 40, 34)
FLOOR_Y = 1180
FX, FY = 800, 1060  # center of the fire


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def flame(d, x, y, w, h, col):
    pts = [(x - w, y)]
    for k in range(1, 12):
        q = k / 12
        pts.append((x - w * (1 - q) ** 0.8 + w * 0.3 * math.sin(q * 3), y - h * q))
    pts.append((x + w * 0.1, y - h))
    for k in range(11, 0, -1):
        q = k / 12
        pts.append((x + w * (1 - q) ** 0.8 + w * 0.2 * math.sin(q * 3 + 1), y - h * q))
    pts.append((x + w, y))
    d.polygon(pts, fill=col)


class Toasty:
    WORD = "toasty"

    def __init__(self):
        random.seed(9191)
        img = vgrad(S, S, [(0, (150, 90, 80)), (0.7, (196, 120, 96)), (1, (196, 120, 96))])
        d = ImageDraw.Draw(img, "RGBA")
        # wallpaper with small diamonds
        for y in range(40, FLOOR_Y, 120):
            for x in range(40 + 60 * ((y // 120) % 2), 1600, 120):
                d.polygon([(x, y - 14), (x + 10, y), (x, y + 14), (x - 10, y)], fill=(230, 160, 120, 90))
        # warm glow of the fire on the wall
        for k in range(12):
            rr = 700 * (1 - k / 12)
            d.ellipse([FX - rr, FY - 120 - rr * 0.8, FX + rr, FY - 120 + rr * 0.8], fill=(255, 190, 120, 14))
        # wooden floor
        d.rectangle([0, FLOOR_Y, 1600, 1600], fill=(150, 96, 60))
        for y in range(FLOOR_Y + 70, 1600, 70):
            d.line([(0, y), (1600, y)], fill=(120, 74, 46), width=4)
            off = (y * 37) % 300
            for x in range(off, 1600, 300):
                d.line([(x, y - 70), (x, y)], fill=(120, 74, 46), width=3)
        # brick fireplace
        d.rectangle([380, 640, 1220, FLOOR_Y + 20], fill=(190, 96, 72), outline=INK, width=6)
        for r, y in enumerate(range(650, FLOOR_Y + 20, 44)):
            d.line([(384, y), (1216, y)], fill=(150, 70, 56), width=3)
            for x in range(384 + (40 if r % 2 else 0), 1216, 80):
                d.line([(x, y), (x, y + 44)], fill=(150, 70, 56), width=3)
        # mantel shelf
        d.rounded_rectangle([320, 590, 1280, 650], 10, fill=(130, 84, 52), outline=INK, width=6)
        # firebox opening
        d.rounded_rectangle([540, 800, 1060, FLOOR_Y + 20], 30, fill=(50, 28, 26), outline=INK, width=6)
        d.chord([540, 760, 1060, 900], 180, 360, fill=(50, 28, 26))
        # logs
        for x0, x1, y in [(600, 1000, 1100), (640, 960, 1060)]:
            d.rounded_rectangle([x0, y - 22, x1, y + 22], 22, fill=(130, 80, 50), outline=INK, width=5)
            ell(d, x1 - 14, y, 18, 18, (210, 170, 120), INK, 4)
            ell(d, x1 - 14, y, 8, 8, (170, 120, 80))
        # things on the mantel: clock, candles, a small plant, a frame
        d.rounded_rectangle([420, 480, 520, 590], 20, fill=(240, 220, 180), outline=INK, width=5)
        ell(d, 470, 525, 34, 34, (255, 250, 236), INK, 4)
        d.line([(470, 525), (470, 500)], fill=INK, width=4)
        d.line([(470, 525), (490, 530)], fill=INK, width=4)
        for cx, h in ((1080, 110), (1130, 80)):
            d.rectangle([cx - 16, 590 - h, cx + 16, 590], fill=(250, 244, 226), outline=INK, width=4)
        self.candles = [(1080, 590 - 110), (1130, 590 - 80)]
        d.polygon([(1180, 590), (1250, 590), (1240, 540), (1190, 540)], fill=(110, 150, 180), outline=INK)
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.45
            ell(d, 1215 + 40 * math.cos(a), 520 + 46 * math.sin(a), 14, 24, (110, 170, 90), (60, 110, 50), 3)
        d.rectangle([640, 440, 780, 590], fill=(200, 160, 100), outline=INK, width=5)
        d.rectangle([660, 460, 760, 570], fill=(170, 210, 230))
        d.polygon([(660, 570), (700, 510), (730, 540), (760, 500), (760, 570)], fill=(120, 170, 110))
        # hooks for the socks
        for hx in (440, 1120):
            d.rectangle([hx - 8, 646, hx + 8, 664], fill=(200, 180, 120), outline=INK, width=2)
        # round rug
        ell(d, 800, 1420, 520, 120, (200, 80, 70), INK, 5)
        ell(d, 800, 1420, 430, 96, (240, 190, 110))
        ell(d, 800, 1420, 330, 72, (200, 80, 70))
        # the cat, curled up asleep on the rug (seen from behind, no face)
        self.cat = (580, 1360)
        # stool with a mug of cocoa
        sx, sy = 1230, 1360
        d.rectangle([sx - 90, sy - 140, sx + 90, sy - 110], fill=(170, 112, 66), outline=INK, width=5)
        for lx in (sx - 70, sx + 50):
            d.rectangle([lx, sy - 110, lx + 20, sy + 40], fill=(150, 96, 56), outline=INK, width=4)
        mx, my = sx, sy - 140
        d.rounded_rectangle([mx - 50, my - 100, mx + 50, my], 16, fill=(240, 120, 110), outline=INK, width=5)
        d.arc([mx + 26, my - 80, mx + 86, my - 20], 270, 90, fill=INK, width=14)
        d.arc([mx + 26, my - 80, mx + 86, my - 20], 270, 90, fill=(240, 120, 110), width=6)
        ell(d, mx, my - 98, 46, 10, (130, 80, 50), INK, 3)
        for ox in (-16, 10):
            ell(d, mx + ox, my - 104, 12, 9, (255, 255, 255), INK, 2)
        self.mug = (mx, my - 110)
        # a basket of wood on the left
        d.rounded_rectangle([140, 1180, 330, 1320], 20, fill=(190, 140, 80), outline=INK, width=5)
        for k in range(3):
            d.line([(150, 1210 + k * 34), (320, 1210 + k * 34)], fill=(150, 100, 56), width=4)
        for k in range(3):
            d.rounded_rectangle([160 + k * 50, 1130, 200 + k * 50, 1200], 16, fill=(130, 80, 50), outline=INK, width=4)
        self.base = img
        self.sparks = [(random.uniform(-150, 150), random.uniform(0, 1), random.uniform(0.2, 0.4)) for _ in range(12)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # flickering flames: three layers of color
        for k, (dx, w, h) in enumerate([(-120, 80, 200), (0, 120, 300), (120, 80, 220), (-60, 70, 160), (70, 70, 170)]):
            f = 1 + 0.12 * math.sin(t * 5 + k * 1.7) + 0.06 * math.sin(t * 8.3 + k)
            flame(d, FX + dx + 6 * math.sin(t * 3 + k), FY + 10, w, h * f, (240, 110, 50))
        for k, (dx, w, h) in enumerate([(-80, 60, 150), (10, 90, 220), (100, 60, 150)]):
            f = 1 + 0.14 * math.sin(t * 6 + k * 2.1)
            flame(d, FX + dx + 5 * math.sin(t * 4 + k), FY + 10, w, h * f, (250, 180, 60))
        for k, (dx, w, h) in enumerate([(-30, 40, 90), (40, 44, 110)]):
            f = 1 + 0.16 * math.sin(t * 7 + k)
            flame(d, FX + dx, FY + 10, w, h * f, (255, 236, 150))
        # sparks rising
        for x0, p0, sp in self.sparks:
            p = (p0 + t * sp) % 1.0
            x = FX + x0 * (1 - p * 0.5) + 20 * math.sin(t * 2 + x0)
            y = FY - 60 - p * 220
            ell(d, x, y, 4, 4, (255, 220, 120, int(255 * (1 - p))))
        # candle flames
        for cx, cy in self.candles:
            fl = 1 + 0.15 * math.sin(t * 6 + cx)
            ell(d, cx, cy - 22 * fl, 11, 22 * fl, (255, 200, 80))
            ell(d, cx, cy - 16 * fl, 5, 10 * fl, (255, 246, 200))
        # wool socks drying on the string, swinging a little
        for k, (sx, col) in enumerate(((440, (110, 150, 200)), (1120, (230, 120, 110)))):
            a = 0.06 * math.sin(t * 0.9 + k * 1.3)
            ca, sa = math.cos(a), math.sin(a)

            def rot(px, py):
                return (sx + px * ca - py * sa, 660 + px * sa + py * ca)

            d.polygon([rot(-30, 0), rot(30, 0), rot(30, 150), rot(70, 170), rot(70, 220), rot(-10, 220), rot(-30, 180)], fill=col, outline=INK)
            for yy in (30, 60, 90):
                d.line([rot(-30, yy), rot(30, yy)], fill=(255, 255, 255), width=6)
            d.line([rot(-34, 8), rot(34, 8)], fill=(250, 240, 220), width=14)
        # the sleeping cat, breathing slowly
        cx, cy = self.cat
        b = 1 + 0.03 * math.sin(t * 1.2)
        ell(d, cx, cy, 170 * b, 90 * b, (240, 160, 80), INK, 6)
        for k in range(4):
            d.arc([cx - 140 + k * 50, cy - 70, cx - 60 + k * 50, cy - 10], 200, 330, fill=(200, 110, 50), width=8)
        ell(d, cx - 150, cy - 30, 70, 62, (240, 160, 80), INK, 6)
        d.polygon([(cx - 200, cy - 70), (cx - 190, cy - 130), (cx - 150, cy - 86)], fill=(240, 160, 80), outline=INK)
        d.polygon([(cx - 130, cy - 86), (cx - 100, cy - 136), (cx - 90, cy - 70)], fill=(240, 160, 80), outline=INK)
        tail = [(cx + 150 + 30 * math.cos(q / 4), cy + 30 + 46 * math.sin(q / 4 + 0.05 * math.sin(t))) for q in range(12)]
        tail += [(cx + 40 - q * 14, cy + 80 - q * 2) for q in range(8)]
        d.line(tail, fill=INK, width=40)
        d.line(tail, fill=(240, 160, 80), width=30)
        # sleepy "z"-free: a soft rising warm shimmer instead
        for k in range(3):
            p = (t * 0.15 + k / 3) % 1.0
            ell(d, cx - 160 + 20 * math.sin(t + k), cy - 140 - p * 120, 10 + p * 8, 10 + p * 8, (255, 230, 180, int(140 * (1 - p))))
        # steam from the cocoa
        mx, my = self.mug
        for k in range(2):
            pts = [(mx - 12 + 24 * k + 10 * math.sin(t * 1.3 + q / 5 + k), my - q * 9) for q in range(12)]
            d.line(pts, fill=(255, 255, 255, 170), width=6)
        return img
