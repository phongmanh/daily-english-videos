"""Scene for: glide. Two white swans gliding slowly across a calm lake at sunrise, leaving soft V-shaped ripples, with reeds, lily pads and a few birds gliding in the pink sky."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (50, 58, 74)
LAKE_Y = 760


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


class Glide:
    WORD = "glide"

    def __init__(self):
        random.seed(3030)
        img = vgrad(S, S, [(0, (190, 196, 232)), (0.3, (250, 206, 200)), (0.47, (254, 226, 190)), (0.48, (196, 210, 226)), (1, (130, 170, 200))])
        d = ImageDraw.Draw(img, "RGBA")
        # rising sun with a soft halo, and its reflection
        for k in range(10):
            rr = 300 * (1 - k / 10)
            d.ellipse([800 - rr, LAKE_Y - 60 - rr, 800 + rr, LAKE_Y - 60 + rr], fill=(255, 236, 200, 20))
        d.pieslice([700, LAKE_Y - 160, 900, LAKE_Y + 40], 180, 360, fill=(255, 220, 160))
        for k in range(8):
            w = 120 - k * 12
            y = LAKE_Y + 30 + k * 34
            d.line([(800 - w, y), (800 + w, y)], fill=(255, 226, 170, 150), width=8)
        # long thin clouds
        for cx, cy, w in [(300, 300, 260), (1200, 220, 320), (700, 420, 200), (1350, 480, 160)]:
            d.rounded_rectangle([cx - w, cy - 16, cx + w, cy + 16], 16, fill=(255, 236, 236, 200))
            d.rounded_rectangle([cx - w * 0.6, cy - 36, cx + w * 0.4, cy - 6], 16, fill=(255, 240, 240, 200))
        # far hills with trees
        d.polygon([(0, LAKE_Y)] + [(x, LAKE_Y - 70 - 50 * math.sin(x / 260 + 1)) for x in range(0, 1601, 40)] + [(1600, LAKE_Y)], fill=(150, 150, 180))
        d.polygon([(0, LAKE_Y)] + [(x, LAKE_Y - 30 - 26 * math.sin(x / 140 + 3)) for x in range(0, 1601, 40)] + [(1600, LAKE_Y)], fill=(110, 130, 150))
        for x in range(20, 1600, 70):
            if 620 < x < 980:
                continue
            h = random.uniform(60, 110)
            d.polygon([(x - 26, LAKE_Y - 10), (x, LAKE_Y - 10 - h), (x + 26, LAKE_Y - 10)], fill=(90, 116, 120))
        # shining lines on the water
        for _ in range(40):
            x, y = random.uniform(0, 1600), random.uniform(LAKE_Y + 40, 1500)
            w = random.uniform(30, 90) * (0.5 + (y - LAKE_Y) / 800)
            d.line([(x - w, y), (x + w, y)], fill=(220, 236, 246, 120), width=4)
        # lily pads with a few flowers
        for x, y, r in [(220, 1300, 70), (340, 1380, 56), (130, 1420, 60), (1380, 1340, 76), (1260, 1430, 56), (1480, 1240, 50)]:
            d.pieslice([x - r, y - r * 0.45, x + r, y + r * 0.45], 20, 340, fill=(96, 160, 90), outline=(60, 110, 60), width=3)
        for x, y in [(330, 1360), (1390, 1320)]:
            for k in range(6):
                a = math.pi + k * math.pi / 5
                d.polygon([(x, y), (x + 34 * math.cos(a) - 8, y + 30 * math.sin(a)), (x + 34 * math.cos(a) + 8, y + 30 * math.sin(a))], fill=(250, 200, 214), outline=(200, 120, 150))
            ell(d, x, y - 8, 10, 8, (250, 220, 90))
        self.base = img
        self.reeds = [(x, 1600 - random.uniform(0, 30), random.uniform(240, 380), random.uniform(0, 6)) for x in (30, 70, 110, 150, 1450, 1490, 1530, 1570)]

    def swan(self, d, x, y, sc, t, ph, sgn=1):
        """A swan seen from the side, facing right when sgn = 1."""
        bob = 4 * math.sin(t * 1.1 + ph)
        y = y + bob

        def P(px, py):
            return (x + sgn * px * sc, y + py * sc)

        # reflection
        d.polygon([P(-130, 10), P(110, 10), P(80, 60), P(-90, 60)], fill=(240, 246, 250, 70))
        # body: a soft rounded shape with a raised tail
        body = [P(-150, -40), P(-110, -10), P(-40, 6), P(60, 6), P(120, -14), P(130, -50), P(90, -84), P(-20, -96), P(-100, -80)]
        d.polygon(body, fill=(252, 252, 250), outline=INK)
        # wing feathers
        d.polygon([P(-110, -60), P(-20, -110), P(70, -90), P(40, -50), P(-60, -40)], fill=(238, 240, 244), outline=INK)
        for k in range(3):
            d.line([P(-70 + k * 40, -56), P(-40 + k * 40, -90)], fill=(200, 206, 216), width=3)
        # neck: an S curve up to the head
        neck = []
        for k in range(13):
            q = k / 12
            neck.append(P(90 + 40 * math.sin(q * 2.4) - 10 * q, -60 - 190 * q))
        d.line(neck, fill=INK, width=int(34 * sc) + 6)
        d.line(neck, fill=(252, 252, 250), width=int(34 * sc))
        hx, hy = neck[-1]
        ell(d, hx, hy, 24 * sc, 20 * sc, (252, 252, 250), INK, 3)
        # orange beak with a black base
        d.polygon([(hx + sgn * 14 * sc, hy - 10 * sc), (hx + sgn * 66 * sc, hy + 4 * sc), (hx + sgn * 14 * sc, hy + 10 * sc)], fill=(244, 140, 50), outline=INK)
        ell(d, hx + sgn * 12 * sc, hy, 8 * sc, 10 * sc, INK)

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # birds gliding high in the sky
        for k in range(3):
            p = (t * 0.025 + k * 0.12) % 1.0
            bx = -100 + p * 1800
            by = 200 + k * 50 + 20 * math.sin(t * 0.4 + k)
            w = 40 - k * 6
            d.line([(bx - w, by - 8), (bx - w * 0.4, by - 12), (bx, by)], fill=INK, width=5)
            d.line([(bx, by), (bx + w * 0.4, by - 12), (bx + w, by - 8)], fill=INK, width=5)
        # the two swans drifting slowly to the right, then wrapping around
        for x0, y, sc, ph in ((560, 1080, 1.25, 0.0), (900, 1200, 1.05, 1.9)):
            x = (x0 + t * 14) % 1900 - 150
            # V-shaped wake behind each swan
            for k in range(4):
                q = (t * 0.4 + k / 4) % 1.0
                L = 60 + q * 320
                a = int(150 * (1 - q))
                d.line([(x - 120 * sc - L, y + 6 - L * 0.22), (x - 120 * sc, y + 6), (x - 120 * sc - L, y + 6 + L * 0.22)], fill=(250, 252, 255, a), width=4)
            self.swan(d, x, y, sc, t, ph)
        # reeds swaying at the sides
        for x0, y0, h, ph in self.reeds:
            sw = 16 * math.sin(t * 0.9 + ph)
            tip = (x0 + sw, y0 - h)
            d.line([(x0, y0), (x0 + sw * 0.4, y0 - h * 0.5), tip], fill=(70, 120, 70), width=8)
            d.rounded_rectangle([tip[0] - 12, tip[1] - 10, tip[0] + 12, tip[1] + 64], 12, fill=(130, 86, 56), outline=INK, width=3)
        return img
