"""'Nessa cidade, todo mundo ia para a festa... menos o Beto!': every Friday the whole town goes to a mystery party in
the mansion on the hill; Alfredo keeps the list and Beto is never on it. Nobody comes back. Beto sneaks in, finds
everyone hypnotized by a giant disco ball and pulls the plug: the owner was Alfredo. Narration: ElevenLabs "Will -
Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice festa && python -m toon2d.beto_voice festa      word timings
python -m toon2d.festa --check                                         check_*.jpg
python -m toon2d.festa                                                 out.mp4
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
from . import festa_art as FE
from . import poder_art as PO
from . import bonzinho_art as BZ
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "festa")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 5.6                                                  # stay under 2:02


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
    PEOPLE = ["beto", "alfredo", "lucas", "professora", "prefeito", "mae_beto", "filho", "filha", "e1", "e2", "e3",
              "e5", "e7", "e8"]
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

    def gone(n, t):
        A[n].at(t, 0, x=-3000)

    def clear(t):
        for n in PEOPLE:
            gone(n, t)

    BAL = {k_: f.prop(k_, PI.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bnao", "SEU NOME NÃO|ESTÁ NA LISTA!"), ("bnao2", "SEU NOME NÃO|ESTÁ NA LISTA!"),
                          ("bnaaao", "NÃÃÃÃO!"), ("bonde", "ONDE EU ESTOU?"), ("bfui", "EU POSSO|EXPLICAR...")]}

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    morro = f.prop("morro", FE.morro, x=-3000, y=G - 250, s=0.9, ph=0.0, z=-2000)
    gate = f.prop("gate", FE.portao, x=-3000, y=G + 10, s=1.0, ph=0.0, z=-400)
    big = f.prop("big", FE.lista_big, x=-3000, y=G - 560, s=1.0, mark=0.0, z=900)
    pista = f.prop("pista", FE.pista, x=-3000, y=G + 60, ph=0.0, on=1.0, z=-3000)
    globo = f.prop("globo", FE.globo, x=-3000, y=G - 1000, s=1.0, ph=0.0, on=1.0, px=900.0, py=G - 60.0,
                   pulled=0.0, z=-1500)
    win = f.prop("win", FE.janela, x=-3000, y=G + 200, s=1.0, ph=0.0, z=-1000)
    for p_ in (morro, gate, pista, globo, win):
        p_.at(0, END, "lin", ph=END)
    RULES = []

    def dance(n, t0, t1, seed=1, gap=0.3, robot=False):
        t, k = t0, 0
        while t < t1 - 0.05:
            sd = 1 if k % 2 == 0 else -1
            if robot:
                A[n].at(t, 0.08, armL=90 if sd > 0 else 10, armR=10 if sd > 0 else 90, elbL=90, elbR=90,
                        tilt=6 * sd, jump=10)
            else:
                A[n].at(t, gap * 0.9, armL=150 if sd > 0 else 40, armR=40 if sd > 0 else 150, elbL=20, elbR=20,
                        lean=8 * sd, jump=20, squash=0.97)
                A[n].at(t + gap * 0.5, gap * 0.4, jump=0, squash=1.0)
            t += gap
            k += 1
        A[n].at(t1, 0.15, lean=0, tilt=0, jump=0)

    def eyes(t0, t1, n, x):
        y = G - 410 * H[n] - 20
        f.effect(t0, "glow", t1 - t0, x=x, y=y, s=0.22, color=0xFF4FD8)

    # ===================================================================== 1. hook: everyone marches up (L0)
    m = w(0, "menos") - 0.1
    morro.at(0, 0, x=900)
    for k, n in enumerate(("e1", "filha", "lucas", "prefeito", "e5")):
        x0 = -100 - k * 190
        put(n, 0.0, x0, expr="joy")
        A[n].walk(0.0, m, x0 + 1100)
    steps(0.0, m, 0.2, 0.4)
    sh(0.0, m, "bairro_noite", (540, G - 600, 0.75), (600, G - 620, 0.78), cast=PEOPLE, props=["morro"])
    sfx((0.1, "whoosh", 0.5))
    clear(m)
    morro.at(m, 0, x=-3000)
    put("beto", m, 540, expr="sad")
    A["beto"].at(m + 0.4, 0.3, expr="cry")
    sh(m, B1[0], "bairro_noite", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto"])
    ui(pow_(m + 0.05, B1[0], "MENOS O BETO!"))
    sfx((m + 0.1, "deflate", 0.4))
    RULES.append(rule(0.05, B1[0], "TODA SEXTA, A CIDADE INTEIRA VAI PARA A FESTA"))

    # ===================================================================== 2. the mansion on the hill (L1)
    t = B0[1]
    m = w(1, "e") - 0.1
    clear(t)
    morro.at(t, 0, x=540, s=1.0)
    sh(t, m, "cidade_noite", (540, G - 900, 0.6), (540, G - 950, 0.66), props=["morro"])
    ui(tag(t + 0.1, m, "A MANSÃO NO MORRO"))
    sfx((t + 0.1, "ui_maximize", 0.4))
    morro.at(m, 0, x=-3000)
    gate.at(m, 0, x=540)
    f.effect(m + 0.2, "quest", B1[1] - m, x=540, y=G - 500, s=1.6)
    sh(m, B1[1], "cidade_noite", (540, G - 620, 0.75), (540, G - 640, 0.8), props=["gate"])
    ui(tag(m + 0.1, B1[1], "DONO: ???"))
    sfx((m + 0.2, "ui_question", 0.5))

    # ===================================================================== 3. the list, and who keeps it (L2)
    t = B0[2]
    m = w(2, "e") - 0.1
    gate.at(t, 0, x=-3000)
    big.at(t, 0, x=560, s=0.9)
    big.at(t + 0.1, m - t, s=0.95)
    sh(t, m, "cidade_noite", (540, G - 560, 1.0), (540, G - 560, 1.03), props=["big"])
    sfx((t + 0.1, "ui_pop", 0.5))
    big.at(m, 0, x=-3000)
    gate.at(m, 0, x=540, s=0.9)
    put("alfredo", m, 540, expr="smug", hold=FE.lista, **HOLD)
    f.effect(w(2, "alfredo"), "sparkle", 0.8, x=540, y=G - 800, s=0.9)
    sh(m, B1[2], "cidade_noite", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"],
       props=["gate"])
    ui(tag(w(2, "alfredo"), B1[2], "O DONO DA LISTA"))
    RULES.append(rule(t, m, "SÓ ENTRA QUEM ESTÁ NA LISTA"))

    # ===================================================================== 4. every week, the gate (L3)
    t = B0[3]
    m = w(3, "e") - 0.1
    clear(t)
    put("alfredo", t, 760, expr="smug", flip=-1, hold=FE.lista, **HOLD)
    put("beto", t, -150, expr="happy", hold=BZ.presente, **HOLD)
    A["beto"].walk(t + 0.1, t + 1.6, 300)
    steps(t + 0.1, t + 1.6, 0.35, 0.3)
    sh(t, m, "cidade_noite", two(520, z=0.9), cast=PEOPLE, props=["gate"])
    ui(tag(t + 0.1, m, "SEMANA 1"))
    put("beto", m, 300, expr="happy", hold=PO.hold_mochila, **HOLD)
    put("alfredo", m, 760, expr="smug", flip=-1, hold=FE.lista, **HOLD)
    sh(m, B1[3], "cidade_noite", two(520, z=0.9), cast=PEOPLE, props=["gate"])
    ui(tag(m + 0.05, B1[3], "SEMANA 37"))
    sfx((m + 0.05, "ui_toggle", 0.5))

    # ===================================================================== 5. "your name is not on the list!" (L4)
    t = B0[4]
    clear(t)
    put("alfredo", t, 540, expr="smug", hold=FE.lista, **HOLD)
    A["alfredo"].talk(t + 0.05, B1[4] - 0.2)
    sh(t, B1[4], "cidade_noite", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"],
       props=["gate"])
    bub("bnao", t + 0.05, B1[4], 540, 470)
    sfx((t + 0.05, "ui_error", 0.6))

    # ===================================================================== 6. home alone, music far away (L5)
    t = B0[5]
    m = w(5, "ouvindo") - 0.1
    clear(t)
    gate.at(t, 0, x=-3000)
    put("beto", t, 900, expr="cry", flip=-1)
    A["beto"].walk(t + 0.05, m, 300)
    steps(t + 0.05, m, 0.45, 0.25)
    sh(t, m, "bairro_noite", two(600, z=0.95), cast=PEOPLE)
    put("beto", m, 540, expr="sad", looky=-0.3, **PLEAD)
    sh(m, B1[5], "quarto_noite", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    ui(tag(m + 0.1, B1[5], "TUM... TUM... TUM..."))
    sfx((m + 0.1, "wood_knock", 0.2), (m + 0.6, "wood_knock", 0.2), (m + 1.1, "wood_knock", 0.2))

    # ===================================================================== 7. they go in, nobody comes out (L6)
    t = B0[6]
    m = w(6, "quem") - 0.1
    clear(t)
    put("beto", t, 540, expr="worried", lookx=0.4)
    f.effect(t + 0.2, "quest", m - t, x=620, y=G - 880, s=1.0)
    sh(t, m, "quarto_noite", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    clear(m)
    gate.at(m, 0, x=540, s=0.9)
    for k, n in enumerate(("e2", "e3", "professora")):
        x0 = -100 - k * 200
        put(n, m, x0, expr="joy")
        A[n].walk(m, B1[6] - 0.6, 540 + k * 20)
        A[n].at(B1[6] - 0.6 + k * 0.15, 0.3, s=0.6, y=G - 120)
        A[n].at(B1[6] - 0.3 + k * 0.1, 0, x=-3000)
    steps(m, B1[6] - 0.6, 0.25, 0.3)
    sh(m, B1[6], "cidade_noite", two(520, z=0.85), cast=PEOPLE, props=["gate"])
    sfx((B1[6] - 0.5, "door_close", 0.6))
    RULES.append(rule(m, B1[6], "QUEM ENTRA NA FESTA NUNCA MAIS SAI"))

    # ===================================================================== 8. empty school, work, home (L7)
    t = B0[7]
    m1 = w(7, "trabalho") - 0.3
    m2 = w(7, "nem") - 0.1
    clear(t)
    gate.at(t, 0, x=-3000)
    put("professora", t, -3000)
    sh(t, m1, "classroom", (540, G - 560, 0.85), (540, G - 560, 0.9))
    ui(tag(t + 0.05, m1, "ESCOLA: VAZIA"))
    sfx((t + 0.05, "wood_knock", 0.3))
    sh(m1, m2, "supermercado", (540, G - 560, 0.85), (540, G - 560, 0.9))
    ui(tag(m1 + 0.05, m2, "TRABALHO: VAZIO"))
    sh(m2, B1[7], "sala_casa", (540, G - 560, 0.85), (540, G - 560, 0.9))
    ui(tag(m2 + 0.05, B1[7], "CASA: VAZIA"))

    # ===================================================================== 9. the town empties, only Beto (L8)
    t = B0[8]
    m = w(8, "até") - 0.1
    sh(t, m, "empty_street", (540, G - 560, 0.8), (540, G - 580, 0.85))
    f.effect(t + 0.1, "dust", m - t, x=300, y=G - 60, s=1.4)
    sfx((t + 0.1, "whoosh", 0.4))
    put("beto", m, 540, expr="worried")
    sh(m, B1[8], "empty_street", two(540, z=0.8), push(two(540, z=0.8), 0.9), cast=["beto"])
    ui(NA.suspense(m, B1[8], 120), tag(m + 0.05, B1[8], "SÓ RESTOU O BETO"))

    # ===================================================================== 10. up the hill, to the window (L9)
    t = B0[9]
    m = w(9, "olhou") - 0.1
    clear(t)
    morro.at(t, 0, x=900, s=1.0)
    put("beto", t, -100, expr="angry", lean=14, squash=0.92)
    A["beto"].walk(t + 0.05, m, 560)
    steps(t + 0.05, m, 0.3, 0.25)
    sh(t, m, "cidade_noite", (420, G - 600, 0.8), (460, G - 620, 0.85), cast=PEOPLE, props=["morro"])
    ui(tag(t + 0.1, m, "ESCONDIDO..."))
    morro.at(m, 0, x=-3000)
    win.at(m, 0, x=540, y=G + 200)
    put("beto", m, 540, y=G + 380, expr="shock", looky=-0.4)
    sh(m, B1[9], "cidade_noite", (540, G - 520, 0.9), (540, G - 520, 0.96), cast=["beto"], props=["win"])
    sfx((m + 0.1, "ui_question", 0.4))

    # ===================================================================== 11. hypnotized dancers (L10)
    t = B0[10]
    m = w(10, "com") - 0.1
    clear(t)
    win.at(t, 0, x=-3000)
    pista.at(t, 0, x=540, on=1.0)
    D = (("e1", 130), ("lucas", 340), ("prefeito", 560), ("professora", 770), ("filha", 970))
    for n, x in D:
        put(n, t, x, expr="neutral")
        dance(n, t, B1[10], robot=True, gap=0.35)
    sh(t, m, "room_night", two(550, z=0.86), cast=PEOPLE, props=["pista"])
    sfx((t + 0.1, "ui_glitch", 0.4))
    put("lucas", m, 540, expr="neutral")
    dance("lucas", m, B1[10], robot=True, gap=0.35)
    eyes(m + 0.1, B1[10], "lucas", 540)
    f.effect(m + 0.1, "mind", B1[10] - m, x=540, y=G - 650, s=1.0, color=0xFF4FD8)
    sh(m, B1[10], "room_night", cl(540, "lucas", 1.7), cl(540, "lucas", 1.9), cast=["lucas"], props=["pista"])
    ui(tag(m + 0.1, B1[10], "HIPNOTIZADOS"))

    # ===================================================================== 12. the giant disco ball (L11)
    t = B0[11]
    m = w(11, "controlava") - 0.1
    clear(t)
    globo.at(t, 0, x=540, y=G - 2200, s=1.3, px=1200, py=G - 60)
    globo.at(t + 0.1, 1.2, "out", y=G - 1150)
    sh(t, m, "room_night", (540, G - 900, 0.8), (540, G - 920, 0.85), props=["pista", "globo"])
    ui(tag(w(11, "globo"), m, "O GLOBO GIGANTE"))
    sfx((t + 0.1, "grow", 0.6), (t + 1.2, "metal", 0.4))
    globo.at(m, 0, s=0.9, y=G - 1250, px=1300)
    for n, x in D:
        put(n, m, x, expr="neutral")
        dance(n, m, B1[11], robot=True, gap=0.35)
        eyes(m, B1[11], n, x)
    sh(m, B1[11], "room_night", (550, G - 700, 0.7), (550, G - 720, 0.74), cast=PEOPLE, props=["pista", "globo"])
    RULES.append(rule(m, B1[11], "O GLOBO CONTROLA QUEM DANÇA"))

    # ===================================================================== 13. Beto runs in, pulls the plug (L12)
    t = B0[12]
    m1 = w(12, "desviou") - 0.1
    m2 = w(12, "arrancou") - 0.1
    clear(t)
    for n, x in D:
        put(n, t, x, expr="neutral")
        dance(n, t, m2, robot=True, gap=0.35)
    put("beto", t, -200, expr="angry", lean=14)
    A["beto"].walk(t + 0.05, m1, 250, kind="run")
    steps(t + 0.05, m1, 0.12, 0.5)
    sh(t, m1, "room_night", (550, G - 700, 0.7), cast=PEOPLE, props=["pista", "globo"])
    put("beto", m1, 250, expr="angry", lean=14)
    A["beto"].at(m1 + 0.1, 0.3, "out", x=500, jump=160)
    A["beto"].at(m1 + 0.4, 0.3, x=800, jump=0)
    A["beto"].at(m1 + 0.7, 0.2, x=1000)
    sh(m1, m2, "room_night", (600, G - 700, 0.7), cast=PEOPLE, props=["pista", "globo"])
    sfx((m1 + 0.1, "whoosh", 0.6))
    clear(m2)
    globo.at(m2, 0, px=840, py=G - 300)
    put("beto", m2, 600, expr="angry", lean=-20, **dict(POINT, armL=95, elbL=0))
    A["beto"].at(w(12, "tomada") - 0.1, 0.2, lean=-35, x=560)
    globo.at(w(12, "tomada") - 0.05, 0.1, pulled=1.0)
    sh(m2, B1[12], "room_night", (640, G - 360, 1.6), (640, G - 360, 1.7), cast=["beto"], props=["pista", "globo"])
    ui(pow_(w(12, "tomada"), B1[12], "PLOC!"))
    sfx((w(12, "tomada"), "ui_toggle", 0.8), (w(12, "tomada"), "ui_scratch", 0.8))

    # ===================================================================== 14. the music stops: they wake (L13)
    t = B0[13]
    clear(t)
    pista.at(t, 0, on=0.0)
    globo.at(t, 0, on=0.0, s=0.9, y=G - 1250, px=1300, py=G - 60, pulled=1.0)
    for n, x in D:
        put(n, t, x, expr="dizzy")
        A[n].at(t + 0.7, 0.2, expr="shock", **PLEAD)
    sh(t, B1[13], "room_night", (550, G - 700, 0.7), cast=PEOPLE, props=["pista", "globo"])
    bub("bonde", t + 0.5, B1[13], 330, 640)
    ui(pow_(w(13, "acordou"), B1[13], "ACORDARAM!"))
    sfx((t + 0.1, "deflate", 0.6))

    # ===================================================================== 15. the owner was Alfredo (L14)
    t = B0[14]
    m1 = w(14, "dono") - 0.3
    m2 = w(14, "usava") - 0.4
    m3 = w(14, "ser") - 0.1
    clear(t)
    for n, x in D:
        put(n, t, x, expr="shock", lookx=0.6)
    sh(t, m1, "room_night", (550, G - 700, 0.7), cast=PEOPLE, props=["pista", "globo"])
    f.effect(t + 0.2, "quest", m1 - t, x=560, y=G - 900, s=1.0)
    clear(m1)
    put("alfredo", m1, 540, expr="shock", hold=BZ.celular, **HOLD)
    A["alfredo"].at(m1 + 0.1, 0.2, shake=0.6)
    sh(m1, m2, "room_night", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"], props=["pista"])
    ui(tag(m1 + 0.1, m2, "O DONO: ALFREDO"))
    sfx((m1 + 0.1, "ui_glitch", 0.6))
    put("alfredo", m2, 830, expr="worried", flip=-1, **PLEAD)
    for n, x in (("e1", 120), ("lucas", 300), ("prefeito", 480)):
        put(n, m2, x, expr="angry", **POINT)
    A["alfredo"].talk(m2 + 0.3, m3 - 0.2)
    sh(m2, m3, "room_night", (500, G - 640, 0.85), cast=PEOPLE, props=["pista", "globo"])
    bub("bfui", m2 + 0.2, m3, 800, 560, side=-1, s=1.3)
    clear(m3)
    put("alfredo", m3, 540, expr="proud", **ARMS_UP)
    for n, x, fl in (("e1", 160, 1), ("filha", 330, 1), ("e5", 760, -1), ("e7", 930, -1)):
        put(n, m3, x, expr="love", flip=fl, **ARMS_UP)
        eyes(m3, B1[14], n, x)
    f.effect(m3 + 0.1, "hearts", B1[14] - m3, x=540, y=G - 700, s=1.0)
    sh(m3, B1[14], "room_night", two(540, z=0.88), cast=PEOPLE, props=["pista"])
    ui(tag(m3 + 0.1, B1[14], "O MAIS POPULAR... NA MARRA"))
    pista.at(m3, 0, on=1.0)

    # ===================================================================== 16. Beto's party (L15)
    t = B0[15]
    clear(t)
    pista.at(t, 0, x=-3000)
    globo.at(t, 0, x=-3000)
    put("beto", t, 540, expr="joy", **ARMS_UP)
    for k, (n, x) in enumerate((("e1", 120), ("lucas", 320), ("filha", 760), ("prefeito", 960))):
        put(n, t, x, expr="joy")
        dance(n, t, B1[15], gap=0.3)
    dance("beto", t, B1[15], gap=0.3)
    f.effect(t + 0.1, "confetti", B1[15] - t, x=540, y=0, s=1.0)
    sh(t, B1[15], "party", two(540, z=0.86), cast=PEOPLE)
    ui(tag(t + 0.1, B1[15], "A FESTA DO BETO"))
    sfx((t + 0.1, "balloon_pop", 0.5), (t + 0.4, "laugh_crowd", 0.3))

    # ===================================================================== 17. the one not on the list (L16)
    t = B0[16]
    clear(t)
    gate.at(t, 0, x=540, s=0.9)
    put("beto", t, 330, expr="smug", hold=FE.lista, **HOLD)
    put("alfredo", t, 780, expr="worried", flip=-1, **PLEAD)
    sh(t, B1[16], "bairro", two(540, z=0.9), cast=PEOPLE, props=["gate"])
    sfx((t + 0.1, "ui_pop", 0.4))

    # ===================================================================== end: not on the list
    m1 = BLACK + 2.6
    big.at(BLACK, 0, x=-3000)
    A["beto"].talk(BLACK + 0.05, m1 - 0.3)
    sh(BLACK, m1, "bairro", cl(330, "beto", 1.4), cl(330, "beto", 1.5), cast=PEOPLE, props=["gate"])
    bub("bnao2", BLACK + 0.05, m1, 540, 470)
    put("alfredo", m1, 540, expr="cry")
    A["alfredo"].at(m1 + 0.1, 0.3, armL=150, armR=150, elbL=10, elbR=10)
    gone("beto", m1)
    sh(m1, END, "bairro", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.7), cast=["alfredo"], props=["gate"], e="out")
    bub("bnaaao", m1 + 0.1, END, 540, 640)
    f.shake(m1 + 0.1, 0.5, 8)
    sfx((m1 + 0.1, "deflate", 0.6), (m1 + 0.4, "laugh_crowd", 0.3))
    RULES.append(rule(t, END, "ALFREDO NÃO ESTÁ NA LISTA"))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[3], "soft"), (B0[6], "dark"), (B0[12], "epic"), (B0[15], "light")]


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
