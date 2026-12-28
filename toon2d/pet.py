"""'Pet do tamanho do amor', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice pet && python -m toon2d.beto_voice pet      word timings
python -m toon2d.pet --check                                            check_*.jpg
python -m toon2d.pet                                                    out.mp4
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
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "pet")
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

    bal("bnem", "ELE NEM GOSTA!")
    bal("brex", "REX!")
    bal("brex2", "REEEX!")
    RULES = []
    TOP = (540, G - 495, 1.0)

    def hop(t0, t1, x0, x1, n=6, h=90):
        """Rex runs from x0 to x1, bouncing n times."""
        P["rex"].at(t0, 0, x=x0, y=G)
        P["rex"].at(t0, t1 - t0, "lin", x=x1)
        d = (t1 - t0) / n
        for k in range(n):
            P["rex"].at(t0 + k * d, d / 2, y=G - h)
            P["rex"].at(t0 + k * d + d / 2, d / 2, y=G)

    # ===================================================================== 1. hook: love makes the pet grow (L0)
    t = 0.0
    ta = w(0, "amor")
    clear(t)
    put("e1", t, 300, expr="love", **PLEAD)
    P["cat"].at(t, 0, x=720, y=G, s=0.45, flip=-1, happy=1.0)
    P["cat"].at(0.4, 0.5, "back", s=0.9)
    P["cat"].at(ta, 0.5, "back", s=1.5)
    f.effect(0.2, "hearts", B1[0] - 0.2, x=420, y=G - 600, s=1.0)
    f.effect(0.4, "sparkle", 0.8, x=720, y=G - 300, s=1.0)
    f.effect(ta, "sparkle", 0.8, x=720, y=G - 400, s=1.2)
    sh(t, B1[0], "praca", two(540, z=0.95), two(540, z=1.02), cast=["e1"])
    RULES.append(rule(0.05, B1[0], "O BICHO TEM O TAMANHO DO AMOR DO DONO"))
    sfx((0.4, "grow", 0.6), (ta, "grow", 0.6))

    # ===================================================================== 2. the neighbour's goldfish, bigger than a bus (L1)
    t = B0[1]
    m = w(1, "era") - 0.1
    clear(t)
    P["peixe"].at(t, 0, x=640, y=G - 620, s=1.0, ph=0.0, flip=-1)
    P["peixe"].at(t, m - t, "lin", ph=m - t)
    put("senhora", t, 260, expr="love", **ARMS_UP)
    f.effect(t + 0.2, "hearts", m - t, x=260, y=G - 560, s=0.9)
    sh(t, m, "praca", two(500, z=0.95), two(500, z=1.02), cast=["senhora"])
    ui(tag(w(1, "peixinho"), m, "O PEIXINHO"))
    clear(m)
    P["peixe"].at(m, 0, x=600, y=G - 700, s=2.6, ph=0.0, flip=-1)
    P["peixe"].at(m, B1[1] - m, "lin", ph=B1[1] - m)
    for n, x in (("e2", 160), ("homem", 400), ("e3", 940)):
        put(n, m, x, expr="shock", flip=1 if x < 540 else -1, **ARMS_UP)
    sh(m, B1[1], "avenida", two(540, z=0.8), two(540, z=0.86), cast=["e2", "homem", "e3"])
    ui(tag(w(1, "ônibus"), B1[1], "MAIOR QUE UM ÔNIBUS!"))
    sfx((m + 0.1, "boom", 0.4))

    # ===================================================================== 3. Alfredo's cat fits in a spoon (L2)
    t = B0[2]
    m = w(2, "cabia") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    sh(t, m, "sala_casa", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.6), cast=["alfredo"])
    lab(1, t + 0.05, "ALFREDO", 540, n="alfredo")
    clear(m)
    P["table"].at(m, 0, x=540, y=G, s=0.9)
    P["colher"].at(m, 0, x=460, y=G - 250, s=1.0)
    sh(m, B1[2], "kitchen", two(540, y=G + 80, z=1.7), two(540, y=G + 80, z=1.85), cast=[])
    ui(tag(w(2, "colher"), B1[2], "NUMA COLHER!"))
    sfx((w(2, "colher"), "laugh_crowd", 0.3))

    # ===================================================================== 4. but Rex was normal size (L3)
    t = B0[3]
    clear(t)
    P["dogh"].at(t, 0, x=880, y=G, s=0.9)
    P["rex"].at(t, 0, x=620, y=G, s=0.9, flip=-1, face="happy", pose="stand", wag=0.0)
    P["rex"].at(t, B1[3] - t, "lin", wag=(B1[3] - t) * 3)
    put("beto", t, 280, expr="smile")
    sh(t, B1[3], "house_simple", two(540, z=1.05), two(540, z=1.15), cast=["beto"])
    lab(0, w(3, "rex"), "REX", 620, top=G - 360)
    ui(tag(w(3, "normal"), B1[3], "TAMANHO NORMAL"))

    # ===================================================================== 5. everyone laughed at Beto (L4)
    t = B0[4]
    clear(t)
    for n, x in (("e1", 150), ("e2", 360), ("alfredo", 900)):
        put(n, t, x, expr="joy", flip=1 if x < 540 else -1, **POINT)
    put("beto", t, 630, expr="sad", flip=-1)
    P["rex"].at(t, 0, x=-3000)
    sh(t, B1[4], "escola", two(540, z=0.95), two(540, z=1.02), cast=["e1", "e2", "alfredo", "beto"])
    bub("bnem", w(4, "beto") - 0.05, B1[4], 300, 560)
    sfx((t + 0.1, "laugh_crowd", 0.4))

    # ===================================================================== 6. one day, Rex ran away (L5)
    t = B0[5]
    clear(t)
    P["gate"].at(t, 0, x=540, y=G, s=1.0, locks=0.0, open=1.0)
    P["rex"].at(t, 0, s=0.8, flip=1, face="sad", pose="stand")
    hop(t + 0.1, B1[5], 460, 1400, n=4)
    sh(t, B1[5], "house_simple", TOP, push(TOP, 1.05), cast=[])
    ui(tag(w(5, "fugiu"), B1[5], "FUGIU!"))
    sfx((t + 0.1, "whoosh", 0.5))

    # ===================================================================== 7. Beto searched the whole city, crying (L6)
    t = B0[6]
    m = w(6, "chorando") - 0.1
    clear(t)
    put("beto", t, 100, expr="cry")
    A["beto"].walk(t + 0.05, m, 900)
    sh(t, m, "avenida", two(540, z=0.95), two(540, z=1.0), cast=["beto"])
    ui(tag(w(6, "cidade"), m, "A CIDADE INTEIRA"))
    clear(m)
    put("beto", m, 540, expr="cry", **ARMS_UP)
    sh(m, B1[6], "praca", cl(540, "beto", 1.5), cl(540, "beto", 1.7), cast=["beto"])
    bub("brex", m + 0.1, w(6, "rex") - 0.05, 540, 470)
    bub("brex2", w(6, "rex") - 0.05, B1[6], 540, 470, s=1.2)
    sfx((w(6, "rex"), "ui_pop", 0.5))

    # ===================================================================== 8. far away, something started to grow (L7)
    t = B0[7]
    tc = w(7, "crescer")
    clear(t)
    P["rex"].at(t, 0, x=540, y=G, s=0.6, flip=-1, face="sad", pose="stand")
    P["rex"].at(w(7, "começou"), B1[7] - w(7, "começou"), "out", s=1.8, face="happy")
    f.effect(tc, "sparkle", 1.0, x=540, y=G - 500, s=1.4)
    f.shake(tc, 0.5, 10)
    sh(t, B1[7], "largo", two(540, z=0.8), two(540, z=0.86), cast=[])
    ui(tag(w(7, "longe"), B1[7], "LONGE DALI..."))
    sfx((w(7, "começou"), "grow", 0.7))

    # ===================================================================== 9. a giant snout at the end of the street (L8)
    t = B0[8]
    clear(t)
    P["rex"].at(t, 0, x=1900, y=G + 200, s=4.0, flip=-1, face="happy", pose="stand", z=-400)
    P["rex"].at(t + 0.2, 1.4, "out", x=1450)
    put("beto", t, 260, expr="cry")
    A["beto"].at(w(8, "gigante"), 0.15, "back", expr="shock", jump=0.2)
    A["beto"].at(w(8, "gigante") + 0.35, 0.2, jump=0.0)
    f.shake(t + 0.3, 0.6, 14)
    sh(t, B1[8], "avenida", two(540, z=0.9), two(540, z=0.96), cast=["beto"])
    ui(tag(w(8, "gigante"), B1[8], "FOCINHO GIGANTE!"))
    sfx((t + 0.3, "boom", 0.6))

    # ===================================================================== 10. it was Rex! bigger than city hall! (L9, L10)
    t = B0[9]
    m = B0[10]
    clear(t)
    P["rex"].at(t, 0, x=820, y=G + 60, s=4.6, flip=-1, face="happy", pose="stand", wag=0.0, z=-400)
    P["rex"].at(t, B1[10] - t, "lin", wag=(B1[10] - t) * 4)
    put("beto", t, 220, expr="joy", **ARMS_UP)
    f.effect(t + 0.1, "confetti", B1[10] - t, x=540, y=G - 1000, s=1.2)
    sh(t, B1[10], "prefeitura", two(560, y=G - 250, z=0.55), two(560, y=G - 250, z=0.6), cast=["beto"])
    ui(tag(t + 0.05, m, "ERA O REX!"), tag(m, B1[10], "MAIOR QUE A PREFEITURA!"))
    sfx((t + 0.05, "ding", 0.6), (m, "boom", 0.4))

    # ===================================================================== 11. he loved him so much he only noticed when he lost him (L11)
    t = B0[11]
    clear(t)
    P["rex"].at(t, 0, x=900, y=G + 40, s=3.0, flip=-1, face="happy", pose="stand", wag=0.0, z=-400)
    P["rex"].at(t, B1[11] - t, "lin", wag=(B1[11] - t) * 4)
    put("beto", t, 280, expr="moved", armL=60, elbL=80, armR=60, elbR=80)
    f.effect(t + 0.2, "hearts", B1[11] - t, x=300, y=G - 600, s=1.2)
    sh(t, B1[11], "avenida", two(500, z=0.95), two(500, z=1.05), cast=["beto"])
    ui(tag(w(11, "perdeu"), B1[11], "AMOR DE VERDADE"))

    # ===================================================================== 12. now Rex sleeps in the city stadium (L12)
    t = B0[12]
    clear(t)
    P["rex"].at(t, 0, x=780, y=G + 40, s=2.2, flip=1, face="happy", pose="lie", z=-400)
    put("beto", t, 130, expr="joy", **POINT)
    zzz(t + 0.2, END, 1100, G - 560)
    sh(t, END, "campo", two(620, z=0.72), two(620, z=0.78), cast=["beto"])
    ui(tag(w(12, "estádio"), BLACK, "NO ESTÁDIO!"))
    sfx((w(12, "estádio"), "laugh_crowd", 0.3))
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


SECTIONS = [(0,"light"),(B0[5],"dark"),(B0[8],"epic"),(B0[11],"light")]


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
