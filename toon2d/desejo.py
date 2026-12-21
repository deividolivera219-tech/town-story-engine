"""'Desejo ao contrário', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice desejo && python -m toon2d.beto_voice desejo      word timings
python -m toon2d.desejo --check                                            check_*.jpg
python -m toon2d.desejo                                                    out.mp4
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
from . import pombo_art as PB
from . import troca_art as TA
from . import eleicao_art as EA
from . import gato_art as GA
from . import sofa_art as SO
from . import preso_art as PR
from . import velho_art as VA
from . import bonzinho_art as BZ
from . import clone_art as CA
from . import animais_art as AN
from . import sonho_art as SN  # noqa: F401
from . import poder_art as PO
from . import bonzinho_art as BZ2  # noqa: F401
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "desejo")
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




RED, NAVY, PURP = 0xE03131, 0x1B2A4A, 0x7048E8
TAGCOL = dict(BETO=RED, ALFREDO=NAVY)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}

    def put(n, t, x, y=G, s=1.0, **kw):
        kw.setdefault("hold", None)
        kw.setdefault("z", 0)
        A[n].at(t, 0, **dict(REST, x=x, y=y, s=s, **kw))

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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast) or PEOPLE, props=ALLP, e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto", z=2.3, y=G, s=1.0):
        return x, y - 410 * H[n] * s + 10, z / s

    def two(x, y=G, z=1.15):
        return x, y - 360, z

    def gone(n, t):
        A[n].at(t, 0, x=-3000)

    ROT = [f.prop("rot%d" % k, TA.rotulo, x=-3000, y=G, s=1.0, txt="", col=NAVY, a=1.0, z=950) for k in range(6)]
    P = dict(
        mirror=f.prop("mirror", TA.espelho, x=-3000, y=G, s=1.0, who="alfredo", ph=0.0, expr=0.0, z=-100),
        clock=f.prop("clock", TA.relogio, x=-3000, y=G - 900, s=1.0, txt="23:59", col=0xFF3B3B, z=-50),
        door=f.prop("door", TA.porta, x=-3000, y=G, s=1.0, lock=0.0, open=0.0, knock=0.0, z=-200),
        lustre=f.prop("lustre", TA.lustre, x=-3000, y=0, s=1.0, ph=0.0, z=-2000),
        rug=f.prop("rug", TA.tapete, x=-3000, y=G + 60, s=1.0, z=-2000),
        paint=f.prop("paint", TA.quadro, x=-3000, y=G - 800, s=1.0, z=-2000),
        bed=f.prop("bed", monstro.cama, x=-3000, y=G, s=1.0, feet=0.0, shake=0.0, z=-150),
        cat=f.prop("cat", GA.gato, x=-3000, y=G, s=1.0, flip=1, mouth=0.0, eyes=0.0, angry=0.0, run=0.0, ph=0.0,
                   tail=0.0, happy=0.0, fur=0.0, z=0),
        tv=f.prop("tv", SO.tv, x=-3000, y=G, s=1.0, ph=0.0, z=-100),
        mans=f.prop("mans", FA.mansao, x=-3000, y=G, s=1.0, z=-1500),
        table=f.prop("table", ES.mesa, x=-3000, y=G, s=1.0, z=200),
        zz=f.prop("zz", PR.zzz, x=-3000, y=G, s=1.0, ph=0.0, a=1.0, z=900),
        dog=f.prop("dog", PR.cachorro, x=-3000, y=G, s=1.0, wag=0.0, flip=1, z=0),
        urna=f.prop("urna", EA.urna, x=-3000, y=G, s=1.0, ph=0.0, z=100),
        chair=f.prop("chair", EA.cadeira, x=-3000, y=G, s=1.0, z=-300),
        dogh=f.prop("dogh", EA.casinha, x=-3000, y=G, s=1.0, z=-300),
        poca0=f.prop("poca0", EA.poca, x=-3000, y=G + 40, s=1.0, col=0xF783AC, z=-50),
        poca1=f.prop("poca1", EA.poca, x=-3000, y=G + 40, s=1.0, col=0xFFF3BF, z=-50),
        poca2=f.prop("poca2", EA.poca, x=-3000, y=G + 40, s=1.0, col=0x8CE99A, z=-50),
        broc=f.prop("broc", EA.brocolis, x=-3000, y=G - 500, s=1.0, ban=0.0, z=600),
        letters=f.prop("letters", EA.cartas, x=-3000, y=G, s=1.0, z=50),
        rex=f.prop("rex", AN.rex, x=-3000, y=G, s=1.0, flip=1, wag=0.0, pose="stand", face="happy", z=50),
        parrot=f.prop("parrot", AN.papagaio, x=-3000, y=G - 450, s=1.0, flip=1, ph=0.0, z=0),
        paws=f.prop("paws", AN.pegadas, x=-3000, y=G + 90, s=1.0, n=0.0, x2=900.0, z=-60),
        gate=f.prop("gate", AN.portao, x=-3000, y=G, s=1.0, locks=0.0, open=0.0, z=-250),
        wall=f.prop("wall", AN.muro, x=-3000, y=G, s=1.0, w=1400.0, h=420.0, z=-250),
        bowl=f.prop("bowl", AN.pote, x=-3000, y=G, s=1.0, z=40),
        cake=f.prop("cake", AN.bolo_osso, x=-3000, y=G, s=1.0, z=150),
        bife=f.prop("bife", AN.bife, x=-3000, y=G - 300, s=1.0, z=300),
        sofa=f.prop("sofa", maejoao.sofa, x=-3000, y=G, s=1.0, z=-200),
        vaso=f.prop("vaso", AN.vaso, x=-3000, y=G, s=1.0, broken=0.0, z=60),
        peixe=f.prop("peixe", AN.peixe, x=-3000, y=G - 400, s=1.0, ph=0.0, flip=1, z=80),
        colher=f.prop("colher", AN.colher, x=-3000, y=G - 300, s=1.0, z=300),
        btnR=f.prop("btnR", AN.botao, x=-3000, y=G, s=1.0, col=0xE03131, txt="1 MI", press=0.0, glow=0.0, z=100),
        btnB=f.prop("btnB", AN.botao, x=-3000, y=G, s=1.0, col=0x1C7ED6, txt="10 MI", press=0.0, glow=0.0, z=100),
        dourada=f.prop("dourada", AN.porta_cor, x=-3000, y=G, s=1.0, col=0xFAB005, open=0.0, txt="DOURADA", glow=0.0, z=-200),
        cinza=f.prop("cinza", AN.porta_cor, x=-3000, y=G, s=1.0, col=0x868E96, open=0.0, txt="CINZA", glow=0.0, z=-200),
        bone=f.prop("bone", AN.bone, x=-3000, y=G, s=1.0, rot=0.0, z=500),
        pool=f.prop("pool", AN.piscina, x=-3000, y=G, s=1.0, ph=0.0, z=-100),
        bolo=f.prop("bolo", PO.bolo13, x=-3000, y=G, s=1.0, lit=1.0, ph=0.0, z=150),
        T0=f.prop("T0", AN.testa, x=-3000, y=G, s=1.0, txt="", a=1.0, z=600),
        T1=f.prop("T1", AN.testa, x=-3000, y=G, s=1.0, txt="", a=1.0, z=600),
        notas=f.prop("notas", AN.notas, x=-3000, y=G + 40, s=1.0, n=0.0, ph=0.0, z=350),
    )
    BAL = {}
    ALLP = ["rot%d" % k for k in range(6)] + list(P)

    def bal(key, txt):
        BAL[key] = f.prop(key, PI.balao(txt), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
        ALLP.append(key)

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    def lab(k, t, txt, x, n="beto", y=G, s=1.0, top=None):
        """Name tag k over actor n (standing at x, y, size s) from t: whose mind is in that body."""
        top = top if top is not None else y - 525 * H[n] * s - 25
        ROT[k].at(t, 0, x=x, y=top, s=s, txt=txt, col=TAGCOL.get(txt, PURP))
        ROT[k].at(t, 0, s=0.2 * s)
        ROT[k].at(t + 0.01, 0.3, "back", s=s)

    def labto(k, t0, t1, x1, e="lin"):
        ROT[k].at(t0, t1 - t0, e, x=x1)

    def clear(t):
        for n in PEOPLE:
            gone(n, t)
        for p_ in ROT + list(P.values()):
            p_.at(t, 0, x=-3000)

    def swap(t, xs):
        """The body-swap flash at the given x positions."""
        for x in xs:
            f.effect(t, "zap", 0.6, x=x, y=G - 500, s=1.2)
            f.effect(t + 0.05, "puf", 0.6, x=x, y=G - 300, s=1.0)
        f.shake(t, 0.35, 14)
        sfx((t, "zap", 0.6), (t + 0.05, "whoosh", 0.4))

    def zzz(t0, t1, x, y):
        P["zz"].at(t0, 0, x=x, y=y, ph=0.0, a=1.0)
        P["zz"].at(t0, t1 - t0, "lin", ph=(t1 - t0) * 1.2)

    bal("brico", "QUERO SER RICO!")
    bal("balto", "QUERO SER ALTO!")
    bal("brica", "QUERO FICAR RICA!")
    bal("bazar", "QUERO SER O MAIS AZARADO!")
    bal("bfeio", "QUERO SER O MAIS FEIO!")
    RULES = []
    TOP = (540, G - 495, 1.0)
    P["bolo"].at(0, END, "lin", ph=END)

    def puf(t, x, y=G, s=1.0):
        f.effect(t - 0.05, "puf", 0.5, x=x, y=y - 250 * s, s=0.3 + 0.6 * s)
        f.effect(t, "sparkle", 0.6, x=x, y=y - 400 * s, s=0.9)
        sfx((t - 0.05, "ui_pop", 0.6), (t, "whoosh", 0.4))

    # ===================================================================== 1. hook: birthday wishes come true... backwards (L0)
    t = 0.0
    tv = w(0, "contrário") - 0.1
    clear(t)
    P["bolo"].at(t, 0, x=700, y=G, s=0.8, lit=1.0)
    put("e3", t, 360, expr="joy", **ARMS_UP)
    A["e3"].at(0.2, 0.15, "back", jump=0.3)
    A["e3"].at(0.45, 0.2, jump=0.0)
    f.effect(0.05, "confetti", tv, x=540, y=G - 1000, s=1.3)
    P["bolo"].at(w(0, "verdade"), 0, lit=0.0)
    gone("e3", tv)
    put("pobre", tv, 360, expr="cry")
    puf(tv, 360)
    f.shake(tv, 0.35, 14)
    sh(t, B1[0], "party", two(520, z=1.0), two(520, z=1.08), cast=["e3", "pobre"])
    bub("brico", 0.3, w(0, "verdade"), 380, 560, side=1)
    ui(pow_(tv, B1[0], "AO CONTRÁRIO!"))
    RULES.append(rule(0.05, B1[0], "TODO DESEJO VIRA O CONTRÁRIO"))
    sfx((0.05, "ding", 0.5), (tv, "deflate", 0.6))

    # ===================================================================== 2. Lucas wished to be tall: ant-sized (L1)
    t = B0[1]
    tf = w(1, "ficou") - 0.05
    clear(t)
    put("lucas", t, 540, expr="joy", **ARMS_UP)
    sh(t, tf, "party", cl(540, "lucas", 1.3), cl(540, "lucas", 1.4), cast=["lucas"])
    bub("balto", t + 0.1, tf, 540, 520)
    lab(0, t + 0.05, "LUCAS", 540, n="lucas")
    ROT[0].at(tf, 0, x=-3000)
    A["lucas"].at(tf, 0, s=1.0)
    A["lucas"].at(tf + 0.05, 0.4, "back", s=0.1, expr="shock")
    puf(tf, 540, s=0.4)
    sh(tf, B1[1], "party", (540, G - 120, 2.2), (540, G - 120, 2.4), cast=["lucas"])
    ui(tag(tf + 0.2, B1[1], "TAMANHO DE FORMIGA"))
    sfx((tf + 0.1, "deflate", 0.6))

    # ===================================================================== 3. the neighbour wished to be rich: woke up owing a million (L2)
    t = B0[2]
    ta = w(2, "acordou") - 0.05
    clear(t)
    put("senhora", t, 540, expr="joy", **ARMS_UP)
    sh(t, ta, "sala_casa", cl(540, "senhora", 1.3), cl(540, "senhora", 1.4), cast=["senhora"])
    bub("brica", t + 0.1, ta, 540, 520)
    lab(0, t + 0.05, "VIZINHA", 540, n="senhora")
    ROT[0].at(ta, 0, x=-3000)
    put("senhora", ta, 360, expr="shock", **ARMS_UP)
    put("empresario", ta, 800, expr="angry", flip=-1, **POINT)
    f.shake(ta + 0.2, 0.3, 12)
    sh(ta, B1[2], "sala_casa", two(560, z=1.05), two(560, z=1.12), cast=["senhora", "empresario"])
    ui(pow_(w(2, "devendo"), B1[2], "DEVE 1 MILHÃO!"))
    sfx((w(2, "devendo"), "ui_error", 0.6))

    # ===================================================================== 4. then came Beto's birthday (L3)
    t = B0[3]
    clear(t)
    P["bolo"].at(t, 0, x=720, y=G, s=0.8, lit=1.0)
    put("beto", t, 360, expr="joy", **ARMS_UP)
    A["beto"].at(t + 0.2, 0.15, "back", jump=0.3)
    A["beto"].at(t + 0.45, 0.2, jump=0.0)
    put("e1", t, 120, expr="joy", **ARMS_UP)
    put("e2", t, 980, expr="joy", flip=-1, **ARMS_UP)
    f.effect(t + 0.05, "confetti", B1[3] - t, x=540, y=G - 1000, s=1.3)
    sh(t, B1[3], "party", two(540, z=0.95), two(540, z=1.02), cast=["beto", "e1", "e2"])
    lab(0, t + 0.05, "BETO", 360)
    sfx((t + 0.1, "ding", 0.5))

    # ===================================================================== 5. he looked at the cake, thought hard... (L4)
    t = B0[4]
    m = w(4, "pensou") - 0.05
    clear(t)
    P["bolo"].at(t, 0, x=700, y=G, s=0.9, lit=1.0)
    put("beto", t, 380, expr="neutral", lookx=0.8)
    A["beto"].at(m, 0.2, expr="smug", lookx=0.0, armR=125, elbR=150)
    f.effect(m, "quest", B1[4] - m, x=380, y=G - 640, s=1.0)
    sh(t, m, "party", (650, G - 300, 1.6), (650, G - 300, 1.7), cast=["beto"])
    sh(m, B1[4], "party", cl(380, "beto", 1.4), cl(380, "beto", 1.55), cast=["beto"])
    sfx((m, "ui_question", 0.5))

    # ===================================================================== 6. "I want to be the unluckiest boy in the world" (L5)
    t = B0[5]
    tb = w(5, "mundo") + 0.2
    clear(t)
    P["bolo"].at(t, 0, x=700, y=G, s=0.9, lit=1.0)
    put("beto", t, 420, expr="smug", lean=10)
    P["bolo"].at(tb, 0, lit=0.0)
    A["beto"].at(tb - 0.2, 0.2, expr="effort", lean=18)
    sh(t, B1[5], "party", two(560, z=1.15), two(560, z=1.25), cast=["beto"])
    bub("bazar", t + 0.1, tb, 560, 560)
    sfx((tb, "whoosh", 0.5))

    # ===================================================================== 7. money rained in the backyard (L6)
    t = B0[6]
    tc = w(6, "choveu") - 0.05
    clear(t)
    put("beto", t, 540, expr="shock", **ARMS_UP)
    A["beto"].at(tc + 0.4, 0.2, expr="joy")
    P["notas"].at(t, 0, x=540, y=G + 60, s=1.0, n=0.0, ph=0.0)
    P["notas"].at(tc, B1[6] - tc, "lin", n=1.0, ph=B1[6] - tc)
    f.effect(tc, "coins", B1[6] - tc, x=540, y=G - 900, s=1.3)
    sh(t, B1[6], "garden", two(540, z=1.0), two(540, z=1.08), cast=["beto"])
    ui(tag(tc, B1[6], "CHOVEU DINHEIRO!"))
    sfx((tc, "ding", 0.6), (tc + 0.2, "plate", 0.3))

    # ===================================================================== 8. a ten on the test, and the school on holiday forever (L7)
    t = B0[7]
    m = w(7, "escola") - 0.15
    clear(t)
    put("beto", t, 540, expr="proud", **ARMS_UP)
    put("professora", t, 860, expr="shock", flip=-1)
    sh(t, m, "classroom", two(640, z=1.05), two(640, z=1.12), cast=["beto", "professora"])
    ui(pow_(w(7, "dez"), m, "NOTA 10!"))
    for n, x, fl in (("beto", 320, 1), ("e1", 120, 1), ("e2", 760, -1), ("e4", 960, -1)):
        put(n, m, x, expr="joy", flip=fl, **ARMS_UP)
        A[n].at(m + 0.2, 0.15, "back", jump=0.3)
        A[n].at(m + 0.45, 0.2, jump=0.0)
    gone("professora", m)
    f.effect(m, "confetti", B1[7] - m, x=540, y=G - 1000, s=1.3)
    sh(m, B1[7], "escola", two(540, z=0.95), two(540, z=1.02), cast=["beto", "e1", "e2", "e4"])
    ui(tag(w(7, "férias"), B1[7], "FÉRIAS PRA SEMPRE!"))
    sfx((w(7, "dez"), "ding", 0.6), (m + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 9. Alfredo copied: "I want to be the ugliest in the world!" (L8)
    t = B0[8]
    m = w(8, "eu") - 0.1
    tb = w(8, "mundo") + 0.3
    clear(t)
    P["bolo"].at(t, 0, x=720, y=G, s=0.8, lit=1.0)
    put("alfredo", t, 380, expr="smug", lookx=0.6, **FISTS)
    sh(t, m, "party", two(540, z=1.05), two(540, z=1.12), cast=["alfredo"])
    lab(1, t + 0.05, "ALFREDO", 380, n="alfredo")
    ROT[1].at(m, 0, x=-3000)
    A["alfredo"].at(m, 0, lean=15, expr="effort")
    P["bolo"].at(tb, 0, lit=0.0)
    sh(m, B1[8], "party", cl(430, "alfredo", 1.3), cl(430, "alfredo", 1.4), cast=["alfredo"])
    bub("bfeio", m + 0.05, B1[8], 540, 540)
    sfx((tb, "whoosh", 0.5))

    # ===================================================================== 10. nothing happened. he already was (L9)
    t = B0[9]
    m = w(9, "ele") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="neutral", lookx=-0.5)
    A["alfredo"].at(t + 0.6, 0.3, lookx=0.5)
    f.effect(t + 0.2, "dust", 0.8, x=540, y=G - 100, s=1.0)
    sh(t, m, "party", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.5), cast=["alfredo"])
    put("alfredo", m, 540, expr="angry", **FISTS)
    put("e1", m, 180, expr="joy", **POINT)
    put("e2", m, 900, expr="joy", flip=-1, **POINT)
    f.shake(m + 0.1, 0.3, 10)
    sh(m, B1[9], "party", two(540, z=1.0), two(540, z=1.06), cast=["alfredo", "e1", "e2"])
    ui(tag(t + 0.2, m, "NADA ACONTECEU..."), pow_(m, B1[9], "ELE JÁ ERA!"))
    sfx((m, "laugh_crowd", 0.5), (m, "boom", 0.4))

    # ===================================================================== 11. what would you wish for? comment (L10)
    t = B0[10]
    tc = w(10, "comenta")
    clear(t)
    P["bolo"].at(t, 0, x=540, y=G, s=1.1, lit=1.0)
    sh(t, END, "party", TOP, push(TOP, 1.06), cast=[])
    ui(tag(t + 0.1, tc, "O QUE VOCÊ PEDIRIA?"), tag(tc, BLACK, "COMENTA AÍ!"))
    sfx((t + 0.1, "ui_question", 0.5), (tc, "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="O QUE VOCÊ PEDIRIA?")))
    sfx((BLACK + 0.3, "whoosh", 0.5))
    for r in RULES:
        ui(r)
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0,"light"),(B0[3],"light"),(B0[6],"epic"),(B0[8],"light")]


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
