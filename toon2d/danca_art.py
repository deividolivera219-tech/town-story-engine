"""Art for 'Nessa cidade, o monstro escolhia quem dançava primeiro!': the dance monster (it can point, roar, shiver
with fear and hide its eyes behind its paws), its cave on the hill and the 'bad dance class' sign. Original art."""
import math

import skia

from . import monstro as MO
from . import pais_art as PI
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"
FUR = 0x2A1F44


def monstro(c, x, y, s=1.0, flip=1, eyes=1.0, mouth=0.0, arm=0.0, cover=0.0, breathe=0.0, shiver=0.0):
    """The monster (feet at x, y). flip=-1 mirrors it so its pointing arm (arm 0.5) reaches left; cover 1 = paws
    over the eyes; shiver shakes it."""
    dx = math.sin(breathe * 60) * 12 * shiver
    c.save()
    c.translate(x + dx, y)
    c.scale(flip, 1)
    MO.monstro(c, 0, 0, s, eyes=eyes, mouth=mouth, arm=arm, breathe=breathe)
    if cover > 0.01:
        hy = (-930 + math.sin(breathe * 5) * 10) * s
        for sd in (-1, 1):
            px = sd * 78 * s
            py = hy - 20 * s + (1 - cover) * 600 * s
            c.drawLine(sd * 220 * s, -760 * s, px, py + 40 * s, stroke(FUR, 120 * s))
            c.drawLine(sd * 220 * s, -760 * s, px, py + 40 * s, stroke(FUR, 120 * s))
            circle(c, px, py, 85 * s, FUR, w=7)
            for k in range(3):
                kx = px + (k - 1) * 40 * s
                c.drawPath(poly_path([(kx - 10 * s, py - 70 * s), (kx, py - 120 * s), (kx + 10 * s, py - 70 * s)]),
                           fill(0xEDE4D0))
    c.restore()


def caverna(c, x, y, s=1.0):
    """A dark cave mouth in a rocky hill (bottom centre at x, y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-900, 0), (-700, -520), (-380, -820), (0, -940), (420, -800), (760, -500), (900, 0)],
                       smooth=True), 0x4A4E5C, w=8)
    for (rx, ry, rr) in ((-560, -300, 70), (520, -380, 60), (-260, -700, 50), (300, -700, 45), (640, -150, 55)):
        circle(c, rx, ry, rr, 0x5E6372, w=5)
    p = skia.Path()
    p.moveTo(-330, 0)
    p.cubicTo(-330, -620, 330, -620, 330, 0)
    p.close()
    shape(c, p, 0x0A0812, w=8)
    for sd in (-1, 1):
        circle(c, sd * 60, -300, 14, 0xD4FF3A, w=0)
    c.restore()


def cartaz(c, x, y):
    PI.cartaz_f(["AULA DE", "DANÇA RUIM"], 0xFFF3BF, 0xC92A2A, stick=70)(c, x, y)
