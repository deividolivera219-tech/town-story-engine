"""'Mentira faz encolher', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice mentira && python -m toon2d.beto_voice mentira      word timings
python -m toon2d.mentira --check                                            check_*.jpg
python -m toon2d.mentira                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "mentira")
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
        vaso=f.prop("vaso", AN.vaso, x=-3000, y=G, s=1.0, broken=0.0, z=60),
        peixe=f.prop("peixe", AN.peixe, x=-3000, y=G - 400, s=1.0, ph=0.0, flip=1, z=80),
        colher=f.prop("colher", AN.colher, x=-3000, y=G - 300, s=1.0, z=300),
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

    bal("bnmenti", "EU NUNCA MINTO!")
    bal("bpao", "PÃO DE HOJE!")
    bal("bfoi", "FOI VOCÊ?")
    bal("bnao", "NÃO FUI EU.")
    bal("bgato", "FOI O GATO!")
    bal("bfui", "FUI EU!")
    bal("bquebrei", "EU QUEBREI O VASO!")
    RULES = []
    TOP = (540, G - 495, 1.0)

    def shrink(n, t, s, x, y=G):
        A[n].at(t, 0.3, "back", s=s)
        f.effect(t, "puf", 0.5, x=x, y=y - 250 * s, s=0.3 + 0.5 * s)
        sfx((t, "deflate", 0.5))

    # ===================================================================== 1. hook: every lie shrinks you (L0)
    t = 0.0
    te = w(0, "encolher")
    clear(t)
    put("e1", t, 540, expr="smug", **FISTS)
    A["e1"].at(te, 0.15, expr="shock", **ARMS_UP)
    shrink("e1", te, 0.55, 540)
    put("e2", t, 250, expr="neutral")
    A["e2"].at(te + 0.2, 0.15, expr="joy")
    put("e3", t, 830, expr="neutral", flip=-1)
    A["e3"].at(te + 0.2, 0.15, expr="shock")
    sh(t, B1[0], "praca", two(540, z=1.0), two(540, z=1.1), cast=["e1", "e2", "e3"])
    bub("bnmenti", 0.1, te, 540, 620)
    RULES.append(rule(0.05, B1[0], "CADA MENTIRA FAZ VOCÊ ENCOLHER"))

    # ===================================================================== 2. the baker vanishes behind the counter (L1)
    t = B0[1]
    ts = w(1, "sumiu")
    clear(t)
    P["table"].at(t, 0, x=540, y=G, s=0.9)
    put("chef", t, 540, expr="smile", hold=None)
    shrink("chef", w(1, "hoje"), 0.75, 540)
    A["chef"].at(w(1, "hoje"), 0.2, expr="worried")
    shrink("chef", ts, 0.35, 540)
    sh(t, B1[1], "bakery", two(540, z=1.05), two(540, z=1.12), cast=["chef"])
    bub("bpao", t + 0.1, w(1, "hoje") + 0.3, 540, 470)
    ui(tag(ts, B1[1], "SUMIU!"))

    # ===================================================================== 3. Alfredo the size of an ant (L2)
    t = B0[2]
    m = w(2, "tamanho") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    for k in range(3):
        A["alfredo"].at(t + 0.4 + 0.5 * k, 0.3, "back", s=0.8 - 0.25 * k)
    sh(t, m, "escola", two(540, z=1.0), two(540, z=1.06), cast=["alfredo"])
    lab(1, t + 0.05, "ALFREDO", 540, n="alfredo", top=G - 640)
    ui(tag(w(2, "mentia"), m, "MENTIROSO"))
    sfx((t + 0.4, "deflate", 0.4), (t + 0.9, "deflate", 0.4), (t + 1.4, "deflate", 0.4))
    clear(m)
    put("alfredo", m, 540, s=0.12, expr="smug", **FISTS)
    put("e2", m, 200, expr="shock", s=1.0)
    lab(1, m, "ALFREDO", 540, n="alfredo", top=G - 160, s=0.8)
    sh(m, B1[2], "escola", two(450, y=G + 120, z=1.4), two(450, y=G + 120, z=1.5), cast=["alfredo", "e2"])
    ui(tag(w(2, "formiga"), B1[2], "DO TAMANHO DE UMA FORMIGA"))
    sfx((w(2, "formiga"), "laugh_crowd", 0.3))

    # ===================================================================== 4. Beto breaks mom's vase (L3)
    t = B0[3]
    tq = w(3, "quebrou")
    clear(t)
    P["vaso"].at(t, 0, x=720, y=G, s=1.0, broken=0.0)
    P["vaso"].at(tq + 0.15, 0, broken=1.0)
    put("beto", t, 200, expr="joy", hold=AN.bola, **HOLD)
    A["beto"].walk(t + 0.05, tq, 560, kind="run")
    A["beto"].at(tq, 0.15, expr="shock", lean=-12, hold=None, **ARMS_UP)
    f.effect(tq + 0.15, "burst", 0.5, x=720, y=G - 150, s=1.0)
    f.shake(tq + 0.15, 0.35, 14)
    sh(t, B1[3], "sala_casa", two(540, z=1.05), two(540, z=1.12), cast=["beto"])
    ui(tag(w(3, "vaso"), B1[3], "O VASO DA MÃE!"))
    sfx((tq + 0.15, "plate", 0.7))

    # ===================================================================== 5. mom: "was it you?" (L4)
    t = B0[4]
    clear(t)
    put("mae_beto", t, 540, expr="angry", flip=-1, **POINT)
    sh(t, B1[4], "sala_casa", cl(540, "mae_beto", 1.5), cl(540, "mae_beto", 1.65), cast=["mae_beto"])
    bub("bfoi", w(4, "foi") - 0.05, B1[4], 540, 470)

    # ===================================================================== 6. Beto: "it wasn't me" (L5)
    t = B0[5]
    clear(t)
    put("beto", t, 540, expr="worried", **SHRUG)
    f.effect(t + 0.1, "sweat", B1[5] - t, x=640, y=G - 520, s=1.0)
    sh(t, B1[5], "sala_casa", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    bub("bnao", w(5, "não") - 0.05, B1[5], 540, 470)

    # ===================================================================== 7. he shrank on the spot (L6)
    t = B0[6]
    clear(t)
    P["vaso"].at(t, 0, x=900, y=G, s=1.0, broken=1.0)
    put("mae_beto", t, 720, expr="angry", flip=-1)
    A["mae_beto"].at(w(6, "encolheu") + 0.2, 0.15, expr="shock")
    put("beto", t, 330, expr="worried")
    A["beto"].at(w(6, "encolheu"), 0.15, expr="shock", **ARMS_UP)
    shrink("beto", w(6, "encolheu"), 0.65, 330)
    sh(t, B1[6], "sala_casa", two(540, z=1.0), two(540, z=1.08), cast=["beto", "mae_beto"])
    ui(tag(w(6, "encolheu"), B1[6], "ENCOLHEU!"))

    # ===================================================================== 8. "it was the cat!" shrinks again (L7)
    t = B0[7]
    te = w(7, "encolheu")
    clear(t)
    P["cat"].at(t, 0, x=850, y=G, s=0.8, flip=-1, happy=1.0)
    put("beto", t, 380, s=0.65, expr="worried", **POINT)
    A["beto"].at(te, 0.15, expr="shock", **ARMS_UP)
    shrink("beto", te, 0.3, 380)
    sh(t, B1[7], "sala_casa", two(560, z=1.1), two(560, z=1.2), cast=["beto"])
    bub("bgato", t + 0.05, te, 380, 700)
    ui(tag(te, B1[7], "DE NOVO!"))

    # ===================================================================== 9. the cat looks at him, hungry (L8)
    t = B0[8]
    m = w(8, "com") - 0.1
    clear(t)
    P["cat"].at(t, 0, x=700, y=G, s=1.3, flip=-1, happy=0.0, eyes=0.0)
    P["cat"].at(w(8, "olhou"), 0, angry=1.0, mouth=1.0)
    put("beto", t, 300, s=0.3, expr="shock", **ARMS_UP)
    sh(t, m, "sala_casa", two(500, y=G + 80, z=1.2), two(500, y=G + 80, z=1.3), cast=["beto"])
    sfx((w(8, "olhou"), "ui_error", 0.5))
    clear(m)
    P["cat"].at(m, 0, x=560, y=G, s=1.6, flip=-1, angry=1.0, mouth=1.0)
    sh(m, B1[8], "sala_casa", two(540, z=1.3), two(540, z=1.45), cast=[])
    ui(tag(w(8, "fome"), B1[8], "COM FOME!"))
    f.shake(m + 0.1, 0.3, 10)
    sfx((m + 0.1, "boom", 0.4))

    # ===================================================================== 10. he climbs the table and shouts "it was me!" (L9, L10)
    t = B0[9]
    tg = w(9, "gritou")
    clear(t)
    P["table"].at(t, 0, x=540, y=G, s=0.9)
    put("beto", t, 150, s=0.3, expr="effort", z=300)
    A["beto"].at(t + 0.1, 0.25, "out", x=350, y=G - 360)
    A["beto"].at(t + 0.35, 0.25, x=540, y=G - 235)
    A["beto"].at(tg, 0.2, expr="angry", **ARMS_UP)
    P["cat"].at(t, 0, x=930, y=G, s=1.0, flip=-1, angry=1.0, mouth=1.0)
    sh(t, B1[9], "kitchen", two(560, y=G - 120, z=1.15), two(560, y=G - 120, z=1.25), cast=["beto"])
    bub("bfui", w(9, "fui") - 0.05, B1[9], 540, 600)
    sfx((t + 0.1, "whoosh", 0.4))
    t = B0[10]
    clear(t)
    P["table"].at(t, 0, x=540, y=G, s=0.9)
    put("beto", t, 540, y=G - 235, s=0.3, expr="angry", z=300, **ARMS_UP)
    sh(t, B1[10], "kitchen", two(540, y=G + 60, z=1.8), two(540, y=G + 60, z=2.0), cast=["beto"])
    bub("bquebrei", t + 0.05, B1[10], 540, 560)

    # ===================================================================== 11. he grows back at once (L11)
    t = B0[11]
    tc = w(11, "cresceu")
    clear(t)
    put("beto", t, 540, s=0.3, expr="worried")
    A["beto"].at(tc, 0.4, "back", s=1.0, expr="joy", **ARMS_UP)
    f.effect(tc, "sparkle", 1.2, x=540, y=G - 400, s=1.2)
    P["cat"].at(t, 0, x=880, y=G, s=0.8, flip=-1, angry=1.0)
    P["cat"].at(tc + 0.2, 0, angry=0.0, happy=0.0, run=1.0)
    P["cat"].at(tc + 0.2, 0.6, x=1400)
    sh(t, B1[11], "sala_casa", two(560, z=1.0), two(560, z=1.08), cast=["beto"])
    ui(tag(tc, B1[11], "CRESCEU DE VOLTA!"))
    sfx((tc, "grow", 0.6), (tc + 0.1, "ding", 0.5))

    # ===================================================================== 12. mom hugs him... and shrinks a little (L12)
    t = B0[12]
    te = w(12, "encolheu")
    clear(t)
    put("beto", t, 440, expr="love", armL=60, elbL=80, armR=60, elbR=80)
    put("mae_beto", t, 640, expr="moved", flip=-1, armL=60, elbL=80, armR=60, elbR=80)
    f.effect(t + 0.2, "hearts", te - t, x=540, y=G - 650, s=1.0)
    A["mae_beto"].at(te, 0.15, expr="shock")
    shrink("mae_beto", te, 0.85, 640)
    sh(t, B1[12], "sala_casa", two(540, z=1.25), two(540, z=1.35), cast=["beto", "mae_beto"])
    ui(tag(w(12, "pouquinho"), B1[12], "UM POUQUINHO..."))

    # ===================================================================== 13. she had said the vase was cheap (L13)
    t = B0[13]
    clear(t)
    P["vaso"].at(t, 0, x=540, y=G, s=1.2, broken=1.0)
    put("mae_beto", t, 780, s=0.85, expr="worried", flip=-1, **SHRUG)
    put("beto", t, 300, expr="smug", **POINT)
    f.effect(t + 0.2, "sweat", 1.6, x=780, y=G - 420, s=0.9)
    sh(t, END, "sala_casa", two(540, z=1.05), two(540, z=1.12), cast=["beto", "mae_beto"])
    ui(tag(w(13, "barato"), BLACK, "NÃO ERA BARATO!"))
    sfx((w(13, "barato"), "laugh_crowd", 0.35))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="FIM!", msg="ME SEGUE PRA MAIS HISTÓRIAS")))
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


SECTIONS = [(0,"light"),(B0[3],"dark"),(B0[11],"light")]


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
