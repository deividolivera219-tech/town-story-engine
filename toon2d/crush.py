"""'Contador de crush', part h of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice crush && python -m toon2d.beto_voice crush      word timings
python -m toon2d.crush --check                                            check_*.jpg
python -m toon2d.crush                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "crush")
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

    bal("bzero", "BETO... ZERO, NÉ?")
    bal("berau", "ERA EU, BETO.")
    RULES = []
    GUIT = dict(hold=DA.violao, **HOLD)
    BREAD = dict(hold=PB.pao, **HOLD)

    def cnt(k, t, n, x, v, s=1.0, y=G):
        P["ct%d" % k].at(t, 0, x=x, y=y - 525 * H[n] * s - 120 * s, s=0.8 * s, v=float(v), a=1.0, glow=0.0)

    def pulse(k, t0, t1, big=1.0):
        j = 0
        while t0 + 0.25 * j < t1:
            P["ct%d" % k].at(t0 + 0.25 * j, 0.12, glow=big if j % 2 == 0 else 0.0)
            j += 1

    # ===================================================================== 0. hook: everyone has a number over the head (L0)
    t = B0[0]
    tn = w(0, "número") - 0.1
    clear(t)
    for k, (n, x, v) in enumerate((("e1", 200, 12), ("e3", 540, 4), ("e5", 880, 31))):
        put(n, t, x, s=0.85, expr="happy")
        cnt(k, t, n, x, 0, s=0.85)
        P["ct%d" % k].at(t, 0, s=0.1)
        P["ct%d" % k].at(tn + 0.1 * k, 0.4, "back", s=0.68, v=float(v))
        A[n].at(tn, 0.2, "back", jump=0.2, expr="shock")
        A[n].at(tn + 0.25, 0.2, jump=0.0)
    f.shake(0.1, 0.4, 12)
    sh(t, B1[0], "praca", two(540, z=1.0), two(540, z=1.06), cast=["e1", "e3", "e5"])
    RULES.append(rule(0.05, B1[0], "QUANTOS ESTÃO A FIM DE VOCÊ"))
    sfx((0.1, "boom", 0.6), (tn, "ding", 0.6))

    # ===================================================================== 1. Letícia 53, the baker 2, the neighbour's dog 7 (L1)
    t = B0[1]
    m1 = w(1, 6) - 0.1
    m2 = w(1, 10) - 0.1
    clear(t)
    put("leticia", t, 540, expr="smug", **FISTS)
    cnt(0, t, "leticia", 540, 53)
    sh(t, m1, "praca", cl(540, "leticia", 1.3), cl(540, "leticia", 1.4), cast=["leticia"])
    lab(0, w(1, "letícia"), "LETÍCIA", 540, n="leticia", top=G - 525 * H["leticia"] - 260)
    clear(m1)
    put("chef", m1, 540, expr="sad", **BREAD)
    cnt(0, m1, "chef", 540, 2)
    sh(m1, m2, "bakery", cl(540, "chef", 1.3), cl(540, "chef", 1.4), cast=["chef"])
    clear(m2)
    P["dog"].at(m2, 0, x=540, y=G, s=1.0, wag=0.0, flip=1)
    for j in range(int((B1[1] - m2) / 0.3)):
        P["dog"].at(m2 + 0.3 * j, 0.15, wag=1.0 if j % 2 else 0.0)
    P["ct0"].at(m2, 0, x=560, y=G - 470, s=0.8, v=7.0, a=1.0)
    sh(m2, B1[1], "bairro", (540, G - 300, 1.4), (540, G - 300, 1.5), cast=[])
    ui(tag(w(1, "cachorro"), B1[1], "ATÉ O CACHORRO TEM 7"))
    sfx((t + 0.1, "ui_pop", 0.5), (m1 + 0.1, "ui_pop", 0.5), (m2 + 0.1, "laugh_crowd", 0.3))

    # ===================================================================== 2. Alfredo has 112 and shows it off (L2)
    t = B0[2]
    m = w(2, 6) - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    cnt(0, t, "alfredo", 540, 0)
    P["ct0"].at(t + 0.2, 1.2, "out", v=112.0)
    pulse(0, t + 1.4, m)
    sh(t, m, "praca", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    lab(1, w(2, "alfredo"), "ALFREDO", 540, n="alfredo", top=G - 525 * H["alfredo"] - 260)
    ROT[1].at(m, 0, x=-3000)
    put("alfredo", m, -100, expr="proud", **POINT)
    A["alfredo"].at(m + 0.05, B1[2] - m - 0.1, "lin", x=1150)
    cnt(0, m, "alfredo", -100, 112)
    P["ct0"].at(m + 0.05, B1[2] - m - 0.1, "lin", x=1150)
    for n, x in (("e1", 250), ("e4", 820)):
        put(n, m, x, expr="love", flip=1 if x < 540 else -1)
    sh(m, B1[2], "avenida", two(540, z=1.0), two(540, z=1.04), cast=["alfredo", "e1", "e4"])
    ui(tag(m + 0.1, B1[2], "MOSTRANDO PRA TODO MUNDO"))
    sfx((t + 0.3, "ding", 0.6), (m + 0.1, "whoosh", 0.5))

    # ===================================================================== 3. me, Beto: ZERO, shining over my head (L3)
    t = B0[3]
    tz = w(3, "zero") - 0.1
    clear(t)
    put("beto", t, 540, expr="sad")
    cnt(0, t, "beto", 540, 0)
    P["ct0"].at(t, 0, a=0.0)
    P["ct0"].at(tz, 0.3, "back", a=1.0, s=1.1)
    pulse(0, tz + 0.4, B1[3], 0.6)
    sh(t, B1[3], "praca", cl(540, "beto", 1.35), cl(540, "beto", 1.5), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540, top=G - 525 * H["beto"] - 290)
    sfx((tz, "ui_error", 0.7))

    # ===================================================================== 4. at school everyone laughed; teacher: "Beto... zero, right?" (L4)
    t = B0[4]
    m = w(4, 5) - 0.1
    clear(t)
    put("beto", t, 540, expr="cry")
    cnt(0, t, "beto", 540, 0, s=0.8)
    for n, x in (("e1", 200), ("e3", 880)):
        put(n, t, x, expr="joy", flip=1 if x < 540 else -1, **POINT)
    for j in range(int((m - t) / 0.3)):
        for n in ("e1", "e3"):
            A[n].at(t + 0.3 * j, 0.15, lean=-10 if j % 2 else 0)
    sh(t, m, "classroom", two(540, z=1.0), two(540, z=1.05), cast=["beto", "e1", "e3"])
    sfx((t + 0.1, "laugh_crowd", 0.5))
    clear(m)
    put("professora", m, 540, expr="smug", **POINT)
    sh(m, B1[4], "classroom", cl(540, "professora", 1.3), cl(540, "professora", 1.4), cast=["professora"])
    lab(0, m, "PROFESSORA", 540, n="professora")
    bub("bzero", w(4, 11), B1[4], 540, 560)
    sfx((w(4, 11), "ui_pop", 0.5))

    # ===================================================================== 5. so I changed: haircut, perfume, smiling at everyone (L5)
    t = B0[5]
    m = w(5, "comprei") - 0.1
    m2 = w(5, "passei") - 0.1
    clear(t)
    put("beto", t, 540, expr="proud", **FISTS)
    f.effect(w(5, "cortei"), "sparkle", m - w(5, "cortei"), x=540, y=G - 650, s=1.0)
    sh(t, m, "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(w(5, "cortei"), m, "CORTEI O CABELO"))
    put("beto", m, 540, expr="smug", armR=150, elbR=120)
    f.effect(m, "shine", m2 - m, x=600, y=G - 500, s=1.0)
    sh(m, m2, "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(m, m2, "PERFUME"))
    put("beto", m2, 540, expr="joy", **ARMS_UP)
    for n, x in (("e2", 200), ("e6", 880)):
        put(n, m2, x, expr="neutral", flip=1 if x < 540 else -1)
    sh(m2, B1[5], "praca", two(540, z=1.0), two(540, z=1.05), cast=["beto", "e2", "e6"])
    ui(tag(m2 + 0.1, B1[5], "SORRINDO PRA TODOS"))
    sfx((w(5, "cortei"), "ding", 0.5), (m, "ding", 0.5), (m2, "ding", 0.5))

    # ===================================================================== 6. still zero (L6)
    t = B0[6]
    clear(t)
    put("beto", t, 540, expr="sad", **SHRUG)
    cnt(0, t, "beto", 540, 0)
    pulse(0, t, B1[6], 0.5)
    sh(t, B1[6], "praca", cl(540, "beto", 1.5), cl(540, "beto", 1.6), cast=["beto"])
    sfx((t + 0.1, "ui_error", 0.6))

    # ===================================================================== 7. learned guitar, sang in the square, even the pigeons left (L7)
    t = B0[7]
    m = w(7, "até") - 0.1
    clear(t)
    put("beto", t, 540, expr="joy", **GUIT)
    f.effect(t + 0.1, "sparkle", m - t, x=620, y=G - 600, s=0.9)
    sh(t, m, "praca", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    ui(tag(w(7, "violão"), m, "CANTEI NA PRAÇA"))
    put("beto", m, 540, expr="sad", **GUIT)
    cnt(0, m, "beto", 540, 0, s=0.9)
    f.effect(m + 0.1, "speed", B1[7] - m, x=540, y=G - 900, s=1.0)
    sh(m, B1[7], "praca", two(540, z=1.05), two(540, z=1.1), cast=["beto"])
    ui(tag(w(7, "pombos"), B1[7], "ATÉ OS POMBOS FORAM"))
    sfx((t + 0.1, "ding", 0.4), (m + 0.1, "whoosh", 0.6))

    # ===================================================================== 8. one day, in the bread line, my number blinked: 0... 1! (L8)
    t = B0[8]
    t1 = w(8, "um") - 0.1
    clear(t)
    put("beto", t, 540, expr="neutral", **BREAD)
    put("e4", t, 260, expr="neutral")
    put("e7", t, 820, expr="neutral", flip=-1)
    cnt(0, t, "beto", 540, 0)
    sh(t, w(8, "piscou"), "bakery", two(540, z=1.0), two(540, z=1.05), cast=["beto", "e4", "e7"])
    ui(tag(w(8, "fila"), w(8, "piscou"), "FILA DO PÃO"))
    pulse(0, w(8, "piscou"), t1, 1.0)
    P["ct0"].at(t1, 0.3, "back", v=1.0, glow=1.0, s=1.2)
    A["beto"].at(t1, 0.2, "back", expr="shock", jump=0.2)
    A["beto"].at(t1 + 0.3, 0.2, jump=0.0)
    f.effect(t1, "sparkle", B1[8] - t1, x=540, y=G - 760, s=1.2)
    sh(w(8, "piscou"), B1[8], "bakery", cl(540, "beto", 1.3), cl(540, "beto", 1.45), cast=["beto"])
    sfx((w(8, "piscou"), "ui_pop", 0.5), (t1, "ding", 0.8))

    # ===================================================================== 9. someone liked me! one person in the whole town! (L9)
    t = B0[9]
    clear(t)
    put("beto", t, 540, expr="joy", **ARMS_UP)
    cnt(0, t, "beto", 540, 1)
    pulse(0, t, B1[9], 1.0)
    for j in range(int((B1[9] - t) / 0.35)):
        A["beto"].at(t + 0.35 * j, 0.17, jump=0.25 if j % 2 == 0 else 0.0)
    f.effect(t + 0.1, "confetti", B1[9] - t, x=540, y=G - 1200, s=1.2)
    sh(t, B1[9], "bakery", cl(540, "beto", 1.2), cl(540, "beto", 1.3), cast=["beto"])
    ui(tag(w(9, "pessoa"), B1[9], "UMA PESSOA!"))
    sfx((t + 0.1, "laugh_crowd", 0.3), (w(9, "pessoa"), "ding", 0.6))

    # ===================================================================== 10. but who? ran down the street looking at everyone (L10)
    t = B0[10]
    clear(t)
    put("beto", t, -100, expr="worried")
    A["beto"].at(t + 0.05, B1[10] - t - 0.1, "lin", x=1150)
    cnt(0, t, "beto", -100, 1)
    P["ct0"].at(t + 0.05, B1[10] - t - 0.1, "lin", x=1150)
    for n, x in (("e2", 250), ("e6", 820)):
        put(n, t, x, expr="neutral", flip=1 if x < 540 else -1)
    f.effect(t + 0.1, "speed", B1[10] - t, x=540, y=G - 300, s=1.0)
    sh(t, B1[10], "avenida", two(540, z=1.0), two(540, z=1.04), cast=["beto", "e2", "e6"])
    ui(tag(t + 0.1, B1[10], "MAS QUEM?"))
    sfx((t + 0.1, "whoosh", 0.6))

    # ===================================================================== 11. Letícia? She turned her face. No (L11)
    t = B0[11]
    tv = w(11, "virou") - 0.1
    clear(t)
    put("beto", t, 360, expr="love", **PLEAD)
    put("leticia", t, 720, expr="neutral", flip=-1)
    A["leticia"].at(tv, 0.2, flip=1, expr="disgust")
    sh(t, B1[11], "praca", two(540, z=1.15), two(540, z=1.22), cast=["beto", "leticia"])
    ui(tag(t + 0.1, tv, "SERÁ A LETÍCIA?"))
    ui(pow_(w(11, "não"), B1[11], "NÃO ERA!"))
    sfx((tv, "ui_error", 0.5))

    # ===================================================================== 12. Raissa? Went by on her bike, didn't see me. No (L12)
    t = B0[12]
    clear(t)
    put("beto", t, 300, expr="love", **PLEAD)
    P["moto"].at(t, 0, x=1250, y=G, s=1.0, flip=-1, col=0xE03131, ph=0.0)
    P["moto"].at(t + 0.1, B1[12] - t - 0.2, "lin", x=-300, ph=8.0)
    put("raissa", t, 1250 + 110, y=G - 105, expr="smug", flip=-1)
    A["raissa"].at(t + 0.1, B1[12] - t - 0.2, "lin", x=-300 + 110)
    A["beto"].at(w(12, "nem"), 0.2, expr="sad")
    sh(t, B1[12], "avenida", two(540, z=1.0), two(540, z=1.04), cast=["beto", "raissa"])
    ui(tag(t + 0.1, w(12, "nem"), "A RAISSA?"))
    ui(pow_(w(12, "também"), B1[12], "TAMBÉM NÃO!"))
    sfx((t + 0.1, "whoosh", 0.7))

    # ===================================================================== 13. the closer I got to someone, the more it shone (L13)
    t = B0[13]
    clear(t)
    put("beto", t, 200, expr="worried")
    A["beto"].at(t + 0.3, B1[13] - t - 0.5, "ease", x=640)
    cnt(0, t, "beto", 200, 1)
    P["ct0"].at(t + 0.3, B1[13] - t - 0.5, "ease", x=640)
    pulse(0, w(13, "mais"), B1[13], 1.0)
    f.effect(w(13, "brilhava"), "shine", B1[13] - w(13, "brilhava"), x=640, y=G - 760, s=1.2)
    sh(t, B1[13], "avenida", two(440, z=1.0), two(540, z=1.08), cast=["beto"])
    ui(tag(w(13, "perto"), B1[13], "MAIS PERTO, MAIS BRILHO"))
    sfx((w(13, "brilhava"), "ding", 0.6))

    # ===================================================================== 14. followed the light: school, bakery, square (L14)
    t = B0[14]
    a1 = w(14, "escola") - 0.1
    a2 = w(14, "padaria") - 0.1
    a3 = w(14, 9) - 0.1
    clear(t)
    for t0, t1_, scene in ((t, a2, "escola"), (a2, a3, "bakery"), (a3, B1[14], "praca")):
        put("beto", t0, -100, expr="worried")
        A["beto"].at(t0 + 0.05, t1_ - t0 - 0.1, "lin", x=1150)
        cnt(0, t0, "beto", -100, 1)
        P["ct0"].at(t0 + 0.05, t1_ - t0 - 0.1, "lin", x=1150)
        pulse(0, t0, t1_, 0.8)
        sh(t0, t1_, scene, two(540, z=1.0), two(540, z=1.04), cast=["beto"])
    ui(tag(a1, a2, "ESCOLA"), tag(a2, a3, "PADARIA"), tag(a3, B1[14], "PRAÇA"))
    sfx((a1, "whoosh", 0.5), (a2, "whoosh", 0.5), (a3, "whoosh", 0.5))

    # ===================================================================== 15. it shone brighter than ever... at Alfredo's house (L15)
    t = B0[15]
    ta = w(15, "frente") - 0.1
    clear(t)
    put("beto", t, 540, expr="shock")
    cnt(0, t, "beto", 540, 1)
    pulse(0, t, B1[15], 1.0)
    f.effect(t + 0.1, "shine", B1[15] - t, x=540, y=G - 760, s=1.5)
    sh(t, ta, "bairro", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    put("beto", ta, 300, expr="shock")
    cnt(0, ta, "beto", 300, 1)
    pulse(0, ta, B1[15], 1.0)
    P["door"].at(ta, 0, x=720, y=G, s=1.0, lock=0.0, open=0.0, knock=0.0)
    sh(ta, B1[15], "house_simple", two(520, z=1.05), two(520, z=1.1), cast=["beto"])
    ui(tag(w(15, "casa"), B1[15], "CASA DO ALFREDO?!"))
    sfx((ta, "boom", 0.6))

    # ===================================================================== 16. the door opened: Bruna, his sister, red with shame (L16)
    t = B0[16]
    tb = w(16, "bruna") - 0.1
    clear(t)
    P["door"].at(t, 0, x=720, y=G, s=1.0, lock=0.0, open=0.0)
    P["door"].at(w(16, "abriu"), 0.4, "out", open=1.0)
    put("beto", t, 300, expr="shock")
    cnt(0, t, "beto", 300, 1)
    put("bruna", tb, 720, expr="worried", flip=-1, z=-10)
    f.effect(tb, "hearts", B1[16] - tb, x=720, y=G - 750, s=0.9)
    sh(t, B1[16], "house_simple", two(520, z=1.05), two(560, z=1.15), cast=["beto", "bruna"])
    lab(0, tb, "BRUNA", 720, n="bruna")
    ui(tag(w(16, "vergonha"), B1[16], "VERMELHA DE VERGONHA"))
    sfx((w(16, "abriu"), "door_open", 0.6), (tb, "ding", 0.5))

    # ===================================================================== 17. "It was me, Beto. Since the first day of school" (L17)
    t = B0[17]
    clear(t)
    put("bruna", t, 540, expr="love")
    f.effect(t + 0.1, "hearts", B1[17] - t, x=540, y=G - 750, s=1.0)
    sh(t, B1[17], "house_simple", cl(540, "bruna", 1.4), cl(540, "bruna", 1.55), cast=["bruna"])
    bub("berau", w(17, 3), B1[17], 540, 560)
    ui(tag(w(17, "desde"), B1[17], "DESDE O PRIMEIRO DIA"))
    sfx((w(17, 3), "ui_pop", 0.5))

    # ===================================================================== 18. her number? Also one. Just one. Me (L18)
    t = B0[18]
    clear(t)
    put("beto", t, 360, expr="love")
    put("bruna", t, 700, expr="love", flip=-1)
    cnt(0, t, "beto", 360, 1)
    cnt(1, t, "bruna", 700, 0)
    P["ct1"].at(w(18, "um"), 0.3, "back", v=1.0)
    pulse(0, w(18, "um"), B1[18], 1.0)
    pulse(1, w(18, "um"), B1[18], 1.0)
    f.effect(w(18, "eu"), "hearts", B1[18] - w(18, "eu"), x=530, y=G - 900, s=1.2)
    sh(t, B1[18], "house_simple", two(530, z=1.15), two(530, z=1.22), cast=["beto", "bruna"])
    ui(pow_(w(18, "eu"), B1[18], "UM SÓ: EU!"))
    sfx((w(18, "um"), "ding", 0.7))

    # ===================================================================== 19. right then, Alfredo's number fell from 112 to zero (L19)
    t = B0[19]
    tz = w(19, "zero") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    cnt(0, t, "alfredo", 540, 112)
    P["ct0"].at(w(19, "caiu"), tz - w(19, "caiu") + 0.2, "lin", v=0.0)
    A["alfredo"].at(tz, 0.2, expr="cry", **SHRUG)
    f.shake(tz, 0.4, 14)
    sh(t, B1[19], "house_simple", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.5), cast=["alfredo"])
    sfx((w(19, "caiu"), "whoosh", 0.5), (tz, "ui_error", 0.7))

    # ===================================================================== 20. because nobody likes a show-off (L20)
    t = B0[20]
    clear(t)
    put("alfredo", t, 540, expr="cry", **SHRUG)
    cnt(0, t, "alfredo", 540, 0)
    for n, x in (("e1", 200), ("e4", 880)):
        put(n, t, x, expr="joy", flip=1 if x < 540 else -1, **POINT)
    sh(t, B1[20], "avenida", two(540, z=1.0), two(540, z=1.05), cast=["alfredo", "e1", "e4"])
    ui(tag(t + 0.1, B1[20], "NINGUÉM GOSTA DE EXIBIDO"))
    sfx((t + 0.1, "laugh_crowd", 0.5))

    # ===================================================================== 21. and your number? comment! (L21)
    t = B0[21]
    clear(t)
    put("beto", t, 360, expr="joy", **POINT)
    put("bruna", t, 700, expr="joy", flip=-1)
    cnt(0, t, "beto", 360, 1)
    cnt(1, t, "bruna", 700, 1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(530, z=1.1), push(two(530, z=1.1), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "E O SEU NÚMERO?"))
    sfx((w(21, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUAL SEU NÚMERO?")))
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
