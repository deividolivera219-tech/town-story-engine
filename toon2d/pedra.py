"""'Nessa cidade, quem mentia virava pedra!': a square full of stone liars. Alfredo blames Beto for the principal's
broken window and doesn't turn to stone: he always crosses his fingers. Beto holds both his hands in front of the
whole town and asks... Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice pedra && python -m toon2d.beto_voice pedra      word timings
python -m toon2d.pedra --check                                         check_*.jpg
python -m toon2d.pedra                                                 out.mp4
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
from . import pedra_art as PD
from . import bonzinho_art as BZ
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "pedra")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 6.5                                                  # stay under 2:02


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




PD.looks(LOOKS)
CROSS = dict(armL=20, armR=20, elbL=-120, elbR=-120)                             # hands hidden behind the back


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "alfredo_pedra", "diretora", "homem", "homem_pedra", "rapaz", "rapaz_pedra",
              "senhora", "e5", "e5_pedra", "e1", "e2", "e3", "e7", "e8", "lucas", "prefeito", "mae_beto"]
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
           for k_, t_ in [("bbolo", "EU NÃO COMI|O BOLO!"), ("bprod", "ESSE PRODUTO|É ÓTIMO!"),
                          ("bsogra", "AMEI A COMIDA,|SOGRA!"), ("bcabelo", "SEU CABELO|ESTÁ HORRÍVEL."),
                          ("bnunca", "EU NUNCA MENTI|NA VIDA!"), ("bfoi", "FOI ELE!|EU VI TUDO!"),
                          ("bdever", "EU JÁ FIZ|O DEVER!"), ("bpergunta", "FOI VOCÊ QUE|QUEBROU A JANELA?"),
                          ("bnao", "NÃO FUI EU!"), ("bgostou", "BETO, GOSTOU DO|MEU CABELO NOVO?"),
                          ("bprox", "ÉÉÉ...|PRÓXIMA PERGUNTA!")]}

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    def stone(n, t, x, **kw):
        """n turns to stone at t: a puff, and the stone twin takes its place."""
        gone(n, t)
        put(n + "_pedra", t, x, **kw)
        A[n + "_pedra"].at(t, 0.25, "back", squash=1.0)
        f.effect(t - 0.05, "puf", 0.8, x=x, y=G - 320 * H[n], s=1.0)
        f.shake(t, 0.35, 10)
        sfx((t, "boom", 0.6), (t + 0.05, "metal_heavy", 0.4))

    STAT = [f.prop("st%d" % k, QA.estatua_f(LOOKS[n], pose), x=-3000, y=G + 10, s=0.85, sad=0.0, z=-200)
            for k, (n, pose) in enumerate((("e2", dict(POINT)), ("senhora", dict(PLEAD)), ("e8", dict(ARMS_UP)),
                                           ("lucas", dict(SHRUG))))]
    win = f.prop("win", PD.janela, x=-3000, y=G - 200, s=1.0, broken=1.0, z=-300)
    dedos = f.prop("dedos", PD.dedos, x=-3000, y=G - 700, s=1.0, a=1.0, z=900)
    plate = lambda c, x, y: PI.prato(c, x, y - 20, 0.55, 1.0)               # noqa: E731
    RULES = []

    # ===================================================================== 1. hook: a lie, then stone (L0)
    m = w(0, "virava") - 0.15
    put("e5", 0.0, 540, expr="smug", **SHRUG)
    A["e5"].talk(0.05, 0.8)
    sh(0.0, m, "praca", cl(540, "e5", 1.5), cl(540, "e5", 1.6), cast=["e5", "e5_pedra"])
    bub("bbolo", 0.0, 0.9, 540, 500)
    stone("e5", 1.0, 540, expr="shock", **SHRUG)
    ui(pow_(1.05, m, "PEDRA!"))
    put("e5_pedra", m, 760, expr="shock", flip=-1, **SHRUG)
    for n, x, fl in (("e1", 180, 1), ("e3", 400, 1)):
        put(n, m, x, expr="shock", lookx=0.6, flip=fl, **PLEAD)
    sh(m, B1[0], "praca", two(500, z=0.95), cast=PEOPLE)
    sfx((m + 0.1, "ui_question", 0.4))
    RULES.append(rule(0.05, B1[0], "QUEM MENTE VIRA PEDRA NA HORA"))

    # ===================================================================== 2. a square full of liars (L1)
    t = B0[1]
    clear(t)
    for k, p_ in enumerate(STAT):
        p_.at(t, 0, x=110 + k * 285)
    sh(t, B1[1], "praca", (540, G - 560, 0.8), (540, G - 580, 0.86), props=["st0", "st1", "st2", "st3"])
    ui(tag(t + 0.1, B1[1], "ESTÁTUAS DE MENTIROSOS"))
    sfx((t + 0.1, "ui_maximize", 0.4))

    # ===================================================================== 3. the seller, the son-in-law (L2)
    t = B0[2]
    m = w(2, "e") - 0.1
    for p_ in STAT:
        p_.at(t, 0, x=-3000)
    put("homem", t, 540, expr="smug", hold=BZ.presente, **HOLD)
    A["homem"].talk(t + 0.05, t + 1.4)
    sh(t, m, "mercado_rua", cl(540, "homem", 1.4), cl(540, "homem", 1.5), cast=["homem", "homem_pedra"])
    bub("bprod", t + 0.05, t + 1.5, 540, 480)
    stone("homem", t + 1.6, 540, expr="smug", hold=BZ.presente, **HOLD)
    clear(m)
    put("senhora", m, 760, expr="proud", flip=-1)
    put("rapaz", m, 330, expr="happy", hold=plate, **HOLD)
    A["rapaz"].talk(m + 0.05, m + 1.5)
    sh(m, B1[2], "kitchen", two(540, z=1.05), cast=PEOPLE)
    bub("bsogra", m + 0.05, m + 1.6, 330, 560)
    stone("rapaz", m + 1.7, 330, expr="happy", hold=plate, **HOLD)
    A["senhora"].at(m + 1.8, 0.2, expr="shock", **PLEAD)

    # ===================================================================== 4. the truth, even when it hurts (L3)
    t = B0[3]
    m = w(3, "mesmo") - 0.1
    clear(t)
    put("e7", t, 330, expr="neutral", lookx=0.6)
    put("e1", t, 760, expr="happy", flip=-1)
    A["e7"].talk(t + 0.2, m)
    sh(t, m, "street", two(540, z=1.05), cast=PEOPLE)
    bub("bcabelo", t + 0.1, m + 0.6, 360, 560)
    A["e1"].at(m, 0.2, expr="cry")
    sh(m, B1[3], "street", cl(760, "e1", 1.7), cl(760, "e1", 1.85), cast=["e1"])
    sfx((m + 0.1, "deflate", 0.5))
    RULES.append(rule(t, B1[3], "TODO MUNDO FALA A VERDADE, MESMO QUANDO DÓI"))

    # ===================================================================== 5. Beto: the most honest kid (L4)
    t = B0[4]
    clear(t)
    put("beto", t, 540, expr="happy", **FISTS)
    f.effect(t + 0.2, "sparkle", B1[4] - t, x=540, y=G - 800, s=1.0)
    sh(t, B1[4], "escola", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    ui(tag(t + 0.2, B1[4], "100% SINCERO"))
    sfx((t + 0.2, "ding", 0.5))

    # ===================================================================== 6. Alfredo: "I never lied" (L5)
    t = B0[5]
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    A["alfredo"].talk(t + 0.3, B1[5] - 0.3)
    sh(t, B1[5], "escola", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"])
    bub("bnunca", t + 0.2, B1[5], 540, 480)

    # ===================================================================== 7. the broken window (L6)
    t = B0[6]
    m = w(6, "alfredo") - 0.3
    clear(t)
    win.at(t, 0, x=540)
    put("diretora", t, 820, expr="shock", flip=-1, **PLEAD)
    f.shake(t + 0.1, 0.3, 8)
    sh(t, m, "escola", (600, G - 560, 0.9), (600, G - 560, 0.95), cast=PEOPLE, props=["win"])
    ui(tag(t + 0.2, m, "QUEM QUEBROU?"))
    sfx((t + 0.1, "plate", 0.6))
    win.at(m, 0, x=-3000)
    clear(m)
    put("alfredo", m, 760, expr="angry", flip=-1, **POINT)
    put("beto", m, 300, expr="shock")
    sh(m, B1[6], "escola", two(530, z=1.05), cast=PEOPLE)
    sfx((m + 0.2, "zap", 0.4))

    # ===================================================================== 8. "It was him! I saw it!" (L7, L8)
    t = B0[7]
    clear(t)
    put("alfredo", t, 540, expr="angry", **POINT)
    A["alfredo"].talk(t + 0.05, B1[8] - 0.2)
    sh(t, B1[8], "escola", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"])
    bub("bfoi", t + 0.05, B1[8], 540, 480)

    # ===================================================================== 9. ...he does NOT turn to stone (L9)
    t = B0[9]
    m = w(9, "e") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    f.effect(t + 0.2, "quest", m - t, x=620, y=G - 900, s=1.0)
    sh(t, m, "escola", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.6), cast=["alfredo"])
    ui(tag(t + 0.3, m, "NADA ACONTECEU?!"))
    sfx((t + 0.3, "ui_question", 0.5))
    put("diretora", m, 760, expr="angry", flip=-1, **POINT)
    put("beto", m, 300, expr="cry")
    for n, x in (("e1", 100), ("e3", 500)):
        put(n, m, x, expr="angry", lookx=-0.6, **POINT)
    sh(m, B1[9], "escola", two(480, z=0.95), cast=PEOPLE)

    # ===================================================================== 10. grounded (L10)
    t = B0[10]
    clear(t)
    put("beto", t, 540, expr="cry", hold=PI.cartaz_f(["DE", "CASTIGO"], 0xFFF3BF, 0xC92A2A, stick=60), **SIGN)
    f.effect(t + 0.3, "quest", B1[10] - t, x=640, y=G - 880, s=0.9)
    sh(t, B1[10], "classroom", cl(540, "beto", 1.5), cl(540, "beto", 1.6), cast=["beto"])
    sfx((t + 0.1, "ui_error", 0.5))

    # ===================================================================== 11. the secret: crossed fingers (L11)
    t = B0[11]
    m1 = w(11, "descobriu") - 0.1
    m2 = w(11, "cruzava") - 0.1
    clear(t)
    put("beto", t, 200, expr="worried", lean=12, squash=0.9, lookx=0.6)
    put("alfredo", t, 640, expr="smug", **CROSS)
    put("mae_beto", t, 940, expr="neutral", flip=-1)
    A["alfredo"].talk(t + 0.6, m1 - 0.2)
    sh(t, m1, "bairro_noite", two(560, z=0.9), cast=PEOPLE)
    bub("bdever", t + 0.5, m1, 640, 560)
    ui(tag(t + 0.1, t + 0.6, "ESPIONANDO..."))
    put("alfredo", m1, 540, expr="smug", **CROSS)
    sh(m1, m2, "bairro_noite", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.6), cast=["alfredo"])
    f.effect(m1 + 0.1, "sparkle", m2 - m1, x=540, y=G - 300, s=0.8)
    gone("alfredo", m2)
    dedos.at(m2, 0, x=540, y=G - 700, a=0.0)
    dedos.at(m2 + 0.05, 0.3, "back", a=1.0)
    sh(m2, B1[11], "bairro_noite", (540, G - 560, 1.0), (540, G - 560, 1.06), props=["dedos"])
    ui(pow_(m2 + 0.3, B1[11], "DEDOS CRUZADOS!"))
    sfx((m2 + 0.1, "zap", 0.6))
    RULES.append(rule(m2, B1[11], "DE DEDOS CRUZADOS, A MENTIRA NÃO CONTA"))

    # ===================================================================== 12. the whole town in the square (L12)
    t = B0[12]
    dedos.at(t, 0, x=-3000)
    clear(t)
    put("beto", t, 540, expr="angry", hold=PI.microfone, **HOLD)
    A["beto"].talk(t + 0.3, B1[12] - 0.2)
    for n, x, fl in (("e1", 110, 1), ("e3", 300, 1), ("prefeito", 790, -1), ("diretora", 980, -1)):
        put(n, t, x, expr="neutral", flip=fl)
    sh(t, B1[12], "praca", two(540, z=0.88), cast=PEOPLE)
    sfx((t + 0.2, "rise", 0.4))

    # ===================================================================== 13. he holds both hands (L13)
    t = B0[13]
    m = w(13, "na") - 0.1
    clear(t)
    put("beto", t, 420, expr="angry", armL=80, armR=80, elbL=0, elbR=0)
    put("alfredo", t, 680, expr="worried", flip=-1, armL=80, armR=80, elbL=0, elbR=0)
    sh(t, m, "praca", two(550, z=1.25), cast=PEOPLE)
    ui(tag(t + 0.2, m, "SEM DEDOS CRUZADOS!"))
    sfx((t + 0.2, "hit_soft", 0.5))
    for n, x, fl in (("e1", 110, 1), ("e3", 260, 1), ("prefeito", 840, -1), ("diretora", 990, -1)):
        put(n, m, x, expr="shock", flip=fl)
    sh(m, B1[13], "praca", two(550, z=0.88), cast=PEOPLE)

    # ===================================================================== 14. "Was it you?" (L14)
    t = B0[14]
    clear(t)
    put("beto", t, 540, expr="angry", armL=80, armR=80, elbL=0, elbR=0)
    A["beto"].talk(t + 0.05, B1[14] - 0.2)
    sh(t, B1[14], "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    bub("bpergunta", t + 0.05, B1[14], 540, 480)

    # ===================================================================== 15. "It wasn't me!" (L15)
    t = B0[15]
    tg = w(15, "gritou")
    clear(t)
    put("alfredo", t, 540, expr="worried", shake=0.7, armL=80, armR=80, elbL=0, elbR=0)
    f.effect(t + 0.1, "sweat", B1[15] - t, x=540, y=G - 560, s=1.0)
    A["alfredo"].at(tg, 0.15, expr="angry")
    A["alfredo"].talk(tg + 0.2, B1[15] - 0.2)
    sh(t, B1[15], "praca", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.7), cast=["alfredo"])
    bub("bnao", tg + 0.2, B1[15], 540, 500)

    # ===================================================================== 16. stone! the ugliest statue (L16)
    t = B0[16]
    m = w(16, "virou") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="angry", armL=80, armR=80, elbL=0, elbR=0)
    stone("alfredo", m, 540, expr="cry", lean=-6, armL=150, armR=150, elbL=40, elbR=40)
    sh(t, B1[16], "praca", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.45), cast=["alfredo", "alfredo_pedra"])
    ui(pow_(m + 0.1, B1[16], "PEDRA!"))
    RULES.append(rule(m, B1[16], "A VERDADE SEMPRE APARECE"))

    # ===================================================================== end: the principal's question
    m1 = BLACK + 2.0
    m2 = m1 + 2.6
    clear(BLACK)
    put("alfredo_pedra", BLACK, 760, expr="cry", lean=-6, flip=-1, armL=150, armR=150, elbL=40, elbR=40)
    for n, x in (("e1", 110), ("e3", 290), ("beto", 470)):
        put(n, BLACK, x, expr="joy", **ARMS_UP)
    sh(BLACK, m1, "praca", two(500, z=0.95), cast=PEOPLE)
    ui(tag(BLACK + 0.1, m1, "A ESTÁTUA MAIS FEIA DA PRAÇA"))
    sfx((BLACK + 0.1, "laugh_crowd", 0.4))
    clear(m1)
    put("diretora", m1, 760, expr="happy", flip=-1)
    put("beto", m1, 320, expr="smile")
    A["diretora"].talk(m1 + 0.05, m2 - 0.3)
    sh(m1, m2, "praca", two(540, z=1.05), cast=PEOPLE)
    bub("bgostou", m1 + 0.05, m2, 740, 560, side=-1)
    put("beto", m2, 540, expr="worried", shake=0.6)
    f.effect(m2 + 0.1, "sweat", END - m2, x=540, y=G - 470, s=0.9)
    A["beto"].talk(m2 + 0.3, END - 0.3)
    sh(m2, END, "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"], e="out")
    bub("bprox", m2 + 0.2, END, 540, 500)
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[4], "light"), (B0[6], "soft"), (B0[11], "dark"), (B0[12], "epic")]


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
