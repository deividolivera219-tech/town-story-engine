"""'Golpe', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice golpe && python -m toon2d.beto_voice golpe      word timings
python -m toon2d.golpe --check                                            check_*.jpg
python -m toon2d.golpe                                                    out.mp4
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
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "golpe")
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
        placa=f.prop("placa", Z.placa, x=-3000, y=G, s=1.0, z=-600),
        paog=f.prop("paog", Z.pao, x=-3000, y=G, s=1.0, rot=0.0, z=100),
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

    bal("gaiii", "aiii...")
    bal("gaiii2", "aiii...")
    bal("gsoc", "socorro...")
    bal("gsorv", "BRUNA, BORA|TOMAR SORVETE?")
    RULES = []
    for k in ("aura0", "aura1", "ener", "raio0"):
        P[k].at(0, 0, ph=0.0)
        P[k].at(0.01, END, "lin", ph=END)

    def aura(j, t, n, x, col=Z.GOLD, a=1.0, d=0.25, y=G, s=1.0):
        P["aura%d" % j].at(t, 0, x=x, y=y, s=s, hh=H[n], col=float(col))
        P["aura%d" % j].at(t, d, "ease", a=a)

    def noaura(t):
        for j in (0, 1):
            P["aura%d" % j].at(t, 0, x=-3000, a=0.0)

    def hand(n, x, flip=1, y=G, s=1.0):
        return x + flip * 235 * H[n] * s, y - 335 * H[n] * s

    def scene(t):
        clear(t)
        noaura(t)
        for k in ("ener", "raio0", "leit", "placa", "paog", "mirror"):
            P[k].at(t, 0, x=-3000)

    def swap(a, b, t, x, y=G, **kw):
        gone(a, t)
        put(b, t, x, y=y, **kw)

    # ===================================================================== 0. hook: shout the attack's name and get stronger; shout loud and the hair goes golden (L0)
    t = B0[0]
    m = w(0, 11) - 0.1
    scene(t)
    put("e2", t, 540, expr="angry", **FISTS)
    A["e2"].at(w(0, "grita"), 0.2, expr="effort", **ARMS_UP)
    aura(0, w(0, "grita"), "e2", 540)
    f.effect(t + 0.05, "speed", m - t, x=540, y=G - 300, s=1.0)
    f.shake(w(0, "forte"), 0.3, 10)
    sh(t, m, "praca", cl(540, "e2", 1.3), cl(540, "e2", 1.45), cast=["e2"])
    RULES.append(rule(0.05, B1[0], "GRITOU O GOLPE = + FORTE"))
    ui(pow_(w(0, "golpe"), m, "GOLPE!"))
    put("e2", m, 540, expr="effort", **ARMS_UP)
    swap("e2", "e2_ouro", w(0, "amarelo") - 0.05, 540, expr="effort", **ARMS_UP)
    f.effect(w(0, "amarelo"), "sparkle", B1[0] - w(0, "amarelo"), x=540, y=G - 520, s=1.2)
    f.shake(w(0, "amarelo"), 0.4, 14)
    sh(m, B1[0], "praca", cl(540, "e2", 1.55), cl(540, "e2", 1.7), cast=["e2", "e2_ouro"])
    ui(pow_(w(0, "amarelo"), B1[0], "CABELO AMARELO!"))
    sfx((t + 0.2, "whoosh", 0.5), (w(0, "forte"), "boom", 0.6), (w(0, "amarelo"), "zap", 0.8))

    # ===================================================================== 1. grandma shouts "Supreme Slipper!" and it flies faster than a plane (L1)
    t = B0[1]
    m = w(1, 6) - 0.1
    scene(t)
    put("senhora", t, 420, expr="angry", **POINT)
    aura(0, w(1, 4), "senhora", 420, a=0.8)
    P["chin"].at(t, 0, x=-3000)
    sh(t, m, "sala_casa", two(540, z=1.1), two(540, z=1.16), cast=["senhora"])
    ui(tag(w(1, "avó"), w(1, 4), "A MINHA AVÓ"))
    ui(pow_(w(1, 4), m, "CHINELADA SUPREMA!"))
    noaura(m)
    gone("senhora", m)
    P["chin"].at(m, 0, x=-200, y=G - 900, s=2.0, rot=0.0)
    P["chin"].at(m + 0.05, B1[1] - m - 0.1, "lin", x=1300, rot=1440.0)
    f.effect(m, "speed", B1[1] - m, x=540, y=G - 900, s=1.2)
    sh(m, B1[1], "avenida", (540, G - 900, 1.0), (540, G - 900, 1.05), cast=[])
    ui(tag(w(1, "voa"), B1[1], "+ RÁPIDO QUE UM AVIÃO"))
    sfx((w(1, 4), "zap", 0.6), (m + 0.05, "whoosh", 0.8), (w(1, "avião"), "laugh_crowd", 0.4))

    # ===================================================================== 2. the baker shouts "Explosive Dough!" and the bread grows to the size of a car (L2)
    t = B0[2]
    m = w(2, 7) - 0.1
    scene(t)
    P["chin"].at(t, 0, x=-3000)
    put("chef", t, 400, expr="effort", **ARMS_UP)
    aura(0, w(2, 3), "chef", 400, a=0.8)
    P["paog"].at(t, 0, x=760, y=G - 380, s=0.8, rot=0.0)
    sh(t, m, "bakery", two(560, z=1.1), two(560, z=1.16), cast=["chef"])
    ui(tag(w(2, "padeiro"), w(2, 3), "O PADEIRO"))
    ui(pow_(w(2, 3), m, "MASSA EXPLOSIVA!"))
    noaura(m)
    put("chef", m, 260, expr="shock", **SHRUG)
    P["carro"].at(m, 0, x=830, y=G, s=1.0)
    P["paog"].at(m, 0, x=420, y=G - 200, s=0.8)
    P["paog"].at(w(2, "cresce"), 0.4, "back", x=480, y=G - 230, s=4.0)
    f.shake(w(2, "cresce") + 0.3, 0.3, 10)
    sh(m, B1[2], "street", two(560, z=0.95), two(560, z=1.0), cast=["chef"])
    ui(tag(w(2, "tamanho"), B1[2], "DO TAMANHO DE UM CARRO"))
    sfx((w(2, 3), "zap", 0.6), (w(2, "cresce"), "boom", 0.6))

    # ===================================================================== 3. I'm Beto, I'm shy; when I shout only a thin "aiii" comes out (L3)
    t = B0[3]
    m = w(3, 7) - 0.1
    scene(t)
    P["paog"].at(t, 0, x=-3000)
    P["carro"].at(t, 0, x=-3000)
    put("beto", t, 540, expr="worried", **PLEAD)
    sh(t, m, "escola", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ROT[0].at(w(3, "tímido") - 0.1, 0, x=-3000)
    ui(tag(w(3, "tímido"), m, "TÍMIDO"))
    put("beto", m, 540, expr="effort", **FISTS)
    sh(m, B1[3], "escola", cl(540, "beto", 1.5), cl(540, "beto", 1.6), cast=["beto"])
    bub("gaiii", w(3, 13), B1[3], 560, 520)
    ui(tag(w(3, "fininho"), B1[3], "BEM FININHO"))
    sfx((w(3, 13), "ui_pop", 0.4), (w(3, "fininho"), "laugh_crowd", 0.5))

    # ===================================================================== 4. Alfredo trains shouting at the mirror every day; his hair is already golden (L4)
    t = B0[4]
    m = w(4, 9) - 0.1
    scene(t)
    P["mirror"].at(t, 0, x=780, y=G, s=1.0, who="alfredo_ouro", expr=0.0)
    put("alfredo_ouro", t, 380, expr="angry", **FISTS)
    A["alfredo_ouro"].at(w(4, "gritando"), 0.2, expr="effort", **ARMS_UP)
    aura(0, w(4, "gritando"), "alfredo_ouro", 380, a=0.8)
    sh(t, m, "quarto", two(560, z=1.08), two(560, z=1.14), cast=["alfredo_ouro"])
    lab(1, w(4, "alfredo"), "ALFREDO", 380, n="alfredo_ouro")
    ROT[1].at(w(4, "treina"), 0, x=-3000)
    ui(tag(w(4, "espelho"), m, "TODO DIA NO ESPELHO"))
    P["mirror"].at(m, 0, x=-3000)
    put("alfredo_ouro", m, 540, expr="smug", **FISTS)
    aura(0, m, "alfredo_ouro", 540, d=0.0)
    f.effect(m + 0.1, "sparkle", B1[4] - m, x=540, y=G - 560, s=1.0)
    sh(m, B1[4], "quarto", cl(540, "alfredo_ouro", 1.5), cl(540, "alfredo_ouro", 1.6), cast=["alfredo_ouro"])
    ui(tag(w(4, "amarelo"), B1[4], "AMARELO E ESPETADO"))
    sfx((w(4, "gritando"), "zap", 0.5), (w(4, "amarelo"), "ding", 0.5))

    # ===================================================================== 5. he wears an eye-piece that reads people's power level; mine read 3 (L5)
    t = B0[5]
    m = w(5, 15) - 0.1
    scene(t)
    put("alfredo_ouro", t, 700, expr="smug", flip=-1, **POINT)
    P["leit"].at(t, 0, x=700, y=G, s=1.0, hh=H["alfredo_ouro"], flip=1.0)
    put("beto", t, 360, expr="worried")
    sh(t, m, "escola", two(540, z=1.12), two(540, z=1.18), cast=["alfredo_ouro", "beto"])
    ui(tag(w(5, "aparelho"), m, "MEDIDOR DE PODER"))
    P["leit"].at(m, 0, x=-3000)
    put("beto", m, 540, expr="sad", **SHRUG)
    sh(m, B1[5], "escola", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(pow_(w(5, "três"), B1[5], "PODER: 3"))
    sfx((w(5, "aparelho"), "ui_pop", 0.5), (w(5, "três"), "ui_error", 0.6))

    # ===================================================================== 6. but the strongest attack of all is the shout of someone protecting someone (L6)
    t = B0[6]
    m = w(6, 10) - 0.1
    scene(t)
    put("beto", t, 540, expr="effort", **SHRUG)
    put("bruna", t, 760, s=0.9, expr="worried", flip=-1)
    aura(1, t + 0.3, "beto", 540, col=Z.SKY, a=0.7, d=0.6)
    f.effect(t + 0.2, "sparkle", m - t, x=540, y=G - 500, s=1.0)
    sh(t, m, "praca_noite", two(600, z=1.05), two(600, z=1.12), cast=["beto", "bruna"])
    ui(tag(w(6, "golpe"), m, "O GOLPE MAIS FORTE"))
    sh(m, B1[6], "praca_noite", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto", "bruna"])
    RULES.append(rule(w(6, "protege"), B1[6], "PROTEGER = O GOLPE MAIS FORTE"))
    sfx((t + 0.3, "whoosh", 0.4), (w(6, "protege"), "ding", 0.6))

    # ===================================================================== 7. the school shouting tournament; the winner takes Letícia to the dance (L7)
    t = B0[7]
    m = w(7, 9) - 0.1
    scene(t)
    P["placa"].at(t, 0, x=540, y=G - 1050, s=1.0)
    put("e1", t, 220)
    put("e2", t, 400, expr="happy")
    put("e3", t, 860, flip=-1, expr="happy")
    put("leticia", t, 640, expr="smile")
    sh(t, m, "quadra", two(540, z=0.9), two(540, z=0.95), cast=["e1", "e2", "e3", "leticia"])
    put("leticia", m, 540, expr="love")
    f.effect(m + 0.1, "hearts", B1[7] - m, x=540, y=G - 700, s=1.0)
    sh(m, B1[7], "quadra", cl(540, "leticia", 1.4), cl(540, "leticia", 1.5), cast=["leticia"])
    lab(1, w(7, "letícia"), "LETÍCIA", 540, n="leticia")
    ui(tag(w(7, "ganhasse"), B1[7], "PRÊMIO: BAILE COM A LETÍCIA"))
    sfx((t + 0.2, "ui_pop", 0.4), (w(7, "letícia"), "ding", 0.5))

    # ===================================================================== 8. Alfredo shouts "Perfect Hair Beam!" and throws three students off the court (L8)
    t = B0[8]
    m = w(8, 7) - 0.1
    scene(t)
    put("alfredo_ouro", t, 540, expr="effort", **ARMS_UP)
    aura(0, t, "alfredo_ouro", 540, d=0.2)
    f.shake(w(8, 3), 0.4, 12)
    sh(t, m, "quadra", cl(540, "alfredo_ouro", 1.35), cl(540, "alfredo_ouro", 1.5), cast=["alfredo_ouro"])
    ui(pow_(w(8, 3), m, "RAIO DO CABELO PERFEITO!"))
    put("alfredo_ouro", m, 200, expr="angry", **POINT)
    aura(0, m, "alfredo_ouro", 200, d=0.0)
    hx, hy = hand("alfredo_ouro", 200)
    P["raio0"].at(m, 0, x=hx, y=hy, s=1.0, x2=hx + 10, y2=hy, a=0.0)
    P["raio0"].at(w(8, "jogou") - 0.1, 0.2, "out", x2=900.0, a=1.0)
    for k, (n, x) in enumerate((("e1", 640), ("e2", 780), ("e3", 920))):
        put(n, m, x, expr="shock", flip=-1)
        A[n].at(w(8, "jogou") + 0.1 + 0.08 * k, 0.6, "out", x=1700 + 150 * k, y=G - 700 + 200 * k, lean=60, expr="dizzy")
    P["raio0"].at(B1[8] - 0.3, 0.2, a=0.0)
    sh(m, B1[8], "quadra", two(560, z=0.92), two(560, z=0.97), cast=["alfredo_ouro", "e1", "e2", "e3"])
    ui(tag(w(8, "fora"), B1[8], "3 ALUNOS PRA FORA"))
    sfx((w(8, 3), "zap", 0.8), (w(8, "jogou"), "boom", 0.7), (w(8, "jogou") + 0.2, "whoosh", 0.6))

    # ===================================================================== 9. my turn: I opened my mouth... "aiii"; the whole school laughed (L9)
    t = B0[9]
    m = w(9, 12) - 0.1
    scene(t)
    put("beto", t, 540, expr="effort", **FISTS)
    sh(t, m, "quadra", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(w(9, "vez"), w(9, "boca"), "A MINHA VEZ"))
    bub("gaiii2", w(9, 11), m, 560, 520)
    for n, x in (("e1", 200), ("e2", 400), ("leticia", 640), ("e3", 860)):
        put(n, m, x, expr="joy", **ARMS_UP)
    sh(m, B1[9], "quadra", two(540, z=0.92), two(540, z=0.97), cast=["e1", "e2", "e3", "leticia"])
    ui(tag(w(9, "inteira"), B1[9], "A ESCOLA INTEIRA RIU"))
    sfx((w(9, 11), "ui_error", 0.5), (w(9, "riu"), "laugh_crowd", 0.8))

    # ===================================================================== 10. Alfredo charged the biggest attack ever: the floor shook, the windows broke (L10)
    t = B0[10]
    m = w(10, 8) - 0.1
    scene(t)
    put("alfredo_ouro", t, 540, expr="effort", **ARMS_UP)
    aura(0, t, "alfredo_ouro", 540, d=0.2)
    P["ener"].at(t, 0, x=540, y=G - 720 * H["alfredo_ouro"], s=0.6, a=1.0)
    P["ener"].at(t + 0.05, B1[10] - t, "ease", s=2.4, y=G - 900 * H["alfredo_ouro"])
    sh(t, m, "quadra", two(540, y=G - 150, z=1.0), two(540, y=G - 150, z=1.06), cast=["alfredo_ouro"])
    ui(tag(w(10, "maior"), m, "O MAIOR GOLPE DA HISTÓRIA"))
    f.shake(w(10, "chão"), 1.0, 14)
    f.effect(w(10, "janelas"), "burst", 0.8, x=540, y=G - 1700, s=1.6)
    sh(m, B1[10], "quadra", two(540, y=G - 300, z=0.72), two(540, y=G - 300, z=0.76), cast=["alfredo_ouro"])
    ui(tag(w(10, "chão"), w(10, "janelas"), "O CHÃO TREMEU"))
    ui(pow_(w(10, "janelas"), B1[10], "AS JANELAS QUEBRARAM!"))
    sfx((t + 0.1, "whoosh", 0.5), (w(10, "chão"), "boom", 0.7), (w(10, "janelas"), "boom", 0.8))

    # ===================================================================== 11. it slipped from his hands toward the bleachers, right at Bruna, his sister (L11)
    t = B0[11]
    m = w(11, 13) - 0.1
    scene(t)
    put("alfredo_ouro", t, 700, expr="shock", **SHRUG)
    P["ener"].at(t, 0, x=700, y=G - 900 * H["alfredo_ouro"], s=2.4, a=1.0)
    P["ener"].at(w(11, "escapou"), m - w(11, "escapou"), "ease", x=-300, y=G - 1300)
    sh(t, m, "quadra", two(560, y=G - 200, z=0.8), two(500, y=G - 200, z=0.84), cast=["alfredo_ouro"])
    ui(pow_(w(11, "escapou"), w(11, "arquibancada"), "ESCAPOU!"))
    ui(tag(w(11, "arquibancada"), m, "PRA ARQUIBANCADA"))
    put("bruna", m, 540, y=1240, s=0.9, expr="shock")
    P["ener"].at(m, 0, x=1150, y=700, s=1.6)
    P["ener"].at(m + 0.05, B1[11] - m, "lin", x=850, y=950)
    sh(m, B1[11], "quadra", (600, 1000, 1.25), (620, 1000, 1.3), cast=["bruna"])
    lab(2, w(11, "bruna"), "BRUNA", 540, n="bruna", y=1240, s=0.9)
    ui(tag(w(11, "irmã"), B1[11], "IRMÃ DO ALFREDO"))
    sfx((w(11, "escapou"), "ui_error", 0.6), (w(11, "bruna"), "whoosh", 0.5))

    # ===================================================================== 12. I didn't even think; I jumped in front of her (L12)
    t = B0[12]
    m = w(12, 5) - 0.1
    scene(t)
    put("bruna", t, 540, y=1240, s=0.9, expr="shock")
    put("beto", t, 180, expr="worried")
    P["ener"].at(t, 0, x=1150, y=850, s=1.6, a=1.0)
    P["ener"].at(t + 0.05, B1[12] - t, "lin", x=930, y=1050)
    sh(t, m, "quadra", two(540, y=G - 120, z=0.95), two(540, y=G - 120, z=1.0), cast=["bruna", "beto"])
    ui(tag(w(12, "pensei"), m, "NEM PENSEI"))
    put("beto", m, 180, expr="effort", **SHRUG)
    A["beto"].at(m + 0.05, 0.45, "out", x=680, jump=1.0)
    A["beto"].at(m + 0.5, 0.15, jump=0.0)
    sh(m, B1[12], "quadra", two(540, y=G - 120, z=1.0), two(540, y=G - 120, z=1.06), cast=["bruna", "beto"])
    ui(pow_(w(12, "pulei"), B1[12], "PULEI NA FRENTE!"))
    sfx((m + 0.05, "whoosh", 0.6))

    # ===================================================================== 13. I shouted so loud my hair went golden, spiky... then blue (L13)
    t = B0[13]
    tb = w(13, "azul") - 0.05
    scene(t)
    put("beto", t, 540, expr="effort", **ARMS_UP)
    aura(1, w(13, "gritei"), "beto", 540, col=Z.SKY, a=0.6, d=0.3)
    swap("beto", "beto_ouro", w(13, "amarelo") - 0.05, 540, expr="effort", **ARMS_UP)
    aura(0, w(13, "amarelo"), "beto_ouro", 540)
    P["aura1"].at(w(13, "amarelo"), 0, a=0.0)
    f.shake(w(13, "gritei"), B1[13] - w(13, "gritei"), 12)
    sh(t, tb, "quadra", cl(540, "beto", 1.4), cl(540, "beto", 1.6), cast=["beto", "beto_ouro"])
    ui(pow_(w(13, "gritei"), w(13, "amarelo"), "AAAAAAH!"))
    ui(tag(w(13, "amarelo"), tb, "AMARELO..."))
    swap("beto_ouro", "beto_azul", tb, 540, expr="effort", **ARMS_UP)
    P["aura0"].at(tb, 0, a=0.0)
    aura(1, tb, "beto_azul", 540, col=Z.SKY, a=1.0, d=0.15)
    f.effect(tb + 0.05, "sparkle", B1[13] - tb, x=540, y=G - 520, s=1.3)
    sh(tb, B1[13], "quadra", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto_azul"])
    ui(pow_(tb + 0.05, B1[13], "AZUL?!"))
    sfx((w(13, "gritei"), "whoosh", 0.6), (w(13, "amarelo"), "zap", 0.8), (tb, "boom", 0.8))

    # ===================================================================== 14. the attack hit me and bounced back; Alfredo flew onto the school roof (L14)
    t = B0[14]
    m = w(14, 7) - 0.1
    scene(t)
    put("beto_azul", t, 300, expr="effort", **SHRUG)
    aura(1, t, "beto_azul", 300, col=Z.SKY, d=0.0)
    put("alfredo_ouro", t, 860, expr="shock", flip=-1, **SHRUG)
    P["ener"].at(t, 0, x=420, y=G - 380, s=1.5, a=1.0)
    P["ener"].at(w(14, "voltou") - 0.2, 0.35, "lin", x=860, y=G - 420)
    A["alfredo_ouro"].at(w(14, "voltou") + 0.15, 0.4, "out", y=G - 1400, lean=40, expr="dizzy")
    P["ener"].at(w(14, "voltou") + 0.15, 0.4, "out", y=G - 1500, a=0.0)
    f.shake(w(14, "bateu"), 0.3, 10)
    sh(t, m, "quadra", two(560, z=0.9), two(560, z=0.95), cast=["beto_azul", "alfredo_ouro"])
    ui(pow_(w(14, "voltou"), m, "VOLTOU!"))
    noaura(m)
    gone("beto_azul", m)
    put("alfredo_ouro", m, 1100, y=G + 200, s=0.6, expr="dizzy", lean=30, **ARMS_UP)
    A["alfredo_ouro"].at(m + 0.05, 0.8, "out", y=150, lean=0)
    f.effect(m + 0.85, "stars", B1[14] - m - 0.85, x=1100, y=-250, s=0.8)
    sh(m, B1[14], "escola", (660, 560, 0.7), (680, 560, 0.73), cast=["alfredo_ouro"])
    ui(tag(w(14, "telhado"), B1[14], "NO TELHADO DA ESCOLA"))
    sfx((w(14, "bateu"), "boom", 0.6), (w(14, "voltou") + 0.15, "whoosh", 0.7), (m + 0.85, "boom", 0.5))

    # ===================================================================== 15. his power reader exploded: my power level went over a million (L15)
    t = B0[15]
    m = w(15, 4) - 0.1
    scene(t)
    put("alfredo_ouro", t, 1100, y=150, s=0.6, expr="shock")
    P["leit"].at(t, 0, x=1100, y=150, s=0.6, hh=H["alfredo_ouro"], flip=1.0)
    P["leit"].at(w(15, "explodiu"), 0, x=-3000)
    A["alfredo_ouro"].at(w(15, "explodiu"), 0.1, expr="dizzy")
    f.effect(w(15, "explodiu"), "burst", 0.7, x=1120, y=150 - 240, s=0.8)
    sh(t, m, "escola", cl(1100, "alfredo_ouro", 1.3, y=150, s=0.6), cl(1100, "alfredo_ouro", 1.4, y=150, s=0.6), cast=["alfredo_ouro"])
    ui(pow_(w(15, "explodiu"), m, "BUM!"))
    put("beto_azul", m, 540, expr="smug", **FISTS)
    aura(1, m, "beto_azul", 540, col=Z.SKY, d=0.0)
    sh(m, B1[15], "quadra", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto_azul"])
    ui(pow_(w(15, "milhão"), B1[15], "PODER: 1.000.000"))
    sfx((w(15, "explodiu"), "boom", 0.7), (w(15, "milhão"), "ding", 0.8))

    # ===================================================================== 16. Letícia came running to talk to me; I was already holding Bruna's hand (L16)
    t = B0[16]
    m = w(16, 6) - 0.1
    scene(t)
    put("beto", t, 300, expr="neutral")
    put("leticia", t, 1100, expr="love", flip=-1)
    A["leticia"].at(t + 0.05, m - t - 0.2, "out", x=720)
    sh(t, m, "quadra", two(540, z=1.0), two(540, z=1.05), cast=["beto", "leticia"])
    ui(tag(w(16, "correndo"), m, "A LETÍCIA VEIO CORRENDO"))
    put("beto", m, 470, expr="love", armR=25)
    put("bruna", m, 610, expr="love", flip=-1, armR=25)
    put("leticia", m, 900, s=0.95, expr="shock", flip=-1)
    f.effect(m + 0.1, "hearts", B1[16] - m, x=540, y=G - 760, s=1.0)
    sh(m, B1[16], "quadra", two(640, z=1.05), two(640, z=1.1), cast=["beto", "bruna", "leticia"])
    ui(tag(w(16, "mão"), B1[16], "DE MÃO DADA COM A BRUNA"))
    sfx((w(16, "mão"), "ding", 0.5), (w(16, "bruna"), "laugh_crowd", 0.4))

    # ===================================================================== 17. Alfredo was stuck on the roof three days, shouting "help" ever so thinly (L17)
    t = B0[17]
    m = w(17, 8) - 0.1
    scene(t)
    put("alfredo_ouro", t, 1100, y=150, s=0.6, expr="sad")
    sh(t, m, "escola", (660, 560, 0.7), (680, 560, 0.73), cast=["alfredo_ouro"])
    ui(tag(w(17, "três"), m, "3 DIAS NO TELHADO"))
    put("alfredo_ouro", m, 1100, y=150, s=0.6, expr="cry", **PLEAD)
    sh(m, B1[17], "escola", cl(1100, "alfredo_ouro", 1.3, y=150, s=0.6), cl(1100, "alfredo_ouro", 1.4, y=150, s=0.6), cast=["alfredo_ouro"])
    bub("gsoc", w(17, "socorro"), B1[17], 560, 520)
    sfx((w(17, "socorro"), "ui_pop", 0.4), (w(17, "fininho"), "laugh_crowd", 0.7))

    # ===================================================================== 18. now I only shout for one thing: to ask Bruna out for ice cream (L18)
    t = B0[18]
    m = w(18, 13) - 0.1
    scene(t)
    put("beto", t, 400, expr="joy", **ARMS_UP)
    put("bruna", t, 700, expr="happy", flip=-1)
    sh(t, m, "praca", two(540, z=1.12), two(540, z=1.18), cast=["beto", "bruna"])
    bub("gsorv", w(18, "chamar"), m, 380, 520)
    put("beto", m, 420, expr="joy", hold=EA.sorvete, **HOLD)
    put("bruna", m, 660, expr="love", flip=-1, hold=EA.sorvete, **HOLD)
    f.effect(m + 0.1, "hearts", B1[18] - m, x=540, y=G - 760, s=1.0)
    sh(m, B1[18], "praca", two(540, z=1.22), two(540, z=1.28), cast=["beto", "bruna"])
    ui(tag(w(18, "sorvete"), B1[18], "SORVETE"))
    sfx((w(18, "chamar"), "ui_pop", 0.5), (w(18, "sorvete"), "ding", 0.5))

    # ===================================================================== 19. and you: what would your attack be called? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUAL O NOME DO SEU GOLPE?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUAL O NOME DO SEU GOLPE?")))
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
