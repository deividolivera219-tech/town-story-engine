"""'Aniversário', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice niver && python -m toon2d.beto_voice niver      word timings
python -m toon2d.niver --check                                            check_*.jpg
python -m toon2d.niver                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "niver")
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

    from toon2d import festa_art as FE
    bal("bniver", "HOJE TAMBÉM É O|MEU ANIVERSÁRIO!")
    bal("blegal", "ALFREDO, VOCÊ VAI SER|LEGAL COMIGO PRA SEMPRE!")
    bal("bvale", "VALE O PEDIDO|DO MAIS NOVO!")
    RULES = []
    HAT = dict(over=Z8.chapeu)
    CHEER = dict(armL=150, elbL=40, armR=150, elbR=40)
    POINTR = dict(armR=95, elbR=0)

    def scene(t):
        clear(t)

    def flap(n, t0, t1, dt=0.2):
        """Chicken dance: elbows flap, body bobs."""
        for j in range(int((t1 - t0) / dt)):
            up = j % 2
            A[n].at(t0 + dt * j, dt * 0.6, armL=70 if up else 25, elbL=-130, armR=70 if up else 25, elbR=-130,
                    jump=30 if up else 0, lean=6 if up else -6)

    def hop(n, t0, t1, dt=0.3):
        """Hopping on one foot."""
        for j in range(int((t1 - t0) / dt)):
            A[n].at(t0 + dt * j, dt * 0.5, "out", jump=90 if j % 2 == 0 else 0, legR=95, legL=0)

    def carry(t, x, carrier="alfredo", rider="beto", ce="effort", re="joy", walk_to=None, t1=None):
        """Piggyback: the carrier bends forward, the rider sits on his back."""
        put(carrier, t, x, z=500, expr=ce, lean=14, armL=-30, elbL=-80, armR=-30, elbR=-80)
        put(rider, t, x - 40, z=400, y=G - 300, expr=re, legL=70, legR=70, armL=120, elbL=30, armR=120, elbR=30, **HAT)
        if walk_to is not None:
            A[carrier].walk(t, t1, walk_to, "walk")
            A[rider].at(t, t1 - t, "lin", x=walk_to - 40)

    def balloons(t, y=G - 1050):
        for k, x in enumerate((180, 540, 900)):
            P["blo%d" % k].at(t, 0, x=x, y=y + (k % 2) * 80, s=1.0)

    # ===================================================================== 0. hook: on your birthday everyone has to do what you say (L0)
    t = B0[0]
    m = w(0, 7) - 0.1
    scene(t)
    put("e4", t, 540, expr="joy", **dict(POINTR, **HAT))
    balloons(t)
    f.effect(t + 0.1, "sparkle", m - t, x=540, y=G - 700, s=1.0)
    sh(t, m, "party", cl(540, "e4", 1.3), cl(540, "e4", 1.42), cast=["e4"])
    RULES.append(rule(0.05, B1[0], "ANIVERSÁRIO = VOCÊ MANDA"))
    ui(pow_(t + 0.1, m, "É MEU NIVER!"))
    for n, x in (("e2", 200), ("e3", 540), ("e5", 880)):
        put(n, m, x, expr="worried", armL=110, elbL=20, armR=110, elbR=20)
        A[n].at(m + 0.3, 0.2, "back", jump=60)
        A[n].at(m + 0.55, 0.2, jump=0)
    sh(m, B1[0], "party", two(540, z=0.95), two(540, z=1.0), cast=["e2", "e3", "e5"])
    ui(tag(w(0, "mandar"), B1[0], "TODO MUNDO OBEDECE"))
    sfx((t + 0.1, "balloon_pop", 0.5), (t + 0.3, "applause", 0.4), (w(0, "fazer"), "zap", 0.5))

    # ===================================================================== 1. anything: last year a girl made the mayor dance like a chicken in the square (L1)
    t = B0[1]
    m = w(1, 4) - 0.1
    m2 = w(1, 7) - 0.1
    scene(t)
    put("e4", t, 540, expr="smug", **dict(POINTR, **HAT))
    sh(t, m, "praca", cl(540, "e4", 1.4), cl(540, "e4", 1.52), cast=["e4"])
    ui(tag(w(1, "qualquer"), m, "QUALQUER COISA"))
    put("e4", m, 300, expr="joy", **dict(POINTR, **HAT))
    put("empresario", m, 740, expr="shock", flip=-1)
    sh(m, m2, "praca", two(520, z=1.05), two(520, z=1.12), cast=["e4", "empresario"])
    ui(tag(w(1, "ano"), m2, "ANO PASSADO..."))
    put("empresario", m2, 540, expr="cry")
    flap("empresario", m2 + 0.1, B1[1])
    for n, x in (("e1", 150), ("e6", 930)):
        put(n, m2, x, expr="joy", flip=-1 if x > 540 else 1, s=0.85)
    sh(m2, B1[1], "praca", two(540, z=1.0), two(540, z=1.06), cast=["empresario", "e1", "e6"])
    lab(0, w(1, "prefeito"), "O PREFEITO", 540, n="empresario")
    ROT[0].at(B1[1], 0, x=-3000)
    ui(pow_(w(1, "galinha"), B1[1], "IGUAL GALINHA!"))
    sfx((w(1, "mandou"), "zap", 0.5), (w(1, "dançar"), "boing", 0.5), (w(1, "galinha"), "laugh_crowd", 0.7))

    # ===================================================================== 2. my grandma sent the whole town to bed at 8 pm; nobody has forgiven her (L2)
    t = B0[2]
    m = w(2, 8) - 0.1
    m2 = w(2, 13) - 0.1
    scene(t)
    put("senhora", t, 540, expr="smug", **dict(POINTR, **HAT))
    sh(t, m, "sala_casa", cl(540, "senhora", 1.35), cl(540, "senhora", 1.48), cast=["senhora"])
    lab(0, w(2, "avó"), "A MINHA AVÓ", 540, n="senhora")
    ROT[0].at(m, 0, x=-3000)
    for n, x in (("e1", 180), ("e3", 420), ("e5", 660), ("e7", 900)):
        put(n, m, x, expr="sad", lean=-6, armL=150, elbL=120)
    zzz(m + 0.2, m2, 540, G - 800)
    sh(m, m2, "city", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e7"])
    ui(pow_(w(2, "oito"), m2, "DORMIR ÀS 8!"))
    for n, x in (("e1", 300), ("e5", 780)):
        put(n, m2, x, expr="angry", flip=-1 if x > 540 else 1, **dict(armL=40, elbL=-110, armR=40, elbR=-110))
    sh(m2, B1[2], "city", two(540, z=1.05), two(540, z=1.12), cast=["e1", "e5"])
    ui(tag(w(2, "perdoou"), B1[2], "NINGUÉM PERDOOU ATÉ HOJE"))
    sfx((w(2, "dormir"), "crickets", 0.5), (m2 + 0.1, "ui_error", 0.4))

    # ===================================================================== 3. I'm Beto, and tomorrow is my birthday (L3)
    t = B0[3]
    m = w(3, 5) - 0.1
    scene(t)
    put("beto", t, 540, expr="smug")
    sh(t, m, "quarto", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 540, expr="joy", **dict(CHEER, **HAT))
    A["beto"].at(m + 0.2, 0.2, "back", jump=80)
    A["beto"].at(m + 0.45, 0.2, jump=0)
    balloons(m)
    f.effect(m + 0.1, "sparkle", B1[3] - m, x=540, y=G - 600, s=1.1)
    sh(m, B1[3], "quarto", two(540, y=G - 100, z=1.0), two(540, y=G - 100, z=1.06), cast=["beto"])
    ui(pow_(w(3, "amanhã"), B1[3], "AMANHÃ É MEU NIVER!"))
    sfx((m + 0.1, "rise", 0.5), (w(3, "aniversário"), "ding", 0.6))

    # ===================================================================== 4. I made a list of 100 wishes; first: no maths test (L4)
    t = B0[4]
    m = w(4, 7) - 0.1
    scene(t)
    put("beto", t, 420, expr="smug", hold=FE.lista, **HOLD)
    P["cart"].at(t, 0, x=-3000)
    sh(t, m, "quarto", cl(420, "beto", 1.4), cl(420, "beto", 1.52), cast=["beto"])
    ui(pow_(w(4, "cem"), m, "100 PEDIDOS"))
    P["placa"].at(m, 0, x=500, y=G - 980, s=1.0, txt="1. NADA DE PROVA", col=float(0x3B5BDB))
    put("beto", m, 860, expr="joy", flip=-1, **POINT)
    sh(m, B1[4], "quarto", two(640, y=G - 150, z=0.95), two(640, y=G - 150, z=1.0), cast=["beto"])
    ui(tag(w(4, "prova"), B1[4], "NADA DE PROVA DE MATEMÁTICA"))
    sfx((w(4, "lista"), "ui_pop", 0.5), (w(4, "primeiro"), "ding", 0.5))

    # ===================================================================== 5. second: Alfredo, the show-off, has to carry me on his back all day (L5)
    t = B0[5]
    m = w(5, 10) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", armR=165, elbR=110)
    sh(t, m, "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.42), cast=["alfredo"])
    lab(1, w(5, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[1].at(w(5, "metido"), 0, x=-3000)
    ui(tag(w(5, "metido"), m, "O MAIS METIDO DA ESCOLA"))
    carry(m, 540)
    sh(m, B1[5], "escola", two(520, z=1.08), two(520, z=1.15), cast=["alfredo", "beto"])
    ui(tag(w(5, "carregar"), B1[5], "ME CARREGAR NAS COSTAS"))
    sfx((w(5, "segundo"), "ui_pop", 0.4), (w(5, "carregar"), "laugh_crowd", 0.6))

    # ===================================================================== 6. the big day came; mum brought the cake to my bed (L6)
    t = B0[6]
    m = w(6, 5) - 0.1
    scene(t)
    P["bed"].at(t, 0, x=540, y=G, s=1.0)
    put("beto", t, 860, z=400, **LIE)
    A["beto"].at(t, 0, expr="smile", y=G - 150)
    zzz(t + 0.1, m, 420, G - 560)
    sh(t, m, "quarto", two(540, y=G - 100, z=1.05), two(540, y=G - 100, z=1.12), cast=["beto"])
    ui(pow_(t + 0.1, m, "O GRANDE DIA!"))
    P["zz"].at(m, 0, x=-3000)
    put("beto", m, 380, expr="joy", **dict(CHEER, **HAT))
    put("mae_beto", m, 720, expr="happy", flip=-1, **HOLD)
    P["bolo"].at(m, 0, x=640, y=G - 330, s=0.7, lit=1.0)
    P["bolo"].at(m, B1[6] - m, "lin", ph=6.0)
    f.effect(m + 0.1, "sparkle", B1[6] - m, x=640, y=G - 600, s=1.0)
    sh(m, B1[6], "quarto", two(550, z=1.1), two(550, z=1.17), cast=["beto", "mae_beto"])
    ui(tag(w(6, "bolo"), B1[6], "BOLO NA CAMA"))
    sfx((w(6, "acordei"), "rise", 0.4), (w(6, "bolo"), "ding", 0.6))

    # ===================================================================== 7. at school the teacher tore up the test; the class stood and clapped (L7)
    t = B0[7]
    m = w(7, 7) - 0.1
    scene(t)
    put("professora", t, 540, expr="cry", armL=120, elbL=40, armR=120, elbR=40)
    P["cart"].at(t, 0, x=540, y=G - 380, s=0.55, rot=0.0)
    rip = w(7, "rasgou")
    P["cart"].at(rip, 0, x=-3000)
    f.effect(rip, "puf", 0.6, x=540, y=G - 380, s=1.2)
    f.effect(rip + 0.05, "burst", 0.6, x=540, y=G - 380, s=1.0)
    A["professora"].at(rip, 0.15, armL=160, armR=160)
    sh(t, m, "classroom", cl(540, "professora", 1.3), cl(540, "professora", 1.42), cast=["professora"])
    ui(pow_(rip, m, "RASGOU A PROVA!"))
    put("beto", m, 540, expr="proud", **HAT)
    for n, x in (("e1", 160), ("e2", 340), ("e5", 740), ("e6", 920)):
        put(n, m, x, expr="joy", s=0.9, flip=-1 if x > 540 else 1, **CHEER)
        A[n].at(m + 0.2, 0.2, "back", jump=50)
        A[n].at(m + 0.45, 0.2, jump=0)
    sh(m, B1[7], "classroom", two(540, z=0.95), two(540, z=1.0), cast=["beto", "e1", "e2", "e5", "e6"])
    ui(tag(w(7, "aplaudiu"), B1[7], "APLAUDIU DE PÉ"))
    sfx((rip, "zap", 0.5), (rip + 0.05, "puf", 0.6), (w(7, "aplaudiu"), "applause", 0.7))

    # ===================================================================== 8. Alfredo carried me to the break, red as a pepper (L8)
    t = B0[8]
    m = w(8, 8) - 0.1
    scene(t)
    carry(t, 1000, walk_to=300, t1=m)
    sh(t, m, "corredor", two(560, z=1.0), two(560, z=1.06), cast=["alfredo", "beto"])
    ui(tag(w(8, "carregou"), m, "ATÉ O RECREIO"))
    carry(m, 540, ce="angry")
    sh(m, B1[8], "corredor", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo", "beto"])
    ui(pow_(w(8, "pimenta"), B1[8], "VERMELHO IGUAL PIMENTA"))
    sfx((t, "step_tile", 0.4), (w(8, "vermelho"), "laugh_crowd", 0.5))

    # ===================================================================== 9. at break he dropped me and shouted: "today is my birthday too!" (L9)
    t = B0[9]
    m = w(9, 9) - 0.1
    scene(t)
    carry(t, 540, ce="angry")
    drop = w(9, "largou")
    put("beto", drop, 380, z=400, **LIE)
    A["beto"].at(drop, 0, x=760, y=G + 60)
    A["alfredo"].at(drop, 0.2, **dict(REST, expr="smug", x=380))
    f.effect(drop + 0.1, "stars", 1.0, x=500, y=G - 150, s=0.9)
    f.shake(drop + 0.1, 0.3, 14)
    sh(t, m, "quadra", two(540, z=1.0), two(540, z=1.06), cast=["alfredo", "beto"])
    ui(pow_(drop + 0.1, m, "PLOFT!"))
    put("alfredo", m, 540, expr="angry", **dict(CHEER, **HAT))
    f.shake(m + 0.1, 0.4, 16)
    bub("bniver", m + 0.05, B1[9], 540, 520, side=1, s=1.0)
    sh(m, B1[9], "quadra", cl(540, "alfredo", 1.55), cl(540, "alfredo", 1.75), cast=["alfredo"])
    sfx((drop + 0.1, "thud", 0.7), (m + 0.1, "ui_error", 0.6))

    # ===================================================================== 10. and he made me carry him to his house, across town (L10)
    t = B0[10]
    m = w(10, 7) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", **dict(POINTR, **HAT))
    sh(t, m, "quadra", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.52), cast=["alfredo"])
    ui(tag(w(10, "carregar"), m, "AGORA EU CARREGO ELE"))
    carry(m, 1050, carrier="beto", rider="alfredo", ce="effort", re="smug", walk_to=150, t1=B1[10])
    sh(m, B1[10], "city", two(560, z=0.95), two(560, z=1.0), cast=["alfredo", "beto"])
    ui(tag(w(10, "outro"), B1[10], "DO OUTRO LADO DA CIDADE"))
    sfx((w(10, "mandou"), "zap", 0.5), (m, "step_wood", 0.4))

    # ===================================================================== 11. my body obeyed by itself: the rule worked for both (L11)
    t = B0[11]
    m = w(11, 5) - 0.1
    scene(t)
    carry(t, 540, carrier="beto", rider="alfredo", ce="shock", re="smug")
    A["beto"].at(t + 0.4, 0.2, shake=1.0)
    f.effect(t + 0.2, "zap", 0.8, x=540, y=G - 400, s=1.0)
    sh(t, m, "city", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto", "alfredo"])
    ui(tag(w(11, "obedeceu"), m, "O CORPO OBEDECEU SOZINHO"))
    put("beto", m, 380, expr="worried", **HAT)
    put("alfredo", m, 700, expr="worried", flip=-1, **HAT)
    sh(m, B1[11], "city", two(540, z=1.08), two(540, z=1.15), cast=["beto", "alfredo"])
    ui(pow_(w(11, "dois"), B1[11], "VALE PROS DOIS!"))
    sfx((t + 0.2, "zap", 0.6), (w(11, "dois"), "ui_error", 0.5))

    # ===================================================================== 12. the wish war: I made him hop on one foot; he made me crow like a rooster (L12)
    t = B0[12]
    m = w(12, 6) - 0.1
    m2 = w(12, 13) - 0.1
    scene(t)
    put("beto", t, 300, expr="angry", **POINTR)
    put("alfredo", t, 780, expr="angry", flip=-1, armR=95, elbR=0)
    f.shake(t + 0.3, 0.4, 12)
    sh(t, m, "praca", two(540, z=1.05), two(540, z=1.12), cast=["beto", "alfredo"])
    ui(pow_(w(12, "guerra"), m, "GUERRA DOS PEDIDOS!"))
    put("alfredo", m, 540, expr="effort")
    hop("alfredo", w(12, "pular"), m2)
    sh(m, m2, "praca", cl(540, "alfredo", 1.25), cl(540, "alfredo", 1.35), cast=["alfredo"])
    ui(tag(w(12, "pé"), m2, "PULANDO NUM PÉ SÓ"))
    put("beto", m2, 540, expr="shock", armL=60, elbL=-120, armR=60, elbR=-120)
    flap("beto", w(12, "cantar"), B1[12], dt=0.25)
    sh(m2, B1[12], "praca", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    ui(pow_(w(12, "galo"), B1[12], "COCORICÓÓÓ!"))
    sfx((w(12, "guerra"), "boom", 0.5), (w(12, "pular"), "boing", 0.5), (w(12, "galo"), "laugh_crowd", 0.7))

    # ===================================================================== 13. the whole town went upside down; the mayor danced and cried at once (L13)
    t = B0[13]
    m = w(13, 8) - 0.1
    scene(t)
    for n, x in (("e1", 150), ("e3", 400), ("e6", 680), ("e8", 930)):
        put(n, t, x, expr="dizzy", s=0.9)
        for j in range(int((m - t) / 0.3)):
            A[n].at(t + 0.3 * j, 0.15, lean=20 if (j + x // 100) % 2 else -20, jump=40 if j % 2 else 0)
    f.effect(t + 0.1, "quest", m - t, x=540, y=G - 900, s=1.2)
    sh(t, m, "city", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e6", "e8"])
    ui(tag(w(13, "cabeça"), m, "CIDADE DE CABEÇA PRA BAIXO"))
    put("empresario", m, 540, expr="cry")
    flap("empresario", m + 0.1, B1[13])
    sh(m, B1[13], "praca", cl(540, "empresario", 1.3), cl(540, "empresario", 1.42), cast=["empresario"])
    ui(tag(w(13, "chorava"), B1[13], "DANÇAVA E CHORAVA"))
    sfx((t + 0.2, "boing", 0.5), (w(13, "chorava"), "laugh_crowd", 0.6))

    # ===================================================================== 14. then Bruna remembered: when two share a birthday, the youngest's wish counts (L14)
    t = B0[14]
    m = w(14, 9) - 0.1
    scene(t)
    put("bruna", t, 540, expr="happy", **POINT)
    sh(t, m, "praca", cl(540, "bruna", 1.35), cl(540, "bruna", 1.48), cast=["bruna"])
    lab(2, w(14, "bruna"), "BRUNA", 540, n="bruna")
    ROT[2].at(w(14, "lembrou"), 0, x=-3000)
    ui(tag(w(14, "irmã"), m, "A IRMÃ DELE LEMBROU"))
    put("bruna", m, 540, expr="smug", armR=165, elbR=20)
    bub("bvale", m + 0.05, B1[14], 540, 520, side=1, s=1.0)
    f.effect(m + 0.1, "sparkle", B1[14] - m, x=540, y=G - 700, s=1.0)
    sh(m, B1[14], "praca", cl(540, "bruna", 1.55), cl(540, "bruna", 1.7), cast=["bruna"])
    sfx((w(14, "lembrou"), "ding", 0.6), (w(14, "novo"), "ui_pop", 0.5))

    # ===================================================================== 15. Alfredo was born at 9 pm; I was born at 9:01 (L15)
    t = B0[15]
    m = w(15, 7) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", **HAT)
    P["placa"].at(t, 0, x=540, y=G - 1050, s=0.8, txt="ALFREDO: 21:00", col=float(0x7048E8))
    sh(t, m, "praca", cl(540, "alfredo", 1.1, y=G - 200), cl(540, "alfredo", 1.18, y=G - 200), cast=["alfredo"])
    P["placa"].at(m, 0, txt="BETO: 21:01", col=float(0x2F9E44))
    put("beto", m, 540, expr="joy", **dict(CHEER, **HAT))
    A["beto"].at(w(15, "um"), 0.2, "back", jump=80)
    A["beto"].at(w(15, "um") + 0.25, 0.2, jump=0)
    f.effect(w(15, "um"), "burst", 0.6, x=540, y=G - 1050, s=1.0)
    sh(m, B1[15], "praca", cl(540, "beto", 1.1, y=G - 200), cl(540, "beto", 1.18, y=G - 200), cast=["beto"])
    ui(pow_(w(15, "um"), B1[15], "1 MINUTO MAIS NOVO!"))
    sfx((w(15, "nove"), "tick", 0.5), (w(15, "um"), "ui_confirm", 0.7))

    # ===================================================================== 16. so I made the last wish: "Alfredo, you'll be nice to me forever" (L16)
    t = B0[16]
    m = w(16, 6) - 0.1
    scene(t)
    put("beto", t, 540, expr="smug", **dict(POINTR, **HAT))
    sh(t, m, "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.52), cast=["beto"])
    ui(tag(w(16, "último"), m, "O ÚLTIMO PEDIDO"))
    put("beto", m, 320, expr="smug", **dict(POINTR, **HAT))
    put("alfredo", m, 760, expr="shock", flip=-1)
    bub("blegal", m + 0.05, B1[16], 360, 520, side=1, s=0.95)
    A["alfredo"].at(w(16, "legal"), 0.2, shake=1.0)
    A["alfredo"].at(w(16, "sempre"), 0.3, shake=0.0, expr="smile")
    f.effect(w(16, "legal"), "zap", 0.8, x=760, y=G - 500, s=1.0)
    sh(m, B1[16], "praca", two(540, z=1.05), two(540, z=1.12), cast=["beto", "alfredo"])
    sfx((m + 0.1, "zap", 0.6), (w(16, "sempre"), "sparkle", 0.6))

    # ===================================================================== 17. now he says good morning, shares his snack, and carries me to school (L17)
    t = B0[17]
    m = w(17, 6) - 0.1
    m2 = w(17, 10) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="happy", armR=150, elbR=30)
    sh(t, m, "escola", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.48), cast=["alfredo"])
    ui(tag(w(17, "bom"), m, "BOM DIA!"))
    put("alfredo", m, 700, expr="happy", flip=-1, hold=PB.pao, **HOLD)
    put("beto", m, 380, expr="joy")
    sh(m, m2, "escola", two(540, z=1.08), two(540, z=1.15), cast=["alfredo", "beto"])
    ui(tag(w(17, "lanche"), m2, "DIVIDE O LANCHE"))
    carry(m2, 1000, ce="happy", walk_to=300, t1=B1[17])
    sh(m2, B1[17], "escola", two(560, z=1.0), two(560, z=1.06), cast=["alfredo", "beto"])
    ui(tag(w(17, "carrega"), B1[17], "E AINDA ME CARREGA"))
    sfx((w(17, "bom"), "ding", 0.5), (w(17, "lanche"), "ui_pop", 0.4), (m2, "laugh_crowd", 0.4))

    # ===================================================================== 18. and Bruna? she got the first slice of cake and a hug from the birthday boy (L18)
    t = B0[18]
    m = w(18, 10) - 0.1
    scene(t)
    put("bruna", t, 660, expr="happy", flip=-1, hold=Z8.fatia_mao, **HOLD)
    put("beto", t, 400, expr="love", **HAT)
    P["bolo"].at(t, 0, x=540, y=G - 280, s=0.7, lit=0.0)
    balloons(t)
    sh(t, m, "party", two(540, z=1.08), two(540, z=1.15), cast=["bruna", "beto"])
    ui(tag(w(18, "primeiro"), m, "O PRIMEIRO PEDAÇO"))
    P["bolo"].at(m, 0, x=-3000)
    put("beto", m, 470, expr="love", armL=60, elbL=60, armR=60, elbR=60, **HAT)
    put("bruna", m, 610, expr="love", flip=-1, armL=60, elbL=60, armR=60, elbR=60)
    f.effect(m + 0.1, "hearts", B1[18] - m, x=540, y=G - 760, s=1.1)
    sh(m, B1[18], "party", two(540, z=1.25), two(540, z=1.32), cast=["beto", "bruna"])
    ui(tag(w(18, "abraço"), B1[18], "UM ABRAÇO DO ANIVERSARIANTE"))
    sfx((w(18, "pedaço"), "ui_pop", 0.4), (w(18, "abraço"), "ding", 0.6))

    # ===================================================================== 19. and you: what would you order on your birthday? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **dict(POINT, **HAT))
    put("bruna", t, 680, expr="joy", flip=-1)
    balloons(t)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "party", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "O QUE VOCÊ IA MANDAR?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="O QUE VOCÊ IA MANDAR NO SEU NIVER?")))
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
