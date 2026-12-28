"""'Natal Caro', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice caro && python -m toon2d.beto_voice caro      word timings
python -m toon2d.caro --check                                            check_*.jpg
python -m toon2d.caro                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "caro")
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

    bal("babs", "QUE|ABSURDO!")
    bal("bceia", "ESSE ANO NÃO|VAI TER CEIA, FILHO.")
    bal("bobg", "OBRIGADO PELO ARROZ!|PELO FEIJÃO!")
    bal("bperu", "OBRIGADA|PELO PERU!")
    bal("blenta", "ESSA FILA|TÁ LENTA!")
    bal("bvizi", "QUE CARO!")
    RULES = []
    SHOUT = dict(armL=150, elbL=40, armR=150, elbR=40)
    UP = dict(armL=165, elbL=10, armR=165, elbR=10)
    PAN = dict(hold=NA.panetone_mao, **HOLD)
    COINS = dict(hold=NA.moedas_mao, **HOLD)
    SODA = dict(hold=NA.refri_mao, **HOLD)

    def scene(t):
        clear(t)

    def price(k, t, x, y, txt, s=1.0, glow=0.0):
        P["pt%d" % k].at(t, 0, x=x, y=y, s=s, txt=txt, glow=glow, a=1.0)

    def bump(k, t, txt, glow=0.0):
        P["pt%d" % k].at(t, 0, txt=txt, glow=glow, s=1.35)
        P["pt%d" % k].at(t + 0.01, 0.3, "back", s=1.0)

    def crowd(t, names=(("e1", 150), ("e3", 380), ("e5", 700), ("e7", 930)), expr="angry", s=0.9, **kw):
        for n, x in names:
            put(n, t, x, expr=expr, s=s, flip=-1 if x > 540 else 1, **kw)

    def onbox(n, t, x, **kw):
        P["caixa"].at(t, 0, x=x, y=G, s=1.0)
        put(n, t, x, y=G - 125, **kw)

    # ===================================================================== 0. hook: here, at Christmas, prices go up every time someone complains out loud (L0)
    t = B0[0]
    m = w(0, 8) - 0.1
    scene(t)
    put("homem", t, 230, expr="angry", **SHOUT)
    A["homem"].at(t + 0.25, 0.15, shake=1.0)
    P["peru"].at(t, 0, x=820, y=G - 310, s=0.9)
    P["table"].at(t, 0, x=820, y=G, s=1.0)
    price(0, t, 820, G - 640, "R$ 50")
    bump(0, t + 0.4, "R$ 500")
    P["pt0"].at(t + 0.4, 0.6, "out", y=G - 900)
    f.effect(t + 0.4, "speed", 0.7, x=820, y=G - 800, s=1.0)
    f.shake(t + 0.4, 0.35, 16)
    sh(t, m, "supermercado", two(560, z=1.0), two(560, z=1.08), cast=["homem"])
    RULES.append(rule(0.05, B1[0], "RECLAMOU = O PREÇO SOBE"))
    ui(pow_(t + 0.4, m, "SUBIU!"))
    crowd(m, expr="angry", **SHOUT)
    for k, x in enumerate((260, 540, 820)):
        price(k, m, x, G - 900, ("R$ 80", "R$ 120", "R$ 99")[k])
        bump(k, w(0, "reclama") + 0.1 * k, ("R$ 800", "R$ 1.200", "R$ 990")[k])
        P["pt%d" % k].at(w(0, "reclama") + 0.1 * k, 0.5, "out", y=G - 1150)
    sh(m, B1[0], "supermercado", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e7"])
    ui(tag(w(0, "reclama"), B1[0], "RECLAMOU EM VOZ ALTA? SOBE!"))
    sfx((t + 0.25, "ui_error", 0.5), (t + 0.4, "fiiiu", 0.6), (w(0, "reclama"), "rise", 0.6), (w(0, "alta"), "coin", 0.4))

    # ===================================================================== 1. a turkey cost fifty; a lady shouted "outrageous!" and it went to five hundred (L1)
    t = B0[1]
    m = w(1, 5) - 0.1
    scene(t)
    P["peru"].at(t, 0, x=540, y=G - 310, s=1.1)
    P["table"].at(t, 0, x=540, y=G, s=1.0)
    price(0, t, 560, G - 650, "R$ 50", s=1.2)
    f.effect(t + 0.2, "sparkle", m - t, x=540, y=G - 420, s=0.9)
    sh(t, m, "supermercado", two(540, y=G - 150, z=1.2), two(540, y=G - 150, z=1.28), cast=[])
    ui(tag(w(1, "peru"), m, "O PERU: R$ 50"))
    put("senhora", m, 230, expr="angry", **SHOUT)
    A["senhora"].at(m + 0.3, 0.15, shake=1.0)
    P["peru"].at(m, 0, x=830, y=G - 310, s=0.9)
    P["table"].at(m, 0, x=830, y=G, s=1.0)
    price(0, m, 830, G - 640, "R$ 50")
    bub("babs", w(1, 8) - 0.05, B1[1], 300, 520, side=1, s=1.0)
    bump(0, w(1, "quinhentos"), "R$ 500")
    P["pt0"].at(w(1, "quinhentos"), 0.4, "out", y=G - 820)
    f.effect(w(1, "quinhentos"), "zap", 0.7, x=830, y=G - 760, s=1.0)
    f.shake(w(1, "quinhentos"), 0.3, 14)
    sh(m, B1[1], "supermercado", two(560, z=1.05), two(560, z=1.12), cast=["senhora"])
    sfx((t + 0.1, "ding", 0.4), (w(1, 8), "ui_error", 0.6), (w(1, "quinhentos"), "fiiiu", 0.6))

    # ===================================================================== 2. my neighbour complained about the panettone; now one costs like a bicycle (L2)
    t = B0[2]
    m = w(2, 8) - 0.1
    scene(t)
    put("empresario", t, 540, expr="angry", **PAN)
    A["empresario"].at(w(2, "reclamou"), 0.15, shake=1.0, **dict(PAN, armL=150, elbL=40))
    bub("bvizi", w(2, "reclamou"), m, 540, 560, side=1, s=0.9)
    sh(t, m, "bairro", cl(540, "empresario", 1.35), cl(540, "empresario", 1.48), cast=["empresario"])
    lab(0, w(2, "vizinho"), "O VIZINHO", 540, n="empresario")
    ROT[0].at(w(2, "reclamou"), 0, x=-3000)
    gone("empresario", m)
    P["pan"].at(m, 0, x=300, y=G - 40, s=1.1)
    P["bici"].at(m, 0, x=790, y=G - 40, s=1.0)
    price(0, m, 300, G - 450, "R$ 3.000")
    price(1, m, 790, G - 450, "R$ 3.000")
    f.effect(w(2, "igual"), "zap", 0.6, x=540, y=G - 300, s=0.8)
    sh(m, B1[2], "supermercado", two(540, y=G - 150, z=1.1), two(540, y=G - 150, z=1.18), cast=[])
    ui(pow_(w(2, "igual"), B1[2], "PANETONE = BICICLETA"))
    sfx((w(2, "reclamou"), "ui_error", 0.5), (m, "rise", 0.5), (w(2, "bicicleta"), "ding", 0.6))

    # ===================================================================== 3. Alfredo, the show-off, complained about soda; now nobody can buy even a glass (L3)
    t = B0[3]
    m = w(3, 9) - 0.1
    m2 = w(3, 12) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", armR=165, elbR=110)
    sh(t, m, "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.42), cast=["alfredo"])
    lab(1, w(3, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[1].at(w(3, "garoto"), 0, x=-3000)
    ui(tag(w(3, "metido"), m, "O MAIS METIDO DA ESCOLA"))
    put("alfredo", m, 540, expr="angry", **dict(SODA, armL=150, elbL=40))
    A["alfredo"].at(m + 0.15, 0.15, shake=1.0)
    sh(m, m2, "supermercado", cl(540, "alfredo", 1.45), cl(540, "alfredo", 1.6), cast=["alfredo"])
    ui(tag(m + 0.05, m2, "RECLAMOU DO REFRIGERANTE"))
    gone("alfredo", m2)
    P["copo"].at(m2, 0, x=540, y=G - 40, s=1.3)
    price(0, m2, 560, G - 560, "R$ 200")
    crowd(m2, names=(("e1", 170), ("e5", 910)), expr="sad")
    sh(m2, B1[3], "supermercado", two(540, z=1.0), two(540, z=1.06), cast=["e1", "e5"])
    ui(tag(w(3, "ninguém"), B1[3], "NINGUÉM COMPRA NEM UM COPO"))
    sfx((m + 0.15, "ui_error", 0.5), (m2, "rise", 0.5), (w(3, "copo"), "crickets", 0.5))

    # ===================================================================== 4. I'm Beto; this year at home money was barely enough for anything (L4)
    t = B0[4]
    m = w(4, 4) - 0.1
    scene(t)
    put("beto", t, 540, expr="smile")
    A["beto"].at(t + 0.2, 0.2, armR=150, elbR=60)
    A["beto"].at(t + 0.7, 0.2, armR=8, elbR=10)
    sh(t, m, "sala_casa", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    lab(2, w(4, "beto"), "BETO", 540)
    ROT[2].at(m, 0, x=-3000)
    put("beto", m, 540, expr="sad", **COINS)
    f.effect(w(4, "nada"), "puf", 0.6, x=800, y=G - 250, s=0.4)
    sh(m, B1[4], "sala_casa", cl(540, "beto", 1.5), cl(540, "beto", 1.65), cast=["beto"])
    ui(tag(w(4, "dinheiro"), B1[4], "O DINHEIRO NÃO DAVA"))
    sfx((w(4, "beto"), "ui_pop", 0.4), (w(4, "nada"), "sad", 0.5))

    # ===================================================================== 5. mom counted the coins on the table three times to see if there was enough for supper (L5)
    t = B0[5]
    m = w(5, 8) - 0.1
    scene(t)
    put("mae_beto", t, 400, expr="worried", armR=60, elbR=60)
    P["table"].at(t, 0, x=700, y=G, s=1.0)
    P["moe"].at(t, 0, x=720, y=G - 335, s=1.0, n=7.0)
    sh(t, m, "kitchen", two(560, z=1.08), two(560, z=1.15), cast=["mae_beto"])
    lab(0, w(5, "mãe"), "MÃE", 400, n="mae_beto")
    ROT[0].at(m, 0, x=-3000)
    put("mae_beto", m, 400, expr="worried", armR=60, elbR=60)
    for j in range(3):
        A["mae_beto"].at(m + 0.25 + 0.45 * j, 0.15, nod=12, armR=75)
        A["mae_beto"].at(m + 0.45 + 0.45 * j, 0.15, nod=0, armR=60)
    f.effect(w(5, "ceia"), "quest", B1[5] - w(5, "ceia"), x=420, y=G - 900, s=0.8)
    sh(m, B1[5], "kitchen", two(560, z=1.25), two(560, z=1.32), cast=["mae_beto"])
    ui(tag(w(5, "três"), w(5, "ceia"), "1... 2... 3 VEZES"))
    ui(tag(w(5, "ceia"), B1[5], "DÁ PRA CEIA?"))
    sfx((m + 0.25, "coin", 0.4), (m + 0.7, "coin", 0.4), (m + 1.15, "coin", 0.4), (w(5, "ceia"), "ui_question", 0.5))

    # ===================================================================== 6. on the 24th we went to the market; everyone had a grumpy face (L6)
    t = B0[6]
    m = w(6, 10) - 0.1
    scene(t)
    put("mae_beto", t, -40, expr="worried")
    put("beto", t, 260, expr="neutral")
    A["mae_beto"].walk(t + 0.1, m - 0.2, 400)
    A["beto"].walk(t + 0.1, m - 0.2, 720)
    sh(t, m, "mercado_rua", two(540, z=1.0), two(540, z=1.06), cast=["mae_beto", "beto"])
    ui(pow_(w(6, "vinte"), m, "24 DE DEZEMBRO"))
    crowd(m, expr="angry", armL=40, elbL=-110, armR=40, elbR=-110)
    sh(m, B1[6], "supermercado", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e7"])
    ui(tag(w(6, "cara"), B1[6], "TODO MUNDO DE CARA FEIA"))
    sfx((t + 0.1, "bird", 0.3), (m, "ui_scratch", 0.5))

    # ===================================================================== 7. a man saw the price of rice and opened his mouth to complain; I covered it with a panettone (L7)
    t = B0[7]
    m = w(7, 13) - 0.1
    scene(t)
    put("e3", t, 380, expr="neutral")
    price(0, t, 760, G - 640, "ARROZ R$ 30")
    A["e3"].at(w(7, "abriu"), 0.2, expr="angry", **SHOUT)
    f.effect(w(7, "abriu"), "zap", 0.5, x=380, y=G - 500, s=0.6)
    sh(t, m, "supermercado", two(560, z=1.1), two(560, z=1.18), cast=["e3"])
    ui(tag(w(7, "olhou"), m, "IA RECLAMAR..."))
    hy = G - 410 * H["e3"]
    put("e3", m, 720, expr="shock", flip=-1, **SHOUT)
    put("beto", m, 120, expr="effort", **PAN)
    A["beto"].at(m + 0.05, 0.3, "out", x=430, lean=15, armR=90, elbR=0)
    A["beto"].at(w(7, "tapei") + 0.2, 0, hold=None)
    P["pan"].at(w(7, "tapei") + 0.2, 0, x=715, y=hy + 75, s=0.55, z=900)
    f.effect(w(7, "tapei") + 0.2, "burst", 0.5, x=715, y=hy, s=0.8)
    f.shake(w(7, "tapei") + 0.2, 0.25, 12)
    sh(m, B1[7], "supermercado", two(520, z=1.15), two(520, z=1.22), cast=["e3", "beto"])
    ui(pow_(w(7, "tapei") + 0.2, B1[7], "TAPOU!"))
    sfx((w(7, "abriu"), "ui_error", 0.5), (m + 0.05, "whoosh", 0.5), (w(7, "tapei") + 0.2, "hit_soft", 0.7))

    # ===================================================================== 8. too late: the whole market complained and prices shot up like rockets (L8)
    t = B0[8]
    m = w(8, 7) - 0.1
    scene(t)
    crowd(t, expr="angry", **SHOUT)
    for k, (n, x) in enumerate((("e1", 150), ("e3", 380), ("e5", 700), ("e7", 930))):
        A[n].at(t + 0.3 + 0.1 * k, 0.15, shake=1.0)
    f.shake(t + 0.5, 0.6, 14)
    sh(t, m, "supermercado", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e7"])
    ui(pow_(w(8, "inteiro"), m, "O MERCADO INTEIRO!"))
    for k, x in enumerate((260, 540, 820)):
        price(k, m, x, G - 300 - 60 * k, ("PERU", "ARROZ", "PÃO")[k])
        bump(k, m + 0.1, ("R$ 900", "R$ 90", "R$ 40")[k])
        P["pt%d" % k].at(m + 0.2 + 0.15 * k, 1.2, "lin", y=G - 1700)
        f.effect(m + 0.2 + 0.15 * k, "speed", 1.0, x=x, y=G - 700, s=0.9)
    sh(m, B1[8], "supermercado", two(540, y=G - 300, z=1.0), two(540, y=G - 300, z=1.05), cast=[])
    ui(tag(w(8, "foguete"), B1[8], "IGUAL FOGUETE!"))
    sfx((t + 0.3, "roar", 0.5), (m + 0.2, "fiiiu", 0.6), (m + 0.5, "fiiiu", 0.5))

    # ===================================================================== 9. the turkey hit a thousand; mom put the coins away: "no supper this year, son" (L9)
    t = B0[9]
    m = w(9, 6) - 0.1
    scene(t)
    P["peru"].at(t, 0, x=540, y=G - 310, s=1.1)
    P["table"].at(t, 0, x=540, y=G, s=1.0)
    price(0, t, 560, G - 650, "R$ 900", s=1.2)
    P["pt0"].at(w(9, "mil"), 0, txt="R$ 1.000", s=1.6)
    P["pt0"].at(w(9, "mil") + 0.01, 0.3, "back", s=1.2)
    f.effect(w(9, "mil"), "zap", 0.7, x=560, y=G - 650, s=1.1)
    f.shake(w(9, "mil"), 0.3, 14)
    sh(t, m, "supermercado", two(540, y=G - 150, z=1.2), two(540, y=G - 150, z=1.28), cast=[])
    ui(pow_(w(9, "mil"), m, "MIL REAIS!"))
    scene(m)
    put("mae_beto", m, 620, expr="sad", flip=-1, **COINS)
    put("beto", m, 360, expr="sad")
    A["mae_beto"].at(w(9, "guardou"), 0.3, hold=None, armR=8, elbR=10)
    bub("bceia", w(9, 13), B1[9], 620, 500, side=-1, s=1.0)
    A["beto"].at(w(9, "ceia"), 0.3, expr="cry")
    sh(m, B1[9], "supermercado", two(500, z=1.2), two(500, z=1.28), cast=["mae_beto", "beto"])
    sfx((w(9, "mil"), "boom", 0.5), (w(9, "guardou"), "coin", 0.4), (w(9, "ceia"), "sad", 0.6))

    # ===================================================================== 10. I thought: if complaining makes prices go up, what if someone says thanks? (L10)
    t = B0[10]
    m = w(10, 9) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried", armR=150, elbR=150)
    f.effect(t + 0.2, "quest", m - t, x=540, y=G - 900, s=0.8)
    sh(t, m, "supermercado", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(w(10, "reclamar"), m, "RECLAMAR = SOBE"))
    put("beto", m, 540, expr="joy", **POINT)
    f.effect(m + 0.1, "sparkle", B1[10] - m, x=540, y=G - 900, s=1.1)
    sh(m, B1[10], "supermercado", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    ui(pow_(w(10, "agradecer"), B1[10], "E SE ALGUÉM AGRADECER?"))
    sfx((t + 0.2, "ui_question", 0.5), (m + 0.1, "ding", 0.6))

    # ===================================================================== 11. I climbed on a milk crate and shouted "thanks for the rice! thanks for the beans!" (L11)
    t = B0[11]
    m = w(11, 8) - 0.1
    scene(t)
    P["caixa"].at(t, 0, x=540, y=G, s=1.0)
    put("beto", t, 300, expr="effort")
    A["beto"].at(t + 0.15, 0.35, "back", x=540, y=G - 125, jump=0)
    f.effect(t + 0.5, "dust", 0.5, x=540, y=G - 130, s=0.8)
    sh(t, m, "supermercado", two(540, y=G - 100, z=1.1), two(540, y=G - 100, z=1.18), cast=["beto"])
    ui(tag(w(11, "caixa"), m, "NUMA CAIXA DE LEITE"))
    onbox("beto", m, 540, expr="joy", **UP)
    bub("bobg", m + 0.05, B1[11], 540, 460, side=1, s=1.0)
    A["beto"].at(w(11, 11), 0.2, "back", jump=30)
    A["beto"].at(w(11, 11) + 0.25, 0.2, jump=0)
    sh(m, B1[11], "supermercado", cl(540, "beto", 1.45, y=G - 125), cl(540, "beto", 1.6, y=G - 125), cast=["beto"])
    sfx((t + 0.5, "thud", 0.4), (m + 0.05, "ui_confirm", 0.6))

    # ===================================================================== 12. the rice price dropped right away; the whole line froze (L12)
    t = B0[12]
    m = w(12, 7) - 0.1
    scene(t)
    price(0, t, 540, G - 700, "ARROZ R$ 30", s=1.3)
    P["pt0"].at(w(12, "caiu"), 0, txt="ARROZ R$ 3", glow=1.0)
    P["pt0"].at(w(12, "caiu"), 0.4, "back", y=G - 450)
    f.effect(w(12, "caiu"), "sparkle", 0.8, x=540, y=G - 450, s=1.1)
    sh(t, m, "supermercado", two(540, y=G - 250, z=1.2), two(540, y=G - 250, z=1.28), cast=[])
    ui(pow_(w(12, "caiu"), m, "CAIU!"))
    crowd(m, expr="shock", s=0.9)
    sh(m, B1[12], "supermercado", two(540, z=0.95), two(540, z=0.97), cast=["e1", "e3", "e5", "e7"])
    ui(tag(w(12, "parou"), B1[12], "A FILA INTEIRA PAROU"))
    sfx((w(12, "caiu"), "fiiiu_down", 0.6), (w(12, "caiu") + 0.4, "coin", 0.5), (m, "crickets", 0.5))

    # ===================================================================== 13. then Bruna, Alfredo's sister, climbed next to me: "thanks for the turkey!" (L13)
    t = B0[13]
    m = w(13, 7) - 0.1
    scene(t)
    put("bruna", t, 540, expr="smile")
    sh(t, m, "supermercado", cl(540, "bruna", 1.35), cl(540, "bruna", 1.48), cast=["bruna"])
    lab(1, w(13, "bruna"), "BRUNA", 540, n="bruna")
    ROT[1].at(w(13, "irmã"), 0, x=-3000)
    ui(tag(w(13, "irmã"), m, "A IRMÃ DO ALFREDO"))
    P["caixa"].at(m, 0, x=540, y=G, s=1.6)
    put("beto", m, 400, y=G - 205, expr="joy", **UP)
    put("bruna", m, 860, expr="happy", flip=-1)
    A["bruna"].at(m + 0.1, 0.35, "back", x=680, y=G - 205)
    A["bruna"].at(w(13, 13) - 0.1, 0.2, expr="joy", **UP)
    bub("bperu", w(13, 13), B1[13], 680, 480, side=-1, s=1.0)
    f.effect(w(13, 13), "hearts", B1[13] - w(13, 13), x=540, y=G - 900, s=0.9)
    sh(m, B1[13], "supermercado", two(540, y=G - 200, z=1.2), two(540, y=G - 200, z=1.28), cast=["beto", "bruna"])
    sfx((m + 0.1, "boing", 0.4), (w(13, 13), "ui_confirm", 0.6))

    # ===================================================================== 14. and the whole market started thanking: for the bread, the farofa, even the plastic bag (L14)
    t = B0[14]
    m = w(14, 7) - 0.1
    scene(t)
    crowd(t, expr="joy", **UP)
    for k, (n, x) in enumerate((("e1", 150), ("e3", 380), ("e5", 700), ("e7", 930))):
        A[n].at(t + 0.3 + 0.1 * k, 0.2, "back", jump=50)
        A[n].at(t + 0.55 + 0.1 * k, 0.2, jump=0)
    f.effect(t + 0.3, "hearts", m - t, x=540, y=G - 800, s=1.3)
    sh(t, m, "supermercado", two(540, z=0.95), two(540, z=1.0), cast=["e1", "e3", "e5", "e7"])
    ui(pow_(w(14, "agradecer"), m, "OBRIGADO!"))
    for k, x in enumerate((260, 540, 820)):
        price(k, m, x, G - 1150 + 60 * k, ("PÃO", "FAROFA", "SACOLINHA")[k])
        bump(k, w(14, ("pão", "farofa", "sacolinha")[k]), ("PÃO R$ 0,50", "FAROFA R$ 1", "SACOLA R$ 0")[k], glow=1.0)
        P["pt%d" % k].at(w(14, ("pão", "farofa", "sacolinha")[k]), 0.5, "back", y=G - 600 + 60 * k)
    sh(m, B1[14], "supermercado", two(540, y=G - 500, z=1.0), two(540, y=G - 500, z=1.05), cast=[])
    sfx((t + 0.3, "applause", 0.6), (w(14, "pão"), "fiiiu_down", 0.5), (w(14, "farofa"), "fiiiu_down", 0.5), (w(14, "sacolinha"), "coin", 0.5))

    # ===================================================================== 15. prices crashed: the turkey went back to fifty, then ten, then one real (L15)
    t = B0[15]
    m = w(15, 3) - 0.1
    scene(t)
    for k, x in enumerate((260, 540, 820)):
        price(k, t, x, G - 1300, ("R$ 900", "R$ 90", "R$ 40")[k])
        P["pt%d" % k].at(t + 0.1 + 0.1 * k, 0.6, "back", y=G - 500)
        f.effect(t + 0.6 + 0.1 * k, "dust", 0.5, x=x, y=G - 450, s=0.7)
    sh(t, m, "supermercado", two(540, y=G - 400, z=1.0), two(540, y=G - 400, z=1.05), cast=[])
    ui(pow_(t + 0.2, m, "DESPENCARAM!"))
    P["peru"].at(m, 0, x=540, y=G - 310, s=1.1)
    P["table"].at(m, 0, x=540, y=G, s=1.0)
    price(0, m, 560, G - 650, "R$ 1.000", s=1.2)
    price(1, m, -3000, G, "")
    price(2, m, -3000, G, "")
    for word, txt in (("cinquenta", "R$ 50"), ("dez", "R$ 10"), ("real", "R$ 1")):
        P["pt0"].at(w(15, word), 0, txt=txt, s=1.5, glow=1.0 if word == "real" else 0.0)
        P["pt0"].at(w(15, word) + 0.01, 0.3, "back", s=1.2)
        f.effect(w(15, word), "sparkle", 0.6, x=560, y=G - 650, s=0.9)
    P["peru"].at(w(15, "real"), 0.3, glow=1.0)
    sh(m, B1[15], "supermercado", two(540, y=G - 150, z=1.2), two(540, y=G - 150, z=1.28), cast=[])
    ui(tag(w(15, "real"), B1[15], "UM REAL!"))
    sfx((t + 0.1, "fiiiu_down", 0.6), (w(15, "cinquenta"), "coin", 0.5), (w(15, "dez"), "coin", 0.5), (w(15, "real"), "ding", 0.7))

    # ===================================================================== 16. mom bought the whole supper with the coins, and there was change left (L16)
    t = B0[16]
    m = w(16, 10) - 0.1
    scene(t)
    put("mae_beto", t, 330, expr="joy", **UP)
    P["carr"].at(t, 0, x=730, y=G, s=1.0, full=1.0)
    A["mae_beto"].at(t + 0.3, 0.2, "back", jump=45)
    A["mae_beto"].at(t + 0.55, 0.2, jump=0)
    f.effect(t + 0.2, "sparkle", m - t, x=730, y=G - 400, s=1.0)
    sh(t, m, "supermercado", two(540, z=1.05), two(540, z=1.12), cast=["mae_beto"])
    ui(tag(w(16, "inteira"), m, "A CEIA INTEIRA"))
    put("mae_beto", m, 640, expr="happy", flip=-1, **COINS)
    put("beto", m, 380, expr="joy", **HOLD)
    A["mae_beto"].at(m + 0.3, 0.3, armR=70, elbR=20)
    f.effect(w(16, "troco"), "stars", 0.8, x=520, y=G - 450, s=0.7)
    sh(m, B1[16], "supermercado", two(510, z=1.25), two(510, z=1.32), cast=["mae_beto", "beto"])
    ui(pow_(w(16, "troco"), B1[16], "E SOBROU TROCO!"))
    sfx((t + 0.3, "applause", 0.4), (w(16, "troco"), "coin", 0.7))

    # ===================================================================== 17. only Alfredo complained the line was slow; his soda cost a house (L17)
    t = B0[17]
    m = w(17, 9) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="angry", **dict(SODA, armL=150, elbL=40))
    A["alfredo"].at(t + 0.4, 0.15, shake=1.0)
    bub("blenta", t + 0.3, m, 540, 520, side=1, s=1.0)
    sh(t, m, "supermercado", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    put("alfredo", m, 360, expr="shock", armL=150, elbL=150, armR=150, elbR=150)
    P["copo"].at(m, 0, x=760, y=G - 40, s=1.1)
    price(0, m, 780, G - 520, "R$ 2 MILHÕES")
    f.effect(w(17, "casa"), "zap", 0.7, x=780, y=G - 520, s=1.0)
    f.shake(w(17, "casa"), 0.4, 16)
    sh(m, B1[17], "supermercado", two(560, z=1.08), two(560, z=1.15), cast=["alfredo"])
    ui(pow_(w(17, "casa"), B1[17], "CUSTOU UMA CASA!"))
    sfx((t + 0.4, "ui_error", 0.5), (w(17, "casa"), "fiiiu", 0.6), (w(17, "casa") + 0.3, "laugh_crowd", 0.6))

    # ===================================================================== 18. that night our table was full, and Bruna came for dessert with us (L18)
    t = B0[18]
    m = w(18, 7) - 0.1
    scene(t)
    P["arv"].at(t, 0, x=130, y=G, s=0.7, lit=1.0)
    P["arv"].at(t, END - t, "lin", ph=(END - t) * 2)
    P["mesa2"].at(t, 0, x=600, y=G, s=0.72, full=2.0)
    P["mesa2"].at(t, B1[18] - t, "lin", ph=(B1[18] - t) * 2)
    put("mae_beto", t, 290, expr="joy", z=300)
    put("pai", t, 910, expr="joy", flip=-1, z=300)
    f.effect(t + 0.2, "sparkle", m - t, x=600, y=G - 400, s=1.1)
    sh(t, m, "sala_casa", two(540, z=0.95), two(540, z=1.0), cast=["mae_beto", "pai"])
    ui(tag(w(18, "cheia"), m, "A MESA FICOU CHEIA"))
    P["mesa2"].at(m, 0, x=-3000)
    gone("mae_beto", m)
    gone("pai", m)
    P["arv"].at(m, 0, x=540, y=G - 20, s=0.7)
    put("beto", m, 300, expr="love")
    put("bruna", m, 790, expr="happy", flip=-1, **PAN)
    f.effect(m + 0.1, "hearts", B1[18] - m, x=540, y=G - 800, s=1.0)
    P["neve"].at(m, 0, x=540, y=G + 300, s=1.0, ph=0.0)
    P["neve"].at(m, B1[18] - m, "lin", ph=B1[18] - m)
    sh(m, B1[18], "sala_casa", two(540, z=1.2), two(540, z=1.28), cast=["beto", "bruna"])
    ui(tag(w(18, "sobremesa"), B1[18], "SOBREMESA COM A GENTE"))
    sfx((t + 0.1, "sparkle", 0.5), (m + 0.1, "ding", 0.6))

    # ===================================================================== 19. and you: would you thank or complain? comment! (L19)
    t = B0[19]
    scene(t)
    P["arv"].at(t, 0, x=540, y=G - 20, s=0.75, lit=1.0)
    P["arv"].at(t, END - t, "lin", ph=(END - t) * 2)
    put("beto", t, 280, expr="joy", **POINT)
    put("bruna", t, 800, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "sala_casa", two(540, z=1.0), push(two(540, z=1.0), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "AGRADECER OU RECLAMAR?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="AGRADECER OU RECLAMAR?")))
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
