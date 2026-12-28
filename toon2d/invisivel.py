"""'Beto ficou invisível e deu tudo errado!' (Beto in the magic suit; his friends; the bakery; the police station;
the whole town chasing him). Invisible = a faint ghost (pose key inv): the viewer sees him, nobody in town does.
What he carries stays solid (cans, bread, binoculars, his BETO cap - which is how he gets caught).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/invisivel/audio/narracao_original.mp3).

python -m toon2d.nariz_voice invisivel && python -m toon2d.beto_voice invisivel   word timings
python -m toon2d.invisivel --check                                               check_*.jpg (one tile per shot)
python -m toon2d.invisivel                                                       out.mp4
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
from . import cenarios as CN  # noqa: F401  (registers praca, avenida, bairro...)
from . import pensamentos as PS
from . import espirro as ES  # noqa: F401  (registers delegacia_dentro)
from . import porta as PT  # noqa: F401  (registers quest, confetti fx)
from . import telao as TL
from . import invisivel_art as IA
from .engine import Film, render
from .gfx import fill
from .vingadores import REST, ARMS_UP, FISTS, POINT, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "invisivel")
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
LOOKS = IA.looks(ES.LOOKS)
CROSS = dict(armL=60, elbL=-120, armR=60, elbR=-120)
TIPTOE = dict(armL=100, elbL=-90, armR=100, elbR=-90)
CUP = dict(armL=150, elbL=-140)                                       # hand cupped to the ear


def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    TL.LOOKS.update(LOOKS)
    PEOPLE = ["beto_rua", "beto_roupa", "senhora", "homem", "chef", "policial", "policial2", "professor",
              "mae_beto", "e1", "e2", "e3", "e4", "e5", "professora", "e7", "e8"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G, inv=0.0, over=None) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    rua, bet, sen, hom, chef, pol = (A[k] for k in ("beto_rua", "beto_roupa", "senhora", "homem", "chef", "policial"))
    CROWD = ["e1", "e2", "e3", "e4", "e5", "professora", "e7", "e8", "senhora", "homem", "chef", "policial", "policial2",
             "professor", "mae_beto"]

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        if a is bet:
            kw.setdefault("inv", 1.0)
            kw.setdefault("over", None)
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

    def steps(t0, t1, gap=0.18, g=0.4):
        t = t0
        while t < t1:
            sfx((t, "step_concrete", g))
            t += gap

    def tremble(a, t0, t1, rate=0.12):
        k = 0
        while t0 + k * rate < t1:
            a.at(t0 + k * rate, rate * 0.8, lean=(4 if k % 2 == 0 else -4))
            k += 1
        a.at(t1, 0.1, lean=0)

    def run(names, t0, t1, x0, x1, y=G, gap=150, flip=None):
        """A pack of people running from x0 to x1 (spread out behind each other)."""
        d = 1 if x1 > x0 else -1
        for k, n in enumerate(names):
            yy = y + (k % 3) * 60 - 60
            put(A[n], t0, x0 - d * k * gap, yy, expr="angry", flip=(flip or d), **FISTS)
            A[n].walk(t0, t1, x1 - d * k * gap, kind="run", y1=yy)

    def float_(pr, t0, x0, y0, x1, y1, d=0.6, rot0=0.0, rot1=0.0, e="ease"):
        pr.at(t0, 0, x=x0, y=y0, rot=rot0)
        pr.at(t0, d, e, x=x1, y=y1, rot=rot1)

    P = {n: f.prop(n, fn, x=-3000, y=0, rot=0.0, s=1.0, z=400) for n, fn in (
        ("lata", IA.lata), ("bola", IA.bola), ("pao", IA.pao), ("garrafa", IA.garrafa), ("papel", IA.papel),
        ("xicara", IA.xicara), ("binoculo", IA.binoculo), ("bone", IA.bone))}
    suit = f.prop("roupa", IA.roupa, x=-3000, y=G, s=1.0, floor=1.0, glow=1.0, ph=0.0, z=-60)
    suit.at(0, END, "lin", ph=END)

    def bob(pr, t0, t1, x, y, amp=30, rate=0.5, rot=12):
        """An object hovering on its own, bobbing up and down and wobbling."""
        k = 0
        pr.at(t0, 0, x=x, y=y)
        while t0 + k * rate < t1:
            pr.at(t0 + k * rate, rate, y=y - (amp if k % 2 == 0 else 0), rot=(rot if k % 2 == 0 else -rot))
            k += 1

    # ===================================================================== 1. the magic suit (L0-L1)
    t = 0.0                                                                  # hook: a floating suit, people scream
    suit.at(t, 0, x=-200, y=G - 40, floor=0.0, s=1.0)
    suit.at(t, 1.9, "lin", x=1200)
    for n, x, fl in (("e1", 160, 1), ("e2", 420, 1), ("e5", 700, -1), ("professora", 940, -1)):
        put(A[n], t, x, G + 80, flip=fl, expr="shock", **ARMS_UP)
        A[n].at(t + 0.5, 0.2, "out", jump=50)
        A[n].at(t + 0.75, 0.2, jump=0)
    sh(t, 1.9, "avenida", (540, 980, 0.8), (540, 1000, 0.9), cast=["e1", "e2", "e5", "professora"], props=["roupa"])
    ui(rule(0.05, 1.9, "EXISTE UMA ROUPA QUE DEIXA QUALQUER UM INVISÍVEL"),
       rule(B0[1] + 0.05, B1[1], "EXISTE UMA ROUPA QUE DEIXA QUALQUER UM INVISÍVEL"))
    sfx((0.0, "whoosh", 0.8), (0.2, "sparkle", 0.6), (0.6, "laugh_crowd", 0.3))
    t = 1.9                                                                  # the suit, up close
    suit.at(t, 0, x=540, y=G - 100, floor=0.0, s=1.3)
    sh(t, B1[0], "avenida", (540, G - 520, 1.3), (540, G - 520, 1.5), props=["roupa"])
    ui(tag(t + 0.05, B1[0], "UMA ROUPA MUITO ESPECIAL..."))
    sfx((t, "sparkle", 0.6))
    t = B0[1]                                                                # someone puts it on... and vanishes
    suit.at(t, 0, x=-3000)
    put(A["e3"], t, 540, G, expr="happy", inv=0.0)
    A["e3"].at(t + 0.6, 1.2, "lin", inv=1.0)
    A["e3"].at(t + 1.0, 0.3, expr="shock", **ARMS_UP)
    f.effect(t + 0.5, "sparkle", 1.5, x=540, y=G - 420, s=1.2)
    sh(t, w(1, "ficava") - 0.05, "avenida", cl(540, "e3", 1.6), push(cl(540, "e3", 1.6), 1.1), cast=["e3"])
    sfx((t + 0.5, "zap", 0.6), (t + 0.7, "sparkle", 0.6))
    t = w(1, "ficava") - 0.05                                                # the street can't see him
    put(A["e3"], t, 540, G, expr="joy", inv=1.0, **ARMS_UP)
    for n, x in (("e1", 220), ("e2", 860)):
        put(A[n], t, x, G + 20, flip=(1 if x < 540 else -1), expr="worried", lookx=(-0.6 if x < 540 else 0.6))
    sh(t, B1[1], "avenida", two(540, z=1.0), push(two(540, z=1.0), 1.06), cast=["e1", "e2", "e3"])
    ui(pow_(w(1, "invisível") - 0.1, B1[1], "INVISÍVEL!"))
    sfx((w(1, "invisível"), "ding", 0.6))

    # ===================================================================== 2. the suit on the street (L2-L3)
    t = B0[2]
    hide(A["e3"], t=t)
    put(rua, t, -150, G, flip=1, expr="happy")
    rua.walk(t, w(2, "encontrou") - 0.1, 330)
    suit.at(t, 0, x=760, y=G + 40, floor=1.0, s=0.9)
    sh(t, w(2, "encontrou") - 0.05, "bairro", (420, G - 420, 1.0), (460, G - 420, 1.04), cast=["beto_rua"],
       props=["roupa"])
    ui(name(w(2, "beto") - 0.1, w(2, "encontrou") + 0.6, "BETO"))
    steps(t, w(2, "encontrou") - 0.1, 0.25, 0.4)
    sfx((w(2, "beto"), "ding", 0.5))
    t = w(2, "encontrou") - 0.05                                             # stops: what's that?
    put(rua, t, 400, G, flip=1, expr="shock", lookx=0.8, looky=0.6)
    rua.at(t + 1.0, 0.4, expr="smile", nod=0.3)
    f.effect(t + 0.1, "quest", B1[2] - t, x=400, y=G - 560, s=0.9)
    sh(t, B1[2], "bairro", (560, G - 360, 1.25), (580, G - 340, 1.35), cast=["beto_rua"], props=["roupa"])
    ui(tag(t + 0.05, B1[2], "JOGADA NA RUA..."))
    sfx((t + 0.1, "tick", 0.5), (t + 0.5, "sparkle", 0.4))
    t = B0[3]                                                                # picks it up
    suit.at(t, 0, x=-3000)
    put(rua, t, 540, G, expr="smug", hold=IA.hold_roupa, armR=40, elbR=-100)
    f.effect(t + 0.2, "quest", w(3, "resolveu") - t - 0.2, x=540, y=G - 620, s=0.9)
    sh(t, w(3, "resolveu") - 0.05, "bairro", cl(540, "beto_rua", 1.6), push(cl(540, "beto_rua", 1.6), 1.1),
       cast=["beto_rua"])
    ui(tag(t + 0.05, w(3, "resolveu") - 0.05, "SEM SABER DO PODER..."))
    t = w(3, "resolveu") - 0.05                                              # tries it on: poof
    put(rua, t, 540, G, expr="joy", hold=IA.hold_roupa, armR=40, elbR=-100)
    hide(rua, t=t + 0.5)
    put(bet, t + 0.5, 540, G, expr="happy", inv=0.0, **ARMS_UP)
    f.effect(t + 0.4, "puf", 0.5, x=540, y=G - 320, s=1.3)
    sh(t, B1[3], "bairro", (540, G - 440, 1.2), (540, G - 450, 1.28), cast=["beto_rua", "beto_roupa"])
    ui(pow_(t + 0.5, B1[3], "VESTIU!"))
    sfx((t + 0.4, "puf", 0.7))

    # ===================================================================== 3. where did my body go?! (L4-L5)
    t = B0[4]
    put(bet, t, 540, G, expr="smile", inv=0.0, looky=0.9, nod=0.6)
    bet.at(w(4, "baixo") - 0.2, 1.0, "lin", inv=1.0)
    f.effect(w(4, "baixo") - 0.2, "sparkle", 1.2, x=540, y=G - 300, s=1.3)
    sh(t, w(4, "percebeu") - 0.05, "bairro", (540, G - 380, 1.15), (540, G - 360, 1.3), cast=["beto_roupa"])
    sfx((w(4, "baixo") - 0.2, "zap", 0.6), (w(4, "baixo"), "rise", 0.5))
    t = w(4, "percebeu") - 0.05                                              # looks at his own hands: gone
    put(bet, t, 540, G, expr="shock", inv=1.0, armL=150, elbL=-60, armR=150, elbR=-60, looky=-0.2)
    tremble(bet, t + 0.3, B1[4] - 0.1)
    sh(t, B1[4], "bairro", cl(540, "beto_roupa", 1.6), push(cl(540, "beto_roupa", 1.6), 1.15),
       cast=["beto_roupa"])
    ui(rule(t + 0.05, B1[5], "A INVISIBILIDADE FUNCIONA ENQUANTO ELE ESTIVER COM A ROUPA"))
    sfx((t + 0.2, "boing", 0.5))
    t = B0[5]
    put(bet, t, 540, G, expr="shock", inv=1.0, **ARMS_UP)
    bet.at(t + 0.1, 0.2, "out", jump=60)
    bet.at(t + 0.35, 0.2, jump=0)
    f.shake(t + 0.1, 0.4, 16)
    f.effect(t, "sparkle", B1[5] - t, x=540, y=G - 420, s=1.2)
    sh(t, B1[5], "bairro", cl(540, "beto_roupa", 2.2), push(cl(540, "beto_roupa", 2.2), 1.12), cast=["beto_roupa"],
       e="out")
    ui(pow_(w(5, "invisível") - 0.1, B1[5], "INVISÍVEL!"))
    sfx((t + 0.1, "boom", 0.5))

    # ===================================================================== 4. scared... then the possibilities (L6)
    t = B0[6]
    put(bet, t, 540, G, expr="worried", inv=1.0, armL=60, elbL=-90, armR=60, elbR=-90)
    tremble(bet, t, w(6, "mas") - 0.1)
    f.effect(t + 0.3, "sweat", w(6, "mas") - t, x=540, y=G - 520, s=0.8)
    sh(t, w(6, "mas") - 0.05, "bairro", cl(540, "beto_roupa", 1.9), push(cl(540, "beto_roupa", 1.9), 1.1),
       cast=["beto_roupa"])
    ui(pow_(w(6, "assustado") - 0.1, w(6, "mas") - 0.05, "ASSUSTADO!"))
    sfx((t + 0.2, "beep", 0.3))
    t = w(6, "mas") - 0.05                                                   # a sneaky grin
    put(bet, t, 540, G, expr="smug", inv=1.0, armL=120, elbL=-130, armR=120, elbR=-130)
    for k in range(6):
        bet.at(t + k * 0.2, 0.15, elbL=(-120 if k % 2 else -140), elbR=(-140 if k % 2 else -120))
    f.effect(t + 0.1, "sparkle", w(6, "poder") - t, x=540, y=G - 650, s=1.0)
    sh(t, w(6, "poder") - 0.05, "bairro", cl(540, "beto_roupa", 2.0), push(cl(540, "beto_roupa", 2.0), 1.1),
       cast=["beto_roupa"])
    ui(tag(t + 0.05, w(6, "poder") - 0.05, "AS POSSIBILIDADES..."))
    sfx((t + 0.1, "sparkle", 0.5))
    t = w(6, "poder") - 0.05                                                 # tries to fly: nope
    put(bet, t, 540, G, expr="joy", inv=1.0, armL=170, elbL=0, armR=170, elbR=0)
    bet.at(t + 0.05, 0.25, "out", jump=90)
    bet.at(t + 0.3, 0.2, jump=0, expr="dizzy", squash=0.8)
    bet.at(t + 0.55, 0.2, squash=1.0)
    sh(t, B1[6], "bairro", (540, G - 420, 1.1), (540, G - 420, 1.15), cast=["beto_roupa"])
    ui(rule(t + 0.05, B1[6] + 0.3, "A ROUPA NÃO DÁ OUTROS SUPERPODERES"))
    sfx((t + 0.05, "whoosh", 0.5), (t + 0.3, "thud", 0.7), (t + 0.35, "boing", 0.5))

    # ===================================================================== 5. scaring the friends (L7)
    t = B0[7]
    put(A["e3"], t, 330, G + 20, flip=1, expr="happy", hold=IA.hold_lata, armR=40, elbR=-100, inv=0.0)
    put(A["e4"], t, 760, G + 20, flip=-1, expr="happy", lookx=-0.5)
    A["e3"].talk(t + 0.2, t + 1.2)
    A["e4"].talk(t + 1.3, w(7, "puxando") - 0.2)
    put(bet, t, 1150, G - 40, flip=-1, expr="smug", **TIPTOE)
    bet.walk(t + 0.2, w(7, "puxando") - 0.1, 470, y1=G - 40)
    sh(t, w(7, "puxando") - 0.05, "praca", two(560, z=1.0), push(two(560, z=1.0), 1.05),
       cast=["e3", "e4", "beto_roupa"])
    ui(name(t + 0.05, t + 1.4, "OS AMIGOS"))
    t = w(7, "puxando") - 0.05                                               # the can flies out of his hand
    A["e3"].at(t, 0, hold=None, expr="shock", **ARMS_UP)
    float_(P["lata"], t, 420, G - 320, 560, G - 560, 0.5, 0, 40)
    put(bet, t, 520, G - 40, flip=-1, expr="joy", hold=None, armR=150, elbR=0)
    sh(t, w(7, "fazendo") - 0.05, "praca", two(500, z=1.3), push(two(500, z=1.3), 1.06),
       cast=["e3", "beto_roupa"], props=["lata"])
    ui(pow_(t + 0.1, w(7, "fazendo") - 0.05, "SOZINHA?!"))
    sfx((t + 0.05, "whoosh", 0.6), (t + 0.3, "boing", 0.5))
    t = w(7, "fazendo") - 0.05                                               # can, ball, everything floating
    bob(P["lata"], t, B1[7], 380, G - 640)
    bob(P["bola"], t, B1[7], 700, G - 560, amp=50, rate=0.4)
    put(bet, t, 540, G - 40, expr="joy", armL=150, elbL=0, armR=150, elbR=0)
    for n, x0, x1 in (("e3", 200, -400), ("e4", 880, 1500)):
        put(A[n], t, x0, G + 60, flip=(1 if x1 > x0 else -1), expr="shock", **ARMS_UP)
        A[n].at(t + 0.6, 0, expr="cry")
        A[n].walk(t + 0.9, B1[7], x1, kind="run")
    sh(t, B1[7], "praca", (540, G - 430, 0.95), (540, G - 430, 1.0), cast=["e3", "e4", "beto_roupa"],
       props=["lata", "bola"])
    ui(rule(t + 0.05, B1[7], "OBJETOS CARREGADOS CONTINUAM VISÍVEIS"))
    sfx((t + 0.2, "laugh_crowd", 0.3), (t + 0.9, "whoosh", 0.6), (t + 1.0, "boing", 0.5))

    # ===================================================================== 6. the shop (L8)
    t = B0[8]
    for pr in ("lata", "bola"):
        P[pr].at(t, 0, x=-3000)
    put(chef, t, 820, G + 20, flip=-1, expr="smile")
    put(bet, t, -100, G + 40, flip=1, expr="smug", **TIPTOE)
    bet.walk(t + 0.1, t + 1.6, 420, y1=G + 40)
    sh(t, w(8, "e") - 0.05, "bakery", (480, G - 420, 0.95), (500, G - 420, 1.0), cast=["chef", "beto_roupa"])
    ui(tag(t + 0.05, w(8, "e") - 0.05, "NINGUÉM PERCEBE..."))
    sfx((t + 0.1, "ding", 0.5))
    steps(t + 0.1, t + 1.6, 0.35, 0.3)
    t = w(8, "e") - 0.05                                                     # bread and a bottle float about
    put(bet, t, 440, G + 40, flip=1, expr="joy", armL=150, elbL=0, armR=150, elbR=0)
    bob(P["pao"], t, B1[8], 330, G - 620, rot=20)
    bob(P["garrafa"], t + 0.2, B1[8], 560, G - 600, amp=40, rot=-15)
    put(chef, t, 820, G + 20, flip=-1, expr="shock", **ARMS_UP)
    tremble(chef, t + 0.3, B1[8])
    sh(t, B1[8], "bakery", (560, G - 450, 1.05), (560, G - 450, 1.12), cast=["chef", "beto_roupa"],
       props=["pao", "garrafa"])
    ui(pow_(t + 0.2, B1[8], "ASSOMBRAÇÃO?!"))
    sfx((t + 0.1, "whoosh", 0.5), (t + 0.4, "pop", 0.5))

    # ===================================================================== 7. more and more cheeky (L9)
    t = B0[9]
    for pr in ("pao", "garrafa"):
        P[pr].at(t, 0, x=-3000)
    for k, n in enumerate(("e5", "professora", "e7")):
        put(A[n], t, -200 + k * 500, G + 80 * k - 40, flip=1, expr="smile")
        A[n].walk(t, B1[9], 300 + k * 500, y1=G + 80 * k - 40)
    put(bet, t, 540, G + 40, expr="proud", armL=40, elbL=-80, armR=40, elbR=-80)
    for k in range(8):
        bet.at(t + k * 0.25, 0.2, lean=(6 if k % 2 else -6), jump=(14 if k % 2 == 0 else 0))
    sh(t, w(9, "cada") - 0.05, "avenida", (540, G - 420, 1.0), (540, G - 420, 1.05),
       cast=["e5", "professora", "e7", "beto_roupa"])
    t = w(9, "cada") - 0.05
    put(bet, t, 540, G, expr="smug", **dict(FISTS))
    bet.at(t + 0.3, 0.2, tilt=8)
    f.effect(t, "aura", B1[9] - t, x=540, y=G - 420, s=0.9)
    sh(t, B1[9], "avenida", cl(540, "beto_roupa", 2.0), push(cl(540, "beto_roupa", 2.0), 1.12),
       cast=["beto_roupa"])
    ui(pow_(w(9, "abusado") - 0.15, B1[9], "ABUSADO!"))
    sfx((w(9, "abusado"), "boing", 0.5))

    # ===================================================================== 8. following people, listening (L10)
    t = B0[10]
    put(sen, t, 300, G + 20, flip=1, expr="smile")
    sen.walk(t, w(10, "ouvir") - 0.1, 760)
    put(bet, t, -100, G + 20, flip=1, expr="smug", **TIPTOE)
    bet.walk(t, w(10, "ouvir") - 0.1, 450)
    sh(t, w(10, "ouvir") - 0.05, "avenida", (440, G - 420, 0.95), (620, G - 420, 0.95), cast=["senhora",
                                                                                           "beto_roupa"])
    ui(tag(t + 0.05, w(10, "ouvir") - 0.05, "SEGUINDO PESSOAS..."))
    steps(t, w(10, "ouvir") - 0.1, 0.3, 0.3)
    t = w(10, "ouvir") - 0.05                                                # the gossip on the bench
    put(sen, t, 330, G + 20, flip=1, expr="happy")
    put(A["e5"], t, 760, G + 20, flip=-1, expr="happy")
    sen.talk(t, t + 0.9)
    A["e5"].talk(t + 1.0, w(10, "espionar") - 0.2)
    A["e5"].at(t + 1.3, 0.2, expr="worried", lookx=0.4)
    put(bet, t, 545, G - 20, expr="smug", **CUP)
    f.effect(t + 1.3, "sweat", w(10, "espionar") - t - 1.3, x=760, y=G - 520, s=0.7)
    sh(t, w(10, "espionar") - 0.05, "praca", two(545, z=1.25), push(two(545, z=1.25), 1.06),
       cast=["senhora", "e5", "beto_roupa"])
    ui(tag(t + 0.05, w(10, "espionar") - 0.05, "\"VOCÊ SOUBE DA...\""))
    sfx((t + 1.3, "beep", 0.3))
    t = w(10, "espionar") - 0.05                                             # spying with binoculars, hanging off a lamp
    put(bet, t, 520, G - 300, expr="smug", hold=IA.binoculo, armR=150, elbR=-140, armL=170, elbL=0)
    put(A["professora"], t, 880, G + 40, flip=-1, expr="worried", lookx=-0.8)
    tremble(A["professora"], t + 0.3, B1[10])
    sh(t, B1[10], "avenida", (620, G - 520, 1.0), (620, G - 520, 1.06), cast=["beto_roupa", "professora"])
    ui(rule(t + 0.05, B1[10] + 0.4, "ESPIONAR OS MORADORES É GRAVÍSSIMO NESTA CIDADE"))
    sfx((t, "ui_scratch", 0.4))

    # ===================================================================== 9. the wrong place (L11)
    t = B0[11]
    put(bet, t, -150, G + 20, flip=1, expr="smug", **TIPTOE)
    bet.walk(t, w(11, "lugar") - 0.1, 420, y1=G + 20)
    put(pol, t, 860, G, flip=-1, expr="neutral", lookx=0.5)
    sh(t, w(11, "lugar") - 0.05, "delegacia_dentro", (480, G - 420, 0.95), (520, G - 420, 1.0),
       cast=["beto_roupa", "policial"])
    ui(tag(t + 0.05, w(11, "lugar") - 0.05, "A DELEGACIA?!"))
    sfx((t, "crickets", 0.4))
    steps(t, w(11, "lugar") - 0.1, 0.35, 0.3)
    t = w(11, "lugar") - 0.05                                                # reading the secret files
    float_(P["papel"], t + 0.3, 640, G - 200, 560, G - 560, 0.6, 0, -8)
    put(bet, t, 420, G + 20, flip=1, expr="smug", armL=150, elbL=-30, armR=150, elbR=-30)
    put(pol, t, 860, G, flip=1, expr="neutral", lookx=0.8)
    sh(t, B1[11], "delegacia_dentro", (580, G - 440, 1.1), (580, G - 440, 1.18), cast=["beto_roupa", "policial"],
       props=["papel"])
    ui(pow_(t + 0.4, B1[11], "LUGAR ERRADO!"))
    sfx((t + 0.3, "whoosh", 0.4))

    # ===================================================================== 10. objects move: a scream (L12)
    t = B0[12]
    bob(P["papel"], t, w(12, "começou") - 0.05, 520, G - 600, rot=10)
    float_(P["xicara"], t + 0.5, 760, G - 220, 640, G - 520, 0.6)
    put(bet, t, 420, G + 20, flip=1, expr="joy", armL=150, elbL=-30, armR=150, elbR=-30)
    put(pol, t, 860, G, flip=-1, expr="neutral", lookx=-0.8)
    pol.at(t + 0.7, 0.2, expr="shock")
    sh(t, w(12, "começou") - 0.05, "delegacia_dentro", (600, G - 440, 1.05), (600, G - 440, 1.1),
       cast=["beto_roupa", "policial"], props=["papel", "xicara"])
    sfx((t + 0.5, "whoosh", 0.4), (t + 1.0, "tick", 0.5), (t + 1.4, "tick", 0.5))
    t = w(12, "começou") - 0.05                                              # AAAAH!
    put(pol, t, 540, G, expr="shock", armL=170, elbL=20, armR=170, elbR=20)
    pol.talk(t, B1[12])
    f.shake(t + 0.1, B1[12] - t, 22)
    sh(t, B1[12], "delegacia_dentro", cl(540, "policial", 2.6), push(cl(540, "policial", 2.6), 1.15),
       cast=["policial"], e="out")
    ui(pow_(t + 0.05, B1[12], "AAAAAH!"))
    sfx((t, "boom", 0.6), (t + 0.1, "zap", 0.4))

    # ===================================================================== 11. the town on alert (L13-L14)
    t = B0[13]
    for pr in ("papel", "xicara"):
        P[pr].at(t, 0, x=-3000)
    for k, n in enumerate(("e1", "e2", "senhora", "e4", "homem")):
        x0 = (-200 if k % 2 else 1300)
        put(A[n], t, x0, G + 20 + k * 40, flip=(1 if k % 2 else -1), expr="shock", **ARMS_UP)
        A[n].walk(t, w(13, "inteira") + 0.2, 180 + k * 180, kind="run", y1=G + 20 + k * 40)
    sh(t, w(13, "inteira") - 0.05, "avenida", (540, G - 380, 0.85), (540, G - 380, 0.9),
       cast=["e1", "e2", "senhora", "e4", "homem"])
    ui(IA.alerta(t, B1[13]))
    steps(t, w(13, "inteira"), 0.1, 0.4)
    sfx((t, "whoosh", 0.6))
    t = w(13, "inteira") - 0.05
    for k, n in enumerate(("e1", "e2", "senhora", "e4", "homem")):
        put(A[n], t, 160 + k * 190, G + (k % 2) * 50, flip=(1 if k < 2 else -1), expr="shock", lookx=0.3 * (k - 2))
    sh(t, B1[13], "avenida", (540, G - 380, 0.95), (540, G - 380, 1.02), cast=["e1", "e2", "senhora", "e4", "homem"])
    ui(IA.alerta(t, B1[13]), pow_(w(13, "alerta") - 0.1, B1[13], "ALERTA!"))
    sfx((w(13, "alerta"), "boom", 0.5))
    t = B0[14]                                                               # the officer warns everyone
    put(pol, t, 300, G + 20, flip=1, expr="angry", **POINT)
    pol.talk(t, w(14, "homem") - 0.1)
    for k, n in enumerate(("e1", "senhora", "homem")):
        put(A[n], t, 560 + k * 190, G + (k % 2) * 40, flip=-1, expr="shock", lookx=-0.6)
    sh(t, w(14, "homem") - 0.05, "praca", (520, G - 380, 1.0), (520, G - 380, 1.05),
       cast=["policial", "e1", "senhora", "homem"])
    ui(tag(t + 0.05, w(14, "homem") - 0.05, "\"ALGUÉM NOS ESPIONA!\""))
    t = w(14, "homem") - 0.05                                                # outrage: let's find him
    for k, n in enumerate(("e1", "e2", "senhora", "homem", "chef", "e4")):
        put(A[n], t, 100 + k * 175, G + (k % 2) * 50, flip=(1 if k < 3 else -1), expr="angry", **FISTS)
        A[n].at(t + 0.3 + k * 0.05, 0.15, "out", jump=30)
        A[n].at(t + 0.5 + k * 0.05, 0.15, jump=0)
    sh(t, B1[14], "praca", (540, G - 380, 0.9), (540, G - 380, 0.96),
       cast=["e1", "e2", "senhora", "homem", "chef", "e4"])
    ui(pow_(w(14, "invisível") - 0.1, B1[14], "UM HOMEM INVISÍVEL!"),
       rule(t + 0.05, B1[14], "ESPIONAR OS MORADORES É GRAVÍSSIMO NESTA CIDADE"))
    sfx((t + 0.2, "roar", 0.4))

    # ===================================================================== 12. caught: the BETO cap (L15)
    t = B0[15]
    put(bet, t, 540, G, expr="smug", over=IA.over_bone, armL=150, elbL=-150, armR=150, elbR=-150)
    sh(t, w(15, "alguém") - 0.05, "praca", cl(540, "beto_roupa", 1.6), push(cl(540, "beto_roupa", 1.6), 1.12),
       cast=["beto_roupa"])
    ui(tag(t + 0.05, w(15, "alguém") - 0.05, "SEGURO... SERÁ?"))
    sfx((t + 0.1, "sparkle", 0.3))
    t = w(15, "alguém") - 0.05                                               # a man spots the floating cap
    put(bet, t, 700, G, flip=-1, expr="smug", over=IA.over_bone)
    put(hom, t, 300, G + 20, flip=1, expr="shock", lookx=1.0)
    hom.at(w(15, "descobrir"), 0.2, expr="angry", **POINT)
    hom.talk(w(15, "descobrir"), B1[15] - 0.1)
    sh(t, w(15, "descobrir") - 0.05, "praca", two(500, z=1.2), push(two(500, z=1.2), 1.06),
       cast=["homem", "beto_roupa"])
    sfx((t + 0.2, "tick", 0.5))
    t = w(15, "descobrir") - 0.05                                            # the cap, close: BETO
    put(bet, t, 540, G, expr="shock", over=IA.over_bone)
    sh(t, B1[15], "praca", (540, G - 540, 2.4), (540, G - 540, 2.8), cast=["beto_roupa"])
    ui(pow_(t + 0.1, B1[15], "É O BETO!"))
    f.shake(t + 0.1, 0.4, 16)
    sfx((t + 0.1, "boom", 0.6))

    # ===================================================================== 13. the chase (L16-L18)
    t = B0[16]                                                               # everyone charges
    pack = ["homem", "senhora", "e1", "e2", "chef", "policial", "e4", "e5"]
    for k, n in enumerate(pack):
        put(A[n], t, 120 + (k % 4) * 280, G - 60 + (k // 4) * 160, s=0.9 + 0.1 * (k // 4), flip=(1 if k % 4 < 2 else -1),
            expr="angry", **FISTS)
        A[n].at(t, B1[16] - t, "lin", y=G + 260 + (k // 4) * 160, s=1.25)
    sh(t, w(16, "persegui-lo") - 0.05, "praca", (540, 1000, 0.8), (540, 1050, 0.95), cast=pack, e="lin")
    ui(pow_(t + 0.2, B1[16] + 0.2, "PEGA!"))
    sfx((t, "roar", 0.6))
    steps(t, B1[16], 0.08, 0.4)
    t = w(16, "persegui-lo") - 0.05                                          # Beto: run!
    put(bet, t, 540, G, expr="shock", over=IA.over_bone, **ARMS_UP)
    bet.at(t + 0.15, 0.15, "out", jump=70)
    bet.at(t + 0.3, 0.15, jump=0)
    sh(t, B1[16], "praca", cl(540, "beto_roupa", 1.8), push(cl(540, "beto_roupa", 1.8), 1.12), cast=["beto_roupa"])
    sfx((t + 0.15, "boing", 0.6))
    t = B0[17]                                                               # side view: the town behind him
    put(bet, t, 300, G + 40, flip=1, expr="shock", over=IA.over_bone)
    bet.walk(t, w(17, "com") - 0.05, 1100, kind="run")
    run(["homem", "policial", "senhora", "e1", "chef", "e2"], t + 0.3, w(17, "com") - 0.05, -200, 760, gap=170)
    f.effect(t, "speed", w(17, "com") - t, x=540, y=G - 300, s=1.0)
    sh(t, w(17, "com") - 0.05, "avenida", (300, G - 420, 0.85), (900, G - 420, 0.85),
       cast=["beto_roupa", "homem", "policial", "senhora", "e1", "chef", "e2"])
    steps(t, w(17, "com"), 0.08, 0.5)
    sfx((t, "whoosh", 0.6))
    t = w(17, "com") - 0.05                                                  # front view: a wall of people
    put(bet, t, 540, G + 200, expr="cry", over=IA.over_bone)
    bet.walk(t, B1[17], 560, kind="run", y1=G + 260)
    big = ["e1", "e2", "e3", "e4", "e5", "professora", "e7", "e8", "senhora", "homem", "chef", "policial", "policial2",
           "professor", "mae_beto"]
    for k, n in enumerate(big):
        row = k // 5
        put(A[n], t, -120 + (k % 5) * 330 + row * 80, G - 260 + row * 110, s=0.7 + 0.08 * row,
            flip=(1 if k % 2 else -1), expr="angry", **FISTS)
        A[n].at(t, B1[17] - t, "lin", y=G - 160 + row * 110)
    sh(t, B1[17], "avenida", (540, 950, 0.78), (540, 980, 0.86), cast=big + ["beto_roupa"])
    ui(rule(t + 0.05, B1[17], "A CIDADE INTEIRA ATRÁS DO BETO"))
    steps(t, B1[17], 0.07, 0.5)
    sfx((t, "roar", 0.5))
    t = B0[18]                                                               # running, looking back
    put(bet, t, 200, G + 40, flip=1, expr="cry", over=IA.over_bone, turn=-0.6)
    bet.walk(t, B1[18], 900, kind="run")
    run(["homem", "policial", "chef"], t, B1[18], -350, 450, gap=200)
    sh(t, B1[18], "bairro", (450, G - 420, 0.95), (700, G - 420, 0.95),
       cast=["beto_roupa", "homem", "policial", "chef"])
    steps(t, B1[18], 0.08, 0.5)

    # ===================================================================== 14. "CALM DOWN! I WAS ONLY TESTING IT!" (L19-L21)
    t = B0[19]
    put(bet, t, 540, G, expr="cry", over=IA.over_bone, **ARMS_UP)
    bet.talk(w(19, "calma"), B1[20] - 0.1)
    for k in range(10):
        bet.at(t + k * 0.2, 0.15, armL=(150 if k % 2 else 175), armR=(175 if k % 2 else 150))
    sh(t, B1[19], "bairro", cl(540, "beto_roupa", 1.8), push(cl(540, "beto_roupa", 1.8), 1.12),
       cast=["beto_roupa"], e="out")
    ui(pow_(w(19, "calma") - 0.05, B1[19] + 0.05, "CALMA!"))
    t = B0[20]
    put(bet, t, 380, G + 20, flip=-1, expr="worried", over=IA.over_bone, armL=70, elbL=-80, armR=70, elbR=-80)
    bet.talk(t, B1[20] - 0.1)
    for n, x in (("homem", 760), ("policial", 980)):
        put(A[n], t, x, G, flip=-1, expr="angry", **FISTS)
    sh(t, B1[20], "bairro", two(600, z=1.0), push(two(600, z=1.0), 1.06), cast=["beto_roupa", "homem", "policial"])
    ui(tag(t + 0.05, B1[20], "\"EU SÓ ESTAVA TESTANDO A ROUPA!\""))
    t = B0[21]                                                               # nobody cares
    for k, n in enumerate(("homem", "senhora", "policial")):
        put(A[n], t, 260 + k * 280, G + (k % 2) * 30, expr="angry", **FISTS)
        A[n].at(t + 0.2, 0.2, "out", jump=40)
        A[n].at(t + 0.4, 0.2, jump=0)
    sh(t, B1[21], "bairro", (540, G - 400, 1.0), (540, G - 400, 1.06), cast=["homem", "senhora", "policial"])
    ui(pow_(t + 0.1, B1[21], "NINGUÉM QUER SABER!"))
    sfx((t + 0.1, "ui_error", 0.6), (t + 0.2, "roar", 0.4))

    # ===================================================================== 15. ending: PEGA O BETO! (L22)
    t = B0[22]                                                               # running, eyes to the camera
    put(bet, t, 540, G + 40, expr="cry", over=IA.over_bone)
    for k in range(12):
        bet.at(t + k * 0.13, 0.1, jump=(26 if k % 2 == 0 else 0), legL=(30 if k % 2 else -30),
               legR=(-30 if k % 2 else 30), armL=(40 if k % 2 else -20), armR=(-20 if k % 2 else 40))
    f.effect(t, "speed", w(22, "era") - t, x=540, y=G - 300, s=1.0)
    sh(t, w(22, "era") - 0.05, "avenida", cl(540, "beto_roupa", 1.7, G + 40),
       push(cl(540, "beto_roupa", 1.7, G + 40), 1.1), cast=["beto_roupa"])
    ui(tag(t + 0.05, w(22, "era") - 0.05, "FICAR INVISÍVEL ERA..."))
    t = w(22, "era") - 0.05                                                  # 'incrível...' a quick smug flash
    put(bet, t, 540, G + 40, expr="smug", over=IA.over_bone, armR=150, elbR=40)
    f.effect(t, "sparkle", w(22, "até") - t, x=540, y=G - 400, s=1.1)
    sh(t, w(22, "até") - 0.05, "avenida", cl(540, "beto_roupa", 2.0, G + 40), push(cl(540, "beto_roupa", 2.0, G + 40),
                                                                                   1.06), cast=["beto_roupa"])
    ui(pow_(w(22, "incrível") - 0.05, w(22, "até") - 0.05, "INCRÍVEL!"))
    sfx((t, "sparkle", 0.6))
    t = w(22, "até") - 0.05                                                  # the whole town piles on: dust cloud
    put(bet, t, 540, G + 60, expr="cry", over=IA.over_bone, **ARMS_UP)
    run(["homem", "policial", "senhora", "chef", "e1", "e2", "e4", "e5"], t, t + 0.6, -300, 380, gap=120)
    run(["professora", "e7", "e8", "professor"], t, t + 0.6, 1400, 700, gap=120)
    f.effect(t + 0.6, "smoke", BLACK - t - 0.6, x=540, y=G - 300, s=2.2)
    f.effect(t + 0.6, "stars", BLACK - t - 0.6, x=540, y=G - 600, s=1.2)
    f.shake(t + 0.6, BLACK - t - 0.6, 18)
    float_(P["bone"], t + 1.0, 540, G - 520, 900, G - 1100, 0.8, 0, 220, "out")
    sh(t, w(22, "mundo") + 0.3, "avenida", (540, G - 420, 0.9), (540, G - 420, 0.96),
       cast=["beto_roupa", "homem", "policial", "senhora", "chef", "e1", "e2", "e4", "e5", "professora", "e7", "e8",
             "professor"], props=["bone"])
    ui(pow_(t + 0.6, BLACK, "PEGA O BETO!"))
    sfx((t + 0.6, "punch", 0.6), (t + 0.8, "boing", 0.5), (t + 1.0, "punch", 0.5), (t + 1.3, "laugh_crowd", 0.4))
    t = w(22, "mundo") + 0.3                                                 # he slips out of the pile, still fleeing
    put(bet, t, 520, G + 40, flip=1, expr="cry")
    bet.walk(t, BLACK, 1300, kind="run")
    for k, n in enumerate(("homem", "policial", "senhora", "chef")):
        put(A[n], t, 250 - k * 30, G + 60 + (k % 2) * 40, expr="dizzy", flip=1)
    f.effect(t, "stars", BLACK - t, x=230, y=G - 500, s=1.0)
    sh(t, BLACK, "avenida", (640, G - 420, 0.95), (700, G - 420, 0.95),
       cast=["homem", "policial", "senhora", "chef", "beto_roupa"])
    ui(tag(t + 0.05, BLACK, "...ATÉ TODO MUNDO QUERER TE PEGAR!"))
    steps(t, BLACK, 0.08, 0.4)
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       tag(BLACK + 0.05, END + 1, "PEGA O BETO!"))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[7], "light"), (B0[11], "dark"), (B0[16], "epic"), (B0[22], "light")]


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
