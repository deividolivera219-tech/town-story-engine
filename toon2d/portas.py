"""'As duas portas', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice portas && python -m toon2d.beto_voice portas      word timings
python -m toon2d.portas --check                                            check_*.jpg
python -m toon2d.portas                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "portas")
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

    bal("bdour", "DOURADA! DOURADA!")
    RULES = []
    TOP = (540, G - 470, 0.95)

    def doors(t, xg=270, xc=810, s=0.85, glow=1.0):
        P["dourada"].at(t, 0, x=xg, y=G, s=s, open=0.0, glow=glow)
        P["cinza"].at(t, 0, x=xc, y=G, s=s, open=0.0, glow=0.0)

    # ===================================================================== 1. hook: last day of school, every kid picks a door (L0)
    t = 0.0
    clear(t)
    doors(t, s=0.2)
    P["dourada"].at(0.05, 0.35, "back", s=0.85)
    P["cinza"].at(0.2, 0.35, "back", s=0.85)
    put("e1", t, 540, expr="worried", lookx=-0.8, **SHRUG)
    A["e1"].at(0.4, 0.15, "back", jump=0.3)
    A["e1"].at(0.65, 0.2, jump=0.0)
    A["e1"].at(1.4, 0.2, lookx=0.8)
    f.effect(0.1, "burst", 0.5, x=270, y=G - 400, s=1.0)
    f.effect(0.25, "burst", 0.5, x=810, y=G - 400, s=1.0)
    sh(t, B1[0], "hallway", TOP, push(TOP, 1.05), cast=["e1"])
    RULES.append(rule(0.05, B1[0], "ÚLTIMO DIA: ESCOLHA UMA PORTA"))
    sfx((0.1, "ui_pop", 0.6), (0.25, "ui_pop", 0.6))

    # ===================================================================== 2. gold makes you rich forever (L1)
    t = B0[1]
    clear(t)
    P["dourada"].at(t, 0, x=420, y=G, s=0.9, open=0.0, glow=1.0)
    P["dourada"].at(t + 0.2, 0.3, open=1.0)
    put("e2", t, 800, expr="joy", flip=-1, **ARMS_UP)
    P["notas"].at(t, 0, x=800, y=G + 60, s=0.8, n=0.0, ph=0.0)
    P["notas"].at(t + 0.3, B1[1] - t - 0.3, "lin", n=1.0, ph=B1[1] - t)
    f.effect(t + 0.3, "coins", B1[1] - t, x=600, y=G - 800, s=1.2)
    sh(t, B1[1], "hallway", two(600, z=1.0), two(600, z=1.07), cast=["e2"])
    ui(tag(w(1, "rico"), B1[1], "RICO PRA SEMPRE"))
    sfx((t + 0.2, "door_open", 0.5), (t + 0.4, "ding", 0.6))

    # ===================================================================== 3. grey: nobody knew; whoever went in never came back (L2)
    t = B0[2]
    tq = w(2, "quem") - 0.1
    clear(t)
    P["cinza"].at(t, 0, x=600, y=G, s=0.9, open=0.0, glow=0.0)
    f.effect(t + 0.1, "quest", tq - t, x=600, y=G - 900, s=1.2)
    sh(t, tq, "hallway", (600, G - 450, 1.15), (600, G - 450, 1.22), cast=[])
    P["cinza"].at(tq, 0.2, open=1.0)
    put("e4", tq, 250, expr="worried", lookx=0.8)
    A["e4"].at(tq + 0.3, B1[2] - tq - 0.9, "lin", x=600)
    gone("e4", B1[2] - 0.6)
    P["cinza"].at(B1[2] - 0.5, 0.2, open=0.0)
    sh(tq, B1[2], "hallway", two(450, z=1.0), two(450, z=1.05), cast=["e4"])
    ui(tag(w(2, "ninguém"), tq, "NINGUÉM SABIA..."), tag(tq, B1[2], "NUNCA MAIS VOLTOU"))
    sfx((tq, "door_open", 0.5), (B1[2] - 0.45, "wood_knock", 0.6))

    # ===================================================================== 4. of course everyone picked gold (L3)
    t = B0[3]
    clear(t)
    doors(t, xg=900, xc=-3000, s=0.85)
    P["dourada"].at(t, 0, open=1.0)
    for k, n in enumerate(("e1", "e3", "e5", "e6")):
        x0 = 120 + 160 * k
        put(n, t, x0, expr="joy", **FISTS)
        A[n].at(t + 0.2, B1[3] - t - 0.2, "lin", x=x0 + 260)
    gone("e6", t + 1.3)
    f.effect(t + 0.2, "coins", B1[3] - t, x=900, y=G - 800, s=1.0)
    sh(t, B1[3], "hallway", two(560, z=0.95), two(600, z=1.0), cast=["e1", "e3", "e5", "e6"])
    ui(tag(w(3, "todo"), B1[3], "TODO MUNDO: DOURADA"))
    sfx((t + 0.2, "ding", 0.4), (t + 0.8, "ding", 0.4))

    # ===================================================================== 5. Beto's turn; the line shouting "gold! gold!" (L4)
    t = B0[4]
    m = w(4, "fila") - 0.1
    clear(t)
    put("beto", t, 540, expr="worried", **SHRUG)
    sh(t, m, "hallway", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    lab(0, t + 0.05, "BETO", 540)
    ROT[0].at(m, 0, x=-3000)
    for k, n in enumerate(("e1", "e2", "e3", "e5")):
        put(n, m, 150 + 260 * k, expr="angry", flip=1 if k < 2 else -1, **ARMS_UP)
        for j in range(4):
            A[n].at(m + 0.2 + 0.4 * j, 0.12, "back", jump=0.25)
            A[n].at(m + 0.35 + 0.4 * j, 0.15, jump=0.0)
    sh(m, B1[4], "hallway", two(540, z=0.95), two(540, z=1.02), cast=["e1", "e2", "e3", "e5"])
    bub("bdour", w(4, "dourada"), B1[4], 540, 560)
    ui(tag(t + 0.1, m, "A VEZ DO BETO"))
    sfx((w(4, "dourada"), "laugh_crowd", 0.3), (m + 0.2, "ui_pop", 0.5))

    # ===================================================================== 6. he saw the principal only went in by the grey (L5)
    t = B0[5]
    m = w(5, "diretora") + 0.2
    clear(t)
    put("beto", t, 540, expr="neutral", lookx=0.9)
    A["beto"].at(t + 0.6, 0.3, expr="smug")
    f.effect(t + 0.2, "quest", m - t, x=650, y=G - 620, s=0.9)
    sh(t, m, "hallway", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    P["cinza"].at(m, 0, x=780, y=G, s=0.9, open=0.0, glow=0.0)
    P["cinza"].at(m + 0.6, 0.2, open=1.0)
    put("diretora", m, 300, expr="smug", lookx=-0.5)
    A["diretora"].at(m + 0.2, B1[5] - m - 1.0, "lin", x=780)
    gone("diretora", B1[5] - 0.75)
    P["cinza"].at(B1[5] - 0.6, 0.2, open=0.0)
    sh(m, B1[5], "hallway", two(560, z=0.95), two(600, z=1.0), cast=["diretora"])
    ui(tag(w(5, "só"), B1[5], "A DIRETORA SÓ USA A CINZA"))
    sfx((m + 0.6, "door_open", 0.5), (B1[5] - 0.55, "wood_knock", 0.5))

    # ===================================================================== 7. Beto took a deep breath... and went into the grey (L6)
    t = B0[6]
    te = w(6, "entrou") - 0.2
    clear(t)
    put("beto", t, 540, expr="effort")
    A["beto"].at(w(6, "respirou"), 0.6, s=1.06, squash=1.05)
    A["beto"].at(w(6, "fundo") + 0.3, 0.3, s=1.0, squash=1.0, expr="smug")
    sh(t, te, "hallway", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    P["cinza"].at(te, 0, x=780, y=G, s=0.9, open=1.0, glow=0.0)
    put("beto", te, 300, expr="smug")
    A["beto"].at(te + 0.1, 1.0, "lin", x=780)
    gone("beto", te + 1.15)
    put("e1", te, 80, expr="shock", **ARMS_UP)
    put("e3", te, 1000, expr="shock", flip=-1, **ARMS_UP)
    P["cinza"].at(te + 1.3, 0.2, open=0.0)
    f.shake(te + 1.3, 0.3, 12)
    sh(te, B1[6], "hallway", two(560, z=0.95), two(560, z=1.0), cast=["beto", "e1", "e3"])
    ui(tag(te + 0.2, B1[6], "ENTROU NA CINZA!"))
    sfx((w(6, "respirou"), "whoosh", 0.3), (te + 1.3, "wood_knock", 0.6))

    # ===================================================================== 8. other side: pool, park, holidays forever (L7)
    t = B0[7]
    P["pool"].at(0, END, "lin", ph=END)
    clear(t)
    P["pool"].at(t, 0, x=560, y=G - 60, s=0.8)
    put("beto", t, 240, expr="joy", **ARMS_UP)
    put("diretora", t, 880, expr="joy", flip=-1, **ARMS_UP)
    for n in ("beto", "diretora"):
        for j in range(3):
            A[n].at(t + 0.3 + 1.2 * j, 0.15, "back", jump=0.3)
            A[n].at(t + 0.55 + 1.2 * j, 0.2, jump=0.0)
    f.effect(t + 0.1, "confetti", B1[7] - t, x=540, y=G - 1000, s=1.3)
    f.effect(t + 0.1, "sparkle", B1[7] - t, x=540, y=G - 600, s=1.2)
    sh(t, B1[7], "garden", two(560, z=0.95), two(560, z=1.03), cast=["beto", "diretora"])
    ui(tag(w(7, "piscina"), w(7, "parque"), "PISCINA"), tag(w(7, "parque"), w(7, "férias"), "PARQUE"),
       tag(w(7, "férias"), B1[7], "FÉRIAS PRA SEMPRE!"))
    sfx((t + 0.1, "ding", 0.6), (t + 0.3, "laugh_crowd", 0.3))

    # ===================================================================== 9. the gold one? money yes... but it was the classroom door. Forever (L8)
    t = B0[8]
    m = w(8, "mas") - 0.1
    clear(t)
    P["dourada"].at(t, 0, x=540, y=G, s=0.9, open=1.0, glow=1.0)
    f.effect(t + 0.1, "coins", m - t, x=540, y=G - 800, s=1.2)
    sh(t, m, "hallway", (540, G - 450, 1.1), (540, G - 450, 1.17), cast=[])
    for k, n in enumerate(("e1", "e3", "e5")):
        put(n, m, 200 + 300 * k, expr="cry")
    P["notas"].at(m, 0, x=540, y=G + 60, s=1.0, n=1.0, ph=0.0)
    put("professora", m, 900, expr="smug", flip=-1, **POINT)
    sh(m, B1[8], "classroom", two(560, z=0.95), two(560, z=1.03), cast=["e1", "e3", "e5", "professora"])
    ui(tag(w(8, "dava"), m, "DINHEIRO, SIM..."), tag(m, B1[8], "SALA DE AULA PRA SEMPRE!"))
    sfx((m + 0.3, "laugh_crowd", 0.4), (w(8, "sala"), "boom", 0.4))

    # ===================================================================== 10. which door would you pick? comment (L9)
    t = B0[9]
    tc = w(9, "comenta")
    clear(t)
    doors(t)
    for k in range(10):
        tk = t + 0.3 * k
        P["dourada"].at(tk, 0, glow=1.0 if k % 2 == 0 else 0.0)
    sh(t, END, "hallway", TOP, push(TOP, 1.05), cast=[])
    ui(tag(t + 0.1, tc, "QUAL PORTA VOCÊ ESCOLHERIA?"), tag(tc, BLACK, "COMENTA AÍ!"))
    sfx((t + 0.1, "ui_question", 0.5), (tc, "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="DOURADA OU CINZA?")))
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


SECTIONS = [(0,"light"),(B0[2],"dark"),(B0[7],"epic"),(B0[8],"light")]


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
