"""Scene for: tangy. A glass pitcher of lemonade on a picnic table with lemon slices, ice cubes, a striped straw and fresh lemons, with bubbles rising and leaves swaying above."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (70, 66, 40)
TABLE_Y = 1080
PX, PY = 720, 1060  # pitcher bottom center


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def lemon_slice(d, x, y, r, fill_a=255):
    ell(d, x, y, r, r, (250, 220, 60, fill_a), INK, 4)
    ell(d, x, y, r * 0.84, r * 0.84, (255, 246, 190, fill_a))
    for k in range(8):
        a = k * math.pi / 4
        d.pieslice([x - r * 0.76, y - r * 0.76, x + r * 0.76, y + r * 0.76], math.degrees(a) + 4, math.degrees(a) + 41, fill=(252, 226, 90, fill_a))


def lemon(d, x, y, r, a):
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for k in range(32):
        q = k * 2 * math.pi / 32
        rr = r * (1 + 0.18 * abs(math.cos(q)) ** 6)
        px, py = rr * 1.25 * math.cos(q), rr * math.sin(q)
        pts.append((x + px * ca - py * sa, y + px * sa + py * ca))
    d.polygon(pts, fill=(250, 214, 50), outline=INK)
    ell(d, x - r * 0.3 * ca, y - r * 0.4, r * 0.3, r * 0.16, (255, 240, 160))


class Tangy:
    WORD = "tangy"

    def __init__(self):
        random.seed(9753)
        img = vgrad(S, S, [(0, (150, 210, 236)), (0.6, (230, 246, 230)), (1, (230, 246, 230))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 260 * (1 - k / 10)
            d.ellipse([1240 - rr, 380 - rr, 1240 + rr, 380 + rr], fill=(255, 250, 210, 22))
        ell(d, 1240, 380, 80, 80, (255, 244, 180))
        for cx, cy, sc in [(300, 400, 0.9), (760, 300, 0.7)]:
            for ox, oy, r in [(-80, 10, 50), (0, -20, 74), (80, 10, 56), (0, 22, 52)]:
                d.ellipse([cx + (ox - r) * sc, cy + (oy - r) * sc, cx + (ox + r) * sc, cy + (oy + r) * sc], fill=(255, 255, 255, 230))
        # garden behind: hedge and flowers
        d.polygon([(0, TABLE_Y)] + [(x, 760 - 40 * math.sin(x / 140)) for x in range(0, 1601, 40)] + [(1600, TABLE_Y)], fill=(120, 180, 96))
        for x in range(0, 1600, 90):
            ell(d, x + 30, 780 - 40 * math.sin((x + 30) / 140), 70, 50, (100, 164, 84), (70, 130, 60), 3)
        for _ in range(30):
            ell(d, random.uniform(0, 1600), random.uniform(800, 1000), 9, 9, random.choice([(255, 255, 255), (250, 120, 140), (250, 220, 90)]))
        # table with a striped cloth
        d.rectangle([0, TABLE_Y, 1600, 1600], fill=(250, 250, 246))
        for x in range(0, 1600, 120):
            d.rectangle([x, TABLE_Y, x + 60, 1600], fill=(130, 200, 150))
        d.line([(0, TABLE_Y), (1600, TABLE_Y)], fill=INK, width=5)
        # lemons and a cutting board
        d.rounded_rectangle([1000, 1200, 1460, 1420], 30, fill=(214, 160, 100), outline=INK, width=5)
        ell(d, 1430, 1310, 16, 16, (250, 250, 246), INK, 3)
        lemon(d, 1120, 1300, 70, 0.3)
        d.chord([1220, 1250, 1360, 1390], 90, 270, fill=(250, 214, 50), outline=INK, width=4)
        lemon_slice(d, 1290, 1320, 66)
        lemon(d, 300, 1260, 80, -0.4)
        lemon(d, 200, 1420, 74, 0.2)
        for x, y in ((440, 1450), (560, 1500)):
            ell(d, x, y, 34, 18, (110, 170, 80), (60, 110, 50), 3)
        # a full glass on the right
        gx, gy = 1260, 1120
        self.glass = (gx, gy)
        # shadows
        ell(d, PX + 20, PY + 20, 240, 40, (60, 110, 60, 60))
        ell(d, gx + 10, gy + 14, 110, 20, (60, 110, 60, 60))
        self.base = img
        self.bubbles = [(random.uniform(-150, 150), random.uniform(0, 1), random.uniform(0.15, 0.3)) for _ in range(18)]
        self.gbubbles = [(random.uniform(-60, 60), random.uniform(0, 1), random.uniform(0.15, 0.3)) for _ in range(8)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # leaves of a tree swaying at the top
        for k in range(14):
            x = -40 + k * 130
            y = 40 + 50 * math.sin(k * 1.7) + 8 * math.sin(t * 0.8 + k)
            ell(d, x + 6 * math.sin(t * 0.7 + k), y, 110, 80, (110, 176, 90), (70, 130, 60), 3)
        # pitcher: lemonade inside a glass jug
        top = PY - 520
        body = [(PX - 200, PY), (PX + 200, PY), (PX + 210, top + 40), (PX + 180, top), (PX - 210, top), (PX - 220, top + 40)]
        d.polygon(body, fill=(240, 248, 250, 160), outline=INK)
        lvl = top + 120 + 6 * math.sin(t * 0.8)
        d.polygon([(PX - 194, PY - 8), (PX + 194, PY - 8), (PX + 204, lvl), (PX - 206, lvl)], fill=(252, 232, 100, 230))
        d.line([(PX - 206, lvl), (PX + 204, lvl)], fill=(255, 250, 200), width=6)
        # handle
        d.arc([PX + 150, top + 60, PX + 340, PY - 140], 270, 90, fill=INK, width=30)
        d.arc([PX + 150, top + 60, PX + 340, PY - 140], 270, 90, fill=(230, 244, 248), width=20)
        # lemon slices and ice inside, bobbing
        for k, (dx, dy) in enumerate([(-90, 200), (80, 300), (-40, 380)]):
            lemon_slice(d, PX + dx + 6 * math.sin(t + k), lvl + dy - 120 + 8 * math.sin(t * 0.9 + k), 60, 230)
        for k, (dx, dy) in enumerate([(-120, 40), (40, 30), (130, 70), (-20, 90)]):
            x, y = PX + dx + 5 * math.sin(t * 1.1 + k), lvl + dy + 5 * math.cos(t + k)
            d.rounded_rectangle([x - 40, y - 34, x + 40, y + 34], 12, fill=(240, 250, 255, 200), outline=(170, 200, 220), width=3)
            d.line([(x - 24, y - 18), (x - 6, y - 24)], fill=(255, 255, 255), width=4)
        # bubbles rising
        for x0, p0, sp in self.bubbles:
            p = (p0 + t * sp) % 1.0
            y = PY - 20 - p * (PY - 20 - lvl)
            ell(d, PX + x0 + 6 * math.sin(t * 2 + x0), y, 7, 7, None, (255, 255, 240, 220), 3)
        # glass shine
        d.line([(PX - 170, top + 60), (PX - 160, PY - 60)], fill=(255, 255, 255, 180), width=12)
        d.polygon(body, outline=INK)
        d.line([(PX - 210, top), (PX + 180, top)], fill=INK, width=6)
        # the glass of lemonade with a straw and a slice on the rim
        gx, gy = self.glass
        gt = gy - 300
        d.polygon([(gx - 90, gt), (gx + 90, gt), (gx + 74, gy), (gx - 74, gy)], fill=(240, 248, 250, 160), outline=INK)
        gl = gt + 50 + 4 * math.sin(t * 0.8 + 1)
        d.polygon([(gx - 84, gl), (gx + 84, gl), (gx + 70, gy - 6), (gx - 70, gy - 6)], fill=(252, 232, 100, 230))
        for x0, p0, sp in self.gbubbles:
            p = (p0 + t * sp) % 1.0
            y = gy - 10 - p * (gy - 10 - gl)
            ell(d, gx + x0, y, 5, 5, None, (255, 255, 240, 220), 2)
        sx = gx + 20 + 6 * math.sin(t * 0.5)
        for k in range(8):
            y0 = gt - 140 + k * 40
            col = (240, 90, 90) if k % 2 == 0 else (255, 255, 255)
            d.line([(sx - k * 4, y0), (sx - k * 4 - 4, y0 + 40)], fill=col, width=18)
        d.line([(sx, gt - 140), (sx - 34, gt + 180)], fill=INK, width=2)
        lemon_slice(d, gx - 90, gt + 10, 56)
        return img
