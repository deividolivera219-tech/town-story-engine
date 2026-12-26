"""'Beto acordou e descobriu que tinha um clone!': a city where everyone has an identical clone. Beto finds his asleep
in the next bed, uses him for chores and school, then the clone turns rogue (pranks, graffiti, fights), everyone blames
Beto, nobody believes him, and at the end nobody (not even us) knows which one is the real Beto.
Both Betos use the exact same look on purpose. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice clone && python -m toon2d.beto_voice clone   word timings
python -m toon2d.clone --check                                       check_*.jpg
python -m toon2d.clone                                               out.mp4
"""
import json
import os
import subprocess
import sys
import time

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
from . import sistema_art as SA
from . import invisivel_art as IV
from . import amor_art as AA
from . import clone_art as KA
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, THINK, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "clone")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 2.0                                     # a beat for "QUAL É O VERDADEIRO?"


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
TWINS = {"clone": "beto", "e1b": "e1", "homemb": "homem", "e5b": "e5", "maeb": "mae"}   # same look, on purpose
RELAX = dict(armL=165, elbL=150, armR=165, elbR=150)
SELF = dict(armR=60, elbR=-120)                                # pointing at own chest
CROWD = ["homem", "e5", "e7", "e3", "e1", "professora"]


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "clone", "mae_beto", "lucas", "e2"] + CROWD + ["e1b", "homemb", "e5b", "mae", "maeb"]
    A = {n: f.actor(n, LOOKS[TWINS.get(n, n)], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[TWINS.get(n, n)].height for n in PEOPLE}
    bet, clo = A["beto"], A["clone"]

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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto", z=2.3, y=G):
        return x, y - 410 * H[n] + 10, z

    def two(x, y=G, z=1.2):
        return x, y - 360, z

    def steps(t0, t1, gap=0.18, g=0.35, kind="step_concrete"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def poof(t, x, y=G - 250, s=0.9):
        f.effect(t, "puf", 0.6, x=x, y=y, s=s)
        sfx((t, "puf", 0.6))

    # ------------------------------------------------------------------ props
    cama1 = f.prop("cama1", TL.bed_beto, x=-3000, y=G + 40, s=0.5, ph=0.0, talk=1.0, teddy=1.0, bub=0.0, z=0)
    cama2 = f.prop("cama2", TL.bed_beto, x=-3000, y=G + 40, s=0.5, ph=0.0, talk=1.0, teddy=0.0, bub=0.0, z=0)
    vazia = f.prop("vazia", KA.cama_vazia, x=-3000, y=G + 40, s=0.5, z=0)
    for p in (cama1, cama2):
        p.at(0, END, "lin", ph=END)
    mirror = f.prop("espelho", KA.espelho, x=-3000, y=G - 20, s=1.0, ph=0.0, scare=0.0, z=-300)
    mirror.at(0, END, "lin", ph=END)
    sofa = f.prop("sofa", MJ.sofa, x=-3000, y=G, s=1.0, z=-300)
    tag_ = f.prop("pichacao", KA.pichacao, x=-3000, y=G - 760, s=1.0, a=0.0, z=-900)
    lixo = f.prop("lixeira", KA.lixeira, x=-3000, y=G + 20, s=1.0, tip=0.0, z=-60)
    creme = f.prop("creme", KA.creme, x=-3000, y=G - 330, s=0.8, a=0.0, z=400)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=900)
           for k_, t_ in [("bvarre", "VAI VARRER!"), ("bnao", "NÃO!"), ("boutro", "TEM OUTRO BETO!"),
                          ("beu1", "EU SOU O VERDADEIRO!"), ("beu2", "EU SOU O VERDADEIRO!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.7):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    def hide(p, t):
        p.at(t, 0, x=-3000)

    # ===================================================================== 1. the city of clones (L0)
    t = 0.0                                                                  # hook: clones pop next to everyone
    for k, (n, x, tt) in enumerate([("e1", 170, 0.1), ("homem", 540, 0.45), ("e5", 900, 0.8)]):
        put(n, 0.0, x - 95, expr="happy")
        put(n + "b", 0.0, -3000)
        put(n + "b", tt, x + 95, expr="happy")
        poof(tt, x + 95, s=0.8)
        A[n].at(tt + 0.1, 0.25, "back", expr="shock", jump=40)
        A[n].at(tt + 0.4, 0.25, jump=0, expr="joy")
        A[n + "b"].at(tt + 0.4, 0.25, expr="joy")
    sh(t, w(0, "pessoas") - 0.05, "praca", (540, G - 430, 1.0), (540, G - 430, 1.07),
       cast=["e1", "e1b", "homem", "homemb", "e5", "e5b"], e="out")
    t = w(0, "pessoas") - 0.05                                               # twins move in sync
    for n, x in [("e1", 400), ("e1b", 680)]:
        put(n, t, x, expr="joy")
        A[n].at(t + 0.2, 0.25, "back", jump=60, **ARMS_UP)
        A[n].at(t + 0.6, 0.25, jump=0, armL=8, armR=8)
        A[n].at(t + 1.0, 0.25, "back", jump=60, **ARMS_UP)
        A[n].at(t + 1.4, 0.25, jump=0)
    sh(t, w(0, "completamente") - 0.05, "praca", two(540, z=1.3), push(two(540, z=1.3), 1.05), cast=["e1", "e1b"])
    sfx((t + 0.2, "boing", 0.4), (t + 1.0, "boing", 0.4))
    t = w(0, "completamente") - 0.05
    put("mae", t, 420, expr="happy", armR=150, elbR=20)
    put("maeb", t, 660, expr="happy", armR=150, elbR=20)
    for n in ("mae", "maeb"):
        A[n].at(t + 0.3, 0.3, armR=120, elbR=-20)
        A[n].at(t + 0.6, 0.3, armR=150, elbR=20)
        A[n].at(t + 0.9, 0.3, armR=120, elbR=-20)
    f.effect(w(0, "idêntico"), "sparkle", 0.8, x=540, y=G - 560, s=1.0)
    sh(t, B1[0], "street", two(540, z=1.35), push(two(540, z=1.35), 1.06), cast=["mae", "maeb"])
    ui(rule(0.05, B1[0], "TODAS AS PESSOAS POSSUEM UM CLONE IDÊNTICO"))
    sfx((w(0, "idêntico"), "sparkle", 0.4))

    # ===================================================================== 2. two Betos (L1)
    t = B0[1]                                                                # both asleep, side by side
    cama1.at(t, 0, x=290)
    cama2.at(t, 0, x=800)
    sh(t, w(1, "acordou") - 0.05, "room", (540, G - 260, 1.25), (540, G - 260, 1.32), cast=[], props=["cama1", "cama2"])
    t = w(1, "acordou") - 0.05                                               # Beto wakes up, stretches
    hide(cama1, t)
    vazia.at(t, 0, x=290)
    put("beto", t, 330, expr="smug", **ARMS_UP)
    bet.at(t + 0.6, 0.3, expr="neutral", armL=8, armR=8, lookx=0.7)
    bet.at(w(1, "alguém"), 0.25, "back", expr="shock", jump=30)
    bet.at(w(1, "alguém") + 0.3, 0.2, jump=0)
    sh(t, w(1, "na") - 0.05, "room", (560, G - 380, 1.1), (560, G - 380, 1.16), cast=["beto"],
       props=["vazia", "cama2"])
    sfx((w(1, "alguém"), "ui_error", 0.5))
    t = w(1, "na") - 0.05                                                    # someone asleep in the other bed
    sh(t, B1[1], "room", (780, G - 260, 2.0), (780, G - 260, 2.2), cast=[], props=["cama2"])

    # ===================================================================== 3. the discovery: the mirror (L2, L3)
    t = B0[2]
    put("beto", t, 470, expr="worried", lean=22, lookx=0.8, looky=0.4)
    sh(t, w(2, "percebeu") - 0.05, "room", (650, G - 320, 1.6), (680, G - 320, 1.75), cast=["beto"],
       props=["cama2", "vazia"])
    t = w(2, "percebeu") - 0.05                                              # the clone wakes up: two Betos
    hide(cama2, t)
    hide(vazia, t)
    mirror.at(t, 0, x=540)
    put("beto", t, 300, expr="shock", lookx=0.7)
    put("clone", t, 780, expr="shock", lookx=-0.7, flip=-1)
    mirror.at(w(2, "exatamente"), 0.3, "back", scare=1.0)
    for a in (bet, clo):
        a.at(w(2, "exatamente"), 0.2, "back", jump=50, **ARMS_UP)
        a.at(w(2, "exatamente") + 0.3, 0.2, jump=0)
    f.shake(w(2, "exatamente"), 0.4, 10)
    sh(t, B1[2], "room", (540, G - 470, 1.05), (540, G - 470, 1.12), cast=["beto", "clone"], props=["espelho"])
    ui(rule(B0[2] + 0.05, B1[3], "OS CLONES POSSUEM A MESMA APARÊNCIA E VOZ DOS ORIGINAIS"))
    sfx((w(2, "exatamente"), "ui_glitch", 0.6), (w(2, "exatamente") + 0.05, "boing", 0.4))
    t = B0[3]                                                                # face to face
    put("beto", t, 430, expr="shock", lookx=0.8, armR=95, elbR=0)
    put("clone", t, 650, expr="shock", lookx=-0.8, flip=-1, armR=95, elbR=0)
    f.effect(w(3, "clone"), "quest", B1[3] - w(3, "clone"), x=540, y=G - 680, s=1.0)
    sh(t, B1[3], "room", two(540, z=1.5), push(two(540, z=1.5), 1.08), cast=["beto", "clone"])
    ui(pow_(w(3, "clone") - 0.05, B1[3], "UM CLONE!"))
    sfx((w(3, "clone"), "ui_question", 0.5))

    # ===================================================================== 4. scared, then the idea (L4)
    t = B0[4]
    put("beto", t, 260, expr="shock", flip=-1)
    bet.walk(t + 0.1, t + 0.9, 120, kind="run")
    put("clone", t, 720, expr="neutral", lookx=-0.6)
    clo.at(t + 0.4, 0.3, **SHRUG)
    f.effect(t + 0.1, "sweat", 1.2, x=160, y=G - 520, s=0.8)
    sh(t, w(4, "mas") - 0.05, "room", (450, G - 420, 1.1), (450, G - 420, 1.15), cast=["beto", "clone"])
    steps(t + 0.1, t + 0.9, 0.12, 0.4, "step_wood")
    t = w(4, "mas") - 0.05                                                   # the idea
    put("beto", t, 540, expr="worried", **THINK)
    bet.at(w(4, "percebeu"), 0.3, "back", expr="smug", lookx=0.5)
    f.effect(w(4, "percebeu"), "shine", 0.8, x=640, y=G - 640, s=0.9)
    sh(t, w(4, "usar") - 0.05, "room", cl(540, z=2.2), push(cl(540, z=2.2), 1.08), cast=["beto"])
    sfx((w(4, "percebeu"), "ding", 0.5))
    t = w(4, "usar") - 0.05
    put("beto", t, 420, expr="smug", lookx=0.7, armL=60, elbL=-110, armR=60, elbR=-110)
    put("clone", t, 660, expr="neutral", lookx=-0.6, flip=-1)
    sh(t, B1[4], "room", two(540, z=1.4), push(two(540, z=1.4), 1.06), cast=["beto", "clone"])
    ui(rule(B0[4] + 0.05, B1[4], "OS CLONES CONSEGUEM FALAR, ANDAR E AGIR POR CONTA PRÓPRIA"))

    # ===================================================================== 5. chores (L5)
    t = B0[5]
    put("beto", t, 400, expr="smug", **POINT)
    put("clone", t, 680, expr="neutral", flip=-1, lookx=-0.5)
    bub("bvarre", t + 0.1, w(5, "tarefas"), 400, G - 620, s=0.6)
    clo.at(w(5, "fazer"), 0, hold=AA.vassoura, armR=30, elbR=40)
    sh(t, w(5, "tarefas") - 0.05, "sala_casa", two(540, z=1.3), push(two(540, z=1.3), 1.05), cast=["beto", "clone"],
       props=["bvarre"])
    t = w(5, "tarefas") - 0.05                                               # he rests, the clone sweeps
    sofa.at(t, 0, x=330)
    put("beto", t, 330, y=G - 150, expr="happy", lean=-75, **RELAX)
    put("clone", t, 820, expr="neutral", hold=AA.vassoura, armR=30, elbR=40)
    clo.at(t, B1[5] - t, "lin", lean=8)
    f.effect(t + 0.2, "dust", B1[5] - t - 0.2, x=820, y=G - 30, s=0.8)
    sh(t, B1[5], "sala_casa", (560, G - 400, 1.1), (560, G - 400, 1.15), cast=["beto", "clone"], props=["sofa"])
    hide(sofa, B1[5])

    # ===================================================================== 6. the perfect plan: school (L6, L7)
    t = B0[6]
    put("beto", t, 400, expr="smug", **POINT)
    put("clone", t, 640, expr="neutral", hold=KA.livro, armR=40, elbR=-90)
    clo.walk(w(6, "ir"), B1[6], 1000)
    sh(t, w(6, "escola") - 0.05, "house_simple", (540, G - 420, 1.1), (560, G - 420, 1.15), cast=["beto", "clone"])
    t = w(6, "escola") - 0.05
    put("clone", t, 150, expr="neutral", hold=KA.livro, armR=40, elbR=-90)
    clo.walk(t, B1[6], 600)
    sh(t, B1[6], "escola", (540, G - 420, 1.05), (540, G - 420, 1.1), cast=["clone"])
    ui(tag(t + 0.1, B1[6], "NO LUGAR DO BETO"))
    steps(t, B1[6], 0.3, 0.3)
    t = B0[7]                                                                # Beto celebrates at home
    sofa.at(t, 0, x=540)
    put("beto", t, 540, y=G - 110, expr="joy", **ARMS_UP)
    bet.at(t + 0.4, 0.2, "back", jump=40)
    bet.at(t + 0.7, 0.2, jump=0)
    f.effect(t + 0.3, "confetti", 1.5, x=540, y=G - 800, s=1.1)
    sh(t, B1[7], "sala_casa", two(540, z=1.25), push(two(540, z=1.25), 1.06), cast=["beto"], props=["sofa"])
    hide(sofa, B1[7])
    sfx((t + 0.3, "ui_confirm", 0.5), (t + 0.4, "applause", 0.3))

    # ===================================================================== 7. the clone gets strange (L8)
    t = B0[8]
    put("beto", t, 330, expr="smug", **POINT)
    put("clone", t, 720, expr="smug", flip=-1, lookx=-0.3, **FISTS)
    bub("bvarre", t + 0.1, w(8, "perceber"), 330, G - 620, s=0.6)
    bub("bnao", w(8, "perceber"), w(8, "estava"), 720, G - 640, side=-1, s=0.8)
    bet.at(w(8, "perceber"), 0.3, expr="shock", armR=8, elbR=10)
    sh(t, w(8, "estava") - 0.05, "sala_casa", two(530, z=1.3), push(two(530, z=1.3), 1.05), cast=["beto", "clone"],
       props=["bvarre", "bnao"])
    sfx((w(8, "perceber"), "ui_error", 0.6))
    t = w(8, "estava") - 0.05                                                # the creepy grin
    put("clone", t, 540, expr="smug", lookx=0, looky=0.2)
    f.effect(t + 0.2, "drain", B1[8] - t - 0.2, x=540, y=G - 420, s=1.0)
    sh(t, B1[8], "sala_casa", cl(540, "clone", 2.2), push(cl(540, "clone", 2.4), 1.08), cast=["clone"], e="lin")
    ui(rule(B0[8] + 0.05, B1[8], "OS CLONES NÃO PRECISAM OBEDECER AOS ORIGINAIS"))
    sfx((t + 0.2, "ui_glitch", 0.4))

    # ===================================================================== 8. pranks on Beto's friends (L9)
    t = B0[9]                                                                # water bucket
    put("lucas", t, 640, expr="happy", lookx=0.4)
    put("clone", t, 200, expr="smug", hold=KA.balde, armR=60, elbR=-80)
    clo.walk(t, w(9, "brincadeiras"), 430)
    clo.at(w(9, "brincadeiras"), 0, hold=KA.balde_vira, armR=150, elbR=0, expr="joy")
    A["lucas"].at(w(9, "brincadeiras") + 0.15, 0.2, "back", expr="shock", **ARMS_UP)
    f.effect(w(9, "brincadeiras") + 0.1, "rain", 1.0, x=640, y=G - 900, s=0.7)
    sh(t, w(9, "com") - 0.05, "escola", two(520, z=1.3), push(two(520, z=1.3), 1.05), cast=["lucas", "clone"])
    sfx((w(9, "brincadeiras"), "whoosh", 0.6), (w(9, "brincadeiras") + 0.15, "deflate", 0.5))
    t = w(9, "com") - 0.05                                                   # cream pie
    put("e2", t, 650, expr="happy", lookx=-0.3)
    put("clone", t, 420, expr="smug", lookx=0.6, hold=KA.torta, armR=95, elbR=-20)
    clo.at(w(9, "amigos"), 0.12, "out", armR=95, elbR=0, x=470)
    clo.at(w(9, "amigos") + 0.15, 0, hold=None)
    clo.at(w(9, "amigos") + 0.2, 0.3, expr="joy", **POINT)
    creme.at(w(9, "amigos") + 0.12, 0, x=650, y=G - 410 * H["e2"] - 20, a=1.0)
    A["e2"].at(w(9, "amigos") + 0.12, 0.2, "back", expr="dizzy", lean=-10)
    f.effect(w(9, "amigos") + 0.1, "puf", 0.4, x=650, y=G - 420, s=0.6)
    sh(t, B1[9], "escola", two(540, z=1.35), push(two(540, z=1.35), 1.06), cast=["e2", "clone"], props=["creme"])
    sfx((w(9, "amigos") + 0.1, "punch", 0.5), (w(9, "amigos") + 0.25, "boing", 0.4))
    ui(rule(B0[9] + 0.05, B1[10], "OS CLONES PODEM TOMAR DECISÕES PRÓPRIAS E CAUSAR PROBLEMAS"))

    # ===================================================================== 9. neighbors and mess (L10)
    t = B0[10]                                                               # an argument with a neighbor
    put("homem", t, 660, expr="angry", flip=-1, lookx=-0.5, **POINT)
    put("clone", t, 400, expr="angry", lookx=0.5, **POINT)
    clo.talk(w(10, "discutir"), w(10, "e") - 0.1)
    A["homem"].talk(w(10, "discutir") + 0.3, w(10, "e") - 0.1)
    for k in range(3):
        clo.at(w(10, "discutir") + k * 0.4, 0.15, jump=25)
        clo.at(w(10, "discutir") + k * 0.4 + 0.2, 0.15, jump=0)
    f.effect(w(10, "discutir"), "zap", 0.9, x=530, y=G - 520, s=0.8)
    sh(t, w(10, "e") - 0.05, "bairro", two(530, z=1.3), push(two(530, z=1.3), 1.06), cast=["homem", "clone"])
    sfx((w(10, "discutir"), "ui_error", 0.4), (w(10, "vizinhos"), "zap", 0.3))
    t = w(10, "e") - 0.05                                                    # graffiti + trash can
    lixo.at(t, 0, x=880, tip=0.0)
    put("clone", t, 470, expr="joy", hold=IV.hold_lata, armR=120, elbR=20)
    tag_.at(t, 0, x=520, a=0.0)
    tag_.at(t + 0.1, 1.0, "lin", a=1.0)
    clo.at(w(10, "bagunça"), 0.3, x=740, hold=None, expr="joy", legR=60, armR=8, elbR=10)
    lixo.at(w(10, "bagunça") + 0.25, 0.3, "back", tip=1.0)
    sh(t, B1[10], "bairro", (560, G - 470, 1.05), (600, G - 470, 1.1), cast=["clone"], props=["pichacao", "lixeira"])
    sfx((t + 0.1, "whoosh", 0.3), (w(10, "bagunça") + 0.3, "metal", 0.6))

    # ===================================================================== 10. everyone blames Beto (L11)
    t = B0[11]
    for n, x in [("homem", 250), ("e5", 540), ("e7", 830)]:
        put(n, t, x, expr="angry", **(POINT if n != "e7" else dict(armL=95, elbL=0)))
    sh(t, w(11, "acreditavam") - 0.05, "bairro", (560, G - 500, 1.05), (560, G - 500, 1.1),
       cast=["homem", "e5", "e7"], props=["pichacao", "lixeira"])
    t = w(11, "acreditavam") - 0.05
    sh(t, B1[11], "bairro", (520, G - 760, 1.6), (520, G - 760, 1.8), cast=[], props=["pichacao"])
    ui(pow_(w(11, "beto") - 0.05, B1[11], "FOI O BETO!"),
       rule(B0[11] + 0.05, B1[11], "NINGUÉM CONSEGUE DIFERENCIAR FACILMENTE UM CLONE DE SEU ORIGINAL"))
    sfx((w(11, "beto"), "boom", 0.4))

    # ===================================================================== 11. the ruined reputation (L12)
    t = B0[12]
    put("beto", t, 540, expr="happy")
    bet.walk(t, w(12, "as"), 520)
    for n, x in [("homem", 180), ("e5", 340), ("e7", 760), ("e3", 920)]:
        put(n, t, x, y=G - 40, expr="angry", lookx=0.8 if x < 540 else -0.8, flip=1 if x < 540 else -1, **FISTS)
    bet.at(w(12, "olhar"), 0.3, expr="worried", lookx=-0.5)
    sh(t, w(12, "olhar") - 0.05, "house_simple", (540, G - 430, 1.05), (540, G - 430, 1.1),
       cast=["beto", "homem", "e5", "e7", "e3"])
    t = w(12, "olhar") - 0.05
    put("e5", t, 540, expr="angry", **FISTS)
    sh(t, w(12, "desprezo") - 0.1, "house_simple", cl(540, "e5", 2.2), push(cl(540, "e5", 2.2), 1.06), cast=["e5"])
    t = w(12, "desprezo") - 0.1
    put("beto", t, 540, expr="worried", looky=0.3)
    f.effect(t + 0.1, "sweat", B1[12] - t, x=620, y=G - 620, s=0.8)
    sh(t, B1[12], "house_simple", cl(540, z=2.3), push(cl(540, z=2.3), 1.06), cast=["beto"])
    ui(rule(B0[12] + 0.05, B1[13], "O CLONE DE BETO COMEÇA A FAZER COISAS QUE PREJUDICAM A REPUTAÇÃO DO VERDADEIRO BETO"))
    sfx((w(12, "desprezo"), "ui_error", 0.4))

    # ===================================================================== 12. friends, neighbors, mom (L13)
    t = B0[13]                                                               # the friends: wet and creamed
    put("beto", t, 200, expr="worried", **SHRUG)
    put("lucas", t, 560, expr="angry", flip=-1, **POINT)
    put("e2", t, 840, expr="angry", flip=-1, **POINT)
    creme.at(t, 0, x=840, a=1.0)
    f.effect(t, "sweat", w(13, "os") - t, x=620, y=G - 560, s=0.8)
    sh(t, w(13, "os") - 0.05, "escola", (520, G - 420, 1.1), (520, G - 420, 1.15), cast=["beto", "lucas", "e2"],
       props=["creme"])
    hide(creme, w(13, "os") - 0.05)
    t = w(13, "os") - 0.05                                                   # the neighbors
    for n, x in [("homem", 280), ("e5", 540), ("e7", 800)]:
        put(n, t, x, expr="angry", **ARMS_UP)
        A[n].at(t + 0.3, 0.15, jump=30)
        A[n].at(t + 0.5, 0.15, jump=0)
    sh(t, w(13, "e") - 0.05, "bairro", (540, G - 470, 1.1), (540, G - 470, 1.16), cast=["homem", "e5", "e7"],
       props=["pichacao"])
    sfx((t + 0.3, "ui_error", 0.4))
    t = w(13, "e") - 0.05                                                    # mom suspects him
    put("mae_beto", t, 650, expr="angry", flip=-1, **FISTS)
    put("beto", t, 380, expr="worried", lookx=0.6, squash=0.92)
    A["mae_beto"].at(w(13, "desconfiar"), 0.3, expr="smug", lookx=-0.6, armR=95, elbR=0)
    sh(t, B1[13], "sala_casa", two(520, z=1.3), push(two(520, z=1.3), 1.06), cast=["beto", "mae_beto"])

    # ===================================================================== 13. nobody believes him (L14, L15)
    t = B0[14]
    put("beto", t, 330, expr="worried", **SHRUG)
    for n, x in [("homem", 620), ("e5", 800), ("e3", 960)]:
        put(n, t, x, expr="angry", flip=-1, lookx=-0.6, **FISTS)
    bub("boutro", w(14, "explicar") - 0.1, B1[14], 360, G - 660, s=0.75)
    bet.talk(w(14, "explicar"), B1[14] - 0.2)
    sh(t, B1[14], "praca", (560, G - 430, 1.1), (560, G - 430, 1.16), cast=["beto", "homem", "e5", "e3"],
       props=["boutro"])
    t = B0[15]                                                               # they laugh at him
    for n, x in [("homem", 300), ("e5", 540), ("e3", 780)]:
        put(n, t, x, expr="joy", shake=0.6, armL=40, elbL=-110, armR=40, elbR=-110)
    sh(t, w(15, "acreditava") - 0.05, "praca", (540, G - 450, 1.15), (540, G - 450, 1.2), cast=["homem", "e5", "e3"])
    t = w(15, "acreditava") - 0.05
    put("beto", t, 540, expr="sad", looky=0.3)
    sh(t, B1[15], "praca", cl(540, z=2.2), push(cl(540, z=2.2), 1.06), cast=["beto"])
    sfx((B0[15] + 0.1, "laugh_crowd", 0.6), (t + 0.2, "sad", 0.4))

    # ===================================================================== 14. the clone shows up again (L16, L17)
    t = B0[16]
    for n, x in [("homem", 300), ("e5", 540), ("e7", 780)]:
        put(n, t, x, y=G - 40, expr="neutral")
    put("clone", t, -150, expr="joy", lean=20)
    clo.walk(w(16, "apareceu"), w(16, "novamente") + 0.2, 540, kind="run")
    f.effect(w(16, "apareceu"), "speed", 0.6, x=300, y=G - 300, s=0.8)
    for n in ("homem", "e5", "e7"):
        A[n].at(w(16, "novamente"), 0.25, "back", expr="shock", jump=30)
        A[n].at(w(16, "novamente") + 0.3, 0.2, jump=0)
    sh(t, w(16, "e") - 0.05, "street", (540, G - 430, 1.05), (540, G - 430, 1.1), cast=["homem", "e5", "e7", "clone"])
    sfx((w(16, "apareceu"), "whoosh", 0.7))
    steps(w(16, "apareceu"), w(16, "novamente") + 0.2, 0.12, 0.4)
    t = w(16, "e") - 0.05                                                    # more chaos: the trash can, a pie
    lixo.at(t, 0, x=300, tip=0.0)
    put("homem", t, 760, expr="shock", flip=-1)
    put("clone", t, 480, expr="joy", hold=KA.torta, armR=95, elbR=-20)
    clo.at(w(16, "fazer"), 0.3, legR=70, lean=-10)
    clo.at(w(16, "fazer") + 0.3, 0.2, legR=3, lean=0)
    lixo.at(w(16, "fazer") + 0.15, 0.3, "back", tip=1.0)
    clo.at(w(16, "mais"), 0.12, "out", x=560, armR=95, elbR=0)
    clo.at(w(16, "mais") + 0.15, 0, hold=None, expr="joy", **POINT)
    creme.at(w(16, "mais") + 0.12, 0, x=760, y=G - 410 * H["homem"] - 20, a=1.0)
    A["homem"].at(w(16, "mais") + 0.12, 0.2, "back", expr="dizzy")
    sh(t, B1[16], "street", two(540, z=1.25), push(two(540, z=1.25), 1.06), cast=["homem", "clone"],
       props=["lixeira", "creme"])
    hide(creme, B1[16])
    sfx((w(16, "fazer") + 0.2, "metal", 0.6), (w(16, "mais") + 0.1, "punch", 0.5), (w(16, "confusão"), "boing", 0.4))
    t = B0[17]                                                               # Beto jumps on him: a dust cloud
    put("beto", t, 200, expr="angry", lean=25)
    put("clone", t, 700, expr="shock", flip=-1)
    bet.at(w(17, "capturá-lo"), 0.3, "out", x=600, jump=80)
    bet.at(w(17, "capturá-lo") + 0.3, 0.2, jump=0)
    f.effect(w(17, "capturá-lo") + 0.3, "smoke", 1.2, x=640, y=G - 300, s=1.4)
    f.effect(w(17, "capturá-lo") + 0.3, "stars", 1.0, x=640, y=G - 600, s=1.0)
    f.shake(w(17, "capturá-lo") + 0.3, 0.8, 12)
    sh(t, w(17, "mas") - 0.05, "street", (520, G - 430, 1.1), (560, G - 430, 1.15), cast=["beto", "clone"])
    sfx((w(17, "capturá-lo"), "whoosh", 0.6), (w(17, "capturá-lo") + 0.3, "bodyfall", 0.6),
        (w(17, "capturá-lo") + 0.6, "punch", 0.4))
    t = w(17, "mas") - 0.05                                                  # two identical Betos, pointing
    put("beto", t, 400, expr="angry", lookx=0.7, **POINT)
    put("clone", t, 680, expr="angry", lookx=-0.7, flip=-1, **POINT)
    f.effect(w(17, "iguais"), "quest", B1[17] - w(17, "iguais"), x=540, y=G - 700, s=1.0)
    sh(t, B1[17], "street", two(540, z=1.4), push(two(540, z=1.4), 1.06), cast=["beto", "clone"])
    ui(pow_(w(17, "iguais") - 0.05, B1[17], "IGUAIS!"))
    sfx((w(17, "iguais"), "ui_question", 0.5))

    # ===================================================================== 15. the whole city / the chase (L18)
    t = B0[18]
    put("beto", t, 430, expr="worried", lookx=0.3)
    put("clone", t, 650, expr="worried", lookx=-0.3)
    for n, x in [("homem", 150), ("e5", 300), ("e3", 800), ("e7", 950)]:
        put(n, t, x, y=G - 30, expr="angry", lookx=0.6 if x < 540 else -0.6, flip=1 if x < 540 else -1)
        A[n].at(t + 0.6, 0.4, armL=95, elbL=0)
    f.effect(t + 0.4, "quest", 1.6, x=540, y=G - 720, s=1.0)
    sh(t, w(18, "encontrar") - 0.05, "praca", (540, G - 430, 1.05), (540, G - 430, 1.1),
       cast=["beto", "clone", "homem", "e5", "e3", "e7"])
    t = w(18, "encontrar") - 0.05                                            # run!
    put("beto", t, 700, expr="shock", lean=15)
    put("clone", t, 860, expr="shock", lean=15)
    bet.walk(t, B1[18], 1050, kind="run")
    clo.walk(t, B1[18], 1180, kind="run")
    for k, (n, x) in enumerate([("homem", 150), ("e5", 20), ("e3", -120), ("e7", -250), ("e1", -380)]):
        put(n, t, x, y=G - 20, expr="angry", lean=12, armL=150, elbL=10)
        A[n].walk(t, B1[18], x + 560, kind="run")
    f.effect(t, "speed", B1[18] - t, x=540, y=G - 300, s=1.0)
    sh(t, B1[18], "street", (640, G - 420, 1.0), (800, G - 420, 1.05),
       cast=["beto", "clone", "homem", "e5", "e3", "e7", "e1"])
    steps(t, B1[18], 0.1, 0.45)
    sfx((t + 0.1, "whoosh", 0.5))

    # ===================================================================== 16. which one is real? (L19 + end)
    t = B0[19]                                                               # side by side, running
    put("beto", t, 420, expr="shock", lean=12)
    put("clone", t, 660, expr="shock", lean=12)
    bet.walk(t, w(19, "qual"), 425, kind="run")
    clo.walk(t, w(19, "qual"), 665, kind="run")
    sh(t, w(19, "qual") - 0.05, "street", two(540, z=1.45), push(two(540, z=1.45), 1.04), cast=["beto", "clone"])
    steps(t, w(19, "qual"), 0.1, 0.4)
    t = w(19, "qual") - 0.05                                                 # both shout the same thing
    put("beto", t, 400, expr="angry", lean=0, **SELF)
    put("clone", t, 680, expr="angry", lean=0, flip=-1, **SELF)
    bub("beu1", t + 0.05, BLACK, 400, G - 800, s=0.42)
    bub("beu2", t + 0.3, BLACK, 680, G - 640, side=-1, s=0.42)
    bet.talk(t + 0.05, t + 1.0)
    clo.talk(t + 0.05, t + 1.0)
    sh(t, BLACK, "street", two(540, z=1.35), push(two(540, z=1.35), 1.05), cast=["beto", "clone"],
       props=["beu1", "beu2"])
    t = BLACK                                                                # the confused crowd
    for n, x in [("homem", 220), ("e5", 400), ("e7", 680), ("e3", 860)]:
        put(n, t, x, y=G - 40, expr="dizzy", **SHRUG)
    put("beto", t, 430, y=G + 40, expr="worried", **SELF)
    put("clone", t, 650, y=G + 40, expr="worried", flip=-1, **SELF)
    f.effect(t, "quest", END - t, x=540, y=G - 750, s=1.2)
    sh(t, END, "street", (540, G - 430, 1.05), (540, G - 430, 1.1), cast=["homem", "e5", "e7", "e3", "beto", "clone"])
    ui(pow_(t + 0.05, END + 1, "QUAL É O VERDADEIRO?"))
    sfx((t + 0.05, "ui_question", 0.6), (t + 0.1, "boing", 0.4))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[4], "light"), (B0[9], "epic")]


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
