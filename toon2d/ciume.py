"""'Ciúme verde', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice ciume && python -m toon2d.beto_voice ciume      word timings
python -m toon2d.ciume --check                                            check_*.jpg
python -m toon2d.ciume                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "ciume")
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
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "leticia_v1", "leticia_v2", "leticia_v3", "leticia_glow", "alfredo_v", "alfredo_r", "alfredo_a", "beto_careca", "alfredo_careca", "alfredo_bone", "alfredo_fio", "leticia_torta", "e3_v", "professora_v", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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

    bal("bbomdia", "BOM DIA!")
    bal("bama", "VOCÊ NÃO ME AMA?!")
    bal("bbruna", "EU TÔ CONVERSANDO COM A BRUNA.")
    RULES = []
    PHONE = dict(hold=BZ.celular, **HOLD)
    FLOW = dict(hold=BZ.buque, **HOLD)
    BOOK = dict(hold=PB.pao, **HOLD)
    CROSS = dict(armL=60, elbL=-120, armR=60, elbR=-120)

    def green(old, new, t, x, **kw):
        gone(old, t)
        put(new, t, x, **kw)
        f.effect(t, "burst", 0.5, x=x, y=G - 520, s=0.8)

    # ===================================================================== 0. hook: jealousy turns you green, for real (L0)
    t = B0[0]
    tv = w(0, "verde") - 0.1
    clear(t)
    put("leticia", t, 700, expr="angry", flip=-1, **CROSS)
    put("beto", t, 360, expr="happy")
    put("e6", t, 120, expr="joy", **POINT)
    green("leticia", "leticia_v3", tv, 700, expr="angry", flip=-1, **CROSS)
    f.shake(tv, 0.4, 14)
    sh(t, B1[0], "praca", two(480, z=1.05), two(480, z=1.12), cast=["leticia", "leticia_v3", "beto", "e6"])
    RULES.append(rule(0.05, B1[0], "CIÚME DEIXA VERDE"))
    ui(tag(w(0, 8), B1[0], "VERDE DE VERDADE!"))
    sfx((0.1, "ui_pop", 0.5), (tv, "boom", 0.7))

    # ===================================================================== 1. neighbour green over a car; teacher green over flowers (L1)
    t = B0[1]
    m = w(1, 12) - 0.1
    clear(t)
    P["carro"].at(t, 0, x=760, y=G, s=1.0)
    put("e3", t, 330, expr="angry")
    sh(t, m, "bairro", two(540, z=1.05), two(540, z=1.1), cast=["e3", "e3_v"])
    ui(tag(w(1, "vizinho"), m, "O VIZINHO E O CARRO"))
    green("e3", "e3_v", w(1, 3), 330, expr="angry")
    clear(m)
    put("professora", m, 380, expr="angry", **CROSS)
    put("diretora", m, 720, expr="joy", flip=-1, **FLOW)
    green("professora", "professora_v", w(1, "flor") - 0.3, 380, expr="angry", **CROSS)
    sh(m, B1[1], "classroom", two(540, z=1.1), two(540, z=1.16), cast=["professora", "professora_v", "diretora"])
    ui(tag(w(1, "flor"), B1[1], "A PROFESSORA E A FLOR"))
    sfx((w(1, 3), "ui_pop", 0.5), (m + 0.1, "ui_pop", 0.5))

    # ===================================================================== 2. me Beto; my girlfriend Letícia: the most jealous in town (L2)
    t = B0[2]
    m = w(2, 4) - 0.1
    clear(t)
    put("beto", t, 540, expr="happy", **FISTS)
    sh(t, m, "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    lab(0, w(2, "beto"), "BETO", 540)
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 360, expr="love")
    put("leticia", m, 700, expr="smug", flip=-1, **CROSS)
    f.effect(m + 0.1, "hearts", B1[2] - m, x=520, y=G - 700, s=1.0)
    sh(m, B1[2], "sala_casa", two(530, z=1.15), two(530, z=1.22), cast=["beto", "leticia"])
    lab(1, w(2, "letícia"), "LETÍCIA", 700, n="leticia")
    ui(tag(w(2, "ciumenta"), B1[2], "A MAIS CIUMENTA"))
    sfx((m + 0.1, "ding", 0.5))

    # ===================================================================== 3. "good morning" to the baker lady -> light green (L3)
    t = B0[3]
    tv = w(3, "verde") - 0.1
    clear(t)
    put("beto", t, 330, expr="happy", **POINT)
    put("e2", t, 700, expr="happy", flip=-1)
    sh(t, tv, "bakery", two(520, z=1.1), two(520, z=1.15), cast=["beto", "e2"])
    bub("bbomdia", w(3, 3), tv, 340, 600)
    ui(tag(w(3, "padeira"), tv, "PRA PADEIRA"))
    put("leticia_v1", tv, 540, expr="angry", **CROSS)
    f.effect(tv, "burst", 0.5, x=540, y=G - 520, s=0.8)
    sh(tv, B1[3], "bakery", cl(540, "leticia", 1.35), cl(540, "leticia", 1.45), cast=["leticia_v1"])
    ui(pow_(tv + 0.1, B1[3], "VERDE CLARINHO"))
    sfx((w(3, 3), "ui_pop", 0.5), (tv, "zap", 0.5))

    # ===================================================================== 4. I like someone's photo -> lime green (L4)
    t = B0[4]
    tv = w(4, "verde") - 0.1
    clear(t)
    put("beto", t, 540, expr="happy", **PHONE)
    sh(t, tv, "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(BZ.chat(t + 0.1, tv, "FOTO", [("Curtiu sua foto", w(4, "curto"), 0)]))
    put("leticia_v2", tv, 540, expr="angry", **CROSS)
    f.effect(tv, "burst", 0.5, x=540, y=G - 520, s=0.8)
    sh(tv, B1[4], "sala_casa", cl(540, "leticia", 1.35), cl(540, "leticia", 1.45), cast=["leticia_v2"])
    ui(pow_(tv + 0.1, B1[4], "VERDE LIMÃO"))
    sfx((w(4, "curto"), "ui_pop", 0.5), (tv, "zap", 0.6))

    # ===================================================================== 5. a girl smiles at me in the street -> dark green, like lettuce (L5)
    t = B0[5]
    tv = w(5, 9) - 0.1
    clear(t)
    put("beto", t, 330, expr="worried")
    put("e6", t, 720, expr="love", flip=-1)
    sh(t, tv, "avenida", two(520, z=1.1), two(520, z=1.15), cast=["beto", "e6"])
    ui(tag(w(5, "sorri"), tv, "UMA MENINA SORRIU"))
    put("leticia_v3", tv, 540, expr="angry", **FISTS)
    f.effect(tv, "burst", 0.5, x=540, y=G - 520, s=0.9)
    f.shake(tv, 0.4, 14)
    sh(tv, B1[5], "avenida", cl(540, "leticia", 1.35), cl(540, "leticia", 1.5), cast=["leticia_v3"])
    ui(pow_(w(5, "alface"), B1[5], "IGUAL ALFACE!"))
    sfx((tv, "boom", 0.6))

    # ===================================================================== 6. so green that a caterpillar tried to bite her arm (L6)
    t = B0[6]
    tl = w(6, "lagarta") - 0.1
    clear(t)
    put("leticia_v3", t, 540, expr="angry", **CROSS)
    P["lagarta"].at(t, 0, x=180, y=G, s=1.4, ph=0.0)
    P["lagarta"].at(t + 0.1, B1[6] - t - 0.6, "lin", x=430, ph=8.0)
    A["leticia_v3"].at(w(6, "morder"), 0.2, "back", jump=0.3, expr="scream", **ARMS_UP)
    A["leticia_v3"].at(w(6, "morder") + 0.3, 0.2, jump=0.0)
    sh(t, B1[6], "garden", two(480, z=1.15), two(480, z=1.22), cast=["leticia_v3"])
    ui(tag(tl, B1[6], "UMA LAGARTA!"))
    sfx((w(6, "morder"), "boom", 0.5), (w(6, "morder") + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 7. but I never turned green; I thought I trusted her (L7)
    t = B0[7]
    m = w(7, 13) - 0.1
    clear(t)
    put("beto", t, 540, expr="neutral", **SHRUG)
    sh(t, m, "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(w(7, "nunca"), m, "EU NUNCA FIQUEI VERDE"))
    put("beto", m, 360, expr="love")
    put("leticia", m, 700, expr="happy", flip=-1)
    f.effect(m + 0.1, "hearts", B1[7] - m, x=520, y=G - 700, s=1.0)
    sh(m, B1[7], "sala_casa", two(530, z=1.15), two(530, z=1.22), cast=["beto", "leticia"])
    ui(tag(w(7, "confiava"), B1[7], "EU CONFIAVA NELA"))
    sfx((w(7, "nunca"), "ui_pop", 0.5))

    # ===================================================================== 8. till Alfredo started showing up at hers, to "study maths" (L8)
    t = B0[8]
    m = w(8, 12) - 0.1
    clear(t)
    P["door"].at(t, 0, x=760, y=G, s=1.0, lock=0.0, open=0.0)
    P["door"].at(t + 0.2, 0.3, "out", open=1.0)
    put("alfredo", t, 1100, expr="smug", flip=-1)
    A["alfredo"].at(t + 0.4, m - t - 0.6, "ease", x=500)
    sh(t, m, "house_simple", two(600, z=1.05), two(600, z=1.1), cast=["alfredo"])
    ui(tag(w(8, "toda"), m, "TODA HORA"))
    put("alfredo", m, 360, expr="smug", **POINT)
    put("leticia", m, 700, expr="happy", flip=-1)
    sh(m, B1[8], "sala_casa", two(530, z=1.15), two(530, z=1.22), cast=["alfredo", "leticia"])
    ui(tag(m + 0.1, B1[8], "ESTUDAR MATEMÁTICA"))
    sfx((t + 0.2, "door_open", 0.6), (m + 0.1, "ui_pop", 0.4))

    # ===================================================================== 9. Alfredo never studied anything in his life (L9)
    t = B0[9]
    clear(t)
    put("alfredo", t, 540, expr="smug", **SHRUG)
    f.effect(t + 0.1, "quest", B1[9] - t, x=540, y=G - 900, s=1.0)
    sh(t, B1[9], "sala_casa", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.5), cast=["alfredo"])
    ui(tag(t + 0.1, B1[9], "NUNCA ESTUDOU NADA"))
    sfx((t + 0.1, "laugh_crowd", 0.3))

    # ===================================================================== 10. but I stayed normal: normal skin, nothing green (L10)
    t = B0[10]
    clear(t)
    put("beto", t, 540, expr="smug", **FISTS)
    sh(t, B1[10], "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(w(10, "normal"), B1[10], "NADA VERDE"))
    sfx((w(10, "normal"), "ding", 0.4))

    # ===================================================================== 11. contest: whoever goes longest without jealousy wins a car (L11)
    t = B0[11]
    m = w(11, "ganhava") - 0.1
    clear(t)
    for n, x in (("e1", 140), ("e3", 380), ("beto", 620), ("e5", 880)):
        put(n, t, x, s=0.9, expr="happy", flip=1 if x < 540 else -1)
    sh(t, m, "praca", two(510, z=0.95), two(510, z=1.0), cast=["e1", "e3", "beto", "e5"])
    ui(tag(w(11, "concurso"), m, "CONCURSO: SEM CIÚME"))
    P["carro"].at(m, 0, x=540, y=G, s=1.4)
    f.effect(m, "sparkle", B1[11] - m, x=540, y=G - 300, s=1.3)
    sh(m, B1[11], "praca", (540, G - 260, 1.4), (540, G - 260, 1.5), cast=[])
    ui(pow_(m + 0.1, B1[11], "CARRO NOVO!"))
    sfx((m, "ding", 0.7))

    # ===================================================================== 12. I was the last one left. Not green. I won! (L12)
    t = B0[12]
    tg_ = w(12, "ganhei") - 0.1
    clear(t)
    put("beto", t, 540, expr="smug")
    for n, x in (("e1", 160), ("e3", 920)):
        put(n, t, x, s=0.9, expr="angry", flip=1 if x < 540 else -1)
    gone("e1", t)
    put("leticia_v2", t, 160, s=0.9, expr="angry")
    sh(t, tg_, "praca", two(540, z=1.0), two(540, z=1.05), cast=["beto", "leticia_v2", "e3"])
    ui(tag(w(12, "último"), tg_, "O ÚLTIMO QUE SOBROU"))
    put("beto", tg_, 400, expr="joy", **ARMS_UP)
    P["carro"].at(tg_, 0, x=760, y=G, s=1.1)
    f.effect(tg_, "confetti", B1[12] - tg_, x=540, y=G - 1100, s=1.2)
    sh(tg_, B1[12], "praca", two(560, z=1.05), two(560, z=1.1), cast=["beto"])
    ui(pow_(tg_ + 0.05, B1[12], "GANHEI!"))
    sfx((tg_, "ding", 0.8), (tg_ + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 13. Letícia dark green: "how are you not jealous? don't you love me?" (L13)
    t = B0[13]
    clear(t)
    put("leticia_v3", t, 540, expr="angry", **FISTS)
    f.shake(w(13, "ama"), 0.4, 12)
    sh(t, B1[13], "praca", cl(540, "leticia", 1.35), cl(540, "leticia", 1.5), cast=["leticia_v3"])
    bub("bama", w(13, 12), B1[13], 540, 560)
    ui(tag(w(13, 4), w(13, 12), "COMO VOCÊ NÃO SENTE CIÚME?"))
    sfx((w(13, 12), "ui_pop", 0.5))

    # ===================================================================== 14. I thought, and told her the truth (L14)
    t = B0[14]
    clear(t)
    put("beto", t, 540, expr="neutral")
    f.effect(t + 0.1, "quest", B1[14] - t, x=540, y=G - 900, s=0.9)
    sh(t, B1[14], "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(w(14, "verdade"), B1[14], "A VERDADE"))
    sfx((w(14, "verdade"), "ui_pop", 0.4))

    # ===================================================================== 15. "I'm not green because, when you're with Alfredo... I'm with Bruna" (L15)
    t = B0[15]
    tb = w(15, "bruna") - 0.1
    clear(t)
    put("beto", t, 540, expr="smug", **PHONE)
    sh(t, tb, "praca", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    ui(tag(w(15, "alfredo"), tb, "QUANDO VOCÊ TÁ COM O ALFREDO..."))
    put("beto", tb, 360, expr="love")
    put("bruna", tb, 700, expr="love", flip=-1)
    f.effect(tb, "hearts", B1[15] - tb, x=520, y=G - 700, s=1.0)
    sh(tb, B1[15], "praca", two(530, z=1.15), two(530, z=1.22), cast=["beto", "bruna"])
    lab(0, tb, "BRUNA", 700, n="bruna")
    sfx((tb, "ding", 0.6))

    # ===================================================================== 16. Letícia got so green she glowed in the dark (L16)
    t = B0[16]
    tg_ = w(16, "brilhou") - 0.1
    clear(t)
    put("leticia_v3", t, 540, expr="scream", **ARMS_UP)
    sh(t, tg_, "praca", cl(540, "leticia", 1.35), cl(540, "leticia", 1.45), cast=["leticia_v3"])
    put("leticia_glow", tg_, 540, expr="scream", **ARMS_UP)
    f.effect(tg_, "shine", B1[16] - tg_, x=540, y=G - 500, s=1.8)
    sh(tg_, B1[16], "praca_noite", cl(540, "leticia", 1.35), cl(540, "leticia", 1.5), cast=["leticia_glow"])
    ui(pow_(tg_ + 0.05, B1[16], "BRILHOU NO ESCURO!"))
    sfx((tg_, "zap", 0.7))

    # ===================================================================== 17. Alfredo found out: green, purple and yellow at once (L17)
    t = B0[17]
    tc = w(17, 13) - 0.1
    clear(t)
    put("alfredo", t, 540, expr="shock")
    sh(t, tc, "avenida", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.45), cast=["alfredo"])
    ui(tag(w(17, "irmã"), tc, "COM A IRMÃ DELE!"))
    looks_ = ["alfredo_v", "alfredo_r", "alfredo_a"]
    j = 0
    tt = tc
    while tt < B1[17]:
        n = looks_[j % 3]
        for o in looks_:
            gone(o, tt)
        put(n, tt, 540, expr="angry", **FISTS)
        tt += 0.35
        j += 1
    sh(tc, B1[17], "avenida", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.5), cast=looks_)
    sfx((tc, "zap", 0.5))

    # ===================================================================== 18. like a broken traffic light (L18)
    t = B0[18]
    clear(t)
    j = 0
    tt = t
    while tt < B1[18]:
        n = looks_[j % 3]
        for o in looks_:
            gone(o, tt)
        put(n, tt, 540, expr="cry", **ARMS_UP)
        tt += 0.25
        j += 1
    f.shake(t, 0.5, 10)
    sh(t, B1[18], "avenida", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.45), cast=looks_)
    ui(pow_(w(18, "semáforo"), B1[18], "SEMÁFORO QUEBRADO!"))
    sfx((t + 0.1, "laugh_crowd", 0.5))

    # ===================================================================== 19. and me? off in the new car with Bruna, not green at all (L19)
    t = B0[19]
    clear(t)
    P["carro"].at(t, 0, x=150, y=G, s=1.3)
    P["carro"].at(t + 0.1, B1[19] - t - 0.3, "ease", x=560)
    put("beto", t, 20, y=G - 140, s=0.8, expr="joy", z=-80)
    A["beto"].at(t + 0.1, B1[19] - t - 0.3, "ease", x=430)
    put("bruna", t, 260, y=G - 140, s=0.8, expr="joy", z=-80)
    A["bruna"].at(t + 0.1, B1[19] - t - 0.3, "ease", x=670)
    f.effect(t + 0.2, "hearts", B1[19] - t, x=560, y=G - 700, s=1.0)
    sh(t, B1[19], "avenida", two(540, z=1.05), two(540, z=1.1), cast=["beto", "bruna"])
    ui(tag(w(19, "passear"), B1[19], "NEM UM POUQUINHO VERDE"))
    sfx((t + 0.1, "whoosh", 0.6))

    # ===================================================================== 20. what colour do you turn when jealous? comment! (L20)
    t = B0[20]
    clear(t)
    put("beto", t, 360, expr="joy", **POINT)
    put("bruna", t, 700, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1250, s=1.2)
    sh(t, END, "praca", two(530, z=1.15), push(two(530, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "DE QUE COR VOCÊ FICA?"))
    sfx((w(20, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUAL SUA COR?")))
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
