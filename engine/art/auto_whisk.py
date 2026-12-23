"""Scene for: whisk. A kitchen counter with a big bowl where a whisk spins through creamy batter, with eggs, a bag of flour, a milk jug and sunlight from a window."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (74, 52, 40)
COUNTER_Y = 1060
BX, BY = 800, 1020  # bowl rim center


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


class Whisk:
    WORD = "whisk"

    def __init__(self):
        random.seed(1357)
        img = vgrad(S, S, [(0, (252, 240, 222)), (1, (248, 230, 206))])
        d = ImageDraw.Draw(img, "RGBA")
        # tiles behind the counter
        for y in range(560, COUNTER_Y, 90):
            for x in range(-45 * ((y // 90) % 2), 1600, 90):
                d.rectangle([x + 3, y + 3, x + 87, y + 87], fill=(236, 244, 240), outline=(200, 214, 210), width=2)
        # window
        d.rounded_rectangle([100, 100, 560, 520], 20, fill=(250, 244, 232), outline=INK, width=6)
        d.rectangle([130, 130, 530, 490], fill=(176, 220, 242))
        ell(d, 430, 240, 50, 50, (255, 248, 214))
        d.polygon([(130, 420), (260, 350), (380, 400), (530, 330), (530, 490), (130, 490)], fill=(150, 200, 130))
        d.line([(330, 130), (330, 490)], fill=(250, 244, 232), width=14)
        d.line([(130, 310), (530, 310)], fill=(250, 244, 232), width=14)
        d.polygon([(130, 490), (530, 490), (900, COUNTER_Y), (300, COUNTER_Y)], fill=(255, 250, 220, 50))
        # hanging utensils on a rail
        d.line([(860, 80), (1480, 80)], fill=(150, 150, 160), width=10)
        for k, kind in enumerate(["ladle", "spoon", "spatula", "whisk", "spoon"]):
            x = 920 + k * 130
            d.line([(x, 80), (x, 130)], fill=(150, 150, 160), width=4)
            d.line([(x, 130), (x, 300)], fill=(190, 130, 80), width=14)
            if kind == "ladle":
                d.chord([x - 40, 280, x + 40, 350], 0, 80, fill=(190, 190, 200), outline=INK, width=3)
            elif kind == "spoon":
                ell(d, x, 320, 22, 34, (200, 150, 100), INK, 3)
            elif kind == "spatula":
                d.rounded_rectangle([x - 26, 290, x + 26, 370], 10, fill=(240, 110, 90), outline=INK, width=3)
            else:
                for j in range(4):
                    d.ellipse([x - 10 - j * 7, 290, x + 10 + j * 7, 380], outline=(170, 170, 80), width=3)
        # shelf with jars and a plant
        d.rectangle([900, 470, 1520, 492], fill=(176, 120, 76), outline=INK, width=4)
        for jx, col in [(980, (250, 210, 120)), (1090, (240, 170, 150))]:
            d.rounded_rectangle([jx - 40, 380, jx + 40, 470], 12, fill=col, outline=INK, width=4)
        d.polygon([(1400, 470), (1480, 470), (1466, 420), (1414, 420)], fill=(214, 120, 90), outline=INK)
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.45
            ell(d, 1440 + 46 * math.cos(a), 396 + 50 * math.sin(a), 14, 26, (110, 170, 90), (60, 110, 50), 3)
        # counter
        d.rectangle([0, COUNTER_Y, 1600, 1600], fill=(196, 140, 92))
        d.rectangle([0, COUNTER_Y, 1600, COUNTER_Y + 40], fill=(226, 200, 170), outline=INK, width=4)
        for y in range(COUNTER_Y + 120, 1600, 110):
            d.line([(0, y), (1600, y)], fill=(170, 116, 74), width=4)
        # flour bag (left)
        fx, fy = 300, COUNTER_Y + 20
        d.polygon([(fx - 110, fy), (fx + 110, fy), (fx + 96, fy - 260), (fx + 60, fy - 300), (fx - 60, fy - 300), (fx - 96, fy - 260)], fill=(244, 236, 214), outline=INK)
        d.line([(fx - 70, fy - 290), (fx + 70, fy - 290)], fill=INK, width=3)
        ell(d, fx, fy - 140, 50, 50, (230, 190, 120), INK, 3)
        for k in range(5):
            a = k * 2 * math.pi / 5
            d.line([(fx, fy - 140), (fx + 36 * math.cos(a), fy - 140 + 36 * math.sin(a))], fill=(200, 150, 80), width=6)
        ell(d, fx + 40, fy + 4, 120, 16, (250, 248, 240, 200))
        # egg carton and eggs
        ex, ey = 420, COUNTER_Y + 160
        d.rounded_rectangle([ex - 180, ey - 40, ex + 180, ey + 40], 16, fill=(200, 190, 170), outline=INK, width=4)
        for k in range(3):
            ell(d, ex - 110 + k * 110, ey - 50, 42, 52, (250, 232, 206), INK, 4)
        # cracked shell halves
        for x, y in ((640, COUNTER_Y + 260), (720, COUNTER_Y + 290)):
            d.chord([x - 40, y - 40, x + 40, y + 40], 0, 180, fill=(250, 232, 206), outline=INK, width=4)
            d.polygon([(x - 40, y), (x - 20, y - 14), (x, y), (x + 20, y - 14), (x + 40, y)], fill=(250, 232, 206), outline=INK)
        # milk jug (right)
        mx, my = 1290, COUNTER_Y + 20
        d.polygon([(mx - 90, my), (mx + 90, my), (mx + 70, my - 240), (mx + 100, my - 290), (mx - 80, my - 290), (mx - 70, my - 240)], fill=(110, 160, 210), outline=INK)
        d.arc([mx + 50, my - 230, mx + 160, my - 80], 270, 90, fill=INK, width=16)
        d.arc([mx + 50, my - 230, mx + 160, my - 80], 270, 90, fill=(110, 160, 210), width=8)
        d.polygon([(mx - 76, my - 120), (mx + 80, my - 120), (mx + 84, my - 80), (mx - 80, my - 80)], fill=(250, 250, 250))
        # sugar bowl
        ell(d, 1150, COUNTER_Y + 190, 90, 20, (250, 250, 248), INK, 3)
        d.chord([1060, COUNTER_Y + 110, 1240, COUNTER_Y + 270], 0, 180, fill=(240, 200, 210), outline=INK, width=4)
        # mixing bowl: back half of the rim and batter, drawn here; front in frame()
        ell(d, BX, BY, 320, 80, (210, 214, 224), INK, 6)
        ell(d, BX, BY + 6, 290, 66, (250, 230, 170))
        self.base = img

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # swirls in the batter, turning
        for k in range(4):
            r = 60 + k * 55
            a0 = (t * 90 + k * 50) % 360
            d.arc([BX - r, BY + 6 - r * 0.22, BX + r, BY + 6 + r * 0.22], a0, a0 + 200, fill=(236, 206, 130), width=6)
        # the whisk going round in a small circle
        a = t * 2.4
        tx = BX + 90 * math.cos(a)
        ty = BY + 10 + 20 * math.sin(a)
        hx, hy = tx + 140 + 30 * math.cos(a), ty - 520
        # wires: loops from the handle end down into the batter
        x0, y0 = hx - 40, hy + 150
        dx, dy = tx - x0, ty - y0
        n = math.hypot(dx, dy)
        nx, ny = -dy / n, dx / n
        for j in range(4):
            w = (30 + j * 22) * (0.75 + 0.25 * math.cos(a * 2 + j))
            for sg in (-1, 1):
                pts = []
                for q in range(15):
                    u = q / 14
                    bulge = sg * w * math.sin(math.pi * u ** 0.8)
                    pts.append((x0 + dx * u + nx * bulge, y0 + dy * u + ny * bulge))
                d.line(pts, fill=(150, 156, 168), width=5)
        # handle
        d.line([(hx - 40, hy + 150), (hx, hy)], fill=INK, width=34)
        d.line([(hx - 40, hy + 150), (hx, hy)], fill=(230, 120, 90), width=26)
        ell(d, hx, hy, 18, 18, (230, 120, 90), INK, 4)
        # little drops of batter flying
        for k in range(5):
            p = (t * 0.8 + k / 5) % 1.0
            ang = a + k * 1.3
            x = tx + math.cos(ang) * (40 + p * 160)
            y = ty - 30 - math.sin(p * math.pi) * 120
            ell(d, x, y, 8, 7, (250, 230, 170, int(255 * (1 - p))), (200, 170, 110, int(255 * (1 - p))), 2)
        # front of the bowl (covers the bottom of the whisk)
        pts = [(BX - 320, BY)] + [(BX + 320 * math.cos(q), BY + 80 * math.sin(q)) for q in [math.pi - k * math.pi / 30 for k in range(31)]]
        body = [(BX - 320, BY)] + [(BX - 320 + 640 * k / 30, BY + 280 * math.sin(math.pi * k / 30) ** 0.7) for k in range(31)] + [(BX + 320, BY)]
        body += [(BX + 320 * math.cos(q), BY + 80 * math.sin(q)) for q in [k * math.pi / 30 for k in range(31)]]
        d.polygon(body, fill=(120, 180, 210), outline=INK)
        d.line([(BX + 320 * math.cos(q), BY + 80 * math.sin(q)) for q in [k * math.pi / 30 for k in range(31)]], fill=INK, width=6)
        d.arc([BX - 260, BY + 60, BX + 260, BY + 230], 20, 160, fill=(170, 216, 236), width=10)
        for k in range(5):
            x = BX - 200 + k * 100
            ell(d, x, BY + 170 + 30 * math.sin(math.pi * (k + 1) / 6) - 30, 18, 18, (250, 250, 250, 200))
        return img
