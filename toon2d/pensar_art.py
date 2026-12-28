"""Art for 'Beto descobriu que todo mundo conseguia ouvir seus pensamentos!': thought clouds with text in them
(the words everyone hears), hearing rings, the horrible breakfast, and the mysterious man's look."""
import copy

import skia

from . import espirro as ES
from . import scenes3 as s3
from .gfx import INK, shape, ellipse_path, fill, stroke, text

FONT = "Montserrat-900.ttf"


def pensa(txt, color=0x5F3DC4):
    """Prop factory: a thought cloud with `txt` ('|' splits lines). side -1 puts the little tail circles on the
    right; a 0..1 pops it in."""
    lines = txt.split("|")

    def fn(c, x, y, s=1.0, a=1.0, side=1.0):
        if a <= 0.02:
            return
        k = min(1.0, a)
        c.save()
        c.translate(x, y)
        c.scale(s * k, s * k)
        c.save()
        c.scale(side, 1)
        s3.thought(c, 0, 0, 1.0, 1.0)
        c.restore()
        size = 58 if max(len(t) for t in lines) < 13 else 46
        y0 = 40 - (len(lines) - 1) * size * 0.6
        for j, t in enumerate(lines):
            text(c, t, 0, y0 + j * size * 1.15, size, color, name=FONT)
        c.restore()
    return fn


def ouvindo(c, x, y, s=1.0, ph=0.0, a=1.0):
    """Hearing rings: little arcs pulsing toward an ear (others hearing Beto)."""
    if a <= 0.02:
        return
    for k_ in range(3):
        r = ((ph * 1.5 + k_ / 3) % 1.0)
        al = int(220 * (1 - r) * min(1.0, a))
        rr = (30 + 90 * r) * s
        c.drawArc(skia.Rect.MakeLTRB(x - rr, y - rr, x + rr, y + rr), -60, 120, False, stroke(0xB197FC, 9 * s, al))


def prato(c, x, y, s=1.0, ph=0.0):
    """Mom's breakfast: a plate of green bubbling goo with stink lines."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 150, 40), 0xF1F3F5, w=5, k=0.0)
    shape(c, ellipse_path(0, -14, 100, 36), 0x94D82D, w=5, k=0.0)
    for k_, (dx, r) in enumerate(((-40, 14), (20, 18), (55, 10))):
        c.drawCircle(dx, -26 - 4 * ((ph * 3 + k_) % 1.0), r, fill(0xC0EB75))
        c.drawCircle(dx, -26, r, stroke(INK, 3))
    for k_ in range(3):
        p = skia.Path()
        x0 = -50 + k_ * 50
        p.moveTo(x0, -70)
        for j in range(4):
            p.quadTo(x0 + (18 if j % 2 else -18), -90 - j * 30, x0, -110 - j * 30)
        c.drawPath(p, stroke(0x8CE99A, 6, 200))
    c.restore()


def looks(base):
    L = dict(base)
    m = copy.copy(L["desconhecido"] if "desconhecido" in L else L["homem"])
    m.shirt = m.sleeve = 0x2B2D42
    m.pants = 0x14151F
    L["misterioso"] = m
    return L
