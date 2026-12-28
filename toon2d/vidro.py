"""'Coração de vidro', standalone. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice vidro && python -m toon2d.beto_voice vidro      word timings
python -m toon2d.vidro --check                                            check_*.jpg
python -m toon2d.vidro                                                    out.mp4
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
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "vidro")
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
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "leticia_v1", "leticia_v2", "leticia_v3", "leticia_glow", "alfredo_v", "alfredo_r", "alfredo_a", "beto_careca", "alfredo_careca", "alfredo_bone", "alfredo_fio", "leticia_torta", "e3_v", "professora_v", "alfredo_gorro", "alfredo_pirata", "alfredo_peruca", "empresario_careca", "e8_cabelao", "bombeiro", "juiz", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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

    bal("vvend", "CORAÇÃO DE PEDRA,|CINQUENTA REAIS.|NUNCA MAIS RACHA.")
    bal("vbru", "EU TAMBÉM QUEBREI O MEU.|MAS EU PREFIRO|SENTIR AS COISAS.")
    RULES = []
    HUG_L = dict(armR=75, elbR=70, armL=20, elbL=20, lean=-7, tilt=-6)
    HUG_R = dict(armL=75, elbL=70, armR=20, elbR=20, lean=7, tilt=6, flip=-1)
    ICE = dict(hold=EA.sorvete, **HOLD)

    def cor(k, t, n, x, cracks=0, pedra=0, glow=0.0, fita=0, s=1.0, y=G):
        P["cor%d" % k].at(t, 0, x=x, y=y - 215 * H[n], s=0.5 * s, cracks=float(cracks), pedra=float(pedra),
                          glow=glow, fita=float(fita))

    def hide(t, *ks):
        for k in ks:
            P[k].at(t, 0, x=-3000)

    def scene(t):
        clear(t)
        hide(t, "cor0", "cor1", "cor2", "plast")

    # ===================================================================== 0. hook: a glass heart in every chest; it cracks when you're hurt (L0)
    t = B0[0]
    tr = w(0, "racha") - 0.1
    scene(t)
    put("e3", t, 540, expr="happy")
    cor(0, t, "e3", 540, glow=0.6)
    P["cor0"].at(w(0, "coração"), 0.4, "back", s=0.75)
    A["e3"].at(w(0, "machuca"), 0.2, expr="sad")
    P["cor0"].at(tr, 0.1, cracks=2.0, glow=0.0)
    f.shake(tr, 0.4, 12)
    sh(t, B1[0], "praca", cl(540, "e3", 1.35), cl(540, "e3", 1.6), cast=["e3"])
    RULES.append(rule(0.05, B1[0], "MACHUCOU = RACHA"))
    sfx((w(0, "coração"), "ding", 0.5), (tr, "zap", 0.7))

    # ===================================================================== 1. the ref's heart: all patches. Maths teacher: sticky tape (L1)
    t = B0[1]
    m = w(1, 9) - 0.1
    scene(t)
    put("juiz", t, 540, expr="sad")
    cor(0, t, "juiz", 540, cracks=5, fita=1, s=1.4)
    sh(t, m, "campo", cl(540, "juiz", 1.3), cl(540, "juiz", 1.4), cast=["juiz"])
    ui(tag(w(1, "juiz"), m, "O JUIZ: SÓ REMENDO"))
    put("homem", m, 540, expr="worried", **HOLD)
    cor(0, m, "homem", 540, cracks=3, fita=1, s=1.4)
    sh(m, B1[1], "classroom", cl(540, "homem", 1.3), cl(540, "homem", 1.4), cast=["homem"])
    ui(tag(w(1, "fita"), B1[1], "FITA DUREX"))
    sfx((w(1, "remendo"), "laugh_crowd", 0.4), (w(1, "durex"), "laugh_crowd", 0.4))

    # ===================================================================== 2. me, Beto: my heart was whole. Shining. Not a scratch (L2)
    t = B0[2]
    m = w(2, 10) - 0.1
    scene(t)
    put("beto", t, 540, expr="happy")
    cor(0, t, "beto", 540, glow=0.8, s=1.4)
    sh(t, m, "bairro", cl(540, "beto", 1.3), cl(540, "beto", 1.4), cast=["beto"])
    lab(0, w(2, "beto"), "BETO", 540)
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 540, expr="proud", **FISTS)
    cor(0, m, "beto", 540, glow=1.0, s=1.4)
    f.effect(m, "shine", B1[2] - m, x=540, y=G - 215 * H["beto"], s=1.2)
    sh(m, B1[2], "bairro", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    ui(tag(w(2, "nem"), B1[2], "NEM UM ARRANHÃO"))
    sfx((m, "ding", 0.7))

    # ===================================================================== 3. Alfredo has a stone heart; he swapped the glass one at a shop (L3)
    t = B0[3]
    m = w(3, 10) - 0.1
    scene(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    cor(1, t, "alfredo", 540, pedra=1, s=1.4)
    sh(t, m, "bairro", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.45), cast=["alfredo"])
    lab(1, w(3, "alfredo"), "ALFREDO", 540, n="alfredo")
    ui(tag(w(3, "pedra"), m, "CORAÇÃO DE PEDRA"))
    ROT[1].at(m, 0, x=-3000)
    put("alfredo", m, 400, expr="smug", **POINT)
    put("empresario", m, 760, expr="happy", flip=-1)
    cor(1, m, "alfredo", 400, pedra=1)
    sh(m, B1[3], "supermercado", two(580, z=1.1), two(580, z=1.15), cast=["alfredo", "empresario"])
    ui(tag(w(3, "loja"), B1[3], "TROCOU NUMA LOJA"))
    sfx((w(3, "pedra"), "boom", 0.4))

    # ===================================================================== 4. until I fell for Letícia (L4)
    t = B0[4]
    scene(t)
    put("beto", t, 380, expr="love")
    put("leticia", t, 720, expr="neutral", flip=-1)
    cor(0, t, "beto", 380, glow=1.0)
    f.effect(w(4, "apaixonei"), "hearts", B1[4] - w(4, "apaixonei"), x=380, y=G - 800, s=1.0)
    sh(t, B1[4], "praca", two(540, z=1.15), two(540, z=1.2), cast=["beto", "leticia"])
    lab(1, w(4, "letícia"), "LETÍCIA", 720, n="leticia")
    sfx((w(4, "apaixonei"), "ding", 0.6))

    # ===================================================================== 5. first date: she stared at her phone the whole time. Crack one (L5)
    t = B0[5]
    tc = w(5, "primeira") - 0.1
    scene(t)
    P["table"].at(t, 0, x=540, y=G, s=1.0)
    put("beto", t, 330, expr="happy")
    put("leticia", t, 750, expr="neutral", flip=-1, hold=BZ.celular, **HOLD)
    cor(0, t, "beto", 330, glow=0.6)
    A["beto"].at(w(5, "celular"), 0.2, expr="sad")
    P["cor0"].at(tc, 0.1, cracks=1.0, glow=0.0)
    f.shake(tc, 0.3, 10)
    sh(t, B1[5], "restaurant", two(540, z=1.1), two(540, z=1.2), cast=["beto", "leticia"])
    ui(tag(w(5, "encontro"), tc, "PRIMEIRO ENCONTRO"))
    ui(pow_(tc + 0.05, B1[5], "1ª RACHADURA"))
    sfx((tc, "zap", 0.7))

    # ===================================================================== 6. my birthday: she forgot. Crack two (L6)
    t = B0[6]
    tc = w(6, "segunda") - 0.1
    scene(t)
    P["cake"].at(t, 0, x=700, y=G, s=1.0)
    put("beto", t, 400, expr="sad")
    cor(0, t, "beto", 400, cracks=1)
    P["cor0"].at(tc, 0.1, cracks=2.0)
    A["beto"].at(tc, 0.2, expr="cry")
    f.shake(tc, 0.3, 10)
    sh(t, B1[6], "party", two(540, z=1.15), two(540, z=1.2), cast=["beto"])
    ui(tag(w(6, "aniversário"), tc, "ELA ESQUECEU"))
    ui(pow_(tc + 0.05, B1[6], "2ª RACHADURA"))
    sfx((tc, "zap", 0.7))

    # ===================================================================== 7. saw her laughing with Alfredo at the ice cream shop. CRAAACK (L7)
    t = B0[7]
    tk = w(7, "craaack") - 0.1
    scene(t)
    put("leticia", t, 420, expr="joy", **ICE)
    put("alfredo", t, 680, expr="smug", flip=-1, **ICE)
    cor(1, t, "alfredo", 680, pedra=1)
    sh(t, tk, "praca", two(550, z=1.15), two(550, z=1.2), cast=["leticia", "alfredo"])
    ui(tag(w(7, "sorveteria"), tk, "NA SORVETERIA"))
    hide(tk, "cor1")
    put("beto", tk, 540, expr="shock")
    cor(0, tk, "beto", 540, cracks=2, s=1.4)
    P["cor0"].at(tk + 0.05, 0.1, cracks=5.0)
    A["beto"].at(tk + 0.3, 0.2, expr="cry")
    f.shake(tk + 0.05, 0.6, 20)
    sh(tk, B1[7], "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.7), cast=["beto"])
    ui(pow_(tk + 0.05, B1[7], "CRAAACK!"))
    sfx((t + 0.3, "laugh_crowd", 0.3), (tk + 0.05, "boom", 0.9), (tk + 0.1, "zap", 0.8))

    # ===================================================================== 8. walking down the street, chest all cracked, clinking like glass (L8)
    t = B0[8]
    scene(t)
    put("beto", t, 150, expr="sad", lean=8)
    cor(0, t, "beto", 150, cracks=5)
    A["beto"].at(t + 0.05, B1[8] - t - 0.1, "lin", x=820)
    P["cor0"].at(t + 0.05, B1[8] - t - 0.1, "lin", x=820)
    sh(t, B1[8], "street", two(420, z=1.05), two(620, z=1.1), cast=["beto"])
    ui(tag(w(8, "barulho"), B1[8], "PLIM PLIM"))
    sfx(*[(w(8, 1) + 0.6 * i, "zap", 0.3) for i in range(int((B1[8] - w(8, 1)) / 0.6))])

    # ===================================================================== 9. mum got scared and wrapped me in bubble wrap (L9)
    t = B0[9]
    tw = w(9, "embrulhou") - 0.1
    scene(t)
    put("beto", t, 400, expr="sad")
    put("mae_beto", t, 700, expr="worried", flip=-1)
    cor(0, t, "beto", 400, cracks=5)
    P["plast"].at(tw, 0, x=400, y=G - 260 * H["beto"], s=1.0, a=0.0)
    P["plast"].at(tw, 0.3, a=1.0)
    sh(t, B1[9], "sala_casa", two(540, z=1.15), two(540, z=1.2), cast=["beto", "mae_beto"])
    ui(tag(w(9, "plástico"), B1[9], "PLÁSTICO BOLHA"))
    sfx((tw, "whoosh", 0.5), (w(9, "bolha"), "laugh_crowd", 0.4))

    # ===================================================================== 10. the heart shop: "stone heart, fifty reais, never cracks" (L10)
    t = B0[10]
    m = w(10, 5) - 0.1
    scene(t)
    put("beto", t, 540, expr="sad")
    cor(0, t, "beto", 540, cracks=5)
    sh(t, m, "supermercado", cl(540, "beto", 1.25), cl(540, "beto", 1.35), cast=["beto"])
    ui(tag(w(10, "loja"), m, "LOJA DE CORAÇÕES"))
    hide(m, "cor0")
    put("empresario", m, 540, expr="smug", **HOLD)
    P["cor1"].at(m, 0, x=760, y=G - 470, s=0.8, pedra=1.0, cracks=0.0, glow=0.0, fita=0.0)
    sh(m, B1[10], "supermercado", cl(600, "empresario", 1.25), cl(600, "empresario", 1.35), cast=["empresario"])
    bub("vvend", w(10, 8), B1[10], 540, 520)
    sfx((w(10, 8), "ui_pop", 0.5))

    # ===================================================================== 11. I almost bought it; then saw Bruna in line, her heart all glued (L11)
    t = B0[11]
    m = w(11, 3) - 0.1
    scene(t)
    put("beto", t, 540, expr="neutral", **POINT)
    cor(0, t, "beto", 540, cracks=5)
    sh(t, m, "supermercado", cl(540, "beto", 1.25), cl(540, "beto", 1.35), cast=["beto"])
    ui(tag(w(11, "quase"), m, "QUASE COMPREI"))
    hide(m, "cor0")
    put("bruna", m, 540, expr="happy")
    put("e1", m, 200, s=0.9, expr="neutral")
    put("e4", m, 880, s=0.9, expr="neutral", flip=-1)
    cor(2, m, "bruna", 540, cracks=5, fita=1)
    sh(m, B1[11], "supermercado", two(540, z=1.05), two(540, z=1.1), cast=["bruna", "e1", "e4"])
    lab(0, w(11, "bruna"), "BRUNA", 540, n="bruna")
    ui(tag(w(11, "colado"), B1[11], "TODO COLADO"))
    sfx((m, "ding", 0.5))

    # ===================================================================== 12. "I broke mine too. But I'd rather feel things." (L12)
    t = B0[12]
    scene(t)
    put("bruna", t, 540, expr="moved")
    cor(2, t, "bruna", 540, cracks=5, fita=1, s=1.3)
    sh(t, B1[12], "supermercado", cl(540, "bruna", 1.3), cl(540, "bruna", 1.45), cast=["bruna"])
    bub("vbru", w(12, 2), B1[12], 540, 520)
    sfx((w(12, 2), "ui_pop", 0.5))

    # ===================================================================== 13. right then, one crack in my heart closed by itself (L13)
    t = B0[13]
    tf = w(13, "fechou") - 0.1
    scene(t)
    put("beto", t, 540, expr="shock")
    cor(0, t, "beto", 540, cracks=5, s=1.4)
    P["cor0"].at(tf, 0.2, cracks=4.0, glow=0.3)
    f.effect(tf, "sparkle", B1[13] - tf, x=540, y=G - 215 * H["beto"], s=1.0)
    sh(t, B1[13], "supermercado", cl(540, "beto", 1.45), cl(540, "beto", 1.7), cast=["beto"])
    ui(pow_(tf + 0.05, B1[13], "FECHOU!"))
    sfx((tf, "ding", 0.8))

    # ===================================================================== 14. ice cream together: two more closed; my heart shone again! (L14)
    t = B0[14]
    m = w(14, 6) - 0.1
    scene(t)
    put("beto", t, 400, expr="joy", **ICE)
    put("bruna", t, 680, expr="love", flip=-1, **ICE)
    cor(0, t, "beto", 400, cracks=4, glow=0.3)
    cor(2, t, "bruna", 680, cracks=5, fita=1)
    f.effect(t + 0.2, "hearts", m - t, x=540, y=G - 780, s=1.0)
    sh(t, m, "praca", two(540, z=1.15), two(540, z=1.2), cast=["beto", "bruna"])
    ui(tag(w(14, "sorvete"), m, "SORVETE JUNTOS"))
    hide(m, "cor2")
    put("beto", m, 540, expr="joy", **ARMS_UP)
    cor(0, m, "beto", 540, cracks=4, glow=0.3, s=1.4)
    P["cor0"].at(w(14, "fecharam"), 0.3, cracks=2.0, glow=0.6)
    P["cor0"].at(w(14, "brilhar"), 0.4, glow=1.0)
    f.effect(w(14, "brilhar"), "shine", B1[14] - w(14, "brilhar"), x=540, y=G - 215 * H["beto"], s=1.4)
    sh(m, B1[14], "praca", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    ui(pow_(w(14, "brilhar"), B1[14], "BRILHANDO!"))
    sfx((w(14, "fecharam"), "ding", 0.6), (w(14, "brilhar"), "ding", 0.8))

    # ===================================================================== 15. Letícia found out Alfredo feels nothing; he forgot her birthday too (L15)
    t = B0[15]
    m = w(15, 11) - 0.1
    scene(t)
    put("leticia", t, 540, expr="shock")
    sh(t, m, "praca", cl(540, "leticia", 1.3), cl(540, "leticia", 1.4), cast=["leticia"])
    ui(tag(w(15, "sentia"), m, "ELE NÃO SENTE NADA"))
    P["cake"].at(m, 0, x=760, y=G, s=1.0)
    put("leticia", m, 360, expr="cry")
    cor(2, m, "leticia", 360, cracks=2)
    sh(m, B1[15], "party", two(540, z=1.15), two(540, z=1.2), cast=["leticia"])
    ui(tag(w(15, "esqueceu"), B1[15], "ESQUECEU O ANIVERSÁRIO"))
    sfx((m, "zap", 0.5))

    # ===================================================================== 16. she went to complain, hit his chest... and hurt her finger. Stone (L16)
    t = B0[16]
    tb = w(16, "bateu") - 0.1
    m = w(16, 12) - 0.1
    scene(t)
    put("leticia", t, 420, expr="angry", **FISTS)
    put("alfredo", t, 660, expr="neutral", flip=-1, **ICE)
    cor(1, t, "alfredo", 660, pedra=1)
    A["leticia"].at(tb, 0.15, armR=85, elbR=0, lean=10)
    A["leticia"].at(w(16, "machucou"), 0.2, expr="cry", armR=20, elbR=120, lean=0)
    f.effect(tb + 0.15, "stars", m - tb, x=560, y=G - 520, s=0.8)
    sh(t, m, "praca", two(540, z=1.2), two(540, z=1.25), cast=["leticia", "alfredo"])
    ui(tag(w(16, "dedo"), m, "MACHUCOU O DEDO"))
    put("alfredo", m, 540, expr="neutral", **ICE)
    cor(1, m, "alfredo", 540, pedra=1, s=1.4)
    sh(m, B1[16], "praca", cl(540, "alfredo", 1.45), cl(540, "alfredo", 1.6), cast=["alfredo"])
    ui(pow_(w(16, "pedra"), B1[16], "DE PEDRA!"))
    sfx((tb + 0.15, "boom", 0.7), (w(16, "pedra"), "boom", 0.5))

    # ===================================================================== 17. Alfredo didn't even notice; kept eating her ice cream (L17)
    t = B0[17]
    scene(t)
    put("leticia", t, 380, expr="angry")
    put("alfredo", t, 700, expr="happy", flip=-1, **ICE)
    cor(1, t, "alfredo", 700, pedra=1)
    for j in range(int((B1[17] - t) / 0.5)):
        A["alfredo"].at(t + 0.5 * j, 0.2, elbR=95 if j % 2 else 125)
    sh(t, B1[17], "praca", two(540, z=1.15), two(540, z=1.2), cast=["leticia", "alfredo"])
    ui(tag(w(17, "sorvete"), B1[17], "O SORVETE DELA"))
    sfx((t + 0.3, "laugh_crowd", 0.6))

    # ===================================================================== 18. me? my heart has some scars, but it's the brightest in town (L18)
    t = B0[18]
    m = w(18, 9) - 0.1
    scene(t)
    put("beto", t, 470, expr="joy", **HUG_L)
    put("bruna", t, 610, expr="love", **HUG_R)
    cor(0, t, "beto", 470, cracks=2, glow=1.0)
    sh(t, m, "praca", two(540, z=1.2), two(540, z=1.25), cast=["beto", "bruna"])
    ui(tag(w(18, "cicatrizes"), m, "UMAS CICATRIZES"))
    put("beto", m, 540, expr="proud", **FISTS)
    cor(0, m, "beto", 540, cracks=2, glow=1.0, s=1.4)
    f.effect(m, "shine", B1[18] - m, x=540, y=G - 215 * H["beto"], s=1.8)
    sh(m, B1[18], "praca", cl(540, "beto", 1.45), cl(540, "beto", 1.6), cast=["beto"])
    ui(pow_(w(18, "brilhante"), B1[18], "O MAIS BRILHANTE!"))
    sfx((w(18, "brilhante"), "ding", 0.8))

    # ===================================================================== 19. and yours, how many cracks? comment! (L19)
    t = B0[19]
    scene(t)
    put("beto", t, 400, expr="joy", **POINT)
    put("bruna", t, 680, expr="joy", flip=-1)
    cor(0, t, "beto", 400, cracks=2, glow=1.0)
    cor(2, t, "bruna", 680, cracks=3, fita=1, glow=0.5)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", two(540, z=1.15), push(two(540, z=1.15), 1.06), cast=["beto", "bruna"])
    ui(tag(t + 0.1, BLACK, "QUANTAS RACHADURAS?"))
    sfx((w(19, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUANTAS RACHADURAS?")))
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
