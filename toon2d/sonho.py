"""'Beto tinha vergonha de contar seu maior sonho!': in a town where everyone reaches their dream, Beto tells his
grandma he wants to be a doctor, but his real dream is making people happy with internet videos and buying his
hard-working mom her dream house. Emotional and inspiring. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice sonho && python -m toon2d.beto_voice sonho     word timings
python -m toon2d.sonho --check                                         check_*.jpg
python -m toon2d.sonho                                                 out.mp4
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
from . import sistema_art as SA
from . import sonho_art as SN
from .engine import Film, render
from .gfx import fill
from .vingadores import REST, ARMS_UP, POINT, THINK, PLEAD, push, rule, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "sonho")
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
LOOKS = SN.looks(SA.looks(ES.LOOKS))
CROWD = ["homem", "e5", "e7", "e3", "e1", "professora"]
HOLD = dict(armR=40, elbR=95)                                          # something held up in front


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "beto_medico", "mae_beto", "senhora", "medica", "astro", "jogador", "cantora", "chef", "e2",
              "filho"] + CROWD
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet, mae, avo = A["beto"], A["mae_beto"], A["senhora"]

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

    def foto(c, x, y):
        SN.retrato(c, x + 20, y + 150, s=0.5)

    bola = f.prop("bola", lambda c, x, y, s, rot: SN.bola_pe(c, x, y, s, rot), x=-3000, y=G - 40, s=0.7, rot=0.0,
                  z=200)
    tripe = f.prop("tripe", SN.tripe, x=-3000, y=G + 30, s=0.8, rec=1.0, z=-50)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=900)
           for k_, t_ in [("bmed", "EU QUERO SER MÉDICO!"), ("bvo", "O QUE VOCÊ QUER SER?")]}

    def bub(key, t0, t1, x, y, side=1, s=0.6):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    RULES = []

    # ===================================================================== 1. the city of dreams (L0)
    t = 0.0                                                                  # hook: everyone running to their goal
    for k, n in enumerate(["e2", "homem", "e5", "e7", "e1"]):
        x0 = 120 - k * 170
        put(n, t, x0, y=G + (k % 2) * 50, expr="effort" if k % 2 else "happy", lean=14)
        A[n].walk(t, w(0, "extremamente") - 0.05, x0 + 760, kind="run")
    f.effect(0.05, "speed", 2.0, x=540, y=G - 300, s=1.0)
    sh(t, w(0, "extremamente") - 0.05, "praca", (540, G - 440, 1.0), (620, G - 440, 1.06),
       cast=["e2", "homem", "e5", "e7", "e1"], e="out")
    steps(0.05, w(0, "extremamente") - 0.1, 0.1, 0.4)
    sfx((0.05, "whoosh", 0.7))
    t = w(0, "extremamente") - 0.05                                          # training hard: arms up, sweat, effort
    put("e2", t, 360, expr="effort", armL=95, elbL=-100, armR=95, elbR=-100)
    put("professora", t, 720, expr="proud", flip=-1, **POINT)
    A["e2"].at(t + 0.3, 0.2, jump=40)
    A["e2"].at(t + 0.55, 0.2, jump=0)
    f.effect(t + 0.2, "sweat", B1[0] - t, x=420, y=G - 620, s=0.8)
    sh(t, B1[0], "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["e2", "professora"])
    RULES.append(rule(0.05, B1[0], "TODAS AS PESSOAS POSSUEM OBJETIVOS E SONHOS"))

    # ===================================================================== 1b. hard work, chasing dreams (L1)
    t = B0[1]
    put("chef", t, 540, expr="effort", hold=AA.panela, armR=40, elbR=95)
    f.effect(t + 0.2, "sweat", 1.6, x=600, y=G - 640, s=0.8)
    f.effect(t + 0.1, "smoke", 1.6, x=640, y=G - 500, s=0.6)
    sh(t, w(1, "corriam") - 0.05, "kitchen", two(540, z=1.25), push(two(540, z=1.25), 1.06), cast=["chef"])
    sfx((t + 0.2, "metal", 0.3))
    t = w(1, "corriam") - 0.05                                               # running toward a shining star
    put("filho", t, 150, expr="joy", lean=14, armL=150, elbL=10)
    A["filho"].walk(t, w(1, "no") - 0.05, 700, kind="run")
    f.effect(t, "shine", w(1, "no") - t, x=930, y=G - 700, s=1.4)
    sh(t, w(1, "no") - 0.05, "street", (560, G - 420, 1.05), (640, G - 420, 1.1), cast=["filho"])
    steps(t, w(1, "no") - 0.1, 0.11, 0.4)
    t = w(1, "no") - 0.05                                                    # ...and they always made it
    for n, x in [("homem", 200), ("e5", 420), ("e7", 660), ("e1", 880)]:
        put(n, t, x, y=G + (40 if x in (420, 880) else 0), expr="joy", **ARMS_UP)
        A[n].at(t + 0.3, 0.2, jump=40)
        A[n].at(t + 0.55, 0.2, jump=0)
    f.effect(w(1, "conseguiam"), "confetti", 1.6, x=540, y=G - 900, s=1.2)
    sh(t, B1[1], "praca", (540, G - 440, 1.05), (540, G - 440, 1.1), cast=["homem", "e5", "e7", "e1"])
    sfx((w(1, "conseguiam"), "applause", 0.4), (w(1, "conseguiam"), "ui_confirm", 0.4))
    RULES += [rule(B0[1] + 0.05, w(1, "no") - 0.05, "TODOS SÃO EXTREMAMENTE DEDICADOS PARA ALCANÇAR AQUILO QUE DESEJAM"),
              rule(w(1, "no") - 0.05, B1[2], "AS PESSOAS DA CIDADE SEMPRE CONSEGUEM REALIZAR SEUS OBJETIVOS")]

    # ===================================================================== 2. astronaut (L2)
    t = B0[2]
    put("filho", t, 540, expr="happy", looky=-0.5, **THINK)
    f.effect(t + 0.2, "stars", 1.6, x=640, y=G - 760, s=0.9)
    sh(t, w(2, "astronauta") - 0.05, "praca", cl(540, "filho", 2.0), push(cl(540, "filho", 2.0), 1.06),
       cast=["filho"])
    t = w(2, "astronauta") - 0.05
    put("astro", t, 540, y=G - 120, expr="joy", **ARMS_UP)
    A["astro"].at(t, B1[2] - t, "lin", y=G - 260, lean=-8)
    f.effect(w(2, "viajar"), "sparkle", 1.4, x=540, y=G - 700, s=1.2)
    sh(t, B1[2], "space", (540, G - 620, 1.5), (540, G - 640, 1.6), cast=["astro"])
    sfx((t + 0.1, "rise", 0.5), (w(2, "espaço"), "sparkle", 0.5))

    # ===================================================================== 2b. football (L3)
    t = B0[3]
    put("jogador", t, 300, expr="effort")
    bola.at(t, 0, x=420, y=G - 40, rot=0.0, s=0.7)
    A["jogador"].at(w(3, "futebol") - 0.2, 0.2, "back", lean=-15, armL=60, armR=120)
    bola.at(w(3, "futebol"), 0.7, "out", x=1000, y=G - 380, rot=12.0, s=0.5)
    A["jogador"].at(w(3, "futebol") + 0.6, 0.25, "back", expr="joy", lean=0, jump=50, **ARMS_UP)
    A["jogador"].at(w(3, "futebol") + 0.9, 0.2, jump=0)
    sh(t, w(3, "e") - 0.05, "campo", (560, G - 430, 1.0), (600, G - 430, 1.05), cast=["jogador"], props=["bola"])
    sfx((w(3, "futebol"), "punch", 0.4), (w(3, "futebol") + 0.6, "laugh_crowd", 0.0),
        (w(3, "futebol") + 0.65, "applause", 0.6))
    gone(bola, w(3, "e") - 0.05)
    t = w(3, "e") - 0.05                                                     # the biggest clubs: the trophy
    put("jogador", t, 540, expr="joy", hold=SN.taca, armL=150, elbL=20, armR=150, elbR=20)
    f.effect(w(3, "maiores"), "confetti", 1.5, x=540, y=G - 900, s=1.2)
    f.effect(w(3, "maiores"), "rays", 1.8, x=540, y=G - 700, s=1.4)
    sh(t, B1[3], "campo", two(540, z=1.2), push(two(540, z=1.2), 1.06), cast=["jogador"])
    sfx((w(3, "maiores"), "ding", 0.5))

    # ===================================================================== 3. everyone celebrates (L4)
    t = B0[4]
    put("cantora", t, 540, expr="joy", **ARMS_UP)
    f.effect(t + 0.1, "sparkle", 1.4, x=540, y=G - 650, s=1.2)
    sh(t, w(4, "saber") - 0.05, "stage", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["cantora"])
    sfx((t + 0.1, "applause", 0.5))
    t = w(4, "saber") - 0.05
    for n, x in [("astro", 190), ("jogador", 400), ("cantora", 640), ("chef", 880)]:
        put(n, t, x, y=G + (40 if x in (400, 880) else 0), expr="joy", **ARMS_UP)
        A[n].at(t + 0.25 + x / 3000, 0.2, jump=45)
        A[n].at(t + 0.5 + x / 3000, 0.2, jump=0)
    f.effect(t + 0.1, "confetti", 2.0, x=540, y=G - 900, s=1.3)
    sh(t, B1[4], "praca", (540, G - 440, 1.05), (540, G - 440, 1.12), cast=["astro", "jogador", "cantora", "chef"])
    sfx((t + 0.1, "ui_confirm", 0.4))
    RULES.append(rule(B0[3] + 0.05, B1[4], "CADA PESSOA POSSUI UM SONHO DIFERENTE"))

    # ===================================================================== 4. grandma asks (L5, L6)
    t = B0[5]
    put("senhora", t, 360, expr="smile", lookx=0.5)
    put("beto", t, 720, expr="smile", flip=-1, lookx=-0.5)
    avo.talk(w(5, "perguntou"), B1[5] - 0.1)
    sh(t, B1[5], "sala_casa", two(540, z=1.1), push(two(540, z=1.1), 1.06), cast=["senhora", "beto"])
    ui(tag(t + 0.1, B1[5], "A AVÓ DE BETO"))
    t = B0[6]
    put("senhora", t, 540, expr="smile", lookx=0.3)
    avo.talk(t + 0.1, B1[6] - 0.1)
    bub("bvo", w(6, "o"), B1[6], 540, G - 880, s=0.5)
    sh(t, B1[6], "sala_casa", cl(540, "senhora", 2.0), push(cl(540, "senhora", 2.0), 1.06), cast=["senhora"],
       props=["bvo"])

    # ===================================================================== 5. Beto, embarrassed (L7, L8)
    t = B0[7]
    put("beto", t, 540, expr="worried", looky=0.5, lookx=-0.3, squash=0.95)
    bet.at(w(7, "vergonha"), 0.3, expr="sad", looky=0.6)
    f.effect(w(7, "vergonha"), "sweat", B1[7] - w(7, "vergonha"), x=620, y=G - 640, s=0.8)
    sh(t, B1[7], "sala_casa", cl(540, z=2.3), push(cl(540, z=2.3), 1.06), cast=["beto"])
    sfx((w(7, "vergonha"), "ui_question", 0.3))
    t = B0[8]
    put("senhora", t, 330, expr="smile", lookx=0.5)
    put("beto", t, 720, expr="smile", flip=-1, lookx=-0.4, looky=0.2, **POINT)
    bet.talk(w(8, "vó"), B1[8] - 0.1)
    bub("bmed", w(8, "eu"), B1[8], 720, G - 780, side=-1, s=0.5)
    sh(t, B1[8], "sala_casa", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["senhora", "beto"],
       props=["bmed"])

    # ===================================================================== 6. grandma's proud dream (L9)
    t = B0[9]
    put("senhora", t, 540, expr="joy")
    avo.at(w(9, "feliz") - 0.1, 0.3, "back", jump=40, **ARMS_UP)
    avo.at(w(9, "feliz") + 0.3, 0.2, jump=0)
    f.effect(w(9, "feliz"), "hearts", 1.4, x=540, y=G - 700, s=1.1)
    sh(t, w(9, "começou") - 0.05, "sala_casa", cl(540, "senhora", 1.9), push(cl(540, "senhora", 1.9), 1.06),
       cast=["senhora"])
    sfx((w(9, "feliz"), "sparkle", 0.5))
    t = w(9, "começou") - 0.05                                               # her dream: Beto the doctor
    put("beto_medico", t, 400, expr="proud", lookx=0.4)
    put("medica", t, 760, expr="smile", flip=-1, lookx=-0.4)
    ui(SN.sonhando(t, B1[9]))
    f.effect(w(9, "hospital"), "sparkle", 1.0, x=400, y=G - 700, s=1.0)
    sh(t, B1[9], "hospital", two(560, z=1.1), push(two(560, z=1.1), 1.06), cast=["beto_medico", "medica"])
    ui(name(w(9, "hospital") - 0.1, B1[9], "HOSPITAL"))
    sfx((t + 0.05, "rise", 0.4))

    # ===================================================================== 7. the real dream (L10, L11)
    t = B0[10]
    put("beto", t, 540, expr="neutral", looky=-0.4, lookx=0.3, **THINK)
    bet.at(w(10, "outro"), 0.4, expr="smile")
    f.effect(w(10, "outro"), "sparkle", 1.2, x=640, y=G - 760, s=1.0)
    sh(t, B1[10], "room_night", cl(540, z=2.2), push(cl(540, z=2.2), 1.06), cast=["beto"])
    sfx((w(10, "outro"), "sparkle", 0.5))
    RULES.append(rule(B0[10] + 0.05, B1[10], "BETO TAMBÉM POSSUI UM GRANDE SONHO, MAS TEM VERGONHA DE CONTAR"))
    t = B0[11]                                                               # followers climbing to millions
    put("beto", t, 540, expr="joy", hold=SN.celular, **HOLD)
    ui(SN.sonhando(t, B1[11], 0xFFF3BF))
    ui(SN.perfil(t + 0.1, w(11, "postar") - 0.05, 0, 2_500_000, y=700))
    sh(t, w(11, "postar") - 0.05, "room_night", (540, G - 600, 1.2), (540, G - 600, 1.25), cast=["beto"])
    sfx((t + 0.2, "coin", 0.3), (t + 0.9, "coin", 0.3), (t + 1.6, "coin", 0.3), (t + 2.3, "ding", 0.4))
    t = w(11, "postar") - 0.05                                               # recording videos
    put("beto", t, 380, expr="joy", **dict(ARMS_UP, armR=120))
    bet.talk(t + 0.1, w(11, "espalhar") - 0.1)
    tripe.at(t, 0, x=800, rec=1.0)
    sh(t, w(11, "espalhar") - 0.05, "room_night", (560, G - 440, 1.05), (560, G - 440, 1.1), cast=["beto"],
       props=["tripe"])
    ui(tag(t + 0.1, w(11, "espalhar") - 0.05, "GRAVANDO"))
    sfx((t + 0.05, "camera", 0.4))
    gone(tripe, w(11, "espalhar") - 0.05)
    t = w(11, "espalhar") - 0.05                                             # spreading joy: kind comments
    for n, x in [("e1", 300), ("e5", 780)]:
        put(n, t, x, y=G + 40, expr="joy", hold=SN.celular, flip=1 if x < 540 else -1, **HOLD)
        A[n].at(t + 0.4, 0.2, jump=30)
        A[n].at(t + 0.6, 0.2, jump=0)
    ui(SN.sonhando(t, B1[11], 0xFFF3BF))
    ui(SN.perfil(t, B1[11], 2_500_000, 3_000_000, y=640,
                 comments=[("AMEI SEU VÍDEO!", t + 0.4), ("VOCÊ ALEGROU MEU DIA!", t + 1.1),
                           ("RI MUITO!", t + 1.8)]))
    f.effect(t + 0.2, "hearts", B1[11] - t, x=540, y=G - 650, s=1.2)
    sh(t, B1[11], "street", (540, G - 680, 1.1), (540, G - 680, 1.14), cast=["e1", "e5"])
    sfx((t + 0.4, "ui_pop", 0.4), (t + 1.1, "ui_pop", 0.4), (t + 1.8, "ui_pop", 0.4), (t + 0.3, "laugh_crowd", 0.25))
    RULES += [rule(B0[11] + 0.05, w(11, "espalhar") - 0.05,
                   "O VERDADEIRO SONHO DE BETO É TRABALHAR CRIANDO CONTEÚDO PARA A INTERNET"),
              rule(w(11, "espalhar") - 0.05, B1[12], "BETO DESEJA ESPALHAR ALEGRIA ATRAVÉS DOS SEUS VÍDEOS")]

    # ===================================================================== 8. too shy to tell (L12)
    t = B0[12]
    put("mae_beto", t, 700, expr="smile", flip=-1, lookx=-0.5)
    put("senhora", t, 900, expr="smile", flip=-1, lookx=-0.5)
    put("beto", t, 120, expr="smile", lookx=0.5)
    bet.walk(t, t + 0.7, 360)
    bet.at(w(12, "contar") - 0.3, 0.2, **dict(POINT, armR=70, elbR=40))
    sh(t, w(12, "contar") - 0.05, "sala_casa", (540, G - 430, 1.05), (540, G - 430, 1.1),
       cast=["beto", "mae_beto", "senhora"])
    t = w(12, "contar") - 0.05                                               # ...he gives up
    put("beto", t, 540, expr="sad", looky=0.6, flip=-1, squash=0.95)
    sh(t, B1[12], "sala_casa", cl(540, z=2.2), push(cl(540, z=2.2), 1.06), cast=["beto"])
    sfx((t + 0.1, "sad", 0.4))

    # ===================================================================== 9. something more important (L13)
    t = B0[13]
    put("beto", t, 540, expr="sad", looky=0.4)
    bet.at(w(13, "coisa"), 0.4, expr="proud", looky=-0.3)
    f.effect(w(13, "coisa"), "sparkle", 1.0, x=620, y=G - 760, s=0.9)
    sh(t, w(13, "ainda") - 0.05, "room_night", cl(540, z=2.2), push(cl(540, z=2.2), 1.06), cast=["beto"])
    t = w(13, "ainda") - 0.05                                                # the dream house appears
    ui(SN.sonhando(t, B1[13]))
    f.effect(t + 0.1, "rays", B1[13] - t, x=540, y=G - 700, s=1.6)
    sh(t, B1[13], "house_dream", (540, G - 450, 0.95), (540, G - 450, 1.02), cast=[])
    sfx((t + 0.1, "rise", 0.5), (w(13, "importante"), "sparkle", 0.5))

    # ===================================================================== 10. mom and the dream house (L14)
    t = B0[14]
    put("beto", t, 330, expr="proud", **dict(POINT, armR=120))
    put("mae_beto", t, 720, expr="shock", flip=-1, lookx=-0.4)
    mae.at(w(14, "comprar"), 0.4, expr="teary", **PLEAD)
    ui(SN.sonhando(t, B1[14]))
    sh(t, w(14, "casa") - 0.05, "house_dream", two(540, z=1.1), push(two(540, z=1.1), 1.06), cast=["beto", "mae_beto"])
    t = w(14, "casa") - 0.05                                                 # she walks in, moved
    put("mae_beto", t, 380, expr="teary", lookx=0.4, **PLEAD)
    mae.walk(t + 0.1, B1[14], 620)
    f.effect(t + 0.2, "hearts", B1[14] - t, x=520, y=G - 700, s=1.1)
    sh(t, B1[14], "house_dream", (540, G - 420, 1.05), (560, G - 420, 1.1), cast=["mae_beto"])
    sfx((t + 0.2, "sparkle", 0.4))
    RULES.append(rule(B0[14] + 0.05, B1[15], "BETO TAMBÉM DESEJA COMPRAR A CASA DOS SONHOS DA MÃE"))

    # ===================================================================== 11. mom's hard life (L15)
    t = B0[15]
    put("mae_beto", t, 540, expr="worried", hold=AA.bandeja, armR=40, elbR=95)
    f.effect(t + 0.2, "sweat", 1.8, x=600, y=G - 640, s=0.8)
    ui(AA.memoria(t, w(15, "mas") - 0.05))
    sh(t, w(15, "trabalhando") - 0.05, "restaurant_busy", two(540, z=1.2), push(two(540, z=1.2), 1.06),
       cast=["mae_beto"])
    t = w(15, "trabalhando") - 0.05
    put("mae_beto", t, 540, expr="worried", hold=AA.vassoura, armR=40, elbR=60, lean=8)
    mae.at(t + 0.4, 0.3, lean=-6)
    mae.at(t + 0.8, 0.3, lean=8)
    f.effect(t + 0.2, "sweat", 1.4, x=600, y=G - 640, s=0.8)
    sh(t, w(15, "futuro") - 0.05, "street", two(540, z=1.2), push(two(540, z=1.2), 1.06), cast=["mae_beto"])
    sfx((t + 0.3, "cloth", 0.3))
    t = w(15, "futuro") - 0.05                                               # coming home late, tired
    put("mae_beto", t, 150, expr="sad", looky=0.5, lean=6, squash=0.94)
    mae.walk(t, w(15, "mas") - 0.05, 620)
    sh(t, w(15, "mas") - 0.05, "bairro_noite", (520, G - 430, 1.05), (560, G - 430, 1.1), cast=["mae_beto"])
    steps(t, w(15, "mas") - 0.1, 0.3, 0.3)
    t = w(15, "mas") - 0.05                                                  # the dream: Beto gives her the keys
    put("beto", t, 360, expr="proud", hold=SN.chave, lookx=0.5, **HOLD)
    put("mae_beto", t, 720, expr="teary", flip=-1, lookx=-0.5, **PLEAD)
    mae.at(w(15, "realizar"), 0.4, expr="joy", **ARMS_UP)
    ui(SN.sonhando(t, B1[15]))
    f.effect(w(15, "realizar"), "sparkle", 1.4, x=540, y=G - 650, s=1.2)
    sh(t, B1[15], "house_dream", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "mae_beto"])
    sfx((w(15, "realizar"), "ding", 0.5))

    # ===================================================================== 12. the promise / the truth (L16, L17)
    t = B0[16]
    put("beto", t, 540, expr="teary", hold=foto, looky=0.2, **HOLD)
    f.effect(t + 0.3, "sparkle", 1.0, x=600, y=G - 560, s=0.9)
    sh(t, w(16, "olha") - 0.05, "room_night", (560, G - 560, 1.6), (560, G - 560, 1.68), cast=["beto"])
    t = w(16, "olha") - 0.05                                                 # he looks at the camera
    put("beto", t, 540, expr="neutral", lookx=0.6)
    bet.at(w(16, "câmera") - 0.2, 0.4, lookx=0.0, looky=0.0, expr="smile")
    sh(t, B1[16], "room_night", cl(540, z=2.3), push(cl(540, z=2.4), 1.06), cast=["beto"])
    t = B0[17]
    put("beto", t, 540, expr="teary", lookx=0.0, looky=0.0)
    bet.talk(w(17, "na"), LN[17]["words"][-1][2])
    bet.at(LN[17]["words"][-1][2], 0.4, expr="smile")
    ui(SN.flash_foto(t, END + 1))
    sh(t, END, "room_night", cl(540, z=2.4), push(cl(540, z=2.5), 1.04), cast=["beto"])
    sfx((BLACK, "sparkle", 0.3))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[5], "soft"), (B0[11], "light"), (B0[12], "soft"), (B0[14], "light"), (B0[15], "soft")]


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
