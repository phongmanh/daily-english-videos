"""Scene for: snuggle. A cat curled up asleep in a knitted blanket by a snowy night window."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (40, 30, 40)


class Snuggle:
    WORD = "snuggle"

    def __init__(self):
        random.seed(211)
        img = vgrad(S, S, [(0, (96, 62, 70)), (1, (132, 84, 84))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 608 * (1 - k / 10)
            d.ellipse([1260 - rr, 820 - rr, 1260 + rr, 820 + rr], fill=(255, 196, 130, 12))
        # wallpaper stripes
        for x in range(0, S, 80):
            d.rectangle([x, 0, x + 34, 1000], fill=(255, 220, 210, 14))
        # window with night sky
        self.win = (220, 140, 980, 820)
        x0, y0, x1, y1 = self.win
        sky = vgrad(x1 - x0, y1 - y0, [(0, (30, 40, 84)), (1, (76, 88, 140))])
        img.paste(sky, (x0, y0))
        d = ImageDraw.Draw(img, "RGBA")
        d.ellipse([760, 210, 880, 330], fill=(250, 244, 220))
        d.ellipse([730, 230, 850, 350], fill=(36, 46, 92))
        for _ in range(26):
            sx, sy = random.uniform(x0 + 20, x1 - 20), random.uniform(y0 + 20, y0 + 380)
            d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(255, 250, 220, 180))
        # snowy roofs outside
        d.polygon([(x0, 700), (x0 + 160, 600), (x0 + 330, 700), (x0 + 330, y1), (x0, y1)], fill=(52, 58, 100))
        d.polygon([(x0 - 4, 704), (x0 + 160, 596), (x0 + 334, 704), (x0 + 300, 704), (x0 + 160, 620), (x0 + 20, 704)], fill=(236, 240, 250))
        d.rectangle([x0 + 110, 720, x0 + 160, 770], fill=(255, 214, 120))
        d.polygon([(x0 + 420, 740), (x0 + 580, 640), (x1, 720), (x1, y1), (x0 + 420, y1)], fill=(64, 70, 116))
        d.polygon([(x0 + 416, 744), (x0 + 580, 636), (x1, 716), (x1, 736), (x0 + 580, 660), (x0 + 440, 744)], fill=(236, 240, 250))
        d.rectangle([x0 + 560, 760, x0 + 610, 810], fill=(255, 214, 120))
        # window frame
        d.rectangle([x0 - 30, y0 - 30, x1 + 30, y1 + 30], outline=(70, 42, 36), width=34)
        d.line([((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1)], fill=(70, 42, 36), width=22)
        d.line([(x0, (y0 + y1) // 2), (x1, (y0 + y1) // 2)], fill=(70, 42, 36), width=22)
        d.rectangle([x0 - 4, y0 - 4, x1 + 4, y1 + 4], outline=INK, width=6)
        # curtains
        for cx, s in ((x0 - 60, 1), (x1 + 60, -1)):
            pts = [(cx, 90), (cx + s * 150, 90)]
            for y in range(90, 900, 40):
                pts.append((cx + s * (150 - 40 * math.sin((y - 90) / 810 * math.pi)), y))
            pts.append((cx, 900))
            d.polygon(pts, fill=(196, 96, 104), outline=INK)
            for k in range(1, 4):
                d.line([(cx + s * k * 36, 100), (cx + s * k * 30, 880)], fill=(160, 70, 82), width=6)
        d.rectangle([60, 70, 1140, 96], fill=(90, 56, 40), outline=INK, width=5)
        # sofa / window seat
        d.rounded_rectangle([60, 900, 1540, 1600], 80, fill=(150, 104, 92), outline=INK, width=8)
        d.rounded_rectangle([100, 960, 1500, 1600], 60, fill=(172, 122, 106))
        # knitted blanket
        bl = [(140, 1150), (420, 1040), (900, 1020), (1300, 1080), (1480, 1200), (1500, 1600), (120, 1600)]
        d.polygon(bl, fill=(236, 196, 150), outline=INK)
        d.line(bl + [bl[0]], fill=INK, width=8)
        for row in range(8):
            y = 1110 + row * 62
            for col in range(26):
                x = 150 + col * 54 + (row % 2) * 27
                if x > 1480:
                    continue
                d.arc([x - 20, y - 18, x + 20, y + 18], 200, 340, fill=(214, 164, 118), width=6)
        for y in (1260, 1430):
            d.line([(130, y), (1495, y - 10)], fill=(196, 104, 110), width=18)
        # pillow
        d.rounded_rectangle([1130, 880, 1460, 1110], 70, fill=(140, 170, 196), outline=INK, width=7)
        d.line([(1180, 990), (1410, 990)], fill=(110, 140, 170), width=6)
        # little side table + candle
        d.rounded_rectangle([1250, 760, 1520, 800], 12, fill=(110, 72, 50), outline=INK, width=6)
        d.rounded_rectangle([1340, 600, 1420, 765], 16, fill=(250, 240, 220), outline=INK, width=6)
        d.ellipse([1290, 744, 1470, 790], fill=(220, 200, 170), outline=INK, width=5)
        d.line([(1380, 600), (1380, 575)], fill=INK, width=5)
        # mug of cocoa
        d.rounded_rectangle([1460, 680, 1540, 765], 14, fill=(210, 90, 80), outline=INK, width=6)
        self.base = img
        self.snow = [(random.uniform(0, 1), random.uniform(0, 1), random.uniform(5, 11), random.uniform(0.5, 1.1)) for _ in range(70)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        x0, y0, x1, y1 = self.win
        for u, v, r, sp in self.snow:
            y = y0 + ((v + t * 0.05 * sp) % 1.0) * (y1 - y0)
            x = x0 + u * (x1 - x0) + 14 * math.sin(t * 0.8 + u * 9)
            if x0 + 110 < x < x1 - 110 and y < y1 - r:
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 220))
        # candle flame
        fl = 1 + 0.12 * math.sin(t * 7) + 0.06 * math.sin(t * 11.3)
        fx = 1380 + 4 * math.sin(t * 3)
        for k, (rr, col) in enumerate([(70, (255, 210, 120, 40)), (44, (255, 220, 140, 70))]):
            d.ellipse([fx - rr, 570 - rr * 1.3, fx + rr, 570 + rr * 0.6], fill=col)
        d.polygon([(fx - 16, 572), (fx, 572 - 58 * fl), (fx + 16, 572)], fill=(255, 190, 70))
        d.ellipse([fx - 16, 548, fx + 16, 584], fill=(255, 190, 70))
        d.ellipse([fx - 7, 556, fx + 7, 580], fill=(255, 250, 210))
        # steam from mug
        for k in range(2):
            pts = [(1490 + k * 26 + 12 * math.sin(s * 5 + t * 1.6 + k), 670 - s * 160) for s in [i / 12 for i in range(13)]]
            for i in range(12):
                d.line([pts[i], pts[i + 1]], fill=(255, 250, 240, int(110 * (1 - i / 12))), width=7)
        # sleeping cat, curled into a ball (seen from behind, breathing)
        b = 1 + 0.025 * math.sin(t * 1.4)
        cx, cy = 760, 1060
        rx, ry = 300 * b, 190 * b
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(236, 150, 80), outline=INK, width=9)
        for k in range(-2, 3):
            ax = cx + k * 90
            d.arc([ax - 70, cy - ry + 10, ax + 70, cy + ry - 30], 220, 320, fill=(204, 112, 54), width=16)
        # head tucked on the left
        hx, hy = cx - 250, cy - 40 * b
        d.ellipse([hx - 130, hy - 110, hx + 130, hy + 110], fill=(240, 160, 90), outline=INK, width=9)
        d.polygon([(hx - 110, hy - 60), (hx - 90, hy - 190), (hx - 20, hy - 100)], fill=(240, 160, 90), outline=INK)
        d.polygon([(hx + 10, hy - 104), (hx + 80, hy - 186), (hx + 104, hy - 56)], fill=(240, 160, 90), outline=INK)
        d.polygon([(hx - 92, hy - 80), (hx - 86, hy - 156), (hx - 44, hy - 100)], fill=(250, 190, 180))
        d.polygon([(hx + 30, hy - 100), (hx + 76, hy - 152), (hx + 86, hy - 76)], fill=(250, 190, 180))
        d.line([(hx - 110, hy - 60), (hx - 90, hy - 190), (hx - 20, hy - 100)], fill=INK, width=8)
        d.line([(hx + 10, hy - 104), (hx + 80, hy - 186), (hx + 104, hy - 56)], fill=INK, width=8)
        # tail wrapped around the front, tip twitching
        tw = 14 * math.sin(t * 0.9)
        d.arc([cx - 330, cy + 20, cx + 300, cy + ry + 70], 10, 170, fill=INK, width=62)
        d.arc([cx - 326, cy + 24, cx + 296, cy + ry + 66], 12, 168, fill=(236, 150, 80), width=46)
        d.ellipse([cx - 330 + tw - 40, cy + 120 - 38, cx - 330 + tw + 40, cy + 120 + 38], fill=(250, 236, 220), outline=INK, width=7)
        # blanket fold over the cat's back end
        d.polygon([(cx + 150, cy + 200), (cx + 330, cy + 40), (cx + 520, cy + 60), (cx + 560, cy + 220)], fill=(236, 196, 150), outline=INK)
        d.line([(cx + 150, cy + 200), (cx + 330, cy + 40), (cx + 520, cy + 60)], fill=INK, width=8)
        # little hearts floating up
        for k in range(3):
            p = (t * 0.12 + k / 3) % 1.0
            zx, zy = hx + 80 + p * 140 + 20 * math.sin(t + k), hy - 220 - p * 300
            sz = 14 + 16 * p
            a = int(220 * math.sin(p * math.pi))
            col = (255, 170, 180, a)
            d.ellipse([zx - sz, zy - sz, zx, zy], fill=col)
            d.ellipse([zx, zy - sz, zx + sz, zy], fill=col)
            d.polygon([(zx - sz, zy - sz * 0.45), (zx + sz, zy - sz * 0.45), (zx, zy + sz)], fill=col)
        return img
