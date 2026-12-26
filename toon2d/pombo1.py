"""'Quem perde o jogo da escola vira pombo', part 1 of 3: the statue game, and Beto's hiccup. Narration:
ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice pombo1 && python -m toon2d.beto_voice pombo1      word timings
python -m toon2d.pombo1 --check                                            check_*.jpg
python -m toon2d.pombo1                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "pombo1")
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

    bal("bperdi", "PERDI!")
    RULES = []

    # ===================================================================== 1. hook: the loser turns into a pigeon (L0)
    m = w(0, "escola") - 0.1
    clear(0.0)
    put("e3", 0.0, 540, expr="cry", **PLEAD)
    A["e3"].talk(0.05, 0.5)
    sh(0.0, m, "escola", cl(540, "e3", 1.6), cl(540, "e3", 1.75), cast=["e3"])
    bub("bperdi", 0.0, 0.6, 540, 520)
    poof("e3", 0.65, 0, 540, s=1.3)
    POM[0].at(1.2, m - 1.2, "lin", flap=(m - 1.2) * 3)
    f.shake(0.65, 0.3, 10)
    for k, (n, x) in enumerate((("e1", 230), ("e5", 540), ("e8", 850))):
        pom(k + 1, m, x, cap=CAPS[n], flip=1 if x < 540 else -1)
    pom(0, m, 380, cap=CAPS["e3"])
    POM[0].at(m, B1[0] - m, "lin", flap=(B1[0] - m) * 3, y=G - 120)
    sh(m, B1[0], "escola", two(540, z=1.0), cast=[])
    sfx((m + 0.1, "laugh_crowd", 0.25))
    RULES.append(rule(0.05, B1[0], "QUEM PERDE O JOGO DA ESCOLA VIRA POMBO"))

    # ===================================================================== 2. every pigeon was a student (L1)
    t = B0[1]
    clear(t)
    for k, (n, x, y) in enumerate((("e1", 140, G), ("e2", 330, G + 40), ("e4", 520, G), ("e5", 710, G + 40),
                                    ("e6", 900, G), ("e7", 240, G - 260), ("e8", 820, G - 260))):
        pom(k, t, x, y, 0.75, CAPS[n], 1 if k % 2 else -1)
    sh(t, B1[1], "praca", (540, G - 380, 0.95), (540, G - 380, 1.0), cast=[])
    ui(tag(t + 0.2, B1[1], "TODOS EX-ALUNOS"))
    sfx((t + 0.1, "ui_question", 0.4))

    # ===================================================================== 3. Beto feeds them bread (L2)
    t = B0[2]
    m = w(2, "porque") - 0.1
    clear(t)
    put("beto", t, 540, expr="smile", hold=PB.pao, **HOLD)
    for k, (n, x) in enumerate((("e1", 200), ("e2", 340), ("e4", 760), ("e5", 900))):
        pom(k, t, x, G, 0.7, CAPS[n], 1 if x < 540 else -1)
    f.effect(t + 0.4, "dust", 0.8, x=640, y=G - 40, s=0.6)
    sh(t, m, "praca", two(540, z=1.0), cast=["beto"])
    sfx((t + 0.4, "ui_pop", 0.3))
    clear(m)
    put("beto", m, 420, expr="happy", hold=PB.pao, **HOLD)
    pom(0, m, 720, G, 1.0, CAPS["e1"], -1)
    f.effect(m + 0.2, "hearts", B1[2] - m, x=700, y=G - 300, s=0.8)
    sh(m, B1[2], "praca", two(560, z=1.4), cast=["beto"])

    # ===================================================================== 4. drawn for the game: Beto... (L3)
    t = B0[3]
    m = w(3, "beto") - 0.1
    clear(t)
    put("diretora", t, 540, expr="smug", hold=PI.cartaz_f(["SORTEADO:", "BETO"], 0xFFF3BF, 0xC92A2A, stick=60),
        **SIGN)
    sh(t, m, "escola", cl(540, "diretora", 1.4), cl(540, "diretora", 1.5), cast=["diretora"])
    sfx((t + 0.1, "ui_drop", 0.4))
    put("beto", m, 540, expr="shock", **PLEAD)
    gone("diretora", m)
    f.shake(m + 0.1, 0.3, 8)
    sh(m, B1[3], "escola", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto"])
    sfx((m + 0.1, "ui_error", 0.5))

    # ===================================================================== 5. ...and Alfredo too (L4)
    t = B0[4]
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    sh(t, B1[4], "escola", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.75), cast=["alfredo"])
    ui(tag(t + 0.1, B1[4], "E O ALFREDO"))
    sfx((t + 0.1, "zap", 0.4))

    # ===================================================================== 6. first game: statue! (L5, L6)
    t = B0[5]
    te = w(5, "estátua")
    LINE = (("e1", 120), ("beto", 330), ("e5", 540), ("alfredo", 750), ("e8", 960))
    clear(t)
    put("diretora", t, 540, expr="smug", hold=PI.microfone, **HOLD)
    A["diretora"].talk(t + 0.1, te)
    sh(t, te - 0.05, "escola", cl(540, "diretora", 1.4), cl(540, "diretora", 1.5), cast=["diretora"])
    clear(te - 0.05)
    POSES = (ARMS_UP, FISTS, POINT, SHRUG, PLEAD)
    for k, (n, x) in enumerate(LINE):
        put(n, te - 0.05, x, expr="happy", flip=1 if x < 540 else -1)
        A[n].at(te, 0.15, expr="effort", **POSES[k])
    f.shake(te, 0.25, 8)
    sh(te - 0.05, B1[6], "escola", two(540, z=0.9), cast=[n for n, _ in LINE])
    ui(pow_(te, B1[5], "ESTÁTUA!"))
    sfx((te, "zap", 0.6))
    RULES.append(rule(B0[6], B1[6], "QUEM SE MEXER VIRA POMBO NA HORA"))

    # ===================================================================== 7. three sneeze: puf! pigeons! (L7, L8)
    t = B0[7]
    tp = w(7, "puf")
    TRIO = (("e1", 270), ("e5", 540), ("e8", 810))
    clear(t)
    for n, x in TRIO:
        put(n, t, x, expr="effort", flip=1 if x < 540 else -1, **dict(POSES[0] if n == "e1" else POINT))
    for k, (n, x) in enumerate(TRIO):
        ts = w(7, "espirraram") + 0.15 * k
        A[n].at(ts, 0.1, expr="shock", lean=-8)
        f.effect(ts, "atchim", 0.6, x=x + 60, y=G - 470, s=0.7)
        sfx((ts, "ui_pop", 0.3))
        poof(n, tp + 0.08 * k, k, x, s=1.0, flip=1 if x < 540 else -1)
        POM[k].at(B0[8], B1[8] + 0.3 - B0[8], "lin", flap=6.0, y=G - 600)
    sh(t, B1[8], "escola", two(540, z=1.0), cast=[n for n, _ in TRIO])
    ui(pow_(B0[8], B1[8], "POMBOS!"))
    sfx((B0[8] + 0.1, "whoosh", 0.4))

    # ===================================================================== 8. Beto holds... a hiccup is coming (L9)
    t = B0[9]
    clear(t)
    put("beto", t, 540, expr="effort", shake=0.15, **FISTS)
    A["beto"].at(w(9, "soluço"), 0.15, expr="worried", squash=1.04)
    f.effect(t + 0.3, "sweat", B1[9] - t, x=540, y=G - 470, s=1.0)
    sh(t, B1[9], "escola", cl(540, "beto", 1.7), cl(540, "beto", 2.0), cast=["beto"])
    ui(tag(t + 0.3, B1[9], "NÃO MEXE..."))

    # ===================================================================== 9. Alfredo pulls faces (L10)
    t = B0[10]
    m = w(10, "careta") - 0.05
    clear(t)
    put("alfredo", t, 540, expr="smug", **SHRUG)
    sh(t, m, "escola", cl(540, "alfredo", 1.7), cl(540, "alfredo", 1.85), cast=["alfredo"])
    for k, ex in enumerate(("dizzy", "joy", "love", "dizzy", "joy")):
        A["alfredo"].at(m + 0.28 * k, 0.05, expr=ex, tilt=(-12 if k % 2 else 12))
        sfx((m + 0.28 * k, "ui_toggle", 0.3))
    sh(m, B1[10], "escola", cl(540, "alfredo", 2.0), cl(540, "alfredo", 2.2), cast=["alfredo"])
    ui(tag(m + 0.1, B1[10], "CARETA NÃO CONTA!"))

    # ===================================================================== 10. 3... 2... 1... (L11-L13)
    for i, (txt, z) in enumerate((("3", 1.7), ("2", 1.9), ("1", 2.1))):
        t, t1 = B0[11 + i], B0[12 + i]
        clear(t)
        put("beto", t, 540, expr="effort", shake=0.3 + 0.2 * i, **FISTS)
        f.effect(t + 0.1, "sweat", t1 - t, x=540, y=G - 470, s=1.0)
        sh(t, t1, "escola", cl(540, "beto", z), cl(540, "beto", z + 0.1), cast=["beto"])
        ui(pow_(t + 0.05, t1, txt))
        sfx((t + 0.05, "wood_knock", 0.6))

    # ===================================================================== 11. ...and Beto hiccuped (L14)
    t = B0[14]
    th = w(14, "soluçou")
    clear(t)
    put("beto", t, 540, expr="effort", shake=0.8, **FISTS)
    A["beto"].at(th, 0.12, "back", jump=0.5, expr="shock", **ARMS_UP)
    A["beto"].at(th + 0.25, 0.2, jump=0.0)
    f.shake(th, 0.4, 16)
    f.effect(th, "burst", 0.5, x=540, y=G - 520, s=1.2)
    sh(t, END, "escola", cl(540, "beto", 1.8), cl(540, "beto", 2.3), cast=["beto"], e="out")
    ui(pow_(th + 0.02, BLACK + 0.3, "HIC!"))
    sfx((th, "boom", 0.5), (th + 0.02, "ui_question", 0.5))
    ui((BLACK + 0.3, END, PB.parte_f(2, BLACK + 0.3)))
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


SECTIONS = [(0, "light"), (B0[5], "dark"), (B0[11], "dark")]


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
