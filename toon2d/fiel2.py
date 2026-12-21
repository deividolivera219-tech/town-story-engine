"""'Eu sou fiel', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice fiel2 && python -m toon2d.beto_voice fiel2      word timings
python -m toon2d.fiel2 --check                                            check_*.jpg
python -m toon2d.fiel2                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "fiel2")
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
TAGCOL = dict(BETO=RED, ALFREDO=NAVY, BRUNA=0x9B5DE5)


def build():
    import copy
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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
        T0=f.prop("T0", AN.testa, x=-3000, y=G, s=1.0, txt="", a=1.0, z=960),
        T1=f.prop("T1", AN.testa, x=-3000, y=G, s=1.0, txt="", a=1.0, z=960),
        heart=f.prop("heart", AN.coracao, x=-3000, y=G - 900, s=1.0, split=0.0, z=900),
        chin=f.prop("chin", QA.chinelo, x=-3000, y=G, s=1.0, rot=0.0, z=50),
        chin2=f.prop("chin2", QA.chinelo, x=-3000, y=G, s=1.0, rot=0.0, z=50),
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

    from . import scenes2 as S2
    bal("btrai", "TRAI ELA, BETO!")
    bal("bsaber", "ELA NUNCA VAI SABER!")
    bal("bbaile", "BORA PRO BAILE!")
    bal("bvo", "VOU DORMIR NA VÓ!")
    bal("bjantar", "BORA JANTAR LÁ EM CASA!")
    bal("bok", "TUDO BEM, BETO.")
    bal("bsair", "EU JÁ IA SAIR MESMO.")
    bal("bconvite", "QUER SAIR COMIGO?")
    bal("birma", "COM A MINHA IRMÃ?!")
    bal("bpresta", "VOCÊ NÃO PRESTA!")
    bal("bcalma", "CALMA, ALFREDO.")
    RULES = []
    RING = dict(hold=QA.anel, **HOLD)
    PHONE = dict(hold=BZ.celular, **HOLD)
    FLOW = dict(hold=BZ.buque, **HOLD)
    PIZZA = dict(hold=lambda c, x, y: S2.pizza_slice(c, x, y, 0.9), **HOLD)
    CROSS = dict(armL=60, elbL=-120, armR=60, elbR=-120)

    def dance(n, t0, t1, k=0.35):
        j = 0
        while t0 + k * j < t1:
            A[n].at(t0 + k * j, 0.15, armL=150 if j % 2 else 110, armR=110 if j % 2 else 150, lean=8 if j % 2 else -8)
            j += 1

    # ===================================================================== 0. hook: in this town everyone has cheated (L0)
    t = 0.0
    tt = w(0, "traiu") - 0.05
    clear(t)
    put("e3", t, 330, expr="love", lean=6, armR=60, elbR=40)
    put("e5", t, 560, expr="love", flip=-1, lean=-6, armL=60, elbL=40)
    put("e4", t, 1250, expr="happy", flip=-1)
    A["e4"].at(0.1, tt - 0.2, "out", x=860)
    A["e4"].at(tt, 0.15, expr="angry", **POINT)
    A["e3"].at(tt + 0.1, 0.15, expr="shock", **ARMS_UP)
    A["e5"].at(tt + 0.1, 0.15, expr="shock", **ARMS_UP)
    P["heart"].at(t, 0, x=860, y=G - 820, s=0.5, split=0.0)
    P["heart"].at(tt, 0.3, "back", split=1.0)
    f.effect(0.05, "hearts", tt, x=440, y=G - 650, s=1.0)
    f.shake(tt, 0.35, 14)
    sh(t, B1[0], "praca", two(600, z=1.0), two(600, z=1.07), cast=["e3", "e5", "e4"])
    ui(pow_(tt, B1[0], "TRAIU!"))
    RULES.append(rule(0.05, B1[0], "TODO MUNDO JÁ TRAIU"))
    sfx((tt, "boom", 0.6), (tt + 0.1, "ui_error", 0.5))

    # ===================================================================== 1. except me (L1)
    t = B0[1]
    tm = w(1, "moleque") - 0.1
    clear(t)
    put("beto", t, 540, expr="proud", **FISTS)
    A["beto"].at(tm, 0.15, "back", jump=0.25, expr="smug")
    A["beto"].at(tm + 0.25, 0.2, jump=0.0)
    f.effect(t + 0.1, "shine", B1[1] - t, x=540, y=G - 500, s=1.2)
    sh(t, B1[1], "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(t + 0.1, tm, "MENOS EU"), pow_(tm, B1[1], "NÃO SOU MOLEQUE!"))
    sfx((t + 0.1, "ding", 0.5), (tm, "ui_pop", 0.6))

    # ===================================================================== 2. I'm Beto, dating Letícia 3 years (L2)
    t = B0[2]
    clear(t)
    put("beto", t, 400, expr="love", lean=5, armR=50, elbR=30)
    put("leticia", t, 670, expr="love", flip=-1, lean=-5, armL=50, elbL=30)
    P["heart"].at(t, 0, x=535, y=G - 930, s=0.1, split=0.0)
    P["heart"].at(t + 0.1, 0.4, "back", s=0.45)
    f.effect(t + 0.2, "hearts", B1[2] - t, x=535, y=G - 600, s=1.0)
    sh(t, B1[2], "praca", two(540, z=1.2), two(540, z=1.28), cast=["beto", "leticia"])
    lab(0, w(2, "beto"), "BETO", 400)
    lab(1, w(2, "letícia"), "LETÍCIA", 670, n="leticia")
    ui(tag(w(2, "três"), B1[2], "3 ANOS JUNTOS"))
    sfx((t + 0.1, "ding", 0.5))

    # ===================================================================== 3. Alfredo in my ear: "cheat on her!" (L3)
    t = B0[3]
    m = w(3, "vivia") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    sh(t, m, "praca", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    lab(1, w(3, "alfredo"), "ALFREDO", 540, n="alfredo")
    ui(tag(w(3, "melhor"), m, "MELHOR AMIGO"))
    ROT[1].at(m, 0, x=-3000)
    put("beto", m, 380, expr="neutral")
    put("alfredo", m, 610, expr="smug", flip=-1, lean=-14, armL=120, elbL=130)
    A["beto"].at(w(3, "trai"), 0.2, expr="worried")
    A["beto"].at(w(3, 12), 0.2, expr="angry")
    sh(m, B1[3], "praca", two(480, z=1.25), two(480, z=1.32), cast=["beto", "alfredo"])
    bub("btrai", w(3, "trai"), w(3, 12) - 0.05, 700, 560, side=-1)
    bub("bsaber", w(3, 12), B1[3], 700, 560, side=-1)
    sfx((w(3, "trai"), "ui_pop", 0.5), (w(3, 12), "ui_pop", 0.5))

    # ===================================================================== 4. every friday the dance / "I'm faithful" (L4)
    t = B0[4]
    m = w(4, 7) - 0.1
    tf = w(4, 15) - 0.05
    clear(t)
    for n, x, fl in (("alfredo", 540, 1), ("e1", 200, 1), ("e2", 880, -1)):
        put(n, t, x, expr="joy", flip=fl, **ARMS_UP)
        dance(n, t, m)
    f.effect(t + 0.1, "confetti", m - t, x=540, y=G - 1000, s=1.3)
    sh(t, m, "party", two(540, z=1.0), two(540, z=1.07), cast=["alfredo", "e1", "e2"])
    bub("bbaile", t + 0.1, m, 540, 540)
    ui(tag(t + 0.1, m, "TODA SEXTA"))
    sfx((t + 0.1, "laugh_crowd", 0.3))
    clear(m)
    put("beto", m, 380, expr="neutral", **FISTS)
    put("alfredo", m, 760, expr="smug", flip=-1, **PLEAD)
    A["beto"].at(tf, 0.2, expr="proud")
    A["alfredo"].at(tf + 0.3, 0.2, expr="sad", **SHRUG)
    sh(m, tf, "praca", two(560, z=1.15), two(560, z=1.22), cast=["beto", "alfredo"])
    f.effect(tf, "shine", B1[4] - tf, x=380, y=G - 450, s=1.2)
    sh(tf, B1[4], "praca", cl(380, "beto", 1.4), cl(380, "beto", 1.55), cast=["beto", "alfredo"])
    ui(tag(m + 0.1, tf, "SEMPRE A MESMA RESPOSTA"), pow_(tf, B1[4], "EU SOU FIEL."))
    sfx((tf, "ding", 0.6))

    # ===================================================================== 5. Letícia vanished every friday: grandma's (L5)
    t = B0[5]
    ts = w(5, "sumia") - 0.05
    m = w(5, 10) - 0.1
    clear(t)
    put("leticia", t, 300, expr="smile", flip=-1)
    A["leticia"].at(t + 0.1, ts - t - 0.1, "lin", x=640)
    A["leticia"].at(ts, 0, x=-3000)
    f.effect(ts, "puf", 0.6, x=640, y=G - 300, s=1.2)
    sh(t, m, "bairro_noite", two(540, z=1.05), two(540, z=1.12), cast=["leticia"])
    ui(tag(w(5, "toda"), m, "TODA SEXTA"))
    sfx((ts, "whoosh", 0.5))
    clear(m)
    P["door"].at(m, 0, x=760, y=G, s=1.0, lock=0.0, open=1.0, knock=0.0)
    put("leticia", m, 460, expr="happy", **dict(armR=150, elbR=30))
    for j in range(5):
        A["leticia"].at(m + 0.3 * j, 0.15, elbR=30 if j % 2 else 70)
    sh(m, B1[5], "house_simple", two(540, z=1.15), two(540, z=1.22), cast=["leticia"])
    bub("bvo", m + 0.1, B1[5], 560, 560)
    ui(tag(w(5, "casa"), B1[5], "CASA DA AVÓ"))
    sfx((m + 0.1, "ui_pop", 0.5))

    # ===================================================================== 6. Alfredo came back smelling of perfume (L6)
    t = B0[6]
    tc = w(6, "cheiro") - 0.1
    tl = w(6, 12) - 0.1
    clear(t)
    put("alfredo", t, 1200, expr="smug", flip=-1)
    A["alfredo"].at(t + 0.1, tc - t - 0.3, "out", x=600)
    put("beto", t, 300, expr="neutral")
    sh(t, tc, "bairro_noite", two(480, z=1.05), two(480, z=1.1), cast=["alfredo", "beto"])
    put("beto", tc, 380, expr="worried", lean=10, lookx=0.8)
    put("alfredo", tc, 650, expr="smug", flip=-1)
    f.effect(tc, "glow", tl - tc, x=650, y=G - 450, s=1.1)
    f.effect(tc, "sparkle", tl - tc, x=650, y=G - 450, s=1.0)
    sh(tc, tl, "bairro_noite", two(520, z=1.3), two(520, z=1.38), cast=["alfredo", "beto"])
    ui(tag(tc + 0.1, tl, "CHEIRO DE PERFUME"))
    sfx((tc, "whoosh", 0.4))
    clear(tl)
    put("leticia", tl, 540, expr="smile")
    f.effect(tl, "glow", B1[6] - tl, x=540, y=G - 450, s=1.1)
    f.effect(tl, "sparkle", B1[6] - tl, x=540, y=G - 450, s=1.0)
    sh(tl, B1[6], "praca", cl(540, "leticia", 1.4), cl(540, "leticia", 1.5), cast=["leticia"])
    ui(tag(tl + 0.1, B1[6], "PARECIDO..."))
    sfx((tl, "ui_pop", 0.4))

    # ===================================================================== 7. I didn't care: famous perfume (L7)
    t = B0[7]
    m = w(7, "deve") - 0.1
    clear(t)
    put("beto", t, 540, expr="smile", **SHRUG)
    sh(t, m, "sala_casa", two(540, z=1.15), two(540, z=1.22), cast=["beto"])
    ui(tag(t + 0.1, m, "NEM LIGUEI"))
    put("beto", m, 540, expr="happy", **dict(armR=150, elbR=30))
    f.effect(m, "sparkle", B1[7] - m, x=540, y=G - 500, s=1.0)
    sh(m, B1[7], "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(w(7, "perfume"), B1[7], "PERFUME FAMOSO"))
    sfx((m, "ding", 0.4))

    # ===================================================================== 8. dinner at Alfredo's: his sister Bruna (L8)
    t = B0[8]
    m = w(8, 11) - 0.1
    ti = w(8, "irmã") - 0.1
    clear(t)
    put("alfredo", t, 640, expr="happy", flip=-1, **dict(armL=150, elbL=30))
    put("beto", t, 380, expr="smile")
    for j in range(4):
        A["alfredo"].at(t + 0.3 * j, 0.15, elbL=30 if j % 2 else 70)
    sh(t, m, "praca", two(510, z=1.2), two(510, z=1.27), cast=["alfredo", "beto"])
    bub("bjantar", t + 0.1, m, 700, 560, side=-1)
    ui(tag(w(8, "jantar"), m, "JANTAR NA CASA DELE"))
    clear(m)
    P["table"].at(m, 0, x=540, y=G, s=1.0)
    put("beto", m, 330, expr="happy")
    put("alfredo", m, 750, expr="happy", flip=-1)
    sh(m, ti, "sala_casa", two(540, z=1.05), two(540, z=1.1), cast=["beto", "alfredo"])
    put("bruna", ti, 540, expr="smile", z=-20)
    A["beto"].at(ti + 0.2, 0.2, expr="love")
    f.effect(ti + 0.2, "hearts", B1[8] - ti, x=330, y=G - 650, s=0.9)
    sh(ti, B1[8], "sala_casa", two(500, z=1.15), two(500, z=1.22), cast=["beto", "alfredo", "bruna"])
    lab(2, w(8, "bruna"), "BRUNA", 540, n="bruna")
    ui(tag(ti + 0.1, B1[8], "A IRMÃ DELE"))
    sfx((ti + 0.2, "ding", 0.6))

    # ===================================================================== 9. Bruna laughed at all my jokes (L9)
    t = B0[9]
    m = w(9, "até") - 0.1
    clear(t)
    put("beto", t, 360, expr="happy", **POINT)
    put("bruna", t, 700, expr="joy", flip=-1)
    for j in range(8):
        A["bruna"].at(t + 0.25 * j, 0.12, jump=0.08 if j % 2 else 0.0, lean=-6 if j % 2 else 0)
    f.effect(t + 0.2, "stars", m - t, x=700, y=G - 650, s=0.8)
    sh(t, m, "sala_casa", two(530, z=1.2), two(530, z=1.28), cast=["beto", "bruna"])
    ui(tag(t + 0.1, m, "RIA DE TUDO"))
    sfx((t + 0.2, "laugh_crowd", 0.35))
    put("beto", m, 540, expr="smug", **SHRUG)
    sh(m, B1[9], "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(m + 0.1, B1[9], "ATÉ DAS RUINS"))
    sfx((m + 0.1, "ui_pop", 0.4))

    # ===================================================================== 10. pizza, no dance, prettiest smile (L10)
    t = B0[10]
    tb = w(10, "odiava") - 0.1
    ts = w(10, "sorriso") - 0.1
    clear(t)
    put("bruna", t, 540, expr="joy", **PIZZA)
    sh(t, tb, "kitchen", cl(540, "bruna", 1.4), cl(540, "bruna", 1.5), cast=["bruna"])
    ui(tag(t + 0.1, tb, "PIZZA"))
    sfx((t + 0.1, "ding", 0.4))
    put("bruna", tb, 540, expr="angry", **CROSS)
    for n, x in (("e1", 200), ("e2", 880)):
        put(n, tb, x, expr="joy", **ARMS_UP)
        dance(n, tb, ts)
    sh(tb, ts, "party", two(540, z=1.05), two(540, z=1.12), cast=["bruna", "e1", "e2"])
    ui(tag(tb + 0.1, ts, "BAILE? NÃO!"))
    sfx((tb + 0.1, "ui_error", 0.4))
    clear(ts)
    put("bruna", ts, 540, expr="joy")
    f.effect(ts, "shine", B1[10] - ts, x=540, y=G - 520, s=1.2)
    f.effect(ts, "sparkle", B1[10] - ts, x=540, y=G - 500, s=1.0)
    sh(ts, B1[10], "praca", cl(540, "bruna", 1.4), cl(540, "bruna", 1.55), cast=["bruna"])
    ui(tag(ts + 0.1, B1[10], "O SORRISO MAIS BONITO"))
    sfx((ts, "ding", 0.6))

    # ===================================================================== 11. we talked every day on the phone (L11)
    t = B0[11]
    m = w(11, 9) - 0.1
    clear(t)
    put("beto", t, 540, expr="happy", **PHONE)
    sh(t, m, "quarto", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    ui(tag(t + 0.1, m, "TODO DIA"))
    sfx((t + 0.1, "ui_pop", 0.5))
    put("beto", m, 540, expr="love", **PHONE)
    sh(m, B1[11], "quarto", two(540, z=1.1), two(540, z=1.18), cast=["beto"])
    ui(BZ.chat(m, B1[11], "BRUNA", [("Bom dia, Beto!", m + 0.1, -1), ("AUDIO  0:12", w(11, "áudio"), -1),
                                    ("Bom dia, Bruna!", w(11, "respondia"), 1)]))
    sfx((m + 0.1, "ui_pop", 0.5), (w(11, "áudio"), "ui_pop", 0.5), (w(11, "respondia"), "ui_pop", 0.5))

    # ===================================================================== 12. I thought about her all day (L12)
    t = B0[12]
    m = w(12, 4) - 0.1
    clear(t)
    put("beto", t, 540, expr="shock")
    sh(t, m, "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(t + 0.1, m, "EU PERCEBI..."))
    sfx((t + 0.1, "boom", 0.4))
    put("beto", m, 540, expr="love")
    put("bruna", m, 540, y=G - 800, s=0.5, expr="joy")
    f.effect(m, "hearts", B1[12] - m, x=540, y=G - 700, s=1.0)
    P["clock"].at(m, 0, x=860, y=G - 820, s=0.7, txt="08:00")
    P["clock"].at(m + 0.8, 0, txt="13:00")
    P["clock"].at(m + 1.6, 0, txt="22:00")
    sh(m, B1[12], "praca", two(560, z=1.0), two(560, z=1.07), cast=["beto", "bruna"])
    ui(tag(m + 0.1, B1[12], "O DIA INTEIRO"))

    # ===================================================================== 13. but I'm faithful: the right thing (L13)
    t = B0[13]
    m = w(13, "então") - 0.1
    clear(t)
    put("beto", t, 540, expr="proud", **FISTS)
    f.effect(t + 0.05, "shine", m - t, x=540, y=G - 500, s=1.2)
    sh(t, m, "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(pow_(t + 0.1, m, "EU SOU FIEL."))
    sfx((t + 0.1, "ding", 0.6))
    put("beto", m, 540, expr="effort", **PHONE)
    sh(m, B1[13], "sala_casa", two(540, z=1.15), two(540, z=1.22), cast=["beto"])
    ui(tag(m + 0.1, B1[13], "A COISA CERTA"))

    # ===================================================================== 14. I called Letícia and ended it, respectfully (L14)
    t = B0[14]
    m = w(14, "terminei") - 0.1
    clear(t)
    put("beto", t, 540, expr="neutral", **PHONE)
    sh(t, m, "sala_casa", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    ui(tag(t + 0.1, m, "LIGUEI PRA LETÍCIA"))
    sfx((t + 0.1, "ui_pop", 0.5))
    put("beto", m, 540, expr="neutral", **PHONE)
    P["heart"].at(m, 0, x=540, y=G - 850, s=0.45, split=0.0)
    P["heart"].at(m + 0.3, 0.8, "ease", split=1.0)
    sh(m, B1[14], "sala_casa", two(540, z=1.1), two(540, z=1.17), cast=["beto"])
    ui(tag(w(14, "com"), B1[14], "COM RESPEITO"))

    # ===================================================================== 15. she didn't even cry: "I was going out anyway" (L15)
    t = B0[15]
    m = w(15, "só") - 0.1
    tb = w(15, "eu") - 0.1
    clear(t)
    put("leticia", t, 540, expr="neutral", **PHONE)
    sh(t, m, "quarto", cl(540, "leticia", 1.4), cl(540, "leticia", 1.5), cast=["leticia"])
    ui(tag(t + 0.1, m, "NEM CHOROU"))
    put("leticia", m, 460, expr="smile", **PHONE)
    sh(m, B1[15], "quarto", two(540, z=1.2), two(540, z=1.27), cast=["leticia"])
    bub("bok", m + 0.05, tb - 0.05, 660, 560, side=-1)
    bub("bsair", tb, B1[15], 660, 560, side=-1)
    A["leticia"].at(tb, 0.2, expr="smug")
    sfx((m + 0.05, "ui_pop", 0.5), (tb, "ui_pop", 0.5))

    # ===================================================================== 16. bought flowers, went to Alfredo's (L16)
    t = B0[16]
    m = w(16, "fui") - 0.1
    clear(t)
    put("beto", t, 540, expr="joy", **FLOW)
    f.effect(t + 0.1, "sparkle", m - t, x=600, y=G - 450, s=1.0)
    sh(t, m, "mercado_rua", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    ui(tag(w(16, "flores"), m, "FLORES"))
    sfx((w(16, "flores"), "ding", 0.5))
    P["door"].at(m, 0, x=760, y=G, s=1.0, lock=0.0, open=0.0, knock=0.0)
    put("beto", m, 100, expr="happy", **FLOW)
    A["beto"].at(m + 0.05, B1[16] - m - 0.2, "out", x=430)
    sh(m, B1[16], "house_simple", two(560, z=1.0), two(560, z=1.06), cast=["beto"])
    ui(tag(m + 0.1, B1[16], "CASA DO ALFREDO"))

    # ===================================================================== 17. Bruna opened the door; I asked her out (L17)
    t = B0[17]
    tc = w(17, 5) - 0.1
    clear(t)
    P["door"].at(t, 0, x=720, y=G, s=1.0, lock=0.0, open=0.0, knock=0.0)
    P["door"].at(t + 0.2, 0.3, open=1.0)
    put("beto", t, 360, expr="happy", **FLOW)
    put("bruna", t + 0.3, 720, expr="smile", flip=-1, z=-50)
    sh(t, tc, "house_simple", two(540, z=1.05), two(540, z=1.1), cast=["beto", "bruna"])
    sfx((t + 0.2, "door_open", 0.6))
    put("beto", tc, 380, expr="worried", lean=8, hold=BZ.buque, armR=80, elbR=20)
    put("bruna", tc, 700, expr="love", flip=-1)
    sh(tc, B1[17], "house_simple", two(540, z=1.25), two(540, z=1.32), cast=["beto", "bruna"])
    bub("bconvite", tc + 0.1, B1[17], 380, 540)
    sfx((tc + 0.1, "ui_pop", 0.5))

    # ===================================================================== 18. she said yes! (L18)
    t = B0[18]
    clear(t)
    put("bruna", t, 600, expr="joy", **ARMS_UP)
    put("beto", t, 330, expr="joy", **ARMS_UP)
    A["bruna"].at(t + 0.1, 0.2, "back", jump=0.25)
    A["beto"].at(t + 0.15, 0.2, "back", jump=0.25)
    A["bruna"].at(t + 0.45, 0.2, jump=0.0)
    A["beto"].at(t + 0.5, 0.2, jump=0.0)
    f.effect(t, "confetti", B1[18] - t, x=470, y=G - 1000, s=1.2)
    f.effect(t + 0.1, "hearts", B1[18] - t, x=470, y=G - 650, s=1.0)
    sh(t, B1[18], "house_simple", two(470, z=1.15), two(470, z=1.25), cast=["beto", "bruna"])
    ui(pow_(w(18, "sim"), B1[18], "SIM!"))
    sfx((w(18, "sim"), "ding", 0.7), (w(18, "sim"), "laugh_crowd", 0.3))

    # ===================================================================== 19. Alfredo saw it: furious (L19)
    t = B0[19]
    m = w(19, "com") - 0.1
    tp = w(19, "você") - 0.1
    clear(t)
    P["door"].at(t, 0, x=760, y=G, s=1.0, lock=0.0, open=1.0, knock=0.0)
    put("alfredo", t, 760, expr="shock", flip=-1, z=-50)
    A["alfredo"].at(w(19, "vermelho"), 0.2, expr="angry", **FISTS)
    f.effect(w(19, "vermelho"), "smoke", m - w(19, "vermelho"), x=760, y=G - 700, s=0.9)
    f.shake(w(19, "vermelho"), 0.4, 14)
    sh(t, m, "house_simple", cl(760, "alfredo", 1.3), cl(760, "alfredo", 1.45), cast=["alfredo"])
    ui(tag(w(19, "vermelho"), m, "VERMELHO DE RAIVA"))
    sfx((w(19, "vermelho"), "boom", 0.6))
    put("alfredo", m, 800, expr="angry", flip=-1, **POINT)
    put("beto", m, 300, expr="worried", hold=None)
    put("bruna", m, 530, expr="worried")
    sh(m, B1[19], "house_simple", two(550, z=1.15), two(550, z=1.22), cast=["alfredo", "beto", "bruna"])
    bub("birma", m + 0.05, tp - 0.05, 640, 500, side=-1)
    bub("bpresta", tp, B1[19], 640, 500, side=-1)
    sfx((m + 0.05, "ui_pop", 0.5), (tp, "ui_pop", 0.5))

    # ===================================================================== 20. I just smiled: "Calm down. I'm faithful." (L20)
    t = B0[20]
    tf = w(20, 7) - 0.05
    clear(t)
    put("beto", t, 400, expr="smug", **FISTS)
    put("bruna", t, 640, expr="love", flip=-1, lean=-6, armL=60, elbL=40)
    sh(t, tf, "house_simple", two(520, z=1.2), two(520, z=1.27), cast=["beto", "bruna"])
    bub("bcalma", w(20, "calma"), tf, 400, 500)
    put("beto", tf, 540, expr="proud", **FISTS)
    gone("bruna", tf)
    f.effect(tf, "shine", B1[20] - tf, x=540, y=G - 500, s=1.2)
    sh(tf, B1[20], "house_simple", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(pow_(tf, B1[20], "EU SOU FIEL."))
    sfx((w(20, "calma"), "ui_pop", 0.5), (tf, "ding", 0.6))

    # ===================================================================== 21. Letícia never went to grandma's again (L21)
    t = B0[21]
    m = w(21, "letícia") - 0.1
    clear(t)
    P["door"].at(t, 0, x=760, y=G, s=1.0, lock=0.0, open=1.0, knock=0.0)
    put("senhora", t, 560, expr="sad")
    P["clock"].at(t, 0, x=300, y=G - 780, s=0.7, txt="21:00")
    P["clock"].at(t + 1.0, 0, txt="23:00")
    P["clock"].at(t + 2.0, 0, txt="02:00")
    sh(t, m, "house_simple", two(540, z=1.1), two(540, z=1.17), cast=["senhora"])
    ui(tag(t + 0.1, m, "CASA DA AVÓ"))
    P["clock"].at(m, 0, x=-3000)
    put("senhora", m, 540, expr="worried")
    f.effect(m, "quest", B1[21] - m, x=540, y=G - 650, s=1.0)
    sh(m, B1[21], "house_simple", cl(540, "senhora", 1.4), cl(540, "senhora", 1.5), cast=["senhora"])
    ui(tag(w(21, "nunca"), B1[21], "NUNCA MAIS FOI"))
    sfx((m, "ui_error", 0.4))

    # ===================================================================== 22. now she goes to the dance every friday... with Alfredo (L22)
    t = B0[22]
    m = w(22, "sempre") - 0.1
    clear(t)
    put("leticia", t, 540, expr="joy", **ARMS_UP)
    dance("leticia", t, m)
    put("e1", t, 180, expr="joy", **ARMS_UP)
    dance("e1", t, m)
    f.effect(t + 0.1, "confetti", B1[22] - t, x=540, y=G - 1000, s=1.3)
    sh(t, m, "party", two(540, z=1.1), two(540, z=1.17), cast=["leticia", "e1"])
    ui(tag(t + 0.1, m, "TODA SEXTA"))
    sfx((t + 0.1, "laugh_crowd", 0.3))
    put("leticia", m, 360, expr="smug", **ARMS_UP)
    put("alfredo", m, 750, expr="smug", flip=-1, **ARMS_UP)
    dance("leticia", m, B1[22])
    dance("alfredo", m, B1[22])
    f.effect(m + 0.3, "quest", B1[22] - m, x=550, y=G - 800, s=1.0)
    sh(m, B1[22], "party", two(550, z=1.15), two(550, z=1.22), cast=["leticia", "alfredo"])
    ui(tag(m + 0.1, B1[22], "SEMPRE COM O ALFREDO"))
    sfx((m + 0.1, "ui_pop", 0.5))

    # ===================================================================== 23. did I miss something? comment! (L23)
    t = B0[23]
    tc = w(23, "comenta")
    clear(t)
    put("beto", t, 400, expr="smile", **SHRUG)
    put("bruna", t, 660, expr="love", flip=-1, lean=-6, armL=60, elbL=40)
    f.effect(t + 0.1, "quest", END - t, x=400, y=G - 700, s=1.0)
    f.effect(t + 0.2, "hearts", END - t, x=660, y=G - 650, s=0.8)
    sh(t, END, "praca", two(530, z=1.2), push(two(530, z=1.2), 1.08), cast=["beto", "bruna"])
    ui(tag(t + 0.1, tc, "PERDI ALGUMA COISA?"), tag(tc, BLACK, "COMENTA AÍ!"))
    sfx((tc, "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="PERDI ALGUMA COISA?")))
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


SECTIONS = [(0,"light"),(B0[5],"dark"),(B0[7],"light"),(B0[21],"dark"),(B0[23],"light")]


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
