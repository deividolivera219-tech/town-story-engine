"""'Beto era a única pessoa que não tinha segredos!' (Beto, a friend, a girl, the teacher, a stranger, the town).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/telao/audio/el_raw.mp3), long pauses
trimmed and played 1.105x so it fits 2:02 (narracao_original.mp3), no word cut.
New: the giant secrets screen in the square (what it shows is a prop key), the boy picking his nose on it, Beto
asleep in bed talking (bubbles with his secrets), the teddy bear, blushing faces.

python -m toon2d.nariz_voice telao && python -m toon2d.beto_voice telao       word timings
python -m toon2d.telao --check                                               check_*.jpg (one tile per shot)
python -m toon2d.telao                                                       out.mp4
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
from . import scenes3 as s3
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN
from . import pensamentos as PS
from . import monstro as MS  # noqa: F401  (registers quarto_noite, bairro...)
from . import espirro as ES
from .engine import Film, render
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle, col
from .vingadores import REST, ARMS_UP, FISTS, POINT, THINK, close, xclose, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "telao")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END, BLACK, LN = TM["duration"], TM["black"], TM["lines"]


def w(i, k=0):
    return LN[i]["words"][k][1]


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [BLACK]

NOSE = dict(armR=150, elbR=150)               # hand at the face
EARS = dict(armL=150, elbL=150, armR=150, elbR=150)


# =========================================================================== blush (head hook)
def red_hook(orig=None):
    def hook(c, look, p, x, y, R):
        if orig:
            orig(c, look, p, x, y, R)
        r = p.get("red", 0.0)
        if r > 0.02:
            c.drawCircle(x, y + R * 0.1, R * 0.92, fill(0xFF2E2E, int(85 * r)))
            for k in (-1, 0, 1):                                              # steam
                c.drawArc(skia.Rect.MakeXYWH(x + k * 60 - 16, y - R * 1.5 - 40 * r, 32, 60), 90, 180, False,
                          stroke(0xFFFFFF, 7, a=int(200 * r)))
    return hook


def looks():
    L = dict(ES.LOOKS)
    L["garota"] = copy.copy(L["leticia"])
    for k in list(L):
        L[k] = copy.copy(L[k])
        L[k].fx = dict(L[k].fx, head=red_hook(L[k].fx.get("head")))
    return L


LOOKS = looks()


def person(c, n, x, y, s=1.0, t=0.0, **pose):
    ch.draw(c, LOOKS[n], dict(ch.POSE, x=x, y=y, s=s, **pose), t)


# =========================================================================== props
def ursinho(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for ex in (-44, 44):
        circle(c, ex, -150, 26, 0xB07A4A, w=5)
        c.drawCircle(ex, -150, 12, fill(0xE8C49A))
    circle(c, 0, -40, 70, 0xB07A4A, w=5)
    circle(c, 0, -112, 54, 0xB07A4A, w=5)
    c.drawOval(skia.Rect.MakeLTRB(-22, -104, 22, -78), fill(0xE8C49A))
    c.drawCircle(0, -96, 7, fill(INK))
    for ex in (-18, 18):
        c.drawCircle(ex, -124, 6, fill(INK))
    ch._heart(c, 0, -40, 22, 0xE2453C)
    c.restore()


def ursinho_hand(c, x, y):
    ursinho(c, x, y + 60, 0.7)


def bubble(c, x, y, txt, size=40):
    """A sleep-talk bubble (cloud with a tail of dots)."""
    f = len(txt) * size * 0.7 + 70
    shape(c, rrect_path(x - f / 2, y - 60, f, 110, 50), 0xFFFFFF, w=6)
    for k, r in enumerate((16, 10)):
        c.drawCircle(x - f / 2 + 30 - k * 30, y + 70 + k * 30, r, fill(0xFFFFFF))
        c.drawCircle(x - f / 2 + 30 - k * 30, y + 70 + k * 30, r, stroke(INK, 4))
    text(c, txt, x, y + 14, size, 0x6B3FA0, name="Montserrat-900.ttf")


TALK = ["ZZZ... EU DURMO COM URSINHO...", "ZZZ... TENHO MEDO DE PALHAÇO...", "ZZZ... CHORO NO FILME DA PRINCESA...",
        "ZZZ... EU BEIJO O ESPELHO...", "ZZZ... ROUBEI O DOCE DA VOVÓ..."]


def bed_beto(c, x, y, s=1.0, ph=0.0, talk=0.0, teddy=1.0, bub=0.0, who="beto", bsize=30):
    """Beto asleep in bed seen from the side, head on the pillow (left), blanket up to the chest."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-480, -420, 46, 420, 12), 0x8B5A3C, w=6)                # headboard
    shape(c, rrect_path(440, -300, 46, 300, 12), 0x8B5A3C, w=6)
    shape(c, rrect_path(-460, -300, 920, 120, 20), 0xFFFFFF, w=6)               # mattress
    shape(c, rrect_path(-440, -390, 220, 110, 50), 0xFFFFFF, w=6)               # pillow
    c.save()
    c.translate(110, -300)
    c.rotate(-90)
    ch.draw(c, LOOKS[who], dict(ch.POSE, x=0, y=0, s=0.95, blink=1.0, talk=talk, expr="joy", armL=60, elbL=-120,
                                 armR=60, elbR=-120), ph)
    c.restore()
    if teddy > 0.5:
        ursinho(c, -150, -250, 0.75)
    shape(c, poly_path([(-170, -290), (460, -290), (470, -60), (-160, -60)]), 0x3D7CC9, w=6)   # blanket
    for k in range(4):
        c.drawLine(-100 + k * 150, -280, -80 + k * 150, -70, stroke(0x2F64A8, 8))
    c.restore()
    if bub > 0.5:
        k = int(ph / 1.1) % len(TALK)
        bubble(c, x - 100 * s, y - 860 * s, TALK[k], bsize)
    if talk > 0.02:
        for j in range(3):                                                      # z z z
            u = (ph * 0.8 + j / 3) % 1.0
            text(c, "z", x - 220 * s + u * 120 * s, y - 520 * s - u * 200 * s, (50 + 40 * u) * s, 0x6B3FA0,
                 name="Montserrat-900.ttf")


def leito(c, x, y, s=1.0, ph=0.0, talk=0.0, bub=0.0):
    bed_beto(c, x, y, s, ph, talk, 1.0, bub)


# ---------------------------------------------------------------- the giant screen
SECRETS = {1: ("homem", "JORGE USA\nPERUCA!"), 2: ("e4", "ANA COLOU NA\nPROVA!"), 3: ("e5", "CARLOS CHORA\nCOM NOVELA!"),
           4: ("senhora", "DONA CIDA\nROUBA WI-FI!"), 5: ("e2", "MÁRIO CANTA\nNO BANHO!")}
SW, SH = 900, 620


def bt(c, s_, x, y, size, color):
    text(c, s_, x, y, size, color, name="Montserrat-900.ttf")


def _header(c, txt, color):
    c.drawRect(skia.Rect.MakeLTRB(0, 0, SW, 96), fill(color))
    bt(c, txt, SW / 2, 66, 46, 0xFFFFFF)


def screen_content(c, show, ph):
    show = int(round(show))
    if show == 0:                                                             # off
        c.drawRect(skia.Rect.MakeWH(SW, SH), fill(0x14161E))
        c.drawPath(poly_path([(80, 0), (260, 0), (80, SH), (-100, SH)]), fill(0xFFFFFF, 18))
        return
    if show == 9:                                                             # turning on: static
        rr = random.Random(int(ph * 20))
        c.drawRect(skia.Rect.MakeWH(SW, SH), fill(0x30323C))
        for _ in range(260):
            c.drawRect(skia.Rect.MakeXYWH(rr.uniform(0, SW), rr.uniform(0, SH), 18, 6), fill(0xFFFFFF, rr.randint(40, 200)))
        shape(c, rrect_path(SW / 2 - 230, SH / 2 - 60, 460, 110, 20), 0x14161E, w=0)
        bt(c, "LIGANDO...", SW / 2, SH / 2 + 20, 54, 0xFFFFFF)
        return
    c.drawRect(skia.Rect.MakeWH(SW, SH), fill(0xF4F7FF))
    if show in SECRETS:
        n, txt = SECRETS[show]
        _header(c, "SEGREDO REVELADO!", 0xE2453C)
        circle(c, 200, 360, 170, 0xFFE58A, w=0)
        person(c, n, 200, 600, 0.95, ph, expr="shock")
        for j, ln in enumerate(txt.split("\n")):
            bt(c, ln, 620, 290 + j * 80, 52, INK)
        if int(ph * 4) % 2:
            bt(c, "!!!", 620, 500, 70, 0xE2453C)
    elif show == 10:                                                          # who's next?
        _header(c, "QUEM SERÁ O PRÓXIMO?", 0x7048C8)
        names = ["e1", "e4", "homem", "e6", "senhora", "e8", "e5", "e2"]
        person(c, names[int(ph * 7) % len(names)], SW / 2, 600, 1.0, ph, expr="worried")
        for sx in (-1, 1):
            text(c, "?", SW / 2 + sx * 300, 380, 200, 0x7048C8)
    elif show == 11:                                                          # warning
        on = int(ph * 4) % 2
        c.drawRect(skia.Rect.MakeWH(SW, SH), fill(0xE2453C if on else 0x1E1E24))
        shape(c, poly_path([(SW / 2, 60), (SW / 2 + 150, 320), (SW / 2 - 150, 320)]), 0xFFD23C, w=8)
        text(c, "!", SW / 2, 300, 170, INK)
        bt(c, "SEGREDO EXTREMAMENTE", SW / 2, 440, 50, 0xFFFFFF)
        bt(c, "CONSTRANGEDOR", SW / 2, 525, 66, 0xFFD23C)
    elif show == 12:                                                          # the boy picking his nose
        S._vgrad(c, 0, 0, SW, SH, 0x8FA6D8, 0x6E84BC)
        shape(c, rrect_path(560, 120, 200, 170, 8), 0x2A3466, w=6)
        shape(c, rrect_path(60, 330, 40, 300, 10), 0x8B5A3C, w=6)
        k = int(ph * 2.2) % 3
        arm = NOSE if k < 2 else dict(armR=60, elbR=-40)
        person(c, "e6", 330, 640, 1.05, ph, expr="smug", armL=110, elbL=-120, hold=s3.phone, **arm)
        shape(c, rrect_path(60, 430, 760, 90, 20), 0x3D7CC9, w=6)              # blanket over the legs
        shape(c, rrect_path(80, 515, 740, 40, 10), 0x8B5A3C, w=6)              # bed edge, boogers stuck under it
        for j in range(4 + int(ph * 2.2) // 3 % 6):
            bx, by = 150 + j * 75, 568 + (j % 2) * 8
            shape(c, ellipse_path(bx, by, 18, 14), 0x7CC242, w=4)
            c.drawCircle(bx + 4, by + 18, 6, fill(0x7CC242))
        c.drawCircle(50, 50, 16, fill(0xE2453C if int(ph * 3) % 2 else 0x7A1E1E))
        bt(c, "AO VIVO", 140, 64, 34, 0xFFFFFF)
    elif show == 20:                                                          # Beto asleep (recording)
        S._vgrad(c, 0, 0, SW, SH, 0x2A3466, 0x1B2246)
        bed_beto(c, SW / 2 + 60, SH + 40, 0.58, ph, talk=0.7, bub=1.0, bsize=32)
        c.drawRect(skia.Rect.MakeLTRB(0, 0, SW, 80), fill(0x000000, 160))
        c.drawCircle(40, 40, 15, fill(0xE2453C if int(ph * 3) % 2 else 0x7A1E1E))
        bt(c, "GRAVAÇÃO: BETO DORMINDO", SW / 2 + 20, 56, 40, 0xFFFFFF)


def telao(c, x, y, s=1.0, show=0, ph=0.0):
    """The giant screen in the middle of the city; show picks what is on it."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for px in (-300, 300):
        shape(c, rrect_path(px - 30, -1120, 60, 1120, 10), 0x4A4F60, w=6)
    shape(c, rrect_path(-500, -1820, 1000, 740, 30), 0x1E2230, w=8)
    for k in range(26):                                                       # chasing lights
        a = k / 26
        lx = -480 + (k % 13) * 80
        ly = -1810 if k < 13 else -1090
        on = (int(ph * 8) + k) % 3 == 0
        c.drawCircle(lx, ly, 9, fill(0xFFD23C if on else 0x6B5A20))
    shape(c, rrect_path(-260, -1930, 520, 100, 24), 0xE2453C, w=7)
    text(c, "TELÃO DOS SEGREDOS", 0, -1864, 46, 0xFFFFFF)
    c.save()
    c.translate(-SW / 2, -1780)
    c.clipRect(skia.Rect.MakeWH(SW, SH))
    screen_content(c, show, ph)
    c.restore()
    c.restore()


def multidao(c, x, y, s=1.0):
    PS.heads(c, x, y, s, n=24, seed=7)


def plug(c, x, y, s=1.0, pulled=0.0):
    """Power cable from the screen pole to a wall plug (pulled: the plug is out, the screen stays on)."""
    c.drawLine(x - 300, y - 120, x, y - 40, stroke(INK, 10))
    shape(c, rrect_path(x + 40, y - 120, 80, 110, 10), 0xFFFFFF, w=5)
    px = x + (0 if pulled < 0.5 else -140)
    shape(c, rrect_path(px - 30, y - 90, 60, 50, 8), 0x2E3240, w=4)


# =========================================================================== the film
def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    PEOPLE = ["beto", "lucas", "garota", "professor", "desconhecido", "mae_beto", "pai", "homem", "senhora",
              "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8", "filho", "filha"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G, red=0.0) for n in PEOPLE}
    bet = A["beto"]
    H = {n: LOOKS[n].height for n in PEOPLE}

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        kw.setdefault("red", 0.0)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def hide(*aa, t):
        for a in aa:
            a.at(t, 0, x=-3000)

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease", front=None):
        if t1 - t0 > 3.0:                                                      # too long: cut in closer halfway
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e, front)
            c2 = push(c1 or c0, 1.3)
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

    def laugh(a, t0, t1, k=0.22):
        """Shaking with laughter."""
        j = 0
        while t0 + j * k < t1:
            a.at(t0 + j * k, k * 0.5, squash=(1.05 if j % 2 == 0 else 0.96), lean=(4 if j % 2 else -4))
            j += 1

    tv = f.prop("telao", telao, x=540, y=G - 160, s=1.0, show=0, ph=0.0, z=-700)
    tv.at(0, END, "lin", ph=END)
    mu = f.prop("multidao", multidao, x=540, y=G - 60, s=1.0, z=-300)
    bed = f.prop("leito", leito, x=540, y=G, s=1.0, ph=0.0, talk=0.0, bub=0.0, z=50)
    bed.at(0, END, "lin", ph=END)
    pg = f.prop("plug", plug, x=860, y=G - 40, s=1.0, pulled=0.0, z=-100)

    def show(t, k):
        tv.at(t, 0, show=k)

    def tvcam(z=1.15, dy=0):
        """Camera on the screen (the screen centre is G - 160 - 1470)."""
        return (540, G - 1630 + dy, z)

    CROWD = [("e1", 120, 40), ("e4", 330, 110), ("e5", 560, 30), ("e8", 780, 100), ("e2", 970, 40)]

    def crowd(t, expr="shock", names=CROWD, **kw):
        for n, x, dy in names:
            put(A[n], t, x, G + dy, expr=expr, flip=(1 if x < 540 else -1), lookx=(0.5 if x < 540 else -0.5),
                looky=-0.8, **kw)

    # ===================================================================== 1. the screen (0 .. 8.25)
    t = 0.0
    crowd(t, "neutral")
    show(t, 0)
    show(0.45, 9)
    show(1.0, 1)
    for n, x, dy in CROWD:
        A[n].at(1.0, 0.12, "back", expr="shock", jump=60)
        A[n].at(1.25, 0.2, jump=0)
    A["e5"].at(1.4, 0.2, expr="joy")
    sh(t, w(0, 6) - 0.12, "praca", (540, G - 980, 0.72), (540, G - 940, 0.78), cast=[n for n, _, _ in CROWD],
       props=["telao", "multidao"])
    ui(rule(0.05, w(0, 6) - 0.12, "TODOS OS SEGREDOS APARECEM NO TELÃO!"))
    f.shake(1.0, 0.4, 20)
    sfx((0.45, "ui_glitch", 0.6), (1.0, "boom", 0.8), (1.1, "laugh_crowd", 0.6))
    t = w(0, 6) - 0.12                                                         # the secret on the screen
    sh(t, w(0, 13) - 0.12, "praca", tvcam(1.1), tvcam(1.2), props=["telao"])
    sfx((t + 0.2, "ding", 0.5))
    t = w(0, 13) - 0.12                                                        # Jorge hides his bald head
    put(A["homem"], t, 540, G, expr="cry", **EARS)
    for n, x in (("e7", 220), ("e3", 860)):
        put(A[n], t, x, G + 60, expr="joy", flip=(1 if x < 540 else -1), **POINT)
        laugh(A[n], t, w(0, 17))
    sh(t, w(0, 17) - 0.12, "praca", (540, G - 560, 1.05), (540, G - 560, 1.1), cast=["homem", "e7", "e3"])
    ui(tag(t + 0.05, w(0, 17) - 0.12, "\"MEU SEGREDO!\""))
    sfx((t + 0.1, "laugh_crowd", 0.6))
    t = w(0, 17) - 0.12                                                        # the whole city watches
    crowd(t, "joy")
    for n, _, _ in CROWD:
        laugh(A[n], t, B1[0])
    sh(t, B1[0], "praca", (540, G - 1100, 0.66), (540, G - 1100, 0.7), cast=[n for n, _, _ in CROWD],
       props=["telao", "multidao"])
    ui(tag(t + 0.05, B1[0], "A CIDADE INTEIRA ASSISTE!"))
    hide(A["homem"], A["e7"], A["e3"], t=B1[0])

    # ===================================================================== 2. no hiding it (8.25 .. 16.57)
    t = B0[1]                                                                  # Ana hides her test
    hide(*(A[n] for n, _, _ in CROWD), t=t)
    put(A["e4"], t, 540, G, expr="worried", lookx=0.8, armR=90, elbR=-10, hold=PS.sign_hand("PROVA\nNOTA 2"))
    A["e4"].at(t + 0.6, 0.25, armR=-30, elbR=-20, lookx=-0.8)
    sh(t, w(1, 6) - 0.12, "avenida", (540, G - 560, 1.25), (540, G - 560, 1.3), cast=["e4"])
    ui(tag(t + 0.05, w(1, 6) - 0.12, "ESCONDE! ESCONDE!"))
    sfx((t + 0.6, "whoosh", 0.5))
    t = w(1, 6) - 0.12                                                         # ...it is on the screen anyway
    show(t, 2)
    sh(t, B1[1], "praca", tvcam(1.1), tvcam(1.2), props=["telao"])
    sfx((t + 0.1, "ui_error", 0.6))
    t = B0[2]
    put(A["e4"], t, 540, G, expr="cry", shake=0.6, armL=150, elbL=150, armR=150, elbR=150)
    sh(t, w(2, 5) - 0.12, "praca", xclose(540), push(xclose(540), 1.15), cast=["e4"], e="out")
    ui(pow_(t + 0.1, w(2, 5) - 0.12, "NÃÃÃO!"))
    sfx((t + 0.1, "fiiiu_down", 0.5))
    t = w(2, 5) - 0.12                                                         # unplugging it does nothing
    show(t, 3)
    put(A["e5"], t, 700, G - 20, expr="effort", flip=1, armR=60, elbR=-30)
    A["e5"].at(t + 0.6, 0.15, "back", lean=-14, armR=120)
    pg.at(t + 0.6, 0, pulled=1.0)
    A["e5"].at(t + 1.0, 0.2, expr="shock", lean=0, lookx=-1.0, looky=-1.0)
    sh(t, w(2, 11) - 0.12, "praca", (720, G - 880, 0.92), (720, G - 880, 0.96), cast=["e5"],
       props=["telao", "plug"])
    ui(rule(t + 0.05, w(2, 11) - 0.12, "NÃO DÁ PRA DESLIGAR. NEM ESCOLHER A HORA!"))
    sfx((t + 0.6, "pop", 0.7), (t + 1.0, "ui_error", 0.5))
    t = w(2, 11) - 0.12
    put(A["e5"], t, 540, G, expr="cry", **EARS)
    sh(t, B1[2], "praca", (540, G - 560, 1.4), (540, G - 560, 1.5), cast=["e5"])
    ui(tag(t + 0.05, B1[2], "CARLOS CHORA COM NOVELA!"))
    sfx((t + 0.1, "laugh_crowd", 0.5))
    hide(A["e4"], A["e5"], t=B1[2])
    pg.at(B1[2], 0, x=-3000)

    # ===================================================================== 3. a nervous town (16.57 .. 25.76)
    t = B0[3]
    show(t, 0)
    tv.at(t, 0, x=900, y=G - 60, s=0.75)
    for n, x0, x1, dy in (("e1", 0, 500, 80), ("e6", 1000, 520, 0), ("e8", 300, 800, 150)):
        put(A[n], t, x0, G + dy, expr="worried", flip=(1 if x1 > x0 else -1), lookx=0.6, looky=-0.8)
        A[n].walk(t, w(3, 7) - 0.12, x1)
    sh(t, w(3, 7) - 0.12, "avenida", (540, G - 700, 0.82), (560, G - 700, 0.86), cast=["e1", "e6", "e8"],
       props=["telao"])
    ui(tag(t + 0.05, w(3, 7) - 0.12, "TODO MUNDO COM MEDO..."))
    steps(t, w(3, 7) - 0.12, 0.25, 0.3)
    t = w(3, 7) - 0.12                                                         # nervous glances
    put(A["e6"], t, 540, G, expr="worried", lookx=0.8, looky=-0.8)
    for k in range(4):
        A["e6"].at(t + 0.3 + k * 0.5, 0.15, lookx=(0.8 if k % 2 else -0.8))
    f.effect(t, "sweat", B1[3] - t, x=540, y=G - 420, s=1.0)
    sh(t, B1[3], "avenida", xclose(540), push(xclose(540), 1.1), cast=["e6"])
    t = B0[4]                                                                  # the next one: run!
    show(t, 10)
    tv.at(t, 0, x=540, y=G - 160, s=1.0)
    sh(t, w(4, 5) - 0.12, "praca", tvcam(1.1), tvcam(1.2), props=["telao"])
    ui(suspense(t, B1[4]))
    sfx((t, "tick", 0.6), (t + 0.5, "tick", 0.6), (t + 1.0, "tick", 0.6))
    t = w(4, 5) - 0.12
    for n, x0, x1, dy in (("e1", 300, -300, 60), ("e6", 600, 1400, 0), ("e8", 760, 1500, 120), ("e2", 200, -400, 20)):
        put(A[n], t, x0, G + dy, expr="shock", flip=(1 if x1 > x0 else -1), **ARMS_UP)
        run(A[n], t + 0.2, B1[4], x1)
    sh(t, B1[4], "praca", (540, G - 1000, 0.72), (540, G - 1000, 0.75), cast=["e1", "e6", "e8", "e2"],
       props=["telao"])
    ui(tag(t + 0.05, B1[4], "SERÁ VOCÊ?"))
    steps(t + 0.2, B1[4], 0.1, 0.4)
    hide(A["e1"], A["e6"], A["e8"], A["e2"], t=B1[4])

    # ===================================================================== 4. the embarrassing one (25.76 .. 43)
    t = B0[5]
    show(t, 0)
    crowd(t, "worried")
    sh(t, w(5, 9) - 0.12, "praca", (540, G - 1000, 0.68), (540, G - 1000, 0.74), cast=[n for n, _, _ in CROWD],
       props=["telao", "multidao"])
    ui(tag(t + 0.05, w(5, 9) - 0.12, "MILHARES DE PESSOAS..."), suspense(t, B1[5]))
    sfx((t + 0.2, "crickets", 0.4))
    t = w(5, 9) - 0.12
    show(t, 9)
    sh(t, w(5, 13) - 0.12, "praca", tvcam(1.1), tvcam(1.25), props=["telao"], e="lin",
       front=CN.fg_crowd(tvcam(1.1)))
    sfx((t, "ui_glitch", 0.6))
    t = w(5, 13) - 0.12
    show(t, 11)
    sh(t, B1[5], "praca", tvcam(1.15), tvcam(1.3), props=["telao"], e="lin")
    sfx((t, "ui_error", 0.7), (t + 0.5, "ui_error", 0.7))
    t = B0[6]                                                                  # the boy in bed
    show(t, 12)
    sh(t, w(6, 9) - 0.12, "praca", (540, G - 1350, 0.9), (540, G - 1400, 0.98), props=["telao"],
       front=CN.fg_crowd((540, G - 1350, 0.9)))
    sfx((t + 0.1, "ding", 0.4))
    t = w(6, 9) - 0.12                                                         # finger in the nose
    sh(t, w(6, 14) - 0.12, "praca", (470, G - 1600, 1.5), (470, G - 1620, 1.65), props=["telao"])
    ui(pow_(t + 0.2, w(6, 14) - 0.12, "ECA!"))
    sfx((t + 0.3, "pop", 0.5), (t + 0.9, "pop", 0.5))
    t = w(6, 14) - 0.12                                                        # ...stuck under the bed
    sh(t, B1[6], "praca", (330, G - 1360, 1.7), (330, G - 1360, 1.85), props=["telao"])
    ui(tag(t + 0.05, B1[6], "GRUDOU EMBAIXO DA CAMA!"))
    sfx((t + 0.3, "pop", 0.6))
    t = B0[7]                                                                  # horrified
    crowd(t, "shock")
    for n in ("e1", "e8"):
        A[n].at(t + 0.2, 0.15, **EARS)
    A["e4"].at(t + 0.2, 0.2, lean=-25, expr="dizzy")
    sh(t, w(7, 3) - 0.12, "praca", (540, G - 520, 0.95), (540, G - 520, 1.0), cast=[n for n, _, _ in CROWD])
    ui(pow_(t + 0.1, w(7, 3) - 0.12, "QUE NOJO!"))
    sfx((t + 0.1, "laugh_crowd", 0.4), (t + 0.2, "fiiiu_down", 0.4))
    t = w(7, 3) - 0.12
    put(A["e5"], t, 540, G, expr="effort", armL=150, elbL=150, armR=150, elbR=150, shake=0.5)
    sh(t, B1[7], "praca", xclose(540), push(xclose(540), 1.1), cast=["e5"])
    ui(pow_(t + 0.1, B1[7], "HORRÍVEL!"))

    # ===================================================================== 5. Beto (42.95 .. 57.46)
    t = B0[8]
    crowd(t, "worried")
    put(bet, t, 540, G + 150, expr="joy", armR=110, elbR=-110, hold=PS.popcorn_hand)
    for k in range(5):
        bet.at(t + 0.3 + k * 0.6, 0.15, armR=(130 if k % 2 == 0 else 110), talk=(0.6 if k % 2 == 0 else 0.0))
    sh(t, w(8, 10) - 0.12, "praca", (540, G - 560, 0.9), (540, G - 520, 1.0), cast=["beto"] + [n for n, _, _ in CROWD])
    ui(tag(t + 0.05, w(8, 10) - 0.12, "SÓ UM NÃO TEM MEDO..."))
    sfx((t + 0.5, "pop", 0.3), (t + 1.7, "pop", 0.3))
    t = w(8, 10) - 0.12
    put(bet, t, 540, G, expr="joy", armR=110, elbR=-110, hold=PS.popcorn_hand)
    sh(t, B1[8], "praca", (540, G - 520, 1.6), (540, G - 520, 1.7), cast=["beto"])
    ui(name(t + 0.05, B1[8] + 0.3, "BETO"))
    sfx((t + 0.05, "ding", 0.6))
    t = B0[9]                                                                  # 'mine never show up'
    put(bet, t, 540, G, expr="smug", lookx=0.4, looky=-0.8, armR=110, elbR=-110, hold=PS.popcorn_hand)
    show(t, 4)
    sh(t, w(9, 8) - 0.12, "praca", (540, G - 1000, 0.68), (540, G - 1000, 0.72), cast=["beto"], props=["telao"])
    t = w(9, 8) - 0.12
    put(bet, t, 540, G, expr="smug", armL=60, elbL=-120, armR=110, elbR=-110, hold=PS.popcorn_hand)
    bet.talk(t + 0.1, B1[9] - 0.2)
    sh(t, B1[9], "praca", (540, G - 560, 1.45), (540, G - 560, 1.55), cast=["beto"])
    ui(rule(t + 0.05, B1[9], "\"MEUS SEGREDOS NUNCA APARECEM!\""))
    t = B0[10]                                                                 # 'I have no secrets'
    put(bet, t, 540, G, expr="proud", armL=60, elbL=-120, armR=60, elbR=-120)
    bet.talk(t + 0.1, B1[10] - 0.2)
    f.effect(t + 0.2, "sparkle", 1.2, x=540, y=G - 520, s=1.2)
    sh(t, B1[10], "praca", xclose(540), push(xclose(540), 1.08), cast=["beto"])
    ui(rule(t + 0.05, B1[10], "\"EU NÃO TENHO NENHUM SEGREDO!\""))
    sfx((t + 0.2, "sparkle", 0.6))
    t = B0[11]                                                                 # ...or so he thought
    put(bet, t, 540, G, expr="proud", armL=60, elbL=-120, armR=60, elbR=-120)
    sh(t, B1[11], "praca", (540, G - 520, 1.2), (540, G - 520, 2.2), cast=["beto"], e="ease")
    ui(pow_(t + 0.6, B1[11], "SERÁ?"), suspense(t, B1[11]))
    sfx((t, "fiiiu_down", 0.6), (t + 0.6, "boing", 0.5))

    # ===================================================================== 6. he talks in his sleep (57.46 .. 70.47)
    t = B0[12]
    hide(*(A[n] for n, _, _ in CROWD), bet, t=t)
    bed.at(t, 0, x=620, y=G, s=1.0, talk=0.0, bub=0.0)
    sh(t, w(12, 8) - 0.12, "quarto_noite", (500, G - 440, 1.05), (500, G - 440, 1.1), props=["leito"])
    ui(tag(t + 0.05, w(12, 8) - 0.12, "À NOITE..."))
    sfx((t + 0.1, "crickets", 0.5))
    t = w(12, 8) - 0.12
    bed.at(t + 0.2, 0.2, talk=0.8, bub=1.0)
    sh(t, B1[12], "quarto_noite", (480, G - 560, 1.15), (480, G - 560, 1.2), props=["leito"])
    ui(rule(t + 0.05, B1[12], "BETO FALA OS SEGREDOS DORMINDO!"))
    sfx((t + 0.3, "ui_pop", 0.4))
    t = B0[13]                                                                 # everyone heard it
    for n, x, fl in (("mae_beto", 1040, -1), ("pai", 1220, -1), ("lucas", 40, 1)):
        put(A[n], t, x, G - 40, expr="joy", flip=fl, **EARS)
        laugh(A[n], t, B1[13])
    A["lucas"].at(t, 0, armR=110, elbR=-120, hold=s3.phone)
    bed.at(t, 0, x=600, y=G + 60, s=0.85)
    sh(t, w(13, 5) - 0.12, "quarto_noite", (640, G - 520, 0.82), (640, G - 520, 0.86),
       cast=["mae_beto", "pai", "lucas"], props=["leito"])
    ui(ES.flashback(t, B1[13]))
    sfx((t + 0.2, "laugh_crowd", 0.4))
    t = w(13, 5) - 0.12
    sh(t, w(13, 10) - 0.12, "quarto_noite", (100, G - 560, 1.3), (100, G - 560, 1.36), cast=["lucas"],
       props=["leito"])
    ui(tag(t + 0.05, w(13, 10) - 0.12, "TODO MUNDO OUVIU!"))
    sfx((t + 0.1, "camera", 0.5))
    t = w(13, 10) - 0.12
    sh(t, B1[13], "quarto_noite", (1100, G - 560, 1.2), (1100, G - 560, 1.26), cast=["mae_beto", "pai"],
       props=["leito"])
    ui(tag(t + 0.05, B1[13], "A CIDADE INTEIRA SABE!"))
    hide(A["mae_beto"], A["pai"], A["lucas"], t=B1[13])
    bed.at(B1[13], 0, x=-3000)

    # ===================================================================== 7. people laugh at him (70.47 .. 91)
    t = B0[14]                                                                 # the friend
    put(bet, t, 260, G + 20, expr="happy", flip=1)
    put(A["lucas"], t, 800, G, expr="smile", flip=-1)
    bet.walk(t, t + 0.9, 400)
    A["lucas"].at(w(14, 7), 0.15, expr="joy", **ARMS_UP)
    laugh(A["lucas"], w(14, 7), B1[14])
    bet.at(w(14, 7) + 0.4, 0.2, expr="worried", lookx=1.0)
    sh(t, w(14, 9) - 0.12, "bairro", (560, G - 540, 1.0), (560, G - 540, 1.05), cast=["beto", "lucas"])
    ui(tag(t + 0.05, w(14, 9) - 0.12, "O AMIGO DO BETO"))
    sfx((w(14, 7), "laugh_crowd", 0.4))
    t = w(14, 9) - 0.12
    put(A["lucas"], t, 540, G, expr="joy", armL=60, elbL=-120, armR=60, elbR=-120)
    laugh(A["lucas"], t, B1[14], 0.16)
    sh(t, B1[14], "bairro", xclose(540), push(xclose(540), 1.1), cast=["lucas"])
    ui(pow_(t + 0.1, B1[14], "HAHAHA!"))
    t = B0[15]                                                                 # the girl blushes
    put(A["garota"], t, 360, G, expr="shock", flip=1)
    put(bet, t, 900, G + 20, expr="smile", flip=-1)
    bet.walk(t, w(15, 9), 620)
    A["garota"].at(w(15, 5), 0.6, red=1.0, expr="joy", **EARS)
    sh(t, w(15, 7) - 0.12, "praca", (560, G - 540, 1.05), (560, G - 540, 1.1), cast=["garota", "beto"])
    sfx((w(15, 5), "rise", 0.4))
    t = w(15, 7) - 0.12
    put(A["garota"], t, 540, G, expr="joy", red=1.0, **EARS)
    laugh(A["garota"], t, B1[15], 0.2)
    sh(t, w(15, 10) - 0.12, "praca", xclose(540), push(xclose(540), 1.1), cast=["garota"])
    ui(pow_(t + 0.1, w(15, 10) - 0.12, "HI HI HI!"))
    t = w(15, 10) - 0.12
    put(bet, t, 540, G, expr="worried", flip=-1, lookx=1.0)
    sh(t, B1[15], "praca", (540, G - 520, 1.5), (540, G - 520, 1.6), cast=["beto"])
    ui(pow_(t + 0.1, B1[15], "?"))
    t = B0[16]                                                                 # the teacher
    put(A["professor"], t, 300, G, expr="smug", flip=1, lookx=1.0, **POINT)
    put(bet, t, 820, G + 30, expr="smile", flip=-1)
    A["professor"].talk(t + 0.2, w(16, 9))
    sh(t, w(16, 7) - 0.12, "escola", (560, G - 540, 1.0), (560, G - 540, 1.05), cast=["professor", "beto"])
    ui(rule(t + 0.05, w(16, 7) - 0.12, "\"BETO, AINDA TEM MEDO DE PALHAÇO?\""))
    t = w(16, 7) - 0.12                                                        # the class laughs
    for n, x, dy in (("e6", 160, 60), ("filho", 420, 0), ("filha", 680, 60), ("e7", 930, 0)):
        put(A[n], t, x, G + dy, expr="joy", flip=(1 if x < 540 else -1), **POINT)
        laugh(A[n], t, w(16, 12) - 0.12)
    sh(t, w(16, 12) - 0.12, "sala", (540, G - 540, 0.95), (540, G - 540, 1.0), cast=["e6", "filho", "filha", "e7"])
    ui(pow_(t + 0.1, w(16, 12) - 0.12, "HAHAHA!"))
    sfx((t + 0.1, "laugh_crowd", 0.7))
    t = w(16, 12) - 0.12
    put(bet, t, 540, G, expr="dizzy", lookx=0.0)
    sh(t, B1[16], "sala", xclose(540), push(xclose(540), 1.1), cast=["beto"])
    ui(tag(t + 0.05, B1[16], "\"COMO ELE SABE?!\""))
    hide(A["e6"], A["filho"], A["filha"], A["e7"], A["professor"], t=B1[16])
    t = B0[17]                                                                 # whispers in the street
    put(bet, t, 120, G + 80, expr="worried", flip=1)
    bet.walk(t, w(17, 8) - 0.12, 560)
    for n, x, fl in (("e1", 380, 1), ("e2", 520, -1), ("e8", 860, 1), ("senhora", 1000, -1)):
        put(A[n], t, x, G - 40, expr="joy", flip=fl, **NOSE)
        laugh(A[n], t, w(17, 8))
    sh(t, w(17, 8) - 0.12, "avenida", (560, G - 560, 0.9), (600, G - 560, 0.95),
       cast=["beto", "e1", "e2", "e8", "senhora"])
    ui(pow_(t + 0.3, w(17, 8) - 0.12, "PSS PSS..."))
    sfx((t + 0.3, "laugh_crowd", 0.3))
    t = w(17, 8) - 0.12
    put(bet, t, 540, G, expr="worried", lookx=-1.0)
    for k in range(5):
        bet.at(t + 0.2 + k * 0.45, 0.15, lookx=(1.0 if k % 2 == 0 else -1.0), flip=(1 if k % 2 == 0 else -1))
    sh(t, B1[17], "avenida", xclose(540), push(xclose(540), 1.1), cast=["beto"])
    ui(tag(t + 0.05, B1[17], "\"O QUE ELES ESCONDEM?\""))
    hide(A["e1"], A["e2"], A["e8"], A["senhora"], t=B1[17])

    # ===================================================================== 8. the teddy bear (91.08 .. 99.49)
    t = B0[18]
    put(bet, t, 320, G + 20, expr="smile", flip=1)
    put(A["desconhecido"], t, 780, G, expr="smile", flip=-1)
    bet.talk(t + 0.2, t + 1.4)
    A["desconhecido"].talk(t + 1.6, w(18, 6))
    sh(t, w(18, 7) - 0.12, "bairro", (560, G - 540, 1.0), (560, G - 540, 1.05), cast=["beto", "desconhecido"])
    ui(tag(t + 0.05, w(18, 7) - 0.12, "UM DESCONHECIDO"))
    t = w(18, 7) - 0.12
    put(A["desconhecido"], t, 540, G, expr="smug", armR=110, elbR=-110, hold=ursinho_hand)
    A["desconhecido"].talk(t, B1[18] - 0.2)
    sh(t, B1[18], "bairro", (540, G - 560, 1.4), (540, G - 560, 1.5), cast=["desconhecido"])
    ui(rule(t + 0.05, B1[18], "\"AINDA DORME ABRAÇADO COM O URSINHO?\""))
    sfx((t + 0.3, "boing", 0.5))
    t = B0[19]                                                                 # frozen
    put(bet, t, 540, G, expr="shock")
    sh(t, B1[19], "bairro", xclose(540), push(xclose(540), 1.3), cast=["beto"], e="out")
    ui(pow_(t + 0.15, B1[19], "!!!"))
    f.punch(t + 0.1)
    sfx((t + 0.1, "boom", 0.6), (t + 0.6, "crickets", 0.5))
    hide(A["desconhecido"], t=B1[19])

    # ===================================================================== 9. on the screen (99.49 .. 114.54)
    t = B0[20]
    show(t, 0)
    tv.at(t, 0, x=540, y=G - 160, s=1.0)
    crowd(t, "worried")
    for n, x, dy in CROWD:
        A[n].walk(t, t + 1.4, 540 + (x - 540) * 0.8)
    put(bet, t, 540, G + 160, expr="worried", lookx=0.3, looky=-0.9)
    sh(t, w(20, 7) - 0.12, "praca", (540, G - 1000, 0.68), (540, G - 1000, 0.72),
       cast=["beto"] + [n for n, _, _ in CROWD], props=["telao", "multidao"])
    ui(suspense(t, B1[20]))
    t = w(20, 7) - 0.12
    show(t, 9)
    sh(t, B1[20], "praca", tvcam(1.1), tvcam(1.2), props=["telao"], front=CN.fg_crowd(tvcam(1.1)))
    sfx((t, "ui_glitch", 0.7))
    t = B0[21]                                                                 # the recording
    show(t, 20)
    sh(t, w(21, 8) - 0.12, "praca", tvcam(1.12), tvcam(1.22), props=["telao"])
    sfx((t + 0.1, "beep", 0.6))
    t = w(21, 8) - 0.12                                                        # people laugh
    crowd(t, "joy", **POINT)
    for n, _, _ in CROWD:
        laugh(A[n], t, w(21, 12) - 0.12)
    sh(t, w(21, 12) - 0.12, "praca", (540, G - 540, 0.95), (540, G - 540, 1.0), cast=[n for n, _, _ in CROWD])
    ui(pow_(t + 0.1, w(21, 12) - 0.12, "HAHAHA!"))
    sfx((t + 0.1, "laugh_crowd", 0.8))
    t = w(21, 12) - 0.12                                                       # more secrets
    sh(t, B1[21], "praca", tvcam(1.5, -40), tvcam(1.6, -40), props=["telao"])
    sfx((t + 0.2, "laugh_crowd", 0.5))
    t = B0[22]                                                                 # not immune
    put(bet, t, 540, G, expr="cry", **EARS)
    bet.at(t, 1.0, red=1.0)
    sh(t, B1[22], "praca", xclose(540), push(xclose(540), 1.15), cast=["beto"])
    ui(rule(t + 0.05, B1[22], "BETO NÃO ERA IMUNE AO TELÃO!"))
    sfx((t + 0.1, "sad", 0.6))

    # ===================================================================== 10. everyone already knew (114.54 .. end)
    t = B0[23]
    crowd(t, "joy", **POINT)
    for n, _, _ in CROWD:
        laugh(A[n], t, B1[23])
    put(bet, t, 540, G + 160, expr="cry", red=1.0, **EARS)
    sh(t, B1[23], "praca", (540, G - 700, 0.8), (540, G - 700, 0.86), cast=["beto"] + [n for n, _, _ in CROWD],
       props=["telao", "multidao"])
    ui(tag(t + 0.05, B1[23], "TODO MUNDO JÁ SABIA!"))
    sfx((t + 0.1, "laugh_crowd", 0.8))
    t = B0[24]
    put(bet, t, 540, G, expr="cry", red=1.0, armL=60, elbL=-120, armR=60, elbR=-120)
    sh(t, w(24, 5) - 0.12, "praca", (540, G - 520, 1.3), xclose(540), cast=["beto"], e="ease")
    sfx((t + 0.2, "laugh_crowd", 0.6))
    t = w(24, 5) - 0.12                                                        # exaggerated zoom
    put(bet, t, 540, G, expr="cry", red=1.0, shake=0.4, armL=60, elbL=-120, armR=60, elbR=-120)
    sh(t, BLACK, "praca", xclose(540), (540, G - 470, 5.0), cast=["beto"], e="ease")
    ui(pow_(t + 0.2, BLACK, "QUE VERGONHA!"))
    sfx((t + 0.1, "fiiiu", 0.5), (t + 0.8, "boing", 0.5))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       rule(BLACK + 0.05, END + 1, "QUEM FALA DORMINDO NÃO TEM SEGREDO!"))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


def suspense(t0, t1):
    return ES.suspense(t0, t1)


SECTIONS = [(0, "dark"), (B0[8], "light"), (B0[11], "dark"), (B0[12], "soft"), (B0[14], "light"),
            (B0[20], "dark"), (B0[21], "light")]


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
