"""'Beto tinha um pedido para você... ❤️': a thank-you / follow video. Beto looks at the camera, quick memories of
his old adventures (shame, chases, Alfredo, the girl lifting the supermarket), a glimpse of future worlds (pirate sea,
dungeon, desert, space), then the invitation to follow. Reuses sets, looks and props from earlier stories.
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice pedido && python -m toon2d.beto_voice pedido      word timings
python -m toon2d.pedido --check                                             check_*.jpg
python -m toon2d.pedido                                                     out.mp4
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
from . import monstro as MO
from . import heroes  # noqa: F401
from . import library  # noqa: F401
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401
from . import amor_art as AA
from . import nome_art as NA
from . import alfredo_art as AL
from . import tesouro_art as TS
from . import cacador_art as CA
from . import sistema_art as SA
from . import incursao_art as IA
from . import padrinhos_art as PD
from . import sonho_art as SN
from .engine import Film, render
from .gfx import INK, fill, text
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, FLEX, PLEAD, FLY, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "pedido")
G = S.FLOOR
FONT = "Montserrat-900.ttf"

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 3.0                                            # the final call to follow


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
LOOKS = dict(ES.LOOKS)
for _m in (TS, IA, SN):
    LOOKS = _m.looks(LOOKS)
LOOKS = AL.looks(LOOKS)
HOLD = dict(armR=40, elbR=95)
LIFT = dict(armL=165, elbL=10, armR=165, elbR=10)
WAVE = dict(armR=150, elbR=30)


def _pop(t, t0, d=0.3):
    return V._pop(t, t0, d)


def seguir(t0, t1, tap=None, y=1500):
    """A big red FOLLOW button; at `tap` a finger presses it and it turns into SEGUINDO ✓."""
    def fn(c, t):
        k = _pop(t, t0, 0.3)
        on = tap is not None and t >= tap + 0.15
        press = 1.0 - 0.12 * max(0.0, 1 - abs(t - (tap or -9) - 0.1) / 0.15) if tap else 1.0
        c.save()
        c.translate(540, y)
        c.scale(k * press, k * press)
        col = 0x2B8A3E if on else 0xE03131
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-300, -85, 300, 85), 85, 85), fill(col))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-300, -85, 300, 85), 85, 85),
                    skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255), Style=skia.Paint.kStroke_Style,
                               StrokeWidth=10))
        text(c, "SEGUINDO!" if on else "+ SEGUIR", 0, 30, 78, 0xFFFFFF, name=FONT)
        if tap is not None and tap - 0.5 <= t:                            # the finger comes in and taps
            u = min(1.0, (t - tap + 0.5) / 0.5)
            fx, fy = 200 + 300 * (1 - u), 60 + 300 * (1 - u)
            c.drawCircle(fx, fy, 46, fill(0xF6C9A4))
            c.drawCircle(fx, fy, 46, skia.Paint(AntiAlias=True, Color=skia.Color(26, 26, 26),
                                                Style=skia.Paint.kStroke_Style, StrokeWidth=7))
            c.drawRect(skia.Rect.MakeLTRB(fx - 34, fy + 20, fx + 34, fy + 200), fill(0xF6C9A4))
        c.restore()
    return (t0, t1, fn)


def convite(t0, t1):
    """End card: SIGA E VENHA FAZER PARTE DESSA AVENTURA!"""
    def fn(c, t):
        k = _pop(t, t0, 0.35)
        c.save()
        c.translate(540, 330)
        c.scale(k, k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-480, -170, 480, 170), 40, 40), fill(0x1A1A2E, 225))
        text(c, "SIGA E VENHA FAZER", 0, -60, 68, 0xFFD43B, name=FONT, outline=8)
        text(c, "PARTE DESSA", 0, 20, 68, 0xFFFFFF, name=FONT, outline=8)
        text(c, "AVENTURA!", 0, 100, 68, 0xFF6B9A, name=FONT, outline=8)
        c.restore()
    return (t0, t1, fn)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "pirata", "beto_cacador", "astro", "alfredo", "garota", "mae_beto", "e5", "e1", "e3", "e7",
              "homem", "professora", "senhora", "lider"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}
    bet = A["beto"]

    def put(n, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        A[n].at(t, 0, **dict(REST, x=x, y=y, **kw))

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease"):
        if t1 - t0 > 3.0:
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e)
            c2 = push(c1 or c0, 1.2)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props) + list(BAL), e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto", z=2.3, y=G):
        return x, y - 410 * H[n] + 10, z

    def two(x, y=G, z=1.15):
        return x, y - 360, z

    def steps(t0, t1, gap=0.12, g=0.4, kind="step_concrete"):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def gone(p, t):
        p.at(t, 0, x=-3000)

    def flash(t):
        f.effect(t, "burst", 0.4, x=540, y=G - 500, s=1.3)
        sfx((t, "whoosh", 0.4))

    def memo(t0, t1):                                                   # warm sepia frame = a memory
        ui(AA.memoria(t0, t1, 60))

    # ------------------------------------------------------------------ props from older stories
    mon = f.prop("mon", MO.monstro, x=-3000, y=G, s=0.55, eyes=1.0, mouth=0.6, arm=0.4, sil=0.0, breathe=0.0, z=-50)
    merc = f.prop("merc", AL.mercado, x=-3000, y=G, s=0.6, tilt=-4, z=-90)
    limo = f.prop("limo", AL.limusine, x=-3000, y=G, s=0.75, door=0.0, flip=1, z=-200)
    navio = f.prop("navio", TS.navio, x=-3000, y=G, s=0.9, ph=0.0, z=-300)
    navio.at(0, END, "lin", ph=END)
    est = f.prop("est", CA.estatua, x=-3000, y=G, s=0.7, eye=1.0, arm=0.0, step=0.0, dark=0.0, ph=0.0, z=-100)
    est.at(0, END, "lin", ph=END)
    fera = f.prop("fera", SA.fera, x=-3000, y=G, s=0.8, ph=0.0, flip=-1, roar=0.0, z=-100)
    fera.at(0, END, "lin", ph=END)
    gob = f.prop("gob", IA.goblin, x=-3000, y=G, s=0.9, ph=0.0, hit=0.0, flip=-1, jump=0.0, z=-60)
    gob.at(0, END, "lin", ph=END)
    pad1 = f.prop("pad1", PD.padrinho, x=-3000, y=G - 700, s=0.8, ph=0.0, kind=0, mood=0, zap=0.0, a=1.0, flip=1.0,
                  z=900)
    pad2 = f.prop("pad2", PD.padrinho, x=-3000, y=G - 700, s=0.8, ph=0.0, kind=1, mood=3, zap=0.0, a=1.0, flip=-1.0,
                  z=900)
    for p in (pad1, pad2):
        p.at(0, END, "lin", ph=END)
    port = f.prop("port", CA.portal, x=-3000, y=G - 500, s=0.9, ph=0.0, z=-400)
    port.at(0, END, "lin", ph=END)
    port2 = f.prop("port2", CA.portal, x=-3000, y=G - 500, s=0.9, ph=0.0, color=0xE64980, z=-400)
    port2.at(0, END, "lin", ph=END)
    port3 = f.prop("port3", CA.portal, x=-3000, y=G - 500, s=0.9, ph=0.0, color=0x40C057, z=-400)
    port3.at(0, END, "lin", ph=END)
    BAL = {k_: f.prop(k_, AA.balao(t_), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
           for k_, t_ in [("boi", "OI, VOCÊ!"), ("bcoit", "COITADO!"), ("bvem", "VEM COMIGO?"),
                          ("beu1", "EU ACOMPANHAVA O BETO"), ("beu2", "DESDE O COMEÇO!"), ("bobg", "OBRIGADO!"),
                          ("bhaha", "HAHAHA!")]}

    def bub(key, t0, t1, x, y, side=1, s=0.9):
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    RULES = []

    # ===================================================================== 1. Beto appears, looks at us (L0)
    t = 0.0                                                                  # hook: he pops in and waves
    m = w(0, "alguma") - 0.05
    put("beto", t, 540, y=G, expr="joy", **WAVE)
    bet.at(0.0, 0.0, jump=260, squash=0.7)
    bet.at(0.05, 0.35, "back", jump=0, squash=1.0)
    for k in range(4):
        bet.at(0.5 + k * 0.3, 0.15, armR=170 if k % 2 == 0 else 130)
    f.effect(0.05, "burst", 0.5, x=540, y=G - 480, s=1.4)
    f.effect(0.1, "sparkle", 1.2, x=540, y=G - 560, s=1.3)
    f.effect(0.0, "rays", m, x=540, y=G - 400, s=1.3)
    sh(t, m, "sala_casa", cl(540, "beto", 1.7), cl(540, "beto", 2.0), cast=["beto"], e="out")
    bub("boi", 0.4, m, 540, G - 650, side=1, s=0.6)
    sfx((0.0, "whoosh", 0.6), (0.08, "ui_pop", 0.7), (0.5, "ui_confirm", 0.4))
    put("beto", m, 540, expr="happy", lookx=0, **FISTS)
    sh(m, B1[0], "sala_casa", cl(540, "beto", 2.4), cl(540, "beto", 2.6), cast=["beto"])
    ui(tag(m + 0.05, B1[0], "BETO"))
    RULES.append(rule(0.05, B1[0], "BETO: O PROTAGONISTA DE HISTÓRIAS MALUCAS"))

    # ===================================================================== 2-5. the adventures so far (L1)
    t = B0[1]                                                                # 3. shame: a crowd laughing at him
    m1 = w(1, "foi") - 0.05
    put("beto", t, 540, expr="teary", squash=0.95)
    for k, n in enumerate(("e1", "e3", "e7", "senhora")):
        x = (130, 300, 790, 960)[k]
        put(n, t, x, y=G + 60, expr="joy", flip=1 if x < 540 else -1, **POINT)
    sh(t, m1, "stage", (540, G - 430, 1.0), (540, G - 430, 1.06), cast=["beto", "e1", "e3", "e7", "senhora"])
    sfx((t + 0.1, "laugh_crowd", 0.5))
    ui(tag(t + 0.1, m1, "VERGONHA"))
    flash(m1)
    t = m1                                                                   # 4. chased by the monster
    m2 = w(1, "enganado") - 0.05
    put("beto", t, 300, expr="cry", flip=1)
    bet.walk(t, m2, 900, kind="run")
    mon.at(t, 0, x=-250)
    mon.at(t, m2 - t, "lin", x=350)
    f.effect(t, "speed", m2 - t)
    sh(t, m2, "bairro_noite", (520, G - 470, 0.95), (640, G - 470, 0.95), cast=["beto"], props=["mon"])
    steps(t, m2, 0.1, 0.4)
    ui(tag(t + 0.05, m2, "PERSEGUIDO"))
    gone(mon, m2)
    flash(m2)
    t = m2                                                                   # enganado: Alfredo laughs at him
    m3 = w(1, "causou") - 0.05
    put("beto", t, 300, expr="sad", lookx=0.6)
    put("alfredo", t, 760, expr="joy", buff=1.2, flip=-1, **POINT)
    A["alfredo"].at(t + 0.2, 0.15, tilt=-8)
    A["alfredo"].at(t + 0.4, 0.15, tilt=6)
    sh(t, m3, "supermercado", two(540), push(two(540), 1.06), cast=["beto", "alfredo"])
    bub("bcoit", t + 0.05, m3, 640, G - 820, side=1, s=0.8)
    ui(tag(t + 0.05, m3, "ENGANADO"))
    sfx((t + 0.1, "laugh_crowd", 0.3))
    flash(m3)
    t = m3                                                                   # 5. absurd destruction
    put("garota", t, 640, expr="smug", buff=2.2, flip=-1, s=1.1, **LIFT)
    put("beto", t, 250, y=G + 100, expr="shock", lookx=0.6)
    merc.at(t, 0, x=640, y=G - 600, s=0.7, tilt=-4)
    f.effect(t + 0.1, "smoke", 1.5, x=300, y=G - 700, s=1.0)
    f.effect(t + 0.3, "fire", 1.4, x=950, y=G - 100, s=0.8)
    f.shake(t + 0.1, 0.4, 18)
    sh(t, B1[1], "avenida", (540, G - 650, 0.8), (540, G - 650, 0.86), cast=["garota", "beto"], props=["merc"])
    sfx((t + 0.1, "metal_heavy", 0.6))
    ui(pow_(t + 0.3, B1[1], "DESTRUIÇÃO!"))
    gone(merc, B1[1])
    for t0_, t1_ in ((B0[1], B1[1]),):
        memo(t0_, t1_)

    # ===================================================================== a secret (L2)
    t = B0[2]
    m = w(2, "talvez") - 0.05
    put("beto", t, 540, expr="smile", lookx=0.0, **dict(armR=30, elbR=140))
    sh(t, m, "sala_casa", cl(540, "beto", 1.8), cl(540, "beto", 2.2), cast=["beto"])
    put("beto", m, 540, expr="smug", lookx=0.0, armR=95, elbR=150)
    sh(m, B1[2], "sala_casa", cl(540, "beto", 2.5), cl(540, "beto", 2.8), cast=["beto"])
    ui(NA.suspense(t, B1[2], 140))
    sfx((m + 0.1, "ui_question", 0.4))
    f.effect(m + 0.1, "quest", 1.4, x=540, y=G - 560, s=0.9)

    # ===================================================================== 6. the future: worlds on the horizon (L3)
    t = B0[3]
    m = w(3, "histórias") - 0.05
    for p, x, y in ((port, 140, G - 760), (port2, 540, G - 900), (port3, 940, G - 760)):
        p.at(t, 0, x=x, y=y, s=0.75)
    put("beto", t, 540, y=G + 80, expr="joy", lookx=0.0, **ARMS_UP)
    f.effect(t + 0.1, "sparkle", 1.4, x=540, y=G - 800, s=1.4)
    sh(t, m, "sky", (540, G - 560, 0.85), (540, G - 560, 0.92), cast=["beto"], props=["port", "port2", "port3"])
    sfx((t + 0.1, "ui_maximize", 0.5), (t + 0.4, "grow", 0.3))
    put("beto", m, 540, expr="joy", **FISTS)
    sh(m, B1[3], "sky", cl(540, "beto", 2.0), cl(540, "beto", 2.2), cast=["beto"])
    ui(pow_(m + 0.1, B1[3], "MILHARES DE HISTÓRIAS!"))
    RULES.append(rule(B0[3], B1[3], "CADA VÍDEO, UMA AVENTURA DIFERENTE"))

    # ===================================================================== 7-8. new adventures, new characters (L4)
    t = B0[4]                                                                # pirate Beto on a ship
    m1 = w(4, "novos") - 0.05
    navio.at(t, 0, x=540, y=G - 40, s=0.9)
    put("pirata", t, 560, y=G - 40, expr="joy", **POINT)
    sh(t, m1, "mar", (540, G - 520, 0.9), (540, G - 520, 0.96), cast=["pirata"], props=["navio"])
    sfx((t + 0.1, "whoosh", 0.4))
    gone(navio, m1)
    t = m1                                                                   # new characters pop up around him
    m2 = w(4, "situações") - 0.05
    put("beto", t, 540, expr="shock")
    pad1.at(t, 0, x=230, y=G - 760)
    pad2.at(t, 0, x=850, y=G - 760)
    gob.at(t, 0, x=880, y=G + 60)
    sh(t, m2, "praca", two(540, z=1.0), push(two(540, z=1.0), 1.06), cast=["beto"], props=["pad1", "pad2", "gob"])
    f.effect(t + 0.05, "puf", 0.6, x=230, y=G - 760, s=0.9)
    f.effect(t + 0.25, "puf", 0.6, x=850, y=G - 760, s=0.9)
    sfx((t + 0.05, "puf", 0.5), (t + 0.25, "puf", 0.5))
    ui(tag(t + 0.05, m2, "NOVOS PERSONAGENS"))
    gone(pad1, m2)
    gone(pad2, m2)
    gone(gob, m2)
    t = m2                                                                   # impossible: a stone giant
    m3 = w(4, "estão") - 0.05
    est.at(t, 0, x=760, y=G, s=0.75, arm=0.0)
    est.at(t + 0.3, 0.5, arm=1.0)
    put("beto_cacador", t, 300, expr="effort", flip=1, **FISTS)
    sh(t, m3, "masmorra", (540, G - 600, 0.85), (540, G - 600, 0.9), cast=["beto_cacador"], props=["est"])
    sfx((t + 0.3, "grow", 0.4))
    gone(est, m3)
    t = m3                                                                   # a sand beast waiting for him
    fera.at(t, 0, x=820, y=G, s=0.8)
    fera.at(t + 0.4, 0.3, roar=1.0)
    put("beto", t, 280, expr="shock", lookx=0.6)
    sh(t, B1[4], "deserto", (540, G - 480, 0.95), (540, G - 480, 1.02), cast=["beto"], props=["fera"])
    sfx((t + 0.4, "grow", 0.5))
    ui(pow_(t + 0.3, B1[4], "IMPOSSÍVEL!"))
    gone(fera, B1[4])

    # ===================================================================== 10. the pause: looking at you (L5)
    t = B0[5]
    put("beto", t, 540, expr="smile", lookx=0.0)
    m = (t + B1[5]) / 2
    sh(t, B1[5], "quarto_noite", cl(540, "beto", 1.9), cl(540, "beto", 2.4), cast=["beto"])
    ui(NA.suspense(t, B1[5], 120))
    A["beto"].at(t + 1.2, 0.4, expr="moved", tilt=-6)

    # ===================================================================== 12. having YOU along (L6)
    t = B0[6]
    put("beto", t, 540, expr="joy", lookx=0.0, armR=95, elbR=0)
    f.effect(t + 0.3, "hearts", 1.4, x=540, y=G - 620, s=1.1)
    sh(t, B1[6], "quarto_noite", cl(540, "beto", 1.8), cl(540, "beto", 2.0), cast=["beto"])
    ui(tag(t + 0.1, B1[6], "VOCÊ!"))
    sfx((t + 0.3, "ui_pop", 0.4))

    # ===================================================================== by chance: watched, laughed, left (L7)
    t = B0[7]
    m1, m2 = w(7, "assistido") - 0.05, w(7, "e", ) - 0.05
    m2 = w(7, "ido") - 0.25
    put("e5", t, 540, expr="smile", hold=SN.celular, **HOLD)
    sh(t, m1, "praca", cl(540, "e5", 1.9), cl(540, "e5", 2.1), cast=["e5"])
    ui(tag(t + 0.1, m1, "POR ACASO..."))
    put("e5", m1, 540, expr="joy", hold=SN.celular, **HOLD)
    A["e5"].at(m1 + 0.6, 0.15, tilt=-8)
    A["e5"].at(m1 + 0.8, 0.15, tilt=6)
    sh(m1, m2, "praca", two(540, z=1.25), push(two(540, z=1.25), 1.06), cast=["e5"])
    bub("bhaha", m1 + 0.5, m2, 760, G - 720, side=1, s=0.8)
    sfx((m1 + 0.5, "laugh_crowd", 0.3))
    put("e5", m2, 560, expr="smile", flip=1)
    A["e5"].walk(m2 + 0.05, B1[7], 1200)
    put("beto", m2, 200, expr="sad", lookx=0.6)
    sh(m2, B1[7], "praca", (540, G - 450, 1.0), (580, G - 450, 1.04), cast=["e5", "beto"])
    steps(m2 + 0.05, B1[7], 0.22, 0.3)

    # ===================================================================== 11-12. thanks + the invitation (L8)
    t = B0[8]
    m = w(8, "fizesse") - 0.05
    put("beto", t, 540, expr="moved", lookx=0.0, **PLEAD)
    A["beto"].at(t + 0.3, 0.4, nod=14, lean=8)
    A["beto"].at(t + 0.8, 0.4, nod=0, lean=0)
    sh(t, m, "sala_casa", cl(540, "beto", 1.8), cl(540, "beto", 2.0), cast=["beto"])
    bub("bobg", t + 0.1, m, 540, G - 690, side=1, s=0.6)
    f.effect(t + 0.2, "hearts", 1.4, x=540, y=G - 620, s=1.0)
    put("beto", m, 540, expr="happy", lookx=0.0, armR=60, elbR=20)
    sh(m, B1[8], "sala_casa", cl(540, "beto", 2.2), cl(540, "beto", 2.4), cast=["beto"])
    bub("bvem", m + 0.05, B1[8], 540, G - 625, side=1, s=0.55)
    RULES.append(rule(B0[8], B1[8], "ACOMPANHE O CRESCIMENTO DO BETO"))

    # ===================================================================== 14. worlds, challenges, shames to come (L9)
    t = B0[9]                                                                # incredible worlds: space
    m1 = w(9, "enfrentar") - 0.05
    put("astro", t, 540, y=G - 300, expr="joy", **FLY)
    A["astro"].at(t, m1 - t, "lin", y=G - 420, x=600)
    sh(t, m1, "space", (540, G - 560, 1.0), (560, G - 600, 1.06), cast=["astro"])
    ui(tag(t + 0.05, m1, "MUNDOS INCRÍVEIS"))
    sfx((t + 0.1, "whoosh", 0.4))
    t = m1                                                                   # absurd challenges: the monster
    m2 = w(9, "passar") - 0.05
    mon.at(t, 0, x=800, y=G, s=0.6)
    mon.at(t + 0.3, 0.3, arm=1.0, mouth=1.0)
    put("beto", t, 280, expr="effort", **FISTS)
    sh(t, m2, "cidade_noite", (540, G - 540, 0.9), (540, G - 540, 0.96), cast=["beto"], props=["mon"])
    ui(tag(t + 0.05, m2, "DESAFIOS ABSURDOS"))
    sfx((t + 0.3, "grow", 0.4))
    gone(mon, m2)
    t = m2                                                                   # the biggest shames of his life
    put("beto", t, 540, expr="teary", squash=0.92)
    for k, n in enumerate(("homem", "professora", "e1", "e7")):
        x = (120, 300, 790, 960)[k]
        put(n, t, x, y=G + 60, expr="joy", flip=1 if x < 540 else -1, **POINT)
    sh(t, B1[9], "classroom", (540, G - 430, 1.0), (540, G - 430, 1.06), cast=["beto", "homem", "professora", "e1", "e7"])
    sfx((t + 0.1, "laugh_crowd", 0.5))
    ui(tag(t + 0.05, B1[9], "MAIORES VERGONHAS"))

    # ===================================================================== 13. getting ready (L10)
    t = B0[10]
    put("beto", t, 540, expr="happy", **FLEX)
    for k in range(3):
        bet.at(t + 0.3 + k * 0.5, 0.2, "back", jump=40)
        bet.at(t + 0.5 + k * 0.5, 0.2, jump=0)
    sh(t, B1[10], "quarto", two(540, z=1.2), push(two(540, z=1.2), 1.08), cast=["beto"])
    ui(tag(t + 0.1, B1[10], "DAQUI A ALGUM TEMPO..."))
    sfx((t + 0.3, "ui_pop", 0.3), (t + 0.8, "ui_pop", 0.3), (t + 1.3, "ui_pop", 0.3))

    # ===================================================================== a fan says it proudly (L11)
    t = B0[11]
    put("e3", t, 300, expr="proud", **FISTS)
    put("e1", t, 760, expr="shock", flip=-1, lookx=-0.6)
    put("senhora", t, 960, expr="happy", flip=-1, lookx=-0.6)
    A["e3"].talk(w(11), w(11, -1) + 0.4)
    sh(t, B1[11], "praca", two(560, z=1.05), push(two(560, z=1.05), 1.06), cast=["e3", "e1", "senhora"])
    bub("beu1", t + 0.05, B1[11], 480, G - 900, side=1, s=0.85)
    bub("beu2", t + 0.5, B1[11], 480, G - 760, side=1, s=0.85)

    # ===================================================================== follow the page (L12)
    t = B0[12]
    m = w(12, "siga") - 0.05
    put("beto", t, 540, expr="happy", lookx=0.0, **PLEAD)
    sh(t, m, "sala_casa", cl(540, "beto", 1.8), cl(540, "beto", 2.0), cast=["beto"])
    put("beto", m, 540, expr="joy", lookx=0.0, armR=95, elbR=0)
    sh(m, B1[12], "sala_casa", (540, G - 560, 1.25), (540, G - 560, 1.35), cast=["beto"])
    tap = w(12, "página") + 0.2
    RULES.append(rule(B0[12], B1[12], "VENHA FAZER PARTE DESSA COMUNIDADE"))
    ui(seguir(m + 0.05, B1[12], tap=tap, y=1760))
    sfx((m + 0.05, "ui_pop", 0.6), (tap + 0.1, "ui_confirm", 0.7))
    f.effect(tap + 0.15, "sparkle", 1.0, x=540, y=G - 300, s=1.2)

    # ===================================================================== 14. just the beginning (L13)
    t = B0[13]                                                               # quick promise montage
    m1, m2 = w(13, "aqui") - 0.05, w(13, "só") - 0.05
    put("beto_cacador", t, 540, expr="joy", **ARMS_UP)
    f.effect(t, "rays", m1 - t, x=540, y=G - 400, s=1.2)
    sh(t, m1, "masmorra", cl(540, "beto_cacador", 1.5), cl(540, "beto_cacador", 1.7), cast=["beto_cacador"])
    flash(m1)
    put("pirata", m1, 540, expr="joy", **POINT)
    sh(m1, m2, "mar", cl(540, "pirata", 1.5), cl(540, "pirata", 1.7), cast=["pirata"])
    flash(m2)
    put("astro", m2, 540, y=G - 300, expr="joy", **FLY)
    sh(m2, B1[13], "space", (540, G - 620, 1.3), (540, G - 620, 1.4), cast=["astro"])
    ui(pow_(w(13, "começo"), B1[13], "SÓ O COMEÇO!"))

    # ===================================================================== 15. lots more mischief + point at you
    t = B0[14]
    put("beto", t, 540, expr="smug", lookx=0.0, **FISTS)
    A["beto"].at(t + 0.6, 0.3, "back", jump=50)
    A["beto"].at(t + 0.9, 0.3, jump=0)
    sh(t, B1[14], "street", cl(540, "beto", 1.9), cl(540, "beto", 2.1), cast=["beto"])
    sfx((t + 0.6, "boing", 0.6))
    ui(tag(t + 0.1, B1[14], "APRONTAR!"))
    t = B1[14]
    m = (t + END) / 2
    put("beto", t, 540, expr="joy", lookx=0.0, armR=95, elbR=0)
    A["beto"].at(t + 0.1, 0.25, "back", jump=50)
    A["beto"].at(t + 0.35, 0.25, jump=0)
    f.effect(t, "rays", END - t, x=540, y=G - 400, s=1.3)
    f.effect(t + 0.1, "sparkle", 1.4, x=540, y=G - 560, s=1.3)
    sh(t, m, "street", (540, G - 470, 1.3), (540, G - 470, 1.35), cast=["beto"])
    sh(m, END, "street", (540, G - 470, 1.38), (540, G - 470, 1.42), cast=["beto"])
    ui(convite(t + 0.1, END + 1))
    ui(seguir(t + 0.5, END + 1, tap=t + 1.6, y=1600))
    sfx((t + 0.1, "ui_maximize", 0.7), (t + 1.7, "ui_confirm", 0.7), (t + 2.0, "laugh_crowd", 0.3))
    for r in RULES:
        ui(r)

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[3], "epic"), (B0[5], "soft"), (B0[9], "epic"), (B0[10], "soft"), (B0[13], "epic")]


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
