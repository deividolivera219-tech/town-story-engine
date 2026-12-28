"""'Beto foi confundido com o monstro da cidade!' (Beto, Letícia, the teacher, the principal, a resident, police).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/monstro/audio/narracao_original.mp3).
Reuses the cenarios sets (avenue, school, classroom, hallway, square, bedroom, dream) and the pensamentos helpers
(thought bubbles, sweat, stars). New here: the monster, night versions of the sets, the houses street, the police
station (outside, with the monster behind it) and the cell, Beto's hooded costume, police officers and their car.

python -m toon2d.nariz_voice monstro && python -m toon2d.beto_voice monstro   word timings
python -m toon2d.monstro --check                                             check_*.jpg (one tile per shot)
python -m toon2d.monstro                                                     out.mp4
"""
import json
import math
import os
import random
import subprocess
import sys
import time

import skia

from . import character as ch
from . import engine as E
from . import scenes as S
from . import scenes3 as s3
from . import vingadores as V
from . import beto as BT
from . import vergonha as VG
from . import cenarios as CN
from . import pensamentos as PS
from .engine import Film, render, W
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle, font, col
from .library import CROWD
from .vingadores import REST, ARMS_UP, FISTS, POINT, THINK, FLEX, med, close, xclose, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "monstro")
G = S.FLOOR
X0, X1 = S.X0, S.X1

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END, BLACK, LN = TM["duration"], TM["black"], TM["lines"]


def _k(i, key):
    if isinstance(key, int):
        return key if key >= 0 else len(LN[i]["words"]) + key
    for k, (w_, s_, e_) in enumerate(LN[i]["words"]):
        if w_.lower().strip('.,!?…":') == key:
            return k
    raise KeyError((i, key))


def w(i, key=0):
    return LN[i]["words"][_k(i, key)][1]


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [BLACK]


# =========================================================================== the monster
EYE = 0xD4FF3A


def monstro(c, x, y, s=1.0, eyes=1.0, mouth=0.0, arm=0.0, sil=0.0, breathe=0.0):
    """Tall hunched furry creature: curled horns, very long clawed arms, glowing slit eyes and a jagged grin.
    Feet at (x, y); about 1150 * s tall. sil=1 draws it as a black silhouette (only the eyes glow)."""
    body = 0x0A0812 if sil > 0.5 else 0x2A1F44
    dark = 0x0A0812 if sil > 0.5 else 0x1A1330
    rim = 0x0A0812 if sil > 0.5 else 0x8A6AD8
    claw = 0x0A0812 if sil > 0.5 else 0xEDE4D0
    b = math.sin(breathe * 5) * 10
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-300, -24, 300, 24), fill(0x000000, 90))
    for sd in (-1, 1):                                                 # bent legs, clawed feet
        shape(c, poly_path([(sd * 60, -260), (sd * 210, -250), (sd * 190, -120), (sd * 150, 0), (sd * 60, 0),
                            (sd * 90, -120)]), dark, w=7)
        for k in range(3):
            fx = sd * (70 + k * 40)
            shape(c, poly_path([(fx - 14, -6), (fx + sd * 34, 4), (fx + 14, -6)]), claw, w=4)
    pts = []                                                           # spiky fur torso
    for k in range(48):
        a = k / 48 * 2 * math.pi
        r = 1.0 if k % 2 == 0 else 1.09
        pts.append((math.cos(a) * 250 * r, -560 + b + math.sin(a) * 330 * r))
    shape(c, poly_path(pts), body, w=8, k=0.18)
    c.drawPath(poly_path(pts), stroke(rim, 6, 150))
    if sil < 0.5:
        for (sx, sy, rr) in ((-90, -520, 30), (70, -640, 22), (120, -430, 26), (-40, -380, 18)):
            CN.glow(c, sx, sy + b, rr * 2.2, 0x9B6BFF, 120)
            c.drawCircle(sx, sy + b, rr, fill(0x9B6BFF, 200))
    for sd in (-1, 1):                                                 # long arms (right one can reach up)
        lift = arm if sd > 0 else 0.0
        sx, sy = sd * 200, -780 + b
        ex, ey = sd * (300 + 40 * lift), -500 - 500 * lift + b
        hx, hy = sd * (290 + 120 * lift), -170 - 900 * lift + b
        S_ = 74
        ch.capsule(c, sx, sy, ex, ey, S_, body, k=0.12)
        ch.capsule(c, ex, ey, hx, hy, S_ * 0.85, body, k=0.12)
        for k in range(3):
            ang = math.radians(-30 + k * 30)
            dx, dy = math.sin(ang) * 30, math.cos(ang)
            tip = (hx + dx * 3 + sd * 10, hy + (130 if lift < 0.5 else -130) * (1 if lift < 0.5 else 1))
            shape(c, poly_path([(hx + dx - 12, hy), (tip[0], tip[1]), (hx + dx + 12, hy)]), claw, w=4)
    hy = -930 + b                                                      # head, horns
    for sd in (-1, 1):
        shape(c, poly_path([(sd * 90, hy - 90), (sd * 170, hy - 170), (sd * 240, hy - 230), (sd * 250, hy - 300),
                            (sd * 210, hy - 220), (sd * 140, hy - 150), (sd * 120, hy - 70)], smooth=True),
              0x0A0812 if sil > 0.5 else 0x5A4A3A, w=6)
    hp = []
    for k in range(36):
        a = k / 36 * 2 * math.pi
        r = 1.0 if k % 3 else 1.07
        hp.append((math.cos(a) * 180 * r, hy + math.sin(a) * 150 * r))
    shape(c, poly_path(hp), body, w=8, k=0.15)
    if eyes > 0.01:                                                    # glowing slit eyes
        for sd in (-1, 1):
            ex, ey = sd * 78, hy - 20
            CN.glow(c, ex, ey, 110, EYE, int(200 * eyes))
            eye = poly_path([(ex - sd * 50, ey + 10), (ex, ey - 26), (ex + sd * 48, ey - 14), (ex + sd * 10, ey + 22)],
                            smooth=True)
            c.drawPath(eye, fill(EYE, int(255 * eyes)))
            c.drawOval(skia.Rect.MakeLTRB(ex - 6, ey - 20, ex + 6, ey + 16), fill(0x0A0812, int(255 * eyes)))
    if sil < 0.5:                                                      # the grin
        mh = 18 + 70 * mouth
        mp = skia.Path()
        mp.moveTo(-120, hy + 50)
        mp.quadTo(0, hy + 80 + mh, 120, hy + 50)
        mp.quadTo(0, hy + 70, -120, hy + 50)
        shape(c, mp, 0x3A0A16, w=5)
        for k in range(9):
            tx = -100 + k * 25
            ty = hy + 60 + 10 * (1 - abs(tx) / 120)
            c.drawPath(poly_path([(tx - 10, ty - 4), (tx, ty + 22 + 10 * mouth), (tx + 10, ty - 4)]), fill(claw))
    c.restore()


# =========================================================================== night
def night(c, a=165, moon=(1250, -420)):
    c.drawRect(skia.Rect.MakeLTRB(X0, -1000, X1, 2700), fill(0x0B1030, a))
    if moon:
        CN.glow(c, moon[0], moon[1], 330, 0xDDE6FF, 150)
        circle(c, moon[0], moon[1], 95, 0xF4F1DE, w=0)
        c.drawCircle(moon[0] + 30, moon[1] - 20, 20, fill(0xD8D2B8))
        c.drawCircle(moon[0] - 30, moon[1] + 25, 14, fill(0xD8D2B8))


def lit(c, x, y, wd, h, color=0xFFD27A):
    CN.glow(c, x + wd / 2, y + h / 2, max(wd, h) * 1.1, color, 120)
    c.drawRect(skia.Rect.MakeXYWH(x, y, wd, h), fill(color, 230))


def fog(c, y, a=70):
    p = skia.Paint(AntiAlias=True, Color=col(0x9AA6D0, a))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40))
    rr = random.Random(int(y))
    for k in range(14):
        c.drawOval(skia.Rect.MakeXYWH(rr.uniform(X0, X1) - 300, y + rr.uniform(-60, 60), 600, 120), p)


def cidade_noite(c):
    CN.avenida(c)
    night(c)
    rr = random.Random(4)
    for _ in range(40):
        lit(c, rr.uniform(X0, X1), rr.uniform(-250, 650), 34, 44)
    for x in (-200, 1250):
        CN.glow(c, x + 70, 1290 - 640 + 8, 260, 0xFFD27A, 200)
        circle(c, x + 70, 1290 - 640 + 8, 16, 0xFFF1B8, w=3)
        c.drawPath(poly_path([(x + 50, 660), (x + 90, 660), (x + 260, G + 60), (x - 120, G + 60)]),
                   fill(0xFFD27A, 40))
    fog(c, 1180)


# houses: (x centre, width, wall, roof, name-plate)
HOUSES = [(-380, 420, 0x8FB5E0, 0x4A5A8C, None), (120, 440, 0x9DC7E8, 0x2F5DA8, "MORADOR"),
          (560, 380, 0xF6D08B, 0xC0503A, None), (980, 420, 0xF7B7CF, 0xD6457A, "LETÍCIA"),
          (1440, 420, 0xB9E2C4, 0x3E8E41, None)]


def _bairro(c, nite):
    S._vgrad(c, X0, -900, X1, 1250, 0x76BDF2, 0xFFE0BD)
    for (x, y, s_) in ((-300, -500, 1.3), (700, -650, 1.0)):
        S._cloud(c, x, y, s_)
    CN.skyline(c, 1000, 0xB5CBE6, 8, 300, 800)
    for x in range(-640, 1760, 260):
        CN.tree(c, x + 130, 1100, 0.9, seed=x)
    wins = []
    for (hx, wd, wall, roof, plate) in HOUSES:
        base, h = 1180, 480
        l = hx - wd / 2
        shape(c, rrect_path(l, base - h, wd, h, 6), wall, w=7, k=0.1)
        shape(c, poly_path([(l - 40, base - h + 10), (hx, base - h - 230), (l + wd + 40, base - h + 10)]), roof, w=7)
        c.drawRect(skia.Rect.MakeLTRB(hx + wd * 0.18, base - h - 190, hx + wd * 0.28, base - h - 90), fill(0x8B5A3C))
        shape(c, rrect_path(hx - 50, base - 200, 100, 200, 8), 0x8B5A3C, w=6)
        c.drawCircle(hx + 30, base - 100, 7, fill(0xF2D16B))
        for wx in (l + 40, l + wd - 140):
            shape(c, rrect_path(wx - 6, base - 380, 112, 132, 6), 0xFFFFFF, w=5)
            c.drawRect(skia.Rect.MakeXYWH(wx, base - 374, 100, 120), fill(0xBFE3F7))
            c.drawLine(wx + 50, base - 374, wx + 50, base - 254, stroke(0xFFFFFF, 6))
            wins.append((wx, base - 374, 100, 120))
        if plate == "LETÍCIA":
            c.drawLine(hx + 150, base + 60, hx + 150, base - 60, stroke(0x5A3A22, 8))
            shape(c, rrect_path(hx + 100, base - 110, 100, 60, 18), 0xF0506E, w=5)
            ch._heart(c, hx + 150, base - 80, 18, 0xFFFFFF)
    for x in range(-600, 1700, 60):                                     # picket fence
        shape(c, poly_path([(x, 1260), (x + 15, 1220), (x + 30, 1260), (x + 30, 1300), (x, 1300)]), 0xFFFFFF, w=3)
    c.drawRect(skia.Rect.MakeLTRB(X0, 1250, X1, 1262), fill(0xFFFFFF))
    S._vgrad(c, X0, 1180, X1, 1300, 0x7CC36E, 0x5DAE54)
    S._vgrad(c, X0, 1300, X1, 2600, 0x6A6E80, 0x50536A)               # street
    for x in range(-560, 1700, 260):
        c.drawRect(skia.Rect.MakeXYWH(x, 1820, 130, 14), fill(0xF2F2F2, 160))
    for x in (-130, 780, 1650):
        CN.lamp(c, x, 1320, 620, on=nite)
    if nite:
        night(c)
        rr = random.Random(2)
        for (wx, wy, ww, wh) in wins:
            if rr.random() < 0.55:
                lit(c, wx, wy, ww, wh)
        for x in (-130, 780, 1650):
            CN.glow(c, x + 70, 1320 - 620 + 8, 240, 0xFFD27A, 200)
            c.drawPath(poly_path([(x + 50, 720), (x + 90, 720), (x + 260, G + 60), (x - 120, G + 60)]),
                       fill(0xFFD27A, 40))
        fog(c, 1250)


def bairro(c):
    _bairro(c, False)


def bairro_noite(c):
    _bairro(c, True)


def quarto_noite(c):
    CN.quarto(c)
    night(c, 170, None)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-86, 574, 306, 1066))                 # the window: night outside, a roof
    S._vgrad(c, -86, 574, 306, 1066, 0x0B1030, 0x2A3466)
    circle(c, 230, 650, 40, 0xF4F1DE, w=0)
    shape(c, poly_path([(-120, 1066), (-120, 900), (100, 760), (340, 900), (340, 1066)]), 0x141830, w=5)
    c.restore()
    c.drawLine(110, 574, 110, 1066, stroke(0xFFFFFF, 10))
    CN.glow(c, 110, 820, 300, 0x8FA8FF, 60)


def delegacia_noite(c):
    S._vgrad(c, X0, -900, X1, 1250, 0x0E1236, 0x3A3F72)
    rr = random.Random(9)
    for _ in range(60):
        c.drawCircle(rr.uniform(X0, X1), rr.uniform(-900, 300), rr.uniform(2, 4), fill(0xFFFFFF, rr.randint(120, 255)))
    CN.skyline(c, 1150, 0x1C2050, 12, 400, 1000, win=0xFFD27A)
    S._vgrad(c, X0, 1150, X1, 2600, 0x3E4258, 0x2A2D40)
    for x in range(-600, 1700, 160):
        c.drawLine(x, 1150, x - 120, 2600, stroke(0x353848, 4))
    for x in (-420, 1500):
        CN.lamp(c, x, 1300, 640, on=True)
    fog(c, 1200, 60)


def cela(c):
    S._vgrad(c, X0, -900, X1, G, 0x4A4E5E, 0x3A3D4C)
    for y in range(-900, int(G), 70):                                    # bricks
        off = 0 if (y // 70) % 2 else 90
        for x in range(-600 + off, 1700, 180):
            c.drawRect(skia.Rect.MakeXYWH(x, y, 174, 64), fill(0x54586A, 120))
    for k in range(4):                                                    # tally marks
        c.drawLine(80 + k * 26, 900, 80 + k * 26, 1000, stroke(0xC9CFD6, 6))
    c.drawLine(70, 970, 190, 930, stroke(0xC9CFD6, 6))
    shape(c, rrect_path(860, 1180, 520, 70, 8), 0x6B5A48, w=6)            # bench
    for x in (900, 1340):
        c.drawLine(x, 1250, x, G, stroke(0x4A3E32, 14))
    c.drawLine(540, -900, 540, 300, stroke(0x222222, 5))                 # hanging bulb + cone of light
    circle(c, 540, 320, 30, 0xFFF1B8, w=4)
    c.drawPath(poly_path([(520, 330), (560, 330), (1000, G), (80, G)]), fill(0xFFE7A6, 40))
    S._vgrad(c, X0, G - 10, X1, 2600, 0x5A5E6E, 0x3E4150)
    c.drawOval(skia.Rect.MakeLTRB(160, G - 40, 920, G + 120), fill(0xFFE7A6, 50))


S.SCENES.update(cidade_noite=cidade_noite, bairro=bairro, bairro_noite=bairro_noite, quarto_noite=quarto_noite,
                delegacia_noite=delegacia_noite, cela=cela)


# =========================================================================== props
def predio(c, x, y, s=1.0, siren=0.0):
    """The police station building (a prop, so the monster can stand behind it)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-700, -900, 1400, 900, 8), 0xD9D2C0, w=8, k=0.1)
    c.drawRect(skia.Rect.MakeLTRB(-720, -930, 720, -880), fill(0x2F5DA8))
    shape(c, rrect_path(-360, -840, 720, 130, 18), 0x2F5DA8, w=7)
    text(c, "DELEGACIA", 0, -750, 96, 0xFFFFFF)
    for wx in (-620, -440, 300, 480):
        lit(c, wx, -640, 130, 160, 0xFFE7A6 if wx % 3 else 0xBFE3F7)
        c.drawRect(skia.Rect.MakeXYWH(wx - 6, -646, 142, 172), stroke(0xFFFFFF, 6))
    shape(c, rrect_path(-130, -420, 260, 420, 10), 0x24324F, w=7)
    for k in range(3):
        shape(c, rrect_path(-260 - k * 40, k * 30, 520 + k * 80, 32, 6), 0xBDB6A6, w=5)
    blink = int(siren * 4) % 2
    for sd, cc in ((-1, 0xE2453C), (1, 0x3D7CC9)):
        on = (blink == 0) == (sd < 0)
        circle(c, sd * 200, -480, 30, cc if on else 0x30303A, w=4)
        if on:
            CN.glow(c, sd * 200, -480, 160, cc, 170)
    c.restore()


def carro_pol(c, x, y, s=1.0, flip=1, siren=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    shape(c, rrect_path(-260, -150, 520, 110, 40), 0xF2F2F2, w=7, k=0.12)
    c.drawRect(skia.Rect.MakeLTRB(-258, -110, 258, -70), fill(0x1E2A4A))
    shape(c, poly_path([(-150, -148), (-90, -240), (120, -240), (180, -148)]), 0xF2F2F2, w=7)
    shape(c, poly_path([(-128, -152), (-80, -224), (10, -224), (10, -152)]), 0xBFE3F7, w=4)
    shape(c, poly_path([(30, -152), (30, -224), (110, -224), (156, -152)]), 0xBFE3F7, w=4)
    text(c, "POLÍCIA", 0, -78, 40, 0xFFFFFF)
    blink = int(siren * 4) % 2
    for k, cc in ((0, 0xE2453C), (1, 0x3D7CC9)):
        on = blink == k
        shape(c, rrect_path(-60 + k * 60, -276, 60, 36, 8), cc if on else 0x4A4A55, w=4)
        if on:
            CN.glow(c, -30 + k * 60, -258, 220, cc, 190)
    for wx in (-150, 150):
        circle(c, wx, -40, 48, 0x2F3442, w=5)
        circle(c, wx, -40, 20, 0xC9CFD6, w=3)
    c.restore()


def latas(c, x, y, s=1.0, fall=0.0):
    """Three metal trash cans; fall=1 knocks them over with garbage spilled."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k, dx in enumerate((-170, 0, 170)):
        c.save()
        rot = fall * (60 if k % 2 == 0 else -70)
        c.translate(dx, 0)
        c.rotate(rot)
        shape(c, rrect_path(-70, -220, 140, 220, 14), 0x9AA3AD, w=6, k=0.15)
        for j in range(3):
            c.drawLine(-60, -170 + j * 60, 60, -170 + j * 60, stroke(0x7A828F, 5))
        if fall < 0.5:
            shape(c, rrect_path(-80, -240, 160, 30, 12), 0x8A929C, w=5)
        c.restore()
    if fall > 0.5:
        rr = random.Random(3)
        for _ in range(12):
            cc = rr.choice((0xE2453C, 0xFFD23C, 0x8CE07A, 0xFFFFFF, 0x8B5A3C))
            c.drawCircle(rr.uniform(-320, 320), rr.uniform(-30, 10), rr.uniform(10, 22), fill(cc))
        shape(c, ellipse_path(260, -20, 40, 30), 0xFFD23C, w=4)          # banana peel
    c.restore()


def cartazes(c, x, y, s=1.0, wob=0.0):
    """A wall of DESAPARECIDO posters."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-560, -720, 1120, 720, 10), 0x8A6E58, w=8)
    rr = random.Random(5)
    k = 0
    for row in range(2):
        for col_ in range(4):
            px, py = -500 + col_ * 260, -680 + row * 340
            c.save()
            c.rotate(rr.uniform(-6, 6) + math.sin(wob * 4 + k) * 2, px + 110, py)
            shape(c, rrect_path(px, py, 220, 300, 6), 0xF4EEDC, w=4)
            c.drawRect(skia.Rect.MakeXYWH(px + 10, py + 10, 200, 44), fill(0xE2453C))
            text(c, "SUMIU!", px + 110, py + 46, 40, 0xFFFFFF)
            circle(c, px + 110, py + 140, 52, rr.choice((0xF6C9A4, 0xE3A877, 0xB97A50)), w=4)
            c.drawCircle(px + 92, py + 136, 6, fill(INK))
            c.drawCircle(px + 128, py + 136, 6, fill(INK))
            c.drawArc(skia.Rect.MakeLTRB(px + 92, py + 150, px + 128, py + 176), 200, 140, False, stroke(INK, 4))
            for j in range(2):
                c.drawLine(px + 30, py + 220 + j * 30, px + 190, py + 220 + j * 30, stroke(0x9A9AA0, 6))
            c.restore()
            k += 1
    c.restore()


def cama(c, x, y, s=1.0, feet=0.0, shake=0.0):
    """Bed seen from the side, blanket to the floor; feet=1 shows two shoes trembling under it."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-420, -360, 40, 360, 10), 0x8B5A3C, w=6)
    shape(c, rrect_path(380, -260, 40, 260, 10), 0x8B5A3C, w=6)
    shape(c, rrect_path(-390, -260, 780, 80, 30), 0xFFFFFF, w=6)
    shape(c, rrect_path(-400, -220, 800, 210, 20), 0x3D7CC9, w=6, k=0.15)
    shape(c, rrect_path(-370, -320, 160, 80, 36), 0xFFFFFF, w=6)
    if feet > 0.5:
        j = math.sin(shake * 60) * 8
        for k in range(2):
            shape(c, rrect_path(-500 + j, -60 + k * 34, 90, 32, 14), 0x222222, w=4)
    c.restore()


def olhos(c, x, y, s=1.0, a=1.0):
    if a <= 0.02:
        return
    for sd in (-1, 1):
        ex = x + sd * 60 * s
        CN.glow(c, ex, y, 110 * s, EYE, int(220 * a))
        eye = poly_path([(ex - sd * 40 * s, y + 8 * s), (ex, y - 20 * s), (ex + sd * 38 * s, y - 10 * s),
                         (ex + sd * 8 * s, y + 18 * s)], smooth=True)
        c.drawPath(eye, fill(EYE, int(255 * a)))
        c.drawOval(skia.Rect.MakeLTRB(ex - 5 * s, y - 16 * s, ex + 5 * s, y + 12 * s), fill(0x0A0812, int(255 * a)))


def sombra(c, x, y, s=1.0, a=0.0):
    """Beto's shadow on the house wall: it looks exactly like the monster."""
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(200 * a))
    monstro(c, x, y, s, eyes=0.0, sil=1.0, arm=0.3)
    c.restore()


def grades(c, x, y, s=1.0):
    """Cell bars in front of the prisoner."""
    c.drawRect(skia.Rect.MakeLTRB(X0, y - 1500, X1, y - 1460), fill(0x3A3D4C))
    for bx in range(-600, 1700, 95):
        shape(c, rrect_path(bx - 13, y - 1480, 26, 1480, 13), 0x6E7484, w=5, k=0.2)
    c.drawRect(skia.Rect.MakeLTRB(X0, y - 260, X1, y - 230), fill(0x5A5F70))


def janela_cela(c, x, y, s=1.0, k=0.0):
    """Small barred window high in the cell; k>0: the monster's eyes look in."""
    shape(c, rrect_path(x - 170, y - 120, 340, 240, 10), 0x2B2E3A, w=7)
    S._vgrad(c, x - 150, y - 100, x + 150, y + 100, 0x0B1030, 0x2A3466)
    circle(c, x + 90, y - 50, 26, 0xF4F1DE, w=0)
    if k > 0.02:
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x - 150, y - 100, x + 150, y + 100))
        monstro(c, x, y + 1000 - 80 * k, 1.0, eyes=k)
        c.restore()
    for bx in range(-110, 140, 60):
        c.drawLine(x + bx, y - 100, x + bx, y + 100, stroke(0x6E7484, 14))


def lanterna(c, x, y):
    c.save()
    c.translate(x, y)
    shape(c, rrect_path(-14, -70, 28, 80, 8), 0x2F3442, w=4)
    c.drawPath(poly_path([(-10, -70), (10, -70), (120, -420), (-120, -420)]), fill(0xFFF4C0, 70))
    c.restore()


def tocha(c, x, y):
    c.drawLine(x, y + 20, x, y - 160, stroke(0x8B5A3C, 12))
    CN.glow(c, x, y - 200, 140, 0xFF9A3C, 170)
    shape(c, poly_path([(x - 30, y - 160), (x, y - 260), (x + 30, y - 160)], smooth=True), 0xFF8A3D, w=4)
    shape(c, poly_path([(x - 14, y - 165), (x, y - 220), (x + 14, y - 165)], smooth=True), 0xFFE066, w=0)


def frigideira(c, x, y):
    c.drawLine(x, y, x, y - 110, stroke(0x2F3442, 12))
    shape(c, ellipse_path(x, y - 170, 70, 70), 0x3A3D4C, w=6)


def algemas(c, x, y):
    for sd in (-1, 1):
        c.drawCircle(x + sd * 26, y, 22, stroke(0xC9CFD6, 9))
    c.drawLine(x - 6, y, x + 6, y, stroke(0xC9CFD6, 6))


def donut_hand(c, x, y):
    S.donut(c, x, y - 30, 1.0, 0xFF8FB1)


# =========================================================================== looks
def hood(c, look, p, x, y, R):
    """Beto's 'vigilante' hood: dark, with two pointy ears (the monster's horns, by accident)."""
    ob = skia.OpBuilder()
    q = skia.Path()
    q.addCircle(x, y - R * 0.05, R * 1.22)
    ob.add(q, skia.PathOp.kUnion_PathOp)
    for sd in (-1, 1):
        ob.add(poly_path([(x + sd * R * 0.45, y - R * 1.0), (x + sd * R * 1.05, y - R * 1.75),
                          (x + sd * R * 1.05, y - R * 0.55)]), skia.PathOp.kUnion_PathOp)
    face = skia.Path()
    face.addOval(skia.Rect.MakeLTRB(x - R * 0.78, y - R * 0.62, x + R * 0.78, y + R * 0.92))
    ob.add(face, skia.PathOp.kDifference_PathOp)
    shape(c, ob.resolve(), 0x1B1726, w=7, k=0.1)


def cap(c, look, p, x, y, R):
    shape(c, rrect_path(x - R * 1.02, y - R * 1.12, R * 2.04, R * 0.62, R * 0.3), 0x1E2A4A, w=6)
    shape(c, rrect_path(x - R * 1.1, y - R * 0.6, R * 2.2, R * 0.18, R * 0.08), 0x111111, w=5)
    E._star4(c, x, y - R * 0.86, R * 0.2, 0xF2C230)


def looks():
    L = PS.looks()
    L["beto_escuro"] = ch.Look(skin="light", shirt=0x1B1726, pants=0x1B1726, shoes=0x111111, hair=0x5A3A22,
                               hair_style="spiky", eyes=0x4A2A14)
    L["beto_capuz"] = ch.Look(skin="light", shirt=0x1B1726, pants=0x1B1726, shoes=0x111111, hair=0x1B1726,
                              hair_style="bald", eyes=0x4A2A14, fx=dict(head=hood))
    for k, sk in (("policial", "tan"), ("policial2", "dark")):
        L[k] = ch.Look(skin=sk, shirt=0x2B4A8C, pants=0x1E2A4A, shoes=0x111111, hair=0x2A1A10, hair_style="short",
                       eyes=0x2A1A10, extras=("collar",), width=1.15, fx=dict(head=cap))
    return L


# =========================================================================== the film
def build():
    f = Film(END, fps=30)
    L = looks()
    BT._LOOKS.update(L)
    names = ["beto", "beto_escuro", "beto_capuz", "leticia", "professora", "diretora", "homem", "policial",
             "policial2"] + CROWD
    A = {n: f.actor(n, L[n], x=-3000, y=G) for n in names}
    bet, esc, cpz, let, pro, dire, hom, po1, po2 = (A[k] for k in ("beto", "beto_escuro", "beto_capuz", "leticia",
                                                                   "professora", "diretora", "homem", "policial",
                                                                   "policial2"))

    def put(a, t, x, y=G, **kw):
        kw.setdefault("helm", 0.0)
        kw.setdefault("pants", 0.0)
        kw.setdefault("hold", None)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease", front=None):
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e, front=front)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def crowd_at(t, spots, names=CROWD, **kw):
        for n, (x, y, s) in zip(names, spots):
            put(A[n], t, x, y, s=s, **kw)

    def laugh(a, t0, t1, point=1):
        arms = dict(armR=95, elbR=0) if point else dict(armR=30, elbR=120, armL=30, elbL=120)
        a.at(t0, 0.1, expr="joy", flip=point or 1, **arms)
        t, k = t0, 0
        while t < t1 - 0.1:
            a.at(t, 0.12, lean=(10 if k % 2 == 0 else 3), jump=(10 if k % 2 == 0 else 0))
            t += 0.2
            k += 1

    def tremble(a, t0, t1, to=1.0):
        a.at(t0, max(0.05, t1 - t0), "lin", shake=to)

    def head(x, y=G, s=1.0):
        return x, y - 414 * s

    def sweat(t, d, x, y=G, s=1.0, seed=1):
        hx, hy = head(x, y, s)
        f.effect(t, "sweat", d, x=hx, y=hy, s=s, seed=seed)

    def steps(t0, t1, kind="step_concrete", gap=0.14, g=0.45):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    bub = f.prop("b0", PS.bubble, x=-3000, y=0, s=0.8, a=0.0, icon=0, z=2000)

    def think(t0, t1, x, y=G, s=1.0, icon=5, bs=0.6, dy=40):
        hx, hy = head(x, y, s)
        bub.at(t0, 0, x=hx + 175 * bs, y=hy - 400 * bs + dy, s=bs, icon=icon, a=0.0)
        bub.at(t0, 0.18, "back", a=1.0)
        bub.at(t1 - 0.12, 0.12, a=0.0)
        sfx((t0, "pop", 0.6))

    def sneak(a, t0, t1, rate=0.3):
        """Hunched tiptoe walk, claw hands up: exactly the monster's shape."""
        t, k = t0, 0
        while t < t1:
            a.at(t, rate * 0.8, armL=(130 if k % 2 else 110), armR=(110 if k % 2 else 130), elbL=-70, elbR=-70,
                 lean=(8 if k % 2 else -8), jump=(14 if k % 2 == 0 else 0), squash=0.86)
            t += rate
            k += 1

    mon = f.prop("monstro", monstro, x=-3000, y=G, s=1.0, eyes=1.0, mouth=0.0, arm=0.0, sil=0.0, breathe=0.0, z=-50)
    mon.at(0, END, "lin", breathe=END)
    olh = f.prop("olhos", olhos, x=-3000, y=0, s=1.0, a=0.0, z=-400)
    cz = f.prop("cartazes", cartazes, x=540, y=G - 300, s=1.0, wob=0.0, z=-500)
    cz.at(0, END, "lin", wob=END)
    cm = f.prop("cama", cama, x=760, y=G + 60, s=1.0, feet=0.0, shake=0.0, z=600)
    cm.at(0, END, "lin", shake=END)
    lt = f.prop("latas", latas, x=700, y=G - 20, s=1.0, fall=0.0, z=-100)
    som = f.prop("sombra", sombra, x=-3000, y=G - 120, s=1.0, a=0.0, z=-900)
    car = f.prop("carro", carro_pol, x=-3000, y=G - 40, s=1.0, flip=1, siren=0.0, z=-60)
    car.at(0, END, "lin", siren=END * 2)
    prd = f.prop("predio", predio, x=540, y=G - 80, s=1.0, siren=0.0, z=-600)
    prd.at(0, END, "lin", siren=END * 2)
    grd = f.prop("grades", grades, x=0, y=G + 80, s=1.0, z=0)
    jan = f.prop("janela", janela_cela, x=300, y=560, s=1.0, k=0.0, z=-2000)
    bn = f.prop("bin", VG.bin_, x=700, y=G + 10, s=0.8, wob=0.0, z=-40)
    dsk = f.prop("desks", VG.desks, x=540, y=G + 120, s=0.85, z=300)

    def siren_tint(t0, t1):
        def fn(c, t):
            cc = 0xE2453C if int(t * 4) % 2 == 0 else 0x3D7CC9
            c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(cc, 34))
        return (t0, t1, fn)

    # ===================================================================== 1. the city, day -> night, the monster (0 .. 6.49)
    t = 0.0                                                          # a beautiful day (fast pan, busy avenue)
    crowd_at(t, [(-100, G + 40, 0.85), (420, G + 20, 0.85), (760, G + 40, 0.85), (1150, G + 30, 0.85)],
             names=["e1", "e2", "e5", "e8"], expr="happy")
    for n, dx in (("e1", 300), ("e2", 220), ("e5", -240), ("e8", -300)):
        A[n].walk(t, 1.5, A[n].value(t)["x"] + dx)
        A[n].at(t, 0, flip=1 if dx > 0 else -1)
    sh(t, 1.5, "avenida", (1100, 1060, 0.9), (380, 1060, 0.92), cast=["e1", "e2", "e5", "e8"])
    ui(tag(0.1, 1.5, "DE DIA: TUDO LINDO..."))
    sfx((0.0, "whoosh", 0.7))
    t = 1.5                                                          # ...at night, IT walks the street
    mon.at(t, 0, x=-200, y=G + 40, s=0.95, eyes=1.0, mouth=0.0, arm=0.0, sil=0.0)
    mon.at(t, w(0, "noites") - t, "lin", x=560)
    sh(t, w(0, "noites") - 0.05, "cidade_noite", (540, 1000, 0.82), (560, 1000, 0.86), props=["monstro"])
    ui(rule(t + 0.05, w(0, "e") - 0.05, "UM MONSTRO APARECE TODAS AS NOITES"))
    for k in range(5):
        sfx((t + 0.1 + k * 0.5, "thud", 0.8))
    t = w(0, "noites") - 0.05                                        # its face
    mon.at(t, 0, x=540, y=G + 520, s=1.0, mouth=0.0)
    mon.at(t + 0.3, 0.4, "out", mouth=1.0)
    sh(t, w(0, "uma") - 0.05, "cidade_noite", (540, G - 420, 1.25), (540, G - 420, 1.4), props=["monstro"])
    sfx((t + 0.3, "roar", 0.9))
    t = w(0, "uma") - 0.05                                           # a man... a claw... gone
    put(A["e3"], t, 540, G, expr="worried", hold=lanterna, armR=60, elbR=-40)
    A["e3"].at(t + 0.45, 0.15, expr="shock", **ARMS_UP)
    A["e3"].at(t + 0.6, 0.3, "out", y=G - 1700)
    mon.at(t, 0, x=760, y=G - 950, s=1.0, arm=1.0, mouth=0.6, eyes=1.0)
    mon.at(t + 0.5, 0.3, y=G - 2600)
    sh(t, B1[0], "cidade_noite", (540, G - 380, 1.0), (540, G - 400, 1.05), cast=["e3"], props=["monstro"])
    ui(rule(t + 0.05, B1[0], "TODA NOITE, ALGUÉM DESAPARECE"))
    sfx((t + 0.5, "fiiiu", 0.8), (t + 0.55, "whoosh", 0.6))
    ui(pow_(t + 0.6, B1[0], "SUMIU!"))

    # ===================================================================== nobody knows (6.49 .. 11.17)
    t = B0[1]                                                        # missing posters everywhere
    sh(t, w(1, "nem") - 0.05, "cidade_noite", (540, G - 620, 1.1), (540, G - 640, 1.2), props=["cartazes"])
    ui(tag(t + 0.2, w(1, "nem") - 0.05, "DESAPARECIDOS: 47"))
    sfx((t + 0.1, "cloth", 0.4))
    t = w(1, "nem") - 0.05                                           # the shadow passing behind the houses
    mon.at(t, 0, x=-300, y=1180, s=0.8, sil=1.0, eyes=1.0, mouth=0.0, arm=0.0)
    mon.at(t, B1[1] - t, "lin", x=1300)
    sh(t, B1[1], "bairro_noite", (540, 900, 0.8), (540, 900, 0.84), props=["monstro"])
    ui(rule(t + 0.05, B1[1], "NINGUÉM SABE DE ONDE ELE VEM"))
    mon.at(t, 0, z=-50)

    # ===================================================================== 2. locking up (11.17 .. 16.37)
    t = B0[2]
    crowd_at(t, [(-100, G + 30, 0.8), (1200, G + 30, 0.8), (700, G + 60, 0.8)], names=["e1", "e2", "e6"],
             expr="shock", **ARMS_UP)
    A["e1"].walk(t, w(2, "todo"), 120, kind="run")
    A["e2"].at(t, 0, flip=-1)
    A["e2"].walk(t, w(2, "todo"), 980, kind="run")
    A["e6"].walk(t, w(2, "todo"), 560, kind="run")
    sh(t, w(2, "todo") - 0.05, "bairro_noite", (540, 1020, 0.86), (540, 1020, 0.9), cast=["e1", "e2", "e6"])
    steps(t, w(2, "todo"), gap=0.1)
    t = w(2, "todo") - 0.05                                          # slam, lock, lock, lock
    put(A["e6"], t, 560, G - 270, expr="worried", lookx=0.5, armR=100, elbR=-20)
    sh(t, w(2, "e") - 0.05, "bairro_noite", (560, G - 600, 1.8), (560, G - 600, 1.95), cast=["e6"])
    sfx((t + 0.1, "door_close", 0.9), (t + 0.5, "wood_knock", 0.6), (t + 0.8, "metal", 0.5), (t + 1.1, "metal", 0.5))
    ui(tag(t + 0.1, w(2, "e") - 0.05, "TRANCA TUDO!"))
    t = w(2, "e") - 0.05                                             # the whole street in fear
    sh(t, B1[2], "bairro_noite", (540, 900, 0.78), (540, 900, 0.8))
    ui(rule(t, B1[2], "À NOITE, TODO MUNDO VIVE COM MEDO"))
    sfx((t + 0.2, "crickets", 0.5))

    # ===================================================================== 3. a noise on the roof (16.37 .. 24.69)
    t = B0[3]
    put(hom, t, 540, G, expr="worried", looky=-0.9)
    for k in range(3):
        sfx((t + 0.4 + k * 0.45, "wood_knock", 0.7))
    think(t + 0.6, w(3, "telhado") + 0.6, 540, icon=0)
    bub.at(t + 0.6, 0, icon=14)
    sh(t, w(3, "telhado") - 0.05, "quarto_noite", med(540), push(med(540), 1.08), cast=["homem"], props=["b0"])
    t = w(3, "telhado") - 0.05                                       # the roof: something moves
    mon.at(t, 0, x=700, y=1010, s=0.55, sil=1.0, eyes=0.0)
    mon.at(t, B1[3] - t, "lin", x=420)
    sh(t, B1[3], "bairro_noite", (240, 820, 1.4), (240, 800, 1.5), props=["monstro"])
    sfx((t + 0.1, "wood_knock", 0.6), (t + 0.4, "wood_knock", 0.6))
    t = B0[4]                                                        # he goes to the window
    put(hom, t, 520, G, expr="worried", flip=-1, lookx=-1.0)
    hom.walk(t, w(4, "viu") - 0.2, 380)
    sh(t, w(4, "viu") - 0.05, "quarto_noite", (250, G - 450, 1.45), (220, G - 460, 1.55), cast=["homem"])
    t = w(4, "viu") - 0.05                                           # through the window: two eyes
    olh.at(t, 0, x=110, y=830, s=0.8, a=0.0)
    olh.at(t + 0.3, 0.2, a=1.0)
    sh(t, w(4, "na") - 0.05, "quarto_noite", (110, 820, 2.3), (110, 820, 2.6), props=["olhos"])
    sfx((t + 0.3, "ui_glitch", 0.7))
    t = w(4, "na") - 0.05                                            # he dives under the bed
    put(hom, t, 420, G, expr="shock", **ARMS_UP)
    hom.at(t + 0.2, 0.25, "out", x=900, jump=120, lean=-60)
    hom.at(t + 0.45, 0, x=-3000)
    cm.at(t, 0, x=760, feet=0.0)
    cm.at(t + 0.45, 0, feet=1.0)
    sh(t, B1[4], "quarto_noite", (640, G - 330, 1.15), (660, G - 330, 1.22), cast=["homem"], props=["cama"])
    sfx((t + 0.2, "whoosh", 0.6), (t + 0.45, "bodyfall", 0.8))
    ui(tag(t + 0.5, B1[4], "SOCORRO!"))

    # ===================================================================== 4. Beto (24.69 .. 36.69)
    t = B0[5]                                                        # alone, clumsy: trips over nothing
    put(bet, t, 300, G, expr="smile")
    bet.walk(t, w(5, "o") - 0.3, 520)
    bet.at(w(5, "o") - 0.35, 0.2, "out", lean=-40, expr="shock", **ARMS_UP)
    bet.at(w(5, "o") - 0.15, 0.1, lean=0)
    sh(t, w(5, "o") - 0.05, "avenida", (480, G - 330, 1.15), (520, G - 330, 1.2), cast=["beto"])
    sfx((w(5, "o") - 0.35, "bodyfall", 0.5))
    t = w(5, "o") - 0.05
    put(bet, t, 540, G, expr="worried", looky=0.4, armL=20, elbL=120, armR=20, elbR=120)
    sh(t, B1[5], "avenida", close(540), push(close(540), 1.08), cast=["beto"], front=CN.fg_leaves(close(540)))
    ui(name(w(5, "beto") - 0.1, B1[5] + 0.6, "BETO"))
    sfx((w(5, "beto"), "sparkle", 0.4))
    t = B0[6]                                                        # so shy: hides from a "hi"
    put(bet, t, 380, G, expr="worried")
    put(A["e6"], t, 820, G, flip=-1, expr="happy", armR=160, elbR=20)
    bet.at(t + 0.5, 0.2, expr="shock", armL=150, elbL=150, armR=150, elbR=150, squash=0.92)
    f.effect(t + 0.5, "glow", w(6, "desajeitado") - t - 0.5, x=380, y=G - 430, s=0.3, color=0xFF3A2A)
    sh(t, w(6, "desajeitado") - 0.05, "avenida", (600, G - 330, 1.2), (600, G - 330, 1.27), cast=["beto", "e6"])
    ui(tag(w(6, "tímido") - 0.1, w(6, "desajeitado") - 0.05, "TIMIDEZ: 1000%"))
    t = w(6, "desajeitado") - 0.05                                   # clumsy: BONK into a lamp post
    put(bet, t, 820, G, expr="smile", flip=-1, lookx=-0.6)
    bet.walk(t, t + 0.5, 1260)
    bet.at(t + 0.5, 0.15, expr="dizzy", lean=14, squash=0.9)
    f.effect(t + 0.55, "stars", w(6, "tinha") - t - 0.5, x=1260, y=G - 520, s=0.8)
    f.punch(t + 0.5, 0.2)
    sh(t, w(6, "tinha") - 0.05, "avenida", (1150, G - 360, 1.2), (1180, G - 360, 1.28), cast=["beto"])
    sfx((t + 0.5, "metal_heavy", 0.8), (t + 0.55, "boing", 0.6))
    ui(pow_(t + 0.5, w(6, "tinha"), "BONK!"))
    t = w(6, "tinha") - 0.05                                         # a dream...
    put(bet, t, 540, G, expr="love", looky=-0.3, **THINK)
    think(t + 0.1, w(6, "conquistar"), 540, icon=5)
    sh(t, w(6, "conquistar") - 0.05, "praca", close(540), push(close(540), 1.1), cast=["beto"], props=["b0"])
    t = w(6, "conquistar") - 0.05                                    # Letícia
    put(let, t, 540, G, expr="happy", armR=150, elbR=100)
    f.effect(t + 0.1, "sparkle", w(6, "garota") - t, x=540, y=G - 500, s=1.3)
    sh(t, w(6, "garota") - 0.05, "praca", close(540), push(close(540), 1.12), cast=["leticia"],
       front=CN.fg_leaves(close(540)))
    ui(name(w(6, "letícia") - 0.1, w(6, "garota"), "LETÍCIA"))
    sfx((t + 0.1, "sparkle", 0.6))
    t = w(6, "garota") - 0.05                                        # heads turn; Beto melts
    put(let, t, 120, G, expr="smile")
    let.walk(t, B1[6], 380)
    crowd_at(t, [(660, G - 20, 0.8), (1060, G + 10, 0.85)], names=["e2", "e7"], expr="love", flip=-1, lookx=-1.0)
    put(bet, t, 870, G + 110, s=0.9, expr="love", flip=-1, lookx=-1.0)
    bet.at(t + 0.8, 0.6, squash=0.8, lean=-20)
    f.effect(t, "hearts", B1[6] - t + 0.3, x=870, y=G - 450, s=1.0)
    sh(t, B1[6], "praca", (560, G - 380, 0.95), (560, G - 380, 1.0), cast=["leticia", "e2", "e7", "beto"])

    # ===================================================================== 5. first day (36.69 .. 40.53)
    t = B0[7]
    crowd_at(t, [(240, G, 0.85), (860, G, 0.85)], names=["e1", "e4"], expr="smile")
    A["e1"].walk(t, w(7, "a"), 460)
    A["e4"].at(t, 0, flip=-1)
    A["e4"].walk(t, w(7, "a"), 640)
    put(bet, t, 540, G + 60, expr="worried")
    bet.walk(t, w(7, "a"), 560, y1=G + 30)
    sh(t, w(7, "a") - 0.05, "escola", (540, 900, 0.82), (540, 980, 0.9), cast=["e1", "e4", "beto"])
    ui(tag(t + 0.15, w(7, "a") - 0.05, "1º DIA DE AULA"))
    t = w(7, "a") - 0.05                                             # the teacher; Letícia in the class
    put(pro, t, 820, G - 40, expr="happy", flip=-1, **POINT)
    crowd_at(t, [(180, G + 40, 0.75), (430, G + 40, 0.75)], names=["leticia", "beto"], expr="smile")
    bet.at(t, 0, expr="shock")
    f.effect(t, "sparkle", B1[7] - t, x=180, y=G - 300, s=0.8)
    sh(t, B1[7], "sala", (500, G - 380, 1.0), (500, G - 380, 1.08), cast=["professora", "leticia", "beto"],
       props=["desks"])
    dsk.at(t, 0, x=300, s=0.8)
    ui(tag(w(7, "pediu"), B1[7], "\"BETO, SE APRESENTE!\""))

    # ===================================================================== 6. stuttering, laughter, escape (40.53 .. 48.62)
    t = B0[8]
    crowd_at(t, [(180, G - 40, 0.78), (900, G - 40, 0.78)], names=["leticia", "e4"], expr="neutral")
    put(bet, t, 540, G + 40, s=0.78, expr="worried")
    bet.at(t + 0.2, 0.3, "back", y=G - 60)
    for n, lx in (("leticia", 1.0), ("e4", -1.0)):
        A[n].at(t + 0.3, 0.2, lookx=lx, turn=lx * 0.3)
    sh(t, w(8, "ficou") - 0.05, "sala", (540, G - 420, 1.05), (540, G - 440, 1.12), cast=["leticia", "beto", "e4"],
       props=["desks"])
    dsk.at(t, 0, x=540, s=0.85)
    t = w(8, "ficou") - 0.05                                         # nervous
    put(bet, t, 540, G, expr="shock", shake=0.6)
    tremble(bet, t, w(8, "começou"), 1.8)
    sweat(t, w(8, "começou") - t, 540)
    f.effect(t, "glow", w(8, "começou") - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    sh(t, w(8, "começou") - 0.05, "sala", xclose(540), push(xclose(540), 1.12), cast=["beto"])
    sfx((t + 0.2, "tick", 0.6), (t + 0.6, "tick", 0.6))
    t = w(8, "começou") - 0.05                                       # "I-I-I'm B-B-B..."
    put(bet, t, 540, G, expr="worried", shake=0.6)
    for k in range(8):
        bet.at(t + k * 0.15, 0.08, talk=(1.0 if k % 2 == 0 else 0.0))
    sh(t, B1[8], "sala", close(540), push(close(540), 1.1), cast=["beto"], front=CN.fg_desk(close(540)))
    ui(tag(t + 0.05, B1[8], "\"E-EU SOU O B-B-B...\""))
    t = B0[9]                                                        # the class laughs (Letícia too)
    crowd_at(t, [(140, G + 40, 0.95), (420, G + 60, 1.0), (700, G + 60, 1.0), (960, G + 40, 0.95)],
             names=["e1", "leticia", "e4", "e7"])
    for n, p_ in zip(("e1", "leticia", "e4", "e7"), (1, 1, -1, -1)):
        laugh(A[n], t, w(9, "e"), point=p_)
    sh(t, w(9, "e") - 0.05, "sala", (540, G - 300, 1.05), (540, G - 300, 1.12), cast=["e1", "leticia", "e4", "e7"],
       front=CN.fg_desk((540, G - 300, 1.05)))
    sfx((t, "laugh_crowd", 1.0))
    t = w(9, "e") - 0.05                                             # flees... into the wall
    put(bet, t, 400, G, expr="shock", **ARMS_UP)
    bet.walk(t, t + 0.6, -60, kind="run")
    bet.at(t, 0, flip=-1)
    bet.at(t + 0.6, 0.15, lean=-20, expr="dizzy", squash=0.9)
    bet.at(t + 0.9, 0.2, lean=0, flip=1)
    bet.walk(t + 1.0, B1[9], 700, kind="run")
    f.punch(t + 0.6, 0.2)
    sh(t, B1[9], "sala", (300, G - 330, 1.1), (360, G - 330, 1.14), cast=["beto"])
    sfx((t + 0.6, "punch", 0.8), (t + 0.65, "boing", 0.6))
    ui(pow_(t + 0.6, t + 1.2, "BONK!"))
    steps(t + 1.0, B1[9], "step_wood", 0.1)

    # ===================================================================== 7. out... into a trash can; the principal (48.62 .. 53.18)
    t = B0[10]
    put(bet, t, 120, G, expr="shock", **ARMS_UP)
    bet.walk(t, t + 0.6, 450, kind="run")
    bet.at(t + 0.6, 0.15, lean=-20, expr="dizzy", armL=95, elbL=-40, armR=95, elbR=-40)
    bet.at(t + 0.9, 0.2, expr="love", lean=-24, armL=100, elbL=-50, armR=100, elbR=-50)
    bn.at(t, 0, x=680, s=0.8)
    put(A["e1"], t, -80, G - 60, s=0.75, expr="joy")
    laugh(A["e1"], t + 0.8, w(10, "deu"), 1)
    f.punch(t + 0.6, 0.2)
    f.effect(t + 0.9, "hearts", w(10, "deu") - t - 0.9, x=560, y=G - 500, s=1.0)
    sh(t, w(10, "deu") - 0.05, "corredor", (420, G - 330, 1.05), (480, G - 330, 1.12), cast=["beto", "e1"],
       props=["bin"])
    sfx((t + 0.6, "metal", 0.8), (t + 1.0, "laugh_crowd", 0.6))
    ui(tag(t + 0.9, w(10, "deu") - 0.05, "ABRAÇO NA LIXEIRA"))
    t = w(10, "deu") - 0.05                                          # he turns around... looks up
    put(bet, t, 540, G, expr="happy")
    bet.at(t + 0.3, 0.2, expr="shock", looky=-0.6)
    sh(t, w(10, "a") - 0.05, "corredor", close(540), push(close(540), 1.08), cast=["beto"])
    t = w(10, "a") - 0.05                                            # the principal, from below
    put(dire, t, 540, G, expr="angry", **FISTS)
    sh(t, B1[10], "corredor", (540, G - 260, 1.5), (540, G - 300, 1.7), cast=["diretora"], e="out")
    ui(name(t + 0.05, B1[10] + 0.4, "DIRETORA"))
    sfx((t + 0.05, "thud", 0.8))

    # ===================================================================== 8. sneaking off, trips; the bigger problem (53.18 .. 60.52)
    t = B0[11]
    put(bet, t, 520, G, expr="smug", lookx=0.6, armL=50, elbL=-90, armR=50, elbR=-90)
    bet.walk(t, t + 1.1, 260)
    bet.at(t + 1.1, 0.25, "out", lean=60, expr="shock", y=G + 40, **ARMS_UP)
    put(dire, t, 880, G - 20, flip=-1, expr="angry", s=0.95, **FISTS)
    sh(t, w(11, "maior") - 0.05, "corredor", (560, G - 360, 1.0), (520, G - 360, 1.05), cast=["beto", "diretora"])
    sfx((t + 1.15, "bodyfall", 0.8), (t + 1.3, "laugh_crowd", 0.4))
    ui(pow_(t + 1.15, w(11, "maior") - 0.05, "TROPEÇOU!"))
    t = w(11, "maior") - 0.05                                        # the missing posters on the board
    put(bet, t, 540, G, expr="worried", lookx=-0.5, looky=-0.4)
    sh(t, w(11, "o") - 0.05, "corredor", (540, G - 620, 1.2), (540, G - 640, 1.3), cast=["beto"], props=["cartazes"])
    cz.at(t, 0, x=540, y=G - 420, s=0.8)
    t = w(11, "o") - 0.05                                            # he imagines IT tonight
    put(bet, t, 540, G, expr="shock", shake=0.6)
    think(t, w(11, "aparecer"), 540, icon=4)
    sh(t, w(11, "aparecer") - 0.05, "corredor", close(540), push(close(540), 1.1), cast=["beto"], props=["b0"])
    t = w(11, "aparecer") - 0.05                                     # ROAR
    mon.at(t, 0, x=540, y=G + 520, s=1.0, sil=0.0, eyes=1.0, mouth=0.0, arm=0.0)
    mon.at(t + 0.1, 0.3, "out", mouth=1.0)
    sh(t, B1[11], "cidade_noite", (540, G - 420, 1.4), (540, G - 420, 1.6), props=["monstro"], e="out")
    f.shake(t + 0.1, 0.6, 25)
    sfx((t + 0.1, "roar", 1.0))

    # ===================================================================== 9. protect Letícia (60.52 .. 69.81)
    t = B0[12]
    put(bet, t, 380, G, expr="love")
    put(let, t, 760, G, flip=-1, expr="smile")
    sh(t, w(12, "objetivo") - 0.05, "praca", (560, G - 340, 1.2), (560, G - 340, 1.27), cast=["beto", "leticia"],
       front=CN.fg_leaves((560, G - 340, 1.2)))
    t = w(12, "objetivo") - 0.05                                     # daydream: together, hearts
    put(bet, t, 420, G, expr="love", armR=70, elbR=10)
    put(let, t, 660, G, flip=-1, expr="love", armR=70, elbR=10)
    f.effect(t, "hearts", w(12, "proteger") - t, x=540, y=G - 600, s=1.4, n=9)
    sh(t, w(12, "proteger") - 0.05, "sonho2", (540, G - 360, 1.25), (540, G - 380, 1.4), cast=["beto", "leticia"])
    sfx((t, "sparkle", 0.6))
    t = w(12, "proteger") - 0.05                                     # the hero pose
    put(bet, t, 540, G, expr="angry", **FLEX)
    f.effect(t, "rays", B1[12] - t, x=540, y=900)
    sh(t, B1[12], "praca", (540, G - 260, 1.4), (540, G - 300, 1.6), cast=["beto"])
    ui(tag(t + 0.05, B1[12] + 0.3, "MISSÃO: PROTEGER LETÍCIA"))
    sfx((t, "rise", 0.6))
    t = B0[13]                                                       # courage
    put(bet, t, 540, G, expr="effort", **FLEX)
    bet.at(t + 0.2, 0.25, "back", jump=30)
    bet.at(t + 0.45, 0.2, jump=0)
    sh(t, w(13, "prometeu") - 0.05, "praca", close(540), push(close(540), 1.1), cast=["beto"])
    ui(tag(w(13, "coragem") - 0.1, w(13, "prometeu") - 0.05, "CORAGEM: 3%"))
    t = w(13, "prometeu") - 0.05                                     # the promise
    put(bet, t, 400, G, expr="smug", armR=30, elbR=-130)
    put(let, t, 760, G, flip=-1, expr="happy")
    for k in range(6):
        bet.at(t + k * 0.15, 0.08, talk=(1.0 if k % 2 == 0 else 0.2))
    sh(t, w(13, "com") - 0.05, "praca", (580, G - 340, 1.25), (580, G - 340, 1.32), cast=["beto", "leticia"])
    ui(tag(t + 0.1, w(13, "com") - 0.05, "\"EU VOU TE PROTEGER!\""))
    t = w(13, "com") - 0.05                                          # she smiles: he is a wreck
    put(bet, t, 540, G, expr="shock", shake=0.8)
    tremble(bet, t, B1[13], 2.0)
    sweat(t, B1[13] - t, 540)
    f.effect(t, "glow", B1[13] - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    sh(t, B1[13], "praca", xclose(540), push(xclose(540), 1.12), cast=["beto"])

    # ===================================================================== 10. night: the costume (69.81 .. 76.94)
    t = B0[14]
    sh(t, w(14, "noite") + 0.25, "avenida", (540, 900, 0.85), (540, 900, 0.88))
    t = w(14, "noite") + 0.25                                        # same street, night
    sh(t, w(14, "beto") - 0.05, "cidade_noite", (540, 900, 0.88), (540, 900, 0.91))
    sfx((t, "crickets", 0.6))
    ui(tag(t + 0.05, w(14, "beto") - 0.05, "A NOITE CHEGOU..."))
    t = w(14, "beto") - 0.05                                         # dark clothes
    put(bet, t, 540, G, expr="smug")
    put(esc, t + 0.5, 540, G, expr="smug", **FISTS)
    bet.at(t + 0.5, 0, x=-3000)
    f.effect(t + 0.4, "puf", 0.5, x=540, y=G - 300, s=0.8, seed=3)
    sh(t, w(14, "um") - 0.05, "quarto_noite", med(540), push(med(540), 1.08), cast=["beto", "beto_escuro"])
    sfx((t + 0.4, "cloth", 0.7), (t + 0.45, "pop", 0.5))
    t = w(14, "um") - 0.05                                           # the hood, with ears
    put(esc, t, 540, G, expr="smug")
    put(cpz, t + 0.4, 540, G, expr="smug", **FLEX)
    esc.at(t + 0.4, 0, x=-3000)
    sh(t, w(14, "saiu") - 0.05, "quarto_noite", close(540), push(close(540), 1.1), cast=["beto_escuro", "beto_capuz"])
    sfx((t + 0.4, "cloth", 0.7))
    ui(tag(t + 0.45, w(14, "saiu") - 0.05, "MODO VIGILANTE"))
    t = w(14, "saiu") - 0.05                                         # sneaking to her house
    put(cpz, t, 560, G, expr="smug", flip=1)
    sneak(cpz, t, B1[14])
    cpz.walk(t, B1[14], 880)
    sh(t, B1[14], "bairro_noite", (820, G - 380, 1.05), (900, G - 380, 1.1), cast=["beto_capuz"])
    ui(tag(t + 0.1, B1[14], "CASA DA LETÍCIA"))
    steps(t, B1[14], "step_grass", 0.3, 0.3)

    # ===================================================================== 11. the weird walk, the noises (76.94 .. 84.68)
    t = B0[15]
    put(cpz, t, 300, G, expr="effort")
    sneak(cpz, t, w(15, "andar"), 0.26)
    cpz.walk(t, w(15, "andar"), 640)
    sh(t, w(15, "andar") - 0.05, "bairro_noite", (520, G - 330, 1.2), (580, G - 330, 1.25), cast=["beto_capuz"])
    t = w(15, "andar") - 0.05                                        # CRASH into the trash cans
    put(cpz, t, 300, G, expr="shock")
    cpz.walk(t, t + 0.5, 560, kind="run")
    cpz.at(t + 0.5, 0.2, "out", lean=-50, expr="dizzy", **ARMS_UP)
    lt.at(t, 0, x=760, y=G - 20, fall=0.0)
    lt.at(t + 0.5, 0, fall=1.0)
    f.punch(t + 0.5, 0.2)
    f.shake(t + 0.5, 0.4, 20)
    sh(t, w(15, "estranho") - 0.05, "bairro_noite", (560, G - 330, 1.1), (580, G - 330, 1.15), cast=["beto_capuz"],
       props=["latas"])
    sfx((t + 0.5, "metal_heavy", 1.0), (t + 0.6, "metal", 0.8), (t + 0.8, "metal", 0.6))
    ui(pow_(t + 0.5, w(15, "estranho"), "CRASH!"))
    t = w(15, "estranho") - 0.05                                     # his shadow on the wall: THE MONSTER
    put(cpz, t, 420, G + 120, expr="effort", s=0.9)
    sneak(cpz, t, w(15, "barulhos"), 0.3)
    som.at(t, 0, x=620, y=G - 160, s=0.75, a=0.0)
    som.at(t + 0.2, 0.4, a=1.0)
    sh(t, w(15, "barulhos") - 0.05, "bairro_noite", (560, G - 440, 0.95), (560, G - 440, 1.0),
       cast=["beto_capuz"], props=["sombra"])
    sfx((t + 0.3, "fiiiu_down", 0.5))
    t = w(15, "barulhos") - 0.05                                     # ...and he sneezes like a roar
    put(cpz, t, 540, G, expr="effort")
    cpz.at(t + 0.3, 0.15, "back", expr="angry", lean=-12, squash=1.08, talk=1.0, **ARMS_UP)
    f.effect(t + 0.35, "burst", 0.5, x=540, y=G - 380, s=1.2)
    f.shake(t + 0.35, 0.5, 20)
    sh(t, B1[15], "bairro_noite", xclose(540), push(xclose(540), 1.15), cast=["beto_capuz"])
    sfx((t + 0.35, "roar", 0.9))
    ui(pow_(t + 0.35, B1[15], "ATCHROOOAR!"))

    # ===================================================================== 12. "É ELE! É O MONSTRO!" (84.68 .. 89.28)
    t = B0[16]
    put(hom, t, 380, G, expr="worried", flip=-1, lookx=-1.0)
    sh(t, w(16, "gritou") - 0.05, "quarto_noite", (250, G - 450, 1.45), (230, G - 460, 1.55), cast=["homem"])
    t = w(16, "gritou") - 0.05                                       # what he sees: a hunched horned shape
    put(cpz, t, 560, G, expr="angry", s=0.9)
    sneak(cpz, t, w(16, "é", ) + 0.5)
    olh.at(t, 0, x=560, y=G - 390, s=0.3, a=1.0, z=900)
    sh(t, w(16, "é") + 0.05, "bairro_noite", (560, G - 330, 1.3), (560, G - 330, 1.4), cast=["beto_capuz"],
       props=["olhos"])
    t = w(16, "é") + 0.05                                            # screaming
    put(hom, t, 540, G, expr="shock", **POINT)
    hom.at(t, 0, flip=-1)
    tremble(hom, t, B1[16], 1.5)
    sh(t, B1[16], "quarto_noite", xclose(540), push(xclose(540), 1.15), cast=["homem"])
    ui(tag(t + 0.05, B1[16], "\"É ELE! É O MONSTRO!\""))
    sfx((t + 0.05, "ui_error", 0.6))
    olh.at(t, 0, a=0.0, z=-400)

    # ===================================================================== 13. the whole town chases him (89.28 .. 93.38)
    t = B0[17]
    crowd_at(t, [(-200, G + 40, 0.85), (40, G + 90, 0.9), (1100, G + 40, 0.85), (1320, G + 90, 0.9)],
             names=["e1", "e2", "e5", "e8"], expr="angry")
    for n, hd in (("e1", tocha), ("e2", frigideira), ("e5", tocha), ("e8", lanterna)):
        A[n].at(t, 0, hold=hd, armR=150, elbR=0)
    for n, x1 in (("e1", 250), ("e2", 400), ("e5", 700), ("e8", 900)):
        A[n].walk(t, w(17, "cidade"), x1, kind="run")
    A["e5"].at(t, 0, flip=-1)
    A["e8"].at(t, 0, flip=-1)
    sh(t, w(17, "cidade") - 0.05, "bairro_noite", (540, G - 380, 0.92), (540, G - 380, 0.96),
       cast=["e1", "e2", "e5", "e8"])
    sfx((t, "laugh_crowd", 0.0), (t + 0.1, "roar", 0.4))
    steps(t, w(17, "cidade"), gap=0.08, g=0.5)
    t = w(17, "cidade") - 0.05                                       # Beto runs for his life
    put(cpz, t, 200, G, expr="shock", **ARMS_UP)
    cpz.walk(t, w(17, "persegui-lo"), 900, kind="run")
    f.effect(t, "speed", w(17, "persegui-lo") - t)
    sh(t, w(17, "persegui-lo") - 0.05, "cidade_noite", (420, G - 330, 1.15), (860, G - 330, 1.15),
       cast=["beto_capuz"], e="lin")
    steps(t, w(17, "persegui-lo"), gap=0.08, g=0.5)
    t = w(17, "persegui-lo") - 0.05                                  # the mob behind him
    put(cpz, t, 900, G + 40, expr="cry", s=0.85, **ARMS_UP)
    cpz.walk(t, B1[17], 1300, kind="run")
    crowd_at(t, [(-100, G + 80, 0.85), (140, G + 120, 0.9), (380, G + 80, 0.85)], names=["e1", "e2", "e8"],
             expr="angry")
    for n, hd in (("e1", tocha), ("e2", frigideira), ("e8", lanterna)):
        A[n].at(t, 0, hold=hd, armR=150, elbR=0)
        A[n].walk(t, B1[17], A[n].value(t)["x"] + 400, kind="run")
    f.effect(t, "dust", B1[17] - t, x=500, y=G + 80, s=1.4)
    sh(t, B1[17], "cidade_noite", (540, 1000, 0.82), (700, 1000, 0.84), cast=["beto_capuz", "e1", "e2", "e8"])
    steps(t, B1[17], gap=0.07, g=0.5)

    # ===================================================================== 14. explaining; nobody believes (93.38 .. 98.73)
    t = B0[18]
    put(cpz, t, 540, G, expr="worried", armL=60, elbL=-60, armR=60, elbR=-60)
    for k in range(10):
        cpz.at(t + k * 0.18, 0.1, talk=(1.0 if k % 2 == 0 else 0.1))
    sh(t, w(18, "protegendo") - 0.05, "cidade_noite", close(540), push(close(540), 1.08), cast=["beto_capuz"])
    t = w(18, "protegendo") - 0.05                                   # pointing at Letícia's house
    put(cpz, t, 540, G, expr="cry", **POINT)
    sh(t, w(18, "mas") - 0.05, "cidade_noite", xclose(540), push(xclose(540), 1.1), cast=["beto_capuz"])
    ui(tag(B0[18] + 0.1, w(18, "mas") - 0.05, "\"EU SÓ ESTAVA PROTEGENDO!\""))
    t = w(18, "mas") - 0.05                                          # angry faces, torches
    crowd_at(t, [(160, G + 40, 1.0), (540, G + 80, 1.05), (920, G + 40, 1.0)], names=["e1", "diretora", "e5"],
             expr="angry")
    for n, hd in (("e1", tocha), ("diretora", frigideira), ("e5", tocha)):
        A[n].at(t, 0, hold=hd, armR=150, elbR=0)
    A["e5"].at(t, 0, flip=-1)
    for k in range(4):
        for n in ("e1", "diretora", "e5"):
            A[n].at(t + k * 0.3, 0.12, lookx=(0.6 if k % 2 == 0 else -0.6))
    sh(t, B1[18], "cidade_noite", (540, G - 330, 1.05), (540, G - 330, 1.12), cast=["e1", "diretora", "e5"],
       front=CN.fg_crowd((540, G - 330, 1.05)))
    ui(tag(t + 0.2, B1[18], "NINGUÉM ACREDITOU"))
    sfx((t + 0.1, "ui_error", 0.5))

    # ===================================================================== 15. the police (98.73 .. 104.12)
    t = B0[19]
    car.at(t, 0, x=-500, y=G + 40, flip=1)
    car.at(t, 0.9, "out", x=540)
    sh(t, w(19, "cercou") - 0.05, "cidade_noite", (540, G - 330, 1.0), (540, G - 330, 1.05), props=["carro"])
    ui(siren_tint(t, B1[22]))
    sfx((t, "beep", 0.6), (t + 0.7, "freada", 1.0), (t + 0.3, "beep", 0.5), (t + 1.0, "beep", 0.5))
    t = w(19, "cercou") - 0.05                                       # surrounded, flashlights
    put(cpz, t, 540, G - 40, s=0.9, expr="shock", **ARMS_UP)
    put(po1, t, 160, G + 60, expr="angry", hold=lanterna, armR=110, elbR=-10)
    put(po2, t, 920, G + 60, flip=-1, expr="angry", hold=lanterna, armR=110, elbR=-10)
    sh(t, w(19, "finalmente") - 0.05, "cidade_noite", (540, G - 360, 1.05), (540, G - 380, 1.12),
       cast=["beto_capuz", "policial", "policial2"])
    ui(tag(t + 0.1, w(19, "finalmente") - 0.05, "PARADO AÍ!"))
    t = w(19, "finalmente") - 0.05                                   # the dog-pile
    put(cpz, t, 540, G, expr="shock", **ARMS_UP)
    put(po1, t, 160, G, expr="angry", **ARMS_UP)
    put(po2, t, 920, G, flip=-1, expr="angry", **ARMS_UP)
    po1.at(t + 0.1, 0.35, "out", x=470, jump=200, lean=-40)
    po2.at(t + 0.1, 0.35, "out", x=610, jump=200, lean=40)
    f.effect(t + 0.45, "puf", 1.0, x=540, y=G - 260, s=1.6, seed=5)
    for n in ("beto_capuz", "policial", "policial2"):
        A[n].at(t + 0.55, 0, x=-3000)
    sh(t, w(19, "capturá-lo") - 0.05, "cidade_noite", (540, G - 330, 1.15), (540, G - 330, 1.2),
       cast=["beto_capuz", "policial", "policial2"])
    sfx((t + 0.45, "punch", 0.8), (t + 0.55, "bodyfall", 0.8), (t + 0.7, "punch_light", 0.6))
    ui(pow_(t + 0.45, w(19, "capturá-lo"), "PEGA!"))
    t = w(19, "capturá-lo") - 0.05                                   # cuffed
    put(cpz, t, 540, G, expr="cry", armL=20, elbL=-150, armR=20, elbR=-150, hold=algemas)
    put(po1, t, 300, G, expr="smug", **FISTS)
    put(po2, t, 780, G, flip=-1, expr="smug", **FISTS)
    sh(t, B1[19], "cidade_noite", (540, G - 340, 1.2), (540, G - 340, 1.27), cast=["beto_capuz", "policial",
                                                                                    "policial2"])
    ui(tag(t + 0.05, B1[19], "CAPTURADO!"))
    sfx((t + 0.1, "metal", 0.6))

    # ===================================================================== 16. the hood comes off (104.12 .. 109.07)
    t = B0[20]
    put(cpz, t, 540, G, expr="worried", armL=20, elbL=-150, armR=20, elbR=-150, hold=algemas)
    put(po1, t, 330, G, expr="smug", armR=150, elbR=-60)
    sh(t, w(20, "todos") - 0.05, "cidade_noite", (440, G - 400, 1.45), (460, G - 420, 1.55),
       cast=["beto_capuz", "policial"])
    for k in range(5):
        sfx((t + k * 0.2, "tick", 0.5 + 0.08 * k))
    t = w(20, "todos") - 0.05                                        # whoosh: the faces of the crowd
    crowd_at(t, [(140, G + 40, 0.95), (420, G + 70, 1.0), (700, G + 70, 1.0), (960, G + 40, 0.95)],
             names=["e1", "leticia", "diretora", "e5"], expr="shock", **ARMS_UP)
    A["diretora"].at(t, 0, flip=-1)
    A["e5"].at(t, 0, flip=-1)
    sh(t, B1[20], "cidade_noite", (540, G - 300, 1.05), (540, G - 300, 1.12),
       cast=["e1", "leticia", "diretora", "e5"])
    sfx((t, "fiiiu_down", 0.6))
    t = B0[21]                                                       # IT WAS BETO
    put(esc, t, 540, G, expr="smile", armL=20, elbL=-150, armR=20, elbR=-150, hold=algemas)
    f.effect(t, "flash", 0.25)
    sh(t, B1[21], "cidade_noite", xclose(540), push(xclose(540), 1.15), cast=["beto_escuro"])
    ui(name(t + 0.05, B1[21] + 0.3, "BETO?!"))
    sfx((t, "whoosh", 0.6), (t + 0.1, "ui_pop", 0.6))

    # ===================================================================== 17. too late: taken away (109.07 .. 114.77)
    t = B0[22]
    put(esc, t, 540, G, expr="sad", armL=20, elbL=-150, armR=20, elbR=-150, hold=algemas)
    put(po1, t, 330, G, expr="smug", **FISTS)
    put(po2, t, 760, G, flip=-1, expr="smug", **FISTS)
    esc.walk(t + 0.6, B1[22], 760)
    po1.walk(t + 0.6, B1[22], 560)
    po2.walk(t + 0.6, B1[22], 980)
    sh(t, B1[22], "cidade_noite", (560, G - 360, 1.1), (700, G - 360, 1.15), cast=["beto_escuro", "policial",
                                                                                   "policial2"])
    ui(tag(t + 0.1, B1[22], "TARDE DEMAIS"))
    sfx((t + 0.2, "sad", 0.5))
    t = B0[23]                                                       # the police station
    car.at(t, 0, x=-400, y=G + 140, flip=1, s=0.9)
    car.at(t, 0.9, "out", x=300)
    sh(t, w(23, "e") - 0.05, "delegacia_noite", (540, 900, 0.82), (540, 880, 0.86), props=["predio", "carro"])
    sfx((t + 0.7, "freada", 0.7))
    t = w(23, "e") - 0.05                                            # CLANG: the cell
    put(esc, t, 540, G, expr="cry")
    sh(t, B1[23], "cela", (540, G - 380, 1.1), (540, G - 380, 1.2), cast=["beto_escuro"], props=["grades", "janela"])
    sfx((t + 0.1, "metal_heavy", 1.0))
    ui(pow_(t + 0.1, B1[23], "PRESO!"))

    # ===================================================================== 18. "I'm innocent!" (114.77 .. 118.13)
    t = B0[24]
    put(esc, t, 540, G, expr="cry", armL=150, elbL=10, armR=150, elbR=10)
    for k in range(10):
        esc.at(t + k * 0.17, 0.1, talk=(1.0 if k % 2 == 0 else 0.1))
    sh(t, w(24, "provar") - 0.05, "cela", close(540), push(close(540), 1.08), cast=["beto_escuro"], props=["grades"])
    ui(tag(t + 0.1, w(24, "provar") - 0.05, "\"EU SOU INOCENTE!\""))
    t = w(24, "provar") - 0.05                                       # the officer eats a donut, not listening
    put(esc, t, 300, G - 40, s=0.9, expr="cry", armL=150, elbL=10, armR=150, elbR=10)
    put(po1, t, 760, G + 230, expr="smug", hold=donut_hand, armR=40, elbR=-130)
    for k in range(4):
        po1.at(t + k * 0.35, 0.15, talk=(1.0 if k % 2 == 0 else 0.0))
    sh(t, B1[24], "cela", (540, G - 300, 1.0), (540, G - 300, 1.06), cast=["beto_escuro", "policial"],
       props=["grades", "janela"])
    sfx((t + 0.3, "ui_pop", 0.4))

    # ===================================================================== 19. the real monster (118.13 .. end)
    t = B0[25]                                                       # it rises behind the police station
    prd.at(t, 0, x=540, y=G - 80)
    mon.at(t, 0, x=760, y=G - 300, s=1.0, sil=0.0, eyes=1.0, mouth=0.0, arm=0.0, z=-900)
    mon.at(t + 0.1, 1.2, "out", y=G - 620)
    sh(t, w(25, "apareceu") - 0.05, "delegacia_noite", (540, 760, 0.8), (540, 720, 0.84), props=["predio", "monstro"])
    sfx((t + 0.1, "roar", 0.6), (t + 0.2, "rise", 0.4))
    t = w(25, "apareceu") - 0.05                                     # Beto sees the eyes in the window, screams
    put(esc, t, 540, G, expr="shock", **ARMS_UP)
    tremble(esc, t, w(25, "da"), 2.4)
    jan.at(t, 0, k=0.0)
    jan.at(t + 0.1, 0.3, k=1.0)
    put(po1, t, 860, G + 230, flip=-1, expr="joy", hold=donut_hand, armR=40, elbR=-130)
    sh(t, w(25, "atrás") - 0.05, "cela", (520, 940, 0.88), (520, 940, 0.92), cast=["beto_escuro", "policial"],
       props=["grades", "janela"])
    ui(tag(t + 0.1, w(25, "atrás") - 0.05, "\"O MONSTRO! ALI!\""))
    sfx((t + 0.1, "ui_glitch", 0.7))
    t = w(25, "atrás") - 0.05                                        # the police laugh
    put(po1, t, 540, G, expr="joy")
    laugh(po1, t, w(25, "da"), 1)
    sh(t, w(25, "da") - 0.05, "cela", close(540), push(close(540), 1.08), cast=["policial"])
    ui(tag(t + 0.05, w(25, "da") - 0.05, "\"TÁ BOM, BETO...\""))
    sfx((t, "laugh_crowd", 0.5))
    t = w(25, "da") - 0.05                                           # and IT looks straight at us
    mon.at(t, 0, x=540, y=G + 520, s=1.0, sil=0.0, eyes=1.0, mouth=0.0, arm=0.0, z=-50)
    mon.at(t + 0.2, 0.4, "out", mouth=1.0)
    sh(t, BLACK, "delegacia_noite", (540, G - 420, 1.5), (540, G - 420, 2.1), props=["monstro"], e="out")
    sfx((t + 0.2, "roar", 1.0))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       tag(BLACK + 0.1, END + 1, "O MONSTRO CONTINUA SOLTO..."))

    # ===================================================================== captions: one word at a time
    words = [(x[0].strip('"'), x[1]) for ln in LN for x in ln["words"]]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "epic"), (B0[5], "light"), (B0[11], "epic"), (B0[12], "soft"), (B0[14], "epic"), (B0[20], "soft"),
            (B0[25], "epic")]


def make_music(path, dur):
    V.SECTIONS = SECTIONS
    V.make_music(path, dur)


def check(film):
    PS.CLIP = CLIP
    PS.check(film)


def main():
    film = build()
    if "--check" in sys.argv:
        check(film)
        return
    assert not [1 for a, b in film.cuts if b - a > 3.0]
    fdir = os.path.join(CLIP, "frames")
    if os.path.isdir(fdir):
        for x in os.listdir(fdir):
            os.remove(os.path.join(fdir, x))
    t0 = time.time()
    film.frame_ext = "jpg"
    n = render(film, fdir)
    print("drew %d frames in %.0fs" % (n, time.time() - t0), flush=True)
    make_music(os.path.join(CLIP, "audio", "music.wav"), film.duration)
    json.dump(sorted(s for s in film.sfx if s[2] > 0), open(os.path.join(CLIP, "sfx.json"), "w"))
    env = dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "22"))
    subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % film.duration], cwd=CLIP,
                   check=True, env=env)
    out = os.path.join(CLIP, "out.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(film.fps), "-i", os.path.join(fdir, "%04d.jpg"),
                    "-i", os.path.join(CLIP, "audio", "final_audio.wav"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("done ->", out, "total %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
