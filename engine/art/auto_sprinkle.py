"""Scene for: sprinkle. A pink frosted cake on a kitchen table, with colorful sprinkles falling from a little shaker above it, a bowl of berries beside it and sunlight from the window."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (78, 48, 52)
SPRINKLE_COLS = [(240, 80, 110), (90, 170, 230), (250, 200, 60), (120, 200, 120), (250, 250, 250), (180, 120, 220), (250, 140, 60)]
CX, TOP_Y = 800, 900


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def sprinkle_bit(d, x, y, a, col, L=14):
    dx, dy = L * math.cos(a), L * math.sin(a)
    d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=col, width=9)


class Sprinkle:
    WORD = "sprinkle"

    def __init__(self):
        random.seed(7777)
        img = vgrad(S, S, [(0, (252, 236, 226)), (1, (248, 220, 214))])
        d = ImageDraw.Draw(img, "RGBA")
        # kitchen wall tiles
        for y in range(0, 1100, 100):
            for x in range(-50 * ((y // 100) % 2), 1600, 100):
                d.rounded_rectangle([x + 4, y + 4, x + 96, y + 96], 10, fill=(255, 246, 240), outline=(236, 210, 204), width=3)
        # window with sunlight on the left
        d.rounded_rectangle([80, 140, 520, 640], 20, fill=(250, 244, 236), outline=INK, width=6)
        d.rectangle([110, 170, 490, 610], fill=(176, 220, 240))
        ell(d, 400, 300, 60, 60, (255, 248, 210))
        d.polygon([(110, 520), (220, 450), (330, 500), (490, 430), (490, 610), (110, 610)], fill=(150, 200, 130))
        d.line([(300, 170), (300, 610)], fill=(250, 244, 236), width=16)
        d.line([(110, 390), (490, 390)], fill=(250, 244, 236), width=16)
        d.polygon([(110, 610), (490, 610), (980, 1500), (300, 1500)], fill=(255, 250, 220, 40))
        # a plant pot on the sill
        d.rectangle([60, 640, 540, 670], fill=(236, 214, 200), outline=INK, width=4)
        d.polygon([(410, 640), (490, 640), (476, 580), (424, 580)], fill=(214, 120, 90), outline=INK)
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.4
            d.ellipse([450 + 50 * math.cos(a) - 18, 560 + 60 * math.sin(a) - 30, 450 + 50 * math.cos(a) + 18, 560 + 60 * math.sin(a) + 30], fill=(110, 170, 90), outline=(70, 120, 60), width=3)
        # shelf on the right with jars
        d.rectangle([1100, 420, 1560, 446], fill=(196, 140, 96), outline=INK, width=4)
        for jx, col, h in [(1150, (250, 210, 120), 130), (1270, (240, 160, 160), 160), (1400, (200, 220, 160), 110), (1500, (250, 240, 220), 140)]:
            d.rounded_rectangle([jx - 44, 420 - h, jx + 44, 420], 14, fill=col, outline=INK, width=4)
            d.rectangle([jx - 48, 420 - h - 20, jx + 48, 420 - h + 4], fill=(170, 110, 70), outline=INK, width=3)
        # table with a checked cloth
        d.rectangle([0, 1100, 1600, 1600], fill=(250, 250, 246))
        for x in range(0, 1600, 80):
            d.rectangle([x, 1100, x + 40, 1600], fill=(246, 170, 180, 120))
        for y in range(1100, 1600, 80):
            d.rectangle([0, y, 1600, y + 40], fill=(246, 170, 180, 120))
        d.line([(0, 1100), (1600, 1100)], fill=INK, width=5)
        # cake stand
        ell(d, CX, 1280, 380, 60, (230, 230, 236), INK, 5)
        d.polygon([(CX - 60, 1280), (CX + 60, 1280), (CX + 90, 1400), (CX - 90, 1400)], fill=(230, 230, 236), outline=INK)
        ell(d, CX, 1400, 160, 30, (230, 230, 236), INK, 5)
        # cake body: two layers with cream between
        rx, ry = 300, 70
        d.rectangle([CX - rx, TOP_Y, CX + rx, 1240], fill=(250, 214, 170))
        ell(d, CX, 1240, rx, ry, (250, 214, 170))
        d.rectangle([CX - rx, 1050, CX + rx, 1080], fill=(255, 250, 240))
        d.arc([CX - rx, 1240 - ry, CX + rx, 1240 + ry], 0, 180, fill=INK, width=6)
        d.line([(CX - rx, TOP_Y), (CX - rx, 1240)], fill=INK, width=6)
        d.line([(CX + rx, TOP_Y), (CX + rx, 1240)], fill=INK, width=6)
        # pink frosting top, dripping down the sides
        ell(d, CX, TOP_Y, rx + 10, ry + 6, (246, 160, 186), INK, 6)
        for k in range(13):
            x = CX - rx + 10 + k * (2 * rx - 20) / 12
            h = 60 + 50 * math.sin(k * 1.7) ** 2
            yb = TOP_Y + ry * math.sqrt(max(0.0, 1 - ((x - CX) / (rx + 10)) ** 2))
            d.rounded_rectangle([x - 22, yb - 20, x + 22, yb + h], 22, fill=(246, 160, 186))
        ell(d, CX, TOP_Y, rx + 4, ry + 2, (246, 160, 186))
        ell(d, CX - 80, TOP_Y - 20, 120, 24, (252, 196, 212))
        # sprinkles already on the cake
        for _ in range(110):
            a = random.uniform(0, 2 * math.pi)
            r = math.sqrt(random.random())
            x, y = CX + r * (rx - 20) * math.cos(a), TOP_Y + r * (ry - 8) * math.sin(a)
            sprinkle_bit(d, x, y, random.uniform(0, 3.14), random.choice(SPRINKLE_COLS), 9)
        # a strawberry on top
        d.polygon([(CX + 40, TOP_Y - 70), (CX + 110, TOP_Y - 70), (CX + 75, TOP_Y + 10)], fill=(226, 60, 70), outline=INK)
        ell(d, CX + 75, TOP_Y - 70, 38, 22, (226, 60, 70), INK, 4)
        d.polygon([(CX + 50, TOP_Y - 86), (CX + 75, TOP_Y - 70), (CX + 100, TOP_Y - 86), (CX + 75, TOP_Y - 100)], fill=(110, 170, 80), outline=INK)
        # bowl of berries on the right
        bx, by = 1340, 1300
        for _ in range(16):
            ell(d, bx + random.uniform(-110, 110), by - random.uniform(10, 60), 26, 26, random.choice([(70, 80, 170), (200, 40, 70), (100, 60, 140)]), INK, 3)
        d.chord([bx - 150, by - 120, bx + 150, by + 120], 0, 180, fill=(110, 170, 210), outline=INK, width=5)
        d.arc([bx - 110, by - 60, bx + 110, by + 80], 30, 150, fill=(250, 250, 250), width=6)
        # a whisk and spoon on the left
        d.line([(240, 1400), (470, 1250)], fill=(170, 110, 70), width=20)
        for k in range(4):
            d.ellipse([440 - 20 + k * 6, 1170 - 30 + k * 6, 560 - k * 6, 1260 - k * 6], outline=(150, 150, 160), width=5)
        self.base = img
        self.falling = [(random.uniform(-1, 1), random.uniform(0, 1), random.uniform(0, 3.14), random.choice(SPRINKLE_COLS), random.uniform(0.25, 0.4)) for _ in range(40)]
        self.motes = [(random.uniform(150, 700), random.uniform(700, 1300), random.uniform(0, 6)) for _ in range(14)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # sunbeam dust floating in the light
        for x, y, ph in self.motes:
            xx = x + 30 * math.sin(t * 0.3 + ph)
            yy = y + 20 * math.cos(t * 0.25 + ph)
            ell(d, xx, yy, 5, 5, (255, 250, 220, int(120 + 80 * math.sin(t + ph))))
        # the shaker gently tilting and shaking above the cake
        sx = CX - 40 + 60 * math.sin(t * 0.5)
        sy = 420 + 14 * math.sin(t * 3.0)
        a = 2.6 + 0.12 * math.sin(t * 3.0)
        ca, sa = math.cos(a), math.sin(a)

        def rot(px, py):
            return (sx + px * ca - py * sa, sy + px * sa + py * ca)

        body = [rot(-70, -80), rot(70, -80), rot(70, 110), rot(-70, 110)]
        d.polygon(body, fill=(250, 246, 240), outline=INK)
        d.polygon([rot(-70, 20), rot(70, 20), rot(70, 60), rot(-70, 60)], fill=(246, 160, 186))
        cap = [rot(-78, -80), rot(78, -80), rot(60, -150), rot(-60, -150)]
        d.polygon(cap, fill=(200, 200, 210), outline=INK)
        for k in range(-2, 3):
            hx, hy = rot(k * 18, -130)
            ell(d, hx, hy, 5, 5, INK)
        mx, my = rot(0, -150)
        # sprinkles falling from the shaker in a gentle cone onto the cake
        for spread, p0, a0, col, sp in self.falling:
            p = (p0 + t * sp) % 1.0
            x = mx + spread * 150 * p
            y = my + p * (TOP_Y - my - 20)
            alpha = 255 if p < 0.92 else int(255 * (1 - p) / 0.08)
            sprinkle_bit(d, x, y, a0 + t * 2, col + (alpha,), 11)
        return img
