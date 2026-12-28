"""Art for 'Raissa': the motorbike, and the 'bad boy' kit the guys she likes all have (cap, gold chain, a
tattoo on a bare arm). Looks: raissa, mal1-3 (the guys), beto_mal (Beto after the makeover)."""
import copy
import math

import skia

from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, stroke
from . import animais_art as AN

GOLD, TAT = 0xF5C542, 0x23395B


def _cap(c, look, p, fx, y, R):
    AN.bone(c, 0, y - R * 0.42, s=R / 104 * 1.0)


def _chain(c, look, p, dims, top, hip_y):
    if p["back"]:
        return
    path = skia.Path()
    path.moveTo(-38, top + 2)
    path.quadTo(0, top + 95, 38, top + 2)
    c.drawPath(path, stroke(INK, 15))
    c.drawPath(path, stroke(GOLD, 8))
    circle(c, 0, top + 52, 14, GOLD, w=5)


def _tattoo(c, side, sx, sy, ex, ey, arm_w):
    mx, my = (sx + ex) / 2, (sy + ey) / 2
    pts = []
    for k in range(10):
        r = 15 if k % 2 == 0 else 6
        a = math.pi / 2 + k * math.pi / 5
        pts.append((mx + r * math.cos(a), my - r * math.sin(a)))
    shape(c, poly_path(pts), TAT, w=2)


KIT = {"head": _cap, "body": _chain, "arm": _tattoo}


def malandro(base, shirt, kit=("head", "body", "arm")):
    lk = copy.copy(base)
    lk.shirt, lk.sleeve, lk.extras, lk.fx = shirt, lk.skin, set(), {k: KIT[k] for k in kit}
    return lk


def looks(L):
    r = copy.copy(L["leticia"])
    r.hair, r.shirt, r.sleeve, r.pants, r.dress, r.eyes = 0x2B1A10, 0xE03131, 0xE03131, 0x1A1A1A, 0x1A1A1A, 0x5C3A1E
    L["raissa"] = r
    L["mal1"] = malandro(L["e3"], 0x212529)
    L["mal2"] = malandro(L["e6"], 0xF8F9FA)
    L["mal3"] = malandro(L["e7"], 0x343A40)
    L["beto_mal"] = malandro(L["beto"], L["beto"].shirt)
    L["beto_tat"] = malandro(L["beto"], L["beto"].shirt, ("arm",))
    L["beto_cap"] = malandro(L["beto"], L["beto"].shirt, ("arm", "head"))
    return L


def moto(c, x, y, s=1.0, flip=1, col=0xE03131, ph=0.0):
    """Side-view motorbike, front to +x (flip -1 mirrors); ph spins the wheels. A rider (same s) stands at
    x - 110*s with y = G - 105*s: hips on the seat, the bike body hides the legs."""
    col = int(col)  # keyframing turns it into a float
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    for wx in (-165, 165):
        circle(c, wx, -78, 78, 0x1A1A1A, w=6)
        circle(c, wx, -78, 42, 0xADB5BD, w=5)
        for k in range(3):
            a = ph * 6 + k * math.pi / 3
            c.drawLine(wx - 40 * math.cos(a), -78 - 40 * math.sin(a), wx + 40 * math.cos(a), -78 + 40 * math.sin(a),
                       stroke(INK, 5))
        circle(c, wx, -78, 12, 0x495057, w=4)
    c.drawLine(140, -90, 95, -300, stroke(INK, 22))                    # front fork
    c.drawLine(140, -90, 95, -300, stroke(0x868E96, 12))
    shape(c, rrect_path(-185, -150, 170, 30, 14), 0xCED4DA, w=5)        # exhaust
    shape(c, poly_path([(-210, -190), (-120, -250), (60, -270), (150, -230), (120, -150), (-150, -140)]), col, w=7,
          k=0.15)                                                       # body
    shape(c, ellipse_path(40, -270, 90, 40), col, w=7, k=0.2)            # tank
    shape(c, rrect_path(-200, -275, 175, 36, 18), 0x212529, w=6)         # seat
    shape(c, rrect_path(60, -320, 90, 22, 10), 0x212529, w=5)            # handlebar
    circle(c, 160, -245, 26, 0xFFE066, w=5)                              # headlight
    c.restore()


def cofrinho(c, x, y, s=1.0, broken=0.0):
    """A pink piggy bank; broken 1 = cracked in two halves."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    d = 40 * broken
    for side in ((-1, 1) if broken > 0.01 else (0,)):
        c.save()
        c.translate(side * d, 0)
        c.rotate(side * 12 * broken)
        if side:
            c.clipRect(skia.Rect.MakeLTRB(-300 if side < 0 else 0, -300, 0 if side < 0 else 300, 50))
        for lx in (-55, 55):
            shape(c, rrect_path(lx - 16, -40, 32, 40, 10), 0xF783AC, w=5)
        shape(c, ellipse_path(0, -110, 125, 90), 0xFAA2C1, w=6, k=0.15)
        shape(c, poly_path([(-70, -185), (-40, -230), (-20, -190)]), 0xF783AC, w=5)
        shape(c, ellipse_path(120, -110, 30, 34), 0xF783AC, w=5)
        circle(c, 112, -112, 6, INK)
        circle(c, 128, -108, 6, INK)
        circle(c, 60, -140, 9, INK)
        c.drawLine(-30, -197, 30, -197, stroke(INK, 8))
        c.restore()
    c.restore()


def mangueira(c, x, y):
    """A garden hose in the hand, spraying water."""
    path = skia.Path()
    path.moveTo(x, y)
    path.cubicTo(x - 60, y + 120, x + 80, y + 160, x + 20, y + 320)
    c.drawPath(path, stroke(INK, 22))
    c.drawPath(path, stroke(0x2F9E44, 13))
    shape(c, rrect_path(x - 10, y - 40, 22, 50, 8), 0xFAB005, w=4)
    for k in range(5):
        circle(c, x + 30 + k * 34, y - 60 - k * 18 + k * k * 6, 10, 0x74C0FC, w=3)
