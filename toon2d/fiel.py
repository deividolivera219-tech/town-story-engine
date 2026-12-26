"""'Eu sou fiel', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice fiel && python -m toon2d.beto_voice fiel      word timings
python -m toon2d.fiel --check                                            check_*.jpg
python -m toon2d.fiel                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "fiel")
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
    import copy
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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

    bal("btrai", "TRAI ELA, BETO!")
    bal("bsaber", "ELA NUNCA VAI SABER!")
    bal("bbaile", "BORA PRO BAILE!")
    RULES = []
    TOP = (540, G - 495, 1.0)
    RING = dict(hold=QA.anel, **HOLD)

    # ===================================================================== 1. hook: in this town everyone has cheated (L0)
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

    # ===================================================================== 2. except me, because I'm no player (L1)
    t = B0[1]
    tm = w(1, "moleque") - 0.1
    clear(t)
    put("beto", t, 540, expr="proud", **FISTS)
    A["beto"].at(tm, 0.15, "back", jump=0.25, expr="smug")
    A["beto"].at(tm + 0.25, 0.2, jump=0.0)
    f.effect(t + 0.1, "shine", B1[1] - t, x=540, y=G - 500, s=1.2)
    sh(t, B1[1], "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    lab(0, t + 0.05, "BETO", 540)
    ui(tag(t + 0.1, tm, "MENOS EU"), pow_(tm, B1[1], "NÃO SOU MOLEQUE!"))
    sfx((t + 0.1, "ding", 0.5), (tm, "ui_pop", 0.6))

    # ===================================================================== 3. I've dated Letícia for three years (L2)
    t = B0[2]
    clear(t)
    put("beto", t, 400, expr="love", lean=5, armR=50, elbR=30)
    put("leticia", t, 670, expr="love", flip=-1, lean=-5, armL=50, elbL=30)
    P["heart"].at(t, 0, x=535, y=G - 760, s=0.1, split=0.0)
    P["heart"].at(t + 0.1, 0.4, "back", s=0.45)
    f.effect(t + 0.2, "hearts", B1[2] - t, x=535, y=G - 600, s=1.0)
    sh(t, B1[2], "praca", two(540, z=1.2), two(540, z=1.28), cast=["beto", "leticia"])
    lab(1, w(2, "letícia"), "LETÍCIA", 670, n="leticia")
    ui(tag(w(2, "três"), B1[2], "3 ANOS JUNTOS"))
    sfx((t + 0.1, "ding", 0.5))

    # ===================================================================== 4. best friend Alfredo whispering: "cheat on her!" (L3)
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
    A["beto"].at(w(3, 11), 0.2, expr="worried")
    A["beto"].at(w(3, 14), 0.2, expr="angry")
    sh(m, B1[3], "praca", two(480, z=1.25), two(480, z=1.32), cast=["beto", "alfredo"])
    bub("btrai", w(3, 11), w(3, 14) - 0.05, 700, 560, side=-1)
    bub("bsaber", w(3, 14), B1[3], 700, 560, side=-1)
    sfx((w(3, 11), "ui_pop", 0.5), (w(3, 14), "ui_pop", 0.5))

    # ===================================================================== 5. he called me to the dance every friday (L4)
    t = B0[4]
    clear(t)
    for n, x, fl in (("alfredo", 540, 1), ("e1", 200, 1), ("e2", 880, -1)):
        put(n, t, x, expr="joy", flip=fl, **ARMS_UP)
        for j in range(6):
            A[n].at(t + 0.35 * j, 0.15, armL=150 if j % 2 else 110, armR=110 if j % 2 else 150, lean=8 if j % 2 else -8)
    f.effect(t + 0.1, "confetti", B1[4] - t, x=540, y=G - 1000, s=1.3)
    sh(t, B1[4], "party", two(540, z=1.0), two(540, z=1.07), cast=["alfredo", "e1", "e2"])
    bub("bbaile", t + 0.1, B1[4], 540, 540)
    ui(tag(w(4, "toda"), B1[4], "TODA SEXTA"))
    sfx((t + 0.1, "laugh_crowd", 0.3))

    # ===================================================================== 6. and I always said the same: "I'm faithful." (L5)
    t = B0[5]
    tf = w(5, "eu") - 0.05
    clear(t)
    put("beto", t, 380, expr="neutral", **FISTS)
    put("alfredo", t, 760, expr="smug", flip=-1, **PLEAD)
    A["beto"].at(tf, 0.2, expr="proud")
    A["alfredo"].at(tf + 0.3, 0.2, expr="sad", **SHRUG)
    f.effect(tf, "shine", B1[5] - tf, x=380, y=G - 450, s=1.2)
    sh(t, tf, "praca", two(560, z=1.15), two(560, z=1.22), cast=["beto", "alfredo"])
    sh(tf, B1[5], "praca", cl(380, "beto", 1.4), cl(380, "beto", 1.55), cast=["beto", "alfredo"])
    ui(tag(w(5, "sempre"), tf, "SEMPRE A MESMA RESPOSTA"), pow_(tf, B1[5], "EU SOU FIEL."))
    sfx((tf, "ding", 0.6))

    # ===================================================================== 7. one day I bought a ring, to propose (L6)
    t = B0[6]
    ta = w(6, "anel") - 0.1
    m = w(6, "ia") - 0.1
    clear(t)
    put("beto", t, 540, expr="happy", **HOLD)
    A["beto"].at(ta, 0, hold=QA.anel, expr="joy")
    f.effect(ta, "sparkle", m - ta, x=600, y=G - 450, s=1.0)
    sh(t, m, "mercado_rua", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    put("beto", m, 540, expr="love", **RING)
    P["heart"].at(m, 0, x=540, y=G - 830, s=0.1, split=0.0)
    P["heart"].at(m + 0.05, 0.4, "back", s=0.5)
    f.effect(m, "hearts", B1[6] - m, x=540, y=G - 700, s=1.0)
    sh(m, B1[6], "mercado_rua", two(540, z=1.15), two(540, z=1.22), cast=["beto"])
    ui(pow_(ta, m, "UM ANEL!"), tag(m + 0.1, B1[6], "PEDIR EM CASAMENTO"))
    sfx((ta, "ding", 0.6), (m + 0.1, "ui_pop", 0.5))

    # ===================================================================== 8. I rang her doorbell... (L7)
    t = B0[7]
    tc = w(7, "campainha")
    clear(t)
    P["door"].at(t, 0, x=720, y=G, s=1.0, lock=0.0, open=0.0, knock=0.0)
    put("beto", t, 330, expr="happy", **RING)
    A["beto"].at(tc - 0.1, 0.2, lookx=0.8)
    f.effect(tc, "burst", 0.5, x=470, y=G - 600, s=0.7)
    sh(t, B1[7], "house_simple", two(520, z=1.0), two(540, z=1.07), cast=["beto"])
    ui(tag(tc, B1[7], "DING DONG..."))
    sfx((tc, "ding", 0.6), (tc + 0.4, "ding", 0.5))

    # ===================================================================== 9. and who opened the door... Alfredo (L8)
    t = B0[8]
    ta = w(8, "alfredo") - 0.1
    clear(t)
    P["door"].at(t, 0, x=720, y=G, s=1.0, lock=0.0, open=0.0, knock=0.0)
    P["door"].at(w(8, "abriu"), 0.3, open=1.0)
    put("beto", t, 330, expr="happy", **RING)
    put("alfredo_mol", w(8, "abriu"), 720, expr="smug", flip=-1, z=-50)
    A["beto"].at(ta, 0.15, expr="shock", hold=None, **ARMS_UP)
    sh(t, ta, "house_simple", two(520, z=1.0), two(540, z=1.05), cast=["beto", "alfredo_mol"])
    sh(ta, B1[8], "house_simple", cl(720, "alfredo_mol", 1.4), cl(720, "alfredo_mol", 1.6), cast=["alfredo_mol"])
    f.shake(ta, 0.4, 16)
    ui(pow_(ta, B1[8], "O ALFREDO?!"))
    sfx((w(8, "abriu"), "door_open", 0.6), (ta, "boom", 0.7))

    # ===================================================================== 10. in flip-flops... and wearing MY hoodie (L9)
    t = B0[9]
    m = w(9, "e") - 0.1
    clear(t)
    P["door"].at(t, 0, x=540, y=G, s=1.0, lock=0.0, open=1.0, knock=0.0)
    put("alfredo_mol", t, 540, expr="smug", z=-50)
    P["chin"].at(t, 0, x=500, y=G + 10, s=0.8, rot=0.0)
    P["chin2"].at(t, 0, x=585, y=G + 10, s=0.8, rot=0.0)
    sh(t, m, "house_simple", (540, G - 120, 2.0), (540, G - 120, 2.15), cast=["alfredo_mol"])
    sh(m, B1[9], "house_simple", cl(540, "alfredo_mol", 1.3), cl(540, "alfredo_mol", 1.45), cast=["alfredo_mol"])
    f.effect(w(9, "moletom"), "burst", 0.5, x=540, y=G - 400, s=1.0)
    ui(tag(t + 0.1, m, "DE CHINELO..."), pow_(w(9, "moletom"), B1[9], "COM O MEU MOLETOM!"))
    sfx((t + 0.1, "ui_pop", 0.5), (w(9, "moletom"), "boom", 0.5))

    # ===================================================================== 11. what would you do in my place? (L10)
    t = B0[10]
    tc = w(10, "comenta")
    clear(t)
    put("beto", t, 540, expr="cry", **RING)
    P["heart"].at(t, 0, x=540, y=G - 800, s=0.5, split=0.0)
    P["heart"].at(t + 0.3, 0.4, "back", split=1.0)
    f.effect(t + 0.2, "rain", END - t, x=540, y=G - 900, s=1.0)
    sh(t, END, "bairro_noite", cl(540, "beto", 1.2), push(cl(540, "beto", 1.2), 1.08), cast=["beto"])
    ui(tag(t + 0.1, tc, "O QUE VOCÊ FARIA?"), tag(tc, BLACK, "COMENTA AÍ!"))
    sfx((t + 0.3, "boom", 0.4), (tc, "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="O QUE VOCÊ FARIA?")))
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


SECTIONS = [(0,"light"),(B0[6],"light"),(B0[7],"dark"),(B0[10],"dark")]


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
