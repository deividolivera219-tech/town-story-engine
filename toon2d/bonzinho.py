"""'Nessa cidade, os garotos bonzinhos só namoravam garotas confusas!': the nicer the boy, the more confused his
girlfriend. Romantic Beto can't get an answer from Letícia while indifferent Alfredo gets every girl; Beto stops
being nice, Letícia finally chases him... and is still confused. Narration: ElevenLabs "Will - Deep, Smooth and
Affectionate".

python -m toon2d.nariz_voice bonzinho && python -m toon2d.beto_voice bonzinho      word timings
python -m toon2d.bonzinho --check                                              check_*.jpg
python -m toon2d.bonzinho                                                      out.mp4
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
from . import bonzinho_art as BA
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "bonzinho")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 4.0                                                  # stay under 2:02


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




def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "leticia", "alfredo", "e1", "e2", "e3", "e4", "e8", "cantora", "filha", "lucas"]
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
           for k_, t_ in [("bacc", "ACEITO... NÃO...|TALVEZ?"), ("bnsei", "NÃO SEI..."), ("bnsei2", "SERÁ?"),
                          ("bamo", "TE AMO!"), ("btempo", "PRECISO DE|UM TEMPO..."),
                          ("bjunto", "A GENTE AINDA|ESTÁ JUNTO?"), ("bobg", "OBRIGADA!"), ("bpq", "O QUE EU|FIZ DE ERRADO?"),
                          ("bexp", "NÃO SEI|EXPLICAR..."), ("bchega", "CHEGA DE SER|BONZINHO!"),
                          ("bbeto", "BETO, ME|ESPERA!"), ("bnamora", "QUER NAMORAR|COMIGO?"),
                          ("bconf", "ESTOU|CONFUSA!"), ("bmais", "O QUE MAIS EU|PRECISO FAZER?!"),
                          ("bgosto", "EU GOSTO DE VOCÊ,|MAS NÃO SEI SE|QUERO VOCÊ!"),
                          ("bentender", "VOCÊ AINDA ESTÁ|TENTANDO ENTENDER|AS MULHERES?"),
                          ("blindo", "ALFREDO!"), ("bzzz", "TANTO FAZ...")]}

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    sup = f.prop("sup", BA.surpresa, x=-3000, y=G + 10, s=1.0, ph=0.0, z=-300)
    sup.at(0, 0, ph=0.0)
    sup.at(END, END, "lin", ph=END)
    RULES = []

    # ===================================================================== 1. hook: flowers, she can't decide (L0)
    m1 = w(0, "quanto") - 0.1
    m2 = w(0, "um") - 0.1
    m3 = w(0, "confusa") - 0.1
    put("beto", 0.0, 330, expr="love", lookx=0.6, hold=BA.buque, **dict(HOLD, squash=0.85, lean=8))
    put("leticia", 0.0, 760, expr="worried", flip=-1)
    for j in range(4):                                                    # reaches for the flowers, pulls back
        A["leticia"].at(0.3 + j * 0.6, 0.25, armR=70, elbR=10)
        A["leticia"].at(0.6 + j * 0.6, 0.25, armR=10, elbR=10)
    f.effect(0.2, "quest", m1 - 0.2, x=760, y=G - 950, s=1.0)
    sfx((0.2, "boing", 0.5), (0.8, "ui_question", 0.5))
    sh(0.0, m1, "praca", two(540, z=1.0), push(two(540, z=1.0), 1.08), cast=PEOPLE)
    bub("bacc", 0.4, m1, 700, 640, side=-1)
    put("leticia", m1, 540, expr="dizzy")
    A["leticia"].at(m1 + 0.2, 0.3, tilt=8)
    A["leticia"].at(m1 + 0.5, 0.3, tilt=-8)
    f.effect(m1, "quest", m2 - m1, x=540, y=G - 900, s=1.2)
    sh(m1, m2, "praca", cl(540, "leticia", 1.7), cl(540, "leticia", 1.9), cast=["leticia"])
    ui(pow_(m1 + 0.1, m2, "CONFUSA!"))
    clear(m2)
    put("e2", m2, 200, expr="love", lookx=0.6, hold=BA.presente, **HOLD)
    put("e1", m2, 430, expr="worried", flip=-1, **SHRUG)
    put("e3", m2, 680, expr="love", lookx=0.6, hold=BA.buque, **HOLD)
    put("e8", m2, 900, expr="dizzy", flip=-1)
    f.effect(m2 + 0.2, "quest", m3 - m2, x=430, y=G - 880, s=0.8)
    f.effect(m2 + 0.5, "quest", m3 - m2 - 0.3, x=900, y=G - 880, s=0.8)
    sh(m2, m3, "garden", two(550, z=0.92), cast=PEOPLE)
    clear(m3)
    put("beto", m3, 540, expr="love", hold=BA.buque, **HOLD)
    f.effect(m3 + 0.1, "hearts", B1[0] - m3, x=540, y=G - 900, s=1.0)
    sh(m3, B1[0], "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    RULES.append(rule(0.05, w(0, "um") - 0.1, "QUANTO MAIS BONZINHO UM GAROTO É, MAIS CONFUSA FICA A GAROTA"))
    RULES.append(rule(w(0, "um") - 0.1, B1[0], "A REGRA AFETA TODOS OS RELACIONAMENTOS DA CIDADE"))

    # ===================================================================== 2. the most romantic boy (L1)
    t = B0[1]
    m = w(1, "completamente") - 0.1
    clear(t)
    put("beto", t, 540, expr="love", **ARMS_UP)
    f.effect(t + 0.1, "hearts", m - t, x=540, y=G - 900, s=1.2)
    f.effect(t + 0.1, "sparkle", 1.0, x=540, y=G - 700, s=1.0)
    sh(t, m, "garden", cl(540, "beto", 1.5), cl(540, "beto", 1.7), cast=["beto"])
    ui(tag(t + 0.05, m, "O MAIS ROMÂNTICO"))
    sfx((t + 0.1, "sparkle", 0.5))
    put("beto", m, 260, expr="love", lookx=0.7)
    put("leticia", m, 1150, expr="smile", flip=-1)
    A["leticia"].walk(m + 0.1, B1[1] - 0.2, 760)
    f.effect(m + 0.3, "hearts", B1[1] - m - 0.3, x=300, y=G - 880, s=1.0)
    sh(m, B1[1], "garden", two(520, z=1.0), push(two(520, z=1.0), 1.06), cast=PEOPLE)
    RULES.append(rule(m, B1[2], "GAROTOS ROMÂNTICOS FAZEM DE TUDO PARA AGRADAR SUAS NAMORADAS"))

    # ===================================================================== 3. gifts, flowers, the huge surprise (L2)
    t = B0[2]
    m1 = w(2, "mandava") - 0.1
    m2 = w(2, "fazia") - 0.1
    put("beto", t, 330, expr="joy", lookx=0.6, hold=BA.presente, **HOLD)
    put("leticia", t, 760, expr="smile", flip=-1)
    sh(t, m1, "praca", two(540, z=1.05), cast=PEOPLE)
    sfx((t + 0.2, "pop", 0.4))
    put("beto", m1, 330, expr="love", lookx=0.6, hold=BA.buque, **dict(HOLD, squash=0.85, lean=8))
    put("leticia", m1, 760, expr="happy", flip=-1, hold=BA.presente, **HOLD)
    f.effect(m1 + 0.1, "sparkle", 0.8, x=420, y=G - 600, s=0.8)
    sh(m1, m2, "praca", two(540, z=1.05), cast=PEOPLE)
    sfx((m1 + 0.1, "sparkle", 0.4))
    clear(m2)
    sup.at(m2, 0, x=540)
    put("beto", m2, 330, expr="joy", **ARMS_UP)
    put("leticia", m2, 760, expr="shock", flip=-1)
    f.effect(m2 + 0.2, "hearts", B1[2] - m2, x=540, y=G - 900, s=1.2)
    sh(m2, B1[2], "garden", (540, G - 560, 0.85), (540, G - 560, 0.92), cast=PEOPLE, props=["sup"])
    ui(pow_(m2 + 0.2, B1[2], "SURPRESA!"))
    sfx((m2 + 0.2, "rise", 0.5), (m2 + 0.4, "ding", 0.5))

    # ===================================================================== 4. she never knows (L3)
    t = B0[3]
    m = w(3, "namorar") - 0.1
    put("leticia", t, 540, expr="worried", **SHRUG)
    gone("beto", t)
    f.effect(t + 0.2, "quest", m - t, x=540, y=G - 900, s=1.1)
    sh(t, m, "garden", cl(540, "leticia", 1.7), cl(540, "leticia", 1.9), cast=["leticia"], props=["sup"])
    bub("bnsei", t + 0.2, m, 540, 500)
    sfx((t + 0.2, "ui_question", 0.5))
    sup.at(m, 0, x=-3000)
    put("beto", m, 540, expr="worried", hold=BA.buque, **HOLD)
    gone("leticia", m)
    sh(m, B1[3], "garden", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto"])
    sfx((m + 0.1, "sad", 0.4))

    # ===================================================================== 5. loves me, needs space, still together? (L4)
    t = B0[4]
    m1 = w(4, "no") - 0.1
    m2 = w(4, "e") - 0.1
    clear(t)
    put("beto", t, 330, expr="love", lookx=0.6)
    put("leticia", t, 760, expr="love", flip=-1, hold=BA.presente, **HOLD)
    f.effect(t + 0.2, "hearts", m1 - t, x=760, y=G - 900, s=0.9)
    sh(t, m1, "praca", two(540, z=1.05), cast=PEOPLE)
    bub("bamo", t + 0.1, m1, 700, 660, side=-1)
    sfx((t + 0.2, "sparkle", 0.4))
    put("beto", m1, 330, expr="shock", lookx=0.6)
    put("leticia", m1, 760, expr="sad", flip=-1, hold=BA.presente, **HOLD)
    sh(m1, m2, "praca", two(540, z=1.05), cast=PEOPLE)
    bub("btempo", m1 + 0.1, m2, 700, 660, side=-1)
    sfx((m1 + 0.2, "ui_error", 0.5))
    put("beto", m2, 330, expr="dizzy", lookx=0.6)
    put("leticia", m2, 760, expr="worried", flip=-1)
    f.effect(m2 + 0.3, "quest", B1[4] - m2 - 0.3, x=330, y=G - 900, s=0.9)
    sh(m2, B1[4], "praca", two(540, z=1.05), push(two(540, z=1.05), 1.06), cast=PEOPLE)
    bub("bjunto", m2 + 0.1, B1[4], 700, 700, side=-1)
    sfx((m2 + 0.3, "boing", 0.5))
    RULES.append(rule(t, B1[4], "AS GAROTAS PODEM MUDAR DE OPINIÃO SOBRE O RELACIONAMENTO A QUALQUER MOMENTO"))

    # ===================================================================== 6. Alfredo, the opposite (L5)
    t = B0[5]
    m = w(5, "completamente") - 0.1
    clear(t)
    put("alfredo", t, 100, expr="smug")
    A["alfredo"].walk(t + 0.05, m, 540)
    steps(t + 0.05, m, 0.35, 0.3)
    sh(t, m, "avenida", two(380, z=0.95), cast=PEOPLE)
    put("alfredo", m, 540, expr="smug", looky=0.2)
    sh(m, B1[5], "avenida", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    ui(pow_(m + 0.1, B1[5], "DIFERENTE!"))
    sfx((m + 0.1, "zap", 0.4))

    # ===================================================================== 7. never texts, never gifts (L6)
    t = B0[6]
    m1 = w(6, "comprava") - 0.1
    m2 = w(6, "quase") - 0.1
    put("alfredo", t, 540, expr="smug", hold=BA.celular, **HOLD)
    sh(t, m1, "avenida", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.7), cast=["alfredo"])
    ui(BA.chat(t + 0.15, m1, "ALFREDO", [("OI, ALFREDO!", t + 0.3, -1), ("ME RESPONDE?", t + 0.8, -1),
                                         ("ALFREDO???", t + 1.3, -1), ("VISUALIZADO", t + 1.7, 0)]))
    for k in range(3):
        sfx((t + 0.3 + k * 0.5, "ui_pop", 0.4))
    put("alfredo", m1, 540, expr="smug", **SHRUG)
    sh(m1, m2, "avenida", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.6), cast=["alfredo"])
    ui(tag(m1 + 0.05, m2, "PRESENTES? NUNCA."))
    put("alfredo", m2, 320, expr="smug", looky=0.3, hold=BA.celular, **HOLD)
    put("e4", m2, 760, expr="love", flip=-1, armR=150, elbR=20)
    for j in range(3):
        A["e4"].at(m2 + 0.1 + j * 0.5, 0.2, armR=130)
        A["e4"].at(m2 + 0.35 + j * 0.5, 0.2, armR=160)
    sh(m2, B1[6], "avenida", two(540, z=1.05), cast=PEOPLE)
    bub("blindo", m2 + 0.1, B1[6], 720, 560, side=-1)

    # ===================================================================== 8. still, all the girls love him (L7)
    t = B0[7]
    m = w(7, "apaixonadas") - 0.1
    clear(t)
    for n, x, fl in (("e1", 160, 1), ("e4", 360, 1), ("alfredo", 560, 1), ("cantora", 760, -1), ("e8", 950, -1)):
        if n == "alfredo":
            put(n, t, x, expr="smug", looky=0.3, hold=BA.celular, **HOLD)
        else:
            put(n, t, x, expr="love", flip=fl)
    f.effect(t + 0.1, "hearts", B1[7] - t, x=560, y=G - 950, s=1.3)
    sh(t, m, "avenida", two(560, z=0.9), push(two(560, z=0.9), 1.05), cast=PEOPLE)
    sfx((t + 0.1, "laugh_crowd", 0.25))
    put("beto", m, 540, expr="angry", lookx=0.7, hold=BA.buque, **HOLD)
    for n in ("e1", "e4", "cantora", "e8", "alfredo"):
        gone(n, m)
    sh(m, B1[7], "avenida", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(tag(m + 0.05, B1[7], "SEM FAZER NADA?!"))
    RULES.append(rule(t, B1[7], "GAROTOS INDIFERENTES RECEBEM MAIS ATENÇÃO"))

    # ===================================================================== 9. Beto stops being nice (L8)
    t = B0[8]
    m = w(8, "decidiu") - 0.1
    put("beto", t, 540, expr="angry", hold=BA.buque, **HOLD)
    A["beto"].at(t + 0.5, 0.2, hold=None, **FISTS)
    f.effect(t + 0.5, "puf", 0.4, x=620, y=G - 500, s=0.6)
    A["beto"].at(t + 0.9, 0.2, shake=0.5)
    f.shake(t + 0.9, 0.5, 10)
    sh(t, m, "avenida", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(pow_(t + 0.9, m, "REVOLTADO!"))
    sfx((t + 0.5, "rip", 0.5), (t + 0.9, "boom", 0.4))
    put("beto", m, 540, expr="smug", looky=0.1, **dict(armL=60, elbL=-120, armR=60, elbR=-120))
    sh(m, B1[8], "avenida", cl(540, "beto", 1.5), cl(540, "beto", 1.7), cast=["beto"])
    bub("bchega", m + 0.1, B1[8], 540, 480)
    sfx((m + 0.1, "zap", 0.4))

    # ===================================================================== 10. the new Beto (L9)
    t = B0[9]
    m1 = w(9, "parou") - 0.1
    m2 = w(9, "passou") - 0.1
    put("beto", t, 540, expr="smug", hold=BA.celular, **HOLD)
    sh(t, m1, "sala_casa", cl(540, "beto", 1.6), cl(540, "beto", 1.7), cast=["beto"])
    ui(BA.chat(t + 0.15, m1, "LETÍCIA", [("OI?", t + 0.3, -1), ("BETO??", t + 0.8, -1),
                                        ("POR QUE NÃO RESPONDE?", t + 1.3, -1), ("VISUALIZADO", t + 1.7, 0)]))
    for k in range(3):
        sfx((t + 0.3 + k * 0.5, "ui_pop", 0.4))
    put("beto", m1, 330, expr="smug", **dict(armL=60, elbL=-120, armR=60, elbR=-120))
    put("leticia", m1, 760, expr="shock", flip=-1, **PLEAD)
    sh(m1, m2, "praca", two(540, z=1.05), cast=PEOPLE)
    ui(tag(m1 + 0.05, m2, "SEM PRESENTES"))
    sfx((m1 + 0.2, "deflate", 0.4))
    put("beto", m2, 330, expr="smug", lookx=-0.6, looky=0.2)
    put("leticia", m2, 760, expr="worried", flip=-1, **PLEAD)
    A["leticia"].talk(m2 + 0.1, B1[9] - 0.2)
    sh(m2, B1[9], "praca", two(540, z=1.05), push(two(540, z=1.05), 1.05), cast=PEOPLE)
    bub("bzzz", m2 + 0.3, B1[9], 380, 560)

    # ===================================================================== 11. it worked! (L10)
    t = B0[10]
    clear(t)
    put("beto", t, 540, expr="proud", **ARMS_UP)
    f.effect(t + 0.1, "rays", B1[10] - t, x=540, y=G - 650, s=1.0)
    sh(t, B1[10], "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(pow_(t + 0.1, B1[10], "FUNCIONOU!"))
    sfx((t + 0.1, "ding", 0.6))

    # ===================================================================== 12. Letícia chases Beto (L11)
    t = B0[11]
    m = w(11, "correr") - 0.1
    put("beto", t, 300, expr="smug")
    A["beto"].walk(t + 0.05, m, 760)
    put("leticia", t, -200, expr="worried", lookx=0.6)
    A["leticia"].walk(t + 0.05, m, 380)
    steps(t + 0.05, m, 0.15, 0.4)
    sh(t, m, "avenida", two(520, z=0.95), cast=PEOPLE)
    bub("bbeto", t + 0.1, m, 360, 560)
    clear(m)
    put("beto", m, 860, expr="joy")
    A["beto"].walk(m + 0.05, B1[11], 1100)
    for n, x0, x1 in (("leticia", 300, 640), ("e1", 60, 420), ("e8", -200, 180)):
        put(n, m, x0, expr="love", lookx=0.6)
        A[n].walk(m + 0.05, B1[11], x1)
    f.effect(m + 0.1, "hearts", B1[11] - m, x=600, y=G - 900, s=1.0)
    steps(m + 0.05, B1[11], 0.12, 0.4)
    sh(m, B1[11], "avenida", two(560, z=0.9), push(two(600, z=0.9), 1.04), cast=PEOPLE)
    ui(tag(m + 0.05, B1[11], "AGORA ELAS CORREM ATRÁS"))

    # ===================================================================== 13. the big question... confused (L12)
    t = B0[12]
    m1 = w(12, "perguntou") - 0.1
    m2 = w(12, "respondeu") - 0.3
    clear(t)
    put("beto", t, 540, expr="smile", lookx=0.3)
    sh(t, m1, "garden", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(NA.suspense(t, m1, 70))
    put("beto", m1, 330, expr="love", lookx=0.6, **PLEAD)
    put("leticia", m1, 760, expr="smile", flip=-1)
    A["beto"].talk(m1 + 0.1, m2 - 0.2)
    sh(m1, m2, "garden", two(540, z=1.05), cast=PEOPLE)
    bub("bnamora", m1 + 0.1, m2, 400, 560)
    sfx((m1 + 0.1, "sparkle", 0.4))
    put("leticia", m2, 540, expr="dizzy", **SHRUG)
    f.effect(m2 + 0.1, "quest", B1[12] - m2, x=540, y=G - 900, s=1.2)
    sh(m2, B1[12], "garden", cl(540, "leticia", 1.6), cl(540, "leticia", 1.8), cast=["leticia"])
    bub("bconf", m2 + 0.1, B1[12], 540, 500)
    sfx((m2 + 0.1, "ui_question", 0.6))

    # ===================================================================== 14. desperate (L13)
    t = B0[13]
    m = w(13, "perguntou") - 0.1
    put("beto", t, 540, expr="cry")
    gone("leticia", t)
    A["beto"].at(t + 0.4, 0.2, shake=0.6)
    f.shake(t + 0.4, 0.6, 10)
    sh(t, m, "garden", cl(540, "beto", 1.7), cl(540, "beto", 2.0), cast=["beto"])
    ui(pow_(t + 0.4, m, "DESESPERADO!"))
    sfx((t + 0.4, "sad", 0.5))
    put("beto", m, 330, expr="cry", lookx=0.6, **PLEAD)
    put("leticia", m, 760, expr="worried", flip=-1)
    A["beto"].talk(m + 0.1, B1[13] - 0.2)
    sh(m, B1[13], "garden", two(540, z=1.05), push(two(540, z=1.05), 1.06), cast=PEOPLE)
    bub("bmais", m + 0.1, B1[13], 420, 540)

    # ===================================================================== 15. the answer (L14-L15)
    t = B0[14]
    gone("beto", t)
    put("leticia", t, 540, expr="neutral", lookx=0.4, looky=-0.3, armR=120, elbR=150)
    f.effect(t + 0.2, "quest", B1[14] - t, x=600, y=G - 900, s=0.8)
    sh(t, B1[14], "garden", cl(540, "leticia", 1.8), cl(540, "leticia", 2.0), cast=["leticia"])
    ui(NA.suspense(t, B1[15], 100))
    sfx((t + 0.2, "ui_drop", 0.5))
    t = B0[15]
    put("leticia", t, 540, expr="smile")
    A["leticia"].talk(t + 0.05, BLACK - 0.2)
    sh(t, BLACK, "garden", cl(540, "leticia", 1.6), cl(540, "leticia", 1.75), cast=["leticia"])
    bub("bgosto", t + 0.05, BLACK, 540, 470)

    # ===================================================================== 16. Alfredo's question, Beto defeated (end)
    m = BLACK + 3.0
    gone("leticia", BLACK)
    put("beto", BLACK, 330, expr="dizzy")
    put("alfredo", BLACK, 1150, expr="smug", flip=-1)
    A["alfredo"].walk(BLACK + 0.05, BLACK + 0.6, 760)
    A["alfredo"].talk(BLACK + 0.7, m - 0.2)
    sh(BLACK, m, "garden", two(540, z=1.05), push(two(540, z=1.05), 1.06), cast=PEOPLE)
    bub("bentender", BLACK + 0.6, m, 680, 500, side=-1)
    sfx((BLACK + 0.1, "boing", 0.4))
    put("beto", m, 540, expr="sad", lookx=0.0, looky=0.0)
    gone("alfredo", m)
    sh(m, END, "garden", cl(540, "beto", 1.8), cl(540, "beto", 2.3), cast=["beto"], e="out")
    ui(pow_(m + 0.2, END, "DERROTADO..."))
    sfx((m + 0.2, "sad", 0.6))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[3], "soft"), (B0[5], "epic"), (B0[8], "epic"), (B0[12], "dark")]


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
