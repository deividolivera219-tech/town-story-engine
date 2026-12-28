"""'Raissa', part 1 of 2. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice raissa1 && python -m toon2d.beto_voice raissa1      word timings
python -m toon2d.raissa1 --check                                            check_*.jpg
python -m toon2d.raissa1                                                    out.mp4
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
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "raissa1")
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
    am = copy.copy(LOOKS["alfredo"])
    am.shirt, am.extras = LOOKS["beto"].shirt, set()
    LOOKS["alfredo_mol"] = am
    br = copy.copy(LOOKS["leticia"])
    br.hair, br.hair_style, br.shirt, br.pants, br.dress, br.eyes = 0x1A120C, "pony", 0x9B5DE5, 0x9B5DE5, 0x9B5DE5, 0x2E5E9E
    LOOKS["bruna"] = br
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "garota", "alfredo_f", "pobre", "professora", "leticia", "alfredo_mol", "bruna", "raissa", "mal1", "mal2", "mal3", "beto_mal", "beto_tat", "beto_cap", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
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

    bal("bnossa", "NOSSA, BETO! AGORA SIM!")
    bal("bfalta", "MAS AINDA FALTA UMA COISINHA...")
    bal("bmeu", "AGORA VOCÊ É MEU, BETO!")
    RULES = []
    FLOW = dict(hold=BZ.buque, **HOLD)
    BREAD = dict(hold=PB.pao, **HOLD)
    HOSE = dict(hold=RA.mangueira, armR=70, elbR=-30)
    CROSS = dict(armL=60, elbL=-120, armR=60, elbR=-120)
    WAVE = dict(armR=150, elbR=30)
    RIDE = dict(armR=70, elbR=-20, armL=60, elbL=-10)

    def ride(t, x, who="beto_mal", fl=1, s=1.0, back=None, x1=None, t1=None):
        """who rides the bike (front to +x for fl=1); back sits behind; drive to x1 by t1."""
        P["moto"].at(t, 0, x=x, y=G, s=s, flip=fl, ph=0.0)
        put(who, t, x - 110 * fl * s, y=G - 105 * s, s=s, expr="joy", flip=fl, **RIDE)
        if back:
            put(back, t, x - 175 * fl * s, y=G - 105 * s, s=s, expr="love", flip=fl, z=-10, armR=60, elbR=40)
        if x1 is not None:
            dx = x1 - x
            P["moto"].at(t + 0.05, t1 - t - 0.05, "lin", x=x1, ph=abs(dx) / 120)
            A[who].at(t + 0.05, t1 - t - 0.05, "lin", x=x1 - 110 * fl * s)
            if back:
                A[back].at(t + 0.05, t1 - t - 0.05, "lin", x=x1 - 175 * fl * s)

    def wave_all(names, t0, t1):
        for n in names:
            for j in range(int((t1 - t0) / 0.3)):
                A[n].at(t0 + 0.3 * j, 0.15, elbR=30 if j % 2 else 70)

    # ===================================================================== 0. hook: everyone knows Raissa (L0)
    t = 0.0
    tr = w(0, "raissa") - 0.1
    clear(t)
    put("raissa", t, 1250, expr="smug", flip=-1)
    A["raissa"].at(0.05, 1.6, "out", x=540)
    for n, x, fl in (("mal1", 170, 1), ("mal2", 900, -1), ("e1", 330, 1)):
        put(n, t, x, expr="neutral", flip=fl)
        A[n].at(0.9, 0.2, "back", expr="love", jump=0.2)
        A[n].at(1.15, 0.2, jump=0.0)
    f.effect(0.9, "hearts", tr - 0.9, x=540, y=G - 700, s=1.2)
    sh(t, tr, "praca", two(540, z=1.0), two(540, z=1.06), cast=["raissa", "mal1", "mal2", "e1"])
    sfx((0.9, "ding", 0.5))
    put("raissa", tr, 540, expr="smug", **dict(armR=150, elbR=40))
    f.effect(tr, "sparkle", B1[0] - tr, x=540, y=G - 500, s=1.1)
    sh(tr, B1[0], "praca", cl(540, "raissa", 1.4), cl(540, "raissa", 1.5), cast=["raissa"])
    lab(0, tr, "RAISSA", 540, n="raissa")
    RULES.append(rule(0.05, tr, "TODO MUNDO CONHECE"))
    sfx((tr, "ui_pop", 0.6))

    # ===================================================================== 1. the whole neighbourhood knew her... too well (L1)
    t = B0[1]
    m = w(1, 7) - 0.1
    clear(t)
    put("raissa", t, 540, expr="happy", **WAVE)
    for n, x, fl in (("e1", 130, 1), ("e2", 300, 1), ("e4", 780, -1), ("e5", 950, -1)):
        put(n, t, x, expr="happy", flip=fl, **WAVE)
    wave_all(["raissa", "e1", "e2", "e4", "e5"], t, m)
    sh(t, m, "bairro", two(540, z=0.95), two(540, z=1.02), cast=["raissa", "e1", "e2", "e4", "e5"])
    ui(tag(t + 0.1, m, "O BAIRRO INTEIRO"))
    clear(m)
    put("raissa", m, 540, expr="smug")
    f.effect(m + 0.2, "quest", B1[1] - m, x=540, y=G - 650, s=1.0)
    sh(m, B1[1], "bairro", cl(540, "raissa", 1.4), cl(540, "raissa", 1.55), cast=["raissa"])
    ui(tag(w(1, "até"), B1[1], "ATÉ DEMAIS..."))
    sfx((w(1, "até"), "ui_pop", 0.5))

    # ===================================================================== 2. the baker, the neighbour, the neighbour's cousin (L2)
    t = B0[2]
    m1 = w(2, 5) - 0.1
    m2 = w(2, 8) - 0.1
    for t0, t1, n, sc, txt in ((t, m1, "chef", "bakery", "O PADEIRO"), (m1, m2, "homem", "house_simple", "O VIZINHO"),
                               (m2, B1[2], "e5", "bairro", "O PRIMO DO VIZINHO")):
        clear(t0)
        put(n, t0, 380, expr="love")
        put("raissa", t0, 680, expr="smile", flip=-1)
        P["heart"].at(t0, 0, x=530, y=G - 900, s=0.1, split=0.0)
        P["heart"].at(t0 + 0.05, 0.35, "back", s=0.4)
        sh(t0, t1, sc, two(530, z=1.15), two(530, z=1.22), cast=[n, "raissa"])
        ui(tag(t0 + 0.05, t1, txt))
        sfx((t0 + 0.05, "ding", 0.4))

    # ===================================================================== 3. I was crazy for her; the only one she didn't want (L3)
    t = B0[3]
    m = w(3, "mas") - 0.1
    clear(t)
    put("beto", t, 540, expr="love")
    f.effect(t + 0.1, "hearts", m - t, x=540, y=G - 650, s=1.1)
    sh(t, m, "praca", cl(540, "beto", 1.4), cl(540, "beto", 1.5), cast=["beto"])
    lab(0, w(3, "beto"), "BETO", 540)
    ui(tag(w(3, "louco"), m, "LOUCO POR ELA"))
    ROT[0].at(m, 0, x=-3000)
    put("beto", m, 360, expr="sad", **PLEAD)
    put("raissa", m, 700, expr="angry", flip=1, **CROSS)
    sh(m, B1[3], "praca", two(530, z=1.15), two(530, z=1.22), cast=["beto", "raissa"])
    ui(tag(m + 0.1, B1[3], "O ÚNICO QUE ELA NÃO QUERIA"))
    sfx((m + 0.1, "ui_error", 0.5))

    # ===================================================================== 4. flowers in the trash; left on read (L4)
    t = B0[4]
    tj = w(4, 3) - 0.1
    m = w(4, 7) - 0.1
    clear(t)
    put("beto", t, 360, expr="happy", **FLOW)
    put("raissa", t, 700, expr="neutral", flip=-1)
    P["lixo"].at(t, 0, x=930, y=G, s=0.9, tip=0.0)
    sh(t, tj, "bairro", two(560, z=1.1), two(560, z=1.16), cast=["beto", "raissa"])
    ui(tag(w(4, "flores"), tj, "FLORES"))
    A["beto"].at(tj, 0, hold=None, expr="shock")
    put("raissa", tj, 700, expr="angry", flip=1, hold=BZ.buque, armR=150, elbR=20)
    A["raissa"].at(tj + 0.4, 0.15, hold=None, armR=60, elbR=10)
    f.effect(tj + 0.45, "burst", 0.6, x=930, y=G - 250, s=1.0)
    sh(tj, m, "bairro", two(660, z=1.15), two(660, z=1.22), cast=["beto", "raissa"])
    ui(pow_(tj + 0.45, m, "NO LIXO!"))
    sfx((tj + 0.45, "boom", 0.5))
    clear(m)
    put("beto", m, 540, expr="sad", hold=BZ.celular, **HOLD)
    sh(m, B1[4], "sala_casa", two(540, z=1.1), two(540, z=1.16), cast=["beto"])
    ui(BZ.chat(m, B1[4], "RAISSA", [("Oi, Raissa!", m + 0.1, 1), ("Bora sair?", m + 0.6, 1),
                                     ("Visualizado", w(4, "vácuo") - 0.3, 0)]))
    ui(tag(w(4, "vácuo"), B1[4], "VÁCUO"))
    sfx((m + 0.1, "ui_pop", 0.5), (m + 0.6, "ui_pop", 0.5), (w(4, "vácuo"), "ui_error", 0.5))

    # ===================================================================== 5. she looked at me like I was invisible (L5)
    t = B0[5]
    clear(t)
    put("beto", t, 380, expr="sad", inv=1.0, **PLEAD)
    put("raissa", t, 700, expr="neutral", flip=-1, lookx=-0.9)
    sh(t, B1[5], "praca", two(540, z=1.15), two(540, z=1.22), cast=["beto", "raissa"])
    ui(tag(w(5, "invisível"), B1[5], "INVISÍVEL"))
    sfx((w(5, "invisível"), "whoosh", 0.5))

    # ===================================================================== 6. then I noticed something (L6)
    t = B0[6]
    clear(t)
    A["beto"].at(t, 0, inv=0.0)
    put("beto", t, 540, expr="shock", armR=30, elbR=140)
    f.effect(t + 0.1, "quest", B1[6] - t, x=540, y=G - 650, s=1.0)
    sh(t, B1[6], "praca", cl(540, "beto", 1.5), cl(540, "beto", 1.65), cast=["beto"])
    ui(tag(t + 0.1, B1[6], "PERAÍ..."))
    sfx((t + 0.1, "ding", 0.5))

    # ===================================================================== 7. every guy she liked: tattoo, cap, chain, bike (L7)
    t = B0[7]
    k1, k2, k3, k4 = (w(7, "tatuagem") - 0.1, w(7, "boné") - 0.1, w(7, "corrente") - 0.1, w(7, 15) - 0.1)
    clear(t)
    for n, x, fl in (("mal1", 220, 1), ("mal2", 860, -1)):
        put(n, t, x, expr="smug", flip=fl, **FISTS)
    put("raissa", t, 540, expr="love")
    sh(t, k1, "praca", two(540, z=1.0), two(540, z=1.06), cast=["raissa", "mal1", "mal2"])
    ui(tag(t + 0.1, k1, "TODO CARA QUE ELA DAVA BOLA"))
    for t0, t1, n, z, dy, txt in ((k1, k2, "mal1", 2.2, 330, "TATUAGEM"), (k2, k3, "mal2", 2.2, 470, "BONÉ"),
                                  (k3, k4, "mal3", 2.4, 360, "CORRENTE")):
        clear(t0)
        put(n, t0, 540, expr="smug", **FISTS)
        f.effect(t0 + 0.05, "sparkle", t1 - t0, x=540, y=G - dy, s=0.9)
        sh(t0, t1, "praca", (540, G - dy, z), (540, G - dy, z * 1.06), cast=[n])
        ui(tag(t0 + 0.05, t1, txt))
        sfx((t0 + 0.05, "ui_pop", 0.5))
    clear(k4)
    ride(k4, 300, "mal1", x1=760, t1=B1[7])
    sh(k4, B1[7], "street", two(540, z=1.0), two(540, z=1.05), cast=["mal1"])
    ui(pow_(k4 + 0.1, B1[7], "MOTO!"))
    sfx((k4, "whoosh", 0.6))

    # ===================================================================== 8. broke my piggy bank and bought a bike (L8)
    t = B0[8]
    tq = w(8, "quebrei") - 0.05
    m = w(8, "comprei") - 0.1
    clear(t)
    put("beto", t, 380, expr="effort", **ARMS_UP)
    P["cofre"].at(t, 0, x=700, y=G, s=1.0, broken=0.0)
    P["cofre"].at(tq + 0.3, 0.2, "back", broken=1.0)
    A["beto"].at(tq + 0.2, 0.12, armL=40, armR=40, elbL=10, elbR=10)
    f.effect(tq + 0.3, "coins", m - tq, x=700, y=G - 200, s=1.1)
    f.shake(tq + 0.3, 0.3, 12)
    sh(t, m, "sala_casa", two(540, z=1.1), two(540, z=1.16), cast=["beto"])
    ui(tag(t + 0.1, m, "O COFRINHO"))
    sfx((tq + 0.3, "boom", 0.6))
    clear(m)
    P["moto"].at(m, 0, x=640, y=G, s=1.0, flip=1, ph=0.0)
    put("beto", m, 300, expr="joy", **ARMS_UP)
    f.effect(m + 0.1, "sparkle", B1[8] - m, x=640, y=G - 250, s=1.2)
    f.effect(m + 0.1, "confetti", B1[8] - m, x=540, y=G - 1000, s=1.2)
    sh(m, B1[8], "street", two(500, z=1.05), two(500, z=1.1), cast=["beto"])
    ui(pow_(w(8, "moto"), B1[8], "UMA MOTO!"))
    sfx((w(8, "moto"), "ding", 0.7))

    # ===================================================================== 9. rode past her house: crazy... for the bike (L9)
    t = B0[9]
    tl = w(9, "louquinha") - 0.1
    m = w(9, "pela") - 0.1
    clear(t)
    P["door"].at(t, 0, x=820, y=G, s=1.0, lock=0.0, open=1.0, knock=0.0)
    put("raissa", t, 820, expr="neutral", flip=-1, z=-50)
    ride(t, -200, "beto", x1=500, t1=tl - 0.1)
    A["raissa"].at(tl, 0.2, "back", expr="love", jump=0.25, **ARMS_UP)
    A["raissa"].at(tl + 0.3, 0.2, jump=0.0)
    f.effect(tl, "hearts", m - tl, x=820, y=G - 650, s=1.0)
    sh(t, m, "house_simple", two(560, z=1.0), two(560, z=1.06), cast=["beto", "raissa"])
    ui(tag(tl, m, "LOUQUINHA..."))
    sfx((t + 0.1, "whoosh", 0.5), (tl, "ding", 0.6))
    clear(m)
    P["moto"].at(m, 0, x=540, y=G, s=1.0, flip=1, ph=0.0)
    put("raissa", m, 700, expr="love", flip=-1, lean=-18, armL=70, elbL=30, z=400)
    put("beto", m, 200, expr="worried", **SHRUG)
    f.effect(m, "hearts", B1[9] - m, x=600, y=G - 500, s=1.0)
    sh(m, B1[9], "house_simple", two(500, z=1.1), two(500, z=1.16), cast=["beto", "raissa"])
    ui(pow_(m + 0.1, B1[9], "PELA MOTO!"))
    sfx((m + 0.1, "ui_pop", 0.6))

    # ===================================================================== 10. "Now we're talking! ... but one little thing is missing" (L10)
    t = B0[10]
    m = w(10, 7) - 0.1
    clear(t)
    put("raissa", t, 700, expr="joy", flip=-1)
    put("beto", t, 380, expr="happy")
    sh(t, m, "house_simple", two(540, z=1.2), two(540, z=1.27), cast=["beto", "raissa"])
    bub("bnossa", t + 0.1, m, 650, 520, side=-1)
    sfx((t + 0.1, "ui_pop", 0.5))
    put("raissa", m, 700, expr="smug", flip=-1, **POINT)
    put("beto", m, 380, expr="worried")
    f.effect(m + 0.2, "quest", B1[10] - m, x=380, y=G - 650, s=1.0)
    sh(m, B1[10], "house_simple", two(540, z=1.25), two(540, z=1.32), cast=["beto", "raissa"])
    bub("bfalta", m + 0.05, B1[10], 650, 520, side=-1)
    sfx((m + 0.05, "ui_pop", 0.5))

    # ===================================================================== 11. tattoo, cap, golden chain (L11)
    t = B0[11]
    k1, k2, k3 = w(11, "tatuagem") - 0.1, w(11, "comprei") - 0.1, w(11, 10) - 0.1
    clear(t)
    put("beto", t, 540, expr="neutral")
    sh(t, k1, "bairro", two(540, z=1.15), two(540, z=1.2), cast=["beto"])
    ui(tag(t + 0.1, k1, "NO OUTRO DIA"))
    for t0, t1, n, txt in ((k1, k2, "beto_tat", "TATUAGEM"), (k2, k3, "beto_cap", "BONÉ"), (k3, B1[11], "beto_mal", "CORRENTE DOURADA")):
        clear(t0)
        put(n, t0, 540, expr="smug", **FISTS)
        f.effect(t0 + 0.05, "sparkle", t1 - t0, x=540, y=G - 420, s=1.0)
        f.effect(t0 + 0.05, "burst", 0.5, x=540, y=G - 420, s=1.0)
        sh(t0, t1, "bairro", cl(540, "beto", 1.5), cl(540, "beto", 1.6), cast=[n])
        ui(tag(t0 + 0.05, t1, txt))
        sfx((t0 + 0.05, "zap", 0.5))

    # ===================================================================== 12. rode by again: the whole street stopped (L12)
    t = B0[12]
    m = w(12, 7) - 0.1
    clear(t)
    ride(t, -250, "beto_mal", x1=560, t1=m - 0.05)
    f.effect(t + 0.1, "speed", m - t, x=300, y=G - 250, s=1.0)
    sh(t, m, "bairro", two(540, z=1.0), two(540, z=1.05), cast=["beto_mal"])
    sfx((t + 0.1, "whoosh", 0.6))
    for n, x, fl in (("e1", 150, 1), ("e2", 330, 1), ("e4", 760, -1), ("e6", 930, -1)):
        put(n, m, x, expr="shock", flip=fl, **ARMS_UP)
    ride(m, 560, "beto_mal")
    sh(m, B1[12], "bairro", two(540, z=0.95), two(540, z=1.02), cast=["beto_mal", "e1", "e2", "e4", "e6"])
    ui(tag(m + 0.1, B1[12], "O BAIRRO INTEIRO PAROU"))
    sfx((m + 0.1, "ui_pop", 0.5))

    # ===================================================================== 13. the baker dropped his bread; the neighbour the hose (L13)
    t = B0[13]
    m = w(13, 5) - 0.1
    clear(t)
    put("chef", t, 540, expr="shock", **BREAD)
    A["chef"].at(w(13, "largou"), 0, hold=None, **ARMS_UP)
    f.effect(w(13, "largou"), "burst", 0.5, x=600, y=G - 300, s=0.9)
    sh(t, m, "bakery", cl(540, "chef", 1.3), cl(540, "chef", 1.4), cast=["chef"])
    ui(tag(w(13, "largou"), m, "LARGOU O PÃO"))
    sfx((w(13, "largou"), "boom", 0.4))
    clear(m)
    put("homem", m, 540, expr="shock", **HOSE)
    A["homem"].at(w(13, "derrubou"), 0, hold=None, **ARMS_UP)
    f.effect(w(13, "derrubou"), "rain", B1[13] - w(13, "derrubou"), x=540, y=G - 900, s=0.8)
    sh(m, B1[13], "house_simple", cl(540, "homem", 1.3), cl(540, "homem", 1.4), cast=["homem"])
    ui(tag(w(13, "derrubou"), B1[13], "DERRUBOU A MANGUEIRA"))
    sfx((w(13, "derrubou"), "boom", 0.4))

    # ===================================================================== 14. Raissa hopped on the back: "you're mine now!" (L14)
    t = B0[14]
    ts = w(14, "subiu") - 0.1
    clear(t)
    ride(t, 560, "beto_mal")
    put("raissa", t, 1150, expr="love", flip=-1)
    A["raissa"].at(t + 0.05, ts - t, "out", x=760)
    sh(t, ts + 0.3, "bairro", two(540, z=1.05), two(540, z=1.1), cast=["beto_mal", "raissa"])
    clear(ts + 0.3)
    ride(ts + 0.3, 560, "beto_mal", back="raissa")
    f.effect(ts + 0.4, "hearts", B1[14] - ts, x=450, y=G - 650, s=1.0)
    sh(ts + 0.3, B1[14], "bairro", two(480, z=1.25), two(480, z=1.32), cast=["beto_mal", "raissa"])
    bub("bmeu", w(14, 7), B1[14], 560, 480)
    sfx((ts + 0.3, "ding", 0.5), (w(14, 7), "ui_pop", 0.5))

    # ===================================================================== 15. the only one she didn't want... now the only one she wanted (L15)
    t = B0[15]
    m = w(15, "agora") - 0.1
    clear(t)
    put("beto", t, 380, expr="sad", **PLEAD)
    put("raissa", t, 700, expr="angry", flip=1, **CROSS)
    sh(t, m, "praca", two(540, z=1.15), two(540, z=1.22), cast=["beto", "raissa"])
    ui(tag(t + 0.1, m, "ANTES..."))
    clear(m)
    put("beto_mal", m, 400, expr="smug", **FISTS)
    put("raissa", m, 640, expr="love", flip=-1, lean=-8, armL=70, elbL=40)
    f.effect(m, "hearts", B1[15] - m, x=520, y=G - 700, s=1.1)
    sh(m, B1[15], "praca", two(520, z=1.2), two(520, z=1.28), cast=["beto_mal", "raissa"])
    ui(pow_(w(15, 10), B1[15], "AGORA ELA QUERIA!"))
    sfx((m, "ding", 0.6))

    # ===================================================================== 16. but what happened next... nobody expected (L16)
    t = B0[16]
    m = w(16, "ninguém") - 0.1
    clear(t)
    ride(t, 300, "beto_mal", back="raissa", x1=800, t1=m)
    sh(t, m, "bairro_noite", two(540, z=1.0), two(540, z=1.06), cast=["beto_mal", "raissa"])
    ui(tag(t + 0.1, m, "MAS..."))
    sfx((t + 0.1, "whoosh", 0.4))
    clear(m)
    ride(m, 640, "beto_mal", back="raissa")
    f.effect(m, "quest", B1[16] - m, x=540, y=G - 750, s=1.1)
    f.effect(m + 0.3, "flash", 0.3, x=540, y=G - 900, s=1.0)
    f.shake(m + 0.3, 0.4, 14)
    sh(m, B1[16], "bairro_noite", two(540, z=1.25), two(540, z=1.32), cast=["beto_mal", "raissa"])
    ui(tag(m + 0.1, B1[16], "NINGUÉM ESPERAVA..."))
    sfx((m + 0.3, "boom", 0.6))

    # ===================================================================== 17. part 2? comment! (L17)
    t = B0[17]
    clear(t)
    ride(t, 600, "beto_mal", back="raissa")
    f.effect(t + 0.1, "quest", END - t, x=480, y=G - 750, s=1.0)
    sh(t, END, "bairro_noite", two(500, z=1.2), push(two(500, z=1.2), 1.08), cast=["beto_mal", "raissa"])
    ui(tag(t + 0.1, BLACK, "QUER A PARTE 2?"))
    sfx((w(17, "comenta"), "ui_pop", 0.6))
    ui((BLACK + 0.3, END, PB.parte_f(1, BLACK + 0.3, msg="COMENTA PARTE 2!")))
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


SECTIONS = [(0,"light"),(B0[16],"dark")]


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
