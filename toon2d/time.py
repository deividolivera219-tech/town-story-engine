"""'Cachorro ou gato', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice time && python -m toon2d.beto_voice time      word timings
python -m toon2d.time --check                                            check_*.jpg
python -m toon2d.time                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "time")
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
              "policial", "garota", "alfredo_f", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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

    RULES = []
    TOP = (540, G - 495, 1.0)

    def wagging(t0, t1):
        P["rex"].at(t0, t1 - t0, "lin", wag=(t1 - t0) * 3)

    # ===================================================================== 1. hook: at 10 you pick team dog or team cat (L0)
    t = 0.0
    tc, tg = w(0, "cachorro"), w(0, "gato")
    clear(t)
    put("e1", t, 540, expr="worried", lookx=-0.8, **SHRUG)
    A["e1"].at(0.25, 0.15, "back", jump=0.3)
    A["e1"].at(0.5, 0.2, jump=0.0)
    A["e1"].at(tg, 0.2, lookx=0.8)
    P["rex"].at(t, 0, x=190, y=G, s=0.75, flip=1, face="happy", pose="stand", wag=0.0)
    wagging(t, B1[0])
    P["cat"].at(t, 0, x=890, y=G, s=0.7, flip=-1, happy=1.0, mouth=0.0, angry=0.0, fur=0.0, eyes=0.0)
    f.effect(0.1, "confetti", B1[0], x=540, y=G - 1000, s=1.3)
    f.effect(tc, "burst", 0.5, x=190, y=G - 300, s=0.8)
    f.effect(tg, "burst", 0.5, x=890, y=G - 300, s=0.8)
    sh(t, B1[0], "party", two(540, z=0.95), two(540, z=1.03), cast=["e1"])
    RULES.append(rule(0.05, B1[0], "AOS 10 ANOS: CACHORRO OU GATO"))
    sfx((0.1, "ding", 0.5), (tc, "ui_pop", 0.6), (tg, "ui_pop", 0.6))

    # ===================================================================== 2. never get near the other animal again (L1)
    t = B0[1]
    clear(t)
    put("e1", t, 330, expr="shock", lean=-10, **ARMS_UP)
    A["e1"].at(t + 0.3, 0.6, "out", x=290)
    P["cat"].at(t, 0, x=800, y=G, s=0.9, flip=-1, mouth=1.0, angry=1.0, fur=1.0, happy=0.0)
    f.shake(t + 0.2, 0.3, 10)
    sh(t, B1[1], "bairro", two(560, z=1.1), two(560, z=1.18), cast=["e1"])
    ui(tag(t + 0.1, B1[1], "PROIBIDO CHEGAR PERTO!"))
    sfx((t + 0.2, "ui_error", 0.6))

    # ===================================================================== 3. team cat on one side, team dog on the other (L2)
    t = B0[2]
    m = w(2, "cachorro") - 0.4
    clear(t)
    put("e3", t, 250, expr="smug", **FISTS)
    put("e4", t, 800, expr="smug", flip=-1, **FISTS)
    P["cat"].at(t, 0, x=530, y=G, s=0.8, flip=1, happy=1.0, mouth=0.0, angry=0.0, fur=0.0, eyes=0.0)
    sh(t, m, "bairro", two(540, z=1.0), two(540, z=1.06), cast=["e3", "e4"])
    ui(tag(w(2, "gato"), m, "TIME GATO"))
    gone("e3", m)
    gone("e4", m)
    P["cat"].at(m, 0, x=-3000)
    put("e5", m, 250, expr="happy", **FISTS)
    put("e6", m, 800, expr="happy", flip=-1, **FISTS)
    P["dog"].at(m, 0, x=530, y=G, s=0.9, wag=0.0, flip=1)
    P["dog"].at(m, B1[2] - m, "lin", wag=(B1[2] - m) * 3)
    P["dogh"].at(m, 0, x=930, y=G, s=0.7)
    sh(m, B1[2], "bairro", two(540, z=1.0), two(540, z=1.06), cast=["e5", "e6"])
    ui(tag(m + 0.3, B1[2], "TIME CACHORRO"))
    sfx((w(2, "gato"), "ui_pop", 0.5), (m + 0.3, "ui_pop", 0.5))

    # ===================================================================== 4. Beto picked dog and got Rex (L3)
    t = B0[3]
    tr = w(3, "rex") - 0.05
    clear(t)
    put("beto", t, 380, expr="joy", **ARMS_UP)
    A["beto"].at(t + 0.2, 0.15, "back", jump=0.3)
    A["beto"].at(t + 0.5, 0.2, jump=0.0)
    P["rex"].at(tr, 0, x=760, y=G, s=0.9, flip=-1, face="happy", pose="stand", wag=0.0)
    wagging(tr, B1[3])
    f.effect(tr - 0.05, "puf", 0.5, x=760, y=G - 250, s=0.9)
    f.effect(tr, "hearts", B1[3] - tr, x=560, y=G - 700, s=1.0)
    sh(t, B1[3], "bairro", two(560, z=1.05), two(560, z=1.12), cast=["beto"])
    lab(0, t + 0.05, "BETO", 380)
    ui(tag(w(3, "escolheu"), tr, "TIME CACHORRO"), tag(tr, B1[3], "GANHOU O REX!"))
    sfx((t + 0.2, "ding", 0.5), (tr, "ui_pop", 0.7))

    # ===================================================================== 5. but Rex only wanted to play with the cat across (L4)
    t = B0[4]
    m = w(4, "brincar") - 0.1
    clear(t)
    P["rex"].at(t, 0, x=230, y=G, s=0.9, flip=1, face="happy", pose="stand", wag=0.0)
    wagging(t, B1[4])
    P["cat"].at(t, 0, x=850, y=G, s=0.8, flip=-1, happy=1.0, tail=0.0, mouth=0.0, angry=0.0, fur=0.0, eyes=0.0)
    P["cat"].at(t, B1[4] - t, "lin", tail=(B1[4] - t) * 2)
    sh(t, m, "bairro", (300, G - 250, 1.8), (300, G - 250, 1.9), cast=[])
    f.effect(m, "hearts", B1[4] - m, x=540, y=G - 450, s=1.0)
    sh(m, B1[4], "bairro", two(540, z=1.05), two(540, z=1.1), cast=[])
    ui(tag(m, B1[4], "SÓ QUERIA BRINCAR"))
    sfx((m, "ding", 0.4))

    # ===================================================================== 6. one night Rex crossed the street (L5)
    t = B0[5]
    clear(t)
    P["rex"].at(t, 0, x=150, y=G, s=0.85, flip=1, face="happy", pose="stand", wag=0.0)
    P["rex"].at(t + 0.2, B1[5] - t - 0.2, "lin", x=900, wag=(B1[5] - t) * 3)
    P["paws"].at(t + 0.2, 0, x=150, y=G + 90, n=0.0, x2=900.0)
    P["paws"].at(t + 0.2, B1[5] - t - 0.2, "lin", n=6.0)
    f.effect(t + 0.3, "speed", B1[5] - t, x=540, y=G - 300, s=1.0)
    sh(t, B1[5], "bairro_noite", two(540, z=1.0), two(560, z=1.06), cast=[])
    ui(tag(w(5, "atravessou"), B1[5], "ATRAVESSOU A RUA!"))
    sfx((t + 0.2, "whoosh", 0.5))

    # ===================================================================== 7. the whole town woke up: "he broke the rule!" (L6)
    t = B0[6]
    te = w(6, "ele") - 0.05
    clear(t)
    for n, x, fl in (("e3", 150, 1), ("e4", 390, 1), ("e5", 690, -1), ("e6", 930, -1)):
        put(n, t, x, expr="shock", flip=fl, **ARMS_UP)
        A[n].at(te, 0.15, expr="angry", **POINT)
    f.shake(te, 0.4, 16)
    sh(t, B1[6], "bairro_noite", two(540, z=0.95), two(540, z=1.03), cast=["e3", "e4", "e5", "e6"])
    ui(tag(t + 0.1, te, "A CIDADE ACORDOU"), pow_(te, B1[6], "QUEBROU A REGRA!"))
    sfx((te, "boom", 0.6), (te + 0.1, "ui_error", 0.5))

    # ===================================================================== 8. they opened the doghouse: sleeping together (L7)
    t = B0[7]
    m = w(7, "rex") - 0.1
    clear(t)
    P["dogh"].at(t, 0, x=760, y=G, s=1.0)
    put("e3", t, 250, expr="angry", **POINT)
    put("beto", t, 470, expr="worried")
    sh(t, m, "bairro_noite", two(520, z=1.0), two(560, z=1.08), cast=["e3", "beto"])
    gone("e3", m)
    gone("beto", m)
    P["dogh"].at(m, 0, x=-3000)
    P["rex"].at(m, 0, x=420, y=G, s=1.0, flip=1, face="happy", pose="lie", wag=0.0)
    P["cat"].at(m, 0, x=690, y=G, s=0.75, flip=-1, happy=1.0, mouth=0.0, angry=0.0, fur=0.0, eyes=0.0)
    zzz(m + 0.1, B1[7], 560, G - 420)
    f.effect(m + 0.3, "hearts", B1[7] - m, x=560, y=G - 500, s=1.0)
    sh(m, B1[7], "bairro_noite", (560, G - 260, 1.7), (560, G - 260, 1.85), cast=[])
    ui(tag(w(7, "dormindo"), B1[7], "DORMINDO JUNTINHOS"))
    sfx((t + 0.1, "door_open", 0.4), (m + 0.3, "ding", 0.4))

    # ===================================================================== 9. since that day the street has no sides (L8)
    t = B0[8]
    clear(t)
    put("e3", t, 150, expr="joy", **ARMS_UP)
    put("beto", t, 400, expr="joy", **ARMS_UP)
    put("e5", t, 930, expr="joy", flip=-1, **ARMS_UP)
    P["rex"].at(t, 0, x=600, y=G, s=0.8, flip=1, face="happy", pose="stand", wag=0.0)
    wagging(t, B1[8])
    P["cat"].at(t, 0, x=770, y=G, s=0.65, flip=-1, happy=1.0, mouth=0.0, angry=0.0, fur=0.0, eyes=0.0)
    for k in range(4):
        P["rex"].at(t + 0.6 * k, 0.15, "back", y=G - 80)
        P["rex"].at(t + 0.6 * k + 0.2, 0.2, y=G)
    f.effect(t + 0.1, "confetti", B1[8] - t, x=540, y=G - 1000, s=1.3)
    sh(t, B1[8], "bairro", two(540, z=0.95), two(540, z=1.03), cast=["e3", "beto", "e5"])
    ui(tag(w(8, "rua"), B1[8], "A RUA NÃO TEM MAIS LADO"))
    sfx((t + 0.1, "ding", 0.5), (t + 0.3, "laugh_crowd", 0.3))

    # ===================================================================== 10. team dog or team cat? comment (L9)
    t = B0[9]
    tc = w(9, "comenta")
    clear(t)
    P["rex"].at(t, 0, x=280, y=G, s=0.9, flip=1, face="happy", pose="stand", wag=0.0)
    wagging(t, END)
    P["cat"].at(t, 0, x=800, y=G, s=0.85, flip=-1, happy=1.0, mouth=0.0, angry=0.0, fur=0.0, eyes=0.0)
    sh(t, END, "party", TOP, push(TOP, 1.06), cast=[])
    ui(tag(w(9, "time"), tc, "CACHORRO OU GATO?"), tag(tc, BLACK, "COMENTA AÍ!"))
    sfx((w(9, "time"), "ui_question", 0.5), (tc, "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="CACHORRO OU GATO?")))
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


SECTIONS = [(0,"light"),(B0[5],"dark"),(B0[7],"light"),(B0[9],"light")]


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
