"""'Beto descobriu que sua mãe nunca disse que o amava...': a city where everyone has 100 "EU TE AMO"s that leave a
glowing mark on the hand. Beto never got one from his mom, grows envious, explodes; his grandma reveals the truth
(dad left, mom raised him alone, worked every job, whispered "eu te amo, meu filho" every night without using a
declaration); Beto runs to hug her. Emotional, not comedy. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice eu_te_amo && python -m toon2d.beto_voice eu_te_amo   word timings
python -m toon2d.amor --check                                                 check_*.jpg
python -m toon2d.amor                                                         out.mp4
"""
import json
import os
import subprocess
import sys
import time

import skia

from . import scenes as S
from . import scenes3  # noqa: F401  (registers kitchen, restaurant...)
from . import maejoao  # noqa: F401  (registers sala_casa, corredor_casa)
from . import monstro  # noqa: F401  (registers bairro_noite)
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401  (registers fx)
from . import telao as TL
from . import amor_art as AA
from .engine import Film, render
from .gfx import fill, text
from .vingadores import REST, FISTS, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "eu_te_amo")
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
LOOKS = dict(ES.LOOKS)
SHOW = dict(armR=135, elbR=10)                           # right hand raised in front: shows the mark
BABY = dict(armL=40, elbL=-100, armR=40, elbR=-100)
WORK = dict(armR=45, elbR=-95)
HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6)
MAE, AVO, PAI = "mae_beto", "senhora", "desconhecido"


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", MAE, AVO, PAI, "mae", "pai", "filha", "lucas", "leticia", "e1", "e2", "e3", "e4", "e5", "e7",
              "e8", "homem", "professora"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet, mae, avo = A["beto"], A[MAE], A[AVO]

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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.05), cast=list(cast), props=list(props), e=e)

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

    def steps(t0, t1, gap=0.3, g=0.3, kind="step_wood"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    # ------------------------------------------------------------------ props
    BAL = {}

    def balloon(key, txt):
        BAL[key] = f.prop(key, AA.balao(txt), x=-3000, y=G - 700, s=0.8, a=0.0, side=1.0, z=900)
        return key

    for k_, t_ in [("b1", "EU TE AMO!"), ("b2", "EU TE AMO!"), ("bfilho", "EU TE AMO, FILHO!"),
                   ("bfilha", "EU TE AMO, FILHA!"), ("bpede", "VOCÊ ME AMA?"), ("bdesc", "DESCULPA, MÃE!")]:
        balloon(k_, t_)
    cama = f.prop("cama", TL.bed_beto, x=-3000, y=G + 60, s=0.85, ph=0.0, talk=0.0, teddy=1.0, bub=0.0, z=0)

    def bub(key, t0, t1, n, side=1, s=0.8):
        p = BAL[key]
        p.at(t0, 0, x=bx[n] + 230 * side * s, y=G - 520 * H[n] - 120, side=side, s=s, a=0.0)
        p.at(t0, 0.3, "back", a=1.0)
        p.at(t1 - 0.25, 0.25, a=0.0)
        p.at(t1, 0, x=-3000)

    bx = {}

    def stand(n, t, x, **kw):
        bx[n] = x
        put(n, t, x, **kw)

    def say(n, t, dur=0.9):
        A[n].talk(t, t + dur)

    def mark(n, t, flip=1):
        """The receiver's hand lights up with the glowing heart mark."""
        A[n].at(t, 0, hold=AA.marca, flip=1)                               # hand outward, off the partner
        A[n].at(t, 0.3, "back", expr="joy", **SHOW)
        f.effect(t, "sparkle", 0.9, x=bx[n] + 90, y=G - 420 * H[n], s=0.8)
        sfx((t, "sparkle", 0.5), (t + 0.05, "ding", 0.35))

    def marked(n, t, x, **kw):
        stand(n, t, x, **dict(dict(SHOW, hold=AA.marca, expr="happy"), **kw))

    # ===================================================================== 1. the city of 100 declarations (L0)
    t = 0.0                                                                   # hook: she runs into his arms
    stand("e7", t, 430, expr="happy", lookx=0.5)
    stand("e4", t, 980, expr="joy", lookx=-0.6, flip=-1)
    A["e4"].walk(0.0, 0.9, 650, kind="run")
    A["e4"].at(0.9, 0.25, "back", **HUG_R)
    A["e7"].at(0.9, 0.25, "back", **dict(HUG_L, expr="joy"))
    marked("e1", t, 120, flip=1, y=G - 60)
    marked("e2", t, 220, y=G - 60, lookx=-0.5)
    marked("filha", t, 900, y=G - 70)
    f.effect(0.9, "hearts", 1.4, x=540, y=G - 560, s=1.2)
    sh(t, w(0, "direito") - 0.05, "praca", (540, G - 420, 1.05), (540, G - 420, 1.12),
       cast=["e7", "e4", "e1", "e2", "filha"], e="out")
    sfx((0.0, "whoosh", 0.6), (0.9, "cloth", 0.5), (0.95, "sparkle", 0.4))
    steps(0.0, 0.9, 0.15, 0.4, "step_concrete")
    t = w(0, "direito") - 0.05                                                # everyone gets 100
    stand("e7", t, 540, expr="happy", **SHOW)
    sh(t, w(0, "vida") - 0.05, "praca", cl(540, "e7", 2.0), push(cl(540, "e7", 2.0), 1.08), cast=["e7"])
    f.effect(w(0, "100"), "sparkle", 0.8, x=600, y=G - 420, s=0.8)
    sfx((w(0, "100"), "ui_pop", 0.6))
    t = w(0, "vida") - 0.05                                                   # he says it
    stand("e7", t, 420, expr="happy", lookx=0.6)
    stand("e4", t, 680, expr="smile", lookx=-0.6, flip=-1)
    bub("b1", w(0, "eu"), B1[1] - 0.3, "e7")
    say("e7", w(0, "eu"), 0.9)
    sh(t, B1[0], "praca", two(550, z=1.35), push(two(550, z=1.35), 1.06), cast=["e7", "e4"], props=["b1"])
    ui(rule(0.05, w(0, "vida") - 0.05, 'TODA PESSOA NASCE COM EXATAMENTE 100 DECLARAÇÕES DE "EU TE AMO"'),
       rule(w(0, "vida") - 0.05, B1[0], "CADA DECLARAÇÃO SÓ PODE SER UTILIZADA UMA VEZ"),
       AA.contador(w(0, "100") - 0.1, B1[0], 100, 99, at=w(0, "amo"), y=560))
    sfx((w(0, "eu"), "ui_pop", 0.5), (w(0, "amo"), "ui_toggle", 0.5))

    # ===================================================================== 2. the mark on the hand (L1)
    t = B0[1]
    sh(t, w(1, "recebia") - 0.05, "praca", two(550, z=1.35), push(two(550, z=1.35), 1.08), cast=["e7", "e4"],
       props=["b1"])
    mark("e4", w(1, "marca") - 0.1, flip=-1)
    t = w(1, "recebia") - 0.05                                                # close on her hand
    sh(t, w(1, "na") - 0.05, "praca", cl(660, "e4", 1.7), push(cl(660, "e4", 1.7), 1.1), cast=["e4", "e7"])
    t = w(1, "na") - 0.05
    sh(t, B1[1], "praca", cl(680, "e4", 1.9), push(cl(680, "e4", 1.9), 1.05), cast=["e4", "e7"])
    f.effect(t + 0.1, "hearts", 0.9, x=680, y=G - 600, s=0.8)
    ui(rule(B0[1] + 0.05, B1[1], 'QUANDO ALGUÉM RECEBE UM "EU TE AMO", GANHA UMA MARCA BRILHANTE NA MÃO'))

    # ===================================================================== 3. Beto and his mom (L2)
    t = B0[2]
    stand("beto", t, 430, expr="smile", lookx=0.4)
    stand(MAE, t, 660, expr="smile", lookx=-0.4, hold=AA.bandeja, **WORK)
    sh(t, w(2, "e") + 0.3, "house_simple", (540, G - 430, 1.1), (540, G - 430, 1.16), cast=["beto", MAE])
    ui(tag(t + 0.1, w(2, "e") + 0.3, "BETO E SUA MÃE"))
    t = w(2, "e") + 0.3                                                       # everyone has a mark but him
    stand("beto", t, 880, expr="neutral", flip=-1, lookx=-0.6)
    A["beto"].walk(t, w(2, "todo"), 760)
    marked("e3", t, 200, lookx=0.3)
    marked("e5", t, 420, lookx=-0.3)
    sh(t, w(2, "todo") - 0.05, "bairro", (540, G - 420, 1.05), (540, G - 420, 1.1), cast=["beto", "e3", "e5"])
    steps(t, w(2, "todo"), 0.3, 0.3, "step_concrete")
    t = w(2, "todo") - 0.05
    stand("beto", t, 540, expr="worried", looky=-0.2)
    sh(t, B1[2], "bairro", cl(540, z=2.1), push(cl(540, z=2.1), 1.08), cast=["beto"])

    # ===================================================================== 4. friends, couples, strangers (L3)
    t = B0[3]                                                                 # a friend and his mom
    stand("mae", t, 380, expr="happy", lookx=0.6)
    stand("lucas", t, 640, expr="smile", lookx=-0.6, flip=-1)
    bub("bfilho", w(3, "recebiam") - 0.1, w(3, "dos") - 0.05, "mae", s=0.7)
    say("mae", w(3, "recebiam"), 1.0)
    sh(t, w(3, "dos") - 0.05, "escola", two(520, z=1.3), push(two(520, z=1.3), 1.06), cast=["mae", "lucas"],
       props=["bfilho"])
    mark("lucas", w(3, "declarações") + 0.1, flip=-1)
    t = w(3, "dos") - 0.05                                                    # Beto, far away, watching
    stand("mae", t, 620, expr="happy")
    stand("lucas", t, 820, expr="joy", **dict(SHOW, hold=AA.marca))
    stand("beto", t, 170, y=G - 40, expr="sad", lookx=0.8, s=0.8)
    sh(t, w(3, "casais") - 0.05, "escola", (420, G - 380, 1.25), (380, G - 380, 1.35), cast=["mae", "lucas", "beto"])
    sfx((t + 0.2, "sad", 0.25))
    t = w(3, "casais") - 0.05                                                 # a couple trades declarations
    stand("leticia", t, 420, expr="joy", lookx=0.6)
    stand("e2", t, 660, expr="joy", lookx=-0.6, flip=-1)
    bub("b1", t + 0.05, w(3, "até"), "leticia", s=0.6)
    bub("b2", t + 0.6, w(3, "até"), "e2", side=-1, s=0.6)
    say("leticia", t + 0.05, 0.8)
    say("e2", t + 0.6, 0.8)
    mark("e2", t + 0.6, flip=-1)
    mark("leticia", t + 1.2)
    sh(t, w(3, "até") - 0.05, "praca", two(540, z=1.25), push(two(540, z=1.25), 1.06), cast=["leticia", "e2"],
       props=["b1", "b2"])
    t = w(3, "até") - 0.05                                                    # strangers too
    stand("homem", t, 420, expr="smile", lookx=0.6)
    stand("e5", t, 680, expr="happy", lookx=-0.6, flip=-1)
    bub("b2", t + 0.2, w(3, "uns"), "homem", s=0.6)
    say("homem", t + 0.2, 0.8)
    mark("e5", w(3, "demonstravam") + 0.2, flip=-1)
    f.effect(w(3, "carinho"), "hearts", 0.9, x=560, y=G - 620, s=0.9)
    sh(t, w(3, "uns") - 0.05, "street", two(550, z=1.25), push(two(550, z=1.25), 1.06), cast=["homem", "e5"],
       props=["b2"])
    t = w(3, "uns") - 0.05                                                    # the whole street glows
    for n, x in [("e1", 140), ("e3", 330), ("e7", 760), ("filha", 950)]:
        marked(n, t, x)
    stand("beto", t, 545, expr="sad", looky=0.3)
    f.effect(t + 0.1, "sparkle", 1.0, x=540, y=G - 500, s=1.3)
    sh(t, B1[3], "street", (540, G - 430, 1.0), (540, G - 430, 1.07), cast=["e1", "e3", "e7", "filha", "beto"])
    ui(rule(B0[3] + 0.05, B1[3], "AS DECLARAÇÕES SÃO LIMITADAS E NÃO PODEM SER RECUPERADAS"))

    # ===================================================================== 5. but Beto had a problem (L4, L5)
    t = B0[4]
    stand("beto", t, 540, expr="sad", hold=None, **SHOW)
    A["beto"].at(t + 0.6, 0.4, looky=0.4)
    sh(t, B1[4], "street", cl(540, z=2.2), push(cl(540, z=2.2), 1.1), cast=["beto"])
    ui(tag(t + 0.3, B1[4], "SEM NENHUMA MARCA"))
    sfx((t + 0.1, "sad", 0.4))
    t = B0[5]                                                                 # he asks; she is busy working
    stand(MAE, t, 680, expr="worried", lookx=0.3, hold=AA.panela, **WORK)
    stand("beto", t, 400, expr="worried", lookx=0.7, lean=6)
    bub("bpede", t + 0.15, w(5, "único"), "beto", s=0.6)
    say("beto", t + 0.15, 0.9)
    A[MAE].at(w(5, "recebido"), 0.3, expr="smile", lookx=-0.6)
    A[MAE].at(w(5, "único") + 0.1, 0.3, expr="worried", lookx=0.4)
    f.effect(t + 0.3, "smoke", 2.0, x=900, y=G - 520, s=0.7)
    sh(t, w(5, "único") - 0.05, "kitchen", two(540, z=1.3), push(two(540, z=1.3), 1.05), cast=["beto", MAE],
       props=["bpede"])
    t = w(5, "único") - 0.05                                                  # no mark for him
    stand("beto", t, 540, expr="sad", **SHOW)
    sh(t, B1[5], "kitchen", (600, G - 470, 2.4), (600, G - 470, 2.6), cast=["beto"])
    ui(rule(B0[5] + 0.05, B1[5], "A MÃE DE BETO NUNCA UTILIZOU UMA DECLARAÇÃO OFICIAL COM O FILHO"))
    sfx((t + 0.1, "sad", 0.3))

    # ===================================================================== 6. envy (L6)
    t = B0[6]                                                                 # a family hugging, all marked
    stand("pai", t, 380, expr="joy", lookx=0.5, **HUG_L)
    stand("mae", t, 700, expr="joy", lookx=-0.5, flip=-1, **HUG_R)
    stand("filha", t, 540, y=G + 20, expr="joy", hold=AA.marca, **SHOW)
    f.effect(t + 0.2, "hearts", 1.5, x=540, y=G - 600, s=1.0)
    sh(t, w(6, "começou") - 0.05, "praca", two(540, z=1.25), push(two(540, z=1.25), 1.06),
       cast=["pai", "mae", "filha"])
    t = w(6, "começou") - 0.05
    stand("beto", t, 540, expr="angry", lookx=0.7, **FISTS)
    A["beto"].at(t + 1.2, 0.4, expr="sad")
    f.effect(t + 0.2, "drain", 1.8, x=540, y=G - 400, s=1.0)
    sh(t, B1[6], "praca", cl(540, z=2.2), push(cl(540, z=2.2), 1.1), cast=["beto"])
    ui(rule(B0[6] + 0.05, B1[6], "UMA PESSOA PODE DEMONSTRAR AMOR SEM UTILIZAR UMA DESSAS DECLARAÇÕES"))
    sfx((t + 0.2, "sad", 0.3))

    # ===================================================================== 7. a child gets one from her mom (L7)
    t = B0[7]
    stand("professora", t, 430, expr="happy", lookx=0.6, squash=0.9)
    stand("e8", t, 640, expr="smile", lookx=-0.6, flip=-1)
    bub("bfilha", w(7, "recebendo"), w(7, "ficava") - 0.05, "professora", s=0.65)
    say("professora", w(7, "recebendo"), 1.0)
    mark("e8", w(7, "declaração") + 0.2, flip=-1)
    sh(t, w(7, "ficava") - 0.05, "street", two(540, z=1.3), push(two(540, z=1.3), 1.05),
       cast=["professora", "e8"], props=["bfilha"])
    t = w(7, "ficava") - 0.05                                                 # Beto lowers his head
    stand("beto", t, 540, expr="sad", lookx=-0.5)
    A["beto"].at(t + 0.3, 0.6, looky=0.8, lookx=0, tilt=4)
    sh(t, B1[7], "street", cl(540, z=2.2), push(cl(540, z=2.2), 1.08), cast=["beto"])
    sfx((t + 0.3, "sad", 0.3))

    # ===================================================================== 8. friends hug; he is alone (L8)
    t = B0[8]
    for n, x, k in [("e1", 300, HUG_L), ("lucas", 470, HUG_R), ("e3", 640, HUG_L), ("e2", 800, HUG_R)]:
        stand(n, t, x, expr="joy", **k)
    f.effect(t + 0.2, "hearts", 1.6, x=540, y=G - 600, s=1.1)
    sh(t, w(8, "sentia") - 0.05, "praca", (550, G - 400, 1.1), (550, G - 400, 1.16),
       cast=["e1", "lucas", "e3", "e2"])
    sfx((t + 0.2, "cloth", 0.5), (w(8, "declarações"), "sparkle", 0.3))
    t = w(8, "sentia") - 0.05
    stand("beto", t, 220, expr="sad", looky=0.5)
    for n, x in [("e1", 640), ("lucas", 760), ("e3", 880), ("e2", 1000)]:
        stand(n, t, x, expr="joy", **SHOW, hold=AA.marca)
    f.effect(t + 0.4, "rain", B1[8] - t - 0.4, x=220, y=G - 900, s=0.8)
    sh(t, B1[8], "praca", (450, G - 430, 1.05), (380, G - 430, 1.12), cast=["beto", "e1", "lucas", "e3", "e2"])

    # ===================================================================== 9. he can't take it anymore (L9, L10)
    t = B0[9]
    stand("beto", t, 540, expr="sad", looky=0.4)
    A["beto"].at(w(9, "não"), 0.3, "back", expr="angry", looky=0, **FISTS)
    A["beto"].at(w(9, "não") + 0.3, 0.6, shake=0.5)
    sh(t, w(9, "mais") - 0.05, "street_dusk", cl(540, z=2.2), push(cl(540, z=2.2), 1.12), cast=["beto"])
    t = w(9, "mais") - 0.05
    stand("beto", t, 150, expr="angry")
    A["beto"].walk(t, B1[9], 900, kind="run")
    sh(t, B1[9], "street_dusk", (540, G - 420, 1.05), (540, G - 420, 1.1), cast=["beto"])
    steps(t, B1[9], 0.15, 0.4, "step_concrete")
    t = B0[10]                                                                # home: mom sewing, grandma there
    stand(MAE, t, 760, expr="neutral", looky=0.4, hold=AA.agulha, **WORK)
    stand(AVO, t, 180, y=G - 40, expr="neutral", lookx=0.5)
    stand("beto", t, -100, expr="angry")
    A["beto"].walk(t, w(10, "completamente"), 440)
    sh(t, w(10, "irritado") - 0.05, "sala_casa", (480, G - 430, 1.05), (480, G - 430, 1.1),
       cast=["beto", MAE, AVO])
    sfx((t, "door_open", 0.5))
    steps(t, w(10, "completamente"), 0.22, 0.45)
    t = w(10, "irritado") - 0.05
    stand("beto", t, 420, expr="angry", lookx=0.6, **FISTS)
    A[MAE].at(w(10, "perguntou"), 0.3, expr="worried", looky=0, lookx=-0.5)
    sh(t, B1[10], "sala_casa", two(590, z=1.3), push(two(590, z=1.3), 1.06), cast=["beto", MAE])

    # ===================================================================== 10. the explosion (L11) and the silence
    t = B0[11]
    stand("beto", t, 540, expr="angry", lean=8, armL=20, elbL=-40, armR=20, elbR=-40)
    say("beto", w(11, "mãe"), B1[11] - w(11, "mãe"))
    f.shake(w(11, "mãe"), 0.5, 14)
    f.effect(w(11, "mãe"), "wave", 0.6, x=540, y=G - 420, s=1.3)
    sh(t, B1[11], "sala_casa", cl(540, z=2.4), push(cl(540, z=2.4), 1.15), cast=["beto"], e="out")
    ui(pow_(w(11, "ama") - 0.1, B1[11], "POR QUÊ?!"))
    sfx((w(11, "mãe"), "thud", 0.6), (w(11, "ama"), "boom", 0.35))
    t = B0[12]                                                                # she freezes
    stand(MAE, t, 540, expr="shock", hold=None, armL=20, elbL=20, armR=20, elbR=20)
    sh(t, B1[12], "sala_casa", cl(540, MAE, 2.2), push(cl(540, MAE, 2.2), 1.12), cast=[MAE], e="lin")
    sfx((t + 0.1, "sad", 0.5))
    t = B0[13]                                                                # tries to answer, cries, leaves
    stand(MAE, t, 540, expr="teary", looky=0.2)
    say(MAE, w(13, "tentou"), 0.5)
    A[MAE].at(w(13, "mas"), 0.4, expr="cry", looky=0.5, armR=150, elbR=120)
    sh(t, w(13, "e") - 0.05, "sala_casa", cl(540, MAE, 2.2), push(cl(540, MAE, 2.2), 1.05), cast=[MAE])
    t = w(13, "e") - 0.05
    stand(MAE, t, 700, expr="cry", flip=-1, armR=150, elbR=120)
    A[MAE].walk(w(13, "saiu"), B1[13], 1250)
    stand("beto", t, 380, expr="shock", lookx=0.7)
    stand(AVO, t, 140, y=G - 40, expr="worried", lookx=0.6)
    sh(t, B1[13], "sala_casa", (560, G - 430, 1.05), (560, G - 430, 1.1), cast=[MAE, "beto", AVO])
    sfx((w(13, "saiu"), "step_wood", 0.3), (w(13, "quarto"), "door_close", 0.5))

    # ===================================================================== 11. grandma (L14)
    t = B0[14]
    stand(AVO, t, 540, expr="worried", lookx=0.4)
    sh(t, w(14, "resolveu") - 0.05, "sala_casa", cl(540, AVO, 2.1), push(cl(540, AVO, 2.1), 1.06), cast=[AVO])
    ui(tag(t + 0.2, w(14, "resolveu") - 0.05, "A AVÓ VIU TUDO"))
    t = w(14, "resolveu") - 0.05
    stand(AVO, t, 180, expr="sad", lookx=0.6)
    stand("beto", t, 640, expr="sad", looky=0.4)
    A[AVO].walk(t, t + 0.9, 430)
    A[AVO].at(t + 1.0, 0.4, armR=95, elbR=-10)
    A["beto"].at(t + 1.1, 0.4, lookx=-0.6, looky=0)
    sh(t, B1[14], "sala_casa", two(540, z=1.25), push(two(540, z=1.25), 1.06), cast=[AVO, "beto"])
    steps(t, t + 0.9, 0.3, 0.25)

    # ===================================================================== 12. the truth about dad (L15)
    t = B0[15]
    stand(AVO, t, 420, expr="sad", lookx=0.6)
    stand("beto", t, 660, expr="sad", lookx=-0.6, flip=-1)
    say(AVO, w(15, "ela"), 1.0)
    sh(t, w(15, "o") - 0.05, "sala_casa", two(540, z=1.4), push(two(540, z=1.4), 1.05), cast=[AVO, "beto"])
    t = w(15, "o") - 0.05                                                     # memory: dad leaves at night
    stand(MAE, t, 300, expr="worried", lookx=0.7, hold=AA.bebe, **BABY)
    stand(PAI, t, 520, expr="neutral", lookx=0.3)
    A[PAI].at(w(15, "foi"), 0.3, armR=120, elbR=20)
    A[PAI].at(w(15, "cigarro"), 0, armR=8, elbR=10)
    A[PAI].walk(w(15, "cigarro"), w(15, "sua") - 0.1, 1300)
    sh(t, w(15, "sua") - 0.05, "bairro_noite", (560, G - 430, 1.05), (600, G - 430, 1.12), cast=[MAE, PAI])
    ui(AA.memoria(t, B1[16]), tag(w(15, "comprar") - 0.1, w(15, "sua") - 0.05, "FOI COMPRAR CIGARRO..."))
    steps(w(15, "cigarro"), w(15, "sua") - 0.1, 0.3, 0.3, "step_concrete")
    sfx((w(15, "mais"), "sad", 0.4))
    t = w(15, "sua") - 0.05                                                   # mom alone with the baby
    stand(MAE, t, 540, expr="sad", looky=0.3, hold=AA.bebe, **BABY)
    A[MAE].at(w(15, "sozinha"), 0.5, expr="smile")
    sh(t, B1[15], "bairro_noite", cl(540, MAE, 2.0), push(cl(540, MAE, 2.0), 1.08), cast=[MAE])
    ui(tag(w(15, "sozinha") - 0.1, B1[15], "SOZINHA"))

    # ===================================================================== 13. mom's sacrifice (L16)
    t = B0[16]
    stand(MAE, t, 540, expr="worried", hold=AA.bandeja, **WORK)
    A[MAE].walk(t, w(16, "enfrentou"), 380)
    sh(t, w(16, "enfrentou") - 0.05, "restaurant_busy", two(480, z=1.25), push(two(480, z=1.25), 1.05), cast=[MAE])
    ui(tag(t + 0.1, w(16, "enfrentou") - 0.05, "GARÇONETE"))
    t = w(16, "enfrentou") - 0.05
    stand(MAE, t, 540, expr="sad", hold=AA.vassoura, armR=30, elbR=40)
    A[MAE].at(t, 1.6, "lin", lean=10)
    f.effect(t + 0.3, "sweat", 1.0, x=600, y=G - 700, s=0.8)
    f.effect(t, "dust", 1.4, x=540, y=G - 30, s=0.8)
    sh(t, w(16, "calada") - 0.05, "street", two(540, z=1.3), push(two(540, z=1.3), 1.05), cast=[MAE])
    ui(tag(t + 0.1, w(16, "calada") - 0.05, "FAXINEIRA"))
    t = w(16, "calada") - 0.05                                                # sewing late by little Beto's bed
    stand(MAE, t, 860, expr="sad", hold=AA.agulha, **WORK)
    cama.at(t, 0, x=460)
    cama.at(w(16, "melhor"), 0, x=-3000)
    sh(t, w(16, "melhor") - 0.05, "room_night", (560, G - 420, 1.1), (560, G - 420, 1.15), cast=[MAE],
       props=["cama"])
    ui(tag(t + 0.1, w(16, "melhor") - 0.05, "COSTUREIRA"))
    t = w(16, "melhor") - 0.05                                                # food for her son
    stand(MAE, t, 640, expr="smile", lookx=-0.6, hold=AA.bandeja, **WORK)
    stand("beto", t, 400, expr="happy", lookx=0.6, s=0.85)
    f.effect(t + 0.2, "hearts", 0.9, x=520, y=G - 650, s=0.7)
    sh(t, B1[16], "kitchen", two(520, z=1.3), push(two(520, z=1.3), 1.05), cast=[MAE, "beto"])

    # ===================================================================== 14. the secret (L17 - L21)
    t = B0[17]
    stand(AVO, t, 540, expr="smile", lookx=0.3)
    say(AVO, w(17, "revelou"), 0.8)
    sh(t, w(17, "que") - 0.05, "sala_casa", cl(540, AVO, 2.1), push(cl(540, AVO, 2.1), 1.06), cast=[AVO])
    t = w(17, "que") - 0.05
    stand("beto", t, 540, expr="worried", lookx=-0.4)
    sh(t, B1[17], "sala_casa", cl(540, z=2.2), push(cl(540, z=2.2), 1.08), cast=["beto"])
    t = B0[18]                                                                # every night, working late
    stand(MAE, t, 540, expr="sad", looky=0.4, hold=AA.agulha, **WORK)
    A[MAE].at(w(18, "pensava"), 0.5, expr="smile", looky=-0.3, lookx=0.4)
    f.effect(w(18, "pensava"), "hearts", 1.0, x=640, y=G - 700, s=0.6)
    sh(t, w(18, "pensava") + 0.4, "kitchen_night", two(540, z=1.35), push(two(540, z=1.35), 1.05), cast=[MAE])
    t = w(18, "pensava") + 0.4                                                # at Beto's bed
    cama.at(t, 0, x=640)
    stand(MAE, t, 150, expr="smile", lookx=0.7, lean=8)
    sh(t, B1[19], "room_night", (450, G - 430, 1.15), (380, G - 430, 1.3), cast=[MAE], props=["cama"])
    say(MAE, w(19, "eu"), 1.2)
    ui(rule(B0[18] + 0.05, B1[20],
            "A MÃE DE BETO DEMONSTRAVA SEU AMOR ATRAVÉS DE ATITUDES E PALAVRAS DITAS BAIXINHO, SEM ATIVAR A MARCA"),
       (w(19, "eu") - 0.1, B1[19], lambda c, tt: AA.sussurro(c, 540, 560, 1.15,
                                                                   min(1.0, (tt - w(19, "eu") + 0.1) / 0.4))))
    sfx((w(19, "eu"), "sparkle", 0.2))
    t = B0[20]                                                                # 100 still unused
    cama.at(t, 0, x=-3000)
    stand(MAE, t, 540, expr="smile", looky=0.3)
    sh(t, B1[20], "room_night", cl(540, MAE, 1.5), push(cl(540, MAE, 1.5), 1.1), cast=[MAE])
    ui(AA.contador(w(20, "nunca") - 0.1, B1[20], 100, y=560))
    sfx((w(20, "100"), "ui_pop", 0.5))
    t = B0[21]                                                                # love in other ways
    stand(MAE, t, 640, expr="happy", lookx=-0.6, hold=AA.bandeja, **WORK)
    stand("beto", t, 400, expr="joy", lookx=0.6, s=0.85)
    sh(t, w(21, "de") - 0.05, "kitchen", two(520, z=1.3), push(two(520, z=1.3), 1.05), cast=[MAE, "beto"])
    t = w(21, "de") - 0.05
    stand(MAE, t, 620, expr="happy", lookx=-0.5, armL=40, elbL=10)
    stand("beto", t, 460, expr="joy", lookx=0.5, s=0.85, armR=40, elbR=10)
    A[MAE].walk(t, B1[21], 520)
    A["beto"].walk(t, B1[21], 360)
    f.effect(t + 0.1, "hearts", 1.0, x=500, y=G - 650, s=0.8)
    sh(t, B1[21], "escola", two(480, z=1.25), push(two(480, z=1.25), 1.05), cast=[MAE, "beto"])
    ui(AA.memoria(B0[18], B1[21], 45))

    # ===================================================================== 15. regret and the hug (L22 - L24)
    t = B0[22]
    stand("beto", t, 540, expr="teary", looky=0.3)
    A["beto"].at(w(22, "injusto") - 0.2, 0.4, expr="cry")
    sh(t, B1[22], "sala_casa", cl(540, z=2.4), push(cl(540, z=2.4), 1.1), cast=["beto"], e="lin")
    sfx((t + 0.2, "sad", 0.35))
    t = B0[23]                                                                # he runs to her
    stand("beto", t, 100, expr="cry")
    A["beto"].walk(t, w(23, "sua"), 980, kind="run")
    sh(t, w(23, "sua") - 0.05, "corredor_casa", (540, G - 420, 1.05), (540, G - 420, 1.1), cast=["beto"])
    steps(t, w(23, "sua"), 0.15, 0.4)
    t = w(23, "sua") - 0.05
    stand(MAE, t, 700, expr="cry", flip=-1, looky=0.4)
    stand("beto", t, 100, expr="cry")
    A["beto"].walk(t, w(23, "abraçou-a"), 520, kind="run")
    A[MAE].at(w(23, "abraçou-a") - 0.2, 0.3, expr="shock", flip=1, lookx=-0.5, looky=0)
    A["beto"].at(w(23, "abraçou-a"), 0.35, "back", x=530, **HUG_L)
    A[MAE].at(w(23, "abraçou-a") + 0.1, 0.35, "back", x=680, expr="cry", **HUG_R)
    bx["beto"] = 530
    bub("bdesc", w(23, "pediu") - 0.1, B1[23], "beto", s=0.6)
    say("beto", w(23, "pediu"), 0.8)
    sh(t, B1[23], "kitchen_night", two(560, z=1.35), push(two(560, z=1.35), 1.05), cast=["beto", MAE],
       props=["bdesc"])
    sfx((w(23, "abraçou-a"), "cloth", 0.6))
    steps(t, w(23, "abraçou-a"), 0.15, 0.4)
    t = B0[24]                                                                # the hug
    stand("beto", t, 530, expr="cry", **HUG_L)
    stand(MAE, t, 680, expr="cry", **HUG_R)
    A[MAE].at(w(24, "entendeu"), 0.6, expr="smile")
    A["beto"].at(w(24, "nem"), 0.6, expr="happy")
    f.effect(t + 0.2, "hearts", 2.2, x=600, y=G - 650, s=1.0)
    f.effect(w(24, "amor"), "glow", 2.0, x=600, y=G - 450, s=1.4, color=0xFFB3C9)
    sh(t, w(24, "nem") - 0.05, "kitchen_night", (600, G - 520, 2.0), (600, G - 520, 2.15), cast=["beto", MAE])
    t = w(24, "nem") - 0.05                                                   # grandma smiles at the door
    stand(AVO, t, 160, y=G - 40, expr="happy", lookx=0.6)
    sh(t, B1[24], "kitchen_night", (480, G - 430, 1.15), (520, G - 430, 1.25), cast=["beto", MAE, AVO])
    sfx((w(24, "amor"), "sparkle", 0.3))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920),
                                                 fill(0x000000, int(255 * min(1.0, (tt - BLACK) / 0.6))))),
       (BLACK + 0.4, END + 1, lambda c, tt: AA.heart(c, 540, 960, 70 * min(1.0, (tt - BLACK - 0.4) / 0.4) + 1,
                                                     AA.PINK, 5)))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "soft"), (B0[9], "dark"), (B0[14], "soft")]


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
