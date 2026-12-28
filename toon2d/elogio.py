"""'Beto descobriu o segredo de Alfredo para ficar rico recebendo elogios!' (part 1): every compliment pays R$ 1.
Nobody compliments Beto, while Alfredo gets rich. Beto follows him to a mysterious shop and finds a machine that
makes the whole town compliment Alfredo... and Alfredo catches him. To be continued.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice elogio && python -m toon2d.beto_voice elogio      word timings
python -m toon2d.elogio --check                                          check_*.jpg
python -m toon2d.elogio                                                  out.mp4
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
from . import elogio_art as EA
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "elogio")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 1.4                                                  # stay under 2:02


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
LOOKS = FA.looks(AL.looks(PA.looks(dict(ES.LOOKS))))
HOLD = dict(armR=40, elbR=95)
LIE = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80, expr="dizzy")


CROUCH = dict(squash=0.82, lean=12, armL=50, elbL=60, armR=50, elbR=60)
PRESS = dict(armR=70, elbR=-10)


def saldo(t0, t1, label, fill_=0.02, maxed=False):
    return RA.medidor(t0, t1, "SALDO", label, fill_, maxed)


def escuro(t0, t1, a=255, fade=0.3):
    def fn(c, t):
        k = min(1.0, (t - t0) / fade) if fade > 0 else 1.0
        c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(Color=skia.Color(0, 0, 0, int(a * k))))
    return (t0, t1, fn)


def continua(t0, t1):
    def fn(c, t):
        k = V._pop(t, t0, 0.35)
        c.save()
        c.translate(540, 900)
        c.scale(k, k)
        text(c, "CONTINUA NA", 0, -40, 92, 0xFFFFFF, name="Montserrat-900.ttf")
        text(c, "PARTE 2...", 0, 80, 120, 0xFFD43B, name="Montserrat-900.ttf")
        c.restore()
    return (t0, t1, fn)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "e1", "e2", "e3", "e5", "senhora", "garota", "desconhecido"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}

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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props) + list(BAL) + COINS,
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

    CK = ["c%d" % k for k in range(4)]
    COINS = CK
    for k in CK:
        f.prop(k, EA.mais1, x=-3000, y=G - 900, s=1.0, a=0.0, z=980)
    nc = [0]

    def coin(t, x, y, s=1.0):
        """A '+R$ 1' pops above someone and floats up."""
        p = f.props[CK[nc[0] % len(CK)]]
        nc[0] += 1
        p.at(t, 0, x=x, y=y + 60, s=s * 1.3, a=0.0)
        p.at(t, 0.15, a=1.0)
        p.at(t + 0.15, 0.7, "out", y=y - 80)
        p.at(t + 0.85, 0.2, a=0.0)
        p.at(t + 1.05, 0, x=-3000)
        sfx((t, "ding", 0.35))

    maq = f.prop("maq", EA.maquina, x=-3000, y=G + 10, s=1.0, on=1.0, ph=0.0, press=0.0, z=-150)
    maq.at(0, 0, ph=0.0)
    maq.at(END, END, "lin", ph=END)
    loja = f.prop("loja", EA.loja, x=-3000, y=G + 10, s=1.0, z=-300)
    jan = f.prop("jan", EA.janela_f(LOOKS), x=-3000, y=G - 760, s=1.0, peek=0.0, expr=0.0, z=-400)
    lix = f.prop("lix", KA.lixeira, x=-3000, y=G + 20, s=0.9, tip=0.0, z=-50)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("broupa", "QUE ROUPA LINDA!"), ("bcab", "QUE CABELO!"), ("bsor", "QUE SORRISO!"),
                          ("belog", "ME ELOGIA?"), ("bnem", "NEM PENSAR!"), ("belog2", "ME ELOGIA?"),
                          ("bsai", "SAI DAQUI!"), ("best", "QUE ESTILO!"), ("bint", "QUE INTELIGENTE!"),
                          ("blindo", "QUE LINDO!"), ("bdemais", "VOCÊ É DEMAIS!"), ("bgenio", "QUE GÊNIO!"),
                          ("blindo2", "ALFREDO É LINDO!"), ("bv1", "VOCÊ NÃO DEVERIA TER"),
                          ("bv2", "DESCOBERTO ISSO...")]}

    def bub(key, t0, t1, x, y, side=1, s=0.8):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    RULES = []

    # ===================================================================== 1. the rule: a compliment pays R$ 1 (L0)
    m = w(0, "ganhava") - 0.05
    put("e2", 0.0, 300, expr="happy", lookx=0.6, **POINT)
    put("e5", 0.0, 760, expr="shock", flip=-1)
    A["e2"].talk(0.1, 1.2)
    A["e5"].at(1.3, 0.2, expr="joy")
    sh(0.0, m, "praca", two(540, z=1.0), push(two(540, z=1.0), 1.06), cast=PEOPLE)
    bub("broupa", 0.1, m, 360, G - 840, side=1, s=0.75)
    coin(1.2, 760, G - 760, 1.0)
    f.effect(1.2, "coins", 1.0, x=760, y=G - 900, s=0.8)
    put("e5", m, 540, expr="joy", hold=FA.moedas, **HOLD)
    sh(m, B1[0], "praca", cl(540, "e5", 1.6), cl(540, "e5", 1.8), cast=["e5"])
    coin(m + 0.2, 560, G - 900, 1.2)
    ui(pow_(w(0, "1"), B1[0], "+R$ 1!"))
    RULES.append(rule(0.05, B1[0], "TODA VEZ QUE ALGUÉM RECEBE UM ELOGIO, GANHA AUTOMATICAMENTE 1 REAL"))

    # ===================================================================== a town of flatterers (L1)
    t = B0[1]
    m = w(1, "uns") - 0.05
    clear(t)
    put("e1", t, 220, expr="happy", lookx=0.6, **POINT)
    put("garota", t, 520, expr="joy", flip=-1)
    put("senhora", t, 860, expr="happy", flip=-1, **POINT)
    A["e1"].talk(t + 0.1, t + 1.2)
    A["senhora"].talk(t + 1.0, m - 0.1)
    sh(t, m, "praca", two(540, z=0.95), push(two(540, z=0.95), 1.05), cast=PEOPLE)
    bub("bcab", t + 0.1, m, 300, G - 820, side=1, s=0.7)
    bub("bsor", t + 1.0, m, 800, G - 900, side=-1, s=0.7)
    coin(t + 0.6, 520, G - 760, 0.9)
    coin(t + 1.5, 520, G - 820, 0.9)
    clear(m)
    for n, x, fl in (("e3", 150, 1), ("desconhecido", 400, -1), ("e2", 700, 1), ("e5", 950, -1)):
        put(n, m, x, expr="happy", flip=fl, **POINT)
        A[n].talk(m + 0.1, B1[1] - 0.2)
    sh(m, B1[1], "praca", two(560, z=0.85), push(two(560, z=0.85), 1.05), cast=PEOPLE)
    for k, x in enumerate((400, 150, 950, 700)):
        coin(m + 0.15 + k * 0.35, x, G - 760, 0.8)
    RULES.append(rule(t, B1[1], "CADA ELOGIO RECEBIDO GERA APENAS 1 REAL"))

    # ===================================================================== 2-4. Beto begs for compliments (L2-L3)
    t = B0[2]
    m = w(2, "começou") - 0.05
    clear(t)
    put("beto", t, 540, expr="shock")
    A["beto"].at(t + 0.8, 0.3, expr="joy", **ARMS_UP)
    f.effect(t + 0.8, "rays", m - t - 0.8, x=540, y=G - 650, s=1.0)
    sh(t, m, "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(tag(t + 0.05, m, "1 ELOGIO = R$ 1"))
    sfx((t + 0.8, "ding", 0.6))
    put("beto", m, 300, expr="happy", lookx=0.6, **PLEAD)
    put("e1", m, 780, expr="angry", flip=-1, **FISTS)
    sh(m, B1[2], "praca", two(540, z=1.0), push(two(540, z=1.0), 1.05), cast=PEOPLE)
    bub("belog", m + 0.1, w(2, "pessoas"), 320, G - 820, side=1, s=0.75)
    bub("bnem", w(2, "pessoas"), B1[2], 760, G - 760, side=-1, s=0.75)
    A["e1"].talk(w(2, "pessoas"), B1[2] - 0.2)
    A["beto"].at(w(2, "pessoas"), 0.2, expr="sad")
    RULES.append(rule(m, B1[2], "OS ELOGIOS PODEM VIR DE QUALQUER PESSOA"))
    t = B0[3]
    m = w(3, "elogiar") - 0.05
    gone("e1", t)
    put("beto", t, 300, expr="worried", lookx=0.6, **PLEAD)
    put("senhora", t, 780, expr="angry", flip=-1, **POINT)
    A["senhora"].talk(t + 0.2, m)
    sh(t, m, "praca", two(540, z=1.0), push(two(540, z=1.0), 1.05), cast=PEOPLE)
    bub("bsai", t + 0.1, m, 760, G - 860, side=-1, s=0.75)
    gone("senhora", m)
    put("beto", m, 540, expr="cry", shake=0.3)
    sh(m, B1[3], "praca", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto"])
    ui(saldo(m + 0.1, B1[3], "R$ 0,00", 0.0, True), pow_(w(3, "beto"), B1[3], "NINGUÉM!"))
    sfx((m + 0.1, "sad", 0.5))

    # ===================================================================== 5. Alfredo the millionaire (L4)
    t = B0[4]
    m = w(4, "porque") - 0.05
    clear(t)
    put("alfredo", t, 200, expr="smug", **FISTS)
    A["alfredo"].walk(t + 0.1, m, 560)
    for n, x, fl in (("garota", 860, -1), ("e2", 1060, -1)):
        put(n, t, x, expr="love", flip=fl, **POINT)
        A[n].talk(t + 0.3, m - 0.2)
    sh(t, m, "avenida", two(600, z=0.9), push(two(600, z=0.9), 1.05), cast=PEOPLE)
    bub("best", t + 0.3, m, 800, G - 760, side=-1, s=0.7)
    bub("bint", t + 1.3, m, 780, G - 680, side=-1, s=0.7)
    steps(t + 0.1, m, 0.3, 0.3)
    coin(t + 0.6, 400, G - 760, 0.9)
    coin(t + 1.5, 480, G - 820, 0.9)
    coin(t + 2.3, 540, G - 760, 0.9)
    clear(m)
    put("alfredo", m, 540, expr="smug", hold=FA.maleta, **HOLD)
    f.effect(m + 0.1, "coins", B1[4] - m, x=540, y=G - 1000, s=1.1)
    sh(m, B1[4], "avenida", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    ui(saldo(m + 0.1, B1[4], "R$ 1 MILHÃO", 0.95, True), pow_(m + 0.1, B1[4], "MILIONÁRIO!"))
    sfx((m + 0.1, "ui_confirm", 0.5))
    RULES.append(rule(t, B1[4], "QUANTO MAIS ELOGIOS UMA PESSOA RECEBE, MAIS DINHEIRO ACUMULA"))

    # ===================================================================== 6. suspicion (L5)
    t = B0[5]
    m = w(5, "decidiu") - 0.05
    clear(t)
    put("beto", t, 540, expr="angry", lookx=0.7, looky=0.1)
    f.effect(t + 0.4, "quest", 1.2, x=700, y=G - 860, s=1.0)
    sh(t, m, "avenida", cl(540, "beto", 1.7), cl(540, "beto", 2.0), cast=["beto"])
    ui(tag(t + 0.05, m, "DESCONFIADO..."))
    sfx((t + 0.4, "ui_question", 0.5))
    put("alfredo", m, 760, expr="smug", flip=-1, **FISTS)
    put("beto", m, 220, expr="angry", lookx=0.6, **CROUCH)
    put("e3", m, 1040, expr="love", flip=-1, **POINT)
    A["e3"].talk(m + 0.3, B1[5] - 0.3)
    sh(m, B1[5], "avenida", two(620, z=0.9), push(two(620, z=0.9), 1.05), cast=PEOPLE)
    bub("blindo", m + 0.3, B1[5], 880, G - 820, side=-1, s=0.7)
    coin(m + 0.9, 760, G - 780, 0.9)
    ui(tag(m + 0.05, B1[5], "SEM FAZER NADA!"))

    # ===================================================================== 7. following him (L6)
    t = B0[6]
    clear(t)
    put("alfredo", t, 500, expr="smug")
    A["alfredo"].walk(t + 0.1, B1[6], 1100)
    put("beto", t, -100, expr="smug", lookx=0.6, **CROUCH)
    A["beto"].walk(t + 0.3, B1[6], 560)
    lix.at(t, 0, x=300, tip=0.0)
    sh(t, B1[6], "street", (560, G - 520, 0.95), (760, G - 520, 0.95), cast=["beto", "alfredo"], props=["lix"])
    ui(tag(t + 0.05, B1[6], "SEGUINDO ESCONDIDO"))
    steps(t + 0.1, B1[6], 0.45, 0.15)
    lix.at(B1[6], 0, x=-3000)

    # ===================================================================== 8. everyone compliments him (L7)
    t = B0[7]
    m = w(7, "começavam") - 0.05
    put("alfredo", t, 300, expr="smug", **FISTS)
    A["alfredo"].walk(t + 0.1, m, 560)
    put("desconhecido", t, 1200, expr="neutral", flip=-1)
    A["desconhecido"].walk(t, m - 0.6, 840)
    A["desconhecido"].at(m - 0.6, 0.2, expr="dizzy", **POINT)
    gone("beto", t)
    sh(t, m, "street", two(620, z=0.9), push(two(620, z=0.9), 1.04), cast=PEOPLE)
    bub("bdemais", m - 0.5, m + 0.1, 840, G - 860, side=-1, s=0.7)
    steps(t + 0.1, m, 0.3, 0.3)
    put("desconhecido", m, 820, expr="dizzy", flip=-1, **POINT)
    put("e5", m, 1060, expr="dizzy", flip=-1, **POINT)
    put("alfredo", m, 520, expr="smug", **FISTS)
    put("beto", m, 120, expr="shock", **CROUCH)
    A["desconhecido"].talk(m, B1[7] - 0.2)
    sh(m, B1[7], "street", two(600, z=0.85), push(two(600, z=0.85), 1.05), cast=PEOPLE)
    bub("bgenio", m + 0.1, B1[7], 900, G - 860, side=-1, s=0.7)
    coin(m + 0.6, 520, G - 780, 0.9)
    coin(m + 1.3, 520, G - 840, 0.9)
    ui(tag(w(7, "sem"), B1[7], "SEM MOTIVO NENHUM!"))
    sfx((m + 0.1, "ui_glitch", 0.3))
    RULES.append(rule(t, w(7, "sem") - 0.05, "NÃO É NECESSÁRIO CONHECER QUEM ESTÁ ELOGIANDO"))

    # ===================================================================== 9. the mysterious shop (L8-L9)
    t = B0[8]
    m = w(8, "entrando") - 0.05
    clear(t)
    loja.at(t, 0, x=760)
    put("alfredo", t, 320, expr="smug", lookx=0.6)
    A["alfredo"].walk(t + 0.1, m + 0.6, 760)
    A["alfredo"].at(m + 0.6, 0, x=-3000)
    put("beto", t, -60, expr="worried", lookx=0.6, **CROUCH)
    A["beto"].walk(t + 0.6, B1[8], 220)
    sh(t, B1[8], "street", (600, G - 600, 0.85), (640, G - 600, 0.9), cast=PEOPLE, props=["loja"])
    ui(tag(w(8, "loja"), B1[8], "LOJA MISTERIOSA"))
    sfx((m + 0.6, "door_close", 0.5))
    t = B0[9]
    m = w(9, "ficou") - 0.05
    loja.at(t, 0, x=760)
    put("beto", t, 380, expr="worried", lookx=0.6, looky=-0.2, flip=1)
    sh(t, m, "street", (520, G - 640, 1.1), (540, G - 640, 1.15), cast=["beto"], props=["loja"])
    sfx((t + 0.2, "step_concrete", 0.2))
    put("beto", m, 540, expr="shock", shake=0.4)
    sh(m, B1[9], "street", cl(540, "beto", 1.9), cl(540, "beto", 2.2), cast=["beto"])
    ui(pow_(w(9, "chocado"), B1[9], "CHOCADO!"))
    f.shake(m + 0.1, 0.4, 12)
    sfx((m + 0.1, "ui_error", 0.5))
    loja.at(B1[9], 0, x=-3000)

    # ===================================================================== 10-11. the compliment machine (L10)
    t = B0[10]
    m = w(10, "fazia") - 0.05
    clear(t)
    maq.at(t, 0, x=700, on=1.0, press=0.0)
    put("alfredo", t, 330, expr="smug", lookx=0.6, **PRESS)
    sh(t, m, "lair", (540, G - 600, 0.95), (540, G - 600, 1.0), cast=PEOPLE, props=["maq"])
    ui(tag(t + 0.05, m, "MÁQUINA DE ELOGIOS"))
    sfx((t + 0.1, "zap", 0.5), (t + 0.8, "ui_glitch", 0.4))
    for n, x, fl in (("e1", 160, 1), ("garota", 420, 1), ("senhora", 680, -1), ("e3", 940, -1)):
        put(n, m, x, expr="dizzy", flip=fl, **POINT)
        A[n].talk(m + 0.1, B1[10] - 0.2)
    gone("alfredo", m)
    sh(m, B1[10], "praca", two(560, z=0.85), push(two(560, z=0.85), 1.05), cast=PEOPLE)
    bub("blindo2", m + 0.1, B1[10], 560, G - 780, side=1, s=0.8)
    f.effect(m + 0.1, "coins", B1[10] - m, x=540, y=G - 1050, s=1.2)
    RULES.append(rule(m, B1[10], "ELOGIOS PROVOCADOS POR UMA MÁQUINA TAMBÉM FUNCIONAM"))

    # ===================================================================== 12. the shock (L11)
    t = B0[11]
    clear(t)
    loja.at(t, 0, x=760)
    put("beto", t, 540, expr="shock", **ARMS_UP)
    sh(t, B1[11], "street", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(pow_(w(11, "segredo"), B1[11], "O SEGREDO!"))
    f.effect(t + 0.2, "burst", 0.6, x=540, y=G - 700, s=1.2)
    sfx((t + 0.2, "boom", 0.4))

    # ===================================================================== 13-14. caught (L12)
    t = B0[12]
    m1 = w(12, "percebeu") - 0.05
    m2 = w(12, "desligou") - 0.05
    m3 = w(12, "olhou") - 0.05
    put("beto", t, 380, expr="shock", flip=1, **CROUCH)
    lix.at(t, 0, x=620, tip=0.0)
    lix.at(t + 0.4, 0.3, "back", tip=1.0)
    sh(t, m1, "street", (520, G - 560, 1.0), (520, G - 560, 1.05), cast=["beto"], props=["lix"])
    ui(pow_(t + 0.45, m1, "CRASH!"))
    sfx((t + 0.45, "metal", 0.7))
    lix.at(m1, 0, x=-3000)
    loja.at(m1, 0, x=-3000)
    gone("beto", m1)
    jan.at(m1, 0, x=420, peek=1.0, expr=1.0)
    put("alfredo", m1, 760, y=G, expr="shock", flip=-1, lookx=0.4)
    sh(m1, m2, "lair", two(560, z=0.9), push(two(560, z=0.9), 1.05), cast=["alfredo"], props=["jan"])
    sfx((m1 + 0.1, "ui_error", 0.5))
    put("alfredo", m2, 380, expr="angry", **PRESS)
    maq.at(m2, 0, x=700, on=1.0)
    maq.at(m2 + 0.3, 0.4, on=0.0)
    sh(m2, m3, "lair", (540, G - 600, 0.95), (540, G - 600, 1.0), cast=["alfredo"], props=["maq"])
    sfx((m2 + 0.3, "powerdown", 0.7))
    put("alfredo", m3, 540, expr="angry", lookx=0.0, looky=0.0)
    sh(m3, B1[12], "lair", cl(540, "alfredo", 1.8), cl(540, "alfredo", 2.3), cast=["alfredo"])
    ui(NA.suspense(m3, B1[12]))
    sfx((m3 + 0.1, "ui_drop", 0.5))

    # ===================================================================== 15. the threat and the cliffhanger (L13-L14)
    t = B0[13]
    m = w(13, "descoberto") - 0.05
    put("alfredo", t, 540, expr="smug", looky=0.1)
    A["alfredo"].talk(t + 0.1, B1[13] - 0.2)
    sh(t, m, "lair", cl(540, "alfredo", 2.0), cl(540, "alfredo", 2.5), cast=["alfredo"])
    bub("bv1", t + 0.1, m, 540, G - 860, side=1, s=0.6)
    ui(NA.suspense(t, B1[13]))
    jan.at(m, 0, x=540, s=1.6, peek=1.0, expr=1.0)
    sh(m, B1[13], "lair", (540, G - 760, 1.7), (540, G - 760, 1.85), props=["jan"])
    bub("bv2", w(13, "descoberto") - 0.1, B1[13], 540, G - 1050, side=1, s=0.6)
    f.shake(m + 0.1, 1.0, 6)
    t = B0[14]
    jan.at(t, 0, x=-3000)
    maq.at(t, 0, x=640, on=1.0, press=0.0)
    put("alfredo", t, 330, expr="smug", lookx=0.6, **dict(armR=60, elbR=-20))
    A["alfredo"].at(t + 0.4, 0.4, armR=85, elbR=-5)
    maq.at(t + 0.75, 0.15, press=1.0)
    sh(t, t + 1.1, "lair", (520, G - 600, 0.95), (520, G - 600, 1.05), cast=["alfredo"], props=["maq"])
    sfx((t + 0.75, "zap", 0.7))
    f.effect(t + 0.8, "flash", 0.4, x=540, y=900, s=1.2)
    ui(escuro(t + 1.0, END + 1, 255, 0.15), continua(t + 1.2, END + 1))
    sh(t + 1.1, END, "lair", (520, G - 640, 0.95), (520, G - 640, 0.95), cast=["alfredo"], props=["maq"])
    sfx((t + 1.2, "boom", 0.5))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[3], "soft"), (B0[4], "epic"), (B0[5], "dark"), (B0[10], "epic"),
            (B0[12], "dark")]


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
