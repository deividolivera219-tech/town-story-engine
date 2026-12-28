"""Richer sets for the 'pensamentos' film (and later ones): a modern avenue, the school outside, a decorated
classroom, a school hallway, a busy square (day and night) and a wedding dream. Each has depth (far skyline,
middle ground, near details), warm cinematic light (sun glow, light shafts) and props in the scene.
fg_*(cam) give blurred foreground layers for shot(front=...) so close shots get depth too.
"""
import math
import random

import skia

from . import scenes as S
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle, col, shade

G = S.FLOOR
X0, X1 = S.X0, S.X1


# =========================================================================== light helpers
def glow(c, x, y, r, color, a=160):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(color, a), col(color, 0)]))
    c.drawCircle(x, y, r, p)


def shafts(c, pts_list, color=0xFFF2C2, a=46):
    """Soft light beams (each a polygon), additive-looking."""
    p = skia.Paint(AntiAlias=True, Color=col(color, a))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
    for pts in pts_list:
        c.drawPath(poly_path(pts), p)


def haze(c, y0, y1, color, a=90):
    """Atmospheric haze band (far things fade into the sky)."""
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [col(color, 0), col(color, a)]))
    c.drawRect(skia.Rect.MakeLTRB(X0, y0, X1, y1), p)


def shadow(c, x, y, rx, ry=None, a=60):
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - (ry or rx * 0.16), x + rx, y + (ry or rx * 0.16)), fill(0x2B1A30, a))


# =========================================================================== small things
def skyline(c, base, color, seed, hmin=300, hmax=900, wmin=120, wmax=260, win=None):
    r = random.Random(seed)
    x = X0 - 50
    while x < X1:
        w, h = r.uniform(wmin, wmax), r.uniform(hmin, hmax)
        shape(c, rrect_path(x, base - h, w, h + 10, 6), color, w=0, k=0.06)
        if r.random() < 0.3:
            c.drawRect(skia.Rect.MakeLTRB(x + w * 0.45, base - h - 60, x + w * 0.5, base - h), fill(color))
        if win:
            for yy in range(int(base - h + 30), int(base - 30), 46):
                for xx in range(int(x + 18), int(x + w - 20), 34):
                    if r.random() < 0.55:
                        c.drawRect(skia.Rect.MakeXYWH(xx, yy, 16, 22), fill(win, 120))
        x += w + r.uniform(-10, 30)


def building(c, x, w, base, h, wall, win=0xBFE3F7, trim=0xFFFFFF, floors=None, seed=1, balcony=False, roof=None):
    shape(c, rrect_path(x, base - h, w, h, 6), wall, w=6, k=0.10)
    c.drawRect(skia.Rect.MakeLTRB(x, base - h, x + w, base - h + 26), fill(shade(wall, -0.18)))
    if roof:
        shape(c, poly_path([(x - 14, base - h + 4), (x + w / 2, base - h - 90), (x + w + 14, base - h + 4)]), roof, w=6)
    r = random.Random(seed)
    cols = max(2, int(w // 90))
    gap = w / cols
    for yy in range(int(base - h + 60), int(base - 290), 120):
        for k in range(cols):
            wx = x + gap * k + gap * 0.22
            ww = gap * 0.56
            lit = r.random() < 0.25
            shape(c, rrect_path(wx, yy, ww, 70, 4), 0xFFE7A6 if lit else win, w=4, k=0.15)
            c.drawLine(wx + 6, yy + 8, wx + ww * 0.45, yy + 8, stroke(0xFFFFFF, 4, 150))
            if balcony and k % 2 == 0:
                c.drawRect(skia.Rect.MakeLTRB(wx - 8, yy + 70, wx + ww + 8, yy + 80), fill(trim))
                for bx in range(int(wx - 4), int(wx + ww + 6), 14):
                    c.drawLine(bx, yy + 80, bx, yy + 104, stroke(trim, 3))
                c.drawRect(skia.Rect.MakeLTRB(wx - 8, yy + 102, wx + ww + 8, yy + 108), fill(trim))


def shop(c, x, w, base, wall, awning, sign, sign_col=0xFFFFFF, goods=None):
    """Ground-floor shop: awning stripes, a sign, a lit window and a door."""
    shape(c, rrect_path(x, base - 300, w, 300, 4), wall, w=6, k=0.1)
    shape(c, rrect_path(x + 16, base - 260, w * 0.62, 200, 6), 0xFFF3D1, w=5, k=0.2)     # warm lit window
    glow(c, x + 16 + w * 0.31, base - 160, w * 0.45, 0xFFE2A0, 70)
    if goods:
        goods(c, x + 16 + w * 0.31, base - 70, w * 0.62)
    shape(c, rrect_path(x + w * 0.70, base - 230, w * 0.24, 230, 6), shade(wall, -0.35), w=5)
    c.drawCircle(x + w * 0.73, base - 115, 6, fill(0xF2D16B))
    n = 7
    pth = skia.Path()
    pth.moveTo(x - 10, base - 330)
    pth.lineTo(x + w + 10, base - 330)
    pth.lineTo(x + w + 30, base - 270)
    for k in range(n, -1, -1):
        pth.quadTo(x - 10 + (k + 0.5) * (w + 40) / (n + 1) - 20, base - 240, x - 30 + k * (w + 40) / (n + 1), base - 270)
    pth.close()
    shape(c, pth, awning, w=6, k=0.12)
    for k in range(0, n + 1, 2):
        xs = x - 10 + k * (w + 20) / (n + 1)
        c.drawRect(skia.Rect.MakeLTRB(xs, base - 328, xs + (w + 20) / (n + 1), base - 272), fill(0xFFFFFF, 150))
    shape(c, rrect_path(x + w * 0.12, base - 420, w * 0.76, 74, 14), sign_col, w=6)
    text(c, sign, x + w / 2, base - 366, 46, INK if sign_col in (0xFFFFFF, 0xFFE066) else 0xFFFFFF)


def goods_bread(c, x, y, w):
    for k in range(4):
        shape(c, ellipse_path(x - w * 0.3 + k * w * 0.2, y - 20, 34, 20), 0xD99A4E, w=4)


def goods_clothes(c, x, y, w):
    for k, cc in enumerate((0xE2453C, 0x4DABF7, 0xFFD23C)):
        xx = x - w * 0.28 + k * w * 0.28
        shape(c, poly_path([(xx - 30, y - 110), (xx + 30, y - 110), (xx + 36, y - 20), (xx - 36, y - 20)]), cc, w=4)
        c.drawLine(xx, y - 140, xx, y - 110, stroke(INK, 3))


def goods_cream(c, x, y, w):
    for k, cc in enumerate((0xFF8FB1, 0xFFF1C9, 0x8B5A3C, 0x9BE0B0)):
        xx = x - w * 0.3 + k * w * 0.2
        shape(c, poly_path([(xx - 16, y - 50), (xx + 16, y - 50), (xx, y)]), 0xE0A458, w=3)
        circle(c, xx, y - 62, 20, cc, w=3)


def lamp(c, x, base, h=520, on=False):
    c.drawLine(x, base, x, base - h, stroke(0x2F3442, 14))
    c.drawLine(x, base - h, x + 60, base - h - 20, stroke(0x2F3442, 10))
    shape(c, rrect_path(x + 40, base - h - 30, 60, 34, 10), 0x2F3442, w=4)
    circle(c, x + 70, base - h + 8, 14, 0xFFF1B8 if on else 0xFFF8E0, w=3)
    if on:
        glow(c, x + 70, base - h + 8, 160, 0xFFD27A, 170)
    shape(c, rrect_path(x - 22, base - 30, 44, 30, 6), 0x2F3442, w=4)


def tree(c, x, base, s=1.0, color=0x5DAE54, seed=1):
    r = random.Random(seed)
    shape(c, poly_path([(x - 18 * s, base), (x - 10 * s, base - 260 * s), (x + 10 * s, base - 260 * s),
                        (x + 18 * s, base)]), 0x8B5A3C, w=5)
    for k in range(7):
        a = k / 7 * 2 * math.pi
        cx, cy = x + math.cos(a) * 85 * s, base - 330 * s + math.sin(a) * 60 * s
        circle(c, cx, cy, r.uniform(70, 95) * s, shade(color, r.uniform(-0.12, 0.05)), w=5, k=0.1)
    circle(c, x, base - 340 * s, 95 * s, color, w=0, k=0.1)
    for k in range(5):
        c.drawCircle(x + r.uniform(-90, 60) * s, base - r.uniform(330, 420) * s, 14 * s, fill(0xFFFFFF, 50))


def planter(c, x, base, s=1.0, flowers=(0xFF5D8F, 0xFFD23C, 0xFFFFFF), seed=3, n=9):
    r = random.Random(seed)
    for k in range(n):
        fx, fy = x + r.uniform(-95, 95) * s, base - 150 * s - r.uniform(0, 90) * s
        c.drawLine(fx, fy, fx + r.uniform(-6, 6), base - 120 * s, stroke(0x3F8A3A, 5))
        for j in range(5):
            a = j / 5 * 2 * math.pi
            c.drawCircle(fx + math.cos(a) * 13 * s, fy + math.sin(a) * 13 * s, 10 * s, fill(flowers[k % len(flowers)]))
        c.drawCircle(fx, fy, 7 * s, fill(0xFFB020))
    for k in range(6):
        circle(c, x - 90 * s + k * 36 * s, base - 125 * s, 26 * s, 0x5DAE54, w=0)
    shape(c, poly_path([(x - 120 * s, base - 130 * s), (x + 120 * s, base - 130 * s), (x + 95 * s, base),
                        (x - 95 * s, base)]), 0xC8734A, w=6, k=0.15)
    c.drawRect(skia.Rect.MakeLTRB(x - 120 * s, base - 130 * s, x + 120 * s, base - 108 * s), fill(0xA85A36))


def bench(c, x, base, s=1.0, color=0x3E8E41):
    for k in range(3):
        shape(c, rrect_path(x - 150 * s, base - (170 - k * 34) * s, 300 * s, 22 * s, 6), color, w=4)
    shape(c, rrect_path(x - 160 * s, base - 72 * s, 320 * s, 24 * s, 6), color, w=4)
    for sx in (-1, 1):
        c.drawLine(x + sx * 130 * s, base - 60 * s, x + sx * 140 * s, base, stroke(0x2F3442, 10))


def car(c, x, base, s=1.0, color=0xE2453C, flip=1):
    c.save()
    c.translate(x, base)
    c.scale(s * flip, s)
    shape(c, rrect_path(-200, -120, 400, 90, 34), color, w=6, k=0.15)
    shape(c, poly_path([(-120, -118), (-70, -190), (90, -190), (140, -118)]), color, w=6, k=0.12)
    shape(c, poly_path([(-100, -122), (-62, -176), (10, -176), (10, -122)]), 0xBFE3F7, w=4)
    shape(c, poly_path([(26, -122), (26, -176), (84, -176), (120, -122)]), 0xBFE3F7, w=4)
    for wx in (-120, 120):
        circle(c, wx, -30, 38, 0x2F3442, w=5)
        circle(c, wx, -30, 16, 0xC9CFD6, w=3)
    c.drawCircle(190, -90, 10, fill(0xFFF1B8))
    c.restore()


def bus(c, x, base, s=1.0):
    c.save()
    c.translate(x, base)
    c.scale(s, s)
    shape(c, rrect_path(-320, -300, 640, 260, 30), 0xFFC928, w=7, k=0.12)
    for k in range(5):
        shape(c, rrect_path(-290 + k * 112, -270, 90, 90, 10), 0xBFE3F7, w=4)
    c.drawRect(skia.Rect.MakeLTRB(-320, -150, 320, -130), fill(INK))
    text(c, "ESCOLAR", 0, -70, 54, INK)
    for wx in (-200, 200):
        circle(c, wx, -40, 46, 0x2F3442, w=5)
        circle(c, wx, -40, 18, 0xC9CFD6, w=3)
    c.restore()


def string_lights(c, x0, x1, y, sag=70, n=18, on=False, seed=4):
    pth = skia.Path()
    pth.moveTo(x0, y)
    pth.quadTo((x0 + x1) / 2, y + sag * 2, x1, y)
    c.drawPath(pth, stroke(0x2F3442, 4))
    for k in range(1, n):
        u = k / n
        bx = (1 - u) ** 2 * x0 + 2 * u * (1 - u) * (x0 + x1) / 2 + u ** 2 * x1
        by = (1 - u) ** 2 * y + 2 * u * (1 - u) * (y + sag * 2) + u ** 2 * y
        cc = (0xFFD23C, 0xFF6FA8, 0x6EC8FF, 0x8CE07A)[k % 4]
        if on:
            glow(c, bx, by + 14, 46, cc, 150)
        circle(c, bx, by + 14, 11, cc, w=3)


def bunting(c, x0, x1, y, sag=50):
    n = int((x1 - x0) / 60)
    for k in range(n):
        u0, u1 = k / n, (k + 1) / n
        ya = y + sag * 4 * u0 * (1 - u0)
        yb = y + sag * 4 * u1 * (1 - u1)
        xa, xb = x0 + (x1 - x0) * u0, x0 + (x1 - x0) * u1
        cc = (0xE2453C, 0xFFD23C, 0x4DABF7, 0x8CE07A, 0xB46BFF)[k % 5]
        shape(c, poly_path([(xa, ya), (xb, yb), ((xa + xb) / 2, (ya + yb) / 2 + 60)]), cc, w=3)
    c.drawLine(x0, y, x1, y, stroke(0x6B5B4B, 2, 0))


def pigeon(c, x, y, s=1.0, flip=1):
    shape(c, ellipse_path(x, y - 22 * s, 30 * s, 20 * s), 0x9AA3AD, w=4)
    circle(c, x + 26 * s * flip, y - 40 * s, 13 * s, 0x8E96A3, w=4)
    c.drawLine(x + 36 * s * flip, y - 40 * s, x + 46 * s * flip, y - 36 * s, stroke(0xF29E2E, 4))
    c.drawLine(x, y - 4 * s, x, y, stroke(0xF29E2E, 3))


# =========================================================================== 1. modern avenue
def avenida(c):
    S._vgrad(c, X0, -900, X1, 1000, 0x6FB6EE, 0xFFE0BD)
    glow(c, 1320, 60, 520, 0xFFF0B0, 200)
    circle(c, 1320, 60, 90, 0xFFF6D0, w=0)
    for (x, y, s) in ((-300, -500, 1.4), (420, -620, 1.1), (900, -380, 1.2)):
        S._cloud(c, x, y, s)
    skyline(c, 1000, 0xA9C4E2, 2, 500, 1300, win=0xDCEBFA)
    haze(c, 200, 1000, 0xFFE6C9, 120)
    road_top = 1000
    xs = [(-620, 330, 0xF29A76, 0xE2453C, "PIZZA", 0xFFFFFF, None),
          (-290, 340, 0xF7D488, 0x2F8F6B, "PADARIA", 0xFFFFFF, goods_bread),
          (50, 300, 0x9DC7E8, 0xB46BFF, "MODA", 0xFFE066, goods_clothes),
          (350, 360, 0xF4B7C9, 0xFF6FA8, "SORVETES", 0xFFFFFF, goods_cream),
          (710, 330, 0xB9E2C4, 0x2F6FB5, "CAFÉ", 0xFFFFFF, goods_bread),
          (1040, 320, 0xD9C2F0, 0xFF8A3D, "LIVROS", 0xFFFFFF, None),
          (1360, 340, 0xF29A76, 0x3E8E41, "FLORES", 0xFFFFFF, None)]
    for k, (x, w, wall, aw, sg, sc, gd) in enumerate(xs):
        building(c, x, w, road_top - 280, 700 + (k * 173) % 400, shade(wall, 0.05), seed=k, balcony=k % 2 == 0)
        shop(c, x, w, road_top - 20, wall, aw, sg, sc, gd)
    c.drawRect(skia.Rect.MakeLTRB(X0, road_top - 20, X1, road_top + 30), fill(0xCFC8BC))     # far sidewalk
    S._vgrad(c, X0, road_top + 30, X1, 1230, 0x5B6072, 0x4A4F60)                             # the road
    for x in range(-560, 1700, 220):
        c.drawRect(skia.Rect.MakeXYWH(x, 1122, 110, 12), fill(0xF2F2F2, 200))
    for k in range(9):                                                                        # crosswalk
        c.drawRect(skia.Rect.MakeXYWH(-520 + k * 46, road_top + 44, 26, 176), fill(0xF2F2F2, 220))
    car(c, 140, 1110, 0.9, 0x4DABF7)
    car(c, 1180, 1215, 1.0, 0xFFC928, flip=-1)
    c.drawRect(skia.Rect.MakeLTRB(X0, 1230, X1, 1258), fill(0xA9A397))                       # curb
    S._vgrad(c, X0, 1258, X1, 2600, 0xE8DFCF, 0xD2C6B1)                                      # near sidewalk
    for y in range(1258, 2600, 110):
        c.drawLine(X0, y, X1, y, stroke(0xC4B8A2, 3))
    for x in range(-600, 1700, 160):
        c.drawLine(x, 1258, x - 140, 2600, stroke(0xC4B8A2, 3))
    shafts(c, [[(1150, -200), (1420, -200), (700, 2600), (300, 2600)],
               [(1500, -200), (1620, -200), (1240, 2600), (1060, 2600)]], 0xFFF1C9, 34)
    for x in (-420, 1500, 230, 880):
        tree(c, x, 1290, 1.25 if x in (-420, 1500) else 1.0, seed=x)
    planter(c, 1060, 1300, 0.8, seed=5)
    planter(c, 20, 1300, 0.8, seed=6, flowers=(0xB46BFF, 0xFFFFFF, 0xFF8A3D))
    for x in (-200, 1250):
        lamp(c, x, 1290, 640)
    shape(c, rrect_path(-560, 600, 26, 690, 6), 0x2F3442, w=4)                              # traffic light
    shape(c, rrect_path(-600, 480, 106, 250, 18), 0x2F3442, w=5)
    for k, cc in enumerate((0x5A2020, 0x5A4A20, 0x46E06A)):
        circle(c, -547, 530 + k * 74, 28, cc, w=3)
    glow(c, -547, 678, 90, 0x46E06A, 120)


# =========================================================================== 2. the school, outside
def escola(c):
    S._vgrad(c, X0, -900, X1, 1200, 0x76BDF2, 0xFFE6C2)
    glow(c, -350, 0, 600, 0xFFF0B0, 190)
    S._cloud(c, 1200, -520, 1.4)
    S._cloud(c, -100, -650, 1.1)
    for x in range(-640, 1760, 150):
        tree(c, x, 1150, 1.05, color=0x6DBA63, seed=x)
    base = 1250
    shape(c, rrect_path(-420, 160, 1920, base - 160, 8), 0xE07A5F, w=8, k=0.12)                # wings, brick
    r = random.Random(7)
    for y in range(180, base, 34):
        off = 0 if (y // 34) % 2 else 40
        for x in range(-420 + off, 1500, 80):
            c.drawRect(skia.Rect.MakeXYWH(x, y, 76, 30), fill(shade(0xE07A5F, r.uniform(-0.08, 0.04)), 90))
    c.drawRect(skia.Rect.MakeLTRB(-430, 150, 1510, 190), fill(0xFFF4E0))
    for row, y in enumerate((260, 620)):                                                         # windows
        for x in list(range(-370, 230, 150)) + list(range(860, 1460, 150)):
            shape(c, rrect_path(x, y, 100, 220, 8), 0xFFFFFF, w=5)
            shape(c, rrect_path(x + 10, y + 10, 80, 200, 6), 0xBFE3F7 if (x + row) % 3 else 0xFFE7A6, w=3)
            c.drawLine(x + 50, y + 10, x + 50, y + 210, stroke(0xFFFFFF, 6))
            c.drawLine(x + 10, y + 100, x + 90, y + 100, stroke(0xFFFFFF, 6))
            planter(c, x + 50, y + 262, 0.42, seed=x + row) if row == 0 else None
    shape(c, rrect_path(260, -330, 560, base + 330, 8), 0xF1E3C8, w=8, k=0.1)                   # central tower
    shape(c, poly_path([(220, -320), (540, -560), (860, -320)]), 0x2F5DA8, w=8, k=0.12)
    circle(c, 540, -180, 110, 0xFFFFFF, w=8)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        c.drawLine(540 + math.cos(a) * 86, -180 + math.sin(a) * 86, 540 + math.cos(a) * 98,
                   -180 + math.sin(a) * 98, stroke(INK, 5))
    c.drawLine(540, -180, 540, -255, stroke(INK, 9))
    c.drawLine(540, -180, 595, -180, stroke(INK, 9))
    shape(c, rrect_path(290, -20, 500, 110, 18), 0x2F5DA8, w=7)
    text(c, "ESCOLA MUNICIPAL", 540, 52, 52, 0xFFFFFF)
    for x in (330, 690):
        shape(c, rrect_path(x, 160, 60, 520, 8), 0xFFFFFF, w=6)
    shape(c, rrect_path(370, 700, 340, base - 700, 160), 0x8B5A3C, w=8)                          # door arch
    shape(c, rrect_path(395, 760, 140, base - 760, 10), 0x3D7CC9, w=6)
    shape(c, rrect_path(545, 760, 140, base - 760, 10), 0x3D7CC9, w=6)
    for x in (420, 570):
        shape(c, rrect_path(x, 800, 90, 150, 8), 0xBFE3F7, w=4)
    for k in range(3):                                                                           # steps
        shape(c, rrect_path(320 - k * 40, base + k * 34, 440 + k * 80, 36, 6), 0xD8D2C6, w=5)
    S._vgrad(c, X0, base, X1, 2600, 0xD9D4C8, 0xC5BEB0)
    for y in range(base + 100, 2600, 140):
        c.drawLine(X0, y, X1, y, stroke(0xB8B0A0, 3))
    for k in range(6):                                                                            # hopscotch
        shape(c, rrect_path(1150 + (k % 2) * 0, 1560 + k * 90, 110, 86, 6), 0xFFFFFF, w=0, a=110)
        text(c, str(k + 1), 1205, 1620 + k * 90, 44, 0xFFFFFF)
    c.drawLine(-180, base + 100, -180, -300, stroke(0xC9CFD6, 12))                               # flag pole
    shape(c, poly_path([(-174, -290), (60, -250), (-174, -160)], smooth=False), 0x3FA34D, w=5)
    circle(c, -110, -225, 30, 0xFFD23C, w=3)
    bus(c, -400, base + 90, 0.9)
    for x in (900, 1300):
        bench(c, x, base + 120, 0.9, 0x2F6FB5)
    shafts(c, [[(-500, -300), (-260, -300), (500, 2600), (100, 2600)]], 0xFFF4CC, 36)


# =========================================================================== 3. decorated classroom
def sala(c):
    S._vgrad(c, X0, -900, X1, 1050, 0xFFF3DC, 0xFBE3BE)
    S._vgrad(c, X0, 1050, X1, G, 0x86C3A8, 0x6DAE92)                                            # wainscot
    c.drawRect(skia.Rect.MakeLTRB(X0, 1040, X1, 1068), fill(0xFFFFFF))
    for x in range(-600, 1700, 120):
        c.drawLine(x, 1080, x, G - 10, stroke(0x5E9C82, 4))
    for k in range(2):                                                                          # big windows
        wx = -560 + k * 300
        shape(c, rrect_path(wx, 180, 260, 640, 10), 0xFFFFFF, w=7)
        S._vgrad(c, wx + 14, 194, wx + 246, 806, 0x86CFFF, 0xD6F0FF)
        circle(c, wx + 140, 780, 120, 0x6DBA63, w=0)
        S._cloud(c, wx + 110, 330, 0.7)
        c.drawLine(wx + 130, 194, wx + 130, 806, stroke(0xFFFFFF, 10))
        c.drawLine(wx + 14, 500, wx + 246, 500, stroke(0xFFFFFF, 10))
        shape(c, rrect_path(wx - 20, 820, 300, 26, 6), 0xFFFFFF, w=5)
        planter(c, wx + 130, 830, 0.45, seed=k + 20)
        shape(c, poly_path([(wx - 30, 150), (wx + 60, 150), (wx + 40, 860), (wx - 40, 860)]), 0xFF8A80, w=5, k=0.15)
    shape(c, rrect_path(90, 230, 900, 560, 18), 0x8B5A30, w=10)                                  # chalkboard
    shape(c, rrect_path(120, 260, 840, 500, 10), 0x2F5D45, w=6, k=0.10)
    text(c, "BEM-VINDOS!", 540, 380, 84, 0xF2F2F2)
    text(c, "2 + 2 = 4", 380, 520, 54, 0xF7E27A)
    circle(c, 760, 520, 50, 0x2F5D45, w=0)
    c.drawCircle(760, 520, 46, stroke(0xF2F2F2, 5))
    for k in range(8):
        a = k / 8 * 2 * math.pi
        c.drawLine(760 + math.cos(a) * 60, 520 + math.sin(a) * 60, 760 + math.cos(a) * 82, 520 + math.sin(a) * 82,
                   stroke(0xF2F2F2, 5))
    text(c, "O SOL", 760, 640, 40, 0xF2F2F2)
    shape(c, rrect_path(140, 790, 800, 30, 6), 0x8B5A30, w=5)
    for k, ch_ in enumerate("ABCDEFGH"):                                                        # alphabet banner
        shape(c, rrect_path(110 + k * 110, 90, 90, 110, 10),
              (0xE2453C, 0xFFD23C, 0x4DABF7, 0x8CE07A, 0xB46BFF, 0xFF8A3D, 0xFF6FA8, 0x3E8E41)[k], w=5)
        text(c, ch_, 155 + k * 110, 170, 64, 0xFFFFFF)
    shape(c, rrect_path(1060, 180, 300, 380, 12), 0x1E2A4A, w=7)                                 # planets poster
    for k, (cc, rr) in enumerate(((0xFFC928, 46), (0xE07A5F, 18), (0x4DABF7, 24), (0xE8C15A, 34))):
        circle(c, 1110 + k * 70, 300 + (k % 2) * 90, rr, cc, w=3)
    c.drawOval(skia.Rect.MakeLTRB(1270, 395, 1350, 415), stroke(0xE8C15A, 4))
    text(c, "PLANETAS", 1210, 520, 40, 0xFFFFFF)
    shape(c, rrect_path(1400, 230, 260, 200, 10), 0xBFE3F7, w=6)                                # world map
    for (x, y, rx, ry) in ((1460, 300, 40, 30), (1490, 370, 22, 34), (1570, 300, 50, 28), (1600, 380, 26, 20)):
        shape(c, ellipse_path(x, y, rx, ry), 0x8CE07A, w=3)
    shape(c, rrect_path(1100, 640, 440, G - 640, 8), 0xA86E3A, w=7)                              # bookshelf
    for row, y in enumerate((700, 900, 1100)):
        c.drawRect(skia.Rect.MakeLTRB(1110, y + 170, 1530, y + 186), fill(0x7E4E2A))
        r = random.Random(row)
        x = 1120
        while x < 1500:
            bw = r.uniform(24, 40)
            bh = r.uniform(110, 160)
            shape(c, rrect_path(x, y + 170 - bh, bw, bh, 3),
                  r.choice((0xE2453C, 0x4DABF7, 0xFFD23C, 0x3E8E41, 0xB46BFF)), w=3)
            x += bw + 3
    circle(c, 1250, 560, 70, 0x4DABF7, w=6)                                                       # globe
    for (x, y, rx, ry) in ((1225, 540, 26, 18), (1275, 585, 20, 14)):
        shape(c, ellipse_path(x, y, rx, ry), 0x8CE07A, w=0)
    c.drawLine(1250, 630, 1250, 640, stroke(INK, 10))
    planter(c, 1440, 640, 0.6, seed=9, flowers=(0x8CE07A,))
    circle(c, -470 + 860, -40, 70, 0xFFFFFF, w=7)                                                 # clock
    c.drawLine(390, -40, 390, -90, stroke(INK, 7))
    c.drawLine(390, -40, 425, -40, stroke(INK, 7))
    bunting(c, -600, 1680, -260, 80)
    S._vgrad(c, X0, G - 10, X1, 2600, 0xD7A46B, 0xB9844E)                                       # wooden floor
    for k, y in enumerate(range(int(G), 2600, 70)):
        c.drawLine(X0, y, X1, y, stroke(0xA97540, 3))
        for x in range(-600 + (k % 2) * 130, 1700, 260):
            c.drawLine(x, y, x, y + 70, stroke(0xA97540, 3))
    shafts(c, [[(-560, 200), (-300, 200), (500, 2600), (60, 2600)],
               [(-260, 200), (0, 200), (900, 2600), (520, 2600)]], 0xFFF4C8, 40)


# =========================================================================== 4. school hallway
def corredor(c):
    S._rect(c, X0, -900, X1, -120, 0xEDE6DA)                                                     # ceiling
    for x in range(-500, 1700, 420):
        shape(c, rrect_path(x, -170, 260, 40, 10), 0xFFFBE8, w=4)
        shafts(c, [[(x, -130), (x + 260, -130), (x + 330, G), (x - 70, G)]], 0xFFF6D8, 30)
    S._vgrad(c, X0, -120, X1, 1000, 0xFBEFD3, 0xF1DDB4)
    c.drawRect(skia.Rect.MakeLTRB(X0, 1000, X1, G), fill(0x5E8FCB))
    for x in range(-600, 1700, 60):
        c.drawLine(x, 1000, x, G, stroke(0x5280BD, 3))
    c.drawRect(skia.Rect.MakeLTRB(X0, 990, X1, 1012), fill(0xFFFFFF))
    shape(c, rrect_path(-60, -60, 1200, 120, 20), 0xFFD23C, w=7)                                  # banner
    text(c, "BEM-VINDOS DE VOLTA!", 540, 30, 70, INK)
    for gx, gc in ((-560, 0xE2453C), (1280, 0xF2B233)):                                          # lockers
        for k in range(4):
            lx = gx + k * 100
            shape(c, rrect_path(lx, 420, 96, G - 430, 6), gc, w=5, k=0.14)
            for v in range(4):
                c.drawLine(lx + 22, 470 + v * 18, lx + 74, 470 + v * 18, stroke(shade(gc, -0.25), 5))
            c.drawRect(skia.Rect.MakeXYWH(lx + 70, 820, 12, 40), fill(0xDDE3EA))
    for dx, nm in ((-120, "SALA 3"), (880, "SALA 4")):                                           # doors
        shape(c, rrect_path(dx, 520, 300, G - 520, 8), 0xFFFFFF, w=6)
        shape(c, rrect_path(dx + 22, 545, 256, G - 545, 6), 0x8B5A3C, w=5, k=0.12)
        shape(c, rrect_path(dx + 80, 590, 140, 180, 8), 0xBFE3F7, w=4)
        c.drawCircle(dx + 240, 1000, 14, fill(0xF2D16B))
        shape(c, rrect_path(dx + 70, 440, 160, 60, 10), 0x2F5DA8, w=4)
        text(c, nm, dx + 150, 486, 36, 0xFFFFFF)
    shape(c, rrect_path(250, 300, 560, 360, 12), 0x8B5A30, w=7)                                   # bulletin board
    shape(c, rrect_path(270, 320, 520, 320, 8), 0xD9A066, w=3, k=0.05)
    for (x, y, w_, h_, cc, rot) in ((300, 350, 150, 120, 0xFFFFFF, -4), (480, 340, 140, 170, 0xFFF59D, 3),
                                    (650, 360, 120, 110, 0xB3E5FC, -2), (320, 500, 180, 110, 0xF8BBD0, 2),
                                    (540, 530, 200, 90, 0xFFFFFF, -3)):
        c.save()
        c.rotate(rot, x + w_ / 2, y)
        shape(c, rrect_path(x, y, w_, h_, 4), cc, w=3)
        for j in range(3):
            c.drawLine(x + 14, y + 30 + j * 22, x + w_ - 14, y + 30 + j * 22, stroke(0x9A9AA0, 4))
        c.drawCircle(x + w_ / 2, y + 6, 9, fill(0xE2453C))
        c.restore()
    text(c, "FEIRA DE CIÊNCIAS", 540, 690, 40, 0x2F5DA8)
    shape(c, rrect_path(330, 760, 420, 330, 10), 0x7E4E2A, w=7)                                   # trophy case
    shape(c, rrect_path(350, 780, 380, 290, 6), 0xD6EEF8, w=4, k=0.0)
    for k, (tx, th) in enumerate(((420, 150), (540, 200), (660, 130))):
        shape(c, poly_path([(tx - 34, 900 - th + 120), (tx + 34, 900 - th + 120), (tx + 16, 960), (tx - 16, 960)]),
              0xF2C230, w=4)
        shape(c, rrect_path(tx - 30, 960, 60, 30, 4), 0x8B5A3C, w=3)
    c.drawLine(360, 790, 460, 1060, stroke(0xFFFFFF, 6, 120))
    c.drawRect(skia.Rect.MakeLTRB(350, 925, 730, 935), fill(0x7E4E2A))
    S._vgrad(c, X0, G - 10, X1, 2600, 0xEEE8DC, 0xD9D0BE)                                        # glossy floor
    for k, y in enumerate(range(int(G), 2600, 120)):
        for x in range(-600 + (k % 2) * 120, 1700, 240):
            c.drawRect(skia.Rect.MakeXYWH(x, y, 120, 120), fill(0xD2C7B2, 120))
    for x in range(-500, 1700, 420):
        c.drawOval(skia.Rect.MakeLTRB(x - 20, G + 60, x + 280, G + 150), fill(0xFFFFFF, 70))


# =========================================================================== 5. the square (day / night)
def _praca(c, night=False):
    if night:
        S._vgrad(c, X0, -900, X1, 1250, 0x1B1F4A, 0xC0607A)
        r = random.Random(3)
        for _ in range(70):
            c.drawCircle(r.uniform(X0, X1), r.uniform(-900, 300), r.uniform(2, 5), fill(0xFFFFFF, r.randint(120, 255)))
        circle(c, 1300, -500, 80, 0xFFF4D6, w=0)
        glow(c, 1300, -500, 260, 0xFFF4D6, 120)
    else:
        S._vgrad(c, X0, -900, X1, 1250, 0x6FB6EE, 0xFFD9B0)
        glow(c, 1250, -120, 560, 0xFFF0B0, 200)
        for (x, y, s) in ((-250, -560, 1.3), (700, -700, 1.0), (1450, -420, 0.9)):
            S._cloud(c, x, y, s)
    skyline(c, 1000, 0x3A3F72 if night else 0xB5CBE6, 5, 400, 1000, win=0xFFE7A6 if night else None)
    haze(c, 300, 1000, 0xC0607A if night else 0xFFE3C2, 110)
    for k, (x, w, wall) in enumerate(((-620, 300, 0xF6B26B), (-330, 280, 0xF4B7C9), (1100, 300, 0x9DC7E8),
                                      (1390, 300, 0xB9E2C4))):
        building(c, x, w, 1060, 640 + k * 70, shade(wall, -0.35) if night else wall, seed=k + 10,
                 win=0x6A6FA8 if night else 0xBFE3F7, balcony=True)
    for x in range(-640, 1760, 170):                                                            # tree line
        tree(c, x, 1150, 0.95, color=0x2F6B43 if night else 0x5DAE54, seed=x + 3)
    c.save()                                                                                    # bandstand
    c.translate(-330, 1180)
    shape(c, rrect_path(-260, -70, 520, 70, 6), 0xF1E3C8, w=6)
    for k in range(5):
        c.drawLine(-220 + k * 110, -70, -220 + k * 110, -400, stroke(0xFFFFFF, 14))
    shape(c, poly_path([(-300, -390), (0, -560), (300, -390)]), 0xE2453C, w=7, k=0.12)
    circle(c, 0, -575, 22, 0xFFD23C, w=4)
    for k in range(10):
        c.drawLine(-240 + k * 54, -70, -240 + k * 54, -150, stroke(0xFFFFFF, 6))
    c.drawLine(-260, -150, 260, -150, stroke(0xFFFFFF, 8))
    c.restore()
    c.save()                                                                                    # ice-cream kiosk
    c.translate(840, 1220)
    c.scale(0.85, 0.85)
    shape(c, rrect_path(-150, -260, 300, 260, 12), 0xFFFFFF, w=6)
    for k in range(5):
        c.drawRect(skia.Rect.MakeXYWH(-150 + k * 60, -260, 30, 260), fill(0xFF8FB1, 160))
    shape(c, poly_path([(-200, -260), (0, -420), (200, -260)]), 0xFF6FA8, w=6)
    shape(c, rrect_path(-120, -350, 240, 60, 14), 0xFFFFFF, w=5)
    text(c, "SORVETE", 0, -308, 40, 0xFF4F8B)
    c.restore()
    S._vgrad(c, X0, 1150, X1, 2600, 0x8C8A9A if night else 0xF1E6D2, 0x6F6E80 if night else 0xE3D3B8)
    wave = 0x3A3A48 if night else 0x5A5A68
    for k in range(9):                                                                         # Portuguese pavement
        pth = skia.Path()
        y0 = 1290 + k * 140
        pth.moveTo(X0, y0)
        for x in range(-600, 1700, 200):
            pth.quadTo(x + 50, y0 - 46, x + 100, y0)
            pth.quadTo(x + 150, y0 + 46, x + 200, y0)
        c.drawPath(pth, stroke(wave, 16, 90))
    c.save()                                                                                    # fountain
    c.translate(1260, 1270)
    shape(c, ellipse_path(0, 0, 400, 70), 0xD9D2C6, w=7)
    shape(c, ellipse_path(0, -14, 360, 50), 0x6EC8FF, w=4)
    shape(c, rrect_path(-40, -330, 80, 320, 12), 0xE7E0D2, w=6)
    shape(c, ellipse_path(0, -330, 170, 32), 0xD9D2C6, w=6)
    shape(c, ellipse_path(0, -338, 140, 20), 0x6EC8FF, w=3)
    shape(c, rrect_path(-20, -470, 40, 140, 10), 0xE7E0D2, w=5)
    circle(c, 0, -480, 30, 0xF2C230, w=4)
    for sd in (-1, 1):
        for k, rr in enumerate((120, 200)):
            pth = skia.Path()
            pth.moveTo(0, -470 + k * 140)
            pth.quadTo(sd * rr * 0.7, -560 + k * 140, sd * rr, -340 + k * 300)
            c.drawPath(pth, stroke(0xBFE9FF, 10, 210))
    c.restore()
    for x in (-20, 1010):
        planter(c, x, 1300, 0.9, seed=x + 9)
    for x in (160, 560):
        bench(c, x, 1290, 0.8, 0x8B5A3C)
    for x in (-500, 1580):
        lamp(c, x, 1310, 700, on=night)
    string_lights(c, -500 + 70, 540, 610, 80, on=night)
    string_lights(c, 540, 1580 + 70, 610, 80, on=night, seed=5)
    for (x, fl) in ((300, 1), (760, -1), (840, 1)):
        pigeon(c, x, 1330, 1.0, fl)
    if not night:
        shafts(c, [[(1100, -300), (1400, -300), (700, 2600), (300, 2600)]], 0xFFF1C9, 30)


def praca(c):
    _praca(c, False)


def praca_noite(c):
    _praca(c, True)


# =========================================================================== 6. the dream (romance / wedding)
def sonho2(c):
    S._vgrad(c, X0, -900, X1, G, 0xFFB3D1, 0xFFE9F2)
    glow(c, 540, 500, 900, 0xFFFFFF, 200)
    r = random.Random(8)
    for _ in range(40):
        x, y = r.uniform(X0, X1), r.uniform(-900, 1300)
        sz = r.uniform(14, 34)
        pth = skia.Path()
        pth.moveTo(x, y + sz * 0.9)
        pth.cubicTo(x - sz * 1.6, y - sz * 0.3, x - sz * 0.5, y - sz * 1.4, x, y - sz * 0.4)
        pth.cubicTo(x + sz * 0.5, y - sz * 1.4, x + sz * 1.6, y - sz * 0.3, x, y + sz * 0.9)
        c.drawPath(pth, fill((0xFF6FA8, 0xFFFFFF, 0xFF8FB1)[_ % 3], 170))
    for (x, y, s) in ((-300, 200, 1.6), (1380, 120, 1.5), (300, -400, 1.2), (900, -300, 1.3)):
        S._cloud(c, x, y, s)
    for sd in (-1, 1):                                                                       # rows of chairs
        for k in range(3):
            for j in range(2):
                x = 540 + sd * (420 + j * 200 + k * 60)
                y = 1280 + k * 40
                shape(c, rrect_path(x - 60, y - 160, 120, 150, 14), 0xFFFFFF, w=5)
                c.drawCircle(x, y - 170, 22, fill(0xFF8FB1))
    pth = skia.Path()                                                                         # flower arch
    pth.addArc(skia.Rect.MakeLTRB(240, 520, 840, 1600), 180, 180)
    c.drawPath(pth, stroke(0xFFFFFF, 34))
    for k in range(26):
        a = math.pi + k / 25 * math.pi
        x, y = 540 + math.cos(a) * 300, 1060 + math.sin(a) * 540
        circle(c, x, y, 26, (0xFF6FA8, 0xFFFFFF, 0xFFD23C, 0xB46BFF)[k % 4], w=3)
        c.drawCircle(x + 22, y + 14, 12, fill(0x5DAE54))
    for x in (240, 840):
        c.drawLine(x, 1060, x, G, stroke(0xFFFFFF, 30))
    for x in (380, 700):                                                                       # bells
        c.drawLine(x, 520, x, 600, stroke(0xF2C230, 4))
        shape(c, poly_path([(x - 40, 680), (x - 26, 610), (x, 596), (x + 26, 610), (x + 40, 680)]), 0xF2C230, w=4)
    S._vgrad(c, X0, G - 10, X1, 2600, 0xFFF1F6, 0xFFD6E6)
    shape(c, poly_path([(440, G - 10), (640, G - 10), (900, 2600), (180, 2600)]), 0xFFFFFF, w=0)
    for k in range(20):
        x = r.uniform(200, 880)
        y = r.uniform(G + 40, 2500)
        c.drawCircle(x, y, 10, fill(0xFF6FA8, 200))


# =========================================================================== 7. Beto's bedroom (evening)
def quarto(c):
    S._vgrad(c, X0, -900, X1, G, 0x5B6FB8, 0x7F8FD0)
    r = random.Random(11)
    for _ in range(60):                                                    # star wallpaper
        E4 = (r.uniform(X0, X1), r.uniform(-900, G - 40))
        c.drawCircle(E4[0], E4[1], r.uniform(4, 8), fill(0xFFE7A6, 150))
    c.save()
    c.translate(420, 380)                                                  # wall decor at eye level
    shape(c, rrect_path(-520, 180, 420, 520, 12), 0xFFFFFF, w=7)           # window, sunset outside
    S._vgrad(c, -506, 194, -114, 686, 0xFF9E7A, 0xFFD9A0)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-506, 194, -114, 686))
    skyline(c, 686, 0x7A5A8C, 21, 80, 260, 40, 90)
    c.restore()
    c.drawLine(-310, 194, -310, 686, stroke(0xFFFFFF, 10))
    for sx in (-560, -120):
        shape(c, poly_path([(sx, 150), (sx + 80, 150), (sx + 60, 760), (sx - 20, 760)]), 0xE2453C, w=5, k=0.15)
    c.save()
    c.translate(-900, 0)
    shape(c, rrect_path(-40, 200, 300, 380, 10), 0x1E2A4A, w=7)            # rocket poster
    shape(c, poly_path([(110, 250), (150, 340), (150, 470), (70, 470), (70, 340)]), 0xFFFFFF, w=5)
    circle(c, 110, 380, 22, 0x4DABF7, w=4)
    shape(c, poly_path([(80, 470), (110, 540), (140, 470)]), 0xFF8A3D, w=4)
    text(c, "ESPAÇO", 110, 560, 36, 0xFFD23C)
    c.restore()
    c.translate(-540, 0)
    shape(c, rrect_path(820, 180, 260, 320, 12), 0xFFFFFF, w=7)            # a photo of Letícia, with hearts
    S._vgrad(c, 838, 198, 1062, 430, 0xFFD6E6, 0xFFB3D1)
    circle(c, 950, 320, 70, 0xF6C9A4, w=5)
    shape(c, poly_path([(870, 300), (880, 240), (950, 220), (1020, 240), (1030, 300), (1040, 420), (1000, 420),
                        (990, 300), (910, 300), (900, 420), (860, 420)]), 0xE8C15A, w=5)
    c.drawCircle(925, 320, 8, fill(INK))
    c.drawCircle(975, 320, 8, fill(INK))
    text(c, "LETÍCIA", 950, 480, 34, 0xF0506E)
    for (hx, hy) in ((830, 190), (1080, 230), (1070, 500)):
        from .character import _heart
        _heart(c, hx, hy, 30, 0xF0506E)
    shape(c, rrect_path(1180, 300, 420, 40, 8), 0x8B5A3C, w=5)             # shelf with toys
    circle(c, 1250, 260, 40, 0xFFD23C, w=5)
    shape(c, rrect_path(1320, 200, 70, 100, 10), 0x4DABF7, w=5)
    shape(c, poly_path([(1440, 300), (1480, 200), (1520, 300)]), 0xE2453C, w=5)
    c.restore()
    shape(c, rrect_path(-600, 980, 520, 40, 8), 0xA86E3A, w=6)             # desk + lamp + books
    for lx in (-560, -140):
        c.drawLine(lx, 1020, lx, G, stroke(0x7E4E2A, 16))
    c.drawLine(-200, 980, -230, 820, stroke(0x2F3442, 10))
    shape(c, poly_path([(-290, 830), (-170, 830), (-200, 770), (-260, 770)]), 0xFFD23C, w=5)
    glow(c, -230, 880, 260, 0xFFD27A, 170)
    for k, cc in enumerate((0xE2453C, 0x3E8E41, 0x4DABF7)):
        shape(c, rrect_path(-560 + k * 46, 860, 40, 120, 4), cc, w=4)
    shape(c, rrect_path(1060, 1060, 640, 380, 30), 0x3D7CC9, w=7)          # bed
    shape(c, rrect_path(1020, 900, 60, 560, 14), 0x8B5A3C, w=6)
    shape(c, rrect_path(1100, 1000, 220, 100, 40), 0xFFFFFF, w=6)
    for k in range(5):
        c.drawLine(1080 + k * 120, 1080, 1120 + k * 120, 1430, stroke(0x2F5DA8, 6))
    S._vgrad(c, X0, G - 10, X1, 2600, 0xB98A5E, 0x9C7049)                   # floor + rug
    for y in range(int(G), 2600, 70):
        c.drawLine(X0, y, X1, y, stroke(0x8E6440, 3))
    shape(c, ellipse_path(540, G + 160, 520, 120), 0x8CE07A, w=6)
    c.drawOval(skia.Rect.MakeLTRB(120, G + 80, 960, G + 240), stroke(0xFFFFFF, 6))
    shafts(c, [[(-500, 200), (-120, 200), (700, 2600), (200, 2600)]], 0xFFC98A, 40)


S.SCENES.update(quarto=quarto)


S.SCENES.update(avenida=avenida, escola=escola, sala=sala, corredor=corredor, praca=praca, praca_noite=praca_noite,
                sonho2=sonho2)


# =========================================================================== foreground layers (shot front=)
def _view(cam):
    cx, cy, z = cam
    return cx - 540 / z, cy - 960 / z, cx + 540 / z, cy + 960 / z


def fg_leaves(cam, color=0x2F6B43, night=False):
    """Blurred bushes in the bottom corners (shot through the plants)."""
    l, t, r, b = _view(cam)
    w = r - l
    p = skia.Paint(AntiAlias=True, Color=col(0x1C2E3A if night else color, 235))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * 0.022))
    rr = random.Random(2)
    def fn(c):
        for sd, x in ((-1, l), (1, r)):
            for k in range(7):
                c.drawCircle(x - sd * rr.uniform(0, w * 0.16), b - rr.uniform(0, w * 0.22), w * rr.uniform(0.07, 0.11), p)
    return fn


def fg_desk(cam):
    """A blurred desk corner and a pencil cup in the front of the classroom."""
    l, t, r, b = _view(cam)
    w = r - l
    p = skia.Paint(AntiAlias=True, Color=col(0x9A6233, 245))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * 0.01))
    q = skia.Paint(AntiAlias=True, Color=col(0x4DABF7, 245))
    q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * 0.01))
    def fn(c):
        c.drawRect(skia.Rect.MakeLTRB(l - 20, b - w * 0.12, l + w * 0.36, b + 20), p)
        c.drawRect(skia.Rect.MakeLTRB(l + w * 0.18, b - w * 0.24, l + w * 0.28, b - w * 0.12), q)
    return fn


def fg_crowd(cam, n=7, seed=1):
    """Dark blurred heads and raised phones in front: we are inside the audience."""
    l, t, r, b = _view(cam)
    w = r - l
    rr = random.Random(seed)
    p = skia.Paint(AntiAlias=True, Color=col(0x1A1424, 240))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * 0.006))
    scr = skia.Paint(AntiAlias=True, Color=col(0xBFE3F7, 240))
    def fn(c):
        for k in range(n):
            x = l + (k + 0.5) * w / n + rr.uniform(-w * 0.03, w * 0.03)
            hr = w * rr.uniform(0.07, 0.09)
            y = b - hr * 0.7
            c.drawCircle(x, y, hr, p)
            c.drawRect(skia.Rect.MakeLTRB(x - hr * 1.3, y + hr * 0.6, x + hr * 1.3, b + 40), p)
            if k % 2 == 0:
                px, py = x + hr * 0.6, y - hr * 1.8
                c.drawLine(x + hr * 0.4, y, px, py + hr * 0.4, skia.Paint(AntiAlias=True, Color=col(0x1A1424),
                                                                          StrokeWidth=hr * 0.35))
                c.drawRoundRect(skia.Rect.MakeLTRB(px - hr * 0.35, py - hr * 0.6, px + hr * 0.35, py + hr * 0.6),
                                hr * 0.1, hr * 0.1, p)
                c.drawRect(skia.Rect.MakeLTRB(px - hr * 0.27, py - hr * 0.5, px + hr * 0.27, py + hr * 0.5), scr)
    return fn
