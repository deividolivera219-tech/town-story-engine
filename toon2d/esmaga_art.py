"""Art for esmaga (dad steals the baggy jeans because his own are egg-crushingly tight): the skinny jeans, the eggs,
the penguin prints, the mirror, the floor cloth, the cat in jeans. The baggy jeans come from jeans_art, the rooms from calca_art."""
import math

import skia

from . import calca_art as K
from . import character as ch
from . import jeans_art as J
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path

JUSTA = 0xD6246E                                                         # shocking pink: never mistaken for the product
LIN = 0xFF9CC2
CORES = (1, 2, 3)                                                        # jeans_art's grey, light blue, dark blue


# =========================================================================== the skinny jeans
def _justa(c, w=9.0):
    """Skinny jeans, waist at y -320, hem at y 320."""
    for sx in (-1, 1):
        shape(c, poly_path([(0, -262), (sx * 128, -262), (sx * 120, -60), (sx * 96, 320), (sx * 40, 320), (0, -40)], smooth=False), JUSTA, w=w, k=0.1)
        for y in (-190, -110, 60, 150, 240):                             # fabric pulled tight
            q = skia.Path()
            q.moveTo(sx * 48, y)
            q.quadTo(sx * 74, y + 20, sx * (104 - 0.03 * y), y - 8)
            c.drawPath(q, stroke(LIN, 5))
    shape(c, rrect_path(-132, -322, 264, 64, 14), JUSTA, w=w, k=0.06)
    c.drawLine(0, -250, 0, -90, stroke(LIN, 5))
    circle(c, 0, -290, 17, 0xFFD43B, w=5)


@_prop
def justa(c, aperta=1.0, ph=0.0):
    """One pair, squeezing: it throbs, and red arrows push in from both sides."""
    k = 0.5 + 0.5 * math.sin(ph * 11)
    c.save()
    c.scale(1 - 0.07 * aperta * k, 1 + 0.02 * k)
    _justa(c)
    c.restore()
    if aperta:
        for sx in (-1, 1):
            for y in (-170, 60):
                x = 205 - 36 * k
                a = poly_path([(sx * x, y), (sx * (x + 66), y - 56), (sx * (x + 66), y - 24), (sx * (x + 150), y - 24),
                               (sx * (x + 150), y + 24), (sx * (x + 66), y + 24), (sx * (x + 66), y + 56)], smooth=False)
                shape(c, a, 0xE03131, w=8)


@_prop
def ovos(c, q=0.0, ph=0.0):
    """Two hen's eggs; q 1 = squashed, yolk everywhere."""
    for sx in (-1, 1):
        c.save()
        c.translate(sx * 160, 0)
        if q > 0.5:
            p = poly_path([(150 * (1 + 0.22 * math.sin(3 * a)) * math.cos(a), 70 + 62 * (1 + 0.2 * math.cos(4 * a)) * math.sin(a))
                           for a in (k * math.pi / 9 for k in range(18))], smooth=True)
            shape(c, p, 0xFFFFFF, w=9)
            shape(c, ellipse_path(0, 62, 66, 40), 0xFFC21A, w=7)
            for t in (-1, 1):
                z = poly_path([(t * 20, 20), (t * 120, 6), (t * 126, -58), (t * 92, -30), (t * 70, -74), (t * 46, -28), (t * 24, -56)], smooth=False)
                shape(c, z, 0xFFF1DC, w=7)
        else:
            c.rotate(4 * math.sin(ph * 30 + sx))
            o = skia.Path()
            o.moveTo(0, -170)
            o.cubicTo(70, -170, 112, -30, 112, 34)
            o.cubicTo(112, 168, -112, 168, -112, 34)
            o.cubicTo(-112, -30, -70, -170, 0, -170)
            shape(c, o, 0xFFF1DC, w=9)
            circle(c, -32, -50, 17, 0xFFFFFF, w=0)
        c.restore()


@_prop
def armario(c, fora=0.0, conta=0.0):
    K.armario(c, 0, 0, 1.0, fora=fora, conta=conta, peca=lambda c, k, falta: J._pendura(c, CORES[k], falta), n=3)


@_prop
def celular(c, cor=0.0, n=1.0):
    K.celular(c, 0, 0, 1.0, cor=cor, n=n, peca=lambda c, k: J.jeans(c, J.CORES.index(k)), cores=[J.CORES[k] for k in CORES])


# =========================================================================== clues
def _pata(c, cor=0xF08C00):
    """A penguin's webbed print, toes up, about 260 high."""
    p = poly_path([(-30, 125), (30, 125), (52, 20), (140, -84), (112, -104), (48, -52), (14, -138), (-14, -138), (-48, -52), (-112, -104), (-140, -84), (-52, 20)], smooth=False)
    c.drawPath(p, stroke(cor, 20))
    c.drawPath(p, fill(cor))


@_prop
def patas(c, n=5.0, ph=0.0):
    """The prints on the floured corridor."""
    for i in range(int(n)):
        c.save()
        c.translate(-75 + 150 * (i % 2), 330 - 72 * i)
        c.scale(0.5 - 0.05 * i, 0.34 - 0.035 * i)
        _pata(c)
        c.restore()


@_prop
def pegada(c, ph=0.0):
    _pata(c)
    x, y = 50 * math.sin(ph * 2), 26 * math.cos(ph * 2)
    c.drawLine(x + 165, y + 185, x + 330, y + 380, stroke(INK, 66))
    c.drawLine(x + 165, y + 185, x + 330, y + 380, stroke(0x7048E8, 46))
    c.drawCircle(x, y, 245, fill(0xBFE6F5, 80))
    c.drawCircle(x, y, 245, stroke(INK, 46))
    c.drawCircle(x, y, 245, stroke(0xFFD43B, 28))


# =========================================================================== the bedroom
@_prop
def espelho(c, ph=0.0):
    """Standing mirror with dad's back wiggling in it."""
    for sx in (-1, 1):
        c.drawLine(sx * 190, -70, sx * 250, 0, stroke(INK, 36))
        c.drawLine(sx * 190, -70, sx * 250, 0, stroke(0xF59F00, 20))
    shape(c, rrect_path(-270, -940, 540, 890, 60), 0xF59F00, w=10, k=0.12)
    shape(c, rrect_path(-228, -898, 456, 806, 34), 0xCFE9F3, w=8, k=0.06)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-226, -896, 226, -94))
    ch.draw(c, looks({})["pai_p"], dict(ch.POSE, x=-26, y=-110, s=0.86, back=1, lean=9 * math.sin(ph * 9), armL=120, elbL=40, armR=120, elbR=40), ph)
    for x in (-150, -90):
        c.drawLine(x, -560, x + 130, -790, stroke(0xFFFFFF, 22, 130))
    c.restore()


@_prop
def rodo(c, ph=0.0):
    """A floor squeegee pushing the skinny jeans about; the clean streak shines."""
    d = 70 * math.sin(ph * 6)
    shape(c, ellipse_path(0, 26, 400, 52), 0xA5D8FF, w=0, k=0)
    for x in (-260, 250):
        c.drawLine(x - 40, 20, x + 40, 20, stroke(0xFFFFFF, 12))
    c.translate(d, 0)
    c.drawLine(0, -40, 150, -820, stroke(INK, 44))
    c.drawLine(0, -40, 150, -820, stroke(0xD9893B, 27))
    shape(c, rrect_path(-210, -72, 420, 52, 18), 0xE03131, w=8)
    c.save()                                                             # the jeans, folded over the blade
    c.translate(0, -30)
    c.rotate(90)
    c.scale(0.5, 0.86)
    _justa(c, 13)
    c.restore()


# =========================================================================== the cat in jeans
def gato_jeans(c):
    """gato(roupa=): a pair of dark blue baggy jeans for each end of the cat."""
    cor, li = J.CORES[3], J.LINHA[3]
    for a, b in ((-172, -2), (26, 168)):
        m = (a + b) / 2
        shape(c, poly_path([(a + 10, -190), (b - 10, -190), (b + 12, -22), (m + 6, -22), (m, -90), (m - 6, -22), (a - 12, -22)], smooth=False), cor, w=7, k=0.12)
        for sx, x in ((-1, a), (1, b)):
            J._traco(c, [(m + sx * 14, -36), ((m + x) / 2, -34), (x + sx * 6, -36)], li, 4)
            J._traco(c, [(x - sx * 8, -146), (x - sx * 42, -140), (x - sx * 46, -176)], li, 4)
        shape(c, rrect_path(a, -214, b - a, 34, 8), cor, w=7, k=0.06)
        circle(c, m, -197, 9, J.METAL, w=4)


# =========================================================================== dad, before and after
def _apertada(c, look, p, dims, top, hip):
    """Costume hook: wears the skinny jeans."""
    tw = dims[1] / 2
    for sx, key in ((-1, "legL"), (1, "legR")):
        a = math.radians(p[key])
        hx, hy = sx * 30 + sx * math.sin(a) * ch.LEG_L, hip + math.cos(a) * ch.LEG_L - 16
        shape(c, poly_path([(sx * (tw - 6), hip - 16), (0, hip - 16), (0, hip + 14), (hx - sx * 17, hy), (hx + sx * 19, hy)], smooth=False), JUSTA, w=7, k=0.1)
        for f in (0.4, 0.62, 0.82):
            x, y = sx * 30 + (hx - sx * 30) * f, hip + (hy - hip) * f
            c.drawLine(x - 14, y + 4, x + 14, y - 5, stroke(LIN, 4))
    shape(c, rrect_path(-tw + 2, hip - 30, 2 * tw - 4, 30, 10), JUSTA, w=7, k=0.06)
    circle(c, 0, hip - 15, 8, 0xFFD43B, w=4)


def looks(L):
    pai = dict(skin="brown", shirt=0x37B24D, shoes=0xFFFFFF, hair=0x1E1512, hair_style="short", eyes=0x3A2414, height=1.2, width=1.08, extras=("mustache",))
    L["pai_j"] = ch.Look(pants=JUSTA, fx=dict(body=_apertada), **pai)
    kw = dict(skin="brown", shoes=J.BOTA, eyes=0x3A2414)
    L["pai_p"] = ch.Look(pants=J.CORES[1], fx=J.vestida(1), **dict(pai, shoes=J.BOTA))
    L["vo_e"] = ch.Look(shirt=0x20C997, pants=J.CORES[2], hair=0xE9ECEF, hair_style="bun", height=1.04, extras=("glasses",), fx=J.vestida(2), **kw)
    L["mae_e"] = ch.Look(shirt=0xFFC21A, pants=J.CORES[3], hair=0x3B2116, hair_style="bun", height=1.12, fx=J.vestida(3), **kw)
    return L
