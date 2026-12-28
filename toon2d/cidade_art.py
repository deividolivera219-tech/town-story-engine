"""Art for ligacao (the call from the future), prato (the nine o'clock monster) and onibus (the black bus): telephone,
goat, plates, lunch box, notice board, the bus, the giant workshop with its robot and rocket, letters that dance."""
import copy
import math

import skia

from . import vergonha as VG
from . import scenes as S
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text

BOLD = "Montserrat-900.ttf"


# =========================================================================== scenes
def _workshop(c):
    """The giant workshop: high steel roof, warm lamps, gears on the wall, shelves full of parts."""
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0xFFD8A8, 0xFFF3BF)
    for x in range(-200, 1500, 300):
        c.drawLine(x, -800, x, S.FLOOR, stroke(0xE8A45C, 16))
        c.drawLine(x, 230, x + 150, 60, stroke(0xE8A45C, 12))
        c.drawLine(x + 150, 60, x + 300, 230, stroke(0xE8A45C, 12))
    c.drawLine(S.X0, 230, S.X1, 230, stroke(0xD9893B, 20))
    for x in (150, 540, 930):
        c.drawLine(x, 230, x, 350, stroke(INK, 7))
        for r, a in ((230, 45), (140, 70)):
            c.drawCircle(x, 410, r, fill(0xFFF9DB, a))
        shape(c, poly_path([(x - 70, 410), (x - 25, 345), (x + 25, 345), (x + 70, 410)]), 0x2B8A3E, w=6)
    for gx, gy, r, col in ((90, 730, 120, 0x74C0FC), (290, 860, 80, 0xFF8787), (900, 760, 130, 0xFFD43B), (1050, 930, 75, 0x69DB7C)):
        for k in range(10):
            a = k * math.pi / 5
            c.drawLine(gx, gy, gx + math.cos(a) * r * 1.2, gy + math.sin(a) * r * 1.2, stroke(INK, 40))
            c.drawLine(gx, gy, gx + math.cos(a) * r * 1.16, gy + math.sin(a) * r * 1.16, stroke(col, 26))
        circle(c, gx, gy, r, col, w=7)
        circle(c, gx, gy, r * 0.35, 0xFFF3BF, w=6)
    shape(c, rrect_path(S.X0, 1120, S.X1 - S.X0, 36, 4), 0x9C6B3F, w=6)
    for k, x in enumerate(range(-160, 1300, 130)):
        col = (0xE03131, 0x4DABF7, 0x37B24D, 0xF59F00, 0x9B5DE5)[k % 5]
        shape(c, rrect_path(x, 1120 - 70 - 20 * (k % 3), 90, 70 + 20 * (k % 3), 8), col, w=5)
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 2400, 0xADB5BD, 0x868E96)
    c.drawLine(S.X0, S.FLOOR - 40, S.X1, S.FLOOR - 40, stroke(INK, 7))


def _black_bus(c):
    """Inside the black bus at night: dark seats, no windows, one weak lamp."""
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0x14121C, 0x2B2838)
    for x in range(-260, 1400, 330):
        shape(c, rrect_path(x, 420, 270, 300, 26), 0x1E1C28, w=7)
        c.drawLine(x + 30, 460, x + 110, 690, stroke(0x353246, 8))
    for r, a in ((640, 24), (420, 34), (220, 55)):
        c.drawCircle(540, 330, r, fill(0xFFD98A, a))
    circle(c, 540, 330, 34, 0xFFF3BF, w=6)
    for x in range(-250, 1400, 280):
        shape(c, rrect_path(x, 960, 220, 330, 44), 0x3B3650, w=8, k=0.15)
        shape(c, rrect_path(x - 10, 1240, 240, 130, 30), 0x322E45, w=8)
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 2400, 0x25222F, 0x131119)
    c.drawLine(S.X0, S.FLOOR - 40, S.X1, S.FLOOR - 40, stroke(INK, 7))


def _exam_room(c):
    """The classroom, with PROVA FINAL on the board."""
    VG.classroom(c)
    c.drawRect(skia.Rect.MakeLTRB(165, 380, 915, 640), fill(0x2F5D45))
    text(c, "PROVA FINAL", 540, 530, 92, 0xF2F2F2)


S.SCENES.update(oficina=_workshop, onibus_preto=_black_bus, sala_prova=_exam_room)


# =========================================================================== the call
@_prop
def telefone(c, ring=0.0, ph=0.0, fora=0.0, mesa=1.0):
    """Old red telephone on a small table; ring 1 = it jumps, fora 1 = the handset is off the hook."""
    if mesa > 0.5:
        for xx in (-130, 110):
            shape(c, rrect_path(xx, -330, 22, 330, 5), 0x7A5230, w=6)
        shape(c, rrect_path(-175, -365, 350, 40, 8), 0xA9713F, w=7)
        c.translate(0, -365)
    if ring > 0.5:
        c.translate(7 * math.sin(ph * 70), -10 * abs(math.sin(ph * 40)))
        for sd in (-1, 1):
            for k in range(3):
                r = 150 + 38 * k + 14 * math.sin(ph * 22)
                a0 = -50 if sd > 0 else 180 - 10
                c.drawArc(skia.Rect.MakeLTRB(-r, -90 - r, r, -90 + r), a0, 60, False, stroke(0xFFD43B, 11))
    shape(c, poly_path([(-120, 0), (120, 0), (78, -130), (-78, -130)]), 0xE03131, w=8, k=0.18)
    circle(c, 0, -58, 44, 0xFFF5F5, w=6)
    for k in range(8):
        a = k * math.pi / 4
        c.drawCircle(math.cos(a) * 29, -58 + math.sin(a) * 29, 6, fill(INK))
    if fora < 0.5:
        fone(c, 0, -140, 0)


def fone(c, x, y, rot):
    """The red handset."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    shape(c, rrect_path(-120, -34, 240, 36, 18), 0xC92A2A, w=7)
    for sd in (-1, 1):
        shape(c, rrect_path(sd * 98 - 34, -26, 68, 54, 16), 0xE03131, w=7)
    c.restore()


def fone_mao(c, x, y):
    fone(c, x + 6, y - 20, -78)


@_prop
def cabra(c, ph=0.0):
    """The baker's goat, chewing."""
    for xx in (-95, -45, 50, 95):
        shape(c, rrect_path(xx - 13, -120, 26, 120, 8), 0xF1F3F5, w=6)
        c.drawRect(skia.Rect.MakeLTRB(xx - 12, -18, xx + 12, -2), fill(0x495057))
    shape(c, ellipse_path(0, -170, 150, 85), 0xF8F9FA, w=7)
    shape(c, poly_path([(-140, -200), (-190, -250), (-150, -235)]), 0xF8F9FA, w=6)
    shape(c, poly_path([(80, -200), (130, -320), (200, -300), (150, -170)]), 0xF8F9FA, w=7)
    for dx in (0, 34):
        shape(c, poly_path([(140 + dx, -370), (105 + dx, -470), (170 + dx, -380)], smooth=False), 0xC9A66B, w=6)
    shape(c, ellipse_path(178, -330, 72, 55), 0xF8F9FA, w=7)
    shape(c, ellipse_path(232, -312 + 6 * math.sin(ph * 14), 38, 28), 0xFFC9C9, w=6)
    shape(c, poly_path([(195, -285), (228, -285), (208, -215)]), 0xDEE2E6, w=5)
    shape(c, ellipse_path(108, -345, 38, 16), 0xDEE2E6, w=5)
    circle(c, 178, -348, 17, 0xFFFFFF, w=4)
    c.drawRect(skia.Rect.MakeLTRB(168, -352, 190, -344), fill(INK))


def carta_mao(c, x, y):
    x += 45
    shape(c, rrect_path(x - 115, y - 170, 230, 170, 8), 0xFFF8E1, w=6)
    text(c, "HOJE É A SUA", x, y - 105, 27, INK, name=BOLD)
    text(c, "VEZ DE LIGAR", x, y - 65, 27, 0xE03131, name=BOLD)
    c.drawLine(x - 70, y - 35, x + 70, y - 35, stroke(0xADB5BD, 6))


@_prop
def linha(c, ph=0.0, voz=0.0):
    """The sound of the call: a line that is almost flat (breathing); voz 1 = a voice comes through."""
    pts = []
    for k in range(121):
        u = k / 120.0
        env = math.sin(math.pi * u)
        y = math.sin(u * 26 + ph * 5) * 12 * env * (0.6 + 0.4 * math.sin(ph * 2.2))
        y += voz * math.sin(u * 75 + ph * 26) * 130 * env * abs(math.sin(u * 11 + ph * 7))
        pts.append((-460 + 920 * u, y))
    p = poly_path(pts, close=False)
    c.drawPath(p, stroke(INK, 22))
    c.drawPath(p, stroke(0xFFD43B if voz > 0.4 else 0x74C0FC, 11))


# =========================================================================== the plates
@_prop
def prato(c, kind=0.0, ph=0.0):
    """A plate on the ground: 0 empty, 1 rice, 2 rice, beans and egg, 3 cake, 4 broccoli, 5 steak."""
    k = int(kind)
    shape(c, ellipse_path(0, -20, 130, 32), 0xFFFFFF, w=7)
    shape(c, ellipse_path(0, -24, 88, 18), 0xE9ECEF, w=4)
    if k in (1, 2):
        shape(c, poly_path([(-80, -28), (-50, -85), (10, -98), (62, -72), (82, -28)], smooth=True), 0xFFFDF5, w=6)
        for dx, dy in ((-40, -60), (0, -78), (35, -58), (-12, -45), (50, -40)):
            c.drawLine(dx, dy, dx + 10, dy - 4, stroke(0xCED4DA, 5))
    if k == 2:
        shape(c, ellipse_path(58, -42, 46, 24), 0x7A3E1D, w=5)
        shape(c, ellipse_path(-28, -88, 46, 20), 0xFFFFFF, w=5)
        circle(c, -28, -94, 15, 0xFFC107, w=4)
    if k == 3:
        shape(c, rrect_path(-95, -150, 190, 125, 16), 0x8B4A2B, w=7)
        shape(c, rrect_path(-100, -165, 200, 48, 20), 0xFFC9DE, w=6)
        circle(c, 0, -180, 18, 0xE03131, w=5)
    if k == 4:
        for dx in (-45, 45):
            shape(c, rrect_path(dx - 12, -80, 24, 55, 8), 0x8CE99A, w=5)
            for ex, ey in ((-24, -90), (24, -90), (0, -115)):
                circle(c, dx + ex, ey, 28, 0x2F9E44, w=5)
    if k == 5:
        shape(c, poly_path([(-80, -30), (-45, -75), (50, -72), (88, -38), (40, -18), (-50, -16)], smooth=True), 0xB0412E, w=6)
        c.drawLine(-30, -52, 40, -50, stroke(0xF4D3A8, 9))
    if k in (1, 2, 5):
        for j in (-1, 0, 1):
            yy = -120 - 30 * ((ph * 0.8 + j * 0.3) % 1.0)
            c.drawArc(skia.Rect.MakeLTRB(j * 45 - 12, yy - 40, j * 45 + 12, yy), 90, 180, False, stroke(0xFFFFFF, 6, 130))


def _held(kind):
    return lambda c, x, y: prato(c, x, y + 10, s=0.8, kind=kind)


arroz_mao, vazio_mao = _held(1.0), _held(0.0)


def marmita_mao(c, x, y):
    """An empty tin lunch box, open."""
    shape(c, poly_path([(x - 85, y - 45), (x + 85, y - 45), (x + 66, y + 28), (x - 66, y + 28)]), 0xCED4DA, w=7)
    shape(c, ellipse_path(x, y - 45, 86, 19), 0x868E96, w=6)


def lanterna_mao(c, x, y):
    """Torch pointing sideways (to +x)."""
    c.drawPath(poly_path([(x + 60, y - 32), (x + 60, y + 12), (x + 620, y + 160), (x + 620, y - 240)]), fill(0xFFF4C0, 95))
    shape(c, rrect_path(x - 45, y - 28, 85, 36, 8), 0x2F3442, w=5)
    shape(c, poly_path([(x + 35, y - 28), (x + 66, y - 42), (x + 66, y + 22), (x + 35, y + 8)]), 0xF59F00, w=5)


@_prop
def placa_regra(c, l1="", l2=""):
    """A town notice on a post."""
    shape(c, rrect_path(-16, -420, 32, 420, 6), 0x7A5230, w=6)
    shape(c, rrect_path(-230, -640, 460, 240, 14), 0xFFF3BF, w=8)
    text(c, l1, 0, -545, 78, 0xE03131, name=BOLD)
    text(c, l2, 0, -450, 44, INK, name=BOLD)


# =========================================================================== the bus
@_prop
def onibus(c, open=0.0, ph=0.0, eyes=1.0):
    """The black bus, facing left; open 0..1 folds the door at the front."""
    c.translate(0, 4 * math.sin(ph * 30))
    c.drawOval(skia.Rect.MakeLTRB(-560, -25, 560, 25), fill(0x000000, 90))
    shape(c, rrect_path(-540, -560, 1080, 500, 60), 0x1B1A22, w=10, k=0.25)
    c.drawRect(skia.Rect.MakeLTRB(-530, -190, 530, -172), fill(0x35323F))
    for x in range(-180, 400, 160):
        shape(c, rrect_path(x, -480, 130, 150, 18), 0x0B0A10, w=6)
        c.drawLine(x + 22, -450, x + 52, -360, stroke(0x3B3947, 7))
    shape(c, rrect_path(-430, -490, 210, 430, 12), 0x05050A, w=8)
    w = 98 * (1 - 0.78 * open)
    for x0 in (-426, -224 - w):
        shape(c, rrect_path(x0, -486, w, 422, 8), 0x2B2935, w=6)
    if eyes > 0.02:
        for r, a in ((130, 50), (70, 110)):
            c.drawCircle(-520, -150, r, fill(0xFFE066, int(a * eyes)))
        c.drawPath(poly_path([(-540, -175), (-540, -125), (-980, 0), (-980, -260)]), fill(0xFFE066, int(60 * eyes)))
        circle(c, -520, -150, 30, 0xFFF3BF, w=6)
    for wx in (-160, 380):
        circle(c, wx, -55, 72, 0x0B0A10, w=8)
        circle(c, wx, -55, 32, 0x868E96, w=6)


@_prop
def robo(c, ph=0.0, wave=0.0):
    """A friendly robot built in the workshop."""
    for sd in (-1, 1):
        shape(c, rrect_path(sd * 60 - 30, -140, 60, 140, 12), 0x868E96, w=7)
    a = math.sin(ph * 9) * 24 * wave
    for sd in (-1, 1):
        c.save()
        c.translate(sd * 150, -400)
        c.rotate(sd * (-140 + a) if sd > 0 and wave > 0.5 else sd * -8)
        shape(c, rrect_path(-26, 0, 52, 210, 24), 0xADB5BD, w=7)
        circle(c, 0, 215, 36, 0xF59F00, w=7)
        c.restore()
    shape(c, rrect_path(-150, -440, 300, 310, 34), 0x4DABF7, w=8, k=0.18)
    circle(c, 0, -290, 52, 0xFFD43B, w=7)
    c.drawLine(0, -700, 0, -770, stroke(INK, 9))
    circle(c, 0, -780, 22, 0xE03131, w=6)
    shape(c, rrect_path(-125, -700, 250, 230, 44), 0xDEE2E6, w=8, k=0.12)
    shape(c, rrect_path(-95, -665, 190, 130, 28), 0x212529, w=6)
    for sd in (-1, 1):
        c.drawCircle(sd * 42, -610, 20, fill(0x63E6BE))
    c.drawArc(skia.Rect.MakeLTRB(-35, -600, 35, -555), 20, 140, False, stroke(0x63E6BE, 8))


@_prop
def foguete(c, ph=0.0, fogo=0.0):
    """A rocket under construction; fogo 1 = engine test."""
    if fogo > 0.5:
        h = 150 + 40 * math.sin(ph * 40)
        shape(c, poly_path([(-65, -70), (65, -70), (0, h - 40)]), 0xFF922B, w=6)
        shape(c, poly_path([(-32, -70), (32, -70), (0, h - 100)]), 0xFFE066, w=0)
    for sd in (-1, 1):
        shape(c, poly_path([(sd * 95, -330), (sd * 215, -60), (sd * 90, -110)]), 0xE03131, w=8)
    shape(c, poly_path([(-110, -80), (110, -80), (125, -420), (75, -700), (0, -830), (-75, -700), (-125, -420)], smooth=False),
          0xF8F9FA, w=9, k=0.15)
    shape(c, poly_path([(-75, -700), (0, -830), (75, -700)]), 0xE03131, w=8)
    circle(c, 0, -520, 58, 0x74C0FC, w=9)
    c.drawRect(skia.Rect.MakeLTRB(-117, -270, 117, -235), fill(0xE03131))


@_prop
def carro_voador(c, ph=0.0):
    """Beto's flying car, patched together; people stand behind it (its body hides their legs)."""
    c.rotate(3 * math.sin(ph * 4))
    for sd in (-1, 1):
        h = 70 + 22 * math.sin(ph * 45 + sd)
        shape(c, poly_path([(sd * 150 - 34, 5), (sd * 150 + 34, 5), (sd * 150, 5 + h)]), 0x4DABF7, w=5)
        shape(c, poly_path([(sd * 230, -110), (sd * 400, -175), (sd * 390, -110), (sd * 240, -60)]), 0xFFD43B, w=7)
    shape(c, rrect_path(-260, -170, 520, 160, 60), 0x37B24D, w=9, k=0.18)
    shape(c, rrect_path(-70, -140, 110, 80, 8), 0xE8A33D, w=5)
    for dx, dy in ((-55, -125), (25, -125), (-55, -75), (25, -75)):
        c.drawCircle(dx, dy, 6, fill(INK))
    for sd in (-1, 1):
        circle(c, sd * 215, -105, 26, 0xFFF3BF, w=6)
        shape(c, rrect_path(sd * 150 - 44, -30, 88, 42, 12), 0x868E96, w=6)


@_prop
def letras(c, ph=0.0, a=1.0):
    """The words on the page will not stay still."""
    for k, ch in enumerate("BDPQEALRTSMOBDPQ"):
        x = -400 + 115 * (k % 8) + 38 * math.sin(ph * 3 + k * 1.7)
        y = -90 + 200 * (k // 8) + 55 * math.sin(ph * 4 + k * 2.3)
        c.save()
        c.translate(x, y)
        c.rotate(38 * math.sin(ph * 3.4 + k))
        if k % 3 == 0:
            c.scale(-1, 1)
        text(c, ch, 0, 0, 104, (0xE03131, 0x1C7ED6, 0xF59F00, 0x2F9E44)[k % 4], name=BOLD, outline=12, ink=0xFFFFFF)
        c.restore()


@_prop
def ventilador(c, ph=0.0, on=1.0):
    shape(c, rrect_path(-85, -30, 170, 30, 12), 0x495057, w=6)
    shape(c, rrect_path(-13, -190, 26, 170, 6), 0xADB5BD, w=6)
    circle(c, 0, -290, 122, 0xE7F5FF, w=8)
    for k in range(4):
        c.save()
        c.translate(0, -290)
        c.rotate(90 * k + ph * 900 * on)
        shape(c, ellipse_path(52, 0, 46, 24), 0x4DABF7, w=5)
        c.restore()
    circle(c, 0, -290, 22, 0xE03131, w=6)


@_prop
def radio(c, ph=0.0):
    shape(c, rrect_path(-160, -190, 320, 190, 24), 0xB5651D, w=8, k=0.15)
    c.drawLine(100, -190, 180, -300, stroke(INK, 9))
    circle(c, -80, -95, 60 + 4 * math.sin(ph * 25), 0x343A40, w=7)
    circle(c, -80, -95, 24, 0xADB5BD, w=5)
    shape(c, rrect_path(10, -160, 125, 50, 8), 0xFFF3BF, w=5)
    for dx in (40, 105):
        circle(c, dx, -60, 22, 0xF1F3F5, w=6)


def chave_mao(c, x, y):
    """A spanner."""
    c.drawLine(x, y + 20, x + 8, y - 120, stroke(INK, 34))
    c.drawLine(x, y + 20, x + 8, y - 120, stroke(0xADB5BD, 20))
    circle(c, x + 10, y - 145, 38, 0xADB5BD, w=7)
    c.drawRect(skia.Rect.MakeLTRB(x - 6, y - 192, x + 26, y - 142), fill(0xFFF0C2))


def envelope_mao(c, x, y):
    shape(c, rrect_path(x - 105, y - 200, 210, 230, 6), 0xFFFDF5, w=6)
    text(c, "BETO", x, y - 130, 48, INK, name=BOLD)
    text(c, "0", x, y - 10, 118, 0xE03131, name=BOLD)


def envelope_fechado(c, x, y):
    shape(c, rrect_path(x - 125, y - 150, 250, 170, 6), 0xF3DFA8, w=6)
    c.drawPath(poly_path([(x - 122, y - 148), (x, y - 50), (x + 122, y - 148)], close=False), stroke(INK, 6))
    circle(c, x, y - 56, 20, 0xC92A2A, w=5)


def nota_mao(txt, col):
    def g(c, x, y):
        shape(c, rrect_path(x - 80, y - 190, 160, 200, 6), 0xFFFDF5, w=6)
        text(c, txt, x, y - 60, 92, col, name=BOLD)
    return g


zero_mao, dez_mao = nota_mao("0", 0xE03131), nota_mao("10", 0x2F9E44)


def mala_mao(c, x, y):
    """A small suitcase, tied with a gift bow."""
    c.drawArc(skia.Rect.MakeLTRB(x - 32, y - 28, x + 32, y + 36), 180, 180, False, stroke(INK, 14))
    shape(c, rrect_path(x - 95, y + 4, 190, 135, 14), 0x9C6B3F, w=7)
    c.drawRect(skia.Rect.MakeLTRB(x - 12, y + 8, x + 12, y + 135), fill(0xE03131))
    for sd in (-1, 1):
        shape(c, ellipse_path(x + sd * 25, y + 4, 25, 16), 0xE03131, w=5)


def caixa_cereal_mao(c, x, y):
    shape(c, rrect_path(x - 75, y - 200, 150, 210, 8), 0xF59F00, w=6)
    text(c, "CEREAL", x, y - 145, 33, 0xFFFFFF, name=BOLD)
    circle(c, x, y - 70, 40, 0xFFF3BF, w=5)
    for k in range(3):
        c.drawLine(x - 50, y - 18 + 9 * k, x + 50, y - 18 + 9 * k, stroke(INK, 3))


def looks(L):
    """Adds the people these three stories need: Beto at 20 and 30, the inventor who drives the bus, grease-stained friends."""
    def v(name, src, **kw):
        k = copy.copy(L[src])
        k.extras, k.fx = set(k.extras), dict(k.fx)
        for a, b in kw.items():
            setattr(k, a, b)
        L[name] = k

    v("beto20", "beto_20", shirt=0x37B24D, sleeve=0x37B24D, extras=set(), height=1.2)
    v("beto30", "beto_30", shirt=0x2B8A3E, sleeve=0x2B8A3E, pants=0x343A40, extras=set(), height=1.22)
    v("inventor", "beto_90", shirt=0x364FC7, sleeve=0x364FC7, pants=0x22252B, shoes=0x111111, extras=set(), height=1.18)
    v("motorista", "policial", shirt=0x15151C, sleeve=0x15151C, pants=0x15151C, height=1.18)
    v("pai_alf", "alfredo", hair=0x868E96, height=1.12)
    return L


def quepe(c, x, hy):
    """The driver's black cap, pulled down (pose 'over')."""
    top = hy - 60
    shape(c, poly_path([(-108, top - 40), (108, top - 40), (92, top + 22), (-92, top + 22)], smooth=False), 0x1B1A22, w=7)
    shape(c, rrect_path(-112, top + 8, 224, 30, 14), 0x35323F, w=6)
    circle(c, 0, top - 12, 15, 0xFFD43B, w=4)


def quepe_mao(c, x, y):
    c.save()
    c.translate(x, y + 60)
    quepe(c, 0, 0)
    c.restore()
