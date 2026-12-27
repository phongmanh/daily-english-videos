"""Scene for: mellow. A mellow café corner at evening with a record player spinning, warm hanging lamps, a cup of coffee with steam, a sleeping plant and soft rain on the window."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (60, 40, 34)
TABLE_Y = 1100
WX0, WY0, WX1, WY1 = 860, 260, 1480, 900


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


class Mellow:
    WORD = "mellow"

    def __init__(self):
        random.seed(5566)
        img = vgrad(S, S, [(0, (120, 80, 70)), (0.7, (176, 116, 90)), (1, (176, 116, 90))])
        d = ImageDraw.Draw(img, "RGBA")
        # brick wall on the left half
        for r, y in enumerate(range(0, TABLE_Y, 50)):
            for x in range(-60 * (r % 2), 820, 120):
                d.rounded_rectangle([x + 4, y + 4, x + 116, y + 46], 6, fill=(170, 96, 76), outline=(130, 70, 56), width=2)
        # window with evening blue outside and city lights
        sky = vgrad(WX1 - WX0, WY1 - WY0, [(0, (50, 60, 110)), (1, (110, 100, 150))])
        img.paste(sky, (WX0, WY0))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(8):
            x0 = WX0 + 20 + k * 80
            h = random.uniform(120, 300)
            d.rectangle([x0, WY1 - h, x0 + 70, WY1], fill=(60, 60, 90))
            for j in range(int(h // 40)):
                if random.random() < 0.5:
                    d.rectangle([x0 + 14, WY1 - h + 16 + j * 40, x0 + 30, WY1 - h + 30 + j * 40], fill=(250, 220, 140))
        ell(d, WX0 + 480, WY0 + 120, 40, 40, (250, 240, 210))
        d.rectangle([WX0, WY0, WX1, WY1], outline=(120, 80, 56), width=24)
        d.line([((WX0 + WX1) / 2, WY0), ((WX0 + WX1) / 2, WY1)], fill=(120, 80, 56), width=18)
        d.rectangle([WX0 - 12, WY0 - 12, WX1 + 12, WY1 + 12], outline=INK, width=4)
        # shelf with records and a plant on the brick wall
        d.rectangle([80, 420, 720, 446], fill=(130, 84, 52), outline=INK, width=4)
        for k, col in enumerate([(220, 90, 70), (80, 120, 170), (230, 180, 70), (120, 160, 110), (200, 120, 160), (70, 70, 80)]):
            x = 110 + k * 46
            d.rectangle([x, 270 + (k % 2) * 10, x + 38, 420], fill=col, outline=INK, width=3)
        d.polygon([(520, 420), (620, 420), (606, 360), (534, 360)], fill=(220, 210, 190), outline=INK)
        for k in range(9):
            a = math.pi * (0.05 + 0.9 * k / 8)
            ell(d, 570 + 80 * math.cos(a), 360 - 90 * math.sin(a), 18, 30, (100, 150, 90), (60, 100, 56), 3)
        # big comfy chair corner on the right
        d.rounded_rectangle([1180, 900, 1560, 1260], 60, fill=(196, 120, 80), outline=INK, width=6)
        d.rounded_rectangle([1220, 960, 1520, 1160], 40, fill=(214, 140, 96), outline=INK, width=4)
        d.rounded_rectangle([1290, 980, 1450, 1080], 30, fill=(240, 220, 170), outline=INK, width=4)
        # table
        d.rectangle([0, TABLE_Y, 1600, 1600], fill=(96, 62, 46))
        d.rounded_rectangle([60, TABLE_Y - 20, 1140, TABLE_Y + 30], 14, fill=(150, 100, 64), outline=INK, width=5)
        for y in range(TABLE_Y + 90, 1600, 80):
            d.line([(0, y), (1600, y)], fill=(80, 50, 38), width=4)
        # record player box
        px, py = 420, TABLE_Y - 20
        d.rounded_rectangle([px - 260, py - 120, px + 260, py], 16, fill=(170, 110, 70), outline=INK, width=6)
        d.rectangle([px - 250, py - 136, px + 250, py - 112], fill=(130, 84, 52), outline=INK, width=4)
        ell(d, px + 160, py - 60, 14, 14, (230, 210, 170), INK, 3)
        ell(d, px + 210, py - 60, 12, 12, (230, 210, 170), INK, 3)
        self.record = (px - 40, py - 150)
        self.arm = (px + 200, py - 150)
        # coffee cup on a saucer
        cx, cy = 820, TABLE_Y - 20
        ell(d, cx, cy - 6, 110, 22, (250, 246, 236), INK, 4)
        d.chord([cx - 80, cy - 150, cx + 80, cy - 10], 0, 180, fill=(250, 246, 236), outline=INK, width=5)
        d.rectangle([cx - 80, cy - 90, cx + 80, cy - 80], fill=(250, 246, 236))
        d.line([(cx - 80, cy - 90), (cx - 80, cy - 78)], fill=INK, width=5)
        d.line([(cx + 80, cy - 90), (cx + 80, cy - 78)], fill=INK, width=5)
        ell(d, cx, cy - 90, 80, 18, (140, 90, 56), INK, 4)
        ell(d, cx - 10, cy - 92, 30, 6, (220, 190, 150))
        d.arc([cx + 60, cy - 90, cx + 130, cy - 30], 270, 90, fill=INK, width=14)
        d.arc([cx + 60, cy - 90, cx + 130, cy - 30], 270, 90, fill=(250, 246, 236), width=6)
        self.cup = (cx, cy - 110)
        # front of the counter: wood panels, a stack of books, a small vase and a sugar jar
        d.rectangle([0, TABLE_Y + 40, 1600, 1600], fill=(130, 84, 56))
        for x in range(0, 1600, 200):
            d.rounded_rectangle([x + 20, TABLE_Y + 80, x + 180, 1560], 12, outline=(100, 64, 44), width=6)
        d.rectangle([0, TABLE_Y + 30, 1600, TABLE_Y + 60], fill=(170, 116, 76), outline=INK, width=4)
        for k, (w, col) in enumerate([(200, (90, 120, 160)), (170, (200, 100, 80)), (186, (220, 190, 120))]):
            d.rounded_rectangle([1060 - w / 2, TABLE_Y + 20 - (k + 1) * 46, 1060 + w / 2, TABLE_Y + 20 - k * 46], 8, fill=col, outline=INK, width=4)
        d.polygon([(1090, TABLE_Y - 118), (1170, TABLE_Y - 118), (1150, TABLE_Y - 230), (1110, TABLE_Y - 230)], fill=(110, 150, 180), outline=INK)
        for k in range(3):
            d.line([(1130, TABLE_Y - 230), (1100 + k * 30, TABLE_Y - 330)], fill=(80, 130, 70), width=5)
            ell(d, 1100 + k * 30, TABLE_Y - 338, 16, 16, [(250, 200, 80), (240, 140, 160), (250, 250, 240)][k], INK, 3)
        self.base = img
        self.rain = [(random.uniform(WX0 + 20, WX1 - 20), random.uniform(0, 1), random.uniform(0.5, 0.8)) for _ in range(30)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # soft rain on the window
        for x0, p0, sp in self.rain:
            p = (p0 + t * sp * 0.3) % 1.0
            y = WY0 + 20 + p * (WY1 - WY0 - 40)
            if abs(x0 - (WX0 + WX1) / 2) > 14:
                d.line([(x0, y), (x0 - 4, y + 26)], fill=(200, 214, 240, 150), width=3)
        # warm hanging lamps, swaying very slightly
        for k, (lx, L) in enumerate([(300, 200), (700, 300), (1120, 160)]):
            sw = 0.03 * math.sin(t * 0.6 + k)
            bx, by = lx + L * math.sin(sw), L * math.cos(sw)
            d.line([(lx, 0), (bx, by)], fill=(40, 30, 30), width=4)
            glow = 0.85 + 0.15 * math.sin(t * 0.9 + k * 2)
            for j in range(6):
                rr = 220 - j * 34
                ell(d, bx, by + 60, rr, rr, (255, 210, 130, int(14 * glow)))
            d.polygon([(bx - 70, by + 60), (bx + 70, by + 60), (bx + 30, by), (bx - 30, by)], fill=(60, 90, 80), outline=INK)
            ell(d, bx, by + 66, 26, 18, (255, 236, 170))
        # the record spinning
        rx, ry = self.record
        ell(d, rx, ry, 200, 46, (30, 28, 32), INK, 4)
        for k in range(4):
            r = 60 + k * 34
            a0 = (t * 120 + k * 40) % 360
            d.arc([rx - r, ry - r * 0.23, rx + r, ry + r * 0.23], a0, a0 + 60, fill=(110, 110, 120), width=3)
        ell(d, rx, ry, 50, 12, (220, 90, 70), INK, 3)
        ell(d, rx, ry, 6, 3, INK)
        ax, ay = self.arm
        d.line([(ax, ay), (rx + 110, ry - 10)], fill=(200, 200, 210), width=10)
        ell(d, ax, ay, 18, 10, (150, 150, 160), INK, 3)
        # music notes drifting up from the record player
        for k in range(3):
            p = (t * 0.12 + k / 3) % 1.0
            nx = rx + 40 + 120 * p + 30 * math.sin(t + k)
            ny = ry - 60 - p * 360
            a = int(200 * math.sin(p * math.pi))
            ell(d, nx, ny, 16, 12, (255, 236, 200, a))
            d.line([(nx + 14, ny), (nx + 14, ny - 50)], fill=(255, 236, 200, a), width=5)
            d.line([(nx + 14, ny - 50), (nx + 34, ny - 38)], fill=(255, 236, 200, a), width=5)
        # steam from the coffee
        x, y = self.cup
        for k in range(2):
            pts = [(x - 14 + 28 * k + 12 * math.sin(t * 1.1 + q / 5 + k), y - q * 10) for q in range(14)]
            d.line(pts, fill=(255, 250, 240, 160), width=6)
        return img
