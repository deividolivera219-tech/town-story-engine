"""Art for polo (who is taking the polo shirts?): the ribbed zip polo, the clues, the garage and the men of the family.
The rooms, the wardrobe and the phone come from calca_art."""
import math

import skia

from . import calca_art as K
from . import character as ch
from . import gato_art as GA
from . import scenes as S
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text, shade

PRETA, BRANCA = 0x23242C, 0xF7F7F9
CORES = (PRETA, BRANCA)
HANG = (0, 1, 0, 1, 0, 1)                                   # colour on each hanger
METAL = 0xC9CED8


def _lin(cor):
    return 0x4A4D5C if cor == PRETA else 0xC6CAD6


# =========================================================================== the polo
def camisa(c, cor, ab=0.6, w=9.0, estica=0.0):
    """Ribbed polo with a quarter zip, collar at y -300, hem at y 330; ab 0 closed .. 1 open."""
    lin = _lin(cor)
    corpo = skia.Path()
    corpo.moveTo(-105, -282)
    corpo.cubicTo(-190, -262, -240, -240, -262, -196)                    # shoulder
    corpo.lineTo(-362, 8)                                                # sleeve
    corpo.lineTo(-222, 62)
    corpo.lineTo(-196, -30)
    corpo.cubicTo(-186, 90, -178, 180, -196, 318)
    corpo.quadTo(0, 352, 196, 318)
    corpo.cubicTo(178, 180, 186, 90, 196, -30)
    corpo.lineTo(222, 62)
    corpo.lineTo(362, 8)
    corpo.lineTo(262, -196)
    corpo.cubicTo(240, -240, 190, -262, 105, -282)
    corpo.quadTo(0, -250, -105, -282)
    corpo.close()
    shape(c, corpo, cor, w=0, k=0.10)
    c.save()
    c.clipPath(corpo, doAntiAlias=True)
    tronco = poly_path([(-200, -290), (200, -290), (196, 360), (-196, 360)], smooth=False)
    c.save()
    c.clipPath(tronco, doAntiAlias=True)
    for k in range(-11, 12):                                             # the ribs
        q = skia.Path()
        q.moveTo(k * 17.5, -300)
        q.quadTo(k * 16.2, 60, k * 17.5, 360)
        c.drawPath(q, stroke(lin, 3.4))
    c.restore()
    for sx in (-1, 1):
        for k in range(6):
            c.drawLine(sx * (212 + 22 * k), -250 + 26 * k, sx * (212 + 29 * k), 80 - 8 * k, stroke(lin, 3.4))
        c.drawLine(sx * 372, -14, sx * 218, 44, stroke(lin, 5))          # sleeve hem
        c.drawLine(sx * 200, -190, sx * 196, -20, stroke(shade(cor, -0.3) if cor == BRANCA else 0x0D0E13, 6))
    c.drawPath(_hem(), stroke(lin, 5))
    c.restore()
    c.drawPath(corpo, stroke(INK, w))
    shape(c, rrect_path(-88, -334, 176, 60, 20), shade(cor, -0.12) if cor == BRANCA else 0x15161C, w=w)   # back of the collar
    # opening with the zip
    d = 12 + 50 * ab
    y0 = -140
    c.drawPath(poly_path([(-d, -276), (d, -276), (0, y0)], smooth=False), fill(shade(cor, -0.35) if cor == BRANCA else 0x0C0D12))
    shape(c, rrect_path(-22, y0 - 4, 44, 78, 4), cor, w=5)
    for sx in (-1, 1):
        c.drawLine(sx * d, -276, 0, y0, stroke(INK, 15))
        c.drawLine(sx * d, -276, 0, y0, stroke(METAL, 8))
    c.drawLine(0, y0, 0, y0 + 60, stroke(METAL, 8))
    zy = y0 if ab > 0.1 else -262
    shape(c, rrect_path(-13, zy - 10, 26, 26, 6), METAL, w=5)
    shape(c, rrect_path(-9, zy + 14, 18, 52, 7), METAL, w=5)
    for sx in (-1, 1):                                                   # collar
        g = poly_path([(sx * 86, -326), (sx * 122, -284), (sx * (96 + 24 * ab), -196), (sx * d, -262), (sx * (d + 4), -310)], smooth=False)
        shape(c, g, cor, w=w, k=0.08)
        c.drawLine(sx * (100 + 21 * ab), -212, sx * 114, -282, stroke(lin, 4))


def _hem():
    q = skia.Path()
    q.moveTo(-198, 294)
    q.quadTo(0, 328, 198, 294)
    return q


def _falta(c):
    p = stroke(0xF4C9D8, 14)
    p.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
    c.drawPath(poly_path([(-105, -290), (105, -290), (262, -196), (362, 8), (222, 62), (196, -30), (196, 325), (-196, 325),
                          (-196, -30), (-222, 62), (-362, 8), (-262, -196), (-105, -290)], smooth=False), p)
    text(c, "?", 0, 120, 330, 0xF4C9D8, name=BOLD)


def _pendura(c, k, fora):
    c.translate(0, -8)
    c.translate(0, -40)
    c.scale(0.215, 0.36)
    (_falta(c) if fora else camisa(c, CORES[HANG[k]], w=15))


def _braco(c, x0, y0, x1, y1):
    c.drawLine(x0, y0, x1, y1, stroke(INK, 70))
    c.drawLine(x0, y0, x1, y1, stroke(0xB97A50, 54))
    circle(c, x1, y1, 40, 0xB97A50, w=8)


@_prop
def polo(c, cor=0.0, ab=0.6, some=0.0, ph=0.0, mao=0.0):
    """One big polo, floating; some 1 = its ghost with a question mark; mao 1 = a hand pulls the zip (ab)."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    if some > 0.5:
        c.saveLayerAlpha(None, 95)
        camisa(c, CORES[int(cor)])
        c.restore()
        c.drawString("?", -118, 190, K._f(430), stroke(INK, 34))
        c.drawString("?", -118, 190, K._f(430), fill(0xFFFFFF))
        return
    camisa(c, CORES[int(cor)], ab)
    if mao > 0.5:
        _braco(c, 620, 330, 46, -70 if ab > 0.1 else -188)


@_prop
def armario(c, fora=0.0, conta=0.0, sino=0.0, ph=0.0):
    K.armario(c, 0, 0, 1.0, fora=fora, conta=conta, peca=_pendura)
    if sino > 0.5:
        c.save()
        c.translate(-372 + 149, -1035)
        c.scale(0.42, 0.42)
        _sino(c, math.sin(ph * 18) * 16)
        c.restore()


@_prop
def celular(c, cor=0.0, n=1.0):
    K.celular(c, 0, 0, 1.0, cor=cor, n=n, peca=lambda c, cor: (c.scale(0.86, 0.86), camisa(c, cor)), cores=CORES)


# =========================================================================== clues
def _sino(c, a):
    c.save()
    c.rotate(a)
    for sx in (-1, 1):                                                   # ribbon
        shape(c, ellipse_path(sx * 52, -8, 54, 30), 0xE64980, w=8)
    circle(c, 0, 178, 30, 0xE8A300, w=8)
    p = skia.Path()
    p.moveTo(-34, 14)
    p.cubicTo(-92, 40, -78, 120, -122, 162)
    p.lineTo(122, 162)
    p.cubicTo(78, 120, 92, 40, 34, 14)
    p.close()
    shape(c, p, 0xFFD43B, w=10, k=0.16)
    c.drawLine(-46, 60, -62, 128, stroke(0xFFFFFF, 12, 190))
    circle(c, 0, 0, 24, 0xE64980, w=8)
    c.restore()


@_prop
def sino(c, ph=0.0):
    _sino(c, 22 * math.sin(ph * 16))
    for sx in (-1, 1):
        for k in range(3):
            r = 190 + 50 * k
            c.drawArc(skia.Rect.MakeLTRB(-r, 90 - r, r, 90 + r), -22 if sx > 0 else 158, 44, False, stroke(0xFFFFFF, 14))


def _nuvem(c, x, y, r, ph):
    for k in range(5):
        a = k * 1.3 + ph
        c.drawCircle(x + r * 0.7 * math.cos(a), y + r * 0.4 * math.sin(a), r * 0.55, fill(0xDA77F2, 120))


@_prop
def cheiro(c, ph=0.0):
    """Trail of perfume along the floor towards the door."""
    for k in range(6):
        _nuvem(c, 70 * math.sin(k * 1.7 + ph * 2), -70 * k, 78 - 9 * k, ph + k)


@_prop
def perfume(c, ph=0.0):
    for k in range(6):
        d = (ph * 0.9 + k / 6) % 1.0
        _nuvem(c, -170 - 260 * d, -250 + 90 * math.sin(k * 2.1) * d, 40 + 60 * d, ph + k)
    shape(c, rrect_path(-150, -150, 300, 400, 46), 0x9775FA, w=11, k=0.14)
    shape(c, rrect_path(-52, -214, 104, 70, 10), METAL, w=9)
    shape(c, rrect_path(-80, -290, 160, 84, 18), 0x5F3DC4, w=10)
    circle(c, -82, -248, 12, INK, w=0)
    shape(c, rrect_path(-112, -40, 224, 170, 14), 0xFFFFFF, w=8)
    text(c, "CHEIRO", 0, 30, 50, INK, name=BOLD)
    text(c, "DE PAI", 0, 92, 50, INK, name=BOLD)
    c.drawLine(-118, -110, -118, -70, stroke(0xFFFFFF, 14, 180))


# =========================================================================== the cat in a polo
def _roupa_gato(c):
    """White polo over the cat's body: ribs, hem and two short sleeves."""
    lin = _lin(BRANCA)
    b = rrect_path(-120, -240, 268, 182, 66)
    shape(c, b, BRANCA, w=0, k=0.08)
    c.save()
    c.clipPath(b, doAntiAlias=True)
    for k in range(17):
        c.drawLine(-108 + 16 * k, -240, -108 + 16 * k, -58, stroke(lin, 3))
    c.restore()
    c.drawPath(b, stroke(INK, 7))
    for lx in (70, 120):
        shape(c, rrect_path(lx - 27, -98, 54, 52, 10), BRANCA, w=6)
    for sx in (-1, 1):
        shape(c, poly_path([(140, -146), (140 + sx * 74, -176), (140 + sx * 62, -112)], smooth=False), BRANCA, w=6)
    c.drawLine(140, -142, 140, -82, stroke(INK, 13))
    c.drawLine(140, -142, 140, -82, stroke(METAL, 7))


def gato(c, x, y, s=1.0, **kw):
    GA.gato(c, x, y, s, roupa=_roupa_gato, **kw)


# =========================================================================== places
def espelho(c, x, y, s=1.0, ph=0.0):
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-420, -900, 840, 860, 40), 0xF59F00, w=10, k=0.12)
    shape(c, rrect_path(-380, -860, 760, 780, 24), 0xCFE9F3, w=8, k=0.06)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-380, -860, 380, -80))
    for k, (dx, hair, st, sk, sh) in enumerate(((-262, 0xE9ECEF, "bald", "brown", BRANCA), (0, 0x1E1512, "short", "brown", PRETA), (262, 0xC2571A, "short", "light", PRETA))):
        look = ch.Look(skin=sk, shirt=sh, pants=0x3A3F4B, hair=hair, hair_style=st, height=1.1)     # their backs
        ch.draw(c, look, dict(ch.POSE, x=dx, y=-60, s=0.72, back=1, lean=6 * math.sin(ph * 5 + k), armL=100, elbL=90, armR=100, elbR=90))
    c.drawRect(skia.Rect.MakeLTRB(-380, -860, 380, -80), fill(0xCFE9F3, 110))
    c.restore()
    for a, b in ((-300, -60), (-200, 60)):
        c.drawLine(a, -500, b, -790, stroke(0xFFFFFF, 26, 170))
    c.restore()


def _garagem(c):
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0x495057, 0x868E96)
    for i, y in enumerate(range(-600, S.FLOOR - 60, 90)):
        c.drawLine(S.X0, y, S.X1, y, stroke(0x3B4147, 5))
        for x in range(-600 + 90 * (i % 2), 1700, 180):
            c.drawLine(x, y, x, y + 90, stroke(0x3B4147, 5))
    shape(c, rrect_path(130, 480, 250, 300, 12), 0xD6336C, w=9)
    text(c, "PAI", 255, 610, 90, 0xFFFFFF, name=BOLD)
    text(c, "FORTE", 255, 700, 66, 0xFFD43B, name=BOLD)
    K._chao(c, 0x6C757D, 0x495057)
    for x in (-40, 1120):                                                # dumbbells
        c.drawLine(x - 90, S.FLOOR + 40, x + 90, S.FLOOR + 40, stroke(INK, 26))
        for sx in (-1, 1):
            shape(c, rrect_path(x + sx * 95 - 26, S.FLOOR - 30, 52, 140, 14), 0xE8590C, w=8)
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 500, 110), fill(0x228BE6))
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 500, 110), stroke(INK, 7))


def _sala_polo(c):
    K._sala(c)
    K._quadro(c, 620, 560, lambda c, k: (c.scale(0.62, 0.8), camisa(c, CORES[(0, 1, 0)[k]], w=16)))


S.SCENES.update(polo_sala=_sala_polo, polo_garagem=_garagem)


# =========================================================================== the family
def vestida(cor):
    """Costume hooks: wears the polo (ribs, zip, collar) with short sleeves over bare arms."""
    lin = _lin(cor)

    def body(c, look, p, dims, top, hip):
        a, b = dims[0] / 2, dims[1] / 2
        c.save()
        c.clipPath(ch._torso_path(dims[0], dims[1], top, hip), doAntiAlias=True)
        for k in range(-7, 8):
            c.drawLine(k * a / 7.5, top, k * b / 7.5, hip + 10, stroke(lin, 3))
        c.restore()
        y = top + 78
        c.drawPath(poly_path([(-26, top), (26, top), (0, y)], smooth=False), fill(look.skin))
        for sx in (-1, 1):
            c.drawLine(sx * 26, top, 0, y, stroke(INK, 10))
            c.drawLine(sx * 26, top, 0, y, stroke(METAL, 5))
            shape(c, poly_path([(sx * 26, top + 4), (sx * 74, top + 4), (sx * 54, top + 56)], smooth=False), cor, w=6)
        shape(c, rrect_path(-6, y - 6, 12, 32, 4), METAL, w=4)

    def cuff(c, arm, w):
        m = skia.PathMeasure(arm, False)
        seg = skia.Path()
        n = m.getLength() * 0.44
        m.getSegment(0, n, seg, True)
        for ww, cl in ((w + 24, INK), (w + 11, cor)):
            pt = stroke(cl, ww)
            pt.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawPath(seg, pt)
        c.drawCircle(*arm.getPoint(0), w / 2 + 5, fill(cor))
        pos, tan = m.getPosTan(n)
        nx, ny = -tan.y() * (w / 2 + 12), tan.x() * (w / 2 + 12)
        c.drawLine(pos.x() - nx, pos.y() - ny, pos.x() + nx, pos.y() + ny, stroke(INK, 7))

    return dict(body=body, cuff=cuff)


def looks(L):
    E, J = 0x3A2414, 0x3B5BDB
    L["pai_p"] = ch.Look(skin="brown", shirt=PRETA, sleeve=0xB97A50, pants=0x3A3F4B, shoes=0xFFFFFF, hair=0x1E1512, hair_style="short", eyes=E, height=1.2, width=1.08, extras=("mustache",), fx=vestida(PRETA))
    L["vo_p"] = ch.Look(skin="brown", shirt=BRANCA, sleeve=0xB97A50, pants=0x3A3F4B, shoes=0xFFFFFF, hair=0xE9ECEF, hair_style="bald", eyes=E, height=1.08, extras=("glasses", "mustache"), fx=vestida(BRANCA))
    L["viz_p"] = ch.Look(skin="light", shirt=PRETA, sleeve=0xF6C9A4, pants=J, shoes=0xFFFFFF, hair=0xC2571A, hair_style="short", eyes=E, height=1.14, fx=vestida(PRETA))
    L["nico_p"] = ch.Look(skin="brown", shirt=BRANCA, sleeve=0xB97A50, pants=J, shoes=0xFFFFFF, hair=0x1E1512, hair_style="spiky", eyes=E, fx=vestida(BRANCA))
    L["nico_q"] = ch.Look(skin="brown", shirt=PRETA, sleeve=0xB97A50, pants=J, shoes=0xFFFFFF, hair=0x1E1512, hair_style="spiky", eyes=E, fx=vestida(PRETA))
    return L
