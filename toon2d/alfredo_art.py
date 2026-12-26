"""Art for 'Beto deixava todo mundo super-forte, mas Alfredo era o favorito da cidade!': Alfredo (rich, elegant, a
gold watch and a pocket square), his limousine, a liftable bus, the supermarket (inside, and the whole building that
the girl lifts), a foreground shelf to hide behind, rubble and a cracked wall for the destruction."""
import copy
import random

import skia

from . import character as ch
from . import scenes as S
from . import cenarios as CN
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"
G = S.FLOOR
X0, X1 = -700, 1780


def _alfredo_body(c, look, p, dims, top, hip_y):
    """Pocket square and a gold watch: money you can see."""
    tw = dims[0]
    shape(c, poly_path([(tw * 0.18, top + 40), (tw * 0.36, top + 40), (tw * 0.30, top + 70)]), 0xFFD23C, w=3)
    shape(c, rrect_path(-tw * 0.10, top + 8, tw * 0.20, 26, 6), 0xFFFFFF, w=3)        # white collar


def looks(L):
    L["alfredo"] = ch.Look(skin="light", shirt=0x1F2A44, sleeve=0x1F2A44, pants=0x1F2A44, shoes=0x111111,
                           hair=0x1A120C, hair_style="short", eyes=0x2E5E9E, extras=("tie",), height=1.26, width=1.12,
                           fx={"body": _alfredo_body})
    L["garota"] = copy.copy(L["leticia"])
    L["rapaz"] = copy.copy(L["e3"])
    return L


def limusine(c, x, y, s=1.0, door=0.0, flip=1):
    """A very long black limousine; door 0..1 swings the back door open."""
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    shape(c, rrect_path(-520, -170, 1040, 120, 40), 0x15161C, w=7, k=0.2)
    shape(c, rrect_path(-380, -260, 700, 100, 36), 0x15161C, w=7, k=0.2)
    for k in range(4):
        shape(c, rrect_path(-350 + k * 165, -245, 140, 70, 14), 0x3B4A63, w=4)
    c.drawLine(-500, -110, 500, -110, stroke(0xC9CFD6, 5))                          # chrome line
    for wx in (-370, 370):
        circle(c, wx, -45, 50, 0x23252B, w=6)
        circle(c, wx, -45, 22, 0xC9CFD6, w=4)
    c.drawCircle(505, -130, 14, fill(0xFFF1B8))
    shape(c, poly_path([(420, -275), (440, -300), (460, -275)]), 0xFFD23C, w=3)     # gold ornament
    if door > 0:
        dw = 150 * (1 - door * 0.75)
        shape(c, rrect_path(-60 - dw, -250, dw, 200, 10), 0x22242C, w=6, k=0.1)
        c.drawRect(skia.Rect.MakeLTRB(-60, -248, 90, -52), fill(0x5A1E2A))          # red velvet inside
    c.restore()


def onibus(c, x, y, s=1.0, tilt=0.0):
    """City bus, can be tilted when someone lifts it."""
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    shape(c, rrect_path(-360, -320, 720, 280, 34), 0x2F9E44, w=7, k=0.12)
    for k in range(5):
        shape(c, rrect_path(-330 + k * 128, -290, 104, 100, 12), 0xBFE3F7, w=4)
    c.drawRect(skia.Rect.MakeLTRB(-360, -160, 360, -140), fill(0xFFFFFF))
    text(c, "CIRCULAR", 0, -78, 54, 0xFFFFFF, name=FONT)
    for wx in (-230, 230):
        circle(c, wx, -40, 50, 0x2F3442, w=5)
        circle(c, wx, -40, 20, 0xC9CFD6, w=3)
    c.restore()


def mercado(c, x, y, s=1.0, tilt=0.0):
    """The whole supermarket building (base at y), so it can be picked up."""
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    shape(c, rrect_path(-560, -700, 1120, 700, 8), 0xF1F3F5, w=8, k=0.08)
    shape(c, rrect_path(-560, -700, 1120, 90, 8), 0xE03131, w=8)
    text(c, "SUPERMERCADO", 0, -632, 74, 0xFFFFFF, name=FONT)
    for k in range(3):
        shape(c, rrect_path(-520 + k * 280, -520, 240, 300, 8), 0xBFE3F7, w=5)
        for j in range(3):
            c.drawRect(skia.Rect.MakeXYWH(-500 + k * 280 + j * 75, -300, 55, 60),
                       fill((0xFF922B, 0x69DB7C, 0xFFD43B)[(j + k) % 3]))
    shape(c, rrect_path(320, -420, 200, 420, 8), 0x8FD3F5, w=6)                      # glass door
    c.drawLine(420, -420, 420, 0, stroke(INK, 4))
    shape(c, rrect_path(-560, -30, 1120, 30, 4), 0x868E96, w=5)
    c.restore()


def prateleira(c, x, y, s=1.0):
    """A tall shelf full of groceries: something to hide behind."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-260, -760, 520, 760, 8), 0xADB5BD, w=7)
    r = random.Random(5)
    for j in range(4):
        yy = -720 + j * 180
        c.drawRect(skia.Rect.MakeLTRB(-240, yy + 150, 240, yy + 166), fill(0x6C757D))
        xx = -228
        while xx < 200:
            w_ = r.choice((44, 56, 70))
            h_ = r.choice((90, 110, 130))
            col = r.choice((0xE03131, 0x1C7ED6, 0xFFD43B, 0x37B24D, 0xF76707, 0xF783AC, 0xFFFFFF))
            shape(c, rrect_path(xx, yy + 150 - h_, w_ - 6, h_, 8), col, w=3, k=0.15)
            xx += w_
    c.restore()


def entulho(c, x, y, s=1.0):
    """A pile of broken bricks and a bent street sign."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    r = random.Random(9)
    for _ in range(16):
        bx, by = r.uniform(-200, 200), -r.uniform(0, 110)
        shape(c, rrect_path(bx - 40, by - 24, 80, 48, 8), r.choice((0xC0574A, 0xA8453A, 0x8E959C)), w=4, k=0.1)
    c.drawLine(140, 0, 190, -260, stroke(0x868E96, 12))
    shape(c, rrect_path(150, -330, 120, 80, 8), 0x1C7ED6, w=4)
    c.restore()


def predio_rachado(c, x, y, s=1.0, crack=1.0):
    """A small building with a big crack and a missing corner."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-220, 0), (-220, -760), (120, -760), (220, -640), (220, 0)]), 0xE8B887, w=7, k=0.1)
    for j in range(4):
        for k in range(2):
            shape(c, rrect_path(-170 + k * 200, -700 + j * 170, 110, 110, 8), 0xBFE3F7, w=4)
    if crack > 0:
        pts = [(-40, -760), (10, -600), (-30, -470), (40, -330), (-10, -200), (30, -60)]
        pth = skia.Path()
        pth.moveTo(*pts[0])
        for p_ in pts[1:]:
            pth.lineTo(*p_)
        c.drawPath(pth, stroke(INK, 10 * crack))
    c.restore()


def supermercado(c):
    """Inside the supermarket: long aisles, price signs, a tiled floor."""
    S._vgrad(c, X0, -900, X1, G, 0xF8F9FA, 0xE9ECEF)
    for lx in range(-500, 1700, 420):                                               # ceiling lights
        c.drawRect(skia.Rect.MakeLTRB(lx, 260, lx + 260, 290), fill(0xFFFFFF))
        c.drawRect(skia.Rect.MakeLTRB(lx, 260, lx + 260, 290), stroke(0xCED4DA, 4))
    for k, (sx, lbl) in enumerate(((-420, "OFERTAS"), (420, "BEBIDAS"), (1260, "DOCES"))):
        prateleira(c, sx, G - 10, 0.9)
        shape(c, rrect_path(sx - 130, 430, 260, 80, 14), (0xE03131, 0x1C7ED6, 0xF76707)[k], w=5)
        text(c, lbl, sx, 485, 40, 0xFFFFFF, name=FONT)
    S._vgrad(c, X0, G, X1, 2700, 0xDEE2E6, 0xCED4DA)
    for y in range(G + 70, 2700, 110):
        c.drawLine(X0, y, X1, y, stroke(0x000000, 3, a=35))
    for x in range(X0, X1, 160):
        c.drawLine(x, G, x + (x - 540) * 0.6, 2700, stroke(0x000000, 3, a=25))


def mercado_rua(c):
    """The street in front of the supermarket."""
    S.SCENES["street"](c)
    mercado(c, 540, G - 20, 0.9)


S.SCENES.update(supermercado=supermercado, mercado_rua=mercado_rua)


def carro(c, x, y, s=1.0, color=0x4DABF7, tilt=0.0):
    """A car that can be picked up and tilted."""
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    CN.car(c, 0, 0, s, color)
    c.restore()
