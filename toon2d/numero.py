"""'Nessa cidade, todo mundo tinha um número em cima da cabeça': how many people truly love you. Beto has one (his
mom); Alfredo has a thousand... painted on cardboard. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice numero && python -m toon2d.beto_voice numero      word timings
python -m toon2d.numero --check                                          check_*.jpg
python -m toon2d.numero                                                  out.mp4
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
from . import numero_art as NU
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "numero")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 5.0                                                  # stay under 2:02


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




GREEN, GOLD, RED, PINK = 0x51CF66, 0xF2C230, 0xE03131, 0xF06595


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "mae_beto", "prefeito", "professora", "diretora", "e1", "e2", "e3", "e4", "e5",
              "e6", "e7", "e8", "lucas", "senhora"]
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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props) + ALLP, e=e)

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

    def gone(n, t):
        A[n].at(t, 0, x=-3000)
        if n in BG:
            BG[n].at(t, 0, x=-3000)

    def clear(t):
        for n in PEOPLE:
            gone(n, t)
        card.at(t, 0, x=-3000)
        mud.at(t, 0, x=-3000)

    BAL = {k_: f.prop(k_, PI.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bamigos", "ENTÃO...|SOMOS AMIGOS?"), ("bpapel", "SÓ SE PARAR DE|USAR PAPELÃO!")]}
    BG = {n: f.prop("bg_" + n, NU.badge, x=-3000, y=G - 700, s=0.6, txt="0", col=GREEN, a=1.0, z=950)
          for n in PEOPLE if n != "alfredo"}
    BG["alfredo"] = f.prop("bg_alfredo", NU.badge, x=-3000, y=G - 700, s=0.6, txt="0", col=RED, a=1.0, z=950)
    card = f.prop("card", NU.papelao, x=-3000, y=G - 900, s=0.55, rot=0.0, a=1.0, z=960)
    mud = f.prop("mud", NU.lama, x=-3000, y=G + 30, s=1.0, z=-400)
    ALLP = list(BAL) + ["bg_" + n for n in PEOPLE] + ["card", "mud"]

    def top(n, y=G):
        return y - 525 * H[n] - 140

    def num(n, t, x, txt, col=GREEN, pop=False, y=G):
        """Number over n's head from t on (pop: grows in with a sound)."""
        b = BG[n]
        b.at(t, 0, x=x, y=top(n, y), txt=txt, col=col, a=0.0 if pop else 1.0)
        if pop:
            b.at(t + 0.02, 0.3, "back", a=1.0)
            sfx((t, "ui_pop", 0.45))

    def fake(t, x, y=G, dur=0, rot=0.0):
        card.at(t, dur, x=x, y=top("alfredo", y) - 150, rot=rot)

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    RULES = []

    # ===================================================================== 1. hook: numbers pop over heads (L0)
    m = w(0, "número") - 0.1
    put("e5", 0.0, 540, expr="shock", jump=0.0, **ARMS_UP)
    A["e5"].at(0.1, 0.3, "back", jump=1.0)
    A["e5"].at(0.4, 0.3, jump=0.0)
    num("e5", 0.15, 540, "37", pop=True)
    sh(0.0, m, "praca", cl(540, "e5", 1.4), cl(540, "e5", 1.55), cast=["e5"])
    f.effect(0.15, "burst", 0.5, x=540, y=top("e5") , s=1.0)
    for k, (n, x, txt) in enumerate((("e1", 130, "12"), ("e3", 340, "8"), ("e5", 540, "37"), ("senhora", 750, "95"),
                                     ("e7", 950, "4"))):
        put(n, m, x, expr="happy", flip=1 if x < 540 else -1)
        num(n, m + 0.08 * k, x, txt, pop=True)
    sh(m, B1[0], "praca", two(540, z=0.88), cast=PEOPLE)
    RULES.append(rule(0.05, B1[0], "TODO MUNDO TEM UM NÚMERO NA CABEÇA"))

    # ===================================================================== 2. people who truly love you (L1)
    t = B0[1]
    m = w(1, "gostavam") - 0.1
    clear(t)
    put("e1", t, 400, expr="love", **ARMS_UP)
    put("e3", t, 680, expr="happy", flip=-1)
    num("e1", t, 400, "12")
    num("e3", t, 680, "8")
    sh(t, B1[1], "praca", two(540, z=1.2), cast=PEOPLE)
    A["e1"].at(m, 0.3, x=540, **dict(ARMS_UP, armL=70, armR=70))
    BG["e1"].at(m, 0.3, x=540)
    A["e3"].at(m + 0.3, 0.2, expr="love")
    f.effect(m + 0.3, "hearts", 1.2, x=600, y=G - 500, s=1.0)
    num("e3", m + 0.5, 680, "9", pop=True)
    sfx((m + 0.5, "ding", 0.5))
    RULES.append(rule(t, B1[1], "É QUANTOS TE AMAM DE VERDADE"))

    # ===================================================================== 3. the mayor: fifty thousand (L2)
    t = B0[2]
    clear(t)
    put("prefeito", t, 540, expr="proud", **ARMS_UP)
    num("prefeito", w(2, "cinquenta"), 540, "50000", GOLD, pop=True)
    f.effect(w(2, "cinquenta"), "confetti", 1.4, x=540, y=G - 900, s=1.2)
    sh(t, B1[2], "prefeitura", cl(540, "prefeito", 1.15), cl(540, "prefeito", 1.25), cast=["prefeito"])
    sfx((w(2, "cinquenta"), "laugh_crowd", 0.25))

    # ===================================================================== 4. the teacher: three hundred (L3)
    t = B0[3]
    clear(t)
    put("professora", t, 540, expr="smile", **POINT)
    num("professora", w(3, "trezentos"), 540, "300", pop=True)
    sh(t, B1[3], "classroom", cl(540, "professora", 1.4), cl(540, "professora", 1.5), cast=["professora"])

    # ===================================================================== 5. Beto: one, his mom (L4)
    t = B0[4]
    m = w(4, "a") - 0.15
    clear(t)
    put("beto", t, 540, expr="sad")
    num("beto", w(4, "só"), 540, "1", pop=True)
    sh(t, m, "bairro", cl(540, "beto", 1.6), cl(540, "beto", 1.7), cast=["beto"])
    put("beto", m, 450, expr="moved", armL=70, armR=70)
    num("beto", m, 450, "1")
    put("mae_beto", m, 650, expr="love", flip=-1, armL=70, armR=70)
    f.effect(m + 0.2, "hearts", B1[4] - m, x=550, y=G - 560, s=1.0)
    sh(m, B1[4], "sala_casa", two(550, z=1.25), cast=PEOPLE)
    ui(tag(m + 0.1, B1[4], "A MÃE DELE"))

    # ===================================================================== 6. nobody sits next to a low number (L5)
    t = B0[5]
    clear(t)
    put("beto", t, 540, expr="sad")
    num("beto", t, 540, "1")
    for n, x, d, txt in (("e2", 300, -1, "40"), ("e4", 780, 1, "55")):
        put(n, t, x, expr="angry", flip=1 if d < 0 else -1)
        num(n, t, x, txt)
        A[n].at(t + 1.0, 0.3, flip=-d)
        A[n].at(t + 1.2, 1.6, x=x + d * 420)
        BG[n].at(t + 1.2, 1.6, x=x + d * 420)
    sh(t, B1[5], "classroom", two(540, z=1.05), cast=PEOPLE)
    sfx((t + 1.2, "whoosh", 0.4))
    RULES.append(rule(t, B1[5], "NINGUÉM SENTA PERTO DE NÚMERO BAIXO"))

    # ===================================================================== 7. Alfredo: a thousand (L6)
    t = B0[6]
    m = w(6, "e") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    fake(t, 540)
    f.effect(t + 0.2, "shine", 1.0, x=540, y=top("alfredo") - 150, s=1.0)
    sh(t, m, "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    sfx((t + 0.2, "ding", 0.5))
    put("alfredo", m, 540, expr="proud", **ARMS_UP)
    fake(m, 540)
    for n, x, txt in (("e1", 150, "12"), ("e3", 330, "9"), ("e6", 760, "21"), ("e8", 950, "6")):
        put(n, m, x, expr="love", flip=1 if x < 540 else -1, **ARMS_UP)
        num(n, m, x, txt)
    f.effect(m + 0.2, "confetti", 1.5, x=540, y=G - 1000, s=1.2)
    sh(m, B1[6], "escola", two(540, z=0.88), cast=PEOPLE)
    sfx((m + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 8. ...laughing at Beto's number (L7)
    t = B0[7]
    m = w(7, "e") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="proud")
    fake(t, 540)
    for n, x in (("e1", 300), ("e3", 780)):
        put(n, t, x, expr="love", flip=1 if x < 540 else -1, **PLEAD)
        num(n, t, x, "12" if n == "e1" else "9")
    sh(t, m, "escola", two(540, z=1.05), cast=PEOPLE)
    clear(m)
    put("alfredo", m, 720, expr="joy", flip=-1, **POINT)
    fake(m, 720)
    put("beto", m, 320, expr="cry")
    num("beto", m, 320, "1")
    A["alfredo"].talk(m + 0.2, B1[7])
    sh(m, B1[7], "escola", two(520, z=1.15), cast=PEOPLE)
    sfx((m + 0.2, "laugh_crowd", 0.45))
    ui(tag(m + 0.2, B1[7], "SÓ UM? HAHAHA!"))

    # ===================================================================== 9. it never changed (L8)
    t = B0[8]
    m = w(8, "estranha") + 0.4
    clear(t)
    put("beto", t, 540, expr="worried", lookx=0.6)
    num("beto", t, 540, "1")
    f.effect(t + 0.3, "quest", m - t, x=650, y=G - 900, s=1.0)
    sh(t, m, "escola", cl(540, "beto", 1.6), cl(540, "beto", 1.7), cast=["beto"])
    sfx((t + 0.4, "ui_question", 0.5))
    gone("beto", m)
    put("alfredo", m, 540, expr="smug")
    fake(m, 540)
    sh(m, B1[8], "escola", (540, top("alfredo") + 60, 1.7), (540, top("alfredo") + 40, 1.85), cast=["alfredo"])
    ui(tag(m + 0.3, B1[8], "NUNCA MUDA..."))

    # ===================================================================== 10. trip, fall in the mud (L9)
    t = B0[9]
    tt = w(9, "tropeçou")
    tc = w(9, "caiu")
    clear(t)
    mud.at(t, 0, x=700)
    put("alfredo", t, 160, expr="smug", flip=1)
    A["alfredo"].at(t, tt - t, "lin", x=560)
    fake(t, 160)
    card.at(t, tt - t, "lin", x=560)
    A["alfredo"].at(tt, 0.2, expr="shock", lean=30, **ARMS_UP)
    card.at(tt, 0.2, x=600, rot=20)
    put("alfredo", tc, 680, **dict(LIE, expr="shock"))
    A["alfredo"].at(tc, 0.0, squash=1.2)
    A["alfredo"].at(tc + 0.05, 0.3, "back", squash=0.85)
    card.at(tc, 0, x=-3000)
    f.effect(tc, "dirt", 0.8, x=700, y=G, s=1.2)
    f.shake(tc, 0.35, 14)
    sh(t, B1[9], "escola", two(520, z=0.95), cast=PEOPLE, props=["mud"])
    sfx((tt, "whoosh", 0.5), (tc, "bodyfall", 0.7), (tc + 0.05, "punch", 0.4))

    # ===================================================================== 11. the number falls: cardboard (L10)
    t = B0[10]
    tp = w(10, "papelão")
    clear(t)
    mud.at(t, 0, x=600)
    put("alfredo", t, 780, **dict(LIE, expr="dizzy"))
    card.at(t, 0, x=820, y=G - 330, rot=0.0)
    card.at(t + 0.1, 0.6, "back", y=G - 40, rot=80)
    sfx((t + 0.6, "wood_knock", 0.6))
    sh(t, B1[10], "escola", (540, G - 320, 1.2), (540, G - 320, 1.28), cast=["alfredo"], props=["mud"])
    ui(pow_(tp, B1[10], "PAPELÃO!"))

    # ===================================================================== 12. the real number: zero (L11)
    t = B0[11]
    tz = w(11, "zero")
    clear(t)
    mud.at(t, 0, x=540, y=G + 120)
    put("alfredo", t, 540, y=G + 80, expr="shock", squash=0.9, **PLEAD)
    BG["alfredo"].at(t, 0, x=540, y=top("alfredo", G + 80), txt="?", col=RED, a=0.0)
    BG["alfredo"].at(t + 0.6, 0.3, a=1.0)
    BG["alfredo"].at(tz, 0, txt="0")
    BG["alfredo"].at(tz, 0.0, s=0.9)
    BG["alfredo"].at(tz + 0.02, 0.3, "back", s=0.6)
    f.shake(tz, 0.35, 12)
    sh(t, B1[11], "escola", cl(540, "alfredo", 1.25, y=G + 80), cl(540, "alfredo", 1.4, y=G + 80), cast=["alfredo"],
       props=["mud"])
    sfx((t + 0.6, "ui_question", 0.4), (tz, "boom", 0.6))
    ui(pow_(tz + 0.05, B1[11], "ZERO!"))
    RULES.append(rule(t, tz, "O NÚMERO NÃO MENTE"))

    # ===================================================================== 13. silence (L12)
    t = B0[12]
    clear(t)
    for k, (n, x, txt) in enumerate((("e1", 120, "12"), ("e3", 320, "9"), ("e6", 760, "21"), ("e8", 960, "6"))):
        put(n, t, x, expr="shock", flip=1 if x < 540 else -1)
        num(n, t, x, txt)
    mud.at(t, 0, x=540, y=G + 120)
    put("alfredo", t, 540, y=G + 80, expr="cry", squash=0.9)
    BG["alfredo"].at(t, 0, x=540, y=top("alfredo", G + 80), txt="0", col=RED, s=0.6, a=1.0)
    sh(t, B1[12], "escola", two(540, z=0.88), cast=PEOPLE, props=["mud"])
    ui(tag(t + 0.3, B1[12], "..."))

    # ===================================================================== 14. everyone turns their backs (L13)
    t = B0[13]
    tv = w(13, "virou") - 0.05
    clear(t)
    mud.at(t, 0, x=540, y=G + 120)
    put("alfredo", t, 540, y=G + 80, expr="cry", squash=0.9, shake=0.3)
    BG["alfredo"].at(t, 0, x=540, y=top("alfredo", G + 80), txt="0", col=RED, s=0.6, a=1.0)
    f.effect(t + 0.2, "rain", B1[13] - t, x=540, y=G - 700, s=0.8)
    for n, x, txt in (("e1", 120, "12"), ("e3", 320, "9"), ("e6", 760, "21"), ("e8", 960, "6")):
        d = 1 if x < 540 else -1
        put(n, t, x, expr="neutral", flip=d)
        num(n, t, x, txt)
        A[n].at(tv, 0.15, flip=-d, expr="angry")
        A[n].at(tv + 0.6, 1.4, x=x - d * 300)
        BG[n].at(tv + 0.6, 1.4, x=x - d * 300)
    sh(t, B1[13], "escola", two(540, z=0.88), cast=PEOPLE, props=["mud"])
    sfx((tv, "whoosh", 0.4), (t + 0.3, "deflate", 0.4))

    # ===================================================================== 15. except Beto (L14)
    t = B0[14]
    clear(t)
    put("beto", t, 540, expr="smile")
    num("beto", t, 540, "1")
    f.effect(t + 0.1, "rays", B1[14] - t, x=540, y=G - 500, s=1.0)
    sh(t, B1[14], "escola", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    sfx((t + 0.1, "rise", 0.4))

    # ===================================================================== 16. he helps him up (L15)
    t = B0[15]
    tl = w(15, "levantar") - 0.2
    clear(t)
    mud.at(t, 0, x=640, y=G + 120)
    put("beto", t, 340, expr="smile", armR=95, elbR=0)
    num("beto", t, 340, "1")
    put("alfredo", t, 660, y=G + 80, expr="teary", flip=-1, squash=0.9, armL=95, elbL=0)
    BG["alfredo"].at(t, 0, x=660, y=top("alfredo", G + 80), txt="0", col=RED, s=0.6, a=1.0)
    A["alfredo"].at(tl, 0.4, "back", y=G, squash=1.0, x=620)
    BG["alfredo"].at(tl, 0.4, "back", y=top("alfredo"), x=620)
    sh(t, B1[15], "escola", two(500, z=1.15), cast=PEOPLE, props=["mud"])
    sfx((tl, "rise", 0.4))

    # ===================================================================== 17. Alfredo's number: one (L16)
    t = B0[16]
    tu = w(16, "um")
    clear(t)
    put("alfredo", t, 540, expr="teary")
    BG["alfredo"].at(t, 0, x=540, y=top("alfredo"), txt="0", col=RED, s=0.6, a=1.0)
    BG["alfredo"].at(tu, 0, txt="1", col=GREEN, s=0.9)
    BG["alfredo"].at(tu + 0.02, 0.3, "back", s=0.6)
    A["alfredo"].at(tu, 0.2, expr="moved")
    f.effect(tu, "sparkle", B1[16] - tu, x=540, y=top("alfredo"), s=1.0)
    sh(t, B1[16], "escola", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    sfx((tu, "ding", 0.6))

    # ===================================================================== 18. Beto's number: 402 (L17)
    t = B0[17]
    tq = w(17, "quatrocentos")
    clear(t)
    put("beto", t, 540, expr="shock")
    num("beto", t, 540, "1")
    for k, v in enumerate(("27", "88", "153", "260", "349", "402")):
        BG["beto"].at(tq - 0.6 + 0.2 * k, 0, txt=v)
        sfx((tq - 0.6 + 0.2 * k, "ui_toggle", 0.3))
    A["beto"].at(tq + 0.5, 0.2, expr="joy", **ARMS_UP)
    BG["beto"].at(tq + 0.4, 0, s=0.9, col=GOLD)
    BG["beto"].at(tq + 0.42, 0.3, "back", s=0.7)
    f.effect(tq + 0.4, "confetti", B1[17] - tq, x=540, y=G - 1000, s=1.3)
    sh(t, B1[17], "escola", cl(540, "beto", 1.35), cl(540, "beto", 1.5), cast=["beto"])
    sfx((tq + 0.4, "laugh_crowd", 0.35), (tq + 0.4, "ding", 0.5))

    # ===================================================================== end: friends? (balloons)
    m = BLACK + 2.4
    clear(BLACK)
    put("beto", BLACK, 330, expr="joy")
    num("beto", BLACK, 330, "402", GOLD)
    BG["beto"].at(BLACK, 0, s=0.7)
    put("alfredo", BLACK, 750, expr="moved", flip=-1, **PLEAD)
    BG["alfredo"].at(BLACK, 0, x=750, y=top("alfredo"), txt="1", col=GREEN, s=0.6, a=1.0)
    A["alfredo"].talk(BLACK + 0.1, m - 0.3)
    sh(BLACK, m, "escola", two(540, z=1.05), cast=PEOPLE)
    bub("bamigos", BLACK + 0.1, m, 760, 560, side=-1)
    gone("alfredo", m)
    put("beto", m, 540, expr="smug", **POINT)
    BG["beto"].at(m, 0, x=540, y=top("beto"))
    A["beto"].talk(m + 0.2, END - 0.3)
    sh(m, END, "escola", cl(540, "beto", 1.5), cl(540, "beto", 1.65), cast=["beto"], e="out")
    bub("bpapel", m + 0.1, END, 540, 470)
    for r in RULES:
        ui(r)
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[4], "soft"), (B0[9], "dark"), (B0[14], "epic")]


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
