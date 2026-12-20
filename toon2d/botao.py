"""'Dois botões', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice botao && python -m toon2d.beto_voice botao      word timings
python -m toon2d.botao --check                                            check_*.jpg
python -m toon2d.botao                                                    out.mp4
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
from . import animais_art as AN
from . import sonho_art as SN  # noqa: F401
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "botao")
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
        rex=f.prop("rex", AN.rex, x=-3000, y=G, s=1.0, flip=1, wag=0.0, pose="stand", face="happy", z=50),
        parrot=f.prop("parrot", AN.papagaio, x=-3000, y=G - 450, s=1.0, flip=1, ph=0.0, z=0),
        paws=f.prop("paws", AN.pegadas, x=-3000, y=G + 90, s=1.0, n=0.0, x2=900.0, z=-60),
        gate=f.prop("gate", AN.portao, x=-3000, y=G, s=1.0, locks=0.0, open=0.0, z=-250),
        wall=f.prop("wall", AN.muro, x=-3000, y=G, s=1.0, w=1400.0, h=420.0, z=-250),
        bowl=f.prop("bowl", AN.pote, x=-3000, y=G, s=1.0, z=40),
        cake=f.prop("cake", AN.bolo_osso, x=-3000, y=G, s=1.0, z=150),
        bife=f.prop("bife", AN.bife, x=-3000, y=G - 300, s=1.0, z=300),
        sofa=f.prop("sofa", maejoao.sofa, x=-3000, y=G, s=1.0, z=-200),
        vaso=f.prop("vaso", AN.vaso, x=-3000, y=G, s=1.0, broken=0.0, z=60),
        peixe=f.prop("peixe", AN.peixe, x=-3000, y=G - 400, s=1.0, ph=0.0, flip=1, z=80),
        colher=f.prop("colher", AN.colher, x=-3000, y=G - 300, s=1.0, z=300),
        btnR=f.prop("btnR", AN.botao, x=-3000, y=G, s=1.0, col=0xE03131, txt="1 MI", press=0.0, glow=0.0, z=100),
        btnB=f.prop("btnB", AN.botao, x=-3000, y=G, s=1.0, col=0x1C7ED6, txt="10 MI", press=0.0, glow=0.0, z=100),
        notas=f.prop("notas", AN.notas, x=-3000, y=G + 40, s=1.0, n=0.0, ph=0.0, z=350),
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
    TOP = (540, G - 495, 1.0)

    # ===================================================================== 1. hook: two buttons on your 10th birthday (L0)
    t = 0.0
    tb = w(0, "botões")
    clear(t)
    put("e1", t, 540, expr="joy", **ARMS_UP)
    A["e1"].at(0.3, 0.15, "back", jump=0.3)
    A["e1"].at(0.6, 0.2, jump=0.0)
    f.effect(0.1, "confetti", B1[0], x=540, y=G - 1000, s=1.3)
    for p, x in ((P["btnR"], 230), (P["btnB"], 850)):
        p.at(t, 0, x=x, y=G, s=0.2, press=0.0, glow=0.0)
        p.at(tb, 0.35, "back", s=0.85, glow=1.0)
    sh(t, B1[0], "party", two(540, z=0.95), two(540, z=1.03), cast=["e1"])
    ui(tag(w(0, "dez"), B1[0], "10 ANOS"))
    RULES.append(rule(0.05, B1[0], "AOS 10 ANOS VOCÊ GANHA 2 BOTÕES"))
    sfx((0.1, "ding", 0.5), (tb, "ui_pop", 0.6), (tb + 0.1, "ui_pop", 0.6))

    # ===================================================================== 2. red: one million for you (L1)
    t = B0[1]
    tm = w(1, "milhão")
    clear(t)
    P["btnR"].at(t, 0, x=540, y=G, s=1.3, press=0.0, glow=1.0, txt="1 MI")
    P["btnR"].at(tm, 0.15, press=1.0)
    P["notas"].at(t, 0, x=540, y=G + 60, s=1.0, n=0.0, ph=0.0)
    P["notas"].at(tm, B1[1] - tm, "lin", ph=B1[1] - tm)
    f.effect(tm, "coins", B1[1] - tm, x=540, y=G - 700, s=1.2)
    sh(t, B1[1], "party", two(540, y=G + 170, z=1.3), two(540, y=G + 170, z=1.4), cast=[])
    ui(tag(w(1, "vermelho"), B1[1], "1 MILHÃO PRA VOCÊ"))
    sfx((tm, "ding", 0.6))

    # ===================================================================== 3. blue: ten million... to your worst enemy (L2)
    t = B0[2]
    tp = w(2, "pior")
    clear(t)
    P["btnB"].at(t, 0, x=540, y=G, s=1.3, press=0.0, glow=1.0, txt="10 MI")
    f.effect(tp, "quest", B1[2] - tp, x=780, y=G - 620, s=1.2)
    f.shake(tp, 0.35, 12)
    sh(t, B1[2], "party", two(540, y=G + 170, z=1.3), two(540, y=G + 170, z=1.45), cast=[])
    ui(tag(w(2, "dez"), tp, "10 MILHÕES..."), tag(tp, B1[2], "PRO SEU PIOR INIMIGO"))
    sfx((tp, "boom", 0.5))

    # ===================================================================== 4. Beto turned ten (L3)
    t = B0[3]
    clear(t)
    put("beto", t, 540, expr="joy", **ARMS_UP)
    A["beto"].at(t + 0.2, 0.15, "back", jump=0.3)
    A["beto"].at(t + 0.5, 0.2, jump=0.0)
    f.effect(t + 0.1, "confetti", B1[3] - t, x=540, y=G - 1000, s=1.2)
    sh(t, B1[3], "party", cl(540, "beto", 1.3), cl(540, "beto", 1.45), cast=["beto"])
    lab(0, t + 0.05, "BETO", 540, top=G - 560)
    ui(tag(w(3, "dez"), B1[3], "10 ANOS!"))
    sfx((t + 0.1, "ding", 0.5))

    # ===================================================================== 5. his worst enemy: Alfredo (L4)
    t = B0[4]
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    sh(t, B1[4], "party", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.7), cast=["alfredo"])
    ui(tag(w(4, "pior"), B1[4], "PIOR INIMIGO"))
    lab(1, w(4, "alfredo"), "ALFREDO", 540, n="alfredo")
    sfx((w(4, "alfredo"), "boom", 0.4))

    # ===================================================================== 6. Alfredo already at the door, smiling (L5)
    t = B0[5]
    clear(t)
    P["door"].at(t, 0, x=540, y=G, s=1.0, lock=0.0, open=1.0, knock=0.0)
    put("alfredo", t, 540, expr="smug", z=100, armL=50, elbL=90, armR=50, elbR=90)
    for k in range(4):
        A["alfredo"].at(t + 0.3 + 0.3 * k, 0.15, armL=40 + 20 * (k % 2), armR=60 - 20 * (k % 2))
    sh(t, B1[5], "corredor_casa", two(540, z=1.05), two(540, z=1.15), cast=["alfredo"])
    ui(tag(w(5, "porta"), B1[5], "JÁ NA PORTA"))
    sfx((t + 0.1, "door_open", 0.5))

    # ===================================================================== 7. Beto thought... and thought... (L6)
    t = B0[6]
    m = w(6, 2) - 0.05
    clear(t)
    P["btnR"].at(t, 0, x=200, y=G, s=0.9, press=0.0, glow=1.0, txt="1 MI")
    P["btnB"].at(t, 0, x=880, y=G, s=0.9, press=0.0, glow=1.0, txt="10 MI")
    put("beto", t, 540, expr="worried", lookx=-0.8, **SHRUG)
    A["beto"].at(m, 0.2, lookx=0.8, tilt=8)
    f.effect(t + 0.1, "quest", B1[6] - t, x=650, y=G - 600, s=1.0)
    f.effect(t + 0.3, "sweat", B1[6] - t, x=440, y=G - 520, s=0.9)
    sh(t, m, "party", two(540, z=1.0), two(540, z=1.05), cast=["beto"])
    sh(m, B1[6], "party", cl(540, "beto", 1.5), cl(540, "beto", 1.7), cast=["beto"])
    ui(tag(t + 0.1, B1[6], "VERMELHO OU AZUL?"))
    sfx((t + 0.1, "ui_question", 0.5))

    # ===================================================================== 8. ...and pressed BLUE (L7)
    t = B0[7]
    ta = w(7, "azul")
    clear(t)
    P["btnB"].at(t, 0, x=600, y=G, s=1.1, press=0.0, glow=1.0, txt="10 MI")
    P["btnB"].at(ta, 0.12, press=1.0)
    put("beto", t, 330, expr="effort", armR=110, elbR=40)
    A["beto"].at(ta, 0.12, armR=70, elbR=10, lean=10)
    f.effect(ta, "flash", 0.4, x=600, y=G - 400, s=1.5)
    f.shake(ta, 0.4, 16)
    sh(t, B1[7], "party", two(470, y=G + 120, z=1.2), two(470, y=G + 120, z=1.35), cast=["beto"])
    ui(pow_(ta, B1[7], "AZUL!"))
    sfx((ta, "boom", 0.7))

    # ===================================================================== 9. all the money fell on Beto (L8)
    t = B0[8]
    clear(t)
    P["notas"].at(t, 0, x=420, y=G + 60, s=1.0, n=0.0, ph=0.0)
    P["notas"].at(t, B1[8] - t, "lin", n=1.0, ph=B1[8] - t)
    put("beto", t, 420, expr="shock", **ARMS_UP)
    A["beto"].at(w(8, "beto"), 0.2, expr="joy")
    put("alfredo", t, 880, expr="smug", flip=-1)
    A["alfredo"].at(w(8, "caiu"), 0.15, expr="shock", **ARMS_UP)
    f.effect(t + 0.1, "coins", B1[8] - t, x=420, y=G - 800, s=1.3)
    sh(t, B1[8], "party", two(600, z=1.0), two(600, z=1.08), cast=["beto", "alfredo"])
    ui(tag(w(8, "todinho"), B1[8], "TUDO PRO BETO?!"))
    sfx((t + 0.1, "ding", 0.6), (w(8, "caiu"), "laugh_crowd", 0.3))

    # ===================================================================== 10. because Beto's worst enemy... was himself (L9)
    t = B0[9]
    tm = w(9, "era") - 0.1
    clear(t)
    P["mirror"].at(t, 0, x=720, y=G, s=1.0, who="beto", ph=0.0, expr=0.0)
    put("beto", t, 300, expr="worried", flip=1)
    A["beto"].at(tm + 0.3, 0.2, expr="shock")
    sh(t, B1[9], "quarto_noite", two(520, z=1.05), two(560, z=1.25), cast=["beto"], e="out")
    ui(tag(tm, B1[9], "ELE MESMO"))
    sfx((tm + 0.3, "boom", 0.4))

    # ===================================================================== 11. "and you? which button would you press?" (L10)
    t = B0[10]
    tc = w(10, "comenta")
    clear(t)
    P["btnR"].at(t, 0, x=270, y=G, s=1.0, press=0.0, glow=0.0, txt="1 MI")
    P["btnB"].at(t, 0, x=810, y=G, s=1.0, press=0.0, glow=0.0, txt="10 MI")
    for k in range(8):
        tk = t + 0.35 * k
        P["btnR"].at(tk, 0, glow=1.0 if k % 2 == 0 else 0.0)
        P["btnB"].at(tk, 0, glow=0.0 if k % 2 == 0 else 1.0)
    sh(t, END, "party", TOP, push(TOP, 1.06), cast=[])
    ui(tag(w(10, "qual"), tc, "QUAL VOCÊ APERTARIA?"), tag(tc, BLACK, "COMENTA: VERMELHO OU AZUL?"))
    sfx((w(10, "qual"), "ui_question", 0.5), (tc, "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="VERMELHO OU AZUL?")))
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


SECTIONS = [(0,"light"),(B0[2],"dark"),(B0[7],"epic"),(B0[9],"dark")]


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
