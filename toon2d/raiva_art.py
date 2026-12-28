"""Art for 'Beto ficou com tanta raiva que acabou subindo até o infinito!': the law sign, a fruit stall whose
shutter slams down, the RAIVA meter, the 'infinito' sky (a glowing spiral among stars)."""
import math
import random

import skia

from . import scenes as S
from . import engine as E
from . import vingadores as V
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"
X0, X1 = -700, 1780


def placa_f(l1, l2):
    """Street sign on a pole with two lines of text."""
    def fn(c, x, y, s=1.0):
        c.save()
        c.translate(x, y)
        c.scale(s, s)
        shape(c, rrect_path(-16, -900, 32, 900, 8), 0x6B6B6B, w=5)
        shape(c, rrect_path(-330, -1120, 660, 300, 24), 0xFFFFFF, w=9)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-305, -1095, 305, -845), 16, 16), stroke(0xE2453C, 12))
        text(c, l1, 0, -1010, 60, 0xE2453C, name=FONT)
        text(c, l2, 0, -910, 60, INK, name=FONT)
        c.restore()
    return fn


def barraca(c, x, y, s=1.0, close=0.0):
    """Fruit stall with a striped awning; close 0..1 brings the metal shutter down."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-340, -360, 680, 360, 10), 0x8B5A3C, w=7, k=0.1)     # counter
    for k, cc in enumerate((0xFF6B6B, 0xFFD43B, 0x8CE07A, 0xFFA94D, 0xF783AC)):
        for j in range(3):
            circle(c, -270 + k * 130 + j * 34, -380 - (j % 2) * 24, 26, cc, w=4)
    for px in (-330, 310):
        shape(c, rrect_path(px, -900, 20, 540, 6), 0x6B6B6B, w=4)
    for k in range(7):                                                           # awning
        shape(c, poly_path([(-360 + k * 103, -960), (-257 + k * 103, -960), (-257 + k * 103, -880),
                            (-360 + k * 103, -880)]), 0xE2453C if k % 2 == 0 else 0xFFFFFF, w=5)
    shape(c, rrect_path(-200, -1040, 400, 80, 14), 0xFFFFFF, w=6)
    text(c, "FRUTAS", 0, -982, 48, 0x2F9E44, name=FONT)
    if close > 0.01:
        h = 880 * close
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-350, -880, 350, -880 + h))
        shape(c, rrect_path(-350, -880, 700, 880, 6), 0xADB5BD, w=7)
        for j in range(22):
            c.drawLine(-350, -860 + j * 40, 350, -860 + j * 40, stroke(0x868E96, 5))
        c.restore()
        if close > 0.95:
            shape(c, rrect_path(-170, -560, 340, 110, 12), 0xFFFFFF, w=6)
            text(c, "FECHADO", 0, -488, 52, 0xE2453C, name=FONT)
    c.restore()


def medidor(t0, t1, title, label, fill_=1.0, maxed=False, y=1290):
    """On-screen meter (RAIVA / ALTURA) that fills up; red and shaking when maxed."""
    def fn(c, t):
        k = V._pop(t, t0)
        u = min(1.0, max(0.0, (t - t0) / 0.6))
        sh = math.sin(t * 50) * 6 if maxed else 0
        c.save()
        c.translate(540 + sh, y)
        c.scale(k, k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-420, -95, 420, 95), 30, 30), fill(0x1A1A2E, 220))
        text(c, title, -230, -22, 44, 0xFFFFFF, name=FONT)
        text(c, label, 230, -18, 54, 0xFF4D4F if maxed else 0xFFD43B, name=FONT)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-380, 20, 380, 62), 20, 20), fill(0x495057))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-380, 20, -380 + 760 * fill_ * u, 62), 20, 20),
                    fill(0xFF4D4F if maxed or fill_ > 0.7 else 0xFFA94D))
        c.restore()
    return (t0, t1, fn)


def infinito(c):
    """Deep space with a glowing spiral: where the angry ones vanish."""
    S._vgrad(c, X0, -900, X1, 2700, 0x05031A, 0x2B145C)
    rr = random.Random(21)
    for _ in range(500):
        c.drawCircle(rr.uniform(X0, X1), rr.uniform(-900, 2700), rr.choice((1.5, 2, 3, 4)),
                     fill(0xFFFFFF, rr.randint(110, 255)))
    cx, cy = 540, 500
    for k in range(6, 0, -1):
        c.drawCircle(cx, cy, 90 * k, fill(0x9C36B5 if k % 2 else 0x5F3DC4, 40))
    for arm in range(4):
        pth = skia.Path()
        for j in range(120):
            a = arm * math.pi / 2 + j * 0.09
            r = 6 + j * 4.2
            (pth.moveTo if j == 0 else pth.lineTo)(cx + math.cos(a) * r, cy + math.sin(a) * r * 0.8)
        c.drawPath(pth, stroke(0xE5DBFF, 7, 170))
    c.drawCircle(cx, cy, 60, fill(0xFFFFFF, 230))
    E._star4(c, cx, cy, 120, 0xFFFFFF, 255)


S.SCENES.update(infinito=infinito)
