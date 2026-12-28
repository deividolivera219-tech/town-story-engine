"""'Gelo', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice gelo && python -m toon2d.beto_voice gelo      word timings
python -m toon2d.gelo --check                                            check_*.jpg
python -m toon2d.gelo                                                    out.mp4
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
from . import seis_art as SX
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "gelo")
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
    SX.looks(LOOKS)
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "leticia_v1", "leticia_v2", "leticia_v3", "leticia_glow", "alfredo_v", "alfredo_r", "alfredo_a", "beto_careca", "alfredo_careca", "alfredo_bone", "alfredo_fio", "leticia_torta", "e3_v", "professora_v", "alfredo_gorro", "alfredo_pirata", "alfredo_peruca", "empresario_careca", "e8_cabelao", "bombeiro", "juiz", "ladrao", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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
        suj0=f.prop("suj0", SX.sujeira, x=-3000, y=G, s=1.0, hh=1.0, n=0.0, seed=0.0, mont=0.0, k=-1.0, z=964),
        suj1=f.prop("suj1", SX.sujeira, x=-3000, y=G, s=1.0, hh=1.0, n=0.0, seed=1.0, mont=0.0, k=-1.0, z=964),
        suj2=f.prop("suj2", SX.sujeira, x=-3000, y=G, s=1.0, hh=1.0, n=0.0, seed=2.0, mont=0.0, k=-1.0, z=964),
        it0=f.prop("it0", SX.lixo1, x=-3000, y=G, s=1.0, k=0.0, rot=0.0, z=966),
        it1=f.prop("it1", SX.lixo1, x=-3000, y=G, s=1.0, k=0.0, rot=0.0, z=966),
        it2=f.prop("it2", SX.lixo1, x=-3000, y=G, s=1.0, k=0.0, rot=0.0, z=966),
        it3=f.prop("it3", SX.lixo1, x=-3000, y=G, s=1.0, k=0.0, rot=0.0, z=966),
        truck2=f.prop("truck2", SX.caminhao_lixo, x=-3000, y=G, s=1.0, flip=1, ph=0.0, z=250),
        dog2=f.prop("dog2", PR.cachorro, x=-3000, y=G, s=1.0, wag=0.0, flip=1, z=0),
        gel0=f.prop("gel0", SX.gelo, x=-3000, y=G, s=1.0, hh=1.0, lvl=0.0, ph=0.0, z=964),
        gel1=f.prop("gel1", SX.gelo, x=-3000, y=G, s=1.0, hh=1.0, lvl=0.0, ph=0.0, z=964),
        gel2=f.prop("gel2", SX.gelo, x=-3000, y=G, s=1.0, hh=1.0, lvl=0.0, ph=0.0, z=964),
        cubo=f.prop("cubo", SX.cubo, x=-3000, y=G, s=1.0, z=966),
        pingo=f.prop("pingo", SX.pingo, x=-3000, y=G, s=1.0, ph=0.0, z=966),
        agas=f.prop("agas", SX.agasalho, x=-3000, y=G, s=1.0, hh=1.0, z=963),
        esp0=f.prop("esp0", SX.espinhas, x=-3000, y=G, s=1.0, hh=1.0, n=0.0, nariz=0.0, testa=0.0, glow=0.0, z=964),
        esp1=f.prop("esp1", SX.espinhas, x=-3000, y=G, s=1.0, hh=1.0, n=0.0, nariz=0.0, testa=0.0, glow=0.0, z=964),
        esp2=f.prop("esp2", SX.espinhas, x=-3000, y=G, s=1.0, hh=1.0, n=0.0, nariz=0.0, testa=0.0, glow=0.0, z=964),
        camf=f.prop("camf", SX.camera_foto, x=-3000, y=G, s=1.0, flash=0.0, flip=1, z=100),
        qfoto=f.prop("qfoto", SX.quadro_foto, x=-3000, y=G, s=1.0, a=1.0, z=-90),
        masc=f.prop("masc", SX.mascara, x=-3000, y=G, s=1.0, hh=1.0, z=964),
        saco=f.prop("saco", SX.saco, x=-3000, y=G, s=1.0, z=150),
        tel0=f.prop("tel0", SX.tela, x=-3000, y=G, s=1.0, hh=1.0, glow=1.0, rot=0.0, z=964),
        tel1=f.prop("tel1", SX.tela, x=-3000, y=G, s=1.0, hh=1.0, glow=1.0, rot=0.0, z=964),
        celu=f.prop("celu", SX.celu, x=-3000, y=G, s=1.0, rot=0.0, kind=0.0, z=966),
        pipa=f.prop("pipa", SX.pipa, x=-3000, y=G, s=1.0, ph=0.0, hx=-3000.0, hy=0.0, z=-50),
        lago=f.prop("lago", SX.lago, x=-3000, y=G, s=1.0, w=900.0, ph=0.0, z=900),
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

    bal("goi", "OI! BOM DIA!")
    bal("gbom", "BOM DIA!")
    bal("gdecl", "LETÍCIA, EU|GOSTO DE VOCÊ!")
    bal("gdai", "TÁ. E DAÍ?")
    bal("gobg", "OBRIGADO.")
    bal("gvaleu", "VALEU.")
    bal("gabr", "ALGUÉM DÁ UM|ABRAÇO NELES?")
    RULES = []
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)
    PHONE = dict(hold=BZ.celular, **HOLD)
    for k in ("gel0", "gel1", "gel2", "pingo"):
        P[k].at(0, 0, ph=0.0)
        P[k].at(0.01, END, "lin", ph=END)

    def ice(j, t, n, x, lvl, d=0.0, s=1.0):
        P["gel%d" % j].at(t, d, "ease", x=x, y=G, s=s, hh=H[n], lvl=float(lvl))

    def shiver(n, t0, t1, p=0.12):
        for j in range(int((t1 - t0) / p)):
            A[n].at(t0 + p * j, 0.06, lean=4 if j % 2 else -4)

    def wave(n, t0, t1, p=0.35):
        for j in range(int((t1 - t0) / p)):
            A[n].at(t0 + p * j, 0.15, armR=165 if j % 2 else 130, elbR=30 if j % 2 else 0)

    def scene(t):
        clear(t)

    # ===================================================================== 0. hook: if you're cold to people you turn to ice: foot, leg, whole body (L0)
    t = B0[0]
    m = w(0, 10) - 0.1
    m2 = w(0, 16) - 0.1
    scene(t)
    put("e3", t, 250, expr="joy", armR=150, elbR=10)
    A["e3"].at(t, 0.5, "lin", x=380)
    wave("e3", t, m)
    put("e5", t, 740, expr="smug", flip=1)
    ice(0, t, "e5", 740, 0.0)
    ice(0, w(0, "gelo"), "e5", 740, 0.12, d=0.25)
    f.shake(w(0, "gelo"), 0.25, 9)
    sh(t, m, "bairro", two(540, z=1.12), two(540, z=1.18), cast=["e3", "e5"])
    bub("goi", t + 0.1, w(0, "frio"), 360, 560)
    RULES.append(rule(0.05, B1[0], "SER FRIO = VIRAR GELO"))
    ui(tag(w(0, "frio"), m, "VIRA GELO"))
    put("e5", m, 540, expr="shock")
    ice(0, m, "e5", 540, 0.12)
    ice(0, w(0, "perna") - 0.2, "e5", 540, 0.45, d=0.4)
    sh(m, m2, "bairro", (540, G - 160, 1.6), (540, G - 220, 1.6), cast=["e5"])
    ui(tag(w(0, "pé"), w(0, "perna"), "PRIMEIRO O PÉ"))
    ui(tag(w(0, "perna"), m2, "DEPOIS A PERNA"))
    ice(0, m2, "e5", 540, 0.45)
    ice(0, w(0, "corpo") - 0.2, "e5", 540, 1.0, d=0.5)
    A["e5"].at(w(0, "corpo"), 0.2, expr="shock")
    f.shake(w(0, "corpo") + 0.3, 0.3, 12)
    sh(m2, B1[0], "bairro", two(540, z=1.1), two(540, z=1.16), cast=["e5"])
    ui(pow_(w(0, "inteiro"), B1[0], "CORPO INTEIRO!"))
    sfx((t + 0.1, "ui_pop", 0.5), (w(0, "gelo"), "zap", 0.5), (w(0, "perna"), "zap", 0.5), (w(0, "corpo"), "zap", 0.7))

    # ===================================================================== 1. the bus conductor never says good morning: feet frozen to the floor (L1)
    t = B0[1]
    m = w(1, 8) - 0.1
    scene(t)
    put("e4", t, 330, expr="happy")
    wave("e4", t, m)
    put("homem", t, 740, expr="smug", flip=1)
    ice(0, t, "homem", 740, 0.12)
    sh(t, m, "onibus_dentro", two(540, z=1.12), two(540, z=1.18), cast=["e4", "homem"])
    bub("gbom", t + 0.1, m, 360, 560)
    ui(tag(w(1, "cobrador"), m, "O COBRADOR"))
    put("homem", m, 540, expr="effort")
    ice(0, m, "homem", 540, 0.14)
    shiver("homem", m, B1[1])
    sh(m, B1[1], "onibus_dentro", (540, G - 200, 1.5), (540, G - 220, 1.55), cast=["homem"])
    ui(tag(w(1, "pés"), B1[1], "PÉS CONGELADOS"))
    sfx((t + 0.1, "ui_pop", 0.5), (w(1, "congelados"), "zap", 0.5))

    # ===================================================================== 2. my neighbour ignores everyone; her nose drips like a popsicle (L2)
    t = B0[2]
    m = w(2, 6) - 0.1
    scene(t)
    put("e1", t, 330, expr="happy")
    wave("e1", t, m)
    put("e8_cabelao", t, 740, expr="smug", flip=1)
    sh(t, m, "bairro", two(540, z=1.12), two(540, z=1.18), cast=["e1", "e8_cabelao"])
    ui(tag(w(2, "vizinha"), w(2, "ignora"), "A VIZINHA"))
    ui(tag(w(2, "ignora"), m, "IGNORA TODO MUNDO"))
    put("e8_cabelao", m, 540, expr="smug")
    P["pingo"].at(m, 0, x=540, y=G - 378 * H["e8_cabelao"], s=1.0)
    sh(m, B1[2], "bairro", cl(540, "e8_cabelao", 1.6), cl(540, "e8_cabelao", 1.75), cast=["e8_cabelao"])
    ui(tag(w(2, "pingando"), B1[2], "IGUAL PICOLÉ"))
    sfx((w(2, "nariz"), "ui_pop", 0.4), (w(2, "picolé"), "laugh_crowd", 0.5))

    # ===================================================================== 3. me, Beto: I'm warm; I chat with everyone, even the doorman (L3)
    t = B0[3]
    m = w(3, 8) - 0.1
    scene(t)
    put("beto", t, 540, expr="joy")
    f.effect(w(3, "quentinho"), "shine", m - w(3, "quentinho"), x=540, y=G - 300, s=1.2)
    sh(t, m, "bairro", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ui(tag(w(3, "quentinho"), m, "QUENTINHO"))
    ROT[0].at(m, 0, x=-3000)
    P["door"].at(m, 0, x=820, y=G, s=1.0, lock=0.0, open=0.0)
    put("beto", m, 380, expr="happy", **POINT)
    put("homem", m, 700, expr="joy", flip=-1)
    sh(m, B1[3], "house_simple", two(540, z=1.12), two(540, z=1.18), cast=["beto", "homem"])
    ui(tag(w(3, "porteiro"), B1[3], "ATÉ COM O PORTEIRO"))
    sfx((w(3, "quentinho"), "ding", 0.6), (w(3, "porteiro"), "ding", 0.4))

    # ===================================================================== 4. Alfredo: scarf, beanie and three coats, because he cares about nobody (L4)
    t = B0[4]
    m = w(4, 11) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="effort")
    P["agas"].at(t, 0, x=540, y=G, s=1.0, hh=H["alfredo"])
    shiver("alfredo", t, m)
    sh(t, m, "bairro", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    lab(1, w(4, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[1].at(w(4, "cachecol"), 0, x=-3000)
    ui(tag(w(4, "cachecol"), w(4, "três"), "CACHECOL E GORRO"))
    ui(tag(w(4, "três"), m, "3 CASACOS"))
    put("e3", m, 330, expr="happy")
    wave("e3", m, B1[4])
    put("alfredo", m, 740, expr="smug", flip=1)
    P["agas"].at(m, 0, x=740, y=G, s=1.0, hh=H["alfredo"])
    sh(m, B1[4], "bairro", two(540, z=1.12), two(540, z=1.18), cast=["e3", "alfredo"])
    ui(tag(w(4, "liga"), B1[4], "NÃO LIGA PRA NINGUÉM"))
    sfx((w(4, "casacos"), "laugh_crowd", 0.4), (w(4, "ninguém"), "ui_error", 0.4))

    # ===================================================================== 5. the only way to thaw someone: a real hug (L5)
    t = B0[5]
    m = w(5, 9) - 0.1
    scene(t)
    put("e5", t, 620, expr="shock")
    ice(0, t, "e5", 620, 1.0)
    put("e3", t, 300, expr="love")
    sh(t, m, "praca", two(500, z=1.1), two(500, z=1.15), cast=["e5", "e3"])
    ui(tag(w(5, "descongelar"), m, "COMO DESCONGELAR?"))
    put("e3", m, 470, expr="love", **HUG_L)
    put("e5", m, 610, expr="shock", **HUG_R)
    ice(0, m, "e5", 610, 1.0)
    ice(0, w(5, "abraço"), "e5", 610, 0.0, d=0.8)
    A["e5"].at(w(5, "abraço") + 0.6, 0.2, expr="joy")
    f.effect(w(5, "abraço") + 0.4, "hearts", B1[5] - w(5, "abraço"), x=540, y=G - 760, s=1.0)
    sh(m, B1[5], "praca", two(540, z=1.2), two(540, z=1.28), cast=["e3", "e5"])
    RULES.append(rule(w(5, "abraço"), B1[5], "ABRAÇO = DESCONGELA"))
    sfx((w(5, "abraço"), "ding", 0.6))

    # ===================================================================== 6. I liked Letícia; sent her "good morning" every day for a month (L6)
    t = B0[6]
    m = w(6, 4) - 0.1
    scene(t)
    put("beto", t, 330, expr="love")
    put("leticia", t, 760, expr="smug", flip=-1)
    f.effect(t + 0.1, "hearts", m - t, x=330, y=G - 760, s=0.9)
    sh(t, m, "escola", two(540, z=1.1), two(540, z=1.15), cast=["beto", "leticia"])
    lab(1, w(6, "letícia"), "LETÍCIA", 760, n="leticia")
    ROT[1].at(m, 0, x=-3000)
    put("beto", m, 540, expr="happy", **PHONE)
    sh(m, B1[6], "quarto", cl(540, "beto", 1.3), cl(540, "beto", 1.35), cast=["beto"])
    ui(BZ.chat(w(6, 5), B1[6], "LETÍCIA", [("BOM DIA!", w(6, 5), 1), ("BOM DIA!", w(6, 8), 1),
                                              ("BOM DIA!", w(6, 10), 1), ("BOM DIA!", w(6, 12), 1)]))
    ui(tag(w(6, "mês"), B1[6], "1 MÊS"))
    sfx((w(6, 5), "ui_pop", 0.4), (w(6, 8), "ui_pop", 0.4), (w(6, 10), "ui_pop", 0.4), (w(6, 12), "ui_pop", 0.4))

    # ===================================================================== 7. she never replied, and her finger started to freeze (L7)
    t = B0[7]
    m = w(7, 3) - 0.1
    scene(t)
    put("beto", t, 540, expr="sad", **PHONE)
    sh(t, m, "quarto", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    ui(tag(t + 0.1, m, "SEM RESPOSTA"))
    put("leticia", m, 540, expr="smug", **PHONE)
    P["cubo"].at(m, 0, x=-3000)
    P["cubo"].at(w(7, "congelar") - 0.2, 0, x=600, y=G - 300 * H["leticia"], s=0.2)
    P["cubo"].at(w(7, "congelar") - 0.2, 0.4, "back", s=0.8)
    sh(m, B1[7], "escola", cl(560, "leticia", 1.35), cl(580, "leticia", 1.5), cast=["leticia"])
    ui(tag(w(7, "dedo"), B1[7], "O DEDO CONGELANDO"))
    sfx((t + 0.1, "ui_error", 0.4), (w(7, "congelar"), "zap", 0.5))

    # ===================================================================== 8. I declared myself in front of the school: "Ok. So what?" (L8)
    t = B0[8]
    scene(t)
    put("beto", t, 380, expr="love", **PLEAD)
    put("leticia", t, 700, expr="smug", flip=-1)
    for n, x in (("e1", 80), ("e3", 1000)):
        put(n, t, x, s=0.9, expr="shock", flip=1 if x < 540 else -1)
    A["beto"].at(w(8, 14), 0.2, expr="shock")
    sh(t, B1[8], "escola", two(540, z=1.05), two(540, z=1.12), cast=["beto", "leticia", "e1", "e3"])
    bub("gdecl", w(8, "declarei"), w(8, 13), 400, 560)
    bub("gdai", w(8, 14), B1[8], 680, 560, side=-1)
    sfx((w(8, "declarei"), "ui_pop", 0.5), (w(8, 14), "ui_error", 0.6))

    # ===================================================================== 9. on the spot she became an ice statue, head to toe (L9)
    t = B0[9]
    m = w(9, 8) - 0.1
    scene(t)
    put("leticia", t, 540, expr="smug")
    ice(0, t, "leticia", 540, 0.0)
    ice(0, w(9, "virou"), "leticia", 540, 1.0, d=0.5)
    A["leticia"].at(w(9, "virou") + 0.3, 0.1, expr="shock")
    f.shake(w(9, "virou") + 0.4, 0.4, 14)
    sh(t, m, "escola", cl(540, "leticia", 1.25), cl(540, "leticia", 1.35), cast=["leticia"])
    ui(pow_(w(9, "estátua"), m, "ESTÁTUA DE GELO!"))
    put("leticia", m, 540, expr="shock")
    ice(0, m, "leticia", 540, 1.0)
    sh(m, B1[9], "escola", (540, G - 520, 1.6), (540, G - 160, 1.6), cast=["leticia"])
    ui(tag(w(9, "cabeça"), B1[9], "DA CABEÇA AOS PÉS"))
    sfx((w(9, "virou"), "zap", 0.8))

    # ===================================================================== 10. Alfredo laughed at her and froze too: two popsicles in the yard (L10)
    t = B0[10]
    m = w(10, 7) - 0.1
    scene(t)
    put("leticia", t, 330, expr="shock")
    ice(0, t, "leticia", 330, 1.0)
    put("alfredo", t, 740, expr="joy", flip=-1, **POINT)
    ice(1, t, "alfredo", 740, 0.0)
    ice(1, w(10, "congelou"), "alfredo", 740, 1.0, d=0.5)
    A["alfredo"].at(w(10, "congelou") + 0.3, 0.1, expr="shock")
    f.shake(w(10, "congelou") + 0.4, 0.3, 12)
    sh(t, m, "escola", two(540, z=1.1), two(540, z=1.15), cast=["leticia", "alfredo"])
    ui(tag(w(10, "riu"), w(10, "congelou"), "O ALFREDO RIU"))
    ui(tag(w(10, "congelou"), m, "CONGELOU TAMBÉM"))
    for n, x, j in (("leticia", 360, 0), ("alfredo", 720, 1)):
        put(n, m, x, expr="shock")
        ice(j, m, n, x, 1.0)
    sh(m, B1[10], "escola", two(540, z=0.95), two(540, z=1.0), cast=["leticia", "alfredo"])
    ui(tag(w(10, "picolé"), B1[10], "IGUAL PICOLÉ"))
    sfx((w(10, "riu"), "laugh_crowd", 0.4), (w(10, "congelou"), "zap", 0.7), (w(10, "picolé"), "laugh_crowd", 0.5))

    # ===================================================================== 11. the principal asked someone to hug them; nobody would (L11)
    t = B0[11]
    m = w(11, 9) - 0.1
    scene(t)
    put("diretora", t, 540, expr="worried", **PLEAD)
    sh(t, m, "escola", cl(540, "diretora", 1.3), cl(540, "diretora", 1.4), cast=["diretora"])
    bub("gabr", t + 0.1, m, 540, 520)
    for n, x in (("e1", 250), ("e3", 540), ("e4", 830)):
        put(n, m, x, s=0.95, expr="angry", flip=-1 if x < 540 else 1)
    sh(m, B1[11], "escola", two(540, z=1.0), two(540, z=1.05), cast=["e1", "e3", "e4"])
    ui(pow_(w(11, "ninguém"), B1[11], "NINGUÉM QUIS!"))
    sfx((t + 0.1, "ui_pop", 0.5), (w(11, "ninguém"), "ui_error", 0.6))

    # ===================================================================== 12. Bruna, Alfredo's sister, hugged her brother though shaking with cold (L12)
    t = B0[12]
    m = w(12, 7) - 0.1
    scene(t)
    put("alfredo", t, 360, expr="shock")
    ice(1, t, "alfredo", 360, 1.0)
    put("bruna", t, 1200, expr="worried", flip=-1)
    A["bruna"].at(t + 0.05, m - t - 0.2, "lin", x=760)
    sh(t, m, "escola", two(540, z=1.05), two(540, z=1.1), cast=["alfredo", "bruna"])
    lab(1, w(12, "bruna"), "BRUNA", 760, n="bruna")
    ui(tag(w(12, "irmã"), m, "IRMÃ DO ALFREDO"))
    ROT[1].at(m, 0, x=-3000)
    put("alfredo", m, 470, expr="shock")
    ice(1, m, "alfredo", 470, 1.0)
    put("bruna", m, 660, expr="effort", **HUG_R)
    shiver("bruna", m, B1[12])
    sh(m, B1[12], "escola", two(540, z=1.2), two(540, z=1.28), cast=["alfredo", "bruna"])
    ui(tag(w(12, "tremendo"), B1[12], "TREMENDO DE FRIO"))
    sfx((w(12, "abraçou"), "ding", 0.5))

    # ===================================================================== 13. the ice began to melt; Alfredo thawed out, sneezing non-stop (L13)
    t = B0[13]
    m = w(13, 6) - 0.1
    scene(t)
    put("alfredo", t, 470, expr="shock")
    put("bruna", t, 660, expr="effort", **HUG_R)
    ice(1, t, "alfredo", 470, 1.0)
    ice(1, w(13, "derreter") - 0.5, "alfredo", 470, 0.0, d=1.2)
    f.effect(w(13, "derreter"), "sparkle", m - w(13, "derreter"), x=470, y=G - 300, s=1.0)
    sh(t, m, "escola", two(540, z=1.2), two(540, z=1.28), cast=["alfredo", "bruna"])
    ui(tag(w(13, "derreter"), m, "DERRETENDO"))
    put("alfredo", m, 540, expr="effort")
    for j in range(4):
        tt = w(13, "espirrando") - 0.3 + 0.45 * j
        A["alfredo"].at(tt, 0.1, lean=25, expr="effort")
        A["alfredo"].at(tt + 0.15, 0.15, lean=0)
    sh(m, B1[13], "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    ui(pow_(w(13, "espirrando"), B1[13], "ATCHIM! ATCHIM!"))
    sfx((w(13, "derreter"), "ding", 0.5), (w(13, "espirrando"), "laugh_crowd", 0.5))

    # ===================================================================== 14. he looked at Bruna: "Thank you." First time anyone heard that from him (L14)
    t = B0[14]
    m = w(14, 7) - 0.1
    scene(t)
    put("alfredo", t, 380, expr="moved")
    put("bruna", t, 700, expr="happy", flip=-1)
    sh(t, m, "escola", two(540, z=1.15), two(540, z=1.2), cast=["alfredo", "bruna"])
    bub("gobg", w(14, 6), m, 400, 560)
    for n, x in (("e1", 200), ("e3", 540), ("e4", 880)):
        put(n, m, x, s=0.95, expr="shock", flip=1 if x < 540 else -1)
    sh(m, B1[14], "escola", two(540, z=1.0), two(540, z=1.05), cast=["e1", "e3", "e4"])
    ui(pow_(w(14, "primeira"), B1[14], "PRIMEIRA VEZ!"))
    sfx((w(14, 6), "ding", 0.6), (w(14, "primeira"), "ui_pop", 0.5))

    # ===================================================================== 15. Letícia stayed frozen; nobody wanted to hug her (L15)
    t = B0[15]
    scene(t)
    put("leticia", t, 540, expr="shock")
    ice(0, t, "leticia", 540, 1.0)
    for n, x0, x1 in (("e1", 300, -200), ("e4", 780, 1300)):
        put(n, t, x0, s=0.95, expr="smug", flip=-1 if x1 < x0 else 1)
        A[n].at(t + 0.3, B1[15] - t - 0.3, "lin", x=x1)
    sh(t, B1[15], "escola", two(540, z=1.0), two(540, z=1.05), cast=["leticia", "e1", "e4"])
    ui(tag(w(15, "continuou"), w(15, "ninguém"), "CONTINUOU CONGELADA"))
    ui(tag(w(15, "ninguém"), B1[15], "NINGUÉM QUIS"))
    sfx((w(15, "ninguém"), "ui_error", 0.4))

    # ===================================================================== 16. so I hugged her; she thawed, looked at me: "Cheers." and left (L16)
    t = B0[16]
    m = w(16, 5) - 0.1
    scene(t)
    put("beto", t, 420, expr="love", **HUG_L)
    put("leticia", t, 610, expr="shock", **HUG_R)
    ice(0, t, "leticia", 610, 1.0)
    ice(0, t + 0.3, "leticia", 610, 0.0, d=m - t - 0.4)
    sh(t, m, "escola", two(540, z=1.2), two(540, z=1.28), cast=["beto", "leticia"])
    ui(tag(w(16, "abracei"), m, "EU ABRACEI"))
    put("beto", m, 380, expr="happy")
    put("leticia", m, 700, expr="neutral", flip=-1)
    A["leticia"].at(w(16, "embora") - 0.1, 0.1, flip=1)
    A["leticia"].at(w(16, "embora"), B1[16] - w(16, "embora"), "lin", x=1300)
    A["beto"].at(w(16, "embora"), 0.2, expr="sad")
    sh(m, B1[16], "escola", two(540, z=1.12), two(540, z=1.18), cast=["beto", "leticia"])
    bub("gvaleu", w(16, 10), w(16, "embora"), 680, 560, side=-1)
    sfx((w(16, 10), "ui_pop", 0.5), (w(16, "embora"), "whoosh", 0.4))

    # ===================================================================== 17. my arm stayed frozen for a week (L17)
    t = B0[17]
    scene(t)
    put("beto", t, 540, expr="sad")
    P["cubo"].at(t, 0, x=650, y=G - 260 * H["beto"], s=1.3)
    shiver("beto", t, B1[17])
    sh(t, B1[17], "bairro", cl(560, "beto", 1.35), cl(560, "beto", 1.45), cast=["beto"])
    ui(tag(w(17, "braço"), w(17, "semana"), "BRAÇO CONGELADO"))
    ui(tag(w(17, "semana"), B1[17], "1 SEMANA"))
    sfx((w(17, "congelado"), "zap", 0.4))

    # ===================================================================== 18. but Bruna warmed it holding my hand; she still hasn't let go (L18)
    t = B0[18]
    m = w(18, 9) - 0.1
    scene(t)
    put("beto", t, 470, expr="shock", armR=25)
    put("bruna", t, 610, expr="love", flip=-1, armR=25)
    P["cubo"].at(t, 0, x=560, y=G - 260 * H["beto"], s=1.0)
    P["cubo"].at(w(18, "esquentou"), 0.8, s=0.0)
    A["beto"].at(w(18, "esquentou") + 0.6, 0.2, expr="love")
    f.effect(w(18, "esquentou"), "hearts", B1[18] - w(18, "esquentou"), x=540, y=G - 760, s=1.0)
    sh(t, m, "praca", two(540, z=1.2), two(540, z=1.28), cast=["beto", "bruna"])
    ui(tag(w(18, "mão"), m, "SEGURANDO A MÃO"))
    sh(m, B1[18], "praca_noite", two(540, z=1.15), two(540, z=1.2), cast=["beto", "bruna"])
    ui(tag(w(18, "hoje"), B1[18], "ATÉ HOJE"))
    sfx((w(18, "esquentou"), "ding", 0.6), (w(18, "soltou"), "ding", 0.4))

    # ===================================================================== 19. and you, frozen anyone this month? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "JÁ CONGELOU ALGUÉM?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="JÁ CONGELOU ALGUÉM?")))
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
