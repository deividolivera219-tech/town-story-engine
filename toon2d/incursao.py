"""'Beto finalmente ficou forte... mas encontrou uma masmorra secreta!' (part 3 of cacador/sistema): the daily
missions, the stats going up, Beto's new body and speed, a new raid where nobody believes in him, the easy monsters,
the stunned team, the hidden passage, the special dungeon and the presence in its shadows (never shown).
Original art; fights stay cartoon (poofs, stars). Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice forte && python -m toon2d.beto_voice forte   word timings
python -m toon2d.incursao --check                                     check_*.jpg (one tile per shot)
python -m toon2d.incursao                                             out.mp4
"""
import json
import os
import subprocess
import sys
import time

import skia

from . import scenes as S
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN  # noqa: F401  (registers quarto, avenida...)
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401  (registers quest fx)
from . import telao as TL
from . import cacador_art as CA
from . import sistema_art as SA
from . import incursao_art as IA
from .engine import Film, render
from .gfx import fill, text
from .vingadores import REST, ARMS_UP, FISTS, POINT, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "forte")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 2.0                                                  # a beat of black for the cliffhanger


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
LOOKS = IA.looks(ES.LOOKS)
W, Y, R, BLUE = 0xFFFFFF, 0xF2C230, CA.RED, CA.BLUE
LOW = (540, G - 330, 1.6)                                                    # Beto low in frame, window above
GUARD = dict(armR=40, elbR=-100)
SWING = dict(armR=150, elbR=20)
FLEX = dict(armL=95, elbL=-100, armR=95, elbR=-100)
BUFF = 0.7                                                                   # Beto's new body from part 3 on
TEAM = ["n_lider", "n1", "n2", "n3"]
ARMS = {"n_lider": CA.espada, "n1": CA.cajado, "n2": CA.espada, "n3": CA.cajado}


def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    TL.LOOKS.update(LOOKS)
    PEOPLE = TEAM + ["beto_cacador", "beto_treino"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet, btr = A["beto_cacador"], A["beto_treino"]

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        kw.setdefault("buff", BUFF if a in (bet, btr) else 0.0)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def arm(n, t, x, y=G, **kw):
        put(A[n], t, x, y, **dict(dict(GUARD, hold=ARMS.get(n, CA.adaga)), **kw))

    def hide(*aa, t):
        for a in aa:
            a.at(t, 0, x=-3000)

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease", front=None):
        if t1 - t0 > 3.0:                                                      # too long: cut in closer halfway
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e, front)
            c2 = push(c1 or c0, 1.25)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e, None)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e, front=front)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto_cacador", z=2.3, y=G):
        return x, y - 410 * H[n] + 10, z

    def two(x, y=G, z=1.2):
        return x, y - 360, z

    def steps(t0, t1, gap=0.18, g=0.4, kind="step_concrete"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def strike(n, t, x, y=G - 200, fx="zap"):
        a = A[n]
        a.at(t, 0.12, "out", **SWING)
        a.at(t + 0.15, 0.12, **GUARD)
        f.effect(t + 0.1, fx, 0.5, x=x, y=y, s=0.9)
        sfx((t + 0.05, "whoosh", 0.5), (t + 0.12, "zap" if fx in ("zap", "beam") else "punch", 0.45))

    def dash(t, x0, x1, y=G + 40, fl=1):
        """Beto blurs across: speed lines, a slash, a poof."""
        put(bet, t, x0, y, flip=fl, expr="proud", hold=CA.adaga, **GUARD)
        bet.at(t + 0.05, 0.15, "out", x=x1, lean=25 * fl)
        bet.at(t + 0.22, 0.12, lean=0, **SWING)
        f.effect(t, "speed", 0.35, x=(x0 + x1) / 2, y=y - 300, s=0.8)
        sfx((t + 0.02, "whoosh", 0.7), (t + 0.2, "punch", 0.6))

    def poof(sp, t, x, y=G - 200):
        sp.at(t - 0.1, 0.1, hit=1.0)
        f.effect(t, "puf", 0.6, x=x, y=y, s=0.75)
        f.effect(t, "stars", 0.7, x=x, y=y - 160, s=0.7)
        sfx((t, "puf", 0.7))

    # ------------------------------------------------------------------ props
    gob = [f.prop("gob%d" % k, IA.goblin, x=-3000, y=G + 40, s=1.0, ph=0.0, hit=0.0, flip=-1, jump=0.0, z=0)
           for k in range(3)]
    slm = [f.prop("slime%d" % k, CA.slime, x=-3000, y=G + 40, s=1.0, ph=0.0, hit=0.0, z=0) for k in range(2)]
    for k, p in enumerate(gob + slm):
        p.at(0, END, "lin", ph=END + k * 0.3)
    GOB, SLM = ["gob0", "gob1", "gob2"], ["slime0", "slime1"]
    gate = f.prop("portal", CA.portal, x=-3000, y=G - 60, s=1.0, ph=0.0, z=-150)
    gate.at(0, END, "lin", ph=END)
    crack = f.prop("passagem", CA.passagem, x=-3000, y=G - 20, s=1.0, a=1.0, z=-200)
    shade = f.prop("presenca", IA.presenca, x=-3000, y=G - 200, s=1.0, a=0.0, ph=0.0, z=-500)
    shade.at(0, END, "lin", ph=END)

    def regroup(t):
        for p in gob + slm:
            p.at(t, 0, x=-3000, hit=0.0, jump=0.0) if p in gob else p.at(t, 0, x=-3000, hit=0.0)

    # ===================================================================== 1. the new resolve (L0)
    t = 0.0                                                                  # hook: the window slams in, fist up
    put(btr, t, 540, G + 300, expr="shock", looky=-0.6)
    btr.at(0.5, 0.2, "out", expr="angry", armR=170, elbR=0)
    f.effect(0.05, "flash", 0.3, x=540, y=600, s=2.0)
    f.effect(0.5, "aura", w(0, "beto") - 0.5, x=540, y=G + 100, s=1.0)
    f.shake(0.1, 0.3, 18)
    sh(t, w(0, "beto") - 0.05, "quarto", LOW, push(LOW, 1.08), cast=["beto_treino"], e="out")
    ui(SA.janela(0.0, w(0, "beto") - 0.05, "[ SISTEMA ]", [("MISSÃO DIÁRIA", Y, 66, 0.1), ("[ ACEITAR ]", W, 56, 0.6)],
                 typing=False, shake=True),
       rule(0.05, B1[0], "BETO POSSUI UM SISTEMA EXCLUSIVO QUE SOMENTE ELE CONSEGUE ENXERGAR"))
    sfx((0.0, "ui_maximize", 0.8), (0.05, "boom", 0.5), (0.5, "rise", 0.6), (0.6, "ui_confirm", 0.6))
    t = w(0, "beto") - 0.05                                                  # never again
    put(btr, t, 540, G, expr="angry", **FISTS)
    sh(t, B1[0], "quarto", cl(540, "beto_treino", 2.0), push(cl(540, "beto_treino", 2.0), 1.1), cast=["beto_treino"])
    ui(pow_(w(0, "nunca") - 0.05, B1[0], "NUNCA MAIS!"))
    sfx((w(0, "nunca"), "punch", 0.5))

    # ===================================================================== 2. daily training (L1)
    reps = [("100 FLEXÕES", "gym", 340, dict(lean=82, y=G + 120, armL=175, elbL=0, armR=175, elbR=0, shake=0.8)),
            ("100 ABDOMINAIS", "gym", 740, dict(lean=-80, y=G + 120, armL=150, elbL=130, armR=150, elbR=130,
                                                 shake=0.6)),
            ("100 AGACHAMENTOS", "gym", 540, dict(squash=0.78, legL=40, legR=-40, armL=90, elbL=0, armR=90, elbR=0,
                                                   shake=0.7, lean=-8))]
    cutsL1 = [B0[1], w(1, "a") - 0.05, w(1, "seus") - 0.05, w(1, "e") - 0.05]
    for j, (lbl, sc, x, pose) in enumerate(reps):
        t0, t1 = cutsL1[j], cutsL1[j + 1]
        put(btr, t0, x, **dict(dict(expr="effort", y=G), **pose))
        sh(t0, t1, sc, (540, G - 360, 1.05), (540, G - 360, 1.1), cast=["beto_treino"])
        ui(tag(t0 + 0.05, t1, lbl))
        sfx((t0 + 0.05, "ui_toggle", 0.5))
    t = w(1, "e") - 0.05                                                     # 10 km run, then the reward
    put(btr, t, 900, G + 40, expr="proud", flip=-1)
    btr.walk(t, B1[1], 200, kind="run")
    f.effect(w(1, "recompensas"), "coins", B1[1] - w(1, "recompensas"), x=540, y=600, s=1.0)
    sh(t, B1[1], "street", (560, 1120, 1.0), (500, 1120, 1.05), cast=["beto_treino"])
    ui(tag(t + 0.05, B1[1], "10 KM"), rule(B0[1] + 0.05, B1[1], "BETO PRECISA CONTINUAR REALIZANDO AS MISSÕES DIÁRIAS"))
    sfx((w(1, "recompensas"), "coin", 0.6), (w(1, "recompensas") + 0.3, "coin", 0.5))
    steps(t, B1[1], 0.14, 0.4)

    # ===================================================================== 3. the evolution: stats go up (L2)
    t = B0[2]
    put(btr, t, 540, G + 300, expr="shock", looky=-0.6)
    btr.at(w(2, "aumentavam"), 0.3, expr="joy")
    f.effect(w(2, "atributos"), "sparkle", B1[2] - w(2, "atributos"), x=540, y=G - 50, s=1.0)
    sh(t, w(2, "seus") - 0.05, "quarto", LOW, push(LOW, 1.05), cast=["beto_treino"])
    sh(w(2, "seus") - 0.05, B1[2], "quarto", push(LOW, 1.06), push(LOW, 1.12), cast=["beto_treino"])
    ui(IA.stats(t, B1[2], [("FORÇA", 11, 24), ("AGILIDADE", 10, 22), ("VITALIDADE", 10, 20), ("PERCEPÇÃO", 10, 17)],
                w(2, "cada"), w(2, "aumentavam") + 0.4, level=(1, 9)),
       rule(t + 0.05, B1[2], "COMPLETAR MISSÕES PERMITE AUMENTAR SEUS ATRIBUTOS"))
    k = 0
    while w(2, "cada") + k * 0.3 < w(2, "aumentavam") + 0.4:
        sfx((w(2, "cada") + k * 0.3, "ui_confirm", 0.35))
        k += 1

    # ===================================================================== 4. the new Beto (L3-L4)
    t = B0[3]                                                                # flashback: the old Beto trips on a slime
    slm[0].at(t, 0, x=760, y=G + 40, hit=0.0)
    put(bet, t, 240, G + 20, flip=1, expr="proud", hold=CA.adaga, buff=0.0, **GUARD)
    bet.walk(t + 0.1, t + 0.8, 600, kind="run")
    bet.at(t + 0.8, 0.2, "out", lean=70, jump=40, expr="shock")
    bet.at(t + 1.0, 0.2, jump=0, lean=88, expr="dizzy", y=G + 60)
    f.effect(t + 1.0, "stars", 1.0, x=640, y=G - 200, s=0.9)
    sh(t, w(3, "monstro") - 0.05, "masmorra", (520, G - 380, 1.0), (540, G - 380, 1.05), cast=["beto_cacador"],
       props=["slime0"])
    ui(tag(t + 0.05, w(3, "monstro") - 0.05, "ANTES..."),
       (t, w(3, "monstro") - 0.05, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x6B4A2A, 60))))
    sfx((t + 0.8, "boing", 0.6), (t + 1.0, "thud", 0.6))
    t = w(3, "monstro") - 0.05                                               # the mirror: his body changes
    slm[0].at(t, 0, x=-3000)
    put(btr, t, 540, G, expr="shock", buff=0.0, **FLEX)
    btr.at(w(3, "mudanças"), 1.2, "out", buff=BUFF, abs=1.0, expr="proud")
    f.effect(w(3, "mudanças"), "shine", 1.2, x=540, y=G - 400, s=1.0)
    sh(t, w(3, "no") - 0.05, "gym", (540, G - 420, 1.15), (540, G - 420, 1.22), cast=["beto_treino"])
    sh(w(3, "no") - 0.05, B1[3], "gym", cl(540, "beto_treino", 1.5), push(cl(540, "beto_treino", 1.5), 1.08),
       cast=["beto_treino"])
    ui(pow_(w(3, "corpo") - 0.1, B1[3], "UAU!"))
    sfx((w(3, "mudanças"), "grow", 0.7), (w(3, "corpo"), "ding", 0.6))
    t = B0[4]                                                                # faster: a blur across the street
    put(btr, t, 1000, G + 40, flip=-1, expr="proud", abs=1.0)
    btr.at(t + 0.4, 0.3, "out", x=80)
    f.effect(t + 0.35, "speed", 0.6, x=540, y=G - 300, s=1.0)
    f.effect(t + 0.4, "dust", 0.6, x=900, y=G, s=1.2)
    sh(t, w(4, "rápido") + 0.4, "street", (540, 1120, 0.9), (540, 1120, 0.95),
       cast=["beto_treino"])
    ui(pow_(w(4, "rápido") - 0.1, w(4, "rápido") + 0.4, "RÁPIDO!"))
    sfx((t + 0.4, "whoosh", 0.8))
    t = w(4, "rápido") + 0.4                                                 # stronger: one punch, a shockwave
    put(btr, t, 540, G, expr="angry", abs=1.0, armR=90, elbR=-110, armL=40, elbL=-110)
    btr.at(w(4, "forte") - 0.1, 0.1, "out", armR=90, elbR=0)
    f.effect(w(4, "forte"), "burst", 0.6, x=760, y=G - 420, s=1.2)
    f.shake(w(4, "forte"), 0.3, 18)
    sh(t, w(4, "muito") - 0.05, "gym", (540, G - 420, 1.2), (540, G - 420, 1.28), cast=["beto_treino"])
    ui(pow_(w(4, "forte") - 0.05, w(4, "muito") - 0.05, "FORTE!"))
    sfx((w(4, "forte"), "punch", 0.8), (w(4, "forte") + 0.05, "boom", 0.5))
    t = w(4, "muito") - 0.05                                                 # tougher: aura shield
    put(btr, t, 540, G, expr="proud", abs=1.0, **FLEX)
    f.effect(t + 0.1, "aura", B1[4] - t, x=540, y=G - 420, s=1.1)
    sh(t, B1[4], "gym", cl(540, "beto_treino", 1.6), push(cl(540, "beto_treino", 1.6), 1.08), cast=["beto_treino"])
    ui(pow_(w(4, "resistente") - 0.1, B1[4], "RESISTENTE!"),
       rule(t + 0.05, B1[4], "OS ATRIBUTOS MELHORAM SUAS CAPACIDADES FÍSICAS E DE COMBATE"))
    sfx((t + 0.1, "rise", 0.6))

    # ===================================================================== 5. a new raid (L5-L6)
    t = B0[5]                                                                # the invitation
    put(bet, t, 540, G + 40, expr="neutral", looky=0.4)
    bet.at(w(5, "recebeu"), 0.25, expr="shock", looky=-0.2)
    bet.at(w(5, "participar"), 0.25, expr="joy", **ARMS_UP)
    sh(t, w(5, "participar") - 0.05, "quarto", (540, G - 460, 1.1), (540, G - 470, 1.18), cast=["beto_cacador"])
    sh(w(5, "participar") - 0.05, w(5, "incursão") - 0.05, "quarto", cl(540, z=1.7), push(cl(540, z=1.7), 1.1),
       cast=["beto_cacador"])
    ui(CA.convite(w(5, "recebeu") - 0.05, w(5, "participar") - 0.05))
    sfx((w(5, "recebeu") - 0.05, "ding", 0.7), (w(5, "participar"), "applause", 0.4))
    t = w(5, "incursão") - 0.05                                              # the new team at the gate
    gate.at(t, 0, x=540, s=1.0)
    for k, n in enumerate(TEAM):
        arm(n, t, 160 + k * 250, G + 80 + (k % 2) * 30, expr="proud", flip=1 if k < 2 else -1)
    sh(t, B1[5], "avenida", (540, G - 460, 0.8), (540, G - 460, 0.84), cast=TEAM, props=["portal"])
    ui(name(t, B1[5], "INCURSÃO"))
    t = B0[6]                                                                # nobody believes in him
    gate.at(t, 0, x=540, s=1.0)
    for n, x, fl in (("n_lider", 180, 1), ("n1", 340, 1), ("n2", 760, -1), ("n3", 920, -1)):
        arm(n, t, x, G - 40, flip=fl, expr="smug", lookx=0.6 * fl)
        A[n].at(w(6, "beto"), 0.2, expr="joy")
    put(bet, t, 540, G + 60, expr="neutral", hold=CA.adaga, **GUARD)
    sh(t, w(6, "beto") - 0.05, "avenida", (540, G - 400, 0.95), (540, G - 400, 1.0), cast=TEAM + ["beto_cacador"],
       props=["portal"])
    ui(tag(t + 0.05, w(6, "beto") - 0.05, "O BETO?!"))
    sfx((w(6, "acreditava"), "laugh_crowd", 0.5))
    t = w(6, "beto") - 0.05                                                  # Beto just smiles: they don't know
    put(bet, t, 540, G, expr="smug", hold=CA.adaga, **GUARD)
    sh(t, B1[6], "avenida", cl(540, z=1.9), push(cl(540, z=1.9), 1.1), cast=["beto_cacador"], props=["portal"])
    ui(pow_(w(6, "útil") - 0.1, B1[6], "INÚTIL?"),
       rule(t + 0.05, B1[6], "OS OUTROS CAÇADORES NÃO SABEM QUE BETO POSSUI UM SISTEMA"))

    # ===================================================================== 6-7. into the dungeon, first monster (L7)
    t = B0[7]                                                                # in, and calm
    gate.at(t, 0, x=-3000)
    order = TEAM + ["beto_cacador"]
    for k, n in enumerate(order):
        arm(n, t, -150 - k * 190, G + 20 + (k % 2) * 40, expr="neutral" if n != "beto_cacador" else "proud", flip=1,
            hold=ARMS.get(n, CA.adaga))
        A[n].walk(t, w(7, "percebeu") - 0.1, 820 - k * 190, y1=G + 20 + (k % 2) * 40)
    sh(t, w(7, "percebeu") - 0.05, "masmorra", (420, G - 420, 0.85), (560, G - 420, 0.85), cast=order)
    ui(tag(t + 0.05, w(7, "percebeu") - 0.05, "A MASMORRA"))
    steps(t, w(7, "percebeu"), 0.2, 0.4)
    t = w(7, "percebeu") - 0.05                                              # monsters!
    for k, g_ in enumerate(gob):
        g_.at(t, 0, x=620 + k * 200, y=G + 40 + (k % 2) * 30, flip=-1, hit=0.0)
    put(bet, t, 260, G + 60, flip=1, expr="proud", hold=CA.adaga, **GUARD)
    sh(t, w(7, "representavam") - 0.05, "masmorra", (560, G - 400, 0.9), (560, G - 400, 0.95),
       cast=["beto_cacador"], props=GOB)
    ui(pow_(w(7, "monstros") - 0.1, w(7, "representavam") - 0.05, "MONSTROS!"))
    sfx((w(7, "monstros"), "roar", 0.4))
    t = w(7, "representavam") - 0.05                                         # one leaps at the group; one slash
    regroup(t)
    gob[0].at(t, 0, x=900, y=G + 40, flip=-1)
    gob[0].at(t + 0.2, 0.4, "out", x=640, jump=260)
    for k, n in enumerate(("n1", "n2")):
        arm(n, t, 120 + k * 150, G + 20, expr="shock", flip=1)
    dash(t + 0.6, 300, 600)
    poof(gob[0], t + 0.8, 640, G - 300)
    sh(t, B1[7], "masmorra", (540, G - 420, 0.9), (540, G - 420, 0.95), cast=["beto_cacador", "n1", "n2"],
       props=["gob0"])
    ui(pow_(t + 0.85, B1[7], "FÁCIL!"))

    # ===================================================================== 8-9. the others struggle; Beto doesn't (L8)
    t = B0[8]                                                                # the team, sweating
    regroup(t)
    for k, g_ in enumerate(gob[:2]):
        g_.at(t, 0, x=640 + k * 220, y=G + 40, flip=-1)
    arm("n2", t, 300, G + 20, expr="cry", flip=1)
    arm("n3", t, 140, G + 60, expr="worried", flip=1)
    strike("n2", t + 0.3, 640, G - 200, "punch")
    A["n2"].at(t + 0.8, 0.2, "out", x=220, lean=-20)
    f.effect(t + 0.9, "sweat", w(8, "beto") - t - 0.9, x=300, y=G - 560, s=0.8)
    sh(t, w(8, "beto") - 0.05, "masmorra", (520, G - 400, 0.9), (520, G - 400, 0.95), cast=["n2", "n3"], props=GOB[:2])
    sfx((t + 0.85, "thud", 0.5))
    t = w(8, "beto") - 0.05                                                  # Beto: zip, zip, zip
    regroup(t)
    for k, g_ in enumerate(gob):
        g_.at(t, 0, x=500 + k * 230, y=G + 40 + (k % 2) * 30, flip=-1)
    dash(t + 0.1, 150, 360)
    poof(gob[0], t + 0.3, 500)
    dash(t + 0.55, 360, 590)
    poof(gob[1], t + 0.75, 730)
    dash(t + 1.0, 590, 800)
    poof(gob[2], t + 1.2, 960)
    sh(t, w(8, "facilidade") - 0.05, "masmorra", (520, G - 400, 0.85), (600, G - 400, 0.9), cast=["beto_cacador"],
       props=GOB, e="lin")
    t = w(8, "facilidade") - 0.05                                            # a slime too, one touch
    regroup(t)
    slm[0].at(t, 0, x=760, y=G + 40, hit=0.0)
    dash(t + 0.05, 260, 480)
    poof(slm[0], t + 0.25, 760, G - 100)
    sh(t, B1[8], "masmorra", (540, G - 420, 1.0), (540, G - 420, 1.06), cast=["beto_cacador"], props=["slime0"])
    ui(pow_(w(8, "absurda") - 0.1, B1[8], "ABSURDO!"))

    # ===================================================================== 8. the team is stunned (L9)
    t = B0[9]
    for n, x, fl in (("n_lider", 220, 1), ("n1", 400, 1), ("n2", 700, -1), ("n3", 880, -1)):
        arm(n, t, x, G + 20, flip=fl, expr="shock", lookx=0.7 * fl)
    sh(t, w(9, "completamente") - 0.05, "masmorra", (540, G - 400, 0.95), (540, G - 400, 1.0), cast=TEAM)
    ui(tag(t + 0.05, w(9, "completamente") - 0.05, "O QUÊ?!"))
    sfx((t + 0.1, "ui_question", 0.5))
    t = w(9, "completamente") - 0.05
    arm("n_lider", t, 540, G, expr="shock", lookx=0.5)
    A["n_lider"].at(t + 0.3, 0.2, hold=None, armR=8, elbR=10)
    f.effect(t + 0.3, "quest", B1[9] - t, x=540, y=G - 760, s=1.0)
    sh(t, B1[9], "masmorra", cl(540, "n_lider", 1.8), push(cl(540, "n_lider", 1.8), 1.1), cast=["n_lider"])
    ui(pow_(w(9, "impressionados") - 0.1, B1[9], "IMPRESSIONADOS!"))
    sfx((w(9, "impressionados"), "ding", 0.5))

    # ===================================================================== 9-10. useful at last; exploring (L10-L11)
    t = B0[10]
    put(bet, t, 540, G, expr="proud", hold=CA.adaga, **SWING)
    f.effect(t + 0.2, "shine", B1[10] - t, x=540, y=G - 600, s=1.0)
    sh(t, w(10, "beto") - 0.05, "masmorra", cl(540, z=1.7), push(cl(540, z=1.7), 1.08), cast=["beto_cacador"])
    sfx((t + 0.2, "applause", 0.4))
    t = w(10, "beto") - 0.05                                                 # the team cheers him
    put(bet, t, 540, G + 60, expr="joy", **ARMS_UP)
    for n, x, fl in (("n_lider", 200, 1), ("n1", 340, 1), ("n2", 740, -1), ("n3", 880, -1)):
        put(A[n], t, x, G, flip=fl, expr="joy", **ARMS_UP)
    f.effect(t, "confetti", B1[10] - t, x=540, y=0, s=1.0)
    sh(t, B1[10], "masmorra", (540, G - 420, 0.95), (540, G - 420, 1.0), cast=TEAM + ["beto_cacador"])
    ui(pow_(w(10, "útil") - 0.1, B1[10], "ÚTIL!"))
    t = B0[11]                                                               # the raid winds down: deeper in
    for k, n in enumerate(["beto_cacador"] + TEAM):
        arm(n, t, 560 - k * 170, G + 20 + (k % 2) * 40, expr="proud" if k == 0 else "smile", flip=1,
            hold=ARMS.get(n, CA.adaga))
        A[n].walk(t, w(11, "ele") - 0.1, 900 - k * 170, y1=G + 20 + (k % 2) * 40)
    slm[1].at(t, 0, x=1000, y=G + 40, hit=0.0)
    poof(slm[1], t + 1.3, 1000, G - 100)
    sh(t, w(11, "ele") - 0.05, "masmorra", (600, G - 420, 0.85), (700, G - 420, 0.85), cast=["beto_cacador"] + TEAM,
       props=["slime1"])
    ui(tag(t + 0.05, w(11, "ele") - 0.05, "MISSÃO QUASE NO FIM..."))
    steps(t, w(11, "ele"), 0.2, 0.4)

    # ===================================================================== 11. the mysterious passage (L11 end)
    t = w(11, "ele") - 0.05
    crack.at(t, 0, x=760, a=0.0)
    crack.at(w(11, "passagem") - 0.4, 0.4, a=1.0)
    put(bet, t, 330, G + 20, flip=1, expr="neutral", hold=CA.adaga, **GUARD)
    bet.at(w(11, "encontrou"), 0.2, expr="shock", **POINT)
    sh(t, B1[11], "masmorra", (560, G - 460, 0.95), (600, G - 460, 1.02), cast=["beto_cacador"], props=["passagem"])
    ui(rule(t + 0.05, w(12, "descobriu") - 0.05, "EXISTEM MASMORRAS ESPECIAIS ESCONDIDAS DENTRO DE OUTRAS MASMORRAS"))
    sfx((w(11, "passagem") - 0.4, "rise", 0.5), (w(11, "misteriosa"), "tick", 0.4))

    # ===================================================================== 12. through it (L12)
    t = B0[12]
    crack.at(t, 0, x=760, a=1.0)
    put(bet, t, 330, G + 20, flip=1, expr="worried", hold=CA.adaga, **GUARD)
    bet.walk(t + 0.1, w(12, "descobriu") - 0.3, 740, y1=G - 20)
    bet.at(w(12, "descobriu") - 0.4, 0.2, s=0.4)
    hide(bet, t=w(12, "descobriu") - 0.15)
    f.effect(w(12, "descobriu") - 0.2, "flash", 0.3, x=760, y=G - 300, s=1.2)
    sh(t, w(12, "descobriu") - 0.05, "masmorra", (600, G - 420, 1.0), (680, G - 420, 1.08), cast=["beto_cacador"],
       props=["passagem"])
    steps(t + 0.1, w(12, "descobriu") - 0.3, 0.25, 0.4)
    sfx((w(12, "descobriu") - 0.2, "whoosh", 0.6))
    t = w(12, "descobriu") - 0.05                                            # a whole other place
    put(bet, t, 540, G + 120, expr="shock", hold=CA.adaga, s=0.7, **GUARD)
    sh(t, B1[12], "especial", (540, 500, 0.5), (540, 560, 0.56), cast=["beto_cacador"], e="lin")
    ui(tag(w(12, "masmorra") - 0.1, B1[12], "MASMORRA SECRETA"))
    sfx((t, "rise", 0.5), (t + 0.3, "boom", 0.4))

    # ===================================================================== 13-14. the system's notice (L13-L15)
    t = B0[13]                                                               # looking around: imposing
    put(bet, t, 540, G, expr="worried", hold=CA.adaga, lookx=-0.8, **GUARD)
    bet.at(t + 0.7, 0.3, lookx=0.8, looky=-0.5)
    sh(t, w(13, "mensagem") - 0.05, "especial", (540, G - 460, 1.0), (540, G - 480, 1.06), cast=["beto_cacador"])
    sfx((t + 0.2, "crickets", 0.3))
    t = w(13, "mensagem") - 0.05                                             # blue light in front of his eyes
    put(bet, t, 540, G + 300, expr="shock", looky=-0.6)
    f.effect(t, "glow", B1[13] - t, x=540, y=G - 400, s=1.2)
    sh(t, B1[13], "especial", LOW, push(LOW, 1.05), cast=["beto_cacador"])
    ui(SA.janela(t + 0.1, B1[13], "[ SISTEMA ]", [("ALERTA!", Y, 66, t + 0.4)]))
    sfx((t + 0.1, "beep", 0.7), (t + 0.15, "ui_maximize", 0.6))
    t = B0[14]
    put(bet, t, 540, G + 300, expr="shock", looky=-0.6)
    sh(t, w(14, "masmorra") - 0.05, "especial", push(LOW, 1.04), push(LOW, 1.08), cast=["beto_cacador"])
    sh(w(14, "masmorra") - 0.05, B1[14], "especial", push(LOW, 1.1), push(LOW, 1.16), cast=["beto_cacador"])
    ui(SA.janela(t, B1[14], "[ SISTEMA ]", [("VOCÊ DESCOBRIU", W, 56, w(14) - 0.05),
                                            ("UMA MASMORRA", W, 56, w(14, "uma") - 0.05),
                                            ("ESPECIAL!", Y, 76, w(14, "especial") - 0.05)]),
       rule(t + 0.05, B1[14], "O SISTEMA CONSEGUE IDENTIFICAR MASMORRAS ESPECIAIS E APRESENTAR INFORMAÇÕES AO JOGADOR"))
    sfx((w(14), "ui_pop", 0.6), (w(14, "especial"), "ui_confirm", 0.7))
    t = B0[15]                                                               # excited!
    put(bet, t, 540, G, expr="joy", **ARMS_UP)
    bet.at(t + 0.1, 0.15, "out", jump=70)
    bet.at(t + 0.35, 0.15, jump=0)
    bet.at(t + 0.6, 0.15, "out", jump=70)
    bet.at(t + 0.85, 0.15, jump=0)
    f.effect(t, "sparkle", B1[15] - t, x=540, y=G - 600, s=1.0)
    sh(t, B1[15], "especial", cl(540, z=1.7), push(cl(540, z=1.7), 1.08), cast=["beto_cacador"])
    ui(pow_(w(15, "animado") - 0.1, B1[15], "ANIMADO!"))
    sfx((t + 0.1, "boing", 0.5), (t + 0.6, "boing", 0.5))

    # ===================================================================== 15. danger: something moves (L16-L17)
    t = B0[16]                                                               # the danger meter maxes out
    put(bet, t, 540, G + 300, expr="joy", looky=-0.6)
    bet.at(w(16, "perigo"), 0.25, expr="shock")
    sh(t, w(16, "perigo") - 0.05, "especial", LOW, push(LOW, 1.05), cast=["beto_cacador"])
    sh(w(16, "perigo") - 0.05, B1[16], "especial", push(LOW, 1.08), push(LOW, 1.16), cast=["beto_cacador"])
    ui(IA.perigo(t, B1[16], w(16, "nível"), w(16, "diferente")),
       rule(t + 0.05, B1[16], "MASMORRAS ESPECIAIS PODEM APRESENTAR PERIGOS MUITO SUPERIORES AOS DE UMA MISSÃO COMUM"))
    sfx((w(16, "nível"), "rise", 0.6), (w(16, "diferente"), "ui_error", 0.8))
    t = B0[17]                                                               # eyes in the dark, moving
    shade.at(t, 0, x=540, y=G - 200, s=1.0, a=0.0)
    shade.at(t, 1.2, a=1.0)
    put(bet, t, 540, G + 260, expr="worried", hold=CA.adaga, s=0.8, **GUARD)
    sh(t, w(17, "ideia") - 0.05, "especial", (540, 700, 0.6), (540, 760, 0.66), cast=["beto_cacador"],
       props=["presenca"], e="lin")
    ui(tag(t + 0.3, w(17, "ideia") - 0.05, "TEM ALGUMA COISA ALI..."))
    sfx((t + 0.3, "roar", 0.35), (t + 0.8, "crickets", 0.3))
    t = w(17, "ideia") - 0.05                                                # his face; the screen goes dark
    put(bet, t, 540, G, expr="worried", hold=CA.adaga, looky=-0.3, **GUARD)
    f.effect(t, "sweat", BLACK - t, x=540, y=G - 520, s=0.8)
    sh(t, BLACK, "especial", cl(540, z=2.1), push(cl(540, z=2.4), 1.0), cast=["beto_cacador"], e="lin")
    ui(CA.escuro(w(17, "esperando"), BLACK, 0, 255))
    sfx((t + 0.2, "tick", 0.4), (t + 0.8, "tick", 0.4), (w(17, "dentro"), "boom", 0.5))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       (BLACK + 0.3, END + 1, lambda c, tt: text(c, "CONTINUA...", 540, 960, 96, 0xF2C230, name=CA.FONT,
                                                 outline=12)))
    sfx((BLACK + 0.3, "boom", 0.6))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "epic"), (B0[1], "light"), (B0[5], "light"), (B0[7], "epic"), (B0[11], "dark")]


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
