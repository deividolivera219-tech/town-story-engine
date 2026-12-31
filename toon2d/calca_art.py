"""Art for calca (who is taking the wide-leg pants?): the pants themselves, the wardrobe, the family and their rooms."""
import math

import skia

from . import scenes as S
from . import character as ch
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text, shade

CORES = (0x2A2D42, 0xB9BAC8, 0xCDB283, 0xEFEAE1, 0x7B4B2A, 0xF27DB9)     # preta cinza bege branca marrom rosa
NOMES = ("PRETA", "CINZA", "BEGE", "BRANCA", "MARROM", "ROSA")


# =========================================================================== the pants
def pants(c, cor, st=0.0, tenis=False, w=9.0):
    """The wide-leg sweatpants, waist at y -320, hem at y 320; st 0..1 stretches the elastic waist."""
    lin = shade(cor, -0.22 if cor != CORES[0] else 0.25)
    b = 142 + 62 * st
    if tenis:
        for sx in (-1, 1):
            shape(c, rrect_path(sx * 118 - 72, 300, 144, 66, 26), 0xFFFFFF, w=w)
            c.drawLine(sx * 118 - 58, 342, sx * 118 + 58, 342, stroke(0xFF7A1A, 9))
    body = poly_path([(-b + 6, -270), (b - 6, -270), (232, 320), (22, 320), (0, 10), (-22, 320), (-232, 320)])
    shape(c, body, cor, w=w, k=0.08)
    for sx in (-1, 1):
        c.drawLine(sx * 118, 20, sx * 140, 285, stroke(lin, 5))                       # crease
        c.drawLine(sx * 30, 296, sx * 222, 296, stroke(lin, 4))                       # hem stitch
        p = skia.Path()                                                              # front pocket
        p.moveTo(sx * (b - 18), -236)
        p.quadTo(sx * (b - 34), -140, sx * 52, -176)
        c.drawPath(p, stroke(lin, 7))
    c.drawLine(0, -262, 0, 6, stroke(lin, 5))
    shape(c, rrect_path(-b - 6, -322, 2 * b + 12, 66, 24), cor, w=w, k=0.06)          # elastic waist
    n = 15
    for k in range(1, n):
        x = -b + 2 * b * k / n
        c.drawLine(x, -308, x, -270, stroke(lin, 4))
    for sx in (-1, 1):                                                               # drawstring
        q = skia.Path()
        q.moveTo(0, -282)
        q.cubicTo(sx * 40, -250, sx * 34, -200, sx * 30, -150)
        c.drawPath(q, stroke(INK, 19))
        c.drawPath(q, stroke(0xFFFFFF, 10))
        shape(c, rrect_path(sx * 30 - 11, -162, 22, 38, 6), 0xFFFFFF, w=5)


def _missing(c):
    """The dashed gap where a pair used to hang."""
    p = stroke(0xF4C9D8, 14)
    p.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
    c.drawPath(poly_path([(-150, -310), (150, -310), (225, 310), (25, 310), (0, 20), (-25, 310), (-225, 310)]), p)
    text(c, "?", 0, 40, 260, 0xF4C9D8, name=BOLD)


@_prop
def calca(c, cor=1.0, st=0.0, tenis=0.0, some=0.0, ph=0.0, mao=0.0):
    """One big pair, floating; some 1 = only its ghost with a question mark; mao 1 = a hand in the front pocket."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    if some > 0.5:
        c.saveLayerAlpha(None, 95)
        pants(c, CORES[int(cor)])
        c.restore()
        c.drawString("?", -118, 160, _f(430), stroke(INK, 34))
        c.drawString("?", -118, 160, _f(430), fill(0xFFFFFF))
        return
    pants(c, CORES[int(cor)], st, tenis > 0.5)
    if mao > 0.5:                                                                    # clipped at the pocket's edge
        d = 14 * math.sin(ph * 5)
        a = skia.Path()
        a.moveTo(124, -236)
        a.quadTo(108, -140, 52, -176)
        a.lineTo(-100, -900)
        a.lineTo(700, -900)
        a.close()
        c.save()
        c.clipPath(a, doAntiAlias=True)
        for cl, w in ((INK, 74), (0xB97A50, 58)):
            c.drawLine(300, -620, 88 + d * 0.3, -170 + d, stroke(cl, w))
        c.restore()
        c.drawPath(_bolso(), stroke(INK, 9))
    if st > 0.02:                                                                    # hands pulling the waist
        for sx in (-1, 1):
            hx = sx * (162 + 62 * st)
            c.drawLine(hx, -288, sx * 760, -330, stroke(INK, 66))
            c.drawLine(hx, -288, sx * 760, -330, stroke(0xB97A50, 50))
            for k in range(3):
                shape(c, rrect_path(hx - 26, -322 + 23 * k, 52, 24, 11), 0xB97A50, w=5)


def _bolso():
    p = skia.Path()
    p.moveTo(124, -236)
    p.quadTo(108, -140, 52, -176)
    return p


def _f(size):
    from .gfx import font
    return font(size, BOLD)


def _pendura(c, k, fora):
    c.scale(0.315, 0.62)
    (_missing(c) if fora else pants(c, CORES[k], w=15))


@_prop
def armario(c, fora=0.0, conta=0.0, peca=_pendura, n=6):
    """The open wardrobe. fora = bit mask of missing pieces; conta n = the first n wear a number;
    peca(c, k, missing) draws what hangs on hanger k of n."""
    shape(c, rrect_path(-500, -1180, 1000, 1180, 26), 0x2F9E8F, w=11, k=0.12)
    shape(c, rrect_path(-452, -1132, 904, 1086, 10), 0x143F4A, w=9, k=0.1)
    c.drawLine(-440, -1070, 440, -1070, stroke(INK, 26))
    c.drawLine(-440, -1070, 440, -1070, stroke(0xDDE3EA, 14))
    for k in range(n):
        x = (2 * k - n + 1) * 447 / n
        h = skia.Path()
        h.moveTo(x, -1072)
        h.lineTo(x, -1040)
        h.lineTo(x - 52, -1006)
        h.lineTo(x + 52, -1006)
        h.lineTo(x, -1040)
        c.drawPath(h, stroke(0xD9893B, 9))
        c.save()
        c.translate(x, -795)
        peca(c, k, int(fora) >> k & 1)
        c.restore()
        if k < conta:
            circle(c, x, -540, 34, 0xFFD43B, w=6)
            text(c, str(k + 1), x, -524, 46, INK, name=BOLD)
    c.drawLine(-448, -470, 448, -470, stroke(INK, 30))
    c.drawLine(-448, -470, 448, -470, stroke(0x2F9E8F, 17))
    for k, cl in enumerate((0xFF922B, 0x748FFC, 0xFFD43B)):
        shape(c, rrect_path(-410 + 290 * k, -400, 240, 160, 14), cl, w=8)
        shape(c, rrect_path(-330 + 290 * k, -360, 80, 38, 8), 0xFFFFFF, w=5)
    c.drawLine(-448, -225, 448, -225, stroke(INK, 26))
    c.drawLine(-448, -225, 448, -225, stroke(0x2F9E8F, 14))
    for k, cl in enumerate((0xE03131, 0xFFFFFF, 0x4DABF7, 0x51CF66)):
        x = -400 + 215 * k
        shape(c, poly_path([(x, -80), (x, -150), (x + 60, -150), (x + 140, -105), (x + 145, -80)], smooth=False), cl, w=6)
        shape(c, rrect_path(x - 6, -86, 158, 24, 10), 0xFFFFFF, w=5)
    for sx in (-1, 1):
        shape(c, poly_path([(sx * 500, -1180), (sx * 640, -1215), (sx * 640, 30), (sx * 500, 0)], smooth=False), 0x38AFA0, w=10)
        circle(c, sx * 528, -600, 17, 0xFFD43B, w=5)


@_prop
def folhinha(c, dia=0.0):
    """Wall calendar page: SEGUNDA, TERCA, QUARTA, QUINTA."""
    d = int(dia)
    c.rotate((-4, 3, -2, 4)[d])
    shape(c, rrect_path(-400, -260, 800, 520, 30), 0xFFFDF5, w=11, k=0.03)
    shape(c, rrect_path(-400, -260, 800, 150, 30), (0xE8590C, 0x7048E8, 0x0CA678, 0xD6336C)[d], w=11)
    for sx in (-1, 1):
        shape(c, rrect_path(sx * 200 - 16, -320, 32, 110, 14), 0xCED4DA, w=7)
    text(c, ("SEGUNDA", "TERÇA", "QUARTA", "QUINTA")[d], 0, 130, 138, INK, name=BOLD)


# =========================================================================== clues
@_prop
def farinha(c, k=1.0, peg=0.0):
    """Flour on the corridor floor (k = how far it reaches), with slipper prints."""
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-1000, -20, -1000 + 2000 * k, 1000))
    shape(c, poly_path([(-1000, 1000), (-290, 0), (290, 0), (1000, 1000)], smooth=False), 0xFFFFFF, w=0, k=0.03)
    for i in range(26):
        a = i * 2.4
        y = 20 + (i * 53) % 700
        c.drawCircle((1 if i % 2 else -1) * (285 + 0.71 * y), y, 16 + 8 * math.sin(a), fill(0xFFFFFF))
    c.restore()
    for i in range(int(peg)):
        c.save()
        c.translate(-60 + 120 * (i % 2), 330 - 72 * i)
        c.scale(0.42 - 0.04 * i, 0.30 - 0.03 * i)
        _sola(c, 0xC9A27A)
        c.restore()


def _sola(c, col_):
    p = skia.Path()
    p.addPath(ellipse_path(0, -90, 92, 120))
    p.addPath(ellipse_path(0, 95, 76, 105))
    p.addRect(skia.Rect.MakeLTRB(-70, -80, 70, 100))
    c.drawPath(p, fill(col_))
    for k in range(7):
        c.drawLine(-52, -150 + 48 * k, 52, -150 + 48 * k, stroke(shade(col_, -0.2), 11))


@_prop
def pegada(c, ph=0.0):
    """One slipper print seen through the magnifying glass."""
    c.save()
    c.scale(0.75, 0.75)
    _sola(c, 0xC9A27A)
    c.restore()
    x, y = 60 * math.sin(ph * 2), 30 * math.cos(ph * 2)
    c.drawLine(x + 150, y + 170, x + 330, y + 380, stroke(INK, 66))
    c.drawLine(x + 150, y + 170, x + 330, y + 380, stroke(0x7048E8, 46))
    c.drawCircle(x, y, 225, fill(0xBFE6F5, 80))
    c.drawCircle(x, y, 225, stroke(INK, 46))
    c.drawCircle(x, y, 225, stroke(0xFFD43B, 28))


@_prop
def chinelo(c, ph=0.0):
    c.rotate(7 * math.sin(ph * 5))
    s = skia.Path()
    s.addPath(ellipse_path(0, -115, 118, 165))
    s.addPath(ellipse_path(0, 130, 98, 145))
    s.addRect(skia.Rect.MakeLTRB(-92, -90, 92, 120))
    s = skia.Simplify(s) or s
    shape(c, s, 0xFF6B9D, w=11)
    for sx in (-1, 1):
        v = skia.Path()
        v.moveTo(0, -185)
        v.quadTo(sx * 96, -110, sx * 100, 40)
        c.drawPath(v, stroke(INK, 46))
        c.drawPath(v, stroke(0xFFFFFF, 30))


def saco_farinha(c, x, y):
    c.save()
    c.translate(x, y - 20)
    c.rotate(35)
    shape(c, rrect_path(-62, -110, 124, 170, 12), 0xFFFDF5, w=6)
    shape(c, rrect_path(-62, -60, 124, 56, 2), 0xE8590C, w=5)
    text(c, "FARINHA", 0, -22, 25, 0xFFFFFF, name=BOLD)
    c.restore()
    for k in range(7):
        c.drawCircle(x + 75 + 14 * (k % 3), y - 40 + 34 * k, 12 - k, fill(0xFFFFFF))


def lupa(c, x, y):
    c.drawLine(x, y + 10, x + 8, y - 60, stroke(INK, 26))
    c.drawLine(x, y + 10, x + 8, y - 60, stroke(0x7048E8, 14))
    c.drawCircle(x + 14, y - 112, 52, fill(0xBFE6F5, 120))
    c.drawCircle(x + 14, y - 112, 52, stroke(INK, 20))
    c.drawCircle(x + 14, y - 112, 52, stroke(0xFFD43B, 11))


def gorro(c, x, y):
    """Detective hat, purple."""
    shape(c, poly_path([(x - 104, y - 48), (x - 88, y - 142), (x, y - 172), (x + 88, y - 142), (x + 104, y - 48)], smooth=True), 0x7048E8, w=7)
    shape(c, rrect_path(x - 128, y - 84, 256, 42, 20), 0x5F3DC4, w=7)
    circle(c, x, y - 152, 17, 0xFFD43B, w=5)


# =========================================================================== the living room
@_prop
def cortina(c, pes=1.0, ab=0.0, ph=0.0, treme=0.0):
    """The long curtain; pes 1 = the hem of the pink pants and two shoes show below. ab 0..1 opens it."""
    if treme:
        c.translate(9 * math.sin(ph * 70) * treme, 0)
    if pes > 0.5 and ab < 0.5:
        for sx in (-1, 1):
            shape(c, rrect_path(sx * 62 - 44, -26, 88, 32, 14), 0xFFFFFF, w=6)
            shape(c, poly_path([(sx * 62 - 56, -120), (sx * 62 + 56, -120), (sx * 62 + 60, -20), (sx * 62 - 60, -20)], smooth=False), CORES[5], w=6)
    w = 340 * (1 - 0.72 * ab)
    x0 = -170
    p = skia.Path()
    p.moveTo(x0, -900)
    p.lineTo(x0 + w, -900)
    p.lineTo(x0 + w + 8 * math.sin(ph * 2), -78)
    n = 6
    for k in range(n):
        xa = x0 + w - w * (k + 0.5) / n
        p.quadTo(xa, -52, x0 + w - w * (k + 1) / n, -78)
    p.close()
    shape(c, p, 0xE8590C, w=9, k=0.12)
    for k in range(1, 6):
        c.drawLine(x0 + w * k / 6, -880, x0 + w * k / 6 + 5 * math.sin(ph * 2 + k), -100, stroke(0xC2410C, 7))
    c.drawLine(-215, -905, 215, -905, stroke(INK, 32))
    c.drawLine(-215, -905, 215, -905, stroke(0xFFD43B, 18))
    for sx in (-1, 1):
        circle(c, sx * 222, -905, 21, 0xFFD43B, w=6)


@_prop
def globo(c, ph=0.0):
    """Disco ball with coloured beams."""
    for k, cl in enumerate((0xFF6B9D, 0x4DABF7, 0xFFD43B, 0x69DB7C, 0xDA77F2)):
        a = math.radians(-58 + 29 * k + 11 * math.sin(ph * 2.2 + k))
        q = [(0, 0)] + [(1500 * math.sin(a + d), 1500 * math.cos(a + d)) for d in (-0.09, 0.09)]
        c.drawPath(poly_path(q), fill(cl, 70))
    c.drawLine(0, -900, 0, -80, stroke(INK, 8))
    circle(c, 0, 0, 92, 0xDEE2F0, w=8, k=0.25)
    c.save()
    c.clipPath(ellipse_path(0, 0, 90, 90), doAntiAlias=True)
    for i in range(-4, 5):
        for j in range(-4, 5):
            if (i * 3 + j * 5 + int(ph * 7)) % 4 == 0:
                c.drawRect(skia.Rect.MakeXYWH(i * 22 - 10, j * 22 - 10, 19, 19), fill(0xFFFFFF, 230))
            else:
                c.drawRect(skia.Rect.MakeXYWH(i * 22 - 10, j * 22 - 10, 19, 19), stroke(0xADB5D6, 2))
    c.restore()


@_prop
def tamanhos(c, n=4.0):
    for k in range(int(n)):
        x = -315 + 210 * k
        shape(c, rrect_path(x - 90, -90, 180, 180, 36), (0xFF6B9D, 0xFF922B, 0x20C997, 0x7048E8)[k], w=10)
        text(c, ("P", "M", "G", "GG")[k], x, 38, 108, 0xFFFFFF, name=BOLD)


@_prop
def celular(c, cor=0.0, n=1.0, peca=pants, cores=CORES):
    """The shop screen on a phone; peca(c, colour) draws the product."""
    shape(c, rrect_path(-330, -620, 660, 1240, 66), 0x1B1A22, w=10)
    shape(c, rrect_path(-292, -582, 584, 1164, 40), 0xFFFFFF, w=0, k=0)
    shape(c, rrect_path(-292, -582, 584, 130, 30), 0xFF6A00, w=0, k=0.05)
    text(c, "CARRINHO LARANJA", 0, -500, 47, 0xFFFFFF, name=BOLD)
    c.save()
    c.translate(0, -110)
    c.scale(0.86, 0.86)
    peca(c, cores[int(cor)])
    c.restore()
    for k, cl in enumerate(cores):
        x = 40 * (2 * k - len(cores) + 1)
        if k == int(cor):
            c.drawCircle(x, 238, 38, stroke(0xFF6A00, 9))
        circle(c, x, 238, 27, cl, w=5)
    text(c, "- %d +" % int(n), 0, 372, 66, INK, name=BOLD)
    shape(c, rrect_path(-230, 418, 460, 116, 56), 0xFF6A00, w=8)
    text(c, "COMPRAR", 0, 498, 62, 0xFFFFFF, name=BOLD)


@_prop
def comentario(c, k=0.0):
    """Comment box: every colour of the pants as a choice."""
    shape(c, rrect_path(-430, -210, 860, 420, 44), 0x1B1A22, w=9, k=0.05)
    text(c, "QUAL COR VOCÊ ESCONDIA?", 0, -118, 52, 0xFFFFFF, name=BOLD)
    for j in range(6):
        on = int(k) == j
        c.save()
        c.translate(-345 + 138 * j, 52)
        c.scale(0.27 * (1.22 if on else 1), 0.27 * (1.22 if on else 1))
        if on:
            shape(c, rrect_path(-260, -400, 520, 790, 60), 0xFFD43B, w=0)
        pants(c, CORES[j], w=16)
        c.restore()


# =========================================================================== scenes
def _chao(c, a, b):
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 2400, a, b)
    c.drawLine(S.X0, S.FLOOR - 40, S.X1, S.FLOOR - 40, stroke(INK, 7))


def _sofa(c, x, cl):
    y = S.FLOOR - 20
    shape(c, rrect_path(x, y - 360, 520, 300, 60), cl, w=9)
    shape(c, rrect_path(x - 40, y - 230, 120, 230, 46), shade(cl, 0.1), w=9)
    shape(c, rrect_path(x + 440, y - 230, 120, 230, 46), shade(cl, 0.1), w=9)
    shape(c, rrect_path(x + 70, y - 170, 380, 120, 26), shade(cl, 0.18), w=8)


def _quadro(c, x, y, peca=lambda c, k: pants(c, CORES[(0, 1, 5)[k]], w=16)):
    shape(c, rrect_path(x - 150, y - 110, 300, 220, 12), 0x5F3DC4, w=9)
    shape(c, rrect_path(x - 122, y - 82, 244, 164, 6), 0xFFF3BF, w=6)
    for k in range(3):
        c.save()
        c.translate(x - 74 + 74 * k, y)
        c.scale(0.16, 0.2)
        peca(c, k)
        c.restore()


def _sala(c, disco=False):
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, *((0x2B1055, 0x7B2FBE) if disco else (0xBFF0DE, 0xE3FAF0)))
    for i, x in enumerate(range(-560, 1700, 170)):
        for j, y in enumerate(range(-600, S.FLOOR - 80, 170)):
            c.drawCircle(x + 85 * (j % 2), y, 11, fill(0xFFFFFF, 40 if disco else 130))
    _quadro(c, 620, 560)
    _sofa(c, 640, 0x9C36B5 if disco else 0xF06595)
    _chao(c, *((0x3B1A6E, 0x22103F) if disco else (0xD9A066, 0xB97F45)))
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 520, 120), fill(0xF783AC if disco else 0x4DABF7, 200))
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 520, 120), stroke(INK, 7))
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 400, 84), stroke(0xFFFFFF, 9, 150))


def _quarto(c):
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0xFFD8A8, 0xFFF0DB)
    for x in range(-560, 1700, 130):
        c.drawLine(x, -800, x, S.FLOOR - 40, stroke(0xFFFFFF, 16, 90))
    S._window(c, -10, 380, 280, 330)
    shape(c, rrect_path(800, 400, 260, 300, 12), 0x4263EB, w=9)
    circle(c, 930, 560, 70, 0xFFD43B, w=6)
    c.drawPath(poly_path([(930, 505), (945, 545), (988, 545), (954, 572), (966, 614), (930, 590), (894, 614), (906, 572), (872, 545), (915, 545)]), fill(0xFFFFFF))
    _chao(c, 0xA9713F, 0x855430)
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 500, 110), fill(0xFF8787))
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 500, 110), stroke(INK, 7))


def _noite(c):
    _quarto(c)
    c.drawRect(skia.Rect.MakeLTRB(S.X0, -900, S.X1, 2500), fill(0x14205A, 165))


def _corredor(c):
    S._vgrad(c, S.X0, -800, S.X1, 2400, 0xA5D8FF, 0xD0EBFF)
    y0 = S.FLOOR - 60
    shape(c, poly_path([(S.X0, 2400), (240, y0), (840, y0), (S.X1, 2400)], smooth=False), 0x9C6B3F, w=8)
    shape(c, rrect_path(240, 330, 600, y0 - 330, 2), 0xE7F5FF, w=8)
    for a, b in (((240, 330), (S.X0, -500)), ((840, 330), (S.X1, -500))):
        c.drawLine(*a, *b, stroke(INK, 8))
    shape(c, rrect_path(410, y0 - 560, 260, 560, 10), 0xE8590C, w=9)
    circle(c, 640, y0 - 270, 16, 0xFFD43B, w=5)
    for x in (30, 930):
        shape(c, rrect_path(x, 640, 130, 190, 8), 0xFFD43B, w=8)
        circle(c, x + 65, 735, 34, 0xF6C9A4, w=5)


def _raios(a, b):
    def g(c):
        c.drawRect(skia.Rect.MakeLTRB(S.X0, -900, S.X1, 2500), fill(a))
        for k in range(18):
            t0, t1 = math.radians(20 * k), math.radians(20 * k + 10)
            q = [(540, 900), (540 + 2600 * math.cos(t0), 900 + 2600 * math.sin(t0)), (540 + 2600 * math.cos(t1), 900 + 2600 * math.sin(t1))]
            c.drawPath(poly_path(q), fill(b))
    return g


S.SCENES.update(calca_sala=lambda c: _sala(c), calca_disco=lambda c: _sala(c, True), calca_quarto=_quarto, calca_noite=_noite,
                calca_corredor=_corredor, r_verm=_raios(0xC92A2A, 0xE8504A), r_azul=_raios(0x1C7ED6, 0x4DABF7),
                r_verde=_raios(0x2B8A3E, 0x51CF66), r_roxo=_raios(0x5F3DC4, 0x9775FA), r_rosa=_raios(0xE64980, 0xFAA2C1),
                r_amar=_raios(0xF59F00, 0xFFD43B), r_menta=_raios(0x0CA678, 0x63E6BE), r_lar=_raios(0xE8590C, 0xFF922B))


# =========================================================================== the family
def vestida(cor):
    """Costume hook: wears a pair of the wide-leg pants."""
    def fn(c, look, p, dims, top, hip):
        tw = dims[1] / 2
        for sx, key in ((-1, "legL"), (1, "legR")):
            a = math.radians(p[key])
            hx = sx * 34 + sx * math.sin(a) * ch.LEG_L
            hy = hip + math.cos(a) * ch.LEG_L - 20
            shape(c, poly_path([(sx * (tw + 3), hip - 16), (0, hip - 16), (0, hip + 44), (hx - sx * 40, hy), (hx + sx * 56, hy)],
                               smooth=False), CORES[cor], w=7, k=0.08)
            c.drawLine(sx * 40, hip + 40, hx + sx * 12, hy - 14, stroke(shade(CORES[cor], -0.22), 4))
        shape(c, rrect_path(-tw - 7, hip - 30, 2 * tw + 14, 34, 13), CORES[cor], w=7, k=0.06)
        for sx in (-1, 1):
            c.drawLine(0, hip - 10, sx * 13, hip + 32, stroke(INK, 11))
            c.drawLine(0, hip - 10, sx * 13, hip + 32, stroke(0xFFFFFF, 5))
    return dict(body=fn)


def looks(L):
    E = 0x3A2414
    L["nico"] = ch.Look(skin="brown", shirt=0xFFC21A, pants=0x3B5BDB, shoes=0xFFFFFF, hair=0x1E1512, hair_style="spiky", eyes=E)
    L["mae_n"] = ch.Look(skin="brown", shirt=0xE64980, shoes=0xFFFFFF, pants=CORES[1], hair=0x3B2116, hair_style="bun", eyes=E, height=1.12, fx=vestida(1))
    L["vo_n"] = ch.Look(skin="brown", shirt=0x20C997, shoes=0xFFFFFF, pants=CORES[0], hair=0xE9ECEF, hair_style="bun", eyes=E, height=1.04, extras=("glasses",), fx=vestida(0))
    L["viz_n"] = ch.Look(skin="light", shirt=0x4C6EF5, shoes=0xFFFFFF, pants=CORES[2], hair=0xF2B441, hair_style="pony", eyes=E, height=1.1, fx=vestida(2))
    L["pai_n"] = ch.Look(skin="brown", shirt=0x37B24D, shoes=0xFFFFFF, pants=CORES[5], hair=0x1E1512, hair_style="short", eyes=E, height=1.2, width=1.08, extras=("mustache",), fx=vestida(5))
    L["nico_c"] = ch.Look(skin="brown", shirt=0xFFC21A, shoes=0xFFFFFF, pants=CORES[3], hair=0x1E1512, hair_style="spiky", eyes=E, fx=vestida(3))
    return L
