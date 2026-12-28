"""Art for 'Beto despertou como o caçador mais fraco... e morreu na primeira missão!': hunter outfits (armour, capes,
rank badges), weapons, the floating gate, the dungeon cave, the hidden passage, the secret hall with its giant stone
statues (one moves: eyes, arm, stomping foot), a weak slime, the huge stone door, the status card, the mission
invitation and the final glowing system window."""
import copy
import math

import skia

from . import character as ch
from . import scenes as S
from . import cenarios as CN
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle

X0, X1, G = S.X0, S.X1, S.FLOOR
BLUE, RED = 0x4FB4FF, 0xFF3B3B
FONT = "Montserrat-900.ttf"


# =========================================================================== outfits
def armour(color, badge=None, bcol=0x9AA0AA):
    """Breastplate + shoulder pads in `color`; optional rank badge letter on the chest."""
    def hook(c, look, p, dims, top, hip_y):
        if p.get("back"):
            return
        tw = dims[0] if isinstance(dims, (tuple, list)) else 120
        shape(c, rrect_path(-tw * 0.42, top + 20, tw * 0.84, (hip_y - top) * 0.62, 22), color, w=5, k=0.2)
        for sd in (-1, 1):
            shape(c, ellipse_path(sd * tw * 0.48, top + 18, 42, 26), color, w=5, k=0.2)
        if badge:
            circle(c, tw * 0.18, top + 70, 26, bcol, w=4)
            text(c, badge, tw * 0.18, top + 82, 32, 0xFFFFFF, name=FONT)
    return hook


def cape(color):
    def hook(c, look, p, dims, top, hip_y):
        if p.get("back"):
            return
        tw = dims[0] if isinstance(dims, (tuple, list)) else 120
        shape(c, poly_path([(-tw * 0.55, top + 10), (tw * 0.55, top + 10), (tw * 0.75, hip_y + 150),
                            (-tw * 0.75, hip_y + 150)]), color, w=5, k=0.15)
    return hook


def looks(base):
    L = dict(base)

    def mk(src, h=None, shirt=None, pants=None, body=None, back=None):
        lk = copy.copy(L[src])
        if h:
            lk.height = h
        if shirt is not None:
            lk.shirt = lk.sleeve = shirt
        if pants is not None:
            lk.pants = pants
        lk.fx = dict(lk.fx)
        if body:
            lk.fx["body"] = body
        if back:
            lk.fx["back"] = back
        return lk

    L["beto_cacador"] = mk("beto", 1.12, 0x3A3F4A, 0x22252C, armour(0x6B7280, "E", 0x8A8F99))
    L["lider"] = mk("homem", 1.3, 0x1E2230, 0x161922, armour(0x2B3348, "A", 0xE2453C), cape(0x8B1A2A))
    L["c1"] = mk("e1", 1.12, 0x2E5E9E, 0x1E2230, armour(0x9AB8E0, "C", 0x3D7CC9), cape(0x1E3F6E))
    L["c2"] = mk("e2", 1.12, 0x5E2E8E, 0x1E2230, armour(0xB79AE0, "C", 0x7A4AC9))
    L["c3"] = mk("e4", 1.12, 0x2E7E4E, 0x1E2230, armour(0x9AE0B0, "D", 0x2E9E4A), cape(0x1E5E3A))
    L["c4"] = mk("e5", 1.12, 0x8E5E2E, 0x1E2230, armour(0xE0C09A, "D", 0xC97A2E))
    L["c5"] = mk("e8", 1.12, 0x7E2E2E, 0x1E2230, armour(0xE09A9A, "C", 0xC93D3D), cape(0x5E1E1E))
    return L


# =========================================================================== weapons (holds)
def adaga(c, x, y):
    c.drawLine(x, y, x, y - 30, stroke(0x5A3418, 14))
    shape(c, poly_path([(x - 10, y - 30), (x + 10, y - 30), (x, y - 120)]), 0xC9CDD4, w=4)


def espada(c, x, y):
    c.drawLine(x - 30, y - 10, x + 30, y - 10, stroke(GOLD_DARK, 14))
    c.drawLine(x, y + 20, x, y - 10, stroke(0x5A3418, 16))
    shape(c, poly_path([(x - 16, y - 10), (x + 16, y - 10), (x + 12, y - 300), (x, y - 330), (x - 12, y - 300)]),
          0xDDE3EA, w=5)


GOLD_DARK = 0xB8860B


def cajado(c, x, y):
    c.drawLine(x, y + 120, x, y - 220, stroke(INK, 18))
    c.drawLine(x, y + 120, x, y - 220, stroke(0x8B5A2B, 10))
    CN.glow(c, x, y - 250, 80, BLUE, 200)
    circle(c, x, y - 250, 30, 0xA8E0FF, w=5)


# =========================================================================== the gate in the city
def portal(c, x, y, s=1.0, ph=0.0, color=BLUE):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    CN.glow(c, 0, -420, 520, color, 160)
    shape(c, ellipse_path(0, -420, 260, 400), 0x0A1A3A, w=8)
    for k in range(6):
        a = ph * 3 + k
        r = 60 + k * 35
        c.drawArc(skia.Rect.MakeLTRB(-r, -420 - r * 1.5, r, -420 + r * 1.5), math.degrees(a) % 360, 220, False,
                  stroke(color, 10, 200))
    c.drawOval(skia.Rect.MakeLTRB(-260, -820, 260, -20), stroke(0xA8E0FF, 14))
    c.restore()


# =========================================================================== dungeon cave (easy part)
def masmorra(c):
    S._vgrad(c, X0, -1000, X1, G, 0x1B2233, 0x2A3346)
    for k in range(-4, 14):                                                      # stone blocks
        for j in range(12):
            x = X0 + k * 200 + (j % 2) * 100
            y = -900 + j * 190
            c.drawRect(skia.Rect.MakeXYWH(x, y, 196, 186), fill(0x2E384C if (k + j) % 3 else 0x323D52))
            c.drawRect(skia.Rect.MakeXYWH(x, y, 196, 186), stroke(0x161B26, 6))
    for x in (-250, 420, 1100, 1500):                                            # blue crystals
        CN.glow(c, x, G - 140, 220, BLUE, 110)
        for d, h in ((-40, 160), (0, 240), (45, 140)):
            shape(c, poly_path([(x + d - 26, G), (x + d, G - h), (x + d + 26, G)]), 0x7CC8FF, w=5, k=0.3)
    for x in (100, 900):                                                         # torches
        c.drawLine(x, 820, x, 940, stroke(0x5A3418, 18))
        CN.glow(c, x, 790, 180, 0xFFA040, 170)
        shape(c, poly_path([(x - 26, 820), (x, 740), (x + 26, 820)], smooth=True), 0xFFB347, w=4)
    S._vgrad(c, X0, G, X1, 2700, 0x3A3A44, 0x22222A)
    for y in range(G + 60, 2700, 120):
        c.drawLine(X0, y, X1, y, stroke(0x000000, 4, a=60))


# =========================================================================== the secret hall
def salao(c):
    S._vgrad(c, X0, -1000, X1, G, 0x0B0B14, 0x1A1424)
    for x in (-350, 180, 900, 1430):                                             # pillars
        shape(c, rrect_path(x - 90, -900, 180, G + 900, 10), 0x2A2636, w=6, k=0.2)
        for y in range(-800, G, 260):
            c.drawLine(x - 90, y, x + 90, y, stroke(0x15121E, 6))
    for x, s in ((-120, 1.0), (540, 1.25), (1200, 1.0)):                         # background statues (static)
        estatua(c, x, G - 120, s * 0.85, eye=0.0, dark=0.55)
    CN.glow(c, 540, 300, 600, 0x7A2AFF, 50)
    S._vgrad(c, X0, G, X1, 2700, 0x2A2030, 0x120E18)
    c.drawOval(skia.Rect.MakeLTRB(-60, G + 120, 1140, G + 520), stroke(0x8B1A2A, 10, 160))      # rune circle
    for k in range(12):
        a = k * math.pi / 6
        rx, ry = 540 + math.cos(a) * 560, G + 320 + math.sin(a) * 180
        c.drawPath(poly_path([(rx, ry - 26), (rx + 16, ry), (rx, ry + 26), (rx - 16, ry)]), fill(0xB0303A))


def estatua(c, x, y, s=1.0, eye=0.0, arm=0.0, step=0.0, dark=0.0, ph=0.0):
    """A giant stone statue (feet at y). eye 0..1 = red eyes on; arm 0..1 raises the stone hammer; step lifts and
    stomps the right foot."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    st = 0x8A8794 if dark < 0.5 else 0x4A4756
    sh = 0x6B6878 if dark < 0.5 else 0x3A3746
    for sd in (-1, 1):                                                           # legs
        lift = step * 160 if sd > 0 else 0
        shape(c, rrect_path(sd * 110 - 70, -560 - lift, 140, 560, 20), st, w=7, k=0.2)
        shape(c, rrect_path(sd * 110 - 95, -80 - lift, 190, 80, 16), sh, w=7)
    shape(c, rrect_path(-260, -1250, 520, 720, 60), st, w=8, k=0.2)              # torso
    for k in range(3):
        c.drawLine(-200, -1100 + k * 160, 200, -1100 + k * 160, stroke(sh, 8))
    c.drawPath(poly_path([(-60, -1200), (-20, -1000), (-80, -820)]), stroke(0x3A3746, 6))   # a crack
    shape(c, rrect_path(-150, -1560, 300, 320, 60), st, w=8, k=0.2)              # head
    shape(c, rrect_path(-170, -1580, 340, 70, 20), sh, w=7)                      # helmet ridge
    for sd in (-1, 1):
        ex, ey = sd * 65, -1420
        if eye > 0.02:
            CN.glow(c, ex, ey, 130, RED, int(220 * eye))
            c.drawRect(skia.Rect.MakeLTRB(ex - 40, ey - 14, ex + 40, ey + 14), fill(RED, int(255 * eye)))
        else:
            c.drawRect(skia.Rect.MakeLTRB(ex - 40, ey - 10, ex + 40, ey + 10), fill(0x2A2834))
    c.drawLine(-70, -1330, 70, -1330, stroke(0x2A2834, 10))
    shape(c, rrect_path(-330, -1220, 130, 600, 50), st, w=7, k=0.2)              # left arm, down
    c.save()                                                                     # right arm + hammer
    c.translate(265, -1180)
    c.rotate(-150 * arm)
    shape(c, rrect_path(-65, 0, 130, 560, 50), st, w=7, k=0.2)
    c.drawLine(0, 520, 0, 860, stroke(sh, 46))
    shape(c, rrect_path(-170, 820, 340, 200, 30), sh, w=8, k=0.2)
    c.restore()
    c.restore()


def slime(c, x, y, s=1.0, ph=0.0, hit=0.0):
    """A weak little blue slime. hit=1: squashed flat (defeated)."""
    if hit > 0.95:
        return
    c.save()
    c.translate(x, y)
    sq = 1 + math.sin(ph * 8) * 0.06
    c.scale(s * (1 + hit * 0.8) / sq, s * sq * (1 - hit * 0.85))
    p = skia.Path()
    p.moveTo(-90, 0)
    p.cubicTo(-100, -140, 100, -140, 90, 0)
    p.close()
    shape(c, p, 0x69DB7C, w=6, k=0.25)
    for sd in (-1, 1):
        c.drawCircle(sd * 30, -60, 16, fill(0xFFFFFF))
        c.drawCircle(sd * 30, -56, 8, fill(INK))
    c.restore()


def portao(c, x, y, s=1.0, open=0.0, glow=1.0):
    """The huge stone double door (y = floor). open 0 = shut, 1 = wide open (dark passage)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-560, -1400, 1120, 1400, 30), 0x3A3746, w=8, k=0.2)     # frame
    c.drawRect(skia.Rect.MakeLTRB(-460, -1300, 460, 0), fill(0x050508))
    if glow > 0.01:
        CN.glow(c, 0, -600, 500, 0x7A2AFF, int(90 * glow))
    w_ = 458 * (1 - open)
    if w_ > 10:
        for lx in (-460, 460 - w_):
            shape(c, rrect_path(lx, -1300, w_, 1300, 10), 0x5A5666, w=7, k=0.15)
            circle(c, lx + w_ / 2, -650, min(70, w_ * 0.35), 0x4A4756, w=6)
            c.drawPath(poly_path([(lx + w_ / 2, -700), (lx + w_ / 2 + 30, -650), (lx + w_ / 2, -600),
                                  (lx + w_ / 2 - 30, -650)]), fill(0xB0303A))
    c.restore()


def passagem(c, x, y, s=1.0, a=1.0):
    """A glowing crack hidden in the cave wall."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    CN.glow(c, 0, -400, 380, 0x7A2AFF, int(170 * a))
    shape(c, poly_path([(-90, 0), (-130, -380), (-60, -700), (40, -780), (120, -420), (90, 0)]), 0x0A0612, w=7)
    for k in range(4):
        c.drawCircle(-40 + k * 30, -300 - k * 100, 8, fill(0xC9A0FF, int(200 * a)))
    c.restore()


# =========================================================================== screen overlays
def _window(c, x, y, w_, h_, color=BLUE):
    CN.glow(c, x + w_ / 2, y + h_ / 2, max(w_, h_) * 0.7, color, 90)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w_, h_), 18, 18), fill(0x06142A, 225))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w_, h_), 18, 18), stroke(color, 8))


def status(t0, t1, who, rank, level, color=BLUE, y=420):
    """Hunter status card: name, rank, power level bar."""
    def fn(c, t):
        k = min(1.0, (t - t0) / 0.25)
        c.save()
        c.translate(540, y)
        c.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
        _window(c, -420, -150, 840, 300, color)
        text(c, who, 0, -70, 56, 0xFFFFFF, name=FONT)
        text(c, "RANK " + rank, -200, 20, 60, color, name=FONT)
        text(c, "NÍVEL %d" % level, 200, 20, 48, 0xFFFFFF, name=FONT)
        c.drawRect(skia.Rect.MakeLTRB(-360, 70, 360, 110), fill(0x1A2A44))
        c.drawRect(skia.Rect.MakeLTRB(-360, 70, -360 + 720 * min(1.0, level / 100) * k, 110), fill(color))
        c.restore()
    return (t0, t1, fn)


def convite(t0, t1):
    def fn(c, t):
        k = min(1.0, (t - t0) / 0.25)
        c.save()
        c.translate(540, 520)
        c.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
        _window(c, -430, -200, 860, 400, 0xF2C230)
        text(c, "CONVITE", 0, -110, 64, 0xF2C230, name=FONT)
        text(c, "MISSÃO NA MASMORRA", 0, -10, 52, 0xFFFFFF, name=FONT)
        text(c, "RISCO: BAIXO", 0, 80, 46, 0x69DB7C, name=FONT)
        text(c, "[ ACEITAR ]", 0, 160, 44, 0xFFFFFF, name=FONT)
        c.restore()
    return (t0, t1, fn)


def sistema(t0, t1):
    """The mysterious system window: types itself in, line by line."""
    lines = [("[ SISTEMA ]", BLUE, 52), ("PARABÉNS!", 0xFFFFFF, 76), ("VOCÊ FOI SELECIONADO", 0xFFFFFF, 54),
             ("COMO JOGADOR.", 0xFFFFFF, 54)]

    def fn(c, t):
        u = t - t0
        k = min(1.0, u / 0.35)
        c.save()
        c.translate(540, 760)
        c.scale(1.0, k)
        _window(c, -460, -290, 920, 580)
        c.restore()
        if k < 1:
            return
        for j, (s, col_, sz) in enumerate(lines):
            vis = int(max(0.0, (u - 0.4 - j * 0.6)) * 22)
            if vis > 0:
                text(c, s[:vis], 540, 600 + j * 110, sz, col_, name=FONT)
        if int(u * 3) % 2 == 0:
            c.drawRect(skia.Rect.MakeLTRB(500, 990, 580, 1000), fill(BLUE))
    return (t0, t1, fn)


def escuro(t0, t1, a0=0, a1=255):
    """Fade to black (or back)."""
    def fn(c, t):
        k = min(1.0, max(0.0, (t - t0) / max(0.01, t1 - t0)))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000, int(a0 + (a1 - a0) * k)))
    return (t0, t1, fn)


S.SCENES.update(masmorra=masmorra, salao=salao)
