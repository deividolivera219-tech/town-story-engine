"""Art for conjunto (who is taking the black T-shirt and trousers set?): the set with its signature print, grandpa's museum, the cat as a guard.
The rooms, the wardrobe and the phone come from calca_art."""
import math

import skia

from . import calca_art as K
from . import character as ch
from . import gato_art as GA
from . import scenes as S
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text, font

PRETO, DOBRA, LINHA = 0x24262D, 0x0D0E12, 0x4A4E5A
OURO = 0xF2B632
SCRIPT = "MonsieurLaDoulaise-Regular.ttf"


# =========================================================================== the set
def assinatura(c, x, y, comp, rot, w=2.0):
    """The white handwriting, comp long, centred on (x, y)."""
    s = "Belong to the City"
    tam = round(100 * comp / font(100, SCRIPT).measureText(s))
    f = font(tam, SCRIPT)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    x0 = -f.measureText(s) / 2
    c.drawString(s, x0, tam * 0.2, f, stroke(0xFFFFFF, w))
    c.drawString(s, x0, tam * 0.2, f, fill(0xFFFFFF))
    c.restore()


def camiseta(c, cor=PRETO, estampa=True, w=9.0):
    """Boxy T-shirt, collar at y -296, hem at y 300."""
    dob = DOBRA if cor == PRETO else 0xC98F00
    for sx in (-1, 1):
        m = skia.Path()
        m.moveTo(sx * 110, -282)
        m.cubicTo(sx * 220, -262, sx * 262, -210, sx * 352, -72)
        m.lineTo(sx * 236, 12)
        m.lineTo(sx * 180, -70)
        m.close()
        shape(c, m, cor, w=w, k=0.14)
        c.drawLine(sx * 336, -86, sx * 226, -6, stroke(LINHA if cor == PRETO else dob, 4))
    t = skia.Path()
    t.moveTo(-92, -290)
    t.cubicTo(-190, -270, -206, -200, -202, -80)
    t.lineTo(-210, 300)
    t.lineTo(210, 300)
    t.lineTo(202, -80)
    t.cubicTo(206, -200, 190, -270, 92, -290)
    t.quadTo(0, -232, -92, -290)
    t.close()
    shape(c, t, cor, w=w, k=0.14)
    c.save()
    c.clipPath(t, doAntiAlias=True)
    if estampa:
        assinatura(c, -100, 24, 480, -82)
    for a, b in (((150, 20), (60, 110)), ((170, 150), (90, 210))):
        c.drawLine(*a, *b, stroke(dob, 7))
    c.restore()
    c.drawLine(-204, 278, 204, 278, stroke(LINHA if cor == PRETO else dob, 4))
    for ww, cl in ((34, INK), (20, LINHA if cor == PRETO else dob)):
        q = skia.Path()
        q.moveTo(-90, -290)
        q.quadTo(0, -212, 90, -290)
        c.drawPath(q, stroke(cl, ww))


def calca(c, cor=PRETO, estampa=True, w=9.0):
    """Wide sweatpants, waist at y -320, hem at y 320."""
    li, dob = (LINHA, DOBRA) if cor == PRETO else (0x22378F, 0x22378F)
    b = skia.Path()
    b.moveTo(-136, -272)
    b.cubicTo(-190, -130, -236, 60, -222, 312)
    b.lineTo(-34, 320)
    b.cubicTo(-62, 190, -46, 90, 0, 8)
    b.cubicTo(46, 90, 62, 190, 34, 320)
    b.lineTo(222, 312)
    b.cubicTo(236, 60, 190, -130, 136, -272)
    b.close()
    shape(c, b, cor, w=w, k=0.14)
    c.save()
    c.clipPath(b, doAntiAlias=True)
    if estampa:
        assinatura(c, -138, 84, 430, -86)
    for y in (70, 170, 250):
        c.drawLine(210, y, 110, y + 34, stroke(dob, 7))
    c.restore()
    c.drawLine(0, -262, 0, 4, stroke(dob, 6))
    for sx in (-1, 1):
        p = skia.Path()
        p.moveTo(sx * 120, -250)
        p.quadTo(sx * 128, -180, sx * 168, -130)
        c.drawPath(p, stroke(li, 6))
    shape(c, rrect_path(-146, -322, 292, 60, 22), cor, w=w, k=0.08)
    for k in range(1, 15):
        x = -140 + 280 * k / 15
        c.drawLine(x, -310, x, -274, stroke(li, 4))
    for sx in (-1, 1):                                                   # drawstring
        q = skia.Path()
        q.moveTo(0, -282)
        q.cubicTo(sx * 40, -250, sx * 26, -190, sx * 40, -128)
        c.drawPath(q, stroke(INK, 17))
        c.drawPath(q, stroke(0x8D93A3, 9))


def conjunto(c, w=9.0):
    """Both pieces, y -620 to 650."""
    c.save()
    c.translate(0, 330)
    calca(c, w=w)
    c.translate(0, -656)
    camiseta(c, w=w)
    c.restore()


PECAS = (camiseta, calca, conjunto)


@_prop
def peca(c, q=2.0, some=0.0, ph=0.0, mao=0.0):
    """One big piece, floating: q 0 T-shirt, 1 trousers, 2 the set; some 1 = its ghost; mao 1 = hands pull the drawstring."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    if some > 0.5:
        c.saveLayerAlpha(None, 95)
        PECAS[int(q)](c)
        c.restore()
        c.drawString("?", -118, 160, K._f(430), stroke(INK, 34))
        c.drawString("?", -118, 160, K._f(430), fill(0xFFFFFF))
        return
    PECAS[int(q)](c)
    if mao > 0.5:
        d = 12 * math.sin(ph * 6)
        for sx in (-1, 1):
            for cl, ww in ((INK, 50), (0xB97A50, 38)):
                c.drawLine(sx * 620, 130, sx * (52 + d), -118, stroke(cl, ww))
            circle(c, sx * (52 + d), -122, 28, 0xB97A50, w=7)


def _pendura(c, k, fora):
    c.scale(0.28, 0.56)
    if fora:
        p = stroke(0xF4C9D8, 14)
        p.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
        c.drawPath(rrect_path(-210, -300, 420, 600, 40), p)
        text(c, "?", 0, 110, 330, 0xF4C9D8, name=BOLD)
    elif k < 2:
        PECAS[k](c, w=14)
    elif k == 2:
        camiseta(c, 0xFFC21A, False, w=14)
    else:
        calca(c, 0x3B5BDB, False, w=14)


@_prop
def armario(c, fora=0.0):
    K.armario(c, 0, 0, 1.0, fora=fora, peca=_pendura, n=4)


@_prop
def celular(c, n=1.0):
    K.celular(c, 0, 0, 1.0, cor=0, n=n, peca=lambda c, cor: (c.translate(0, 10), c.scale(0.5, 0.5), conjunto(c, w=14)), cores=(PRETO,))


# =========================================================================== the museum
def _moldura(c, q=2, s=0.27, lw=360, lh=440):
    """Gold frame, centred, with a piece inside."""
    shape(c, rrect_path(-lw / 2, -lh / 2, lw, lh, 12), OURO, w=9, k=0.15)
    shape(c, rrect_path(-lw / 2 + 30, -lh / 2 + 30, lw - 60, lh - 60, 4), 0xFFF6DC, w=7, k=0.03)
    for sx in (-1, 1):
        for sy in (-1, 1):
            circle(c, sx * (lw / 2 - 16), sy * (lh / 2 - 16), 19, 0xFFE08A, w=5)
    c.save()
    c.scale(s, s)
    PECAS[q](c, w=16)
    c.restore()


@_prop
def quadro(c, q=2.0, treme=0.0, ph=0.0):
    c.rotate(3 * math.sin(ph * 9) * treme)
    _moldura(c, int(q), *((0.27, 360, 440) if q > 1 else (0.55, 440, 480)))


@_prop
def manequim(c, ph=0.0):
    """The set on a headless stand, on a plinth, feet at y 0."""
    shape(c, rrect_path(-190, -120, 380, 120, 10), 0xF1F3F5, w=9, k=0.1)
    shape(c, rrect_path(-96, -88, 192, 56, 8), OURO, w=6)
    text(c, "OBRA Nº 1", 0, -49, 32, INK, name=BOLD)
    c.drawLine(0, -130, 0, -240, stroke(INK, 24))
    c.drawLine(0, -130, 0, -240, stroke(0xADB5BD, 12))
    shape(c, ellipse_path(0, -900, 34, 44), 0xE8C9A0, w=8)
    c.translate(0, -500)
    c.scale(0.6, 0.6)
    conjunto(c, w=12)


@_prop
def cordao(c):
    """Velvet rope between two gold posts."""
    for sx in (-1, 1):
        q = skia.Path()
        q.moveTo(sx * 300, -210)
        q.quadTo(sx * 420, -90, sx * 560, -190)
        c.drawPath(q, stroke(INK, 34))
        c.drawPath(q, stroke(0xC92A2A, 21))
        shape(c, rrect_path(sx * 300 - 11, -230, 22, 230, 6), OURO, w=6)
        shape(c, rrect_path(sx * 300 - 48, -18, 96, 24, 10), OURO, w=6)
        circle(c, sx * 300, -242, 22, OURO, w=6)


@_prop
def placa(c):
    """Street sign: the museum's entrance."""
    shape(c, rrect_path(-13, -330, 26, 330, 4), 0x8A5A33, w=7)
    shape(c, rrect_path(-170, -520, 340, 210, 16), 0x7B1E3A, w=9)
    text(c, "MUSEU", 0, -432, 76, OURO, name=BOLD)
    text(c, "R$ 5", 0, -350, 68, 0xFFFFFF, name=BOLD)


@_prop
def caixa(c, ph=0.0):
    """Cardboard box with two eyes in the slot."""
    c.rotate(2 * math.sin(ph * 4))
    shape(c, rrect_path(-230, -400, 460, 400, 8), 0xD9A25F, w=10, k=0.14)
    shape(c, rrect_path(-250, -430, 500, 60, 6), 0xE8B878, w=9)
    shape(c, rrect_path(-150, -320, 300, 92, 20), 0x2B1B10, w=8)
    for sx in (-1, 1):
        circle(c, sx * 62, -274, 36, 0xFFFFFF, w=5)
        circle(c, sx * 62 + 16 * math.sin(ph * 2.4), -274, 17, 0x1A1010, w=0)
    text(c, "CAIXA NORMAL", 0, -116, 50, INK, name=BOLD)


def nota(c, x, y):
    """A banknote in the hand."""
    c.save()
    c.translate(x, y - 46)
    c.rotate(-12)
    shape(c, rrect_path(-74, -40, 148, 80, 8), 0xB197FC, w=6)
    circle(c, 0, 0, 24, 0xE5DBFF, w=4)
    text(c, "5", 0, 15, 42, INK, name=BOLD)
    c.restore()


def cartola(c, x, y):
    """Grandpa the curator's top hat."""
    shape(c, rrect_path(x - 130, y - 110, 260, 30, 14), 0x7B1E3A, w=7)
    shape(c, poly_path([(x - 82, y - 106), (x - 92, y - 230), (x + 92, y - 230), (x + 82, y - 106)], smooth=False), 0x7B1E3A, w=7, k=0.12)
    shape(c, rrect_path(x - 84, y - 142, 168, 30, 4), OURO, w=5)


def gato(c, x, y, s=1.0, flip=1, oc=1.0, **kw):
    """The cat in dark glasses (oc 1), with a guard's earpiece and badge when oc is 2."""
    if x < -2000:
        return
    GA.gato(c, x, y, s, flip=flip, **kw)
    if oc < 0.5:
        return
    c.save()
    c.translate(x + 140 * s * flip, y - 280 * s)
    c.scale(s, s)
    for sx in (-1, 1):
        shape(c, rrect_path(sx * 62 - 54, -54, 108, 74, 24), 0x16171C, w=7)
        c.drawLine(sx * 62 - 26, -36, sx * 62 - 8, -6, stroke(0xFFFFFF, 9, 170))
        c.drawLine(sx * 112, -34, sx * 146, -44, stroke(INK, 13))
    c.drawLine(-12, -32, 12, -32, stroke(INK, 15))
    if oc > 1.5:
        q = skia.Path()
        q.moveTo(138, 10)
        q.cubicTo(176, 40, 120, 70, 156, 110)
        c.drawPath(q, stroke(INK, 16))
        c.drawPath(q, stroke(0xFFFFFF, 8))
        shape(c, rrect_path(-118, 142, 236, 62, 10), 0x1B2A4A, w=7)
        text(c, "SEGURANÇA", 0, 184, 34, OURO, name=BOLD)
    c.restore()


def _museu(c):
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0x5C1030, 0x9C2B4E)
    for x in range(-560, 1700, 150):
        c.drawLine(x, -800, x, S.FLOOR - 40, stroke(0x4A0C26, 9))
    shape(c, rrect_path(190, 385, 700, 130, 18), OURO, w=10, k=0.12)
    text(c, "MUSEU DO VÔ", 540, 480, 86, INK, name=BOLD)
    for x in (-10, 1090):                                                # curtains
        shape(c, poly_path([(x - 130, -300), (x + 130, -300), (x + 110, S.FLOOR - 40), (x - 110, S.FLOOR - 40)], smooth=False), 0xC92A2A, w=9, k=0.15)
        for d in (-60, 0, 60):
            c.drawLine(x + d, -300, x + d * 0.8, S.FLOOR - 46, stroke(0x8F1D1D, 8))
    c.drawPath(poly_path([(470, -300), (610, -300), (900, S.FLOOR), (180, S.FLOOR)], smooth=False), fill(0xFFF3BF, 46))
    K._chao(c, 0xE9ECEF, 0xADB5BD)
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 520, 110), fill(0xC92A2A))
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 520, 110), stroke(INK, 7))


def _sala_conj(c):
    K._sala(c)
    c.save()
    c.translate(620, 600)
    _moldura(c)
    c.restore()


S.SCENES.update(conj_sala=_sala_conj, conj_museu=_museu)


# =========================================================================== the family
def _veste():
    """Costume hooks: wears the whole set, short sleeves over bare arms."""
    def body(c, look, p, dims, top, hip):
        tw = dims[1] / 2
        for sx, key in ((-1, "legL"), (1, "legR")):
            a = math.radians(p[key])
            hx = sx * 36 + sx * math.sin(a) * ch.LEG_L
            hy = hip + math.cos(a) * ch.LEG_L - 16
            leg = poly_path([(sx * (tw + 3), hip - 16), (0, hip - 16), (0, hip + 46), (hx - sx * 42, hy), (hx + sx * 58, hy)], smooth=False)
            shape(c, leg, PRETO, w=7, k=0.14)
            if sx < 0:
                c.save()
                c.clipPath(leg, doAntiAlias=True)
                assinatura(c, hx - 10, (hip + hy) / 2 + 8, 80, -84, 1.2)
                c.restore()
        t = poly_path([(-dims[0] / 2, top + 6), (dims[0] / 2, top + 6), (tw + 12, hip + 16), (-tw - 12, hip + 16)], smooth=False)
        shape(c, t, PRETO, w=7, k=0.14)
        c.save()
        c.clipPath(t, doAntiAlias=True)
        assinatura(c, -34, (top + hip) / 2 + 10, 118, -80, 1.4)
        c.restore()
        c.drawArc(skia.Rect.MakeLTRB(-36, top - 22, 36, top + 26), 0, 180, False, stroke(LINHA, 9))

    def cuff(c, arm, w):
        m = skia.PathMeasure(arm, False)
        seg = skia.Path()
        m.getSegment(0, m.getLength() * 0.5, seg, True)
        for ww, cl in ((w + 30, INK), (w + 17, PRETO)):
            pt = stroke(cl, ww)
            pt.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawPath(seg, pt)
        c.drawCircle(*arm.getPoint(0), w / 2 + 8, fill(PRETO))
    return dict(body=body, cuff=cuff)


def _gravata(c, look, p, dims, top, hip):
    for sx in (-1, 1):
        shape(c, poly_path([(0, top + 22), (sx * 42, top), (sx * 42, top + 44)], smooth=False), OURO, w=5)
    circle(c, 0, top + 22, 10, OURO, w=5)


def looks(L):
    kw = dict(shoes=0xFFFFFF, eyes=0x3A2414)
    L["nico_a"] = ch.Look(skin="brown", shirt=PRETO, sleeve=0xB97A50, pants=PRETO, hair=0x1E1512, hair_style="spiky", fx=_veste(), **kw)
    L["avo_a"] = ch.Look(skin="brown", shirt=0x7B1E3A, pants=0x3A3F4B, hair=0xE9ECEF, hair_style="bald", height=1.12, extras=("mustache",), fx=dict(body=_gravata), **kw)
    L["pai_a"] = ch.Look(skin="brown", shirt=0x37B24D, pants=0x3A3F4B, hair=0x1E1512, hair_style="short", height=1.2, width=1.08, extras=("mustache",), **kw)
    L["vo_a"] = ch.Look(skin="brown", shirt=0x20C997, pants=0x5F3DC4, hair=0xE9ECEF, hair_style="bun", height=1.04, extras=("glasses",), **kw)
    L["viz_a"] = ch.Look(skin="light", shirt=0xE03131, pants=0x3B5BDB, hair=0xC2571A, hair_style="short", height=1.14, **kw)
    L["tia_a"] = ch.Look(skin="brown", shirt=0xF76707, pants=0x3A3F4B, hair=0x1E1512, hair_style="pony", height=1.12, **kw)
    return L
