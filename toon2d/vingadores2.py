"""'Os Vingadores: o único sem poderes', the 2-minute cut. Same characters, sets, props, effects and music
generator as the long version (toon2d.vingadores / heroes / library); new script and staging.

python -m toon2d.vingadores2_voice    lay out the narration -> bounce/clips/vingadores2/audio/vo.wav + timings.json
python -m toon2d.vingadores2 --check  4 frames per line -> bounce/clips/vingadores2/check_*.jpg
python -m toon2d.vingadores2          full render -> bounce/clips/vingadores2/out.mp4
"""
import json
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
from . import scenes3 as s3
from . import vingadores as V
from .engine import Film, render, W
from .gfx import font, fill, stroke
from .library import CROWD
from .vingadores import (REST, ARMS_UP, FISTS, POINT, SHRUG, THINK, FLEX, FLY, SHIELD, MALLET, MALLET_UP, DUMB,
                         wide, med, close, xclose, push, rule, pow_, name, tag, card, stamp_ui, dark_ui)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "vingadores2")
G = H.G

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END = TM["duration"]
LN = TM["lines"]
D0 = TM["destino"]            # Destino's recording starts here
END0 = TM["ending"]          # hard cut to the real Destino
BLACK = TM["black"]           # hard cut to black


def _k(i, key):
    if isinstance(key, int):
        return key if key >= 0 else len(LN[i]["words"]) + key
    for k, (w_, s_, e_) in enumerate(LN[i]["words"]):
        if w_.lower().strip('.,!?…":') == key:
            return k
    raise KeyError((i, key))


def w(i, key=0):
    return LN[i]["words"][_k(i, key)][1]


def we(i, key=-1):
    return LN[i]["words"][_k(i, key)][2]


B0 = [0.0] + [w(i) - 0.1 for i in range(1, len(LN))]
B1 = B0[1:] + [END]


def black_end(t0):
    """Hard cut to black, then a small FIM."""
    def fn(c, t):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))
        if t > t0 + 0.25:
            f = font(90, "Montserrat-900.ttf")
            a = int(min(1.0, (t - t0 - 0.25) / 0.2) * 230)
            c.drawString("FIM", 540 - f.measureText("FIM") / 2, 990, f, fill(0xFFFFFF, a))
    return (t0, END + 1, fn)


def build():
    f = Film(END, fps=30)
    L = H.looks()
    A = {n: f.actor(n, L[n], x=-3000, y=G) for n in ["lucas", "mae"] + CROWD + H.HEROES + ["destino"]}
    luc, cap, fer, tho, hul, des = (A[k] for k in ("lucas", "capitao", "ferro", "thor", "hulk", "destino"))
    for a in (tho, des):
        a.at(0, END, "lin", cape=END * 3.0)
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

    def cheer(a, t0, t1, ph=0.0, jump=34):
        t, k = t0 + ph, 0
        while t < t1 - 0.1:
            a.at(t, 0.15, "out", jump=(jump if k % 2 == 0 else 0), **ARMS_UP)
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

    def heroes_line(t, xs=(180, 420, 660, 900), y=G + 20, s=0.9, **kw):
        for n, x in zip(H.HEROES, xs):
            put(A[n], t, x, y, s=s, **dict(dict(capitao=SHIELD, thor=MALLET, ferro=FISTS, hulk=FLEX)[n], **kw))

    mach = f.prop("machine", H.machine, x=820, y=G, s=0.85, on=0.0, broken=0.0, open_=0.0, clock=0.0, z=-50)
    mach.at(0, END, "lin", clock=END)
    plk = f.prop("plank", H.plank, x=-3000, y=G, rot=-80)
    spi = f.prop("spider", H.spider, x=-3000, y=G, s=1.0, wiggle=0.0, smug=1.0)
    spi.at(0, END, "lin", wiggle=END)
    inv = f.prop("invisible", H.invisible, x=-3000, y=G + 40, s=1.0, k=1.0)
    rcx = f.prop("cross", H.red_cross, x=-3000, y=700, s=1.0, z=-900)
    shp = f.prop("shield", H.shield, x=-3000, y=G, s=0.9)

    # ===================================================================== 1. the only normal one (hook)
    t = 0.0                                                          # the whole town using powers
    crowd_at(t, [(60, G + 60, 0.9), (300, G + 110, 0.95), (780, G + 100, 0.95), (1020, G + 60, 0.9),
                 (-180, G + 80, 0.9), (1240, G + 80, 0.9), (540, G + 160, 1.0), (180, G + 170, 1.0)])
    fly(A["e2"], t, 2.2, -500, 700, 1600, 520, s=0.75)
    fly(A["e6"], t, 2.6, 1700, 420, -400, 600, s=0.6)
    put(A["e1"], t, 120, G + 80, s=0.95, expr="joy", armR=120, elbR=20)
    put(A["e3"], t, 960, G + 80, s=0.95, expr="joy", armL=120, elbL=20)
    for i, n in enumerate(["e4", "e5", "e7", "e8"]):
        cheer(A[n], t + 0.1 + 0.06 * i, w(0, "tinha"))
    sh(t, w(0, "tinha"), "city", (540, 1000, 1.0), (540, 1060, 1.15), cast=CROWD)
    f.effect(0.0, "speed", 0.8)
    f.effect(0.1, "fire", w(0, "tinha"), x=230, y=1060, s=1.0)
    f.effect(0.2, "zap", w(0, "tinha") - 0.2, x=850, y=1060, s=1.0, seed=2)
    f.effect(0.5, "sparkle", 1.0, x=540, y=760, s=1.6)
    bang(0.05, 0.12)
    ui(rule(0.15, w(0, "voava"), "NESSA CIDADE, TODO MUNDO TEM SUPERPODER."))
    sfx((0.0, "whoosh", 0.9), (0.1, "zap", 0.5), (0.4, "sparkle", 0.5), (1.2, "whoosh", 0.5))
    t = w(0, "tinha") - 0.05                                         # people who fly
    for k, (n, y0, s_) in enumerate((("e5", 1100, 0.85), ("e8", 800, 0.7), ("e3", 1350, 0.95))):
        fly(A[n], t + 0.12 * k, w(0, "soltava") + 0.3, -300 - 200 * k, y0, 1500, y0 - 120, s=s_)
    sh(t, w(0, "soltava") - 0.05, "sky", (540, 1050, 0.85), (600, 1000, 0.95), cast=["e5", "e8", "e3"])
    f.effect(t, "speed", w(0, "soltava") - t)
    sfx((t, "whoosh", 0.6))
    t = w(0, "soltava") - 0.05                                       # people who shoot lightning
    put(A["e1"], t, 300, G + 40, s=1.0, expr="smug", armR=95, elbR=-30)
    put(A["e6"], t, 780, G + 40, s=1.0, expr="joy", armL=95, elbL=-30)
    sh(t, w(0, "até") - 0.05, "street", (540, 1140, 1.25), (540, 1120, 1.4), cast=["e1", "e6"])
    f.effect(t + 0.1, "beam", w(0, "até") - t, x=400, y=1080, x2=680, y2=1080, s=0.8)
    f.effect(t + 0.1, "zap", w(0, "até") - t, x=540, y=1080, s=1.2, seed=4, n=6)
    sfx((t + 0.1, "zap", 0.7))
    t = w(0, "até") - 0.05                                           # ...and invisible people
    put(A["e4"], t, 240, G + 40, s=1.0, expr="shock", lookx=1)
    put(A["e7"], t, 840, G + 40, s=1.0, expr="happy", lookx=-1, armL=150, elbL=30)
    inv.at(t, 0, x=540, y=G + 40, s=1.0, k=1.0)
    inv.at(t + 0.3, 0.6, "out", x=560)
    sh(t, B1[0], "street", (540, 1120, 1.2), (540, 1100, 1.3), cast=["e4", "e7"], props=["invisible"])
    f.effect(t + 0.2, "sparkle", 1.2, x=540, y=1000, s=1.3, seed=5, color=0xBFE6FF)
    ui(tag(w(0, "invisível"), B1[0], "INVISÍVEL"))
    sfx((t + 0.2, "sparkle", 0.5))
    inv.at(B1[0], 0, x=-3000)

    t = B0[1]                                                        # ...one citizen completely different
    crowd_at(t, [(-120, G + 60, 0.85), (140, G + 110, 0.9), (380, G + 60, 0.85), (700, G + 60, 0.85),
                 (940, G + 110, 0.9), (1200, G + 60, 0.85), (1450, G + 100, 0.9), (-380, G + 100, 0.9)])
    for i, n in enumerate(CROWD):
        A[n].at(t, 0, expr="joy")
        cheer(A[n], t + 0.05 * i, w(1, "lucas"))
    fly(A["e2"], t, B1[1], -500, 650, 1700, 560, s=0.6)
    put(luc, t, 560, G + 140, s=1.0, expr="smile")
    sh(t, w(1, "completamente") - 0.05, "city", (540, 1050, 0.8), (540, 1050, 0.9), cast=CROWD + ["lucas"])
    t2 = w(1, "completamente") - 0.05
    sh(t2, w(1, "lucas") - 0.05, "city", (560, 1250, 1.1), (560, 1190, 1.6), cast=CROWD + ["lucas"], e="out")
    t3 = w(1, "lucas") - 0.05
    put(luc, t3, 540, G, expr="happy", armR=150, elbR=30)
    sh(t3, B1[1], "city", close(540), xclose(540), cast=["lucas"])
    ui(name(w(1, "lucas"), B1[1], "LUCAS"))
    sfx((t2, "whoosh", 0.4), (w(1, "lucas"), "ding", 0.5))

    t = B0[2]                                                        # nothing at all
    put(luc, t, 540, G + 20, expr="neutral", **SHRUG)
    sh(t, w(2, "nem") - 0.05, "street", med(540), close(540), cast=["lucas"])
    ui(pow_(w(2, "absolutamente"), w(2, "nem") - 0.05, "PODER: NENHUM"))
    sfx((w(2, "nada"), "sad", 0.5))
    t = w(2, "nem") - 0.05                                           # not even a discount power
    put(luc, t, 540, G, expr="worried", hold=s3.coin, armR=70, elbR=50)
    sh(t, we(2) + 0.1, "street", close(540), push(close(540)), cast=["lucas"])
    ui(tag(w(2, "desconto"), we(2) + 0.1, "NEM 1% DE DESCONTO"))
    sfx((w(2, "desconto"), "ui_error", 0.5))
    t = we(2) + 0.1                                                  # copies the flyer: jumps, face-plants
    put(A["e5"], t, 860, G + 20, s=0.95, expr="joy", armL=150, elbL=20, armR=150, elbR=20)
    A["e5"].at(t + 0.1, 1.2, y=G - 260)
    put(luc, t, 380, G + 40, expr="effort", **dict(armL=150, elbL=10, armR=150, elbR=10))
    luc.at(t + 0.3, 0.3, "out", jump=160, lean=30)
    luc.at(t + 0.65, 0.22, "ease", jump=0, lean=88, squash=0.85, expr="dizzy", y=G + 60)
    sh(t, t + 1.2, "street", (580, 1120, 1.05), (580, 1120, 1.12), cast=["lucas", "e5"])
    f.effect(t + 0.87, "dust", 0.6, x=470, y=G + 60, s=0.7)
    bang(t + 0.87, 0.1, 18)
    sfx((t + 0.2, "boing", 0.5), (t + 0.85, "bodyfall", 0.9))
    t = we(2) + 1.3                                                  # the crowd laughs
    crowd_at(t, [(120, G + 40, 0.95), (420, G + 60, 0.95), (700, G + 60, 0.95), (960, G + 40, 0.95)],
             names=["e1", "e3", "e6", "e8"], expr="joy")
    for n in ("e1", "e3", "e6", "e8"):
        cheer(A[n], t, w(3, "até"), jump=14)
    put(luc, t, 540, G + 160, expr="dizzy", lean=88, squash=0.85)
    sh(t, w(3, "até") - 0.05, "street", (540, 1150, 0.95), (540, 1150, 1.0), cast=["e1", "e3", "e6", "e8", "lucas"])
    sfx((t, "laugh_crowd", 0.45))
    t = w(3, "até") - 0.05                                           # asks a lightning bolt to hit him
    put(luc, t, 540, G, expr="happy", **ARMS_UP)
    sh(t, B1[3], "city_dark", med(540), push(med(540)), cast=["lucas"])
    ui(tag(w(3, "raio"), B1[3], "ME ACERTA, RAIO!"))
    tb = B1[3] - 0.45                                                # ...and it does
    f.effect(tb, "beam", 0.6, x=500, y=-500, x2=540, y2=G - 520, s=1.3)
    f.effect(tb + 0.05, "flash", 0.5)
    f.effect(tb + 0.05, "zap", 1.0, x=540, y=G - 480, s=1.6, seed=7)
    luc.at(tb + 0.05, 0.05, expr="shock", shake=1.0)
    bang(tb + 0.05, 0.16, 24)
    sfx((tb, "zap", 1.0), (tb + 0.05, "boom", 0.7))
    t = B0[4]                                                        # burned eyebrow
    put(luc, t, 540, G, expr="dizzy", **ARMS_UP)
    luc.at(t + 0.6, 0.3, armL=8, armR=8, elbL=10, elbR=10)
    sh(t, w(4, "mas") - 0.05, "city_dark", med(540), cast=["lucas"])
    f.effect(t, "smoke", B1[4] - t, x=540, y=G - 520, s=0.5)
    t2 = w(4, "mas") - 0.05
    put(luc, t2, 540, G, expr="worried", armR=150, elbR=140)
    sh(t2, B1[4], "city_dark", xclose(540), push(xclose(540)), cast=["lucas"])
    f.effect(t2, "smoke", B1[4] - t2, x=560, y=G - 470, s=0.25)
    ui(tag(w(4, "sobrancelha"), B1[4], "SOBRANCELHA: QUEIMADA"))
    sfx((w(4, "sobrancelha"), "pop", 0.5))

    # ===================================================================== 2. trying everything
    t = B0[5]
    put(luc, t, 540, G, expr="angry", **FISTS)
    sh(t, w(5, "treinava") - 0.05, "room", med(540), close(540), cast=["lucas"])
    t = w(5, "treinava") - 0.05                                      # training
    put(luc, t, 540, G + 40, expr="effort", hold=H.hold_dumbbell, armR=40, elbR=140, shake=0.3)
    for k in range(3):
        luc.at(t + 0.1 + k * 0.4, 0.2, elbR=40)
        luc.at(t + 0.3 + k * 0.4, 0.2, elbR=140)
    sh(t, w(5, "fazia") - 0.05, "gym", med(540), push(med(540)), cast=["lucas"])
    ui(tag(t, w(5, "fazia") - 0.05, "TODO DIA"))
    sfx((t + 0.2, "metal", 0.4))
    t = w(5, "fazia") - 0.05                                         # poses
    put(luc, t, 540, G, expr="proud", **FLEX)
    luc.at(t + 0.35, 0.15, expr="smug", **ARMS_UP)
    sh(t, w(5, "gritava") - 0.05, "room", close(540), push(close(540)), cast=["lucas"])
    sfx((t, "pop", 0.4), (t + 0.35, "pop", 0.4))
    t = w(5, "gritava") - 0.05                                       # shouting magic words, nothing comes out
    put(luc, t, 540, G, expr="effort", armL=90, elbL=0, armR=90, elbR=0, shake=0.5)
    sh(t, w(5, "até") - 0.05, "room", med(540), push(med(540)), cast=["lucas"])
    ui(tag(t + 0.1, w(5, "até") - 0.05, "SHAZAAAM!"))
    f.effect(t + 0.6, "smoke", 0.7, x=560, y=G - 300, s=0.2)
    sfx((t + 0.1, "rise", 0.4), (t + 0.7, "pop", 0.3))
    t = w(5, "até") - 0.05                                           # the radioactive spider
    put(luc, t, 360, G, expr="smug", lookx=1)
    spi.at(t, 0, x=760, y=G - 300, s=1.1, smug=1.0)
    sh(t, B1[5], "room", (560, G - 330, 1.45), (560, G - 330, 1.55), cast=["lucas"], props=["spider"])
    ui(tag(w(5, "aranha"), B1[5], "ARANHA RADIOATIVA"))
    sfx((w(5, "aranha"), "zap", 0.4))
    t = B0[6]                                                        # bites it
    spi.at(t, 0, x=-3000)
    put(luc, t, 540, G, expr="effort", hold=H.hold_spider, armR=140, elbR=150)
    luc.at(w(6, "nada"), 0.1, expr="shock", shake=1.0)
    sh(t, we(6) + 0.1, "room", close(540), xclose(540), cast=["lucas"])
    f.effect(w(6, "nada"), "zap", 0.6, x=540, y=G - 420, s=0.8, seed=3, color=0x7CFF6B)
    bang(w(6, "nada"), 0.1, 14)
    sfx((w(6, "nada"), "punch", 0.6), (w(6, "nada") + 0.05, "zap", 0.5))
    t = we(6) + 0.1                                                  # runs off, desperate
    put(luc, t, 600, G + 40, expr="cry", flip=-1, shake=0.4, **ARMS_UP)
    luc.walk(t, B0[7] + 0.3, -400, kind="run")
    sh(t, B0[7], "street", (500, 1120, 1.0), (460, 1120, 1.05), cast=["lucas"])
    sfx((t, "whoosh", 0.6), (t + 0.1, "fiiiu", 0.4))
    t = B0[7]                                                        # the spider is fine
    spi.at(t, 0, x=540, y=G - 200, s=1.6, smug=1.0)
    sh(t, w(7, "lucas") - 0.05, "room", (540, G - 260, 1.6), (540, G - 260, 1.7), props=["spider"])
    sfx((t + 0.1, "ding", 0.4))
    t = w(7, "lucas") - 0.05                                         # Lucas needs a doctor
    spi.at(t, 0, x=-3000)
    rcx.at(t, 0, x=830, y=G - 520, s=0.9)
    put(luc, t, 420, G, expr="cry", tilt=-6, armR=150, elbR=140, squash=0.95)
    sh(t, B1[7], "bedroom", (540, 1180, 1.2), (520, 1150, 1.32), cast=["lucas"], props=["cross"])
    f.effect(t + 0.1, "smoke", B1[7] - t, x=440, y=G - 470, s=0.2)
    ui(tag(w(7, "atendimento"), B1[7], "PRONTO-SOCORRO"))
    sfx((t, "beep", 0.4), (t + 0.5, "beep", 0.4), (t + 1.0, "beep", 0.4))
    rcx.at(B1[7], 0, x=-3000)

    # ===================================================================== 3. the Avengers
    t = B0[8]
    heroes_line(t, y=G - 1400, expr="proud")
    for k, n in enumerate(H.HEROES):
        A[n].at(t + 0.05 * k, 0.3, "out", y=G + 20, squash=0.8)
        A[n].at(t + 0.35 + 0.05 * k, 0.2, squash=1.0)
    sh(t, B1[8], "hq", wide(), push(wide(), 1.08), cast=H.HEROES)
    bang(t + 0.35, 0.14, 22)
    f.effect(t + 0.35, "dust", 0.8, x=540, y=G, s=2.0)
    f.effect(t + 0.4, "rays", B1[8] - t, x=540, y=1000)
    ui(pow_(w(8, "vingadores"), B1[8], "OS VINGADORES!"))
    sfx((t + 0.3, "boom", 0.9), (t + 0.4, "sparkle", 0.4))
    t = B0[9]
    put(cap, t, 540, G, expr="proud", **dict(SHIELD, armL=150, elbL=10))
    say(cap, 9)
    sh(t, B1[9], "hq", close(540), push(close(540)), cast=["capitao"])
    ui(card(t, B1[9], "CAPITÃO BRASIL", 0x2FA84F))
    sfx((t, "pop", 0.5))
    t = B0[10]
    put(fer, t, 540, G, expr="worried", power=0.1, armR=150, elbR=30)
    say(fer, 10)
    sh(t, B1[10], "hq", close(540), push(close(540)), cast=["ferro"])
    ui(card(t, B1[10], "HOMEM DE FERRO VELHO", 0xB0602E),
       (t + 0.2, B1[10], lambda c, tt, t0=t + 0.2: H.battery(c, 540, 600, 1, tt - t0, V._pop(tt, t0))))
    sfx((t, "pop", 0.5), (t + 0.2, "beep", 0.6))
    t = B0[11]
    put(tho, t, 540, G, expr="proud", **MALLET_UP)
    say(tho, 11)
    sh(t, w(11, "e") - 0.05, "hq", med(540), close(540), cast=["thor"])
    f.effect(w(11, "trovões"), "beam", 0.5, x=600, y=-400, x2=640, y2=780, s=1.0)
    f.effect(w(11, "trovões") + 0.1, "zap", 1.0, x=640, y=780, s=1.4, seed=3)
    bang(w(11, "trovões") + 0.1, 0.1, 16)
    t2 = w(11, "e") - 0.05
    put(tho, t2, 540, G, expr="joy", **MALLET)
    sh(t2, B1[11], "hq", close(540), push(close(540)), cast=["thor"])
    ui(card(t, w(11, "promoção") - 0.05, "THOR DE FEIRA", 0xD63A3A), tag(w(11, "promoção"), B1[11], "PROMOÇÃO: R$9,99"))
    sfx((t, "pop", 0.5), (w(11, "trovões"), "zap", 0.8), (w(11, "promoção"), "ding", 0.5))
    t = B0[12]
    put(hul, t, 540, G, expr="angry", **FLEX)
    say(hul, 12)
    hul.at(w(12, 4), 0.2, expr="worried", **dict(DUMB, armL=95, elbL=-100))
    sh(t, w(12, 4) - 0.05, "gym", med(540, 1.05), close(540, 1.05), cast=["hulk"])
    t2 = w(12, 4) - 0.05
    sh(t2, B1[12], "gym", (540, G - 470, 2.0), (540, G - 470, 2.15), cast=["hulk"])
    ui(card(t, B1[12], "HULK DE ACADEMIA", 0x7BC043))
    bang(w(12, "massa"), 0.08)
    sfx((t, "pop", 0.5), (w(12, "massa"), "metal_heavy", 0.4))

    # ===================================================================== 4. rejected
    t = B0[13]
    put(luc, t, -250, G + 80, expr="proud")
    luc.walk(t, we(13) - 0.2, 330)
    heroes_line(t, xs=(560, 700, 840, 980), y=G - 40, s=0.8, expr="neutral")
    sh(t, B1[13], "hq", wide(560, 0.9), wide(580, 0.95), cast=["lucas"] + H.HEROES)
    say(luc, 13)
    t = B0[14]
    put(cap, t, 540, G, expr="neutral", **dict(SHIELD, armL=40, elbL=-110))
    say(cap, 14)
    sh(t, B1[14], "hq", close(540), cast=["capitao"])
    t = B0[15]
    put(luc, t, 540, G, expr="worried", **SHRUG)
    luc.at(w(15, "mas"), 0.2, expr="happy", **FISTS)
    say(luc, 15)
    sh(t, we(15) + 0.1, "hq", med(540), close(540), cast=["lucas"])
    t = we(15) + 0.1                                                 # the heroes laugh
    heroes_line(t, xs=(210, 430, 650, 870), y=G - 40, s=0.85, expr="joy")
    for n in H.HEROES:
        cheer(A[n], t, B0[16] + 0.1, jump=12)
    sh(t, B0[16] + 0.1, "hq", (540, 1100, 1.0), (540, 1080, 1.08), cast=H.HEROES)
    sfx((t, "laugh_crowd", 0.35))
    t = B0[16] + 0.1
    put(fer, t, 380, G, expr="joy", **POINT)
    put(luc, t, 780, G, expr="sad")
    say(fer, 16)
    sh(t, B1[16], "hq", (560, 1150, 1.15), (560, 1150, 1.22), cast=["ferro", "lucas"])
    ui(tag(w(16, "pacote"), B1[16], "PACOTE BÁSICO: NÃO INCLUSO"))
    t = B0[17]
    put(luc, t, 540, G, expr="shock")
    sh(t, w(17, "até") - 0.05, "hq", med(540), push(med(540)), cast=["lucas"])
    ui(stamp_ui(w(17, "rejeitado"), w(17, "até") - 0.05, "REJEITADO"))
    bang(w(17, "rejeitado") + 0.08, 0.12, 16)
    sfx((w(17, "rejeitado") + 0.08, "punch", 0.9))
    t = w(17, "até") - 0.05                                          # even the sign-up system says no
    put(luc, t, 540, G + 40, expr="teary", hold=s3.phone_hand(1), armR=40, elbR=100)
    sh(t, we(17) + 0.1, "street_dusk", med(540), close(540), cast=["lucas"])
    ui(tag(w(17, "recusou"), we(17) + 0.1, "CADASTRO RECUSADO"))
    sfx((w(17, "recusou"), "ui_error", 0.7), (w(17, "superpoder"), "sad", 0.4))

    # ===================================================================== 5. the stranger arrives (silent)
    t = we(17) + 0.1                                                 # the sky darkens, the structure rises
    sh(t, t + 0.8, "city_dark", (540, 900, 0.7), (540, 950, 0.8))
    f.effect(t + 0.1, "zap", 0.8, x=200, y=300, s=1.8, seed=4)
    f.effect(t + 0.1, "smoke", 1.0, x=540, y=1200, s=1.6)
    sfx((t, "boom", 0.6), (t + 0.1, "zap", 0.5))
    t += 0.8
    mach.at(t, 0, x=540, y=G + 900, s=1.8, on=0.4, z=-900)
    mach.at(t, 1.0, "out", y=G + 120)
    sh(t, t + 1.0, "city_dark", (540, 800, 0.6), (540, 760, 0.66), props=["machine"])
    f.effect(t, "dust", 1.0, x=540, y=G, s=2.5)
    f.shake(t, 1.0, 12)
    sfx((t, "rise", 0.7), (t + 0.8, "metal_heavy", 0.6))
    t += 1.0                                                         # Destino emerges from the smoke
    put(des, t, 540, G, s=1.0, glare=0.0, expr="angry")
    des.at(t + 0.2, 0.8, glare=1.0)
    sh(t, B1[17], "lair", med(540, 1.12), push(med(540, 1.12), 1.1), cast=["destino"], e="lin")
    f.effect(t, "smoke", 2.0, x=540, y=G - 100, s=1.4)
    ui(dark_ui(t, B1[17], 90))
    sfx((t + 0.2, "rise", 0.6))
    t = B0[18]
    put(cap, t, 540, G, expr="angry", **dict(SHIELD, **POINT))
    say(cap, 18)
    sh(t, B1[18], "city_dark", close(540), push(close(540)), cast=["capitao"])
    t = B0[19]
    put(fer, t, 540, G, expr="smug", armR=95, elbR=0)
    say(fer, 19)
    sh(t, w(19, "parece") - 0.05, "city_dark", close(540), push(close(540)), cast=["ferro"])
    t2 = w(19, "parece") - 0.05
    put(des, t2, 540, G, glare=1.0, expr="angry")
    sh(t2, B1[19], "lair", (540, G - 300, 1.2), (540, G - 360, 1.6), cast=["destino"], e="lin")
    ui(tag(w(19, "ferro-velho"), B1[19], "FERRO-VELHO MEDIEVAL"))
    sfx((w(19, "ferro-velho"), "metal", 0.4))
    t = B0[20]
    put(tho, t, 540, G, expr="smug", **dict(MALLET, **POINT))
    say(tho, 20)
    sh(t, B1[20], "city_dark", med(540), close(540), cast=["thor"])
    t = B0[21]
    put(hul, t, 540, G, expr="angry", **FISTS)
    say(hul, 21)
    sh(t, B1[21] - 0.85, "city_dark", (540, G - 470, 2.0), (540, G - 470, 2.15), cast=["hulk"])
    t = B1[21] - 0.85                                                # Destino doesn't move. Doesn't answer.
    put(des, t, 540, G, glare=1.0, expr="angry")
    sh(t, B1[21], "lair", xclose(540, 1.12), push(xclose(540, 1.12), 1.05), cast=["destino"], e="lin")
    sfx((t, "crickets", 0.35))
    t = B0[22]
    put(cap, t, 540, G, expr="angry", hold=H.hold_shield, armR=160, elbR=0)
    say(cap, 22)
    sh(t, w(22, "vamos") - 0.05, "city_dark", close(540), push(close(540)), cast=["capitao"])
    t2 = w(22, "vamos") - 0.05
    heroes_line(t2, xs=(540, 280, 800, 1060), y=G + 20, s=0.9, expr="angry")
    sh(t2, we(22) + 0.1, "city_dark", wide(600, 0.85), wide(600, 0.95), cast=H.HEROES)
    f.effect(t2, "rays", B1[22] - t2, x=540, y=900)
    sfx((t2, "whoosh", 0.5))

    # ===================================================================== 6. the Avengers humiliated
    t = we(22) + 0.1                                                 # the charge
    for k, (n, x) in enumerate(zip(H.HEROES, (-100, -300, -500, -700))):
        put(A[n], t, x, G + 20 + 30 * k, s=0.9, expr="angry", flip=1)
        A[n].walk(t, t + 0.9, 260 + 120 * k, kind="run")
    put(des, t, 900, G, s=1.0, glare=1.0, expr="angry", flip=-1)
    des.at(t + 0.55, 0.2, armL=150, elbL=0, armR=150, elbR=0)
    sh(t, t + 0.9, "city_dark", (520, 1100, 0.85), (560, 1100, 0.92), cast=H.HEROES + ["destino"])
    sfx((t, "whoosh", 0.7), (t + 0.3, "whoosh", 0.5))
    t += 0.9                                                         # the energy wave: everyone thrown
    for k, n in enumerate(H.HEROES):
        A[n].at(t, 0.35, "out", x=-60 + 170 * k, y=G - 260, lean=-50, expr="shock")
        A[n].at(t + 0.35, 0.3, "ease", y=G + 40 + 25 * k, lean=-85, squash=0.85, expr="dizzy")
    sh(t, B0[23], "city_dark", (540, 1100, 0.85), (540, 1100, 0.9),
       cast=H.HEROES + ["destino"])
    f.effect(t, "wave", 0.9, x=900, y=G - 420, s=0.8)
    f.effect(t, "flash", 0.5)
    f.effect(t + 0.05, "zap", 0.9, x=900, y=G - 600, s=1.6, seed=11, color=0xB8FFB0)
    bang(t, 0.16, 26)
    bang(t + 0.65, 0.08, 14)
    sfx((t, "boom", 1.0), (t, "zap", 0.7), (t + 0.65, "bodyfall", 0.9), (t + 0.7, "bodyfall", 0.7),
        (t + 0.8, "powerdown", 0.7))
    t = B0[23]                                                       # Capitão: shield too heavy now
    put(cap, t, 540, G + 40, expr="shock", power=0.0, squash=0.9, lean=-8, **SHIELD)
    cap.at(t + 0.4, 0.4, hold=None, armR=10, elbR=0)
    shp.at(t + 0.4, 0, x=620, y=G - 200, s=0.9)
    shp.at(t + 0.45, 0.35, "back", y=G + 60)
    say(cap, 23)
    sh(t, B1[23], "city_dark", med(540), push(med(540)), cast=["capitao"], props=["shield"])
    f.effect(t, "drain", 1.2, x=540, y=1150, x2=540, y2=-300, s=1.0)
    sfx((t + 0.8, "metal_heavy", 0.7))
    shp.at(B1[23], 0, x=-3000)
    t = B0[24]
    put(fer, t, 540, G + 40, expr="shock", power=1.0, squash=0.9, lean=-6)
    fer.at(t + 0.2, 0.5, power=0.0, expr="cry")
    say(fer, 24)
    sh(t, B1[24], "city_dark", close(540), push(close(540)), cast=["ferro"])
    f.effect(t + 0.5, "smoke", B1[24] - t, x=540, y=880, s=0.4)
    sfx((t + 0.2, "powerdown", 0.7))
    t = B0[25]
    put(tho, t, 540, G + 40, expr="cry", power=0.0, hold=H.hold_mallet_down, armR=30, elbR=30, squash=0.92)
    say(tho, 25)
    sh(t, B1[25], "city_dark", close(540), push(close(540)), cast=["thor"])
    ui(stamp_ui(w(25, "cancelado"), B1[25], "CANCELADO"))
    sfx((w(25, "cancelado"), "punch", 0.7))
    t = B0[26]
    put(hul, t, 540, G, expr="shock", buff=2.0, **FLEX)
    hul.at(t + 0.1, 1.0, buff=-0.4, power=0.0)
    hul.at(w(26, "shape"), 0.2, expr="cry", armL=8, armR=8, elbL=10, elbR=10)
    say(hul, 26)
    sh(t, we(26) + 0.15, "city_dark", med(540), close(540), cast=["hulk"])
    ui(pow_(w(26, "shape"), we(26) + 0.15, "SHAPE: PERDIDO"))
    sfx((t + 0.1, "deflate", 0.8))
    DEF["hulk"] = dict(buff=-0.4)
    t = we(26) + 0.15                                                # Destino watches the fallen, silent
    for k, (n, x) in enumerate(zip(H.HEROES, (80, 300, 520, 740))):
        put(A[n], t, x, G + 60 + 20 * k, s=0.85, expr="dizzy", power=0.0, lean=-85, squash=0.85)
    put(des, t, 920, G - 20, s=1.05, glare=1.0, expr="angry", flip=-1, **FISTS)
    sh(t, B1[26], "city_dark", (560, 1050, 0.8), (600, 1050, 0.86), cast=H.HEROES + ["destino"])
    f.effect(t, "smoke", B1[26] - t, x=400, y=1350, s=1.4)
    ui(dark_ui(t, B1[26], 80))

    # ===================================================================== 7. the unlikely Lucas
    t = B0[27]
    put(luc, t, 200, G + 60, s=0.8, expr="worried", lookx=1, looky=-0.5)
    mach.at(t, 0, x=760, y=G, s=0.85, on=1.0, z=-50)
    sh(t, w(27, "lucas") - 0.05, "lair", (560, 1050, 0.75), (600, 1000, 0.85), cast=["lucas"], props=["machine"])
    f.effect(t, "drain", w(27, "lucas") - t, x=300, y=1200, x2=760, y2=700, s=1.0, n=10)
    t2 = w(27, "lucas") - 0.05
    put(luc, t2, 540, G, expr="neutral", **SHRUG)
    sh(t2, w(27, "e") - 0.05, "city_dark", close(540), push(close(540)), cast=["lucas"])
    ui(tag(w(27, "poderes"), w(27, "e") - 0.05, "PODERES: 0"))
    t3 = w(27, "e") - 0.05                                           # the wave passes right through him
    put(luc, t3, 540, G, expr="shock", looky=-0.6)
    luc.at(w(27, "imune"), 0.3, expr="joy", **ARMS_UP)
    sh(t3, B1[27], "city_dark", med(540), push(med(540)), cast=["lucas"])
    f.effect(t3, "wave", 1.4, x=540, y=1000, s=0.5)
    f.effect(w(27, "imune"), "rays", B1[27] - w(27, "imune"), x=540, y=1000)
    ui(pow_(w(27, "imune"), B1[27], "IMUNE!"))
    sfx((t3, "zap", 0.4), (w(27, "imune"), "sparkle", 0.6))
    t = B0[28]                                                       # grabs a plank...
    put(luc, t, 540, G, expr="neutral", armR=60, elbR=10)
    plk.at(t, 0, x=640, y=G + 10, rot=-85)
    luc.at(t + 0.35, 0.25, armR=40, elbR=60, hold=H.hold_plank, expr="angry")
    plk.at(t + 0.35, 0, x=-3000)
    sh(t, w(28, "homem") - 0.05, "city_dark", med(560), close(560), cast=["lucas"], props=["plank"])
    sfx((t + 0.35, "wood_knock", 0.6))
    t2 = w(28, "homem") - 0.05                                       # ...and runs to the machine
    mach.at(t2, 0, on=1.0)
    mach.at(t2 + 0.8, 0.5, open_=1.0)
    put(luc, t2, 60, G + 60, s=0.85, expr="angry", flip=1, hold=H.hold_plank_up, armR=95, elbR=0)
    luc.walk(t2, we(28) + 0.3, 560, kind="run")
    sh(t2, we(28) + 0.1, "lair", (520, 1100, 0.75), (600, 1100, 0.82), cast=["lucas"], props=["machine"])
    ui(tag(w(28, "salvando"), we(28) + 0.1, "MECANISMO EXPOSTO"))
    sfx((t2, "whoosh", 0.6), (t2 + 0.8, "metal", 0.5))
    t = we(28) + 0.1                                                 # SMASH: the machine dies
    put(luc, t, 860, G + 40, s=0.95, expr="angry", hold=H.hold_plank_up, armR=160, elbR=0)
    ts = t + 0.25
    luc.at(ts, 0.15, "out", hold=H.hold_plank_swing, armR=95, elbR=0, lean=12)
    mach.at(ts + 0.15, 0, broken=1.0)
    mach.at(ts + 0.5, 0.8, on=0.0)
    sh(t, ts + 0.5, "lair", (980, 1150, 1.4), (980, 1150, 1.5), cast=["lucas"], props=["machine"])
    f.effect(ts + 0.15, "burst", 0.6, x=1060, y=1240, s=2.0)
    f.effect(ts + 0.15, "zap", 1.0, x=1060, y=1240, s=1.6, seed=51)
    bang(ts + 0.15, 0.18, 28)
    sfx((ts + 0.12, "metal_heavy", 1.0), (ts + 0.2, "zap", 0.7), (ts + 0.5, "powerdown", 0.9))
    t = ts + 0.5                                                     # powers come back, heroes up
    DEF["hulk"] = dict(buff=2.0)
    heroes_line(t, expr="joy", power=0.0)
    hul.at(t, 0, buff=-0.4)
    fer.at(t + 0.2, 0.3, power=1.0)
    tho.at(t + 0.3, 0.2, power=1.0, **MALLET_UP)
    hul.at(t + 0.3, 0.6, "back", buff=2.0)
    sh(t, END0, "city", wide(540, 0.9), wide(540, 0.98), cast=H.HEROES)
    f.effect(t, "flash", 0.6)
    f.effect(t + 0.2, "sparkle", 1.2, x=540, y=800, s=2.0, seed=60)
    sfx((t, "rise", 0.5), (t + 0.3, "grow", 0.6), (t + 0.2, "sparkle", 0.5))

    # ===================================================================== 8. the real Destino
    t = END0                                                         # hard cut: ruined city, Destino alone, wide
    put(des, t, 540, G, s=1.12, glare=0.35, expr="angry", **FISTS)
    sx = (540, 980, 0.62)
    sh(t, D0 + 6.6, "city_ruin", sx, (540, G - 330, 1.25), cast=["destino"], e="lin")      # slow push-in
    sh(D0 + 6.6, D0 + 10.1, "city_ruin", (540, G - 330, 1.25), xclose(540, 1.12), cast=["destino"], e="lin")
    for k, (x, s_) in enumerate(((180, 1.6), (900, 1.4), (540, 2.2))):
        f.effect(t, "smoke", BLACK - t, x=x, y=1250, s=s_, seed=40 + k)
    f.effect(t, "fire", BLACK - t, x=120, y=1380, s=1.2, seed=8)
    f.effect(t, "fire", BLACK - t, x=980, y=1360, s=1.0, seed=9)
    for k in range(5):                                               # floating energy specks
        f.effect(t + k * 2.6, "drain", 3.2, x=540, y=1500, x2=540, y2=200, s=1.4, n=8, seed=70 + k)
    f.effect(t, "glow", BLACK - t, x=540, y=G - 300, s=1.2, color=0x7CFF6B)
    des.at(D0 + 0.1, 3.0, glare=0.7)
    for (ws, we_) in [(x[1], x[2]) for x in LN[29]["words"]]:
        des.talk(ws, we_)
    sfx((t, "boom", 0.4))
    tu = w(29, "eu")                                                 # ...pois EU SOU DESTINO: energy builds
    des.at(tu, 0.4, glare=1.0, armL=120, elbL=10, armR=120, elbR=10)
    f.effect(tu, "rays", BLACK - tu, x=540, y=G - 420, s=1.4, color=0x7CFF6B)
    f.effect(w(29, "sou"), "zap", 1.4, x=540, y=G - 500, s=1.4, seed=81, color=0xB8FFB0)
    td = w(29, "destino")                                            # the explosion
    sh(D0 + 10.1, BLACK, "city_ruin", push(xclose(540, 1.12), 1.04), xclose(540, 1.12), cast=["destino"], e="out")
    f.effect(td, "flash", 1.2)
    f.effect(td, "burst", 1.0, x=540, y=G - 420, s=4.0, color=0xB8FFB0)
    f.effect(td, "wave", 1.6, x=540, y=G - 420, s=1.4)
    for k in range(3):
        f.effect(td + 0.15 * k, "zap", 1.2, x=540 + (k - 1) * 260, y=G - 520, s=1.8, seed=91 + k, color=0xB8FFB0)
    bang(td, 0.2, 30)
    f.shake(td + 0.35, 1.0, 10)
    sfx((td, "boom", 1.0), (td, "zap", 0.6))
    des.at(we(29) + 0.3, 0.6, armL=40, elbL=-110, armR=40, elbR=-110)   # stares at the camera, still
    ui(black_end(BLACK))

    # ===================================================================== captions (3 words, live word in yellow)
    for i, ln in enumerate(LN):
        ws_ = ln["words"]
        for g0 in range(0, len(ws_), 3):
            grp = [(ws_[j][0].strip('"'), ws_[j][1]) for j in range(g0, min(len(ws_), g0 + 3))]
            t1 = ws_[g0 + 3][1] if g0 + 3 < len(ws_) else min(we(i) + 0.6, B1[i] + 0.1, BLACK)
            f.captions.append([grp[0][1], t1, "", "words", grp])
    return f


# music: light comedy -> dark arrival -> epic fight -> dark -> epic smash, then it fades out for Destino
SECTIONS = [(0, "light"), (we(17) + 0.1, "dark"), (B1[22] - 0.3, "epic"), (B0[23] + 0.4, "dark"),
            (B0[28], "epic")]


def make_music(path, dur):
    V.SECTIONS = SECTIONS
    V.make_music(path, dur)
    wv = wave.open(path)
    sr, x = wv.getframerate(), np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float32)
    wv.close()
    tt = np.arange(len(x)) / sr
    x *= np.interp(tt, [0, END0, D0, BLACK, BLACK + 0.01], [1, 1, 0.05, 0.05, 0])   # almost gone, then silence
    wv = wave.open(path, "w")
    wv.setnchannels(1)
    wv.setsampwidth(2)
    wv.setframerate(sr)
    wv.writeframes(x.astype(np.int16).tobytes())
    wv.close()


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
        check(film, [int(a) for a in sys.argv[2:]] or None)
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
    out = os.path.join(CLIP, "out.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(film.fps), "-i", os.path.join(fdir, "%04d.jpg"),
                    "-i", os.path.join(CLIP, "audio", "final_audio.wav"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("done ->", out, "total %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
