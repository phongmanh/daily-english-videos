"""Scene for: savor. A slice of strawberry cake and a cup of hot chocolate on a little table by a window at sunset, with steam curling, a candle flickering and a fork resting on the plate."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (74, 44, 44)
TABLE_Y = 1000
WX0, WY0, WX1, WY1 = 240, 120, 1360, 860


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


class Savor:
    WORD = "savor"

    def __init__(self):
        random.seed(2929)
        img = vgrad(S, S, [(0, (240, 214, 200)), (1, (226, 196, 180))])
        d = ImageDraw.Draw(img, "RGBA")
        # sunset outside the window
        sky = vgrad(WX1 - WX0, WY1 - WY0, [(0, (120, 110, 180)), (0.45, (246, 150, 130)), (0.75, (252, 200, 140)), (1, (252, 214, 160))])
        img.paste(sky, (WX0, WY0))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(8):
            rr = 220 - k * 24
            d.ellipse([800 - rr, 700 - rr, 800 + rr, 700 + rr], fill=(255, 230, 170, 24))
        d.pieslice([700, 620, 900, 820], 180, 360, fill=(255, 220, 150))
        d.polygon([(WX0, 760), (420, 700), (640, 740), (900, 690), (1140, 730), (WX1, 700), (WX1, WY1), (WX0, WY1)], fill=(150, 100, 130))
        d.polygon([(WX0, 820), (600, 790), (1000, 810), (WX1, 790), (WX1, WY1), (WX0, WY1)], fill=(120, 80, 110))
        for cx, cy, w in [(500, 300, 160), (1100, 240, 200), (850, 420, 120)]:
            d.rounded_rectangle([cx - w, cy - 14, cx + w, cy + 14], 14, fill=(255, 200, 190, 200))
        # frame and curtains
        d.rectangle([WX0, WY0, WX1, WY1], outline=(250, 240, 230), width=26)
        d.line([((WX0 + WX1) / 2, WY0), ((WX0 + WX1) / 2, WY1)], fill=(250, 240, 230), width=20)
        d.rectangle([WX0 - 14, WY0 - 14, WX1 + 14, WY1 + 14], outline=INK, width=4)
        for x0, sgn in ((WX0 - 20, 1), (WX1 + 20, -1)):
            pts = [(x0 - sgn * 120, 80), (x0 + sgn * 60, 80), (x0 + sgn * 90, 500), (x0 + sgn * 20, 620), (x0 + sgn * 60, 940), (x0 - sgn * 120, 940)]
            d.polygon(pts, fill=(170, 80, 90), outline=INK)
            for k in range(3):
                d.line([(x0 - sgn * (90 - k * 40), 90), (x0 - sgn * (90 - k * 40), 930)], fill=(196, 100, 110), width=6)
        d.rectangle([80, 66, 1520, 88], fill=(120, 80, 56), outline=INK, width=3)
        # table with a lace cloth
        d.rectangle([0, TABLE_Y, 1600, 1600], fill=(160, 104, 70))
        d.polygon([(100, TABLE_Y + 20), (1500, TABLE_Y + 20), (1580, 1600), (20, 1600)], fill=(252, 246, 236), outline=INK)
        for k in range(30):
            x = 100 + k * 48
            d.arc([x - 24, TABLE_Y + 4, x + 24, TABLE_Y + 36], 0, 180, fill=(230, 210, 200), width=4)
        # plate with a slice of strawberry cake (center-left)
        px, py = 640, 1260
        ell(d, px + 8, py + 14, 260, 70, (150, 110, 100, 80))
        ell(d, px, py, 260, 70, (250, 250, 248), INK, 5)
        ell(d, px, py, 200, 50, (240, 240, 236))
        # cake slice: a wedge seen from the side
        top = [(px - 190, py - 60), (px + 60, py - 110), (px + 170, py - 40)]
        d.polygon([(px - 190, py - 60), (px + 170, py - 40), (px + 170, py + 20), (px - 190, py + 10)], fill=(250, 226, 190), outline=INK)
        d.polygon(top, fill=(255, 250, 244), outline=INK)
        for yy in (py - 30, py - 4):
            d.line([(px - 188, yy), (px + 168, yy + 10)], fill=(240, 130, 150), width=10)
        for k in range(3):
            x = px - 120 + k * 110
            y = py - 86 + (k - 1) * 4 - (20 if k == 1 else 0)
            d.polygon([(x - 26, y), (x + 26, y), (x, y + 40)], fill=(226, 60, 70), outline=INK)
            ell(d, x, y, 26, 14, (226, 60, 70), INK, 3)
            d.polygon([(x - 14, y - 10), (x, y - 2), (x + 14, y - 10), (x, y - 22)], fill=(110, 170, 80), outline=INK)
        # fork resting on the plate
        d.line([(px + 110, py + 30), (px + 300, py + 90)], fill=(190, 190, 200), width=12)
        for k in range(4):
            d.line([(px + 60, py + 12 + k * 6), (px + 112, py + 28 + k * 4)], fill=(190, 190, 200), width=5)
        # mug of hot chocolate with whipped cream (right)
        mx, my = 1080, 1200
        d.rounded_rectangle([mx - 110, my - 200, mx + 110, my], 26, fill=(120, 170, 200), outline=INK, width=5)
        d.arc([mx + 70, my - 170, mx + 170, my - 50], 270, 90, fill=INK, width=18)
        d.arc([mx + 70, my - 170, mx + 170, my - 50], 270, 90, fill=(120, 170, 200), width=10)
        ell(d, mx, my - 200, 106, 24, (110, 66, 40), INK, 4)
        for ox, oy, r in [(-50, -214, 40), (10, -228, 46), (60, -210, 38), (10, -256, 30)]:
            ell(d, mx + ox, my + oy, r, r * 0.8, (255, 252, 246), INK, 3)
        for k in range(6):
            ell(d, mx - 50 + k * 20, my - 240 + (k % 2) * 14, 5, 3, (140, 80, 50))
        self.mug = (mx, my - 280)
        # candle in a holder
        cx, cy = 300, 1180
        ell(d, cx, cy, 80, 18, (230, 200, 120), INK, 4)
        d.rectangle([cx - 26, cy - 180, cx + 26, cy - 10], fill=(252, 246, 236), outline=INK, width=4)
        self.candle = (cx, cy - 180)
        # a small vase with a flower
        d.polygon([(1340, 1150), (1420, 1150), (1400, 1040), (1360, 1040)], fill=(230, 150, 170), outline=INK)
        d.line([(1380, 1040), (1370, 900)], fill=(80, 130, 70), width=6)
        for k in range(6):
            a = k * math.pi / 3
            ell(d, 1370 + 22 * math.cos(a), 890 + 22 * math.sin(a), 16, 16, (250, 200, 80), INK, 2)
        ell(d, 1370, 890, 12, 12, (230, 120, 60))
        self.base = img

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # candle flame and its glow
        cx, cy = self.candle
        fl = 1 + 0.15 * math.sin(t * 6) + 0.05 * math.sin(t * 11)
        for k in range(6):
            rr = 120 - k * 18
            ell(d, cx, cy - 30, rr, rr, (255, 210, 130, 12))
        ell(d, cx + 2 * math.sin(t * 3), cy - 30 * fl, 16, 32 * fl, (255, 190, 70))
        ell(d, cx + 2 * math.sin(t * 3), cy - 22 * fl, 7, 14 * fl, (255, 246, 200))
        # steam from the hot chocolate
        x, y = self.mug
        for k in range(3):
            pts = [(x - 40 + 40 * k + 14 * math.sin(t * 1.2 + q / 5 + k), y - q * 11) for q in range(14)]
            d.line(pts, fill=(255, 255, 255, 170), width=7)
        # sun slowly sinking glow pulse and birds flying home
        for k in range(3):
            p = (t * 0.03 + k * 0.1) % 1.0
            bx = WX0 + 40 + p * (WX1 - WX0 - 80)
            by = 420 + k * 40 + 10 * math.sin(t + k)
            if abs(bx - 800) > 14:
                d.line([(bx - 24, by - 6), (bx, by)], fill=(90, 60, 90), width=4)
                d.line([(bx, by), (bx + 24, by - 6)], fill=(90, 60, 90), width=4)
        return img
