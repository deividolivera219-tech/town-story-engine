"""'Nuvem de chuva', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice chuva && python -m toon2d.beto_voice chuva      word timings
python -m toon2d.chuva --check                                            check_*.jpg
python -m toon2d.chuva                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "chuva")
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

    RULES = []
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)
    UMB = dict(hold=CI.guarda_chuva, **HOLD)
    CLAP = dict(armL=60, elbL=-110, armR=60, elbR=-110)
    for k in ("nuv0", "nuv1", "sol0"):
        P[k].at(0, 0, ph=0.0)
        P[k].at(0.01, END, "lin", ph=END * 0.6)
    P["grill"].at(0, 0, ph=0.0)
    P["grill"].at(0.01, END, "lin", ph=END * 1.5)
    P["pool"].at(0, 0, ph=0.0)
    P["pool"].at(0.01, END, "lin", ph=END)

    def nuv(k, t, n, x, s=1.0, y=G, dark=0.4, rain=1.0, size=0.7, up=230):
        P["nuv%d" % k].at(t, 0, x=x, y=y - 525 * H[n] * s - up * s, s=size * s, dark=dark, rain=rain, thunder=0.0)

    def sol(t, n, x, s=1.0, y=G):
        P["sol0"].at(t, 0, x=x, y=y - 525 * H[n] * s - 190 * s, s=0.75 * s)

    # ===================================================================== 0. hook: sad -> a rain cloud just over your head (L0)
    t = B0[0]
    tn = w(0, "nuvem") - 0.1
    clear(t)
    put("e3", t, 300, expr="happy")
    put("e5", t, 760, expr="sad", flip=-1)
    nuv(0, tn, "e5", 760, rain=0.0, dark=0.3)
    P["nuv0"].at(tn, 0, s=0.05)
    P["nuv0"].at(tn + 0.02, 0.4, "back", s=0.7)
    P["nuv0"].at(w(0, "chuva"), 0.2, rain=1.0)
    A["e5"].at(w(0, "chuva"), 0.2, expr="cry")
    sh(t, B1[0], "praca", two(540, z=1.05), two(540, z=1.12), cast=["e3", "e5"])
    RULES.append(rule(0.05, B1[0], "TRISTE = CHUVA NA CABEÇA"))
    sfx((tn, "whoosh", 0.6), (w(0, "chuva"), "ui_pop", 0.5))

    # ===================================================================== 1. team loses: rain on the whole stand. Internet down: flood (L1)
    t = B0[1]
    m = w(1, 10) - 0.1
    clear(t)
    for n, x in (("e1", 220), ("e3", 540), ("e4", 860)):
        put(n, t, x, s=0.85, expr="cry", flip=1 if x < 540 else -1)
    P["nuv0"].at(t, 0, x=540, y=G - 900, s=1.6, dark=0.7, rain=1.0)
    sh(t, m, "stadium", two(540, z=1.0), two(540, z=1.05), cast=["e1", "e3", "e4"])
    ui(tag(w(1, "perde"), m, "O TIME PERDEU"))
    P["nuv0"].at(m, 0, x=540, y=G - 1000, s=1.8, dark=0.8, rain=1.0)
    P["pool"].at(m, 0, x=540, y=G + 40, s=1.6)
    for n, x in (("e2", 300), ("e6", 780)):
        put(n, m, x, s=0.85, y=G + 60, expr="cry", flip=1 if x < 540 else -1)
    sh(m, B1[1], "bairro", two(540, z=0.95), two(540, z=1.0), cast=["e2", "e6"])
    ui(tag(w(1, "internet"), B1[1], "A INTERNET CAIU"))
    sfx((m, "laugh_crowd", 0.4))

    # ===================================================================== 2. me, Beto: the fullest cloud; umbrella even indoors (L2)
    t = B0[2]
    m = w(2, 13) - 0.1
    clear(t)
    put("beto", t, 540, expr="sad")
    nuv(0, t, "beto", 540, dark=0.6, size=0.9)
    sh(t, m, "bairro", cl(540, "beto", 1.2), cl(540, "beto", 1.3), cast=["beto"])
    lab(0, w(2, "beto"), "BETO", 540, top=G - 525 * H["beto"] - 120)
    ui(tag(w(2, "cheia"), m, "A NUVEM MAIS CHEIA"))
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 540, expr="sad", **UMB)
    nuv(0, m, "beto", 540, dark=0.6, size=0.9, up=330)
    sh(m, B1[2], "sala_casa", cl(540, "beto", 1.1), cl(540, "beto", 1.2), cast=["beto"])
    ui(tag(w(2, "guarda-chuva"), B1[2], "GUARDA-CHUVA EM CASA"))
    sfx((t + 0.2, "ui_pop", 0.4))

    # ===================================================================== 3. Alfredo: a little sun on his head, happiest when I'm sad (L3)
    t = B0[3]
    m = w(3, 13) - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    sol(t, "alfredo", 540)
    sh(t, m, "praca", cl(540, "alfredo", 1.25), cl(540, "alfredo", 1.35), cast=["alfredo"])
    lab(1, w(3, "alfredo"), "ALFREDO", 540, n="alfredo", top=G - 525 * H["alfredo"] - 330)
    ROT[1].at(m, 0, x=-3000)
    put("alfredo", m, 700, expr="joy", flip=-1, **POINT)
    put("beto", m, 330, expr="cry")
    sol(m, "alfredo", 700)
    nuv(0, m, "beto", 330, dark=0.6)
    sh(m, B1[3], "praca", two(520, z=1.1), two(520, z=1.15), cast=["alfredo", "beto"])
    ui(tag(w(3, "triste"), B1[3], "FELIZ QUANDO EU TÔ TRISTE"))
    sfx((m + 0.2, "laugh_crowd", 0.4))

    # ===================================================================== 4. at school nobody sits near me; it wets the notebook (L4)
    t = B0[4]
    clear(t)
    put("beto", t, 540, expr="sad")
    nuv(0, t, "beto", 540, dark=0.6)
    for n, x in (("e1", 160), ("e4", 920)):
        put(n, t, x, expr="worried", flip=-1 if x < 540 else 1)
        A[n].at(t + 0.4, 0.5, x=x - 100 if x < 540 else x + 100)
    sh(t, B1[4], "classroom", two(540, z=1.0), two(540, z=1.05), cast=["beto", "e1", "e4"])
    ui(tag(w(4, "ninguém"), w(4, "molha"), "NINGUÉM SENTA PERTO"))
    ui(tag(w(4, "molha"), B1[4], "MOLHA O CADERNO"))
    sfx((t + 0.4, "ui_error", 0.4))

    # ===================================================================== 5. Letícia dumped me by text; my room became a pool (L5)
    t = B0[5]
    m = w(5, 6) - 0.1
    clear(t)
    put("beto", t, 540, expr="shock", hold=BZ.celular, **HOLD)
    ui(BZ.chat(t + 0.1, m, "LETÍCIA", [("Acabou. Tchau.", w(5, "terminou"), -1)]))
    sh(t, m, "quarto", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    put("beto", m, 540, y=G + 80, expr="cry", **ARMS_UP)
    P["pool"].at(m, 0, x=540, y=G + 40, s=1.6)
    nuv(0, m, "beto", 540, y=G + 80, dark=0.8, size=1.1)
    sh(m, B1[5], "quarto", two(540, z=1.0), two(540, z=1.05), cast=["beto"])
    ui(pow_(w(5, "piscina"), B1[5], "VIROU PISCINA!"))
    sfx((w(5, "terminou"), "ui_pop", 0.5), (m, "whoosh", 0.5))

    # ===================================================================== 6. mum had to come in a swim ring to bring dinner (L6)
    t = B0[6]
    clear(t)
    P["pool"].at(t, 0, x=540, y=G + 40, s=1.6)
    put("beto", t, 330, y=G + 80, expr="cry")
    nuv(0, t, "beto", 330, y=G + 80, dark=0.8)
    put("mae_beto", t, 1000, y=G + 80, expr="worried", flip=-1, hold=PB.pao, **HOLD)
    A["mae_beto"].at(t + 0.1, B1[6] - t - 0.4, "ease", x=700)
    P["boia"].at(t, 0, x=1000, y=G - 200, s=0.9)
    P["boia"].at(t + 0.1, B1[6] - t - 0.4, "ease", x=700)
    sh(t, B1[6], "quarto", two(520, z=1.05), two(520, z=1.1), cast=["beto", "mae_beto"])
    ui(tag(w(6, "boia"), B1[6], "A MÃE DE BOIA"))
    sfx((w(6, "boia"), "laugh_crowd", 0.5))

    # ===================================================================== 7. one day: three months without rain. Total drought (L7)
    t = B0[7]
    clear(t)
    P["sol0"].at(t, 0, x=540, y=G - 1100, s=2.0)
    for n, x in (("e1", 250), ("e5", 830)):
        put(n, t, x, expr="worried", lean=10, flip=1 if x < 540 else -1)
    sh(t, B1[7], "street", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e5"])
    ui(tag(w(7, "meses"), B1[7], "3 MESES SEM CHUVA"))
    sfx((w(7, "seca"), "ui_error", 0.5))

    # ===================================================================== 8. plants died, the square's fountain dried, the mayor desperate (L8)
    t = B0[8]
    m = w(8, 8) - 0.1
    clear(t)
    P["sol0"].at(t, 0, x=540, y=G - 1100, s=1.6)
    sh(t, m, "garden", two(540, z=1.0), two(540, z=1.05), cast=[])
    ui(tag(w(8, "plantas"), w(8, "fonte"), "AS PLANTAS MORRERAM"))
    ui(tag(w(8, "fonte"), m, "A FONTE SECOU"))
    put("empresario", m, 540, expr="cry", **ARMS_UP)
    f.effect(m, "sweat", B1[8] - m, x=600, y=G - 900, s=1.0)
    sh(m, B1[8], "prefeitura", cl(540, "empresario", 1.25), cl(540, "empresario", 1.4), cast=["empresario"])
    ui(tag(w(8, "prefeito"), B1[8], "O PREFEITO DESESPERADO"))
    sfx((m, "ui_error", 0.5))

    # ===================================================================== 9. at Alfredo's party the grill caught fire; fire climbing the house (L9)
    t = B0[9]
    tf = w(9, "fogo") - 0.1
    m = w(9, 10) - 0.1
    clear(t)
    P["grill"].at(t, 0, x=700, y=G, s=1.0, fogo=0.0)
    put("alfredo", t, 330, expr="happy", **POINT)
    P["grill"].at(tf, 0.4, "back", fogo=0.7)
    A["alfredo"].at(tf + 0.1, 0.2, expr="shock", **ARMS_UP)
    sh(t, m, "party", two(520, z=1.05), two(520, z=1.1), cast=["alfredo"])
    ui(tag(w(9, "festa"), tf, "A FESTA DO ALFREDO"))
    for i, (x, dt) in enumerate(((380, 0.0), (600, 0.4), (820, 0.8))):
        f.effect(m + dt, "fire", B1[9] - m - dt, x=x, y=G - 200 - 250 * i, s=1.6)
    sh(m, B1[9], "house_simple", two(600, z=0.9), two(600, z=0.95), cast=[])
    ui(pow_(m + 0.1, B1[9], "FOGO!"))
    sfx((tf, "boom", 0.6), (m, "whoosh", 0.6))

    # ===================================================================== 10. everyone ran; firemen without water; the town screaming (L10)
    t = B0[10]
    m = w(10, 3) - 0.1
    clear(t)
    for n, x in (("e1", 700), ("e3", 900)):
        put(n, t, x, expr="shock", flip=-1, **ARMS_UP)
        A[n].at(t + 0.1, m - t - 0.1, "lin", x=x - 900)
    f.effect(t + 0.1, "speed", m - t, x=540, y=G - 300, s=1.0)
    sh(t, m, "party", two(540, z=1.0), two(540, z=1.03), cast=["e1", "e3"])
    put("bombeiro", m, 540, expr="worried", **SHRUG)
    f.effect(m, "fire", B1[10] - m, x=800, y=G - 300, s=1.6)
    sh(m, B1[10], "house_simple", cl(540, "bombeiro", 1.2), cl(540, "bombeiro", 1.3), cast=["bombeiro"])
    ui(tag(w(10, "bombeiros"), B1[10], "BOMBEIROS SEM ÁGUA"))
    sfx((t + 0.1, "whoosh", 0.6), (w(10, "gritando"), "laugh_crowd", 0.2))

    # ===================================================================== 11. I'm the only person in town who still has rain (L11)
    t = B0[11]
    clear(t)
    put("beto", t, 540, expr="shock")
    nuv(0, t, "beto", 540, dark=0.6)
    f.effect(t + 0.1, "quest", B1[11] - t, x=700, y=G - 1050, s=0.8)
    sh(t, B1[11], "party", cl(540, "beto", 1.2), cl(540, "beto", 1.4), cast=["beto"])
    ui(tag(w(11, "única"), B1[11], "O ÚNICO COM CHUVA"))
    sfx((w(11, "chuva"), "ding", 0.6))

    # ===================================================================== 12. the hardest thing: I thought of Letícia (L12)
    t = B0[12]
    m = w(12, 10) - 0.1
    clear(t)
    put("beto", t, 540, expr="effort", **FISTS)
    nuv(0, t, "beto", 540, dark=0.6)
    sh(t, m, "party", cl(540, "beto", 1.25), cl(540, "beto", 1.35), cast=["beto"])
    ui(tag(w(12, "difícil"), m, "A COISA MAIS DIFÍCIL"))
    put("leticia", m, 540, expr="smug", flip=-1)
    sh(m, B1[12], "praca", cl(540, "leticia", 1.25), cl(540, "leticia", 1.35), cast=["leticia"])
    lab(1, w(12, "letícia"), "LETÍCIA", 540, n="leticia")
    sfx((m, "ui_pop", 0.5))

    # ===================================================================== 13. the dumping, the text, the day Alfredo ate my lunch (L13)
    t = B0[13]
    m1 = w(13, 3) - 0.1
    m2 = w(13, 6) - 0.1
    clear(t)
    put("beto", t, 540, expr="sad")
    nuv(0, t, "beto", 540, dark=0.7, size=0.8)
    sh(t, m1, "party", cl(540, "beto", 1.25), cl(540, "beto", 1.3), cast=["beto"])
    ui(tag(t + 0.1, m1, "O FORA"))
    put("beto", m1, 540, expr="cry")
    nuv(0, m1, "beto", 540, dark=0.85, size=0.95)
    sh(m1, m2, "party", cl(540, "beto", 1.25), cl(540, "beto", 1.3), cast=["beto"])
    ui(tag(m1 + 0.1, m2, "A MENSAGEM"))
    put("alfredo", m2, 540, expr="smug", hold=PB.pao, **HOLD)
    sh(m2, B1[13], "classroom", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    ui(tag(w(13, "lanche"), B1[13], "ELE COMEU MEU LANCHE"))
    sfx((m1, "ui_error", 0.4), (m2, "ui_error", 0.5))

    # ===================================================================== 14. my cloud got huge, black, full of thunder (L14)
    t = B0[14]
    te = w(14, "enorme") - 0.1
    clear(t)
    put("beto", t, 540, expr="cry", **ARMS_UP)
    nuv(0, t, "beto", 540, dark=0.85, size=0.9)
    P["nuv0"].at(te, 0.5, "back", s=1.8, dark=1.0, y=G - 1100)
    P["nuv0"].at(w(14, "trovão"), 0.1, thunder=1.0)
    f.shake(w(14, "trovão"), 0.5, 18)
    sh(t, B1[14], "party", two(540, z=0.95), two(540, z=1.0), cast=["beto"])
    ui(pow_(w(14, "trovão"), B1[14], "TROVÃO!"))
    sfx((te, "whoosh", 0.6), (w(14, "trovão"), "boom", 0.9))

    # ===================================================================== 15. ran to the fire; it all rained at once; fire out! (L15)
    t = B0[15]
    tc = w(15, "choveu") - 0.1
    ta = w(15, "apagou") - 0.1
    clear(t)
    P["grill"].at(t, 0, x=760, y=G, s=1.0, fogo=1.0)
    put("beto", t, 100, expr="effort", **ARMS_UP)
    A["beto"].at(t + 0.05, tc - t - 0.1, "lin", x=470)
    P["nuv0"].at(t, 0, x=100, y=G - 1050, s=1.8, dark=1.0, rain=0.0, thunder=0.0)
    P["nuv0"].at(t + 0.05, tc - t - 0.1, "lin", x=600)
    P["nuv0"].at(tc, 0.2, rain=1.0, thunder=1.0)
    P["grill"].at(ta, 0.4, fogo=0.0)
    f.effect(ta + 0.2, "sparkle", B1[15] - ta, x=760, y=G - 500, s=1.2)
    sh(t, B1[15], "party", two(520, z=0.95), two(560, z=1.0), cast=["beto"])
    ui(pow_(ta, B1[15], "APAGOU!"))
    sfx((t + 0.1, "whoosh", 0.6), (tc, "boom", 0.7), (ta + 0.2, "ding", 0.7))

    # ===================================================================== 16. the town clapped; the mayor gave me a medal (L16)
    t = B0[16]
    m = w(16, 5) - 0.1
    clear(t)
    for i, (n, x) in enumerate((("e1", 160), ("e3", 400), ("e5", 650), ("e6", 900))):
        put(n, t, x, s=0.9, expr="joy", flip=1 if x < 540 else -1, **CLAP)
        for j in range(int((m - t) / 0.3)):
            A[n].at(t + 0.3 * j, 0.12, armL=60 if j % 2 else 80, armR=60 if j % 2 else 80)
    sh(t, m, "party", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e6"])
    ui(tag(w(16, "palma"), m, "A CIDADE BATEU PALMA"))
    put("empresario", m, 330, expr="proud", **POINT)
    put("beto", m, 700, expr="proud", flip=-1, **FISTS)
    P["medal"].at(w(16, "medalha"), 0, x=700, y=G - 400, s=1.0)
    f.effect(w(16, "medalha"), "shine", B1[16] - w(16, "medalha"), x=700, y=G - 370, s=0.8)
    sh(m, B1[16], "party", two(520, z=1.1), two(520, z=1.15), cast=["empresario", "beto"])
    ui(tag(w(16, "medalha"), B1[16], "UMA MEDALHA"))
    sfx((t + 0.1, "laugh_crowd", 0.4), (w(16, "medalha"), "ding", 0.8))

    # ===================================================================== 17. Bruna came and hugged me. And my cloud... vanished (L17)
    t = B0[17]
    th = w(17, "abraço") - 0.3
    tv = w(17, "sumiu") - 0.1
    clear(t)
    put("beto", t, 330, expr="sad")
    nuv(0, t, "beto", 330, dark=0.5)
    put("bruna", t, 900, expr="love", flip=-1)
    A["bruna"].at(t + 0.2, th - t - 0.2, "ease", x=620)
    sh(t, th, "party", two(500, z=1.1), two(500, z=1.15), cast=["beto", "bruna"])
    lab(0, w(17, "bruna"), "BRUNA", 900, n="bruna")
    labto(0, t + 0.2, th, 620)
    ROT[0].at(th, 0, x=-3000)
    put("beto", th, 470, expr="shock", **HUG_L)
    put("bruna", th, 610, expr="love", **HUG_R)
    nuv(0, th, "beto", 470, dark=0.5)
    P["nuv0"].at(tv, 0.3, s=0.01)
    P["nuv0"].at(tv + 0.35, 0, x=-3000)
    f.effect(th + 0.1, "hearts", B1[17] - th, x=540, y=G - 760, s=1.0)
    f.effect(tv, "sparkle", 0.8, x=470, y=G - 900, s=1.0)
    sh(th, B1[17], "party", two(540, z=1.25), two(540, z=1.3), cast=["beto", "bruna"])
    sfx((th, "ding", 0.5), (tv, "ding", 0.7))

    # ===================================================================== 18. in its place, a rainbow (L18)
    t = B0[18]
    ta = w(18, "arco-íris") - 0.3
    clear(t)
    put("beto", t, 470, expr="joy", **HUG_L)
    put("bruna", t, 610, expr="love", **HUG_R)
    P["arco"].at(t, 0, x=540, y=G - 300, s=1.6, a=0.0)
    P["arco"].at(ta, 0.6, a=1.0)
    sh(t, B1[18], "party", two(540, z=0.95), two(540, z=1.0), cast=["beto", "bruna"])
    ui(pow_(ta + 0.3, B1[18], "ARCO-ÍRIS!"))
    sfx((ta, "ding", 0.8))

    # ===================================================================== 19. Alfredo? for the first time, a cloud over him (L19)
    t = B0[19]
    tn = w(19, "nuvem") - 0.2
    clear(t)
    put("alfredo", t, 540, expr="smug")
    sol(t, "alfredo", 540)
    P["sol0"].at(tn, 0, x=-3000)
    nuv(1, tn, "alfredo", 540, dark=0.6, rain=0.0)
    P["nuv1"].at(tn, 0, s=0.05)
    P["nuv1"].at(tn + 0.02, 0.4, "back", s=0.7)
    A["alfredo"].at(tn, 0.2, expr="shock")
    sh(t, B1[19], "party", cl(540, "alfredo", 1.2), cl(540, "alfredo", 1.35), cast=["alfredo"])
    ui(tag(w(19, "primeira"), B1[19], "PELA PRIMEIRA VEZ"))
    sfx((tn, "whoosh", 0.6))

    # ===================================================================== 20. and it rained right on the barbecue (L20)
    t = B0[20]
    tc = w(20, "choveu") - 0.1
    clear(t)
    P["grill"].at(t, 0, x=700, y=G, s=1.0, fogo=0.0)
    put("alfredo", t, 340, expr="shock", **ARMS_UP)
    P["nuv1"].at(t, 0, x=700, y=G - 800, s=0.9, dark=0.8, rain=0.0)
    P["nuv1"].at(tc, 0.2, rain=1.0)
    A["alfredo"].at(tc + 0.2, 0.2, expr="cry")
    sh(t, B1[20], "party", two(520, z=1.05), two(520, z=1.1), cast=["alfredo"])
    ui(tag(w(20, "churrasco"), B1[20], "NO CHURRASCO"))
    sfx((tc, "whoosh", 0.4), (tc + 0.3, "laugh_crowd", 0.6))

    # ===================================================================== 21. how many times did it rain on you this month? (L21)
    t = B0[21]
    clear(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    P["arco"].at(t, 0, x=540, y=G - 400, s=1.5, a=1.0)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "JÁ CHOVEU EM VOCÊ?"))
    sfx((w(21, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUANTAS VEZES?")))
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
