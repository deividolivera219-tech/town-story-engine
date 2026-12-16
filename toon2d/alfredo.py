"""'Beto descobriu que deixava todo mundo super-forte, mas Alfredo era o favorito da cidade!': in a town where love
makes you weak, everyone melts near rich, handsome Alfredo. Beto has the opposite gift: people in love with him get
super-strong. Admirers wreck the city, Beto hides in a supermarket, Alfredo mocks him and leaves in his limousine,
and the girl who loves Beto shows up holding the whole supermarket. Narration: ElevenLabs "Will - Deep, Smooth and
Affectionate".

python -m toon2d.nariz_voice alfredo && python -m toon2d.beto_voice alfredo      word timings
python -m toon2d.alfredo --check                                              check_*.jpg
python -m toon2d.alfredo                                                      out.mp4
"""
import json
import os
import subprocess
import sys
import time

from . import scenes as S
from . import scenes3  # noqa: F401
from . import maejoao  # noqa: F401
from . import monstro  # noqa: F401
from . import heroes  # noqa: F401  (fire / smoke fx, city scenes)
from . import library  # noqa: F401  (coins fx)
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401  (quest fx)
from . import amor_art as AA
from . import nome_art as NA
from . import alfredo_art as AL
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, FLEX, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "alfredo")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 1.5                                            # a beat for the last funny sound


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
LOOKS = AL.looks(dict(ES.LOOKS))

WEAK = dict(armL=2, armR=2, elbL=0, elbR=0, squash=0.8, lean=14, expr="love", shake=0.5)   # legs of jelly
LIE = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80)           # melted on the floor
LIFT = dict(armL=165, elbL=10, armR=165, elbR=10)                                           # something overhead
FANS = ["e1", "e2", "e4", "e6", "e7", "e8"]
TOWN = ["professora", "senhora", "homem", "e5", "desconhecido", "policial"]


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "garota", "rapaz"] + FANS + TOWN
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet, alf, gar, rap = A["beto"], A["alfredo"], A["garota"], A["rapaz"]

    def put(n, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        A[n].at(t, 0, **dict(REST, x=x, y=y, **kw))

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease"):
        if t1 - t0 > 3.0:
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e)
            c2 = push(c1 or c0, 1.2)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props) + list(BAL), e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto", z=2.3, y=G):
        return x, y - 410 * H[n] + 10, z

    def two(x, y=G, z=1.15):
        return x, y - 360, z

    def steps(t0, t1, gap=0.12, g=0.4, kind="step_concrete"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def gone(p, t):
        p.at(t, 0, x=-3000)

    def love(t, x, y=G - 620, s=0.9):
        f.effect(t, "hearts", 1.2, x=x, y=y, s=s)

    def melt(n, t, x, flip=1, d=0.4):
        """Someone in love goes weak: knees give, arms drop, then flops to the floor."""
        A[n].at(t, d, **dict(REST, x=x, y=G, flip=flip, hold=None, **WEAK))

    def grow(n, t, b=1.8, d=0.35):
        A[n].at(t, d, "back", buff=b)
        f.effect(t, "burst", 0.5, x=A[n].value(t)["x"], y=G - 400, s=0.9)
        sfx((t, "grow", 0.6))

    carro = f.prop("carro", AL.carro, x=-3000, y=G, s=1.3, color=0x4DABF7, tilt=0.0, z=-50)
    onibus = f.prop("onibus", AL.onibus, x=-3000, y=G, s=0.8, tilt=0.0, z=-60)
    limo = f.prop("limo", AL.limusine, x=-3000, y=G, s=0.8, door=0.0, flip=1, z=-200)
    merc = f.prop("merc", AL.mercado, x=-3000, y=G, s=0.75, tilt=0.0, z=-90)
    prat = f.prop("prat", AL.prateleira, x=-3000, y=G + 60, s=1.0, z=400)
    predio = f.prop("predio", AL.predio_rachado, x=-3000, y=G - 30, s=0.9, crack=0.0, z=-400)
    ent = f.prop("ent", AL.entulho, x=-3000, y=G + 40, s=1.0, z=200)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bcoit", "COITADO!"), ("btodo", "TODO MUNDO QUER"), ("btodo2", "FICAR PERTO DE MIM..."),
                          ("bfuja", "...E VOCÊ PRECISA"), ("bfuja2", "FUGIR DAS PESSOAS!"), ("bsair", "BETO, QUER SAIR COMIGO?"),
                          ("bolha", "OLHA O QUE EU FAÇO POR VOCÊ!"), ("bpega", "PEGA ELE!"), ("buau", "UAU!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.66):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)
        return key

    RULES = []

    # ===================================================================== 1. the rule: love makes you weak (L0)
    t = 0.0                                                                  # hook: a couple runs into each other
    m1 = w(0, "toda") - 0.05
    put("homem", t, 60, expr="love", lookx=0.6)
    A["homem"].walk(0.02, 1.0, 420, kind="run")
    put("e5", t, 1020, expr="love", flip=-1, lookx=-0.6)
    A["e5"].walk(0.02, 1.0, 660, kind="run")
    love(1.0, 540, G - 650, 1.1)
    melt("homem", 1.1, 420, 1)
    melt("e5", 1.1, 660, -1)
    A["homem"].at(2.2, 0.35, **dict(LIE, x=900, y=G + 60, expr="love"))
    A["e5"].at(2.3, 0.35, **dict(LIE, x=180, y=G + 170, expr="love", flip=-1))
    sh(t, m1, "praca", (540, G - 320, 1.0), (540, G - 300, 1.04), cast=["homem", "e5"], e="out")
    f.effect(0.05, "dust", 0.8, x=60, y=G - 20, s=0.8)
    f.effect(0.05, "dust", 0.8, x=1020, y=G - 20, s=0.8)
    steps(0.02, 1.0, 0.11, 0.35)
    sfx((0.0, "whoosh", 0.5), (1.0, "ui_pop", 0.5), (1.2, "deflate", 0.6), (2.25, "bodyfall", 0.6))
    t = m1                                                                   # the next couple: he sees her...
    m2 = w(0, "perdia") - 0.05
    put("desconhecido", t, 380, expr="love", lookx=0.7, **FISTS)
    put("professora", t, 1100, expr="love", flip=-1)
    A["professora"].walk(t + 0.1, t + 1.6, 760)
    melt("desconhecido", t + 1.8, 380)
    love(t + 0.4, 380, G - 700)
    sh(t, m2, "praca", two(560, z=1.15), push(two(560, z=1.15), 1.1), cast=["desconhecido", "professora"])
    steps(t + 0.1, t + 1.6, 0.2, 0.3)
    sfx((t + 1.8, "deflate", 0.6))
    t = m2                                                                   # ...and loses ALL his strength
    A["desconhecido"].at(t, 0, x=760)
    A["desconhecido"].at(t + 0.3, 0.35, **dict(LIE, x=1000, y=G + 100, expr="love"))
    melt("professora", t + 0.2, 240, 1)
    sh(t, B1[0], "praca", (580, G - 320, 1.1), (580, G - 300, 1.02), cast=["desconhecido", "professora"])
    sfx((t + 0.35, "bodyfall", 0.6))
    ui(pow_(t + 0.3, B1[0], "SEM FORÇA!"))
    RULES.append(rule(0.05, B1[0], "PESSOAS FICAM FRACAS PERTO DE QUEM AMAM"))

    # ===================================================================== 2. couples can barely stand (L1)
    t = B0[1]
    m = w(1, "quando") - 0.05
    for n, x, fl in (("homem", 120, 1), ("e5", 330, -1), ("e7", 760, 1), ("e6", 960, -1)):
        melt(n, t, x, fl, 0.01)
    for k, n in enumerate(("homem", "e5", "e7", "e6")):
        A[n].at(t + 0.4 + k * 0.15, 0.4, lean=-14 if k % 2 else 18)
        A[n].at(t + 1.1 + k * 0.15, 0.4, lean=14 if k % 2 else -10)
    love(t + 0.2, 220, G - 600, 0.7)
    love(t + 0.5, 860, G - 600, 0.7)
    sh(t, m, "avenida", (540, G - 450, 1.0), (540, G - 430, 1.05), cast=["homem", "e5", "e7", "e6"])
    sfx((t + 0.4, "deflate", 0.4), (t + 1.0, "ui_pop", 0.3))
    t = m                                                                    # closer = weaker
    A["e7"].at(t, 0, x=400)
    A["e6"].at(t, 0, x=720)
    A["e7"].at(t + 0.2, 0.6, x=480, squash=0.7)
    A["e6"].at(t + 0.2, 0.6, x=640, squash=0.7)
    A["e7"].at(t + 1.0, 0.4, **dict(LIE, x=1000, y=G + 60, expr="love"))
    A["e6"].at(t + 1.1, 0.4, **dict(LIE, x=120, y=G + 170, expr="love", flip=-1))
    love(t + 0.6, 560, G - 560, 0.9)
    sh(t, B1[1], "avenida", two(560, z=1.2), push(two(560, z=1.2), 1.08), cast=["e7", "e6"])
    sfx((t + 1.05, "bodyfall", 0.5), (t + 1.15, "bodyfall", 0.4))
    RULES.append(rule(B0[1], B1[1], "QUANTO MAIS PERTO, MAIS FRACAS FICAM"))

    # ===================================================================== 3. the most loved man: Alfredo (L2-L3)
    t = B0[2]
    m = w(2, "alfredo") - 0.05
    for k, n in enumerate(TOWN[:4]):
        put(n, t, 160 + k * 260, expr="neutral", lookx=0.5 if k < 2 else -0.5, flip=1 if k < 2 else -1)
    sh(t, m, "avenida", (540, G - 450, 1.0), (540, G - 450, 1.06), cast=TOWN[:4])
    sfx((t + 0.2, "whoosh", 0.4))
    t = m                                                                    # ta-da: Alfredo
    put("alfredo", t, 540, expr="smug", buff=0.9, **FISTS)
    f.effect(t, "rays", 2.0, x=540, y=G - 400, s=1.2)
    f.effect(t + 0.1, "sparkle", 1.0, x=540, y=G - 520, s=1.1)
    sh(t, B1[2], "avenida", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.75), cast=["alfredo"])
    sfx((t, "ui_maximize", 0.6))
    ui(tag(t + 0.1, B1[2], "ALFREDO"))
    t = B0[3]                                                                # everyone loves him
    put("alfredo", t, 540, expr="smug", buff=0.9, **FISTS)
    for k, n in enumerate(TOWN):
        x = (100, 250, 830, 980, 360, 720)[k]
        put(n, t, x, y=G + (0 if k < 4 else 120), expr="love", flip=1 if x < 540 else -1, lookx=0.6 if x < 540 else -0.6)
        love(t + 0.2 + k * 0.15, x, G - 600, 0.6)
    sh(t, B1[3], "avenida", (540, G - 430, 0.95), (540, G - 430, 1.02), cast=["alfredo"] + TOWN)
    sfx((t + 0.2, "laugh_crowd", 0.3))
    RULES.append(rule(B0[3], B1[3], "ALFREDO É AMADO POR PRATICAMENTE TODA A CIDADE"))

    # ===================================================================== 4. handsome, rich, polite, strong (L4)
    t = B0[4]
    m1, m2, m3 = w(4, "rico") - 0.05, w(4, "educado") - 0.05, w(4, "e") - 0.05
    put("alfredo", t, 540, expr="smug", buff=0.9, lookx=0.3, **FISTS)
    f.effect(t + 0.3, "shine", 0.6, x=500, y=G - 640, s=1.0)
    sh(t, m1, "avenida", cl(540, "alfredo", 2.4), cl(540, "alfredo", 2.6), cast=["alfredo"])
    ui(tag(t + 0.1, m1, "BONITO"))
    sfx((t + 0.3, "ui_confirm", 0.4))
    f.effect(m1 + 0.05, "coins", 1.0, x=540, y=G - 500, s=1.0)
    A["alfredo"].at(m1, 0, **dict(REST, x=540, y=G, expr="smug", buff=0.9, **SHRUG))
    sh(m1, m2, "avenida", two(540), push(two(540), 1.08), cast=["alfredo"])
    ui(tag(m1 + 0.05, m2, "RICO"))
    sfx((m1 + 0.1, "plate", 0.3))
    put("alfredo", m2, 600, expr="happy", buff=0.9, flip=-1, **POINT)
    put("senhora", m2, 300, expr="love")
    A["alfredo"].at(m2 + 0.2, 0.3, nod=12)
    sh(m2, m3, "avenida", two(450), push(two(450), 1.06), cast=["alfredo", "senhora"])
    ui(tag(m2 + 0.05, m3, "EDUCADO"))
    love(m2 + 0.3, 300, G - 600, 0.6)
    t = m3
    put("alfredo", t, 540, expr="proud", buff=0.9, **FLEX)
    grow("alfredo", t + 0.6, 2.0)
    sh(t, B1[4], "avenida", (540, G - 460, 1.25), (540, G - 460, 1.4), cast=["alfredo"])
    ui(tag(t + 0.5, B1[4], "EXTREMAMENTE FORTE"))

    # ===================================================================== 5. weak near him; he stays strong (L5-L6)
    t = B0[5]
    m = w(5, "ficavam") - 0.05
    put("alfredo", t, 760, expr="smug", buff=1.2, flip=-1, **FISTS)
    put("homem", t, 0, expr="love", lookx=0.6)
    put("e5", t, -150, expr="love", lookx=0.6)
    A["homem"].walk(t + 0.05, m - 0.2, 360)
    A["e5"].walk(t + 0.05, m - 0.2, 170)
    sh(t, m, "avenida", (480, G - 450, 1.0), (520, G - 450, 1.05), cast=["alfredo", "homem", "e5"])
    steps(t + 0.05, m - 0.2, 0.2, 0.3)
    t = m                                                                    # they try to lift their arms: nothing
    put("alfredo", t, 760, expr="smug", buff=1.2, flip=-1, **FISTS)
    melt("homem", t, 400, 1, 0.01)
    melt("e5", t, 200, 1, 0.01)
    A["homem"].at(t + 0.5, 0.4, armL=70, armR=70, shake=1.2, expr="effort")
    A["homem"].at(t + 1.0, 0.25, armL=2, armR=2, expr="love")
    A["homem"].at(t + 1.5, 0.4, armL=60, armR=60, shake=1.2, expr="effort")
    A["homem"].at(t + 2.0, 0.25, armL=2, armR=2, expr="dizzy")
    A["e5"].at(t + 0.9, 0.4, **dict(LIE, x=60, expr="love", flip=-1))
    love(t + 0.2, 300, G - 560, 0.8)
    sh(t, B1[5], "avenida", two(520, z=1.1), push(two(520, z=1.1), 1.08), cast=["alfredo", "homem", "e5"])
    sfx((t + 0.5, "deflate", 0.5), (t + 1.0, "ui_drop", 0.4), (t + 1.3, "bodyfall", 0.5))
    RULES.append(rule(B0[5], B1[5], "TODOS FICAM FRACOS PERTO DE ALFREDO"))
    t = B0[6]                                                                # and Alfredo loves the attention
    m = w(6, "toda") - 0.05
    put("alfredo", t, 540, expr="smug", buff=1.2, **ARMS_UP)
    for k, n in enumerate(TOWN):
        x = (80, 260, 820, 1000, 370, 710)[k]
        A[n].at(t, 0, **dict(REST, x=x, y=G + (0 if k < 4 else 120), flip=1 if x < 540 else -1, hold=None, **WEAK))
    for k, n in enumerate(("professora", "senhora")):
        A[n].at(t, 0, **dict(LIE, x=(40, 1060)[k], y=(G + 200, G + 260)[k], flip=(-1, 1)[k], expr="love"))
    sh(t, m, "avenida", (540, G - 430, 0.95), (540, G - 430, 1.0), cast=["alfredo"] + TOWN)
    f.effect(t + 0.2, "sparkle", 1.0, x=540, y=G - 560, s=1.0)
    sfx((t + 0.2, "laugh_crowd", 0.3))
    put("alfredo", m, 540, expr="smug", buff=1.2, lookx=0.2, **FLEX)
    sh(m, B1[6], "avenida", cl(540, "alfredo", 2.0), cl(540, "alfredo", 2.2), cast=["alfredo"])
    f.effect(m + 0.1, "shine", 0.6, x=520, y=G - 640, s=1.0)
    RULES.append(rule(B0[6], B1[6], "ALFREDO CONTINUA EXTREMAMENTE FORTE"))

    # ===================================================================== 6. Beto walks by, clueless (L7)
    t = B0[7]
    m = w(7, "condição") - 0.05
    put("beto", t, 100, expr="happy", lookx=0.5)
    bet.walk(t + 0.05, m, 600)
    sh(t, m, "street", (420, G - 450, 1.0), (560, G - 450, 1.04), cast=["beto"])
    steps(t + 0.05, m, 0.22, 0.35)
    put("beto", m, 540, expr="smile")
    f.effect(m + 0.1, "quest", 1.4, x=540, y=G - 560, s=1.0)
    sh(m, B1[7], "street", cl(540, "beto", 1.8), cl(540, "beto", 2.0), cast=["beto"])
    sfx((m + 0.1, "ui_question", 0.5))

    # ===================================================================== 7. the girl lifts a car (L8)
    t = B0[8]
    m1, m2 = w(8, "ficou") - 0.05, w(8, "levantar") - 0.05
    put("beto", t, 330, expr="smile", lookx=0.5)
    put("garota", t, 1100, expr="love", flip=-1, lookx=-0.6)
    gar.walk(t + 0.05, m1 - 0.2, 680)
    carro.at(t, 0, x=900, y=G + 40, tilt=0.0)
    love(t + 0.4, 820, G - 600, 0.7)
    sh(t, m1, "street", (560, G - 450, 1.0), (580, G - 450, 1.05), cast=["beto", "garota"], props=["carro"])
    steps(t + 0.05, m1 - 0.2, 0.2, 0.3)
    put("garota", m1, 680, expr="love", flip=-1, lookx=-0.6)
    grow("garota", m1 + 0.25, 1.9)
    A["garota"].at(m1 + 0.6, 0.3, expr="effort", **FLEX)
    sh(m1, m2, "street", cl(680, "garota", 1.7), cl(680, "garota", 1.85), cast=["garota"])
    t = m2                                                                   # the car goes up
    put("beto", t, 300, expr="shock", lookx=0.6)
    put("garota", t, 700, expr="effort", flip=-1, buff=1.9, armL=10, armR=10)
    carro.at(t, 0, x=760, y=G + 40, tilt=0.0)
    A["garota"].at(t + 0.15, 0.3, "back", expr="joy", **LIFT)
    carro.at(t + 0.15, 0.35, "back", x=700, y=G - 590, tilt=-6)
    f.effect(t + 0.15, "dust", 0.8, x=760, y=G, s=1.2)
    sh(t, B1[8], "street", (540, G - 520, 0.9), (540, G - 520, 0.98), cast=["beto", "garota"], props=["carro"])
    sfx((t + 0.15, "metal_heavy", 0.6), (t + 0.2, "whoosh", 0.4))
    ui(pow_(t + 0.3, B1[8], "UM CARRO?!"))
    RULES.append(rule(B0[8], B1[8], "PESSOAS APAIXONADAS POR BETO FICAM EXTREMAMENTE FORTES PERTO DELE"))

    # ===================================================================== 8. Beto is scared (L9)
    t = B0[9]
    put("beto", t, 540, expr="shock", armL=150, elbL=120, armR=150, elbR=120)
    bet.at(t + 0.1, 0.25, "back", jump=70)
    bet.at(t + 0.4, 0.25, jump=0)
    sh(t, B1[9], "street", cl(540, "beto", 2.2), cl(540, "beto", 2.5), cast=["beto"])
    sfx((t + 0.1, "fiiiu", 0.4))
    f.shake(t + 0.1, 0.3, 14)
    gone(carro, B1[9])

    # ===================================================================== 9. everyone in love with him gets strong (L10)
    t = B0[10]
    m = w(10, "ficavam") - 0.05
    put("beto", t, 540, expr="worried")
    for k, n in enumerate(FANS[:4]):
        x = (-150, 60, 1020, 1230)[k]
        put(n, t, x, expr="love", flip=1 if x < 540 else -1, lookx=0.6 if x < 540 else -0.6)
        A[n].walk(t + 0.1, m - 0.1, (230, 380, 700, 850)[k])
        love(t + 0.4 + k * 0.2, (230, 380, 700, 850)[k], G - 600, 0.6)
    sh(t, m, "street", (540, G - 450, 1.0), (540, G - 450, 1.05), cast=["beto"] + FANS[:4])
    steps(t + 0.1, m - 0.1, 0.15, 0.35)
    for k, n in enumerate(FANS[:4]):                                         # closer = bigger muscles
        x = (230, 380, 700, 850)[k]
        put(n, m, x, expr="love", flip=1 if x < 540 else -1, buff=0.3)
        A[n].at(m + 0.2 + k * 0.25, 0.3, "back", buff=(1.0, 1.9, 1.9, 1.0)[k], expr="effort", **FLEX)
        sfx((m + 0.2 + k * 0.25, "grow", 0.4))
    put("beto", m, 540, expr="worried")
    sh(m, B1[10], "street", two(540, z=1.0), push(two(540, z=1.0), 1.08), cast=["beto"] + FANS[:4])
    RULES.append(rule(B0[10], B1[10], "QUANTO MAIS PERTO DE BETO, MAIOR A FORÇA"))

    # ===================================================================== 10. at first: incredible! (L11)
    t = B0[11]
    put("beto", t, 540, expr="joy", **ARMS_UP)
    bet.at(t + 0.1, 0.25, "back", jump=60)
    bet.at(t + 0.4, 0.25, jump=0)
    f.effect(t + 0.1, "sparkle", 1.0, x=540, y=G - 520, s=1.1)
    f.effect(t, "rays", 2.0, x=540, y=G - 400, s=1.0)
    sh(t, B1[11], "street", cl(540, "beto", 1.9), cl(540, "beto", 2.1), cast=["beto"])
    sfx((t + 0.1, "ui_confirm", 0.5))
    ui(pow_(t + 0.2, B1[11], "INCRÍVEL!"))

    # ===================================================================== 11. dozens of admirers compete (L12)
    t = B0[12]
    m = w(12, "começaram") - 0.05
    put("beto", t, 540, expr="worried")
    for k, n in enumerate(FANS + ["garota", "rapaz"]):
        x = (40, 200, 360, 720, 880, 1040, 260, 820)[k]
        put(n, t, x, y=G + (120 if k >= 6 else 0), expr="love", buff=1.6, flip=1 if x < 540 else -1,
            lookx=0.6 if x < 540 else -0.6, **(FLEX if k % 2 else ARMS_UP))
        love(t + 0.1 + k * 0.12, x, G - 620, 0.5)
    sh(t, m, "avenida", (540, G - 440, 0.92), (540, G - 440, 0.98), cast=["beto"] + FANS + ["garota", "rapaz"])
    sfx((t + 0.1, "laugh_crowd", 0.4))
    put("beto", m, 540, expr="shock", armL=150, elbL=120, armR=150, elbR=120)
    put("e2", m, 250, expr="angry", buff=1.8, **FISTS)
    put("e4", m, 830, expr="angry", buff=1.8, flip=-1, **FISTS)
    A["e2"].at(m + 0.3, 0.2, x=330, **dict(POINT, armR=90))
    A["e4"].at(m + 0.3, 0.2, x=750, armL=90, elbL=0)
    A["e2"].at(m + 0.8, 0.3, x=200, lean=-20)
    f.effect(m + 0.45, "burst", 0.4, x=540, y=G - 500, s=1.0)
    sh(m, B1[12], "avenida", two(540, z=1.05), push(two(540, z=1.05), 1.08), cast=["beto", "e2", "e4"])
    sfx((m + 0.45, "punch", 0.6), (m + 0.8, "whoosh", 0.4))

    # ===================================================================== 12. a bus goes up; the city breaks (L13)
    t = B0[13]
    m = w(13, "enquanto") - 0.05
    put("rapaz", t, 540, expr="effort", buff=2.0, **LIFT)
    onibus.at(t, 0, x=540, y=G + 40, tilt=0.0)
    onibus.at(t + 0.1, 0.4, "back", y=G - 640, tilt=5)
    put("beto", t, 150, expr="shock", lookx=0.6)
    sh(t, m, "avenida", (540, G - 560, 0.88), (540, G - 560, 0.95), cast=["rapaz", "beto"], props=["onibus"])
    sfx((t + 0.1, "metal_heavy", 0.7), (t + 0.15, "bus_pass", 0.4))
    f.effect(t + 0.1, "dust", 0.9, x=540, y=G, s=1.4)
    bub("bolha", t + 0.5, m, 420, G - 1000, side=1, s=1.0)
    t = m                                                                    # others wreck the city to impress him
    m2 = w(13, "tentando") - 0.05
    predio.at(t, 0, x=760, crack=0.0)
    ent.at(t, 0, x=-3000)
    put("e6", t, 420, expr="effort", buff=1.9, flip=1, **POINT)
    A["e6"].at(t + 0.3, 0.2, armR=95, elbR=0, lean=12)
    predio.at(t + 0.4, 0.1, crack=1.0)
    f.effect(t + 0.4, "burst", 0.5, x=650, y=G - 500, s=1.2)
    f.effect(t + 0.5, "smoke", 1.6, x=760, y=G - 700, s=1.0)
    sh(t, m2, "avenida", (580, G - 520, 0.95), (580, G - 520, 1.02), cast=["e6"], props=["predio"])
    sfx((t + 0.4, "punch", 0.7), (t + 0.5, "metal", 0.4))
    f.shake(t + 0.4, 0.4, 20)
    t = m2
    ent.at(t, 0, x=760)
    predio.at(t, 0, x=-3000)
    put("e8", t, 340, expr="joy", buff=1.9, **ARMS_UP)
    put("beto", t, 820, expr="cry", flip=-1, armL=150, elbL=120, armR=150, elbR=120)
    f.effect(t + 0.1, "fire", 1.6, x=760, y=G - 120, s=0.8)
    f.effect(t, "smoke", 1.6, x=600, y=G - 800, s=1.2)
    sh(t, B1[13], "avenida", (580, G - 450, 1.0), (580, G - 450, 1.06), cast=["e8", "beto"], props=["ent"])
    sfx((t + 0.1, "bodyfall", 0.5))
    ui(pow_(t + 0.2, B1[13], "CAOS!"))
    gone(ent, B1[13])
    RULES.append(rule(B0[13], B1[13], "O AUMENTO DE FORÇA PODE PROVOCAR DESTRUIÇÃO"))

    # ===================================================================== 13. the town turns on Beto (L14)
    t = B0[14]
    m = w(14, "começaram") - 0.05
    for k, n in enumerate(TOWN):
        x = (120, 300, 480, 660, 840, 1000)[k]
        put(n, t, x, y=G + (100 if k % 2 else 0), expr="angry", flip=-1, lookx=-0.3, **(FISTS if k % 2 else POINT))
    sh(t, m, "avenida", (540, G - 440, 0.95), (540, G - 440, 1.02), cast=TOWN)
    bub("bpega", t + 0.3, m + 0.4, 540, G - 860, side=1, s=1.1)
    sfx((t + 0.1, "laugh_crowd", 0.0))
    t = m                                                                    # the chase
    put("beto", t, 700, expr="cry", flip=1)
    bet.walk(t, B1[14], 1000, kind="run")
    for k, n in enumerate(TOWN[:4]):
        put(n, t, -200 - k * 170, expr="angry", flip=1, **POINT)
        A[n].walk(t, B1[14], 700 - k * 170, kind="run")
    f.effect(t, "speed", B1[14] - t)
    sh(t, B1[14], "avenida", (540, G - 450, 0.95), (640, G - 450, 0.95), cast=["beto"] + TOWN[:4])
    steps(t, B1[14], 0.1, 0.4)

    # ===================================================================== 14. he hides in the supermarket (L15)
    t = B0[15]
    m = w(15, "para") - 0.05
    put("beto", t, -100, expr="cry")
    bet.walk(t, m - 0.1, 830, kind="run")
    sh(t, m, "mercado_rua", (540, G - 520, 0.95), (620, G - 520, 0.98), cast=["beto"])
    steps(t, m - 0.1, 0.1, 0.4)
    sfx((m - 0.2, "door_open", 0.5))
    t = m
    prat.at(t, 0, x=420, y=G + 120, s=1.0)
    put("beto", t, 700, y=G + 30, expr="worried", flip=-1, lookx=-0.6, squash=0.85)
    sh(t, B1[15], "supermercado", (540, G - 480, 1.05), (540, G - 480, 1.1), cast=["beto"], props=["prat"])
    sfx((t + 0.1, "door_close", 0.4), (t + 0.6, "cloth", 0.4))
    ui(tag(t + 0.1, B1[15], "ESCONDIDO..."))

    # ===================================================================== 15. Alfredo, of all people (L16-L17)
    t = B0[16]
    m = w(16, "encontrou") - 0.05
    prat.at(t, 0, x=260, y=G + 120)
    put("beto", t, 470, expr="worried", lookx=0.6)
    bet.walk(t + 0.3, m - 0.2, 620)
    sh(t, m, "supermercado", (480, G - 470, 1.0), (560, G - 470, 1.04), cast=["beto"], props=["prat"])
    steps(t + 0.3, m - 0.2, 0.25, 0.3, "step_tile")
    put("alfredo", m, 540, expr="smug", buff=1.2, **FISTS)
    f.effect(m, "rays", 1.6, x=540, y=G - 400, s=1.0)
    sh(m, B1[16], "supermercado", cl(540, "alfredo", 1.7), cl(540, "alfredo", 1.85), cast=["alfredo"])
    sfx((m, "ui_maximize", 0.5))
    ui(pow_(m + 0.2, B1[16], "ALFREDO?!"))
    t = B0[17]                                                               # everyone around him is jelly
    gone(prat, t)
    put("alfredo", t, 540, expr="smug", buff=1.2, **FISTS)
    for k, n in enumerate(TOWN):
        x = (90, 260, 820, 990, 330, 750)[k]
        if k in (4, 5):
            A[n].at(t, 0, **dict(LIE, x=(40, 1040)[k - 4], y=(G + 170, G + 270)[k - 4], expr="love", flip=(-1, 1)[k - 4]))
        else:
            A[n].at(t, 0, **dict(REST, x=x, y=G, flip=1 if x < 540 else -1, hold=None, **WEAK))
        love(t + 0.2 + k * 0.15, x, G - 600, 0.5)
    sh(t, B1[17], "supermercado", (540, G - 440, 0.95), (540, G - 440, 1.0), cast=["alfredo"] + TOWN)
    sfx((t + 0.3, "deflate", 0.4))

    # ===================================================================== 16. the laugh and the line (L18-L20)
    t = B0[18]
    m = w(18, "deu") - 0.05
    put("beto", t, 300, expr="worried", lookx=0.6)
    put("alfredo", t, 760, expr="neutral", buff=1.2, flip=-1, lookx=-0.6, **FISTS)
    sh(t, m, "supermercado", two(540), push(two(540), 1.06), cast=["beto", "alfredo"])
    put("alfredo", m, 540, expr="joy", buff=1.2, flip=-1, **FISTS)
    A["alfredo"].at(m + 0.2, 0.2, tilt=-8)
    A["alfredo"].at(m + 0.5, 0.2, tilt=6)
    A["alfredo"].at(m + 0.8, 0.2, tilt=-6)
    sh(m, B1[18], "supermercado", cl(540, "alfredo", 2.0), cl(540, "alfredo", 2.2), cast=["alfredo"])
    sfx((m + 0.2, "laugh_crowd", 0.5))
    ui(pow_(m + 0.2, B1[18], "HAHAHA!"))
    t = B0[19]                                                               # "Coitado!"
    put("alfredo", t, 640, expr="smug", buff=1.2, flip=-1, lookx=-0.5, **POINT)
    alf.talk(w(19), w(19) + 0.6)
    sh(t, B1[19], "supermercado", cl(600, "alfredo", 1.8), cl(600, "alfredo", 1.95), cast=["alfredo"])
    bub("bcoit", t + 0.05, B1[19], 560, G - 860, side=1, s=0.8)
    sfx((t + 0.05, "boing", 0.6))
    t = B0[20]
    m = w(20, "você") - 0.05
    put("alfredo", t, 760, expr="smug", buff=1.2, flip=-1, **ARMS_UP)
    put("beto", t, 280, expr="sad", lookx=0.6)
    alf.talk(t + 0.1, m)
    sh(t, m, "supermercado", two(540, z=1.05), push(two(540, z=1.05), 1.06), cast=["alfredo", "beto"])
    bub("btodo", t + 0.05, m, 560, G - 1000, side=1, s=0.85)
    bub("btodo2", t + 0.35, m, 560, G - 850, side=1, s=0.85)
    put("alfredo", m, 760, expr="smug", buff=1.2, flip=-1, **POINT)
    alf.talk(m, w(20, -1) + 0.5)
    put("beto", m, 300, expr="teary", lookx=0.6)
    sh(m, B1[20], "supermercado", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["alfredo", "beto"])
    bub("bfuja", m + 0.05, B1[20], 560, G - 950, side=1, s=0.8)
    bub("bfuja2", m + 0.4, B1[20], 560, G - 815, side=1, s=0.8)
    sfx((w(20, -1) + 0.3, "fiiiu_down", 0.6))

    # ===================================================================== 17. the limousine (L21)
    t = B0[21]
    m1, m2 = w(21, "porta") - 0.05, w(21, "foi") - 0.05
    limo.at(t, 0, x=560, y=G, door=0.0, flip=1)
    put("alfredo", t, 120, expr="smug", buff=1.2, lookx=0.5)
    alf.walk(t + 0.05, m1 - 0.1, 470)
    sh(t, m1, "mercado_rua", (540, G - 450, 0.95), (540, G - 450, 1.0), cast=["alfredo"], props=["limo"])
    steps(t + 0.05, m1 - 0.1, 0.25, 0.3)
    put("alfredo", m1, 420, expr="smug", buff=1.2, **POINT)
    limo.at(m1 + 0.1, 0.4, door=1.0)
    A["alfredo"].at(m1 + 0.9, 0.4, x=520, squash=0.8)
    gone(alf, m2 - 0.05)
    sh(m1, m2, "mercado_rua", (520, G - 380, 1.25), (520, G - 380, 1.32), cast=["alfredo"], props=["limo"])
    sfx((m1 + 0.1, "door_open", 0.5), (m2 - 0.15, "door_close", 0.5))
    limo.at(m2, 0, door=0.0)
    limo.at(m2 + 0.3, B1[21] - m2 - 0.3, "lin", x=2200)
    f.effect(m2 + 0.3, "dust", 0.8, x=400, y=G - 20, s=1.2)
    sh(m2, B1[21], "mercado_rua", (540, G - 450, 0.95), (600, G - 450, 0.95), cast=[], props=["limo"])
    sfx((m2 + 0.3, "whoosh", 0.6))
    ui(tag(m2 + 0.2, B1[21], "TRANQUILAMENTE"))
    gone(limo, B1[21])

    # ===================================================================== 18. humiliated (L22)
    t = B0[22]
    put("beto", t, 540, expr="teary")
    A["beto"].at(t + 0.6, 0.6, squash=0.92, nod=10)
    sh(t, B1[22], "mercado_rua", cl(540, "beto", 2.1), cl(540, "beto", 2.4), cast=["beto"])
    ui(NA.suspense(t, B1[22], 130))
    sfx((t + 0.3, "deflate", 0.4))
    ui(pow_(t + 1.4, B1[22], "HUMILHADO"))

    # ===================================================================== 19. the last disaster (L23-L26)
    t = B0[23]
    m = w(23, "levantando") - 0.05
    put("beto", t, 300, expr="sad")
    put("garota", t, 1150, expr="love", flip=-1, buff=0.5)
    gar.walk(t + 0.1, m - 0.1, 760)
    merc.at(t, 0, x=540, y=G - 20, tilt=0.0, s=0.9)
    love(t + 0.6, 900, G - 620, 0.7)
    sh(t, m, "street", (540, G - 520, 0.92), (560, G - 520, 0.98), cast=["beto", "garota"], props=["merc"])
    steps(t + 0.1, m - 0.1, 0.2, 0.3)
    t = m                                                                    # she lifts the whole supermarket
    put("beto", t, 260, y=G + 120, expr="shock", lookx=0.6)
    put("garota", t, 640, expr="effort", buff=2.2, flip=-1, s=1.15, armL=10, armR=10)
    merc.at(t, 0, x=640, y=G - 20, tilt=0.0, s=0.9)
    A["garota"].at(t + 0.15, 0.35, "back", expr="love", **LIFT)
    merc.at(t + 0.15, 0.45, "back", y=G - 640, tilt=-4, s=0.75)
    f.effect(t + 0.15, "dust", 1.0, x=640, y=G, s=1.8)
    f.shake(t + 0.15, 0.5, 26)
    sh(t, B1[23], "street", (540, G - 700, 0.78), (540, G - 700, 0.82), cast=["beto", "garota"], props=["merc"])
    sfx((t + 0.15, "metal_heavy", 0.8), (t + 0.3, "grow", 0.5))
    ui(pow_(t + 0.5, B1[23], "O SUPERMERCADO INTEIRO?!"))
    t = B0[24]                                                               # "Beto, quer sair comigo?"
    put("garota", t, 640, expr="love", buff=2.2, flip=-1, s=1.15, **LIFT)
    merc.at(t, 0, x=640, y=G - 640, tilt=-4, s=0.75)
    gar.talk(w(25), w(25, -1) + 0.4)
    A["garota"].at(t + 0.2, 0.3, tilt=-8)
    love(t + 0.3, 640, G - 520, 1.0)
    sh(t, B1[25], "street", (600, G - 620, 0.95), (600, G - 620, 1.02), cast=["garota"], props=["merc"])
    bub("bsair", w(25) - 0.05, B1[25], 600, G - 230, side=1, s=1.05)
    sfx((w(25), "ui_pop", 0.5))
    t = B0[26]                                                               # Beto looks at us: his life is over
    put("beto", t, 540, expr="cry", lookx=0.0)
    A["beto"].at(t + 0.4, 0.4, armL=150, elbL=120, armR=150, elbR=120)
    m = (t + END) / 2
    sh(t, m, "street", cl(540, "beto", 2.0), cl(540, "beto", 2.4), cast=["beto"])
    sh(m, END, "street", cl(540, "beto", 2.6), cl(540, "beto", 2.9), cast=["beto"])
    ui(NA.suspense(t, END, 110))
    sfx((w(26, "acabado"), "fiiiu_down", 0.6), (BLACK + 0.1, "boing", 0.7), (BLACK + 0.3, "laugh_crowd", 0.5))
    ui(pow_(BLACK - 0.2, END + 1, "SOCORRO!"))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[12], "epic"), (B0[16], "dark"), (B0[18], "light"), (B0[22], "soft"), (B0[23], "epic"),
            (w(26, "acabado"), "light")]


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
