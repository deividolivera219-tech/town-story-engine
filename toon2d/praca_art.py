"""Art for lembranca (the shop that buys memories), banco (the old man nobody may speak to) and fila (the endless queue)."""
import copy
import math

import skia

from . import scenes as S
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text
from .scenes import bread_loaf

GLOW = (0xFFD43B, 0xFF8787, 0x74C0FC, 0x8CE99A, 0xDA77F2)


def _jar(c, x, y, s, col, a=255):
    """A glass jar with a glowing memory inside, standing on (x, y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for r, k in ((120, 40), (85, 60)):
        c.drawCircle(0, -80, r, fill(col, k))
    shape(c, rrect_path(-55, -140, 110, 140, 26), 0xDFF3FF, w=6)
    c.drawCircle(0, -66, 38, fill(col, a))
    c.drawCircle(-8, -76, 15, fill(0xFFFFFF, 200))
    shape(c, rrect_path(-46, -168, 92, 34, 8), 0x9C6B3F, w=6)
    c.restore()


# =========================================================================== scenes
def _memory_shop(c):
    """Inside the memory shop: purple walls, shelves of glowing jars, a counter."""
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0x2B1B4D, 0x4A2F7A)
    for j, y in enumerate((420, 700, 980)):
        shape(c, rrect_path(S.X0, y, S.X1 - S.X0, 28, 4), 0x7A5230, w=6)
        for k, x in enumerate(range(-240, 1400, 150)):
            _jar(c, x + 40 * (j % 2), y, 0.85, GLOW[(k * 2 + j) % 5])
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 2400, 0x5C3A21, 0x3D2514)
    c.drawLine(S.X0, S.FLOOR - 40, S.X1, S.FLOOR - 40, stroke(INK, 7))


def _little_room(c):
    """Behind the blue door: a small quiet room, warm lamp, flowers, curtains."""
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0xFFE8CC, 0xFFF4E6)
    for r, a in ((620, 40), (400, 60), (220, 80)):
        c.drawCircle(540, 420, r, fill(0xFFE066, a))
    c.drawLine(540, -800, 540, 330, stroke(INK, 7))
    shape(c, poly_path([(440, 430), (490, 330), (590, 330), (640, 430)], smooth=False), 0xF59F00, w=7)
    for x in (30, 830):
        shape(c, rrect_path(x, 560, 220, 300, 12), 0xBFE6F5, w=9)
        c.drawLine(x + 110, 560, x + 110, 860, stroke(0xFFFFFF, 9))
        for sd in (0, 1):
            shape(c, rrect_path(x - 34 + sd * 218, 530, 70, 370, 16), 0xF783AC, w=6)
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 2400, 0xC99A62, 0xA87B48)
    c.drawLine(S.X0, S.FLOOR - 40, S.X1, S.FLOOR - 40, stroke(INK, 7))


S.SCENES.update(loja_lemb=_memory_shop, salinha=_little_room)


# =========================================================================== lembranca
@_prop
def pote(c, col=0.0, preco="", ph=0.0):
    """One big memory jar; preco adds a price tag."""
    c.translate(0, 5 * math.sin(ph * 3))
    _jar(c, 0, 0, 2.6, GLOW[int(col)])
    if preco:
        w = 40 + 34 * len(preco)
        shape(c, rrect_path(-w / 2, -106, w, 86, 12), 0xFFF3BF, w=6)
        text(c, preco, 0, -43, 54, 0xE03131, name=BOLD)


@_prop
def balcao(c):
    shape(c, rrect_path(-420, -250, 840, 250, 10), 0x7A4A2B, w=8, k=0.15)
    shape(c, rrect_path(-450, -285, 900, 46, 12), 0xA9713F, w=8)


@_prop
def forno(c, ph=0.0):
    """The baker's brand new oven."""
    shape(c, rrect_path(-180, -430, 360, 430, 22), 0xCED4DA, w=8, k=0.2)
    for k in range(4):
        circle(c, -120 + 80 * k, -375, 22, 0xE03131, w=5)
    shape(c, rrect_path(-140, -310, 280, 220, 16), 0x343A40, w=7)
    c.drawRect(skia.Rect.MakeLTRB(-125, -295, 125, -105), fill(0xFF922B, 190 + int(50 * math.sin(ph * 9))))
    for x in (-60, 60):
        bread_loaf(c, x, -110, 1.0)
    c.drawLine(-110, -60, 110, -60, stroke(0x868E96, 14))


@_prop
def almoco(c, n=5.0):
    """A pile of n emptied lunch plates."""
    for k in range(int(n)):
        shape(c, ellipse_path(8 * (k % 2), -20 - 34 * k, 150, 30), 0xFFFFFF, w=6)
        shape(c, ellipse_path(8 * (k % 2), -24 - 34 * k, 95, 16), 0xE9ECEF, w=4)


def pote_mao(c, x, y):
    _jar(c, x, y + 10, 1.05, GLOW[0])


def pote_rosa_mao(c, x, y):
    _jar(c, x, y + 10, 1.05, GLOW[1])


def remedio_mao(c, x, y):
    shape(c, rrect_path(x - 48, y - 130, 96, 140, 18), 0xC2410C, w=6)
    shape(c, rrect_path(x - 34, y - 165, 68, 38, 8), 0xFFFFFF, w=6)
    shape(c, rrect_path(x - 48, y - 95, 96, 66, 2), 0xFFFFFF, w=5)
    c.drawLine(x, y - 84, x, y - 40, stroke(0xE03131, 14))
    c.drawLine(x - 22, y - 62, x + 22, y - 62, stroke(0xE03131, 14))


def bilhete_mao(c, x, y):
    shape(c, rrect_path(x - 95, y - 190, 190, 200, 6), 0xFFF3BF, w=6)
    for k, w in enumerate((130, 110, 125)):
        c.drawLine(x - 65, y - 150 + 34 * k, x - 65 + w, y - 150 + 34 * k, stroke(0x868E96, 7))
    for dx in (-11, 11):
        c.drawCircle(x + dx, y - 38, 14, fill(0xE03131))
    c.drawPath(poly_path([(x - 24, y - 32), (x + 24, y - 32), (x, y - 2)], smooth=False), fill(0xE03131))


@_prop
def bilhete(c, l1="", l2="", l3=""):
    """The mother's note, filling the screen."""
    c.rotate(-3)
    shape(c, rrect_path(-420, -330, 840, 660, 14), 0xFFF3BF, w=10)
    for k in range(6):
        c.drawLine(-370, -210 + 100 * k, 370, -210 + 100 * k, stroke(0xE9D8A6, 5))
    for k, (ln, col) in enumerate(((l1, INK), (l2, INK), (l3, 0xE03131))):
        text(c, ln, 0, -130 + 140 * k, 62, col, name=BOLD)
    for dx in (-26, 26):
        c.drawCircle(dx, 235, 32, fill(0xE03131))
    c.drawPath(poly_path([(-56, 248), (56, 248), (0, 312)], smooth=False), fill(0xE03131))


# =========================================================================== banco
@_prop
def banco_praca(c):
    """The yellow bench in the square (seat 150 high)."""
    for x in (-230, 200):
        shape(c, rrect_path(x, -150, 30, 150, 6), 0x495057, w=6)
        shape(c, rrect_path(x, -370, 30, 230, 6), 0x495057, w=6)
    for y in (-370, -290):
        shape(c, rrect_path(-270, y, 540, 58, 12), 0xFFD43B, w=7)
    shape(c, rrect_path(-285, -180, 570, 48, 12), 0xFCC419, w=7)


def multa_mao(c, x, y):
    shape(c, rrect_path(x - 90, y - 200, 180, 220, 6), 0xFFFDF5, w=6)
    text(c, "MULTA", x, y - 145, 38, 0xE03131, name=BOLD)
    for k in range(3):
        c.drawLine(x - 60, y - 105 + 30 * k, x + 60, y - 105 + 30 * k, stroke(0xADB5BD, 7))


# =========================================================================== fila
@_prop
def porta_azul(c, open=0.0, ph=0.0):
    """The blue door at the end of the queue, light behind it."""
    shape(c, rrect_path(-210, -700, 420, 700, 20), 0xF8F9FA, w=9)
    c.drawRect(skia.Rect.MakeLTRB(-170, -660, 170, 0), fill(0xFFE066))
    for r in (260, 180, 100):
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-170, -660, 170, 0))
        c.drawCircle(0, -320, r, fill(0xFFF9DB, 110))
        c.restore()
    w = 340 * (1 - 0.8 * open)
    shape(c, rrect_path(-170, -660, w, 660, 6), 0x1C7ED6, w=8, k=0.15)
    if open < 0.4:
        for y in (-600, -300):
            shape(c, rrect_path(-170 + w * 0.17, y, w * 0.66, 230, 8), 0x339AF0, w=6)
        circle(c, -170 + w * 0.88, -330, 17, 0xFFD43B, w=5)


@_prop
def cadeira_simples(c):
    """A plain wooden chair (seat 170 high)."""
    for x in (-85, 63):
        shape(c, rrect_path(x, -430, 22, 430, 5), 0xA0522D, w=6)
    for y in (-410, -330):
        shape(c, rrect_path(-85, y, 170, 40, 8), 0xC97B3C, w=6)
    shape(c, rrect_path(-105, -195, 210, 36, 10), 0xD9893B, w=7)


@_prop
def banca_pao(c):
    """The bakery the baker built right there in the queue."""
    shape(c, rrect_path(-300, -300, 600, 300, 10), 0x9C6B3F, w=8, k=0.15)
    for k in range(5):
        bread_loaf(c, -230 + 115 * k, -300, 1.15)
    for px in (-295, 275):
        shape(c, rrect_path(px, -760, 20, 460, 6), 0x6B6B6B, w=5)
    for k in range(6):
        shape(c, rrect_path(-330 + k * 110, -830, 110, 90, 4), 0xE2453C if k % 2 else 0xFFFFFF, w=6)
    shape(c, rrect_path(-200, -950, 400, 120, 16), 0xFFF3BF, w=7)
    text(c, "PADARIA", 0, -868, 70, 0xC2410C, name=BOLD)


def looks(L):
    """Adds toddler Beto in blue socks, the shop owner, the mayor as a schoolboy and the lady behind the blue door."""
    def v(name, src, **kw):
        k = copy.copy(L[src])
        k.extras, k.fx = set(k.extras), dict(k.fx)
        for a, b in kw.items():
            setattr(k, a, b)
        L[name] = k

    v("beto_meia", "beto_crianca", shoes=0x228BE6)
    v("dono", "inventor", shirt=0x5F3DC4, sleeve=0x5F3DC4, pants=0x2B1B4D)
    v("prefeito_menino", "e7", shirt=0xF8F9FA, sleeve=0xF8F9FA, pants=0x22252B, hair=0x22252B)
    v("vovo_fila", "senhora", shirt=0xF783AC, sleeve=0xF783AC, pants=0xC2255C)
    return L
