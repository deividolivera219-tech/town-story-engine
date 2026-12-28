"""'Beto: o herói que nunca foi', staged on the user's own narration (bounce/clips/beto/audio).
Reuses the cast (library), the heroes, sets, effects, overlays and music of the earlier films; new here: the
monster, cars, the giant screen, the calendar and the falling-hair / aura effects.

python -m toon2d.beto_voice   word timings -> bounce/clips/beto/audio/timings.json
python -m toon2d.beto --check 4 frames per narration piece -> bounce/clips/beto/check_*.jpg
python -m toon2d.beto         full render -> bounce/clips/beto/out.mp4
"""
import json
import math
import os
import random
import subprocess
import sys
import time
import wave

import numpy as np
import skia

from . import character as ch
from . import engine as E
from . import heroes as H
from . import scenes as S
from . import scenes3 as s3
from . import vingadores as V
from .engine import Film, render, W
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, font, col
from .library import looks as base_looks, CROWD
from .vingadores import (REST, ARMS_UP, FISTS, POINT, SHRUG, THINK, FLEX, FLY, SHIELD,
                         wide, med, close, xclose, push, rule, pow_, name, tag, card)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "beto")
G = H.G

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END = TM["duration"]
BLACK = TM["black"]
LN = TM["lines"]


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


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [END]


# =========================================================================== new props and effects
def monster(c, x, y, s=1.0, arm=0.0, punch=0.0, roar=0.0, flip=1, wob=0.0):
    """The giant purple monster. arm: 0 down .. 1 raised; punch: 0 .. 1 fist thrown forward (to -x * flip)."""
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    bob = 8 * math.sin(wob * 2.2)
    for sx in (-1, 1):                                            # legs
        shape(c, rrect_path(sx * 150 - 70, -260, 140, 270, 60), 0x6A3FA0, w=8, k=0.15)
    body = poly_path([(-330, -250), (-360, -620), (-250, -900), (0, -980), (250, -900), (360, -620), (330, -250),
                      (0, -200)])
    c.save()
    c.translate(0, bob)
    shape(c, body, 0x8A55C8, w=10, k=0.18)
    shape(c, ellipse_path(0, -470, 180, 150), 0xB58BE6, w=6, k=0.1)            # belly
    for hx in (-1, 1):                                                          # horns
        shape(c, poly_path([(hx * 170, -880), (hx * 290, -1130), (hx * 240, -860)]), 0xF2E6C9, w=7, k=0.15)
    for k in range(5):                                                          # back spikes
        a = -0.9 + k * 0.45
        shape(c, poly_path([(math.sin(a) * 330, -560 - math.cos(a) * 380),
                            (math.sin(a) * 430, -600 - math.cos(a) * 460),
                            (math.sin(a) * 300, -620 - math.cos(a) * 330)]), 0x5A2F8A, w=6)
    for ex in (-1, 1):                                                          # angry eyes
        shape(c, ellipse_path(ex * 95, -760, 62, 50), 0xFFF3A0, w=6)
        c.drawCircle(ex * 95 + 8, -752, 22, fill(INK))
        c.drawLine(ex * 40, -830, ex * 170, -800, stroke(INK, 16))
    mh = 40 + 140 * roar                                                        # mouth with teeth
    shape(c, rrect_path(-170, -640, 340, mh, 40), 0x3A1030, w=8)
    for k in range(6):
        tx = -150 + k * 60
        c.drawPath(poly_path([(tx, -640), (tx + 30, -640), (tx + 15, -604)]), fill(0xFFFFFF))
        if roar > 0.2:
            c.drawPath(poly_path([(tx, -640 + mh), (tx + 30, -640 + mh), (tx + 15, -676 + mh)]), fill(0xFFFFFF))
    c.restore()
    shape(c, rrect_path(250, -620, 110, 330, 50), 0x7A49B8, w=8, k=0.15)        # back arm (resting)
    c.save()                                                                    # the punching arm
    c.translate(-300, -640 + bob)
    c.rotate(-30 - 120 * arm + 95 * punch)
    ln = 380 + 260 * punch
    shape(c, rrect_path(-60, 0, 120, ln, 55), 0x7A49B8, w=8, k=0.15)
    shape(c, ellipse_path(0, ln + 40, 105, 95), 0x6A3FA0, w=8, k=0.15)           # fist
    for k in range(3):
        c.drawLine(-50 + k * 50, ln + 30, -50 + k * 50, ln + 80, stroke(INK, 6))
    c.restore()
    c.restore()


def car(c, x, y, s=1.0, color=0x4DABF7, flip=1, tilt=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s * flip, s)
    shape(c, rrect_path(-260, -200, 520, 140, 50), color, w=8, k=0.15)
    shape(c, rrect_path(-150, -300, 300, 120, 50), color, w=8, k=0.15)
    for wx in (-95, 95):
        shape(c, rrect_path(wx - 60, -280, 120, 80, 20), 0xBFE6FF, w=5)
    for wx in (-160, 160):
        shape(c, ellipse_path(wx, -60, 62, 62), 0x2A2A2A, w=7)
        c.drawCircle(wx, -60, 24, fill(0x9AA3AD))
    c.restore()


def billboard(c, x, y, s=1.0, clock=0.0):
    """Giant city screen showing the most famous hero."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-30, 0, 60, 520, 10), 0x3A3F44, w=6)
    shape(c, rrect_path(-380, -560, 760, 580, 30), 0x2B2F33, w=10)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -530), skia.Point(0, -10)],
                                               [col(0x4DABF7), col(0x1C3F8F)]))
    c.drawRect(skia.Rect.MakeLTRB(-350, -530, 350, -10), p)
    pose = dict(ch.POSE, x=0, y=-40, s=0.78, expr="proud", buff=0.6, **dict(SHIELD, armL=160, elbL=10))
    ch.draw(c, _LOOKS["capitao"], pose, clock)
    f = font(60, "Montserrat-900.ttf")
    txt = "HERÓI DO ANO"
    c.drawRect(skia.Rect.MakeLTRB(-350, -520, 350, -440), fill(0xE2453C, 230))
    c.drawString(txt, -f.measureText(txt) / 2, -458, f, fill(0xFFFFFF))
    c.restore()


MONTHS = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]


def calendar(c, x, y, s=1.0, m=0.0):
    """Wall calendar; m counts months, the page flips between whole numbers."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-200, -250, 400, 460, 24), 0xFFFFFF, w=8, k=0.05)
    c.drawRect(skia.Rect.MakeLTRB(-196, -246, 196, -140), fill(0xE2453C))
    f = font(84, "Montserrat-900.ttf")
    mm = MONTHS[int(m) % 12]
    c.drawString(mm, -f.measureText(mm) / 2, -162, f, fill(0xFFFFFF))
    g = font(34, "Montserrat-900.ttf")
    for k in range(20):
        cx, cy = -160 + (k % 5) * 80, -80 + (k // 5) * 70
        c.drawString(str(k + 1), cx, cy + 20, g, fill(0x221A20))
        if k < 20 * (m % 1 + 0.25):
            c.drawLine(cx - 6, cy - 10, cx + 40, cy + 26, stroke(0xE2453C, 6))
    fr = m % 1                                                       # the page lifting away
    if 0.6 < fr:
        u = (fr - 0.6) / 0.4
        c.drawRect(skia.Rect.MakeLTRB(-196, -140 - 300 * u, 196, 206 - 360 * u), fill(0xFFFFFF, int(255 * (1 - u))))
    c.restore()


def fx_hair(c, u, x, y, s=1.0, n=16, seed=5, color=0x5A3A22):
    """Strands of hair falling from a head at (x, y)."""
    r = random.Random(seed)
    for _ in range(n):
        d = r.uniform(0, 0.5)
        v = (u - d) / (1 - d) if u > d else -1
        if not 0 < v < 1:
            continue
        px = x + r.uniform(-90, 90) * s + math.sin(v * 9 + d * 20) * 40 * s
        py = y + v * 700 * s
        a = r.uniform(0, math.tau) + v * 6
        c.drawLine(px, py, px + math.cos(a) * 34 * s, py + math.sin(a) * 34 * s, stroke(color, 6 * s, 255))


def fx_aura(c, u, x, y, s=1.0, color=0xFFD23C):
    """Anime power aura: flickering flame tongues around a body standing at (x, y = feet)."""
    r = random.Random(int(u * 40))
    k = min(1.0, u * 6, (1 - u) * 6)
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y - 300 * s), 430 * s,
                                               [col(color, int(120 * k)), col(color, 0)]))
    c.drawCircle(x, y - 300 * s, 430 * s, g)
    for i in range(18):
        a = math.pi * (0.1 + 0.8 * i / 17)
        bx, by = x - math.cos(a) * 260 * s, y - 40 * s - math.sin(a) * 520 * s
        h = r.uniform(120, 260) * s
        c.drawPath(poly_path([(bx - 26 * s, by), (bx + r.uniform(-30, 30) * s, by - h), (bx + 26 * s, by)]),
                   fill(color, int(170 * k)))


E.FX.update(hair=fx_hair, aura=fx_aura)
E.FX_LAYER.update(aura="back")
_LOOKS = {}


# =========================================================================== the film
def _lx(pose):
    """x for a pose: lying bodies extend ~400 px toward the head side."""
    ln = pose.get("lean", 0)
    return 340 if ln > 50 else 740 if ln < -50 else 540


def build():
    f = Film(END, fps=30)
    L = H.looks()
    L.update(base_looks())
    _LOOKS.update(L)
    BETOS = ["beto", "beto_treino", "beto_careca"]
    names = BETOS + ["leticia", "mae", "capitao", "voador", "thor"] + CROWD
    A = {n: f.actor(n, L[n], x=-3000, y=G) for n in names}
    bet, btr, bca, let, mae, cap = (A[k] for k in ("beto", "beto_treino", "beto_careca", "leticia", "mae", "capitao"))
    A["thor"].at(0, END, "lin", cape=END * 3.0)

    def put(a, t, x, y=G, **kw):
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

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

    def laugh(a, t0, t1, point=1):
        """Bent over laughing, pointing (point: -1 left, 1 right, 0 holding the belly)."""
        arms = dict(armR=95, elbR=0) if point else dict(armR=30, elbR=120, armL=30, elbL=120)
        a.at(t0, 0.1, expr="joy", flip=point or 1, **arms)
        t, k = t0, 0
        while t < t1 - 0.1:
            a.at(t, 0.12, lean=(10 if k % 2 == 0 else 3), jump=(10 if k % 2 == 0 else 0))
            t += 0.2
            k += 1

    def fly(a, t0, t1, x0, y0, x1, y1, s=0.8, **kw):
        put(a, t0, x0, y0, s=s, flip=(1 if x1 >= x0 else -1), expr="joy", **dict(FLY, **kw))
        a.at(t0, t1 - t0, "lin", x=x1, y=y1)

    def bang(t, amt=0.1, shake=0):
        f.punch(t, amt)
        if shake:
            f.shake(t, 0.35, shake)

    mon = f.prop("monster", monster, x=-3000, y=G, s=1.0, arm=0.0, punch=0.0, roar=0.0, flip=1, wob=0.0, z=-200)
    mon.at(0, END, "lin", wob=END)
    bb = f.prop("billboard", billboard, x=540, y=G - 300, s=1.0, clock=0.0, z=-900)
    bb.at(0, END, "lin", clock=END)
    cal = f.prop("calendar", calendar, x=540, y=900, s=1.0, m=0.0, z=-900)
    cars = [f.prop("car%d" % k, car, x=-3000, y=G + 60, s=0.9, color=cc, flip=1, tilt=0.0)
            for k, cc in enumerate((0x4DABF7, 0xF2C94C, 0xE2453C))]
    tmb = f.prop("tumble", S.tumbleweed, x=-3000, y=G - 50, rot=0, s=0.8)
    thk = f.prop("thought", s3.thought, x=-3000, y=700, s=1.0, a=1.0, z=-900)
    HERO = dict(SHIELD, expr="proud")

    # ===================================================================== 1. the city of heroes
    t = 0.0                                                          # hook: a hero punches a monster away
    crowd_at(t, [(-120, G + 120, 0.85), (140, G + 150, 0.9), (940, G + 150, 0.9), (1200, G + 120, 0.85)],
             names=["e1", "e3", "e5", "e8"], expr="joy")
    for n in ("e1", "e3", "e5", "e8"):
        cheer(A[n], t + 0.3, w(0, "praticamente"))
    fly(A["voador"], t, 2.4, -400, 500, 1500, 380, s=0.7)
    fly(A["thor"], t, 2.4, 1600, 700, -400, 600, s=0.65, hold=H.hold_mallet_zap)
    put(cap, t, 260, G - 60, s=0.9, expr="angry", lean=14, armR=95, elbR=0, hold=H.hold_shield)
    mon.at(t, 0, x=760, y=G + 40, s=0.55, flip=1, roar=1.0, arm=0.0, punch=0.0)
    mon.at(t + 0.55, 0.6, "out", x=1700, y=G - 900, roar=0.0)
    sh(t, w(0, "praticamente") - 0.05, "city", (540, 1000, 0.85), (560, 1000, 0.95),
       cast=["e1", "e3", "e5", "e8", "voador", "thor", "capitao"], props=["monster"])
    f.effect(0.0, "speed", 0.7)
    f.effect(t + 0.5, "burst", 0.6, x=600, y=G - 300, s=2.0)
    bang(t + 0.5, 0.14, 22)
    ui(rule(0.15, w(0, "afinal"), "NESTA CIDADE, SER HERÓI É A PROFISSÃO DOS SONHOS."))
    sfx((0.0, "whoosh", 0.9), (t + 0.5, "punch", 1.0), (t + 0.6, "fiiiu", 0.6), (t + 0.2, "zap", 0.4))
    mon.at(w(0, "praticamente"), 0, x=-3000)
    t = w(0, "praticamente") - 0.05                                  # the giant screen
    crowd_at(t, [(160, G + 160, 0.95), (420, G + 190, 1.0), (680, G + 190, 1.0), (940, G + 160, 0.95)],
             names=["e2", "e4", "e6", "e7"], expr="love", looky=-1)
    sh(t, w(0, "afinal") - 0.05, "city", (540, 900, 0.8), (540, 860, 0.95), cast=["e2", "e4", "e6", "e7"],
       props=["billboard"])
    f.effect(t + 0.2, "sparkle", 1.6, x=540, y=600, s=1.6)
    sfx((t, "ding", 0.5), (t + 0.3, "sparkle", 0.4))
    t = w(0, "afinal") - 0.05                                        # rich
    put(cap, t, 540, G, **dict(HERO, armL=150, elbL=10))
    sh(t, w(0, "famosos") - 0.05, "city", med(540), close(540), cast=["capitao"])
    f.effect(t, "coins", w(0, "famosos") - t + 0.5, x=540, y=800, s=1.1)
    ui(tag(w(0, "ricos"), w(0, "famosos") - 0.05, "RICOS"))
    sfx((t + 0.1, "coin", 0.6), (t + 0.5, "coin", 0.5))
    t = w(0, "famosos") - 0.05                                       # famous: photos and autographs
    put(cap, t, 540, G, expr="joy", hold=H.hold_paper, armR=95, elbR=40)
    crowd_at(t, [(180, G + 60, 0.95), (900, G + 60, 0.95), (-60, G + 40, 0.9), (1140, G + 40, 0.9)],
             names=["e1", "e4", "e7", "e2"], expr="love", lookx=0)
    A["e1"].at(t, 0, hold=s3.phone_hand(1), armR=95, elbR=60)
    A["e4"].at(t, 0, hold=s3.phone_hand(1), armL=95, elbL=60, flip=-1)
    A["e7"].at(t, 0, hold=H.hold_paper, armR=120, elbR=20)
    sh(t, w(0, "aplausos") - 0.05, "street", (540, 1100, 0.95), (540, 1090, 1.05), cast=["capitao", "e1", "e4", "e7", "e2"])
    f.effect(t + 0.1, "flash", w(0, "aplausos") - t)
    ui(tag(t + 0.1, w(0, "aplausos") - 0.05, "FAMOSOS"))
    sfx((t + 0.1, "camera", 0.6), (t + 0.4, "camera", 0.5), (t + 0.7, "camera", 0.5))
    t = w(0, "aplausos") - 0.05                                      # applause just for walking down the street
    put(cap, t, -200, G + 60, expr="smug", flip=1)
    cap.walk(t, B1[0], 700)
    crowd_at(t, [(-100, G - 40, 0.85), (200, G - 60, 0.85), (500, G - 60, 0.85), (800, G - 60, 0.85),
                 (1100, G - 40, 0.85)], names=["e1", "e2", "e3", "e5", "e8"], expr="joy")
    for i, n in enumerate(["e1", "e2", "e3", "e5", "e8"]):
        cheer(A[n], t + 0.05 * i, B1[0])
    sh(t, B1[0], "street", (540, 1100, 0.85), (560, 1100, 0.92), cast=["capitao", "e1", "e2", "e3", "e5", "e8"])
    ui(tag(w(0, "simplesmente"), B1[0], "SÓ POR ANDAR NA RUA"))
    sfx((t + 0.1, "applause", 0.7))
    t = B0[1]                                                        # Beto, watching with admiration
    put(bet, t, 540, G, expr="love", **dict(armL=30, elbL=130, armR=30, elbR=130))
    sh(t, w(1, "pequeno") - 0.05, "street", close(540), push(close(540)), cast=["beto"])
    f.effect(t, "sparkle", 1.4, x=540, y=G - 470, s=1.0)
    t2 = w(1, "pequeno") - 0.05
    put(bet, t2, 540, G, expr="smile")
    sh(t2, B1[1], "street", med(540), cast=["beto"])
    sfx((we(1), "crickets", 0.4))
    t = B0[2]                                                        # not everyone is born with powers
    put(bet, t, 540, G, expr="effort", armL=90, elbL=0, armR=90, elbR=0, shake=0.5)
    sh(t, B1[2], "street", med(540), push(med(540)), cast=["beto"])
    f.effect(w(2, "poderes"), "smoke", 0.8, x=560, y=G - 300, s=0.15)
    ui(tag(w(2, "poderes"), B1[2], "PODERES: 0"))
    sfx((t + 0.2, "rise", 0.4), (w(2, "poderes"), "pop", 0.4))

    # ===================================================================== 2. Beto and Letícia
    t = B0[3]
    put(bet, t, 540, G, expr="happy", armR=150, elbR=30)
    sh(t, w(3, "ele") - 0.05, "street", close(540), xclose(540), cast=["beto"])
    ui(name(w(3, "beto"), w(3, "ele") - 0.05, "BETO"))
    sfx((w(3, "beto"), "ding", 0.5))
    t = w(3, "ele") - 0.05                                           # dreaming of being a hero
    put(bet, t, 380, G + 40, expr="love", **THINK)
    thk.at(t, 0, x=700, y=760, a=1.0)
    put(cap, t, 720, G - 380, s=0.45, **HERO)
    sh(t, w(3, "mas") - 0.05, "room", (540, 1100, 1.0), (540, 1080, 1.1), cast=["beto", "capitao"],
       props=["thought"])
    t = w(3, "mas") - 0.05                                           # ...an even bigger motivation
    put(bet, t, 540, G, expr="love", **dict(armL=30, elbL=130, armR=30, elbR=130))
    sh(t, B1[3], "room", close(540), push(close(540)), cast=["beto"])
    f.effect(w(3, "maior"), "hearts", B1[3] - w(3, "maior") + 0.3, x=540, y=G - 520, s=1.3)
    sfx((w(3, "maior"), "sparkle", 0.5))
    t = B0[4]                                                        # Letícia
    put(let, t, -200, G + 20, expr="smug", flip=1)
    let.walk(t, w(4, "a"), 540)
    crowd_at(t, [(120, G - 60, 0.85), (960, G - 60, 0.85)], names=["e3", "e6"], expr="love", lookx=0)
    sh(t, w(4, "a") - 0.05, "street", (540, 1100, 0.95), (540, 1090, 1.05), cast=["leticia", "e3", "e6"])
    f.effect(t + 0.3, "sparkle", w(4, "a") - t, x=540, y=900, s=1.6)
    ui(name(w(4, "letícia"), w(4, "a") - 0.05, "LETÍCIA"))
    sfx((t + 0.3, "sparkle", 0.6))
    t = w(4, "a") - 0.05
    put(let, t, 540, G, expr="proud", armL=40, elbL=-110, armR=150, elbR=120)
    sh(t, B1[4], "street", close(540), push(close(540)), cast=["leticia"])
    f.effect(t, "shine", B1[4] - t, x=540, y=G - 430, s=1.0)
    ui(tag(w(4, "bonita"), w(4, "popular") - 0.05, "A MAIS BONITA"), tag(w(4, "popular"), B1[4], "A MAIS POPULAR"))
    t = B0[5]                                                        # only famous guys, mostly heroes
    put(let, t, 400, G, expr="love", lookx=1)
    put(cap, t, 700, G - 20, expr="smug", **dict(SHIELD, armL=40, elbL=-110))
    sh(t, w(5, "principalmente") - 0.05, "street", (550, 1130, 1.2), (550, 1110, 1.3), cast=["leticia", "capitao"])
    f.effect(t + 0.3, "hearts", w(5, "principalmente") - t, x=400, y=G - 520, s=0.9)
    t2 = w(5, "principalmente") - 0.05                               # Beto watching from far away
    put(let, t2, 760, G - 60, s=0.7, expr="joy", lookx=1)
    put(cap, t2, 940, G - 70, s=0.7, expr="proud", **SHIELD)
    put(bet, t2, 220, G + 80, s=1.0, expr="love", lookx=1)
    sh(t2, B1[5], "street", (540, 1100, 0.9), (500, 1100, 0.98), cast=["beto", "leticia", "capitao"])
    t = B0[6]                                                        # "E Beto... bem..."
    put(bet, t, 260, G + 40, expr="happy", armR=160, elbR=20, lookx=1)
    for k in range(3):
        bet.at(t + 0.15 + k * 0.3, 0.15, armR=120, elbR=50)
        bet.at(t + 0.3 + k * 0.3, 0.15, armR=160, elbR=20)
    put(let, t, 780, G, expr="smug", flip=-1, lookx=1, turn=0.5)
    sh(t, B1[6], "street", (520, 1130, 1.05), (520, 1120, 1.12), cast=["beto", "leticia"])
    sfx((we(6) - 0.2, "crickets", 0.5))
    t = B0[7]                                                        # not the type that gets noticed
    put(bet, t, 540, G, expr="sad", looky=0.8, **SHRUG)
    sh(t, B1[7], "street", med(540), close(540), cast=["beto"])
    ui(tag(w(7, "atenção"), B1[7], "CHAMA ATENÇÃO: 0%"))
    sfx((w(7, "atenção"), "sad", 0.4))
    t = B0[8]                                                        # everybody mocked him
    put(bet, t, 540, G + 120, s=0.9, expr="worried")
    crowd_at(t, [(120, G, 0.9), (330, G - 20, 0.85), (760, G - 20, 0.85), (980, G, 0.9)],
             names=["e1", "e2", "e3", "e8"])
    for n, p_ in zip(["e1", "e2", "e3", "e8"], (1, 1, -1, -1)):
        laugh(A[n], t, B1[8], point=p_)
    sh(t, B1[8], "street", (540, 1100, 0.9), (540, 1080, 1.0), cast=["beto", "e1", "e2", "e3", "e8"])
    sfx((t, "laugh_crowd", 0.5))
    t = B0[9]                                                        # friends laugh
    put(bet, t, 540, G + 40, expr="sad")
    put(A["e5"], t, 260, G, expr="joy")
    put(A["e6"], t, 820, G, expr="joy")
    laugh(A["e5"], t, w(9, "os"), point=1)
    laugh(A["e6"], t, w(9, "os"), point=-1)
    sh(t, w(9, "os") - 0.05, "street", (540, 1130, 1.1), cast=["beto", "e5", "e6"])
    ui(tag(t + 0.1, w(9, "os") - 0.05, "AMIGOS"))
    t = w(9, "os") - 0.05                                            # strangers make jokes
    put(A["e7"], t, 300, G, expr="joy")
    put(A["e3"], t, 780, G, expr="joy")
    laugh(A["e7"], t, w(9, "até"), point=1)
    laugh(A["e3"], t, w(9, "até"), point=-1)
    put(bet, t, 540, G + 60, s=0.95, expr="teary")
    sh(t, w(9, "até") - 0.05, "city", (540, 1130, 1.05), cast=["e7", "e3", "beto"])
    ui(tag(t + 0.1, w(9, "até") - 0.05, "DESCONHECIDOS"))
    sfx((t, "laugh_crowd", 0.4))
    t = w(9, "até") - 0.05                                           # even his own mother
    put(mae, t, 360, G, expr="joy", **dict(armL=30, elbL=120, armR=30, elbR=120))
    laugh(mae, t, B1[9], point=0)
    put(bet, t, 780, G + 20, expr="cry")
    sh(t, B1[9], "kitchen", (570, 1130, 1.25), (570, 1110, 1.35), cast=["mae", "beto"])
    ui(tag(w(9, "mãe"), B1[9], "ESPERANÇA DA MÃE: 0%"))
    sfx((w(9, "esperanças"), "sad", 0.5))

    # ===================================================================== 3. the decision
    t = B0[10]
    put(bet, t, 540, G + 40, expr="sad", looky=0.9, **dict(armL=60, elbL=110, armR=60, elbR=110))
    sh(t, w(10, "decidiu") - 0.05, "room_night", close(540), push(close(540)), cast=["beto"])
    sfx((t, "sad", 0.3))
    t = w(10, "decidiu") - 0.05                                      # remembers Letícia admiring the hero
    put(let, t, 400, G, expr="love", lookx=1)
    put(cap, t, 700, G - 20, expr="smug", **SHIELD)
    sh(t, w(10, "conseguiria") - 0.05, "dream", (550, 1130, 1.2), (550, 1110, 1.3), cast=["leticia", "capitao"])
    f.effect(t, "hearts", w(10, "conseguiria") - t, x=400, y=G - 520, s=0.9)
    t = w(10, "conseguiria") - 0.05                                  # fists, stands up
    put(bet, t, 540, G + 120, expr="angry", squash=0.75, **FISTS)
    bet.at(t + 0.4, 0.4, "back", y=G, squash=1.0)
    sh(t, w(10, "base") - 0.05, "room_night", (540, 1300, 1.3), (540, 1100, 1.05), cast=["beto"], e="lin")
    f.effect(t + 0.4, "rays", w(10, "base") - t, x=540, y=1000)
    sfx((t + 0.4, "rise", 0.6))
    t = w(10, "base") - 0.05                                         # sportswear on
    put(btr, t, 540, G, expr="proud", **FISTS)
    sh(t, w(10, "e") - 0.05, "gym", med(540), close(540), cast=["beto_treino"])
    f.effect(t, "burst", 0.4, x=540, y=G - 300, s=1.5)
    ui(tag(w(10, "treinamento"), w(10, "e") - 0.05, "MODO TREINO"))
    sfx((t, "whoosh", 0.6), (t + 0.1, "pop", 0.5))

    # ===================================================================== 4. the training (comic)
    t = w(10, "e") - 0.05
    put(btr, t, 540, G, expr="proud", **FLEX)
    sh(t, w(10, "cem") - 0.05, "gym", close(540), cast=["beto_treino"])
    ui(tag(w(10, "rotina"), w(10, "cem") - 0.05, "A ROTINA"))
    reps = (("flexões", "100 FLEXÕES", dict(lean=82, y=G + 120, armL=175, elbL=0, armR=175, elbR=0, shake=0.8)),
            ("abdominais", "100 ABDOMINAIS", dict(lean=-80, y=G + 120, armL=150, elbL=130, armR=150, elbR=130,
                                                  shake=0.6)),
            ("agachamentos", "100 AGACHAMENTOS", dict(squash=0.78, legL=40, legR=-40, armL=90, elbL=0, armR=90,
                                                      elbR=0, shake=0.7, lean=-8)),
            ("socos", "100 SOCOS", dict(armR=90, elbR=0, armL=40, elbL=-110)))
    keys = [_k(10, "cem")] + [k for k, x in enumerate(LN[10]["words"]) if x[0].lower() == "cem"][1:] + \
           [_k(10, "10")]
    for j, (word, label, pose) in enumerate(reps):
        t0, t1 = LN[10]["words"][keys[j]][1] - 0.05, LN[10]["words"][keys[j + 1]][1] - 0.05
        put(btr, t0, _lx(pose), **dict(dict(expr="effort", y=G), **pose))
        sh(t0, t1, "gym", med(540), push(med(540)), cast=["beto_treino"])
        ui(tag(t0 + 0.05, t1, label))
        sfx((t0 + 0.05, "pop", 0.5))
        if word == "agachamentos":
            btr.at(t0 + 0.5, 0.2, lean=-30)
            btr.at(t0 + 0.75, 0.2, lean=-8)
        if word == "socos":                                          # punches the air, loses balance, falls
            for k in range(3):
                btr.at(t0 + 0.08 + 0.2 * k, 0.08, armR=90 if k % 2 == 0 else 40, elbR=0 if k % 2 == 0 else -110,
                       armL=40 if k % 2 == 0 else 90, elbL=-110 if k % 2 == 0 else 0)
            btr.at(t1 - 0.45, 0.25, "ease", x=340, lean=85, y=G + 120, expr="dizzy")
            sfx((t1 - 0.2, "bodyfall", 0.8))
    t = w(10, "10") - 0.05                                           # 10 km run: out of breath
    put(btr, t, 900, G + 40, expr="effort", flip=-1)
    btr.walk(t, B1[10] - 0.6, 300, kind="run")
    btr.at(B1[10] - 0.6, 0.3, lean=30, squash=0.9, expr="dizzy", armL=60, elbL=60, armR=60, elbR=60)
    sh(t, B1[10], "street", (560, 1120, 1.0), (520, 1120, 1.05), cast=["beto_treino"])
    ui(tag(w(10, "quilômetros"), B1[10], "10 KM"))
    sfx((t, "whoosh", 0.4), (B1[10] - 0.6, "deflate", 0.4))
    t = B0[11]                                                       # the first days: red face, sweat
    put(btr, t, 540, G, expr="effort", shake=0.8, **dict(armL=70, elbL=60, armR=70, elbR=60))
    sh(t, w(11, "na") - 0.05, "gym", xclose(540), push(xclose(540)), cast=["beto_treino"])
    f.effect(t, "glow", w(11, "na") - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    f.effect(t, "sparkle", w(11, "na") - t, x=540, y=G - 470, s=0.9, color=0x9FD8FF, seed=8)
    ui(tag(w(11, "difíceis"), w(11, "na") - 0.05, "DIA 1"))
    t = w(11, "na") - 0.05                                           # ...horrible: flat on the floor
    put(btr, t, 740, G + 120, expr="dizzy", lean=-85, squash=0.9)
    sh(t, w(11, "beto") - 0.05, "gym", (540, G - 120, 1.3), cast=["beto_treino"])
    f.effect(t + 0.2, "sparkle", w(11, "beto") - t, x=380, y=G - 80, s=0.8, n=6, seed=30)
    sfx((t, "bodyfall", 0.6))
    t = w(11, "beto") - 0.05                                         # ten push-ups, trembling
    put(btr, t, 340, G + 120, expr="effort", lean=82, armL=175, elbL=0, armR=175, elbR=0, shake=1.0)
    sh(t, w(11, "sem") - 0.05, "gym", med(540), push(med(540)), cast=["beto_treino"])
    ui(tag(w(11, "dez"), w(11, "sem") - 0.05, "FLEXÕES: 3/10"))
    t = w(11, "sem") - 0.05                                          # apologising to his own arm
    put(btr, t, 540, G + 60, expr="teary", lookx=-0.6, looky=0.3, squash=0.92, armL=60, elbL=10, armR=40,
        elbR=120)
    sh(t, B1[11], "gym", close(540), push(close(540)), cast=["beto_treino"])
    ui(tag(w(11, "desculpas"), B1[11], "FOI MAL, BRAÇO"))
    sfx((w(11, "braço"), "sad", 0.4))
    t = B0[12]                                                       # ...but he kept going
    put(btr, t, 540, G + 120, expr="angry", lean=60, squash=0.85)
    btr.at(t + 0.2, 0.5, "back", y=G, lean=0, squash=1.0, **FISTS)
    sh(t, B1[12], "gym", med(540), close(540), cast=["beto_treino"])
    f.effect(t + 0.6, "rays", B1[12] - t, x=540, y=1000)
    sfx((t + 0.6, "rise", 0.5))

    # ===================================================================== 5. months of training
    t = B0[13]
    cal.at(t, 0, m=0.0)
    cal.at(t, B1[13] - t, "lin", m=7.0)
    sh(t, w(13, "os") + 0.9, "room", (540, 900, 1.2), (540, 900, 1.35), props=["calendar"])
    sfx((t, "whoosh", 0.4))
    tt = w(13, "os") + 0.9
    clips = (("gym", dict(expr="effort", hold=H.hold_dumbbell, armR=40, elbR=140, shake=0.4)),
             ("street", dict(expr="effort", armL=60, elbL=60, armR=60, elbR=60)),
             ("room", dict(expr="effort", lean=82, y=G + 120, armL=175, elbL=0, armR=175, elbR=0, shake=0.6)),
             ("gym", dict(expr="angry", armR=90, elbR=0, armL=40, elbL=-110)))
    step = (w(13, "treinamento") - tt) / 4
    for k, (scn, pose) in enumerate(clips):
        t0 = tt + k * step
        put(btr, t0, _lx(pose), **dict(dict(y=G), **pose))
        if scn == "street":
            btr.walk(t0, t0 + step, 600, kind="run")
        sh(t0, t0 + step, scn, med(540), push(med(540)), cast=["beto_treino"])
        ui(tag(t0, t0 + step, "MÊS %d" % (k + 2)))
        sfx((t0, "whoosh", 0.4))
    t = w(13, "treinamento") - 0.05                                  # more and more intense
    put(btr, t, 540, G, expr="angry", shake=0.6, **FLEX)
    sh(t, B1[13], "gym", close(540), xclose(540), cast=["beto_treino"], e="lin")
    f.effect(t, "speed", B1[13] - t)
    f.effect(t, "aura", B1[13] - t, x=540, y=G, s=0.9, color=0xFF8A3C)
    sfx((t, "rise", 0.6))
    t = B0[14]                                                       # his hair starts falling out
    put(btr, t, 540, G, expr="effort", shake=0.5, **FLEX)
    sh(t, w(14, "seu") + 1.5, "gym", close(540), push(close(540)), cast=["beto_treino"])
    f.effect(t + 0.2, "hair", 2.0, x=540, y=G - 560, s=1.0)
    ui(tag(w(14, "cabelo"), w(14, "cair") + 0.4, "CABELO: SAINDO"))
    sfx((t + 0.3, "whoosh", 0.3))
    t = w(14, "corpo") - 0.05                                        # body destroyed: bald now
    put(bca, t, 540, G + 40, expr="dizzy", squash=0.9, tilt=-6, shake=0.4,
        **dict(armL=60, elbL=60, armR=60, elbR=60))
    f.effect(t - 0.4, "hair", 0.8, x=540, y=G - 560, s=1.0, seed=9, n=24)
    sh(t - 0.4, w(14, "depois") - 0.05, "gym", med(540), push(med(540)),
       cast=["beto_careca"])
    f.effect(t, "smoke", w(14, "depois") - t, x=540, y=G - 300, s=0.4)
    ui(tag(w(14, "destruído"), w(14, "depois") - 0.05, "CORPO: DESTRUÍDO"))
    t = w(14, "depois") - 0.05                                       # ...and finally: the transformation
    put(bca, t, 540, G, expr="angry", buff=0.0, **FISTS)
    bca.at(w(14, "conseguiu"), 1.2, "back", buff=2.0, expr="proud", **FLEX)
    sh(t, B1[14], "gym", med(540), (540, G - 330, 1.2), cast=["beto_careca"], e="lin")
    f.effect(t, "aura", B1[14] - t + 0.5, x=540, y=G, s=1.0)
    f.effect(w(14, "conseguiu"), "flash", 0.8)
    f.effect(w(14, "conseguiu"), "burst", 0.7, x=540, y=G - 300, s=3.0)
    f.effect(w(14, "conseguiu"), "rays", B1[14] - w(14, "conseguiu"), x=540, y=G - 300)
    bang(w(14, "conseguiu"), 0.14, 20)
    sfx((t, "rise", 0.7), (w(14, "conseguiu"), "boom", 0.9), (w(14, "conseguiu") + 0.2, "grow", 0.8))

    # ===================================================================== 6. the epic transformation (looks real)
    BUFF = dict(buff=2.0)
    t = B0[15]                                                       # "at least that's what he imagined": stay epic
    put(bca, t, 540, G, expr="smug", **dict(BUFF, **FLEX))
    sh(t, B1[15], "gym", close(540), push(close(540)), cast=["beto_careca"])
    f.effect(t, "aura", B1[15] - t, x=540, y=G, s=1.1)
    f.effect(t, "sparkle", B1[15] - t, x=540, y=G - 500, s=1.4)
    t = B0[16]                                                       # legendary warrior, wind, aura
    put(bca, t, 540, G, expr="proud", **dict(BUFF, armL=40, elbL=-110, armR=40, elbR=-110))
    sh(t, w(16, "com") - 0.05, "city", (540, 1050, 0.8), (540, 1000, 0.95), cast=["beto_careca"], e="lin")
    f.effect(t, "aura", w(16, "com") - t, x=540, y=G, s=1.1)
    f.effect(t, "speed", w(16, "com") - t)
    f.effect(t, "dust", w(16, "com") - t, x=540, y=G, s=2.0)
    ui(tag(w(16, "guerreiro"), w(16, "com") - 0.05, "GUERREIRO LENDÁRIO"))
    sfx((t, "whoosh", 0.7), (t + 0.5, "rise", 0.5))
    t = w(16, "com") - 0.05                                          # muscle close-ups
    put(bca, t, 540, G, expr="proud", **dict(BUFF, **FLEX))
    half = (w(16, "uma") - t) / 2
    sh(t, t + half, "gym", (330, G - 420, 2.6), (330, G - 420, 2.8), cast=["beto_careca"])
    sh(t + half, w(16, "uma") - 0.05, "gym", (750, G - 420, 2.6), (750, G - 420, 2.8), cast=["beto_careca"])
    f.effect(t, "shine", w(16, "uma") - t, x=330, y=G - 430, s=1.2)
    sfx((t, "pop", 0.5), (t + half, "pop", 0.5))
    t = w(16, "uma") - 0.05                                          # strength to destroy any monster
    put(bca, t, 540, G, expr="angry", **dict(BUFF, armR=90, elbR=0, armL=40, elbL=-110, lean=8))
    sh(t, w(16, "e") - 0.05, "city", med(540, 1.1), push(med(540, 1.1)), cast=["beto_careca"])
    f.effect(w(16, "destruir"), "burst", 0.6, x=900, y=G - 400, s=2.5)
    f.effect(w(16, "destruir"), "wave", 0.8, x=900, y=G - 400, s=0.6, color=0xFFD23C)
    bang(w(16, "destruir"), 0.14, 20)
    sfx((w(16, "destruir"), "punch", 1.0), (w(16, "destruir") + 0.05, "boom", 0.6))
    t = w(16, "e") - 0.05                                            # confident pose: "and the best part:"
    put(bca, t, 540, G, expr="smug", **dict(BUFF, **FISTS))
    sh(t, B1[16], "city", close(540, 1.1), push(close(540, 1.1)), cast=["beto_careca"])
    f.effect(t, "aura", B1[16] - t, x=540, y=G, s=1.1)
    t = B0[17]                                                       # Letícia, in love (his picture of it)
    put(let, t, 540, G, expr="love", **dict(armL=30, elbL=130, armR=30, elbR=130))
    sh(t, w(17, "olharia") - 0.05, "dream", close(540), push(close(540)), cast=["leticia"])
    f.effect(t, "hearts", w(17, "olharia") - t + 0.3, x=540, y=G - 520, s=1.4)
    sfx((t, "sparkle", 0.6))
    t = w(17, "olharia") - 0.05
    put(bca, t, 540, G, expr="smug", **dict(BUFF, **THINK))
    sh(t, B1[17], "city", close(540, 1.1), push(close(540, 1.1)), cast=["beto_careca"])
    f.effect(t, "aura", B1[17] - t, x=540, y=G, s=1.1)
    sfx((t + 0.2, "ding", 0.5))

    # ===================================================================== 7. the opportunity
    t = B0[18]                                                       # his big chance
    put(bca, t, 540, G, expr="smug", **dict(BUFF, **FISTS))
    sh(t, w(18, "um") - 0.05, "city", (540, 1000, 0.8), (540, 1000, 0.85), cast=["beto_careca"])
    sfx((t, "ding", 0.4))
    t = w(18, "um") - 0.05                                           # a monster appears: people run, cars dumped
    mon.at(t, 0, x=620, y=G + 1200, s=1.0, roar=0.0, arm=0.0, punch=0.0, flip=1)
    mon.at(t + 0.1, 0.8, "out", y=G - 20)
    mon.at(t + 0.9, 0.3, roar=1.0)
    for k, (cc, x) in enumerate(zip(cars, (120, 980, 1300))):
        cc.at(t, 0, x=x, y=G + 80, s=0.8, tilt=(-12 if k == 0 else 8), flip=(1 if k else -1))
    crowd_at(t, [(100, G + 160, 0.95), (350, G + 180, 1.0), (750, G + 180, 1.0), (1000, G + 160, 0.95)],
             names=["e1", "e2", "e4", "e7"], expr="shock", **ARMS_UP)
    for k, n in enumerate(["e1", "e2", "e4", "e7"]):
        A[n].walk(t + 0.1 * k, w(18, "e"), -500 if k < 2 else 1600, kind="run")
        A[n].at(t, 0, flip=-1 if k < 2 else 1)
    sh(t, w(18, "e") - 0.05, "city", (540, 900, 0.62), (540, 900, 0.68), cast=["e1", "e2", "e4", "e7"],
       props=["monster", "car0", "car1", "car2"])
    f.effect(t + 0.1, "dust", 1.4, x=620, y=G, s=3.0)
    f.shake(t + 0.1, 1.2, 18)
    sfx((t + 0.1, "boom", 1.0), (t + 0.9, "roar", 1.0))
    t = w(18, "e") - 0.05                                            # the roar
    mon.at(t, 0, roar=1.0)
    sh(t, w(18, "beto") + 0.5, "city", (620, G - 700, 1.4), (620, G - 700, 1.6), props=["monster"])
    f.effect(t, "speed", w(18, "beto") + 0.5 - t)
    f.shake(t, 0.8, 14)
    t = w(18, "beto") + 0.5                                          # Beto decides to show what he can do
    mon.at(t, 0, roar=0.0)
    put(bca, t, 540, G, expr="smug", **dict(BUFF, armL=120, elbL=-60, armR=120, elbR=-60))
    sh(t, w(18, "ele") - 0.05, "city", close(540, 1.1), push(close(540, 1.1)), cast=["beto_careca"])
    f.effect(t, "aura", w(18, "ele") - t, x=540, y=G, s=1.1)
    sfx((t + 0.2, "pop", 0.5), (t + 0.4, "pop", 0.4))
    t = w(18, "ele") - 0.05                                          # walking towards it: feet in slow motion
    put(bca, t, 300, G, expr="smug", flip=1, **BUFF)
    bca.walk(t, w(18, "confiante"), 600)
    sh(t, w(18, "confiante") - 0.05, "city", (450, G - 60, 2.4), (500, G - 60, 2.4), cast=["beto_careca"], e="lin")
    f.effect(t, "dust", w(18, "confiante") - t, x=420, y=G, s=0.8)
    sfx((t + 0.3, "metal_heavy", 0.4), (t + 1.0, "metal_heavy", 0.4))
    t = w(18, "confiante") - 0.05                                    # confident face
    put(bca, t, 540, G, expr="smug", **BUFF)
    sh(t, w(18, "enquanto") - 0.05, "city", close(540, 1.1), xclose(540, 1.1), cast=["beto_careca"], e="lin")
    f.effect(t, "aura", w(18, "enquanto") - t, x=540, y=G, s=1.1)

    # ===================================================================== 8. the crowd, Letícia (looks real)
    t = w(18, "enquanto") - 0.05
    crowd_at(t, [(-120, G + 60, 0.85), (140, G + 110, 0.9), (380, G + 60, 0.85), (700, G + 60, 0.85),
                 (940, G + 110, 0.9), (1200, G + 60, 0.85), (1450, G + 100, 0.9), (-380, G + 100, 0.9)], expr="joy")
    for i, n in enumerate(CROWD):
        cheer(A[n], t + 0.04 * i, w(18, "letícia") - 0.05)
    sh(t, w(18, "letícia") - 0.05, "city", (540, 1000, 0.7), (540, 1000, 0.78), cast=CROWD)
    ui(pow_(w(18, "gritando"), w(18, "letícia") - 0.05, "BETO! BETO! BETO!"))
    sfx((t, "applause", 0.8))
    t = w(18, "letícia") - 0.05                                      # Letícia in the crowd, impressed
    put(let, t, 540, G, expr="love", **dict(armL=30, elbL=130, armR=30, elbR=130))
    crowd_at(t, [(200, G - 40, 0.85), (880, G - 40, 0.85)], names=["e3", "e6"], expr="joy")
    cheer(A["e3"], t, B1[18])
    cheer(A["e6"], t, B1[18])
    sh(t, B1[18], "city", (540, 1130, 1.15), (540, 1100, 1.3), cast=["leticia", "e3", "e6"])
    f.effect(t, "hearts", B1[18] - t, x=540, y=G - 520, s=1.4)
    sfx((t, "sparkle", 0.5))
    t = B0[19]                                                       # time to attack: fist, epic pose
    put(bca, t, 540, G, expr="smug", **dict(BUFF, armR=60, elbR=150, armL=40, elbL=-110))
    bca.at(w(19, "hora"), 0.8, expr="angry", armR=40, elbR=-130, lean=-6)
    sh(t, B1[19], "city", med(540, 1.1), close(540, 1.1), cast=["beto_careca"], e="lin")
    f.effect(t, "aura", B1[19] - t, x=540, y=G, s=1.2)
    f.effect(w(19, "hora"), "rays", B1[19] - w(19, "hora"), x=540, y=G - 300, s=1.3)
    sfx((t, "rise", 0.7))

    # ===================================================================== 9. the first punch: reality
    t = B0[20]                                                       # the monster raises its arm... pause
    put(bca, t, 300, G + 40, s=0.75, expr="angry", lookx=1, **dict(BUFF, armR=90, elbR=0, armL=40, elbL=-110))
    mon.at(t, 0, x=820, y=G, s=0.9, roar=0.0, arm=0.0, punch=0.0, flip=1)
    mon.at(w(20, "interessado"), 0.8, arm=1.0)
    hit = w(20, "soco")
    mon.at(hit - 0.15, 0.15, "out", arm=0.0, punch=1.0)
    sh(t, hit, "city", (560, 1000, 0.72), (560, 1000, 0.76), cast=["beto_careca"], props=["monster"])
    f.effect(t, "aura", hit - t, x=300, y=G + 40, s=0.8)
    sfx((w(20, "interessado"), "whoosh", 0.4))
    t = hit                                                          # IMPACT: the music dies, the muscles vanish
    put(bca, t, 300, G + 40, s=0.75, expr="shock", buff=-0.3, lean=-40, **ARMS_UP)
    bca.at(t, 0.6, "out", x=-700, y=G - 500)
    sh(t, t + 0.6, "city", (400, 1000, 0.72), (300, 1000, 0.72), cast=["beto_careca"], props=["monster"])
    f.effect(t, "burst", 0.5, x=330, y=G - 300, s=2.4)
    f.effect(t, "flash", 0.3)
    bang(t, 0.2, 30)
    sfx((t, "punch", 1.0), (t + 0.05, "boom", 0.8), (t + 0.1, "fiiiu", 0.8))
    t = hit + 0.6                                                    # lands on the street
    put(bca, t, 900, G - 700, s=1.0, expr="shock", buff=-0.3, lean=-60, **ARMS_UP)
    bca.at(t, 0.45, "ease", x=720, y=G + 80, lean=-88, squash=0.85, expr="dizzy", armL=150, armR=150)
    sh(t, B1[20], "street", (540, 1150, 1.0), (540, 1150, 1.05), cast=["beto_careca"])
    f.effect(t + 0.45, "dust", 0.8, x=720, y=G + 80, s=1.4)
    bang(t + 0.45, 0.14, 24)
    sfx((t + 0.45, "bodyfall", 1.0))

    # ===================================================================== 10. reality
    LIE = dict(buff=-0.3, lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80)
    t = B0[21]                                                       # sprawled, defeated: no muscles at all
    put(bca, t, 720, expr="dizzy", **LIE)
    sh(t, w(21, "completamente") - 0.05, "street", (580, G - 20, 1.6), (580, G - 20, 1.75), cast=["beto_careca"])
    f.effect(t, "sparkle", B1[21] - t, x=450, y=G - 20, s=0.8, n=6, seed=33)
    t2 = w(21, "completamente") - 0.05
    sh(t2, B1[21], "street", (520, 1150, 1.0), (520, 1130, 1.08), cast=["beto_careca"])
    ui(tag(w(21, "derrotado"), B1[21], "MÚSCULOS: 0"))
    t = B0[22]                                                       # a few seconds of silence
    put(bca, t, 720, expr="dizzy", **LIE)
    crowd_at(t, [(120, G - 60, 0.8), (330, G - 80, 0.8), (760, G - 80, 0.8), (960, G - 60, 0.8)],
             names=["e1", "e2", "e3", "e8"], expr="shock")
    tmb.at(t, 0, x=-500, rot=0)
    tmb.at(t, B1[22] - t, "lin", x=1600, rot=720)
    sh(t, B1[22], "street", (540, 1080, 0.85), (540, 1080, 0.88), cast=["beto_careca", "e1", "e2", "e3", "e8"],
       props=["tumble"])
    sfx((t + 0.3, "crickets", 0.6))
    t = B0[23]                                                       # someone starts laughing...
    put(A["e7"], t, 540, G, expr="shock")
    laugh(A["e7"], w(23, "rir") - 0.2, w(23, "logo"), point=1)
    sh(t, w(23, "logo") - 0.05, "street", close(540), push(close(540)), cast=["e7"])
    sfx((w(23, "rir") - 0.2, "laugh_crowd", 0.35))
    t = w(23, "logo") - 0.05                                         # ...then everyone, pointing at Beto
    put(bca, t, 720, expr="teary", **LIE)
    crowd_at(t, [(-60, G - 60, 0.8), (160, G - 80, 0.8), (380, G - 90, 0.8), (700, G - 90, 0.8),
                 (920, G - 80, 0.8), (1140, G - 60, 0.8)], names=["e1", "e2", "e3", "e7", "e8", "e4"])
    for n, p_ in zip(["e1", "e2", "e3", "e7", "e8", "e4"], (1, 1, 1, -1, -1, -1)):
        laugh(A[n], t, B1[23], point=p_)
    sh(t, B1[23], "street", (540, 1080, 0.85), (540, 1060, 0.92), cast=["beto_careca", "e1", "e2", "e3", "e7", "e8", "e4"])
    sfx((t, "laugh_crowd", 1.0))
    t = B0[24]                                                       # friends, strangers... and Letícia
    put(A["e5"], t, 300, G, expr="joy")
    put(A["e6"], t, 780, G, expr="joy")
    laugh(A["e5"], t, w(24, "os"), point=1)
    laugh(A["e6"], t, w(24, "os"), point=-1)
    sh(t, w(24, "os") - 0.05, "street", (540, 1130, 1.1), cast=["e5", "e6"])
    t2 = w(24, "os") - 0.05
    put(A["e3"], t2, 300, G, expr="joy")
    put(A["e8"], t2, 780, G, expr="joy")
    laugh(A["e3"], t2, w(24, "até"), point=1)
    laugh(A["e8"], t2, w(24, "até"), point=-1)
    sh(t2, w(24, "até") - 0.05, "street", (540, 1130, 1.1), cast=["e3", "e8"])
    t3 = w(24, "até") - 0.05
    put(let, t3, 540, G, expr="joy")
    laugh(let, t3, B1[24], point=1)
    sh(t3, B1[24], "street", close(540), push(close(540)), cast=["leticia"])
    sfx((t, "laugh_crowd", 0.8), (t3, "laugh_crowd", 0.5))

    # ===================================================================== 11. the end: crying while they laugh
    BG = [(-80, G - 80, 0.75), (140, G - 100, 0.75), (360, G - 110, 0.75), (720, G - 110, 0.75),
          (940, G - 100, 0.75), (1160, G - 80, 0.75)]
    BGN = ["e1", "e2", "e3", "e7", "e8", "e4"]

    def crowd_laughing(t0, t1):
        crowd_at(t0, BG, names=BGN)
        for n, p_ in zip(BGN, (1, 1, 1, -1, -1, -1)):
            laugh(A[n], t0, t1, point=p_)
        put(let, t0, 540, G - 120, s=0.75)
        laugh(let, t0, t1, point=-1)

    t = B0[25]
    put(bca, t, 720, expr="sad", **LIE)
    crowd_laughing(t, B1[25])
    bca.at(w(25, "olhos") - 0.1, 0.4, expr="teary")
    sh(t, w(25, "olhos") - 0.05, "street", (540, 1080, 0.85), (540, 1100, 0.95), cast=BGN + ["leticia", "beto_careca"])
    sh(w(25, "olhos") - 0.05, B1[25], "street", (500, G - 30, 1.9), (500, G - 30, 2.1),
       cast=BGN + ["leticia", "beto_careca"])
    sfx((t, "laugh_crowd", 0.7))
    t = B0[26]                                                       # tries to get up, can't
    put(bca, t, 720, expr="effort", **LIE)
    bca.at(t + 0.3, 0.4, lean=-60, y=G + 40)
    bca.at(t + 0.9, 0.25, "ease", lean=-88, y=G + 80, expr="teary")
    crowd_laughing(t, B1[26])
    sh(t, B1[26], "street", (480, 1140, 1.15), (480, 1140, 1.2), cast=BGN + ["leticia", "beto_careca"])
    sfx((t + 1.15, "bodyfall", 0.6), (t + 1.2, "laugh_crowd", 0.8))
    t = B0[27]                                                       # cries harder, laughter grows
    put(bca, t, 720, expr="cry", **LIE)
    crowd_laughing(t, B1[27])
    sh(t, B1[27], "street", (540, 1080, 0.85), (540, 1060, 0.98), cast=BGN + ["leticia", "beto_careca"])
    sfx((t, "laugh_crowd", 1.0))
    t = B0[28]                                                       # final line: slow push to his crying face
    put(bca, t, 720, expr="cry", **LIE)
    crowd_laughing(t, BLACK)
    sh(t, BLACK, "street", (540, 1080, 0.95), (480, G - 30, 2.2), cast=BGN + ["leticia", "beto_careca"], e="lin")
    sfx((t, "laugh_crowd", 0.8), (t + 2.0, "laugh_crowd", 0.6))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))))

    # ===================================================================== captions (3 words, live word in yellow)
    for i, ln in enumerate(LN):
        ws_ = ln["words"]
        for g0 in range(0, len(ws_), 3):
            grp = [(ws_[j][0].strip('"'), ws_[j][1]) for j in range(g0, min(len(ws_), g0 + 3))]
            t1 = ws_[g0 + 3][1] if g0 + 3 < len(ws_) else min(we(i) + 0.6, B1[i] + 0.1, BLACK)
            f.captions.append([grp[0][1], t1, "", "words", grp])
    return f


# music: light comedy -> soft (mockery) -> light (training) -> epic (transformation .. the punch) -> silence -> soft
SECTIONS = [(0, "light"), (B0[8], "soft"), (B0[10], "light"), (w(14, "depois"), "epic")]


def make_music(path, dur):
    V.SECTIONS = SECTIONS + [(w(20, "soco"), "soft")]
    V.make_music(path, dur)
    wv = wave.open(path)
    sr, x = wv.getframerate(), np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float32)
    wv.close()
    tt = np.arange(len(x)) / sr
    hit, back = w(20, "soco"), B0[23]
    x *= np.interp(tt, [0, hit - 0.01, hit, back, back + 1.0, BLACK - 1.0, BLACK],
                   [1, 1, 0, 0, 0.7, 0.7, 0])                       # cut dead at the punch, sad tune with the laughs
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
