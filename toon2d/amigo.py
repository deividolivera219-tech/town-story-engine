"""'O boné do Alfredo', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice amigo && python -m toon2d.beto_voice amigo      word timings
python -m toon2d.amigo --check                                            check_*.jpg
python -m toon2d.amigo                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "amigo")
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
        T0=f.prop("T0", AN.testa, x=-3000, y=G, s=1.0, txt="", a=1.0, z=960),
        T1=f.prop("T1", AN.testa, x=-3000, y=G, s=1.0, txt="", a=1.0, z=960),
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
    FH = 455

    def fh(k, t, n, x, txt, y=G, s=1.0, pop=True):
        """Words written on the forehead of actor n standing at x."""
        p = P["T%d" % k]
        p.at(t, 0, x=x, y=y - FH * H[n] * s, s=0.2 * s if pop else s, txt=txt, a=1.0)
        if pop:
            p.at(t + 0.01, 0.3, "back", s=s)
            f.effect(t, "sparkle", 0.5, x=x, y=y - FH * H[n] * s, s=0.6)

    def cap(t, n, x, y=G, s=1.0):
        P["bone"].at(t, 0, x=x, y=y - 495 * H[n] * s, s=0.85 * s, rot=0.0)

    # ===================================================================== 1. hook: what your friend thinks of you shows on their forehead (L0)
    t = 0.0
    m = w(0, "escrito") - 0.1
    clear(t)
    put("e3", t, 330, expr="smug", lookx=0.8, **FISTS)
    put("e5", t, 750, expr="happy", flip=-1, lookx=-0.8)
    A["e3"].at(0.2, 0.15, "back", jump=0.3)
    A["e3"].at(0.45, 0.2, jump=0.0)
    fh(0, 0.05, "e3", 330, "ELA É CHATA")
    fh(1, 0.25, "e5", 750, "ELE É LINDO")
    A["e5"].at(m, 0.2, expr="shock")
    sh(t, m, "praca", two(540, z=1.2), two(540, z=1.28), cast=["e3", "e5"])
    sh(m, B1[0], "praca", cl(330, "e3", 3.0), cl(330, "e3", 3.2), cast=["e3", "e5"])
    RULES.append(rule(0.05, B1[0], "O QUE ELE PENSA DE VOCÊ: NA TESTA"))
    sfx((0.05, "ui_pop", 0.6), (0.25, "ui_pop", 0.6), (m + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 2. Lucas' forehead: "he has smelly feet" (L1)
    t = B0[1]
    m = w(1, "ele") - 0.1
    clear(t)
    put("lucas", t, 700, expr="smug", flip=-1, lookx=-0.8)
    put("e3", t, 300, expr="happy", lookx=0.8)
    sh(t, m, "praca", two(500, z=1.15), two(500, z=1.22), cast=["lucas", "e3"])
    lab(0, t + 0.05, "LUCAS", 700, n="lucas")
    ROT[0].at(m, 0, x=-3000)
    fh(0, m, "lucas", 700, "ELE TEM CHULÉ")
    A["e3"].at(m + 0.4, 0.2, expr="shock")
    sh(m, B1[1], "praca", cl(700, "lucas", 3.0), cl(700, "lucas", 3.2), cast=["lucas", "e3"])
    sfx((m, "ui_pop", 0.6), (m + 0.4, "laugh_crowd", 0.35))

    # ===================================================================== 3. the neighbour's: "she owes me twenty" (L2)
    t = B0[2]
    m = w(2, "ela") - 0.1
    clear(t)
    put("senhora", t, 700, expr="angry", flip=-1, lookx=-0.8)
    put("mae_beto", t, 300, expr="smile", lookx=0.8)
    sh(t, m, "bairro", two(500, z=1.15), two(500, z=1.22), cast=["senhora", "mae_beto"])
    lab(0, t + 0.05, "VIZINHA", 700, n="senhora")
    ROT[0].at(m, 0, x=-3000)
    fh(0, m, "senhora", 700, "ELA ME DEVE R$ 20")
    A["mae_beto"].at(m + 0.4, 0.2, expr="worried")
    sh(m, B1[2], "bairro", cl(700, "senhora", 3.0), cl(700, "senhora", 3.2), cast=["senhora", "mae_beto"])
    sfx((m, "ui_pop", 0.6), (m + 0.3, "ui_error", 0.4))

    # ===================================================================== 4. Beto's best friend Alfredo... never took off his cap (L3)
    t = B0[3]
    m = w(3, "mas") - 0.1
    clear(t)
    put("beto", t, 360, expr="joy", **ARMS_UP)
    put("alfredo", t, 720, expr="smile", flip=-1, **ARMS_UP)
    cap(t, "alfredo", 720)
    fh(0, t + 0.3, "beto", 360, "MEU MELHOR AMIGO")
    f.effect(t + 0.2, "hearts", m - t, x=540, y=G - 750, s=1.0)
    sh(t, m, "praca", two(540, z=1.1), two(540, z=1.17), cast=["beto", "alfredo"])
    lab(0, t + 0.05, "BETO", 360, top=G - 640)
    lab(1, w(3, "alfredo"), "ALFREDO", 720, n="alfredo", top=G - 760)
    ROT[0].at(m, 0, x=-3000)
    ROT[1].at(m, 0, x=-3000)
    P["T0"].at(m, 0, x=-3000)
    put("alfredo", m, 540, expr="smile")
    cap(m, "alfredo", 540)
    sh(m, B1[3], "praca", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.75), cast=["alfredo"])
    ui(tag(w(3, "nunca"), B1[3], "NUNCA TIRA O BONÉ"))
    sfx((t + 0.3, "ui_pop", 0.6), (m + 0.2, "ui_question", 0.4))

    # ===================================================================== 5. one day, strong wind... and the cap flew off (L4)
    t = B0[4]
    tv = w(4, "voou") - 0.2
    clear(t)
    put("alfredo", t, 540, expr="worried", lean=-8)
    cap(t, "alfredo", 540)
    for k in range(5):
        A["alfredo"].at(t + 0.3 * k, 0.15, lean=-12 if k % 2 else -4)
    f.effect(t + 0.1, "speed", B1[4] - t, x=540, y=G - 500, s=1.2)
    f.effect(t + 0.1, "dust", B1[4] - t, x=300, y=G - 100, s=1.2)
    P["bone"].at(tv, 0.8, "out", x=1000, y=G - 1300, rot=540)
    A["alfredo"].at(tv + 0.1, 0.2, expr="shock", armR=160, elbR=60)
    sh(t, B1[4], "praca", cl(540, "alfredo", 1.25), cl(560, "alfredo", 1.3), cast=["alfredo"])
    ui(tag(t + 0.2, tv, "VENTOU FORTE..."), pow_(tv + 0.1, B1[4], "VOOU!"))
    sfx((t + 0.1, "whoosh", 0.6), (tv, "whoosh", 0.6))

    # ===================================================================== 6. his forehead said: "I hate Beto..." (L5)
    t = B0[5]
    te = w(5, "eu") - 0.05
    clear(t)
    put("alfredo", t, 540, expr="shock")
    fh(0, te, "alfredo", 540, "EU ODEIO O BETO...")
    f.shake(te + 0.1, 0.35, 14)
    sh(t, B1[5], "praca", cl(540, "alfredo", 3.0), cl(540, "alfredo", 3.3), cast=["alfredo"])
    sfx((te, "boom", 0.7))

    # ===================================================================== 7. Beto ran off crying (L6)
    t = B0[6]
    clear(t)
    put("beto", t, 460, expr="cry", flip=1)
    A["beto"].at(t + 0.4, B1[6] - t - 0.4, "lin", x=1150)
    put("alfredo", t, 180, expr="shock", **PLEAD)
    f.effect(t + 0.4, "speed", B1[6] - t, x=700, y=G - 400, s=1.0)
    sh(t, B1[6], "praca", two(540, z=1.0), two(560, z=1.05), cast=["beto", "alfredo"])
    ui(tag(w(6, "saiu"), B1[6], "SAIU CHORANDO"))
    sfx((t + 0.4, "whoosh", 0.5))

    # ===================================================================== 8. Alfredo ran after him and lifted his fringe (L7)
    t = B0[7]
    m = w(7, "levantou") - 0.15
    clear(t)
    put("alfredo", t, 120, expr="worried", **PLEAD)
    A["alfredo"].at(t + 0.1, m - t - 0.1, "lin", x=560)
    put("beto", t, 880, expr="cry", flip=-1)
    f.effect(t + 0.1, "speed", m - t, x=400, y=G - 400, s=1.0)
    sh(t, m, "bairro", two(540, z=1.0), two(560, z=1.05), cast=["alfredo", "beto"])
    put("alfredo", m, 540, expr="worried", armR=165, elbR=70)
    fh(0, m + 0.3, "alfredo", 540, "EU ODEIO...", pop=False)
    fh(1, m + 0.5, "alfredo", 540, "...QUANDO O BETO", y=G + 30)
    sh(m, B1[7], "bairro", cl(540, "alfredo", 3.0), cl(540, "alfredo", 3.2), cast=["alfredo"])
    ui(tag(w(7, "franja"), B1[7], "LEVANTOU A FRANJA"))
    sfx((m + 0.3, "ui_pop", 0.5))

    # ===================================================================== 9. "I hate... when Beto is sad." (L8)
    t = B0[8]
    m = w(8, "quando") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="moved", armR=165, elbR=70)
    fh(0, t, "alfredo", 540, "EU ODEIO...", pop=False)
    fh(1, m, "alfredo", 540, "QUANDO O BETO FICA TRISTE", y=G + 30)
    sh(t, m + 0.6, "bairro", cl(540, "alfredo", 3.0), cl(540, "alfredo", 3.2), cast=["alfredo"])
    P["T0"].at(m + 0.6, 0, x=-3000)
    P["T1"].at(m + 0.6, 0, x=-3000)
    put("alfredo", m + 0.6, 680, expr="moved", flip=-1, armL=60, elbL=40, armR=60, elbR=40, lean=-8)
    put("beto", m + 0.6, 400, expr="moved", armL=60, elbL=40, armR=60, elbR=40, lean=8)
    f.effect(m + 0.6, "hearts", B1[8] - m, x=540, y=G - 700, s=1.2)
    sh(m + 0.6, B1[8], "bairro", two(540, z=1.15), two(540, z=1.22), cast=["alfredo", "beto"])
    ui(tag(m, B1[8], "...QUANDO O BETO FICA TRISTE"))
    sfx((m, "ding", 0.6), (m + 0.6, "ui_pop", 0.4))

    # ===================================================================== 10. tag that friend (L9)
    t = B0[9]
    tc = w(9, "amigo")
    clear(t)
    put("beto", t, 380, expr="joy", **ARMS_UP)
    put("alfredo", t, 700, expr="joy", flip=-1, **ARMS_UP)
    cap(t, "alfredo", 700)
    fh(0, t + 0.2, "beto", 380, "MEU MELHOR AMIGO")
    f.effect(t + 0.1, "confetti", END - t, x=540, y=G - 1000, s=1.2)
    sh(t, END, "praca", two(540, z=1.1), two(540, z=1.17), cast=["beto", "alfredo"])
    ui(tag(t + 0.1, BLACK, "MARCA AQUELE AMIGO!"))
    sfx((t + 0.1, "ding", 0.5), (tc, "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="MARCA!", msg="MARCA SEU MELHOR AMIGO")))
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


SECTIONS = [(0,"light"),(B0[4],"dark"),(B0[7],"light"),(B0[9],"light")]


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
