"""'Último Pedaço', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice pizza && python -m toon2d.beto_voice pizza      word timings
python -m toon2d.pizza --check                                            check_*.jpg
python -m toon2d.pizza                                                    out.mp4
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
from . import sete_art as Z
from . import oito_art as Z8
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "pizza")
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
    Z.looks(LOOKS)
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "leticia_v1", "leticia_v2", "leticia_v3", "leticia_glow", "alfredo_v", "alfredo_r", "alfredo_a", "beto_careca", "alfredo_careca", "alfredo_bone", "alfredo_fio", "leticia_torta", "e3_v", "professora_v", "alfredo_gorro", "alfredo_pirata", "alfredo_peruca", "empresario_careca", "e8_cabelao", "bombeiro", "juiz", "ladrao", "alfredo_ouro", "beto_ouro", "e2_ouro", "beto_azul", "homem_pedra", "alfredo_pedra", "e1_pedra", "e2_pedra", "e3_pedra", "e4_pedra", "e5_pedra", "e6_pedra", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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
        qfoto=f.prop("qfoto", SX.quadro_foto, x=-3000, y=G, s=1.0, a=1.0, aviso=1.0, z=-90),
        masc=f.prop("masc", SX.mascara, x=-3000, y=G, s=1.0, hh=1.0, z=964),
        saco=f.prop("saco", SX.saco, x=-3000, y=G, s=1.0, z=150),
        tel0=f.prop("tel0", SX.tela, x=-3000, y=G, s=1.0, hh=1.0, glow=1.0, rot=0.0, z=964),
        tel1=f.prop("tel1", SX.tela, x=-3000, y=G, s=1.0, hh=1.0, glow=1.0, rot=0.0, z=964),
        celu=f.prop("celu", SX.celu, x=-3000, y=G, s=1.0, rot=0.0, kind=0.0, z=966),
        pipa=f.prop("pipa", SX.pipa, x=-3000, y=G, s=1.0, ph=0.0, hx=-3000.0, hy=0.0, z=-50),
        zz1=f.prop("zz1", PR.zzz, x=-3000, y=G, s=1.0, ph=0.0, a=1.0, z=900),
        zz2=f.prop("zz2", PR.zzz, x=-3000, y=G, s=1.0, ph=0.0, a=1.0, z=900),
        zz3=f.prop("zz3", PR.zzz, x=-3000, y=G, s=1.0, ph=0.0, a=1.0, z=900),
        lago=f.prop("lago", SX.lago, x=-3000, y=G, s=1.0, w=900.0, ph=0.0, z=970),
        notas=f.prop("notas", AN.notas, x=-3000, y=G + 40, s=1.0, n=0.0, ph=0.0, z=350),
        aura0=f.prop("aura0", Z.aura, x=-3000, y=G, s=1.0, hh=1.0, col=float(Z.GOLD), ph=0.0, a=1.0, z=-20),
        aura1=f.prop("aura1", Z.aura, x=-3000, y=G, s=1.0, hh=1.0, col=float(Z.GOLD), ph=0.0, a=1.0, z=-20),
        leit=f.prop("leit", Z.leitor, x=-3000, y=G, s=1.0, hh=1.0, flip=1.0, z=60),
        ener=f.prop("ener", Z.energia, x=-3000, y=G, s=1.0, ph=0.0, col=float(Z.SKY), a=1.0, z=400),
        raio0=f.prop("raio0", Z.raio, x=-3000, y=G, s=1.0, x2=0.0, y2=0.0, w=90.0, ph=0.0, col=float(Z.SKY), a=1.0, z=400),
        bon=f.prop("bon", Z.boneca, x=-3000, y=G, s=1.0, turn=1.0, laugh=0.0, ph=0.0, z=-400),
        ninho=f.prop("ninho", Z.ninho, x=-3000, y=G, s=1.0, ph=0.0, z=70),
        placa=f.prop("placa", Z.placa, x=-3000, y=G, s=1.0, txt="TORNEIO DE GRITOS", col=float(0xE03131), z=-600),
        paog=f.prop("paog", Z.pao, x=-3000, y=G, s=1.0, rot=0.0, z=100),
        timer=f.prop("timer", Z8.timer, x=-3000, y=G, s=1.0, v=10.0, a=1.0, z=980),
        senha=f.prop("senha", Z8.senha, x=-3000, y=G, s=1.0, txt="", st=0.0, a=1.0, z=980),
        pizza=f.prop("pizza", Z8.pizza, x=-3000, y=G, s=1.0, n=8.0, half=0.0, z=210),
        fcam=f.prop("fcam", Z8.fotografo_cam, x=-3000, y=G, s=1.0, flash=0.0, z=-50),
        blo0=f.prop("blo0", Z8.balao_ar, x=-3000, y=G, s=1.0, col=float(0xF06595), z=-60),
        blo1=f.prop("blo1", Z8.balao_ar, x=-3000, y=G, s=1.0, col=float(0x4DABF7), z=-60),
        blo2=f.prop("blo2", Z8.balao_ar, x=-3000, y=G, s=1.0, col=float(0xFFD43B), z=-60),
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

    bal("bfome", "O BETO TÁ|COM FOME!")
    bal("bgosto", "EU GOSTO|DA BRUNA!")
    bal("broxo", "DA MINHA IRMÃ?|VOCÊ VAI VER SÓ!")
    bal("btambem", "EU TAMBÉM|GOSTO DO BETO.")
    bal("burso", "EU AINDA DURMO|COM UM URSINHO!")
    bal("bpao", "O MEU PÃO|É DE ONTEM!")
    RULES = []
    SLICE = dict(hold=Z8.fatia_mao, **HOLD)
    BEAR = dict(hold=Z8.urso_mao, **HOLD)
    SHOUT = dict(armL=150, elbL=40, armR=150, elbR=40)

    def scene(t):
        clear(t)

    def pz(t, n=8.0, half=0.0, x=540, y=G - 330, s=1.0, table=True):
        if table:
            P["table"].at(t, 0, x=x, y=G, s=1.0)
            s, y = s * 0.45, G - 345
        P["pizza"].at(t, 0, x=x, y=y, s=s, n=n, half=half)

    def eat(n, t0, t1):
        for j in range(int((t1 - t0) / 0.22)):
            A[n].at(t0 + 0.22 * j, 0.1, nod=10 if j % 2 else -4, squash=1.03 if j % 2 else 1.0)

    def crowd(t, names=(("e1", 150), ("e3", 380), ("e5", 700), ("e7", 930)), expr="shock", s=0.9):
        for n, x in names:
            put(n, t, x, expr=expr, s=s, flip=-1 if x > 540 else 1)

    # ===================================================================== 0. hook: eat the last slice of pizza and you have to tell your biggest secret (L0)
    t = B0[0]
    m = w(0, 9) - 0.1
    scene(t)
    put("e4", t, 380, expr="joy", **SLICE)
    pz(t, n=1.0, x=760, s=0.8)
    P["pizza"].at(t + 0.6, 0, n=0.0)
    eat("e4", t + 0.6, m)
    sh(t, m, "party", two(560, z=1.08), two(560, z=1.15), cast=["e4"])
    RULES.append(rule(0.05, B1[0], "ÚLTIMO PEDAÇO = CONTA O SEGREDO"))
    ui(pow_(w(0, "último"), m, "O ÚLTIMO PEDAÇO!"))
    put("e4", m, 540, expr="shock", armL=150, elbL=150, armR=150, elbR=150)
    A["e4"].at(w(0, "segredo"), 0.15, shake=1.0)
    A["e4"].at(w(0, "hora"), 0.2, shake=0.0, expr="cry", armL=8, armR=8)
    f.effect(w(0, "segredo"), "zap", 0.8, x=540, y=G - 500, s=1.0)
    sh(m, B1[0], "party", cl(540, "e4", 1.45), cl(540, "e4", 1.6), cast=["e4"])
    ui(tag(w(0, "segredo"), B1[0], "TEM QUE CONTAR O SEGREDO"))
    sfx((t + 0.6, "pop", 0.5), (w(0, "segredo"), "zap", 0.6), (w(0, "hora"), "ui_error", 0.5))

    # ===================================================================== 1. so at every party one slice is left that nobody dares to take; it sits there alone till cold (L1)
    t = B0[1]
    m = w(1, 14) - 0.1
    scene(t)
    pz(t, n=1.0)
    crowd(t, expr="worried")
    sh(t, m, "party", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e7"])
    ui(tag(w(1, "festa"), m, "EM TODA FESTA"))
    pz(m, n=1.0, x=540, y=G - 540, s=1.2, table=False)
    f.effect(w(1, "esfriar"), "puf", 0.8, x=540, y=G - 620, s=0.6)
    sh(m, B1[1], "party", two(540, y=G - 380, z=1.0), two(540, y=G - 380, z=1.08), cast=[])
    ui(tag(w(1, "sozinho"), B1[1], "SOZINHO ATÉ ESFRIAR"))
    sfx((w(1, "ninguém"), "crickets", 0.6), (w(1, "sozinho"), "sad", 0.4))

    # ===================================================================== 2. the baker ate it by accident and told everyone his bread was yesterday's (L2)
    t = B0[2]
    m = w(2, 7) - 0.1
    scene(t)
    put("chef", t, 380, expr="happy", **SLICE)
    pz(t, n=1.0, x=760, s=0.8)
    P["pizza"].at(w(2, "comeu"), 0, n=0.0)
    eat("chef", w(2, "comeu"), m)
    sh(t, m, "party", two(560, z=1.08), two(560, z=1.15), cast=["chef"])
    lab(0, w(2, "padeiro"), "O PADEIRO", 380, n="chef")
    ROT[0].at(m, 0, x=-3000)
    ui(tag(w(2, "querer"), m, "SEM QUERER"))
    put("chef", m, 540, expr="cry", **SHOUT)
    bub("bpao", m + 0.05, B1[2], 540, 520, side=1, s=1.0)
    f.shake(m + 0.1, 0.3, 12)
    sh(m, B1[2], "bakery", cl(540, "chef", 1.5), cl(540, "chef", 1.65), cast=["chef"])
    sfx((w(2, "comeu"), "pop", 0.5), (m + 0.1, "zap", 0.5), (w(2, "ontem"), "laugh_crowd", 0.6))

    # ===================================================================== 3. the bakery stayed empty for a whole month; not even pigeons wanted the bread (L3)
    t = B0[3]
    m = w(3, 8) - 0.1
    scene(t)
    put("chef", t, 540, expr="sad")
    f.effect(t + 0.2, "quest", m - t, x=540, y=G - 900, s=0.8)
    sh(t, m, "bakery", two(540, z=1.0), two(540, z=1.06), cast=["chef"])
    ui(tag(w(3, "vazia"), m, "UM MÊS VAZIA"))
    put("chef", m, 380, expr="cry", **HOLD)
    P["paog"].at(m, 0, x=560, y=G - 80, s=0.9, rot=0.0)
    f.effect(m + 0.1, "zap", 0.4, x=760, y=G - 300, s=0.8)
    sh(m, B1[3], "praca", two(560, z=1.05), two(560, z=1.12), cast=["chef"])
    ui(tag(w(3, "pombas"), B1[3], "NEM AS POMBAS QUERIAM"))
    sfx((m, "crickets", 0.6), (w(3, "pombas"), "bird", 0.5))

    # ===================================================================== 4. I'm Beto and I have a huge secret: I like Bruna (L4)
    t = B0[4]
    m = w(4, 10) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried", armL=150, elbL=150, armR=150, elbR=150)
    sh(t, m, "quarto", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    lab(0, w(4, "beto"), "BETO", 540)
    ROT[0].at(w(4, "tenho"), 0, x=-3000)
    ui(tag(w(4, "segredo"), m, "UM SEGREDO ENORME"))
    put("beto", m, 540, expr="love")
    f.effect(m + 0.1, "hearts", B1[4] - m, x=540, y=G - 700, s=1.1)
    sh(m, B1[4], "quarto", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    ui(pow_(w(4, "bruna"), B1[4], "EU GOSTO DA BRUNA"))
    sfx((w(4, "segredo"), "ui_question", 0.5), (w(4, "bruna"), "ding", 0.6))

    # ===================================================================== 5. Bruna is Alfredo's sister, the show-off of the school (L5)
    t = B0[5]
    m = w(5, 6) - 0.1
    scene(t)
    put("bruna", t, 540, expr="happy")
    sh(t, m, "escola", cl(540, "bruna", 1.35), cl(540, "bruna", 1.48), cast=["bruna"])
    lab(1, w(5, "bruna"), "BRUNA", 540, n="bruna")
    ROT[1].at(m, 0, x=-3000)
    put("alfredo", m, 540, expr="smug", armR=165, elbR=110)
    sh(m, B1[5], "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.42), cast=["alfredo"])
    lab(2, w(5, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[2].at(w(5, "garoto"), 0, x=-3000)
    ui(tag(w(5, "metido"), B1[5], "O MAIS METIDO DA ESCOLA"))
    sfx((w(5, "irmã"), "ui_pop", 0.4))

    # ===================================================================== 6. Saturday: Alfredo's party, ten giant pizzas, soda and a three-tier cake (L6)
    t = B0[6]
    m = w(6, 9) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="joy", **SHOUT)
    for k, x in enumerate((180, 540, 900)):
        P["blo%d" % k].at(t, 0, x=x, y=G - 1050 + (k % 2) * 80, s=1.0)
    sh(t, m, "party", two(540, z=1.0), two(540, z=1.06), cast=["alfredo"])
    ui(pow_(w(6, "festa"), m, "FESTA DO ALFREDO!"))
    pz(m, n=8.0, x=380, y=G - 330, s=0.8)
    P["bolo"].at(m, 0, x=820, y=G - 330, s=0.8, lit=1.0)
    P["bolo"].at(m, B1[6] - m, "lin", ph=6.0)
    sh(m, B1[6], "party", two(600, y=G - 250, z=1.0), two(600, y=G - 250, z=1.06), cast=[])
    ui(tag(w(6, "dez"), B1[6], "10 PIZZAS GIGANTES + BOLO"))
    sfx((t + 0.1, "applause", 0.4), (w(6, "pizzas"), "ding", 0.5), (w(6, "bolo"), "ding", 0.5))

    # ===================================================================== 7. two hours later the whole party was staring at the last slice; nobody came close (L7)
    t = B0[7]
    m = w(7, 11) - 0.1
    scene(t)
    pz(t, n=1.0, x=540, y=G - 540, s=1.2, table=False)
    sh(t, m, "party", two(540, y=G - 380, z=1.0), two(540, y=G - 380, z=1.1), cast=[])
    ui(tag(w(7, "duas"), m, "2 HORAS DEPOIS..."))
    pz(m, n=1.0)
    crowd(m, expr="worried")
    for n, x in (("e1", 150), ("e3", 380), ("e5", 700), ("e7", 930)):
        A[n].at(m + 0.4, 0.3, x=x + (-60 if x < 540 else 60), lean=-6 if x < 540 else 6)
    sh(m, B1[7], "party", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e7"])
    ui(tag(w(7, "ninguém"), B1[7], "NINGUÉM CHEGAVA PERTO"))
    sfx((t + 0.1, "tick", 0.5), (m, "crickets", 0.6))

    # ===================================================================== 8. Alfredo pushed me and shouted "Beto's hungry!"; I fell mouth-first on the slice (L8)
    t = B0[8]
    m = w(8, 7) - 0.1
    m2 = w(8, 12) - 0.1
    scene(t)
    put("alfredo", t, 300, expr="smug")
    put("beto", t, 560, expr="neutral", flip=-1)
    push_t = w(8, "empurrou")
    A["alfredo"].at(push_t, 0.15, armL=90, elbL=0, armR=90, elbR=0, lean=12, x=380)
    A["beto"].at(push_t + 0.1, 0.25, "out", x=760, expr="shock", lean=20)
    sh(t, m, "party", two(520, z=1.05), two(520, z=1.12), cast=["alfredo", "beto"])
    ui(pow_(push_t, m, "EMPURRÃO!"))
    put("alfredo", m, 540, expr="joy", **SHOUT)
    bub("bfome", m + 0.05, m2, 540, 520, side=1, s=1.0)
    sh(m, m2, "party", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"])
    pz(m2, n=1.0)
    put("beto", m2, 220, expr="shock", lean=30, armL=160, armR=160)
    fall = w(8, "caí")
    A["beto"].at(fall, 0.3, "out", x=470, lean=60, y=G - 100)
    P["pizza"].at(fall + 0.3, 0, n=0.0)
    f.effect(fall + 0.3, "burst", 0.6, x=540, y=G - 360, s=1.0)
    f.shake(fall + 0.3, 0.3, 14)
    sh(m2, B1[8], "party", two(500, z=1.05), two(500, z=1.12), cast=["beto"])
    ui(pow_(fall + 0.3, B1[8], "NHAC!"))
    sfx((push_t, "hit_soft", 0.6), (m, "ui_pop", 0.4), (fall + 0.3, "thud", 0.6))

    # ===================================================================== 9. I swallowed it by accident and my mouth opened by itself, like a door in the wind (L9)
    t = B0[9]
    m = w(9, 4) - 0.1
    scene(t)
    put("beto", t, 540, expr="shock", squash=1.06)
    A["beto"].at(w(9, "engoli"), 0.15, squash=0.92, nod=14)
    A["beto"].at(w(9, "engoli") + 0.2, 0.15, squash=1.0, nod=0)
    sh(t, m, "party", cl(540, "beto", 1.55), cl(540, "beto", 1.7), cast=["beto"])
    ui(pow_(w(9, "engoli"), m, "GLUP!"))
    put("beto", m, 540, expr="shock", armL=150, elbL=150, armR=150, elbR=150)
    A["beto"].at(w(9, "abriu"), 0.15, armL=30, elbL=-20, armR=30, elbR=-20, shake=1.0)
    f.effect(w(9, "abriu"), "zap", 0.8, x=540, y=G - 600, s=1.0)
    sh(m, B1[9], "party", cl(540, "beto", 1.9), cl(540, "beto", 2.1), cast=["beto"])
    ui(tag(w(9, "sozinha"), B1[9], "A BOCA ABRIU SOZINHA"))
    sfx((w(9, "engoli"), "pop", 0.6), (w(9, "abriu"), "door_open", 0.6), (w(9, "vento"), "whoosh", 0.5))

    # ===================================================================== 10. and I said, loud: "I like Bruna!" (L10)
    t = B0[10]
    m = w(10, 5) - 0.1
    scene(t)
    put("beto", t, 540, expr="shock", **SHOUT)
    sh(t, m, "party", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(w(10, "alto"), m, "BEM ALTO"))
    put("beto", m, 540, expr="love", **SHOUT)
    bub("bgosto", m + 0.05, B1[10], 540, 520, side=1, s=1.1)
    f.shake(m + 0.05, 0.5, 20)
    f.effect(m + 0.1, "hearts", B1[10] - m, x=540, y=G - 700, s=1.2)
    sh(m, B1[10], "party", cl(540, "beto", 1.7), cl(540, "beto", 1.95), cast=["beto"])
    sfx((m + 0.05, "boom", 0.6), (m + 0.1, "ding", 0.5))

    # ===================================================================== 11. the music stopped; even the dog looked at me; I wanted to vanish under the table (L11)
    t = B0[11]
    m = w(11, 3) - 0.1
    m2 = w(11, 9) - 0.1
    scene(t)
    crowd(t, expr="shock")
    sh(t, m, "party", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e7"])
    ui(tag(w(11, "parou"), m, "A MÚSICA PAROU"))
    P["dog"].at(m, 0, x=540, y=G, s=1.2)
    sh(m, m2, "party", two(540, y=G - 200, z=1.15), two(540, y=G - 200, z=1.25), cast=[])
    ui(tag(w(11, "cachorro"), m2, "ATÉ O CACHORRO OLHOU"))
    P["dog"].at(m2, 0, x=-3000)
    P["table"].at(m2, 0, x=330, y=G, s=1.0, z=600)
    put("beto", m2, 820, expr="cry", y=G + 60, lean=0, squash=0.8, armL=150, elbL=150, armR=150, elbR=150)
    sh(m2, B1[11], "party", two(540, y=G - 150, z=1.1), two(540, y=G - 150, z=1.18), cast=["beto"])
    ui(tag(w(11, "mesa"), B1[11], "DEBAIXO DA MESA"))
    sfx((w(11, "parou"), "ui_scratch", 0.7), (m, "crickets", 0.5), (w(11, "sumir"), "sad", 0.4))

    # ===================================================================== 12. Alfredo went purple with rage: "my sister? you'll see!" (L12)
    t = B0[12]
    scene(t)
    put("alfredo", t, 540, expr="angry", armL=40, elbL=-110, armR=40, elbR=-110)
    A["alfredo"].at(t + 0.4, 0.2, shake=1.0, **SHOUT)
    f.shake(t + 0.4, 0.5, 18)
    bub("broxo", w(12, "minha") - 0.1, B1[12], 540, 520, side=1, s=1.0)
    sh(t, B1[12], "party", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.6), cast=["alfredo"])
    ui(pow_(w(12, "roxo"), w(12, "minha") - 0.1, "ROXO DE RAIVA!"))
    sfx((t + 0.4, "roar", 0.6), (w(12, "ver"), "ui_error", 0.5))

    # ===================================================================== 13. but Bruna took the other half of the slice still on the plate, and ate it (L13)
    t = B0[13]
    m = w(13, 9) - 0.1
    scene(t)
    pz(t, n=1.0, half=1.0, x=540, y=G - 540, s=1.2, table=False)
    sh(t, m, "party", two(540, y=G - 380, z=1.0), two(540, y=G - 380, z=1.08), cast=[])
    ui(tag(w(13, "metade"), m, "A OUTRA METADE"))
    put("bruna", m, 540, expr="smug", **SLICE)
    eat("bruna", w(13, "comeu"), B1[13])
    sh(m, B1[13], "party", cl(540, "bruna", 1.45), cl(540, "bruna", 1.6), cast=["bruna"])
    ui(pow_(w(13, "comeu"), B1[13], "NHAC!"))
    sfx((m, "ui_pop", 0.5), (w(13, "comeu"), "pop", 0.6))

    # ===================================================================== 14. because now, that half was the last slice (L14)
    t = B0[14]
    m = w(14, 5) - 0.1
    scene(t)
    put("bruna", t, 540, expr="smug", armR=165, elbR=20)
    f.effect(t + 0.2, "sparkle", m - t, x=540, y=G - 700, s=1.0)
    sh(t, m, "party", cl(540, "bruna", 1.35), cl(540, "bruna", 1.48), cast=["bruna"])
    pz(m, n=0.0, x=540, y=G - 540, s=1.2, table=False)
    sh(m, B1[14], "party", two(540, y=G - 380, z=1.0), two(540, y=G - 380, z=1.08), cast=[])
    ui(pow_(w(14, "último"), B1[14], "O ÚLTIMO PEDAÇO!"))
    sfx((w(14, "agora"), "rise", 0.5), (w(14, "último"), "ding", 0.6))

    # ===================================================================== 15. and in front of everyone she said: "I like Beto too" (L15)
    t = B0[15]
    m = w(15, 8) - 0.1
    scene(t)
    put("bruna", t, 540, expr="happy")
    crowd(t, names=(("e1", 150), ("e7", 930)), expr="shock")
    sh(t, m, "party", two(540, z=1.0), two(540, z=1.06), cast=["bruna", "e1", "e7"])
    ui(tag(w(15, "frente"), m, "NA FRENTE DE TODO MUNDO"))
    put("bruna", m, 660, expr="love", flip=-1)
    put("beto", m, 400, expr="love")
    bub("btambem", m + 0.05, B1[15], 660, 520, side=-1, s=1.0)
    f.effect(m + 0.1, "hearts", B1[15] - m, x=540, y=G - 760, s=1.1)
    sh(m, B1[15], "party", two(540, z=1.2), two(540, z=1.28), cast=["beto", "bruna"])
    sfx((m + 0.1, "ding", 0.6))

    # ===================================================================== 16. the party clapped; Alfredo ordered another pizza to forget: the biggest on the menu (L16)
    t = B0[16]
    m = w(16, 4) - 0.1
    scene(t)
    crowd(t, expr="joy")
    for n, x in (("e1", 150), ("e3", 380), ("e5", 700), ("e7", 930)):
        A[n].at(t + 0.1, 0.2, **dict(armL=150, elbL=40, armR=150, elbR=40))
        A[n].at(t + 0.4, 0.2, "back", jump=50)
        A[n].at(t + 0.65, 0.2, jump=0)
    sh(t, m, "party", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e7"])
    ui(tag(w(16, "aplaudiu"), m, "A FESTA APLAUDIU"))
    put("alfredo", m, 330, expr="sad", hold=BZ.celular, armR=120, elbR=20)
    pz(w(16, "maior"), n=8.0, x=780, y=G - 420, s=1.5, table=False)
    f.effect(w(16, "maior"), "burst", 0.6, x=780, y=G - 420, s=1.2)
    sh(m, B1[16], "party", two(560, z=1.0), two(560, z=1.06), cast=["alfredo"])
    ui(tag(w(16, "maior"), B1[16], "A MAIOR DO CARDÁPIO"))
    sfx((t + 0.1, "applause", 0.7), (w(16, "pizza"), "beep", 0.4), (w(16, "maior"), "boom", 0.4))

    # ===================================================================== 17. but he ate the last slice of that one too, and told he still sleeps with a teddy (L17)
    t = B0[17]
    m = w(17, 9) - 0.1
    scene(t)
    put("alfredo", t, 380, expr="happy", **SLICE)
    pz(t, n=1.0, x=760, s=0.8)
    P["pizza"].at(w(17, "comeu"), 0, n=0.0)
    eat("alfredo", w(17, "comeu"), m)
    sh(t, m, "party", two(560, z=1.08), two(560, z=1.15), cast=["alfredo"])
    ui(tag(w(17, "último"), m, "O ÚLTIMO PEDAÇO... DE NOVO"))
    put("alfredo", m, 540, expr="cry", **SHOUT)
    A["alfredo"].at(m + 0.05, 0.2, shake=1.0)
    bub("burso", m + 0.1, B1[17], 540, 520, side=1, s=1.0)
    f.shake(m + 0.1, 0.4, 14)
    sh(m, B1[17], "party", cl(540, "alfredo", 1.55), cl(540, "alfredo", 1.75), cast=["alfredo"])
    sfx((w(17, "comeu"), "pop", 0.5), (m + 0.1, "zap", 0.6), (w(17, "ursinho"), "laugh_crowd", 0.7))

    # ===================================================================== 18. now his teddy is the most famous in school; it even got a name: Mister Fluffy (L18)
    t = B0[18]
    m = w(18, 10) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smile", **BEAR)
    crowd(t, names=(("e1", 160), ("e5", 920)), expr="joy")
    f.effect(t + 0.2, "sparkle", m - t, x=600, y=G - 450, s=1.0)
    sh(t, m, "escola", two(540, z=1.05), two(540, z=1.12), cast=["alfredo", "e1", "e5"])
    ui(tag(w(18, "famoso"), m, "O URSINHO MAIS FAMOSO"))
    put("alfredo", m, 540, expr="proud", **BEAR)
    sh(m, B1[18], "escola", cl(540, "alfredo", 1.6, y=G - 100), cl(540, "alfredo", 1.75, y=G - 100), cast=["alfredo"])
    ui(pow_(w(18, "senhor"), B1[18], "SENHOR FOFINHO!"))
    sfx((w(18, "famoso"), "applause", 0.4), (w(18, "senhor"), "ding", 0.6))

    # ===================================================================== 19. and you: what secret would you tell? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1, **SLICE)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "party", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUAL SEGREDO VOCÊ IA CONTAR?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUAL SEGREDO VOCÊ IA CONTAR?")))
    sfx((BLACK + 0.3, "whoosh", 0.5))
    for r in RULES:
        ui(r)
    # ===================================================================== captions: 2-3 words, the spoken one lit
    f.fx2 = True
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    groups, cur = [], []
    for wd, t0 in words:
        if cur and (len(cur) == 3 or t0 - cur[-1][1] > 0.7):
            groups.append(cur)
            cur = []
        cur.append((wd, t0))
        if wd[-1] in ".,!?:…":
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    for j, g in enumerate(groups):
        t1 = min(groups[j + 1][0][1] if j + 1 < len(groups) else g[-1][1] + 0.8, g[-1][1] + 0.9, BLACK)
        f.captions.append([g[0][1], t1, "", "words", g])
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
