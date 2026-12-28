"""'Grudado', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice grudado && python -m toon2d.beto_voice grudado      word timings
python -m toon2d.grudado --check                                            check_*.jpg
python -m toon2d.grudado                                                    out.mp4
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
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "grudado")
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
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "leticia_v1", "leticia_v2", "leticia_v3", "leticia_glow", "alfredo_v", "alfredo_r", "alfredo_a", "beto_careca", "alfredo_careca", "alfredo_bone", "alfredo_fio", "leticia_torta", "e3_v", "professora_v", "alfredo_gorro", "alfredo_pirata", "alfredo_peruca", "empresario_careca", "e8_cabelao", "bombeiro", "juiz", "ladrao", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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

    bal("gdesc", "DESCULPA,|MOÇO!")
    bal("gcine", "BETO, BORA|NO CINEMA?")
    bal("gpipa", "BETO, BORA|SOLTAR PIPA?")
    bal("gquem", "QUEM É|VOCÊ?")
    bal("gvolta", "ME DEVOLVE|O CELULAR!")
    RULES = []
    PHONE = dict(hold=BZ.celular, **HOLD)
    KITE = dict(armR=150, elbR=10)
    for k in ("pipa", "lago"):
        P[k].at(0, 0, ph=0.0)
        P[k].at(0.01, END, "lin", ph=END)

    def face(j, t, n, x, y=G, glow=1.0, d=0.0, e="lin"):
        P["tel%d" % j].at(t, d, e, x=x, y=y, s=1.0, hh=H[n], glow=glow, rot=0.0)

    def kite(t, x, y, n, hx):
        P["pipa"].at(t, 0, x=x, y=y, s=1.0, hx=float(hx + 70), hy=float(G - 560 * H[n]))

    def flail(n, t0, t1, p=0.22):
        for j in range(int((t1 - t0) / p)):
            A[n].at(t0 + p * j, 0.1, armR=150 if j % 2 else 30, elbR=20 if j % 2 else 90)

    def scene(t):
        clear(t)

    # ===================================================================== 0. hook: over ten hours on the phone and it sticks to your hand forever (L0)
    t = B0[0]
    m = w(0, 10) - 0.1
    scene(t)
    put("e5", t, 540, expr="happy", **PHONE)
    f.effect(t + 0.1, "speed", m - t, x=540, y=G - 300, s=1.0)
    sh(t, m, "bairro", cl(540, "e5", 1.35), cl(540, "e5", 1.45), cast=["e5"])
    RULES.append(rule(0.05, B1[0], "+10H NO CELULAR = GRUDA"))
    ui(tag(w(0, "dez"), m, "MAIS DE 10 HORAS"))
    put("e5", m, 540, expr="shock", **PHONE)
    flail("e5", w(0, "grudado") - 0.2, B1[0])
    f.shake(w(0, "grudado"), 0.3, 10)
    sh(m, B1[0], "bairro", cl(560, "e5", 1.25), cl(560, "e5", 1.3), cast=["e5"])
    ui(pow_(w(0, "grudado"), w(0, "pra"), "GRUDADO NA MÃO!"))
    ui(tag(w(0, "pra"), B1[0], "PRA SEMPRE"))
    sfx((t + 0.2, "ui_pop", 0.4), (w(0, "grudado"), "zap", 0.7), (w(0, "sempre"), "ui_error", 0.5))

    # ===================================================================== 1. my cousin glued two: she eats, sleeps and showers holding both (L1)
    t = B0[1]
    m = w(1, 5) - 0.1
    m2 = w(1, 7) - 0.1
    m3 = w(1, 9) - 0.1
    TWO = dict(hold=BZ.celular, armR=40, elbR=95, armL=40, elbL=95)
    scene(t)
    put("e8_cabelao", t, 540, expr="joy", **TWO)
    P["celu"].at(t, 0, x=540 - 110, y=G - 300 * H["e8_cabelao"], s=1.0, rot=12.0, kind=0.0)
    sh(t, m, "sala_casa", cl(540, "e8_cabelao", 1.35), cl(540, "e8_cabelao", 1.45), cast=["e8_cabelao"])
    ui(tag(w(1, "prima"), m, "A PRIMA GRUDOU DOIS"))
    P["table"].at(m, 0, x=540, y=G, s=1.0)
    P["celu"].at(m, 0, x=540 - 110)
    sh(m, m2, "kitchen", two(540, z=1.15), two(540, z=1.2), cast=["e8_cabelao"])
    ui(tag(w(1, "come"), m2, "COME"))
    P["table"].at(m2, 0, x=-3000)
    P["bed"].at(m2, 0, x=540, y=G, s=1.0)
    put("e8_cabelao", m2, 700, y=G - 100, z=300, expr="joy", **{k: v for k, v in LIE.items() if k not in ("y", "expr")})
    P["celu"].at(m2, 0, x=-3000)
    sh(m2, m3, "quarto", two(540, z=1.1), two(540, z=1.15), cast=["e8_cabelao"])
    ui(tag(w(1, "dorme"), m3, "DORME"))
    P["bed"].at(m3, 0, x=-3000)
    P["pool"].at(m3, 0, x=540, y=G, s=1.0)
    put("e8_cabelao", m3, 540, y=G + 40, expr="joy", **dict(TWO, armL=150, elbL=20, armR=150, elbR=20))
    P["celu"].at(m3, 0, x=-3000)
    sh(m3, B1[1], "garden", two(540, z=1.1), two(540, z=1.16), cast=["e8_cabelao"])
    ui(tag(w(1, "banho"), B1[1], "TOMA BANHO"))
    sfx((w(1, "dois"), "ui_pop", 0.5), (w(1, "banho"), "laugh_crowd", 0.5))

    # ===================================================================== 2. my grandpa glued the TV remote; but that's another story (L2)
    t = B0[2]
    m = w(2, 8) - 0.1
    scene(t)
    P["sofa"].at(t, 0, x=540, y=G, s=1.0)
    P["tv"].at(t, 0, x=900, y=G, s=0.8)
    put("homem", t, 480, expr="smug", hold=SX.controle_mao, **HOLD)
    sh(t, m, "sala_casa", two(600, z=1.05), two(600, z=1.1), cast=["homem"])
    ui(tag(w(2, "avô"), w(2, "controle"), "O MEU AVÔ"))
    ui(tag(w(2, "controle"), m, "CONTROLE DA TV"))
    put("homem", m, 540, expr="smug", hold=SX.controle_mao, **HOLD)
    sh(m, B1[2], "sala_casa", cl(560, "homem", 1.45), cl(560, "homem", 1.55), cast=["homem"])
    ui(tag(w(2, "outra"), B1[2], "OUTRA HISTÓRIA"))
    sfx((w(2, "controle"), "ui_pop", 0.5), (w(2, "história"), "laugh_crowd", 0.4))

    # ===================================================================== 3. me, Beto: my hands are free; I only text my mum (L3)
    t = B0[3]
    m = w(3, 10) - 0.1
    scene(t)
    put("beto", t, 540, expr="joy", **ARMS_UP)
    sh(t, m, "bairro", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ROT[0].at(w(3, "mãos"), 0, x=-3000)
    ui(tag(w(3, "mãos"), m, "MÃOS LIVRES"))
    put("beto", m, 540, expr="happy", **PHONE)
    sh(m, B1[3], "quarto", cl(540, "beto", 1.3), cl(540, "beto", 1.35), cast=["beto"])
    ui(BZ.chat(w(3, "mensagem"), B1[3], "MÃE", [("MÃE, JÁ CHEGUEI!", w(3, "mensagem"), 1), ("TE AMO!", w(3, "mãe") + 0.2, 1)]))
    sfx((w(3, "livres"), "ding", 0.5), (w(3, "mensagem"), "ui_pop", 0.4))

    # ===================================================================== 4. Alfredo's phone glued to his face; he walks the streets seeing nothing (L4)
    t = B0[4]
    m = w(4, 9) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="neutral")
    face(0, t, "alfredo", 540)
    sh(t, m, "bairro", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    lab(1, w(4, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[1].at(w(4, "grudou"), 0, x=-3000)
    ui(pow_(w(4, "grudou"), m, "GRUDOU NA CARA!"))
    put("alfredo", m, 200, expr="neutral", armL=60, armR=60, elbL=30, elbR=30)
    A["alfredo"].at(m + 0.05, B1[4] - m - 0.1, "lin", x=850)
    face(0, m, "alfredo", 200)
    face(0, m + 0.05, "alfredo", 850, d=B1[4] - m - 0.1)
    sh(m, B1[4], "street", two(540, z=0.95), two(540, z=1.0), cast=["alfredo"])
    ui(tag(w(4, "enxergar"), B1[4], "SEM ENXERGAR NADA"))
    sfx((w(4, "grudou"), "zap", 0.6))

    # ===================================================================== 5. he hit three glass doors, fell in the square's fountain, said sorry to a post (L5)
    t = B0[5]
    m = w(5, 8) - 0.1
    m2 = w(5, 13) - 0.1
    scene(t)
    P["door"].at(t, 0, x=760, y=G, s=1.0, lock=0.0, open=0.0)
    put("alfredo", t, 300, expr="neutral")
    face(0, t, "alfredo", 300)
    A["alfredo"].at(t + 0.05, 0.6, "lin", x=640)
    face(0, t + 0.05, "alfredo", 640, d=0.6)
    A["alfredo"].at(t + 0.7, 0.2, "out", x=560, lean=-15)
    face(0, t + 0.7, "alfredo", 560, d=0.2)
    f.shake(t + 0.7, 0.3, 12)
    f.effect(t + 0.75, "stars", m - t - 0.8, x=620, y=G - 560, s=0.9)
    sh(t, m, "house_simple", two(540, z=1.05), two(540, z=1.1), cast=["alfredo"])
    ui(tag(w(5, "três"), m, "3 PORTAS DE VIDRO"))
    put("alfredo", m, 800, y=G + 20, **{k: v for k, v in LIE.items() if k not in ("y", "expr")})
    P["tel0"].at(m, 0, x=-3000)
    P["door"].at(m, 0, x=-3000)
    f.effect(m + 0.05, "burst", 0.6, x=560, y=G - 80, s=1.2)
    sh(m, m2, "praca", two(540, z=1.05), two(540, z=1.1), cast=["alfredo"])
    ui(tag(w(5, "fonte"), m2, "CAIU NA FONTE"))
    P["poste"].at(m2, 0, x=760, y=G, s=1.0)
    put("alfredo", m2, 460, expr="worried", **PLEAD)
    face(0, m2, "alfredo", 460)
    sh(m2, B1[5], "street", two(600, z=1.05), two(600, z=1.1), cast=["alfredo"])
    bub("gdesc", w(5, "desculpa"), B1[5], 420, 560)
    sfx((t + 0.7, "boom", 0.6), (m + 0.05, "whoosh", 0.5), (w(5, "desculpa"), "laugh_crowd", 0.6))

    # ===================================================================== 6. the only way to unglue: a whole day without looking at the screen (L6)
    t = B0[6]
    m = w(6, 8) - 0.1
    scene(t)
    put("e5", t, 540, expr="worried", **PHONE)
    sh(t, m, "praca", cl(540, "e5", 1.35), cl(540, "e5", 1.45), cast=["e5"])
    ui(tag(w(6, "jeito"), m, "SÓ TEM UM JEITO"))
    put("e5", m, 540, expr="effort", hold=BZ.celular, armR=40, elbR=95, tilt=-20)
    P["clock"].at(m, 0, x=540, y=G - 900, s=0.8, txt="23:59", col=0xFF3B3B)
    P["clock"].at(w(6, "tela") - 0.1, 0, txt="24:00")
    A["e5"].at(w(6, "tela"), 0.01, hold=None, expr="joy")
    P["celu"].at(w(6, "tela"), 0, x=620, y=G - 280 * H["e5"], s=1.0, rot=0.0, kind=0.0)
    P["celu"].at(w(6, "tela"), 0.35, "ease", y=G - 20, rot=90.0)
    sh(m, B1[6], "praca", two(540, z=1.2), two(540, z=1.25), cast=["e5"])
    RULES.append(rule(w(6, "dia"), B1[6], "1 DIA SEM TELA = DESGRUDA"))
    sfx((w(6, "tela"), "ding", 0.7))

    # ===================================================================== 7. Letícia asked me to the cinema, but spent the whole film on her phone (L7)
    t = B0[7]
    m = w(7, 10) - 0.1
    scene(t)
    put("leticia", t, 700, expr="happy", flip=-1, **POINT)
    put("beto", t, 380, expr="love")
    sh(t, m, "escola", two(540, z=1.12), two(540, z=1.18), cast=["leticia", "beto"])
    lab(1, w(7, "letícia"), "LETÍCIA", 700, n="leticia")
    ROT[1].at(w(7, "chamou"), 0, x=-3000)
    bub("gcine", w(7, "chamou"), m, 660, 540, side=-1)
    put("beto", m, 380, expr="sad")
    put("leticia", m, 700, expr="happy", flip=-1, **PHONE)
    sh(m, B1[7], "cinema", two(540, z=1.12), two(540, z=1.18), cast=["beto", "leticia"])
    ui(tag(w(7, "filme"), B1[7], "O FILME INTEIRO NO CELULAR"))
    sfx((w(7, "chamou"), "ui_pop", 0.5), (w(7, "celular"), "ui_error", 0.4))

    # ===================================================================== 8. at the end the phone glued to her hand, and she didn't even notice (L8)
    t = B0[8]
    m = w(8, 8) - 0.1
    scene(t)
    put("leticia", t, 540, expr="happy", **PHONE)
    f.shake(w(8, "grudou"), 0.25, 9)
    f.effect(w(8, "grudou"), "zap", 0.5, x=620, y=G - 300, s=0.8)
    sh(t, m, "cinema", cl(560, "leticia", 1.4), cl(560, "leticia", 1.5), cast=["leticia"])
    ui(pow_(w(8, "grudou"), m, "GRUDOU!"))
    put("leticia", m, 540, expr="smug", **PHONE)
    sh(m, B1[8], "cinema", cl(540, "leticia", 1.25), cl(540, "leticia", 1.3), cast=["leticia"])
    ui(tag(w(8, "percebeu"), B1[8], "NEM PERCEBEU"))
    sfx((w(8, "grudou"), "zap", 0.7), (w(8, "percebeu"), "laugh_crowd", 0.4))

    # ===================================================================== 9. I went home alone; then Bruna, Alfredo's sister, asked me to fly a kite (L9)
    t = B0[9]
    m = w(9, 5) - 0.1
    scene(t)
    put("beto", t, 200, expr="sad")
    A["beto"].at(t + 0.05, m - t - 0.1, "lin", x=760)
    sh(t, m, "bairro_noite", two(500, z=1.0), two(560, z=1.05), cast=["beto"])
    ui(tag(w(9, "sozinho"), m, "SOZINHO"))
    put("beto", m, 380, expr="shock")
    put("bruna", m, 700, expr="happy", flip=-1, **POINT)
    A["beto"].at(w(9, "pipa"), 0.2, expr="joy")
    sh(m, B1[9], "garden", two(540, z=1.12), two(540, z=1.18), cast=["beto", "bruna"])
    lab(1, w(9, "bruna"), "BRUNA", 700, n="bruna")
    ui(tag(w(9, "irmã"), w(9, "chamou"), "IRMÃ DO ALFREDO"))
    ROT[1].at(w(9, "chamou"), 0, x=-3000)
    bub("gpipa", w(9, "chamou"), B1[9], 660, 540, side=-1)
    sfx((w(9, "chamou"), "ui_pop", 0.5))

    # ===================================================================== 10. we spent the whole day talking; she forgot she even had a phone (L10)
    t = B0[10]
    m = w(10, 7) - 0.1
    scene(t)
    put("beto", t, 400, expr="joy", **KITE)
    put("bruna", t, 680, expr="joy", flip=-1)
    kite(t, 700, G - 1150, "beto", 400)
    f.effect(t + 0.2, "hearts", B1[10] - t, x=540, y=G - 800, s=1.0)
    sh(t, m, "garden", two(540, z=1.0), two(540, z=1.05), cast=["beto", "bruna"])
    ui(tag(w(10, "dia"), m, "O DIA INTEIRO CONVERSANDO"))
    sh(m, B1[10], "garden", two(540, z=1.2), two(540, z=1.26), cast=["beto", "bruna"])
    P["pipa"].at(m, 0, x=-3000)
    ui(tag(w(10, "lembrou"), B1[10], "NEM LEMBROU DO CELULAR"))
    sfx((w(10, "celular"), "ding", 0.5))

    # ===================================================================== 11. meanwhile Alfredo filmed it all to post: his sister with me (L11)
    t = B0[11]
    m = w(11, 9) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", **POINT)
    face(0, t, "alfredo", 540)
    sh(t, m, "garden", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    ui(tag(w(11, "filmando"), m, "FILMANDO PRA POSTAR"))
    put("beto", m, 250, expr="joy", **KITE)
    put("bruna", m, 480, expr="joy", flip=-1)
    put("alfredo", m, 860, s=0.95, expr="smug", flip=-1, **POINT)
    face(0, m, "alfredo", 860)
    P["tel0"].at(m, 0, s=0.95)
    sh(m, B1[11], "garden", two(560, z=0.95), two(560, z=1.0), cast=["beto", "bruna", "alfredo"])
    ui(tag(w(11, "irmã"), B1[11], "A IRMÃ COM O BETO"))
    sfx((m, "ui_pop", 0.4))

    # ===================================================================== 12. he walked backwards, filming... and fell into the park lake (L12)
    t = B0[12]
    tf = w(12, "caiu") - 0.1
    scene(t)
    P["lago"].at(t, 0, x=880, y=G + 20, s=1.0, w=700.0)
    put("alfredo", t, 250, expr="smug", flip=-1, **POINT)
    face(0, t, "alfredo", 250)
    A["alfredo"].at(t + 0.05, tf - t, "lin", x=820)
    face(0, t + 0.05, "alfredo", 820, d=tf - t)
    A["alfredo"].at(tf, 0.3, "ease", y=G + 280, expr="shock", armL=160, armR=160)
    face(0, tf, "alfredo", 820, y=G + 280, d=0.3, e="ease")
    f.effect(tf + 0.25, "burst", 0.7, x=820, y=G - 60, s=1.4)
    f.shake(tf + 0.25, 0.3, 12)
    sh(t, B1[12], "garden", two(540, z=0.95), two(600, z=1.0), cast=["alfredo"])
    ui(tag(w(12, "costas"), tf, "ANDANDO DE COSTAS"))
    ui(pow_(w(12, "caiu"), B1[12], "TCHIBUM!"))
    sfx((tf + 0.25, "boom", 0.6), (tf + 0.3, "whoosh", 0.5), (w(12, "parque"), "laugh_crowd", 0.5))

    # ===================================================================== 13. the phone sank, and took Alfredo along, glued by the face (L13)
    t = B0[13]
    m = w(13, 3) - 0.1
    scene(t)
    P["lago"].at(t, 0, x=540, y=G + 20, s=1.0, w=900.0)
    put("alfredo", t, 540, y=G + 280, expr="shock", armL=160, armR=160)
    face(0, t, "alfredo", 540, y=G + 280)
    A["alfredo"].at(t + 0.1, m - t, "ease", y=G + 420)
    face(0, t + 0.1, "alfredo", 540, y=G + 420, d=m - t, e="ease")
    sh(t, m, "garden", two(540, z=1.15), two(540, z=1.2), cast=["alfredo"])
    ui(tag(w(13, "afundou"), m, "O CELULAR AFUNDOU"))
    A["alfredo"].at(m, B1[13] - m, "lin", y=G + 560)
    face(0, m, "alfredo", 540, y=G + 560, d=B1[13] - m)
    sh(m, B1[13], "garden", two(540, z=1.2), two(540, z=1.25), cast=["alfredo"])
    ui(tag(w(13, "levou"), B1[13], "LEVOU O ALFREDO JUNTO"))
    sfx((t + 0.1, "whoosh", 0.4), (w(13, "levou"), "ui_error", 0.5))

    # ===================================================================== 14. I jumped into the lake and pulled him up by his shirt collar (L14)
    t = B0[14]
    m = w(14, 4) - 0.1
    scene(t)
    P["lago"].at(t, 0, x=680, y=G + 20, s=1.0, w=800.0)
    put("beto", t, 260, expr="effort", lean=20, **ARMS_UP)
    A["beto"].at(t + 0.1, 0.5, "ease", x=560, y=G + 240)
    f.effect(t + 0.55, "burst", 0.6, x=560, y=G - 60, s=1.3)
    sh(t, m, "garden", two(540, z=1.0), two(540, z=1.05), cast=["beto"])
    ui(pow_(w(14, "pulei"), m, "PULEI NO LAGO!"))
    put("beto", m, 460, y=G + 240, expr="effort", armR=110, elbR=20, lean=-10)
    put("alfredo", m, 680, y=G + 420, expr="dizzy", armL=150, armR=150)
    A["alfredo"].at(m + 0.1, B1[14] - m - 0.1, "ease", y=G + 240)
    face(0, m, "alfredo", 680, y=G + 420)
    face(0, m + 0.1, "alfredo", 680, y=G + 240, d=B1[14] - m - 0.1, e="ease")
    sh(m, B1[14], "garden", two(560, z=1.15), two(560, z=1.2), cast=["beto", "alfredo"])
    ui(tag(w(14, "gola"), B1[14], "PELA GOLA DA CAMISA"))
    sfx((t + 0.55, "boom", 0.5), (m + 0.1, "whoosh", 0.4))

    # ===================================================================== 15. wet, it switched off... and came unglued; first time in 3 years he saw the world (L15)
    t = B0[15]
    m = w(15, 6) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="dizzy")
    face(0, t, "alfredo", 540, glow=1.0)
    P["tel0"].at(w(15, "desligou"), 0.2, glow=0.0)
    P["tel0"].at(w(15, "desgrudou") - 0.05, 0, x=-3000)
    P["celu"].at(w(15, "desgrudou") - 0.05, 0, x=540, y=G - 390 * H["alfredo"], s=2.2, rot=0.0, kind=0.0)
    P["celu"].at(w(15, "desgrudou"), 0.4, "ease", y=G - 20, rot=90.0)
    A["alfredo"].at(w(15, "desgrudou"), 0.2, expr="shock")
    sh(t, m, "garden", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.45), cast=["alfredo"])
    ui(tag(w(15, "molhou"), w(15, "desgrudou"), "MOLHOU, DESLIGOU..."))
    ui(pow_(w(15, "desgrudou"), m, "DESGRUDOU!"))
    put("alfredo", m, 540, expr="moved", **ARMS_UP)
    f.effect(m + 0.1, "sparkle", B1[15] - m, x=540, y=G - 380, s=1.2)
    sh(m, B1[15], "garden", two(540, z=1.05), two(540, z=1.1), cast=["alfredo"])
    ui(tag(w(15, "três"), w(15, "viu"), "PRIMEIRA VEZ EM 3 ANOS"))
    ui(tag(w(15, "viu"), B1[15], "VIU A CARA DO MUNDO"))
    sfx((w(15, "desgrudou"), "ding", 0.8))

    # ===================================================================== 16. he looked at me: "Who are you?" He had never seen my face (L16)
    t = B0[16]
    m = w(16, 9) - 0.1
    scene(t)
    put("alfredo", t, 700, expr="shock", flip=-1, **POINT)
    put("beto", t, 380, expr="neutral")
    A["beto"].at(w(16, 6) + 0.3, 0.2, expr="shock")
    sh(t, m, "garden", two(540, z=1.12), two(540, z=1.18), cast=["alfredo", "beto"])
    bub("gquem", w(16, 6), m, 660, 540, side=-1)
    put("beto", m, 540, expr="shock", **SHRUG)
    sh(m, B1[16], "garden", cl(540, "beto", 1.45), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(w(16, "nunca"), B1[16], "NUNCA VIU MEU ROSTO"))
    sfx((w(16, 6), "ui_pop", 0.5), (w(16, "rosto"), "laugh_crowd", 0.5))

    # ===================================================================== 17. then he saw his sister holding my hand, and asked for his phone back. Fast (L17)
    t = B0[17]
    m = w(17, 9) - 0.1
    scene(t)
    put("beto", t, 470, expr="love", armR=25)
    put("bruna", t, 610, expr="love", flip=-1, armR=25)
    f.effect(t + 0.1, "hearts", m - t, x=540, y=G - 760, s=1.0)
    sh(t, m, "garden", two(540, z=1.2), two(540, z=1.28), cast=["beto", "bruna"])
    ui(tag(w(17, "mão"), m, "DE MÃO DADA"))
    put("alfredo", m, 540, expr="shock", **PLEAD)
    sh(m, B1[17], "garden", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.45), cast=["alfredo"])
    bub("gvolta", m + 0.05, B1[17], 540, 520)
    ui(pow_(w(17, "rapidinho"), B1[17], "RAPIDINHO!"))
    sfx((m + 0.05, "ui_error", 0.5), (w(17, "rapidinho"), "laugh_crowd", 0.7))

    # ===================================================================== 18. me and Bruna still fly kites every Sunday; not a single phone (L18)
    t = B0[18]
    m = w(18, 12) - 0.1
    scene(t)
    put("beto", t, 400, expr="joy", **KITE)
    put("bruna", t, 680, expr="love", flip=-1)
    kite(t, 720, G - 1150, "beto", 400)
    f.effect(t + 0.2, "hearts", B1[18] - t, x=540, y=G - 800, s=1.0)
    sh(t, m, "garden", two(540, z=1.0), two(540, z=1.05), cast=["beto", "bruna"])
    ui(tag(w(18, "domingo"), m, "TODO DOMINGO"))
    sh(m, B1[18], "garden", two(540, z=1.2), two(540, z=1.26), cast=["beto", "bruna"])
    P["pipa"].at(m, 0, x=-3000)
    ui(tag(w(18, "nenhum"), B1[18], "SEM NENHUM CELULAR"))
    sfx((w(18, "pipa"), "ding", 0.5))

    # ===================================================================== 19. and you, how many hours on your phone today? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "garden", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUANTAS HORAS HOJE?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUANTAS HORAS NO CELULAR?")))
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
