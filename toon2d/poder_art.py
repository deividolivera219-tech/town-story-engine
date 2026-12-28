"""Art for 'Nessa cidade, todo mundo ganhava um superpoder aos 13 anos!': the birthday cake with the '13' candles
(lit or blown out), the school wall Alfredo smashes, a lifted car, the king's crown and the floor backpack he
can't lift. Original art."""
import math

import skia

from . import alfredo_art as AL
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


def bolo13(c, x, y, s=1.0, lit=1.0, ph=0.0):
    """Birthday cake on a little table, two candles; lit 0 = blown out (a wisp of smoke instead)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-200, -260, 400, 30, 8), 0xFFFFFF, w=6)                  # table cloth
    for sd in (-1, 1):
        shape(c, rrect_path(sd * 160 - 14, -232, 28, 232, 6), 0x8B5A3C, w=5)
    shape(c, rrect_path(-150, -390, 300, 130, 20), 0xFFC9DE, w=6)
    shape(c, rrect_path(-150, -410, 300, 50, 20), 0xFFFFFF, w=6, k=0.0)
    for k in range(5):
        circle(c, -110 + k * 55, -330, 10, (0xE2453C, 0x4DABF7, 0xF2C230, 0x51CF66, 0xB46BFF)[k], w=0)
    for dx, d in ((-40, "1"), (40, "3")):                                       # number candles
        shape(c, rrect_path(dx - 26, -520, 52, 110, 10), 0x7048E8, w=5)
        text(c, d, dx, -446, 60, 0xFFFFFF, name=FONT)
        c.drawLine(dx, -520, dx, -545, stroke(INK, 5))
        if lit > 0.5:
            f = 1 + 0.18 * math.sin(ph * 20 + dx)
            c.drawCircle(dx, -570, 34 * f, fill(0xFFE58A, 90))
            c.drawPath(poly_path([(dx - 13, -548), (dx, -548 - 44 * f), (dx + 13, -548)], smooth=True),
                       fill(0xFFA94D))
        else:
            for k in range(3):
                c.drawCircle(dx + math.sin(ph * 6 + k) * 10, -560 - k * 28, 9 + k * 4, fill(0xCED4DA, 150 - k * 40))
    c.restore()


def muro(c, x, y, s=1.0, fall=0.0):
    """A school brick wall; fall 0..1: it bursts outwards and the bricks tumble."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    W, H = 760, 900
    u = max(0.0, min(1.0, fall))
    for row in range(int(H / 60)):
        off = 0 if row % 2 else 50
        for col in range(-1, int(W / 100) + 1):
            bx, by = -W / 2 + col * 100 + off, -H + row * 60
            if bx > W / 2 or bx + 96 < -W / 2:
                continue
            k = row * 13 + col * 7
            dx = ((k * 37) % 320 - 160) + (bx + 48) * 0.8
            dy = (k * 53) % 300 - 450
            rot = (k * 29) % 180 - 90
            px = bx + 48 + dx * u
            py = min(by + 28 + dy * u + 1600 * u * u, -30)
            c.save()
            c.translate(px, py)
            c.rotate(rot * u)
            shape(c, rrect_path(-48, -27, 96, 54, 6), 0xC8553D if (row + col) % 3 else 0xB4442F, w=4)
            c.restore()
    if u < 0.02:
        shape(c, rrect_path(-W / 2 - 10, -H - 30, W + 20, 40, 8), 0xE9ECEF, w=5)
    c.restore()


def carro(c, x, y, s=1.0, tilt=0.0, color=0xE2453C):
    AL.carro(c, x, y, s, color, tilt)


def coroa(c, x, y, s=1.0):
    """A gold crown (put it over a head)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-80, 0), (-90, -90), (-45, -40), (0, -110), (45, -40), (90, -90), (80, 0)]), 0xF2C230, w=6)
    for gx, col in ((-45, 0xE2453C), (0, 0x4DABF7), (45, 0x51CF66)):
        circle(c, gx, -24, 12, col, w=3)
    c.restore()


def mochila(c, x, y, s=1.0, lift=0.0):
    """A school backpack on the floor (feet at y); lift wobbles it a few pixels."""
    c.save()
    c.translate(x, y - abs(math.sin(lift * 30)) * 8 * lift)
    c.scale(s, s)
    c.drawArc(skia.Rect.MakeLTRB(-45, -230, 45, -150), 180, 180, False, stroke(INK, 9))
    shape(c, rrect_path(-95, -200, 190, 200, 34), 0x1C7ED6, w=6)
    shape(c, rrect_path(-65, -90, 130, 70, 16), 0x4DABF7, w=4)
    c.restore()


def hold_mochila(c, x, y):
    mochila(c, x, y + 190, 0.8)
