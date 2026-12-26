"""'Beto descobriu que toda vez que caía, ficava mais bonito!': in a town where every fall makes you ten times more
beautiful, ugly Beto (who never fell) trips, falls and rises gorgeous. Fame, a ladder jump, envious models, Alfredo's
bodyguards, a flip-flop, statues that suddenly look ugly, Alfredo hitting his beauty limit, mirrors that crack, and
one more fall. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice queda && python -m toon2d.beto_voice queda      word timings
python -m toon2d.queda --check                                           check_*.jpg
python -m toon2d.queda                                                   out.mp4
"""
import copy
import json
import os
import subprocess
import sys
import time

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
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, FLEX, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "queda")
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
LOOKS = QA.looks(AL.looks(PA.looks(dict(ES.LOOKS))))
LOOKS["seg3"] = copy.copy(LOOKS["seg"])
HOLD = dict(armR=40, elbR=95)
FALL = dict(lean=86, y=G + 90, armL=175, elbL=0, armR=175, elbR=0, squash=0.9, expr="dizzy")  # face down
LIE = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80)           # on the back
STATUE_POSE = dict(armR=150, elbR=30)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "b1", "b2", "b3", "b4", "alfredo", "homem", "homem_b", "e5", "e5_b", "e1", "e1_b", "e7",
              "e7_b", "modelo", "modelo2", "seg", "seg2", "seg3", "garota", "senhora", "professora", "e3", "e2"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    alf = A["alfredo"]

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
        """Stumble forward and land flat on the face."""
        A[n].at(t, 0.15, lean=25, armL=120, armR=120, expr="shock")
        A[n].at(t + 0.15, d, **dict(REST, x=x, flip=flip, hold=None, **FALL))
        f.effect(t + 0.15 + d, "dust", 0.8, x=x + 250 * flip, y=G + 40, s=1.2)
        sfx((t, "whoosh", 0.5), (t + 0.15 + d, "bodyfall", 0.8))
        f.shake(t + 0.15 + d, 0.3, 14)

    def glowup(t, x, y=G - 450, big=1.0):
        """The fall-makeover: flash, rays, sparkles, a sound."""
        f.effect(t, "burst", 0.5, x=x, y=y, s=1.3 * big)
        f.effect(t, "glow", 1.4, x=x, y=y - 80, s=1.2 * big, color=0xFFF3B0)
        f.effect(t + 0.05, "sparkle", 1.3, x=x, y=y - 100, s=1.2 * big)
        sfx((t, "grow", 0.6), (t + 0.05, "ui_maximize", 0.6))

    def crowd(t, names, xs, expr="love", y=G, **kw):
        for n, x in zip(names, xs):
            put(n, t, x, y=y, expr=expr, flip=1 if x < 540 else -1, lookx=0.6 if x < 540 else -0.6, **kw)

    def love(t, x, y=G - 620, s=0.8):
        f.effect(t, "hearts", 1.2, x=x, y=y, s=s)

    esc = f.prop("esc", QA.escada, x=-3000, y=G + 20, s=1.0, z=-100)
    chin = f.prop("chin", QA.chinelo, x=-3000, y=G + 40, s=1.2, rot=0.0, z=300)
    esp = [f.prop("esp%d" % k, QA.espelho, x=-3000, y=G + 20, s=0.75, crack=0.0, z=-150) for k in range(3)]
    STAT = [f.prop("st%d" % k, QA.estatua_f(LOOKS[n], STATUE_POSE), x=-3000, y=G - 20, s=0.75, sad=0.0, z=-200)
            for k, n in enumerate(("homem", "professora"))]
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("beca", "ECA!"), ("bsai", "SAI DAQUI, FEIO!"), ("baah", "AAAAAH!"),
                          ("bcasa", "CASA COMIGO?"), ("bproib", "PROIBIDO CAIR!"), ("bcomo", "COMO VOCÊ CONSEGUE?!"),
                          ("bsó", "EU SÓ PRECISO TROPEÇAR!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.8):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    RULES = []

    # ===================================================================== 1. the rule: fall = 10x prettier (L0)
    t = 0.0                                                                  # hook: a man trips and slams down
    m1 = w(0, "vez") - 0.05
    put("homem", t, 100, expr="happy", lookx=0.5)
    A["homem"].walk(0.0, 0.55, 260, kind="run")
    trip("homem", 0.55, 260)
    sh(t, m1, "praca", (540, G - 380, 1.0), (560, G - 340, 1.06), cast=["homem"], e="out")
    steps(0.0, 0.55, 0.12, 0.4)
    t = m1                                                                   # ...and gets up GORGEOUS
    m2 = w(0, "ficava") - 0.05
    put("homem", t, 260, **FALL)
    gone(A["homem"], t + 0.7)
    put("homem_b", t + 0.7, 540, expr="proud", **FLEX)
    A["homem_b"].at(t + 0.7, 0, jump=120)
    A["homem_b"].at(t + 0.75, 0.3, "back", jump=0)
    glowup(t + 0.7, 540)
    sh(t, m2, "praca", (560, G - 380, 1.05), (560, G - 420, 1.1), cast=["homem", "homem_b"])
    t = m2
    put("homem_b", t, 540, expr="proud", **FLEX)
    f.effect(t, "rays", B1[0] - t, x=540, y=G - 400, s=1.2)
    sh(t, B1[0], "praca", cl(540, "homem_b", 1.8), cl(540, "homem_b", 2.0), cast=["homem_b"])
    ui(pow_(w(0, "dez"), B1[0], "10X MAIS BONITO!"))
    RULES.append(rule(0.05, m2, "TODA PESSOA QUE CAI FICA DEZ VEZES MAIS BONITA"))
    RULES.append(rule(m2, B1[0], "O EFEITO ACONTECE IMEDIATAMENTE"))

    # ===================================================================== 2. the town trips on purpose (L1)
    t = B0[1]
    m = w(1, "para") - 0.05
    crowd(t, ["e5", "e1", "e7"], [180, 540, 900], expr="joy")
    for k, n in enumerate(("e5", "e1", "e7")):
        A[n].at(t + 0.3 + k * 0.35, 0.15, jump=90, armL=150, armR=150)
        A[n].at(t + 0.45 + k * 0.35, 0.3, **dict(REST, x=(180, 540, 900)[k], hold=None, **dict(LIE, expr="joy")))
        f.effect(t + 0.75 + k * 0.35, "dust", 0.7, x=(180, 540, 900)[k] - 250, y=G + 40, s=0.9)
        sfx((t + 0.75 + k * 0.35, "bodyfall", 0.5))
    sh(t, m, "avenida", (540, G - 400, 0.95), (540, G - 380, 1.0), cast=["e5", "e1", "e7"])
    crowd(m, ["e5_b", "e1_b", "e7_b"], [200, 540, 880], expr="proud")
    for k, (n, x) in enumerate(zip(("e5_b", "e1_b", "e7_b"), (200, 540, 880))):
        glowup(m + 0.1 + k * 0.2, x, big=0.6)
    sh(m, B1[1], "avenida", (540, G - 430, 0.95), (540, G - 430, 1.02), cast=["e5_b", "e1_b", "e7_b"])
    ui(tag(t + 0.1, m, "DE PROPÓSITO!"))

    # ===================================================================== 3. the ugliest man in town (L2)
    t = B0[2]
    m = w(2, "era") - 0.05
    put("beto", t, 540, expr="smile", lookx=0.0)
    f.effect(t + 0.3, "quest", 1.2, x=540, y=G - 560, s=0.8)
    sh(t, m, "street", cl(540, "beto", 1.8), cl(540, "beto", 2.1), cast=["beto"])
    ui(tag(t + 0.1, m, "NUNCA CAIU NA VIDA"))
    put("beto", m, 540, expr="sad")
    put("garota", m, 870, expr="angry", flip=1)
    put("senhora", m, 200, expr="angry", flip=-1)
    sh(m, B1[2], "street", two(540, z=1.05), push(two(540, z=1.05), 1.06), cast=["beto", "garota", "senhora"])
    bub("beca", m + 0.2, B1[2], 860, G - 880, side=-1, s=0.8)
    bub("bsai", m + 0.6, B1[2], 260, G - 760, side=1, s=0.7)
    sfx((m + 0.2, "ui_error", 0.5))
    ui(pow_(w(2, "feio"), B1[2], "O MAIS FEIO!"))

    # ===================================================================== 4. the first fall (L3)
    t = B0[3]
    m = w(3, "caiu") - 0.05
    put("beto", t, 100, expr="smile", lookx=0.5)
    A["beto"].walk(t, w(3, "tropeçou"), 360)
    trip("beto", w(3, "tropeçou") + 0.05, 380, d=0.5)
    sh(t, m, "street", (540, G - 420, 1.0), (560, G - 380, 1.06), cast=["beto"])
    steps(t, w(3, "tropeçou"), 0.22, 0.35)
    put("beto", m, 380, **FALL)
    sh(m, B1[3], "street", (700, G - 80, 1.9), (700, G - 80, 2.1), cast=["beto"])
    ui(tag(m + 0.05, B1[3], "DE CARA NO CHÃO!"))
    sfx((m + 0.1, "bodyfall", 0.5))

    # ===================================================================== 5. he rises... transformed (L4-L5)
    t = B0[4]
    m = w(4, "uma") - 0.05
    put("beto", t, 380, **FALL)
    gone(A["beto"], t + 0.5)
    put("b1", t + 0.5, 540, expr="proud", **ARMS_UP)
    glowup(t + 0.5, 540)
    f.effect(t + 0.5, "rays", m - t - 0.5, x=540, y=G - 400, s=1.3)
    sh(t, m, "street", (540, G - 420, 1.0), (540, G - 440, 1.08), cast=["beto", "b1"])
    crowd(m, ["e5", "e1", "garota", "senhora"], [120, 300, 780, 960], expr="love")
    put("b1", m, 540, expr="proud", **FISTS)
    for k, x in enumerate((120, 300, 780, 960)):
        love(m + 0.2 + k * 0.15, x, G - 620, 0.6)
    sh(m, B1[4], "street", (540, G - 430, 0.95), (540, G - 430, 1.02), cast=["b1", "e5", "e1", "garota", "senhora"])
    bub("baah", m + 0.3, B1[4], 300, G - 900, side=1, s=0.9)
    sfx((m + 0.3, "laugh_crowd", 0.4))
    t = B0[5]
    put("b1", t, 540, expr="proud", lookx=0.0, **FISTS)
    f.effect(t, "rays", B1[5] - t, x=540, y=G - 400, s=1.2)
    f.effect(t + 0.2, "shine", 0.7, x=500, y=G - 640, s=1.2)
    sh(t, B1[5], "street", cl(540, "b1", 1.8), cl(540, "b1", 2.1), cast=["b1"])
    ui(QA.medidor(t + 0.2, B1[5], "x10", 0.25))
    sfx((t + 0.2, "ui_confirm", 0.5))

    # ===================================================================== 6. fame (L6)
    t = B0[6]
    m1, m2 = w(6, "presentes") - 0.05, w(6, "propostas") - 0.05
    put("b1", t, 540, expr="happy", **FISTS)
    crowd(t, ["e5", "e3"], [200, 880], expr="love", hold=QA.carta, **HOLD)
    put("e3", t, 880, expr="joy", flip=-1, hold=QA.camera, **HOLD)
    f.effect(t + 0.1, "flash", 1.5, x=0, y=0, s=1.0)
    sh(t, m1, "avenida", two(540, z=1.05), push(two(540, z=1.05), 1.06), cast=["b1", "e5", "e3"])
    ui(tag(t + 0.05, m1, "CONVITES"))
    sfx((t + 0.2, "ui_pop", 0.4), (t + 0.6, "ui_pop", 0.4))
    put("b1", m1, 540, expr="joy", **FISTS)
    crowd(m1, ["e1", "e7"], [220, 860], expr="love", hold=QA.presente, **HOLD)
    sh(m1, m2, "avenida", two(540, z=1.05), push(two(540, z=1.05), 1.06), cast=["b1", "e1", "e7"])
    ui(tag(m1 + 0.05, m2, "PRESENTES"))
    put("b1", m2, 700, expr="shock", flip=-1, lookx=-0.6)
    put("garota", m2, 330, y=G + 40, expr="love", squash=0.8, hold=QA.anel, **dict(armR=80, elbR=30))
    love(m2 + 0.2, 330, G - 500, 0.8)
    sh(m2, B1[6], "avenida", two(520, z=1.15), push(two(520, z=1.15), 1.06), cast=["b1", "garota"])
    bub("bcasa", m2 + 0.2, B1[6], 380, G - 860, side=1, s=0.8)
    sfx((m2 + 0.2, "ui_pop", 0.5))

    # ===================================================================== he needs to fall again (L7)
    t = B0[7]
    put("b1", t, 540, expr="smug", lookx=0.0, **dict(armR=30, elbR=140))
    sh(t, B1[7], "avenida", cl(540, "b1", 2.0), cl(540, "b1", 2.4), cast=["b1"])
    ui(tag(t + 0.1, B1[7], "CAIR DE NOVO!"))
    sfx((t + 0.3, "ui_question", 0.4))

    # ===================================================================== 7. the ladder (L8)
    t = B0[8]
    m = w(8, "pulou") - 0.05
    esc.at(t, 0, x=540)
    put("b1", t, 560, y=G - 760, expr="joy", **ARMS_UP)
    sh(t, m, "house_simple", (540, G - 700, 0.8), (540, G - 720, 0.85), cast=["b1"], props=["esc"])
    sfx((t + 0.1, "wood_knock", 0.4), (t + 0.4, "wood_knock", 0.4))
    A["b1"].at(m, 0.2, "back", y=G - 860, jump=0)
    A["b1"].at(m + 0.2, 0.4, **dict(REST, x=560, hold=None, **FALL))
    sh(m, B1[8], "house_simple", (540, G - 600, 0.8), (540, G - 400, 0.9), cast=["b1"], props=["esc"])
    sfx((m, "fiiiu_down", 0.6), (m + 0.6, "bodyfall", 0.8))
    f.effect(m + 0.6, "dust", 0.8, x=800, y=G + 40, s=1.4)
    f.shake(m + 0.6, 0.35, 18)
    gone(esc, B1[8])

    # ===================================================================== 8. even prettier: models cry (L9)
    t = B0[9]
    m = w(9, "que") - 0.05
    put("b1", t, 560, **FALL)
    gone(A["b1"], t + 0.4)
    put("b2", t + 0.4, 540, expr="proud", buff=0.5, **FLEX)
    glowup(t + 0.4, 540, big=1.2)
    f.effect(t + 0.4, "rays", m - t - 0.4, x=540, y=G - 400, s=1.3)
    sh(t, m, "house_simple", (540, G - 450, 1.0), (540, G - 450, 1.08), cast=["b1", "b2"])
    ui(QA.medidor(t + 0.6, m, "x100", 0.45))
    t = m
    m2 = w(9, "começaram") - 0.05
    put("b2", t, 540, expr="proud", buff=0.5, **FISTS)
    put("modelo", t, 200, expr="shock", flip=1, lookx=0.6)
    put("modelo2", t, 880, expr="shock", flip=-1, lookx=-0.6)
    f.effect(t, "rays", m2 - t, x=540, y=G - 400, s=1.0)
    sh(t, m2, "avenida", two(540, z=1.0), push(two(540, z=1.0), 1.06), cast=["b2", "modelo", "modelo2"])
    ui(tag(t + 0.05, m2, "MODELOS PROFISSIONAIS"))
    put("modelo", m2, 360, expr="cry", flip=1, armL=150, elbL=120, armR=150, elbR=120)
    put("modelo2", m2, 740, expr="cry", flip=-1, armL=150, elbL=120, armR=150, elbR=120)
    sh(m2, B1[9], "avenida", two(550, z=1.2), push(two(550, z=1.2), 1.06), cast=["modelo", "modelo2"])
    sfx((m2 + 0.1, "laugh_crowd", 0.0))
    ui(pow_(m2 + 0.2, B1[9], "INVEJA!"))
    RULES.append(rule(B0[9], B1[9], "CADA NOVA QUEDA MULTIPLICA A BELEZA NOVAMENTE"))

    # ===================================================================== 9. Alfredo, furious (L10-L11)
    t = B0[10]
    m = w(10, "ficou") - 0.05
    put("alfredo", t, 540, expr="smug", buff=0.9, **FISTS)
    f.effect(t + 0.1, "sparkle", 1.2, x=540, y=G - 560, s=1.0)
    f.effect(t + 0.6, "coins", 1.2, x=540, y=G - 500, s=1.0)
    sh(t, m, "restaurant", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    ui(tag(t + 0.1, m, "ALFREDO"))
    put("alfredo", m, 540, expr="angry", buff=1.1, shake=1.0, **FISTS)
    f.effect(m + 0.1, "smoke", 1.2, x=540, y=G - 700, s=0.8)
    sh(m, B1[10], "restaurant", cl(540, "alfredo", 2.1), cl(540, "alfredo", 2.4), cast=["alfredo"])
    sfx((m + 0.1, "punch", 0.4))
    ui(pow_(m + 0.1, B1[10], "FURIOSO!"))
    t = B0[11]
    put("alfredo", t, 540, expr="angry", buff=1.1, hold=QA.taca, **dict(armR=60, elbR=100))
    sh(t, B1[11], "restaurant", two(540, z=1.3), push(two(540, z=1.3), 1.06), cast=["alfredo"])
    ui(tag(t + 0.05, B1[11], "TÍTULO: O MAIS BONITO"))

    # ===================================================================== 10. the trap: bodyguards (L12)
    t = B0[12]
    m = w(12, "para") - 0.05
    put("alfredo", t, 300, expr="smug", buff=1.1, **POINT)
    crowd(t, ["seg", "seg2", "seg3"], [620, 800, 980], expr="neutral")
    for n in ("seg", "seg2", "seg3"):
        A[n].at(t, 0, flip=-1, **FISTS)
    sh(t, m, "avenida", (600, G - 440, 0.95), (600, G - 440, 1.0), cast=["alfredo", "seg", "seg2", "seg3"])
    sfx((t + 0.2, "step_concrete", 0.4))
    put("b2", m, 540, expr="worried", buff=0.5)
    crowd(m, ["seg", "seg2", "seg3"], [300, 780, 540], expr="neutral")
    A["seg3"].at(m, 0, y=G + 120)
    A["seg"].at(m, 0, **dict(armR=95, elbR=0))
    A["seg2"].at(m, 0, **dict(armL=95, elbL=0))
    sh(m, B1[12], "avenida", two(540, z=1.0), push(two(540, z=1.0), 1.06), cast=["b2", "seg", "seg2", "seg3"])
    bub("bproib", m + 0.1, B1[12], 540, G - 900, side=1, s=0.9)
    sfx((m + 0.1, "ui_error", 0.5))

    # ===================================================================== 11. the flip-flop (L13)
    t = B0[13]
    m1, m2 = w(13, "chinelo") - 0.05, w(13, "caiu") - 0.05
    chin.at(t, 0, x=560, rot=0.0)
    put("b2", t, 220, expr="smile", buff=0.5, lookx=0.5)
    A["b2"].walk(t + 0.05, m1, 470)
    sh(t, m1, "avenida", (520, G - 300, 1.3), (540, G - 300, 1.36), cast=["b2"], props=["chin"])
    steps(t + 0.05, m1, 0.22, 0.35)
    chin.at(m1 + 0.05, 0.3, x=760, rot=40)
    sh(m1, m2, "avenida", (580, G + 0, 2.2), (580, G + 0, 2.4), cast=["b2"], props=["chin"])
    ui(pow_(m1 + 0.1, m2, "CHINELO!"))
    sfx((m1 + 0.1, "fiiiu", 0.5))
    trip("b2", m2 - 0.2, 440, d=0.35)
    crowd(m2, ["seg", "seg2"], [130, 980], expr="shock")
    sh(m2, B1[13], "avenida", (540, G - 380, 1.0), (540, G - 360, 1.06), cast=["b2", "seg", "seg2"], props=["chin"])
    gone(chin, B1[13])

    # ===================================================================== 12. absurd beauty: statues look ugly (L14)
    t = B0[14]
    m = w(14, "as") - 0.05
    put("b2", t, 440, **FALL)
    gone(A["b2"], t + 0.3)
    put("b3", t + 0.3, 540, expr="proud", buff=0.8, **ARMS_UP)
    glowup(t + 0.3, 540, big=1.5)
    f.effect(t + 0.3, "rays", m - t - 0.3, x=540, y=G - 400, s=1.5)
    crowd(t, ["e5_b", "e1_b", "e7_b", "senhora"], [100, 260, 820, 980], expr="love", y=G + 80)
    for k, x in enumerate((100, 260, 820, 980)):
        love(t + 0.5 + k * 0.15, x, G - 560, 0.6)
    sh(t, m, "avenida", (540, G - 430, 0.95), (540, G - 430, 1.02),
       cast=["b2", "b3", "e5_b", "e1_b", "e7_b", "senhora"])
    ui(QA.medidor(t + 0.5, m, "x1000", 0.7))
    t = m
    STAT[0].at(t, 0, x=180, s=0.7)
    STAT[1].at(t, 0, x=900, s=0.7)
    for k, s_ in enumerate(STAT):
        s_.at(w(14, "parecer") - 0.2 + k * 0.15, 0.2, sad=1.0)
    put("b3", t, 540, expr="proud", buff=0.8, **FISTS)
    f.effect(t, "rays", B1[14] - t, x=540, y=G - 400, s=1.1)
    sh(t, B1[14], "praca", (540, G - 520, 0.85), (540, G - 520, 0.92), cast=["b3"], props=["st0", "st1"])
    sfx((w(14, "parecer") - 0.2, "deflate", 0.5))
    ui(pow_(w(14, "feias"), B1[14], "ESTÁTUAS FEIAS!"))
    RULES.append(rule(B0[14], B1[14], "NÃO EXISTE LIMITE PARA O AUMENTO DE BELEZA"))

    # ===================================================================== 13. Alfredo throws himself down (L15-L16)
    t = B0[15]
    m = w(15, "se") - 0.05
    put("alfredo", t, 540, expr="cry", buff=1.1, armL=150, elbL=120, armR=150, elbR=120)
    sh(t, m, "praca", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    ui(tag(t + 0.1, m, "DESESPERADO"))
    put("alfredo", m, 260, expr="angry", buff=1.1, **ARMS_UP)
    alf.at(m + 0.1, 0.25, "back", jump=140)
    alf.at(m + 0.35, 0.3, **dict(REST, x=260, buff=1.1, hold=None, **FALL))
    f.effect(m + 0.65, "dust", 0.8, x=520, y=G + 40, s=1.4)
    sh(m, B1[15], "praca", (540, G - 420, 1.0), (560, G - 380, 1.05), cast=["alfredo"])
    sfx((m + 0.1, "whoosh", 0.5), (m + 0.65, "bodyfall", 0.8))
    f.shake(m + 0.65, 0.3, 16)
    t = B0[16]                                                               # ...nothing: limit reached
    m = w(16, "limite") - 0.05
    put("alfredo", t, 540, expr="smug", buff=1.1, **FISTS)
    alf.at(t + 0.5, 0.3, expr="shock")
    sh(t, m, "praca", cl(540, "alfredo", 1.8), cl(540, "alfredo", 2.0), cast=["alfredo"])
    ui(QA.medidor(t + 0.1, B1[16], "MÁX!", 1.0, maxed=True))
    put("alfredo", m, 540, expr="teary", buff=1.1, squash=0.95)
    sh(m, B1[16], "praca", cl(540, "alfredo", 2.2), cl(540, "alfredo", 2.4), cast=["alfredo"])
    sfx((t + 0.2, "ui_error", 0.7), (m + 0.1, "fiiiu_down", 0.5))
    RULES.append(rule(B0[16], B1[16], "ALFREDO JÁ ATINGIU SEU LIMITE NATURAL DE BELEZA"))

    # ===================================================================== 14. the last fall (L17-L18)
    t = B0[17]
    m = w(17, "caiu") - 0.05
    put("b3", t, 200, expr="joy", buff=0.8, lookx=0.5)
    A["b3"].walk(t, m, 330)
    trip("b3", m, 330, d=0.3)
    gone(A["b3"], B1[17] - 0.6)
    put("b4", B1[17] - 0.6, 540, expr="proud", buff=1.0, **ARMS_UP)
    glowup(B1[17] - 0.6, 540, big=1.8)
    sh(t, B1[17], "avenida", (540, G - 420, 1.0), (540, G - 420, 1.05), cast=["b3", "b4"])
    steps(t, m, 0.15, 0.35)
    t = B0[18]
    m = w(18, "os") - 0.05
    put("b4", t, 540, expr="proud", buff=1.0, **FISTS)
    f.effect(t, "rays", m - t, x=540, y=G - 400, s=1.6)
    f.effect(t + 0.1, "glow", 1.6, x=540, y=G - 500, s=1.6, color=0xFFC9F0)
    sh(t, m, "avenida", cl(540, "b4", 1.6), cl(540, "b4", 1.8), cast=["b4"])
    ui(QA.medidor(t + 0.2, m, "x10000", 0.95))
    sfx((t + 0.1, "ui_maximize", 0.6))
    t = m                                                                    # mirrors crack when they see him
    for k, x in enumerate((180, 540, 900)):
        esp[k].at(t, 0, x=x, crack=0.0)
        esp[k].at(w(18, "quebravam") + k * 0.2, 0.15, crack=1.0)
        sfx((w(18, "quebravam") + k * 0.2, "plate", 0.6))
        f.effect(w(18, "quebravam") + k * 0.2, "burst", 0.4, x=x, y=G - 420, s=0.7)
    sh(t, B1[18], "sala_casa", (540, G - 420, 0.95), (540, G - 420, 1.02), cast=[], props=["esp0", "esp1", "esp2"])
    ui(pow_(w(18, "quebravam") + 0.1, B1[18], "CRACK!"))

    # ===================================================================== 15. "how do you do it?!" (L19-L23)
    t = B0[19]
    m = w(19, "começou") - 0.05
    put("alfredo", t, 760, expr="sad", buff=1.1, flip=-1, lookx=-0.6)
    put("b4", t, 300, expr="smile", buff=1.0, lookx=0.6)
    f.effect(t, "rays", m - t, x=300, y=G - 400, s=0.9)
    sh(t, m, "avenida", two(540, z=1.0), push(two(540, z=1.0), 1.06), cast=["alfredo", "b4"])
    put("alfredo", m, 540, expr="cry", buff=1.1, flip=-1, lookx=-0.4)
    sh(m, B1[19], "avenida", cl(540, "alfredo", 1.9), cl(540, "alfredo", 2.1), cast=["alfredo"])
    sfx((m + 0.1, "deflate", 0.4))
    t = B0[20]
    put("alfredo", t, 640, expr="cry", buff=1.1, flip=-1, armL=60, elbL=-60, armR=60, elbR=-60, shake=0.6)
    alf.talk(w(20), w(20, -1) + 0.5)
    sh(t, B1[20], "avenida", cl(600, "alfredo", 1.7), cl(600, "alfredo", 1.85), cast=["alfredo"])
    bub("bcomo", t + 0.05, B1[20], 540, G - 830, side=1, s=0.75)
    t = B0[21]
    m = w(22) - 0.1
    put("b4", t, 540, expr="smug", buff=1.0, lookx=0.0, **FISTS)
    sh(t, m, "avenida", cl(540, "b4", 1.8), cl(540, "b4", 1.9), cast=["b4"])
    put("b4", m, 540, expr="proud", buff=1.0, lookx=0.0, **SHRUG)
    A["b4"].talk(w(22), w(22, -1) + 0.4)
    sh(m, B1[22], "avenida", cl(540, "b4", 2.0), cl(540, "b4", 2.1), cast=["b4"])
    bub("bsó", m + 0.05, B1[22], 540, G - 690, side=1, s=0.6)
    t = B0[23]                                                               # and down he goes again
    m = w(23, "caiu") - 0.05
    put("b4", t, 300, expr="smile", buff=1.0, lookx=0.5)
    put("alfredo", t, 900, expr="cry", buff=1.1, flip=-1)
    A["b4"].walk(t, m - 0.2, 380)
    trip("b4", m - 0.2, 380, d=0.3)
    sh(t, m + 0.4, "avenida", (560, G - 420, 1.0), (560, G - 380, 1.06), cast=["b4", "alfredo"])
    steps(t, m - 0.2, 0.2, 0.35)
    t = m + 0.4                                                              # final flash: the screen can't take it
    mid = (t + END) / 2
    put("b4", t, 540, expr="proud", buff=1.2, **ARMS_UP)
    glowup(t + 0.1, 540, big=2.2)
    f.effect(t + 0.1, "rays", END - t, x=540, y=G - 400, s=2.0)
    f.effect(t + 0.2, "flash", END - t, x=0, y=0, s=1.0)
    sh(t, mid, "avenida", (540, G - 430, 1.0), (540, G - 430, 1.08), cast=["b4", "alfredo"])
    sh(mid, END, "avenida", cl(540, "b4", 1.5), cl(540, "b4", 1.7), cast=["b4"])
    ui(QA.medidor(t + 0.3, END + 1, "x100000", 1.0))
    ui(pow_(BLACK - 0.3, END + 1, "LINDO DEMAIS!"))
    sfx((BLACK - 0.2, "boing", 0.7), (BLACK, "laugh_crowd", 0.5))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[4], "epic"), (B0[6], "light"), (B0[9], "epic"), (B0[10], "dark"), (B0[13], "light"),
            (B0[14], "epic"), (B0[15], "dark"), (B0[17], "epic"), (B0[19], "dark"), (B0[23], "light")]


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
