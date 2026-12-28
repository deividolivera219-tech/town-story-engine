"""'Beto despertou como o caçador mais fraco... e morreu na primeira missão!' (Beto, rank E; the team and its leader;
the easy dungeon; the secret hall and its giant statues; the death; the second chance and the system window).
Original art (no anime characters are drawn); the plot follows the brief. Violence stays cartoon: poofs, no blood.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/cacador/audio/narracao_original.mp3).

python -m toon2d.nariz_voice cacador && python -m toon2d.beto_voice cacador   word timings
python -m toon2d.cacador --check                                             check_*.jpg (one tile per shot)
python -m toon2d.cacador                                                     out.mp4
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
from . import cenarios as CN  # noqa: F401  (registers avenida, quarto...)
from . import pensamentos as PS
from . import espirro as ES
from . import monstro as MS  # noqa: F401  (registers quarto_noite)
from . import porta as PT  # noqa: F401  (registers quest, confetti fx)
from . import telao as TL
from . import cacador_art as CA
from .engine import Film, render
from .gfx import fill
from .vingadores import REST, ARMS_UP, FISTS, POINT, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "cacador")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END, BLACK, LN = TM["duration"], TM["black"], TM["lines"]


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
LOOKS = CA.looks(ES.LOOKS)
GUARD = dict(armR=40, elbR=-100)                                       # weapon raised in front
SWING = dict(armR=150, elbR=20)                                       # weapon swung up high
TEAM = ["lider", "c1", "c2", "c3", "c4", "c5"]
ARMS = {"lider": CA.espada, "c1": CA.espada, "c2": CA.cajado, "c3": CA.espada, "c4": CA.cajado, "c5": CA.espada,
        "beto_cacador": CA.adaga}


def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    TL.LOOKS.update(LOOKS)
    PEOPLE = TEAM + ["beto_cacador", "e1", "e2", "e3", "senhora"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet, lid = A["beto_cacador"], A["lider"]

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def arm(n, t, x, y=G, **kw):
        """Put a hunter with his weapon out."""
        put(A[n], t, x, y, hold=ARMS[n], **dict(GUARD, **kw))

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

    def cl(x, n, z=2.3, y=G):                                                # close-up on a face
        return x, y - 410 * H[n] + 10, z

    def two(x, y=G, z=1.2):
        return x, y - 360, z

    def steps(t0, t1, gap=0.18, g=0.4):
        t = t0
        while t < t1:
            sfx((t, "step_concrete", g))
            t += gap

    def tremble(a, t0, t1, rate=0.12):
        k = 0
        while t0 + k * rate < t1:
            a.at(t0 + k * rate, rate * 0.8, lean=(4 if k % 2 == 0 else -4))
            k += 1
        a.at(t1, 0.1, lean=0)

    def strike(n, t, fx="zap", fx_x=None, fx_y=None):
        """Weapon swing (or a spell from the staff)."""
        a = A[n]
        a.at(t, 0.12, "out", **SWING)
        a.at(t + 0.15, 0.12, **GUARD)
        f.effect(t + 0.1, fx, 0.5, x=fx_x if fx_x is not None else 540, y=fx_y if fx_y is not None else G - 300, s=0.9)
        sfx((t + 0.05, "whoosh", 0.5), (t + 0.12, "zap" if fx in ("zap", "beam") else "punch", 0.45))

    def poof(a, t, x, y=G - 300):
        """Knocked out of the fight: a poof and he's gone."""
        f.effect(t, "puf", 0.6, x=x, y=y, s=1.4)
        f.effect(t, "stars", 0.8, x=x, y=y - 200, s=1.0)
        hide(a, t=t + 0.1)
        sfx((t, "puf", 0.7), (t + 0.05, "boom", 0.5))

    gate = f.prop("portal", CA.portal, x=-3000, y=G - 60, s=1.0, ph=0.0, z=-150)
    gate.at(0, END, "lin", ph=END)
    slm = [f.prop("slime%d" % k, CA.slime, x=-3000, y=G + 40, s=1.0, ph=0.0, hit=0.0, z=0) for k in range(3)]
    for sp in slm:
        sp.at(0, END, "lin", ph=END)
    SLM = ["slime0", "slime1", "slime2"]
    crack = f.prop("passagem", CA.passagem, x=-3000, y=G - 20, s=1.0, a=1.0, z=-200)
    door = f.prop("portao", CA.portao, x=-3000, y=G - 40, s=1.0, open=1.0, glow=1.0, z=-250)
    stat = f.prop("estatua", CA.estatua, x=-3000, y=G - 40, s=1.0, eye=0.0, arm=0.0, step=0.0, dark=0.0, ph=0.0,
                  z=-200)

    def smash(t, x, y=G - 300, g=0.8):
        """The statue's hammer comes down."""
        stat.at(t - 0.3, 0.3, "out", arm=1.0)
        stat.at(t, 0.12, arm=0.15)
        f.shake(t + 0.1, 0.4, 30)
        f.effect(t + 0.1, "dust", 0.7, x=x, y=y, s=1.6)
        sfx((t + 0.1, "boom", g), (t + 0.12, "thud", 0.7))

    # ===================================================================== 1. the city of the awakened (L0-L1)
    t = 0.0                                                                  # hook: a gate opens, hunters charge
    gate.at(t, 0, x=540, s=0.2)
    gate.at(t, 0.5, "back", s=1.0)
    for k, n in enumerate(("lider", "c1", "c3")):
        arm(n, t, -300 - k * 200, G + 60 + k * 30, expr="proud", flip=1)
        A[n].walk(t + 0.3, 1.9, 300 + k * 200, kind="run", y1=G + 60 + k * 30)
    f.effect(t + 0.1, "flash", 0.3, x=540, y=G - 480, s=1.5)
    sh(t, 1.9, "avenida", (540, 900, 0.72), (540, 960, 0.8), cast=["lider", "c1", "c3"], props=["portal"], e="out")
    ui(rule(0.05, B1[0], "ALGUMAS PESSOAS DESPERTAM PODERES E VIRAM CAÇADORES"))
    sfx((0.0, "boom", 0.6), (0.1, "rise", 0.6), (0.4, "whoosh", 0.7))
    steps(0.3, 1.9, 0.1, 0.4)
    t = 1.9                                                                  # someone awakens: power aura
    put(A["c2"], t, 540, G, expr="shock", hold=CA.cajado, **GUARD)
    A["c2"].at(t + 0.6, 0.2, expr="proud", **dict(SWING, hold=CA.cajado))
    f.effect(t + 0.5, "aura", B1[0] - t - 0.5, x=540, y=G - 420, s=1.2)
    f.effect(t + 0.6, "beam", 0.8, x=540, y=G - 900, s=1.0)
    sh(t, B1[0], "avenida", cl(540, "c2", 1.6), push(cl(540, "c2", 1.6), 1.12), cast=["c2"])
    ui(pow_(w(0, "despertar") - 0.05, B1[0], "DESPERTOU!"))
    sfx((t + 0.5, "zap", 0.7), (t + 0.6, "rise", 0.5))
    t = B0[1]                                                                # into the gate
    hide(A["c2"], t=t)
    gate.at(t, 0, x=600, s=1.0)
    for k, n in enumerate(("c1", "c3", "c5")):
        arm(n, t, 100 - k * 220, G + 40, expr="proud", flip=1)
        A[n].walk(t + 0.1, w(1, "masmorras") - 0.1, 600, kind="run", y1=G - 40)
        A[n].at(w(1, "masmorras") - 0.25, 0.15, s=0.3)
        hide(A[n], t=w(1, "masmorras") - 0.08)
    sh(t, w(1, "masmorras") - 0.05, "avenida", (480, G - 460, 0.85), (520, G - 460, 0.9), cast=["c1", "c3", "c5"],
       props=["portal"])
    ui(name(w(1, "caçadores") - 0.1, w(1, "masmorras") - 0.05, "CAÇADORES"))
    sfx((w(1, "caçadores"), "ding", 0.5), (w(1, "masmorras") - 0.2, "whoosh", 0.6))
    t = w(1, "masmorras") - 0.05                                             # monsters inside
    for k, sp in enumerate(slm):
        sp.at(t, 0, x=650 + k * 180, y=G + 40 + (k % 2) * 30, hit=0.0, s=1.0)
    arm("c1", t, 300, G + 20, expr="angry", flip=1)
    strike("c1", t + 0.4, "zap", 700, G - 100)
    slm[0].at(t + 0.55, 0.2, hit=1.0)
    sh(t, w(1, "recompensas") - 0.05, "masmorra", (560, G - 380, 1.0), (560, G - 380, 1.06), cast=["c1"], props=SLM)
    ui(pow_(t + 0.1, w(1, "recompensas") - 0.05, "MONSTROS!"))
    t = w(1, "recompensas") - 0.05                                           # the reward: gold coins
    put(A["c1"], t, 540, G, expr="joy", **ARMS_UP)
    for sp in slm:
        sp.at(t, 0, x=-3000)
    f.effect(t, "coins", B1[1] - t, x=540, y=G - 700, s=1.1)
    sh(t, B1[1], "masmorra", cl(540, "c1", 1.6), push(cl(540, "c1", 1.6), 1.1), cast=["c1"])
    ui(rule(t + 0.05, B1[1], "CAÇADORES ENFRENTAM MONSTROS NAS MASMORRAS POR RECOMPENSAS"))
    sfx((t, "coin", 0.7), (t + 0.3, "coin", 0.6), (t + 0.6, "coin", 0.5))

    # ===================================================================== 2. the weakest hunter (L2)
    t = B0[2]
    gate.at(t, 0, x=-3000)
    put(bet, t, 540, G, expr="happy", hold=CA.adaga, **GUARD)
    sh(t, w(2, "ele") - 0.05, "avenida", cl(540, "beto_cacador", 1.6), push(cl(540, "beto_cacador", 1.6), 1.1),
       cast=["beto_cacador"])
    ui(name(w(2, "beto") - 0.1, w(2, "ele") - 0.05, "BETO"))
    sfx((w(2, "beto"), "ding", 0.6))
    t = w(2, "ele") - 0.05                                                   # the status card: rank E, level 1
    put(bet, t, 540, G + 40, expr="smile", hold=CA.adaga, **GUARD)
    bet.at(w(2, "fraco"), 0.3, expr="worried")
    sh(t, w(2, "fraco") - 0.05, "avenida", (540, G - 460, 1.1), (540, G - 470, 1.15), cast=["beto_cacador"])
    ui(CA.status(t + 0.05, w(2, "fraco") - 0.05, "BETO", "E", 1, 0x8A8F99, y=520),
       rule(t + 0.05, w(2, "fraco") - 0.05, "CADA CAÇADOR TEM UM NÍVEL DE PODER"))
    sfx((t + 0.1, "beep", 0.5), (t + 0.6, "ui_error", 0.6))
    t = w(2, "fraco") - 0.05                                                 # the others laugh: 'he still hunts?!'
    put(bet, t, 540, G + 60, expr="sad", hold=CA.adaga, **GUARD)
    for n, x, fl in (("lider", 180, 1), ("c2", 330, 1), ("c3", 760, -1), ("c5", 920, -1)):
        put(A[n], t, x, G - 40, flip=fl, expr="shock", lookx=0.6 * fl, hold=ARMS[n], **GUARD)
        A[n].at(t + 0.6, 0.2, expr="joy")
    sh(t, B1[2], "avenida", (540, G - 400, 0.95), (540, G - 400, 1.0),
       cast=["beto_cacador", "lider", "c2", "c3", "c5"])
    ui(rule(t + 0.05, B1[2], "BETO É UM DOS CAÇADORES MAIS FRACOS DA CIDADE"), pow_(t + 0.6, B1[2], "O MAIS FRACO!"))
    sfx((t + 0.6, "laugh_crowd", 0.5))

    # ===================================================================== 3. the invitation (L3)
    t = B0[3]
    put(bet, t, 540, G + 40, expr="sad", looky=0.4)
    bet.at(w(3, "oportunidade"), 0.25, expr="shock", looky=-0.2)
    sh(t, w(3, "participar") - 0.05, "quarto", (540, G - 460, 1.1), (540, G - 470, 1.18), cast=["beto_cacador"])
    ui(CA.convite(w(3, "recebeu") - 0.05, w(3, "participar") - 0.05))
    sfx((w(3, "recebeu") - 0.05, "ding", 0.7), (w(3, "recebeu"), "ui_pop", 0.5))
    t = w(3, "participar") - 0.05                                            # YES!
    put(bet, t, 540, G, expr="joy", **ARMS_UP)
    k = 0
    while t + k * 0.3 < B1[3] - 0.1:
        bet.at(t + k * 0.3, 0.15, "out", jump=(70 if k % 2 == 0 else 0))
        k += 1
    f.effect(t, "confetti", B1[3] - t, x=540, y=0, s=1.0)
    sh(t, B1[3], "quarto", cl(540, "beto_cacador", 1.7), push(cl(540, "beto_cacador", 1.7), 1.1),
       cast=["beto_cacador"])
    ui(pow_(t + 0.1, B1[3], "UMA MISSÃO!"))
    sfx((t + 0.1, "applause", 0.5), (t + 0.2, "boing", 0.5))

    # ===================================================================== 4. into the dungeon: looks easy (L4)
    t = B0[4]
    order = ["lider", "c1", "c2", "c3", "beto_cacador"]
    for k, n in enumerate(order):
        arm(n, t, -150 - k * 190, G + 20 + (k % 2) * 40, expr="proud" if n != "beto_cacador" else "worried", flip=1)
        A[n].walk(t, w(4, "parecia") - 0.1, 820 - k * 190, y1=G + 20 + (k % 2) * 40)
    sh(t, w(4, "parecia") - 0.05, "masmorra", (420, G - 420, 0.85), (560, G - 420, 0.85), cast=order)
    ui(tag(t + 0.05, w(4, "parecia") - 0.05, "A MASMORRA..."))
    steps(t, w(4, "parecia"), 0.2, 0.4)
    sfx((t, "crickets", 0.3))
    t = w(4, "parecia") - 0.05                                               # 'easy!' Beto relaxes
    put(bet, t, 540, G, expr="joy", hold=CA.adaga, **dict(GUARD, armL=150, elbL=-150))
    f.effect(t, "sparkle", B1[4] - t, x=540, y=G - 600, s=1.0)
    sh(t, B1[4], "masmorra", cl(540, "beto_cacador", 1.8), push(cl(540, "beto_cacador", 1.8), 1.1),
       cast=["beto_cacador"])
    ui(pow_(w(4, "fácil") - 0.15, B1[4], "FÁCIL!"))
    sfx((w(4, "fácil"), "ding", 0.6))

    # ===================================================================== 5. an easy mission... Beto, not so much (L5)
    t = B0[5]                                                                # weak monsters, one hit each
    for k, sp in enumerate(slm):
        sp.at(t, 0, x=560 + k * 200, y=G + 40 + (k % 2) * 30, hit=0.0)
    arm("c3", t, 250, G + 20, expr="smug", flip=1)
    arm("c1", t, 420, G - 40, expr="smug", flip=1)
    for k in range(3):
        strike(("c3", "c1", "c3")[k], t + 0.3 + k * 0.6, "zap", 560 + k * 200, G - 60)
        slm[k].at(t + 0.45 + k * 0.6, 0.2, hit=1.0)
    sh(t, w(5, "outros") - 0.05, "masmorra", (600, G - 400, 0.9), (600, G - 400, 0.95), cast=["c3", "c1"], props=SLM)
    ui(tag(t + 0.05, w(5, "outros") - 0.05, "MONSTROS FRACOS"))
    t = w(5, "outros") - 0.05                                                # the others: relaxed
    for n, x in (("lider", 300), ("c2", 760)):
        put(A[n], t, x, G + 20, flip=(1 if x < 540 else -1), expr="smile", hold=ARMS[n], armL=150, elbL=-150,
            **GUARD)
    A["lider"].talk(t + 0.2, t + 1.2)
    A["c2"].talk(t + 1.3, w(5, "beto") - 0.2)
    sh(t, w(5, "beto") - 0.05, "masmorra", two(530), push(two(530), 1.06), cast=["lider", "c2"])
    ui(tag(t + 0.05, w(5, "beto") - 0.05, "TRANQUILOS..."))
    t = w(5, "beto") - 0.05                                                  # Beto's turn: he charges a slime...
    slm[0].at(t, 0, x=760, y=G + 40, hit=0.0)
    arm("beto_cacador", t, 240, G + 20, expr="proud", flip=1)
    bet.walk(t + 0.2, t + 0.9, 600, kind="run")
    bet.at(t + 0.9, 0.2, "out", lean=70, jump=40, expr="shock")              # ...and trips over it
    bet.at(t + 1.1, 0.2, jump=0, lean=88, expr="dizzy", y=G + 60)
    f.effect(t + 1.1, "stars", 1.0, x=640, y=G - 200, s=0.9)
    sh(t, w(5, "útil") - 0.05, "masmorra", (520, G - 380, 1.0), (540, G - 380, 1.05), cast=["beto_cacador"],
       props=["slime0"])
    sfx((t + 0.9, "boing", 0.6), (t + 1.1, "thud", 0.6))
    t = w(5, "útil") - 0.05                                                  # the team laughs at him
    put(bet, t, 540, G + 60, expr="sad", lean=0)
    for n, x, fl in (("lider", 200, 1), ("c3", 880, -1)):
        put(A[n], t, x, G - 20, flip=fl, expr="joy", hold=ARMS[n], **GUARD)
    sh(t, B1[5], "masmorra", (540, G - 400, 1.0), (540, G - 400, 1.05), cast=["beto_cacador", "lider", "c3"])
    ui(pow_(t + 0.05, B1[5], "VERGONHA!"))
    sfx((t + 0.05, "laugh_crowd", 0.5), (t + 0.2, "sad", 0.4))

    # ===================================================================== 6. the hidden passage (L6-L7)
    t = B0[6]
    for sp in slm:
        sp.at(t, 0, x=-3000)
    crack.at(t, 0, x=760, a=0.0)
    crack.at(w(6, "passagem") - 0.4, 0.4, a=1.0)
    arm("lider", t, 330, G + 20, expr="neutral", flip=1)
    lid.at(w(6, "encontrou"), 0.2, expr="shock", **POINT)
    sh(t, w(6, "encontrou") + 0.3, "masmorra", (560, G - 460, 0.95), (580, G - 460, 1.0), cast=["lider"],
       props=["passagem"])
    sfx((w(6, "passagem") - 0.4, "rise", 0.5))
    t = w(6, "encontrou") + 0.3
    sh(t, B1[6], "masmorra", (760, G - 420, 1.1), (760, G - 440, 1.3), props=["passagem"], e="lin")
    ui(rule(t + 0.05, B1[6], "MASMORRAS PODEM ESCONDER SALAS SECRETAS MUITO MAIS PERIGOSAS"))
    sfx((t, "tick", 0.4))
    t = B0[7]                                                                # curious: everyone goes in
    for k, n in enumerate(["lider", "c1", "c2", "c3", "c4", "c5", "beto_cacador"]):
        arm(n, t, 100 - k * 170, G + 20 + (k % 2) * 30, expr="smug" if n != "beto_cacador" else "worried", flip=1)
        A[n].walk(t + 0.1, B1[7] - 0.1, 760 - k * 170, y1=G + 20 + (k % 2) * 30)
    f.effect(t, "quest", B1[7] - t, x=300, y=G - 600, s=1.0)
    sh(t, B1[7], "masmorra", (520, G - 420, 0.82), (600, G - 420, 0.86),
       cast=["lider", "c1", "c2", "c3", "c4", "c5", "beto_cacador"], props=["passagem"])
    ui(pow_(w(7, "curiosos") - 0.05, B1[7], "CURIOSOS..."))
    steps(t, B1[7], 0.18, 0.4)

    # ===================================================================== 7. the door slams (L8)
    t = B0[8]
    crack.at(t, 0, x=-3000)
    door.at(t, 0, x=540, open=1.0, s=0.75)
    for k, n in enumerate(["lider", "c1", "c2", "c3", "c4", "c5", "beto_cacador"]):
        y = G + 120 + (k % 3) * 60
        arm(n, t, 540 + (k - 3) * 30, G - 80, s=0.6, expr="neutral", flip=1)
        A[n].walk(t + 0.1 + k * 0.15, w(8, "uma") - 0.2, 160 + k * 120, y1=y)
        A[n].at(t + 0.1 + k * 0.15, 0.6, s=1.0)
    sh(t, w(8, "uma") - 0.05, "salao", (540, G - 380, 0.7), (540, G - 380, 0.75),
       cast=["lider", "c1", "c2", "c3", "c4", "c5", "beto_cacador"], props=["portao"])
    ui(tag(t + 0.05, w(8, "uma") - 0.05, "A SALA SECRETA"))
    steps(t, w(8, "uma"), 0.2, 0.4)
    t = w(8, "uma") - 0.05                                                   # BOOM: shut
    door.at(w(8, "fechou") - 0.4, 0.4, "lin", open=0.0)
    for k, n in enumerate(["lider", "c1", "c2", "c3", "c4", "c5", "beto_cacador"]):
        A[n].at(w(8, "fechou"), 0.2, expr="shock", **ARMS_UP)
        A[n].at(w(8, "fechou"), 0, flip=-1)
    f.shake(w(8, "fechou"), 0.6, 32)
    f.effect(w(8, "fechou"), "dust", 0.8, x=540, y=G - 200, s=2.0)
    sh(t, B1[8], "salao", (540, G - 480, 0.68), (540, G - 480, 0.72),
       cast=["lider", "c1", "c2", "c3", "c4", "c5", "beto_cacador"], props=["portao"])
    ui(pow_(w(8, "fechou"), B1[8], "BLAM!"))
    sfx((w(8, "fechou") - 0.4, "rise", 0.5), (w(8, "fechou"), "boom", 0.9), (w(8, "fechou") + 0.05, "thud", 0.8))

    # ===================================================================== 8. the statues (L9)
    t = B0[9]
    door.at(t, 0, x=-3000)
    stat.at(t, 0, x=540, y=G - 300, s=1.0, eye=0.0, arm=0.0)
    for k, n in enumerate(("lider", "c2", "beto_cacador", "c3")):
        arm(n, t, 180 + k * 240, G + 140, expr="worried", looky=-0.9, flip=1 if k < 2 else -1)
    sh(t, w(9, "e") - 0.05, "salao", (540, 600, 0.52), (540, 520, 0.56), cast=["lider", "c2", "beto_cacador", "c3"],
       props=["estatua"], e="lin")
    ui(rule(t + 0.05, w(9, "e") - 0.05, "ESTA SALA SECRETA TEM CRIATURAS EXTREMAMENTE PODEROSAS"))
    sfx((t, "rise", 0.4), (t + 0.5, "crickets", 0.3))
    t = w(9, "e") - 0.05                                                     # Beto feels it
    put(bet, t, 540, G, expr="worried", hold=CA.adaga, looky=-0.6, **GUARD)
    tremble(bet, t + 0.2, B1[9] - 0.1)
    f.effect(t + 0.2, "sweat", B1[9] - t, x=540, y=G - 520, s=0.8)
    sh(t, B1[9], "salao", cl(540, "beto_cacador", 2.0), push(cl(540, "beto_cacador", 2.0), 1.12),
       cast=["beto_cacador"])
    ui(tag(t + 0.05, B1[9], "TEM ALGO ERRADO..."))
    sfx((t + 0.2, "tick", 0.4), (t + 0.8, "tick", 0.4))

    # ===================================================================== 9. the first move (L10)
    t = B0[10]
    stat.at(t, 0, x=540, y=G + 1100, s=1.0, eye=0.0, arm=0.0)
    stat.at(w(10, "estátuas"), 0.4, eye=1.0)
    sh(t, w(10, "começou") - 0.05, "salao", (540, -170, 1.3), (540, -170, 1.5), props=["estatua"], e="lin")
    sfx((w(10, "estátuas"), "zap", 0.6), (w(10, "estátuas") + 0.1, "boom", 0.5))
    t = w(10, "começou") - 0.05                                              # it moves: panic
    stat.at(t, 0, x=760, y=G - 300, s=1.0, eye=1.0)
    stat.at(t + 0.1, 0.5, arm=0.7, step=1.0)
    stat.at(t + 0.6, 0.15, step=0.0)
    f.shake(t + 0.75, 0.4, 24)
    for k, n in enumerate(("c1", "c2", "beto_cacador", "c4")):
        put(A[n], t, 120 + k * 170, G + 140 + (k % 2) * 40, expr="shock", flip=1, **ARMS_UP)
        A[n].at(t + 0.3 + k * 0.05, 0.15, "out", jump=60)
        A[n].at(t + 0.5 + k * 0.05, 0.15, jump=0)
    sh(t, B1[10], "salao", (540, 650, 0.55), (540, 650, 0.58), cast=["c1", "c2", "beto_cacador", "c4"],
       props=["estatua"])
    ui(pow_(t + 0.3, B1[10], "ESTÁ VIVA!"))
    sfx((t + 0.75, "thud", 0.9), (t + 0.8, "boom", 0.5))

    # ===================================================================== 10. the massacre (L11-L12)
    t = B0[11]
    stat.at(t, 0, x=700, y=G - 300, eye=1.0, arm=0.0, step=0.0)
    arm("c5", t, 520, G + 100, expr="angry", flip=1)
    arm("c3", t, 260, G + 140, expr="shock", flip=1)
    smash(t + 0.4, 560, G - 200)
    poof(A["c5"], t + 0.5, 520)
    sh(t, B1[11], "salao", (540, 650, 0.55), (540, 650, 0.6), cast=["c5", "c3"], props=["estatua"])
    ui(pow_(w(11, "massacre") - 0.1, B1[11], "MASSACRE!"))
    t = B0[12]                                                               # their powers: useless
    stat.at(t, 0, x=760, eye=1.0, arm=0.0)
    put(A["c2"], t, 300, G + 100, expr="angry", flip=1, hold=CA.cajado, **SWING)
    f.effect(t + 0.2, "beam", 0.6, x=650, y=G - 700, s=1.0)
    f.effect(t + 0.4, "zap", 0.6, x=760, y=G - 900, s=1.3)
    A["c2"].at(t + 1.0, 0.2, expr="shock")
    sh(t, w(12, "menor") - 0.05, "salao", (560, 600, 0.55), (560, 600, 0.58), cast=["c2"], props=["estatua"])
    ui(pow_(t + 1.0, w(12, "menor") - 0.05, "NADA!"))
    sfx((t + 0.2, "zap", 0.7), (t + 0.4, "zap", 0.5), (t + 1.0, "ui_error", 0.6))
    t = w(12, "menor") - 0.05                                                # the leader's sword breaks... on stone
    put(lid, t, 540, G, expr="shock", hold=CA.espada, **SWING)
    lid.at(t + 0.4, 0.15, **GUARD)
    f.effect(t + 0.5, "burst", 0.6, x=600, y=G - 400, s=1.0)
    tremble(lid, t + 0.7, B1[12])
    sh(t, B1[12], "salao", cl(540, "lider", 1.7), push(cl(540, "lider", 1.7), 1.1), cast=["lider"])
    ui(rule(t + 0.05, B1[12], "SEM A MENOR CHANCE CONTRA AQUELAS CRIATURAS"))
    sfx((t + 0.5, "punch", 0.6), (t + 0.6, "ui_error", 0.5))

    # ===================================================================== 11. the escape: some fall (L13-L14)
    t = B0[13]                                                               # looking for a way out: the door is shut
    door.at(t, 0, x=540, open=0.0, s=0.75)
    for k, n in enumerate(("c1", "c3", "c4")):
        put(A[n], t, 900 - k * 170, G + 100, expr="cry", flip=-1, **ARMS_UP)
        A[n].walk(t, w(13, "outros") - 0.3, 420 + k * 120, kind="run", y1=G + 60)
    sh(t, w(13, "outros") - 0.05, "salao", (540, G - 380, 0.7), (540, G - 380, 0.75), cast=["c1", "c3", "c4"],
       props=["portao"])
    ui(pow_(w(13, "saída") - 0.1, w(13, "outros") - 0.05, "FECHADA!"))
    steps(t, w(13, "outros") - 0.3, 0.1, 0.5)
    sfx((w(13, "saída"), "punch", 0.5), (w(13, "saída") + 0.2, "punch", 0.5))
    t = w(13, "outros") - 0.05                                               # others fall: poof, poof
    door.at(t, 0, x=-3000)
    stat.at(t, 0, x=780, eye=1.0, arm=0.0)
    put(A["c3"], t, 380, G + 120, expr="cry", flip=-1, **ARMS_UP)
    put(A["c4"], t, 620, G + 80, expr="cry", flip=-1, **ARMS_UP)
    smash(t + 0.3, 620)
    poof(A["c4"], t + 0.4, 620)
    smash(t + 1.0, 380)
    poof(A["c3"], t + 1.1, 380)
    sh(t, B1[13], "salao", (560, 650, 0.55), (560, 650, 0.6), cast=["c3", "c4"], props=["estatua"])
    t = B0[14]                                                               # the leader: someone has to stay
    put(lid, t, 540, G, expr="worried", hold=CA.espada, **GUARD)
    lid.at(w(14, "abandonar"), 0.3, lookx=-0.8, expr="angry")
    f.effect(t + 0.2, "quest", w(14, "abandonar") - t, x=540, y=G - 700, s=1.0)
    sh(t, w(14, "alguém") - 0.05, "salao", cl(540, "lider", 1.8), push(cl(540, "lider", 1.8), 1.1), cast=["lider"])
    sfx((t + 0.2, "tick", 0.4))
    t = w(14, "alguém") - 0.05                                               # eyes on Beto
    for n, x in (("lider", 760), ("c1", 920), ("c2", 600)):
        put(A[n], t, x, G + 20, flip=-1, expr="smug", lookx=-0.8, hold=ARMS[n], **GUARD)
    put(bet, t, 220, G + 60, flip=1, expr="shock", lookx=0.8, hold=CA.adaga, **GUARD)
    sh(t, B1[14], "salao", (540, G - 400, 0.95), (540, G - 400, 1.0), cast=["lider", "c1", "c2", "beto_cacador"])
    ui(tag(t + 0.05, B1[14], "ALGUÉM TEM QUE FICAR..."))

    # ===================================================================== 12. guess who stays (L15-L18)
    t = B0[15]
    for k, n in enumerate(("lider", "c1", "c2")):
        put(A[n], t, 300 + k * 220, G + 20, flip=1, expr="smug", lookx=0.9, hold=ARMS[n], **GUARD)
    f.effect(t + 0.1, "quest", B1[15] - t, x=540, y=G - 700, s=1.2)
    sh(t, B1[15], "salao", (540, G - 400, 1.0), (560, G - 400, 1.05), cast=["lider", "c1", "c2"])
    ui(tag(t + 0.05, B1[15], "ADIVINHA QUEM?"))
    sfx((t + 0.2, "tick", 0.5), (t + 0.8, "tick", 0.5))
    t = B0[16]                                                               # yes. Beto.
    put(bet, t, 540, G, expr="shock", hold=CA.adaga, **GUARD)
    bet.at(w(17, "beto"), 0.2, "out", expr="cry", **ARMS_UP)
    sh(t, B1[17], "salao", cl(540, "beto_cacador", 1.8), cl(540, "beto_cacador", 2.8), cast=["beto_cacador"], e="out")
    ui(pow_(w(17, "beto") - 0.05, B1[17], "O BETO!"))
    sfx((w(16, "isso"), "boing", 0.5), (w(17, "beto"), "boom", 0.6))
    t = B0[18]                                                               # they run out the small exit; he trips
    door.at(t, 0, x=900, s=0.6, open=1.0)
    for k, n in enumerate(("lider", "c1", "c2")):
        put(A[n], t, 500 + k * 120, G + 40, flip=1, expr="worried", **ARMS_UP)
        A[n].walk(t, t + 1.1 + k * 0.1, 900, kind="run", y1=G - 60)
        A[n].at(t + 0.9 + k * 0.1, 0.2, s=0.5)
        hide(A[n], t=t + 1.15 + k * 0.1)
    put(bet, t, 200, G + 60, flip=1, expr="cry", **ARMS_UP)
    bet.walk(t + 0.2, t + 1.2, 520, kind="run")
    bet.at(t + 1.2, 0.2, "out", lean=80, jump=30, expr="dizzy")
    bet.at(t + 1.4, 0.2, jump=0, y=G + 80, lean=88)
    door.at(t + 1.6, 0.3, open=0.0)
    sh(t, w(18, "ele") - 0.05, "salao", (560, G - 420, 0.8), (600, G - 420, 0.84),
       cast=["lider", "c1", "c2", "beto_cacador"], props=["portao"])
    ui(tag(t + 0.05, w(18, "ele") - 0.05, "ABANDONARAM O BETO!"))
    steps(t, t + 1.2, 0.1, 0.5)
    sfx((t + 1.2, "thud", 0.6), (t + 1.9, "boom", 0.7))
    t = w(18, "ele") - 0.05                                                  # alone
    door.at(t, 0, x=-3000)
    put(bet, t, 540, G + 120, expr="teary", lean=0, looky=-0.4, armL=30, elbL=-60, armR=30, elbR=-60)
    sh(t, B1[18], "salao", (540, 600, 0.55), (540, 560, 0.6), cast=["beto_cacador"], e="lin")
    ui(pow_(w(18, "sozinho") - 0.1, B1[18], "SOZINHO..."))
    sfx((t, "sad", 0.6))

    # ===================================================================== 13-14. the last try, the end (L19-L20)
    t = B0[19]                                                               # dodging, desperate
    stat.at(t, 0, x=760, y=G - 300, s=1.0, eye=1.0, arm=0.0)
    put(bet, t, 320, G + 120, expr="cry", hold=CA.adaga, **GUARD)
    bet.at(t + 0.4, 0.2, "out", x=200, jump=60)
    bet.at(t + 0.6, 0.2, jump=0)
    smash(t + 0.4, 360, G - 150)
    sh(t, w(19, "mas") - 0.05, "salao", (520, 650, 0.55), (520, 650, 0.58), cast=["beto_cacador"],
       props=["estatua"])
    ui(tag(t + 0.05, w(19, "mas") - 0.05, "SEM SAÍDA!"))
    t = w(19, "mas") - 0.05                                                  # the shadow over him
    put(bet, t, 540, G, expr="cry", looky=-0.9, **ARMS_UP)
    sh(t, w(19, "esmagado") - 0.05, "salao", cl(540, "beto_cacador", 2.2), push(cl(540, "beto_cacador", 2.2), 1.2),
       cast=["beto_cacador"], e="lin")
    ui(CA.escuro(t, w(19, "esmagado"), 0, 170))
    sfx((t, "rise", 0.6))
    t = w(19, "esmagado") - 0.05                                             # the foot comes down. black.
    stat.at(t, 0, x=540, y=G + 1100, eye=1.0)
    f.shake(t + 0.15, 0.5, 40)
    sh(t, B1[19], "salao", (540, -170, 1.3), (540, -170, 1.4), props=["estatua"])
    ui(CA.escuro(t + 0.2, t + 0.5), (t + 0.5, B1[20], lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920),
                                                                                fill(0x000000))))
    sfx((t + 0.15, "boom", 0.9), (t + 0.2, "thud", 0.9), (t + 0.7, "powerdown", 0.6))
    t = B0[20]                                                               # 'when it all seemed over...'
    sh(t, B1[20], "salao", (540, 600, 0.6))
    ui(tag(t + 0.3, B1[20], "FIM...?"))
    sfx((t + 0.3, "tick", 0.4), (t + 1.2, "tick", 0.4))

    # ===================================================================== 15. a second chance (L21-L24)
    t = B0[21]                                                               # eyes snap open
    put(bet, t, 540, G, expr="neutral", blink=1.0)
    bet.at(w(21, "abriu"), 0.12, blink=0.0, expr="shock")
    sh(t, B1[21], "quarto_noite", cl(540, "beto_cacador", 2.6), push(cl(540, "beto_cacador", 2.6), 1.06),
       cast=["beto_cacador"])
    ui(CA.escuro(t, w(21, "abriu"), 255, 0))
    sfx((w(21, "abriu"), "zap", 0.6), (w(21, "abriu") + 0.05, "rise", 0.5))
    t = B0[22]                                                               # alive?! in a hospital bed
    put(bet, t, 540, G + 60, expr="shock", **ARMS_UP)
    sh(t, B1[22], "quarto_noite", (560, G - 380, 1.0), (560, G - 380, 1.05), cast=["beto_cacador"])
    ui(pow_(w(22, "vivo") - 0.1, B1[22], "VIVO?!"),
       rule(t + 0.05, B1[22], "BETO MORREU NA MASMORRA... E DESPERTOU DE NOVO"))
    sfx((w(22, "vivo"), "ding", 0.6))
    t = B0[23]                                                               # the system window
    put(bet, t, 540, G + 300, expr="shock", looky=-0.6)
    sh(t, B1[23], "quarto_noite", (540, G - 260, 1.6), (540, G - 260, 1.7), cast=["beto_cacador"])
    ui(CA.sistema(w(23, "mensagem") - 0.2, BLACK),
       rule(t + 0.05, B1[23], "O SISTEMA SÓ APARECE DEPOIS QUE BETO ACORDA"))
    sfx((w(23, "mensagem") - 0.2, "beep", 0.7), (w(23, "mensagem"), "ui_pop", 0.6))
    for k in range(4):
        sfx((w(23, "mensagem") + 0.3 + k * 0.6, "tick", 0.4))
    t = B0[24]                                                               # determined: part 2
    put(bet, t, 540, G + 300, expr="proud", looky=-0.4, **FISTS)
    f.effect(t + 0.3, "aura", BLACK - t, x=540, y=G - 100, s=1.0)
    sh(t, BLACK, "quarto_noite", (540, G - 260, 1.7), (540, G - 260, 2.0), cast=["beto_cacador"], e="lin")
    sfx((t + 0.3, "rise", 0.6))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       tag(BLACK + 0.05, END + 1, "CONTINUA NA PARTE 2..."))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "epic"), (B0[3], "light"), (B0[8], "dark"), (B0[11], "epic"), (B0[18], "soft"), (B0[21], "dark")]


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
