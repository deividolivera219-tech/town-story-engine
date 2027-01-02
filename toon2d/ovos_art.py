"""Art for cidade_ovos (a whole town in egg-crushing pants, after one pair of baggy jeans): the townsfolk before and after,
the statue that is dad, the slingshot. Jeans come from jeans_art, the skinny ones and the eggs from esmaga_art."""
import math

import skia

from . import character as ch
from . import conjunto_art as CJ
from . import esmaga_art as C
from . import jeans_art as J
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, stroke, ellipse_path, text

PEDRA = 0xB4BAC4


@_prop
def pedestal(c, ph=0.0):
    """Statue base, 170 high."""
    shape(c, rrect_path(-150, -36, 300, 40, 8), 0x8D94A0, w=9)
    shape(c, rrect_path(-116, -150, 232, 120, 6), 0xA7AEBA, w=9)
    shape(c, rrect_path(-140, -174, 280, 34, 8), 0x8D94A0, w=9)
    shape(c, rrect_path(-88, -118, 176, 62, 8), 0xFFD43B, w=6)
    text(c, "HERÓI", 0, -72, 44, INK, name=BOLD)


@_prop
def estilingue(c, puxa=0.0, ph=0.0):
    """A slingshot strung with the skinny jeans; puxa 1 = stretched, with an egg loaded."""
    for cl, w in ((INK, 72), (0x9C5B2E, 52)):
        c.drawLine(0, 420, 0, 60, stroke(cl, w))
        for sx in (-1, 1):
            c.drawLine(0, 60, sx * 190, -230, stroke(cl, w))
    y = -190 + 330 * puxa
    for sx in (-1, 1):                                                   # one leg to each tip
        for cl, w in ((INK, 74), (C.JUSTA, 56)):
            c.drawLine(sx * 190, -230, sx * 50, y, stroke(cl, w))
        c.drawLine(sx * 180, -200, sx * 60, y - 14, stroke(C.LIN, 6))
        circle(c, sx * 194, -236, 42, C.JUSTA, w=8)
    shape(c, rrect_path(-86, y - 34, 172, 68, 20), C.JUSTA, w=8)
    circle(c, 0, y + 14, 12, 0xFFD43B, w=4)
    if puxa > 0.3:
        shape(c, ellipse_path(0, y - 52, 46, 60), 0xFFF1DC, w=8)


@_prop
def ovo(c, ph=0.0):
    c.rotate(ph * 500)
    shape(c, ellipse_path(0, 0, 62, 80), 0xFFF1DC, w=9)


def faixa(c, look, p, dims, top, hip):
    """The mayor's sash."""
    a, b = dims[0] / 2, dims[1] / 2
    c.save()
    c.clipPath(ch._torso_path(dims[0], dims[1], top, hip), doAntiAlias=True)
    for cl, w in ((INK, 46), (0x2B8A3E, 34), (0xFFD43B, 14)):
        c.drawLine(-a, top + 4, b, hip - 34, stroke(cl, w))
    c.restore()


def looks(L):
    def gente(nome, k, faixa_=False, **kw):
        """The same neighbour twice: _ap in skinny jeans, _la in baggy jeans k."""
        for suf, calca, fx in (("_ap", C.JUSTA, C._apertada), ("_la", J.CORES[k], J.vestida(k)["body"])):
            def corpo(c, look, p, dims, top, hip, fx=fx):
                fx(c, look, p, dims, top, hip)
                if faixa_:
                    faixa(c, look, p, dims, top, hip)
            L[nome + suf] = ch.Look(pants=calca, shoes=J.BOTA if suf == "_la" else 0xFFFFFF, fx=dict(body=corpo), **kw)
    gente("pad", 0, skin="light", shirt=0xF8F9FA, hair=0x7A4A2A, hair_style="short", height=1.1, width=1.2, extras=("chef_hat",))
    gente("viz", 1, skin="brown", shirt=0x20C997, hair=0xC2571A, hair_style="bun", height=1.08)
    gente("pref", 2, True, skin="light", shirt=0x343A52, hair=0xADB5BD, hair_style="short", height=1.14, width=1.05, eyes=0x1C5D8C)
    gente("mor", 3, skin="brown", shirt=0xFF922B, hair=0x1E1512, hair_style="long", height=1.05)
    gente("moc", 0, skin="light", shirt=0x4DABF7, hair=0xF2C230, hair_style="spiky", height=1.02)
    pai = dict(hair_style="short", height=1.2, width=1.08, extras=("mustache",), shoes=J.BOTA, pants=J.CORES[3], fx=J.vestida(3))
    L["estatua"] = ch.Look(skin=PEDRA, shirt=0x9AA1AD, hair=0x7D8490, eyes=0x6B7280, **pai)
    L["estatua"].frozen = True
    L["pai_o"] = ch.Look(skin="brown", shirt=0x37B24D, hair=0x1E1512, eyes=0x3A2414, **pai)
    return L


cartola = CJ.cartola
