"""'Nessa cidade, todo mundo ganhava um superpoder aos 13 anos!': blow the candles and the power appears. Beto
blows... nothing. Alfredo gets super strength and becomes king of the school, until he touches Beto: Beto's power
switches other people's powers off. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice poder && python -m toon2d.beto_voice poder      word timings
python -m toon2d.poder --check                                         check_*.jpg
python -m toon2d.poder                                                 out.mp4
"""
import json
import os
import subprocess
import sys
import time

import skia

from . import scenes as S
from . import scenes3  # noqa: F401
from . import maejoao  # noqa: F401
from . import monstro  # noqa: F401
from . import heroes  # noqa: F401
from . import library  # noqa: F401  (glow, flash, coins fx)
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401
from . import amor_art as AA
from . import nome_art as NA
from . import alfredo_art as AL
from . import predio_art as PA
from . import queda_art as QA
from . import raiva_art as RA
from . import feio_art as FA
from . import clone_art as KA
from . import pais_art as PI
from . import poder_art as PO
from . import heroes as HE
from . import monstro as MO
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "poder")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 8.5                                                  # stay under 2:02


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
LOOKS = PI.looks(FA.looks(AL.looks(PA.looks(dict(ES.LOOKS)))))
HOLD = dict(armR=40, elbR=95)
SIGN = dict(armR=150, elbR=10)                                              # sign raised over the head
LIE = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80, expr="dizzy")




BLOW = dict(lean=8, squash=0.92, armL=20, armR=20, elbL=40, elbR=40)            # blowing the candles out
REACH = dict(armL=60, armR=60, elbL=10, elbR=10, lean=25)                        # bending down to the backpack


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "lucas", "professora", "prefeito", "mae_beto", "pai", "filho", "filha", "e1", "e2",
              "e3", "e5", "e7", "e8"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}

    def put(n, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        A[n].at(t, 0, **dict(REST, x=x, y=y, **kw))

    cuts = []
    cam = [(540, G - 400, 1.0)]

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease", top=True):
        if top:
            cam[0] = c0
        if t1 - t0 > 3.0:
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e, False)
            c2 = push(c1 or c0, 1.2)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e, False)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props) + list(BAL) + ["coroa"],
               e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto", z=2.3, y=G):
        return x, y - 410 * H[n] + 10, z

    def two(x, y=G, z=1.15):
        return x, y - 360, z

    def steps(t0, t1, gap=0.12, g=0.4, kind="step_concrete"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def gone(n, t):
        A[n].at(t, 0, x=-3000)

    def clear(t):
        for n in PEOPLE:
            gone(n, t)

    BAL = {k_: f.prop(k_, PI.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bvou", "VOU TE MOSTRAR O QUE|É UM PODER DE VERDADE!"), ("bnota", "NOTA 10!"),
                          ("bdevolve", "DEVOLVE O|MEU PODER!"), ("bfavor", "SÓ SE PEDIR|POR FAVOR!"),
                          ("babraco", "ABRAÇO?"), ("bmeu", "MEU PODER?!")]}

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    bolo = f.prop("bolo", PO.bolo13, x=-3000, y=G, s=0.75, lit=1.0, ph=0.0, z=50)
    bolo.at(0, END, "lin", ph=END)
    muro = f.prop("muro", PO.muro, x=-3000, y=G + 10, s=1.0, fall=0.0, z=-100)
    carro = f.prop("carro", PO.carro, x=-3000, y=G, s=1.0, tilt=0.0, z=60)
    coroa = f.prop("coroa", PO.coroa, x=-3000, y=G - 700, s=0.7, z=980)
    moch = f.prop("moch", PO.mochila, x=-3000, y=G, s=1.0, lift=0.0, z=60)
    latas = f.prop("latas", MO.latas, x=-3000, y=G, s=0.8, fall=0.0, z=-50)
    RULES = []

    def cake(t, x, s=0.75, lit=1.0):
        bolo.at(t, 0, x=x, s=s, lit=lit)

    def blow(n, t, tb):
        """n blows the candles at tb: puff of air, candles out."""
        A[n].at(tb - 0.25, 0.2, squash=1.05, lean=-4)
        A[n].at(tb, 0.15, **BLOW)
        A[n].at(tb + 0.5, 0.2, squash=1.0, lean=0)
        bolo.at(tb + 0.15, 0, lit=0.0)
        sfx((tb, "whoosh", 0.5))

    def laugh(names, t0, t1):
        for n in names:
            A[n].at(t0, 0.15, expr="joy", lean=-6)
            k = 0
            while t0 + 0.2 + k * 0.3 < t1:
                A[n].at(t0 + 0.2 + k * 0.3, 0.15, squash=0.94 if k % 2 == 0 else 1.0)
                k += 1
        sfx((t0, "laugh_crowd", 0.45))

    def crown(t0, t1, x, n="alfredo"):
        coroa.at(t0, 0, x=x, y=G - 525 * H[n] - 20)
        coroa.at(t1, 0, x=-3000)

    # ===================================================================== 1. hook: candles out, she flies (L0)
    m = w(0, "ganhava") - 0.1
    put("filha", 0.0, 380, expr="happy")
    cake(0.0, 660)
    blow("filha", 0.0, 0.2)
    A["filha"].at(0.55, 0, expr="joy", **ARMS_UP)
    A["filha"].at(0.6, 1.0, "out", y=G - 520, x=420)
    f.effect(0.4, "flash", 0.3)
    f.effect(0.5, "aura", m - 0.5, x=420, y=G - 260, s=0.9, color=0x74C0FC)
    for n, x, fl in (("e1", 120, 1), ("e2", 900, -1)):
        put(n, 0.0, x, expr="happy", flip=fl)
        A[n].at(0.6, 0.2, expr="shock", **ARMS_UP)
    sh(0.0, m, "party", two(520, z=0.85), push(two(520, z=0.85), 1.06), cast=PEOPLE, props=["bolo"])
    sfx((0.45, "zap", 0.6), (0.6, "fiiiu", 0.5))
    clear(m)
    bolo.at(m, 0, x=-3000)
    put("filho", m, 300, expr="joy", **ARMS_UP)
    put("e5", m, 780, expr="joy", flip=-1, y=G - 380, **ARMS_UP)
    f.effect(m + 0.05, "zap", B1[0] - m, x=300, y=G - 700, s=1.0)
    f.effect(m + 0.05, "aura", B1[0] - m, x=780, y=G - 380, s=0.8, color=0x74C0FC)
    f.effect(m + 0.3, "sparkle", B1[0] - m - 0.3, x=540, y=G - 800, s=1.2)
    sh(m, B1[0], "party", two(540, z=0.9), cast=PEOPLE)
    ui(pow_(w(0, "superpoder"), B1[0], "SUPERPODER!"))
    sfx((m + 0.1, "zap", 0.5), (w(0, "superpoder"), "rise", 0.5))
    RULES.append(rule(0.05, B1[0], "AOS 13 ANOS, TODO MUNDO GANHA UM SUPERPODER"))

    # ===================================================================== 2. blow the candles: power! (L1)
    t = B0[1]
    m = w(1, "e") - 0.05
    clear(t)
    put("filho", t, 380, expr="happy")
    cake(t, 660, lit=1.0)
    blow("filho", t, t + 0.6)
    sh(t, m, "party", (520, G - 420, 1.6), (520, G - 420, 1.7), cast=["filho"], props=["bolo"])
    bolo.at(m, 0, x=-3000)
    put("filho", m, 540, expr="joy", **FISTS)
    A["filho"].at(m + 0.1, 0.3, "back", buff=0.6)
    f.effect(m + 0.05, "flash", 0.3)
    f.effect(m + 0.1, "aura", B1[1] - m, x=540, y=G, s=0.9, color=0xFFD23C)
    sh(m, B1[1], "party", cl(540, "filho", 1.6), cl(540, "filho", 1.8), cast=["filho"])
    ui(pow_(w(1, "hora"), B1[1], "NA HORA!"))
    sfx((m + 0.05, "zap", 0.6), (m + 0.1, "rise", 0.4))
    RULES.append(rule(t, B1[1], "É SÓ SOPRAR AS VELINHAS E O PODER APARECE"))

    # ===================================================================== 3. Lucas: super speed (L2)
    t = B0[2]
    m = w(2, "nunca") - 0.1
    clear(t)
    put("lucas", t, -250, expr="joy", lean=20)
    A["lucas"].walk(t + 0.2, t + 1.5, 1350, kind="run")
    f.effect(t + 0.3, "speed", 0.9, x=540, y=G - 300, s=1.2)
    sh(t, m, "street", two(540, z=1.0), cast=PEOPLE)
    sfx((t + 0.3, "whoosh", 0.8), (t + 0.5, "fiiiu", 0.4))
    ui(tag(t + 0.3, m, "SUPERVELOCIDADE"))
    put("lucas", m, 1300, expr="smug", lean=20)
    A["lucas"].walk(m + 0.05, m + 0.4, 420, kind="run")
    A["lucas"].at(m + 0.4, 0.2, lean=0, **FISTS)
    put("professora", m, 800, expr="shock", flip=-1)
    f.effect(m + 0.05, "speed", 0.4, x=700, y=G - 300, s=0.8)
    sh(m, B1[2], "classroom", two(600, z=1.0), cast=PEOPLE)
    sfx((m + 0.05, "whoosh", 0.7), (m + 0.5, "ding", 0.5))
    ui(tag(m + 0.5, B1[2], "NUNCA MAIS ATRASADO"))

    # ===================================================================== 4. the teacher flies (L3)
    t = B0[3]
    m = w(3, "corrigia") - 0.1
    clear(t)
    put("professora", t, 540, y=G + 200, expr="joy", **ARMS_UP)
    A["professora"].at(t + 0.1, 1.2, "out", y=G - 260)
    f.effect(t + 0.1, "speed", 0.6, x=540, y=G - 100, s=0.8)
    sh(t, m, "sky", (540, G - 560, 1.0), (540, G - 600, 1.05), cast=["professora"])
    sfx((t + 0.1, "whoosh", 0.7))
    put("professora", m, 540, y=G - 260, expr="smug", hold=HE.hold_paper, **HOLD)
    for j in range(4):
        A["professora"].at(m + j * 0.5, 0.5, y=G - 290 if j % 2 == 0 else G - 250)
    sh(m, B1[3], "sky", cl(540, "professora", 1.5, y=G - 260), cl(540, "professora", 1.6, y=G - 260),
       cast=["professora"])
    bub("bnota", w(3, "provas"), B1[3], 760, 600, side=-1)
    sfx((w(3, "provas"), "ui_scratch", 0.5))

    # ===================================================================== 5. the mayor: eye lasers (L4)
    t = B0[4]
    tz = w(4, "raios")
    clear(t)
    put("prefeito", t, 280, expr="angry", lookx=0.7)
    latas.at(t, 0, x=830, fall=0.0)
    latas.at(tz + 0.25, 0.3, fall=1.0)
    for k in range(2):
        f.effect(tz - 0.1, "beam", 0.9, x=280 + 40 + k * 40, y=G - 520 * H["prefeito"] + 40, x2=800 + k * 40,
                 y2=G - 120, s=0.9, color=0xFF5A3C)
    f.effect(tz + 0.2, "burst", 0.5, x=830, y=G - 150, s=1.2, color=0xFFD23C)
    f.effect(tz + 0.3, "smoke", 1.4, x=830, y=G - 150, s=1.0)
    sh(t, B1[4], "praca", two(560, z=0.95), cast=PEOPLE, props=["latas"])
    ui(pow_(tz + 0.2, B1[4], "ZAP!"))
    sfx((tz - 0.1, "zap", 0.8), (tz + 0.25, "metal_heavy", 0.6))

    # ===================================================================== 6. Beto's big day (L5)
    t = B0[5]
    clear(t)
    latas.at(t, 0, x=-3000)
    put("beto", t, 380, expr="joy", **ARMS_UP)
    put("mae_beto", t, 120, expr="happy", **ARMS_UP)
    put("pai", t, 950, expr="happy", flip=-1, **ARMS_UP)
    cake(t, 660, lit=1.0)
    f.effect(t + 0.1, "confetti", B1[5] - t, x=540, y=0, s=1.0)
    sh(t, B1[5], "party", two(540, z=0.85), cast=PEOPLE, props=["bolo"])
    ui(tag(t + 0.1, B1[5], "BETO FAZ 13 ANOS!"))
    sfx((t + 0.1, "balloon_pop", 0.5), (t + 0.3, "ding", 0.5))

    # ===================================================================== 7. he blows... nothing (L6)
    t = B0[6]
    m = w(6, "e") - 0.1
    clear(t)
    put("beto", t, 380, expr="effort")
    cake(t, 660, lit=1.0)
    A["beto"].at(t + 0.2, 0.4, squash=1.08, lean=-6)
    blow("beto", t, t + 1.0)
    A["beto"].at(t + 1.0, 0.2, squash=0.85, lean=14)
    f.effect(t + 1.0, "puf", 0.8, x=640, y=G - 440, s=0.6)
    sh(t, m, "party", (520, G - 420, 1.6), (520, G - 420, 1.75), cast=["beto"], props=["bolo"])
    sfx((t + 1.0, "whoosh", 0.8))
    bolo.at(m, 0, x=-3000)
    put("beto", m, 540, expr="worried", looky=0.4, **PLEAD)
    A["beto"].at(m + 0.6, 0.3, expr="sad", lookx=0.4)
    f.effect(m + 0.2, "quest", B1[6] - m, x=620, y=G - 880, s=1.0)
    sh(m, B1[6], "party", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto"])
    ui(tag(w(6, "nada"), B1[6], "NADA..."))
    sfx((w(6, "nada"), "ui_error", 0.6))

    # ===================================================================== 8. all laugh: the boy with no power (L7)
    t = B0[7]
    m = w(7, "e") - 0.1
    clear(t)
    for n, x, fl in (("filho", 160, 1), ("filha", 380, 1), ("e1", 700, -1), ("lucas", 920, -1)):
        put(n, t, x, expr="joy", flip=fl, **POINT)
    laugh(["filho", "filha", "e1", "lucas"], t, m)
    sh(t, m, "party", two(540, z=0.9), cast=PEOPLE)
    ui(pow_(t + 0.1, m, "HAHAHA!"))
    clear(m)
    put("beto", m, 540, expr="cry")
    sh(m, B1[7], "party", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(tag(m + 0.1, B1[7], "O GAROTO SEM PODER"))
    sfx((m + 0.1, "deflate", 0.5))
    RULES.append(rule(t, m, "QUEM NÃO TEM PODER VIRA PIADA"))

    # ===================================================================== 9. Alfredo: super strength (L8)
    t = B0[8]
    m = w(8, "poder") - 0.1
    clear(t)
    put("alfredo", t, 380, expr="smug")
    cake(t, 680, lit=1.0)
    blow("alfredo", t, t + 0.5)
    sh(t, m, "party", (540, G - 460, 1.4), (540, G - 460, 1.5), cast=["alfredo"], props=["bolo"])
    bolo.at(m, 0, x=-3000)
    put("alfredo", m, 540, expr="smug", **FISTS)
    A["alfredo"].at(w(8, "superforça") - 0.3, 0.6, "back", buff=1.0, expr="proud", **dict(FISTS, armL=150,
                                                                                            armR=150, elbL=-100,
                                                                                            elbR=-100))
    f.effect(w(8, "superforça") - 0.3, "flash", 0.3)
    f.effect(m, "aura", B1[8] - m, x=540, y=G, s=1.2, color=0xFF6B3C)
    f.shake(w(8, "superforça"), 0.5, 10)
    sh(m, B1[8], "party", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    ui(pow_(w(8, "superforça"), B1[8], "SUPERFORÇA!"))
    sfx((w(8, "superforça") - 0.3, "grow", 0.6), (w(8, "superforça"), "boom", 0.5))

    # ===================================================================== 10. cars, walls, king of school (L9)
    t = B0[9]
    m1 = w(9, "quebrava") - 0.1
    m2 = w(9, "virou") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="proud", buff=1.0, **dict(ARMS_UP, elbL=60, elbR=60))
    carro.at(t, 0, x=540, y=G - 620, tilt=0.0)
    for j in range(3):
        carro.at(t + 0.2 + j * 0.5, 0.25, tilt=-6, y=G - 660)
        carro.at(t + 0.45 + j * 0.5, 0.25, tilt=6, y=G - 620)
    put("e2", t, 140, expr="shock")
    put("e3", t, 940, expr="shock", flip=-1)
    sh(t, m1, "street", (540, G - 560, 0.8), (540, G - 560, 0.85), cast=PEOPLE, props=["carro"])
    ui(tag(t + 0.1, m1, "LEVANTA CARROS"))
    sfx((t + 0.1, "metal_heavy", 0.6))
    carro.at(m1, 0, x=-3000)
    clear(m1)
    put("alfredo", m1, 260, expr="angry", buff=1.0, **FISTS)
    muro.at(m1, 0, x=760, fall=0.0)
    A["alfredo"].at(m1 + 0.3, 0.12, lean=14, **POINT)
    muro.at(m1 + 0.42, 0.9, "lin", fall=1.0)
    f.effect(m1 + 0.42, "burst", 0.4, x=560, y=G - 480, s=1.2)
    f.effect(m1 + 0.5, "dust", 1.0, x=760, y=G - 200, s=1.4)
    f.shake(m1 + 0.42, 0.5, 12)
    sh(m1, m2, "escola", two(520, z=0.9), cast=PEOPLE, props=["muro"])
    ui(pow_(m1 + 0.45, m2, "POW!"))
    sfx((m1 + 0.42, "punch", 0.8), (m1 + 0.5, "boom", 0.6))
    muro.at(m2, 0, x=-3000)
    clear(m2)
    put("alfredo", m2, 540, expr="proud", buff=1.0, **FISTS)
    crown(m2, B1[9], 540)
    for n, x, fl in (("filho", 130, 1), ("filha", 310, 1), ("e5", 770, -1), ("e7", 950, -1)):
        put(n, m2, x, expr="worried", flip=fl, lean=fl * 22)
    sh(m2, B1[9], "escola", two(540, z=0.9), cast=PEOPLE)
    ui(tag(m2 + 0.1, B1[9], "O REI DA ESCOLA"))
    sfx((m2 + 0.1, "ding", 0.6))
    RULES.append(rule(m1, m2, "O MAIS FORTE MANDA NA ESCOLA"))

    # ===================================================================== 11. the challenge (L10)
    t = B0[10]
    m = w(10, "na") - 0.1
    clear(t)
    put("alfredo", t, 760, expr="angry", flip=-1, buff=1.0, **POINT)
    put("beto", t, 280, expr="shock", lookx=0.5)
    sh(t, m, "praca", two(520, z=1.0), cast=PEOPLE)
    sfx((t + 0.2, "zap", 0.4))
    clear(m)
    for n, x, fl in (("e1", 100, 1), ("e2", 260, 1), ("lucas", 420, 1), ("filha", 660, -1), ("e5", 820, -1),
                     ("prefeito", 990, -1)):
        put(n, m, x, expr="joy", flip=fl, **ARMS_UP)
        for j in range(4):
            A[n].at(m + 0.1 + j * 0.3, 0.15, armL=130, armR=130)
            A[n].at(m + 0.25 + j * 0.3, 0.15, armL=160, armR=160)
    sh(m, B1[10], "praca", two(540, z=0.88), cast=PEOPLE)
    ui(pow_(m + 0.1, B1[10], "LUTA! LUTA!"))
    sfx((m + 0.1, "laugh_crowd", 0.4))

    # ===================================================================== 12. "a real power!" (L11)
    t = B0[11]
    clear(t)
    put("alfredo", t, 540, expr="angry", buff=1.0, **FISTS)
    A["alfredo"].talk(t + 0.05, B1[11] - 0.2)
    f.effect(t, "aura", B1[11] - t, x=540, y=G, s=1.2, color=0xFF6B3C)
    sh(t, B1[11], "praca", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"])
    bub("bvou", t + 0.05, B1[11], 540, 480)

    # ===================================================================== 13. Beto closes his eyes (L12)
    t = B0[12]
    m = w(12, "esperou") - 0.1
    clear(t)
    put("beto", t, 540, expr="worried")
    A["beto"].at(w(12, "fechou"), 0.2, blink=1.0, expr="effort", shake=0.6, **PLEAD)
    f.effect(t + 0.4, "sweat", B1[12] - t, x=540, y=G - 470, s=0.8)
    sh(t, m, "praca", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto"])
    put("beto", m, 300, expr="effort", blink=1.0, shake=0.6, **PLEAD)
    put("alfredo", m, 1250, expr="angry", flip=-1, buff=1.0, lean=-5, **FISTS)
    A["alfredo"].walk(m + 0.05, B1[12] + 0.2, 560, kind="run")
    steps(m + 0.05, B1[12], 0.12, 0.6)
    sh(m, B1[12], "praca", two(520, z=0.95), cast=PEOPLE)

    # ===================================================================== 14. he touches him: power gone (L13)
    t = B0[13]
    m = w(13, "superforça") - 0.1
    clear(t)
    put("beto", t, 330, expr="effort", blink=1.0, shake=0.6, **PLEAD)
    put("alfredo", t, 640, expr="angry", flip=-1, buff=1.0, **FISTS)
    tt = w(13, "encostou")
    A["alfredo"].at(tt - 0.15, 0.12, lean=-14, **POINT)
    f.effect(tt, "flash", 0.25)
    f.effect(tt, "burst", 0.4, x=460, y=G - 380, s=0.9, color=0x74C0FC)
    sh(t, m, "praca", two(500, z=1.15), cast=PEOPLE)
    sfx((tt, "hit_soft", 0.8), (tt, "zap", 0.6))
    put("alfredo", m, 540, expr="shock", buff=1.0)
    A["alfredo"].at(m + 0.15, 0.9, buff=0.0, squash=0.95)
    f.effect(m + 0.1, "drain", B1[13] - m, x=540, y=G - 400, x2=-100, y2=G - 400, s=1.0, color=0xFF6B3C)
    sh(m, B1[13], "praca", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    bub("bmeu", m + 0.6, B1[13], 540, 500)
    sfx((m + 0.15, "deflate", 0.8))

    # ===================================================================== 15. silence (L14)
    t = B0[14]
    clear(t)
    for n, x, fl in (("e1", 130, 1), ("e2", 330, 1), ("lucas", 540, 1), ("filha", 750, -1), ("prefeito", 950, -1)):
        put(n, t, x, expr="shock", flip=fl)
    sh(t, B1[14], "praca", two(540, z=0.9), cast=PEOPLE)
    ui(NA.suspense(t, B1[14], 120), tag(t + 0.05, B1[14], "SILÊNCIO..."))

    # ===================================================================== 16. Beto's power: switch others off (L15)
    t = B0[15]
    m = w(15, "ele") - 0.1
    clear(t)
    put("beto", t, 540, expr="shock", looky=0.4, **PLEAD)
    A["beto"].at(t + 0.6, 0.3, expr="joy")
    f.effect(t + 0.2, "aura", m - t, x=540, y=G, s=1.0, color=0x74C0FC)
    f.effect(t + 0.3, "sparkle", m - t - 0.3, x=540, y=G - 800, s=1.1)
    sh(t, m, "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(tag(t + 0.2, m, "O PODER DO BETO"))
    sfx((t + 0.2, "rise", 0.5))
    put("beto", m, 330, expr="smug", **POINT)
    put("lucas", m, 680, expr="smug", flip=-1, **FISTS)
    tt = w(15, "qualquer")
    A["lucas"].at(tt, 0.1, **dict(REST, expr="shock", hold=None))
    f.effect(tt, "burst", 0.4, x=520, y=G - 380, s=0.8, color=0x74C0FC)
    f.effect(tt + 0.1, "drain", B1[15] - tt - 0.1, x=620, y=G - 400, x2=1300, y2=G - 400, s=0.8,
             color=0xFFD23C)
    A["lucas"].at(tt + 0.5, 0.4, lean=-60, expr="dizzy", y=G + 40)
    sh(m, B1[15], "praca", two(480, z=1.1), cast=PEOPLE)
    sfx((tt, "zap", 0.6), (tt + 0.5, "bodyfall", 0.6))
    RULES.append(rule(m, B1[15], "QUEM ENCOSTA NO BETO PERDE O PODER"))

    # ===================================================================== 17. can't lift his own backpack (L16)
    t = B0[16]
    m = w(16, "nem") - 0.1
    clear(t)
    put("alfredo", t, 420, expr="effort", flip=1, **REACH)
    moch.at(t, 0, x=640, s=0.9, lift=0.0)
    moch.at(t, B1[16] - t, "lin", lift=1.0)
    A["alfredo"].at(t + 0.1, 0.1, shake=0.8)
    f.effect(t + 0.3, "sweat", m - t, x=420, y=G - 560, s=0.9)
    for n, x in (("filho", 900), ("e5", 1060)):
        put(n, t, x, expr="joy", flip=-1, **POINT)
    laugh(["filho", "e5"], t + 0.8, m)
    sh(t, m, "classroom", two(620, z=0.95), cast=PEOPLE, props=["moch"])
    put("alfredo", m, 500, expr="cry", shake=0.8, **REACH)
    sh(m, B1[16], "classroom", (580, G - 300, 1.8), (580, G - 300, 2.0), cast=["alfredo"], props=["moch"])
    ui(pow_(w(16, "mochila"), B1[16], "NEM A MOCHILA!"))
    sfx((m + 0.2, "laugh_crowd", 0.4))

    # ===================================================================== end: give it back, please, a hug?
    m1 = BLACK + 2.4
    m2 = m1 + 2.4
    clear(BLACK)
    moch.at(BLACK, 0, x=-3000)
    put("alfredo", BLACK, 720, expr="angry", flip=-1, **POINT)
    put("beto", BLACK, 300, expr="smug")
    A["alfredo"].talk(BLACK + 0.05, m1 - 0.3)
    sh(BLACK, m1, "praca", two(500, z=1.05), cast=PEOPLE)
    bub("bdevolve", BLACK + 0.05, m1, 720, 560, side=-1)
    A["beto"].at(m1, 0, expr="smug", **FISTS)
    A["alfredo"].at(m1, 0, expr="shock", armR=8, elbR=10)
    A["beto"].talk(m1 + 0.05, m2 - 0.3)
    sh(m1, m2, "praca", two(500, z=1.05), cast=PEOPLE)
    bub("bfavor", m1 + 0.05, m2, 320, 560)
    clear(m2)
    put("beto", m2, 540, expr="joy", **ARMS_UP)
    A["beto"].walk(m2 + 0.8, END, 700)
    for n, x0, dx in (("alfredo", 790, 900), ("lucas", 300, -900), ("prefeito", 1010, 900), ("professora", 70, -900)):
        put(n, m2, x0, expr="shock", flip=1 if dx > 0 else -1)
        A[n].walk(m2 + 0.6, m2 + 2.8, x0 + dx * 0.8, kind="run")
    steps(m2 + 0.6, m2 + 2.8, 0.12, 0.5)
    sh(m2, END, "praca", two(540, z=0.8), cast=PEOPLE, e="out")
    bub("babraco", m2 + 0.05, m2 + 1.4, 540, 560)
    ui(pow_(m2 + 0.8, m2 + 2.6, "SOCORRO!"), tag(m2 + 2.2, END, "NINGUÉM QUER ABRAÇAR O BETO"))
    sfx((m2 + 0.8, "whoosh", 0.6))
    RULES.append(rule(m1, m2, "NUNCA ENCOSTE NO BETO"))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "epic"), (B0[5], "light"), (B0[7], "soft"), (B0[8], "epic"), (B0[12], "dark"), (B0[15], "epic")]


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
