"""'Milagre de Natal', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice milagre && python -m toon2d.beto_voice milagre      word timings
python -m toon2d.milagre --check                                            check_*.jpg
python -m toon2d.milagre                                                    out.mp4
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
from . import natal_art as NA
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "milagre")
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
        arv=f.prop("arv", NA.arvore_natal, x=-3000, y=G, s=1.0, lit=1.0, ph=0.0, z=-80),
        est=f.prop("est", NA.estrela, x=-3000, y=G, s=1.0, glow=1.0, ph=0.0, z=-70),
        peru=f.prop("peru", NA.peru, x=-3000, y=G, s=1.0, glow=0.0, z=215),
        pan=f.prop("pan", NA.panetone, x=-3000, y=G, s=1.0, z=215),
        mesa=f.prop("mesa", NA.mesa_ceia, x=-3000, y=G, s=1.0, full=0.0, ph=0.0, z=200),
        mesa2=f.prop("mesa2", NA.mesa_ceia, x=-3000, y=G, s=1.0, full=1.0, ph=0.0, z=200),
        jan=f.prop("jan", NA.janela_luz, x=-3000, y=G, s=1.0, col=float(0x4DABF7), a=1.0, cover=0.0, ph=0.0, z=-90),
        neve=f.prop("neve", NA.neve, x=-3000, y=G, s=1.0, ph=0.0, a=1.0, z=985),
        moe=f.prop("moe", NA.moedas, x=-3000, y=G, s=1.0, n=7.0, z=215),
        tri=f.prop("tri", NA.triciclo, x=-3000, y=G, s=1.0, z=220),
        lata=f.prop("lata", NA.tel_lata, x=-3000, y=G, s=1.0, z=930),
        bici=f.prop("bici", NA.bicicleta, x=-3000, y=G, s=1.0, col=float(0xE03131), z=210),
        meia=f.prop("meia", NA.meia, x=-3000, y=G, s=1.0, rot=0.0, z=930),
        boi=f.prop("boi", NA.boina_voa, x=-3000, y=G, s=1.0, rot=0.0, z=930),
        caixa=f.prop("caixa", NA.caixa, x=-3000, y=G, s=1.0, z=-5),
        carr=f.prop("carr", NA.carrinho, x=-3000, y=G, s=1.0, full=1.0, z=220),
        copo=f.prop("copo", NA.refri, x=-3000, y=G, s=1.0, z=215),
        bri=f.prop("bri", NA.brilho, x=-3000, y=G, s=1.0, col=float(0x4DABF7), a=1.0, ph=0.0, z=-95),
        bri2=f.prop("bri2", NA.brilho, x=-3000, y=G, s=1.0, col=float(0x4DABF7), a=1.0, ph=0.0, z=-95),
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
    bal("bbobo", "PEDIR PROS OUTROS|É COISA DE BOBO!")
    bal("bpeco", "EU PEÇO QUE O SEU ZÉ|NÃO PASSE O NATAL SOZINHO.")
    bal("bseco", "ESSE PERU|TÁ SECO!")
    RULES = []
    SHOUT = dict(armL=150, elbL=40, armR=150, elbR=40)
    UP = dict(armL=165, elbL=10, armR=165, elbR=10)
    PRAY = dict(armL=55, elbL=125, armR=55, elbR=125)
    HUG = dict(armL=85, elbL=35, armR=85, elbR=35)
    GOLD = float(0xFFD43B)
    ZE = dict(over=NA.boina)

    def scene(t):
        clear(t)

    def snow(t, t1):
        P["neve"].at(t, 0, x=540, y=G + 400, s=1.0, ph=0.0, a=1.0)
        P["neve"].at(t, t1 - t, "lin", ph=(t1 - t))

    def star(t, t1, x=540, y=G - 1250, s=0.8):
        P["est"].at(t, 0, x=x, y=y, s=s, glow=1.0, ph=0.0)
        P["est"].at(t, t1 - t, "lin", ph=(t1 - t))

    def wish(n, t, x, **kw):
        put(n, t, x, expr="joy", **dict(PRAY, **kw))
        f.effect(t + 0.1, "sparkle", 0.8, x=x, y=G - 700, s=0.8)

    def glowgold(t, t1, x, y, s=1.0):
        P["bri"].at(t, 0, x=x, y=y, s=s, col=GOLD, a=0.9, ph=0.0)
        P["bri"].at(t, t1 - t, "lin", ph=(t1 - t))

    # ===================================================================== 0. hook: here, at Christmas, every wish becomes a miracle, but only if you wish for someone else (L0)
    t = B0[0]
    m = w(0, 9) - 0.1
    scene(t)
    star(t, m, y=G - 1000, s=0.2)
    P["est"].at(t + 0.2, 0.4, "back", s=1.0)
    f.effect(t + 0.25, "burst", 0.7, x=540, y=G - 1000, s=1.6)
    f.shake(t + 0.25, 0.4, 18)
    wish("e4", t, 540)
    snow(t, m)
    sh(t, m, "praca_noite", two(540, y=G - 500, z=0.9), two(540, y=G - 500, z=0.97), cast=["e4"])
    RULES.append(rule(0.05, B1[0], "PEDIU PRO OUTRO = MILAGRE"))
    ui(pow_(t + 0.25, m, "MILAGRE!"))
    wish("e4", m, 330)
    put("e1", m, 760, expr="love", flip=-1, **UP)
    glowgold(m, B1[0], 760, G - 450, s=0.8)
    f.effect(m + 0.2, "hearts", B1[0] - m, x=760, y=G - 800, s=1.0)
    sh(m, B1[0], "praca_noite", two(540, z=1.1), two(540, z=1.17), cast=["e4", "e1"])
    ui(tag(w(0, "outra"), B1[0], "SÓ SE PEDIR PRA OUTRA PESSOA"))
    sfx((t + 0.25, "sparkle", 0.7), (t + 0.3, "boom", 0.4), (m + 0.2, "ding", 0.6))

    # ===================================================================== 1. whoever wishes for themselves gets the opposite: a boy wished for a video game and got an old sock (L1)
    t = B0[1]
    m = w(1, 8) - 0.1
    scene(t)
    put("e6", t, 540, expr="smug", armL=150, elbL=150, armR=150, elbR=150)
    sh(t, m, "praca_noite", cl(540, "e6", 1.35), cl(540, "e6", 1.48), cast=["e6"])
    ui(tag(w(1, "si"), m, "PRA SI MESMO = O CONTRÁRIO"))
    wish("e6", m, 540)
    hy = G - 410 * H["e6"]
    P["meia"].at(w(1, "meia") - 0.4, 0, x=560, y=G - 1700, s=0.9, rot=0.0)
    P["meia"].at(w(1, "meia") - 0.4, 0.4, "lin", y=hy - 160, rot=25)
    A["e6"].at(w(1, "meia"), 0.15, expr="shock", armL=8, elbL=10, armR=8, elbR=10, squash=0.92)
    A["e6"].at(w(1, "meia") + 0.2, 0.15, squash=1.0)
    sh(m, B1[1], "praca_noite", cl(540, "e6", 1.3), cl(540, "e6", 1.42), cast=["e6"])
    ui(tag(w(1, "videogame"), w(1, "meia"), "PEDIU UM VIDEOGAME"))
    ui(pow_(w(1, "meia"), B1[1], "UMA MEIA VELHA!"))
    sfx((m, "sparkle", 0.4), (w(1, "meia") - 0.4, "fiiiu_down", 0.5), (w(1, "meia"), "hit_soft", 0.6), (w(1, "velha"), "laugh_crowd", 0.5))

    # ===================================================================== 2. a girl wished to get rich and woke up with a five-cent coin on her forehead (L2)
    t = B0[2]
    m = w(2, 7) - 0.1
    scene(t)
    wish("garota", t, 540)
    f.effect(t + 0.2, "stars", m - t, x=540, y=G - 900, s=0.9)
    sh(t, m, "quarto_noite", cl(540, "garota", 1.35), cl(540, "garota", 1.48), cast=["garota"])
    ui(tag(w(2, "rica"), m, "PEDIU PRA FICAR RICA"))
    hy = G - 410 * H["garota"]
    put("garota", m, 540, expr="shock")
    P["moe"].at(w(2, "moeda"), 0, x=560, y=hy - 50, s=0.9, n=1.0, z=900)
    f.effect(w(2, "moeda"), "zap", 0.5, x=560, y=hy - 70, s=0.6)
    sh(m, B1[2], "quarto_noite", cl(540, "garota", 1.6), cl(540, "garota", 1.75), cast=["garota"])
    ui(pow_(w(2, "centavos"), B1[2], "5 CENTAVOS NA TESTA!"))
    sfx((t + 0.2, "sparkle", 0.4), (w(2, "moeda"), "coin", 0.7), (w(2, "testa"), "laugh_crowd", 0.5))

    # ===================================================================== 3. but dona Cida wished for her neighbour to walk again, and he danced in the square all night (L3)
    t = B0[3]
    m = w(3, 10) - 0.1
    scene(t)
    wish("senhora", t, 330)
    put("juiz", t, 780, expr="sad", flip=-1, armL=30, elbL=20, armR=30, elbR=20)
    sh(t, m, "praca_noite", two(560, z=1.05), two(560, z=1.12), cast=["senhora", "juiz"])
    lab(0, w(3, "cida"), "DONA CIDA", 330, n="senhora")
    ROT[0].at(w(3, "vizinho"), 0, x=-3000)
    ui(tag(w(3, "vizinho"), m, "PRO VIZINHO VOLTAR A ANDAR"))
    put("juiz", m, 540, expr="joy", **UP)
    for j in range(int((B1[3] - m) / 0.3)):
        A["juiz"].at(m + 0.3 * j, 0.15, "back", jump=40 if j % 2 else 0, lean=10 if j % 2 else -10,
                     armL=165 if j % 2 else 120, armR=120 if j % 2 else 165)
    for n, x in (("e1", 150), ("e5", 930)):
        put(n, m, x, expr="joy", s=0.85, flip=-1 if x > 540 else 1, **SHOUT)
    f.effect(m + 0.1, "stars", B1[3] - m, x=540, y=G - 800, s=1.1)
    snow(m, B1[3])
    sh(m, B1[3], "praca_noite", two(540, z=1.0), two(540, z=1.06), cast=["juiz", "e1", "e5"])
    ui(pow_(w(3, "dançou"), B1[3], "DANÇOU A NOITE INTEIRA!"))
    sfx((t + 0.1, "sparkle", 0.4), (m, "applause", 0.6), (m + 0.3, "boing", 0.4))

    # ===================================================================== 4. I'm Beto; this year I'd kept a wish for months (L4)
    t = B0[4]
    m = w(4, 4) - 0.1
    scene(t)
    put("beto", t, 540, expr="smile")
    A["beto"].at(t + 0.2, 0.2, armR=150, elbR=60)
    A["beto"].at(t + 0.7, 0.2, armR=8, elbR=10)
    sh(t, m, "quarto_noite", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    lab(1, w(4, "beto"), "BETO", 540)
    ROT[1].at(m, 0, x=-3000)
    put("beto", m, 540, expr="happy", hold=FE.lista, **HOLD)
    f.effect(m + 0.1, "sparkle", B1[4] - m, x=600, y=G - 400, s=0.9)
    sh(m, B1[4], "quarto_noite", cl(540, "beto", 1.5), cl(540, "beto", 1.65), cast=["beto"])
    ui(tag(w(4, "guardado"), B1[4], "UM PEDIDO GUARDADO HÁ MESES"))
    sfx((w(4, "beto"), "ui_pop", 0.4), (w(4, "pedido"), "ding", 0.5))

    # ===================================================================== 5. seu Zé, the school doorman, lived alone; he'd spend Christmas alone, eating bread with coffee (L5)
    t = B0[5]
    m = w(5, 9) - 0.1
    m2 = w(5, 15) - 0.1
    scene(t)
    put("homem", t, 540, expr="smile", **ZE)
    sh(t, m, "escola", cl(540, "homem", 1.35), cl(540, "homem", 1.48), cast=["homem"])
    lab(2, w(5, "zé"), "SEU ZÉ", 540, n="homem")
    ROT[2].at(w(5, "porteiro"), 0, x=-3000)
    ui(tag(w(5, "porteiro"), m, "O PORTEIRO DA ESCOLA"))
    put("homem", m, 380, expr="sad", **ZE)
    P["table"].at(m, 0, x=760, y=G, s=1.0)
    sh(m, m2, "kitchen_night", two(560, z=1.05), two(560, z=1.12), cast=["homem"])
    ui(tag(w(5, "natal"), m2, "O NATAL SOZINHO"))
    put("homem", m2, 540, expr="sad", hold=PB.pao, **dict(HOLD, **ZE))
    for j in range(int((B1[5] - m2) / 0.3)):
        A["homem"].at(m2 + 0.3 * j, 0.12, nod=10 if j % 2 else -4)
    sh(m2, B1[5], "kitchen_night", cl(540, "homem", 1.5), cl(540, "homem", 1.65), cast=["homem"])
    ui(tag(w(5, "pão"), B1[5], "PÃO COM CAFÉ"))
    sfx((w(5, "sozinho"), "sad", 0.4), (m2, "crickets", 0.5))

    # ===================================================================== 6. but Alfredo, the show-off, said wishing for others was for losers (L6)
    t = B0[6]
    m = w(6, 9) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", armR=165, elbR=110)
    sh(t, m, "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.42), cast=["alfredo"])
    lab(0, w(6, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[0].at(w(6, "garoto"), 0, x=-3000)
    ui(tag(w(6, "metido"), m, "O MAIS METIDO DA ESCOLA"))
    put("alfredo", m, 680, expr="joy", flip=-1, **POINT)
    put("beto", m, 330, expr="sad")
    bub("bbobo", m + 0.05, B1[6], 680, 520, side=-1, s=1.0)
    sh(m, B1[6], "escola", two(520, z=1.2), two(520, z=1.28), cast=["alfredo", "beto"])
    sfx((m + 0.05, "laugh_crowd", 0.5))

    # ===================================================================== 7. he wished for a gold bike for himself, and got a pink plastic tricycle (L7)
    t = B0[7]
    m = w(7, 8) - 0.1
    scene(t)
    wish("alfredo", t, 330)
    P["bici"].at(t, 0, x=780, y=G - 40, s=1.0, col=GOLD)
    glowgold(t, m, 780, G - 200, s=0.6)
    sh(t, m, "praca_noite", two(560, z=1.05), two(560, z=1.12), cast=["alfredo"])
    ui(tag(w(7, "ouro"), m, "UMA BICICLETA DE OURO"))
    put("alfredo", m, 330, expr="shock", armL=150, elbL=150, armR=150, elbR=150)
    P["bici"].at(m, 0, x=-3000)
    P["tri"].at(m, 0, x=760, y=G - 30, s=1.0)
    f.effect(m + 0.02, "puf", 0.6, x=760, y=G - 180, s=0.8)
    sh(m, B1[7], "praca_noite", two(560, z=1.1), two(560, z=1.17), cast=["alfredo"])
    ui(pow_(w(7, "triciclo"), B1[7], "TRICICLO ROSA!"))
    sfx((t + 0.1, "sparkle", 0.5), (m + 0.02, "puf", 0.6), (w(7, 14), "laugh_crowd", 0.6))

    # ===================================================================== 8. then he wished for a new phone, and got a tin-can phone with a string (L8)
    t = B0[8]
    m = w(8, 5) - 0.1
    scene(t)
    wish("alfredo", t, 540)
    f.effect(t + 0.2, "quest", m - t, x=540, y=G - 900, s=0.8)
    sh(t, m, "praca_noite", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.48), cast=["alfredo"])
    ui(tag(w(8, "celular"), m, "UM CELULAR NOVO"))
    hy = G - 410 * H["alfredo"]
    put("alfredo", m, 540, expr="angry", armR=120, elbR=120)
    P["lata"].at(m, 0, x=680, y=hy + 40, s=0.8)
    f.effect(m + 0.02, "puf", 0.6, x=680, y=hy, s=0.6)
    sh(m, B1[8], "praca_noite", cl(560, "alfredo", 1.4), cl(560, "alfredo", 1.55), cast=["alfredo"])
    ui(pow_(w(8, "lata"), B1[8], "TELEFONE DE LATA!"))
    sfx((t + 0.2, "sparkle", 0.4), (m + 0.02, "puf", 0.6), (w(8, "barbante"), "boing", 0.5))

    # ===================================================================== 9. on Christmas Eve I looked at the brightest star in the sky and made my wish (L9)
    t = B0[9]
    m = w(9, 12) - 0.1
    scene(t)
    star(t, m, x=760, y=G - 1150, s=0.7)
    put("beto", t, 360, expr="smile", lean=-8)
    snow(t, m)
    sh(t, m, "bairro_noite", two(540, y=G - 420, z=0.85), two(540, y=G - 420, z=0.9), cast=["beto"])
    ui(tag(w(9, "véspera"), m, "VÉSPERA DE NATAL"))
    wish("beto", m, 540)
    glowgold(m, B1[9], 540, G - 600, s=0.7)
    sh(m, B1[9], "bairro_noite", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    ui(tag(w(9, "pedido"), B1[9], "O MEU PEDIDO"))
    sfx((t + 0.1, "sparkle", 0.4), (m, "rise", 0.4))

    # ===================================================================== 10. "I wish seu Zé won't spend Christmas alone" (L10)
    t = B0[10]
    scene(t)
    wish("beto", t, 540)
    glowgold(t, B1[10], 540, G - 600, s=0.8)
    bub("bpeco", t + 0.1, B1[10], 540, 500, side=1, s=1.0)
    snow(t, B1[10])
    sh(t, B1[10], "bairro_noite", cl(540, "beto", 1.5), cl(540, "beto", 1.7), cast=["beto"])
    sfx((t + 0.1, "ui_confirm", 0.5), (w(10, "sozinho"), "sparkle", 0.6))

    # ===================================================================== 11. the star blinked three times and slowly came down onto seu Zé's house (L11)
    t = B0[11]
    m = w(11, 6) - 0.1
    scene(t)
    star(t, m, x=540, y=G - 700, s=1.2)
    for k in range(3):
        tb = w(11, "piscou") + 0.3 * k
        P["est"].at(tb, 0.05, glow=0.0, s=1.0)
        P["est"].at(tb + 0.15, 0.1, "back", glow=1.0, s=1.3)
    sh(t, m, "bairro_noite", two(540, y=G - 650, z=1.05), two(540, y=G - 650, z=1.1), cast=[])
    ui(pow_(w(11, "piscou"), m, "PISCOU 3 VEZES!"))
    star(m, B1[11], x=540, y=G - 1400, s=0.6)
    P["est"].at(m + 0.1, B1[11] - m - 0.2, "ease", y=G - 650)
    glowgold(B1[11] - 0.4, B1[11], 540, G - 500, s=1.0)
    snow(m, B1[11])
    sh(m, B1[11], "bairro_noite", two(540, y=G - 650, z=0.8), two(540, y=G - 650, z=0.85), cast=[])
    ui(tag(w(11, "casa"), B1[11], "NA CASA DO SEU ZÉ"))
    sfx((w(11, "piscou"), "ding", 0.4), (w(11, "piscou") + 0.3, "ding", 0.4), (w(11, "piscou") + 0.6, "ding", 0.5), (m + 0.1, "fiiiu_down", 0.4))

    # ===================================================================== 12. his house filled with light; a Christmas tree and a huge table appeared (L12)
    t = B0[12]
    m = w(12, 5) - 0.1
    scene(t)
    put("homem", t, 540, expr="sad", **ZE)
    A["homem"].at(w(12, "luz"), 0.15, expr="shock", jump=30, armL=150, elbL=150, armR=150, elbR=150)
    A["homem"].at(w(12, "luz") + 0.2, 0.15, jump=0)
    P["bri"].at(w(12, "luz"), 0, x=540, y=G - 500, s=0.2, col=GOLD, a=1.0)
    P["bri"].at(w(12, "luz"), 0.4, "back", s=2.5)
    f.effect(w(12, "luz"), "burst", 0.6, x=540, y=G - 500, s=1.5)
    sh(t, m, "kitchen_night", cl(540, "homem", 1.35), cl(540, "homem", 1.48), cast=["homem"])
    ui(pow_(w(12, "luz"), m, "ENCHEU DE LUZ!"))
    put("homem", m, 840, expr="moved", flip=-1, z=300, **ZE)
    P["arv"].at(m, 0, x=-3000, y=G, s=0.75, lit=1.0, ph=0.0)
    P["arv"].at(w(12, "árvore"), 0, x=170)
    P["arv"].at(w(12, "árvore"), B1[12] - w(12, "árvore"), "lin", ph=2 * (B1[12] - w(12, "árvore")))
    f.effect(w(12, "árvore"), "puf", 0.5, x=170, y=G - 300, s=0.9)
    P["mesa2"].at(m, 0, x=-3000, y=G, s=0.72, full=2.0, ph=0.0)
    P["mesa2"].at(w(12, "mesa"), 0, x=560)
    P["mesa2"].at(w(12, "mesa"), B1[12] - w(12, "mesa"), "lin", ph=B1[12] - w(12, "mesa"))
    f.effect(w(12, "mesa"), "puf", 0.5, x=560, y=G - 300, s=1.0)
    sh(m, B1[12], "kitchen_night", two(540, z=0.95), two(540, z=1.0), cast=["homem"])
    ui(tag(w(12, "enorme"), B1[12], "ÁRVORE E UMA MESA ENORME"))
    sfx((w(12, "luz"), "sparkle", 0.7), (w(12, "árvore"), "pop", 0.6), (w(12, "mesa"), "pop", 0.6))

    # ===================================================================== 13. the doorbell rang: seu Zé's daughter, who hadn't come in ten years (L13)
    t = B0[13]
    m = w(13, 4) - 0.1
    scene(t)
    put("homem", t, 540, expr="shock", **ZE)
    A["homem"].at(w(13, "tocou"), 0.15, flip=-1)
    sh(t, m, "kitchen_night", cl(540, "homem", 1.4), cl(540, "homem", 1.55), cast=["homem"])
    ui(pow_(w(13, "campainha"), m, "DING DONG!"))
    put("professora", m, 540, expr="moved")
    snow(m, B1[13])
    sh(m, B1[13], "bairro_noite", cl(540, "professora", 1.35), cl(540, "professora", 1.48), cast=["professora"])
    lab(1, w(13, "filha"), "A FILHA", 540, n="professora")
    ROT[1].at(w(13, "aparecia"), 0, x=-3000)
    ui(tag(w(13, "dez"), B1[13], "10 ANOS SEM APARECER"))
    sfx((w(13, "campainha"), "ding", 0.6), (w(13, "campainha") + 0.3, "ding", 0.5), (m, "door_open", 0.5))

    # ===================================================================== 14. she brought his grandkids; seu Zé hugged everyone so hard his hat flew off (L14)
    t = B0[14]
    m = w(14, 5) - 0.1
    scene(t)
    put("professora", t, 540, expr="happy")
    put("e8", t, 300, expr="joy", s=0.75, **UP)
    put("e6", t, 780, expr="joy", s=0.75, flip=-1, **UP)
    snow(t, m)
    sh(t, m, "bairro_noite", two(540, z=1.05), two(540, z=1.12), cast=["professora", "e8", "e6"])
    ui(tag(w(14, "netos"), m, "OS NETOS!"))
    hy = G - 410 * H["homem"]
    put("homem", m, 560, expr="moved", z=50, **dict(HUG, **ZE))
    put("professora", m, 760, expr="moved", flip=-1)
    put("e8", m, 380, expr="joy", s=0.75)
    put("e6", m, 640, expr="joy", s=0.75, flip=-1, z=100)
    A["homem"].at(w(14, "abraçou"), 0.2, squash=0.95, nod=8)
    A["homem"].at(w(14, "voou"), 0, over=None)
    P["boi"].at(w(14, "voou"), 0, x=560, y=hy - 120, s=1.0, rot=0.0)
    P["boi"].at(w(14, "voou"), B1[14] - w(14, "voou"), "out", y=hy - 900, rot=720, x=700)
    f.effect(m + 0.1, "hearts", B1[14] - m, x=560, y=G - 700, s=1.1)
    sh(m, B1[14], "bairro_noite", two(560, z=1.15), two(560, z=1.22), cast=["homem", "professora", "e8", "e6"])
    ui(pow_(w(14, "voou"), B1[14], "O CHAPÉU VOOU!"))
    sfx((w(14, "abraçou"), "hit_soft", 0.4), (w(14, "voou"), "whoosh", 0.6), (w(14, "voou") + 0.1, "boing", 0.4))

    # ===================================================================== 15. then Bruna, Alfredo's sister, arrived; she had made a wish too (L15)
    t = B0[15]
    m = w(15, 8) - 0.1
    scene(t)
    put("bruna", t, 540, expr="smile")
    snow(t, m)
    sh(t, m, "bairro_noite", cl(540, "bruna", 1.35), cl(540, "bruna", 1.48), cast=["bruna"])
    lab(2, w(15, "bruna"), "BRUNA", 540, n="bruna")
    ROT[2].at(w(15, "irmã"), 0, x=-3000)
    ui(tag(w(15, "irmã"), m, "A IRMÃ DO ALFREDO"))
    wish("bruna", m, 540)
    glowgold(m, B1[15], 540, G - 600, s=0.7)
    sh(m, B1[15], "bairro_noite", cl(540, "bruna", 1.45), cl(540, "bruna", 1.6), cast=["bruna"])
    ui(tag(w(15, "pedido"), B1[15], "ELA TAMBÉM FEZ UM PEDIDO"))
    sfx((w(15, "bruna"), "ui_pop", 0.4), (m + 0.1, "sparkle", 0.5))

    # ===================================================================== 16. she wished Beto a happy Christmas, and snow started falling on the town, for the first time (L16)
    t = B0[16]
    m = w(16, 9) - 0.1
    scene(t)
    put("bruna", t, 680, expr="love", flip=-1, **PRAY)
    put("beto", t, 380, expr="happy")
    f.effect(t + 0.2, "hearts", m - t, x=540, y=G - 800, s=1.0)
    sh(t, m, "bairro_noite", two(530, z=1.2), two(530, z=1.28), cast=["bruna", "beto"])
    ui(tag(w(16, "feliz"), m, "UM NATAL FELIZ PRO BETO"))
    put("bruna", m, 680, expr="joy", flip=-1, **UP)
    put("beto", m, 400, expr="joy", **UP)
    for n in ("bruna", "beto"):
        A[n].at(w(16, "neve"), 0.2, "back", jump=50)
        A[n].at(w(16, "neve") + 0.25, 0.2, jump=0)
    snow(w(16, "neve") - 0.3, B1[16])
    P["neve"].at(m, 0, a=0.0)
    P["neve"].at(w(16, "neve") - 0.3, 0.5, a=1.0)
    sh(m, B1[16], "bairro_noite", two(540, y=G - 200, z=0.95), two(540, y=G - 200, z=1.0), cast=["bruna", "beto"])
    ui(pow_(w(16, "neve"), B1[16], "NEVE! PELA PRIMEIRA VEZ"))
    sfx((t + 0.2, "ding", 0.5), (w(16, "neve"), "sparkle", 0.7), (w(16, "primeira"), "applause", 0.4))

    # ===================================================================== 17. then Alfredo finally wished for someone else: a friend for Beto (L17)
    t = B0[17]
    m = w(17, 8) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="worried")
    A["alfredo"].at(w(17, "finalmente"), 0.3, expr="joy", **PRAY)
    snow(t, m)
    sh(t, m, "bairro_noite", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.48), cast=["alfredo"])
    ui(tag(w(17, "finalmente"), m, "FINALMENTE..."))
    wish("alfredo", m, 540)
    glowgold(m, B1[17], 540, G - 600, s=0.8)
    snow(m, B1[17])
    sh(m, B1[17], "bairro_noite", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.65), cast=["alfredo"])
    ui(pow_(w(17, "amigo"), B1[17], "UM AMIGO PRO BETO"))
    sfx((w(17, "finalmente"), "rise", 0.5), (w(17, "amigo"), "sparkle", 0.7))

    # ===================================================================== 18. and he got a friend: himself; now he comes every Christmas, and complains about the food (L18)
    t = B0[18]
    m = w(18, 7) - 0.1
    scene(t)
    put("beto", t, 380, expr="shock")
    put("alfredo", t, 900, expr="shock", flip=-1)
    A["alfredo"].at(t + 0.3, 0.3, "back", x=620, **HUG)
    A["beto"].at(t + 0.6, 0.2, expr="joy", **HUG)
    f.effect(t + 0.3, "zap", 0.5, x=700, y=G - 500, s=1.0)
    f.effect(t + 0.65, "hearts", m - t - 0.65, x=500, y=G - 800, s=1.0)
    snow(t, m)
    sh(t, m, "bairro_noite", two(520, z=1.2), two(520, z=1.28), cast=["beto", "alfredo"])
    ui(pow_(w(18, "ele"), m, "ELE MESMO!"))
    P["arv"].at(m, 0, x=150, y=G, s=0.7, lit=1.0, ph=0.0)
    P["arv"].at(m, END - m, "lin", ph=2 * (END - m))
    P["mesa2"].at(m, 0, x=560, y=G, s=0.72, full=1.0)
    put("alfredo", m, 820, expr="angry", flip=-1, z=300, **SHOUT)
    put("beto", m, 320, expr="joy", z=300)
    bub("bseco", w(18, "reclama"), B1[18], 800, 520, side=-1, s=1.0)
    sh(m, B1[18], "sala_casa", two(560, z=0.95), two(560, z=1.0), cast=["alfredo", "beto"])
    ui(tag(w(18, "natal"), w(18, "reclama"), "TODO NATAL NA MINHA CASA"))
    sfx((t + 0.3, "zap", 0.5), (t + 0.65, "ding", 0.5), (w(18, "reclama"), "ui_error", 0.5), (w(18, "comida"), "laugh_crowd", 0.6))

    # ===================================================================== 19. and you: what miracle would you wish for someone else? comment! (L19)
    t = B0[19]
    scene(t)
    P["arv"].at(t, 0, x=540, y=G - 20, s=0.7, lit=1.0)
    P["arv"].at(t, END - t, "lin", ph=(END - t) * 2)
    put("beto", t, 280, expr="joy", over=NA.gorro, **POINT)
    put("bruna", t, 800, expr="joy", flip=-1, over=NA.gorro)
    snow(t, END)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "sala_casa", two(540, z=1.0), push(two(540, z=1.0), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUAL MILAGRE VOCÊ IA PEDIR?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUAL MILAGRE VOCÊ IA PEDIR?")))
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
