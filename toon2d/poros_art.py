"""Art for poros (why a pore can't close): the nose up close, a pore cut in half, the backpack, the photo cards, the
coloured chips and the captions. Everything is drawn straight on the 1080x1920 screen; no characters."""
import math
import os
import random

import skia

from .gfx import INK, ROOT, col, ellipse_path, fill, font, grad, poly_path, rrect_path, shade, shape, stroke, text

W, H = 1080, 1920
LILITA = "LilitaOne-Regular.ttf"
PELE, SOMBRA = 0xF6C3A2, 0xE59C7C
VERDE, VERDE_E, AMARELO, VERM, AZUL = 0x4FA52E, 0x173F17, 0xFFD93B, 0xFF5A5F, 0x5BB2F5
OLEO, CRAVO = 0xFFC928, 0x3A2018


def solta(u):
    """0..1 with a little overshoot."""
    u = max(0.0, min(1.0, u))
    return 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2


def suave(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def circle(c, x, y, r, cor, w=6, k=0.12, ink=INK):
    shape(c, ellipse_path(x, y, r, r), cor, w=w, ink=ink, k=k)


def blur(r):
    return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)


def mancha(c, x, y, rx, ry, cor, a, r=40):
    p = fill(cor, a)
    p.setMaskFilter(blur(r))
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), p)


def vgrad(c, y0, y1, a, b):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [col(a), col(b)]))
    c.drawRect(skia.Rect.MakeLTRB(-900, y0, 1980, y1), p)


def olha(c, cx, cy, z):
    """Camera: point (cx, cy) in the middle of the screen, zoom z."""
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-cx, -cy)


# =========================================================================== the nose
def _poros():
    r, o = random.Random(4), []
    for j in range(-20, 12):
        for i in range(-12, 13):
            x, y = 540 + i * 50 + (25 if j % 2 else 0) + r.uniform(-8, 8), 1040 + j * 43 + r.uniform(-7, 7)
            ponta = ((x - 540) / 292) ** 2 + ((y - 1040) / 255) ** 2 < 0.9
            asa = any(((x - ax) / 112) ** 2 + ((y - 1125) / 108) ** 2 < 0.75 for ax in (232, 848))
            dorso = abs(x - 540) < 105 + 0.05 * (y - 500) and 480 < y < 820
            if ponta or asa or (dorso and r.random() < 0.6):
                o.append((x, y, r.uniform(7.5, 11.5) * (1 if ponta else 0.72), r.random()))
    return o


POROS = _poros()


def nariz(c, sujo=1.0, aperta=0.0, medo=0.0):
    """The face, 1080 wide: nose tip at y 1040, mouth at y 1590. sujo 0..1 = how full the pores are; aperta 0..1 = two fingers squeeze the nose; medo 0..1 = worried."""
    vgrad(c, -900, 2900, shade(PELE, 0.12), shade(PELE, -0.06))
    for sx in (-1, 1):
        mancha(c, 540 + sx * 470, 1120, 190, 140, 0xF28C7A, 110, 50)                     # cheeks
        mancha(c, 540 + sx * 175, 700, 50, 290, SOMBRA, 120, 34)                          # sides of the nose
    c.save()                                                                              # nose
    c.translate(540, 1040)
    c.scale(1 - 0.13 * aperta, 1 + 0.05 * aperta)
    c.translate(-540, -1040)
    for ax in (232, 848):
        mancha(c, ax, 1150, 122, 104, SOMBRA, 190, 20)
        shape(c, ellipse_path(ax, 1125, 112, 108), shade(PELE, -0.02), w=0, k=0.07)
    mancha(c, 540, 1085, 300, 250, SOMBRA, 200, 26)
    p = fill(PELE)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(480, 930), 420, [col(shade(PELE, 0.32)), col(PELE), col(shade(SOMBRA, 0.12))], [0, 0.5, 1]))
    c.drawPath(ellipse_path(540, 1040, 292, 255), p)
    mancha(c, 540, 690, 66, 250, 0xFFF1E4, 120, 34)                                       # light on the bridge
    for k, (x, y, r, s) in enumerate(POROS):                                              # pores: a soft dimple, then the blackhead
        cheio = max(0.0, min(1.0, sujo * 1.5 - s * 0.5))
        c.drawCircle(x, y + 1.5, r * (0.62 + 0.55 * cheio), fill(SOMBRA, 190))
        if cheio > 0.03 and s > 0.1:
            c.drawCircle(x, y, r * cheio, fill(CRAVO))
            c.drawCircle(x - r * 0.3, y - r * 0.34, r * 0.25 * cheio, fill(0xC99A86))
    for sx in (-1, 1):                                                                    # nostrils
        c.save()
        c.translate(540 + sx * 128, 1240)
        c.rotate(sx * -13)
        mancha(c, 0, 4, 96, 46, SOMBRA, 230, 12)
        shape(c, ellipse_path(0, 0, 80, 35), 0x5A2A24, w=0, k=0.3)
        mancha(c, 0, 10, 50, 14, 0x2A0E0B, 200, 8)
        c.restore()
    mancha(c, 455, 905, 76, 44, 0xFFFFFF, 130, 20)
    c.restore()
    mancha(c, 540, 1400, 46, 70, SOMBRA, 120, 22)
    triste = 26 * medo                                                                    # mouth
    for sobe, cor in ((1, 0xD9606A), (0, 0xEB7D85)):
        b = skia.Path()
        b.moveTo(330, 1590 + triste)
        if sobe:
            b.cubicTo(420, 1540, 480, 1500, 540, 1535)
            b.cubicTo(600, 1500, 660, 1540, 750, 1590 + triste)
            b.quadTo(540, 1620 - triste, 330, 1590 + triste)
        else:
            b.quadTo(540, 1620 - triste, 750, 1590 + triste)
            b.cubicTo(680, 1700, 400, 1700, 330, 1590 + triste)
        shape(c, b, cor, w=0, k=0.12)
    b = skia.Path()
    b.moveTo(330, 1590 + triste)
    b.quadTo(540, 1620 - triste, 750, 1590 + triste)
    c.drawPath(b, stroke(0x9C3A44, 9))
    mancha(c, 560, 1640, 80, 14, 0xFFFFFF, 130, 9)
    if aperta > 0.01:
        for sx in (-1, 1):
            c.save()
            c.translate(540 + sx * (250 + 420 * (1 - aperta)), 1060)
            c.scale(sx, 1)
            c.rotate(24)
            mancha(c, 300, 50, 360, 120, 0x7A3A28, 90, 26)
            shape(c, rrect_path(-20, -125, 1300, 250, 122), shade(PELE, -0.07), w=9, ink=0xB5654A, k=0.14)
            u = skia.Path()
            u.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-6, -82, 190, 82), 74, 74))
            shape(c, u, 0xFFD9CC, w=6, ink=0xC98A74, k=0.06)
            c.drawOval(skia.Rect.MakeLTRB(138, -46, 190, 46), fill(0xFFF3EC))
            c.drawLine(30, -48, 110, -52, stroke(0xFFFFFF, 12, 200))
            for dx in (420, 452, 484):
                c.drawLine(dx, -56, dx + 8, 56, stroke(SOMBRA, 8))
            c.restore()
        for sx in (-1, 1):
            mancha(c, 540 + sx * 235, 1040, 60, 130, 0xE5383B, int(150 * aperta), 30)


def _arco(x0, y, x1, h):
    """An arc from (x0, y) to (x1, y), bulging by h (down if positive)."""
    p = skia.Path()
    p.moveTo(x0, y)
    p.quadTo((x0 + x1) / 2, y + 2 * h, x1, y)
    return p


# =========================================================================== things that fly about
def gelo(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    mancha(c, 0, 0, 190 * s, 170 * s, 0xFFFFFF, 130, 40)
    c.rotate(rot)
    c.scale(s, s)
    L = 0xF2FBFF
    for q, cl in (([(-130, -62), (8, -142), (142, -70), (6, 8)], 0xE3F5FF), ([(-130, -62), (6, 8), (6, 150), (-124, 76)], 0xA9D9FA),
                  ([(6, 8), (142, -70), (136, 72), (6, 150)], 0x79BFF0)):
        shape(c, poly_path(q), cl, w=8, ink=L, k=0.06)
    c.drawLine(-100, -38, -100, 44, stroke(0xFFFFFF, 13, 220))
    c.drawLine(-60, -66, 4, -102, stroke(0xFFFFFF, 11, 220))
    for x_, y_, r in ((-52, 52, 13), (-30, 88, 8), (70, 30, 12), (88, 62, 7)):
        c.drawCircle(x_, y_, r, fill(0xFFFFFF, 190))
    c.restore()


def vapor(c, x, y, t, a=1.0, n=7):
    for k in range(n):
        u = (t * 0.55 + k / n) % 1.0
        mancha(c, x + 150 * math.sin(k * 2.1 + t) * (0.4 + u), y - 480 * u, 60 + 90 * u, 52 + 70 * u, 0xFFFFFF, int(190 * a * math.sin(math.pi * u)), 30)


def _gota(c, x, y, s, cor):
    p = skia.Path()
    p.moveTo(x, y - 30 * s)
    p.cubicTo(x + 10 * s, y - 10 * s, x + 21 * s, y, x + 21 * s, y + 13 * s)
    p.cubicTo(x + 21 * s, y + 40 * s, x - 21 * s, y + 40 * s, x - 21 * s, y + 13 * s)
    p.cubicTo(x - 21 * s, y, x - 10 * s, y - 10 * s, x, y - 30 * s)
    shape(c, p, cor, w=3.5, ink=shade(cor, -0.45), k=0.15)
    c.drawCircle(x - 7 * s, y + 10 * s, 4.5 * s, fill(0xFFFFFF, 210))


def chuva(c, t, a=1.0):
    r = random.Random(2)
    for k in range(26):
        x, v = r.uniform(0, W), r.uniform(1100, 1500)
        _gota(c, x, (r.uniform(0, 2100) + v * t) % 2100 - 90, 0.9 * a, AZUL)


def sol(c, x, y, t, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    mancha(c, 0, 0, 230, 230, 0xFFE88A, 150, 50)
    for k in range(12):
        c.save()
        c.rotate(k * 30 + t * 22)
        shape(c, rrect_path(-13, -232 - 9 * math.sin(t * 5 + k), 26, 66, 13), 0xFFC21A, w=0)
        c.restore()
    shape(c, ellipse_path(0, 0, 138, 138), 0xFFD43B, w=9, ink=0xE8930C)
    for sx in (-1, 1):
        circle(c, sx * 44, -14, 12, 0x5A3A00, w=0)
        circle(c, sx * 78, 26, 17, 0xFF9F43, w=0)
    c.drawPath(_arco(-40, 24, 40, 18), stroke(0x5A3A00, 10))
    c.restore()


# =========================================================================== the pore, cut in half
TOPO = 800                                                                # skin surface


def corte(c, t, enche=0.0, larg=1.0, preto=0.0, claro=0.0, gotas=0.0, frio=0.0, saida=0.0):
    """Skin cut open, the pore in the middle. enche 0..1 = oil level, larg = how stretched, preto 0..1 = the top darkens,
    claro 0..1 = the oil goes runny, gotas 0..1 = acid drops in it, frio 0..1 = frost on top, saida 0..1 = oil shoots out."""
    vgrad(c, -900, TOPO + 40, 0x8ED9B4, 0xC9F2DC)
    for x, y, r in ((60, 800, 300), (420, 840, 230), (980, 810, 330)):                    # soft hills of skin far behind
        mancha(c, x, y, r, 110, 0xF1B79C, 170, 22)
    w, fundo = 92 * larg, 1390
    vgrad(c, TOPO + 120, 3000, 0xF59A97, 0xE0697A)
    r = random.Random(7)
    for j in range(7):                                                                    # dermis waves
        p = skia.Path()
        y = TOPO + 340 + 92 * j
        p.moveTo(-900, y)
        for k in range(29):
            p.quadTo(-850 + 100 * k, y + (22 if k % 2 else -22) + 4 * math.sin(t * 1.5 + j), -800 + 100 * k, y)
        c.drawPath(p, stroke(0xFFC2BE, 8, 170))
    b = skia.Path()                                                                       # layer of cells
    b.addRect(skia.Rect.MakeLTRB(-900, TOPO + 30, 1980, TOPO + 300))
    c.drawPath(b, fill(0xF6B196))
    for j in range(4):
        for i in range(-13, 30):
            circle(c, i * 66 + (33 if j % 2 else 0), TOPO + 120 + 54 * j, 28, 0xFBCDB4, w=5, k=0.04, ink=0xEB9A7E)
    for i in range(-10, 21):
        c.drawCircle(i * 100, TOPO + 298, 40, fill(0xF6B196))
    s = skia.Path()                                                                       # surface, with a dip at the pore
    s.moveTo(-900, TOPO)
    s.lineTo(540 - w - 90, TOPO)
    s.quadTo(540 - w - 20, TOPO, 540 - w - 8, TOPO + 34)
    s.lineTo(540 - w - 8, TOPO + 92)
    s.lineTo(-900, TOPO + 92)
    s.close()
    for sx in (1, -1):
        c.save()
        c.translate(540, 0)
        c.scale(sx, 1)
        c.translate(-540, 0)
        shape(c, s, 0xFBD3B9, w=0, k=0.02)
        c.drawLine(-900, TOPO, 540 - w - 90, TOPO, stroke(0xFFE9DA, 12))
        c.restore()
    for _ in range(46):
        x, y = r.uniform(-700, 1800), r.uniform(TOPO + 22, TOPO + 78)
        if abs(x - 540) > w + 50:
            c.drawOval(skia.Rect.MakeXYWH(x, y, r.uniform(12, 26), 8), fill(0xDE9F82))
    vgrad(c, 1690, 3000, 0xF6C945, 0xE2A92C)                                              # fat
    for j in range(7):
        for i in range(-11, 25):
            circle(c, i * 78 + (39 if j % 2 else 0), 1690 + 66 * j, 44, 0xFFD968, w=5, k=0.12, ink=0xDDA62E)
    for k in (0, 2, 4, 6, 1, 3, 5):                                                       # the gland that makes the oil
        a = math.pi * (0.06 + 0.147 * k)
        q = 1 + 0.05 * math.sin(t * 4 + k)
        circle(c, 540 + (w + 52) * math.cos(a), fundo - 60 + 130 * math.sin(a), 57 * q, 0xFF9F38, w=6, k=0.14, ink=0xD9650F)
        c.drawCircle(540 + (w + 52) * math.cos(a) - 15, fundo - 78 + 130 * math.sin(a), 11, fill(0xFFE0BD))

    def tubo(d):
        p = skia.Path()
        p.moveTo(540 - w - d, TOPO + 26 - d * 0.3)
        p.lineTo(540 - w - d, fundo - w)
        p.arcTo(skia.Rect.MakeLTRB(540 - w - d, fundo - 2 * w - d, 540 + w + d, fundo + d), 180, -180, False)
        p.lineTo(540 + w + d, TOPO + 26 - d * 0.3)
        p.close()
        return p
    c.drawPath(tubo(24), fill(0xFFDCCB))
    c.drawPath(tubo(24), stroke(0xC96C62, 7))
    c.drawPath(tubo(0), fill(0xB8506A))
    c.save()
    c.clipPath(tubo(0), doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(540 - w, 0, 540 - w * 0.4, 2000), fill(0x8E3550, 90))
    y = fundo - (fundo - TOPO - 34) * enche + 5 * math.sin(t * 5)
    if enche > 0.01:
        cor = _mistura(OLEO, 0xFFF3B0, claro)
        p = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
            [skia.Point(540 - w, 0), skia.Point(540 + w, 0)], [col(shade(cor, 0.25)), col(cor), col(shade(cor, -0.2))], [0, 0.45, 1]))
        o = skia.Path()
        o.moveTo(540 - w, y)
        o.quadTo(540 - w / 2, y + 10 * math.sin(t * 4), 540, y)
        o.quadTo(540 + w / 2, y - 10 * math.sin(t * 4), 540 + w, y)
        o.lineTo(540 + w, fundo + 20)
        o.lineTo(540 - w, fundo + 20)
        o.close()
        c.drawPath(o, p)
        for k in range(6):                                                                # bubbles
            u = (t * 0.22 + k / 6) % 1
            c.drawCircle(540 + w * 0.6 * math.sin(k * 2.4), fundo - 30 - (fundo - y - 50) * u, 8 + 3 * (k % 3), fill(0xFFF6C9, 150))
        if preto > 0.01:
            c.drawRect(skia.Rect.MakeLTRB(540 - w, y - 12, 540 + w, y + 74), fill(CRAVO, int(255 * preto)))
            c.drawOval(skia.Rect.MakeLTRB(540 - w, y - 20, 540 + w, y + 12), fill(shade(CRAVO, 0.16), int(255 * preto)))
        else:
            c.drawOval(skia.Rect.MakeLTRB(540 - w, y - 13, 540 + w, y + 13), fill(shade(cor, 0.5), 210))
    if gotas > 0.01:
        for k in range(9):
            u = (t * 0.5 + k / 9) % 1
            if u < gotas * 1.4:
                _gota(c, 540 + w * 0.62 * math.sin(k * 2.3 + t), TOPO + 30 + (fundo - TOPO - 70) * u, 1.0, 0x51C93F)
    c.drawLine(540 - w + 26, TOPO + 80, 540 - w + 26, fundo - w - 20, stroke(0xFFFFFF, 17, 130))
    c.restore()
    if frio > 0.01:
        mancha(c, 540, TOPO + 60, 420, 130, 0xFFFFFF, int(210 * frio), 50)
        for k in range(9):
            x, yy = 540 + 380 * math.sin(k * 1.9), TOPO + 50 + 90 * math.cos(k * 2.7)
            for j in range(3):
                a = j * math.pi / 3 + k
                c.drawLine(x - 22 * math.cos(a), yy - 22 * math.sin(a), x + 22 * math.cos(a), yy + 22 * math.sin(a), stroke(0xFFFFFF, 6, int(255 * frio)))
    if 0.01 < saida < 0.99:
        for k in range(16):
            u = (saida * 1.6 - (k % 8) * 0.07)
            if 0 < u < 1:
                x = 540 + 300 * math.sin(k * 2.2) * u
                _gota(c, x, TOPO - 20 - 900 * u * (1 - 0.72 * u), 1.5, OLEO if k % 4 else CRAVO)


def _mistura(a, b, u):
    f = lambda h: ((h >> 16) & 255, (h >> 8) & 255, h & 255)
    r = [int(x + (y - x) * u) for x, y in zip(f(a), f(b))]
    return (r[0] << 16) | (r[1] << 8) | r[2]


def relogio(c, x, y, m, s=1.0):
    """A clock showing m minutes."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 92, 92), 0xFFFFFF, w=13, ink=VERDE_E, k=0.03)
    for k in range(12):
        a = k * math.pi / 6
        c.drawLine(70 * math.sin(a), -70 * math.cos(a), 78 * math.sin(a), -78 * math.cos(a), stroke(0x8A9A8A, 6))
    a = m / 15 * math.tau
    p = fill(VERM, 90)
    c.drawArc(skia.Rect.MakeLTRB(-62, -62, 62, 62), -90, math.degrees(a), True, p)
    c.drawLine(0, 0, 60 * math.sin(a), -60 * math.cos(a), stroke(VERM, 13))
    circle(c, 0, 0, 10, VERDE_E, w=0)
    text(c, "%d min" % round(m), 0, 150, 52, 0xFFFFFF, name=LILITA, outline=14, ink=VERDE_E)
    c.restore()


# =========================================================================== the backpack
def mochila(c, t, ab=0.0):
    """ab 1 = stuffed, flap up; 0 = empty and flat."""
    vgrad(c, -900, 1330, 0x57A82F, 0xA9DE93)
    vgrad(c, 1330, 2900, 0xD5DDCB, 0xB4BFAC)
    mancha(c, 540, 1560, 330 + 70 * ab, 42, 0x4A5A44, 130, 22)
    M, E = 0x2F8F3A, 0x14491D
    c.save()
    c.translate(540, 1560)
    c.scale(0.82 + 0.28 * ab, (0.8 + 0.3 * ab) * (1 + 0.012 * math.sin(t * 6)))
    for sx in (-1, 1):                                                                     # straps and side pockets
        p = skia.Path()
        p.moveTo(sx * 190, -560)
        p.cubicTo(sx * 350, -500, sx * 350, -180, sx * 240, -90)
        c.drawPath(p, stroke(E, 62))
        c.drawPath(p, stroke(0xF08C00, 42))
    if ab > 0.02:                                                                         # what is inside
        k = ab
        c.save()
        c.translate(0, -520 + 190 * (1 - k))
        for x, y, rot, f in ((-150, -110, -14, _livro), (-20, -170, 4, _garrafa), (130, -120, 12, _bola), (60, -60, -20, _livro)):
            c.save()
            c.translate(x, y + 8 * math.sin(t * 7 + x))
            c.rotate(rot)
            f(c)
            c.restore()
        c.restore()
    corpo = rrect_path(-260, -560, 520, 560, 120)
    shape(c, corpo, M, w=12, ink=E, k=0.16)
    c.save()                                                                              # flap hinges up
    c.translate(0, -520)
    c.scale(1, 1 - 1.75 * ab)
    shape(c, poly_path([(-250, -30), (250, -30), (236, 170), (150, 215), (-150, 215), (-236, 170)], smooth=False), shade(M, 0.1 if ab < 0.5 else -0.3), w=12, ink=E, k=0.1)
    if ab < 0.5:
        shape(c, rrect_path(-30, 160, 60, 84, 14), 0xF08C00, w=9, ink=E)
    c.restore()
    shape(c, rrect_path(-180, -235, 360, 190, 42), shade(M, 0.16), w=11, ink=E, k=0.1)
    c.drawLine(-150, -180, 150, -180, stroke(E, 10))
    circle(c, 110, -166, 13, AMARELO, w=6, ink=E)
    if ab < 0.4:                                                                          # a droopy, empty face / a stuffed one
        for sx in (-1, 1):
            c.drawLine(sx * 70 - 22, -288, sx * 70 + 22, -288, stroke(E, 11))
    else:
        for sx in (-1, 1):
            circle(c, sx * 78, -360, 32, 0xFFFFFF, w=8, ink=E)
            circle(c, sx * 78, -360, 13, 0x111111, w=0)
        shape(c, ellipse_path(0, -292, 30, 24), 0x8E1F2B, w=8, ink=E)
    c.restore()


def _livro(c):
    shape(c, rrect_path(-75, -150, 150, 300, 14), 0xFF6B4A, w=10, ink=0x6B1F10)
    shape(c, rrect_path(-42, -106, 84, 46, 8), 0xFFF3DC, w=6, ink=0x6B1F10)


def _garrafa(c):
    shape(c, rrect_path(-52, -150, 104, 310, 34), 0x4DABF7, w=10, ink=0x11497B, k=0.2)
    shape(c, rrect_path(-34, -204, 68, 62, 14), 0xFFFFFF, w=9, ink=0x11497B)


def _bola(c):
    shape(c, ellipse_path(0, 0, 112, 112), 0xFFD43B, w=10, ink=0x8A5A00, k=0.2)
    c.drawPath(_arco(-104, -34, 104, 46), stroke(0x8A5A00, 8))
    c.drawPath(_arco(-104, 40, 104, -40), stroke(0x8A5A00, 8))


# =========================================================================== the product
_fotos = {}


def foto(c, arq, x, y, lado, rot=0.0, s=1.0):
    """Photo card with a white frame and a soft shadow."""
    if arq not in _fotos:
        _fotos[arq] = skia.Image.open(os.path.join(ROOT, "bounce", "clips", "poros", "fotos", arq))
    im, h = _fotos[arq], lado / 2
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    p = fill(0x1E3A1E, 110)
    p.setMaskFilter(blur(28))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-h - 6, -h + 22, lado + 12, lado + 12), 60, 60), p)
    c.drawPath(rrect_path(-h - 14, -h - 14, lado + 28, lado + 28, 64), fill(0xFFFFFF))
    c.save()
    c.clipPath(rrect_path(-h, -h, lado, lado, 52), doAntiAlias=True)
    m = im.width() * 0.028                                                                # crops away the old frame
    c.drawImageRect(im, skia.Rect.MakeLTRB(m, m, im.width() - m, im.height() - m), skia.Rect.MakeXYWH(-h, -h, lado, lado), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    c.restore()
    c.restore()


def vitrine(c, t, verde=False):
    """Backdrop for the product."""
    if verde:
        vgrad(c, -900, 1400, 0x57A82F, 0xB5E6A0)
        vgrad(c, 1400, 2900, 0xD5DDCB, 0xB4BFAC)
    else:
        vgrad(c, -900, 1400, 0xFFF8E6, 0xE4F6DA)
        vgrad(c, 1400, 2900, 0xCFE8C2, 0xA7D391)
    c.save()
    c.translate(540, 1010)
    c.rotate(t * 9)
    for k in range(12):
        a, d = math.radians(30 * k), math.radians(7.5)
        c.drawPath(poly_path([(0, 0)] + [(1700 * math.cos(a + e), 1700 * math.sin(a + e)) for e in (-d, d)]), fill(0xFFFFFF, 60 if verde else 90))
    c.restore()


def seta(c, u, t):
    """Orange arrow that draws itself towards the cart, bottom left."""
    p = skia.Path()
    p.moveTo(800, 1500)
    p.cubicTo(760, 1660, 500, 1680, 300, 1640)
    d = 14 * math.sin(t * 9)
    c.save()
    c.translate(-d, d * 0.3)
    m = skia.PathMeasure(p, False)
    q = skia.Path()
    m.getSegment(0, m.getLength() * min(1, u), q, True)
    for cl, w in ((VERDE_E, 58), (0xFF922B, 36)):
        c.drawPath(q, stroke(cl, w))
    if u >= 1:
        shape(c, poly_path([(190, 1612), (330, 1530), (316, 1738)], smooth=False), 0xFF922B, w=12, ink=VERDE_E)
    c.restore()


# =========================================================================== on top of everything
def etiqueta(c, txt, x, y, u, cor=VERDE, s=1.0, rot=0.0, marca=""):
    """A pill that pops in; u = seconds since it appeared; marca "x" or "v" adds a cross or a tick."""
    k = solta(u / 0.25) * s
    if u < 0 or k <= 0:
        return
    claro = cor in (AMARELO, 0xFFFFFF)
    f = font(58, LILITA)
    w = f.measureText(txt)
    tot = w + (62 if marca else 0)
    tinta = VERDE_E if claro else 0xFFFFFF
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    p = fill(0x10240F, 90)
    p.setMaskFilter(blur(10))
    c.drawPath(rrect_path(-tot / 2 - 36, -40, tot + 72, 96, 48), p)
    c.drawPath(rrect_path(-tot / 2 - 36, -48, tot + 72, 96, 48), fill(cor))
    c.drawString(txt, -tot / 2, 20, f, fill(tinta))
    mx = tot / 2 - 20
    if marca == "x":
        for d in (-1, 1):
            c.drawLine(mx - 17, -17 * d, mx + 17, 17 * d, stroke(tinta, 11))
    elif marca == "v":
        c.drawPath(poly_path([(mx - 20, 2), (mx - 6, 17), (mx + 20, -17)], close=False), stroke(tinta, 11))
    c.restore()


def legenda(c, palavras, ativa, u, tam=84):
    """Caption at the top: 2-3 words, the spoken one yellow."""
    while True:
        f = font(tam, LILITA)
        gap = tam * 0.38
        ls = [f.measureText(p) for p in palavras]
        tot = sum(ls) + gap * (len(ls) - 1)
        if tot <= 930:
            break
        tam -= 4
    x = W / 2 - tot / 2
    for k, (p, l) in enumerate(zip(palavras, ls)):
        c.save()
        c.translate(x + l / 2, 300)
        if k == ativa:
            z = 1 + 0.12 * max(0.0, 1 - u / 0.12)
            c.scale(z, z)
        c.drawString(p, -l / 2, 0, f, stroke(VERDE_E, 22))
        c.drawString(p, -l / 2, 0, f, fill(AMARELO if k == ativa else 0xFFFFFF))
        c.restore()
        x += l + gap


def bolhas(c, t):
    """Blurred coloured balls drifting at the edges."""
    for k, (x, y, r, cl) in enumerate(((20, 560, 40, 0xFF9F6B), (1040, 640, 46, 0x9ACBFA), (1062, 1230, 52, 0xFFD43B), (10, 1330, 92, 0xFFAB8A), (960, 1700, 44, 0xFF9DB8), (130, 1760, 56, 0xFFE28A))):
        x, y = x + 16 * math.sin(t * 0.9 + k), y + 24 * math.sin(t * 0.7 + 2 * k)
        mancha(c, x, y, r, r, cl, 200, 7)
        mancha(c, x - r * 0.3, y - r * 0.3, r * 0.4, r * 0.35, 0xFFFFFF, 150, 9)
