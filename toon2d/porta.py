"""'A porta dos 18 anos!' (Beto, 12; his grandpa, dad and big brother; the town's adults and kids).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/porta/audio/narracao_original.mp3).
Reuses the cenarios sets (avenue, bedroom) and the monstro houses street. New here: the giant door (a prop that
opens onto pure light: what is inside is never shown), its plaza by day and at dusk, the rope barrier, Beto's
fake-adult disguise and his secret plan.

python -m toon2d.nariz_voice porta && python -m toon2d.beto_voice porta   word timings
python -m toon2d.porta --check                                          check_*.jpg (one tile per shot)
python -m toon2d.porta                                                  out.mp4
"""
import copy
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
from . import scenes2 as S2
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN
from . import pensamentos as PS
from . import monstro as MS
from .engine import Film, render
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle, col
from .library import CROWD
from .vingadores import REST, ARMS_UP, FISTS, POINT, THINK, FLEX, med, close, xclose, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "porta")
G = S.FLOOR
X0, X1 = S.X0, S.X1

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END, BLACK, LN = TM["duration"], TM["black"], TM["lines"]


def _k(i, key):
    if isinstance(key, int):
        return key if key >= 0 else len(LN[i]["words"]) + key
    for k, (w_, s_, e_) in enumerate(LN[i]["words"]):
        if w_.lower().strip('.,!?…":—') == key:
            return k
    raise KeyError((i, key))


def w(i, key=0):
    return LN[i]["words"][_k(i, key)][1]


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [BLACK]

GOLD, LIGHT = 0xF2C230, 0xFFF4D0
DX, DY, DS = 540, G - 160, 0.9            # the door: centre x, base y, scale
AH = 1.24                                  # adults are this much taller than Beto (12)


# =========================================================================== the door
def _arch(l, r, top, spring):
    """Path: a rectangle from y=0 up to spring, closed by a half-circle arch (top = y of the arch's crown)."""
    p = skia.Path()
    p.moveTo(l, 0)
    p.lineTo(l, spring)
    p.arcTo(skia.Rect.MakeLTRB(l, top, r, top + (r - l)), 180, 180, False)
    p.lineTo(r, 0)
    p.close()
    return p


def portao(c, x, y, s=1.0, open=0.0, glow=0.4, red=0.0, flick=0.0):
    """The giant ancient door: stone arch with gold runes and a glowing '18', two carved wooden leaves.
    open=1 swings both leaves away and shows only blinding light (never what is inside)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(3):                                                       # steps
        shape(c, rrect_path(-620 + k * 50, -k * 40 - 40 + 40, 1240 - k * 100, 44, 8), 0xB8AFA2, w=6)
    outer = _arch(-520, 520, -1880, -1360)
    if red > 0.01:
        CN.glow(c, 0, -900, 1100, 0xFF2A2A, int(170 * red))
    CN.glow(c, 0, -900, 1000, 0xFFE9A8, int(60 + 80 * glow))
    shape(c, outer, 0x8E8696, w=9, k=0.12)
    rr = random.Random(3)                                                    # stone blocks
    c.save()
    c.clipPath(outer, doAntiAlias=True)
    for yy in range(-1900, 0, 110):
        off = 0 if (yy // 110) % 2 else 80
        for xx in range(-560 + off, 560, 160):
            sh = rr.choice((0x968EA0, 0x857D8F, 0x9C95A6))
            c.drawRect(skia.Rect.MakeXYWH(xx + 4, yy + 4, 152, 102), fill(sh, 160))
    for k in range(9):                                                       # ivy on the left pillar
        c.drawCircle(-500 + (k % 3) * 18, -1300 + k * 120, 26, fill(0x4E9A49))
        c.drawCircle(-470 + (k % 2) * 20, -1260 + k * 120, 20, fill(0x6CB863))
    c.restore()
    c.drawPath(outer, stroke(INK, 9))
    inner = _arch(-390, 390, -1640, -1250)
    for a in range(0, 181, 15):                                              # gold runes around the arch
        r_ = math.radians(180 + a)
        rx, ry = math.cos(r_) * 455, -1250 + math.sin(r_) * 455
        E._star4(c, rx, ry, 18, GOLD, 255)
    for sd in (-1, 1):
        for k in range(6):
            E._star4(c, sd * 455, -1120 + k * 190, 14, GOLD, 220)
    if open > 0.01:                                                          # pure light, nothing else
        c.save()
        c.clipPath(inner, doAntiAlias=True)
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(0, -700), 900,
                                                   [col(0xFFFFFF, 255), col(LIGHT, 255), col(0xFFD98A, 255)]))
        c.drawRect(skia.Rect.MakeLTRB(-400, -1700, 400, 0), g)
        for k in range(10):
            a = math.radians(k * 36 + flick * 40)
            c.drawPath(poly_path([(0, -700), (math.cos(a) * 1200 - 60, -700 + math.sin(a) * 1200),
                                  (math.cos(a) * 1200 + 60, -700 + math.sin(a) * 1200)]), fill(0xFFFFFF, 90))
        c.restore()
    else:
        c.drawPath(inner, fill(0x1A1020))
    c.save()                                                                 # the two leaves
    c.clipPath(inner, doAntiAlias=True)
    lw = 390 * (1 - 0.88 * min(1.0, open))
    for sd in (-1, 1):
        l, r = (-390, -390 + lw) if sd < 0 else (390 - lw, 390)
        if lw < 2:
            continue
        S._vgrad(c, l, -1700, r, 0, 0x6B3F24, 0x4A2A16)
        nb = 5
        for k in range(1, nb):
            xx = l + (r - l) * k / nb
            c.drawLine(xx, -1700, xx, 0, stroke(0x3A2010, 5))
        for yy in (-1350, -850, -300):
            c.drawRect(skia.Rect.MakeLTRB(l, yy, r, yy + 46), fill(0x2A2A30))
            for k in range(6):
                c.drawCircle(l + (r - l) * (k + 0.5) / 6, yy + 23, 7, fill(0x8A8A92))
        if open < 0.3:                                                       # carved panel + ring
            cx = sd * 200
            shape(c, rrect_path(cx - 120, -1150, 240, 300, 20), 0x5A341C, w=5)
            E._star4(c, cx, -1000, 50, GOLD, 200)
            c.drawCircle(sd * 70, -640, 50, stroke(0xC9A230, 12))
        c.drawPath(skia.Path.Rect(skia.Rect.MakeLTRB(l, -1700, r, 0)), fill(0x000000, int(120 * open)))
    c.restore()
    c.drawPath(inner, stroke(INK, 8))
    if open < 0.05:
        a = int(255 * (0.4 + 0.6 * glow))
        CN.glow(c, 0, -800, 240, 0xFFF1B8, int(a * 0.7))                      # light leaking from the seam
        c.drawLine(0, -1620, 0, -10, stroke(0xFFF6D0, 5 + 5 * glow, a))
        shape(c, rrect_path(-34 - 70, -470, 68, 110, 14), GOLD, w=5)            # keyhole
        c.drawCircle(-70, -430, 14, fill(0xFFF6D0, a))
        c.drawPath(poly_path([(-80, -430), (-60, -430), (-55, -380), (-85, -380)]), fill(0xFFF6D0, a))
    ec = 0xFF3A3A if red > 0.5 else GOLD                                     # the '18' keystone
    CN.glow(c, 0, -1760, 230, ec, int(150 + 90 * glow))
    shape(c, ellipse_path(0, -1760, 125, 125), 0x3A2E44, w=8)
    c.drawCircle(0, -1760, 105, stroke(ec, 10))
    text(c, "18", 0, -1720, 120, ec)
    for sd in (-1, 1):                                                       # braziers
        bx = sd * 640
        shape(c, rrect_path(bx - 40, -520, 80, 520, 10), 0x5A5662, w=6)
        shape(c, poly_path([(bx - 90, -560), (bx + 90, -560), (bx + 50, -500), (bx - 50, -500)]), 0x3A3640, w=6)
        fl = 1 + 0.12 * math.sin(flick * 9 + sd)
        CN.glow(c, bx, -640, 200, 0xFF9A3C, 180)
        shape(c, poly_path([(bx - 60, -560), (bx - 10, -560 - 170 * fl), (bx + 20, -600), (bx + 50, -700 * fl / 1.1),
                            (bx + 60, -560)], smooth=True), 0xFF8A3D, w=4)
        shape(c, poly_path([(bx - 30, -565), (bx, -660 * fl), (bx + 30, -565)], smooth=True), 0xFFE066, w=0)
    c.restore()
    if open > 0.01:                                                          # light spilling over the square
        c.drawPath(poly_path([(x - 350 * s, y), (x + 350 * s, y), (x + 900 * s, y + 900), (x - 900 * s, y + 900)]),
                   fill(0xFFF4D0, int(110 * open)))
        CN.glow(c, x, y - 700 * s, 1100 * s, 0xFFF6D8, int(150 * open))


def corda(c, x, y, s=1.0):
    """Velvet rope with gold posts on both sides of the entrance + the sign."""
    for (a, b) in ((x - 470, x - 230), (x + 230, x + 470)):
        p = skia.Path()
        p.moveTo(a, y - 150)
        p.quadTo((a + b) / 2, y - 70, b, y - 150)
        c.drawPath(p, stroke(0xB0182E, 20))
        for px in (a, b):
            shape(c, rrect_path(px - 12, y - 170, 24, 170, 8), GOLD, w=4)
            circle(c, px, y - 176, 20, GOLD, w=4)
    sx = x - 700
    c.drawLine(sx, y, sx, y - 330, stroke(0x5A3A22, 12))
    shape(c, rrect_path(sx - 170, y - 560, 340, 240, 16), 0xFFFFFF, w=6)
    c.drawRect(skia.Rect.MakeXYWH(sx - 160, y - 550, 320, 60), fill(0xE2453C))
    text(c, "PROIBIDO", sx, y - 503, 46, 0xFFFFFF)
    text(c, "MENORES", sx, y - 440, 50, INK)
    text(c, "DE 18 ANOS", sx, y - 385, 46, INK)
    c.drawCircle(sx + 125, y - 360, 0, fill(INK))


# =========================================================================== sets
def _largo(c, tarde):
    if tarde:
        S._vgrad(c, X0, -900, X1, 1250, 0x2E2460, 0xFF9A5A)
    else:
        S._vgrad(c, X0, -900, X1, 1250, 0x6EC1F5, 0xFFE3C2)
        for (x, y, s_) in ((-300, -420, 1.2), (1300, -560, 1.0), (300, -700, 0.8)):
            S._cloud(c, x, y, s_)
    CN.skyline(c, 1000, 0x8E6E9E if tarde else 0xB5CBE6, 6, 300, 800)
    for (x, wd, h, wall) in ((-660, 420, 1150, 0xF3C9A0), (-260, 330, 820, 0xA9D3E8),
                             (1060, 330, 820, 0xF6D08B), (1360, 420, 1150, 0xC6B4E3)):
        CN.building(c, x, wd, 1250, h, wall, seed=x, balcony=True)
    for k in range(6):                                                       # colonnade behind the door (soft)
        cx = 100 + k * 176
        c.drawRect(skia.Rect.MakeLTRB(cx - 22, 760, cx + 22, 1250), fill(0xE9E1D2, 150))
        c.drawRect(skia.Rect.MakeLTRB(cx - 34, 740, cx + 34, 770), fill(0xD8CFBE, 160))
    c.drawRect(skia.Rect.MakeLTRB(60, 700, 1020, 745), fill(0xD8CFBE, 160))
    S._vgrad(c, X0, 1250, X1, 2600, 0xD9C9AE, 0xBFAE92)                       # cobblestones
    for k in range(1, 8):
        c.drawOval(skia.Rect.MakeLTRB(DX - 260 * k * 1.6, DY - 40 * k + 20, DX + 260 * k * 1.6, DY + 140 * k),
                   stroke(0xA8977C, 5))
    for a in range(-80, 81, 20):
        r = math.radians(90 + a)
        c.drawLine(DX, DY, DX + math.cos(r) * 2400, DY + math.sin(r) * 1400, stroke(0xA8977C, 4))
    for x in (-430, 1510):
        CN.tree(c, x, 1260, 1.0, seed=x)
    for x in (-120, 1200):
        CN.lamp(c, x, 1290, 600, on=tarde)
    CN.planter(c, -300, 1330, 1.0, seed=2)
    CN.planter(c, 1380, 1330, 1.0, seed=5)
    CN.string_lights(c, -600, 60, 380, on=tarde)
    CN.string_lights(c, 1020, 1700, 380, on=tarde)
    if tarde:
        c.drawRect(skia.Rect.MakeLTRB(X0, -1000, X1, 2700), fill(0x4A2A6A, 60))
        for x in (-120, 1200):
            CN.glow(c, x + 70, 1290 - 600 + 8, 240, 0xFFD27A, 200)


def largo(c):
    _largo(c, False)


def largo_tarde(c):
    _largo(c, True)


def luz(c):
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 700), 1600, [col(0xFFFFFF), col(LIGHT), col(0xFFC870)]))
    c.drawRect(skia.Rect.MakeLTRB(X0, -1000, X1, 2700), g)
    for k in range(16):
        a = math.radians(k * 22.5)
        c.drawPath(poly_path([(540, 700), (540 + math.cos(a) * 3000 - 120, 700 + math.sin(a) * 3000),
                              (540 + math.cos(a) * 3000 + 120, 700 + math.sin(a) * 3000)]), fill(0xFFFFFF, 80))


S.SCENES.update(largo=largo, largo_tarde=largo_tarde, luz=luz)


# =========================================================================== props
def plano(c, x, y, s=1.0, k=1.0):
    """Beto's secret plan, written line by line (k = how much is written)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-3)
    shape(c, rrect_path(-440, -620, 880, 640, 10), 0xFFFDF2, w=7, k=0.05)
    for j in range(9):
        c.drawLine(-410, -470 + j * 58, 410, -470 + j * 58, stroke(0xBFD9F2, 3))
    text(c, "PLANO SECRETO", 0, -530, 70, 0xE2453C)
    items = ["1. ESPERAR A RUA ESVAZIAR", "2. BIGODE FALSO + CHAPÉU", "3. FINGIR TER 18 ANOS",
             "4. ENTRAR NA PORTA!!!", "PLANO B: CATAPULTA"]
    n = k * len(items)
    for j, it in enumerate(items):
        if n <= j:
            break
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-430, -500 + j * 100, -430 + 860 * min(1.0, n - j), -400 + j * 100))
        text(c, it, -20, -430 + j * 100, 50, 0x2F5DA8 if j < 4 else 0x9A9AA0)
        if j == 4:
            c.drawLine(-330, -446 + j * 100, 290, -446 + j * 100, stroke(0xE2453C, 6))
        c.restore()
    if n > 2:                                                                  # doodles: mustache, door, arrow
        c.drawPath(poly_path([(250, -330), (300, -350), (340, -330), (380, -350), (430, -330), (340, -310)],
                             smooth=True), fill(INK))
    if n > 4:
        dp = _arch(-60, 60, -180, -120)
        dp.offset(330, -60)
        shape(c, dp, 0x8B5A3C, w=5)
        c.drawLine(180, -120, 290, -130, stroke(0xE2453C, 8))
        c.drawPath(poly_path([(290, -150), (320, -130), (288, -108)]), fill(0xE2453C))
    c.restore()


def lampada(c, x, y, s=1.0, a=0.0):
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(255 * min(1.0, a)))
    CN.glow(c, x, y, 200 * s, 0xFFE066, 200)
    S2.bulb(c, x, y, s)
    c.restore()


def keyhole_pov(t0, t1):
    """What Beto sees through the keyhole: only light."""
    def fn(c, t):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x120A08))
        p = skia.Path()
        p.addCircle(540, 820, 230)
        p.addPoly([skia.Point(440, 900), skia.Point(640, 900), skia.Point(720, 1400), skia.Point(360, 1400)], True)
        c.save()
        c.clipPath(p, doAntiAlias=True)
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 950), 700, [col(0xFFFFFF), col(LIGHT),
                                                                                  col(0xFFD98A)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), g)
        c.restore()
        CN.glow(c, 540, 950, 500, 0xFFF6D0, 90)
    return (t0, t1, fn)


def fx_confetti(c, u, x=540, y=0, s=1.0, seed=7):
    r = random.Random(seed)
    for _ in range(70):
        x0, sp, ph = x + r.uniform(-700, 700) * s, r.uniform(0.7, 1.3), r.uniform(0, 1)
        yy = y - 900 * s + (u * 2200 * sp + ph * 300) * s
        cc = r.choice((0xE2453C, 0xFFD23C, 0x3D7CC9, 0x69DB7C, 0xFF8FB1, 0xB46BFF))
        c.save()
        c.translate(x0 + math.sin(u * 12 + ph * 6) * 30 * s, yy)
        c.rotate(u * 720 * sp + ph * 360)
        c.drawRect(skia.Rect.MakeXYWH(-10 * s, -5 * s, 20 * s, 10 * s), fill(cc))
        c.restore()


def fx_quest(c, u, x, y, s=1.0, seed=2):
    """Question marks popping around the head."""
    r = random.Random(seed)
    for k in range(4):
        ph = (u * 2.5 + k / 4) % 1.0
        a = r.uniform(-2.4, -0.7)
        d = 150 + 160 * ph
        qx, qy = x + math.cos(a) * d * s, y + math.sin(a) * d * s
        al = int(255 * min(1, ph * 5) * min(1, (1 - ph) * 3))
        p = skia.Paint(AntiAlias=True, Color=col(0xFFD23C, al))
        o = skia.Paint(AntiAlias=True, Color=col(INK, al), Style=skia.Paint.kStroke_Style, StrokeWidth=8)
        from .gfx import font
        fnt = font(int(110 * s), "Montserrat-900.ttf")
        c.drawString("?", qx - 30 * s, qy, fnt, o)
        c.drawString("?", qx - 30 * s, qy, fnt, p)


E.FX.update(confetti=fx_confetti, quest=fx_quest)


def bolo18(c, x, y):
    S.cake(c, x, y + 40, 1.1)
    text(c, "18", x, y - 10, 56, 0xE2453C)


def bengala(c, x, y):
    c.drawLine(x, y, x + 10, y + 330, stroke(0x6B3F24, 14))
    c.drawArc(skia.Rect.MakeLTRB(x - 40, y - 30, x + 10, y + 20), 180, 180, False, stroke(0x6B3F24, 14))


def lapis(c, x, y):
    c.drawLine(x, y, x + 40, y - 110, stroke(0xFFD23C, 18))
    c.drawLine(x + 36, y - 100, x + 44, y - 122, stroke(INK, 8))


# =========================================================================== looks
def chapeu(c, look, p, x, y, R):
    shape(c, rrect_path(x - R * 1.3, y - R * 0.78, R * 2.6, R * 0.22, R * 0.1), 0x3A2E24, w=6)
    shape(c, rrect_path(x - R * 0.82, y - R * 1.45, R * 1.64, R * 0.75, R * 0.25), 0x4A3A2C, w=6)
    c.drawRect(skia.Rect.MakeLTRB(x - R * 0.8, y - R * 0.92, x + R * 0.8, y - R * 0.78), fill(0xB0182E))


def looks():
    L = MS.looks()
    big = lambda lk, h=AH: (lambda n: (setattr(n, "height", h), n)[1])(copy.copy(lk))
    L["pai"] = big(L["pai"])
    L["avo"] = ch.Look(skin="light", shirt=0x8C6E54, pants=0x5A5A60, shoes=0x3A2A20, hair=0xDADADA,
                       hair_style="short", eyes=0x4A2A14, extras=("glasses", "mustache"), height=1.16, width=1.1)
    L["irmao"] = ch.Look(skin="light", shirt=0xE2453C, pants=0x2E3240, shoes=0xF2F2F2, hair=0x5A3A22,
                         hair_style="spiky", eyes=0x4A2A14, height=1.2, width=0.98)
    L["jovem"] = ch.Look(skin="tan", shirt=0xFFB13C, pants=0x3A5A8C, shoes=0xF2F2F2, hair=0x1E1410,
                         hair_style="short", eyes=0x2A1A10, height=1.2)
    for k, e in zip(("a1", "a2", "a3", "a4", "a5", "a6"), ("e1", "e2", "e4", "e5", "e7", "e8")):
        L[k] = big(L[e])
    d = copy.copy(L["beto"])                                                 # the 'adult' disguise: a huge coat
    d.shirt = d.sleeve = d.dress = 0x8B6B4A
    d.pants, d.width = 0x5A4A3A, 1.5
    d.extras = {"mustache", "glasses"}
    d.fx = dict(head=chapeu)
    L["beto_disfarce"] = d
    return L


# =========================================================================== the film
def build():
    f = Film(END, fps=30)
    L = looks()
    BT._LOOKS.update(L)
    ADULTS = ["a1", "a2", "a3", "a4", "a5", "a6"]
    names = ["beto", "beto_disfarce", "pai", "avo", "irmao", "jovem"] + ADULTS + ["e3", "e6"]
    A = {n: f.actor(n, L[n], x=-3000, y=G) for n in names}
    bet, dis, pai, avo, irm, jov = (A[k] for k in ("beto", "beto_disfarce", "pai", "avo", "irmao", "jovem"))
    H = {n: L[n].height for n in names}

    def put(a, t, x, y=G, **kw):
        kw.setdefault("helm", 0.0)
        kw.setdefault("pants", 0.0)
        kw.setdefault("hold", None)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def hide(a, t):
        a.at(t, 0, x=-3000)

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

    def head(x, y=G, s=1.0, n="beto"):
        return x, y - 414 * s * H[n]

    def cl(x, n="beto", z=2.3):                                            # close-up on anyone's face
        return x, G - 410 * H[n] + 10, z

    def talk(a, t0, t1, rate=0.16):
        k = 0
        while t0 + k * rate < t1:
            a.at(t0 + k * rate, rate * 0.6, talk=(1.0 if k % 2 == 0 else 0.1))
            k += 1
        a.at(t1, 0.1, talk=0.0)

    def joyjump(a, t0, t1, h=70, rate=0.32):
        a.at(t0, 0.1, expr="joy", **ARMS_UP)
        k = 0
        while t0 + k * rate < t1:
            a.at(t0 + k * rate, rate * 0.5, "out", jump=(h if k % 2 == 0 else 0),
                 armL=(160 if k % 2 == 0 else 120), armR=(160 if k % 2 == 0 else 120))
            k += 1

    def steps(t0, t1, kind="step_concrete", gap=0.18, g=0.4):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    door = f.prop("porta", portao, x=DX, y=DY, s=DS, open=0.0, glow=0.4, red=0.0, flick=0.0, z=-700)
    door.at(0, END, "lin", flick=END)
    rope = f.prop("corda", corda, x=DX, y=G - 60, s=1.0, z=-80)
    pl = f.prop("plano", plano, x=540, y=G - 260, s=1.0, k=0.0, z=900)
    bulb = f.prop("lampada", lampada, x=-3000, y=0, s=1.0, a=0.0, z=2000)
    bub = f.prop("b0", PS.bubble, x=-3000, y=0, s=0.8, a=0.0, icon=0, z=2000)
    DOOR = ["porta", "corda"]

    def opn(t, d=0.5):
        door.at(t, d, "out", open=1.0)
        sfx((t, "door_open", 0.9), (t + 0.05, "rise", 0.5))

    def shut(t, d=0.45):
        door.at(t, d, open=0.0)
        sfx((t + d - 0.05, "door_close", 1.0), (t + d, "thud", 0.6))

    def enter(a, t0, t1, x0, n):
        """Walk from x0 into the open door; gone at t1 (light flash)."""
        put(a, t0, x0, G, s=1.0, expr="happy", flip=(1 if x0 < DX else -1))
        a.walk(t0, t1 - 0.05, DX, y1=DY + 20)
        a.at(t1 - 0.3, 0.25, s=0.86)
        hide(a, t1)
        f.effect(t1 - 0.05, "glow", 0.5, x=DX, y=DY - 500, s=1.0, color=0xFFF6D8)
        sfx((t1 - 0.05, "whoosh", 0.5))

    def leave(a, t0, x1, t1, n, jump=True):
        """Burst out of the open door into the square, overjoyed."""
        put(a, t0, DX, DY + 20, s=0.86, expr="joy", **ARMS_UP)
        a.at(t0 + 0.05, 0.3, "out", s=1.0)
        a.walk(t0, t0 + 0.6, x1, y1=G)
        if jump:
            joyjump(a, t0 + 0.6, t1)
        f.effect(t0, "sparkle", 0.8, x=DX, y=DY - 400, s=1.2)
        sfx((t0 + 0.1, "sparkle", 0.6), (t0 + 0.2, "boing", 0.4))

    def think(t0, t1, x, y=G, s=1.0, icon=14, bs=0.6, n="beto"):
        hx, hy = head(x, y, s, n)
        bub.at(t0, 0, x=hx + 175 * bs, y=hy - 400 * bs + 40, s=bs, icon=icon, a=0.0)
        bub.at(t0, 0.18, "back", a=1.0)
        bub.at(t1 - 0.12, 0.12, a=0.0)
        sfx((t0, "pop", 0.6))

    def quest(t, d, x, y=G, s=1.0, n="beto"):
        hx, hy = head(x, y, s, n)
        f.effect(t, "quest", d, x=hx, y=hy, s=s)

    WIDE = (DX, 760, 0.82)                                                   # the whole door + the square
    DOORC = (DX, 860, 1.05)

    # ===================================================================== 1. the town and its door (0 .. 3.92)
    t = 0.0
    crowd = [("a1", -80, 300), ("a2", 300, 700), ("a4", 1200, 760), ("e3", 760, 480), ("a5", 1500, 1000)]
    for n, x0, x1 in crowd:
        put(A[n], t, x0, G + 40, expr="happy", flip=(1 if x1 > x0 else -1))
        A[n].walk(t, 1.6, x1)
    sh(t, 1.6, "avenida", (1150, 1000, 0.86), (360, 1000, 0.9), cast=[n for n, _, _ in crowd], e="lin")
    ui(rule(0.05, B1[0], "AOS 18 ANOS, TODO MUNDO TEM QUE ENTRAR NA PORTA"))
    sfx((0.0, "whoosh", 0.7))
    t = 1.6                                                                  # crane up to the giant door
    for n, x in (("a1", 120), ("a3", 980), ("e6", 300)):
        put(A[n], t, x, G + 120, expr="happy", lookx=(0.5 if x < DX else -0.5), looky=-0.5)
    sh(t, w(0, "misteriosa") - 0.05, "largo", (DX, 1250, 0.8), WIDE, cast=["a1", "a3", "e6"], props=DOOR)
    sfx((t, "rise", 0.6))
    t = w(0, "misteriosa") - 0.05                                            # the glowing '18'
    sh(t, B1[0], "largo", (DX, 260, 1.15), (DX, 180, 1.35), props=["porta"])
    sfx((t + 0.1, "sparkle", 0.6))

    # ===================================================================== 2. the 18 rule (3.92 .. 13.27)
    t = B0[1]                                                                # an 18th birthday
    put(jov, t, 540, G, expr="joy", hold=bolo18, armR=40, elbR=-110)
    put(A["a2"], t, 220, G + 20, flip=1, expr="joy", **ARMS_UP)
    put(A["a5"], t, 860, G + 20, flip=-1, expr="joy", **ARMS_UP)
    f.effect(t, "confetti", w(1, "precisava") - t, x=540, y=0, s=1.0)
    sh(t, w(1, "precisava") - 0.05, "bairro", (540, G - 420, 1.15), (540, G - 440, 1.22),
       cast=["jovem", "a2", "a5"])
    ui(pow_(w(1, "18") - 0.05, w(1, "precisava") - 0.05, "18 ANOS!"))
    sfx((t, "applause", 0.7), (w(1, "18"), "ding", 0.6))
    t = w(1, "precisava") - 0.05                                             # to the door; a last wave goodbye
    put(jov, t, 380, G + 40, expr="smile", flip=1)
    jov.walk(t, t + 1.0, DX - 60, y1=G)
    jov.at(t + 1.1, 0.25, flip=-1, expr="happy", armR=160, elbR=20)
    for k in range(4):
        jov.at(t + 1.35 + k * 0.2, 0.1, armR=(150 if k % 2 else 175))
    put(A["a2"], t, -120, G + 180, flip=1, expr="happy", armR=160, elbR=20)
    put(A["a5"], t, 120, G + 200, flip=1, expr="cry", armR=160, elbR=20)
    sh(t, B1[1], "largo", (DX - 80, 980, 0.9), (DX - 40, 960, 0.94), cast=["jovem", "a2", "a5"], props=DOOR)
    steps(t, t + 1.0)

    t = B0[2]                                                                # little ones try to follow
    put(A["e3"], t, -200, G + 160, expr="happy", flip=1)
    put(A["e6"], t, -420, G + 200, expr="happy", flip=1)
    A["e3"].walk(t, w(2, "não") - 0.05, 260, kind="run")
    A["e6"].walk(t, w(2, "não") - 0.05, 80, kind="run")
    put(jov, t, DX, G - 20, expr="happy", flip=-1)
    sh(t, w(2, "não") - 0.05, "largo", (300, 1000, 0.9), (380, 1000, 0.94), cast=["e3", "e6", "jovem"], props=DOOR)
    ui(rule(t + 0.05, B1[2], "MENORES DE 18 NÃO PODEM NEM CHEGAR PERTO"))
    steps(t, w(2, "não"), gap=0.12)
    t = w(2, "não") - 0.05                                                   # the door's voice: NO!
    door.at(t, 0.2, red=1.0)
    door.at(w(2, "nem") - 0.1, 0.2, red=0.0)
    put(A["e3"], t, 360, G + 120, expr="shock", **ARMS_UP)
    put(A["e6"], t, 160, G + 140, expr="shock", **ARMS_UP)
    f.shake(t + 0.05, 0.5, 22)
    sh(t, w(2, "nem") - 0.05, "largo", (380, 820, 0.85), (380, 820, 0.9), cast=["e3", "e6"], props=DOOR)
    ui(pow_(t + 0.05, w(2, "nem") - 0.05, "\"MENORES, NÃO!\""))
    sfx((t + 0.05, "boom", 0.8), (t + 0.1, "ui_error", 0.6))
    t = w(2, "nem") - 0.05                                                   # run away, watch from far
    put(A["e3"], t, 360, G + 120, expr="shock", flip=-1, **ARMS_UP)
    put(A["e6"], t, 160, G + 140, expr="shock", flip=-1, **ARMS_UP)
    A["e3"].walk(t, t + 0.8, -260, kind="run")
    A["e6"].walk(t, t + 0.8, -420, kind="run")
    for n, x in (("e3", -260), ("e6", -420)):
        A[n].at(t + 0.9, 0.2, flip=1, expr="worried", lookx=1.0)
    f.effect(t, "dust", 0.8, x=260, y=G + 140, s=1.0)
    sh(t, B1[2], "largo", (80, 1000, 0.95), (20, 1000, 0.98), cast=["e3", "e6"], props=["corda"])
    steps(t, t + 0.8, gap=0.1)

    # ===================================================================== 3. in... and out, beaming (13.27 .. 21.12)
    t = B0[3]
    opn(t + 0.1)
    enter(jov, t, t + 1.6, DX - 40, "jovem")
    shut(t + 1.8)
    sh(t, t + 2.5, "largo", DOORC, push(DOORC, 1.05), cast=["jovem"], props=DOOR)
    t = B0[3] + 2.5
    opn(t)
    leave(jov, t + 0.3, DX + 60, w(3, "como") - 0.05, "jovem")
    sh(t, w(3, "como") - 0.05, "largo", (DX, 1000, 1.0), (DX, 1020, 1.08), cast=["jovem"], props=DOOR)
    sfx((t + 0.5, "applause", 0.6))
    t = w(3, "como") - 0.05                                                  # the town is amazed; hugs
    shut(t)
    put(jov, t, 560, G, expr="joy", **ARMS_UP)
    for n, x, fl in (("a2", 260, 1), ("a5", 840, -1)):
        put(A[n], t, x, G + 10, flip=fl, expr="shock", **ARMS_UP)
        A[n].at(t + 1.2, 0.3, expr="joy", x=(430 if fl > 0 else 690), armL=60, elbL=-60, armR=60, elbR=-60)
    jov.at(t + 1.2, 0.3, armL=70, elbL=-50, armR=70, elbR=-50)
    f.effect(t + 1.4, "hearts", B1[3] - t - 1.4, x=560, y=G - 600, s=1.1)
    sh(t, t + 1.15, "largo", (560, G - 420, 1.05), (560, G - 420, 1.12), cast=["a2", "jovem", "a5"])
    sh(t + 1.15, B1[3], "largo", (560, G - 440, 1.35), (560, G - 440, 1.42), cast=["a2", "jovem", "a5"])
    ui(rule(t + 0.05, B1[3], "TODO MUNDO SAI EXTREMAMENTE FELIZ"))
    sfx((t + 0.1, "ui_pop", 0.5), (t + 1.3, "laugh_crowd", 0.4))

    # ===================================================================== 4. grandpa (21.12 .. 24.12)
    t = B0[4]
    opn(t + 0.1)
    put(avo, t, DX - 260, G, expr="smile", flip=1, hold=bengala, armR=20, elbR=-30)
    avo.walk(t, w(4, "voltou") - 0.15, DX, y1=DY + 20)
    avo.at(w(4, "voltou") - 0.4, 0.3, s=0.86)
    hide(avo, w(4, "voltou") - 0.1)
    sh(t, w(4, "voltou") - 0.05, "largo", (DX - 60, 900, 1.0), (DX - 20, 900, 1.04), cast=["avo"], props=DOOR)
    ui(name(t + 0.1, w(4, "voltou") - 0.05, "AVÔ"))
    steps(t, w(4, "voltou") - 0.2, gap=0.3, g=0.3)
    t = w(4, "voltou") - 0.05                                                # out like he won the lottery
    put(avo, t, 540, G, expr="joy", **ARMS_UP)
    joyjump(avo, t, B1[4], h=90, rate=0.3)
    f.effect(t, "coins", B1[4] - t + 0.3, x=540, y=G - 300, s=1.0)
    sh(t, B1[4], "largo", cl(540, "avo", 1.6), push(cl(540, "avo", 1.6), 1.1), cast=["avo"])
    ui(tag(t + 0.05, B1[4], "GANHOU NA LOTERIA?!"))
    sfx((t, "coin", 0.7), (t + 0.3, "coin", 0.6), (t + 0.6, "coin", 0.6))
    shut(B1[4] - 0.4)

    # ===================================================================== 5. dad (24.12 .. 26.79)
    t = B0[5]
    opn(t + 0.05)
    put(pai, t, DX + 260, G, expr="smile", flip=-1)
    pai.walk(t, w(5, "voltou") - 0.15, DX, y1=DY + 20)
    pai.at(w(5, "voltou") - 0.4, 0.3, s=0.86)
    hide(pai, w(5, "voltou") - 0.1)
    sh(t, w(5, "voltou") - 0.05, "largo", (DX + 60, 880, 1.0), (DX + 20, 880, 1.04), cast=["pai"], props=DOOR)
    ui(name(t + 0.05, w(5, "voltou") - 0.05, "PAI"))
    t = w(5, "voltou") - 0.05                                                # ear-to-ear grin
    put(pai, t, 540, G, expr="joy", armL=150, elbL=20, armR=150, elbR=20)
    pai.at(t + 0.1, 0.2, "back", jump=50)
    pai.at(t + 0.3, 0.2, jump=0)
    f.effect(t, "sparkle", 0.8, x=540, y=G - 520, s=1.0)
    sh(t, t + 0.68, "largo", cl(540, "pai", 2.0), push(cl(540, "pai", 2.0), 1.08), cast=["pai"])
    sfx((t, "sparkle", 0.5))
    t = t + 0.68                                                             # Beto: ?!
    put(bet, t, 540, G, expr="shock", looky=-0.2)
    quest(t, B1[5] - t + 0.6, 540)
    sh(t, B1[5], "largo", xclose(540), push(xclose(540), 1.08), cast=["beto"])
    sfx((t, "tick", 0.5))

    # ===================================================================== 6. big brother (26.79 .. 33.68)
    t = B0[6]
    opn(t + 0.05)
    put(irm, t, DX - 280, G, expr="smug", flip=1)
    irm.walk(t, w(6, "voltou") - 0.15, DX, y1=DY + 20)
    irm.at(w(6, "voltou") - 0.4, 0.3, s=0.86)
    hide(irm, w(6, "voltou") - 0.1)
    put(bet, t, DX - 560, G + 160, expr="worried", flip=1, lookx=1.0)
    sh(t, w(6, "voltou") - 0.05, "largo", (DX - 160, 900, 0.95), (DX - 120, 900, 1.0), cast=["irmao", "beto"],
       props=DOOR)
    ui(name(t + 0.1, w(6, "voltou") - 0.05, "IRMÃO (18)"))
    t = w(6, "voltou") - 0.05
    leave(irm, t, DX + 80, w(6, "sem") - 0.05, "irmao")
    sh(t, w(6, "sem") - 0.05, "largo", (DX, 960, 1.0), (DX, 980, 1.06), cast=["irmao"], props=DOOR)
    t = w(6, "sem") - 0.05                                                   # telling everyone... nothing
    shut(t)
    put(irm, t, 640, G, expr="joy", flip=-1, armL=150, elbL=40, armR=120, elbR=-60)
    for k in range(6):
        irm.at(t + k * 0.2, 0.12, armL=(160 if k % 2 else 110), armR=(150 if k % 2 else 90), jump=(20 if k % 2 else 0))
    talk(irm, t, w(6, "que") - 0.1)
    put(pai, t, 120, G + 30, expr="happy", flip=1, lookx=1.0)
    put(avo, t, 340, G + 50, expr="happy", flip=1, lookx=1.0)
    put(bet, t, 900, G + 40, s=1.0, expr="worried", flip=-1, lookx=-1.0)
    sh(t, w(6, "que") - 0.05, "largo", (520, G - 440, 0.98), (520, G - 440, 1.04),
       cast=["pai", "avo", "irmao", "beto"])
    t = w(6, "que") - 0.05
    put(irm, t, 540, G, expr="joy", armL=150, elbL=40, armR=150, elbR=40)
    talk(irm, t, B1[6] - 0.3)
    f.effect(t, "sparkle", B1[6] - t, x=540, y=G - 560, s=1.1)
    sh(t, B1[6], "largo", cl(540, "irmao", 2.0), push(cl(540, "irmao", 2.0), 1.1), cast=["irmao"])
    ui(tag(t + 0.05, B1[6], "\"FOI INCRÍVEL!\""))

    # ===================================================================== 7. Beto, 12 (33.68 .. 38.37)
    t = B0[7]
    put(bet, t, 540, G, expr="worried", lookx=0.4)
    sh(t, w(7, "e") - 0.05, "largo", close(540), push(close(540), 1.1), cast=["beto"],
       front=CN.fg_leaves(close(540)))
    ui(name(t + 0.05, w(7, "e") + 0.4, "BETO, 12 ANOS"))
    sfx((t, "ding", 0.5))
    t = w(7, "e") - 0.05                                                     # tiny Beto, giant door
    put(bet, t, DX - 380, G + 170, expr="shock", flip=1, looky=-0.8, lookx=0.6)
    sh(t, w(7, "o") - 0.05, "largo", (DX - 120, 780, 0.8), (DX - 100, 760, 0.84), cast=["beto"], props=DOOR)
    ui(rule(t + 0.05, B1[7], "BETO TEM 12 ANOS E PRECISA DESCOBRIR O SEGREDO"))
    t = w(7, "o") - 0.05
    put(bet, t, 540, G, expr="shock", looky=-0.5)
    quest(t, B1[7] - t + 0.3, 540)
    f.effect(t, "shine", B1[7] - t, x=540, y=G - 430, s=0.8)
    sh(t, B1[7], "largo", xclose(540), push(xclose(540), 1.14), cast=["beto"])
    sfx((t + 0.1, "tick", 0.5), (t + 0.6, "tick", 0.5))

    # ===================================================================== 8. every single day (38.37 .. 49.03)
    days = [("a1", "SEGUNDA", "in"), ("a4", "TERÇA", "out"), ("a3", "QUARTA", "in"), ("a2", "QUINTA", "out"),
            ("a6", "SEXTA", "out")]
    ts = [B0[8], B0[8] + 1.25, B0[8] + 2.5, B0[9], B0[9] + 2.3, w(9, "mas") - 0.05]
    for k, (n, day, way) in enumerate(days):
        t0, t1 = ts[k], ts[k + 1]
        if way == "in":
            opn(t0)
            enter(A[n], t0, t1 - 0.1, DX + (300 if k % 2 else -300), n)
        else:
            door.at(t0, 0, open=1.0)
            sfx((t0, "door_open", 0.7))
            leave(A[n], t0 + 0.05, DX + (220 if k % 2 else -220), t1, n)
        door.at(t1 - 0.12, 0.1, open=0.0)
        cast = [n]
        if k == 2:                                                           # Beto spying, every day
            put(bet, t0, DX - 430, G + 220, expr="worried", flip=1, lookx=1.0)
            cast.append("beto")
        if k == 3:                                                           # hugs the family
            put(A["a5"], t0, DX - 420, G + 60, expr="joy", flip=1, armL=60, elbL=-60, armR=60, elbR=-60)
            cast.append("a5")
        sh(t0, t1, "largo", (DX + (40 if k % 2 else -40), 940, 0.95), (DX, 940, 1.0), cast=cast, props=DOOR)
        ui(pow_(t0 + 0.05, t1, day + "!"))
        sfx((t0 + 0.05, "ui_pop", 0.4))
        if way == "out":
            f.effect(t0 + 0.3, "confetti", t1 - t0, x=DX, y=0, s=0.9, seed=k)
    ui(rule(B0[8] + 0.05, B1[8], "A PORTA FUNCIONA TODOS OS DIAS"))
    t = w(9, "mas") - 0.05                                                   # 'what's in there?' -> zipped lips
    put(A["a6"], t, 700, G, expr="joy", flip=-1)
    put(bet, t, 300, G + 20, expr="worried", flip=1, armL=60, elbL=-60, armR=60, elbR=-60)
    talk(bet, t, t + 1.0)
    A["a6"].at(t + 1.0, 0.2, armR=40, elbR=-150, expr="smug", lookx=0.6)
    A["a6"].at(t + 1.5, 0, flip=1)
    A["a6"].walk(t + 1.5, B1[9], 1200)
    bet.at(t + 1.6, 0.2, expr="angry", **FISTS)
    sh(t, B1[9], "largo", (500, G - 420, 1.05), (520, G - 420, 1.1), cast=["beto", "a6"])
    ui(rule(t + 0.05, B1[9], "NINGUÉM EXPLICA O QUE TEM DO OUTRO LADO"))
    sfx((t + 1.0, "ui_pop", 0.5))

    # ===================================================================== 9. the forbidden question (49.03 .. 58.35)
    t = B0[10]
    put(pai, t, 760, G, expr="happy", flip=-1)
    put(bet, t, -100, G + 20, expr="worried", flip=1)
    bet.walk(t, w(10, "o") - 0.2, 420, kind="run")
    sh(t, w(10, "o") - 0.05, "bairro", (420, G - 420, 0.95), (480, G - 420, 1.0), cast=["beto", "pai"])
    steps(t, w(10, "o") - 0.2, gap=0.12)
    t = w(10, "o") - 0.05                                                    # tugging dad's sleeve
    put(pai, t, 700, G, expr="happy", flip=-1, looky=0.4)
    put(bet, t, 420, G, expr="worried", flip=1, looky=-0.5, armR=100, elbR=-20)
    for k in range(5):
        bet.at(t + k * 0.3, 0.15, lean=(8 if k % 2 == 0 else -4), armR=(110 if k % 2 else 90))
    talk(bet, t, w(10, "mas") - 0.2)
    sh(t, w(10, "mas") - 0.05, "bairro", (560, G - 450, 1.2), (560, G - 460, 1.28), cast=["beto", "pai"])
    ui(tag(t + 0.05, w(10, "mas") - 0.05, "\"PAI, O QUE TEM LÁ DENTRO?\""))
    t = w(10, "mas") - 0.05                                                  # a mysterious smile
    put(pai, t, 540, G, expr="smug", **THINK)
    pai.at(t + 0.5, 0.4, lean=-6)
    sh(t, B1[10], "bairro", cl(540, "pai", 2.2), push(cl(540, "pai", 2.2), 1.12), cast=["pai"])
    sfx((t + 0.3, "sparkle", 0.4))
    t = B0[11]
    put(pai, t, 540, G, expr="smug", armR=40, elbR=-140)
    talk(pai, t, w(11, "quando") - 0.15)
    sh(t, w(11, "quando") - 0.05, "bairro", cl(540, "pai", 1.6), push(cl(540, "pai", 1.6), 1.08), cast=["pai"])
    ui(tag(t + 0.05, B1[11], "\"QUANDO COMPLETAR 18 ANOS!\""))
    t = w(11, "quando") - 0.05                                               # outraged
    put(bet, t, 540, G, expr="angry", **FISTS)
    for k in range(4):
        bet.at(t + k * 0.25, 0.12, jump=(30 if k % 2 == 0 else 0))
    f.effect(t, "glow", B1[11] - t, x=540, y=G - 430, s=0.35, color=0xFF3A2A)
    sh(t, B1[11], "bairro", xclose(540), push(xclose(540), 1.12), cast=["beto"])
    ui(pow_(t + 0.3, B1[11], "6 ANOS?!"))
    sfx((t + 0.1, "thud", 0.7), (t + 0.35, "thud", 0.7), (t + 0.3, "ui_error", 0.5))

    # ===================================================================== 10. curiosity grows (58.35 .. 71.13)
    t = B0[12]
    put(bet, t, 300, G, expr="worried", flip=1, **THINK)
    bet.walk(t, t + 0.8, 780)
    bet.at(t + 0.8, 0.1, flip=-1)
    bet.walk(t + 0.9, w(12, "cada") - 0.05, 380)
    sh(t, w(12, "cada") - 0.05, "quarto", med(560), push(med(560), 1.05), cast=["beto"])
    steps(t, w(12, "cada"), "step_wood", 0.25, 0.3)
    t = w(12, "cada") - 0.05
    put(bet, t, 540, G, expr="shock", shake=0.6)
    quest(t, B1[12] - t + 0.3, 540)
    sh(t, B1[12], "quarto", xclose(540), push(xclose(540), 1.12), cast=["beto"])
    ui(tag(t + 0.05, B1[12], "CURIOSIDADE: 1000%"))
    sfx((t, "rise", 0.5))
    t = B0[13]                                                               # the keyhole
    KX, KY = DX - 70 * DS, DY - 430 * DS
    put(bet, t, KX - 90, G, expr="smug", flip=1, jump=0)
    bet.at(t + 0.2, 0.3, jump=G - KY - 414 - 10, armL=150, elbL=10, armR=150, elbR=10, blink=0.5)
    sh(t, t + 1.15, "largo", (KX - 60, KY + 40, 1.6), (KX - 40, KY + 30, 1.7), cast=["beto"], props=["porta"])
    sfx((t + 0.2, "cloth", 0.4))
    ui(keyhole_pov(t + 1.15, w(13, "encostar") - 0.05))
    sh(t + 1.15, w(13, "encostar") - 0.05, "largo", (KX, KY, 2.0), props=["porta"])
    ui(pow_(t + 1.3, w(13, "encostar") - 0.05, "SÓ LUZ?!"))
    sfx((t + 1.2, "sparkle", 0.4))
    t = w(13, "encostar") - 0.05                                             # ear on the door... slip!
    put(bet, t, DX + 90, G, expr="worried", flip=-1, lean=-14, lookx=1.0, armL=170, elbL=0)
    bet.at(t + 1.0, 0.25, "out", lean=-70, y=G + 30, expr="shock", **ARMS_UP)
    bet.at(t + 1.25, 0.1, lean=-82)
    f.effect(t + 1.25, "stars", w(13, "até") - t - 1.2, x=DX + 20, y=G - 200, s=0.8)
    f.punch(t + 1.25, 0.2)
    sh(t, w(13, "até") - 0.05, "largo", (DX + 80, G - 380, 1.25), (DX + 60, G - 340, 1.3), cast=["beto"],
       props=["porta"])
    sfx((t + 0.2, "wood_knock", 0.4), (t + 1.25, "bodyfall", 0.9))
    ui(pow_(t + 1.25, w(13, "até") - 0.05, "TUM!"))
    t = w(13, "até") - 0.05                                                  # interrogating the grown-ups
    put(A["a4"], t, 700, G, expr="smug", flip=-1, looky=0.3)
    put(bet, t, 380, G + 20, expr="worried", flip=1, **POINT)
    talk(bet, t, t + 0.8)
    A["a4"].at(t + 0.7, 0.2, flip=1, looky=-0.6, expr="smug")
    A["a4"].walk(t + 0.8, w(13, "quem") - 0.05, 1150)
    sh(t, w(13, "quem") - 0.05, "largo", (560, G - 440, 1.05), (600, G - 440, 1.1), cast=["beto", "a4"])
    ui(tag(t + 0.05, w(13, "quem") - 0.05, "\"O QUE TEM LÁ?\" \"FIU-FIU...\""))
    sfx((t + 0.8, "fiiiu", 0.4))
    t = w(13, "quem") - 0.05
    put(irm, t, 700, G, expr="smug", flip=-1, armR=40, elbR=-150)
    put(bet, t, 360, G + 20, expr="worried", flip=1, armL=60, elbL=-60, armR=60, elbR=-60)
    talk(bet, t, t + 0.6)
    irm.at(t + 0.9, 0, flip=1)
    irm.walk(t + 0.9, B1[13], 1200, kind="run")
    sh(t, B1[13], "largo", (540, G - 440, 1.05), (560, G - 440, 1.1), cast=["beto", "irmao"])
    ui(tag(t + 0.05, B1[13], "\"SEGREDO!\""))
    sfx((t + 0.9, "whoosh", 0.5))
    t = B0[14]                                                               # nobody tells
    put(bet, t, 540, G + 40, expr="sad", armL=10, elbL=0, armR=10, elbR=0)
    for n, x0, x1 in (("a1", 300, -400), ("a3", 800, 1500), ("a5", 200, -500)):
        put(A[n], t, x0, G - 80, expr="smug", flip=(1 if x1 > x0 else -1))
        A[n].walk(t, B1[14], x1)
    sh(t, B1[14], "largo_tarde", (540, G - 380, 1.0), (540, G - 380, 1.06), cast=["a1", "a3", "a5", "beto"],
       props=DOOR)
    ui(tag(t + 0.05, B1[14], "NINGUÉM CONTA NADA..."))
    sfx((t, "crickets", 0.6), (t + 0.3, "sad", 0.4))

    # ===================================================================== 11. the plan (71.13 .. 77.68)
    t = B0[15]
    put(bet, t, 540, G, expr="worried", **THINK)
    think(t + 0.2, w(15, "ideia"), 540, icon=14)
    sh(t, w(15, "ideia") - 0.05, "quarto", (560, G - 500, 1.25), (560, G - 520, 1.35), cast=["beto"], props=["b0"])
    t = w(15, "ideia") - 0.05                                                # the lightbulb!
    put(bet, t, 540, G, expr="joy", **POINT)
    bulb.at(t, 0, x=540, y=G - 414 - 250, s=1.0, a=0.0)
    bulb.at(t + 0.05, 0.15, "back", a=1.0)
    bulb.at(w(15, "se") - 0.1, 0.05, a=0.0)
    f.effect(t + 0.05, "shine", 0.6, x=540, y=G - 430, s=0.8)
    sh(t, w(15, "se") - 0.05, "quarto", (540, G - 520, 2.0), (540, G - 520, 2.2), cast=["beto"], props=["lampada"])
    sfx((t + 0.05, "ding", 0.9))
    t = w(15, "se") - 0.05                                                   # writing the plan
    pl.at(t, 0, k=0.0)
    pl.at(t + 0.1, w(15, "entraria") - t - 0.2, "lin", k=1.0)
    sh(t, w(15, "entraria") - 0.05, "quarto", (540, G - 560, 1.55), (540, G - 560, 1.62), props=["plano"])
    for k in range(10):
        sfx((t + 0.1 + k * 0.2, "tick", 0.35))
    t = w(15, "entraria") - 0.05                                             # evil grin
    put(bet, t, 540, G, expr="smug", hold=lapis, armR=40, elbR=-130)
    bet.at(t + 0.2, 0.4, lean=6)
    sh(t, B1[15], "quarto", xclose(540), push(xclose(540), 1.14), cast=["beto"])
    ui(tag(t + 0.05, B1[15], "PLANO INFALÍVEL"))
    sfx((t + 0.1, "laugh_crowd", 0.0))

    # ===================================================================== 12-13. disguise, queue, slip in (77.68 .. 83.47)
    t = B0[16]                                                               # waiting for the street to empty
    put(bet, t, -40, G + 260, expr="smug", flip=1, lookx=1.0, squash=0.8)
    for n, x0, x1 in (("a2", 500, 1400), ("a4", 760, 1600), ("e3", 300, 1300)):
        put(A[n], t, x0, G + 40, expr="happy", flip=1)
        A[n].walk(t, w(16, "colocou") - 0.05, x1)
    sh(t, w(16, "colocou") - 0.05, "largo_tarde", (340, 1000, 0.9), (300, 1000, 0.93),
       cast=["beto", "a2", "a4", "e3"], props=DOOR, front=CN.fg_leaves((340, 1000, 0.9)))
    ui(tag(t + 0.05, w(16, "colocou") - 0.05, "ESPERANDO A RUA ESVAZIAR..."))
    sfx((t + 0.3, "tick", 0.4), (t + 0.9, "tick", 0.4), (t + 1.5, "tick", 0.4))
    t = w(16, "colocou") - 0.05                                              # PUF: a 'grown-up'
    put(bet, t, 540, G, expr="smug", **FISTS)
    put(dis, t + 0.35, 540, G, expr="smug", **FLEX)
    hide(bet, t + 0.35)
    f.effect(t + 0.25, "puf", 0.6, x=540, y=G - 320, s=0.9, seed=3)
    sh(t, w(16, "em") - 0.05, "largo_tarde", (540, G - 380, 1.3), (540, G - 380, 1.38), cast=["beto", "beto_disfarce"])
    ui(tag(t + 0.4, w(16, "em") - 0.05, "DISFARCE DE ADULTO"))
    sfx((t + 0.25, "puf", 0.8), (t + 0.3, "cloth", 0.6))
    t = w(16, "em") - 0.05                                                   # in line with the adults: almost caught
    put(A["a1"], t, 260, G, expr="happy", flip=1)
    put(dis, t, 540, G + 10, expr="smug", flip=1, jump=40)
    put(A["a3"], t, 820, G, expr="neutral", flip=-1, looky=0.6)
    A["a3"].at(t + 0.3, 0.2, expr="worried", looky=0.8)
    dis.at(t + 0.3, 0.2, expr="worried", lookx=-1.0, jump=70)
    dis.at(t + 0.7, 0.2, expr="smile", jump=40)
    f.effect(t + 0.3, "sweat", w(16, "conseguiu") - t - 0.3, x=540, y=G - 470, s=1.0)
    sh(t, w(16, "conseguiu") - 0.05, "largo_tarde", (540, G - 460, 1.15), (540, G - 460, 1.22),
       cast=["a1", "beto_disfarce", "a3"])
    ui(pow_(t + 0.35, w(16, "conseguiu") - 0.05, "HMMM...?"))
    sfx((t + 0.3, "ui_glitch", 0.5))
    t = w(16, "conseguiu") - 0.05                                            # slips in behind someone
    opn(t, 0.3)
    enter(A["a1"], t, t + 0.6, DX - 100, "a1")
    put(dis, t + 0.05, DX - 300, G + 20, expr="smug", flip=1)
    dis.walk(t + 0.05, B1[16] - 0.05, DX, kind="run", y1=DY + 30)
    dis.at(t + 0.5, 0.15, flip=-1, expr="joy")
    dis.at(t + 0.75, 0.1, flip=1)
    sh(t, B1[16], "largo_tarde", (DX - 80, 900, 0.95), (DX - 40, 900, 1.0), cast=["a1", "beto_disfarce"], props=DOOR)
    steps(t, B1[16], gap=0.1)

    # ===================================================================== 14. through the door (83.47 .. 88.61)
    t = B0[17]                                                               # his face, lit by the light
    hide(dis, t)
    put(dis, t, 540, G, expr="shock", looky=-0.3, armL=40, elbL=-40, armR=40, elbR=-40)
    dis.at(t + 0.6, 0.3, expr="love")
    f.effect(t, "rays", w(17, "estava") - t + 0.2, x=540, y=900, s=1.2, color=0xFFFFFF)
    sh(t, w(17, "estava") - 0.05, "luz", close(540), push(close(540), 1.12), cast=["beto_disfarce"])
    sfx((t, "rise", 0.8), (t + 0.2, "sparkle", 0.7))
    t = w(17, "estava") - 0.05                                               # the door closes behind him
    hide(dis, t)
    door.at(t, 0, open=1.0)
    door.at(t + 0.1, w(17, "porta") - t - 0.4, "lin", open=0.0)
    sfx((t + 0.1, "door_open", 0.5), (w(17, "porta") - 0.3, "door_close", 1.0), (w(17, "porta") - 0.25, "boom", 0.6))
    sh(t, w(17, "porta") - 0.05, "largo_tarde", (DX, 860, 0.9), (DX, 860, 0.96), props=DOOR)
    t = w(17, "porta") - 0.05                                                # silence
    door.at(t, 0, glow=0.4)
    door.at(t, B1[17] - t, "lin", glow=1.0)
    sh(t, B1[17], "largo_tarde", (DX, 640, 1.5), (DX, 640, 1.7), props=["porta"])
    sfx((t, "crickets", 0.6))

    # ===================================================================== 15. it opens again (88.61 .. end)
    t = B0[18]
    door.at(t, 0, glow=0.5)
    for n, x, fl in (("pai", 160, 1), ("avo", 380, 1), ("irmao", 900, -1)):
        put(A[n], t, x, G + 80, expr="worried", flip=fl, lookx=(0.8 * fl))
        A[n].at(t + 0.6, 0.2, lookx=-0.6 * fl)
        A[n].at(t + 1.1, 0.2, lookx=0.8 * fl)
    sh(t, w(18, "a") - 0.05, "largo_tarde", (DX, 960, 0.9), (DX, 960, 0.94), cast=["pai", "avo", "irmao"],
       props=DOOR)
    ui(tag(t + 0.05, w(18, "a") - 0.05, "\"CADÊ O BETO?\""))
    t = w(18, "a") - 0.05                                                    # it creaks open: blinding light
    door.at(t + 0.2, 1.0, "out", open=1.0)
    for n, x, fl in (("pai", 160, 1), ("avo", 380, 1), ("irmao", 900, -1)):
        put(A[n], t, x, G + 80, expr="shock", flip=fl, lookx=0.8 * fl)
        A[n].at(t + 0.5, 0.2, armL=170, elbL=60, armR=170, elbR=60, squash=0.94)
    sh(t, B1[18], "largo_tarde", (DX, 900, 0.85), (DX, 880, 0.9), cast=["pai", "avo", "irmao"], props=DOOR)
    sfx((t + 0.2, "door_open", 1.0), (t + 0.3, "rise", 0.8))

    t = B0[19]                                                               # walking out slowly, beaming
    put(bet, t, 540, G, expr="love", s=0.9)
    bet.at(t, w(19, "pulando") - t, "lin", s=1.0)
    f.effect(t, "rays", w(19, "pulando") - t + 0.2, x=540, y=900, s=1.2, color=0xFFFFFF)
    f.effect(t, "sparkle", w(19, "pulando") - t, x=540, y=G - 430, s=1.0)
    sh(t, w(19, "pulando") - 0.05, "luz", close(540), push(close(540), 1.12), cast=["beto"])
    sfx((t, "sparkle", 0.7))
    t = w(19, "pulando") - 0.05                                              # jumping, celebrating
    put(bet, t, DX, G, expr="joy", **ARMS_UP)
    joyjump(bet, t, w(19, "como"), h=110, rate=0.28)
    f.effect(t, "confetti", w(19, "como") - t + 0.5, x=DX, y=0, s=1.0)
    sh(t, w(19, "como") - 0.05, "largo_tarde", (DX, 980, 1.0), (DX, 960, 1.06), cast=["beto"], props=DOOR)
    sfx((t, "applause", 0.6), (t + 0.1, "boing", 0.5), (t + 0.66, "boing", 0.5), (t + 1.22, "boing", 0.5))
    t = w(19, "como") - 0.05                                                 # hugging everyone
    door.at(t, 0, open=0.0)
    put(avo, t, 360, G, expr="shock", flip=1)
    put(bet, t, 620, G, expr="joy", flip=-1, armL=60, elbL=-60, armR=60, elbR=-60)
    bet.at(t + 0.2, 0.25, x=480)
    avo.at(t + 0.5, 0.3, expr="happy", armL=60, elbL=-60, armR=60, elbR=-60)
    f.effect(t + 0.4, "hearts", B1[19] - t, x=420, y=G - 600, s=1.0)
    sh(t, B1[19], "largo_tarde", (440, G - 460, 1.25), (440, G - 460, 1.32), cast=["avo", "beto"])
    sfx((t + 0.3, "cloth", 0.6))

    t = B0[20]                                                               # 'what happened?!'
    put(pai, t, 540, G, expr="shock", **ARMS_UP)
    talk(pai, t + 0.3, w(20, "mas") - 0.3)
    sh(t, w(20, "mas") - 0.05, "largo_tarde", cl(540, "pai", 1.7), push(cl(540, "pai", 1.7), 1.08), cast=["pai"])
    ui(tag(t + 0.05, w(20, "mas") - 0.05, "\"BETO?! O QUE ACONTECEU?\""))
    t = w(20, "mas") - 0.05                                                  # laughing too hard to answer
    put(bet, t, 540, G, expr="joy")
    k = 0
    while t + k * 0.18 < B1[20]:
        bet.at(t + k * 0.18, 0.1, lean=(10 if k % 2 == 0 else 2), jump=(12 if k % 2 == 0 else 0),
               talk=(1.0 if k % 2 == 0 else 0.3))
        k += 1
    sh(t, B1[20], "largo_tarde", close(540), push(close(540), 1.18), cast=["beto"], e="lin")
    ui(tag(t + 0.05, B1[20], "\"CA... HAHAHA... CA...\""))
    sfx((t, "laugh_crowd", 0.0))
    t = B0[21]                                                               # CARACA!
    put(bet, t, 540, G, expr="joy", **ARMS_UP)
    bet.at(t + 0.05, 0.1, talk=1.0)
    f.effect(t, "shine", 1.0, x=540, y=G - 430, s=0.9)
    sh(t, B1[21], "largo_tarde", xclose(540), push(xclose(540), 1.15), cast=["beto"], e="lin")
    ui(pow_(t + 0.1, B1[21], "CARACA!"))
    f.shake(t + 0.1, 0.4, 18)
    sfx((t + 0.1, "boom", 0.6))
    t = B0[22]                                                               # FOI INCRÍVEL!
    put(bet, t, 540, G, expr="joy", **ARMS_UP)
    joyjump(bet, t, B1[22], h=140, rate=0.3)
    f.effect(t, "confetti", B1[22] - t + 0.6, x=540, y=0, s=1.1, seed=11)
    f.effect(t, "burst", 0.6, x=540, y=G - 400, s=1.4)
    sh(t, B1[22], "largo_tarde", (540, G - 430, 1.15), (540, G - 430, 1.2), cast=["beto"])
    ui(pow_(t + 0.05, B1[22], "FOI INCRÍVEL!"))
    sfx((t, "applause", 0.8), (t + 0.05, "sparkle", 0.7))

    t = B0[23]                                                               # the family is speechless
    for n, x, fl in (("pai", 180, 1), ("avo", 540, 1), ("irmao", 900, -1)):
        put(A[n], t, x, G + 40, expr="shock", flip=fl, **ARMS_UP)
    sh(t, w(23, "por") - 0.05, "largo_tarde", (540, G - 480, 1.05), (540, G - 480, 1.12),
       cast=["pai", "avo", "irmao"])
    sfx((t, "fiiiu_down", 0.4))
    t = w(23, "por") - 0.05                                                  # everyone who went in, still happy
    put(bet, t, DX, G + 40, expr="joy", **ARMS_UP)
    joyjump(bet, t, w(23, "porta"), h=90)
    for n, x in (("a1", 120), ("jovem", 320), ("a4", 780), ("a6", 980)):
        put(A[n], t, x, G - 20, expr="joy", flip=(1 if x < DX else -1))
        joyjump(A[n], t + 0.15 * (x % 3), w(23, "porta"), h=50, rate=0.36)
    f.effect(t, "confetti", w(23, "porta") - t + 0.4, x=DX, y=0, s=1.0, seed=4)
    sh(t, w(23, "porta") - 0.05, "largo_tarde", WIDE, push(WIDE, 1.05),
       cast=["a1", "jovem", "a4", "a6", "beto"], props=DOOR)
    sfx((t, "applause", 0.6))
    t = w(23, "porta") - 0.05                                                # a wink to us
    put(bet, t, 540, G, expr="joy", blink=0.0, armR=150, elbR=40)
    bet.at(t + 0.4, 0.1, blink=1.0)
    bet.at(t + 0.7, 0.1, blink=0.0)
    sh(t, B1[23], "largo_tarde", xclose(540), push(xclose(540), 1.1), cast=["beto"])
    sfx((t + 0.4, "ding", 0.5))
    t = B0[24]                                                               # ...but what IS in there?
    door.at(t, 0, glow=0.6)
    door.at(t, B1[24] - t, "lin", glow=1.0)
    sh(t, w(24, "existia") - 0.05, "largo_tarde", (DX, 860, 0.95), (DX, 800, 1.1), props=DOOR)
    sfx((t, "rise", 0.4))
    t = w(24, "existia") - 0.05                                              # into the keyhole
    KX, KY = DX - 70 * DS, DY - 430 * DS
    sh(t, BLACK, "largo_tarde", (KX, KY, 1.4), (KX, KY + 10, 4.0), props=["porta"], e="lin")
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       tag(BLACK + 0.05, END + 1, "O QUE VOCÊ ACHA QUE TEM LÁ?"))
    sfx((BLACK - 0.3, "boom", 0.7))

    # ===================================================================== captions: one word at a time
    words = [(x[0].strip('"—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "soft"), (B0[3], "light"), (B0[12], "soft"), (B0[15], "light"), (B0[17], "soft"), (B0[19], "epic"),
            (B0[24], "soft")]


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
