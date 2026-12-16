"""'Beto saiu de casa e encontrou outro Beto no sofá!': in a town where leaving home makes an identical copy appear
inside, Beto goes out for a snack and comes back to a clone on the sofa. Mom ends up preferring the polite clone,
kicks both out, and when Beto sneaks back in there is another Beto in his bed... and more all over the house.
The clones share Beto's look on purpose (TWINS). Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice sofa && python -m toon2d.beto_voice sofa      word timings
python -m toon2d.sofa --check                                          check_*.jpg
python -m toon2d.sofa                                                  out.mp4
"""
import json
import os
import subprocess
import sys
import time

import skia

from . import scenes as S
from . import scenes3  # noqa: F401
from . import maejoao as MJ
from . import monstro  # noqa: F401
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401  (registers quest fx)
from . import telao as TL
from . import amor_art as AA
from . import sonho_art as SN
from . import nome_art as NA
from . import sofa_art as SF
from .engine import Film, render
from .gfx import fill
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, THINK, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "sofa")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 4.0                                            # room for the final reveal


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
LOOKS = dict(ES.LOOKS)
CROWD = ["homem", "e5", "e7", "e3", "e1", "professora"]
HOLD = dict(armR=40, elbR=95)                                          # something held up in front


TWINS = {"clone": "beto", "clone2": "beto", "clone3": "beto", "clone4": "beto", "clone5": "beto", "clone6": "beto",
         "homemb": "homem"}                                                   # same look, on purpose
SIT = dict(armL=30, elbL=60, armR=30, elbR=60)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "mae_beto", "homem", "e5"] + list(TWINS)
    A = {n: f.actor(n, LOOKS[TWINS.get(n, n)], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[TWINS.get(n, n)].height for n in PEOPLE}
    bet, clo, mae = A["beto"], A["clone"], A["mae_beto"]

    def put(n, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        A[n].at(t, 0, **dict(REST, x=x, y=y, **kw))

    def sit(n, t, x, **kw):
        put(n, t, x, y=G - 70, squash=0.86, **dict(SIT, **kw))

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease"):
        if t1 - t0 > 3.0:
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e)
            c2 = push(c1 or c0, 1.2)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e)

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

    def poof(t, x, y=G - 300, s=1.2):
        f.effect(t, "puf", 0.6, x=x, y=y, s=s)
        f.effect(t, "sparkle", 0.8, x=x, y=y - 100, s=0.9)
        sfx((t, "puf", 0.6))

    sofa = f.prop("sofa", MJ.sofa, x=-3000, y=G, s=0.9, z=-300)
    tv = f.prop("tv", SF.tv, x=-3000, y=G + 40, s=0.8, ph=0.0, z=-200)
    tv.at(0, END, "lin", ph=END)
    cama = f.prop("cama", TL.bed_beto, x=-3000, y=G + 40, s=0.8, ph=0.0, talk=1.0, teddy=1.0, bub=0.0, z=0)
    cama.at(0, END, "lin", ph=END)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bsai", "SAI DA MINHA CASA!"), ("bminha", "A CASA TAMBÉM É MINHA!"), ("bmae", "MÃÃÃE!"),
                          ("bbom", "BOM DIA, MÃEZINHA!"), ("bverd", "EU SOU O VERDADEIRO!"),
                          ("beu1", "EU SOU O BETO!"), ("beu2", "NÃO, EU SOU!"), ("bvolto", "EU VOLTO!"),
                          ("bnao", "NÃO, EU VOLTO!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.55):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)
        return key

    RULES = []

    # ===================================================================== 1. the town of copies (L0)
    t = 0.0                                                                  # hook: a neighbour leaves home...
    put("homem", t, 520, expr="happy", lookx=0.5)
    A["homem"].walk(0.05, w(0, "toda") - 0.1, 1000)
    put("e5", t, 120, y=G + 40, expr="joy")
    A["e5"].walk(0.05, w(0, "toda") - 0.1, 420)
    f.effect(0.05, "dust", 1.0, x=520, y=G - 20, s=0.8)
    sh(t, w(0, "toda") - 0.05, "house_simple", (540, G - 450, 1.0), (600, G - 450, 1.06), cast=["homem", "e5"], e="out")
    steps(0.05, w(0, "toda") - 0.1, 0.22, 0.35)
    sfx((0.05, "door_open", 0.6), (0.3, "whoosh", 0.4))
    t = w(0, "toda") - 0.05                                                  # ...and his copy pops up inside
    poof(w(0, "cópia"), 540)
    put("homemb", w(0, "cópia"), 540, expr="happy")
    sh(t, w(0, "aparecia") - 0.05, "sala_casa", two(540), push(two(540), 1.06), cast=["homemb"])
    sfx((t + 0.1, "door_close", 0.4))
    t = w(0, "aparecia") - 0.05                                              # copies everywhere, living normally
    sofa.at(t, 0, x=300)
    sit("homemb", t, 300, expr="happy", hold=SF.controle, **dict(SIT, armR=60, elbR=80))
    put("homem", t, 760, expr="shock", flip=-1, lookx=-0.6)
    A["homem"].at(w(0, "imediatamente") + 0.3, 0.3, expr="smile", **dict(POINT, armR=120))
    sh(t, B1[0], "sala_casa", (540, G - 420, 1.05), (540, G - 420, 1.1), cast=["homemb", "homem"], props=["sofa"])
    gone(sofa, B1[0])
    RULES.append(rule(0.05, B1[0], "TODA VEZ QUE ALGUÉM SAI DE CASA, UMA CÓPIA IDÊNTICA APARECE DENTRO DA RESIDÊNCIA"))

    # ===================================================================== 2-3. Beto goes out; the copy appears (L1)
    t = B0[1]
    m = w(1, "para") - 0.05
    put("beto", t, 480, expr="happy", lookx=0.5)
    bet.walk(t + 0.1, m, 980)
    sh(t, m, "house_simple", (540, G - 450, 1.0), (620, G - 450, 1.05), cast=["beto"])
    steps(t + 0.1, m, 0.22, 0.35)
    sfx((t + 0.05, "door_open", 0.5), (m - 0.2, "door_close", 0.5))
    ui(tag(t + 0.1, m, "COMPRAR UM LANCHE"))
    sofa.at(m, 0, x=420)
    tv.at(m, 0, x=900)
    poof(m + 0.2, 420)
    sit("clone", m + 0.2, 420, expr="happy", lookx=0.7, hold=SF.controle, **dict(SIT, armR=60, elbR=80))
    sh(m, B1[1], "sala_casa", (620, G - 420, 1.05), (620, G - 420, 1.1), cast=["clone"], props=["sofa", "tv"])

    # ===================================================================== 4. back home: another Beto (L2)
    t = B0[2]
    m1, m2 = w(2, "encontrou") - 0.05, w(2, "sentado") - 0.05
    put("beto", t, 150, expr="joy", hold=SF.sacola, armR=20, elbR=20)
    bet.walk(t, m1, 560)
    sh(t, m1, "house_simple", (540, G - 450, 1.0), (540, G - 450, 1.06), cast=["beto"])
    sfx((t + 0.1, "door_open", 0.5))
    sh(m1, m2, "sala_casa", (560, G - 520, 1.6), (560, G - 520, 1.7), cast=["clone"], props=["sofa", "tv"])
    sfx((m1 + 0.1, "laugh_crowd", 0.0))
    put("beto", m2, 820, expr="shock", flip=-1, lookx=-0.6, hold=SF.sacola, armR=20, elbR=20)
    bet.at(m2 + 0.1, 0.25, "back", jump=60)
    bet.at(m2 + 0.4, 0.2, jump=0)
    sit("clone", m2, 330, expr="happy", lookx=0.7, hold=SF.controle, **dict(SIT, armR=60, elbR=80))
    sofa.at(m2, 0, x=330)
    tv.at(m2, 0, x=-3000)
    sh(m2, B1[2], "sala_casa", (560, G - 430, 1.05), (560, G - 430, 1.12), cast=["clone", "beto"], props=["sofa"])
    ui(pow_(w(2, "sofá"), B1[2], "OUTRO BETO?!"))
    sfx((m2 + 0.1, "boing", 0.5))
    RULES.append(rule(B0[2] + 0.05, B1[2], "OS CLONES POSSUEM A MESMA APARÊNCIA E VOZ DOS ORIGINAIS"))

    # ===================================================================== 5. the invaded house (L3)
    t = B0[3]
    m1, m2, m3 = w(3, "mas") - 0.05, w(3, "comendo") - 0.05, w(3, "usando") - 0.05
    put("beto", t, 540, expr="joy", **dict(POINT, armR=120))
    for k in range(3):
        bet.at(t + 0.2 + k * 0.35, 0.15, jump=20)
        bet.at(t + 0.37 + k * 0.35, 0.15, jump=0)
    sh(t, m1, "sala_casa", cl(540, z=2.0), push(cl(540, z=2.0), 1.06), cast=["beto"])
    sfx((t + 0.1, "laugh_crowd", 0.3))
    put("clone", m1, 540, expr="happy", hold=SF.sanduiche, **HOLD)
    put("beto", m1, 150, expr="neutral", lookx=0.6)
    sh(m1, m2, "kitchen", two(420), push(two(420), 1.06), cast=["clone", "beto"])
    put("clone", m2, 540, expr="joy", hold=SF.sanduiche, armR=60, elbR=130)
    clo.talk(m2 + 0.1, m3 - 0.1)
    f.effect(m2 + 0.2, "stars", m3 - m2, x=540, y=G - 700, s=0.6)
    sh(m2, m3, "kitchen", cl(540, "clone", 2.1), push(cl(540, "clone", 2.1), 1.06), cast=["clone"])
    sfx((m2 + 0.2, "ui_pop", 0.3), (m2 + 0.6, "ui_pop", 0.3))
    put("clone", m3, 380, expr="smug", hold=NA.camiseta, armR=95, elbR=60)
    put("beto", m3, 760, expr="shock", flip=-1, lookx=-0.6)
    sh(m3, B1[3], "room", two(560), push(two(560), 1.06), cast=["clone", "beto"])
    ui(tag(m3 + 0.05, B1[3], "SUAS ROUPAS"))
    sfx((m3 + 0.05, "cloth", 0.5))
    RULES.append(rule(B0[3] + 0.05, m3, "OS CLONES CONSEGUEM CONVERSAR, COMER, ANDAR E AGIR NORMALMENTE"))

    # ===================================================================== 6. the first argument (L4, L5)
    t = B0[4]
    put("beto", t, 330, expr="angry", lookx=0.6, **POINT)
    put("clone", t, 760, expr="neutral", flip=-1, lookx=-0.6)
    bet.talk(w(4, "mandou"), B1[4] - 0.1)
    sh(t, B1[4], "sala_casa", two(540), push(two(540), 1.06), cast=["beto", "clone"],
       props=[bub("bsai", w(4, "mandou"), B1[4], 330, G - 800)])
    sfx((w(4, "mandou"), "ui_error", 0.4))
    t = B0[5]
    put("clone", t, 540, expr="smug", armL=40, elbL=-110, armR=40, elbR=-110)
    clo.talk(w(5, "respondeu"), B1[5] - 0.1)
    sh(t, B1[5], "sala_casa", cl(540, "clone", 2.0), push(cl(540, "clone", 2.0), 1.06), cast=["clone"],
       props=[bub("bminha", w(5, "respondeu"), B1[5], 540, G - 830, s=0.5)])
    RULES.append(rule(B0[5] + 0.05, B1[5], "OS CLONES ACREDITAM QUE TAMBÉM POSSUEM DIREITO ÀQUELA CASA"))

    # ===================================================================== 7. mom is called (L6, L7)
    t = B0[6]
    put("beto", t, 540, expr="effort", armL=120, elbL=140, armR=120, elbR=140)
    bet.talk(w(6, "chamou"), B1[6] - 0.1)
    f.effect(w(6, "chamou"), "wave", 1.0, x=540, y=G - 520, s=1.2)
    sh(t, B1[6], "sala_casa", cl(540, z=2.0), push(cl(540, z=2.0), 1.08), cast=["beto"],
       props=[bub("bmae", w(6, "chamou"), B1[6], 540, G - 860, s=0.7)])
    t = B0[7]
    m = w(7, "perceber") - 0.05
    put("mae_beto", t, 540, expr="shock", lookx=-0.6)
    mae.at(t + 0.6, 0.3, lookx=0.6)
    mae.at(t + 1.2, 0.3, lookx=-0.6)
    mae.at(t + 1.8, 0.3, lookx=0.6, expr="dizzy")
    f.effect(t + 0.3, "quest", m - t, x=540, y=G - 560 * H["mae_beto"], s=0.9)
    sh(t, m, "sala_casa", cl(540, "mae_beto", 1.9), push(cl(540, "mae_beto", 1.9), 1.06), cast=["mae_beto"])
    sfx((t + 0.3, "ui_question", 0.5))
    put("beto", m, 260, expr="happy", **dict(POINT, armR=60))
    put("clone", m, 820, expr="happy", flip=-1, **dict(POINT, armR=60))
    put("mae_beto", m, 540, expr="dizzy", **SHRUG)
    sh(m, B1[7], "sala_casa", (540, G - 430, 1.05), (540, G - 430, 1.1), cast=["beto", "clone", "mae_beto"])
    ui(tag(w(7, "dois"), B1[7], "DOIS FILHOS IGUAIS"))

    # ===================================================================== 8. the polite clone (L8)
    t = B0[8]
    m1, m2 = w(8, "conversar") - 0.05, w(8, "até") - 0.05
    put("clone", t, 330, expr="happy", lookx=0.6)
    put("mae_beto", t, 760, expr="smile", flip=-1, lookx=-0.6)
    clo.talk(t + 0.2, m1 + 1.2)
    sh(t, m1, "sala_casa", two(540), push(two(540), 1.06), cast=["clone", "mae_beto"],
       props=[bub("bbom", t + 0.2, m1, 330, G - 800)])
    put("clone", m1, 380, expr="happy", lookx=0.6, hold=AA.bandeja, **HOLD)
    put("mae_beto", m1, 760, expr="joy", flip=-1, lookx=-0.6)
    sh(m1, m2, "kitchen", two(560), push(two(560), 1.06), cast=["clone", "mae_beto"])
    sfx((m1 + 0.1, "ding", 0.4))
    put("clone", m2, 540, expr="happy", hold=AA.vassoura, armR=30, elbR=40)
    clo.at(m2, B1[8] - m2, "lin", lean=8)
    f.effect(m2 + 0.2, "dust", B1[8] - m2 - 0.2, x=560, y=G - 30, s=0.8)
    f.effect(m2 + 0.3, "sparkle", 1.0, x=540, y=G - 600, s=1.0)
    sh(m2, B1[8], "sala_casa", two(540), push(two(540), 1.06), cast=["clone"])
    ui(tag(m2 + 0.05, B1[8], "TAREFAS DOMÉSTICAS"))
    sfx((m2 + 0.2, "cloth", 0.3))

    # ===================================================================== 9. the favourite (L9, L10)
    t = B0[9]
    put("beto", t, 330, expr="worried", lookx=0.6, **PLEAD)
    put("mae_beto", t, 760, expr="neutral", flip=-1, lookx=0.6)
    bet.talk(w(9, "explicar"), B1[9] - 0.1)
    sh(t, B1[9], "sala_casa", two(540), push(two(540), 1.06), cast=["beto", "mae_beto"],
       props=[bub("bverd", w(9, "explicar"), B1[9], 330, G - 800, s=0.5)])
    t = B0[10]
    m = w(10, "porque") - 0.05
    put("mae_beto", t, 460, expr="joy", lean=8, armL=75, elbL=70, armR=75, elbR=70)
    put("clone", t, 640, expr="joy", flip=-1)
    f.effect(t + 0.2, "hearts", m - t, x=550, y=G - 700, s=1.1)
    sh(t, m, "sala_casa", two(550, z=1.25), push(two(550, z=1.25), 1.06), cast=["mae_beto", "clone"])
    sfx((t + 0.2, "sparkle", 0.4))
    put("beto", m, 540, expr="angry", **FISTS)
    bet.at(m + 0.2, 0.15, jump=40)
    bet.at(m + 0.4, 0.15, jump=0)
    sh(m, B1[10], "sala_casa", cl(540, z=2.1), push(cl(540, z=2.1), 1.08), cast=["beto"])
    ui(pow_(m + 0.1, B1[10], "INJUSTIÇA!"))
    sfx((m + 0.1, "boom", 0.4))
    RULES.append(rule(B0[10] + 0.05, B1[10],
                      "OS FAMILIARES CONSEGUEM CONVIVER COM OS DOIS, MAS PODEM ACABAR PREFERINDO O CLONE"))

    # ===================================================================== 10. the fight (L11, L12)
    t = B0[11]
    put("beto", t, 380, expr="effort", lean=25, armL=90, elbL=10, armR=90, elbR=10)
    put("clone", t, 560, expr="effort", flip=-1, lean=-10)
    bet.at(t, B1[11] - t, "lin", x=560)
    clo.at(t, B1[11] - t, "lin", x=740)
    sh(t, B1[11], "sala_casa", two(560), push(two(600), 1.06), cast=["beto", "clone"])
    sfx((t + 0.2, "cloth", 0.5), (t + 1.2, "thud", 0.4))
    t = B0[12]
    T = [t, w(12, "discutir") - 0.05, w(12, "quem") - 0.05, B1[12]]
    for k in range(3):
        a, b = ("beto", "clone") if k % 2 == 0 else ("clone", "beto")
        put("beto", T[k], 380, expr="angry", lookx=0.6, **FISTS)
        put("clone", T[k], 700, expr="angry", flip=-1, lookx=-0.6, **FISTS)
        A[a].talk(T[k] + 0.05, T[k + 1] - 0.05)
        A[a].at(T[k] + 0.1, 0.15, jump=30)
        A[a].at(T[k] + 0.3, 0.15, jump=0)
        sh(T[k], T[k + 1], "sala_casa", two(540, z=1.25 + 0.1 * k), push(two(540, z=1.25 + 0.1 * k), 1.08),
           cast=["beto", "clone"], props=[bub(("beu1", "beu2", "beu1")[k] if k < 2 else "beu2", T[k] + 0.05,
                                              T[k + 1], 380 if a == "beto" else 700, G - 820,
                                              side=1 if a == "beto" else -1, s=0.5)] if k < 2 else [])
        f.shake(T[k] + 0.1, 0.25, 8)
    sfx((T[1], "ui_error", 0.4), (T[2], "ui_error", 0.4))

    # ===================================================================== 11. mom loses her patience (L13)
    t = B0[13]
    m = w(13, "mandou") - 0.05
    put("mae_beto", t, 540, expr="angry", **FISTS)
    mae.at(w(13, "paciência"), 0.2, jump=40)
    mae.at(w(13, "paciência") + 0.2, 0.2, jump=0)
    sh(t, m, "sala_casa", cl(540, "mae_beto", 1.9), push(cl(540, "mae_beto", 1.9), 1.08), cast=["mae_beto"])
    ui(pow_(w(13, "paciência"), m, "CHEGA!"))
    sfx((w(13, "paciência"), "boom", 0.5))
    for n, x in [("beto", 420), ("clone", 660)]:
        put(n, m, x, y=G - 200, expr="shock", lean=15, **ARMS_UP)
        A[n].at(m, B1[13] - m, "out", y=G, x=x + 220)
    sh(m, B1[13], "house_simple", (540, G - 450, 1.0), (600, G - 450, 1.06), cast=["beto", "clone"])
    ui(pow_(m + 0.1, B1[13], "FORA OS DOIS!"))
    sfx((m, "door_open", 0.5), (m + 0.1, "whoosh", 0.6), (B1[13] - 0.3, "bodyfall", 0.5), (B1[13] - 0.2, "door_close", 0.7))

    # ===================================================================== 12. no home (L14)
    t = B0[14]
    m = w(14, "sem") - 0.05
    for n, x in [("beto", 380), ("clone", 700)]:
        put(n, t, x, y=G + 40, expr="sad", looky=0.5, squash=0.85, flip=1 if x < 540 else -1)
    f.effect(t, "rain", m - t + 0.2, x=540, y=G - 800, s=1.2)
    sh(t, m, "street", two(540), push(two(540), 1.06), cast=["beto", "clone"])
    sfx((t + 0.1, "sad", 0.5))
    put("beto", m, 380, expr="angry", lookx=0.6, **POINT)
    put("clone", m, 700, expr="angry", flip=-1, lookx=-0.6, **POINT)
    m2 = (m + B1[14]) / 2
    bet.talk(m + 0.05, m2)
    clo.talk(m2 + 0.05, B1[14] - 0.1)
    sh(m, B1[14], "street", two(540, z=1.2), push(two(540, z=1.2), 1.06), cast=["beto", "clone"],
       props=[bub("bvolto", m + 0.05, m2, 380, G - 800), bub("bnao", m2 + 0.05, B1[14], 700, G - 800, side=-1)])

    # ===================================================================== 13. sneaking back in (L15)
    t = B0[15]
    m = w(15, "casa") - 0.05
    put("beto", t, 150, y=G + 20, expr="neutral", lookx=0.6, squash=0.85, lean=12, armL=60, elbL=80, armR=60, elbR=80)
    bet.walk(t, m, 520)
    ui(NA.suspense(t, B1[16], 120))
    sh(t, m, "house_simple", (540, G - 430, 1.0), (560, G - 430, 1.05), cast=["beto"])
    steps(t, m, 0.4, 0.2)
    put("beto", m, 300, y=G + 20, expr="neutral", lookx=0.6, squash=0.85, lean=12, armL=60, elbL=80, armR=60, elbR=80)
    bet.walk(m, B1[15], 600)
    sh(m, B1[15], "corredor_casa", two(480), push(two(480), 1.06), cast=["beto"])
    ui(tag(m + 0.05, B1[15], "ESCONDIDO..."))
    steps(m, B1[15], 0.4, 0.2)

    # ===================================================================== 14. the invaded bedroom (L16)
    t = B0[16]
    m = w(16, "encontrou") - 0.05
    put("beto", t, 200, expr="smile", lookx=0.6, squash=0.9)
    bet.walk(t, m, 420)
    sh(t, m, "room_night", (540, G - 430, 1.05), (560, G - 430, 1.1), cast=["beto"])
    sfx((t + 0.1, "door_open", 0.4))
    cama.at(m, 0, x=760)
    sh(m, w(16, "cama") - 0.05, "room_night", (600, G - 280, 1.4), (600, G - 280, 1.55), cast=[], props=["cama"])
    sfx((m + 0.2, "ui_question", 0.3))
    RULES.append(rule(B0[15] + 0.05, B1[16],
                      "QUANDO ALGUÉM SAI NOVAMENTE, UMA NOVA CÓPIA PODE APARECER DENTRO DA RESIDÊNCIA"))

    # ===================================================================== 15. how many Betos? (final)
    t = w(16, "cama") - 0.05
    m = BLACK + 0.3
    put("beto", t, 540, expr="shock", armL=150, elbL=120, armR=150, elbR=120)
    bet.at(t + 0.1, 0.25, "back", jump=60)
    bet.at(t + 0.4, 0.2, jump=0)
    f.shake(t + 0.1, 0.3, 10)
    sh(t, m, "room_night", cl(540, z=2.1), push(cl(540, z=2.2), 1.04), cast=["beto"])
    sfx((t + 0.1, "boing", 0.6))
    sofa.at(m, 0, x=180)
    MANY = [("clone", 180, dict(sit=True)), ("clone2", 440, dict(hold=SF.sanduiche, **HOLD)),
            ("clone3", 1060, dict(hold=AA.vassoura, armR=30, elbR=40)), ("clone4", 800, dict(y=G - 40, **ARMS_UP)),
            ("clone5", 290, dict(y=G + 170, hold=SF.controle, **HOLD)), ("clone6", 880, dict(y=G + 170, **POINT))]
    for n, x, kw in MANY:
        kw = dict(kw)
        if kw.pop("sit", False):
            sit(n, m, x, expr="happy", lookx=0.5)
        else:
            y = kw.pop("y", G)
            put(n, m, x, y=y, expr="happy", flip=1 if x < 540 else -1, lookx=0.4 if x < 540 else -0.4, **kw)
    put("beto", m, 580, y=G + 110, expr="cry", armL=150, elbL=120, armR=150, elbR=120)
    for k, (n, x, _) in enumerate(MANY):
        poof(m + 0.15 + k * 0.25, x, G - 300, 0.9)
    CAST = ["beto"] + [n for n, _, _ in MANY]
    mid = (m + END) / 2                                                     # the camera pulls back in two moves
    sh(m, mid, "sala_casa", (580, G - 420, 1.5), (560, G - 420, 1.05), cast=CAST, props=["sofa"], e="out")
    sh(mid, END, "sala_casa", (560, G - 420, 1.05), (540, G - 400, 0.85), cast=CAST, props=["sofa"], e="out")
    ui(pow_(m + 1.8, END + 1, "QUANTOS BETOS?!"))
    sfx((m + 1.8, "boing", 0.6), (m + 2.0, "laugh_crowd", 0.5))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "soft"), (B0[1], "dark"), (B0[3], "light"), (B0[11], "epic"), (B0[14], "soft"), (B0[15], "dark"),
            (w(16, "cama"), "light")]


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
