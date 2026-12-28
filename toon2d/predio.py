"""'Beto tentou entrar no prédio proibido!' (Beto; the bouncer; red-faced, happy visitors; a stranger who walks right in).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/predio/audio/narracao_original.mp3, untouched).
The building's inside is never shown: an open door is only light. Reuses the porta plaza ('largo') and rope sign.

python -m toon2d.nariz_voice predio && python -m toon2d.beto_voice predio   word timings (script.json hand-checked)
python -m toon2d.predio --check                                            check_*.jpg (one tile per shot)
python -m toon2d.predio                                                    out.mp4
"""
import json
import os
import subprocess
import sys
import time

import skia

from . import scenes as S
from . import scenes3 as S3
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN  # noqa: F401  (registers avenida, quarto...)
from . import pensamentos as PS
from . import monstro as MS
from . import espirro as ES
from . import porta as PT  # noqa: F401  (registers largo, largo_tarde; confetti, quest fx)
from . import telao as TL
from . import predio_art as PA
from .engine import Film, render
from .gfx import fill
from .vingadores import REST, ARMS_UP, FISTS, POINT, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "predio")
G = S.FLOOR
DX, DY = 540, G - 160                       # the building's door: centre x, base y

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
LOOKS = PA.looks(ES.LOOKS)
CROSS = dict(armL=60, elbL=-120, armR=60, elbR=-120)                  # arms folded (the bouncer)
THUMB = dict(armR=150, elbR=40)
PLEAD = dict(armL=70, elbL=-80, armR=70, elbR=-80)


def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    TL.LOOKS.update(LOOKS)
    PEOPLE = ["beto_kid", "beto18", "beto18_terno", "seg", "seg2", "reporter", "desconhecido", "senhora", "homem",
              "empresario", "professor", "mae_beto", "a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G, red=0.0) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    kid, bet, ter, seg, seg2, rep, des = (A[k] for k in ("beto_kid", "beto18", "beto18_terno", "seg", "seg2",
                                                         "reporter", "desconhecido"))

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        kw.setdefault("red", 0.0)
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

    def nope(a, t0, t1, rate=0.22):                                          # shake the head: no
        k = 0
        while t0 + k * rate < t1:
            a.at(t0 + k * rate, rate * 0.8, turn=(0.5 if k % 2 == 0 else -0.5))
            k += 1
        a.at(t1, 0.1, turn=0.0)

    pd = f.prop("predio", PA.predio, x=DX, y=DY, s=1.0, open=0.0, glow=0.5, ph=0.0, carpet=1.0, z=-700)
    pd.at(0, END, "lin", ph=END)
    rope = f.prop("corda", PT.corda, x=DX, y=G - 60, s=1.0, z=-80)  # noqa: F841
    curb = f.prop("calcada", PA.calcada, x=-3000, y=G, s=1.0, z=600)
    dream = f.prop("sonho", PA.sonho, x=-3000, y=0, s=1.0, a=0.0, z=2000)
    bed = f.prop("cama", TL.bed_beto, x=-3000, y=G, s=1.0, ph=0.0, talk=0.0, teddy=0.0, bub=0.0, who="beto18",
                 z=-50)
    bed.at(0, END, "lin", ph=END)
    BLD = ["predio", "corda"]
    SEG = (DX + 300, G - 40)                                                  # where the bouncer stands

    def opn(t, d=0.4):
        pd.at(t, d, "out", open=1.0)
        sfx((t, "door_open", 0.8))

    def shut(t, d=0.3, g=0.9):
        pd.at(t, d, open=0.0)
        sfx((t + d - 0.05, "door_close", g))

    def enter(a, t0, t1, x0):
        """Walk from x0 into the open door; gone at t1 (light flash)."""
        put(a, t0, x0, G, expr="happy", flip=(1 if x0 < DX else -1))
        a.walk(t0, t1 - 0.05, DX, y1=DY + 30)
        a.at(t1 - 0.3, 0.25, s=0.86)
        hide(a, t=t1)
        f.effect(t1 - 0.05, "glow", 0.5, x=DX, y=DY - 400, s=1.0, color=0xFFF6D8)
        sfx((t1 - 0.05, "whoosh", 0.5))

    def leave(a, t0, x1, t1, jump=True):
        """Burst out of the open door, face completely red, overjoyed."""
        put(a, t0, DX, DY + 30, s=0.86, expr="joy", red=1.0, **ARMS_UP)
        a.at(t0 + 0.05, 0.3, "out", s=1.0)
        a.walk(t0, t0 + 0.6, x1, y1=G)
        if jump:
            joyjump(a, t0 + 0.6, t1)
        f.effect(t0, "sparkle", 0.8, x=DX, y=DY - 400, s=1.2)
        sfx((t0 + 0.1, "sparkle", 0.6), (t0 + 0.2, "boing", 0.4))

    def guard(t, x=SEG[0], y=SEG[1], a=None, **kw):
        put(a or seg, t, x, y, expr="neutral", flip=-1, **dict(CROSS, **kw))

    WIDE = (DX, 470, 0.68)                                                   # the whole building + the square
    DOORW = (DX, 1000, 0.95)
    SIGN = (DX, -250, 1.3)                                        # the '???' neon

    # ===================================================================== 1. Pikalândia and its building (L0)
    t = 0.0
    rush = [("a1", -300, 330), ("a2", 1400, 760), ("a3", -500, 180), ("a4", 1600, 900), ("a5", 200, 420)]
    for n, x0, x1 in rush:
        put(A[n], t, x0, G + 120, expr="joy", flip=(1 if x1 > x0 else -1))
        A[n].walk(t, 1.7, x1, kind="run")
    sh(t, 1.75, "largo", (DX, -40, 1.0), WIDE, cast=[n for n, _, _ in rush], props=BLD, e="out")
    ui(rule(0.05, w(0, "existia") + 0.6, "EM PIKALÂNDIA, TODO MUNDO SONHA COM O PRÉDIO"))
    sfx((0.0, "whoosh", 0.8), (0.1, "rise", 0.6), (0.3, "applause", 0.5))
    steps(0.0, 1.7, 0.12, 0.3)
    t = 1.75                                                                 # the colourful town admires it
    town = [("a6", 150, 1, "joy"), ("homem", 420, 1, "shock"), ("senhora", 700, -1, "love"), ("a7", 950, -1, "joy")]
    for n, x, fl, ex in town:
        put(A[n], t, x, G + 40, flip=fl, expr=ex, looky=-0.8, lookx=0.3 * fl, **(POINT if n == "homem" else {}))
    pd.at(t, 0, glow=0.8)
    sh(t, w(0, "extremamente") - 0.05, "largo", (DX, 1050, 0.78), (DX, 1000, 0.84),
       cast=[n for n, _, _, _ in town], props=BLD)
    ui(name(t + 0.05, w(0, "extremamente") - 0.05, "PIKALÂNDIA"))
    sfx((t, "ding", 0.5))
    t = w(0, "extremamente") - 0.05                                          # camera flashes on the sign
    for k in range(4):
        f.effect(t + 0.1 + k * 0.28, "flash", 0.2, x=DX - 300 + k * 200, y=DY - 1950, s=1.0)
        sfx((t + 0.1 + k * 0.28, "ui_pop", 0.5))
    sh(t, B1[0], "largo", SIGN, push(SIGN, 1.15), props=["predio"])
    ui(pow_(t + 0.1, B1[0], "FAMOSO!"))

    # ===================================================================== 2. the famous building (L1 first half)
    t = B0[1]
    opn(t + 0.2)
    enter(A["a1"], t, w(1, "e") - 0.1, DX - 380)
    enter(A["a3"], t + 0.4, w(1, "e") - 0.05, DX + 380)
    guard(t)
    sh(t, w(1, "e") - 0.05, "largo", DOORW, push(DOORW, 1.05), cast=["a1", "a3", "seg"], props=BLD)
    ui(tag(t + 0.05, w(1, "e") - 0.05, "TODO MUNDO CONHECE"))
    steps(t, w(1, "e") - 0.3, 0.2, 0.3)
    t = w(1, "e") - 0.05                                                     # shut. mystery. the rope sign
    shut(t + 0.05)
    pd.at(t, 0.3, glow=1.0)
    sh(t, w(1, "quando") - 0.05, "largo", (DX - 480, 1080, 1.2), (DX - 440, 1060, 1.28), props=BLD)
    sfx((t + 0.3, "rise", 0.5))

    # ===================================================================== 3. the tradition: 18 (L1 second half)
    t = w(1, "quando") - 0.05
    put(A["a5"], t, 540, G, expr="joy", hold=PT.bolo18, armR=40, elbR=-110)
    put(A["a2"], t, 220, G + 20, flip=1, expr="joy", **ARMS_UP)
    put(A["a8"], t, 860, G + 20, flip=-1, expr="joy", **ARMS_UP)
    f.effect(t, "confetti", w(1, "todos") - t, x=540, y=0, s=1.0)
    sh(t, w(1, "todos") - 0.05, "bairro", (540, G - 420, 1.15), (540, G - 440, 1.22), cast=["a5", "a2", "a8"])
    ui(pow_(w(1, "18") - 0.1, w(1, "todos") - 0.05, "18 ANOS!"))
    sfx((t, "applause", 0.7), (w(1, "18"), "ding", 0.6))
    t = w(1, "todos") - 0.05                                                 # the 18-year-olds run to it
    for n, x0, x1 in (("a5", -200, 330), ("a2", -420, 120), ("a8", 1300, 760)):
        put(A[n], t, x0, G + 60, expr="joy", flip=(1 if x1 > x0 else -1))
        A[n].walk(t, t + 1.0, x1, kind="run")
        A[n].at(t + 1.1, 0.2, **ARMS_UP)
    sh(t, B1[1], "largo", DOORW, push(DOORW, 1.04), cast=["a5", "a2", "a8"], props=BLD)
    ui(rule(t + 0.05, B1[1] + 0.3, "AOS 18 ANOS, TODOS PODEM TENTAR ENTRAR"))
    steps(t, t + 1.0, 0.1, 0.4)

    # ===================================================================== 4. in... and out, red and smiling (L2-L4)
    t = B0[2]                                                                # something strange
    pd.at(t, 0, glow=0.4)
    pd.at(t, B1[2] - t, glow=1.0)
    sh(t, B1[2], "largo", (DX, DY - 360, 1.3), (DX, DY - 380, 1.7), props=["predio"], e="lin")
    f.effect(t + 0.2, "quest", B1[2] - t, x=DX, y=DY - 800, s=1.2)
    sfx((t, "tick", 0.5), (t + 0.6, "tick", 0.5), (t + 1.2, "tick", 0.5))
    t = B0[3]                                                                # two go in...
    opn(t + 0.1)
    enter(A["a4"], t, w(3, "saíam") - 0.1, DX - 360)
    enter(A["a6"], t + 0.3, w(3, "saíam") - 0.05, DX + 360)
    guard(t)
    shut(w(3, "saíam") - 0.3)
    sh(t, w(3, "saíam") - 0.05, "largo", DOORW, push(DOORW, 1.05), cast=["a4", "a6", "seg"], props=BLD)
    t = w(3, "saíam") - 0.05                                                 # ...and come out red
    opn(t)
    leave(A["a4"], t + 0.05, DX - 220, w(3, "completamente") + 0.6)
    leave(A["a6"], t + 0.25, DX + 220, w(3, "completamente") + 0.6)
    sh(t, w(3, "vermelhas") - 0.05, "largo", DOORW, push(DOORW, 1.06), cast=["a4", "a6"], props=BLD)
    t = w(3, "vermelhas") - 0.05                                             # close: completely red
    shut(t)
    put(A["a4"], t, 400, G, expr="joy", red=1.0, flip=1)
    put(A["a6"], t, 680, G, expr="joy", red=1.0, flip=-1)
    sh(t, w(3, "dizendo") - 0.05, "largo", (540, G - 470, 1.9), (540, G - 470, 2.05), cast=["a4", "a6"])
    ui(pow_(t + 0.05, w(3, "dizendo") - 0.05, "VERMELHOS!"))
    sfx((t + 0.05, "boing", 0.6))
    t = w(3, "dizendo") - 0.05                                               # "perfect!"
    put(A["a4"], t, 400, G, expr="joy", red=1.0, flip=1, **THUMB)
    put(A["a6"], t, 680, G, expr="joy", red=1.0, flip=-1, **THUMB)
    A["a4"].talk(t, B1[3] - 0.2)
    A["a6"].talk(t + 0.2, B1[3] - 0.2)
    f.effect(t, "sparkle", B1[3] - t, x=540, y=G - 560, s=1.1)
    sh(t, B1[3], "largo", (540, G - 440, 1.35), (540, G - 440, 1.45), cast=["a4", "a6"])
    ui(tag(t + 0.05, B1[3], "\"FOI PERFEITO!\""), rule(t + 0.05, B1[3], "TODOS SAEM SATISFEITOS"))
    sfx((t + 0.1, "laugh_crowd", 0.4))
    t = B0[4]                                                                # "see you tomorrow!"
    opn(t)
    leave(A["senhora"], t + 0.05, DX + 120, w(4, "voltar") - 0.05, jump=False)
    sh(t, w(4, "voltar") - 0.05, "largo", DOORW, push(DOORW, 1.05), cast=["senhora"], props=BLD)
    t = w(4, "voltar") - 0.05
    shut(t)
    put(A["senhora"], t, 540, G, expr="joy", red=1.0, armR=165, elbR=10, armL=120, elbL=30)
    for k in range(6):
        A["senhora"].at(t + k * 0.22, 0.15, armR=(150 if k % 2 else 175))
    A["senhora"].talk(t + 0.1, B1[4] - 0.2)
    sh(t, B1[4], "largo", cl(540, "senhora", 1.8), push(cl(540, "senhora", 1.8), 1.08), cast=["senhora"])
    ui(tag(t + 0.05, B1[4], "\"AMANHÃ EU VOLTO!\""), rule(t + 0.05, B1[4], "MUITOS PROMETEM VOLTAR"))

    # ===================================================================== 5. the mystery: nobody tells (L5)
    t = B0[5]
    put(rep, t, 330, G, expr="happy", flip=1, hold=S3.mic, armR=120, elbR=-60)
    put(A["a7"], t, 720, G, expr="joy", red=1.0, flip=-1)
    sh(t, w(5, "realmente") - 0.05, "largo", two(525), push(two(525), 1.05), cast=["reporter", "a7"], props=BLD)
    ui(tag(t + 0.05, w(5, "realmente") - 0.05, "\"O QUE TEM LÁ DENTRO?\""), name(t + 0.05, t + 1.4, "REPÓRTER"))
    rep.talk(t, t + 1.0)
    sfx((t, "ui_pop", 0.5))
    t = w(5, "realmente") - 0.05                                             # zipped lips, giggling
    put(A["a7"], t, 540, G, expr="joy", red=1.0, armR=150, elbR=-150, armL=150, elbL=-150)
    for k in range(5):
        A["a7"].at(t + k * 0.2, 0.12, jump=(18 if k % 2 == 0 else 0))
    sh(t, B1[5], "largo", cl(540, "a7", 2.0), push(cl(540, "a7", 2.0), 1.1), cast=["a7"])
    ui(pow_(t + 0.05, B1[5], "SEGREDO!"), rule(t + 0.05, B1[5], "NINGUÉM CONTA O QUE ACONTECE LÁ DENTRO"))
    sfx((t + 0.1, "laugh_crowd", 0.3), (t + 0.05, "ui_scratch", 0.4))

    # ===================================================================== 6. Beto's dream, since he was a kid (L6-L7)
    t = B0[6]                                                                # little Beto, far, staring up
    put(kid, t, 120, G + 200, expr="love", flip=1, looky=-0.9, lookx=0.6)
    sh(t, w(6, "momento") - 0.05, "largo", (360, 800, 0.78), (380, 820, 0.84), cast=["beto_kid"], props=BLD)
    f.effect(t + 0.2, "hearts", w(6, "momento") - t, x=120, y=G - 300, s=0.8)
    t = w(6, "momento") - 0.05
    put(kid, t, 540, G, expr="love", looky=-0.6)
    f.effect(t, "shine", B1[6] - t, x=540, y=G - 380, s=0.8)
    sh(t, B1[6], "largo", cl(540, "beto_kid", 2.6), push(cl(540, "beto_kid", 2.6), 1.12), cast=["beto_kid"])
    ui(name(w(6, "beto") - 0.15, B1[6] + 0.6, "BETO"))
    sfx((w(6, "beto") - 0.1, "ding", 0.6))
    t = B0[7]                                                                # hours imagining, in his room
    put(kid, t, 520, G, expr="love", looky=-0.4, lookx=0.3, armR=150, elbR=-150)
    dream.at(t, 0, x=760, y=G - 860, s=1.1, a=0.0)
    dream.at(t + 0.2, 0.3, "back", a=1.0)
    sh(t, w(7, "seria") - 0.05, "quarto", (600, G - 600, 1.05), (600, G - 620, 1.12), cast=["beto_kid"],
       props=["sonho"])
    ui(tag(t + 0.05, w(7, "seria") - 0.05, "HORAS SONHANDO..."))
    sfx((t + 0.2, "pop", 0.6))
    t = w(7, "seria") - 0.05                                                 # in the dream: the door opens for him
    dream.at(t, 0, a=0.0)
    pd.at(t, 0, open=0.0)
    opn(t + 0.3)
    put(kid, t, 540, G + 60, expr="joy", **ARMS_UP)
    joyjump(kid, t + 0.3, w(7, "prédio") - 0.1, h=60)
    sh(t, w(7, "prédio") - 0.1, "largo", DOORW, push(DOORW, 1.06), cast=["beto_kid"], props=BLD)
    ui(tag(t + 0.05, w(7, "prédio") - 0.1, "NO SONHO..."))
    t = w(7, "prédio") - 0.1                                                 # ...he grows up
    shut(t, 0.1, 0.0)
    put(kid, t, 540, G, expr="love")
    hide(kid, t=t + 0.45)
    put(bet, t + 0.45, 540, G, expr="happy")
    f.effect(t + 0.35, "puf", 0.5, x=540, y=G - 300, s=1.2)
    sh(t, B1[7], "quarto", (540, G - 420, 1.25), (540, G - 430, 1.3), cast=["beto_kid", "beto18"])
    ui(tag(t + 0.05, B1[7] + 0.4, "ANOS DEPOIS..."))
    sfx((t + 0.35, "puf", 0.7))

    # ===================================================================== 7. the big day (L8-L9)
    t = B0[8]                                                                # 18 today!
    put(bet, t, 540, G, expr="joy", hold=PT.bolo18, armR=40, elbR=-110)
    f.effect(t, "confetti", B1[8] - t, x=540, y=0, s=1.0)
    sh(t, w(8, "18") - 0.05, "quarto", (540, G - 430, 1.2), (540, G - 450, 1.3), cast=["beto18"])
    sfx((t, "applause", 0.5))
    t = w(8, "18") - 0.05
    put(bet, t, 540, G, expr="joy", **ARMS_UP)
    joyjump(bet, t, B1[8], h=80)
    sh(t, B1[8], "quarto", cl(540, "beto18", 1.9), push(cl(540, "beto18", 1.9), 1.12), cast=["beto18"])
    ui(pow_(t + 0.05, B1[8], "18 ANOS!"))
    sfx((t + 0.05, "ding", 0.7), (t + 0.3, "boing", 0.5))
    t = B0[9]                                                                # wakes up early
    hide(bet, t=t)
    bed.at(t, 0, x=600, y=G + 40, s=0.9, talk=1.0)
    bed.at(w(9, "cedo") - 0.1, 0, talk=0.0)
    sh(t, w(9, "colocou") - 0.05, "quarto", (560, G - 330, 1.0), (560, G - 340, 1.06), props=["cama"])
    ui(tag(t + 0.05, w(9, "colocou") - 0.05, "06:00"))
    sfx((t + 0.1, "ui_error", 0.4), (w(9, "cedo") - 0.1, "boing", 0.6))
    t = w(9, "colocou") - 0.05                                               # best clothes: poof!
    bed.at(t, 0, x=-3000)
    put(bet, t, 540, G, expr="happy")
    hide(bet, t=t + 0.35)
    put(ter, t + 0.35, 540, G, expr="proud", **ARMS_UP)
    ter.at(t + 0.8, 0.3, **REST)
    f.effect(t + 0.25, "puf", 0.5, x=540, y=G - 300, s=1.3)
    f.effect(t + 0.5, "sparkle", w(9, "correu") - t - 0.5, x=540, y=G - 380, s=1.1)
    sh(t, w(9, "correu") - 0.05, "quarto", (540, G - 420, 1.25), (540, G - 430, 1.32), cast=["beto18", "beto18_terno"])
    ui(tag(t + 0.4, w(9, "correu") - 0.05, "A MELHOR ROUPA!"))
    sfx((t + 0.25, "puf", 0.7), (t + 0.5, "sparkle", 0.6))
    t = w(9, "correu") - 0.05                                                # running
    put(ter, t, 100, G, expr="joy", flip=1)
    ter.walk(t, B1[9], 900, kind="run")
    f.effect(t, "speed", B1[9] - t, x=540, y=G - 300, s=1.0)
    sh(t, B1[9], "avenida", (200, G - 420, 1.05), (850, G - 420, 1.05), cast=["beto18_terno"])
    steps(t, B1[9], 0.1, 0.5)
    sfx((t, "whoosh", 0.6))

    # ===================================================================== 8. the giant queue (L10)
    t = B0[10]
    put(ter, t, -150, G + 180, expr="joy", flip=1)
    ter.walk(t, w(10, "descobriu") - 0.1, 330, kind="run")
    sh(t, w(10, "descobriu") - 0.05, "largo", (420, 1000, 0.9), (460, 1000, 0.94), cast=["beto18_terno"], props=BLD)
    steps(t, w(10, "descobriu") - 0.2, 0.1, 0.4)
    t = w(10, "descobriu") - 0.05                                            # three rows of people
    rows = [("a1", "a2", "a3", "a4", "a5", "a6"), ("a7", "a8", "homem", "senhora", "empresario", "professor"),
            ("mae_beto", "reporter")]
    q = []
    for r_, row in enumerate(rows):
        for k, n in enumerate(row):
            x = 760 - k * 190 if r_ != 1 else -200 + k * 190
            put(A[n], t, x, G - 90 + r_ * 150, s=0.86 + r_ * 0.08, flip=(-1 if r_ != 1 else 1), expr="neutral",
                lookx=(-0.4 if r_ != 1 else 0.4))
            q.append(n)
    put(ter, t, 1180, G + 300, s=1.08, flip=-1, expr="shock", **ARMS_UP)
    sh(t, w(10, "gigantesca") + 0.3, "largo", (560, 1000, 0.82), (560, 960, 0.76), cast=q + ["beto18_terno"],
       props=BLD)
    ui(pow_(w(10, "fila") - 0.05, B1[10], "FILA GIGANTESCA!"))
    sfx((t + 0.05, "boing", 0.6), (w(10, "fila"), "laugh_crowd", 0.3))
    t = w(10, "gigantesca") + 0.3
    put(ter, t, 540, G, expr="worried")
    sh(t, B1[10], "largo", cl(540, "beto18_terno", 2.5), push(cl(540, "beto18_terno", 2.5), 1.12),
       cast=["beto18_terno"])
    sfx((t, "tick", 0.4))

    # ===================================================================== 9. hours of waiting (L11)
    t = B0[11]
    for k, n in enumerate(("a1", "a2", "a3")):
        put(A[n], t, 200 + k * 190, G + 20, flip=-1, expr="neutral")
    put(ter, t, 820, G + 30, flip=-1, expr="worried", lookx=-0.6)
    for k in range(8):
        ter.at(t + k * 0.2, 0.1, jump=(10 if k % 2 else 0))
    sh(t, w(11, "vendo") - 0.05, "largo", (520, G - 380, 1.1), (520, G - 380, 1.15), cast=["a1", "a2", "a3",
                                                                                           "beto18_terno"])
    ui(PA.relogio(t + 0.05, w(11, "vendo") - 0.05, "HORAS DEPOIS..."))
    sfx((t, "tick", 0.5), (t + 0.5, "tick", 0.5), (t + 1.0, "tick", 0.5))
    t = w(11, "vendo") - 0.05                                                # in... out red...
    opn(t)
    enter(A["a1"], t, w(11, "e") - 0.05, DX - 300)
    leave(A["a8"], t + 0.5, DX + 260, w(11, "completamente") - 0.05)
    guard(t)
    sh(t, w(11, "completamente") - 0.05, "largo", DOORW, push(DOORW, 1.05), cast=["a1", "a8", "seg"], props=BLD)
    t = w(11, "completamente") - 0.05                                        # satisfied faces pass Beto
    shut(t)
    put(A["a8"], t, 380, G, expr="joy", red=1.0, flip=1, **THUMB)
    put(ter, t, 760, G + 20, flip=-1, expr="worried", lookx=-1.0)
    A["a8"].talk(t, B1[11] - 0.2)
    sh(t, B1[11], "largo", (560, G - 420, 1.3), (560, G - 420, 1.38), cast=["a8", "beto18_terno"])
    ui(pow_(t + 0.05, B1[11], "SATISFEITO!"))
    sfx((t + 0.05, "sparkle", 0.5))

    # ===================================================================== 10. his turn... door shut (L12)
    t = B0[12]
    guard(t)
    put(ter, t, DX - 40, G + 40, flip=1, expr="joy", lookx=1.0)
    joyjump(ter, t + 0.2, w(12, "o") - 0.1, h=40)
    sh(t, w(12, "o") - 0.05, "largo", DOORW, push(DOORW, 1.05), cast=["beto18_terno", "seg"], props=BLD)
    ui(tag(t + 0.05, w(12, "o") - 0.05, "FINALMENTE!"))
    sfx((t + 0.1, "ding", 0.6))
    t = w(12, "o") - 0.05                                                    # the bouncer looks at Beto
    guard(t, x=540, y=G)
    seg.at(t + 0.3, 0.3, lookx=-0.6, looky=0.3)
    sh(t, w(12, "beto") - 0.05, "largo", cl(540, "seg", 2.0), push(cl(540, "seg", 2.0), 1.15), cast=["seg"])
    sfx((t + 0.3, "tick", 0.6))
    t = w(12, "beto") - 0.05                                                 # Beto: big hopeful smile
    put(ter, t, 540, G, expr="joy")
    sh(t, w(12, "fechou") - 0.1, "largo", cl(540, "beto18_terno", 2.2), push(cl(540, "beto18_terno", 2.2), 1.06),
       cast=["beto18_terno"])
    t = w(12, "fechou") - 0.1                                                # SLAM
    pd.at(t, 0, open=1.0)
    shut(t + 0.05, 0.12, 1.0)
    put(seg, t, DX + 260, G - 40, flip=-1, expr="neutral", armL=100, elbL=-20)
    put(ter, t, DX - 40, G + 40, flip=1, expr="shock")
    f.shake(t + 0.15, 0.5, 26)
    sh(t, B1[12], "largo", DOORW, push(DOORW, 1.08), cast=["beto18_terno", "seg"], props=BLD)
    ui(pow_(t + 0.15, B1[12], "BLAM!"))
    sfx((t + 0.15, "thud", 0.8), (t + 0.2, "boom", 0.5))

    # ===================================================================== 11. Beto's outrage (L13-L14)
    t = B0[13]
    put(ter, t, 540, G, expr="angry")
    ter.at(t + 0.1, 0.15, "back", jump=40)
    ter.at(t + 0.3, 0.15, jump=0)
    sh(t, w(13, "tentou") - 0.05, "largo", cl(540, "beto18_terno", 2.4), push(cl(540, "beto18_terno", 2.4), 1.25),
       cast=["beto18_terno"], e="out")
    ui(pow_(t + 0.05, w(13, "tentou") - 0.05, "INDIGNADO!"))
    sfx((t + 0.05, "boom", 0.5))
    t = w(13, "tentou") - 0.05                                               # explaining; the bouncer: nothing
    put(ter, t, 330, G + 20, flip=1, expr="angry", armL=140, elbL=30, armR=120, elbR=-40)
    for k in range(10):
        ter.at(t + k * 0.22, 0.14, armL=(150 if k % 2 else 110), armR=(140 if k % 2 else 90))
    ter.talk(t, B1[13] - 0.2)
    guard(t, x=760, y=G)
    sh(t, B1[13], "largo", two(545), push(two(545), 1.06), cast=["beto18_terno", "seg"], props=BLD)
    ui(tag(t + 0.05, B1[13], "\"EU ESPERO HÁ ANOS!\""))
    t = B0[14]                                                               # no use
    guard(t, x=540, y=G)
    nope(seg, t + 0.1, B1[14] - 0.1)
    sh(t, B1[14], "largo", cl(540, "seg", 2.0), push(cl(540, "seg", 2.0), 1.1), cast=["seg"])
    ui(PA.carimbo(t + 0.1, B1[14], "NÃO!"))
    sfx((t + 0.1, "ui_error", 0.7), (t + 0.5, "sad", 0.5))

    # ===================================================================== 12. the second try (L15-L17)
    t = B0[15]                                                               # next day, back again
    put(ter, t, -150, G + 60, flip=1, expr="angry", **FISTS)
    ter.walk(t, B1[15], 420)
    guard(t)
    sh(t, B1[15], "largo", (330, 1000, 0.92), (380, 1000, 0.96), cast=["beto18_terno", "seg"], props=BLD)
    ui(tag(t + 0.05, B1[15], "NO DIA SEGUINTE..."))
    steps(t, B1[15], 0.25, 0.4)
    t = B0[16]                                                               # earlier: at dawn, first in line
    put(ter, t, DX - 60, G + 40, flip=1, expr="smug", **FISTS)
    guard(t)
    sh(t, w(16, 6) - 0.05, "largo_tarde", DOORW, push(DOORW, 1.05),
       cast=["beto18_terno", "seg"], props=BLD)
    ui(tag(t + 0.05, w(16, 6) - 0.05, "5 DA MANHÃ"))
    sfx((t, "bird", 0.5))
    t = w(16, 6) - 0.05                                                      # convince: pleading
    put(ter, t, 330, G + 20, flip=1, expr="worried", **PLEAD)
    for k in range(6):
        ter.at(t + k * 0.25, 0.15, jump=(14 if k % 2 == 0 else 0))
    ter.talk(t, w(16, "até") - 0.2)
    guard(t, x=760, y=G)
    nope(seg, t + 0.5, w(16, "até") - 0.1)
    sh(t, w(16, "até") - 0.05, "largo_tarde", two(545), push(two(545), 1.06), cast=["beto18_terno", "seg"],
       props=BLD)
    ui(tag(t + 0.05, w(16, "até") - 0.05, "\"POR FAVOOOR!\""))
    t = w(16, "até") - 0.05                                                  # even money
    put(ter, t, 360, G + 20, flip=1, expr="smug", hold=ES.dinheiro, armR=110, elbR=-20)
    guard(t, x=760, y=G)
    seg.at(t + 0.6, 0.2, **POINT)
    f.effect(t + 0.1, "coins", B1[16] - t, x=420, y=G - 500, s=0.9)
    sh(t, B1[16], "largo_tarde", two(560, z=1.3), push(two(560, z=1.3), 1.06), cast=["beto18_terno", "seg"],
       props=BLD)
    ui(pow_(t + 0.1, B1[16], "DINHEIRO?!"))
    sfx((t + 0.1, "coin", 0.7), (t + 0.3, "coin", 0.6), (t + 0.8, "ui_error", 0.5))
    t = B0[17]                                                               # a wall of bouncers
    guard(t, x=DX - 140, y=G - 30)
    guard(t, x=DX + 160, y=G - 30, a=seg2)
    put(ter, t, DX, G + 220, flip=1, expr="angry", **ARMS_UP)
    ter.at(t + 0.5, 0.2, "out", y=G + 300, expr="dizzy", jump=60)
    ter.at(t + 0.7, 0.3, jump=0)
    sh(t, B1[17], "largo_tarde", (DX, G - 330, 1.0), (DX, G - 330, 1.06), cast=["seg", "seg2", "beto18_terno"],
       props=BLD)
    ui(PA.carimbo(t + 0.5, B1[17], "BLOQUEADO!"))
    sfx((t + 0.5, "punch", 0.5), (t + 0.55, "boing", 0.6))

    # ===================================================================== 13. losing hope (L18)
    t = B0[18]
    curb.at(t, 0, x=540, y=G + 120, s=1.0, kx=540)
    put(ter, t, 540, G + 300, expr="sad", looky=0.5, armL=30, elbL=-60, armR=30, elbR=-60)
    f.effect(t, "rain", B1[18] - t, x=540, y=G - 700, s=0.8)
    sh(t, w(18, "beto") - 0.05, "largo", (540, G - 120, 1.2), (540, G - 120, 1.25), cast=["beto18_terno"],
       props=["calcada"])
    sfx((t, "sad", 0.6))
    t = w(18, "beto") - 0.05                                                 # others walk right in
    put(ter, t, 300, G + 300, expr="teary", looky=0.3, lookx=0.5)
    curb.at(t, 0, kx=300)
    opn(t + 0.2)
    enter(A["a3"], t, B1[18] - 0.05, DX + 380)
    sh(t, B1[18], "largo", (520, 900, 0.9), (520, 900, 0.95), cast=["beto18_terno", "a3"],
       props=BLD + ["calcada"])
    ui(rule(t + 0.05, B1[18], "BETO NUNCA CONSEGUE ENTRAR"))
    shut(B1[18] - 0.25)

    # ===================================================================== 14. the stranger (L19-L20)
    t = B0[19]
    put(ter, t, 540, G + 300, expr="sad", looky=0.4)
    curb.at(t, 0, kx=540)
    sh(t, w(19, "viu") - 0.05, "largo", (540, G - 150, 1.6), (540, G - 160, 1.7), cast=["beto18_terno"],
       props=["calcada"])
    t = w(19, "viu") - 0.05
    put(ter, t, 200, G + 300, expr="shock", lookx=1.0)
    curb.at(t, 0, kx=200)
    put(des, t, -250, G + 20, flip=1, expr="smug")
    des.walk(t, B1[19], 620)
    guard(t)
    sh(t, B1[19], "largo", (470, 950, 0.9), (520, 950, 0.94), cast=["beto18_terno", "desconhecido", "seg"],
       props=BLD + ["calcada"])
    ui(name(t + 0.3, B1[19], "UM DESCONHECIDO"))
    steps(t, B1[19], 0.3, 0.3)
    sfx((t, "tick", 0.4))
    t = B0[20]                                                               # straight in. The bouncer nods
    guard(t)
    seg.at(t + 0.1, 0.2, nod=0.5)
    seg.at(t + 0.35, 0.2, nod=0.0)
    opn(t + 0.2)
    enter(des, t, B1[20] - 0.3, 620)
    put(ter, t, 200, G + 300, expr="shock", lookx=1.0, **ARMS_UP)
    sh(t, B1[20], "largo", (470, 950, 0.9), (500, 950, 0.95), cast=["beto18_terno", "desconhecido", "seg"],
       props=BLD + ["calcada"])
    f.effect(t + 0.6, "quest", B1[20] - t, x=200, y=G - 200, s=1.0)
    ui(pow_(t + 0.3, B1[20], "TRANQUILAMENTE?!"))
    shut(B1[20] - 0.3)

    # ===================================================================== 15. the end: the mystery stays (L21-L25)
    t = B0[21]                                                               # minutes later
    guard(t)
    put(ter, t, 200, G + 300, expr="worried", lookx=1.0)
    sh(t, w(21, "saiu") - 0.05, "largo", (480, 950, 0.9), (480, 950, 0.94), cast=["beto18_terno", "seg"],
       props=BLD + ["calcada"])
    ui(PA.relogio(t + 0.05, w(21, "saiu") - 0.05, "MINUTOS DEPOIS...", spin=3.0))
    sfx((t, "tick", 0.5), (t + 0.5, "tick", 0.5))
    t = w(21, "saiu") - 0.05                                                 # out he comes
    opn(t)
    leave(des, t + 0.05, DX + 40, w(21, "vermelho") - 0.05, jump=True)
    sh(t, w(21, "vermelho") - 0.05, "largo", DOORW, push(DOORW, 1.06), cast=["desconhecido", "seg"], props=BLD)
    t = w(21, "vermelho") - 0.05                                             # completely red, grinning
    put(des, t, 540, G, expr="joy", red=1.0)
    f.effect(t, "sparkle", B1[21] - t, x=540, y=G - 520, s=1.0)
    sh(t, B1[21], "largo", cl(540, "desconhecido", 1.7), push(cl(540, "desconhecido", 2.3), 1.0),
       cast=["desconhecido"])
    ui(pow_(t + 0.05, B1[21], "VERMELHO!"))
    sfx((t, "boing", 0.6))
    t = B0[22]                                                               # "Nossa... foi perfeito!"
    put(des, t, 540, G, expr="joy", red=1.0, **THUMB)
    des.talk(w(22, "nossa"), w(22, "nossa") + 0.5)
    des.talk(w(22, "foi"), B1[22] - 0.1)
    sh(t, B1[22], "largo", cl(540, "desconhecido", 2.0), push(cl(540, "desconhecido", 2.0), 1.06),
       cast=["desconhecido"])
    ui(tag(t + 0.05, B1[22], "\"NOSSA... FOI PERFEITO!\""))
    t = B0[23]                                                               # "see you tomorrow!" walking off
    put(des, t, 600, G, expr="joy", red=1.0, flip=1, armR=165, elbR=10)
    des.walk(t + 0.3, B1[23], 1100)
    des.talk(w(23), B1[23] - 0.1)
    put(ter, t, 180, G + 300, expr="shock", lookx=1.0)
    curb.at(t, 0, kx=180)
    sh(t, B1[23], "largo", (470, 950, 0.9), (500, 950, 0.94), cast=["desconhecido", "beto18_terno"],
       props=BLD + ["calcada"])
    ui(tag(t + 0.05, B1[23], "\"AMANHÃ EU VOLTO!\""))
    t = B0[24]                                                               # zoom on Beto's outrage
    put(ter, t, 540, G, expr="angry")
    ter.at(t + 0.6, 0.2, "back", jump=30)
    ter.at(t + 0.8, 0.2, jump=0)
    sh(t, w(24, "completamente") - 0.05, "largo", cl(540, "beto18_terno", 1.6), cl(540, "beto18_terno", 3.0),
       cast=["beto18_terno"], e="out")
    sfx((t, "whoosh", 0.6))
    t = w(24, "completamente") - 0.05
    put(ter, t, 540, G, expr="angry", shake=1.0)
    f.shake(t, B1[24] - t, 14)
    sh(t, B1[24], "largo", cl(540, "beto18_terno", 3.2), push(cl(540, "beto18_terno", 3.2), 1.08),
       cast=["beto18_terno"])
    ui(pow_(t + 0.05, B1[24], "INDIGNADO!"))
    sfx((t + 0.05, "boom", 0.6))
    t = B0[25]                                                               # only Beto never got in
    curb.at(t, 0, x=-3000)
    put(ter, t, 300, G + 40, flip=1, expr="sad", looky=-0.6, lookx=0.6)
    guard(t)
    pd.at(t, 0, glow=0.6)
    pd.at(t, B1[25] - t, "lin", glow=1.0)
    m = w(25, "conseguiu") - 0.05
    sh(t, w(25, "pessoa") - 0.05, "largo", (480, 1000, 0.92), (480, 980, 0.97), cast=["beto18_terno", "seg"],
       props=BLD)
    ui(rule(t + 0.05, BLACK, "SÓ O BETO NUNCA DESCOBRIU O SEGREDO"))
    t = w(25, "pessoa") - 0.05                                               # the town laughs, red & happy
    for n, x, fl in (("a4", 150, 1), ("a6", 380, 1), ("senhora", 700, -1), ("a8", 930, -1)):
        put(A[n], t, x, G + 20, flip=fl, expr="joy", red=1.0, **THUMB)
    sh(t, m, "largo", (540, G - 380, 1.0), (540, G - 380, 1.05), cast=["a4", "a6", "senhora", "a8"])
    sfx((t, "laugh_crowd", 0.5))
    t = m                                                                    # Beto alone; crane up to the '???'
    put(ter, t, 540, G + 60, expr="teary", looky=-0.8)
    sh(t, w(25, "acontecia") - 0.05, "largo", cl(540, "beto18_terno", 1.8, G + 60),
       push(cl(540, "beto18_terno", 1.8, G + 60), 1.08), cast=["beto18_terno"])
    t = w(25, "acontecia") - 0.05
    sh(t, BLACK, "largo", DOORW, (DX, -230, 1.3), cast=["beto18_terno", "seg"], props=BLD, e="ease")
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       tag(BLACK + 0.05, END + 1, "O QUE TEM LÁ DENTRO?"))
    sfx((t, "rise", 0.5), (BLACK - 0.2, "boom", 0.6))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[6], "soft"), (B0[8], "light"), (B0[18], "soft"), (B0[19], "dark"), (B0[24], "light"),
            (B0[25], "dark")]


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
