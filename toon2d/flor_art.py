"""Art for flor (who is taking the flower sweatpants?): the pants, the red card, the football pitch, uncle the pot plant.
The rooms, the wardrobe and the phone come from calca_art."""
import math

import skia

from . import calca_art as K
from . import character as ch
from . import scenes as S
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text, shade

CORES = (0xA9ABB2, 0x26272C)                                  # cinza preta
PETALA = (0xE6E7EB, 0xDCDDE2)                                 # the flowers
CORDAO = (0x84868F, 0x101116)
NOMES = ("CINZA", "PRETA")
HANG = (0, 0, 1, 1)                                           # colour on each hanger


# =========================================================================== the pants
def flor(c, x, y, r, cor, rot=0.0):
    """Six fat uneven petals round a star-shaped gap, like the print on the cloth."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    for k in range(6):
        c.save()
        c.rotate(60 * k)
        g = r * (1.0, 0.9, 1.04, 0.94, 1.0, 0.88)[k]
        p = skia.Path()
        p.moveTo(0, -0.17 * g)
        p.cubicTo(-0.18 * g, -0.42 * g, -0.56 * g, -0.72 * g, -0.40 * g, -0.95 * g)
        p.cubicTo(-0.26 * g, -1.10 * g, -0.06 * g, -1.04 * g, 0.02 * g, -0.92 * g)
        p.cubicTo(0.12 * g, -1.08 * g, 0.40 * g, -1.04 * g, 0.42 * g, -0.82 * g)
        p.cubicTo(0.44 * g, -0.62 * g, 0.16 * g, -0.40 * g, 0, -0.17 * g)
        p.close()
        c.drawPath(p, fill(cor))
        c.restore()
    c.restore()


def _perna(sx):
    p = skia.Path()
    p.moveTo(0, -270)
    p.lineTo(sx * 142, -270)
    p.cubicTo(sx * 176, -130, sx * 236, -20, sx * 240, 110)
    p.cubicTo(sx * 242, 200, sx * 232, 270, sx * 226, 326)
    p.quadTo(sx * 130, 342, sx * 34, 328)
    p.cubicTo(sx * 30, 240, sx * 34, 160, sx * 22, 80)
    p.quadTo(sx * 14, 20, 0, -30)
    p.close()
    return p


def _curva(c, pts, cor, w):
    p = skia.Path()
    p.moveTo(*pts[0])
    p.cubicTo(*pts[1], *pts[2], *pts[3])
    c.drawPath(p, stroke(cor, w))


def _bolso(sx):
    p = skia.Path()
    p.moveTo(sx * 168, -150)
    p.quadTo(sx * 128, -190, sx * 116, -266)
    return p


def moletom(c, k, tenis=False, w=9.0):
    """Baggy flower sweatpants, waist at y -330, hem at y 330."""
    cor, pe = CORES[k], PETALA[k]
    dob = shade(cor, -0.2) if k == 0 else 0x0C0D10
    if tenis:
        for sx in (-1, 1):
            shape(c, rrect_path(sx * 128 - 76, 306, 152, 66, 26), 0xFFFFFF, w=w)
            c.drawLine(sx * 128 - 60, 350, sx * 128 + 60, 350, stroke(0xFF7A1A, 9))
    for sx in (-1, 1):
        p = _perna(sx)
        shape(c, p, cor, w=w, k=0.10)
        c.save()
        c.clipPath(p, doAntiAlias=True)
        _curva(c, [(sx * 20, 6), (sx * 70, 30), (sx * 130, 10), (sx * 190, -24)], dob, 7)          # soft folds
        _curva(c, [(sx * 226, 90), (sx * 170, 120), (sx * 110, 110), (sx * 66, 80)], dob, 6)
        _curva(c, [(sx * 30, 304), (sx * 100, 314), (sx * 170, 312), (sx * 240, 302)], dob, 5)     # hem
        if sx < 0:
            flor(c, -128, 208, 88, pe, 8)
            flor(c, -76, 84, 38, pe, 20)
            flor(c, -208, 158, 34, pe, -14)
        else:
            flor(c, 178, -28, 74, pe, 14)
            flor(c, 82, -26, 32, pe, 0)
            flor(c, 118, -146, 24, pe, 30)
            c.save()                                                                              # the little handwriting
            c.translate(112, -96)
            c.rotate(-10)
            c.skew(-0.35, 0)
            text(c, "Smile", 0, 0, 38, pe)
            c.restore()
        c.restore()
        c.drawPath(p, stroke(INK, w))
        c.drawPath(_bolso(sx), stroke(dob, 10))
    c.drawLine(0, -262, 0, -34, stroke(dob, 6))
    shape(c, rrect_path(-150, -334, 300, 72, 22), cor, w=w, k=0.06)                               # elastic waist
    for j in range(1, 16):
        c.drawLine(-150 + 300 * j / 16, -322, -150 + 300 * j / 16, -276, stroke(dob, 4))
    for cl, ww in ((INK, 19), (CORDAO[k] if k == 0 else 0x4A4C55, 10)):                           # drawstring with a bow
        for sx in (-1, 1):
            _curva(c, [(0, -290), (sx * 70, -340), (sx * 74, -256), (0, -286)], cl, ww)
        _curva(c, [(0, -286), (50, -230), (-34, -190), (16, -110)], cl, ww)
        _curva(c, [(0, -286), (-46, -236), (-20, -200), (-40, -150)], cl, ww)


def _falta(c):
    p = stroke(0xF4C9D8, 14)
    p.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
    c.drawPath(poly_path([(-150, -330), (150, -330), (240, 90), (226, 328), (34, 328), (0, -30), (-34, 328), (-226, 328), (-240, 90)]), p)
    text(c, "?", 0, 60, 260, 0xF4C9D8, name=BOLD)


def _pendura(c, k, fora):
    c.scale(0.42, 0.62)
    (_falta(c) if fora else moletom(c, HANG[k], w=12))


@_prop
def calca(c, cor=0.0, tenis=0.0, some=0.0, ph=0.0, mao=0.0):
    """One big pair, floating; some 1 = its ghost with a question mark; mao 1 = a hand in the side pocket."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    if some > 0.5:
        c.saveLayerAlpha(None, 95)
        moletom(c, int(cor))
        c.restore()
        c.drawString("?", -118, 160, K._f(430), stroke(INK, 34))
        c.drawString("?", -118, 160, K._f(430), fill(0xFFFFFF))
        return
    moletom(c, int(cor), tenis > 0.5)
    if mao > 0.5:                                                        # clipped at the pocket's edge
        d = 12 * math.sin(ph * 5)
        a = _bolso(-1)
        a.lineTo(-116, -1100)
        a.lineTo(-900, -1100)
        a.lineTo(-900, -150)
        a.close()
        c.save()
        c.clipPath(a, doAntiAlias=True)
        for cl, w in ((INK, 74), (0xB97A50, 58)):
            c.drawLine(-360, -620, -128 + d * 0.3, -180 + d, stroke(cl, w))
        c.restore()
        c.drawPath(_bolso(-1), stroke(INK, 9))


@_prop
def armario(c, fora=0.0, conta=0.0):
    K.armario(c, 0, 0, 1.0, fora=fora, conta=conta, peca=_pendura, n=4)


@_prop
def celular(c, cor=0.0, n=1.0):
    K.celular(c, 0, 0, 1.0, cor=cor, n=n, peca=lambda c, cor: moletom(c, CORES.index(cor)), cores=CORES)


# =========================================================================== clues and disguises
def _cartao(c):
    shape(c, rrect_path(-170, -240, 340, 480, 30), 0xE03131, w=12, k=0.08)
    c.drawLine(-110, -170, -110, 90, stroke(0xFF8787, 18))


@_prop
def cartao(c, ph=0.0):
    c.rotate(8 + 6 * math.sin(ph * 6))
    _cartao(c)


def cartao_mao(c, x, y):
    c.save()
    c.translate(x, y - 80)
    c.scale(0.36, 0.36)
    _cartao(c)
    c.restore()


def cabide(c, x, y):
    """The hanger he hangs from, hook up at the wardrobe's rail."""
    p = skia.Path()
    p.moveTo(x + 26, y - 176)
    p.cubicTo(x + 26, y - 222, x - 26, y - 222, x - 22, y - 180)
    p.moveTo(x + 26, y - 176)
    p.lineTo(x, y - 150)
    p.lineTo(x, y - 100)
    for w, cl in ((24, INK), (12, 0xD9893B)):
        c.drawPath(p, stroke(cl, w))


def planta(c, x, y):
    """The bush worn over the whole head."""
    for k in range(9):
        a = math.radians(-112 + 28 * k)
        q = skia.Path()
        bx, by = x + 40 * math.sin(a), y + 40 - 30 * math.cos(a)
        tx, ty = x + 205 * math.sin(a), y + 30 - 215 * math.cos(a)
        nx, ny = 58 * math.cos(a), 58 * math.sin(a)
        mx, my = (bx + tx) / 2, (by + ty) / 2
        q.moveTo(bx, by)
        q.quadTo(mx - nx, my - ny, tx, ty)
        q.quadTo(mx + nx, my + ny, bx, by)
        shape(c, q, (0x2F9E44, 0x40C057)[k % 2], w=7)
        c.drawLine(bx, by, bx + 0.8 * (tx - bx), by + 0.8 * (ty - by), stroke(0x237032, 5))
    shape(c, ellipse_path(x, y + 24, 122, 118), 0x37B24D, w=7, k=0.12)
    for dx, dy, r, cl in ((-52, -28, 36, 0xFF8FC7), (48, 6, 40, 0xFFD43B), (-26, 74, 32, 0xFFFFFF)):
        flor(c, x + dx, y + dy, r + 8, INK)
        flor(c, x + dx, y + dy, r, cl)
        circle(c, x + dx, y + dy, 9, 0xE8590C, w=0)


@_prop
def vaso(c):
    """The pot he stands in, in front of his feet."""
    shape(c, poly_path([(-104, -72), (104, -72), (80, 30), (-80, 30)], smooth=False), 0xD9622B, w=8, k=0.12)
    shape(c, rrect_path(-122, -92, 244, 36, 10), 0xE8763C, w=8)


@_prop
def trave(c, rede=0.0):
    """Goal seen from the front, feet at y 0; rede 0..1 bulges the net."""
    b = 46 * rede
    for k in range(-6, 7):
        c.drawLine(k * 56, -470, k * 56 + b * math.sin(k), 0, stroke(0xFFFFFF, 5, 190))
    for k in range(9):
        c.drawLine(-350, -470 + 56 * k, 350, -470 + 56 * k + b * 0.4 * math.sin(k * 2), stroke(0xFFFFFF, 5, 190))
    p = skia.Path()
    p.moveTo(-360, 0)
    p.lineTo(-360, -480)
    p.lineTo(360, -480)
    p.lineTo(360, 0)
    c.drawPath(p, stroke(INK, 38))
    c.drawPath(p, stroke(0xFFFFFF, 23))


# =========================================================================== places
def _campinho(c):
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0x4DABF7, 0xD0EBFF)
    circle(c, 860, 320, 90, 0xFFE066, w=8)
    for x, w, h, cl in ((-460, 280, 420, 0xF783AC), (-160, 250, 540, 0xFFD43B), (110, 270, 400, 0x9775FA), (400, 260, 560, 0xFF922B), (680, 270, 430, 0x63E6BE), (970, 300, 540, 0xF783AC)):
        shape(c, rrect_path(x, S.FLOOR - 40 - h, w, h + 10, 4), cl, w=8)
        for i in range(2):
            for j in range(h // 190):
                shape(c, rrect_path(x + w * 0.16 + i * w * 0.42, S.FLOOR - h + 10 + j * 170, w * 0.26, 84, 6), 0xE7F5FF, w=6)
    for x in range(-560, 1700, 60):                                      # wire fence
        c.drawLine(x, S.FLOOR - 250, x + 200, S.FLOOR - 40, stroke(0xFFFFFF, 4, 170))
        c.drawLine(x + 200, S.FLOOR - 250, x, S.FLOOR - 40, stroke(0xFFFFFF, 4, 170))
    c.drawLine(S.X0, S.FLOOR - 250, S.X1, S.FLOOR - 250, stroke(INK, 12))
    K._chao(c, 0x69DB7C, 0x2F9E44)
    c.drawLine(S.X0, S.FLOOR + 170, S.X1, S.FLOOR + 170, stroke(0xFFFFFF, 14, 200))
    c.drawPath(ellipse_path(540, S.FLOOR + 170, 330, 80), stroke(0xFFFFFF, 14, 200))


def _sala_flor(c):
    K._sala(c)
    K._quadro(c, 620, 560, lambda c, k: moletom(c, (0, 1, 0)[k], w=16))


S.SCENES.update(flor_sala=_sala_flor, flor_campo=_campinho)


# =========================================================================== the family
def vestida(k):
    """Costume hook: wears a pair of the flower sweatpants."""
    cor, pe = CORES[k], PETALA[k]

    def body(c, look, p, dims, top, hip):
        tw = dims[1] / 2
        for sx, key in ((-1, "legL"), (1, "legR")):
            a = math.radians(p[key])
            hx = sx * 36 + sx * math.sin(a) * ch.LEG_L
            hy = hip + math.cos(a) * ch.LEG_L - 18
            my = hip + (hy - hip) * 0.6
            q = skia.Path()
            q.moveTo(0, hip - 16)
            q.lineTo(sx * (tw + 3), hip - 16)
            q.cubicTo(sx * (tw + 12), hip + 30, hx + sx * 54, my - 10, hx + sx * 54, hy)
            q.lineTo(hx - sx * 42, hy)
            q.quadTo(hx - sx * 40, my, 0, hip + 46)
            q.close()
            shape(c, q, cor, w=7, k=0.10)
            c.save()
            c.clipPath(q, doAntiAlias=True)
            if sx < 0:
                flor(c, hx - 8, hy - 32, 30, pe, 8)
                flor(c, hx + 12, hy - 76, 13, pe)
            else:
                flor(c, sx * (tw - 6), hip + 44, 24, pe, 14)
                flor(c, sx * (tw - 40), hip + 34, 11, pe)
            c.restore()
            c.drawPath(q, stroke(INK, 7))
        shape(c, rrect_path(-tw - 6, hip - 30, 2 * tw + 12, 32, 12), cor, w=7, k=0.06)
        for sx in (-1, 1):
            c.drawLine(0, hip - 12, sx * 13, hip + 30, stroke(INK, 11))
            c.drawLine(0, hip - 12, sx * 13, hip + 30, stroke(0xFFFFFF, 5))
    return dict(body=body)


def looks(L):
    kw = dict(shoes=0xFFFFFF, eyes=0x3A2414)
    L["tia_f"] = ch.Look(skin="brown", shirt=0xF76707, pants=CORES[0], hair=0x1E1512, hair_style="pony", height=1.12, fx=vestida(0), **kw)
    L["mae_f"] = ch.Look(skin="brown", shirt=0xE64980, pants=CORES[1], hair=0x3B2116, hair_style="bun", height=1.12, fx=vestida(1), **kw)
    L["viz_f"] = ch.Look(skin="light", shirt=0x1C7ED6, pants=CORES[0], hair=0xC2571A, hair_style="short", height=1.14, fx=vestida(0), **kw)
    L["tio_f"] = ch.Look(skin="brown", shirt=0x8CE99A, pants=CORES[1], hair=0x1E1512, hair_style="short", height=1.16, extras=("mustache",), fx=vestida(1), **kw)
    L["nico_f0"] = ch.Look(skin="brown", shirt=0xF8F9FA, pants=CORES[0], hair=0x1E1512, hair_style="spiky", fx=vestida(0), **kw)
    L["nico_f1"] = ch.Look(skin="brown", shirt=0xF8F9FA, pants=CORES[1], hair=0x1E1512, hair_style="spiky", fx=vestida(1), **kw)
    return L
