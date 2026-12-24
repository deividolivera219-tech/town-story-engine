"""'Boneca', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice boneca && python -m toon2d.beto_voice boneca      word timings
python -m toon2d.boneca --check                                            check_*.jpg
python -m toon2d.boneca                                                    out.mp4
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
CLIP = os.path.join(ROOT, "bounce", "clips", "boneca")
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

    bal("bbat", "BATATINHA FRITA,|1, 2, 3!")
    bal("bbat2", "BATATINHA FRITA,|1, 2, 3!")
    RULES = []
    for k in ("bon", "ninho", "lin0"):
        P[k].at(0, 0, ph=0.0)
        P[k].at(0.01, END, "lin", ph=END)
    HAIR = dict(armR=165, elbR=110, armL=8)
    SELFIE = dict(hold=BZ.celular, armR=130, elbR=10)
    RUN = dict(armL=50, elbL=-90, armR=-20, elbR=-90, legL=20, legR=-20, lean=8)

    def scene(t):
        clear(t)
        for k in ("bon", "ninho", "placa", "lin0"):
            P[k].at(t, 0, x=-3000)

    def doll(t, x=540, y=G - 150, s=0.55, turn=0.0, laugh=0.0):
        P["bon"].at(t, 0, x=x, y=y, s=s, turn=turn, laugh=laugh)

    def swap(a, b, t, x, y=G, **kw):
        gone(a, t)
        put(b, t, x, y=y, **kw)

    def stone(names, t, xs, **kw):
        for n, x in zip(names, xs):
            swap(n, n + "_pedra", t, x, **kw)

    def unstone(names, t, xs, **kw):
        for n, x in zip(names, xs):
            swap(n + "_pedra", n, t, x, **kw)

    def flap(n, t0, t1, p=0.2):
        for j in range(int((t1 - t0) / p)):
            up = j % 2
            A[n].at(t0 + p * j, 0.1, armL=70 if up else 30, armR=70 if up else 30, elbL=-120, elbR=-120,
                    lean=6 if up else -6, jump=0.3 if up else 0.0)

    def fidget(n, t0, t1, p=0.3):
        poses = (HAIR, dict(armL=165, elbL=110, armR=8), dict(armR=140, elbR=60, armL=40, elbL=-100), HAIR)
        for j in range(int((t1 - t0) / p)):
            A[n].at(t0 + p * j, 0.12, **poses[j % 4])

    WIDE = two(540, y=G - 300, z=0.78)
    WIDE2 = two(540, y=G - 300, z=0.83)

    # ===================================================================== 0. hook: Friday's game; whoever moves when the giant doll turns becomes a statue (L0)
    t = B0[0]
    m = w(0, 10) - 0.1
    scene(t)
    doll(t, turn=0.0)
    for n, x in (("e1", 200), ("e3", 540), ("e2", 860)):
        put(n, t, x, y=G + 40, s=0.9, expr="joy", **RUN)
        A[n].at(t + 0.05, m - t, "lin", y=G - 20)
    f.effect(t + 0.05, "speed", m - t, x=540, y=G - 300, s=1.0)
    sh(t, m, "praca", WIDE, WIDE2, cast=["e1", "e2", "e3"])
    RULES.append(rule(0.05, B1[0], "SE MEXEU = ESTÁTUA"))
    ui(tag(w(0, "batatinha"), m, "JOGO DA BATATINHA FRITA"))
    gone("e1", m)
    gone("e3", m)
    put("e2", m, 540, expr="joy", **RUN)
    doll(m, turn=0.0)
    P["bon"].at(w(0, 17), 0, turn=1.0)
    A["e2"].at(w(0, 17) + 0.1, 0.2, expr="shock", lean=-6)
    stone(["e2"], w(0, 18), [540], expr="shock", **RUN)
    f.effect(w(0, 18), "zap", 0.5, x=540, y=G - 300, s=1.0)
    f.shake(w(0, 18), 0.3, 12)
    sh(m, B1[0], "praca", two(540, y=G - 250, z=0.9), two(540, y=G - 250, z=0.97), cast=["e2", "e2_pedra"])
    ui(pow_(w(0, 18), B1[0], "VIROU ESTÁTUA!"))
    sfx((t + 0.2, "whoosh", 0.5), (w(0, 17), "ui_error", 0.6), (w(0, 18), "zap", 0.8))

    # ===================================================================== 1. my uncle sneezed mid-game; he's been frozen in the square for two years (L1)
    t = B0[1]
    m = w(1, 8) - 0.1
    scene(t)
    put("homem", t, 540, expr="effort", lean=-10)
    A["homem"].at(w(1, "espirrou"), 0.15, lean=14, expr="shock")
    stone(["homem"], w(1, "espirrou") + 0.2, [540], expr="shock", lean=14)
    f.effect(w(1, "espirrou") + 0.2, "zap", 0.5, x=540, y=G - 300, s=1.0)
    sh(t, m, "praca", cl(540, "homem", 1.3), cl(540, "homem", 1.4), cast=["homem", "homem_pedra"])
    lab(0, w(1, "tio"), "O MEU TIO", 540, n="homem")
    ROT[0].at(w(1, "espirrou"), 0, x=-3000)
    ui(pow_(w(1, "espirrou"), m, "ATCHI..."))
    put("homem_pedra", m, 540, expr="shock", lean=14)
    for n, x in (("e7", 220), ("e8", 860)):
        put(n, m, x, expr="happy", flip=-1 if x > 540 else 1)
    sh(m, B1[1], "praca", two(540, z=1.0), two(540, z=1.05), cast=["homem_pedra", "e7", "e8"])
    ui(tag(w(1, "anos"), B1[1], "PARADO HÁ 2 ANOS"))
    sfx((w(1, "espirrou"), "zap", 0.7), (w(1, "praça"), "laugh_crowd", 0.4))

    # ===================================================================== 2. the pigeons love him: they built a nest in his hair (L2)
    t = B0[2]
    scene(t)
    put("homem_pedra", t, 540, expr="shock", lean=14)
    P["ninho"].at(t, 0, x=610, y=G - 505 * H["homem"], s=0.8)
    sh(t, B1[2], "praca", cl(540, "homem", 1.45, y=G - 60), cl(540, "homem", 1.6, y=G - 60), cast=["homem_pedra"])
    ui(tag(w(2, "pombos"), w(2, "ninho"), "OS POMBOS ADORAM ELE"))
    ui(tag(w(2, "ninho"), B1[2], "UM NINHO NO CABELO"))
    sfx((w(2, "pombos"), "ui_pop", 0.4), (w(2, "cabelo"), "laugh_crowd", 0.5))

    # ===================================================================== 3. I'm Beto, the best at standing still; I train every day in maths class (L3)
    t = B0[3]
    m = w(3, 12) - 0.1
    scene(t)
    put("beto", t, 540, expr="proud")
    sh(t, m, "praca", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ROT[0].at(w(3, "melhor"), 0, x=-3000)
    ui(tag(w(3, "melhor"), m, "O MELHOR EM FICAR PARADO"))
    put("professora", m, 760, expr="happy", flip=-1, **POINT)
    put("beto", m, 380, expr="neutral")
    sh(m, B1[3], "classroom", two(560, z=1.1), two(560, z=1.16), cast=["professora", "beto"])
    ui(tag(w(3, "matemática"), B1[3], "TREINO NA AULA DE MATEMÁTICA"))
    sfx((w(3, "parado"), "ding", 0.5), (w(3, "matemática"), "laugh_crowd", 0.4))

    # ===================================================================== 4. Alfredo can't stand still a second; he's always fixing his hair (L4)
    t = B0[4]
    m = w(4, 10) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", **HAIR)
    fidget("alfredo", t + 0.1, B1[4])
    sh(t, m, "praca", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    lab(1, w(4, "alfredo"), "ALFREDO", 540, n="alfredo")
    ROT[1].at(w(4, "consegue"), 0, x=-3000)
    ui(tag(w(4, "parado"), m, "NÃO FICA PARADO"))
    sh(m, B1[4], "praca", cl(540, "alfredo", 1.55), cl(540, "alfredo", 1.65), cast=["alfredo"])
    ui(tag(w(4, "arrumando"), B1[4], "ARRUMANDO O CABELO"))
    sfx((t + 0.2, "whoosh", 0.3), (w(4, "cabelo"), "ding", 0.4))

    # ===================================================================== 5. he's been a statue four times; last time a week in a selfie pose (L5)
    t = B0[5]
    m = w(5, 6) - 0.1
    scene(t)
    put("alfredo_pedra", t, 540, expr="smug", **HAIR)
    sh(t, m, "praca", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo_pedra"])
    ui(pow_(w(5, "quatro"), m, "4 VEZES ESTÁTUA!"))
    put("alfredo_pedra", m, 540, expr="smug", **SELFIE)
    put("e7", m, 230, expr="joy", **POINT)
    sh(m, B1[5], "praca", two(480, z=1.08), two(480, z=1.14), cast=["alfredo_pedra", "e7"])
    ui(tag(w(5, "semana"), B1[5], "1 SEMANA FAZENDO SELFIE"))
    sfx((w(5, "quatro"), "ui_error", 0.5), (w(5, "selfie"), "laugh_crowd", 0.6))

    # ===================================================================== 6. her weak spot: make her laugh and every statue comes back to normal (L6)
    t = B0[6]
    m = w(6, 14) - 0.1
    scene(t)
    doll(t, x=540, y=G, s=0.75, turn=1.0)
    P["bon"].at(w(6, "rir"), 0, laugh=1.0)
    sh(t, m, "praca", (540, G - 900, 1.0), (540, G - 900, 1.1), cast=[])
    ui(tag(w(6, "ponto"), w(6, "rir"), "O PONTO FRACO"))
    ui(pow_(w(6, "rir"), m, "FAZER ELA RIR!"))
    P["bon"].at(m, 0, x=-3000)
    stone(["e1", "e3"], m, [360, 720], expr="shock")
    unstone(["e1", "e3"], w(6, "voltam"), [360, 720], expr="joy", **ARMS_UP)
    f.effect(w(6, "voltam"), "sparkle", B1[6] - w(6, "voltam"), x=540, y=G - 400, s=1.3)
    sh(m, B1[6], "praca", two(540, z=1.12), two(540, z=1.18), cast=["e1", "e3", "e1_pedra", "e3_pedra"])
    RULES.append(rule(w(6, "estátuas"), B1[6], "BONECA RIU = TODOS VOLTAM"))
    sfx((w(6, "fraco"), "ui_pop", 0.4), (w(6, "rir"), "laugh_crowd", 0.5), (w(6, "voltam"), "ding", 0.7))

    # ===================================================================== 7. one day the prize was a year of free ice cream; the whole town played (L7)
    t = B0[7]
    m = w(7, 12) - 0.1
    scene(t)
    P["placa"].at(t, 0, x=540, y=G - 860, s=0.9, txt="1 ANO DE SORVETE", col=0xF06595)
    put("beto", t, 380, expr="love", hold=EA.sorvete, **HOLD)
    put("bruna", t, 700, expr="joy", flip=-1)
    sh(t, m, "praca", two(540, y=G - 100, z=1.0), two(540, y=G - 100, z=1.05), cast=["beto", "bruna"])
    ui(tag(w(7, "prêmio"), m, "O PRÊMIO"))
    P["placa"].at(m, 0, x=-3000)
    doll(m, turn=0.0)
    crowd = (("e1", 80), ("e2", 200), ("e3", 320), ("beto", 440), ("alfredo", 560), ("bruna", 680), ("e4", 800),
             ("e5", 920), ("e6", 1040))
    for n, x in crowd:
        put(n, m, x, y=G - 30, s=0.85, expr="joy")
    sh(m, B1[7], "praca", WIDE, WIDE2, cast=[n for n, _ in crowd])
    ui(tag(w(7, "cidade"), B1[7], "A CIDADE INTEIRA FOI JOGAR"))
    sfx((w(7, "sorvete"), "ding", 0.6), (w(7, "jogar"), "laugh_crowd", 0.4))

    # ===================================================================== 8. "batatinha frita 1,2,3!": she turned, and fifty people became statues at once (L8)
    t = B0[8]
    m = w(8, 8) - 0.1
    scene(t)
    doll(t, x=540, y=G, s=0.75, turn=0.0)
    P["bon"].at(w(8, "virou"), 0, turn=1.0)
    f.shake(w(8, "virou"), 0.3, 10)
    sh(t, m, "praca", (540, G - 900, 1.0), (540, G - 900, 1.08), cast=[])
    bub("bbat", t + 0.1, w(8, "virou"), 540, 1300)
    ui(pow_(w(8, "virou"), m, "VIROU!"))
    names = ["e1", "e2", "e3", "e4", "e5", "e6"]
    xs = [80, 200, 320, 800, 920, 1040]
    for n, x in zip(names, xs):
        put(n, m, x, y=G - 30, s=0.85, expr="shock", **RUN)
    for n, x in (("beto", 440), ("alfredo", 560), ("bruna", 680)):
        put(n, m, x, y=G - 30, s=0.85, expr="worried")
    doll(m, turn=1.0)
    stone(names, w(8, "viraram"), xs, y=G - 30, s=0.85, expr="shock", **RUN)
    f.effect(w(8, "viraram"), "zap", 0.6, x=540, y=G - 300, s=1.6)
    f.shake(w(8, "viraram"), 0.4, 14)
    sh(m, B1[8], "praca", WIDE, WIDE2, cast=names + [n + "_pedra" for n in names] + ["beto", "alfredo", "bruna"])
    ui(pow_(w(8, "cinquenta"), B1[8], "50 ESTÁTUAS!"))
    sfx((t + 0.1, "ui_pop", 0.5), (w(8, "virou"), "ui_error", 0.6), (w(8, "viraram"), "zap", 0.9))

    # ===================================================================== 9. only me, Alfredo and Bruna, his sister, were left; ten steps to go (L9)
    t = B0[9]
    m = w(9, 10) - 0.1
    scene(t)
    for n, x in zip(["e1", "e3"], [130, 950]):
        put(n + "_pedra", t, x, s=0.9, expr="shock", **RUN)
    put("beto", t, 320, expr="worried")
    put("alfredo", t, 540, expr="smug", **HAIR)
    put("bruna", t, 770, expr="worried", flip=-1)
    sh(t, m, "praca", two(540, z=1.0), two(540, z=1.05), cast=["beto", "alfredo", "bruna", "e1_pedra", "e3_pedra"])
    ui(tag(w(9, "sobrou"), w(9, "bruna"), "SOBROU SÓ 3"))
    lab(1, w(9, "bruna"), "BRUNA", 770, n="bruna")
    ui(tag(w(9, "irmã"), m, "IRMÃ DO ALFREDO"))
    ROT[1].at(m, 0, x=-3000)
    doll(m, x=540, y=G - 200, s=0.6, turn=0.0)
    for n, x in (("beto", 380), ("alfredo", 540), ("bruna", 700)):
        put(n, m, x, s=0.9, expr="worried")
    sh(m, B1[9], "praca", WIDE, WIDE2, cast=["beto", "alfredo", "bruna"])
    ui(tag(w(9, "dez"), B1[9], "FALTAM 10 PASSOS"))
    sfx((w(9, "sobrou"), "ui_pop", 0.4), (w(9, "passos"), "ui_error", 0.4))

    # ===================================================================== 10. Alfredo pushed Bruna to make her move; she tripped... and the doll began to turn (L10)
    t = B0[10]
    m = w(10, 11) - 0.1
    scene(t)
    put("alfredo", t, 420, expr="smug", **POINT)
    put("bruna", t, 680, expr="worried", flip=-1)
    A["bruna"].at(w(10, "empurrou") + 0.15, 0.25, "out", x=760, lean=-25, expr="shock")
    A["bruna"].at(w(10, "tropeçou"), 0.3, lean=-55)
    sh(t, m, "praca", two(560, z=1.12), two(560, z=1.18), cast=["alfredo", "bruna"])
    ui(pow_(w(10, "empurrou"), w(10, "tropeçou"), "EMPURROU!"))
    ui(tag(w(10, "tropeçou"), m, "TROPEÇOU..."))
    gone("alfredo", m)
    gone("bruna", m)
    doll(m, x=540, y=G, s=0.75, turn=0.0)
    f.shake(w(10, "virar"), B1[10] - w(10, "virar"), 6)
    sh(m, B1[10], "praca", (540, G - 900, 1.0), (540, G - 900, 1.1), cast=[])
    ui(tag(w(10, "começou"), B1[10], "A BONECA COMEÇOU A VIRAR"))
    sfx((w(10, "empurrou"), "whoosh", 0.6), (w(10, "tropeçou"), "boom", 0.4), (w(10, "virar"), "ui_error", 0.6))

    # ===================================================================== 11. I had one second; I remembered the weak spot (L11)
    t = B0[11]
    m = w(11, 4) - 0.1
    scene(t)
    put("beto", t, 540, expr="worried")
    sh(t, m, "praca", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    ui(pow_(w(11, "segundo"), m, "1 SEGUNDO!"))
    put("beto", m, 540, expr="smug", **POINT)
    f.effect(m + 0.05, "sparkle", B1[11] - m, x=540, y=G - 560, s=1.0)
    sh(m, B1[11], "praca", cl(540, "beto", 1.6), cl(540, "beto", 1.7), cast=["beto"])
    ui(tag(w(11, "ponto"), B1[11], "O PONTO FRACO!"))
    sfx((w(11, "segundo"), "ui_error", 0.5), (w(11, "lembrei"), "ding", 0.7))

    # ===================================================================== 12. the ugliest face of my life: tongue out, cross-eyed, and a chicken dance (L12)
    t = B0[12]
    m = w(12, 13) - 0.1
    scene(t)
    put("beto", t, 540, expr="dizzy")
    P["lin0"].at(w(12, "língua"), 0, x=540, y=G - 372 * H["beto"], s=1.0, L=10.0, drop=0.0, flip=1.0)
    P["lin0"].at(w(12, "língua") + 0.05, 0.3, "out", L=150.0, drop=70.0)
    sh(t, m, "praca", cl(540, "beto", 1.55), cl(540, "beto", 1.7), cast=["beto"])
    ui(tag(w(12, "careta"), w(12, "língua"), "A CARETA MAIS FEIA"))
    ui(tag(w(12, "língua"), w(12, "olho"), "LÍNGUA DE FORA"))
    ui(tag(w(12, "olho"), m, "OLHO VESGO"))
    P["lin0"].at(m, 0, x=-3000)
    doll(m, x=800, y=G - 200, s=0.6, turn=1.0)
    put("beto", m, 340, expr="dizzy")
    flap("beto", m + 0.05, B1[12])
    sh(m, B1[12], "praca", two(560, y=G - 330, z=0.95), two(560, y=G - 330, z=1.0), cast=["beto"])
    ui(pow_(w(12, "galinha"), B1[12], "DANÇA DA GALINHA!"))
    sfx((w(12, "língua"), "ui_pop", 0.5), (w(12, "dancei"), "laugh_crowd", 0.5))

    # ===================================================================== 13. the giant doll burst out laughing, so hard the whole town shook (L13)
    t = B0[13]
    m = w(13, 6) - 0.1
    scene(t)
    doll(t, x=540, y=G, s=0.75, turn=1.0)
    P["bon"].at(w(13, "gargalhada") - 0.3, 0, laugh=1.0)
    sh(t, m, "praca", (540, G - 937, 1.5), (540, G - 937, 1.65), cast=[])
    ui(pow_(w(13, "gargalhada") - 0.3, m, "HAHAHA!"))
    doll(m, x=540, y=G - 150, s=0.55, turn=1.0, laugh=1.0)
    put("beto", m, 380, expr="joy", **ARMS_UP)
    put("alfredo_pedra", m, 700, expr="smug", **HAIR)
    f.shake(m, B1[13] - m, 16)
    sh(m, B1[13], "praca", WIDE, WIDE2, cast=["beto", "alfredo_pedra"])
    ui(tag(w(13, "cidade"), B1[13], "A CIDADE INTEIRA TREMEU"))
    sfx((w(13, "gargalhada"), "laugh_crowd", 0.9), (w(13, "tremeu"), "boom", 0.6))

    # ===================================================================== 14. every statue came back; my uncle finished his sneeze, two years later (L14)
    t = B0[14]
    m = w(14, 7) - 0.1
    scene(t)
    names = ["e1", "e2", "e3", "e4"]
    xs = [200, 420, 660, 880]
    for n, x in zip(names, xs):
        put(n + "_pedra", t, x, expr="shock", **RUN)
    unstone(names, w(14, "voltaram"), xs, expr="joy", **ARMS_UP)
    f.effect(w(14, "voltaram"), "sparkle", m - w(14, "voltaram"), x=540, y=G - 400, s=1.6)
    sh(t, m, "praca", two(540, z=0.95), two(540, z=1.0), cast=names + [n + "_pedra" for n in names])
    ui(pow_(w(14, "voltaram"), m, "VOLTARAM!"))
    put("homem_pedra", m, 540, expr="shock", lean=14)
    P["ninho"].at(m, 0, x=610, y=G - 505 * H["homem"], s=0.8)
    unstone(["homem"], w(14, "espirro") - 0.2, [540], expr="effort", lean=-14)
    P["ninho"].at(w(14, "espirro"), 0.6, "ease", x=1400, y=G - 1300)
    f.effect(w(14, "espirro"), "burst", 0.5, x=600, y=G - 400, s=0.9)
    sh(m, B1[14], "praca", cl(540, "homem", 1.3, y=G - 40), cl(540, "homem", 1.4, y=G - 40), cast=["homem", "homem_pedra"])
    ui(pow_(w(14, "espirro"), B1[14], "...CHIM!"))
    sfx((w(14, "voltaram"), "ding", 0.8), (w(14, "espirro"), "whoosh", 0.6), (w(14, "anos"), "laugh_crowd", 0.6))

    # ===================================================================== 15. only Alfredo stayed a statue: he was fixing his hair and never saw the face (L15)
    t = B0[15]
    m = w(15, 5) - 0.1
    scene(t)
    put("alfredo_pedra", t, 700, expr="smug", **HAIR)
    for n, x in (("e1", 200), ("e3", 400)):
        put(n, t, x, expr="joy", **ARMS_UP)
    sh(t, m, "praca", two(540, z=1.05), two(540, z=1.1), cast=["alfredo_pedra", "e1", "e3"])
    ui(tag(w(15, "alfredo"), m, "SÓ O ALFREDO"))
    sh(m, B1[15], "praca", cl(700, "alfredo", 1.45), cl(700, "alfredo", 1.55), cast=["alfredo_pedra"])
    ui(tag(w(15, "viu"), B1[15], "NEM VIU A CARETA"))
    sfx((w(15, "estátua"), "ui_error", 0.4), (w(15, "careta"), "laugh_crowd", 0.6))

    # ===================================================================== 16. Letícia came to hug me, but I'd already promised the ice cream to Bruna (L16)
    t = B0[16]
    m = w(16, 5) - 0.1
    scene(t)
    put("beto", t, 380, expr="shock")
    put("leticia", t, 1000, expr="love", flip=-1, **ARMS_UP)
    A["leticia"].at(t + 0.05, m - t - 0.2, "out", x=680)
    sh(t, m, "praca", two(540, z=1.05), two(540, z=1.1), cast=["beto", "leticia"])
    lab(1, w(16, "letícia"), "LETÍCIA", 680, n="leticia")
    ROT[1].at(m, 0, x=-3000)
    put("beto", m, 420, expr="love", hold=EA.sorvete, **HOLD)
    put("bruna", m, 660, expr="love", flip=-1, hold=EA.sorvete, **HOLD)
    f.effect(m + 0.1, "hearts", B1[16] - m, x=540, y=G - 760, s=1.0)
    sh(m, B1[16], "praca", two(540, z=1.22), two(540, z=1.28), cast=["beto", "bruna"])
    ui(tag(w(16, "prometido"), B1[16], "O SORVETE É DA BRUNA"))
    sfx((w(16, "abraçar"), "ui_pop", 0.4), (w(16, "bruna"), "ding", 0.5))

    # ===================================================================== 17. now the doll only turns to watch my faces; Alfredo became a tourist spot (L17)
    t = B0[17]
    m = w(17, 10) - 0.1
    scene(t)
    doll(t, x=800, y=G - 200, s=0.6, turn=1.0)
    P["bon"].at(w(17, "caretas"), 0, laugh=1.0)
    put("beto", t, 340, expr="dizzy")
    flap("beto", t + 0.3, m)
    sh(t, m, "praca", two(560, y=G - 330, z=0.95), two(560, y=G - 330, z=1.0), cast=["beto"])
    ui(tag(w(17, "vira"), m, "SÓ VIRA PRA VER AS CARETAS"))
    P["bon"].at(m, 0, x=-3000)
    put("alfredo_pedra", m, 540, expr="smug", **HAIR)
    put("e7", m, 220, expr="joy", **SELFIE)
    put("e8", m, 860, expr="joy", flip=-1, **SELFIE)
    sh(m, B1[17], "praca", two(540, z=1.05), two(540, z=1.1), cast=["alfredo_pedra", "e7", "e8"])
    ui(tag(w(17, "turístico"), B1[17], "PONTO TURÍSTICO"))
    sfx((w(17, "caretas"), "laugh_crowd", 0.6), (w(17, "turístico"), "ding", 0.5))

    # ===================================================================== 18. every Friday Bruna and I play batatinha frita, and nobody turns to stone (L18)
    t = B0[18]
    m = w(18, 11) - 0.1
    scene(t)
    doll(t, turn=0.0)
    put("beto", t, 380, expr="joy", **RUN)
    put("bruna", t, 700, expr="joy", flip=-1, **RUN)
    sh(t, m, "praca", WIDE, WIDE2, cast=["beto", "bruna"])
    ui(tag(w(18, "sexta"), m, "TODA SEXTA"))
    doll(m, turn=1.0, laugh=1.0)
    put("beto", m, 400, expr="love", armR=25)
    put("bruna", m, 640, expr="love", flip=-1, armR=25)
    f.effect(m + 0.1, "hearts", B1[18] - m, x=540, y=G - 760, s=1.0)
    sh(m, B1[18], "praca", two(540, z=1.2), two(540, z=1.26), cast=["beto", "bruna"])
    ui(tag(w(18, "ninguém"), B1[18], "NINGUÉM VIRA ESTÁTUA"))
    sfx((w(18, "batatinha"), "ui_pop", 0.4), (w(18, "estátua"), "ding", 0.5))

    # ===================================================================== 19. and you: would you win batatinha frita? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "VOCÊ IA GANHAR?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="VOCÊ IA GANHAR O JOGO?")))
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
