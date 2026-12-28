"""'Beto ficou velho de tanto mentir!': in this town every lie makes you 10 years older on the spot. Beto, the
biggest liar in town, lies to his mother, his teacher, Letícia and about being scared of Alfredo... and ends up
a 90-year-old who has to retire from school.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice velho && python -m toon2d.beto_voice velho      word timings
python -m toon2d.velho --check                                          check_*.jpg
python -m toon2d.velho                                                  out.mp4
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
from . import velho_art as VA
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "velho")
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
LOOKS = VA.looks(FA.looks(AL.looks(PA.looks(dict(ES.LOOKS)))))
HOLD = dict(armR=40, elbR=95)
LIE = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80, expr="dizzy")


HANDS = dict(armL=115, elbL=55, armR=115, elbR=55, looky=0.6)              # staring at his own hands
PLEDGE = dict(armR=165, elbR=0, armL=40, elbL=-110)
AGES = ["beto", "beto_20", "beto_30", "beto_50", "beto_90"]


def build():
    f = Film(END, fps=30)
    PEOPLE = AGES + ["mae_beto", "professor", "leticia", "alfredo", "diretora", "e5", "e1", "lucas", "garota",
                     "e2", "e3", "filho"]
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

    def age(a, b, t, x, s=1.2, **kw):
        """Puff: Beto jumps 10 years, from look a to look b."""
        gone(a, t)
        put(b, t, x, **kw)
        f.effect(t - 0.05, "puf", 0.35 if s < 1 else 0.5, x=x, y=G - 450, s=s)
        f.effect(t, "sparkle", 0.6, x=x, y=G - 600, s=1.0)
        sfx((t - 0.05, "ui_pop", 0.6), (t, "grow", 0.5))

    placa = f.prop("placa", RA.placa_f("1 MENTIRA =", "+10 ANOS!"), x=-3000, y=G + 10, s=1.0, z=-200)
    cama = f.prop("cama", KA.cama_vazia, x=-3000, y=G + 40, s=0.5, z=-100)
    bag = f.prop("bag", VA.bagunca, x=-3000, y=G + 60, s=0.9, z=-50)
    esp = f.prop("esp", QA.espelho, x=-3000, y=G + 20, s=0.9, crack=0.0, z=-150)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bronco", "EU RONCO MUITO!"), ("bgal", "TENHO MEDO DE GALINHA!"),
                          ("bquarto", "ARRUMOU O QUARTO?"), ("bsim", "SIM!"), ("blicao", "FEZ A LIÇÃO?"),
                          ("bfiz", "FIZ!"), ("bgosta", "VOCÊ GOSTA DE MIM?"), ("bnao", "NÃO!"),
                          ("bbonito", "ESTOU BONITO?"), ("bhorr", "VOCÊ ESTÁ HORRÍVEL!"),
                          ("bmedo", "TEM MEDO DO ALFREDO?"), ("bnao2", "NÃO!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.8):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    RULES = []

    # ===================================================================== 1. hook: Beto ages before our eyes (L0)
    m = w(0, "mentira") - 0.05
    put("beto", 0.0, 540, expr="shock", **HANDS)
    sh(0.0, 1.5, "praca", cl(540, "beto", 1.8), cl(540, "beto", 2.0), cast=AGES)
    age("beto", "beto_30", 0.7, 540, s=0.5, expr="shock", **HANDS)
    age("beto_30", "beto_90", 1.5, 540, s=0.5, expr="cry", hold=VA.bengala, lean=10, **dict(HANDS, armR=30, elbR=40))
    sh(1.5, m, "praca", cl(540, "beto_90", 1.6), cl(540, "beto_90", 1.9), cast=AGES)
    f.shake(1.5, 0.4, 14)
    ui(pow_(0.75, m, "+10 ANOS!"))
    # ===================================================================== 2. the rule sign (L0)
    gone("beto_90", m)
    placa.at(m, 0, x=700)
    put("e5", m, 330, expr="worried", lookx=0.6)
    sh(m, B1[0], "praca", (560, G - 560, 0.9), (560, G - 560, 0.96), cast=["e5"], props=["placa"])
    ui(pow_(w(0, "envelhecer"), B1[0], "INSTANTANEAMENTE!"))
    sfx((m + 0.1, "ui_maximize", 0.4))
    RULES.append(rule(0.05, B1[0], "TODA MENTIRA FAZ A PESSOA ENVELHECER 10 ANOS"))

    # ===================================================================== 3. a town of embarrassing truths (L1)
    t = B0[1]
    m = w(1, "verdade") - 0.05
    gone("e5", t)
    put("e1", t, 540, expr="worried", blush=1, **SHRUG)
    A["e1"].talk(t + 0.2, m - 0.2)
    sh(t, m, "praca", cl(540, "e1", 1.7), cl(540, "e1", 1.9), cast=["e1"])
    bub("bronco", t + 0.2, m, 540, G - 760, side=1, s=0.8)
    gone("e1", m)
    put("e2", m, 540, expr="worried", **PLEAD)
    A["e2"].talk(m + 0.2, B1[1] - 0.3)
    sh(m, B1[1], "praca", cl(540, "e2", 1.7), cl(540, "e2", 1.9), cast=["e2"])
    bub("bgal", m + 0.2, B1[1], 540, G - 760, side=1, s=0.6)
    sfx((t + 0.4, "laugh_crowd", 0.3), (m + 0.4, "laugh_crowd", 0.3))

    # ===================================================================== Beto, the liar (L2)
    t = B0[2]
    gone("e2", t)
    put("beto", t, 540, expr="smug", **FISTS)
    sh(t, B1[2], "praca", cl(540, "beto", 1.5), cl(540, "beto", 2.0), cast=["beto"])
    f.effect(t + 0.2, "sparkle", 0.8, x=540, y=G - 700, s=1.0)
    ui(tag(t + 0.05, B1[2], "O MAIOR MENTIROSO"), pow_(w(2, "mentirosos"), B1[2], "MENTIROSO!"))
    sfx((t + 0.2, "sparkle", 0.4))

    # ===================================================================== 4. the bedroom (L3-L4)
    t = B0[3]
    m = w(3, "mãe") - 0.05
    cama.at(t, 0, x=300)
    bag.at(t, 0, x=640)
    put("beto", t, 560, expr="shock", jump=60)
    A["beto"].at(t + 0.3, 0.3, jump=0)
    sh(t, m, "quarto", (540, G - 520, 0.9), (540, G - 520, 0.95), cast=["beto"], props=["cama", "bag"])
    ui(tag(t + 0.05, m, "ATRASADO!"))
    sfx((t + 0.1, "boing", 0.5))
    put("mae_beto", m, 840, expr="angry", flip=-1, **FISTS)
    put("beto", m, 340, expr="worried", lookx=0.6)
    A["mae_beto"].talk(w(3, "perguntou"), B1[3] - 0.2)
    sh(m, B1[3], "quarto", two(560, z=1.05), push(two(560, z=1.05), 1.04), cast=["beto", "mae_beto"],
       props=["bag"])
    bub("bquarto", w(3, "perguntou"), B1[3], 620, G - 780, side=-1, s=0.75)
    t = B0[4]
    m = w(4, "repente") - 0.05
    put("beto", t, 340, expr="smug", lookx=0.6)
    sh(t, m, "quarto", two(560, z=1.05), push(two(560, z=1.05), 1.04), cast=AGES + ["mae_beto"], props=["bag"])
    bub("bsim", w(4, "sim"), m, 340, G - 820, side=1, s=0.8)
    age("beto", "beto_20", m, 340, expr="shock", **HANDS)
    put("mae_beto", m, 840, expr="shock", flip=-1, **ARMS_UP)
    sh(m, B1[4], "quarto", two(560, z=1.1), push(two(560, z=1.1), 1.05), cast=AGES + ["mae_beto"], props=["bag"])
    ui(pow_(m + 0.05, B1[4], "+10 ANOS!"))
    RULES.append(rule(m, B1[5], "O ENVELHECIMENTO ACONTECE INSTANTANEAMENTE"))

    # ===================================================================== 5. the mirror (L5)
    t = B0[5]
    gone("mae_beto", t)
    esp.at(t, 0, x=720)
    put("beto_20", t, 200, expr="shock")
    A["beto_20"].walk(t + 0.05, t + 0.7, 400, kind="run")
    A["beto_20"].at(t + 0.8, 0, expr="cry", **PLEAD)
    sh(t, B1[5], "quarto", (560, G - 560, 0.95), (560, G - 560, 1.05), cast=["beto_20"], props=["esp"])
    ui(tag(t + 0.8, B1[5], "DESESPERO!"))
    sfx((t + 0.8, "ui_error", 0.5))

    # ===================================================================== 6. school: the homework (L6-L7)
    t = B0[6]
    gone("beto_20", t)
    put("professor", t, 820, expr="angry", flip=-1, **POINT)
    put("beto_20", t, 300, expr="worried", lookx=0.6)
    for n, x in (("lucas", 70), ("garota", 1010)):
        put(n, t, x, expr="smile", lookx=0.4 if x < 540 else -0.4)
    A["professor"].talk(w(6, "professor"), B1[6] - 0.2)
    sh(t, B1[6], "classroom", two(560, z=1.0), push(two(560, z=1.0), 1.05), cast=["beto_20", "professor"])
    bub("blicao", w(6, "perguntou"), B1[6], 760, G - 820, side=-1, s=0.8)
    t = B0[7]
    m = w(7, "envelheceu") - 0.05
    put("beto_20", t, 540, expr="smug", **FISTS)
    sh(t, m, "classroom", cl(540, "beto_20", 1.6), cl(540, "beto_20", 1.8), cast=AGES)
    bub("bfiz", t + 0.3, m, 540, G - 860, side=1, s=0.9)
    age("beto_20", "beto_30", m, 540, expr="shock", **HANDS)
    sh(m, B1[7], "classroom", cl(540, "beto_30", 1.5), cl(540, "beto_30", 1.7), cast=AGES)
    ui(pow_(m + 0.05, B1[7], "+10 ANOS!"))
    f.shake(m, 0.3, 12)

    # ===================================================================== a grown man in class (L8-L9)
    t = B0[8]
    put("beto_30", t, 540, expr="worried")
    put("lucas", t, 220, expr="joy", lookx=0.6)
    put("garota", t, 860, expr="joy", lookx=-0.6)
    sh(t, B1[8], "classroom", (540, G - 560, 0.95), (540, G - 560, 1.0), cast=["beto_30", "lucas", "garota"])
    ui(tag(t + 0.05, B1[8], "UM HOMEM ADULTO!"))
    sfx((t + 0.3, "laugh_crowd", 0.5))
    t = B0[9]
    gone("lucas", t)
    gone("garota", t)
    put("beto_30", t, 540, expr="smug", **SHRUG)
    sh(t, B1[9], "classroom", cl(540, "beto_30", 1.6), cl(540, "beto_30", 1.85), cast=["beto_30"])
    f.effect(t + 0.3, "quest", 1.2, x=720, y=G - 820, s=1.0)
    ui(tag(t + 0.05, B1[9], "NÃO APRENDEU..."))
    sfx((t + 0.3, "ui_question", 0.5))

    # ===================================================================== 7. Letícia (L10-L11)
    t = B0[10]
    m = w(10, "beto") - 0.05
    gone("beto_30", t)
    put("leticia", t, 760, expr="love", flip=-1)
    put("beto_30", t, 320, expr="smile", lookx=0.6, blush=1)
    f.effect(t + 0.2, "hearts", 1.2, x=760, y=G - 800, s=0.9)
    sh(t, m, "corredor", two(560, z=1.0), push(two(560, z=1.0), 1.05), cast=["beto_30", "leticia"])
    bub("bgosta", t + 0.2, m, 740, G - 800, side=-1, s=0.75)
    put("beto_30", m, 540, expr="smug", blush=1, **FISTS)
    sh(m, B1[10], "corredor", cl(540, "beto_30", 1.6), cl(540, "beto_30", 1.8), cast=AGES)
    bub("bnao", w(10, "não") - 0.05, B1[10], 540, G - 860, side=1, s=0.9)
    RULES.append(rule(t, B1[11], "NÃO IMPORTA O TAMANHO DA MENTIRA"))
    t = B0[11]
    put("leticia", t, 780, expr="sad", flip=-1)
    put("beto_30", t, 320, expr="smug", lookx=0.6)
    sh(t, B1[11], "corredor", two(560, z=1.0), push(two(560, z=1.0), 1.05), cast=AGES + ["leticia"])
    age("beto_30", "beto_50", t + 0.25, 320, expr="shock", **HANDS)
    A["leticia"].at(t + 0.3, 0, expr="shock")
    ui(pow_(t + 0.3, B1[11], "+10 ANOS!"))

    # ===================================================================== 8. despair and a promise (L12-L13)
    t = B0[12]
    gone("leticia", t)
    put("beto_50", t, 540, expr="cry", shake=0.3, **PLEAD)
    sh(t, B1[12], "corredor", cl(540, "beto_50", 1.6), cl(540, "beto_50", 1.9), cast=["beto_50"])
    ui(tag(t + 0.05, B1[12], "JÁ É UM SENHOR!"))
    sfx((t + 0.2, "sad", 0.5))
    RULES.append(rule(t, B1[12], "NÃO EXISTE MANEIRA CONHECIDA DE RECUPERAR A IDADE PERDIDA"))
    t = B0[13]
    put("beto_50", t, 540, expr="proud", **PLEDGE)
    f.effect(t + 0.2, "rays", 1.6, x=540, y=G - 600, s=1.0)
    sh(t, B1[13], "corredor", cl(540, "beto_50", 1.5), cl(540, "beto_50", 1.7), cast=["beto_50"])
    ui(tag(t + 0.05, B1[13], "NUNCA MAIS MENTIR!"))
    sfx((t + 0.2, "ding", 0.5))

    # ===================================================================== 9. Alfredo's question (L14-L17)
    t = B0[14]
    gone("beto_50", t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    f.effect(t + 0.2, "sparkle", 1.0, x=540, y=G - 700, s=1.1)
    A["alfredo"].talk(w(14, "perguntou"), B1[14] - 0.2)
    sh(t, B1[14], "corredor", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.75), cast=["alfredo"])
    bub("bbonito", w(14, "perguntou"), B1[14], 540, G - 880, side=1, s=0.85)
    sfx((t + 0.2, "sparkle", 0.4))
    t = B0[15]
    gone("alfredo", t)
    put("beto_50", t, 540, expr="worried", lookx=0.3)
    sh(t, B1[15], "corredor", cl(540, "beto_50", 1.9), cl(540, "beto_50", 2.3), cast=["beto_50"])
    ui(NA.suspense(t, B1[15]))
    t = B0[16]
    put("beto_50", t, 320, expr="angry", lookx=0.6, **POINT)
    put("alfredo", t, 780, expr="shock", flip=-1)
    A["beto_50"].talk(t + 0.1, B1[16] - 0.2)
    sh(t, B1[16], "corredor", two(560, z=1.0), push(two(560, z=1.0), 1.06), cast=["beto_50", "alfredo"])
    bub("bhorr", t + 0.1, B1[16], 520, G - 830, side=1, s=0.75)
    f.shake(t + 0.2, 0.4, 16)
    sfx((t + 0.2, "punch_light", 0.5))
    t = B0[17]
    gone("alfredo", t)
    put("beto_50", t, 540, expr="shock", **HANDS)
    A["beto_50"].at(w(17, "não") + 0.1, 0.3, expr="joy")
    sh(t, B1[17], "corredor", cl(540, "beto_50", 1.6), cl(540, "beto_50", 1.8), cast=["beto_50"])
    ui(tag(w(17, "não"), B1[17], "NÃO ENVELHECEU!"))
    f.effect(w(17, "não"), "sparkle", 0.8, x=540, y=G - 700, s=1.0)
    sfx((w(17, "não"), "ui_confirm", 0.5))
    RULES.append(rule(t, B1[18], "FALAR A VERDADE NÃO CAUSA ENVELHECIMENTO"))

    # ===================================================================== 10. the most popular boy (L18)
    t = B0[18]
    m = w(18, "perceber") - 0.05
    put("beto_50", t, 540, expr="happy", **ARMS_UP)
    sh(t, m, "corredor", cl(540, "beto_50", 1.6), cl(540, "beto_50", 1.75), cast=["beto_50"])
    sfx((t + 0.2, "rise", 0.4))
    put("beto_50", m, 540, expr="shock", shake=0.4)
    sh(m, w(18, "ofender") - 0.05, "corredor", cl(540, "beto_50", 1.9), cl(540, "beto_50", 2.2), cast=["beto_50"])
    sfx((m + 0.1, "ui_error", 0.5))
    m = w(18, "ofender") - 0.05
    gone("beto_50", m)
    put("alfredo", m, 540, expr="angry", **FISTS)
    for n, x in (("garota", 230), ("e3", 850), ("filho", 380)):
        put(n, m, x, expr="angry", lookx=0.4 if x < 540 else -0.4)
    sh(m, B1[18], "corredor", (540, G - 560, 0.95), (540, G - 560, 1.02), cast=["garota", "filho", "e3", "alfredo"])
    ui(tag(m + 0.05, B1[18], "O MAIS POPULAR!"))

    # ===================================================================== 11. the chase (L19-L20)
    t = B0[19]
    for n in ("garota", "e3", "filho"):
        gone(n, t)
    put("beto_50", t, 380, expr="shock")
    A["beto_50"].walk(t + 0.05, B1[19], 1150, kind="run")
    put("alfredo", t, -200, expr="angry", **FISTS)
    A["alfredo"].walk(t + 0.3, B1[19], 820, kind="run")
    sh(t, B1[19], "corredor", (540, G - 560, 0.9), (760, G - 560, 0.9), cast=["beto_50", "alfredo"])
    f.effect(t + 0.2, "speed", B1[19] - t - 0.2, x=540, y=G - 800, s=1.0)
    ui(pow_(w(19, "furioso"), B1[19], "FURIOSO!"))
    steps(t + 0.1, B1[19], 0.14, 0.35)
    t = B0[20]
    m = w(20, "quando") - 0.05
    put("beto_50", t, -100, expr="shock")
    A["beto_50"].walk(t, m, 1000, kind="run")
    put("alfredo", t, -600, expr="angry", **FISTS)
    A["alfredo"].walk(t + 0.2, m, 600, kind="run")
    sh(t, m, "escola", (480, G - 560, 0.9), (680, G - 560, 0.9), cast=["beto_50", "alfredo"])
    steps(t, m, 0.14, 0.35)
    gone("alfredo", m)
    put("e3", m, 800, expr="smug", flip=-1)
    put("beto_50", m, 320, expr="worried", lookx=0.6, shake=0.3)
    A["e3"].talk(w(20, "perguntaram"), B1[20] - 0.2)
    sh(m, B1[20], "escola", two(560, z=1.0), push(two(560, z=1.0), 1.05), cast=["beto_50", "e3"])
    bub("bmedo", w(20, "perguntaram"), B1[20], 620, G - 830, side=-1, s=0.75)

    # ===================================================================== 12. the new lie (L21-L22)
    t = B0[21]
    gone("e3", t)
    put("beto_50", t, 540, expr="smug", shake=0.5, **FISTS)
    sh(t, B1[21], "escola", cl(540, "beto_50", 1.7), cl(540, "beto_50", 1.9), cast=AGES)
    bub("bnao2", t + 0.05, B1[21] + 0.3, 540, G - 860, side=1, s=0.95)
    t = B0[22]
    age("beto_50", "beto_90", t + 0.15, 540, expr="cry", hold=VA.bengala, lean=12, **dict(HANDS, armR=30, elbR=40))
    sh(t, B1[22], "escola", cl(540, "beto_90", 1.6), cl(540, "beto_90", 1.8), cast=AGES)
    ui(pow_(t + 0.2, B1[22], "+10 ANOS!"))
    f.shake(t + 0.15, 0.4, 14)

    # ===================================================================== 13. retirement (L23)
    t = B0[23]
    m = w(23, "precisou") - 0.05
    put("beto_90", t, 200, expr="sad", hold=VA.bengala, lean=12, armR=30, elbR=40)
    A["beto_90"].walk(t + 0.1, m, 520)
    sh(t, m, "escola", (540, G - 520, 0.95), (560, G - 520, 1.0), cast=["beto_90"])
    ui(tag(w(23, "90"), m, "90 ANOS!"))
    steps(t + 0.1, m, 0.5, 0.25)
    put("diretora", m, 820, expr="smile", flip=-1, **POINT)
    put("beto_90", w(23, "aposentar"), 360, expr="sad", hold=VA.certificado, lean=8, lookx=0.6, **HOLD)
    put("beto_90", m, 360, expr="sad", hold=VA.bengala, lean=12, armR=30, elbR=40, lookx=0.6)
    sh(m, B1[23], "escola", two(580, z=1.0), push(two(580, z=1.0), 1.05), cast=["beto_90", "diretora"])
    sfx((w(23, "aposentar"), "ui_confirm", 0.5))
    mid = (B1[23] + END) / 2
    gone("diretora", B1[23])
    put("beto_90", B1[23], 440, expr="sad", hold=VA.certificado, lean=8, **HOLD)
    sh(B1[23], mid, "escola", cl(540, "beto_90", 1.8), cl(540, "beto_90", 2.0), cast=["beto_90"])
    sh(mid, END, "escola", cl(540, "beto_90", 2.1), cl(540, "beto_90", 2.3), cast=["beto_90"])
    ui(pow_(w(23, "aposentar"), END + 1, "APOSENTADO!"))
    sfx((B1[23], "sad", 0.6), (B1[23] + 0.3, "laugh_crowd", 0.3))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "epic"), (B0[1], "light"), (B0[6], "light"), (B0[10], "soft"), (B0[12], "dark"),
            (B0[14], "light"), (B0[19], "epic"), (B0[23], "soft")]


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
