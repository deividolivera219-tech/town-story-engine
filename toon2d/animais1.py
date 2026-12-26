"""'Os animais falam', part 1 of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice animais1 && python -m toon2d.beto_voice animais1      word timings
python -m toon2d.animais1 --check                                            check_*.jpg
python -m toon2d.animais1                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "animais1")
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

    bal("boi", "OI, GENTE!")
    bal("bmiau", "EU FALO!")
    bal("bronca", "ELA RONCA!")
    bal("bperuca", "E USA PERUCA!")
    bal("bracao", "RAÇÃO DE NOVO?!")
    bal("bpao", "EU QUERO PÃO!")
    bal("bcuid", "BETO, CUIDADO!")
    bal("bvai", "O ALFREDO VAI ME...")
    bal("bau", "AU! AU!")
    bal("bnao", "NÃÃÃO!")
    RULES = []
    TOP = (540, G - 495, 1.0)                                      # people low, room for a card on top

    # ===================================================================== 1. hook: the animals talk (L0)
    t = 0.0
    clear(t)
    P["rex"].at(t, 0, x=210, y=G, s=0.8, flip=1, face="happy", pose="stand")
    P["rex"].at(0.3, 0.15, "back", y=G - 120)
    P["rex"].at(0.55, 0.2, y=G)
    P["rex"].at(t, B1[0], "lin", wag=B1[0] * 3)
    P["parrot"].at(t, 0, x=900, y=G - 380, s=0.75, flip=-1, ph=0.0)
    P["parrot"].at(t, B1[0], "lin", ph=B1[0])
    P["cat"].at(t, 0, x=650, y=G, s=0.7, flip=-1, mouth=1.0, happy=1.0)
    sh(t, B1[0], "bairro", two(540, z=1.0), two(540, z=1.1), cast=[])
    bub("boi", 0.3, B1[0], 300, 820, side=1)
    bub("bmiau", 1.2, B1[0], 800, 560, side=-1)
    RULES.append(rule(0.05, B1[0], "OS ANIMAIS FALAM 1 MINUTO POR ANO"))
    sfx((0.3, "ui_pop", 0.6), (0.5, "bird", 0.5), (1.2, "ui_pop", 0.5))

    # ===================================================================== 2. one day a year, one minute (L1)
    t = B0[1]
    m = w(1, "e") - 0.1
    clear(t)
    P["clock"].at(t, 0, x=540, y=G - 560, s=1.3, txt="1 DIA", col=0x51CF66)
    put("e1", t, 300, expr="worried")
    put("e2", t, 780, expr="worried", flip=-1)
    sh(t, m, "praca", two(540, z=0.95), two(540, z=1.02), cast=["e1", "e2"])
    ui(tag(w(1, "dia"), m, "1 DIA POR ANO"))
    sfx((t + 0.1, "ui_drop", 0.5))
    clear(m)
    P["clock"].at(m, 0, x=540, y=G - 560, s=1.5, txt="1:00", col=0xFF3B3B)
    for k in range(4):
        P["clock"].at(m + 0.5 + 0.5 * k, 0, txt="0:%02d" % (59 - 15 * k))
    put("e1", m, 300, expr="shock")
    put("e2", m, 780, expr="shock", flip=-1)
    sh(m, B1[1], "praca", two(540, z=1.0), two(540, z=1.1), cast=["e1", "e2"])
    ui(tag(w(1, "minuto"), B1[1], "SÓ 1 MINUTO!"))
    sfx((m + 0.1, "ui_toggle", 0.5))

    # ===================================================================== 3. noon: the whole city stops to listen (L2)
    t = B0[2]
    m = w(2, "a") - 0.1
    clear(t)
    P["clock"].at(t, 0, x=540, y=G - 640, s=1.4, txt="11:59", col=0xFF3B3B)
    P["clock"].at(w(2, "meio-dia"), 0, txt="12:00")
    put("beto", t, 540, expr="worried")
    A["beto"].at(w(2, "meio-dia"), 0.15, "back", expr="shock", jump=0.2)
    A["beto"].at(w(2, "meio-dia") + 0.3, 0.2, jump=0.0)
    sh(t, m, "avenida", two(540, z=1.0), two(540, z=1.08), cast=["beto"])
    ui(tag(w(2, "meio-dia"), m, "MEIO-DIA"))
    sfx((w(2, "meio-dia"), "ding", 0.6))
    CROWD = (("e1", 120), ("e3", 320), ("homem", 540), ("senhora", 760), ("e5", 960))
    clear(m)
    for n, x in CROWD:
        put(n, m, x, expr="shock", flip=1 if x < 540 else -1, armL=40, elbL=150, armR=40, elbR=150)
    sh(m, B1[2], "avenida", two(540, z=0.9), two(540, z=0.98), cast=[n for n, _ in CROWD])
    ui(tag(w(2, "parava"), B1[2], "TODO MUNDO PAROU"))
    sfx((m + 0.1, "ui_toggle", 0.4))

    # ===================================================================== 4. the neighbour's parrot tells her secrets (L3)
    t = B0[3]
    m = w(3, "contou") - 0.1
    clear(t)
    P["parrot"].at(t, 0, x=330, y=G - 380, s=1.1, flip=1, ph=0.0)
    P["parrot"].at(t, B1[3] - t, "lin", ph=B1[3] - t)
    put("senhora", t, 760, expr="smile", flip=-1)
    A["senhora"].at(m + 0.2, 0.15, "back", expr="shock", jump=0.15)
    A["senhora"].at(m + 0.5, 0.2, jump=0.0)
    sh(t, m, "sala_casa", two(540, z=1.05), two(540, z=1.12), cast=["senhora"])
    ui(tag(w(3, "papagaio"), m, "O PAPAGAIO"))
    sfx((t + 0.2, "bird", 0.6))
    clear(m)
    P["parrot"].at(m, 0, x=430, y=G - 380, s=1.2, flip=1, ph=0.0)
    P["parrot"].at(m, B1[3] - m, "lin", ph=B1[3] - m)
    put("senhora", m, 800, expr="cry", flip=-1, **PLEAD)
    put("e1", m, 160, expr="joy")
    sh(m, B1[3], "sala_casa", two(500, z=1.1), two(500, z=1.18), cast=["senhora", "e1"])
    tm = (m + B1[3]) / 2
    bub("bronca", m + 0.05, tm, 420, 640)
    bub("bperuca", tm, B1[3], 420, 640)
    sfx((m + 0.05, "ui_pop", 0.5), (tm, "ui_pop", 0.5), (tm + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 5. the baker's cat complains about the food (L4)
    t = B0[4]
    m = w(4, "reclamando") - 0.1
    clear(t)
    P["cat"].at(t, 0, x=330, y=G, s=0.95, flip=1, mouth=1.0, angry=1.0)
    P["bowl"].at(t, 0, x=660, y=G + 20, s=0.9)
    put("chef", t, 920, expr="worried", flip=-1)
    sh(t, m, "bakery", two(600, z=1.05), two(600, z=1.12), cast=["chef"])
    ui(tag(w(4, "gato"), m, "O GATO DO PADEIRO"))
    bub("bracao", t + 0.4, m, 360, 700)
    sfx((t + 0.4, "ui_pop", 0.5))
    clear(m)
    P["cat"].at(m, 0, x=540, y=G, s=1.4, flip=1, mouth=1.0, angry=1.0)
    P["bowl"].at(m, 0, x=220, y=G + 20, s=1.0)
    sh(m, B1[4], "bakery", two(540, z=1.25), two(540, z=1.35), cast=[])
    bub("bpao", m + 0.05, B1[4], 540, 560)
    f.shake(m + 0.1, 0.3, 10)
    sfx((m + 0.05, "ui_error", 0.5), (m + 0.3, "laugh_crowd", 0.3))

    # ===================================================================== 6. Beto waited all year to hear Rex (L5)
    t = B0[5]
    m = w(5, "pra") - 0.1
    clear(t)
    P["dogh"].at(t, 0, x=830, y=G, s=0.9)
    P["clock"].at(t, 0, x=540, y=G - 640, s=1.2, txt="364", col=0x51CF66)
    P["clock"].at(t + 0.6, 0, txt="200")
    P["clock"].at(t + 1.1, 0, txt="1")
    put("beto", t, 330, expr="worried")
    sh(t, m, "house_simple", TOP, push(TOP, 1.05), cast=["beto"])
    ui(tag(w(5, "ano"), m, "O ANO TODO"))
    sfx((t + 0.6, "ui_toggle", 0.4), (t + 1.1, "ui_toggle", 0.4))
    clear(m)
    P["dogh"].at(m, 0, x=880, y=G, s=0.9)
    P["rex"].at(m, 0, x=640, y=G, s=1.0, flip=-1, face="happy", pose="stand", wag=0.0)
    P["rex"].at(m, B1[5] - m, "lin", wag=(B1[5] - m) * 3)
    put("beto", m, 270, expr="love")
    f.effect(m + 0.2, "hearts", B1[5] - m, x=430, y=G - 560, s=1.0)
    sh(m, B1[5], "house_simple", two(540, z=1.1), two(540, z=1.18), cast=["beto"])
    lab(0, w(5, "rex"), "REX", 640, top=G - 380)
    sfx((w(5, "rex"), "ui_pop", 0.5))

    # ===================================================================== 7. treat, ball and a bone cake (L6)
    t = B0[6]
    t1, t2, t3 = w(6, "petisco"), w(6, "bolinha"), w(6, "bolo")
    clear(t)
    P["table"].at(t, 0, x=700, y=G, s=0.9)
    P["cake"].at(t, 0, x=-3000, y=G - 300, s=0.8)
    P["cake"].at(t3, 0, x=700, y=G - 330, s=0.3)
    P["cake"].at(t3 + 0.01, 0.3, "back", s=0.8)
    put("beto", t, 280, expr="joy", hold=AN.osso, **HOLD)
    A["beto"].at(t2, 0, hold=AN.bola)
    A["beto"].at(t3, 0.15, "back", expr="joy", jump=0.2, **ARMS_UP)
    A["beto"].at(t3 + 0.35, 0.2, jump=0.0)
    sh(t, B1[6], "kitchen", two(500, z=1.05), two(500, z=1.13), cast=["beto"])
    ui(tag(t1, t2, "PETISCO"), tag(t2, t3, "BOLINHA"), tag(t3, B1[6], "BOLO DE OSSO!"))
    f.effect(t3 + 0.05, "sparkle", 1.0, x=700, y=G - 560, s=1.0)
    sfx((t1, "ui_pop", 0.5), (t2, "ui_pop", 0.5), (t3, "ding", 0.6))

    # ===================================================================== 8. noon: Rex opens his mouth (L7)
    t = B0[7]
    m = w(7, "beto") - 0.1
    clear(t)
    P["clock"].at(t, 0, x=540, y=G - 700, s=1.1, txt="12:00", col=0xFF3B3B)
    P["rex"].at(t, 0, x=700, y=G, s=1.0, flip=-1, face="happy", pose="stand", wag=0.0)
    put("beto", t, 300, expr="joy", **PLEAD)
    sh(t, m, "house_simple", two(520, z=1.0), two(560, z=1.1), cast=["beto"])
    ui(tag(w(7, "boca"), m, "ELE VAI FALAR!"))
    sfx((t + 0.1, "ding", 0.6))
    clear(m)
    P["rex"].at(m, 0, x=720, y=G, s=1.3, flip=-1, face="effort", pose="stand", wag=0.0)
    sh(m, B1[7], "house_simple", two(540, y=G + 60, z=1.5), two(540, y=G + 60, z=1.6), cast=[])
    bub("bcuid", m + 0.05, B1[7], 540, 560)
    f.shake(w(7, "cuidado"), 0.3, 10)
    sfx((m + 0.05, "ui_pop", 0.6))

    # ===================================================================== 9. "Alfredo is going to..." (L8)
    t = B0[8]
    m = w(8, "me") + 0.15
    clear(t)
    P["rex"].at(t, 0, x=720, y=G, s=1.3, flip=-1, face="effort", pose="stand")
    sh(t, m, "house_simple", two(540, y=G + 60, z=1.6), two(540, y=G + 60, z=1.7), cast=[])
    bub("bvai", t + 0.02, m, 540, 560)
    clear(m)
    put("alfredo", m, 540, expr="smug", **FISTS)
    sh(m, B1[8], "bairro", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    lab(1, m, "ALFREDO", 540, n="alfredo")
    sfx((m, "boom", 0.4))

    # ===================================================================== 10. ...and the minute was over (L9)
    t = B0[9]
    tm = w(9, "acabou")
    clear(t)
    P["clock"].at(t, 0, x=540, y=G - 700, s=1.1, txt="12:00", col=0xFF3B3B)
    P["clock"].at(tm, 0, txt="12:01")
    P["rex"].at(t, 0, x=700, y=G, s=1.0, flip=-1, face="happy", pose="stand")
    put("beto", t, 300, expr="worried", **PLEAD)
    A["beto"].at(tm, 0.15, "back", expr="shock", jump=0.2, **ARMS_UP)
    A["beto"].at(tm + 0.35, 0.2, jump=0.0)
    f.shake(tm, 0.4, 14)
    sh(t, B1[9], "house_simple", two(520, z=1.0), two(520, z=1.12), cast=["beto"])
    ui(tag(tm, B1[9], "ACABOU!"))
    bub("bnao", tm + 0.3, B1[9], 300, 620)
    sfx((tm, "ui_error", 0.6), (tm + 0.05, "boom", 0.4))

    # ===================================================================== 11. now Rex only barks (L10)
    t = B0[10]
    clear(t)
    P["rex"].at(t, 0, x=700, y=G, s=1.1, flip=-1, face="happy", pose="stand", wag=0.0)
    P["rex"].at(t, B1[10] - t, "lin", wag=(B1[10] - t) * 3)
    put("beto", t, 300, expr="cry")
    sh(t, B1[10], "house_simple", two(520, z=1.1), two(520, z=1.2), cast=["beto"])
    bub("bau", w(10, "latia") - 0.1, B1[10], 720, 600, side=-1)
    sfx((w(10, "latia"), "ui_pop", 0.6), (w(10, "latia") + 0.35, "ui_pop", 0.6))

    # ===================================================================== 12. that night someone opened Beto's gate (L11)
    t = B0[11]
    to = w(11, "abriu")
    clear(t)
    P["gate"].at(t, 0, x=540, y=G, s=0.95, locks=0.0, open=0.0)
    P["gate"].at(to, 0.8, open=1.0)
    f.effect(to + 0.4, "quest", END - to, x=540, y=G - 760, s=1.3)
    sh(t, END, "bairro_noite", two(540, z=0.95), two(540, z=1.1), cast=[])
    ui(tag(to, BLACK, "QUEM FOI?"))
    sfx((to, "door_open", 0.6), (to + 0.4, "ui_question", 0.4))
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


SECTIONS = [(0,"light"),(B0[7],"dark")]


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
