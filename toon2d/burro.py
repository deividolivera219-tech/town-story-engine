"""'Nessa cidade, quem fazia perguntas era considerado burro!': curious Beto gets laughed at and thrown out of class,
while Alfredo, who knows nothing, becomes a famous 'genius' just by sounding sure. Beto's challenge exposes a cheat
sheet... and the crowd chases Beto instead. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice burro && python -m toon2d.beto_voice burro      word timings
python -m toon2d.burro --check                                         check_*.jpg
python -m toon2d.burro                                                 out.mp4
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
from . import burro_art as BU
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "burro")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 11.0                                                  # stay under 2:02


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




RAISE = dict(armR=172, elbR=0)                                              # hand up: a question!
CHIN = dict(armR=125, elbR=150)                                              # hand on the chin, the 'genius' pose


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "professora", "prefeito", "filho", "filha", "lucas", "e1", "e2", "e3", "e5", "e7",
              "e8"]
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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props) + list(BAL) + ["dunce"],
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
           for k_, t_ in [("bclaro", "CLARO, CLARO!"), ("bobvio", "ÓBVIO!"), ("bpq", "POR QUÊ? COMO?|E SE...?"),
                          ("bcomo", "COMO ISSO|FUNCIONA?"), ("bceu", "POR QUE O CÉU|É AZUL?"), ("bfora", "PRA FORA!"),
                          ("blua", "COMO A LUA|FLUTUA?"), ("bcomplic", "ISSO É MUITO MAIS|COMPLICADO DO QUE|VOCÊ IMAGINA!"),
                          ("bfacil", "ESSA PERGUNTA É|TÃO FÁCIL QUE NEM|MERECE RESPOSTA!"),
                          ("bquant", "É O EFEITO|QUANTUM-AZULÍSTICO|PARALELEPIPEDAL!"),
                          ("bprendam", "ELE ESTÁ FAZENDO|PERGUNTAS! PRENDAM|ESSE BURRO!"), ("bhm", "HMMMM...")]}

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    dunce = f.prop("dunce", BU.burro, x=-3000, y=G - 900, s=0.8, a=0.0, z=980)

    def burro_on(t0, t1, x, sy=520):
        cx, cy, z = cam[0]
        dunce.at(t0, 0, x=cx + (x - 540) / z, y=cy + (sy - 960) / z, s=0.9 / z, a=0.0)
        dunce.at(t0, 0.25, "back", a=1.0)
        dunce.at(t1, 0, x=-3000, a=0.0)
        sfx((t0, "boing", 0.5))

    faixa = f.prop("faixa", BU.faixa, x=-3000, y=G + 10, s=1.0, z=-400)
    lousa = f.prop("lousa", BU.lousa, x=-3000, y=G - 520, s=0.75, a=0.0, z=-300)
    big = f.prop("big", BU.cola_big, x=-3000, y=G - 560, s=1.0, z=900)
    est = f.prop("est", QA.estatua_f(LOOKS["alfredo"], CHIN), x=-3000, y=G + 10, s=1.0, sad=0.0, z=-200)
    RULES = []

    def laugh(names, t0, t1):
        for n in names:
            A[n].at(t0, 0.15, expr="joy", lean=-6)
            k = 0
            while t0 + 0.2 + k * 0.3 < t1:
                A[n].at(t0 + 0.2 + k * 0.3, 0.15, squash=0.94 if k % 2 == 0 else 1.0)
                k += 1
        sfx((t0, "laugh_crowd", 0.45))

    # ===================================================================== 1. hook: a question in class, all laugh (L0)
    m1, m2 = w(0, "quem") - 0.1, w(0, "era") - 0.1
    put("beto", 0.0, 330, expr="happy", **RAISE)
    put("professora", 0.0, 800, expr="angry", flip=-1, **POINT)
    sh(0.0, m1, "classroom", two(560, z=1.0), push(two(560, z=1.0), 1.08), cast=PEOPLE)
    sfx((0.1, "pop", 0.5))
    A["beto"].at(0.9, 0.2, expr="shock")
    clear(m1)
    for n, x, fl in (("filho", 220, 1), ("filha", 540, 1), ("lucas", 860, -1)):
        put(n, m1, x, expr="joy", flip=fl, **POINT)
    laugh(["filho", "filha", "lucas"], m1, m2)
    sh(m1, m2, "classroom", two(540, z=0.95), cast=PEOPLE)
    ui(pow_(m1 + 0.1, m2, "HAHAHA!"))
    clear(m2)
    put("beto", m2, 540, expr="cry", **RAISE)
    A["beto"].at(m2 + 0.3, 0.3, **REST)
    sh(m2, B1[0], "classroom", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    burro_on(m2 + 0.05, B1[0], 540, 560)
    RULES.append(rule(0.05, B1[0], "QUEM FAZ PERGUNTAS É CONSIDERADO BURRO"))

    # ===================================================================== 2. everybody pretends to understand (L1)
    t = B0[1]
    m = w(1, "demonstrar") - 0.1
    clear(t)
    put("e2", t, 300, expr="smug", lookx=0.6, **CHIN)
    put("e3", t, 760, expr="smug", flip=-1, **CHIN)
    sh(t, m, "praca", two(540, z=1.05), cast=PEOPLE)
    bub("bclaro", t + 0.1, m, 360, 580)
    bub("bobvio", t + 0.6, m, 760, 640, side=-1)
    put("e3", m, 540, expr="worried", looky=-0.3, **CHIN)
    for j in range(4):
        A["e3"].at(m + 0.1 + j * 0.4, 0.2, tilt=6)
        A["e3"].at(m + 0.3 + j * 0.4, 0.2, tilt=-2)
    f.effect(m + 0.1, "quest", B1[1] - m, x=620, y=G - 900, s=0.9)
    sh(m, B1[1], "praca", cl(540, "e3", 1.7), cl(540, "e3", 1.9), cast=["e3"])
    ui(tag(m + 0.05, B1[1], "FINGINDO QUE ENTENDE"))
    RULES.append(rule(t, m, "NINGUÉM PODE ADMITIR QUE NÃO SABE ALGUMA COISA"))

    # ===================================================================== 3. curious Beto (L2)
    t = B0[2]
    clear(t)
    put("beto", t, 540, expr="happy", looky=-0.3, **RAISE)
    f.effect(t + 0.1, "quest", B1[2] - t, x=540, y=G - 900, s=1.2)
    sh(t, B1[2], "street", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    bub("bpq", t + 0.2, B1[2], 540, 500)
    sfx((t + 0.2, "ui_question", 0.5))

    # ===================================================================== 4. every question = laughter (L3)
    t = B0[3]
    m = w(3, "as") - 0.1
    put("beto", t, 330, expr="happy", lookx=0.6, **RAISE)
    put("e1", t, 760, expr="neutral", flip=-1)
    sh(t, m, "street", two(540, z=1.05), cast=PEOPLE)
    bub("bcomo", t + 0.1, m, 380, 580)
    clear(m)
    put("beto", m, 860, expr="cry")
    for n, x, fl in (("e1", 180, 1), ("e5", 420, 1), ("e2", 640, 1)):
        put(n, m, x, expr="joy", flip=fl, **POINT)
    laugh(["e1", "e5", "e2"], m, B1[3])
    sh(m, B1[3], "street", two(540, z=0.95), cast=PEOPLE)
    burro_on(m + 0.3, B1[3], 840, 600)

    # ===================================================================== 5. why is the sky blue? Out! (L4)
    t = B0[4]
    m1 = w(4, "acabou") - 0.1
    m2 = w(4, "expulso") - 0.1
    clear(t)
    put("beto", t, 330, expr="happy", **RAISE)
    put("professora", t, 800, expr="neutral", flip=-1)
    A["professora"].at(w(4, "azul"), 0.2, expr="angry")
    sh(t, m1, "classroom", two(560, z=1.0), cast=PEOPLE)
    bub("bceu", t + 0.1, m1, 400, 560)
    put("professora", m1, 540, expr="angry", lookx=-0.5, **POINT)
    gone("beto", m1)
    sh(m1, m2, "classroom", cl(540, "professora", 1.6), cl(540, "professora", 1.8), cast=["professora"])
    bub("bfora", m1 + 0.05, m2 + 0.3, 540, 500)
    f.shake(m1 + 0.1, 0.4, 8)
    sfx((m1 + 0.1, "ui_error", 0.6))
    clear(m2)
    put("beto", m2, 560, expr="cry")
    A["beto"].walk(m2 + 0.05, B1[4], 1150)
    for n, x in (("filho", 160), ("filha", 360)):
        put(n, m2, x, expr="joy", **POINT)
    laugh(["filho", "filha"], m2, B1[4])
    steps(m2 + 0.05, B1[4], 0.3, 0.3, "step_wood")
    sh(m2, B1[4], "classroom", two(560, z=0.95), cast=PEOPLE)
    ui(pow_(m2 + 0.1, B1[4], "EXPULSO!"))

    # ===================================================================== 6. Alfredo knows nothing... (L5)
    t = B0[5]
    m = w(5, "mas") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="dizzy")
    f.effect(t + 0.2, "quest", m - t, x=540, y=G - 900, s=1.0)
    sh(t, m, "praca", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    ui(tag(t + 0.05, m, "NÃO SABE NADA"))
    put("alfredo", m, 540, expr="smug", **CHIN)
    for n, x, fl in (("e1", 180, 1), ("e5", 340, 1), ("e7", 760, -1), ("e8", 920, -1)):
        put(n, m, x, expr="shock", flip=fl)
    sh(m, B1[5], "praca", two(550, z=0.92), cast=PEOPLE)
    f.effect(m + 0.2, "sparkle", 1.0, x=540, y=G - 800, s=1.0)
    sfx((m + 0.2, "sparkle", 0.4))

    # ===================================================================== 7. the trick: chin, sky... (L6)
    t = B0[6]
    m = w(6, "ele") - 0.1
    clear(t)
    put("e5", t, 330, expr="happy", lookx=0.6, **RAISE)
    put("alfredo", t, 760, expr="smug", flip=-1)
    sh(t, m, "praca", two(540, z=1.05), cast=PEOPLE)
    bub("blua", t + 0.1, m, 380, 560)
    clear(m)
    put("alfredo", m, 540, expr="neutral")
    A["alfredo"].at(w(6, "mão"), 0.3, **CHIN)
    A["alfredo"].at(w(6, "olhava"), 0.4, expr="smug", looky=-0.8, lookx=0.3)
    sh(m, B1[6], "praca", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    bub("bhm", w(6, "mão"), B1[6], 540, 520)

    # ===================================================================== 8. "much more complicated" (L7)
    t = B0[7]
    put("alfredo", t, 540, expr="smug", **CHIN)
    A["alfredo"].talk(t + 0.05, B1[7] - 0.2)
    sh(t, B1[7], "praca", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.75), cast=["alfredo"])
    bub("bcomplic", t + 0.05, B1[7], 540, 480)

    # ===================================================================== 9. "a genius!" (L8)
    t = B0[8]
    clear(t)
    put("alfredo", t, 540, expr="proud", **CHIN)
    for n, x, fl in (("e1", 150, 1), ("e5", 330, 1), ("e7", 750, -1), ("e8", 930, -1)):
        put(n, t, x, expr="love", flip=fl, **ARMS_UP)
    f.effect(t + 0.1, "sparkle", B1[8] - t, x=540, y=G - 800, s=1.2)
    sh(t, B1[8], "praca", two(540, z=0.92), cast=PEOPLE)
    ui(pow_(t + 0.1, B1[8], "GÊNIO!"))
    sfx((t + 0.1, "laugh_crowd", 0.3), (t + 0.1, "rise", 0.5))
    RULES.append(rule(t, B1[8], "QUEM RESPONDE COM CONFIANÇA É CONSIDERADO INTELIGENTE"))

    # ===================================================================== 10. prizes, money, a statue (L9)
    t = B0[9]
    m1 = w(9, "dinheiro") - 0.1
    m2 = w(9, "estátua") - 0.2
    clear(t)
    put("prefeito", t, 300, expr="happy", lookx=0.6, hold=BU.trofeu, **HOLD)
    put("alfredo", t, 760, expr="smug", flip=-1)
    A["prefeito"].at(w(9, "prêmios"), 0, hold=None)
    A["alfredo"].at(w(9, "prêmios"), 0, expr="proud", hold=BU.trofeu, **HOLD)
    sh(t, m1, "stage", two(540, z=1.05), cast=PEOPLE)
    sfx((w(9, "prêmios"), "ding", 0.6))
    put("alfredo", m1, 540, expr="proud", hold=FA.maleta, **HOLD)
    f.effect(m1 + 0.1, "coins", m2 - m1, x=540, y=G - 1000, s=1.1)
    sh(m1, m2, "stage", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.6), cast=["alfredo"])
    sfx((m1 + 0.1, "ui_confirm", 0.5))
    clear(m2)
    est.at(m2, 0, x=540)
    sh(m2, B1[9], "praca", (540, G - 620, 0.85), (540, G - 640, 0.92), props=["est"])
    f.effect(m2 + 0.1, "sparkle", 1.0, x=540, y=G - 900, s=1.2)
    ui(tag(m2 + 0.05, B1[9], "ESTÁTUA DO GÊNIO"))
    sfx((m2 + 0.1, "rise", 0.5))
    RULES.append(rule(t, m2, "PESSOAS QUE PARECEM SABER TUDO RECEBEM RESPEITO E RECONHECIMENTO"))

    # ===================================================================== 11. Beto: he's a fraud! (L10)
    t = B0[10]
    m = w(10, "provar") - 0.1
    put("beto", t, 330, expr="angry", lookx=0.6, **FISTS)
    A["beto"].at(t + 0.4, 0.2, shake=0.5)
    sh(t, m, "praca", two(560, z=0.9), cast=PEOPLE, props=["est"])
    sfx((t + 0.4, "zap", 0.4))
    est.at(m, 0, x=-3000)
    put("beto", m, 540, expr="angry", lookx=0.4, **POINT)
    sh(m, B1[10], "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(pow_(w(10, "fraude"), B1[10], "FRAUDE!"))
    sfx((w(10, "fraude"), "boom", 0.4))

    # ===================================================================== 12. the big challenge (L11)
    t = B0[11]
    m = w(11, "fez") - 0.1
    clear(t)
    faixa.at(t, 0, x=540)
    put("beto", t, 540, expr="proud", hold=PI.microfone, **HOLD)
    A["beto"].talk(t + 0.2, m - 0.2)
    sh(t, m, "stage", (540, G - 620, 0.85), (540, G - 620, 0.9), cast=["beto"], props=["faixa"])
    sfx((t + 0.1, "rise", 0.5))
    lousa.at(m, 0, x=540, a=0.0)
    lousa.at(m + 0.1, 0.3, "back", a=1.0)
    put("beto", m, 200, expr="smug", hold=PI.microfone, **HOLD)
    sh(m, B1[11], "stage", (540, G - 760, 0.9), (540, G - 760, 0.95), cast=["beto"], props=["faixa", "lousa"])
    sfx((m + 0.1, "ui_drop", 0.5))

    # ===================================================================== 13. silence (L12)
    t = B0[12]
    clear(t)
    faixa.at(t, 0, x=-3000)
    lousa.at(t, 0, x=-3000)
    for n, x, fl in (("e1", 150, 1), ("e2", 360, 1), ("e5", 560, 1), ("e7", 760, -1), ("prefeito", 960, -1)):
        put(n, t, x, expr="worried", flip=fl, **CHIN)
    sh(t, B1[12], "praca", two(540, z=0.9), cast=PEOPLE)
    ui(NA.suspense(t, B1[12], 120), tag(t + 0.05, B1[12], "SILÊNCIO..."))

    # ===================================================================== 14. Alfredo appears (L13)
    t = B0[13]
    m = w(13, "sorriu") - 0.1
    clear(t)
    put("alfredo", t, 1150, expr="smug", flip=-1)
    A["alfredo"].walk(t + 0.05, m, 600)
    steps(t + 0.05, m, 0.35, 0.3)
    sh(t, m, "stage", two(600, z=0.95), cast=PEOPLE)
    sfx((t + 0.1, "boing", 0.4))
    put("alfredo", m, 540, expr="smug")
    A["alfredo"].at(m + 0.2, 0.2, expr="proud")
    sh(m, B1[13], "stage", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    f.effect(m + 0.2, "sparkle", 0.8, x=620, y=G - 850, s=0.8)
    sfx((m + 0.2, "sparkle", 0.5))

    # ===================================================================== 15. "too easy" (L14)
    t = B0[14]
    put("alfredo", t, 540, expr="smug", **CHIN)
    A["alfredo"].talk(t + 0.05, B1[14] - 0.2)
    sh(t, B1[14], "stage", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.75), cast=["alfredo"])
    bub("bfacil", t + 0.05, B1[14], 540, 480)

    # ===================================================================== 16. made-up words, applause (L15)
    t = B0[15]
    m = t + 0.9
    put("alfredo", t, 540, expr="proud", **ARMS_UP)
    for j in range(3):
        A["alfredo"].at(t + 0.1 + j * 0.3, 0.15, armL=120, armR=160)
        A["alfredo"].at(t + 0.25 + j * 0.3, 0.15, armL=160, armR=120)
    sh(t, m, "stage", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.6), cast=["alfredo"])
    bub("bquant", t, m, 540, 480)
    clear(m)
    for n, x, fl in (("e1", 150, 1), ("e2", 360, 1), ("e5", 560, 1), ("e7", 760, -1), ("prefeito", 960, -1)):
        put(n, m, x, expr="joy", flip=fl, **ARMS_UP)
        for j in range(4):
            A[n].at(m + 0.05 + j * 0.25, 0.12, armL=130, armR=130)
            A[n].at(m + 0.17 + j * 0.25, 0.12, armL=160, armR=160)
    sh(m, B1[15], "praca", two(540, z=0.9), cast=PEOPLE)
    ui(pow_(m + 0.05, B1[15], "CLAP CLAP!"))
    sfx((m + 0.05, "laugh_crowd", 0.4))
    RULES.append(rule(m, B1[16], "NÃO EXISTE PUNIÇÃO PARA RESPOSTAS ERRADAS, DESDE QUE DITAS COM CONFIANÇA"))

    # ===================================================================== 17. trembling, hiding something (L16)
    t = B0[16]
    m1 = w(16, "tremendo") - 0.1
    m2 = w(16, "escondendo") - 0.1
    clear(t)
    put("beto", t, 540, expr="angry", lookx=0.6, looky=0.1)
    f.effect(t + 0.2, "quest", m1 - t, x=620, y=G - 900, s=0.9)
    sh(t, m1, "stage", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    put("alfredo", m1, 540, expr="worried", hold=BU.cola)
    A["alfredo"].at(m1 + 0.1, 0.2, shake=0.6)
    sh(m1, m2, "stage", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.7), cast=["alfredo"])
    sfx((m1 + 0.1, "ui_question", 0.4))
    put("alfredo", m2, 540, expr="worried", hold=BU.cola)
    A["alfredo"].at(m2 + 0.05, 0.2, shake=0.6)
    sh(m2, BLACK, "stage", (580, G - 300, 2.2), (580, G - 300, 2.5), cast=["alfredo"])
    ui(pow_(m2 + 0.2, BLACK, "?!"))
    sfx((m2 + 0.2, "zap", 0.5))

    # ===================================================================== end: the cheat sheet, the chase, a trophy
    m1 = BLACK + 2.6
    m2 = m1 + 2.0
    m3 = m2 + 3.0
    m4 = m3 + 2.4
    clear(BLACK)
    big.at(BLACK, 0, x=570, s=0.9)
    big.at(BLACK + 0.2, 2.2, s=0.96)
    sh(BLACK, m1, "stage", (540, G - 560, 1.0), (540, G - 560, 1.04), props=["big"])
    sfx((BLACK + 0.1, "boom", 0.5))
    big.at(m1, 0, x=-3000)
    put("beto", m1, 330, expr="angry", lookx=0.6, **POINT)
    put("alfredo", m1, 760, expr="shock", flip=-1, hold=BU.cola, **HOLD)
    A["beto"].at(m1 + 0.6, 0.2, armR=80, elbR=0, lean=12)
    A["alfredo"].at(m1 + 0.75, 0.15, hold=BU.cola, armR=170, elbR=0)
    f.effect(m1 + 0.7, "speed", 0.5, x=620, y=G - 600, s=0.8)
    sh(m1, m2, "stage", two(540, z=1.05), cast=PEOPLE)
    sfx((m1 + 0.7, "rip", 0.5))
    put("alfredo", m2, 640, expr="angry", flip=-1, hold=BU.cola, **dict(POINT, armL=170, elbL=0))
    put("beto", m2, 260, expr="shock")
    A["alfredo"].talk(m2 + 0.05, m3 - 0.2)
    sh(m2, m3, "stage", two(480, z=1.0), cast=PEOPLE)
    bub("bprendam", m2 + 0.05, m3, 640, 520, side=-1)
    f.shake(m2 + 0.1, 0.6, 8)
    clear(m3)
    put("beto", m3, 700, expr="cry", lean=15)
    A["beto"].walk(m3 + 0.05, m4, 1300)
    for k, (n, x0) in enumerate((("e1", 300), ("e2", 140), ("e5", -20), ("e7", -180), ("prefeito", -340))):
        put(n, m3, x0, expr="angry", lookx=0.6, **FISTS)
        A[n].walk(m3 + 0.05, m4, x0 + 640)
    steps(m3 + 0.05, m4, 0.1, 0.5)
    sh(m3, m4, "praca", two(560, z=0.9), push(two(700, z=0.9), 1.02), cast=PEOPLE)
    ui(pow_(m3 + 0.2, m4, "PEGA!"))
    clear(m4)
    put("alfredo", m4, 540, expr="proud", hold=BU.trofeu, **HOLD)
    f.effect(m4 + 0.1, "sparkle", END - m4, x=540, y=G - 850, s=1.1)
    sh(m4, END, "stage", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.7), cast=["alfredo"], e="out")
    ui(tag(m4 + 0.05, END, "MAIS UM TROFÉU"))
    sfx((m4 + 0.1, "ding", 0.6), (m4 + 0.3, "laugh_crowd", 0.3))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: 2-3 words, the spoken one lit
    f.fx2 = True
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    groups, cur = [], []
    for wd, t0 in words:
        if cur and (len(cur) == 3 or t0 - cur[-1][1] > 0.7):
            groups.append(cur)
            cur = []
        cur.append((wd, t0))
        if wd[-1] in ".,!?:…":
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    for j, g in enumerate(groups):
        t1 = min(groups[j + 1][0][1] if j + 1 < len(groups) else g[-1][1] + 0.8, g[-1][1] + 0.9, BLACK)
        f.captions.append([g[0][1], t1, "", "words", g])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[3], "soft"), (B0[5], "epic"), (B0[10], "epic"), (B0[12], "dark"), (B0[15], "epic")]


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
