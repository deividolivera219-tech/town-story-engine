"""'Beto foi preso por um crime que ainda não cometeu!': in a town where the police dream crimes before they happen,
Beto is arrested over his morning coffee for a bank robbery planned for tomorrow. In the cell, the delegado dreams
he will escape tonight; Beto stays still, trips on the way to get water, the wall collapses and the chase is on.
Caught again, the delegado dreams Beto becomes the town's president and quits on the spot.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice preso && python -m toon2d.beto_voice preso      word timings
python -m toon2d.preso --check                                           check_*.jpg
python -m toon2d.preso                                                   out.mp4
"""
import json
import os
import subprocess
import sys
import time

from . import scenes as S
from . import scenes3  # noqa: F401
from . import maejoao  # noqa: F401
from . import monstro as MS
from . import heroes  # noqa: F401
from . import library  # noqa: F401  (glow, flash, coins fx)
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401
from . import amor_art as AA
from . import nome_art as NA
from . import gato_art as GA
from . import nariz as NZ
from . import preso_art as PR
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "preso")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 2.0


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
LOOKS = PR.looks(dict(ES.LOOKS))
HOLD = dict(armR=40, elbR=95)
CUFF = dict(armL=25, elbL=70, armR=25, elbR=70, hold=MS.algemas)           # hands together in front, cuffed
FALL = dict(lean=86, y=G + 90, armL=175, elbL=0, armR=175, elbR=0, squash=0.9, expr="dizzy")
LIE = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80)
SLEEP = dict(expr="neutral", blink=1.0)
RUN = dict(lean=14, armL=150, armR=-40)
SALUTE = dict(armR=150, elbR=150)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "beto_pres", "policial", "policial2", "policial3", "delegado", "delegado_b", "preso1",
              "preso2", "preso3", "ladrao", "e5", "e1", "senhora"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bt, p1, p2, p3, dl = A["beto"], A["policial"], A["policial2"], A["policial3"], A["delegado"]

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

    def trip(n, t, x, d=0.35, flip=1):
        A[n].at(t, 0.15, lean=25, armL=120, armR=120, expr="shock")
        A[n].at(t + 0.15, d, **dict(REST, x=x, flip=flip, hold=None, **FALL))
        f.effect(t + 0.15 + d, "dust", 0.8, x=x + 250 * flip, y=G + 40, s=1.2)
        sfx((t, "whoosh", 0.5), (t + 0.15 + d, "bodyfall", 0.8))
        f.shake(t + 0.15 + d, 0.3, 14)

    # ------------------------------------------------------------------ props
    cama = f.prop("cama", MS.cama, x=-3000, y=G + 20, s=1.0, z=-100)
    zz = f.prop("zz", PR.zzz, x=-3000, y=G - 500, s=1.0, ph=0.0, a=1.0, z=950)
    bol = f.prop("bol", PR.bolha_f(LOOKS), x=-3000, y=G - 900, s=0.9, a=0.0, kind=0, flip=1, z=960)
    mesa = f.prop("mesa", GA.mesa_cafe, x=-3000, y=G + 30, s=0.9, mess=0.0, z=300)
    door = f.prop("door", PR.porta, x=-3000, y=G, s=1.0, kick=0.0, z=-300)
    carro = f.prop("carro", MS.carro_pol, x=-3000, y=G + 10, s=1.3, flip=1, siren=0.0, z=-200)
    carro2 = f.prop("carro2", MS.carro_pol, x=-3000, y=G + 10, s=1.3, flip=1, siren=0.0, z=-210)
    dp = f.prop("dp", MS.predio, x=-3000, y=G - 30, s=0.9, siren=0.0, z=-400)
    banco = f.prop("banco", PR.banco, x=-3000, y=G - 20, s=0.9, z=-400)
    grade = f.prop("grade", MS.grades, x=540, y=G + 200, s=1.0, z=800)
    wall = f.prop("wall", PR.parede, x=-3000, y=G - 10, s=1.0, fall=0.0, z=-350)
    dogs = [f.prop("dog%d" % k, PR.cachorro, x=-3000, y=G + 30, s=0.9, wag=0.0, flip=1, z=100 + k) for k in range(2)]
    pal = f.prop("pal", lambda c, x, y, s=1.0: NZ.palanque(c, x, y, s, 0.0, "BETO PRESIDENTE"), x=-3000, y=G + 40,
                 s=0.9, z=-100)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bnem", "EU NEM FIZ ISSO AINDA!"), ("bvoce", "VOCÊ VAI ROUBAR"),
                          ("bbanco", "O BANCO AMANHÃ!"), ("bmas", "MAS EU NEM SEI"), ("bonde", "ONDE FICA O BANCO?!"),
                          ("binoc", "SOU INOCENTE!"), ("bfug", "ELE ESTÁ FUGINDO!"), ("bpega", "PEGA ELE!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.8):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    def dream(t0, t1, kind, x, y, s=0.9, flip=1):
        bol.at(t0, 0, x=x, y=y, s=s * 0.6, kind=kind, flip=flip, a=0.0)
        bol.at(t0, 0.35, "back", s=s, a=1.0)
        bol.at(t1 - 0.1, 0.1, a=0.0)
        bol.at(t1, 0, x=-3000)
        sfx((t0, "ui_pop", 0.4))

    def sirens(p, t0, t1):
        p.at(t0, 0, siren=0.0)
        p.at(t1, t1 - t0, "lin", siren=t1 - t0)

    def snore(t0, t1, x, y):
        zz.at(t0, 0, x=x, y=y, ph=0.0, a=1.0)
        zz.at(t0, t1 - t0, "lin", ph=t1 - t0)
        zz.at(t1, 0, x=-3000)

    RULES = []

    # ===================================================================== 1. surprise arrest (L0)
    t = 0.0
    m = w(0, "que") - 0.05
    put("beto", t, 420, expr="cry", lean=-12, shake=0.6, **CUFF)
    put("policial", t, 230, expr="angry", flip=1, armR=80, elbR=20)
    put("policial2", t, 640, expr="angry", flip=-1, armL=80, elbL=20)
    for n, dx in (("beto", 0), ("policial", -190), ("policial2", 220)):
        A[n].walk(0.1, m, 640 + dx)
    carro.at(t, 0, x=980)
    sirens(carro, t, B1[0])
    sh(t, m, "bairro", (560, G - 420, 0.95), (620, G - 420, 1.0), cast=["beto", "policial", "policial2"],
       props=["carro"], e="out")
    bub("bnem", t + 0.2, m, 560, G - 900, side=1, s=0.75)
    steps(0.1, m, 0.18, 0.4)
    sfx((0.0, "metal", 0.6), (0.1, "whoosh", 0.4))
    put("beto", m, 600, expr="cry", lean=-12, shake=0.8, **CUFF)
    sh(m, B1[0], "bairro", cl(600, "beto", 2.0), cl(600, "beto", 2.3), cast=["beto"])
    ui(tag(m + 0.05, B1[0], "PRESO!"))

    # ===================================================================== 2. the law: police dream crimes (L1)
    t = B0[1]
    m1, m2 = w(1, "se") - 0.05, w(1, "preso") - 0.05
    dp.at(t, 0, x=540)
    sirens(dp, t, m1)
    put("policial", t, 230, expr="proud", **SALUTE)
    put("policial2", t, 860, expr="proud", flip=-1, **SALUTE)
    sh(t, m1, "delegacia_noite", (540, G - 560, 0.75), (540, G - 560, 0.8), cast=["policial", "policial2"],
       props=["dp"])
    ui(tag(t + 0.05, m1, "LEI BIZARRA"))
    cama.at(m1, 0, x=540)
    put("policial", m1, 900, y=G - 230, lean=-88, squash=0.85, armL=150, armR=150, **SLEEP)
    snore(m1, m2, 380, G - 560)
    dream(m1 + 0.4, m2, 0, 660, G - 900, 0.9, flip=-1)
    sh(m1, m2, "room_night", (540, G - 560, 0.95), (540, G - 600, 1.0), cast=["policial"], props=["cama", "zz", "bol"])
    put("policial", m2, 300, expr="angry", **POINT)
    put("ladrao", m2, 760, expr="shock", flip=-1, lookx=-0.6, armL=150, armR=150)
    A["policial"].at(m2 + 0.4, 0.3, x=560, armL=60, elbL=10, armR=60, elbR=10)
    A["ladrao"].at(m2 + 0.7, 0.2, **dict(CUFF, expr="cry"))
    sh(m2, B1[1], "avenida", two(560, z=1.1), push(two(560, z=1.1), 1.06), cast=["policial", "ladrao"])
    sfx((m2 + 0.7, "metal", 0.6))
    ui(pow_(m2 + 0.6, B1[1], "PRESO ANTES!"))
    RULES.append(rule(B0[1], m2, "POLICIAIS CONSEGUEM PREVER CRIMES ATRAVÉS DOS SONHOS"))
    RULES.append(rule(m2, B1[1], "QUEM APARECE COMETENDO UM CRIME NO SONHO É PRESO IMEDIATAMENTE"))

    # ===================================================================== the dreams are never wrong (L2)
    t = B0[2]
    m = w(2, "nunca") - 0.05
    put("policial3", t, 900, y=G - 230, lean=-88, squash=0.85, armL=150, armR=150, **SLEEP)
    cama.at(t, 0, x=540)
    snore(t, m, 380, G - 560)
    dream(t + 0.2, m, 0, 700, G - 900, 0.85, flip=-1)
    sh(t, m, "room_night", (540, G - 560, 0.95), (540, G - 560, 1.0), cast=["policial3"], props=["cama", "zz", "bol"])
    put("policial3", m, 540, expr="proud", **FISTS)
    put("ladrao", m, 820, expr="cry", flip=-1, **CUFF)
    put("e5", m, 220, expr="cry", **CUFF)
    sh(m, B1[2], "delegacia_dentro", two(540, z=1.05), push(two(540, z=1.05), 1.06),
       cast=["policial3", "ladrao", "e5"])
    ui(pow_(m + 0.1, B1[2], "100% CERTO!"))
    sfx((m + 0.1, "ui_confirm", 0.5))
    RULES.append(rule(B0[2], B1[2], "A PREVISÃO SEMPRE SE REALIZA"))

    # ===================================================================== 3. coffee... and the door (L3)
    t = B0[3]
    m = w(3, "quando") - 0.05
    mesa.at(t, 0, x=380)
    door.at(t, 0, x=880, kick=0.0)
    put("beto", t, 380, y=G - 40, expr="joy", **dict(HOLD, hold=PR.xicara))
    A["beto"].at(t + 0.6, 0.4, armR=70, elbR=120)
    A["beto"].at(t + 1.2, 0.4, armR=40, elbR=95)
    sh(t, m, "kitchen", (480, G - 480, 1.2), (480, G - 480, 1.26), cast=["beto"], props=["mesa", "door"])
    sfx((t + 0.7, "plate", 0.2))
    ka = w(3, "arrombou")
    put("beto", m, 380, y=G - 40, expr="smile", **dict(HOLD, hold=PR.xicara))
    door.at(ka, 0.2, "back", kick=1.0)
    A["beto"].at(ka + 0.1, 0.2, expr="shock", jump=80, armL=150, armR=150, hold=None)
    A["beto"].at(ka + 0.3, 0.3, jump=0)
    put("policial", m, -3000)
    put("policial", ka + 0.1, 880, expr="angry", flip=-1, **POINT)
    A["policial"].at(ka + 0.1, 0, jump=60)
    A["policial"].at(ka + 0.2, 0.3, "back", jump=0, x=780)
    f.effect(ka + 0.1, "burst", 0.5, x=880, y=G - 400, s=1.4)
    f.shake(ka + 0.1, 0.4, 22)
    sh(m, B1[3], "kitchen", (580, G - 430, 1.0), (600, G - 430, 1.06), cast=["beto", "policial"],
       props=["mesa", "door"])
    sfx((ka + 0.1, "wood_knock", 0.9), (ka + 0.15, "punch", 0.7))
    ui(pow_(ka + 0.1, B1[3], "POLÍCIA!"))

    # ===================================================================== 4. the accusation (L4-L5)
    t = B0[4]
    put("policial", t, 540, expr="angry", flip=-1, **POINT)
    A["policial"].talk(w(4), w(4, -1) + 0.3)
    sh(t, B1[4], "kitchen", cl(540, "policial", 1.8), cl(540, "policial", 2.0), cast=["policial"])
    t = B0[5]
    put("policial", t, 780, expr="angry", flip=-1, **POINT)
    put("beto", t, 260, y=G, expr="shock", lookx=0.6)
    A["policial"].talk(w(5), w(5, -1) + 0.4)
    dream(t + 0.3, B1[5], 1, 300, G - 820, 0.62)
    sh(t, B1[5], "kitchen", two(520, z=1.05), push(two(520, z=1.05), 1.05), cast=["policial", "beto"], props=["bol"])
    bub("bvoce", t + 0.05, B1[5], 760, G - 700, side=-1, s=0.62)
    bub("bbanco", w(5, "banco") - 0.1, B1[5], 760, G - 590, side=-1, s=0.62)
    ui(tag(w(5, "amanhã"), B1[5], "AMANHÃ!"))
    sfx((w(5, "banco"), "ui_error", 0.4))

    # ===================================================================== 5. innocence (L6-L8)
    t = B0[6]
    put("beto", t, 540, expr="worried", shake=0.6, **PLEAD)
    sh(t, B1[6], "kitchen", cl(540, "beto", 2.0), cl(540, "beto", 2.4), cast=["beto"])
    t = B0[7]
    put("beto", t, 540, expr="shock", **SHRUG)
    bt.talk(w(7), w(7, -1) + 0.4)
    f.effect(t + 0.3, "quest", 1.6, x=540, y=G - 620, s=0.9)
    sh(t, B1[7], "kitchen", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    bub("bmas", t + 0.05, B1[7], 540, G - 740, side=1, s=0.6)
    bub("bonde", w(7, "onde") - 0.1, B1[7], 540, G - 640, side=1, s=0.6)
    sfx((t + 0.3, "ui_question", 0.5))
    t = B0[8]
    put("policial", t, 300, expr="smug", **dict(armL=60, elbL=-60, armR=60, elbR=-60))
    put("policial2", t, 780, expr="smug", flip=-1, **dict(armL=60, elbL=-60, armR=60, elbR=-60))
    p1.at(t + 0.3, 0.3, tilt=-10)
    p2.at(t + 0.3, 0.3, tilt=10)
    sh(t, B1[8], "kitchen", two(540, z=1.1), push(two(540, z=1.1), 1.05), cast=["policial", "policial2"])
    ui(pow_(t + 0.1, B1[8], "MENTIRA!"))
    sfx((t + 0.1, "ui_error", 0.6))
    RULES.append(rule(B0[5], B1[8], "NÃO IMPORTA SE A PESSOA AINDA NÃO FEZ NADA"))

    # ===================================================================== 6. to prison (L9)
    t = B0[9]
    m = w(9, "colocado") - 0.05
    dp.at(t, 0, x=540)
    carro.at(t, 0, x=-200, flip=1)
    carro.at(t, 0.8, "out", x=180)
    sirens(carro, t, m)
    put("beto", t, 480, expr="cry", **CUFF)
    put("policial", t, 300, expr="angry", armR=80, elbR=20)
    put("policial2", t, 680, expr="angry", flip=-1, armL=80, elbL=20)
    for n, x in (("beto", 540), ("policial", 360), ("policial2", 740)):
        A[n].walk(t + 0.5, m, x)
    sh(t, m, "delegacia_noite", (540, G - 520, 0.8), (540, G - 520, 0.86), cast=["beto", "policial", "policial2"],
       props=["dp", "carro"])
    ui(tag(t + 0.05, m, "PRISÃO"))
    steps(t + 0.5, m, 0.2, 0.35)
    put("beto", m, 540, expr="worried", **CUFF)
    put("preso1", m, 200, expr="sad")
    put("preso2", m, 860, expr="sad", flip=-1)
    put("preso3", m, 360, y=G + 60, expr="worried")
    A["beto"].at(m, 0, jump=80)
    A["beto"].at(m + 0.1, 0.3, "back", jump=0)
    sh(m, B1[9], "cela", (540, G - 460, 0.95), (540, G - 460, 1.0), cast=["beto", "preso1", "preso2", "preso3"],
       props=["grade"])
    sfx((m, "metal_heavy", 0.7))
    ui(tag(w(9, "vários"), B1[9], "AINDA NÃO FIZERAM NADA"))

    # ===================================================================== 7. the other prisoners (L10-L11)
    t = B0[10]
    m = w(10, "sonhar") - 0.05
    put("preso1", t, 540, expr="worried", **dict(HOLD, hold=PR.conta))
    sh(t, m, "cela", cl(540, "preso1", 1.8), cl(540, "preso1", 2.0), cast=["preso1"], props=["grade"])
    put("preso1", m, 300, expr="sad", **dict(HOLD, hold=PR.conta))
    dream(m + 0.1, B1[10], 2, 680, G - 920, 0.85, flip=-1)
    sh(m, B1[10], "cela", (480, G - 560, 1.2), (480, G - 560, 1.26), cast=["preso1"], props=["grade", "bol"])
    ui(tag(m + 0.1, B1[10], "ESQUECEU A CONTA"))
    t = B0[11]
    m = w(11, "sonhou") - 0.05
    put("preso2", t, 540, expr="worried", **dict(HOLD, hold=PR.vaso))
    sh(t, m, "cela", cl(540, "preso2", 1.8), cl(540, "preso2", 2.0), cast=["preso2"], props=["grade"])
    put("preso2", m, 300, expr="cry", **dict(HOLD, hold=PR.vaso))
    dream(m + 0.1, B1[11], 3, 680, G - 920, 0.85, flip=-1)
    sh(m, B1[11], "cela", (480, G - 560, 1.2), (480, G - 560, 1.26), cast=["preso2"], props=["grade", "bol"])
    ui(tag(m + 0.1, B1[11], "QUEBROU UM VASO"))
    sfx((m + 0.6, "plate", 0.5))

    # ===================================================================== 8. desperation + the delegado (L12)
    t = B0[12]
    m = w(12, "mas") - 0.05
    put("beto", t, 540, expr="cry", **PLEAD)
    sh(t, m, "cela", cl(540, "beto", 1.8), cl(540, "beto", 2.0), cast=["beto"])
    bub("binoc", t + 0.1, m, 540, G - 690, side=1, s=0.6)
    put("delegado", m, 540, expr="smug", **dict(armL=60, elbL=-60, armR=60, elbR=-60))
    sh(m, B1[12], "delegacia_dentro", cl(540, "delegado", 1.5), cl(540, "delegado", 1.75), cast=["delegado"])
    ui(tag(m + 0.05, B1[12], "O DELEGADO"), NA.suspense(m, B1[12]))
    sfx((m + 0.1, "deflate", 0.4))

    # ===================================================================== 9. the new prediction (L13)
    t = B0[13]
    m = w(13, "fugiria") - 0.05
    put("delegado", t, 760, expr="smug", flip=-1, **POINT)
    dream(t + 0.1, B1[13], 4, 350, G - 900, 1.0)
    sh(t, m, "delegacia_dentro", (560, G - 560, 1.05), (560, G - 560, 1.1), cast=["delegado"], props=["bol"])
    put("beto", m, 540, expr="shock", **PLEAD)
    sh(m, B1[13], "cela", cl(540, "beto", 2.0), cl(540, "beto", 2.3), cast=["beto"], props=["grade"])
    ui(tag(m, B1[13], "FUGA HOJE À NOITE!"))
    sfx((m + 0.05, "ui_error", 0.5))

    # ===================================================================== 10. the plan: don't move (L14)
    t = B0[14]
    put("beto", t, 540, expr="effort", armL=0, elbL=0, armR=0, elbR=0)
    bt.at(t + 0.5, 0.2, shake=0.3)
    sh(t, B1[14], "cela", cl(540, "beto", 1.6), cl(540, "beto", 1.9), cast=["beto"])
    ui(pow_(t + 0.2, B1[14], "PARADO!"))
    sfx((t + 0.2, "ui_toggle", 0.5))

    # ===================================================================== 11. the accident (L15)
    t = B0[15]
    m = w(15, "tropeçou") - 0.05
    wall.at(t, 0, x=760, fall=0.0)
    put("beto", t, 160, expr="smile", lookx=0.5, **dict(HOLD, hold=PR.copo))
    bt.walk(t + 0.1, m, 360)
    sh(t, m, "cela", (500, G - 480, 0.95), (520, G - 480, 1.0), cast=["beto"], props=["wall"])
    steps(t + 0.1, m, 0.24, 0.35)
    trip("beto", m, 280, d=0.3)
    wall.at(m + 0.45, 0.15, fall=0.2)
    sh(m, B1[15], "cela", (560, G - 480, 0.95), (560, G - 460, 1.02), cast=["beto"], props=["wall"])
    sfx((m + 0.45, "hit_soft", 0.7))

    # ===================================================================== 12. the wall falls (L16-L18)
    t = B0[16]
    put("beto", t, 280, **FALL)
    wall.at(t + 0.1, 0.9, "out", fall=1.0)
    f.effect(t + 0.3, "dust", 1.2, x=760, y=G - 100, s=2.2)
    f.shake(t + 0.15, 0.6, 26)
    sh(t, B1[16], "cela", (560, G - 500, 0.9), (560, G - 500, 0.95), cast=["beto"], props=["wall"])
    sfx((t + 0.15, "metal_heavy", 0.8), (t + 0.3, "bodyfall", 0.7))
    ui(pow_(t + 0.2, B1[16], "CRASH!"))
    t = B0[17]
    crowd = (("preso1", 220), ("preso3", 540), ("preso2", 860))
    for n, x in crowd:
        put(n, t, x, expr="shock", flip=1 if x < 540 else -1, armL=150, armR=150)
    sh(t, B1[17], "cela", two(540, z=1.05), push(two(540, z=1.05), 1.05), cast=[n for n, _ in crowd],
       props=["grade"])
    t = B0[18]
    put("policial", t, 300, expr="angry", **POINT)
    put("policial2", t, 760, expr="angry", flip=-1, armL=150, armR=150)
    p1.talk(w(18), w(18, -1) + 0.4)
    sh(t, B1[18], "delegacia_dentro", two(540, z=1.1), push(two(540, z=1.1), 1.05), cast=["policial", "policial2"])
    bub("bfug", t + 0.05, B1[18], 540, G - 760, side=1, s=0.8)
    RULES.append(rule(B0[15], B1[18], "A PESSOA PODE PROVOCAR O PRÓPRIO DESTINO TENTANDO EVITÁ-LO"))

    # ===================================================================== 13. the chase (L19-L20)
    t = B0[19]
    m = w(19, "sem") - 0.05
    put("beto", t, 200, expr="shock", **RUN)
    bt.walk(t, m, 820, kind="run")
    sh(t, m, "cidade_noite", (540, G - 430, 0.95), (620, G - 430, 1.0), cast=["beto"], e="lin")
    steps(t, m, 0.12, 0.4)
    put("beto", m, 540, expr="worried", **RUN)
    f.effect(m + 0.1, "quest", 1.4, x=540, y=G - 640, s=0.9)
    f.effect(m, "speed", B1[19] - m, x=540, y=G - 400, s=1.0)
    sh(m, B1[19], "cidade_noite", cl(540, "beto", 1.7), cl(540, "beto", 1.8), cast=["beto"])
    sfx((m + 0.1, "ui_question", 0.5))
    t = B0[20]
    m = w(20, "começou") - 0.05
    put("beto", t, 880, expr="shock", flip=-1, lookx=0.6, **RUN)
    for k, (n, x) in enumerate((("policial", 380), ("policial2", 160), ("policial3", 560))):
        put(n, t, x, expr="angry", **RUN)
        A[n].walk(t, B1[20], x + 360, kind="run")
    bt.walk(t, B1[20], 1240, kind="run")
    for k, d in enumerate(dogs):
        d.at(t, 0, x=-60 - k * 260, wag=0.0)
        d.at(t, B1[20] - t, "lin", x=500 - k * 200, wag=(B1[20] - t) * 3)
    carro.at(t, 0, x=-500, flip=1)
    carro.at(t, B1[20] - t, "lin", x=200)
    sirens(carro, t, B1[20])
    sh(t, m, "cidade_noite", (520, G - 430, 0.9), (600, G - 430, 0.95), cast=["beto", "policial", "policial2",
                                                                              "policial3"],
       props=["carro", "dog0", "dog1"], e="lin")
    sh(m, B1[20], "avenida", (620, G - 430, 0.9), (700, G - 430, 0.95), cast=["beto", "policial", "policial2",
                                                                             "policial3"],
       props=["carro", "dog0", "dog1"], e="lin")
    bub("bpega", t + 0.1, B1[20], 300, G - 900, side=1, s=0.7)
    f.effect(t, "speed", B1[20] - t, x=540, y=G - 400, s=1.2)
    steps(t, B1[20], 0.1, 0.45)
    sfx((t + 0.3, "whoosh", 0.5), (m + 0.2, "whoosh", 0.5))

    # ===================================================================== 14. capture + a new dream (L21)
    t = B0[21]
    m = w(21, "o") - 0.05
    put("beto", t, 540, **FALL)
    for n, x in (("policial", 300), ("policial2", 780)):
        put(n, t, x, expr="angry", flip=1 if x < 540 else -1, jump=200)
        A[n].at(t + 0.05, 0.3, "back", jump=0, x=x + (120 if x < 540 else -120), armL=150, armR=150)
    f.effect(t + 0.35, "dust", 1.0, x=540, y=G + 20, s=1.8)
    f.shake(t + 0.35, 0.4, 20)
    sh(t, m, "avenida", (540, G - 380, 1.0), (540, G - 360, 1.06), cast=["beto", "policial", "policial2"])
    sfx((t + 0.35, "bodyfall", 0.8), (t + 0.6, "metal", 0.6))
    ui(pow_(t + 0.4, m, "PEGO!"))
    put("delegado", m, 760, flip=-1, **SLEEP)
    snore(m, B1[21], 600, G - 720)
    dream(m + 0.5, B1[21], 5, 340, G - 900, 0.95)
    sh(m, B1[21], "delegacia_dentro", (560, G - 560, 1.05), (560, G - 580, 1.1), cast=["delegado"], props=["zz", "bol"])
    ui(tag(m + 0.05, B1[21], "OUTRO SONHO"))

    # ===================================================================== 15. President! (L22-L24)
    t = B0[22]
    m = w(22, "presidente") - 0.05
    dream(t, m, 5, 540, G - 780, 1.5)
    sh(t, m, "delegacia_dentro", (540, G - 700, 1.1), (540, G - 720, 1.2), cast=[], props=["bol"])
    pal.at(m, 0, x=540)
    put("beto_pres", m, 540, y=G - 230, expr="happy", **ARMS_UP)
    crowd2 = (("e5", 140), ("e1", 940), ("senhora", 300))
    for n, x in crowd2:
        put(n, m, x, y=G + 160, expr="joy", flip=1 if x < 540 else -1, armL=150, armR=150)
    f.effect(m + 0.1, "burst", 0.6, x=540, y=G - 700, s=1.4)
    f.effect(m + 0.1, "sparkle", 1.6, x=540, y=G - 900, s=1.4)
    f.effect(m + 0.2, "coins", 1.6, x=540, y=G - 1000, s=1.0)
    sh(m, B1[22], "praca", (540, G - 560, 0.85), (540, G - 580, 0.9), cast=["beto_pres", "e5", "e1", "senhora"],
       props=["pal"])
    ui(pow_(m + 0.1, B1[22], "PRESIDENTE!"))
    sfx((m + 0.1, "laugh_crowd", 0.5), (m + 0.1, "ui_maximize", 0.6))
    t = B0[23]
    m = w(23, "imediatamente") - 0.05
    put("delegado", t, 540, expr="shock")
    gone(dl, t + 0.5)
    put("delegado_b", t + 0.5, 540, expr="shock", shake=0.4)
    f.effect(t + 0.5, "puf", 0.5, x=540, y=G - 520, s=1.0)
    sh(t, m, "delegacia_dentro", cl(540, "delegado", 1.8), cl(540, "delegado", 2.0), cast=["delegado",
                                                                                         "delegado_b"])
    sfx((t + 0.5, "deflate", 0.6))
    ui(tag(t + 0.5, m, "FICOU BRANCO!"))
    put("delegado_b", m, 540, expr="teary", nobadge=1.0, armR=95, elbR=0, hold=PR.distintivo)
    sh(m, B1[23], "delegacia_dentro", cl(540, "delegado", 1.6), cl(540, "delegado", 1.75), cast=["delegado_b"])
    ui(pow_(w(23, "demissão"), B1[23], "DEMISSÃO!"))
    sfx((m + 0.2, "ui_drop", 0.5))
    t = B0[24]
    m = w(24, "prender") - 0.05
    put("delegado_b", t, 780, expr="worried", flip=-1, nobadge=1.0, **SALUTE)
    put("beto", t, 300, expr="shock", lookx=0.6, **CUFF)
    put("policial", t, 980, expr="worried", flip=-1, **SALUTE)
    f.effect(t + 0.3, "quest", 2.0, x=300, y=G - 620, s=0.9)
    sh(t, m, "delegacia_dentro", two(560, z=1.0), push(two(560, z=1.0), 1.05), cast=["delegado_b", "beto", "policial"])
    sfx((t + 0.3, "ui_question", 0.5))
    mid = (m + END) / 2
    put("beto", m, 540, expr="shock", **SHRUG)
    f.effect(m + 0.1, "quest", END - m, x=540, y=G - 640, s=1.0)
    sh(m, mid, "delegacia_dentro", cl(540, "beto", 1.8), cl(540, "beto", 2.0), cast=["beto"])
    sh(mid, END, "delegacia_dentro", cl(540, "beto", 2.1), cl(540, "beto", 2.3), cast=["beto"])
    ui(pow_(BLACK - 0.4, END + 1, "SR. PRESIDENTE?!"))
    sfx((BLACK - 0.3, "boing", 0.7), (BLACK, "laugh_crowd", 0.5))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[1], "light"), (B0[3], "light"), (B0[4], "dark"), (B0[9], "dark"), (B0[10], "light"),
            (B0[12], "dark"), (B0[16], "epic"), (B0[21], "dark"), (B0[22], "epic"), (B0[23], "light")]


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
