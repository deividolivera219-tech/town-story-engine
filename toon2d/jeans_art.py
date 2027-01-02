"""Art for jeans (who is taking the baggy jeans?): the jeans, the clues, the square with the ramp, grandpa the lamp.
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

CORES = (0x24252B, 0x5A5D66, 0x93A8DC, 0x22305F)              # preta cinza azul clara azul escura
LINHA = (0x5D606C, 0xA3A7B2, 0x5E76B4, 0xB9945A)              # stitching
NOMES = ("PRETA", "CINZA", "AZUL CLARA", "AZUL ESCURA")
METAL, BOTA = 0xC9CED8, 0xE0B878


# =========================================================================== the jeans
def _perna(sx, topo=-270):
    p = skia.Path()
    p.moveTo(0, topo)
    p.lineTo(sx * 146, topo)
    p.cubicTo(sx * 176, -150, sx * 232, -40, sx * 238, 90)
    p.cubicTo(sx * 242, 170, sx * 262, 210, sx * 250, 250)                # the cloth piles up on the boot
    p.quadTo(sx * 236, 282, sx * 244, 326)
    p.quadTo(sx * 130, 346, sx * 30, 328)
    p.cubicTo(sx * 18, 280, sx * 30, 230, sx * 24, 180)
    p.cubicTo(sx * 20, 90, sx * 10, 30, 0, -40)
    p.close()
    return p


def _traco(c, pts, cor, w=4.5, dash=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for k in range(1, len(pts) - 1, 2):
        p.quadTo(*pts[k], *pts[k + 1])
    pt = stroke(cor, w)
    if dash:
        pt.setPathEffect(skia.DashPathEffect.Make([13, 8], 0))
    c.drawPath(p, pt)


def bota(c, sx, w=9.0):
    """Chunky beige boot, toe outwards."""
    c.save()
    c.translate(sx * 134, 330)
    c.scale(sx, 1)
    shape(c, poly_path([(-86, 62), (-80, -34), (30, -34), (62, 4), (112, 18), (124, 62)]), BOTA, w=w)
    shape(c, rrect_path(-94, 48, 226, 34, 12), shade(BOTA, -0.14), w=w)
    for k in range(5):
        c.drawLine(-66 + 42 * k, 66, -66 + 42 * k, 82, stroke(INK, 7))
    for k in range(2):
        c.drawLine(14 + 24 * k, -8 + 16 * k, 44 + 24 * k, -22 + 16 * k, stroke(shade(BOTA, -0.35), 8))
    c.restore()


def jeans(c, k, botas=False, w=9.0, aberto=0.0):
    """Baggy jeans, waist at y -330, hem at y 330."""
    cor, li = CORES[k], LINHA[k]
    dob = shade(cor, -0.25) if k else 0x0E0F14
    if botas:
        for sx in (-1, 1):
            bota(c, sx, w)
    for sx in (-1, 1):
        p = _perna(sx)
        shape(c, p, cor, w=w, k=0.12)
        c.save()
        c.clipPath(p, doAntiAlias=True)
        for j in range(-6, 30):                                          # denim grain
            c.drawLine(sx * (j * 14 - 60), -280, sx * (j * 14 - 130), 350, stroke(shade(cor, 0.12), 2.2, 110))
        c.drawPath(ellipse_path(sx * 128, 40, 46, 170), fill(shade(cor, 0.16), 70))              # faded thigh
        _traco(c, [(sx * 214, -120), (sx * 226, 60), (sx * 226, 180), (sx * 240, 240), (sx * 222, 300)], li)   # side seam
        _traco(c, [(sx * 14, 10), (sx * 40, 120), (sx * 38, 200), (sx * 46, 250), (sx * 44, 300)], li)         # inseam
        _traco(c, [(sx * 20, 302), (sx * 130, 318), (sx * 250, 298)], li)                        # hem
        for y, d in ((196, 16), (236, -12), (268, 10)):                                         # folds over the boot
            _traco(c, [(sx * 236, y), (sx * 150, y + 34 + d), (sx * 84, y + d)], dob, 8, False)
        _traco(c, [(sx * 30, -20), (sx * 84, 20), (sx * 120, -2)], dob, 6, False)
        c.restore()
        c.drawPath(p, stroke(INK, w))
        b = _bolso(sx)
        c.drawPath(b, stroke(dob, 11))                                                          # front pocket
        _traco(c, [(sx * 146, -168), (sx * 84, -160), (sx * 66, -266)], li)
        for x, y in ((144, -186), (62, -258)):
            c.drawCircle(sx * x, y, 5.5, fill(METAL))
    # fly
    _traco(c, [(40, -266), (46, -110), (4, -92)], li, 5)
    c.drawLine(0, -268, 0, -44, stroke(dob, 7))
    if aberto > 0.02:
        a = 34 * aberto
        c.drawPath(poly_path([(-a, -272), (a, -272), (0, -110)], smooth=False), fill(0x17181D))
        for sx in (-1, 1):
            c.drawLine(sx * a, -272, 0, -110, stroke(METAL, 9))
    shape(c, rrect_path(-152, -332, 304, 66, 12), cor, w=w, k=0.08)                              # waistband
    for y in (-321, -277):
        _traco(c, [(-146, y), (0, y), (146, y)], li, 4)
    for x in (-118, -52, 60, 118):
        shape(c, rrect_path(x - 10, -340, 20, 84, 5), cor, w=6)
    circle(c, 6, -299, 17, METAL, w=6)
    c.drawCircle(6, -299, 6, fill(0x8D93A0))


def _bolso(sx):
    p = skia.Path()
    p.moveTo(sx * 156, -190)
    p.quadTo(sx * 76, -178, sx * 56, -266)
    return p


def _falta(c):
    p = stroke(0xF4C9D8, 14)
    p.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
    c.drawPath(poly_path([(-150, -330), (150, -330), (170, -170), (240, 90), (244, 326), (30, 328), (22, 150), (0, -30),
                          (-22, 150), (-30, 328), (-244, 326), (-240, 90), (-170, -170)]), p)
    text(c, "?", 0, 60, 260, 0xF4C9D8, name=BOLD)


def _pendura(c, k, fora):
    c.scale(0.42, 0.62)
    (_falta(c) if fora else jeans(c, k, w=12))


@_prop
def calca(c, cor=0.0, botas=0.0, some=0.0, ph=0.0, mao=0.0, ab=0.0):
    """One big pair, floating; some 1 = its ghost with a question mark; mao 1 = a hand in the pocket; ab opens the fly."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    if some > 0.5:
        c.saveLayerAlpha(None, 95)
        jeans(c, int(cor))
        c.restore()
        c.drawString("?", -118, 160, K._f(430), stroke(INK, 34))
        c.drawString("?", -118, 160, K._f(430), fill(0xFFFFFF))
        return
    jeans(c, int(cor), botas > 0.5, aberto=ab)
    if mao > 0.5:                                                        # clipped at the pocket's edge
        d = 12 * math.sin(ph * 5)
        a = _bolso(-1)
        a.lineTo(300, -1100)
        a.lineTo(-900, -1100)
        a.lineTo(-900, -190)
        a.close()
        c.save()
        c.clipPath(a, doAntiAlias=True)
        for cl, w in ((INK, 74), (0xB97A50, 58)):
            c.drawLine(-330, -640, -112 + d * 0.3, -210 + d, stroke(cl, w))
        c.restore()
        c.drawPath(_bolso(-1), stroke(INK, 9))


@_prop
def armario(c, fora=0.0, conta=0.0):
    K.armario(c, 0, 0, 1.0, fora=fora, conta=conta, peca=_pendura, n=4)


@_prop
def celular(c, cor=0.0, n=1.0):
    K.celular(c, 0, 0, 1.0, cor=cor, n=n, peca=lambda c, cor: jeans(c, CORES.index(cor)), cores=CORES)


# =========================================================================== clues
def _bengala(c):
    """Cane, handle at the origin, tip at y 520."""
    p = skia.Path()
    p.moveTo(0, 510)
    p.lineTo(0, 20)
    p.cubicTo(0, -80, -130, -80, -130, 20)
    p.lineTo(-130, 50)
    for w, cl in ((46, INK), (30, 0x9C5B2E)):
        c.drawPath(p, stroke(cl, w))
    c.drawLine(0, 492, 0, 516, stroke(INK, 44))
    c.drawLine(-6, 60, -6, 440, stroke(0xC98A5E, 7))


@_prop
def bengala(c, ph=0.0):
    c.rotate(8 * math.sin(ph * 5))
    c.translate(60, -230)
    _bengala(c)


def _pata(c):
    """The cat's front paw, raised to swear."""
    c.drawLine(90, -130, 318, -200, stroke(INK, 52))
    c.drawLine(90, -130, 318, -200, stroke(GA.CAT, 38))
    c.drawLine(318, -200, 336, -286, stroke(INK, 52))
    c.drawLine(318, -200, 336, -286, stroke(GA.CAT, 38))
    circle(c, 338, -306, 36, GA.CAT_L, w=7)
    for dx in (-16, 0, 16):
        c.drawCircle(338 + dx, -322 + abs(dx) * 0.4, 6, fill(0xFF8FA3))
    c.drawPath(ellipse_path(338, -298, 13, 10), fill(0xFF8FA3))


def gato(c, x, y, s=1.0, pata=0.0, **kw):
    GA.gato(c, x, y, s, roupa=_pata if pata > 0.5 else None, **kw)


def bengala_mao(c, x, y):
    c.save()
    c.translate(x, y)
    c.scale(0.36, 0.36)
    c.translate(60, 20)
    _bengala(c)
    c.restore()


@_prop
def filma(c, ph=0.0, mostra=0.0):
    """Phone lying on its side, filming the dark room; mostra 0..1 brings in the cane that hooks the jeans."""
    shape(c, rrect_path(-500, -330, 1000, 660, 60), 0x1B1A22, w=11)
    t = rrect_path(-450, -285, 900, 570, 24)
    c.save()
    c.clipPath(t, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(-450, -285, 450, 285), fill(0x24386E))
    c.drawRect(skia.Rect.MakeLTRB(-450, 190, 450, 285), fill(0x1A2850))
    d = 150 * mostra
    c.save()
    c.translate(-120 + d, 20)
    c.scale(0.62, 0.62)
    jeans(c, 3)
    c.restore()
    if mostra > 0.01:
        c.save()
        c.translate(520 - 330 * mostra + 60, -150)
        c.rotate(-62)
        c.scale(0.9, 0.9)
        _bengala(c)
        c.restore()
    c.drawRect(skia.Rect.MakeLTRB(-450, -285, 450, 285), fill(0x0B1C4A, 70))
    c.restore()
    if int(ph * 2.5) % 2 == 0:
        c.drawCircle(-392, -232, 20, fill(0xFA5252))
    text(c, "REC", -300, -212, 58, 0xFFFFFF, name=BOLD)
    text(c, "03:12", 350, -212, 52, 0xFFFFFF, name=BOLD)


@_prop
def skate(c, ph=0.0, roda=0.0):
    p = skia.Path()
    p.moveTo(-176, -62)
    p.quadTo(-150, -36, -110, -36)
    p.lineTo(110, -36)
    p.quadTo(150, -36, 176, -62)
    c.drawPath(p, stroke(INK, 34))
    c.drawPath(p, stroke(0xFF6B9D, 20))
    for x in (-96, 96):
        circle(c, x, -10, 21, 0xFFD43B, w=7)
        a = ph * 14
        c.drawLine(x - 9 * math.cos(a), -10 - 9 * math.sin(a), x + 9 * math.cos(a), -10 + 9 * math.sin(a), stroke(INK, 5))


@_prop
def corrimao(c):
    for x in (-230, 230):
        c.drawLine(x, 0, x, -190, stroke(INK, 34))
        c.drawLine(x, 0, x, -190, stroke(METAL, 20))
    c.drawLine(-290, -190, 290, -190, stroke(INK, 40))
    c.drawLine(-290, -190, 290, -190, stroke(0xFFD43B, 25))


def cupula(c, x, y):
    """The lampshade worn over the whole head."""
    c.drawPath(ellipse_path(x, y + 10, 250, 230), fill(0xFFE58A, 34))
    shape(c, poly_path([(x - 92, y - 150), (x + 92, y - 150), (x + 162, y + 104), (x - 162, y + 104)], smooth=False), 0xFFE08A, w=8, k=0.10)
    for k in (-1, 0, 1):
        c.drawLine(x + 46 * k, y - 146, x + 82 * k, y + 100, stroke(0xE8A93A, 6))
    c.drawLine(x - 160, y + 92, x + 160, y + 92, stroke(0xE8590C, 15))
    c.drawLine(x - 94, y - 140, x + 94, y - 140, stroke(0xE8590C, 13))
    circle(c, x, y - 166, 15, 0xE8590C, w=6)


# =========================================================================== places
def _praca(c):
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0x4DABF7, 0xD0EBFF)
    circle(c, 860, 320, 90, 0xFFE066, w=8)
    for x, w, h, cl in ((-420, 300, 760, 0xF783AC), (-80, 260, 560, 0xFFD43B), (210, 300, 700, 0x9775FA), (560, 260, 520, 0xFF922B), (860, 320, 800, 0x63E6BE)):
        shape(c, rrect_path(x, S.FLOOR - 40 - h, w, h + 10, 4), cl, w=8)
        for i in range(2):
            for j in range(int(h / 170)):
                shape(c, rrect_path(x + w * 0.16 + i * w * 0.42, S.FLOOR - h + 20 + j * 160, w * 0.26, 80, 6), 0xE7F5FF, w=6)
    K._chao(c, 0xB9C0C9, 0x949CA8)
    r = skia.Path()                                                      # quarter pipe on the right
    r.moveTo(1240, S.FLOOR - 330)
    r.lineTo(1080, S.FLOOR - 330)
    r.quadTo(1010, S.FLOOR + 10, 760, S.FLOOR + 20)
    r.lineTo(1240, S.FLOOR + 20)
    r.close()
    shape(c, r, 0xE8590C, w=9, k=0.12)
    for x in (-120, 260, 640, 1020):
        c.drawLine(x, S.FLOOR + 180, x + 190, S.FLOOR + 180, stroke(0xFFFFFF, 16, 170))


def _sala_jeans(c):
    K._sala(c)
    K._quadro(c, 620, 560, lambda c, k: jeans(c, (0, 2, 3)[k], w=16))


S.SCENES.update(jeans_sala=_sala_jeans, jeans_praca=_praca)


# =========================================================================== the family
def vestida(k, cores=CORES, linha=LINHA, sobe=0):
    """Costume hook: wears a pair of the baggy jeans over the boots; sobe = how much higher the hem sits."""
    cor, li = cores[k], linha[k]

    def body(c, look, p, dims, top, hip):
        tw = dims[1] / 2
        for sx, key in ((-1, "legL"), (1, "legR")):
            a = math.radians(p[key])
            hx = sx * 36 + sx * math.sin(a) * ch.LEG_L
            hy = hip + math.cos(a) * ch.LEG_L - 16 - sobe
            my = hip + (hy - hip) * 0.6
            q = skia.Path()
            q.moveTo(0, hip - 16)
            q.lineTo(sx * (tw + 3), hip - 16)
            q.cubicTo(sx * (tw + 12), hip + 30, hx + sx * 52, my - 10, hx + sx * 50, my + 14)
            q.quadTo(hx + sx * 64, hy - 16, hx + sx * 54, hy)
            q.lineTo(hx - sx * 42, hy)
            q.quadTo(hx - sx * 40, my, 0, hip + 46)
            q.close()
            shape(c, q, cor, w=7, k=0.12)
            _traco(c, [(hx - sx * 40, hy - 11), (hx, hy - 7), (hx + sx * 52, hy - 11)], li, 3.5)
            _traco(c, [(hx + sx * 48, my + 24), (hx + sx * 20, my + 38), (hx, my + 26)], shade(cor, -0.25) if k else 0x0E0F14, 5, False)
            _traco(c, [(sx * (tw - 2), hip + 34), (sx * 34, hip + 34), (sx * 30, hip + 4)], li, 3.5)
        shape(c, rrect_path(-tw - 6, hip - 30, 2 * tw + 12, 30, 7), cor, w=7, k=0.06)
        c.drawLine(0, hip, 0, hip + 42, stroke(li, 4))
        circle(c, 0, hip - 15, 8, METAL, w=4)
    return dict(body=body)


def looks(L):
    E = 0x3A2414
    kw = dict(shoes=BOTA, eyes=E)
    L["vo_j"] = ch.Look(skin="brown", shirt=0x9C36B5, pants=CORES[0], hair=0xE9ECEF, hair_style="bun", height=1.04, extras=("glasses",), fx=vestida(0), **kw)
    L["mae_j"] = ch.Look(skin="brown", shirt=0xFFC21A, pants=CORES[1], hair=0x3B2116, hair_style="bun", height=1.12, fx=vestida(1), **kw)
    L["viz_j"] = ch.Look(skin="light", shirt=0xE03131, pants=CORES[2], hair=0xC2571A, hair_style="short", height=1.14, fx=vestida(2), **kw)
    L["avo_j"] = ch.Look(skin="brown", shirt=0xF1E3C8, pants=CORES[3], hair=0xE9ECEF, hair_style="bald", height=1.12, extras=("mustache",), fx=vestida(3), **kw)
    for k in range(4):
        L["nico_j%d" % k] = ch.Look(skin="brown", shirt=0xF8F9FA if k == 0 else 0x24252B, pants=CORES[k], hair=0x1E1512, hair_style="spiky", fx=vestida(k), **kw)
    return L
