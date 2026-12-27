"""'Mesa Vazia', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice ceia && python -m toon2d.beto_voice ceia      word timings
python -m toon2d.ceia --check                                            check_*.jpg
python -m toon2d.ceia                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "ceia")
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
        bici=f.prop("bici", NA.bicicleta, x=-3000, y=G, s=1.0, z=210),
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

    bal("bcebola", "NÃO TÔ CHORANDO!|É CEBOLA!")
    bal("bvem", "TOC TOC!")
    RULES = []
    SHOUT = dict(armL=150, elbL=40, armR=150, elbR=40)
    UP = dict(armL=165, elbL=10, armR=165, elbR=10)
    ZOMB = dict(armL=95, elbL=0, armR=95, elbR=0)
    LY = {k: v for k, v in LIE.items() if k not in ("y", "expr")}
    BLUE, GOLD = float(0x4DABF7), float(0xFFD43B)

    def scene(t):
        clear(t)

    def janela(t, t1, x=540, y=G - 650, s=1.0, col=BLUE, a=1.0, cover=0.0, glow=True):
        P["jan"].at(t, 0, x=x, y=y, s=s, col=col, a=a, cover=cover, ph=0.0)
        P["jan"].at(t, t1 - t, "lin", ph=(t1 - t))
        if glow:
            P["bri"].at(t, 0, x=x, y=y, s=s * 1.3, col=col, a=a, ph=0.0)
            P["bri"].at(t, t1 - t, "lin", ph=(t1 - t))

    def snow(t, t1):
        P["neve"].at(t, 0, x=540, y=G + 400, s=1.0, ph=0.0, a=1.0)
        P["neve"].at(t, t1 - t, "lin", ph=(t1 - t))

    def bluelit(t, t1, x, y=G - 400, s=0.8):
        P["bri2"].at(t, 0, x=x, y=y, s=s, col=BLUE, a=0.8, ph=0.0)
        P["bri2"].at(t, t1 - t, "lin", ph=(t1 - t))

    # ===================================================================== 0. hook: here, on Christmas night, every house with no supper lights a blue light in the window, by itself (L0)
    t = B0[0]
    m = w(0, 10) - 0.1
    scene(t)
    janela(t, m, y=G - 600, s=1.1, a=0.0)
    P["jan"].at(t + 0.3, 0.25, "back", a=1.0)
    P["bri"].at(t + 0.3, 0.25, "back", a=1.0)
    f.effect(t + 0.3, "burst", 0.6, x=540, y=G - 600, s=1.4)
    f.shake(t + 0.3, 0.4, 18)
    snow(t, m)
    sh(t, m, "bairro_noite", two(540, y=G - 300, z=1.0), two(540, y=G - 300, z=1.1), cast=[])
    RULES.append(rule(0.05, B1[0], "CASA SEM CEIA = LUZ AZUL"))
    ui(pow_(t + 0.3, m, "LUZ AZUL!"))
    janela(m, B1[0], x=540, y=G - 700, s=1.4)
    snow(m, B1[0])
    sh(m, B1[0], "bairro_noite", two(540, y=G - 450, z=1.2), two(540, y=G - 450, z=1.3), cast=[])
    ui(tag(w(0, "ceia"), w(0, "sozinha"), "CASA SEM CEIA"))
    ui(tag(w(0, "sozinha"), B1[0], "ACENDE SOZINHA"))
    sfx((t + 0.3, "zap", 0.6), (t + 0.35, "boom", 0.4), (w(0, "azul"), "sparkle", 0.5))

    # ===================================================================== 1. and whoever sees the blue light can't sleep until they help that house (L1)
    t = B0[1]
    m = w(1, 6) - 0.1
    scene(t)
    janela(t, m, x=260, y=G - 700, s=0.8)
    put("e5", t, 900, expr="neutral", flip=-1)
    A["e5"].walk(t + 0.05, t + 0.9, 720)
    A["e5"].at(w(1, "vê"), 0.15, expr="shock", jump=30)
    A["e5"].at(w(1, "vê") + 0.2, 0.15, jump=0)
    bluelit(t, m, 720, s=0.6)
    sh(t, m, "bairro_noite", two(500, z=1.0), two(500, z=1.06), cast=["e5"])
    ui(tag(w(1, "vê"), m, "QUEM VÊ A LUZ..."))
    P["bed"].at(m, 0, x=540, y=G, s=1.0)
    put("e5", m, 760, y=G - 100, z=300, expr="shock", **LY)
    bluelit(m, B1[1], 540, s=0.7)
    sh(m, B1[1], "quarto_noite", two(540, z=1.1), two(540, z=1.15), cast=["e5"])
    ui(tag(w(1, "dormir"), B1[1], "NÃO CONSEGUE DORMIR"))
    sfx((w(1, "vê"), "ui_question", 0.5), (m, "tick", 0.5), (m + 0.6, "tick", 0.5))

    # ===================================================================== 2. last year the baker saw one and baked bread all night; he fell asleep on the dough (L2)
    t = B0[2]
    m = w(2, 14) - 0.1
    scene(t)
    put("chef", t, 380, expr="effort", armL=70, elbL=60, armR=70, elbR=60)
    P["table"].at(t, 0, x=600, y=G, s=1.0)
    P["paog"].at(t, 0, x=720, y=G - 330, s=0.6, rot=0.0)
    for j in range(int((m - t) / 0.25)):
        A["chef"].at(t + 0.25 * j, 0.12, nod=8 if j % 2 else -4, armL=60 if j % 2 else 85, armR=85 if j % 2 else 60)
    bluelit(t, m, 380, s=0.7)
    sh(t, m, "bakery", two(540, z=1.05), two(540, z=1.12), cast=["chef"])
    lab(0, w(2, "padeiro"), "O PADEIRO", 380, n="chef")
    ROT[0].at(w(2, "viu"), 0, x=-3000)
    ui(tag(w(2, "noite"), m, "A NOITE INTEIRA FAZENDO PÃO"))
    put("chef", m, 760, y=G - 310, z=300, expr="dizzy", **LY)
    zzz(m, B1[2], 480, G - 650)
    sh(m, B1[2], "bakery", two(540, y=G - 150, z=1.15), two(540, y=G - 150, z=1.22), cast=["chef"])
    ui(tag(w(2, "massa"), B1[2], "DORMIU EM CIMA DA MASSA"))
    sfx((t + 0.1, "thud", 0.3), (t + 0.6, "thud", 0.3), (m, "bodyfall", 0.5), (m + 0.4, "laugh_crowd", 0.5))

    # ===================================================================== 3. that's why, at Christmas, some people walk the streets with their eyes shut (L3)
    t = B0[3]
    m = w(3, 7) - 0.1
    scene(t)
    for n, x0, x1 in (("e1", -100, 300), ("e3", 1180, 800)):
        put(n, t, x0, expr="effort", flip=1 if x0 < 540 else -1, **ZOMB)
        A[n].walk(t + 0.05, m - 0.1, x1)
    snow(t, m)
    sh(t, m, "bairro_noite", two(540, z=1.0), two(540, z=1.06), cast=["e1", "e3"])
    ui(tag(w(3, "natal"), m, "NO NATAL..."))
    put("e7", m, 400, expr="effort", **ZOMB)
    A["e7"].walk(m + 0.05, B1[3] - 0.5, 600)
    P["poste"].at(m, 0, x=760, y=G, s=1.0)
    A["e7"].at(B1[3] - 0.45, 0.15, lean=-12, expr="dizzy")
    f.effect(B1[3] - 0.45, "stars", 0.5, x=640, y=G - 520, s=0.7)
    sh(m, B1[3], "bairro_noite", cl(560, "e7", 1.2), cl(560, "e7", 1.3), cast=["e7"])
    ui(tag(w(3, "olho"), B1[3], "DE OLHO FECHADO"))
    sfx((t + 0.2, "whoosh", 0.3), (B1[3] - 0.45, "metal", 0.6))

    # ===================================================================== 4. I'm Beto; this year dad lost his job, right in December (L4)
    t = B0[4]
    m = w(4, 7) - 0.1
    scene(t)
    put("beto", t, 540, expr="smile")
    A["beto"].at(t + 0.2, 0.2, armR=150, elbR=60)
    A["beto"].at(t + 0.7, 0.2, armR=8, elbR=10)
    sh(t, m, "room_night", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    lab(1, w(4, "beto"), "BETO", 540)
    ROT[1].at(m, 0, x=-3000)
    put("pai", m, 540, expr="teary", armL=40, elbL=-100, armR=40, elbR=-100)
    A["pai"].at(w(4, "perdeu"), 0.4, nod=14)
    sh(m, B1[4], "room_night", cl(540, "pai", 1.35), cl(540, "pai", 1.48), cast=["pai"])
    lab(0, w(4, "pai"), "PAI", 540, n="pai")
    ROT[0].at(w(4, "perdeu"), 0, x=-3000)
    ui(tag(w(4, "emprego"), B1[4], "PERDEU O EMPREGO EM DEZEMBRO"))
    sfx((w(4, "beto"), "ui_pop", 0.4), (w(4, "perdeu"), "sad", 0.6))

    # ===================================================================== 5. Christmas night: our table had only a pack of crackers and a bottle of juice (L5)
    t = B0[5]
    m = w(5, 8) - 0.1
    scene(t)
    P["mesa"].at(t, 0, x=540, y=G, s=0.8, full=0.0)
    put("mae_beto", t, 230, expr="sad", z=300)
    put("pai", t, 850, expr="sad", flip=-1, z=300)
    put("beto", t, 540, expr="sad", s=0.9)
    sh(t, m, "kitchen_night", two(540, z=0.95), two(540, z=1.0), cast=["mae_beto", "pai", "beto"])
    ui(tag(w(5, "natal"), m, "NOITE DE NATAL"))
    P["mesa"].at(m, 0, x=540, y=G + 120, s=1.1, full=0.0)
    gone("mae_beto", m)
    gone("pai", m)
    gone("beto", m)
    sh(m, B1[5], "kitchen_night", two(540, y=G - 250, z=1.3), two(540, y=G - 250, z=1.38), cast=[])
    ui(tag(w(5, "bolacha"), B1[5], "SÓ BOLACHA E SUCO"))
    sfx((t + 0.1, "crickets", 0.5), (w(5, "bolacha"), "sad", 0.5))

    # ===================================================================== 6. then it happened: our window began to glow blue, strong, like a lighthouse (L6)
    t = B0[6]
    m = w(6, 3) - 0.1
    scene(t)
    janela(t, B1[6], x=760, y=G - 800, s=0.7, a=0.0)
    P["jan"].at(t + 0.4, 0.2, a=1.0)
    P["bri"].at(t + 0.4, 0.2, a=1.0)
    put("beto", t, 330, expr="sad")
    A["beto"].at(t + 0.45, 0.15, expr="shock", jump=40, flip=-1)
    A["beto"].at(t + 0.65, 0.15, jump=0)
    bluelit(t + 0.4, m, 330, s=0.6)
    sh(t, m, "kitchen_night", two(540, z=1.05), two(540, z=1.12), cast=["beto"])
    gone("beto", m)
    janela(m, B1[6], x=540, y=G - 650, s=1.2)
    P["bri"].at(m, 0, s=2.4)
    for k in range(3):
        f.effect(w(6, "farol") + 0.15 * k, "burst", 0.6, x=540, y=G - 650, s=1.6)
    snow(m, B1[6])
    sh(m, B1[6], "bairro_noite", two(540, y=G - 420, z=1.0), two(540, y=G - 420, z=1.1), cast=[])
    ui(pow_(w(6, "forte"), B1[6], "IGUAL UM FAROL!"))
    sfx((t + 0.4, "zap", 0.6), (w(6, "forte"), "rise", 0.5), (w(6, "farol"), "boom", 0.4))

    # ===================================================================== 7. I was ashamed; I took a blanket and covered the whole window (L7)
    t = B0[7]
    m = w(7, 4) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried", armL=150, elbL=150, armR=150, elbR=150)
    bluelit(t, m, 540, s=0.6)
    sh(t, m, "kitchen_night", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    ui(tag(w(7, "vergonha"), m, "VERGONHA"))
    janela(m, B1[7], x=720, y=G - 720, s=0.75)
    put("beto", m, 330, expr="effort", flip=1, **UP)
    P["jan"].at(w(7, "tampei"), 0.5, "out", cover=1.0)
    sh(m, B1[7], "kitchen_night", two(520, y=G - 150, z=1.0), two(520, y=G - 150, z=1.06), cast=["beto"])
    ui(tag(w(7, "cobertor"), B1[7], "TAMPEI COM UM COBERTOR"))
    sfx((w(7, "vergonha"), "sad", 0.4), (w(7, "tampei"), "whoosh", 0.6))

    # ===================================================================== 8. but the light went through the blanket; even through the wall (L8)
    t = B0[8]
    m = w(8, 5) - 0.1
    scene(t)
    janela(t, m, x=540, y=G - 650, s=1.2, cover=1.0)
    P["bri"].at(t + 0.3, 0.3, "back", s=2.2)
    sh(t, m, "kitchen_night", two(540, y=G - 400, z=1.1), two(540, y=G - 400, z=1.18), cast=[])
    ui(pow_(w(8, "atravessou"), m, "ATRAVESSOU!"))
    P["bri"].at(m, 0, x=540, y=G - 500, s=2.6, col=BLUE, a=1.0)
    P["bri2"].at(m, 0, x=300, y=G - 400, s=1.5, col=BLUE, a=1.0)
    P["bri"].at(m, B1[8] - m, "lin", ph=B1[8] - m)
    for k in range(4):
        f.effect(m + 0.2 + 0.25 * k, "zap", 0.5, x=380 + 110 * k, y=G - 600 + 60 * (k % 2), s=0.9)
    snow(m, B1[8])
    sh(m, B1[8], "bairro_noite", two(540, y=G - 350, z=1.0), two(540, y=G - 350, z=1.06), cast=[])
    ui(tag(w(8, "parede"), B1[8], "ATÉ A PAREDE"))
    sfx((w(8, "atravessou"), "zap", 0.6), (m + 0.2, "zap", 0.4), (w(8, "parede"), "boom", 0.4))

    # ===================================================================== 9. across the street, Alfredo, the show-off of the school, was staring right at our house (L9)
    t = B0[9]
    m = w(9, 13) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", armR=165, elbR=110)
    bluelit(t, m, 540, s=0.8)
    sh(t, m, "room_night", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.42), cast=["alfredo"])
    lab(2, w(9, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[2].at(w(9, "garoto"), 0, x=-3000)
    ui(tag(w(9, "metido"), m, "O MAIS METIDO DA ESCOLA"))
    put("alfredo", m, 540, expr="shock", armL=150, elbL=150, armR=150, elbR=150)
    A["alfredo"].at(m + 0.2, 0.15, shake=1.0)
    bluelit(m, B1[9], 540, s=1.0)
    f.effect(m + 0.1, "quest", B1[9] - m, x=540, y=G - 1000, s=0.8)
    sh(m, B1[9], "room_night", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.75), cast=["alfredo"])
    ui(tag(w(9, "olhando"), B1[9], "OLHANDO PRA NOSSA CASA"))
    sfx((w(9, "alfredo"), "ui_pop", 0.4), (m + 0.2, "ui_error", 0.5))

    # ===================================================================== 10. he hid under his bed and put a bucket on his head; it didn't work (L10)
    t = B0[10]
    m = w(10, 7) - 0.1
    scene(t)
    P["bed"].at(t, 0, x=500, y=G, s=1.0)
    put("alfredo", t, 960, y=G + 70, z=300, expr="worried", **LY)
    bluelit(t, m, 540, s=1.0)
    sh(t, m, "quarto_noite", two(560, z=1.1), two(560, z=1.16), cast=["alfredo"])
    ui(tag(w(10, "debaixo"), m, "DEBAIXO DA CAMA"))
    put("alfredo", m, 540, expr="worried", over=NA.balde)
    f.effect(w(10, "balde"), "puf", 0.5, x=540, y=G - 700, s=0.6)
    bluelit(m, B1[10], 540, s=1.0)
    A["alfredo"].at(w(10, "adiantou"), 0.15, shake=1.0, **dict(armL=40, elbL=-110, armR=40, elbR=-110))
    sh(m, B1[10], "quarto_noite", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    ui(pow_(w(10, "adiantou"), B1[10], "NÃO ADIANTOU!"))
    sfx((t + 0.1, "bodyfall", 0.4), (w(10, "balde"), "metal", 0.6), (w(10, "adiantou"), "ui_error", 0.5))

    # ===================================================================== 11. at eleven he knocked on our door, still with the bucket, holding a whole turkey (L11)
    t = B0[11]
    m = w(11, 9) - 0.1
    scene(t)
    put("alfredo", t, 330, expr="neutral", over=NA.balde, hold=NA.peru_mao, **HOLD)
    for k in range(3):
        A["alfredo"].at(w(11, "bateu") + 0.2 * k, 0.08, armL=110, elbL=60)
        A["alfredo"].at(w(11, "bateu") + 0.2 * k + 0.1, 0.08, armL=80, elbL=90)
    bub("bvem", w(11, "bateu"), m, 330, 560, side=1, s=0.9)
    snow(t, m)
    sh(t, m, "bairro_noite", two(540, z=1.05), two(540, z=1.12), cast=["alfredo"])
    ui(pow_(w(11, "onze"), w(11, "bateu"), "23:00"))
    put("alfredo", m, 680, expr="smile", flip=-1, over=NA.balde, hold=NA.peru_mao, **HOLD)
    put("beto", m, 360, expr="shock")
    snow(m, B1[11])
    sh(m, B1[11], "bairro_noite", two(520, z=1.2), two(520, z=1.28), cast=["alfredo", "beto"])
    ui(tag(w(11, "peru"), B1[11], "UM PERU INTEIRO NA MÃO"))
    sfx((w(11, "bateu"), "punch_light", 0.5), (w(11, "bateu") + 0.2, "punch_light", 0.5), (w(11, "bateu") + 0.4, "punch_light", 0.5), (m, "door_open", 0.6))

    # ===================================================================== 12. behind him came Bruna, his sister, carrying farofa, rice and a pudding (L12)
    t = B0[12]
    m = w(12, 8) - 0.1
    scene(t)
    put("bruna", t, 540, expr="smile")
    snow(t, m)
    sh(t, m, "bairro_noite", cl(540, "bruna", 1.35), cl(540, "bruna", 1.48), cast=["bruna"])
    lab(1, w(12, "bruna"), "BRUNA", 540, n="bruna")
    ROT[1].at(w(12, "irmã"), 0, x=-3000)
    ui(tag(w(12, "irmã"), m, "A IRMÃ DELE"))
    put("bruna", m, 540, expr="happy", hold=NA.pratos_mao, **HOLD)
    f.effect(m + 0.1, "sparkle", B1[12] - m, x=600, y=G - 500, s=0.9)
    sh(m, B1[12], "bairro_noite", cl(540, "bruna", 1.45), cl(540, "bruna", 1.6), cast=["bruna"])
    ui(tag(w(12, "farofa"), B1[12], "FAROFA, ARROZ E PUDIM"))
    sfx((w(12, "bruna"), "ui_pop", 0.4), (w(12, "farofa"), "ding", 0.4), (w(12, "pudim"), "ding", 0.5))

    # ===================================================================== 13. then the baker with a pile of bread; the neighbour with a panettone; the postman with oranges (L13)
    t = B0[13]
    m = w(13, 9) - 0.1
    m2 = w(13, 14) - 0.1
    scene(t)
    put("chef", t, 540, expr="joy", hold=PB.pao, **HOLD)
    snow(t, m)
    sh(t, m, "bairro_noite", cl(540, "chef", 1.35), cl(540, "chef", 1.48), cast=["chef"])
    ui(tag(w(13, "padeiro"), m, "O PADEIRO: PILHA DE PÃO"))
    put("senhora", m, 540, expr="happy", hold=NA.panetone_mao, **HOLD)
    snow(m, m2)
    sh(m, m2, "bairro_noite", cl(540, "senhora", 1.35), cl(540, "senhora", 1.48), cast=["senhora"])
    ui(tag(w(13, "vizinha"), m2, "A VIZINHA: PANETONE"))
    put("policial", m2, 540, expr="joy", hold=NA.laranjas_mao, **HOLD)
    snow(m2, B1[13])
    sh(m2, B1[13], "bairro_noite", cl(540, "policial", 1.35), cl(540, "policial", 1.48), cast=["policial"])
    ui(tag(w(13, "carteiro"), B1[13], "O CARTEIRO: LARANJAS"))
    sfx((t + 0.1, "ui_pop", 0.4), (m, "ui_pop", 0.4), (m2, "ui_pop", 0.4))

    # ===================================================================== 14. the whole street had seen the light, and nobody could sleep (L14)
    t = B0[14]
    m = w(14, 7) - 0.1
    scene(t)
    for n, x in (("e1", 120), ("chef", 330), ("senhora", 540), ("policial", 750), ("e3", 960)):
        put(n, t, x, expr="joy", s=0.85, flip=-1 if x > 540 else 1, **UP)
    janela(t, m, x=540, y=G - 900, s=0.6)
    snow(t, m)
    sh(t, m, "bairro_noite", two(540, y=G - 100, z=0.9), two(540, y=G - 100, z=0.95), cast=["e1", "chef", "senhora", "policial", "e3"])
    ui(tag(w(14, "inteira"), m, "A RUA INTEIRA VIU"))
    for n, x in (("e1", 160), ("e5", 400), ("e7", 680), ("e3", 920)):
        put(n, m, x, expr="shock", s=0.9, flip=-1 if x > 540 else 1)
    zzz(m, B1[14], 540, G - 900)
    snow(m, B1[14])
    sh(m, B1[14], "bairro_noite", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e5", "e7", "e3"])
    ui(tag(w(14, "dormir"), B1[14], "NINGUÉM CONSEGUIA DORMIR"))
    sfx((t + 0.1, "applause", 0.4), (m, "tick", 0.5), (m + 0.5, "tick", 0.5))

    # ===================================================================== 15. our table, that had only crackers, got so full it needed another table (L15)
    t = B0[15]
    m = w(15, 11) - 0.1
    scene(t)
    P["mesa"].at(t, 0, x=540, y=G + 120, s=1.1, full=0.0)
    P["mesa"].at(w(15, "cheia"), 0, full=1.0)
    f.effect(w(15, "cheia"), "burst", 0.6, x=540, y=G - 300, s=1.4)
    f.effect(w(15, "cheia") + 0.1, "sparkle", m - w(15, "cheia"), x=540, y=G - 350, s=1.2)
    sh(t, m, "kitchen_night", two(540, y=G - 250, z=1.2), two(540, y=G - 250, z=1.28), cast=[])
    ui(pow_(w(15, "cheia"), m, "CHEIA!"))
    P["mesa"].at(m, 0, x=330, y=G, s=0.6, full=1.0)
    P["mesa2"].at(m, 0, x=780, y=G, s=0.6, full=1.0)
    P["arv"].at(m, 0, x=560, y=G - 120, s=0.55, lit=1.0, z=-300)
    P["arv"].at(m, B1[15] - m, "lin", ph=(B1[15] - m) * 2)
    f.effect(m + 0.05, "stars", 0.6, x=780, y=G - 300, s=0.9)
    sh(m, B1[15], "kitchen_night", two(560, y=G - 150, z=1.0), two(560, y=G - 150, z=1.06), cast=[])
    ui(tag(w(15, "outra"), B1[15], "PRECISOU DE OUTRA MESA"))
    sfx((w(15, "cheia"), "boom", 0.4), (w(15, "cheia") + 0.1, "sparkle", 0.5), (m + 0.05, "ding", 0.6))

    # ===================================================================== 16. dad cried, mom cried, even Alfredo cried, but he said it was onion (L16)
    t = B0[16]
    m = w(16, 4) - 0.1
    m2 = w(16, 8) - 0.1
    scene(t)
    put("pai", t, 540, expr="moved")
    sh(t, m, "kitchen_night", cl(540, "pai", 1.4), cl(540, "pai", 1.55), cast=["pai"])
    ui(tag(w(16, "pai"), m, "O MEU PAI CHOROU"))
    put("mae_beto", m, 540, expr="moved", armL=150, elbL=150)
    sh(m, m2, "kitchen_night", cl(540, "mae_beto", 1.4), cl(540, "mae_beto", 1.55), cast=["mae_beto"])
    ui(tag(w(16, "mãe"), m2, "A MINHA MÃE CHOROU"))
    put("alfredo", m2, 540, over=None, expr="cry", armL=40, elbL=-110, armR=40, elbR=-110)
    A["alfredo"].at(w(16, "mas") - 0.1, 0.2, expr="angry", **dict(armL=150, elbL=40))
    bub("bcebola", w(16, "mas"), B1[16], 540, 520, side=1, s=1.0)
    sh(m2, B1[16], "kitchen_night", cl(540, "alfredo", 1.45), cl(540, "alfredo", 1.6), cast=["alfredo"])
    sfx((t + 0.1, "sad", 0.3), (m2, "laugh_crowd", 0.4), (w(16, "cebola"), "boing", 0.5))

    # ===================================================================== 17. at midnight the blue light went out, and in its place our window turned golden (L17)
    t = B0[17]
    m = w(17, 6) - 0.1
    scene(t)
    janela(t, m, x=540, y=G - 650, s=1.2)
    P["jan"].at(w(17, "apagou"), 0.3, a=0.0)
    P["bri"].at(w(17, "apagou"), 0.3, a=0.0)
    f.effect(w(17, "apagou"), "puf", 0.6, x=540, y=G - 650, s=1.0)
    snow(t, m)
    sh(t, m, "bairro_noite", two(540, y=G - 420, z=1.1), two(540, y=G - 420, z=1.18), cast=[])
    ui(pow_(w(17, 1), w(17, "apagou"), "MEIA-NOITE"))
    ui(tag(w(17, "apagou"), m, "A LUZ AZUL APAGOU"))
    janela(m, B1[17], x=540, y=G - 650, s=1.2, col=GOLD, a=0.0)
    P["jan"].at(w(17, "dourada") - 0.3, 0.4, "back", a=1.0)
    P["bri"].at(w(17, "dourada") - 0.3, 0.4, "back", a=1.0, s=2.2)
    f.effect(w(17, "dourada"), "sparkle", B1[17] - w(17, "dourada"), x=540, y=G - 650, s=1.5)
    snow(m, B1[17])
    sh(m, B1[17], "bairro_noite", two(540, y=G - 420, z=1.1), two(540, y=G - 420, z=1.18), cast=[])
    ui(pow_(w(17, "dourada"), B1[17], "DOURADA!"))
    sfx((w(17, 1), "ding", 0.5), (w(17, "apagou"), "deflate", 0.5), (w(17, "dourada"), "sparkle", 0.7))

    # ===================================================================== 18. now, every Christmas, I watch from the window for a blue light to help (L18)
    t = B0[18]
    m = w(18, 7) - 0.1
    scene(t)
    put("beto", t, 540, expr="smile", armR=150, elbR=150)
    janela(t, m, x=540, y=G - 1000, s=0.6, col=GOLD, glow=False)
    sh(t, m, "room_night", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    ui(tag(w(18, "natal"), m, "TODO NATAL"))
    janela(m, B1[18], x=820, y=G - 900, s=0.35)
    P["bri"].at(m, 0, s=0.7)
    put("beto", m, 300, expr="happy", **POINT)
    snow(m, B1[18])
    sh(m, B1[18], "bairro_noite", two(560, z=1.0), two(560, z=1.06), cast=["beto"])
    ui(tag(w(18, "azul"), B1[18], "PROCURANDO UMA LUZ AZUL"))
    sfx((m, "sparkle", 0.4), (w(18, "ajudar"), "ding", 0.5))

    # ===================================================================== 19. and you: would you shut your eyes or help? comment! (L19)
    t = B0[19]
    scene(t)
    janela(t, END, x=540, y=G - 900, s=0.6, col=GOLD)
    put("beto", t, 300, expr="joy", **POINT)
    put("alfredo", t, 790, expr="smile", flip=-1, over=NA.balde)
    snow(t, END)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1350, s=1.2)
    sh(t, END, "bairro_noite", two(540, z=1.0), push(two(540, z=1.0), 1.06), cast=["beto", "alfredo"])
    ui(tag(t + 0.1, BLACK, "FECHAR O OLHO OU AJUDAR?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="FECHAR O OLHO OU AJUDAR?")))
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
