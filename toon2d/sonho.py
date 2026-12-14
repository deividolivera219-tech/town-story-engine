"""'O sonho de Lucas' in the 2D cartoon style, staged on the two-voice narration (toon2d/sonho_voice.py).

python -m toon2d.sonho_voice            narration + word timings -> bounce/clips/sonho/
python -m toon2d.sonho --check          4 frames per line -> bounce/clips/sonho2d/check_*.jpg
python -m toon2d.sonho                  full render -> bounce/clips/sonho2d/out.mp4
"""
import json
import math
import os
import subprocess
import sys
import time
import wave

import numpy as np

from . import character as ch
from . import scenes as sc
from . import scenes3 as s3
from . import engine as E
from .engine import Film, render, W, H
from .gfx import back_out

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "bounce", "clips", "sonho")
CLIP = os.path.join(ROOT, "bounce", "clips", "sonho2d")
G = 1450

TM = json.load(open(os.path.join(SRC, "timings.json")))
END = TM["duration"]
LINES = [ln.split() for ln in open(os.path.join(SRC, "script.txt"), encoding="utf8").read().splitlines() if ln]
WT, k_ = [], 0
for n in TM["lines"]:
    WT.append([TM["times"][k_ + j][0] for j in range(n)])
    k_ += n
B0 = [0.0] + [WT[i][0] - 0.12 for i in range(1, len(WT))]
B1 = B0[1:] + [END]


def w(b, k):
    return WT[b][k]


REST = dict(armL=8, armR=8, elbL=10, elbR=10, legL=3, legR=3, lean=0, tilt=0, jump=0, squash=1.0, lookx=0,
            looky=0, shake=0, turn=0, hold=None, nod=0, flip=1)
ARMS_UP = dict(armL=160, elbL=15, armR=160, elbR=15)
LAUGH = dict(armL=35, elbL=80, armR=35, elbR=80, shake=0.6)
SHRUG = dict(armL=60, elbL=-60, armR=60, elbR=-60)
CHEST = dict(armR=25, elbR=135)
PHONE = dict(armR=40, elbR=100)                 # phone held up in front
HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20)
HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20)


def looks():
    return dict(
        lucas=ch.Look(skin="brown", shirt=0xE9B949, pants=0x3A3F4B, shoes=0xF2F2F2, hair=0x15110F, hair_style="short",
                      eyes=0x3A2414),
        mae=ch.Look(skin="brown", shirt=0xC8607A, pants=0xC8607A, shoes=0x6B4A3A, hair=0x241712, hair_style="bun",
                    dress=0xC8607A, eyes=0x3A2414),
        voador=ch.Look(skin="light", shirt=0x4DABF7, pants=0x8C6A4A, shoes=0x333333, hair=0xB5482A,
                       hair_style="short", height=0.9),
        cantora=ch.Look(skin="dark", shirt=0x9775FA, pants=0x9775FA, shoes=0x222222, hair=0x1E1A1A,
                        hair_style="long", dress=0x9775FA),
        chef=ch.Look(skin="tan", shirt=0xFFFFFF, pants=0x4A4A5A, shoes=0x333333, hair=0x3A2A20, hair_style="chef",
                     extras=("chef_hat", "mustache", "apron")),
        astro=ch.Look(skin="tan", shirt=0xF2F2F6, pants=0xE0E0E8, shoes=0x9AA3AD, hair=0x2A1A12, hair_style="short",
                      height=0.78),
        homem=ch.Look(skin="light", shirt=0x5A6B8C, pants=0x3A3A44, shoes=0x222222, hair=0x7A7A7A,
                      hair_style="short", extras=("mustache",)),
        e1=ch.Look(skin="tan", shirt=0xE2453C, pants=0x2E3240, hair=0x2A1A12, hair_style="pony"),
        e2=ch.Look(skin="light", shirt=0x69DB7C, pants=0x4F7CC9, hair=0xE8C15A, hair_style="short"),
        e3=ch.Look(skin="dark", shirt=0xFFA94D, pants=0x34495E, hair=0x1E1A1A, hair_style="short"),
        e4=ch.Look(skin="light", shirt=0xF7A8C8, pants=0x6B4E3D, hair=0x7A3A1A, hair_style="long", dress=0xF7A8C8),
        e5=ch.Look(skin="brown", shirt=0x4FB3A9, pants=0x2E3240, hair=0x15110F, hair_style="bun",
                   extras=("glasses",)),
        e6=ch.Look(skin="tan", shirt=0x8E5AC8, pants=0x3A3F4B, hair=0x4A2A18, hair_style="spiky", height=0.85),
        e7=ch.Look(skin="light", shirt=0xF2F2F2, pants=0x4F7CC9, hair=0x2A2A2A, hair_style="short",
                   extras=("glasses",)),
        e8=ch.Look(skin="dark", shirt=0xF2C94C, pants=0x6B4E3D, hair=0x1E1A1A, hair_style="pony", height=0.9),
    )


CROWD = ["e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]


# ------------------------------------------------------------------------- extra effects
def fx_coins(c, u, x, y, s=1.0, n=10, seed=3):
    import random
    r = random.Random(seed)
    for _ in range(n):
        x0, d, sp = x + r.uniform(-420, 420) * s, r.uniform(0, 0.4), r.uniform(0.8, 1.3)
        v = (u - d) / (1 - d) if u > d else -1
        if v < 0:
            continue
        s3.coin(c, x0, y - 500 * s + v * 900 * s * sp, 0.9 * s, rot=v * 12 + x0)


def fx_glow(c, u, x, y, s=1.0, color=0xBFE6FF):
    import skia
    from .gfx import col
    a = int(150 * min(1, u * 4) * min(1, (1 - u) * 4)) if u < 1 else 0
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), 420 * s, [col(color, a), col(color, 0)]))
    c.drawCircle(x, y, 420 * s, g)


def fx_flash(c, u, x=0, y=0, s=1.0, seed=6):
    import random
    r = random.Random(seed)
    for k in range(14):
        fx_, fy = r.uniform(-500, 1600), r.uniform(0, 1000)
        ph = (u * 6 + r.random()) % 1
        if ph < 0.2:
            from .engine import _star4
            _star4(c, fx_, fy, 30 * (1 - ph * 5) + 10, 0xFFFFFF, 230)


E.FX.update(coins=fx_coins, glow=fx_glow, flash=fx_flash)
E.FX_LAYER.update(glow="back")


# ------------------------------------------------------------------------- the film
def build():
    f = Film(END, fps=30)
    L = looks()
    A = {n: f.actor(n, L[n], x=-3000, y=G) for n in L}
    luc, mae, voa, can, chef, ast, hom = (A[k] for k in ("lucas", "mae", "voador", "cantora", "chef", "astro",
                                                         "homem"))

    def put(a, t, x, y, **kw):
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def bounce_cheer(a, t0, t1, ph=0.0):
        t = t0 + ph
        k = 0
        while t < t1 - 0.1:
            a.at(t, 0.15, "out", jump=(36 if k % 2 == 0 else 0), **ARMS_UP)
            t += 0.22
            k += 1
        a.at(t, 0.15, jump=0)

    def laugh(a, t0, t1, ph=0.0):
        a.at(t0, 0.15, expr="joy", **LAUGH)
        t = t0 + ph
        k = 0
        while t < t1 - 0.1:
            a.at(t, 0.12, lean=(5 if k % 2 == 0 else -2), jump=(8 if k % 2 == 0 else 0))
            t += 0.18
            k += 1
        a.at(t1 - 0.05, 0.1, shake=0, lean=0, jump=0)

    def flap(p, t0, t1, rate=0.16):
        t, k = t0, 0
        while t < t1:
            p.at(t, rate * 0.9, flap=(1.0 if k % 2 == 0 else 0.0))
            t += rate
            k += 1

    def follow(p, a, t, dur, e="ease", **vals):
        a.at(t, dur, e, **vals)
        p.at(t, dur, e, **{k: v for k, v in vals.items() if k in ("x", "y", "s")})

    def words_sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    # extras placed around the plaza (feet y between G and G+120; larger y = in front)
    def crowd_at(t, spots, **kw):
        for n, (x, y, s) in zip(CROWD, spots):
            put(A[n], t, x, y, s=s, **kw)

    # ===================================================================== 0  the rule: a magic city
    wg = f.prop("wings", s3.wings, x=-400, y=900, s=0.8, flap=0.0, open_=1.0, z=-1)
    put(voa, 0, -400, 900, s=0.8, expr="joy", lean=10, **ARMS_UP)
    follow(wg, voa, 0.0, 1.3, "lin", x=1500, y=620)
    flap(wg, 0.0, 1.4, 0.12)
    crowd_at(0, [(120, G + 40, 0.92), (330, G + 90, 0.95), (760, G + 80, 0.95), (960, G + 40, 0.9),
                 (-150, G + 70, 0.9), (1220, G + 70, 0.9), (540, G + 150, 1.0), (900, G + 150, 0.95)])
    for i, n in enumerate(CROWD):
        A[n].at(0.25, 0.2, lookx=0.6, looky=-0.8, expr="happy")
        bounce_cheer(A[n], 0.35 + 0.03 * i, 1.8)
    f.shot(0.0, 2.3, "city", (540, 980, 0.95), (540, 1040, 1.12), cast=["voador"] + CROWD, props=["wings"])
    f.effect(0.05, "speed", 0.7)
    f.effect(0.30, "sparkle", 0.9, x=500, y=760, s=1.6, seed=3)
    f.effect(0.9, "sparkle", 0.9, x=1100, y=640, s=1.4, seed=4)
    f.effect(1.0, "rays", 1.3, x=540, y=900)
    f.punch(0.05, 0.10)
    # flyer comes back slower, in front of the rainbow
    follow(wg, voa, 2.3, 0, x=1400, y=900, s=1.0)
    follow(wg, voa, 2.3, 3.0, "out", x=560, y=1180)
    voa.at(2.3, 0, lean=0, **dict(armL=120, elbL=10, armR=120, elbR=10))
    flap(wg, 2.3, 5.4, 0.18)
    f.shot(2.3, B1[0], "city", (540, 900, 1.3), (540, 870, 1.42), cast=["voador"] + CROWD[:4], props=["wings"])
    f.overlay(0.15, B1[1], lambda c, t: _rule(c, t, 0.15, "Nesse mundo, seus sonhos podem se tornar realidade."))
    words_sfx((0.0, "whoosh", 0.8), (0.35, "sparkle", 0.6), (1.0, "rise", 0.5), (2.4, "whoosh", 0.5))

    # ===================================================================== 1  condition: never give up
    t = B0[1]
    put(A["e8"], t, 540, G + 60, s=1.05, expr="effort", lookx=0.2, looky=-1)
    e8 = A["e8"]
    star = f.prop("star", s3._star, x=600, y=740, r=60, color=0xFFD43B)
    star.at(t, 0, x=600, y=740)
    tt = t + 0.3
    for k in range(3):                              # jump for the star, fall, get up
        e8.at(tt, 0.25, "out", jump=260, expr="effort", **dict(armR=170, elbR=0, armL=60, elbL=20))
        e8.at(tt + 0.32, 0.22, jump=0, squash=0.85 if k < 2 else 1.0)
        if k < 2:
            e8.at(tt + 0.55, 0.15, squash=1.0, expr="sad")
        tt += 0.95
    e8.at(tt - 0.6, 0.3, "back", jump=330, **dict(armR=175, elbR=0))
    star.at(tt - 0.35, 0.3, "back", y=780, x=575)
    e8.at(tt - 0.1, 0.2, jump=0, expr="joy")
    f.shot(t, B1[1], "city", (560, 1050, 1.35), (560, 1010, 1.5), cast=["e8"], props=["star"])
    f.overlay(w(1, 5), B1[1], lambda c, t: _pow(c, t, w(1, 5), "NUNCA DESISTA!"))
    f.effect(tt - 0.35, "sparkle", 0.8, x=575, y=560, s=1.4, seed=8)
    f.punch(w(1, 5), 0.12)
    words_sfx((t + 0.3, "boing", 0.5), (t + 0.85, "bodyfall", 0.5), (t + 1.25, "boing", 0.5),
              (t + 1.8, "bodyfall", 0.5), (tt - 0.35, "ding", 0.5))

    # ===================================================================== 2  people did amazing things
    t = B0[2]
    crowd_at(t, [(80, G + 50, 0.85), (300, G + 100, 0.9), (780, G + 100, 0.9), (1000, G + 50, 0.85),
                 (-200, G + 80, 0.85), (1280, G + 80, 0.85), (540, G + 170, 0.95), (180, G + 170, 0.95)])
    for i, n in enumerate(CROWD):
        bounce_cheer(A[n], t + 0.2 + 0.05 * i, B1[2])
    put(voa, t, 1300, 640, s=0.7, expr="joy", **dict(armL=120, elbL=10, armR=120, elbR=10))
    follow(wg, voa, t, 0, x=1300, y=640, s=0.7)
    follow(wg, voa, t, B1[2] - t, "lin", x=-300, y=500)
    flap(wg, t, B1[2], 0.16)
    f.shot(t, B1[2], "city", (540, 1100, 0.85), (540, 1000, 1.0), cast=["voador"] + CROWD, props=["wings"])
    f.effect(t + 0.2, "rays", B1[2] - t, x=540, y=1000)
    f.effect(w(2, 9), "sparkle", 0.8, x=300, y=1000, s=1.5, seed=9)
    f.effect(w(2, 10), "sparkle", 0.8, x=800, y=1000, s=1.5, seed=10)
    words_sfx((w(2, 9), "sparkle", 0.5))

    # ===================================================================== 3  the boy who wanted to fly
    t = B0[3]
    cw = f.prop("cwings", s3.wings, x=500, y=G + 60, s=1.0, flap=0.0, open_=0.9, kind="card", z=-1)
    put(voa, t, 500, G + 60, s=1.0, expr="effort", **dict(armL=120, elbL=10, armR=120, elbR=10))
    t2 = w(3, 10) - 0.1
    flap(cw, t, t2, 0.13)
    tries = [t + 0.15 + k * (t2 - t - 0.3) / 3 for k in range(3)]
    for k, tj in enumerate(tries):
        follow(cw, voa, tj, 0.35, "out", y=G - 180 - 30 * k)                # jump...
        follow(cw, voa, tj + 0.35, 0.28, "ease", y=G + 60)                  # ...crash
        voa.at(tj + 0.63, 0.1, expr=("dizzy", "cry", "angry")[k], squash=0.8)
        voa.at(tj + 0.9, 0.2, squash=1.0, expr="effort")
        f.effect(tj + 0.63, "dust", 0.6, x=500, y=G + 60, s=1.2, seed=5 + k)
        f.shake(tj + 0.63, 0.3, 18)
        words_sfx((tj, "whoosh", 0.4), (tj + 0.63, "bodyfall", 0.7))
    f.shot(t, t2, "street", (520, 1120, 1.45), (520, 1100, 1.55), cast=["voador"], props=["cwings"])
    f.overlay(w(3, 6), t2, lambda c, t: _tag(c, t, w(3, 6), "ANOS TENTANDO..."))
    put(voa, t2, 540, G + 60, s=1.0, expr="smug", **dict(armL=20, elbL=10, armR=20, elbR=10))
    wg.at(t2, 0, x=540, y=G + 60, s=1.0, open_=0.1, flap=0.0)
    wg.at(w(3, 11) - 0.1, 0.45, "back", open_=1.0)
    voa.at(w(3, 11), 0.3, expr="joy", **ARMS_UP)
    t3 = w(3, 13) - 0.1
    f.shot(t2, t3, "street", (540, 1050, 1.25), (540, 1000, 1.35), cast=["voador"], props=["wings"])
    f.effect(w(3, 11), "sparkle", 0.9, x=540, y=1150, s=1.6, seed=11)
    f.effect(w(3, 11), "rays", 0.9, x=540, y=1150)
    follow(wg, voa, t3, 0, x=200, y=1700, s=1.0)
    voa.at(t3, 0, lean=12, **dict(armL=120, elbL=10, armR=120, elbR=10))
    follow(wg, voa, t3, B1[3] - t3 + 0.3, "out", x=760, y=1050)
    flap(wg, t2 + 0.5, B1[3], 0.14)
    f.shot(t3, B1[3], "sky", (540, 1250, 1.0), (560, 1050, 1.1), cast=["voador"], props=["wings"])
    f.effect(t3, "speed", 0.8)
    words_sfx((w(3, 11), "sparkle", 0.6), (t3, "whoosh", 0.8))

    # ===================================================================== 4  the singer: empty street -> stadium
    t = B0[4]
    put(can, t, 540, G + 40, s=1.0, expr="sad", hold=s3.hold_mic, armR=40, elbR=120, lookx=0.3)
    can.talk(t + 0.2, w(4, 7))
    f.shot(t, w(4, 7), "empty_street", (540, 1080, 1.6), (540, 1060, 1.75), cast=["cantora"])
    f.effect(t + 0.3, "dust", 1.4, x=200, y=G + 40, s=0.8)
    t2 = w(4, 7) - 0.05
    put(can, t2, 540, G + 20, s=1.0, expr="joy", hold=s3.hold_mic, armR=40, elbR=120, armL=150, elbL=20)
    can.talk(t2, B1[4] - 0.2)
    sp = f.prop("spot", s3.spotlight, x=540, y=G + 20, a=1.0, z=-5)
    f.shot(t2, B1[4], "stadium", (540, 1150, 2.2), (540, 760, 0.72), cast=["cantora"], props=["spot"],
           e="out")
    f.effect(t2 + 0.2, "flash", B1[4] - t2)
    f.effect(t2 + 0.1, "sparkle", 1.0, x=540, y=1000, s=1.6, seed=12)
    words_sfx((t2, "whoosh", 0.5), (t2 + 0.15, "laugh_crowd", 0.0), (t2 + 0.1, "rise", 0.5))

    # ===================================================================== 5  restaurant -> huge line
    t = B0[5]
    put(chef, t, 540, G + 40, s=1.0, expr="smile", lookx=0.0)
    chef.at(t + 0.3, 0.3, "back", expr="happy", **dict(armL=120, elbL=30, armR=120, elbR=30))
    chef.at(t + 1.1, 0.3, **dict(armL=8, elbL=10, armR=8, elbR=10))
    f.shot(t, w(5, 8) - 0.05, "restaurant", (540, 1020, 1.05), (540, 1000, 1.15), cast=["chef"])
    f.overlay(w(5, 8) - 0.05, w(5, 12), lambda c, t: _tag(c, t, w(5, 8) - 0.05, "HOJE"))
    t2 = w(5, 8) - 0.05
    put(chef, t2, 300, G + 30, s=1.0, expr="joy", hold=s3.tray, **dict(armR=60, elbR=70, armL=150, elbL=20))
    queue = []
    for i, n in enumerate(CROWD):
        x = 520 + i * 150
        put(A[n], t2, x, G + 60 + (i % 2) * 20, s=0.95, expr=("smile", "happy", "neutral", "smile")[i % 4],
            lookx=-0.7)
        queue.append(n)
    f.shot(t2, B1[5], "restaurant_busy", (720, 1050, 0.95), (1000, 1080, 0.85), cast=["chef"] + queue)
    f.effect(t2 + 0.2, "sparkle", 0.8, x=300, y=1000, s=1.3, seed=13)
    words_sfx((t + 0.3, "door_open", 0.6), (t2, "whoosh", 0.4), (t2 + 0.1, "ding", 0.4))

    # ===================================================================== 6  helmet on -> floating in space
    t = B0[6]
    hm = f.prop("helmet", s3.helmet, x=540, y=G - 900, s=0.78, a=255, z=2)
    bp = f.prop("pack", s3.suit, x=540, y=G + 40, s=0.78, z=-1)
    put(ast, t, 540, G + 40, s=1.0, expr="happy", lookx=0, looky=-1, **ARMS_UP)
    hm.at(t, 0, x=540, y=G - 500)
    hm.at(t + 0.25, 0.45, "out", y=G + 40)
    ast.at(t + 0.55, 0.25, expr="joy", **dict(armL=60, elbL=30, armR=60, elbR=30), looky=0)
    f.shot(t, w(6, 6) - 0.1, "room", (540, 1000, 1.7), (540, 980, 1.85), cast=["astro"], props=["helmet", "pack"])
    t2 = w(6, 6) - 0.1
    put(ast, t2, 540, 1250, s=1.0, expr="joy", tilt=-10, lean=-10, **dict(armL=120, elbL=40, armR=120, elbR=40),
        legL=25, legR=-15)
    for p_ in (hm, bp):
        p_.at(t2, 0, x=540, y=1250)
    for k in range(3):
        tt = t2 + k * 1.2
        follow(hm, ast, tt, 1.2, y=(1160 if k % 2 == 0 else 1250))
        bp.at(tt, 1.2, y=(1160 if k % 2 == 0 else 1250))
        ast.at(tt, 1.2, tilt=(8 if k % 2 == 0 else -10), lean=(8 if k % 2 == 0 else -10))
    wave_ = dict(armR=150, elbR=25)
    ast.at(w(6, 10), 0.2, **wave_)
    f.shot(t2, B1[6], "space", (540, 1000, 1.5), (540, 1000, 1.25), cast=["astro"], props=["pack", "helmet"])
    f.effect(t2, "sparkle", 0.9, x=540, y=900, s=1.4, seed=14)
    words_sfx((t + 0.3, "whoosh", 0.4), (t + 0.7, "ui_confirm", 0.4), (t2, "rise", 0.5))

    # ===================================================================== 7  any dream seemed possible
    t = B0[7]
    put(voa, t, 1200, 700, s=0.7, expr="joy", **dict(armL=120, elbL=10, armR=120, elbR=10))
    follow(wg, voa, t, 0, x=1200, y=700, s=0.7, open_=1.0)
    follow(wg, voa, t, B1[7] - t, "lin", x=-200, y=560)
    flap(wg, t, B1[7], 0.16)
    put(can, t, 240, G + 60, s=0.95, expr="joy", hold=s3.hold_mic, armR=40, elbR=120)
    put(chef, t, 840, G + 60, s=0.95, expr="joy", hold=s3.tray, armR=60, elbR=70)
    put(ast, t, 540, G + 110, s=1.0, expr="joy")
    hm.at(t, 0, x=540, y=G + 110, s=0.78)
    bounce_cheer(can, t + 0.3, B1[7])
    bounce_cheer(ast, t + 0.4, B1[7])
    f.shot(t, B1[7], "city", (540, 1080, 1.05), (540, 1060, 1.15), cast=["voador", "cantora", "chef", "astro"],
           props=["wings", "helmet"])
    f.effect(t, "rays", B1[7] - t, x=540, y=1000)
    f.effect(w(7, 6), "sparkle", 0.9, x=540, y=900, s=1.6, seed=15)
    words_sfx((w(7, 6), "sparkle", 0.5))

    # ===================================================================== 8-16  Lucas in the plaza
    t = B0[8]
    ring = [(60, G + 120, 0.95), (250, G + 170, 1.0), (840, G + 170, 1.0), (1030, G + 120, 0.95),
            (-160, G + 90, 0.9), (1240, G + 90, 0.9), (420, G + 260, 1.05), (680, G + 260, 1.05)]
    crowd_at(t, ring)
    for i, (n, (x, y, s)) in enumerate(zip(CROWD, ring)):
        A[n].at(t, 0, lookx=(0.8 if x < 540 else -0.8), looky=-0.3, expr="neutral")
    put(luc, t, 540, G - 10, s=1.0, expr="worried", lookx=0.0, armL=10, elbL=40, armR=10, elbR=40)
    put(hom, t, 1250, G + 200, s=1.05, expr="neutral", lookx=-0.8)
    f.shot(t, w(8, 5), "city", (540, 1100, 1.0), (540, 1080, 1.12), cast=["lucas", "homem"] + CROWD)
    f.shot(w(8, 5), B1[8], "city", (540, 1010, 1.7), (540, 990, 1.9), cast=["lucas"] + CROWD)
    f.overlay(w(8, 9), B1[9], lambda c, t: _name(c, t, w(8, 9), "LUCAS"))
    luc.at(w(8, 6), 0.3, lookx=-0.5, looky=0.1)
    luc.at(w(8, 8), 0.3, lookx=0.5)
    words_sfx((w(8, 9), "ui_pop", 0.5))
    # 9  everyone curious
    t = B0[9]
    for i, n in enumerate(CROWD):
        A[n].at(t + 0.05 * i, 0.3, lean=(8 if ring[i][0] < 540 else -8), expr="shock" if i % 3 == 0 else "smile",
                looky=-0.5)
    luc.at(t, 0.2, expr="worried")
    f.shot(t, B1[9], "city", (540, 1130, 0.95), (540, 1170, 1.08), cast=["lucas", "homem"] + CROWD)
    qm = f.prop("qm", _qmarks, x=540, y=G - 760, k=0.0, z=5)
    qm.at(t + 0.2, 0.3, "back", k=1.0)
    qm.at(B1[9] - 0.2, 0.2, k=0.0)
    f.shots[-1]["props"].append("qm")
    words_sfx((t + 0.2, "ui_question", 0.5))
    # 10 head down
    t = B0[10]
    luc.at(t + 0.2, 0.5, looky=1.0, tilt=0, nod=30, expr="sad", **dict(armL=5, elbL=20, armR=5, elbR=20))
    f.shot(t, B1[10], "city", (540, 1000, 2.0), (540, 1020, 2.3), cast=["lucas"])
    # 11 Lucas: "my dream is impossible"
    t = B0[11]
    luc.at(t, 0.3, looky=0.6, nod=20, expr="teary")
    luc.talk(w(11, 0), w(11, len(WT[11]) - 1) + 0.4)
    f.shot(t, B1[11], "city", (540, 990, 2.4), (540, 980, 2.7), cast=["lucas"])
    # 12 people laugh
    t = B0[12]
    for i, n in enumerate(CROWD):
        laugh(A[n], t + 0.03 * i, B1[12] + 0.6, ph=0.05 * i)
    put(hom, t, 1250, G + 200, s=1.05, expr="smug", lookx=-0.8)
    luc.at(t, 0.2, expr="sad", looky=0.5)
    f.shot(t, B1[12], "city", (540, 1150, 0.92), (540, 1130, 1.0), cast=["lucas", "homem"] + CROWD)
    f.effect(t + 0.1, "burst", 0.4, x=200, y=G - 400)
    words_sfx((t + 0.05, "laugh_crowd", 0.7))
    # 13-14 a man asks
    t = B0[13]
    for n in CROWD:
        A[n].at(t, 0.2, shake=0, **dict(armL=8, elbL=10, armR=8, elbR=10), expr="smug")
    hom.walk(t, t + 0.6, 880)
    hom.at(t, 0, y=G + 40)
    hom.at(t + 0.6, 0.2, lookx=-0.9, expr="smug")
    f.shot(t, B1[13], "city", (720, 1060, 1.2), (720, 1060, 1.3), cast=["lucas", "homem"])
    t = B0[14]
    hom.at(t, 0.25, "back", expr="smug", **SHRUG)
    hom.talk(w(14, 0), B1[14] - 0.1)
    f.shot(t, B1[14], "city", (860, 990, 2.0), (860, 980, 2.2), cast=["homem", "lucas"])
    # 15-16 Lucas answers
    t = B0[15]
    luc.at(t + 0.1, 0.5, looky=0, nod=0, expr="neutral", lookx=0.6)
    f.shot(t, B1[15], "city", (600, 1020, 1.6), (600, 1000, 1.75), cast=["lucas", "homem"])
    t = B0[16]
    luc.at(t, 0.4, expr="teary", lookx=0.5, **CHEST)
    luc.talk(w(16, 0), w(16, 9) + 0.5)
    luc.at(w(16, 7), 0.3, expr="moved", lookx=0)
    f.shot(t, B1[16], "city", (540, 1000, 2.0), (540, 990, 2.6), cast=["lucas"], e="ease")
    f.effect(w(16, 7), "rays", B1[16] - w(16, 7) + 0.2, x=540, y=900, color=0xFFE9A8)
    f.effect(w(16, 8), "sparkle", 0.9, x=540, y=900, s=1.3, seed=16)
    words_sfx((w(16, 8), "sparkle", 0.35))

    # ===================================================================== 17  the real dream (imagined)
    t = B0[17]
    put(luc, t, 540, G + 120, s=1.05, expr="happy", lookx=0, hold=s3.phone_hand(1), **PHONE)
    f.shot(t, B1[17], "dream", (540, 1150, 1.05), (540, 1120, 1.12), cast=["lucas"])
    t_up, t_mo, t_fa = w(17, 5) - 0.2, w(17, 8) - 0.1, w(17, 13) - 0.1
    f.overlay(t_up, t_mo, lambda c, t: s3.big_phone(c, 540, 600, 0.62 * _pop(t, t_up), s3.scr_upload,
                                                    (t - t_up) / 1.2))
    f.overlay(t_mo, t_fa, lambda c, t: s3.big_phone(c, 540, 600, 0.62, s3.scr_money, (t - t_mo) / 1.6))
    f.overlay(t_fa, B1[17], lambda c, t: _bills(c, t, t_fa))
    f.effect(t_mo, "coins", 1.6, x=540, y=900, s=1.0)
    f.effect(t_fa + 0.3, "hearts", 1.4, x=540, y=900, s=1.2)
    words_sfx((t_up + 0.9, "ui_confirm", 0.4), (t_mo + 0.1, "ding", 0.35), (t_fa + 0.4, "stamp", 0.0),
              (t_fa + 0.35, "ui_drop", 0.45), (t_fa + 0.75, "ui_drop", 0.45))

    # ===================================================================== 18  the simple house + the wish
    t = B0[18]
    put(luc, t, 380, G + 60, s=1.0, expr="smile", lookx=0.7)
    put(mae, t, 700, G + 50, s=1.0, expr="smile", lookx=-0.6)
    th = f.prop("th", s3.thought, x=440, y=520, s=1.0, a=0.0, z=10)
    hh = f.prop("hh", s3.heart_house, x=440, y=640, s=0.0, z=11)
    th.at(w(18, 3), 0.3, "out", a=1.0)
    hh.at(w(18, 7), 0.4, "back", s=1.2)
    luc.at(w(18, 3), 0.3, looky=-0.6, lookx=0.2, expr="happy")
    f.shot(t, B1[18], "house_simple", (540, 1080, 1.05), (540, 1050, 1.15), cast=["lucas", "mae"],
           props=["th", "hh"])
    f.effect(w(18, 7), "sparkle", 0.8, x=440, y=560, s=1.2, seed=18)
    words_sfx((w(18, 3), "ui_pop", 0.4))

    # ===================================================================== 19  her dream since he was born
    t = B0[19]
    put(mae, t, 540, G + 40, s=1.0, expr="moved", lookx=0, **dict(armL=60, elbL=110, armR=60, elbR=110))
    mae.at(t + 0.6, 0.4, expr="joy")
    f.shot(t, B1[19], "house_dream", (540, 1100, 1.6), (540, 1000, 1.1), cast=["mae"], e="ease")
    f.effect(t, "sparkle", 1.5, x=540, y=900, s=1.6, seed=19)
    f.overlay(t, B1[19], lambda c, t: _dreamy(c, t))

    # ===================================================================== 20-21  nobody took him seriously
    t = B0[20]
    put(luc, t, 540, G + 60, s=1.0, expr="smile", lookx=0, hold=s3.phone_hand(0), **PHONE)
    spots = [(140, G + 140, 0.95), (920, G + 140, 0.95), (-120, G + 100, 0.9), (1200, G + 100, 0.9)]
    for n, (x, y, s) in zip(("e2", "e3", "e6", "e7"), spots):
        put(A[n], t, x, y, s=s, lookx=(0.8 if x < 540 else -0.8))
        laugh(A[n], t + 0.15, B1[21] - 0.6)
        A[n].at(t + 0.15, 0, armR=90, elbR=0)
    luc.at(t + 0.4, 0.3, expr="sad", looky=0.3)
    f.shot(t, B1[20], "city", (540, 1120, 1.0), (540, 1100, 1.1), cast=["lucas", "e2", "e3", "e6", "e7"])
    words_sfx((t + 0.15, "laugh_crowd", 0.55))
    t = B0[21]
    f.shot(t, w(21, 14), "city", (540, 1060, 1.3), (540, 1030, 1.6), cast=["lucas", "e2", "e3", "e6", "e7"])
    f.shot(w(21, 14), B1[21], "city", (540, 1020, 2.4), (540, 1000, 2.9), cast=["lucas"])
    luc.at(w(21, 14), 0.3, expr="teary", looky=0.2)
    cm = [(w(21, 4), 300, "Perda de tempo", 0xE2453C), (w(21, 8), 450, "Ninguém ganha com vídeo", 0x8E5AC8),
          (w(21, 13), 600, "kkkkkkkk", 0xF2994A),
          (w(21, 17), 750, "Arruma um trabalho de verdade!", 0x4DABF7)]
    for (t0, y, txt, colr) in cm:
        f.overlay(t0, B1[21], lambda c, t, t0=t0, y=y, txt=txt, colr=colr:
                  s3.comment(c, 540 + (40 if (y // 150) % 2 else -40), y, txt, min(1.0, back_out(min(1, (t - t0) / 0.25))),
                             who=colr))
        f.sound(t0, "ui_error", 0.35)
    f.punch(w(21, 14), 0.10)

    # ===================================================================== 22  he kept going
    t = B0[22]
    put(luc, t, 540, G + 40, s=1.0, expr="sad", looky=0.3, **dict(armR=150, elbR=150))
    luc.at(t + 0.5, 0.3, expr="effort", looky=0, **dict(armR=40, elbR=100))
    luc.at(w(22, 3), 0.25, "back", expr="proud", hold=s3.phone_hand(0), jump=20)
    luc.at(w(22, 3) + 0.25, 0.2, jump=0)
    f.shot(t, B1[22], "room", (540, 1000, 1.8), (540, 980, 1.95), cast=["lucas"])
    words_sfx((w(22, 3), "cloth", 0.5))

    # ===================================================================== 23  every day: duties, then the phone
    t = B0[23]
    put(luc, t, -200, G + 40, s=1.0, expr="neutral", lookx=0.6, dir=1, hold=_backpack)
    luc.walk(t, t + 0.9, 380)
    luc.at(t + 0.9, 0.2, expr="smile")
    f.shot(t, w(23, 7) - 0.05, "room", (540, 1050, 1.15), (540, 1030, 1.25), cast=["lucas"])
    f.overlay(t + 0.1, w(23, 7) - 0.05, lambda c, t: _tag(c, t, B0[23] + 0.1, "DIA 1"))
    words_sfx((t, "step_wood", 0.4), (t + 0.45, "step_wood", 0.4))
    t2 = w(23, 7) - 0.05
    put(luc, t2, 540, G + 40, s=1.05, expr="effort", hold=s3.phone_hand(0), **PHONE)
    f.shot(t2, w(23, 11), "room", (540, 880, 1.5), (540, 870, 1.6), cast=["lucas"])
    f.overlay(t2 + 0.1, w(23, 11), lambda c, t: s3.big_phone(c, 540, 560, 0.55, s3.scr_editor, (t - t2) / 1.2))
    f.overlay(t2, w(23, 11), lambda c, t: _tag(c, t, t2, "DIA 9"))
    t3 = w(23, 11) - 0.05
    put(luc, t3, 540, G + 40, s=1.05, expr="sad", hold=s3.phone_hand(0), **PHONE)
    f.shot(t3, w(23, 13) - 0.05, "room", (540, 880, 1.5), (540, 870, 1.6), cast=["lucas"])
    f.overlay(t3, w(23, 13) - 0.05, lambda c, t: s3.big_phone(c, 540, 560, 0.55, s3.scr_upload_fail,
                                                              (t - t3) / 0.6))
    f.overlay(t3, w(23, 13) - 0.05, lambda c, t: _tag(c, t, t3, "DIA 23"))
    t4 = w(23, 13) - 0.05
    put(luc, t4, 540, G + 40, s=1.05, expr="effort", hold=s3.phone_hand(0), **PHONE)
    luc.at(t4 + 0.3, 0.2, expr="proud")
    f.shot(t4, B1[23], "room", (540, 990, 2.0), (540, 980, 2.2), cast=["lucas"])
    f.overlay(t4, B1[23], lambda c, t: _tag(c, t, t4, "DIA 47"))
    words_sfx((t2, "ui_toggle", 0.35), (t3 + 0.45, "ui_error", 0.45), (t4, "ui_toggle", 0.35))

    # ===================================================================== 24-27  the night, the notification
    t = B0[24]
    put(luc, t, 540, G + 40, s=1.05, expr="neutral", hold=s3.phone_hand(1), **PHONE)
    f.shot(t, w(24, 9), "room_night", (540, 1050, 1.25), (540, 1000, 1.5), cast=["lucas"])
    f.effect(t, "glow", w(24, 9) - t + 0.2, x=620, y=930, s=1.0)
    f.overlay(t + 0.2, w(24, 3), lambda c, t: _tag(c, t, B0[24] + 0.2, "UMA NOITE"))
    t2 = w(24, 9) - 0.05
    f.shot(t2, B1[25], "room_night", (540, 760, 1.3), (540, 740, 1.4), cast=["lucas"])
    f.overlay(t2, B1[25], lambda c, t: s3.big_phone(c, 540, 640, 0.72, s3.scr_notify, (t - w(24, 12) + 0.1) if
                                                   t >= w(24, 12) - 0.1 else 0))
    f.sound(w(24, 12) - 0.1, "ding", 0.55)
    t = B0[25]
    f.punch(t + 0.1, 0.06)
    f.effect(t + 0.25, "sparkle", 0.9, x=540, y=700, s=1.2, seed=25)
    f.sound(t + 0.25, "sparkle", 0.35)
    # 26 not much: what it buys
    t = B0[26]
    put(luc, t, 540, G + 40, s=1.05, expr="shock", hold=s3.phone_hand(1), **PHONE)
    f.shot(t, B1[26], "room_night", (540, 1050, 1.25), (540, 1040, 1.3), cast=["lucas"])
    f.overlay(t, B1[26], lambda c, t: _buys(c, t, B0[26], w(26, 8)))
    f.effect(t, "glow", B1[26] - t, x=620, y=930, s=1.0)
    # 27 eyes full of tears
    t = B0[27]
    put(luc, t, 540, G + 40, s=1.05, expr="shock", hold=s3.phone_hand(1), **PHONE)
    luc.at(w(27, 9), 0.6, expr="moved")
    f.shot(t, B1[27], "room_night", (540, 1000, 2.6), (540, 985, 3.4), cast=["lucas"])
    f.effect(t, "glow", B1[27] - t, x=620, y=930, s=1.0)

    # ===================================================================== 28-32  he runs to his mother
    t = B0[28]
    put(mae, t, 820, G + 40, s=1.0, expr="neutral", lookx=0.6, flip=1)
    put(luc, t, -250, G + 60, s=1.0, expr="joy", dir=1, hold=s3.phone_hand(1), **PHONE)
    luc.walk(t, t + 1.0, 440, kind="run")
    mae.at(t + 0.7, 0.3, lookx=-0.8, expr="shock")
    luc.at(w(28, 6), 0.3, "back", armR=75, elbR=40, lookx=0.6)
    f.shot(t, B1[28], "kitchen_night", (540, 1060, 1.0), (620, 1040, 1.12), cast=["lucas", "mae"])
    words_sfx((t, "door_open", 0.5), (t + 0.1, "step_tile", 0.45), (t + 0.4, "step_tile", 0.45),
              (t + 0.7, "step_tile", 0.45))
    t = B0[29]
    mae.at(t, 0.3, expr="shock", lookx=-0.6, looky=0.4, lean=-5)
    f.shot(t, B1[29], "kitchen_night", (700, 990, 1.8), (720, 990, 1.9), cast=["lucas", "mae"])
    t = B0[30]
    mae.at(t, 0.3, expr="moved", **dict(armL=60, elbL=110, armR=60, elbR=110), lookx=-0.7, looky=0)
    mae.talk(w(30, 0), B1[30] - 0.15)
    f.shot(t, B1[30], "kitchen_night", (800, 990, 2.3), (810, 985, 2.5), cast=["mae"])
    t = B0[31]
    luc.at(t, 0.3, expr="moved", lookx=0.7)
    f.shot(t, B1[31], "kitchen_night", (520, 1000, 2.0), (520, 990, 2.1), cast=["lucas", "mae"])
    t = B0[32]
    luc.at(t, 0.3, expr="teary", lookx=0.6)
    luc.talk(w(32, 0), w(32, len(WT[32]) - 1) + 0.5)
    luc.at(w(32, 7), 0.3, expr="moved")
    luc.at(w(32, 9), 0.3, "back", expr="happy", armR=95, elbR=30)
    f.shot(t, w(32, 7), "kitchen_night", (470, 995, 2.5), (470, 985, 2.7), cast=["lucas"])
    f.shot(w(32, 7), B1[32], "kitchen_night", (620, 1000, 1.7), (620, 990, 1.9), cast=["lucas", "mae"])
    f.effect(w(32, 10), "sparkle", 0.9, x=480, y=950, s=1.2, seed=32)
    words_sfx((w(32, 10), "sparkle", 0.3))

    # ===================================================================== 33-37  the hug, pull back, the quote
    t = B0[33]
    luc.at(t, 0.45, "ease", x=525, expr="joy", lookx=0.5, hold=None, lean=-7, tilt=-6, **HUG_L)
    mae.at(t, 0.45, "ease", x=675, expr="joy", lookx=-0.5, lean=7, tilt=6, **HUG_R)
    f.shot(t, B1[33], "kitchen_night", (600, 1000, 1.9), (600, 990, 2.05), cast=["lucas", "mae"])
    f.effect(t + 0.4, "hearts", 1.8, x=600, y=760, s=1.2, seed=33)
    words_sfx((t + 0.3, "cloth", 0.5))
    t = B0[34]
    luc.at(t, 0.5, expr="moved")
    mae.at(t + 0.4, 0.5, expr="moved")
    f.shot(t, B1[34], "kitchen_night", (600, 1000, 2.05), (600, 1010, 1.6), cast=["lucas", "mae"])
    f.effect(t, "glow", B1[35] - t, x=600, y=900, s=1.5, color=0xFFD98A)
    t = B0[35]
    luc.at(t, 0.5, expr="joy")
    mae.at(t, 0.5, expr="joy")
    f.shot(t, B1[35], "kitchen_night", (600, 1010, 1.6), (590, 1030, 1.25), cast=["lucas", "mae"])
    f.effect(w(35, 7), "sparkle", 1.0, x=600, y=800, s=1.3, seed=35)
    t = B0[36]
    f.shot(t, END + 1, "kitchen_night", (590, 1030, 1.25), (560, 1080, 0.88), cast=["lucas", "mae"], e="lin")
    f.effect(t, "glow", END - t, x=600, y=900, s=1.6, color=0xFFD98A)
    q1 = ["Às vezes, a primeira", "conquista não é", "chegar ao destino."]
    q2 = q1 + ["É finalmente conseguir", "dar o primeiro passo."]
    f.overlay(t + 0.1, B0[37], lambda c, t: s3.quote(c, q1, min(1.0, (t - B0[36] - 0.1) / 0.5), y=560))
    f.overlay(B0[37], END + 1, lambda c, t: s3.quote(c, q2, 1.0, y=620))
    words_sfx((B0[37] + 0.1, "sparkle", 0.25))

    # ===================================================================== captions (3 words, live word in yellow)
    for b in range(len(WT)):
        words = LINES[b]
        times = WT[b]
        for g0 in range(0, len(words), 3):
            grp = [(words[i].strip('"'), times[i]) for i in range(g0, min(len(words), g0 + 3))]
            t0 = grp[0][1]
            t1 = times[g0 + 3] if g0 + 3 < len(words) else min(B1[b] + 0.1, END)
            f.captions.append([t0, t1, "", "words", grp])
    return f


# ------------------------------------------------------------------------- small drawing helpers
def _pop(t, t0, d=0.3):
    return back_out(min(1.0, max(0.0, (t - t0) / d)))


def _rule(c, t, t0, txt):
    E.draw_caption(c, t, [t0, t0 + 99, txt, "rule"])


def _pow(c, t, t0, txt):
    E.draw_caption(c, t, [t0, t0 + 99, txt, "pow"])


def _name(c, t, t0, txt):
    E.draw_caption(c, t, [t0, t0 + 99, txt, "name"])


def _tag(c, t, t0, txt):
    """Small time label at the top ("ANOS DEPOIS...", "DIA 9")."""
    import skia
    from .gfx import font, fill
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


def _qmarks(c, x, y, k=1.0):
    if k <= 0:
        return
    from .gfx import text
    for (dx, dy, s) in ((-300, 40, 1.0), (300, 0, 1.2), (0, -80, 0.9)):
        text(c, "?", x + dx, y + dy, int(150 * s * k), 0xFFD43B, name="Montserrat-900.ttf", outline=14)


def _backpack(c, x, y):
    """School backpack hanging from the hand at (x, y)."""
    from .gfx import shape, rrect_path, stroke
    c.drawLine(x, y, x, y + 30, stroke(0x2F6FB5, 10))
    shape(c, rrect_path(x - 70, y + 20, 140, 170, 30), 0x3C8FE2, w=6, k=0.15)
    shape(c, rrect_path(x - 48, y + 110, 96, 56, 14), 0x2F6FB5, w=5)


def _bills(c, t, t0):
    s3.bill_paid(c, 330, 520, _pop(t, t0), "CONTA DE LUZ", stamp=max(0.0, t - t0 - 0.35))
    s3.bill_paid(c, 750, 760, _pop(t, t0 + 0.3), "MERCADO", stamp=max(0.0, t - t0 - 0.75))


def _dreamy(c, t):
    import skia
    from .gfx import col
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), H * 0.7,
                                               [col(0xFFFFFF, 0), col(0xFFFFFF, 0), col(0xF3E8FF, 190)],
                                               [0.0, 0.5, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)


def _buys(c, t, t0, t1):
    """'mal dava para comprar algumas coisas': the small amount and what it buys."""
    import skia
    from .gfx import font, fill
    k = _pop(t, t0)
    c.save()
    c.translate(540, 520)
    c.scale(k, k)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-430, -170, 430, 300), 40, 40), fill(0xFFFFFF, 235))
    f = font(84, "Montserrat-900.ttf")
    c.drawString("R$ 12,47", -f.measureText("R$ 12,47") / 2, -40, f, fill(0x2E9E5B))
    c.restore()
    if t >= t1:
        for i, (fn, dx) in enumerate(((lambda c, x, y: sc.bread_loaf(c, x, y, 0.9), -240),
                                      (lambda c, x, y: _milk(c, x, y), 0),
                                      (lambda c, x, y: sc.donut(c, x, y, 0.9, 0xFF8FB1), 240))):
            kk = _pop(t, t1 + 0.18 * i)
            c.save()
            c.translate(540 + dx, 700)
            c.scale(kk * 2.0, kk * 2.0)
            fn(c, 0, 0)
            c.restore()


def _milk(c, x, y):
    from .gfx import shape, rrect_path, poly_path
    shape(c, rrect_path(x - 45, y - 60, 90, 120, 8), 0xFFFFFF, w=5)
    shape(c, poly_path([(x - 45, y - 60), (x, y - 100), (x + 45, y - 60)]), 0x4DABF7, w=5)
    shape(c, rrect_path(x - 30, y - 20, 60, 40, 6), 0x4DABF7, w=0)


# ------------------------------------------------------------------------- music: magic first, then tender
def make_music(path, dur, t_soft):
    sr = 48000
    n = int(dur * sr) + sr
    out = np.zeros(n, np.float32)
    rs = np.random.RandomState(3)

    def note(f0, t0, d, g=0.2, kind="bell"):
        i0 = int(t0 * sr)
        m = min(int(d * sr), n - i0)
        if m <= 0:
            return
        tt = np.arange(m) / sr
        if kind == "bell":
            x = np.sin(2 * np.pi * f0 * tt) + 0.35 * np.sin(2 * np.pi * f0 * 2.01 * tt) + 0.12 * np.sin(
                2 * np.pi * f0 * 3.0 * tt)
            env = np.minimum(1, tt / 0.004) * np.exp(-tt * 4.5)
        elif kind == "piano":
            x = np.sin(2 * np.pi * f0 * tt) + 0.4 * np.sin(2 * np.pi * f0 * 2 * tt) + 0.15 * np.sin(
                2 * np.pi * f0 * 3 * tt) + 0.5 * np.sin(2 * np.pi * f0 * 1.003 * tt)
            env = np.minimum(1, tt / 0.006) * np.exp(-tt * 1.6)
        elif kind == "pad":
            x = sum(np.sin(2 * np.pi * f0 * r * tt + k) for k, r in enumerate((1, 1.004, 0.996, 2.0)))
            env = np.minimum(1, tt / 0.8) * np.minimum(1, (d - tt) / 0.8)
        else:                                       # bass
            x = np.sin(2 * np.pi * f0 * tt) + 0.2 * np.sin(2 * np.pi * f0 * 2 * tt)
            env = np.minimum(1, tt / 0.01) * np.exp(-tt * 2.5)
        out[i0:i0 + m] += (g * x * env).astype(np.float32)

    hz = lambda m: 440 * 2 ** ((m - 69) / 12)  # noqa: E731
    # A: 104 bpm, C G Am F, celesta arpeggios + bass + shaker
    beat = 60 / 104
    chords = [(60, 64, 67, 72), (55, 59, 62, 67), (57, 60, 64, 69), (53, 57, 60, 65)]
    t, bar = 0.0, 0
    while t < t_soft + 2:
        ch_ = chords[bar % 4]
        for k in range(8):
            note(hz(ch_[(0, 1, 2, 3, 2, 1, 2, 3)[k]] + 12), t + k * beat / 2, 0.8, 0.09, "bell")
            if k % 2 == 0:
                i0 = int((t + k * beat / 2 + beat / 4) * sr)
                m = int(0.06 * sr)
                if i0 + m < n:
                    out[i0:i0 + m] += (rs.randn(m) * 0.015 * np.exp(-np.arange(m) / (0.015 * sr))).astype(np.float32)
        note(hz(ch_[0] - 24), t, beat * 2, 0.16, "bass")
        note(hz(ch_[0] - 24), t + beat * 2, beat * 2, 0.13, "bass")
        if bar % 2 == 1:
            note(hz(ch_[3] + 24), t + beat * 3.5, 1.2, 0.05, "bell")
        t += beat * 4
        bar += 1
    a_end = int((t_soft + 2) * sr)
    fade = np.ones(n, np.float32)
    i0 = int(t_soft * sr)
    fade[i0:a_end] = np.linspace(1, 0, a_end - i0)
    fade[a_end:] = 0
    out *= fade
    # B: 70 bpm, Am F C G, soft piano + pad
    soft = np.zeros(n, np.float32)
    keep, out = out, soft
    beat = 60 / 70
    chords = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
    t, bar = t_soft - 1.0, 0
    while t < dur:
        ch_ = chords[bar % 4]
        note(hz(ch_[0] - 12), t, beat * 4.2, 0.05, "pad")
        note(hz(ch_[1]), t, beat * 4.2, 0.035, "pad")
        for k, (m_, d_) in enumerate(((0, 0), (1, 1), (2, 2), (1, 3))):
            note(hz(ch_[m_] + 12), t + d_ * beat, 2.4, 0.07, "piano")
        note(hz(ch_[0] - 12), t, beat * 4, 0.07, "piano")
        t += beat * 4
        bar += 1
    note(hz(60), dur - 3.5, 3.4, 0.05, "pad")
    out = keep + soft
    out /= max(1e-6, np.abs(out).max()) / 0.6
    wv = wave.open(path, "w")
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr)
    wv.writeframes((out[:int(dur * sr)] * 32767).astype(np.int16).tobytes()); wv.close()


# ------------------------------------------------------------------------- check sheets + main
def check(film):
    import skia
    from .engine import draw_frame
    from PIL import Image
    tiles = []
    for b in range(len(B0)):
        for u in (0.1, 0.4, 0.7, 0.95):
            t = B0[b] + (B1[b] - B0[b]) * u
            surf = skia.Surface(W, H)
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
    os.makedirs(os.path.join(CLIP, "audio"), exist_ok=True)
    if "--check" in sys.argv:
        check(film)
        return
    fdir = os.path.join(CLIP, "frames")
    if os.path.isdir(fdir):
        for x in os.listdir(fdir):
            os.remove(os.path.join(fdir, x))
    t0 = time.time()
    n = render(film, fdir)
    print("drew %d frames in %.0fs" % (n, time.time() - t0), flush=True)
    sys.path.insert(0, os.path.join(ROOT, "bounce", "tools"))
    import post
    json.dump(TM, open(os.path.join(CLIP, "timings.json"), "w"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(SRC, "audio", "vo.wav"),
                    os.path.join(CLIP, "audio", "vo.wav")], check=True)
    make_music(os.path.join(CLIP, "audio", "music.wav"), film.duration, B0[17])
    json.dump(sorted(s for s in film.sfx if s[2] > 0), open(os.path.join(CLIP, "sfx.json"), "w"))
    env = dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "20"))
    subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % film.duration], cwd=CLIP,
                   check=True, env=env)
    silent = os.path.join(CLIP, "silent.mp4")
    post.encode(fdir, silent, film.fps)
    out = os.path.join(CLIP, "out.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(CLIP, "audio", "final_audio.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("done ->", out, "total %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
