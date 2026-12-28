"""Art for 'Beto tentou entrar no prédio proibido!': the famous building (its inside is never shown: an open door is
pure light), red faces, the bouncer, the dream bubble, the clock overlay."""
import copy
import math

import skia

from . import character as ch
from . import cenarios as CN
from . import scenes as S
from . import scenes3 as S3
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, col

PURPLE, PURPLE_D, GOLD, PINK = 0x6A3FA0, 0x4A2A78, 0xF2C230, 0xFF5D9E
LIGHT = 0xFFF4D0


def predio(c, x, y, s=1.0, open=0.0, glow=0.5, ph=0.0, carpet=1.0):
    """The famous building: purple tower, blinds always closed, a '???' neon on top, a bulb marquee and a padded
    double door. open=1 shows only blinding light through the door."""
    if carpet > 0.01:                                                          # red carpet to the camera
        c.drawPath(poly_path([(x - 170 * s, y), (x + 170 * s, y), (x + 330 * s, y + 700), (x - 330 * s, y + 700)]),
                   fill(0xC0182E))
        c.drawPath(poly_path([(x - 170 * s, y), (x - 150 * s, y), (x - 300 * s, y + 700), (x - 330 * s, y + 700)]),
                   fill(GOLD, 200))
        c.drawPath(poly_path([(x + 150 * s, y), (x + 170 * s, y), (x + 330 * s, y + 700), (x + 300 * s, y + 700)]),
                   fill(GOLD, 200))
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    CN.glow(c, 0, -1100, 1200, 0xC77DFF, int(60 + 70 * glow))
    shape(c, rrect_path(-520, -1900, 1040, 1900, 18), PURPLE, w=9, k=0.1)          # tower
    for sd in (-1, 1):                                                              # pilasters
        c.drawRect(skia.Rect.MakeLTRB(sd * 520 - 60 * (sd > 0), -1900,
                                      sd * 520 + 60 * (sd < 0), 0), fill(PURPLE_D))
    for yy in (-1900, -1080):
        shape(c, rrect_path(-560, yy - 30, 1120, 60, 12), GOLD, w=6)
    for r_ in range(3):                                                             # windows: blinds closed, glowing
        for k in range(4):
            wx, wy = -390 + k * 260, -1760 + r_ * 220
            fl = 0.75 + 0.25 * math.sin(ph * 2.3 + r_ * 1.7 + k * 2.1)
            CN.glow(c, wx, wy + 70, 150, PINK, int(70 * fl * (0.5 + glow)))
            shape(c, rrect_path(wx - 70, wy, 140, 150, 12), 0xFFC6DE, w=6)
            for j in range(7):
                c.drawLine(wx - 66, wy + 14 + j * 20, wx + 66, wy + 14 + j * 20, stroke(0xE27AA8, 7))
    # the '???' neon crown
    shape(c, rrect_path(-330, -2190, 660, 270, 40), 0x2A1840, w=8)
    pulse = 0.6 + 0.4 * abs(math.sin(ph * 3.0))
    CN.glow(c, 0, -2055, 420, PINK, int(160 * pulse))
    text(c, "???", 0, -1980, 210, PINK, name="Montserrat-900.ttf")
    # marquee with blinking bulbs
    shape(c, rrect_path(-430, -1010, 860, 200, 26), 0x1E1230, w=8)
    for k in range(22):
        bx = -410 + k * 39
        on = (k + int(ph * 6)) % 3 != 0
        for by in (-992, -828):
            c.drawCircle(bx, by, 9, fill(0xFFE9A8 if on else 0x8A7A40))
    text(c, "O PRÉDIO", 0, -880, 108, GOLD, name="Montserrat-900.ttf")
    # entrance: gold frame, steps, the doors
    shape(c, rrect_path(-300, -760, 600, 760, 20), GOLD, w=8)
    inner = rrect_path(-250, -710, 500, 710, 12)
    if open > 0.01:                                                             # pure light, nothing else
        c.save()
        c.clipPath(inner, doAntiAlias=True)
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(0, -350), 600,
                                                   [col(0xFFFFFF), col(LIGHT), col(0xFFC1DD)]))
        c.drawRect(skia.Rect.MakeLTRB(-260, -720, 260, 0), g)
        for k in range(10):
            a = math.radians(k * 36 + ph * 40)
            c.drawPath(poly_path([(0, -350), (math.cos(a) * 900 - 50, -350 + math.sin(a) * 900),
                                  (math.cos(a) * 900 + 50, -350 + math.sin(a) * 900)]), fill(0xFFFFFF, 90))
        c.restore()
    else:
        c.drawPath(inner, fill(0x1A0E22))
    c.save()
    c.clipPath(inner, doAntiAlias=True)
    lw = 250 * (1 - 0.9 * min(1.0, open))
    for sd in (-1, 1):
        l, r = (-250, -250 + lw) if sd < 0 else (250 - lw, 250)
        if lw < 2:
            continue
        S._vgrad(c, l, -710, r, 0, 0x9A1B3A, 0x6A0F26)
        for j in range(1, 6):                                                    # padded diamonds
            for i in range(3):
                cx_, cy_ = l + (r - l) * (i + 0.5) / 3, -710 + j * 118
                c.drawCircle(cx_, cy_, 6, fill(GOLD))
                c.drawLine(cx_ - 40, cy_ - 59, cx_ + 40, cy_ + 59, stroke(0x5A0A1E, 3))
                c.drawLine(cx_ + 40, cy_ - 59, cx_ - 40, cy_ + 59, stroke(0x5A0A1E, 3))
        if open < 0.3:
            shape(c, rrect_path(sd * 30 - 12, -420, 24, 120, 10), GOLD, w=4)          # handles
        c.drawRect(skia.Rect.MakeLTRB(l, -710, r, 0), fill(0x000000, int(120 * open)))
    c.restore()
    c.drawPath(inner, stroke(INK, 7))
    if open < 0.05:                                                             # light leaking at the seam
        a = int(255 * (0.4 + 0.6 * glow))
        CN.glow(c, 0, -360, 180, 0xFFE1F0, int(a * 0.6))
        c.drawLine(0, -700, 0, -10, stroke(0xFFF0F8, 4 + 5 * glow, a))
    for k in range(3):                                                          # steps
        shape(c, rrect_path(-340 + k * 20, -8 + k * 0 - 24 * (2 - k), 680 - k * 40, 30, 6), 0xC9B8DA, w=5)
    for sd in (-1, 1):                                                          # spot lights on the ground
        CN.glow(c, sd * 420, -60, 160, 0xFFF1B8, 150)
        shape(c, rrect_path(sd * 420 - 30, -70, 60, 70, 10), 0x2A2A30, w=5)
    c.restore()
    if open > 0.01:                                                             # light spilling over the square
        c.drawPath(poly_path([(x - 240 * s, y), (x + 240 * s, y), (x + 700 * s, y + 800), (x - 700 * s, y + 800)]),
                   fill(0xFFF4D0, int(110 * open)))
        CN.glow(c, x, y - 360 * s, 800 * s, 0xFFF6D8, int(150 * open))


def calcada(c, x, y, s=1.0, kx=-3000, kc=0x2B3550):
    """Front curb: hides the legs of whoever sits on it; kx = where his knees show (sitting)."""
    shape(c, rrect_path(x - 700 * s, y, 1400 * s, 90 * s, 10), 0xB9B2A6, w=6)
    c.drawRect(skia.Rect.MakeLTRB(x - 700 * s, y + 90 * s, x + 700 * s, y + 600 * s), fill(0x8E8678))
    for k in range(8):
        c.drawLine(x - 700 * s + k * 200 * s, y, x - 700 * s + k * 200 * s, y + 90 * s, stroke(0x9A9286, 4))
    if kx > -2000:
        for sd in (-1, 1):
            shape(c, rrect_path(kx + sd * 48 - 40, y - 70, 80, 130, 36), kc, w=6)
            shape(c, rrect_path(kx + sd * 48 - 44, y + 40, 88, 60, 24), 0x1A1A1A, w=6)


def red_hook(orig=None):
    """Head hook: p['red'] 0..1 turns the face bright red with heat lines (the visitors coming out)."""
    def hook(c, look, p, x, y, R):
        if orig:
            orig(c, look, p, x, y, R)
        r = p.get("red", 0.0)
        if r <= 0.02:
            return
        c.save()
        c.clipPath(ellipse_path(x - p.get("turn", 0) * 30, y, R, R * 0.95), doAntiAlias=True)
        c.drawOval(skia.Rect.MakeXYWH(x - R * 1.1, y - R * 0.6, R * 2.2, R * 1.7), fill(0xFF2A3A, int(110 * r)))
        c.restore()
        for sd in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(x + sd * 62 - 26, y + 16, 52, 28), fill(0xFF1F3A, int(170 * r)))
        for k in range(3):                                                      # heat lines
            hx = x - 50 + k * 50
            pth = skia.Path()
            pth.moveTo(hx, y - R * 1.15)
            pth.cubicTo(hx - 16, y - R * 1.3, hx + 16, y - R * 1.45, hx, y - R * 1.6)
            c.drawPath(pth, stroke(0xFF3A3A, 7, int(220 * r)))
    return hook


def shades(c, look, p, x, y, R):
    """Bouncer: black sunglasses + earpiece."""
    if p.get("back"):
        return
    for sd in (-1, 1):
        shape(c, rrect_path(x + sd * 40 - 34, y - 30, 68, 44, 12), 0x111116, w=5)
        c.drawLine(x + sd * 30 - 14, y - 20, x + sd * 30, y - 24, stroke(0xFFFFFF, 4, 160))
    c.drawLine(x - 8, y - 14, x + 8, y - 14, stroke(INK, 6))
    c.drawCircle(x + R * 0.98, y + 10, 10, fill(0x222228))
    c.drawLine(x + R * 0.98, y + 18, x + R * 0.8, y + R * 1.0, stroke(0x2A2A30, 4))


def seg_body(c, look, p, dims, top, hip_y):
    if p.get("back"):
        return
    c.save()
    if p.get("flip", 1) < 0:                                                  # keep the badge readable
        c.scale(-1, 1)
    text(c, "SEGURANÇA", 0, top + 60, 26, 0xF2F2F2, name="Montserrat-900.ttf")
    c.restore()


def looks(base):
    L = dict(base)
    big = lambda lk, h: (lambda n: (setattr(n, "height", h), n)[1])(copy.copy(lk))  # noqa: E731
    L["beto18"] = big(L["beto"], 1.2)
    L["beto18_terno"] = big(L["beto_terno"], 1.2)
    L["beto_kid"] = big(L["beto"], 0.82)
    for k, e in zip(("a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8"), ("e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8")):
        L[k] = big(L[e], 1.2)
    L["reporter"] = ch.Look(skin="tan", shirt=0xE2453C, pants=0x2E3240, shoes=0x222222, hair=0x2A1A10,
                            hair_style="pony", eyes=0x2A1A10, height=1.16)
    for n in ("seg", "seg2"):
        L[n] = ch.Look(skin="dark" if n == "seg" else "light", shirt=0x16161C, pants=0x16161C, shoes=0x0E0E10,
                       hair=0x111111, hair_style="bald", eyes=0x2A1A10, height=1.4, width=1.5,
                       extras=("tie",), fx=dict(head=shades, body=seg_body))
    for k in list(L):
        L[k] = copy.copy(L[k])
        L[k].fx = dict(L[k].fx, head=red_hook(L[k].fx.get("head")))
    return L


def sonho(c, x, y, s=1.0, a=0.0):
    """Thought bubble with the building and its light inside."""
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(255 * min(1.0, a)))
    S3.thought(c, x, y, s, 1.0)
    c.save()
    c.translate(x, y + 70 * s)
    c.scale(0.12 * s, 0.12 * s)
    predio(c, 0, 0, 1.0, open=1.0, glow=1.0, ph=1.0, carpet=0.0)
    c.restore()
    c.restore()


def relogio(t0, t1, label, spin=6.0):
    """Clock with racing hands + a label (hours going by)."""
    def fn(c, t):
        u = (t - t0)
        k = min(1.0, u / 0.25)
        cx, cy, r = 540, 560, 170 * (0.6 + 0.4 * k)
        shape(c, ellipse_path(cx, cy, r + 24, r + 24), 0xE2453C, w=8)
        shape(c, ellipse_path(cx, cy, r, r), 0xFFFDF2, w=6)
        for j in range(12):
            a = math.radians(j * 30)
            c.drawLine(cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r * 0.82, cx + math.cos(a) * r * 0.95,
                       cy + math.sin(a) * r * 0.95, stroke(INK, 7))
        am = math.radians(-90 + u * 360 * spin)
        ah = math.radians(-90 + u * 30 * spin)
        c.drawLine(cx, cy, cx + math.cos(am) * r * 0.8, cy + math.sin(am) * r * 0.8, stroke(INK, 10))
        c.drawLine(cx, cy, cx + math.cos(ah) * r * 0.5, cy + math.sin(ah) * r * 0.5, stroke(0xE2453C, 14))
        c.drawCircle(cx, cy, 14, fill(INK))
        text(c, label, cx, cy + r + 110, 76, 0xFFFFFF, name="Montserrat-900.ttf", outline=10)
    return (t0, t1, fn)


def carimbo(t0, t1, txt, color=0xE2453C):
    """A big stamp slammed on the screen."""
    def fn(c, t):
        k = min(1.0, (t - t0) / 0.15)
        sc = 2.2 - 1.2 * k
        c.save()
        c.translate(540, 820)
        c.rotate(-12)
        c.scale(sc, sc)
        a = int(255 * k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-420, -110, 420, 110), 30, 30), stroke(color, 16, a))
        text(c, txt, 0, 36, 104, color, name="Montserrat-900.ttf")
        c.restore()
    return (t0, t1, fn)
