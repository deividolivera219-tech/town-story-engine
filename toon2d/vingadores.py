"""'Os Vingadores: o único sem poderes' in the 2D cartoon style, staged on the ElevenLabs narration.

python -m toon2d.vingadores_voice     join the takes -> bounce/clips/vingadores/audio/vo.wav + timings.json
python -m toon2d.vingadores --check   4 frames per line -> bounce/clips/vingadores/check_*.jpg
python -m toon2d.vingadores           full render -> bounce/clips/vingadores/out.mp4
"""
import json
import math
import os
import subprocess
import sys
import time
import wave

import numpy as np
import skia

from . import engine as E
from . import heroes as H
from . import scenes as S
from . import scenes2 as S2
from . import scenes3 as s3
from .engine import Film, render, W
from .gfx import back_out, font, fill, stroke
from .library import CROWD

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "vingadores")
G = H.G

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END = TM["duration"]
LN = TM["lines"]


def _k(i, key):
    if isinstance(key, int):
        return key if key >= 0 else len(LN[i]["words"]) + key
    for k, (w_, s_, e_) in enumerate(LN[i]["words"]):
        if w_.lower().strip('.,!?…"') == key:
            return k
    raise KeyError((i, key))


def w(i, key=0):
    """Start time of a word of line i (index or the word itself)."""
    return LN[i]["words"][_k(i, key)][1]


def we(i, key=-1):
    return LN[i]["words"][_k(i, key)][2]


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [END]

REST = dict(armL=8, armR=8, elbL=10, elbR=10, legL=3, legR=3, lean=0, tilt=0, jump=0, squash=1.0, lookx=0, looky=0,
            shake=0, turn=0, hold=None, nod=0, flip=1, back=0, s=1.0, expr="smile", power=1.0, buff=0.0, glare=1.0)
ARMS_UP = dict(armL=160, elbL=15, armR=160, elbR=15)
FISTS = dict(armL=40, elbL=-110, armR=40, elbR=-110)          # hands on hips
POINT = dict(armR=95, elbR=0)
SHRUG = dict(armL=60, elbL=-60, armR=60, elbR=-60)
THINK = dict(armR=30, elbR=140)
FLEX = dict(armL=95, elbL=-100, armR=95, elbR=-100)
PLEAD = dict(armL=35, elbL=95, armR=35, elbR=95)
FLY = dict(armR=170, elbR=0, armL=20, elbL=10, legL=-10, legR=20, lean=18)
SHIELD = dict(hold=H.hold_shield, armR=50, elbR=40)
MALLET = dict(hold=H.hold_mallet, armR=25, elbR=50)
MALLET_UP = dict(hold=H.hold_mallet_zap, armR=165, elbR=5)
DUMB = dict(hold=H.hold_dumbbell, armR=40, elbR=95)

# camera sizes: (x, y, zoom) for a character standing at scale s
def wide(x=540, z=0.92):
    return (x, 1180, z)


def med(x, s=1.0):
    return (x, G - 270 * s, 1.45 / s)


def close(x, s=1.0):
    return (x, G - 410 * s, 2.3 / s)


def xclose(x, s=1.0):
    return (x, G - 425 * s, 3.3 / s)


def push(c, k=1.12):
    return (c[0], c[1], c[2] * k)


# ------------------------------------------------------------------------- screen overlays
def _pop(t, t0, d=0.3):
    return back_out(min(1.0, max(0.0, (t - t0) / d)))


def rule(t0, t1, txt):
    return (t0, t1, lambda c, t: E.draw_caption(c, t, [t0, t0 + 99, txt, "rule"]))


def pow_(t0, t1, txt):
    return (t0, t1, lambda c, t: E.draw_caption(c, t, [t0, t0 + 99, txt, "pow"]))


def name(t0, t1, txt):
    return (t0, t1, lambda c, t: E.draw_caption(c, t, [t0, t0 + 99, txt, "name"]))


def tag(t0, t1, txt):
    def fn(c, t):
        k = _pop(t, t0, 0.25)
        f = font(58, "Montserrat-900.ttf")
        lw = f.measureText(txt)
        c.save()
        c.translate(540, 250)
        c.scale(k, k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-lw / 2 - 40, -60, lw / 2 + 40, 40), 24, 24),
                    fill(0x221A20, 210))
        c.drawString(txt, -lw / 2, 20, f, fill(0xFFFFFF))
        c.restore()
    return (t0, t1, fn)


def checklist(items, t1):
    """Report card: items = [(label, ok, t_show)]."""
    t0 = items[0][2]

    def fn(c, t):
        k = _pop(t, t0, 0.3)
        c.save()
        c.translate(540, 520)
        c.scale(k, k)
        s3._panel(c, -400, -250, 800, 120 + 110 * len(items), 34, 0xFFFFFF)
        f = font(56, "Montserrat-900.ttf")
        for n, (label, ok, ts) in enumerate(items):
            if t < ts:
                continue
            u = _pop(t, ts, 0.2)
            y = -160 + n * 110
            c.drawString(label, -340, y + 20, f, fill(0x221A20))
            c.save()
            c.translate(290, y)
            c.scale(u, u)
            if ok:
                c.drawPath(s3.poly_path([(-36, 0), (-8, 30), (40, -34)], close=False), stroke(0x2FA84F, 18))
            else:
                c.drawLine(-32, -32, 32, 32, stroke(0xE2453C, 18))
                c.drawLine(32, -32, -32, 32, stroke(0xE2453C, 18))
            c.restore()
        c.restore()
    return (t0, t1, fn)


def card(t0, t1, txt, color):
    return (t0, t1, lambda c, t: H.hero_card(c, txt, t - t0, color, y=330))


def fim(t0):
    def fn(c, t):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000, int(min(1, (t - t0) / 0.4) * 200)))
        k = _pop(t, t0 + 0.2, 0.4)
        f = font(220, "Montserrat-900.ttf")
        c.save()
        c.translate(540, 900)
        c.scale(k, k)
        lw = f.measureText("FIM")
        c.drawString("FIM", -lw / 2, 0, f, stroke(0x221A20, 30))
        c.drawString("FIM", -lw / 2, 0, f, fill(0xF6D33C))
        c.restore()
    return (t0, END + 1, fn)


def battery_ui(t0, t1, pct):
    return (t0, t1, lambda c, t: H.battery(c, 540, 330, pct, t - t0, _pop(t, t0)))


def stamp_ui(t0, t1, txt, color=0xE2453C):
    return (t0, t1, lambda c, t: H.stamp(c, txt, t - t0, color=color))


def dark_ui(t0, t1, a=90):
    return (t0, t1, lambda c, t: H.dark_tint(c, a))


# ------------------------------------------------------------------------- the film
def build():
    f = Film(END, fps=30)
    L = H.looks()
    A = {n: f.actor(n, L[n], x=-3000, y=G) for n in ["lucas", "mae"] + CROWD + H.HEROES + ["destino"]}
    luc, cap, fer, tho, hul, des, mae = (A[k] for k in ("lucas", "capitao", "ferro", "thor", "hulk", "destino", "mae"))
    for a in (tho, des):
        a.at(0, END, "lin", cape=END * 3.0)           # capes keep waving
    DEF = {"hulk": dict(buff=2.0)}

    def put(a, t, x, y=G, **kw):
        nm = next(k for k, v in A.items() if v is a)
        a.at(t, 0, **dict(REST, **dict(DEF.get(nm, {}), x=x, y=y, **kw)))

    def say(a, i):
        a.talk(w(i) + 0.02, we(i))

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease"):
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

    def cheer(a, t0, t1, ph=0.0):
        t, k = t0 + ph, 0
        while t < t1 - 0.1:
            a.at(t, 0.15, "out", jump=(34 if k % 2 == 0 else 0), **ARMS_UP)
            t += 0.24
            k += 1
        a.at(t, 0.15, jump=0)

    def fly(a, t0, t1, x0, y0, x1, y1, s=0.8, **kw):
        put(a, t0, x0, y0, s=s, flip=(1 if x1 >= x0 else -1), expr="joy", **dict(FLY, **kw))
        a.at(t0, t1 - t0, "lin", x=x1, y=y1)

    def bang(t, amt=0.1, shake=0):
        f.punch(t, amt)
        if shake:
            f.shake(t, 0.35, shake)

    mach = f.prop("machine", H.machine, x=820, y=G, s=0.85, on=0.0, broken=0.0, open_=0.0, clock=0.0, z=-50)
    mach.at(0, END, "lin", clock=END)
    shp = f.prop("shield", H.shield, x=-3000, y=G, s=0.9)
    plk = f.prop("plank", H.plank, x=-3000, y=G, rot=-80)
    pst = f.prop("poster", H.poster, x=760, y=760, s=0.9, z=-900)
    tmb = f.prop("tumble", S.tumbleweed, x=-3000, y=G - 50, rot=0, s=0.8)
    dog = f.prop("dog", S2.dog, x=-3000, y=G + 40, pose="stand", s=1.1, buff=1.0, face="angry", flip=-1)
    thk = f.prop("thought", s3.thought, x=-3000, y=700, s=1.0, a=1.0, z=-900)
    table = f.prop("table", H.judges_table, x=540, y=G + 30, s=1.0, z=400)

    # ===================================================================== SCENE 1: a world of superpowers
    # L0 hook: a flyer zooms past, the whole city using powers
    t = 0.0
    crowd_at(t, [(60, G + 60, 0.9), (300, G + 110, 0.95), (780, G + 100, 0.95), (1020, G + 60, 0.9),
                 (-180, G + 80, 0.9), (1240, G + 80, 0.9), (540, G + 160, 1.0), (180, G + 170, 1.0)])
    fly(A["e2"], t, 2.4, -500, 700, 1600, 520, s=0.75)
    fly(A["e6"], t, 2.8, 1700, 420, -400, 600, s=0.6)
    put(A["e1"], t, 120, G + 80, s=0.95, expr="joy", armR=120, elbR=20)
    put(A["e3"], t, 960, G + 80, s=0.95, expr="joy", armL=120, elbL=20)
    for i, n in enumerate(["e4", "e5", "e7", "e8"]):
        cheer(A[n], t + 0.1 + 0.06 * i, w(0, "nasceu"))
    sh(t, w(0, "nasceu"), "city", (540, 1000, 1.0), (540, 1060, 1.15), cast=CROWD)
    f.effect(0.0, "speed", 0.8)
    f.effect(0.1, "fire", w(0, "nasceu"), x=230, y=1060, s=1.0)
    f.effect(0.2, "zap", w(0, "nasceu") - 0.2, x=850, y=1060, s=1.0, seed=2)
    f.effect(0.5, "sparkle", 1.0, x=540, y=760, s=1.6)
    bang(0.05, 0.12)
    ui(rule(0.15, w(0, "uma"), "NESSE MUNDO, TODO MUNDO TEM SUPERPODER."))
    sfx((0.0, "whoosh", 0.9), (0.1, "zap", 0.5), (0.4, "sparkle", 0.5), (1.2, "whoosh", 0.5))
    # glowing eyes + levitating neighbour
    t = w(0, "nasceu") - 0.05
    put(A["e7"], t, 400, G + 40, s=1.0, expr="smug")
    put(A["e4"], t, 700, G - 120, s=1.0, expr="joy", **dict(armL=60, elbL=20, armR=60, elbR=20, legL=-15, legR=15))
    A["e4"].at(t, 1.6, y=G - 200)
    sh(t, w(0, "existia"), "street", (540, 1130, 1.35), (560, 1110, 1.45), cast=["e7", "e4"])
    f.effect(t + 0.15, "glow", 1.4, x=362, y=1028, s=0.12, color=0xFF5A4A)
    f.effect(t + 0.15, "glow", 1.4, x=438, y=1028, s=0.12, color=0xFF5A4A)
    f.effect(t + 0.2, "sparkle", 1.2, x=700, y=1150, s=1.2, seed=5)
    sfx((t + 0.15, "rise", 0.5))
    # the extraordinary city
    t = w(0, "existia") - 0.05
    sh(t, w(0, 17) - 0.05, "city", (540, 900, 0.7), (540, 960, 0.85), cast=CROWD[:6])
    crowd_at(t, [(60, G + 60, 0.9), (300, G + 110, 0.95), (780, G + 100, 0.95), (1020, G + 60, 0.9),
                 (-180, G + 80, 0.9), (1240, G + 80, 0.9)])
    fly(A["e2"], t, w(0, 17), 1700, 500, -500, 420, s=0.6)
    for i, n in enumerate(CROWD[:6]):
        if n != "e2":
            cheer(A[n], t + 0.05 * i, w(0, 17))
    f.effect(t + 0.2, "rays", w(0, 17) - t, x=540, y=900)
    f.effect(t + 0.3, "sparkle", 1.2, x=540, y=600, s=2.0, seed=9)
    sfx((t + 0.2, "sparkle", 0.5))
    # flying to work
    t = w(0, 17) - 0.05
    for k, (n, y0, s_) in enumerate((("e5", 1100, 0.85), ("e8", 800, 0.7), ("e3", 1350, 0.95))):
        fly(A[n], t + 0.15 * k, w(0, "controlavam") + 0.2, -300 - 200 * k, y0, 1500, y0 - 120, s=s_,
            hold=s3.toolbox)
    sh(t, w(0, "controlavam") - 0.05, "sky", (540, 1050, 0.85), (600, 1000, 0.95), cast=["e5", "e8", "e3"])
    f.effect(t, "speed", w(0, "controlavam") - t)
    ui(tag(t + 0.1, w(0, "controlavam") - 0.05, "8:00 DA MANHÃ"))
    sfx((t, "whoosh", 0.6), (t + 0.5, "whoosh", 0.4))
    # elements
    t = w(0, "controlavam") - 0.05
    put(A["e1"], t, 300, G + 40, s=1.0, expr="smug", armR=95, elbR=-30)
    put(A["e6"], t, 780, G + 40, s=1.0, expr="joy", armL=95, elbL=-30)
    sh(t, w(0, "possuíam") - 0.05, "street", (540, 1140, 1.25), (540, 1120, 1.4), cast=["e1", "e6"])
    f.effect(t + 0.1, "fire", w(0, "possuíam") - t, x=400, y=1100, s=1.2)
    f.effect(t + 0.1, "zap", w(0, "possuíam") - t, x=680, y=1100, s=1.2, seed=4, n=6)
    sfx((t + 0.1, "zap", 0.6))
    # changing the destiny of humanity
    t = w(0, "possuíam") - 0.05
    put(A["e8"], t, 540, G + 20, s=1.0, expr="proud", **ARMS_UP)
    A["e8"].at(t + 0.3, 1.5, "out", y=G - 260)
    crowd_at(t, [(160, G + 120, 0.9), (920, G + 120, 0.9), (-60, G + 80, 0.85), (1140, G + 80, 0.85)],
             names=["e1", "e6", "e3", "e5"], expr="shock", looky=-1)
    sh(t, B1[0], "city", (540, 1000, 0.95), (540, 900, 1.05), cast=["e8", "e1", "e6", "e3", "e5"])
    f.effect(t + 0.2, "beam", B1[0] - t, x=540, y=900, x2=540, y2=-600, s=1.4)
    f.effect(t + 0.2, "rays", B1[0] - t, x=540, y=900)
    sfx((t + 0.2, "rise", 0.6), (t + 0.4, "sparkle", 0.5))

    # L1 among millions... someone completely different
    t = B0[1]
    crowd_at(t, [(-120, G + 60, 0.85), (140, G + 110, 0.9), (380, G + 60, 0.85), (700, G + 60, 0.85),
                 (940, G + 110, 0.9), (1200, G + 60, 0.85), (1450, G + 100, 0.9), (-380, G + 100, 0.9)])
    for i, n in enumerate(CROWD):
        A[n].at(t, 0, expr="joy")
        cheer(A[n], t + 0.05 * i, B1[1])
    fly(A["e2"], t, B1[1], -500, 650, 1700, 560, s=0.6)
    put(luc, t, 560, G + 140, s=1.0, expr="smile")
    sh(t, w(1, "existia") - 0.05, "city", (540, 1050, 0.8), (540, 1050, 0.9), cast=CROWD + ["lucas"])
    f.effect(t + 0.1, "fire", 1.6, x=140, y=1250, s=0.8)
    f.effect(t + 0.2, "zap", 1.5, x=940, y=1220, s=0.8, seed=6)
    t2 = w(1, "existia") - 0.05
    sh(t2, B1[1], "city", (560, 1250, 1.1), (560, 1190, 1.6), cast=CROWD + ["lucas"], e="out")
    luc.at(w(1, "completamente"), 0.3, expr="smile", armR=150, elbR=30)
    luc.at(w(1, "completamente") + 0.4, 0.2, armR=120, elbR=50)
    luc.at(w(1, "completamente") + 0.6, 0.2, armR=150, elbR=30)
    f.effect(t + 0.6, "sparkle", 1.2, x=200, y=1000, s=1.4, seed=10)
    sfx((t2, "whoosh", 0.4), (w(1, "diferente"), "pop", 0.5))

    # L2 his name was Lucas
    t = B0[2]
    put(luc, t, 540, G, expr="happy", armR=150, elbR=30)
    sh(t, B1[2], "city", close(540), xclose(540), cast=["lucas"])
    ui(name(w(2, "lucas"), B1[2], "LUCAS"))
    sfx((w(2, "lucas"), "ding", 0.5))

    # ===================================================================== SCENE 2: the only normal guy
    # L3
    t = B0[3]
    put(luc, t, 200, G + 40, expr="smile")
    luc.walk(t, w(3, "não"), 700)
    fly(A["e2"], t, w(3, "não"), 1500, 760, -400, 700, s=0.7)
    put(A["e5"], t, 980, G + 20, s=0.95, expr="joy", armL=150, elbL=20, armR=150, elbR=20)
    A["e5"].at(t + 0.4, 2.0, y=G - 140)
    sh(t, w(3, "não"), "street", (520, 1100, 0.95), (640, 1100, 1.0), cast=["lucas", "e5", "e2"])
    sfx((t + 0.3, "whoosh", 0.5))
    t = w(3, "não") - 0.05                                     # can't fly
    put(luc, t, 540, G + 40, expr="effort", **dict(armL=120, elbL=10, armR=120, elbR=10))
    for k in range(3):
        tj = t + 0.15 + k * 0.38
        luc.at(tj, 0.15, "out", jump=90, armL=160, armR=160)
        luc.at(tj + 0.17, 0.15, jump=0, armL=100, armR=100)
    luc.at(t + 1.3, 0.15, squash=0.8, expr="dizzy")
    sh(t, w(3, 11) - 0.05, "street", med(540), push(med(540)), cast=["lucas"])
    sfx((t + 0.15, "boing", 0.4), (t + 0.53, "boing", 0.4), (t + 1.3, "bodyfall", 0.5))
    t = w(3, 11) - 0.05                                       # no super strength
    put(luc, t, 420, G + 40, expr="effort", hold=H.hold_dumbbell, armR=20, elbR=10, shake=0.6, lean=-6)
    put(A["e3"], t, 860, G + 20, s=1.0, buff=1.6, expr="smug", **dict(armL=165, elbL=0, armR=165, elbR=0))
    sh(t, w(3, 14) - 0.05, "gym", (620, 1150, 1.15), (620, 1130, 1.25), cast=["lucas", "e3"])
    sfx((t + 0.1, "metal", 0.4))
    t = w(3, 14) - 0.05                                       # no elements
    put(luc, t, 380, G + 40, expr="effort", armR=95, elbR=-20)
    put(A["e1"], t, 760, G + 40, expr="smug", armL=95, elbL=-20)
    sh(t, w(3, "e") - 0.05, "street", (560, 1140, 1.3), (560, 1130, 1.4), cast=["lucas", "e1"])
    f.effect(t + 0.15, "fire", w(3, "e") - t, x=650, y=1100, s=1.1)
    f.effect(t + 0.5, "dust", 0.6, x=490, y=1110, s=0.3)
    sfx((t + 0.15, "zap", 0.3), (t + 0.5, "pop", 0.3))
    t = w(3, "e") - 0.05                                      # not even glowing eyes
    put(luc, t, 540, G, expr="effort", shake=0.4, **FISTS)
    sh(t, B1[3], "room", close(540), xclose(540), cast=["lucas"])
    sfx((t + 0.2, "rise", 0.3))
    # L4 no power at all
    t = B0[4]
    put(luc, t, 540, G + 20, expr="neutral", **SHRUG)
    sh(t, B1[4], "street", med(540), close(540), cast=["lucas"])
    ui(pow_(w(4, "poder"), B1[4], "PODER: NENHUM"))
    bang(w(4, "poder"), 0.08)
    sfx((w(4, "poder"), "sad", 0.5))
    # L5 so normal it was seen as a disability
    t = B0[5]
    put(luc, t, 540, G + 60, expr="smile")
    crowd_at(t, [(200, G + 20, 0.95), (880, G + 20, 0.95), (-80, G, 0.9), (1160, G, 0.9)],
             names=["e4", "e7", "e5", "e8"], expr="worried", lookx=0.0)
    A["e4"].at(t, 0, lookx=0.8)
    A["e7"].at(t, 0, lookx=-0.8)
    A["e7"].at(w(5, "sua"), 0.3, armL=110, elbL=40, expr="sad")
    sh(t, w(5, "sua") - 0.05, "street", (540, 1100, 0.9), (540, 1100, 0.98), cast=["lucas", "e4", "e7", "e5", "e8"])
    t2 = w(5, "sua") - 0.05
    sh(t2, B1[5], "street", (600, 1150, 1.35), (600, 1130, 1.5), cast=["lucas", "e7", "e4"])
    A["e4"].at(t2 + 0.2, 0.3, hold=s3.coin, armR=70, elbR=50, expr="sad")
    luc.at(w(5, "deficiência"), 0.2, expr="neutral")
    sfx((t2 + 0.3, "sad", 0.3), (w(5, "deficiência"), "ding", 0.3))
    # L6 my power is just late
    t = B0[6]
    put(luc, t, 540, G, expr="happy", **THINK)
    say(luc, 6)
    sh(t, w(6, "meu") - 0.05, "street", close(540), push(close(540)), cast=["lucas"])
    t2 = w(6, "meu") - 0.05
    luc.at(t2, 0, expr="proud", **FISTS)
    fly(A["e2"], t2, B1[6] + 0.3, -400, 800, 1500, 700, s=0.6)
    sh(t2, B1[6], "street", med(540), push(med(540)), cast=["lucas", "e2"])
    sfx((t2 + 0.5, "whoosh", 0.4))

    # ===================================================================== SCENE 3: trying everything
    t = B0[7]
    put(luc, t, 380, G + 30, expr="worried", **THINK)
    thk.at(t, 0, x=700, y=760, a=1.0)
    sh(t, w(7, "já") - 0.05, "room", (540, 1100, 1.0), (540, 1080, 1.1), cast=["lucas"], props=["thought"])
    ui(tag(t + 0.1, w(7, "já") - 0.05, "QUAL É O MEU PODER?"))
    t = w(7, "já") - 0.05
    put(luc, t, 540, G, expr="angry", **FISTS)
    sh(t, w(7, "treinamento") - 0.05, "room", med(540), close(540), cast=["lucas"])
    sfx((t, "whoosh", 0.3))
    t = w(7, "treinamento") - 0.05                              # training
    put(luc, t, 540, G + 40, expr="effort", hold=H.hold_dumbbell, armR=40, elbR=140, shake=0.3)
    for k in range(3):
        luc.at(t + 0.1 + k * 0.4, 0.2, elbR=40)
        luc.at(t + 0.3 + k * 0.4, 0.2, elbR=140)
    sh(t, w(7, "meditação") - 0.05, "gym", med(540), push(med(540)), cast=["lucas"])
    ui(tag(t, w(7, "meditação") - 0.05, "TREINO"))
    t = w(7, "meditação") - 0.05                               # meditation
    put(luc, t, 540, G - 60, expr="smug", legL=70, legR=-70, armL=60, elbL=60, armR=60, elbR=60)
    sh(t, w(7, "exposição") - 0.05, "room_night", med(540), push(med(540)), cast=["lucas"])
    ui(tag(t, w(7, "exposição") - 0.05, "MEDITAÇÃO"))
    sfx((t + 0.1, "ding", 0.3))
    t = w(7, "exposição") - 0.05                               # danger: angry buff dog
    put(luc, t, 380, G + 40, expr="shock", armL=120, elbL=20, armR=120, elbR=20)
    dog.at(t, 0, x=820, y=G + 40, face="angry", buff=1.0, flip=-1)
    dog.at(t + 0.3, 0.4, "out", x=640)
    luc.at(t + 0.4, 0.2, x=200, lean=-10)
    sh(t, w(7, -8) - 0.05, "street", (520, 1160, 1.2), (480, 1150, 1.3),
       cast=["lucas"], props=["dog"])
    ui(tag(t, w(7, -8) - 0.05, "PERIGO"))
    sfx((t + 0.3, "boing", 0.0), (t + 0.3, "whoosh", 0.4))
    dog.at(w(7, -8) - 0.05, 0, x=-3000)
    t = w(7, -8) - 0.05                                        # banging his head on the wall
    put(luc, t, 700, G + 20, expr="effort", turn=0.8, lookx=1)
    for k in range(3):
        tb = t + 0.15 + k * 0.42
        luc.at(tb, 0.14, "out", lean=22, x=760)
        luc.at(tb + 0.16, 0.2, lean=0, x=700, expr="dizzy")
        f.effect(tb + 0.14, "sparkle", 0.4, x=900, y=950, s=0.8, seed=20 + k)
        sfx((tb + 0.14, "wood_knock", 0.8))
        f.shake(tb + 0.14, 0.2, 14)
    sh(t, B1[7], "room", (760, 1120, 1.4), (760, 1100, 1.5), cast=["lucas"])
    # L8 only a headache
    t = B0[8]
    put(luc, t, 540, G, expr="dizzy", tilt=-8, armR=150, elbR=120)
    luc.at(t, 1.0, tilt=8)
    luc.at(t + 1.0, 1.0, tilt=-8)
    luc.at(t + 2.0, 1.0, tilt=8)
    f.effect(t + 0.1, "sparkle", B1[8] - t, x=540, y=880, s=1.0, n=7, seed=30)
    sh(t, B1[8], "room", close(540), push(close(540)), cast=["lucas"])
    sfx((w(8, "dor"), "boing", 0.4))
    # L9 maybe I'm a hero with secret powers
    t = B0[9]
    put(luc, t, 540, G, expr="proud", **FISTS)
    say(luc, 9)
    sh(t, B1[9], "room", med(540), close(540), cast=["lucas"])
    f.effect(w(9, "herói"), "rays", B1[9] - w(9, "herói"), x=540, y=1000)
    f.effect(w(9, "herói"), "sparkle", 1.0, x=540, y=900, s=1.5)
    sfx((w(9, "herói"), "rise", 0.5))
    # L10 he wasn't (crickets in the long pause before it)
    t = B0[10]
    put(luc, t, 540, G, expr="neutral")
    sh(t - 1.2, B1[10], "room", xclose(540), cast=["lucas"])
    sfx((t - 1.2, "crickets", 0.5))

    # ===================================================================== SCENE 4: the Avengers
    t = B0[11]
    sh(t, w(11, "responsável") - 0.05, "hq", (540, 600, 1.1), (540, 900, 0.8))
    f.effect(t + 0.2, "rays", w(11, "responsável") - t, x=540, y=470, s=1.2)
    sfx((t, "rise", 0.5))
    t = w(11, "responsável") - 0.05
    crowd_at(t, [(200, G + 40, 0.95), (880, G + 40, 0.95)], names=["e3", "e5"], expr="shock", looky=-1)
    f.effect(t, "burst", 0.5, x=540, y=500, s=2.0)
    sh(t, B1[11], "city_dark", (540, 1000, 0.85), (540, 1000, 0.95), cast=["e3", "e5"])
    f.effect(t + 0.2, "zap", 1.0, x=300, y=400, s=1.6, seed=9)
    f.effect(t + 1.2, "zap", 1.0, x=900, y=300, s=1.6, seed=12)
    f.effect(t, "smoke", B1[11] - t, x=540, y=1200, s=1.3)
    sfx((t + 0.2, "zap", 0.6), (t + 1.2, "boom", 0.5))
    # L12 OS VINGADORES: they land
    t = B0[12]
    for k, (n, x) in enumerate((("capitao", 150), ("ferro", 410), ("thor", 670), ("hulk", 930))):
        put(A[n], t, x, G - 1400, s=0.9, expr="proud", **(SHIELD if n == "capitao" else MALLET if n == "thor" else {}))
        A[n].at(t + 0.05 * k, 0.3, "out", y=G + 20, squash=0.8)
        A[n].at(t + 0.35 + 0.05 * k, 0.2, squash=1.0, **(FISTS if n in ("ferro", "hulk") else {}))
    sh(t, B1[12], "hq", wide(), push(wide(), 1.08), cast=H.HEROES)
    bang(t + 0.35, 0.14, 22)
    f.effect(t + 0.35, "dust", 0.8, x=540, y=G, s=2.0)
    f.effect(t + 0.4, "rays", B1[12] - t, x=540, y=1000)
    ui(pow_(w(12, "vingadores"), B1[12], "OS VINGADORES!"))
    sfx((t + 0.3, "boom", 0.9), (t + 0.4, "sparkle", 0.4))
    # L13 well... a version of them: one quick card each
    t = B0[13]
    dur = (B1[13] - t) / 4
    cards = (("capitao", "CAPITÃO BRASIL", 0x2FA84F, dict(SHIELD, expr="proud")),
             ("ferro", "HOMEM DE FERRO VELHO", 0xB0602E, dict(expr="happy", armR=150, elbR=30)),
             ("thor", "THOR DE FEIRA", 0xD63A3A, dict(MALLET_UP, expr="proud")),
             ("hulk", "HULK DE ACADEMIA", 0x7BC043, dict(FLEX, expr="angry")))
    for k, (n, label, colr, pose) in enumerate(cards):
        tk = t + k * dur
        put(A[n], tk, 540, G, **pose)
        sh(tk, tk + dur, "hq", close(540), push(close(540)), cast=[n])
        ui(card(tk, tk + dur, label, colr))
        sfx((tk, "pop", 0.5))
    f.effect(t + 2 * dur, "zap", dur, x=640, y=780, s=0.8, seed=3)
    # L14 together they protected the city... nobody knew how
    t = B0[14]
    crowd_at(t, [(-200, G + 120, 0.9), (1280, G + 120, 0.9), (60, G + 160, 0.95), (1020, G + 160, 0.95)],
             names=["e1", "e4", "e6", "e8"], expr="joy")
    for k, (n, x) in enumerate((("capitao", 180), ("ferro", 420), ("thor", 660), ("hulk", 900))):
        put(A[n], t, x, G + 20, s=0.9, expr="proud",
            **(SHIELD if n == "capitao" else MALLET_UP if n == "thor" else FISTS))
    for n in ("e1", "e4", "e6", "e8"):
        cheer(A[n], t, w(14, "embora"))
    sh(t, w(14, "embora") - 0.05, "city", wide(540, 0.85), wide(540, 0.95), cast=H.HEROES + ["e1", "e4", "e6", "e8"])
    f.effect(t + 0.2, "sparkle", 1.2, x=540, y=800, s=1.8)
    sfx((t + 0.2, "sparkle", 0.5), (t + 0.3, "laugh_crowd", 0.0))
    t2 = w(14, "embora") - 0.05                               # ...how? chaos
    put(cap, t2, 200, G + 20, s=0.9, expr="dizzy", hold=None)
    shp.at(t2, 0, x=200, y=G - 600, s=0.8)
    shp.at(t2 + 0.1, 0.35, y=G - 470)
    shp.at(t2 + 0.5, 0.3, y=G + 30)
    put(fer, t2, 450, G + 20, s=0.9, expr="worried")
    put(tho, t2, 700, G + 20, s=0.9, expr="happy", **MALLET_UP)
    tho.at(t2 + 0.6, 0.3, hold=H.hold_mallet_down, armR=40, elbR=40, expr="dizzy", tilt=12)
    put(hul, t2, 940, G + 20, s=0.9, expr="proud", **FLEX)
    for n in ("e1", "e4", "e6", "e8"):
        A[n].at(t2, 0, expr="worried", jump=0, armL=8, armR=8)
    sh(t2, B1[14], "city", wide(560, 0.9), wide(560, 1.0), cast=H.HEROES + ["e1", "e4", "e6", "e8"], props=["shield"])
    f.effect(t2 + 0.1, "smoke", B1[14] - t2, x=450, y=1000, s=0.35)
    sfx((t2 + 0.45, "metal", 0.6), (t2 + 0.9, "wood_knock", 0.7), (t2 + 1.5, "boing", 0.4))
    shp.at(B1[14], 0, x=-3000)

    # ===================================================================== SCENE 5: Lucas's dream
    t = B0[15]
    pst.at(t, 0, x=780, y=760, s=0.9)
    put(luc, t, 360, G + 40, expr="love", lookx=1, looky=-0.6, turn=0.4)
    sh(t, w(15, "desde") - 0.05, "room", (560, 1050, 1.0), (560, 1050, 1.1), cast=["lucas"], props=["poster"])
    f.effect(t + 0.3, "hearts", 1.5, x=420, y=820, s=1.0)
    sfx((t + 0.3, "sparkle", 0.3))
    t = w(15, "desde") - 0.05                                 # kid Lucas playing hero
    put(luc, t, 540, G + 30, s=0.7, expr="joy", **dict(SHIELD, armL=150, elbL=20))
    for k in range(4):
        luc.at(t + 0.1 + 0.5 * k, 0.2, "out", jump=40)
        luc.at(t + 0.35 + 0.5 * k, 0.15, jump=0)
    sh(t, B1[15], "room", (540, 1200, 1.25), (540, 1200, 1.35), cast=["lucas"], props=["poster"])
    ui(tag(t, B1[15], "LUCAS, 7 ANOS"))
    sfx((t + 0.1, "boing", 0.3))
    t = B0[16]
    put(luc, t, 540, G + 20, expr="proud", **THINK)
    sh(t, B1[16], "room", med(540), close(540), cast=["lucas"], props=["poster"])
    f.effect(w(16, "provar"), "sparkle", 0.8, x=540, y=900, s=1.2)
    t = B0[17]
    put(luc, t, 540, G, expr="moved", **PLEAD)
    say(luc, 17)
    sh(t, B1[17], "room", close(540), xclose(540), cast=["lucas"])
    t = B0[18]
    put(luc, t, 360, G + 40, expr="happy", lookx=1, looky=-0.6)
    pst.at(t, 0, x=780, y=760, s=0.9, z=-900)
    tf = w(18, "infelizmente")
    pst.at(tf, 0.35, "back", y=G - 160, z=0)
    luc.at(tf + 0.35, 0.15, expr="shock", looky=0.3)
    sh(t, B1[18], "room", (560, 1080, 1.0), (560, 1100, 1.08), cast=["lucas"], props=["poster"])
    sfx((tf, "fall", 0.5), (tf + 0.35, "thud", 0.8))
    pst.at(B1[18], 0, x=-3000)

    # ===================================================================== SCENE 6: the recruitment test
    t = B0[19]
    put(luc, t, -250, G + 80, expr="proud")
    luc.walk(t, w(19, "teste"), 330)
    sh(t, w(19, "teste") - 0.05, "hq", wide(380, 0.95), wide(420, 1.0), cast=["lucas"])
    ui(tag(t + 0.3, w(19, "teste"), "QG DOS VINGADORES"))
    t = w(19, "teste") - 0.05
    for k, (n, x) in enumerate((("capitao", 210), ("ferro", 430), ("thor", 650), ("hulk", 870))):
        put(A[n], t, x, G - 40, s=0.85, expr="neutral", **({"hold": H.hold_paper, "armR": 60, "elbR": 60}
                                                          if n == "ferro" else {}))
    sh(t, B1[19], "hq", (540, 1100, 1.0), (540, 1100, 1.06), cast=H.HEROES, props=["table"])
    ui(tag(t, B1[19], "TESTE DE RECRUTAMENTO"))
    sfx((t, "ui_confirm", 0.4))
    t = B0[20]
    put(cap, t, 540, G, expr="proud", **dict(SHIELD, armL=95, elbL=0))
    say(cap, 20)
    sh(t, B1[20], "hq", close(540), push(close(540)), cast=["capitao"])
    t = B0[21]
    put(luc, t, 540, G, expr="worried", **FISTS)
    say(luc, 21)
    sh(t, B1[21], "hq", med(540), close(540), cast=["lucas"])
    t = B0[22]                                                    # concentrate...
    put(luc, t, 540, G, expr="effort", **FISTS)
    luc.at(t, B1[22] - t, squash=1.06, shake=0.5)
    sh(t, w(22, "concentrou") - 0.05, "hq", close(540), xclose(540), cast=["lucas"], e="lin")
    t2 = w(22, "concentrou") - 0.05
    for k, (n, x) in enumerate((("capitao", 210), ("ferro", 430), ("thor", 650), ("hulk", 870))):
        put(A[n], t2, x, G - 40, s=0.85, expr="shock", lean=(6 if x < 540 else -6))
    sh(t2, B1[22], "hq", (540, 1100, 1.0), (540, 1060, 1.15), cast=H.HEROES, props=["table"])
    f.effect(t, "rays", B1[22] - t, x=540, y=1000)
    sfx((t + 0.2, "rise", 0.5), (t2 + 1.0, "rise", 0.6))
    t = B0[23]
    put(luc, t, 540, G, expr="neutral", **FISTS)
    luc.at(w(23, "abriu"), 0.2, expr="smile")
    sh(t, B1[23], "hq", xclose(540), push(xclose(540)), cast=["lucas"])
    t = B0[24]                                                    # nothing happened
    put(luc, t - 1.5, 540, G, expr="smile", **FISTS)
    tmb.at(t - 1.5, 0, x=-600, rot=0)
    tmb.at(t - 1.5, B1[24] - t + 1.5, "lin", x=1700, rot=720)
    sh(t - 1.5, B1[24], "hq", wide(540, 1.0), cast=["lucas"], props=["tumble"])
    sfx((t - 1.5, "crickets", 0.5))
    t = B0[25]                                                    # Ferro's diagnosis
    put(fer, t, 540, G, expr="neutral", armR=110, elbR=40)
    say(fer, 25)
    sh(t, w(25, "o") - 0.05, "hq", close(540), push(close(540)), cast=["ferro"])
    t2 = w(25, "o") - 0.05
    put(luc, t2, 700, G, expr="worried")
    put(fer, t2, 260, G, expr="neutral", armR=95, elbR=0)
    sh(t2, B1[25], "hq", (480, 1150, 1.15), (480, 1150, 1.2), cast=["lucas", "ferro"])
    f.effect(t2 + 0.1, "beam", B1[25] - t2, x=390, y=1060, x2=700, y2=1050, s=0.6, color=0xFF5A4A)
    sfx((t, "beep", 0.5), (t2 + 0.1, "zap", 0.3), (we(25), "ui_error", 0.6))
    t = B0[26]                                                    # Thor zaps him
    put(tho, t, 300, G, expr="happy", **MALLET_UP)
    put(luc, t, 760, G, expr="smile")
    say(tho, 26)
    sh(t, w(26, "imune") - 0.05, "hq", close(300), push(close(300)), cast=["thor"])
    t2 = w(26, "imune") - 0.05
    sh(t2, B1[26], "hq", (530, 1150, 1.05), cast=["thor", "lucas"])
    f.effect(t2 + 0.2, "beam", 0.8, x=330, y=740, x2=760, y2=1000, s=0.6)
    f.effect(t2 + 0.3, "zap", 0.8, x=760, y=1000, s=1.0, seed=7)
    luc.at(t2 + 0.3, 0.1, expr="shock", shake=1.0)
    luc.at(t2 + 1.2, 0.2, shake=0, expr="neutral")
    sfx((t2 + 0.2, "zap", 0.7))
    t = B0[27]
    put(hul, t, 540, G, expr="angry", **dict(DUMB, armL=95, elbL=-100))
    say(hul, 27)
    sh(t, B1[27], "gym", (540, G - 470, 2.0), (540, G - 470, 2.15), cast=["hulk"])
    bang(w(27, "treinar"), 0.08)
    sfx((w(27, "treinar"), "metal_heavy", 0.4))

    # ===================================================================== SCENE 7: rejected
    t = B0[28]
    for k, (n, x) in enumerate((("capitao", 330), ("ferro", 480), ("thor", 630), ("hulk", 790))):
        put(A[n], t, x, G - 40, s=0.85, expr="neutral", lookx=(1 if x < 560 else -1), lean=(8 if x < 560 else -8))
    tho.at(t, 0, hold=H.hold_paper_flip, armR=60, elbR=60)
    sh(t, w(28, "lucas") - 0.05, "hq", (560, 1100, 1.1), (560, 1080, 1.2), cast=H.HEROES, props=["table"])
    ui(tag(t, w(28, "lucas"), "AVALIAÇÃO RIGOROSA"))
    t2 = w(28, "lucas") - 0.05
    put(luc, t2, 540, G, expr="worried")
    sh(t2, B1[28], "hq", close(540), push(close(540)), cast=["lucas"])
    t = B0[29]
    put(luc, t, 540, G, expr="shock")
    sh(t - 0.4, B1[29], "hq", med(540), cast=["lucas"])
    ui(stamp_ui(w(29), B1[31], "REPROVADO"))
    bang(w(29) + 0.08, 0.12, 16)
    sfx((w(29) + 0.08, "punch", 0.9))
    t = B0[30]
    put(luc, t, 540, G, expr="sad")
    sh(t, B1[31], "hq", med(540), push(med(540)), cast=["lucas"])
    ui(checklist([("EXPERIÊNCIA", True, w(30, "experiência")), ("CORAGEM", True, w(30, "coragem")),
                  ("POTENCIAL", True, w(30, "potencial")), ("PODER", False, w(31, "poder"))], B1[31]))
    sfx((w(30, "experiência"), "ui_confirm", 0.4), (w(30, "coragem"), "ui_confirm", 0.4),
        (w(30, "potencial"), "ui_confirm", 0.4), (w(31, "poder"), "ui_error", 0.6))
    luc.at(w(31, "poder"), 0.2, expr="teary")
    t = B0[32]
    put(luc, t, 540, G, expr="teary", **PLEAD)
    say(luc, 32)
    sh(t, B1[32], "hq", close(540), xclose(540), cast=["lucas"])
    t = B0[33]
    put(cap, t, 420, G, expr="sad", **dict(SHIELD, armL=95, elbL=20))
    put(luc, t, 760, G, expr="teary")
    say(cap, 33)
    sh(t, w(33, "precisamos") - 0.05, "hq", close(420), cast=["capitao"])
    t2 = w(33, "precisamos") - 0.05
    cap.at(t2, 0.3, expr="proud", armL=95, elbL=-10)
    sh(t2, B1[33], "hq", (560, 1150, 1.15), cast=["capitao", "lucas"])
    t = B0[34]                                                     # walking home in the rain
    put(luc, t, 900, G + 40, expr="cry", flip=-1)
    luc.walk(t, w(34, "por"), 300)
    sh(t, w(34, "por") - 0.05, "street_dusk", (600, 1100, 1.0), (560, 1100, 1.1), cast=["lucas"])
    f.effect(t, "rain", w(34, "por") - t)
    sfx((t, "sad", 0.4))
    t2 = w(34, "por") - 0.05                                       # ...by people with poor judgement
    for k, (n, x) in enumerate((("capitao", 210), ("ferro", 430), ("thor", 650), ("hulk", 870))):
        put(A[n], t2, x, G - 40, s=0.85, expr="dizzy")
    tho.at(t2, 0, hold=H.hold_paper_flip, armR=60, elbR=60)
    hul.at(t2, 0, hold=H.hold_paper, armR=95, elbR=150, expr="happy")
    cap.at(t2, 0, **THINK)
    sh(t2, B1[34], "hq", (540, 1100, 1.0), (540, 1060, 1.15), cast=H.HEROES, props=["table"])
    f.effect(t2 + 0.3, "smoke", B1[34] - t2, x=430, y=1000, s=0.3)
    sfx((w(34, "claramente"), "boing", 0.4))

    # ===================================================================== SCENE 8: a mysterious threat
    t = B0[35]
    put(luc, t, 540, G + 40, expr="cry", hold=s3.phone_hand(1), armR=40, elbR=100)
    sh(t, w(35, "uma") - 0.05, "room_night", med(540), push(med(540)), cast=["lucas"])
    t2 = w(35, "uma") - 0.05
    sh(t2, w(35, "mudar") - 0.05, "city_dark", (540, 900, 0.7), (540, 950, 0.85))
    f.effect(t2 + 0.3, "zap", 0.8, x=200, y=300, s=1.8, seed=4)
    f.effect(t2 + 1.6, "zap", 0.8, x=900, y=200, s=1.8, seed=8)
    sfx((t2 + 0.3, "zap", 0.5), (t2 + 1.6, "boom", 0.4))
    t3 = w(35, "mudar") - 0.05
    put(des, t3, 540, G, s=1.0, glare=0.0, expr="angry")
    sh(t3, B1[35], "lair", (540, 1000, 0.75), (540, 1050, 0.9), cast=["destino"])
    t = B0[36]
    put(des, t, 540, G, glare=0.0)
    sh(t, B1[36], "lair", med(540, 1.12), push(med(540, 1.12)), cast=["destino"])
    ui(dark_ui(t, B1[36], 120))
    t = B0[37]
    put(des, t, 540, G, glare=0.0, expr="angry")
    des.at(w(37, "limites"), 0.6, glare=1.0)
    sh(t, B1[37], "lair", close(540, 1.12), xclose(540, 1.12), cast=["destino"], e="lin")
    ui(dark_ui(t, w(37, "limites"), 110))
    sfx((w(37, "limites"), "rise", 0.6))
    t = B0[38]
    put(des, t - 1.0, 540, G, expr="angry", **dict(armL=60, elbL=-40, armR=60, elbR=-40))
    sh(t - 1.0, B1[38], "lair", med(540, 1.12), close(540, 1.12), cast=["destino"])
    f.effect(w(38, "doutor"), "zap", 1.0, x=540, y=600, s=2.0, seed=5, color=0xB8FFB0)
    ui(name(w(38, "doutor"), B1[38], "DOUTOR DESTINO"))
    bang(w(38, "doutor"), 0.12, 20)
    sfx((t - 1.0, "rise", 0.3), (w(38, "doutor"), "boom", 0.9))

    # ===================================================================== SCENE 9: Destino speaks
    t = B0[39]
    put(des, t, 540, G, expr="angry", armR=60, elbR=-40)
    say(des, 39)
    sh(t, w(39, "desperdiçam") - 0.05, "lair", med(540, 1.12), close(540, 1.12), cast=["destino"], e="lin")
    t2 = w(39, "desperdiçam") - 0.05                                # powers wasted on silly things
    put(A["e1"], t2, 300, G + 20, expr="happy", armR=95, elbR=-40, hold=s3.phone_hand(1))
    put(A["e6"], t2, 780, G + 20, expr="joy", **ARMS_UP)
    A["e6"].at(t2 + 0.3, 1.5, y=G - 200)
    sh(t2, B1[39], "city", (540, 1100, 1.1), (540, 1080, 1.2), cast=["e1", "e6"])
    f.effect(t2 + 0.1, "zap", B1[39] - t2, x=300 + 60, y=1050, s=0.6, seed=2)
    ui(dark_ui(t2, B1[39], 60))
    t = B0[40]
    put(des, t, 540, G, expr="angry", armL=95, elbL=-20)
    say(des, 40)
    sh(t, w(40, 5) - 0.05, "lair", close(540, 1.12), push(close(540, 1.12)),
       cast=["destino"])
    t2 = w(40, 5) - 0.05
    for k, (n, x) in enumerate((("capitao", 180), ("ferro", 420), ("thor", 660), ("hulk", 900))):
        put(A[n], t2, x, G + 20, s=0.9, expr="smug", **(SHIELD if n == "capitao" else MALLET if n == "thor" else FLEX))
    sh(t2, B1[40], "hq", wide(540, 0.9), wide(540, 0.98), cast=H.HEROES)
    ui(dark_ui(t2, B1[40], 70))
    t = B0[41]
    put(des, t, 540, G, expr="angry", glare=1.0)
    say(des, 41)
    sh(t, B1[41], "lair", xclose(540, 1.12), push(xclose(540, 1.12), 1.08), cast=["destino"], e="lin")
    t = B0[42]
    put(des, t, 340, G, expr="angry", **ARMS_UP)
    mach.at(t, 0, on=0.25)
    say(des, 42)
    sh(t, B1[42], "lair", (560, 1000, 0.8), (560, 1000, 0.9), cast=["destino"], props=["machine"])
    f.effect(w(42, "energia"), "zap", 1.2, x=820, y=500, s=1.6, seed=6, color=0xB8FFB0)
    bang(w(42, "mim"), 0.1, 14)
    sfx((w(42, "energia"), "zap", 0.6), (w(42, "mim"), "boom", 0.6))
    t = B0[43]                                                       # the machine
    put(des, t, 280, G, expr="smug", armR=95, elbR=-10, lookx=1)
    mach.at(t, 0, on=0.35)
    sh(t, w(43, "capaz") - 0.05, "lair", (820, 1350, 1.4), (820, 650, 1.0), cast=["destino"], props=["machine"],
       e="lin")
    t2 = w(43, "capaz") - 0.05
    sh(t2, B1[43], "lair", (560, 1000, 0.78), (560, 1000, 0.86), cast=["destino"], props=["machine"])
    f.effect(w(43, "absorver"), "drain", 1.6, x=100, y=900, x2=820, y2=700, s=1.2)
    ui(tag(t2, B1[43], "ABSORVE PODERES"))
    sfx((t, "rise", 0.4), (w(43, "absorver"), "zap", 0.4))
    t = B0[44]
    put(des, t, 560, G, expr="smug", armR=60, elbR=60, lookx=1)
    sh(t, B1[44], "lair", (700, 1100, 1.05), (720, 1100, 1.15), cast=["destino"], props=["machine"])
    mach.at(t + 0.5, 1.5, on=0.6)
    sfx((t + 0.3, "rise", 0.5))

    # ===================================================================== SCENE 10: heroes ready
    t = B0[45]
    put(cap, t, 540, G, expr="angry", hold=H.hold_shield, armR=160, elbR=0)
    say(cap, 45)
    sh(t, w(45, "salvar") - 0.05, "city_dark", close(540), push(close(540)), cast=["capitao"])
    t2 = w(45, "salvar") - 0.05
    for k, (n, x) in enumerate((("capitao", 540), ("ferro", 280), ("thor", 800), ("hulk", 1060))):
        put(A[n], t2, x, G + (40 if n == "capitao" else 0), s=0.9, expr="angry",
            **(dict(hold=H.hold_shield, armR=160, elbR=0) if n == "capitao" else MALLET if n == "thor" else FISTS))
    sh(t2, B1[45], "city_dark", wide(600, 0.85), wide(600, 0.95), cast=H.HEROES)
    f.effect(t2, "rays", B1[45] - t2, x=540, y=900)
    sfx((t2, "whoosh", 0.5))
    t = B0[46]
    put(fer, t, 540, G, expr="smug", armR=150, elbR=30)
    say(fer, 46)
    fer.at(w(46, "12%"), 0, power=0.4)
    fer.at(w(46, "mas"), 0.3, expr="happy", armR=100, elbR=-90)
    sh(t, B1[46], "city_dark", close(540), push(close(540)), cast=["ferro"])
    ui(battery_ui(w(46, "12%"), w(46, "mas"), 12))
    sfx((w(46, "12%"), "beep", 0.7))
    t = B0[47]
    put(tho, t, 540, G, expr="angry", **MALLET_UP)
    say(tho, 47)
    sh(t, B1[47], "city_dark", med(540), close(540), cast=["thor"])
    f.effect(w(47, "testemunhem"), "beam", 0.6, x=600, y=-400, x2=640, y2=780, s=1.0)
    f.effect(w(47, "testemunhem") + 0.1, "zap", 1.0, x=640, y=780, s=1.4, seed=3)
    bang(w(47, "testemunhem") + 0.1, 0.1, 16)
    sfx((w(47, "testemunhem"), "zap", 0.8), (w(47, "força"), "boom", 0.5))
    t = B0[48]
    put(hul, t, 540, G, expr="angry", **FLEX)
    say(hul, 48)
    for k in range(3):
        hul.at(t + 0.3 + k * 0.6, 0.25, squash=0.82, legL=30, legR=-30)
        hul.at(t + 0.55 + k * 0.6, 0.25, squash=1.0, legL=3, legR=3)
    sh(t, B1[48], "gym", med(540, 1.05), close(540, 1.05), cast=["hulk"])
    bang(w(48, "perna"), 0.12, 18)
    sfx((w(48, "perna"), "metal_heavy", 0.6))
    t = B0[49]
    for k, (n, x) in enumerate((("capitao", 540), ("ferro", 280), ("thor", 800), ("hulk", 1060))):
        put(A[n], t, x, G + (40 if n == "capitao" else 0), s=0.9, expr="proud",
            **(SHIELD if n == "capitao" else MALLET_UP if n == "thor" else FISTS))
    sh(t, B1[49], "city_dark", (620, 1300, 1.2), (620, 1100, 0.85), cast=H.HEROES, e="lin")
    f.effect(t, "rays", B1[49] - t, x=620, y=900)
    f.effect(t + 0.5, "dust", 1.5, x=620, y=G, s=2.0)
    t = B0[50]
    for k, (n, x) in enumerate((("capitao", 540), ("ferro", 280), ("thor", 800), ("hulk", 1060))):
        put(A[n], t, x, G + (40 if n == "capitao" else 0), s=0.9, expr="smile",
            **(SHIELD if n == "capitao" else MALLET if n == "thor" else {}))
    fer.at(t + 0.4, 0.2, power=0.1, expr="worried")
    sh(t, B1[50], "city_dark", wide(600, 0.95), cast=H.HEROES)
    f.effect(t + 0.4, "smoke", B1[50] - t, x=280, y=900, s=0.35)
    sfx((t + 0.4, "powerdown", 0.3))

    # ===================================================================== SCENE 11: the machine strikes
    t = B0[51]
    put(des, t, 420, G, expr="angry", armR=95, elbR=0, lookx=1)
    mach.at(t, 0, on=0.6)
    mach.at(w(51, "ativada"), 0.4, on=1.0)
    sh(t, w(51, "uma") - 0.05, "lair", (640, 1050, 0.85), (680, 1000, 0.95), cast=["destino"], props=["machine"])
    f.effect(w(51, "ativada"), "flash", 0.8)
    bang(w(51, "ativada"), 0.12, 20)
    sfx((w(51, "ativada"), "boom", 0.9), (w(51, "ativada") + 0.2, "zap", 0.6))
    t2 = w(51, "uma") - 0.05
    crowd_at(t2, [(100, G + 60, 0.9), (360, G + 110, 0.95), (720, G + 110, 0.95), (980, G + 60, 0.9)],
             names=["e1", "e3", "e5", "e7"], expr="shock")
    sh(t2, B1[51], "city_dark", (540, 1000, 0.75), (540, 1000, 0.85), cast=["e1", "e3", "e5", "e7"])
    f.effect(t2, "wave", B1[51] - t2, x=540, y=300, s=1.0)
    f.shake(t2 + 0.3, 1.5, 14)
    sfx((t2, "whoosh", 0.8))
    t = B0[52]                                                       # powers fading: the flyer falls
    crowd_at(t, [(100, G + 60, 0.9), (360, G + 110, 0.95), (720, G + 110, 0.95), (980, G + 60, 0.9)],
             names=["e1", "e3", "e5", "e7"], expr="shock")
    fly(A["e2"], t, t + 0.9, -200, 600, 500, 700, s=0.75)
    A["e2"].at(t + 0.9, 0.5, "ease", y=G + 40, expr="dizzy", lean=-60)
    sh(t, B1[52], "city_dark", (540, 1050, 0.8), (540, 1050, 0.9), cast=["e1", "e3", "e5", "e7", "e2"])
    f.effect(t, "drain", B1[52] - t, x=540, y=1150, x2=540, y2=-300, s=1.6)
    sfx((t + 0.9, "fiiiu_down", 0.6), (t + 1.4, "bodyfall", 0.7))
    t = B0[53]                                                       # Capitão: shield too heavy
    put(cap, t, 540, G, expr="effort", **SHIELD)
    cap.at(t + 0.6, 0.5, hold=None, armR=10, elbR=0, lean=8, power=0.0)
    shp.at(t, 0, x=-3000)
    shp.at(t + 0.6, 0, x=600, y=G - 260, s=0.9)
    shp.at(t + 0.65, 0.35, "back", y=G + 40)
    sh(t, B1[53], "city_dark", med(540), push(med(540)), cast=["capitao"], props=["shield"])
    f.effect(t, "drain", 1.2, x=540, y=1150, x2=540, y2=-300, s=1.0)
    sfx((t + 0.2, "powerdown", 0.4), (t + 1.0, "metal_heavy", 0.7))
    shp.at(B1[53], 0, x=-3000)
    t = B0[54]                                                       # Ferro's armor shuts down
    put(fer, t, 540, G, expr="worried", power=1.0)
    fer.at(t + 0.5, 0.8, power=0.0, squash=0.9, lean=-6, expr="shock")
    sh(t, B1[54], "city_dark", close(540), push(close(540)), cast=["ferro"])
    f.effect(t, "drain", 1.2, x=540, y=1100, x2=540, y2=-300, s=1.0)
    f.effect(t + 1.0, "smoke", B1[54] - t - 1.0, x=540, y=900, s=0.4)
    sfx((t + 0.4, "powerdown", 0.7))
    t = B0[55]                                                       # Thor: lightning hits himself
    put(tho, t, 540, G, expr="angry", **MALLET_UP)
    sh(t, B1[55], "city_dark", med(540), push(med(540)), cast=["thor"])
    f.effect(w(55, "controle"), "beam", 0.5, x=420, y=-500, x2=540, y2=880, s=1.0)
    f.effect(w(55, "controle") + 0.1, "zap", 1.0, x=540, y=880, s=1.5, seed=13)
    tho.at(w(55, "controle") + 0.1, 0.1, expr="shock", shake=1.0)
    tho.at(w(55, "controle") + 1.0, 0.2, expr="dizzy", shake=0, hold=H.hold_mallet_down, armR=30, elbR=30, power=0.0)
    bang(w(55, "controle") + 0.1, 0.1, 18)
    sfx((w(55, "controle"), "zap", 0.9))
    t = B0[56]                                                       # Hulk deflates
    put(hul, t, 540, G, expr="proud", **dict(DUMB, armL=95, elbL=-100))
    hul.at(t + 0.6, 1.4, buff=-0.4, expr="shock", power=0.0)
    hul.at(t + 1.6, 0.3, hold=None, armR=8, elbR=10)
    sh(t, B1[56], "city_dark", med(540), push(med(540)), cast=["hulk"])
    f.effect(t + 0.4, "drain", 1.6, x=540, y=1150, x2=540, y2=-300, s=1.2)
    sfx((t + 0.6, "deflate", 0.8), (t + 1.7, "metal_heavy", 0.5))
    DEF["hulk"] = dict(buff=-0.4)
    t = B0[57]
    put(cap, t, 540, G, expr="shock", power=0.0, **SHRUG)
    say(cap, 57)
    sh(t, B1[57], "city_dark", close(540), xclose(540), cast=["capitao"])
    t = B0[58]
    put(fer, t, 540, G, expr="cry", power=0.0, squash=0.95)
    say(fer, 58)
    sh(t, B1[58], "city_dark", close(540), push(close(540)), cast=["ferro"])
    f.effect(t, "smoke", B1[58] - t, x=540, y=880, s=0.4)
    t = B0[59]
    put(tho, t, 540, G, expr="cry", power=0.0, hold=H.hold_mallet, armR=120, elbR=20)
    for k in range(4):
        tho.at(t + 0.2 + 0.4 * k, 0.2, armR=150 if k % 2 == 0 else 110)
    say(tho, 59)
    sh(t, B1[59], "city_dark", close(540), push(close(540)), cast=["thor"])
    t = B0[60]
    put(hul, t, 540, G, expr="cry", power=0.0)
    say(hul, 60)
    sh(t, B1[60], "city_dark", close(540), xclose(540), cast=["hulk"])
    sfx((t + 0.2, "sad", 0.5))

    # ===================================================================== SCENE 12: Lucas is fine
    t = B0[61]
    for k, (n, x) in enumerate((("capitao", 100), ("ferro", 330), ("thor", 800), ("hulk", 1020))):
        put(A[n], t, x, G + 60, s=0.9, expr="cry", power=0.0, squash=0.9, lean=(-10 if x < 540 else 10))
    put(luc, t, -250, G - 20, s=0.85, expr="smile", hold=s3.phone_hand(1), armR=40, elbR=100)
    luc.walk(t, B1[61] + 0.5, 560)
    sh(t, B1[61], "city_dark", wide(560, 0.85), wide(560, 0.92), cast=H.HEROES + ["lucas"])
    t = B0[62]
    put(luc, t, 540, G, expr="happy", armR=150, elbR=30)
    for k in range(3):
        luc.at(t + 0.2 + 0.35 * k, 0.17, armR=120, elbR=50)
        luc.at(t + 0.37 + 0.35 * k, 0.17, armR=150, elbR=30)
    sh(t, B1[62], "city_dark", med(540), close(540), cast=["lucas"])
    f.effect(t, "sparkle", 1.0, x=540, y=900, s=1.0)
    sfx((t + 0.2, "ding", 0.4))
    t = B0[63]
    put(luc, t, 540, G, expr="neutral", looky=0.6)
    sh(t, B1[63], "city_dark", med(540), push(med(540)), cast=["lucas"])
    f.effect(t, "wave", 1.2, x=540, y=1000, s=0.4)
    f.effect(t + 0.6, "drain", B1[63] - t - 0.6, x=540, y=1150, x2=540, y2=-300, s=1.0, n=1)
    ui(tag(w(63, "absolutamente"), B1[63], "PODER RETIRADO: 0"))
    sfx((t, "zap", 0.3), (w(63, "nada"), "pop", 0.4))
    t = B0[64]
    put(luc, t, 540, G, expr="neutral", **SHRUG)
    sh(t, B1[64], "city_dark", close(540), push(close(540)), cast=["lucas"])
    sfx((we(64) + 0.1, "crickets", 0.4))
    t = B0[65]
    put(luc, t, 540, G, expr="shock", armR=150, elbR=-20)
    say(luc, 65)
    sh(t, B1[65], "city_dark", xclose(540), cast=["lucas"])
    sfx((t + 0.1, "ding", 0.5))
    t = B0[66]
    put(luc, t, 760, G + 40, expr="worried", lookx=-1, turn=-0.4, **THINK)
    for k, (n, x) in enumerate((("capitao", 60), ("ferro", 280), ("hulk", 500))):
        put(A[n], t, x, G + 20, s=0.85, expr="cry", power=0.0, squash=0.9)
    say(luc, 66)
    sh(t, B1[66], "city_dark", (440, 1150, 0.95), (520, 1150, 1.0), cast=["lucas", "capitao", "ferro", "hulk"])
    t = B0[67]
    put(luc, t, 540, G, expr="joy", **ARMS_UP)
    say(luc, 67)
    luc.at(w(67, "único"), 0.2, "out", jump=60)
    luc.at(w(67, "único") + 0.25, 0.2, jump=0)
    sh(t, B1[67], "city_dark", med(540), close(540), cast=["lucas"])
    f.effect(w(67, "único"), "rays", B1[67] - w(67, "único"), x=540, y=1000)
    f.effect(w(67, "único"), "sparkle", 1.0, x=540, y=900, s=1.6)
    sfx((w(67, "único"), "sparkle", 0.6))
    t = B0[68]
    put(luc, t, 540, G, expr="proud", **FISTS)
    sh(t, B1[68], "city_dark", (540, 1300, 1.3), (540, 1080, 0.95), cast=["lucas"], e="lin")
    f.effect(t, "rays", B1[68] - t, x=540, y=900)
    ui(pow_(w(68, "inútil"), B1[68], "INÚTIL = VANTAGEM"))
    sfx((w(68, "inútil"), "pop", 0.5))

    # ===================================================================== SCENE 13: Lucas goes
    t = B0[69]
    put(hul, t, 260, G + 60, s=0.9, expr="effort", power=0.0, lean=-25, squash=0.85, armL=120, armR=120)
    put(fer, t, 520, G + 20, s=0.9, expr="worried", power=0.1, hold=s3.phone_hand(1), armR=60, elbR=90)
    put(tho, t, 780, G + 20, s=0.9, expr="angry", power=0.0, hold=H.hold_mallet, armR=150, elbR=0, shake=0.6)
    sh(t, w(69, "lucas") - 0.05, "city_dark", wide(520, 0.95), wide(520, 1.02), cast=["hulk", "ferro", "thor"])
    sfx((t + 0.3, "beep", 0.3))
    t2 = w(69, "lucas") - 0.05
    put(luc, t2, 540, G, expr="angry", lookx=0.6, **FISTS)
    sh(t2, B1[69], "city_dark", close(540), push(close(540)), cast=["lucas"])
    t = B0[70]
    put(luc, t, 380, G, expr="angry", **POINT)
    sh(t, w(70, "e") - 0.05, "city_dark", med(480), push(med(480)), cast=["lucas"])
    t2 = w(70, "e") - 0.05
    mach.at(t2, 0, on=1.0)
    put(des, t2, 280, G)                                            # off screen side for the machine shot
    sh(t2, B1[70], "lair", (820, 1000, 0.9), (820, 950, 1.0), props=["machine"])
    sfx((t2, "zap", 0.3))
    t = B0[71]
    put(cap, t, 540, G + 40, expr="shock", power=0.0, squash=0.9, lean=-8, armR=100, elbR=0)
    say(cap, 71)
    sh(t, B1[71], "city_dark", close(540), push(close(540)), cast=["capitao"])
    t = B0[72]
    put(luc, t, 540, G, expr="smug", turn=0.4)
    say(luc, 72)
    sh(t, w(72, "dependendo") - 0.05, "city_dark", close(540), cast=["lucas"])
    t2 = w(72, "dependendo") - 0.05
    for k, (n, x) in enumerate((("capitao", 180), ("ferro", 420), ("thor", 660), ("hulk", 900))):
        put(A[n], t2, x, G + 20, s=0.9, expr="worried", power=0.0, squash=0.95)
    sh(t2, B1[72], "city_dark", wide(540, 0.9), cast=H.HEROES)
    sfx((we(72), "crickets", 0.3))
    t = B0[73]                                                       # the walk
    put(hul, t, 540, G, expr="sad", power=0.0)
    sh(t, w(73, "armadura") - 0.15, "city_dark", med(540), cast=["hulk"])
    t2 = w(73, "armadura") - 0.15
    put(fer, t2, 540, G, expr="sad", power=0.0)
    sh(t2, w(73, "nenhuma") - 0.15, "city_dark", med(540), cast=["ferro"])
    f.effect(t2, "smoke", w(73, "nenhuma") - t2, x=540, y=880, s=0.35)
    t3 = w(73, "nenhuma") - 0.15
    put(luc, t3, 540, G - 30, s=0.8, expr="angry")
    luc.walk(t3, B1[73], 540, y1=G + 140)
    luc.at(t3, B1[73] - t3, s=1.15)
    sh(t3, B1[73], "city_dark", (540, 1300, 1.3), (540, 1150, 1.0), cast=["lucas"], e="lin")
    f.effect(t3, "dust", B1[73] - t3, x=540, y=G + 140, s=0.9)
    f.effect(t3, "smoke", B1[73] - t3, x=540, y=1100, s=1.5)
    sfx((t3, "whoosh", 0.6), (w(73, "avançou"), "boom", 0.4))
    t = B0[74]                                                       # the piece of wood
    put(luc, t, 540, G, expr="neutral", armR=60, elbR=10)
    plk.at(t, 0, x=640, y=G + 10, rot=-85)
    luc.at(w(74, "madeira"), 0.3, armR=40, elbR=60, hold=H.hold_plank, expr="proud")
    plk.at(w(74, "madeira"), 0, x=-3000)
    sh(t, B1[74], "city_dark", med(560), close(560), cast=["lucas"], props=["plank"])
    sfx((w(74, "madeira"), "wood_knock", 0.6), (w(74, "madeira") + 0.4, "ding", 0.4))
    DEF["lucas"] = dict(hold=H.hold_plank, armR=40, elbR=60)

    # ===================================================================== SCENE 14: face to face
    t = B0[75]
    mach.at(t, 0, on=1.0)
    put(des, t, 600, G, expr="angry", glare=1.0, armL=60, elbL=-40, armR=60, elbR=-40)
    say(des, 75)
    sh(t, B1[75], "lair", close(600, 1.12), push(close(600, 1.12)), cast=["destino"])
    f.effect(t + 0.2, "zap", 1.0, x=300, y=400, s=1.4, seed=21, color=0xB8FFB0)
    sfx((t + 0.2, "zap", 0.5))
    t = B0[76]
    put(luc, t, 60, G + 40, s=0.85, expr="angry")
    put(des, t, 460, G, s=1.0, expr="angry", lookx=-1)
    sh(t, w(76, "toda") - 0.05, "lair", (500, 1050, 0.72), (500, 1050, 0.8), cast=["lucas", "destino"],
       props=["machine"])
    t2 = w(76, "toda") - 0.05
    sh(t2, B1[76], "city_dark", (540, 950, 0.75), (540, 950, 0.82))
    f.effect(t2, "smoke", B1[76] - t2, x=540, y=1300, s=2.0)
    f.effect(t2, "fire", B1[76] - t2, x=200, y=1350, s=1.5)
    f.effect(t2, "fire", B1[76] - t2, x=880, y=1300, s=1.3, seed=8)
    sfx((t2, "boom", 0.5))
    t = B0[77]
    put(des, t, 540, G, s=1.0, expr="angry", armL=40, elbL=-110, armR=40, elbR=-110)
    sh(t, B1[77], "lair", (540, 1350, 1.5), (540, 1000, 1.05), cast=["destino"], e="lin")
    sfx((t, "rise", 0.5))
    t = B0[78]
    put(luc, t, 540, G, expr="angry")
    sh(t, B1[78], "lair", med(540), xclose(540), cast=["lucas"], e="lin")
    sfx((we(78), "crickets", 0.3))
    t = B0[79]
    put(luc, t, 540, G, expr="angry", hold=H.hold_plank_up, armR=95, elbR=0)
    say(luc, 79)
    sh(t, B1[79], "lair", close(540), push(close(540)), cast=["lucas"])
    t = B0[80]
    put(des, t, 540, G - 40, s=0.95, expr="angry")
    des.at(t, B1[80] - t, y=G + 80, s=1.1)
    say(des, 80)
    sh(t, B1[80], "lair", med(540, 1.1), cast=["destino"])
    t = B0[81]
    put(des, t, 540, G, expr="angry", **dict(armL=120, elbL=10, armR=120, elbR=10))
    say(des, 81)
    sh(t, B1[81], "lair", (540, 1000, 0.8), (540, 1000, 0.9), cast=["destino"], props=["machine"])
    for k in range(3):
        f.effect(w(81, "absoluto") + 0.25 * k, "zap", 0.7, x=540 + (k - 1) * 260, y=800, s=1.5, seed=31 + k,
                 color=0xB8FFB0)
    bang(w(81, "absoluto"), 0.12, 20)
    sfx((w(81, "absoluto"), "boom", 0.8), (w(81, "absoluto"), "zap", 0.6))
    t = B0[82]
    put(des, t, 540, G, expr="angry", glare=1.0, armR=95, elbR=-20)
    say(des, 82)
    sh(t, B1[82], "lair", close(540, 1.12), xclose(540, 1.12), cast=["destino"], e="lin")
    f.effect(t, "rays", B1[82] - t, x=540, y=900, color=0x7CFF6B)
    t = B0[83]
    put(des, t, 540, G, expr="angry", armR=170, elbR=0, armL=60, elbL=-40)
    say(des, 83)
    mach.at(t, 0.5, on=1.0)
    sh(t, B1[83], "lair", med(540, 1.12), push(med(540, 1.12), 1.15), cast=["destino"], props=["machine"])
    f.effect(w(83, "destino"), "flash", 1.0)
    f.effect(w(83, "destino"), "zap", 1.0, x=600, y=700, s=2.0, seed=41, color=0xB8FFB0)
    bang(w(83, "destino"), 0.16, 26)
    sfx((w(83, "inferno"), "rise", 0.4), (w(83, "destino"), "boom", 1.0))
    t = B0[84]
    put(luc, t, 200, G + 60, s=0.75, expr="worried")
    put(des, t, 640, G, s=1.25, expr="angry", lookx=-1)
    sh(t, B1[84], "lair", (480, 1000, 0.8), (480, 1000, 0.86), cast=["lucas", "destino"])
    t = B0[85]
    put(luc, t, 360, G + 40, s=0.85, expr="worried", looky=-1, lookx=1)
    mach.at(t, 0, open_=0.0)
    sh(t, B1[85], "lair", (620, 1100, 0.75), (620, 800, 0.85), cast=["lucas"], props=["machine"], e="lin")
    t = B0[86]
    put(luc, t, 540, G, expr="smug", glare=1.0, lookx=0.6)
    sh(t, w(86, "naquela") - 0.05, "lair", close(540), xclose(540), cast=["lucas"], e="lin")
    t2 = w(86, "naquela") - 0.05
    mach.at(t2, 0.5, open_=1.0)
    sh(t2, B1[86], "lair", (1040, 1220, 2.0), (1040, 1220, 2.2), props=["machine"])
    ui(tag(t2, B1[86], "MECANISMO EXPOSTO"))
    sfx((t2, "metal", 0.6), (t2 + 0.3, "zap", 0.3))
    t = B0[87]                                                       # Destino's beam does nothing
    put(des, t, 200, G, expr="angry", armR=95, elbR=0, lookx=1)
    put(luc, t, 640, G + 40, s=0.9, expr="angry", flip=1)
    luc.walk(t, B1[87], 900, kind="run")
    sh(t, B1[87], "lair", (560, 1100, 0.8), (640, 1100, 0.86), cast=["destino", "lucas"], props=["machine"])
    f.effect(t + 0.3, "beam", B1[87] - t - 0.3, x=360, y=1020, x2=700, y2=1150, s=1.0, color=0x7CFF6B)
    ui(pow_(w(87, "normalmente"), B1[87], "IMUNE!"))
    sfx((t + 0.3, "zap", 0.8), (w(87, "normalmente"), "boing", 0.5))
    t = B0[88]                                                       # SMASH
    put(luc, t, 860, G + 40, s=0.95, expr="angry", hold=H.hold_plank_up, armR=160, elbR=0)
    ts = w(88, "lucas")
    luc.at(ts, 0.15, "out", hold=H.hold_plank_swing, armR=95, elbR=0, lean=12)
    mach.at(ts + 0.15, 0, broken=1.0)
    mach.at(w(88, "interromper"), 1.2, on=0.0)
    sh(t, ts + 0.1, "lair", (980, 1150, 1.4), (980, 1150, 1.5), cast=["lucas"], props=["machine"])
    sh(ts + 0.1, B1[88], "lair", (760, 900, 0.75), (760, 900, 0.85), cast=["lucas", "destino"], props=["machine"])
    put(des, ts + 0.1, 200, G, expr="shock", **ARMS_UP)
    f.effect(ts + 0.15, "burst", 0.6, x=1060, y=1240, s=2.0)
    f.effect(ts + 0.15, "zap", 1.4, x=1060, y=1240, s=1.6, seed=51)
    f.effect(w(88, "interromper"), "smoke", B1[88] - w(88, "interromper") + 1, x=820, y=600, s=1.5)
    bang(ts + 0.15, 0.18, 28)
    sfx((ts + 0.12, "metal_heavy", 1.0), (ts + 0.2, "zap", 0.7), (w(88, "interromper"), "powerdown", 0.9),
        (we(88) - 0.3, "boom", 0.9))

    # ===================================================================== SCENE 15: saved
    DEF["hulk"] = dict(buff=2.0)
    t = B0[89]
    crowd_at(t, [(100, G + 60, 0.9), (360, G + 110, 0.95), (720, G + 110, 0.95), (980, G + 60, 0.9)],
             names=["e1", "e3", "e5", "e7"], expr="joy")
    fly(A["e2"], t, B1[89], -400, 1300, 1500, 600, s=0.7)
    for n in ("e1", "e3", "e5", "e7"):
        cheer(A[n], t + 0.4, B1[89])
    sh(t, B1[89], "city", (540, 1000, 0.75), (540, 1000, 0.85), cast=["e1", "e3", "e5", "e7", "e2"])
    f.effect(t, "flash", 1.0)
    f.effect(t + 0.3, "sparkle", 1.5, x=540, y=600, s=2.0, seed=60)
    sfx((t, "sparkle", 0.6), (t + 0.3, "rise", 0.5))
    t = B0[90]
    crowd_at(t, [(-120, G + 60, 0.85), (140, G + 110, 0.9), (380, G + 60, 0.85), (700, G + 60, 0.85),
                 (940, G + 110, 0.9), (1200, G + 60, 0.85), (1450, G + 100, 0.9), (-380, G + 100, 0.9)], expr="joy")
    for i, n in enumerate(CROWD):
        cheer(A[n], t + 0.04 * i, B1[90])
    sh(t, B1[90], "city", (540, 950, 0.7), (540, 950, 0.78), cast=CROWD)
    f.effect(t, "sparkle", 1.6, x=300, y=500, s=2.0, seed=61)
    f.effect(t + 0.4, "sparkle", 1.4, x=800, y=400, s=2.0, seed=62)
    sfx((t, "laugh_crowd", 0.0), (t + 0.2, "sparkle", 0.5))
    t = B0[91]                                                       # powers back
    for k, (n, x) in enumerate((("capitao", 180), ("ferro", 420), ("thor", 660), ("hulk", 900))):
        put(A[n], t, x, G + 20, s=0.9, expr="happy", power=0.0,
            **(dict(buff=-0.4) if n == "hulk" else SHIELD if n == "capitao" else MALLET if n == "thor" else {}))
    fer.at(t + 0.4, 0.4, power=1.0, expr="joy")
    tho.at(t + 0.7, 0.2, power=1.0, expr="joy", **MALLET_UP)
    hul.at(t + 0.9, 0.8, "back", buff=2.0, expr="joy", **FLEX)
    cap.at(t + 0.3, 0.3, expr="joy", armL=150, elbL=10)
    sh(t, B1[91], "city", wide(540, 0.9), wide(540, 0.98), cast=H.HEROES)
    f.effect(t + 0.7, "zap", 0.8, x=700, y=880, s=1.0, seed=63)
    sfx((t + 0.4, "rise", 0.5), (t + 0.7, "zap", 0.5), (t + 0.9, "grow", 0.6))
    t = B0[92]                                                       # Lucas returns, the hero
    crowd_at(t, [(-200, G + 120, 0.9), (1280, G + 120, 0.9), (60, G + 160, 0.95), (1020, G + 160, 0.95)],
             names=["e1", "e4", "e6", "e8"], expr="joy")
    put(luc, t, -300, G + 40, expr="proud")
    luc.walk(t, w(92, "finalmente"), 540)
    for n in ("e1", "e4", "e6", "e8"):
        cheer(A[n], t + 0.3, w(92, "finalmente"))
    sh(t, w(92, "finalmente") - 0.05, "city", wide(540, 0.85), wide(540, 0.92), cast=["lucas", "e1", "e4", "e6", "e8"])
    t2 = w(92, "finalmente") - 0.05
    put(luc, t2, 540, G, expr="moved")
    for k, (n, x) in enumerate((("capitao", 120), ("ferro", 300), ("thor", 780), ("hulk", 960))):
        put(A[n], t2, x, G - 60, s=0.85, expr="moved", lookx=(1 if x < 540 else -1),
            **(SHIELD if n == "capitao" else MALLET if n == "thor" else {}))
    sh(t2, B1[92], "city", (540, 1120, 1.0), (540, 1100, 1.12), cast=H.HEROES + ["lucas"])
    f.effect(t2, "rays", B1[92] - t2, x=540, y=900)
    sfx((t, "laugh_crowd", 0.0), (t2, "sparkle", 0.4))
    t = B0[93]
    put(cap, t, 540, G, expr="moved", **dict(SHIELD, armL=30, elbL=130))
    say(cap, 93)
    sh(t, B1[93], "city", close(540), push(close(540)), cast=["capitao"])
    t = B0[94]
    put(fer, t, 260, G, expr="happy", armR=95, elbR=0)
    put(luc, t, 740, G, expr="smile")
    say(fer, 94)
    sh(t, B1[94], "city", (500, 1150, 1.15), (500, 1150, 1.22), cast=["ferro", "lucas"])
    f.effect(t + 0.2, "beam", B1[94] - t, x=390, y=1060, x2=740, y2=1050, s=0.6, color=0x5FD3F5)
    sfx((t + 0.2, "beep", 0.5))
    t = B0[95]
    put(tho, t, 360, G, expr="joy", **MALLET_UP)
    put(luc, t, 720, G, expr="happy", armL=160, elbL=0)
    say(tho, 95)
    sh(t, B1[95], "city", (540, 1100, 1.15), cast=["thor", "lucas"])
    f.effect(t + 0.2, "zap", 0.8, x=400, y=760, s=1.0, seed=70)
    sfx((t + 0.2, "zap", 0.6))
    t = B0[96]                                                       # Hulk lifts Lucas
    put(hul, t, 540, G, expr="joy", buff=2.0, **ARMS_UP)
    put(luc, t, 540, G - 560, s=0.9, expr="joy", **ARMS_UP)
    say(hul, 96)
    sh(t, B1[96], "city", (540, 900, 0.85), (540, 880, 0.92), cast=["hulk", "lucas"])
    f.effect(t, "sparkle", 1.2, x=540, y=600, s=1.8, seed=71)
    sfx((t, "laugh_crowd", 0.0), (t + 0.1, "grow", 0.4))
    t = B0[97]                                                       # recognition
    crowd_at(t, [(-120, G + 60, 0.85), (140, G + 110, 0.9), (380, G + 60, 0.85), (700, G + 60, 0.85),
                 (940, G + 110, 0.9), (1200, G + 60, 0.85), (1450, G + 100, 0.9), (-380, G + 100, 0.9)], expr="joy")
    put(luc, t, 540, G + 160, expr="moved", **ARMS_UP)
    for i, n in enumerate(CROWD):
        cheer(A[n], t + 0.04 * i, B1[97])
    for k in range(4):
        luc.at(t + 0.2 + k * 0.9, 0.35, "out", jump=200)
        luc.at(t + 0.6 + k * 0.9, 0.35, jump=0)
    sh(t, B1[97], "city", (540, 1050, 0.75), (540, 1050, 0.85), cast=CROWD + ["lucas"])
    ui(card(w(97, "reconhecimento"), B1[97], "LUCAS, O HERÓI", 0xE9B949))
    f.effect(t, "sparkle", 2.0, x=540, y=600, s=2.2, seed=72)
    sfx((t, "laugh_crowd", 0.0), (w(97, "reconhecimento"), "sparkle", 0.6))
    t = B0[98]
    put(luc, t, 540, G, expr="smug", hold=H.hold_plank_up, armR=150, elbR=10)
    sh(t, B1[98], "city", med(540), (540, 1050, 0.8), cast=["lucas"], e="lin")
    t = B0[99]
    put(luc, t, 540, G, expr="smile", **SHRUG)
    sh(t, B1[99], "city", close(540), cast=["lucas"])
    t = B0[100]                                                      # ...or the flip-flop
    put(mae, t, 380, G, expr="angry", hold=H.hold_chinela, armR=165, elbR=20)
    put(luc, t, 760, G + 20, expr="shock", hold=None, **dict(armL=120, elbL=20, armR=120, elbR=20))
    mae.at(w(100, "chinela"), 0.15, "out", armR=120, elbR=-20)
    sh(t, B1[100], "kitchen", (570, 1130, 1.3), (570, 1110, 1.42), cast=["mae", "lucas"])
    bang(w(100, "chinela"), 0.12, 14)
    sfx((t, "whoosh", 0.5), (w(100, "chinela"), "punch", 0.7))
    ui(fim(we(100) + 0.3))

    # ===================================================================== captions (3 words, live word in yellow)
    for i, ln in enumerate(LN):
        ws_ = ln["words"]
        for g0 in range(0, len(ws_), 3):
            grp = [(ws_[j][0].strip('"'), ws_[j][1]) for j in range(g0, min(len(ws_), g0 + 3))]
            t1 = ws_[g0 + 3][1] if g0 + 3 < len(ws_) else min(B1[i] + 0.1, END)
            f.captions.append([grp[0][1], t1, "", "words", grp])
    return f


# ------------------------------------------------------------------------- music: light / epic / dark / soft
SECTIONS = [(0, "light"), (79.0, "epic"), (99.6, "soft"), (120.2, "light"), (157.0, "soft"), (188.6, "dark"),
            (240.5, "epic"), (263.3, "dark"), (295.6, "light"), (326.6, "epic"), (354.7, "dark"), (386.6, "epic"),
            (410.1, "light")]


def make_music(path, dur, sr=44100):
    n = int(dur * sr) + sr
    out = np.zeros(n, np.float32)
    rs = np.random.RandomState(4)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)  # noqa: E731

    def note(f0, t0, d, g, kind):
        i0 = int(t0 * sr)
        m = min(int(d * sr), n - i0)
        if m <= 0 or i0 < 0:
            return
        tt = np.arange(m) / sr
        if kind == "bell":
            x = np.sin(2 * np.pi * f0 * tt) + 0.35 * np.sin(2 * np.pi * f0 * 2.01 * tt)
            env = np.minimum(1, tt / 0.004) * np.exp(-tt * 5)
        elif kind == "brass":                               # detuned saws, slow attack
            x = sum(2 * ((f0 * r * tt) % 1) - 1 for r in (1, 1.006, 0.994)) / 3
            env = np.minimum(1, tt / 0.08) * np.minimum(1, (d - tt) / 0.15)
        elif kind == "pad":
            x = sum(np.sin(2 * np.pi * f0 * r * tt + k) for k, r in enumerate((1, 1.004, 0.996, 2.0)))
            env = np.minimum(1, tt / 0.6) * np.minimum(1, (d - tt) / 0.6)
        elif kind == "tom":
            x = np.sin(2 * np.pi * np.cumsum(f0 * (1 + np.exp(-tt * 30))) / sr)
            env = np.exp(-tt * 9)
        elif kind == "pluck":
            x = np.sin(2 * np.pi * f0 * tt) + 0.5 * np.sin(2 * np.pi * f0 * 2 * tt)
            env = np.minimum(1, tt / 0.003) * np.exp(-tt * 9)
        else:                                               # bass
            x = np.sin(2 * np.pi * f0 * tt) + 0.25 * np.sin(2 * np.pi * f0 * 2 * tt)
            env = np.minimum(1, tt / 0.01) * np.exp(-tt * 2.0)
        out[i0:i0 + m] += (g * x * env).astype(np.float32)

    def hat(t0, g):
        i0, m = int(t0 * sr), int(0.05 * sr)
        if i0 + m < n:
            out[i0:i0 + m] += (rs.randn(m) * g * np.exp(-np.arange(m) / (0.01 * sr))).astype(np.float32)

    bounds = [s[0] for s in SECTIONS[1:]] + [dur]
    for (t0, mood), t1 in zip(SECTIONS, bounds):
        t, bar = t0, 0
        if mood == "light":                    # bouncy plucks, C-G-Am-F, 112 bpm
            beat, chords = 60 / 112, [(60, 64, 67), (55, 59, 62), (57, 60, 64), (53, 57, 60)]
            while t < t1:
                c_ = chords[bar % 4]
                for k in range(8):
                    if t + k * beat / 2 < t1:
                        note(hz(c_[(0, 1, 2, 1, 0, 2, 1, 2)[k]] + 12), t + k * beat / 2, 0.4, 0.08, "pluck")
                        hat(t + k * beat / 2 + beat / 4, 0.012)
                note(hz(c_[0] - 24), t, beat * 2, 0.15, "bass")
                note(hz(c_[0] - 24), t + beat * 2, beat * 2, 0.13, "bass")
                t += beat * 4
                bar += 1
        elif mood == "epic":                   # brass chords + toms, Dm-Bb-F-C, 96 bpm
            beat, chords = 60 / 96, [(50, 53, 57), (46, 50, 53), (53, 57, 60), (48, 52, 55)]
            while t < t1:
                c_ = chords[bar % 4]
                d_ = min(beat * 4, t1 - t)
                for m_ in c_:
                    note(hz(m_ + 12), t, d_, 0.05, "brass")
                note(hz(c_[0] - 12), t, d_, 0.16, "bass")
                for k in (0, 1.5, 2, 3, 3.5):
                    if t + k * beat < t1:
                        note(hz(c_[0] - 12), t + k * beat, 0.4, 0.22, "tom")
                t += beat * 4
                bar += 1
        elif mood == "dark":                   # low drone, slow heartbeat, minor pad
            beat, chords = 60 / 60, [(38, 45, 50), (37, 44, 49)]
            while t < t1:
                c_ = chords[bar % 2]
                d_ = min(beat * 4, t1 - t) + 0.6
                for m_ in c_:
                    note(hz(m_), t, d_, 0.06, "pad")
                for k in (0, 0.35):
                    note(hz(33), t + k, 0.5, 0.25, "tom")
                t += beat * 4
                bar += 1
        else:                                  # soft: piano-ish plucks over a pad, Am-F-C-G, 72 bpm
            beat, chords = 60 / 72, [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
            while t < t1:
                c_ = chords[bar % 4]
                d_ = min(beat * 4, t1 - t) + 0.6
                note(hz(c_[0] - 12), t, d_, 0.05, "pad")
                for k, m_ in enumerate((0, 1, 2, 1)):
                    if t + k * beat < t1:
                        note(hz(c_[m_] + 12), t + k * beat, 1.6, 0.07, "bell")
                t += beat * 4
                bar += 1
    out /= max(1e-6, np.abs(out).max()) / 0.6
    out[-int(2 * sr):] *= np.linspace(1, 0, int(2 * sr))
    wv = wave.open(path, "w")
    wv.setnchannels(1)
    wv.setsampwidth(2)
    wv.setframerate(sr)
    wv.writeframes((out[:int(dur * sr)] * 32767).astype(np.int16).tobytes())
    wv.close()


# ------------------------------------------------------------------------- check sheets + main
def check(film, lines=None):
    from .engine import draw_frame
    from PIL import Image
    tiles = []
    for b in (lines or range(len(B0))):
        for u in (0.1, 0.4, 0.7, 0.95):
            t = B0[b] + (B1[b] - B0[b]) * u
            surf = skia.Surface(W, 1920)
            draw_frame(film, t, surf.getCanvas())
            im = Image.fromarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3])
            tiles.append(im.resize((216, 384)))
    per = 6 * 4
    for s in range(0, len(tiles), per):
        o = Image.new("RGB", (216 * 4, 384 * 6))
        for i, im in enumerate(tiles[s:s + per]):
            o.paste(im, ((i % 4) * 216, (i // 4) * 384))
        o.save(os.path.join(CLIP, "check_%02d.jpg" % (s // per + 1)), quality=82)


def main():
    film = build()
    if "--check" in sys.argv:
        only = [int(a) for a in sys.argv[2:]] or None
        check(film, only)
        return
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
    env = dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "19"))
    subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % film.duration], cwd=CLIP,
                   check=True, env=env)
    silent = os.path.join(CLIP, "silent.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(film.fps), "-i", os.path.join(fdir, "%04d.jpg"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", silent], check=True)
    out = os.path.join(CLIP, "out.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(CLIP, "audio", "final_audio.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("done ->", out, "total %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
