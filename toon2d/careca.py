"""'Mentira = careca', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice careca && python -m toon2d.beto_voice careca      word timings
python -m toon2d.careca --check                                            check_*.jpg
python -m toon2d.careca                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "careca")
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
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "leticia_v1", "leticia_v2", "leticia_v3", "leticia_glow", "alfredo_v", "alfredo_r", "alfredo_a", "beto_careca", "alfredo_careca", "alfredo_bone", "alfredo_fio", "leticia_torta", "e3_v", "professora_v", "alfredo_gorro", "alfredo_pirata", "alfredo_peruca", "empresario_careca", "e8_cabelao", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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
        lagarta=f.prop("lagarta", DA.lagarta, x=-3000, y=G, s=1.0, ph=0.0, z=300),
        fio=f.prop("fio", DA.fio, x=-3000, y=G, s=1.0, rot=0.0, z=965),
        fio2=f.prop("fio2", DA.fio, x=-3000, y=G, s=1.0, rot=0.0, z=965),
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

    bal("bbonito", "BETO, FICOU BONITO?")
    bal("btorto", "FICOU TORTO, AMOR.")
    bal("btabom", "TÁ BOM, BETO?")
    bal("bsalg", "TÁ SALGADO, AMOR.")
    bal("bama", "ME AMA MAIS QUE O FUTEBOL?")
    bal("bamo", "AMO, SIM.")
    bal("bbonita", "ME ACHA BONITA?")
    bal("bnao", "NÃO.")
    RULES = []
    CROSS = dict(armL=60, elbL=-120, armR=60, elbR=-120)

    def cai(k, t, x, n, s=1.0, y=G, d=1.0):
        """A hair falls from n's head at x, starting at t."""
        top = y - 525 * H[n] * s - 30
        key = "fio" if k == 0 else "fio2"
        P[key].at(t, 0, x=x, y=top, s=s, rot=0.0)
        P[key].at(t + 0.02, d, "lin", x=x + 60, y=y - 20, rot=2.5)
        P[key].at(t + d + 0.05, 0, x=-3000)

    def chinelo(t, x0, x1, ytop):
        P["chin"].at(t, 0, x=x0, y=ytop, s=1.0, rot=0.0)
        P["chin"].at(t + 0.02, 0.4, "lin", x=x1, rot=12.0)
        P["chin"].at(t + 0.45, 0.4, "out", y=G, rot=14.0)

    # ===================================================================== 0. hook: every lie makes a hair fall (L0)
    t = B0[0]
    tc = w(0, "cair") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **POINT)
    sh(t, B1[0], "praca", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.45), cast=["alfredo"])
    cai(0, w(0, "mentira"), 540, "alfredo", d=0.8)
    cai(1, tc, 520, "alfredo", d=0.8)
    A["alfredo"].at(tc, 0.2, expr="shock")
    RULES.append(rule(0.05, B1[0], "MENTIRA = CAI UM FIO"))
    sfx((w(0, "mentira"), "whoosh", 0.4), (tc, "ui_error", 0.6))

    # ===================================================================== 1. kids have big hair; politicians are all bald (L1)
    t = B0[1]
    m = w(1, 6) - 0.1
    clear(t)
    for n, x in (("e8_cabelao", 300), ("e6", 720)):
        put(n, t, x, s=0.7, expr="joy", **ARMS_UP)
    sh(t, m, "escola", (510, G - 300, 1.3), (510, G - 300, 1.38), cast=["e8_cabelao", "e6"])
    ui(tag(w(1, "crianças"), m, "CRIANÇAS: CABELÃO"))
    put("empresario_careca", m, 300, expr="smug", **POINT)
    sh(m, B1[1], "prefeitura", two(510, z=1.1), two(510, z=1.16), cast=["empresario_careca"])
    ui(tag(w(1, "políticos"), B1[1], "POLÍTICOS: CARECAS"))
    sfx((m + 0.1, "laugh_crowd", 0.4))

    # ===================================================================== 2. I'm Beto: the most beautiful hair in town, never lie (L2)
    t = B0[2]
    m = w(2, 13) - 0.1
    clear(t)
    put("beto", t, 540, expr="proud", **FISTS)
    f.effect(w(2, "cabelo"), "shine", m - w(2, "cabelo"), x=540, y=G - 760, s=1.0)
    sh(t, m, "praca", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    lab(0, w(2, "beto"), "BETO", 540, top=G - 525 * H["beto"] - 260)
    ui(tag(w(2, "cabelo"), m, "O CABELO MAIS BONITO"))
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 540, expr="smug", **POINT)
    f.effect(m, "sparkle", B1[2] - m, x=540, y=G - 760, s=1.0)
    sh(m, B1[2], "praca", cl(540, "beto", 1.45), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(w(2, "nunca"), B1[2], "EU NUNCA MINTO"))
    sfx((w(2, "cabelo"), "ding", 0.5))

    # ===================================================================== 3. my friend Alfredo: bald since he was twelve (L3)
    t = B0[3]
    clear(t)
    put("alfredo_careca", t, 540, expr="smug", **SHRUG)
    f.effect(w(3, "careca"), "shine", 0.6, x=540, y=G - 760, s=0.9)
    sh(t, B1[3], "praca", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.5), cast=["alfredo_careca"])
    lab(1, w(3, "alfredo"), "ALFREDO", 540, n="alfredo", top=G - 525 * H["alfredo"] - 260)
    ui(tag(w(3, "doze"), B1[3], "CARECA DESDE OS 12"))
    sfx((w(3, "careca"), "ding", 0.6), (w(3, "careca") + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 4. cap, wig, beanie, pirate hat. Doesn't help (L4)
    t = B0[4]
    na = w(4, "não") - 0.1
    clear(t)
    kit = [("alfredo_bone", w(4, "boné")), ("alfredo_peruca", w(4, "peruca")), ("alfredo_gorro", w(4, "gorro")),
           ("alfredo_pirata", w(4, "chapéu")), ("alfredo_careca", na)]
    put("alfredo_careca", t, 540, expr="smug")
    for i, (n, tt) in enumerate(kit):
        for o, _ in kit:
            gone(o, tt)
        put(n, tt, 540, expr="sad" if n == "alfredo_careca" else "smug", **(SHRUG if n == "alfredo_careca" else FISTS))
        f.effect(tt, "burst", 0.35, x=540, y=G - 760, s=0.6)
    sh(t, na, "sala_casa", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.45), cast=[n for n, _ in kit])
    ui(tag(t + 0.1, na, "BONÉ, PERUCA, GORRO, PIRATA"))
    sh(na, B1[4], "sala_casa", cl(540, "alfredo", 1.45), cl(540, "alfredo", 1.55), cast=["alfredo_careca"])
    ui(pow_(na + 0.05, B1[4], "NÃO ADIANTA!"))
    sfx(*[(tt, "ui_pop", 0.5) for _, tt in kit[:4]], (na, "ui_error", 0.6))

    # ===================================================================== 5. every time he talks a hair falls... he has none left (L5)
    t = B0[5]
    m = w(5, 11) - 0.1
    clear(t)
    put("alfredo_fio", t, 540, expr="smug", **POINT)
    sh(t, m, "praca", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.45), cast=["alfredo_fio"])
    gone("alfredo_fio", w(5, "cai"))
    put("alfredo_careca", w(5, "cai"), 540, expr="shock", **POINT)
    cai(0, w(5, "cai"), 540, "alfredo", d=0.8)
    ui(tag(w(5, "boca"), m, "ABRE A BOCA: CAI UM FIO"))
    put("alfredo_careca", m, 540, expr="sad", **SHRUG)
    f.effect(m + 0.1, "quest", B1[5] - m, x=540, y=G - 900, s=0.9)
    sh(m, B1[5], "praca", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo_careca"])
    ui(tag(m + 0.1, B1[5], "NEM TEM MAIS FIO"))
    sfx((w(5, "cai"), "whoosh", 0.4), (m + 0.3, "laugh_crowd", 0.4))

    # ===================================================================== 6. Letícia cut her own hair. Crooked. Horrible (L6)
    t = B0[6]
    tf = w(6, "ficou") - 0.1
    clear(t)
    put("leticia", t, 540, expr="happy", **HOLD)
    f.effect(w(6, "cortou"), "zap", 0.6, x=600, y=G - 820, s=0.8)
    sh(t, tf, "quarto", cl(540, "leticia", 1.35), cl(540, "leticia", 1.45), cast=["leticia"])
    lab(0, w(6, "letícia"), "LETÍCIA", 540, n="leticia", top=G - 525 * H["leticia"] - 260)
    ROT[0].at(tf, 0, x=-3000)
    put("leticia_torta", tf, 540, expr="happy", **FISTS)
    sh(tf, B1[6], "quarto", cl(540, "leticia", 1.4), cl(540, "leticia", 1.55), cast=["leticia_torta"])
    ui(pow_(w(6, "torto"), B1[6], "TORTO!"))
    sfx((w(6, "cortou"), "zap", 0.4), (tf + 0.2, "laugh_crowd", 0.4))

    # ===================================================================== 7. "Beto, does it look nice?" (L7)
    t = B0[7]
    clear(t)
    put("leticia_torta", t, 540, expr="love", **ARMS_UP)
    sh(t, B1[7], "sala_casa", cl(540, "leticia", 1.35), cl(540, "leticia", 1.45), cast=["leticia_torta"])
    bub("bbonito", w(7, 4), B1[7], 540, 560)
    sfx((w(7, 4), "ui_pop", 0.5))

    # ===================================================================== 8. I froze: saying "lovely" would cost a hair (L8)
    t = B0[8]
    m = w(8, 2) - 0.1
    clear(t)
    put("beto", t, 540, expr="shock")
    f.effect(t + 0.1, "sweat", m - t, x=620, y=G - 800, s=1.0)
    sh(t, m, "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.6), cast=["beto"])
    ui(pow_(t + 0.1, m, "TRAVEI!"))
    put("beto", m, 540, expr="worried")
    f.effect(m, "sweat", B1[8] - m, x=620, y=G - 800, s=1.0)
    cai(0, w(8, "perder"), 540, "beto", d=0.9)
    sh(m, B1[8], "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(w(8, "lindo"), B1[8], "PERDER UM FIO?"))
    sfx((t + 0.1, "ui_error", 0.5), (w(8, "perder"), "whoosh", 0.4))

    # ===================================================================== 9. deep breath, the truth: "It's crooked, love." (L9)
    t = B0[9]
    tv = w(9, 8) - 0.1
    clear(t)
    put("beto", t, 540, expr="worried")
    sh(t, tv, "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(w(9, "respirei"), tv, "RESPIREI FUNDO"))
    put("beto", tv, 360, expr="neutral", **POINT)
    put("leticia_torta", tv, 700, expr="shock", flip=-1)
    sh(tv, B1[9], "sala_casa", two(530, z=1.15), two(530, z=1.2), cast=["beto", "leticia_torta"])
    bub("btorto", tv, B1[9], 360, 600)
    sfx((tv, "ui_pop", 0.5))

    # ===================================================================== 10. she went red and threw the flip-flop at me (L10)
    t = B0[10]
    tj = w(10, "jogou") - 0.1
    clear(t)
    put("leticia_torta", t, 700, expr="angry", flip=-1, **FISTS)
    put("beto", t, 330, expr="worried")
    f.effect(w(10, "vermelha"), "fire", tj - w(10, "vermelha"), x=700, y=G - 870, s=0.6)
    A["leticia_torta"].at(tj, 0.15, **SIGN)
    chinelo(tj, 640, 360, G - 700)
    A["beto"].at(tj + 0.45, 0.2, expr="dizzy")
    f.effect(tj + 0.45, "stars", B1[10] - tj - 0.45, x=330, y=G - 820, s=0.9)
    sh(t, B1[10], "sala_casa", two(520, z=1.12), two(520, z=1.18), cast=["leticia_torta", "beto"])
    ui(pow_(tj + 0.45, B1[10], "CHINELADA!"))
    sfx((tj, "whoosh", 0.6), (tj + 0.45, "boom", 0.6))

    # ===================================================================== 11. next day: a salty cake. "Good?" "Salty, love." (L11)
    t = B0[11]
    tq = w(11, 9) - 0.1
    tr = w(11, 12) - 0.1
    clear(t)
    put("leticia_torta", t, 330, expr="happy", **POINT)
    P["bolo"].at(t, 0, x=700, y=G, s=0.9, lit=0.0)
    sh(t, tq, "kitchen", two(520, z=1.1), two(520, z=1.15), cast=["leticia_torta"])
    ui(tag(w(11, "bolo"), w(11, "salgado"), "UM BOLO"))
    ui(tag(w(11, "salgado"), tq, "SALGADO"))
    put("leticia_torta", tq, 700, expr="love", flip=-1)
    put("beto", tq, 330, expr="disgust")
    sh(tq, B1[11], "kitchen", two(520, z=1.15), two(520, z=1.2), cast=["leticia_torta", "beto"])
    bub("btabom", tq, tr, 700, 600)
    bub("bsalg", tr, B1[11], 340, 600)
    sfx((tq, "ui_pop", 0.5), (tr, "ui_pop", 0.5))

    # ===================================================================== 12. another flip-flop (L12)
    t = B0[12]
    clear(t)
    put("leticia_torta", t, 720, expr="angry", flip=-1, **SIGN)
    put("beto", t, 330, expr="worried")
    chinelo(t + 0.05, 660, 360, G - 700)
    A["beto"].at(t + 0.5, 0.15, expr="dizzy")
    f.effect(t + 0.5, "stars", B1[12] - t - 0.5, x=330, y=G - 820, s=0.9)
    sh(t, B1[12], "kitchen", two(520, z=1.15), two(520, z=1.2), cast=["leticia_torta", "beto"])
    ui(pow_(t + 0.5, B1[12], "MAIS UM!"))
    sfx((t + 0.05, "whoosh", 0.6), (t + 0.5, "boom", 0.6), (t + 0.7, "laugh_crowd", 0.4))

    # ===================================================================== 13. that's why everyone lies. Truth hurts. On the head (L13)
    t = B0[13]
    m = w(13, 8) - 0.1
    clear(t)
    put("beto", t, 540, expr="dizzy")
    f.effect(t + 0.1, "quest", m - t, x=540, y=G - 900, s=0.9)
    sh(t, m, "praca", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    ui(tag(w(13, "mente"), m, "POR ISSO TODO MUNDO MENTE"))
    put("beto", m, 540, expr="cry", **SHRUG)
    f.effect(w(13, "cabeça"), "stars", B1[13] - w(13, "cabeça"), x=540, y=G - 860, s=0.9)
    sh(m, B1[13], "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(w(13, "verdade"), B1[13], "A VERDADE DÓI"))
    sfx((w(13, "cabeça"), "boom", 0.4))

    # ===================================================================== 14. at her birthday: "Love me more than football?" (L14)
    t = B0[14]
    tq = w(14, 7) - 0.1
    clear(t)
    P["bolo"].at(t, 0, x=540, y=G, s=1.0, lit=1.0)
    for n, x in (("e1", 160), ("leticia_torta", 360), ("e3", 920)):
        put(n, t, x, s=0.9, expr="joy", flip=1 if x < 540 else -1)
    put("beto", t, 720, s=0.9, expr="happy", flip=-1)
    sh(t, tq, "party", two(540, z=1.0), two(540, z=1.05), cast=["e1", "leticia_torta", "e3", "beto"])
    ui(tag(w(14, "aniversário"), tq, "ANIVERSÁRIO DELA"))
    P["bolo"].at(tq, 0, x=-3000)
    put("leticia_torta", tq, 540, expr="love", **ARMS_UP)
    sh(tq, B1[14], "party", cl(540, "leticia", 1.35), cl(540, "leticia", 1.45), cast=["leticia_torta"])
    bub("bama", tq, B1[14], 540, 560)
    sfx((tq, "ui_pop", 0.5))

    # ===================================================================== 15. everybody at the party stared at my hair, waiting (L15)
    t = B0[15]
    m = w(15, "olhando") - 0.1
    clear(t)
    for n, x in (("e1", 200), ("e3", 540), ("e5", 880)):
        put(n, t, x, s=0.9, expr="shock", flip=1 if x < 540 else -1)
    sh(t, m, "party", two(540, z=1.0), two(540, z=1.04), cast=["e1", "e3", "e5"])
    ui(tag(w(15, "festa"), m, "A FESTA INTEIRA"))
    put("beto", m, 540, expr="worried")
    f.effect(m, "sweat", B1[15] - m, x=620, y=G - 800, s=1.0)
    sh(m, B1[15], "party", cl(540, "beto", 1.4), cl(540, "beto", 1.6), cast=["beto"])
    ui(tag(w(15, "cabelo"), B1[15], "OLHANDO MEU CABELO"))
    sfx((m, "ui_pop", 0.4))

    # ===================================================================== 16. "Yes, I do." (L16)
    t = B0[16]
    clear(t)
    put("beto", t, 540, expr="worried", **PLEAD)
    sh(t, B1[16], "party", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    bub("bamo", w(16, 2), B1[16], 540, 560)
    sfx((w(16, 2), "ui_pop", 0.5))

    # ===================================================================== 17. it all fell. Bald in front of the whole town (L17)
    t = B0[17]
    tb = w(17, "caiu") - 0.05
    m = w(17, 11) - 0.1
    clear(t)
    put("beto", t, 540, expr="shock")
    for i in range(6):
        cai(i % 2, tb + 0.18 * i, 480 + 25 * i, "beto", d=0.6)
    gone("beto", tb + 0.4)
    put("beto_careca", tb + 0.4, 540, expr="shock", **ARMS_UP)
    f.effect(tb, "burst", 0.6, x=540, y=G - 760, s=1.0)
    f.shake(tb, 0.5, 16)
    sh(t, m, "party", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto", "beto_careca"])
    ui(pow_(tb + 0.1, m, "CAIU TUDO!"))
    put("beto_careca", m, 540, expr="cry", **SHRUG)
    for n, x in (("e1", 180), ("e3", 900)):
        put(n, m, x, s=0.9, expr="shock", flip=1 if x < 540 else -1)
    f.effect(w(17, "careca"), "shine", 0.6, x=540, y=G - 760, s=0.9)
    sh(m, B1[17], "party", two(540, z=1.0), two(540, z=1.05), cast=["beto_careca", "e1", "e3"])
    ui(tag(w(17, "careca"), B1[17], "CARECA NA FRENTE DE TODOS"))
    sfx((tb, "boom", 0.7), (w(17, "careca"), "ding", 0.5))

    # ===================================================================== 18. Alfredo laughed so hard he fell off the chair (L18)
    t = B0[18]
    tc = w(18, 5) - 0.1
    clear(t)
    P["banco"].at(t, 0, x=540, y=G, s=1.0)
    put("alfredo_careca", t, 540, y=G - 240, expr="laugh", z=400, **ARMS_UP)
    for j in range(int((tc - t) / 0.25)):
        A["alfredo_careca"].at(t + 0.25 * j, 0.12, lean=8 if j % 2 else -8)
    put("alfredo_careca", tc, 930, z=400, **LIE)
    A["alfredo_careca"].at(tc, 0, expr="laugh")
    f.effect(tc, "stars", B1[18] - tc, x=760, y=G - 160, s=0.8)
    sh(t, B1[18], "party", two(600, z=1.05), two(600, z=1.1), cast=["alfredo_careca"])
    ui(tag(w(18, "riu"), B1[18], "CAIU DA CADEIRA"))
    sfx((t + 0.1, "laugh_crowd", 0.5), (tc, "boom", 0.6))

    # ===================================================================== 19. Letícia: "Alfredo, do you think I'm pretty?" "No." (L19)
    t = B0[19]
    tn = w(19, 13) - 0.1
    clear(t)
    put("leticia_torta", t, 700, expr="smug", flip=-1, **CROSS)
    put("alfredo_careca", t, 330, expr="worried")
    sh(t, tn, "party", two(520, z=1.15), two(520, z=1.2), cast=["leticia_torta", "alfredo_careca"])
    bub("bbonita", w(19, 7), tn, 700, 600)
    put("alfredo_careca", tn, 540, expr="neutral")
    sh(tn, B1[19], "party", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo_careca"])
    bub("bnao", w(19, 15), B1[19], 540, 560)
    sfx((w(19, 7), "ui_pop", 0.5), (w(19, 15), "ui_pop", 0.6))

    # ===================================================================== 20. and a hair grew on his head (L20)
    t = B0[20]
    tg_ = w(20, "nasceu") - 0.1
    clear(t)
    put("alfredo_careca", t, 540, expr="shock")
    gone("alfredo_careca", tg_ + 0.3)
    put("alfredo_fio", tg_ + 0.3, 540, expr="joy", **ARMS_UP)
    f.effect(tg_ + 0.3, "sparkle", B1[20] - tg_, x=540, y=G - 900, s=1.0)
    sh(t, B1[20], "party", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.7), cast=["alfredo_careca", "alfredo_fio"])
    ui(pow_(tg_ + 0.35, B1[20], "NASCEU UM FIO!"))
    sfx((tg_ + 0.3, "ding", 0.8), (tg_ + 0.6, "laugh_crowd", 0.4))

    # ===================================================================== 21. was he telling the truth? Comment! (L21)
    t = B0[21]
    clear(t)
    put("alfredo_fio", t, 360, expr="smug", **SHRUG)
    put("leticia_torta", t, 700, expr="angry", flip=-1, **CROSS)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1250, s=1.2)
    sh(t, END, "party", two(530, z=1.15), push(two(530, z=1.15), 1.06), cast=["alfredo_fio", "leticia_torta"])
    ui(tag(t + 0.1, BLACK, "ELE FALOU A VERDADE?"))
    sfx((w(21, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="ERA VERDADE?")))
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
