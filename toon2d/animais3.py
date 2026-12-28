"""'Os animais falam', part 3 of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice animais3 && python -m toon2d.beto_voice animais3      word timings
python -m toon2d.animais3 --check                                            check_*.jpg
python -m toon2d.animais3                                                    out.mp4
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
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "animais3")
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
              "policial", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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

    bal("bpelo", "PELO MENOS VOCÊ")
    bal("bgosta", "GOSTA DE MIM.")
    bal("bpode", "O REX PODE VIR")
    bal("bquiser", "QUANDO QUISER...")
    bal("btamb", "E EU TAMBÉM.")
    bal("bcuid", "BETO, CUIDADO!")
    bal("bvai", "O ALFREDO VAI ME")
    bal("broub", "ROUBAR...")
    bal("bsofa", "O LUGAR NO SOFÁ!")
    TOP = (540, G - 495, 1.0)                                      # people low, room for a card on top
    SIT = dict(armL=30, elbL=60, armR=30, elbR=60)

    def sit(n, t, x, **kw):
        put(n, t, x, y=G - 70, squash=0.86, **dict(SIT, **kw))

    def hop(t0, t1, x0, x1, n=6, h=90):
        """Rex runs from x0 to x1, bouncing n times."""
        P["rex"].at(t0, 0, x=x0, y=G)
        P["rex"].at(t0, t1 - t0, "lin", x=x1)
        d = (t1 - t0) / n
        for k in range(n):
            P["rex"].at(t0 + k * d, d / 2, y=G - h)
            P["rex"].at(t0 + k * d + d / 2, d / 2, y=G)

    # ===================================================================== 1. Rex crosses the city, jumps in the window (L0)
    t = 0.0
    m = w(0, "e") - 0.1
    clear(t)
    P["rex"].at(t, 0, s=0.9, flip=1, face="happy", pose="stand")
    hop(t, m, -100, 1200, n=5)
    f.effect(0.1, "speed", m, x=540, y=G - 300, s=1.0)
    sh(t, m, "cidade_noite", two(540, z=0.95), two(540, z=1.0), cast=[])
    ui(tag(0.05, m, "PARTE 3"))
    sfx((0.05, "whoosh", 0.5))
    tj = w(0, "pulou")
    clear(m)
    P["mans"].at(m, 0, x=540, y=G - 60, s=0.85)
    P["rex"].at(m, 0, x=100, y=G, s=0.7, flip=1, face="happy", pose="stand")
    P["rex"].at(tj, 0.5, "out", x=430, y=G - 520)
    P["rex"].at(tj + 0.5, 0, x=-3000)
    f.effect(tj + 0.5, "puf", 0.6, x=430, y=G - 620, s=1.0)
    sh(m, B1[0], "bairro_noite", two(540, z=0.8), two(540, z=0.86), cast=[])
    ui(tag(w(0, "janela"), B1[0], "A JANELA DO ALFREDO"))
    sfx((tj, "whoosh", 0.5), (tj + 0.5, "ui_pop", 0.5))

    # ===================================================================== 2. inside, Alfredo is crying (L1)
    t = B0[1]
    clear(t)
    P["lustre"].at(t, 0, x=540, y=G - 1700, s=1.0, ph=0.0)
    P["lustre"].at(t, B1[1] - t, "lin", ph=B1[1] - t)
    P["sofa"].at(t, 0, x=540, y=G, s=0.9)
    sit("alfredo", t, 540, expr="cry")
    sh(t, B1[1], "sala_casa", two(540, z=1.0), two(540, z=1.12), cast=["alfredo"])
    lab(1, t + 0.05, "ALFREDO", 540, n="alfredo", top=G - 610)
    ui(tag(w(1, "chorando"), B1[1], "CHORANDO"))
    sfx((w(1, "chorando"), "deflate", 0.4))

    # ===================================================================== 3. nobody at school wanted to be his friend (L2)
    t = B0[2]
    clear(t)
    put("alfredo", t, 540, expr="sad", **PLEAD)
    for n, x, x1 in (("e1", 250, -200), ("e2", 820, 1300), ("e3", 380, -150)):
        put(n, t, x, expr="angry", flip=1 if x1 > x else -1)
        A[n].walk(t + 0.4, B1[2], x1)
    sh(t, B1[2], "escola", two(540, z=1.0), two(540, z=1.1), cast=["alfredo", "e1", "e2", "e3"])
    ui(tag(w(2, "amigo"), B1[2], "SEM AMIGOS"))
    sfx((t + 0.4, "whoosh", 0.3))

    # ===================================================================== 4. Rex lies in his lap and licks his face (L3)
    t = B0[3]
    m = w(3, "e") - 0.1
    clear(t)
    P["sofa"].at(t, 0, x=540, y=G, s=0.9)
    sit("alfredo", t, 540, expr="cry")
    P["rex"].at(t, 0, x=1200, y=G, s=0.7, flip=-1, face="happy", pose="stand", wag=0.0, z=400)
    P["rex"].at(t + 0.1, 0.5, "out", x=560, y=G - 420)
    P["rex"].at(t + 0.6, 0.2, y=G - 260)
    P["rex"].at(t + 0.6, 0, pose="lie")
    A["alfredo"].at(t + 0.8, 0.2, expr="shock")
    sh(t, m, "sala_casa", two(540, z=1.0), two(540, z=1.06), cast=["alfredo"])
    ui(tag(w(3, "colo"), m, "NO COLO"))
    sfx((t + 0.1, "whoosh", 0.4))
    clear(m)
    P["sofa"].at(m, 0, x=540, y=G, s=0.9)
    sit("alfredo", m, 540, expr="shock")
    A["alfredo"].at(w(3, "lambeu") + 0.2, 0.2, expr="joy")
    P["rex"].at(m, 0, x=560, y=G - 260, s=0.7, flip=-1, face="happy", pose="lie", wag=0.0, z=400)
    P["rex"].at(m, B1[3] - m, "lin", wag=(B1[3] - m) * 3)
    f.effect(w(3, "lambeu"), "hearts", B1[3] - w(3, "lambeu"), x=540, y=G - 700, s=1.0)
    sh(m, B1[3], "sala_casa", cl(540, "alfredo", 1.5, y=G - 70), cl(540, "alfredo", 1.62, y=G - 70), cast=["alfredo"])
    ui(tag(w(3, "lambeu"), B1[3], "LAMBEU!"))
    sfx((w(3, "lambeu"), "ui_pop", 0.5))

    # ===================================================================== 5. Alfredo smiles: "at least you like me" (L4)
    t = B0[4]
    m = w(4, "gosta") - 0.1
    clear(t)
    P["sofa"].at(t, 0, x=540, y=G, s=0.9)
    sit("alfredo", t, 540, expr="moved")
    P["rex"].at(t, 0, x=560, y=G - 260, s=0.7, flip=-1, face="happy", pose="lie", wag=0.0, z=400)
    P["rex"].at(t, B1[4] - t, "lin", wag=(B1[4] - t) * 3)
    f.effect(t + 0.1, "hearts", B1[4] - t, x=540, y=G - 700, s=1.0)
    sh(t, B1[4], "sala_casa", cl(540, "alfredo", 1.3, y=G - 70), cl(540, "alfredo", 1.45, y=G - 70), cast=["alfredo"])
    bub("bpelo", w(4, "pelo") - 0.05, m, 540, 420)
    bub("bgosta", m, B1[4], 540, 420)

    # ===================================================================== 6. Beto at the window, thinking (L5)
    t = B0[5]
    clear(t)
    P["mans"].at(t, 0, x=760, y=G - 60, s=0.85)
    put("beto", t, 330, expr="worried", tilt=8, **SHRUG)
    f.effect(t + 0.3, "quest", B1[5] - t, x=450, y=G - 580, s=1.0)
    sh(t, B1[5], "bairro_noite", two(450, z=1.05), two(450, z=1.15), cast=["beto"])
    ui(tag(w(5, "pensando"), B1[5], "PENSANDO..."))
    sfx((t + 0.3, "ui_question", 0.4))

    # ===================================================================== 7. next day he knocks: "Rex can come... and me too" (L6)
    t = B0[6]
    m = w(6, "o") - 0.1
    clear(t)
    P["mans"].at(t, 0, x=540, y=G - 60, s=0.85)
    put("beto", t, 150, expr="smile")
    A["beto"].walk(t + 0.05, w(6, "bateu"), 560)
    for k in range(3):
        A["beto"].at(w(6, "bateu") + 0.2 * k, 0.1, armR=110 + 20 * (k % 2), elbR=60)
    sh(t, m, "largo", two(540, z=0.8), two(540, z=0.86), cast=["beto"])
    ui(tag(w(6, "seguinte"), w(6, "bateu"), "NO DIA SEGUINTE"))
    sfx((w(6, "bateu"), "wood_knock", 0.6))
    clear(m)
    put("beto", m, 330, expr="smile", **POINT)
    A["beto"].talk(m + 0.05, B1[6] - 0.1)
    put("alfredo", m, 760, expr="worried", flip=-1)
    A["alfredo"].at(w(6, "também"), 0.15, "back", expr="joy", jump=0.2, **ARMS_UP)
    A["alfredo"].at(w(6, "também") + 0.35, 0.2, jump=0.0)
    sh(m, B1[6], "largo", two(540, z=1.15), two(540, z=1.25), cast=["beto", "alfredo"])
    bub("bpode", m + 0.05, w(6, "quando") - 0.1, 400, 500)
    bub("bquiser", w(6, "quando") - 0.1, w(6, "e") - 0.1, 400, 500)
    bub("btamb", w(6, "e") - 0.1, B1[6], 400, 500)
    sfx((w(6, "também"), "ding", 0.5))

    # ===================================================================== 8. the three play ball all afternoon (L7)
    t = B0[7]
    tb = (t + B1[7]) / 2
    clear(t)
    put("beto", t, 220, expr="joy", hold=AN.bola, **HOLD)
    A["beto"].at(tb, 0.2, hold=None, **ARMS_UP)
    put("alfredo", t, 860, expr="joy", flip=-1, **ARMS_UP)
    A["alfredo"].at(tb, 0.2, hold=AN.bola, **HOLD)
    P["rex"].at(t, 0, x=540, y=G, s=0.8, flip=1, face="happy", pose="stand", wag=0.0)
    P["rex"].at(t, B1[7] - t, "lin", wag=(B1[7] - t) * 3)
    P["rex"].at(tb - 0.2, 0.25, "out", y=G - 200)
    P["rex"].at(tb + 0.05, 0.25, y=G)
    P["rex"].at(tb, 0, flip=-1)
    f.effect(t + 0.2, "sparkle", B1[7] - t, x=540, y=G - 700, s=1.0)
    sh(t, B1[7], "praca", two(540, z=0.95), two(540, z=1.02), cast=["beto", "alfredo"])
    ui(tag(w(7, "três"), B1[7], "OS TRÊS JUNTOS"))
    sfx((tb, "whoosh", 0.4), (t + 0.2, "laugh_crowd", 0.2))

    # ===================================================================== 9. next year, at noon, Rex finally finishes the sentence (L8)
    t = B0[8]
    m = w(8, "rex") - 0.1
    clear(t)
    P["clock"].at(t, 0, x=540, y=G - 880, s=1.1, txt="11:59", col=0xFF3B3B)
    P["clock"].at(w(8, "meio-dia"), 0, txt="12:00")
    P["rex"].at(t, 0, x=540, y=G, s=0.85, flip=1, face="happy", pose="stand", wag=0.0)
    put("beto", t, 220, expr="joy", **PLEAD)
    put("alfredo", t, 860, expr="joy", flip=-1, **PLEAD)
    sh(t, m, "house_simple", TOP, push(TOP, 1.05), cast=["beto", "alfredo"])
    ui(tag(w(8, "ano"), m, "1 ANO DEPOIS"))
    sfx((w(8, "meio-dia"), "ding", 0.6))
    clear(m)
    P["rex"].at(m, 0, x=720, y=G, s=1.3, flip=-1, face="effort", pose="stand")
    sh(m, B1[8], "house_simple", two(540, y=G + 60, z=1.5), two(540, y=G + 60, z=1.6), cast=[])
    ui(tag(w(8, "frase"), B1[8], "ELE VAI FALAR!"))

    # ===================================================================== 10. "Beto, watch out!" (L9)
    t = B0[9]
    clear(t)
    P["rex"].at(t, 0, x=720, y=G, s=1.3, flip=-1, face="effort", pose="stand")
    sh(t, B1[9], "house_simple", two(540, y=G + 60, z=1.6), two(540, y=G + 60, z=1.7), cast=[])
    bub("bcuid", t + 0.05, B1[9], 540, 560)
    sfx((t + 0.05, "ui_pop", 0.6))

    # ===================================================================== 11. "Alfredo is going to steal... my spot on the sofa!" (L10)
    t = B0[10]
    m = w(10, 5) - 0.1
    clear(t)
    P["rex"].at(t, 0, x=720, y=G, s=1.3, flip=-1, face="effort", pose="stand")
    sh(t, m, "house_simple", two(540, y=G + 60, z=1.7), two(540, y=G + 60, z=1.8), cast=[])
    bub("bvai", t + 0.05, w(10, "roubar") - 0.05, 540, 560)
    bub("broub", w(10, "roubar") - 0.05, m, 540, 560)
    f.shake(w(10, "roubar"), 0.3, 10)
    sfx((w(10, "roubar"), "boom", 0.3))
    clear(m)
    P["sofa"].at(m, 0, x=600, y=G, s=0.9)
    sit("alfredo", m, 600, expr="smug", armL=150, elbL=10, armR=150, elbR=10)
    P["rex"].at(m, 0, x=200, y=G, s=0.8, flip=1, face="sad", pose="stand")
    sh(m, B1[10], "sala_casa", two(500, z=1.0), two(500, z=1.08), cast=["alfredo"])
    bub("bsofa", m + 0.05, B1[10], 380, 700)
    sfx((m + 0.05, "ui_pop", 0.5))

    # ===================================================================== 12. ...and he really did (L11)
    t = B0[11]
    clear(t)
    P["sofa"].at(t, 0, x=600, y=G, s=0.9)
    sit("alfredo", t, 600, expr="smug", armL=150, elbL=10, armR=150, elbR=10)
    P["rex"].at(t, 0, x=280, y=G, s=0.8, flip=1, face="sad", pose="lie")
    put("beto", t, 960, expr="joy", flip=-1)
    f.effect(t + 0.2, "sweat", 1.5, x=280, y=G - 250, s=0.8)
    sh(t, END, "sala_casa", two(560, z=0.95), two(560, z=1.05), cast=["alfredo", "beto"])
    ui(tag(w(11, "roubou"), BLACK, "E ROUBOU MESMO!"))
    sfx((w(11, "roubou"), "laugh_crowd", 0.35))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="FIM!", msg="ME SEGUE PRA MAIS SÉRIES")))
    sfx((BLACK + 0.3, "whoosh", 0.5))
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0,"dark"),(B0[3],"light")]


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
