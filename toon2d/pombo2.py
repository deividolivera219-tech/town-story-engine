"""'Quem perde o jogo da escola vira pombo', part 2 of 3: tug of war, and the final announced. Narration:
ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice pombo2 && python -m toon2d.beto_voice pombo2      word timings
python -m toon2d.pombo2 --check                                            check_*.jpg
python -m toon2d.pombo2                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "pombo2")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 3.5                                                  # stay under 2:02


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

    RULES = []
    BIG = (("e2", 700), ("e4", 860), ("e6", 1020))

    # ===================================================================== 1. the hiccup... and the bell (L0, L1)
    tb = w(0, "sinal") - 0.1
    clear(0.0)
    put("beto", 0.0, 540, expr="effort", shake=0.6, **FISTS)
    A["beto"].at(0.3, 0.12, "back", jump=0.5, expr="shock", **ARMS_UP)
    A["beto"].at(0.55, 0.2, jump=0.0)
    f.shake(0.3, 0.35, 14)
    sh(0.0, tb, "escola", cl(540, "beto", 1.8), cl(540, "beto", 2.0), cast=["beto"])
    ui(pow_(0.32, tb, "HIC!"))
    ui(tag(0.05, tb, "PARTE 2"))
    sfx((0.3, "boom", 0.4), (0.32, "ui_question", 0.5))
    put("beto", tb, 540, expr="shock", **ARMS_UP)
    for n, x in (("e1", 150), ("e5", 350), ("alfredo", 760), ("e8", 950)):
        put(n, tb, x, expr="shock", flip=1 if x < 540 else -1)
    f.effect(tb + 0.05, "wave", 0.8, x=540, y=G - 900, s=1.4)
    sh(tb, B1[0], "escola", two(540, z=0.9), cast=["beto", "e1", "e5", "alfredo", "e8"])
    ui(pow_(tb + 0.05, B1[0], "TRIIIM!"))
    sfx((tb + 0.05, "ding", 0.7), (tb + 0.15, "ding", 0.6))
    t = B0[1]
    clear(t)
    put("beto", t, 540, expr="joy", **ARMS_UP)
    A["beto"].at(t + 0.1, 0.2, "back", jump=0.5)
    A["beto"].at(t + 0.4, 0.2, jump=0.0)
    f.effect(t + 0.1, "confetti", B1[1] - t, x=540, y=G - 900, s=1.0)
    sh(t, B1[1], "escola", cl(540, "beto", 1.7), cl(540, "beto", 1.85), cast=["beto"])
    ui(tag(t + 0.1, B1[1], "SALVO!"))
    sfx((t + 0.1, "rise", 0.4))

    # ===================================================================== 2. Alfredo is furious (L2)
    t = B0[2]
    clear(t)
    put("alfredo", t, 540, expr="angry", shake=0.4, **FISTS)
    f.effect(t + 0.2, "smoke", B1[2] - t, x=540, y=G - 620, s=1.0)
    sh(t, B1[2], "escola", cl(540, "alfredo", 1.7), cl(540, "alfredo", 1.9), cast=["alfredo"])
    sfx((t + 0.2, "zap", 0.4))

    # ===================================================================== 3. tug of war, Beto with Alfredo (L3, L4)
    t = B0[3]
    clear(t)
    put("diretora", t, 540, expr="smug", hold=PI.microfone, **HOLD)
    A["diretora"].talk(t + 0.1, B1[3] - 0.1)
    sh(t, B1[3], "escola", cl(540, "diretora", 1.4), cl(540, "diretora", 1.5), cast=["diretora"])
    ui(pow_(w(3, "cabo"), B1[3], "CABO DE GUERRA!"))
    sfx((w(3, "cabo"), "ui_drop", 0.5))
    t = B0[4]
    clear(t)
    put("beto", t, 380, expr="worried", flip=1)
    put("alfredo", t, 690, expr="angry", flip=-1, armL=20, armR=20, elbL=-120, elbR=-120)
    sh(t, B1[4], "escola", two(540, z=1.25), cast=["beto", "alfredo"])
    ui(tag(t + 0.2, B1[4], "MESMO TIME?!"))
    sfx((t + 0.3, "ui_error", 0.4))

    # ===================================================================== 4. the other team: twice their size (L5)
    t = B0[5]
    clear(t)
    put("beto", t, 60, expr="shock", flip=1)
    put("alfredo", t, 220, expr="shock", flip=1)
    for n, x in BIG:
        put(n, t, x - 60, s=1.6, expr="smug", flip=-1, **FISTS)
    rope.at(t, 0, x=110, x2=980, y=G - 210)
    sh(t, B1[5], "garden", (540, G - 600, 0.62), (540, G - 600, 0.66), cast=["beto", "alfredo"] + [n for n, _ in BIG])
    ui(tag(t + 0.3, B1[5], "O DOBRO DO TAMANHO"))
    sfx((t + 0.3, "metal_heavy", 0.4))

    # ===================================================================== 5. Beto ties the rope to the tree (L6)
    t = B0[6]
    tt = w(6, "amarrou")
    clear(t)
    tree.at(t, 0, x=300)
    put("beto", t, 480, expr="smug", lookx=0.0)
    f.effect(t + 0.1, "mind", tt - t, x=560, y=G - 520, s=0.8)
    A["beto"].at(tt, 0.3, x=380, lean=10, armL=60, armR=60, elbL=-40, elbR=-40)
    rope.at(tt, 0, x=300, x2=1200, y=G - 160)
    sh(t, B1[6], "garden", (480, G - 420, 1.05), (440, G - 400, 1.15), cast=["beto"])
    ui(tag(t + 0.2, B1[6], "IDEIA!"))
    sfx((t + 0.1, "ding", 0.6), (tt + 0.2, "rip", 0.3))

    # ===================================================================== 6. they pull... and all fall: pigeons! (L7-L9)
    t = B0[7]
    tc = w(7, "caiu")
    clear(t)
    tree.at(t, 0, x=120)
    rope.at(t, 0, x=120, x2=980, y=G - 220)
    put("beto", t, 280, expr="smug", flip=1)
    put("alfredo", t, 420, expr="shock", flip=1)
    for n, x in BIG:
        put(n, t, x - 100, s=1.4, expr="effort", flip=-1, lean=-18, armL=80, armR=80, elbL=0, elbR=0)
        A[n].at(t + 0.1, 0.4, lean=-26, shake=0.5)
        A[n].at(tc, 0.3, **dict(LIE, expr="dizzy", y=G + 80, lean=-80))
    rope.at(tc, 0.3, x2=600, y=G - 80)
    f.shake(tc + 0.2, 0.3, 12)
    f.effect(tc + 0.2, "dust", 0.7, x=780, y=G, s=1.3)
    sfx((tc + 0.2, "bodyfall", 0.7))
    for k, (n, x) in enumerate(BIG):
        poof(n, B0[8] + 0.27 * k + 0.05, k, x - 180, s=1.0, flip=-1)
        POM[k].at(B0[9], B1[9] - B0[9] + 0.6, "lin", flap=4.0, y=G - 300)
    rope.at(B0[8], 0, x=-3000)
    sh(t, B1[9], "garden", (560, G - 520, 0.82), (560, G - 480, 0.88), cast=["beto", "alfredo"] + [n for n, _ in BIG])
    ui(pow_(B0[9], B1[9], "POMBOS!"))
    sfx((B0[9], "whoosh", 0.4))

    # ===================================================================== 7. Beto's idea, Alfredo's fame (L10)
    t = B0[10]
    m = w(10, "mas") - 0.1
    clear(t)
    put("beto", t, 540, expr="proud", **FISTS)
    sh(t, m, "escola", cl(540, "beto", 1.7), cl(540, "beto", 1.8), cast=["beto"])
    put("alfredo", m, 620, expr="proud", hold=PB.trofeu, **SIGN)
    put("beto", m, 230, expr="angry", **POINT)
    for n, x in (("e1", 860), ("e5", 1000)):
        put(n, m, x, expr="love", flip=-1, **ARMS_UP)
    f.effect(m + 0.1, "confetti", B1[10] - m, x=620, y=G - 900, s=1.0)
    sh(m, B1[10], "escola", two(560, z=0.95), cast=["beto", "alfredo", "e1", "e5"])
    ui(tag(m + 0.1, B1[10], "A IDEIA ERA DO BETO!"))
    sfx((m + 0.1, "laugh_crowd", 0.35))

    # ===================================================================== 8. the final: Beto vs Alfredo (L11)
    t = B0[11]
    m = w(11, "beto") - 0.1
    clear(t)
    put("diretora", t, 540, expr="smug",
        hold=PI.cartaz_f(["A FINAL", "BETO x ALFREDO"], 0xFFF3BF, 0xC92A2A, stick=60), **SIGN)
    sh(t, m, "escola", cl(540, "diretora", 1.3), cl(540, "diretora", 1.4), cast=["diretora"])
    sfx((t + 0.1, "ui_drop", 0.5))
    put("beto", m, 330, expr="angry", flip=1, **FISTS)
    put("alfredo", m, 750, expr="angry", flip=-1, **FISTS)
    f.effect(m + 0.1, "zap", B1[11] - m, x=540, y=G - 420, s=1.0)
    sh(m, B1[11], "escola", two(540, z=1.25), cast=["beto", "alfredo"])
    ui(pow_(m + 0.05, B1[11], "VS"))
    sfx((m + 0.05, "boom", 0.5))

    # ===================================================================== 9. the whole family turns into pigeons (L12)
    t = B0[12]
    m = w(12, "com") - 0.1
    clear(t)
    put("diretora", t, 540, expr="smug", hold=PI.microfone, **HOLD)
    A["diretora"].talk(t + 0.1, m)
    sh(t, m, "escola", cl(540, "diretora", 1.5), cl(540, "diretora", 1.7), cast=["diretora"])
    put("beto", m, 170, expr="shock")
    put("mae_beto", m, 340, expr="shock")
    put("alfredo", m, 720, expr="shock", flip=-1)
    put("pai", m, 900, expr="shock", flip=-1)
    sh(m, B1[12], "escola", two(540, z=0.9), cast=["beto", "mae_beto", "alfredo", "pai"])
    sfx((m + 0.1, "deflate", 0.5))
    RULES.append(rule(t, B1[12], "QUEM PERDER A FINAL: A FAMÍLIA TODA VIRA POMBO"))

    # ===================================================================== 10. Beto's mom goes pale (L13) + card
    t = B0[13]
    clear(t)
    put("mae_beto", t, 540, expr="shock", shake=0.5, **PLEAD)
    f.effect(t + 0.2, "sweat", END - t, x=540, y=G - 520, s=1.0)
    sh(t, END, "escola", cl(540, "mae_beto", 1.7), cl(540, "mae_beto", 2.1), cast=["mae_beto"], e="out")
    sfx((t + 0.3, "ui_question", 0.4))
    ui((BLACK + 0.3, END, PB.parte_f(3, BLACK + 0.3)))
    sfx((BLACK + 0.3, "whoosh", 0.5))
    for r in RULES:
        ui(r)
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[3], "light"), (B0[11], "dark")]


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
