"""'Beto ficou com tanta raiva que acabou subindo até o infinito!': in a town where anger makes you float (and, if you
can't calm down, rise into the infinite), everybody is extremely polite. Beto's father lost his temper and vanished
in the sky; now the town fears Beto. Rejected by everyone, ignored by Letícia, he sees her kissing Alfredo, loses it
and shoots up past the buildings, the clouds and the stars. Alfredo: "at least now he won't get in the way".
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice raiva && python -m toon2d.beto_voice raiva      word timings
python -m toon2d.raiva --check                                           check_*.jpg
python -m toon2d.raiva                                                   out.mp4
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
from . import library  # noqa: F401  (glow, flash fx)
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401
from . import amor_art as AA
from . import nome_art as NA
from . import alfredo_art as AL
from . import raiva_art as RA
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "raiva")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 2.0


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
LOOKS = AL.looks(dict(ES.LOOKS))
FLOAT = dict(armL=130, elbL=30, armR=130, elbR=30, legL=18, legR=-12)       # dangling in the air
FURY = dict(armL=30, elbL=-20, armR=30, elbR=-20)                           # fists clenched down
WAVE = dict(armR=150, elbR=40)
RED = 0xFF4D4F


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "pai", "homem", "e7", "e5", "e1", "e3", "senhora", "professora", "desconhecido", "leticia",
              "alfredo"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bt, pai, let, alf = A["beto"], A["pai"], A["leticia"], A["alfredo"]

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

    def cl(x, n="beto", z=2.3, y=G):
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

    def fume(t, x, y, d=1.2, s=0.8):
        """Anger: steam from the head and a red glow."""
        f.effect(t, "smoke", d, x=x + 60, y=y - 180, s=s * 0.6)
        f.effect(t, "glow", d, x=x, y=y + 300, s=s * 1.3, color=RED)

    placa = f.prop("placa", RA.placa_f("SENTIR RAIVA", "É CRIME!"), x=-3000, y=G + 10, s=1.0, z=-200)
    barr = f.prop("barr", RA.barraca, x=-3000, y=G + 30, s=1.0, close=0.0, z=200)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bgrr", "GRRRR!"), ("bajuda", "ME AJUDA!"), ("bobr", "MUITO OBRIGADO!"),
                          ("bpf", "POR FAVOR!"), ("bfilho", "É O FILHO DELE!"), ("boi", "OI, LETÍCIA..."),
                          ("bcalma", "BETO, SE ACALMA!"), ("bpelo", "PELO MENOS AGORA"),
                          ("bnao", "ELE NÃO ATRAPALHA MAIS!"), ("bconheco", "TE CONHEÇO?")]}

    def bub(key, t0, t1, x, y, side=1, s=0.8):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    RULES = []

    # ===================================================================== 1. the rule: anger = crime (L0)
    t = 0.0                                                                  # hook: a man gets angry and lifts off
    m = w(0, "era") - 0.05
    put("homem", t, 540, expr="angry", shake=0.8, **FURY)
    A["homem"].at(0.4, m - 0.4, y=G - 420, **FLOAT)
    fume(0.1, 540, G - 700, m)
    put("e5", t, 170, expr="shock", armL=150, armR=150)
    put("senhora", t, 900, expr="shock", flip=-1, armL=150, armR=150)
    sh(t, m, "avenida", (540, G - 520, 0.9), (540, G - 660, 0.95), cast=["homem", "e5", "senhora"])
    bub("bgrr", 0.1, m, 760, G - 1100, side=-1, s=0.8)
    sfx((0.1, "punch", 0.4), (0.4, "rise", 0.7))
    placa.at(m, 0, x=540)
    put("e5", m, 220, expr="worried")
    put("e1", m, 880, expr="worried", flip=-1)
    sh(m, B1[0], "avenida", (540, G - 700, 0.95), (540, G - 700, 1.02), cast=["e5", "e1"], props=["placa"])
    sfx((m + 0.1, "ui_error", 0.6))
    RULES.append(rule(0.05, B1[0], "SENTIR RAIVA É CONSIDERADO CRIME"))

    # ===================================================================== 2. anger makes you float (L1)
    t = B0[1]
    m1, m2, m3 = w(1, "se") - 0.05, w(1, "subia") - 0.05, w(1, "desaparecer") - 0.05
    put("e7", t, 540, expr="angry", shake=0.6, **FURY)
    A["e7"].at(t + 0.4, m1 - t - 0.4, y=G - 220, **FLOAT)
    fume(t + 0.2, 540, G - 560, m1 - t)
    sh(t, m1, "praca", (540, G - 460, 1.0), (540, G - 540, 1.05), cast=["e7"])
    ui(RA.medidor(t + 0.3, m1, "RAIVA", "ALTA", 0.5))
    sfx((t + 0.4, "rise", 0.6))
    put("e7", m1, 540, y=G - 260, expr="effort", **PLEAD)                    # trying to calm down...
    A["e7"].at(m1, m2 - m1, "lin", y=G - 520)
    sh(m1, m2, "praca", (540, G - 700, 1.0), (540, G - 900, 1.0), cast=["e7"], e="lin")
    bub("bajuda", m1 + 0.3, m2, 540, G - 1200, side=1, s=0.8)
    put("e7", m2, 540, y=G - 300, expr="worried", **FLOAT)                    # ...rising higher and higher
    A["e7"].at(m2, m3 - m2, "lin", y=G - 1100, s=0.7)
    sh(m2, m3, "sky", (540, G - 600, 0.9), (540, G - 1100, 0.9), cast=["e7"], e="lin")
    f.effect(m2, "speed", m3 - m2, x=540, y=G - 800, s=1.0)
    sfx((m2, "fiiiu", 0.5))
    put("e7", m3, 540, y=500, s=0.6, expr="shock", **FLOAT)
    A["e7"].at(m3, B1[1] - m3 - 0.3, y=500, s=0.05)
    gone(A["e7"], B1[1] - 0.3)
    f.effect(B1[1] - 0.35, "flash", 0.5, x=540, y=500, s=0.8)
    sh(m3, B1[1], "infinito", (540, 700, 0.9), (540, 600, 1.0), cast=["e7"])
    sfx((B1[1] - 0.35, "ui_maximize", 0.5))
    ui(tag(m3 + 0.05, B1[1], "O INFINITO"))
    RULES.append(rule(B0[1], m2, "TODA PESSOA QUE FICA COM RAIVA COMEÇA A FLUTUAR"))
    RULES.append(rule(m2, m3, "QUANTO MAIS IRRITADA A PESSOA FICA, MAIS ALTO ELA SOBE"))
    RULES.append(rule(m3, B1[1], "SE NÃO SE ACALMAR, SOBE ATÉ DESAPARECER NO INFINITO"))

    # ===================================================================== 3. everyone is super polite (L2)
    t = B0[2]
    m = w(2, "extremamente") - 0.05
    put("e5", t, 300, expr="happy", **WAVE)
    put("e1", t, 780, expr="happy", flip=-1, **WAVE)
    A["e5"].at(t + 0.4, 0.3, nod=12)
    A["e1"].at(t + 0.6, 0.3, nod=12)
    sh(t, m, "avenida", two(540, z=1.1), push(two(540, z=1.1), 1.05), cast=["e5", "e1"])
    bub("bobr", t + 0.1, m, 360, G - 820, side=1, s=0.7)
    put("senhora", m, 760, expr="joy", flip=-1, armL=60, elbL=-60, armR=60, elbR=-60)
    put("professora", m, 320, expr="joy", lean=20)
    sh(m, B1[2], "avenida", two(540, z=1.1), push(two(540, z=1.1), 1.05), cast=["senhora", "professora"])
    bub("bpf", m + 0.05, B1[2], 760, G - 820, side=-1, s=0.7)
    ui(tag(t + 0.05, B1[2], "SUPER EDUCADOS"))
    sfx((t + 0.2, "ui_pop", 0.3), (m + 0.1, "ui_pop", 0.3))

    # ===================================================================== 4. Beto's father (L3-L5)
    t = B0[3]
    put("pai", t, 540, expr="angry", **FISTS)
    fume(t + 0.4, 540, G - 760, B1[3] - t - 0.4, 0.7)
    sh(t, B1[3], "bairro", cl(540, "pai", 1.6), cl(540, "pai", 1.9), cast=["pai"])
    ui(tag(t + 0.05, B1[3], "O PAI DO BETO"))
    t = B0[4]
    m1, m2 = w(4, "começou") - 0.05, w(4, "nunca") - 0.05
    put("pai", t, 340, expr="angry", shake=0.8, **POINT)
    put("homem", t, 800, expr="worried", flip=-1, **PLEAD)
    pai.talk(t + 0.1, m1)
    sh(t, m1, "bairro", two(560, z=1.05), push(two(560, z=1.05), 1.05), cast=["pai", "homem"])
    bub("bgrr", t + 0.2, m1, 340, G - 920, side=1, s=0.8)
    sfx((t + 0.2, "punch", 0.3))
    put("pai", m1, 540, expr="angry", **FURY)
    pai.at(m1 + 0.2, m2 - m1 - 0.2, y=G - 360, **FLOAT)
    fume(m1, 540, G - 760, m2 - m1, 0.8)
    sh(m1, m2, "bairro", (540, G - 520, 1.0), (540, G - 700, 1.0), cast=["pai"])
    ui(RA.medidor(m1 + 0.1, B1[4], "RAIVA", "MÁX!", 1.0, maxed=True))
    sfx((m1 + 0.2, "rise", 0.7))
    put("pai", m2, 540, y=G - 380, expr="worried", armL=40, elbL=10, armR=40, elbR=10, legL=30, legR=-30)
    pai.at(m2, B1[4] - m2, "lin", y=G - 650)
    for k in range(3):                                                       # kicking to get down: nothing
        pai.at(m2 + 0.3 + k * 0.5, 0.25, legL=-30, legR=30)
        pai.at(m2 + 0.55 + k * 0.5, 0.25, legL=30, legR=-30)
    sh(m2, B1[4], "bairro", (540, G - 900, 1.0), (540, G - 1100, 1.0), cast=["pai"], e="lin")
    ui(tag(m2 + 0.05, B1[4], "NÃO CONSEGUIU DESCER"))
    t = B0[5]
    m = w(5, "acabou") - 0.05
    put("pai", t, 540, y=G - 400, expr="worried", **FLOAT)
    pai.at(t, m - t, "lin", y=G - 1300, s=0.6)
    f.effect(t, "speed", m - t, x=540, y=G - 900, s=1.0)
    sh(t, m, "sky", (540, G - 700, 0.9), (540, G - 1200, 0.9), cast=["pai"], e="lin")
    sfx((t, "fiiiu", 0.5))
    put("pai", m, 540, y=600, s=0.6, expr="shock", **FLOAT)
    pai.at(m, B1[5] - m - 0.3, y=500, s=0.05)
    gone(pai, B1[5] - 0.3)
    f.effect(B1[5] - 0.35, "flash", 0.5, x=540, y=500, s=0.8)
    sh(m, B1[5], "infinito", (540, 700, 0.9), (540, 600, 1.0), cast=["pai"])
    sfx((B1[5] - 0.35, "ui_maximize", 0.5))
    ui(pow_(B1[5] - 0.4, B1[5], "SUMIU!"))
    RULES.append(rule(B0[5], B1[5], "NINGUÉM SABE SE QUEM DESAPARECE CONSEGUE VOLTAR"))

    # ===================================================================== 5. fear of Beto (L6)
    t = B0[6]
    m = w(6, "porque") - 0.05
    put("beto", t, 540, expr="smile", lookx=0.0)
    sh(t, m, "avenida", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto"])
    ui(tag(t + 0.05, m, "MEDO DO BETO"))
    put("e5", m, 220, expr="shock", **POINT)
    put("senhora", m, 420, expr="worried")
    put("e1", m, 880, expr="shock", flip=-1, **dict(armL=95, elbL=0))
    put("beto", m, 1240, expr="sad", flip=-1)
    sh(m, B1[6], "avenida", two(540, z=1.05), push(two(540, z=1.05), 1.05), cast=["e5", "senhora", "e1"])
    bub("bfilho", m + 0.1, B1[6], 440, G - 860, side=1, s=0.7)
    ui(tag(w(6, "herdado"), B1[6], "HERDOU A RAIVA?"))
    sfx((m + 0.1, "ui_question", 0.5))

    # ===================================================================== 6-7. rejected (L7)
    t = B0[7]
    m1, m2 = w(7, "fechavam") - 0.05, w(7, "fingiam") - 0.05
    put("beto", t, 120, expr="smile", lookx=0.5, **WAVE)
    bt.walk(t, m1, 360)
    put("e5", t, 660, expr="shock", flip=-1)
    put("e3", t, 880, expr="shock", flip=-1)
    for n, x in (("e5", 660), ("e3", 880)):
        A[n].at(t + 0.6, 0, flip=1, expr="worried")
        A[n].walk(t + 0.6, m1, x + 700, kind="run")
    sh(t, m1, "avenida", (540, G - 430, 0.95), (560, G - 430, 1.0), cast=["beto", "e5", "e3"])
    steps(t + 0.6, m1, 0.12, 0.35)
    ui(tag(t + 0.05, m1, "ATRAVESSAVAM A RUA"))
    barr.at(m1, 0, x=600, close=0.0)
    put("desconhecido", m1, 600, y=G - 120, expr="shock")
    put("beto", m1, 160, expr="smile", lookx=0.6, **WAVE)
    barr.at(m1 + 0.4, 0.35, "out", close=1.0)
    gone(A["desconhecido"], m1 + 0.75)
    sh(m1, m2, "avenida", (440, G - 480, 1.0), (440, G - 480, 1.05), cast=["beto", "desconhecido"],
       props=["barr"])
    sfx((m1 + 0.7, "metal_heavy", 0.8))
    ui(pow_(m1 + 0.75, m2, "FECHADO!"))
    put("beto", m2, 300, expr="sad", lookx=0.6, **WAVE)
    put("e1", m2, 780, expr="smug", flip=1, lookx=0.6, looky=-0.4)
    sh(m2, B1[7], "avenida", two(540, z=1.1), push(two(540, z=1.1), 1.05), cast=["beto", "e1"])
    bub("bconheco", m2 + 0.2, B1[7], 780, G - 840, side=-1, s=0.7)
    sfx((m2 + 0.2, "ui_question", 0.4))

    # ===================================================================== 8. first anger (L8)
    t = B0[8]
    put("beto", t, 540, expr="angry", shake=0.4, **FURY)
    bt.at(t + 0.8, 0.8, y=G - 30)
    fume(t + 0.5, 540, G - 640, B1[8] - t - 0.5, 0.6)
    sh(t, B1[8], "avenida", cl(540, "beto", 1.8), cl(540, "beto", 2.1), cast=["beto"])
    ui(RA.medidor(t + 0.4, B1[8], "RAIVA", "x2", 0.25))
    sfx((t + 0.3, "punch_light", 0.4))

    # ===================================================================== 9. Letícia walks away (L9)
    t = B0[9]
    m = w(9, "mas") - 0.05
    put("beto", t, 300, expr="happy", lookx=0.6, **WAVE)
    put("leticia", t, 760, expr="neutral", flip=-1, lookx=-0.4)
    sh(t, m, "praca", two(540, z=1.1), push(two(540, z=1.1), 1.05), cast=["beto", "leticia"])
    bub("boi", t + 0.1, m, 320, G - 840, side=1, s=0.7)
    put("beto", m, 300, expr="sad", lookx=0.6, **PLEAD)
    put("leticia", m, 760, expr="smug", flip=1, lookx=0.6)
    let.walk(m + 0.2, B1[9], 1300)
    sh(m, B1[9], "praca", two(560, z=1.05), push(two(560, z=1.05), 1.05), cast=["beto", "leticia"])
    steps(m + 0.2, B1[9], 0.22, 0.3)
    ui(tag(m + 0.05, B1[9], "IGNORADO"))

    # ===================================================================== 10-11. Alfredo (L10-L11)
    t = B0[10]
    put("leticia", t, 200, expr="love", lookx=0.6)
    let.walk(t, B1[10] - 0.4, 400)
    put("alfredo", t, 780, expr="smug", flip=-1, **WAVE)
    f.effect(t + 0.8, "hearts", 1.4, x=420, y=G - 700, s=0.7)
    sh(t, B1[10], "praca", two(560, z=1.05), push(two(560, z=1.05), 1.05), cast=["leticia", "alfredo"])
    ui(tag(w(10, "alfredo"), B1[10], "ALFREDO"))
    t = B0[11]
    m = w(11, "todo") - 0.05
    put("alfredo", t, 540, expr="proud", **FISTS)
    f.effect(t + 0.1, "sparkle", 1.4, x=540, y=G - 620, s=1.0)
    sh(t, m, "avenida", cl(540, "alfredo", 1.7), cl(540, "alfredo", 1.9), cast=["alfredo"])
    ui(tag(t + 0.05, m, "O MAIS QUERIDO"))
    put("alfredo", m, 540, expr="proud", **WAVE)
    for n, x in (("e5", 140), ("senhora", 300), ("e1", 780), ("professora", 940)):
        put(n, m, x, y=G + 60, expr="love", flip=1 if x < 540 else -1, armL=150, armR=150)
        f.effect(m + 0.3, "hearts", 1.2, x=x, y=G - 560, s=0.5)
    sh(m, B1[11], "avenida", (540, G - 420, 0.95), (540, G - 420, 1.0),
       cast=["alfredo", "e5", "senhora", "e1", "professora"])
    sfx((m + 0.2, "laugh_crowd", 0.4))

    # ===================================================================== 12. tension (L12)
    t = B0[12]
    m = w(12, "mas") - 0.05
    put("beto", t, 540, expr="effort", **PLEAD)
    bt.at(t + 0.3, 0.5, squash=1.05)
    bt.at(t + 0.9, 0.5, squash=1.0)
    sh(t, m, "avenida", cl(540, "beto", 1.9), cl(540, "beto", 2.1), cast=["beto"])
    ui(tag(t + 0.05, m, "RESPIRA FUNDO..."))
    put("beto", m, 540, expr="angry", shake=0.3, **FURY)
    bt.at(m, B1[12] - m, y=G - 80)
    sh(m, B1[12], "avenida", (540, G - 120, 1.5), (540, G - 140, 1.6), cast=["beto"])
    ui(RA.medidor(m + 0.1, B1[12], "RAIVA", "x5", 0.55))
    sfx((m + 0.2, "rise", 0.4))

    # ===================================================================== 13. the kiss (L13)
    t = B0[13]
    m = w(13, "beijando") - 0.05
    put("beto", t, 540, y=G - 60, expr="neutral", lookx=0.6)
    bt.at(m - 0.4, 0.3, expr="shock")
    sh(t, m, "praca", cl(540, "beto", 1.8), cl(540, "beto", 2.0, y=G - 60), cast=["beto"])
    put("leticia", m, 390, expr="joy", lean=20, lookx=0.6)
    put("alfredo", m, 700, expr="joy", flip=-1, lean=20, lookx=-0.6)
    f.effect(m + 0.1, "hearts", B1[13] - m, x=540, y=G - 720, s=0.9)
    sh(m, B1[13], "praca", two(540, z=1.4), push(two(540, z=1.4), 1.05), cast=["leticia", "alfredo"])
    ui(pow_(m + 0.1, B1[13], "BEIJO!"))
    sfx((m + 0.1, "ui_pop", 0.5))

    # ===================================================================== 13b. out of his mind (L14-L15)
    t = B0[14]
    put("beto", t, 540, y=G - 80, expr="angry", shake=1.0, buff=0.3, **FURY)
    fume(t + 0.1, 540, G - 700, B1[14] - t, 1.0)
    f.shake(t + 0.1, 0.6, 16)
    sh(t, B1[14], "praca", cl(540, "beto", 2.0, y=G - 80), cl(540, "beto", 2.4, y=G - 80), cast=["beto"])
    ui(RA.medidor(t + 0.1, B1[14], "RAIVA", "MÁX!", 1.0, maxed=True))
    sfx((t + 0.1, "punch", 0.6), (t + 0.3, "rise", 0.6))
    t = B0[15]
    put("beto", t, 540, y=G - 40, expr="angry", shake=0.8, **FURY)
    bt.at(t, B1[15] - t, "lin", y=G - 300)
    f.effect(t + 0.2, "dust", 0.8, x=540, y=G + 40, s=1.2)
    sh(t, B1[15], "praca", (540, G - 80, 1.8), (540, G - 200, 1.6), cast=["beto"])
    ui(tag(t + 0.05, B1[15], "OS PÉS SAÍRAM DO CHÃO"))
    sfx((t + 0.1, "rise", 0.7))

    # ===================================================================== people shout (L16-L18)
    t = B0[16]
    for n, x in (("e5", 180), ("senhora", 420), ("e1", 680), ("professora", 920)):
        put(n, t, x, expr="shock", flip=1 if x < 540 else -1, armL=150, armR=150, looky=-0.6, shake=0.4)
    sh(t, B1[16], "praca", (540, G - 420, 0.95), (540, G - 420, 1.0), cast=["e5", "senhora", "e1", "professora"])
    t = B0[17]
    put("e5", t, 300, expr="shock", looky=-0.6, **ARMS_UP)
    put("senhora", t, 780, expr="cry", flip=-1, looky=-0.6, **ARMS_UP)
    A["e5"].talk(w(17), w(17, -1) + 0.4)
    sh(t, B1[17], "praca", two(540, z=1.1), push(two(540, z=1.1), 1.05), cast=["e5", "senhora"])
    bub("bcalma", t + 0.05, B1[17], 540, G - 840, side=1, s=0.85)
    t = B0[18]
    put("beto", t, 540, y=G - 320, expr="angry", shake=0.8, **FLOAT)
    bt.at(t, B1[18] - t, "lin", y=G - 700)
    fume(t, 540, G - 1000, B1[18] - t, 0.9)
    sh(t, B1[18], "praca", (540, G - 700, 0.9), (540, G - 900, 0.9), cast=["beto"], e="lin")
    ui(tag(t + 0.05, B1[18], "TARDE DEMAIS"))
    sfx((t + 0.1, "fiiiu", 0.5))

    # ===================================================================== 14. to the infinite (L19-L21)
    t = B0[19]
    put("beto", t, 540, y=G - 400, expr="angry", **ARMS_UP)
    bt.at(t, B1[19] - t, "lin", y=G - 1300)
    f.effect(t, "speed", B1[19] - t, x=540, y=G - 800, s=1.3)
    sh(t, B1[19], "avenida", (540, G - 700, 0.8), (540, G - 1500, 0.8), cast=["beto"], e="lin")
    ui(RA.medidor(t + 0.1, B1[19], "ALTURA", "100 M", 0.4))
    sfx((t, "whoosh", 0.6))
    t = B0[20]
    m1, m2, m3 = w(20, "atravessou") - 0.05, w(20, "passou") + 0.4, w(20, "continuou") - 0.05
    m2 = w(20, "estrelas") - 0.3
    put("beto", t, 540, y=G - 500, expr="angry", **ARMS_UP)
    bt.at(t, m1 - t, "lin", y=G - 1150)
    sh(t, m1, "city", (540, G - 950, 0.75), (540, G - 1000, 0.75), cast=["beto"], e="lin")
    ui(tag(t + 0.05, m1, "PRÉDIOS"), RA.medidor(t + 0.1, m1, "ALTURA", "1 KM", 0.6))
    put("beto", m1, 540, y=G - 300, expr="shock", **ARMS_UP)
    bt.at(m1, m2 - m1, "lin", y=G - 900)
    f.effect(m1, "speed", m2 - m1, x=540, y=G - 700, s=1.2)
    sh(m1, m2, "sky", (540, G - 500, 0.9), (540, G - 1100, 0.9), cast=["beto"], e="lin")
    ui(tag(m1 + 0.05, m2, "NUVENS"), RA.medidor(m1 + 0.1, m2, "ALTURA", "10 KM", 0.8))
    sfx((m1, "whoosh", 0.6))
    put("beto", m2, 540, y=G - 300, expr="shock", **FLOAT)
    bt.at(m2, B1[20] - m2, "lin", y=G - 900)
    f.effect(m2, "sparkle", B1[20] - m2, x=540, y=G - 700, s=1.4)
    sh(m2, B1[20], "space", (540, G - 500, 0.9), (540, G - 1100, 0.9), cast=["beto"], e="lin")
    ui(tag(m2 + 0.05, B1[20], "ESTRELAS"), RA.medidor(m2 + 0.1, B1[20], "ALTURA", "999999", 1.0, maxed=True))
    sfx((m2, "whoosh", 0.6), (m3, "rise", 0.5))
    t = B0[21]
    m = w(21, "no") - 0.05
    put("beto", t, 540, y=1100, s=0.8, expr="shock", **FLOAT)
    bt.at(t, m - t, y=700, s=0.4)
    bt.at(m, B1[21] - m - 0.4, y=500, s=0.04)
    gone(bt, B1[21] - 0.4)
    f.effect(B1[21] - 0.45, "flash", 0.6, x=540, y=500, s=1.0)
    sh(t, B1[21], "infinito", (540, 760, 0.85), (540, 600, 1.0), cast=["beto"])
    ui(pow_(B1[21] - 0.6, B1[21], "INFINITO!"))
    sfx((B1[21] - 0.45, "ui_maximize", 0.6))

    # ===================================================================== 15. Alfredo's last word (L22-L23)
    t = B0[22]
    m = w(22, "ainda") - 0.05
    put("leticia", t, 360, expr="worried", looky=-0.7, lookx=0.2)
    put("alfredo", t, 700, expr="neutral", flip=-1, looky=-0.7, lookx=-0.2, **FISTS)
    sh(t, m, "praca", two(540, z=1.1), push(two(540, z=1.1), 1.05), cast=["leticia", "alfredo"])
    put("alfredo", m, 540, expr="smug", looky=-0.6, **FISTS)
    sh(m, B1[22], "praca", cl(540, "alfredo", 1.7), cl(540, "alfredo", 1.9), cast=["alfredo"])
    t = B0[23]
    mid = (BLACK + END) / 2
    put("alfredo", t, 540, expr="smug", **SHRUG)
    alf.talk(w(23), w(23, -1) + 0.4)
    sh(t, BLACK, "praca", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.75), cast=["alfredo"])
    bub("bpelo", t + 0.05, BLACK, 540, G - 760, side=1, s=0.65)
    bub("bnao", w(23, "ele") - 0.1, BLACK, 540, G - 660, side=1, s=0.65)
    f.effect(BLACK, "sparkle", END - BLACK, x=540, y=600, s=0.6)
    sh(BLACK, mid, "infinito", (540, 640, 1.0), (540, 620, 1.1))
    sh(mid, END, "infinito", (540, 620, 1.3), (540, 600, 1.5))
    ui(pow_(BLACK + 0.1, END + 1, "ATÉ O INFINITO!"))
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


SECTIONS = [(0, "light"), (B0[3], "dark"), (B0[6], "soft"), (B0[10], "light"), (B0[12], "dark"),
            (B0[14], "epic"), (B0[22], "light")]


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
