"""Scene for: lullaby. A quiet nursery at night with a music box slowly turning, a mobile of moons and stars swaying above a crib, soft music notes floating and the moon glowing through the window."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (50, 46, 80)
FLOOR_Y = 1200


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def star(d, x, y, r, col, outline=None):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col, outline=outline)


def moon(d, x, y, r, col, bg, outline=None):
    ell(d, x, y, r, r, col, outline, 3 if outline else 0)
    ell(d, x + r * 0.45, y - r * 0.2, r * 0.85, r * 0.85, bg)


class Lullaby:
    WORD = "lullaby"

    def __init__(self):
        random.seed(1111)
        img = vgrad(S, S, [(0, (80, 84, 140)), (1, (120, 116, 170))])
        d = ImageDraw.Draw(img, "RGBA")
        # wallpaper with tiny stars
        for y in range(60, FLOOR_Y, 110):
            for x in range(60 + 55 * ((y // 110) % 2), 1600, 110):
                star(d, x, y, 9, (150, 150, 200))
        # window with the moon
        d.rounded_rectangle([1020, 160, 1460, 640], 200, fill=(40, 46, 96), outline=(240, 236, 250), width=18)
        for _ in range(26):
            ell(d, random.uniform(1080, 1400), random.uniform(220, 600), 3, 3, (255, 255, 240))
        for k in range(8):
            rr = 150 - k * 14
            d.ellipse([1240 - rr, 380 - rr, 1240 + rr, 380 + rr], fill=(255, 250, 210, 14))
        ell(d, 1240, 380, 80, 80, (255, 248, 210))
        ell(d, 1220, 360, 14, 14, (240, 230, 190))
        ell(d, 1266, 406, 10, 10, (240, 230, 190))
        d.line([(1240, 170), (1240, 630)], fill=(240, 236, 250), width=10)
        # curtains
        for x0, sgn in ((1000, 1), (1480, -1)):
            pts = [(x0 - sgn * 60, 120), (x0 + sgn * 50, 120), (x0 + sgn * 20, 700), (x0 - sgn * 60, 700)]
            d.polygon(pts, fill=(200, 180, 230), outline=INK)
        d.rectangle([920, 110, 1560, 130], fill=(230, 220, 250), outline=INK, width=3)
        # floor and rug
        d.rectangle([0, FLOOR_Y, 1600, 1600], fill=(150, 120, 110))
        for y in range(FLOOR_Y + 70, 1600, 70):
            d.line([(0, y), (1600, y)], fill=(130, 100, 92), width=4)
        ell(d, 700, 1420, 560, 120, (220, 200, 230), INK, 4)
        ell(d, 700, 1420, 460, 96, (240, 230, 246))
        # the crib (left of center)
        cx0, cx1, ctop, cbot = 240, 900, 860, 1300
        d.rectangle([cx0, ctop, cx1, ctop + 30], fill=(250, 246, 240), outline=INK, width=4)
        d.rectangle([cx0, cbot - 80, cx1, cbot - 40], fill=(250, 246, 240), outline=INK, width=4)
        for x in range(cx0 + 40, cx1, 50):
            d.rectangle([x - 8, ctop + 30, x + 8, cbot - 80], fill=(250, 246, 240), outline=INK, width=2)
        for x in (cx0, cx1):
            d.rounded_rectangle([x - 20, ctop - 40, x + 20, cbot], 10, fill=(250, 246, 240), outline=INK, width=4)
        # blanket and a plush bunny inside (seen between bars)
        d.polygon([(cx0 + 30, cbot - 90), (cx0 + 60, ctop + 100), (cx1 - 60, ctop + 90), (cx1 - 30, cbot - 90)], fill=(170, 200, 240, 160))
        # mobile hanging from a pole
        d.line([(cx1 - 40, ctop - 40), (cx1 - 40, 420)], fill=(250, 246, 240), width=14)
        d.line([(cx1 - 40, 420), (570, 420)], fill=(250, 246, 240), width=12)
        self.mobile_top = (570, 420)
        # music box on a small table (right)
        tx, ty = 1180, FLOOR_Y + 20
        d.rectangle([tx - 150, ty - 260, tx + 150, ty - 230], fill=(200, 150, 110), outline=INK, width=4)
        for lx in (tx - 130, tx + 110):
            d.rectangle([lx, ty - 230, lx + 20, ty + 40], fill=(180, 130, 94), outline=INK, width=3)
        d.rounded_rectangle([tx - 110, ty - 380, tx + 110, ty - 260], 14, fill=(230, 150, 170), outline=INK, width=5)
        d.rectangle([tx - 110, ty - 340, tx + 110, ty - 320], fill=(250, 210, 100))
        ell(d, tx, ty - 384, 90, 20, (240, 190, 200), INK, 4)
        self.box = (tx, ty - 384)
        # a night lamp glowing on the floor
        for k in range(8):
            rr = 160 - k * 18
            d.ellipse([1420 - rr, 1240 - rr, 1420 + rr, 1240 + rr], fill=(255, 220, 150, 14))
        d.chord([1360, 1180, 1480, 1300], 180, 360, fill=(255, 230, 170), outline=INK, width=4)
        d.rectangle([1380, 1240, 1460, 1290], fill=(200, 160, 200), outline=INK, width=4)
        self.base = img

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # the mobile slowly turning: moons and stars on strings
        mx, my = self.mobile_top
        sw = 0.08 * math.sin(t * 0.5)
        d.line([(mx - 250, my + 40), (mx + 250, my + 40)], fill=(250, 246, 240), width=6)
        d.line([(mx, my), (mx, my + 40)], fill=(250, 246, 240), width=4)
        for k in range(5):
            a = t * 0.35 + k * 2 * math.pi / 5
            ox = 240 * math.cos(a)
            depth = 0.75 + 0.25 * math.sin(a)
            L = 120 + 40 * (k % 2)
            hx = mx + ox
            ex, ey = hx + L * math.sin(sw), my + 40 + L * math.cos(sw)
            d.line([(hx, my + 40), (ex, ey)], fill=(230, 226, 240), width=3)
            col = [(255, 230, 120), (250, 200, 220), (180, 220, 250), (255, 230, 120), (200, 240, 200)][k]
            if k % 2 == 0:
                star(d, ex, ey + 50 * depth, 64 * depth, col, INK)
            else:
                moon(d, ex, ey + 50 * depth, 58 * depth, col, (100, 100, 156), None)
        # the ballerina-free music box: a little spinning star on top
        bx, by = self.box
        a = t * 1.2
        d.line([(bx, by), (bx, by - 70)], fill=(230, 220, 200), width=6)
        w = abs(math.cos(a))
        pts = []
        for k in range(10):
            rr = 50 if k % 2 == 0 else 22
            ang = -math.pi / 2 + k * math.pi / 5
            pts.append((bx + rr * math.cos(ang) * (0.3 + 0.7 * w), by - 110 + rr * math.sin(ang)))
        d.polygon(pts, fill=(255, 220, 90), outline=INK)
        # soft music notes floating up from the box
        for k in range(4):
            p = (t * 0.12 + k / 4) % 1.0
            nx = bx - 60 - 380 * p + 30 * math.sin(t + k)
            ny = by - 160 - p * 360
            al = int(230 * math.sin(p * math.pi))
            ell(d, nx, ny, 18, 13, (255, 246, 220, al))
            d.line([(nx + 16, ny), (nx + 16, ny - 56)], fill=(255, 246, 220, al), width=5)
            d.line([(nx + 16, ny - 56), (nx + 38, ny - 42)], fill=(255, 246, 220, al), width=5)
        # stars twinkling outside
        for k in range(6):
            x, y = 1090 + k * 55, 240 + (k * 97) % 300
            s = max(0.0, math.sin(t * 1.5 + k * 1.9))
            star(d, x, y, 6 + 10 * s, (255, 255, 240, int(255 * s)))
        return img
