"""'Nessa cidade, o monstro escolhia quem dançava primeiro!': every Friday a monster points at someone who must dance;
a wrong step and you're carried to its cave. Beto is the worst dancer ever, until the monster points at his mom:
his horrible dance scares the monster away for good. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice danca && python -m toon2d.beto_voice danca      word timings
python -m toon2d.danca --check                                         check_*.jpg
python -m toon2d.danca                                                 out.mp4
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
from . import danca_art as DA
from . import poder_art as PO
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "danca")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 7.5                                                  # stay under 2:02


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




import random as _rnd


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "mae_beto", "lucas", "filho", "filha", "prefeito", "e1", "e2", "e3", "e5", "e7", "e8"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}

    def put(n, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        A[n].at(t, 0, **dict(REST, x=x, y=y, **kw))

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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props) + list(BAL) + ["coroa"],
               e=e)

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

    def gone(n, t):
        A[n].at(t, 0, x=-3000)

    def clear(t):
        for n in PEOPLE:
            gone(n, t)

    BAL = {k_: f.prop(k_, PI.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bnem", "COM ESSA DANÇA, NEM O|MONSTRO VAI QUERER VOCÊ!"), ("bassim", "ASSIM TÁ RUIM|O SUFICIENTE?"),
                          ("bbom", "AINDA TÁ|BOM DEMAIS!"), ("bmae", "MÃE!")]}

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    mon = f.prop("mon", DA.monstro, x=-3000, y=G + 20, s=0.95, flip=-1, eyes=1.0, mouth=0.0, arm=0.0, cover=0.0,
                 breathe=0.0, shiver=0.0, z=-150)
    mon.at(0, END, "lin", breathe=END)
    cave = f.prop("cave", DA.caverna, x=-3000, y=G + 20, s=1.0, z=-900)
    coroa = f.prop("coroa", PO.coroa, x=-3000, y=G - 700, s=0.7, z=980)
    RULES = []

    def M(t, **kw):
        mon.at(t, 0, **dict(dict(eyes=1.0, mouth=0.0, arm=0.0, cover=0.0, shiver=0.0, s=0.95, flip=-1, y=G + 20, z=-150), **kw))

    def dance(n, t0, t1, bad=False, seed=1, gap=None):
        """Good dance: a smooth two-step. Bad dance: random flailing."""
        r = _rnd.Random(seed)
        gap = gap or (0.18 if bad else 0.3)
        t, k = t0, 0
        while t < t1 - 0.05:
            if bad:
                A[n].at(t, gap * 0.8, armL=r.uniform(-20, 190), armR=r.uniform(-20, 190), elbL=r.uniform(-110, 110),
                        elbR=r.uniform(-110, 110), lean=r.uniform(-25, 25), tilt=r.uniform(-15, 15),
                        legL=r.uniform(-30, 40), legR=r.uniform(-30, 40), jump=r.choice((0, 0, 40, 70)))
            else:
                sd = 1 if k % 2 == 0 else -1
                A[n].at(t, gap * 0.9, armL=150 if sd > 0 else 40, armR=40 if sd > 0 else 150, elbL=20, elbR=20,
                        lean=8 * sd, legL=18 if sd > 0 else 3, legR=3 if sd > 0 else 18, jump=20, squash=0.97)
                A[n].at(t + gap * 0.5, gap * 0.4, jump=0, squash=1.0)
            t += gap
            k += 1
        A[n].at(t1, 0.15, lean=0, tilt=0, jump=0, legL=3, legR=3)

    def crown(t0, t1, x, n="alfredo", y=G):
        coroa.at(t0, 0, x=x, y=y - 525 * H[n] - 20)
        coroa.at(t1, 0, x=-3000)

    # ===================================================================== 1. hook: the monster rises (L0)
    m = w(0, "gigante") - 0.1
    M(0.0, x=760, y=G + 900, mouth=0.6)
    mon.at(0.05, 0.9, "back", y=G + 20)
    mon.at(1.0, 0.4, mouth=0.1)
    for n, x, fl in (("e1", 100, 1), ("e2", 290, 1), ("filha", 470, 1)):
        put(n, 0.0, x, expr="neutral", flip=fl)
        A[n].at(0.4, 0.2, expr="shock", lean=-8, **PLEAD)
    f.shake(0.2, 0.8, 14)
    sh(0.0, m, "praca_noite", (520, G - 600, 0.7), (520, G - 620, 0.74), cast=PEOPLE, props=["mon"])
    sfx((0.05, "boom", 0.9), (0.2, "grow", 0.6))
    M(m, x=540, mouth=0.4)
    sh(m, B1[0], "praca_noite", (540, G - 900, 1.4), (540, G - 900, 1.55), props=["mon"])
    ui(pow_(w(0, "praça"), B1[0], "TODA SEXTA!"))
    sfx((m + 0.1, "metal_heavy", 0.3))
    RULES.append(rule(0.05, B1[0], "TODA SEXTA, UM MONSTRO APARECE NA PRAÇA"))

    # ===================================================================== 2. he points: you dance (L1)
    t = B0[1]
    m = w(1, "essa") - 0.1
    clear(t)
    M(t, x=860)
    mon.at(w(1, "apontava") - 0.1, 0.3, "back", arm=0.6)
    for n, x in (("e1", 120), ("e2", 320)):
        put(n, t, x, expr="worried")
    A["e1"].at(w(1, "alguém"), 0.2, expr="shock", jump=30)
    A["e1"].at(w(1, "alguém") + 0.2, 0.2, jump=0)
    f.effect(w(1, "alguém"), "rays", m - w(1, "alguém"), x=120, y=G - 300, s=0.8)
    sh(t, m, "praca_noite", (520, G - 620, 0.72), cast=PEOPLE, props=["mon"])
    sfx((w(1, "apontava"), "ui_drop", 0.5))
    put("e1", m, 540, expr="worried")
    dance("e1", m + 0.2, B1[1], seed=3)
    sh(m, B1[1], "praca_noite", cl(540, "e1", 1.5), cl(540, "e1", 1.65), cast=["e1"])
    ui(tag(m + 0.1, B1[1], "DANCE!"))
    RULES.append(rule(t, B1[1], "QUEM ELE APONTA TEM QUE DANÇAR"))

    # ===================================================================== 3. good dancer: free (L2)
    t = B0[2]
    clear(t)
    put("e1", t, 330, expr="joy")
    dance("e1", t, w(2, "liberado"), seed=4)
    A["e1"].walk(w(2, "liberado") + 0.1, B1[2], -200)
    M(t, x=860)
    mon.at(t + 0.4, 0.3, mouth=0.2)
    f.effect(w(2, "liberado"), "sparkle", 0.8, x=330, y=G - 600, s=1.0)
    sh(t, B1[2], "praca_noite", (540, G - 620, 0.72), cast=PEOPLE, props=["mon"])
    ui(tag(w(2, "liberado"), B1[2], "LIBERADO!"))
    sfx((w(2, "liberado"), "ui_confirm", 0.6))

    # ===================================================================== 4. a wrong step: to the cave (L3)
    t = B0[3]
    m = w(3, "era") - 0.1
    clear(t)
    put("e2", t, 540, expr="worried")
    dance("e2", t, t + 0.6, seed=5)
    A["e2"].at(t + 0.7, 0.25, lean=-70, expr="shock", y=G + 30, legL=40)
    sh(t, m, "praca_noite", cl(540, "e2", 1.4), cl(540, "e2", 1.5), cast=["e2"])
    ui(pow_(t + 0.75, m, "ERROU!"))
    sfx((t + 0.7, "bodyfall", 0.7), (t + 0.8, "ui_error", 0.5))
    clear(m)
    cave.at(m, 0, x=540, s=1.0)
    M(m, x=880, flip=-1, arm=0.6, s=0.75, z=-700)
    mon.at(m + 0.1, B1[3] - m, "lin", x=560, s=0.6)
    put("e2", m, 880 - 270, y=G - 380, expr="cry", s=0.6, **ARMS_UP)
    A["e2"].at(m + 0.1, B1[3] - m, "lin", x=560 - 210, y=G - 300, s=0.5)
    sh(m, B1[3], "praca_noite", (540, G - 560, 0.75), (540, G - 580, 0.8), cast=PEOPLE, props=["cave", "mon"])
    sfx((m + 0.1, "whoosh", 0.5))
    RULES.append(rule(m, B1[3], "QUEM ERRA O PASSO É LEVADO PARA A CAVERNA"))

    # ===================================================================== 5. the town trains all week (L4)
    t = B0[4]
    clear(t)
    cave.at(t, 0, x=-3000)
    mon.at(t, 0, x=-3000)
    for k, (n, x) in enumerate((("e5", 140), ("e7", 400), ("filha", 660), ("prefeito", 920))):
        put(n, t, x, expr="happy")
        dance(n, t, B1[4], seed=1)
    sh(t, B1[4], "praca", two(540, z=0.88), cast=PEOPLE)
    ui(tag(t + 0.1, B1[4], "TREINANDO A SEMANA TODA"))
    sfx((t + 0.1, "ding", 0.4))

    # ===================================================================== 6. except Beto (L5, L6)
    t = B0[5]
    clear(t)
    put("beto", t, 540, expr="smile", **SHRUG)
    sh(t, B1[5], "praca", cl(540, "beto", 1.7), cl(540, "beto", 1.85), cast=["beto"])
    ui(pow_(t + 0.05, B1[5], "MENOS O BETO!"))
    t = B0[6]
    put("beto", t, 540, expr="effort")
    dance("beto", t, B1[6], bad=True, seed=7)
    sh(t, B1[6], "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(t + 0.1, B1[6], "O PIOR DANÇARINO DA HISTÓRIA"))
    sfx((t + 0.2, "ui_scratch", 0.5))

    # ===================================================================== 7. trips, falls, knocks someone over (L7)
    t = B0[7]
    tt, tc, td = w(7, "tropeçava"), w(7, "caía"), w(7, "derrubava")
    clear(t)
    put("beto", t, 330, expr="effort")
    put("e3", t, 700, expr="neutral", flip=-1)
    dance("beto", t, tt, bad=True, seed=8)
    A["beto"].at(tt, 0.2, lean=25, expr="shock", x=420)
    A["beto"].at(tc, 0.25, lean=75, y=G + 30, x=560)
    A["e3"].at(td, 0.25, lean=70, expr="dizzy", y=G + 30, x=860)
    f.effect(tc + 0.1, "dust", 0.8, x=560, y=G - 40, s=1.0)
    f.effect(td + 0.1, "stars", 1.2, x=860, y=G - 300, s=0.8)
    sh(t, B1[7], "praca", two(560, z=1.0), cast=PEOPLE)
    ui(pow_(td, B1[7], "CATAPLOFT!"))
    sfx((tt, "whoosh", 0.4), (tc, "bodyfall", 0.7), (td, "bodyfall", 0.7))

    # ===================================================================== 8. Alfredo, king of dance (L8)
    t = B0[8]
    m = w(8, "vivia") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="proud")
    dance("alfredo", t, m, seed=2)
    crown(t, m, 540)
    f.effect(t + 0.1, "sparkle", m - t, x=540, y=G - 800, s=1.1)
    sh(t, m, "praca", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    ui(tag(t + 0.1, m, "O REI DA DANÇA"))
    put("alfredo", m, 760, expr="joy", flip=-1, **POINT)
    put("beto", m, 300, expr="cry", lean=60, y=G + 20)
    for j in range(5):
        A["alfredo"].at(m + 0.1 + j * 0.3, 0.15, squash=0.94 if j % 2 == 0 else 1.0)
    sh(m, B1[8], "praca", two(530, z=1.05), cast=PEOPLE)
    ui(pow_(m + 0.1, B1[8], "HAHAHA!"))
    sfx((m + 0.1, "laugh_crowd", 0.4))

    # ===================================================================== 9. "not even the monster" (L9)
    t = B0[9]
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    crown(t, B1[9], 540)
    A["alfredo"].talk(t + 0.05, B1[9] - 0.2)
    sh(t, B1[9], "praca", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"])
    bub("bnem", t + 0.05, B1[9], 540, 470)

    # ===================================================================== 10. Friday again (L10)
    t = B0[10]
    clear(t)
    for n, x, fl in (("e1", 110, 1), ("filha", 300, 1), ("mae_beto", 520, 1), ("beto", 720, -1), ("alfredo", 930, -1)):
        put(n, t, x, expr="worried", flip=fl)
    sh(t, B1[10], "praca_noite", two(530, z=0.88), cast=PEOPLE)
    ui(NA.suspense(t, B1[10], 110), tag(t + 0.05, B1[10], "SEXTA-FEIRA"))
    sfx((t + 0.1, "wood_knock", 0.4))

    # ===================================================================== 11. he points... at Beto's mom (L11)
    t = B0[11]
    m = w(11, "apontou") - 0.1
    clear(t)
    M(t, x=540, s=0.95)
    for j in range(3):
        mon.at(t + j * 0.7, 0.35, flip=1 if j % 2 == 0 else -1)
    sh(t, m, "praca_noite", (540, G - 900, 1.3), (540, G - 900, 1.4), props=["mon"])
    sfx((t + 0.2, "ui_question", 0.4))
    put("mae_beto", m, 330, expr="shock", **PLEAD)
    put("beto", m, 110, expr="shock")
    M(m, x=900, arm=0.0)
    mon.at(m + 0.05, 0.3, "back", arm=0.6)
    f.effect(m + 0.3, "rays", B1[11] - m, x=330, y=G - 300, s=0.9)
    sh(m, B1[11], "praca_noite", (520, G - 620, 0.72), cast=PEOPLE, props=["mon"])
    bub("bmae", w(11, "mãe"), B1[11], 160, 640)
    sfx((m + 0.1, "boom", 0.5))

    # ===================================================================== 12. she trembles, misses the step (L12)
    t = B0[12]
    m = w(12, "errou") - 0.1
    clear(t)
    put("mae_beto", t, 540, expr="worried", shake=0.8, **PLEAD)
    dance("mae_beto", w(12, "tentou"), m, seed=9)
    sh(t, m, "praca_noite", cl(540, "mae_beto", 1.5), cl(540, "mae_beto", 1.6), cast=["mae_beto"])
    put("mae_beto", m, 540, expr="shock")
    A["mae_beto"].at(m + 0.1, 0.25, lean=-60, legR=40, y=G + 30)
    sh(m, B1[12], "praca_noite", cl(540, "mae_beto", 1.2), cl(540, "mae_beto", 1.3), cast=["mae_beto"])
    ui(pow_(m + 0.15, B1[12], "ERROU!"))
    sfx((m + 0.1, "bodyfall", 0.6), (m + 0.2, "ui_error", 0.5))

    # ===================================================================== 13. the roar, the arm (L13)
    t = B0[13]
    m = w(13, "esticou") - 0.1
    clear(t)
    M(t, x=540, mouth=0.0)
    mon.at(t + 0.1, 0.3, mouth=1.0)
    f.shake(t + 0.15, 0.9, 16)
    sh(t, m, "praca_noite", (540, G - 930, 1.5), (540, G - 930, 1.7), props=["mon"])
    sfx((t + 0.15, "boom", 0.8), (t + 0.2, "grow", 0.6))
    ui(pow_(t + 0.2, m, "ROAAAR!"))
    put("mae_beto", m, 300, expr="cry", lean=-30, y=G + 10, **PLEAD)
    M(m, x=960, mouth=0.6, arm=0.2)
    mon.at(m + 0.05, B1[13] - m, arm=0.6, x=880)
    sh(m, B1[13], "praca_noite", (540, G - 620, 0.72), cast=PEOPLE, props=["mon"])

    # ===================================================================== 14. Beto jumps in and dances (L14)
    t = B0[14]
    m = w(14, "e") - 0.1
    clear(t)
    put("mae_beto", t, 160, expr="cry", lean=-30, y=G + 10, **PLEAD)
    put("beto", t, -200, expr="angry", jump=0)
    A["beto"].at(w(14, "pulou") - 0.1, 0.25, "out", x=420, jump=180, **ARMS_UP)
    A["beto"].at(w(14, "pulou") + 0.15, 0.2, jump=0, **dict(SHRUG))
    M(t, x=920, arm=0.6, mouth=0.6)
    sh(t, m, "praca_noite", (540, G - 620, 0.72), cast=PEOPLE, props=["mon"])
    sfx((w(14, "pulou") - 0.1, "whoosh", 0.6), (w(14, "pulou") + 0.15, "bodyfall", 0.4))
    put("beto", m, 540, expr="effort")
    dance("beto", m, B1[14], bad=True, seed=11)
    sh(m, B1[14], "praca_noite", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(m + 0.05, B1[14], "PAREM TUDO!"))

    # ===================================================================== 15. the most horrible dance (L15)
    t = B0[15]
    m = w(15, "horrível") - 0.1
    clear(t)
    put("beto", t, 540, expr="joy")
    dance("beto", t, B1[15], bad=True, seed=12, gap=0.14)
    f.effect(t + 0.1, "speed", m - t, x=540, y=G - 350, s=0.8)
    sh(t, m, "praca_noite", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    sfx((t + 0.1, "ui_scratch", 0.5))
    clear(m)
    for n, x, fl in (("e1", 140, 1), ("filha", 380, 1), ("alfredo", 680, -1), ("prefeito", 930, -1)):
        put(n, m, x, expr="shock", flip=fl, lean=-12, **PLEAD)
    sh(m, B1[15], "praca_noite", two(540, z=0.9), cast=PEOPLE)
    ui(tag(m + 0.05, B1[15], "A DANÇA MAIS HORRÍVEL DA HISTÓRIA"))
    sfx((m + 0.1, "ui_error", 0.4))

    # ===================================================================== 16. the monster is scared! (L16)
    t = B0[16]
    m = w(16, "ficou") - 0.6
    clear(t)
    put("beto", t, 300, expr="effort")
    dance("beto", t, m, bad=True, seed=13, gap=0.14)
    M(t, x=900, mouth=0.4)
    sh(t, m, "praca_noite", (560, G - 620, 0.72), cast=PEOPLE, props=["mon"])
    M(m, x=540, eyes=0.6, mouth=0.3, shiver=1.0)
    f.effect(m + 0.1, "sweat", B1[16] - m, x=540, y=G - 1000, s=1.4)
    sh(m, B1[16], "praca_noite", (540, G - 900, 1.4), (540, G - 900, 1.55), props=["mon"])
    ui(pow_(w(16, "medo"), B1[16], "MEDO?!"))
    sfx((m + 0.1, "ui_question", 0.6))
    RULES.append(rule(m, B1[16], "O MONSTRO TEM MEDO DE DANÇA RUIM"))

    # ===================================================================== 17. eyes covered, scream, gone (L17)
    t = B0[17]
    m = w(17, "fugiu") - 0.1
    M(t, x=540, eyes=0.6, mouth=0.3, shiver=1.0)
    mon.at(t + 0.1, 0.3, cover=1.0)
    mon.at(w(17, "gritou"), 0.2, mouth=1.0)
    sh(t, m, "praca_noite", (540, G - 900, 1.4), (540, G - 900, 1.5), props=["mon"])
    ui(pow_(w(17, "gritou"), m, "AAAAHH!"))
    sfx((w(17, "gritou"), "fiiiu", 0.6))
    M(m, x=700, flip=1, cover=1.0, mouth=1.0, s=0.7)
    mon.at(m + 0.05, B1[17] - m, "lin", x=1700)
    for n, x, fl in (("e1", 120, 1), ("filha", 330, 1)):
        put(n, m, x, expr="joy", flip=fl, **ARMS_UP)
    steps(m + 0.05, B1[17], 0.2, 0.7)
    f.effect(m + 0.1, "speed", B1[17] - m, x=900, y=G - 400, s=1.0)
    sh(m, B1[17], "praca_noite", (540, G - 560, 0.75), cast=PEOPLE, props=["mon"])
    ui(tag(m + 0.1, B1[17], "PARA SEMPRE!"))

    # ===================================================================== 18. everyone dances badly on purpose (L18)
    t = B0[18]
    clear(t)
    mon.at(t, 0, x=-3000)
    for k, (n, x) in enumerate((("e5", 120), ("prefeito", 340), ("mae_beto", 560), ("e7", 780), ("lucas", 990))):
        put(n, t, x, expr="joy")
        dance(n, t, B1[18], bad=True, seed=20 + k)
    sh(t, B1[18], "praca", two(550, z=0.86), cast=PEOPLE)
    ui(pow_(t + 0.1, B1[18], "DE PROPÓSITO!"))
    sfx((t + 0.1, "laugh_crowd", 0.4))
    RULES.append(rule(t, B1[18], "DANÇAR BEM AGORA É PROIBIDO"))

    # ===================================================================== 19. bad dance class with Beto (L19)
    t = B0[19]
    m = w(19, "teve") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="shock")
    coroa.at(t, 0, x=540, y=G - 525 * H["alfredo"] - 20)
    coroa.at(t + 0.6, 0.5, "lin", y=G + 60)
    coroa.at(m, 0, x=-3000)
    sh(t, m, "classroom", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.6), cast=["alfredo"], props=["coroa"])
    sfx((t + 0.7, "metal", 0.5))
    put("beto", m, 280, expr="smug", hold=DA.cartaz, **SIGN)
    put("alfredo", m, 760, expr="effort", flip=-1)
    dance("alfredo", m + 0.3, B1[19], bad=True, seed=30)
    sh(m, B1[19], "classroom", two(520, z=0.95), cast=PEOPLE)
    sfx((m + 0.2, "ding", 0.5))

    # ===================================================================== end: bad enough? still too good
    m1 = BLACK + 2.4
    m2 = m1 + 2.2
    clear(BLACK)
    put("alfredo", BLACK, 540, expr="effort")
    dance("alfredo", BLACK, m1, bad=True, seed=31)
    sh(BLACK, m1, "classroom", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    bub("bassim", BLACK + 0.3, m1, 540, 470)
    put("beto", m1, 540, expr="smug", hold=DA.cartaz, **SIGN)
    A["beto"].talk(m1 + 0.05, m2 - 0.3)
    sh(m1, m2, "classroom", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    bub("bbom", m1 + 0.05, m2, 720, 560, side=-1)
    clear(m2)
    put("alfredo", m2, 540, expr="cry")
    dance("alfredo", m2 + 0.2, END, bad=True, seed=32, gap=0.12)
    f.effect(m2 + 0.2, "sweat", END - m2, x=540, y=G - 560, s=1.0)
    sh(m2, END, "classroom", cl(540, "alfredo", 1.2), cl(540, "alfredo", 1.3), cast=["alfredo"], e="out")
    ui(tag(m2 + 0.1, END, "O EX-REI DA DANÇA"))
    sfx((m2 + 0.2, "laugh_crowd", 0.4))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[4], "light"), (B0[10], "dark"), (B0[14], "epic"), (B0[18], "light")]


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
