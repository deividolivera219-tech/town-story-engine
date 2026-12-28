"""'Beto ganhou dois padrinhos mágicos, mas se arrependeu!': at 14 everyone gets two magic godparents. Beto's take
every wish the worst way (schools vanish, then pop up inside houses; money buries his house; the whole city gets
obsessed with him), the city turns on him, and his last wish (no godparents ever) is the only one done perfectly.
The godparents are original designs (padrinhos_art). Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice padrinhos && python -m toon2d.beto_voice padrinhos   word timings
python -m toon2d.padrinhos --check                                            check_*.jpg
python -m toon2d.padrinhos                                                    out.mp4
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
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401  (registers quest fx)
from . import telao as TL
from . import amor_art as AA
from . import padrinhos_art as PA
from .engine import Film, render
from .gfx import fill
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "padrinhos")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 1.5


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
LOOKS = dict(ES.LOOKS)
CROWD = ["homem", "e5", "e7", "e3", "e1", "professora"]
WISH = dict(armL=150, elbL=20, armR=150, elbR=20)                      # arms up: making a wish


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "mae_beto", "lucas", "mae", "pai"] + CROWD
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet = A["beto"]

    def put(n, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        A[n].at(t, 0, **dict(REST, x=x, y=y, **kw))

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease"):
        if t1 - t0 > 3.0:
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e)
            c2 = push(c1 or c0, 1.2)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto", z=2.3, y=G):
        return x, y - 410 * H[n] + 10, z

    def two(x, y=G, z=1.2):
        return x, y - 360, z

    def steps(t0, t1, gap=0.12, g=0.4, kind="step_concrete"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    # ------------------------------------------------------------------ props
    def fada(name, kind):
        p = f.prop(name, PA.padrinho, x=-3000, y=G - 450, s=0.55, ph=0.0, kind=kind, mood=0, zap=0.0, a=1.0,
                   flip=1.0, z=300)
        p.at(0, END, "lin", ph=END)
        return p

    P1, P2, Q1, Q2 = fada("p1", 0), fada("p2", 1), fada("q1", 0), fada("q2", 1)
    PP, QQ = ["p1", "p2"], ["q1", "q2"]

    def fadas(t, x1, x2, y=G - 470, s=0.55, mood=0, a=1.0, pair=(P1, P2)):
        pair[0].at(t, 0, x=x1, y=y, s=s, mood=mood, a=a, flip=1.0)
        pair[1].at(t, 0, x=x2, y=y, s=s, mood=mood, a=a, flip=-1.0)

    def zap(t, pair=(P1, P2), big=False):
        for p in pair:
            p.at(t, 0.15, "out", zap=1.0, mood=3)
            p.at(t + 0.7, 0.3, zap=0.0)
        sfx((t, "sparkle", 0.6), (t + 0.05, "zap", 0.4 if not big else 0.7))

    escola = f.prop("escola", PA.escolinha, x=-3000, y=G - 30, s=0.9, a=1.0, z=-400)
    buraco = f.prop("buraco", PA.buraco, x=-3000, y=G - 30, s=1.0, a=1.0, z=-400)
    pilha = f.prop("pilha", PA.pilha, x=-3000, y=G + 60, s=1.0, h=0.0, z=-100)
    pilha2 = f.prop("pilha2", PA.pilha, x=-3000, y=G + 60, s=0.6, h=0.0, z=-100)
    bolo = f.prop("bolo", PA.bolo, x=-3000, y=G + 60, s=1.0, ph=0.0, z=100)
    bolo.at(0, END, "lin", ph=END)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=900)
           for k_, t_ in [("bsomos", "SOMOS SEUS PADRINHOS!"), ("bestudar", "NUNCA MAIS ESTUDAR!"),
                          ("bnormal", "VOLTA TUDO AO NORMAL!"), ("brico", "QUERO SER MILIONÁRIO!"),
                          ("bgostem", "QUE TODOS GOSTEM DE MIM!"), ("bbeto", "BETOOO!"),
                          ("beles", "A CULPA É DELES!"), ("bfim", "NADA DE PADRINHOS!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.6):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    def gone(p, t):
        p.at(t, 0, x=-3000)

    # ===================================================================== 1. the city of godparents (L0)
    t = 0.0                                                                  # hook: two godparents burst in
    put("lucas", t, 540, expr="happy")
    bolo.at(t, 0, x=540, y=G + 120, s=0.8)
    fadas(t, 300, 780, y=-400, pair=(Q1, Q2))
    Q1.at(0.1, 0.45, "back", y=G - 520)
    Q2.at(0.3, 0.45, "back", y=G - 520)
    A["lucas"].at(0.55, 0.25, "back", expr="joy", jump=50, **ARMS_UP)
    A["lucas"].at(0.9, 0.2, jump=0)
    f.effect(0.5, "flash", 0.3, x=540, y=G - 600, s=2.0)
    f.effect(0.55, "sparkle", 1.2, x=540, y=G - 600, s=1.4)
    sh(t, w(0, "completavam") - 0.05, "praca", (540, G - 450, 1.1), (540, G - 450, 1.17), cast=["lucas"],
       props=QQ + ["bolo"], e="out")
    sfx((0.1, "whoosh", 0.7), (0.5, "sparkle", 0.7), (0.55, "ui_maximize", 0.5))
    t = w(0, "completavam") - 0.05                                           # 14 candles, two godparents
    sh(t, w(0, "dois") - 0.05, "praca", (540, G - 260, 2.0), (540, G - 260, 2.2), cast=["lucas"], props=["bolo"])
    ui(tag(w(0, "14") - 0.1, w(0, "dois") - 0.05, "14 ANOS"))
    sfx((w(0, "14"), "ui_pop", 0.5))
    t = w(0, "dois") - 0.05
    fadas(t, 330, 750, y=G - 560, s=0.7, pair=(Q1, Q2))
    zap(w(0, "realizar"), (Q1, Q2))
    put("lucas", t, 540, expr="joy")
    f.effect(w(0, "desejos"), "confetti", 1.0, x=540, y=G - 800, s=1.0)
    sh(t, B1[0], "praca", two(540, z=1.2), push(two(540, z=1.2), 1.06), cast=["lucas"], props=QQ)
    ui(rule(0.05, B1[0], "TODAS AS PESSOAS RECEBEM DOIS PADRINHOS MÁGICOS QUANDO COMPLETAM 14 ANOS"))
    for p in (Q1, Q2, bolo):
        gone(p, B1[0])

    # ===================================================================== 2. Beto turns 14 (L1)
    cama = f.prop("cama", TL.bed_beto, x=-3000, y=G + 40, s=0.8, ph=0.0, talk=1.0, teddy=1.0, bub=0.0, z=0)
    cama.at(0, END, "lin", ph=END)
    t = B0[1]
    cama.at(t, 0, x=560)
    sh(t, w(1, "acordou") + 0.1, "room", (560, G - 280, 1.4), (560, G - 280, 1.5), cast=[], props=["cama"])
    gone(cama, w(1, "acordou") + 0.1)
    t = w(1, "acordou") + 0.1                                                # up and happy
    put("beto", t, 540, expr="joy", jump=0)
    bet.at(t + 0.1, 0.25, "back", jump=70, **ARMS_UP)
    bet.at(t + 0.45, 0.2, jump=0)
    sh(t, w(1, "tinha") - 0.05, "room", two(540, z=1.3), push(two(540, z=1.3), 1.06), cast=["beto"])
    sfx((t + 0.1, "boing", 0.5))
    t = w(1, "tinha") - 0.05                                                 # the cake
    bolo.at(t, 0, x=540, y=G + 150, s=0.9)
    put("beto", t, 540, expr="joy", **ARMS_UP)
    f.effect(w(1, "14"), "confetti", 1.2, x=540, y=G - 800, s=1.1)
    sh(t, B1[1], "room", (540, G - 380, 1.45), (540, G - 380, 1.55), cast=["beto"], props=["bolo"])
    ui(pow_(w(1, "14") - 0.05, B1[1], "14 ANOS!"))
    sfx((w(1, "14"), "applause", 0.4), (w(1, "14"), "ui_confirm", 0.5))
    gone(bolo, B1[1])

    # ===================================================================== 3. the godparents appear (L2)
    t = B0[2]
    put("beto", t, 540, expr="happy")
    fadas(t, 270, 810, a=0.0)
    for p, tt in ((P1, w(2, "dois")), (P2, w(2, "seres"))):
        p.at(tt, 0.3, "back", a=1.0, mood=3)
        f.effect(tt, "puf", 0.5, x=270 if p is P1 else 810, y=G - 520, s=0.7)
        sfx((tt, "puf", 0.6))
    bet.at(w(2, "dois") + 0.05, 0.25, "back", expr="shock", jump=60)
    bet.at(w(2, "dois") + 0.4, 0.2, jump=0)
    f.shake(w(2, "dois"), 0.3, 10)
    sh(t, w(2, "apareceram") - 0.05, "room", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto"],
       props=PP)
    t = w(2, "apareceram") - 0.05                                            # "we're your godparents!"
    fadas(t, 360, 720, y=G - 560, s=0.8, mood=3)
    bub("bsomos", t + 0.1, B1[2], 540, G - 1000, s=0.55)
    sh(t, B1[2], "room", (540, G - 620, 1.4), (540, G - 620, 1.5), cast=[], props=PP + ["bsomos"])
    ui(rule(B0[2] + 0.05, B1[3], "OS PADRINHOS CONSEGUEM REALIZAR DESEJOS USANDO MAGIA"))

    # ===================================================================== 3b. anything at all (L3)
    t = B0[3]
    put("beto", t, 540, expr="shock")
    bet.at(w(3, "impressionado"), 0.3, "back", expr="joy")
    f.effect(w(3, "impressionado"), "stars", 1.0, x=540, y=G - 620, s=0.9)
    sh(t, w(3, "descobriu") - 0.05, "room", cl(540, z=2.2), push(cl(540, z=2.2), 1.08), cast=["beto"])
    t = w(3, "descobriu") - 0.05                                             # a demo: they zap a pile of gifts
    fadas(t, 300, 780, mood=3)
    put("beto", t, 540, expr="joy", **ARMS_UP)
    zap(w(3, "desejar"))
    f.effect(w(3, "desejar") + 0.1, "coins", 1.2, x=540, y=G - 700, s=1.0)
    f.effect(w(3, "qualquer"), "confetti", 1.0, x=540, y=G - 800, s=1.0)
    sh(t, B1[3], "room", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto"], props=PP)

    # ===================================================================== 4. wish 1: no more school (L4, L5)
    t = B0[4]
    fadas(t, 300, 780, mood=0)
    put("beto", t, 540, expr="smug", **WISH)
    bub("bestudar", t + 0.1, B1[4], 540, G - 690, s=0.5)
    zap(w(4, "estudar"))
    sh(t, B1[4], "room", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto"], props=PP + ["bestudar"])
    ui(rule(B0[4] + 0.05, B1[5] - 0.0, "OS PADRINHOS DEVEM TENTAR REALIZAR OS DESEJOS DE SEUS AFILHADOS"))
    t = B0[5]                                                                # the school vanishes
    escola.at(t, 0, x=540, a=1.0)
    escola.at(w(5, "desapareceram"), 0.2, a=0.0)
    buraco.at(t, 0, x=-3000)
    buraco.at(w(5, "desapareceram") + 0.1, 0, x=540)
    for n, x in [("e1", 180), ("e3", 900)]:
        put(n, t, x, y=G + 60, expr="happy")
        A[n].at(w(5, "desapareceram") + 0.2, 0.25, "back", expr="shock", jump=40)
        A[n].at(w(5, "desapareceram") + 0.5, 0.2, jump=0)
    f.effect(w(5, "desapareceram"), "puf", 0.8, x=540, y=G - 400, s=1.6)
    sh(t, B1[5], "street", (540, G - 460, 1.0), (540, G - 460, 1.07), cast=["e1", "e3"], props=["escola", "buraco"])
    sfx((w(5, "desapareceram"), "puf", 0.8), (w(5, "desapareceram") + 0.1, "fiiiu", 0.5))

    # ===================================================================== 5. the angry city (L6)
    t = B0[6]
    for n, x in [("homem", 250), ("professora", 540), ("e5", 830)]:
        put(n, t, x, y=G + 60, expr="angry", **ARMS_UP)
        A[n].at(t + 0.4, 0.15, jump=30)
        A[n].at(t + 0.6, 0.15, jump=0)
    sh(t, w(6, "ninguém") - 0.05, "street", (540, G - 430, 1.05), (540, G - 430, 1.1),
       cast=["homem", "professora", "e5"], props=["buraco"])
    sfx((t + 0.3, "ui_error", 0.5))
    t = w(6, "ninguém") - 0.05                                               # Beto: oops
    put("beto", t, 540, expr="worried", looky=0.2)
    f.effect(t + 0.1, "sweat", B1[6] - t, x=630, y=G - 620, s=0.8)
    sh(t, B1[6], "street", cl(540, z=2.2), push(cl(540, z=2.2), 1.06), cast=["beto"])
    gone(buraco, B1[6])

    # ===================================================================== 6. wish 2: back to normal (L7, L8)
    t = B0[7]
    fadas(t, 300, 780, mood=0)
    put("beto", t, 540, expr="worried", **WISH)
    bub("bnormal", t + 0.1, B1[7], 540, G - 690, s=0.5)
    zap(w(7, "normal"))
    sh(t, B1[7], "street", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto"], props=PP + ["bnormal"])
    ui(rule(B0[7] + 0.05, B1[7], "OS DESEJOS PODEM PROVOCAR CONSEQUÊNCIAS INESPERADAS"))
    t = B0[8]                                                                # a school inside the living room
    put("mae", t, 220, expr="happy")
    put("pai", t, 880, expr="happy", flip=-1)
    escola.at(t, 0, x=-3000, s=0.9, a=0.0)
    escola.at(w(8, "fizeram"), 0, x=540, a=1.0, s=1.05)
    f.effect(w(8, "fizeram"), "puf", 0.7, x=540, y=G - 400, s=1.8)
    for n in ("mae", "pai"):
        A[n].at(w(8, "fizeram") + 0.1, 0.25, "back", expr="shock", jump=40, **ARMS_UP)
        A[n].at(w(8, "fizeram") + 0.4, 0.2, jump=0)
    f.shake(w(8, "fizeram"), 0.4, 14)
    sh(t, w(8, "aparecerem") - 0.05, "sala_casa", (540, G - 440, 1.0), (540, G - 440, 1.06), cast=["mae", "pai"],
       props=["escola"])
    sfx((w(8, "fizeram"), "puf", 0.7), (w(8, "fizeram") + 0.05, "boom", 0.5))
    t = w(8, "aparecerem") - 0.05                                            # another house: the kitchen
    escola.at(t, 0, x=600, s=1.0)
    put("e5", t, 180, expr="shock", **ARMS_UP)
    sh(t, w(8, "dos") - 0.05, "kitchen", (520, G - 440, 1.05), (520, G - 440, 1.1), cast=["e5"], props=["escola"])
    ui(tag(t + 0.1, w(8, "dos") - 0.05, "DENTRO DAS CASAS"))
    t = w(8, "dos") - 0.05                                                   # the godparents: oops
    fadas(t, 380, 700, y=G - 560, s=0.8, mood=2)
    sh(t, B1[8], "kitchen", (540, G - 620, 1.4), (540, G - 620, 1.5), cast=[], props=PP)
    sfx((t + 0.1, "ui_question", 0.4))
    gone(escola, B1[8])
    ui(rule(B0[9] + 0.05, B1[10], "OS PADRINHOS DE BETO INTERPRETAM SEUS DESEJOS DE MANEIRA DESASTROSA"))

    # ===================================================================== 7. wish 3: millionaire (L9, L10)
    t = B0[9]
    fadas(t, 300, 780, mood=0)
    put("beto", t, 540, expr="effort", **WISH)
    bub("brico", t + 0.1, B1[9], 540, G - 690, s=0.5)
    zap(w(9, "milionário"))
    sh(t, B1[9], "house_simple", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto"], props=PP + ["brico"])
    t = B0[10]                                                               # it rains money
    put("beto", t, 540, expr="joy", **ARMS_UP)
    sh(t, w(10, "que") - 0.05, "house_simple", two(540, z=1.25), push(two(540, z=1.25), 1.06), cast=["beto"])
    ui(PA.chuva_dinheiro(t, B1[10]))
    sfx((t + 0.1, "coin", 0.6), (t + 0.5, "coin", 0.5), (t + 0.9, "coin", 0.5))
    t = w(10, "que") - 0.05                                                  # the house gets buried
    pilha.at(t, 0, x=540, h=0.15, s=1.1)
    pilha.at(t, B1[10] - t - 0.3, "out", h=0.85)
    put("beto", t, 540, y=G - 300, expr="shock", **ARMS_UP)
    bet.at(t, B1[10] - t - 0.3, "out", y=G - 1080)
    sh(t, B1[10], "house_simple", (540, G - 650, 0.75), (540, G - 750, 0.8), cast=["beto"], props=["pilha"])
    sfx((t + 0.2, "grow", 0.6), (w(10, "soterrada"), "boom", 0.5))
    gone(pilha, B1[10])

    # ===================================================================== 8. mom is furious (L11 part 1) / wish 4
    t = B0[11]
    pilha.at(t, 0, x=250, h=0.45, s=0.7)
    pilha2.at(t, 0, x=830, h=0.55, s=0.7)
    put("mae_beto", t, 640, expr="angry", flip=-1, **FISTS)
    put("beto", t, 380, expr="worried", lookx=0.6, squash=0.92)
    A["mae_beto"].talk(t + 0.1, w(11, "que"))
    sh(t, w(11, "que") - 0.05, "sala_casa", (540, G - 420, 1.05), (540, G - 420, 1.1), cast=["beto", "mae_beto"],
       props=["pilha", "pilha2"])
    ui(tag(t + 0.05, w(11, "que") - 0.05, "A MÃE DE BETO"))
    sfx((t + 0.1, "ui_error", 0.5))
    gone(pilha, w(11, "que") - 0.05)
    gone(pilha2, w(11, "que") - 0.05)
    t = w(11, "que") - 0.05                                                  # wish 4: everyone likes me
    fadas(t, 300, 780, mood=0)
    put("beto", t, 540, expr="worried", **WISH)
    bub("bgostem", t + 0.05, B1[11], 540, G - 690, s=0.45)
    zap(w(11, "dele"))
    sh(t, B1[11], "sala_casa", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto"], props=PP + ["bgostem"])

    # ===================================================================== 9-10. obsessed city (L12)
    t = B0[12]
    put("beto", t, 540, expr="smile")
    for n, x in [("homem", 180), ("e5", 340), ("e7", 740), ("e3", 900)]:
        put(n, t, x, expr="joy", lookx=0.7 if x < 540 else -0.7, flip=1 if x < 540 else -1)
        A[n].walk(w(12, "pessoas"), w(12, "obcecadas"), 380 if x < 540 else 700)
    f.effect(w(12, "pessoas"), "hearts", 1.6, x=540, y=G - 650, s=1.2)
    bet.at(w(12, "obcecadas") - 0.2, 0.3, expr="shock", squash=0.9)
    sh(t, w(12, "obcecadas") - 0.05, "street", (540, G - 430, 1.05), (540, G - 430, 1.12),
       cast=["beto", "homem", "e5", "e7", "e3"])
    sfx((w(12, "pessoas"), "sparkle", 0.4), (w(12, "pessoas") + 0.2, "laugh_crowd", 0.3))
    t = w(12, "obcecadas") - 0.05                                            # squeezed in a hug
    put("beto", t, 540, expr="shock", **ARMS_UP)
    for n, x in [("homem", 380), ("e5", 450), ("e7", 630), ("e3", 700)]:
        put(n, t, x, expr="joy", lean=12 if x < 540 else -12, armL=75, elbL=70, armR=75, elbR=70)
    bub("bbeto", t + 0.1, w(12, "começarem"), 540, G - 820, s=0.7)
    f.effect(t + 0.1, "hearts", 1.2, x=540, y=G - 600, s=1.0)
    sh(t, w(12, "começarem") - 0.05, "street", two(540, z=1.35), push(two(540, z=1.35), 1.06),
       cast=["beto", "homem", "e5", "e7", "e3"], props=["bbeto"])
    t = w(12, "começarem") - 0.05                                            # running from the love
    put("beto", t, 450, expr="shock", lean=15)
    bet.walk(t, B1[12], 1000, kind="run")
    for k, (n, x) in enumerate([("homem", 120), ("e5", -20), ("e7", -160), ("e3", -300)]):
        put(n, t, x, expr="joy", lean=12, armL=150, elbL=10)
        A[n].walk(t, B1[12], x + 520, kind="run")
    f.effect(t, "hearts", B1[12] - t, x=300, y=G - 600, s=1.0)
    sh(t, B1[12], "street", (560, G - 420, 1.0), (700, G - 420, 1.05), cast=["beto", "homem", "e5", "e7", "e3"])
    steps(t, B1[12])
    ui(rule(B0[12] + 0.05, B1[12], "OS PADRINHOS PODEM REALIZAR DESEJOS CAPAZES DE AFETAR TODA A CIDADE"))

    # ===================================================================== 11. the city hates Beto (L13)
    t = B0[13]                                                               # the mess everywhere
    escola.at(t, 0, x=760, s=0.75, a=1.0)
    pilha.at(t, 0, x=250, h=0.4, s=0.6)
    for n, x in [("homem", 200), ("professora", 420)]:
        put(n, t, x, y=G + 60, expr="angry", lookx=0.6, **FISTS)
    sh(t, w(13, "completamente") - 0.05, "bairro", (540, G - 450, 1.0), (540, G - 450, 1.06),
       cast=["homem", "professora"], props=["escola", "pilha"])
    t = w(13, "completamente") - 0.05                                        # they all point at Beto
    gone(escola, t)
    gone(pilha, t)
    put("beto", t, 820, expr="worried", flip=-1, lookx=-0.5)
    for n, x in [("homem", 160), ("e5", 330), ("e7", 500)]:
        put(n, t, x, expr="angry", **POINT)
    sh(t, w(13, "absurdas") - 0.05, "bairro", (520, G - 430, 1.05), (520, G - 430, 1.1),
       cast=["beto", "homem", "e5", "e7"])
    ui(pow_(w(13, "revoltados"), w(13, "absurdas") - 0.05, "FOI O BETO!"))
    sfx((w(13, "revoltados"), "boom", 0.4))
    t = w(13, "absurdas") - 0.05
    put("homem", t, 540, expr="angry", **FISTS)
    A["homem"].talk(t + 0.1, B1[13] - 0.1)
    sh(t, B1[13], "bairro", cl(540, "homem", 2.2), push(cl(540, "homem", 2.2), 1.06), cast=["homem"])

    # ===================================================================== 12. nobody believes him (L14)
    t = B0[14]
    put("beto", t, 330, expr="worried", lookx=0.7, **POINT)
    fadas(t, 640, 860, mood=0)
    bub("beles", t + 0.1, w(14, "mas"), 330, G - 700, s=0.6)
    bet.talk(w(14, "explicar"), w(14, "mas") - 0.1)
    sh(t, w(14, "mas") - 0.05, "bairro", two(560, z=1.15), push(two(560, z=1.15), 1.06), cast=["beto"],
       props=PP + ["beles"])
    t = w(14, "mas") - 0.05                                                  # ...but they vanish, and nobody buys it
    for n, x in [("homem", 600), ("e5", 780), ("e7", 950)]:
        put(n, t, x, expr="angry", flip=-1, **FISTS)
        A[n].at(t + 0.2, 0.3, shake=0.4)
    put("beto", t, 300, expr="shock", **POINT)
    fadas(t, 120, 260, y=G - 700, a=0.0)
    sh(t, B1[14], "bairro", (560, G - 430, 1.05), (560, G - 430, 1.1), cast=["beto", "homem", "e5", "e7"])
    ui(tag(t + 0.1, B1[14], "NINGUÉM VÊ OS PADRINHOS"))
    sfx((t + 0.1, "ui_error", 0.5))

    # ===================================================================== 13. the chase (L15)
    t = B0[15]
    put("beto", t, 500, expr="shock", lean=15)
    bet.walk(t, B1[15], 1150, kind="run")
    for k, (n, x) in enumerate([("homem", 150), ("e5", 0), ("e7", -150), ("e3", -300), ("e1", -450),
                                ("professora", -600)]):
        put(n, t, x, y=G - 20, expr="angry", lean=12, armL=150, elbL=10)
        A[n].walk(t, B1[15], x + 620, kind="run")
    f.effect(t, "speed", B1[15] - t, x=540, y=G - 300, s=1.0)
    sh(t, B1[15], "street", (600, G - 420, 0.95), (800, G - 420, 1.0), cast=["beto"] + CROWD)
    steps(t, B1[15], 0.09, 0.45)
    sfx((t, "whoosh", 0.6))

    # ===================================================================== 14. the last wish (L16, L17)
    t = B0[16]                                                               # cornered
    put("beto", t, 540, expr="shock", **ARMS_UP)
    for n, x in [("homem", 140), ("e5", 280), ("e7", 800), ("e3", 940)]:
        put(n, t, x, expr="angry", lean=10 if x < 540 else -10, flip=1 if x < 540 else -1, armL=150, elbL=10)
        A[n].walk(t, w(16, "beto"), x + (90 if x < 540 else -90))
    sh(t, w(16, "beto") - 0.05, "house_simple", (540, G - 430, 1.05), (540, G - 430, 1.12),
       cast=["beto", "homem", "e5", "e7", "e3"])
    sfx((t + 0.2, "ui_error", 0.4))
    t = w(16, "beto") - 0.05
    put("beto", t, 540, expr="effort")
    f.effect(t + 0.2, "aura", B1[16] - t, x=540, y=G - 300, s=1.0)
    sh(t, B1[16], "house_simple", cl(540, z=2.2), push(cl(540, z=2.3), 1.08), cast=["beto"])
    t = B0[17]                                                               # the wish
    fadas(t, 300, 780, mood=1)
    put("beto", t, 540, expr="angry", **WISH)
    bub("bfim", t + 0.1, B1[17], 540, G - 690, s=0.5)
    f.effect(t + 0.2, "rays", B1[17] - t, x=540, y=G - 500, s=1.6)
    sh(t, B1[17], "house_simple", two(540, z=1.15), push(two(540, z=1.2), 1.06), cast=["beto"], props=PP + ["bfim"])
    sfx((t + 0.2, "rise", 0.6))
    ui((B0[16], B1[18], lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x1A1030, 90))),
       rule(B0[17] + 0.05, w(19, "e") - 0.05, "O DESEJO FINAL DE BETO FAZ TODOS OS PADRINHOS MÁGICOS DEIXAREM DE EXISTIR"))

    # ===================================================================== 15. the only wish that worked (L18 - L20)
    t = B0[18]
    fadas(t, 380, 700, y=G - 560, s=0.8, mood=3)
    zap(w(18, "realizaram"), big=True)
    f.effect(w(18, "perfeitamente"), "flash", 0.5, x=540, y=G - 600, s=2.5)
    f.effect(w(18, "realizaram"), "beam", 1.2, x=540, y=G - 700, s=1.2)
    sh(t, B1[18], "house_simple", (540, G - 620, 1.4), (540, G - 620, 1.55), cast=[], props=PP)
    ui(pow_(w(18, "perfeitamente"), B1[18], "PERFEITO!"))
    sfx((w(18, "perfeitamente"), "boom", 0.6))
    t = B0[19]                                                               # they fade away; the city is back
    fadas(t, 380, 700, y=G - 560, s=0.8, mood=0)
    for p in (P1, P2):
        p.at(t + 0.2, 1.2, a=0.0)
    f.effect(t + 0.2, "sparkle", 1.4, x=540, y=G - 650, s=1.4)
    sh(t, w(19, "e") - 0.05, "house_simple", (540, G - 620, 1.4), (540, G - 620, 1.45), cast=[], props=PP)
    sfx((t + 0.2, "powerdown", 0.6))
    t = w(19, "e") - 0.05
    escola.at(t, 0, x=540, s=0.9, a=1.0)
    for n, x in [("e1", 180), ("e3", 900)]:
        put(n, t, x, y=G + 60, expr="happy")
    f.effect(t + 0.1, "sparkle", 1.0, x=540, y=G - 500, s=1.3)
    sh(t, B1[19], "street", (540, G - 460, 1.0), (540, G - 460, 1.06), cast=["e1", "e3"], props=["escola"])
    ui(tag(t + 0.1, B1[19], "TUDO NORMAL"))
    gone(escola, B1[19])
    t = B0[20]                                                               # everyone stares at Beto
    put("beto", t, 540, expr="neutral")
    for n, x in [("homem", 150), ("e5", 300), ("e7", 780), ("e3", 930)]:
        put(n, t, x, y=G - 40, expr="neutral", lookx=0.8 if x < 540 else -0.8, flip=1 if x < 540 else -1)
    bet.at(w(20, "entender"), 0.3, expr="worried", **SHRUG)
    f.effect(w(20, "entender"), "quest", END - w(20, "entender"), x=540, y=G - 680, s=1.0)
    sh(t, w(20, "olhando") - 0.05, "street", (540, G - 430, 1.05), (540, G - 430, 1.1),
       cast=["beto", "homem", "e5", "e7", "e3"])
    t = w(20, "olhando") - 0.05
    sh(t, END, "street", cl(540, z=2.2), push(cl(540, z=2.2), 1.06), cast=["beto"])
    ui(pow_(BLACK, END + 1, "???"))
    sfx((w(20, "entender"), "ui_question", 0.5), (BLACK, "crickets", 0.5))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[9], "epic"), (B0[16], "dark"), (B0[19], "soft")]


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
