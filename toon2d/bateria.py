"""'Bateria na cabeça', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice bateria && python -m toon2d.beto_voice bateria      word timings
python -m toon2d.bateria --check                                            check_*.jpg
python -m toon2d.bateria                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "bateria")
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
        bat0=f.prop("bat0", CI.bateria, x=-3000, y=G, s=1.0, v=100.0, a=1.0, blink=0.0, z=970),
        bat1=f.prop("bat1", CI.bateria, x=-3000, y=G, s=1.0, v=100.0, a=1.0, blink=0.0, z=970),
        bat2=f.prop("bat2", CI.bateria, x=-3000, y=G, s=1.0, v=100.0, a=1.0, blink=0.0, z=970),
        nuv0=f.prop("nuv0", CI.nuvem, x=-3000, y=G, s=1.0, dark=0.0, rain=1.0, ph=0.0, thunder=0.0, z=960),
        nuv1=f.prop("nuv1", CI.nuvem, x=-3000, y=G, s=1.0, dark=0.0, rain=1.0, ph=0.0, thunder=0.0, z=960),
        sol0=f.prop("sol0", CI.sol, x=-3000, y=G, s=1.0, ph=0.0, z=960),
        arco=f.prop("arco", CI.arco, x=-3000, y=G, s=1.0, a=1.0, z=-900),
        mos0=f.prop("mos0", CI.moscas, x=-3000, y=G, s=1.0, n=0.0, ph=0.0, r=160.0, z=975),
        mos1=f.prop("mos1", CI.moscas, x=-3000, y=G, s=1.0, n=0.0, ph=0.0, r=160.0, z=975),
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

    bal("bapres", "BETO, VEM APRESENTAR O TRABALHO.")
    RULES = []
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)
    CUP = dict(hold=PR.xicara, **HOLD)
    LY = {k: v for k, v in LIE.items() if k not in ("y", "expr")}

    def bat(k, t, n, x, v, s=1.0, y=G):
        P["bat%d" % k].at(t, 0, x=x, y=y - 525 * H[n] * s - 140 * s, s=0.85 * s, v=v, a=1.0, blink=0.0)

    def blink(k, t0, t1, d=0.25):
        tt, on = t0, True
        while tt < t1:
            P["bat%d" % k].at(tt, 0, blink=1.0 if on else 0.0)
            tt += d
            on = not on

    def apaga(n, t, x, k=0):
        """n drops at x: battery hits zero, falls flat with zzz."""
        P["bat%d" % k].at(t, 0.2, v=0.0)
        put(n, t + 0.25, x + 200, **LIE)
        P["bat%d" % k].at(t + 0.25, 0, x=x, y=G - 250)
        zzz(t + 0.4, t + 2.0, x, G - 300)

    # ===================================================================== 0. hook: battery over every head; at zero you drop (L0)
    t = B0[0]
    tz = w(0, "zero") - 0.1
    clear(t)
    for k, (n, x, v) in enumerate((("e1", 200, 80), ("e3", 540, 40), ("e5", 880, 9))):
        put(n, t, x, s=0.85, expr="happy" if v > 20 else "worried")
        bat(k, t, n, x, v, s=0.85)
        P["bat%d" % k].at(t, 0, s=0.05)
        P["bat%d" % k].at(w(0, "bateria") + 0.1 * k, 0.4, "back", s=0.72)
    P["bat2"].at(w(0, "bateria"), tz - w(0, "bateria"), "lin", v=1.0)
    apaga("e5", w(0, "apaga") - 0.1, 880, k=2)
    f.shake(w(0, "apaga"), 0.4, 12)
    sh(t, B1[0], "praca", two(540, z=1.0), two(540, z=1.06), cast=["e1", "e3", "e5"])
    RULES.append(rule(0.05, B1[0], "BATERIA ZERO = APAGA"))
    sfx((w(0, "bateria"), "ui_pop", 0.6), (w(0, "apaga"), "boom", 0.6))

    # ===================================================================== 1. baker dropped in the dough; driver dropped, everyone pushed (L1)
    t = B0[1]
    m = w(1, 8) - 0.1
    clear(t)
    put("chef", t, 540, expr="dizzy")
    bat(0, t, "chef", 540, 3)
    blink(0, t, w(1, "apagou"))
    apaga("chef", w(1, "apagou"), 540)
    sh(t, m, "bakery", cl(540, "chef", 1.2), cl(540, "chef", 1.3), cast=["chef"])
    ui(tag(w(1, "massa"), m, "APAGOU NA MASSA DO PÃO"))
    P["bus"].at(m, 0, x=640, y=G, s=0.9)
    P["bat0"].at(m, 0, x=-3000)
    ZZ_OFF = P["zz"].at(m, 0, x=-3000)
    P["bus"].at(w(1, "empurrar"), B1[1] - w(1, "empurrar"), "lin", x=720)
    for n, x in (("e1", 160), ("e4", 300)):
        put(n, m, x + 60, s=0.9, expr="effort", lean=20, armL=90, armR=90, elbL=0, elbR=0)
        A[n].at(w(1, "empurrar"), B1[1] - w(1, "empurrar"), "lin", x=x + 140)
    sh(m, B1[1], "avenida", two(560, z=0.9), two(580, z=0.95), cast=["e1", "e4"])
    ui(tag(w(1, "empurrar"), B1[1], "TODO MUNDO EMPURRANDO"))
    sfx((w(1, "apagou"), "boom", 0.5), (w(1, "empurrar"), "laugh_crowd", 0.4))

    # ===================================================================== 2. me, Beto: always in the red. Five percent (L2)
    t = B0[2]
    clear(t)
    put("beto", t, 540, expr="sad", **SHRUG)
    bat(0, t, "beto", 540, 5)
    blink(0, w(2, "vermelho"), B1[2])
    sh(t, B1[2], "bairro", cl(540, "beto", 1.35), cl(540, "beto", 1.5), cast=["beto"])
    lab(0, w(2, "beto"), "BETO", 540, top=G - 525 * H["beto"] - 290)
    ui(tag(w(2, "cinco"), B1[2], "5% SEMPRE"))
    sfx((w(2, "cinco"), "ui_error", 0.6))

    # ===================================================================== 3. Alfredo: always 100%, does nothing (L3)
    t = B0[3]
    m = w(3, 8) - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    bat(0, t, "alfredo", 540, 100)
    sh(t, m, "sala_casa", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    lab(1, w(3, "alfredo"), "ALFREDO", 540, n="alfredo", top=G - 525 * H["alfredo"] - 290)
    ROT[1].at(m, 0, x=-3000)
    P["sofa"].at(m, 0, x=540, y=G, s=1.0)
    put("alfredo", m, 760, y=G - 60, expr="smug", z=300, **LY)
    A["alfredo"].at(m, 0, expr="smug")
    bat(0, m, "alfredo", 540, 100, y=G + 120)
    sh(m, B1[3], "sala_casa", two(540, z=1.1), two(540, z=1.15), cast=["alfredo"])
    ui(tag(w(3, "nada"), B1[3], "NÃO FAZ NADA"))
    sfx((t + 0.1, "ding", 0.5), (m + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 4. nobody knew how to charge: coffee, sleeping all day (L4)
    t = B0[4]
    m = w(4, 9) - 0.1
    clear(t)
    put("e3", t, 540, expr="neutral", **CUP)
    bat(0, t, "e3", 540, 20)
    f.effect(t + 0.1, "quest", m - t, x=540, y=G - 1050, s=0.9)
    sh(t, m, "bakery", cl(540, "e3", 1.3), cl(540, "e3", 1.4), cast=["e3"])
    ui(tag(w(4, "café"), m, "CAFÉ?"))
    P["bed"].at(m, 0, x=540, y=G, s=1.0)
    put("e5", m, 760, y=G - 100, z=300, **LY)
    A["e5"].at(m, 0, expr="dizzy")
    zzz(m, B1[4], 480, G - 380)
    sh(m, B1[4], "quarto", two(540, z=1.1), two(540, z=1.15), cast=["e5"])
    ui(tag(w(4, "dormiam"), B1[4], "DORMIR O DIA INTEIRO?"))
    sfx((m + 0.1, "ui_pop", 0.4))

    # ===================================================================== 5. I tried everything: 10 coffees, 12 hours of sleep, upside down (L5)
    t = B0[5]
    m1 = w(5, 6) - 0.1
    m2 = w(5, 9) - 0.1
    clear(t)
    put("beto", t, 540, expr="effort", **CUP)
    bat(0, t, "beto", 540, 5)
    sh(t, m1, "kitchen", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    ui(tag(w(5, "dez"), m1, "10 CAFÉS"))
    clear(m1)
    P["bed"].at(m1, 0, x=540, y=G, s=1.0)
    put("beto", m1, 760, y=G - 100, z=300, **LY)
    A["beto"].at(m1, 0, expr="dizzy")
    zzz(m1, m2, 480, G - 380)
    sh(m1, m2, "quarto", two(540, z=1.1), two(540, z=1.15), cast=["beto"])
    ui(tag(w(5, "doze"), m2, "12 HORAS DORMINDO"))
    clear(m2)
    put("beto", m2, 540, y=G - 560, expr="dizzy", tilt=180, **ARMS_UP)
    bat(0, m2, "beto", 540, 5, y=G + 220)
    sh(m2, B1[5], "sala_casa", two(540, z=1.0), two(540, z=1.05), cast=["beto"])
    ui(pow_(w(5, "nada"), B1[5], "NADA!"))
    sfx((m2, "whoosh", 0.5), (w(5, "nada"), "ui_error", 0.6))

    # ===================================================================== 6. teacher: "Beto, come present your project" (L6)
    t = B0[6]
    clear(t)
    put("professora", t, 540, expr="neutral", **POINT)
    sh(t, B1[6], "classroom", cl(540, "professora", 1.3), cl(540, "professora", 1.4), cast=["professora"])
    lab(0, w(6, "professora"), "PROFESSORA", 540, n="professora")
    bub("bapres", w(6, 7), B1[6], 540, 520, s=0.75)
    sfx((w(6, 7), "ui_pop", 0.5))

    # ===================================================================== 7. I stood up, looked at the battery... one percent (L7)
    t = B0[7]
    t1 = w(7, 5) - 0.1
    clear(t)
    put("beto", t, 540, expr="worried", **HOLD)
    bat(0, t, "beto", 540, 5)
    P["bat0"].at(w(7, "olhei"), t1 - w(7, "olhei") + 0.1, "lin", v=1.0)
    blink(0, t1, B1[7], 0.18)
    sh(t, B1[7], "classroom", cl(540, "beto", 1.35), cl(540, "beto", 1.7), cast=["beto"])
    ui(pow_(t1 + 0.05, B1[7], "1%"))
    sfx((t1, "ui_error", 0.8))

    # ===================================================================== 8. dropped in the middle of the class, face first into the poster (L8)
    t = B0[8]
    tc = w(8, "caí") - 0.1
    clear(t)
    put("beto", t, 540, expr="dizzy")
    bat(0, t, "beto", 540, 1)
    P["cart"].at(t, 0, x=640, y=G, s=1.0, rot=0.0)
    P["bat0"].at(t + 0.2, 0.2, v=0.0)
    A["beto"].at(tc, 0.3, "ease", lean=-80, y=G + 60)
    P["cart"].at(tc, 0.3, "ease", rot=90.0, y=G + 40, x=420)
    P["bat0"].at(tc, 0.3, "ease", x=300, y=G - 150)
    f.effect(tc + 0.3, "stars", B1[8] - tc - 0.3, x=360, y=G - 200, s=0.9)
    f.shake(tc + 0.3, 0.4, 16)
    sh(t, B1[8], "classroom", two(520, z=1.05), two(520, z=1.1), cast=["beto"])
    ui(pow_(tc + 0.3, B1[8], "APAGUEI!"))
    sfx((tc + 0.3, "boom", 0.7))

    # ===================================================================== 9. Alfredo laughed so hard his battery went to 110 (L9)
    t = B0[9]
    clear(t)
    put("alfredo", t, 540, expr="joy", **ARMS_UP)
    bat(0, t, "alfredo", 540, 100)
    P["bat0"].at(w(9, "subiu"), B1[9] - w(9, "subiu") - 0.3, "lin", v=110.0)
    for j in range(int((B1[9] - t) / 0.25)):
        A["alfredo"].at(t + 0.25 * j, 0.12, lean=8 if j % 2 else -8)
    sh(t, B1[9], "classroom", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.45), cast=["alfredo"])
    ui(tag(w(9, "cento"), B1[9], "110%"))
    sfx((t + 0.1, "laugh_crowd", 0.6))

    # ===================================================================== 10. dragged myself home, battery blinking (L10)
    t = B0[10]
    clear(t)
    put("beto", t, 120, expr="sad", lean=25, armL=10, armR=10)
    bat(0, t, "beto", 120, 1)
    A["beto"].at(t + 0.05, B1[10] - t - 0.1, "lin", x=700)
    P["bat0"].at(t + 0.05, B1[10] - t - 0.1, "lin", x=700)
    blink(0, t, B1[10], 0.3)
    sh(t, B1[10], "bairro", two(420, z=1.0), two(560, z=1.04), cast=["beto"])
    ui(tag(w(10, "piscando"), B1[10], "PISCANDO..."))
    sfx((t + 0.2, "ui_error", 0.4))

    # ===================================================================== 11. at the door Bruna was waiting; she hugged me (L11)
    t = B0[11]
    th = w(11, "abraço") - 0.3
    clear(t)
    P["door"].at(t, 0, x=760, y=G, s=1.0, lock=0.0, open=1.0)
    put("bruna", t, 700, expr="love", flip=-1)
    put("beto", t, 330, expr="sad")
    bat(0, t, "beto", 330, 1)
    sh(t, th, "house_simple", two(540, z=1.1), two(540, z=1.16), cast=["bruna", "beto"])
    lab(0, w(11, "bruna"), "BRUNA", 700, n="bruna")
    ROT[0].at(th, 0, x=-3000)
    put("beto", th, 470, expr="shock", **HUG_L)
    put("bruna", th, 610, expr="love", **HUG_R)
    bat(0, th, "beto", 470, 1)
    f.effect(th + 0.1, "hearts", B1[11] - th, x=540, y=G - 760, s=1.0)
    sh(th, B1[11], "house_simple", two(540, z=1.25), two(540, z=1.3), cast=["bruna", "beto"])
    sfx((th, "ding", 0.6))

    # ===================================================================== 12. and my battery went up: 10, 20, 50 percent! (L12)
    t = B0[12]
    clear(t)
    put("beto", t, 470, expr="joy", **HUG_L)
    put("bruna", t, 610, expr="love", **HUG_R)
    bat(0, t, "beto", 470, 1)
    P["bat0"].at(w(12, "dez"), 0.2, v=10.0)
    P["bat0"].at(w(12, "vinte"), 0.2, v=20.0)
    P["bat0"].at(w(12, "cinquenta"), 0.3, "back", v=50.0)
    f.effect(w(12, "cinquenta"), "sparkle", B1[12] - w(12, "cinquenta"), x=470, y=G - 900, s=1.0)
    sh(t, B1[12], "house_simple", cl(520, "beto", 1.3), cl(520, "beto", 1.45), cast=["bruna", "beto"])
    sfx((w(12, "dez"), "ding", 0.4), (w(12, "vinte"), "ding", 0.5), (w(12, "cinquenta"), "ding", 0.7))

    # ===================================================================== 13. it charges with hugs, not coffee (L13)
    t = B0[13]
    m = w(13, 9) - 0.1
    clear(t)
    put("beto", t, 540, expr="shock", **CUP)
    bat(0, t, "beto", 540, 50)
    sh(t, m, "sala_casa", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    ui(tag(w(13, "café"), m, "NÃO É O CAFÉ"))
    put("beto", m, 540, expr="joy", **ARMS_UP)
    bat(0, m, "beto", 540, 50)
    f.effect(m, "hearts", B1[13] - m, x=540, y=G - 700, s=1.1)
    sh(m, B1[13], "sala_casa", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(pow_(w(13, "abraço"), B1[13], "É ABRAÇO!"))
    sfx((w(13, "abraço"), "ding", 0.7))

    # ===================================================================== 14. hugged mum: 80%. Grandma: 100! (L14)
    t = B0[14]
    m = w(14, 11) - 0.1
    clear(t)
    put("beto", t, 470, expr="joy", **HUG_L)
    put("mae_beto", t, 610, expr="love", **HUG_R)
    bat(0, t, "beto", 470, 50)
    P["bat0"].at(w(14, "oitenta"), 0.3, "back", v=80.0)
    sh(t, m, "sala_casa", two(540, z=1.25), two(540, z=1.3), cast=["beto", "mae_beto"])
    ui(tag(w(14, "mãe"), m, "A MÃE"))
    put("beto", m, 470, expr="joy", **HUG_L)
    put("senhora", m, 610, expr="love", **HUG_R)
    bat(0, m, "beto", 470, 80)
    P["bat0"].at(w(14, "cem"), 0.3, "back", v=100.0)
    sh(m, B1[14], "sala_casa", two(540, z=1.25), two(540, z=1.3), cast=["beto", "senhora"])
    ui(tag(w(14, "avó"), B1[14], "A AVÓ"))
    sfx((w(14, "oitenta"), "ding", 0.6), (w(14, "cem"), "ding", 0.8))

    # ===================================================================== 15. even the neighbour's dog: 120%, I was glowing (L15)
    t = B0[15]
    m = w(15, 11) - 0.1
    clear(t)
    P["dog"].at(t, 0, x=640, y=G, s=1.0, wag=0.0, flip=-1)
    for j in range(int((m - t) / 0.3)):
        P["dog"].at(t + 0.3 * j, 0.15, wag=1.0 if j % 2 else 0.0)
    put("beto", t, 430, expr="joy", lean=25, armL=110, armR=110, elbL=20, elbR=20)
    bat(0, t, "beto", 430, 100)
    P["bat0"].at(w(15, "cento"), 0.3, "back", v=120.0)
    sh(t, m, "bairro", two(540, z=1.1), two(540, z=1.15), cast=["beto"])
    ui(tag(w(15, "cachorro"), m, "O CACHORRO DO VIZINHO"))
    put("beto", m, 540, expr="joy", **ARMS_UP)
    bat(0, m, "beto", 540, 120)
    f.effect(m, "shine", B1[15] - m, x=540, y=G - 500, s=1.8)
    sh(m, B1[15], "bairro", cl(540, "beto", 1.3), cl(540, "beto", 1.45), cast=["beto"])
    ui(pow_(w(15, "brilhando"), B1[15], "120%!"))
    sfx((w(15, "cento"), "ding", 0.8))

    # ===================================================================== 16. meanwhile Alfredo went to hug Letícia (L16)
    t = B0[16]
    clear(t)
    put("leticia", t, 760, expr="neutral", flip=-1)
    put("alfredo", t, 200, expr="love", armL=90, armR=90, elbL=0, elbR=0)
    bat(0, t, "alfredo", 200, 30)
    A["alfredo"].at(t + 0.3, B1[16] - t - 0.4, "lin", x=480)
    P["bat0"].at(t + 0.3, B1[16] - t - 0.4, "lin", x=480)
    sh(t, B1[16], "avenida", two(500, z=1.05), two(520, z=1.1), cast=["leticia", "alfredo"])
    lab(1, w(16, "letícia"), "LETÍCIA", 760, n="leticia")
    sfx((t + 0.3, "whoosh", 0.4))

    # ===================================================================== 17. she dodged. He hugged the lamp post (L17)
    t = B0[17]
    td = w(17, "desviou") - 0.1
    clear(t)
    P["poste"].at(t, 0, x=620, y=G, s=1.0)
    put("leticia", t, 620, expr="neutral", flip=-1, z=200)
    put("alfredo", t, 420, expr="love", armL=90, armR=90, elbL=0, elbR=0)
    bat(0, t, "alfredo", 420, 30)
    A["leticia"].at(td, 0.25, "out", x=900, expr="angry")
    A["alfredo"].at(w(17, "abraçou"), 0.25, x=560, **HUG_L)
    P["bat0"].at(w(17, "abraçou"), 0.25, x=560)
    sh(t, B1[17], "avenida", two(600, z=1.05), two(600, z=1.1), cast=["leticia", "alfredo"])
    ui(pow_(w(17, "poste"), B1[17], "O POSTE!"))
    sfx((td, "whoosh", 0.5), (w(17, "poste"), "boom", 0.5), (w(17, "poste") + 0.2, "laugh_crowd", 0.4))

    # ===================================================================== 18. his battery dropped to zero; he passed out hugging the post (L18)
    t = B0[18]
    tz = w(18, "zero") - 0.1
    clear(t)
    P["poste"].at(t, 0, x=620, y=G, s=1.0)
    put("alfredo", t, 560, expr="shock", **HUG_L)
    bat(0, t, "alfredo", 560, 30)
    P["bat0"].at(w(18, "caiu"), tz - w(18, "caiu") + 0.1, "lin", v=0.0)
    A["alfredo"].at(tz + 0.1, 0.2, expr="dizzy", lean=-15)
    zzz(tz + 0.3, B1[18], 480, G - 950)
    sh(t, B1[18], "avenida", cl(560, "alfredo", 1.3), cl(560, "alfredo", 1.45), cast=["alfredo"])
    ui(pow_(tz + 0.1, B1[18], "0%"))
    sfx((tz, "ui_error", 0.8))

    # ===================================================================== 19. there all night; the post didn't hug back (L19)
    t = B0[19]
    clear(t)
    P["poste"].at(t, 0, x=620, y=G, s=1.0)
    put("alfredo", t, 560, expr="dizzy", **dict(HUG_L, lean=-15))
    bat(0, t, "alfredo", 560, 0)
    zzz(t, B1[19], 480, G - 950)
    sh(t, B1[19], "praca_noite", two(560, z=1.05), two(560, z=1.1), cast=["alfredo"])
    ui(tag(w(19, "noite"), B1[19], "A NOITE INTEIRA"))
    sfx((w(19, "poste"), "laugh_crowd", 0.5))

    # ===================================================================== 20. I went out with Bruna: 150% (L20)
    t = B0[20]
    clear(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="love", flip=-1)
    bat(0, t, "beto", 400, 120)
    P["bat0"].at(w(20, "cento"), 0.3, "back", v=150.0)
    f.effect(t + 0.2, "hearts", B1[20] - t, x=540, y=G - 760, s=1.0)
    sh(t, B1[20], "praca", two(540, z=1.15), two(540, z=1.2), cast=["beto", "bruna"])
    ui(pow_(w(20, "cento"), B1[20], "150%!"))
    sfx((w(20, "cento"), "ding", 0.8))

    # ===================================================================== 21. what's your battery today? comment! (L21)
    t = B0[21]
    clear(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    bat(0, t, "beto", 400, 150)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "E A SUA BATERIA?"))
    sfx((w(21, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUANTOS %?")))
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
