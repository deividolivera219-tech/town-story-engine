"""'Língua de fofoca', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice lingua && python -m toon2d.beto_voice lingua      word timings
python -m toon2d.lingua --check                                            check_*.jpg
python -m toon2d.lingua                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "lingua")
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
        lin0=f.prop("lin0", CI.lingua, x=-3000, y=G, s=1.0, L=0.0, ph=0.0, flip=1.0, drop=0.0, wrap=0.0, z=962),
        lin1=f.prop("lin1", CI.lingua, x=-3000, y=G, s=1.0, L=0.0, ph=0.0, flip=1.0, drop=0.0, wrap=0.0, z=962),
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

    bal("lseg", "BETO, A BRUNA|GOSTA DE VOCÊ.")
    bal("lgosto", "BRUNA, EU TAMBÉM|GOSTO DE VOCÊ.")
    RULES = []
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)
    WIG = dict(hold=CI.peruca, armR=150, elbR=10)
    for k in ("lin0", "lin1"):
        P[k].at(0, 0, ph=0.0)
        P[k].at(0.01, END, "lin", ph=END * 0.5)

    def lin(k, t, n, x, L, s=1.0, y=G, flip=1, wrap=0.0, d=0.0):
        m = 315 * H[n] * s
        P["lin%d" % k].at(t, d, x=x, y=y - m, s=s, L=float(L), flip=float(flip), drop=m / s, wrap=wrap)

    def scene(t):
        clear(t)
        for k in ("lin0", "lin1", "poste", "bus", "chair"):
            P[k].at(t, 0, x=-3000)

    # ===================================================================== 0. hook: every bit of gossip grows your tongue a hand-span (L0)
    t = B0[0]
    scene(t)
    put("e5", t, 380, expr="smug", flip=1)
    put("e3", t, 720, expr="shock", flip=-1)
    lin(0, t, "e5", 380, 40)
    P["lin0"].at(w(0, "conta"), 0.3, L=120.0)
    P["lin0"].at(w(0, "crescer"), 0.4, "back", L=420.0)
    f.shake(w(0, "crescer"), 0.3, 10)
    sh(t, B1[0], "bairro", two(540, z=1.15), two(540, z=1.22), cast=["e5", "e3"])
    RULES.append(rule(0.05, B1[0], "FOFOCA = LÍNGUA CRESCE"))
    ui(tag(w(0, "palmo"), B1[0], "+1 PALMO"))
    sfx((w(0, "conta"), "ui_pop", 0.5), (w(0, "crescer"), "whoosh", 0.7))

    # ===================================================================== 1. the neighbours wear their tongue round the neck like a scarf (L1)
    t = B0[1]
    scene(t)
    put("senhora", t, 330, expr="smug")
    put("e7", t, 750, expr="smug", flip=-1)
    lin(0, t, "senhora", 330, 300, wrap=1.0)
    lin(1, t, "e7", 750, 300, wrap=1.0, flip=-1)
    sh(t, B1[1], "bairro", two(540, z=1.1), two(540, z=1.16), cast=["senhora", "e7"])
    ui(tag(w(1, "vizinhas"), w(1, "enrolada"), "AS VIZINHAS"))
    ui(tag(w(1, "enrolada"), B1[1], "IGUAL CACHECOL"))
    sfx((w(1, "cachecol"), "laugh_crowd", 0.4))

    # ===================================================================== 2. the salon owner has so much tongue she sweeps the floor with it (L2)
    t = B0[2]
    scene(t)
    P["chair"].at(t, 0, x=820, y=G, s=1.0)
    put("e8_cabelao", t, 380, expr="happy")
    lin(0, t, "e8_cabelao", 380, 700)
    for j in range(int((B1[2] - t) / 0.4)):
        A["e8_cabelao"].at(t + 0.4 * j, 0.2, lean=10 if j % 2 else -10)
    sh(t, B1[2], "sala_casa", two(560, z=1.05), two(560, z=1.1), cast=["e8_cabelao"])
    ui(tag(w(2, "salão"), w(2, "varrer"), "A DONA DO SALÃO"))
    ui(tag(w(2, "varrer"), B1[2], "VARRE O CHÃO"))
    sfx((w(2, "varrer"), "whoosh", 0.4))

    # ===================================================================== 3. me, Beto: my tongue is tiny; I don't gossip about anyone (L3)
    t = B0[3]
    m = w(3, 10) - 0.1
    scene(t)
    put("beto", t, 540, expr="happy")
    lin(0, t, "beto", 540, 16)
    sh(t, m, "bairro", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ui(tag(w(3, "pequenininha"), m, "PEQUENININHA"))
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 540, expr="proud", **FISTS)
    sh(m, B1[3], "bairro", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    ui(tag(w(3, "fofoca"), B1[3], "ZERO FOFOCA"))
    sfx((m, "ding", 0.6))

    # ===================================================================== 4. Alfredo's tongue drags on the floor; he trips on it every day (L4)
    t = B0[4]
    tt = w(4, "tropeça") - 0.1
    scene(t)
    put("alfredo", t, 300, expr="smug")
    lin(0, t, "alfredo", 300, 900)
    A["alfredo"].at(t + 0.05, tt - t, "lin", x=520)
    P["lin0"].at(t + 0.05, tt - t, "lin", x=520)
    put("alfredo", tt, 700, **LIE)
    P["lin0"].at(tt, 0, x=-3000)
    f.effect(tt + 0.2, "stars", B1[4] - tt, x=600, y=G - 150, s=0.9)
    f.shake(tt, 0.4, 14)
    sh(t, B1[4], "escola", two(540, z=1.0), two(540, z=1.05), cast=["alfredo"])
    lab(1, w(4, "alfredo"), "ALFREDO", 300, n="alfredo")
    labto(1, t + 0.05, tt, 520)
    ROT[1].at(tt, 0, x=-3000)
    ui(tag(w(4, "tropeça"), B1[4], "TROPEÇA TODO DIA"))
    sfx((tt, "boom", 0.7), (tt + 0.2, "laugh_crowd", 0.4))

    # ===================================================================== 5. he told everyone the principal wears a wig; then stepped on his tongue (L5)
    t = B0[5]
    m = w(5, 9) - 0.1
    scene(t)
    put("alfredo", t, 380, expr="smug", **POINT)
    put("e1", t, 760, expr="shock", flip=-1)
    lin(0, t, "alfredo", 380, 100)
    P["lin0"].at(w(5, "peruca"), 0.3, "back", L=400.0)
    sh(t, m, "escola", two(560, z=1.1), two(560, z=1.15), cast=["alfredo", "e1"])
    ui(tag(w(5, "peruca"), m, "O DIRETOR USA PERUCA"))
    put("alfredo", m, 400, expr="shock")
    lin(0, m, "alfredo", 400, 400)
    P["lin0"].at(w(5, "cresceu"), 0.4, L=700.0)
    A["alfredo"].at(w(5, "pisou"), 0.2, x=520, lean=15)
    sh(m, B1[5], "escola", two(540, z=1.05), two(540, z=1.1), cast=["alfredo"])
    ui(tag(w(5, "pisou"), B1[5], "PISOU EM CIMA"))
    sfx((w(5, "peruca"), "ui_pop", 0.5), (w(5, "pisou"), "whoosh", 0.5))

    # ===================================================================== 6. face first in front of the whole school; the principal holding the wig (L6)
    t = B0[6]
    m = w(6, 8) - 0.1
    scene(t)
    put("alfredo", t, 640, **LIE)
    for n, x in (("e1", 150), ("e3", 950)):
        put(n, t, x, s=0.9, expr="joy", flip=1 if x < 540 else -1)
    f.effect(t + 0.1, "stars", m - t, x=540, y=G - 150, s=0.9)
    f.shake(t + 0.05, 0.4, 16)
    sh(t, m, "escola", two(540, z=0.95), two(540, z=1.0), cast=["alfredo", "e1", "e3"])
    ui(pow_(t + 0.1, m, "DE CARA NO CHÃO!"))
    put("empresario_careca", m, 540, expr="angry", **WIG)
    sh(m, B1[6], "escola", cl(540, "empresario_careca", 1.15), cl(540, "empresario_careca", 1.3), cast=["empresario_careca"])
    ui(tag(w(6, "diretor"), B1[6], "SEGURANDO A PERUCA"))
    sfx((t + 0.05, "boom", 0.7), (t + 0.3, "laugh_crowd", 0.6), (w(6, "peruca"), "laugh_crowd", 0.5))

    # ===================================================================== 7. Letícia told me a secret: "Beto, Bruna likes you." (L7)
    t = B0[7]
    scene(t)
    put("leticia", t, 700, expr="smug", flip=-1, lean=-10)
    put("beto", t, 380, expr="neutral")
    A["beto"].at(w(7, 12), 0.2, expr="shock")
    sh(t, B1[7], "escola", two(540, z=1.15), two(540, z=1.2), cast=["leticia", "beto"])
    lab(1, w(7, "letícia"), "LETÍCIA", 700, n="leticia")
    ROT[1].at(w(7, 9) - 0.05, 0, x=-3000)
    bub("lseg", w(7, 9), B1[7], 640, 560, side=-1)
    sfx((w(7, 9), "ui_pop", 0.5), (w(7, 12), "ding", 0.6))

    # ===================================================================== 8. I almost told Alfredo; opened my mouth and the tongue started to grow (L8)
    t = B0[8]
    tb = w(8, "abri") - 0.1
    scene(t)
    put("beto", t, 380, expr="smug")
    put("alfredo", t, 720, expr="neutral", flip=-1)
    sh(t, tb, "escola", two(540, z=1.15), two(540, z=1.2), cast=["beto", "alfredo"])
    ui(tag(w(8, "quase"), tb, "QUASE CONTEI"))
    put("beto", tb, 540, expr="shock")
    lin(0, tb, "beto", 540, 10)
    P["lin0"].at(w(8, "crescer") - 0.3, 0.8, L=260.0)
    sh(tb, B1[8], "escola", cl(540, "beto", 1.35), cl(540, "beto", 1.55), cast=["beto"])
    ui(pow_(w(8, "crescer"), B1[8], "CRESCENDO!"))
    sfx((w(8, "crescer") - 0.3, "whoosh", 0.6))

    # ===================================================================== 9. shut my mouth at once; swallowed it; stuck for three days (L9)
    t = B0[9]
    m = w(9, 8) - 0.1
    scene(t)
    put("beto", t, 540, expr="shock")
    lin(0, t, "beto", 540, 260)
    P["lin0"].at(t + 0.1, 0.25, L=0.0)
    A["beto"].at(t + 0.3, 0.2, expr="effort")
    sh(t, m, "escola", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    ui(tag(w(9, "engoli"), m, "ENGOLI A FOFOCA"))
    P["bed"].at(m, 0, x=540, y=G, s=1.0)
    put("beto", m, 760, y=G - 100, z=300, expr="effort", **{k: v for k, v in LIE.items() if k not in ("y", "expr")})
    f.effect(m, "sweat", B1[9] - m, x=600, y=G - 450, s=1.0)
    sh(m, B1[9], "quarto", two(540, z=1.1), two(540, z=1.15), cast=["beto"])
    ui(tag(w(9, "três"), B1[9], "3 DIAS ENTALADA"))
    sfx((t + 0.1, "whoosh", 0.5), (w(9, "engoli"), "ui_error", 0.4))

    # ===================================================================== 10. Alfredo overheard Letícia and ran off to tell the whole town (L10)
    t = B0[10]
    m = w(10, 7) - 0.1
    scene(t)
    put("leticia", t, 380, expr="happy")
    put("e3", t, 640, expr="neutral", flip=-1)
    put("alfredo", t, 950, expr="shock", flip=-1, lean=-15)
    sh(t, m, "escola", two(620, z=1.0), two(620, z=1.05), cast=["leticia", "e3", "alfredo"])
    ui(tag(w(10, "ouviu"), m, "O ALFREDO OUVIU"))
    gone("leticia", m)
    gone("e3", m)
    put("alfredo", m, 200, expr="joy", lean=20, **ARMS_UP)
    A["alfredo"].at(m + 0.05, B1[10] - m - 0.1, "lin", x=1300)
    lin(0, m, "alfredo", 200, 300, flip=-1)
    P["lin0"].at(m + 0.05, B1[10] - m - 0.1, "lin", x=1300, L=900.0)
    f.effect(m + 0.1, "speed", B1[10] - m, x=540, y=G - 300, s=1.0)
    sh(m, B1[10], "street", two(540, z=0.95), two(540, z=1.0), cast=[])
    ui(tag(w(10, "cidade"), B1[10], "PRA CIDADE INTEIRA"))
    sfx((m + 0.05, "whoosh", 0.7))

    # ===================================================================== 11. each person he told, it grew: ten metres. Twenty. Fifty (L11)
    t = B0[11]
    m = w(11, 10) - 0.1
    scene(t)
    put("alfredo", t, 400, expr="smug", **POINT)
    put("e6", t, 720, expr="shock", flip=-1)
    lin(0, t, "alfredo", 400, 300, flip=-1)
    P["lin0"].at(w(11, "contava"), 0.3, L=500.0)
    sh(t, m, "praca", two(540, z=1.1), two(540, z=1.15), cast=["alfredo", "e6"])
    put("alfredo", m, 900, s=0.7, expr="smug")
    lin(0, m, "alfredo", 900, 500, s=0.7, flip=-1)
    for wd, L in (("dez", 1200.0), ("vinte", 1700.0), ("cinquenta", 2400.0)):
        P["lin0"].at(w(11, wd), 0.3, "back", L=L)
    sh(m, B1[11], "street", two(540, z=0.75), two(540, z=0.78), cast=["alfredo"])
    ui(tag(w(11, "dez"), w(11, "vinte"), "10 METROS"))
    ui(tag(w(11, "vinte"), w(11, "cinquenta"), "20 METROS"))
    ui(pow_(w(11, "cinquenta"), B1[11], "50 METROS!"))
    sfx((w(11, "dez"), "whoosh", 0.4), (w(11, "vinte"), "whoosh", 0.5), (w(11, "cinquenta"), "whoosh", 0.7))

    # ===================================================================== 12. it crossed the street, went round the square, snagged on the bus (L12)
    t = B0[12]
    m = w(12, 4) - 0.1
    m2 = w(12, 9) - 0.1
    scene(t)
    P["lin0"].at(t, 0, x=-400, y=G - 60, s=1.0, L=2200.0, flip=1.0, drop=60.0, wrap=0.0)
    sh(t, m, "street", two(540, z=0.9), two(540, z=0.95), cast=[])
    ui(tag(w(12, "atravessou"), m, "ATRAVESSOU A RUA"))
    P["lin0"].at(m, 0, x=-400, y=G - 60)
    sh(m, m2, "praca", two(540, z=0.9), two(540, z=0.95), cast=[])
    ui(tag(w(12, "praça"), m2, "DEU A VOLTA NA PRAÇA"))
    P["bus"].at(m2, 0, x=760, y=G, s=1.0)
    P["lin0"].at(m2, 0, x=-400, y=G - 60, L=1350.0)
    sh(m2, B1[12], "avenida", two(540, z=0.9), two(540, z=0.95), cast=[])
    ui(pow_(w(12, "enroscou"), B1[12], "ENROSCOU!"))
    sfx((m2, "boom", 0.5))

    # ===================================================================== 13. the bus drove off, taking Alfredo along by the tongue (L13)
    t = B0[13]
    m = w(13, 3) - 0.1
    scene(t)
    P["bus"].at(t, 0, x=700, y=G, s=1.0)
    P["bus"].at(w(13, "andou") - 0.2, B1[13] - w(13, "andou"), "lin", x=1700)
    put("alfredo", t, 250, expr="shock", lean=40, armL=120, armR=120)
    lin(0, t, "alfredo", 250, 300)
    A["alfredo"].at(m, B1[13] - m, "lin", x=1250, y=G - 120)
    P["lin0"].at(m, B1[13] - m, "lin", x=1250, y=G - 120 - 315 * H["alfredo"])
    f.effect(m, "speed", B1[13] - m, x=540, y=G - 300, s=1.0)
    sh(t, B1[13], "avenida", two(540, z=0.9), two(760, z=0.92), cast=["alfredo"])
    ui(tag(w(13, "pendurado"), B1[13], "PENDURADO PELA LÍNGUA"))
    sfx((w(13, "andou"), "whoosh", 0.7), (w(13, "levou"), "laugh_crowd", 0.5))

    # ===================================================================== 14. when he finally reached Bruna's house to tell the gossip... (L14)
    t = B0[14]
    scene(t)
    P["door"].at(t, 0, x=760, y=G, s=1.0, lock=0.0, open=1.0)
    put("bruna", t, 760, expr="neutral", flip=-1)
    put("alfredo", t, 330, expr="effort", lean=15)
    lin(0, t, "alfredo", 330, 1400, flip=-1)
    sh(t, B1[14], "house_simple", two(540, z=1.05), two(540, z=1.1), cast=["bruna", "alfredo"])
    lab(0, w(14, "bruna"), "CASA DA BRUNA", 760, n="bruna")
    sfx((t + 0.2, "door_open", 0.5))

    # ===================================================================== 15. he couldn't talk: the tongue was tied to a post on the avenue (L15)
    t = B0[15]
    m = w(15, 4) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="effort", lean=15)
    lin(0, t, "alfredo", 540, 1400, flip=-1)
    sh(t, m, "house_simple", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    ui(pow_(w(15, "falar"), m, "NÃO CONSEGUIA FALAR"))
    gone("alfredo", m)
    P["poste"].at(m, 0, x=360, y=G, s=1.0)
    P["lin0"].at(m, 0, x=1500, y=G - 60, s=1.0, L=1140.0, flip=-1.0, drop=60.0, wrap=0.0)
    P["lin1"].at(m, 0, x=360, y=G - 400, s=1.0, L=300.0, flip=1.0, drop=340.0, wrap=1.0)
    sh(m, B1[15], "avenida", two(540, z=1.0), two(540, z=1.05), cast=[])
    ui(tag(w(15, "poste"), B1[15], "AMARRADA NUM POSTE"))
    sfx((m, "laugh_crowd", 0.5))

    # ===================================================================== 16. so I said it myself: "Bruna, I like you too." (L16)
    t = B0[16]
    scene(t)
    P["door"].at(t, 0, x=760, y=G, s=1.0, lock=0.0, open=1.0)
    put("beto", t, 380, expr="love")
    put("bruna", t, 720, expr="shock", flip=-1)
    A["bruna"].at(w(16, 7), 0.2, expr="love")
    f.effect(w(16, 7), "hearts", B1[16] - w(16, 7), x=720, y=G - 800, s=1.0)
    sh(t, B1[16], "house_simple", two(540, z=1.15), two(540, z=1.2), cast=["beto", "bruna"])
    bub("lgosto", w(16, 4), B1[16], 420, 560)
    sfx((w(16, 4), "ui_pop", 0.5), (w(16, 7), "ding", 0.6))

    # ===================================================================== 17. something nobody had ever seen: my tongue didn't grow at all (L17)
    t = B0[17]
    m = w(17, 10) - 0.1
    scene(t)
    for n, x in (("e1", 200), ("e3", 540), ("e5", 880)):
        put(n, t, x, s=0.9, expr="shock", flip=1 if x < 540 else -1)
    sh(t, m, "praca", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5"])
    ui(tag(w(17, "ninguém"), m, "NINGUÉM NUNCA TINHA VISTO"))
    put("beto", m, 540, expr="joy")
    lin(0, m, "beto", 540, 16)
    f.effect(w(17, "nada"), "sparkle", B1[17] - w(17, "nada"), x=540, y=G - 470, s=1.0)
    sh(m, B1[17], "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.6), cast=["beto"])
    ui(pow_(w(17, "nada"), B1[17], "NÃO CRESCEU!"))
    sfx((w(17, "nada"), "ding", 0.8))

    # ===================================================================== 18. because telling the truth about yourself isn't gossip (L18)
    t = B0[18]
    scene(t)
    put("beto", t, 470, expr="joy", **HUG_L)
    put("bruna", t, 610, expr="love", **HUG_R)
    f.effect(t + 0.2, "hearts", B1[18] - t, x=540, y=G - 760, s=1.0)
    sh(t, B1[18], "praca", two(540, z=1.2), two(540, z=1.28), cast=["beto", "bruna"])
    ui(tag(w(18, "verdade"), B1[18], "VERDADE NÃO É FOFOCA"))
    sfx((w(18, "fofoca"), "ding", 0.5))

    # ===================================================================== 19. Alfredo? they're still untangling him from the post (L19)
    t = B0[19]
    scene(t)
    P["poste"].at(t, 0, x=620, y=G, s=1.0)
    put("alfredo", t, 420, expr="dizzy", lean=-10)
    lin(0, t, "alfredo", 420, 200)
    P["lin1"].at(t, 0, x=620, y=G - 420, s=1.0, L=40.0, flip=1.0, drop=40.0, wrap=1.0)
    for n, x in (("e1", 150), ("e4", 900)):
        put(n, t, x, s=0.9, expr="effort", lean=-20 if x < 540 else 20, armL=60, armR=60, flip=1 if x < 540 else -1)
    sh(t, B1[19], "praca_noite", two(540, z=1.0), two(540, z=1.05), cast=["alfredo", "e1", "e4"])
    ui(tag(w(19, "desenrolar"), B1[19], "ATÉ HOJE DESENROLANDO"))
    sfx((t + 0.3, "laugh_crowd", 0.6))

    # ===================================================================== 20. and you, how big is your tongue? comment! (L20)
    t = B0[20]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUAL O TAMANHO?"))
    sfx((w(20, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="TAMANHO DA LÍNGUA?")))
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
