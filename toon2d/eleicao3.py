"""'Eleição: a última assinatura', part 3 of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice eleicao3 && python -m toon2d.beto_voice eleicao3      word timings
python -m toon2d.eleicao3 --check                                            check_*.jpg
python -m toon2d.eleicao3                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "eleicao3")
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

    bal("bning", "NINGUÉM GOSTA DE MIM.")
    bal("bnem", "NEM SENDO PREFEITO.")
    bal("bgost", "AS PESSOAS GOSTAM")
    bal("bcuida", "DE QUEM CUIDA DELAS,")
    bal("bsorv", "NÃO DE QUEM DÁ SORVETE.")
    bal("bbuu", "BUUU!")
    TOP = (540, G - 495, 1.0)                                      # people low, room for a card on top

    # ===================================================================== 1. Beto goes to city hall (L0)
    t = 0.0
    clear(t)
    P["chair"].at(t, 0, x=880, y=G, s=0.8)
    put("beto", t, 120, expr="effort", hold=EA.peticao, **HOLD)
    A["beto"].walk(0.05, B1[0], 520)
    sh(t, B1[0], "prefeitura", two(520, z=0.95), two(540, z=1.02), cast=["beto"])
    ui(tag(0.05, B1[0], "PARTE 3"))
    sfx((0.05, "whoosh", 0.5))

    # ===================================================================== 2. alone, melted ice cream, letters (L1)
    t = B0[1]
    m1 = w(1, "cercado") - 0.1
    m2 = w(1, "cartas") - 0.1
    clear(t)
    P["chair"].at(t, 0, x=540, y=G, s=0.85)
    put("alfredo", t, 540, s=0.8, expr="sad", z=200)
    sh(t, m1, "prefeitura", two(540, z=0.85), two(540, z=0.8), cast=["alfredo"], e="out")
    ui(tag(w(1, "sozinho"), m1, "SOZINHO"))
    clear(m1)
    P["chair"].at(m1, 0, x=540, y=G, s=0.85)
    put("alfredo", m1, 540, expr="sad", z=200)
    for k, x in enumerate((230, 830, 560)):
        P["poca%d" % k].at(m1, 0, x=x, y=G + (40 if k < 2 else 140), s=1.0 if k < 2 else 1.2)
    sh(m1, m2, "prefeitura", two(540, z=1.0), two(540, z=1.06), cast=["alfredo"])
    ui(tag(w(1, "sorvete"), m2, "SORVETE DERRETIDO"))
    sfx((w(1, "sorvete"), "deflate", 0.4))
    clear(m2)
    P["letters"].at(m2, 0, x=540, y=G + 60, s=1.5)
    put("alfredo", m2, 540, expr="sad", z=-100)
    sh(m2, B1[1], "prefeitura", two(540, z=1.05), two(540, z=1.12), cast=["alfredo"])
    sfx((m2 + 0.1, "ui_drop", 0.5))

    # ===================================================================== 3. 'nobody likes me... not even as mayor' (L2)
    t = B0[2]
    tn = w(2, "nem") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="cry", **PLEAD)
    sh(t, B1[2], "prefeitura", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.7), cast=["alfredo"])
    bub("bning", t + 0.05, tn, 560, 470)
    bub("bnem", tn, B1[2], 560, 470)
    sfx((t + 0.1, "deflate", 0.3))

    # ===================================================================== 4. Beto: 'people like who cares for them' (L3)
    t = B0[3]
    tn = w(3, "não") - 0.1
    clear(t)
    put("beto", t, 360, expr="smile", **POINT)
    A["beto"].talk(w(3, "as"), B1[3] - 0.1)
    put("alfredo", t, 740, expr="sad", flip=-1)
    A["alfredo"].at(tn + 0.3, 0.3, expr="worried")
    sh(t, B1[3], "prefeitura", two(550, z=1.15), two(550, z=1.25), cast=["beto", "alfredo"])
    bub("bgost", w(3, "as"), w(3, "de") - 0.1, 540, 430)
    bub("bcuida", w(3, "de") - 0.1, tn, 540, 430)
    bub("bsorv", tn, B1[3], 540, 430)

    # ===================================================================== 5. he thought... and took the pen (L4)
    t = B0[4]
    m = w(4, "e") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="worried", tilt=8, **SHRUG)
    f.effect(t + 0.2, "quest", m - t, x=650, y=G - 560, s=1.0)
    sh(t, m, "prefeitura", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.62), cast=["alfredo"])
    sfx((t + 0.2, "ui_question", 0.4))
    clear(m)
    put("alfredo", m, 540, expr="proud", hold=EA.caneta, **HOLD)
    f.effect(m + 0.1, "shine", 0.8, x=640, y=G - 420, s=1.0)
    sh(m, B1[4], "prefeitura", cl(540, "alfredo", 1.7), cl(540, "alfredo", 1.85), cast=["alfredo"])
    sfx((m + 0.1, "ding", 0.5))

    # ===================================================================== 6. he signs against himself (L5)
    t = B0[5]
    clear(t)
    put("beto", t, 400, expr="shock", hold=EA.peticao, **HOLD)
    put("alfredo", t, 660, expr="proud", flip=-1, hold=EA.caneta, **HOLD)
    for k in range(6):
        A["alfredo"].at(t + 0.4 + 0.2 * k, 0.1, armR=30 + 18 * (k % 2))
    A["beto"].at(t + 1.8, 0.3, expr="joy")
    sh(t, B1[5], "prefeitura", two(530, z=1.25), two(530, z=1.35), cast=["beto", "alfredo"])
    ui(tag(w(5, "contra"), B1[5], "CONTRA ELE MESMO"))
    sfx((t + 0.4, "ui_scratch", 0.5))

    # ===================================================================== 7. a thousand! (L6)
    t = B0[6]
    clear(t)
    put("beto", t, 380, expr="joy", **ARMS_UP)
    put("alfredo", t, 700, expr="smile", flip=-1)
    f.effect(t + 0.3, "confetti", B1[6] - t, x=540, y=G - 900, s=1.2)
    sh(t, B1[6], "prefeitura", TOP, push(TOP, 1.05), cast=["beto", "alfredo"])
    ui((t, B1[6], EA.contador_f(t, t + 0.3, 999, 1000, y=560)))
    sfx((t + 0.3, "ding", 0.7), (t + 0.35, "laugh_crowd", 0.25))

    # ===================================================================== 8. Alfredo stops being mayor (L7)
    t = B0[7]
    clear(t)
    P["chair"].at(t, 0, x=420, y=G, s=0.8)
    put("alfredo", t, 520, expr="smile", z=200)
    A["alfredo"].walk(t + 0.2, B1[7], 1000)
    sh(t, B1[7], "prefeitura", two(600, z=0.95), two(640, z=1.0), cast=["alfredo"])
    ui(tag(t + 0.2, B1[7], "EX-PREFEITO"))
    sfx((t + 0.2, "whoosh", 0.3))

    # ===================================================================== 9. new election: Beto wins with every vote (L8, L9)
    t = B0[8]
    VOT = (("e1", 150), ("e3", 330), ("e5", 900))
    clear(t)
    P["urna"].at(t, 0, x=620, y=G, s=0.85, ph=0.0)
    P["urna"].at(t, B1[8] - t, "lin", ph=B1[8] - t)
    put("beto", w(8, "beto") - 0.05, 460, expr="worried")
    A["beto"].at(w(8, "ganhou"), 0.15, "back", expr="joy", jump=0.3, **ARMS_UP)
    A["beto"].at(w(8, "ganhou") + 0.4, 0.2, jump=0.0)
    for n, x in VOT:
        put(n, t, x, expr="joy", flip=1 if x < 540 else -1, **ARMS_UP)
    f.effect(w(8, "ganhou"), "confetti", B1[8] - w(8, "ganhou"), x=540, y=G - 900, s=1.2)
    sh(t, B1[8], "escola", two(540, z=0.95), two(540, z=1.02), cast=["beto"] + [n for n, _ in VOT])
    ui(tag(w(8, "todos"), B1[8], "TODOS OS VOTOS"))
    sfx((w(8, "ganhou"), "ding", 0.6), (w(8, "ganhou") + 0.1, "laugh_crowd", 0.3))
    t = B0[9]
    clear(t)
    P["urna"].at(t, 0, x=460, y=G, s=0.85, ph=0.0)
    put("alfredo", t, 760, expr="smile", flip=-1, **POINT)
    sh(t, B1[9], "escola", two(560, z=1.15), two(560, z=1.22), cast=["alfredo"])
    ui(tag(t + 0.1, B1[9], "ATÉ O DO ALFREDO"))
    sfx((t + 0.3, "ui_pop", 0.5))

    # ===================================================================== 10. law 1: Beto may go home (L10)
    t = B0[10]
    clear(t)
    put("beto", t, 300, expr="joy")
    A["beto"].walk(t + 0.6, B1[10], 560)
    put("mae_beto", t, 800, expr="joy", flip=-1, **ARMS_UP)
    sh(t, B1[10], "house_simple", TOP, push(TOP, 1.05), cast=["beto", "mae_beto"])
    ui((t + 0.05, B1[10], EA.lei_f(t + 0.05, "LEI Nº 1", "O BETO PODE ENTRAR EM CASA.", y=600)))
    sfx((t + 0.05, "ui_drop", 0.5))

    # ===================================================================== 11. law 2: broccoli is back (L11)
    t = B0[11]
    tb = w(11, "brócolis")
    clear(t)
    P["table"].at(t, 0, x=540, y=G, s=1.0)
    for n, x in (("e1", 300), ("e2", 540), ("e3", 780)):
        put(n, t, x, expr="neutral", flip=1 if x < 540 else -1, hold=EA.brocolis_mao, **HOLD)
        A[n].at(tb, 0.15, "back", expr="shock", jump=0.15)
        A[n].at(tb + 0.3, 0.2, jump=0.0)
    sh(t, B1[11], "kitchen", TOP, push(TOP, 1.05), cast=["e1", "e2", "e3"])
    ui((t + 0.05, B1[11], EA.lei_f(t + 0.05, "LEI Nº 2", "O BRÓCOLIS VOLTOU!", y=600)))
    sfx((t + 0.05, "ui_drop", 0.5), (tb, "ui_error", 0.5))

    # ===================================================================== 12. ...and nobody forgave that one (L12)
    t = B0[12]
    MOB = (("e1", 140), ("e2", 340), ("homem", 540), ("senhora", 740))
    clear(t)
    for n, x in MOB:
        put(n, t, x, expr="angry", hold=EA.brocolis_mao, **HOLD)
        A[n].at(t + 0.3, 0.15, "back", lean=8)
    put("beto", t, 950, expr="worried", flip=-1, **SHRUG)
    f.effect(t + 0.2, "sweat", END - t, x=950, y=G - 480, s=1.0)
    sh(t, END, "avenida", two(560, z=0.95), two(600, z=1.05), cast=[n for n, _ in MOB] + ["beto"])
    bub("bbuu", t + 0.2, BLACK + 0.2, 340, 560)
    sfx((t + 0.2, "laugh_crowd", 0.35))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="FIM!", msg="ME SEGUE PRA MAIS SÉRIES")))
    sfx((BLACK + 0.3, "whoosh", 0.5))
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0,"dark"),(B0[4],"epic"),(B0[8],"light")]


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
