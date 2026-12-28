"""'Lixo', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice lixo && python -m toon2d.beto_voice lixo      word timings
python -m toon2d.lixo --check                                            check_*.jpg
python -m toon2d.lixo                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "lixo")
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
        qfoto=f.prop("qfoto", SX.quadro_foto, x=-3000, y=G, s=1.0, a=1.0, z=-90),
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

    bal("lvamos", "BETO, VAMOS|DANÇAR?")
    bal("lroupa", "QUE ROUPA|FEIA!")
    bal("ldanca", "QUE DANÇA|RIDÍCULA!")
    bal("llixo", "O ALFREDO|É UM LIXO!")
    bal("lfut", "VOCÊ É BOM|NO FUTEBOL.")
    bal("lirma", "VOCÊ TEM UMA IRMÃ|MUITO LEGAL.")
    bal("lbaixo", "SAI PRA LÁ,|BAIXINHO!")
    bal("lelog", "VOCÊ É|MUITO LEGAL!")
    RULES = []
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)
    for k in ("dog", "dog2"):
        P[k].at(0, 0, wag=0.0)
        P[k].at(0.01, END, "lin", wag=END * 3)

    def suj(j, t, n, x, cnt, y=G, s=1.0, d=0.0, e="lin", **kw):
        if d == 0:
            kw.setdefault("mont", 0.0)
            kw.setdefault("k", -1.0)
        P["suj%d" % j].at(t, d, e, x=x, y=y, s=s, hh=H[n], n=float(cnt), **kw)

    def item(k, t, x, y, kind, rot=0.0, s=1.0):
        P["it%d" % k].at(t, 0, x=x, y=y, k=float(kind), rot=rot, s=s)

    def fly(k, t, x0, y0, x1, y1, kind, d=0.3):
        item(k, t, x0, y0, kind, -90)
        P["it%d" % k].at(t, d, "ease", x=x1, y=y1, rot=0.0)

    def drop(k, t, x, y0, kind, d=0.4):
        item(k, t, x, y0, kind)
        P["it%d" % k].at(t, d, "ease", y=G - 30, rot=80.0)

    def dance(n, t0, t1, p=0.45):
        for j in range(int((t1 - t0) / p)):
            A[n].at(t0 + p * j, 0.2, armL=150 if j % 2 else 40, armR=40 if j % 2 else 150, lean=8 if j % 2 else -8)

    def scene(t):
        clear(t)

    # ===================================================================== 0. hook: every rude word sticks a piece of trash on you (L0)
    t = B0[0]
    scene(t)
    put("e5", t, 380, expr="angry", **POINT)
    put("e3", t, 740, expr="shock", flip=-1)
    fly(0, t + 0.1, -100, G - 900, 330, G - 330 * H["e5"], 0)
    suj(0, t, "e5", 380, 0)
    suj(0, w(0, "grosseria"), "e5", 380, 2, d=0.3)
    suj(0, w(0, "gruda"), "e5", 380, 6, d=0.6)
    for wd in ("grosseria", "gruda"):
        f.shake(w(0, wd), 0.25, 9)
    sh(t, B1[0], "street", two(540, z=1.15), two(540, z=1.22), cast=["e5", "e3"])
    RULES.append(rule(0.05, B1[0], "GROSSERIA = LIXO GRUDA"))
    ui(tag(w(0, "gruda"), B1[0], "GRUDA NO CORPO"))
    sfx((t + 0.1, "whoosh", 0.6), (t + 0.4, "ui_pop", 0.5), (w(0, "grosseria"), "ui_pop", 0.5), (w(0, "gruda"), "ui_pop", 0.6))

    # ===================================================================== 1. the bus driver swears so much he's covered in banana peels (L1)
    t = B0[1]
    scene(t)
    P["bus"].at(t, 0, x=700, y=G, s=1.0)
    put("homem", t, 330, expr="angry", **FISTS)
    suj(1, t, "homem", 330, 3, k=0.0)
    suj(1, w(1, "xinga"), "homem", 330, 18, d=w(1, "banana") - w(1, "xinga"), k=0.0)
    sh(t, B1[1], "avenida", two(500, z=1.05), two(460, z=1.12), cast=["homem"])
    ui(tag(w(1, "motorista"), w(1, "coberto"), "O MOTORISTA"))
    ui(tag(w(1, "coberto"), B1[1], "CASCA DE BANANA"))
    sfx((w(1, "xinga"), "ui_error", 0.5), (w(1, "banana"), "laugh_crowd", 0.5))

    # ===================================================================== 2. the supermarket cashier has a sardine can stuck on her forehead (L2)
    t = B0[2]
    m = w(2, "lata") - 0.1
    scene(t)
    put("garota", t, 540, expr="angry")
    sh(t, m, "supermercado", cl(540, "garota", 1.25), cl(540, "garota", 1.32), cast=["garota"])
    ui(tag(w(2, "caixa"), m, "A MOÇA DO CAIXA"))
    put("garota", m, 540, expr="angry")
    fly(0, m, 540, G - 1300, 540, G - 470 * H["garota"], 2, d=0.25)
    f.shake(m + 0.25, 0.25, 10)
    sh(m, B1[2], "supermercado", cl(540, "garota", 1.5), cl(540, "garota", 1.65), cast=["garota"])
    ui(tag(w(2, "sardinha"), B1[2], "LATA NA TESTA"))
    sfx((m + 0.25, "boom", 0.4), (w(2, "testa"), "laugh_crowd", 0.5))

    # ===================================================================== 3. me, Beto: spotless; I say "please" and "thank you" to everyone (L3)
    t = B0[3]
    m = w(3, 8) - 0.1
    scene(t)
    put("beto", t, 540, expr="proud")
    f.effect(w(3, "limpinho"), "sparkle", m - w(3, "limpinho"), x=540, y=G - 300, s=1.2)
    sh(t, m, "street", cl(540, "beto", 1.4), cl(540, "beto", 1.55), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ui(tag(w(3, "limpinho"), m, "LIMPINHO"))
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 380, expr="happy", **POINT)
    put("senhora", m, 720, expr="love", flip=-1)
    sh(m, B1[3], "street", two(540, z=1.15), two(540, z=1.2), cast=["beto", "senhora"])
    ui(tag(w(3, 10), w(3, 13), "POR FAVOR"))
    ui(tag(w(3, 13), B1[3], "OBRIGADO"))
    sfx((w(3, "limpinho"), "ding", 0.6), (w(3, 13), "ding", 0.4))

    # ===================================================================== 4. Alfredo: a walking trash can, a trash bag hanging off his ear (L4)
    t = B0[4]
    m = w(4, 8) - 0.1
    scene(t)
    P["lixo"].at(t, 0, x=820, y=G, s=1.0)
    put("alfredo", t, 400, expr="smug")
    suj(0, t, "alfredo", 400, 22)
    sh(t, m, "street", two(560, z=1.05), two(560, z=1.1), cast=["alfredo"])
    lab(1, w(4, "alfredo"), "ALFREDO", 400, n="alfredo")
    ui(tag(w(4, "lixeira"), m, "LIXEIRA AMBULANTE"))
    ROT[1].at(m, 0, x=-3000)
    P["lixo"].at(m, 0, x=-3000)
    put("alfredo", m, 540, expr="smug")
    suj(0, m, "alfredo", 540, 22)
    item(1, m, 650, G - 400 * H["alfredo"], 4, 20, 1.1)
    sh(m, B1[4], "street", cl(560, "alfredo", 1.5), cl(580, "alfredo", 1.65), cast=["alfredo"])
    ui(tag(w(4, "sacola"), B1[4], "SACOLA NA ORELHA"))
    sfx((w(4, "lixeira"), "laugh_crowd", 0.5), (w(4, "sacola"), "ui_pop", 0.5))

    # ===================================================================== 5. the street dogs follow him wherever he goes (L5)
    t = B0[5]
    scene(t)
    put("alfredo", t, 150, expr="angry", flip=-1)
    A["alfredo"].at(t + 0.05, B1[5] - t - 0.1, "lin", x=760)
    suj(0, t, "alfredo", 150, 22)
    suj(0, t + 0.05, "alfredo", 760, 22, d=B1[5] - t - 0.1)
    for k, x0 in (("dog", -250), ("dog2", -520)):
        P[k].at(t, 0, x=x0, y=G, s=0.8, flip=1)
        P[k].at(t + 0.05, B1[5] - t - 0.1, "lin", x=x0 + 610)
    f.effect(t + 0.2, "speed", B1[5] - t, x=540, y=G - 300, s=1.0)
    sh(t, B1[5], "bairro", two(460, z=0.9), two(560, z=0.95), cast=["alfredo"])
    ui(tag(w(5, "cachorros"), B1[5], "OS CACHORROS SEGUEM"))
    sfx((t + 0.2, "laugh_crowd", 0.5))

    # ===================================================================== 6. the secret: every sincere compliment drops a piece of trash (L6)
    t = B0[6]
    m = w(6, 8) - 0.1
    scene(t)
    put("beto", t, 540, expr="smug", **POINT)
    sh(t, m, "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(w(6, "segredo"), m, "UM SEGREDO"))
    put("e3", m, 380, expr="happy", **POINT)
    put("e5", m, 720, expr="shock", flip=-1)
    suj(0, m, "e5", 720, 6)
    bub("lelog", m + 0.05, w(6, "solta"), 400, 560)
    suj(0, w(6, "solta"), "e5", 720, 5)
    drop(0, w(6, "solta"), 760, G - 300 * H["e5"], 1)
    A["e5"].at(w(6, "solta") + 0.2, 0.2, expr="joy")
    sh(m, B1[6], "praca", two(540, z=1.15), two(540, z=1.2), cast=["e3", "e5"])
    RULES.append(rule(w(6, "elogio"), B1[6], "ELOGIO = LIXO CAI"))
    sfx((m + 0.05, "ui_pop", 0.5), (w(6, "solta"), "ding", 0.6))

    # ===================================================================== 7. the school threw a party and Letícia asked me to dance (L7)
    t = B0[7]
    m = w(7, 7) - 0.1
    scene(t)
    for n, x in (("e1", 250), ("e4", 820)):
        put(n, t, x, expr="joy", flip=1 if x < 540 else -1)
        dance(n, t, m)
    sh(t, m, "party", two(540, z=1.0), two(540, z=1.05), cast=["e1", "e4"])
    ui(tag(w(7, "festa"), m, "FESTA DA ESCOLA"))
    put("leticia", m, 700, expr="love", flip=-1, **POINT)
    put("beto", m, 380, expr="shock")
    A["beto"].at(w(7, "dançar"), 0.2, expr="joy")
    sh(m, B1[7], "party", two(540, z=1.15), two(540, z=1.2), cast=["leticia", "beto"])
    lab(1, w(7, "letícia"), "LETÍCIA", 700, n="leticia")
    ROT[1].at(w(7, "chamou"), 0, x=-3000)
    bub("lvamos", w(7, "chamou"), B1[7], 640, 560, side=-1)
    sfx((w(7, "chamou"), "ui_pop", 0.5))

    # ===================================================================== 8. Alfredo got jealous and started badmouthing everybody (L8)
    t = B0[8]
    m = w(8, 5) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="angry")
    suj(0, t, "alfredo", 540, 22)
    sh(t, m, "party", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.5), cast=["alfredo"])
    ui(tag(w(8, "inveja"), m, "INVEJA"))
    put("alfredo", m, 360, expr="angry", **POINT)
    suj(0, m, "alfredo", 360, 22)
    for n, x in (("e1", 700), ("e4", 920)):
        put(n, m, x, s=0.95, expr="shock", flip=-1)
    sh(m, B1[8], "party", two(600, z=1.0), two(600, z=1.05), cast=["alfredo", "e1", "e4"])
    ui(tag(w(8, "falar"), B1[8], "FALANDO MAL"))
    sfx((m, "ui_error", 0.5))

    # ===================================================================== 9. "What ugly clothes!" a bottle sticks; "What a stupid dance!" a pizza box (L9)
    t = B0[9]
    scene(t)
    put("alfredo", t, 540, expr="angry", **POINT)
    suj(0, t, "alfredo", 540, 22)
    sh(t, B1[9], "party", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    bub("lroupa", t + 0.05, w(9, 3), 760, 520, side=-1)
    fly(0, w(9, 3), 1400, G - 900, 470, G - 300 * H["alfredo"], 1, d=0.25)
    bub("ldanca", w(9, 6), w(9, 9), 760, 520, side=-1)
    fly(1, w(9, 9), -300, G - 900, 590, G - 210 * H["alfredo"], 3, d=0.25)
    for wd in (3, 9):
        f.shake(w(9, wd) + 0.25, 0.2, 8)
    ui(tag(w(9, 3) + 0.25, w(9, 6), "+1 GARRAFA"))
    ui(tag(w(9, 9) + 0.25, B1[9], "+1 CAIXA DE PIZZA"))
    sfx((w(9, 3) + 0.25, "ui_pop", 0.6), (w(9, 9) + 0.25, "ui_pop", 0.6))

    # ===================================================================== 10. every rude word, more trash: in five minutes he was a trash mountain (L10)
    t = B0[10]
    m = w(10, 4) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="angry", **POINT)
    suj(0, t, "alfredo", 540, 24)
    suj(0, t + 0.05, "alfredo", 540, 50, d=m - t - 0.1)
    sh(t, m, "party", cl(540, "alfredo", 1.2), cl(540, "alfredo", 1.25), cast=["alfredo"])
    ui(tag(w(10, "grosseria"), m, "MAIS LIXO"))
    put("alfredo", m, 540, expr="shock")
    suj(0, m, "alfredo", 540, 50)
    P["suj0"].at(w(10, "virou") - 0.3, 0.8, "back", mont=1.0)
    sh(m, B1[10], "party", two(540, z=0.95), two(540, z=1.0), cast=["alfredo"])
    ui(tag(w(10, "cinco"), w(10, "virou"), "5 MINUTOS"))
    ui(pow_(w(10, "montanha"), B1[10], "MONTANHA DE LIXO!"))
    sfx((w(10, "virou"), "boom", 0.6), (w(10, "montanha"), "laugh_crowd", 0.5))

    # ===================================================================== 11. then the garbage truck came... and took Alfredo along (L11)
    t = B0[11]
    m = w(11, "levou") - 0.1
    scene(t)
    P["suj0"].at(t, 0, x=360, y=G, s=1.0, hh=H["alfredo"], n=0.0, mont=1.0)
    P["truck2"].at(t, 0, x=1700, y=G, s=0.9, flip=-1, ph=0.0)
    P["truck2"].at(t + 0.05, w(11, "lixo") - t, "ease", x=850, ph=3.0)
    sh(t, m, "street", two(560, z=0.85), two(560, z=0.9), cast=[])
    ui(tag(w(11, "caminhão"), m, "CAMINHÃO DO LIXO"))
    P["suj0"].at(m, 0, x=-3000)
    P["truck2"].at(m, 0, x=700, ph=0.0)
    P["truck2"].at(m + 0.1, B1[11] - m, "lin", x=-500, ph=6.0)
    put("alfredo", m, 700, y=G - 440, s=0.9, expr="shock", **ARMS_UP)
    A["alfredo"].at(m + 0.1, B1[11] - m, "lin", x=-500)
    f.effect(m + 0.1, "speed", B1[11] - m, x=540, y=G - 300, s=1.0)
    sh(m, B1[11], "street", two(540, z=0.85), two(540, z=0.88), cast=["alfredo"])
    ui(pow_(w(11, "levou"), B1[11], "LEVOU JUNTO!"))
    sfx((t + 0.1, "whoosh", 0.5), (m + 0.1, "whoosh", 0.7), (w(11, "junto"), "laugh_crowd", 0.6))

    # ===================================================================== 12. Letícia laughed: "Alfredo is trash!" and an egg shell stuck on her face (L12)
    t = B0[12]
    m = w(12, 12) - 0.1
    scene(t)
    put("leticia", t, 540, expr="joy", **POINT)
    sh(t, m, "party", cl(540, "leticia", 1.4), cl(540, "leticia", 1.5), cast=["leticia"])
    bub("llixo", w(12, "falou"), m, 760, 520, side=-1)
    put("leticia", m, 540, expr="joy")
    A["leticia"].at(w(12, "grudou"), 0.15, expr="shock")
    fly(0, w(12, "grudou") - 0.25, 1300, G - 1200, 540, G - 380 * H["leticia"], 5, d=0.25)
    f.shake(w(12, "grudou"), 0.25, 10)
    sh(m, B1[12], "party", cl(540, "leticia", 1.6), cl(540, "leticia", 1.75), cast=["leticia"])
    ui(tag(w(12, "casca"), B1[12], "CASCA DE OVO NA CARA"))
    sfx((w(12, "riu"), "laugh_crowd", 0.4), (w(12, "grudou"), "ui_pop", 0.6), (w(12, "dela"), "laugh_crowd", 0.5))

    # ===================================================================== 13. I went to the truck: "You're good at football." A bottle fell (L13)
    t = B0[13]
    scene(t)
    P["truck2"].at(t, 0, x=1080, y=G, s=0.85, flip=-1, ph=0.0)
    put("alfredo", t, 620, expr="sad", flip=-1)
    suj(0, t, "alfredo", 620, 30)
    put("beto", t, 280, expr="happy", **POINT)
    bub("lfut", w(13, 9), B1[13], 400, 560)
    suj(0, w(13, "caiu") - 0.1, "alfredo", 640, 29)
    drop(0, w(13, "caiu") - 0.1, 600, G - 300 * H["alfredo"], 1)
    A["alfredo"].at(w(13, "caiu"), 0.2, expr="shock")
    sh(t, B1[13], "street", two(500, z=1.05), two(480, z=1.12), cast=["alfredo", "beto"])
    ui(tag(w(13, "caiu"), B1[13], "UMA GARRAFA CAIU"))
    sfx((w(13, 9), "ui_pop", 0.5), (w(13, "caiu"), "ding", 0.6))

    # ===================================================================== 14. "You've got a really nice sister." The bag fell off his ear (L14)
    t = B0[14]
    scene(t)
    put("alfredo", t, 540, expr="shock")
    suj(0, t, "alfredo", 540, 29)
    item(1, t, 650, G - 400 * H["alfredo"], 4, 20, 1.1)
    P["it1"].at(w(14, "caiu"), 0.4, "ease", y=G - 40, rot=90.0)
    sh(t, B1[14], "street", cl(560, "alfredo", 1.35), cl(560, "alfredo", 1.45), cast=["alfredo"])
    bub("lirma", t + 0.05, w(14, "caiu"), 540, 500)
    ui(tag(w(14, "caiu"), B1[14], "CAIU A SACOLA"))
    sfx((t + 0.05, "ui_pop", 0.5), (w(14, "caiu"), "ding", 0.6))

    # ===================================================================== 15. every compliment, a piece fell, until Alfredo stood there spotless (L15)
    t = B0[15]
    m = w(15, 8) - 0.1
    scene(t)
    put("alfredo", t, 640, expr="shock", flip=-1)
    put("beto", t, 300, expr="happy", **POINT)
    suj(0, t, "alfredo", 640, 28)
    suj(0, t + 0.05, "alfredo", 640, 10, d=m - t - 0.1)
    for j, tt in enumerate((t + 0.2, t + 0.9, t + 1.6)):
        drop(j % 4, tt, 600 + 30 * j, G - 330 * H["alfredo"], (j * 3) % 9)
    sh(t, m, "street", two(480, z=1.05), two(480, z=1.1), cast=["alfredo", "beto"])
    ui(tag(w(15, "elogio"), m, "CADA ELOGIO"))
    put("alfredo", m, 540, expr="moved")
    suj(0, m, "alfredo", 540, 10)
    suj(0, m + 0.05, "alfredo", 540, 0, d=w(15, "apareceu") - m)
    f.effect(w(15, "limpinho"), "sparkle", B1[15] - w(15, "limpinho"), x=540, y=G - 300, s=1.2)
    sh(m, B1[15], "street", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.45), cast=["alfredo"])
    ui(pow_(w(15, "limpinho"), B1[15], "LIMPINHO!"))
    sfx((t + 0.2, "ui_pop", 0.3), (t + 0.9, "ui_pop", 0.3), (w(15, "limpinho"), "ding", 0.8))

    # ===================================================================== 16. so moved he hugged me; then remembered who he was: "shorty!" (L16)
    t = B0[16]
    m = w(16, 9) - 0.1
    scene(t)
    put("beto", t, 470, expr="shock", **HUG_L)
    put("alfredo", t, 610, expr="moved", **HUG_R)
    f.effect(t + 0.2, "hearts", m - t, x=540, y=G - 760, s=1.0)
    sh(t, m, "street", two(540, z=1.2), two(540, z=1.28), cast=["beto", "alfredo"])
    ui(tag(w(16, "abraço"), m, "UM ABRAÇO"))
    put("beto", m, 350, expr="sad")
    put("alfredo", m, 720, expr="smug", flip=-1, **POINT)
    sh(m, B1[16], "street", two(540, z=1.15), two(540, z=1.2), cast=["beto", "alfredo"])
    bub("lbaixo", w(16, "chamou"), B1[16], 700, 540, side=-1)
    sfx((t + 0.2, "ding", 0.4), (w(16, "chamou"), "ui_error", 0.5))

    # ===================================================================== 17. a rotten watermelon stuck on his head (L17)
    t = B0[17]
    scene(t)
    put("alfredo", t, 540, expr="smug")
    A["alfredo"].at(w(17, "melancia") + 0.2, 0.15, expr="dizzy")
    fly(0, w(17, "melancia") - 0.15, 540, G - 1500, 540, G - 540 * H["alfredo"], 6, d=0.3)
    P["it0"].at(w(17, "melancia") + 0.15, 0, s=1.8)
    f.shake(w(17, "melancia") + 0.15, 0.4, 16)
    f.effect(w(17, "melancia") + 0.2, "stars", B1[17] - w(17, "melancia"), x=540, y=G - 500, s=1.0)
    sh(t, B1[17], "street", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.45), cast=["alfredo"])
    ui(pow_(w(17, "podre"), B1[17], "MELANCIA PODRE!"))
    sfx((w(17, "melancia") + 0.15, "boom", 0.7), (w(17, "cabeça"), "laugh_crowd", 0.7))

    # ===================================================================== 18. I danced with Bruna, his sister; she loves that I never have any trash (L18)
    t = B0[18]
    m = w(18, 9) - 0.1
    scene(t)
    put("beto", t, 380, expr="joy")
    put("bruna", t, 700, expr="love", flip=-1)
    dance("beto", t, B1[18])
    dance("bruna", t + 0.2, B1[18])
    f.effect(w(18, "bruna"), "hearts", B1[18] - w(18, "bruna"), x=540, y=G - 800, s=1.0)
    sh(t, m, "party", two(540, z=1.1), two(540, z=1.15), cast=["beto", "bruna"])
    lab(1, w(18, "bruna"), "BRUNA", 700, n="bruna")
    ui(tag(w(18, "irmã"), m, "IRMÃ DO ALFREDO"))
    ROT[1].at(m, 0, x=-3000)
    sh(m, B1[18], "party", two(540, z=1.25), two(540, z=1.32), cast=["beto", "bruna"])
    ui(tag(w(18, "nunca"), B1[18], "ZERO LIXO"))
    sfx((w(18, "dançar"), "ding", 0.5), (w(18, "nenhum"), "ding", 0.5))

    # ===================================================================== 19. and you, how much trash would be stuck on you today? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "party", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUANTOS LIXOS?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUANTOS LIXOS HOJE?")))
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
