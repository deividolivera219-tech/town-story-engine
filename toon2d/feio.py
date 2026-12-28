"""'Beto ficou tão feio que foi expulso da cidade!': in a town where the ugly are rich and the pretty are poor,
handsome Beto is broke while ugly Alfredo has mansions, cars and a helicopter. Beto messes up his hair, wears a
horrible outfit, then braces and giant glasses: a company pays him a fortune. He keeps going until people faint;
the mayor expels him for passing the ugliness limit... and in the next town, the ugly are poor.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice feio && python -m toon2d.beto_voice feio      word timings
python -m toon2d.feio --check                                          check_*.jpg
python -m toon2d.feio                                                  out.mp4
"""
import json
import os
import subprocess
import sys
import time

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
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "feio")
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


def saldo(t0, t1, label, fill_=0.02, maxed=False):
    return RA.medidor(t0, t1, "SALDO", label, fill_, maxed)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto_bonito", "beto_cab", "beto_roupa", "beto_f3", "beto_rico", "beto_f4", "beto_f5", "alfredo_f",
              "prefeito", "pobre", "rica", "empresario", "seg", "seg2", "e5", "e1", "e7", "senhora", "desconhecido"]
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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props) + list(BAL), e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto_bonito", z=2.3, y=G):
        return x, y - 410 * H[n] + 10, z

    def two(x, y=G, z=1.15):
        return x, y - 360, z

    def steps(t0, t1, gap=0.12, g=0.4, kind="step_concrete"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def gone(p, t):
        p.at(t, 0, x=-3000)

    def swap(a, b, t, x, **kw):
        """Puff: look a becomes look b."""
        gone(A[a], t)
        put(b, t, x, **kw)
        f.effect(t - 0.05, "puf", 0.5, x=x, y=G - 450, s=1.2)
        sfx((t - 0.05, "ui_pop", 0.6))

    def rain(t, d=1.4, x=540, y=G - 900, s=1.2):
        f.effect(t, "coins", d, x=x, y=y, s=s)
        sfx((t, "ui_confirm", 0.4))

    mans = f.prop("mans", FA.mansao, x=-3000, y=G - 20, s=0.8, z=-400)
    heli = f.prop("heli", FA.helicoptero, x=-3000, y=G - 900, s=1.0, spin=0.0, z=-150)
    limo = f.prop("limo", AL.limusine, x=-3000, y=G + 20, s=0.9, door=0.0, flip=1, z=-200)
    car = f.prop("car", lambda c, x, y, s=1.0: AL.carro(c, x, y, s, 0xF2C230), x=-3000, y=G + 20, s=1.0, z=-200)
    esp = f.prop("esp", QA.espelho, x=-3000, y=G + 20, s=0.9, crack=0.0, z=-150)
    sai = f.prop("sai", RA.placa_f("SAÍDA DA", "CIDADE"), x=-3000, y=G + 10, s=0.9, z=-200)
    outra = f.prop("outra", RA.placa_f("AQUI OS FEIOS", "SÃO POBRES!"), x=-3000, y=G + 10, s=0.9, z=-200)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bfeio", "VOU FICAR FEIO!"), ("bcontr", "CONTRATADO!"), ("baah", "AAAAAH!"),
                          ("bv1", "VOCÊ ULTRAPASSOU O"), ("bv2", "LIMITE DE FEIÚRA PERMITIDO"),
                          ("bv3", "NESTA CIDADE!"), ("baq1", "AQUI NÃO ACEITAMOS"), ("baq2", "NEM SEU DINHEIRO!"),
                          ("bfica", "DEIXA EU FICAR!"), ("bmais", "QUERO MAIS!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.8):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    def spinning(t0, t1):
        heli.at(t0, 0, spin=0.0)
        heli.at(t1, t1 - t0, "lin", spin=t1 - t0)

    RULES = []

    # ===================================================================== 1. the rule (L0-L1)
    t = 0.0                                                                  # hook: the ugly rich woman, coins raining
    m1, m2 = w(0, "todas") - 0.05, w(0, "enquanto") - 0.05
    mans.at(t, 0, x=540)
    put("rica", t, 140, expr="proud", hold=FA.maleta, **HOLD)
    A["rica"].walk(0.1, m1, 470)
    rain(0.05, m1, 540, G - 1000)
    limo.at(t, 0, x=-400, flip=1)
    limo.at(t, m1, "out", x=-60)
    sh(t, m1, "avenida", (540, G - 560, 0.8), (540, G - 560, 0.85), cast=["rica"], props=["mans", "limo"])
    steps(0.1, m1, 0.25, 0.3)
    ui(pow_(0.2, m1, "FEIA E RICA!"))
    put("pobre", m1, 540, expr="sad", hold=FA.carteira_vazia, **HOLD)
    sh(m1, m2, "bairro", cl(540, "pobre", 1.7), cl(540, "pobre", 1.9), cast=["pobre"])
    ui(tag(m1 + 0.05, m2, "BONITO = POBRE"))
    sfx((m1 + 0.2, "deflate", 0.5))
    put("rica", m2, 540, expr="proud", hold=FA.maleta, **HOLD)
    rain(m2 + 0.1, B1[0] - m2, 540, G - 900, 1.0)
    sh(m2, B1[0], "avenida", cl(540, "rica", 1.7), cl(540, "rica", 1.9), cast=["rica"])
    ui(tag(m2 + 0.05, B1[0], "FEIA = MILIONÁRIA"))
    RULES.append(rule(0.05, m2, "PESSOAS BONITAS SÃO POBRES"))
    RULES.append(rule(m2, B1[0], "PESSOAS FEIAS SÃO RICAS"))
    t = B0[1]
    put("desconhecido", t, 200, expr="smile", hold=FA.moedas, **HOLD)
    put("rica", t, 560, expr="proud", hold=FA.leque, **HOLD)
    put("alfredo_f", t, 900, expr="smug", flip=-1, hold=FA.maleta, **HOLD)
    sh(t, B1[1], "avenida", (560, G - 440, 0.95), (560, G - 440, 1.0), cast=["desconhecido", "rica", "alfredo_f"])
    ui(tag(t + 0.05, B1[1], "MAIS FEIO = MAIS RICO"))
    rain(w(1, "dinheiro"), 1.2, 900, G - 900, 0.9)
    RULES.append(rule(B0[1], B1[1], "QUANTO MAIS FEIA A PESSOA, MAIS DINHEIRO ELA POSSUI"))

    # ===================================================================== 2. poor handsome Beto (L2)
    t = B0[2]
    m = w(2, "por") - 0.05
    put("beto_bonito", t, 540, expr="proud", **dict(FISTS))
    f.effect(t + 0.2, "sparkle", 1.2, x=520, y=G - 620, s=0.9)
    sh(t, m, "bairro", cl(540, "beto_bonito", 1.7), cl(540, "beto_bonito", 1.9), cast=["beto_bonito"])
    ui(tag(t + 0.05, m, "BETO: LINDO"))
    put("beto_bonito", m, 300, expr="sad", hold=FA.moedas, **HOLD)
    car.at(m, 0, x=1500)
    car.at(m, B1[2] - m, "lin", x=-500)
    sh(m, B1[2], "avenida", two(520, z=1.0), push(two(520, z=1.0), 1.04), cast=["beto_bonito"], props=["car"])
    ui(saldo(m + 0.1, B1[2], "R$ 0,03"))
    sfx((m + 0.2, "whoosh", 0.5), (m + 0.1, "metal", 0.2))

    # ===================================================================== 3. Alfredo the ugly millionaire (L3)
    t = B0[3]
    m1, m2, m3 = w(3, "que") - 0.05, w(3, "mansões") - 0.05, w(3, "até") - 0.05
    put("alfredo_f", t, 540, expr="smug", **FISTS)
    sh(t, m1, "avenida", cl(540, "alfredo_f", 1.6), cl(540, "alfredo_f", 1.8), cast=["alfredo_f"])
    ui(tag(t + 0.05, m1, "ALFREDO"))
    put("alfredo_f", m1, 540, expr="proud", **FISTS)
    sh(m1, m2, "avenida", cl(540, "alfredo_f", 2.2), cl(540, "alfredo_f", 2.4), cast=["alfredo_f"])
    ui(pow_(w(3, "feio"), m2, "O MAIS FEIO!"))
    mans.at(m2, 0, x=540)
    put("alfredo_f", m2, 540, expr="smug", **dict(armR=150, elbR=40))
    put("seg", m2, 220, expr="neutral", **FISTS)
    put("seg2", m2, 860, expr="neutral", flip=-1, **FISTS)
    limo.at(m2, 0, x=1500, flip=-1)
    limo.at(m2 + 0.6, 1.2, "out", x=860)
    sh(m2, m3, "avenida", (540, G - 560, 0.8), (540, G - 560, 0.85), cast=["alfredo_f", "seg", "seg2"],
       props=["mans", "limo"])
    ui(tag(m2 + 0.05, m3, "MANSÕES E CARROS"))
    rain(m2 + 0.3, 1.6, 540, G - 1000, 1.0)
    heli.at(m3, 0, x=540, y=G - 1300)
    heli.at(m3, B1[3] - m3, "out", y=G - 900)
    spinning(m3, B1[3])
    put("alfredo_f", m3, 540, expr="proud", **dict(armL=150, armR=150))
    sh(m3, B1[3], "sky", (540, G - 700, 0.8), (540, G - 700, 0.85), cast=[], props=["heli"])
    ui(pow_(w(3, "helicóptero"), B1[3], "HELICÓPTERO!"))
    sfx((m3, "whoosh", 0.6))

    # ===================================================================== 4. the decision (L4)
    t = B0[4]
    m = w(4, "decidiu") - 0.05
    put("beto_bonito", t, 540, expr="angry", shake=0.5, **FISTS)
    sh(t, m, "bairro", cl(540, "beto_bonito", 1.9), cl(540, "beto_bonito", 2.1), cast=["beto_bonito"])
    ui(pow_(t + 0.2, m, "INDIGNADO!"))
    esp.at(m, 0, x=760)
    put("beto_bonito", m, 330, expr="smug", lookx=0.6)
    sh(m, B1[4], "sala_casa", two(540, z=1.05), push(two(540, z=1.05), 1.05), cast=["beto_bonito"], props=["esp"])
    bub("bfeio", m + 0.1, B1[4], 330, G - 860, side=1, s=0.7)
    RULES.append(rule(B0[4], B1[4], "A APARÊNCIA DETERMINA A RIQUEZA DE CADA MORADOR"))

    # ===================================================================== 5. first try: hair, outfit (L5-L7)
    t = B0[5]
    m = w(5, "mas") - 0.05
    put("beto_bonito", t, 540, expr="effort", **ARMS_UP)
    swap("beto_bonito", "beto_cab", w(5, "bagunçar") + 0.2, 540, expr="joy", **ARMS_UP)
    for k in range(4):
        A["beto_cab"].at(w(5, "bagunçar") + 0.2 + k * 0.25, 0.12, armL=130, armR=170)
        A["beto_cab"].at(w(5, "bagunçar") + 0.32 + k * 0.25, 0.12, armL=170, armR=130)
    sh(t, m, "sala_casa", cl(540, "beto_bonito", 1.8), cl(540, "beto_bonito", 2.0), cast=["beto_bonito", "beto_cab"])
    put("beto_cab", m, 540, expr="sad", hold=FA.carteira_vazia, **HOLD)
    sh(m, B1[5], "sala_casa", cl(540, "beto_cab", 1.7), cl(540, "beto_cab", 1.85), cast=["beto_cab"])
    ui(saldo(m + 0.1, B1[5], "R$ 0,00"))
    sfx((m + 0.2, "ui_error", 0.5))
    t = B0[6]
    m = w(6, "saiu") - 0.05
    put("beto_cab", t, 540, expr="smile")
    swap("beto_cab", "beto_roupa", t + 0.5, 540, expr="proud", **FISTS)
    sh(t, m, "sala_casa", (540, G - 430, 1.1), (540, G - 430, 1.16), cast=["beto_cab", "beto_roupa"])
    ui(pow_(t + 0.6, m, "HORRÍVEL!"))
    put("beto_roupa", m, 180, expr="proud", lookx=0.5)
    A["beto_roupa"].walk(m + 0.1, B1[6], 600)
    for n, x in (("e5", 860), ("e1", 980)):
        put(n, m, x, expr="neutral", flip=-1)
    sh(m, B1[6], "avenida", (560, G - 440, 0.95), (580, G - 440, 1.0), cast=["beto_roupa", "e5", "e1"])
    steps(m + 0.1, B1[6], 0.24, 0.3)
    t = B0[7]
    put("beto_roupa", t, 540, expr="sad", **SHRUG)
    sh(t, B1[7], "avenida", cl(540, "beto_roupa", 1.8), cl(540, "beto_roupa", 2.0), cast=["beto_roupa"])
    ui(saldo(t + 0.05, B1[7], "R$ 0,00"), tag(t + 0.05, B1[7], "NADA..."))
    sfx((t + 0.1, "deflate", 0.6))

    # ===================================================================== 6-7. radical transformation (L8-L10)
    t = B0[8]
    put("beto_roupa", t, 540, expr="smug", **FISTS)
    f.effect(t + 0.3, "shine", 0.7, x=500, y=G - 640, s=1.0)
    sh(t, B1[8], "sala_casa", cl(540, "beto_roupa", 1.9), cl(540, "beto_roupa", 2.2), cast=["beto_roupa"])
    ui(pow_(t + 0.2, B1[8], "RADICAL!"))
    t = B0[9]
    m1, m2 = w(9, "usou") - 0.05, w(9, "fez") - 0.05
    put("beto_roupa", t, 540, expr="effort")
    swap("beto_roupa", "beto_f3", w(9, "aparelhos"), 540, expr="happy")
    esp.at(t, 0, x=-3000)
    sh(t, m1, "sala_casa", cl(540, "beto_f3", 2.4), cl(540, "beto_f3", 2.6), cast=["beto_roupa", "beto_f3"])
    ui(tag(w(9, "aparelhos") + 0.05, m1, "APARELHO"))
    sfx((w(9, "aparelhos"), "metal", 0.6))
    put("beto_f3", m1, 540, expr="smile")
    f.effect(m1 + 0.2, "shine", 0.6, x=490, y=G - 500, s=1.0)
    sh(m1, m2, "sala_casa", cl(540, "beto_f3", 2.6), cl(540, "beto_f3", 2.8), cast=["beto_f3"])
    ui(tag(m1 + 0.05, m2, "ÓCULOS GIGANTES"))
    put("beto_f3", m2, 540, expr="proud", **ARMS_UP)
    sh(m2, B1[9], "sala_casa", (540, G - 430, 1.1), (540, G - 430, 1.16), cast=["beto_f3"])
    ui(pow_(w(9, "absurda"), B1[9], "ABSURDO!"))
    t = B0[10]
    put("beto_f3", t, 540, expr="joy", **ARMS_UP)
    rain(t + 0.1, B1[10] - t, 540, G - 1000, 1.3)
    sh(t, B1[10], "sala_casa", cl(540, "beto_f3", 1.6), cl(540, "beto_f3", 1.8), cast=["beto_f3"])
    ui(pow_(t + 0.2, B1[10], "FUNCIONOU!"))

    # ===================================================================== 8. the first money (L11-L12)
    t = B0[11]
    m = w(11, "ofereceu") - 0.05
    put("beto_f3", t, 300, expr="smile", lookx=0.6)
    put("empresario", t, 1200, expr="shock", flip=-1)
    A["empresario"].walk(t + 0.2, m, 800, kind="run")
    sh(t, m, "avenida", two(540, z=1.0), push(two(540, z=1.0), 1.04), cast=["beto_f3", "empresario"])
    steps(t + 0.2, m, 0.12, 0.35)
    put("empresario", m, 760, expr="love", flip=-1, hold=FA.maleta, **dict(armR=80, elbR=30))
    put("beto_f3", m, 340, expr="shock", lookx=0.6)
    sh(m, B1[11], "avenida", two(540, z=1.15), push(two(540, z=1.15), 1.05), cast=["beto_f3", "empresario"])
    bub("bcontr", m + 0.1, B1[11], 760, G - 860, side=-1, s=0.75)
    ui(tag(w(11, "fortuna"), B1[11], "UMA FORTUNA!"))
    sfx((m + 0.1, "ui_confirm", 0.6))
    t = B0[12]
    put("beto_rico", t, 540, expr="joy", **ARMS_UP)
    rain(t, B1[12] - t, 540, G - 1100, 1.6)
    f.effect(t, "rays", B1[12] - t, x=540, y=G - 450, s=1.2)
    sh(t, B1[12], "sala_casa", (540, G - 450, 1.0), (540, G - 450, 1.08), cast=["beto_rico"])
    ui(saldo(t + 0.1, B1[12], "R$ 1 MILHÃO", 0.5), pow_(w(12, "milionário"), B1[12], "MILIONÁRIO!"))
    sfx((t + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 9-10. greed (L13-L14)
    t = B0[13]
    put("beto_rico", t, 300, expr="smug", lookx=0.6, **FISTS)
    put("alfredo_f", t, 800, expr="smug", flip=-1, hold=FA.leque, **HOLD)
    sh(t, B1[13], "avenida", two(540, z=1.1), push(two(540, z=1.1), 1.05), cast=["beto_rico", "alfredo_f"])
    bub("bmais", t + 0.1, B1[13], 300, G - 840, side=1, s=0.75)
    t = B0[14]
    m1, m2 = w(14, "exageradas") - 0.05, w(14, "porque") - 0.05
    put("beto_rico", t, 540, expr="effort")
    swap("beto_rico", "beto_f4", t + 0.5, 540, expr="joy", **ARMS_UP)
    sh(t, m1, "sala_casa", cl(540, "beto_f4", 1.8), cl(540, "beto_f4", 2.0), cast=["beto_rico", "beto_f4"])
    ui(saldo(t + 0.6, m1, "R$ 50 MILHÕES", 0.7))
    put("beto_f4", m1, 540, expr="effort")
    swap("beto_f4", "beto_f5", m1 + 0.4, 540, expr="joy", **ARMS_UP)
    sh(m1, m2, "sala_casa", cl(540, "beto_f5", 1.8), cl(540, "beto_f5", 2.0), cast=["beto_f4", "beto_f5"])
    ui(saldo(m1 + 0.5, m2, "R$ 1 BILHÃO", 0.9))
    put("beto_f5", m2, 540, expr="proud", **FISTS)
    rain(m2, B1[14] - m2, 540, G - 1000, 1.4)
    sh(m2, B1[14], "sala_casa", (540, G - 450, 1.0), (540, G - 450, 1.06), cast=["beto_f5"])
    ui(pow_(w(14, "rico"), B1[14], "O MAIS RICO!"))

    # ===================================================================== 11-12. terror: people faint (L15)
    t = B0[15]
    m = w(15, "as") - 0.05
    put("beto_f5", t, 540, expr="happy", **dict(armR=150, elbR=40))
    sh(t, m, "avenida", cl(540, "beto_f5", 1.9), cl(540, "beto_f5", 2.2), cast=["beto_f5"])
    ui(pow_(t + 0.2, m, "ASSUSTADOR!"))
    put("beto_f5", m, 540, expr="happy", **dict(armR=150, elbR=40))
    for k, (n, x) in enumerate((("e5", 200), ("senhora", 880))):
        put(n, m, x, expr="shock", flip=1 if x < 540 else -1, armL=150, armR=150)
        A[n].at(w(15, "desmaiar") + k * 0.3, 0.35, **dict(REST, x=x + (-160 if x < 540 else 160), hold=None,
                                                         flip=1 if x < 540 else -1, **LIE))
        sfx((w(15, "desmaiar") + 0.35 + k * 0.3, "bodyfall", 0.7))
    sh(m, B1[15], "avenida", (540, G - 420, 0.9), (540, G - 420, 0.95), cast=["beto_f5", "e5", "senhora"])
    bub("baah", m + 0.1, w(15, "desmaiar"), 260, G - 860, side=1, s=0.8)
    ui(pow_(w(15, "desmaiar") + 0.3, B1[15], "DESMAIOS!"))

    # ===================================================================== 13. the meeting (L16-L19)
    t = B0[16]
    m = w(16, "decidiu") - 0.05
    put("prefeito", t, 540, expr="worried", shake=0.3, **SHRUG)
    for k in range(6):
        sfx((t + 0.2 + k * 0.3, "ui_pop", 0.3))
    sh(t, m, "prefeitura", cl(540, "prefeito", 1.6), cl(540, "prefeito", 1.8), cast=["prefeito"])
    ui(tag(t + 0.05, m, "MILHARES DE RECLAMAÇÕES"), pow_(t + 0.4, m, "+9999"))
    put("prefeito", m, 540, expr="angry", **FISTS)
    sh(m, B1[16], "prefeitura", cl(540, "prefeito", 2.0), cl(540, "prefeito", 2.2), cast=["prefeito"])
    t = B0[17]
    put("beto_f5", t, 200, expr="worried", lookx=0.5)
    A["beto_f5"].walk(t + 0.1, B1[17] - 0.3, 420)
    put("prefeito", t, 840, expr="angry", flip=-1, **FISTS)
    sh(t, B1[17], "prefeitura", two(540, z=1.0), push(two(540, z=1.0), 1.05), cast=["beto_f5", "prefeito"])
    ui(tag(t + 0.05, B1[17], "REUNIÃO DE EMERGÊNCIA"), NA.suspense(t, B1[17]))
    steps(t + 0.1, B1[17] - 0.3, 0.26, 0.3, "step_wood")
    t = B0[18]
    put("prefeito", t, 540, expr="shock", flip=-1)
    A["prefeito"].at(t + 0.8, 0.3, expr="angry")
    sh(t, B1[18], "prefeitura", cl(540, "prefeito", 1.9), cl(540, "prefeito", 2.2), cast=["prefeito"])
    sfx((t + 0.2, "ui_error", 0.5))
    t = B0[19]
    put("prefeito", t, 700, expr="angry", flip=-1, **POINT)
    put("beto_f5", t, 260, expr="shock", lookx=0.6)
    A["prefeito"].talk(w(19), w(19, -1) + 0.4)
    sh(t, B1[19], "prefeitura", two(500, z=1.05), push(two(500, z=1.05), 1.04), cast=["prefeito", "beto_f5"])
    bub("bv1", t + 0.05, B1[19], 560, G - 740, side=-1, s=0.6)
    bub("bv2", w(19, "limite") - 0.1, B1[19], 560, G - 640, side=-1, s=0.6)
    bub("bv3", w(19, "nesta") - 0.1, B1[19], 560, G - 540, side=-1, s=0.6)
    ui(RA.medidor(w(19, "feiúra"), B1[19], "FEIÚRA", "MÁX!", 1.0, maxed=True))
    RULES.append(rule(B0[19], B1[19], "EXISTE UM LIMITE DE FEIÚRA PERMITIDO NA CIDADE"))

    # ===================================================================== 14. expulsion (L20-L24)
    t = B0[20]
    m = w(20, "ordem") - 0.05
    put("prefeito", t, 760, expr="angry", flip=-1, **POINT)
    put("beto_f5", t, 300, expr="shock", lookx=0.6)
    sh(t, m, "prefeitura", two(540, z=1.1), push(two(540, z=1.1), 1.04), cast=["prefeito", "beto_f5"])
    put("beto_f5", m, 540, expr="cry", hold=FA.ordem, **HOLD)
    sh(m, B1[20], "prefeitura", cl(540, "beto_f5", 1.6), cl(540, "beto_f5", 1.8), cast=["beto_f5"])
    ui(pow_(w(20, "expulsão"), B1[20], "EXPULSO!"))
    sfx((m + 0.1, "rip", 0.4))
    RULES.append(rule(B0[20], B1[20], "QUEM ULTRAPASSA ESSE LIMITE É EXPULSO"))
    t = B0[21]
    m = w(21, "oferecer") - 0.05
    put("beto_f5", t, 540, expr="worried", hold=FA.maleta, **dict(armR=80, elbR=30))
    rain(t + 0.2, 1.0, 640, G - 900, 0.9)
    sh(t, m, "prefeitura", cl(540, "beto_f5", 1.6), cl(540, "beto_f5", 1.8), cast=["beto_f5"])
    put("beto_f5", m, 320, expr="cry", hold=FA.leque, **dict(armR=80, elbR=30))
    put("prefeito", m, 820, expr="angry", flip=-1, **FISTS)
    sh(m, B1[21], "prefeitura", two(540, z=1.05), push(two(540, z=1.05), 1.04), cast=["beto_f5", "prefeito"])
    bub("bfica", m + 0.1, B1[21], 320, G - 860, side=1, s=0.7)
    t = B0[22]
    put("prefeito", t, 540, expr="angry", **dict(armL=60, elbL=-60, armR=60, elbR=-60))
    A["prefeito"].at(t + 0.3, 0.3, tilt=-10)
    sh(t, B1[22], "prefeitura", cl(540, "prefeito", 1.7), cl(540, "prefeito", 1.9), cast=["prefeito"])
    t = B0[23]
    put("prefeito", t, 540, expr="angry", **POINT)
    A["prefeito"].talk(w(23), w(23, -1) + 0.4)
    sh(t, B1[23], "prefeitura", cl(540, "prefeito", 1.6), cl(540, "prefeito", 1.75), cast=["prefeito"])
    bub("baq1", t + 0.05, B1[23], 540, G - 790, side=1, s=0.65)
    bub("baq2", w(23, "nem") - 0.1, B1[23], 540, G - 690, side=1, s=0.65)
    t = B0[24]
    m = w(24, "expulso") - 0.05
    sai.at(t, 0, x=820)
    put("beto_f5", t, 560, expr="cry", hold=FA.maleta, **HOLD)
    A["beto_f5"].walk(t + 0.2, B1[24], 1350)
    put("prefeito", t, 160, expr="angry", **POINT)
    sh(t, B1[24], "street", (540, G - 520, 0.85), (600, G - 520, 0.9), cast=["beto_f5", "prefeito"], props=["sai"])
    steps(t + 0.2, B1[24], 0.28, 0.3)
    ui(pow_(m, B1[24], "FORA!"))
    sfx((m, "door_close", 0.6))

    # ===================================================================== 15. the other town (L25-L26)
    t = B0[25]
    m = w(25, "descobriu") - 0.05
    put("beto_f5", t, -100, expr="smile", lookx=0.5, hold=FA.maleta, **HOLD)
    A["beto_f5"].walk(t, m, 300)
    sh(t, m, "praca", (540, G - 440, 0.95), (560, G - 440, 1.0), cast=["beto_f5"])
    ui(tag(t + 0.05, m, "OUTRA CIDADE"))
    steps(t, m, 0.26, 0.3)
    outra.at(m, 0, x=720)
    put("beto_f5", m, 300, expr="shock", lookx=0.6, looky=-0.3)
    sh(m, B1[25], "praca", (520, G - 640, 0.9), (520, G - 640, 0.96), cast=["beto_f5"], props=["outra"])
    sfx((m + 0.2, "ui_error", 0.6))
    RULES.append(rule(m, B1[25], "NA OUTRA CIDADE, OS FEIOS SÃO POBRES"))
    t = B0[26]
    mid = (BLACK + END) / 2
    put("beto_f5", t, 540, expr="cry", shake=0.3, hold=FA.carteira_vazia, **HOLD)
    sh(t, BLACK, "praca", cl(540, "beto_f5", 1.7), cl(540, "beto_f5", 1.9), cast=["beto_f5"])
    ui(saldo(t + 0.2, END + 1, "R$ 0,00", 0.0, maxed=True))
    sfx((t + 0.2, "deflate", 0.6))
    put("beto_f5", BLACK, 540, expr="cry", shake=0.5, hold=FA.carteira_vazia, **HOLD)
    sh(BLACK, mid, "praca", cl(540, "beto_f5", 2.0), cl(540, "beto_f5", 2.2), cast=["beto_f5"])
    sh(mid, END, "praca", cl(540, "beto_f5", 2.2), cl(540, "beto_f5", 2.4), cast=["beto_f5"])
    ui(pow_(w(26, "pobre"), END + 1, "O MAIS POBRE!"))
    sfx((BLACK, "boing", 0.6), (BLACK + 0.2, "laugh_crowd", 0.4))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[4], "light"), (B0[8], "epic"), (B0[13], "light"), (B0[15], "epic"),
            (B0[16], "dark"), (B0[24], "soft"), (B0[25], "light")]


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
