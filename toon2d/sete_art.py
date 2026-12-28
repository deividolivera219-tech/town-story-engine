"""Art for the 'famous reference' pair (golpe, boneca): a power aura, an eye-piece power reader, an energy ball and
beam, golden/blue spiky-hair looks, a giant doll that turns round, a pigeon nest, stone looks and a school gym with
bleachers.

Body props are anchored at the feet (x, y) of a person of height factor hh (LOOKS[n].height) drawn at size s."""
import copy
import math

import skia

from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"
GOLD, SKY = 0xFFD43B, 0x4DABF7


def looks(L):
    from .queda_art import stone
    from . import troca_art as TA
    TA._look("alfredo")
    for n in ("alfredo", "beto", "e2"):
        k = copy.copy(L[n])
        k.hair, k.hair_style = GOLD, "spiky"
        L[n + "_ouro"] = TA._LOOKS[n + "_ouro"] = k
    k = copy.copy(L["beto"])
    k.hair = SKY
    L["beto_azul"] = k
    for n in ("homem", "alfredo", "e1", "e2", "e3", "e4", "e5", "e6"):
        L[n + "_pedra"] = stone(L[n])
    return L


# ------------------------------------------------------------------ power
def aura(c, x, y, s=1.0, hh=1.0, col=GOLD, ph=0.0, a=1.0):
    """A flickering flame-shaped glow around a standing body."""
    if x < -2000 or a < 0.02:
        return
    col = int(col)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    H = 640 * hh
    for layer, (w, al) in enumerate(((230, 45), (175, 60), (120, 75))):
        p = skia.Path()
        n = 14
        pts = []
        for i in range(n + 1):
            u = i / n
            yy = -u * H
            ww = w * (1 - 0.6 * u ** 2) * (1 + 0.12 * math.sin(ph * 9 + i * 1.7 + layer))
            pts.append((ww, yy))
        p.moveTo(-pts[0][0], 20)
        for i, (ww, yy) in enumerate(pts):
            p.lineTo(-ww - (30 if i % 2 else 0), yy)
        p.lineTo(0, -H - 90 - 30 * math.sin(ph * 11 + layer))
        for i, (ww, yy) in reversed(list(enumerate(pts))):
            p.lineTo(ww + (30 if i % 2 else 0), yy)
        p.close()
        c.drawPath(p, fill(col, int(al * a)))
    for k in range(6):                                                   # rising sparks
        u = (ph * 1.7 + k / 6) % 1.0
        sx = (k - 2.5) * 70
        c.drawLine(sx, -u * H, sx, -u * H - 70, stroke(0xFFFFFF, 8, int(200 * a * (1 - u))))
    c.restore()


def leitor(c, x, y, s=1.0, hh=1.0, flip=1.0):
    """A green see-through eye-piece over the right eye of a person standing at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y - 395 * hh * s)
    c.scale(s * (1 if flip >= 0 else -1), s)
    c.drawLine(10, -30, 120, -30, stroke(INK, 14))
    c.drawLine(10, -30, 120, -30, stroke(0xADB5BD, 8))
    shape(c, rrect_path(105, -60, 40, 90, 12), 0xADB5BD, w=5)
    r = rrect_path(-5, -45, 95, 70, 18)
    c.drawPath(r, fill(0x51CF66, 150))
    c.drawPath(r, stroke(INK, 6))
    c.drawLine(10, -30, 35, -30, stroke(0xFFFFFF, 5, 200))
    c.restore()


def energia(c, x, y, s=1.0, ph=0.0, col=SKY, a=1.0):
    """A crackling ball of energy centred at (x, y), about 120 px across at s=1."""
    if x < -2000 or s < 0.02 or a < 0.02:
        return
    col = int(col)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for r, al in ((150, 60), (110, 110), (80, 200)):
        c.drawCircle(0, 0, r * (1 + 0.06 * math.sin(ph * 14 + r)), fill(col, int(al * a)))
    c.drawCircle(0, 0, 55, fill(0xFFFFFF, int(240 * a)))
    for k in range(5):
        ang = ph * 6 + k * 1.256
        p = skia.Path()
        p.moveTo(math.cos(ang) * 60, math.sin(ang) * 60)
        p.lineTo(math.cos(ang + 0.3) * 120, math.sin(ang + 0.3) * 120)
        p.lineTo(math.cos(ang + 0.1) * 175, math.sin(ang + 0.1) * 175)
        c.drawPath(p, stroke(0xFFFFFF, 7, int(220 * a)))
    c.restore()


def raio(c, x, y, s=1.0, x2=0.0, y2=0.0, w=90.0, ph=0.0, col=SKY, a=1.0):
    """A thick glowing beam from (x, y) to (x2, y2)."""
    if x < -2000 or a < 0.02:
        return
    col = int(col)
    for ww, al in ((w * 1.6, 70), (w, 160), (w * 0.45, 255)):
        p = stroke(col if al < 255 else 0xFFFFFF, ww * (1 + 0.08 * math.sin(ph * 20)), int(al * a))
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x2, y2, p)
    energia(c, x2, y2, s * 1.3, ph, col, a)


# ------------------------------------------------------------------ giant doll
def boneca(c, x, y, s=1.0, turn=1.0, laugh=0.0, ph=0.0):
    """A giant doll standing at (x, y), about 1500 px tall at s=1: turn 0 shows her back (hair), 1 her face;
    laugh 1 shuts her eyes, opens a huge mouth and shakes her."""
    if x < -2000:
        return
    c.save()
    c.translate(x + 14 * laugh * math.sin(ph * 40), y)
    c.scale(s, s)
    for dx in (-90, 90):                                                    # legs, socks, shoes
        shape(c, rrect_path(dx - 45, -420, 90, 380, 30), 0xFFE3C4, w=8)
        shape(c, rrect_path(dx - 48, -200, 96, 170, 26), 0xFFFFFF, w=7)
        shape(c, rrect_path(dx - 70, -60, 140, 70, 34), 0x212529, w=7)
    shape(c, poly_path([(-160, -980), (160, -980), (330, -380), (-330, -380)]), 0xF06595, w=9, k=0.12)
    for i in range(7):
        c.drawCircle(-270 + i * 90, -405, 34, fill(0xFFFFFF))
    swing = 18 * laugh * math.sin(ph * 30)
    for side in (-1, 1):                                                    # arms
        c.save()
        c.translate(side * 165, -930)
        c.rotate(-side * (22 + swing))
        shape(c, rrect_path(-40, 0, 80, 420, 38), 0xFFE3C4, w=8)
        c.restore()
    shape(c, rrect_path(-170, -1010, 340, 80, 30), 0xFFFFFF, w=8)        # collar
    hx, hy, R = 0, -1250, 260
    for side in (-1, 1):                                                    # pigtails behind the head
        circle(c, side * 300, hy + 40, 120, 0x5C3B1E, w=9)
        shape(c, poly_path([(side * 225, hy - 80), (side * 300, hy - 150), (side * 330, hy - 60)]), 0xE03131, w=7)
    if turn < 0.5:
        circle(c, hx, hy, R, 0x5C3B1E, w=10)
        c.drawLine(0, hy - R + 20, 0, hy + R - 40, stroke(0x3E2612, 12))
        for side in (-1, 1):
            c.drawCircle(side * 200, hy - 170, 55, fill(0xE03131))
            c.drawCircle(side * 200, hy - 170, 55, stroke(INK, 7))
    else:
        circle(c, hx, hy, R, 0xFFE3C4, w=10)
        p = skia.Path()                                                     # fringe
        p.addArc(skia.Rect.MakeLTRB(-R, hy - R, R, hy + R), 180, 180)
        p.lineTo(R, hy - 90)
        for i in range(7):
            p.lineTo(R - (i + 0.5) * 2 * R / 7, hy - 40 - 50 * (i % 2))
        p.lineTo(-R, hy - 90)
        p.close()
        shape(c, p, 0x5C3B1E, w=9)
        for side in (-1, 1):
            c.drawCircle(side * 150, hy + 60, 45, fill(0xFF8FA3, 150))
            ex = side * 95
            if laugh > 0.5:
                ar = skia.Path()
                ar.addArc(skia.Rect.MakeLTRB(ex - 45, hy - 30, ex + 45, hy + 40), 200, 140)
                c.drawPath(ar, stroke(INK, 14))
                c.drawCircle(ex + side * 60, hy + 40 + (ph * 300) % 60, 16, fill(SKY))
            else:
                circle(c, ex, hy, 52, 0xFFFFFF, w=8)
                c.drawCircle(ex, hy + 6, 30, fill(INK))
                c.drawCircle(ex + 10, hy - 6, 10, fill(0xFFFFFF))
        if laugh > 0.5:
            m = skia.Path()
            m.addArc(skia.Rect.MakeLTRB(-110, hy + 20, 110, hy + 200), 0, 180)
            m.close()
            shape(c, m, 0x862E3E, w=9)
            c.drawRect(skia.Rect.MakeLTRB(-80, hy + 108, 80, hy + 130), fill(0xFFFFFF))
        else:
            c.drawLine(-40, hy + 130, 40, hy + 130, stroke(INK, 10))
    c.restore()


def ninho(c, x, y, s=1.0, ph=0.0):
    """A twig nest with a pigeon sitting in it, centred on (x, y)."""
    if x < -2000:
        return
    from .pombo_art import pombo
    pombo(c, x + 10 * s, y - 40 * s, 0.55 * s, flap=0.5 + 0.5 * math.sin(ph * 6))
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-110, -40, 220, 70, 35), 0x8B5A2B, w=7)
    for k in range(7):
        c.drawLine(-100 + k * 30, -30, -80 + k * 30, 20, stroke(0x5C3B1E, 6))
    c.restore()


def pao(c, x, y, s=1.0, rot=0.0):
    """A loaf of bread centred at (x, y)."""
    if x < -2000:
        return
    from .invisivel_art import pao as _pao
    _pao(c, x, y, rot, s)


def placa(c, x, y, s=1.0, txt="TORNEIO DE GRITOS", col=0xE03131):
    """A banner board hung at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-430, -70, 860, 140, 20), int(col), w=9)
    text(c, txt, 0, 22, 62, 0xFFFFFF, name=FONT)
    c.restore()


# ------------------------------------------------------------------ gym
def quadra(c):
    """A school gym: pale wall, banner hook, crowded bleachers along the back and a wooden court floor."""
    from . import scenes as S
    S._vgrad(c, S.X0, -900, S.X1, S.FLOOR, 0xD0EBFF, 0xF1F3F5)
    for x in range(-560, 1700, 260):                                       # high windows
        shape(c, rrect_path(x, -500, 180, 260, 10), 0xFFFFFF, w=6)
        c.drawRect(skia.Rect.MakeLTRB(x + 10, -490, x + 170, -250), fill(0xA5D8FF))
    cols = (0xE03131, 0x1C7ED6, 0xF59F00, 0x37B24D, 0x9B5DE5, 0xF06595, 0x495057)
    for row, yy in enumerate((520, 760, 1000, 1240)):
        shape(c, rrect_path(S.X0, yy, S.X1 - S.X0, 70, 6), 0x8D6E63 if row % 2 else 0xA1887F, w=6)
        if row < 3:
            for i in range(26):
                hx = S.X0 + 60 + i * 90 + (45 if row % 2 else 0)
                if 380 < hx < 700 and row == 2:                            # a gap where someone can stand
                    continue
                k = (i * 3 + row) % len(cols)
                shape(c, rrect_path(hx - 34, yy + 120, 68, 110, 20), cols[k], w=5)
                circle(c, hx, yy + 95, 34, (0xF8D3B0, 0xC68A5E, 0x8D5A3B)[(i + row) % 3], w=5)
    S._vgrad(c, S.X0, S.FLOOR - 140, S.X1, 3200, 0xE8B46A, 0xC98A3E)
    c.drawLine(S.X0, S.FLOOR + 120, S.X1, S.FLOOR + 120, stroke(0xFFFFFF, 10))
    c.drawOval(skia.Rect.MakeLTRB(240, S.FLOOR + 40, 840, S.FLOOR + 220), stroke(0xFFFFFF, 10))


def _register():
    from . import scenes as S
    S.SCENES.update(quadra=quadra)


_register()
