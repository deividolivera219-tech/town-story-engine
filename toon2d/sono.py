"""'Sono', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice sono && python -m toon2d.beto_voice sono      word timings
python -m toon2d.sono --check                                            check_*.jpg
python -m toon2d.sono                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "sono")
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

    bal("schato", "E AÍ EU FUI NO|MERCADO, E AÍ...")
    bal("sprof", "HOJE, NA HISTÓRIA...")
    bal("spraia", "AÍ NA PRAIA, EU|PASSEI PROTETOR...")
    bal("scabelo", "O MEU CABELO É|O MAIS LINDO...")
    bal("soi", "OI, SENHORA!")
    bal("smexe", "NINGUÉM|SE MEXE!")
    bal("sdoce", "ME DÁ TODO|O PÃO DOCE!")
    bal("sconta", "ALFREDO, COMO VOCÊ|ARRUMA O CABELO?")
    bal("smolho", "ENTÃO, PRIMEIRO EU MOLHO|O LADO ESQUERDO...")
    bal("sgenial", "QUE IDEIA|GENIAL!")
    bal("sdireito", "...E DEPOIS O|LADO DIREITO...")
    RULES = []
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)
    PHONE = dict(hold=BZ.celular, **HOLD)
    SLEEP = dict(expr="dizzy", tilt=14, armL=10, armR=10)
    FLOOR = {k: v for k, v in LIE.items() if k not in ("expr",)}

    def zz(k, t0, t1, x, y):
        key = "zz" if k == 0 else "zz%d" % k
        P[key].at(t0, 0, x=x, y=y, ph=0.0, a=1.0)
        P[key].at(t0, t1 - t0, "lin", ph=(t1 - t0) * 1.2)
        P[key].at(t1, 0, x=-3000)

    def nod(n, t, x, k, t1):
        """n nods off at t: head drops, eyes swirl, zzz rises."""
        A[n].at(t, 0.3, **SLEEP)
        zz(k, t + 0.2, t1, x + 40, G - 560 * H[n])

    def shiver(n, t0, t1, p=0.12):
        for j in range(int((t1 - t0) / p)):
            A[n].at(t0 + p * j, 0.06, lean=4 if j % 2 else -4)

    def scene(t):
        clear(t)

    # ===================================================================== 0. hook: boring people put others to sleep; the more boring, the faster (L0)
    t = B0[0]
    m = w(0, 9) - 0.1
    scene(t)
    put("e5", t, 380, expr="happy", **POINT)
    put("e3", t, 720, expr="neutral", flip=-1)
    bub("schato", t + 0.05, m, 400, 560)
    nod("e3", t + 0.6, 720, 0, m)
    sh(t, m, "praca", two(540, z=1.15), two(540, z=1.22), cast=["e5", "e3"])
    RULES.append(rule(0.05, B1[0], "CHATO = DÁ SONO"))
    ui(tag(w(0, "dormirem"), m, "AS PESSOAS DORMEM"))
    put("e5", m, 300, expr="happy", **POINT)
    for n, x, k in (("e1", 560, 1), ("e4", 820, 2)):
        put(n, m, x, s=0.95, expr="neutral", flip=-1)
        A[n].at(w(0, "apagam") - 0.2 + 0.2 * k, 0.3, y=G + 80, **{kk: v for kk, v in FLOOR.items() if kk != "y"})
    sh(m, B1[0], "praca", two(560, z=1.0), two(560, z=1.05), cast=["e5", "e1", "e4"])
    ui(pow_(w(0, "apagam"), B1[0], "APAGAM!"))
    sfx((t + 0.6, "ui_pop", 0.4), (w(0, "apagam"), "boom", 0.5), (w(0, "apagam") + 0.2, "boom", 0.4))

    # ===================================================================== 1. the history teacher says three words and the whole class snores (L1)
    t = B0[1]
    m = w(1, 7) - 0.1
    scene(t)
    put("homem", t, 540, expr="happy", **POINT)
    sh(t, m, "classroom", cl(540, "homem", 1.35), cl(540, "homem", 1.45), cast=["homem"])
    bub("sprof", t + 0.1, m, 540, 520)
    ui(tag(w(1, "três"), m, "3 PALAVRAS"))
    for n, x, k in (("e1", 230, 0), ("e3", 540, 1), ("e4", 850, 2)):
        put(n, m, x, s=0.95, **SLEEP)
        zz(k, m + 0.05 * k, B1[1], x + 40, G - 540)
    sh(m, B1[1], "classroom", two(540, z=1.0), two(540, z=1.05), cast=["e1", "e3", "e4"])
    ui(tag(w(1, "roncando"), B1[1], "SALA INTEIRA RONCANDO"))
    sfx((m, "laugh_crowd", 0.4))

    # ===================================================================== 2. my uncle told us about his beach trip: the dog slept with its eyes open (L2)
    t = B0[2]
    m = w(2, 9) - 0.1
    scene(t)
    put("pai", t, 540, expr="happy", **POINT)
    sh(t, m, "sala_casa", cl(540, "pai", 1.35), cl(540, "pai", 1.45), cast=["pai"])
    bub("spraia", t + 0.1, m, 540, 520)
    ui(tag(w(2, "tio"), m, "O MEU TIO"))
    P["rex"].at(m, 0, x=540, y=G, s=1.3, flip=1, pose="stand", face="happy")
    zz(0, m, B1[2], 620, G - 420)
    sh(m, B1[2], "sala_casa", two(540, z=1.3), two(540, z=1.4), cast=[])
    gone("pai", m)
    ui(tag(w(2, "dormiu"), B1[2], "DORMIU DE OLHO ABERTO"))
    sfx((w(2, "cachorro"), "laugh_crowd", 0.5))

    # ===================================================================== 3. me, Beto: when I talk, everyone stays awake; I tell things fast (L3)
    t = B0[3]
    m = w(3, 12) - 0.1
    scene(t)
    put("beto", t, 330, expr="joy", **POINT)
    for n, x in (("e1", 650), ("e3", 880)):
        put(n, t, x, s=0.95, expr="joy", flip=-1)
    sh(t, m, "praca", two(560, z=1.05), two(560, z=1.1), cast=["beto", "e1", "e3"])
    lab(0, w(3, "beto"), "BETO", 330)
    ui(tag(w(3, "acordado"), m, "TODO MUNDO ACORDADO"))
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 540, expr="happy")
    f.effect(m + 0.1, "speed", B1[3] - m, x=540, y=G - 300, s=1.0)
    sh(m, B1[3], "praca", cl(540, "beto", 1.45), cl(540, "beto", 1.55), cast=["beto"])
    ui(tag(w(3, "rapidinho"), B1[3], "RAPIDINHO"))
    sfx((w(3, "acordado"), "ding", 0.5), (w(3, "rapidinho"), "whoosh", 0.5))

    # ===================================================================== 4. Alfredo: the most boring guy in town; 40 minutes about his own hair (L4)
    t = B0[4]
    m = w(4, 10) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug")
    sh(t, m, "bairro", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.5), cast=["alfredo"])
    lab(1, w(4, "alfredo"), "ALFREDO", 540, n="alfredo")
    ui(tag(w(4, "chato"), m, "O MAIS CHATO DA CIDADE"))
    ROT[1].at(m, 0, x=-3000)
    put("alfredo", m, 360, expr="smug", armR=160, elbR=40)
    put("e3", m, 720, s=0.95, **SLEEP)
    zz(0, m + 0.3, B1[4], 760, G - 540)
    sh(m, B1[4], "bairro", two(540, z=1.1), two(540, z=1.15), cast=["alfredo", "e3"])
    bub("scabelo", m + 0.05, B1[4], 380, 560)
    ui(tag(w(4, "quarenta"), B1[4], "40 MINUTOS"))
    sfx((m + 0.05, "ui_pop", 0.4))

    # ===================================================================== 5. he said hi to a lady at the bus stop: she slept standing, missed 3 buses (L5)
    t = B0[5]
    m = w(5, 12) - 0.1
    scene(t)
    P["poste"].at(t, 0, x=900, y=G, s=1.0)
    put("alfredo", t, 330, expr="happy", armR=150, elbR=10)
    put("senhora", t, 700, expr="neutral", flip=-1)
    bub("soi", w(5, "oi") - 0.1, m, 360, 560)
    nod("senhora", w(5, "senhora"), 700, 0, B1[5])
    sh(t, m, "avenida", two(560, z=1.1), two(560, z=1.15), cast=["alfredo", "senhora"])
    ui(tag(w(5, "ponto"), m, "NO PONTO DE ÔNIBUS"))
    gone("alfredo", m)
    put("senhora", m, 300, **SLEEP)
    zz(0, m, B1[5], 340, G - 540)
    d3 = (B1[5] - m) / 3
    P["bus"].at(m, 0, x=1700, y=G, s=1.0)
    for j in range(3):
        P["bus"].at(m + d3 * j, 0, x=1700)
        P["bus"].at(m + d3 * j, d3 * 0.3, "ease", x=650)
        P["bus"].at(m + d3 * j + d3 * 0.6, d3 * 0.38, "ease", x=-900)
        ui(tag(m + d3 * j + 0.2, m + d3 * (j + 1), "PERDEU %d ÔNIBUS" % (j + 1)))
    sh(m, B1[5], "avenida", two(540, z=0.95), two(540, z=1.0), cast=["senhora"])
    sfx((m + 0.2, "whoosh", 0.5), (m + d3 + 0.2, "whoosh", 0.5), (m + 2 * d3 + 0.2, "whoosh", 0.5))

    # ===================================================================== 6. one day I was at the bakery with Bruna, Alfredo's sister, buying bread (L6)
    t = B0[6]
    m = w(6, 9) - 0.1
    scene(t)
    put("chef", t, 820, expr="happy", flip=-1)
    put("beto", t, 280, expr="happy")
    put("bruna", t, 520, expr="happy", flip=-1)
    sh(t, m, "bakery", two(560, z=1.0), two(560, z=1.05), cast=["chef", "beto", "bruna"])
    ui(tag(w(6, "padaria"), w(6, "bruna"), "NA PADARIA"))
    lab(1, w(6, "bruna"), "BRUNA", 520, n="bruna")
    ROT[1].at(m, 0, x=-3000)
    put("beto", m, 380, expr="joy", hold=PB.pao, **HOLD)
    put("bruna", m, 700, expr="love", flip=-1)
    sh(m, B1[6], "bakery", two(540, z=1.15), two(540, z=1.2), cast=["beto", "bruna"])
    ui(tag(w(6, "irmã"), B1[6], "IRMÃ DO ALFREDO"))
    sfx((w(6, "pão"), "ding", 0.4))

    # ===================================================================== 7. a masked robber came in: "Nobody move! Give me all the sweet bread!" (L7)
    t = B0[7]
    m = w(7, 9) - 0.1
    scene(t)
    P["door"].at(t, 0, x=300, y=G, s=1.0, lock=0.0, open=1.0)
    put("ladrao", t, -200, expr="angry", **POINT)
    A["ladrao"].at(t + 0.05, 0.5, "ease", x=420)
    P["masc"].at(t, 0, x=-200, y=G, s=1.0, hh=H["ladrao"])
    P["masc"].at(t + 0.05, 0.5, "ease", x=420)
    f.shake(t + 0.4, 0.3, 12)
    sh(t, m, "bakery", two(540, z=1.1), two(540, z=1.16), cast=["ladrao"])
    ui(tag(w(7, "ladrão"), w(7, 6), "UM LADRÃO DE MÁSCARA"))
    bub("smexe", w(7, 6), m, 640, 520, side=-1)
    put("ladrao", m, 540, expr="angry", **FISTS)
    P["masc"].at(m, 0, x=540)
    sh(m, B1[7], "bakery", cl(540, "ladrao", 1.4), cl(540, "ladrao", 1.5), cast=["ladrao"])
    bub("sdoce", m + 0.05, B1[7], 760, 520, side=-1)
    sfx((t + 0.1, "door_open", 0.5), (t + 0.4, "boom", 0.5), (w(7, 6), "ui_error", 0.5))

    # ===================================================================== 8. everyone froze; the baker trembling behind the counter (L8)
    t = B0[8]
    m = w(8, 4) - 0.1
    scene(t)
    put("beto", t, 380, expr="shock", **ARMS_UP)
    put("bruna", t, 700, expr="shock", flip=-1, **ARMS_UP)
    sh(t, m, "bakery", two(540, z=1.15), two(540, z=1.2), cast=["beto", "bruna"])
    ui(tag(w(8, "paralisado"), m, "PARALISADOS"))
    put("chef", m, 540, expr="worried", **ARMS_UP)
    shiver("chef", m, B1[8])
    f.effect(m + 0.1, "sweat", B1[8] - m, x=600, y=G - 480, s=1.0)
    sh(m, B1[8], "bakery", cl(540, "chef", 1.4), cl(540, "chef", 1.5), cast=["chef"])
    ui(tag(w(8, "padeiro"), B1[8], "O PADEIRO TREMENDO"))
    sfx((m, "ui_error", 0.4))

    # ===================================================================== 9. then I had an idea: grabbed my phone and called Alfredo (L9)
    t = B0[9]
    m = w(9, 5) - 0.1
    scene(t)
    put("beto", t, 540, expr="smug")
    f.effect(w(9, "ideia"), "shine", m - w(9, "ideia"), x=540, y=G - 650, s=1.0)
    sh(t, m, "bakery", cl(540, "beto", 1.45), cl(540, "beto", 1.55), cast=["beto"])
    ui(pow_(w(9, "ideia"), m, "UMA IDEIA!"))
    put("beto", m, 540, expr="smug", **PHONE)
    sh(m, B1[9], "bakery", cl(560, "beto", 1.35), cl(560, "beto", 1.45), cast=["beto"])
    ui(tag(w(9, "liguei"), B1[9], "LIGANDO PRO ALFREDO"))
    sfx((w(9, "ideia"), "ding", 0.7), (w(9, "liguei"), "ui_pop", 0.5))

    # ===================================================================== 10. "Alfredo, tell me how you do your hair." and put it on speaker (L10)
    t = B0[10]
    scene(t)
    put("beto", t, 540, expr="smug", **PHONE)
    sh(t, B1[10], "bakery", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    bub("sconta", w(10, 1), w(10, "coloquei"), 540, 520)
    ui(tag(w(10, "viva-voz"), B1[10], "NO VIVA-VOZ"))
    sfx((w(10, 1), "ui_pop", 0.4), (w(10, "viva-voz"), "ding", 0.5))

    # ===================================================================== 11. Alfredo began: "So, first I wet the left side..." (L11)
    t = B0[11]
    scene(t)
    put("alfredo", t, 540, expr="happy", **PHONE)
    sh(t, B1[11], "quarto", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.45), cast=["alfredo"])
    bub("smolho", w(11, 3), B1[11], 540, 520)
    ui(tag(w(11, "alfredo"), w(11, 3), "O ALFREDO COMEÇOU"))
    sfx((w(11, 3), "ui_pop", 0.4))

    # ===================================================================== 12. 10 s: yawned. 20: sat on the floor. 30: snoring, hugging the bread bag (L12)
    t = B0[12]
    m = w(12, 6) - 0.1
    m2 = w(12, 11) - 0.1
    scene(t)
    put("ladrao", t, 540, expr="angry")
    P["masc"].at(t, 0, x=540, y=G, s=1.0, hh=H["ladrao"])
    A["ladrao"].at(w(12, "bocejou") - 0.1, 0.3, expr="shock", armL=150, armR=150, elbL=60, elbR=60)
    sh(t, m, "bakery", cl(540, "ladrao", 1.4), cl(540, "ladrao", 1.5), cast=["ladrao"])
    ui(tag(w(12, "dez"), m, "10 SEGUNDOS: BOCEJOU"))
    put("ladrao", m, 540, expr="dizzy", tilt=12)
    P["masc"].at(m, 0, x=540, y=G)
    A["ladrao"].at(w(12, "sentou"), 0.3, y=G + 70, squash=0.8, lean=-8)
    P["masc"].at(w(12, "sentou"), 0.3, y=G + 70)
    sh(m, m2, "bakery", two(540, z=1.15), two(540, z=1.2), cast=["ladrao"])
    ui(tag(w(12, "vinte"), m2, "20: SENTOU NO CHÃO"))
    P["masc"].at(m2, 0, x=-3000)
    put("ladrao", m2, 820, y=G - 10, **{k: v for k, v in FLOOR.items() if k != "y"})
    P["saco"].at(m2, 0, x=560, y=G + 40, s=0.8)
    zz(0, m2 + 0.1, B1[12], 420, G - 200)
    sh(m2, B1[12], "bakery", two(540, z=1.05), two(540, z=1.1), cast=["ladrao"])
    ui(tag(w(12, "trinta"), B1[12], "30: RONCANDO"))
    sfx((w(12, "bocejou"), "ui_pop", 0.4), (w(12, "sentou"), "boom", 0.3), (w(12, "roncando"), "laugh_crowd", 0.5))

    # ===================================================================== 13. the police came and took him away asleep; no handcuffs needed (L13)
    t = B0[13]
    scene(t)
    P["pol"].at(t, 0, x=1500, y=G, s=0.9, flip=-1, siren=0.0)
    P["pol"].at(t + 0.05, 0.8, "ease", x=820)
    put("policial", t, 380, expr="happy", **ARMS_UP)
    put("ladrao", t, 700, y=G - 470, z=50, **{k: v for k, v in FLOOR.items() if k != "y"})
    zz(0, t + 0.2, B1[13], 300, G - 700)
    sh(t, B1[13], "street", two(560, z=1.0), two(560, z=1.05), cast=["policial", "ladrao"])
    ui(tag(w(13, "polícia"), w(13, "nem"), "LEVOU ELE DORMINDO"))
    ui(tag(w(13, "nem"), B1[13], "NEM PRECISOU DE ALGEMA"))
    sfx((t + 0.1, "whoosh", 0.5), (w(13, "algema"), "laugh_crowd", 0.5))

    # ===================================================================== 14. Bruna looked at me: "What a genius idea!" and kissed my cheek (L14)
    t = B0[14]
    m = w(14, 10) - 0.1
    scene(t)
    put("beto", t, 380, expr="happy")
    put("bruna", t, 700, expr="love", flip=-1)
    sh(t, m, "bakery", two(540, z=1.15), two(540, z=1.2), cast=["beto", "bruna"])
    bub("sgenial", w(14, 7), m, 680, 540, side=-1)
    put("beto", m, 480, expr="love")
    put("bruna", m, 610, expr="love", flip=-1, lean=-12)
    f.effect(w(14, "beijo"), "hearts", B1[14] - w(14, "beijo"), x=540, y=G - 760, s=1.0)
    sh(m, B1[14], "bakery", two(540, z=1.3), two(540, z=1.38), cast=["beto", "bruna"])
    ui(tag(w(14, "beijo"), B1[14], "BEIJO NA BOCHECHA"))
    sfx((w(14, 7), "ui_pop", 0.4), (w(14, "beijo"), "ding", 0.7))

    # ===================================================================== 15. the problem: Alfredo kept talking on the phone (L15)
    t = B0[15]
    m = w(15, 4) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried", **PHONE)
    sh(t, m, "bakery", cl(560, "beto", 1.35), cl(560, "beto", 1.45), cast=["beto"])
    ui(tag(w(15, "problema"), m, "O PROBLEMA"))
    put("alfredo", m, 540, expr="happy", **PHONE)
    sh(m, B1[15], "quarto", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.45), cast=["alfredo"])
    bub("sdireito", m + 0.05, B1[15], 540, 520)
    ui(tag(w(15, "continuou"), B1[15], "CONTINUOU FALANDO"))
    sfx((w(15, "problema"), "ui_error", 0.4), (m + 0.05, "ui_pop", 0.4))

    # ===================================================================== 16. the police slept, the baker slept; the robber woke, saw that... slept again (L16)
    t = B0[16]
    m = w(16, 3) - 0.1
    m2 = w(16, 6) - 0.1
    m3 = w(16, 13) - 0.1
    scene(t)
    put("policial", t, 540, **SLEEP)
    zz(0, t + 0.1, m, 580, G - 560)
    sh(t, m, "street", cl(540, "policial", 1.3), cl(540, "policial", 1.4), cast=["policial"])
    ui(tag(w(16, "policiais"), m, "OS POLICIAIS DORMIRAM"))
    gone("policial", m)
    put("chef", m, 540, **SLEEP)
    zz(0, m + 0.1, m2, 580, G - 560)
    sh(m, m2, "bakery", cl(540, "chef", 1.3), cl(540, "chef", 1.4), cast=["chef"])
    ui(tag(w(16, "padeiro"), m2, "O PADEIRO DORMIU"))
    gone("chef", m2)
    put("ladrao", m2, 540, expr="shock")
    P["masc"].at(m2, 0, x=540, y=G, s=1.0, hh=H["ladrao"])
    P["zz"].at(m2, 0, x=-3000)
    sh(m2, m3, "street", cl(540, "ladrao", 1.3), cl(540, "ladrao", 1.4), cast=["ladrao"])
    ui(tag(w(16, "acordou"), m3, "O LADRÃO ACORDOU"))
    A["ladrao"].at(m3, 0.3, **SLEEP)
    zz(0, m3 + 0.2, B1[16], 580, G - 560)
    sh(m3, B1[16], "street", cl(540, "ladrao", 1.25), cl(540, "ladrao", 1.3), cast=["ladrao"])
    ui(pow_(w(16, 14), B1[16], "DORMIU DE NOVO!"))
    sfx((m2, "ui_pop", 0.4), (w(16, 14), "laugh_crowd", 0.7))

    # ===================================================================== 17. now the police hired Alfredo: he talks about hair to criminals (L17)
    t = B0[17]
    m = w(17, 6) - 0.1
    scene(t)
    put("policial", t, 720, expr="happy", flip=-1, **POINT)
    put("alfredo", t, 380, expr="proud", **FISTS)
    sh(t, m, "delegacia_noite", two(540, z=1.12), two(540, z=1.18), cast=["policial", "alfredo"])
    ui(pow_(w(17, "contratou"), m, "CONTRATADO!"))
    put("alfredo", m, 330, expr="happy", armR=160, elbR=40)
    for n, x, k in (("ladrao", 640, 0), ("homem", 900, 1)):
        put(n, m, x, s=0.95, flip=-1, **SLEEP)
        zz(k, m + 0.2, B1[17], x + 40, G - 540)
    P["masc"].at(m, 0, x=640, y=G, s=0.95, hh=H["ladrao"])
    sh(m, B1[17], "cela", two(600, z=1.05), two(600, z=1.1), cast=["alfredo", "ladrao", "homem"])
    ui(tag(w(17, "cabelo"), B1[17], "CABELO PRA BANDIDO"))
    sfx((w(17, "contratou"), "ding", 0.6), (w(17, "bandido"), "laugh_crowd", 0.6))

    # ===================================================================== 18. me and Bruna went for ice cream, without Alfredo, so we don't fall asleep (L18)
    t = B0[18]
    m = w(18, 9) - 0.1
    scene(t)
    put("beto", t, 400, expr="joy", hold=EA.sorvete, **HOLD)
    put("bruna", t, 680, expr="love", flip=-1, hold=EA.sorvete, **HOLD)
    f.effect(w(18, "bruna"), "hearts", B1[18] - w(18, "bruna"), x=540, y=G - 800, s=1.0)
    sh(t, m, "praca", two(540, z=1.15), two(540, z=1.2), cast=["beto", "bruna"])
    ui(tag(w(18, "sorvete"), m, "SORVETE"))
    sh(m, B1[18], "praca", two(540, z=1.3), two(540, z=1.36), cast=["beto", "bruna"])
    ui(tag(w(18, "alfredo"), B1[18], "SEM O ALFREDO"))
    sfx((w(18, "sorvete"), "ding", 0.5), (w(18, "dormir"), "laugh_crowd", 0.4))

    # ===================================================================== 19. and you, know someone who puts everyone to sleep? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "CONHECE ALGUÉM ASSIM?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUEM FAZ TODO MUNDO DORMIR?")))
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
