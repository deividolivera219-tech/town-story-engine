"""'Quem perde o jogo da escola vira pombo', part 3 of 3: the tower race, the pigeons Beto fed, and the wish. Narration:
ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice pombo3 && python -m toon2d.beto_voice pombo3      word timings
python -m toon2d.pombo3 --check                                            check_*.jpg
python -m toon2d.pombo3                                                    out.mp4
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
from . import pombo_art as PB
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "pombo3")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 6.0                                                  # stay under 2:02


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




CAPS = dict(e1=0xE03131, e2=0x37B24D, e3=0xF59F00, e4=0xAE3EC9, e5=0x0CA678, e6=0x1C7ED6, e7=0xF06595,
            e8=0xFAB005, alfredo=0x1B2A4A, lucas=0x495057)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "rica", "e1", "e2", "e3", "e4", "e5", "e6", "e7",
              "e8", "lucas"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}

    def put(n, t, x, y=G, s=1.0, **kw):
        kw.setdefault("hold", None)
        kw.setdefault("z", 0)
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
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast) or PEOPLE, props=ALLP, e=e)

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

    POM = [f.prop("pom%d" % k, PB.pombo, x=-3000, y=G, s=0.8, flap=0.0, flip=1, cap=0xE03131, a=1.0, look=0.0,
                  z=300) for k in range(8)]
    flock = f.prop("flock", PB.bando, x=-3000, y=G - 800, s=1.0, n=7, flap=0.0, a=1.0, z=800)
    tower = f.prop("tower", PB.torre, x=-3000, y=G, s=1.0, ring=0.0, z=-500)
    tree = f.prop("tree", PB.arvore, x=-3000, y=G, s=1.0, z=-400)
    rope = f.prop("rope", PB.corda, x=-3000, y=G - 300, x2=0.0, s=1.0, a=1.0, z=200)
    BAL = {}
    ALLP = []

    def bal(key, txt):
        BAL[key] = f.prop(key, PI.balao(txt), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
        ALLP.append(key)

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    ALLP += ["pom%d" % k for k in range(8)] + ["flock", "tower", "tree", "rope"]

    def clear(t):
        for n in PEOPLE:
            gone(n, t)
        for p_ in POM + [flock, tower, tree, rope]:
            p_.at(t, 0, x=-3000)

    def pom(k, t, x, y=G, s=0.8, cap=0xE03131, flip=1, fly=0.0):
        """Pigeon k standing at x from t (fly > 0: wings beating for that many seconds)."""
        p = POM[k]
        p.at(t, 0, x=x, y=y, s=s, cap=cap, flip=flip, flap=0.0, a=1.0)
        if fly:
            p.at(t, fly, "lin", flap=fly * 3)
        return p

    def poof(n, t, k, x, y=G, s=0.8, flip=1):
        """Kid n turns into pigeon k: a puff, and the bird pops in where the kid stood."""
        gone(n, t)
        f.effect(t - 0.05, "puf", 0.7, x=x, y=y - 300 * H[n], s=1.0)
        p = pom(k, t, x, y, 0.05, CAPS.get(n, 0xE03131), flip)
        p.at(t + 0.02, 0.3, "back", s=s)
        sfx((t, "balloon_pop", 0.5), (t + 0.05, "ui_pop", 0.4))

    def unpoof(k, n, t, x, y=G, **kw):
        """Pigeon k turns back into kid n."""
        POM[k].at(t, 0, x=-3000)
        f.effect(t - 0.05, "puf", 0.7, x=x, y=y - 250, s=1.0)
        put(n, t, x, y, **kw)
        A[n].at(t, 0, squash=0.6)
        A[n].at(t + 0.02, 0.3, "back", squash=1.0)
        sfx((t, "balloon_pop", 0.5))

    bal("btudo", "TUDO BEM,|ALFREDO?")
    bal("bpru", "PRU! DIGO...|TUDO!")
    RULES = []
    TS = 0.75
    TOP = G - 1350 * TS                                                     # floor of the belfry

    # ===================================================================== 1. the race up the tower (L0, L1)
    t = B0[0]
    clear(t)
    tower.at(t, 0, x=540, s=TS)
    put("beto", t, 400, expr="angry", flip=1, **FISTS)
    put("alfredo", t, 680, expr="smug", flip=-1, **FISTS)
    sh(t, B1[0], "escola", (540, G - 420, 0.95), (540, G - 900, 0.66), cast=["beto", "alfredo"])
    ui(tag(t + 0.05, t + 2.0, "PARTE 3"))
    sfx((t + 0.3, "rise", 0.4))
    t = B0[1]
    clear(t)
    tower.at(t, 0, x=540, s=TS, ring=0.0)
    tower.at(t + 0.2, B1[1] - t, "lin", ring=1.5)
    sh(t, B1[1], "escola", (540, G - 1120, 1.8), (540, G - 1120, 1.95), cast=[])
    sfx((t + 0.3, "ding", 0.4))
    RULES.append(rule(t, B1[1], "QUEM TOCAR O SINO PRIMEIRO VENCE"))

    # ===================================================================== 2. Mom bites her nails (L2)
    t = B0[2]
    clear(t)
    put("mae_beto", t, 540, expr="worried", shake=0.5, armR=150, elbR=110, armL=150, elbL=110)
    f.effect(t + 0.2, "sweat", B1[2] - t, x=540, y=G - 520, s=1.0)
    sh(t, B1[2], "escola", cl(540, "mae_beto", 1.7), cl(540, "mae_beto", 1.9), cast=["mae_beto"])
    sfx((t + 0.3, "ui_toggle", 0.3), (t + 0.9, "ui_toggle", 0.3), (t + 1.5, "ui_toggle", 0.3))

    # ===================================================================== 3. Alfredo pushes Beto off the stairs (L3)
    t = B0[3]
    tp = w(3, "empurrou")
    clear(t)
    tower.at(t, 0, x=540, s=TS)
    put("alfredo", t, 600, expr="smug", flip=1, z=900, **FISTS)
    put("beto", t, 480, expr="angry", flip=1, z=900, **FISTS)
    A["alfredo"].at(t + 0.1, tp - t - 0.1, "lin", y=G - 520)
    A["beto"].at(t + 0.3, tp - t - 0.3, "lin", y=G - 380)
    A["alfredo"].at(tp, 0.15, expr="angry", flip=-1, **POINT)
    A["beto"].at(tp + 0.1, 0.2, expr="shock", lean=-25, **ARMS_UP)
    sh(t, B1[3], "escola", (540, G - 560, 0.85), (540, G - 600, 0.9), cast=["beto", "alfredo"])
    sfx((tp + 0.1, "punch", 0.6))

    # ===================================================================== 4. Beto falls. The end? (L4, L5)
    t = B0[4]
    clear(t)
    tower.at(t, 0, x=540, s=TS)
    put("alfredo", t, 600, y=G - 520, expr="smug", flip=-1, z=900)
    put("beto", t, 480, y=G - 380, expr="shock", lean=-25, z=900, **ARMS_UP)
    A["beto"].at(t + 0.05, 0.55, "lin", y=G + 80, x=360, lean=-88, squash=0.85, expr="dizzy")
    f.effect(t + 0.6, "dust", 0.7, x=360, y=G, s=1.2)
    f.shake(t + 0.6, 0.35, 14)
    sh(t, B1[4], "escola", (500, G - 500, 0.8), (500, G - 480, 0.86), cast=["beto", "alfredo"])
    sfx((t + 0.05, "fiiiu", 0.5), (t + 0.6, "bodyfall", 0.8))
    t = B0[5]
    clear(t)
    put("beto", t, 700, **dict(LIE, expr="cry"))
    f.effect(t + 0.1, "rain", B1[5] - t, x=540, y=G - 600, s=0.8)
    sh(t, B1[5], "escola", (540, G - 260, 1.4), (540, G - 260, 1.5), cast=["beto"])
    ui(tag(t + 0.1, B1[5], "FIM?"))
    sfx((t + 0.1, "deflate", 0.5))

    # ===================================================================== 5. the pigeons arrive (L6, L7)
    t = B0[6]
    clear(t)
    put("beto", t, 700, **dict(LIE, expr="shock"))
    flock.at(t, 0, x=-300, y=G - 1300, s=1.1, flap=0.0)
    flock.at(t, B1[6] - t, "out", x=520, y=G - 600, flap=(B1[6] - t) * 3)
    sh(t, B1[6], "escola", (540, G - 500, 0.85), (540, G - 500, 0.9), cast=["beto"])
    sfx((t + 0.1, "whoosh", 0.5), (t + 0.8, "whoosh", 0.4))
    t = B0[7]
    clear(t)
    for k, (n, x) in enumerate((("e1", 200), ("e2", 380), ("e4", 560), ("e5", 740), ("e6", 920))):
        pom(k, t, x, G - (60 if k % 2 else 0), 1.0, CAPS[n], 1 if x < 540 else -1)
    f.effect(t + 0.3, "hearts", B1[7] - t, x=540, y=G - 360, s=1.0)
    sh(t, B1[7], "praca", (540, G - 300, 1.2), (540, G - 300, 1.3), cast=[])
    ui(tag(t + 0.2, B1[7], "OS ALUNOS DO PÃO"))
    sfx((t + 0.3, "ui_pop", 0.4))

    # ===================================================================== 6. they fly Beto to the top (L8)
    t = B0[8]
    m = (t + B1[8]) / 2
    clear(t)
    tower.at(t, 0, x=540, s=TS)
    put("alfredo", t, 600, y=G - 700, expr="smug", flip=1, z=900, **FISTS)
    put("beto", t, 330, y=G, expr="shock", z=900, **ARMS_UP)
    A["beto"].at(t + 0.4, B1[8] - t - 0.4, "lin", y=TOP - 40, x=470)
    A["beto"].at(t + 1.2, 0.3, expr="joy")
    flock.at(t, 0, x=330, y=G - 640, s=0.9, flap=0.0)
    flock.at(t + 0.4, B1[8] - t - 0.4, "lin", x=470, y=TOP - 680, flap=(B1[8] - t) * 3)
    A["alfredo"].at(t + 0.4, B1[8] - t - 0.4, "lin", y=G - 820, expr="shock")
    sh(t, m, "escola", (450, G - 600, 0.85), (450, G - 760, 0.85), cast=["beto", "alfredo"])
    sh(m, B1[8], "escola", (500, G - 900, 0.85), (500, TOP - 160, 0.95), cast=["beto", "alfredo"])
    sfx((t + 0.4, "rise", 0.5), (t + 0.5, "whoosh", 0.4), (m, "whoosh", 0.4))

    # ===================================================================== 7. BLÉM! (L9, L10)
    t = B0[9]
    clear(t)
    tower.at(t, 0, x=540, s=TS, ring=0.0)
    tower.at(t + 0.05, B1[10] - t, "lin", ring=3.0)
    put("beto", t, 420, y=TOP - 40, expr="joy", z=1500, **POINT)
    flock.at(t, 0, x=420, y=TOP - 700, s=0.8, flap=20.0)
    flock.at(t, B1[10] - t, "lin", x=-200, y=TOP - 1100, flap=26.0)
    f.shake(t + 0.05, 0.5, 16)
    f.effect(t + 0.05, "wave", 0.8, x=540, y=TOP - 200, s=1.2)
    sh(t, B1[10], "escola", (520, TOP - 260, 1.3), (520, TOP - 260, 1.4), cast=["beto"])
    ui(pow_(t + 0.02, B1[10], "BLÉM!"))
    sfx((t + 0.02, "ding", 0.8), (t + 0.4, "ding", 0.6), (t + 0.05, "laugh_crowd", 0.3))

    # ===================================================================== 8. Alfredo: puf, pigeon! (L11)
    t = B0[11]
    clear(t)
    tower.at(t, 0, x=540, s=TS)
    put("alfredo", t, 600, y=G - 820, expr="shock", z=900, **PLEAD)
    poof("alfredo", w(11, "puf"), 0, 600, y=G - 820, s=1.0)
    sh(t, B1[11], "escola", (600, G - 1000, 1.3), (600, G - 980, 1.4), cast=["alfredo"])
    ui(pow_(w(11, "puf"), B1[11], "PUF!"))

    # ===================================================================== 9. the prize: one wish (L12, L13)
    t = B0[12]
    clear(t)
    put("beto", t, 540, expr="smile", **FISTS)
    f.effect(t + 0.1, "mind", B1[12] - t, x=620, y=G - 520, s=0.8)
    f.effect(t + 0.2, "sparkle", B1[12] - t, x=540, y=G - 450, s=1.0)
    sh(t, B1[12], "escola", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    ui(tag(t + 0.1, B1[12], "1 DESEJO"))
    sfx((t + 0.1, "ding", 0.5))
    t = B0[13]
    tu = w(13, "voltarem") - 0.2
    KIDS = (("e1", 120), ("e2", 290), ("e4", 460), ("e5", 630), ("e6", 800), ("alfredo", 970))
    clear(t)
    for k, (n, x) in enumerate(KIDS):
        pom(k, t, x, G, 0.8, CAPS[n], 1 if x < 540 else -1)
        unpoof(k, n, tu + 0.2 * k, x, expr="joy", flip=1 if x < 540 else -1, **ARMS_UP)
    f.effect(tu + 1.2, "confetti", B1[13] - tu, x=540, y=G - 1000, s=1.3)
    sh(t, B1[13], "escola", two(540, z=0.88), cast=[n for n, _ in KIDS])
    sfx((tu + 1.2, "laugh_crowd", 0.35))

    # ===================================================================== 10. ...but when he's nervous: "pru" (L14) + balloons
    t = B0[14]
    tn = w(14, "nervoso") - 0.1
    tr = w(14, "pru")
    clear(t)
    put("alfredo", t, 540, expr="smile")
    A["alfredo"].at(tn, 0.2, expr="worried", shake=0.5)
    for k in range(6):
        A["alfredo"].at(tr + 0.15 * k, 0.07, tilt=(14 if k % 2 == 0 else -14))
    sh(t, BLACK, "escola", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.85), cast=["alfredo"])
    ui(pow_(tr, BLACK, "PRU!"))
    sfx((tr, "ui_question", 0.5))
    m = BLACK + 2.0
    clear(BLACK)
    put("beto", BLACK, 330, expr="smile", flip=1)
    put("alfredo", BLACK, 740, expr="worried", flip=-1, shake=0.4)
    A["beto"].talk(BLACK + 0.1, m - 0.2)
    sh(BLACK, m, "escola", two(540, z=1.15), cast=["beto", "alfredo"])
    bub("btudo", BLACK + 0.05, m, 330, 580)
    A["alfredo"].talk(m + 0.1, END - 0.3)
    for k in range(4):
        A["alfredo"].at(m + 0.1 + 0.15 * k, 0.07, tilt=(14 if k % 2 == 0 else -14))
    A["alfredo"].at(m + 0.8, 0.1, tilt=0)
    sh(m, END, "escola", two(540, z=1.15), cast=["beto", "alfredo"], e="out")
    bub("bpru", m + 0.05, END, 740, 580, side=-1)
    ui((END - 2.2, END, PB.parte_f(0, END - 2.2, "FIM!", "ME SEGUE PRA MAIS SÉRIES")))
    for r in RULES:
        ui(r)
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[6], "epic"), (B0[12], "light")]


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
