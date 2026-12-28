"""'Risada', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice risada && python -m toon2d.beto_voice risada      word timings
python -m toon2d.risada --check                                            check_*.jpg
python -m toon2d.risada                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "risada")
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

    bal("bninguem", "NINGUÉM RI!")
    bal("bpiada", "SABE POR QUE O LIVRO DE|MATEMÁTICA VIVE TRISTE?")
    bal("bpiada2", "PORQUE ELE TEM|MUITOS PROBLEMAS.")
    RULES = []
    LAUGH = dict(expr="joy", armL=60, elbL=-120, armR=60, elbR=-120)
    HOLDIN = dict(expr="effort", armL=150, elbL=150, armR=150, elbR=150)
    FLOATP = dict(legL=25, legR=-15, armL=120, elbL=30, armR=120, elbR=30)

    def scene(t):
        clear(t)

    def floaty(n, t0, t1, x, y0, y1, expr="joy", s=1.0, bob=True):
        """n rises from y0 to y1, laughing, with a little bob."""
        put(n, t0, x, y=y0, s=s, expr=expr, **FLOATP)
        A[n].at(t0, max(0.05, (t1 - t0) * 0.7), "out", y=y1)
        if bob:
            for j in range(1, int((t1 - t0) / 0.35)):
                A[n].at(t0 + 0.35 * j, 0.2, tilt=8 if j % 2 else -8, lean=6 if j % 2 else -6)

    def giggle(n, t0, t1, dt=0.18):
        for j in range(int((t1 - t0) / dt)):
            A[n].at(t0 + dt * j, dt * 0.6, nod=12 if j % 2 else -6, shake=0.4)

    # ===================================================================== 0. hook: whoever laughs at the wrong time floats away like a balloon (L0)
    t = B0[0]
    m = w(0, 7) - 0.1
    scene(t)
    put("e3", t, 540, **LAUGH)
    giggle("e3", t, m)
    sh(t, m, "classroom", cl(540, "e3", 1.3), cl(540, "e3", 1.42), cast=["e3"])
    RULES.append(rule(0.05, B1[0], "RIU NA HORA ERRADA = FLUTUA"))
    ui(pow_(t + 0.1, m, "HAHAHA!"))
    floaty("e3", m, B1[0], 540, G, G - 900)
    f.effect(m + 0.1, "speed", B1[0] - m, x=540, y=G - 500, s=1.0)
    sh(m, B1[0], "classroom", two(540, y=G - 300, z=0.95), two(540, y=G - 500, z=1.0), cast=["e3"])
    ui(tag(w(0, "flutuando"), B1[0], "IGUAL UM BALÃO"))
    sfx((t + 0.1, "laugh_crowd", 0.5), (m, "rise", 0.7))

    # ===================================================================== 1. you only come down when you stop laughing; but floating is even funnier (L1)
    t = B0[1]
    m = w(1, 7) - 0.1
    scene(t)
    put("e3", t, 540, y=G - 700, expr="neutral", **FLOATP)
    A["e3"].at(t + 0.6, 0.8, "lin", y=G)
    A["e3"].at(t + 1.4, 0.1, **REST)
    f.effect(t + 1.4, "dust", 0.6, x=540, y=G, s=1.0)
    sh(t, m, "classroom", two(540, y=G - 250, z=0.95), two(540, y=G - 250, z=1.0), cast=["e3"])
    ui(tag(w(1, "desce"), m, "SÓ DESCE QUANDO PARA DE RIR"))
    floaty("e3", m, B1[1], 540, G - 500, G - 800)
    giggle("e3", m, B1[1])
    sh(m, B1[1], "sky", cl(540, "e3", 1.3, y=G - 800), cl(540, "e3", 1.42, y=G - 800), cast=["e3"])
    ui(pow_(w(1, "engraçado"), B1[1], "MAIS ENGRAÇADO AINDA!"))
    sfx((t + 0.6, "fiiiu_down", 0.5), (t + 1.4, "thud", 0.5), (w(1, "engraçado"), "laugh_crowd", 0.6))

    # ===================================================================== 2. my uncle laughed in a serious work meeting and stuck to the ceiling for 3 days (L2)
    t = B0[2]
    m = w(2, 10) - 0.1
    scene(t)
    for n, x in (("empresario", 300), ("e8", 780)):
        put(n, t, x, expr="angry", flip=-1 if x > 540 else 1)
    put("homem", t, 540, **LAUGH)
    A["homem"].at(w(2, "riu"), 0.5, "out", y=G - 520, **FLOATP)
    sh(t, m, "restaurant", two(540, z=1.0), two(540, z=1.06), cast=["empresario", "e8", "homem"])
    lab(0, w(2, "tio"), "O MEU TIO", 540, n="homem")
    ROT[0].at(w(2, "riu"), 0, x=-3000)
    ui(tag(w(2, "reunião"), m, "REUNIÃO SÉRIA"))
    put("homem", m, 540, y=G - 1050, expr="joy", lean=-10, legL=10, legR=10, armL=170, elbL=0, armR=170, elbR=0)
    sh(m, B1[2], "sala_casa", cl(540, "homem", 1.15, y=G - 1050), cl(540, "homem", 1.25, y=G - 1050), cast=["homem"])
    ui(pow_(w(2, "três"), B1[2], "3 DIAS NO TETO!"))
    sfx((w(2, "riu"), "rise", 0.6), (w(2, "grudado"), "thud", 0.5))

    # ===================================================================== 3. we threw bread up to him every morning, like feeding a little bird (L3)
    t = B0[3]
    m = w(3, 9) - 0.1
    scene(t)
    put("mae_beto", t, 540, expr="happy", armR=160, elbR=10)
    for k, tt in enumerate((w(3, "jogava"), w(3, "pão"), w(3, "lá"))):
        P["paog"].at(tt, 0, x=600, y=G - 700, s=0.9, rot=0.0)
        P["paog"].at(tt, 0.45, "out", y=G - 1700, rot=200)
    sh(t, m, "sala_casa", two(540, y=G - 200, z=1.0), two(540, y=G - 300, z=1.06), cast=["mae_beto"])
    ui(tag(w(3, "pão"), m, "PÃO LÁ DE BAIXO"))
    P["paog"].at(m, 0, x=560, y=G - 600, s=0.9, rot=0.0)
    P["paog"].at(m, 0.5, "out", x=600, y=G - 1050, rot=120)
    P["paog"].at(m + 0.6, 0, x=-3000)
    put("homem", m, 540, y=G - 1050, expr="happy", lean=-10, armL=170, elbL=0, armR=120, elbR=60)
    A["homem"].at(m + 0.6, 0.2, hold=PB.pao, armR=40, elbR=95, expr="joy")
    sh(m, B1[3], "sala_casa", cl(540, "homem", 1.2, y=G - 1050), cl(540, "homem", 1.3, y=G - 1050), cast=["homem"])
    ui(tag(w(3, "passarinho"), B1[3], "IGUAL PASSARINHO"))
    sfx((w(3, "jogava"), "whoosh", 0.4), (w(3, "lá"), "whoosh", 0.4), (m + 0.6, "ui_pop", 0.5), (w(3, "passarinho"), "bird", 0.5))

    # ===================================================================== 4. I'm Beto, I never laugh at the wrong time; not even when someone slips (L4)
    t = B0[4]
    m = w(4, 11) - 0.1
    scene(t)
    put("beto", t, 540, expr="neutral", armL=40, elbL=-110, armR=40, elbR=-110)
    sh(t, m, "escola", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    lab(0, w(4, "beto"), "BETO", 540)
    ROT[0].at(w(4, "nunca"), 0, x=-3000)
    ui(tag(w(4, "nunca"), m, "NUNCA RI NA HORA ERRADA"))
    put("beto", m, 320, expr="neutral")
    put("e2", m, 1000, expr="happy", flip=-1)
    A["e2"].walk(m, w(4, "escorrega"), 760, "walk")
    slip = w(4, "escorrega")
    A["e2"].at(slip, 0.3, "out", **dict(REST, expr="shock", lean=-80, legL=80, legR=60, armL=160, armR=160, y=G + 40, flip=-1))
    f.effect(slip + 0.25, "stars", 0.9, x=650, y=G - 120, s=0.8)
    sh(m, B1[4], "escola", two(540, z=1.0), two(540, z=1.06), cast=["beto", "e2"])
    ui(tag(w(4, "minha"), B1[4], "NEM ASSIM"))
    sfx((slip, "ui_scratch", 0.5), (slip + 0.3, "bodyfall", 0.6), (slip + 0.6, "crickets", 0.4))

    # ===================================================================== 5. Alfredo, the show-off, laughs at everything; he lives hanging from the classroom ceiling (L5)
    t = B0[5]
    m = w(5, 9) - 0.1
    scene(t)
    put("alfredo", t, 540, **LAUGH)
    giggle("alfredo", t, m)
    sh(t, m, "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.42), cast=["alfredo"])
    lab(1, w(5, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[1].at(w(5, "metido"), 0, x=-3000)
    ui(tag(w(5, "metido"), m, "O MAIS METIDO DA ESCOLA"))
    put("alfredo", m, 540, y=G - 1050, lean=-10, armL=170, elbL=0, armR=170, elbR=0, **{k: v for k, v in LAUGH.items() if k == "expr"})
    giggle("alfredo", m, B1[5])
    sh(m, B1[5], "classroom", cl(540, "alfredo", 1.15, y=G - 1050), cl(540, "alfredo", 1.25, y=G - 1050), cast=["alfredo"])
    ui(tag(w(5, "pendurado"), B1[5], "PENDURADO NO TETO DA SALA"))
    sfx((t + 0.2, "laugh_crowd", 0.4), (w(5, "pendurado"), "boing", 0.4))

    # ===================================================================== 6. then came school photo day: everyone had to stay very serious (L6)
    t = B0[6]
    m = w(6, 9) - 0.1
    scene(t)
    put("pai", t, 540, expr="smile", flip=-1)
    P["fcam"].at(t, 0, x=760, y=G, s=1.0, flash=0.0)
    sh(t, m, "escola", two(620, z=1.05), two(620, z=1.12), cast=["pai"])
    ui(pow_(w(6, "foto"), m, "DIA DA FOTO!"))
    P["fcam"].at(m, 0, x=-3000)
    for n, x in (("e1", 140), ("e5", 340), ("beto", 540), ("alfredo", 740), ("e6", 940)):
        put(n, m, x, expr="neutral", s=0.9)
    sh(m, B1[6], "escola", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e5", "beto", "alfredo", "e6"])
    ui(tag(w(6, "sério"), B1[6], "TODO MUNDO SÉRIO"))
    sfx((w(6, "foto"), "camera", 0.5), (w(6, "sério"), "tick", 0.4))

    # ===================================================================== 7. the photographer said "nobody laughs!" and the whole school held its breath (L7)
    t = B0[7]
    m = w(7, 5) - 0.1
    scene(t)
    put("pai", t, 400, expr="angry", **POINT)
    P["fcam"].at(t, 0, x=760, y=G, s=1.0, flash=0.0)
    bub("bninguem", t + 0.6, m, 420, 520, side=1, s=1.0)
    sh(t, m, "escola", two(560, z=1.08), two(560, z=1.15), cast=["pai"])
    lab(2, t + 0.1, "O FOTÓGRAFO", 400, n="pai")
    ROT[2].at(m, 0, x=-3000)
    P["fcam"].at(m, 0, x=-3000)
    for n, x in (("e1", 140), ("e5", 340), ("beto", 540), ("alfredo", 740), ("e6", 940)):
        put(n, m, x, expr="effort", s=0.9, squash=1.06)
        A[n].at(w(7, "prendeu"), 0.3, squash=1.12, expr="effort")
    sh(m, B1[7], "escola", two(540, z=1.0), two(540, z=1.08), cast=["e1", "e5", "beto", "alfredo", "e6"])
    ui(tag(w(7, "respiração"), B1[7], "PRENDERAM A RESPIRAÇÃO"))
    sfx((t + 0.6, "ui_error", 0.4), (w(7, "prendeu"), "crickets", 0.6))

    # ===================================================================== 8. but Alfredo let out a fart: a loud one, five seconds long (L8)
    t = B0[8]
    m = w(8, 6) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="effort", squash=1.1)
    pum = w(8, "pum")
    A["alfredo"].at(pum, 0.2, expr="shock", squash=0.92, jump=40)
    A["alfredo"].at(pum + 0.25, 0.2, jump=0)
    f.effect(pum, "puf", 1.0, x=600, y=G - 150, s=1.3)
    f.shake(pum, 0.5, 14)
    sh(t, m, "escola", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.5), cast=["alfredo"])
    ui(pow_(pum, m, "PRRRRT!"))
    put("alfredo", m, 540, expr="shock", s=0.9, shake=1.0)
    for n, x in (("e1", 140), ("e5", 340), ("e6", 940)):
        put(n, m, x, expr="shock", s=0.9, flip=-1 if x > 540 else 1)
    f.effect(m + 0.1, "puf", 0.8, x=600, y=G - 100, s=0.7)
    sh(m, B1[8], "escola", two(540, z=1.0), two(540, z=1.06), cast=["alfredo", "e1", "e5", "e6"])
    ui(tag(w(8, "cinco"), B1[8], "DUROU 5 SEGUNDOS"))
    sfx((pum, "deflate", 0.8), (w(8, "alto"), "deflate", 0.6), (w(8, "cinco"), "deflate", 0.6))

    # ===================================================================== 9. the whole class burst out laughing and everyone floated away (L9)
    t = B0[9]
    m = w(9, 6) - 0.1
    scene(t)
    for n, x in (("e1", 160), ("e5", 400), ("e6", 680), ("e2", 920)):
        put(n, t, x, s=0.9, flip=-1 if x > 540 else 1, **LAUGH)
        giggle(n, t, m)
    sh(t, m, "escola", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e5", "e6", "e2"])
    ui(pow_(w(9, "explodiu"), m, "HAHAHAHA!"))
    for k, (n, x) in enumerate((("e1", 160), ("e5", 400), ("e6", 680), ("e2", 920), ("alfredo", 300))):
        floaty(n, m + 0.1 * k, B1[9], x, G - 100, G - 700 - 150 * (k % 3), s=0.85)
    sh(m, B1[9], "sky", two(540, y=G - 500, z=0.9), two(540, y=G - 600, z=0.95), cast=["e1", "e5", "e6", "e2", "alfredo"])
    ui(tag(w(9, "flutuando"), B1[9], "TODO MUNDO FLUTUANDO"))
    sfx((w(9, "explodiu"), "laugh_crowd", 0.8), (m, "rise", 0.7))

    # ===================================================================== 10. the teacher, the photographer and even the headmistress ended up in the sky (L10)
    t = B0[10]
    m = w(10, 5) - 0.1
    scene(t)
    floaty("professora", t, m, 330, G - 300, G - 650)
    floaty("pai", t + 0.2, m, 750, G - 200, G - 550)
    giggle("professora", t, m)
    sh(t, m, "sky", two(540, y=G - 400, z=1.0), two(540, y=G - 450, z=1.06), cast=["professora", "pai"])
    ui(tag(w(10, "fotógrafo"), m, "A PROFESSORA E O FOTÓGRAFO"))
    floaty("diretora", m, B1[10], 540, G - 300, G - 700)
    giggle("diretora", m, B1[10])
    sh(m, B1[10], "sky", cl(540, "diretora", 1.25, y=G - 700), cl(540, "diretora", 1.35, y=G - 750), cast=["diretora"])
    lab(2, w(10, "diretora"), "ATÉ A DIRETORA", 540, n="diretora", y=G - 700)
    ROT[2].at(B1[10], 0, x=-3000)
    ui(tag(w(10, "céu"), B1[10], "NO CÉU!"))
    sfx((t + 0.1, "laugh_crowd", 0.5), (w(10, "diretora"), "rise", 0.5))

    # ===================================================================== 11. only I stayed on the ground, holding in my laugh with all my strength (L11)
    t = B0[11]
    m = w(11, 5) - 0.1
    scene(t)
    put("beto", t, 540, **HOLDIN)
    A["beto"].at(t, 0, shake=0.8, squash=1.05)
    sh(t, m, "escola", two(540, y=G - 300, z=0.95), two(540, y=G - 300, z=1.0), cast=["beto"])
    ui(tag(w(11, "chão"), m, "SÓ EU NO CHÃO"))
    put("beto", m, 540, **HOLDIN)
    A["beto"].at(m, 0, shake=1.2, squash=1.08)
    f.effect(m + 0.1, "rain", B1[11] - m, x=540, y=G - 600, s=1.0)
    sh(m, B1[11], "escola", cl(540, "beto", 1.7), cl(540, "beto", 1.9), cast=["beto"])
    ui(tag(w(11, "força"), B1[11], "SEGURANDO A RISADA"))
    sfx((m, "tick", 0.5), (w(11, "força"), "tick", 0.5))

    # ===================================================================== 12. up there Bruna, Alfredo's sister, was drifting away with the wind (L12)
    t = B0[12]
    m = w(12, 9) - 0.1
    scene(t)
    floaty("bruna", t, m, 540, G - 500, G - 650)
    giggle("bruna", t, m)
    sh(t, m, "sky", cl(540, "bruna", 1.3, y=G - 650), cl(540, "bruna", 1.4, y=G - 650), cast=["bruna"])
    lab(3, w(12, "bruna"), "BRUNA", 540, n="bruna", y=G - 650)
    ROT[3].at(w(12, "irmã"), 0, x=-3000)
    ui(tag(w(12, "irmã"), m, "A IRMÃ DO ALFREDO"))
    floaty("bruna", m, B1[12], 380, G - 600, G - 750)
    A["bruna"].at(m, B1[12] - m, "lin", x=900)
    f.effect(m + 0.1, "speed", B1[12] - m, x=540, y=G - 700, s=1.0)
    sh(m, B1[12], "sky", two(540, y=G - 650, z=0.95), two(560, y=G - 700, z=1.0), cast=["bruna"])
    ui(tag(w(12, "vento"), B1[12], "INDO EMBORA COM O VENTO"))
    sfx((w(12, "vento"), "whoosh", 0.6))

    # ===================================================================== 13. she laughed so hard she cried; if she didn't stop she'd vanish in the clouds (L13)
    t = B0[13]
    m = w(13, 5) - 0.1
    scene(t)
    floaty("bruna", t, m, 540, G - 700, G - 750, expr="joy")
    A["bruna"].at(t + 0.4, 0.2, expr="cry")
    giggle("bruna", t, m)
    sh(t, m, "sky", cl(540, "bruna", 1.55, y=G - 750), cl(540, "bruna", 1.7, y=G - 750), cast=["bruna"])
    ui(tag(w(13, "chorava"), m, "RIA ATÉ CHORAR"))
    floaty("bruna", m, B1[13], 620, G - 900, G - 1300, s=0.75, expr="cry")
    sh(m, B1[13], "sky", two(540, y=G - 900, z=0.85), two(560, y=G - 1050, z=0.9), cast=["bruna"])
    ui(tag(w(13, "sumir"), B1[13], "IA SUMIR NAS NUVENS"))
    sfx((t + 0.4, "laugh_crowd", 0.4), (w(13, "sumir"), "ui_error", 0.5))

    # ===================================================================== 14. I did the hardest thing of my life: told the least funny joke in the world (L14)
    t = B0[14]
    m = w(14, 10) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried", lookx=0.0, looky=-1.0)
    sh(t, m, "escola", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(w(14, "difícil"), m, "A COISA MAIS DIFÍCIL"))
    put("beto", m, 540, expr="smug", armR=165, elbR=20, looky=-0.6)
    sh(m, B1[14], "escola", cl(540, "beto", 1.3), cl(540, "beto", 1.42), cast=["beto"])
    ui(pow_(w(14, "piada"), B1[14], "A PIADA MAIS SEM GRAÇA!"))
    sfx((w(14, "difícil"), "rise", 0.4), (w(14, "piada"), "ding", 0.5))

    # ===================================================================== 15. "why is the maths book always sad? because it has lots of problems" (L15)
    t = B0[15]
    m = w(15, 9) - 0.1
    scene(t)
    put("beto", t, 540, expr="smug", armR=165, elbR=20, looky=-0.6)
    bub("bpiada", t + 0.05, m, 540, 520, side=1, s=0.95)
    sh(t, m, "escola", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    put("beto", m, 540, expr="proud", **POINT)
    bub("bpiada2", m + 0.05, B1[15], 540, 520, side=1, s=1.0)
    sh(m, B1[15], "escola", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    sfx((m, "tick", 0.4), (w(15, "problemas"), "crickets", 0.7))

    # ===================================================================== 16. so unfunny everyone stopped laughing, and fell, one by one, like ripe fruit (L16)
    t = B0[16]
    m = w(16, 12) - 0.1
    scene(t)
    for n, x in (("e1", 200), ("e5", 540), ("e6", 880)):
        put(n, t, x, y=G - 700, expr="joy", s=0.85, **FLOATP)
        A[n].at(w(16, "parou"), 0.2, expr="neutral")
    f.effect(w(16, "parou"), "quest", m - w(16, "parou"), x=540, y=G - 1100, s=1.0)
    sh(t, m, "sky", two(540, y=G - 650, z=0.95), two(540, y=G - 650, z=1.0), cast=["e1", "e5", "e6"])
    ui(tag(w(16, "parou"), m, "PARARAM DE RIR"))
    drops = [w(16, "caiu"), w(16, "um"), w(16, "por")]
    for k, (n, x) in enumerate((("professora", 220), ("pai", 540), ("alfredo", 860))):
        put(n, m, x, y=G - 900, expr="shock", s=0.85, **FLOATP)
        A[n].at(drops[k], 0.35, "lin", y=G)
        A[n].at(drops[k] + 0.35, 0.1, **dict(REST, expr="dizzy", squash=0.8))
        A[n].at(drops[k] + 0.5, 0.15, squash=1.0)
        f.effect(drops[k] + 0.35, "dust", 0.5, x=x, y=G, s=0.8)
    sh(m, B1[16], "escola", two(540, y=G - 350, z=0.9), two(540, y=G - 350, z=0.95), cast=["professora", "pai", "alfredo"])
    ui(pow_(w(16, "fruta"), B1[16], "IGUAL FRUTA MADURA!"))
    sfx(*[(d + 0.33, "thud", 0.6) for d in drops], (m, "fiiiu_down", 0.5))

    # ===================================================================== 17. I caught Bruna in my arms; the school photo came out with everyone messy except me (L17)
    t = B0[17]
    m = w(17, 6) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried", armL=90, elbL=-30, armR=90, elbR=-30, looky=-1.0)
    put("bruna", t, 540, y=G - 1300, z=600, expr="shock", **FLOATP)
    catch = w(17, "colo")
    A["bruna"].at(t + 0.1, catch - t - 0.1, "lin", y=G - 420)
    A["bruna"].at(catch, 0.15, lean=-75, expr="love", legL=60, legR=60)
    A["beto"].at(catch, 0.15, expr="love", looky=0.0, squash=0.92)
    A["beto"].at(catch + 0.2, 0.15, squash=1.0)
    f.effect(catch + 0.1, "hearts", m - catch, x=540, y=G - 700, s=1.0)
    sh(t, m, "escola", two(540, y=G - 250, z=1.05), two(540, y=G - 250, z=1.12), cast=["beto", "bruna"])
    ui(tag(catch, m, "PEGUEI A BRUNA NO COLO"))
    gone("bruna", m)
    for n, x in (("e1", 140), ("alfredo", 340), ("beto", 540), ("professora", 740), ("e6", 940)):
        put(n, m, x, expr="proud" if n == "beto" else "dizzy", s=0.9,
            **({} if n == "beto" else dict(tilt=10, lean=-6)))
    snap = w(17, "saiu")
    P["fcam"].at(m, 0, x=-3000)
    f.effect(snap, "sparkle", 0.8, x=540, y=G - 600, s=1.5)
    f.punch(snap, 0.1, 0.3)
    sh(m, B1[17], "escola", two(540, z=0.95), two(540, z=1.0), cast=["e1", "alfredo", "beto", "professora", "e6"])
    ui(tag(w(17, "descabelado"), B1[17], "TODO MUNDO DESCABELADO, MENOS EU"))
    sfx((catch, "thud", 0.4), (snap, "camera", 0.8), (w(17, "eu"), "ding", 0.5))

    # ===================================================================== 18. Alfredo? he's still laughing, up on the roof (L18)
    t = B0[18]
    m = w(18, 7) - 0.1
    scene(t)
    put("alfredo", t, 540, y=G - 600, s=1.0, **dict(FLOATP, expr="joy"))
    giggle("alfredo", t, m)
    sh(t, m, "sky", cl(540, "alfredo", 1.4, y=G - 600), cl(540, "alfredo", 1.55, y=G - 600), cast=["alfredo"])
    ui(tag(w(18, "rindo"), m, "RINDO ATÉ AGORA"))
    put("alfredo", m, 560, y=G - 900, s=0.7, **dict(FLOATP, expr="joy"))
    giggle("alfredo", m, B1[18])
    sh(m, B1[18], "bairro", two(540, y=G - 500, z=0.9), two(540, y=G - 550, z=0.95), cast=["alfredo"])
    ui(tag(w(18, "telhado"), B1[18], "EM CIMA DO TELHADO"))
    sfx((t + 0.1, "laugh_crowd", 0.5), (w(18, "telhado"), "boing", 0.4))

    # ===================================================================== 19. and you: would you stay on the ground or in the sky? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "escola", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "CHÃO OU CÉU?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="VOCÊ IA FICAR NO CHÃO OU NO CÉU?")))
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
