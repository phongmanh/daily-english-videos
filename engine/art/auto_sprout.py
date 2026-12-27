"""Scene for: sprout. Little pots on a sunny windowsill with green seedlings sprouting up and slowly unfolding their leaves, a watering can, a ladybug walking and light rain outside."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (56, 60, 46)
SILL_Y = 1120
WX0, WY0, WX1, WY1 = 180, 160, 1420, 1080
POTS = [(360, (214, 120, 90)), (640, (240, 200, 110)), (920, (130, 170, 210)), (1200, (230, 150, 170))]


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def leaf(d, x, y, L, a, col):
    ca, sa = math.cos(a), math.sin(a)
    w = L * 0.42
    pts = [(x, y), (x + L * 0.5 * ca - w * sa, y + L * 0.5 * sa + w * ca), (x + L * ca, y + L * sa), (x + L * 0.5 * ca + w * sa, y + L * 0.5 * sa - w * ca)]
    d.polygon(pts, fill=col, outline=(50, 100, 50))
    d.line([(x, y), (x + L * 0.85 * ca, y + L * 0.85 * sa)], fill=(60, 120, 60), width=3)


class Sprout:
    WORD = "sprout"

    def __init__(self):
        random.seed(6677)
        img = vgrad(S, S, [(0, (240, 236, 222)), (1, (232, 224, 204))])
        d = ImageDraw.Draw(img, "RGBA")
        # garden outside the window: soft sky, hills, a tree
        sky = vgrad(WX1 - WX0, WY1 - WY0, [(0, (170, 210, 236)), (0.7, (226, 240, 240)), (1, (226, 240, 240))])
        img.paste(sky, (WX0, WY0))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(8):
            rr = 200 * (1 - k / 8)
            d.ellipse([1180 - rr, 330 - rr, 1180 + rr, 330 + rr], fill=(255, 250, 220, 24))
        ell(d, 1180, 330, 60, 60, (255, 248, 210))
        for cx, cy, sc in [(420, 300, 0.9), (800, 240, 0.7)]:
            for ox, oy, r in [(-80, 10, 50), (0, -20, 74), (80, 10, 56), (0, 22, 52)]:
                d.ellipse([cx + (ox - r) * sc, cy + (oy - r) * sc, cx + (ox + r) * sc, cy + (oy + r) * sc], fill=(250, 252, 255, 220))
        d.polygon([(WX0, 820), (500, 740), (800, 800), (1100, 720), (WX1, 780), (WX1, WY1), (WX0, WY1)], fill=(160, 206, 130))
        d.polygon([(WX0, 900), (600, 860), (1000, 900), (WX1, 870), (WX1, WY1), (WX0, WY1)], fill=(136, 190, 110))
        d.rectangle([300, 640, 326, 800], fill=(120, 84, 56))
        for ox, oy, r in [(-60, -20, 70), (50, -30, 76), (0, -90, 80)]:
            ell(d, 313 + ox, 640 + oy, r, r, (110, 170, 90), (70, 120, 60), 3)
        # window frame
        d.rectangle([WX0, WY0, WX1, WY1], outline=(250, 248, 240), width=30)
        d.rectangle([WX0 - 15, WY0 - 15, WX1 + 15, WY1 + 15], outline=INK, width=5)
        d.line([((WX0 + WX1) / 2, WY0), ((WX0 + WX1) / 2, WY1)], fill=(250, 248, 240), width=24)
        # sill and wall below
        d.rectangle([0, SILL_Y, 1600, 1600], fill=(214, 200, 176))
        for y in range(SILL_Y + 120, 1600, 100):
            d.line([(0, y), (1600, y)], fill=(200, 184, 158), width=4)
        d.rectangle([WX0 - 80, SILL_Y - 40, WX1 + 80, SILL_Y + 20], fill=(250, 248, 240), outline=INK, width=5)
        # pots with soil
        for px, col in POTS:
            top = SILL_Y - 40 - 200
            d.polygon([(px - 100, top), (px + 100, top), (px + 76, SILL_Y - 40), (px - 76, SILL_Y - 40)], fill=col, outline=INK)
            d.rectangle([px - 112, top - 10, px + 112, top + 34], fill=tuple(int(c * 0.88) for c in col), outline=INK, width=4)
            ell(d, px, top - 10, 104, 16, (110, 76, 52), INK, 3)
        # watering can on the right of the sill
        cx, cy = 1460, SILL_Y - 40
        d.rounded_rectangle([cx - 80, cy - 160, cx + 80, cy], 20, fill=(110, 170, 200), outline=INK, width=5)
        d.polygon([(cx - 70, cy - 120), (cx - 200, cy - 220), (cx - 190, cy - 236), (cx - 60, cy - 80)], fill=(110, 170, 200), outline=INK)
        ell(d, cx - 200, cy - 230, 24, 14, (110, 170, 200), INK, 4)
        d.arc([cx - 40, cy - 240, cx + 100, cy - 100], 180, 360, fill=INK, width=16)
        d.arc([cx - 40, cy - 240, cx + 100, cy - 100], 180, 360, fill=(110, 170, 200), width=8)
        # a seed packet leaning on a pot
        d.polygon([(120, SILL_Y - 40), (230, SILL_Y - 40), (240, SILL_Y - 200), (130, SILL_Y - 210)], fill=(250, 220, 120), outline=INK)
        ell(d, 184, SILL_Y - 130, 34, 34, (240, 120, 100), INK, 3)
        # below the sill: a wooden crate of vegetables, gardening gloves and a trowel on a little bench
        d.rectangle([140, 1430, 1460, 1470], fill=(170, 116, 76), outline=INK, width=4)
        for lx in (200, 1380):
            d.rectangle([lx, 1470, lx + 30, 1600], fill=(150, 100, 64), outline=INK, width=3)
        bx = 520
        for k in range(6):
            ell(d, bx - 150 + k * 60, 1260 + (k % 2) * 16, 34, 34, (240, 130, 50) if k % 2 else (120, 180, 80), INK, 3)
        for k in range(5):
            x = bx - 120 + k * 60
            d.line([(x, 1240), (x + random.uniform(-10, 10), 1180)], fill=(80, 150, 70), width=8)
        d.rectangle([bx - 220, 1270, bx + 220, 1430], fill=(200, 150, 96), outline=INK, width=5)
        for y in (1310, 1360):
            d.line([(bx - 220, y), (bx + 220, y)], fill=(160, 110, 66), width=5)
        for x, col in ((900, (240, 180, 90)), (1000, (240, 180, 90))):
            d.rounded_rectangle([x - 40, 1330, x + 40, 1430], 24, fill=col, outline=INK, width=4)
            ell(d, x + 40, 1370, 16, 26, col, INK, 4)
            d.rectangle([x - 42, 1330, x + 42, 1352], fill=(250, 240, 220), outline=INK, width=3)
        d.line([(1130, 1430), (1260, 1300)], fill=(170, 110, 70), width=16)
        d.polygon([(1240, 1310), (1300, 1250), (1330, 1290), (1280, 1340)], fill=(180, 186, 196), outline=INK)
        self.base = img
        self.rain = [(random.uniform(WX0 + 40, WX1 - 40), random.uniform(0, 1), random.uniform(0.6, 0.9)) for _ in range(26)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # light rain falling outside
        for x0, p0, sp in self.rain:
            p = (p0 + t * sp * 0.35) % 1.0
            y = WY0 + 40 + p * (WY1 - WY0 - 80)
            if abs(x0 - (WX0 + WX1) / 2) > 18:
                d.line([(x0, y), (x0 - 5, y + 28)], fill=(255, 255, 255, 170), width=3)
        # seedlings growing: each pot at its own stage, slowly rising and unfolding
        top = SILL_Y - 40 - 200 - 10
        for k, (px, col) in enumerate(POTS):
            g = 0.5 - 0.5 * math.cos(t * 0.25 + k * 1.4)  # 0..1 growth, loops gently
            g = 0.35 + 0.65 * g
            h = 60 + 220 * g * (0.8 + 0.1 * k)
            sw = 8 * math.sin(t * 0.8 + k)
            tipx, tipy = px + sw, top - h
            d.line([(px, top), (px + sw * 0.4, top - h * 0.5), (tipx, tipy)], fill=(80, 150, 70), width=10)
            opn = min(1.0, g * 1.3)
            L = 50 + 50 * g
            leaf(d, tipx, tipy, L, -math.pi / 2 - 0.3 - 1.0 * opn, (130, 200, 100))
            leaf(d, tipx, tipy, L, -math.pi / 2 + 0.3 + 1.0 * opn, (120, 190, 90))
            if g > 0.6:
                leaf(d, px + sw * 0.4, top - h * 0.5, L * 0.8, -math.pi / 2 + 0.9 * (1 if k % 2 else -1) * 1.4, (110, 180, 84))
            # tiny bits of soil pushed up
            for j in range(3):
                ell(d, px - 30 + j * 30, top + 2, 8, 5, (90, 60, 40))
        # water drops from the watering can spout
        for k in range(4):
            p = (t * 0.6 + k / 4) % 1.0
            ell(d, 1260 + 10 * math.sin(k), SILL_Y - 280 + p * 120, 6, 9, (120, 180, 230, int(220 * (1 - p))))
        # a ladybug walking along the sill
        p = (t * 0.04) % 1.0
        lx = 140 + 1220 * p
        ly = SILL_Y - 8
        ell(d, lx, ly - 22, 30, 24, (220, 50, 50), INK, 4)
        d.line([(lx, ly - 46), (lx, ly)], fill=INK, width=3)
        ell(d, lx + 30, ly - 24, 14, 12, INK)
        for ox, oy in ((-14, -30), (12, -32), (-10, -12), (14, -14)):
            ell(d, lx + ox, ly + oy, 5, 5, INK)
        for j in range(3):
            fl = 4 * math.sin(t * 8 + j)
            d.line([(lx - 16 + j * 16, ly - 4), (lx - 20 + j * 16 + fl, ly + 6)], fill=INK, width=3)
        return img
