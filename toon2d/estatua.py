"""'Beto virou uma estátua por amor!' (Beto, Cecília, Beto's best friend, the town's statues).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/estatua/audio/el_raw.mp3), long pauses
trimmed and played 1.218x so it fits 2:10 (narracao_original.mp3), no word cut.
Reuses the cenarios sets (praça, avenue, hallway, bedroom, dream). New here: stone statues (any look drawn in stone,
on a pedestal), the petrification (a stone copy of the character revealed part by part: arms, legs, body, face),
flashback tint, arrows pointing at the friend who was always behind Beto.

python -m toon2d.nariz_voice estatua && python -m toon2d.beto_voice estatua   word timings (hand-fixed script.json)
python -m toon2d.estatua --check                                              check_*.jpg (one tile per shot)
python -m toon2d.estatua                                                      out.mp4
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
from . import scenes3 as s3
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN
from . import pensamentos as PS
from .engine import Film, render
from .gfx import INK, shape, rrect_path, poly_path, fill, stroke, text, circle, col
from .vingadores import REST, ARMS_UP, FISTS, POINT, THINK, FLEX, med, close, xclose, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "estatua")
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


# =========================================================================== looks
def stone(look):
    s = copy.copy(look)
    s.skin, s.shirt, s.sleeve, s.pants, s.shoes = 0xB3AFA8, 0x9C978F, 0x9C978F, 0x8A857E, 0x77726C
    s.hair, s.eyes = 0x8F8A83, 0x5E5A55
    if s.dress is not None:
        s.dress = 0xA39E96
    s.fx = {}
    s.extras = set(look.extras) - {"blush"}
    return s


def presilha(c, look, p, x, y, R):
    """Cecília's flower hair clip."""
    fx, fy = x - R * 0.75, y - R * 0.7
    for j in range(5):
        a = j / 5 * 2 * math.pi
        c.drawCircle(fx + math.cos(a) * R * 0.17, fy + math.sin(a) * R * 0.17, R * 0.15, fill(0xFF8FB1))
    c.drawCircle(fx, fy, R * 0.1, fill(0xFFD23C))


def looks():
    L = PS.looks()
    L["cecilia"] = ch.Look(skin="light", shirt=0xB48CFF, pants=0xB48CFF, shoes=0xFFFFFF, hair=0x7A3B1E,
                           hair_style="long", dress=0xB48CFF, eyes=0x2F8F5F, extras=("blush",), height=0.97,
                           fx=dict(head=presilha))
    L["amigo"] = ch.Look(skin="tan", shirt=0x2BB3A6, pants=0x2E3240, shoes=0xF2F2F2, hair=0x1E1410,
                         hair_style="short", eyes=0x2A1A10, height=1.03)
    return L


LOOKS = looks()

# statue kinds: (base look, pose, kneeling)
def buque(c, x, y):
    for j, cc in enumerate((0xFF5D8F, 0xFFD23C, 0xE2453C, 0xFF8FB1, 0xFFFFFF)):
        a = -2.0 + j * 0.45
        fx, fy = x + math.cos(a) * 55, y - 120 + math.sin(a) * 40
        c.drawLine(x, y, fx, fy + 20, stroke(0x3F8A3A, 7))
        for k in range(5):
            b = k / 5 * 2 * math.pi
            c.drawCircle(fx + math.cos(b) * 16, fy + math.sin(b) * 16, 14, fill(cc))
        c.drawCircle(fx, fy, 9, fill(0xFFE066))
    shape(c, poly_path([(x - 40, y - 40), (x + 40, y - 40), (x + 10, y + 50), (x - 10, y + 50)]), 0xFFFFFF, w=4)


def carta(c, x, y):
    c.save()
    c.translate(x, y - 40)
    c.rotate(-8)
    shape(c, rrect_path(-70, -50, 140, 95, 6), 0xFFF6E8, w=4)
    c.drawPath(poly_path([(-70, -50), (0, 10), (70, -50)]), stroke(INK, 4))
    ch._heart(c, 0, 18, 16, 0xE2453C)
    c.restore()


def anel(c, x, y):
    shape(c, rrect_path(x - 40, y - 70, 80, 60, 10), 0xC0182E, w=4)
    c.drawCircle(x, y - 80, 20, stroke(0xF2C230, 8))
    E._star4(c, x, y - 104, 14, 0xBFE6FF, 255)


def coracao_mao(c, x, y):
    ch._heart(c, x, y - 40, 44, 0xE2453C)


def celular(c, x, y):
    s3.phone(c, x, y, glow=1)


KINDS = [("e2", dict(armR=70, elbR=-30, armL=25, elbL=10, expr="love", hold=buque), True),
         ("e4", dict(armR=85, elbR=-10, armL=10, elbL=10, expr="worried", hold=carta), False),
         ("e5", dict(armR=60, elbR=-50, armL=20, elbL=10, expr="love", hold=anel), True),
         ("e7", dict(armL=165, elbL=145, armR=165, elbR=145, expr="cry"), False),
         ("e1", dict(armR=30, elbR=140, expr="love"), False),
         ("e8", dict(armL=60, elbL=-60, armR=60, elbR=-60, expr="sad", hold=coracao_mao), False),
         ("e3", dict(armL=100, elbL=-20, armR=100, elbR=-20, expr="love", lean=-10), False)]
STONE = {k: stone(LOOKS[k]) for k in set(b for b, _, _ in KINDS) | {"beto", "e2"}}


def pedestal(c, x, y, s, h=150, heart=True):
    shape(c, rrect_path(x - 170 * s, y - h * s, 340 * s, h * s, 10 * s), 0xC9C3B8, w=6, k=0.15)
    shape(c, rrect_path(x - 195 * s, y - h * s - 26 * s, 390 * s, 32 * s, 8 * s), 0xD8D2C6, w=5)
    shape(c, rrect_path(x - 195 * s, y - 30 * s, 390 * s, 30 * s, 8 * s), 0xB8B2A6, w=5)
    if heart:
        c.drawPath(_heart_path(x, y - h * s * 0.5, 28 * s), stroke(0x8E887E, 5))
    for k in range(3):                                                        # moss
        c.drawCircle(x - 150 * s + k * 26 * s, y - 32 * s, 16 * s, fill(0x6CA86A, 200))


def _heart_path(x, y, r):
    p = skia.Path()
    p.moveTo(x, y + r)
    p.cubicTo(x - r * 2, y - r * 0.2, x - r * 0.9, y - r * 1.6, x, y - r * 0.5)
    p.cubicTo(x + r * 0.9, y - r * 1.6, x + r * 2, y - r * 0.2, x, y + r)
    return p


def cracks(c, x, y, s, seed=1, n=5):
    rr = random.Random(seed)
    for _ in range(n):
        px, py = x + rr.uniform(-60, 60) * s, y - rr.uniform(170, 520) * s
        pts = [(px, py)]
        for k in range(4):
            px += rr.uniform(-22, 22) * s
            py += rr.uniform(10, 26) * s
            pts.append((px, py))
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        c.drawPath(p, stroke(0x6E6A64, 3 * s + 1))


def estatua(c, x, y, s=1.0, kind=0, bird=0.0):
    """A person in stone on a pedestal (kneeling ones sink behind the front of the pedestal)."""
    base, pose, kneel = KINDS[int(round(kind)) % len(KINDS)]
    h = 150
    top = y - (h + 26) * s
    fy = top + (120 * s if kneel else 0)
    ch.draw(c, STONE[base], dict(ch.POSE, x=x, y=fy, s=s, **pose), 0.0)
    cracks(c, x, fy, s, seed=int(kind) + 3, n=3)
    pedestal(c, x, y, s, h)
    if bird > 0.5:
        CN.pigeon(c, x + 10 * s, fy - 560 * s * STONE[base].height, s * 1.2)


CONF = dict(armL=75, elbL=-15, armR=75, elbR=-15, expr="love", talk=0.8)   # Beto's confession pose (and statue)
PET = {0: ("beto", CONF), 1: ("e2", dict(armR=30, elbR=140, expr="love"))}


def petro(c, x, y, s=1.0, who=0, arms=0.0, legs=0.0, body=0.0, face=0.0, lookx=0.0, clock=0.0, shake=0.0,
          hearts=0.0, bird=0.0):
    """The stone copy of a character, revealed part by part over the live one (same pose)."""
    if max(arms, legs, body, face) <= 0.001:
        return
    lk, pose = PET[int(round(who))]
    look = STONE[lk]
    k = s * look.height
    rects = []
    if legs > 0:
        rects.append((-150, -160 * legs, 150, 20))
    if body > 0:
        rects.append((-120, -150 - 200 * body, 120, -140))
    if arms > 0:
        rects += [(-340, -480, -340 + 270 * arms, -100), (340 - 270 * arms, -480, 340, -100)]
    if face > 0:
        rects.append((-170, -330 - 280 * face, 170, -320))
    p = skia.Path()
    for (l, t, r, b) in rects:
        p.addRect(skia.Rect.MakeLTRB(x + l * k, y + t * k, x + r * k, y + b * k))
    c.save()
    c.clipPath(p, doAntiAlias=True)
    ch.draw(c, look, dict(ch.POSE, x=x, y=y, s=s, lookx=lookx, shake=shake, **pose), clock)
    cracks(c, x, y, s, seed=11, n=6)
    c.restore()
    if hearts > 0.01:
        for sd in (-1, 1):
            c.drawPath(_heart_path(x + sd * 230 * k, y - 600 * k, 60 * k * hearts), stroke(0xF0506E, 10))
    if bird > 0.5:
        CN.pigeon(c, x + 10 * k, y - 560 * k, s * 1.2)


# =========================================================================== other props
def seta(c, x, y, s=1.0, a=0.0, txt=0):
    """Big red arrow pointing down at the friend."""
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(255 * min(1.0, a)))
    bob = 0
    shape(c, poly_path([(x - 40, y - 330), (x + 40, y - 330), (x + 40, y - 120), (x + 95, y - 120), (x, y),
                        (x - 95, y - 120), (x - 40, y - 120)]), 0xE2453C, w=8)
    lbl = ("ERA COM ELE!", "ELE DE NOVO!", "SEMPRE ELE!")[int(round(txt)) % 3]
    lx = max(x, 300)                                                          # keep the label on screen
    shape(c, rrect_path(lx - 230, y - 450, 460, 100, 24), 0xFFFFFF, w=6)
    text(c, lbl, lx, y - 380, 54, 0xE2453C)
    c.restore()


def coracoes(c, x, y, s=1.0, k=0.0):
    """Chalk hearts on the wall, more and more."""
    rr = random.Random(4)
    n = int(k * 14)
    for j in range(14):
        hx, hy, r = x + rr.uniform(-420, 420) * s, y + rr.uniform(-380, 180) * s, rr.uniform(26, 60) * s
        if j < n:
            c.drawPath(_heart_path(hx, hy, r), stroke(0xFF8FB1, 7))


def bolinhas(c, x, y, s=1.0, k=0.0):
    rr = random.Random(6)
    for j in range(int(k * 9)):
        bx, by = x + rr.uniform(-330, 330) * s, y - rr.uniform(0, 40) * s
        shape(c, poly_path([(bx + math.cos(a) * 34 * rr.uniform(0.7, 1.1), by - 30 + math.sin(a) * 30 *
                             rr.uniform(0.7, 1.1)) for a in [q * 0.785 for q in range(8)]]), 0xFFFDF2, w=4)


def carta_close(c, x, y, s=1.0, k=0.0):
    """The love letter: scribbles, crossed out lines, signed with his own name misspelled."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-2)
    shape(c, rrect_path(-430, -560, 860, 700, 10), 0xFFFDF2, w=7)
    for j in range(9):
        c.drawLine(-400, -420 + j * 60, 400, -420 + j * 60, stroke(0xF2C6D6, 3))
    text(c, "Querida Cecília,", -60, -440, 64, 0x2F5DA8)
    for j, (l, r) in enumerate(((-380, 300), (-380, 180), (-380, 340))):
        yy = -340 + j * 90
        c.drawLine(l, yy - 18, r, yy - 18, stroke(0x2F5DA8, 10))
        c.drawLine(l - 10, yy - 30, r + 10, yy - 2, stroke(0xE2453C, 8))
    ch._heart(c, 300, -100, 36, 0xF0506E)
    text(c, "Ass: BTEO", -80, 60, 80, 0x2F5DA8)
    if k > 0.4:
        c.drawOval(skia.Rect.MakeLTRB(-300, -20, 140, 100), stroke(0xE2453C, 9))
    c.restore()


def petalas(c, x, y, s=1.0, k=0.0):
    """Flowers scattered on the floor after the fall."""
    if k <= 0.02:
        return
    rr = random.Random(8)
    for j in range(9):
        a = rr.uniform(-2.8, -0.3)
        d = 260 * k * rr.uniform(0.5, 1.2)
        fx, fy = x + math.cos(a) * d * 1.6, y + min(0, math.sin(a) * d * 0.4)
        cc = rr.choice((0xFF5D8F, 0xFFD23C, 0xE2453C, 0xFF8FB1))
        for q in range(5):
            b = q / 5 * 2 * math.pi
            c.drawCircle(fx + math.cos(b) * 14, fy + math.sin(b) * 14, 12, fill(cc))
        c.drawCircle(fx, fy, 8, fill(0xFFE066))


def flashback(t0, t1):
    def fn(c, t):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x8A6A3A, 70))
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 960), 1150, [col(0x000000, 0), col(0x2A1A08, 170)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), g)
        shape(c, rrect_path(40, 110, 330, 76, 20), 0x2A1A08, w=0)
        text(c, "FLASHBACK", 205, 164, 44, 0xFFE9B0)
    return (t0, t1, fn)


def romance(t0, t1):
    """Rose-coloured light for Cecília's slow motion."""
    def fn(c, t):
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 800), 1200, [col(0xFFB3D1, 40), col(0xFF6FA8, 90)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), g)
    return (t0, t1, fn)


def fx_flores(c, u, x, y, s=1.0, seed=5):
    rr = random.Random(seed)
    for j in range(8):
        vx, vy = rr.uniform(-700, 700), rr.uniform(-900, -500)
        px, py = x + vx * u * s, y + (vy * u + 1400 * u * u) * s
        cc = rr.choice((0xFF5D8F, 0xFFD23C, 0xE2453C, 0xFF8FB1))
        for q in range(5):
            b = q / 5 * 2 * math.pi + u * 6
            c.drawCircle(px + math.cos(b) * 14 * s, py + math.sin(b) * 14 * s, 12 * s, fill(cc))
        c.drawCircle(px, py, 8 * s, fill(0xFFE066))


def fx_pedra(c, u, x, y, s=1.0, seed=2):
    """Stone dust and chips flying off while someone petrifies."""
    rr = random.Random(seed)
    for j in range(16):
        a = rr.uniform(0, 2 * math.pi)
        d = (u * rr.uniform(150, 420)) * s
        px, py = x + math.cos(a) * d, y + math.sin(a) * d * 0.7 + u * u * 200 * s
        al = int(220 * (1 - u))
        c.drawRect(skia.Rect.MakeXYWH(px, py, 14 * s, 12 * s), fill(0x9C978F, al))
        c.drawCircle(px + 30 * s, py - 20 * s, 18 * s * (1 + u), fill(0xD8D2C6, al // 2))


E.FX.update(flores=fx_flores, pedra=fx_pedra)


def quarto_c(c):
    """Beto's bedroom, with Cecília's photo on the wall."""
    CN.quarto(c)
    shape(c, rrect_path(700, 560, 260, 320, 12), 0xFFFFFF, w=7)
    S._vgrad(c, 718, 578, 942, 810, 0xFFD6E6, 0xFFB3D1)
    shape(c, rrect_path(752, 640, 156, 190, 50), 0x7A3B1E, w=5)
    circle(c, 830, 700, 62, 0xF6C9A4, w=5)
    c.drawCircle(808, 700, 7, fill(INK))
    c.drawCircle(852, 700, 7, fill(INK))
    text(c, "CECÍLIA", 830, 860, 34, 0xF0506E)
    for hx, hy in ((710, 570), (960, 610), (950, 880)):
        ch._heart(c, hx, hy, 30, 0xF0506E)


S.SCENES.update(quarto_c=quarto_c)


# =========================================================================== the film
def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    PEOPLE = ["beto", "cecilia", "amigo", "e1", "e2", "e4", "e5", "e6"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    bet, cec, ami = A["beto"], A["cecilia"], A["amigo"]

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

    def head(x, y=G, s=1.0):
        return x, y - 414 * s

    def talk(a, t0, t1, rate=0.16):
        k = 0
        while t0 + k * rate < t1:
            a.at(t0 + k * rate, rate * 0.6, talk=(1.0 if k % 2 == 0 else 0.1))
            k += 1
        a.at(t1, 0.1, talk=0.0)

    def wave(a, t0, t1, arm="armR"):
        k = 0
        while t0 + k * 0.2 < t1:
            a.at(t0 + k * 0.2, 0.12, **{arm: (165 if k % 2 else 140), ("elbR" if arm == "armR" else "elbL"): 20})
            k += 1

    def sweat(t, d, x, y=G, s=1.0):
        hx, hy = head(x, y, s)
        f.effect(t, "sweat", d, x=hx, y=hy, s=s)

    # ---- statues: six props, placed per shot
    ST = ["st%d" % i for i in range(6)]
    stp = {n: f.prop(n, estatua, x=-3000, y=G, s=1.0, kind=0, bird=0.0, z=-60) for n in ST}

    def statues(t, spots):
        """spots: list of (x, y, s, kind); the remaining statues are hidden."""
        for i, n in enumerate(ST):
            if i < len(spots):
                x, y, s, kd = spots[i]
                stp[n].at(t, 0, x=x, y=y, s=s, kind=kd, z=-60 - (G - y) * 0.0)
            else:
                stp[n].at(t, 0, x=-3000)
        return ST[:len(spots)]

    pet = f.prop("petro", petro, x=-3000, y=G, s=1.0, who=0, arms=0.0, legs=0.0, body=0.0, face=0.0, lookx=0.0,
                 clock=0.0, shake=0.0, hearts=0.0, bird=0.0, z=2)
    pet.at(0, END, "lin", clock=END)
    seta_ = f.prop("seta", seta, x=-3000, y=0, s=1.0, a=0.0, txt=0, z=3000)
    cor = f.prop("coracoes", coracoes, x=540, y=G - 650, s=1.0, k=0.0, z=-500)
    bol = f.prop("bolinhas", bolinhas, x=540, y=G + 120, s=1.0, k=0.0, z=50)
    car = f.prop("carta", carta_close, x=540, y=G - 520, s=1.0, k=0.0, z=900)
    pet_fl = f.prop("petalas", petalas, x=540, y=G + 60, s=1.0, k=0.0, z=40)
    bub = f.prop("b0", PS.bubble, x=-3000, y=0, s=0.8, a=0.0, icon=0, z=2000)

    def think(t0, t1, x, y=G, s=1.0, icon=5, bs=0.6):
        hx, hy = head(x, y, s)
        bub.at(t0, 0, x=hx + 175 * bs, y=hy - 400 * bs + 40, s=bs, icon=icon, a=0.0)
        bub.at(t0, 0.18, "back", a=1.0)
        bub.at(t1 - 0.12, 0.12, a=0.0)
        sfx((t0, "pop", 0.6))

    def arrow(t0, t1, x, y, txt=0):
        seta_.at(t0, 0, x=x, y=y, a=0.0, txt=txt)
        seta_.at(t0 + 0.05, 0.2, "back", a=1.0)
        seta_.at(t1 - 0.05, 0.05, a=0.0)
        sfx((t0 + 0.05, "ding", 0.6))

    def petrify(t, x, y, s, who, parts, d=0.6):
        """Turn the listed parts to stone starting at t (each over d s, one after the other)."""
        for k, part in enumerate(parts):
            pet.at(t + k * d, d, "lin", **{part: 1.0})
            sfx((t + k * d, "rip", 0.35), (t + k * d + 0.05, "thud", 0.4))
            f.effect(t + k * d, "pedra", 0.8, x=x, y=y - (100 if part == "legs" else 300 if part != "face" else 450) * s,
                     s=s, seed=k)

    # ===================================================================== 1. the rule (0 .. 9.67)
    t = 0.0                                                                  # a town full of statues: fast pan
    names = statues(t, [(-260, G + 60, 0.9, 0), (300, G + 20, 0.9, 3), (820, G + 40, 0.9, 1), (1300, G + 60, 0.9, 2),
                        (1650, G + 40, 0.9, 4)])
    put(A["e6"], t, 560, G + 160, expr="worried", flip=-1, lookx=-0.6)
    A["e6"].walk(t, 2.3, 980)
    sh(t, 2.3, "praca", (1350, 960, 0.86), (-50, 960, 0.86), cast=["e6"], props=names, e="lin")
    ui(rule(0.05, w(0, "acabava") - 0.1, "QUEM GOSTA DE ALGUÉM E NÃO CONFESSA... VIRA PEDRA!"))
    sfx((0.0, "whoosh", 0.8), (0.4, "crickets", 0.4))
    t = 2.3                                                                  # he loves her... says nothing
    put(A["e2"], t, 360, G, expr="love", flip=1, **THINK)
    put(A["e1"], t, 780, G, expr="happy", flip=-1, lookx=-0.3)
    A["e2"].at(t + 0.9, 0.2, talk=0.8, expr="worried")
    A["e2"].at(t + 1.5, 0.2, talk=0.0, expr="sad")
    f.effect(t, "hearts", 1.2, x=360, y=G - 560, s=0.9)
    sweat(t + 1.0, w(0, "nunca") - t - 1.0, 360)
    sh(t, w(0, "nunca") - 0.05, "praca", (570, G - 420, 1.15), (570, G - 420, 1.2), cast=["e2", "e1"],
       front=CN.fg_leaves((570, G - 420, 1.15)))
    t = w(0, "nunca") - 0.05                                                 # she leaves; the stone creeps up
    put(A["e2"], t, 460, G, expr="love", flip=1, **THINK)
    put(A["e1"], t, 760, G, expr="happy", flip=1)
    A["e1"].walk(t, t + 2.0, 1400)
    pet.at(t, 0, x=460, y=G, s=1.0, who=1, arms=0.0, legs=0.0, body=0.0, face=0.0, hearts=0.0, bird=0.0, lookx=0.0)
    petrify(t + 0.8, 460, G, 1.0, 1, ["legs", "body"], 0.75)
    sh(t, w(0, "acabava") - 0.05, "praca", (560, G - 380, 1.05), (520, G - 380, 1.1), cast=["e2", "e1"],
       props=["petro"])
    t = w(0, "acabava") - 0.05                                               # ...completely
    put(A["e2"], t, 460, G, expr="love", flip=1, **THINK)
    pet.at(t, 0, legs=1.0, body=1.0)
    petrify(t + 0.1, 460, G, 1.0, 1, ["arms", "face"], 0.6)
    hide(A["e2"], t + 1.5)
    sh(t, B1[0], "praca", (460, G - 430, 1.9), (460, G - 430, 2.1), cast=["e2"], props=["petro"])
    ui(pow_(t + 1.35, B1[0], "PEDRA!"))
    sfx((t + 1.3, "boom", 0.6))

    # ===================================================================== 2. the statue city (9.67 .. 21.03)
    t = B0[1]
    pet.at(t, 0, x=-3000)
    names = statues(t, [(-200, G + 40, 0.95, 5), (240, G + 20, 0.95, 1), (700, G + 60, 0.95, 6),
                        (1150, G + 30, 0.95, 3)])
    for n, x0, x1 in (("e4", -300, 400), ("e5", 1300, 600)):
        put(A[n], t, x0, G + 200, expr="worried", flip=(1 if x1 > x0 else -1), lookx=0.4)
        A[n].walk(t, w(1, "estátuas"), x1)
    sh(t, w(1, "estátuas") - 0.05, "avenida", (500, 960, 0.85), (560, 960, 0.88), cast=["e4", "e5"], props=names)
    ui(rule(t + 0.05, w(1, "congeladas") - 0.05, "A CIDADE ESTÁ CHEIA DE ESTÁTUAS DE QUEM NÃO CONFESSOU"))
    t = w(1, "estátuas") - 0.05
    names = statues(t, [(60, G + 30, 1.0, 4), (520, G + 50, 1.0, 0), (980, G + 30, 1.0, 2)])
    sh(t, w(1, "congeladas") - 0.05, "praca", (520, G - 400, 0.95), (520, G - 420, 1.0), props=names)
    t = w(1, "congeladas") - 0.05                                            # the way out: confess!
    put(A["e4"], t, 380, G + 30, expr="love", flip=1, armL=90, elbL=-20, armR=90, elbR=-20)
    put(A["e5"], t, 700, G + 30, expr="shock", flip=-1)
    talk(A["e4"], t, t + 0.6)
    A["e5"].at(t + 0.7, 0.25, expr="love", x=560, armL=70, elbL=-50, armR=70, elbR=-50)
    A["e4"].at(t + 0.7, 0.25, x=470)
    f.effect(t + 0.8, "hearts", B1[1] - t - 0.6, x=520, y=G - 560, s=1.1)
    sh(t, B1[1], "praca", (540, G - 420, 1.25), (540, G - 420, 1.32), cast=["e4", "e5"])
    ui(tag(t + 0.05, B1[1], "QUEM CONFESSA, SE SALVA!"))
    sfx((t + 0.1, "ui_pop", 0.4), (t + 0.8, "sparkle", 0.6))
    for (t0, t1, kd, cam) in ((B0[2], w(2, "outras") - 0.05, 0, (540, G - 520, 1.35)),
                              (w(2, "outras") - 0.05, w(2, "e") - 0.05, 0, (600, G - 460, 1.8)),
                              (w(2, "e") - 0.05, w(2, "expressão") - 0.05, 2, (560, G - 500, 1.5)),
                              (w(2, "expressão") - 0.05, B1[2], 3, (540, G - 610, 2.1))):
        names = statues(t0, [(540, G + 40, 1.0, kd)])
        if kd == 3:                                                          # a pigeon lands on the despair one
            stp["st0"].at(t0 + 0.8, 0, bird=1.0)
            stp["st0"].at(t1, 0, bird=0.0)
            sfx((t0 + 0.8, "bird", 0.6))
        sh(t0, t1, "praca", cam, push(cam, 1.08), props=names, front=CN.fg_leaves(cam))
        sfx((t0, "whoosh", 0.3))
    ui(tag(B0[2] + 0.05, w(2, "outras") - 0.05, "AJOELHADO"), tag(w(2, "outras"), w(2, "e") - 0.05, "COM FLORES"),
       tag(w(2, "e"), w(2, "expressão") - 0.05, "COM UM ANEL"), tag(w(2, "expressão"), B1[2], "DESESPERO"))

    # ===================================================================== 3. Beto: never! (21.03 .. 33.64)
    t = B0[3]
    names = statues(t, [(-120, G + 20, 0.95, 4), (1160, G + 20, 0.95, 1)])
    put(bet, t, 160, G + 40, expr="smug", flip=1)
    bet.walk(t, B1[3], 620)
    put(ami, t, -260, G - 140, s=0.85, expr="happy", flip=1)
    ami.walk(t, B1[3], 60)
    sh(t, B1[3], "praca", (500, G - 380, 1.0), (560, G - 380, 1.05), cast=["beto", "amigo"], props=names)
    ui(name(w(3, "beto") - 0.1, B1[3] + 0.5, "BETO"))
    sfx((w(3, "beto"), "ding", 0.5))
    t = B0[4]                                                                # 'never going to happen to me'
    names = statues(t, [(260, G + 10, 1.0, 0)])
    put(bet, t, 700, G + 40, expr="joy", flip=-1, **POINT)
    for k in range(6):
        bet.at(t + k * 0.3, 0.15, lean=(10 if k % 2 == 0 else 2))
    talk(bet, t, w(4, "com") - 0.2)
    put(ami, t, 1100, G - 160, s=0.85, expr="smile", flip=-1)
    sh(t, w(4, "com") - 0.05, "praca", (580, G - 420, 1.1), (580, G - 420, 1.16), cast=["beto", "amigo"],
       props=names)
    ui(tag(t + 0.05, w(4, "com") - 0.05, "\"COMIGO? JAMAIS!\""))
    sfx((t + 0.4, "laugh_crowd", 0.0))
    t = w(4, "com") - 0.05
    put(bet, t, 540, G, expr="smug", **FISTS)
    sh(t, w(4, "se") - 0.05, "praca", xclose(540), push(xclose(540), 1.1), cast=["beto"])
    t = w(4, "se") - 0.05
    put(bet, t, 460, G, expr="smug", armL=160, elbL=30, armR=10, elbR=0)
    for k in range(5):
        bet.at(t + k * 0.4, 0.2, armL=(170 if k % 2 else 140))
    put(ami, t, 860, G - 150, s=0.85, expr="happy", flip=-1, armR=150, elbR=20)
    sh(t, B1[4], "praca", (600, G - 400, 1.15), (600, G - 400, 1.2), cast=["beto", "amigo"])
    ui(tag(t + 0.05, B1[4], "\"AMOR? NUNCA!\""))
    t = B0[5]                                                                # the reasons
    put(bet, t, 540, G, expr="smug", armR=150, elbR=20)
    sh(t, w(5, 8) - 1.05, "praca", close(540), push(close(540), 1.08), cast=["beto"])
    t = w(5, 8) - 1.05
    put(bet, t, 540, G, expr="worried", armL=150, elbL=150, armR=150, elbR=150)
    f.effect(t, "glow", 1.0, x=540, y=G - 430, s=0.35, color=0xFF3A2A)
    sh(t, w(5, 8) - 0.05, "praca", (540, G - 420, 1.6), push((540, G - 420, 1.6), 1.06), cast=["beto"])
    ui(pow_(t + 0.05, w(5, 8) - 0.05, "1. VERGONHA"))
    sfx((t + 0.1, "laugh_crowd", 0.5))
    t = w(5, 8) - 0.05                                                       # being turned down
    put(bet, t, 360, G, expr="love", flip=1, armR=90, elbR=-10, hold=buque)
    put(A["e1"], t, 720, G, expr="angry", flip=-1, armR=100, elbR=0)
    bet.at(t + 0.4, 0.15, expr="cry", hold=None)
    f.effect(t + 0.4, "burst", 0.5, x=360, y=G - 430, s=0.8)
    sh(t, w(5, 13) - 0.05, "praca", (540, G - 420, 1.2), (540, G - 420, 1.26), cast=["beto", "e1"])
    ui(pow_(t + 0.4, w(5, 13) - 0.05, "2. LEVAR UM FORA"))
    sfx((t + 0.4, "ui_error", 0.7), (t + 0.45, "sad", 0.5))
    t = w(5, 13) - 0.05                                                      # becoming a statue
    names = statues(t, [(240, G + 10, 1.0, 3)])
    put(bet, t, 700, G + 30, expr="shock", flip=-1, shake=1.0, **ARMS_UP)
    put(ami, t, 1060, G - 160, s=0.85, expr="smile", flip=-1)
    sh(t, B1[5], "praca", (560, G - 430, 1.1), (560, G - 430, 1.16), cast=["beto", "amigo"], props=names)
    ui(pow_(t + 0.05, B1[5], "3. VIRAR ESTÁTUA"))
    sfx((t + 0.1, "ui_glitch", 0.5))

    # ===================================================================== 4. Cecília (33.64 .. 46.76)
    t = B0[6]
    put(bet, t, 420, G + 20, expr="smug", flip=1, armL=60, elbL=-60, armR=60, elbR=-60)
    talk(bet, t, w(6, "uma") - 0.2)
    put(ami, t, 840, G - 150, s=0.85, expr="happy", flip=-1)
    sh(t, w(6, "uma") - 0.05, "avenida", (580, G - 420, 1.05), (580, G - 420, 1.1), cast=["beto", "amigo"])
    t = w(6, "uma") - 0.05                                                   # slow motion, rose light
    put(cec, t, 300, G, expr="happy", flip=1)
    cec.walk(t, w(6, "passou") + 0.4, 620)
    f.effect(t, "sparkle", w(6, "passou") - t, x=460, y=G - 480, s=1.4)
    f.effect(t, "rays", w(6, "passou") - t + 0.2, x=500, y=G - 500, s=1.0, color=0xFFB3D1)
    ui(romance(t, B1[6]))
    sh(t, w(6, "passou") - 0.05, "avenida", (460, G - 420, 1.3), (520, G - 420, 1.38), cast=["cecilia"], e="lin")
    ui(name(t + 0.1, w(6, "passou") + 0.3, "CECÍLIA"))
    sfx((t, "sparkle", 0.7), (t + 0.2, "rise", 0.5))
    t = w(6, "passou") - 0.05                                                # she passes; his head turns
    put(cec, t, 300, G + 60, expr="happy", flip=1)
    cec.walk(t, B1[6] + 0.3, 600, y1=G + 60)
    put(bet, t, 740, G - 40, expr="shock", flip=-1, lookx=-1.0, s=0.95)
    sh(t, B1[6], "avenida", (520, G - 420, 1.05), (560, G - 420, 1.08), cast=["cecilia", "beto"], e="lin")
    t = B0[7]                                                                # she looks this way...
    put(cec, t, 540, G, expr="happy", flip=-1, lookx=-0.5)
    cec.at(t + 0.8, 0.3, lookx=0.0, expr="joy")
    sh(t, w(7, "disse") - 0.05, "avenida", close(540), push(close(540), 1.08), cast=["cecilia"])
    ui(romance(t, w(7, "disse") - 0.05))
    t = w(7, "disse") - 0.05                                                 # 'Oi!' (friend right behind Beto)
    put(bet, t, 300, G + 60, expr="shock", flip=1, lookx=1.0)
    put(ami, t, 120, G - 120, s=0.9, expr="happy", flip=1, lookx=1.0)
    put(cec, t, 800, G, expr="joy", flip=-1, lookx=-1.0)
    wave(cec, t + 0.1, w(7, "os"))
    wave(ami, t + 0.35, w(7, "os"))
    sh(t, w(7, "os") - 0.05, "avenida", (460, G - 420, 0.98), (460, G - 420, 1.03), cast=["beto", "amigo", "cecilia"])
    ui(pow_(w(7, "oi") - 0.02, w(7, "os") - 0.05, "OI!"))
    sfx((w(7, "oi"), "ui_pop", 0.6))
    t = w(7, "os") - 0.05                                                    # heart eyes, jaw on the floor
    put(bet, t, 540, G, expr="shock")
    bet.at(t + 0.25, 0.15, "back", expr="love", talk=1.0, squash=1.06)
    f.effect(t + 0.25, "hearts", B1[7] - t, x=540, y=G - 520, s=1.2)
    f.punch(t + 0.25, 0.2)
    sh(t, B1[7], "avenida", xclose(540), push(xclose(540), 1.18), cast=["beto"], e="out")
    sfx((t + 0.25, "boing", 0.8), (t + 0.3, "sparkle", 0.6))
    t = B0[8]                                                                # the dream
    put(bet, t, 420, G, expr="love", flip=1, armR=70, elbR=10)
    put(cec, t, 660, G, expr="love", flip=-1, armR=70, elbR=10)
    f.effect(t, "hearts", w(8, "percebeu") - t, x=540, y=G - 600, s=1.4, n=9)
    sh(t, w(8, "percebeu") - 0.05, "sonho2", (540, G - 380, 1.2), (540, G - 400, 1.32), cast=["beto", "cecilia"])
    sfx((t, "sparkle", 0.6))
    t = w(8, "percebeu") - 0.05                                              # completely in love
    put(bet, t, 540, G, expr="love", talk=0.6, armL=150, elbL=100, armR=150, elbR=100)
    bet.at(t + 0.2, w(8, "apaixonado") - t, "lin", jump=60, lean=-8)
    f.effect(t, "hearts", B1[8] - t, x=540, y=G - 520, s=1.3)
    sh(t, B1[8], "praca", close(540), push(close(540), 1.1), cast=["beto"])
    ui(tag(t + 0.05, B1[8], "APAIXONADO!"))

    # ===================================================================== 5. trying (46.76 .. 59.20)
    t = B0[9]
    names = statues(t, [(-60, G + 10, 0.95, 4), (1150, G + 10, 0.95, 2)])
    put(bet, t, 200, G + 30, expr="love", flip=1)
    bet.walk(t, w(9, "tentando"), 720)
    for k in range(5):
        bet.at(t + k * 0.28, 0.14, jump=(30 if k % 2 == 0 else 0))
    put(ami, t, -260, G - 150, s=0.85, expr="smile", flip=1)
    ami.walk(t, w(9, "tentando"), 120)
    f.effect(t, "hearts", w(9, "tentando") - t, x=460, y=G - 560, s=1.0)
    sh(t, w(9, "tentando") - 0.05, "praca", (480, G - 400, 1.0), (560, G - 400, 1.04), cast=["beto", "amigo"],
       props=names)
    t = w(9, "tentando") - 0.05                                              # hearts on every wall
    cor.at(t, 0, k=0.0)
    cor.at(t + 0.1, w(9, "para") - t - 0.2, "lin", k=1.0)
    put(bet, t, 820, G, expr="love", flip=-1, armR=150, elbR=40, hold=buque)
    for k in range(6):
        bet.at(t + k * 0.2, 0.1, armR=(160 if k % 2 else 130))
    sh(t, w(9, "para") - 0.05, "corredor", (620, G - 560, 1.0), (620, G - 560, 1.05), cast=["beto"],
       props=["coracoes"])
    for k in range(6):
        sfx((t + 0.1 + k * 0.2, "tick", 0.3))
    t = w(9, "para") - 0.05                                                  # courage... 2%
    cor.at(t, 0, k=0.0)
    put(bet, t, 540, G, expr="effort", **FLEX)
    bet.at(t + 0.8, 0.3, **dict(REST, expr="worried"))
    sweat(t + 0.8, B1[9] - t - 0.8, 540)
    sh(t, B1[9], "praca", close(540), push(close(540), 1.1), cast=["beto"])
    ui(tag(t + 0.05, B1[9], "CORAGEM: 2%"))
    t = B0[10]                                                               # flowers...
    put(bet, t, 120, G + 40, expr="love", flip=1, armR=80, elbR=-20, hold=buque)
    bet.walk(t, w(10, "mas") - 0.05, 420)
    put(cec, t, 820, G, expr="happy", flip=-1, lookx=-0.8)
    sh(t, w(10, "mas") - 0.05, "praca", (480, G - 400, 1.0), (520, G - 400, 1.04), cast=["beto", "cecilia"])
    t = w(10, "mas") - 0.05                                                  # ...trip, face first
    put(bet, t, 420, G + 40, expr="love", flip=1, armR=80, elbR=-20, hold=buque)
    bet.walk(t, t + 0.3, 520)
    bet.at(t + 0.3, 0.25, "out", lean=80, y=G + 70, expr="shock", hold=None, **ARMS_UP)
    f.effect(t + 0.45, "flores", 0.9, x=640, y=G - 200, s=1.0)
    f.punch(t + 0.55, 0.2)
    pet_fl.at(t + 0.6, 0, x=720, y=G + 90, k=0.0)
    pet_fl.at(t + 0.6, 0.4, "out", k=1.0)
    sh(t, w(10, "na") - 0.05, "praca", (560, G - 360, 1.2), (580, G - 340, 1.25), cast=["beto"], props=["petalas"])
    sfx((t + 0.3, "whoosh", 0.5), (t + 0.55, "bodyfall", 1.0))
    ui(pow_(t + 0.55, w(10, "na") - 0.05, "PLOFT!"))
    t = w(10, "na") - 0.05                                                   # she waves... at the friend behind
    put(bet, t, 420, G + 70, expr="love", flip=1, lean=80)
    put(ami, t, 100, G - 130, s=0.88, expr="happy", flip=1)
    put(cec, t, 820, G - 10, expr="joy", flip=-1, lookx=-1.0)
    wave(cec, t, B1[10])
    wave(ami, t + 0.2, B1[10])
    pet_fl.at(t, 0, x=560, y=G + 100, k=1.0)
    sh(t, B1[10], "praca", (460, G - 400, 0.98), (460, G - 400, 1.02), cast=["beto", "amigo", "cecilia"],
       props=["petalas"])
    ui(pow_(t + 0.05, B1[10], "OI!"))
    t = B0[11]                                                               # the letter: crumpled tries
    pet_fl.at(t, 0, k=0.0)
    bol.at(t, 0, k=0.0)
    bol.at(t, w(11, "mas") - t, "lin", k=1.0)
    put(bet, t, 540, G, expr="worried", armR=60, elbR=-100)
    for k in range(4):
        bet.at(t + k * 0.38, 0.18, expr=("angry" if k % 2 else "worried"), armR=(150 if k % 2 else 60))
        sfx((t + k * 0.38 + 0.1, "cloth", 0.5))
    sh(t, w(11, "mas") - 0.05, "quarto_c", (540, G - 380, 1.15), (540, G - 380, 1.22), cast=["beto"],
       props=["bolinhas"])
    t = w(11, "mas") - 0.05                                                  # almost gives it to a statue
    names = statues(t, [(800, G, 1.0, 4)])
    put(bet, t, 380, G + 20, expr="love", flip=1, blink=1.0, armR=85, elbR=-10, hold=carta)
    bet.at(t + 0.2, 0.6, x=470)
    sweat(t, w(11, "escreveu") - t, 470)
    sh(t, w(11, "escreveu") - 0.05, "praca", (600, G - 420, 1.15), (620, G - 420, 1.2), cast=["beto"], props=names)
    ui(tag(t + 0.05, w(11, "escreveu") - 0.05, "ERA UMA ESTÁTUA..."))
    t = w(11, "escreveu") - 0.05                                             # signed 'BTEO'
    car.at(t, 0, k=0.0)
    car.at(t + 0.5, 0, k=1.0)
    sh(t, B1[11], "quarto_c", (540, G - 760, 1.35), (540, G - 760, 1.45), props=["carta"])
    ui(pow_(t + 0.55, B1[11], "BTEO?!"))
    sfx((t + 0.55, "ui_error", 0.6))

    # ===================================================================== 6. almost (59.20 .. 74.67)
    t = B0[12]
    put(bet, t, 120, G + 40, expr="worried", flip=1)
    bet.walk(t, w(12, "se") - 0.1, 400)
    put(cec, t, 800, G, expr="happy", flip=-1, lookx=-0.6)
    put(ami, t, -200, G - 150, s=0.88, expr="smile", flip=1)
    ami.walk(t, w(12, "se"), 80)
    sh(t, w(12, "se") - 0.05, "corredor", (440, G - 400, 1.0), (480, G - 400, 1.04), cast=["beto", "cecilia", "amigo"])
    t = w(12, "se") - 0.05
    put(bet, t, 420, G + 20, expr="worried", flip=1, shake=0.4)
    put(cec, t, 720, G, expr="happy", flip=-1, lookx=-1.0, looky=-0.3)
    sweat(t, B1[12] - t, 420)
    sh(t, B1[12], "corredor", (560, G - 440, 1.3), (560, G - 440, 1.36), cast=["beto", "cecilia"])
    t = B0[13]                                                               # 'Cecília, I need to tell you...'
    put(bet, t, 540, G, expr="worried", shake=0.5)
    talk(bet, t, w(13, "contar") - 0.1, 0.13)
    sweat(t, w(13, "contar") - t, 540)
    sh(t, w(13, "contar") - 0.05, "corredor", xclose(540), push(xclose(540), 1.1), cast=["beto"])
    ui(tag(t + 0.05, B1[13], "\"CECÍLIA, EU PRECISO...\""))
    t = w(13, "contar") - 0.05                                               # she smiles... over his shoulder
    put(cec, t, 540, G, expr="joy", lookx=-0.9, looky=-0.2)
    sh(t, B1[13], "corredor", close(540), push(close(540), 1.08), cast=["cecilia"])
    t = B0[14]                                                               # the bell! everyone runs between them
    put(bet, t, 300, G + 20, expr="shock", flip=1, **ARMS_UP)
    put(cec, t, 780, G, expr="happy", flip=-1)
    for n, x0 in (("e1", -300), ("e4", -500), ("e5", -700), ("e6", -900)):
        put(A[n], t, x0, G + 120, expr="joy", flip=1)
        A[n].walk(t + 0.2, w(14, "e"), x0 + 1900, kind="run")
    f.shake(t + 0.1, 0.5, 15)
    sh(t, w(14, "e") - 0.05, "corredor", (540, G - 400, 0.98), (540, G - 400, 1.02),
       cast=["beto", "cecilia", "e1", "e4", "e5", "e6"])
    sfx((t + 0.05, "fire_alarm", 0.6), (t + 0.3, "laugh_crowd", 0.3))
    for k in range(8):
        sfx((t + 0.25 + k * 0.1, "step_concrete", 0.4))
    ui(pow_(t + 0.1, w(14, "e") - 0.05, "TRIIIM!"))
    t = w(14, "e") - 0.05                                                    # courage gone
    put(bet, t, 540, G + 30, expr="sad", armL=5, elbL=0, armR=5, elbR=0, squash=0.92)
    sh(t, B1[14], "corredor", close(540), push(close(540), 1.08), cast=["beto"])
    ui(tag(t + 0.05, B1[14], "CORAGEM: 0%"))
    sfx((t + 0.1, "sad", 0.5))
    t = B0[15]                                                               # she keeps talking... to whom?
    put(bet, t, 340, G + 60, expr="love", flip=1)
    put(ami, t, 170, G - 110, s=0.9, expr="happy", flip=1)
    put(cec, t, 800, G, expr="joy", flip=-1, lookx=-1.0, looky=-0.25, armR=60, elbR=-90)
    talk(cec, t, w(15, "e") - 0.1)
    sh(t, w(15, "e") - 0.05, "praca", (480, G - 420, 1.0), (480, G - 420, 1.05), cast=["beto", "amigo", "cecilia"])
    t = w(15, "e") - 0.05
    put(bet, t, 540, G, expr="love", talk=0.5)
    think(t + 0.1, w(15, "cada"), 540, icon=5)
    sh(t, w(15, "cada") - 0.05, "praca", (560, G - 500, 1.6), (560, G - 500, 1.7), cast=["beto"], props=["b0"])
    t = w(15, "cada") - 0.05
    put(bet, t, 340, G + 60, expr="love", flip=1)
    put(ami, t, 170, G - 110, s=0.9, expr="smug", flip=1, armR=150, elbR=10)
    put(cec, t, 800, G, expr="love", flip=-1, lookx=-1.0, looky=-0.25)
    f.effect(t, "kiss", 1.2, x=760, y=G - 520, x2=200, y2=G - 520)
    sh(t, B1[15], "praca", (480, G - 420, 1.05), (480, G - 420, 1.1), cast=["beto", "amigo", "cecilia"])
    ui(tag(t + 0.05, B1[15], "\"ELA ME AMA!\" (SERÁ?)"))
    sfx((t + 0.1, "pop", 0.5))

    # ===================================================================== 7. the mirror, the confession (74.67 .. 81.44)
    t = B0[16]
    put(bet, t, 540, G, expr="effort", **FLEX)
    talk(bet, t + 0.2, w(16, "decidiu") - 0.1)
    sh(t, w(16, "decidiu") - 0.05, "quarto_c", (540, G - 450, 1.25), (540, G - 450, 1.3), cast=["beto"],
       front=lambda c: S2.mirror_frame(c, 540, G - 430, 700, 1000))
    ui(tag(t + 0.05, w(16, "decidiu") - 0.05, "TREINANDO NO ESPELHO"))
    t = w(16, "decidiu") - 0.05                                              # deep breath
    put(bet, t, 540, G, expr="effort", blink=1.0, squash=1.0)
    bet.at(t + 0.1, 0.4, squash=1.08, buff=0.3)
    bet.at(t + 0.6, 0.2, squash=1.0, buff=0.0, blink=0.0, expr="angry")
    sh(t, w(16, "tudo") - 0.05, "quarto", xclose(540), push(xclose(540), 1.1), cast=["beto"],
       front=lambda c: S2.mirror_frame(c, 540, G - 430, 700, 1000))
    sfx((t + 0.1, "rise", 0.5))
    t = w(16, "tudo") - 0.05                                                 # marching out past the statues
    names = statues(t, [(-40, G + 20, 0.95, 3), (1120, G + 20, 0.95, 0)])
    put(bet, t, 240, G + 40, expr="angry", flip=1, **FISTS)
    bet.walk(t, B1[16], 760)
    sh(t, B1[16], "praca", (520, G - 400, 1.0), (560, G - 400, 1.04), cast=["beto"], props=names)
    ui(pow_(t + 0.05, B1[16], "AGORA VAI!"))
    sfx((t, "whoosh", 0.5))
    BX = 400
    t = B0[17]                                                               # eyes closed, arms out...
    put(bet, t, BX, G + 40, flip=1, blink=1.0, **CONF)
    put(cec, t, 800, G, expr="happy", flip=-1, lookx=-1.0, looky=-0.25)
    put(ami, t, 190, G - 120, s=0.9, expr="smile", flip=1)
    f.effect(t, "rays", 1.3, x=500, y=G - 500, s=1.0, color=0xFFB3D1)
    sh(t, w(17, "terminar") - 0.05, "praca_noite", (500, G - 420, 0.98), (500, G - 420, 1.02),
       cast=["beto", "cecilia", "amigo"])
    t = w(17, "terminar") - 0.05                                             # slow push on his face
    put(bet, t, BX, G + 40, flip=1, blink=1.0, **CONF)
    talk(bet, t, w(17, "começou"), 0.14)
    sh(t, w(17, "sentir") - 0.05, "praca_noite", (BX, G - 380, 1.6), (BX, G - 380, 2.4), cast=["beto"], e="lin")
    ui(tag(t + 0.05, w(17, "sentir") - 0.05, "\"CECÍLIA, EU TE...\""))
    sfx((t, "sparkle", 0.4))
    t = w(17, "sentir") - 0.05                                               # fingertips go grey
    put(bet, t, BX, G + 40, flip=1, blink=0.0, **CONF)
    bet.at(t + 0.1, 0.1, expr="shock", talk=1.0)
    pet.at(t, 0, x=BX, y=G + 40, s=1.0, who=0, arms=0.0, legs=0.0, body=0.0, face=0.0, hearts=0.0, bird=0.0)
    pet.at(t + 0.1, B1[17] - t, "lin", arms=0.25)
    sh(t, B1[17], "praca_noite", (BX, G - 320, 1.5), (BX, G - 320, 1.6), cast=["beto"], props=["petro"])
    sfx((t + 0.1, "rip", 0.4), (t + 0.2, "ui_glitch", 0.5))

    # ===================================================================== 8. petrified (81.44 .. 89.25)
    t = B0[18]                                                               # arms
    put(bet, t, BX, G + 40, flip=1, **dict(CONF, expr="shock", talk=1.0))
    bet.at(t, 0.1, shake=0.6)
    pet.at(t, 0, shake=0.6)
    petrify(t + 0.1, BX, G + 40, 1.0, 0, ["arms"], 1.1)
    sh(t, w(18, "suas") - 0.05, "praca_noite", (BX, G - 380, 1.2), (BX, G - 380, 1.28), cast=["beto"], props=["petro"])
    ui(pow_(w(18, "pedra") - 0.05, w(18, "suas") - 0.05, "BRAÇOS!"))
    t = w(18, "suas") - 0.05                                                 # legs
    petrify(t + 0.05, BX, G + 40, 1.0, 0, ["legs", "body"], 0.6)
    sh(t, w(18, "e") - 0.05, "praca_noite", (BX, G - 260, 1.25), (BX, G - 300, 1.15), cast=["beto"], props=["petro"])
    ui(pow_(t + 0.1, w(18, "e") - 0.05, "PERNAS!"))
    t = w(18, "e") - 0.05                                                    # the face: he tries to scream
    bet.at(t, 0.1, talk=1.0, expr="love")
    petrify(t + 0.4, BX, G + 40, 1.0, 0, ["face"], 1.2)
    bet.at(t + 1.6, 0, shake=0.0)
    pet.at(t + 1.6, 0, shake=0.0)
    sh(t, B1[18], "praca_noite", (BX, G - 440, 2.4), (BX, G - 440, 2.9), cast=["beto"], props=["petro"], e="lin")
    ui(pow_(t + 0.4, B1[18], "ROSTO!"))
    sfx((t + 0.2, "ui_error", 0.4))
    t = B0[19]                                                               # fully stone
    hide(bet, t)
    pet.at(t, 0, arms=1.0, legs=1.0, body=1.0, face=1.0, shake=0.0)
    f.effect(t, "flash", 0.4)
    f.effect(t, "pedra", 0.8, x=BX, y=G - 300, s=1.4, seed=9)
    f.shake(t + 0.05, 0.5, 26)
    sh(t, B1[19], "praca_noite", (BX + 60, G - 440, 0.95), (BX + 60, G - 440, 1.02), props=["petro"])
    ui(rule(t + 0.05, B1[19], "PETRIFICADO! O CORPO INTEIRO VIROU PEDRA"))
    sfx((t, "boom", 0.9), (t + 0.1, "thud", 0.8))

    # ===================================================================== 9. the truth (89.25 .. 109.06)
    t = B0[20]                                                               # stone eyes dart: wait...
    pet.at(t, 0, lookx=0.0)
    pet.at(t + 1.0, 0.2, lookx=-0.8)
    pet.at(t + 1.8, 0.2, lookx=0.8)
    sh(t, w(20, "percebeu") - 0.05, "praca_noite", (BX, G - 430, 2.4), (BX, G - 430, 2.6), props=["petro"], e="lin")
    sh(w(20, "percebeu") - 0.05, B1[20], "praca_noite", (BX, G - 440, 3.0), (BX, G - 440, 3.3), props=["petro"],
       e="lin")
    ui(pow_(t + 1.0, B1[20], "?!"))
    sfx((t + 0.3, "fiiiu_down", 0.5), (t + 1.0, "tick", 0.5), (t + 1.8, "tick", 0.5))

    def replay_oi(t0, t1, cam, arrow_at=None):
        put(bet, t0, 300, G + 60, expr="shock", flip=1, lookx=1.0)
        put(ami, t0, 120, G - 120, s=0.9, expr="happy", flip=1, lookx=1.0)
        put(cec, t0, 800, G, expr="joy", flip=-1, lookx=-1.0)
        wave(cec, t0 + 0.1, t1)
        wave(ami, t0 + 0.3, t1)
        sh(t0, t1, "avenida", cam[0], cam[1], cast=["beto", "amigo", "cecilia"], props=["seta"])
        ui(flashback(t0, t1))
        if arrow_at is not None:
            arrow(arrow_at, t1, 120, G - 120 - 520 * 0.9 - 20, 0)

    pet.at(B0[21], 0, x=-3000)
    replay_oi(B0[21], w(21, "para") - 0.05, ((460, G - 420, 0.98), (460, G - 420, 1.02)))
    ui(pow_(w(21, "oi") - 0.05, w(21, "para") - 0.05, "OI!"))
    replay_oi(w(21, "para") - 0.05, B1[21], ((300, G - 420, 1.2), (130, G - 470, 1.4)), arrow_at=w(21, "para") + 0.4)
    sfx((w(21, "para"), "whoosh", 0.5))
    t = B0[22]                                                               # now: 'Oi!' again; Beto can't move
    pet.at(t, 0, x=300, y=G + 60, s=1.0, who=0, arms=1.0, legs=1.0, body=1.0, face=1.0, lookx=0.0, hearts=1.0)
    put(cec, t, 1000, G, expr="joy", flip=-1, lookx=-1.0)
    cec.walk(t, t + 0.6, 800)
    wave(cec, t + 0.6, w(22, "seu"))
    sh(t, w(22, "seu") - 0.05, "praca", (500, G - 420, 1.05), (500, G - 420, 1.1), cast=["cecilia"], props=["petro"])
    ui(pow_(t + 0.6, w(22, "seu") - 0.05, "OI!"))
    sfx((t + 0.6, "ui_pop", 0.6))
    t = w(22, "seu") - 0.05                                                  # the camera moves: the friend
    put(ami, t, 110, G - 130, s=0.92, expr="joy", flip=1, lookx=1.0)
    wave(ami, t + 0.2, B1[22])
    put(cec, t, 800, G, expr="joy", flip=-1, lookx=-1.0)
    sh(t, B1[22], "praca", (400, G - 420, 1.15), (160, G - 480, 1.5), cast=["amigo", "cecilia"],
       props=["petro", "seta"])
    ui(name(t + 0.6, B1[22], "MELHOR AMIGO"))
    sfx((t, "fiiiu", 0.5))
    pet.at(B0[23], 0, x=-3000)
    t = B0[23]                                                               # flashbacks: always him
    put(bet, t, 420, G + 70, expr="love", flip=1, lean=80)
    put(ami, t, 100, G - 130, s=0.88, expr="happy", flip=1)
    put(cec, t, 820, G - 10, expr="joy", flip=-1, lookx=-1.0)
    wave(cec, t, w(23, "conversou"))
    wave(ami, t + 0.2, w(23, "conversou"))
    pet_fl.at(t, 0, x=560, y=G + 100, k=1.0)
    sh(t, w(23, "conversou") - 0.05, "praca", (460, G - 400, 0.98), (460, G - 400, 1.02),
       cast=["beto", "amigo", "cecilia"], props=["petalas", "seta"])
    ui(flashback(t, w(23, "conversou") - 0.05))
    arrow(t + 0.4, w(23, "conversou") - 0.05, 100, G - 130 - 520 * 0.88 - 20, 1)
    t = w(23, "conversou") - 0.05
    pet_fl.at(t, 0, k=0.0)
    put(bet, t, 420, G + 20, expr="worried", flip=1)
    put(ami, t, 200, G - 140, s=0.88, expr="smile", flip=1)
    put(cec, t, 760, G, expr="joy", flip=-1, lookx=-1.0, looky=-0.3)
    talk(cec, t, w(23, "estava") - 0.1)
    sh(t, w(23, "estava") - 0.05, "corredor", (470, G - 420, 1.05), (470, G - 420, 1.1),
       cast=["beto", "amigo", "cecilia"], props=["seta"])
    ui(flashback(t, w(23, "estava") - 0.05))
    arrow(t + 0.3, w(23, "estava") - 0.05, 200, G - 140 - 520 * 0.88 - 20, 2)
    t = w(23, "estava") - 0.05
    put(bet, t, 340, G + 60, expr="love", flip=1)
    put(ami, t, 170, G - 110, s=0.9, expr="smug", flip=1, armR=150, elbR=10)
    put(cec, t, 800, G, expr="love", flip=-1, lookx=-1.0, looky=-0.25)
    sh(t, B1[23], "praca", (480, G - 420, 1.05), (480, G - 420, 1.1), cast=["beto", "amigo", "cecilia"],
       props=["seta"])
    ui(flashback(t, B1[23]))
    arrow(t + 0.2, B1[23], 170, G - 110 - 520 * 0.9 - 20, 2)
    t = B0[24]                                                               # in love with someone who never...
    pet.at(t, 0, x=300, y=G + 60, s=1.0, who=0, arms=1.0, legs=1.0, body=1.0, face=1.0, lookx=0.0, hearts=1.0,
           bird=0.0)
    pet.at(t + 0.9, 0, bird=1.0)
    sh(t, w(24, "apaixonado") + 0.4, "praca", (300, G - 430, 2.0), (300, G - 440, 2.2), props=["petro"])
    sfx((t + 0.9, "bird", 0.6))
    t = w(24, "apaixonado") + 0.4                                            # ...talking with the friend, not him
    put(ami, t, 380, G, expr="joy", flip=1)
    put(cec, t, 700, G, expr="joy", flip=-1)
    talk(cec, t, w(24, "nem"))
    talk(ami, t + 0.3, w(24, "nem"))
    f.effect(t, "hearts", w(24, "nem") - t, x=540, y=G - 560, s=0.9)
    sh(t, w(24, "nem") - 0.05, "praca", (540, G - 430, 1.3), (540, G - 430, 1.36), cast=["amigo", "cecilia"])
    sfx((t + 0.3, "laugh_crowd", 0.0))
    t = w(24, "nem") - 0.05
    sh(t, B1[24], "praca", (300, G - 430, 2.2), (300, G - 430, 2.4), props=["petro"])
    ui(tag(t + 0.05, B1[24], "NEM ERA COMIGO..."))
    sfx((t + 0.1, "sad", 0.6))

    # ===================================================================== 10. the kiss (109.06 .. 119.37)
    t = B0[25]
    pet.at(t, 0, bird=0.0)
    sh(t, B1[25], "praca", (420, G - 420, 1.3), (420, G - 430, 1.6), props=["petro"], e="lin")
    ui(pow_(t + 0.3, B1[25], "E PIORA..."))
    sfx((t + 0.2, "fiiiu_down", 0.5))
    t = B0[26]                                                               # she runs to him (behind the statue)
    put(ami, t, 900, G - 80, s=0.95, expr="happy", flip=-1)
    put(cec, t, 1500, G - 80, s=0.95, expr="joy", flip=-1, **ARMS_UP)
    cec.walk(w(26, "petrificado"), w(26, "deu") - 0.1, 1060, kind="run")
    sh(t, w(26, "petrificado") - 0.05, "praca", (420, G - 420, 1.25), (420, G - 420, 1.32), props=["petro"])
    sh(w(26, "petrificado") - 0.05, w(26, "correu") - 0.05, "praca", (560, G - 400, 0.95), (640, G - 420, 1.0),
       cast=["amigo", "cecilia"], props=["petro"])
    for k in range(10):
        sfx((w(26, "petrificado") + k * 0.14, "step_concrete", 0.4))
    t = w(26, "correu") - 0.05
    sh(t, w(26, "deu") - 0.05, "praca", (900, G - 440, 1.3), (960, G - 440, 1.36), cast=["amigo", "cecilia"])
    t = w(26, "deu") - 0.05                                                  # SMACK
    put(ami, t, 480, G, expr="love", flip=1, lean=-6)
    put(cec, t, 650, G, expr="love", flip=-1, lean=8, armL=100, elbL=-40, armR=100, elbR=-40)
    f.effect(t + 0.1, "hearts", w(26, "e") - t + 0.5, x=565, y=G - 560, s=1.3, n=9)
    f.effect(t + 0.05, "burst", 0.5, x=565, y=G - 430, s=1.0)
    sh(t, w(26, "e") - 0.05, "praca", (565, G - 430, 1.9), (565, G - 430, 2.1), cast=["amigo", "cecilia"])
    ui(pow_(t + 0.08, w(26, "e") - 0.05, "SMACK!"))
    sfx((t + 0.08, "pop", 0.8), (t + 0.1, "sparkle", 0.7))
    t = w(26, "e") - 0.05                                                    # dating, in front of the stone Beto
    pet.at(t, 0, x=260, y=G + 60, s=1.0)
    put(ami, t, 640, G - 40, s=0.95, expr="love", flip=1, armL=70, elbL=-50, armR=70, elbR=-50)
    put(cec, t, 800, G - 40, s=0.95, expr="love", flip=-1, armL=70, elbL=-50, armR=70, elbR=-50)
    f.effect(t, "hearts", B1[26] - t, x=720, y=G - 600, s=1.1)
    sh(t, B1[26], "praca", (500, G - 420, 1.0), (500, G - 420, 1.05), cast=["amigo", "cecilia"], props=["petro"])
    ui(tag(t + 0.05, B1[26], "NAMORANDO!"))
    sfx((t + 0.1, "applause", 0.4))

    # ===================================================================== 11. the end (119.37 .. end)
    t = B0[27]                                                               # hand in hand, away; Beto forgotten
    pet.at(t, 0, x=260, y=G + 60)
    put(ami, t, 560, G - 40, s=0.95, expr="love", flip=1, armL=40, elbL=0)
    put(cec, t, 700, G - 40, s=0.95, expr="love", flip=1, armR=40, elbR=0)
    ami.walk(t, w(27, "cidade") + 0.2, 1100)
    cec.walk(t, w(27, "cidade") + 0.2, 1240)
    sh(t, w(27, "cidade") - 0.05, "praca", (520, G - 420, 0.98), (600, G - 420, 1.02), cast=["amigo", "cecilia"],
       props=["petro"])
    t = w(27, "cidade") - 0.05                                               # in love, petrified
    sh(t, w(27, 11) - 0.05, "praca", (260, G - 440, 2.2), (260, G - 440, 2.5), props=["petro"], e="lin")
    ui(pow_(w(27, "apaixonado") - 0.05, w(27, "petrificado") - 0.05, "APAIXONADO..."),
       pow_(w(27, "petrificado") - 0.05, w(27, 11) - 0.05, "PETRIFICADO..."))
    sfx((w(27, "petrificado"), "thud", 0.5))
    t = w(27, 11) - 0.05                                                    # a selfie with the statue
    put(ami, t, 560, G, expr="joy", flip=-1, armR=160, elbR=40, hold=celular)
    put(cec, t, 760, G, expr="love", flip=-1, lean=-8)
    f.effect(t + 1.2, "flash", 0.3)
    sh(t, w(27, "amigo") - 0.05, "praca", (480, G - 440, 1.05), (480, G - 440, 1.1), cast=["amigo", "cecilia"],
       props=["petro"])
    ui(tag(t + 0.05, w(27, "amigo") - 0.05, "#CASAL #ESTÁTUA"))
    sfx((t + 1.2, "camera", 0.8))
    t = w(27, "amigo") - 0.05                                                # the town of statues
    names = statues(t, [(-150, G + 60, 0.85, 1), (620, G - 90, 0.75, 3), (900, G + 70, 0.85, 0),
                        (1180, G - 80, 0.75, 5), (40, G - 100, 0.75, 2), (1340, G + 60, 0.85, 6)])
    put(ami, t, 520, G + 40, s=0.85, expr="love", flip=1)
    put(cec, t, 640, G + 40, s=0.85, expr="love", flip=1)
    ami.walk(t, BLACK, 1000)
    cec.walk(t, BLACK, 1120)
    sh(t, BLACK, "praca", (300, G - 430, 1.1), (520, 900, 0.72), cast=["amigo", "cecilia"],
       props=["petro"] + names)
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       rule(BLACK + 0.05, END + 1, "CONFESSE ANTES QUE SEJA TARDE!"))
    sfx((BLACK - 0.2, "boom", 0.5))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "soft"), (B0[3], "light"), (B0[6], "soft"), (B0[9], "light"), (B0[17], "epic"), (B0[20], "soft"),
            (B0[25], "light"), (B0[27], "soft")]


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
