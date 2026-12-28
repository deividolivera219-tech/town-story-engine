"""'Nessa cidade, a nota da sua prova virava a sua altura!': tens are giants, zeros are ants. Beto (a two) is tiny;
Alfredo cheats his way into the clouds, until the final exam is oral. Narration: ElevenLabs "Will - Deep, Smooth
and Affectionate".

python -m toon2d.nariz_voice nota && python -m toon2d.beto_voice nota          word timings
python -m toon2d.nota --check                                            check_*.jpg
python -m toon2d.nota                                                    out.mp4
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
from . import nota_art as NO
from . import clone_art as CL
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "nota")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 5.0                                                  # stay under 2:02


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




LIVRO = lambda c, x, y: CL.livro(c, x, y)                                       # noqa: E731


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}

    def put(n, t, x, y=G, s=1.0, **kw):
        kw.setdefault("hold", None)
        A[n].at(t, 0, **dict(REST, x=x, y=y, s=s, **kw))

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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props) + list(BAL) + ["lousa3"], e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto", z=2.3, y=G, s=1.0):
        return x, y - 410 * H[n] * s + 10, z / s

    def two(x, y=G, z=1.15):
        return x, y - 360, z

    def gone(n, t):
        A[n].at(t, 0, x=-3000)

    def clear(t):
        for n in PEOPLE:
            gone(n, t)
        for p_ in (lad, lousa, lousa2, lousa3):
            p_.at(t, 0, x=-3000)

    def grow(n, t, dur, s, e="ease"):
        A[n].at(t, dur, e, s=s)

    BAL = {k_: f.prop(k_, PI.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("bquanto", "QUANTO É|7 x 8?"), ("bmil", "CINQUENTA E|SEIS... MIL?"),
                          ("bajuda", "ME AJUDA!"), ("bestuda", "SÓ SE|ESTUDAR!"), ("bcerto", "CERTO!")]}
    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    lad = f.prop("lad", QA.escada, x=-3000, y=G, s=0.9, z=-200)
    lousa = f.prop("lousa", NO.lousa_f(["A NOTA VALE", "PARA SEMPRE!"]), x=-3000, y=G - 760, s=0.9, a=1.0, z=-300)
    lousa2 = f.prop("lousa2", NO.lousa_f(["PROVA ORAL", "SEM PAPEL!"], "AVISO"), x=-3000, y=G - 760, s=0.9, a=1.0,
                    z=-300)
    lousa3 = f.prop("lousa3", NO.lousa_f(["7 x 8 = ?"], "PROVA ORAL"), x=-3000, y=G - 760, s=0.9, a=1.0, z=-300)
    P10, P0, P2 = NO.prova_f("10", 0x2F9E44), NO.prova_f("0"), NO.prova_f("2")
    RULES = []

    # ===================================================================== 1. hook: a 10 makes you huge (L0)
    m = w(0, "virava") - 0.1
    put("e5", 0.0, 540, s=0.9, expr="joy", hold=P10, **SIGN)
    grow("e5", 0.35, 0.5, 2.1, "back")
    f.effect(0.35, "burst", 0.5, x=540, y=G - 500, s=1.2)
    f.shake(0.4, 0.4, 14)
    sh(0.0, m, "escola", (540, G - 720, 0.72), (540, G - 760, 0.76), cast=["e5"])
    sfx((0.35, "grow", 0.6), (0.4, "boom", 0.4))
    put("e3", m, 540, s=1.0, expr="shock", hold=P0, **SIGN)
    grow("e3", m + 0.2, 0.6, 0.3)
    f.effect(m + 0.2, "puf", 0.6, x=540, y=G - 260, s=0.8)
    sh(m, B1[0], "escola", (540, G - 330, 1.25), (540, G - 200, 1.6), cast=["e3"])
    sfx((m + 0.2, "deflate", 0.6))
    RULES.append(rule(0.05, B1[0], "A NOTA DA PROVA VIRA A SUA ALTURA"))

    # ===================================================================== 2. ten: a giant (L1)
    t = B0[1]
    clear(t)
    put("e8", t, 540, s=2.6, expr="proud", hold=P10, **SIGN)
    f.effect(w(1, "gigante") , "stars", 1.0, x=540, y=G - 1700, s=1.4)
    sh(t, B1[1], "city", (540, G - 850, 0.62), (540, G - 850, 0.65), cast=["e8"])
    sfx((w(1, "gigante"), "metal_heavy", 0.5))
    ui(tag(t + 0.2, B1[1], "NOTA 10 = GIGANTE"))

    # ===================================================================== 3. zero: an ant (L2)
    t = B0[2]
    m = w(2, "do") - 0.1
    clear(t)
    put("e2", t, 540, s=1.0, expr="shock", hold=P0, **SIGN)
    grow("e2", t + 0.2, 0.6, 0.15)
    f.effect(t + 0.2, "puf", 0.6, x=540, y=G - 260, s=0.8)
    sh(t, m, "escola", two(540), (540, G - 120, 2.0), cast=["e2"])
    sfx((t + 0.2, "deflate", 0.5))
    put("e2", m, 440, s=0.15, expr="cry", hold=P0, **SIGN)
    put("e1", m, 780, expr="smug", flip=-1)
    sh(m, B1[2], "escola", (560, G - 260, 1.5), (520, G - 160, 1.8), cast=["e2", "e1"])
    ui(pow_(w(2, "formiga") , B1[2], "FORMIGA!"))
    sfx((w(2, "formiga"), "ui_pop", 0.5))

    # ===================================================================== 4. Beto: a two, the smallest (L3)
    t = B0[3]
    m = w(3, "e") - 0.1
    clear(t)
    put("beto", t, 540, s=0.4, expr="sad", hold=P2, **SIGN)
    sh(t, m, "classroom", cl(540, "beto", 2.2, s=0.4), cl(540, "beto", 2.4, s=0.4), cast=["beto"])
    ui(tag(t + 0.2, m, "NOTA 2"))
    put("beto", m, 540, s=0.4, expr="sad")
    for n, x in (("e1", 200), ("e4", 360), ("e6", 720), ("e7", 890)):
        put(n, m, x, expr="smug", flip=1 if x < 540 else -1)
    sh(m, B1[3], "classroom", two(540, z=0.95), cast=PEOPLE)
    ui(tag(m + 0.3, B1[3], "O MENOR DA ESCOLA"))

    # ===================================================================== 5. stepped on; the stairs (L4)
    t = B0[4]
    tp = w(4, "pisado")
    m = w(4, "e") - 0.1
    clear(t)
    put("beto", t, 560, s=0.4, expr="worried")
    put("e4", t, 160, expr="happy", flip=1)
    A["e4"].walk(t, tp + 0.1, 560)
    A["e4"].at(tp, 0.1, jump=0.4)
    A["e4"].at(tp + 0.15, 0.1, jump=0.0)
    A["beto"].at(tp + 0.2, 0.1, squash=0.25, expr="dizzy")
    f.effect(tp + 0.2, "dust", 0.6, x=560, y=G, s=0.8)
    sh(t, m, "escola", two(480, z=1.1), cast=PEOPLE)
    sfx((tp + 0.2, "punch", 0.5), (tp + 0.25, "deflate", 0.4))
    clear(m)
    lad.at(m, 0, x=540)
    put("beto", m, 470, y=G, s=0.4, expr="effort", **ARMS_UP)
    A["beto"].at(m + 0.3, B1[4] - m - 0.3, "lin", y=G - 260, x=520)
    f.effect(m + 0.3, "sweat", B1[4] - m, x=520, y=G - 400, s=0.6)
    sh(m, B1[4], "escola", (540, G - 380, 1.0), (540, G - 420, 1.05), cast=["beto"], props=["lad"])
    ui(tag(m + 0.3, B1[4], "DEGRAU 1 DE 5... 8 HORAS"))

    # ===================================================================== 6. Alfredo: tens, head in the clouds (L5)
    t = B0[5]
    m1 = w(5, "e") - 0.1
    m2 = w(5, "que") - 0.1
    clear(t)
    put("alfredo", t, 540, s=1.0, expr="smug", hold=P10, **SIGN)
    sh(t, m1, "escola", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.6), cast=["alfredo"])
    put("alfredo", m1, 540, s=2.8, expr="proud", **FISTS)
    put("beto", m1, 820, s=0.4, expr="shock")
    sh(m1, m2, "city", (540, G - 850, 0.62), (540, G - 850, 0.65), cast=["alfredo", "beto"])
    sfx((m1, "metal_heavy", 0.5))
    put("alfredo", m2, 540, y=G + 1300, s=2.8, expr="smug", **FISTS)
    sh(m2, B1[5], "sky", (540, G - 600, 0.9), (540, G - 600, 0.95), cast=["alfredo"])
    ui(tag(m2 + 0.2, B1[5], "ACIMA DAS NUVENS"))
    sfx((m2 + 0.1, "whoosh", 0.4))

    # ===================================================================== 7. the secret: he cheated (L6)
    t = B0[6]
    tc = w(6, "colava") - 0.05
    clear(t)
    put("alfredo", t, 540, s=1.0, expr="smug", hold=NO.cola, **HOLD)
    sh(t, B1[6], "classroom", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.7), cast=["alfredo"])
    ui(pow_(tc, B1[6], "COLA!"))
    sfx((tc, "ui_scratch", 0.5))

    # ===================================================================== 8. the final exam (L7)
    t = B0[7]
    m = w(7, "nota") - 0.1
    clear(t)
    put("diretora", t, 540, expr="angry", hold=PI.microfone, **HOLD)
    A["diretora"].talk(t + 0.2, m)
    sh(t, m, "classroom", cl(540, "diretora", 1.5), cl(540, "diretora", 1.6), cast=["diretora"])
    ui(tag(t + 0.3, m, "PROVA FINAL"))
    clear(m)
    lousa.at(m, 0, x=540)
    put("diretora", m, 860, expr="angry", flip=-1, **POINT)
    sh(m, B1[7], "classroom", (580, G - 620, 0.85), (580, G - 620, 0.9), cast=["diretora"], props=["lousa"])
    sfx((m + 0.1, "boom", 0.4))

    # ===================================================================== 9. oral: no paper (L8)
    t = B0[8]
    clear(t)
    lousa2.at(t, 0, x=540)
    put("diretora", t, 860, expr="smug", flip=-1, **POINT)
    sh(t, B1[8], "classroom", (580, G - 620, 0.85), (580, G - 620, 0.9), cast=["diretora"], props=["lousa2"])
    sfx((w(8, "sem"), "ui_error", 0.5))
    RULES.append(rule(t, B1[8], "NA PROVA ORAL NÃO DÁ PRA COLAR"))

    # ===================================================================== 10. Alfredo turned pale (L9)
    t = B0[9]
    clear(t)
    put("alfredo", t, 540, expr="shock", shake=0.5, hold=NO.cola, **HOLD)
    f.effect(t + 0.1, "sweat", B1[9] - t, x=540, y=G - 560, s=1.0)
    sh(t, B1[9], "classroom", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.8), cast=["alfredo"])
    sfx((t + 0.1, "deflate", 0.4))

    # ===================================================================== 11. Beto studied all night (L10)
    t = B0[10]
    clear(t)
    put("beto", t, 540, s=0.5, expr="effort", hold=LIVRO, **HOLD)
    f.effect(t + 0.3, "mind", B1[10] - t, x=600, y=G - 400, s=0.7)
    sh(t, B1[10], "quarto_noite", cl(540, "beto", 1.9, s=0.5), cl(540, "beto", 2.1, s=0.5), cast=["beto"])
    ui(tag(t + 0.2, B1[10], "A NOITE INTEIRA"))
    sfx((t + 0.3, "ui_toggle", 0.3))

    # ===================================================================== 12. the question: 7 x 8 (L11)
    t = B0[11]
    m = w(11, "perguntou") - 0.1
    clear(t)
    lousa3.at(t, 0, x=540)
    sh(t, m, "classroom", (540, G - 760, 1.1), (540, G - 760, 1.16), props=["lousa3"])
    sfx((t + 0.1, "ui_question", 0.5))
    lousa3.at(m, 0, x=-3000)
    put("diretora", m, 800, expr="smug", flip=-1, hold=PI.microfone, **HOLD)
    put("alfredo", m, 330, s=1.6, expr="worried")
    A["diretora"].talk(m + 0.2, B1[11] - 0.2)
    sh(m, B1[11], "classroom", (540, G - 560, 0.78), (540, G - 560, 0.82), cast=["diretora", "alfredo"])
    bub("bquanto", w(11, "quanto") - 0.2, B1[11], 740, 640, side=-1)

    # ===================================================================== 13. "Fifty-six... thousand?" (L12)
    t = B0[12]
    ta = w(12, "cinquenta") - 0.1
    clear(t)
    put("alfredo", t, 540, s=1.6, expr="worried", shake=0.7)
    f.effect(t + 0.1, "sweat", B1[12] - t, x=540, y=G - 900, s=1.4)
    A["alfredo"].talk(ta, B1[12] - 0.1)
    sh(t, B1[12], "classroom", cl(540, "alfredo", 1.5, s=1.6), cl(540, "alfredo", 1.65, s=1.6), cast=["alfredo"])
    bub("bmil", ta, B1[12], 540, 470)

    # ===================================================================== 14. shrinking into an ant (L13)
    t = B0[13]
    tf = w(13, "formiguinha") - 0.1
    clear(t)
    put("alfredo", t, 540, s=1.6, expr="shock", **PLEAD)
    grow("alfredo", t + 0.3, tf - t - 0.4, 0.1, "lin")
    put("diretora", t, 880, expr="shock", flip=-1)
    f.effect(t + 0.3, "speed", tf - t, x=540, y=G - 400, s=1.0)
    sh(t, tf, "classroom", (540, G - 560, 0.8), (540, G - 260, 1.4), cast=["alfredo", "diretora"])
    sfx((t + 0.3, "deflate", 0.6), (t + 1.6, "deflate", 0.5))
    put("alfredo", tf, 440, s=0.1, expr="cry", **PLEAD)
    put("diretora", tf, 760, expr="shock", flip=-1)
    sh(tf, B1[13], "classroom", (560, G - 240, 1.6), (520, G - 140, 1.9), cast=["alfredo", "diretora"])
    ui(pow_(tf + 0.1, B1[13], "FORMIGUINHA!"))
    sfx((tf + 0.1, "ui_pop", 0.5))

    # ===================================================================== 15. Beto's turn (L14)
    t = B0[14]
    clear(t)
    put("beto", t, 540, s=0.4, expr="proud", **FISTS)
    f.effect(t + 0.1, "rays", B1[14] - t, x=540, y=G - 200, s=0.8)
    sh(t, B1[14], "classroom", cl(540, "beto", 2.0, s=0.4), cl(540, "beto", 2.2, s=0.4), cast=["beto"])
    sfx((t + 0.1, "rise", 0.4))

    # ===================================================================== 16. every answer right (L15)
    t = B0[15]
    clear(t)
    put("beto", t, 330, s=0.5, expr="happy", **POINT)
    put("diretora", t, 800, expr="shock", flip=-1, hold=PI.microfone, **HOLD)
    A["beto"].talk(t + 0.2, B1[15] - 0.2)
    for k in range(4):
        tk = t + 0.4 + 0.7 * k
        grow("beto", tk, 0.3, 0.5 + 0.12 * (k + 1), "back")
        f.effect(tk, "sparkle", 0.6, x=330, y=G - 300, s=0.7)
        sfx((tk, "ding", 0.45))
    sh(t, B1[15], "classroom", (540, G - 520, 0.85), (540, G - 520, 0.9), cast=["beto", "diretora"])
    ui(tag(t + 0.3, B1[15], "10 ACERTOS DE 10"))

    # ===================================================================== 17. he grows: the biggest ever (L16)
    t = B0[16]
    m = w(16, "até") - 0.1
    clear(t)
    put("beto", t, 540, s=1.0, expr="joy", hold=P10, **SIGN)
    grow("beto", t + 0.1, m - t, 2.2)
    f.shake(t + 0.2, m - t, 10)
    sh(t, m, "escola", (540, G - 500, 0.9), (540, G - 900, 0.5), cast=["beto"])
    sfx((t + 0.1, "grow", 0.6), (t + 0.7, "grow", 0.5))
    put("beto", m, 540, s=2.8, expr="joy", **ARMS_UP)
    for n, x in (("e1", 160), ("e6", 920)):
        put(n, m, x, expr="joy", flip=1 if x < 540 else -1, **ARMS_UP)
    f.effect(m + 0.3, "confetti", B1[16] - m, x=540, y=G - 1800, s=2.0)
    sh(m, B1[16], "city", (540, G - 850, 0.62), (540, G - 850, 0.65), cast=PEOPLE)
    sfx((m + 0.3, "laugh_crowd", 0.4))
    ui(tag(m + 0.3, B1[16], "O MAIOR DA HISTÓRIA"))

    # ===================================================================== end: the ant asks for help (balloons)
    m = BLACK + 2.4
    clear(BLACK)
    put("alfredo", BLACK, 400, s=0.1, expr="cry", **ARMS_UP)
    put("beto", BLACK, 760, s=2.8, expr="smug")
    A["alfredo"].talk(BLACK + 0.1, m - 0.3)
    sh(BLACK, m, "escola", (540, G - 260, 1.5), (520, G - 180, 1.75), cast=["alfredo", "beto"])
    bub("bajuda", BLACK + 0.1, m, 360, 1060)
    gone("alfredo", m)
    put("beto", m, 540, y=G + 1300, s=2.8, expr="smug", **POINT)
    A["beto"].talk(m + 0.2, END - 0.3)
    sh(m, END, "sky", (540, G - 600, 0.9), (540, G - 600, 0.95), cast=["beto"], e="out")
    bub("bestuda", m + 0.1, END, 540, 380)
    for r in RULES:
        ui(r)
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[6], "dark"), (B0[11], "dark"), (B0[14], "epic")]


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
