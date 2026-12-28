"""'Espinha', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice espinha && python -m toon2d.beto_voice espinha      word timings
python -m toon2d.espinha --check                                            check_*.jpg
python -m toon2d.espinha                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "espinha")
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
        lago=f.prop("lago", SX.lago, x=-3000, y=G, s=1.0, w=900.0, ph=0.0, z=900),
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

    bal("eastro", "EU JÁ FUI|PRA LUA!")
    bal("ementi", "TÁ BOM...|EU MENTI.")
    bal("edente", "ESCOVOU|OS DENTES?")
    bal("enao", "NÃO, MÃE.")
    bal("erico", "EU SOU RICO!")
    bal("efaixa", "SOU FAIXA PRETA!")
    bal("emodelo", "NAMOREI|UMA MODELO!")
    bal("elindo", "EU TÔ LINDO.")
    bal("egosta", "BETO, VOCÊ|GOSTA DE MIM?")
    bal("egosto", "GOSTO.")
    bal("ebruna", "DESCULPA. EU GOSTO|É DA BRUNA.")
    bal("epronto", "PRONTO?")
    bal("enasci", "EU NASCI|PRONTO.")
    RULES = []

    def pim(j, t, who, x, d=0.0, e="back", s=1.0, **kw):
        P["esp%d" % j].at(t, d, e, x=x, y=G, s=s, hh=H[who], **kw)

    def scene(t):
        clear(t)

    # ===================================================================== 0. hook: every lie you tell pops a pimple on your face (L0)
    t = B0[0]
    scene(t)
    put("e5", t, 380, expr="smug", **POINT)
    put("e3", t, 740, expr="shock", flip=-1)
    pim(0, t, "e5", 380, n=0.0, nariz=0.0, testa=0.0, glow=0.0)
    bub("eastro", t + 0.05, w(0, "nascer"), 400, 700)
    pim(0, t + 0.6, "e5", 380, d=0.2, n=2.0)
    pim(0, w(0, "nascer"), "e5", 380, d=0.3, n=5.0)
    pim(0, w(0, "cara"), "e5", 380, d=0.3, n=8.0)
    for tt in (t + 0.6, w(0, "nascer"), w(0, "cara")):
        f.shake(tt, 0.2, 7)
    sh(t, B1[0], "escola", two(540, z=1.2), two(500, z=1.32), cast=["e5", "e3"])
    RULES.append(rule(0.05, B1[0], "MENTIRA = ESPINHA"))
    sfx((t + 0.6, "ui_pop", 0.6), (w(0, "nascer"), "ui_pop", 0.6), (w(0, "cara"), "ui_pop", 0.6))

    # ===================================================================== 1. the used-car salesman has so many pimples he looks like a strawberry (L1)
    t = B0[1]
    m = w(1, 5) - 0.1
    scene(t)
    P["carro"].at(t, 0, x=760, y=G, s=1.0)
    put("empresario", t, 330, expr="smug", **POINT)
    pim(0, t, "empresario", 330, n=40.0, nariz=0.0, testa=0.0, glow=0.0)
    sh(t, m, "avenida", two(540, z=1.05), two(540, z=1.1), cast=["empresario"])
    ui(tag(w(1, "vendedor"), m, "VENDEDOR DE CARRO"))
    put("empresario", m, 540, expr="smug")
    pim(0, m, "empresario", 540, n=40.0)
    sh(m, B1[1], "avenida", cl(540, "empresario", 1.6), cl(540, "empresario", 1.75), cast=["empresario"])
    ui(tag(w(1, "morango"), B1[1], "PARECE UM MORANGO"))
    sfx((w(1, "morango"), "laugh_crowd", 0.5))

    # ===================================================================== 2. my uncle "caught a two-metre fish": a grape-sized pimple on his nose (L2)
    t = B0[2]
    m = w(2, 12) - 0.1
    scene(t)
    put("pai", t, 540, expr="proud", armL=95, armR=95, elbL=0, elbR=0)
    P["peixe"].at(t, 0, x=540, y=G - 700, s=0.8, flip=1)
    P["peixe"].at(t, 0, ph=0.0)
    P["peixe"].at(t + 0.01, m - t, "lin", ph=(m - t) * 2)
    sh(t, m, "mar", two(540, z=1.05), two(540, z=1.1), cast=["pai"])
    ui(tag(w(2, "tio"), w(2, "pescou"), "O MEU TIO"))
    ui(tag(w(2, "pescou"), m, "UM PEIXE DE 2 METROS"))
    put("pai", m, 540, expr="smug")
    pim(0, m, "pai", 540, n=0.0, nariz=0.0, testa=0.0, glow=0.0)
    pim(0, w(2, "espinha") - 0.1, "pai", 540, d=0.4, nariz=0.45)
    sh(m, B1[2], "mar", cl(540, "pai", 1.7), cl(540, "pai", 1.85), cast=["pai"])
    ui(tag(w(2, "tamanho"), B1[2], "TAMANHO DE UMA UVA"))
    sfx((w(2, "espinha"), "ui_pop", 0.6), (w(2, "uva"), "laugh_crowd", 0.5))

    # ===================================================================== 3. me, Beto: smooth skin; I don't lie even about brushing my teeth (L3)
    t = B0[3]
    m = w(3, 10) - 0.1
    scene(t)
    put("beto", t, 540, expr="proud")
    f.effect(w(3, "lisinha"), "shine", m - w(3, "lisinha"), x=540, y=G - 380, s=1.2)
    sh(t, m, "quarto", cl(540, "beto", 1.5), cl(540, "beto", 1.65), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ui(tag(w(3, "lisinha"), m, "PELE LISINHA"))
    ROT[0].at(m, 0, x=-3000)
    put("mae_beto", m, 720, expr="angry", flip=-1, **POINT)
    put("beto", m, 380, expr="worried", **SHRUG)
    sh(m, B1[3], "bathroom", two(540, z=1.12), two(540, z=1.18), cast=["mae_beto", "beto"])
    bub("edente", w(3, "mãe"), w(3, "escovei") + 0.2, 680, 540, side=-1)
    bub("enao", w(3, "escovei") + 0.2, B1[3], 400, 560)
    ui(tag(w(3, "minto"), B1[3], "NÃO MINTO"))
    sfx((w(3, "lisinha"), "ding", 0.6), (w(3, "mãe"), "ui_pop", 0.4))

    # ===================================================================== 4. Alfredo: "rich", "black belt", "dated a model": his face looks like a map (L4)
    t = B0[4]
    m = w(4, 17) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", **POINT)
    pim(0, t, "alfredo", 540, n=6.0, nariz=0.0, testa=0.0, glow=0.0)
    sh(t, m, "escola", cl(540, "alfredo", 1.25), cl(540, "alfredo", 1.35), cast=["alfredo"])
    lab(1, w(4, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[1].at(w(4, "rico") - 0.3, 0, x=-3000)
    for k, wd, n_ in (("erico", "rico", 12.0), ("efaixa", "faixa", 20.0), ("emodelo", "namorou", 30.0)):
        bub(k, w(4, wd) - 0.3, w(4, wd) + 1.0 if k != "emodelo" else m, 760, 520, side=-1)
        pim(0, w(4, wd), "alfredo", 540, d=0.3, n=n_)
        f.shake(w(4, wd), 0.2, 7)
    put("alfredo", m, 540, expr="smug")
    pim(0, m, "alfredo", 540, n=40.0)
    sh(m, B1[4], "escola", cl(540, "alfredo", 1.7), cl(540, "alfredo", 1.85), cast=["alfredo"])
    ui(tag(w(4, "mapa"), B1[4], "PARECE UM MAPA"))
    sfx((w(4, "rico"), "ui_pop", 0.5), (w(4, "faixa"), "ui_pop", 0.5), (w(4, "namorou"), "ui_pop", 0.5),
        (w(4, "mapa"), "laugh_crowd", 0.5))

    # ===================================================================== 5. but every pimple vanishes the moment you tell the truth (L5)
    t = B0[5]
    scene(t)
    put("e5", t, 540, expr="worried")
    pim(0, t, "e5", 540, n=0.0, nariz=0.7, testa=0.0, glow=0.0)
    bub("ementi", t + 0.1, w(5, "verdade"), 540, 500)
    pim(0, w(5, "verdade"), "e5", 540, d=0.15, e="lin", nariz=0.0)
    A["e5"].at(w(5, "verdade") + 0.1, 0.2, expr="joy")
    f.effect(w(5, "verdade"), "burst", 0.5, x=540, y=G - 365 * H["e5"], s=0.8)
    f.effect(w(5, "verdade") + 0.1, "sparkle", B1[5] - w(5, "verdade"), x=540, y=G - 380, s=1.0)
    sh(t, B1[5], "praca", cl(540, "e5", 1.5), cl(540, "e5", 1.6), cast=["e5"])
    RULES.append(rule(w(5, "verdade"), B1[5], "VERDADE = ESPINHA SOME"))
    sfx((t + 0.1, "ui_pop", 0.4), (w(5, "verdade"), "ding", 0.7))

    # ===================================================================== 6. school photo day: the photo that hangs in the hallway forever (L6)
    t = B0[6]
    m = w(6, 8) - 0.1
    scene(t)
    P["camf"].at(t, 0, x=820, y=G, s=1.0, flip=-1, flash=0.0)
    put("homem", t, 1000, expr="happy", flip=-1)
    for n, x in (("e1", 160), ("e3", 340), ("e4", 520)):
        put(n, t, x, s=0.95, expr="happy")
    P["camf"].at(w(6, "foto"), 0.1, flash=1.0)
    P["camf"].at(w(6, "foto") + 0.15, 0.2, flash=0.0)
    sh(t, m, "escola", two(560, z=0.95), two(560, z=1.0), cast=["homem", "e1", "e3", "e4"])
    ui(tag(w(6, "foto"), m, "DIA DA FOTO"))
    for n in ("homem", "e1", "e3", "e4"):
        gone(n, m)
    P["camf"].at(m, 0, x=-3000)
    sh(m, B1[6], "corredor", two(540, z=1.0), two(540, z=1.05), cast=[])
    ui(tag(w(6, "corredor"), B1[6], "NO CORREDOR PRA SEMPRE"))
    sfx((w(6, "foto"), "zap", 0.4))

    # ===================================================================== 7. Alfredo woke up and told the mirror "I look gorgeous." Another one (L7)
    t = B0[7]
    m = w(7, 10) - 0.1
    scene(t)
    P["mirror"].at(t, 0, x=760, y=G, s=0.8, who="alfredo", expr=0.0)
    put("alfredo", t, 360, expr="smug", flip=1)
    pim(0, t, "alfredo", 360, n=40.0, nariz=0.0, testa=0.0, glow=0.0)
    sh(t, m, "bathroom", two(560, z=1.0), two(560, z=1.05), cast=["alfredo"])
    bub("elindo", w(7, 7), m, 360, 520)
    put("alfredo", m, 540, expr="shock")
    pim(0, m, "alfredo", 540, n=40.0, nariz=0.0)
    pim(0, w(7, "nasceu"), "alfredo", 540, d=0.3, nariz=0.35)
    f.shake(w(7, "nasceu"), 0.2, 8)
    sh(m, B1[7], "bathroom", cl(540, "alfredo", 1.7), cl(540, "alfredo", 1.85), cast=["alfredo"])
    ui(pow_(w(7, "nasceu"), B1[7], "+1 ESPINHA!"))
    sfx((w(7, 7), "ui_pop", 0.4), (w(7, "nasceu"), "ui_pop", 0.7))

    # ===================================================================== 8. in the photo line Letícia asked if I liked her; I was afraid to say no (L8)
    t = B0[8]
    m = w(8, 11) - 0.1
    scene(t)
    put("leticia", t, 700, expr="love", flip=-1)
    put("beto", t, 380, expr="worried")
    put("e1", t, 1000, s=0.9, expr="neutral", flip=-1)
    sh(t, m, "escola", two(560, z=1.12), two(560, z=1.18), cast=["leticia", "beto", "e1"])
    lab(1, w(8, "letícia"), "LETÍCIA", 700, n="leticia")
    ROT[1].at(w(8, "perguntou"), 0, x=-3000)
    bub("egosta", w(8, "perguntou"), m, 660, 540, side=-1)
    put("beto", m, 540, expr="worried")
    sh(m, B1[8], "escola", cl(540, "beto", 1.5), cl(540, "beto", 1.6), cast=["beto"])
    f.effect(m + 0.1, "sweat", B1[8] - m, x=600, y=G - 450, s=1.0)
    ui(tag(w(8, "medo"), B1[8], "MEDO DE FALAR NÃO"))
    sfx((w(8, "perguntou"), "ui_pop", 0.5))

    # ===================================================================== 9. I said "I do." and felt something growing right on the tip of my nose (L9)
    t = B0[9]
    m = w(9, 3) - 0.1
    scene(t)
    put("beto", t, 380, expr="worried")
    put("leticia", t, 700, expr="love", flip=-1)
    sh(t, m, "escola", two(540, z=1.15), two(540, z=1.2), cast=["beto", "leticia"])
    bub("egosto", w(9, 2), m, 400, 560)
    put("beto", m, 540, expr="shock")
    pim(0, m, "beto", 540, n=0.0, nariz=0.0, testa=0.0, glow=0.0)
    pim(0, w(9, "crescendo") - 0.2, "beto", 540, d=1.2, e="lin", nariz=0.35)
    sh(m, B1[9], "escola", cl(540, "beto", 1.9), cl(540, "beto", 2.1), cast=["beto"])
    ui(tag(w(9, "ponta"), B1[9], "NA PONTA DO NARIZ"))
    sfx((w(9, 2), "ui_pop", 0.4), (w(9, "crescendo"), "whoosh", 0.4))

    # ===================================================================== 10. a giant pimple. Red. Shining. One minute to the photo (L10)
    t = B0[10]
    m = w(10, 5) - 0.1
    scene(t)
    put("beto", t, 540, expr="shock")
    pim(0, t, "beto", 540, n=0.0, nariz=0.35, testa=0.0, glow=0.0)
    pim(0, w(10, "gigante") - 0.2, "beto", 540, d=0.4, nariz=1.0)
    pim(0, w(10, "brilhando") - 0.1, "beto", 540, d=0.3, e="lin", glow=1.0)
    f.shake(w(10, "gigante"), 0.3, 10)
    sh(t, m, "escola", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    ui(tag(w(10, "gigante"), w(10, "vermelha"), "GIGANTE"))
    ui(tag(w(10, "vermelha"), w(10, "brilhando"), "VERMELHA"))
    ui(tag(w(10, "brilhando"), m, "BRILHANDO"))
    put("beto", m, 380, expr="shock")
    pim(0, m, "beto", 380, nariz=1.0, glow=1.0)
    P["camf"].at(m, 0, x=820, y=G, s=1.0, flip=-1, flash=0.0)
    P["clock"].at(m, 0, x=540, y=G - 1050, s=0.8, txt="00:59", col=0xFF3B3B)
    sh(m, B1[10], "escola", two(560, z=1.05), two(560, z=1.1), cast=["beto"])
    ui(tag(w(10, "minuto"), B1[10], "FALTA 1 MINUTO"))
    sfx((w(10, "gigante"), "boom", 0.5), (w(10, "brilhando"), "ding", 0.5))

    # ===================================================================== 11. choose: the pimple forever in the photo, or tell the truth (L11)
    t = B0[11]
    m = w(11, 12) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried")
    pim(0, t, "beto", 540, n=0.0, nariz=1.0, testa=0.0, glow=1.0)
    A["beto"].at(t + 0.1, 0.3, x=470)
    A["beto"].at(m, 0.3, x=610)
    sh(t, B1[11], "escola", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    P["esp0"].at(t + 0.1, 0.3, x=470)
    P["esp0"].at(m, 0.3, x=610)
    ui(tag(w(11, "escolher"), w(11, "ficar"), "ESCOLHER"))
    ui(tag(w(11, "ficar"), m, "ESPINHA PRA SEMPRE?"))
    ui(tag(m + 0.1, B1[11], "OU FALAR A VERDADE?"))
    sfx((w(11, "ficar"), "ui_pop", 0.4), (m + 0.1, "ui_pop", 0.4))

    # ===================================================================== 12. I looked at Letícia: "Sorry. It's Bruna I like." (L12)
    t = B0[12]
    scene(t)
    put("beto", t, 380, expr="neutral")
    pim(0, t, "beto", 380, n=0.0, nariz=1.0, testa=0.0, glow=1.0)
    put("leticia", t, 700, expr="love", flip=-1)
    A["leticia"].at(w(12, "bruna"), 0.2, expr="shock")
    sh(t, B1[12], "escola", two(540, z=1.15), two(540, z=1.22), cast=["beto", "leticia"])
    bub("ebruna", w(12, 7), B1[12], 420, 540)
    sfx((w(12, 7), "ui_pop", 0.5), (w(12, "bruna"), "ui_error", 0.4))

    # ===================================================================== 13. Poof! the pimple vanished at once; my face was smooth again (L13)
    t = B0[13]
    scene(t)
    put("beto", t, 540, expr="shock")
    pim(0, t, "beto", 540, n=0.0, nariz=1.0, testa=0.0, glow=1.0)
    pim(0, t + 0.1, "beto", 540, d=0.12, e="lin", nariz=0.0, glow=0.0)
    A["beto"].at(t + 0.3, 0.2, expr="joy")
    f.effect(t + 0.1, "burst", 0.6, x=540, y=G - 365 * H["beto"], s=1.0)
    f.effect(t + 0.3, "sparkle", B1[13] - t, x=540, y=G - 380, s=1.1)
    sh(t, B1[13], "escola", cl(540, "beto", 1.6), cl(540, "beto", 1.75), cast=["beto"])
    ui(pow_(t + 0.1, w(13, "minha"), "PUF!"))
    ui(tag(w(13, "lisinha"), B1[13], "LISINHA DE NOVO"))
    sfx((t + 0.1, "boom", 0.6), (t + 0.3, "ding", 0.6))

    # ===================================================================== 14. Bruna, Alfredo's sister, right behind in line, blushed: not a pimple (L14)
    t = B0[14]
    m = w(14, 12) - 0.1
    scene(t)
    put("beto", t, 330, expr="joy")
    put("bruna", t, 740, expr="shock", flip=-1)
    sh(t, m, "escola", two(540, z=1.1), two(540, z=1.15), cast=["beto", "bruna"])
    lab(1, w(14, "bruna"), "BRUNA", 740, n="bruna")
    ui(tag(w(14, "irmã"), m, "IRMÃ DO ALFREDO"))
    ROT[1].at(m, 0, x=-3000)
    put("bruna", m, 540, expr="love")
    f.effect(m + 0.1, "hearts", B1[14] - m, x=540, y=G - 760, s=1.0)
    sh(m, B1[14], "escola", cl(540, "bruna", 1.6), cl(540, "bruna", 1.7), cast=["bruna"])
    ui(tag(w(14, "vermelha"), w(14, "mas"), "FICOU VERMELHA"))
    ui(tag(w(14, "mas"), B1[14], "NÃO ERA ESPINHA"))
    sfx((w(14, "vermelha"), "ding", 0.6))

    # ===================================================================== 15. Alfredo's turn. "Ready?" asked the photographer. "Born ready." (L15)
    t = B0[15]
    m = w(15, 10) - 0.1
    scene(t)
    P["camf"].at(t, 0, x=700, y=G, s=1.0, flip=-1, flash=0.0)
    put("homem", t, 900, expr="happy", flip=-1)
    put("alfredo", t, 280, expr="smug")
    pim(0, t, "alfredo", 280, n=40.0, nariz=0.35, testa=0.0, glow=0.0)
    sh(t, m, "escola", two(560, z=1.0), two(560, z=1.05), cast=["homem", "alfredo"])
    ui(tag(w(15, "vez"), w(15, "pronto"), "A VEZ DO ALFREDO"))
    bub("epronto", w(15, "pronto") - 0.2, m, 860, 520, side=-1)
    gone("homem", m)
    P["camf"].at(m, 0, x=-3000)
    put("alfredo", m, 540, expr="smug", **FISTS)
    pim(0, m, "alfredo", 540, n=40.0, nariz=0.35)
    sh(m, B1[15], "escola", cl(540, "alfredo", 1.45), cl(540, "alfredo", 1.55), cast=["alfredo"])
    bub("enasci", w(15, 13), B1[15], 760, 520, side=-1)
    sfx((w(15, "pronto"), "ui_pop", 0.4), (w(15, 13), "ui_pop", 0.5))

    # ===================================================================== 16. the biggest pimple in history, on his forehead: the only thing in the photo (L16)
    t = B0[16]
    m = w(16, 9) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug")
    pim(0, t, "alfredo", 540, n=40.0, nariz=0.35, testa=0.0, glow=0.0)
    pim(0, w(16, "apareceu") - 0.2, "alfredo", 540, d=0.6, testa=1.0, glow=1.0)
    A["alfredo"].at(w(16, "testa"), 0.2, expr="shock")
    f.shake(w(16, "apareceu"), 0.4, 14)
    sh(t, m, "escola", cl(540, "alfredo", 1.15), cl(540, "alfredo", 1.25), cast=["alfredo"])
    ui(pow_(w(16, "maior"), m, "A MAIOR DA HISTÓRIA!"))
    gone("alfredo", m)
    P["esp0"].at(m, 0, x=-3000)
    P["qfoto"].at(m, 0, x=540, y=G - 300, s=1.7, a=1.0, aviso=0.0)
    sh(m, B1[16], "corredor", two(540, z=1.0), two(540, z=1.05), cast=[])
    f.effect(m, "burst", 0.5, x=540, y=G - 500, s=1.6)
    ui(tag(w(16, "única"), B1[16], "SÓ SAIU A ESPINHA"))
    sfx((w(16, "apareceu"), "boom", 0.7), (m, "zap", 0.5), (w(16, "foto"), "laugh_crowd", 0.6))

    # ===================================================================== 17. the photo still hangs in the hallway; the school uses it as a warning (L17)
    t = B0[17]
    m = w(17, 8) - 0.1
    scene(t)
    P["qfoto"].at(t, 0, x=540, y=G - 560, s=1.0, a=1.0, aviso=0.0)
    for n, x in (("e1", 250), ("e4", 830)):
        put(n, t, x, s=0.95, expr="joy", flip=1 if x < 540 else -1, **POINT)
    sh(t, m, "corredor", two(540, z=1.0), two(540, z=1.05), cast=["e1", "e4"])
    ui(tag(w(17, "hoje"), m, "ATÉ HOJE NO CORREDOR"))
    P["qfoto"].at(m, 0, x=540, y=G - 400, s=1.3, aviso=1.0)
    sh(m, B1[17], "corredor", two(540, z=1.15), two(540, z=1.2), cast=[])
    ui(tag(w(17, "aviso"), B1[17], "O AVISO DA ESCOLA"))
    sfx((t + 0.3, "laugh_crowd", 0.5), (w(17, 13), "ding", 0.5))

    # ===================================================================== 18. and my photo? me next to Bruna, smiling, not a single pimple (L18)
    t = B0[18]
    m = w(18, 11) - 0.1
    scene(t)
    put("beto", t, 450, expr="joy")
    put("bruna", t, 630, expr="love", flip=-1)
    f.effect(w(18, "bruna"), "hearts", B1[18] - w(18, "bruna"), x=540, y=G - 800, s=1.0)
    sh(t, m, "escola", two(540, z=1.25), two(540, z=1.32), cast=["beto", "bruna"])
    ui(tag(w(18, "minha"), m, "A MINHA FOTO"))
    f.effect(m, "shine", 0.6, x=540, y=G - 400, s=1.6)
    sh(m, B1[18], "escola", two(540, z=1.4), two(540, z=1.48), cast=["beto", "bruna"])
    ui(tag(w(18, "nenhuma"), B1[18], "SEM NENHUMA ESPINHA"))
    sfx((m, "zap", 0.5), (w(18, "espinha"), "ding", 0.5))

    # ===================================================================== 19. and you, how many pimples would you have today? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "escola", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUANTAS ESPINHAS?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUANTAS ESPINHAS HOJE?")))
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
