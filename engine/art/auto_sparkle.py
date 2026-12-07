"""Scene for: sparkle. A calm lake in the morning sun, tiny flashes of light sparkling on the water and a little rowboat bobbing."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (34, 46, 70)
WATER_Y = 900


def pine(d, x, y, h, col):
    """A simple layered pine tree standing on (x, y)."""
    d.rectangle([x - h * 0.04, y - h * 0.18, x + h * 0.04, y], fill=(90, 70, 60))
    for k in range(3):
        top = y - h + k * h * 0.22
        w = h * (0.18 + k * 0.08)
        d.polygon([(x, top), (x + w, top + h * 0.42), (x - w, top + h * 0.42)], fill=col)


def star(d, x, y, r, col):
    """A four-pointed glint."""
    k = r * 0.22
    d.polygon([(x, y - r), (x + k, y - k), (x + r, y), (x + k, y + k), (x, y + r), (x - k, y + k), (x - r, y), (x - k, y - k)], fill=col)


class Sparkle:
    WORD = "sparkle"

    def __init__(self):
        random.seed(4411)
        img = vgrad(S, S, [(0, (150, 196, 236)), (0.4, (226, 232, 236)), (0.56, (252, 226, 190)), (1, (252, 226, 190))])
        d = ImageDraw.Draw(img, "RGBA")
        # morning sun with soft halo
        sx, sy = 800, 560
        for k in range(12):
            rr = 420 * (1 - k / 12)
            d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=(255, 240, 200, 16))
        d.ellipse([sx - 95, sy - 95, sx + 95, sy + 95], fill=(255, 246, 214))
        # thin clouds
        for cx, cy, w in [(300, 300, 260), (1250, 220, 320), (1100, 420, 200)]:
            d.rounded_rectangle([cx - w, cy - 18, cx + w, cy + 18], 18, fill=(255, 255, 255, 150))
            d.rounded_rectangle([cx - w * 0.6, cy - 44, cx + w * 0.5, cy - 4], 20, fill=(255, 255, 255, 150))
        # far blue hills
        d.polygon([(0, WATER_Y)] + [(x, 690 - 80 * math.sin(x / 260 + 1.2) - 40 * math.sin(x / 90)) for x in range(0, 1601, 40)] + [(1600, WATER_Y)], fill=(150, 170, 200))
        d.polygon([(0, WATER_Y)] + [(x, 780 - 60 * math.sin(x / 330 + 3)) for x in range(0, 1601, 40)] + [(1600, WATER_Y)], fill=(104, 140, 150))
        # pine forest on the shore
        for _ in range(60):
            x = random.uniform(-40, 1640)
            if 640 < x < 960:
                continue
            h = random.uniform(110, 220)
            pine(d, x, WATER_Y + random.uniform(-6, 6), h, random.choice([(52, 104, 90), (44, 92, 82), (62, 116, 96)]))
        d.rectangle([0, WATER_Y - 6, 1600, WATER_Y + 4], fill=(70, 100, 90))
        # the lake
        water = vgrad(S, S - WATER_Y, [(0, (120, 170, 200)), (0.3, (80, 140, 190)), (1, (40, 90, 150))])
        img.paste(water, (0, WATER_Y))
        d = ImageDraw.Draw(img, "RGBA")
        # soft reflections of the forest and the sun path
        d.rectangle([0, WATER_Y + 4, 1600, WATER_Y + 70], fill=(50, 96, 100, 90))
        for k in range(10):
            w = 60 + k * 22
            y = WATER_Y + 20 + k * 60
            d.ellipse([sx - w, y - 10 - k * 2, sx + w, y + 10 + k * 2], fill=(255, 236, 190, 40))
        # reeds and stones on the near shore
        d.polygon([(0, 1600), (0, 1430), (180, 1470), (380, 1540), (460, 1600)], fill=(110, 130, 90))
        d.polygon([(1600, 1600), (1600, 1400), (1430, 1450), (1250, 1560), (1200, 1600)], fill=(110, 130, 90))
        for x, y, r in [(120, 1500, 50), (260, 1550, 40), (1480, 1470, 56), (1350, 1540, 44)]:
            d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=(150, 150, 150), outline=INK, width=5)
            d.ellipse([x - r * 0.6, y - r * 0.5, x, y - r * 0.1], fill=(190, 190, 186))
        self.base = img
        # glints: (x, y, size, phase, speed); denser near the sun path
        self.glints = []
        for _ in range(170):
            y = random.uniform(WATER_Y + 40, 1480)
            depth = (y - WATER_Y) / (1600 - WATER_Y)
            if random.random() < 0.6:
                x = sx + random.gauss(0, 120 + depth * 260)
            else:
                x = random.uniform(0, 1600)
            self.glints.append((x, y, 10 + 34 * depth * random.uniform(0.6, 1.2), random.uniform(0, 6.3), random.uniform(1.2, 2.6)))
        self.ripples = [(random.uniform(100, 1500), random.uniform(WATER_Y + 60, 1450), random.uniform(0, 6)) for _ in range(26)]
        self.reeds = [(random.uniform(0, 380), random.uniform(1440, 1600), random.uniform(80, 160), random.uniform(0, 6)) for _ in range(18)]
        self.reeds += [(random.uniform(1240, 1600), random.uniform(1420, 1600), random.uniform(80, 160), random.uniform(0, 6)) for _ in range(18)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # slow drifting ripple lines
        for x, y, ph in self.ripples:
            depth = (y - WATER_Y) / (1600 - WATER_Y)
            xx = x + 30 * math.sin(t * 0.3 + ph)
            w = 40 + 120 * depth
            d.line([(xx - w, y), (xx + w, y)], fill=(200, 226, 240, 70), width=max(2, int(3 + 4 * depth)))
        # the rowboat, bobbing
        bx, by = 1040 + 14 * math.sin(t * 0.25), 1180 + 10 * math.sin(t * 0.9)
        tilt = 0.04 * math.sin(t * 0.9 + 0.8)

        def rot(px, py):
            return (bx + px * math.cos(tilt) - py * math.sin(tilt), by + px * math.sin(tilt) + py * math.cos(tilt))
        d.ellipse([bx - 260, by + 30, bx + 260, by + 80], fill=(30, 70, 120, 90))
        hull = [rot(-250, -20), rot(250, -40), rot(190, 50), rot(-180, 50)]
        d.polygon(hull, fill=(200, 96, 70), outline=INK)
        d.line(hull + [hull[0]], fill=INK, width=7)
        d.line([rot(-238, -4), rot(236, -22)], fill=(250, 236, 210), width=10)
        d.polygon([rot(-200, -20), rot(200, -36), rot(196, -58), rot(-204, -40)], fill=(140, 84, 60), outline=INK)
        d.line([rot(-30, -48), rot(40, -54)], fill=INK, width=6)
        d.line([rot(60, -40), rot(260, 40)], fill=(130, 90, 60), width=10)
        d.polygon([rot(240, 30), rot(300, 50), rot(290, 76), rot(230, 56)], fill=(130, 90, 60), outline=INK)
        # sparkles: each glint fades in and out
        for x, y, r, ph, sp in self.glints:
            a = math.sin(t * sp + ph)
            if a <= 0.15:
                continue
            a = (a - 0.15) / 0.85
            rr = r * (0.5 + 0.5 * a)
            d.ellipse([x - rr * 0.6, y - rr * 0.6, x + rr * 0.6, y + rr * 0.6], fill=(255, 250, 220, int(60 * a)))
            star(d, x, y, rr, (255, 255, 240, int(235 * a)))
        # reeds swaying on the near shore
        for x, y, h, ph in self.reeds:
            sw = 10 * math.sin(t * 1.1 + ph)
            d.line([(x, y), (x + sw, y - h)], fill=(70, 110, 60), width=7)
            d.ellipse([x + sw - 8, y - h - 30, x + sw + 8, y - h + 4], fill=(120, 84, 56))
        return img
