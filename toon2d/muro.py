"""'O muro dos cornos', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice muro && python -m toon2d.beto_voice muro      word timings
python -m toon2d.muro --check                                            check_*.jpg
python -m toon2d.muro                                                    out.mp4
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
from . import poder_art as PO
from . import bonzinho_art as BZ2  # noqa: F401
from . import raissa_art as RA
from . import muro_art as MU
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "muro")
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
TAGCOL = dict(BETO=RED, ALFREDO=NAVY, BRUNA=0x9B5DE5)


def build():
    import copy
    RA.looks(LOOKS)
    MU.looks(LOOKS)
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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
        dourada=f.prop("dourada", AN.porta_cor, x=-3000, y=G, s=1.0, col=0xFAB005, open=0.0, txt="DOURADA", glow=0.0, z=-200),
        cinza=f.prop("cinza", AN.porta_cor, x=-3000, y=G, s=1.0, col=0x868E96, open=0.0, txt="CINZA", glow=0.0, z=-200),
        bone=f.prop("bone", AN.bone, x=-3000, y=G, s=1.0, rot=0.0, z=500),
        pool=f.prop("pool", AN.piscina, x=-3000, y=G, s=1.0, ph=0.0, z=-100),
        bolo=f.prop("bolo", PO.bolo13, x=-3000, y=G, s=1.0, lit=1.0, ph=0.0, z=150),
        T0=f.prop("T0", AN.testa, x=-3000, y=G, s=1.0, txt="", a=1.0, z=960),
        T1=f.prop("T1", AN.testa, x=-3000, y=G, s=1.0, txt="", a=1.0, z=960),
        heart=f.prop("heart", AN.coracao, x=-3000, y=G - 900, s=1.0, split=0.0, z=900),
        chin=f.prop("chin", QA.chinelo, x=-3000, y=G, s=1.0, rot=0.0, z=50),
        chin2=f.prop("chin2", QA.chinelo, x=-3000, y=G, s=1.0, rot=0.0, z=50),
        muro=f.prop("muro", MU.muro, x=-3000, y=G, s=1.0, open=0.0, z=-120),
        moto=f.prop("moto", RA.moto, x=-3000, y=G, s=1.0, flip=1, col=0xE03131, ph=0.0, z=300),
        cofre=f.prop("cofre", RA.cofrinho, x=-3000, y=G, s=1.0, broken=0.0, z=250),
        lixo=f.prop("lixo", CA.lixeira, x=-3000, y=G, s=1.0, tip=0.0, z=150),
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

    bal("bdia", "BOM DIA, GALERA DO CHIFRE!")
    bal("bvindo", "BEM-VINDO, BETO!")
    RULES = []
    WAVE = dict(armR=150, elbR=30)
    LEFT = (("c1", 70), ("c2", 190), ("c3", 310))

    def wall(t, op=0.0):
        P["muro"].at(t, 0, x=540, y=G, s=1.0, open=op)

    def wave_all(names, t0, t1):
        for n in names:
            for j in range(int((t1 - t0) / 0.3)):
                A[n].at(t0 + 0.3 * j, 0.15, elbR=30 if j % 2 else 70)

    # ===================================================================== 0. hook: a giant wall splits horned from not (L0)
    t = 0.0
    tc = w(0, "cornos") - 0.1
    tn = w(0, 11) - 0.1
    clear(t)
    wall(t)
    for n, x in LEFT:
        put(n, t, x, expr="sad")
    put("beto", t, 820, expr="smug", flip=-1)
    put("e5", t, 990, expr="happy", flip=-1)
    for n, x in LEFT:
        A[n].at(tc, 0.2, "back", jump=0.2, expr="angry")
        A[n].at(tc + 0.25, 0.2, jump=0.0)
    A["beto"].at(tn, 0.2, "back", jump=0.2, expr="proud", **ARMS_UP)
    A["beto"].at(tn + 0.25, 0.2, jump=0.0)
    f.effect(tc, "zap", 0.6, x=230, y=G - 620, s=1.0)
    f.effect(tn, "shine", B1[0] - tn, x=870, y=G - 500, s=1.0)
    f.shake(0.1, 0.4, 16)
    sh(t, B1[0], "bairro", (540, G - 560, 0.82), (540, G - 560, 0.9), cast=["c1", "c2", "c3", "beto", "e5"])
    RULES.append(rule(0.05, B1[0], "O MURO DOS CORNOS"))
    sfx((0.1, "boom", 0.7), (tc, "zap", 0.5), (tn, "ding", 0.6))

    # ===================================================================== 1. over there everyone has horns; over here almost no one (L1)
    t = B0[1]
    m = w(1, 8) - 0.1
    clear(t)
    wall(t)
    for n, x in (("c1", 150), ("c2", 330), ("c4", 250)):
        put(n, t, x, expr="happy", **WAVE)
    A["c4"].at(t, 0, z=-30, y=G - 40, s=0.9)
    wave_all(["c1", "c2", "c4"], t, m)
    sh(t, m, "bairro", two(280, z=1.25), two(280, z=1.32), cast=["c1", "c2", "c4"])
    ui(tag(t + 0.1, m, "LADO DE LÁ: CHIFRE"))
    sfx((t + 0.1, "ui_pop", 0.5))
    put("beto", m, 860, expr="smug", flip=-1, **FISTS)
    sh(m, B1[1], "bairro", two(800, z=1.25), two(800, z=1.32), cast=["beto"])
    ui(tag(m + 0.1, B1[1], "LADO DE CÁ: QUASE NINGUÉM"))
    sfx((m + 0.1, "ui_pop", 0.5))

    # ===================================================================== 2. me, Beto, always on this side: "good morning, horn crew!" (L2)
    t = B0[2]
    m = w(2, 9) - 0.1
    clear(t)
    wall(t)
    put("beto", t, 820, expr="proud", **FISTS)
    f.effect(t + 0.1, "shine", m - t, x=820, y=G - 500, s=1.1)
    sh(t, m, "bairro", cl(820, "beto", 1.4), cl(820, "beto", 1.5), cast=["beto"])
    lab(0, w(2, "beto"), "BETO", 820)
    ui(tag(w(2, "sempre"), m, "SEMPRE DO LADO DE CÁ"))
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 820, expr="joy", flip=-1, **POINT)
    for n, x in LEFT:
        put(n, m, x, expr="angry", **FISTS)
    sh(m, B1[2], "bairro", (540, G - 560, 0.85), (540, G - 560, 0.9), cast=["c1", "c2", "c3", "beto"])
    bub("bdia", w(2, 13), B1[2], 540, 600, side=1, s=0.78)
    sfx((w(2, 13), "ui_pop", 0.5), (w(2, 13) + 0.3, "laugh_crowd", 0.3))

    # ===================================================================== 3. one day I woke up with my head itching (L3)
    t = B0[3]
    clear(t)
    put("beto", t, 540, expr="worried", armR=150, elbR=110)
    for j in range(8):
        A["beto"].at(t + 0.3 * j, 0.15, elbR=110 if j % 2 else 140)
    f.effect(t + 0.1, "sweat", B1[3] - t, x=600, y=G - 650, s=0.9)
    sh(t, B1[3], "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(w(3, "cabeça"), B1[3], "CABEÇA COÇANDO"))
    sfx((w(3, "cabeça"), "ui_pop", 0.4))

    # ===================================================================== 4. in the mirror... two little horns growing! (L4)
    t = B0[4]
    th = w(4, "chifrinhos") - 0.1
    clear(t)
    put("beto", t, 540, expr="shock")
    sh(t, th, "sala_casa", cl(540, "beto", 1.8), cl(540, "beto", 1.9), cast=["beto"])
    ui(tag(t + 0.1, th, "NO ESPELHO..."))
    put("beto_chif", th, 540, expr="shock", **ARMS_UP)
    f.effect(th, "zap", 0.6, x=540, y=G - 760, s=1.0)
    f.effect(th, "sparkle", B1[4] - th, x=540, y=G - 760, s=1.0)
    f.shake(th, 0.4, 16)
    sh(th, B1[4], "sala_casa", cl(540, "beto", 1.8), cl(540, "beto", 1.95), cast=["beto_chif"])
    ui(pow_(th, B1[4], "CHIFRINHOS!"))
    sfx((th, "boom", 0.7))

    # ===================================================================== 5. the gate opened by itself and pulled me over (L5)
    t = B0[5]
    tp = w(5, "puxou") - 0.1
    clear(t)
    wall(t)
    P["muro"].at(w(5, "abriu"), 0.4, "out", open=1.0)
    put("beto_chif", t, 820, expr="shock", flip=-1)
    A["beto_chif"].at(tp, B1[5] - tp - 0.2, "ease", x=260, lean=-25, expr="cry")
    f.effect(tp, "speed", B1[5] - tp, x=540, y=G - 300, s=1.0)
    sh(t, B1[5], "bairro", (540, G - 560, 0.85), (540, G - 560, 0.92), cast=["beto_chif"])
    ui(tag(w(5, "portão"), B1[5], "O PORTÃO ABRIU"))
    sfx((w(5, "abriu"), "door_open", 0.6), (tp, "whoosh", 0.7))

    # ===================================================================== 6. everyone welcomed me with a party (L6)
    t = B0[6]
    clear(t)
    wall(t, 1.0)
    put("beto_chif", t, 260, expr="worried")
    for n, x in (("c1", 80), ("c2", 420), ("c3", 600)):
        put(n, t, x, expr="joy", flip=-1 if x > 260 else 1, **ARMS_UP)
    A["c3"].at(t, 0, x=-3000)
    put("c4", t, 440, expr="joy", flip=-1, z=-30, **ARMS_UP)
    for n in ("c1", "c2", "c4"):
        for j in range(7):
            A[n].at(t + 0.3 * j, 0.15, jump=0.15 if j % 2 else 0.0)
    f.effect(t, "confetti", B1[6] - t, x=260, y=G - 1000, s=1.2)
    sh(t, B1[6], "bairro", two(260, z=1.15), two(260, z=1.22), cast=["beto_chif", "c1", "c2", "c4"])
    bub("bvindo", w(6, 6), B1[6], 540, 520)
    ui(tag(t + 0.1, w(6, 6), "FESTA!"))
    sfx((t + 0.1, "laugh_crowd", 0.4), (w(6, 6), "ui_pop", 0.5))

    # ===================================================================== 7. I looked back: over here, no horns, laughing... Alfredo (L7)
    t = B0[7]
    m = w(7, 5) - 0.1
    ta = w(7, "alfredo") - 0.1
    clear(t)
    wall(t, 1.0)
    put("beto_chif", t, 260, expr="worried", flip=-1)
    A["beto_chif"].at(t + 0.4, 0.2, flip=1, expr="shock")
    sh(t, m, "bairro", cl(260, "beto", 1.4), cl(260, "beto", 1.5), cast=["beto_chif"])
    ui(tag(t + 0.1, m, "OLHEI PRA TRÁS..."))
    clear(m)
    wall(m, 1.0)
    put("alfredo", m, 830, expr="joy", flip=-1, **POINT)
    for j in range(10):
        A["alfredo"].at(m + 0.25 * j, 0.12, jump=0.1 if j % 2 else 0.0, lean=-8 if j % 2 else 0)
    sh(m, ta, "bairro", cl(830, "alfredo", 1.3), cl(830, "alfredo", 1.4), cast=["alfredo"])
    ui(tag(w(7, "rindo"), ta, "RINDO DE MIM"))
    sfx((w(7, "rindo"), "laugh_crowd", 0.4))
    put("beto_chif", ta, 260, expr="angry")
    sh(ta, B1[7], "bairro", (540, G - 560, 0.85), (540, G - 560, 0.92), cast=["beto_chif", "alfredo"])
    lab(1, ta, "ALFREDO", 830, n="alfredo")
    ui(pow_(ta + 0.05, B1[7], "O ALFREDO?!"))
    f.shake(ta, 0.4, 14)
    sfx((ta, "boom", 0.7))

    # ===================================================================== 8. who did he get? comment! (L8)
    t = B0[8]
    clear(t)
    wall(t, 0.0)
    put("beto_chif", t, 260, expr="angry", **FISTS)
    put("alfredo", t, 830, expr="smug", flip=-1, **FISTS)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1250, s=1.2)
    sh(t, END, "bairro", (540, G - 560, 0.85), push((540, G - 560, 0.85), 1.06), cast=["beto_chif", "alfredo"])
    ui(tag(t + 0.1, BLACK, "QUEM SERÁ QUE ELE PEGOU?"))
    sfx((w(8, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUEM ELE PEGOU?")))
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


SECTIONS = [(0,"light")]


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
