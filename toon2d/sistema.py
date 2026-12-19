"""'Beto morreu, mas um sistema escolheu ele!' (part 2 of cacador): Beto wakes in a hospital, the system window picks
him as a player, the absurd daily mission, he ignores it, the punishment desert and its sand beasts, the return,
the stats, and the next daily mission. Original art. Monsters stay cartoon: dust, roars, no blood.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/sistema/audio/narracao_original.mp3).

python -m toon2d.nariz_voice sistema && python -m toon2d.beto_voice sistema   word timings
python -m toon2d.sistema --check                                             check_*.jpg (one tile per shot)
python -m toon2d.sistema                                                     out.mp4
"""
import json
import os
import subprocess
import sys
import time

import skia

from . import scenes as S
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401  (registers quest fx)
from . import telao as TL
from . import cacador_art as CA
from . import sistema_art as SA
from .engine import Film, render
from .gfx import fill, text
from .vingadores import REST, ARMS_UP, FISTS, POINT, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "sistema")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 2.5                                                  # room for the part-3 teaser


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
LOOKS = SA.looks(ES.LOOKS)
W, Y, R, BLUE = 0xFFFFFF, 0xF2C230, CA.RED, CA.BLUE
LOW = (540, G - 330, 1.6)                                                    # Beto low in frame, window above


def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    TL.LOOKS.update(LOOKS)
    PEOPLE = ["beto_paciente", "medico", "medica"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet, med, mda = A["beto_paciente"], A["medico"], A["medica"]

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def hide(*aa, t):
        for a in aa:
            a.at(t, 0, x=-3000)

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease", front=None):
        if t1 - t0 > 3.0:                                                      # too long: cut in closer halfway
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e, front)
            c2 = push(c1 or c0, 1.25)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e, None)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e, front=front)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto_paciente", z=2.3, y=G):
        return x, y - 410 * H[n] + 10, z

    def steps(t0, t1, gap=0.18, g=0.4, kind="step_carpet"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def tremble(a, t0, t1, rate=0.12):
        k = 0
        while t0 + k * rate < t1:
            a.at(t0 + k * rate, rate * 0.8, lean=(4 if k % 2 == 0 else -4))
            k += 1
        a.at(t1, 0.1, lean=0)

    # ------------------------------------------------------------------ props
    bed = f.prop("leito", SA.leito, x=-3000, y=G + 60, s=1.0, z=0)
    head = f.prop("cabeceira", SA.cabeceira, x=-3000, y=G, s=1.0, z=-400)
    BED = ["leito", "cabeceira"]
    stat = f.prop("estatua", CA.estatua, x=-3000, y=G - 40, s=1.0, eye=1.0, arm=0.0, step=0.0, dark=0.0, ph=0.0,
                  z=-200)
    fer = [f.prop("fera%d" % k, SA.fera, x=-3000, y=G, s=1.0, ph=0.0, flip=-1, roar=0.0, z=-50) for k in range(3)]
    for k, fp in enumerate(fer):
        fp.at(0, END, "lin", ph=END + k * 0.37)
    FER = ["fera0", "fera1", "fera2"]
    door = f.prop("saida", SA.saida, x=-3000, y=G - 40, s=1.0, ph=0.0, a=1.0, z=-300)
    door.at(0, END, "lin", ph=END)
    gate = f.prop("portal", CA.portal, x=-3000, y=G - 60, s=1.0, ph=0.0, color=0xF2C230, z=-150)
    gate.at(0, END, "lin", ph=END)

    def inbed(t, x=540, y=G, **kw):
        put(bet, t, x, y, **kw)
        bed.at(t, 0, x=x, y=y + 70)
        head.at(t, 0, x=x, y=y + 10)

    def roar(fp, t, g=0.7):
        fp.at(t, 0.15, roar=1.0)
        fp.at(t + 0.6, 0.2, roar=0.0)
        sfx((t, "roar", g))

    # ===================================================================== 1. the awakening (L0-L1)
    t = 0.0                                                                  # hook: the statue's last blow
    stat.at(t, 0, x=540, y=G - 300, s=1.0, eye=1.0, arm=1.0)
    stat.at(0.25, 0.12, arm=0.15)
    f.shake(0.35, 0.5, 40)
    f.effect(0.35, "dust", 0.8, x=540, y=G - 200, s=2.0)
    f.effect(0.35, "flash", 0.3, x=540, y=G - 500, s=2.0)
    sh(t, w(0, "beto") - 0.05, "salao", (540, 650, 0.55), (540, 650, 0.62), props=["estatua"], e="out")
    ui(rule(0.05, w(0, "abriu") - 0.1, "BETO FOI ESCOLHIDO POR UM SISTEMA MISTERIOSO"),
       CA.escuro(1.2, w(0, "beto") - 0.05))
    sfx((0.0, "rise", 0.5), (0.35, "boom", 0.9), (0.4, "thud", 0.8), (1.3, "powerdown", 0.5))
    t = w(0, "beto") - 0.05                                                  # eyes snap open
    inbed(t, expr="neutral", blink=1.0)
    bet.at(w(0, "abriu"), 0.12, blink=0.0, expr="shock")
    sh(t, w(0, "percebeu") - 0.05, "hospital", cl(540, z=2.4), push(cl(540, z=2.4), 1.06), cast=["beto_paciente"],
       props=BED)
    ui(CA.escuro(t, w(0, "abriu"), 255, 0))
    sfx((t + 0.1, "beep", 0.4), (w(0, "abriu"), "zap", 0.5), (w(0, "abriu") + 0.6, "beep", 0.4))
    t = w(0, "percebeu") - 0.05                                              # a hospital room
    inbed(t, expr="shock", lookx=-0.8)
    bet.at(t + 0.6, 0.25, lookx=0.8)
    bet.at(t + 1.2, 0.25, lookx=0.0, expr="worried")
    sh(t, B1[0], "hospital", (540, G - 420, 0.8), (540, G - 420, 0.86), cast=["beto_paciente"], props=BED)
    ui(name(w(0, "hospital") - 0.1, B1[0], "HOSPITAL"))
    sfx((t + 0.2, "beep", 0.4), (t + 1.2, "beep", 0.4))
    t = B0[1]                                                                # alive?! feels his face
    inbed(t, expr="shock", armL=120, elbL=-140, armR=120, elbR=-140)
    f.effect(t + 0.3, "quest", 1.4, x=540, y=G - 700, s=1.0)
    sh(t, w(1, "como") - 0.05, "hospital", cl(540, z=1.9), push(cl(540, z=1.9), 1.08), cast=["beto_paciente"],
       props=BED)
    sfx((t + 0.3, "ui_question", 0.5))
    t = w(1, "como") - 0.05                                                  # the doctors can't believe it either
    inbed(t, x=420, expr="shock", lookx=0.8)
    put(med, t, 820, G - 30, flip=-1, expr="shock", hold=SA.prancheta, lookx=-0.8, armR=40, elbR=-100)
    put(mda, t, 1020, G - 60, flip=-1, expr="shock", lookx=-0.8)
    sh(t, B1[1], "hospital", (640, G - 420, 0.9), (640, G - 420, 0.95), cast=["beto_paciente", "medico", "medica"],
       props=BED)
    ui(pow_(w(1, "vivo") - 0.1, B1[1], "VIVO?!"))
    sfx((w(1, "vivo"), "ding", 0.6))

    # ===================================================================== 2. the mysterious message (L2-L4)
    t = B0[2]                                                                # alone, trying to think
    hide(med, mda, t=t)
    inbed(t, expr="worried", looky=-0.4, armR=120, elbR=-150)
    f.effect(t + 0.2, "quest", w(2, "uma") - t - 0.3, x=540, y=G - 700, s=0.9)
    sh(t, w(2, "uma") - 0.05, "hospital", (540, G - 430, 1.1), (540, G - 440, 1.18), cast=["beto_paciente"],
       props=BED)
    sfx((t + 0.3, "tick", 0.4), (t + 1.3, "tick", 0.4))
    t = w(2, "uma") - 0.05                                                   # blue light in front of his eyes
    inbed(t, expr="shock", looky=-0.2)
    f.effect(w(2, "mensagem"), "glow", B1[2] - w(2, "mensagem"), x=540, y=G - 700, s=1.2)
    sh(t, B1[2], "hospital", cl(540, z=2.2), push(cl(540, z=2.2), 1.08), cast=["beto_paciente"], props=BED)
    ui(SA.janela(w(2, "mensagem"), B1[2], "[ SISTEMA ]", [("NOVA MENSAGEM...", W, 56, None)], y=620))
    sfx((w(2, "mensagem"), "beep", 0.7), (w(2, "mensagem") + 0.05, "ui_maximize", 0.6))
    t = B0[3]                                                                # PARABÉNS... JOGADOR!
    inbed(t, y=G + 300, expr="shock", looky=-0.6)
    sh(t, w(4, "como") - 0.05, "hospital", LOW, push(LOW, 1.04), cast=["beto_paciente"], props=BED)
    t2 = w(4, "como") - 0.05
    bet.at(t2, 0.2, expr="joy")
    sh(t2, B1[4], "hospital", push(LOW, 1.04), push(LOW, 1.1), cast=["beto_paciente"], props=BED)
    ui(SA.janela(B0[3], B1[4], "[ SISTEMA ]", [("PARABÉNS!", W, 76, w(3) - 0.05),
                                               ("VOCÊ FOI SELECIONADO", W, 54, w(4) - 0.05),
                                               ("COMO JOGADOR!", BLUE, 60, w(4, "como") - 0.05)]),
       rule(B0[3] + 0.05, B1[4], "BETO FOI ESCOLHIDO POR UM SISTEMA MISTERIOSO"))
    sfx((B0[3], "ui_maximize", 0.6), (w(3), "ding", 0.6), (w(4, "jogador"), "ui_confirm", 0.6))

    # ===================================================================== 3. the system: only he sees it (L5-L7)
    t = B0[5]                                                                # pokes the window: his finger goes through
    inbed(t, y=G + 300, expr="worried", looky=-0.6, **POINT)
    bet.at(t + 0.5, 0.2, armR=150, elbR=-20)
    bet.at(t + 0.9, 0.2, **POINT)
    f.effect(t + 0.2, "quest", w(5, "confuso") - t, x=760, y=G - 100, s=0.9)
    sh(t, w(5, "confuso") - 0.05, "hospital", LOW, push(LOW, 1.05), cast=["beto_paciente"], props=BED)
    ui(SA.janela(t, w(5, "confuso") - 0.05, "[ SISTEMA ]", [("JOGADOR: BETO", W, 60, t)], typing=False))
    sfx((t + 0.5, "ui_toggle", 0.5), (t + 0.9, "ui_question", 0.5))
    t = w(5, "confuso") - 0.05                                               # the nurse sees... nothing
    inbed(t, x=380, expr="worried", looky=-0.6, **POINT)
    put(mda, t, 820, G - 30, flip=-1, expr="neutral", lookx=-0.8)
    mda.at(t + 0.4, 0.2, expr="worried")
    f.effect(t + 0.4, "quest", B1[6] - t, x=820, y=G - 640, s=0.8)
    sh(t, w(6, "outra") - 0.05, "hospital", (600, G - 420, 0.9), (600, G - 420, 0.95), cast=["beto_paciente", "medica"],
       props=BED)
    ui(rule(t + 0.05, w(6, "outra") - 0.05, "SOMENTE BETO CONSEGUE ENXERGAR AS MENSAGENS DO SISTEMA"))
    sfx((t + 0.4, "ui_question", 0.4))
    t = w(6, "outra") - 0.05                                                 # DING: another one
    hide(mda, t=t)
    inbed(t, y=G + 300, expr="shock", looky=-0.6)
    bet.at(t + 0.1, 0.12, "out", jump=40)
    bet.at(t + 0.25, 0.12, jump=0)
    sh(t, B1[7], "hospital", LOW, push(LOW, 1.08), cast=["beto_paciente"], props=BED)
    ui(SA.janela(w(6, "apareceu") - 0.1, B1[7], "[ SISTEMA ]", [("NOVA MISSÃO", Y, 68, w(7) - 0.05),
                                                                ("DISPONÍVEL!", W, 60, w(7, "disponível") - 0.05)],
                 shake=True))
    sfx((w(6, "apareceu") - 0.1, "ui_pop", 0.7), (w(6, "apareceu"), "ding", 0.6), (w(7, "disponível"), "ui_confirm", 0.5))

    # ===================================================================== 4. the first mission (L8-L9)
    t = B0[8]                                                                # missions make you stronger
    inbed(t, y=G + 300, expr="shock", looky=-0.6, **POINT)
    bet.at(w(8, "sistema"), 0.3, expr="happy")
    sh(t, w(8, "ficar") - 0.05, "hospital", LOW, push(LOW, 1.05), cast=["beto_paciente"], props=BED)
    ui(SA.janela(t, w(8, "ficar") - 0.05, "SISTEMA DO JOGADOR", [("COMPLETE MISSÕES", W, 56, t + 0.3),
                                                                 ("GANHE RECOMPENSAS", Y, 56, t + 1.2),
                                                                 ("FIQUE MAIS FORTE", BLUE, 56, t + 2.1)]),
       rule(t + 0.05, w(8, "ficar") - 0.05, "O SISTEMA OFERECE MISSÕES QUE PERMITEM SEU CRESCIMENTO"))
    sfx((t + 0.3, "ui_toggle", 0.4), (t + 1.2, "coin", 0.5), (t + 2.1, "ui_toggle", 0.4))
    t = w(8, "ficar") - 0.05                                                 # 'stronger!' flexing, coins
    inbed(t, expr="proud", **FISTS)
    f.effect(t + 0.1, "aura", B1[8] - t, x=540, y=G - 420, s=1.0)
    f.effect(t + 0.5, "coins", B1[8] - t - 0.5, x=540, y=G - 800, s=1.0)
    sh(t, B1[8], "hospital", (540, G - 430, 1.15), (540, G - 430, 1.25), cast=["beto_paciente"], props=BED)
    ui(pow_(w(8, "forte") - 0.05, B1[8], "MAIS FORTE!"),
       rule(t + 0.05, B1[8], "COMPLETAR MISSÕES CONCEDE RECOMPENSAS"))
    sfx((t + 0.1, "rise", 0.6), (t + 0.5, "coin", 0.6), (t + 0.9, "coin", 0.5))
    t = B0[9]                                                                # ...but there's a problem
    inbed(t, expr="proud", **FISTS)
    bet.at(w(9, "problema") - 0.1, 0.2, **dict(REST, expr="worried"))
    sh(t, B1[9], "hospital", cl(540, z=2.2), push(cl(540, z=2.2), 1.1), cast=["beto_paciente"], props=BED)
    ui(tag(w(9, "problema") - 0.1, B1[9], "UM PROBLEMA..."))
    sfx((w(9, "problema"), "ui_error", 0.6))

    # ===================================================================== 5. the absurd mission (L10)
    items = [("100 FLEXÕES", W, 58, w(10, 7) - 0.05), ("100 ABDOMINAIS", W, 58, w(10, 9) - 0.05),
             ("100 AGACHAMENTOS", W, 58, w(10, 11) - 0.05), ("CORRIDA: 10 KM", R, 58, w(10, "dez") - 0.05)]
    t = B0[10]
    inbed(t, y=G + 300, expr="neutral", looky=-0.6)
    shots = [(t, w(10, 7) - 0.05, "neutral"), (w(10, 7) - 0.05, w(10, 9) - 0.05, "worried"),
             (w(10, 9) - 0.05, w(10, 11) - 0.05, "shock"), (w(10, 11) - 0.05, w(10, "dez") - 0.05, "shock"),
             (w(10, "dez") - 0.05, B1[10], "cry")]
    for k, (a, b, ex) in enumerate(shots):
        bet.at(a, 0.15, expr=ex)
        sh(a, b, "hospital", push(LOW, 1.0 + 0.05 * k), push(LOW, 1.04 + 0.05 * k), cast=["beto_paciente"], props=BED)
        if k:
            sfx((a + 0.05, "ui_pop", 0.6))
    bet.at(w(10, "dez") - 0.05, 0.15, **ARMS_UP)
    ui(SA.janela(t, B1[10], "MISSÃO DIÁRIA", items, y=690),
       tag(w(10, "quilômetros"), B1[10], "10 KM?!"))
    sfx((t, "ui_maximize", 0.5), (w(10, "quilômetros"), "boing", 0.6))

    # ===================================================================== 6. ignoring the system (L11-L13)
    t = B0[11]                                                               # it's a joke!
    inbed(t, expr="joy", lean=-6)
    k = 0
    while t + k * 0.25 < B1[11] - 0.1:
        bet.at(t + k * 0.25, 0.12, lean=(-10 if k % 2 == 0 else -2))
        k += 1
    sh(t, w(11, "era") - 0.05, "hospital", (540, G - 430, 1.1), (540, G - 430, 1.15), cast=["beto_paciente"],
       props=BED)
    sfx((t + 0.1, "laugh_crowd", 0.4))
    t = w(11, "era") - 0.05
    sh(t, B1[11], "hospital", cl(540, z=2.0), push(cl(540, z=2.0), 1.1), cast=["beto_paciente"], props=BED)
    ui(pow_(w(11, "brincadeira") - 0.1, B1[11], "BRINCADEIRA!"))
    t = B0[12]                                                               # the deadline warning
    inbed(t, y=G + 300, expr="smug", lean=0, looky=-0.6)
    bet.at(w(12, "punição") - 0.1, 0.2, expr="shock")
    sh(t, w(12, "dentro") - 0.05, "hospital", LOW, push(LOW, 1.05), cast=["beto_paciente"], props=BED)
    sh(w(12, "dentro") - 0.05, B1[12], "hospital", push(LOW, 1.1), push(LOW, 1.18), cast=["beto_paciente"],
       props=BED)
    ui(SA.janela(t, B1[12], "[ AVISO ]", [("COMPLETE A MISSÃO", W, 54, w(12, "completasse") - 0.05),
                                          ("PRAZO: 24 HORAS", W, 54, w(12, "prazo") - 0.05),
                                          ("FALHA = PUNIÇÃO!", R, 64, w(12, "punição") - 0.05)], color=Y),
       rule(t + 0.05, B1[12], "IGNORAR UMA MISSÃO PODE GERAR PUNIÇÕES"))
    sfx((t, "ui_pop", 0.6), (w(12, "punição"), "ui_error", 0.7))
    t = B0[13]                                                               # swipe it away
    inbed(t, expr="smug", looky=-0.4)
    bet.at(w(13, "beto"), 0.2, "out", armR=150, elbR=0)
    bet.at(w(13, "beto") + 0.25, 0.2, armR=20, elbR=-10)
    sh(t, w(13, "ignorar") - 0.05, "hospital", (540, G - 430, 1.1), (540, G - 430, 1.15), cast=["beto_paciente"],
       props=BED)
    ui(SA.janela(t, w(13, "beto") + 0.1, "[ AVISO ]", [("FALHA = PUNIÇÃO!", R, 64, t)], color=Y, typing=False))
    sfx((w(13, "beto") + 0.05, "whoosh", 0.6), (w(13, "beto") + 0.1, "ui_drop", 0.5))
    t = w(13, "ignorar") - 0.05                                              # back to sleep
    inbed(t, expr="smile", blink=1.0, lean=-8, armL=30, elbL=-60, armR=30, elbR=-60)
    sh(t, B1[13], "hospital", cl(540, z=1.9), push(cl(540, z=1.9), 1.08), cast=["beto_paciente"], props=BED)
    ui(SA.zzz(t + 0.2, B1[13]), pow_(w(13, "tudo") - 0.05, B1[13], "IGNORADO!"))

    # ===================================================================== 7. time's up (L14)
    t = B0[14]                                                               # the countdown hits zero
    inbed(t, y=G + 300, expr="smile", blink=1.0, lean=-8)
    bet.at(w(14, "acabou"), 0.12, blink=0.0, expr="shock", lean=0)
    sh(t, w(14, "acabou") - 0.05, "hospital", LOW, push(LOW, 1.06), cast=["beto_paciente"], props=BED)
    ui(SA.contagem(t, w(14, "acabou") - 0.05, 3, (w(14, "acabou") - 0.05 - t) / 3.01))
    for k in range(3):
        sfx((t + k * (w(14, "acabou") - t) / 3, "tick", 0.6))
    t = w(14, "acabou") - 0.05                                               # FAILED: punishment
    inbed(t, y=G + 300, expr="shock", **ARMS_UP)
    f.shake(t, 0.4, 20)
    sh(t, w(14, "transportado") - 0.05, "hospital", push(LOW, 1.06), push(LOW, 1.14), cast=["beto_paciente"],
       props=BED)
    ui(SA.alerta(t, w(14, "transportado") - 0.05, ["MISSÃO FALHOU!", "PUNIÇÃO ATIVADA"]))
    sfx((t, "ui_error", 0.8), (t + 0.2, "ui_glitch", 0.7))
    t = w(14, "transportado") - 0.05                                         # zapped away: an empty bed
    inbed(t, expr="shock", **ARMS_UP)
    f.effect(t + 0.1, "flash", 0.4, x=540, y=G - 400, s=2.0)
    f.effect(t + 0.15, "zap", 0.6, x=540, y=G - 400, s=1.5)
    hide(bet, t=t + 0.25)
    sh(t, w(14, "lugar") - 0.05, "hospital", (540, G - 420, 0.9), (540, G - 420, 0.95), cast=["beto_paciente"],
       props=BED)
    sfx((t + 0.1, "zap", 0.8), (t + 0.15, "ui_glitch", 0.6), (t + 0.2, "whoosh", 0.7))

    # ===================================================================== 8. the punishment desert (L14 end - L15)
    t = w(14, "lugar") - 0.05                                                # drops onto the sand
    put(bet, t, 540, G - 1400, expr="shock", **ARMS_UP)
    bet.at(t + 0.1, 0.5, "lin", y=G)
    bet.at(t + 0.65, 0.2, **dict(REST, expr="dizzy"))
    f.effect(t + 0.6, "dust", 0.8, x=540, y=G - 60, s=1.6)
    f.shake(t + 0.6, 0.3, 18)
    sh(t, B1[14], "deserto", (540, G - 460, 0.85), (540, G - 460, 0.9), cast=["beto_paciente"])
    ui(rule(w(14, "transportado"), B1[14], "A PUNIÇÃO PODE TRANSPORTAR BETO PARA UMA ÁREA EXTREMAMENTE PERIGOSA"))
    sfx((t + 0.1, "fall", 0.6), (t + 0.6, "thud", 0.8))
    t = B0[15]                                                               # a giant desert
    put(bet, t, 540, G + 60, expr="worried", lookx=-0.8, s=0.6)
    bet.at(t + 0.8, 0.3, lookx=0.8)
    sh(t, w(15, "cheio") - 0.05, "deserto", (540, 700, 0.5), (540, 700, 0.55), cast=["beto_paciente"], e="lin")
    ui(name(w(15, "deserto") - 0.1, w(15, "cheio") - 0.05, "ZONA DE PUNIÇÃO"))
    sfx((t, "whoosh", 0.3), (t + 0.5, "crickets", 0.3))

    # ===================================================================== 9. the hunters on the horizon (L15 end)
    t = w(15, "cheio") - 0.05
    for k, fp in enumerate(fer):
        fp.at(t, 0, x=760 + k * 260, y=G - 80 + k * 20, s=0.45, flip=-1, roar=0.0)
    roar(fer[1], t + 0.3, 0.6)
    roar(fer[0], t + 0.8, 0.5)
    put(bet, t, 160, G + 140, expr="shock", flip=1, lookx=0.8)
    tremble(bet, t + 0.4, B1[15] - 0.1)
    sh(t, B1[15], "deserto", (600, G - 360, 0.75), (620, G - 360, 0.8), cast=["beto_paciente"], props=FER)
    ui(pow_(w(15, "monstros") - 0.05, B1[15], "MONSTROS!"))

    # ===================================================================== 10. survive: find the exit (L16)
    t = B0[16]                                                               # terrified close-up
    put(bet, t, 540, G, expr="cry", lookx=0.6)
    f.effect(t + 0.2, "sweat", w(16, "até") - t, x=540, y=G - 520, s=0.8)
    tremble(bet, t + 0.2, w(16, "até") - 0.1)
    sh(t, w(16, "até") - 0.05, "deserto", cl(540, z=2.0), push(cl(540, z=2.0), 1.1), cast=["beto_paciente"])
    ui(rule(t + 0.05, w(16, "até") - 0.05, "BETO PRECISA SOBREVIVER ÀS PUNIÇÕES"))
    sfx((t + 0.3, "roar", 0.4))
    t = w(16, "até") - 0.05                                                  # they charge; where's the exit?
    for k, fp in enumerate(fer):
        fp.at(t, 0, x=1000 + k * 300, y=G - 40 + k * 30, s=0.6)
        fp.at(t, B1[16] - t, "lin", x=700 + k * 260, s=0.8)
    put(bet, t, 200, G + 140, expr="shock", flip=1, lookx=-0.8)
    bet.at(t + 0.5, 0.2, lookx=0.8)
    bet.at(t + 1.0, 0.2, lookx=-0.8)
    sh(t, B1[16], "deserto", (560, G - 380, 0.72), (560, G - 380, 0.78), cast=["beto_paciente"], props=FER)
    ui(tag(t + 0.05, B1[16], "ONDE É A SAÍDA?!"))
    steps(t, B1[16], 0.12, 0.3, "step_concrete")

    # ===================================================================== 11. run, Beto! (L17)
    t = B0[17]                                                               # wide chase across the dunes
    put(bet, t, 1100, G + 120, expr="cry", flip=-1, **ARMS_UP)
    bet.walk(t, w(17, "desesperadamente") + 0.6, -100, kind="run", y1=G + 120)
    for k, fp in enumerate(fer):
        fp.at(t, 0, x=1500 + k * 280, y=G + 40 + k * 30, s=0.75)
        fp.at(t, w(17, "desesperadamente") + 0.6 - t, "lin", x=300 + k * 280)
    f.effect(t, "speed", w(17, "desesperadamente") + 0.6 - t, x=540, y=G - 300, s=1.0)
    sh(t, w(17, "desesperadamente") + 0.6, "deserto", (700, G - 380, 0.6), (300, G - 380, 0.6), cast=["beto_paciente"],
       props=FER, e="lin")
    ui(pow_(w(17, "correr") - 0.05, w(17, "desesperadamente") + 0.6, "CORRE, BETO!"))
    roar(fer[0], t + 0.4)
    steps(t, w(17, "desesperadamente") + 0.6, 0.12, 0.4, "step_concrete")
    t = w(17, "desesperadamente") + 0.6                                      # huge creatures, right behind him
    put(bet, t, 300, G + 160, expr="cry", flip=-1, **ARMS_UP)
    bet.walk(t, B1[17], 100, kind="run", y1=G + 160)
    fer[0].at(t, 0, x=900, y=G + 40, s=1.5)
    fer[0].at(t, B1[17] - t, "lin", x=700)
    roar(fer[0], w(17, "enormes") - 0.1, 0.9)
    f.shake(w(17, "enormes"), 0.6, 18)
    sh(t, B1[17], "deserto", (540, G - 500, 0.62), (540, G - 500, 0.68), cast=["beto_paciente"], props=["fera0"])
    steps(t, B1[17], 0.12, 0.4, "step_concrete")

    # ===================================================================== 12. no way out... then the exit (L18)
    t = B0[18]                                                               # trips; the beast looms over him
    put(bet, t, 360, G + 160, expr="cry", flip=-1, **ARMS_UP)
    bet.at(t + 0.1, 0.2, "out", lean=-80, jump=30, expr="dizzy")
    bet.at(t + 0.3, 0.2, jump=0, y=G + 200)
    bet.at(t + 0.8, 0.2, expr="cry")
    fer[0].at(t, 0, x=1000, y=G + 60, s=1.6, roar=0.0)
    fer[0].at(t + 0.3, 0.8, "out", x=820)
    roar(fer[0], t + 0.9, 0.9)
    f.effect(t + 0.3, "dust", 0.7, x=360, y=G + 100, s=1.2)
    sh(t, w(18, "conseguiu") - 0.05, "deserto", (560, G - 480, 0.62), (560, G - 480, 0.68), cast=["beto_paciente"],
       props=["fera0"])
    ui(tag(t + 0.05, w(18, "conseguiu") - 0.05, "SEM SAÍDA!"))
    sfx((t + 0.3, "bodyfall", 0.7))
    t = w(18, "conseguiu") - 0.05                                            # rolls away, dives into the blue exit
    door.at(t, 0, x=180, y=G - 40, s=0.9, a=1.0)
    put(bet, t, 620, G + 140, expr="cry", flip=-1, **ARMS_UP)
    bet.walk(t + 0.1, t + 0.9, 260, kind="run", y1=G + 60)
    bet.at(t + 0.9, 0.25, s=0.3)
    hide(bet, t=t + 1.15)
    fer[0].at(t, 0, x=1100, y=G + 60, s=1.3, roar=1.0)
    fer[0].at(t + 0.2, 0.15, x=900)
    f.effect(t + 0.35, "dust", 0.8, x=760, y=G, s=1.6)
    f.effect(t + 1.0, "flash", 0.4, x=180, y=G - 400, s=1.5)
    sh(t, w(18, "à") - 0.05, "deserto", (560, G - 420, 0.65), (520, G - 420, 0.7), cast=["beto_paciente"],
       props=["fera0", "saida"])
    ui(pow_(t + 0.1, w(18, "à") - 0.05, "SAÍDA!"))
    sfx((t + 0.35, "boom", 0.7), (t + 0.4, "thud", 0.6), (t + 1.0, "zap", 0.6), (t + 1.05, "whoosh", 0.6))
    t = w(18, "à") - 0.05                                                    # made it: exhausted
    put(bet, t, 540, G + 60, expr="dizzy", lean=20, armL=60, elbL=-20, armR=60, elbR=-20)
    f.effect(t, "sweat", B1[18] - t, x=540, y=G - 520, s=0.9)
    sh(t, B1[18], "deserto", cl(540, z=1.8), push(cl(540, z=1.8), 1.05), cast=["beto_paciente"])
    ui(tag(t + 0.05, B1[18], "SOBREVIVEU!"))
    sfx((t, "ui_confirm", 0.5))

    # ===================================================================== 13. back in the hospital (L19)
    t = B0[19]                                                               # back in bed; nobody noticed
    inbed(t, x=420, expr="dizzy", lean=-6)
    f.effect(t, "flash", 0.4, x=420, y=G - 400, s=1.6)
    put(med, t, 840, G - 30, flip=-1, expr="smile", hold=SA.prancheta, lookx=-0.6, armR=40, elbR=-100)
    med.talk(t + 0.3, w(19, "percebeu") - 0.2)
    sh(t, w(19, "percebeu") - 0.05, "hospital", (620, G - 420, 0.9), (620, G - 420, 0.95),
       cast=["beto_paciente", "medico"], props=BED)
    ui(rule(t + 0.05, w(19, "percebeu") - 0.05, "NINGUÉM SABE QUE BETO RECEBEU ESSE SISTEMA"))
    sfx((t, "zap", 0.6), (t + 0.3, "beep", 0.4))
    t = w(19, "percebeu") - 0.05                                             # it was real: he takes it seriously

    # ===================================================================== 14. the rewards: stats go up (L19 end - L20)
    hide(med, t=t)
    inbed(t, y=G + 300, expr="shock", lean=0, looky=-0.6)
    bet.at(w(19, "sério"), 0.3, expr="proud", **FISTS)
    sh(t, B1[19], "hospital", LOW, push(LOW, 1.05), cast=["beto_paciente"], props=BED)
    sh(B0[20], w(20, "nova") - 0.05, "hospital", push(LOW, 1.06), push(LOW, 1.1), cast=["beto_paciente"], props=BED)
    f.effect(w(19, "sério"), "aura", w(20, "nova") - w(19, "sério"), x=540, y=G + 100, s=1.0)
    ui(SA.atributos(t, w(20, "nova") - 0.05, w(19, "sério") - 0.1),
       rule(t + 0.05, w(20, "nova") - 0.05, "O SISTEMA PODE AUMENTAR OS ATRIBUTOS E AS CAPACIDADES FÍSICAS DE BETO"))
    for k in range(4):
        sfx((w(19, "sério") - 0.1 + k * 0.25, "ui_confirm", 0.5))

    # ===================================================================== 15. the next daily mission (L20-L22)
    t = w(20, "nova") - 0.05                                                 # DING
    inbed(t, y=G + 300, expr="shock", looky=-0.6)
    bet.at(t + 0.1, 0.12, "out", jump=40)
    bet.at(t + 0.25, 0.12, jump=0)
    sh(t, B1[20], "hospital", LOW, push(LOW, 1.06), cast=["beto_paciente"], props=BED)
    ui(SA.janela(w(20, "apareceu") - 0.1, B1[21], "[ SISTEMA ]", [("MISSÃO DIÁRIA", Y, 68, w(21) - 0.05),
                                                                  ("ATUALIZADA!", W, 60, w(21, "atualizada") - 0.05)],
                 shake=True))
    sfx((w(20, "apareceu") - 0.1, "ui_pop", 0.7), (w(20, "apareceu"), "ding", 0.6))
    t = B0[21]
    inbed(t, y=G + 300, expr="worried", looky=-0.6)
    sh(t, B1[21], "hospital", push(LOW, 1.04), push(LOW, 1.1), cast=["beto_paciente"], props=BED)
    t = B0[22]                                                               # the list again... his life is over
    inbed(t, y=G + 300, expr="worried", looky=-0.6)
    bet.at(w(22, "percebeu"), 0.2, expr="shock")
    sh(t, w(22, "percebeu") - 0.05, "hospital", LOW, push(LOW, 1.05), cast=["beto_paciente"], props=BED)
    ui(SA.janela(t, BLACK, "MISSÃO DIÁRIA", [(s_, c_, z_, t + 0.2 + k * 0.35) for k, (s_, c_, z_, _) in
                                             enumerate(items)], y=690))
    sfx((t, "ui_maximize", 0.5))
    for k in range(4):
        sfx((t + 0.2 + k * 0.35, "ui_pop", 0.5))
    t = w(22, "percebeu") - 0.05                                             # AAAAH!
    bet.at(w(22, "nunca") - 0.1, 0.15, "out", expr="cry", **ARMS_UP)
    tremble(bet, w(22, "nunca"), BLACK - 0.1, 0.1)
    f.shake(w(22, "nunca"), BLACK - w(22, "nunca"), 14)
    sh(t, BLACK, "hospital", push(LOW, 1.0), push(LOW, 1.08), cast=["beto_paciente"], props=BED, e="lin")
    ui(tag(w(22, "nunca") - 0.05, BLACK, "NÃÃÃO!!!"))
    sfx((w(22, "nunca"), "boing", 0.5), (w(22, "nunca") + 0.1, "fall", 0.5))

    # ===================================================================== teaser: part 3
    t = BLACK                                                                # a special dungeon gate glows
    gate.at(t, 0, x=540, y=G - 60, s=0.3)
    gate.at(t, 0.6, "back", s=1.2)
    sh(t, END, "masmorra", (540, G - 460, 0.8), (540, G - 480, 0.95), props=["portal"], e="lin")
    ui(CA.escuro(t, t + 0.4, 255, 90), (t + 0.4, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920),
                                                                                    fill(0x000000, 90))),
       rule(t + 0.3, END + 1, "UMA MASMORRA ESPECIAL PODE MUDAR A VIDA DE BETO..."),
       (t + 0.8, END + 1, lambda c, tt: text(c, "CONTINUA NA PARTE 3...", 540, 1560, 78, 0xF2C230, name=CA.FONT,
                                             outline=12)))
    sfx((t + 0.1, "rise", 0.6), (t + 0.6, "boom", 0.5))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "dark"), (B0[9], "light"), (B0[14], "dark"), (B0[17], "epic"), (B0[21], "light"), (BLACK, "dark")]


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
