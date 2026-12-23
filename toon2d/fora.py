"""'Fora encolhe', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice fora && python -m toon2d.beto_voice fora      word timings
python -m toon2d.fora --check                                            check_*.jpg
python -m toon2d.fora                                                    out.mp4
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
from . import dois_art as DA
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "fora")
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
    DA.looks(LOOKS)
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "leticia_v1", "leticia_v2", "leticia_v3", "leticia_glow", "alfredo_v", "alfredo_r", "alfredo_a", "beto_careca", "alfredo_careca", "alfredo_bone", "alfredo_fio", "leticia_torta", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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
        hp0=f.prop("hp0", MU.barra, x=-3000, y=G, s=1.0, v=100.0, a=1.0, z=970),
        hp1=f.prop("hp1", MU.barra, x=-3000, y=G, s=1.0, v=100.0, a=1.0, z=970),
        hp2=f.prop("hp2", MU.barra, x=-3000, y=G, s=1.0, v=100.0, a=1.0, z=970),
        ch0=f.prop("ch0", MU.chama, x=-3000, y=G, s=1.0, ph=0.0, z=960),
        ch1=f.prop("ch1", MU.chama, x=-3000, y=G, s=1.0, ph=0.0, z=960),
        pt0=f.prop("pt0", DA.preco, x=-3000, y=G, s=1.0, txt="", a=1.0, glow=0.0, z=965),
        pt1=f.prop("pt1", DA.preco, x=-3000, y=G, s=1.0, txt="", a=1.0, glow=0.0, z=965),
        pt2=f.prop("pt2", DA.preco, x=-3000, y=G, s=1.0, txt="", a=1.0, glow=0.0, z=965),
        ct0=f.prop("ct0", DA.contador, x=-3000, y=G, s=1.0, v=0.0, a=1.0, glow=0.0, z=965),
        ct1=f.prop("ct1", DA.contador, x=-3000, y=G, s=1.0, v=0.0, a=1.0, glow=0.0, z=965),
        ct2=f.prop("ct2", DA.contador, x=-3000, y=G, s=1.0, v=0.0, a=1.0, glow=0.0, z=965),
        truck=f.prop("truck", DA.caminhao, x=-3000, y=G, s=1.0, flip=1, ph=0.0, z=250),
        melon=f.prop("melon", DA.melancias, x=-3000, y=G, s=1.0, n=9.0, z=200),
        copao=f.prop("copao", DA.copao, x=-3000, y=G, s=1.0, z=200),
        carro=f.prop("carro", AL.carro, x=-3000, y=G, s=1.0, color=0xE03131, tilt=0.0, z=-60),
        banco=f.prop("banco", DA.banquinho, x=-3000, y=G, s=1.0, z=-80),
        escada=f.prop("escada", QA.escada, x=-3000, y=G, s=1.0, z=-100),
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

    bal("bnem", "NEM PENSAR.")
    bal("bfilho", "FILHO, PARA... SENÃO VOCÊ SOME!")
    bal("bsorv", "QUER TOMAR UM SORVETE COMIGO?")
    bal("bquero", "QUERO!")
    bal("birma", "COM A MINHA IRMÃ?! NÃO!")
    RULES = []
    ICE = dict(hold=EA.sorvete, **HOLD)
    PHONE = dict(hold=BZ.celular, **HOLD)

    def shrink(n, t, s0, s1, x):
        A[n].at(t, 0.5, "out", s=s1)
        f.effect(t, "burst", 0.5, x=x, y=G - 500 * s0, s=0.7)

    # ===================================================================== 0. hook: every rejection shrinks you a palm (L0)
    t = B0[0]
    tf = w(0, "encolhe") - 0.1
    clear(t)
    put("e2", t, 360, expr="happy", flip=1)
    put("e1", t, 720, expr="angry", flip=-1, **FISTS)
    A["e2"].at(tf, 0.5, "out", s=0.55, expr="cry")
    f.effect(tf, "burst", 0.5, x=360, y=G - 450, s=0.9)
    f.shake(tf, 0.4, 14)
    sh(t, B1[0], "praca", two(540, z=1.1), two(540, z=1.18), cast=["e1", "e2"])
    RULES.append(rule(0.05, B1[0], "FORA = ENCOLHE"))
    ui(tag(w(0, "palmo"), B1[0], "UM PALMO!"))
    sfx((0.1, "ui_pop", 0.5), (tf, "boom", 0.7))

    # ===================================================================== 1. people as tall as a post, people as small as a slipper (L1)
    t = B0[1]
    m = w(1, 7) - 0.1
    clear(t)
    put("e3", t, 540, s=1.6, expr="proud")
    sh(t, m, "street", (540, G - 600, 0.74), (540, G - 600, 0.78), cast=["e3"])
    ui(tag(w(1, "poste"), m, "TAMANHO DE POSTE"))
    put("e5", m, 540, s=0.3, expr="sad")
    P["chin"].at(m, 0, x=700, y=G, s=1.0, rot=0.0)
    sh(m, B1[1], "street", (600, G - 150, 2.4), (600, G - 150, 2.6), cast=["e5"])
    ui(tag(w(1, "chinelo"), B1[1], "TAMANHO DE CHINELO"))
    P["chin"].at(B1[1], 0, x=-3000)
    sfx((t + 0.1, "ui_pop", 0.5), (m + 0.1, "ui_pop", 0.5))

    # ===================================================================== 2. Alfredo is the tallest; never got rejected (L2)
    t = B0[2]
    clear(t)
    put("alfredo", t, 540, s=1.35, expr="smug", **FISTS)
    f.effect(t + 0.1, "shine", B1[2] - t, x=540, y=G - 760, s=1.2)
    sh(t, B1[2], "praca", cl(540, "alfredo", 1.2, s=1.35), cl(540, "alfredo", 1.3, s=1.35), cast=["alfredo"])
    lab(0, w(2, "alfredo"), "ALFREDO", 540, n="alfredo", s=1.35)
    ui(tag(w(2, "nunca"), B1[2], "NUNCA LEVOU FORA"))
    sfx((t + 0.1, "ding", 0.5))

    # ===================================================================== 3. me, Beto: I reach his knee (L3)
    t = B0[3]
    clear(t)
    put("alfredo", t, 640, s=1.35, expr="smug", flip=-1)
    put("beto", t, 380, s=0.45, expr="sad")
    sh(t, B1[3], "praca", two(520, z=0.95), two(520, z=1.0), cast=["alfredo", "beto"])
    lab(1, w(3, "beto"), "BETO", 380, s=0.45)
    ui(tag(w(3, "joelho"), B1[3], "NO JOELHO DELE"))
    sfx((w(3, "joelho"), "laugh_crowd", 0.3))

    # ===================================================================== 4. at school asked Letícia out: "no way" -> shrank (L4)
    t = B0[4]
    m = w(4, 9) - 0.1
    te = w(4, "encolhi") - 0.1
    clear(t)
    put("beto", t, 360, expr="happy", **PLEAD)
    put("leticia", t, 720, expr="neutral", flip=-1)
    sh(t, m, "escola", two(540, z=1.15), two(540, z=1.22), cast=["beto", "leticia"])
    ui(tag(t + 0.1, m, "CHAMEI A LETÍCIA"))
    put("leticia", m, 720, expr="disgust", flip=-1, armR=60, elbR=-120, armL=60, elbL=-120)
    bub("bnem", m + 0.05, B1[4], 700, 560, side=-1)
    shrink("beto", te, 1.0, 0.8, 360)
    A["beto"].at(te, 0.2, expr="cry")
    sh(m, B1[4], "escola", two(540, z=1.15), two(540, z=1.22), cast=["beto", "leticia"])
    sfx((m + 0.05, "ui_pop", 0.5), (te, "ui_error", 0.6))

    # ===================================================================== 5. texted Raissa, left on read -> shrank again (L5)
    t = B0[5]
    te = w(5, "encolhi") - 0.1
    clear(t)
    put("beto", t, 540, s=0.8, expr="worried", **PHONE)
    sh(t, te, "sala_casa", cl(540, "beto", 1.4, s=0.8), cl(540, "beto", 1.5, s=0.8), cast=["beto"])
    ui(BZ.chat(t + 0.1, te, "RAISSA", [("Oi, Raissa! Tudo bem?", t + 0.2, 1), ("Visualizado", w(5, "vácuo"), 0)]))
    put("beto", te, 540, s=0.8, expr="cry", **PHONE)
    shrink("beto", te + 0.05, 0.8, 0.65, 540)
    sh(te, B1[5], "sala_casa", cl(540, "beto", 1.3, s=0.7), cl(540, "beto", 1.4, s=0.7), cast=["beto"])
    ui(pow_(te + 0.1, B1[5], "NO VÁCUO!"))
    sfx((t + 0.2, "ui_pop", 0.5), (te, "ui_error", 0.6))

    # ===================================================================== 6. festa junina: Júlia danced with Alfredo -> shrank more (L6)
    t = B0[6]
    m = w(6, 9) - 0.1
    te = w(6, "encolhi") - 0.1
    clear(t)
    put("beto", t, 330, s=0.65, expr="happy", **PLEAD)
    put("e6", t, 700, expr="happy", flip=-1)
    sh(t, m, "party", two(520, z=1.1), two(520, z=1.16), cast=["beto", "e6"])
    lab(0, w(6, "júlia"), "JÚLIA", 700, n="e6")
    ROT[0].at(m, 0, x=-3000)
    put("alfredo", m, 760, s=1.0, expr="joy", flip=-1, **ARMS_UP)
    put("e6", m, 560, expr="joy", **ARMS_UP)
    for j in range(8):
        for n in ("alfredo", "e6"):
            A[n].at(m + 0.3 * j, 0.15, jump=0.15 if j % 2 else 0.0)
    put("beto", m, 220, s=0.65, expr="cry")
    shrink("beto", te, 0.65, 0.5, 220)
    f.effect(m, "confetti", B1[6] - m, x=650, y=G - 1000, s=1.0)
    sh(m, B1[6], "party", two(500, z=1.05), two(500, z=1.1), cast=["beto", "e6", "alfredo"])
    sfx((m, "ding", 0.5), (te, "ui_error", 0.6))

    # ===================================================================== 7. so small that my dog took ME for walks (L7)
    t = B0[7]
    clear(t)
    P["dog"].at(t, 0, x=-50, y=G, s=1.0, wag=0.0, flip=1)
    P["dog"].at(t + 0.05, B1[7] - t - 0.1, "lin", x=860)
    for j in range(int((B1[7] - t) / 0.3)):
        P["dog"].at(t + 0.3 * j, 0.15, wag=1.0 if j % 2 else 0.0)
    put("beto", t, -280, s=0.3, expr="worried", **PLEAD)
    A["beto"].at(t + 0.05, B1[7] - t - 0.1, "lin", x=630)
    f.effect(t + 0.1, "speed", B1[7] - t, x=540, y=G - 200, s=0.8)
    sh(t, B1[7], "street", (420, G - 200, 1.7), (520, G - 200, 1.75), cast=["beto"])
    ui(tag(w(7, "cachorro"), B1[7], "O CACHORRO ME PASSEIA"))
    P["dog"].at(B1[7], 0, x=-3000)
    sfx((t + 0.1, "laugh_crowd", 0.3))

    # ===================================================================== 8. a ladder to climb the sofa; I got INTO the glass to drink (L8)
    t = B0[8]
    m = w(8, 8) - 0.1
    clear(t)
    P["sofa"].at(t, 0, x=640, y=G, s=1.0)
    P["escada"].at(t, 0, x=380, y=G, s=0.4)
    put("beto", t, 380, y=G - 300, s=0.3, expr="effort", z=400)
    sh(t, m, "sala_casa", (520, G - 260, 1.4), (520, G - 260, 1.48), cast=["beto"])
    ui(tag(w(8, "escada"), m, "ESCADA PRO SOFÁ"))
    P["sofa"].at(m, 0, x=-3000)
    P["escada"].at(m, 0, x=-3000)
    P["copao"].at(m, 0, x=540, y=G, s=1.0)
    put("beto", m, 540, y=G - 10, s=0.3, expr="joy", z=100)
    sh(m, B1[8], "kitchen", (540, G - 220, 1.9), (540, G - 220, 2.0), cast=["beto"])
    ui(tag(w(8, "copo"), B1[8], "DENTRO DO COPO"))
    P["copao"].at(B1[8], 0, x=-3000)
    sfx((t + 0.1, "ui_pop", 0.5), (m + 0.1, "ui_pop", 0.5))

    # ===================================================================== 9. mom: "stop asking girls out, or you'll vanish" (L9)
    t = B0[9]
    clear(t)
    put("mae_beto", t, 660, expr="worried", flip=-1, **POINT)
    put("beto", t, 360, s=0.3, expr="sad")
    sh(t, B1[9], "sala_casa", two(520, z=1.15), two(520, z=1.22), cast=["mae_beto", "beto"])
    lab(0, t + 0.1, "MÃE", 660, n="mae_beto")
    bub("bfilho", w(9, 3), B1[9], 540, 720, side=-1, s=0.75)
    sfx((w(9, 3), "ui_pop", 0.5))

    # ===================================================================== 10. one last plan: the prettiest girl, Bruna, Alfredo's sister (L10)
    t = B0[10]
    m = w(10, "bruna") - 0.1
    clear(t)
    put("beto", t, 540, s=0.3, expr="proud", **FISTS)
    f.effect(t + 0.1, "shine", m - t, x=540, y=G - 200, s=0.6)
    sh(t, m, "sala_casa", (540, G - 180, 2.2), (540, G - 180, 2.35), cast=["beto"])
    ui(tag(w(10, "último"), m, "ÚLTIMO PLANO"))
    put("bruna", m, 540, expr="happy")
    f.effect(m, "sparkle", B1[10] - m, x=540, y=G - 600, s=1.1)
    sh(m, B1[10], "praca", cl(540, "bruna", 1.3), cl(540, "bruna", 1.4), cast=["bruna"])
    lab(1, m, "BRUNA", 540, n="bruna")
    ui(tag(w(10, "irmã"), B1[10], "IRMÃ DO ALFREDO"))
    sfx((m, "ding", 0.6))

    # ===================================================================== 11. if she says no: ant-sized forever (L11)
    t = B0[11]
    clear(t)
    put("beto", t, 540, s=0.3, expr="worried")
    A["beto"].at(w(11, "formiga"), 0.6, "out", s=0.08)
    f.effect(t + 0.1, "sweat", B1[11] - t, x=560, y=G - 200, s=0.6)
    sh(t, B1[11], "praca", (540, G - 160, 2.4), (540, G - 120, 2.8), cast=["beto"])
    ui(tag(w(11, "formiga"), B1[11], "FORMIGA PRA SEMPRE?"))
    sfx((w(11, "formiga"), "ui_error", 0.5))

    # ===================================================================== 12. climbed a stool: "Bruna, want ice cream with me?" (L12)
    t = B0[12]
    clear(t)
    P["banco"].at(t, 0, x=380, y=G, s=1.0)
    put("beto", t, 380, y=G - 250, s=0.3, expr="happy", z=300, **ICE)
    put("bruna", t, 680, expr="neutral", flip=-1)
    sh(t, B1[12], "praca", two(530, z=1.15), two(530, z=1.22), cast=["beto", "bruna"])
    bub("bsorv", w(12, 9), B1[12], 540, 560, s=0.8)
    P["banco"].at(B1[12], 0, x=-3000)
    sfx((w(12, 9), "ui_pop", 0.5))

    # ===================================================================== 13. she went quiet; I closed my eyes waiting to shrink (L13)
    t = B0[13]
    m = w(13, 3) - 0.1
    clear(t)
    put("bruna", t, 540, expr="neutral")
    sh(t, m, "praca", cl(540, "bruna", 1.5), cl(540, "bruna", 1.6), cast=["bruna"])
    ui(tag(t + 0.1, m, "..."))
    put("beto", m, 540, s=0.3, expr="worried", **ICE)
    f.effect(m + 0.1, "sweat", B1[13] - m, x=560, y=G - 200, s=0.6)
    sh(m, B1[13], "praca", (540, G - 180, 2.3), (540, G - 180, 2.5), cast=["beto"])
    ui(tag(w(13, "esperando"), B1[13], "ESPERANDO ENCOLHER"))
    sfx((m, "ui_pop", 0.3))

    # ===================================================================== 14. then she said: "Yes!" (L14)
    t = B0[14]
    clear(t)
    put("bruna", t, 540, expr="joy", **ARMS_UP)
    f.effect(t + 0.1, "hearts", B1[14] - t, x=540, y=G - 750, s=1.1)
    sh(t, B1[14], "praca", cl(540, "bruna", 1.4), cl(540, "bruna", 1.55), cast=["bruna"])
    bub("bquero", w(14, 3), B1[14], 540, 540)
    sfx((w(14, 3), "ding", 0.7))

    # ===================================================================== 15. nobody knew: a YES makes you grow! (L15)
    t = B0[15]
    tg = w(15, "cresce") - 0.1
    clear(t)
    put("beto", t, 540, s=0.3, expr="shock", **ICE)
    A["beto"].at(w(15, "sim"), tg - w(15, "sim") + 0.4, "out", s=1.0, expr="joy")
    f.effect(w(15, "sim"), "sparkle", B1[15] - w(15, "sim"), x=540, y=G - 400, s=1.2)
    sh(t, B1[15], "praca", (540, G - 300, 1.3), (540, G - 420, 0.95), cast=["beto"])
    ui(tag(t + 0.1, w(15, "sim"), "NINGUÉM SABIA..."))
    ui(pow_(tg, B1[15], "SIM = CRESCE!"))
    sfx((w(15, "sim"), "whoosh", 0.6), (tg, "ding", 0.7))

    # ===================================================================== 16. up and up: past Bruna, the post, Alfredo! (L16)
    t = B0[16]
    clear(t)
    put("bruna", t, 330, expr="shock", **ARMS_UP)
    put("alfredo", t, 780, s=1.35, expr="shock", flip=-1)
    put("beto", t, 560, s=1.0, expr="joy", **ARMS_UP, z=20)
    A["beto"].at(t + 0.2, B1[16] - t - 0.3, "ease", s=1.7)
    f.effect(t + 0.1, "sparkle", B1[16] - t, x=560, y=G - 900, s=1.4)
    sh(t, B1[16], "street", (540, G - 450, 0.8), (540, G - 600, 0.72), cast=["bruna", "alfredo", "beto"])
    ui(tag(w(16, "subindo"), B1[16], "SUBINDO... SUBINDO..."))
    sfx((t + 0.1, "whoosh", 0.7))

    # ===================================================================== 17. the tallest guy in town (L17)
    t = B0[17]
    clear(t)
    put("beto", t, 540, s=1.7, expr="proud", **FISTS)
    for n, x in (("e1", 160), ("e3", 920)):
        put(n, t, x, s=0.9, expr="shock", flip=1 if x < 540 else -1)
    f.effect(t + 0.1, "confetti", B1[17] - t, x=540, y=G - 1500, s=1.5)
    sh(t, B1[17], "street", (540, G - 600, 0.72), (540, G - 600, 0.76), cast=["beto", "e1", "e3"])
    ui(pow_(t + 0.2, B1[17], "O MAIS ALTO!"))
    sfx((t + 0.1, "ding", 0.7), (t + 0.3, "laugh_crowd", 0.3))

    # ===================================================================== 18. Alfredo went mad: "my sister, Beto?! No!" (L18)
    t = B0[18]
    clear(t)
    put("alfredo", t, 540, s=1.35, expr="angry", **FISTS)
    f.shake(w(18, "não"), 0.4, 14)
    sh(t, B1[18], "street", cl(540, "alfredo", 1.25, s=1.35), cl(540, "alfredo", 1.35, s=1.35), cast=["alfredo"])
    bub("birma", w(18, 4), B1[18], 540, 520)
    sfx((w(18, 4), "ui_pop", 0.5), (w(18, "não"), "boom", 0.5))

    # ===================================================================== 19. she held my hand; her brother got the biggest NO of his life (L19)
    t = B0[19]
    m = w(19, "ele") - 0.1
    clear(t)
    put("beto", t, 400, s=1.0, expr="love")
    put("bruna", t, 640, expr="love", flip=-1)
    f.effect(t + 0.1, "hearts", m - t, x=520, y=G - 700, s=1.0)
    sh(t, m, "street", two(520, z=1.15), two(520, z=1.22), cast=["beto", "bruna"])
    ui(tag(w(19, "segurou"), m, "SEGUROU MINHA MÃO"))
    put("bruna", m, 440, expr="angry", **POINT)
    put("alfredo", m, 760, s=1.35, expr="shock", flip=-1)
    sh(m, B1[19], "street", two(600, z=1.0), two(600, z=1.05), cast=["bruna", "alfredo"])
    ui(tag(w(19, "fora"), B1[19], "O FORA DA IRMÃ!"))
    sfx((m + 0.1, "ui_error", 0.6))

    # ===================================================================== 20. he shrank on the spot: slipper-sized (L20)
    t = B0[20]
    clear(t)
    put("alfredo", t, 540, s=1.35, expr="shock")
    A["alfredo"].at(w(20, "encolheu"), 0.6, "out", s=0.3, expr="cry")
    f.effect(w(20, "encolheu"), "burst", 0.6, x=540, y=G - 500, s=1.2)
    P["chin"].at(w(20, "chinelo"), 0, x=720, y=G, s=1.0, rot=0.0)
    f.shake(w(20, "encolheu"), 0.4, 14)
    sh(t, B1[20], "street", (580, G - 420, 0.95), (600, G - 160, 2.2), cast=["alfredo"])
    ui(pow_(w(20, "chinelo"), B1[20], "TAMANHO DE CHINELO!"))
    P["chin"].at(B1[20], 0, x=-3000)
    sfx((w(20, "encolheu"), "boom", 0.7))

    # ===================================================================== 21. now my dog walks Alfredo (L21)
    t = B0[21]
    clear(t)
    P["dog"].at(t, 0, x=-50, y=G, s=1.0, wag=0.0, flip=1)
    P["dog"].at(t + 0.05, B1[21] - t - 0.1, "lin", x=860)
    for j in range(int((B1[21] - t) / 0.3)):
        P["dog"].at(t + 0.3 * j, 0.15, wag=1.0 if j % 2 else 0.0)
    put("alfredo", t, -280, s=0.3, expr="cry", **PLEAD)
    A["alfredo"].at(t + 0.05, B1[21] - t - 0.1, "lin", x=630)
    sh(t, B1[21], "street", (420, G - 200, 1.7), (520, G - 200, 1.75), cast=["alfredo"])
    ui(tag(w(21, "alfredo"), B1[21], "AGORA É O ALFREDO"))
    P["dog"].at(B1[21], 0, x=-3000)
    sfx((t + 0.1, "laugh_crowd", 0.5))

    # ===================================================================== 22. and you, how many rejections? comment! (L22)
    t = B0[22]
    clear(t)
    put("beto", t, 380, s=1.0, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1250, s=1.2)
    sh(t, END, "praca", two(530, z=1.15), push(two(530, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUANTOS FORAS VOCÊ LEVOU?"))
    sfx((w(22, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUANTOS FORAS?")))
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
