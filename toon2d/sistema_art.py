"""Art for 'Beto morreu, mas um sistema escolheu ele!' (part 2 of cacador): the hospital room and bed, doctors' white
coats, Beto's hospital gown, the punishment desert, the sand beasts that chase him, and the glowing system windows
(message, mission list, deadline warning, countdown, failure, status/attributes). Original art."""
import copy
import math
import random

import skia

from . import scenes as S
from . import cenarios as CN
from . import cacador_art as CA
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle

X0, X1, G = S.X0, S.X1, S.FLOOR
BLUE, RED, FONT = CA.BLUE, CA.RED, CA.FONT


# =========================================================================== people
def jaleco():
    """Doctor's white coat over the shirt, with a stethoscope."""
    def hook(c, look, p, dims, top, hip_y):
        if p.get("back"):
            return
        tw = dims[0] if isinstance(dims, (tuple, list)) else 120
        for sd in (-1, 1):
            shape(c, poly_path([(sd * tw * 0.12, top + 6), (sd * tw * 0.52, top + 10), (sd * tw * 0.58, hip_y + 110),
                                (sd * tw * 0.16, hip_y + 110)]), 0xF7F9FB, w=5, k=0.12)
        c.drawPath(poly_path([(-tw * 0.18, top + 14), (-tw * 0.22, top + 120), (0, top + 170), (tw * 0.22, top + 120),
                              (tw * 0.18, top + 14)], close=False, smooth=True), stroke(0x3A4250, 8))
        circle(c, 0, top + 176, 14, 0x9AA3B0, w=4)
    return hook


def looks(base):
    L = CA.looks(base)

    def mk(src, shirt, pants, body=None):
        lk = copy.copy(L[src])
        lk.shirt = lk.sleeve = shirt
        lk.pants = pants
        lk.fx = dict(lk.fx)
        lk.fx.pop("back", None)
        if body:
            lk.fx["body"] = body
        else:
            lk.fx.pop("body", None)
        return lk

    L["beto_paciente"] = mk("beto_cacador", 0xA9D6EE, 0xA9D6EE)                 # hospital gown, same Beto
    L["medico"] = mk("professor", 0x7FB3D5, 0x2E3A4C, jaleco())
    L["medica"] = mk("professora", 0x7FD5B8, 0x2E3A4C, jaleco())
    return L


# =========================================================================== the hospital room
def hospital(c):
    S._vgrad(c, X0, -1000, X1, G, 0xDDEFEA, 0xC6E2DA)
    c.drawRect(skia.Rect.MakeLTRB(X0, 860, X1, 920), fill(0x8CC7B8))                # wall stripe
    c.drawRect(skia.Rect.MakeLTRB(X0, 1320, X1, G), fill(0xB4D6CC))                 # skirting
    # big window: daylight city
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(620, 120, 1160, 720))
    S._vgrad(c, 620, 120, 1160, 720, 0x8FD3FF, 0xDDF3FF)
    CN.skyline(c, 720, 0x9FB8D0, 4, 150, 420, 60, 140, win=0xE8F4FF)
    c.restore()
    c.drawRect(skia.Rect.MakeLTRB(610, 110, 1170, 730), stroke(0xFFFFFF, 22))
    c.drawLine(890, 110, 890, 730, stroke(0xFFFFFF, 14))
    c.drawRect(skia.Rect.MakeLTRB(598, 98, 1182, 742), stroke(INK, 6))
    # curtain rail + curtain on the left
    c.drawLine(X0, 40, 420, 40, stroke(0x9AA3B0, 14))
    for k in range(7):
        x = X0 + 60 + k * 70
        shape(c, poly_path([(x, 44), (x + 70, 44), (x + 80, 1300), (x - 10, 1300)]), 0x9ED9C6 if k % 2 else 0x8ACDB8,
              w=4, k=0.08)
    # heart monitor on a stand (right)
    c.drawLine(1330, 700, 1330, G, stroke(0x6B7280, 18))
    shape(c, rrect_path(1180, 420, 300, 230, 20), 0x3A4250, w=6)
    c.drawRect(skia.Rect.MakeLTRB(1205, 445, 1455, 625), fill(0x0B1A14))
    pts = [(1210, 540), (1260, 540), (1280, 500), (1300, 590), (1320, 470), (1340, 560), (1360, 540), (1450, 540)]
    c.drawPath(poly_path(pts, close=False), stroke(0x4BF08A, 6))
    text(c, "72", 1420, 480, 34, 0x4BF08A, name=FONT)
    # IV pole + bag (left of the bed)
    c.drawLine(-60, 300, -60, G, stroke(0x9AA3B0, 12))
    c.drawLine(-120, 300, 0, 300, stroke(0x9AA3B0, 10))
    shape(c, rrect_path(-130, 310, 90, 140, 24), 0xE8F6FF, w=5, k=0.05)
    c.drawLine(-85, 450, -85, 640, stroke(0xBFD9E8, 5))
    # floor: pale tiles
    S._vgrad(c, X0, G, X1, 2700, 0xE4ECEA, 0xC9D6D2)
    for x in range(-600, 1800, 180):
        c.drawLine(x, G, x - 160, 2700, stroke(0xB9C8C3, 4))
    for y in range(int(G) + 90, 2700, 150):
        c.drawLine(X0, y, X1, y, stroke(0xB9C8C3, 4))


def leito(c, x, y, s=1.0):
    """Hospital bed, front part: blanket over the legs, steel footboard. Drawn IN FRONT of the patient."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-400, -300, 800, 260, 40), 0xF4F8FB, w=6, k=0.1)            # blanket
    shape(c, rrect_path(-400, -230, 800, 120, 20), 0x7FB3D5, w=5, k=0.1)             # blanket band
    c.drawLine(-360, -40, -360, 90, stroke(0x9AA3B0, 16))
    c.drawLine(360, -40, 360, 90, stroke(0x9AA3B0, 16))
    shape(c, rrect_path(-420, -60, 840, 50, 18), 0xB9C2CC, w=5)                      # frame
    for sd in (-1, 1):
        circle(c, sd * 340, 110, 24, 0x3A4250, w=4)
    c.restore()


def cabeceira(c, x, y, s=1.0):
    """Head of the bed + pillow: drawn BEHIND the patient."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-300, -620, 600, 420, 40), 0xB9C2CC, w=6, k=0.1)
    shape(c, rrect_path(-240, -470, 480, 170, 70), 0xFFFFFF, w=6, k=0.06)
    c.restore()


# =========================================================================== the punishment desert
def deserto(c):
    S._vgrad(c, X0, -1000, X1, 1000, 0x2A0E2E, 0xC2410C)                            # blood-red dusk
    CN.glow(c, 540, 420, 700, 0xFF6A2A, 120)
    circle(c, 540, 430, 230, 0xE0402A, w=0)                                          # huge red sun
    rr = random.Random(3)
    for k in range(5):                                                               # far mesas
        x = -500 + k * 520 + rr.uniform(-60, 60)
        shape(c, poly_path([(x - 260, 1000), (x - 180, 760), (x + 180, 740), (x + 260, 1000)]), 0x5A1E24, w=0)
    for j, (yb, col_) in enumerate(((1060, 0x9A4A1E), (1200, 0xC4642A), (1330, 0xD9823A))):   # dunes
        pts = [(X0, 2000)]
        for k in range(10):
            pts.append((X0 + k * 260, yb - (80 + 60 * j) * (0.5 + 0.5 * math.sin(k * 1.3 + j))))
        pts.append((X1, 2000))
        c.drawPath(poly_path(pts, smooth=True), fill(col_))
    for x, h in ((-300, 260), (1350, 320)):                                          # dead cactus silhouettes
        c.drawLine(x, 1300, x, 1300 - h, stroke(0x3A1418, 34))
        c.drawLine(x, 1300 - h * 0.6, x + 70, 1300 - h * 0.6, stroke(0x3A1418, 26))
        c.drawLine(x + 70, 1300 - h * 0.6, x + 70, 1300 - h * 0.85, stroke(0x3A1418, 26))
    S._vgrad(c, X0, G, X1, 2700, 0xE0A055, 0xB86F30)                                # sand floor
    for k in range(40):
        x, y = rr.uniform(X0, X1), rr.uniform(G + 40, 2600)
        c.drawLine(x, y, x + rr.uniform(40, 120), y, stroke(0xA0602A, 5, 140))
    for x in (-200, 1250):                                                           # bones
        c.drawLine(x, G + 140, x + 140, G + 120, stroke(0xF2E8D5, 14))
        circle(c, x, G + 140, 12, 0xF2E8D5, w=3)
        circle(c, x + 140, G + 120, 12, 0xF2E8D5, w=3)


def fera(c, x, y, s=1.0, ph=0.0, flip=-1, roar=0.0):
    """Sand beast: hunched, four legs, horns, spiked back, glowing red eyes. Faces left by default (flip=-1)."""
    c.save()
    c.translate(x, y)
    c.scale(s * (1 if flip > 0 else -1), s)
    body, dark = 0x4A2E3A, 0x2A1820
    for k, (lx, sgn) in enumerate(((-150, 1), (-70, -1), (90, 1), (170, -1))):       # legs (gallop)
        a = math.sin(ph * 12 + k * 1.6) * 0.5 * sgn
        fx, fy = lx + math.sin(a) * 120, -20 + abs(math.cos(a)) * 10
        c.drawLine(lx, -220, fx, fy, stroke(INK, 58))
        c.drawLine(lx, -220, fx, fy, stroke(dark if k % 2 else body, 46))
        for d in (-18, 0, 18):
            c.drawLine(fx + d, fy, fx + d + 10, fy + 26, stroke(0xF2E8D5, 8))
    bob = math.sin(ph * 24) * 10
    c.translate(0, bob)
    for k in range(6):                                                               # back spikes
        sx = -200 + k * 70
        shape(c, poly_path([(sx - 30, -400), (sx, -520 - (k % 2) * 30), (sx + 30, -400)]), 0x7A3A4A, w=5)
    shape(c, ellipse_path(0, -320, 280, 150), body, w=7, k=0.2)                      # body
    shape(c, ellipse_path(250, -360, 140, 120), body, w=7, k=0.2)                    # head (right = front)
    for sd in (-1, 1):                                                               # horns
        shape(c, poly_path([(220 + sd * 40, -450), (260 + sd * 70, -600), (290 + sd * 30, -440)], smooth=True),
              0xE8DCC0, w=5)
    jaw = 30 + 60 * roar
    shape(c, poly_path([(270, -330), (400, -320), (380, -320 + jaw), (260, -300 + jaw * 0.6)]), 0x2A0A10, w=6)
    for k in range(5):                                                               # teeth
        tx = 290 + k * 22
        c.drawPath(poly_path([(tx, -325), (tx + 10, -295), (tx + 20, -325)]), fill(0xFFFFFF))
    for ex in (240, 310):                                                            # red eyes
        CN.glow(c, ex, -390, 60, RED, 220)
        c.drawPath(poly_path([(ex - 22, -380), (ex, -402), (ex + 22, -386)]), fill(0xFF5A5A))
    c.restore()


def saida(c, x, y, s=1.0, ph=0.0, a=1.0):
    """The way out: a blue system gate in the sand."""
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(255 * a))
    CA.portal(c, x, y, s, ph, BLUE)
    c.restore()


# =========================================================================== system windows
def _pop(t, t0, d=0.3):
    return min(1.0, max(0.0, (t - t0) / d))


def janela(t0, t1, title, rows, color=BLUE, y=700, w_=940, typing=True, shake=False):
    """A glowing system window. rows: [(text, color, size, t_show or None)]; None = typed in after the previous."""
    h_ = 170 + sum(r[2] * 1.7 for r in rows)

    def fn(c, t):
        u = t - t0
        k = _pop(t, t0, 0.3)
        c.save()
        dx = math.sin(t * 90) * 10 if shake and u < 0.5 else 0
        c.translate(540 + dx, y)
        c.scale(1.0, k)
        CA._window(c, -w_ / 2, -h_ / 2, w_, h_, color)
        c.restore()
        if k < 1:
            return
        text(c, title, 540, y - h_ / 2 + 90, 54, color, name=FONT)
        c.drawLine(540 - w_ / 2 + 40, y - h_ / 2 + 120, 540 + w_ / 2 - 40, y - h_ / 2 + 120, stroke(color, 4, 160))
        yy = y - h_ / 2 + 150
        nxt = t0 + 0.4
        for s_, col_, sz, ts in rows:
            yy += sz * 1.7
            ts = nxt if ts is None else ts
            nxt = ts + 0.5
            if t < ts:
                continue
            vis = len(s_) if not typing else int((t - ts) * 30)
            text(c, s_[:max(1, vis)], 540, yy - sz * 0.45, sz, col_, name=FONT)
    return (t0, t1, fn)


def contagem(t0, t1, start=3, dt=1.0):
    """Deadline countdown 00:00:0N -> 00:00:00 (one tick every dt from t0), then MISSÃO FALHOU in red."""
    def fn(c, t):
        u = (t - t0) / dt
        n = max(0, start - int(u))
        col_ = BLUE if n > 0 else RED
        k = _pop(t, t0, 0.25)
        c.save()
        c.translate(540, 700)
        c.scale(k, k)
        CA._window(c, -440, -230, 880, 460, col_)
        text(c, "PRAZO DA MISSÃO", 0, -130, 50, col_, name=FONT)
        sc = 1.0 + 0.15 * max(0.0, 1 - (u % 1.0) * 4)
        c.save()
        c.scale(sc, sc)
        text(c, "00:00:%02d" % n, 0, 40, 120, 0xFFFFFF if n > 0 else RED, name=FONT)
        c.restore()
        if n == 0:
            text(c, "MISSÃO FALHOU!", 0, 170, 64, RED, name=FONT)
        c.restore()
    return (t0, t1, fn)


def alerta(t0, t1, lines, y=700):
    """Red penalty window, flashing."""
    def fn(c, t):
        k = _pop(t, t0, 0.2)
        blink = 0.6 + 0.4 * (1 if int((t - t0) * 4) % 2 == 0 else 0)
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0xFF0000, int(50 * blink)))
        c.save()
        c.translate(540, y)
        c.scale(k, k)
        CA._window(c, -460, -60 - 60 * len(lines), 920, 120 + 120 * len(lines), RED)
        for j, s_ in enumerate(lines):
            text(c, s_, 0, -60 * len(lines) + 60 + j * 120, 60 if j == 0 else 48, RED if j == 0 else 0xFFFFFF,
                 name=FONT)
        c.restore()
    return (t0, t1, fn)


def atributos(t0, t1, up_at):
    """Status window: level, strength/agility/stamina; at up_at the stats tick up (+1 each)."""
    stats = [("FORÇA", 10), ("AGILIDADE", 10), ("VITALIDADE", 10), ("PERCEPÇÃO", 10)]

    def fn(c, t):
        k = _pop(t, t0, 0.3)
        c.save()
        c.translate(540, 700)
        c.scale(1.0, k)
        CA._window(c, -460, -360, 920, 720)
        c.restore()
        if k < 1:
            return
        text(c, "[ STATUS ]", 540, 420, 54, BLUE, name=FONT)
        text(c, "BETO   ·   NÍVEL 1", 540, 500, 48, 0xFFFFFF, name=FONT)
        for j, (nm, v) in enumerate(stats):
            yy = 600 + j * 100
            up = t >= up_at + j * 0.25
            text(c, nm, 300, yy, 44, 0xC9D6E8, name=FONT)
            text(c, str(v + (1 if up else 0)), 700, yy, 52, 0x69DB7C if up else 0xFFFFFF, name=FONT)
            if up:
                text(c, "+1", 840, yy, 40, 0x69DB7C, name=FONT)
        text(c, "HABILIDADES:  ???", 540, 1020, 44, 0x8A8F99, name=FONT)
    return (t0, t1, fn)


def prancheta(c, x, y):
    shape(c, rrect_path(x - 50, y - 140, 100, 140, 10), 0xC08A50, w=5)
    c.drawRect(skia.Rect.MakeXYWH(x - 38, y - 120, 76, 110), fill(0xFFFFFF))
    for j in range(4):
        c.drawLine(x - 28, y - 100 + j * 24, x + 28, y - 100 + j * 24, stroke(0x9AA3B0, 4))


def zzz(t0, t1, x=700, y=560):
    def fn(c, t):
        u = t - t0
        for j in range(3):
            v = (u * 0.8 + j / 3) % 1.0
            text(c, "Z", x + v * 120, y - v * 220, 50 + v * 50, 0xFFFFFF, name=FONT, outline=8)
    return (t0, t1, fn)


S.SCENES.update(hospital=hospital, deserto=deserto)
