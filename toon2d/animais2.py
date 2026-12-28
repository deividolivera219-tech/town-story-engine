"""'Os animais falam', part 2 of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice animais2 && python -m toon2d.beto_voice animais2      word timings
python -m toon2d.animais2 --check                                            check_*.jpg
python -m toon2d.animais2                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "animais2")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 3.5                                                  # stay under 2:02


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

    bal("bnao", "EU NÃO ROUBEI!")
    bal("bvem", "ELE VEM AQUI")
    bal("btoda", "TODA NOITE!")
    bal("bsei", "SEI...")
    TOP = (540, G - 495, 1.0)                                      # people low, room for a card on top

    def hop(t0, t1, x0, x1, n=6, h=90):
        """Rex runs from x0 to x1, bouncing n times."""
        P["rex"].at(t0, 0, x=x0, y=G)
        P["rex"].at(t0, t1 - t0, "lin", x=x1)
        d = (t1 - t0) / n
        for k in range(n):
            P["rex"].at(t0 + k * d, d / 2, y=G - h)
            P["rex"].at(t0 + k * d + d / 2, d / 2, y=G)

    # ===================================================================== 1. morning: Rex's doghouse is empty (L0)
    t = 0.0
    tv_ = w(0, "vazia")
    clear(t)
    P["dogh"].at(t, 0, x=760, y=G, s=1.1)
    put("beto", t, 80, expr="joy")
    A["beto"].walk(0.05, 1.3, 330, kind="run")
    A["beto"].at(tv_, 0.15, "back", expr="shock", jump=0.25, **ARMS_UP)
    A["beto"].at(tv_ + 0.35, 0.2, jump=0.0)
    f.shake(tv_, 0.35, 12)
    sh(t, B1[0], "house_simple", two(540, z=1.0), two(560, z=1.12), cast=["beto"])
    ui(tag(0.05, tv_, "PARTE 2"), tag(tv_, B1[0], "VAZIA!"))
    sfx((0.05, "whoosh", 0.5), (tv_, "boom", 0.4))

    # ===================================================================== 2. paw prints down the street to Alfredo's mansion (L1)
    t = B0[1]
    m = w(1, "e") - 0.1
    clear(t)
    P["paws"].at(t, 0, x=140, y=G + 110, s=1.0, n=0.0, x2=1100.0)
    P["paws"].at(t, m - t, "lin", n=7.0)
    put("beto", t, 60, expr="angry", lean=14)
    A["beto"].walk(t + 0.1, m, 560)
    sh(t, m, "bairro", two(540, z=0.95), two(560, z=1.0), cast=["beto"])
    ui(tag(w(1, "pegadas"), m, "PEGADAS"))
    sfx((t + 0.1, "whoosh", 0.3))
    clear(m)
    P["mans"].at(m, 0, x=540, y=G - 60, s=0.85)
    P["paws"].at(m, 0, x=-200, y=G + 110, s=1.0, n=7.0, x2=760.0)
    put("beto", m, 200, expr="shock")
    sh(m, B1[1], "largo", two(540, z=0.8), two(540, z=0.86), cast=["beto"])
    ui(tag(w(1, "mansão"), B1[1], "MANSÃO DO ALFREDO"))
    sfx((w(1, "mansão"), "ui_drop", 0.5))

    # ===================================================================== 3. he jumped the wall, ready to fight (L2)
    t = B0[2]
    tj = w(2, "pulou")
    clear(t)
    P["wall"].at(t, 0, x=540, y=G, s=1.0, w=900.0, h=420.0)
    put("beto", t, 160, expr="angry", z=300, **FISTS)
    A["beto"].at(tj, 0.3, "out", x=540, y=G - 520, **ARMS_UP)
    A["beto"].at(tj + 0.3, 0.35, "ease", x=900, y=G, **FISTS)
    f.effect(tj + 0.65, "dust", 0.8, x=900, y=G, s=1.0)
    sh(t, B1[2], "largo", two(540, z=0.85), two(560, z=0.95), cast=["beto"])
    ui(tag(w(2, "brigar"), B1[2], "PRONTO PRA BRIGAR!"))
    sfx((tj, "whoosh", 0.5), (tj + 0.65, "bodyfall", 0.5))

    # ===================================================================== 4. inside: Rex on the sofa eating a steak (L3)
    t = B0[3]
    m = w(3, "comendo") - 0.1
    clear(t)
    P["lustre"].at(t, 0, x=540, y=G - 1700, s=1.0, ph=0.0)
    P["lustre"].at(t, B1[3] - t, "lin", ph=B1[3] - t)
    P["rug"].at(t, 0, x=540, y=G + 80, s=1.0)
    P["sofa"].at(t, 0, x=640, y=G, s=0.8)
    P["rex"].at(t, 0, x=640, y=G - 150, s=0.9, flip=-1, pose="lie", face="happy", wag=0.0)
    put("beto", t, 160, expr="angry", **FISTS)
    A["beto"].at(w(3, "rex"), 0.15, "back", expr="shock", jump=0.2)
    A["beto"].at(w(3, "rex") + 0.35, 0.2, jump=0.0)
    sh(t, m, "sala_casa", two(480, z=0.9), two(480, z=0.96), cast=["beto"])
    ui(tag(w(3, "sofá"), m, "NO SOFÁ!"))
    sfx((w(3, "rex"), "boom", 0.3))
    clear(m)
    P["sofa"].at(m, 0, x=560, y=G, s=1.0)
    P["rex"].at(m, 0, x=600, y=G - 190, s=1.1, flip=-1, pose="lie", face="happy", wag=0.0)
    P["rex"].at(m, B1[3] - m, "lin", wag=(B1[3] - m) * 3)
    P["bife"].at(m, 0, x=300, y=G - 120, s=0.85)
    f.effect(m + 0.1, "sparkle", 1.0, x=300, y=G - 180, s=0.8)
    sh(m, B1[3], "sala_casa", two(500, z=1.3), two(500, z=1.4), cast=[])
    ui(tag(w(3, "bife"), B1[3], "UM BIFE!"))
    sfx((w(3, "bife"), "ding", 0.5))

    # ===================================================================== 5. Alfredo turns red: "I didn't steal him!" (L4)
    t = B0[4]
    m = w(4, "eu") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="shock", **PLEAD)
    f.effect(t + 0.1, "sweat", B1[4] - t, x=640, y=G - 520, s=1.0)
    sh(t, B1[4], "sala_casa", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"])
    lab(1, t + 0.05, "ALFREDO", 540, n="alfredo")
    ui(tag(w(4, "vermelho"), m, "VERMELHO!"))
    bub("bnao", m, B1[4], 540, 290)
    sfx((t + 0.1, "ui_question", 0.4))

    # ===================================================================== 6. "He comes here every night!" (L5)
    t = B0[5]
    m = w(5, "toda") - 0.1
    clear(t)
    P["sofa"].at(t, 0, x=760, y=G, s=0.75)
    P["rex"].at(t, 0, x=760, y=G - 140, s=0.8, flip=-1, pose="lie", face="happy", wag=0.0)
    P["rex"].at(t, B1[5] - t, "lin", wag=(B1[5] - t) * 3)
    put("alfredo", t, 280, expr="worried", **POINT)
    A["alfredo"].talk(t, B1[5] - 0.1)
    sh(t, B1[5], "sala_casa", two(520, z=1.0), two(520, z=1.08), cast=["alfredo"])
    bub("bvem", t + 0.05, m, 300, 620)
    bub("btoda", m, B1[5], 300, 620)

    # ===================================================================== 7. Beto didn't believe it (L6)
    t = B0[6]
    clear(t)
    put("beto", t, 540, expr="smug", tilt=-8, armL=20, elbL=120, armR=20, elbR=120)
    sh(t, B1[6], "sala_casa", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    bub("bsei", t + 0.3, B1[6], 560, 470)
    ui(tag(w(6, "acreditou"), B1[6], "NÃO ACREDITOU"))
    sfx((t + 0.3, "ui_pop", 0.4))

    # ===================================================================== 8. takes Rex home and locks the gate: 3 padlocks (L7)
    t = B0[7]
    m = w(7, "e") - 0.1
    clear(t)
    put("beto", t, 120, expr="angry")
    A["beto"].walk(t + 0.05, m, 620)
    P["rex"].at(t, 0, x=-80, y=G, s=0.8, flip=1, face="sad", pose="stand")
    P["rex"].at(t + 0.05, m - t - 0.05, "lin", x=380)
    sh(t, m, "bairro", two(540, z=1.0), two(560, z=1.05), cast=["beto"])
    sfx((t + 0.1, "whoosh", 0.3))
    clear(m)
    P["gate"].at(m, 0, x=540, y=G, s=1.0, locks=0.0, open=0.0)
    for k, key in enumerate(("portão", "três", "cadeados")):
        P["gate"].at(w(7, key), 0.25, "back", locks=k + 1.0)
        sfx((w(7, key), "metal_heavy", 0.4))
    sh(m, B1[7], "house_simple", TOP, push(TOP, 1.06), cast=[])
    ui(tag(w(7, "três"), B1[7], "3 CADEADOS!"))

    # ===================================================================== 9. midnight: Rex escapes again (L8)
    t = B0[8]
    m = w(8, "rex") - 0.1
    clear(t)
    P["clock"].at(t, 0, x=540, y=G - 880, s=1.1, txt="23:59", col=0xFF3B3B)
    P["clock"].at(w(8, "meia-noite"), 0, txt="00:00")
    P["gate"].at(t, 0, x=540, y=G, s=1.0, locks=3.0, open=0.0)
    sh(t, m, "bairro_noite", TOP, push(TOP, 1.05), cast=[])
    ui(tag(w(8, "meia-noite"), m, "MEIA-NOITE"))
    sfx((w(8, "meia-noite"), "ding", 0.5))
    clear(m)
    P["wall"].at(m, 0, x=540, y=G, s=1.0, w=1200.0, h=300.0)
    P["rex"].at(m, 0, x=200, y=G, s=0.9, flip=1, face="happy", pose="stand")
    P["rex"].at(m + 0.1, 0.35, "out", x=540, y=G - 480)
    P["rex"].at(m + 0.45, 0.35, "ease", x=900, y=G)
    P["rex"].at(m + 0.8, B1[8] - m - 0.8, "lin", x=1400)
    f.effect(m + 0.1, "speed", 1.0, x=540, y=G - 400, s=1.0)
    sh(m, B1[8], "bairro_noite", two(540, z=0.9), two(540, z=0.95), cast=[])
    ui(tag(w(8, "fugiu"), B1[8], "FUGIU DE NOVO!"))
    sfx((m + 0.1, "whoosh", 0.6))

    # ===================================================================== 10. this time Beto followed him (L9)
    t = B0[9]
    m = w(9, "pra") - 0.1
    clear(t)
    hop(t, m, 300, 1300, n=5)
    P["rex"].at(t, 0, flip=1, face="happy", pose="stand", s=0.8)
    put("beto", t, -100, expr="worried", lean=10)
    A["beto"].walk(t + 0.1, m, 600)
    sh(t, m, "cidade_noite", two(540, z=0.95), two(540, z=1.0), cast=["beto"])
    ui(tag(w(9, "atrás"), m, "FOI ATRÁS"))
    sfx((t + 0.1, "whoosh", 0.4))
    clear(m)
    put("beto", m, 540, expr="worried", **SHRUG)
    f.effect(m + 0.2, "quest", END - m, x=660, y=G - 580, s=1.1)
    sh(m, END, "cidade_noite", cl(540, "beto", 1.5), cl(540, "beto", 1.7), cast=["beto"])
    ui(tag(w(9, "aonde"), BLACK, "AONDE ELE VAI?"))
    sfx((m + 0.2, "ui_question", 0.5))
    ui((BLACK + 0.3, END, PB.parte_f(3, BLACK + 0.3)))
    sfx((BLACK + 0.3, "whoosh", 0.5))
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0,"dark"),(B0[3],"light"),(B0[8],"dark")]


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
