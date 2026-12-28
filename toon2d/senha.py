"""'Senha', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice senha && python -m toon2d.beto_voice senha      word timings
python -m toon2d.senha --check                                            check_*.jpg
python -m toon2d.senha                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "senha")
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

    bal("bgosta", "BETO, VOCÊ GOSTA|DA MINHA IRMÃ?!")
    RULES = []
    PHONE = dict(hold=BZ.celular, armR=120, elbR=20)
    SHOUT = dict(armL=150, elbL=40, armR=150, elbR=40)
    SIT = dict(legL=80, legR=80, y=G - 40)

    def scene(t):
        clear(t)

    def screen(t, x, y, s=1.0, txt="", st=0.0):
        P["senha"].at(t, 0, x=x, y=y, s=s, txt=txt, st=st, a=1.0)

    def typing(t0, word, x, y, s=1.0, dt=0.12, st_end=0.0):
        """Letters appear one by one from t0; the screen ends in state st_end."""
        screen(t0, x, y, s, "")
        for k in range(1, len(word) + 1):
            P["senha"].at(t0 + dt * k, 0, txt=word[:k])
        P["senha"].at(t0 + dt * len(word) + 0.1, 0, st=st_end)

    def noscreen(t):
        P["senha"].at(t, 0, x=-3000)

    # ===================================================================== 0. hook: everyone's phone password is the name of their crush (L0)
    t = B0[0]
    m = w(0, 9) - 0.1
    scene(t)
    put("e4", t, 360, expr="love", **PHONE)
    typing(t + 0.2, "LUCAS", 760, G - 760, s=0.85, dt=0.14, st_end=2.0)
    f.effect(t + 1.2, "hearts", m - t - 1.2, x=360, y=G - 700, s=0.9)
    sh(t, m, "praca", two(560, y=G - 120, z=1.0), two(560, y=G - 120, z=1.06), cast=["e4"])
    RULES.append(rule(0.05, B1[0], "SENHA = NOME DO CRUSH"))
    noscreen(m)
    for n, x, wd in (("e2", 200, "ANA"), ("e3", 540, "JOÃO"), ("e5", 880, "LIA")):
        put(n, m, x, expr="love", **PHONE)
    f.effect(m + 0.1, "hearts", B1[0] - m, x=540, y=G - 700, s=1.1)
    sh(m, B1[0], "praca", two(540, z=0.95), two(540, z=1.0), cast=["e2", "e3", "e5"])
    ui(pow_(w(0, "crush"), B1[0], "SENHA: O CRUSH!"))
    sfx((t + 0.3, "beep", 0.4), (t + 1.0, "ui_confirm", 0.6), (w(0, "crush"), "ding", 0.6))

    # ===================================================================== 1. you can't change it: change crush and the password changes by itself (L1)
    t = B0[1]
    m = w(1, 5) - 0.1
    scene(t)
    put("e3", t, 380, expr="worried", **PHONE)
    screen(t, 760, G - 760, 0.85, "JOÃO", 0.0)
    P["senha"].at(t + 0.9, 0, st=1.0)
    A["e3"].at(t + 0.9, 0.2, expr="angry")
    sh(t, m, "praca", two(560, y=G - 120, z=1.0), two(560, y=G - 120, z=1.06), cast=["e3"])
    ui(tag(t + 0.1, m, "NÃO DÁ PRA TROCAR"))
    put("e3", m, 380, expr="love", **PHONE)
    screen(m, 760, G - 760, 0.85, "JOÃO", 0.0)
    swapt = w(1, 12)
    P["senha"].at(swapt, 0, txt="")
    for k, ch_ in enumerate("PEDRO"):
        P["senha"].at(swapt + 0.1 * (k + 1), 0, txt="PEDRO"[:k + 1])
    f.effect(swapt, "sparkle", 0.8, x=760, y=G - 760, s=1.0)
    sh(m, B1[1], "praca", two(560, y=G - 120, z=1.05), two(560, y=G - 120, z=1.12), cast=["e3"])
    ui(tag(w(1, "sozinha"), B1[1], "A SENHA MUDA SOZINHA"))
    sfx((t + 0.9, "ui_error", 0.6), (swapt, "zap", 0.5))

    # ===================================================================== 2. the baker left his phone open: password "Professora Márcia"; the town knew in 5 min (L2)
    t = B0[2]
    m = w(2, 8) - 0.1
    m2 = w(2, 13) - 0.1
    scene(t)
    put("chef", t, 380, expr="happy", hold=PB.pao, **HOLD)
    P["celu"].at(t, 0, x=730, y=G - 330, s=1.3, rot=-10, kind=0.0)
    P["table"].at(t, 0, x=760, y=G, s=1.0)
    sh(t, m, "bakery", two(560, z=1.05), two(560, z=1.12), cast=["chef"])
    ui(tag(w(2, "esqueceu"), m, "O CELULAR DO PADEIRO"))
    P["celu"].at(m, 0, x=-3000)
    P["table"].at(m, 0, x=-3000)
    screen(m, 540, G - 520, 1.15, "PROFESSORA MÁRCIA", 2.0)
    sh(m, m2, "bakery", two(540, y=G - 160, z=1.0), two(540, y=G - 160, z=1.06), cast=[])
    gone("chef", m)
    ui(tag(w(2, "senha"), m2, "A SENHA ERA..."))
    noscreen(m2)
    for n, x in (("e1", 160), ("e6", 400), ("e7", 680), ("e8", 920)):
        put(n, m2, x, expr="joy", flip=-1 if x > 540 else 1, **PHONE)
    f.effect(m2 + 0.1, "zap", 0.5, x=540, y=G - 600, s=1.2)
    sh(m2, B1[2], "praca", two(540, z=0.9), two(540, z=0.96), cast=["e1", "e6", "e7", "e8"])
    ui(pow_(w(2, "cinco"), B1[2], "EM 5 MINUTOS!"))
    sfx((w(2, "senha"), "ui_confirm", 0.6), (m2, "laugh_crowd", 0.6))

    # ===================================================================== 3. now she buys bread there three times a day, always leaving with a smile (L3)
    t = B0[3]
    m = w(3, 9) - 0.1
    scene(t)
    put("professora", t, 380, expr="love", hold=PB.pao, **HOLD)
    put("chef", t, 720, expr="love", flip=-1)
    f.effect(t + 0.2, "hearts", m - t, x=550, y=G - 760, s=1.0)
    sh(t, m, "bakery", two(550, z=1.1), two(550, z=1.17), cast=["professora", "chef"])
    lab(0, w(3, "ela"), "PROFESSORA MÁRCIA", 380, n="professora")
    ROT[0].at(m, 0, x=-3000)
    ui(tag(w(3, "três"), m, "3 VEZES POR DIA"))
    put("professora", m, 540, expr="love", hold=PB.pao, **HOLD)
    f.effect(m + 0.1, "sparkle", B1[3] - m, x=540, y=G - 500, s=1.0)
    sh(m, B1[3], "bakery", cl(540, "professora", 1.4), cl(540, "professora", 1.55), cast=["professora"])
    ui(tag(w(3, "quentinho"), B1[3], "O PÃO MAIS QUENTINHO"))
    sfx((w(3, "três"), "ding", 0.5), (w(3, "sorrindo"), "ui_pop", 0.4))

    # ===================================================================== 4. I'm Beto; nobody ever touched my phone; I sleep with it under my pillow (L4)
    t = B0[4]
    m = w(4, 11) - 0.1
    scene(t)
    put("beto", t, 540, expr="smug", **PHONE)
    sh(t, m, "quarto", cl(540, "beto", 1.35), cl(540, "beto", 1.48), cast=["beto"])
    lab(0, w(4, "beto"), "BETO", 540)
    ROT[0].at(w(4, "ninguém"), 0, x=-3000)
    ui(tag(w(4, "ninguém"), m, "NINGUÉM TOCA NO MEU CELULAR"))
    P["bed"].at(m, 0, x=540, y=G, s=1.0)
    put("beto", m, 860, z=400, **LIE)
    A["beto"].at(m, 0, expr="smug", y=G - 150)
    zzz(m + 0.2, B1[4], 420, G - 560)
    P["celu"].at(m, 0, x=330, y=G - 250, s=0.9, rot=80)
    sh(m, B1[4], "quarto", two(540, y=G - 100, z=1.05), two(540, y=G - 100, z=1.12), cast=["beto"])
    ui(tag(w(4, "travesseiro"), B1[4], "EMBAIXO DO TRAVESSEIRO"))
    sfx((w(4, "ninguém"), "ui_error", 0.4), (m + 0.3, "laugh_crowd", 0.4))

    # ===================================================================== 5. because my password is Bruna, Alfredo's sister (L5)
    t = B0[5]
    m = w(5, 6) - 0.1
    scene(t)
    put("beto", t, 320, expr="love", **PHONE)
    typing(t + 0.2, "BRUNA", 760, G - 760, s=0.85, dt=0.13, st_end=2.0)
    f.effect(t + 1.0, "hearts", m - t - 1.0, x=320, y=G - 700, s=0.9)
    sh(t, m, "quarto", two(560, y=G - 120, z=1.0), two(560, y=G - 120, z=1.06), cast=["beto"])
    noscreen(m)
    put("bruna", m, 540, expr="happy")
    sh(m, B1[5], "praca", cl(540, "bruna", 1.4), cl(540, "bruna", 1.52), cast=["bruna"])
    lab(1, m + 0.05, "BRUNA", 540, n="bruna")
    ROT[1].at(B1[5], 0, x=-3000)
    ui(tag(w(5, "irmã"), B1[5], "IRMÃ DO ALFREDO"))
    sfx((t + 0.3, "beep", 0.4), (t + 1.0, "ui_confirm", 0.6), (w(5, "irmã"), "ding", 0.5))

    # ===================================================================== 6. Alfredo, the show-off: his password is Letícia with three little hearts (L6)
    t = B0[6]
    m = w(6, 9) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", armR=165, elbR=110)
    sh(t, m, "escola", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.42), cast=["alfredo"])
    lab(1, w(6, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[1].at(w(6, "metido"), 0, x=-3000)
    ui(tag(w(6, "metido"), m, "O MAIS METIDO DA ESCOLA"))
    put("alfredo", m, 320, expr="love", **PHONE)
    screen(m, 760, G - 760, 0.85, "LETÍCIA <3", 2.0)
    f.effect(w(6, "coraçõezinhos"), "hearts", B1[6] - w(6, "coraçõezinhos"), x=760, y=G - 900, s=1.0)
    sh(m, B1[6], "escola", two(560, y=G - 120, z=1.0), two(560, y=G - 120, z=1.06), cast=["alfredo"])
    ui(tag(w(6, "três"), B1[6], "COM 3 CORAÇÕEZINHOS"))
    sfx((w(6, "letícia"), "ui_confirm", 0.5), (w(6, "coraçõezinhos"), "laugh_crowd", 0.5))

    # ===================================================================== 7. in maths class the teacher took my phone and left it on her desk (L7)
    t = B0[7]
    m = w(7, 6) - 0.1
    scene(t)
    put("professora", t, 760, expr="angry", flip=-1, **POINT)
    put("beto", t, 360, expr="worried", **PHONE)
    sh(t, m, "classroom", two(560, z=1.05), two(560, z=1.12), cast=["professora", "beto"])
    ui(tag(w(7, "matemática"), m, "AULA DE MATEMÁTICA"))
    put("professora", m, 720, expr="smug", flip=-1, hold=BZ.celular, **HOLD)
    put("beto", m, 360, expr="sad")
    P["table"].at(w(7, "deixou"), 0, x=760, y=G, s=1.0)
    P["celu"].at(w(7, "deixou"), 0, x=740, y=G - 330, s=1.2, rot=-8, kind=0.0)
    A["professora"].at(w(7, "deixou"), 0.2, **dict(REST, flip=-1, expr="smug", x=600))
    sh(m, B1[7], "classroom", two(560, z=1.05), two(560, z=1.12), cast=["professora", "beto"])
    ui(tag(w(7, "mesa"), B1[7], "CELULAR NA MESA DELA"))
    sfx((w(7, "pegou"), "ui_pop", 0.5), (w(7, "deixou"), "thud", 0.4))

    # ===================================================================== 8. Alfredo saw it all; waited for her to leave and took the phone (L8)
    t = B0[8]
    m = w(8, 4) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", lookx=1.0)
    sh(t, m, "classroom", cl(540, "alfredo", 1.55), cl(540, "alfredo", 1.7), cast=["alfredo"])
    ui(tag(w(8, "viu"), m, "O ALFREDO VIU TUDO"))
    P["table"].at(m, 0, x=760, y=G, s=1.0)
    P["celu"].at(m, 0, x=740, y=G - 330, s=1.2, rot=-8, kind=0.0)
    put("alfredo", m, 250, expr="smug", lean=8)
    A["alfredo"].walk(m + 0.3, w(8, "pegou"), 560, "walk")
    P["celu"].at(w(8, "pegou"), 0, x=-3000)
    A["alfredo"].at(w(8, "pegou"), 0.2, expr="joy", **PHONE)
    sh(m, B1[8], "classroom", two(560, z=1.0), two(560, z=1.06), cast=["alfredo"])
    ui(tag(w(8, "pegou"), B1[8], "PEGOU O CELULAR"))
    sfx((m + 0.3, "step_tile", 0.4), (w(8, "pegou"), "ui_pop", 0.6))

    # ===================================================================== 9. five letters; he guesses: "Pizza", wrong; "Mamãe", wrong; "Futebol", wrong again (L9)
    t = B0[9]
    m = w(9, 6) - 0.1
    scene(t)
    put("alfredo", t, 320, expr="smug", **PHONE)
    screen(t, 760, G - 760, 0.85, "", 0.0)
    sh(t, m, "classroom", two(560, y=G - 120, z=1.0), two(560, y=G - 120, z=1.06), cast=["alfredo"])
    ui(pow_(t + 0.05, m, "5 LETRAS"))
    put("alfredo", m, 320, expr="effort", **PHONE)
    for wd, k in (("PIZZA", 6), ("MAMÃE", 8), ("FUTEBOL", 10)):
        tt = w(9, k)
        typing(tt, wd, 760, G - 760, s=0.85, dt=0.05, st_end=1.0)
    A["alfredo"].at(w(9, 7), 0.15, expr="angry")
    A["alfredo"].at(w(9, 8), 0.15, expr="effort")
    A["alfredo"].at(w(9, 11), 0.15, expr="angry", shake=1.0)
    sh(m, B1[9], "classroom", two(560, y=G - 120, z=1.08), two(560, y=G - 120, z=1.15), cast=["alfredo"])
    sfx((w(9, 7), "ui_error", 0.6), (w(9, 9), "ui_error", 0.6), (w(9, 11), "ui_error", 0.7))

    # ===================================================================== 10. the whole class watching; I was sweating like a waterfall, heart like a drum (L10)
    t = B0[10]
    m = w(10, 5) - 0.1
    m2 = w(10, 10) - 0.1
    scene(t)
    for n, x in (("e1", 160), ("e2", 400), ("e5", 680), ("e6", 920)):
        put(n, t, x, expr="shock", flip=-1 if x > 540 else 1)
    sh(t, m, "classroom", two(540, z=0.92), two(540, z=0.98), cast=["e1", "e2", "e5", "e6"])
    ui(tag(w(10, "inteira"), m, "A SALA INTEIRA OLHANDO"))
    put("beto", m, 540, expr="worried", shake=0.6)
    f.effect(m + 0.1, "rain", m2 - m, x=540, y=G - 600, s=0.4)
    sh(m, m2, "classroom", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    ui(tag(w(10, "cachoeira"), m2, "SUANDO IGUAL CACHOEIRA"))
    put("beto", m2, 540, expr="worried", shake=1.0)
    P["heart"].at(m2, 0, x=800, y=G - 560, s=0.45)
    for j in range(int((B1[10] - m2) / 0.25)):
        P["heart"].at(m2 + 0.25 * j, 0.1, s=0.55 if j % 2 else 0.4)
    sh(m2, B1[10], "classroom", cl(540, "beto", 1.3, y=G + 150), cl(540, "beto", 1.4, y=G + 150), cast=["beto"])
    ui(pow_(w(10, "tambor"), B1[10], "TUM TUM TUM!"))
    sfx((m, "crickets", 0.4), (m2, "thud", 0.5), (m2 + 0.25, "thud", 0.5), (m2 + 0.5, "thud", 0.5))

    # ===================================================================== 11. Bruna came, took the phone and typed her own name, just for fun (L11)
    t = B0[11]
    m = w(11, 8) - 0.1
    scene(t)
    put("alfredo", t, 300, expr="angry", flip=1)
    put("bruna", t, 1000, expr="happy", flip=-1)
    A["bruna"].walk(t + 0.1, t + 1.0, 660, "walk")
    A["bruna"].at(w(11, "pegou"), 0.2, expr="happy", **PHONE)
    A["alfredo"].at(w(11, "pegou"), 0.2, expr="shock")
    sh(t, m, "classroom", two(500, z=1.0), two(500, z=1.06), cast=["alfredo", "bruna"])
    lab(2, w(11, "bruna"), "BRUNA", 660, n="bruna")
    ROT[2].at(m, 0, x=-3000)
    put("bruna", m, 320, expr="happy", **PHONE)
    typing(m + 0.1, "BRUNA", 760, G - 760, s=0.85, dt=0.18, st_end=0.0)
    sh(m, B1[11], "classroom", two(560, y=G - 120, z=1.0), two(560, y=G - 120, z=1.06), cast=["bruna"])
    ui(tag(w(11, "brincadeira"), B1[11], "SÓ DE BRINCADEIRA"))
    sfx((t + 0.2, "step_tile", 0.4), (m + 0.2, "beep", 0.4), (m + 0.6, "beep", 0.4))

    # ===================================================================== 12. and the phone unlocked right away, with a little party sound (L12)
    t = B0[12]
    scene(t)
    screen(t, 540, G - 520, 1.2, "BRUNA", 2.0)
    f.effect(t + 0.1, "burst", 0.8, x=540, y=G - 520, s=1.5)
    f.effect(w(12, "festa"), "sparkle", B1[12] - w(12, "festa"), x=540, y=G - 520, s=1.4)
    f.punch(t + 0.1, 0.12, 0.4)
    sh(t, B1[12], "classroom", two(540, y=G - 160, z=1.0), two(540, y=G - 160, z=1.08), cast=[])
    ui(pow_(w(12, "abriu"), B1[12], "ABRIU!"))
    sfx((t + 0.1, "ui_confirm", 0.8), (w(12, "festa"), "applause", 0.5))

    # ===================================================================== 13. the room went silent; Bruna went red as a tomato (L13)
    t = B0[13]
    m = w(13, 5) - 0.1
    scene(t)
    for n, x in (("e1", 160), ("e2", 400), ("e5", 680), ("e6", 920)):
        put(n, t, x, expr="shock", flip=-1 if x > 540 else 1)
    sh(t, m, "classroom", two(540, z=0.92), two(540, z=0.98), cast=["e1", "e2", "e5", "e6"])
    ui(tag(w(13, "silêncio"), m, "SILÊNCIO..."))
    put("bruna", m, 540, expr="love", **PHONE)
    f.effect(m + 0.1, "hearts", B1[13] - m, x=540, y=G - 700, s=0.9)
    sh(m, B1[13], "classroom", cl(540, "bruna", 1.7), cl(540, "bruna", 1.85), cast=["bruna"])
    ui(tag(w(13, "tomate"), B1[13], "VERMELHA IGUAL TOMATE"))
    sfx((t, "crickets", 0.6), (w(13, "vermelha"), "ui_pop", 0.4))

    # ===================================================================== 14. Alfredo shouted: "Beto, you like my sister?" (L14)
    t = B0[14]
    scene(t)
    put("alfredo", t, 540, expr="angry", **SHOUT)
    A["alfredo"].at(t + 0.3, 0.2, shake=1.0)
    f.shake(t + 0.2, 0.5, 18)
    bub("bgosta", t + 0.05, B1[14], 540, 520, side=1, s=1.0)
    sh(t, B1[14], "classroom", cl(540, "alfredo", 1.6), cl(540, "alfredo", 1.9), cast=["alfredo"])
    sfx((t + 0.1, "roar", 0.6), (t + 0.2, "ui_error", 0.4))

    # ===================================================================== 15. before I could answer, Bruna showed her own phone to everyone (L15)
    t = B0[15]
    m = w(15, 5) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried", armL=60, elbL=-60, armR=60, elbR=-60)
    sh(t, m, "classroom", cl(540, "beto", 1.55), cl(540, "beto", 1.7), cast=["beto"])
    put("bruna", m, 540, expr="happy", armR=150, elbR=10, hold=BZ.celular)
    for n, x in (("e1", 160), ("e6", 920)):
        put(n, m, x, expr="shock", flip=-1 if x > 540 else 1)
    sh(m, B1[15], "classroom", two(540, z=1.0), two(540, z=1.06), cast=["bruna", "e1", "e6"])
    ui(tag(w(15, "mostrou"), B1[15], "O CELULAR DA BRUNA"))
    sfx((w(15, "mostrou"), "whoosh", 0.5))

    # ===================================================================== 16. on the screen, nice and big: password, Beto; four letters with a heart beside them (L16)
    t = B0[16]
    m = w(16, 8) - 0.1
    scene(t)
    screen(t, 540, G - 520, 1.2, "", 0.0)
    for k, ch_ in enumerate("BETO"):
        P["senha"].at(w(16, "beto") - 0.4 + 0.1 * k, 0, txt="BETO"[:k + 1])
    P["senha"].at(w(16, "beto") + 0.1, 0, st=2.0)
    f.punch(w(16, "beto"), 0.12, 0.4)
    sh(t, m, "classroom", two(540, y=G - 160, z=1.0), two(540, y=G - 160, z=1.1), cast=[])
    ui(pow_(w(16, "beto"), m, "SENHA: BETO!"))
    noscreen(m)
    put("beto", m, 420, expr="love")
    put("bruna", m, 660, expr="love", flip=-1)
    f.effect(m + 0.1, "hearts", B1[16] - m, x=540, y=G - 760, s=1.1)
    sh(m, B1[16], "classroom", two(540, z=1.22), two(540, z=1.3), cast=["beto", "bruna"])
    ui(tag(w(16, "coração"), B1[16], "COM UM CORAÇÃO DO LADO"))
    sfx((w(16, "beto"), "ui_confirm", 0.7), (m + 0.1, "ding", 0.6))

    # ===================================================================== 17. Alfredo dropped his phone; Letícia saw his password and fell off her chair laughing (L17)
    t = B0[17]
    m = w(17, 11) - 0.1
    m2 = w(17, 17) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="shock", **PHONE)
    drop = w(17, "cair")
    A["alfredo"].at(drop, 0.15, hold=None, armR=30, elbR=10)
    P["celu"].at(drop, 0, x=640, y=G - 420, s=1.1, rot=0.0)
    P["celu"].at(drop, 0.35, "out", y=G - 20, rot=160)
    sh(t, m, "classroom", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    ui(tag(w(17, "chocado"), m, "TÃO CHOCADO"))
    P["celu"].at(m, 0, x=-3000)
    put("leticia", m, 330, expr="shock", looky=0.8)
    screen(m, 760, G - 700, 0.8, "LETÍCIA <3", 2.0)
    sh(m, m2, "classroom", two(560, y=G - 100, z=1.0), two(560, y=G - 100, z=1.06), cast=["leticia"])
    lab(3, w(17, "letícia"), "LETÍCIA", 330, n="leticia")
    ROT[3].at(m2, 0, x=-3000)
    noscreen(m2)
    P["chair"].at(m2, 0, x=760, y=G, s=1.0)
    put("leticia", m2, 600, expr="joy", lean=-30, **dict(SIT, y=G - 60))
    A["leticia"].at(w(17, "caiu"), 0.35, "out", lean=-85, y=G + 60, x=480, legL=40, legR=60, armL=150, armR=150)
    f.effect(w(17, "caiu"), "stars", 1.0, x=480, y=G - 200, s=1.0)
    sh(m2, B1[17], "classroom", two(560, z=1.05), two(560, z=1.12), cast=["leticia"])
    ui(pow_(w(17, "riu"), B1[17], "HAHAHA!"))
    sfx((drop + 0.3, "thud", 0.6), (w(17, "senha"), "ui_pop", 0.4), (w(17, "riu"), "laugh_crowd", 0.7), (w(17, "caiu"), "bodyfall", 0.6))

    # ===================================================================== 18. now Bruna and I have the easiest password in town: each other's name (L18)
    t = B0[18]
    m = w(18, 12) - 0.1
    scene(t)
    put("beto", t, 420, expr="love", **PHONE)
    put("bruna", t, 660, expr="love", flip=-1, **PHONE)
    f.effect(t + 0.1, "hearts", m - t, x=540, y=G - 760, s=1.1)
    sh(t, m, "praca", two(540, z=1.2), two(540, z=1.28), cast=["beto", "bruna"])
    ui(tag(w(18, "fácil"), m, "A SENHA MAIS FÁCIL DA CIDADE"))
    screen(m, 540, G - 1080, 0.5, "BRUNA", 2.0)
    P["T0"].at(m, 0, x=-3000)
    sh(m, B1[18], "praca", two(540, y=G - 150, z=1.0), two(540, y=G - 150, z=1.06), cast=["beto", "bruna"])
    ui(tag(w(18, "nome"), B1[18], "O NOME UM DO OUTRO"))
    sfx((w(18, "fácil"), "ding", 0.5), (m + 0.1, "ui_confirm", 0.5))

    # ===================================================================== 19. and you: what would your phone password be? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1, **PHONE)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUAL SERIA A SUA SENHA?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUAL SERIA A SENHA DO SEU CELULAR?")))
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
