"""Art for 'Beto ficou invisível e deu tudo errado!': the invisibility suit (lying on the street, floating, in a hand),
Beto's red BETO cap (worn over the head: it stays visible when he is invisible), and the small things that float
around on their own (soda can, ball, bread, bottle, papers, coffee cup, binoculars), plus the red alert overlay."""
import copy
import math

import skia

from . import character as ch
from . import cenarios as CN
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle

SUIT, SUIT2 = 0x8E7CFF, 0x5A4ACF
R = ch.HEAD_R


def _stars(c, pts, r=10):
    for x, y in pts:
        p = skia.Path()
        for k in range(10):
            a = math.pi / 2 + k * math.pi / 5
            rr = r if k % 2 == 0 else r * 0.45
            (p.moveTo if k == 0 else p.lineTo)(x + math.cos(a) * rr, y - math.sin(a) * rr)
        p.close()
        c.drawPath(p, fill(0xFFF3A0))


def suit_body(c, look, p, dims, top, hip_y):
    """Little stars on the magic suit."""
    if p.get("back"):
        return
    tw = dims[1] if isinstance(dims, (tuple, list)) else 120
    _stars(c, [(-tw * 0.25, top + 40), (tw * 0.22, top + 90), (-tw * 0.1, hip_y - 30), (tw * 0.3, top + 30)], 12)


def looks(base):
    L = dict(base)
    b = copy.copy(L["beto"])
    b.height = 1.12
    L["beto_rua"] = b
    s = copy.copy(b)
    s.shirt = s.sleeve = s.pants = SUIT
    s.shoes = SUIT2
    s.fx = dict(s.fx, body=suit_body)
    L["beto_roupa"] = s
    return L


# =========================================================================== the suit
def roupa(c, x, y, s=1.0, floor=1.0, glow=1.0, ph=0.0):
    """floor=1: lying crumpled on the street; floor=0: floating upright, as if worn by nobody."""
    c.save()
    c.translate(x, y + (0 if floor > 0.5 else math.sin(ph * 3) * 14))
    c.scale(s, s)
    if glow > 0.01:
        CN.glow(c, 0, -60 if floor > 0.5 else -300, 320, 0xC9BFFF, int(170 * glow))
    if floor > 0.5:
        shape(c, poly_path([(-230, 0), (-170, -60), (-40, -70), (60, -50), (210, -70), (250, -10), (120, 10),
                            (-90, 14)], smooth=True), SUIT, w=6)
        shape(c, rrect_path(-260, -40, 110, 50, 24), SUIT, w=5)                   # a sleeve
        shape(c, rrect_path(180, -60, 120, 44, 20), SUIT2, w=5)                   # a leg
        _stars(c, [(-120, -36), (20, -40), (140, -30)], 12)
    else:
        shape(c, rrect_path(-90, -560, 180, 260, 40), SUIT, w=6)                  # torso
        for sd in (-1, 1):
            shape(c, rrect_path(sd * 90 - 22 + sd * 10, -550, 44, 200, 20), SUIT, w=5)   # sleeves
            shape(c, rrect_path(sd * 45 - 26, -310, 52, 280, 22), SUIT, w=5)            # legs
        _stars(c, [(-40, -500), (30, -420), (-20, -350)], 14)
        c.drawLine(0, -560, 0, -640, stroke(INK, 8))                             # hanger
        p = skia.Path()
        p.moveTo(-90, -560)
        p.lineTo(0, -620)
        p.lineTo(90, -560)
        c.drawPath(p, stroke(0x8A8F99, 10))
    for k in range(5):                                                             # sparkle
        a = ph * 2 + k * 1.3
        _stars(c, [(math.cos(a) * 200, -120 - 80 * k + math.sin(a) * 40 - (0 if floor > 0.5 else 200))], 9)
    c.restore()


def hold_roupa(c, x, y):
    c.save()
    c.translate(x, y)
    c.scale(0.7, 0.7)
    shape(c, rrect_path(-60, 0, 120, 170, 30), SUIT, w=5)
    for sd in (-1, 1):
        shape(c, rrect_path(sd * 50 - 15, 160, 30, 120, 14), SUIT, w=4)
    _stars(c, [(-20, 50), (25, 110)], 10)
    c.restore()


# =========================================================================== the cap that gives him away
def bone(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-R * 0.92, 0)
    p.quadTo(-R * 0.9, -R * 0.95, 0, -R * 0.98)
    p.quadTo(R * 0.9, -R * 0.95, R * 0.92, 0)
    p.close()
    shape(c, p, 0xE2453C, w=6)
    shape(c, rrect_path(-R * 1.05, -R * 0.12, R * 1.55, R * 0.22, R * 0.1), 0xC23028, w=5)   # visor
    text(c, "BETO", 0, -R * 0.32, R * 0.38, 0xFFFFFF, name="Montserrat-900.ttf", outline=5)
    c.restore()


def over_bone(c, x, y):
    bone(c, x, y - R * 0.55)


# =========================================================================== things that float by themselves
def lata(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, rrect_path(-34, -100, 68, 110, 14), 0xE2453C, w=5)
    c.drawRect(skia.Rect.MakeLTRB(-34, -70, 34, -40), fill(0xFFFFFF))
    shape(c, rrect_path(-30, -110, 60, 14, 6), 0xC9CDD4, w=4)
    c.restore()


def hold_lata(c, x, y):
    lata(c, x, y + 40)


def bola(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    circle(c, 0, 0, 70, 0xFFFFFF, w=6)
    for a in range(0, 360, 72):
        r = math.radians(a)
        c.drawCircle(math.cos(r) * 40, math.sin(r) * 40, 16, fill(INK))
    c.drawCircle(0, 0, 18, fill(INK))
    c.restore()


def pao(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 110, 46), 0xE0A458, w=6)
    for k in (-1, 0, 1):
        c.drawLine(k * 50 - 18, -22, k * 50 + 18, 14, stroke(0xB87A30, 7))
    c.restore()


def garrafa(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, poly_path([(-40, 0), (-40, -150), (-16, -190), (-16, -240), (16, -240), (16, -190), (40, -150), (40, 0)]),
          0x69DB7C, w=6, a=230)
    c.drawRect(skia.Rect.MakeLTRB(-40, -120, 40, -60), fill(0xFFFFFF))
    c.restore()


def papel(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, rrect_path(-80, -100, 160, 200, 6), 0xFFFFFF, w=5, k=0)
    for k in range(5):
        c.drawLine(-55, -60 + k * 32, 55, -60 + k * 32, stroke(0x9AA0AA, 6))
    text(c, "SECRETO", 0, -74, 26, 0xE2453C, name="Montserrat-900.ttf")
    c.restore()


def xicara(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, rrect_path(-50, -80, 100, 80, 20), 0xFFFFFF, w=5)
    c.drawCircle(60, -44, 22, stroke(INK, 10))
    c.drawCircle(60, -44, 22, stroke(0xFFFFFF, 5))
    for k in (-1, 1):
        c.drawLine(k * 18, -100, k * 18 + 10, -150, stroke(0xBBBBBB, 6, 160))
    c.restore()


def binoculo(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    for sd in (-1, 1):
        shape(c, rrect_path(sd * 50 - 36, -50, 72, 100, 24), 0x2E2E3A, w=5)
        c.drawCircle(sd * 50, 40, 30, fill(0x8FD3F5))
        c.drawCircle(sd * 50, 40, 30, stroke(INK, 6))
    c.drawRect(skia.Rect.MakeLTRB(-16, -20, 16, 10), fill(0x2E2E3A))
    c.restore()


def alerta(t0, t1):
    """Red flashing screen border: the town is on alert."""
    def fn(c, t):
        a = int(90 + 80 * math.sin((t - t0) * 14))
        p = stroke(0xE2453C, 70, max(0, a))
        c.drawRect(skia.Rect.MakeLTRB(35, 35, 1045, 1885), p)
    return (t0, t1, fn)
