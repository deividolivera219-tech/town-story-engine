"""'Moscas', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice moscas && python -m toon2d.beto_voice moscas      word timings
python -m toon2d.moscas --check                                            check_*.jpg
python -m toon2d.moscas                                                    out.mp4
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
from . import cinco_art as CI
from . import alfredo_art as AL2
from . import monstro as MO2
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "moscas")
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
    CI.looks(LOOKS)
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "leticia_v1", "leticia_v2", "leticia_v3", "leticia_glow", "alfredo_v", "alfredo_r", "alfredo_a", "beto_careca", "alfredo_careca", "alfredo_bone", "alfredo_fio", "leticia_torta", "e3_v", "professora_v", "alfredo_gorro", "alfredo_pirata", "alfredo_peruca", "empresario_careca", "e8_cabelao", "bombeiro", "juiz", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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
        bat0=f.prop("bat0", CI.bateria, x=-3000, y=G, s=1.0, v=100.0, a=1.0, blink=0.0, z=970),
        bat1=f.prop("bat1", CI.bateria, x=-3000, y=G, s=1.0, v=100.0, a=1.0, blink=0.0, z=970),
        bat2=f.prop("bat2", CI.bateria, x=-3000, y=G, s=1.0, v=100.0, a=1.0, blink=0.0, z=970),
        nuv0=f.prop("nuv0", CI.nuvem, x=-3000, y=G, s=1.0, dark=0.0, rain=1.0, ph=0.0, thunder=0.0, z=960),
        nuv1=f.prop("nuv1", CI.nuvem, x=-3000, y=G, s=1.0, dark=0.0, rain=1.0, ph=0.0, thunder=0.0, z=960),
        sol0=f.prop("sol0", CI.sol, x=-3000, y=G, s=1.0, ph=0.0, z=960),
        arco=f.prop("arco", CI.arco, x=-3000, y=G, s=1.0, a=1.0, z=-900),
        mos0=f.prop("mos0", CI.moscas, x=-3000, y=G, s=1.0, n=0.0, ph=0.0, r=160.0, fl=0.0, z=975),
        mos1=f.prop("mos1", CI.moscas, x=-3000, y=G, s=1.0, n=0.0, ph=0.0, r=160.0, fl=0.0, z=975),
        cor0=f.prop("cor0", CI.coracao, x=-3000, y=G, s=1.0, cracks=0.0, pedra=0.0, glow=0.0, fita=0.0, z=962),
        cor1=f.prop("cor1", CI.coracao, x=-3000, y=G, s=1.0, cracks=0.0, pedra=0.0, glow=0.0, fita=0.0, z=962),
        cor2=f.prop("cor2", CI.coracao, x=-3000, y=G, s=1.0, cracks=0.0, pedra=0.0, glow=0.0, fita=0.0, z=962),
        lin0=f.prop("lin0", CI.lingua, x=-3000, y=G, s=1.0, L=0.0, ph=0.0, flip=1.0, drop=0.0, z=962),
        lin1=f.prop("lin1", CI.lingua, x=-3000, y=G, s=1.0, L=0.0, ph=0.0, flip=1.0, drop=0.0, z=962),
        medal=f.prop("medal", CI.medalha, x=-3000, y=G, s=1.0, z=963),
        poste=f.prop("poste", CI.poste, x=-3000, y=G, s=1.0, on=1.0, z=-90),
        cart=f.prop("cart", CI.cartolina, x=-3000, y=G, s=1.0, rot=0.0, z=150),
        boia=f.prop("boia", CI.boia, x=-3000, y=G, s=1.0, z=963),
        plast=f.prop("plast", CI.plastico, x=-3000, y=G, s=1.0, a=1.0, z=963),
        grill=f.prop("grill", CI.churrasqueira, x=-3000, y=G, s=1.0, fogo=0.0, ph=0.0, z=100),
        bus=f.prop("bus", AL2.onibus, x=-3000, y=G, s=1.0, tilt=0.0, z=-70),
        pol=f.prop("pol", MO2.carro_pol, x=-3000, y=G, s=1.0, flip=1, siren=0.0, z=200),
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

    bal("mbraco", "ALFREDO, LEVANTA O BRAÇO.")
    RULES = []
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)
    for k in ("mos0", "mos1"):
        P[k].at(0, 0, ph=0.0)
        P[k].at(0.01, END, "lin", ph=END * 1.0)

    def mos(t, n, x, cnt, s=1.0, y=G, r=200.0, k=0, d=0.0):
        P["mos%d" % k].at(t, d, x=x, y=y - 470 * H[n] * s, s=s, n=float(cnt), r=r, fl=0.0)

    def zule(t, x, y, d=0.0):
        P["mos1"].at(t, d, x=x, y=y, s=6.0, n=1.0, r=4.0, fl=0.0)

    # ===================================================================== 0. hook: each day without a bath, a fly appears (L0)
    t = B0[0]
    clear(t)
    put("e4", t, 540, expr="neutral")
    mos(t, "e4", 540, 0, r=180)
    for i, wd in enumerate((3, 9, 12)):
        P["mos0"].at(w(0, wd), 0.1, n=float(i + 1) * 2)
        ui(tag(w(0, wd), w(0, wd) + 1.2 if i < 2 else B1[0], "DIA %d SEM BANHO" % (i + 1)))
    A["e4"].at(w(0, 12), 0.2, expr="worried")
    sh(t, B1[0], "bairro", cl(540, "e4", 1.2), cl(540, "e4", 1.4), cast=["e4"])
    RULES.append(rule(0.05, B1[0], "SEM BANHO = 1 MOSCA"))
    sfx((w(0, 3), "ui_pop", 0.4), (w(0, 9), "ui_pop", 0.5), (w(0, 12), "ui_pop", 0.6))

    # ===================================================================== 1. lunch lady: two. PE teacher: fifteen. Nobody knows why (L1)
    t = B0[1]
    m = w(1, 6) - 0.1
    clear(t)
    put("senhora", t, 540, expr="happy")
    mos(t, "senhora", 540, 2, r=150)
    sh(t, m, "kitchen", cl(540, "senhora", 1.3), cl(540, "senhora", 1.4), cast=["senhora"])
    ui(tag(w(1, "cantina"), m, "TIA DA CANTINA: 2"))
    put("e8", m, 540, expr="proud", **FISTS)
    mos(m, "e8", 540, 15, r=220)
    f.effect(w(1, 13), "quest", B1[1] - w(1, 13), x=760, y=G - 1050, s=0.8)
    sh(m, B1[1], "gym", cl(540, "e8", 1.25), cl(540, "e8", 1.35), cast=["e8"])
    ui(tag(w(1, "educação"), B1[1], "PROF. DE ED. FÍSICA: 15"))
    sfx((w(1, "duas"), "ui_pop", 0.4), (w(1, "quinze"), "ui_pop", 0.6))

    # ===================================================================== 2. me, Beto: I shower every day. Zero flies. Smelling nice (L2)
    t = B0[2]
    m = w(2, 10) - 0.1
    clear(t)
    put("beto", t, 540, expr="happy")
    f.effect(t + 0.2, "sparkle", m - t, x=540, y=G - 700, s=1.0)
    sh(t, m, "bathroom", cl(540, "beto", 1.25), cl(540, "beto", 1.35), cast=["beto"])
    lab(0, w(2, "beto"), "BETO", 540)
    ui(tag(w(2, "banho"), m, "BANHO TODO DIA"))
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 540, expr="proud", **FISTS)
    f.effect(m, "shine", B1[2] - m, x=540, y=G - 600, s=1.6)
    sh(m, B1[2], "bairro", cl(540, "beto", 1.3), cl(540, "beto", 1.45), cast=["beto"])
    ui(pow_(w(2, "zero"), B1[2], "0 MOSCAS"))
    sfx((w(2, "zero"), "ding", 0.7))

    # ===================================================================== 3. Alfredo has 230 flies. He says it's "style" (L3)
    t = B0[3]
    m = w(3, 8) - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    mos(t, "alfredo", 540, 90, r=330)
    sh(t, m, "bairro", cl(540, "alfredo", 1.1), cl(540, "alfredo", 1.2), cast=["alfredo"])
    lab(1, w(3, "alfredo"), "ALFREDO", 540, n="alfredo")
    ui(tag(w(3, "duzentas"), m, "230 MOSCAS"))
    ROT[1].at(m, 0, x=-3000)
    put("alfredo", m, 540, expr="smug", **POINT)
    mos(m, "alfredo", 540, 90, r=300)
    sh(m, B1[3], "bairro", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.45), cast=["alfredo"])
    ui(pow_(w(3, 12), B1[3], "ESTILO"))
    sfx((w(3, "duzentas"), "ui_error", 0.5), (w(3, 12), "laugh_crowd", 0.4))

    # ===================================================================== 4. at school it looks like a swarm; the flies even queue (L4)
    t = B0[4]
    m = w(4, 11) - 0.1
    clear(t)
    for n, x in (("e1", 250), ("e3", 830)):
        put(n, t, x, expr="shock", flip=1 if x < 540 else -1)
    P["mos0"].at(t, 0, x=-200, y=G - 600, s=1.0, n=120.0, r=380.0, fl=0.0)
    P["mos0"].at(t + 0.1, m - t - 0.2, "lin", x=540)
    sh(t, m, "escola", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3"])
    ui(pow_(w(4, "enxame"), m, "ENXAME!"))
    put("alfredo", m, 300, expr="smug")
    mos(m, "alfredo", 300, 50, r=220)
    P["mos1"].at(m, 0, x=700, y=G - 500, s=1.0, n=24.0, r=40.0, fl=0.0)
    P["mos1"].at(m + 0.2, 0.5, fl=1.0)
    sh(m, B1[4], "escola", two(500, z=1.05), two(500, z=1.1), cast=["alfredo"])
    ui(tag(w(4, "fila"), B1[4], "ATÉ FAZEM FILA"))
    sfx((t + 0.1, "whoosh", 0.6), (w(4, "fila"), "laugh_crowd", 0.4))

    # ===================================================================== 5. his flies have names; the oldest is Dona Zuleide (L5)
    t = B0[5]
    m = w(5, 6) - 0.1
    clear(t)
    put("alfredo", t, 540, expr="proud", **POINT)
    mos(t, "alfredo", 540, 40, r=260)
    sh(t, m, "escola", cl(540, "alfredo", 1.25), cl(540, "alfredo", 1.35), cast=["alfredo"])
    ui(tag(w(5, "nome"), m, "ELAS TÊM NOME"))
    clear(m)
    zule(m, 540, G - 650)
    P["mos1"].at(m, B1[5] - m, "lin", y=G - 600)
    lab(1, w(5, 11), "DONA ZULEIDE", 540, top=G - 900)
    sh(m, B1[5], "escola", two(540, z=1.0), two(540, z=1.05), cast=[])
    ui(tag(w(5, "velha"), B1[5], "A MAIS VELHA"))
    sfx((w(5, 11), "ding", 0.5))

    # ===================================================================== 6. school trip to the zoo; closed bus; three hours (L6)
    t = B0[6]
    m = w(6, 9) - 0.1
    clear(t)
    P["bus"].at(t, 0, x=600, y=G, s=1.0)
    for n, x in (("e1", 160), ("e3", 330)):
        put(n, t, x, s=0.9, expr="joy", **ARMS_UP)
    sh(t, m, "escola", two(480, z=0.9), two(480, z=0.95), cast=["e1", "e3"])
    ui(tag(w(6, "excursão"), m, "EXCURSÃO PRO ZOOLÓGICO"))
    P["bus"].at(m, 0, x=-3000)
    for n, x in (("e1", 300), ("e3", 780)):
        put(n, m, x, expr="neutral", flip=1 if x < 540 else -1)
    sh(m, B1[6], "onibus_dentro", two(540, z=1.0), two(540, z=1.05), cast=["e1", "e3"])
    ui(tag(w(6, "três"), B1[6], "3 HORAS DE VIAGEM"))
    sfx((t + 0.2, "laugh_crowd", 0.3), (m, "door_open", 0.5))

    # ===================================================================== 7. Alfredo sat next to me; the flies sat on my lap (L7)
    t = B0[7]
    ts = w(7, "sentaram") - 0.2
    clear(t)
    put("beto", t, 380, expr="worried")
    put("alfredo", t, 700, expr="smug", flip=-1)
    mos(t, "alfredo", 700, 60, r=200)
    P["mos0"].at(ts, 0.5, "ease", x=380, y=G - 300, r=110.0)
    A["beto"].at(ts + 0.4, 0.2, expr="shock")
    sh(t, B1[7], "onibus_dentro", two(540, z=1.1), two(540, z=1.15), cast=["beto", "alfredo"])
    ui(tag(w(7, "colo"), B1[7], "NO MEU COLO"))
    sfx((ts, "whoosh", 0.5))

    # ===================================================================== 8. the driver fainted from the smell; the bus stopped mid-road (L8)
    t = B0[8]
    td = w(8, "desmaiou") - 0.1
    m = w(8, 10) - 0.1
    clear(t)
    put("homem", t, 540, expr="worried")
    P["mos0"].at(t, 0, x=760, y=G - 700, s=1.0, n=40.0, r=200.0)
    put("homem", td, 760, **LIE)
    sh(t, m, "onibus_dentro", two(540, z=1.05), two(540, z=1.1), cast=["homem"])
    ui(tag(w(8, "motorista"), m, "O MOTORISTA DESMAIOU"))
    clear(m)
    P["bus"].at(m, 0, x=1300, y=G, s=1.0, tilt=0.0)
    P["bus"].at(m + 0.05, w(8, "parou") - m, "out", x=560)
    sh(m, B1[8], "empty_street", two(540, z=0.9), two(540, z=0.95), cast=[])
    ui(tag(w(8, "parou"), B1[8], "PAROU NA ESTRADA"))
    sfx((td, "boom", 0.6), (w(8, "parou"), "boom", 0.4))

    # ===================================================================== 9. nobody could drive; getting dark; everyone scared (L9)
    t = B0[9]
    m = w(9, 3) - 0.1
    clear(t)
    for n, x in (("e1", 280), ("e3", 800)):
        put(n, t, x, expr="worried", **SHRUG)
    sh(t, m, "onibus_dentro", two(540, z=1.0), two(540, z=1.05), cast=["e1", "e3"])
    ui(tag(w(9, "dirigir"), m, "NINGUÉM SABIA DIRIGIR"))
    P["bus"].at(m, 0, x=600, y=G, s=1.0)
    for n, x in (("e1", 160), ("e3", 330)):
        put(n, m, x, s=0.9, expr="cry")
    sh(m, B1[9], "street_dusk", two(480, z=0.9), two(480, z=0.95), cast=["e1", "e3"])
    ui(tag(w(9, "escurecendo"), B1[9], "TAVA ESCURECENDO"))
    sfx((m, "ui_error", 0.5))

    # ===================================================================== 10. then I had an idea; I looked at Alfredo's 230 flies (L10)
    t = B0[10]
    m = w(10, 5) - 0.1
    clear(t)
    put("beto", t, 540, expr="shock", **POINT)
    f.effect(w(10, "ideia"), "shine", m - w(10, "ideia") + 0.3, x=540, y=G - 1000, s=1.0)
    sh(t, m, "onibus_dentro", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    ui(tag(w(10, "ideia"), m, "UMA IDEIA"))
    put("alfredo", m, 540, expr="neutral")
    mos(m, "alfredo", 540, 90, r=300)
    sh(m, B1[10], "onibus_dentro", cl(540, "alfredo", 1.15), cl(540, "alfredo", 1.3), cast=["alfredo"])
    ui(tag(w(10, 10), B1[10], "230 MOSCAS"))
    sfx((w(10, "ideia"), "ding", 0.7))

    # ===================================================================== 11. "Alfredo, raise your arm." (L11)
    t = B0[11]
    clear(t)
    put("beto", t, 380, expr="proud", **POINT)
    put("alfredo", t, 720, expr="shock", flip=-1)
    mos(t, "alfredo", 720, 60, r=200)
    sh(t, B1[11], "onibus_dentro", two(540, z=1.1), two(540, z=1.15), cast=["beto", "alfredo"])
    bub("mbraco", w(11, 2), B1[11], 400, 520)
    sfx((w(11, 2), "ui_pop", 0.5))

    # ===================================================================== 12. he raised it; the smell came out; flies flew up into an arrow (L12)
    t = B0[12]
    m = w(12, 5) - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug")
    A["alfredo"].at(w(12, 1) - 0.1, 0.2, **ARMS_UP)
    mos(t, "alfredo", 540, 90, r=280)
    f.effect(w(12, 3), "sweat", m - w(12, 3) + 0.2, x=640, y=G - 800, s=1.2)
    sh(t, m, "onibus_dentro", cl(540, "alfredo", 1.2), cl(540, "alfredo", 1.3), cast=["alfredo"])
    ui(tag(w(12, "cheiro"), m, "O CHEIRO SAIU"))
    put("alfredo", m, 540, s=0.7, expr="smug", **ARMS_UP)
    P["bus"].at(m, 0, x=560, y=G, s=0.7)
    A["alfredo"].at(m, 0, z=-80)
    P["mos0"].at(m, 0, x=540, y=G - 400, s=1.0, n=120.0, r=200.0, fl=0.0)
    P["mos0"].at(w(12, "voaram"), 0.8, "ease", y=G - 950, s=0.8)
    P["mos0"].at(w(12, "flecha"), 0.6, "ease", fl=1.0)
    sh(m, B1[12], "street_dusk", two(540, z=0.85), two(540, z=0.9), cast=[])
    ui(pow_(w(12, "flecha"), B1[12], "UMA FLECHA!"))
    sfx((w(12, 3), "laugh_crowd", 0.4), (w(12, "voaram"), "whoosh", 0.7), (w(12, "flecha"), "ding", 0.6))

    # ===================================================================== 13. police saw the fly arrow from town and found us at once (L13)
    t = B0[13]
    m = w(13, 10) - 0.1
    clear(t)
    put("policial", t, 540, expr="shock", **POINT)
    P["mos0"].at(t, 0, x=620, y=G - 1050, s=0.55, n=120.0, r=200.0, fl=1.0)
    sh(t, m, "city", cl(540, "policial", 1.0), cl(540, "policial", 1.1), cast=["policial"])
    ui(tag(w(13, "polícia"), m, "A POLÍCIA VIU"))
    P["mos0"].at(m, 0, x=-3000)
    P["pol"].at(m, 0, x=1400, y=G, s=1.0, flip=-1, siren=0.0)
    P["pol"].at(m + 0.05, 0.8, "out", x=780)
    P["bus"].at(m, 0, x=300, y=G, s=0.9)
    sh(m, B1[13], "street_dusk", two(540, z=0.9), two(540, z=0.95), cast=[])
    ui(pow_(w(13, "hora"), B1[13], "ACHOU A GENTE!"))
    sfx((m + 0.05, "whoosh", 0.6), (w(13, "hora"), "ding", 0.6))

    # ===================================================================== 14. all saved; Alfredo became the school hero (L14)
    t = B0[14]
    m = w(14, 3) - 0.1
    clear(t)
    for n, x in (("e1", 200), ("e3", 540), ("e4", 880)):
        put(n, t, x, s=0.9, expr="joy", **ARMS_UP)
    f.effect(t + 0.1, "confetti", m - t, x=540, y=G - 900, s=1.2)
    sh(t, m, "escola", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e4"])
    ui(tag(w(14, "salvos"), m, "TODO MUNDO SALVO"))
    put("alfredo", m, 540, expr="proud", **FISTS)
    mos(m, "alfredo", 540, 60, r=280)
    P["medal"].at(m, 0, x=540, y=G - 400, s=1.0)
    f.effect(m, "shine", B1[14] - m, x=540, y=G - 380, s=0.8)
    sh(m, B1[14], "escola", cl(540, "alfredo", 1.2), cl(540, "alfredo", 1.35), cast=["alfredo"])
    ui(tag(w(14, "herói"), B1[14], "HERÓI DA ESCOLA"))
    sfx((t + 0.1, "laugh_crowd", 0.5), (w(14, "herói"), "ding", 0.7))

    # ===================================================================== 15. so happy he decided never to shower again (L15)
    t = B0[15]
    clear(t)
    put("alfredo", t, 540, expr="joy", **ARMS_UP)
    mos(t, "alfredo", 540, 90, r=300)
    sh(t, B1[15], "bairro", cl(540, "alfredo", 1.2), cl(540, "alfredo", 1.35), cast=["alfredo"])
    ui(pow_(w(15, "nunca"), B1[15], "NUNCA MAIS BANHO!"))
    sfx((w(15, "nunca"), "ui_error", 0.6))

    # ===================================================================== 16. now 1000 flies; they carry him flying to school (L16)
    t = B0[16]
    m = w(16, 5) - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug")
    mos(t, "alfredo", 540, 120, r=380)
    sh(t, m, "bairro", cl(540, "alfredo", 1.0), cl(540, "alfredo", 1.1), cast=["alfredo"])
    ui(pow_(w(16, "mil"), m, "1000 MOSCAS"))
    put("alfredo", m, 200, y=G - 150, expr="joy", **ARMS_UP)
    A["alfredo"].at(m + 0.05, B1[16] - m - 0.1, "lin", x=860, y=G - 250)
    P["mos0"].at(m, 0, x=200, y=G - 900, s=1.0, n=120.0, r=260.0)
    P["mos0"].at(m + 0.05, B1[16] - m - 0.1, "lin", x=860, y=G - 1000)
    sh(m, B1[16], "escola", two(540, z=0.9), two(540, z=0.95), cast=["alfredo"])
    ui(tag(w(16, "voando"), B1[16], "VOANDO ATÉ A ESCOLA"))
    sfx((m + 0.1, "whoosh", 0.7))

    # ===================================================================== 17. me? I'm with Bruna; she always liked boys who smell nice (L17)
    t = B0[17]
    clear(t)
    put("beto", t, 470, expr="joy", **HUG_L)
    put("bruna", t, 610, expr="love", **HUG_R)
    f.effect(t + 0.2, "hearts", B1[17] - t, x=540, y=G - 760, s=1.0)
    f.effect(w(17, "cheiroso"), "sparkle", B1[17] - w(17, "cheiroso"), x=470, y=G - 700, s=1.0)
    sh(t, B1[17], "praca", two(540, z=1.2), two(540, z=1.28), cast=["beto", "bruna"])
    lab(0, w(17, "bruna"), "BRUNA", 610, n="bruna")
    ui(tag(w(17, "cheiroso"), B1[17], "MENINO CHEIROSO"))
    sfx((w(17, "bruna"), "ding", 0.6))

    # ===================================================================== 18. Dona Zuleide got jealous and moved in with us (L18)
    t = B0[18]
    m = w(18, 7) - 0.1
    clear(t)
    put("beto", t, 400, expr="shock")
    put("bruna", t, 680, expr="worried", flip=-1)
    zule(t, 540, G - 880)
    for j in range(int((m - t) / 0.3)):
        P["mos1"].at(t + 0.3 * j, 0.15, x=520 if j % 2 else 560)
    lab(1, t + 0.1, "DONA ZULEIDE", 540, top=G - 1100)
    sh(t, m, "praca", two(540, z=1.1), two(540, z=1.15), cast=["beto", "bruna"])
    ui(tag(w(18, "ciúme"), m, "COM CIÚME"))
    ROT[1].at(m, 0, x=-3000)
    put("beto", m, 400, expr="worried", **SHRUG)
    put("bruna", m, 680, expr="neutral", flip=-1)
    zule(m, 540, G - 820)
    P["sofa"].at(m, 0, x=540, y=G, s=1.0)
    sh(m, B1[18], "sala_casa", two(540, z=1.1), two(540, z=1.15), cast=["beto", "bruna"])
    ui(tag(w(18, "morar"), B1[18], "VEIO MORAR COM A GENTE"))
    sfx((t + 0.2, "ui_error", 0.4), (w(18, "morar"), "laugh_crowd", 0.5))

    # ===================================================================== 19. how many flies would you have today? comment! (L19)
    t = B0[19]
    clear(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    zule(t, 900, G - 1100)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUANTAS MOSCAS?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUANTAS MOSCAS?")))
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
