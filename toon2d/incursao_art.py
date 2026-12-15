"""Art for 'Beto finalmente ficou forte... mas encontrou uma masmorra secreta!' (part 3 of cacador/sistema): the new
team of hunters, a goblin monster, the special (secret) dungeon, the presence moving in its shadows (never shown),
and the status window whose attributes count up. Original art."""
import copy
import math
import random

import skia

from . import scenes as S
from . import cenarios as CN
from . import cacador_art as CA
from . import sistema_art as SA
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle

X0, X1, G = S.X0, S.X1, S.FLOOR
BLUE, RED, FONT = CA.BLUE, CA.RED, CA.FONT


def looks(base):
    L = SA.looks(base)

    def mk(src, shirt, armour, back=None):
        lk = copy.copy(L[src])
        lk.height = 1.12 if src != "empresario" else 1.28
        lk.shirt = lk.sleeve = shirt
        lk.pants = 0x1E2230
        lk.fx = dict(lk.fx)
        lk.fx["body"] = armour
        if back:
            lk.fx["back"] = back
        else:
            lk.fx.pop("back", None)
        return lk

    L["n_lider"] = mk("empresario", 0x2A2A3A, CA.armour(0x3A3550, "B", 0xF2C230), CA.cape(0x2E5E9E))
    L["n1"] = mk("e3", 0x8E2E5E, CA.armour(0xE09AC0, "C", 0xC93D8A))
    L["n2"] = mk("e6", 0x2E6E7E, CA.armour(0x9AD8E0, "C", 0x2E9EB0), CA.cape(0x1E4E5E))
    L["n3"] = mk("e7", 0x6E6E2E, CA.armour(0xD8D89A, "D", 0xB0A02E))
    return L


# =========================================================================== a goblin
def goblin(c, x, y, s=1.0, ph=0.0, hit=0.0, flip=-1, jump=0.0):
    """Green goblin with a club and red eyes; hit=1 squashes it white (about to poof)."""
    if hit > 0.98:
        return
    c.save()
    c.translate(x, y - jump)
    c.scale(s * (1 if flip > 0 else -1), s * (1 - 0.3 * hit))
    bob = math.sin(ph * 14) * 8
    skin, dark = 0x5E9E3A, 0x3A6E22
    for sd in (-1, 1):                                                          # legs
        c.drawLine(sd * 40, -120, sd * 55 + math.sin(ph * 14) * 15 * sd, 0, stroke(INK, 40))
        c.drawLine(sd * 40, -120, sd * 55 + math.sin(ph * 14) * 15 * sd, 0, stroke(dark, 28))
    c.translate(0, bob)
    shape(c, poly_path([(-80, -170), (80, -170), (60, -100), (-60, -100)]), 0x6B4A2A, w=5)       # loincloth
    shape(c, ellipse_path(0, -220, 90, 80), skin, w=6, k=0.2)                   # belly
    c.drawLine(70, -240, 150, -300, stroke(INK, 30))                            # arm + club
    c.drawLine(70, -240, 150, -300, stroke(skin, 20))
    shape(c, poly_path([(130, -290), (170, -440), (215, -430), (175, -280)], smooth=True), 0x7A5230, w=5)
    for k in range(3):
        circle(c, 175 + k * 8, -400 + k * 40, 7, 0xC9CDD4, w=3)
    shape(c, ellipse_path(0, -350, 95, 85), skin, w=6, k=0.2)                  # head
    for sd in (-1, 1):                                                          # ears
        shape(c, poly_path([(sd * 80, -370), (sd * 170, -420), (sd * 90, -330)]), skin, w=5)
        CN.glow(c, sd * 32, -365, 34, RED, 200)
        c.drawPath(poly_path([(sd * 50, -355), (sd * 30, -375), (sd * 12, -360)]), fill(0xFF5A5A))
    c.drawPath(poly_path([(-40, -315), (40, -315), (30, -300), (-30, -300)]), fill(0x2A0A10))
    for k in range(4):
        tx = -30 + k * 20
        c.drawPath(poly_path([(tx, -315), (tx + 8, -302), (tx + 16, -315)]), fill(0xFFFFFF))
    if hit > 0.02:
        c.drawCircle(0, -260, 200, fill(0xFFFFFF, int(200 * hit)))
    c.restore()


# =========================================================================== the special dungeon
def especial(c):
    S._vgrad(c, X0, -1000, X1, G, 0x07030A, 0x240814)
    CN.glow(c, 540, 520, 800, 0x8B0A2A, 90)
    shape(c, poly_path([(180, G), (180, -100), (540, -420), (900, -100), (900, G)]), 0x120A14, w=8)      # the gate
    shape(c, poly_path([(260, G), (260, -40), (540, -300), (820, -40), (820, G)]), 0x050206, w=6)
    rr = random.Random(5)
    for k in range(18):                                                         # red runes around the gate
        a = math.pi * (0.05 + 0.9 * k / 17)
        rx, ry = 540 - math.cos(a) * 420, 300 - math.sin(a) * 600
        c.drawPath(poly_path([(rx, ry - 22), (rx + 13, ry), (rx, ry + 22), (rx - 13, ry)]), fill(0xFF2A4A))
    for x in (-380, 1460):                                                      # giant obsidian pillars + chains
        shape(c, rrect_path(x - 130, -900, 260, G + 900, 12), 0x16101C, w=7, k=0.2)
        for y in range(-700, int(G), 200):
            c.drawLine(x - 130, y, x + 130, y + 40, stroke(0x2A1E30, 6))
    for x0, x1 in ((-250, 260), (1330, 820)):
        for k in range(14):
            u = k / 13
            cx, cy = x0 + (x1 - x0) * u, -200 + math.sin(u * math.pi) * 260
            c.drawOval(skia.Rect.MakeXYWH(cx - 16, cy - 10, 32, 20), stroke(0x4A3A50, 7))
    S._vgrad(c, X0, G, X1, 2700, 0x1E0A14, 0x08040A)
    for x in (-150, 1250, 120, 980):                                            # bone piles
        for k in range(4):
            bx, by = x + rr.uniform(-60, 60), G + 60 + rr.uniform(0, 80)
            c.drawLine(bx - 50, by, bx + 50, by - 14, stroke(0xD8CFC0, 12))
        circle(c, x, G + 30, 34, 0xD8CFC0, w=5)
        c.drawCircle(x - 12, G + 26, 8, fill(INK))
        c.drawCircle(x + 12, G + 26, 8, fill(INK))
    for k in range(6):                                                          # red fog on the floor
        CN.glow(c, -400 + k * 420, G + 40, 360, 0x6A0A1A, 80)


def presenca(c, x, y, s=1.0, a=0.0, ph=0.0):
    """Something in the shadows: a huge dark bulk and pairs of red eyes that drift and blink. Never shown whole."""
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(255 * min(a, 1.0)))
    c.translate(x + math.sin(ph * 0.8) * 60, y)
    c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-700, -900, 700, 200), fill(0x000000, 200))
    for k, (ex, ey, r) in enumerate(((-120, -520, 1.0), (-360, -300, 0.6), (300, -380, 0.7), (520, -120, 0.5),
                                     (-560, -40, 0.5))):
        if math.sin(ph * 2.2 + k * 1.7) > 0.85:                                 # blink
            continue
        for sd in (-1, 1):
            px = ex + sd * 60 * r
            CN.glow(c, px, ey, 90 * r, RED, 220)
            c.drawPath(poly_path([(px - sd * 40 * r, ey + 8 * r), (px, ey - 18 * r), (px + sd * 38 * r, ey - 6 * r),
                                  (px + sd * 6 * r, ey + 16 * r)], smooth=True), fill(0xFF4A4A))
    c.restore()


# =========================================================================== overlays
def stats(t0, t1, rows, up0, up1, y=700, title="[ STATUS ]", level=(1, 1)):
    """Status window; each row (name, v0, v1) counts from v0 to v1 between up0 and up1."""
    def fn(c, t):
        k = min(1.0, max(0.0, (t - t0) / 0.3))
        u = min(1.0, max(0.0, (t - up0) / max(0.01, up1 - up0)))
        c.save()
        c.translate(540, y)
        c.scale(1.0, k)
        CA._window(c, -460, -330, 920, 660)
        c.restore()
        if k < 1:
            return
        text(c, title, 540, y - 250, 54, BLUE, name=FONT)
        lv = int(round(level[0] + (level[1] - level[0]) * u))
        text(c, "BETO   ·   NÍVEL %d" % lv, 540, y - 170, 48, 0xFFFFFF, name=FONT)
        for j, (nm, v0, v1) in enumerate(rows):
            yy = y - 70 + j * 100
            v = int(round(v0 + (v1 - v0) * u))
            text(c, nm, 300, yy, 44, 0xC9D6E8, name=FONT)
            text(c, str(v), 680, yy, 54, 0x69DB7C if v > v0 else 0xFFFFFF, name=FONT)
            if v > v0:
                text(c, "+%d" % (v - v0), 830, yy, 42, 0x69DB7C, name=FONT)
    return (t0, t1, fn)


def perigo(t0, t1, fill_t0, fill_t1, y=700):
    """Danger meter: the bar fills to the top in red; reads EXTREMO."""
    def fn(c, t):
        k = min(1.0, max(0.0, (t - t0) / 0.3))
        u = min(1.0, max(0.0, (t - fill_t0) / max(0.01, fill_t1 - fill_t0)))
        c.save()
        c.translate(540, y)
        c.scale(1.0, k)
        CA._window(c, -460, -230, 920, 460, RED if u > 0.6 else BLUE)
        c.restore()
        if k < 1:
            return
        text(c, "NÍVEL DE PERIGO", 540, y - 120, 56, RED if u > 0.6 else BLUE, name=FONT)
        c.drawRect(skia.Rect.MakeLTRB(140, y - 50, 940, y + 20), fill(0x1A0A10))
        col_ = 0x69DB7C if u < 0.3 else 0xF2C230 if u < 0.6 else RED
        c.drawRect(skia.Rect.MakeLTRB(140, y - 50, 140 + 800 * u, y + 20), fill(col_))
        c.drawRect(skia.Rect.MakeLTRB(140, y - 50, 940, y + 20), stroke(0xFFFFFF, 4))
        lbl = "BAIXO" if u < 0.3 else "ALTO" if u < 0.6 else "EXTREMO!"
        text(c, lbl, 540, y + 140, 72 if u >= 0.6 else 56, col_, name=FONT)
    return (t0, t1, fn)


S.SCENES.update(especial=especial)
