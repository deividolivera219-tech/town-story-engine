"""'Ano Melhor', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice anonovo && python -m toon2d.beto_voice anonovo      word timings
python -m toon2d.anonovo --check                                            check_*.jpg
python -m toon2d.anonovo                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "anonovo")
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
        casa=f.prop("casa", NA.casebre, x=-3000, y=G, s=1.0, fix=0.0, ph=0.0, z=-150),
        fogos=f.prop("fogos", NA.fogos, x=-3000, y=G, s=1.0, ph=0.0, n=5.0, a=1.0, z=-1500),
        gel=f.prop("gel", NA.geladeira, x=-3000, y=G, s=1.0, full=0.0, z=-60),
        brig=f.prop("brig", NA.brigadeiros, x=-3000, y=G, s=1.0, n=12.0, z=215),
        churr=f.prop("churr", NA.churrasqueira, x=-3000, y=G, s=1.0, ph=0.0, z=-40),
        portao=f.prop("portao", NA.portao, x=-3000, y=G, s=1.0, z=300),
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

    bal("bano", "ANO|MELHOR!")
    bal("bano2", "ANO MELHOR!")
    bal("bcaixa", "SUA CASA PARECE UMA|CAIXA DE SAPATO!")
    bal("bconv", "FESTA É SÓ|PRA CONVIDADO!")
    bal("bpedido", "ANO QUE VEM, EU QUERO|AJUDAR A MINHA MÃE.")
    bal("bfilho", "ANO MELHOR,|FILHO.")
    bal("bshh", "NÃO CONTA|PRA NINGUÉM!")
    bal("btodos", "AQUI, TODO MUNDO|É CONVIDADO!")
    RULES = []
    SHOUT = dict(armL=150, elbL=40, armR=150, elbR=40)
    UP = dict(armL=165, elbL=10, armR=165, elbR=10)
    PRAY = dict(armL=55, elbL=125, armR=55, elbR=125)
    HUG = dict(armL=85, elbL=35, armR=85, elbR=35)
    LY = {k: v for k, v in LIE.items() if k not in ("y", "expr")}
    GOLD = float(0xFFD43B)
    BRIG = dict(hold=NA.brigadeiros_mao, **HOLD)
    COINS = dict(hold=NA.moedas_mao, **HOLD)

    def scene(t):
        clear(t)

    def fire(t, t1, n=5.0, y=G - 1250, s=1.0):
        P["fogos"].at(t, 0, x=540, y=y, s=s, ph=0.0, n=n, a=1.0)
        P["fogos"].at(t, t1 - t, "lin", ph=(t1 - t))

    def house(t, t1, x=540, fix=0.0, s=1.0):
        P["casa"].at(t, 0, x=x, y=G, s=s, fix=fix, ph=0.0)
        P["casa"].at(t, t1 - t, "lin", ph=(t1 - t))

    def glowgold(t, t1, x, y, s=1.0):
        P["bri"].at(t, 0, x=x, y=y, s=s, col=GOLD, a=0.9, ph=0.0)
        P["bri"].at(t, t1 - t, "lin", ph=(t1 - t))

    def crowd(t, names=(("e1", 150), ("e3", 380), ("e5", 700), ("e7", 930)), expr="joy", s=0.9, **kw):
        for n, x in names:
            put(n, t, x, expr=expr, s=s, flip=-1 if x > 540 else 1, **kw)

    # ===================================================================== 0. hook: here, every New Year, people tell each other "a better year!" (L0)
    t = B0[0]
    m = w(0, 7) - 0.1
    scene(t)
    fire(t, m, n=7.0, y=G - 1150)
    crowd(t, expr="joy", **UP)
    for k, (n, x) in enumerate((("e1", 150), ("e3", 380), ("e5", 700), ("e7", 930))):
        A[n].at(t + 0.15 + 0.08 * k, 0.2, "back", jump=60)
        A[n].at(t + 0.4 + 0.08 * k, 0.2, jump=0)
    f.effect(t + 0.15, "burst", 0.7, x=540, y=G - 1100, s=1.6)
    f.shake(t + 0.15, 0.4, 16)
    sh(t, m, "bairro_noite", two(540, y=G - 450, z=0.9), two(540, y=G - 450, z=0.96), cast=["e1", "e3", "e5", "e7"])
    RULES.append(rule(0.05, B1[0], 'TODO ANO NOVO: "ANO MELHOR!"'))
    ui(pow_(t + 0.15, m, "FELIZ ANO NOVO!"))
    put("e1", m, 380, expr="joy", **HUG)
    put("e5", m, 680, expr="joy", flip=-1, **HUG)
    bub("bano", w(0, 11) - 0.1, B1[0], 540, 520, side=1, s=1.1)
    fire(m, B1[0], n=4.0, y=G - 1100)
    f.effect(m + 0.1, "hearts", B1[0] - m, x=540, y=G - 800, s=1.0)
    sh(m, B1[0], "bairro_noite", two(530, z=1.2), two(530, z=1.28), cast=["e1", "e5"])
    sfx((t + 0.15, "boom", 0.7), (t + 0.3, "applause", 0.5), (w(0, 11), "ui_confirm", 0.6))

    # ===================================================================== 1. and whoever wishes it from the heart at midnight gets a better year for real (L1)
    t = B0[1]
    m = w(1, 8) - 0.1
    scene(t)
    put("e3", t, 540, expr="joy", **PRAY)
    fire(t, m, n=4.0, y=G - 1150)
    sh(t, m, "bairro_noite", cl(540, "e3", 1.2, y=G), cl(540, "e3", 1.3), cast=["e3"])
    ui(tag(w(1, "coração"), m, "COM O CORAÇÃO, À MEIA-NOITE"))
    put("e3", m, 540, expr="joy", **UP)
    glowgold(m, B1[1], 540, G - 500, s=0.9)
    f.effect(m + 0.1, "sparkle", B1[1] - m, x=540, y=G - 700, s=1.2)
    sh(m, B1[1], "bairro_noite", cl(540, "e3", 1.4), cl(540, "e3", 1.55), cast=["e3"])
    ui(pow_(w(1, "verdade"), B1[1], "UM ANO MELHOR DE VERDADE!"))
    sfx((t + 0.1, "boom", 0.3), (m + 0.1, "sparkle", 0.7))

    # ===================================================================== 2. I'm Beto; last year I lived with my mom in a tiny house with a leaking roof (L2)
    t = B0[2]
    m = w(2, 4) - 0.1
    scene(t)
    put("beto", t, 540, expr="sad")
    sh(t, m, "room_night", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    lab(0, w(2, "beto"), "BETO", 540)
    ROT[0].at(m, 0, x=-3000)
    house(m, B1[2], x=540, s=1.15)
    put("mae_beto", m, 170, expr="sad", z=400)
    put("beto", m, 900, expr="sad", flip=-1, z=400)
    sh(m, B1[2], "bairro", two(540, y=G - 150, z=0.95), two(540, y=G - 150, z=1.0), cast=["mae_beto", "beto"])
    ui(tag(w(2, "pequena"), B1[2], "TELHADO PINGANDO"))
    sfx((w(2, "beto"), "ui_pop", 0.3), (w(2, "pingando"), "sad", 0.5))

    # ===================================================================== 3. only water in the fridge; some days I went to bed hungry (L3)
    t = B0[3]
    m = w(3, 5) - 0.1
    scene(t)
    P["gel"].at(t, 0, x=700, y=G, s=1.0, full=0.0)
    put("beto", t, 330, expr="sad")
    sh(t, m, "kitchen_night", two(540, z=1.0), two(540, z=1.06), cast=["beto"])
    ui(tag(w(3, "água"), m, "SÓ TINHA ÁGUA"))
    P["gel"].at(m, 0, x=-3000)
    P["bed"].at(m, 0, x=540, y=G, s=1.0)
    put("beto", m, 760, y=G - 100, z=300, expr="sad", **LY)
    f.effect(m + 0.3, "quest", B1[3] - m - 0.3, x=500, y=G - 500, s=0.7)
    sh(m, B1[3], "quarto_noite", two(540, z=1.1), two(540, z=1.15), cast=["beto"])
    ui(tag(w(3, "fome"), B1[3], "DORMIA COM FOME"))
    sfx((t + 0.1, "door_open", 0.4), (m, "crickets", 0.5), (w(3, "fome"), "sad", 0.5))

    # ===================================================================== 4. my mom cleaned other people's houses all day, and the money still wasn't enough (L4)
    t = B0[4]
    m = w(4, 11) - 0.1
    scene(t)
    put("mae_beto", t, 540, expr="effort", armR=110, elbR=60)
    for j in range(int((m - t) / 0.25)):
        A["mae_beto"].at(t + 0.25 * j, 0.12, armR=125 if j % 2 else 95, elbR=40 if j % 2 else 80, lean=4 if j % 2 else -4)
    f.effect(t + 0.2, "sparkle", m - t, x=650, y=G - 500, s=0.8)
    sh(t, m, "kitchen", two(540, z=1.05), two(540, z=1.12), cast=["mae_beto"])
    lab(1, w(4, "mãe"), "MÃE", 540, n="mae_beto")
    ROT[1].at(w(4, "limpava"), 0, x=-3000)
    ui(tag(w(4, "limpava"), m, "LIMPAVA A CASA DOS OUTROS"))
    put("mae_beto", m, 540, expr="teary", **COINS)
    sh(m, B1[4], "kitchen_night", cl(540, "mae_beto", 1.45), cl(540, "mae_beto", 1.6), cast=["mae_beto"])
    ui(tag(w(4, "dinheiro"), B1[4], "O DINHEIRO NÃO DAVA"))
    sfx((t + 0.2, "whoosh", 0.3), (m, "coin", 0.4), (w(4, "dava"), "sad", 0.5))

    # ===================================================================== 5. Alfredo, the show-off, said my house looked like a shoebox (L5)
    t = B0[5]
    m = w(5, 8) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", armR=165, elbR=110)
    sh(t, m, "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.42), cast=["alfredo"])
    lab(2, w(5, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[2].at(w(5, "garoto"), 0, x=-3000)
    ui(tag(w(5, "metido"), m, "O MAIS METIDO DA ESCOLA"))
    put("alfredo", m, 680, expr="joy", flip=-1, **POINT)
    put("beto", m, 330, expr="cry")
    bub("bcaixa", m + 0.05, B1[5], 680, 520, side=-1, s=1.0)
    sh(m, B1[5], "escola", two(520, z=1.2), two(520, z=1.28), cast=["alfredo", "beto"])
    sfx((m + 0.05, "laugh_crowd", 0.6))

    # ===================================================================== 6. on the 31st the whole street went to Alfredo's party: barbecue, cake and a mountain of fireworks (L6)
    t = B0[6]
    m = w(6, 13) - 0.1
    scene(t)
    for n, x0, x1 in (("e1", 150, 1250), ("e3", -50, 1100), ("e5", -250, 950)):
        put(n, t, x0, expr="joy", s=0.9)
        A[n].walk(t + 0.05, m, x1)
    put("beto", t, 900, expr="sad", flip=-1, z=300)
    sh(t, m, "bairro_noite", two(540, z=1.0), two(540, z=1.06), cast=["e1", "e3", "e5", "beto"])
    ui(pow_(w(6, "trinta"), m, "31 DE DEZEMBRO"))
    P["churr"].at(m, 0, x=140, y=G, s=1.0, ph=0.0)
    P["churr"].at(m, B1[6] - m, "lin", ph=B1[6] - m)
    P["bolo"].at(m, 0, x=850, y=G - 330, s=0.8, lit=1.0, ph=0.0)
    P["table"].at(m, 0, x=850, y=G, s=1.0)
    put("alfredo", m, 450, expr="joy", z=300, **SHOUT)
    fire(m, B1[6], n=6.0, y=G - 1150)
    sh(m, B1[6], "party", two(540, z=0.95), two(540, z=1.0), cast=["alfredo"])
    ui(tag(w(6, "churrasco"), B1[6], "CHURRASCO, BOLO E FOGOS"))
    sfx((t + 0.1, "laugh_crowd", 0.3), (m, "applause", 0.5), (w(6, "fogos"), "boom", 0.4))

    # ===================================================================== 7. I stayed at the gate, watching; Alfredo saw me: "the party is for guests only" (L7)
    t = B0[7]
    m = w(7, 5) - 0.1
    scene(t)
    P["portao"].at(t, 0, x=540, y=G, s=1.1)
    put("beto", t, 540, expr="sad")
    fire(t, m, n=3.0, y=G - 1250)
    sh(t, m, "bairro_noite", two(540, y=G - 100, z=1.1), two(540, y=G - 100, z=1.18), cast=["beto"])
    ui(tag(w(7, "portão"), m, "NO PORTÃO, OLHANDO"))
    put("alfredo", m, 540, expr="smug", armL=40, elbL=-110, armR=40, elbR=-110)
    bub("bconv", w(7, 11) - 0.1, B1[7], 540, 520, side=1, s=1.0)
    sh(m, B1[7], "party", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    sfx((m, "ui_error", 0.4), (w(7, 11), "laugh_crowd", 0.4))

    # ===================================================================== 8. setting off fireworks was always my dream; I never had money for even a sparkler (L8)
    t = B0[8]
    m = w(8, 7) - 0.1
    scene(t)
    put("beto", t, 540, expr="love", lean=-8)
    fire(t, m, n=6.0, y=G - 1150)
    sh(t, m, "bairro_noite", two(540, y=G - 400, z=1.05), two(540, y=G - 400, z=1.12), cast=["beto"])
    ui(tag(w(8, "sonho"), m, "O MEU SONHO"))
    put("beto", m, 540, expr="teary", armL=60, elbL=80, armR=60, elbR=80)
    f.effect(w(8, "estrelinha"), "puf", 0.5, x=640, y=G - 300, s=0.5)
    sh(m, B1[8], "bairro_noite", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    ui(tag(w(8, "estrelinha"), B1[8], "NEM PRA UMA ESTRELINHA"))
    sfx((t + 0.1, "boom", 0.3), (m, "sad", 0.5))

    # ===================================================================== 9. at home, mom had saved the last bread for me, and she ate nothing (L9)
    t = B0[9]
    m = w(9, 12) - 0.1
    scene(t)
    put("mae_beto", t, 680, expr="smile", flip=-1, hold=PB.pao, **HOLD)
    put("beto", t, 380, expr="sad")
    A["mae_beto"].at(w(9, "guardado"), 0.3, armR=90, elbR=10)
    sh(t, m, "kitchen_night", two(530, z=1.2), two(530, z=1.28), cast=["mae_beto", "beto"])
    ui(tag(w(9, "último"), m, "O ÚLTIMO PÃO"))
    put("mae_beto", m, 540, expr="teary", armL=40, elbL=-100)
    sh(m, B1[9], "kitchen_night", cl(540, "mae_beto", 1.45), cl(540, "mae_beto", 1.6), cast=["mae_beto"])
    ui(tag(w(9, "nada"), B1[9], "ELA NÃO COMEU NADA"))
    sfx((m, "sad", 0.6))

    # ===================================================================== 10. at midnight I looked at the fireworks in the sky and wished from the heart (L10)
    t = B0[10]
    m = w(10, 8) - 0.1
    scene(t)
    house(t, m, x=540, s=0.9)
    put("beto", t, 820, expr="smile", lean=-8, z=400)
    fire(t, m, n=7.0, y=G - 1200)
    sh(t, m, "bairro_noite", two(560, y=G - 450, z=0.85), two(560, y=G - 450, z=0.9), cast=["beto"])
    ui(pow_(w(10, 1), m, "MEIA-NOITE"))
    put("beto", m, 540, expr="moved", **PRAY)
    glowgold(m, B1[10], 540, G - 500, s=0.8)
    fire(m, B1[10], n=3.0, y=G - 1150)
    sh(m, B1[10], "bairro_noite", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    ui(tag(w(10, "coração"), B1[10], "PEDI COM O CORAÇÃO"))
    sfx((t + 0.1, "boom", 0.6), (t + 0.6, "boom", 0.4), (m, "sparkle", 0.5))

    # ===================================================================== 11. "next year I want to help my mom" (L11)
    t = B0[11]
    scene(t)
    put("beto", t, 540, expr="moved", **PRAY)
    glowgold(t, B1[11], 540, G - 500, s=0.9)
    bub("bpedido", t + 0.05, B1[11], 540, 480, side=1, s=1.0)
    fire(t, B1[11], n=3.0, y=G - 1150)
    sh(t, B1[11], "bairro_noite", cl(540, "beto", 1.6), cl(540, "beto", 1.8), cast=["beto"])
    sfx((t + 0.05, "sparkle", 0.6))

    # ===================================================================== 12. mom hugged me and whispered: "a better year, son" (L12)
    t = B0[12]
    m = w(12, 6) - 0.1
    scene(t)
    put("mae_beto", t, 640, expr="moved", flip=-1, z=50, **HUG)
    put("beto", t, 440, expr="moved", **HUG)
    A["mae_beto"].at(w(12, "abraçou"), 0.3, x=600)
    f.effect(w(12, "abraçou"), "hearts", B1[12] - w(12, "abraçou"), x=540, y=G - 800, s=1.0)
    fire(t, B1[12], n=4.0, y=G - 1200)
    sh(t, m, "bairro_noite", two(540, z=1.2), two(540, z=1.28), cast=["mae_beto", "beto"])
    bub("bfilho", m + 0.1, B1[12], 600, 480, side=-1, s=1.0)
    sh(m, B1[12], "bairro_noite", two(540, z=1.4), two(540, z=1.5), cast=["mae_beto", "beto"])
    sfx((w(12, "abraçou"), "ding", 0.4), (m + 0.1, "sparkle", 0.5))

    # ===================================================================== 13. and the better year came: we started selling brigadeiros, at school, in the neighbourhood, in the whole town (L13)
    t = B0[13]
    m = w(13, 11) - 0.1
    scene(t)
    P["table"].at(t, 0, x=540, y=G, s=1.0)
    P["brig"].at(t, 0, x=540, y=G - 330, s=1.2, n=12.0)
    put("mae_beto", t, 250, expr="joy", z=300)
    put("beto", t, 830, expr="joy", flip=-1, z=300)
    sh(t, m, "kitchen", two(540, z=0.98), two(540, z=1.04), cast=["mae_beto", "beto"])
    ui(pow_(w(13, "veio"), w(13, "brigadeiro"), "1 ANO DEPOIS..."))
    ui(tag(w(13, "brigadeiro"), m, "VENDER BRIGADEIRO"))
    P["table"].at(m, 0, x=-3000)
    P["brig"].at(m, 0, x=-3000)
    put("beto", m, 360, expr="joy", **BRIG)
    crowd(m, names=(("e1", 650), ("e5", 880)), expr="joy", **UP)
    for k, wd in enumerate(("escola", "bairro", "cidade")):
        f.effect(w(13, wd), "stars", 0.5, x=360 + 200 * k, y=G - 600, s=0.7)
    sh(m, B1[13], "escola", two(560, z=1.0), two(560, z=1.06), cast=["beto", "e1", "e5"])
    ui(tag(w(13, "escola"), B1[13], "NA CIDADE INTEIRA"))
    sfx((w(13, "veio"), "rise", 0.5), (w(13, "escola"), "coin", 0.5), (w(13, "bairro"), "coin", 0.5), (w(13, "cidade"), "coin", 0.6))

    # ===================================================================== 14. even Alfredo bought them, but asked me not to tell anyone (L14)
    t = B0[14]
    m = w(14, 4) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="love", **BRIG)
    for j in range(int((m - t) / 0.22)):
        A["alfredo"].at(t + 0.22 * j, 0.1, nod=10 if j % 2 else -4)
    sh(t, m, "escola", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    ui(tag(w(14, "comprava"), m, "ATÉ O ALFREDO COMPRAVA"))
    put("alfredo", m, 540, expr="worried", armR=150, elbR=150)
    bub("bshh", m + 0.05, B1[14], 540, 520, side=1, s=1.0)
    sh(m, B1[14], "escola", cl(540, "alfredo", 1.55), cl(540, "alfredo", 1.7), cast=["alfredo"])
    sfx((t + 0.1, "pop", 0.4), (m + 0.05, "laugh_crowd", 0.5))

    # ===================================================================== 15. with the money we fixed the roof, painted the house and filled the fridge (L15)
    t = B0[15]
    m = w(15, 11) - 0.1
    scene(t)
    house(t, m, x=540, s=1.15)
    P["casa"].at(w(15, "telhado"), 0, fix=1.0)
    for k, wd in enumerate(("telhado", "pintou")):
        f.effect(w(15, wd), "burst", 0.6, x=540, y=G - 400, s=1.5)
        f.effect(w(15, wd) + 0.05, "sparkle", 0.8, x=540, y=G - 400, s=1.3)
    sh(t, m, "bairro", two(540, y=G - 150, z=0.95), two(540, y=G - 150, z=1.0), cast=[])
    ui(pow_(w(15, "telhado"), m, "CASA NOVA!"))
    P["gel"].at(m, 0, x=700, y=G, s=1.0, full=1.0)
    put("beto", m, 330, expr="joy", **UP)
    f.effect(m + 0.1, "sparkle", B1[15] - m, x=700, y=G - 400, s=1.0)
    sh(m, B1[15], "kitchen", two(540, z=1.0), two(540, z=1.06), cast=["beto"])
    ui(tag(w(15, "geladeira"), B1[15], "GELADEIRA CHEIA"))
    sfx((w(15, "telhado"), "sparkle", 0.6), (w(15, "pintou"), "pop", 0.5), (m, "ding", 0.6))

    # ===================================================================== 16. this year, I did the New Year's party shopping; mom just rested (L16)
    t = B0[16]
    m = w(16, 14) - 0.1
    scene(t)
    put("beto", t, 300, expr="proud")
    P["carr"].at(t, 0, x=700, y=G, s=1.0, full=1.0)
    A["beto"].at(t + 0.1, m - t - 0.1, "lin", x=420)
    P["carr"].at(t + 0.1, m - t - 0.1, "lin", x=820)
    sh(t, m, "supermercado", two(560, z=1.0), two(560, z=1.06), cast=["beto"])
    ui(tag(w(16, "compra"), m, "QUEM FEZ A COMPRA FUI EU"))
    P["carr"].at(m, 0, x=-3000)
    P["bed"].at(m, 0, x=540, y=G, s=1.0)
    put("mae_beto", m, 760, y=G - 100, z=300, expr="joy", **LY)
    zzz(m, B1[16], 480, G - 420)
    sh(m, B1[16], "quarto", two(540, z=1.1), two(540, z=1.15), cast=["mae_beto"])
    ui(tag(w(16, "descansou"), B1[16], "A MINHA MÃE SÓ DESCANSOU"))
    sfx((t + 0.1, "coin", 0.4), (m, "ding", 0.4))

    # ===================================================================== 17. at midnight I set off the biggest fireworks on the street, holding my mom's hand (L17)
    t = B0[17]
    m = w(17, 9) - 0.1
    scene(t)
    house(t, B1[17], x=540, fix=1.0, s=0.9)
    put("beto", t, 380, expr="joy", z=400, **UP)
    put("mae_beto", t, 700, expr="joy", flip=-1, z=400, **UP)
    fire(t, B1[17], n=9.0, y=G - 1200, s=1.1)
    for k in range(4):
        f.effect(w(17, "soltei") + 0.4 * k, "burst", 0.6, x=300 + 160 * k, y=G - 1250 + 80 * (k % 2), s=1.3)
    sh(t, m, "bairro_noite", two(540, y=G - 500, z=0.85), two(540, y=G - 500, z=0.9), cast=["beto", "mae_beto"])
    ui(pow_(w(17, "maiores"), m, "OS MAIORES FOGOS DA RUA!"))
    put("beto", m, 450, expr="moved", z=400, armR=30, elbR=10)
    put("mae_beto", m, 630, expr="moved", flip=-1, z=400, armR=30, elbR=10)
    sh(m, B1[17], "bairro_noite", two(540, z=1.3), two(540, z=1.38), cast=["beto", "mae_beto"])
    ui(tag(w(17, "mãos"), B1[17], "DE MÃOS DADAS"))
    sfx((w(17, "soltei"), "boom", 0.7), (w(17, "soltei") + 0.4, "boom", 0.6), (w(17, "soltei") + 0.8, "boom", 0.6), (m, "applause", 0.4))

    # ===================================================================== 18. Alfredo showed up at the gate wanting in; I said: "here, everyone's invited" (L18)
    t = B0[18]
    m = w(18, 8) - 0.1
    scene(t)
    P["portao"].at(t, 0, x=540, y=G, s=1.1)
    put("alfredo", t, 540, expr="worried")
    fire(t, m, n=4.0, y=G - 1250)
    sh(t, m, "bairro_noite", two(540, y=G - 100, z=1.1), two(540, y=G - 100, z=1.18), cast=["alfredo"])
    ui(tag(w(18, "entrar"), m, "QUERENDO ENTRAR"))
    put("beto", m, 380, expr="happy", z=400, **dict(armL=120, elbL=20, armR=120, elbR=20))
    put("alfredo", m, 720, expr="moved", flip=-1)
    bub("btodos", m + 0.05, B1[18], 380, 500, side=1, s=1.0)
    f.effect(m + 0.4, "hearts", B1[18] - m - 0.4, x=540, y=G - 800, s=1.0)
    fire(m, B1[18], n=4.0, y=G - 1250)
    sh(m, B1[18], "bairro_noite", two(540, z=1.2), two(540, z=1.28), cast=["beto", "alfredo"])
    sfx((t + 0.1, "door_close", 0.3), (m + 0.05, "ui_confirm", 0.6), (m + 0.5, "applause", 0.4))

    # ===================================================================== 19. if you want next year to be the best of your life, share, like and comment "a better year!" (L19)
    t = B0[19]
    scene(t)
    house(t, END, x=540, fix=1.0, s=0.8)
    put("beto", t, 330, expr="joy", z=400, **UP)
    put("mae_beto", t, 560, expr="joy", z=400, s=0.95)
    put("alfredo", t, 790, expr="joy", flip=-1, z=400, **UP)
    fire(t, END, n=8.0, y=G - 1250)
    bub("bano2", w(19, 17) - 0.1, END, 540, 380, side=1, s=1.0)
    sh(t, END, "bairro_noite", two(560, y=G - 300, z=0.9), push(two(560, y=G - 300, z=0.9), 1.06), cast=["beto", "mae_beto", "alfredo"])
    ui(tag(t + 0.1, BLACK, "CURTE E COMPARTILHA"))
    sfx((t + 0.1, "boom", 0.5), (w(19, 17), "applause", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA:", msg="ANO MELHOR!")))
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
