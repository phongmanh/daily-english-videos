"""Scene for: peek. A fluffy kitten peeking out of an open gift box on a soft rug, ears and paws popping up over the edge, with ribbons, a ball of yarn rolling and fairy lights twinkling."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (70, 48, 50)
FLOOR_Y = 1060
BX, BTOP = 800, 1000  # box center and top edge
LIGHTS = [(250, 90, 90), (250, 200, 60), (100, 200, 120), (90, 160, 240), (240, 140, 210)]


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


class Peek:
    WORD = "peek"

    def __init__(self):
        random.seed(3344)
        img = vgrad(S, S, [(0, (250, 234, 220)), (1, (244, 222, 206))])
        d = ImageDraw.Draw(img, "RGBA")
        # soft wallpaper with little stars
        for y in range(60, FLOOR_Y, 120):
            for x in range(60 + 60 * ((y // 120) % 2), 1600, 120):
                pts = []
                for k in range(10):
                    r = 12 if k % 2 == 0 else 5
                    a = -math.pi / 2 + k * math.pi / 5
                    pts.append((x + r * math.cos(a), y + r * math.sin(a)))
                d.polygon(pts, fill=(246, 214, 190))
        # floor and round rug
        d.rectangle([0, FLOOR_Y, 1600, 1600], fill=(196, 150, 110))
        for y in range(FLOOR_Y + 70, 1600, 70):
            d.line([(0, y), (1600, y)], fill=(170, 124, 88), width=4)
        ell(d, 800, 1360, 640, 170, (150, 190, 220), INK, 5)
        ell(d, 800, 1360, 540, 140, (240, 236, 226))
        ell(d, 800, 1360, 440, 112, (150, 190, 220))
        # a little tree in a pot on the right, and a window on the left
        d.rounded_rectangle([120, 220, 520, 700], 20, fill=(250, 246, 236), outline=INK, width=6)
        d.rectangle([150, 250, 490, 670], fill=(110, 130, 190))
        ell(d, 410, 340, 40, 40, (255, 248, 220))
        for _ in range(30):
            ell(d, random.uniform(160, 480), random.uniform(260, 660), 4, 4, (255, 255, 255, 220))
        d.line([(320, 250), (320, 670)], fill=(250, 246, 236), width=14)
        d.line([(150, 460), (490, 460)], fill=(250, 246, 236), width=14)
        tx = 1340
        d.polygon([(tx - 80, FLOOR_Y + 40), (tx + 80, FLOOR_Y + 40), (tx + 64, FLOOR_Y - 80), (tx - 64, FLOOR_Y - 80)], fill=(200, 80, 70), outline=INK)
        d.rectangle([tx - 14, FLOOR_Y - 140, tx + 14, FLOOR_Y - 80], fill=(120, 80, 56))
        for k in range(4):
            w, yb = 200 - k * 40, FLOOR_Y - 120 - k * 130
            d.polygon([(tx - w, yb), (tx, yb - 200), (tx + w, yb)], fill=(70, 140, 100), outline=INK)
        for k in range(14):
            lvl = k % 4
            yb = FLOOR_Y - 140 - lvl * 130 - random.uniform(10, 60)
            w = (200 - lvl * 40) * (FLOOR_Y - 120 - lvl * 130 - yb) / 200
            ell(d, tx + random.uniform(-0.8, 0.8) * (200 - lvl * 40 - w * 0 ) * 0.5, yb, 16, 16, LIGHTS[k % len(LIGHTS)], INK, 3)
        pts = []
        for k in range(10):
            r = 34 if k % 2 == 0 else 14
            a = -math.pi / 2 + k * math.pi / 5
            pts.append((tx + r * math.cos(a), FLOOR_Y - 640 + r * math.sin(a)))
        d.polygon(pts, fill=(250, 210, 60), outline=INK)
        # the gift box (back part and lid leaning on it)
        d.polygon([(BX - 260, BTOP - 30), (BX + 260, BTOP - 30), (BX + 230, BTOP + 10), (BX - 230, BTOP + 10)], fill=(200, 60, 80), outline=INK)
        # lid on the floor, tilted
        lx, ly = 400, 1250
        d.polygon([(lx - 170, ly - 40), (lx + 170, ly - 80), (lx + 180, ly - 20), (lx - 160, ly + 20)], fill=(230, 80, 100), outline=INK)
        d.polygon([(lx - 20, ly - 56), (lx + 20, ly - 62), (lx + 30, ly + 6), (lx - 10, ly + 12)], fill=(250, 210, 80), outline=INK)
        for s in (-1, 1):
            d.polygon([(lx, ly - 60), (lx + s * 90, ly - 130), (lx + s * 100, ly - 70)], fill=(250, 210, 80), outline=INK)
        ell(d, lx, ly - 66, 24, 20, (250, 210, 80), INK, 4)
        # ribbon curls on the rug
        for k in range(3):
            pts = [(1000 + q * 18, 1450 + 24 * math.sin(q * 0.9 + k)) for q in range(14)]
            d.line(pts, fill=[(250, 210, 80), (120, 180, 230), (240, 140, 200)][k], width=8)
        self.base = img

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # fairy lights twinkling along a string at the top
        pts = [(x, 120 + 50 * math.sin(math.pi * (x % 800) / 800)) for x in range(0, 1601, 40)]
        d.line(pts, fill=(80, 90, 70), width=4)
        for k, (x, y) in enumerate(pts[1::2]):
            on = 0.5 + 0.5 * math.sin(t * 2.2 + k * 1.3)
            col = LIGHTS[k % len(LIGHTS)]
            ell(d, x, y + 22, 26, 26, col + (int(70 * on),))
            ell(d, x, y + 22, 12, 16, col + (int(140 + 115 * on),), INK, 2)
        # the kitten peeking up over the box edge, slowly up and down
        p = 0.5 - 0.5 * math.cos(t * 0.8)
        rise = 20 + 70 * p
        hx, hy = BX, BTOP - rise
        fur = (246, 180, 110)
        for s in (-1, 1):
            tw = 6 * math.sin(t * 3 + s)  # ear twitch
            d.polygon([(hx + s * 40, hy - 60), (hx + s * 110 + tw, hy - 150), (hx + s * 120, hy - 30)], fill=fur, outline=INK)
            d.polygon([(hx + s * 60, hy - 64), (hx + s * 104 + tw, hy - 124), (hx + s * 106, hy - 50)], fill=(250, 200, 200))
        ell(d, hx, hy, 140, 110, fur, INK, 6)
        for k in range(3):
            d.arc([hx - 40 + k * 26, hy - 104, hx - 10 + k * 26, hy - 60], 200, 340, fill=(220, 140, 80), width=7)
        # paws gripping the edge
        for s in (-1, 1):
            ell(d, hx + s * 110, BTOP - 30, 40, 26, fur, INK, 5)
            for k in range(2):
                d.line([(hx + s * 110 - 12 + k * 24, BTOP - 44), (hx + s * 110 - 12 + k * 24, BTOP - 22)], fill=INK, width=3)
        # front of the box covers the lower body
        d.rectangle([BX - 240, BTOP - 10, BX + 240, BTOP + 330], fill=(220, 70, 90), outline=INK, width=6)
        d.rectangle([BX - 30, BTOP - 10, BX + 30, BTOP + 330], fill=(250, 210, 80), outline=INK, width=4)
        for k in range(5):
            ell(d, BX - 170 + k * 85 if k != 2 else BX - 120, BTOP + 120 + 70 * (k % 2), 14, 14, (255, 236, 236))
        d.rectangle([BX - 250, BTOP - 30, BX + 250, BTOP - 4], fill=(240, 90, 110), outline=INK, width=5)
        # the ball of yarn rolling back and forth
        q = math.sin(t * 0.5)
        yx = 1150 + 120 * q
        yy = 1330
        rot = q * 3
        ell(d, yx, yy, 70, 70, (120, 170, 230), INK, 5)
        for k in range(4):
            a = rot + k * 0.8
            d.arc([yx - 60, yy - 60 + k * 6, yx + 60, yy + 60 - k * 6], math.degrees(a), math.degrees(a) + 150, fill=(80, 130, 200), width=5)
        d.line([(yx - 60, yy + 30)] + [(yx - 60 - j * 30, yy + 50 + 10 * math.sin(j + t)) for j in range(1, 6)], fill=(120, 170, 230), width=5)
        return img
