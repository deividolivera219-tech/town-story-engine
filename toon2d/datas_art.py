"""Art for the date stories (barraco / minuto / maes): the shack inside and out, the star broken in two, bread halves,
an old beggar and the same man rich, a fishing boat, a child's drawing, and the wall where a mother's lies appear."""
import copy
import math
import random

import skia

from . import scenes as S
from . import velho_art as VA
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text, font

GOLD = 0xFFD43B
HAND = "Fredoka-var.ttf"


# =========================================================================== scenes
def _shack(c, day):
    """Inside the shack: uneven planks, patches, a small window, a bare bulb and a dirt floor."""
    rnd = random.Random(11)
    cols = (0xB08D66, 0xA57F58, 0xBB9A74, 0x9A7550) if day else (0x6E5745, 0x64503F, 0x77604C, 0x5B4838)
    x = S.X0
    while x < S.X1:
        w = rnd.choice((95, 110, 125))
        c.drawRect(skia.Rect.MakeLTRB(x, -800, x + w, S.FLOOR), fill(cols[rnd.randrange(4)]))
        c.drawLine(x, -800, x, S.FLOOR, stroke(0x2A1D14, 7))
        for _ in range(4):
            yy = rnd.uniform(-300, 1350)
            c.drawLine(x + 25, yy, x + 25 + rnd.uniform(5, 25), yy + rnd.uniform(60, 160), stroke(0x2A1D14, 3, a=90))
        c.drawCircle(x + w / 2, 1390, 5, fill(0x2A1D14))
        x += w
    for (px, py, pw, ph, a, col) in ((-120, 900, 230, 150, -6, 0x868E96), (900, 330, 260, 170, 5, 0x8D6E4F),
                                     (930, 1120, 190, 130, -4, 0x74808C)):
        c.save()
        c.translate(px, py)
        c.rotate(a)
        shape(c, rrect_path(0, 0, pw, ph, 4), col if day else (0x5C636A if col != 0x8D6E4F else 0x55412F), w=6)
        for (qx, qy) in ((16, 16), (pw - 16, 16), (16, ph - 16), (pw - 16, ph - 16)):
            c.drawCircle(qx, qy, 6, fill(INK))
        c.restore()
    shape(c, rrect_path(-30, 420, 260, 260, 4), 0x4A3527, w=8)
    shape(c, rrect_path(-8, 442, 216, 216, 2), 0x9BD8F5 if day else 0x1B2A5A, w=5)
    if not day:
        for (sx, sy) in ((30, 480), (120, 520), (170, 470), (60, 600)):
            c.drawCircle(sx, sy, 5, fill(0xFFF3BF))
    c.drawLine(100, 442, 100, 658, stroke(0x4A3527, 12))
    c.drawLine(-8, 550, 208, 550, stroke(0x4A3527, 12))
    c.drawLine(560, -800, 560, 250, stroke(INK, 7))
    if not day:
        for r, a in ((620, 26), (420, 34), (230, 50)):
            c.drawCircle(560, 300, r, fill(0xFFD98A, a))
    shape(c, rrect_path(538, 235, 44, 44, 8), 0x343A40, w=5)
    circle(c, 560, 305, 36, 0xFFF3BF if not day else 0xF1F3F5, w=5)
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 2400, 0xA98563 if day else 0x5A4536, 0x7F6148 if day else 0x33261D)
    c.drawLine(S.X0, S.FLOOR - 40, S.X1, S.FLOOR - 40, stroke(INK, 7))
    for _ in range(60):
        xx, yy = rnd.uniform(S.X0, S.X1), rnd.uniform(1440, 2300)
        c.drawOval(skia.Rect.MakeXYWH(xx, yy, rnd.uniform(14, 50), 10), fill(0x2A1D14, 60))


def _plaster(c, night):
    """A poor but clean living room: one big empty plaster wall (the lies are written on it)."""
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0x8C86A0 if night else 0xF5E9D0, 0x6E6884 if night else 0xEAD7B2)
    rnd = random.Random(5)
    for (bx, by, n) in ((-420, 1080, 4), (1240, 220, 5), (1180, 1150, 3)):      # bricks showing through
        for r in range(n):
            for k in range(3):
                shape(c, rrect_path(bx + k * 82 + (r % 2) * 38, by + r * 44, 76, 38, 4),
                      0x8A5548 if night else 0xC97B5E, w=4)
    for _ in range(7):
        x, y = rnd.uniform(S.X0, S.X1), rnd.uniform(-200, 900)
        pts = [(x, y)]
        for _ in range(4):
            pts.append((pts[-1][0] + rnd.uniform(-40, 40), pts[-1][1] + rnd.uniform(30, 70)))
        c.drawPath(poly_path(pts, close=False), stroke(0x6B5A45, 4, a=70))
    c.drawRect(skia.Rect.MakeLTRB(S.X0, S.FLOOR - 80, S.X1, S.FLOOR - 40), fill(0x5A4536 if night else 0xB08D66))
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 2400, 0x6B5544 if night else 0xC79B6B, 0x4A3A2E if night else 0xA67C50)
    for x in range(S.X0, S.X1, 180):
        c.drawLine(x, S.FLOOR - 40, x + (x - 540) * 0.5, 2400, stroke(0x3A2A1E, 4, a=120))
    c.drawLine(S.X0, S.FLOOR - 40, S.X1, S.FLOOR - 40, stroke(INK, 7))


def _harbour(c):
    """A pier at dawn: sky, sea, wooden boards."""
    S._vgrad(c, S.X0, -800, S.X1, 900, 0x8FB8DE, 0xFFE0B5)
    c.drawCircle(820, 760, 130, fill(0xFFF3BF))
    S._vgrad(c, S.X0, 860, S.X1, 1400, 0x4C93C4, 0x2F6E9E)
    for k in range(34):
        x, y = S.X0 + (k * 397) % 2200, 890 + (k * 83) % 460
        c.drawLine(x, y, x + 90, y, stroke(0xD0EBFF, 6, a=130))
    for x in (-300, 200, 880, 1350):
        shape(c, rrect_path(x, 1230, 46, 190, 8), 0x6B4A30, w=6)
        shape(c, ellipse_path(x + 23, 1230, 30, 12), 0x8D6A48, w=5)
    S._vgrad(c, S.X0, S.FLOOR - 60, S.X1, 2400, 0xB98F63, 0x8D6A48)
    c.drawLine(S.X0, S.FLOOR - 60, S.X1, S.FLOOR - 60, stroke(INK, 7))
    for y in range(S.FLOOR + 10, 2400, 90):
        c.drawLine(S.X0, y, S.X1, y, stroke(0x5A3F29, 5))


def _refuge(c):
    """The far-away home where the man without a memory lives: a plain ward, one window onto the sea."""
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0xE6F0EC, 0xD0E2DB)
    c.drawRect(skia.Rect.MakeLTRB(S.X0, 1050, S.X1, S.FLOOR - 40), fill(0xA9C9BC))
    c.drawLine(S.X0, 1050, S.X1, 1050, stroke(INK, 6))
    shape(c, rrect_path(700, 320, 420, 380, 8), 0xFFFFFF, w=8)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(725, 345, 1095, 675))
    S._vgrad(c, 725, 345, 1095, 540, 0x9BD8F5, 0xE2F4FB)
    S._vgrad(c, 725, 540, 1095, 675, 0x4C93C4, 0x2F6E9E)
    c.restore()
    c.drawLine(910, 345, 910, 675, stroke(0xFFFFFF, 14))
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 2400, 0xC9D6D0, 0xA7B8B0)
    c.drawLine(S.X0, S.FLOOR - 40, S.X1, S.FLOOR - 40, stroke(INK, 7))


def _supper_room(c):
    """The living room on Christmas night: dark window, warm light, a string of coloured bulbs."""
    S.SCENES["room_night"](c)
    for r, a in ((1100, 40), (800, 45), (500, 45)):
        c.drawCircle(480, 700, r, fill(0xFFB95E, a))
    p = skia.Path()
    p.moveTo(S.X0, 330)
    for k in range(8):
        p.quadTo(S.X0 + 142 + k * 285, 470, S.X0 + 285 + k * 285, 330)
    c.drawPath(p, stroke(0x2F9E44, 8))
    for k in range(40):
        u = (k % 5 + 0.5) / 5
        circle(c, S.X0 + (k // 5) * 285 + 285 * u, 335 + 280 * u * (1 - u), 15,
               (0xFF6B6B, 0xFFD43B, 0x4DABF7, 0x69DB7C, 0xF783AC)[k % 5], w=4)


S.SCENES.update(sala_natal=_supper_room, barraco=lambda c: _shack(c, False), barraco_dia=lambda c: _shack(c, True),
                parede=lambda c: _plaster(c, False), parede_noite=lambda c: _plaster(c, True),
                porto=_harbour, abrigo=_refuge)


# =========================================================================== props (skipped while parked off screen)
def _prop(fn):
    def g(c, x, y, s=1.0, **kw):
        if x < -2000:
            return
        c.save()
        c.translate(x, y)
        c.scale(s, s)
        fn(c, **kw)
        c.restore()
    return g


def _star_half(c, side):
    """Half of a five-point star; both halves share the same zigzag break."""
    zig = [(0, -140), (0, -84), (13, -54), (-12, -22), (13, 10), (-6, 36), (0, 140)]
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        r = 120 if k % 2 == 0 else 54
        pts.append((math.cos(ang) * r, math.sin(ang) * r))
    c.save()
    c.clipPath(poly_path(zig + [(side * 200, 140), (side * 200, -140)]), doAntiAlias=True)
    shape(c, poly_path(pts), GOLD, w=9, k=0.25)
    c.restore()
    c.drawPath(poly_path(zig[1:-1], close=False), stroke(INK, 7))


@_prop
def meia_estrela(c, side=1.0, rot=0.0, glow=0.0, ph=0.0, cord=0.0):
    """One half (side -1 left / +1 right) of the star; cord 1 = hanging from a nail."""
    if glow > 0.01:
        for r, a in ((230, 60), (160, 90)):
            c.drawCircle(0, 0, r + 14 * math.sin(ph * 5), fill(0xFFF3BF, int(a * glow)))
    c.rotate(rot)
    if cord > 0.5:
        c.drawLine(side * 30, -70, 0, -190, stroke(0xE9ECEF, 6))
        c.drawCircle(0, -190, 10, fill(INK))
    _star_half(c, 1 if side > 0 else -1)


def _in_hand(fn, dy=0, **kw):
    return lambda c, x, y: fn(c, x, y + dy, **kw)


meia_mao = _in_hand(meia_estrela, -40, s=0.6, side=1.0, glow=0.7)


@_prop
def pao_meio(c, side=1.0):
    """Half a loaf, crumb showing on the broken side."""
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0 if side > 0 else -200, -90, 200 if side > 0 else 0, 90))
    shape(c, ellipse_path(0, 0, 110, 52), 0xE0A458, k=0.18)
    for dx in (-60, 60):
        c.drawLine(dx - 12, -28, dx + 12, 20, stroke(0xB8742C, 7))
    c.restore()
    shape(c, ellipse_path(side * 4, 0, 18, 50), 0xFFF1D0, w=6)


meio_pao_mao = _in_hand(pao_meio, -20, s=0.62, side=1.0)


@_prop
def mesinha(c, pao=1.0, copo=1.0):
    """The shack's only table: a plate with one loaf (pao 0/1) and a glass of sugar water (copo 0/1)."""
    for xx in (-190, 170):
        shape(c, rrect_path(xx, -250, 26, 250, 5), 0x6B4A30, w=6)
    shape(c, rrect_path(-230, -285, 460, 42, 8), 0x8D6A48, w=7)
    shape(c, ellipse_path(-30, -296, 120, 20), 0xE9ECEF, w=5)
    if pao > 0.5:
        shape(c, ellipse_path(-30, -330, 92, 42), 0xE0A458, k=0.18)
        for dx in (-70, -30, 10):
            c.drawLine(dx - 10, -350, dx + 10, -312, stroke(0xB8742C, 6))
    if copo > 0.5:
        shape(c, poly_path([(120, -370), (190, -370), (180, -290), (130, -290)]), 0xD0EBFF, w=6, a=230)
        c.drawLine(128, -335, 184, -335, stroke(0x74C0FC, 6))


def copo_mao(c, x, y):
    shape(c, poly_path([(x - 34, y - 75), (x + 34, y - 75), (x + 26, y + 15), (x - 26, y + 15)]), 0xD0EBFF, w=6, a=230)
    c.drawLine(x - 28, y - 40, x + 28, y - 40, stroke(0x74C0FC, 6))


@_prop
def goteira(c, ph=0.0, n=4.0):
    """Drops falling from a ceiling line at y=0 into a bucket standing 1150 below."""
    for k in range(int(n)):
        xx = (k - (n - 1) / 2) * 230
        for j in range(3):
            yy = (ph * 900 + j * 390 + k * 170) % 1150
            shape(c, ellipse_path(xx, yy, 9, 18), 0x74C0FC, w=4)
        shape(c, poly_path([(xx - 62, 1070), (xx + 62, 1070), (xx + 46, 1170), (xx - 46, 1170)]), 0x868E96, w=6)
        shape(c, ellipse_path(xx, 1070, 62, 14), 0x4DABF7, w=5)


@_prop
def porta_barraco(c, open=0.0, knock=0.0):
    """The shack's plank door, feet at y; open 1 shows the rainy night."""
    c.translate(7 * math.sin(knock * 45), 0)
    shape(c, rrect_path(-215, -790, 430, 790, 4), 0x3A2A1E, w=8)
    c.drawRect(skia.Rect.MakeLTRB(-190, -765, 190, 0), fill(0x1B2A5A))
    for k in range(9):
        c.drawLine(-170 + k * 42, -740 + (k * 97) % 300, -185 + k * 42, -640 + (k * 97) % 300, stroke(0xA5D8FF, 5, a=170))
    wd = 380 * (1 - 0.82 * open)
    n = 4
    for k in range(n):
        shape(c, rrect_path(-190 + k * wd / n, -765, wd / n, 765, 3), 0x8D6A48 if k % 2 else 0x7D5C3D, w=6)
    for yy in (-620, -200):
        shape(c, rrect_path(-190, yy, wd, 46, 3), 0x6B4A30, w=5)
    if open < 0.5:
        circle(c, 140, -400, 18, 0xADB5BD, w=5)


@_prop
def cadeira_mesa_f(c):
    """The mayor's table seen from the side with a long cloth, so someone can hide under it."""
    shape(c, rrect_path(-430, -560, 860, 60, 14), 0xFFFFFF, w=8)
    for k in range(10):
        shape(c, poly_path([(-430 + k * 86, -500), (-344 + k * 86, -500), (-387 + k * 86, -455)]), 0xE03131, w=5)
    for xx in (-400, 370):
        shape(c, rrect_path(xx, -500, 30, 500, 6), 0x5C3D2E, w=6)


@_prop
def cartaz_retrato(c, kind=0.0, rot=0.0):
    """A sheet of paper: 0 = child's drawing of father and son in a boat, 1 = boy portrait, 2 = PROCURA-SE."""
    c.rotate(rot)
    shape(c, rrect_path(-150, -190, 300, 380, 6), 0xFFFDF5, w=6, k=0.03)
    k = int(kind)

    def kid(x, y, r, hair=0x5A3A22, shirt=0x37B24D):
        c.drawLine(x, y + r, x, y + r * 2.6, stroke(shirt, r * 0.9))
        c.drawCircle(x, y, r, fill(0xF5C9A6))
        c.drawCircle(x, y, r, stroke(INK, 5))
        c.drawPath(poly_path([(x - r, y - r * 0.4), (x - r * 0.4, y - r * 1.7), (x, y - r * 0.9), (x + r * 0.4, y - r * 1.7),
                              (x + r, y - r * 0.4)]), fill(hair))
        for sx in (-1, 1):
            c.drawCircle(x + sx * r * 0.35, y, r * 0.12, fill(INK))
        c.drawArc(skia.Rect.MakeLTRB(x - r * 0.45, y - r * 0.05, x + r * 0.45, y + r * 0.6), 20, 140, False, stroke(INK, 5))

    if k == 0:
        c.drawCircle(95, -130, 30, fill(0xFFD43B))
        kid(-45, -40, 36)
        kid(50, -5, 26)
        c.drawPath(poly_path([(-125, 50), (125, 50), (85, 115), (-85, 115)]), fill(0xE03131))
        c.drawPath(poly_path([(-125, 50), (125, 50), (85, 115), (-85, 115)]), stroke(INK, 5))
        for j in range(5):
            c.drawArc(skia.Rect.MakeLTRB(-140 + j * 56, 115, -84 + j * 56, 150), 180, 180, False, stroke(0x339AF0, 8))
        text(c, "EU E O PAI", 0, 178, 34, 0xE03131)
    elif k == 1:
        kid(0, -20, 66)
        text(c, "?", 105, -110, 80, 0x868E96)
    else:
        text(c, "PROCURA-SE", 0, -135, 38, 0xE03131, name="Montserrat-900.ttf")
        shape(c, rrect_path(-85, -110, 170, 180, 4), 0xDDE5EC, w=5)
        circle(c, 0, -20, 48, 0xF5C9A6, w=5)
        c.drawPath(poly_path([(-48, -35), (-20, -85), (0, -60), (20, -85), (48, -35)]), fill(0x5A3A22))
        for sx in (-1, 1):
            c.drawCircle(sx * 17, -18, 6, fill(INK))
        text(c, "MEU PAI", 0, 125, 44, INK, name="Montserrat-900.ttf")


desenho_mao = _in_hand(cartaz_retrato, -80, s=0.62, kind=0.0)
retrato_mao = _in_hand(cartaz_retrato, -80, s=0.62, kind=1.0)
procura_mao = _in_hand(cartaz_retrato, -80, s=0.62, kind=2.0)


@_prop
def barco(c, ph=0.0):
    """An empty rowing boat floating on (x, y)."""
    c.translate(0, 12 * math.sin(ph * 2))
    c.rotate(2.5 * math.sin(ph * 1.6))
    shape(c, poly_path([(-330, -130), (330, -130), (240, 20), (-240, 20)]), 0xE03131, w=9, k=0.2)
    shape(c, rrect_path(-345, -155, 690, 36, 12), 0xF8F9FA, w=7)
    for xx in (-130, 110):
        shape(c, rrect_path(xx - 40, -175, 80, 26, 6), 0x8D6A48, w=5)
    c.drawLine(180, -210, 330, -60, stroke(0x8D6A48, 16))
    text(c, "BETO", 0, -40, 64, 0xFFFFFF, name="Montserrat-900.ttf")


@_prop
def ondas(c, ph=0.0):
    """Water in front of the boat."""
    for r, col in enumerate((0x4C93C4, 0x3A80B2)):
        p = skia.Path()
        p.moveTo(-1300, 200)
        for k in range(27):
            p.lineTo(-1300 + k * 100, r * 40 + 16 * math.sin(k * 1.3 + ph * 3 + r))
        p.lineTo(1300, 200)
        p.close()
        c.drawPath(p, fill(col))


def rede_mao(c, x, y):
    """A fishing rod with its line."""
    c.drawLine(x - 10, y + 30, x + 150, y - 330, stroke(INK, 16))
    c.drawLine(x - 10, y + 30, x + 150, y - 330, stroke(0xC08A50, 9))
    c.drawLine(x + 150, y - 330, x + 170, y - 60, stroke(0xF1F3F5, 4))


def alianca_mao(c, x, y):
    c.drawCircle(x, y - 60, 44, stroke(INK, 26))
    c.drawCircle(x, y - 60, 44, stroke(0xFCC419, 16))
    c.drawArc(skia.Rect.MakeLTRB(x - 44, y - 104, x + 44, y - 16), 200, 60, False, stroke(0xFFFFFF, 7))


# --------------------------------------------------------------------------- the wall of lies
LIES = ("EU JÁ COMI, FILHO", "TÔ SÓ CANSADA", "NÃO TÔ COM FRIO", "NÃO DÓI NADA", "JÁ TOMEI REMÉDIO", "EU NEM QUERIA",
        "TÔ CHORANDO DE SONO", "GOSTO DA PONTA DO PÃO", "NÃO GOSTO DE CARNE", "O SAPATO TÁ BOM", "FOI SÓ UM CISCO",
        "TÁ TUDO BEM, FILHO", "TÔ SEM FOME", "FOI A CEBOLA", "EU DORMI BEM", "PODE FICAR COM O MEU")


@_prop
def parede_escrita(c, n=16.0, a=1.0, seed=0.0, lindo=0.0):
    """Handwriting that covers the wall around (x, y) = the wall's centre; n lines are visible, a = strength."""
    rnd = random.Random(int(seed) + 3)
    c.clipRect(skia.Rect.MakeLTRB(-3000, -3000, 3000, 12))                      # never on the floor
    for k in range(60):
        r, q = k // 3, k % 3
        tx = -1000 + q * 720 + rnd.uniform(-40, 40) + (r % 2) * 90
        ty = -1560 + r * 82 + rnd.uniform(-12, 12)
        rot, sz = rnd.uniform(-4, 4), rnd.choice((44, 52, 60))
        txt = LIES[(k * 7 + int(seed)) % len(LIES)]
        if lindo > 0.5:
            txt = ("VOCÊ É LINDO", "MEU FILHO É LINDO", "QUE LINDO!")[k % 3]
        order = (k * 23) % 60                                              # they do not appear top to bottom
        vis = max(0.0, min(1.0, n - order))
        if vis <= 0:
            continue
        c.save()
        c.translate(tx, ty)
        c.rotate(rot)
        c.drawString(txt, 0, 0, font(sz, HAND), fill(0x5C3A6E, int(205 * a * vis)))
        c.restore()


def frase_f(lines, col=0x7B1E3A, size=104):
    """One big handwritten sentence on the wall, at most 740 wide; k 0..1 writes it letter by letter."""
    size *= min(1.0, 740 / max(font(size, HAND).measureText(x) for x in lines))
    def fn(c, k=1.0, under=0.0):
        tot = sum(len(x) for x in lines)
        left = k * tot
        for j, ln in enumerate(lines):
            m = int(max(0, min(len(ln), round(left))))
            left -= len(ln)
            f = font(size, HAND)
            x0, yy = -f.measureText(ln) / 2, (j - (len(lines) - 1) / 2) * size * 1.15
            if m:
                c.drawString(ln[:m], x0 + 4, yy + 5, f, fill(0xFFFFFF, 130))
                c.drawString(ln[:m], x0, yy, f, stroke(col, 5))
                c.drawString(ln[:m], x0, yy, f, fill(col))
        if under > 0.01:
            yy = (len(lines) - 1) / 2 * size * 1.15 + 40
            c.drawLine(-280, yy, -280 + 560 * under, yy - 10, stroke(col, 10))
    return _prop(fn)


@_prop
def cortina(c, open=0.0, ph=0.0):
    """A curtain on a rod, top centre at (x, y), 460 wide and 700 long; open 1 = pulled to the right."""
    c.drawLine(-270, 0, 270, 0, stroke(INK, 22))
    c.drawLine(-270, 0, 270, 0, stroke(0x8D6A48, 13))
    l = -230 + 330 * open
    n = 7
    w = (230 - l) / n
    for k in range(n):
        sway = 8 * math.sin(ph * 2 + k)
        shape(c, poly_path([(l + k * w, 0), (l + (k + 1) * w, 0), (l + (k + 1) * w + sway, 700), (l + k * w + sway, 700)]),
              0xE8879A if k % 2 else 0xD66A80, w=6)


@_prop
def tanque(c, ph=0.0):
    """Wash tub full of other people's clothes, with foam."""
    for xx in (-170, 130):
        shape(c, rrect_path(xx, -190, 40, 190, 6), 0x868E96, w=6)
    for k, col in enumerate((0xE03131, 0x4DABF7, 0xFFD43B, 0x69DB7C)):
        shape(c, ellipse_path(-130 + k * 88, -330 + 6 * math.sin(ph * 6 + k), 70, 40), col, w=6)
    for k in range(9):
        circle(c, -190 + k * 48, -318 + 10 * math.sin(ph * 5 + k * 2), 26 + (k * 7) % 14, 0xFFFFFF, w=4)
    shape(c, poly_path([(-250, -320), (250, -320), (200, -170), (-200, -170)]), 0xCED4DA, w=8, k=0.15)


@_prop
def varal(c, ph=0.0):
    """A clothesline full of washing across the frame."""
    p = skia.Path()
    p.moveTo(-800, -30)
    p.quadTo(0, 60, 800, -30)
    c.drawPath(p, stroke(0xF1F3F5, 7))
    for k, col in enumerate((0x4DABF7, 0xFFFFFF, 0xF783AC, 0xFFD43B, 0xFFFFFF, 0x69DB7C)):
        xx = -540 + k * 205
        yy = 25 - 40 * abs(xx / 800.0)
        c.save()
        c.translate(xx, yy)
        c.rotate(4 * math.sin(ph * 2 + k))
        if k % 2:
            shape(c, rrect_path(-75, 0, 150, 200, 6), col, w=6)
        else:
            shape(c, poly_path([(-90, 10), (-45, 0), (45, 0), (90, 10), (75, 70), (48, 60), (48, 170), (-48, 170), (-48, 60),
                                (-75, 70)]), col, w=6)
        c.restore()


@_prop
def sapato_furado(c, ph=0.0):
    """A worn-out shoe, close up, a toe wiggling through the hole."""
    p = skia.Path()
    p.moveTo(-260, 0)
    p.lineTo(-260, -190)
    p.cubicTo(-200, -230, -120, -220, -80, -190)
    p.cubicTo(20, -130, 240, -150, 270, -40)
    p.lineTo(270, 0)
    p.close()
    shape(c, p, 0x8D6A48, w=10, k=0.2)
    shape(c, rrect_path(-280, -12, 570, 44, 16), 0x4A3527, w=8)
    shape(c, ellipse_path(180, -72, 60, 42), 0x2A1D14, w=7)
    circle(c, 182 + 5 * math.sin(ph * 9), -72, 32, 0xF5C9A6, w=6)
    c.drawArc(skia.Rect.MakeLTRB(168, -98, 200, -66), 200, 120, False, stroke(0xC98B66, 5))
    for k in range(3):
        c.drawLine(-120 + k * 50, -195 + k * 18, -80 + k * 50, -150 + k * 12, stroke(0xF1F3F5, 9))
    shape(c, rrect_path(-210, -110, 80, 60, 4), 0x4DABF7, w=5)


@_prop
def prato_mesa(c, cheio=1.0):
    """A table with a single plate."""
    for xx in (-280, 250):
        shape(c, rrect_path(xx, -290, 30, 290, 5), 0x6B4A30, w=6)
    shape(c, rrect_path(-330, -330, 660, 46, 8), 0x8D6A48, w=7)
    shape(c, ellipse_path(0, -345, 140, 28), 0xFFFFFF, w=6)
    if cheio > 0.5:
        shape(c, ellipse_path(-30, -368, 74, 30), 0xFFF9DB, w=5)
        shape(c, ellipse_path(46, -362, 54, 26), 0x7A4A2A, w=5)


@_prop
def caixa_bebe(c, ph=0.0):
    """A cardboard box with a baby wrapped in a green blanket."""
    shape(c, poly_path([(-190, -170), (190, -170), (170, -120), (-170, -120)]), 0x8A6238, w=7)
    shape(c, ellipse_path(10, -170, 140, 66), 0x37B24D, w=7, k=0.15)
    k = 4 * math.sin(ph * 4)
    circle(c, -50, -225 + k, 58, 0xF5C9A6, w=7)
    c.drawPath(poly_path([(-75, -272 + k), (-58, -312 + k), (-48, -282 + k), (-30, -310 + k), (-24, -272 + k)]), fill(0x5A3A22))
    for sx in (-1, 1):
        c.drawArc(skia.Rect.MakeLTRB(-50 + sx * 24 - 12, -238 + k, -50 + sx * 24 + 12, -216 + k), 20, 140, False, stroke(INK, 5))
    c.drawCircle(-50, -200 + k, 8, fill(0xC92A2A))
    shape(c, poly_path([(-190, -150), (190, -150), (165, 0), (-165, 0)]), 0xC99255, w=8, k=0.15)
    for sx in (-1, 1):
        shape(c, poly_path([(sx * 190, -150), (sx * 265, -95), (sx * 255, -65), (sx * 180, -110)]), 0xD9A668, w=6)


def bebe_colo(c, x, y):
    """The same baby held in the arms."""
    shape(c, ellipse_path(x - 30, y - 10, 95, 55), 0x37B24D, w=6, k=0.12)
    circle(c, x + 45, y - 40, 40, 0xF5C9A6, w=6)
    c.drawPath(poly_path([(x + 25, y - 72), (x + 38, y - 104), (x + 46, y - 80), (x + 60, y - 100), (x + 66, y - 70)]),
               fill(0x5A3A22))
    for sx in (-1, 1):
        c.drawArc(skia.Rect.MakeLTRB(x + 45 + sx * 16 - 8, y - 48, x + 45 + sx * 16 + 8, y - 34), 20, 140, False, stroke(INK, 4))


@_prop
def manta(c):
    """The only blanket: patchwork, laid over someone lying in bed."""
    shape(c, rrect_path(-215, -215, 430, 200, 40), 0xB5651D, w=8)
    for k, col in enumerate((0xE8A33D, 0x7FA650, 0xC8553D, 0x4D7EA8, 0xE8C25A)):
        shape(c, rrect_path(-180 + k * 74, -180 + 62 * (k % 2), 62, 62, 4), col, w=4)


def cebola_mao(c, x, y):
    circle(c, x, y - 30, 48, 0xD6A2E8, w=6)
    for k in (-1, 0, 1):
        c.drawArc(skia.Rect.MakeLTRB(x - 20 - abs(k) * 14, y - 76, x + 20 + abs(k) * 14, y + 16), 90 if k < 0 else 270, 180,
                  False, stroke(0x9C5FB8, 4))
    c.drawLine(x, y - 78, x + 8, y - 112, stroke(0x69DB7C, 12))


# =========================================================================== who is new
def looks(L):
    """velho (soaked beggar) / velho_rico, vo_jovem + menina (30 years ago), pai_pesca / pai_sumido, avo, mae_alf."""
    VA.looks(L)

    def v(name, src, **kw):
        k = copy.copy(L[src])
        k.extras, k.fx = set(k.extras), dict(k.fx)
        for a, b in kw.items():
            setattr(k, a, b)
        L[name] = k
        return k

    v("velho", "beto_90", shirt=0x7A6A58, sleeve=0x7A6A58, pants=0x4A4038, shoes=0x4A3527, height=1.12, extras=set())
    v("velho_rico", "velho", shirt=0x7A1F2B, sleeve=0x7A1F2B, pants=0x22252B, shoes=0x111111, extras={"tie"})
    v("vo_jovem", "beto_30", shirt=0x4C6EF5, sleeve=0x4C6EF5, hair=0x3A2A1E, hair_style="short", height=1.25)
    v("bruna", "leticia", hair=0x1A120C, hair_style="pony", shirt=0x9B5DE5, pants=0x9B5DE5, dress=0x9B5DE5, eyes=0x2E5E9E)
    v("vo_50", "beto_50", shirt=0x4C6EF5, sleeve=0x4C6EF5, extras=set(), height=1.2)
    v("beto_festa", "beto", shirt=0xFFFFFF, sleeve=0xFFFFFF, extras={"tie"})
    v("menina", "bruna", hair=L["mae_beto"].hair, shirt=0x4DABF7, sleeve=0x4DABF7, dress=0x4DABF7, pants=0xF5C9A6, height=0.72)
    v("pai_pesca", "beto_20", shirt=0xF59F00, sleeve=0xF59F00, pants=0x2B4C7E, shoes=0x4A3527, height=1.25)
    v("pai_sumido", "beto_30", shirt=0xA9B4BE, sleeve=0xA9B4BE, pants=0x5C6770, height=1.25)
    v("beto_crianca", "beto", height=0.78)
    v("mae_alf", "mae_beto", hair=0x1A120C, shirt=0xE64980, sleeve=0xE64980, dress=0xE64980)
    v("prefeito", "homem", shirt=0x22252B, sleeve=0x22252B, pants=0x22252B, width=1.25, extras={"mustache", "tie"})
    v("irmao", "homem", hair=0x1A120C, shirt=0x4C6EF5, sleeve=0x4C6EF5)
    return L


@_prop
def contador(c, v=0.0):
    """How many doors were knocked on."""
    shape(c, rrect_path(-250, -110, 500, 200, 40), 0x221A20, w=8)
    text(c, "%d" % round(v), 0, 25, 130, GOLD, name="Montserrat-900.ttf")
    text(c, "CASAS", 0, 72, 40, 0xFFFFFF, name="Montserrat-900.ttf")


def lei_mao(c, x, y):
    shape(c, rrect_path(x - 95, y - 210, 190, 220, 8), 0xFFF8E1, w=6)
    text(c, "REGRA", x, y - 160, 42, 0xE03131, name="Montserrat-900.ttf")
    for k in range(4):
        c.drawLine(x - 70, y - 125 + k * 26, x + 70 - 30 * (k % 2), y - 125 + k * 26, stroke(0x868E96, 7))
    circle(c, x + 55, y - 18, 17, 0xE03131, w=4)
