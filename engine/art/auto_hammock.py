"""Scene for: hammock. A striped hammock swaying between two palm trees on a quiet beach, waves rolling in and a seagull gliding by."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (40, 52, 60)
STRIPES = [(236, 96, 80), (250, 236, 210), (250, 190, 70), (250, 236, 210), (60, 150, 170), (250, 236, 210)]
SEA_Y = 820


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def palm_trunk(d, x0, y0, x1, y1, bend):
    """A curved palm trunk from the sand (x0, y0) up to the crown (x1, y1), with ring marks."""
    pts = []
    for k in range(21):
        q = k / 20
        mx = (x0 + x1) / 2 + bend
        pts.append(((1 - q) ** 2 * x0 + 2 * (1 - q) * q * mx + q * q * x1, (1 - q) ** 2 * y0 + 2 * (1 - q) * q * ((y0 + y1) / 2) + q * q * y1))
    for k in range(len(pts) - 1):
        w = 54 - 26 * k / 20
        d.line([pts[k], pts[k + 1]], fill=INK, width=int(w + 10))
    for k in range(len(pts) - 1):
        w = 54 - 26 * k / 20
        d.line([pts[k], pts[k + 1]], fill=(176, 130, 86), width=int(w))
    for k in range(1, 20, 2):
        x, y = pts[k]
        w = (54 - 26 * k / 20) / 2
        d.line([(x - w, y - 6), (x + w, y + 4)], fill=(130, 90, 58), width=5)
    return pts


class Hammock:
    WORD = "hammock"

    def __init__(self):
        random.seed(3141)
        img = vgrad(S, S, [(0, (110, 196, 230)), (0.5, (220, 240, 244)), (1, (220, 240, 244))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 300 * (1 - k / 10)
            d.ellipse([360 - rr, 260 - rr, 360 + rr, 260 + rr], fill=(255, 250, 220, 18))
        d.ellipse([300, 200, 420, 320], fill=(255, 248, 214))
        for cx, cy, sc in [(1100, 200, 1.0), (700, 420, 0.7), (1420, 520, 0.6)]:
            for ox, oy, r in [(-80, 10, 50), (0, -20, 74), (80, 10, 56), (0, 22, 52)]:
                d.ellipse([cx + (ox - r) * sc, cy + (oy - r) * sc, cx + (ox + r) * sc, cy + (oy + r) * sc], fill=(255, 255, 255, 220))
        # sea with bands of color
        sea = vgrad(S, 400, [(0, (40, 140, 180)), (0.6, (70, 190, 200)), (1, (120, 220, 210))])
        img.paste(sea, (0, SEA_Y))
        d = ImageDraw.Draw(img, "RGBA")
        d.polygon([(1240, SEA_Y), (1300, SEA_Y - 40), (1380, SEA_Y - 60), (1460, SEA_Y - 30), (1530, SEA_Y)], fill=(90, 150, 130))
        # sailboat far away
        d.polygon([(560, SEA_Y + 30), (640, SEA_Y + 30), (625, SEA_Y + 46), (575, SEA_Y + 46)], fill=(250, 250, 250), outline=INK)
        d.polygon([(600, SEA_Y + 28), (600, SEA_Y - 50), (640, SEA_Y + 22)], fill=(250, 250, 250), outline=INK)
        # sand
        d.polygon([(0, 1600), (0, 1130)] + [(x, 1150 - 30 * math.sin(x / 320 + 1)) for x in range(0, 1601, 40)] + [(1600, 1600)], fill=(244, 222, 170))
        for _ in range(160):
            x, y = random.uniform(0, 1600), random.uniform(1200, 1600)
            d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=(214, 186, 130))
        # shells and a starfish
        for x, y, col in [(260, 1470, (250, 200, 190)), (1180, 1520, (250, 236, 220)), (900, 1560, (240, 180, 160))]:
            d.pieslice([x - 26, y - 26, x + 26, y + 26], 180, 360, fill=col, outline=INK, width=4)
            for k in range(4):
                d.line([(x, y), (x - 20 + k * 13, y - 22)], fill=INK, width=2)
        pts = []
        for k in range(10):
            r = 40 if k % 2 == 0 else 17
            a = -math.pi / 2 + k * math.pi / 5
            pts.append((1380 + r * math.cos(a), 1400 + r * math.sin(a)))
        d.polygon(pts, fill=(244, 140, 90), outline=INK)
        # palm trunks
        self.left_top = palm_trunk(d, 250, 1380, 340, 420, -90)[-1]
        self.right_top = palm_trunk(d, 1340, 1360, 1250, 400, 110)[-1]
        # shadow of the hammock
        ell(d, 800, 1380, 380, 40, (190, 160, 110, 130))
        self.base = img
        self.leaves = []
        for top, sgn in ((self.left_top, 1), (self.right_top, -1)):
            for k in range(8):
                a = -math.pi + k * math.pi / 7 + random.uniform(-0.1, 0.1)
                self.leaves.append((top, a, random.uniform(260, 340), random.uniform(0, 6)))
        self.foam = [(random.uniform(0, 1600), random.uniform(0, 6)) for _ in range(14)]

    def leaf(self, d, x, y, a, L, droop):
        """A palm frond: a curved spine with small leaflets."""
        pts = []
        for k in range(13):
            q = k / 12
            pts.append((x + L * q * math.cos(a), y + L * q * math.sin(a) + droop * q * q))
        for k in range(1, 12):
            px, py = pts[k]
            dx, dy = pts[k + 1][0] - pts[k - 1][0], pts[k + 1][1] - pts[k - 1][1]
            n = math.hypot(dx, dy) + 1e-6
            nx, ny = -dy / n, dx / n
            ln = 70 * math.sin(math.pi * k / 12)
            for s in (-1, 1):
                d.polygon([(px, py), (px + s * nx * ln + dx * 0.6, py + s * ny * ln + dy * 0.6 + 14), (pts[k + 1][0], pts[k + 1][1])], fill=(64, 150, 80), outline=(36, 96, 56))
        d.line(pts, fill=(36, 96, 56), width=8)

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # waves rolling in onto the sand
        for k in range(3):
            p = (t * 0.08 + k / 3) % 1.0
            y = 1000 + p * 140
            a = int(200 * math.sin(p * math.pi))
            pts = [(x, y + 10 * math.sin(x / 90 + t + k)) for x in range(0, 1601, 40)]
            d.line(pts, fill=(255, 255, 255, a), width=10)
        for x, ph in self.foam:
            y = SEA_Y + 60 + 40 * ((x * 7) % 5)
            xx = (x + t * 20) % 1600
            d.line([(xx - 30, y), (xx + 30, y)], fill=(255, 255, 255, 140), width=5)
        # the hammock swaying
        sw = 22 * math.sin(t * 0.9)
        lx, ly = 320, 860
        rx, ry = 1290, 850
        sag = 300
        # ropes from the trunks to the hammock ends
        lex, ley = lx + 120 + sw * 0.3, ly + 60
        rex, rey = rx - 120 + sw * 0.3, ry + 60
        for k in range(5):
            d.line([(lx, ly), (lex, ley - 40 + k * 20)], fill=(120, 96, 70), width=4)
            d.line([(rx, ry), (rex, rey - 40 + k * 20)], fill=(120, 96, 70), width=4)
        d.rounded_rectangle([lx - 20, ly - 24, lx + 20, ly + 24], 10, fill=(120, 96, 70), outline=INK, width=4)
        d.rounded_rectangle([rx - 20, ry - 24, rx + 20, ry + 24], 10, fill=(120, 96, 70), outline=INK, width=4)
        # stripes: each a band between two curves (upper edge and lower edge of the fabric)
        n = 40
        top, bot = [], []
        for k in range(n + 1):
            q = k / n
            x = lex + (rex - lex) * q
            base_y = ley + (rey - ley) * q
            dip = sag * 4 * q * (1 - q)
            top.append((x + sw * 4 * q * (1 - q), base_y + dip - 50 * math.sin(math.pi * q) - 40))
            bot.append((x + sw * 4 * q * (1 - q), base_y + dip + 30 * math.sin(math.pi * q) + 40))
        ns = 12
        for s in range(ns):
            u0, u1 = s / ns, (s + 1) / ns
            band = []
            for k in range(n + 1):
                band.append((top[k][0], top[k][1] + (bot[k][1] - top[k][1]) * u0))
            for k in range(n, -1, -1):
                band.append((top[k][0], top[k][1] + (bot[k][1] - top[k][1]) * u1))
            d.polygon(band, fill=STRIPES[s % len(STRIPES)])
        d.line(top, fill=INK, width=7)
        d.line(bot, fill=INK, width=7)
        d.line([top[0], bot[0]], fill=INK, width=7)
        d.line([top[-1], bot[-1]], fill=INK, width=7)
        # a pillow and a book resting in it
        mx, my = top[8][0], (top[8][1] + bot[8][1]) / 2
        d.rounded_rectangle([mx - 70, my - 60, mx + 50, my + 10], 26, fill=(250, 250, 240), outline=INK, width=5)
        bx, by = top[26][0], (top[26][1] + bot[26][1]) / 2 - 10
        d.polygon([(bx - 70, by), (bx, by - 30), (bx + 70, by), (bx, by + 16)], fill=(70, 120, 190), outline=INK)
        d.line([(bx, by - 30), (bx, by + 16)], fill=INK, width=4)
        # fringe
        for k in range(2, n - 1, 2):
            x, y = bot[k]
            fx = 6 * math.sin(t * 2 + k)
            d.line([(x, y), (x + fx, y + 34)], fill=(236, 96, 80), width=5)
        # palm crowns, fronds moving in the breeze
        for top_pt, a, L, ph in self.leaves:
            x, y = top_pt
            aa = a + 0.06 * math.sin(t * 0.8 + ph)
            self.leaf(d, x, y, aa, L, 80 + 20 * math.sin(t * 1.1 + ph))
        for top_pt in (self.left_top, self.right_top):
            x, y = top_pt
            for ox, oy in [(-24, 20), (20, 24), (0, 38)]:
                ell(d, x + ox, y + oy, 26, 26, (120, 86, 50), INK, 4)
        # a seagull gliding across
        p = (t * 0.03) % 1.0
        gx = -150 + p * 1900
        gy = 300 + 40 * math.sin(t * 0.5)
        fl = 14 * math.sin(t * 2.2)
        d.line([(gx - 60, gy - 10 - fl), (gx - 26, gy - 18 - fl * 0.5), (gx, gy)], fill=INK, width=8)
        d.line([(gx, gy), (gx + 26, gy - 18 - fl * 0.5), (gx + 60, gy - 10 - fl)], fill=INK, width=8)
        return img
