"""'Nome Completo', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice chinelo && python -m toon2d.beto_voice chinelo      word timings
python -m toon2d.chinelo --check                                            check_*.jpg
python -m toon2d.chinelo                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "chinelo")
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

    bal("bmao", "O CHINELO NUNCA PEGA|QUEM TÁ DE MÃO DADA!")
    bal("bgrito", "BETO HENRIQUE|DA SILVA!")
    RULES = []
    RUN = dict(armL=50, elbL=-90, armR=-20, elbR=-90, legL=20, legR=-20, lean=8)
    HAIR = dict(armR=165, elbR=110, armL=8)
    SHOUT = dict(armL=150, elbL=40, armR=150, elbR=40)
    HAND = dict(armR=62, elbR=8)

    def scene(t):
        clear(t)

    def fly(t0, t1, x0, y0, x1, y1, s=1.5, spin=720, key="chin", e="lin"):
        """The flip-flop flies from (x0, y0) to (x1, y1), spinning."""
        P[key].at(t0, 0, x=x0, y=y0, s=s, rot=0.0, z=900)
        P[key].at(t0, t1 - t0, e, x=x1, y=y1, rot=spin)

    def clock(t0, t1, v0, v1, x=540, y=G - 1150, s=1.0):
        P["timer"].at(t0, 0, x=x, y=y, s=s, v=v0, a=1.0)
        P["timer"].at(t0, t1 - t0, "lin", v=v1)
        P["timer"].at(t1, 0, x=-3000)

    def hands(t, xb=440, xr=640, y=G, **kw):
        put("beto", t, xb, y=y, **dict(HAND, **kw))
        put("bruna", t, xr, y=y, flip=-1, **dict(HAND, **kw))

    def run_pair(t0, t1, x0, x1, expr="joy"):
        put("beto", t0, x0, expr=expr, **RUN)
        put("bruna", t0, x0 + 190, expr=expr, **RUN)
        A["beto"].walk(t0, t1, x1, "run")
        A["bruna"].walk(t0, t1, x1 + 190, "run")

    # ===================================================================== 0. hook: mum calls your full name, you have 10 s, or the flip-flop flies after you (L0)
    t = B0[0]
    m = w(0, 15) - 0.1
    scene(t)
    put("mae_beto", t, 540, expr="angry", **SHOUT)
    A["mae_beto"].at(t + 0.4, 0.15, armL=120, armR=120)
    A["mae_beto"].at(t + 0.7, 0.15, **SHOUT)
    clock(w(0, "dez"), m, 10, 7.2, x=830, y=G - 1000, s=0.8)
    f.shake(t + 0.1, 0.4, 16)
    sh(t, m, "sala_casa", cl(540, "mae_beto", 1.25), cl(540, "mae_beto", 1.38), cast=["mae_beto"])
    RULES.append(rule(0.05, B1[0], "NOME COMPLETO = 10 SEGUNDOS"))
    ui(pow_(t + 0.1, w(0, "dez"), "NOME COMPLETO!"))
    put("e2", m, 700, expr="shock", flip=-1, **RUN)
    A["e2"].walk(m, B1[0], 300, "run")
    fly(m, B1[0], 1200, G - 700, 420, G - 420, s=1.6, spin=1080)
    f.effect(m, "speed", B1[0] - m, x=540, y=G - 400, s=1.0)
    sh(m, B1[0], "praca", two(540, z=0.95), two(500, z=1.02), cast=["e2"])
    ui(pow_(w(0, "chinelo"), B1[0], "O CHINELO VOA!"))
    sfx((t + 0.1, "ui_error", 0.6), (w(0, "dez"), "tick", 0.5), (m, "whoosh", 0.7), (w(0, -1), "fiiiu", 0.6))

    # ===================================================================== 1. it never misses: it curves, dodges posts, comes in through the window (L1)
    t = B0[1]
    m = w(1, 5) - 0.1
    m2 = w(1, 16) - 0.1
    scene(t)
    put("homem", t, 760, expr="shock", flip=-1)
    fly(t, m, -100, G - 900, 680, G - 520, s=1.7, spin=900, e="out")
    sh(t, m, "street", two(540, z=1.0), two(600, z=1.08), cast=["homem"])
    ui(tag(w(1, "nunca"), m, "NUNCA ERRA"))
    P["poste"].at(m, 0, x=540, y=G, s=1.0)
    fly(m, (m + m2) / 2, 1250, G - 600, 400, G - 760, s=1.4, spin=540)
    fly((m + m2) / 2, m2, 400, G - 760, -300, G - 500, s=1.4, spin=1080)
    f.effect(m, "speed", m2 - m, x=540, y=G - 500, s=1.0)
    sh(m, m2, "bairro", two(540, y=G - 200, z=0.85), two(540, y=G - 200, z=0.9), cast=[])
    ui(tag(w(1, "curva"), m2, "FAZ CURVA E DESVIA DE POSTE"))
    P["poste"].at(m2, 0, x=-3000)
    gone("homem", m2)
    fly(m2, B1[1], 1300, G - 1000, -300, G - 800, s=2.0, spin=360)
    f.effect(m2, "speed", B1[1] - m2, x=540, y=G - 600, s=1.2)
    sh(m2, B1[1], "sky", two(540, y=G - 500, z=1.0), two(540, y=G - 500, z=1.05), cast=[])
    ui(pow_(w(1, "avião"), B1[1], "+ RÁPIDO QUE UM AVIÃO"))
    sfx((t + 0.1, "fiiiu", 0.6), (m, "whoosh", 0.6), (m2, "whoosh", 0.7))

    # ===================================================================== 2. my neighbour hid up a tree; the flip-flop found him in 3 seconds (L2)
    t = B0[2]
    m = w(2, 10) - 0.1
    scene(t)
    put("homem", t, 600, y=G - 420, expr="worried", lean=-6, armL=120, armR=120, elbL=60, elbR=60)
    sh(t, m, "praca", cl(600, "homem", 1.15, y=G - 420), cl(600, "homem", 1.25, y=G - 420), cast=["homem"])
    lab(0, w(2, "vizinho"), "O MEU VIZINHO", 600, n="homem", y=G - 420)
    ROT[0].at(m, 0, x=-3000)
    ui(tag(w(2, "árvore"), m, "ESCONDIDO NA ÁRVORE"))
    put("homem", m, 600, y=G - 420, expr="worried", lean=-6, armL=120, armR=120, elbL=60, elbR=60)
    clock(m, B1[2], 3, 0.2, x=880, y=G - 1250, s=0.7)
    hit = w(2, "achou")
    fly(m, hit, 1300, G - 1100, 640, G - 960, s=1.4, spin=900)
    P["chin"].at(hit, 0.3, "out", x=900, y=G - 1200, rot=1300)
    A["homem"].at(hit, 0.1, expr="dizzy", lean=10, shake=1.0)
    A["homem"].at(hit + 0.5, 0.2, shake=0.0)
    f.effect(hit, "stars", 1.2, x=600, y=G - 1100, s=1.0)
    f.shake(hit, 0.35, 18)
    sh(m, B1[2], "praca", two(600, y=G - 400, z=1.0), two(600, y=G - 400, z=1.06), cast=["homem"])
    ui(pow_(hit, B1[2], "PÁ!"))
    sfx((m, "fiiiu", 0.6), (hit, "punch", 0.8), (hit + 0.2, "laugh_crowd", 0.5))

    # ===================================================================== 3. I'm Beto, the fastest kid in town; never had a flip-flop in my life (L3)
    t = B0[3]
    m = w(3, 10) - 0.1
    scene(t)
    put("beto", t, 1100, expr="joy", **RUN)
    A["beto"].walk(t, t + 0.8, 540, "run")
    A["beto"].at(t + 0.8, 0.2, **dict(REST, x=540, expr="proud"))
    f.effect(t, "speed", 0.9, x=540, y=G - 400, s=1.0)
    f.effect(t + 0.9, "dust", 0.6, x=540, y=G, s=1.0)
    sh(t, m, "praca", cl(540, "beto", 1.3), cl(540, "beto", 1.42), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ROT[0].at(w(3, "garoto"), 0, x=-3000)
    ui(tag(w(3, "rápido"), m, "O MAIS RÁPIDO DA CIDADE"))
    put("beto", m, 540, expr="proud", armL=150, elbL=40, armR=150, elbR=40)
    f.effect(m + 0.1, "sparkle", B1[3] - m, x=540, y=G - 500, s=1.0)
    sh(m, B1[3], "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.72), cast=["beto"])
    ui(tag(w(3, "nunca"), B1[3], "0 CHINELADAS"))
    sfx((t, "whoosh", 0.6), (w(3, "nunca"), "ding", 0.5))

    # ===================================================================== 4. Alfredo, the show-off, has a flip-flop mark even on his forehead (L4)
    t = B0[4]
    m = w(4, 9) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", **HAIR)
    sh(t, m, "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    lab(1, w(4, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[1].at(w(4, "metido"), 0, x=-3000)
    ui(tag(w(4, "metido"), m, "O MAIS METIDO DA ESCOLA"))
    put("alfredo", m, 540, expr="sad")
    P["chin2"].at(m, 0, x=540, y=G - 440 * H["alfredo"], s=0.7, rot=-12, z=900)
    P["chin2"].at(B1[4], 0, x=-3000, z=50)
    sh(m, B1[4], "escola", cl(540, "alfredo", 2.0), cl(540, "alfredo", 2.15), cast=["alfredo"])
    ui(tag(w(4, "testa"), B1[4], "MARCA DE CHINELO NA TESTA"))
    sfx((w(4, "alfredo"), "ui_pop", 0.4), (w(4, "testa"), "laugh_crowd", 0.6))

    # ===================================================================== 5. he's always late: fixing his hair before he shows up (L5)
    t = B0[5]
    m = w(5, 4) - 0.1
    scene(t)
    put("alfredo", t, 360, expr="smug", **HAIR)
    P["mirror"].at(t, 0, x=760, y=G, s=0.9, who="alfredo")
    fidget = [HAIR, dict(armL=165, elbL=110, armR=8), dict(armR=140, elbR=60, armL=40, elbL=-100)]
    for j in range(int((B1[5] - t) / 0.3)):
        A["alfredo"].at(t + 0.3 * j, 0.12, **fidget[j % 3])
    sh(t, m, "bathroom", two(560, z=1.0), two(560, z=1.06), cast=["alfredo"])
    ui(tag(w(5, "demora"), m, "SEMPRE ATRASADO"))
    clock(m, B1[5], 10, 0.5, x=880, y=G - 1250, s=0.7)
    sh(m, B1[5], "bathroom", cl(360, "alfredo", 1.6), cl(360, "alfredo", 1.75), cast=["alfredo"])
    ui(tag(w(5, "cabelo"), B1[5], "ARRUMANDO O CABELO"))
    sfx((t + 0.2, "whoosh", 0.3), (w(5, "cabelo"), "ding", 0.4))

    # ===================================================================== 6. Saturday: ice cream in the square with Bruna, Alfredo's sister (L6)
    t = B0[6]
    m = w(6, 10) - 0.1
    scene(t)
    put("beto", t, 420, expr="happy", hold=EA.sorvete, **HOLD)
    put("bruna", t, 660, expr="happy", flip=-1, hold=EA.sorvete, **HOLD)
    sh(t, m, "praca", two(540, z=1.05), two(540, z=1.12), cast=["beto", "bruna"])
    ui(tag(w(6, "sábado"), m, "SÁBADO NA PRAÇA"))
    put("beto", m, 420, expr="love", hold=EA.sorvete, **HOLD)
    put("bruna", m, 660, expr="love", flip=-1, hold=EA.sorvete, **HOLD)
    f.effect(m + 0.1, "hearts", B1[6] - m, x=540, y=G - 760, s=1.0)
    sh(m, B1[6], "praca", two(540, z=1.25), two(540, z=1.32), cast=["beto", "bruna"])
    lab(2, w(6, "bruna"), "BRUNA", 660, n="bruna")
    ROT[2].at(B1[6], 0, x=-3000)
    ui(tag(w(6, "irmã"), B1[6], "IRMÃ DO ALFREDO"))
    sfx((w(6, "sorvete"), "ui_pop", 0.4), (w(6, "bruna"), "ding", 0.5))

    # ===================================================================== 7. suddenly the whole town heard a shout: "Beto Henrique da Silva!" (L7)
    t = B0[7]
    m = w(7, 9) - 0.1
    scene(t)
    put("beto", t, 420, expr="worried", hold=EA.sorvete, **HOLD)
    put("bruna", t, 660, expr="worried", flip=-1, hold=EA.sorvete, **HOLD)
    A["beto"].at(t + 0.6, 0.3, looky=-1.0, lookx=0.3)
    A["bruna"].at(t + 0.6, 0.3, looky=-1.0, lookx=-0.3)
    sh(t, m, "praca", two(540, z=1.2), two(540, z=1.3), cast=["beto", "bruna"])
    ui(tag(w(7, "grito"), m, "UM GRITO..."))
    put("mae_beto", m, 540, expr="angry", **SHOUT)
    f.shake(m, B1[7] - m, 22)
    bub("bgrito", m + 0.05, B1[7], 540, 520, side=1, s=1.1)
    sh(m, B1[7], "sala_casa", cl(540, "mae_beto", 1.9), cl(540, "mae_beto", 2.3), cast=["mae_beto"])
    sfx((w(7, "grito"), "ui_error", 0.5), (m, "boom", 0.7))

    # ===================================================================== 8. ten seconds, and my house was on the other side of town (L8)
    t = B0[8]
    m = w(8, 2) - 0.1
    scene(t)
    put("beto", t, 540, expr="shock", hold=EA.sorvete, **HOLD)
    clock(t, m, 10, 9.6, x=540, y=G - 1180, s=0.9)
    A["beto"].at(t + 0.1, 0.2, "back", jump=60)
    A["beto"].at(t + 0.35, 0.2, jump=0)
    sh(t, m, "praca", cl(540, "beto", 1.5), cl(540, "beto", 1.65), cast=["beto"])
    ui(pow_(t + 0.05, m, "10 SEGUNDOS!"))
    clock(m, B1[8], 9.6, 8.0, x=860, y=G - 1250, s=0.6)
    sh(m, B1[8], "city", two(540, y=G - 300, z=0.7), two(540, y=G - 300, z=0.75), cast=[])
    ui(tag(w(8, "outro"), B1[8], "A CASA FICA DO OUTRO LADO"))
    sfx((t, "tick", 0.6), (m, "whoosh", 0.4))

    # ===================================================================== 9. I ran like a rocket, jumped the wall, knocked the baker's bread (L9)
    t = B0[9]
    m = w(9, 5) - 0.1
    m2 = w(9, 8) - 0.1
    scene(t)
    put("beto", t, 1100, expr="effort", **RUN)
    A["beto"].walk(t, m, -100, "run")
    f.effect(t, "speed", m - t, x=540, y=G - 400, s=1.0)
    f.effect(t + 0.2, "dust", 0.6, x=800, y=G, s=1.0)
    sh(t, m, "street", two(540, z=0.95), two(540, z=1.0), cast=["beto"])
    ui(pow_(w(9, "foguete"), m, "FOGUETE!"))
    P["wall"].at(m, 0, x=540, y=G, s=1.0, w=360.0, h=300.0)
    put("beto", m, 200, expr="effort", **RUN)
    A["beto"].at(m, (m2 - m) * 0.5, "out", x=540, jump=420)
    A["beto"].at(m + (m2 - m) * 0.5, (m2 - m) * 0.5, x=880, jump=0)
    sh(m, m2, "bairro", two(540, z=0.95), two(540, z=1.0), cast=["beto"])
    ui(tag(w(9, "muro"), m2, "PULEI O MURO"))
    P["wall"].at(m2, 0, x=-3000)
    put("chef", m2, 700, expr="happy", flip=-1, **HOLD)
    P["paog"].at(m2, 0, x=650, y=G - 300, s=1.0, rot=0.0)
    put("beto", m2, 0, expr="effort", **RUN)
    A["beto"].walk(m2, B1[9], 1100, "run")
    bump = w(9, "derrubei")
    P["paog"].at(bump, 0.5, "out", x=900, y=G - 50, rot=200)
    A["chef"].at(bump, 0.15, expr="shock", armL=150, armR=150)
    f.shake(bump, 0.3, 14)
    sh(m2, B1[9], "bakery", two(560, z=1.0), two(560, z=1.06), cast=["chef", "beto"])
    ui(pow_(bump, B1[9], "O PÃO!"))
    sfx((t, "whoosh", 0.7), (m + 0.1, "boing", 0.6), (bump, "thud", 0.7))

    # ===================================================================== 10. five seconds: the bus shut its door right in my face (L10)
    t = B0[10]
    m = w(10, 2) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried", **RUN)
    clock(t, B1[10], 5, 3.3, x=860, y=G - 1250, s=0.7)
    sh(t, m, "street", cl(540, "beto", 1.5), cl(540, "beto", 1.6), cast=["beto"])
    ui(pow_(t + 0.05, m, "5 SEGUNDOS!"))
    P["bus"].at(m, 0, x=560, y=G - 40, s=1.0)
    put("beto", m, 120, expr="effort", **RUN)
    A["beto"].walk(m, w(10, "cara") - 0.1, 300, "run")
    A["beto"].at(w(10, "cara"), 0.15, **dict(REST, expr="dizzy", lean=-14))
    f.effect(w(10, "cara"), "stars", 1.0, x=300, y=G - 560, s=1.0)
    f.shake(w(10, "cara"), 0.3, 14)
    sh(m, B1[10], "street", two(460, z=0.95), two(460, z=1.0), cast=["beto"])
    ui(tag(w(10, "fechou"), B1[10], "O ÔNIBUS FECHOU A PORTA"))
    sfx((t, "tick", 0.6), (w(10, "fechou"), "door_close", 0.7), (w(10, "cara"), "thud", 0.7))

    # ===================================================================== 11. three seconds: up in the sky I could already see the flip-flop coming (L11)
    t = B0[11]
    m = w(11, 2) - 0.1
    scene(t)
    put("beto", t, 540, expr="shock", looky=-1.0)
    clock(t, B1[11], 3, 1.6, x=860, y=G - 1250, s=0.7)
    sh(t, m, "street", cl(540, "beto", 1.5), cl(540, "beto", 1.6), cast=["beto"])
    ui(pow_(t + 0.05, m, "3 SEGUNDOS!"))
    gone("beto", m)
    fly(m, B1[11], 900, G - 1300, 560, G - 700, s=1.2, spin=1440)
    P["chin"].at(m, B1[11] - m, "lin", s=3.0)
    f.effect(m, "speed", B1[11] - m, x=540, y=G - 600, s=1.0)
    sh(m, B1[11], "sky", two(540, y=G - 600, z=1.0), two(540, y=G - 600, z=1.1), cast=[])
    ui(tag(w(11, "chinelo"), B1[11], "O CHINELO TÁ VINDO"))
    sfx((m, "fiiiu", 0.8), (w(11, "direção"), "ui_error", 0.5))

    # ===================================================================== 12. Bruna shouted: "it never gets someone holding hands!" (L12)
    t = B0[12]
    m = w(12, 6) - 0.1
    scene(t)
    put("bruna", t, 540, expr="shock", **SHOUT)
    sh(t, m, "street", cl(540, "bruna", 1.45), cl(540, "bruna", 1.6), cast=["bruna"])
    ui(tag(w(12, "bruna"), m, "A BRUNA GRITOU"))
    put("bruna", m, 660, expr="happy", flip=-1, **POINT)
    put("beto", m, 400, expr="worried")
    bub("bmao", m + 0.05, B1[12], 600, 470, side=-1, s=0.95)
    sh(m, B1[12], "street", two(540, z=1.1), two(540, z=1.16), cast=["beto", "bruna"])
    sfx((t + 0.1, "ui_pop", 0.5), (w(12, "mão"), "ding", 0.6))

    # ===================================================================== 13. I took her hand and we ran together, never letting go (L13)
    t = B0[13]
    m = w(13, 6) - 0.1
    scene(t)
    hands(t, expr="love")
    f.effect(t + 0.1, "hearts", m - t, x=540, y=G - 760, s=1.0)
    sh(t, m, "street", two(540, z=1.25), two(540, z=1.32), cast=["beto", "bruna"])
    ui(tag(w(13, "mão"), m, "DE MÃO DADA"))
    run_pair(m, B1[13], 1100, -200, expr="joy")
    f.effect(m, "speed", B1[13] - m, x=540, y=G - 400, s=1.0)
    sh(m, B1[13], "bairro", two(540, z=0.95), two(540, z=1.0), cast=["beto", "bruna"])
    ui(tag(w(13, "junto"), B1[13], "CORRENDO JUNTOS"))
    sfx((w(13, "segurei"), "ui_pop", 0.5), (m, "whoosh", 0.6))

    # ===================================================================== 14. the flip-flop stopped in the air, did a loop, and didn't know what to do (L14)
    t = B0[14]
    m = w(14, 5) - 0.1
    scene(t)
    fly(t, w(14, "parou"), 1200, G - 900, 540, G - 700, s=2.2, spin=720, e="out")
    P["chin"].at(w(14, "volta"), 0.6, rot=1080)
    sh(t, m, "sky", two(540, y=G - 400, z=1.15), two(540, y=G - 400, z=1.25), cast=[])
    ui(pow_(w(14, "parou"), m, "PAROU!"))
    hands(m, expr="joy", xb=420, xr=620)
    P["chin"].at(m, 0, x=520, y=G - 1050, s=1.4, rot=0.0)
    P["chin"].at(m, B1[14] - m, "lin", rot=-25, x=560)
    f.effect(m + 0.1, "quest", B1[14] - m, x=520, y=G - 1250, s=1.0)
    sh(m, B1[14], "street", two(520, y=G - 150, z=1.0), two(520, y=G - 150, z=1.06), cast=["beto", "bruna"])
    ui(tag(w(14, "saber"), B1[14], "SEM SABER O QUE FAZER"))
    sfx((w(14, "parou"), "ui_scratch", 0.6), (w(14, "volta"), "whoosh", 0.4), (w(14, "fazer"), "ui_question", 0.6))

    # ===================================================================== 15. ashamed, it went home alone, all red (L15)
    t = B0[15]
    m = w(15, 4) - 0.1
    scene(t)
    P["chin"].at(t, 0, x=540, y=G - 700, s=2.4, rot=-10)
    P["chin"].at(t, m - t, "lin", rot=10)
    f.effect(t + 0.1, "sparkle", m - t, x=540, y=G - 760, s=1.0)
    sh(t, m, "sky", two(540, y=G - 340, z=1.25), two(540, y=G - 340, z=1.35), cast=[])
    ui(pow_(w(15, "vergonha"), m, "QUE VERGONHA..."))
    fly(m, B1[15], 500, G - 600, 1300, G - 900, s=1.2, spin=200)
    sh(m, B1[15], "bairro", two(540, y=G - 200, z=0.85), two(540, y=G - 200, z=0.9), cast=[])
    ui(tag(w(15, "sozinho"), B1[15], "VOLTOU SOZINHO"))
    sfx((w(15, "vergonha"), "sad", 0.5), (m, "whoosh", 0.4))

    # ===================================================================== 16. on its way, it met Alfredo, still fixing his hair at the mirror (L16)
    t = B0[16]
    m = w(16, 7) - 0.1
    scene(t)
    fly(t, m, -200, G - 1000, 1300, G - 800, s=1.4, spin=360)
    sh(t, m, "sky", two(540, y=G - 500, z=1.0), two(540, y=G - 500, z=1.05), cast=[])
    ui(tag(w(16, "caminho"), m, "NO CAMINHO..."))
    put("alfredo", m, 360, expr="smug", **HAIR)
    P["mirror"].at(m, 0, x=760, y=G, s=0.9, who="alfredo")
    fidget = [HAIR, dict(armL=165, elbL=110, armR=8), dict(armR=140, elbR=60, armL=40, elbL=-100)]
    for j in range(int((B1[16] - m) / 0.3)):
        A["alfredo"].at(m + 0.3 * j, 0.12, **fidget[j % 3])
    sh(m, B1[16], "bathroom", two(560, z=1.0), two(560, z=1.06), cast=["alfredo"])
    ui(tag(w(16, "espelho"), B1[16], "AINDA ARRUMANDO O CABELO"))
    sfx((t, "fiiiu", 0.5), (w(16, "alfredo"), "ui_question", 0.4))

    # ===================================================================== 17. he got the flip-flop of the day: twice, one for each side of the hair (L17)
    t = B0[17]
    m = w(17, 8) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", **HAIR)
    hit = w(17, "ele")
    fly(t, hit, 1300, G - 900, 620, G - 560 * H["alfredo"], s=1.3, spin=720)
    P["chin"].at(hit, 0.3, "out", x=1100, y=G - 1100, rot=900)
    A["alfredo"].at(hit, 0.1, **dict(REST, expr="dizzy", lean=-12))
    f.effect(hit, "stars", 1.0, x=540, y=G - 620, s=1.0)
    f.shake(hit, 0.3, 16)
    sh(t, m, "bathroom", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.42), cast=["alfredo"])
    ui(pow_(hit, m, "PÁ!"))
    put("alfredo", m, 540, expr="dizzy")
    h1, h2 = w(17, "uma"), w(17, "cada")
    fly(m, h1, -200, G - 700, 470, G - 520 * H["alfredo"], s=1.1, spin=540, key="chin")
    fly(h1, h2, 1300, G - 700, 610, G - 520 * H["alfredo"], s=1.1, spin=540, key="chin2")
    A["alfredo"].at(h1, 0.1, lean=12)
    A["alfredo"].at(h2, 0.1, lean=-12)
    P["chin"].at(h1, 0.3, "out", x=-300, y=G - 1100)
    P["chin2"].at(h2, 0.3, "out", x=1400, y=G - 1100)
    f.shake(h1, 0.25, 12)
    f.shake(h2, 0.25, 12)
    sh(m, B1[17], "bathroom", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.75), cast=["alfredo"])
    ui(pow_(w(17, "duas"), B1[17], "2 VEZES!"))
    sfx((hit, "punch", 0.8), (h1, "punch_light", 0.7), (h2, "punch_light", 0.7), (h2 + 0.2, "laugh_crowd", 0.6))

    # ===================================================================== 18. now, whenever mum calls me, I call Bruna first (L18)
    t = B0[18]
    m = w(18, 9) - 0.1
    scene(t)
    put("mae_beto", t, 540, expr="angry", **SHOUT)
    sh(t, m, "sala_casa", cl(540, "mae_beto", 1.3), cl(540, "mae_beto", 1.42), cast=["mae_beto"])
    ui(tag(w(18, "mãe"), m, "A MÃE CHAMOU"))
    hands(m, expr="love")
    f.effect(m + 0.1, "hearts", B1[18] - m, x=540, y=G - 760, s=1.0)
    sh(m, B1[18], "praca", two(540, z=1.22), two(540, z=1.3), cast=["beto", "bruna"])
    ui(tag(w(18, "bruna"), B1[18], "EU CHAMO A BRUNA PRIMEIRO"))
    sfx((t + 0.1, "ui_error", 0.4), (w(18, "bruna"), "ding", 0.6))

    # ===================================================================== 19. and you: would you make it in 10 seconds? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    clock(t, BLACK, 10, 0.1, x=540, y=G - 1250, s=0.7)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "VOCÊ IA CHEGAR?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="VOCÊ IA CHEGAR EM 10 SEGUNDOS?")))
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
