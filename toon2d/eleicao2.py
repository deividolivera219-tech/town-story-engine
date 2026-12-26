"""'Eleição: as leis do Alfredo', part 2 of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice eleicao2 && python -m toon2d.beto_voice eleicao2      word timings
python -m toon2d.eleicao2 --check                                            check_*.jpg
python -m toon2d.eleicao2                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "eleicao2")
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

    RULES = []
    TOP = (540, G - 495, 1.0)                                      # people low, room for a card on top

    # ===================================================================== 1. '...to enter his own house!' (L0)
    t = 0.0
    clear(t)
    put("beto", t, 500, expr="worried", lookx=0.6)
    A["beto"].at(0.3, 0.15, "back", expr="shock", jump=0.25, lean=-12, x=380)
    A["beto"].at(0.6, 0.2, jump=0.0, lean=0)
    put("policial", t, 760, expr="angry", flip=-1, **POINT)
    f.shake(0.3, 0.3, 12)
    sh(t, B1[0], "house_simple", TOP, push(TOP, 1.06), cast=["beto", "policial"])
    ui((0.0, B1[0], EA.lei_f(-1.0, "LEI Nº 1", "...ENTRAR NA PRÓPRIA CASA!", y=600)))
    ui(tag(0.05, B1[0], "PARTE 2"))
    sfx((0.3, "boom", 0.5), (0.35, "ui_error", 0.4))

    # ===================================================================== 2. Beto sleeps in the doghouse (L1)
    t = B0[1]
    clear(t)
    P["dogh"].at(t, 0, x=560, y=G, s=0.9)
    put("beto", t, 900, **dict(LIE, expr="sad"))
    P["dog"].at(t, 0, x=200, y=G, s=1.0, wag=0.0, flip=1)
    P["dog"].at(t, B1[1] - t, "lin", wag=(B1[1] - t) * 3)
    zzz(t + 0.5, B1[1], 600, G - 250)
    sh(t, B1[1], "bairro_noite", two(540, z=0.95), two(540, z=1.02), cast=["beto"])
    ui(tag(w(1, "casinha"), B1[1], "CASINHA DO CACHORRO"))
    sfx((t + 0.2, "deflate", 0.4))

    # ===================================================================== 3. the other laws were worse (L2)
    t = B0[2]
    clear(t)
    P["chair"].at(t, 0, x=540, y=G, s=0.85)
    put("alfredo", t, 540, expr="smug", z=200, hold=EA.caneta, **HOLD)
    for k in range(8):
        A["alfredo"].at(t + 0.1 + 0.25 * k, 0.12, armR=30 + 18 * (k % 2))
    sh(t, B1[2], "prefeitura", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.45), cast=["alfredo"])
    for k, txt in enumerate(("LEI Nº 2", "LEI Nº 3", "LEI Nº 4")):
        ui(tag(t + 0.2 + 0.8 * k, t + 1.0 + 0.8 * k, txt))
        sfx((t + 0.2 + 0.8 * k, "ui_scratch", 0.4))

    # ===================================================================== 4. ice cream for every meal (L3)
    t = B0[3]
    cuts3 = (t, w(3, 6) - 0.1, w(3, 8) - 0.1, w(3, 11) - 0.1, B1[3])
    SETS = (("kitchen", "SORVETE NO ALMOÇO", "joy"), ("kitchen", "NO CAFÉ", "smile"),
            ("restaurant", "NO ALMOÇO", "worried"), ("kitchen_night", "E NA JANTA", "dizzy"))
    FAM = (("pai", 300), ("e1", 540), ("mae_beto", 780))
    for k, (sc, txt, ex) in enumerate(SETS):
        a_, b_ = cuts3[k], cuts3[k + 1]
        clear(a_)
        P["table"].at(a_, 0, x=540, y=G, s=1.0)
        for n, x in FAM:
            put(n, a_, x, expr=ex, flip=1 if x < 540 else -1, hold=EA.sorvete, **HOLD)
        sh(a_, b_, sc, two(540, z=1.0 + 0.06 * k), two(540, z=1.06 + 0.06 * k), cast=[n for n, _ in FAM])
        ui(tag(a_ + 0.05, b_, txt))
        sfx((a_ + 0.05, "ui_pop", 0.35))

    # ===================================================================== 5. the whole city with a bellyache (L4)
    t = B0[4]
    SICK = (("senhora", 160), ("homem", 420), ("e2", 680), ("policial", 930))
    clear(t)
    for n, x in SICK:
        put(n, t, x, expr="dizzy", lean=18, flip=1 if x < 540 else -1, **FISTS)
        f.effect(t + 0.2, "sweat", B1[4] - t, x=x, y=G - 480, s=0.8)
    sh(t, B1[4], "avenida", two(540, z=0.95), two(540, z=1.02), cast=[n for n, _ in SICK])
    ui(tag(t + 0.2, B1[4], "DOR DE BARRIGA"))
    sfx((t + 0.2, "deflate", 0.5), (t + 1.0, "deflate", 0.4))

    # ===================================================================== 6. school closed, kids at work (L5)
    t = B0[5]
    m = w(5, "e") - 0.1
    clear(t)
    put("diretora", t, 540, expr="sad", hold=PI.cartaz_f(["ESCOLA", "FECHADA"], 0xFFF3BF, 0xC92A2A), **SIGN)
    sh(t, m, "escola", cl(540, "diretora", 1.25), cl(540, "diretora", 1.35), cast=["diretora"])
    sfx((t + 0.1, "ui_drop", 0.5))
    clear(m)
    P["table"].at(m, 0, x=420, y=G, s=1.0)
    put("pai", m, 420, expr="worried")
    f.effect(m + 0.2, "sweat", B1[5] - m, x=420, y=G - 480, s=1.0)
    put("e1", m, 700, expr="joy", **ARMS_UP)
    A["e1"].walk(m + 0.1, m + 1.2, 950)
    A["e1"].walk(m + 1.2, B1[5], 650)
    put("e3", m, 950, expr="joy", flip=-1, **ARMS_UP)
    A["e3"].walk(m + 0.1, m + 1.2, 650)
    A["e3"].walk(m + 1.2, B1[5], 950)
    sh(m, B1[5], "room", two(640, z=1.0), two(640, z=1.06), cast=["pai", "e1", "e3"])
    ui(tag(m + 0.1, B1[5], "CRIANÇAS NO TRABALHO"))
    sfx((m + 0.2, "laugh_crowd", 0.2))

    # ===================================================================== 7. chaos (L6)
    t = B0[6]
    RUN = (("e1", 100, 950), ("homem", 950, 100), ("e4", 300, 1000), ("senhora", 800, 50))
    clear(t)
    for n, x0, x1 in RUN:
        put(n, t, x0, expr="shock", flip=1 if x1 > x0 else -1, **ARMS_UP)
        A[n].walk(t + 0.05, B1[6], x1, kind="run")
    f.effect(t + 0.2, "smoke", B1[6] - t, x=540, y=G - 300, s=1.2)
    f.shake(t + 0.1, 0.5, 14)
    sh(t, B1[6], "avenida", two(540, z=0.95), two(540, z=1.05), cast=[n for n, _, _ in RUN])
    ui(pow_(w(6, "caos"), B1[6], "CAOS!"))
    sfx((t + 0.1, "whoosh", 0.4), (w(6, "caos"), "boom", 0.5))

    # ===================================================================== 8. the petition: 1000 signatures (L7)
    t = B0[7]
    m = w(7, "com") - 0.1
    KIDS = (("e1", 170), ("e2", 360), ("e3", 720), ("e5", 910))
    clear(t)
    put("beto", t, 540, expr="effort", hold=EA.peticao, **HOLD)
    A["beto"].talk(t + 0.1, m)
    for n, x in KIDS:
        put(n, t, x, expr="effort", flip=1 if x < 540 else -1, **FISTS)
    sh(t, m, "praca", two(540, z=1.0), two(540, z=1.06), cast=["beto"] + [n for n, _ in KIDS])
    ui(tag(w(7, "abaixo-assinado"), m, "ABAIXO-ASSINADO"))
    sfx((t + 0.2, "ui_pop", 0.4))
    clear(m)
    put("beto", m, 540, expr="effort", hold=EA.peticao, **HOLD)
    for n, x in KIDS:
        put(n, m, x, expr="effort", flip=1 if x < 540 else -1, **FISTS)
    sh(m, B1[7], "praca", TOP, push(TOP, 1.04), cast=["beto"] + [n for n, _ in KIDS])
    ui((m, B1[7], EA.contador_f(m, m + 0.1, 0, 0, y=560)))
    RULES.append(rule(m, B1[7], "COM 1000 ASSINATURAS, O PREFEITO SAI"))
    sfx((m + 0.05, "rise", 0.4))

    # ===================================================================== 9. 999 (L8)
    t = B0[8]
    clear(t)
    put("beto", t, 540, expr="joy", hold=EA.peticao, **HOLD)
    for k, (n, x) in enumerate(KIDS):
        put(n, t, x, expr="joy", flip=1 if x < 540 else -1, **ARMS_UP)
        A[n].at(t + 0.3 + 0.3 * k, 0.15, "back", jump=0.25)
        A[n].at(t + 0.6 + 0.3 * k, 0.2, jump=0.0)
        sfx((t + 0.3 + 0.3 * k, "ui_pop", 0.35))
    sh(t, B1[8], "praca", TOP, push(TOP, 1.06), cast=["beto"] + [n for n, _ in KIDS])
    ui((t, B1[8], EA.contador_f(t, w(8, "nove") + 0.3, 0, 999, y=560)))
    sfx((w(8, "nove") + 0.3, "ding", 0.5))

    # ===================================================================== 10. one missing... Alfredo himself (L9)
    t = B0[9]
    m = w(9, "única") - 0.15
    ta = w(9, "alfredo")
    clear(t)
    put("beto", t, 540, expr="worried", hold=EA.peticao, **HOLD)
    for n, x in KIDS:
        put(n, t, x, expr="worried", flip=1 if x < 540 else -1)
    sh(t, m, "praca", TOP, push(TOP, 1.06), cast=["beto"] + [n for n, _ in KIDS])
    ui((t, m, EA.contador_f(t - 1.0, t - 0.5, 999, 999, y=560)))
    ui(tag(t + 0.1, m, "FALTA 1"))
    sfx((t + 0.1, "ui_question", 0.4))
    clear(m)
    P["chair"].at(m, 0, x=540, y=G, s=0.85)
    put("alfredo", m, 540, expr="smug", z=200, **FISTS)
    A["alfredo"].at(ta, 0.15, "back", expr="shock", jump=0.15)
    A["alfredo"].at(ta + 0.3, 0.2, jump=0.0)
    f.shake(ta, 0.35, 12)
    sh(m, END, "prefeitura", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.7), cast=["alfredo"], e="out")
    ui(pow_(ta + 0.05, BLACK + 0.3, "O ALFREDO!"))
    sfx((ta, "boom", 0.5))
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


SECTIONS = [(0,"dark"),(B0[3],"light"),(B0[9],"dark")]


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
