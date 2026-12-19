"""'A sombra do Beto roubou sua namorada!': in this town every shadow has a life of its own. Beto's shadow is
handsome, confident and popular; it flirts with Letícia, breaks free, walks her around town holding hands and
refuses to come back. Beto switches off every light in town... and gets it back holding a protest sign.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice sombra && python -m toon2d.beto_voice sombra      word timings
python -m toon2d.sombra --check                                          check_*.jpg
python -m toon2d.sombra                                                  out.mp4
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
from . import sombra_art as SA
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "sombra")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 1.4                                                  # stay under 2:02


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
LOOKS = SA.looks(FA.looks(AL.looks(PA.looks(dict(ES.LOOKS)))))
HOLD = dict(armR=40, elbR=95)
LIE = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80, expr="dizzy")


PULL = dict(armL=80, elbL=10, armR=80, elbR=10, lean=-18)
KISS = dict(armR=120, elbR=-20)
HANDR = dict(armR=35, elbR=5)
HANDL = dict(armL=35, elbL=5)
CROSS = dict(armL=55, elbL=-125, armR=55, elbR=-125)


def escuro(t0, t1, a=230, fade=0.25):
    def fn(c, t):
        k = min(1.0, (t - t0) / fade) if fade > 0 else 1.0
        k = min(k, max(0.0, (t1 - t) / 0.2))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(Color=skia.Color(0, 0, 10, int(a * k))))
    return (t0, t1, fn)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "sombra", "leticia", "alfredo", "sombra_al", "garota", "e1", "s_e1", "e2", "s_e2", "senhora",
              "s_senhora", "e5"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}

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

    def gone(n, t):
        A[n].at(t, 0, x=-3000)

    LACO = {k: f.prop(k, SA.laco, x=-3000, y=G, s=1.0, x1=-3000.0, a=0.0, z=-20) for k in ("lb", "lal", "l1", "l2", "l3")}

    def link(k, t, x, x1, a=1.0):
        LACO[k].at(t, 0, x=x, x1=x1, a=a)

    def unlink(k, t):
        LACO[k].at(t, 0, a=0.0, x=-3000, x1=-3000.0)

    central = f.prop("central", SA.central, x=-3000, y=G + 10, s=1.0, lever=0.0, z=-150)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("boi", "OI, LINDA!"), ("bbla", "BLÁ BLÁ BLÁ!"), ("bminha", "É A MINHA SOMBRA!"),
                          ("bint1", "ELA É BEM MAIS"), ("bint2", "INTERESSANTE QUE VOCÊ!"),
                          ("bvolta", "VOLTA, POR FAVOR!"), ("bnao", "NÃO VOLTO!"), ("bpara", "PARA COM ISSO!"),
                          ("bcade", "CADÊ MINHA SOMBRA?!"), ("baah", "AAAAAH!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.8):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    RULES = []
    ALL = PEOPLE
    LB = ["lb"]

    # ===================================================================== 1. hook: the shadow flirts (L0)
    m = w(0, "vida") - 0.05
    put("beto", 0.0, 200, expr="worried", lookx=0.6)
    put("sombra", 0.0, 470, expr="love", **KISS)
    link("lb", 0.0, 200, 470)
    put("leticia", 0.0, 860, expr="love", flip=-1, blush=1)
    f.effect(0.1, "hearts", m - 0.1, x=660, y=G - 700, s=1.0)
    f.effect(0.6, "quest", 1.4, x=200, y=G - 820, s=0.8)
    sh(0.0, m, "praca", two(540, z=0.95), push(two(540, z=0.95), 1.06), cast=ALL, props=LB)
    ui(pow_(0.15, m, "BEIJINHO!"))
    sfx((0.1, "pop", 0.5), (0.5, "sparkle", 0.4), (0.6, "ui_question", 0.4))
    put("sombra", m, 540, expr="smug", **FISTS)
    sh(m, B1[0], "praca", cl(540, "sombra", 1.6), cl(540, "sombra", 1.85), cast=["sombra"])
    f.effect(m + 0.1, "sparkle", 1.0, x=540, y=G - 700, s=1.0)
    ui(tag(m + 0.05, B1[0], "A SOMBRA DO BETO"))
    RULES.append(rule(0.05, B1[0], "TODAS AS PESSOAS POSSUEM SOMBRAS COM VIDA PRÓPRIA"))

    # ===================================================================== 2. a town of free shadows (L1)
    t = B0[1]
    m = w(1, "diferentes") - 0.05
    for n in ("beto", "sombra", "leticia"):
        gone(n, t)
    unlink("lb", t)
    put("e1", t, 100, expr="neutral", lookx=0.5)
    A["e1"].walk(t, m, 300)
    put("s_e1", t, 330, expr="joy", **ARMS_UP)
    A["s_e1"].walk(t, m, 530)
    A["s_e1"].at(t + 0.5, 0.3, jump=50)
    A["s_e1"].at(t + 0.8, 0.3, jump=0)
    A["s_e1"].at(t + 1.3, 0.3, jump=50)
    A["s_e1"].at(t + 1.6, 0.3, jump=0)
    link("l1", t, 100, 330)
    LACO["l1"].at(t, m - t, x=300, x1=530.0)
    put("senhora", t, 1150, expr="neutral", flip=-1)
    A["senhora"].walk(t, m, 950)
    put("s_senhora", t, 900, expr="happy", flip=-1, **POINT)
    A["s_senhora"].walk(t, m, 700)
    link("l2", t, 1150, 900)
    LACO["l2"].at(t, m - t, x=950, x1=700.0)
    sh(t, m, "praca", two(560, z=0.9), push(two(560, z=0.9), 1.05), cast=ALL, props=["l1", "l2"])
    steps(t, m, 0.3, 0.3)
    sfx((t + 0.5, "boing", 0.4), (t + 1.3, "boing", 0.4))
    for n in ("e1", "s_e1", "senhora", "s_senhora"):
        gone(n, m)
    unlink("l1", m)
    unlink("l2", m)
    put("e2", m, 160, expr="neutral", lookx=-0.5)
    put("s_e2", m, 430, expr="joy", lookx=0.6, **SHRUG)
    link("l1", m, 160, 430)
    put("s_senhora", m, 760, expr="happy", flip=-1, **SHRUG)
    A["s_e2"].talk(m + 0.1, B1[1] - 0.2)
    sh(m, B1[1], "praca", two(480, z=1.0), push(two(480, z=1.0), 1.05), cast=ALL, props=["l1"])
    bub("bbla", m + 0.1, B1[1], 560, G - 820, side=1, s=0.75)
    RULES.append(rule(t, B1[1], "AS SOMBRAS TÊM PERSONALIDADE E PODEM TOMAR DECISÕES"))

    # ===================================================================== 3. the problem (L2-L3)
    t = B0[2]
    m = w(2, "extremamente") - 0.05
    for n in ("e2", "s_e2", "s_senhora"):
        gone(n, t)
    unlink("l1", t)
    put("beto", t, 330, expr="sad")
    put("sombra", t, 700, expr="smug", **FISTS)
    link("lb", t, 330, 700)
    sh(t, m, "street", two(520, z=1.0), push(two(520, z=1.0), 1.05), cast=ALL, props=LB)
    put("sombra", m, 540, expr="smug", **FISTS)
    sh(m, B1[2], "street", cl(540, "sombra", 1.6), cl(540, "sombra", 1.8), cast=["sombra"])
    f.effect(m + 0.1, "sparkle", 1.2, x=540, y=G - 700, s=1.1)
    ui(tag(m + 0.05, B1[2], "BONITA, CONFIANTE, POPULAR"))
    sfx((m + 0.1, "sparkle", 0.5))
    t = B0[3]
    m = w(3, "sua") - 0.05
    put("beto", t, 330, expr="happy", lookx=0.6, **SHRUG)
    put("garota", t, 760, expr="angry", flip=1)
    unlink("lb", t)
    sh(t, m, "street", two(540, z=1.05), push(two(540, z=1.05), 1.04), cast=["beto", "garota"])
    A["beto"].at(t + 1.2, 0.3, expr="sad")
    sfx((t + 1.1, "deflate", 0.5))
    put("sombra", m, 540, expr="smug", **FISTS)
    put("garota", m, 240, expr="love", lookx=0.6)
    put("leticia", m, 840, expr="love", flip=-1)
    put("e5", m, 1080, expr="love", flip=-1)
    f.effect(m + 0.1, "hearts", B1[3] - m, x=540, y=G - 800, s=1.1)
    sh(m, B1[3], "street", two(600, z=0.95), push(two(600, z=0.95), 1.05), cast=["sombra", "garota", "leticia", "e5"])
    ui(pow_(w(3, "sucesso"), B1[3], "SUCESSO!"))
    sfx((m + 0.1, "sparkle", 0.4))

    # ===================================================================== 4. smiling at Letícia (L4-L5)
    t = B0[4]
    m = w(4, "sorrindo") - 0.05
    for n in ("garota", "e5"):
        gone(n, t)
    put("beto", t, 200, expr="neutral", lookx=0.5)
    put("sombra", t, 470, expr="smile", lookx=0.6)
    link("lb", t, 200, 470)
    put("leticia", t, 860, expr="smile", flip=-1)
    sh(t, m, "street", two(540, z=0.95), push(two(540, z=0.95), 1.04), cast=ALL, props=LB)
    A["beto"].at(w(4, "percebeu"), 0.2, expr="shock")
    sfx((w(4, "percebeu"), "ui_error", 0.4))
    put("sombra", m, 540, expr="love", lookx=0.6)
    sh(m, B1[4], "street", cl(540, "sombra", 1.7), cl(540, "sombra", 1.9), cast=["sombra"])
    bub("boi", m + 0.1, B1[4], 560, G - 880, side=1, s=0.8)
    t = B0[5]
    m = w(5, "mandar") - 0.05
    put("beto", t, 540, expr="smug", lookx=-0.7)
    sh(t, m, "street", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(tag(t + 0.05, m, "IGNORANDO..."))
    put("beto", m, 200, expr="shock", lookx=0.6)
    put("sombra", m, 470, expr="love", **KISS)
    put("leticia", m, 860, expr="love", flip=-1, blush=1)
    f.effect(m, "hearts", B1[5] - m, x=660, y=G - 700, s=1.1)
    sh(m, B1[5], "street", two(540, z=0.95), push(two(540, z=0.95), 1.05), cast=ALL, props=LB)
    ui(pow_(w(5, "beijos"), B1[5], "BEIJOS!"))
    sfx((m + 0.1, "pop", 0.5), (m + 0.5, "pop", 0.5))

    # ===================================================================== 5. pulling the shadow (L6-L7)
    t = B0[6]
    gone("leticia", t)
    put("sombra", t, 700, expr="smug", flip=-1, lookx=0.6)
    put("beto", t, 300, expr="angry", lookx=0.6)
    link("lb", t, 300, 700)
    bub("bpara", t + 0.1, w(6, "tentou"), 300, G - 820, side=1, s=0.7)
    A["beto"].at(w(6, "tentou"), 0.3, expr="effort", flip=-1, **PULL)
    A["beto"].at(w(6, "tentou"), 0.3, "lin", x=230)
    LACO["lb"].at(w(6, "tentou"), 0.3, x=230)
    A["sombra"].at(w(6, "tentou"), 0.3, expr="angry", lean=14)
    sh(t, B1[6], "street", two(480, z=1.0), push(two(480, z=1.0), 1.05), cast=ALL, props=LB)
    ui(tag(w(6, "puxar"), B1[6], "PUXANDO A SOMBRA!"))
    f.shake(w(6, "puxar"), 0.6, 10)
    sfx((w(6, "puxar"), "rip", 0.4))
    t = B0[7]
    m = w(7, "soltou") - 0.05
    put("beto", t, 230, expr="effort", flip=-1, **PULL)
    put("sombra", t, 700, expr="angry", lean=14, flip=-1)
    sh(t, m, "street", two(480, z=1.0), push(two(480, z=1.0), 1.04), cast=ALL, props=LB)
    unlink("lb", m)
    f.effect(m, "puf", 0.4, x=460, y=G - 30, s=0.6)
    put("beto", m, 200, **dict(LIE, flip=-1))
    put("sombra", m, 700, expr="smug", flip=1)
    A["sombra"].walk(m + 0.3, B1[7], 1400)
    sh(m, B1[7], "street", (600, G - 500, 0.9), (700, G - 500, 0.9), cast=ALL)
    ui(pow_(m + 0.05, B1[7], "SE SOLTOU!"))
    sfx((m, "rip", 0.6), (m + 0.1, "bodyfall", 0.6))
    steps(m + 0.3, B1[7], 0.3, 0.3)
    RULES.append(rule(t, B1[7], "UMA SOMBRA PODE SE SEPARAR DE SEU DONO"))

    # ===================================================================== 6. the next day (L8-L10)
    t = B0[8]
    m = w(8, "descobriu") - 0.05
    gone("sombra", t)
    put("beto", t, 200, expr="worried")
    A["beto"].walk(t + 0.05, m, 540)
    sh(t, m, "avenida", (540, G - 520, 0.95), (540, G - 520, 1.0), cast=["beto"])
    ui(tag(t + 0.05, m, "NO DIA SEGUINTE"))
    steps(t + 0.05, m, 0.3, 0.3)
    put("beto", m, 540, expr="shock", lookx=0.4)
    sh(m, B1[8], "avenida", cl(540, "beto", 1.9), cl(540, "beto", 2.2), cast=["beto"])
    ui(NA.suspense(m, B1[8]))
    sfx((m + 0.1, "ui_error", 0.4))
    t = B0[9]
    put("sombra", t, 150, expr="love", lookx=0.6, **HANDR)
    put("leticia", t, 330, expr="love", **HANDL)
    A["sombra"].walk(t, B1[9], 700)
    A["leticia"].walk(t, B1[9], 880)
    gone("beto", t)
    f.effect(t + 0.2, "hearts", B1[9] - t - 0.2, x=500, y=G - 800, s=1.0)
    sh(t, B1[9], "praca", (440, G - 520, 0.95), (700, G - 520, 0.95), cast=ALL)
    steps(t, B1[9], 0.3, 0.3)
    ui(tag(t + 0.05, B1[9], "PASSEANDO COM LETÍCIA"))
    RULES.append(rule(t, B1[10], "AS SOMBRAS PODEM CONVERSAR E INTERAGIR COM OUTRAS PESSOAS"))
    t = B0[10]
    put("sombra", t, 470, expr="love", lookx=0.6, **HANDR)
    put("leticia", t, 640, expr="love", lookx=-0.6, **HANDL)
    put("beto", t, 1000, expr="shock", flip=-1, **ARMS_UP)
    sh(t, B1[10], "praca", two(600, z=1.05), push(two(600, z=1.05), 1.06), cast=ALL)
    f.effect(t + 0.1, "hearts", B1[10] - t, x=555, y=G - 600, s=0.9)
    ui(pow_(w(10, "mãos"), B1[10], "DE MÃOS DADAS!"))
    sfx((t + 0.1, "sparkle", 0.4), (w(10, "mãos"), "ui_error", 0.5))

    # ===================================================================== 7. nobody believes him (L11)
    t = B0[11]
    m = w(11, "ninguém") - 0.05
    for n in ("sombra", "leticia"):
        gone(n, t)
    put("beto", t, 540, expr="worried", **PLEAD)
    A["beto"].talk(t + 0.1, m - 0.2)
    sh(t, m, "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    bub("bminha", t + 0.2, m, 540, G - 790, side=1, s=0.65)
    put("beto", m, 540, expr="sad", **PLEAD)
    for n, x in (("e1", 180), ("e2", 900), ("senhora", 1120)):
        put(n, m, x, expr="joy", lookx=0.5 if x < 540 else -0.5, flip=1 if x < 540 else -1)
    sh(m, B1[11], "praca", two(600, z=0.9), push(two(600, z=0.9), 1.04), cast=["beto", "e1", "e2", "senhora"])
    ui(pow_(m + 0.05, B1[11], "HA HA HA!"))
    sfx((m + 0.05, "laugh_crowd", 0.6))

    # ===================================================================== 8. Alfredo's opinion (L12)
    t = B0[12]
    m = w(12, "disse") - 0.05
    for n in ("e1", "e2", "senhora"):
        gone(n, t)
    put("alfredo", t, 1300, expr="smug", flip=-1)
    A["alfredo"].walk(t, m - 0.1, 820)
    put("sombra_al", t, 1560, expr="smug", flip=-1)
    A["sombra_al"].walk(t, m - 0.1, 1080)
    link("lal", t, 1300, 1560)
    LACO["lal"].at(t, m - 0.1 - t, x=820, x1=1080.0)
    put("sombra", t, 440, expr="smug", **FISTS)
    put("beto", t, 160, expr="worried", lookx=0.6)
    sh(t, m, "praca", two(620, z=0.85), push(two(620, z=0.85), 1.04), cast=ALL, props=["lal"])
    steps(t, m - 0.1, 0.3, 0.3)
    put("alfredo", m, 540, expr="smug", flip=-1, **POINT)
    A["alfredo"].talk(m + 0.1, B1[12] - 0.3)
    sh(m, B1[12], "praca", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    bub("bint1", m + 0.1, B1[12], 540, G - 800, side=1, s=0.6)
    bub("bint2", w(12, "interessante") - 0.1, B1[12], 540, G - 725, side=1, s=0.6)
    unlink("lal", B1[12])

    # ===================================================================== 9. begging (L13-L14)
    t = B0[13]
    gone("alfredo", t)
    gone("sombra_al", t)
    put("beto", t, 150, expr="cry", **PLEAD)
    A["beto"].walk(t + 0.05, t + 0.9, 330, kind="run")
    put("sombra", t, 760, expr="smug", flip=-1)
    sh(t, B1[13], "praca", two(540, z=1.0), push(two(540, z=1.0), 1.05), cast=ALL)
    bub("bvolta", t + 0.9, B1[13], 360, G - 830, side=1, s=0.7)
    steps(t + 0.05, t + 0.9, 0.14, 0.35)
    t = B0[14]
    put("sombra", t, 540, expr="smug", **CROSS)
    A["sombra"].at(t + 0.4, 0.2, tilt=-10)
    A["sombra"].at(t + 0.6, 0.2, tilt=10)
    A["sombra"].at(t + 0.8, 0.2, tilt=-10)
    A["sombra"].at(t + 1.0, 0.2, tilt=0)
    A["sombra"].talk(t + 0.2, t + 1.2)
    gone("beto", t)
    sh(t, B1[14], "praca", cl(540, "sombra", 1.6), cl(540, "sombra", 1.85), cast=["sombra"])
    bub("bnao", t + 0.2, B1[14], 540, G - 920, side=1, s=0.85)
    sfx((t + 0.3, "ui_error", 0.5))
    RULES.append(rule(t, B1[14], "UMA SOMBRA PODE DECIDIR QUE NÃO QUER MAIS ACOMPANHAR SEU DONO"))

    # ===================================================================== 10. the plan (L15)
    t = B0[15]
    m = w(15, "apagar") - 0.05
    gone("sombra", t)
    put("beto", t, 540, expr="smug", **dict(armR=150, elbR=30))
    f.effect(t + 0.2, "rays", m - t, x=540, y=G - 650, s=1.0)
    sh(t, m, "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(pow_(w(15, "ideia"), m, "IDEIA!"))
    sfx((w(15, "ideia"), "ding", 0.6))
    central.at(m, 0, x=700, lever=0.0)
    put("beto", m, 380, expr="smug", lookx=0.6, **dict(armR=110, elbR=-40))
    sh(m, B1[15], "cidade_noite", (560, G - 560, 0.9), (560, G - 560, 0.95), cast=["beto"], props=["central"])
    ui(tag(m + 0.05, B1[15], "APAGAR TODAS AS LUZES!"))

    # ===================================================================== 11. blackout (L16-L17)
    t = B0[16]
    m = w(16, "apagaram")
    put("beto", t, 560, expr="effort", **dict(armR=160, elbR=10, armL=150, elbL=10))
    central.at(t, 0, x=700, lever=0.0)
    central.at(m - 0.3, 0.3, "back", lever=1.0)
    A["beto"].at(m - 0.3, 0.3, armR=100, armL=100, expr="smug")
    sh(t, m + 0.4, "cidade_noite", (640, G - 640, 1.0), (640, G - 640, 1.06), cast=["beto"], props=["central"])
    sfx((m - 0.2, "metal_heavy", 0.6), (m, "powerdown", 0.7))
    ui(escuro(m, m + 0.4, 250, 0.1))
    m2 = m + 0.4
    gone("beto", m2)
    put("alfredo", m2, 380, expr="smug", lookx=0.6)
    put("sombra_al", m2, 660, expr="smug", flip=-1)
    link("lal", m2, 380, 660)
    m3 = w(16, "também") - 0.05
    sh(m2, B1[16], "cidade_noite", two(520, z=1.0), push(two(520, z=1.0), 1.05), cast=ALL, props=["lal"])
    ui(escuro(m2, B1[16], 140, 0.0))
    gone("sombra_al", m3)
    unlink("lal", m3)
    f.effect(m3, "puf", 0.5, x=660, y=G - 450, s=1.1)
    A["alfredo"].at(m3 + 0.2, 0.2, expr="shock")
    sfx((m3, "deflate", 0.6))
    RULES.append(rule(m2, B1[16], "QUANDO NÃO EXISTE LUZ, AS SOMBRAS DESAPARECEM TEMPORARIAMENTE"))
    t = B0[17]
    m = w(17, "gritar") - 0.05
    put("alfredo", t, 540, expr="cry", shake=0.5, **ARMS_UP)
    A["alfredo"].talk(t + 0.1, B1[17] - 0.2)
    sh(t, m, "cidade_noite", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    ui(escuro(t, B1[17], 140, 0.0))
    bub("bcade", t + 0.1, B1[17], 540, G - 800, side=1, s=0.75)
    put("e1", m, 260, expr="shock", shake=0.5, **ARMS_UP)
    put("e2", m, 820, expr="shock", shake=0.5, **ARMS_UP)
    put("alfredo", m, 540, expr="cry", shake=0.5, **ARMS_UP)
    sh(m, B1[17], "cidade_noite", two(540, z=0.95), push(two(540, z=0.95), 1.05), cast=["e1", "e2", "alfredo"])
    bub("baah", m + 0.05, B1[17], 240, G - 640, side=1, s=0.7)
    sfx((m, "ui_glitch", 0.4))

    # ===================================================================== 12. lights back, the shadow returns (L18-L19)
    t = B0[18]
    m = w(18, "voltou") - 0.05
    for n in ("e1", "e2", "alfredo"):
        gone(n, t)
    put("beto", t, 300, expr="joy", lookx=0.6, **ARMS_UP)
    put("sombra", t, 1200, expr="angry", flip=-1)
    A["sombra"].walk(t + 0.1, m, 600)
    link("lb", w(18, "recuperar"), 300, 600)
    LACO["lb"].at(w(18, "recuperar"), 0, a=0.0)
    LACO["lb"].at(w(18, "recuperar"), 0.4, a=1.0)
    f.effect(t, "flash", 0.5, x=540, y=500, s=0.8)
    sh(t, m, "praca", two(560, z=0.95), push(two(560, z=0.95), 1.05), cast=ALL, props=LB)
    ui(tag(t + 0.05, m, "AS LUZES VOLTARAM!"))
    sfx((t, "ui_maximize", 0.5), (w(18, "recuperar"), "ui_confirm", 0.5))
    steps(t + 0.1, m, 0.3, 0.3)
    put("beto", m, 300, expr="smile", lookx=0.6)
    put("sombra", m, 620, expr="angry", flip=1, hold=SA.cartaz, **dict(armR=170, elbR=0))
    sh(m, B1[18], "praca", (480, G - 600, 0.85), (480, G - 600, 0.9), cast=ALL, props=LB)
    A["beto"].at(w(18, "cartaz"), 0.3, expr="shock")
    sfx((m + 0.1, "ui_pop", 0.5))
    t = B0[19]
    mid = (BLACK + END) / 2
    put("beto", t, 300, expr="sad", blush=1, lookx=0.6)
    put("sombra", t, 620, expr="angry", hold=SA.cartaz, **dict(armR=170, elbR=0))
    sh(t, BLACK, "praca", (540, G - 700, 1.05), (540, G - 700, 1.1), cast=ALL, props=LB)
    ui(pow_(mid, END + 1, "VERGONHA!"))
    put("beto", BLACK, 300, expr="cry", blush=1, shake=0.3, lookx=0.6)
    sh(BLACK, mid, "praca", (560, G - 720, 1.12), (560, G - 720, 1.16), cast=ALL, props=LB)
    sh(mid, END, "praca", cl(320, "beto", 1.9), cl(320, "beto", 2.1), cast=["beto"])
    sfx((t + 0.3, "boing", 0.6), (BLACK, "laugh_crowd", 0.4))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[4], "light"), (B0[6], "epic"), (B0[8], "dark"), (B0[11], "light"),
            (B0[13], "soft"), (B0[15], "epic"), (B0[16], "dark"), (B0[18], "light")]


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
