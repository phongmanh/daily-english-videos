"""Scene for: tranquil. A tranquil misty lake at dawn with a small wooden rowboat resting by a jetty, pine trees on the far shore, gentle ripples, mist drifting and a heron standing in the reeds."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine.common import vgrad

S = 1600
INK = (50, 62, 72)
LAKE_Y = 780


def ell(d, x, y, rx, ry, fill, outline=None, width=0):
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=fill, outline=outline, width=width)


def pine(d, x, y, h, col):
    d.rectangle([x - 5, y - h * 0.15, x + 5, y], fill=(90, 80, 80))
    for k in range(4):
        w = h * (0.32 - k * 0.06)
        yb = y - h * 0.12 - k * h * 0.2
        d.polygon([(x - w, yb), (x, yb - h * 0.34), (x + w, yb)], fill=col)


class Tranquil:
    WORD = "tranquil"

    def __init__(self):
        random.seed(7373)
        img = vgrad(S, S, [(0, (196, 206, 230)), (0.35, (246, 222, 214)), (0.49, (252, 236, 216)), (0.5, (210, 222, 230)), (1, (160, 190, 204))])
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):
            rr = 300 * (1 - k / 10)
            d.ellipse([560 - rr, LAKE_Y - 110 - rr, 560 + rr, LAKE_Y - 110 + rr], fill=(255, 240, 220, 20))
        ell(d, 560, LAKE_Y - 110, 70, 70, (255, 240, 214))
        # far mountains, layered in soft blue
        d.polygon([(0, LAKE_Y)] + [(x, LAKE_Y - 220 - 90 * math.sin(x / 300 + 1) - 40 * math.sin(x / 90)) for x in range(0, 1601, 40)] + [(1600, LAKE_Y)], fill=(180, 190, 214))
        d.polygon([(0, LAKE_Y)] + [(x, LAKE_Y - 120 - 50 * math.sin(x / 200 + 2.5)) for x in range(0, 1601, 40)] + [(1600, LAKE_Y)], fill=(150, 166, 190))
        # pine forest on the far shore
        for x in range(0, 1640, 38):
            h = random.uniform(120, 200)
            pine(d, x, LAKE_Y, h, (80, 110, 116))
        # reflections of the trees (soft, in the water)
        for x in range(0, 1640, 38):
            h = random.uniform(80, 140)
            d.polygon([(x - 18, LAKE_Y), (x, LAKE_Y + h), (x + 18, LAKE_Y)], fill=(120, 150, 160, 90))
        for k in range(8):
            w = 100 - k * 10
            d.line([(560 - w, LAKE_Y + 30 + k * 30), (560 + w, LAKE_Y + 30 + k * 30)], fill=(255, 240, 220, 140), width=6)
        # jetty on the right
        jy = 1130
        d.polygon([(1000, jy), (1600, jy - 40), (1600, jy + 20), (1000, jy + 40)], fill=(170, 130, 96), outline=INK)
        for k in range(12):
            x = 1020 + k * 50
            d.line([(x, jy - 2 - k * 3.3 + 1), (x, jy + 38 - k * 3.3)], fill=(130, 96, 70), width=3)
        for x in (1040, 1240, 1440):
            d.rectangle([x - 10, jy + 20, x + 10, jy + 160], fill=(120, 90, 66), outline=INK, width=3)
        # near reeds bank on the left
        d.polygon([(0, 1400), (300, 1440), (420, 1600), (0, 1600)], fill=(110, 140, 96))
        self.base = img
        self.reeds = [(x, 1440 + random.uniform(-20, 20), random.uniform(200, 340), random.uniform(0, 6)) for x in (30, 80, 130, 180, 230, 280)]
        self.mist = [(random.uniform(0, 1600), random.uniform(LAKE_Y - 60, LAKE_Y + 120), random.uniform(200, 380), random.uniform(0.6, 1.3)) for _ in range(9)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # mist drifting slowly over the water
        for x, y, r, sp in self.mist:
            xx = (x + t * 10 * sp) % 2000 - 200
            ell(d, xx, y, r, r * 0.16, (255, 250, 246, 90))
        # gentle ripples spreading
        for k in range(3):
            p = (t * 0.12 + k / 3) % 1.0
            r = 60 + p * 340
            d.ellipse([760 - r, 1260 - r * 0.2, 760 + r, 1260 + r * 0.2], outline=(255, 255, 255, int(160 * (1 - p))), width=4)
        # the rowboat bobbing beside the jetty
        bob = 6 * math.sin(t * 0.8)
        rock = 0.03 * math.sin(t * 0.7)
        bx, by = 760, 1240 + bob
        ca, sa = math.cos(rock), math.sin(rock)

        def P(px, py):
            return (bx + px * ca - py * sa, by + px * sa + py * ca)

        d.polygon([P(-260, 40), P(260, 40), P(200, 70), P(-200, 70)], fill=(100, 130, 140, 90))
        d.polygon([P(-300, -40), P(300, -40), P(230, 40), P(-230, 40)], fill=(190, 110, 80), outline=INK)
        d.polygon([P(-290, -40), P(290, -40), P(270, -20), P(-270, -20)], fill=(236, 220, 190), outline=INK)
        d.line([P(-250, 0), P(250, 0)], fill=(230, 200, 150), width=8)
        for x in (-120, 80):
            d.polygon([P(x - 40, -40), P(x + 40, -40), P(x + 36, -30), P(x - 36, -30)], fill=(170, 130, 96), outline=INK)
        # oar resting across
        d.line([P(-60, -50), P(200, -110)], fill=(150, 110, 76), width=10)
        d.polygon([P(190, -100), P(260, -130), P(268, -112), P(200, -88)], fill=(150, 110, 76), outline=INK)
        # rope to the jetty
        d.line([P(290, -40), (1040, 1150), ], fill=(220, 200, 150), width=4)
        # the heron standing in the reeds, slowly dipping its head
        hx, hy = 330, 1330
        dip = 0.5 + 0.5 * math.sin(t * 0.3)
        d.line([(hx - 10, hy + 60), (hx - 14, hy + 160)], fill=(80, 80, 90), width=6)
        d.line([(hx + 10, hy + 60), (hx + 16, hy + 160)], fill=(80, 80, 90), width=6)
        ell(d, hx, hy + 20, 70, 44, (200, 210, 220), INK, 4)
        d.polygon([(hx - 60, hy + 10), (hx - 110, hy + 50), (hx - 50, hy + 40)], fill=(150, 160, 176), outline=INK)
        nx, ny = hx + 50, hy - 100 + 40 * dip
        d.line([(hx + 40, hy), (hx + 70, hy - 50 + 20 * dip), (nx, ny)], fill=INK, width=18)
        d.line([(hx + 40, hy), (hx + 70, hy - 50 + 20 * dip), (nx, ny)], fill=(200, 210, 220), width=12)
        ell(d, nx, ny, 20, 16, (200, 210, 220), INK, 3)
        d.polygon([(nx + 14, ny - 4), (nx + 70, ny + 4), (nx + 14, ny + 8)], fill=(230, 180, 70), outline=INK)
        d.line([(nx - 10, ny - 12), (nx - 40, ny - 6)], fill=INK, width=4)
        # reeds swaying in front
        for x0, y0, h, ph in self.reeds:
            sw = 12 * math.sin(t * 0.8 + ph)
            tip = (x0 + sw, y0 - h)
            d.line([(x0, y0), (x0 + sw * 0.4, y0 - h * 0.5), tip], fill=(70, 110, 70), width=8)
            d.rounded_rectangle([tip[0] - 11, tip[1] - 8, tip[0] + 11, tip[1] + 60], 11, fill=(130, 90, 60), outline=INK, width=3)
        # a bird or two gliding far away
        for k in range(2):
            p = (t * 0.02 + k * 0.3) % 1.0
            gx = -60 + p * 1720
            gy = 320 + k * 60
            d.line([(gx - 22, gy - 6), (gx, gy)], fill=INK, width=4)
            d.line([(gx, gy), (gx + 22, gy - 6)], fill=INK, width=4)
        return img
