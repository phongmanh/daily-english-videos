"""Scene for: silky. A fluffy cat curled up asleep on a silky purple cushion by a window, with a silk ribbon rippling in the breeze, soft curtains flowing and gentle light."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (70, 50, 70)
SEAT_Y = 1120
WX0, WY0, WX1, WY1 = 300, 160, 1300, 860


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


class Silky:
    WORD = "silky"

    def __init__(self):
        random.seed(6161)
        img = vgrad(S, S, [(0, (246, 232, 240)), (1, (236, 220, 232))])
        d = ImageDraw.Draw(img, "RGBA")
        # soft damask-like pattern
        for y in range(60, SEAT_Y, 140):
            for x in range(60 + 70 * ((y // 140) % 2), 1600, 140):
                d.polygon([(x, y - 22), (x + 14, y), (x, y + 22), (x - 14, y)], fill=(236, 214, 230))
                ell(d, x, y, 5, 5, (246, 232, 240))
        # garden view through the window
        sky = vgrad(WX1 - WX0, WY1 - WY0, [(0, (180, 214, 240)), (0.7, (236, 244, 246)), (1, (236, 244, 246))])
        img.paste(sky, (WX0, WY0))
        d = ImageDraw.Draw(img, "RGBA")
        d.polygon([(WX0, 700), (560, 640), (820, 690), (1080, 630), (WX1, 670), (WX1, WY1), (WX0, WY1)], fill=(170, 210, 150))
        for x in range(WX0 + 60, WX1, 140):
            ell(d, x, 720, 60, 46, (200, 170, 220), (150, 120, 180), 3)
            ell(d, x + 40, 760, 46, 36, (250, 200, 220), (200, 140, 170), 3)
        d.rectangle([WX0, WY0, WX1, WY1], outline=(252, 248, 250), width=26)
        d.line([((WX0 + WX1) / 2, WY0), ((WX0 + WX1) / 2, WY1)], fill=(252, 248, 250), width=20)
        d.rectangle([WX0 - 14, WY0 - 14, WX1 + 14, WY1 + 14], outline=INK, width=4)
        d.rectangle([100, 100, 1500, 122], fill=(200, 170, 120), outline=INK, width=3)
        # window seat
        d.rectangle([0, SEAT_Y, 1600, 1600], fill=(200, 160, 196))
        for x in range(0, 1600, 160):
            d.rounded_rectangle([x + 20, SEAT_Y + 80, x + 140, 1560], 14, outline=(176, 136, 172), width=6)
        d.rounded_rectangle([40, SEAT_Y - 60, 1560, SEAT_Y + 40], 30, fill=(250, 244, 240), outline=INK, width=5)
        # the silky cushion: shiny highlights and tassels
        cx, cy = 760, SEAT_Y - 90
        d.rounded_rectangle([cx - 340, cy - 90, cx + 340, cy + 80], 80, fill=(150, 90, 180), outline=INK, width=6)
        for k in range(4):
            d.arc([cx - 300 + k * 30, cy - 80 + k * 6, cx + 200 - k * 20, cy + 40 - k * 6], 190, 320, fill=(200, 150, 230), width=10 - k * 2)
        d.arc([cx - 100, cy - 20, cx + 320, cy + 70], 200, 330, fill=(190, 140, 220), width=8)
        for x in (cx - 340, cx + 340):
            for k in range(5):
                d.line([(x, cy - 60 + k * 30), (x + (-24 if x < cx else 24), cy - 50 + k * 30)], fill=(250, 200, 90), width=6)
        self.cushion = (cx, cy)
        # a vase of lavender and a small book
        d.polygon([(1250, SEAT_Y - 60), (1350, SEAT_Y - 60), (1330, SEAT_Y - 200), (1270, SEAT_Y - 200)], fill=(200, 220, 240), outline=INK)
        for k in range(5):
            x = 1270 + k * 15
            d.line([(1300, SEAT_Y - 200), (x - 20, SEAT_Y - 380)], fill=(90, 140, 80), width=4)
            for j in range(6):
                ell(d, x - 20 + (j % 2) * 6 - 3, SEAT_Y - 380 + j * 14, 7, 8, (160, 120, 210))
        d.polygon([(200, SEAT_Y - 60), (440, SEAT_Y - 60), (450, SEAT_Y - 100), (210, SEAT_Y - 100)], fill=(120, 160, 200), outline=INK)
        d.polygon([(210, SEAT_Y - 100), (450, SEAT_Y - 100), (450, SEAT_Y - 116), (210, SEAT_Y - 116)], fill=(250, 246, 236), outline=INK)
        # a soft throw blanket hanging over the front of the seat, and a toy ball on the floor
        pts = [(880, SEAT_Y + 30)] + [(880 + k * 50, SEAT_Y + 30) for k in range(1, 11)] + [(1400, 1440)] + [(1400 - k * 52, 1440 + 20 * math.sin(k * 1.3)) for k in range(1, 10)] + [(900, 1430)]
        d.polygon(pts, fill=(250, 236, 200), outline=INK)
        for k in range(1, 5):
            y = SEAT_Y + 30 + k * 64
            d.line([(880 + k * 4, y), (1400 - k * 2, y)], fill=(230, 150, 170), width=10)
        for k in range(11):
            x = 904 + k * 48
            d.line([(x, 1436 + 10 * math.sin(k)), (x, 1476 + 10 * math.sin(k))], fill=(230, 150, 170), width=5)
        ell(d, 420, 1480, 60, 60, (250, 200, 90), INK, 5)
        d.arc([370, 1430, 470, 1530], 200, 340, fill=(230, 120, 80), width=8)
        d.arc([370, 1440, 470, 1540], 20, 160, fill=(230, 120, 80), width=8)
        self.base = img

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # curtains flowing gently in the breeze
        for x0, sgn in ((WX0 - 30, 1), (WX1 + 30, -1)):
            pts = [(x0 - sgn * 160, 110)]
            for k in range(13):
                y = 110 + k * 70
                pts.append((x0 + sgn * (40 + 30 * math.sin(y / 90 + t * 0.9)), y))
            pts.append((x0 - sgn * 160, 110 + 12 * 70))
            d.polygon(pts, fill=(250, 220, 236, 235), outline=INK)
            for k in range(3):
                xx = x0 - sgn * (120 - k * 50)
                d.line([(xx + 10 * math.sin(t + k), 120), (xx + 14 * math.sin(t * 0.9 + k), 940)], fill=(255, 236, 246), width=6)
        # a silk ribbon rippling from the window latch
        pts = []
        for k in range(20):
            q = k / 19
            pts.append((800 + q * 380, 300 + q * 160 + 30 * math.sin(q * 6 - t * 2.2) * q))
        top = [(x, y - 14) for x, y in pts]
        bot = [(x, y + 14) for x, y in pts[::-1]]
        d.polygon(top + bot, fill=(240, 120, 160), outline=INK)
        d.line([(x, y - 4) for x, y in pts], fill=(255, 190, 210), width=4)
        ell(d, 800, 300, 18, 18, (240, 120, 160), INK, 3)
        # the cat curled asleep, breathing slowly (seen from behind, no face)
        cx, cy = self.cushion
        cx -= 20
        cy -= 100
        b = 1 + 0.03 * math.sin(t * 1.1)
        fur = (250, 250, 246)
        ell(d, cx, cy, 200 * b, 110 * b, fur, INK, 6)
        for k in range(5):
            d.arc([cx - 160 + k * 60, cy - 90, cx - 80 + k * 60, cy - 30], 200, 330, fill=(220, 220, 226), width=7)
        ell(d, cx - 170, cy - 40, 80, 70, fur, INK, 6)
        d.polygon([(cx - 230, cy - 80), (cx - 220, cy - 150), (cx - 180, cy - 100)], fill=fur, outline=INK)
        d.polygon([(cx - 150, cy - 102), (cx - 120, cy - 156), (cx - 106, cy - 86)], fill=fur, outline=INK)
        d.polygon([(cx - 220, cy - 92), (cx - 214, cy - 132), (cx - 192, cy - 102)], fill=(250, 200, 210))
        tail = [(cx + 180 + 40 * math.cos(q / 4), cy + 30 + 60 * math.sin(q / 4 + 0.08 * math.sin(t * 0.8))) for q in range(12)]
        tail += [(cx + 40 - q * 16, cy + 100 - q * 2) for q in range(8)]
        d.line(tail, fill=INK, width=44)
        d.line(tail, fill=fur, width=34)
        # a shimmer sliding across the cushion's silk
        p = (t * 0.2) % 1.0
        sx = self.cushion[0] - 320 + p * 640
        d.line([(sx - 30, self.cushion[1] + 60), (sx + 30, self.cushion[1] - 20)], fill=(255, 255, 255, int(150 * math.sin(p * math.pi))), width=10)
        return img
