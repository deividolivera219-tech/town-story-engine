"""Art for 'Beto ganhou dois padrinhos mágicos, mas se arrependeu!': two original floating magic godparents (round
sprite bodies, butterfly wings, star wands, a sparkle tail instead of legs), a small school building that can vanish
or squeeze into a living room, money piles that bury the house, a birthday cake with a 14 candle."""
import math

import skia

from . import cenarios as CN
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle

FONT = "Montserrat-900.ttf"
KINDS = {0: dict(body=0xB197FC, dark=0x7048E8, hair=0xFFD43B, wing=0xC5F6FA),     # violet, golden tuft
         1: dict(body=0xFFA94D, dark=0xE8590C, hair=0x38D9A9, wing=0xFFDEEB)}     # orange, teal swirl


def star(c, x, y, r, color=0xFFD43B, w=4):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    shape(c, poly_path(pts), color, w=w, k=0.0)


def padrinho(c, x, y, s=1.0, ph=0.0, kind=0, mood=0, zap=0.0, a=1.0, flip=1.0):
    """mood 0 smile, 1 shock, 2 oops (wince grin), 3 proud. zap 0..1 raises the wand and lights the star."""
    if a <= 0.02:
        return
    K = KINDS[int(kind)]
    bob = math.sin(ph * 3.0 + kind) * 18
    c.saveLayerAlpha(None, int(255 * min(a, 1.0)))
    c.translate(x, y + bob)
    c.scale(s * flip, s)
    for k in range(6):                                                       # sparkle tail
        u = (ph * 1.5 + k / 6) % 1.0
        c.drawCircle(math.sin(u * 9 + k) * 14, 60 + u * 140, 10 * (1 - u) + 2, fill(K["hair"], int(220 * (1 - u))))
    flap = 0.75 + 0.25 * math.sin(ph * 18)
    for sd in (-1, 1):                                                       # butterfly wings
        c.save()
        c.scale(sd * flap, 1)
        for (dx, dy, rx, ry) in ((95, -130, 85, 65), (85, -40, 60, 45)):
            c.drawOval(skia.Rect.MakeLTRB(dx - rx, dy - ry, dx + rx, dy + ry), fill(K["wing"], 200))
            c.drawOval(skia.Rect.MakeLTRB(dx - rx, dy - ry, dx + rx, dy + ry), stroke(INK, 5))
        c.restore()
    shape(c, poly_path([(-70, -40), (70, -40), (40, 70), (0, 95), (-40, 70)], smooth=True), K["dark"], w=6)
    circle(c, 0, -150, 115, K["body"], w=6)                                  # head
    if kind == 0:                                                            # golden tuft
        for k, dx in enumerate((-40, 0, 40)):
            shape(c, poly_path([(dx - 28, -250), (dx, -330 - 20 * (k == 1)), (dx + 28, -250)]), K["hair"], w=5)
    else:                                                                    # teal swirl
        p = skia.Path()
        p.addCircle(0, -280, 45)
        c.drawPath(p, fill(K["hair"]))
        c.drawPath(p, stroke(INK, 5))
        c.drawArc(skia.Rect.MakeLTRB(-25, -305, 25, -255), 0, 270, False, stroke(INK, 5))
    star(c, 0, -360 if kind == 0 else -350, 26)
    m = int(mood)
    for sd in (-1, 1):                                                       # eyes
        ey = -165
        if m == 2:
            c.drawLine(sd * 42 - 18, ey - 6, sd * 42 + 18, ey + 6 * sd, stroke(INK, 7))
            continue
        r = 34 if m == 1 else 28
        circle(c, sd * 42, ey, r, 0xFFFFFF, w=5, k=0.0)
        c.drawCircle(sd * 42 + 4, ey + 4, 14 if m == 1 else 16, fill(INK))
        c.drawCircle(sd * 42 + 9, ey - 3, 5, fill(0xFFFFFF))
    if m == 1:
        circle(c, 0, -85, 26, 0x5C1A2E, w=5, k=0.0)
    elif m == 2:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-50, -105, 50, -70), 14, 14), fill(0xFFFFFF))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-50, -105, 50, -70), 14, 14), stroke(INK, 5))
        c.drawLine(-50, -88, 50, -88, stroke(INK, 3))
    else:
        c.drawArc(skia.Rect.MakeLTRB(-50, -130, 50, -70), 20, 140, False, stroke(INK, 7))
    for sd in (-1, 1):
        c.drawCircle(sd * 75, -110, 16, fill(0xFF8FAB, 150))
    wa = -60 - 80 * zap                                                      # wand arm
    hx, hy = 90 + 50 * math.cos(math.radians(wa)), -20 + 110 * math.sin(math.radians(wa))
    c.drawLine(60, -20, hx, hy, stroke(INK, 18))
    c.drawLine(60, -20, hx, hy, stroke(K["dark"], 10))
    tx, ty = hx + 40, hy - 90
    c.drawLine(hx, hy, tx, ty, stroke(INK, 10))
    c.drawLine(hx, hy, tx, ty, stroke(0xFFFFFF, 5))
    if zap > 0.05:
        CN.glow(c, tx, ty, 90 * zap + 20, 0xFFF3BF, int(230 * zap))
    star(c, tx, ty, 30 + 10 * zap)
    c.restore()


# =========================================================================== the school (world prop)
def escolinha(c, x, y, s=1.0, a=1.0):
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(255 * min(a, 1.0)))
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-300, -520, 600, 520, 8), 0xD9603B, w=7, k=0.1)
    shape(c, poly_path([(-330, -520), (0, -700), (330, -520)]), 0x8B3A2A, w=7)
    shape(c, rrect_path(-170, -640, 340, 70, 12), 0x1C7ED6, w=5)
    text(c, "ESCOLA", 0, -590, 54, 0xFFFFFF, name=FONT)
    for wx in (-200, -60, 80, 200):
        if abs(wx) > 100 or wx == -60:
            shape(c, rrect_path(wx - 45, -440, 90, 100, 8), 0xA5D8FF, w=5, k=0.0)
    shape(c, rrect_path(-60, -200, 120, 200, 10), 0x1C7ED6, w=6)
    c.drawLine(0, -200, 0, 0, stroke(INK, 4))
    c.restore()


def buraco(c, x, y, s=1.0, a=1.0):
    """An empty dirt lot where a school used to be."""
    if a <= 0.02:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, -10, 330, 50), 0xA0703F, w=6, k=0.0)
    c.drawLine(-200, -60, -200, -330, stroke(INK, 12))
    c.drawLine(-200, -60, -200, -330, stroke(0xC08A50, 6))
    shape(c, rrect_path(-320, -420, 240, 110, 10), 0xFFFFFF, w=5, k=0.0)
    text(c, "???", -200, -345, 60, 0xE2453C, name=FONT)
    c.restore()


# =========================================================================== money
def nota(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, rrect_path(-60, -30, 120, 60, 8), 0x8CE99A, w=4, k=0.0)
    c.drawCircle(0, 0, 18, stroke(0x2B8A3E, 4))
    text(c, "$", 0, 12, 30, 0x2B8A3E, name=FONT)
    c.restore()


def pilha(c, x, y, s=1.0, h=0.0, w_=900):
    """A heap of bills, h 0..1 of its full height (about 1300 px)."""
    if h <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    top = -1300 * h
    c.drawPath(poly_path([(-w_ / 2 - 120, 30), (-w_ / 2, top * 0.6), (-w_ / 4, top), (w_ / 4, top * 0.95),
                          (w_ / 2, top * 0.55), (w_ / 2 + 120, 30)], smooth=True), fill(0x69DB7C))
    rs = (x * 7 + 13) % 97
    for k in range(int(60 * h) + 6):
        rs = (rs * 31 + 17) % 997
        px = -w_ / 2 + (rs % 900) * w_ / 900
        py = top * 0.95 * ((rs * 7) % 100) / 100
        nota(c, px, py + 20, (rs % 60) - 30)
    c.restore()


def chuva_dinheiro(t0, t1, n=26):
    """Bills raining down over the screen."""
    def fn(c, t):
        u = t - t0
        for k in range(n):
            x = (k * 397) % 1080
            y = ((u * (500 + (k % 5) * 90) + k * 233) % 2200) - 200
            nota(c, x, y, math.sin(u * 3 + k) * 40, 1.1)
    return (t0, t1, fn)


# =========================================================================== birthday
def bolo(c, x, y, s=1.0, ph=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-150, -130, 300, 130, 20), 0xFFC9DE, w=6)
    shape(c, rrect_path(-150, -150, 300, 50, 20), 0xFFFFFF, w=6, k=0.0)
    text(c, "14", 0, -180, 110, 0x7048E8, name=FONT, outline=10)
    for dx in (-35, 35):
        f = 1 + 0.15 * math.sin(ph * 20 + dx)
        c.drawPath(poly_path([(dx - 10, -285), (dx, -285 - 34 * f), (dx + 10, -285)], smooth=True), fill(0xFFA94D))
    c.restore()
