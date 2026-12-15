"""'Beto se apaixonou pela mãe do João!' (Beto, his best friend João, João's mom, the town's people in love).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/mae/audio/el_raw.mp3), long pauses
trimmed and played 1.205x so it fits 2:02 (narracao_original.mp3), no word cut.
New here: the floating heart (a head hook: size, cap, box, blush keys in the pose, so it follows every move),
João's house (hallway, living room with a sofa to jump over), the chase.

python -m toon2d.nariz_voice mae && python -m toon2d.beto_voice mae   word timings (hand-fixed script.json)
python -m toon2d.maejoao --check                                     check_*.jpg (one tile per shot)
python -m toon2d.maejoao                                             out.mp4
"""
import copy
import json
import math
import os
import subprocess
import sys
import time

import skia

from . import character as ch
from . import engine as E
from . import scenes as S
from . import scenes3 as s3  # noqa: F401  (registers kitchen, room, house_simple)
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN
from . import pensamentos as PS
from . import monstro as MS
from .engine import Film, render
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle, col
from .vingadores import REST, ARMS_UP, FISTS, POINT, THINK, close, xclose, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "mae")
G = S.FLOOR
X0, X1 = S.X0, S.X1

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END, BLACK, LN = TM["duration"], TM["black"], TM["lines"]


def w(i, k=0):
    return LN[i]["words"][k][1]


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [BLACK]


# =========================================================================== the floating heart
def heart_path(x, y, r):
    p = skia.Path()
    p.moveTo(x, y + r)
    p.cubicTo(x - r * 2, y - r * 0.2, x - r * 0.9, y - r * 1.6, x, y - r * 0.5)
    p.cubicTo(x + r * 0.9, y - r * 1.6, x + r * 2, y - r * 0.2, x, y + r)
    return p


def heart_hook(c, look, p, x, y, R):
    """Head hook: blush (red), cap, cardboard box, and the floating heart (heart = size, 0 = none)."""
    red = p.get("red", 0.0)
    if red > 0.01:
        c.drawOval(skia.Rect.MakeLTRB(x - R * 0.95, y - R * 0.5, x + R * 0.95, y + R * 0.85), fill(0xFF3B4C, int(70 * red)))
        for sd in (-1, 1):
            c.drawOval(skia.Rect.MakeLTRB(x + sd * R * 0.55 - R * 0.3, y + R * 0.18, x + sd * R * 0.55 + R * 0.3,
                                          y + R * 0.48), fill(0xFF3B4C, int(170 * red)))
    if p.get("cap", 0.0) > 0.5:
        MS.cap(c, look, p, x, y, R)
    box = p.get("box", 0.0)
    top = y - R * (1.15 if p.get("cap", 0.0) > 0.5 else 1.0)
    if box > 0.02:
        dy = (1 - box) * R * 2.5
        bt = y - R * 1.45 - dy
        shape(c, rrect_path(x - R * 1.35, bt, R * 2.7, R * 2.6, 8), 0xC89B5E, w=7, k=0.12)
        c.drawLine(x - R * 1.35, bt + R * 0.5, x + R * 1.35, bt + R * 0.5, stroke(0xA77B44, 5))
        shape(c, rrect_path(x - R * 0.2, bt, R * 0.4, R * 2.6, 2), 0xE8D2A2, w=0, k=0)
        for sd in (-1, 1):
            c.drawOval(skia.Rect.MakeLTRB(x + sd * R * 0.45 - R * 0.2, y - R * 0.18 - dy, x + sd * R * 0.45 + R * 0.2,
                                          y + R * 0.12 - dy), fill(0x1A1410))
        top = bt
    h = p.get("heart", 0.0)
    if h > 0.02:
        clk = p.get("clock", 0.0)
        r = R * 0.55 * h * (1 + 0.05 * math.sin(clk * 9))
        cy = top - r * (0.45 if box > 0.5 else 1.0) - R * 0.2 + math.sin(clk * 3) * R * 0.08
        hp = heart_path(x, cy, r)
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(x, cy - r * 1.3), skia.Point(x, cy + r)],
                                                   [col(0xFF6F8E), col(0xE0193E)]))
        c.drawPath(hp, g)
        c.drawPath(hp, stroke(INK, 7))
        c.drawOval(skia.Rect.MakeLTRB(x - r * 0.95, cy - r * 0.95, x - r * 0.45, cy - r * 0.55), fill(0xFFFFFF, 190))
        if box > 0.5:                                                        # torn cardboard where it came out
            for k in range(7):
                a = k / 6 * math.pi
                c.drawLine(x - r * 0.9 + k * r * 0.3, top, x - r * 0.9 + k * r * 0.3 + math.cos(a) * 18,
                           top + 26 + 10 * math.sin(k * 2), stroke(0x8A6A3A, 6))


def prato(c, x, y):
    """A plate with a slice of cake."""
    c.drawOval(skia.Rect.MakeLTRB(x - 70, y - 30, x + 70, y + 4), fill(0xFFFFFF))
    c.drawOval(skia.Rect.MakeLTRB(x - 70, y - 30, x + 70, y + 4), stroke(INK, 5))
    shape(c, poly_path([(x - 40, y - 20), (x + 40, y - 20), (x + 40, y - 80), (x - 40, y - 56)]), 0xF8E3C0, w=5)
    shape(c, poly_path([(x - 44, y - 54), (x + 44, y - 80), (x + 44, y - 92), (x - 44, y - 66)]), 0xFF8FB1, w=5)
    circle(c, x + 20, y - 96, 11, 0xE2453C, w=4)


def colher(c, x, y):
    shape(c, rrect_path(x - 6, y - 110, 12, 110, 6), 0xA86E3A, w=4)
    shape(c, ellipse_path(x, y - 120, 22, 30), 0xA86E3A, w=4)


def looks():
    L = PS.looks()
    L["joao"] = ch.Look(skin="brown", shirt=0xFF8A3D, pants=0x34495E, shoes=0xF2F2F2, hair=0x15110F,
                        hair_style="short", eyes=0x3A2414)
    L["mae_joao"] = ch.Look(skin="brown", shirt=0xE84F6A, pants=0xE84F6A, shoes=0xFFFFFF, hair=0x2A1712,
                            hair_style="long", dress=0xE84F6A, eyes=0x3A2414, extras=("blush", "apron"), height=1.2)
    for k in ["beto", "joao", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]:
        L[k] = copy.copy(L[k])
        L[k].fx = dict(L[k].fx, head=heart_hook)
    return L


LOOKS = looks()


# =========================================================================== sets and props
def sofa(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for lx in (-300, 280):
        shape(c, rrect_path(lx, -30, 20, 30, 4), 0x5A3A22, w=4)
    shape(c, rrect_path(-330, -330, 660, 200, 40), 0x3F7FC9, w=7, k=0.12)
    shape(c, rrect_path(-360, -190, 720, 160, 30), 0x4A8CD6, w=7, k=0.12)
    c.drawLine(0, -180, 0, -40, stroke(INK, 5))
    for sd in (-1, 1):
        shape(c, rrect_path(sd * 330 - 55, -260, 110, 230, 40), 0x3F7FC9, w=7, k=0.12)
    shape(c, rrect_path(-250, -300, 140, 110, 30), 0xFFD23C, w=5)                 # cushions
    shape(c, rrect_path(130, -300, 140, 110, 30), 0xFF8FB1, w=5)
    c.restore()


def sala_casa(c):
    """João's living room."""
    S.SCENES["room"](c)
    shape(c, rrect_path(1100, 640, 340, 230, 12), 0x2E3240, w=7)                  # TV
    shape(c, rrect_path(1120, 660, 300, 190, 8), 0x8FD3F5, w=0)
    shape(c, rrect_path(1060, 870, 420, 30, 6), 0x8B5A3C, w=5)
    CN.lamp(c, -180, G - 60, 560, on=True)
    CN.planter(c, 1460, G - 40, 0.9)


def corredor_casa(c):
    """João's hallway: family photos, doors."""
    S._vgrad(c, X0, -900, X1, G, 0xFBE8CC, 0xF3D9B2)
    S._vgrad(c, X0, 1060, X1, G, 0xC28F62, 0xAE7C50)
    c.drawRect(skia.Rect.MakeLTRB(X0, 1048, X1, 1072), fill(0xFFFFFF))
    for dx in (-380, 1240):
        shape(c, rrect_path(dx, 560, 280, G - 560, 8), 0x9A6A44, w=7, k=0.1)
        shape(c, rrect_path(dx + 30, 600, 220, 330, 6), 0xAE7C50, w=4, k=0)
        circle(c, dx + 240, 1040, 14, 0xF2C230, w=4)
    for fx, fy, kids in ((260, 640, 1), (620, 560, 2), (880, 700, 1)):           # family photos: mom and João
        shape(c, rrect_path(fx - 110, fy - 90, 220, 180, 8), 0xE8C15A, w=6)
        S._vgrad(c, fx - 92, fy - 72, fx + 92, fy + 72, 0xBFE6FF, 0xE8F6FF)
        circle(c, fx - 35, fy + 5, 34, 0x8D5A3B, w=4)
        shape(c, rrect_path(fx - 72, fy - 34, 74, 30, 14), 0x2A1712, w=0)
        for k in range(kids):
            circle(c, fx + 40 + k * 10, fy + 25, 24, 0x8D5A3B, w=4)
    _floor(c, 0xD2A06C)


def _floor(c, color):
    S._vgrad(c, X0, G, X1, 2700, color, color)
    for y in range(G + 60, 2700, 90):
        c.drawLine(X0, y, X1, y, stroke(0x000000, 3, a=40))


S.SCENES.update(sala_casa=sala_casa, corredor_casa=corredor_casa)


def hint(t0, t1, txt, x=540, y=1000):
    """A big '?' or '!' floating in screen space."""
    def fn(c, t):
        k = min(1.0, (t - t0) / 0.15)
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        text(c, txt, 0, 0, 200, 0xFFFFFF, outline=14)
        c.restore()
    return (t0, t1, fn)


def romance(t0, t1):
    def fn(c, t):
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 800), 1200, [col(0xFFB3D1, 30), col(0xFF6FA8, 95)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), g)
    return (t0, t1, fn)


def furia(t0, t1):
    def fn(c, t):
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 900), 1100, [col(0xFF2A2A, 20), col(0xB00000, 130)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), g)
    return (t0, t1, fn)


# =========================================================================== the film
def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    PEOPLE = ["beto", "joao", "mae_joao", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G, heart=0.0, cap=0.0, box=0.0, red=0.0, clock=0.0) for n in PEOPLE}
    for a in A.values():
        a.at(0, END, "lin", clock=END)
    bet, joa, mae = A["beto"], A["joao"], A["mae_joao"]

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def hide(*aa, t):
        for a in aa:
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

    def head(x, y=G, s=1.0, hgt=1.0):
        return x, y - 414 * s * hgt

    def wave(a, t0, t1, arm="armR"):
        k = 0
        while t0 + k * 0.2 < t1:
            a.at(t0 + k * 0.2, 0.12, **{arm: (165 if k % 2 else 140), ("elbR" if arm == "armR" else "elbL"): 20})
            k += 1

    def sweat(t, d, x, y=G, s=1.0):
        hx, hy = head(x, y, s)
        f.effect(t, "sweat", d, x=hx, y=hy, s=s)

    def steps(t0, t1, gap=0.14, g=0.4):
        k = 0
        while t0 + k * gap < t1:
            sfx((t0 + k * gap, "step_concrete", g))
            k += 1

    def run(a, t0, t1, x1):
        """Run at a steady speed (walk(kind='run') eases out), so a panning camera keeps up."""
        a.at(t0, t1 - t0, "lin", x=x1)
        a.moves.append((t0, t1, "run"))

    def grow(a, t, d, h, ease="back"):
        a.at(t, d, ease, heart=h)
        sfx((t, "boing", 0.6), (t + 0.05, "pop", 0.4))

    sofa_ = f.prop("sofa", sofa, x=-3000, y=G + 40, s=1.0, z=-5)
    poste = f.prop("poste", lambda c, x, y, s=1.0: CN.lamp(c, x, y, 640), x=-3000, y=G + 10, s=1.0, z=-5)
    bolo = f.prop("bolo", lambda c, x, y, s=1.0: S.cake(c, x, y, s), x=-3000, y=1012, s=1.0, z=-1000)

    # ===================================================================== 1. the rule (0 .. 13.80)
    t = 0.0                                                                    # town of hearts: big motion at once
    for n, x0, x1, y, hh, kind in (("e5", -300, 1400, G + 120, 2.6, "run"), ("e1", 1300, 200, G - 60, 0.8, "walk"),
                                   ("e3", -100, 700, G - 120, 1.3, "walk"), ("e8", 1500, 900, G + 40, 1.8, "walk")):
        put(A[n], t, x0, y, expr="love", flip=(1 if x1 > x0 else -1), heart=hh)
        A[n].walk(t, 2.34, x1, kind=kind)
    sh(t, 2.34, "avenida", (700, 860, 0.8), (380, 860, 0.8), cast=["e5", "e1", "e3", "e8"], e="lin")
    ui(rule(0.05, w(0, 19) - 0.12, "QUEM SE APAIXONA GANHA UM CORAÇÃO FLUTUANDO NA CABEÇA!"))
    sfx((0.0, "whoosh", 0.7), (0.1, "boing", 0.5), (0.3, "sparkle", 0.5))
    steps(0.0, 2.3, 0.13, 0.3)
    hide(A["e1"], A["e3"], A["e8"], t=2.34)
    t = 2.34                                                                   # he sees her: pop!
    put(A["e2"], t, 330, G, expr="smile", flip=1, lookx=1.0)
    put(A["e4"], t, 760, G, expr="happy", flip=-1, lookx=0.0)
    A["e2"].at(w(0, 11) - 0.1, 0.15, expr="love")
    grow(A["e2"], w(0, 11), 0.35, 0.8)
    sh(t, w(0, 12) - 0.1, "praca", (540, G - 460, 1.2), (540, G - 470, 1.26), cast=["e2", "e4"])
    t = w(0, 12) - 0.1                                                         # the heart floats over his head
    put(A["e2"], t, 540, G, expr="love", flip=1, lookx=1.0, heart=0.8)
    grow(A["e2"], t + 0.6, 0.4, 1.2)
    f.effect(t, "sparkle", 1.5, x=540, y=G - 700, s=1.0)
    sh(t, w(0, 19) - 0.1, "praca", (540, G - 560, 1.7), (540, G - 580, 1.85), cast=["e2"])
    t = w(0, 19) - 0.1                                                         # ...for everybody to see
    put(A["e2"], t, 380, G, expr="love", flip=1, lookx=1.0, heart=1.2)
    put(A["e4"], t, 720, G, expr="shock", flip=-1, lookx=-1.0)
    A["e4"].at(t + 0.8, 0.2, expr="happy", red=1.0)
    for n, x, fl in (("e1", 90, 1), ("e3", 1000, -1)):
        put(A[n], t, x, G + 90, expr="joy", flip=fl, **POINT)
    sh(t, B1[0], "praca", (540, G - 470, 1.0), (540, G - 470, 1.05), cast=["e2", "e4", "e1", "e3"])
    ui(tag(t + 0.05, B1[0], "TODO MUNDO VÊ!"))
    sfx((t + 0.2, "laugh_crowd", 0.6))
    t = B0[1]                                                                  # she smiles back: it grows
    put(A["e2"], t, 380, G, expr="love", flip=1, lookx=1.0, heart=1.2)
    put(A["e4"], t, 720, G, expr="love", flip=-1, lookx=-1.0, red=1.0)
    hide(A["e1"], A["e3"], t=t)
    grow(A["e2"], w(1, 3), 0.4, 2.0)
    sh(t, w(1, 6) - 0.1, "praca", (540, G - 520, 1.15), (540, G - 520, 1.2), cast=["e2", "e4"])
    ui(rule(t + 0.05, B1[1], "QUANTO MAIS APAIXONADO, MAIOR O CORAÇÃO!"))
    t = w(1, 6) - 0.1
    put(A["e2"], t, 380, G, expr="love", flip=1, lookx=1.0, heart=2.0)
    put(A["e4"], t, 720, G, expr="love", flip=-1, lookx=-1.0, red=1.0)
    grow(A["e2"], w(1, 7), 0.4, 3.0)
    grow(A["e2"], w(1, 11), 0.4, 3.8)
    A["e2"].at(w(1, 11), 0.4, jump=50)
    f.effect(t, "hearts", B1[1] - t, x=550, y=G - 560, s=1.0)
    sh(t, B1[1], "praca", (540, G - 640, 0.95), (540, G - 660, 0.9), cast=["e2", "e4"])
    hide(A["e2"], A["e4"], t=B1[1])

    # ===================================================================== 2. Beto: never! (13.80 .. 22.21)
    t = B0[2]
    put(bet, t, 130, G + 30, expr="smug", flip=1)
    put(joa, t, -200, G - 60, expr="happy", flip=1)
    bet.walk(t, B1[2], 500)
    joa.walk(t, B1[2], 170)
    steps(t, B1[2], 0.25, 0.3)
    sh(t, B1[2], "praca", (420, G - 420, 1.15), (480, G - 420, 1.2), cast=["beto", "joao"])
    ui(name(w(2, 3) - 0.1, B1[2] + 0.4, "BETO"))
    sfx((w(2, 3), "ding", 0.5))
    t = B0[3]                                                                  # 'never in love'
    put(bet, t, 420, G + 30, expr="smug", flip=1, **FISTS)
    put(joa, t, 720, G, expr="smile", flip=-1, lookx=-1.0)
    bet.talk(t + 0.1, w(3, 9) - 0.2)
    sh(t, w(3, 9) - 0.1, "praca", (560, G - 420, 1.25), (560, G - 420, 1.3), cast=["beto", "joao"])
    ui(tag(t + 0.05, w(3, 9) - 0.1, "\"AMOR? EU? NUNCA!\""))
    t = w(3, 9) - 0.1                                                          # a guy in love walks into a pole
    put(bet, t, 160, G + 40, expr="joy", flip=1, **POINT)
    put(A["e7"], t, 500, G - 20, expr="love", flip=1, lookx=-0.6, heart=2.4)
    A["e7"].walk(t, t + 0.9, 760)
    A["e7"].at(t + 0.9, 0.12, "out", lean=-25, expr="dizzy", x=720)
    A["e7"].at(t + 1.1, 0.3, lean=0)
    poste.at(t, 0, x=800, y=G - 10)
    f.effect(t + 0.9, "stars", 1.0, x=760, y=G - 470, s=0.8)
    sh(t, w(3, 16) - 0.1, "praca", (480, G - 470, 1.05), (500, G - 470, 1.1), cast=["beto", "e7"], props=["poste"])
    ui(pow_(t + 0.92, w(3, 16) - 0.1, "BONK!"))
    sfx((t + 0.9, "metal", 0.8), (t + 1.0, "laugh_crowd", 0.4))
    t = w(3, 16) - 0.1
    poste.at(t, 0, x=-3000)
    hide(A["e7"], t=t)
    put(bet, t, 540, G, expr="joy", flip=1, armL=60, elbL=-60, armR=60, elbR=-60, lean=-6)
    bet.talk(t, w(3, 21) + 0.3)
    sh(t, B1[3], "praca", xclose(540), push(xclose(540), 1.12), cast=["beto"])
    ui(pow_(t + 0.3, B1[3], "JAMAIS!"))
    sfx((t + 0.3, "laugh_crowd", 0.0))

    # ===================================================================== 3. João's house (22.21 .. 33.21)
    t = B0[4]
    put(bet, t, 0, G + 40, expr="happy", flip=1)
    bet.walk(t, B1[4] - 0.3, 330)
    put(joa, t, 560, G - 10, expr="joy", flip=-1)
    wave(joa, t + 0.6, B1[4])
    sh(t, B1[4], "house_simple", (420, G - 430, 1.05), (460, G - 430, 1.1), cast=["beto", "joao"])
    ui(name(w(4, 9) - 0.1, B1[4] + 0.6, "JOÃO, O MELHOR AMIGO"))
    sfx((t + 0.3, "door_open", 0.6))
    steps(t, B1[4] - 0.3, 0.25, 0.3)
    t = B0[5]                                                                  # in through the hallway
    put(bet, t, 120, G + 30, expr="happy", flip=1)
    put(joa, t, 360, G, expr="joy", flip=1)
    bet.walk(t, w(5, 6) - 0.1, 600)
    joa.walk(t, w(5, 6) - 0.1, 860)
    joa.talk(t, w(5, 6) - 0.2)
    sh(t, w(5, 6) - 0.1, "corredor_casa", (500, G - 420, 1.05), (600, G - 420, 1.1), cast=["beto", "joao"])
    t = w(5, 6) - 0.1                                                          # mom in the kitchen
    bolo.at(t, 0, x=620, y=1012, s=1.0)
    put(mae, t, 380, G, expr="happy", flip=1, armR=60, elbR=-80, hold=colher)
    for k in range(6):
        mae.at(t + k * 0.3, 0.15, armR=(70 if k % 2 else 50))
    put(bet, t, 980, G + 40, expr="smile", flip=-1)
    put(joa, t, 1200, G + 30, expr="happy", flip=-1)
    sh(t, B1[5], "kitchen", (640, G - 470, 0.95), (620, G - 470, 1.0), cast=["mae_joao", "beto", "joao"],
       props=["bolo"])
    ui(name(t + 0.3, B1[5] + 0.3, "A MÃE DO JOÃO"))
    sfx((t + 0.1, "ding", 0.4))
    t = B0[6]                                                                  # she turns and smiles
    put(mae, t, 540, G, expr="smile", flip=1, lookx=-0.6)
    mae.at(t + 0.3, 0.4, lookx=1.0, expr="joy")
    f.effect(t + 0.3, "sparkle", 1.2, x=540, y=G - 560, s=1.1)
    sh(t, w(6, 4) - 0.1, "kitchen", (540, G - 520, 1.9), (540, G - 520, 2.0), cast=["mae_joao"], props=["bolo"], e="lin")
    ui(romance(t, B1[8]))
    sfx((t + 0.3, "sparkle", 0.6), (t, "rise", 0.4))
    t = w(6, 4) - 0.1
    put(mae, t, 380, G, expr="joy", flip=1, lookx=1.0, armR=80, elbR=-20, hold=prato)
    put(bet, t, 820, G + 30, expr="shock", flip=-1, lookx=-1.0)
    sh(t, B1[6], "kitchen", (600, G - 460, 1.25), (600, G - 460, 1.3), cast=["mae_joao", "beto"], props=["bolo"],
       e="lin")
    t = B0[7]                                                                  # 'want a slice of cake?' (slow)
    put(mae, t, 540, G, expr="joy", flip=1, lookx=0.6, armR=80, elbR=-20, hold=prato)
    mae.talk(w(7, 1), B1[8] - 0.1)
    mae.at(t, B1[8] - t, "lin", lean=-4)
    f.effect(t, "rays", B1[8] - t, x=540, y=G - 520, s=1.1, color=0xFFB3D1)
    f.effect(t, "sparkle", B1[8] - t, x=540, y=G - 560, s=1.4)
    sh(t, B1[8], "kitchen", (560, G - 470, 1.7), (560, G - 480, 1.95), cast=["mae_joao"], props=["bolo"], e="lin")
    ui(tag(t + 0.05, B1[8], "\"QUER UM PEDAÇO DE BOLO?\""))

    # ===================================================================== 4. the heart (33.21 .. 46.04)
    t = B0[9]
    put(bet, t, 540, G, expr="shock", talk=0.6)
    bet.at(w(9, 1), 0.15, expr="love")
    grow(bet, w(9, 1), 0.3, 1.0)
    grow(bet, w(9, 4), 0.4, 2.4)
    sh(t, w(9, 5) - 0.1, "kitchen", (540, G - 600, 1.35), (540, G - 640, 1.25), cast=["beto"], props=["bolo"])
    ui(pow_(w(9, 4), w(9, 5) - 0.1, "TUM-TUM!"))
    t = w(9, 5) - 0.1                                                          # gigantic; João just eats cake
    put(bet, t, 620, G + 30, expr="love", flip=-1, lookx=-1.0, heart=2.4)
    grow(bet, t + 0.3, 0.5, 3.4)
    put(mae, t, 260, G, expr="joy", flip=1, lookx=1.0, armR=80, elbR=-20, hold=prato)
    put(joa, t, 960, G + 10, expr="happy", flip=-1, armR=120, elbR=-120, hold=prato)
    for k in range(4):
        joa.at(t + k * 0.4, 0.2, talk=(1.0 if k % 2 == 0 else 0.0))
    sh(t, B1[9], "kitchen", (600, G - 640, 0.9), (600, G - 640, 0.94), cast=["beto", "mae_joao", "joao"],
       props=["bolo"])
    t = B0[10]                                                                 # completely in love
    put(bet, t, 540, G, expr="love", talk=1.0, heart=3.4, red=0.6)
    bet.at(t + 0.1, 0.2, "back", squash=1.06)
    f.effect(t + 0.1, "hearts", B1[10] - t, x=540, y=G - 470, s=1.3)
    f.punch(t + 0.1, 0.2)
    sh(t, B1[10], "kitchen", xclose(540), push(xclose(540), 1.2), cast=["beto"], props=["bolo"], e="out")
    ui(tag(t + 0.05, B1[10], "APAIXONADO!"))
    sfx((t + 0.1, "sparkle", 0.7))
    t = B0[11]                                                                 # ...wait. whose mom?
    put(bet, t, 540, G, expr="love", heart=3.4, red=0.6)
    bet.at(w(11, 4) - 0.2, 0.15, expr="shock", lookx=1.0)
    sh(t, w(11, 5) - 0.1, "kitchen", (540, G - 600, 1.3), (540, G - 600, 1.36), cast=["beto"], props=["bolo"])
    ui(hint(w(11, 4), w(11, 5) - 0.1, "?!", 540, 520))
    sfx((w(11, 4), "ui_error", 0.6))
    t = w(11, 5) - 0.1                                                         # it's his best friend's mom
    put(mae, t, 420, G, expr="joy", flip=1, armR=70, elbR=-60)
    put(joa, t, 700, G + 10, expr="joy", flip=-1, armL=70, elbL=-60)
    f.effect(t, "hearts", 1.6, x=560, y=G - 600, s=0.8)
    sh(t, w(11, 9) - 0.1, "kitchen", (560, G - 480, 1.25), (560, G - 480, 1.3), cast=["mae_joao", "joao"],
       props=["bolo"])
    ui(tag(t + 0.05, w(11, 9) - 0.1, "MÃE DO JOÃO!"))
    t = w(11, 9) - 0.1
    put(bet, t, 540, G, expr="shock", shake=0.6, heart=3.4, **ARMS_UP)
    sweat(t, B1[11] - t, 540)
    sh(t, B1[11], "kitchen", (540, G - 560, 1.6), (540, G - 560, 1.75), cast=["beto"], props=["bolo"])
    ui(pow_(t + 0.1, B1[11], "DO MELHOR AMIGO!"))
    sfx((t + 0.1, "boom", 0.5))

    # ===================================================================== 5. hiding it (46.04 .. 59.04)
    bolo.at(B0[12], 0, x=-3000)
    t = B0[12]                                                                 # a cap
    put(bet, t, 540, G, expr="worried", heart=3.0, armL=150, elbL=120, armR=150, elbR=120)
    bet.at(w(12, 7) - 0.15, 0, cap=1.0)
    bet.at(w(12, 7) - 0.15, 0.25, heart=0.9)
    bet.at(w(12, 7) + 0.1, 0.2, expr="smug", armL=8, elbL=10, armR=8, elbR=10)
    sh(t, w(12, 8) - 0.1, "corredor_casa", (540, G - 560, 1.4), (540, G - 560, 1.46), cast=["beto"])
    ui(pow_(w(12, 7) - 0.1, w(12, 8) - 0.1, "BONÉ!"))
    sfx((w(12, 7) - 0.15, "cloth", 0.7))
    t = w(12, 8) - 0.1                                                         # it pops out over the top
    put(bet, t, 540, G, expr="smug", cap=1.0, heart=0.9)
    grow(bet, w(12, 11), 0.4, 2.6)
    bet.at(w(12, 11), 0.15, expr="shock")
    sh(t, B1[12], "corredor_casa", (540, G - 640, 1.25), (540, G - 640, 1.3), cast=["beto"])
    ui(pow_(w(12, 11) + 0.1, B1[12], "NÃO DEU!"))
    t = B0[13]                                                                 # a box
    put(bet, t, 540, G, expr="effort", cap=0.0, heart=2.6, armL=165, elbL=20, armR=165, elbR=20)
    bet.at(w(13, 3), 0.25, "out", box=1.0)
    bet.at(w(13, 3), 0.2, heart=0.0)
    bet.at(w(13, 5), 0.2, armL=40, elbL=-110, armR=150, elbR=40)
    sh(t, w(13, 6) - 0.1, "corredor_casa", (540, G - 520, 1.3), (540, G - 520, 1.36), cast=["beto"])
    ui(pow_(w(13, 5), w(13, 6) - 0.1, "ESCONDIDO!"))
    sfx((w(13, 3) + 0.2, "thud", 0.6))
    t = w(13, 6) - 0.1                                                         # it bursts right through
    put(bet, t, 540, G, box=1.0, heart=0.0, armL=40, elbL=-110, armR=150, elbR=40)
    bet.at(w(13, 9) - 0.05, 0.3, "back", heart=3.0)
    bet.at(w(13, 9) - 0.05, 0.1, shake=0.5)
    f.shake(w(13, 9), 0.4, 20)
    sh(t, B1[13], "corredor_casa", (540, G - 620, 1.2), (540, G - 620, 1.28), cast=["beto"])
    ui(pow_(w(13, 9), B1[13], "CRAAACK!"))
    sfx((w(13, 9) - 0.05, "rip", 0.8), (w(13, 9), "boing", 0.7))
    t = B0[14]                                                                 # pushing it down: it only grows
    put(bet, t, 540, G, expr="effort", heart=3.0, box=0.0, **ARMS_UP)
    for k in range(4):
        bet.at(t + k * 0.45, 0.2, squash=(0.92 if k % 2 == 0 else 1.0))
    grow(bet, t + 0.9, 0.4, 3.6)
    grow(bet, t + 1.6, 0.4, 4.2)
    sh(t, w(14, 6) - 0.1, "sala_casa", (540, G - 700, 1.05), (540, G - 700, 1.1), cast=["beto"])
    t = w(14, 6) - 0.1
    put(bet, t, 540, G, expr="worried", heart=4.2, shake=0.3)
    grow(bet, w(14, 7), 0.4, 5.0)
    grow(bet, w(14, 10), 0.4, 5.6)
    sweat(t, B1[14] - t, 540)
    sh(t, B1[14], "sala_casa", (540, G - 760, 0.82), (540, G - 780, 0.78), cast=["beto"])
    ui(pow_(w(14, 7), B1[14], "CADA VEZ MAIOR!"))

    # ===================================================================== 6. João notices (59.04 .. 75.71)
    t = B0[15]
    sofa_.at(t, 0, x=760, y=G - 90, s=0.85)
    put(bet, t, 300, G + 60, expr="love", flip=1, lookx=-0.5, heart=2.6, red=0.4)
    put(joa, t, 820, G + 10, expr="worried", flip=-1, lookx=-1.0, **FISTS)
    sh(t, w(15, 7) - 0.1, "sala_casa", (560, G - 520, 1.05), (560, G - 520, 1.1), cast=["beto", "joao"],
       props=["sofa"])
    t = w(15, 7) - 0.1
    put(joa, t, 540, G, expr="worried", flip=-1, lookx=-1.0, looky=0.2, **FISTS)
    joa.at(t + 0.4, 0.3, turn=-0.3)
    sh(t, B1[15], "sala_casa", xclose(540), push(xclose(540), 1.1), cast=["joao"], props=["sofa"])
    ui(hint(t + 0.4, B1[15], "?", 820, 520))
    sfx((t + 0.4, "ui_pop", 0.5))
    t = B0[16]                                                                 # mom walks by
    put(mae, t, 1300, G + 10, expr="happy", flip=-1, armR=80, elbR=-20, hold=prato)
    mae.walk(t, B1[16] + 1, 100)
    put(bet, t, 260, G + 60, expr="love", flip=1, lookx=1.0, heart=2.6)
    put(joa, t, 720, G + 20, expr="worried", flip=-1, lookx=-1.0)
    sh(t, w(16, 6) - 0.1, "sala_casa", (560, G - 540, 1.0), (520, G - 540, 1.04), cast=["beto", "joao", "mae_joao"],
       props=["sofa"])
    ui(romance(t, w(16, 6) - 0.1))
    t = w(16, 6) - 0.1                                                         # red, fixing his hair, heart up
    put(bet, t, 540, G, expr="love", heart=2.6, red=0.0)
    bet.at(w(16, 8) - 0.1, 0.25, red=1.0)
    bet.at(t + 0.2, 0.2, armR=150, elbR=120)
    bet.at(t + 0.6, 0.2, armR=165, elbR=100)
    bet.at(t + 1.0, 0.2, armR=8, elbR=10)
    grow(bet, w(16, 8), 0.3, 3.2)
    sh(t, w(16, 10) - 0.1, "sala_casa", (540, G - 600, 1.45), (540, G - 600, 1.5), cast=["beto"], props=["sofa"])
    ui(pow_(w(16, 8), w(16, 10) - 0.1, "VERMELHO!"))
    t = w(16, 10) - 0.1                                                        # smiling all by himself
    put(bet, t, 540, G, expr="love", heart=3.2, red=1.0, armL=60, elbL=-120, armR=60, elbR=-120)
    for k in range(5):
        bet.at(t + k * 0.35, 0.2, tilt=(8 if k % 2 == 0 else -8))
    f.effect(t, "hearts", w(16, 15) - t, x=540, y=G - 450, s=1.0)
    sh(t, w(16, 15) - 0.12, "sala_casa", xclose(540), push(xclose(540), 1.1), cast=["beto"], props=["sofa"])
    ui(tag(t + 0.05, w(16, 15) - 0.12, "SORRINDO SOZINHO..."))
    sfx((t + 0.1, "sparkle", 0.5))
    t = w(16, 15) - 0.12                                                       # all polite
    put(bet, t, 420, G + 30, expr="happy", flip=1, lean=25, heart=3.2, red=1.0, armL=40, elbL=-110, armR=40, elbR=-110)
    bet.talk(t, B1[16])
    put(joa, t, 120, G - 10, expr="worried", flip=1, lookx=1.0, **FISTS)
    put(mae, t, 860, G, expr="joy", flip=-1, lookx=-1.0)
    sh(t, B1[16], "sala_casa", (500, G - 520, 1.05), (460, G - 520, 1.1), cast=["beto", "joao", "mae_joao"],
       props=["sofa"])
    ui(tag(t + 0.05, B1[16], "\"SIM, SENHORA!\""))
    hide(mae, t=B1[16])
    t = B0[17]                                                                 # face to face
    put(bet, t, 380, G + 20, expr="worried", flip=1, heart=3.2, red=0.6)
    put(joa, t, 900, G + 20, expr="angry", flip=-1, **FISTS)
    joa.walk(t, t + 0.6, 680)
    sh(t, w(17, 5) - 0.1, "corredor_casa", (540, G - 560, 1.15), (540, G - 560, 1.2), cast=["beto", "joao"])
    steps(t, t + 0.6, 0.18, 0.4)
    t = w(17, 5) - 0.1
    put(joa, t, 540, G, expr="angry", flip=-1, lookx=-0.6, **FISTS)
    joa.talk(t, B1[17] - 0.1)
    sh(t, B1[17], "corredor_casa", xclose(540), push(xclose(540), 1.12), cast=["joao"])
    ui(tag(t + 0.05, B1[17], "\"O QUE TÁ ACONTECENDO?\""))
    t = B0[18]                                                                 # excuses
    put(bet, t, 540, G, expr="shock", heart=3.2, red=0.6, shake=0.8)
    sweat(t, w(18, 4) - t, 540)
    sh(t, w(18, 4) - 0.1, "corredor_casa", (540, G - 620, 1.5), (540, G - 620, 1.65), cast=["beto"])
    ui(pow_(t + 0.2, w(18, 4) - 0.1, "DESESPERO!"))
    sfx((t + 0.1, "fiiiu_down", 0.4))
    t = w(18, 4) - 0.1
    put(bet, t, 540, G, expr="joy", heart=3.2, red=0.6, armR=165, elbR=20)
    bet.talk(t, w(18, 6) - 0.1)
    sh(t, w(18, 6) - 0.1, "corredor_casa", (540, G - 640, 1.25), (540, G - 640, 1.3), cast=["beto"])
    ui(tag(t + 0.05, w(18, 6) - 0.1, "\"É UM BALÃO!\""))
    t = w(18, 6) - 0.1
    put(bet, t, 380, G + 20, expr="worried", flip=1, heart=3.2, red=0.6, armL=110, elbL=30, armR=110, elbR=30)
    bet.talk(t, B1[18] - 0.1)
    put(joa, t, 760, G + 20, expr="angry", flip=-1, **FISTS)
    sh(t, B1[18], "corredor_casa", (560, G - 560, 1.15), (560, G - 560, 1.2), cast=["beto", "joao"])
    ui(tag(t + 0.05, B1[18], "\"É... UM CHAPÉU NOVO!\""))
    sfx((t + 0.4, "crickets", 0.5))

    # ===================================================================== 7. the slip (75.71 .. 91.65)
    t = B0[19]                                                                 # mom again
    put(mae, t, 1400, G, expr="joy", flip=-1, armR=80, elbR=-20, hold=prato)
    mae.walk(t, t + 1.4, 860)
    put(bet, t, 260, G + 40, expr="worried", flip=1, lookx=1.0, heart=3.2)
    put(joa, t, 480, G + 20, expr="angry", flip=-1, lookx=-1.0)
    bet.at(t + 0.8, 0.2, expr="love")
    sh(t, w(19, 4) - 0.1, "corredor_casa", (600, G - 560, 0.98), (640, G - 560, 1.02), cast=["mae_joao", "beto", "joao"])
    sfx((t + 0.1, "door_open", 0.5))
    t = w(19, 4) - 0.1
    put(mae, t, 540, G, expr="joy", flip=-1, lookx=-0.4, armR=80, elbR=-20, hold=prato)
    mae.at(t, B1[19] - t, "lin", lean=-4)
    f.effect(t, "rays", B1[19] - t, x=540, y=G - 560, s=1.1, color=0xFFB3D1)
    f.effect(t, "sparkle", B1[19] - t, x=540, y=G - 600, s=1.3)
    sh(t, B1[19], "corredor_casa", (540, G - 520, 1.6), (540, G - 530, 1.8), cast=["mae_joao"], e="lin")
    ui(romance(t, B1[20]))
    sfx((t, "sparkle", 0.6))
    t = B0[20]                                                                 # João is right there
    put(bet, t, 420, G + 30, expr="love", flip=1, lookx=1.0, heart=3.4, red=1.0)
    put(joa, t, 170, G - 10, expr="worried", flip=1, lookx=1.0, **FISTS)
    sh(t, w(20, 4) - 0.1, "corredor_casa", (360, G - 600, 1.05), (360, G - 600, 1.1), cast=["beto", "joao"])
    ui(tag(t + 0.05, w(20, 4) + 0.6, "(O JOÃO TÁ DO LADO!)"))
    t = w(20, 4) - 0.1
    put(bet, t, 540, G, expr="love", heart=3.4, red=1.0, armL=60, elbL=-120, armR=60, elbR=-120)
    grow(bet, t + 0.3, 0.4, 4.0)
    sh(t, B1[20], "corredor_casa", (540, G - 640, 1.3), (540, G - 640, 1.45), cast=["beto"], e="lin")
    t = B0[21]                                                                 # 'what a wonderful woman!'
    put(bet, t, 540, G, expr="love", heart=4.0, red=1.0, talk=1.0, armL=150, elbL=100, armR=150, elbR=100)
    bet.talk(t, B1[21] - 0.2)
    f.effect(t, "hearts", B1[21] - t, x=540, y=G - 470, s=1.4, n=9)
    sh(t, B1[21], "corredor_casa", (540, G - 560, 1.6), (540, G - 560, 1.75), cast=["beto"])
    ui(tag(t + 0.05, B1[21], "\"QUE MULHER MARAVILHOSA!\""))
    sfx((t + 0.1, "sparkle", 0.6))
    t = B0[22]                                                                 # silence...
    put(joa, t, 540, G, expr="shock", lookx=-0.5)
    sh(t, B1[22], "corredor_casa", xclose(540), push(xclose(540), 1.05), cast=["joao"], e="lin")
    ui(tag(t + 0.3, B1[22], "SILÊNCIO..."))
    sfx((t + 0.2, "crickets", 0.8))
    t = B0[23]                                                                 # looks at Beto...
    put(joa, t, 540, G, expr="shock", lookx=-1.0)
    sh(t, w(23, 3) - 0.1, "corredor_casa", xclose(540), push(xclose(540), 1.05), cast=["joao"])
    sfx((t, "whoosh", 0.4))
    t = w(23, 3) - 0.1                                                         # ...at his mom...
    put(mae, t, 540, G, expr="joy", lookx=0.5)
    wave(mae, t + 0.2, w(23, 8) - 0.1)
    sh(t, w(23, 8) - 0.1, "corredor_casa", (540, G - 540, 1.7), (540, G - 540, 1.8), cast=["mae_joao"])
    sfx((t, "whoosh", 0.4))
    t = w(23, 8) - 0.1                                                         # ...at Beto, and up at the heart
    put(bet, t, 540, G, expr="love", heart=4.0, red=1.0, armL=60, elbL=-120, armR=60, elbR=-120)
    sh(t, B1[23], "corredor_casa", (540, G - 440, 1.9), (540, G - 820, 1.05), cast=["beto"])
    sfx((t, "whoosh", 0.4), (t + 0.8, "fiiiu", 0.5))
    t = B0[24]                                                                 # he gets it
    put(joa, t, 540, G, expr="shock", lookx=0.0)
    joa.at(w(24, 3), 0.15, expr="angry", shake=0.7)
    sh(t, B1[24], "corredor_casa", xclose(540), push(xclose(540), 1.25), cast=["joao"], e="out")
    ui(hint(w(24, 3), B1[24], "!!!", 540, 520), furia(w(24, 3), B1[24]))
    f.shake(w(24, 3), 0.5, 22)
    sfx((w(24, 3), "boom", 0.8))

    # ===================================================================== 8. the chase (94.04 .. 113.19)
    t = B0[25]
    put(joa, t, 540, G, expr="angry", shake=1.0, **FISTS)
    joa.at(t + 0.4, 0.2, buff=0.6)
    sh(t, w(25, 5) - 0.1, "corredor_casa", (540, G - 470, 1.45), (540, G - 470, 1.6), cast=["joao"])
    ui(furia(t, w(25, 5) - 0.1), pow_(w(25, 3), w(25, 5) - 0.1, "FURIOSO!"))
    sfx((t + 0.2, "roar", 0.6))
    t = w(25, 5) - 0.1
    put(bet, t, 620, G + 20, expr="shock", flip=-1, lookx=1.0, heart=3.4, **ARMS_UP)
    put(joa, t, 1000, G + 20, expr="angry", flip=-1, buff=0.0)
    bet.at(t + 0.4, 0, flip=-1)
    run(bet, t + 0.4, B1[25], -100)
    run(joa, t + 0.3, B1[25], 300)
    sh(t, B1[25], "corredor_casa", (600, G - 560, 1.05), (250, G - 560, 1.05), cast=["beto", "joao"], e="lin")
    ui(pow_(t + 0.1, t + 0.8, "AAAH!"))
    sfx((t + 0.3, "whoosh", 0.7))
    steps(t + 0.3, B1[25], 0.12, 0.4)
    t = B0[26]                                                                 # through the house
    put(bet, t, 200, G + 30, expr="shock", flip=1, heart=3.4)
    put(joa, t, -150, G + 30, expr="angry", flip=1, **FISTS)
    run(bet, t, w(26, 5) - 0.1, 1250)
    run(joa, t, w(26, 5) - 0.1, 900)
    sh(t, w(26, 5) - 0.1, "corredor_casa", (60, G - 600, 1.0), (1070, G - 600, 1.0), cast=["beto", "joao"], e="lin")
    steps(t, w(26, 5) - 0.1, 0.11, 0.4)
    t = w(26, 5) - 0.1                                                         # over the sofa
    sofa_.at(t, 0, x=790, y=G + 40, s=1.0)
    put(bet, t, 150, G + 30, expr="shock", flip=1, heart=3.4)
    put(joa, t, -200, G + 30, expr="angry", flip=1, **FISTS)
    run(bet, t, w(26, 12) - 0.1, 1450)
    run(joa, t, w(26, 12) - 0.1, 1100)
    for a, tj in ((bet, w(26, 8)), (joa, w(26, 10) + 0.05)):
        a.at(tj - 0.2, 0.25, "out", jump=330, lean=20)
        a.at(tj + 0.15, 0.25, jump=0, lean=0)
        sfx((tj - 0.2, "boing", 0.6))
    sh(t, w(26, 12) - 0.1, "sala_casa", (60, G - 620, 0.95), (1140, G - 620, 0.95), cast=["beto", "joao"],
       props=["sofa"], e="lin")
    ui(pow_(w(26, 10), w(26, 12) - 0.1, "PULOU O SOFÁ!"))
    steps(t, w(26, 12) - 0.1, 0.11, 0.4)
    t = w(26, 12) - 0.1                                                        # out to the street
    put(bet, t, 540, G + 30, expr="shock", flip=1, heart=3.4)
    put(joa, t, 120, G + 30, expr="angry", flip=1, **FISTS)
    run(bet, t, B1[26], 1200)
    run(joa, t, B1[26], 820)
    sh(t, B1[26], "house_simple", (330, G - 600, 1.0), (1010, G - 600, 1.0), cast=["beto", "joao"], e="lin")
    sfx((t, "door_open", 0.7), (t + 0.1, "whoosh", 0.5))
    steps(t, B1[26], 0.11, 0.4)
    t = B0[27]                                                                 # mom runs after them too
    put(mae, t, -100, G + 20, expr="shock", flip=1, hold=prato, armR=80, elbR=-20)
    run(mae, t + 0.3, w(27, 8) - 0.1, 900)
    sh(t, w(27, 8) - 0.1, "garden", (0, G - 560, 1.05), (860, G - 560, 1.05), cast=["mae_joao"], e="lin")
    ui(pow_(t + 0.2, w(27, 4), "E O PIOR..."))
    steps(t + 0.3, w(27, 8) - 0.1, 0.12, 0.4)
    t = w(27, 8) - 0.1                                                         # the three of them
    put(bet, t, 300, G + 60, expr="shock", flip=1, heart=3.4)
    put(joa, t, -100, G + 40, expr="angry", flip=1, **FISTS)
    put(mae, t, -500, G + 20, expr="worried", flip=1)
    for a, x1 in ((bet, 1500), (joa, 1150), (mae, 800)):
        run(a, t, w(27, 13) - 0.1, x1)
    sh(t, w(27, 13) - 0.1, "bairro", (100, G - 560, 0.85), (1000, G - 560, 0.85), cast=["beto", "joao", "mae_joao"],
       e="lin")
    steps(t, w(27, 13) - 0.1, 0.1, 0.4)
    t = w(27, 13) - 0.1                                                        # she has no idea why
    put(mae, t, 300, G, expr="worried", flip=1)
    run(mae, t, B1[27], 780)
    sh(t, B1[27], "bairro", (300, G - 520, 1.7), (780, G - 520, 1.7), cast=["mae_joao"], e="lin")
    ui(hint(t + 0.2, B1[27], "???", 540, 480))
    t = B0[28]                                                                 # João shouting
    put(joa, t, 200, G, expr="angry", flip=1, **FISTS)
    run(joa, t, w(28, 6) - 0.1, 700)
    joa.talk(t, w(28, 6) - 0.2)
    sh(t, w(28, 6) - 0.1, "bairro", (200, G - 520, 1.6), (700, G - 520, 1.6), cast=["joao"], e="lin")
    ui(tag(t + 0.05, w(28, 6) - 0.1, "\"VOLTA AQUI, BETO!\""))
    steps(t, w(28, 6) - 0.1, 0.12, 0.4)
    t = w(28, 6) - 0.1                                                         # Beto running, looking back
    put(bet, t, 200, G, expr="cry", flip=1, lookx=-1.0, heart=3.4)
    run(bet, t, B1[28], 760)
    sweat(t, B1[28] - t, 480)
    sh(t, B1[28], "bairro", (200, G - 640, 1.25), (760, G - 640, 1.25), cast=["beto"], e="lin")
    steps(t, B1[28], 0.1, 0.4)

    # ===================================================================== 9. the end (113.19 .. end)
    t = B0[29]
    put(bet, t, 500, G + 60, expr="cry", flip=1, heart=3.4)
    put(joa, t, 100, G + 40, expr="angry", flip=1, **FISTS)
    put(mae, t, -300, G + 20, expr="worried", flip=1)
    for a, x1 in ((bet, 1500), (joa, 1150), (mae, 800)):
        run(a, t, w(29, 6) - 0.1, x1)
    sh(t, w(29, 6) - 0.1, "avenida", (300, G - 600, 0.85), (950, G - 600, 0.85), cast=["beto", "joao", "mae_joao"],
       e="lin")
    steps(t, w(29, 6) - 0.1, 0.1, 0.4)
    for (n, kw, t0, t1) in (("beto", dict(expr="cry", heart=3.4), w(29, 6) - 0.1, w(29, 10) - 0.1),
                            ("joao", dict(expr="angry", **FISTS), w(29, 10) - 0.1, w(29, 13) - 0.1),
                            ("mae_joao", dict(expr="worried"), w(29, 13) - 0.1, w(29, 17) - 0.1)):
        a = A[n]
        put(a, t0, 300, G, flip=1, **kw)
        run(a, t0, t1, 780)
        sh(t0, t1, "avenida", (300, G - 440, 2.4), (780, G - 440, 2.4), cast=[n], e="lin")
        sfx((t0, "whoosh", 0.4))
    ui(pow_(w(29, 6), w(29, 10) - 0.1, "SOCORRO!"))
    t = w(29, 17) - 0.1                                                        # off into the distance
    for a, x0, sc in ((bet, 900, 0.8), (joa, 650, 0.8), (mae, 400, 0.85)):
        put(a, t, x0, G - 60, flip=-1, s=sc, expr=("cry" if a is bet else "angry" if a is joa else "worried"),
            heart=(3.4 if a is bet else 0.0))
        a.at(t, BLACK - t, "lin", s=0.3, y=G - 380)
        a.walk(t, BLACK, x0 + 260, kind="run")
    sh(t, BLACK, "avenida", (700, G - 560, 1.0), (760, G - 560, 1.1), cast=["beto", "joao", "mae_joao"], e="lin")
    sfx((t + 0.2, "fiiiu_down", 0.5))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       rule(BLACK + 0.05, END + 1, "NÃO SE APAIXONE PELA MÃE DO SEU AMIGO!"))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[5], "soft"), (B0[11], "light"), (B0[19], "soft"), (B0[22], "dark"), (B0[25], "light")]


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
