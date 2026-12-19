"""'Nesse mundo, quem passa vergonha explode!' (Beto, Letícia, the teacher and the principal).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/vergonha/audio/narracao_original.mp3).
Reuses the cast, sets (city, street, garden, dream, sky), the helmet pose, the birds and the nariz film helpers;
new here: the PUF smoke effect, classroom / bathroom / hallway sets, pool, desks, trash bin, school roof, statue,
the teacher, the principal and the pigeon costume.

python -m toon2d.nariz_voice vergonha && python -m toon2d.beto_voice vergonha   word timings
python -m toon2d.vergonha --check                                                  check_*.jpg
python -m toon2d.vergonha                                                          out.mp4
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
from . import heroes as H
from . import scenes as S
from . import scenes3 as s3
from . import vingadores as V
from . import beto as BT
from . import nariz as NZ
from .engine import Film, render, W
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle
from .library import looks as base_looks, CROWD
from .vingadores import (REST, ARMS_UP, FISTS, POINT, SHRUG, THINK, FLEX,
                         med, close, xclose, push, rule, pow_, name, tag)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "vergonha")
G = H.G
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
B1 = B0[1:] + [END]


# =========================================================================== the PUF
def fx_puf(c, u, x, y, s=1.0, seed=1):
    """Cartoon smoke explosion: puffy clouds burst out, stars fly, then it all fades."""
    r = random.Random(seed)
    k = min(1.0, u / 0.22)
    k = 1 - (1 - k) ** 3
    fade = 1 - max(0.0, (u - 0.45) / 0.55)
    a = int(255 * fade)
    for i in range(16):
        ang, d = r.uniform(0, 2 * math.pi), r.uniform(0.15, 1.0) * 230 * s * k
        rad = (60 + r.uniform(0, 90)) * s * (0.4 + 0.6 * k)
        cx, cy = x + math.cos(ang) * d, y + math.sin(ang) * d * 0.8 - 40 * s * u
        c.drawCircle(cx, cy, rad + 5, fill(INK, int(a * 0.8)))
        c.drawCircle(cx, cy, rad, fill((0xF4F4F6, 0xDADBE3, 0xC9CAD6)[i % 3], a))
    for i in range(7):                                            # flying stars
        ang = r.uniform(0, 2 * math.pi)
        d = (120 + 260 * k) * s
        sx, sy, rr = x + math.cos(ang) * d, y + math.sin(ang) * d, 22 * s
        pts = [(sx + math.cos(j * math.pi / 4) * (rr if j % 2 == 0 else rr * 0.4),
                sy + math.sin(j * math.pi / 4) * (rr if j % 2 == 0 else rr * 0.4)) for j in range(8)]
        c.drawPath(poly_path(pts), fill(0xFFD23C, a))


E.FX.update(puf=fx_puf)


def smoke_cover(t0, t1, clear_at):
    """The whole screen grey with smoke; it lifts from clear_at."""
    def fn(c, t):
        a = 1.0 if t < clear_at else max(0.0, 1 - (t - clear_at) / max(0.01, t1 - clear_at))
        r = random.Random(9)
        for i in range(34):
            x, y = r.uniform(-100, 1180), r.uniform(-100, 2020) - (1 - a) * 600
            c.drawCircle(x + 30 * math.sin(t * 1.5 + i), y, r.uniform(180, 320), fill((0xCFD0D8, 0xE4E4EA)[i % 2],
                                                                                      int(235 * a)))
    return (t0, t1, fn)


def phone_screen(t0, t1):
    """The photo everybody gets: only smoke."""
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.3)
        c.save()
        c.translate(540, 900)
        c.scale(u, u)
        shape(c, rrect_path(-300, -520, 600, 1040, 70), 0x1E1E24, w=10)
        c.drawRect(skia.Rect.MakeLTRB(-260, -440, 260, 440), fill(0x8FB8E0))
        fx_puf(c, 0.3, 0, 0, s=1.2, seed=5)
        shape(c, rrect_path(-200, 300, 400, 90, 30), 0xE2453C, w=6)
        text(c, "FOTO: SÓ FUMAÇA", 0, 362, 40, 0xFFFFFF)
        c.drawCircle(0, 480, 26, stroke(0x5A5A66, 6))
        c.restore()
    return (t0, t1, fn)


# =========================================================================== sets
def classroom(c):
    S._vgrad(c, X0, -800, X1, G, 0xD9EED8, 0xB9DDBE)
    S._rect(c, X0, G - 10, X1, 2600, 0xC99A62)
    for x in range(-600, 1700, 160):
        c.drawLine(x, G, x - 120, 2600, stroke(0xB0844F, 5))
    shape(c, rrect_path(120, 260, 840, 520, 18), 0x8B5A30, w=10)
    shape(c, rrect_path(150, 290, 780, 460, 10), 0x2F5D45, w=6, k=0.08)
    text(c, "1º DIA DE AULA", 540, 470, 80, 0xF2F2F2)
    text(c, "2 + 2 = 4", 540, 600, 60, 0xF2F2F2)
    S._rect(c, 160, 760, 920, 790, 0x8B5A30)
    circle(c, 1180, 300, 90, 0xFFFFFF, w=8)                       # clock
    c.drawLine(1180, 300, 1180, 240, stroke(INK, 8))
    c.drawLine(1180, 300, 1225, 300, stroke(INK, 8))
    shape(c, rrect_path(-460, 300, 380, 520, 14), 0xBFE6FF, w=8)    # window
    c.drawLine(-270, 300, -270, 820, stroke(INK, 6))
    c.drawLine(-460, 560, -80, 560, stroke(INK, 6))


def bathroom(c):
    S._vgrad(c, X0, -800, X1, G, 0xCFE6F2, 0xB4D4E6)
    for y in range(-760, int(G), 90):
        c.drawLine(X0, y, X1, y, stroke(0xA2C2D6, 4))
    for x in range(-600, 1700, 90):
        c.drawLine(x, -800, x, G, stroke(0xA2C2D6, 4))
    S._rect(c, X0, G - 10, X1, 2600, 0xE9EDF0)
    for x in range(-600, 1700, 120):
        for y in range(int(G), 2600, 120):
            if (x // 120 + y // 120) % 2 == 0:
                S._rect(c, x, y, x + 120, y + 120, 0xD4DAE0)
    for ux in (-40, 300, 1120, 1460):                             # urinals (kept clear of the middle)
        shape(c, rrect_path(ux - 70, 760, 140, 280, 60), 0xFFFFFF, w=7, k=0.1)
        shape(c, ellipse_path(ux, 900, 40, 70), 0xE2EEF5, w=5)
    shape(c, rrect_path(400, 130, 280, 330, 20), 0x2F6FB5, w=8)     # the sign: a man icon
    circle(c, 540, 210, 36, 0xFFFFFF, w=0)
    shape(c, rrect_path(505, 255, 70, 110, 20), 0xFFFFFF, w=0)
    c.drawLine(518, 360, 512, 420, stroke(0xFFFFFF, 18))
    c.drawLine(562, 360, 568, 420, stroke(0xFFFFFF, 18))
    text(c, "MASCULINO", 540, 520, 64, 0x2F6FB5)


def hallway(c):
    S._vgrad(c, X0, -800, X1, G, 0xF4E7C8, 0xE7D4A8)
    S._rect(c, X0, G - 10, X1, 2600, 0x9AA3AD)
    for x in range(-600, 1700, 200):
        c.drawLine(x, G, x, 2600, stroke(0x8A939D, 5))
    for k in range(-3, 9):                                        # lockers
        lx = k * 200
        shape(c, rrect_path(lx + 10, 520, 180, G - 530, 8), 0x3D7CC9, w=6, k=0.12)
        for v in range(4):
            c.drawLine(lx + 50, 580 + v * 22, lx + 150, 580 + v * 22, stroke(0x2C5E9E, 6))
        c.drawCircle(lx + 160, 900, 10, fill(0xDDE3EA))
    shape(c, rrect_path(330, 220, 420, 140, 16), 0xFFFFFF, w=7)
    text(c, "SILÊNCIO", 540, 312, 64, 0xE2453C)


S.SCENES.update(classroom=classroom, bathroom=bathroom, hallway=hallway)


# =========================================================================== props
def pool(c, x, y, s=1.0, front=1):
    """Pool water drawn in front of whoever is inside (their legs disappear)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Paint(AntiAlias=True)
    p.setColor(skia.Color4f(0.30, 0.67, 0.97, 0.88))
    c.drawRect(skia.Rect.MakeLTRB(-700, -270, 700, 120), p)
    pth = skia.Path()
    pth.moveTo(-700, -270)
    for k in range(15):
        pth.quadTo(-650 + k * 100, -300, -600 + k * 100, -270)
    c.drawPath(pth, stroke(0xFFFFFF, 10))
    shape(c, rrect_path(-720, 100, 1440, 60, 10), 0xF2F2F2, w=7)
    for lx in (380, 460):                                         # ladder
        c.drawLine(lx, -420, lx, -150, stroke(0xC9CFD6, 16))
    c.restore()


def desks(c, x, y, s=1.0):
    """A row of school desks (the kids behind them show from the waist up)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx in (-360, 0, 360):
        shape(c, rrect_path(dx - 160, -300, 320, 40, 8), 0xC9874A, w=7)
        shape(c, rrect_path(dx - 140, -262, 280, 250, 6), 0xA86E3A, w=7, k=0.1)
    c.restore()


def bin_(c, x, y, s=1.0, wob=0.0):
    """Green trash bin, lid on its head, flies around."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-200, -380), (200, -380), (170, 0), (-170, 0)]), 0x3E8E41, w=9, k=0.15)
    for k in (-110, 0, 110):
        c.drawLine(k, -330, k * 0.85, -40, stroke(0x2E6E31, 10))
    text(c, "LIXO", 0, -150, 70, 0xFFFFFF)
    for k in range(3):
        a = wob * 6 + k * 2.1
        c.drawCircle(math.cos(a) * 240, -520 + math.sin(a * 1.3) * 80, 9, fill(INK))
    c.restore()


def lid(c, x, y, s=1.0, rot=-20):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, rrect_path(-150, -30, 300, 50, 20), 0x2E7D32, w=7)
    shape(c, rrect_path(-40, -60, 80, 34, 12), 0x2E7D32, w=6)
    c.restore()


def roof(c, x, y, s=1.0):
    """The school roof (Beto stands on the ridge at y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-1300, 900), (-140, 0), (140, 0), (1300, 900)]), 0xC0503A, w=10, k=0.15)
    for k in range(1, 9):
        yy = k * 100
        c.drawLine(-140 - yy * 1.29, yy, 140 + yy * 1.29, yy, stroke(0x9C3A28, 7))
    shape(c, rrect_path(260, -260, 120, 300, 8), 0x8B5A3C, w=7)    # chimney
    shape(c, rrect_path(-260, 380, 520, 150, 16), 0xFFFFFF, w=7)
    text(c, "ESCOLA", 0, 485, 90, 0x2F5DA8)
    c.restore()


STONE = ch.Look(skin=0xB4B8BD, shirt=0xA3A8AE, pants=0x969BA1, shoes=0x8A8F95, hair=0x8F949A, hair_style="short",
                eyes=0x6A6E73, height=1.1)


def statue(c, x, y, s=1.0):
    """Hero statue on a pedestal; its head top is at y - 1010 * s."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-230, -400, 460, 400, 12), 0xC9C3B6, w=9, k=0.12)
    shape(c, rrect_path(-270, -440, 540, 60, 10), 0xB7B0A2, w=8)
    text(c, "HERÓI DA PRAÇA", 0, -190, 48, 0x6A6458)
    ch.draw(c, STONE, dict(ch.POSE, x=0, y=-440, s=1.0, expr="neutral", armR=170, elbR=0, armL=30, elbL=-100))
    c.restore()


def pigeon_head(c, look, p, x, y, R):
    shape(c, poly_path([(x - R * 1.02, y - R * 0.1), (x - R * 0.9, y - R * 0.75), (x, y - R * 1.08),
                        (x + R * 0.9, y - R * 0.75), (x + R * 1.02, y - R * 0.1), (x + R * 0.75, y - R * 0.45),
                        (x - R * 0.75, y - R * 0.45)]), 0x8E96A3, k=0.15)
    shape(c, poly_path([(x - 30, y + 14), (x + 30, y + 14), (x, y + 62)]), 0xF29E2E)
    for k in (-1, 0, 1):
        shape(c, ellipse_path(x + k * 22, y - R * 1.12, 12, 26), 0x8E96A3, w=4)


def pigeon_back(c, look, p, dims, top, hip_y):
    for sd in (-1, 1):
        shape(c, ellipse_path(sd * dims[0] * 0.75, top + 120, 70, 140), 0x7A828F, k=0.15)


def pigeon_body(c, look, p, dims, top, hip_y):
    shape(c, rrect_path(-dims[0] / 2 + 6, top + 4, dims[0] - 12, 46, 20), 0x5E8F7A, w=4)
    c.drawRect(skia.Rect.MakeLTRB(-dims[0] / 2 + 14, top + 30, dims[0] / 2 - 14, top + 46), fill(0x8E5FA8))


def looks():
    L = H.looks()
    L.update(base_looks())
    L.update(
        professora=ch.Look(skin="brown", shirt=0xF2C94C, pants=0x7B61FF, shoes=0x5A3A22, hair=0x2A1A10,
                           hair_style="bun", eyes=0x2A1A10, dress=0x7B61FF, extras=("glasses",), height=1.05),
        diretora=ch.Look(skin="light", shirt=0x6E2436, pants=0x6E2436, shoes=0x1A1A1A, hair=0x9A9AA0,
                         hair_style="bun", eyes=0x3A2A20, dress=0x6E2436, extras=("glasses", "collar"),
                         height=1.15, width=1.25),
        beto_pombo=ch.Look(skin="light", shirt=0x9AA3AD, sleeve=0x8E96A3, pants=0x8E96A3, shoes=0xF29E2E,
                           hair=0x5A3A22, hair_style="spiky", eyes=0x4A2A14,
                           fx=dict(head=pigeon_head, back=pigeon_back, body=pigeon_body)),
    )
    return L


# =========================================================================== the film
def build():
    f = Film(END, fps=30)
    L = looks()
    BT._LOOKS.update(L)
    names = ["beto", "beto_pombo", "leticia", "professora", "diretora", "homem"] + CROWD
    A = {n: f.actor(n, L[n], x=-3000, y=G) for n in names}
    bet, pom, let, pro, dire, hom = (A[k] for k in ("beto", "beto_pombo", "leticia", "professora", "diretora",
                                                    "homem"))
    KIDS = ["e1", "e2", "e3", "e4", "e5", "e6"]

    def put(a, t, x, y=G, **kw):
        kw.setdefault("helm", 0.0)
        kw.setdefault("pants", 0.0)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease"):
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e)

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

    def puf(a, t, x, y, s=1.0, big=1.0, word=True, gain=1.0, dur=1.0):
        """Shame: the actor explodes into smoke and is gone."""
        f.effect(t, "puf", dur, x=x, y=y - 280 * s, s=big * s * 1.3, seed=int(t * 10) % 50)
        a.at(t + 0.1, 0, x=-3000)
        f.punch(t, 0.16)
        sfx((t, "puf", gain), (t + 0.05, "pop", 0.5 * gain))
        if word:
            ui(pow_(t, t + 0.8, "PUF!"))

    def appear(a, t, x, y=G, **kw):
        """FIIIU: the actor pops back in somewhere else."""
        put(a, t, x, y, **kw)
        f.effect(t, "puf", 0.6, x=x, y=y - 280 * kw.get("s", 1.0), s=0.6 * kw.get("s", 1.0), seed=7)
        sfx((max(0.0, t - 0.25), "fiiiu", 0.7), (t, "pop", 0.6))

    pol = f.prop("pool", pool, x=540, y=G + 60, s=1.0, z=200)
    dsk = f.prop("desks", desks, x=540, y=G + 120, s=0.85, z=300)
    bn = f.prop("bin", bin_, x=540, y=G + 40, s=1.0, wob=0.0, z=200)
    bn.at(0, END, "lin", wob=END)
    ld = f.prop("lid", lid, x=540, y=G - 470, s=1.0, rot=-20, z=400)
    rf = f.prop("roof", roof, x=540, y=G, s=1.0, z=-100)
    sta = f.prop("statue", statue, x=540, y=G + 40, s=1.0, z=-100)
    brs = f.prop("birds", NZ.birds, x=-3000, y=900, s=0.8, n=2, a=1.0, z=900)
    tre = f.prop("tree", lambda c, x, y, s=1.0: S.big_tree(c, x, y, s=s), x=540, y=G, s=1.3, z=-200)

    # ===================================================================== 1. the rule (0 .. 11.1)
    t = 0.0                                                          # hook: his pants fall, everybody sees
    put(hom, t, 540, G, expr="smile")
    hom.at(0.35, 0.15, pants=1.0, expr="shock", squash=0.95)
    crowd_at(t, [(160, G + 60, 0.85), (920, G + 60, 0.85)], names=["e1", "e8"], expr="smile")
    laugh(A["e1"], 0.6, 1.9, point=1)
    laugh(A["e8"], 0.6, 1.9, point=-1)
    sh(t, 1.9, "city", (540, G - 300, 1.15), (540, G - 320, 1.3), cast=["homem", "e1", "e8"])
    sfx((0.35, "rip", 0.8), (0.6, "laugh_crowd", 0.6))
    t = 1.9                                                          # red face...
    put(hom, t, 540, G, expr="shock", pants=1.0, shake=0.6)
    tremble(hom, t, 3.6, 1.6)
    sh(t, w(0, "explode") - 0.1, "city", xclose(540), push(xclose(540), 1.1), cast=["homem"])
    f.effect(t, "glow", 1.6, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    ui(tag(t + 0.1, w(0, "explode") - 0.1, "VERGONHA: 100%"))
    t = w(0, "explode") - 0.1                                        # ...PUF
    put(hom, t, 540, G, expr="shock", pants=1.0, shake=1.5)
    sh(t, B1[0], "city", (540, G - 330, 1.2), (540, G - 330, 1.3), cast=["homem"])
    puf(hom, t + 0.1, 540, G, big=1.6)
    ui(rule(0.1, B1[0], "REGRA: QUEM PASSA VERGONHA EXPLODE!"))
    t = B0[1]                                                        # nobody dies: only smoke and shoes
    crowd_at(t, [(200, G + 40, 0.9), (880, G + 40, 0.9)], names=["e1", "e8"], expr="shock")
    sh(t, B1[1], "city", (540, G - 300, 1.1), (540, G - 300, 1.16), cast=["e1", "e8"])
    f.effect(t, "smoke", B1[1] - t, x=540, y=G - 100, s=1.2)
    ui(rule(t + 0.05, B1[1], "NINGUÉM MORRE: É SÓ FUMAÇA"))
    t = B0[2]                                                        # a cloud of smoke...
    sh(t, w(2, "e"), "city", (540, G - 420, 1.6), (540, G - 440, 1.9))
    f.effect(t - 0.2, "puf", w(2, "e") - t + 0.6, x=540, y=G - 420, s=1.6, seed=11)
    ui(tag(w(2, "nuvem"), w(2, "e"), "UMA NUVEM DE FUMAÇA"))
    t = w(2, "e")                                                    # ...and he pops up somewhere else
    appear(hom, t + 0.25, 540, G, expr="dizzy", pants=1.0)
    sh(t, B1[2], "garden", (540, G - 330, 1.25), (540, G - 330, 1.35), cast=["homem"])
    ui(rule(t + 0.05, B1[2], "DEPOIS, ELA REAPARECE EM OUTRO LUGAR"))

    # ===================================================================== everybody careful (11.1 .. 14.9)
    t = B0[3]
    crowd_at(t, [(100, G + 40, 0.85), (420, G, 0.85), (760, G + 20, 0.85), (1020, G + 40, 0.85)],
             names=["e2", "e4", "e6", "e7"], expr="worried", looky=0.6)
    for n, dx in zip(["e2", "e4", "e6", "e7"], (120, 100, -100, -120)):
        A[n].walk(t, B1[3], A[n].value(t)["x"] + dx)
    sh(t, w(3, "com") - 0.05, "city", (540, 1080, 0.85), (540, 1070, 0.9), cast=["e2", "e4", "e6", "e7"])
    t = w(3, "com") - 0.05
    put(A["e5"], t, 300, G, expr="worried", armL=60, elbL=-60, armR=60, elbR=-60, looky=0.6)
    A["e5"].walk(t, B1[3], 760)
    sh(t, B1[3], "street", (540, G - 320, 1.3), (540, G - 320, 1.38), cast=["e5"])
    ui(tag(t + 0.05, B1[3], "TODO CUIDADO É POUCO"))

    # ===================================================================== 2. trip -> pool (14.9 .. 18.8)
    t = B0[4]
    put(hom, t, 120, G, expr="smile")
    hom.walk(t, w(4, "tropeçou") + 0.2, 480)
    hom.at(w(4, "tropeçou") + 0.2, 0.25, "out", lean=70, jump=40, expr="shock", **ARMS_UP)
    hom.at(w(4, "tropeçou") + 0.45, 0.2, jump=0, y=G + 60, lean=85, squash=0.85)
    sh(t, w(4, "foi"), "street", (420, G - 300, 1.15), (480, G - 280, 1.25), cast=["homem"])
    sfx((w(4, "tropeçou") + 0.4, "bodyfall", 0.8), (w(4, "na") + 0.4, "laugh_crowd", 0.4))
    puf(hom, w(4, "foi") - 0.1, 560, G, word=False)
    t = w(4, "foi")                                                  # in the pool
    appear(hom, t + 0.2, 540, G + 60, expr="shock", **ARMS_UP)
    sh(t, B1[4], "garden", (540, G - 330, 1.25), (540, G - 340, 1.35), cast=["homem"], props=["pool"])
    f.effect(t + 0.25, "sparkle", 1.0, x=540, y=G - 200, s=1.4, color=0x6EC8FF, seed=4)
    sfx((t + 0.25, "whoosh", 0.5))
    ui(tag(w(4, "piscina"), B1[4], "SPLASH!"))

    # ===================================================================== 3. wrong name -> tree (18.8 .. 23.8)
    t = B0[5]
    put(pro, t, 300, G, expr="smile", **POINT)
    put(A["e3"], t, 780, G - 80, s=0.85, flip=-1, expr="neutral")
    sh(t, w(5, "nome"), "classroom", (540, G - 330, 1.1), (540, G - 330, 1.17), cast=["professora", "e3"],
       props=["desks"])
    ui(tag(t + 0.2, w(5, "nome"), "\"BOM DIA, MARCOS!\""))
    t = w(5, "nome")                                                 # "...it's Pedro"
    put(A["e3"], t, 780, G - 80, s=0.85, flip=-1, expr="angry")
    put(pro, t, 300, G, expr="shock", **POINT)
    tremble(pro, t, w(5, "e"), 1.2)
    sh(t, w(5, "e"), "classroom", close(300), push(close(300), 1.1), cast=["professora"])
    ui(tag(t + 0.05, w(5, "e"), "\"É PEDRO.\""))
    puf(pro, w(5, "e") - 0.25, 300, G, word=False)
    t = w(5, "e")                                                    # on top of a tree
    appear(pro, t + 0.2, 560, G - 760, s=0.85, expr="shock", **ARMS_UP)
    sh(t, B1[5], "garden", (540, G - 700, 1.05), (540, G - 720, 1.12), cast=["professora"], props=["tree"])
    ui(tag(w(5, "árvore"), B1[5], "PROFESSORA NA ÁRVORE"))

    # ===================================================================== 4. Beto (23.8 .. 32.3)
    t = B0[6]
    put(bet, t, 540, G, expr="worried", looky=0.6, armL=20, elbL=40, armR=20, elbR=40)
    sh(t, B1[6], "street", (540, G - 300, 1.2), (540, G - 380, 1.6), cast=["beto"])
    ui(name(w(6, "beto") - 0.1, B1[6], "BETO"))
    t = B0[7]                                                        # so shy
    put(bet, t, 540, G, expr="worried", looky=0.7, lookx=-0.4, armL=20, elbL=130, armR=20, elbR=130)
    sh(t, w(7, "quando") - 0.05, "street", close(540), push(close(540)), cast=["beto"])
    ui(tag(w(7, "tímido"), w(7, "quando") - 0.05, "TIMIDEZ: 1000%"))
    t = w(7, "quando") - 0.05                                        # someone just looks at him
    put(bet, t, 300, G, expr="worried", looky=0.6)
    put(A["e6"], t, 1000, G, flip=-1, expr="neutral")
    A["e6"].walk(t, t + 0.9, 760)
    A["e6"].at(t + 1.0, 0.2, lookx=-1.0, turn=-0.4)
    bet.at(t + 1.2, 0.2, expr="shock", squash=0.92)
    sh(t, w(7, "já") - 0.05, "street", (540, G - 330, 1.2), (540, G - 330, 1.28), cast=["beto", "e6"])
    t = w(7, "já") - 0.05                                            # ...and he trembles
    put(bet, t, 540, G, expr="shock", shake=0.8, armL=20, elbL=130, armR=20, elbR=130)
    tremble(bet, t, B1[7], 2.0)
    sh(t, B1[7], "street", xclose(540), push(xclose(540), 1.1), cast=["beto"])
    f.effect(t, "smoke", B1[7] - t, x=540, y=G - 620, s=0.5)
    sfx((t, "tick", 0.5), (t + 0.3, "tick", 0.5), (t + 0.6, "tick", 0.5))

    # ===================================================================== 5. first day of school (32.3 .. 36.3)
    t = B0[8]
    crowd_at(t, [(180, G - 40, 0.8), (540, G - 40, 0.8), (900, G - 40, 0.8)], names=["e1", "beto", "e4"],
             expr="smile")
    bet.at(t, 0, expr="worried", looky=0.5)
    sh(t, w(8, "a") - 0.05, "classroom", (540, G - 400, 0.95), (540, G - 400, 1.0), cast=["e1", "beto", "e4"],
       props=["desks"])
    t = w(8, "a") - 0.05
    put(pro, t, 540, G, expr="smile", **POINT)
    sh(t, B1[8], "classroom", close(540), push(close(540)), cast=["professora"])
    ui(tag(w(8, "pediu"), B1[8], "\"BETO, SE APRESENTE!\""))

    # ===================================================================== 6. he stands up... PUF (36.3 .. 41.8)
    t = B0[9]
    crowd_at(t, [(180, G - 40, 0.8), (900, G - 40, 0.8)], names=["e1", "e4"], expr="neutral")
    put(bet, t, 540, G - 40, s=0.8, expr="worried")
    bet.at(t + 0.2, 0.3, "back", y=G - 160)
    for n, lx in (("e1", 1.0), ("e4", -1.0)):
        A[n].at(t + 0.4, 0.2, lookx=lx, turn=lx * 0.3)
    sh(t, w(9, "abriu") - 0.05, "classroom", (540, G - 420, 1.0), (540, G - 440, 1.1), cast=["e1", "beto", "e4"],
       props=["desks"])
    t = w(9, "abriu") - 0.05                                         # opens his mouth...
    put(bet, t, 540, G, expr="shock", shake=1.0)
    tremble(bet, t, B1[9], 2.4)
    sh(t, B1[9], "classroom", xclose(540), push(xclose(540), 1.15), cast=["beto"])
    f.effect(t, "glow", B1[9] - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    sfx((t + 0.3, "tick", 0.6), (t + 0.7, "tick", 0.7), (t + 1.1, "tick", 0.8))
    t = B0[10]                                                       # PUF
    put(bet, t, 540, G, expr="shock", shake=2.4)
    sh(t, B1[10], "classroom", (540, G - 380, 1.3), (540, G - 380, 1.4), cast=["beto"])
    puf(bet, t + 0.1, 540, G, big=1.6)
    t = B0[11]                                                       # gone: an empty desk, coughing classmates
    crowd_at(t, [(180, G - 40, 0.8), (900, G - 40, 0.8)], names=["e1", "e4"], expr="shock")
    sh(t, B1[11], "classroom", (540, G - 400, 0.95), (540, G - 400, 1.0), cast=["e1", "e4"], props=["desks"])
    f.effect(t, "smoke", B1[11] - t, x=540, y=G - 300, s=1.0)

    # ===================================================================== 7. men's room (41.8 .. 44.5)
    t = B0[12]
    appear(bet, t + 0.15, 540, G, expr="shock", **ARMS_UP)
    sh(t, w(12, "banheiro") - 0.05, "bathroom", (540, 1000, 0.85), (540, 1000, 0.9), cast=["beto"])
    t = w(12, "banheiro") - 0.05
    put(bet, t, 540, G, expr="worried", lookx=-0.8, armL=60, elbL=60, armR=60, elbR=60)
    bet.at(t + 0.5, 0.2, lookx=0.8)
    sh(t, B1[12], "bathroom", close(540), push(close(540)), cast=["beto"])
    ui(tag(t + 0.05, B1[12], "BANHEIRO MASCULINO"))

    # ===================================================================== 8. the principal -> roof (44.5 .. 52.0)
    t = B0[13]
    put(bet, t, 200, G, expr="worried", lean=8, armL=60, elbL=-60, armR=60, elbR=-60)
    bet.walk(t, w(13, "mas") - 0.05, 520)
    sh(t, w(13, "mas") - 0.05, "hallway", (420, G - 330, 1.2), (480, G - 330, 1.28), cast=["beto"])
    t = w(13, "mas") - 0.05                                          # face to face with the principal
    put(bet, t, 340, G, expr="shock", lean=-10, **ARMS_UP)
    put(dire, t, 760, G, flip=-1, expr="angry", **FISTS)
    sh(t, B1[13], "hallway", (560, G - 380, 1.15), (560, G - 400, 1.25), cast=["beto", "diretora"])
    ui(name(w(13, "diretora") - 0.3, B1[13], "DIRETORA"))
    sfx((t + 0.1, "boing", 0.5))
    t = B0[14]
    put(bet, t, 340, G, expr="shock", shake=2.0, **ARMS_UP)
    put(dire, t, 760, G, flip=-1, expr="angry", **FISTS)
    sh(t, B1[14], "hallway", (560, G - 380, 1.15), (560, G - 380, 1.22), cast=["beto", "diretora"])
    puf(bet, t + 0.1, 340, G, big=1.3)
    t = B0[15]                                                       # on the school roof
    appear(bet, t + 0.15, 540, G, expr="shock", armL=120, elbL=40, armR=120, elbR=40, shake=0.6)
    sh(t, B1[15], "sky", (540, G - 330, 1.0), (540, G - 330, 1.08), cast=["beto"], props=["roof"])
    f.effect(t, "speed", B1[15] - t)
    sfx((t + 0.4, "whoosh", 0.4))

    # ===================================================================== 9. Letícia (52.0 .. 58.7)
    t = B0[16]
    put(bet, t, 540, G, expr="love", looky=-0.3, **FISTS)
    sh(t, w(16, "conquistar") - 0.05, "street", med(540), push(med(540)), cast=["beto"])
    ui(tag(w(16, "objetivo"), w(16, "letícia") - 0.05, "OBJETIVO:"))
    sh(w(16, "conquistar") - 0.05, w(16, "letícia") - 0.05, "street", close(540), push(close(540), 1.1), cast=["beto"])
    bet.at(w(16, "conquistar"), 0.2, expr="love", armR=150, elbR=-60)
    t = w(16, "letícia") - 0.05
    put(let, t, 540, G, expr="proud", armR=150, elbR=100)
    sh(t, w(16, "da") - 0.05, "city", close(540), push(close(540), 1.1), cast=["leticia"])
    f.effect(t + 0.1, "sparkle", w(16, "da") - t, x=540, y=G - 500, s=1.3)
    ui(name(t + 0.05, w(16, "da") - 0.05, "LETÍCIA"))
    sfx((t + 0.1, "sparkle", 0.5))
    t = w(16, "da") - 0.05                                           # the daydream: together, hearts
    put(bet, t, 400, G, expr="love", armR=60, elbR=10)
    put(let, t, 680, G, expr="love", flip=-1, armR=60, elbR=10)
    sh(t, B1[16], "dream", (540, G - 340, 1.2), (540, G - 350, 1.3), cast=["beto", "leticia"])
    f.effect(t, "hearts", B1[16] - t, x=540, y=G - 650, s=1.2)
    sfx((t, "sparkle", 0.5))

    # ===================================================================== courage (58.7 .. 62.6)
    t = B0[17]
    put(bet, t, 540, G, expr="angry", **FLEX)
    bet.at(t + 0.2, 0.25, "back", jump=30)
    bet.at(t + 0.45, 0.2, jump=0)
    sh(t, w(17, "e") - 0.05, "street", close(540), push(close(540)), cast=["beto"])
    f.effect(t + 0.2, "rays", w(17, "e") - t, x=540, y=900)
    ui(tag(w(17, "coragem") - 0.1, w(17, "e") - 0.05, "CORAGEM: 1%"))
    sfx((t + 0.2, "rise", 0.5))
    t = w(17, "e") - 0.05
    put(bet, t, 160, G, expr="smug")
    bet.walk(t, B1[17], 420)
    put(let, t, 820, G, flip=-1, expr="smile")
    sh(t, B1[17], "city", (520, G - 330, 1.1), (540, G - 330, 1.16), cast=["beto", "leticia"])

    # ===================================================================== 10. "Letícia, eu... eu..." PUF -> bin (62.6 .. 72.1)
    t = B0[18]
    put(bet, t, 420, G, expr="smile")
    bet.walk(t, w(18, "respirou") - 0.1, 560)
    put(let, t, 820, G, flip=-1, expr="smile")
    sh(t, w(18, "respirou") - 0.05, "city", (640, G - 330, 1.25), (660, G - 340, 1.32), cast=["beto", "leticia"])
    t = w(18, "respirou") - 0.05                                     # deep breath
    put(bet, t, 540, G, expr="effort")
    bet.at(t + 0.1, 0.5, squash=1.08, armL=40, elbL=20, armR=40, elbR=20)
    bet.at(t + 0.9, 0.3, squash=1.0)
    sh(t, w(18, "letícia") - 0.05, "city", close(540), push(close(540)), cast=["beto"])
    sfx((t + 0.1, "rise", 0.4))
    t = w(18, "letícia") - 0.05                                      # "Letícia, I... I..."
    put(bet, t, 540, G, expr="shock", shake=0.6)
    tremble(bet, t, B1[18], 2.6)
    sh(t, B1[18], "city", xclose(540), push(xclose(540), 1.15), cast=["beto"])
    f.effect(t, "glow", B1[18] - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    ui(tag(t + 0.05, B1[18], "\"LETÍCIA, EU... EU...\""))
    t = B0[19]
    put(bet, t, 420, G, expr="shock", shake=2.6)
    put(let, t, 820, G, flip=-1, expr="smile")
    sh(t, B1[19], "city", (620, G - 330, 1.2), (620, G - 330, 1.26), cast=["beto", "leticia"])
    puf(bet, t + 0.05, 420, G, big=1.4)
    let.at(t + 0.2, 0.2, expr="shock")
    t = B0[20]                                                       # in a trash bin
    appear(bet, t + 0.1, 540, G - 48, s=0.85, expr="dizzy")
    ld.at(t, 0, x=520, y=G - 600, rot=-20)
    sh(t, B1[20], "street", (540, G - 300, 1.25), (540, G - 310, 1.35), cast=["beto"], props=["bin", "lid"])
    ui(tag(w(20, "lixeira"), B1[20], "LIXO ORGÂNICO"))
    sfx((t + 0.4, "metal", 0.6))

    # ===================================================================== attempts, the helmet (72.1 .. 78.7)
    tt = B0[21]
    spots = [("city", 540, G - 160), ("bakery", 540, G), ("garden", 540, G + 60)]
    step = (w(21, "teve") - tt) / 3
    for k, (scn, x_, y_) in enumerate(spots):                        # quick attempts: PUF, PUF, PUF
        t0 = tt + k * step
        put(bet, t0, x_, y_, expr="love" if k % 2 == 0 else "shock", **ARMS_UP)
        sh(t0, t0 + step, scn, (540, G - 330, 1.25), push((540, G - 330, 1.25)), cast=["beto"],
           props=(["pool"] if scn == "garden" else []))
        puf(bet, t0 + step * 0.4, x_, y_, word=False, gain=0.7, dur=0.55)
    ui(tag(tt + 0.05, w(21, "teve"), "TENTATIVAS: 47"))
    t = w(21, "teve") - 0.05                                         # the idea
    put(bet, t, 540, G, expr="smug", **THINK)
    sh(t, w(21, "usaria") - 0.05, "street", close(540), push(close(540)), cast=["beto"])
    f.effect(t + 0.2, "shine", 0.8, x=540, y=G - 720, s=1.0)
    sfx((t + 0.2, "ding", 0.7))
    t = w(21, "usaria") - 0.05                                       # the helmet goes on
    put(bet, t, 540, G, expr="smug", lookx=0, looky=-0.8)
    bet.at(w(21, "capacete"), 0.35, "back", helm=1.0)
    sh(t, w(21, "esconder") - 0.05, "street", med(540), push(med(540)), cast=["beto"])
    sfx((w(21, "capacete") + 0.3, "metal_heavy", 0.7))
    t = w(21, "esconder") - 0.05
    put(bet, t, 540, G, expr="smug", helm=1.0, armR=150, elbR=-60)
    sh(t, B1[21], "street", (540, G - 450, 1.9), (540, G - 450, 2.05), cast=["beto"])
    ui(tag(t + 0.05, B1[21], "CAPACETE ANTI-VERGONHA"))

    # ===================================================================== 11. she smiles, the helmet trembles (78.7 .. 83.3)
    t = B0[22]
    put(let, t, 540, G, expr="happy", armR=150, elbR=100)
    sh(t, w(22, "o") - 0.05, "city", close(540), push(close(540), 1.1), cast=["leticia"])
    f.effect(w(22, "sorriu"), "shine", 0.8, x=560, y=G - 380, s=1.0)
    sfx((w(22, "sorriu"), "sparkle", 0.6))
    t = w(22, "o") - 0.05
    put(bet, t, 540, G, expr="shock", helm=1.0, shake=0.5)
    tremble(bet, t, B1[22], 3.0)
    sh(t, B1[22], "city", (540, G - 450, 1.7), (540, G - 450, 2.0), cast=["beto"])
    f.effect(t + 0.5, "smoke", B1[22] - t, x=540, y=G - 700, s=0.6)
    for k in range(5):
        sfx((t + 0.3 * k, "tick", 0.5 + 0.1 * k))

    # ===================================================================== 12. BOOOOM over the square (83.3 .. 94.0)
    t = B0[23]
    put(bet, t, 540, G, expr="shock", helm=1.0, shake=3.0, s=0.7)
    crowd_at(t, [(160, G + 60, 0.7), (920, G + 60, 0.7)], names=["e2", "e7"], expr="shock")
    put(let, t, 760, G + 40, s=0.7, flip=-1, expr="shock")
    sh(t, B1[23], "city", (540, 1080, 0.85), (540, 1080, 0.9), cast=["beto", "e2", "e7", "leticia"])
    f.effect(t + 0.1, "puf", 1.6, x=540, y=G - 300, s=4.0, seed=3)
    f.effect(t + 0.1, "flash", 0.3)
    f.shake(t + 0.1, 1.0, 40)
    for n in ("beto", "e2", "e7", "leticia"):
        A[n].at(t + 0.2, 0, x=-3000)
    sfx((t + 0.05, "boom", 1.0), (t + 0.1, "puf", 1.0), (t + 0.15, "metal_heavy", 0.6))
    ui(pow_(t + 0.1, B1[23], "BOOOOM!"), rule(t + 0.1, B1[23], "QUANTO MAIOR A VERGONHA, MAIOR A EXPLOSÃO"))
    t = B0[24]                                                       # smoke everywhere
    sh(t, w(24, "tomou") - 0.05, "city", (540, 1000, 0.75), (540, 980, 0.8))
    t2 = w(24, "tomou") - 0.05
    crowd_at(t2, [(260, G, 0.9), (820, G, 0.9)], names=["e2", "e7"], expr="dizzy", armL=30, elbL=130)
    sh(t2, B1[24], "city", (540, G - 330, 1.1), (540, G - 330, 1.16), cast=["e2", "e7"])
    ui(smoke_cover(t, w(25, "baixou"), w(25, "quando")))
    sfx((t + 0.4, "whoosh", 0.4))
    t = B0[25]                                                       # it lifts: the statue
    sh(t, w(25, "beto") - 0.05, "city", (540, G - 300, 0.9), (540, G - 400, 0.95), props=["statue"])
    t = w(25, "beto") - 0.05                                         # ...Beto on top, as a pigeon
    put(pom, t, 540, G + 40 - 1010, s=0.85, expr="shock", armL=120, elbL=20, armR=120, elbR=20)
    brs.at(t, 0, x=660, y=G + 40 - 1010 + 10, a=1.0, n=2)
    sh(t, w(25, "vestido") - 0.05, "city", (540, G - 700, 0.8), (540, G - 1150, 1.05), cast=["beto_pombo"],
       props=["statue", "birds"])
    sfx((t + 0.2, "whoosh", 0.4))
    t = w(25, "vestido") - 0.05
    put(pom, t, 540, G + 40 - 1010, s=0.85, expr="worried", armL=120, elbL=20, armR=120, elbR=20)
    sh(t, B1[25], "city", (560, G - 1330, 2.0), (560, G - 1330, 2.2), cast=["beto_pombo"],
       props=["statue", "birds"])
    ui(tag(w(25, "pombo") - 0.2, B1[25], "VESTIDO DE POMBO"))
    sfx((w(25, "pombo"), "boing", 0.6))

    # ===================================================================== 13. laughter, he's famous (94.0 .. 102.5)
    SY = G + 40 - 1010
    t = B0[26]
    crowd_at(t, [(100, G + 160, 0.8), (330, G + 200, 0.85), (760, G + 200, 0.85), (980, G + 160, 0.8)],
             names=["e1", "e3", "e5", "e8"])
    for n, p_ in zip(["e1", "e3", "e5", "e8"], (1, 1, -1, -1)):
        laugh(A[n], t, B1[26], point=p_)
    put(pom, t, 540, SY, s=0.85, expr="sad")
    sh(t, B1[26], "city", (540, G - 500, 0.72), (540, G - 500, 0.76), cast=["beto_pombo", "e1", "e3", "e5", "e8"],
       props=["statue", "birds"])
    sfx((t, "laugh_crowd", 1.0))
    t = B0[27]                                                       # photos and flashes
    crowd_at(t, [(120, G + 120, 0.85), (380, G + 160, 0.9), (700, G + 160, 0.9), (960, G + 120, 0.85)],
             names=["e2", "e4", "e6", "e7"], expr="joy", looky=-0.6)
    for n in ("e2", "e4", "e6", "e7"):
        A[n].at(t, 0, hold=s3.phone_hand(1), armR=150, elbR=30)
    sh(t, w(27, "beto") - 0.05, "city", (540, G - 120, 1.0), (540, G - 120, 1.05), cast=["e2", "e4", "e6", "e7"])
    f.effect(t + 0.1, "flash", w(27, "beto") - t)
    sfx((t + 0.1, "camera", 0.6), (t + 0.5, "camera", 0.5), (t + 0.9, "camera", 0.5))
    t = w(27, "beto") - 0.05                                         # ...he is not sad
    put(pom, t, 540, SY, s=0.85, expr="shock")
    pom.at(w(27, "triste"), 0.3, expr="happy")
    sh(t, B1[27], "city", (560, SY - 330, 2.0), (560, SY - 330, 2.15), cast=["beto_pombo"],
       props=["statue", "birds"])
    t = B0[28]                                                       # famous!
    put(pom, t, 540, SY, s=0.85, expr="joy", **ARMS_UP)
    pom.at(t + 0.2, 0.25, "back", jump=30)
    pom.at(t + 0.45, 0.2, jump=0)
    sh(t, B1[28], "city", (540, SY - 200, 1.2), (540, SY - 220, 1.3), cast=["beto_pombo"], props=["statue", "birds"])
    f.effect(t, "flash", B1[28] - t)
    f.effect(t + 0.1, "sparkle", B1[28] - t, x=540, y=SY - 400, s=1.4)
    ui(tag(w(28, "famoso") - 0.2, B1[28], "FAMOSO!"))
    sfx((t + 0.2, "applause", 0.7), (t + 0.3, "camera", 0.6))

    # ===================================================================== 14. everyone wants a photo (102.5 .. 107.9)
    t = B0[29]
    crowd_at(t, [(-60, G + 40, 0.75), (180, G + 60, 0.8), (420, G + 80, 0.85), (680, G + 80, 0.85),
                 (920, G + 60, 0.8), (1160, G + 40, 0.75)], names=["e1", "e2", "e3", "e4", "e5", "e6"],
             expr="joy", looky=-0.4)
    for n in ("e1", "e2", "e3", "e4", "e5", "e6"):
        A[n].at(t, 0, hold=s3.phone_hand(1), armR=150, elbR=30)
    sh(t, w(29, "agora") - 0.05, "city", (540, G - 260, 0.9), (540, G - 260, 0.95),
       cast=["e1", "e2", "e3", "e4", "e5", "e6"])
    ui(tag(w(29, "problema") - 0.2, w(29, "agora") - 0.05, "PROBLEMA:"))
    t = w(29, "agora") - 0.05                                        # the queue for selfies, closer and closer
    put(pom, t, 540, G, expr="smile")
    pom.at(t + 1.2, 0.4, expr="worried")
    crowd_at(t, [(80, G + 120, 0.9), (1000, G + 120, 0.9)], names=["e7", "e8"], expr="joy")
    A["e7"].at(t, 0, hold=s3.phone_hand(1), armR=150, elbR=30)
    A["e8"].at(t, 0, hold=s3.phone_hand(1), armR=150, elbR=30, flip=-1)
    A["e7"].walk(t, w(29, "foto"), 300)
    A["e8"].walk(t, w(29, "foto"), 780)
    sh(t, w(29, "foto") - 0.05, "city", (540, G - 330, 1.1), (540, G - 340, 1.25), cast=["beto_pombo", "e7", "e8"])
    ui(tag(t + 0.1, w(29, "foto") - 0.05, "FILA PARA SELFIE: 300"))
    t = w(29, "foto") - 0.05
    put(pom, t, 540, G, expr="worried", shake=0.5)
    tremble(pom, t, B1[29], 1.4)
    sh(t, B1[29], "city", close(540), push(close(540), 1.1), cast=["beto_pombo"])
    sfx((t + 0.2, "tick", 0.5), (t + 0.6, "tick", 0.6))

    # ===================================================================== 15. cameras... PUF (107.9 .. 115)
    t = B0[30]
    crowd_at(t, [(140, G + 200, 1.0), (940, G + 200, 1.0)], names=["e2", "e5"], expr="joy")
    A["e2"].at(t, 0, hold=s3.phone_hand(1), armR=120, elbR=20)
    A["e5"].at(t, 0, hold=s3.phone_hand(1), armR=120, elbR=20, flip=-1)
    put(pom, t, 540, G - 40, s=0.8, expr="shock")
    for k in range(5):
        pom.at(t + 0.25 * k, 0.12, lookx=(1 if k % 2 == 0 else -1))
    sh(t, w(30, "apontava") - 0.05, "city", (540, G - 260, 1.0), (540, G - 280, 1.1), cast=["beto_pombo", "e2", "e5"])
    sfx((t + 0.2, "camera", 0.5), (t + 0.6, "camera", 0.5))
    t = w(30, "apontava") - 0.05                                     # trembling face
    put(pom, t, 540, G, expr="shock", shake=1.0)
    tremble(pom, t, B1[30], 3.0)
    sh(t, B1[30], "city", xclose(540), push(xclose(540), 1.2), cast=["beto_pombo"])
    f.effect(t, "flash", B1[30] - t)
    f.effect(t, "glow", B1[30] - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    t = B0[31]                                                       # PUF
    put(pom, t, 540, G - 40, s=0.8, expr="shock", shake=3.0)
    crowd_at(t, [(140, G + 200, 1.0), (940, G + 200, 1.0)], names=["e2", "e5"], expr="joy")
    sh(t, B1[31], "city", (540, G - 260, 1.0), (540, G - 260, 1.05), cast=["beto_pombo", "e2", "e5"])
    puf(pom, t + 0.05, 540, G - 40, s=0.8, big=2.0)
    t = B0[32]                                                       # the photo: only smoke
    sh(t, w(32, "de") - 0.05, "city", (540, 1000, 0.85), (540, 1000, 0.88))
    ui(phone_screen(t, w(32, "de") - 0.05))
    sfx((t + 0.1, "camera", 0.7))
    t = w(32, "de") - 0.05                                           # the end: he reappears... in the selfie queue
    appear(bet, t + 0.1, 540, G, expr="smile", pants=1.0)
    bet.at(t + 0.6, 0.15, expr="shock")
    crowd_at(t, [(140, G + 160, 0.95), (940, G + 160, 0.95)], names=["e3", "e6"], expr="joy")
    A["e3"].at(t, 0, hold=s3.phone_hand(1), armR=120, elbR=20)
    A["e6"].at(t, 0, hold=s3.phone_hand(1), armR=120, elbR=20, flip=-1)
    tremble(bet, t + 0.6, BLACK, 2.5)
    sh(t, BLACK, "city", (540, G - 330, 1.15), (540, G - 380, 1.5), cast=["beto", "e3", "e6"])
    f.effect(t + 0.6, "flash", BLACK - t - 0.6)
    ui(tag(t + 0.2, BLACK, "DE CUECA!"))
    sfx((t + 0.6, "camera", 0.7), (t + 0.8, "laugh_crowd", 0.7))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       pow_(BLACK + 0.2, END + 1, "PUF!"))
    sfx((BLACK + 0.2, "puf", 1.0))

    # ===================================================================== captions: one word at a time
    words = [(x[0].strip('"'), x[1]) for ln in LN for x in ln["words"]]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[6], "soft"), (B0[16], "light"), (B0[22], "epic"), (B0[25], "light")]


def make_music(path, dur):
    V.SECTIONS = SECTIONS
    V.make_music(path, dur)


def check(film):
    long_ = [(round(a, 2), round(b - a, 2)) for a, b in film.cuts if b - a > 3.0]
    assert not long_, "shots over 3 s: %s" % long_
    BT.CLIP, BT.B0, BT.B1 = CLIP, B0, B1
    BT.check(film)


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
