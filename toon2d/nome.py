"""'Beto esqueceu o próprio nome e desapareceu para todo mundo!': in a town where forgetting your own name makes
everyone stop recognising you, Beto wakes up nameless; mom, friends and teachers treat him as a stranger, until an old
photo with his mom has BETO written on the back. Then mom asks if he remembers HER name.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice nome && python -m toon2d.beto_voice nome      word timings
python -m toon2d.nome --check                                          check_*.jpg
python -m toon2d.nome                                                  out.mp4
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
from . import clone_art as KA
from . import nome_art as NA
from .engine import Film, render
from .gfx import fill
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, THINK, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "nome")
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
CROWD = ["homem", "e5", "e7", "e3", "e1", "professora"]
HOLD = dict(armR=40, elbR=95)                                          # something held up in front


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "mae_beto", "lucas", "leticia", "professora", "professor"] + CROWD[:-1]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet, mae = A["beto"], A["mae_beto"]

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

    def steps(t0, t1, gap=0.12, g=0.4, kind="step_concrete"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def gone(p, t):
        p.at(t, 0, x=-3000)

    def quest(t, d, x, n="beto", y=G, s=1.0):
        f.effect(t, "quest", d, x=x, y=y - 560 * H[n], s=s)

    # ------------------------------------------------------------------ name tags
    NAMES = dict(beto="BETO", lucas="LUCAS", leticia="LETÍCIA", professora="PROF. ANA", professor="PROF. RUI",
                 homem="SR. JOÃO", e5="DONA RITA", e7="CAIO", e3="BIA", mae="???")
    TG = {k: f.prop("tg_" + k, NA.etiqueta(v, 0x7048E8 if k == "beto" else 0x4DABF7), x=-3000, y=G - 700, s=0.8,
                    a=1.0, q=0.0, z=950) for k, v in NAMES.items()}

    def lab(k, t, x, n=None, y=G, q=0.0, s=0.8):
        n = n or k
        TG[k].at(t, 0, x=x, y=y - 560 * H[n] - 80, q=q, s=s, a=1.0)
        return "tg_" + k

    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bquem", "QUEM É VOCÊ?!"), ("bfilho", "SOU EU, SEU FILHO!"), ("bami", "QUEM É ELE?"),
                          ("bturma", "DE QUAL TURMA VOCÊ É?"), ("bconheco", "EU CONHEÇO VOCÊS!"),
                          ("bmeu", "QUAL É O MEU NOME?")]}

    def bub(key, t0, t1, x, y, side=1, s=0.55):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)
        return key

    foto = f.prop("foto", NA.foto, x=-3000, y=G - 500, s=1.0, flip=0.0, a=1.0, z=900)
    cama = f.prop("cama", TL.bed_beto, x=-3000, y=G + 40, s=0.8, ph=0.0, talk=1.0, teddy=1.0, bub=0.0, z=0)
    cama.at(0, END, "lin", ph=END)
    RULES = []

    # ===================================================================== 1. the town of names (L0)
    t = 0.0                                                                  # hook: name tags pop over a busy square
    WALK = [("homem", -60, 380), ("e5", 1140, 720), ("e7", -260, 160), ("e3", 1340, 930)]
    for n, x0, x1 in WALK:
        put(n, t, x0, y=G + (40 if n in ("e7", "e3") else 0), flip=1 if x1 > x0 else -1, expr="happy")
        A[n].walk(t, 1.4, x1)
    for k_, (n, x0, x1) in enumerate(WALK):
        TG[n].at(0, 0, x=x0, y=G - 560, a=0.0, s=0.75)
        TG[n].at(0, 1.4, "lin", x=x1)
        TG[n].at(0.2 + k_ * 0.25, 0.3, "back", a=1.0)
        sfx((0.2 + k_ * 0.25, "ui_pop", 0.5))
    sh(t, w(0, "quem") - 0.05, "praca", (540, G - 460, 1.0), (540, G - 460, 1.08), cast=[n for n, _, _ in WALK],
       props=["tg_" + n for n, _, _ in WALK], e="out")
    steps(0.0, 1.4, 0.2, 0.3)
    t = w(0, "quem") - 0.05                                                  # Sr. João forgets: his tag turns ???
    put("homem", t, 540, expr="smile")
    lab("homem", t, 540)
    TG["homem"].at(w(0, "nome") - 0.1, 0.1, q=1.0)
    A["homem"].at(w(0, "nome"), 0.3, expr="shock", jump=30)
    A["homem"].at(w(0, "nome") + 0.3, 0.2, jump=0)
    f.effect(w(0, "nome") - 0.1, "puf", 0.5, x=540, y=G - 560 * H["homem"], s=0.6)
    sh(t, w(0, "deixava") - 0.05, "praca", cl(540, "homem", 1.7), push(cl(540, "homem", 1.7), 1.06), cast=["homem"],
       props=["tg_homem"])
    sfx((w(0, "nome") - 0.1, "ui_glitch", 0.5))
    t = w(0, "deixava") - 0.05                                               # nobody knows him any more
    put("homem", t, 540, expr="worried", **PLEAD)
    lab("homem", t, 540, q=1.0)
    for n, x in [("e5", 230), ("e7", 850)]:
        put(n, t, x, y=G + 40, expr="neutral", flip=1 if x < 540 else -1, lookx=0.6 if x < 540 else -0.6, **SHRUG)
    quest(t + 0.2, B1[0] - t, 230, "e5", G + 40, 0.8)
    quest(t + 0.2, B1[0] - t, 850, "e7", G + 40, 0.8)
    sh(t, B1[0], "praca", (540, G - 440, 1.05), (540, G - 440, 1.1), cast=["homem", "e5", "e7"], props=["tg_homem"])
    sfx((t + 0.2, "ui_question", 0.5))
    RULES += [rule(0.05, w(0, "quem") - 0.05, "TODAS AS PESSOAS POSSUEM UM NOME QUE AS IDENTIFICA"),
              rule(w(0, "quem") - 0.05, B1[1],
                   "QUEM ESQUECE O PRÓPRIO NOME DEIXA DE SER RECONHECIDO POR TODAS AS PESSOAS")]

    # ===================================================================== 2. Beto wakes up (L1)
    t = B0[1]
    cama.at(t, 0, x=560)
    sh(t, w(1, "normalmente") - 0.05, "room", (560, G - 280, 1.4), (560, G - 280, 1.5), cast=[], props=["cama"])
    gone(cama, w(1, "normalmente") - 0.05)
    t = w(1, "normalmente") - 0.05                                           # stretching, all normal
    put("beto", t, 540, expr="happy", **ARMS_UP)
    lab("beto", t, 540)
    sh(t, w(1, "percebeu") - 0.05, "room", two(540, z=1.2), push(two(540, z=1.2), 1.06), cast=["beto"],
       props=["tg_beto"])
    sfx((t + 0.1, "cloth", 0.4))
    t = w(1, "percebeu") - 0.05                                              # ...his name is gone
    put("beto", t, 540, expr="neutral", looky=-0.4, **THINK)
    lab("beto", t, 540, s=1.0)
    TG["beto"].at(w(1, "esquecido"), 0.1, q=1.0)
    f.effect(w(1, "esquecido"), "puf", 0.5, x=540, y=G - 560, s=0.7)
    bet.at(w(1, "completamente"), 0.3, "back", expr="shock", looky=0, squash=0.92, **ARMS_UP)
    quest(w(1, "completamente"), B1[1] - w(1, "completamente"), 540)
    sh(t, B1[1], "room", (540, G - 560, 1.7), (540, G - 560, 1.8), cast=["beto"], props=["tg_beto"])
    sfx((w(1, "esquecido"), "ui_glitch", 0.6), (w(1, "completamente"), "boing", 0.4))

    # ===================================================================== 3. a stranger at home (L2)
    t = B0[2]
    put("mae_beto", t, 760, expr="smile", hold=AA.panela, armR=40, elbR=95)
    put("beto", t, 80, expr="smile", lookx=0.5)
    bet.walk(t, t + 1.0, 340)
    sh(t, w(2, "olhou") - 0.05, "kitchen", (540, G - 430, 1.05), (540, G - 430, 1.1), cast=["beto", "mae_beto"])
    steps(t, t + 1.0, 0.25, 0.3)
    t = w(2, "olhou") - 0.05                                                 # mom turns: who is that?
    put("mae_beto", t, 720, expr="neutral", flip=-1, lookx=-0.6)
    put("beto", t, 340, expr="smile", lookx=0.5)
    lab("beto", t, 340, q=1.0)
    mae.at(w(2, "perguntou"), 0.25, "back", expr="shock", jump=40)
    mae.at(w(2, "perguntou") + 0.3, 0.2, jump=0)
    sh(t, w(2, "quem") - 0.05, "kitchen", two(540, z=1.1), push(two(540, z=1.1), 1.06), cast=["beto", "mae_beto"],
       props=["tg_beto"])
    sfx((w(2, "perguntou"), "ui_error", 0.4))
    t = w(2, "quem") - 0.05
    put("mae_beto", t, 540, expr="shock", **POINT)
    mae.talk(t + 0.1, B1[2] - 0.1)
    sh(t, B1[2], "kitchen", cl(540, "mae_beto", 2.0), push(cl(540, "mae_beto", 2.0), 1.06), cast=["mae_beto"],
       props=[bub("bquem", t + 0.1, B1[2], 540, G - 860)])
    ui(pow_(w(2, "estranho"), B1[2], "ESTRANHO?!"))
    sfx((w(2, "estranho"), "boom", 0.4))
    RULES.append(rule(B0[3] + 0.05, B1[4], "FAMILIARES, AMIGOS E CONHECIDOS TAMBÉM DEIXAM DE RECONHECER ESSA PESSOA"))

    # ===================================================================== 4. trying to explain (L3, L4)
    t = B0[3]
    put("beto", t, 360, expr="worried", lookx=0.6, **PLEAD)
    put("mae_beto", t, 760, expr="shock", flip=-1, lookx=-0.6, **ARMS_UP)
    lab("beto", t, 360, q=1.0)
    bet.talk(w(3, "tentou"), B1[3] - 0.1)
    mae.walk(w(3, "tentou"), B1[3], 880)
    f.effect(t + 0.2, "sweat", B1[3] - t, x=430, y=G - 620, s=0.8)
    sh(t, B1[3], "kitchen", two(560, z=1.1), push(two(560, z=1.1), 1.06), cast=["beto", "mae_beto"],
       props=["tg_beto", bub("bfilho", w(3, "explicar"), B1[3], 360, G - 820)])
    sfx((t + 0.1, "boing", 0.4))
    t = B0[4]
    put("mae_beto", t, 540, expr="worried", lookx=0.3, **SHRUG)
    quest(t + 0.1, B1[4] - t, 540, "mae_beto")
    sh(t, B1[4], "kitchen", cl(540, "mae_beto", 2.0), push(cl(540, "mae_beto", 2.0), 1.06), cast=["mae_beto"])
    sfx((t + 0.1, "ui_question", 0.5), (w(4, "ideia"), "crickets", 0.3))

    # ===================================================================== 5. at school (L5)
    t = B0[5]
    put("beto", t, 80, expr="worried", lean=15)
    bet.walk(t, w(5, "mas") - 0.05, 700, kind="run")
    sh(t, w(5, "mas") - 0.05, "escola", (500, G - 430, 1.0), (600, G - 430, 1.05), cast=["beto"])
    steps(t, w(5, "mas") - 0.1, 0.1, 0.45)
    sfx((t, "whoosh", 0.5))
    t = w(5, "mas") - 0.05                                                   # friends: who is he?
    put("beto", t, 300, expr="smile", **dict(POINT, armR=150))
    put("lucas", t, 650, expr="neutral", flip=-1, lookx=-0.5)
    put("leticia", t, 870, expr="neutral", flip=-1, lookx=-0.5, y=G + 30)
    for n, x in [("beto", 300), ("lucas", 650)]:
        lab(n, t, x, q=1.0 if n == "beto" else 0.0)
    lab("leticia", t, 870, y=G + 30)
    quest(w(5, "conseguiram"), B1[5] - w(5, "conseguiram"), 760, "lucas", s=0.9)
    bet.at(w(5, "conseguiram"), 0.3, expr="shock", armR=0, elbR=0)
    sh(t, B1[5], "escola", (580, G - 440, 1.05), (580, G - 440, 1.1), cast=["beto", "lucas", "leticia"],
       props=["tg_beto", "tg_lucas", "tg_leticia", bub("bami", w(5, "também"), B1[5], 760, G - 900, side=-1)])
    sfx((w(5, "conseguiram"), "ui_question", 0.5))

    # ===================================================================== 6. an unknown student (L6)
    t = B0[6]
    put("professora", t, 330, expr="neutral", lookx=0.6, **POINT)
    put("professor", t, 760, expr="worried", flip=-1, lookx=-0.6, **THINK)
    professora = A["professora"]
    professora.talk(w(6, "começaram"), w(6, "como"))
    lab("professora", t, 330)
    lab("professor", t, 760)
    sh(t, w(6, "como") - 0.05, "sala", two(540, z=1.05), push(two(540, z=1.05), 1.06), cast=["professora", "professor"],
       props=["tg_professora", "tg_professor", bub("bturma", t + 0.1, w(6, "como") - 0.05, 400, G - 920, s=0.5)])
    t = w(6, "como") - 0.05
    put("beto", t, 540, expr="worried", **SHRUG)
    lab("beto", t, 540, q=1.0, s=1.0)
    f.effect(t + 0.2, "sweat", B1[6] - t, x=620, y=G - 620, s=0.8)
    sh(t, B1[6], "sala", cl(540, z=2.0), push(cl(540, z=2.0), 1.06), cast=["beto"], props=["tg_beto"])
    ui(tag(w(6, "aluno"), B1[6], "ALUNO DESCONHECIDO"))
    RULES.append(rule(B0[5] + 0.05, B1[5],
                      "A PESSOA CONTINUA EXISTINDO NORMALMENTE, MAS PASSA A SER TRATADA COMO DESCONHECIDA"))

    # ===================================================================== 7. the documents (L7, L8)
    t = B0[7]
    put("beto", t, 540, expr="effort", hold=NA.documento, armR=60, elbR=100)
    bet.at(w(7, "documentos"), 0.25, "back", armR=95, elbR=60)
    sh(t, w(7, "documentos") - 0.05, "sala", two(540, z=1.2), push(two(540, z=1.2), 1.06), cast=["beto"])
    t = w(7, "documentos") - 0.05                                            # the ID card, name smudged
    put("beto", t, 540, expr="worried", hold=NA.documento, armR=95, elbR=60)
    sh(t, B1[7], "sala", (640, G - 560, 2.1), (640, G - 560, 2.2), cast=["beto"])
    sfx((t + 0.05, "ui_pop", 0.5))
    ui(tag(t + 0.1, B1[7], "DOCUMENTO"))
    t = B0[8]                                                                # nobody believes it
    for n, x in [("professora", 250), ("lucas", 540), ("professor", 830)]:
        put(n, t, x, y=G + (40 if n == "lucas" else 0), expr="smug", flip=1 if x < 540 else -1, **SHRUG)
        A[n].at(t + 0.3, 0.2, shake=0.5)
        A[n].at(t + 0.8, 0.2, shake=0.0)
    sh(t, B1[8], "sala", (540, G - 440, 1.05), (540, G - 440, 1.1), cast=["professora", "lucas", "professor"])
    ui(pow_(w(8, "ninguém"), B1[8], "NÃO!"))
    sfx((w(8, "ninguém"), "ui_error", 0.5))
    RULES.append(rule(B0[7] + 0.05, B1[7],
                      "DOCUMENTOS E FOTOGRAFIAS AINDA PODEM CONTER INFORMAÇÕES SOBRE A IDENTIDADE DA PESSOA"))

    # ===================================================================== 8-9. searching everywhere (L9 - L11)
    t = B0[9]
    put("beto", t, 540, expr="effort", hold=KA.lupa, armR=95, elbR=60, lean=10)
    bet.at(t + 0.6, 0.4, lean=-10, flip=-1)
    bet.at(t + 1.4, 0.4, lean=10, flip=1)
    bet.at(t + 2.2, 0.4, lean=-10, flip=-1)
    sh(t, B1[9], "room", two(540, z=1.2), push(two(540, z=1.2), 1.06), cast=["beto"])
    sfx((t + 0.1, "whoosh", 0.4), (t + 1.4, "whoosh", 0.4))
    BND = [B0[10], w(10, 3) - 0.05, w(10, 5) - 0.05, w(10, 8) - 0.05]       # clothes / notebooks / photos
    for k_, hold in enumerate([NA.camiseta, NA.caderno, NA.hold_familia]):
        t, t1 = BND[k_], BND[k_ + 1]
        put("beto", t, 540, expr="worried", hold=hold, armR=95, elbR=60)
        if k_ == 2:
            quest(t + 0.2, t1 - t, 540, s=0.9)
        sh(t, t1, "room", (600, G - 520, 1.8), (600, G - 520, 1.9), cast=["beto"])
        sfx((t + 0.05, "cloth" if k_ == 0 else "ui_pop", 0.4))
    t = w(10, "até") - 0.05                                                  # the social network: access denied
    put("beto", t, 540, expr="effort", hold=SN.celular, **HOLD)
    ui(NA.login(t + 0.1, B1[10] - 0.05, y=700))
    sh(t, B1[10], "room", (540, G - 620, 1.2), (540, G - 620, 1.25), cast=["beto"])
    sfx((t + 0.2, "beep", 0.3), ((t + B1[10]) / 2 + 0.05, "ui_error", 0.6))
    t = B0[11]                                                               # nothing works
    put("beto", t, 540, expr="sad", looky=0.5, squash=0.94)
    f.effect(t + 0.2, "sweat", B1[11] - t, x=620, y=G - 620, s=0.8)
    sh(t, B1[11], "room", cl(540, z=2.2), push(cl(540, z=2.2), 1.06), cast=["beto"])
    sfx((t + 0.2, "sad", 0.5))

    # ===================================================================== 10. the town gets suspicious (L12)
    t = B0[12]
    SUS = [("homem", 200), ("e5", 400), ("e7", 880)]
    for n, x in SUS:
        put(n, t, x, y=G + (40 if n == "e5" else 0), expr="smug", flip=1 if x < 540 else -1,
            lookx=0.6 if x < 540 else -0.6, **THINK)
    put("beto", t, 660, expr="worried", flip=-1, lookx=-0.3)
    lab("beto", t, 660, q=1.0)
    sh(t, w(12, "desconfiar") - 0.05, "bairro", (540, G - 440, 1.05), (540, G - 440, 1.1),
       cast=["beto"] + [n for n, _ in SUS], props=["tg_beto"])
    t = w(12, "desconfiar") - 0.05                                           # "I know you all!"
    put("beto", t, 540, expr="smile", **dict(POINT, armR=150))
    bet.talk(t + 0.1, w(12, "tentando") - 0.1)
    sh(t, w(12, "tentando") - 0.05, "bairro", two(540, z=1.2), push(two(540, z=1.2), 1.06), cast=["beto"],
       props=[bub("bconheco", t + 0.1, w(12, "tentando") - 0.05, 540, G - 760, s=0.5)])
    t = w(12, "tentando") - 0.05                                             # they point: impostor!
    for n, x in SUS:
        put(n, t, x - 60 if x < 540 else x, y=G + (40 if n == "e5" else 0), expr="angry",
            flip=1 if x < 540 else -1, **POINT)
    put("beto", t, 720, expr="shock", flip=-1, **ARMS_UP)
    sh(t, B1[12], "bairro", (540, G - 440, 1.05), (540, G - 440, 1.1), cast=["beto"] + [n for n, _ in SUS])
    ui(pow_(w(12, "passar"), B1[12], "IMPOSTOR!"))
    sfx((w(12, "passar"), "boom", 0.4))

    # ===================================================================== 11. alone (L13)
    t = B0[13]
    put("beto", t, 540, y=G + 60, expr="sad", looky=0.6, squash=0.82, lean=4)
    f.effect(t, "rain", B1[13] - t + 0.2, x=540, y=G - 800, s=1.2)
    ui(NA.suspense(t, B1[13], 140))
    sh(t, B1[13], "praca_noite", (540, G - 380, 1.3), (540, G - 380, 1.38), cast=["beto"])
    sfx((t + 0.1, "sad", 0.5))

    # ===================================================================== 12. the last hope: the old photo (L14)
    t = B0[14]
    put("beto", t, 540, expr="neutral", looky=0.3, hold=NA.hold_foto, armR=95, elbR=60)
    bet.at(w(14, "fotografia"), 0.3, expr="shock")
    f.effect(w(14, "fotografia"), "glow", B1[14] - w(14, "fotografia"), x=600, y=G - 560, s=0.9)
    ui(NA.suspense(t, B1[14], 120))
    sh(t, w(14, "sua") - 0.05, "room_night", two(540, z=1.3), push(two(540, z=1.3), 1.06), cast=["beto"])
    sfx((w(14, "fotografia"), "sparkle", 0.5))
    t = w(14, "sua") - 0.05                                                  # Beto with mom, long ago
    foto.at(t, 0, x=540, y=G - 380 + 260, s=2.2, flip=0.0)
    sh(t, B1[14], "room_night", (540, G - 380, 1.0), (540, G - 380, 1.04), cast=[], props=["foto"])

    # ===================================================================== 13. the name on the back (L15, L16)
    t = B0[15]
    foto.at(t, 0, x=540, y=G - 120, s=2.2, flip=0.0)
    foto.at(w(15, "verso"), 0.8, "ease", flip=1.0)
    ui(NA.suspense(t, B1[15], 120))
    sh(t, B1[15], "room_night", (540, G - 380, 1.0), (540, G - 380, 1.08), cast=[], props=["foto"])
    sfx((w(15, "verso"), "whoosh", 0.4), (w(15, "nome"), "rise", 0.5))
    t = B0[16]
    foto.at(t, 0, flip=1.0, s=2.6)
    f.effect(t, "rays", B1[16] - t + 0.3, x=540, y=G - 700, s=1.6)
    sh(t, B1[16], "room_night", (540, G - 380, 1.05), (540, G - 380, 1.12), cast=[], props=["foto"])
    ui(pow_(t + 0.05, B1[16], "BETO!"))
    sfx((t, "boom", 0.5), (t, "ui_confirm", 0.5))
    gone(foto, B1[16])

    # ===================================================================== 14. everyone remembers (L17, L18)
    t = B0[17]
    put("beto", t, 540, expr="joy", **ARMS_UP)
    lab("beto", t, 540, q=1.0, s=1.0)
    TG["beto"].at(w(17, "gritar"), 0.1, q=0.0)
    bet.talk(t + 0.1, B1[17] - 0.1)
    f.effect(w(17, "gritar"), "wave", 1.2, x=540, y=G - 600, s=1.4)
    f.effect(w(17, "gritar"), "puf", 0.5, x=540, y=G - 560, s=0.7)
    sh(t, B1[17], "praca", (540, G - 560, 1.6), (540, G - 560, 1.75), cast=["beto"], props=["tg_beto"])
    sfx((w(17, "gritar"), "ui_maximize", 0.6), (w(17, "gritar"), "sparkle", 0.6))
    t = B0[18]
    REC = [("lucas", 160), ("homem", 330), ("e5", 750), ("leticia", 920)]
    put("beto", t, 540, expr="joy", **ARMS_UP)
    lab("beto", t, 540)
    for n, x in REC:
        put(n, t, x, y=G + 30, expr="neutral", flip=1 if x < 540 else -1, lookx=0.6 if x < 540 else -0.6)
        A[n].at(w(18, "todos"), 0.3, "back", expr="joy", jump=40, **ARMS_UP)
        A[n].at(w(18, "todos") + 0.35, 0.2, jump=0)
    f.effect(w(18, "reconhecê-lo"), "confetti", 1.8, x=540, y=G - 900, s=1.3)
    sh(t, B1[18], "praca", (540, G - 440, 1.0), (540, G - 440, 1.08), cast=["beto"] + [n for n, _ in REC],
       props=["tg_beto"])
    sfx((w(18, "todos"), "applause", 0.5))
    RULES.append(rule(B0[17] + 0.05, B1[18],
                      "QUANDO A PESSOA CONSEGUE LEMBRAR E DIZER SEU PRÓPRIO NOME, TODOS VOLTAM A RECONHECÊ-LA"))

    # ===================================================================== 15. hugs... and a new problem (L19 - L22)
    t = B0[19]
    put("beto", t, 640, expr="joy", flip=-1)
    put("mae_beto", t, 60, expr="joy", lean=14, armL=150, elbL=10, armR=150, elbR=10)
    mae.walk(t, w(19, "abraçá-lo") - 0.05, 460, kind="run")
    mae.at(w(19, "abraçá-lo"), 0.25, lean=10, armL=75, elbL=70, armR=75, elbR=70)
    bet.at(w(19, "abraçá-lo"), 0.25, armL=75, elbL=70, armR=75, elbR=70)
    f.effect(w(19, "abraçá-lo"), "hearts", 1.4, x=560, y=G - 700, s=1.1)
    sh(t, w(19, "seus") - 0.05, "sala_casa", two(540, z=1.1), push(two(540, z=1.1), 1.06), cast=["beto", "mae_beto"])
    steps(t, w(19, "abraçá-lo") - 0.1, 0.12, 0.4)
    t = w(19, "seus") - 0.05                                                 # friends happy
    for n, x in [("lucas", 330), ("leticia", 750)]:
        put(n, t, x, expr="joy", flip=1 if x < 540 else -1, **ARMS_UP)
        A[n].at(t + 0.3, 0.2, jump=40)
        A[n].at(t + 0.6, 0.2, jump=0)
        lab(n, t, x)
    sh(t, w(19, "tudo") - 0.05, "sala_casa", two(540, z=1.1), push(two(540, z=1.1), 1.06), cast=["lucas", "leticia"],
       props=["tg_lucas", "tg_leticia"])
    t = w(19, "tudo") - 0.05                                                 # all back to normal
    put("beto", t, 600, expr="joy", flip=-1, armL=75, elbL=70, armR=75, elbR=70)
    put("mae_beto", t, 450, expr="joy", lean=8, armL=75, elbL=70, armR=75, elbR=70)
    lab("beto", t, 600)
    f.effect(t + 0.1, "sparkle", B1[19] - t, x=530, y=G - 650, s=1.1)
    sh(t, B1[19], "sala_casa", two(530, z=1.25), push(two(530, z=1.25), 1.06), cast=["beto", "mae_beto"],
       props=["tg_beto"])
    t = B0[20]                                                               # a sigh of relief
    put("beto", t, 540, expr="happy", looky=-0.2)
    bet.at(w(20, "respirou"), 0.6, "ease", squash=1.06, **ARMS_UP)
    bet.at(w(20, "aliviado"), 0.5, **REST)
    sh(t, w(20, "sua") - 0.05, "sala_casa", cl(540, z=2.1), push(cl(540, z=2.1), 1.06), cast=["beto"])
    sfx((w(20, "respirou"), "deflate", 0.4))
    t = w(20, "sua") - 0.05
    put("mae_beto", t, 540, expr="smile")
    mae.talk(w(20, "perguntou"), B1[20] - 0.1)
    sh(t, B1[20], "sala_casa", cl(540, "mae_beto", 2.0), push(cl(540, "mae_beto", 2.0), 1.06), cast=["mae_beto"])
    t = B0[21]                                                               # "do you remember MY name?"
    put("mae_beto", t, 600, expr="happy", flip=-1, lookx=-0.4)
    put("beto", t, 340, expr="smile", lookx=0.5)
    lab("mae", t, 600, "mae_beto")
    mae.talk(t + 0.1, B1[21] - 0.1)
    sh(t, B1[21], "sala_casa", two(470, z=1.25), push(two(470, z=1.25), 1.06), cast=["beto", "mae_beto"],
       props=["tg_mae", bub("bmeu", w(21, "lembra"), B1[21], 600, G - 900, side=-1, s=0.5)])
    t = B0[22]                                                               # frozen
    put("beto", t, 540, expr="shock", squash=0.95)
    bet.at(w(22, "paralisado"), 0.1, shake=0.6)
    f.effect(w(22, "ficou"), "sweat", END - w(22, "ficou"), x=620, y=G - 620, s=0.9)
    quest(w(22, "paralisado"), END - w(22, "paralisado"), 540)
    f.shake(w(22, "paralisado"), 0.3, 10)
    sh(t, END, "sala_casa", cl(540, z=2.3), push(cl(540, z=2.5), 1.04), cast=["beto"])
    sfx((w(22, "paralisado"), "boing", 0.6), (BLACK, "crickets", 0.5))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[3], "light"), (B0[11], "soft"), (B0[14], "dark"), (B0[17], "epic"), (B0[20], "light")]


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
