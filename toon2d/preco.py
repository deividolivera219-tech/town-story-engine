"""'Etiqueta de preço', part o of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice preco && python -m toon2d.beto_voice preco      word timings
python -m toon2d.preco --check                                            check_*.jpg
python -m toon2d.preco                                                    out.mp4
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
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "preco")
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
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "c1", "c2", "c3", "c4", "beto_chif", "leticia_v1", "leticia_v2", "leticia_v3", "leticia_glow", "alfredo_v", "alfredo_r", "alfredo_a", "beto_careca", "alfredo_careca", "alfredo_bone", "alfredo_fio", "leticia_torta", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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

    bal("bimpag", "IMPAGÁVEL!")
    RULES = []
    ICE = dict(hold=EA.sorvete, **HOLD)
    SHOE = dict(hold=DA.tenis_ouro, **HOLD)
    KID = "e8"

    def tg(k, t, n, x, txt, s=1.0, y=G, glow=0.0):
        P["pt%d" % k].at(t, 0, x=x + 20 * s, y=y - 525 * H[n] * s - 110 * s, s=0.85 * s, txt=txt, a=1.0, glow=glow)

    def flip_txt(k, t0, t1, txts):
        d = (t1 - t0) / len(txts)
        for i, tx in enumerate(txts):
            P["pt%d" % k].at(t0 + d * i, 0, txt=tx)

    # ===================================================================== 0. hook: everyone is born with a price tag on the forehead (L0)
    t = B0[0]
    te = w(0, "etiqueta") - 0.1
    clear(t)
    for k, (n, x, tx) in enumerate((("e1", 200, "R$ 900"), ("e3", 540, "R$ 20 MIL"), ("e5", 880, "R$ 3"))):
        put(n, t, x, s=0.85, expr="happy")
        tg(k, t, n, x, tx, s=0.85)
        P["pt%d" % k].at(t, 0, s=0.05)
        P["pt%d" % k].at(te + 0.1 * k, 0.4, "back", s=0.72)
        A[n].at(te, 0.2, "back", jump=0.2, expr="shock")
        A[n].at(te + 0.25, 0.2, jump=0.0)
    f.shake(0.1, 0.4, 12)
    sh(t, B1[0], "praca", two(540, z=1.0), two(540, z=1.06), cast=["e1", "e3", "e5"])
    RULES.append(rule(0.05, B1[0], "PREÇO NA TESTA"))
    sfx((0.1, "boom", 0.6), (te, "ding", 0.6))

    # ===================================================================== 1. mayor a million, Letícia 100k, the baker's dog 50 (L1)
    t = B0[1]
    m1 = w(1, 5) - 0.1
    m2 = w(1, 10) - 0.1
    clear(t)
    put("empresario", t, 540, expr="proud", **FISTS)
    tg(0, t, "empresario", 540, "R$ 1 MILHÃO")
    sh(t, m1, "prefeitura", cl(540, "empresario", 1.3), cl(540, "empresario", 1.4), cast=["empresario"])
    ui(tag(t + 0.1, m1, "PREFEITO"))
    clear(m1)
    put("leticia", m1, 540, expr="smug")
    tg(0, m1, "leticia", 540, "R$ 100 MIL")
    sh(m1, m2, "praca", cl(540, "leticia", 1.3), cl(540, "leticia", 1.4), cast=["leticia"])
    ui(tag(m1 + 0.1, m2, "LETÍCIA"))
    clear(m2)
    P["dog"].at(m2, 0, x=540, y=G, s=1.0, wag=0.0, flip=1)
    for j in range(int((B1[1] - m2) / 0.3)):
        P["dog"].at(m2 + 0.3 * j, 0.15, wag=1.0 if j % 2 else 0.0)
    P["pt0"].at(m2, 0, x=600, y=G - 470, s=0.62, txt="R$ 50", a=1.0)
    sh(m2, B1[1], "bakery", (540, G - 300, 1.4), (540, G - 300, 1.5), cast=[])
    ui(tag(m2 + 0.1, B1[1], "CACHORRO DO PADEIRO"))
    sfx((t + 0.1, "ui_pop", 0.5), (m1 + 0.1, "ui_pop", 0.5), (m2 + 0.1, "laugh_crowd", 0.3))

    # ===================================================================== 2. Alfredo 500k: stickers on the car, shirt, even the cap (L2)
    t = B0[2]
    m = w(2, 5) - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **FISTS)
    tg(0, t, "alfredo", 540, "R$ 500 MIL")
    sh(t, m, "avenida", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    lab(0, t + 0.1, "ALFREDO", 540, n="alfredo", top=G - 525 * H["alfredo"] - 230)
    ROT[0].at(m, 0, x=-3000)
    put("alfredo", m, 300, expr="proud", **POINT)
    tg(0, m, "alfredo", 300, "R$ 500 MIL")
    P["pt1"].at(m, 0, x=-3000)
    P["pt1"].at(w(2, "carro"), 0, x=760, y=G - 420, s=0.6, txt="R$ 500 MIL", a=1.0)
    P["pt2"].at(w(2, "camisa"), 0, x=320, y=G - 330, s=0.45, txt="R$ 500 MIL", a=1.0)
    P["carro"].at(m, 0, x=760, y=G, s=1.0)
    sh(m, B1[2], "avenida", two(540, z=1.0), two(540, z=1.05), cast=["alfredo"])
    ui(tag(w(2, "cola"), B1[2], "ETIQUETA EM TUDO"))
    sfx((w(2, "carro"), "ui_pop", 0.5), (w(2, "camisa"), "ui_pop", 0.5), (w(2, "boné"), "ui_pop", 0.5))

    # ===================================================================== 3. me, Beto: one real. One fifty on a good day (L3)
    t = B0[3]
    m = w(3, 8) - 0.1
    clear(t)
    put("beto", t, 540, expr="sad")
    tg(0, t, "beto", 540, "R$ 1,00")
    sh(t, m, "bairro", cl(540, "beto", 1.35), cl(540, "beto", 1.5), cast=["beto"])
    lab(1, w(3, "beto"), "BETO", 540, top=G - 525 * H["beto"] - 230)
    P["pt0"].at(m, 0.3, "back", txt="R$ 1,50")
    A["beto"].at(m, 0.2, expr="happy", **SHRUG)
    sh(m, B1[3], "bairro", cl(540, "beto", 1.5), cl(540, "beto", 1.6), cast=["beto"])
    ui(tag(w(3, "dia"), B1[3], "EM DIA BOM"))
    sfx((t + 0.1, "ui_error", 0.6), (m, "ding", 0.4))

    # ===================================================================== 4. at school nobody would sit with me (L4)
    t = B0[4]
    clear(t)
    put("beto", t, 540, expr="sad")
    tg(0, t, "beto", 540, "R$ 1,00", s=0.9)
    for n, x in (("e1", 160), ("e4", 920)):
        put(n, t, x, expr="disgust", flip=-1 if x < 540 else 1)
        A[n].at(t + 0.4, 0.5, x=x - 120 if x < 540 else x + 120)
    sh(t, B1[4], "classroom", two(540, z=1.0), two(540, z=1.05), cast=["beto", "e1", "e4"])
    ui(tag(w(4, "ninguém"), B1[4], "NINGUÉM SENTA DO LADO"))
    sfx((t + 0.4, "ui_error", 0.5))

    # ===================================================================== 5. guard followed me in the shop; the bus didn't stop (L5)
    t = B0[5]
    m = w(5, 6) - 0.1
    clear(t)
    put("beto", t, 380, expr="worried")
    put("policial", t, 720, expr="angry", flip=-1)
    tg(0, t, "beto", 380, "R$ 1,00")
    sh(t, m, "supermercado", two(540, z=1.1), two(540, z=1.16), cast=["beto", "policial"])
    ui(tag(w(5, "segurança"), m, "O SEGURANÇA ME SEGUIA"))
    put("beto", m, 300, expr="sad", **PLEAD)
    tg(0, m, "beto", 300, "R$ 1,00")
    P["carro"].at(m, 0, x=1500, y=G, s=1.2)
    P["carro"].at(m + 0.1, B1[5] - m - 0.1, "lin", x=-600)
    sh(m, B1[5], "avenida", two(540, z=1.0), two(540, z=1.04), cast=["beto"])
    ui(tag(w(5, "ônibus"), B1[5], "O ÔNIBUS NEM PAROU"))
    sfx((m + 0.1, "whoosh", 0.7))

    # ===================================================================== 6. the tag doesn't change with money; it changes with what you do (L6)
    t = B0[6]
    m = w(6, 14) - 0.1
    clear(t)
    put("beto", t, 540, expr="neutral")
    tg(0, t, "beto", 540, "R$ 1,00")
    f.effect(t + 0.1, "quest", m - t, x=540, y=G - 900, s=1.0)
    sh(t, m, "bairro", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    ui(tag(w(6, "dinheiro"), m, "DINHEIRO NÃO MUDA"))
    put("beto", m, 540, expr="proud", **FISTS)
    tg(0, m, "beto", 540, "R$ 1,00", glow=0.6)
    f.effect(m, "sparkle", B1[6] - m, x=540, y=G - 700, s=1.1)
    sh(m, B1[6], "bairro", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    ui(tag(m + 0.1, B1[6], "O QUE VOCÊ FAZ MUDA"))
    sfx((m, "ding", 0.6))

    # ===================================================================== 7. Alfredo bought golden sneakers: tag fell to 300k (L7)
    t = B0[7]
    tc = w(7, "caiu") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="smug", **SHOE)
    tg(0, t, "alfredo", 540, "R$ 500 MIL")
    f.effect(w(7, "tênis"), "shine", tc - w(7, "tênis"), x=620, y=G - 330, s=0.8)
    sh(t, tc, "supermercado", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    ui(tag(w(7, "tênis"), tc, "TÊNIS DE OURO"))
    flip_txt(0, tc, tc + 0.6, ["R$ 450 MIL", "R$ 380 MIL", "R$ 300 MIL"])
    A["alfredo"].at(tc, 0.2, expr="shock")
    sh(tc, B1[7], "supermercado", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.5), cast=["alfredo"])
    sfx((tc, "ui_error", 0.6))

    # ===================================================================== 8. because he pushed an old lady in the sneaker line (L8)
    t = B0[8]
    te = w(8, "empurrou") - 0.1
    clear(t)
    put("alfredo", t, 360, expr="angry", **SHOE)
    put("senhora", t, 640, expr="neutral", flip=-1)
    A["alfredo"].at(te, 0.15, **POINT)
    A["senhora"].at(te + 0.1, 0.3, "out", x=820, lean=25, expr="shock")
    f.effect(te + 0.1, "burst", 0.5, x=600, y=G - 450, s=0.8)
    sh(t, B1[8], "supermercado", two(540, z=1.1), two(540, z=1.16), cast=["alfredo", "senhora"])
    ui(tag(w(8, "velhinha"), B1[8], "EMPURROU A VELHINHA"))
    sfx((te + 0.1, "boom", 0.5))

    # ===================================================================== 9. one day in the square the ice-cream truck lost its brakes (L9)
    t = B0[9]
    tc = w(9, "caminhão") - 0.1
    clear(t)
    for n, x in (("e1", 200), ("e3", 540), ("e5", 880)):
        put(n, t, x, expr="happy", flip=1 if x < 540 else -1)
    sh(t, tc, "praca", two(540, z=1.0), two(540, z=1.04), cast=["e1", "e3", "e5"])
    ui(tag(w(9, "cidade"), tc, "A CIDADE NA PRAÇA"))
    clear(tc)
    P["truck"].at(tc, 0, x=300, y=G, s=0.9, flip=1, ph=0.0)
    P["truck"].at(tc + 0.05, B1[9] - tc, "lin", x=700, ph=4.0)
    f.effect(w(9, "freio"), "zap", 0.5, x=700, y=G - 300, s=0.8)
    f.shake(w(9, "freio"), 0.4, 14)
    sh(tc, B1[9], "street", two(540, z=1.0), two(560, z=1.06), cast=[])
    ui(pow_(w(9, "freio"), B1[9], "SEM FREIO!"))
    sfx((tc, "whoosh", 0.6), (w(9, "freio"), "boom", 0.6))

    # ===================================================================== 10. down the hill, straight at a little girl playing (L10)
    t = B0[10]
    tm = w(10, "menininha") - 0.1
    clear(t)
    P["truck"].at(t, 0, x=-300, y=G, s=0.9, flip=1, ph=0.0, )
    P["truck"].at(t + 0.05, tm - t, "lin", x=900, ph=6.0)
    f.effect(t + 0.1, "speed", tm - t, x=540, y=G - 300, s=1.0)
    sh(t, tm, "avenida", two(540, z=1.0), two(540, z=1.03), cast=[])
    ui(tag(w(10, "ladeira"), tm, "LADEIRA ABAIXO"))
    put(KID, tm, 540, s=0.55, expr="happy")
    for j in range(int((B1[10] - tm) / 0.3)):
        A[KID].at(tm + 0.3 * j, 0.15, jump=0.15 if j % 2 == 0 else 0.0)
    sh(tm, B1[10], "praca", (540, G - 230, 1.9), (540, G - 230, 2.0), cast=[KID])
    ui(tag(tm + 0.1, B1[10], "UMA MENININHA"))
    sfx((t + 0.1, "whoosh", 0.7))

    # ===================================================================== 11. everyone ran: the mayor ran, Alfredo ran first (L11)
    t = B0[11]
    ta = w(11, 6) - 0.1
    clear(t)
    for n, x in (("e1", 300), ("empresario", 700)):
        put(n, t, x, expr="scream", flip=-1, **ARMS_UP)
        A[n].at(t + 0.1, ta - t - 0.1, "lin", x=x - 900)
    f.effect(t + 0.1, "speed", ta - t, x=540, y=G - 300, s=1.0)
    sh(t, ta, "praca", two(540, z=1.0), two(540, z=1.03), cast=["e1", "empresario"])
    ui(tag(w(11, "prefeito"), ta, "O PREFEITO CORREU"))
    put("alfredo", ta, 700, expr="scream", flip=-1, **ARMS_UP)
    tg(0, ta, "alfredo", 700, "R$ 300 MIL")
    A["alfredo"].at(ta + 0.05, B1[11] - ta - 0.1, "lin", x=-200)
    P["pt0"].at(ta + 0.05, B1[11] - ta - 0.1, "lin", x=-180)
    sh(ta, B1[11], "praca", two(540, z=1.0), two(540, z=1.03), cast=["alfredo"])
    ui(tag(ta + 0.1, B1[11], "O ALFREDO PRIMEIRO"))
    sfx((t + 0.1, "whoosh", 0.6), (ta, "laugh_crowd", 0.3))

    # ===================================================================== 12. I ran the other way: jumped, grabbed her, rolled on the grass (L12)
    t = B0[12]
    tp = w(12, "pulei") - 0.1
    tr = w(12, "rolei") - 0.1
    clear(t)
    put("beto", t, 100, expr="effort")
    tg(0, t, "beto", 100, "R$ 1,00")
    A["beto"].at(t + 0.05, tp - t, "lin", x=500)
    P["pt0"].at(t + 0.05, tp - t, "lin", x=520)
    put(KID, t, 760, s=0.55, expr="shock")
    f.effect(t + 0.1, "speed", tp - t, x=400, y=G - 300, s=0.9)
    sh(t, tp, "praca", two(450, z=1.0), two(500, z=1.04), cast=["beto", KID])
    put("beto", tp, 560, expr="effort", **ARMS_UP)
    A["beto"].at(tp, 0.2, "out", jump=0.5, lean=30)
    A["beto"].at(tr - 0.1, 0.2, jump=0.0)
    put(KID, tp, 760, s=0.55, expr="shock")
    A[KID].at(tr, 0, x=-3000)
    put("beto", tr, 560, **LIE)
    A["beto"].at(tr, 0.6, "out", x=360)
    put(KID, tr, 420, y=G - 120, s=0.55, expr="cry")
    A[KID].at(tr, 0.6, "out", x=240)
    P["pt0"].at(tp, 0, x=-3000)
    f.effect(tr, "stars", B1[12] - tr, x=360, y=G - 200, s=0.8)
    sh(tp, B1[12], "garden", two(520, z=1.05), two(480, z=1.1), cast=["beto", KID])
    ui(tag(w(12, "peguei"), B1[12], "PEGUEI A MENININHA"))
    sfx((tp, "whoosh", 0.7), (tr, "boom", 0.6))

    # ===================================================================== 13. the truck passed by and stopped in a mountain of watermelons (L13)
    t = B0[13]
    tw = w(13, "parou") - 0.1
    clear(t)
    put("beto", t, 220, expr="shock")
    put(KID, t, 380, s=0.55, expr="shock")
    P["truck"].at(t, 0, x=-500, y=G, s=0.9, flip=1, ph=0.0)
    P["truck"].at(t + 0.05, tw - t, "lin", x=1600, ph=8.0)
    f.effect(t + 0.1, "speed", tw - t, x=540, y=G - 300, s=1.0)
    sh(t, tw, "praca", two(540, z=1.0), two(540, z=1.03), cast=["beto", KID])
    clear(tw)
    P["melon"].at(tw, 0, x=600, y=G, s=1.0, n=9.0)
    P["truck"].at(tw, 0, x=360, y=G, s=0.9, flip=1, ph=0.0)
    f.effect(tw, "burst", 0.6, x=600, y=G - 200, s=1.4)
    f.shake(tw, 0.5, 18)
    sh(tw, B1[13], "street", two(500, z=1.0), two(500, z=1.06), cast=[])
    ui(pow_(tw + 0.1, B1[13], "MELANCIA!"))
    sfx((tw, "boom", 0.8))

    # ===================================================================== 14. my forehead got hot; the tag changed: 1... 1000... a million! (L14)
    t = B0[14]
    a1 = w(14, 12) - 0.1
    clear(t)
    put("beto", t, 540, expr="shock")
    tg(0, t, "beto", 540, "R$ 1,00")
    P["pt0"].at(w(14, "mudar"), 0.3, glow=1.0)
    P["pt0"].at(a1, 0, txt="R$ 1,00")
    P["pt0"].at(w(14, "mil"), 0, txt="R$ 1.000")
    P["pt0"].at(w(14, 15), 0, txt="R$ 1 MILHÃO")
    sh(t, B1[14], "praca", cl(540, "beto", 1.35), cl(540, "beto", 1.6), cast=["beto"])
    ui(tag(w(14, "testa"), w(14, "mil"), "A TESTA ESQUENTOU"))
    sfx((w(14, "mil"), "ding", 0.6), (w(14, 15), "ding", 0.8))

    # ===================================================================== 15. numbers kept climbing; the whole town went silent (L15)
    t = B0[15]
    m = w(15, 6) - 0.1
    clear(t)
    put("beto", t, 540, expr="shock")
    tg(0, t, "beto", 540, "R$ 1 MILHÃO", glow=1.0)
    flip_txt(0, t + 0.2, m, ["R$ 5 MILHÕES", "R$ 50 MILHÕES", "R$ 1 BILHÃO"])
    sh(t, m, "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    ui(tag(t + 0.1, m, "NÃO PARAVA DE SUBIR"))
    put("beto", m, 540, expr="shock")
    tg(0, m, "beto", 540, "R$ 1 BILHÃO", glow=1.0)
    for n, x in (("e1", 160), ("e3", 920), ("empresario", 300), ("e5", 780)):
        put(n, m, x, s=0.9, expr="shock", flip=1 if x < 540 else -1, z=-40 if n in ("empresario", "e5") else 0)
    sh(m, B1[15], "praca", two(540, z=0.95), two(540, z=1.0), cast=["beto", "e1", "e3", "empresario", "e5"])
    ui(tag(m + 0.1, B1[15], "A CIDADE QUIETA"))
    sfx((t + 0.2, "ding", 0.5))

    # ===================================================================== 16. at the end, one word: "Priceless" (L16)
    t = B0[16]
    ti = w(16, 6) - 0.1
    clear(t)
    put("beto", t, 540, expr="joy", **ARMS_UP)
    tg(0, t, "beto", 540, "R$ 1 BILHÃO", glow=1.0)
    P["pt0"].at(ti, 0, txt="IMPAGÁVEL")
    P["pt0"].at(ti, 0.3, "back", s=0.8)
    f.effect(ti, "confetti", B1[16] - ti, x=540, y=G - 1200, s=1.3)
    sh(t, B1[16], "praca", cl(540, "beto", 1.3), cl(540, "beto", 1.45), cast=["beto"])
    sfx((ti, "ding", 0.9), (ti + 0.2, "laugh_crowd", 0.3))

    # ===================================================================== 17. the girl hugged her mum: the ice-cream shop owner (L17)
    t = B0[17]
    m = w(17, 8) - 0.1
    clear(t)
    put(KID, t, 380, s=0.55, expr="joy", **ARMS_UP)
    put("diretora", t, 640, expr="cry", flip=-1, **ARMS_UP)
    A[KID].at(t + 0.2, 0.6, "out", x=560)
    f.effect(t + 0.6, "hearts", m - t, x=600, y=G - 700, s=1.0)
    sh(t, m, "praca", two(520, z=1.15), two(560, z=1.22), cast=[KID, "diretora"])
    ui(tag(w(17, "abraçar"), m, "ABRAÇOU A MÃE"))
    put("diretora", m, 540, expr="joy", **ICE)
    sh(m, B1[17], "praca", cl(540, "diretora", 1.3), cl(540, "diretora", 1.4), cast=["diretora"])
    ui(tag(w(17, "dona"), B1[17], "DONA DA SORVETERIA"))
    sfx((t + 0.6, "ding", 0.5), (w(17, "dona"), "ui_pop", 0.5))

    # ===================================================================== 18. free ice cream for the rest of my life (L18)
    t = B0[18]
    clear(t)
    put("beto", t, 540, expr="joy", **ICE)
    tg(0, t, "beto", 540, "IMPAGÁVEL", glow=1.0)
    f.effect(t + 0.1, "sparkle", B1[18] - t, x=620, y=G - 420, s=1.0)
    sh(t, B1[18], "praca", cl(540, "beto", 1.35), cl(540, "beto", 1.45), cast=["beto"])
    ui(tag(w(18, "grátis"), B1[18], "SORVETE GRÁTIS PRA SEMPRE"))
    sfx((w(18, "grátis"), "ding", 0.7))

    # ===================================================================== 19. Alfredo who ran away? tag fell to two reais (L19)
    t = B0[19]
    tc = w(19, "caiu") - 0.1
    clear(t)
    put("alfredo", t, 540, expr="worried")
    tg(0, t, "alfredo", 540, "R$ 300 MIL")
    sh(t, tc, "avenida", cl(540, "alfredo", 1.3), cl(540, "alfredo", 1.4), cast=["alfredo"])
    ui(tag(w(19, "fugiu"), tc, "O QUE FUGIU"))
    flip_txt(0, tc, tc + 0.8, ["R$ 30 MIL", "R$ 300", "R$ 2,00"])
    A["alfredo"].at(tc, 0.2, expr="cry", **SHRUG)
    f.shake(tc + 0.8, 0.4, 14)
    sh(tc, B1[19], "avenida", cl(540, "alfredo", 1.4), cl(540, "alfredo", 1.55), cast=["alfredo"])
    sfx((tc, "whoosh", 0.5), (tc + 0.8, "ui_error", 0.7))

    # ===================================================================== 20. now he's worth less than the baker's dog (L20)
    t = B0[20]
    clear(t)
    put("alfredo", t, 360, expr="cry", **SHRUG)
    tg(0, t, "alfredo", 360, "R$ 2,00")
    P["dog"].at(t, 0, x=740, y=G, s=1.0, wag=0.0, flip=-1)
    for j in range(int((B1[20] - t) / 0.3)):
        P["dog"].at(t + 0.3 * j, 0.15, wag=1.0 if j % 2 else 0.0)
    P["pt1"].at(t, 0, x=700, y=G - 470, s=0.62, txt="R$ 50", a=1.0)
    sh(t, B1[20], "bakery", two(540, z=1.05), two(540, z=1.1), cast=["alfredo"])
    ui(tag(t + 0.1, B1[20], "MENOS QUE O CACHORRO"))
    sfx((t + 0.1, "laugh_crowd", 0.5))

    # ===================================================================== 21. how much is your tag worth? comment! (L21)
    t = B0[21]
    clear(t)
    put("beto", t, 540, expr="joy", **POINT)
    tg(0, t, "beto", 540, "IMPAGÁVEL", glow=1.0)
    f.effect(t + 0.1, "quest", END - t, x=540, y=G - 1300, s=1.2)
    sh(t, END, "praca", cl(540, "beto", 1.25), push(cl(540, "beto", 1.25), 1.06), cast=["beto"])
    ui(tag(t + 0.1, BLACK, "QUANTO VALE A SUA?"))
    sfx((w(21, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(0, BLACK + 0.3, top="COMENTA!", msg="QUANTO VOCÊ VALE?")))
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
