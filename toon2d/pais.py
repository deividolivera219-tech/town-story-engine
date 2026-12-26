"""'Nessa cidade, os pais escolhiam absolutamente tudo pelos filhos!': clothes, haircuts, friends, food,
professions... Beto tries his own outfit, gets swapped back, tries to escape (the gate needs parents'
authorization), starts a kids' protest that the parents take over, and mom reveals she already chose his bride.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice pais && python -m toon2d.beto_voice pais      word timings
python -m toon2d.pais --check                                          check_*.jpg
python -m toon2d.pais                                                  out.mp4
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
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "pais")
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
LOOKS = PI.looks(FA.looks(AL.looks(PA.looks(dict(ES.LOOKS)))))
HOLD = dict(armR=40, elbR=95)
SIGN = dict(armR=150, elbR=10)                                              # sign raised over the head
LIE = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80, expr="dizzy")




def escuro(t0, t1, a=255, fade=0.3):
    def fn(c, t):
        k = min(1.0, (t - t0) / fade) if fade > 0 else 1.0
        c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(Color=skia.Color(0, 0, 0, int(a * k))))
    return (t0, t1, fn)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "beto_estilo", "beto_certinho", "mae_beto", "pai", "mae", "alfredo", "garota", "filho",
              "filho_careca", "filha", "lucas", "e1", "e2", "senhora", "professora"]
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

    def swap(a, b, t, x, s=1.0, **kw):
        """Puff: a turns into b (new clothes / new haircut)."""
        gone(a, t)
        put(b, t, x, **kw)
        f.effect(t - 0.05, "puf", 0.45, x=x, y=G - 450, s=s)
        f.effect(t, "sparkle", 0.6, x=x, y=G - 600, s=1.0)
        sfx((t - 0.05, "ui_pop", 0.6), (t, "pop", 0.5))

    BAL = {k_: f.prop(k_, PI.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bveste", "VESTE ISSO!"), ("bamigo", "ESSE AMIGO NÃO!"), ("bnamo", "ELE É O SEU|NAMORADO!"),
                          ("bbroc", "BRÓCOLIS!"), ("btroca", "TROCA AGORA!"), ("bpq", "POR QUE EU NÃO|POSSO DECIDIR?!"),
                          ("bsabe", "A MAMÃE SABE|O QUE É MELHOR!"), ("bsabe2", "A MAMÃE SABE|O QUE É MELHOR!"), ("bastro", "MAS EU QUERIA SER|ASTRONAUTA..."),
                          ("bshh", "SHHH..."), ("bnos", "NÓS QUEREMOS|ESCOLHER!"), ("bfeliz", "O BETO ESTÁ|MUITO FELIZ!"),
                          ("bnoiva", "JÁ ESCOLHI|SUA NOIVA!"), ("boi", "OI, AMORZINHO!"),
                          ("bagradecer", "VOCÊ VAI ME|AGRADECER QUANDO|CRESCER!")]}

    def bub(key, t0, t1, sx, sy, side=1, s=0.8):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    mesa = f.prop("mesa", ES.mesa, x=-3000, y=G + 170, s=1.0, z=100)
    prato = f.prop("prato", PI.prato, x=-3000, y=G - 100, s=1.0, k=0.0, z=400)
    portao = f.prop("portao", PI.portao, x=-3000, y=G + 10, s=1.0, z=-200)
    big = f.prop("big", PI.contrato_big, x=-3000, y=G - 560, s=1.0, r=0.0, z=900)
    SIGN_K = [PI.cartaz_f(["ABAIXO PAIS", "CONTROLADORES!"], 0xFFF3BF), PI.cartaz_f(["EU ESCOLHO!"], 0xD3F9D8),
              PI.cartaz_f(["NOSSA VIDA!"], 0xE7F5FF, stick=250), PI.cartaz_f(["LIBERDADE!"], 0xFFE3E3, stick=250)]
    SIGN_P = [PI.cartaz_f(["EU AMO", "A MAMÃE!"], 0xFFDEEB), PI.cartaz_f(["PAPAI SABE", "TUDO!"], 0xFFDEEB, stick=250),
              PI.cartaz_f(["EU AMO", "REGRAS!"], 0xFFDEEB), PI.cartaz_f(["OBEDEÇO", "SEMPRE!"], 0xFFDEEB, stick=250)]
    RULES = []

    # ===================================================================== 1. hook: mom swaps Beto's clothes (L0)
    put("beto_estilo", 0.0, 330, expr="proud", **ARMS_UP)
    put("mae_beto", 0.0, 1150, expr="angry", flip=-1, hold=PI.cabide, **HOLD)
    A["mae_beto"].walk(0.05, 0.5, 780)
    sfx((0.05, "boing", 0.5))
    steps(0.05, 0.5, 0.12, 0.4, "step_wood")
    A["mae_beto"].talk(0.5, 1.2)
    bub("bveste", 0.45, 1.25, 700, 560, side=-1, s=1.0)
    A["beto_estilo"].at(0.5, 0.2, **dict(REST, expr="shock"))
    swap("beto_estilo", "beto_certinho", 1.25, 330, expr="shock")
    A["mae_beto"].at(1.25, 0.2, **dict(REST, expr="joy", hold=None))
    f.shake(1.25, 0.4, 8)
    m = 2.05
    sh(0.0, m, "quarto", two(560, z=1.0), push(two(560, z=1.0), 1.08), cast=PEOPLE)
    put("beto_certinho", m, 540, expr="angry", **FISTS)
    A["beto_certinho"].at(m + 0.3, 0.2, shake=0.4)
    sh(m, 4.0, "quarto", cl(540, "beto", 1.7), cl(540, "beto", 2.0), cast=PEOPLE)
    ui(pow_(m + 0.1, 4.0, "INDIGNADO!"))
    sfx((m + 0.1, "zap", 0.4))
    clear(4.0)
    put("pai", 4.0, 200, expr="angry", lookx=0.6, **POINT)
    put("filho", 4.0, 420, expr="sad", flip=-1)
    put("mae", 4.0, 880, expr="smug", flip=-1, hold=PI.lista, **HOLD)
    put("filha", 4.0, 660, expr="cry")
    sh(4.0, B1[0], "praca", two(540, z=0.95), push(two(540, z=0.95), 1.05), cast=PEOPLE)
    RULES.append(rule(0.05, B1[0], "TODOS OS PAIS PODEM ESCOLHER O QUE OS FILHOS DEVEM FAZER"))

    # ===================================================================== 2. clothes, friends, hair, dating (L1)
    t = B0[1]
    m1, m2, m3 = w(1, "os") - 0.1, w(1, "o") - 0.1, w(1, "e") + 0.1
    clear(t)
    put("mae", t, 300, expr="smug", lookx=0.6, hold=PI.cabide, **HOLD)
    put("filha", t, 760, expr="shock", flip=-1)
    sh(t, m1, "quarto", two(540, z=1.0), cast=PEOPLE)
    sfx((t + 0.1, "pop", 0.4))
    clear(m1)
    put("pai", m1, 260, expr="angry", lookx=0.6, **POINT)
    put("filho", m1, 540, expr="sad", flip=-1)
    put("lucas", m1, 860, expr="sad", flip=-1)
    A["pai"].talk(m1 + 0.05, m2 - 0.1)
    sh(m1, m2, "praca", two(560, z=0.95), cast=PEOPLE)
    bub("bamigo", m1 + 0.02, m2, 400, 560, side=1, s=1.0)
    clear(m2)
    put("pai", m2, 330, expr="smug", lookx=0.6, hold=PI.tesoura, **HOLD)
    put("filho", m2, 720, expr="worried", flip=-1)
    swap("filho", "filho_careca", m2 + 0.5, 720, expr="cry", flip=-1)
    sh(m2, m3, "sala_casa", two(540, z=1.05), cast=PEOPLE)
    sfx((m2 + 0.3, "rip", 0.5))
    clear(m3)
    put("mae", m3, 220, expr="joy", lookx=0.6, **POINT)
    put("filha", m3, 520, expr="shock", flip=-1)
    put("lucas", m3, 860, expr="worried", flip=-1)
    f.effect(m3 + 0.4, "hearts", B1[1] - m3 - 0.4, x=690, y=G - 700, s=0.9)
    A["mae"].talk(m3 + 0.1, B1[1] - 0.3)
    sh(m3, B1[1], "praca", two(540, z=0.95), push(two(540, z=0.95), 1.05), cast=PEOPLE)
    bub("bnamo", m3 + 0.1, B1[1], 380, 560, side=1, s=1.0)
    RULES.append(rule(t, m3, "OS PAIS ESCOLHEM AS ROUPAS E OS CORTES DE CABELO DOS FILHOS"))
    RULES.append(rule(m3, B1[1], "OS PAIS PODEM DECIDIR QUEM SERÃO OS AMIGOS DOS FILHOS"))

    # ===================================================================== 3. breakfast: mom swaps the plate (L2)
    t = B0[2]
    m = w(2, "mãe") - 0.1
    m2 = w(2, "comer") - 0.1
    clear(t)
    mesa.at(t, 0, x=540)
    prato.at(t, 0, x=540, k=0.0)
    put("beto_certinho", t, 540, expr="smug", looky=0.4)
    A["beto_certinho"].at(t + 0.9, 0.3, expr="joy")
    sh(t, m, "kitchen", (540, G - 420, 1.6), (540, G - 420, 1.75), cast=["beto_certinho"], props=["mesa", "prato"])
    put("beto_certinho", m, 380, expr="joy")
    put("mae_beto", m, 760, expr="smug", flip=-1, **POINT)
    prato.at(m + 0.5, 0, k=1.0)
    f.effect(m + 0.45, "puf", 0.4, x=540, y=G - 140, s=0.6)
    sfx((m + 0.45, "ui_pop", 0.6))
    A["beto_certinho"].at(m + 0.55, 0.2, expr="shock")
    A["mae_beto"].talk(m + 0.5, m2 - 0.2)
    sh(m, m2, "kitchen", (560, G - 500, 1.0), (560, G - 500, 1.06), cast=["beto_certinho", "mae_beto"],
       props=["mesa", "prato"])
    bub("bbroc", m + 0.5, m2, 720, 560, side=-1, s=1.0)
    put("beto_certinho", m2, 540, expr="cry")
    gone("mae_beto", m2)
    sh(m2, B1[2], "kitchen", (540, G - 300, 1.9), (540, G - 300, 2.1), cast=["beto_certinho"], props=["mesa", "prato"])
    ui(pow_(m2 + 0.1, B1[2], "ECA!"))
    sfx((m2 + 0.1, "sad", 0.5))
    mesa.at(B1[2], 0, x=-3000)
    prato.at(B1[2], 0, x=-3000)

    # ===================================================================== 4. Beto picks his own clothes (L3)
    t = B0[3]
    m = w(3, "roupa") - 0.1
    clear(t)
    put("beto_certinho", t, 540, expr="effort", **FISTS)
    sh(t, m, "quarto", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=PEOPLE)
    swap("beto_certinho", "beto_estilo", m + 0.15, 540, expr="proud", **ARMS_UP)
    f.effect(m + 0.2, "rays", 1.2, x=540, y=G - 650, s=1.0)
    m2 = w(3, "tinha") - 0.1
    sh(m, m2, "quarto", two(540, z=1.0), cast=PEOPLE)
    put("beto_estilo", m2, 250, expr="smug", lookx=0.6)
    A["beto_estilo"].walk(m2 + 0.05, B1[3], 600)
    steps(m2 + 0.05, B1[3], 0.3, 0.3, "step_wood")
    sh(m2, B1[3], "sala_casa", two(480, z=1.0), cast=PEOPLE)
    ui(tag(m + 0.2, B1[3], "MEU ESTILO!"))

    # ===================================================================== 5. mom makes him change (L4)
    t = B0[4]
    m1, m2, m3 = w(4, "olhou") - 0.1, w(4, "obrigou") - 0.1, w(4, "trocar") - 0.05
    put("beto_estilo", t, 400, expr="smug")
    put("mae_beto", t, 1200, expr="angry", flip=-1)
    A["mae_beto"].walk(w(4, "apareceu") - 0.2, m1, 820)
    A["beto_estilo"].at(w(4, "apareceu"), 0.2, expr="shock")
    sfx((w(4, "apareceu"), "boing", 0.5))
    sh(t, m1, "sala_casa", two(600, z=0.95), cast=PEOPLE)
    put("mae_beto", m1, 540, expr="angry", looky=0.2)
    sh(m1, m2, "sala_casa", cl(540, "mae_beto", 1.7), cl(540, "mae_beto", 1.9), cast=["mae_beto"])
    sfx((m1 + 0.2, "ui_error", 0.5))
    put("beto_estilo", m2, 330, expr="worried")
    put("mae_beto", m2, 760, expr="angry", flip=-1, hold=PI.cabide, **HOLD)
    A["mae_beto"].talk(m2 + 0.05, m3)
    bub("btroca", m2 + 0.05, m3 + 0.4, 700, 560, side=-1, s=1.0)
    swap("beto_estilo", "beto_certinho", m3 + 0.2, 330, expr="cry")
    f.shake(m3 + 0.2, 0.4, 8)
    sh(m2, B1[4], "sala_casa", two(540, z=1.0), push(two(540, z=1.0), 1.05), cast=PEOPLE)

    # ===================================================================== 6. the revolt (L5)
    t = B0[5]
    m = w(5, "perguntou") - 0.1
    clear(t)
    put("beto_certinho", t, 540, expr="angry", **FISTS)
    A["beto_certinho"].at(t + 0.3, 0.2, shake=0.5)
    f.shake(t + 0.3, 0.5, 10)
    sh(t, m, "sala_casa", cl(540, "beto", 1.7), cl(540, "beto", 2.0), cast=["beto_certinho"])
    ui(pow_(t + 0.3, m, "REVOLTADO!"))
    sfx((t + 0.3, "boom", 0.4))
    put("beto_certinho", m, 320, expr="angry", lookx=0.6, **FISTS)
    put("mae_beto", m, 780, expr="neutral", flip=-1)
    A["beto_certinho"].talk(m + 0.05, B1[5] - 0.2)
    sh(m, B1[5], "sala_casa", two(540, z=1.0), push(two(540, z=1.0), 1.05), cast=PEOPLE)
    bub("bpq", m + 0.05, B1[5], 440, 560, side=1, s=1.0)

    # ===================================================================== 7. "mom knows best" (L6)
    t = B0[6]
    m = w(6, "sabia") - 0.1
    put("mae_beto", t, 540, expr="smug", **POINT)
    gone("beto_certinho", t)
    A["mae_beto"].talk(t + 0.6, m)
    sh(t, m, "sala_casa", cl(540, "mae_beto", 1.6), cl(540, "mae_beto", 1.8), cast=["mae_beto"])
    bub("bsabe", t + 0.5, m, 540, 520, side=1, s=1.0)
    put("beto_certinho", m, 360, expr="sad", looky=0.3)
    put("mae_beto", m, 760, expr="joy", flip=-1, armR=100, elbR=40)
    f.effect(m + 0.2, "hearts", 1.2, x=760, y=G - 900, s=0.7)
    sh(m, B1[6], "sala_casa", two(560, z=1.0), cast=PEOPLE)
    bub("bsabe2", m, B1[6], 680, 560, side=-1, s=1.0)
    RULES.append(rule(t, B1[6], "OS PAIS ACREDITAM QUE ESTÃO FAZENDO O MELHOR PARA OS FILHOS"))

    # ===================================================================== 8. Alfredo's chosen profession (L7)
    t = B0[7]
    m = w(7, "porque") - 0.1
    m2 = w(7, "futura") - 0.1
    clear(t)
    put("pai", t, 260, expr="smug", lookx=0.6, hold=PI.profissao, **HOLD)
    put("alfredo", t, 620, expr="sad")
    put("mae", t, 900, expr="smug", flip=-1, **POINT)
    sh(t, m, "garden", two(540, z=0.95), cast=PEOPLE)
    put("pai", m, 300, expr="smug", lookx=0.6, hold=PI.profissao, **HOLD)
    put("alfredo", m, 820, expr="worried", flip=-1)
    gone("mae", m)
    sh(m, m2, "garden", two(540, z=1.05), cast=PEOPLE)
    sfx((w(7, "escolhido"), "metal", 0.4))
    clear(m2)
    put("alfredo", m2, 540, expr="cry")
    sh(m2, B1[7], "garden", cl(540, "alfredo", 1.7), cl(540, "alfredo", 1.9), cast=["alfredo"])
    bub("bastro", m2 + 0.05, B1[7], 540, 500, side=1, s=1.0)
    sfx((m2 + 0.1, "sad", 0.4))
    RULES.append(rule(t, B1[7], "OS PAIS PODEM ESCOLHER A PROFISSÃO E O FUTURO DOS FILHOS"))

    # ===================================================================== 9. Beto decides to escape (L8)
    t = B0[8]
    m = w(8, "escapar") - 0.1
    clear(t)
    put("beto_certinho", t, 540, expr="angry", lookx=0.4)
    A["beto_certinho"].at(t + 0.5, 0.2, **FISTS)
    sh(t, m, "quarto", cl(540, "beto", 1.8), cl(540, "beto", 2.1), cast=["beto_certinho"])
    sfx((t + 0.5, "rise", 0.5))
    put("beto_certinho", m, 540, expr="effort", hold=PI.mochila, **HOLD)
    f.effect(m + 0.1, "speed", 0.8, x=540, y=G - 500, s=1.0)
    sh(m, B1[8], "quarto", two(540, z=1.05), cast=PEOPLE)
    ui(tag(m + 0.05, B1[8], "PLANO DE FUGA!"))
    sfx((m + 0.1, "rip", 0.4))

    # ===================================================================== 10. sneaking out (L9)
    t = B0[9]
    m = w(9, "tentou") - 0.1
    put("beto_certinho", t, 200, expr="worried", lookx=0.6, hold=PI.mochila, **dict(HOLD, squash=0.88, lean=10))
    A["beto_certinho"].walk(t + 0.1, m, 560)
    steps(t + 0.1, m, 0.4, 0.2, "step_wood")
    sh(t, m, "sala_casa", two(460, z=1.0), cast=PEOPLE)
    bub("bshh", t + 0.2, m, 400, 620, side=1, s=1.0)
    put("beto_certinho", m, 540, expr="worried", lookx=-0.6, hold=PI.mochila, **dict(HOLD, squash=0.88, lean=10))
    sh(m, B1[9], "sala_casa", cl(540, "beto", 1.8), cl(540, "beto", 2.0), cast=["beto_certinho"])
    sfx((m + 0.2, "ui_question", 0.4))

    # ===================================================================== 11. the gate needs authorization (L10)
    t = B0[10]
    m1 = w(10, "descobriu") - 0.1
    m2 = w(10, "pais") - 0.1
    portao.at(t, 0, x=640)
    put("beto_certinho", t, 60, expr="joy", hold=PI.mochila, **HOLD)
    A["beto_certinho"].walk(t + 0.1, w(10, "portão"), 360)
    steps(t + 0.1, w(10, "portão"), 0.15, 0.4)
    A["beto_certinho"].at(w(10, "portão") + 0.05, 0.15, expr="dizzy", lean=-12)
    f.effect(w(10, "portão") + 0.05, "burst", 0.4, x=420, y=G - 500, s=0.7)
    sfx((w(10, "portão") + 0.05, "metal_heavy", 0.6))
    sh(t, m1, "driveway", two(460, z=0.9), cast=PEOPLE, props=["portao"])
    sh(m1, m2, "driveway", (640, G - 960, 1.3), (640, G - 960, 1.4), props=["portao"])
    ui(pow_(w(10, "autorização"), m2, "PROIBIDO!"))
    sfx((m1 + 0.2, "ui_error", 0.5))
    put("beto_certinho", m2, 540, expr="shock")
    sh(m2, B1[10], "driveway", cl(540, "beto", 1.8), cl(540, "beto", 2.1), cast=["beto_certinho"])
    portao.at(B1[10], 0, x=-3000)
    RULES.append(rule(m2, B1[10], "OS FILHOS PRECISAM DE AUTORIZAÇÃO PARA TOMAR DETERMINADAS DECISÕES"))

    # ===================================================================== 12. the protest idea (L11)
    t = B0[11]
    m1 = w(11, "resolveu") - 0.1
    m2 = w(11, "contra") - 0.1
    clear(t)
    put("beto_certinho", t, 540, expr="cry")
    sh(t, m1, "street", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto_certinho"])
    put("beto_certinho", m1, 540, expr="joy", **ARMS_UP)
    f.effect(m1 + 0.1, "rays", m2 - m1, x=540, y=G - 650, s=1.0)
    sh(m1, m2, "street", cl(540, "beto", 1.5), cl(540, "beto", 1.7), cast=["beto_certinho"])
    ui(pow_(m1 + 0.1, m2, "IDEIA!"))
    sfx((m1 + 0.1, "ding", 0.6))
    put("beto_certinho", m2, 540, expr="angry", hold=SIGN_K[0], **SIGN)
    A["beto_certinho"].talk(m2 + 0.1, B1[11] - 0.2)
    sh(m2, B1[11], "praca", (540, G - 560, 1.15), (540, G - 560, 1.22), cast=["beto_certinho"])

    # ===================================================================== 13. the kids' protest (L12)
    t = B0[12]
    m = w(12, "exigir") - 0.1
    KIDS = [("garota", 160), ("alfredo", 390), ("beto_certinho", 620), ("filha", 850)]
    kid_sign = {"garota": SIGN_K[1], "alfredo": SIGN_K[2], "beto_certinho": SIGN_K[0], "filha": SIGN_K[3]}
    for k_, (n, x) in enumerate(KIDS):
        put(n, t, x, expr="angry", flip=1, hold=kid_sign[n], **SIGN)
        for j in range(6):                                                    # bouncing chant
            A[n].at(t + 0.25 + j * 0.9 + k_ * 0.1, 0.2, y=G - 30)
            A[n].at(t + 0.45 + j * 0.9 + k_ * 0.1, 0.2, y=G)
    sh(t, m, "praca", (505, G - 640, 0.92), (505, G - 640, 0.96), cast=PEOPLE)
    sfx((t + 0.2, "laugh_crowd", 0.3), (t + 0.2, "rise", 0.4))
    for n in ("garota", "filha"):
        gone(n, m)
    put("alfredo", m, 330, expr="angry", hold=kid_sign["alfredo"], **SIGN)
    put("beto_certinho", m, 720, expr="angry", hold=kid_sign["beto_certinho"], **SIGN)
    for n in ("alfredo", "beto_certinho"):
        A[n].talk(m + 0.1, B1[12] - 0.2)
    sh(m, B1[12], "praca", (540, G - 600, 1.0), (540, G - 600, 1.06), cast=PEOPLE)
    bub("bnos", m + 0.1, B1[12], 540, 330, side=1, s=1.0)

    # ===================================================================== 14. the parents pick the signs (L13)
    t = B0[13]
    m1 = w(13, "começaram") - 0.1
    m2 = w(13, "cartazes") - 0.1
    clear(t)
    for n, x0, x1, fl in (("mae_beto", 1250, 760, -1), ("pai", -200, 320, 1)):
        put(n, t, x0, expr="smug", flip=fl)
        A[n].walk(t + 0.05, m1, x1)
    steps(t + 0.05, m1, 0.15, 0.4)
    sh(t, m1, "praca", (540, G - 600, 0.85), (540, G - 600, 0.9), cast=PEOPLE)
    ui(pow_(t + 0.2, m1, "OS PAIS!"))
    sfx((t + 0.2, "boing", 0.5))
    clear(m1)
    for k_, (n, x) in enumerate([("garota", 160), ("alfredo", 390), ("beto_certinho", 620), ("filha", 850)]):
        put(n, m1, x, expr="angry", flip=1, hold=kid_sign[n], **SIGN)
        ts = m1 + 0.3 + k_ * 0.35
        A[n].at(ts, 0, expr="shock", hold=SIGN_P[k_])
        f.effect(ts - 0.05, "puf", 0.35, x=x, y=G - 750, s=0.6)
        sfx((ts - 0.05, "ui_pop", 0.5))
    sh(m1, m2, "praca", (505, G - 640, 0.92), (505, G - 640, 0.96), cast=PEOPLE)
    clear(m2)
    put("mae_beto", m2, 300, expr="joy", lookx=0.6, **POINT)
    put("beto_certinho", m2, 760, expr="cry", flip=-1, hold=SIGN_P[0], **SIGN)
    sh(m2, B1[13], "praca", (540, G - 560, 1.05), (540, G - 560, 1.1), cast=PEOPLE)
    ui(tag(m2 + 0.05, B1[13], "APROVADO PELA MAMÃE"))
    sfx((m2 + 0.1, "laugh_crowd", 0.3))

    # ===================================================================== 15. mom takes the microphone (L14)
    t = B0[14]
    m = w(14, "completamente") - 0.1
    clear(t)
    put("beto_certinho", t, 540, expr="angry", hold=PI.microfone, **HOLD)
    A["beto_certinho"].talk(t + 0.1, m)
    sh(t, m, "praca", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto_certinho"])
    put("beto_certinho", m, 320, expr="angry", **FISTS)
    put("mae_beto", m, 760, expr="joy", flip=-1, hold=PI.microfone, **HOLD)
    A["beto_certinho"].at(m + 0.6, 0.2, shake=0.5)
    A["mae_beto"].talk(m + 0.1, B1[14] - 0.1)
    f.shake(m + 0.6, 0.6, 8)
    sh(m, B1[14], "praca", two(540, z=1.0), cast=PEOPLE)
    bub("bfeliz", m + 0.1, B1[14], 700, 560, side=-1, s=1.0)
    sfx((m + 0.6, "zap", 0.5))

    # ===================================================================== 16. the mysterious document (L15)
    t = B0[15]
    m1 = w(15, "documento") - 0.1
    m2 = w(15, "anunciou") - 0.1
    clear(t)
    put("mae_beto", t, 1150, expr="smug", flip=-1, hold=PI.contrato, **HOLD)
    A["mae_beto"].walk(t + 0.05, m1 - 0.3, 700)
    put("beto_certinho", t, 320, expr="worried", lookx=0.6)
    sh(t, m1, "praca", two(560, z=1.0), cast=PEOPLE)
    ui(NA.suspense(t, B1[15], 90))
    put("mae_beto", m1, 540, expr="smug", hold=PI.contrato, **HOLD)
    sh(m1, m2, "praca", (560, G - 620, 1.8), (560, G - 620, 2.0), cast=["mae_beto"])
    sfx((m1 + 0.1, "ui_drop", 0.5))
    put("beto_certinho", m2, 320, expr="shock", lookx=0.6)
    put("mae_beto", m2, 760, expr="joy", flip=-1, hold=PI.contrato, **HOLD)
    A["mae_beto"].talk(m2 + 0.05, B1[15] - 0.2)
    f.effect(m2 + 0.4, "hearts", B1[15] - m2 - 0.4, x=760, y=G - 950, s=0.8)
    sh(m2, B1[15], "praca", two(540, z=1.0), push(two(540, z=1.0), 1.08), cast=PEOPLE)
    bub("bnoiva", m2 + 0.05, B1[15], 700, 540, side=-1, s=1.0)
    sfx((w(15, "casar"), "boom", 0.4))

    # ===================================================================== 17. the name... and the scream (L16 + end)
    t = B0[16]
    m1 = w(16, "documento") + 0.3                                             # Beto grabs it
    m2 = w(16, "nome") - 0.12                                                 # reveal
    m3 = w(16, "ficou") - 0.1
    m4 = BLACK - 1.8
    clear(t)
    put("mae_beto", t, 760, expr="smug", flip=-1, hold=PI.contrato, **HOLD)
    put("beto_certinho", t, 320, expr="angry", lookx=0.6, **PLEAD)
    A["mae_beto"].at(t + 0.4, 0, **dict(REST, hold=None))
    A["beto_certinho"].at(t + 0.4, 0, expr="shock", hold=PI.contrato, **HOLD)
    f.effect(t + 0.35, "speed", 0.4, x=540, y=G - 500, s=0.8)
    sfx((t + 0.35, "rip", 0.5))
    sh(t, m1, "praca", two(540, z=1.05), cast=PEOPLE)
    clear(m1)
    big.at(m1, 0, x=540, r=0.0, s=0.9)
    big.at(m2, 0.3, "back", r=1.0, s=0.95)
    sh(m1, m2, "praca", (540, G - 560, 1.0), (540, G - 560, 1.04), props=["big"])
    ui(NA.suspense(m1, m2, 140))
    sh(m2, m3, "praca", (540, G - 560, 1.0), (540, G - 560, 1.1), props=["big"])
    f.effect(m2 + 0.1, "flash", 0.3, x=540, y=900, s=1.2)
    f.shake(m2 + 0.1, 0.6, 10)
    sfx((m2 + 0.1, "boom", 0.6))
    big.at(m3, 0, x=-3000)
    put("senhora", m3, 540, expr="love", armR=150, elbR=20)
    for j in range(3):
        A["senhora"].at(m3 + 0.1 + j * 0.4, 0.2, armR=130)
        A["senhora"].at(m3 + 0.3 + j * 0.4, 0.2, armR=160)
    f.effect(m3 + 0.1, "hearts", m4 - m3, x=540, y=G - 900, s=1.0)
    sh(m3, m4, "praca", cl(540, "senhora", 1.6), cl(540, "senhora", 1.8), cast=["senhora"])
    bub("boi", m3 + 0.1, m4, 540, 520, side=1, s=1.0)
    ui(tag(m3 + 0.05, m4, "DONA CREUZA, 87 ANOS"))
    sfx((m3 + 0.2, "sparkle", 0.5))
    gone("senhora", m4)
    put("mae_beto", m4, 540, expr="joy")
    sh(m4, BLACK, "praca", cl(540, "mae_beto", 1.6), cl(540, "mae_beto", 1.75), cast=["mae_beto"])
    bub("bagradecer", m4 + 0.05, BLACK, 540, 470, side=1, s=1.0)
    gone("mae_beto", BLACK)
    put("beto_certinho", BLACK, 540, expr="cry", hold=PI.contrato, **HOLD)
    A["beto_certinho"].at(BLACK + 0.1, 0.2, shake=0.8)
    f.shake(BLACK + 0.1, 1.5, 12)
    sh(BLACK, END, "praca", cl(540, "beto", 1.6), cl(540, "beto", 2.2), cast=["beto_certinho"], e="out")
    ui(pow_(BLACK + 0.1, END, "NÃÃÃÃO!"))
    sfx((BLACK + 0.1, "boom", 0.6), (BLACK + 0.3, "sad", 0.5))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[2], "soft"), (B0[5], "epic"), (B0[7], "soft"), (B0[11], "epic"),
            (B0[15], "dark")]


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
