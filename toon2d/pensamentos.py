"""'Nesse mundo, o corpo revela os pensamentos!' (Beto, Letícia, the teacher, the principal, a naked man).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/pensamentos/audio/narracao_original.mp3).
Sets: toon2d/cenarios.py (avenue, school, classroom, hallway, square day/night, dream). New here: thought bubbles
with icons, the mind-control aura, sweat, flying kisses, the censored naked man, the 3-2-1 countdown, kneeling
behind a flower bed, the waltz, the chicken dance and the final show.

python -m toon2d.nariz_voice pensamentos && python -m toon2d.beto_voice pensamentos   word timings
python -m toon2d.pensamentos --check                                                 check_*.jpg (one tile per shot)
python -m toon2d.pensamentos                                                         out.mp4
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
from . import vergonha as VG
from . import cenarios as CN
from .engine import Film, render, W
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle, font
from .library import CROWD
from .vingadores import REST, ARMS_UP, FISTS, POINT, THINK, FLEX, med, close, xclose, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "pensamentos")
G = S.FLOOR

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
B1 = B0[1:] + [BLACK]


# =========================================================================== effects
def fx_mind(c, u, x, y, s=1.0, color=0xB46BFF):
    """Mind control: purple waves pulse out of the head, little sparks run down to the body."""
    for k in range(3):
        r = (u * 4 + k / 3) % 1.0
        a = int(200 * (1 - r))
        c.drawOval(skia.Rect.MakeLTRB(x - (80 + 260 * r) * s, y - (50 + 150 * r) * s, x + (80 + 260 * r) * s,
                                      y + (50 + 150 * r) * s), stroke(color, 10 * s, a))
    rr = random.Random(int(u * 40))
    for k in range(4):
        sx, sy = x + rr.uniform(-160, 160) * s, y + rr.uniform(40, 420) * s
        pts = [(sx, sy), (sx + 14 * s, sy + 22 * s), (sx - 6 * s, sy + 30 * s), (sx + 10 * s, sy + 54 * s)]
        pth = poly_path(pts, close=False)
        c.drawPath(pth, stroke(0xE6CCFF, 6 * s, 220))


def fx_sweat(c, u, x, y, s=1.0, seed=1):
    rr = random.Random(seed)
    for k in range(6):
        d = (u * 3 + k / 6) % 1.0
        side = 1 if k % 2 else -1
        dx = side * (90 + 120 * d) * s
        dy = (-60 + 260 * d * d) * s
        a = int(255 * (1 - d))
        px, py = x + dx + rr.uniform(-10, 10), y + dy
        pth = skia.Path()
        pth.moveTo(px, py - 22 * s)
        pth.quadTo(px + 14 * s, py + 2 * s, px, py + 10 * s)
        pth.quadTo(px - 14 * s, py + 2 * s, px, py - 22 * s)
        c.drawPath(pth, fill(0x7CC8FF, a))
        c.drawPath(pth, stroke(INK, 3, a))


def fx_kiss(c, u, x, y, x2=0, y2=0, s=1.0):
    """A heart flies from the hand (x, y) to the target (x2, y2), then pops."""
    k = min(1.0, u / 0.8)
    hx, hy = x + (x2 - x) * k, y + (y2 - y) * k - math.sin(k * math.pi) * 120 * s
    r = (22 + 16 * k) * s
    if u < 0.8:
        ch._heart(c, hx, hy, r, 0xF0506E)
    else:
        q = (u - 0.8) / 0.2
        for j in range(6):
            a = j / 6 * 2 * math.pi
            c.drawCircle(x2 + math.cos(a) * 60 * q * s, y2 + math.sin(a) * 60 * q * s, 8 * s, fill(0xF0506E, int(255 * (1 - q))))


def fx_stars(c, u, x, y, s=1.0):
    """Dizzy stars circling the head after a bonk."""
    for k in range(4):
        a = u * 10 + k * math.pi / 2
        sx, sy = x + math.cos(a) * 120 * s, y + math.sin(a) * 36 * s
        E._star4(c, sx, sy, 26 * s, 0xFFD23C)


E.FX.update(mind=fx_mind, sweat=fx_sweat, kiss=fx_kiss, stars=fx_stars)


# =========================================================================== thought bubble + icons
def _icon(c, k, x, y, s):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if k == 1:                                                        # naked man (censored)
        circle(c, 0, -70, 34, 0xF6C9A4, w=5)
        shape(c, rrect_path(-36, -36, 72, 100, 20), 0xF6C9A4, w=5)
        c.drawRect(skia.Rect.MakeLTRB(-50, 20, 50, 52), fill(INK))
        text(c, "!!", 0, 46, 26, 0xFFFFFF)
    elif k == 2:                                                      # running shoe
        shape(c, poly_path([(-70, 30), (-60, -20), (-10, -24), (20, 0), (70, 10), (76, 30)]), 0xE2453C, w=5)
        c.drawRect(skia.Rect.MakeLTRB(-72, 30, 78, 44), fill(0xFFFFFF))
        for j in range(3):
            c.drawLine(-140, -20 + j * 24, -96, -20 + j * 24, stroke(INK, 7))
    elif k == 3:                                                      # exit sign
        shape(c, rrect_path(-100, -50, 200, 100, 14), 0x2E9E4F, w=5)
        text(c, "SAÍDA", 0, 18, 44, 0xFFFFFF)
    elif k == 4:                                                      # ghost: to disappear
        pth = skia.Path()
        pth.moveTo(-60, 60)
        pth.lineTo(-60, -20)
        pth.quadTo(-60, -90, 0, -90)
        pth.quadTo(60, -90, 60, -20)
        pth.lineTo(60, 60)
        for j in range(4):
            pth.quadTo(45 - j * 30, 40, 30 - j * 30, 60)
        pth.close()
        shape(c, pth, 0xFFFFFF, w=5)
        c.drawCircle(-22, -30, 10, fill(INK))
        c.drawCircle(22, -30, 10, fill(INK))
    elif k == 5:                                                      # heart
        ch._heart(c, 0, 0, 70, 0xF0506E)
    elif k == 6:                                                      # lips
        shape(c, poly_path([(-80, 0), (-40, -34), (0, -22), (40, -34), (80, 0), (40, 34), (-40, 34)], smooth=True),
              0xE2304A, w=5)
        c.drawLine(-70, 0, 70, 0, stroke(INK, 5))
    elif k == 7:                                                      # rings
        c.drawCircle(-28, 6, 42, stroke(0xF2C230, 14))
        c.drawCircle(28, 6, 42, stroke(0xF2C230, 14))
        E._star4(c, 50, -50, 22, 0xFFFFFF)
    elif k == 8:                                                      # banana
        pth = skia.Path()
        pth.moveTo(-80, -30)
        pth.quadTo(0, 80, 80, -30)
        pth.quadTo(0, 30, -80, -30)
        shape(c, pth, 0xFFD23C, w=5)
    elif k == 9:                                                      # duck
        circle(c, 0, 20, 52, 0xFFD23C, w=5)
        circle(c, 36, -40, 32, 0xFFD23C, w=5)
        shape(c, poly_path([(60, -40), (96, -32), (62, -24)]), 0xFF8A3D, w=4)
        c.drawCircle(42, -48, 6, fill(INK))
    elif k == 10:                                                     # 2 + 2
        text(c, "2+2=?", 0, 22, 62, 0x2F5DA8)
    elif k == 11:                                                     # chicken
        shape(c, ellipse_path(0, 20, 64, 50), 0xFFFFFF, w=5)
        circle(c, 46, -36, 30, 0xFFFFFF, w=5)
        shape(c, poly_path([(36, -66), (44, -82), (52, -66), (60, -80), (64, -62)]), 0xE2453C, w=4)
        shape(c, poly_path([(74, -36), (100, -30), (74, -24)]), 0xFF8A3D, w=4)
        c.drawCircle(52, -42, 6, fill(INK))
        c.drawLine(-10, 70, -14, 96, stroke(0xFF8A3D, 6))
        c.drawLine(14, 70, 18, 96, stroke(0xFF8A3D, 6))
    elif k == 12:                                                     # heart with a B: she thinks of Beto
        ch._heart(c, 0, 0, 74, 0xF0506E)
        text(c, "B", 0, 30, 80, 0xFFFFFF)
    elif k == 13:                                                     # singing: music notes
        for j, (nx, ny) in enumerate(((-40, 10), (40, -10))):
            c.drawCircle(nx, ny + 40, 22, fill(INK))
            c.drawLine(nx + 20, ny + 40, nx + 20, ny - 40, stroke(INK, 8))
        c.drawLine(-20, -50, 60, -70, stroke(INK, 12))
    elif k == 14:                                                     # nothing: ...
        for j in range(3):
            c.drawCircle(-50 + j * 50, 10, 14, fill(0x9A9AA0))
    elif k == 15:                                                     # dance: disco ball
        circle(c, 0, 10, 60, 0xC9CFD6, w=5)
        for j in range(-2, 3):
            c.drawLine(-58, 10 + j * 22, 58, 10 + j * 22, stroke(0x8A8F95, 3))
        c.drawLine(0, -50, 0, -90, stroke(INK, 4))
    c.restore()


def bubble(c, x, y, s=1.0, a=1.0, icon=0):
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(255 * min(1.0, a)))
    k = min(1.0, a)
    s3.thought(c, x, y, s * (0.6 + 0.4 * k), 1.0)
    _icon(c, int(round(icon)), x, y + 20 * s, s * 1.15 * k)
    c.restore()


# =========================================================================== props
def censor(c, look, p, dims, top, hip_y):
    """Naked man: black CENSURADO bar over the hips."""
    bw = dims[1] + 70
    shape(c, rrect_path(-bw / 2, hip_y - 30, bw, 80, 8), 0x111111, w=4)
    c.drawString("CENSURADO", -bw / 2 + 12, hip_y + 20, font(30, "Montserrat-900.ttf"), fill(0xFFFFFF))


def veil(c, look, p, x, y, R):
    c.saveLayerAlpha(None, 170)
    for sd in (-1, 1):                                                # two drapes at the sides, the face stays clear
        pth = skia.Path()
        pth.moveTo(x + sd * R * 0.75, y - R * 0.7)
        pth.quadTo(x + sd * R * 1.7, y + R * 0.4, x + sd * R * 1.5, y + R * 2.6)
        pth.lineTo(x + sd * R * 1.05, y + R * 2.4)
        pth.quadTo(x + sd * R * 1.15, y + R * 0.3, x + sd * R * 0.75, y - R * 0.7)
        shape(c, pth, 0xFFFFFF, w=4)
    c.restore()
    for j in range(5):
        a = math.pi + j / 4 * math.pi
        circle(c, x + math.cos(a) * R * 0.85, y - R * 0.55 + math.sin(a) * R * 0.45, 13, (0xFFFFFF, 0xFF8FB1)[j % 2], w=3)


def flower_hand(c, x, y):
    c.drawLine(x, y, x + 6, y - 130, stroke(0x3F8A3A, 8))
    for j in range(6):
        a = j / 6 * 2 * math.pi
        c.drawCircle(x + 6 + math.cos(a) * 26, y - 150 + math.sin(a) * 26, 22, fill(0xFF5D8F))
    circle(c, x + 6, y - 150, 16, 0xFFD23C, w=3)
    for j in range(5):                                                # roots and dirt dangling
        c.drawLine(x, y + 4, x - 20 + j * 10, y + 40, stroke(0x6B4A2A, 4))
    c.drawCircle(x - 4, y + 30, 14, fill(0x6B4A2A))


def popcorn_hand(c, x, y):
    shape(c, poly_path([(x - 40, y - 90), (x + 40, y - 90), (x + 30, y + 10), (x - 30, y + 10)]), 0xE2453C, w=4)
    for j in range(3):
        c.drawRect(skia.Rect.MakeLTRB(x - 30 + j * 24, y - 88, x - 20 + j * 24, y + 8), fill(0xFFFFFF))
    for j in range(7):
        circle(c, x - 36 + j * 12, y - 100 - (j % 2) * 14, 16, 0xFFF4D0, w=3)


def sign_hand(txt, color=0xFFFFFF):
    def fn(c, x, y):
        c.drawLine(x, y + 20, x, y - 200, stroke(0x8B5A3C, 10))
        shape(c, rrect_path(x - 150, y - 330, 300, 140, 12), color, w=5)
        f = font(44, "Montserrat-900.ttf")
        for j, ln in enumerate(txt.split("\n")):
            lw = f.measureText(ln)
            c.drawString(ln, x - lw / 2, y - 270 + j * 50, f, fill(0xE2453C))
    return fn


def vaso(c, x, y, s=1.0, hole=1.0):
    """The square's flower vase, one flower ripped out (a hole and dirt)."""
    CN.planter(c, x, y, 1.3 * s, seed=12, n=8)
    if hole > 0.5:
        c.drawOval(skia.Rect.MakeLTRB(x - 40 * s, y - 196 * s, x + 50 * s, y - 160 * s), fill(0x4A3220))
        for j in range(7):
            a = j / 7 * math.pi + math.pi
            c.drawCircle(x + math.cos(a) * 90 * s, y - 190 * s + math.sin(a) * 30 * s, 9 * s, fill(0x6B4A2A))


def banner(c, x, y, s=1.0):
    """The final show's banner hung over the square."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sx in (-1, 1):
        c.drawLine(sx * 560, -120, sx * 520, -40, stroke(0x2F3442, 6))
    shape(c, rrect_path(-560, -60, 1120, 230, 26), 0xE2453C, w=8)
    shape(c, rrect_path(-530, -36, 1060, 182, 18), 0xFFD23C, w=5)
    text(c, "SHOW DO BETO", 0, 60, 110, 0xE2453C)
    text(c, "INGRESSOS ESGOTADOS", 0, 132, 52, INK)
    for j in range(14):
        cc = (0xFFFFFF, 0xFF6FA8, 0x6EC8FF)[j % 3]
        c.drawCircle(-520 + j * 80, -60, 12, fill(cc))
    c.restore()


def bleachers(c, x, y, s=1.0):
    """Rows of seats at the back of the square, for the final crowd."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(4):
        shape(c, rrect_path(-1300, -260 - k * 150, 2600, 40, 8), (0x2F5DA8, 0x3D7CC9)[k % 2], w=5)
        c.drawRect(skia.Rect.MakeLTRB(-1300, -220 - k * 150, 1300, -110 - k * 150), fill(0x24324F))
    c.restore()


def heads(c, x, y, s=1.0, n=26, seed=3):
    """A packed audience on the bleachers: many tiny heads with raised phones and popcorn."""
    rr = random.Random(seed)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for row in range(4):
        for k in range(n):
            hx = -1250 + k * (2500 / n) + rr.uniform(-20, 20) + (row % 2) * 40
            hy = -270 - row * 150 + math.sin(k * 1.7 + row) * 6
            col_ = rr.choice((0xE2453C, 0x4DABF7, 0xFFD23C, 0x3E8E41, 0xB46BFF, 0xFF8A3D, 0xFFFFFF))
            shape(c, rrect_path(hx - 32, hy - 10, 64, 80, 16), col_, w=4)
            circle(c, hx, hy - 40, 30, rr.choice((0xF6C9A4, 0xE3A877, 0xB97A50, 0x7E4E31)), w=4)
            c.drawCircle(hx - 10, hy - 44, 4, fill(INK))
            c.drawCircle(hx + 10, hy - 44, 4, fill(INK))
            c.drawArc(skia.Rect.MakeLTRB(hx - 12, hy - 40, hx + 12, hy - 20), 0, 180, False, stroke(INK, 3))
            if rr.random() < 0.35:
                c.drawLine(hx + 26, hy, hx + 40, hy - 90, stroke(INK, 5))
                shape(c, rrect_path(hx + 26, hy - 130, 30, 48, 6), 0x1E1E24, w=3)
                c.drawRect(skia.Rect.MakeXYWH(hx + 31, hy - 124, 20, 36), fill(0xBFE3F7))
    c.restore()


# =========================================================================== overlays
def countdown(t0, step):
    """Big 3, 2, 1 in a red circle (the clothes come back at the end)."""
    def fn(c, t):
        k = int((t - t0) / step)
        if k > 2:
            return
        u = (t - t0 - k * step) / step
        sc = 1.4 - 0.4 * min(1.0, u / 0.25)
        c.save()
        c.translate(870, 620)
        c.scale(sc, sc)
        circle(c, 0, 0, 110, 0xE2453C, w=8)
        text(c, str(3 - k), 0, 52, 150, 0xFFFFFF)
        c.restore()
        text(c, "SEGUNDOS", 870, 790, 44, 0xFFFFFF, outline=8)
    return (t0, t0 + 3 * step, fn)


def phone_video(t0, t1):
    """Beto's video on a phone: views and hearts going up."""
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.3)
        c.save()
        c.translate(540, 940)
        c.scale(u, u)
        shape(c, rrect_path(-310, -540, 620, 1080, 70), 0x1E1E24, w=10)
        S._vgrad(c, -270, -460, 270, 330, 0xFFD9B0, 0xF1E6D2)
        circle(c, 0, -160, 120, 0xF6C9A4, w=7)                         # Beto in the video, kneeling w/ flower
        c.drawCircle(-40, -170, 14, fill(INK))
        c.drawCircle(40, -170, 14, fill(INK))
        c.drawArc(skia.Rect.MakeLTRB(-50, -150, 50, -90), 0, 180, False, stroke(INK, 7))
        shape(c, poly_path([(-120, -250), (-60, -300), (0, -260), (60, -300), (120, -250), (100, -220), (-100, -220)]),
              0x5A3A22, w=6)
        shape(c, rrect_path(-150, -40, 300, 300, 40), 0x3FA34D, w=7)
        flower_hand(c, 200, 60)
        views = int(12_000_000 * min(1.0, (t - t0) / max(0.4, t1 - t0 - 0.3)))
        shape(c, rrect_path(-250, 350, 500, 90, 30), 0xE2453C, w=6)
        text(c, "%s VIEWS" % format(views, ",").replace(",", "."), 0, 412, 50, 0xFFFFFF)
        text(c, "BETO DA VALSA", 0, -400, 54, INK)
        for j in range(5):
            hy = 260 - ((t - t0) * 400 + j * 90) % 500
            ch._heart(c, 220 + math.sin(j + t * 3) * 20, hy, 26, 0xF0506E)
        c.restore()
    return (t0, t1, fn)


def black(t0, t1):
    return (t0, t1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000)))


# =========================================================================== looks
def looks():
    L = VG.looks()
    beto, let = L["beto"], L["leticia"]
    L["homem_pelado"] = ch.Look(skin="light", shirt=ch.SKIN["light"], sleeve=ch.SKIN["light"], pants=ch.SKIN["light"],
                                shoes=ch.SKIN["light"], hair=0x7A7A7A, hair_style="short", eyes=0x3A2A20,
                                fx=dict(body=censor))
    L["homem_pelado"].__dict__.update({k: v for k, v in L["homem"].__dict__.items()
                                       if k in ("hair", "hair_style", "eyes", "height", "width", "extras")})
    L["beto_terno"] = ch.Look(skin="light", shirt=0x24324F, sleeve=0x24324F, pants=0x24324F, shoes=0xF2F2F2,
                              hair=0x5A3A22, hair_style="spiky", eyes=0x4A2A14, extras=("tie",), width=1.1)
    noiva = copy.copy(let)
    noiva.shirt = noiva.sleeve = noiva.pants = 0xFFFFFF
    noiva.dress = 0xFFFFFF
    noiva.fx = dict(head=veil)
    L["leticia_noiva"] = noiva
    bv = copy.copy(beto)
    bv.hair, bv.hair_style, bv.shirt, bv.sleeve = 0xDADADA, "short", 0x8C6E54, 0x8C6E54
    bv.extras = {"glasses", "mustache"}
    L["beto_velho"] = bv
    lv = copy.copy(let)
    lv.hair, lv.hair_style, lv.extras = 0xDADADA, "bun", {"glasses"}
    L["leticia_velha"] = lv
    L["filho"] = ch.Look(skin="light", shirt=0xFFD23C, pants=0x3A3F4B, shoes=0xF2F2F2, hair=0x5A3A22,
                         hair_style="spiky", eyes=0x4A2A14)
    L["filha"] = ch.Look(skin="light", shirt=0xFF8FB1, pants=0xFF8FB1, shoes=0xFFFFFF, hair=0xE8C15A,
                         hair_style="pony", eyes=0x4A2A14)
    return L


# =========================================================================== the film
def build():
    f = Film(END, fps=30)
    L = looks()
    BT._LOOKS.update(L)
    names = ["beto", "leticia", "professora", "diretora", "homem", "homem_pelado", "beto_terno", "leticia_noiva",
             "beto_velho", "leticia_velha", "filho", "filha"] + CROWD
    A = {n: f.actor(n, L[n], x=-3000, y=G) for n in names}
    bet, let, pro, dire, hom, pel = (A[k] for k in ("beto", "leticia", "professora", "diretora", "homem",
                                                     "homem_pelado"))

    def put(a, t, x, y=G, **kw):
        kw.setdefault("helm", 0.0)
        kw.setdefault("pants", 0.0)
        kw.setdefault("hold", None)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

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

    def crowd_at(t, spots, names=CROWD, **kw):
        for n, (x, y, s) in zip(names, spots):
            put(A[n], t, x, y, s=s, **kw)

    def laugh(a, t0, t1, point=1):
        arms = dict(armR=95, elbR=0) if point else dict(armR=30, elbR=120, armL=30, elbL=120)
        a.at(t0, 0.1, expr="joy", flip=point or 1, **arms)
        t, k = t0, 0
        while t < t1 - 0.1:
            a.at(t, 0.12, lean=(10 if k % 2 == 0 else 3), jump=(10 if k % 2 == 0 else 0))
            t += 0.2
            k += 1

    def tremble(a, t0, t1, to=1.0):
        a.at(t0, max(0.05, t1 - t0), "lin", shake=to)

    def head(x, y=G, s=1.0):
        return x, y - 414 * s

    def mind(t, d, x, y=G, s=1.0):
        hx, hy = head(x, y, s)
        f.effect(t, "mind", d, x=hx, y=hy, s=s)

    def sweat(t, d, x, y=G, s=1.0, seed=1):
        hx, hy = head(x, y, s)
        f.effect(t, "sweat", d, x=hx, y=hy, s=s, seed=seed)

    bub = [f.prop("b%d" % k, bubble, x=-3000, y=0, s=0.8, a=0.0, icon=0, z=2000) for k in range(3)]

    def think(t0, t1, x, y=G, s=1.0, icon=5, bs=0.75, k=0, side=1, dy=0):
        """Bubble k pops above the head at t0 (icon) and fades at t1."""
        hx, hy = head(x, y, s)
        b = bub[k]
        b.at(t0, 0, x=hx + side * 175 * bs, y=hy - 400 * bs + dy, s=bs, icon=icon, a=0.0)
        b.at(t0, 0.18, "back", a=1.0)
        b.at(t1 - 0.12, 0.12, a=0.0)
        sfx((t0, "pop", 0.6))

    def flap(a, t0, t1, rate=0.18):
        """The chicken dance: elbows flap, head bobs, little hops."""
        t, k = t0, 0
        while t < t1:
            up = k % 2 == 0
            a.at(t, rate * 0.8, armL=(70 if up else 30), armR=(70 if up else 30), elbL=-150, elbR=-150,
                 jump=(26 if up else 0), lean=(8 if up else -8))
            t += rate
            k += 1

    def waltz(a, t0, t1, cx, amp=120):
        t, k = t0, 0
        while t < t1:
            a.at(t, 0.38, x=cx + amp * math.sin(k * 0.9), flip=(1 if k % 2 == 0 else -1), jump=(12 if k % 2 else 0),
                 lean=(6 if k % 2 else -6))
            t += 0.4
            k += 1

    def kisses(a, t0, t1, x, y, tx, ty, rate=0.34, s=1.0):
        """Hand to the mouth, then throw: a heart flies to the target each time."""
        t, k = t0, 0
        while t < t1 - 0.1:
            a.at(t, rate * 0.4, armR=40, elbR=145)
            a.at(t + rate * 0.45, rate * 0.35, "out", armR=115, elbR=0)
            hx = x + 120 * s
            f.effect(t + rate * 0.5, "kiss", 0.75, x=hx, y=y - 470 * s, x2=tx, y2=ty, s=s)
            sfx((t + rate * 0.45, "pop", 0.5))
            t += rate
            k += 1

    def stand(a, t0, t1, rate=0.3):
        """Twitchy, out-of-control body: random limbs."""
        rr = random.Random(int(t0 * 10))
        t = t0
        while t < t1:
            a.at(t, rate * 0.7, armL=rr.uniform(10, 170), armR=rr.uniform(10, 170), elbL=rr.uniform(-90, 90),
                 elbR=rr.uniform(-90, 90), lean=rr.uniform(-12, 12), jump=rr.uniform(0, 30))
            t += rate

    def steps(t0, t1, kind="step_tile", gap=0.14, g=0.45):
        t = t0
        while t < t1:
            sfx((t, kind, g))
            t += gap

    def kneel(a, t, x, flip=1, **kw):
        put(a, t, x, G + 150, flip=flip, legL=-30, legR=30, **kw)

    vas = f.prop("vaso", vaso, x=540, y=G + 40, s=1.0, hole=1.0, z=0)
    bin_ = f.prop("bin", VG.bin_, x=650, y=G + 10, s=0.8, wob=0.0, z=-40)
    lid = f.prop("lid", VG.lid, x=-3000, y=0, s=0.8, rot=-20, z=500)
    dsk = f.prop("desks", VG.desks, x=540, y=G + 120, s=0.85, z=300)
    ban = f.prop("banner", banner, x=540, y=180, s=1.0, z=-3000)
    blc = f.prop("bleachers", bleachers, x=540, y=G - 40, s=1.0, z=-2500)
    hds = f.prop("heads", heads, x=540, y=G - 40, s=1.0, z=-2400)
    hedge = f.prop("hedge", lambda c, x, y, s=1.0: [CN.planter(c, x + k * 250 * s, y, s, seed=k + 30, n=10)
                                                   for k in range(-3, 4)], x=540, y=G + 150, s=1.1, z=900)
    lamp_hide = f.prop("planter_hide", lambda c, x, y, s=1.0: CN.planter(c, x, y, s, seed=41, n=12),
                       x=760, y=G + 60, s=1.7, z=900)

    # ===================================================================== 1. the rule (0 .. 4.55)
    t = 0.0                                                          # hook: a man thinks of dancing; his body DANCES
    put(A["e3"], t, 540, G, expr="shock", **ARMS_UP)
    stand(A["e3"], 0.05, 1.75, 0.2)
    crowd_at(t, [(170, G + 70, 0.85), (930, G + 70, 0.85)], names=["e1", "e5"], expr="shock", looky=0.1)
    A["e5"].at(t, 0, flip=-1)
    think(0.0, 1.7, 540, icon=15, bs=0.7)
    mind(0.0, 1.7, 540)
    sh(t, 1.7, "avenida", (540, G - 330, 1.12), (540, G - 340, 1.25), cast=["e3", "e1", "e5"], props=["b0"])
    ui(rule(0.1, B1[0], "REGRA: OS PENSAMENTOS CONTROLAM O CORPO"))
    sfx((0.05, "boing", 0.7), (0.4, "whoosh", 0.5), (0.9, "boing", 0.5))
    t = 1.7                                                          # his face: he can't stop
    put(A["e3"], t, 540, G, expr="worried", **ARMS_UP)
    stand(A["e3"], t, 3.0, 0.2)
    sh(t, 3.0, "avenida", close(540), push(close(540), 1.1), cast=["e3"])
    t = 3.0                                                          # wide: the whole avenue moves with its thoughts
    crowd_at(t, [(140, G + 30, 0.8), (430, G + 20, 0.8), (720, G + 20, 0.8), (980, G + 30, 0.8)],
             names=["e3", "e6", "e2", "e8"], expr="shock")
    stand(A["e3"], t, B1[0], 0.2)
    A["e6"].walk(t, B1[0], 330, kind="run")
    A["e6"].at(t, 0, flip=-1, expr="joy")
    A["e2"].at(t, 0, **ARMS_UP)
    think(t, B1[0], 430, s=0.8, icon=8, bs=0.55, k=1)
    think(t + 0.2, B1[0], 980, s=0.8, icon=13, bs=0.55, k=2)
    sh(t, B1[0], "avenida", (560, 1060, 0.9), (560, 1080, 0.95), cast=["e3", "e6", "e2", "e8"], props=["b1", "b2"])

    # ===================================================================== embarrassing -> the body does it (4.55 .. 10.12)
    t = B0[1]                                                        # a lady at the bakery thinks of singing
    put(A["e5"], t, 900, G, expr="smile")
    A["e5"].at(w(1, "algo"), 0.2, expr="shock")
    think(w(1, "alguém"), w(1, "seu"), 900, icon=13, bs=0.7)
    sh(t, w(1, "seu") - 0.05, "avenida", (900, G - 340, 1.2), (880, G - 340, 1.3), cast=["e5"], props=["b0"],
       front=CN.fg_leaves((900, G - 340, 1.2)))
    t = w(1, "seu") - 0.05                                           # ...and she SINGS, arms wide, everyone stares
    put(A["e5"], t, 540, G, expr="joy", armL=120, elbL=10, armR=120, elbR=10)
    for k in range(6):
        A["e5"].at(t + k * 0.25, 0.2, talk=(1.0 if k % 2 == 0 else 0.3), lean=(6 if k % 2 else -6))
    crowd_at(t, [(170, G + 50, 0.85), (910, G + 50, 0.85)], names=["e1", "e8"], expr="shock")
    A["e8"].at(t, 0, flip=-1)
    mind(t, w(1, "aquilo") - t, 540)
    sh(t, w(1, "aquilo") - 0.05, "avenida", (540, G - 330, 1.15), (540, G - 330, 1.22), cast=["e5", "e1", "e8"])
    ui(rule(t, B1[1], "PENSOU EM VERGONHA? O CORPO FAZ SOZINHO"))
    sfx((t + 0.1, "sparkle", 0.5), (t + 0.6, "boing", 0.5))
    t = w(1, "aquilo") - 0.05                                        # her face: mortified, the arms still going
    put(A["e5"], t, 540, G, expr="cry", armL=130, elbL=10, armR=130, elbR=10, shake=0.6)
    sh(t, B1[1], "avenida", xclose(540), push(xclose(540), 1.12), cast=["e5"])
    f.effect(t, "glow", B1[1] - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)

    # ===================================================================== everyone careful (10.12 .. 13.53)
    t = B0[2]
    crowd_at(t, [(100, G + 30, 0.8), (380, G + 10, 0.8), (700, G + 10, 0.8), (980, G + 30, 0.8)],
             names=["e2", "e4", "e6", "e7"], expr="effort", looky=0.4, **THINK)
    for n, dx in zip(["e2", "e4", "e6", "e7"], (140, 120, -120, -140)):
        A[n].walk(t, w(2, "cuidado"), A[n].value(t)["x"] + dx)
    sh(t, w(2, "cuidado") - 0.05, "praca", (540, 1060, 0.88), (540, 1060, 0.92), cast=["e2", "e4", "e6", "e7"],
       front=CN.fg_leaves((540, 1060, 0.88)))
    t = w(2, "cuidado") - 0.05
    put(A["e2"], t, 540, G, expr="effort", armL=150, elbL=90, armR=150, elbR=90)
    think(t + 0.1, B1[2], 540, icon=14, bs=0.7)
    sh(t, B1[2], "praca", close(540), push(close(540), 1.08), cast=["e2"], props=["b0"])
    ui(tag(t + 0.1, B1[2], "NÃO PENSE EM NADA!"))

    # ===================================================================== 2. the naked man (13.53 .. 18.36)
    t = B0[3]
    put(hom, t, 160, G, expr="smile")
    hom.walk(t, w(3, "pelado"), 520)
    think(w(3, "pensou"), w(3, "e") + 0.2, 540, icon=1, bs=0.7)
    hom.at(w(3, "pelado"), 0.2, expr="shock")
    sh(t, w(3, "e") - 0.05, "avenida", (420, G - 330, 1.15), (500, G - 330, 1.22), cast=["homem"], props=["b0"])
    t = w(3, "e") - 0.05                                             # POOF: the clothes are gone
    put(pel, t + 0.35, 540, G, expr="shock", armL=30, elbL=-120, armR=30, elbR=-120)
    put(hom, t, 540, G, expr="shock")
    hom.at(t + 0.35, 0, x=-3000)
    crowd_at(t, [(150, G + 60, 0.85), (930, G + 60, 0.85)], names=["e1", "e7"], expr="smile")
    A["e7"].at(t, 0, flip=-1)
    for n in ("e1", "e7"):
        A[n].at(t + 0.45, 0.15, expr="shock", armL=150, elbL=150, armR=150, elbR=150)
    f.effect(t + 0.3, "flash", 0.25)
    f.effect(t + 0.3, "burst", 0.5, x=540, y=G - 260, s=1.4)
    sh(t, w(3, "por") - 0.05, "avenida", (540, G - 340, 1.15), (540, G - 340, 1.3), cast=["homem", "homem_pelado",
                                                                                       "e1", "e7"])
    sfx((t + 0.3, "pop", 0.8), (t + 0.35, "whoosh", 0.5), (t + 0.6, "laugh_crowd", 0.5))
    ui(pow_(t + 0.3, t + 1.0, "SUMIU!"))
    t = w(3, "por") - 0.05                                           # he hides behind a flower pot, 3.. 2.. 1..
    put(pel, t, 620, G - 20, expr="cry", armL=150, elbL=150, armR=150, elbR=150, shake=0.8)
    pel.at(t + 0.2, 0.25, y=G + 160, squash=0.9)
    put(hom, B1[3] - 0.25, 620, G + 160, expr="happy", squash=0.9)
    pel.at(B1[3] - 0.25, 0, x=-3000)
    sh(t, B1[3], "avenida", (640, G - 300, 1.35), (640, G - 300, 1.45), cast=["homem_pelado", "homem"],
       props=["planter_hide"])
    lamp_hide.at(t, 0, x=640, y=G + 120, s=1.9)
    ui(countdown(w(3, "três"), (B1[3] - 0.25 - w(3, "três")) / 3))
    sfx((w(3, "três"), "tick", 0.7), (w(3, "três") + 0.33, "tick", 0.7), (w(3, "três") + 0.66, "tick", 0.7),
        (B1[3] - 0.25, "pop", 0.8))

    # ===================================================================== 3. the teacher runs away (18.36 .. 23.28)
    t = B0[4]
    put(pro, t, 300, G, expr="smile", armR=150, elbR=-20, flip=-1)
    crowd_at(t, [(560, G - 60, 0.72), (820, G - 60, 0.72)], names=["e4", "e7"], expr="neutral", looky=-0.2)
    sh(t, w(4, "em") - 0.05, "sala", (480, G - 400, 1.0), (500, G - 400, 1.05), cast=["professora", "e4", "e7"],
       props=["desks"], front=CN.fg_desk((480, G - 400, 1.0)))
    dsk.at(t, 0, x=700, s=0.75)
    t = w(4, "em") - 0.05                                            # she thinks: EXIT
    put(pro, t, 540, G, expr="smug", **THINK)
    think(t + 0.05, w(4, "e") - 0.05, 540, icon=3, bs=0.6, dy=40)
    sh(t, w(4, "e") - 0.05, "sala", close(540), push(close(540), 1.1), cast=["professora"], props=["b0"])
    t = w(4, "e") - 0.05                                             # the legs start: she leans back, they pull
    put(pro, t, 380, G, expr="shock", lean=-14, armL=150, elbL=20, armR=150, elbR=20)
    pro.walk(t, w(4, "começaram") + 0.1, 900, kind="run")
    mind(t, w(4, "começaram") - t + 0.1, 540)
    crowd_at(t, [(200, G + 40, 0.8)], names=["e4"], expr="shock")
    sh(t, w(4, "começaram") + 0.05, "sala", (560, G - 330, 1.2), (640, G - 330, 1.25), cast=["professora", "e4"])
    steps(t, w(4, "começaram"), gap=0.1)
    t = w(4, "começaram") + 0.05                                     # ...out of the school's front door
    put(pro, t, 540, G, expr="shock", lean=-10, **ARMS_UP)
    pro.walk(t, B1[4], 1250, kind="run")
    f.effect(t, "dust", B1[4] - t, x=540, y=G, s=1.2)
    f.effect(t, "speed", B1[4] - t)
    sh(t, B1[4], "escola", (560, G - 380, 1.0), (900, G - 380, 1.05), cast=["professora"])
    ui(rule(t, B1[4], "ELA VÊ TUDO, MAS NÃO CONSEGUE PARAR!"))
    steps(t, B1[4], "step_concrete", 0.1, 0.5)
    sfx((t + 0.05, "door_open", 0.6))

    # ===================================================================== 4. Beto (23.28 .. 30.29)
    t = B0[5]
    put(bet, t, 540, G, expr="worried", looky=0.5, armL=20, elbL=60, armR=20, elbR=60)
    crowd_at(t, [(140, G + 40, 0.85), (960, G + 40, 0.85)], names=["e2", "e8"])
    A["e2"].walk(t, w(5, "o"), 360)
    A["e8"].at(t, 0, flip=-1)
    A["e8"].walk(t, w(5, "o"), 760)
    sh(t, w(5, "o") - 0.05, "avenida", (1100, 1080, 0.88), (540, 1080, 0.92), cast=["beto", "e2", "e8"])
    t = w(5, "o") - 0.05
    put(bet, t, 540, G, expr="worried", looky=0.5, lookx=-0.3, armL=20, elbL=130, armR=20, elbR=130)
    sh(t, B1[5], "avenida", close(540), push(close(540), 1.08), cast=["beto"], front=CN.fg_leaves(close(540)))
    ui(name(w(5, "beto") - 0.1, B1[5] + 0.6, "BETO"))
    sfx((w(5, "beto"), "sparkle", 0.4))
    t = B0[6]                                                        # so shy: someone waves, he hides his face
    put(bet, t, 380, G, expr="worried", looky=0.6)
    put(A["e6"], t, 820, G, flip=-1, expr="happy", armR=160, elbR=20)
    bet.at(t + 0.5, 0.2, expr="shock", armL=150, elbL=150, armR=150, elbR=150, squash=0.94)
    f.effect(t + 0.5, "glow", w(6, "que") - t - 0.5, x=380, y=G - 430, s=0.3, color=0xFF3A2A)
    sh(t, w(6, "que") - 0.05, "avenida", (600, G - 330, 1.2), (600, G - 330, 1.27), cast=["beto", "e6"])
    ui(tag(w(6, "tímido") - 0.1, w(6, "que") - 0.05, "TIMIDEZ: 1000%"))
    t = w(6, "que") - 0.05                                           # thoughts everywhere he can't control
    put(bet, t, 540, G, expr="shock", shake=0.6)
    think(t, w(6, "nem"), 540, icon=2, bs=0.5, k=0, side=1, dy=60)
    think(t + 0.35, w(6, "nem"), 540, icon=4, bs=0.5, k=1, side=-1, dy=60)
    think(t + 0.7, w(6, "nem"), 540, icon=6, bs=0.45, k=2, side=1, dy=-180)
    sweat(t, w(6, "nem") - t, 540)
    sh(t, w(6, "nem") - 0.05, "avenida", (540, G - 520, 1.5), (540, G - 520, 1.62), cast=["beto"],
       props=["b0", "b1", "b2"])
    t = w(6, "nem") - 0.05                                           # his body twitches on its own
    put(bet, t, 540, G, expr="worried")
    stand(bet, t, B1[6], 0.22)
    mind(t, B1[6] - t, 540)
    sh(t, B1[6], "avenida", med(540), push(med(540), 1.08), cast=["beto"])
    ui(rule(t, B1[6], "BETO: TÍMIDO DEMAIS PARA SE CONTROLAR"))
    sfx((t + 0.1, "boing", 0.4), (t + 0.7, "boing", 0.4))

    # ===================================================================== 5. first day (30.29 .. 33.95)
    t = B0[7]
    crowd_at(t, [(240, G, 0.85), (860, G, 0.85)], names=["e1", "e4"], expr="smile")
    A["e1"].walk(t, w(7, "professora"), 460)
    A["e4"].at(t, 0, flip=-1)
    A["e4"].walk(t, w(7, "professora"), 640)
    put(bet, t, 540, G + 60, expr="worried", looky=-0.3)
    bet.walk(t, w(7, "professora"), 560, y1=G + 30)
    sh(t, w(7, "professora") - 0.05, "escola", (540, 900, 0.82), (540, 980, 0.9), cast=["e1", "e4", "beto"])
    ui(tag(t + 0.15, w(7, "professora") - 0.05, "1º DIA DE AULA"))
    t = w(7, "professora") - 0.05                                    # the teacher: "Beto, introduce yourself!"
    put(pro, t, 760, G - 40, expr="happy", flip=-1, **POINT)
    crowd_at(t, [(200, G + 40, 0.75), (480, G + 40, 0.75)], names=["e1", "beto"], expr="neutral")
    bet.at(t, 0, expr="shock")
    sh(t, B1[7], "sala", (540, G - 380, 1.0), (540, G - 380, 1.08), cast=["professora", "e1", "beto"],
       props=["desks"])
    dsk.at(t, 0, x=360, s=0.8)
    ui(tag(w(7, "pediu"), B1[7], "\"BETO, SE APRESENTE!\""))

    # ===================================================================== 6. he stands... (33.95 .. 37.68)
    t = B0[8]
    crowd_at(t, [(180, G - 40, 0.78), (900, G - 40, 0.78)], names=["e1", "e4"], expr="neutral")
    put(bet, t, 540, G + 40, s=0.78, expr="worried")
    bet.at(t + 0.2, 0.3, "back", y=G - 60)
    for n, lx in (("e1", 1.0), ("e4", -1.0)):
        A[n].at(t + 0.3, 0.2, lookx=lx, turn=lx * 0.3)
    sh(t, w(8, "ficou") - 0.05, "sala", (540, G - 420, 1.05), (540, G - 440, 1.12), cast=["e1", "beto", "e4"],
       props=["desks"])
    dsk.at(t, 0, x=540, s=0.85)
    t = w(8, "ficou") - 0.05                                         # nervous: sweat, red, ticking
    put(bet, t, 540, G, expr="shock", shake=0.6)
    tremble(bet, t, w(8, "pensou"), 1.8)
    sweat(t, w(8, "pensou") - t, 540)
    f.effect(t, "glow", w(8, "pensou") - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    sh(t, w(8, "pensou") - 0.05, "sala", xclose(540), push(xclose(540), 1.12), cast=["beto"])
    sfx((t + 0.2, "tick", 0.6), (t + 0.6, "tick", 0.6), (t + 1.0, "tick", 0.7))
    t = w(8, "pensou") - 0.05                                        # the thought: RUN
    put(bet, t, 540, G, expr="worried", shake=0.8)
    think(t + 0.05, B1[8], 540, icon=2, bs=0.6, dy=40)
    for k in range(4):
        bet.at(t + 0.3 + k * 0.25, 0.12, lookx=(0.8 if k % 2 == 0 else -0.8))
    sh(t, B1[8], "sala", close(540), push(close(540), 1.1), cast=["beto"], props=["b0"],
       front=CN.fg_desk(close(540)))

    # ===================================================================== 7. the legs run around the room (37.68 .. 41.86)
    t = B0[9]
    put(bet, t, 540, G, expr="shock", lean=-16, armL=150, elbL=30, armR=150, elbR=30)
    bet.walk(t, w(9, "correr") - 0.05, 560, kind="run")
    mind(t, w(9, "correr") - t, 540)
    sh(t, w(9, "correr") - 0.05, "sala", med(540), push(med(540), 1.1), cast=["beto"])
    sfx((t + 0.05, "boing", 0.5))
    steps(t, w(9, "correr"), gap=0.09)
    t = w(9, "correr") - 0.05                                        # around the room, past the desks
    put(bet, t, -150, G, expr="shock", lean=10, **ARMS_UP)
    bet.walk(t, w(9, "sem") - 0.05, 1250, kind="run")
    crowd_at(t, [(240, G - 50, 0.72), (840, G - 50, 0.72)], names=["e1", "e4"], expr="shock")
    A["e1"].at(t + 0.6, 0.3, lookx=1.0)
    A["e4"].at(t + 0.6, 0.3, lookx=1.0)
    f.effect(t, "speed", w(9, "sem") - t)
    sh(t, w(9, "sem") - 0.05, "sala", (300, 1060, 0.86), (800, 1060, 0.86), cast=["beto", "e1", "e4"],
       props=["desks"])
    steps(t, w(9, "sem"), gap=0.09)
    t = w(9, "sem") - 0.05                                           # ...and back, can't stop; the class laughs
    put(bet, t, 1250, G + 80, expr="cry", lean=-10, flip=-1, **ARMS_UP)
    bet.walk(t, B1[9], -200, kind="run")
    put(pro, t, 1000, G - 30, expr="shock", s=0.85, flip=-1)
    crowd_at(t, [(240, G - 50, 0.72), (600, G - 50, 0.72)], names=["e1", "e4"])
    laugh(A["e1"], t, B1[9], 1)
    laugh(A["e4"], t, B1[9], 1)
    f.effect(t, "dust", B1[9] - t, x=700, y=G + 80, s=1.0)
    sh(t, B1[9], "sala", (560, 1080, 0.88), (520, 1080, 0.9), cast=["beto", "professora", "e1", "e4"])
    ui(tag(t + 0.1, B1[9], "VOLTA Nº 7"))
    sfx((t + 0.2, "laugh_crowd", 0.5))
    steps(t, B1[9], gap=0.09)

    # ===================================================================== 8. hugging the trash can (41.86 .. 45.5)
    t = B0[10]
    put(bet, t, 540, G, expr="effort", lean=-8, armL=40, elbL=-60, armR=40, elbR=-60)
    bet.walk(t, w(10, "mas") - 0.05, 560, kind="run")
    sh(t, w(10, "mas") - 0.05, "sala", close(540), push(close(540), 1.1), cast=["beto"])
    ui(tag(t + 0.1, w(10, "mas") - 0.05, "PARA! PARA! PARA!"))
    steps(t, w(10, "mas"), gap=0.09)
    t = w(10, "mas") - 0.05                                          # BONK into the trash bin
    put(bet, t, 120, G, expr="shock", lean=20, **ARMS_UP)
    bet.walk(t, t + 0.55, 450, kind="run")
    bet.at(t + 0.55, 0.15, lean=-20, expr="dizzy", armL=95, elbL=-40, armR=95, elbR=-40)
    bin_.at(t, 0, x=680, s=0.8)
    lid.at(t, 0, x=-3000)
    f.punch(t + 0.55, 0.2)
    f.shake(t + 0.55, 0.3, 20)
    sh(t, w(10, "uma") - 0.05, "sala", (420, G - 330, 1.2), (480, G - 330, 1.3), cast=["beto"], props=["bin"])
    sfx((t + 0.55, "metal", 0.8), (t + 0.6, "boing", 0.5))
    ui(pow_(t + 0.55, w(10, "uma") + 0.1, "BONK!"))
    t = w(10, "uma") - 0.05                                          # ...and hugs it with love
    put(bet, t, 470, G, expr="love", lean=-24, armL=100, elbL=-50, armR=100, elbR=-50)
    lid.at(t, 0, x=430, y=G - 520, rot=-15, s=0.7)
    f.effect(t, "hearts", B1[10] - t + 0.3, x=560, y=G - 500, s=1.0)
    sh(t, B1[10], "sala", (580, G - 330, 1.35), (580, G - 330, 1.45), cast=["beto"], props=["bin", "lid"])
    ui(tag(t + 0.05, B1[10] + 0.3, "ABRAÇO NA LIXEIRA"))
    sfx((t + 0.1, "laugh_crowd", 0.7))

    # ===================================================================== 9. brakes -> the principal (45.5 .. 49.48)
    t = B0[11]
    put(bet, t, -200, G, expr="shock", lean=14, **ARMS_UP)
    bet.walk(t, w(11, "deu") - 0.25, 520, kind="run")
    bet.at(w(11, "deu") - 0.3, 0.25, "out", lean=-30, armL=60, elbL=-20, armR=60, elbR=-20, expr="effort")
    f.effect(w(11, "deu") - 0.35, "dust", 0.8, x=520, y=G, s=1.4)
    f.effect(w(11, "deu") - 0.3, "zap", 0.4, x=470, y=G - 20, s=0.7, color=0xFFD23C)
    sh(t, w(11, "deu") - 0.05, "corredor", (300, G - 330, 1.15), (520, G - 330, 1.22), cast=["beto"])
    steps(t, w(11, "parar") + 0.2, "step_tile", 0.09)
    sfx((w(11, "parar") + 0.25, "freada", 1.0))
    t = w(11, "deu") - 0.05                                          # phew... he looks up
    put(bet, t, 540, G, expr="happy")
    bet.at(t + 0.45, 0.2, expr="shock", looky=-0.6, lookx=0.3)
    sh(t, w(11, "a") - 0.05, "corredor", close(540), push(close(540), 1.08), cast=["beto"])
    t = w(11, "a") - 0.05                                            # the principal, from below
    put(dire, t, 540, G, expr="angry", **FISTS)
    sh(t, B1[11], "corredor", (540, G - 260, 1.5), (540, G - 300, 1.7), cast=["diretora"], e="out")
    ui(name(t + 0.05, B1[11] + 0.4, "DIRETORA"))
    sfx((t + 0.05, "thud", 0.8))

    # ===================================================================== 10. he thinks of vanishing (49.48 .. 52.76)
    t = B0[12]
    put(bet, t, 330, G, expr="shock", s=0.95, shake=0.6, **ARMS_UP)
    put(dire, t, 760, G, flip=-1, expr="angry", **FISTS)
    dire.at(t + 0.2, 1.4, lean=-8)
    bet.at(t + 0.2, 1.2, squash=0.88)
    tremble(bet, t, w(12, "pensou"), 1.6)
    sh(t, w(12, "pensou") - 0.05, "corredor", (560, G - 380, 1.15), (560, G - 400, 1.25), cast=["beto", "diretora"])
    t = w(12, "pensou") - 0.05
    put(bet, t, 540, G, expr="worried", shake=0.7)
    think(t + 0.05, B1[12], 540, icon=4, bs=0.6, dy=40)
    sh(t, B1[12], "corredor", close(540), push(close(540), 1.1), cast=["beto"], props=["b0"])

    # ===================================================================== 11. walking backwards, clumsy (52.76 .. 57.35)
    t = B0[13]
    put(bet, t, 540, G, expr="smug", flip=1, lookx=0.5, armL=50, elbL=-90, armR=50, elbR=-90)
    bet.walk(t, w(13, "de") - 0.05, 420)
    mind(t, w(13, "de") - t, 540)
    sh(t, w(13, "de") - 0.05, "corredor", med(500), push(med(500), 1.05), cast=["beto"])
    sfx((t + 0.1, "step_tile", 0.3), (t + 0.5, "step_tile", 0.3), (t + 0.9, "step_tile", 0.3))
    t = w(13, "de") - 0.05                                           # moonwalking away... she watches
    put(bet, t, 560, G, expr="smug", flip=1, lookx=0.6, armL=50, elbL=-90, armR=50, elbR=-90)
    bet.walk(t, w(13, "sem") - 0.05, 160)
    put(dire, t, 900, G - 20, flip=-1, expr="angry", s=0.95, **FISTS)
    put(A["e1"], t, -80, G - 60, s=0.75, expr="shock", lookx=1.0)
    sh(t, w(13, "sem") - 0.05, "corredor", (420, 1060, 0.85), (400, 1060, 0.88), cast=["beto", "diretora", "e1"])
    for k in range(5):
        sfx((t + 0.3 * k, "step_tile", 0.3))
    t = w(13, "sem") - 0.05                                          # ...BONK into the lockers
    put(bet, t, 160, G, expr="smug", flip=1, lookx=0.6, armL=50, elbL=-90, armR=50, elbR=-90)
    bet.walk(t, t + 0.3, 40)
    bet.at(t + 0.35, 0.15, expr="dizzy", lean=-14, squash=0.9)
    f.effect(t + 0.4, "stars", B1[13] - t - 0.4, x=40, y=G - 520, s=0.8)
    f.punch(t + 0.35, 0.2)
    sh(t, B1[13], "corredor", (180, G - 330, 1.25), (180, G - 330, 1.35), cast=["beto"])
    sfx((t + 0.35, "metal_heavy", 0.8), (t + 0.4, "boing", 0.6))
    ui(pow_(t + 0.35, B1[13], "BONK!"))

    # ===================================================================== 12. Letícia (57.35 .. 63.56)
    t = B0[14]
    put(bet, t, 540, G, expr="love", looky=-0.3, **THINK)
    sh(t, w(14, "conquistar") - 0.05, "praca", med(540), push(med(540), 1.06), cast=["beto"],
       front=CN.fg_leaves(med(540)))
    ui(tag(w(14, "objetivo") - 0.1, w(14, "letícia") - 0.05, "OBJETIVO:"))
    t = w(14, "conquistar") - 0.05
    put(bet, t, 540, G, expr="angry", **FLEX)
    f.effect(t, "rays", w(14, "letícia") - t, x=540, y=900)
    sh(t, w(14, "letícia") - 0.05, "praca", close(540), push(close(540), 1.12), cast=["beto"])
    sfx((t, "rise", 0.5))
    t = w(14, "letícia") - 0.05                                      # Letícia, slow and shining
    put(let, t, 540, G, expr="happy", armR=150, elbR=100)
    f.effect(t + 0.1, "sparkle", w(14, "mais") - t, x=540, y=G - 500, s=1.3)
    sh(t, w(14, "mais") - 0.05, "praca", close(540), push(close(540), 1.12), cast=["leticia"],
       front=CN.fg_leaves(close(540)))
    ui(name(t + 0.05, w(14, "mais"), "LETÍCIA"))
    sfx((t + 0.1, "sparkle", 0.6))
    t = w(14, "mais") - 0.05                                         # the whole square turns its head
    put(let, t, 120, G, expr="smile")
    let.walk(t, w(14, "cidade"), 380)
    crowd_at(t, [(660, G - 20, 0.8), (1060, G + 10, 0.85)], names=["e2", "e7"], expr="love", flip=-1, lookx=-1.0)
    put(bet, t, 870, G + 110, s=0.9, expr="love", flip=-1, lookx=-1.0)
    f.effect(t, "hearts", w(14, "cidade") - t + 0.3, x=870, y=G - 450, s=1.0)
    sh(t, w(14, "cidade") - 0.05, "praca", (560, G - 380, 0.95), (560, G - 380, 1.0), cast=["leticia", "e2", "e7",
                                                                                          "beto"])
    t = w(14, "cidade") - 0.05                                       # the daydream: together, hearts everywhere
    put(bet, t, 420, G, expr="love", flip=1, armR=70, elbR=10)
    put(let, t, 660, G, expr="love", flip=-1, armR=70, elbR=10)
    for k in range(3):
        bet.at(t + k * 0.25, 0.2, jump=(20 if k % 2 == 0 else 0))
        let.at(t + k * 0.25, 0.2, jump=(20 if k % 2 == 0 else 0))
    f.effect(t, "hearts", B1[14] - t, x=540, y=G - 600, s=1.4, n=9)
    sh(t, B1[14], "sonho2", (540, G - 360, 1.25), (540, G - 380, 1.4), cast=["beto", "leticia"])
    sfx((t, "sparkle", 0.6))

    # ===================================================================== 13. courage, the invitation (63.56 .. 67.02)
    t = B0[15]
    put(bet, t, 540, G, expr="angry", **FLEX)
    bet.at(t + 0.2, 0.25, "back", jump=30)
    bet.at(t + 0.45, 0.2, jump=0)
    f.effect(t + 0.2, "rays", w(15, "e") - t, x=540, y=900)
    sh(t, w(15, "e") - 0.05, "avenida", (540, G - 260, 1.4), (540, G - 300, 1.65), cast=["beto"])
    ui(tag(w(15, "coragem") - 0.1, w(15, "e") - 0.05, "CORAGEM: 2%"))
    sfx((t + 0.2, "rise", 0.5))
    t = w(15, "e") - 0.05                                            # he walks to her
    put(bet, t, 120, G, expr="smug")
    bet.walk(t, B1[15], 420)
    put(let, t, 820, G, flip=-1, expr="smile")
    sh(t, B1[15], "praca", (420, G - 330, 1.1), (560, G - 330, 1.16), cast=["beto", "leticia"],
       front=CN.fg_leaves((420, G - 330, 1.1)))

    # ===================================================================== 14. "Letícia, eu... eu..." (67.02 .. 72.73)
    t = B0[16]
    put(bet, t, 420, G, expr="smile")
    bet.walk(t, w(16, "respirou") - 0.2, 560)
    put(let, t, 820, G, flip=-1, expr="smile")
    sh(t, w(16, "respirou") - 0.05, "praca", (660, G - 340, 1.25), (680, G - 350, 1.32), cast=["beto", "leticia"])
    t = w(16, "respirou") - 0.05                                     # deep breath
    put(bet, t, 540, G, expr="effort")
    bet.at(t + 0.1, 0.5, squash=1.08, armL=40, elbL=20, armR=40, elbR=20)
    bet.at(t + 1.0, 0.3, squash=1.0)
    sh(t, w(16, "letícia") - 0.05, "praca", close(540), push(close(540), 1.08), cast=["beto"])
    sfx((t + 0.1, "rise", 0.4))
    t = w(16, "letícia") - 0.05                                      # "Letícia, I... I..."
    put(bet, t, 540, G, expr="shock", shake=0.6, talk=0.5)
    tremble(bet, t, B1[16], 2.4)
    sweat(t, B1[16] - t, 540, seed=4)
    sh(t, B1[16], "praca", xclose(540), push(xclose(540), 1.15), cast=["beto"])
    f.effect(t, "glow", B1[16] - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    ui(tag(t + 0.05, B1[16], "\"LETÍCIA, EU... EU...\""))

    # ===================================================================== 15. the kiss thought (72.73 .. 75.67)
    t = B0[17]
    put(bet, t, 540, G, expr="worried", lookx=0.4)
    sh(t, w(17, "pensou") - 0.05, "praca", close(540), push(close(540), 1.06), cast=["beto"])
    t = w(17, "pensou") - 0.05
    put(bet, t, 540, G, expr="shock")
    think(w(17, "beijá-la") - 0.1, B1[17], 540, icon=6, bs=0.6, dy=40)
    for k in range(4):
        bet.at(w(17, "beijá-la") + 0.1 + k * 0.15, 0.1, lookx=(0.7 if k % 2 == 0 else -0.7))
    sh(t, B1[17], "praca", (540, G - 520, 1.7), (540, G - 520, 1.95), cast=["beto"], props=["b0"])
    ui(tag(w(17, "beijá-la") + 0.2, B1[17], "NÃO PENSA NISSO!"))

    # ===================================================================== 16. flying kisses (75.67 .. 79.08)
    t = B0[18]
    put(bet, t, 540, G, expr="shock", armR=40, elbR=145)
    mind(t, w(18, "mandar") - t, 540)
    sh(t, w(18, "mandar") - 0.05, "praca", med(540), push(med(540), 1.1), cast=["beto"])
    t = w(18, "mandar") - 0.05                                       # the kisses fly to her
    put(bet, t, 330, G, expr="love")
    put(let, t, 800, G, flip=-1, expr="shock")
    kisses(bet, t, w(18, "sem") - 0.05, 330, G, 800, G - 440)
    sh(t, w(18, "sem") - 0.05, "praca", (560, G - 330, 1.15), (560, G - 330, 1.2), cast=["beto", "leticia"])
    t = w(18, "sem") - 0.05                                          # faster and faster
    put(bet, t, 540, G, expr="cry", shake=0.4)
    kisses(bet, t, B1[18], 540, G, 1100, G - 560, rate=0.22)
    sh(t, B1[18], "praca", close(540), push(close(540), 1.12), cast=["beto"])
    ui(tag(t + 0.05, B1[18] + 0.3, "SMACK! SMACK! SMACK!"))

    # ===================================================================== 17. she stares, everyone laughs (79.08 .. 83.22)
    t = B0[19]
    put(let, t, 540, G, expr="neutral")
    for k in range(3):
        let.at(t + 0.3 + k * 0.45, 0.08, blink=1.0)
        let.at(t + 0.38 + k * 0.45, 0.08, blink=0.0)
    f.effect(t + 0.4, "kiss", 0.7, x=200, y=G - 600, x2=540, y2=G - 420, s=1.0)
    sh(t, w(19, "enquanto") - 0.05, "praca", close(540), push(close(540), 1.05), cast=["leticia"])
    sfx((t + 0.2, "crickets", 0.5))
    t = w(19, "enquanto") - 0.05                                     # all around: pointing
    put(bet, t, 420, G, expr="love", armR=115, elbR=0)
    put(let, t, 680, G, flip=-1, expr="neutral")
    crowd_at(t, [(-40, G + 10, 0.8), (180, G + 90, 0.85), (900, G + 90, 0.85), (1120, G + 10, 0.8)],
             names=["e1", "e3", "e5", "e8"], expr="joy")
    for n, p_ in zip(("e1", "e3", "e5", "e8"), (1, 1, -1, -1)):
        A[n].at(t, 0, flip=p_, **POINT)
    sh(t, w(19, "começaram") - 0.05, "praca", (540, 940, 0.8), (540, 980, 0.84), cast=["beto", "leticia", "e1",
                                                                                     "e3", "e5", "e8"])
    t = w(19, "começaram") - 0.05                                    # laughing, phones out
    crowd_at(t, [(140, G + 40, 0.95), (420, G + 60, 1.0), (700, G + 60, 1.0), (960, G + 40, 0.95)],
             names=["e2", "e4", "e6", "e7"])
    for n, p_ in zip(("e2", "e4", "e6", "e7"), (1, 1, -1, -1)):
        laugh(A[n], t, B1[19], point=p_)
    A["e4"].at(t, 0, hold=s3.phone_hand(1), armL=150, elbL=30)
    A["e6"].at(t, 0, hold=s3.phone_hand(1))
    f.effect(t + 0.2, "flash", 0.2)
    sh(t, B1[19], "praca", (540, G - 300, 1.05), (540, G - 300, 1.12), cast=["e2", "e4", "e6", "e7"],
       front=CN.fg_crowd((540, G - 300, 1.05)))
    sfx((t, "laugh_crowd", 1.0), (t + 0.3, "camera", 0.5))

    # ===================================================================== 18. attempts, the helmet (83.22 .. 91.85)
    t = B0[20]                                                       # attempt 1: he hugs a tree
    put(bet, t, 830, G - 20, expr="love", lean=-20, flip=-1, armL=100, elbL=-50, armR=100, elbR=-50)
    sh(t, w(20, "tentativas") + 0.15, "avenida", (860, G - 380, 1.3), (860, G - 380, 1.4), cast=["beto"])
    ui(tag(t + 0.05, w(20, "beto") - 0.05, "TENTATIVA Nº 27"))
    t = w(20, "tentativas") + 0.15                                   # attempt 2: kisses to a pigeon
    put(bet, t, 420, G, expr="love")
    kisses(bet, t, w(20, "beto") - 0.05, 420, G, 840, G - 100, rate=0.2)
    sh(t, w(20, "beto") - 0.05, "praca", (620, G - 300, 1.2), (640, G - 300, 1.26), cast=["beto"])
    t = w(20, "beto") - 0.05                                         # at home: an idea
    put(bet, t, 540, G, expr="smug", **THINK)
    f.effect(t + 0.3, "shine", 0.9, x=540, y=G - 720, s=1.0)
    sh(t, w(20, "usaria") - 0.05, "quarto", med(540), push(med(540), 1.08), cast=["beto"])
    sfx((t + 0.3, "ding", 0.7))
    t = w(20, "usaria") - 0.05                                       # the helmet goes on
    put(bet, t, 540, G, expr="smug", looky=-0.6)
    bet.at(w(20, "capacete"), 0.35, "back", helm=1.0)
    sh(t, w(20, "e") - 0.05, "quarto", close(540), push(close(540), 1.1), cast=["beto"])
    ui(tag(w(20, "capacete") - 0.05, w(20, "e") - 0.05, "CAPACETE ANTI-PENSAMENTO"))
    sfx((w(20, "capacete") + 0.3, "metal_heavy", 0.7))
    t = w(20, "e") - 0.05                                            # random thoughts: banana, duck, 2+2
    put(bet, t, 540, G, expr="effort", helm=1.0)
    bb = bub[0]
    hx, hy = head(540)
    bb.at(t, 0, x=hx + 130, y=hy - 260, s=0.6, a=0.0, icon=8)
    bb.at(t, 0.15, "back", a=1.0)
    for k, ic in enumerate((9, 10, 8)):
        bb.at(t + (k + 1) * 0.55, 0, icon=ic)
        sfx((t + (k + 1) * 0.55, "pop", 0.5))
    bb.at(w(20, "para") - 0.15, 0.1, a=0.0)
    sh(t, w(20, "para") - 0.05, "quarto", med(540), push(med(540), 1.06), cast=["beto"], props=["b0"])
    t = w(20, "para") - 0.05                                         # out, safe and confident
    put(bet, t, 260, G, expr="smug", helm=1.0)
    bet.walk(t, B1[20], 620)
    think(t, B1[20] + 0.4, 260, icon=8, bs=0.55, k=1)
    bub[1].at(t, B1[20] - t, "lin", x=head(620)[0] + 96)
    sh(t, B1[20], "praca", (420, G - 330, 1.15), (560, G - 330, 1.2), cast=["beto"], props=["b1"],
       front=CN.fg_leaves((420, G - 330, 1.15)))
    ui(tag(t + 0.1, B1[20], "PENSANDO EM: BANANA"))

    # ===================================================================== 19. she smiles -> wedding, kids, a life (91.85 .. 98.56)
    t = B0[21]
    put(let, t, 540, G, expr="happy", armR=150, elbR=100)
    f.effect(w(21, "sorriu"), "shine", 0.8, x=560, y=G - 380, s=1.0)
    f.effect(t, "sparkle", w(21, "ele") - t, x=540, y=G - 500, s=1.2)
    sh(t, w(21, "ele") - 0.05, "praca", close(540), push(close(540), 1.12), cast=["leticia"],
       front=CN.fg_leaves(close(540)))
    sfx((w(21, "sorriu"), "sparkle", 0.6))
    t = w(21, "ele") - 0.05                                          # the helmet can't take it: BOOM
    put(bet, t, 540, G, expr="love", helm=1.0, shake=0.6)
    tremble(bet, t, w(21, "casamento") - 0.4, 2.5)
    f.effect(t + 0.2, "zap", 1.0, x=540, y=G - 470, s=0.9)
    bet.at(w(21, "casamento") - 0.4, 0, helm=0.0)
    f.effect(w(21, "casamento") - 0.45, "puf", 0.6, x=540, y=G - 470, s=0.6, seed=3)
    sh(t, w(21, "casamento") - 0.05, "praca", close(540), push(close(540), 1.15), cast=["beto"])
    sfx((t + 0.2, "zap", 0.7), (w(21, "casamento") - 0.45, "boom", 0.6))
    t = w(21, "casamento") - 0.05                                    # WEDDING
    put(A["beto_terno"], t, 420, G, expr="love", armR=70, elbR=10)
    put(A["leticia_noiva"], t, 660, G, flip=-1, expr="love", armR=70, elbR=10)
    f.effect(t, "sparkle", w(21, "filhos") - t, x=540, y=G - 700, s=1.4)
    sh(t, w(21, "filhos") - 0.05, "sonho2", (540, G - 420, 1.15), (540, G - 420, 1.3), cast=["beto_terno",
                                                                                          "leticia_noiva"])
    ui(tag(t + 0.05, w(21, "filhos") - 0.05, "CASAMENTO"))
    sfx((t, "ding", 0.6), (t + 0.3, "ding", 0.5))
    t = w(21, "filhos") - 0.05                                       # KIDS
    put(A["beto_terno"], t, 300, G - 30, s=0.9, expr="joy")
    put(A["leticia_noiva"], t, 780, G - 30, s=0.9, flip=-1, expr="joy")
    put(A["filho"], t, 470, G + 40, s=0.55, expr="joy")
    put(A["filha"], t, 620, G + 40, s=0.55, expr="joy", flip=-1)
    for k in range(4):
        for n in ("filho", "filha"):
            A[n].at(t + k * 0.18, 0.15, jump=(40 if k % 2 == 0 else 0))
    sh(t, w(21, "e") - 0.05, "sonho2", (540, G - 330, 1.1), (540, G - 330, 1.16), cast=["beto_terno", "leticia_noiva",
                                                                                      "filho", "filha"])
    ui(tag(t + 0.05, w(21, "e") - 0.05, "FILHOS"))
    sfx((t, "pop", 0.5), (t + 0.2, "pop", 0.5))
    t = w(21, "e") - 0.05                                            # a whole life together: old, still in love
    put(A["beto_velho"], t, 420, G, expr="love", lean=8)
    put(A["leticia_velha"], t, 660, G, flip=-1, expr="love", lean=8)
    f.effect(t, "hearts", B1[21] - t, x=540, y=G - 520, s=1.1)
    sh(t, B1[21], "sonho2", (540, G - 500, 0.95), (540, G - 420, 1.2), cast=["beto_velho", "leticia_velha"])
    ui(tag(t + 0.1, B1[21], "UMA VIDA INTEIRA"))

    # ===================================================================== 20. the waltz in the square (98.56 .. 102.49)
    t = B0[22]
    put(bet, t, 540, G, expr="love", armL=110, elbL=-40, armR=70, elbR=70)
    mind(t, w(22, "dançar") - t, 540)
    sh(t, w(22, "dançar") - 0.05, "praca", med(540), push(med(540), 1.1), cast=["beto"])
    t = w(22, "dançar") - 0.05                                       # waltzing with nobody
    put(bet, t, 540, G, expr="love", armL=110, elbL=-40, armR=70, elbR=70)
    waltz(bet, t, w(22, "no"), 540)
    crowd_at(t, [(100, G + 40, 0.85), (980, G + 40, 0.85)], names=["e2", "e7"], expr="shock")
    A["e7"].at(t, 0, flip=-1)
    f.effect(t, "sparkle", w(22, "no") - t, x=540, y=G - 300, s=1.2)
    sh(t, w(22, "no") - 0.05, "praca", (540, G - 360, 1.05), (540, G - 360, 1.12), cast=["beto", "e2", "e7"],
       front=CN.fg_leaves((540, G - 360, 1.05)))
    ui(rule(t, B1[22], "PENSAMENTO FORTE = CORPO SEM CONTROLE"))
    sfx((t + 0.2, "whoosh", 0.4))
    t = w(22, "no") - 0.05                                           # high and wide: alone in the middle
    put(bet, t, 540, G + 60, expr="love", armL=110, elbL=-40, armR=70, elbR=70)
    waltz(bet, t, B1[22], 540, amp=160)
    crowd_at(t, [(-80, G + 40, 0.8), (150, G + 120, 0.85), (930, G + 120, 0.85), (1160, G + 40, 0.8)],
             names=["e1", "e3", "e5", "e8"], expr="shock")
    sh(t, B1[22], "praca", (540, 800, 0.72), (540, 860, 0.8), cast=["beto", "e1", "e3", "e5", "e8"])

    # ===================================================================== 21. on his knees with a ripped flower (102.49 .. 108.32)
    t = B0[23]
    put(bet, t, 540, G, expr="shock")
    for k in range(3):
        bet.at(t + 0.2 + k * 0.2, 0.08, blink=1.0)
        bet.at(t + 0.28 + k * 0.2, 0.08, blink=0.0)
    sh(t, w(23, "estava") - 0.05, "praca", xclose(540), push(xclose(540), 1.06), cast=["beto"])
    sfx((t + 0.1, "ui_scratch", 0.6))
    t = w(23, "estava") - 0.05                                       # kneeling in front of her (behind the flowers)
    kneel(bet, t, 380, expr="love", armR=150, elbR=10, hold=flower_hand)
    put(let, t, 720, G, flip=-1, expr="shock", looky=0.4)
    sh(t, w(23, "segurando") - 0.05, "praca", (560, G - 330, 1.25), (560, G - 340, 1.32), cast=["beto", "leticia"],
       props=["hedge"])
    ui(tag(t + 0.2, w(23, "segurando") - 0.05, "DE JOELHOS?!"))
    sfx((t + 0.1, "thud", 0.6))
    t = w(23, "segurando") - 0.05                                    # the flower, up close
    kneel(bet, t, 540, expr="love", armR=150, elbR=10, hold=flower_hand)
    sh(t, w(23, "arrancado") - 0.05, "praca", (580, G - 520, 1.8), (580, G - 520, 1.95), cast=["beto"],
       props=["hedge"])
    f.effect(t + 0.2, "sparkle", 1.0, x=700, y=G - 800, s=0.8)
    t = w(23, "arrancado") - 0.05                                    # ...ripped from the square's vase
    put(A["e4"], t, 820, G + 20, flip=-1, expr="angry", **FISTS)
    vas.at(t, 0, x=450, y=G + 40, s=1.0)
    f.effect(t, "dirt", 0.9, x=450, y=G - 220, s=1.2)
    sh(t, B1[23], "praca", (560, G - 300, 1.3), (560, G - 300, 1.4), cast=["e4"], props=["vaso"])
    ui(tag(t + 0.1, B1[23], "VASO DA PRAÇA"))
    sfx((t + 0.05, "rip", 0.6))

    # ===================================================================== 22. everybody laughs (108.32 .. 110.13)
    t = B0[24]
    kneel(bet, t, 540, expr="shock", armR=150, elbR=10, hold=flower_hand)
    crowd_at(t, [(60, G + 30, 0.85), (300, G + 90, 0.9), (780, G + 90, 0.9), (1020, G + 30, 0.85)],
             names=["e1", "e3", "e5", "e8"])
    for n, p_ in zip(("e1", "e3", "e5", "e8"), (1, 1, -1, -1)):
        laugh(A[n], t, B1[24], point=p_)
    A["e3"].at(t, 0, hold=s3.phone_hand(1), armL=150, elbL=30)
    f.effect(t + 0.3, "flash", 0.2)
    sh(t, w(24, "rir") - 0.3, "praca", (540, G - 200, 0.95), (540, G - 220, 1.0), cast=["beto", "e1", "e3", "e5",
                                                                                     "e8"], props=["hedge"])
    sfx((t, "laugh_crowd", 1.0), (t + 0.3, "camera", 0.5))
    t = w(24, "rir") - 0.3
    put(A["e6"], t, 540, G, expr="joy", **POINT)
    laugh(A["e6"], t, B1[24], 1)
    sh(t, B1[24], "praca", close(540), push(close(540), 1.1), cast=["e6"], front=CN.fg_crowd(close(540)))

    # ===================================================================== 23. not sad this time (110.13 .. 113.45)
    t = B0[25]
    kneel(bet, t, 540, expr="sad", armR=60, elbR=10, hold=flower_hand)
    sh(t, w(25, "beto") - 0.05, "praca", (540, G - 330, 1.5), (540, G - 330, 1.6), cast=["beto"], props=["hedge"])
    sfx((t + 0.1, "sad", 0.4))
    t = w(25, "beto") - 0.05
    kneel(bet, t, 540, expr="moved", armR=60, elbR=10, hold=flower_hand)
    bet.at(w(25, "triste") - 0.1, 0.4, expr="happy")
    f.effect(t, "rays", B1[25] - t, x=540, y=G - 360)
    sh(t, B1[25], "praca", (540, G - 300, 2.0), (540, G - 300, 2.25), cast=["beto"], props=["hedge"])

    # ===================================================================== 24. famous (113.45 .. 115.89)
    t = B0[26]
    sh(t, w(26, "virado") - 0.05, "praca", (540, 1000, 0.85), (540, 1000, 0.88))
    ui(phone_video(t, w(26, "virado") - 0.05))
    sfx((t + 0.1, "coin", 0.5), (t + 0.6, "coin", 0.5))
    t = w(26, "virado") - 0.05
    put(bet, t, 540, G, expr="proud", **ARMS_UP)
    bet.at(t + 0.2, 0.25, "back", jump=30)
    bet.at(t + 0.45, 0.2, jump=0)
    f.effect(t, "flash", B1[26] - t)
    f.effect(t + 0.1, "sparkle", B1[26] - t, x=540, y=G - 500, s=1.4)
    sh(t, B1[26], "praca", med(540), push(med(540), 1.12), cast=["beto"], front=CN.fg_crowd(med(540)))
    ui(tag(t + 0.1, B1[26], "FAMOSO!"))
    sfx((t + 0.1, "applause", 0.7), (t + 0.2, "camera", 0.6))

    # ===================================================================== 25. the problem: they want a show (115.89 .. 121.85)
    t = B0[27]
    put(bet, t, 540, G, expr="joy", **POINT)
    bet.at(w(27, "problema"), 0.25, expr="worried", armR=8, elbR=10)
    sh(t, w(27, "agora") - 0.05, "praca_noite", close(540), push(close(540), 1.06), cast=["beto"])
    ui(tag(w(27, "problema") - 0.1, w(27, "agora") - 0.05, "PROBLEMA:"))
    t = w(27, "agora") - 0.05                                        # the crowd with signs, night falls
    put(bet, t, 540, G - 60, s=0.85, expr="worried")
    crowd_at(t, [(40, G + 60, 0.9), (260, G + 130, 0.95), (820, G + 130, 0.95), (1040, G + 60, 0.9)],
             names=["e2", "e4", "e6", "e7"], expr="joy")
    A["e2"].at(t, 0, hold=sign_hand("FICA\nNERVOSO!"), armR=150, elbR=0)
    A["e7"].at(t, 0, hold=sign_hand("DANÇA,\nBETO!"), armR=150, elbR=0, flip=-1)
    A["e4"].at(t, 0, hold=s3.phone_hand(1), armR=150, elbR=30)
    A["e6"].at(t, 0, hold=s3.phone_hand(1), armR=150, elbR=30, flip=-1)
    for n in ("e2", "e4", "e6", "e7"):
        for k in range(6):
            A[n].at(t + k * 0.3, 0.2, jump=(18 if k % 2 == 0 else 0))
    sh(t, w(27, "ver") - 0.05, "praca_noite", (540, G - 380, 0.92), (540, G - 380, 0.98),
       cast=["beto", "e2", "e4", "e6", "e7"])
    sfx((t, "applause", 0.6))
    t = w(27, "ver") - 0.05                                          # phones up, flashes
    crowd_at(t, [(160, G + 40, 1.0), (540, G + 80, 1.05), (920, G + 40, 1.0)], names=["e1", "e3", "e8"], expr="joy",
             looky=-0.5)
    for n in ("e1", "e3", "e8"):
        A[n].at(t, 0, hold=s3.phone_hand(1), armR=150, elbR=30)
    A["e8"].at(t, 0, flip=-1)
    f.effect(t + 0.1, "flash", w(27, "ficasse") - t)
    sh(t, w(27, "ficasse") - 0.05, "praca_noite", (540, G - 330, 1.05), (540, G - 330, 1.12),
       cast=["e1", "e3", "e8"])
    ui(tag(t + 0.1, w(27, "ficasse") - 0.05, "FILA PARA VER O BETO"))
    sfx((t + 0.1, "camera", 0.6), (t + 0.5, "camera", 0.5), (t + 0.9, "camera", 0.5))
    t = w(27, "ficasse") - 0.05                                      # Beto: nervous
    put(bet, t, 540, G, expr="shock", shake=0.6)
    tremble(bet, t, B1[27], 1.8)
    sweat(t, B1[27] - t, 540, seed=6)
    sh(t, B1[27], "praca_noite", xclose(540), push(xclose(540), 1.12), cast=["beto"])
    f.effect(t, "glow", B1[27] - t, x=540, y=G - 430, s=0.3, color=0xFF3A2A)
    sfx((t + 0.2, "tick", 0.6), (t + 0.6, "tick", 0.7))

    # ===================================================================== 26. Letícia looks at him (121.85 .. 124.56)
    t = B0[28]
    put(let, t, 540, G, expr="smile", looky=-0.1)
    let.at(w(28, "olhava"), 0.25, expr="love")
    f.effect(w(28, "olhava"), "sparkle", B1[28] - w(28, "olhava") + 0.4, x=540, y=G - 480, s=1.0)
    sh(t, w(28, "para") - 0.05, "praca_noite", close(540), push(close(540), 1.08), cast=["leticia"],
       front=CN.fg_crowd(close(540), seed=4))
    sfx((w(28, "olhava"), "sparkle", 0.6))
    t = w(28, "para") - 0.05                                         # he fights his own body
    put(bet, t, 540, G, expr="effort", armL=60, elbL=-120, armR=60, elbR=-120, shake=1.0)
    tremble(bet, t, B1[28], 2.6)
    mind(t, B1[28] - t, 540)
    sh(t, B1[28], "praca_noite", (540, G - 440, 1.9), (540, G - 440, 2.15), cast=["beto"])
    ui(tag(t + 0.05, B1[28], "NÃO PENSA! NÃO PENSA!"))
    for k in range(3):
        sfx((t + 0.25 * k, "tick", 0.6 + 0.1 * k))

    # ===================================================================== 27. the chicken show + the final joke (124.56 .. end)
    t = B0[29]                                                       # he thinks: chicken. His body: CHICKEN
    put(bet, t, 540, G, expr="shock")
    think(t, w(29, "coisas") + 0.1, 540, icon=11, bs=0.6, dy=40)
    flap(bet, t + 0.35, w(29, "coisas"))
    sh(t, w(29, "coisas") - 0.05, "praca_noite", med(540), push(med(540), 1.1), cast=["beto"], props=["b0"])
    sfx((t + 0.4, "boing", 0.6), (t + 0.8, "boing", 0.5))
    ui(tag(t + 0.4, w(29, "coisas") - 0.05, "CÓ CÓ CÓ!"))
    t = w(29, "coisas") - 0.05                                       # pull back: it's a SHOW, sold out
    put(bet, t, 540, G - 40, expr="cry")
    flap(bet, t, BLACK)
    put(dire, t, 120, G + 140, s=0.95, expr="joy", hold=popcorn_hand, armR=60, elbR=-60)
    put(pro, t, 960, G + 140, s=0.95, flip=-1, expr="joy", hold=s3.phone_hand(1), armR=150, elbR=30)
    put(hom, t, 330, G + 230, s=1.0, expr="joy", hold=popcorn_hand, armR=60, elbR=-60)
    crowd_at(t, [(760, G + 230, 1.0), (-140, G + 120, 0.95), (1220, G + 120, 0.95)], names=["e5", "e2", "e7"],
             expr="joy")
    A["e5"].at(t, 0, hold=sign_hand("DE NOVO!"), armR=150, elbR=0, flip=-1)
    for n in ("diretora", "professora", "homem", "e5", "e2", "e7"):
        laugh(A[n], t, BLACK, 0)
    sh(t, w(29, "absurdas") - 0.05, "praca_noite", (540, G - 330, 1.25), (540, 880, 0.66), e="out",
       cast=["beto", "diretora", "professora", "homem", "e5", "e2", "e7"], props=["banner", "bleachers", "heads"])
    sfx((t, "whoosh", 0.6), (t + 0.2, "applause", 0.9), (t + 0.3, "laugh_crowd", 0.7))
    t = w(29, "absurdas") - 0.05                                     # twist: Letícia thinks of him... and flaps too
    put(let, t, 330, G, expr="love", flip=1)
    put(bet, t, 760, G, expr="shock", flip=-1)
    flap(bet, t, BLACK)
    think(t, BLACK + 0.2, 330, icon=12, bs=0.5, dy=60)
    flap(let, t + 0.3, BLACK)
    let.at(t + 0.3, 0.2, expr="joy")
    bet.at(t + 0.5, 0.2, expr="love")
    f.effect(t + 0.5, "hearts", BLACK - t, x=540, y=G - 520, s=1.2, n=8)
    sh(t, BLACK, "praca_noite", (540, G - 360, 1.2), (540, G - 380, 1.34), cast=["leticia", "beto"], props=["b0"])
    ui(tag(t + 0.3, BLACK, "ELA TAMBÉM?!"))
    sfx((t + 0.3, "boing", 0.7), (t + 0.5, "sparkle", 0.6))
    ui(black(BLACK, END + 1), pow_(BLACK + 0.15, END + 1, "CÓCÓRICÓ!"))
    sfx((BLACK + 0.15, "boing", 0.8))

    # ===================================================================== captions: one word at a time
    words = [(x[0].strip('"'), x[1]) for ln in LN for x in ln["words"]]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[5], "soft"), (B0[9], "light"), (B0[14], "soft"), (B0[18], "light"),
            (B0[22], "epic"), (B0[25], "soft"), (B0[27], "epic")]


def make_music(path, dur):
    V.SECTIONS = SECTIONS
    V.make_music(path, dur)


def check(film):
    from PIL import Image
    from .engine import draw_frame
    long_ = [(round(a, 2), round(b - a, 2)) for a, b in film.cuts if b - a > 3.0]
    assert not long_, "shots over 3 s: %s" % long_
    gaps = [(round(a, 2), round(b, 2)) for (a, b), (c, d) in zip(film.cuts, film.cuts[1:]) if abs(b - c) > 0.02]
    assert not gaps, "gaps/overlaps between shots: %s" % gaps
    tiles = []
    for a, b in film.cuts:
        tm = a + (b - a) * 0.6
        surf = skia.Surface(W, 1920)
        draw_frame(film, tm, surf.getCanvas())
        im = Image.fromarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3])
        tiles.append(im.resize((216, 384)))
    per = 24
    for s in range(0, len(tiles), per):
        o = Image.new("RGB", (216 * 6, 384 * 4))
        for i, im in enumerate(tiles[s:s + per]):
            o.paste(im, ((i % 6) * 216, (i // 6) * 384))
        o.save(os.path.join(CLIP, "check_%02d.jpg" % (s // per + 1)), quality=82)
    print("shots", len(film.cuts), "sheets", (len(tiles) + per - 1) // per)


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
