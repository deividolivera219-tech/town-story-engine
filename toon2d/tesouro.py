"""'Beto e o tesouro do Rei dos Piratas!' (Beto the pirate; the town that pretended for years; the angry neighbour).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/tesouro/audio/narracao_original.mp3, untouched).
The treasure never exists: the chest is only shown on the legend parchment, in Beto's dream and in the monkey cartoon.

python -m toon2d.nariz_voice tesouro && python -m toon2d.beto_voice tesouro   word timings
python -m toon2d.tesouro --check                                             check_*.jpg (one tile per shot)
python -m toon2d.tesouro                                                     out.mp4
"""
import json
import os
import subprocess
import sys
import time

import skia

from . import scenes as S
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN  # noqa: F401  (registers praca, quarto, avenida...)
from . import pensamentos as PS
from . import espirro as ES
from . import maejoao as MJ  # noqa: F401  (registers sala_casa)
from . import porta as PT  # noqa: F401  (registers largo, largo_tarde; quest fx)
from . import telao as TL
from . import predio_art as PA
from . import tesouro_art as TA
from .engine import Film, render
from .gfx import fill
from .vingadores import REST, ARMS_UP, FISTS, POINT, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "tesouro")
G = S.FLOOR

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


B0 = [0.0] + [w(i, 1 if LN[i]["words"][0][0] == "—" else 0) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [BLACK]
LOOKS = TA.looks(ES.LOOKS)
CROSS = dict(armL=60, elbL=-120, armR=60, elbR=-120)                  # arms folded
THUMB = dict(armR=150, elbR=40)
SHOVEL = dict(hold=TA.hold_pa, armR=40, elbR=-100)


def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    TL.LOOKS.update(LOOKS)
    PEOPLE = ["pirata", "beto_casa", "beto_kid", "prefeito", "senhora", "homem", "professor", "mae_beto",
              "e1", "e2", "e3", "e4", "e5", "e6"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G, dirt=0.0, crown=0.0) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    pir, casa, kid, pref, sen, hom = (A[k] for k in ("pirata", "beto_casa", "beto_kid", "prefeito", "senhora",
                                                     "homem"))

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        kw.setdefault("crown", 0.0)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def hide(*aa, t):
        for a in aa:
            a.at(t, 0, x=-3000)

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease", front=None):
        if t1 - t0 > 3.0:                                                      # too long: cut in closer halfway
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e, front)
            c2 = push(c1 or c0, 1.25)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e, None)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e, front=front)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n, z=2.3, y=G):                                                # close-up on a face
        return x, y - 410 * H[n] + 10, z

    def two(x, y=G, z=1.2):
        return x, y - 360, z

    def joyjump(a, t0, t1, h=70, rate=0.32):
        a.at(t0, 0.1, expr="joy", **ARMS_UP)
        k = 0
        while t0 + k * rate < t1:
            a.at(t0 + k * rate, rate * 0.5, "out", jump=(h if k % 2 == 0 else 0),
                 armL=(160 if k % 2 == 0 else 120), armR=(160 if k % 2 == 0 else 120))
            k += 1

    def steps(t0, t1, gap=0.18, g=0.4):
        t = t0
        while t < t1:
            sfx((t, "step_concrete", g))
            t += gap

    def dig(a, t0, t1, hx, hy=G + 40, rate=0.4, g=0.45):
        """Shovel up, shovel down into the hole at hx, dirt flying, over and over."""
        k = 0
        while t0 + k * rate < t1 - 0.1:
            tk = t0 + k * rate
            if k % 2 == 0:
                a.at(tk, rate * 0.5, "out", hold=TA.hold_pa_dig, armR=70, elbR=-20, armL=60, elbL=-40, nod=0.3)
                f.effect(tk + rate * 0.4, "dirt", 0.5, x=hx, y=hy - 40, s=0.8)
                sfx((tk + rate * 0.4, "thud", g))
            else:
                a.at(tk, rate * 0.5, "out", hold=TA.hold_pa, armR=40, elbR=-100, armL=0, elbL=0, nod=0.0)
            k += 1

    hole = [f.prop("h%d" % k, TA.buraco, x=-3000, y=G + 40, k=1.0, s=1.0, pile=1.0, z=-120) for k in range(4)]
    HOLES = ["h0", "h1", "h2", "h3"]

    def holes(t, *spots):
        """Place holes: (x, y, k) each; the rest go away."""
        for j, hp in enumerate(hole):
            if j < len(spots):
                x, y, k = spots[j]
                hp.at(t, 0, x=x, y=y, k=k)
            else:
                hp.at(t, 0, x=-3000)

    gard = f.prop("jardim", TA.jardim, x=540, y=G - 60, s=1.0, wreck=0.0, z=-200)
    fence = f.prop("cerca", TA.cerca, x=540, y=G - 120, s=1.0, sign=1.0, z=-300)
    tvp = f.prop("tv", TA.tv, x=-3000, y=G - 40, s=0.6, ph=0.0, on=1.0, z=-100)
    tvp.at(0, END, "lin", ph=END)
    ship = f.prop("navio", TA.navio, x=540, y=G - 40, s=0.9, ph=0.0, z=-300)
    ship.at(0, END, "lin", ph=END)
    chest = f.prop("bau", TA.bau, x=880, y=G - 60, s=0.75, open_=1.0, glow=1.0, z=-80)
    curb = f.prop("calcada", PA.calcada, x=-3000, y=G, s=1.0, z=600)
    pafall = f.prop("pa_chao", TA.pa, x=-3000, y=G, rot=-15, s=1.0, z=300)
    sign = f.prop("placa", S.closed_sign, x=540, y=-600, rot=0.0, s=1.0, z=900)

    # ===================================================================== 1. the legend (L0)
    t = 0.0                                                                  # hook: the town runs to hear it
    put(sen, t, 540, G - 20, expr="joy", **ARMS_UP)
    for n, x0, x1 in (("e1", -300, 230), ("e2", 1400, 860), ("e3", -500, 380), ("e4", 1600, 700)):
        put(A[n], t, x0, G + 140, expr="joy", flip=(1 if x1 > x0 else -1))
        A[n].walk(t, 1.6, x1, kind="run")
        A[n].at(1.65, 0.2, flip=(1 if x1 < 540 else -1), lookx=(0.6 if x1 < 540 else -0.6))
    f.effect(0.1, "coins", 1.8, x=540, y=G - 650, s=1.2)
    sh(t, 1.9, "praca", (540, 900, 0.75), (540, 1000, 0.85), cast=["senhora", "e1", "e2", "e3", "e4"], e="out")
    ui(rule(0.05, w(0, "pirata") - 0.05, "LENDA: UM PIRATA ESCONDEU UM TESOURO AQUI"))
    sfx((0.0, "whoosh", 0.8), (0.1, "coin", 0.6), (0.4, "coin", 0.5), (0.2, "rise", 0.5))
    steps(0.0, 1.6, 0.12, 0.3)
    t = 1.9                                                                  # the old lady tells it
    put(sen, t, 540, G, expr="smug", armR=150, elbR=40)
    sen.talk(t, w(0, "pirata") - 0.1)
    f.effect(t + 0.2, "quest", w(0, "pirata") - t, x=540, y=G - 620, s=1.0)
    sh(t, w(0, "pirata") - 0.05, "praca", cl(540, "senhora", 2.0), push(cl(540, "senhora", 2.0), 1.1),
       cast=["senhora"])
    sfx((t + 0.2, "tick", 0.4))
    t = w(0, "pirata") - 0.05                                                # the old parchment
    sh(t, B1[0], "praca", (540, 1000, 0.8), props=[])
    ui(TA.pergaminho(t, B1[0], "lenda"))
    sfx((t, "ui_scratch", 0.5), (t + 0.1, "sparkle", 0.5))

    # ===================================================================== 2. the King of Pirates (L1)
    t = B0[1]
    put(sen, t, 760, G, flip=-1, expr="smug", armR=150, elbR=40)
    sen.talk(t, w(1, "tornaria") - 0.2)
    for k, n in enumerate(("e1", "e3", "e2")):
        put(A[n], t, 200 + k * 190, G + 40, flip=1, expr="shock", lookx=0.6)
    sh(t, w(1, "tornaria") - 0.05, "praca", two(520, z=1.0), push(two(520, z=1.0), 1.05),
       cast=["senhora", "e1", "e2", "e3"])
    ui(tag(t + 0.05, w(1, "tornaria") - 0.05, "QUEM ENCONTRAR O TESOURO..."))
    t = w(1, "tornaria") - 0.05
    sh(t, B1[1], "praca", (540, 1000, 0.8))
    ui(TA.pergaminho(t, B1[1], "rei"))
    sfx((t, "ui_scratch", 0.5), (w(1, "rei"), "ding", 0.7), (w(1, "rei") + 0.1, "applause", 0.4))

    # ===================================================================== 3. little Beto, enchanted (L2)
    t = B0[2]
    put(kid, t, 540, G, expr="love", looky=-0.4)
    f.effect(t + 0.2, "hearts", w(2, "criança") - t, x=540, y=G - 420, s=0.9)
    sh(t, w(2, "criança") - 0.05, "praca", cl(540, "beto_kid", 2.4), push(cl(540, "beto_kid", 2.4), 1.15),
       cast=["beto_kid"])
    sfx((t + 0.2, "sparkle", 0.5))
    t = w(2, "criança") - 0.05                                               # the dream: ship, crown, gold
    put(pir, t, 360, G - 40, expr="joy", crown=1.0, **ARMS_UP)
    joyjump(pir, t + 0.2, B1[2], h=40, rate=0.4)
    f.effect(t + 0.1, "coins", B1[2] - t, x=880, y=G - 400, s=1.0)
    sh(t, B1[2], "mar", (540, G - 520, 0.85), (560, G - 540, 0.95), cast=["pirata"], props=["navio", "bau"])
    ui(tag(t + 0.05, w(2, "beto") - 0.1, "NO SONHO..."), name(w(2, "beto") - 0.1, B1[2] + 0.4, "BETO"))
    sfx((t, "whoosh", 0.6), (t + 0.2, "coin", 0.6), (w(2, "beto") - 0.1, "ding", 0.7))

    # ===================================================================== 4. it could be real! (L3)
    t = B0[3]
    hide(pir, t=t)
    put(casa, t, 540, G, expr="shock")
    casa.at(w(3, "realmente"), 0.2, "back", expr="joy", **ARMS_UP)
    f.effect(t + 0.1, "quest", 1.4, x=540, y=G - 560, s=1.0)
    f.effect(w(3, "realmente"), "sparkle", 1.0, x=540, y=G - 700, s=1.0)
    sh(t, w(3, "beto") - 0.05, "quarto", cl(540, "beto_casa", 2.0), push(cl(540, "beto_casa", 2.0), 1.1),
       cast=["beto_casa"])
    ui(pow_(w(3, "realmente") - 0.05, w(3, "beto") - 0.05, "É REAL?!"))
    sfx((t + 0.1, "tick", 0.5), (w(3, "realmente"), "ding", 0.7))
    t = w(3, "beto") - 0.05                                                  # drops everything
    put(casa, t, 540, G, expr="joy")
    joyjump(casa, t + 0.1, w(3, "partir") - 0.1, h=60)
    f.effect(t + 0.3, "puf", 0.5, x=780, y=G - 200, s=1.0)
    sh(t, w(3, "partir") - 0.05, "quarto", (540, G - 430, 1.15), (540, G - 440, 1.22), cast=["beto_casa"])
    ui(rule(t + 0.05, B1[3] + 0.2, "BETO ACREDITA NA LENDA"), pow_(w(3, "abandonar"), w(3, "partir") - 0.05,
                                                                   "ABANDONOU TUDO!"))
    sfx((t + 0.1, "boing", 0.5), (w(3, "abandonar"), "punch", 0.4))
    t = w(3, "partir") - 0.05
    put(casa, t, 540, G, expr="proud", **FISTS)
    f.effect(t, "aura", B1[3] - t, x=540, y=G - 400, s=1.0)
    sh(t, B1[3], "quarto", cl(540, "beto_casa", 2.2), push(cl(540, "beto_casa", 2.2), 1.15), cast=["beto_casa"])
    sfx((t, "rise", 0.6))

    # ===================================================================== 5. the costume, the shovel, off he goes (L4)
    t = B0[4]
    put(casa, t, 540, G, expr="happy")
    hide(casa, t=w(4, "pirata") - 0.15)
    put(pir, w(4, "pirata") - 0.15, 540, G, expr="proud", **ARMS_UP)
    f.effect(w(4, "pirata") - 0.25, "puf", 0.5, x=540, y=G - 320, s=1.3)
    f.effect(w(4, "pirata"), "sparkle", 0.6, x=540, y=G - 420, s=1.1)
    sh(t, w(4, "pegou") - 0.05, "quarto", (540, G - 440, 1.2), (540, G - 450, 1.28), cast=["beto_casa", "pirata"])
    ui(tag(w(4, "pirata"), w(4, "pegou") - 0.05, "ROUPA DE PIRATA!"))
    sfx((w(4, "pirata") - 0.25, "puf", 0.7), (w(4, "pirata"), "sparkle", 0.6))
    t = w(4, "pegou") - 0.05                                                 # the shovel, held high
    put(pir, t, 540, G, expr="joy", hold=TA.hold_pa, armR=160, elbR=10)
    f.effect(w(4, "pá") - 0.1, "shine", 0.8, x=640, y=G - 760, s=1.0)
    sh(t, w(4, "começou") - 0.05, "quarto", (540, G - 520, 1.1), (540, G - 520, 1.18), cast=["pirata"])
    ui(pow_(w(4, "pá") - 0.1, w(4, "começou") - 0.05, "UMA PÁ!"))
    sfx((w(4, "pá") - 0.1, "ding", 0.7))
    t = w(4, "começou") - 0.05                                               # out the door
    put(pir, t, -150, G, expr="proud", flip=1, **SHOVEL)
    pir.walk(t, B1[4], 900)
    sh(t, B1[4], "bairro", (250, G - 420, 1.0), (750, G - 420, 1.0), cast=["pirata"])
    ui(tag(t + 0.05, B1[4], "A GRANDE AVENTURA!"))
    steps(t, B1[4], 0.25, 0.4)

    # ===================================================================== 6. digging up the square (L5)
    t = B0[5]
    holes(t, (700, G + 40, 0.6))
    hole[0].at(t, w(5, "destruindo") - t, k=1.0)
    put(pir, t, 420, G + 10, flip=1, expr="effort", dirt=0.2, **SHOVEL)
    dig(pir, t + 0.1, w(5, "destruindo") - 0.05, 700)
    for n, x in (("e1", 60), ("e2", 1040)):
        put(A[n], t, x, G - 20, flip=(1 if x < 540 else -1), expr="shock")
    sh(t, w(5, "destruindo") - 0.05, "praca", (560, 1000, 0.8), (560, 1000, 0.84),
       cast=["pirata", "e1", "e2"], props=["jardim", "h0"])
    ui(tag(t + 0.05, w(5, "destruindo") - 0.05, "NO MEIO DA PRAÇA!"))
    t = w(5, "destruindo") - 0.05                                            # the garden: wrecked
    gard.at(t, 0, wreck=1.0)
    holes(t, (700, G + 40, 1.0), (260, G + 60, 0.8))
    put(pir, t, 480, G + 10, flip=1, expr="joy", dirt=0.3, **SHOVEL)
    dig(pir, t + 0.1, B1[5], 700)
    put(sen, t, 980, G - 20, flip=-1, expr="cry", **ARMS_UP)
    f.shake(t + 0.05, 0.4, 14)
    sh(t, B1[5], "praca", (560, 1000, 0.8), (560, 1000, 0.86), cast=["pirata", "senhora"],
       props=["jardim", "h0", "h1"])
    ui(pow_(t + 0.05, B1[5], "O JARDIM!"))
    sfx((t + 0.05, "boom", 0.5), (t + 0.3, "laugh_crowd", 0.3))

    # ===================================================================== 7. yards, questions, the mayor (L6)
    t = B0[6]                                                                # over the fence, into a backyard
    gard.at(t, 0, wreck=0.0)
    holes(t, (760, G + 60, 0.5))
    hole[0].at(t + 0.8, 1.0, k=1.0)
    put(pir, t, 180, G - 160, flip=1, expr="smug", dirt=0.3, **SHOVEL)
    pir.at(t + 0.1, 0.35, "out", x=430, y=G - 40, jump=160)
    pir.at(t + 0.45, 0.2, jump=0)
    dig(pir, t + 0.7, w(6, "interrogou") - 0.05, 760)
    put(hom, t, 40, G - 60, flip=1, expr="shock", **ARMS_UP)
    sh(t, w(6, "interrogou") - 0.05, "bairro", (600, 980, 0.82), (620, 980, 0.86), cast=["pirata", "homem"],
       props=["cerca", "h0"])
    ui(pow_(t + 0.6, w(6, "interrogou") - 0.05, "INVADIU!"))
    sfx((t + 0.1, "boing", 0.6), (t + 0.45, "thud", 0.5))
    t = w(6, "interrogou") - 0.05                                            # interrogating, magnifier in hand
    put(pir, t, 330, G + 20, flip=1, expr="angry", dirt=0.3, hold=TA.lupa, armR=100, elbR=-60)
    pir.talk(t, w(6, "até") - 0.2)
    put(A["e3"], t, 760, G, flip=-1, expr="worried", lookx=-0.5)
    sh(t, w(6, "até") - 0.05, "praca", two(545), push(two(545), 1.06), cast=["pirata", "e3"])
    ui(tag(t + 0.05, w(6, "até") - 0.05, "\"CADÊ O TESOURO?!\""))
    sfx((t + 0.1, "ui_pop", 0.5))
    t = w(6, "até") - 0.05                                                   # clues: under the bench...
    put(pir, t, 540, G, expr="smug", dirt=0.3, hold=TA.lupa, armR=60, elbR=-90, looky=0.8, nod=0.4)
    pir.at(t + 1.2, 0.3, looky=-0.2, nod=0.0, lookx=0.8, expr="angry")
    f.effect(t + 1.2, "quest", w(6, "prefeito") - t - 1.2, x=540, y=G - 650, s=1.0)
    sh(t, w(6, "prefeito") - 0.05, "praca", cl(540, "pirata", 1.7), push(cl(540, "pirata", 1.7), 1.12),
       cast=["pirata"])
    ui(tag(t + 0.05, t + 1.2, "PISTAS..."), tag(t + 1.25, w(6, "prefeito") - 0.05, "SUSPEITO..."))
    sfx((t + 0.1, "tick", 0.4), (t + 0.6, "tick", 0.4), (t + 1.2, "ui_scratch", 0.4))
    t = w(6, "prefeito") - 0.05                                              # "YOU have the map!"
    put(pir, t, 330, G + 20, flip=1, expr="angry", dirt=0.3, **POINT)
    pir.talk(t + 0.3, B1[6] - 0.1)
    put(pref, t, 770, G, flip=-1, expr="shock", **ARMS_UP)
    sh(t, B1[6], "praca", two(550), push(two(550), 1.08), cast=["pirata", "prefeito"])
    ui(name(t + 0.05, B1[6], "O PREFEITO"), tag(w(6, "mapa") - 0.3, B1[6] + 0.2, "\"CADÊ O MAPA?!\""))
    sfx((t + 0.05, "boing", 0.6))

    # ===================================================================== 8. the town gets annoyed (L7)
    t = B0[7]
    for n, x in (("homem", 180), ("senhora", 420), ("prefeito", 660), ("e1", 900)):
        put(A[n], t, x, G + 20, expr="angry", flip=(1 if x < 540 else -1), **CROSS)
    sh(t, w(7, "irritada") - 0.05, "praca", (540, G - 380, 1.0), (540, G - 380, 1.06),
       cast=["homem", "senhora", "prefeito", "e1"])
    ui(rule(t + 0.05, B1[7], "A CIDADE COMEÇA A FICAR IRRITADA"))
    sfx((t, "crickets", 0.4))
    t = w(7, "irritada") - 0.05                                              # doors slam: closed!
    put(pir, t, 740, G + 60, flip=-1, expr="worried", dirt=0.4, lookx=-0.6, **SHOVEL)
    sign.at(t, 0, x=360, y=-300, rot=-10)
    sign.at(t + 0.1, 0.35, "back", y=G - 380, rot=4)
    f.shake(t + 0.4, 0.4, 20)
    sh(t, B1[7], "bairro", (540, G - 420, 1.0), (540, G - 420, 1.05), cast=["pirata"], props=["placa"])
    ui(pow_(t + 0.4, B1[7], "BLAM!"))
    sfx((t + 0.05, "door_close", 0.9), (t + 0.25, "door_close", 0.8), (t + 0.4, "thud", 0.8))

    # ===================================================================== 9. holes, questions, digging (L8)
    t = B0[8]
    sign.at(t, 0, y=-600)
    gard.at(t, 0, wreck=1.0)
    holes(t, (180, G + 70, 0.8), (900, G + 70, 0.9), (560, G + 40, 0.7))
    put(pir, t, 420, G + 10, flip=1, expr="effort", dirt=0.6, **SHOVEL)
    dig(pir, t + 0.1, w(8, "suas") - 0.05, 560)
    for n, x in (("e2", 40), ("e4", 1060)):
        put(A[n], t, x, G - 40, flip=(1 if x < 540 else -1), expr="angry", **CROSS)
    sh(t, w(8, "suas") - 0.05, "praca", (540, 1000, 0.78), (540, 1000, 0.82),
       cast=["pirata", "e2", "e4"], props=["jardim"] + HOLES)
    ui(pow_(w(8, "buracos") - 0.1, w(8, "suas") - 0.05, "BURACOS!"))
    sfx((w(8, "buracos") - 0.1, "boing", 0.5))
    t = w(8, "suas") - 0.05                                                  # questions, questions
    put(pir, t, 330, G + 20, flip=1, expr="angry", dirt=0.6, hold=TA.lupa, armR=100, elbR=-60)
    pir.talk(t, w(8, "escavações") - 0.2)
    put(sen, t, 770, G, flip=-1, expr="angry", armL=150, elbL=-150, armR=150, elbR=-150)   # hands on ears
    sh(t, w(8, "escavações") - 0.05, "praca", two(550), push(two(550), 1.06), cast=["pirata", "senhora"])
    ui(pow_(w(8, "perguntas") - 0.05, w(8, "escavações") - 0.05, "PERGUNTAS!"))
    sfx((w(8, "perguntas"), "ui_pop", 0.5), (w(8, "perguntas") + 0.3, "ui_pop", 0.5))
    t = w(8, "escavações") - 0.05                                            # dirty, tired, still digging
    holes(t, (720, G + 40, 1.0))
    put(pir, t, 480, G + 10, flip=1, expr="effort", dirt=0.9, **SHOVEL)
    dig(pir, t, B1[8], 720, rate=0.3)
    f.effect(t, "sweat", B1[8] - t, x=480, y=G - 520, s=0.8)
    sh(t, B1[8], "praca", cl(560, "pirata", 1.5), push(cl(560, "pirata", 1.5), 1.08), cast=["pirata"],
       props=["h0"])
    ui(pow_(t + 0.05, B1[8], "ESCAVAÇÕES!"))

    # ===================================================================== 10. a neighbour loses it (L9)
    t = B0[9]                                                                # Beto digs; the town watches
    holes(t, (760, G + 40, 1.0), (240, G + 70, 0.8))
    put(pir, t, 560, G + 10, flip=1, expr="effort", dirt=1.0, **SHOVEL)
    dig(pir, t, w(9, "perdeu") - 0.05, 760, rate=0.35)
    for n, x in (("homem", 120), ("e3", 330), ("e5", 1000)):
        put(A[n], t, x, G - 60, flip=(1 if x < 560 else -1), expr="angry", **CROSS)
    sh(t, w(9, "perdeu") - 0.05, "praca", (560, 1000, 0.8), (560, 1000, 0.84),
       cast=["pirata", "homem", "e3", "e5"], props=["jardim", "h0", "h1"])
    t = w(9, "perdeu") - 0.05                                                # boiling
    put(hom, t, 540, G, expr="angry", **FISTS)
    hom.at(t, w(9, "gritou") - t, "lin", shake=1.0)
    f.effect(t + 0.3, "smoke", w(9, "gritou") - t, x=540, y=G - 640, s=0.9)
    sh(t, w(9, "gritou") - 0.05, "praca", cl(540, "homem", 1.6), cl(540, "homem", 2.6), cast=["homem"], e="lin")
    ui(pow_(w(9, "paciência") - 0.1, w(9, "gritou") - 0.05, "PERDEU A PACIÊNCIA!"))
    sfx((t, "rise", 0.6))
    t = w(9, "gritou") - 0.05                                                # storms over
    put(hom, t, 1100, G + 20, flip=-1, expr="angry", shake=0.0, **FISTS)
    hom.walk(t, B1[9], 700, kind="run")
    put(pir, t, 380, G + 10, flip=1, expr="shock", dirt=1.0, lookx=1.0, **SHOVEL)
    sh(t, B1[9], "praca", (560, G - 400, 1.0), (560, G - 400, 1.06), cast=["pirata", "homem"], props=["h0"])
    steps(t, B1[9], 0.1, 0.5)

    # ===================================================================== 11. "ENOUGH! IT NEVER EXISTED!" (L10-L11)
    t = B0[10]
    put(hom, t, 540, G, expr="angry", armL=150, elbL=20, armR=150, elbR=20)
    hom.talk(w(10, "chega"), B1[10])
    f.shake(t + 0.15, 0.6, 30)
    sh(t, B1[10], "praca", cl(540, "homem", 3.0), push(cl(540, "homem", 3.0), 1.15), cast=["homem"], e="out")
    ui(pow_(w(10, "chega") - 0.05, B1[10], "CHEGA!"))
    sfx((w(10, "chega"), "boom", 0.7))
    t = B0[11]
    put(hom, t, 620, G, flip=-1, expr="angry", **POINT)
    hom.talk(t + 0.1, B1[11] - 0.1)
    put(pir, t, 300, G + 20, flip=1, expr="shock", dirt=1.0, **SHOVEL)
    f.shake(w(11, "existiu"), 0.5, 26)
    sh(t, B1[11], "praca", two(480, z=1.3), push(two(480, z=1.3), 1.08), cast=["homem", "pirata"], props=["h0"])
    ui(pow_(w(11, "nunca") - 0.05, B1[11], "NUNCA EXISTIU!"))
    sfx((w(11, "existiu"), "boom", 0.6), (w(11, "existiu") + 0.1, "zap", 0.4))

    # ===================================================================== 12. Beto frozen; the shovel drops (L12)
    t = B0[12]
    put(pir, t, 540, G, expr="shock", dirt=1.0, **SHOVEL)
    pir.at(w(12, "paralisado") - 0.1, 0, hold=None, armR=0, elbR=0)
    pafall.at(w(12, "paralisado") - 0.1, 0, x=700, y=G - 330, rot=-15)
    pafall.at(w(12, "paralisado") - 0.1, 0.35, "out", y=G - 120, rot=80)
    f.effect(w(12, "paralisado") + 0.3, "stars", B1[12] - w(12, "paralisado"), x=540, y=G - 560, s=0.8)
    sh(t, B1[12], "praca", cl(540, "pirata", 1.9), push(cl(540, "pirata", 1.9), 1.15), cast=["pirata"],
       props=["pa_chao"], e="lin")
    ui(pow_(w(12, "paralisado") - 0.05, B1[12], "PARALISADO!"))
    sfx((w(12, "paralisado") + 0.25, "thud", 0.7), (t + 0.1, "powerdown", 0.6))

    # ===================================================================== 13. the truth: a monkey cartoon (L13-L14)
    t = B0[13]
    pafall.at(t, 0, x=-3000)
    put(hom, t, 760, G, flip=-1, expr="neutral", armR=120, elbR=40, armL=100, elbL=-40)
    hom.talk(t + 0.1, w(13, "desenho") - 0.1)
    put(pir, t, 330, G + 20, flip=1, expr="sad", dirt=1.0, lookx=0.6)
    sh(t, w(13, "desenho") - 0.05, "praca", two(545), push(two(545), 1.06), cast=["homem", "pirata"])
    t = w(13, "desenho") - 0.05                                              # flashback: kid Beto glued to the TV
    tvp.at(t, 0, x=760, y=G - 20, s=0.55)
    put(kid, t, 260, G + 120, flip=1, expr="love", lookx=0.8, looky=-0.3)
    f.effect(t + 0.2, "hearts", B1[13] - t, x=260, y=G - 280, s=0.7)
    sh(t, B1[13], "sala_casa", (520, G - 360, 1.0), (540, G - 380, 1.08), cast=["beto_kid"], props=["tv"])
    ui(ES.flashback(t, B1[13]), rule(t + 0.05, B1[14] + 0.3, "O TESOURO VEIO DE UM DESENHO DE MACACO"))
    sfx((t, "whoosh", 0.6), (t + 0.1, "sparkle", 0.5))
    t = B0[14]                                                               # the cartoon itself
    sh(t, w(14, "mas") - 0.05, "sala_casa", (540, G - 400, 1.0))
    ui(TA.tela_desenho(t, w(14, "mas") - 0.05))
    sfx((t, "ui_pop", 0.5), (w(14, "rei") - 0.05, "applause", 0.5), (w(14, "rei"), "ding", 0.6))
    t = w(14, "mas") - 0.05                                                  # just a cartoon
    put(kid, t, 260, G + 120, flip=1, expr="joy", lookx=0.8, **ARMS_UP)
    joyjump(kid, t + 0.1, B1[14] - 0.1, h=40)
    sh(t, B1[14], "sala_casa", (560, G - 420, 1.1), (580, G - 430, 1.18), cast=["beto_kid"], props=["tv"])
    ui(ES.flashback(t, B1[14]), pow_(w(14, "brincadeira") - 0.2, B1[14], "ERA SÓ UM DESENHO!"))
    sfx((w(14, "brincadeira") - 0.2, "boing", 0.5))

    # ===================================================================== 14. everyone pretended (L15)
    t = B0[15]                                                               # years ago: "sure, Beto!"
    tvp.at(t, 0, x=-3000)
    put(kid, t, 540, G + 40, expr="joy", lookx=0.3, **ARMS_UP)
    for n, x in (("senhora", 200), ("homem", 860)):
        put(A[n], t, x, G - 20, flip=(1 if x < 540 else -1), expr="smile", **THUMB)
        A[n].at(t + 1.4, 0.15, expr="smug")                                  # a wink
        A[n].at(t + 1.9, 0.15, expr="smile")
    sh(t, w(15, "e") - 0.05, "praca", (540, G - 380, 0.95), (540, G - 380, 1.0), cast=["beto_kid", "senhora",
                                                                                         "homem"])
    ui(ES.flashback(t, w(15, "e") - 0.05), tag(t + 0.05, w(15, "e") - 0.05, "\"CLARO, BETO! EXISTE SIM!\""))
    sfx((t + 0.2, "laugh_crowd", 0.3))
    t = w(15, "e") - 0.05                                                    # the whole town knew
    for k, n in enumerate(("e1", "senhora", "prefeito", "homem", "e2")):
        put(A[n], t, 120 + k * 210, G + (k % 2) * 40, flip=(1 if k < 2 else -1), expr="worried",
            armL=60, elbL=-60, armR=60, elbR=-60)
    sh(t, w(15, "para") - 0.05, "praca", (540, G - 380, 0.9), (540, G - 380, 0.95),
       cast=["e1", "senhora", "prefeito", "homem", "e2"])
    ui(rule(t + 0.05, t + 1.3, "A CIDADE SABIA QUE O TESOURO NUNCA EXISTIU"),
       rule(t + 1.3, B1[15], "TODOS FINGIAM PARA NÃO MAGOAR O BETO"))
    t = w(15, "para") - 0.05
    put(sen, t, 540, G, expr="teary", looky=0.2)
    f.effect(t + 0.1, "hearts", B1[15] - t, x=540, y=G - 520, s=0.7)
    sh(t, B1[15], "praca", cl(540, "senhora", 2.0), push(cl(540, "senhora", 2.0), 1.08), cast=["senhora"])
    sfx((t, "sad", 0.5))

    # ===================================================================== 15. alone among the holes (L16-L17)
    t = B0[16]
    holes(t, (180, G + 50, 1.0), (920, G + 50, 0.9))
    gard.at(t, 0, wreck=1.0)
    curb.at(t, 0, x=540, y=G + 120, s=1.0, kx=540)
    put(pir, t, 540, G + 300, expr="sad", dirt=1.0, looky=0.6, armL=30, elbL=-60, armR=30, elbR=-60)
    sh(t, B1[16], "praca_noite", (540, G - 120, 1.0), (540, G - 140, 1.25), cast=["pirata"],
       props=["calcada", "h0", "h1"], e="lin")
    ui(pow_(w(16, "desolado") - 0.1, B1[16], "DESOLADO..."))
    sfx((t, "sad", 0.6))
    t = B0[17]
    put(pir, t, 540, G + 300, expr="teary", dirt=1.0, looky=0.5)
    f.effect(t, "rain", w(17, "ele") - t, x=540, y=G - 700, s=0.8)
    sh(t, w(17, "ele") - 0.05, "praca_noite", (540, G - 120, 1.0), (540, G - 120, 1.08), cast=["pirata"],
       props=["calcada", "jardim", "h0", "h1"])
    ui(tag(t + 0.05, w(17, "ele") - 0.05, "TANTO TEMPO PROCURANDO..."))
    t = w(17, "ele") - 0.05                                                  # maybe the treasure is elsewhere
    put(pir, t, 540, G + 300, expr="sad", dirt=1.0, looky=0.3)
    pir.at(w(17, "verdadeiro"), 0.4, expr="moved", looky=0.0)
    f.effect(w(17, "verdadeiro"), "sparkle", B1[17] - w(17, "verdadeiro"), x=540, y=G - 300, s=1.0)
    sh(t, B1[17], "praca_noite", (540, G - 140, 1.6), (540, G - 160, 1.9), cast=["pirata"], props=["calcada"],
       e="lin")
    ui(tag(w(17, "verdadeiro") - 0.1, B1[17], "O VERDADEIRO TESOURO?"))
    sfx((w(17, "verdadeiro"), "sparkle", 0.5))

    # ===================================================================== 16. he looks at the camera (L18)
    t = B0[18]
    put(pir, t, 540, G + 300, expr="sad", dirt=1.0, looky=0.8, nod=0.5)
    pir.at(t + 0.2, w(18, "câmera") - t - 0.2, "lin", looky=0.0, nod=0.0, expr="moved")
    sh(t, B1[18], "praca_noite", (540, G - 150, 2.0), (540, G - 160, 2.6), cast=["pirata"], props=["calcada"],
       e="lin")
    sfx((w(18, "câmera"), "ding", 0.5))

    # ===================================================================== 17. "you are my treasure" (L19-L22)
    curb.at(B0[19], 0, x=-3000)
    t = B0[19]
    put(pir, t, 540, G, expr="moved", dirt=1.0)
    pir.at(w(19, "vocês"), 0.3, expr="happy", armL=40, elbL=-40, armR=40, elbR=-40)
    pir.talk(w(19, "mas"), B1[19] - 0.1)
    f.effect(w(19, "vocês"), "sparkle", B1[19] - w(19, "vocês"), x=540, y=G - 700, s=1.0)
    sh(t, B1[19], "praca", cl(540, "pirata", 1.7), push(cl(540, "pirata", 1.7), 1.1), cast=["pirata"])
    ui(tag(w(19, "vocês") - 0.05, B1[19], "VOCÊS FICARAM ATÉ O FINAL!"))
    t = B0[20]                                                               # the real treasure: you
    put(pir, t, 540, G, expr="joy", dirt=1.0, crown=1.0, **ARMS_UP)
    pir.talk(w(20, "acho"), B1[20] - 0.1)
    f.effect(t + 0.05, "coins", B1[20] - t, x=540, y=G - 700, s=1.0)
    f.effect(w(20, "tesouro"), "hearts", B1[20] - w(20, "tesouro"), x=540, y=G - 500, s=1.0)
    sh(t, B1[20], "praca", (540, G - 460, 1.2), (540, G - 470, 1.3), cast=["pirata"])
    ui(pow_(w(20, "tesouro") - 0.3, B1[20], "VOCÊS SÃO MEU TESOURO!"))
    sfx((t + 0.05, "sparkle", 0.7), (w(20, "tesouro"), "applause", 0.5))
    t = B0[21]                                                               # like, comment, follow
    put(pir, t, 540, G, expr="happy", dirt=1.0, crown=1.0, **THUMB)
    pir.talk(w(21, "então"), B1[21] - 0.1)
    sh(t, B1[21], "praca", (540, G - 700, 1.05), (540, G - 700, 1.12), cast=["pirata"])
    tl = w(21, "like") - 0.1
    ui(TA.redes(tl, B1[21], at=(0.0, w(21, "comenta") - 0.1 - tl, w(21, "segue") - 0.1 - tl)))
    sfx((w(21, "like"), "pop", 0.7), (w(21, "comenta"), "pop", 0.7), (w(21, "segue"), "pop", 0.7))
    t = B0[22]                                                               # smiling, moved, waving
    put(pir, t, 540, G, expr="happy", dirt=1.0, crown=1.0, armR=165, elbR=10)
    for k in range(10):
        pir.at(t + k * 0.3, 0.2, armR=(150 if k % 2 else 175))
    pir.talk(w(22), B1[22] - 0.2)
    f.effect(t, "confetti", B1[22] - t, x=540, y=0, s=1.0)
    sh(t, B1[22], "praca", cl(540, "pirata", 1.6), push(cl(540, "pirata", 1.6), 1.12), cast=["pirata"])
    ui(tag(t + 0.05, B1[22], "ATÉ A PRÓXIMA AVENTURA!"))
    sfx((t, "applause", 0.5))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       tag(BLACK + 0.05, END + 1, "VOCÊS SÃO O TESOURO!"))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "epic"), (B0[5], "light"), (B0[9], "dark"), (B0[16], "soft"), (B0[19], "light")]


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
