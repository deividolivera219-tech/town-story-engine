"""Art for casaco (who is taking the zip hoodies?): the hoodie, the microphone, the rap video, the neighbour as a coat rack.
The rooms, the wardrobe and the phone come from calca_art, the garage from polo_art."""
import math

import skia

from . import calca_art as K
from . import character as ch
from . import polo_art as P
from . import scenes as S
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text

CORES = (0x27336B, 0xF1B3BF, 0x641C36, 0x222329, 0xA4A8B1)              # azul rosa vinho preto cinza
DOBRA = (0x161D45, 0xD48E9D, 0x3F0F21, 0x0B0C0F, 0x7F838D)
NOMES = ("AZUL", "ROSA", "VINHO", "PRETO", "CINZA")
HANG = (3, 4, 1, 2, 0)                                                  # colour on each hanger
METAL = 0xC9CED8


# =========================================================================== the hoodie
TRACOS = dict(E=[[(32, -44), (-24, -44), (-24, 44), (32, 44)], [(-24, 0), (18, 0)]],
              M=[[(-46, 46), (-36, -40), (0, 20), (36, -40), (46, 46)]],
              N=[[(-28, 44), (-28, -42), (28, 42), (28, -44)]], V=[[(-32, -42), (0, 42), (32, -42)]])


def _letra(c, s, x, y, tam, rot, sx=1.0):
    """One fat puffy letter of the print."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sx * tam / 100, tam / 100)
    p = skia.Path()
    for t in TRACOS.get(s, ()):
        p.addPath(poly_path(t, close=False, smooth=False))
    if s == "O":
        p = ellipse_path(0, 0, 36, 42)
    for cl, d in ((0xC3C8D2, 5), (0xFFFFFF, 0)):
        c.save()
        c.translate(d, d)
        c.drawPath(p, stroke(cl, 33))
        c.restore()
    c.restore()


def estampa(c):
    """The big white letters: up the left side and a small bunch on the other shoulder."""
    _letra(c, "M", -124, 216, 118, 82, 1.1)
    _letra(c, "O", -98, 86, 116, 78, 1.1)
    _letra(c, "E", -126, -48, 116, 200, 1.1)
    _letra(c, "N", 112, -128, 54, -10, 1.1)
    _letra(c, "O", 128, -58, 50, 16, 1.25)
    _letra(c, "V", 180, -132, 56, 26, 1.1)


def _capuz(a, y1, topo, b, y0):
    p = skia.Path()
    p.moveTo(-b, y0)
    p.lineTo(-a, y1)
    p.cubicTo(-a, topo + 10, -a * 0.55, topo, 0, topo)
    p.cubicTo(a * 0.55, topo, a, topo + 10, a, y1)
    p.lineTo(b, y0)
    p.close()
    return p


def casaco(c, k, ab=1.0, w=9.0):
    """Zip hoodie, top of the hood at y -418, hem at y 340; ab 0 zipped up .. 1 open at the neck."""
    cor, dob = CORES[k], DOBRA[k]
    for sx in (-1, 1):                                                   # sleeves
        m = skia.Path()
        m.moveTo(sx * 120, -262)
        m.cubicTo(sx * 220, -250, sx * 272, -170, sx * 296, -70)
        m.cubicTo(sx * 330, 40, sx * 362, 120, sx * 346, 204)
        m.lineTo(sx * 232, 224)
        m.cubicTo(sx * 214, 120, sx * 196, 40, sx * 180, -40)
        m.close()
        shape(c, m, cor, w=w, k=0.12)
        for y in (20, 92, 156):
            q = skia.Path()
            q.moveTo(sx * (322 + y * 0.16), y)
            q.quadTo(sx * 274, y + 40, sx * 226, y + 14)
            c.drawPath(q, stroke(dob, 6))
        shape(c, poly_path([(sx * 342, 200), (sx * 234, 220), (sx * 240, 284), (sx * 334, 268)], smooth=False), cor, w=w)
        for j in range(1, 6):
            c.drawLine(sx * (234 + 18 * j), 214 - 3 * j, sx * (240 + 16 * j), 276 - 3 * j, stroke(dob, 4))
    t = skia.Path()
    t.moveTo(-130, -262)
    t.cubicTo(-190, -240, -206, -190, -204, -90)
    t.cubicTo(-200, 60, -214, 180, -208, 292)
    t.lineTo(208, 292)
    t.cubicTo(214, 180, 200, 60, 204, -90)
    t.cubicTo(206, -190, 190, -240, 130, -262)
    t.close()
    shape(c, t, cor, w=w, k=0.12)
    c.save()
    c.clipPath(t, doAntiAlias=True)
    estampa(c)
    for sx in (-1, 1):                                                   # pocket edge
        c.drawLine(sx * 66, 136, sx * 120, 262, stroke(dob, 7))
    c.restore()
    c.drawPath(t, stroke(INK, w))
    shape(c, rrect_path(-196, 284, 392, 56, 14), cor, w=w, k=0.05)       # ribbed hem
    for j in range(1, 22):
        c.drawLine(-196 + 392 * j / 22, 294, -196 + 392 * j / 22, 330, stroke(dob, 4))
    y0 = -236 + 130 * ab
    shape(c, _capuz(152, -236, -416, 40, y0 + 6), cor, w=w, k=0.12)
    shape(c, _capuz(92, -262, -380, 2, y0), dob, w=w, k=0.05)
    c.drawLine(0, y0, 0, 336, stroke(INK, 20))
    pt = stroke(METAL, 10)
    pt.setPathEffect(skia.DashPathEffect.Make([7, 4], 0))
    c.drawLine(0, y0, 0, 334, pt)
    shape(c, rrect_path(-13, y0 - 8, 26, 26, 6), METAL, w=5)
    shape(c, rrect_path(-9, y0 + 16, 18, 48, 7), METAL, w=5)


def _falta(c):
    p = stroke(0xF4C9D8, 14)
    p.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
    c.drawPath(poly_path([(0, -410), (-130, -350), (-150, -250), (-290, -100), (-350, 270), (-230, 285), (-204, 40), (-206, 335),
                          (206, 335), (204, 40), (230, 285), (350, 270), (290, -100), (150, -250), (130, -350), (0, -410)], smooth=False), p)
    text(c, "?", 0, 120, 330, 0xF4C9D8, name=BOLD)


def _pendura(c, k, fora):
    c.scale(0.235, 0.5)
    (_falta(c) if fora else casaco(c, HANG[k], w=14))


@_prop
def blusao(c, cor=0.0, ab=1.0, some=0.0, ph=0.0, mao=0.0):
    """One big hoodie, floating; some 1 = its ghost with a question mark; mao 1 = a hand on the zip (ab)."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    if some > 0.5:
        c.saveLayerAlpha(None, 95)
        casaco(c, int(cor))
        c.restore()
        c.drawString("?", -118, 160, K._f(430), stroke(INK, 34))
        c.drawString("?", -118, 160, K._f(430), fill(0xFFFFFF))
        return
    casaco(c, int(cor), ab)
    if mao > 0.5:
        P._braco(c, 620, 330, 50, -180 + 130 * ab)


@_prop
def armario(c, fora=0.0, conta=0.0):
    K.armario(c, 0, 0, 1.0, fora=fora, conta=conta, peca=_pendura, n=5)


@_prop
def celular(c, cor=0.0, n=1.0):
    K.celular(c, 0, 0, 1.0, cor=cor, n=n, peca=lambda c, cor: (c.translate(0, 20), c.scale(0.84, 0.84), casaco(c, CORES.index(cor))), cores=CORES)


# =========================================================================== clues and disguises
def _mic(c):
    """Microphone, head at the top, about 300 tall."""
    shape(c, poly_path([(-34, -60), (34, -60), (22, 170), (-22, 170)], smooth=False), 0x2B2D36, w=10, k=0.15)
    circle(c, 0, -104, 66, 0xADB5BD, w=10, k=0.25)
    for d in (-32, 0, 32):
        c.drawLine(d, -160, d, -48, stroke(0x6C757D, 6))
        c.drawLine(-58, -104 + d, 58, -104 + d, stroke(0x6C757D, 6))
    shape(c, rrect_path(-46, -66, 92, 24, 10), 0xFFD43B, w=8)


@_prop
def mic(c, ph=0.0, rot=0.0):
    c.rotate(rot + 8 * math.sin(ph * 5))
    _mic(c)


def mic_mao(c, x, y):
    c.save()
    c.translate(x, y - 14)
    c.scale(0.42, 0.42)
    _mic(c)
    c.restore()


@_prop
def corda(c, dx=200.0, dy=0.0):
    """Rope from the foot at the origin to (dx, dy)."""
    p = skia.Path()
    p.moveTo(0, 0)
    p.quadTo(dx / 2, max(0, dy) + 46, dx, dy)
    c.drawPath(p, stroke(INK, 20))
    c.drawPath(p, stroke(0xE8C07A, 11))


def cabideiro(c, x, y):
    """The top of the coat rack, worn over the whole head: a board with hooks, a hat and a scarf."""
    for sx in (-1, 1):
        q = skia.Path()
        q.moveTo(x + sx * 110, y - 46)
        q.cubicTo(x + sx * 190, y - 30, x + sx * 200, y - 70, x + sx * 186, y - 112)
        c.drawPath(q, stroke(INK, 28))
        c.drawPath(q, stroke(0x8A5A33, 15))
        circle(c, x + sx * 186, y - 116, 17, 0xFFD43B, w=6)
    shape(c, rrect_path(x - 124, y - 128, 248, 240, 30), 0xA9713F, w=8, k=0.12)
    for dx in (-62, 0, 62):
        c.drawLine(x + dx, y - 108, x + dx, y + 92, stroke(0x8A5A33, 6))
    shape(c, rrect_path(x - 148, y - 148, 296, 30, 14), 0x1F2A44, w=7)                         # hat on top
    shape(c, poly_path([(x - 92, y - 146), (x - 80, y - 232), (x + 80, y - 232), (x + 92, y - 146)], smooth=False), 0x1F2A44, w=7, k=0.1)
    shape(c, rrect_path(x - 90, y - 176, 180, 26, 4), 0xE03131, w=5)
    shape(c, poly_path([(x + 152, y - 60), (x + 206, y - 60), (x + 210, y + 104), (x + 156, y + 104)], smooth=False), 0x20C997, w=6)
    for d in (0, 44, 88):
        c.drawLine(x + 156, y - 26 + d, x + 206, y - 26 + d, stroke(0xFFFFFF, 11))


@_prop
def base(c):
    """The rack's wooden foot, in front of his shoes."""
    shape(c, rrect_path(-128, -40, 256, 44, 18), 0x8A5A33, w=8, k=0.1)
    shape(c, rrect_path(-84, -66, 168, 34, 12), 0xA9713F, w=8)


def gravata(c):
    """The cat's collar and tie (roupa hook)."""
    shape(c, poly_path([(112, -168), (146, -168), (158, -86), (130, -60), (102, -86)], smooth=False), 0xE03131, w=6)
    for sx in (-1, 1):
        shape(c, poly_path([(128, -176), (128 + sx * 56, -190), (128 + sx * 44, -146)], smooth=False), 0xFFFFFF, w=6)


# =========================================================================== places
def _caixa(c, x, y, s=1.0):
    shape(c, rrect_path(x - 105 * s, y - 400 * s, 210 * s, 400 * s, 14), 0x212529, w=9, k=0.15)
    for cy, r in ((-285, 56), (-120, 84)):
        circle(c, x, y + cy * s, r * s, 0x495057, w=8)
        circle(c, x, y + cy * s, r * 0.45 * s, 0xFF6B9D, w=6)


def _clipe(c):
    P._garagem(c)
    shape(c, rrect_path(150, 480, 290, 300, 12), 0x5F3DC4, w=9)
    text(c, "RAP", 295, 620, 112, 0xFFD43B, name=BOLD)
    text(c, "DO PRIMO", 295, 710, 46, 0xFFFFFF, name=BOLD)
    for x, cl in ((60, 0xFF6B9D), (540, 0xFFD43B), (1020, 0x4DABF7)):     # coloured beams
        c.drawPath(poly_path([(x - 30, -300), (x + 30, -300), (x + 300, S.FLOOR), (x - 300, S.FLOOR)], smooth=False), fill(cl, 42))
    for x in (20, 1060):
        _caixa(c, x, S.FLOOR + 10, 1.15)


def _sala_casaco(c):
    K._sala(c)
    K._quadro(c, 620, 560, lambda c, k: (c.scale(0.66, 0.84), casaco(c, (0, 1, 3)[k], w=16)))


S.SCENES.update(casaco_sala=_sala_casaco, casaco_clipe=_clipe)


# =========================================================================== the family
def vestida(k):
    """Costume hooks: wears the hoodie, hood down, over a white T-shirt."""
    cor, dob = CORES[k], DOBRA[k]

    def back(c, look, p, dims, top, hip):
        shape(c, ellipse_path(0, top - 4, dims[0] * 0.66, 62), cor, w=7, k=0.1)

    def body(c, look, p, dims, top, hip):
        a, b = dims[0] / 2, dims[1] / 2
        c.save()
        c.clipPath(ch._torso_path(dims[0], dims[1], top, hip + 8), doAntiAlias=True)
        c.translate(0, top + 92)
        c.scale(0.37, 0.37)
        estampa(c)
        c.restore()
        c.drawPath(ch._torso_path(dims[0], dims[1], top, hip + 8), stroke(INK, 6))
        y = top + 62
        shape(c, poly_path([(-40, top - 4), (40, top - 4), (0, y)], smooth=False), 0xFFFFFF, w=5)
        for sx in (-1, 1):
            shape(c, poly_path([(sx * 34, top - 8), (sx * 70, top - 2), (sx * 54, top + 34), (0, y + 8), (sx * 6, y - 8)], smooth=False), cor, w=5)
        c.drawLine(0, y, 0, hip + 4, stroke(INK, 9))
        c.drawLine(0, y, 0, hip + 4, stroke(METAL, 4))
        shape(c, rrect_path(-5, y, 10, 24, 4), METAL, w=3)
        shape(c, rrect_path(-b - 5, hip - 16, 2 * b + 10, 28, 9), cor, w=6)
        for j in range(1, 12):
            c.drawLine(-b + 2 * b * j / 12, hip - 10, -b + 2 * b * j / 12, hip + 6, stroke(dob, 3))

    def cuff(c, arm, w):
        m = skia.PathMeasure(arm, False)
        seg = skia.Path()
        n = m.getLength()
        m.getSegment(n * 0.78, n * 0.94, seg, True)
        for ww, cl in ((w + 16, INK), (w + 4, dob)):
            pt = stroke(cl, ww)
            pt.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawPath(seg, pt)
    return dict(back=back, body=body, cuff=cuff)


def looks(L):
    def look(k, **kw):
        return ch.Look(shirt=CORES[k], shoes=0xFFFFFF, eyes=0x3A2414, fx=vestida(k), **kw)
    L["primo_m"] = look(3, skin="brown", pants=0x5C6370, hair=0xF2B441, hair_style="spiky", height=1.08)
    L["pai_m"] = look(4, skin="brown", pants=0x3A3F4B, hair=0x1E1512, hair_style="short", height=1.2, width=1.08, extras=("mustache",))
    L["vo_m"] = look(1, skin="brown", pants=0x3A3F4B, hair=0xE9ECEF, hair_style="bun", height=1.04, extras=("glasses",))
    L["viz_m"] = look(0, skin="light", pants=0x3A3F4B, hair=0xC2571A, hair_style="short", height=1.14)
    L["nico_m"] = look(2, skin="brown", pants=0x3B5BDB, hair=0x1E1512, hair_style="spiky")
    return L
