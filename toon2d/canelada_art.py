"""Art for canelada (dad steals the ribbed T-shirts to work out): the T-shirt, the gym bits, mum in the punching bag.
The garage and the short sleeves come from polo_art, the rooms from calca_art."""
import math

import skia

from . import calca_art as K
from . import character as ch
from . import gato_art as GA
from . import jeans_art as J
from . import polo_art as P
from . import scenes as S
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text, shade

CORES = P.CORES                                                          # preta branca
NOMES = ("PRETA", "BRANCA")
HANG = (0, 0, 1, 1)                                                      # colour on each hanger
PELE = 0xB97A50


# =========================================================================== the T-shirt
def blusa(c, k, w=9.0):
    """Ribbed slim T-shirt with a round neck, shoulders at y -300, hem at y 330."""
    cor, lin = CORES[k], P._lin(CORES[k])
    esc = shade(cor, -0.16) if k else 0x0D0E13
    shape(c, ellipse_path(0, -292, 108, 40), esc, w=w)                                   # inside of the back
    b = skia.Path()
    b.moveTo(-112, -304)
    b.cubicTo(-190, -280, -246, -262, -272, -206)
    b.lineTo(-354, -12)
    b.lineTo(-216, 42)
    b.lineTo(-190, -40)
    b.cubicTo(-180, 90, -174, 180, -190, 318)
    b.quadTo(0, 352, 190, 318)
    b.cubicTo(174, 180, 180, 90, 190, -40)
    b.lineTo(216, 42)
    b.lineTo(354, -12)
    b.lineTo(272, -206)
    b.cubicTo(246, -262, 190, -280, 112, -304)
    b.cubicTo(84, -216, -84, -216, -112, -304)
    b.close()
    shape(c, b, cor, w=0, k=0.10)
    c.save()
    c.clipPath(b, doAntiAlias=True)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-196, -330, 196, 360))
    for j in range(-14, 15):                                                             # the ribs
        q = skia.Path()
        q.moveTo(j * 14, -330)
        q.quadTo(j * 12.8, 60, j * 14, 360)
        c.drawPath(q, stroke(lin, 3.4))
    c.restore()
    for sx in (-1, 1):
        for j in range(7):
            c.drawLine(sx * (206 + 20 * j), -280 + 26 * j, sx * (206 + 26 * j), 70 - 8 * j, stroke(lin, 3.4))
        c.drawLine(sx * 362, -32, sx * 212, 24, stroke(lin, 6))                          # sleeve hem
        c.drawLine(sx * 194, -210, sx * 190, -36, stroke(esc, 6))
    for y in (120, 220):                                                                 # soft folds
        q = skia.Path()
        q.moveTo(-180, y)
        q.quadTo(0, y + 44, 180, y - 16)
        c.drawPath(q, stroke(lin, 10, 110))
    q = skia.Path()
    q.moveTo(-196, 292)
    q.quadTo(0, 326, 196, 292)
    c.drawPath(q, stroke(lin, 5))
    c.restore()
    c.drawPath(b, stroke(INK, w))
    g = skia.Path()                                                                      # round collar
    g.moveTo(-112, -304)
    g.cubicTo(-84, -216, 84, -216, 112, -304)
    for cl, ww in ((INK, 44), (shade(cor, 0.06) if not k else shade(cor, -0.04), 28)):
        c.drawPath(g, stroke(cl, ww))
    for j in range(-7, 8):
        a = j / 7.6
        x, y = 96 * a, -241 - 52 * a * a
        c.drawLine(x, y - 9, x * 1.05, y + 9, stroke(lin, 3))


def _falta(c):
    p = stroke(0xF4C9D8, 14)
    p.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
    c.drawPath(poly_path([(-112, -300), (112, -300), (272, -206), (354, -12), (216, 42), (190, -40), (190, 325), (-190, 325),
                          (-190, -40), (-216, 42), (-354, -12), (-272, -206), (-112, -300)], smooth=False), p)
    text(c, "?", 0, 120, 330, 0xF4C9D8, name=BOLD)


def _pendura(c, k, fora):
    c.translate(0, -36)
    c.scale(0.31, 0.44)
    (_falta(c) if fora else blusa(c, HANG[k], w=14))


@_prop
def peca(c, cor=0.0, some=0.0, ph=0.0, puxa=0.0, bola=0.0):
    """One big T-shirt, floating; some 1 = its ghost; puxa 0..1 = two hands stretch it; bola 1 = crumpled into a ball."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    if some > 0.5:
        c.saveLayerAlpha(None, 110)
        blusa(c, int(cor))
        c.restore()
        c.drawString("?", -118, 190, K._f(430), stroke(INK, 34))
        c.drawString("?", -118, 190, K._f(430), fill(0xFFFFFF))
        return
    if bola > 0.5:
        cr, lin = CORES[int(cor)], P._lin(CORES[int(cor)])
        q = [((190 + 26 * math.sin(k * 2.3)) * math.cos(k * math.pi / 7), (168 + 24 * math.cos(k * 3.1)) * math.sin(k * math.pi / 7)) for k in range(14)]
        shape(c, poly_path(q), cr, w=10, k=0.14)
        for a, b_, d in ((-120, -60, 90), (-30, -110, 60), (40, 30, 90), (-110, 60, 100), (70, -50, 50)):
            J._traco(c, [(a, b_), (a + d * 0.6, b_ + 46), (a + d, b_ - 10)], lin, 8, False)
        for sx in (-1, 1):                                                               # two fists squeezing
            P._braco(c, sx * 620, 260, sx * 190, 20)
        return
    c.save()
    c.scale(1 + 0.3 * puxa, 1 - 0.05 * puxa)
    blusa(c, int(cor))
    c.restore()
    if puxa > 0.02:
        for sx in (-1, 1):
            P._braco(c, sx * 760, 260, sx * (200 + 62 * puxa), 130)


@_prop
def armario(c, fora=0.0, conta=0.0):
    K.armario(c, 0, 0, 1.0, fora=fora, conta=conta, peca=_pendura, n=4)


@_prop
def celular(c, cor=0.0, n=1.0):
    """The shop: a kit, black and white."""
    def kit(c, cor):
        k = CORES.index(cor)
        for dx, q in ((96, 1 - k), (-96, k)):
            c.save()
            c.translate(dx, 10 - dx * 0.25)
            c.scale(0.6, 0.66)
            blusa(c, q, w=12)
            c.restore()
    K.celular(c, 0, 0, 1.0, cor=cor, n=n, peca=kit, cores=CORES)


# =========================================================================== gym bits
def _halter(c, s=1.0, cor=0xE8590C):
    c.drawLine(-80 * s, 0, 80 * s, 0, stroke(INK, 24 * s))
    c.drawLine(-80 * s, 0, 80 * s, 0, stroke(J.METAL, 11 * s))
    for sx in (-1, 1):
        shape(c, rrect_path(sx * 82 * s - 24 * s, -58 * s, 48 * s, 116 * s, 13 * s), cor, w=7)


def halter_mao(c, x, y):
    c.save()
    c.translate(x, y)
    _halter(c, 0.62)
    c.restore()


def barra_mao(c, x, y):
    """A hundred kilos, in one hand."""
    c.drawLine(x - 330, y, x + 330, y, stroke(INK, 24))
    c.drawLine(x - 330, y, x + 330, y, stroke(J.METAL, 12))
    for sx in (-1, 1):
        for d, h in ((214, 200), (268, 150)):
            shape(c, rrect_path(x + sx * d - 25, y - h / 2, 50, h, 14), 0xE03131 if h > 180 else 0xFFD43B, w=8)
        text(c, "50", x + sx * 214, y + 14, 40, 0xFFFFFF, name=BOLD)


def _pata(c):
    """The cat's raised paw with a dumbbell."""
    for cl, w in ((INK, 52), (GA.CAT, 38)):
        c.drawLine(90, -130, 318, -200, stroke(cl, w))
        c.drawLine(318, -200, 336, -300, stroke(cl, w))
    c.save()
    c.translate(338, -334)
    _halter(c, 0.95, 0x7048E8)
    c.restore()
    circle(c, 338, -322, 34, GA.CAT_L, w=7)


def gato(c, x, y, s=1.0, peso=0.0, **kw):
    GA.gato(c, x, y, s, roupa=_pata if peso > 0.5 else None, **kw)


@_prop
def fedor(c, ph=0.0):
    """Trail of sweaty smell along the corridor."""
    for k in range(6):
        x, y, r = 80 * math.sin(k * 1.7 + ph * 2), -70 * k, 78 - 9 * k
        for j in range(5):
            a = j * 1.3 + ph + k
            c.drawCircle(x + r * 0.7 * math.cos(a), y + r * 0.4 * math.sin(a), r * 0.55, fill(0x94D82D, 130))
        shape(c, poly_path([(x + 4, y - r * 0.5), (x + 4 + r * 0.24, y), (x + 4, y + r * 0.2), (x + 4 - r * 0.24, y)]), 0x4DABF7, w=5)


@_prop
def pastel(c, ph=0.0):
    c.rotate(5 * math.sin(ph * 4))
    shape(c, rrect_path(-250, -165, 500, 330, 30), 0xF2B441, w=11, k=0.14)
    p = stroke(0xC98A1E, 9)
    p.setPathEffect(skia.DashPathEffect.Make([7, 17], 0))
    c.drawPath(rrect_path(-222, -138, 444, 276, 18), p)
    for k in range(9):
        circle(c, -150 + (k * 83) % 300, -84 + (k * 61) % 170, 11 + 4 * (k % 3), 0xFFD98A, w=4)
    c.drawLine(-120, -76, 20, -96, stroke(0xFFF3C9, 16, 200))


@_prop
def saco(c, ab=0.0, olho=1.0, treme=0.0, ph=0.0):
    """Punching bag on a chain, 300 wide; someone's legs below it, an eye and a bit of white ribbed cloth in the zip. ab 1 = unzipped."""
    c.save()
    c.translate(0, -1100)
    c.rotate(1.3 * math.sin(ph * 2) + 2.6 * treme * math.sin(ph * 60))
    c.translate(0, 1100)
    for k in range(9):
        c.drawPath(ellipse_path(0, -1120 + 44 * k, 11, 25), stroke(INK, 17))
        c.drawPath(ellipse_path(0, -1120 + 44 * k, 11, 25), stroke(J.METAL, 8))
    if olho > 0.5 and ab < 0.5:
        for sx in (-1, 1):
            shape(c, rrect_path(sx * 52 - 30, -130, 60, 128, 10), 0xE64980, w=7)
            shape(c, ellipse_path(sx * 62, 0, 50, 20), 0x20C997, w=7)
    for sx in (-1, 1):
        c.drawLine(0, -760, sx * 120, -690, stroke(INK, 15))
    shape(c, rrect_path(-155, -700, 310, 610, 46), 0xC92A2A, w=10, k=0.16)
    if ab > 0.5:
        shape(c, rrect_path(-120, -670, 240, 560, 40), 0x3B1212, w=8)
        for sx in (-1, 1):
            shape(c, poly_path([(sx * 118, -660), (sx * 196, -620), (sx * 204, -170), (sx * 118, -120)], smooth=False), 0xE03131, w=8)
    for y in (-640, -170):
        shape(c, rrect_path(-155, y, 310, 34, 4), 0x2B2D35, w=7) if ab < 0.5 else None
    if ab < 0.5:
        if olho > 0.5:
            shape(c, ellipse_path(0, -470, 44, 74), 0x3B1212, w=7)
            shape(c, ellipse_path(0, -490, 27, 34), 0xFFFFFF, w=5)
            circle(c, 6 * math.sin(ph * 2), -486, 14, 0x1A1010, w=0)
            shape(c, poly_path([(-20, -330), (22, -330), (66, -226), (20, -206), (-30, -232)]), CORES[1], w=6)
            for j in range(4):
                c.drawLine(-10 + 13 * j, -316, -14 + 20 * j, -228, stroke(P._lin(CORES[1]), 4))
        c.drawLine(0, -600, 0, -540, stroke(J.METAL, 9))
        c.drawLine(0, -392, 0, -180, stroke(J.METAL, 9))
        shape(c, rrect_path(-10, -404, 20, 44, 6), J.METAL, w=5)
    c.restore()


def _sala(c):
    K._sala(c)
    K._quadro(c, 620, 560, lambda c, k: (c.scale(0.62, 0.8), blusa(c, k % 2, w=16)))


S.SCENES.update(can_sala=_sala)


# =========================================================================== the family
def vestida(k):
    """Costume hooks: the ribbed T-shirt, round collar and short sleeves."""
    cor, lin = CORES[k], P._lin(CORES[k])

    def body(c, look, p, dims, top, hip):
        a, b = dims[0] / 2, dims[1] / 2
        c.save()
        c.clipPath(ch._torso_path(dims[0], dims[1], top, hip), doAntiAlias=True)
        for j in range(-8, 9):
            c.drawLine(j * a / 8.5, top, j * b / 8.5, hip + 10, stroke(lin, 3))
        c.restore()
        g = skia.Path()
        g.moveTo(-50, top)
        g.cubicTo(-38, top + 44, 38, top + 44, 50, top)
        c.drawPath(g, fill(look.skin))
        for cl, w in ((INK, 19), (cor, 9)):
            c.drawPath(g, stroke(cl, w))
    return dict(body=body, cuff=P.vestida(cor)["cuff"])


def looks(L):
    def look(k, **kw):
        return ch.Look(skin="brown", shirt=CORES[k], sleeve=PELE, shoes=0xFFFFFF, eyes=0x3A2414, fx=vestida(k), **kw)
    L["pai_c"] = look(0, pants=0x1C7ED6, hair=0x1E1512, hair_style="short", height=1.2, width=1.08, extras=("mustache",))
    L["irmao_c"] = look(1, pants=0xE8590C, hair=0x1E1512, hair_style="short", height=1.12)
    L["vo_c"] = look(0, pants=0x9C36B5, hair=0xE9ECEF, hair_style="bun", height=1.04, extras=("glasses",))
    L["mae_c"] = look(1, pants=0xE64980, hair=0x3B2116, hair_style="bun", height=1.12)
    for k in range(2):
        L["nico_t%d" % k] = look(k, pants=0x3B5BDB, hair=0x1E1512, hair_style="spiky")
    return L
