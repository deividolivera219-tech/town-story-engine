"""'Beto descobriu os segredos de todo mundo espirrando!' (Beto, his dad and mom, a teacher, a neighbour, a
businessman, a policeman, a stranger, the police).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/espirro/audio/el_raw.mp3), long pauses
trimmed and played 1.202x so it fits 2:02 (narracao_original.mp3), no word cut.
The body swap: bodies never change; a name tag over the head says who is inside now (soul key in the pose), and
the personality (expressions) goes with the soul. New: sneeze and swap effects, the police station inside, the
phone messages, the police screen, the notebook of secrets, the clothespin.

python -m toon2d.nariz_voice espirro && python -m toon2d.beto_voice espirro   word timings
python -m toon2d.espirro --check                                              check_*.jpg (one tile per shot)
python -m toon2d.espirro                                                      out.mp4
"""
import copy
import json
import math
import os
import random
import subprocess
import sys
import time

import skia

from . import character as ch
from . import engine as E
from . import scenes as S
from . import scenes2 as S2
from . import scenes3 as s3
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN  # noqa: F401  (registers avenida, praca, escola, quarto...)
from . import pensamentos as PS
from . import monstro as MS
from .engine import Film, render
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle, col
from .vingadores import REST, ARMS_UP, FISTS, POINT, THINK, close, xclose, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "espirro")
G = S.FLOOR
X0, X1 = S.X0, S.X1

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END, BLACK, LN = TM["duration"], TM["black"], TM["lines"]


def w(i, k=0):
    return LN[i]["words"][k][1]


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [BLACK]

SOULS = ["", "BETO", "PAI", "HOMEM", "SENHORA", "?", "FILHO", "LADRÃO", "MOÇA", "DESCONHECIDO", "PROFESSOR",
         "VIZINHO", "EMPRESÁRIO", "POLICIAL"]
SOUL = {n: i for i, n in enumerate(SOULS)}


# =========================================================================== who is inside (head hook)
def soul_hook(orig=None):
    def hook(c, look, p, x, y, R):
        if orig:
            orig(c, look, p, x, y, R)
        if p.get("clip", 0.0) > 0.5:                                         # clothespin on the nose
            shape(c, rrect_path(x - 16, y + R * 0.02, 32, R * 0.5, 8), 0xE2453C, w=5)
            c.drawLine(x - 12, y + R * 0.3, x + 12, y + R * 0.3, stroke(0xC9CFD6, 6))
        k = int(round(p.get("soul", 0.0)))
        if k <= 0:
            return
        lbl = SOULS[k]
        c.save()
        if p.get("flip", 1) < 0:                                             # keep the text readable
            c.translate(x, 0)
            c.scale(-1, 1)
            c.translate(-x, 0)
        bw = 46 + len(lbl) * 30
        ty = y - R * 1.75
        color = 0x3FA34D if lbl == "BETO" else 0x2F5DA8 if lbl == "POLICIAL" else 0x7048C8
        shape(c, rrect_path(x - bw / 2, ty - 40, bw, 72, 30), color, w=6)
        shape(c, poly_path([(x - 18, ty + 30), (x + 18, ty + 30), (x, ty + 56)]), color, w=0)
        text(c, lbl, x, ty + 14, 46, 0xFFFFFF)
        c.restore()
    return hook


def looks():
    L = MS.looks()
    L["mae_beto"] = ch.Look(skin="light", shirt=0x4DABF7, pants=0x4DABF7, shoes=0xFFFFFF, hair=0x6B3A1E,
                            hair_style="bun", dress=0x4DABF7, eyes=0x4A2A14, extras=("blush",), height=1.18)
    L["senhora"] = ch.Look(skin="light", shirt=0x9775FA, pants=0x9775FA, shoes=0x5A3A2A, hair=0xDADADA,
                           hair_style="bun", dress=0x9775FA, eyes=0x3A2A20, extras=("glasses",), height=1.1)
    L["professor"] = ch.Look(skin="tan", shirt=0x8C6E54, pants=0x4A4A5A, shoes=0x2A2A2A, hair=0x9A9A9A,
                             hair_style="short", eyes=0x2A1A10, extras=("glasses", "tie"), height=1.18)
    L["empresario"] = ch.Look(skin="light", shirt=0x1C1C24, sleeve=0x1C1C24, pants=0x1C1C24, shoes=0x111111,
                              hair=0x2A1A10, hair_style="short", eyes=0x2A1A10, extras=("tie",), height=1.2, width=1.1)
    L["desconhecido"] = ch.Look(skin="tan", shirt=0x6E7484, sleeve=0x6E7484, pants=0x2E3240, shoes=0x2A2A2A,
                                hair=0x15110F, hair_style="short", eyes=0x2A1A10, extras=("mustache",), height=1.15)
    L["ladrao"] = ch.Look(skin="light", shirt=0x222222, pants=0x222222, shoes=0x111111, hair=0x111111,
                          hair_style="short", eyes=0x2A1A10, extras=("mustache",), height=1.12)
    L["policial3"] = copy.copy(L["policial"])
    L["policial3"].skin = ch.SKIN["light"]
    for k in list(L):
        L[k] = copy.copy(L[k])
        L[k].fx = dict(L[k].fx, head=soul_hook(L[k].fx.get("head")))
    return L


LOOKS = looks()


# =========================================================================== effects
def fx_atchim(c, u, x, y, s=1.0, d=1, seed=3):
    """The sneeze: a spray of drops and a puff, toward d (+1 right, -1 left)."""
    rr = random.Random(seed)
    for j in range(22):
        a = rr.uniform(-0.5, 0.5)
        v = rr.uniform(300, 900) * s
        px, py = x + d * math.cos(a) * v * u, y + math.sin(a) * v * u + 200 * u * u * s
        c.drawCircle(px, py, rr.uniform(5, 13) * s * (1 - u * 0.5), fill(0xBFE6FF, int(230 * (1 - u))))
    for j in range(5):
        r = (60 + 70 * u) * s
        c.drawCircle(x + d * (80 + j * 60) * s * (0.4 + u), y + (j % 2 - 0.5) * 50 * s, r * (1 - j * 0.12),
                     fill(0xFFFFFF, int(150 * (1 - u))))


def fx_troca(c, u, x, y, s=1.0, x2=0.0, y2=0.0):
    """Two souls flying past each other between two heads, with a magic ring at both ends."""
    for (ax, ay, bx, by, cc, sd) in ((x, y, x2, y2, 0x7CF0FF, 1), (x2, y2, x, y, 0xFFB3F0, -1)):
        for k in range(6):
            v = max(0.0, min(1.0, u * 1.3 - k * 0.05))
            mx, my = (ax + bx) / 2, (ay + by) / 2 - sd * 260 * s
            px = (1 - v) ** 2 * ax + 2 * (1 - v) * v * mx + v * v * bx
            py = (1 - v) ** 2 * ay + 2 * (1 - v) * v * my + v * v * by
            c.drawCircle(px, py, (34 - k * 5) * s, fill(cc, int(230 * (1 - k / 6) * (1 - u * 0.6))))
        E._star4(c, ax, ay, 70 * s * (1 - u), 0xFFFFFF, int(255 * (1 - u)))
    for (ex, ey) in ((x, y), (x2, y2)):
        c.drawCircle(ex, ey, 60 * s + 260 * s * u, stroke(0xB46BFF, 14 * (1 - u) + 1, a=int(255 * (1 - u))))


E.FX.update(atchim=fx_atchim, troca=fx_troca)


def flash(t0, d=0.25, color=0xFFFFFF):
    def fn(c, t):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(color, int(230 * max(0.0, 1 - (t - t0) / d))))
    return (t0, t0 + d, fn)


def flashback(t0, t1):
    def fn(c, t):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x8A6A3A, 70))
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 960), 1150, [col(0x000000, 0), col(0x2A1A08, 170)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), g)
        shape(c, rrect_path(40, 1640, 380, 76, 20), 0x2A1A08, w=0)
        text(c, "ANTIGAMENTE", 230, 1694, 44, 0xFFE9B0)
    return (t0, t1, fn)


def suspense(t0, t1):
    def fn(c, t):
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 900), 1000, [col(0x000000, 0), col(0x0A0A20, 190)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), g)
    return (t0, t1, fn)


def celular_tela(t0, t1):
    """Dad's phone: messages from another woman."""
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.25)
        c.save()
        c.translate(540, 920)
        c.scale(u, u)
        shape(c, rrect_path(-330, -560, 660, 1120, 70), 0x1E1E24, w=10)
        c.drawRect(skia.Rect.MakeLTRB(-290, -480, 290, 480), fill(0xF2F4F8))
        c.drawRect(skia.Rect.MakeLTRB(-290, -480, 290, -350), fill(0xFF6FA8))
        circle(c, -210, -415, 40, 0xFFD6E6, w=4)
        ch._heart(c, -210, -415, 22, 0xE2453C)
        text(c, "AMORZINHO", 40, -398, 50, 0xFFFFFF)
        msgs = [("Saudade de você, gato!", 0.3), ("Hoje às 8, no lugar de sempre?", 0.7),
                ("Sua esposa não pode saber!", 1.1)]
        for j, (m, ts) in enumerate(msgs):
            if t - t0 < ts:
                continue
            yy = -270 + j * 200
            shape(c, rrect_path(-260, yy - 60, 500, 120, 30), 0xFFD6E6, w=4)
            text(c, m, -10, yy + 14, 34, 0x2A1A2A)
        ch._heart(c, 180, 300, 50, 0xE2453C)
        c.restore()
    return (t0, t1, fn)


def tela_policia(t0, t1):
    """The police computer: the report against Beto."""
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.2)
        c.save()
        c.translate(540, 900)
        c.scale(u, u)
        shape(c, rrect_path(-470, -420, 940, 760, 24), 0x2E3240, w=10)
        c.drawRect(skia.Rect.MakeLTRB(-430, -380, 430, 300), fill(0x0E2A4A))
        shape(c, rrect_path(-430, -380, 860, 90, 0), 0xE2453C, w=0)
        text(c, "DENÚNCIA URGENTE", 0, -318, 54, 0xFFFFFF)
        shape(c, rrect_path(-400, -260, 300, 360, 12), 0xBFE3F7, w=5)
        ch.draw(c, LOOKS["beto"], dict(ch.POSE, x=-250, y=200, s=0.55, expr="smug"), 0.0)
        for j, (k, v) in enumerate((("NOME:", "BETO"), ("CRIME:", "ESPIRRAR DE"), ("", "PROPÓSITO"),
                                    ("TROCAS:", "137"))):
            text(c, k, -40, -200 + j * 80, 40, 0x8FD3F5, center=False)
            text(c, v, 120, -200 + j * 80, 40, 0xFFFFFF, center=False)
        if int((t - t0) * 4) % 2 == 0:
            shape(c, rrect_path(-300, 160, 600, 100, 20), 0xE2453C, w=5)
            text(c, "PROCURADO!", 0, 230, 60, 0xFFFFFF)
        c.restore()
    return (t0, t1, fn)


def caderno_tela(t0, t1):
    """Beto's notebook of secrets, found by the stranger."""
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.25)
        c.save()
        c.translate(540, 900)
        c.scale(u, u)
        c.rotate(-3)
        shape(c, rrect_path(-420, -560, 840, 1060, 16), 0xFFFDF2, w=8)
        for j in range(12):
            c.drawLine(-380, -400 + j * 75, 380, -400 + j * 75, stroke(0xBFD9F2, 3))
        c.drawLine(-300, -560, -300, 500, stroke(0xF2A0A0, 4))
        text(c, "SEGREDOS DA CIDADE", 40, -450, 56, 0xE2453C)
        for j, m in enumerate(("PAI: TRAI A MÃE", "PROFESSOR: COLA NA PROVA", "VIZINHO: USA PERUCA",
                               "EMPRESÁRIO: FALIDO", "POLICIAL: MEDO DO ESCURO")):
            if t - t0 > 0.2 + j * 0.2:
                text(c, m, -270, -330 + j * 150, 44, 0x2F5DA8, center=False)
        text(c, "ASS: BETO", 150, 440, 50, 0x2F5DA8)
        c.restore()
    return (t0, t1, fn)


# =========================================================================== props and sets
def placa(c, x, y, s=1.0):
    """'Sneezing forbidden' street sign."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-14, -760, 28, 760, 10), 0x7A808C, w=5)
    shape(c, rrect_path(-230, -1020, 460, 300, 24), 0xFFFFFF, w=8)
    circle(c, 0, -930, 70, 0xFFFFFF, w=0)
    c.drawCircle(0, -930, 70, stroke(0xE2453C, 16))
    shape(c, ellipse_path(0, -930, 26, 34), 0xF6C9A4, w=5)                   # a nose
    for k in range(4):
        c.drawCircle(40 + k * 14, -930 + (k % 2) * 16 - 8, 6, fill(0x7CC8F0))
    c.drawLine(-50, -980, 50, -880, stroke(0xE2453C, 14))
    text(c, "PROIBIDO ESPIRRAR!", 0, -790, 40, 0xE2453C)
    c.restore()


def mesa(c, x, y, s=1.0):
    """Dinner table seen from the front, food on it."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-520, -260, 1040, 60, 12), 0xFFFFFF, w=7, k=0.05)
    c.drawPath(poly_path([(-520, -200), (520, -200), (480, -60), (-480, -60)]), fill(0xE8F0FF))
    c.drawPath(poly_path([(-520, -200), (520, -200), (480, -60), (-480, -60)]), stroke(INK, 7))
    for lx in (-440, 420):
        shape(c, rrect_path(lx, -60, 24, 60, 6), 0x8B5A3C, w=4)
    for px in (-340, 0, 340):
        c.drawOval(skia.Rect.MakeLTRB(px - 90, -290, px + 90, -250), fill(0xFFFFFF))
        c.drawOval(skia.Rect.MakeLTRB(px - 90, -290, px + 90, -250), stroke(INK, 5))
        shape(c, ellipse_path(px, -284, 50, 18), 0xE8A84A, w=4)
    shape(c, rrect_path(-170, -330, 70, 80, 12), 0xE2453C, w=4)              # ketchup / juice
    shape(c, rrect_path(140, -340, 60, 90, 12), 0xFFD23C, w=4)
    c.restore()


def pimenta(c, x, y):
    shape(c, rrect_path(x - 22, y - 90, 44, 90, 12), 0xF2F2F2, w=5)
    shape(c, rrect_path(x - 24, y - 112, 48, 30, 10), 0xE2453C, w=5)
    for k in range(3):
        c.drawCircle(x - 10 + k * 10, y - 104, 3, fill(INK))
    text(c, "P", x, y - 28, 34, 0xE2453C)


def dinheiro(c, x, y):
    for k in range(5):
        c.save()
        c.translate(x, y - 50)
        c.rotate(-30 + k * 15)
        shape(c, rrect_path(-30, -110, 60, 110, 6), 0x5FBF6A, w=4)
        text(c, "$", 0, -40, 40, 0x2E7D32)
        c.restore()


def caderno(c, x, y):
    shape(c, rrect_path(x - 60, y - 140, 120, 150, 8), 0xE2453C, w=5)
    text(c, "SEGREDOS", x, y - 60, 20, 0xFFFFFF)


def carteira(c, x, y):
    shape(c, rrect_path(x - 70, y - 60, 140, 70, 10), 0x6B4A2A, w=5)
    shape(c, rrect_path(x - 60, y - 52, 120, 50, 8), 0x3A2A1A, w=3)
    E._star4(c, x + 40, y - 100, 20, 0xBFE6FF)


def pasta(c, x, y):
    shape(c, rrect_path(x - 80, y - 120, 160, 120, 8), 0xE8C15A, w=5)
    shape(c, rrect_path(x - 60, y - 80, 120, 36, 6), 0xE2453C, w=3)
    text(c, "SECRETO", x, y - 54, 22, 0xFFFFFF)


def gabarito(c, x, y):
    shape(c, rrect_path(x - 60, y - 150, 120, 150, 6), 0xFFFFFF, w=4)
    text(c, "GABARITO", x, y - 120, 18, 0xE2453C)
    for k in range(4):
        c.drawLine(x - 40, y - 90 + k * 22, x + 40, y - 90 + k * 22, stroke(0x2F5DA8, 4))


def celular(c, x, y):
    s3.phone(c, x, y, 1)


def delegacia_dentro(c):
    """Inside the police station: desk with a computer, the board of illegal swaps."""
    S._vgrad(c, X0, -900, X1, G, 0xC9D8E8, 0xB3C6DA)
    S._vgrad(c, X0, 1060, X1, G, 0x4A5A78, 0x3E4C68)
    c.drawRect(skia.Rect.MakeLTRB(X0, 1048, X1, 1072), fill(0xFFFFFF))
    shape(c, rrect_path(140, 300, 560, 130, 18), 0x2F5DA8, w=7)
    text(c, "DELEGACIA", 420, 395, 80, 0xFFFFFF)
    shape(c, rrect_path(820, 380, 600, 520, 12), 0xC99A62, w=8)              # board
    shape(c, rrect_path(845, 405, 550, 470, 6), 0xF2E3C8, w=0)
    text(c, "TROCAS ILEGAIS", 1120, 470, 50, 0xE2453C)
    rr = random.Random(5)
    pts = [(rr.uniform(880, 1360), rr.uniform(520, 840)) for _ in range(8)]
    for a, b in zip(pts, pts[1:]):
        c.drawLine(a[0], a[1], b[0], b[1], stroke(0xE2453C, 4))
    for p in pts:
        shape(c, rrect_path(p[0] - 36, p[1] - 30, 72, 60, 4), 0xFFFFFF, w=3)
        circle(c, p[0], p[1] - 28, 9, 0xE2453C, w=3)
    shape(c, rrect_path(-460, 900, 520, 170, 10), 0x8B5A3C, w=7, k=0.1)       # desk + computer
    shape(c, rrect_path(-340, 700, 260, 190, 10), 0x2E3240, w=6)
    shape(c, rrect_path(-320, 720, 220, 150, 6), 0x8FD3F5, w=0)
    _floor(c, 0x8C93A3)


def _floor(c, color):
    S._vgrad(c, X0, G, X1, 2700, color, color)
    for y in range(G + 60, 2700, 90):
        c.drawLine(X0, y, X1, y, stroke(0x000000, 3, a=40))


S.SCENES.update(delegacia_dentro=delegacia_dentro)


# =========================================================================== the film
def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    PEOPLE = ["beto", "pai", "mae_beto", "senhora", "professor", "homem", "empresario", "desconhecido", "ladrao",
              "policial", "policial2", "policial3", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G, soul=0.0, clip=0.0) for n in PEOPLE}
    bet, pai, mae = A["beto"], A["pai"], A["mae_beto"]
    po1, po2, po3 = A["policial"], A["policial2"], A["policial3"]
    H = {n: LOOKS[n].height for n in PEOPLE}

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        kw.setdefault("soul", 0.0)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def hide(*aa, t):
        for a in aa:
            a.at(t, 0, x=-3000)

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease", front=None):
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e, front=front)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def hd(n, x, y=G, s=1.0):
        return x, y - 414 * s * H[n]

    def run(a, t0, t1, x1):
        a.at(t0, t1 - t0, "lin", x=x1)
        a.moves.append((t0, t1, "run"))

    def steps(t0, t1, gap=0.13, g=0.4):
        k = 0
        while t0 + k * gap < t1:
            sfx((t0 + k * gap, "step_concrete", g))
            k += 1

    def sneeze(n, t, x, y=G, s=1.0, d=1, big=False, pw=True):
        """Wind-up, then ATCHIM at t (spray toward d)."""
        a = A[n]
        a.at(t - 0.4, 0.3, squash=1.07, lean=-12 * d, expr="effort", looky=-0.4)
        a.at(t, 0.07, "out", lean=22 * d, squash=0.9, expr="shock", looky=0.0)
        a.at(t + 0.3, 0.2, lean=0, squash=1.0)
        hx, hy = hd(n, x, y, s)
        f.effect(t, "atchim", 0.7, x=hx + d * 60 * s, y=hy + 40 * s, s=s * (1.4 if big else 1.0), d=d)
        sfx((t - 0.35, "rise", 0.25), (t, "puf", 0.8), (t + 0.02, "whoosh", 0.6))
        if pw:
            ui(pow_(t, t + 0.7, "ATCHIM!"))
        if big:
            f.shake(t, 0.4, 24)

    def swap(t, n1, xy1, soul1, n2, xy2, soul2, s=1.0):
        """Souls cross between two heads at t; afterwards each body shows who is inside."""
        f.effect(t, "troca", 0.6, x=xy1[0], y=xy1[1], x2=xy2[0], y2=xy2[1], s=s)
        A[n1].at(t + 0.3, 0, soul=SOUL[soul1])
        A[n2].at(t + 0.3, 0, soul=SOUL[soul2])
        sfx((t, "zap", 0.6), (t + 0.1, "sparkle", 0.6))

    pl = f.prop("placa", placa, x=-3000, y=G - 40, s=1.0, z=-80)
    pl2 = f.prop("placa2", placa, x=-3000, y=G - 40, s=1.0, z=-80)
    me = f.prop("mesa", mesa, x=540, y=G + 170, s=1.0, z=100)
    pr = f.prop("predio", MS.predio, x=-3000, y=G - 100, s=1.0, siren=0.0, z=-500)
    pr.at(0, END, "lin", siren=END * 2)
    car = f.prop("carro", MS.carro_pol, x=-3000, y=G + 40, s=1.0, flip=1, siren=0.0, z=-40)
    car.at(0, END, "lin", siren=END * 2)
    car2 = f.prop("carro2", MS.carro_pol, x=-3000, y=G + 40, s=1.0, flip=-1, siren=0.0, z=-40)
    car2.at(0, END, "lin", siren=END * 2)
    gr = f.prop("grades", MS.grades, x=540, y=G + 40, s=1.0, z=300)
    bulb = f.prop("bulb", S2.bulb, x=-3000, y=0, s=1.0, z=900)

    # ===================================================================== 1. the rule (0 .. 7.37)
    t = 0.0                                                                    # a man sneezes: swap with a lady
    put(A["e2"], t, 320, G + 20, expr="smile", flip=1)
    put(A["senhora"], t, 760, G, expr="happy", flip=-1)
    sneeze("e2", 0.35, 320, G + 20, d=1, big=True)
    swap(0.6, "e2", hd("e2", 320), "SENHORA", "senhora", hd("senhora", 760), "HOMEM")
    A["e2"].at(0.95, 0.15, expr="shock", armL=150, elbL=150, armR=150, elbR=150)
    A["senhora"].at(0.95, 0.15, expr="shock", **ARMS_UP)
    ui(flash(0.6, 0.25))
    sh(t, w(0, 7) - 0.12, "praca", (540, G - 470, 1.15), (540, G - 470, 1.22), cast=["e2", "senhora"])
    ui(rule(0.05, w(0, 7) - 0.12, "QUEM ESPIRRA TROCA DE CORPO COM ALGUÉM ALEATÓRIO!"))
    t = w(0, 7) - 0.12                                                         # the lady's body, a man inside
    put(A["senhora"], t, 540, G, expr="angry", soul=SOUL["HOMEM"], **ARMS_UP)
    A["senhora"].at(t + 0.4, 0.2, expr="effort", armL=95, elbL=-100, armR=95, elbR=-100, buff=0.5)
    sh(t, w(0, 12) - 0.12, "praca", (540, G - 560, 1.6), (540, G - 560, 1.7), cast=["senhora"])
    ui(tag(t + 0.4, w(0, 12) - 0.12, "TROCARAM DE CORPO!"))
    sfx((t + 0.4, "laugh_crowd", 0.5))
    t = w(0, 12) - 0.12                                                        # anyone in town, instantly
    put(A["e5"], t, 150, G + 60, expr="smile", flip=1)
    put(A["e8"], t, 1000, G - 120, expr="happy", flip=-1, s=0.85)
    put(A["e3"], t, 560, G - 60, expr="smile", flip=1)
    sneeze("e5", t + 0.35, 150, G + 60, d=1)
    swap(t + 0.6, "e5", hd("e5", 150, G + 60), "?", "e8", hd("e8", 1000, G - 120, 0.85), "?", s=1.0)
    A["e5"].at(t + 0.9, 0.15, expr="shock")
    A["e8"].at(t + 0.9, 0.15, expr="shock", **ARMS_UP)
    sh(t, w(0, 17) - 0.12, "avenida", (580, G - 520, 0.85), (580, G - 520, 0.9), cast=["e5", "e8", "e3"])
    ui(tag(t + 0.6, B1[0], "NA HORA! INSTANTÂNEO!"), flash(t + 0.6, 0.2))
    t = w(0, 17) - 0.12
    put(A["e8"], t, 540, G, expr="shock", soul=SOUL["?"], armL=150, elbL=150, armR=150, elbR=150, shake=0.6)
    sh(t, B1[0], "avenida", (540, G - 560, 1.7), (540, G - 560, 1.85), cast=["e8"])
    sfx((t + 0.2, "ui_error", 0.4))
    hide(*(A[n] for n in ("e2", "senhora", "e5", "e8", "e3")), t=B1[0])

    # ===================================================================== 2. back then: chaos (7.37 .. 18.85)
    t = B0[1]
    for n, x0, x1, sl in (("e1", -200, 1200, "?"), ("e4", 1300, -100, "?"), ("e6", 200, 900, "?"),
                          ("e7", 900, 100, "?")):
        put(A[n], t, x0, G + rnd(n), expr="shock", flip=(1 if x1 > x0 else -1), soul=SOUL[sl], **ARMS_UP)
        run(A[n], t, B1[1], x1)
    sh(t, w(1, 3) - 0.12, "avenida", (540, G - 560, 0.8), (540, G - 560, 0.86), cast=["e1", "e4", "e6", "e7"])
    ui(flashback(t, B1[2]))
    steps(t, B1[1], 0.1, 0.4)
    sfx((t + 0.2, "laugh_crowd", 0.3))
    t = w(1, 3) - 0.12                                                         # bumping into each other
    put(A["e1"], t, 300, G, expr="shock", flip=1, soul=SOUL["?"])
    put(A["e7"], t, 800, G, expr="shock", flip=-1, soul=SOUL["?"])
    run(A["e1"], t, t + 0.5, 480)
    run(A["e7"], t, t + 0.5, 620)
    for a, sd in ((A["e1"], -1), (A["e7"], 1)):
        a.at(t + 0.5, 0.2, "out", lean=sd * 30, expr="dizzy", x=(380 if sd < 0 else 720))
    f.effect(t + 0.5, "stars", 1.0, x=550, y=G - 470, s=0.9)
    sh(t, B1[1], "avenida", (540, G - 500, 1.25), (540, G - 500, 1.3), cast=["e1", "e7"])
    ui(pow_(t + 0.5, B1[1], "CONFUSÃO!"))
    sfx((t + 0.5, "hit_soft", 0.8))
    hide(*(A[n] for n in ("e1", "e4", "e6", "e7")), t=B1[1])
    t = B0[2]                                                                  # waking up in a stranger's body
    put(A["e7"], t, 540, G, expr="sad", blink=1.0, soul=SOUL["?"], **ARMS_UP)
    A["e7"].at(t + 0.9, 0.15, blink=0.0, expr="shock", armL=150, elbL=150, armR=150, elbR=150, shake=0.6)
    sh(t, w(2, 6) - 0.12, "room", (540, G - 520, 1.4), (540, G - 520, 1.5), cast=["e7"])
    ui(tag(t + 0.9, w(2, 6) - 0.12, "ACORDOU EM OUTRO CORPO!"))
    sfx((t + 0.9, "ui_error", 0.5))
    t = w(2, 6) - 0.12                                                         # dads and sons
    put(A["homem"], t, 360, G, expr="cry", flip=1, soul=SOUL["FILHO"], **ARMS_UP)
    put(A["e6"], t, 740, G, expr="angry", flip=-1, soul=SOUL["PAI"], **FISTS)
    A["homem"].at(t + 0.2, 1.5, "lin", jump=0)
    for k in range(5):
        A["homem"].at(t + k * 0.3, 0.15, jump=(40 if k % 2 == 0 else 0))
    sh(t, w(2, 12) - 0.12, "room", (540, G - 520, 1.1), (540, G - 520, 1.15), cast=["homem", "e6"])
    ui(tag(t + 0.2, w(2, 12) - 0.12, "PAI E FILHO TROCADOS!"))
    sfx((t + 0.3, "laugh_crowd", 0.4))
    t = w(2, 12) - 0.12                                                        # a thief sneezes in front of the police
    put(A["ladrao"], t, 420, G + 20, expr="smug", flip=1)
    put(A["e4"], t, 160, G - 40, expr="happy", flip=1)
    put(po1, t, 950, G, expr="angry", flip=-1, **POINT)
    sneeze("ladrao", t + 0.45, 420, G + 20, d=-1)
    swap(t + 0.75, "ladrao", hd("ladrao", 420, G + 20), "MOÇA", "e4", hd("e4", 160, G - 40), "LADRÃO")
    A["ladrao"].at(t + 1.1, 0.15, expr="shock", **ARMS_UP)
    A["e4"].at(t + 1.1, 0.15, expr="smug")
    sh(t, w(2, 17) - 0.12, "bairro", (540, G - 500, 0.95), (540, G - 500, 1.0), cast=["ladrao", "e4", "policial"])
    t = w(2, 17) - 0.12                                                        # the thief walks away in her body
    put(A["e4"], t, 300, G - 20, expr="smug", flip=-1, soul=SOUL["LADRÃO"])
    A["e4"].walk(t, B1[2], 0)
    put(A["ladrao"], t, 620, G + 20, expr="cry", flip=1, soul=SOUL["MOÇA"], **ARMS_UP)
    put(po1, t, 860, G, expr="angry", flip=-1, armR=70, elbR=-30, hold=MS.algemas)
    po1.walk(t, t + 0.6, 760)
    sh(t, B1[2], "bairro", (540, G - 500, 1.0), (500, G - 500, 1.04), cast=["e4", "ladrao", "policial"])
    ui(tag(t + 0.1, B1[2], "O LADRÃO ESCAPOU!"))
    sfx((t + 0.7, "metal", 0.6))
    hide(A["e4"], A["ladrao"], A["homem"], A["e6"], A["e7"], t=B1[2])

    # ===================================================================== 3. a crime (18.85 .. 25.82)
    t = B0[3]
    pl.at(t, 0, x=760, y=G - 30)
    put(A["e3"], t, 100, G + 60, expr="worried", flip=1)
    A["e3"].walk(t, B1[3] - 4.2, 380)
    sh(t, w(3, 7) - 0.12, "avenida", (640, G - 640, 0.95), (640, G - 700, 0.9), cast=["e3"], props=["placa"])
    ui(rule(t + 0.05, B1[3], "ESPIRRAR VIROU CRIME! QUEM ESPIRRA DE PROPÓSITO VAI PRESO!"))
    t = w(3, 7) - 0.12                                                         # someone sneezes on purpose: arrested
    put(A["e1"], t, 400, G + 20, expr="smug", flip=1, armR=150, elbR=120, hold=pimenta)
    sneeze("e1", t + 0.5, 400, G + 20, d=1, pw=False)
    put(po1, t, 1100, G, expr="angry", flip=-1)
    run(po1, t + 0.9, t + 1.5, 640)
    po1.at(t + 1.5, 0.1, armR=70, elbR=-30, hold=MS.algemas)
    A["e1"].at(t + 1.0, 0.15, expr="shock", hold=None, **ARMS_UP)
    sh(t, w(3, 13) - 0.12, "avenida", (640, G - 500, 1.0), (640, G - 500, 1.05), cast=["e1", "policial"])
    ui(pow_(t + 1.55, w(3, 13) - 0.12, "PRESO!"))
    sfx((t + 1.55, "metal", 0.8))
    t = w(3, 13) - 0.12
    put(A["e1"], t, 520, G + 20, expr="cry", flip=1, armL=-20, elbL=0, armR=-20, elbR=0, hold=MS.algemas)
    put(po1, t, 320, G, expr="angry", flip=1)
    put(po2, t, 740, G, expr="angry", flip=-1)
    car.at(t, 0, x=1100, y=G + 40)
    for a in (A["e1"], po1, po2):
        a.walk(t + 0.4, B1[3], a.value(t)["x"] + 280)
    pl2.at(t, 0, x=-120, y=G - 30)
    sh(t, B1[3], "avenida", (620, G - 540, 0.9), (720, G - 540, 0.92), cast=["e1", "policial", "policial2"],
       props=["carro", "placa2"])
    hide(A["e1"], po1, po2, A["e3"], t=B1[3])
    car.at(B1[3], 0, x=-3000)

    # ===================================================================== 4. Beto (25.82 .. 33.39)
    t = B0[4]
    pl.at(t, 0, x=880, y=G - 30)
    put(bet, t, 100, G + 40, expr="smug", flip=1)
    bet.walk(t, B1[4], 480)
    sh(t, B1[4], "praca", (480, G - 520, 1.05), (520, G - 520, 1.1), cast=["beto"], props=["placa"])
    ui(name(w(4, 3) - 0.1, B1[4] + 0.4, "BETO"))
    sfx((w(4, 3), "ding", 0.5))
    t = B0[5]                                                                  # 'what an exaggerated law'
    put(bet, t, 380, G + 40, expr="smug", flip=1, lookx=1.0, looky=-0.5, **POINT)
    bet.talk(t + 0.1, w(5, 6) - 0.2)
    pl.at(t, 0, x=800, y=G - 30)
    sh(t, w(5, 6) - 0.12, "praca", (580, G - 640, 1.0), (580, G - 640, 1.05), cast=["beto"], props=["placa"])
    ui(tag(t + 0.05, w(5, 6) - 0.12, "\"QUE LEI EXAGERADA!\""))
    t = w(5, 6) - 0.12
    put(bet, t, 540, G, expr="joy", armL=110, elbL=30, armR=110, elbR=30)
    bet.talk(t, w(5, 12) - 0.2)
    sh(t, w(5, 12) - 0.12, "praca", xclose(540), push(xclose(540), 1.1), cast=["beto"])
    sfx((t + 0.2, "laugh_crowd", 0.0))
    t = w(5, 12) - 0.12
    put(bet, t, 300, G + 40, expr="smug", flip=1, armR=150, elbR=40)
    bet.walk(t + 0.3, B1[5], 600)
    sh(t, B1[5], "praca", (480, G - 520, 1.1), (520, G - 520, 1.14), cast=["beto"], props=["placa"])
    ui(tag(t + 0.05, B1[5], "\"UM ESPIRRO? GRANDE COISA!\""))
    pl.at(B1[5], 0, x=-3000)

    # ===================================================================== 5. dinner, the sneeze (33.39 .. 44.69)
    t = B0[6]
    put(pai, t, 200, G, expr="happy", flip=1)
    put(bet, t, 540, G + 10, expr="happy")
    put(mae, t, 880, G, expr="smile", flip=-1)
    for a in (pai, mae):
        a.talk(t + 0.2, t + 1.6)
    sh(t, w(6, 7) - 0.12, "kitchen", (540, G - 500, 0.95), (540, G - 500, 1.0), cast=["pai", "beto", "mae_beto"],
       props=["mesa"])
    ui(tag(t + 0.05, w(6, 7) - 0.12, "JANTAR EM FAMÍLIA"))
    t = w(6, 7) - 0.12                                                         # the itch
    put(bet, t, 540, G + 10, expr="happy", talk=0.6)
    bet.at(w(6, 11), 0.2, expr="worried", looky=-0.6)
    sh(t, w(6, 13) - 0.12, "kitchen", (540, G - 470, 1.6), (540, G - 470, 1.7), cast=["beto"], props=["mesa"])
    t = w(6, 13) - 0.12
    put(bet, t, 540, G + 10, expr="effort", looky=-0.8)
    for k in range(5):
        bet.at(t + k * 0.18, 0.09, squash=(1.05 if k % 2 == 0 else 0.97))
    sh(t, B1[6], "kitchen", xclose(540), push(xclose(540), 1.15), cast=["beto"], props=["mesa"], e="out")
    ui(pow_(t + 0.1, B1[6], "COCEIRA!"))
    sfx((t + 0.1, "tick", 0.5), (t + 0.4, "tick", 0.5))
    t = B0[7]                                                                  # holding it in
    put(bet, t, 540, G + 10, expr="effort", armR=150, elbR=150, squash=1.06, shake=0.4)
    put(pai, t, 200, G, expr="worried", flip=1, lookx=1.0)
    put(mae, t, 880, G, expr="worried", flip=-1, lookx=-1.0)
    bet.at(t, 1.0, "lin", red=1.0)
    sh(t, w(7, 3) - 0.12, "kitchen", (540, G - 500, 1.0), (540, G - 500, 1.05), cast=["pai", "beto", "mae_beto"],
       props=["mesa"])
    t = w(7, 3) - 0.12
    put(bet, t, 540, G + 10, expr="effort", armR=150, elbR=150, squash=1.1, shake=1.0)
    sh(t, B1[7], "kitchen", xclose(540), push(xclose(540), 1.2), cast=["beto"], props=["mesa"], e="lin")
    sfx((t, "rise", 0.6))
    t = B0[8]                                                                  # ATCHIM!
    put(bet, t, 540, G + 10, expr="effort", squash=1.1)
    put(pai, t, 200, G, expr="worried", flip=1, lookx=1.0)
    put(mae, t, 880, G, expr="worried", flip=-1, lookx=-1.0)
    sneeze("beto", w(8, 1), 540, G + 10, d=-1, big=True)
    sh(t, B1[8], "kitchen", (540, G - 500, 1.05), (540, G - 500, 0.95), cast=["pai", "beto", "mae_beto"],
       props=["mesa"], e="out")
    t = B0[9]                                                                  # swapped with his own dad!
    put(bet, t, 540, G + 10, expr="shock")
    put(pai, t, 200, G, expr="worried", flip=1, lookx=1.0)
    put(mae, t, 880, G, expr="shock", flip=-1, lookx=-1.0)
    swap(t + 0.15, "beto", hd("beto", 540, G + 10), "PAI", "pai", hd("pai", 200), "BETO")
    ui(flash(t + 0.15, 0.3, 0xE8D8FF))
    bet.at(t + 0.5, 0.15, expr="angry", **FISTS)                                # dad's personality now
    pai.at(t + 0.5, 0.15, expr="joy", lookx=0.0, **ARMS_UP)                     # Beto's
    sh(t, w(9, 4) - 0.12, "kitchen", (540, G - 520, 0.95), (540, G - 520, 1.0), cast=["pai", "beto", "mae_beto"],
       props=["mesa"])
    t = w(9, 4) - 0.12
    put(pai, t, 380, G, expr="shock", flip=1, soul=SOUL["BETO"], armL=110, elbL=130, armR=110, elbR=130)
    put(bet, t, 720, G + 10, expr="shock", flip=-1, soul=SOUL["PAI"])
    sh(t, B1[9], "kitchen", (550, G - 560, 1.3), (550, G - 560, 1.36), cast=["pai", "beto"], props=["mesa"])
    ui(tag(t + 0.05, B1[9], "TROCOU COM O PRÓPRIO PAI!"))

    # ===================================================================== 6. the secret (44.69 .. 53.70)
    t = B0[10]
    put(pai, t, 540, G, expr="shock", soul=SOUL["BETO"], armL=150, elbL=150, armR=150, elbR=150, shake=0.8)
    sh(t, w(10, 4) - 0.12, "kitchen", xclose(540), push(xclose(540), 1.1), cast=["pai"], props=["mesa"])
    ui(pow_(t + 0.1, w(10, 4) - 0.12, "AAAH!"))
    sfx((t + 0.1, "ui_error", 0.5))
    t = w(10, 4) - 0.12                                                        # the phone buzzes in dad's pocket
    put(pai, t, 540, G, expr="worried", soul=SOUL["BETO"], lookx=0.5, looky=0.5)
    for k in range(4):
        pai.at(t + k * 0.2, 0.1, shake=(0.5 if k % 2 == 0 else 0.0))
    sh(t, B1[10], "corredor_casa" if "corredor_casa" in S.SCENES else "room", (540, G - 520, 1.4),
       (540, G - 520, 1.45), cast=["pai"])
    ui(suspense(t, B1[12]))
    sfx((t + 0.1, "beep", 0.5), (t + 0.5, "beep", 0.5))
    t = B0[11]                                                                 # Beto (in dad's body) reads the phone
    put(pai, t, 540, G, expr="smug", soul=SOUL["BETO"], armR=110, elbR=-120, hold=celular, lookx=0.4, looky=0.4)
    sh(t, w(11, 6) - 0.12, "room", (540, G - 520, 1.5), (540, G - 520, 1.6), cast=["pai"])
    t = w(11, 6) - 0.12
    sh(t, B1[11], "room", (540, G - 520, 1.5), (540, G - 520, 1.55), cast=["pai"])
    ui(celular_tela(t, B1[11]))
    sfx((t + 0.3, "ui_pop", 0.5), (t + 0.7, "ui_pop", 0.5), (t + 1.1, "ui_pop", 0.5))
    t = B0[12]                                                                 # dad is cheating on mom
    put(pai, t, 540, G, expr="shock", soul=SOUL["BETO"], armR=110, elbR=-120, hold=celular)
    pai.at(t + 0.1, 0.15, "back", squash=1.08)
    sh(t, w(12, 3) - 0.12, "room", xclose(540), push(xclose(540), 1.25), cast=["pai"], e="out")
    ui(pow_(t + 0.1, w(12, 3) - 0.12, "TRAIÇÃO!"))
    f.shake(t + 0.1, 0.3, 18)
    sfx((t + 0.1, "boom", 0.7))
    t = w(12, 3) - 0.12                                                        # mom has no idea
    put(mae, t, 540, G, expr="happy", flip=-1)
    mae.talk(t, B1[12] - 0.2)
    sh(t, B1[12], "kitchen", (540, G - 560, 1.5), (540, G - 560, 1.55), cast=["mae_beto"], props=["mesa"])
    ui(tag(t + 0.05, B1[12], "A MÃE NÃO SABE DE NADA..."))

    # ===================================================================== 7. the bribe (53.70 .. 67.04)
    t = B0[13]                                                                 # dad (in Beto's body) pulls him aside
    put(bet, t, 300, G + 20, expr="worried", flip=1, soul=SOUL["PAI"], lookx=-0.6)
    put(pai, t, 760, G, expr="smug", flip=-1, soul=SOUL["BETO"])
    bet.walk(t, t + 0.8, 470)
    bet.at(t + 0.9, 0.2, armR=120, elbR=-110)
    bet.talk(t + 0.9, B1[13] - 0.2)
    sh(t, w(13, 5) - 0.12, "room", (540, G - 560, 1.05), (540, G - 560, 1.1), cast=["beto", "pai"])
    ui(tag(t + 0.05, w(13, 5) - 0.12, "\"PSIU! VEM CÁ!\""))
    t = w(13, 5) - 0.12                                                        # dad panics
    put(bet, t, 540, G, expr="cry", soul=SOUL["PAI"], armL=60, elbL=-120, armR=60, elbR=-120, shake=0.4)
    f.effect(t, "sweat", w(13, 14) - t, x=540, y=G - 414, s=1.0)
    sh(t, w(13, 14) - 0.12, "room", (540, G - 560, 2.3), (540, G - 560, 2.5), cast=["beto"])
    ui(tag(t + 0.05, w(13, 14) - 0.12, "\"NÃO CONTA PRA SUA MÃE!\""))
    t = w(13, 14) - 0.12                                                       # a pile of money
    put(bet, t, 380, G + 20, expr="worried", flip=1, soul=SOUL["PAI"], armR=90, elbR=-10, hold=dinheiro)
    put(pai, t, 720, G, expr="shock", flip=-1, soul=SOUL["BETO"])
    f.effect(t + 0.1, "coins", 1.0, x=540, y=G - 500, s=1.0)
    sh(t, w(13, 18) - 0.12, "room", (550, G - 540, 1.3), (550, G - 540, 1.35), cast=["beto", "pai"])
    sfx((t + 0.1, "coin", 0.7))
    t = w(13, 18) - 0.12
    put(bet, t, 380, G + 20, expr="worried", flip=1, soul=SOUL["PAI"], armR=90, elbR=-10, hold=dinheiro)
    put(pai, t, 720, G, expr="smug", flip=-1, soul=SOUL["BETO"], lookx=-0.6)
    bet.talk(t, w(13, 25))
    sh(t, B1[13], "room", (550, G - 540, 1.15), (550, G - 540, 1.2), cast=["beto", "pai"])
    ui(tag(t + 0.05, B1[13], "\"FIQUE DE BOCA FECHADA!\""))
    t = B0[14]                                                                 # deal
    put(pai, t, 540, G, expr="smug", soul=SOUL["BETO"], armR=90, elbR=-10, hold=dinheiro)
    f.effect(t, "coins", 1.2, x=540, y=G - 520, s=1.1)
    sh(t, w(14, 5) - 0.12, "room", (540, G - 520, 1.6), (540, G - 520, 1.7), cast=["pai"])
    ui(pow_(t + 0.2, w(14, 5) - 0.12, "ACEITO!"))
    sfx((t + 0.1, "coin", 0.8), (t + 0.3, "coin", 0.6))
    t = w(14, 5) - 0.12                                                        # a small sneeze: back to normal
    put(pai, t, 300, G, expr="smug", flip=1, soul=SOUL["BETO"])
    put(bet, t, 760, G + 20, expr="worried", flip=-1, soul=SOUL["PAI"])
    sneeze("pai", t + 0.35, 300, d=1, pw=False)
    swap(t + 0.6, "pai", hd("pai", 300), "", "beto", hd("beto", 760, G + 20), "")
    bet.at(t + 1.0, 0.15, expr="smug", armR=90, elbR=-10, hold=dinheiro)
    pai.at(t + 1.0, 0.15, expr="worried")
    sh(t, w(14, 9) - 0.12, "room", (540, G - 540, 1.05), (540, G - 540, 1.1), cast=["pai", "beto"])
    ui(flash(t + 0.6, 0.2))
    t = w(14, 9) - 0.12                                                        # a terrible idea (to the camera)
    put(bet, t, 540, G, expr="smug", armR=90, elbR=-10, hold=dinheiro, looky=0.0)
    bulb.at(t + 0.4, 0, x=540, y=G - 800, s=0.0)
    bulb.at(t + 0.4, 0.25, "back", s=1.2)
    sh(t, B1[14], "room", (540, G - 560, 2.0), (540, G - 560, 2.3), cast=["beto"], props=["bulb"], e="lin")
    ui(tag(t + 0.5, B1[14], "UMA IDEIA TERRÍVEL..."), suspense(t, B1[14]))
    sfx((t + 0.4, "ding", 0.8))
    bulb.at(B1[14], 0, x=-3000)

    # ===================================================================== 8. sneezing on purpose (67.04 .. 79.85)
    t = B0[15]
    put(bet, t, 540, G, expr="smug", armR=150, elbR=150, hold=pimenta)
    for k in range(4):
        bet.at(t + k * 0.3, 0.15, armR=(160 if k % 2 else 140))
    sh(t, w(15, 5) - 0.12, "quarto", (540, G - 500, 1.5), (540, G - 500, 1.6), cast=["beto"])
    ui(tag(t + 0.05, w(15, 5) - 0.12, "PIMENTA NO NARIZ..."))
    t = w(15, 5) - 0.12
    put(bet, t, 540, G, expr="smug", hold=pimenta, armR=60, elbR=-20)
    sneeze("beto", t + 0.4, 540, d=1, big=True)
    sh(t, w(15, 10) - 0.12, "quarto", (540, G - 520, 1.3), (540, G - 520, 1.36), cast=["beto"])
    t = w(15, 10) - 0.12
    put(bet, t, 540, G, expr="joy", armL=60, elbL=-120, armR=60, elbR=-120)
    sh(t, B1[15], "quarto", xclose(540), push(xclose(540), 1.1), cast=["beto"])
    ui(tag(t + 0.05, B1[15], "PLANO: DESCOBRIR SEGREDOS!"), suspense(t, B1[15]))
    t = B0[16]                                                                 # sneeze...
    put(bet, t, 540, G, expr="smug", hold=pimenta, armR=60, elbR=-20)
    sneeze("beto", t + 0.4, 540, d=1)
    sh(t, w(16, 4) - 0.12, "quarto", (540, G - 520, 1.4), (540, G - 520, 1.5), cast=["beto"])
    ui(flash(w(16, 4) - 0.2, 0.2))
    for (n, sc, t0, t1, cam, lbl, hold) in (
            ("professor", "escola", w(16, 4) - 0.12, w(16, 5) - 0.12, (540, G - 520, 1.25), "PROFESSOR", gabarito),
            ("homem", "bairro", w(16, 5) - 0.12, w(16, 6) - 0.12, (540, G - 520, 1.25), "VIZINHO", None),
            ("empresario", "avenida", w(16, 6) - 0.12, w(16, 9) - 0.12, (540, G - 540, 1.25), "EMPRESÁRIO", carteira),
            ("policial", "delegacia_dentro", w(16, 9) - 0.12, B1[16], (540, G - 540, 1.25), "POLICIAL!", pasta)):
        put(A[n], t0, 540, G, expr="joy", soul=SOUL["BETO"], armR=110, elbR=-110, hold=hold)
        A[n].at(t0 + 0.2, 0.2, expr="smug")
        sh(t0, t1, sc, cam, push(cam, 1.08), cast=[n])
        ui(pow_(t0 + 0.02, t1, lbl), flash(t0, 0.15, 0xE8D8FF))
        sfx((t0, "zap", 0.6))
    t = B0[17]                                                                 # secrets nobody should know
    put(A["empresario"], t, 540, G, expr="shock", soul=SOUL["BETO"], armR=110, elbR=-110, hold=carteira)
    sh(t, w(17, 4) - 0.12, "avenida", (540, G - 540, 1.6), (540, G - 540, 1.7), cast=["empresario"])
    ui(rule(t + 0.05, w(17, 4) - 0.12, "O EMPRESÁRIO ESTÁ FALIDO!"))
    sfx((t + 0.2, "sad", 0.5))
    t = w(17, 4) - 0.12
    put(po1, t, 540, G, expr="shock", soul=SOUL["BETO"], armR=110, elbR=-110, hold=pasta)
    po1.at(t + 0.6, 0.2, expr="joy")
    sh(t, B1[17], "delegacia_dentro", (540, G - 540, 1.6), (540, G - 540, 1.7), cast=["policial"])
    ui(rule(t + 0.05, B1[17], "O POLICIAL TEM MEDO DO ESCURO!"), suspense(B0[17], B1[17]))
    sfx((t + 0.6, "laugh_crowd", 0.3))
    hide(*(A[n] for n in ("professor", "homem", "empresario", "policial")), t=B1[17])

    # ===================================================================== 9. obsessed (79.85 .. 92.52)
    t = B0[18]                                                                 # sneezing nonstop, souls flickering
    put(bet, t, 540, G, expr="joy", hold=pimenta, armR=60, elbR=-20)
    labels = ["PROFESSOR", "VIZINHO", "EMPRESÁRIO", "POLICIAL", "?", "HOMEM", "SENHORA"]
    k = 0
    while t + 0.2 + k * 0.22 < w(18, 6) - 0.12:
        bet.at(t + 0.2 + k * 0.22, 0, soul=SOUL[labels[k % len(labels)]], squash=(1.06 if k % 2 else 0.95))
        sfx((t + 0.2 + k * 0.22, "puf", 0.4))
        k += 1
    sh(t, w(18, 6) - 0.12, "quarto", (540, G - 560, 1.35), (540, G - 560, 1.45), cast=["beto"])
    ui(pow_(t + 0.2, w(18, 6) - 0.12, "ATCHIM! ATCHIM!"))
    t = w(18, 6) - 0.12                                                        # the town in panic
    for n, x0, x1 in (("e2", -100, 1100), ("e5", 1200, 0), ("e8", 300, 900), ("senhora", 800, 200)):
        put(A[n], t, x0, G + rnd(n), expr="shock", flip=(1 if x1 > x0 else -1), soul=SOUL["?"], **ARMS_UP)
        run(A[n], t, w(18, 10) - 0.12, x1)
    for k in range(3):
        f.effect(t + 0.2 + k * 0.4, "troca", 0.5, x=200 + k * 300, y=G - 600, x2=900 - k * 250, y2=G - 450, s=0.8)
        sfx((t + 0.2 + k * 0.4, "zap", 0.4))
    sh(t, w(18, 10) - 0.12, "avenida", (540, G - 560, 0.85), (540, G - 560, 0.9), cast=["e2", "e5", "e8", "senhora"])
    steps(t, w(18, 10) - 0.12, 0.1, 0.4)
    t = w(18, 10) - 0.12                                                       # police start investigating
    hide(A["e2"], A["e5"], A["e8"], A["senhora"], t=t)
    put(po1, t, 700, G, expr="angry", flip=1, lookx=1.0, looky=-0.5, **THINK)
    put(po2, t, 1180, G + 20, expr="worried", flip=-1, lookx=-0.5, **POINT)
    sh(t, B1[18], "delegacia_dentro", (900, G - 560, 1.05), (940, G - 560, 1.1), cast=["policial", "policial2"])
    ui(tag(t + 0.05, B1[18], "POLÍCIA INVESTIGANDO..."), suspense(t, B1[18]))
    sfx((t + 0.1, "fiiiu_down", 0.4))
    t = B0[19]                                                                 # one more sneeze, near a stranger
    put(bet, t, 300, G + 40, expr="smug", flip=1, hold=pimenta, armR=60, elbR=-20)
    put(A["desconhecido"], t, 820, G - 20, expr="neutral", flip=-1)
    sneeze("beto", w(19, 4), 300, G + 40, d=1)
    sh(t, w(19, 7) - 0.12, "bairro", (560, G - 540, 1.0), (560, G - 540, 1.05), cast=["beto", "desconhecido"])
    t = w(19, 7) - 0.12
    put(bet, t, 300, G + 40, expr="smug", flip=1, armR=60, elbR=-20)
    put(A["desconhecido"], t, 820, G - 20, expr="neutral", flip=-1)
    swap(t + 0.1, "beto", hd("beto", 300, G + 40), "DESCONHECIDO", "desconhecido", hd("desconhecido", 820, G - 20),
         "BETO")
    ui(flash(t + 0.1, 0.25, 0xE8D8FF))
    bet.at(t + 0.5, 0.15, expr="shock", hold=None, armR=8, elbR=10)
    A["desconhecido"].at(t + 0.5, 0.15, expr="joy")
    sh(t, B1[19], "bairro", (560, G - 560, 1.0), (560, G - 560, 1.05), cast=["beto", "desconhecido"])
    ui(rule(t + 0.6, B1[19], "TROCOU COM UM DESCONHECIDO!"))
    t = B0[20]                                                                 # this time, something unexpected
    put(bet, t, 540, G, expr="worried", soul=SOUL["DESCONHECIDO"], lookx=0.4, looky=0.5)
    bet.at(t + 0.5, 0.2, armR=110, elbR=-120, hold=caderno)
    sh(t, w(20, 5) - 0.12, "bairro", (540, G - 520, 1.5), (540, G - 520, 1.6), cast=["beto"])
    ui(suspense(t, B1[21]))
    sfx((t + 0.5, "cloth", 0.6))
    t = w(20, 5) - 0.12
    put(bet, t, 540, G, expr="shock", soul=SOUL["DESCONHECIDO"], armR=110, elbR=-120, hold=caderno, looky=0.5)
    sh(t, B1[20], "bairro", (540, G - 620, 1.7), (540, G - 620, 1.85), cast=["beto"], e="lin")
    ui(pow_(t + 0.3, B1[20], "?!"))
    sfx((t + 0.3, "fiiiu_down", 0.4))

    # ===================================================================== 10. reported (92.52 .. 104.20)
    t = B0[21]                                                                 # he reads it all
    sh(t, w(21, 9) - 0.12, "bairro", (540, G - 520, 1.4), (540, G - 520, 1.45), cast=["beto"])
    put(bet, t, 540, G, expr="shock", soul=SOUL["DESCONHECIDO"], armR=110, elbR=-120, hold=caderno, looky=0.5)
    ui(caderno_tela(t, w(21, 9) - 0.12))
    sfx((t + 0.2, "cloth", 0.5))
    t = w(21, 9) - 0.12
    put(bet, t, 540, G, expr="angry", soul=SOUL["DESCONHECIDO"], armR=110, elbR=-120, hold=caderno)
    sh(t, w(21, 17) - 0.12, "bairro", (540, G - 620, 1.7), (540, G - 620, 1.8), cast=["beto"])
    ui(tag(t + 0.05, w(21, 17) - 0.12, "\"VOU DENUNCIAR!\""))
    t = w(21, 17) - 0.12                                                       # to the police station
    pr.at(t, 0, x=700, y=G - 100, s=0.75)
    put(bet, t, 100, G + 60, expr="angry", flip=1, soul=SOUL["DESCONHECIDO"], hold=caderno, armR=110, elbR=-120)
    bet.walk(t, B1[21], 560)
    sh(t, B1[21], "delegacia_noite", (560, G - 520, 0.9), (600, G - 520, 0.95), cast=["beto"], props=["predio"])
    steps(t, B1[21], 0.2, 0.4)
    pr.at(B1[21], 0, x=-3000)
    t = B0[22]                                                                 # meanwhile, the stranger (Beto inside)
    put(A["desconhecido"], t, 540, G, expr="joy", soul=SOUL["BETO"], armR=110, elbR=-120, hold=celular)
    A["desconhecido"].talk(t + 0.3, t + 1.4)
    sh(t, w(22, 7) - 0.12, "avenida", (540, G - 560, 1.5), (540, G - 560, 1.6), cast=["desconhecido"])
    ui(tag(t + 0.05, w(22, 7) - 0.12, "BETO NEM DESCONFIA..."))
    t = w(22, 7) - 0.12                                                        # reporting at the desk
    put(bet, t, 300, G + 20, expr="angry", flip=1, soul=SOUL["DESCONHECIDO"], hold=caderno, armR=110, elbR=-60)
    bet.talk(t, w(22, 12) - 0.2)
    put(po1, t, 760, G, expr="shock", flip=-1, lookx=-1.0)
    put(po2, t, 1020, G + 20, expr="angry", flip=-1, lookx=-1.0)
    sh(t, w(22, 12) - 0.12, "delegacia_dentro", (620, G - 540, 0.98), (620, G - 540, 1.03),
       cast=["beto", "policial", "policial2"])
    ui(rule(t + 0.05, w(22, 12) - 0.12, "\"O BETO ESPIRRA DE PROPÓSITO!\""))
    t = w(22, 12) - 0.12                                                       # the screen: WANTED
    sh(t, w(22, 14) - 0.12, "delegacia_dentro", (-210, G - 600, 1.6), (-210, G - 600, 1.7), cast=[])
    ui(tela_policia(t, w(22, 14) - 0.12))
    sfx((t + 0.1, "beep", 0.6), (t + 0.4, "ui_error", 0.6))
    t = w(22, 14) - 0.12                                                       # cars out, sirens
    put(po1, t, 300, G + 40, expr="angry", flip=1)
    put(po3, t, 80, G + 40, expr="angry", flip=1)
    run(po1, t, B1[22], 900)
    run(po3, t, B1[22], 680)
    car.at(t, 0, x=600, y=G + 40, flip=1)
    car.at(t, B1[22] - t, "lin", x=1200)
    pr.at(t, 0, x=600, y=G - 100, s=0.75)
    sh(t, B1[22], "delegacia_noite", (620, G - 520, 0.9), (700, G - 520, 0.95), cast=["policial", "policial3"],
       props=["predio", "carro"])
    sfx((t + 0.2, "fiiiu", 0.5))
    steps(t, B1[22], 0.12, 0.4)
    pr.at(B1[22], 0, x=-3000)
    car.at(B1[22], 0, x=-3000)

    # ===================================================================== 11. caught (104.20 .. end)
    t = B0[23]                                                                 # sneeze back
    put(bet, t, 300, G + 40, expr="angry", flip=1, soul=SOUL["DESCONHECIDO"])
    put(A["desconhecido"], t, 820, G - 20, expr="joy", flip=-1, soul=SOUL["BETO"])
    sneeze("desconhecido", t + 0.4, 820, G - 20, d=-1, pw=False)
    swap(t + 0.7, "beto", hd("beto", 300, G + 40), "", "desconhecido", hd("desconhecido", 820, G - 20), "")
    ui(flash(t + 0.7, 0.2, 0xE8D8FF))
    bet.at(t + 1.0, 0.15, expr="joy")
    A["desconhecido"].at(t + 1.0, 0.15, expr="angry")
    sh(t, w(23, 5) - 0.12, "bairro", (560, G - 540, 1.0), (560, G - 540, 1.05), cast=["beto", "desconhecido"])
    ui(tag(t + 0.8, w(23, 5) - 0.12, "DE VOLTA AO PRÓPRIO CORPO!"))
    hide(A["desconhecido"], t=w(23, 5) - 0.12)
    t = w(23, 5) - 0.12                                                        # whistling home
    put(bet, t, 200, G + 40, expr="smug", flip=1, armL=40, elbL=-110, armR=150, elbR=120)
    bet.walk(t, w(23, 9) - 0.12, 640)
    sh(t, w(23, 9) - 0.12, "bairro", (420, G - 540, 1.3), (560, G - 540, 1.3), cast=["beto"], e="lin")
    sfx((t + 0.2, "sparkle", 0.3))
    t = w(23, 9) - 0.12                                                        # ...the police were waiting
    put(bet, t, 540, G + 40, expr="smug", flip=1)
    bet.at(t + 0.5, 0.15, expr="shock", **ARMS_UP)
    for a, x, fl in ((po1, 150, 1), (po2, 930, -1), (po3, -80, 1)):
        put(a, t, x, G - 40, expr="angry", flip=fl, **FISTS)
    car.at(t, 0, x=1200, y=G - 40, flip=-1)
    car2.at(t, 0, x=-200, y=G - 40, flip=1)
    sh(t, B1[23], "bairro", (540, G - 520, 1.4), (540, G - 520, 0.85), cast=["beto", "policial", "policial2", "policial3"],
       props=["carro", "carro2"])
    ui(pow_(t + 0.5, B1[23], "OPA!"))
    sfx((t + 0.4, "ui_error", 0.6))
    t = B0[24]                                                                 # surrounded
    put(bet, t, 540, G + 40, expr="shock", shake=0.5, **ARMS_UP)
    for a, x0, x1, fl in ((po1, 120, 300, 1), (po2, 960, 780, -1), (po3, -100, 120, 1)):
        put(a, t, x0, G - 40, expr="angry", flip=fl, **FISTS)
        a.walk(t, w(24, 4) - 0.3, x1)
    sh(t, w(24, 4) - 0.12, "bairro", (540, G - 520, 0.95), (540, G - 520, 1.0), cast=["beto", "policial", "policial2",
                                                                                     "policial3"],
       props=["carro", "carro2"])
    ui(tag(t + 0.05, w(24, 4) - 0.12, "CERCADO!"))
    steps(t, w(24, 4) - 0.3, 0.15, 0.4)
    t = w(24, 4) - 0.12                                                        # handcuffs
    put(bet, t, 540, G + 20, expr="cry", armL=-15, elbL=0, armR=-15, elbR=0, hold=MS.algemas)
    put(po1, t, 300, G - 20, expr="angry", flip=1)
    sh(t, w(24, 8) - 0.12, "bairro", (480, G - 280, 1.9), (480, G - 260, 2.05), cast=["beto", "policial"])
    ui(pow_(t + 0.15, w(24, 8) - 0.12, "CLEC!"))
    sfx((t + 0.15, "metal", 0.9), (t + 0.3, "metal", 0.6))
    t = w(24, 8) - 0.12
    put(bet, t, 620, G + 20, expr="cry", flip=-1, armL=-15, elbL=0, armR=-15, elbR=0, hold=MS.algemas)
    put(po1, t, 300, G - 20, expr="angry", flip=1, **POINT)
    po1.talk(t + 0.1, B1[24] - 0.1)
    sh(t, B1[24], "bairro", (460, G - 540, 1.25), (460, G - 540, 1.3), cast=["beto", "policial"], props=["carro"])
    ui(tag(t + 0.05, B1[24], "\"VOCÊ ESTÁ PRESO!\""))
    t = B0[25]                                                                 # 'I only wanted to know secrets!'
    put(bet, t, 540, G + 20, expr="worried", armL=-15, elbL=0, armR=-15, elbR=0, hold=MS.algemas)
    bet.talk(t, w(25, 6) - 0.2)
    sh(t, w(25, 6) - 0.12, "bairro", xclose(540), push(xclose(540), 1.1), cast=["beto"])
    ui(tag(t + 0.05, w(25, 6) - 0.12, "\"ERA SÓ CURIOSIDADE!\""))
    t = w(25, 6) - 0.12                                                        # into the cell
    put(bet, t, 540, G, expr="sad", armL=-15, elbL=0, armR=-15, elbR=0, hold=MS.algemas)
    sh(t, w(25, 12) - 0.12, "cela", (540, G - 480, 1.2), (540, G - 480, 1.3), cast=["beto"], props=["grades"])
    sfx((t, "door_close", 0.8), (t + 0.05, "metal_heavy", 0.6))
    ui(tag(t + 0.2, w(25, 12) - 0.12, "PRESO!"))
    t = w(25, 12) - 0.12                                                       # the itch again... clothespin
    put(bet, t, 540, G, expr="effort", looky=-0.6, armL=-15, elbL=0, armR=-15, elbR=0, hold=MS.algemas)
    bet.at(t + 0.7, 0, clip=1.0)
    bet.at(t + 0.75, 0.15, expr="sad", looky=0.0)
    sh(t, BLACK, "cela", (540, G - 470, 2.0), (540, G - 470, 2.2), cast=["beto"])
    ui(pow_(t + 0.7, BLACK, "NEM PENSE!"))
    sfx((t + 0.2, "rise", 0.4), (t + 0.7, "pop", 0.8))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       rule(BLACK + 0.05, END + 1, "ESPIRRAR DE PROPÓSITO DÁ CADEIA!"))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


def rnd(n):
    """A fixed depth offset per extra, so crowds don't stand on one line."""
    return (sum(map(ord, n)) * 37) % 160 - 80


SECTIONS = [(0, "light"), (B0[10], "dark"), (B0[13], "soft"), (B0[15], "light"), (B0[17], "dark"),
            (B0[18], "light"), (B0[20], "dark"), (B0[23], "epic")]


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
