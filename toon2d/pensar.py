"""'Beto descobriu que todo mundo conseguia ouvir seus pensamentos!': in a town where everyone hears everyone's
thoughts, Beto's thoughts get him in trouble with mom, his class, his friends and strangers, until he meets the one
man who seems not to hear him... who turns out to hear everything better than anyone.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice pensar && python -m toon2d.beto_voice pensar    word timings
python -m toon2d.pensar --check                                         check_*.jpg
python -m toon2d.pensar                                                 out.mp4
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
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401  (registers quest fx)
from . import telao as TL
from . import amor_art as AA
from . import sonho_art as SN
from . import nome_art as NA
from . import pensar_art as PR
from .engine import Film, render
from .gfx import fill
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, THINK, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "pensar")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 1.5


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
LOOKS = PR.looks(ES.LOOKS)
CROWD = ["homem", "e5", "e7", "e3", "e1", "professora"]
HOLD = dict(armR=40, elbR=95)                                          # something held up in front


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "mae_beto", "lucas", "leticia", "misterioso"] + CROWD
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet, mae, hom = A["beto"], A["mae_beto"], A["misterioso"]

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

    def two(x, y=G, z=1.1):
        return x, y - 360, z

    def steps(t0, t1, gap=0.12, g=0.4, kind="step_concrete"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def gone(p, t):
        p.at(t, 0, x=-3000)

    # ------------------------------------------------------------------ thoughts, hearing, balloons
    THOUGHTS = dict(fome="QUE FOME!", dez="VOU TIRAR 10!", eca="ECA! COMIDA|HORRÍVEL!",
                    ouviu="ELA OUVIU|MEU PENSAMENTO?!", coinc="DEVE SER|COINCIDÊNCIA...", prova="TOMARA QUE|NÃO TENHA PROVA",
                    sil="SILÊNCIO...|SILÊNCIO...", banana="NÃO PENSA|EM BANANA!", danca="BANANA|DANÇANDO!",
                    pato="PATO DE|CUECA!", chule="O LUCAS|TEM CHULÉ!", ronca="A LETÍCIA|RONCA NA AULA!",
                    aqui="AQUI NINGUÉM|ME OUVE...", tomara="TOMARA QUE|NINGUÉM OUÇA", boas="SÓ COISAS|BOAS!",
                    lindo="VOCÊ É O SER|MAIS LINDO|DO UNIVERSO!", poste="QUE POSTE|MARAVILHOSO!", oi="OI, MOÇO!|EU SOU O BETO!",
                    normal="FINALMENTE|ALGUÉM NORMAL!")
    TH = {k: f.prop("th_" + k, PR.pensa(v), x=-3000, y=G - 900, s=0.72, a=0.0, side=1.0, z=980)
          for k, v in THOUGHTS.items()}

    def think(key, t0, t1, x, y, side=1, s=0.72):
        p = TH[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.3, "back", a=1.0)
        p.at(t1 - 0.15, 0.15, a=0.0)
        p.at(t1, 0, x=-3000)
        sfx((t0, "ui_pop", 0.4))
        return "th_" + key

    EARS = [f.prop("ear%d" % k, PR.ouvindo, x=-3000, y=G - 450, s=1.0, ph=0.0, a=1.0, z=970) for k in range(4)]
    for e_ in EARS:
        e_.at(0, END, "lin", ph=END)

    def ears(t0, t1, spots, s=1.0):
        """Hearing rings beside each listener's head: spots = [(x, n, y, side)]."""
        out = []
        for k, (x, n, y, sd) in enumerate(spots):
            EARS[k].at(t0, 0, x=x + sd * 75, y=y - 420 * H[n], s=s * sd)
            EARS[k].at(t1, 0, x=-3000)
            out.append("ear%d" % k)
        return out

    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bfaz", "FAZ VOCÊ MESMO!"), ("bbeto", "BETO!!"), ("bhaha", "HAHAHA!"),
                          ("bverdade", "SÓ EU OUÇO DE VERDADE!"), ("b1", "A COMIDA ESTÁ HORRÍVEL!"),
                          ("b2", "PATO DE CUECA!"), ("b3", "O LUCAS TEM CHULÉ!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.55):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)
        return key

    cama = f.prop("cama", TL.bed_beto, x=-3000, y=G + 40, s=0.8, ph=0.0, talk=1.0, teddy=1.0, bub=0.0, z=0)
    cama.at(0, END, "lin", ph=END)

    def prato_mao(c, x, y):
        PR.prato(c, x + 20, y - 10, s=0.55)

    RULES = []
    TOP = G - 690                                                           # cloud height over a medium shot

    # ===================================================================== 1. the town of thoughts (L0)
    t = 0.0                                                                  # hook: thoughts pop, others hear
    put("homem", t, 330, expr="happy", lookx=0.4)
    put("e5", t, 880, expr="neutral", flip=-1)
    A["e5"].walk(0.0, 0.8, 760)
    A["e5"].at(0.9, 0.25, "back", expr="joy", jump=40, lookx=-0.7)
    A["e5"].at(1.2, 0.2, jump=0)
    sh(t, w(0, "ouvir") - 0.05, "praca", two(540), push(two(540), 1.08), cast=["homem", "e5"],
       props=[think("fome", 0.15, w(0, "ouvir") - 0.05, 330, TOP)] + ears(0.6, w(0, "ouvir") - 0.05,
                                                                             [(760, "e5", G, 1)]), e="out")
    sfx((0.9, "laugh_crowd", 0.3), (0.05, "whoosh", 0.5))
    t = w(0, "ouvir") - 0.05
    put("leticia", t, 330, expr="proud", lookx=0.3)
    put("lucas", t, 760, expr="happy", flip=-1, lookx=-0.6, **dict(POINT, armR=150))
    sh(t, B1[0], "praca", two(540), push(two(540), 1.06), cast=["leticia", "lucas"],
       props=[think("dez", t + 0.1, B1[0], 330, TOP)] + ears(t + 0.3, B1[0], [(760, "lucas", G, 1)]))
    RULES.append(rule(0.05, B1[0], "TODAS AS PESSOAS CONSEGUEM OUVIR OS PENSAMENTOS DAS OUTRAS"))

    # ===================================================================== 2. Beto wakes up, breakfast (L1)
    t = B0[1]
    cama.at(t, 0, x=560)
    sh(t, w(1, "normalmente") - 0.05, "room", (560, G - 280, 1.4), (560, G - 280, 1.5), cast=[], props=["cama"])
    gone(cama, w(1, "normalmente") - 0.05)
    t = w(1, "normalmente") - 0.05
    put("mae_beto", t, 780, expr="smile", flip=-1, lookx=-0.5, hold=prato_mao, **HOLD)
    put("beto", t, 60, expr="happy")
    bet.walk(t, t + 1.0, 360)
    sh(t, B1[1], "kitchen", (540, G - 430, 1.05), (540, G - 430, 1.1), cast=["beto", "mae_beto"])
    steps(t, t + 1.0, 0.25, 0.3)
    RULES.append(rule(B0[1] + 0.05, B1[1], "A HABILIDADE FUNCIONA QUANDO ALGUÉM ESTÁ PRÓXIMO"))

    # ===================================================================== 3. the first thought (L2 - L4)
    t = B0[2]
    put("beto", t, 540, expr="neutral", looky=0.5, hold=prato_mao, **HOLD)
    bet.at(w(2, "comida"), 0.3, expr="worried", lean=-6)
    sh(t, w(2, "pensou") - 0.05, "kitchen", (600, G - 520, 1.9), (600, G - 520, 2.0), cast=["beto"])
    t = w(2, "pensou") - 0.05
    put("beto", t, 540, expr="worried", lean=-6, hold=prato_mao, **HOLD)
    sh(t, B1[2], "kitchen", two(540), push(two(540), 1.06), cast=["beto"],
       props=[think("eca", t + 0.1, B1[2], 540, TOP)])
    sfx((w(2, "horrível"), "ui_question", 0.3))
    t = B0[3]                                                                # mom heard it
    put("mae_beto", t, 540, expr="neutral", lookx=-0.3)
    mae.at(w(3, "respondeu") - 0.2, 0.3, "back", expr="angry", lookx=0.3, **FISTS)
    sh(t, B1[3], "kitchen", cl(540, "mae_beto", 1.9), push(cl(540, "mae_beto", 1.9), 1.06), cast=["mae_beto"],
       props=ears(t, B1[3], [(540, "mae_beto", G, 1)], s=1.3))
    sfx((w(3, "respondeu") - 0.2, "ui_error", 0.4))
    t = B0[4]
    put("mae_beto", t, 640, expr="angry", flip=-1, **POINT)
    put("beto", t, 330, expr="shock", lookx=0.5)
    mae.talk(t + 0.05, B1[4] - 0.1)
    sh(t, B1[4], "kitchen", two(500), push(two(500), 1.06), cast=["beto", "mae_beto"],
       props=[bub("bfaz", t + 0.1, B1[4], 640, G - 800, side=-1)])
    RULES.append(rule(B0[2] + 0.05, B1[4], "NÃO É NECESSÁRIO FALAR EM VOZ ALTA PARA SER OUVIDO"))

    # ===================================================================== 4. the discovery (L5 - L7)
    t = B0[5]
    put("beto", t, 540, expr="shock")
    bet.at(t + 0.1, 0.25, "back", jump=90, **ARMS_UP)
    bet.at(t + 0.5, 0.3, jump=0)
    f.shake(t + 0.1, 0.3, 12)
    sh(t, B1[5], "kitchen", cl(540, z=2.0), push(cl(540, z=2.0), 1.08), cast=["beto"])
    ui(pow_(w(5, "assustado"), B1[5], "O QUÊ?!"))
    sfx((t + 0.1, "boing", 0.6))
    t = B0[6]
    put("beto", t, 540, expr="shock", armL=150, elbL=120, armR=150, elbR=120)
    sh(t, w(6, "exatamente") - 0.05, "kitchen", two(540), push(two(540), 1.06), cast=["beto"],
       props=[think("ouviu", t + 0.1, w(6, "exatamente") - 0.05, 540, TOP)])
    t = w(6, "exatamente") - 0.05                                            # she nods: yes, I heard
    put("mae_beto", t, 540, expr="smug")
    for k in range(3):
        mae.at(t + 0.2 + k * 0.5, 0.2, looky=0.4)
        mae.at(t + 0.45 + k * 0.5, 0.2, looky=-0.2)
    sh(t, B1[6], "kitchen", cl(540, "mae_beto", 2.0), push(cl(540, "mae_beto", 2.0), 1.06), cast=["mae_beto"],
       props=ears(t, B1[6], [(540, "mae_beto", G, 1)], s=1.3))
    t = B0[7]
    put("beto", t, 540, expr="smile", **SHRUG)
    sh(t, B1[7], "kitchen", two(540), push(two(540), 1.06), cast=["beto"],
       props=[think("coinc", t + 0.1, B1[7], 540, TOP)])
    sfx((t + 0.2, "whoosh", 0.3))

    # ===================================================================== 5. at school (L8)
    t = B0[8]
    put("beto", t, 60, expr="happy")
    bet.walk(t, w(8, "descobriu") - 0.05, 520)
    sh(t, w(8, "descobriu") - 0.05, "escola", (500, G - 430, 1.0), (560, G - 430, 1.05), cast=["beto"])
    steps(t, w(8, "descobriu") - 0.1, 0.25, 0.3)
    t = w(8, "descobriu") - 0.05
    m = (t + B1[8]) / 2
    put("beto", t, 540, expr="worried")
    sh(t, m, "sala", two(540), push(two(540), 1.06), cast=["beto"], props=[think("prova", t + 0.1, m, 540, TOP)])
    CLASS = [("lucas", 180), ("leticia", 420), ("e3", 660), ("e1", 900)]
    for n, x in CLASS:
        put(n, m, x, y=G + 20, expr="joy", lookx=0.4 if x < 540 else -0.4, flip=1 if x < 540 else -1)
        A[n].at(m + 0.2, 0.2, jump=30)
        A[n].at(m + 0.4, 0.2, jump=0)
    sh(m, B1[8], "sala", (540, G - 430, 1.0), (540, G - 430, 1.06), cast=[n for n, _ in CLASS],
       props=ears(m, B1[8], [(x, n, G + 20, 1 if x < 540 else -1) for n, x in CLASS], s=0.8) +
       [bub("bhaha", m + 0.2, B1[8], 540, G - 860)])
    sfx((m + 0.2, "laugh_crowd", 0.5))

    # ===================================================================== 6. uncontrollable thoughts (L9, L10)
    t = B0[9]
    put("beto", t, 540, expr="effort", squash=0.95, armL=40, elbL=100, armR=40, elbR=100)
    sh(t, B1[9], "sala", two(540), push(two(540), 1.06), cast=["beto"], props=[think("sil", t + 0.1, B1[9], 540, TOP)])
    RULES.append(rule(B0[9] + 0.05, B1[9],
                      "TENTAR FICAR EM SILÊNCIO NÃO IMPEDE QUE OS PENSAMENTOS SEJAM ESCUTADOS"))
    T = [B0[10], w(10, "mente") - 0.05, w(10, "absurdas") - 0.05, B1[10]]
    for k, key in enumerate(["banana", "danca", "pato"]):
        put("beto", T[k], 540, expr=("effort", "shock", "dizzy")[k], lean=(0, 8, -8)[k],
            **(dict(armL=150, elbL=120, armR=150, elbR=120) if k else {}))
        sh(T[k], T[k + 1], "sala", two(540, z=1.15), push(two(540, z=1.15), 1.08), cast=["beto"],
           props=[think(key, T[k] + 0.05, T[k + 1], 540, TOP)])
    f.effect(T[2], "stars", T[3] - T[2], x=540, y=G - 600, s=1.0)
    RULES.append(rule(B0[10] + 0.05, B1[10], "BETO NÃO CONSEGUE CONTROLAR COMPLETAMENTE AQUILO QUE PENSA"))

    # ===================================================================== 7. friends furious (L11, L12)
    t = B0[11]
    m = w(11, "constrangedoras") - 0.05
    put("beto", t, 330, expr="worried", lookx=0.5)
    put("lucas", t, 760, expr="neutral", flip=-1, lookx=-0.5)
    sh(t, m, "sala", two(540), push(two(540), 1.06), cast=["beto", "lucas"],
       props=[think("chule", t + 0.1, m, 330, TOP)] + ears(t + 0.4, m, [(760, "lucas", G, -1)]))
    A["lucas"].at(t + 0.8, 0.3, expr="angry")
    put("beto", m, 330, expr="worried", lookx=0.5)
    put("leticia", m, 760, expr="neutral", flip=-1, lookx=-0.5)
    A["leticia"].at(m + 0.6, 0.3, expr="angry")
    sh(m, B1[11], "sala", two(540), push(two(540), 1.06), cast=["beto", "leticia"],
       props=[think("ronca", m + 0.05, B1[11], 330, TOP)] + ears(m + 0.3, B1[11], [(760, "leticia", G, -1)]))
    t = B0[12]
    for n, x in [("lucas", 300), ("leticia", 540), ("e3", 780)]:
        put(n, t, x, expr="angry", **FISTS)
        A[n].at(t + 0.2, 0.15, jump=40)
        A[n].at(t + 0.4, 0.15, jump=0)
    A["lucas"].talk(t + 0.1, B1[12] - 0.1)
    sh(t, B1[12], "sala", (540, G - 430, 1.05), (540, G - 430, 1.12), cast=["lucas", "leticia", "e3"],
       props=[bub("bbeto", t + 0.1, B1[12], 540, G - 880, s=0.7)])
    sfx((t + 0.1, "ui_error", 0.5), (w(12, "revoltados"), "boom", 0.4))
    RULES.append(rule(B0[11] + 0.05, B1[12],
                      "AS PESSOAS CONSEGUEM OUVIR PENSAMENTOS CONSTRANGEDORES E OPINIÕES PESSOAIS"))

    # ===================================================================== 8. running away (L13)
    t = B0[13]
    m = w(13, "lugar") - 0.05
    put("beto", t, 200, expr="shock", lean=15)
    bet.walk(t, m, 1100, kind="run")
    f.effect(t, "speed", m - t, x=540, y=G - 300, s=1.0)
    sh(t, m, "escola", (560, G - 430, 1.0), (700, G - 430, 1.05), cast=["beto"])
    steps(t, m, 0.09, 0.45)
    sfx((t, "whoosh", 0.6))
    put("beto", m, 540, y=G + 40, expr="worried", squash=0.85, looky=0.2)
    sh(m, B1[13], "bairro", two(540, z=1.2), push(two(540, z=1.2), 1.06), cast=["beto"],
       props=[think("aqui", m + 0.1, B1[13], 540, TOP + 60)])

    # ===================================================================== 9. not even strangers (L14)
    t = B0[14]
    m = w(14, "conseguiam") - 0.05
    put("beto", t, 540, expr="worried", lookx=0.3)
    sh(t, m, "street", two(540), push(two(540), 1.06), cast=["beto"], props=[think("tomara", t + 0.1, m, 540, TOP)])
    STR = [("homem", 200), ("e5", 420), ("e7", 880)]
    put("beto", m, 680, expr="shock", flip=-1)
    for n, x in STR:
        put(n, m, x, y=G + (40 if n == "e5" else 0), expr="joy", flip=1 if x < 680 else -1,
            lookx=0.6 if x < 680 else -0.6, **POINT)
    sh(m, B1[14], "street", (540, G - 430, 1.05), (540, G - 430, 1.1), cast=["beto"] + [n for n, _ in STR],
       props=ears(m, B1[14], [(x, n, G + (40 if n == "e5" else 0), 1 if x < 680 else -1) for n, x in STR], s=0.8))
    sfx((m + 0.1, "laugh_crowd", 0.5))

    # ===================================================================== 10. the perfect plan (L15, L16)
    t = B0[15]
    put("beto", t, 540, expr="neutral", looky=-0.3, **THINK)
    bet.at(w(15, "ideia") - 0.1, 0.25, "back", expr="joy", **dict(POINT, armR=170))
    f.effect(w(15, "ideia"), "shine", B1[15] - w(15, "ideia") + 0.2, x=640, y=G - 760, s=1.0)
    sh(t, B1[15], "street", cl(540, z=2.0), push(cl(540, z=2.0), 1.06), cast=["beto"])
    sfx((w(15, "ideia"), "ding", 0.6))
    t = B0[16]
    put("beto", t, 540, expr="joy", **ARMS_UP)
    f.effect(w(16, "boas"), "hearts", 1.6, x=540, y=G - 600, s=1.0)
    sh(t, B1[16], "street", two(540), push(two(540), 1.06), cast=["beto"],
       props=[think("boas", t + 0.1, B1[16], 540, TOP)])

    # ===================================================================== 11. suspicious (L17)
    t = B0[17]
    m1, m2 = w(17, "positivas") - 0.05, w(17, "começaram") - 0.05
    put("beto", t, 330, expr="joy", lookx=0.5, **ARMS_UP)
    put("e5", t, 760, expr="neutral", flip=-1, lookx=-0.5)
    sh(t, m1, "praca", two(540), push(two(540), 1.06), cast=["beto", "e5"],
       props=[think("lindo", t + 0.1, m1, 330, TOP, s=0.7)] + ears(t + 0.3, m1, [(760, "e5", G, -1)]))
    put("beto", m1, 380, expr="joy", lookx=0.6, armL=75, elbL=70, armR=75, elbR=70)
    sh(m1, m2, "praca", two(540), push(two(540), 1.06), cast=["beto"],
       props=[think("poste", m1 + 0.05, m2, 380, TOP)])
    SUS = [("homem", 230), ("e5", 540), ("e7", 850)]
    for n, x in SUS:
        put(n, m2, x, expr="smug", flip=1 if x < 540 else -1, **THINK)
    for n, x in SUS:
        f.effect(m2 + 0.1, "quest", B1[17] - m2, x=x, y=G - 560 * H[n], s=0.7)
    sh(m2, B1[17], "praca", (540, G - 430, 1.05), (540, G - 430, 1.1), cast=[n for n, _ in SUS])
    sfx((m2 + 0.1, "ui_question", 0.5))

    # ===================================================================== 12. the different man (L18)
    t = B0[18]
    m = w(18, "homem") - 0.05
    put("misterioso", t, 540, expr="neutral")
    ui(NA.suspense(t, B1[19], 120))
    sh(t, m, "street_dusk", (540, G - 430, 1.0), (540, G - 430, 1.12), cast=["misterioso"])
    sfx((t + 0.1, "whoosh", 0.4))
    put("beto", m, 330, expr="smile", lookx=0.5, **dict(POINT, armR=150))
    put("misterioso", m, 760, expr="neutral", flip=-1)
    sh(m, B1[18], "street_dusk", two(540), push(two(540), 1.06), cast=["beto", "misterioso"],
       props=[think("oi", m + 0.1, B1[18], 330, TOP)])

    # ===================================================================== 13. finally someone normal (L19 - L21)
    t = B0[19]
    put("beto", t, 540, expr="joy", **ARMS_UP)
    bet.at(t + 0.3, 0.25, jump=80)
    bet.at(t + 0.6, 0.25, jump=0)
    bet.at(t + 1.2, 0.25, jump=80)
    bet.at(t + 1.5, 0.25, jump=0)
    f.effect(w(19, "alguém"), "confetti", 1.6, x=540, y=G - 900, s=1.1)
    sh(t, B1[19], "street_dusk", two(540), push(two(540), 1.06), cast=["beto"])
    sfx((w(19, "alguém"), "ui_confirm", 0.5), (t + 0.3, "boing", 0.3))
    t = B0[20]
    put("beto", t, 330, expr="joy", lookx=0.5, **ARMS_UP)
    put("misterioso", t, 760, expr="neutral", flip=-1)
    sh(t, B1[20], "street_dusk", two(540), push(two(540), 1.06), cast=["beto", "misterioso"])
    t = B0[21]
    put("beto", t, 330, expr="joy", lookx=0.5, armL=75, elbL=70, armR=75, elbR=70)
    put("misterioso", t, 760, expr="neutral", flip=-1)
    sh(t, B1[21], "street_dusk", two(540), push(two(540), 1.06), cast=["beto", "misterioso"],
       props=[think("normal", t + 0.05, B1[21], 330, TOP)])

    # ===================================================================== 14. the big reveal (L22, L23)
    t = B0[22]
    put("misterioso", t, 540, expr="neutral")
    hom.at(w(22, "respondeu") - 0.1, 0.6, expr="smug")
    sh(t, B1[22], "street_dusk", cl(540, "misterioso", 2.0), push(cl(540, "misterioso", 2.2), 1.06),
       cast=["misterioso"])
    sfx((w(22, "respondeu"), "rise", 0.5))
    t = B0[23]
    m = w(23, "ouvir") - 0.05
    put("misterioso", t, 540, expr="smug")
    hom.talk(t + 0.05, B1[23] - 0.1)
    f.effect(t + 0.1, "mind", B1[23] - t, x=540, y=G - 420 * H["misterioso"], s=0.7)
    sh(t, m, "street_dusk", cl(540, "misterioso", 2.1), push(cl(540, "misterioso", 2.3), 1.06), cast=["misterioso"])
    sfx((t + 0.1, "zap", 0.4))
    put("beto", m, 330, expr="shock", lookx=0.5, squash=0.92)
    put("misterioso", m, 760, expr="smug", flip=-1)
    sh(m, B1[23], "street_dusk", two(540), push(two(540), 1.06), cast=["beto", "misterioso"],
       props=[bub("bverdade", m + 0.05, B1[23], 560, G - 880, side=-1, s=0.68)])
    f.shake(m + 0.1, 0.3, 10)
    sfx((m + 0.1, "boom", 0.4))
    RULES.append(rule(B0[23] + 0.05, m,
                      "EXISTE UMA PESSOA CAPAZ DE OUVIR OS PENSAMENTOS DE MANEIRA AINDA MAIS INTENSA"))

    # ===================================================================== 15. the worst listener (L24)
    t = B0[24]
    T = [t, w(24, "tinha") - 0.05, w(24, "encontrar") - 0.05, w(24, "pior") - 0.05]
    for k, key in enumerate(["b1", "b2", "b3"]):
        put("misterioso", T[k], 720, expr="joy", flip=-1, **dict(POINT, armR=150))
        put("beto", T[k], 300, expr="shock", lookx=0.5, **ARMS_UP)
        hom.talk(T[k] + 0.05, T[k + 1] - 0.1)
        bet.at(T[k] + 0.1, 0.2, jump=30)
        bet.at(T[k] + 0.3, 0.2, jump=0)
        sh(T[k], T[k + 1], "street_dusk", two(520), push(two(520), 1.06), cast=["beto", "misterioso"],
           props=[bub(key, T[k] + 0.05, T[k + 1], 560, G - 880, side=-1, s=0.72)])
        sfx((T[k] + 0.05, "laugh_crowd", 0.3))
    t = T[3]                                                                 # Beto in despair
    put("beto", t, 540, expr="cry", armL=150, elbL=120, armR=150, elbR=120)
    bet.at(t + 0.2, 0.2, shake=0.6)
    f.effect(t + 0.1, "sweat", END - t, x=620, y=G - 620, s=0.9)
    sh(t, END, "street_dusk", cl(540, z=2.1), push(cl(540, z=2.3), 1.04), cast=["beto"])
    ui(pow_(w(24, "pior") + 0.2, END + 1, "SOCORRO!"))
    sfx((w(24, "pior"), "boing", 0.6), (BLACK, "laugh_crowd", 0.5), (BLACK + 0.3, "fiiiu", 0.4))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[2], "light"), (B0[10], "epic"), (B0[15], "light"), (B0[18], "dark"), (B0[24], "light")]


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
