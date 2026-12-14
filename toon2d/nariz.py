"""'Nesse mundo, toda mentira faz o nariz crescer!' (Beto, his politician dad, Letícia and the nose inspector).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/nariz/audio/narracao_original.mp3).
Reuses the cast (library), sets, the Beto-film billboard, overlays and music; new here: the liar's nose and the
helmet (pose keys nose/helm in character.py), the rally stage, the TV studio wall, promise icons, the strategy
board, the ruler and the newspaper.

python -m toon2d.nariz_voice && python -m toon2d.beto_voice nariz   word timings
python -m toon2d.nariz --check                                       4 frames per line -> check_*.jpg
python -m toon2d.nariz                                               full render -> bounce/clips/nariz/out.mp4
"""
import json
import math
import os
import subprocess
import sys
import time

import skia

from . import character as ch
from . import heroes as H
from . import scenes as S
from . import scenes3 as s3
from . import vingadores as V
from . import beto as BT
from .engine import Film, render, W
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, font, col, text, circle
from .library import looks as base_looks, CROWD
from .vingadores import (REST, ARMS_UP, FISTS, POINT, SHRUG, THINK, FLEX, FLY,
                         med, close, xclose, push, rule, pow_, name, tag, stamp_ui)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "nariz")
G = H.G

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END, BLACK, LN = TM["duration"], TM["black"], TM["lines"]


def _k(i, key):
    if isinstance(key, int):
        return key if key >= 0 else len(LN[i]["words"]) + key
    for k, (w_, s_, e_) in enumerate(LN[i]["words"]):
        if w_.lower().strip('.,!?…":') == key:
            return k
    raise KeyError((i, key))


def w(i, key=0):
    return LN[i]["words"][_k(i, key)][1]


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [END]


# =========================================================================== new props
def palanque(c, x, y, s=1.0, fall=0.0, label="VOTE NO PAI DO BETO"):
    """Rally stage with a podium and a banner; fall 0..1 = collapses (planks fly apart)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    u = fall
    for k, (px, rot) in enumerate(((-300, -28), (0, 12), (300, 35))):          # floor planks
        c.save()
        c.translate(px, -260 + 240 * u)
        c.rotate(rot * u)
        shape(c, rrect_path(-155, -20, 310, 60, 10), 0xB07A44, w=7, k=0.12)
        c.restore()
    for lx in (-380, -130, 130, 380):                                         # legs
        c.save()
        c.translate(lx, -200 + 120 * u)
        c.rotate((40 if lx < 0 else -40) * u)
        shape(c, rrect_path(-18, 0, 36, 200, 8), 0x8A5A30, w=6)
        c.restore()
    c.save()                                                                    # podium
    c.translate(-40 + 160 * u, -260 + 230 * u)
    c.rotate(70 * u)
    shape(c, poly_path([(-90, -330), (90, -330), (70, 0), (-70, 0)]), 0x2F5DA8, w=7, k=0.12)
    text(c, "10", 0, -130, 110, 0xFFFFFF)
    c.restore()
    c.save()                                                                    # banner on two poles
    c.translate(0, 120 * u)
    c.rotate(-18 * u)
    for bx in (-430, 430):
        shape(c, rrect_path(bx - 12, -1080, 24, 820, 8), 0x6B6B6B, w=5)
    shape(c, rrect_path(-450, -1080, 900, 170, 16), 0xFFFFFF, w=8, k=0.05)
    text(c, label, 0, -975, min(64, 1500 / len(label)), 0x2F5DA8)
    c.restore()
    c.restore()


def studio(c, x, y, s=1.0, fall=0.0):
    """TV studio wall 'JORNAL DA CIDADE' with two lamps; fall 0..1 = topples backwards."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.save()
    c.translate(0, -40)
    c.rotate(-70 * fall)
    c.scale(1, 1 - 0.5 * fall)
    shape(c, rrect_path(-620, -1050, 1240, 1010, 20), 0x1F4E8C, w=10, k=0.18)
    for gx in range(-560, 600, 140):
        c.drawLine(gx, -1000, gx, -80, stroke(0x2E64AA, 6))
    shape(c, rrect_path(-420, -980, 840, 170, 30), 0xE2453C, w=8, k=0.1)
    text(c, "JORNAL DA CIDADE", 0, -870, 82, 0xFFFFFF)
    shape(c, ellipse_path(0, -560, 250, 170), 0x4DABF7, w=8, k=0.15)       # globe logo
    c.drawLine(-250, -560, 250, -560, stroke(INK, 6))
    c.drawOval(skia.Rect.MakeLTRB(-110, -730, 110, -390), stroke(INK, 6))
    c.restore()
    for lx, rot in ((-520, 1), (520, -1)):                                     # lamps on stands
        c.save()
        c.translate(lx, 0)
        c.rotate(rot * 80 * fall)
        shape(c, rrect_path(-12, -620, 24, 620, 6), 0x3A3F44, w=5)
        shape(c, rrect_path(-70, -720, 140, 110, 20), 0x2B2F33, w=6)
        c.drawOval(skia.Rect.MakeLTRB(-50, -625, 50, -600), fill(0xFFF3A0))
        c.restore()
    c.restore()


def icon(c, x, y, s=1.0, kind=0, a=1.0):
    """A promise popping over the crowd: 0 house, 1 luxury car, 2 money."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * a, s * a)
    shape(c, ellipse_path(0, 0, 190, 190), 0xFFFFFF, w=8, k=0.05)
    if kind == 0:
        shape(c, rrect_path(-90, -40, 180, 130, 10), 0xF2C94C, w=7)
        shape(c, poly_path([(-120, -40), (0, -140), (120, -40)]), 0xE2453C, w=7)
        shape(c, rrect_path(-25, 20, 50, 70, 6), 0x8B5A3C, w=5)
    elif kind == 1:
        BT.car(c, 0, 80, s=0.5, color=0xFFC31A)
        text(c, "LUXO", 0, 125, 40, 0xE2453C)
    else:
        for k in range(3):
            shape(c, rrect_path(-110 + k * 12, -60 + k * 30, 220, 110, 10), 0x5DBB63, w=6)
        text(c, "R$", 22, 85, 70, 0x2E7D32)
    c.restore()


def board(c, x, y, s=1.0, upside=1.0):
    """Beto's 'secret plan' board on a stand (the chart is upside down until upside=0)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for lx in (-200, 200):
        shape(c, rrect_path(lx - 12, -500, 24, 500, 6), 0x8A5A30, w=5)
    shape(c, rrect_path(-330, -900, 660, 470, 16), 0xFFFFFF, w=9, k=0.05)
    text(c, "PLANO GENIAL", 0, -830, 58, 0xE2453C)
    c.save()
    c.translate(0, -620)
    c.rotate(180 * upside)
    c.drawLine(-240, 120, 240, 120, stroke(INK, 8))
    c.drawLine(-240, 120, -240, -120, stroke(INK, 8))
    pth = skia.Path()
    pth.moveTo(-220, 90)
    for k, yy in enumerate((40, 70, -10, 20, -90)):
        pth.lineTo(-140 + k * 90, yy)
    c.drawPath(pth, stroke(0x2F9E44, 12))
    c.drawPath(poly_path([(220, -110), (180, -60), (240, -60)]), fill(0x2F9E44))
    c.restore()
    c.restore()


def hold_ruler(c, x, y):
    """The inspector's yellow measuring ruler."""
    shape(c, rrect_path(x - 20, y - 26, 300, 52, 8), 0xFFD23C, w=6)
    for k in range(10):
        c.drawLine(x + 6 + k * 28, y - 26, x + 6 + k * 28, y - (4 if k % 2 else -6), stroke(INK, 4))


def birds(c, x, y, s=1.0, n=3, a=1.0):
    """Little birds sitting in a row (on the giant nose)."""
    if a <= 0:
        return
    for k in range(int(n)):
        bx = x + k * 150 * s
        shape(c, ellipse_path(bx, y - 34 * s, 42 * s, 34 * s), (0x4DABF7, 0xF2C94C, 0xE2453C)[k % 3], w=5)
        c.drawCircle(bx + 18 * s, y - 44 * s, 6 * s, fill(INK))
        c.drawPath(poly_path([(bx + 40 * s, y - 40 * s), (bx + 64 * s, y - 34 * s), (bx + 40 * s, y - 28 * s)]),
                   fill(0xF29E2E))


def jornal(t0, t1, head, sub):
    """Newspaper spinning in (classic cartoon headline)."""
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.5)
        c.save()
        c.translate(540, 820)
        c.rotate(-6 + 720 * (1 - u))
        c.scale(u, u)
        shape(c, rrect_path(-420, -320, 840, 640, 10), 0xF7F3E8, w=8, k=0.04)
        text(c, "JORNAL DA CIDADE", 0, -240, 46, INK)
        c.drawLine(-380, -215, 380, -215, stroke(INK, 5))
        text(c, head, 0, -120, 72, 0xE2453C)
        text(c, sub, 0, -40, 40, INK)
        shape(c, rrect_path(-360, 10, 720, 270, 8), 0xD8D2C2, w=5)
        for k in range(5):
            c.drawLine(-330, 50 + k * 50, 330, 50 + k * 50, stroke(0xB0A894, 10))
        c.restore()
    return (t0, t1, fn)


# =========================================================================== the film
def build():
    f = Film(END, fps=30)
    L = H.looks()
    L.update(base_looks())
    L["beto_terno"] = ch.Look(skin="light", shirt=0x24324F, sleeve=0x24324F, pants=0x24324F, shoes=0xF2F2F2,
                              hair=0x5A3A22, hair_style="spiky", eyes=0x4A2A14, extras=("tie",), width=1.1)
    BT._LOOKS.update(L)
    names = ["beto", "beto_terno", "pai", "leticia", "fiscal", "homem", "capitao"] + CROWD
    A = {n: f.actor(n, L[n], x=-3000, y=G) for n in names}
    bet, bt2, pai, let, fis, hom = (A[k] for k in ("beto", "beto_terno", "pai", "leticia", "fiscal", "homem"))
    pai.at(0, 0, nose=1.2)

    def put(a, t, x, y=G, **kw):
        kw.setdefault("helm", 0.0)
        if a is not pai:
            kw.setdefault("nose", 0.0)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease"):
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def crowd_at(t, spots, names=CROWD, **kw):
        for n, (x, y, s) in zip(names, spots):
            put(A[n], t, x, y, s=s, **kw)

    def cheer(a, t0, t1, ph=0.0, jump=30):
        t, k = t0 + ph, 0
        while t < t1 - 0.1:
            a.at(t, 0.15, "out", jump=(jump if k % 2 == 0 else 0), **ARMS_UP)
            t += 0.24
            k += 1
        a.at(t, 0.15, jump=0)

    def laugh(a, t0, t1, point=1):
        arms = dict(armR=95, elbR=0) if point else dict(armR=30, elbR=120, armL=30, elbL=120)
        a.at(t0, 0.1, expr="joy", flip=point or 1, **arms)
        t, k = t0, 0
        while t < t1 - 0.1:
            a.at(t, 0.12, lean=(10 if k % 2 == 0 else 3), jump=(10 if k % 2 == 0 else 0))
            t += 0.2
            k += 1

    def grow(a, t, to, dur=0.35, gain=0.9):
        """PLOC: the nose shoots out."""
        a.at(t, dur, "back", nose=to)
        sfx((t, "pop", gain), (t + 0.05, "boing", 0.5))

    def bang(t, amt=0.12, shake=0):
        f.punch(t, amt)
        if shake:
            f.shake(t, 0.35, shake)

    pal = f.prop("palanque", palanque, x=-3000, y=G, s=1.0, fall=0.0, z=-40)
    std = f.prop("studio", studio, x=540, y=G - 60, s=1.0, fall=0.0, z=-900)
    ico = [f.prop("ico%d" % k, icon, x=-3000, y=600, s=1.0, kind=k, a=0.0, z=900) for k in range(3)]
    brd = f.prop("board", board, x=-3000, y=G, s=1.0, upside=1.0, z=-30)
    bb = f.prop("billboard", BT.billboard, x=760, y=G - 330, s=0.9, clock=0.0, z=-900)
    bb.at(0, END, "lin", clock=END)
    brs = f.prop("birds", birds, x=-3000, y=900, s=1.0, n=3, a=0.0, z=900)
    don = f.prop("donut", lambda c, x, y, s=1.0: S.donut(c, x, y, s, 0xFF8FB1), x=-3000, y=900, s=1.4, z=900)
    thk = f.prop("thought", s3.thought, x=-3000, y=700, s=1.0, a=1.0, z=-900)

    # ===================================================================== 1. the rule (0 .. 8.3)
    t = 0.0                                                          # hook: a lie, PLOC
    put(hom, t, 540, G, expr="smile", lookx=0.4, armR=30, elbR=130)
    don.at(t, 0, x=660, y=G - 330)
    hom.at(0.9, 0.15, expr="shock")
    grow(hom, 0.9, 2.2, 0.3)
    sh(t, 2.0, "bakery", (540, G - 420, 2.0), (540, G - 420, 2.2), cast=["homem"], props=["donut"])
    ui(tag(0.05, 1.9, "\"NÃO COMI NADA!\""))
    bang(0.9, 0.18, 18)
    f.effect(0.9, "burst", 0.4, x=700, y=G - 400, s=1.0)
    don.at(2.0, 0, x=-3000)
    t = 2.0                                                          # everybody knows the rule: noses everywhere
    crowd_at(t, [(120, G - 40, 0.75), (380, G - 60, 0.75), (700, G - 60, 0.75), (960, G - 40, 0.75)],
             names=["e1", "e2", "e5", "e6"], expr="smile")
    for n, nz in zip(["e1", "e2", "e5", "e6"], (0.0, 1.4, 0.0, 2.6)):
        A[n].at(t, 0, nose=nz)
    A["e6"].at(t, 0, flip=-1)
    A["e5"].at(t + 0.8, 0.2, expr="shock", lean=-12)                  # poked by e6's nose
    sh(t, B0[0] + 4.3, "city", (540, 1080, 0.85), (540, 1060, 0.95), cast=["e1", "e2", "e5", "e6"])
    ui(rule(0.1, 4.3, "REGRA: TODA MENTIRA FAZ O NARIZ CRESCER 10 CM"))
    sfx((t + 0.8, "boing", 0.6))
    t = 4.3                                                          # someone lies...
    put(A["e3"], t, 540, G, expr="worried", lookx=-0.5, **SHRUG)
    sh(t, w(0, "seu") - 0.05, "street", (540, G - 300, 1.5), (540, G - 330, 1.65), cast=["e3"])
    ui(tag(t + 0.05, w(0, "seu") - 0.05, "\"FOI O CACHORRO!\""))
    t = w(0, "seu") - 0.05                                           # ...PLOC: 10 cm, measured by the inspector
    put(A["e3"], t, 420, G, expr="shock", **SHRUG)
    grow(A["e3"], w(0, "cresce"), 1.3)
    put(fis, t, 860, G, expr="neutral", flip=-1, hold=hold_ruler, armR=95, elbR=0)
    fis.at(t, 0.5, "out", x=760)
    sh(t, B1[0], "street", (560, G - 380, 1.9), (560, G - 380, 2.1), cast=["e3", "fiscal"])
    bang(w(0, "cresce"), 0.15)
    ui(tag(w(0, "dez"), B1[0], "+10 CM"), name(w(0, "seu"), B1[0], "FISCAL DE NARIZES"))

    # ===================================================================== 2/3. the dad, the voters, Beto (8.3 .. 13.3)
    t = B0[1]
    put(pai, t, 380, G, expr="joy", **ARMS_UP)
    crowd_at(t, [(640, G, 0.95), (860, G, 0.95), (100, G + 20, 0.95)], names=["e2", "e4", "e7"], expr="shock")
    A["e2"].at(t, 0, nose=0.0)
    pai.at(t + 0.4, 0.3, x=560, armL=70, elbL=60, armR=70, elbR=60, squash=0.95)     # the hug
    A["e2"].at(t + 0.5, 0.2, squash=0.85, expr="dizzy")
    sh(t, w(1, "pai") - 0.3, "street", (540, G - 320, 1.4), (560, G - 330, 1.55),
       cast=["pai", "e2", "e4", "e7"])
    ui(tag(t + 0.1, w(1, "pai") - 0.3, "ELEITORES"))
    sfx((t + 0.5, "cloth", 0.5))
    t = w(1, "pai") - 0.3                                            # the dad, waving
    put(pai, t, 540, G, expr="smug", armR=160, elbR=10)
    pai.at(t + 0.2, 0.2, armR=140)
    sh(t, w(1, "beto") - 0.05, "city", close(540), push(close(540)), cast=["pai"])
    ui(name(t + 0.05, w(1, "beto") - 0.05, "PAI DO BETO"))
    t = w(1, "beto") - 0.05                                          # Beto, dreaming of fame
    put(bet, t, 540, G, expr="love", looky=-0.6, **THINK)
    thk.at(t, 0, x=760, y=640, a=1.0)
    sh(t, w(1, "político") - 0.05, "street", (580, G - 500, 1.6), (580, G - 500, 1.75), cast=["beto"], props=["thought"])
    ui(name(t + 0.05, w(1, "político") - 0.05, "BETO"), tag(t + 0.3, w(1, "político") - 0.05, "SONHO: SER FAMOSO"))
    f.effect(t + 0.1, "sparkle", 1.2, x=780, y=600, s=1.2)
    sfx((t + 0.1, "sparkle", 0.5))
    thk.at(w(1, "político") - 0.05, 0, x=-3000)
    t = w(1, "político") - 0.05                                      # a professional politician
    put(pai, t, 540, G, expr="smug", armL=95, elbL=0, armR=95, elbR=0)
    sh(t, B1[1], "city", med(540), push(med(540)), cast=["pai"])
    ui(tag(t + 0.05, B1[1], "POLÍTICO PROFISSIONAL"))

    # ===================================================================== 4. promises on the stage (13.3 .. 20.5)
    t = B0[2]
    pal.at(t, 0, x=540, y=G + 40, s=0.75, fall=0.0)
    put(pai, t, 540, G - 160, s=0.75, expr="joy", **ARMS_UP)
    crowd_at(t, [(80, G + 160, 0.8), (300, G + 200, 0.85), (780, G + 200, 0.85), (1000, G + 160, 0.8)],
             names=["e1", "e3", "e5", "e8"], expr="joy", looky=-0.5)
    for n in ("e1", "e3", "e5", "e8"):
        A[n].at(t, 0, nose=0.0)
        cheer(A[n], t, w(2, "prometeu"))
    sh(t, w(2, "prometeu") - 0.05, "city", (540, 1080, 0.85), (540, 1060, 0.92),
       cast=["pai", "e1", "e3", "e5", "e8"], props=["palanque"])
    sfx((t, "whoosh", 0.5))
    t = w(2, "prometeu") - 0.05                                      # houses for everyone
    put(pai, t, 540, G, expr="joy", armR=150, elbR=10, armL=30, elbL=20)
    ico[0].at(w(2, "casas"), 0.3, "back", x=820, y=G - 700, a=1.0)
    grow(pai, w(2, "todos"), 3.0)
    sh(t, w(2, "carros") - 0.05, "city", (600, G - 420, 1.6), (600, G - 420, 1.75), cast=["pai"], props=["ico0"])
    ico[0].at(w(2, "carros") - 0.05, 0, a=0.0)
    t = w(2, "carros") - 0.05                                        # luxury cars
    put(pai, t, 380, G, expr="smug", armR=150, elbR=10, nose=3.0)
    ico[1].at(t + 0.05, 0.3, "back", x=760, y=G - 860, a=1.0)
    grow(pai, w(2, "luxo"), 5.5)
    sh(t, w(2, "dinheiro") - 0.05, "city", (620, G - 420, 1.35), (620, G - 420, 1.45), cast=["pai"], props=["ico1"])
    ico[1].at(w(2, "dinheiro") - 0.05, 0, a=0.0)
    t = w(2, "dinheiro") - 0.05                                      # money in every pocket: the nose leaves the frame
    put(pai, t, 200, G, expr="joy", **ARMS_UP)
    pai.at(t, 0, nose=5.5)
    ico[2].at(t + 0.05, 0.3, "back", x=300, y=G - 900, a=1.0)
    grow(pai, w(2, "cada"), 11.0, 0.45)
    f.effect(t + 0.1, "coins", B1[2] - t, x=540, y=700, s=1.2)
    sh(t, B1[2], "city", (520, G - 400, 1.25), (640, G - 380, 1.0), cast=["pai"], props=["ico2"])
    bang(w(2, "cada"), 0.15)
    sfx((t + 0.1, "coin", 0.6), (t + 0.5, "coin", 0.5))
    ico[2].at(B1[2], 0, a=0.0)

    # ===================================================================== 5. through the buildings (20.5 .. 27.4)
    t = B0[3]                                                        # "a small problem"
    put(pai, t, 300, G, expr="smug", nose=11.0)
    sh(t, w(3, "ele") - 0.05, "city", (330, G - 420, 2.1), (330, G - 420, 2.3), cast=["pai"])
    ui(tag(w(3, "pequeno"), w(3, "ele") - 0.05, "PEQUENO?"))
    t = w(3, "ele") - 0.05                                           # he lies again
    put(pai, t, 120, G - 20, s=0.7, expr="joy", nose=11.0, **ARMS_UP)
    grow(pai, w(3, "tanto"), 20.0, 0.5)
    sh(t, w(3, "seu") - 0.05, "city", (540, 1050, 0.75), (560, 1040, 0.8), cast=["pai"])
    ui(tag(t + 0.05, w(3, "seu") - 0.05, "\"EU NUNCA MINTO!\""))
    t = w(3, "seu") - 0.05                                           # through the buildings: BOOM
    put(pai, t, -380, G - 40, s=0.55, expr="shock", nose=20.0)
    grow(pai, t + 0.1, 36.0, 0.9, gain=0.7)
    crowd_at(t, [(300, G + 120, 0.6), (700, G + 140, 0.6), (1000, G + 120, 0.6)], names=["e2", "e4", "e7"],
             expr="shock", **ARMS_UP)
    for n, dx in zip(("e2", "e4", "e7"), (-500, 500, 700)):
        A[n].walk(t + 0.3, B1[3], A[n].value(t)["x"] + dx, kind="run")
    sh(t, B1[3], "city", (560, 1000, 0.62), (560, 1000, 0.66), cast=["pai", "e2", "e4", "e7"])
    for k, (bx, by) in enumerate(((260, 760), (620, 700), (980, 760))):
        f.effect(t + 0.25 + 0.25 * k, "burst", 0.5, x=bx, y=by, s=1.6)
        f.effect(t + 0.25 + 0.25 * k, "dust", 0.9, x=bx, y=by + 60, s=1.4)
        sfx((t + 0.25 + 0.25 * k, "boom", 0.6))
    bang(t + 0.5, 0.1, 26)
    ui(pow_(t + 0.3, B1[3], "BOOM!"), rule(t + 0.1, B1[3], "QUANTO MAIS MENTIRAS, MAIOR O NARIZ"))

    # ===================================================================== 6. the giant helmet (27.4 .. 31.4)
    t = B0[4]                                                        # hiding it with his hands
    put(pai, t, 380, G, expr="worried", nose=2.6, armL=120, elbL=80, armR=120, elbR=80, lookx=0.6)
    sh(t, w(4, "mandou") - 0.05, "street", (480, G - 420, 2.0), (480, G - 420, 2.15), cast=["pai"])
    sfx((t + 0.2, "cloth", 0.4))
    t = w(4, "mandou") - 0.05                                        # built and dropped on his head
    put(pai, t, 540, G, expr="shock", nose=1.4, lookx=0, looky=-0.8)
    pai.at(w(4, "construir"), 0.35, "back", helm=1.0)
    sh(t, w(4, "capacete") - 0.05, "street", med(540), push(med(540)), cast=["pai"])
    f.effect(w(4, "construir") + 0.3, "dust", 0.7, x=540, y=G - 520, s=1.0)
    sfx((t + 0.1, "wood_knock", 0.6), (t + 0.35, "wood_knock", 0.6), (w(4, "construir") + 0.3, "metal_heavy", 0.8))
    bang(w(4, "construir") + 0.3, 0.12)
    t = w(4, "capacete") - 0.05                                      # proud of the giant helmet
    put(pai, t, 540, G, expr="smug", nose=1.4, helm=1.0, armR=150, elbR=-60)
    sh(t, B1[4], "street", (540, G - 450, 1.9), (540, G - 450, 2.05), cast=["pai"])
    ui(tag(t + 0.05, B1[4], "CAPACETE ANTI-NARIZ"))
    f.effect(t + 0.2, "shine", 0.8, x=520, y=G - 560, s=1.2)
    sfx((t + 0.2, "ding", 0.6))

    # ===================================================================== 7. the interview (31.4 .. 38.1)
    t = B0[5]
    std.at(t, 0, fall=0.0)
    put(pai, t, 380, G, expr="smug", nose=1.4, helm=1.0)
    put(A["e4"], t, 780, G, flip=-1, expr="smile", hold=s3.hold_mic, armR=60, elbR=40)
    sh(t, w(5, "o") - 0.05, "stage", (560, G - 380, 1.2), (560, G - 380, 1.3), cast=["pai", "e4"], props=["studio"])
    ui(tag(w(5, "entrevista"), w(5, "o") - 0.05, "\"O SENHOR JÁ MENTIU?\""))
    t = w(5, "o") - 0.05                                             # "never!" -> through the helmet
    put(pai, t, 330, G, expr="smug", nose=1.4, helm=1.0)
    grow(pai, w(5, "atravessou"), 7.5, 0.3)
    sh(t, w(5, "derrubou") - 0.2, "stage", (420, G - 440, 2.0), (520, G - 440, 1.7),
       cast=["pai"], props=["studio"])
    ui(tag(t + 0.05, w(5, "atravessou"), "\"NUNCA!\""))
    f.effect(w(5, "atravessou"), "burst", 0.4, x=560, y=G - 420, s=1.0)
    bang(w(5, "atravessou"), 0.2, 16)
    sfx((w(5, "atravessou") + 0.05, "metal", 0.8))
    t = w(5, "derrubou") - 0.2                                       # the whole set comes down
    put(pai, t, 200, G, expr="shock", nose=7.5, helm=1.0, s=0.8)
    put(A["e4"], t, 820, G, s=0.8, flip=-1, expr="shock", hold=s3.hold_mic, armR=60, elbR=40)
    std.at(t + 0.15, 0.6, "ease", fall=1.0)
    A["e4"].at(t + 0.5, 0.35, "ease", lean=-80, y=G + 60, expr="dizzy")
    sh(t, B1[5], "stage", (540, 1060, 0.8), (540, 1060, 0.86), cast=["pai", "e4"], props=["studio"])
    f.effect(t + 0.75, "dust", 1.0, x=540, y=G - 100, s=2.0)
    bang(t + 0.75, 0.12, 30)
    sfx((t + 0.75, "boom", 1.0), (t + 0.8, "metal_heavy", 0.7))
    ui(pow_(t + 0.75, B1[5], "CRASH!"),
       rule(t + 0.1, B1[5], "ESCONDER O NARIZ SEMPRE ACABA EM DESASTRE"))

    # ===================================================================== 8. Beto sees Letícia (38.1 .. 47.4)
    t = B0[6]
    put(bet, t, 540, G, expr="neutral", lookx=0.5)
    bet.at(w(6, "percebeu"), 0.2, expr="shock", looky=-0.6, jump=20)
    bet.at(w(6, "percebeu") + 0.2, 0.2, jump=0)
    sh(t, w(6, "uma") - 0.05, "street", (540, G - 380, 1.6), (540, G - 380, 1.75), cast=["beto"])
    f.effect(w(6, "percebeu"), "shine", 0.8, x=540, y=G - 720, s=1.0)
    sfx((w(6, "percebeu"), "ding", 0.7))
    t = w(6, "uma") - 0.05                                           # the idea: fame
    put(bet, t, 540, G, expr="smug", **THINK)
    sh(t, w(6, "famoso") - 0.05, "street", close(540), push(close(540)), cast=["beto"])
    ui(tag(t + 0.1, w(6, "famoso") - 0.05, "IDEIA: FICAR FAMOSO"))
    t = w(6, "famoso") - 0.05                                        # daydream: red carpet, flashes
    put(bet, t, 540, G, expr="joy", **ARMS_UP)
    crowd_at(t, [(200, G + 40, 0.85), (880, G + 40, 0.85)], names=["e1", "e8"], expr="love")
    A["e1"].at(t, 0, hold=s3.phone_hand(1), armR=95, elbR=60)
    A["e8"].at(t, 0, hold=s3.phone_hand(1), armL=95, elbL=60, flip=-1)
    sh(t, w(6, "letícia") - 0.05, "dream", (540, G - 320, 1.2), (540, G - 330, 1.3), cast=["beto", "e1", "e8"])
    f.effect(t + 0.1, "flash", w(6, "letícia") - t)
    sfx((t + 0.1, "camera", 0.6), (t + 0.5, "camera", 0.5))
    t = w(6, "letícia") - 0.05                                       # Letícia, the prettiest
    put(let, t, 540, G, expr="proud", armR=150, elbR=100)
    sh(t, w(6, "que") - 0.05, "city", close(540), push(close(540), 1.1), cast=["leticia"])
    f.effect(t + 0.1, "sparkle", w(6, "que") - t, x=540, y=G - 500, s=1.3)
    ui(name(t + 0.05, w(6, "que") - 0.05, "LETÍCIA"), tag(w(6, "garota"), w(6, "que") - 0.05, "A MAIS BONITA"))
    sfx((t + 0.1, "sparkle", 0.5))
    t = w(6, "que") - 0.05                                           # ...only into famous men
    put(let, t, 360, G, expr="love", flip=1, looky=-0.6, armL=40, elbL=120, armR=40, elbR=120)
    put(bet, t, 120, G + 60, s=0.9, expr="sad", lookx=0.6)
    sh(t, B1[6], "city", (500, 1100, 0.9), (500, 1090, 0.96), cast=["leticia", "beto"], props=["billboard"])
    f.effect(t + 0.2, "hearts", B1[6] - t, x=560, y=G - 600, s=1.0)
    ui(tag(t + 0.05, B1[6], "SÓ FAMOSOS"))
    sfx((B1[6] - 0.6, "sad", 0.4))

    # ===================================================================== 9. the fake strategist (47.4 .. 54.7)
    t = B0[7]                                                        # suit two sizes too big
    put(bt2, t, 540, G, expr="smug", **FISTS)
    bt2.at(t + 0.1, 0.25, "back", jump=40)
    bt2.at(t + 0.35, 0.2, jump=0)
    sh(t, w(7, "que") - 0.05, "street", med(540), push(med(540)), cast=["beto_terno"])
    f.effect(t + 0.1, "sparkle", 0.8, x=540, y=G - 400, s=1.0)
    ui(tag(w(7, "fingir"), w(7, "que") - 0.05, "MODO: FINGIR"))
    sfx((t + 0.1, "whoosh", 0.5))
    t = w(7, "que") - 0.05                                           # the genius plan (upside down)
    brd.at(t, 0, x=700, y=G + 20, s=0.9, upside=1.0)
    put(bt2, t, 300, G, expr="proud", **POINT)
    crowd_at(t, [(980, G + 80, 0.85)], names=["e5"], expr="neutral", flip=-1)
    sh(t, w(7, "estrategista") - 0.05, "street", (560, G - 380, 1.15), (560, G - 380, 1.22),
       cast=["beto_terno", "e5"], props=["board"])
    A["e5"].at(t + 0.9, 0.3, tilt=-25, expr="worried")
    t = w(7, "estrategista") - 0.05                                  # 'grand strategist'
    put(bt2, t, 540, G, expr="smug", armR=150, elbR=-60, armL=40, elbL=-110)
    sh(t, w(7, "do") - 0.05, "street", close(540), push(close(540)), cast=["beto_terno"])
    ui(tag(t + 0.05, w(7, "do") - 0.05, "\"GRANDE ESTRATEGISTA\""))
    t = w(7, "do") - 0.05                                            # the dad, doubtful
    put(pai, t, 540, G, expr="worried", nose=1.4, tilt=-12, **SHRUG)
    sh(t, B1[7], "street", close(540), push(close(540)), cast=["pai"])
    sfx((t + 0.1, "crickets", 0.5))

    # ===================================================================== 10. Beto's interview (54.7 .. 67.2)
    t = B0[8]
    std.at(t, 0, fall=0.0)
    put(bt2, t, 360, G, expr="smug", **FISTS)
    put(A["e4"], t, 780, G, flip=-1, expr="neutral", hold=s3.hold_mic, armR=60, elbR=40)
    sh(t, w(8, "se") - 0.05, "stage", (560, G - 380, 1.2), (560, G - 380, 1.3), cast=["beto_terno", "e4"],
       props=["studio"])
    f.effect(t + 0.2, "flash", 0.6)
    sfx((t + 0.2, "camera", 0.6))
    t = w(8, "se") - 0.05                                            # the question
    put(A["e4"], t, 540, G, flip=-1, expr="smug", hold=s3.hold_mic, armR=60, elbR=40, lookx=-0.5)
    sh(t, w(8, "coisa") - 0.05, "stage", close(540), push(close(540)), cast=["e4"], props=["studio"])
    ui(tag(t + 0.05, w(8, "coisa") - 0.05, "\"VOCÊ ENTENDE DE POLÍTICA?\""))
    t = w(8, "coisa") - 0.05                                         # sweating
    put(bt2, t, 540, G, expr="worried", shake=0.4, **SHRUG)
    sh(t, B1[8], "stage", xclose(540), push(xclose(540)), cast=["beto_terno"], props=["studio"])
    sfx((t + 0.1, "tick", 0.6), (t + 0.5, "tick", 0.6))
    t = B0[9]                                                        # "Claro!"
    put(bt2, t, 540, G, expr="smug", armR=150, elbR=-60, **dict(armL=40, elbL=-110))
    sh(t, w(9, "eu") - 0.05, "stage", med(540), push(med(540)), cast=["beto_terno"], props=["studio"])
    ui(tag(w(9, "claro"), w(9, "eu") - 0.05, "\"CLARO!\""))
    t = w(9, "eu") - 0.05                                            # "I practically run this city!"
    put(bt2, t, 540, G, expr="proud", **ARMS_UP)
    sh(t, B1[9], "stage", close(540), push(close(540)), cast=["beto_terno"], props=["studio"])
    ui(tag(t + 0.05, B1[9], "\"EU GOVERNO ESSA CIDADE!\""))
    t = B0[10]                                                       # PLOC
    put(bt2, t, 420, G, expr="proud", nose=0.0)
    grow(bt2, w(10, "nariz"), 3.2)
    bt2.at(w(10, "nariz"), 0.1, expr="shock")
    sh(t, w(10, "a") - 0.05, "stage", (520, G - 430, 2.4), (560, G - 430, 2.1), cast=["beto_terno"], props=["studio"])
    bang(w(10, "nariz"), 0.2, 14)
    t = w(10, "a") - 0.05                                            # pokes the journalist: everybody laughs
    put(bt2, t, 300, G, expr="shock", nose=3.2)
    grow(bt2, t + 0.1, 5.0, 0.3, gain=0.7)
    put(A["e4"], t, 760, G, flip=-1, expr="shock", hold=s3.hold_mic, armR=60, elbR=40)
    A["e4"].at(t + 0.35, 0.3, "out", lean=-30, x=860, expr="dizzy")
    crowd_at(t, [(1000, G + 40, 0.8)], names=["e7"])
    laugh(A["e7"], t + 0.4, B1[10], point=-1)
    sh(t, B1[10], "stage", (560, G - 320, 1.2), (560, G - 320, 1.28), cast=["beto_terno", "e4", "e7"],
       props=["studio"])
    sfx((t + 0.4, "boing", 0.7), (t + 0.5, "laugh_crowd", 0.6))
    ui(tag(t + 0.4, B1[10], "MENTIRA DETECTADA"))

    # ===================================================================== 11. election day (67.2 .. 71.7)
    t = B0[11]
    pal.at(t, 0, x=540, y=G + 40, s=0.75, fall=0.0, label="ELEIÇÃO: VOTE NO PAI DO BETO")
    put(pai, t, 820, G + 40, s=0.75, expr="joy", nose=1.4)
    pai.walk(t, w(11, "palanque"), 560)
    pai.at(w(11, "subiu"), 0.4, "out", y=G - 160)
    put(bt2, t, 300, G - 160, s=0.75, expr="smug", nose=0.0, **FISTS)
    crowd_at(t, [(80, G + 180, 0.8), (320, G + 220, 0.85), (780, G + 220, 0.85), (1000, G + 180, 0.8)],
             names=["e1", "e3", "e5", "e8"], expr="joy", looky=-0.5)
    for n in ("e1", "e3", "e5", "e8"):
        cheer(A[n], t, w(11, "para"))
    sh(t, w(11, "para") - 0.05, "city", (540, 1080, 0.85), (540, 1060, 0.92),
       cast=["pai", "beto_terno", "e1", "e3", "e5", "e8"], props=["palanque"])
    sfx((t, "whoosh", 0.5))
    t = w(11, "para") - 0.05                                         # the last speech
    put(pai, t, 540, G, expr="joy", nose=1.4, armR=150, elbR=10, armL=30, elbL=20)
    sh(t, B1[11], "city", med(540), push(med(540)), cast=["pai"])
    ui(tag(t + 0.05, B1[11], "ÚLTIMO DISCURSO"))

    # ===================================================================== 12. one more promise: the stage collapses (71.7 .. 78.1)
    t = B0[12]
    put(pai, t, 540, G, expr="joy", nose=1.4, **ARMS_UP)
    sh(t, w(12, "para") - 0.05, "city", close(540), push(close(540)), cast=["pai"])
    ui(tag(w(12, "prometer"), w(12, "para") - 0.05, "\"PIZZA GRÁTIS!\""))
    t = w(12, "para") - 0.05                                         # PLOC PLOC PLOC
    put(pai, t, 300, G, expr="joy", nose=1.4, **ARMS_UP)
    for k in range(4):
        grow(pai, t + 0.15 + 0.4 * k, 4.0 + 6.0 * k, 0.3, gain=0.8)
    pai.at(t + 0.6, 0.2, expr="shock")
    sh(t, w(12, "que") - 0.05, "city", (340, G - 420, 2.0), (600, G - 380, 1.0), cast=["pai"])
    ui(rule(t + 0.1, B1[12], "NÃO DÁ PARA CONTROLAR O NARIZ"))
    t = w(12, "que") - 0.05                                          # BOOM: the whole stage
    pal.at(t, 0, x=540, y=G + 40, s=0.75, fall=0.0)
    pal.at(t + 0.4, 0.5, "ease", fall=1.0)
    put(pai, t, 360, G - 160, s=0.75, expr="shock", nose=22.0)
    pai.at(t + 0.4, 0.5, "ease", y=G + 60, lean=-60)
    put(bt2, t, 760, G - 160, s=0.75, expr="shock", nose=0.0, **ARMS_UP)
    bt2.at(t + 0.4, 0.5, "ease", y=G + 60, lean=40)
    crowd_at(t, [(80, G + 180, 0.8), (1000, G + 180, 0.8)], names=["e1", "e8"], expr="shock", **ARMS_UP)
    A["e1"].walk(t + 0.4, B1[12], -300, kind="run")
    A["e8"].walk(t + 0.4, B1[12], 1400, kind="run")
    sh(t, B1[12], "city", (540, 1060, 0.85), (540, 1060, 0.9), cast=["pai", "beto_terno", "e1", "e8"],
       props=["palanque"])
    f.effect(t + 0.9, "dust", 1.2, x=540, y=G - 60, s=2.4)
    bang(t + 0.9, 0.14, 34)
    sfx((t + 0.4, "wood_knock", 0.8), (t + 0.9, "boom", 1.0), (t + 0.5, "fiiiu", 0.6))
    ui(pow_(t + 0.9, B1[12], "BOOM!"))

    # ===================================================================== 12b/13. Beto to the rescue... his own nose (78.1 .. 83.3)
    t = B0[13]
    put(bt2, t, -100, G + 40, expr="angry", nose=0.0, flip=1, lean=15)
    bt2.walk(t, w(13, "mas") - 0.1, 420, kind="run")
    put(pai, t, 860, G + 80, s=0.85, expr="dizzy", nose=6.0, flip=-1, lean=-84, squash=0.85)
    sh(t, w(13, "mas") - 0.05, "city", (480, G - 300, 1.1), (520, G - 300, 1.18), cast=["beto_terno", "pai"])
    ui(tag(t + 0.1, w(13, "mas") - 0.05, "\"DEIXA COMIGO!\""))
    sfx((t + 0.1, "whoosh", 0.6))
    t = w(13, "mas") - 0.05                                          # the lie makes his own nose hit the wreck
    put(bt2, t, 420, G + 40, expr="angry", nose=0.0, lean=15)
    grow(bt2, t + 0.15, 4.5, 0.25)
    bt2.at(t + 0.45, 0.15, "out", lean=-20, squash=0.8, expr="shock")
    bt2.at(t + 0.6, 0.5, "out", x=60, y=G - 260, lean=-70, expr="dizzy")
    bt2.at(t + 1.1, 0.3, "ease", y=G + 100, lean=-86, squash=0.85)
    sh(t, w(13, "pelo") - 0.05, "city", (520, G - 340, 1.25), (440, G - 300, 1.2), cast=["beto_terno"])
    f.effect(t + 0.45, "burst", 0.4, x=900, y=G - 400, s=1.2)
    bang(t + 0.45, 0.2, 18)
    sfx((t + 0.45, "punch", 1.0), (t + 0.6, "fiiiu", 0.7), (t + 1.4, "bodyfall", 0.8))
    t = w(13, "pelo") - 0.05                                         # chaos: photos and laughter
    put(bt2, t, 700, G + 100, expr="dizzy", nose=4.5, lean=-86, squash=0.85)
    crowd_at(t, [(120, G - 40, 0.8), (380, G - 60, 0.8), (820, G - 60, 0.8), (1040, G - 40, 0.8)],
             names=["e2", "e4", "e6", "e7"])
    for n, p_ in zip(["e2", "e4", "e6", "e7"], (1, 1, -1, -1)):
        laugh(A[n], t, B1[13], point=p_)
    A["e4"].at(t, 0, hold=s3.phone_hand(1), armR=95, elbR=60)
    sh(t, B1[13], "city", (560, 1080, 0.85), (560, 1070, 0.9), cast=["beto_terno", "e2", "e4", "e6", "e7"])
    f.effect(t + 0.1, "flash", B1[13] - t)
    f.effect(t, "sparkle", B1[13] - t, x=400, y=G - 20, s=0.8, n=6, seed=33)
    sfx((t, "laugh_crowd", 1.0), (t + 0.1, "camera", 0.6))

    # ===================================================================== 14. next day (83.3 .. 92.4)
    t = B0[14]                                                       # the newspaper
    sh(t, w(14, "reeleito") - 0.05, "city", (540, 960, 0.8), (540, 960, 0.84))
    ui(jornal(t, w(14, "reeleito") - 0.05, "PAI DO BETO REELEITO!", "E COM O NARIZ AINDA MAIOR"))
    sfx((t, "whoosh", 0.7))
    t = w(14, "reeleito") - 0.05                                     # re-elected
    put(pai, t, 320, G, expr="joy", nose=9.0, **ARMS_UP)
    sh(t, w(14, "beto") - 0.05, "city", (520, G - 420, 1.5), (520, G - 420, 1.6), cast=["pai"])
    f.effect(t, "coins", w(14, "beto") - t + 0.3, x=540, y=600, s=1.1)
    ui(stamp_ui(t + 0.1, w(14, "beto") - 0.05, "REELEITO"))
    sfx((t + 0.1, "punch_light", 0.7), (t + 0.2, "applause", 0.6))
    t = w(14, "beto") - 0.05                                         # Beto famous... for the accident
    put(bt2, t, 540, G, expr="worried", nose=0.0, **SHRUG)
    crowd_at(t, [(180, G + 60, 0.9), (900, G + 60, 0.9)], names=["e1", "e8"])
    A["e1"].at(t, 0, hold=s3.phone_hand(1), armR=95, elbR=60)
    A["e8"].at(t, 0, hold=s3.phone_hand(1), armL=95, elbL=60, flip=-1)
    laugh(A["e1"], t + 0.3, w(14, "e"), point=0)
    sh(t, w(14, "e") - 0.05, "street", (540, G - 330, 1.2), (540, G - 340, 1.3), cast=["beto_terno", "e1", "e8"])
    f.effect(t + 0.1, "flash", w(14, "e") - t)
    ui(tag(t + 0.1, w(14, "e") - 0.05, "FAMOSO: \"O GAROTO DO NARIZ\""))
    sfx((t + 0.2, "camera", 0.6), (t + 0.6, "camera", 0.5), (t + 0.9, "laugh_crowd", 0.5))
    t = w(14, "e") - 0.05                                            # Beto hopes...
    put(bt2, t, 300, G, expr="love", nose=0.0, armR=95, elbR=-40)
    put(let, t, 900, G, expr="smile", flip=-1)
    let.walk(t, w(14, "o") - 0.05, 700)
    sh(t, w(14, "fiscal") - 0.15, "street", (560, G - 330, 1.15), (560, G - 330, 1.22),
       cast=["beto_terno", "leticia"])
    f.effect(t + 0.1, "hearts", 1.0, x=300, y=G - 600, s=0.8)
    t = w(14, "fiscal") - 0.15                                       # ...she dates the nose inspector
    put(let, t, 420, G, expr="love", flip=1, armR=80, elbR=60)
    put(fis, t, 700, G, expr="smug", flip=-1, hold=hold_ruler, armR=95, elbR=0)
    sh(t, B1[14], "street", (560, G - 380, 1.4), (560, G - 380, 1.5), cast=["leticia", "fiscal"])
    f.effect(t + 0.1, "hearts", B1[14] - t, x=560, y=G - 650, s=1.0)
    ui(name(t + 0.05, B1[14], "FISCAL DE NARIZES"))
    sfx((t + 0.1, "sparkle", 0.6))

    # ===================================================================== 15. the end (92.4 .. 101.2)
    t = B0[15]                                                       # Beto heartbroken, they walk away
    put(bt2, t, 300, G + 60, expr="teary", nose=0.0)
    put(let, t, 760, G - 40, s=0.8, expr="love", flip=1, armL=60, elbL=10)
    put(fis, t, 920, G - 40, s=0.8, expr="smile", flip=1, hold=hold_ruler, armR=95, elbR=0)
    let.walk(t, w(15, "naquela"), 1060)
    fis.walk(t, w(15, "naquela"), 1220)
    sh(t, w(15, "naquela") - 0.05, "street", (480, G - 330, 1.2), (440, G - 360, 1.35),
       cast=["beto_terno", "leticia", "fiscal"])
    f.effect(t + 0.2, "hearts", 1.5, x=900, y=G - 500, s=0.8)
    sfx((t + 0.2, "sad", 0.6))
    t = w(15, "naquela") - 0.05                                      # lying wins votes
    pal.at(t, 0, x=540, y=G + 40, s=0.75, fall=0.0, label="VOTOS: 99%")
    put(pai, t, 540, G - 160, s=0.75, expr="smug", nose=9.0, **ARMS_UP)
    sh(t, w(15, "pode") - 0.05, "city", (600, G - 520, 1.15), (620, G - 520, 1.22), cast=["pai"], props=["palanque"])
    sh(w(15, "pode") - 0.05, w(15, "mas") - 0.05, "city", (600, G - 560, 2.1), (600, G - 560, 2.3), cast=["pai"],
       props=["palanque"])
    ui(tag(w(15, "votos"), w(15, "mas") - 0.05, "MENTIR DÁ VOTOS?"))
    f.effect(t + 0.1, "coins", w(15, "mas") - t, x=540, y=700, s=1.1)
    sfx((t + 0.1, "coin", 0.6))
    t = w(15, "mas") - 0.05                                          # the final joke: one more lie, a nose bridge
    S0 = 0.6
    put(pai, t, -380, G - 30, s=S0, expr="smug", nose=9.0)
    grow(pai, t + 0.3, 30.0, 1.0)
    pai.at(t + 0.3, 0.2, expr="shock")
    nose_y = G - 30 - 394 * S0 * 1.08
    brs.at(t, 0, x=1010, y=nose_y - 18, s=0.8, a=0.0)
    brs.at(t + 1.2, 0.3, "back", a=1.0)
    put(bt2, t, 1180, G + 60, s=0.7, expr="cry", nose=0.0)
    put(let, t, 960, G + 60, s=0.7, expr="joy", flip=1)
    put(fis, t, 1400, G + 60, s=0.7, expr="neutral", flip=-1, hold=hold_ruler, armR=150, elbR=0)
    laugh(let, t + 1.0, BLACK, point=1)
    CAST = ["pai", "beto_terno", "leticia", "fiscal"]
    sh(t, t + 1.35, "city", (-60, nose_y + 140, 1.15), (900, nose_y + 200, 0.9), cast=CAST, props=["birds"])
    sh(t + 1.35, BLACK, "city", (1180, G - 330, 1.45), (1180, G - 330, 1.6), cast=CAST, props=["birds"])
    ui(tag(t + 0.05, t + 1.3, "\"PROMETO NUNCA MAIS MENTIR!\""), tag(t + 1.4, BLACK, "NARIZ: +3 KM"))
    bang(t + 0.4, 0.1, 20)
    sfx((t + 1.3, "laugh_crowd", 0.7))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))))

    # ===================================================================== captions: one word at a time
    words = [(x[0].strip('"'), x[1]) for ln in LN for x in ln["words"]]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[3] + 4.0, "epic"), (B0[6], "light"), (B0[12], "epic"), (B0[14], "light")]


def make_music(path, dur):
    V.SECTIONS = SECTIONS
    V.make_music(path, dur)


def check(film):
    long_ = [(round(a, 2), round(b - a, 2)) for a, b in film.cuts if b - a > 3.0]
    assert not long_, "shots over 3 s: %s" % long_
    BT.CLIP, BT.B0, BT.B1 = CLIP, B0, B1
    BT.check(film)


def main():
    film = build()
    if "--check" in sys.argv:
        check(film)
        return
    check_only = [(a, b) for a, b in film.cuts if b - a > 3.0]
    assert not check_only, check_only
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
