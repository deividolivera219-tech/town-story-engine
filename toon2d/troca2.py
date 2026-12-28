"""'Troca de corpo: o plano do Alfredo', part 2 of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice troca2 && python -m toon2d.beto_voice troca2      word timings
python -m toon2d.troca2 --check                                            check_*.jpg
python -m toon2d.troca2                                                    out.mp4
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
from . import troca_art as TA
from . import eleicao_art as EA
from . import gato_art as GA
from . import sofa_art as SO
from . import preso_art as PR
from . import velho_art as VA
from . import bonzinho_art as BZ
from . import clone_art as CA
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "troca2")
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




RED, NAVY, PURP = 0xE03131, 0x1B2A4A, 0x7048E8
TAGCOL = dict(BETO=RED, ALFREDO=NAVY)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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

    ROT = [f.prop("rot%d" % k, TA.rotulo, x=-3000, y=G, s=1.0, txt="", col=NAVY, a=1.0, z=950) for k in range(6)]
    P = dict(
        mirror=f.prop("mirror", TA.espelho, x=-3000, y=G, s=1.0, who="alfredo", ph=0.0, expr=0.0, z=-100),
        clock=f.prop("clock", TA.relogio, x=-3000, y=G - 900, s=1.0, txt="23:59", col=0xFF3B3B, z=-50),
        door=f.prop("door", TA.porta, x=-3000, y=G, s=1.0, lock=0.0, open=0.0, knock=0.0, z=-200),
        lustre=f.prop("lustre", TA.lustre, x=-3000, y=0, s=1.0, ph=0.0, z=-2000),
        rug=f.prop("rug", TA.tapete, x=-3000, y=G + 60, s=1.0, z=-2000),
        paint=f.prop("paint", TA.quadro, x=-3000, y=G - 800, s=1.0, z=-2000),
        bed=f.prop("bed", monstro.cama, x=-3000, y=G, s=1.0, feet=0.0, shake=0.0, z=-150),
        cat=f.prop("cat", GA.gato, x=-3000, y=G, s=1.0, flip=1, mouth=0.0, eyes=0.0, angry=0.0, run=0.0, ph=0.0,
                   tail=0.0, happy=0.0, fur=0.0, z=0),
        tv=f.prop("tv", SO.tv, x=-3000, y=G, s=1.0, ph=0.0, z=-100),
        mans=f.prop("mans", FA.mansao, x=-3000, y=G, s=1.0, z=-1500),
        table=f.prop("table", ES.mesa, x=-3000, y=G, s=1.0, z=200),
        zz=f.prop("zz", PR.zzz, x=-3000, y=G, s=1.0, ph=0.0, a=1.0, z=900),
        dog=f.prop("dog", PR.cachorro, x=-3000, y=G, s=1.0, wag=0.0, flip=1, z=0),
        urna=f.prop("urna", EA.urna, x=-3000, y=G, s=1.0, ph=0.0, z=100),
        chair=f.prop("chair", EA.cadeira, x=-3000, y=G, s=1.0, z=-300),
        dogh=f.prop("dogh", EA.casinha, x=-3000, y=G, s=1.0, z=-300),
        poca0=f.prop("poca0", EA.poca, x=-3000, y=G + 40, s=1.0, col=0xF783AC, z=-50),
        poca1=f.prop("poca1", EA.poca, x=-3000, y=G + 40, s=1.0, col=0xFFF3BF, z=-50),
        poca2=f.prop("poca2", EA.poca, x=-3000, y=G + 40, s=1.0, col=0x8CE99A, z=-50),
        broc=f.prop("broc", EA.brocolis, x=-3000, y=G - 500, s=1.0, ban=0.0, z=600),
        letters=f.prop("letters", EA.cartas, x=-3000, y=G, s=1.0, z=50),
    )
    BAL = {}
    ALLP = ["rot%d" % k for k in range(6)] + list(P)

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

    def lab(k, t, txt, x, n="beto", y=G, s=1.0, top=None):
        """Name tag k over actor n (standing at x, y, size s) from t: whose mind is in that body."""
        top = top if top is not None else y - 525 * H[n] * s - 25
        ROT[k].at(t, 0, x=x, y=top, s=s, txt=txt, col=TAGCOL.get(txt, PURP))
        ROT[k].at(t, 0, s=0.2 * s)
        ROT[k].at(t + 0.01, 0.3, "back", s=s)

    def labto(k, t0, t1, x1, e="lin"):
        ROT[k].at(t0, t1 - t0, e, x=x1)

    def clear(t):
        for n in PEOPLE:
            gone(n, t)
        for p_ in ROT + list(P.values()):
            p_.at(t, 0, x=-3000)

    def swap(t, xs):
        """The body-swap flash at the given x positions."""
        for x in xs:
            f.effect(t, "zap", 0.6, x=x, y=G - 500, s=1.2)
            f.effect(t + 0.05, "puf", 0.6, x=x, y=G - 300, s=1.0)
        f.shake(t, 0.35, 14)
        sfx((t, "zap", 0.6), (t + 0.05, "whoosh", 0.4))

    def zzz(t0, t1, x, y):
        P["zz"].at(t0, 0, x=x, y=y, ph=0.0, a=1.0)
        P["zz"].at(t0, t1 - t0, "lin", ph=(t1 - t0) * 1.2)

    bal("bxinga", "#@$%&!!")
    bal("bvoltar", "EU NÃO QUERO VOLTAR.")
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)
    RULES = []

    # ===================================================================== 1. at school, Alfredo-in-Beto's plan (L0)
    t = 0.0
    m1 = w(0, "xingou") - 0.1
    m2 = w(0, "colocou") - 0.1
    clear(t)
    put("beto", t, 200, expr="smug")
    A["beto"].walk(t + 0.1, 1.6, 470)
    lab(0, t + 0.05, "ALFREDO", 200)
    labto(0, t + 0.1, 1.6, 470)
    put("alfredo", t, 820, expr="worried", flip=-1)
    lab(1, t + 0.2, "BETO", 820, "alfredo")
    sh(t, m1, "escola", two(540, z=1.05), two(540, z=1.12), cast=["beto", "alfredo"])
    ui(tag(0.05, 1.8, "PARTE 2"))
    sfx((0.05, "whoosh", 0.5))
    clear(m1)
    put("beto", m1, 360, expr="angry", lean=8, **POINT)
    A["beto"].talk(m1 + 0.05, m2 - 0.1)
    put("diretora", m1, 740, expr="shock", flip=-1, lean=-8)
    lab(0, m1, "ALFREDO", 360)
    sh(m1, m2, "escola", two(550, z=1.15), two(550, z=1.22), cast=["beto", "diretora"])
    bub("bxinga", m1 + 0.05, m2, 330, 560)
    f.shake(m1 + 0.1, 0.3, 10)
    sfx((m1 + 0.05, "ui_scratch", 0.5), (m1 + 0.1, "ui_error", 0.4))
    clear(m2)
    put("diretora", m2, 720, expr="angry", flip=-1, **POINT)
    put("beto", m2, 360, expr="smug", **SHRUG)
    lab(0, m2, "ALFREDO", 360)
    sh(m2, B1[0], "escola", two(550, z=1.15), two(550, z=1.22), cast=["beto", "diretora"])
    ui(tag(m2 + 0.1, B1[0], "CASTIGO PRO BETO!"))
    sfx((m2 + 0.1, "ui_drop", 0.5))

    # ===================================================================== 2. Beto-in-Alfredo goes to the mansion (L1)
    t = B0[1]
    m = w(1, "descobriu") - 0.1
    clear(t)
    P["mans"].at(t, 0, x=540, y=G - 60, s=0.85)
    put("alfredo", t, 250, expr="worried")
    A["alfredo"].walk(t + 0.1, m, 520)
    lab(1, t + 0.05, "BETO", 250, "alfredo")
    labto(1, t + 0.1, m, 520)
    sh(t, m, "largo", two(540, z=0.8), two(540, z=0.86), cast=["alfredo"])
    clear(m)
    put("alfredo", m, 540, expr="worried", tilt=8, **SHRUG)
    lab(1, m, "BETO", 540, "alfredo")
    f.effect(m + 0.2, "quest", 1.2, x=650, y=G - 560, s=1.0)
    sh(m, B1[1], "largo", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.62), cast=["alfredo"])
    sfx((m + 0.2, "ui_question", 0.4))

    # ===================================================================== 3. huge... and empty (L2)
    t = B0[2]
    tv_ = w(2, "vazia")
    clear(t)
    P["lustre"].at(t, 0, x=540, y=G - 1700, s=1.0, ph=0.0)
    P["lustre"].at(t, B1[2] - t, "lin", ph=B1[2] - t)
    P["paint"].at(t, 0, x=820, y=G - 800, s=0.7)
    P["rug"].at(t, 0, x=540, y=G + 80, s=1.0)
    put("alfredo", t, 540, s=0.75, expr="sad")
    lab(1, t, "BETO", 540, "alfredo", s=0.75)
    sh(t, B1[2], "corredor_casa", two(540, z=0.9), two(540, z=0.72), cast=["alfredo"], e="out")
    ui(tag(tv_, B1[2], "VAZIA"))
    sfx((tv_, "deflate", 0.4))

    # ===================================================================== 4. Alfredo's dad is never home (L3)
    t = B0[3]
    clear(t)
    put("empresario", t, 260, expr="neutral", hold=BZ.celular, **HOLD)
    A["empresario"].walk(t + 0.1, B1[3], 760)
    A["empresario"].talk(t + 0.1, B1[3] - 0.1)
    sh(t, B1[3], "avenida", two(520, z=1.0), two(560, z=1.06), cast=["empresario"])
    ui(tag(t + 0.1, B1[3], "O PAI DO ALFREDO: SEMPRE FORA"))
    sfx((t + 0.1, "ui_toggle", 0.3))

    # ===================================================================== 5. the fridge note (L4)
    t = B0[4]
    tb = w(4, "bilhete")
    clear(t)
    put("alfredo", t, 560, expr="worried", lookx=0.7, **POINT)
    lab(1, t, "BETO", 560, "alfredo")
    sh(t, tb - 0.1, "kitchen", two(640, z=1.1), two(640, z=1.16), cast=["alfredo"])
    clear(tb - 0.1)
    put("alfredo", tb - 0.1, 540, expr="sad")
    sh(tb - 0.1, B1[4], "kitchen", (540, G - 700, 1.0), (540, G - 700, 1.05), cast=["alfredo"])
    ui((tb, B1[4], TA.bilhete_f(tb)))
    sfx((tb, "ui_pop", 0.4), (w(4, "janta"), "deflate", 0.3))

    # ===================================================================== 6. Beto's mom hugs Alfredo (L5)
    t = B0[5]
    m = w(5, "deu") - 0.1
    clear(t)
    put("beto", t, 380, expr="neutral", lookx=0.6)
    put("mae_beto", t, 780, expr="joy", flip=-1, **ARMS_UP)
    lab(0, t, "ALFREDO", 380)
    sh(t, m, "sala_casa", two(560, z=1.1), two(560, z=1.16), cast=["beto", "mae_beto"])
    ui(tag(t + 0.1, m, "ENQUANTO ISSO..."))
    clear(m)
    put("beto", m, 410, expr="shock", **HUG_L)
    put("mae_beto", m, 690, expr="joy", **HUG_R)
    A["beto"].at(w(5, "filho"), 0.3, expr="moved")
    lab(0, m, "ALFREDO", 410)
    f.effect(m + 0.2, "hearts", B1[5] - m, x=550, y=G - 600, s=1.0)
    sh(m, B1[5], "sala_casa", two(550, z=1.25), two(550, z=1.35), cast=["beto", "mae_beto"])
    ui(tag(w(5, "achando"), B1[5], "ACHANDO QUE ERA O FILHO"))
    sfx((m + 0.1, "ding", 0.4))

    # ===================================================================== 7. ...and Alfredo cried (L6)
    t = B0[6]
    clear(t)
    put("beto", t, 430, expr="cry", **HUG_L)
    put("mae_beto", t, 690, expr="love", **HUG_R)
    lab(0, t, "ALFREDO", 430)
    sh(t, B1[6], "sala_casa", cl(470, "beto", 1.6), cl(470, "beto", 1.8), cast=["beto", "mae_beto"])
    ui(tag(t + 0.2, B1[6], "PELA PRIMEIRA VEZ"))
    sfx((w(6, "chorou"), "deflate", 0.3))

    # ===================================================================== 8. how to swap back (L7)
    t = B0[7]
    m = w(7, "os") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="worried", hold=CA.livro, **HOLD)
    A["alfredo"].at(w(7, "descobriu"), 0.2, "back", expr="joy", jump=0.2)
    A["alfredo"].at(w(7, "descobriu") + 0.3, 0.2, jump=0.0)
    lab(1, t, "BETO", 540, "alfredo")
    f.effect(w(7, "descobriu"), "shine", 1.0, x=540, y=G - 600, s=1.2)
    sh(t, m, "room_night", cl(540, "alfredo", 1.45), cl(540, "alfredo", 1.6), cast=["alfredo"])
    ui(tag(t + 0.2, m, "COMO DESTROCAR?"))
    sfx((w(7, "descobriu"), "ding", 0.5))
    clear(m)
    P["clock"].at(m, 0, x=540, y=G - 640, s=0.8, txt="23:00", col=0xFF3B3B)
    put("beto", m, 620, **dict(LIE, expr="neutral"))
    put("alfredo", m, 1060, **dict(LIE, expr="neutral", y=G + 170))
    zzz(m, B1[7], 300, G - 200)
    sh(m, B1[7], "quarto_noite", two(540, z=0.95), two(540, z=1.02), cast=["beto", "alfredo"])
    RULES.append(rule(m, B1[7], "PRA DESTROCAR: DORMIR NO MESMO QUARTO ANTES DA MEIA-NOITE"))
    sfx((m + 0.1, "rise", 0.4))

    # ===================================================================== 9. the door is locked (L8)
    t = B0[8]
    tt = w(8, "trancou")
    td = w(8, "disse") - 0.1
    clear(t)
    P["door"].at(t, 0, x=780, y=G, s=1.0, lock=0.0, open=0.0)
    put("alfredo", t, 120, expr="worried")
    A["alfredo"].walk(t + 0.1, tt - 0.2, 480, kind="run")
    lab(1, t, "BETO", 120, "alfredo")
    labto(1, t + 0.1, tt - 0.2, 480, "out")
    P["door"].at(tt, 0.3, "back", lock=1.0)
    A["alfredo"].at(tt + 0.05, 0.15, expr="shock", jump=0.15)
    A["alfredo"].at(tt + 0.3, 0.2, jump=0.0)
    f.shake(tt + 0.05, 0.3, 12)
    sh(t, td, "corredor_casa", two(560, z=1.0), two(600, z=1.12), cast=["alfredo"])
    sfx((tt + 0.05, "metal_heavy", 0.6))
    clear(td)
    P["door"].at(td, 0, x=540, y=G, s=1.0, lock=1.0, open=0.0)
    put("beto", td, 540, expr="sad", z=400)
    lab(0, td, "ALFREDO", 540)
    sh(td, END, "quarto_noite", cl(540, "beto", 1.4), cl(540, "beto", 1.75), cast=["beto"], e="out")
    bub("bvoltar", td + 0.1, BLACK + 0.2, 560, 500)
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


SECTIONS = [(0,"light"),(B0[2],"dark"),(B0[8],"dark")]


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
