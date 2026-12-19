"""'Troca de corpo depois da meia-noite', part 1 of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice troca1 && python -m toon2d.beto_voice troca1      word timings
python -m toon2d.troca1 --check                                            check_*.jpg
python -m toon2d.troca1                                                    out.mp4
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
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "troca1")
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

    bal("bmiau", "MIAU!")
    RULES = []

    # ===================================================================== 1. hook: midnight, mom and dad swap (L0)
    t = 0.0
    m = 2.9
    clear(t)
    put("pai", t, 620, **dict(LIE, expr="neutral"))
    put("mae_beto", t, 1060, **dict(LIE, expr="neutral", y=G + 170))
    P["clock"].at(t, 0, x=540, y=G - 860, s=0.8, txt="23:59")
    P["clock"].at(0.3, 0, txt="00:00", col=0xFF3B3B)
    zzz(t, 0.4, 300, G - 200)
    P["zz"].at(0.4, 0, x=-3000)
    swap(0.4, (330, 750))
    put("pai", 0.55, 330, expr="shock", lean=-6, **ARMS_UP)
    put("mae_beto", 0.55, 750, expr="shock", flip=-1, lean=6, **ARMS_UP)
    A["pai"].at(0.55, 0, squash=0.6)
    A["pai"].at(0.57, 0.3, "back", squash=1.0)
    A["mae_beto"].at(0.55, 0, squash=0.6)
    A["mae_beto"].at(0.57, 0.3, "back", squash=1.0)
    lab(0, 0.75, "MÃE", 330, "pai")
    lab(1, 0.85, "PAI", 750, "mae_beto")
    sh(t, m, "quarto_noite", two(540, z=0.95), two(540, z=1.02), cast=["pai", "mae_beto"])
    clear(m)
    put("policial", m, 330, expr="joy", tilt=10, **ARMS_UP)
    A["policial"].at(m + 0.4, 0.2, tilt=-10)
    A["policial"].at(m + 0.8, 0.2, tilt=10)
    A["policial"].at(m + 1.2, 0.2, tilt=-10)
    A["policial"].at(m + 1.6, 0.2, tilt=10)
    put("senhora", m, 760, expr="angry", flip=-1, **POINT)
    lab(0, m + 0.1, "VOVÓ", 330, "policial")
    lab(1, m + 0.2, "POLICIAL", 760, "senhora")
    sh(m, B1[0], "bairro", two(540, z=1.0), two(540, z=1.08), cast=["policial", "senhora"])
    sfx((m + 0.1, "laugh_crowd", 0.25))
    RULES.append(rule(0.05, B1[0], "QUEM DORME DEPOIS DA MEIA-NOITE TROCA DE CORPO"))

    # ===================================================================== 2. the baker in the cat (L1)
    t = B0[1]
    clear(t)
    put("chef", t, 340, expr="dizzy", lean=14, **SHRUG)
    A["chef"].talk(w(1, "gato"), B1[1] - 0.2)
    P["cat"].at(t, 0, x=760, y=G, s=1.0, flip=-1, eyes=1.0, ph=0.0)
    P["cat"].at(t, B1[1] - t, "lin", ph=(B1[1] - t) * 2, tail=1.0)
    lab(0, t + 0.1, "GATO", 340, "chef")
    lab(1, t + 0.25, "PADEIRO", 760, top=G - 470)
    sh(t, B1[1], "bakery", two(560, z=1.05), two(560, z=1.12), cast=["chef"])
    bub("bmiau", w(1, "gato"), B1[1], 300, 520, side=-1)
    sfx((w(1, "gato"), "ui_pop", 0.4))

    # ===================================================================== 3. grandma in the grandson, cane, school (L2)
    t = B0[2]
    m = w(2, "e") - 0.1
    clear(t)
    put("lucas", t, 540, expr="worried", lean=14, hold=VA.bengala, **HOLD)
    lab(0, t + 0.1, "VOVÓ", 540, "lucas")
    sh(t, m, "quarto", cl(540, "lucas", 1.5), cl(540, "lucas", 1.62), cast=["lucas"])
    sfx((t + 0.1, "ui_question", 0.4))
    clear(m)
    put("lucas", m, 280, expr="worried", lean=14, hold=VA.bengala, **HOLD)
    A["lucas"].walk(m, B1[2], 560)
    lab(0, m, "VOVÓ", 280, "lucas")
    labto(0, m, B1[2], 560)
    put("e1", m, 830, expr="joy", flip=-1, **POINT)
    sh(m, B1[2], "escola", two(540, z=1.05), two(560, z=1.1), cast=["lucas", "e1"])
    sfx((m + 0.3, "laugh_crowd", 0.3), (m + 0.5, "wood_knock", 0.3), (m + 1.3, "wood_knock", 0.3))

    # ===================================================================== 4. so everyone slept early (L3)
    t = B0[3]
    clear(t)
    put("e1", t, 620, **LIE)
    put("e2", t, 1060, **dict(LIE, y=G + 170))
    A["e1"].at(t, 0, expr="neutral")
    A["e2"].at(t, 0, expr="neutral")
    P["clock"].at(t, 0, x=540, y=G - 860, s=0.8, txt="21:00", col=0x51CF66)
    zzz(t, B1[3], 300, G - 200)
    sh(t, B1[3], "quarto_noite", two(540, z=0.95), two(540, z=1.02), cast=["e1", "e2"])
    ui(tag(t + 0.2, B1[3], "TODO MUNDO DORME CEDO"))

    # ===================================================================== 5. except Beto, gaming till 00:01 (L4)
    t = B0[4]
    m = w(4, "até") - 0.1
    clear(t)
    put("beto", t, 360, expr="joy", hold=SO.controle, **HOLD)
    A["beto"].at(t + 0.3, 0.15, lean=-6)
    A["beto"].at(t + 0.6, 0.15, lean=6)
    A["beto"].at(t + 0.9, 0.15, lean=-6)
    P["tv"].at(t, 0, x=790, y=G, s=1.0, ph=0.0)
    P["tv"].at(t, m - t, "lin", ph=(m - t) * 3)
    sh(t, m, "quarto_noite", two(560, z=1.1), two(560, z=1.18), cast=["beto"])
    ui(tag(t + 0.1, m, "MENOS O BETO"))
    sfx((t + 0.2, "ui_toggle", 0.3), (t + 0.7, "ui_toggle", 0.3))
    clear(m)
    P["clock"].at(m, 0, x=540, y=G - 560, s=1.6, txt="23:59", col=0xFF3B3B)
    P["clock"].at(w(4, "meia-noite"), 0, txt="00:00")
    P["clock"].at(w(4, "um"), 0, txt="00:01")
    f.shake(w(4, "um"), 0.3, 12)
    sh(m, B1[4], "quarto_noite", (540, G - 560, 1.0), (540, G - 560, 1.12), cast=[])
    sfx((w(4, "meia-noite"), "wood_knock", 0.5), (w(4, "um"), "ui_error", 0.6))

    # ===================================================================== 6. a huge bed, a rich room, the mirror (L5)
    t = B0[5]
    m1 = w(5, "quarto") - 0.1
    m2 = w(5, "espelho") - 0.1
    clear(t)
    P["bed"].at(t, 0, x=540, y=G, s=1.7, feet=1.0, shake=0.0)
    P["bed"].at(t, m1 - t, "lin", shake=(m1 - t) * 2)
    sh(t, m1, "room", two(540, z=0.8), two(540, z=0.86), cast=[])
    ui(tag(w(5, "cama"), m1, "CAMA ENORME"))
    clear(m1)
    P["lustre"].at(m1, 0, x=540, y=G - 1640, s=1.2, ph=0.0)
    P["lustre"].at(m1, m2 - m1, "lin", ph=(m2 - m1))
    P["paint"].at(m1, 0, x=790, y=G - 760, s=0.8)
    P["rug"].at(m1, 0, x=540, y=G + 80, s=1.0)
    P["bed"].at(m1, 0, x=300, y=G, s=1.2, feet=0.0, shake=0.0)
    sh(m1, m2, "room", two(540, z=0.8), two(540, z=0.86), cast=[])
    ui(tag(m1 + 0.1, m2, "QUARTO DE RICO"))
    sfx((m1 + 0.1, "ding", 0.4))
    clear(m2)
    ta = w(5, "alfredo")
    put("alfredo", m2, 300, expr="worried", lookx=0.6)
    A["alfredo"].at(ta, 0.15, "back", expr="shock", jump=0.2, **ARMS_UP)
    A["alfredo"].at(ta + 0.3, 0.2, jump=0.0)
    lab(0, m2 + 0.1, "BETO", 300, "alfredo")
    P["mirror"].at(m2, 0, x=740, y=G, s=0.9, who="alfredo", expr=0.0)
    P["mirror"].at(ta, 0, expr=1.0)
    f.shake(ta, 0.35, 14)
    sh(m2, B1[5], "room", two(520, z=0.95), two(520, z=1.02), cast=["alfredo"])
    ui(pow_(ta + 0.02, B1[5], "ALFREDO?!"))
    sfx((ta, "boom", 0.4), (ta + 0.02, "ui_question", 0.5))

    # ===================================================================== 7. in the body of his worst enemy (L6)
    t = B0[6]
    clear(t)
    put("alfredo", t, 540, expr="cry", **PLEAD)
    lab(0, t + 0.05, "BETO", 540, "alfredo")
    f.effect(t + 0.2, "sweat", B1[6] - t, x=540, y=G - 470, s=1.0)
    sh(t, B1[6], "room", cl(540, "alfredo", 1.55), cl(540, "alfredo", 1.7), cast=["alfredo"])
    ui(tag(t + 0.2, B1[6], "BETO NO CORPO DO ALFREDO"))
    sfx((t + 0.1, "deflate", 0.4))

    # ===================================================================== 8. ...so Alfredo is in Beto's body (L7)
    t = B0[7]
    m = w(7, "então") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="worried", tilt=8, **SHRUG)
    lab(0, t + 0.05, "BETO", 540, "alfredo")
    f.effect(t + 0.4, "quest", 1.2, x=640, y=G - 560, s=1.0)
    sh(t, m, "room", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.62), cast=["alfredo"])
    sfx((t + 0.4, "ui_question", 0.4))
    clear(m)
    P["bed"].at(m, 0, x=760, y=G, s=1.0)
    put("beto", m, 380, expr="smug", **FISTS)
    lab(0, m + 0.3, "ALFREDO", 380, "beto")
    swap(m + 0.05, (380,))
    sh(m, B1[7], "quarto", two(540, z=1.1), two(540, z=1.2), cast=["beto"])

    # ===================================================================== 9. in Beto's house (L8)
    t = B0[8]
    clear(t)
    put("beto", t, 540, expr="smug", lookx=-0.6)
    A["beto"].at(t + 0.5, 0.2, lookx=0.6)
    lab(0, t + 0.05, "ALFREDO", 540, "beto")
    sh(t, B1[8], "house_simple", two(540, z=1.0), two(540, z=1.08), cast=["beto"])
    ui(tag(t + 0.1, B1[8], "NA CASA DO BETO"))

    # ===================================================================== 10. with Beto's mom (L9)
    t = B0[9]
    clear(t)
    put("beto", t, 380, expr="smug", lookx=0.5)
    put("mae_beto", t, 720, expr="joy", flip=-1, **ARMS_UP)
    A["mae_beto"].talk(t + 0.1, B1[9] - 0.1)
    lab(0, t + 0.05, "ALFREDO", 380, "beto")
    sh(t, B1[9], "kitchen", two(550, z=1.1), two(550, z=1.18), cast=["beto", "mae_beto"])
    ui(tag(t + 0.1, B1[9], "COM A MÃE DO BETO"))
    sfx((t + 0.1, "ui_pop", 0.3))

    # ===================================================================== 11. ...and Alfredo had a plan (L10)
    t = B0[10]
    tp = w(10, "plano")
    clear(t)
    put("beto", t, 540, expr="smug", **FISTS)
    A["beto"].at(tp, 0.2, tilt=-8, lookx=0.4)
    lab(0, t + 0.05, "ALFREDO", 540, "beto")
    sh(t, END, "sala_casa", cl(540, "beto", 1.7), cl(540, "beto", 2.1), cast=["beto"], e="out")
    ui(pow_(tp, BLACK + 0.3, "UM PLANO..."))
    sfx((tp, "rise", 0.4))
    ui((BLACK + 0.3, END, PB.parte_f(2, BLACK + 0.3)))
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


SECTIONS = [(0,"light"),(B0[5],"dark")]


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
