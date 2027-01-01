"""Art for cargo (my brother steals the cargo pants to smuggle snacks): the cargo pants, what the pockets hold, grandma's armchair.
The legs and boots come from jeans_art, the rooms from calca_art."""
import math

import skia

from . import calca_art as K
from . import character as ch
from . import jeans_art as J
from . import scenes as S
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text, shade

CORES = (0x26272D, 0x5A5D66, 0xD3B988, 0xA9B7A3)                         # preta cinza bege verde
LINHA = (0x5D606C, 0x9EA2AE, 0x9C7F4C, 0x6F806A)                         # stitching
NOMES = ("PRETA", "CINZA", "BEGE", "VERDE")
MANTA, POLT = 0xE64980, 0x7048E8


# =========================================================================== what the pockets hold
def coxinha(c):
    p = skia.Path()
    p.moveTo(0, -130)
    p.cubicTo(26, -60, 104, -20, 104, 50)
    p.cubicTo(104, 112, 56, 128, 0, 128)
    p.cubicTo(-56, 128, -104, 112, -104, 50)
    p.cubicTo(-104, -20, -26, -60, 0, -130)
    shape(c, p, 0xE8912D, w=9, k=0.16)
    for k in range(16):
        c.drawCircle(-66 + (k * 47) % 134, 10 + (k * 29) % 96, 6, fill(0xFFC56B))


def brigadeiro(c):
    shape(c, poly_path([(-96, 30), (96, 30), (68, 124), (-68, 124)], smooth=False), 0xF783AC, w=9)
    for k in range(-2, 3):
        c.drawLine(36 * k, 44, 27 * k, 114, stroke(0xC2255C, 6))
    circle(c, 0, -14, 92, 0x5C3317, w=9, k=0.2)
    for k in range(20):
        a, r = k * 2.4, 16 + 3.2 * k
        x, y = r * math.cos(a), -14 + r * math.sin(a)
        c.drawLine(x - 8, y - 4, x + 8, y + 4, stroke((0xFFD43B, 0xFF6B9D, 0x74C0FC, 0xFFFFFF)[k % 4], 8))


def controle(c):
    shape(c, rrect_path(-58, -150, 116, 300, 30), 0x343A46, w=9, k=0.12)
    circle(c, 0, -106, 18, 0xFA5252, w=5)
    for k in range(9):
        c.drawCircle(-30 + 30 * (k % 3), -48 + 42 * (k // 3), 11, fill(0xCED4DA))
    c.drawPath(rrect_path(-34, 86, 68, 26, 12), fill(0x4DABF7))


ITENS = (coxinha, brigadeiro, controle)


@_prop
def item(c, k=0.0, some=0.0, ph=0.0):
    """One snack, or the remote; some 1 = only its dashed outline."""
    c.rotate(5 * math.sin(ph * 4))
    if some > 0.5:
        p = stroke(0xFFFFFF, 12)
        p.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
        c.drawCircle(0, 0, 150, p)
        text(c, "?", 0, 74, 220, 0xFFFFFF, name=BOLD)
        return
    ITENS[int(k)](c)


@_prop
def migalhas(c, n=6.0, ph=0.0):
    """Crumbs on the corridor floor, leading to the door."""
    for i in range(int(n)):
        y, s = 20 + 78 * i, 0.4 + 0.11 * i
        x = (70 if i % 2 else -70) * (0.7 + 0.1 * i)
        for dx, dy, r in ((0, 0, 30), (46, 16, 17), (-40, 22, 15), (16, -28, 12), (-22, -18, 10)):
            circle(c, x + dx * s, y + dy * s, r * s, 0xE8912D, w=5 * s)


# =========================================================================== the pants
def _bolsao(c, sx, cor, li, w, ab, coisa):
    """Side pocket at the thigh, its flap lifted by ab; coisa(c) sticks out of it."""
    c.save()
    c.translate(sx * 176, 36)
    c.rotate(-sx * 5)
    if coisa:
        c.save()
        c.translate(0, -92)
        c.rotate(sx * 10)
        c.scale(0.62, 0.62)
        coisa(c)
        c.restore()
    shape(c, rrect_path(-62, -52, 124, 158, 10), shade(cor, 0.06), w=w)
    c.drawLine(0, -40, 0, 96, stroke(li, 7))
    J._traco(c, [(-50, 92), (0, 94), (50, 92)], li, 4)
    h = 50 - 100 * ab
    f = poly_path([(-70, -56), (70, -56), (68, -56 + h), (-68, -56 + h)], smooth=False)
    if not coisa or ab < 0.5:
        shape(c, f, shade(cor, 0.10), w=w)
        if ab < 0.5:
            J._traco(c, [(-58, -68 + h), (0, -66 + h), (58, -68 + h)], li, 4)
    c.restore()


def cargo(c, k, botas=False, w=9.0, st=0.0, ab=0.0, cheio=0):
    """Baggy cargo pants, waist at y -330, hem at y 330. st stretches the elastic, ab lifts the side flaps, cheio = bit mask of ITENS."""
    cor, li = CORES[k], LINHA[k]
    dob = shade(cor, -0.22) if k else 0x0E0F14
    if botas:
        for sx in (-1, 1):
            J.bota(c, sx, w)
    b = 150 + 56 * st
    if st > 0.02:
        shape(c, poly_path([(-b + 6, -290), (b - 6, -290), (170, -150), (-170, -150)], smooth=False), cor, w=w, k=0.08)
    for sx in (-1, 1):
        p = J._perna(sx)
        shape(c, p, cor, w=w, k=0.10)
        c.save()
        c.clipPath(p, doAntiAlias=True)
        J._traco(c, [(sx * 198, -140), (sx * 224, 60), (sx * 226, 180), (sx * 240, 240), (sx * 222, 300)], li)
        J._traco(c, [(sx * 14, 10), (sx * 40, 120), (sx * 38, 200), (sx * 46, 250), (sx * 44, 300)], li)
        J._traco(c, [(sx * 20, 302), (sx * 130, 318), (sx * 250, 298)], li)
        for y, d in ((196, 16), (236, -12), (268, 10)):
            J._traco(c, [(sx * 236, y), (sx * 150, y + 34 + d), (sx * 84, y + d)], dob, 8, False)
        c.restore()
        c.drawPath(p, stroke(INK, w))
        c.drawPath(J._bolso(sx), stroke(dob, 11))
        J._traco(c, [(sx * 146, -168), (sx * 84, -160), (sx * 66, -266)], li)
        _bolsao(c, sx, cor, li, w, 1.0 if cheio & (1 if sx < 0 else 2) else ab, ITENS[0 if sx < 0 else 1] if cheio & (1 if sx < 0 else 2) else None)
    c.drawLine(0, -268, 0, -44, stroke(dob, 7))
    shape(c, rrect_path(-b, -334, 2 * b, 70, 24), cor, w=w, k=0.08)                      # elastic waist
    for j in range(1, 17):
        x = -b + 2 * b * j / 17
        c.drawLine(x, -320, x, -278, stroke(li, 4))
    if cheio & 4:                                                                        # the remote, in the front pocket
        a = J._bolso(1)
        for q in ((-100, -700), (500, -700), (500, -190)):
            a.lineTo(*q)
        a.close()
        c.save()
        c.clipPath(a, doAntiAlias=True)
        c.translate(122, -292)
        c.rotate(14)
        c.scale(0.8, 0.8)
        controle(c)
        c.restore()
    for sx in (-1, 1):                                                                   # drawstring
        q = skia.Path()
        q.moveTo(sx * 12, -298)
        q.cubicTo(sx * 44, -250, sx * 34, -180, sx * 32, -110)
        c.drawPath(q, stroke(INK, 19))
        c.drawPath(q, stroke(shade(cor, 0.3), 10))
        shape(c, rrect_path(sx * 32 - 10, -122, 20, 36, 6), J.METAL, w=5)


@_prop
def calca(c, cor=0.0, botas=0.0, some=0.0, ph=0.0, mao=0.0, st=0.0, ab=0.0, cheio=0.0):
    """One big pair, floating; some 1 = its ghost with a question mark; mao 1 = a hand in the front pocket."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    if some > 0.5:
        c.saveLayerAlpha(None, 95)
        cargo(c, int(cor))
        c.restore()
        c.drawString("?", -118, 160, K._f(430), stroke(INK, 34))
        c.drawString("?", -118, 160, K._f(430), fill(0xFFFFFF))
        return
    cargo(c, int(cor), botas > 0.5, st=st, ab=ab, cheio=int(cheio))
    if mao > 0.5:
        d = 12 * math.sin(ph * 5)
        a = J._bolso(-1)
        for q in ((300, -1100), (-900, -1100), (-900, -190)):
            a.lineTo(*q)
        a.close()
        c.save()
        c.clipPath(a, doAntiAlias=True)
        for cl, w in ((INK, 74), (0xB97A50, 58)):
            c.drawLine(-330, -640, -112 + d * 0.3, -210 + d, stroke(cl, w))
        c.restore()
        c.drawPath(J._bolso(-1), stroke(INK, 9))
    if st > 0.02:                                                                        # hands pulling the waist
        for sx in (-1, 1):
            hx = sx * (158 + 56 * st)
            for cl, w in ((INK, 66), (0xB97A50, 50)):
                c.drawLine(hx, -300, sx * 760, -340, stroke(cl, w))
            for j in range(3):
                shape(c, rrect_path(hx - 26, -334 + 23 * j, 52, 24, 11), 0xB97A50, w=5)


def _pendura(c, k, fora):
    c.scale(0.42, 0.62)
    (J._falta(c) if fora else cargo(c, k, w=12))


@_prop
def armario(c, fora=0.0, conta=0.0):
    K.armario(c, 0, 0, 1.0, fora=fora, conta=conta, peca=_pendura, n=4)


@_prop
def celular(c, cor=0.0, n=1.0):
    K.celular(c, 0, 0, 1.0, cor=cor, n=n, peca=lambda c, cor: cargo(c, CORES.index(cor)), cores=CORES)


# =========================================================================== grandma's armchair
@_prop
def poltrona(c, dorme=1.0, ph=0.0, treme=0.0):
    """Armchair; dorme 1 = someone asleep under the blanket: a grey bun on top, green legs and boots below."""
    shape(c, rrect_path(-190, -520, 380, 440, 90), POLT, w=9, k=0.12)
    for sx in (-1, 1):
        shape(c, rrect_path(sx * 120 - 12, -24, 24, 34, 6), 0x7B4B2A, w=7)
    shape(c, rrect_path(-160, -230, 320, 210, 30), shade(POLT, 0.14), w=8)
    if dorme > 0.5:
        r = 7 * math.sin(ph * 4) + 14 * treme * math.sin(ph * 60)
        circle(c, 6, -452 - r, 38, 0xE9ECEF, w=8)
        for sx in (-1, 1):
            c.save()
            c.translate(sx * 4, -138)
            c.scale(0.48, 0.48)
            J.bota(c, sx, 14)
            c.restore()
            shape(c, poly_path([(sx * 18, -150), (sx * 104, -150), (sx * 116, 8), (sx * 20, 8)], smooth=False), CORES[3], w=8, k=0.08)
            shape(c, rrect_path(sx * 86 - 24, -98, 48, 62, 5), shade(CORES[3], 0.08), w=6)
            J._traco(c, [(sx * 24, -4), (sx * 66, 0), (sx * 112, -4)], LINHA[3], 4)
        p = skia.Path()
        p.moveTo(-146, -112)
        p.cubicTo(-176, -270, -118, -430 - r, 0, -430 - r)
        p.cubicTo(118, -430 - r, 176, -270, 146, -112)
        for j in range(7):
            x = 146 - 292 * (j + 1) / 7
            p.quadTo(x + 21, -86, x, -112)
        p.close()
        shape(c, p, MANTA, w=9, k=0.12)
        c.save()
        c.clipPath(p, doAntiAlias=True)
        for j in range(5):
            J._traco(c, [(-180, -360 + 60 * j), (0, -400 + 60 * j), (180, -360 + 60 * j)], 0xFFDEEB, 11, False)
        c.restore()
    for sx in (-1, 1):
        shape(c, rrect_path(sx * 180 - 46, -300, 92, 290, 44), shade(POLT, 0.08), w=9, k=0.1)


def manta_mao(c, x, y):
    """The blanket, pulled off."""
    shape(c, poly_path([(x - 30, y - 10), (x + 40, y - 20), (x + 96, y + 190), (x + 30, y + 168), (x - 20, y + 200), (x - 84, y + 176)]), MANTA, w=7, k=0.12)
    for j in range(3):
        J._traco(c, [(x - 40 - 8 * j, y + 40 + 44 * j), (x, y + 56 + 44 * j), (x + 54 + 10 * j, y + 40 + 44 * j)], 0xFFDEEB, 8, False)


def _sala(c):
    K._sala(c)
    K._quadro(c, 620, 560, lambda c, k: cargo(c, k, w=16))


S.SCENES.update(cargo_sala=_sala)


# =========================================================================== the family
def vestida(k, cheio=0):
    """Costume hook: wears the cargo pants; cheio = bit mask of what bulges out of the pockets."""
    cor, li = CORES[k], LINHA[k]
    base = J.vestida(k, CORES, LINHA)["body"]

    def body(c, look, p, dims, top, hip):
        base(c, look, p, dims, top, hip)
        tw = dims[1] / 2
        if cheio & 4:
            c.save()
            c.translate(34, hip - 8)
            c.rotate(10)
            c.scale(0.2, 0.2)
            controle(c)
            c.restore()
            c.drawLine(16, hip + 18, 56, hip + 12, stroke(INK, 7))
        for sx, key in ((-1, "legL"), (1, "legR")):
            a = math.radians(p[key])
            x, y = sx * 58 + sx * math.sin(a) * 75, hip + 62
            if cheio & (1 if sx < 0 else 2):
                c.save()
                c.translate(x + sx * 4, y - 32)
                c.rotate(sx * 12)
                c.scale(0.26, 0.26)
                ITENS[0 if sx < 0 else 1](c)
                c.restore()
            shape(c, rrect_path(x - 21, y - 20, 42, 46, 5), shade(cor, 0.08), w=6)
            if not cheio:
                shape(c, rrect_path(x - 23, y - 22, 46, 17, 4), shade(cor, 0.12), w=5)
            c.drawLine(x, y, x, y + 22, stroke(li, 4))
        shape(c, rrect_path(-tw - 7, hip - 31, 2 * tw + 14, 32, 12), cor, w=7, k=0.06)
        for sx in (-1, 1):
            c.drawLine(0, hip - 10, sx * 12, hip + 34, stroke(INK, 11))
            c.drawLine(0, hip - 10, sx * 12, hip + 34, stroke(shade(cor, 0.35), 5))
    return dict(body=body)


def looks(L):
    E = 0x3A2414
    irmao = dict(skin="brown", shirt=0x1C7ED6, hair=0x1E1512, hair_style="short", eyes=E, height=1.1)
    L["irm_a"] = ch.Look(pants=0xE03131, shoes=0xFFFFFF, **irmao)
    L["irm_b"] = ch.Look(pants=CORES[0], shoes=J.BOTA, fx=vestida(0, 7), **irmao)
    L["irm_c"] = ch.Look(pants=CORES[0], shoes=J.BOTA, fx=vestida(0), **irmao)
    kw = dict(skin="brown", shoes=J.BOTA, eyes=E)
    L["mae_g"] = ch.Look(shirt=0xFFC21A, pants=CORES[1], hair=0x3B2116, hair_style="bun", height=1.12, fx=vestida(1), **kw)
    L["nico_g"] = ch.Look(shirt=0xFFC21A, pants=CORES[2], hair=0x1E1512, hair_style="spiky", fx=vestida(2), **kw)
    L["vo_g"] = ch.Look(shirt=0x9C36B5, pants=CORES[3], hair=0xE9ECEF, hair_style="bun", height=1.04, extras=("glasses",), fx=vestida(3), **kw)
    return L
