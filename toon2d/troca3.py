"""'Troca de corpo: meia-noite', part 3 of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice troca3 && python -m toon2d.beto_voice troca3      word timings
python -m toon2d.troca3 --check                                            check_*.jpg
python -m toon2d.troca3                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "troca3")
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

    bal("bvazia", "SUA VIDA VAI FICAR VAZIA!")
    bal("bja", "ELA JÁ É VAZIA.")
    bal("bmae", "MÃE!")
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)

    # ===================================================================== 1. ten minutes to midnight (L0)
    t = 0.0
    clear(t)
    P["clock"].at(t, 0, x=540, y=G - 860, s=0.2, txt="23:50", col=0xFF3B3B)
    P["clock"].at(0.15, 0.3, "back", s=1.0)
    put("alfredo", t, 150, expr="worried")
    A["alfredo"].walk(0.1, B1[0], 700, kind="run")
    lab(1, t, "BETO", 150, "alfredo")
    labto(1, 0.1, B1[0], 700, "out")
    f.shake(0.2, 0.3, 12)
    sh(t, B1[0], "bairro_noite", two(540, z=0.95), two(560, z=1.02), cast=["alfredo"])
    ui(tag(0.05, B1[0], "PARTE 3"))
    sfx((0.15, "wood_knock", 0.6), (0.2, "whoosh", 0.5))

    # ===================================================================== 2. Beto knocks: 'your life will be empty' (L1)
    t = B0[1]
    m = w(1, "se") - 0.1
    clear(t)
    P["door"].at(t, 0, x=700, y=G, s=1.0, lock=1.0, knock=0.0)
    put("alfredo", t, 330, expr="worried", **POINT)
    lab(1, t, "BETO", 330, "alfredo")
    for k in range(3):
        tk = w(1, "bateu") + 0.25 * k
        P["door"].at(tk, 0.12, "lin", knock=k + 1.0)
        A["alfredo"].at(tk, 0.06, lean=8)
        A["alfredo"].at(tk + 0.08, 0.06, lean=0)
        sfx((tk, "wood_knock", 0.6))
    sh(t, m, "corredor_casa", two(540, z=1.05), two(540, z=1.12), cast=["alfredo"])
    clear(m)
    put("alfredo", m, 540, expr="cry", **PLEAD)
    lab(1, m, "BETO", 540, "alfredo")
    sh(m, B1[1], "corredor_casa", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"])
    bub("bvazia", m + 0.05, B1[1], 560, 470)

    # ===================================================================== 3. 'it already is' (L2)
    t = B0[2]
    clear(t)
    P["door"].at(t, 0, x=540, y=G, s=1.0, lock=1.0)
    put("beto", t, 540, expr="sad", z=400)
    lab(0, t, "ALFREDO", 540)
    sh(t, B1[2], "quarto_noite", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    bub("bja", t + 0.1, B1[2], 560, 470)
    sfx((t + 0.1, "deflate", 0.3))

    # ===================================================================== 4. Beto calls Alfredo's dad (L3)
    t = B0[3]
    m1 = w(3, "ligou") - 0.1
    m2 = w(3, "contou") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="worried", tilt=8, **SHRUG)
    A["alfredo"].at(w(3, "esperava"), 0.2, "back", expr="joy", tilt=0, jump=0.2)
    A["alfredo"].at(w(3, "esperava") + 0.3, 0.2, jump=0.0)
    lab(1, t, "BETO", 540, "alfredo")
    f.effect(w(3, "esperava"), "shine", 0.9, x=540, y=G - 600, s=1.2)
    sh(t, m1, "corredor_casa", cl(540, "alfredo", 1.45), cl(540, "alfredo", 1.6), cast=["alfredo"])
    ui(tag(t + 0.2, m1, "UMA IDEIA!"))
    sfx((w(3, "esperava"), "ding", 0.5))
    clear(m1)
    put("alfredo", m1, 540, expr="worried", hold=BZ.celular, **HOLD)
    A["alfredo"].talk(m1 + 0.1, m2)
    lab(1, m1, "BETO", 540, "alfredo")
    sh(m1, m2, "corredor_casa", cl(540, "alfredo", 1.55), cl(540, "alfredo", 1.7), cast=["alfredo"])
    ui(tag(m1 + 0.1, m2, "LIGOU PRO PAI DO ALFREDO"))
    sfx((m1 + 0.05, "ui_toggle", 0.4))
    clear(m2)
    P["table"].at(m2, 0, x=540, y=G, s=1.0)
    put("homem", m2, 300, expr="neutral")
    put("empresario", m2, 760, expr="neutral", flip=-1, hold=BZ.celular, **HOLD)
    A["empresario"].at(m2 + 0.4, 0.15, "back", expr="shock", jump=0.15)
    A["empresario"].at(m2 + 0.7, 0.2, jump=0.0)
    sh(m2, B1[3], "room", two(540, z=1.0), two(540, z=1.06), cast=["homem", "empresario"])
    ui(tag(m2 + 0.1, B1[3], "CONTOU TUDO"))
    sfx((m2 + 0.4, "ui_question", 0.5))

    # ===================================================================== 5. the dad drops the meeting and runs (L4)
    t = B0[4]
    m = w(4, "e") - 0.1
    clear(t)
    P["table"].at(t, 0, x=540, y=G, s=1.0)
    put("homem", t, 300, expr="shock")
    put("empresario", t, 760, expr="effort", **ARMS_UP)
    A["empresario"].walk(t + 0.3, m, 1300, kind="run")
    f.effect(t + 0.3, "speed", 0.8, x=900, y=G - 300, s=1.0)
    sh(t, m, "room", two(540, z=1.0), two(540, z=1.06), cast=["homem", "empresario"])
    ui(tag(t + 0.1, m, "LARGOU A REUNIÃO"))
    sfx((t + 0.3, "whoosh", 0.5))
    clear(m)
    put("empresario", m, 50, expr="effort")
    A["empresario"].walk(m, B1[4], 1000, kind="run")
    f.effect(m + 0.3, "speed", B1[4] - m - 0.3, x=540, y=G - 300, s=1.0)
    sh(m, B1[4], "cidade_noite", two(540, z=0.9), two(540, z=0.95), cast=["empresario"])
    ui(tag(m + 0.1, B1[4], "CORRENDO!"))
    sfx((m + 0.1, "whoosh", 0.4), (m + 1.2, "whoosh", 0.4))

    # ===================================================================== 6. one minute left: door, hug (L5)
    t = B0[5]
    m1 = w(5, "ele") - 0.1
    m2 = w(5, "abraçou") - 0.1
    clear(t)
    P["clock"].at(t, 0, x=540, y=G - 560, s=1.6, txt="23:59", col=0xFF3B3B)
    f.shake(t + 0.1, 0.3, 10)
    sh(t, m1, "quarto_noite", (540, G - 560, 1.0), (540, G - 560, 1.1), cast=[])
    sfx((t + 0.1, "wood_knock", 0.6), (t + 0.6, "wood_knock", 0.6))
    clear(m1)
    P["door"].at(m1, 0, x=420, y=G, s=1.0, lock=1.0, open=0.0)
    P["door"].at(w(5, "abriu"), 0.3, "out", lock=0.0, open=1.0)
    put("empresario", w(5, "abriu") + 0.15, 420, expr="moved", z=300)
    put("beto", m1, 820, expr="sad", flip=-1)
    A["beto"].at(w(5, "abriu") + 0.1, 0.15, expr="shock")
    lab(0, m1, "ALFREDO", 820)
    sh(m1, m2, "quarto_noite", two(600, z=1.0), two(600, z=1.06), cast=["beto", "empresario"])
    sfx((w(5, "abriu"), "metal_heavy", 0.4))
    clear(m2)
    put("empresario", m2, 400, expr="moved", **HUG_L)
    put("beto", m2, 680, expr="cry", **HUG_R)
    lab(0, m2, "ALFREDO", 680)
    f.effect(m2 + 0.2, "hearts", B1[5] - m2, x=540, y=G - 650, s=1.0)
    sh(m2, B1[5], "quarto_noite", two(540, z=1.2), two(540, z=1.3), cast=["beto", "empresario"])
    ui(tag(w(5, "mesmo"), B1[5], "MESMO COM A CARA DO BETO"))
    sfx((m2 + 0.1, "ding", 0.4))

    # ===================================================================== 7. both boys fall asleep (L6)
    t = B0[6]
    clear(t)
    P["clock"].at(t, 0, x=540, y=G - 860, s=0.8, txt="23:59", col=0xFF3B3B)
    put("beto", t, 620, **dict(LIE, expr="neutral"))
    put("alfredo", t, 1060, **dict(LIE, expr="neutral", y=G + 170))
    lab(0, t, "ALFREDO", 380, top=G - 230)
    lab(1, t, "BETO", 820, top=G - 60)
    zzz(t, B1[6], 160, G - 260)
    sh(t, B1[6], "quarto_noite", two(540, z=0.95), two(540, z=1.02), cast=["beto", "alfredo"])
    sfx((t + 0.2, "deflate", 0.2))

    # ===================================================================== 8. next morning: each in his own body (L7)
    t = B0[7]
    ta = w(7, "acordou")
    clear(t)
    put("beto", t, 620, **dict(LIE, expr="neutral"))
    put("alfredo", t, 1060, **dict(LIE, expr="neutral", y=G + 170))
    lab(0, t, "ALFREDO", 380, top=G - 230)
    lab(1, t, "BETO", 820, top=G - 60)
    swap(ta, (380, 760))
    for k in range(2):
        ROT[k].at(ta, 0, x=-3000)
    put("beto", ta + 0.1, 380, expr="joy", **ARMS_UP)
    put("alfredo", ta + 0.1, 740, expr="joy", flip=-1, **ARMS_UP)
    for n in ("beto", "alfredo"):
        A[n].at(ta + 0.1, 0, squash=0.6)
        A[n].at(ta + 0.12, 0.3, "back", squash=1.0)
    sh(t, B1[7], "quarto", two(540, z=0.95), two(540, z=1.05), cast=["beto", "alfredo"])
    ui(pow_(ta + 0.15, B1[7], "DESTROCOU!"))
    sfx((ta + 0.15, "rise", 0.4))

    # ===================================================================== 9. a dad who has dinner at home (L8)
    t = B0[8]
    clear(t)
    P["table"].at(t, 0, x=540, y=G, s=1.0)
    put("empresario", t, 350, expr="joy")
    put("alfredo", t, 730, expr="joy", flip=-1)
    A["empresario"].talk(t + 0.2, t + 1.4)
    f.effect(w(8, "pai"), "hearts", B1[8] - w(8, "pai"), x=540, y=G - 650, s=1.0)
    sh(t, B1[8], "kitchen_night", two(540, z=1.05), two(540, z=1.12), cast=["empresario", "alfredo"])
    ui(tag(w(8, "um"), B1[8], "UM PAI QUE JANTA EM CASA"))
    sfx((w(8, "pai"), "ding", 0.4))

    # ===================================================================== 10. he still calls Beto's mom 'mom' (L9)
    t = B0[9]
    tm = w(9, -1)
    clear(t)
    put("alfredo", t, 330, expr="love", **HUG_L)
    put("mae_beto", t, 610, expr="joy", **HUG_R)
    put("beto", t, 900, expr="neutral", flip=-1)
    A["beto"].at(tm + 0.1, 0.2, expr="dizzy", **SHRUG)
    sh(t, END, "sala_casa", two(600, z=1.0), two(600, z=1.12), cast=["alfredo", "mae_beto", "beto"])
    bub("bmae", tm, BLACK + 0.2, 300, 560, side=-1)
    sfx((tm + 0.1, "laugh_crowd", 0.35))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="FIM!", msg="ME SEGUE PRA MAIS SÉRIES")))
    sfx((BLACK + 0.3, "whoosh", 0.5))
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0,"dark"),(B0[5],"epic"),(B0[7],"light")]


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
