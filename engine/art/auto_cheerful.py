"""Scene for: cheerful. A bright, cheerful kitchen window with sunflowers in a jar, colorful bunting swaying, a yellow teapot and a little bird hopping on the sill in the morning sun."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (70, 54, 40)
FLAGS = [(240, 90, 90), (250, 190, 60), (90, 180, 220), (120, 200, 120), (240, 140, 190), (170, 130, 220)]
SILL_Y = 1080


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def sunflower(d, x, y, r, a):
    for k in range(14):
        ang = a + k * 2 * math.pi / 14
        px, py = x + r * 0.95 * math.cos(ang), y + r * 0.95 * math.sin(ang)
        d.polygon([(x + r * 0.45 * math.cos(ang - 0.22), y + r * 0.45 * math.sin(ang - 0.22)), (px, py),
                   (x + r * 0.45 * math.cos(ang + 0.22), y + r * 0.45 * math.sin(ang + 0.22))], fill=(252, 200, 40), outline=(200, 140, 20))
    ell(d, x, y, r * 0.48, r * 0.48, (120, 74, 40), INK, 4)
    for k in range(10):
        ang = k * 2.4
        rr = r * 0.32 * math.sqrt(k / 10)
        ell(d, x + rr * math.cos(ang), y + rr * math.sin(ang), 4, 4, (170, 110, 60))


class Cheerful:
    WORD = "cheerful"

    def __init__(self):
        random.seed(8642)
        img = vgrad(S, S, [(0, (255, 244, 210)), (1, (252, 232, 190))])
        d = ImageDraw.Draw(img, "RGBA")
        # polka dot wallpaper
        for y in range(40, SILL_Y, 110):
            for x in range(40 + 55 * ((y // 110) % 2), 1600, 110):
                ell(d, x, y, 12, 12, (252, 222, 170))
        # big window with a sunny garden outside
        wx0, wx1, wy0 = 300, 1300, 260
        d.rounded_rectangle([wx0 - 30, wy0 - 30, wx1 + 30, SILL_Y], 30, fill=(255, 255, 250), outline=INK, width=6)
        sky = vgrad(wx1 - wx0, SILL_Y - 30 - wy0, [(0, (140, 206, 244)), (1, (220, 240, 250))])
        img.paste(sky, (wx0, wy0))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(8):
            rr = 220 * (1 - k / 8)
            d.ellipse([1080 - rr, 420 - rr, 1080 + rr, 420 + rr], fill=(255, 250, 210, 30))
        ell(d, 1080, 420, 80, 80, (255, 246, 190))
        d.polygon([(wx0, 860), (500, 780), (720, 840), (950, 760), (wx1, 820), (wx1, SILL_Y - 30), (wx0, SILL_Y - 30)], fill=(140, 200, 120))
        d.polygon([(wx0, 940), (600, 880), (900, 930), (wx1, 890), (wx1, SILL_Y - 30), (wx0, SILL_Y - 30)], fill=(116, 182, 100))
        for x in range(wx0 + 30, wx1, 90):
            ell(d, x, 960 + 20 * math.sin(x), 10, 10, random.choice([(255, 255, 255), (250, 120, 140), (250, 220, 90)]))
        # window frame bars
        d.rectangle([wx0, wy0, wx1, SILL_Y - 30], outline=INK, width=6)
        d.line([((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, SILL_Y - 30)], fill=(255, 255, 250), width=24)
        d.line([(wx0, 640), (wx1, 640)], fill=(255, 255, 250), width=24)
        # curtains tied back
        for x0, sgn in ((wx0 - 40, 1), (wx1 + 40, -1)):
            pts = [(x0 - sgn * 120, 180), (x0 + sgn * 40, 180), (x0 + sgn * 70, 600), (x0 + sgn * 10, 700), (x0 + sgn * 60, 1000), (x0 - sgn * 120, 1000)]
            d.polygon(pts, fill=(250, 150, 130), outline=INK)
            for k in range(3):
                d.line([(x0 - sgn * (90 - k * 40), 190), (x0 - sgn * (90 - k * 40), 990)], fill=(255, 190, 170), width=6)
            d.rounded_rectangle([x0 - 20, 680, x0 + 20, 740], 10, fill=(250, 200, 60), outline=INK, width=4)
        d.rectangle([wx0 - 200, 160, wx1 + 200, 184], fill=(190, 130, 80), outline=INK, width=4)
        # sill and counter
        d.rectangle([0, SILL_Y, 1600, 1600], fill=(120, 196, 200))
        for x in range(0, 1600, 100):
            d.rectangle([x, SILL_Y, x + 50, 1600], fill=(140, 210, 212))
        d.rectangle([0, SILL_Y - 10, 1600, SILL_Y + 40], fill=(255, 255, 250), outline=INK, width=5)
        # jar of sunflowers (left of center)
        jx, jy = 600, SILL_Y - 10
        self.stems = []
        for k, (ox, h, a) in enumerate([(-80, 420, -0.3), (0, 500, 0.0), (90, 400, 0.3), (-30, 320, -0.1), (50, 330, 0.15)]):
            self.stems.append((jx + ox * 0.3, jy - 160, jx + ox + h * math.sin(a), jy - 160 - h * math.cos(a), k))
        d.rounded_rectangle([jx - 110, jy - 230, jx + 110, jy], 30, fill=(200, 230, 240, 200), outline=INK, width=5)
        d.rectangle([jx - 104, jy - 120, jx + 104, jy - 10], fill=(160, 210, 230, 180))
        d.rectangle([jx - 116, jy - 250, jx + 116, jy - 220], fill=(240, 90, 90), outline=INK, width=4)
        # yellow teapot and cups (right)
        tx, ty = 1040, SILL_Y - 10
        ell(d, tx, ty - 110, 130, 110, (252, 210, 70), INK, 6)
        d.polygon([(tx + 120, ty - 120), (tx + 220, ty - 200), (tx + 236, ty - 186), (tx + 130, ty - 70)], fill=(252, 210, 70), outline=INK)
        d.arc([tx - 210, ty - 190, tx - 90, ty - 50], 90, 270, fill=INK, width=18)
        d.arc([tx - 210, ty - 190, tx - 90, ty - 50], 90, 270, fill=(252, 210, 70), width=10)
        ell(d, tx, ty - 214, 60, 18, (252, 210, 70), INK, 5)
        ell(d, tx, ty - 236, 20, 16, (240, 90, 90), INK, 4)
        for k in range(5):
            ell(d, tx - 80 + k * 40, ty - 110, 14, 14, (255, 255, 255))
        self.spout = (tx + 230, ty - 200)
        for cx, col in ((1260, (240, 140, 190)), (1380, (90, 180, 220))):
            d.chord([cx - 50, ty - 90, cx + 50, ty + 10], 0, 180, fill=col, outline=INK, width=4)
            d.rectangle([cx - 50, ty - 50, cx + 50, ty - 40], fill=col)
            ell(d, cx, ty - 40, 50, 12, (150, 90, 50), INK, 3)
        # checked cloth on the counter, with fruit and cookies
        d.rectangle([0, SILL_Y + 40, 1600, 1600], fill=(255, 250, 240))
        for x in range(0, 1600, 70):
            d.rectangle([x, SILL_Y + 40, x + 35, 1600], fill=(250, 170, 160, 120))
        for y in range(SILL_Y + 40, 1600, 70):
            d.rectangle([0, y, 1600, y + 35], fill=(250, 170, 160, 120))
        d.line([(0, SILL_Y + 40), (1600, SILL_Y + 40)], fill=INK, width=4)
        ox, oy = 420, 1330
        for k, (dx, dy) in enumerate([(-70, -30), (0, -50), (70, -30), (-35, -80), (35, -80)]):
            ell(d, ox + dx, oy + dy, 48, 48, (250, 150, 40), INK, 4)
            ell(d, ox + dx - 14, oy + dy - 16, 10, 7, (255, 200, 120))
        d.chord([ox - 170, oy - 120, ox + 170, oy + 120], 0, 180, fill=(90, 180, 220), outline=INK, width=5)
        d.arc([ox - 130, oy - 40, ox + 130, oy + 90], 30, 150, fill=(255, 255, 255), width=6)
        ell(d, 1180, 1380, 200, 50, (255, 255, 255), INK, 5)
        for k, (dx, dy) in enumerate([(-100, -20), (0, -30), (100, -20), (-50, -60), (50, -60)]):
            ell(d, 1180 + dx, 1380 + dy, 54, 26, (214, 160, 90), INK, 4)
            for j in range(3):
                ell(d, 1180 + dx - 20 + j * 20, 1380 + dy - 4 + (j % 2) * 8, 5, 4, (110, 66, 40))
        self.base = img

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # bunting swaying across the top of the window
        sw = 14 * math.sin(t * 0.8)
        pts = []
        for k in range(23):
            q = k / 22
            pts.append((180 + 1240 * q, 240 + 120 * math.sin(math.pi * q) + sw * math.sin(math.pi * q)))
        d.line(pts, fill=INK, width=4)
        for k in range(1, 22, 2):
            x0, y0 = pts[k - 1]
            x1, y1 = pts[k + 1]
            wv = 6 * math.sin(t * 1.6 + k)
            d.polygon([(x0, y0), (x1, y1), ((x0 + x1) / 2 + wv, (y0 + y1) / 2 + 90)], fill=FLAGS[(k // 2) % len(FLAGS)], outline=INK)
        # sunflowers nodding gently
        for x0, y0, x1, y1, k in self.stems:
            nod = 10 * math.sin(t * 0.9 + k)
            d.line([(x0, y0 + 140), (x0 + (x1 - x0) * 0.5, y0 + (y1 - y0) * 0.5), (x1 + nod, y1)], fill=(80, 140, 60), width=10)
            ell(d, x0 + (x1 - x0) * 0.5 + 30, y0 + (y1 - y0) * 0.5, 34, 16, (100, 170, 70), (60, 110, 50), 3)
            sunflower(d, x1 + nod, y1, 70 if k < 3 else 54, t * 0.1 + k)
        # steam from the teapot
        x, y = self.spout
        for k in range(2):
            p = [(x + 10 * k + 12 * math.sin(t * 1.3 + q / 5 + k), y - 10 - q * 9) for q in range(12)]
            d.line(p, fill=(255, 255, 255, 200), width=6)
        # a little bird hopping along the sill
        p = (t * 0.06) % 1.0
        bx = 220 + 1160 * (0.5 - 0.5 * math.cos(2 * math.pi * p))
        face = 1 if math.sin(2 * math.pi * p) > 0 else -1
        hop = abs(math.sin(t * 3.2)) * 30
        by = SILL_Y - 40 - hop
        d.polygon([(bx - face * 40, by), (bx - face * 90, by - 26), (bx - face * 84, by + 10)], fill=(90, 150, 220), outline=INK)
        ell(d, bx, by, 46, 38, (90, 150, 220), INK, 4)
        ell(d, bx + face * 10, by + 10, 28, 20, (250, 240, 220))
        ell(d, bx + face * 34, by - 30, 26, 24, (90, 150, 220), INK, 4)
        ell(d, bx + face * 42, by - 34, 5, 5, INK)
        d.polygon([(bx + face * 56, by - 34), (bx + face * 76, by - 28), (bx + face * 56, by - 22)], fill=(250, 170, 60), outline=INK)
        for fx in (bx - 10, bx + 10):
            d.line([(fx, by + 34), (fx, by + 40 + hop * 0.6)], fill=(230, 140, 60), width=4)
        return img
