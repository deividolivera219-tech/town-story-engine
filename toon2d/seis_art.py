"""Art for the fourth 2-minute batch (lixo, gelo, espinha, sono, grudado): trash that sticks to a body, a garbage
truck, an ice block that freezes a body from the feet up, winter clothes, pimples, a photo camera, a robber's mask,
a bread bag, a phone stuck over a face, a kite, a lake and a cinema.

Body props are anchored at the feet (x, y) of a person of height factor hh (LOOKS[n].height) drawn at size s."""
import copy
import math
import random

import skia

from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


def looks(L):
    r = copy.copy(L["homem"])
    r.shirt = r.sleeve = 0x212529
    r.pants = 0x343A40
    L["ladrao"] = r
    return L


# ------------------------------------------------------------------ trash
def _item(c, k, rot=0.0, sz=1.0):
    """One piece of trash at the origin, about 90 px: 0 banana peel, 1 bottle, 2 sardine can, 3 pizza box,
    4 trash bag, 5 egg shell, 6 rotten watermelon, 7 crumpled paper, 8 apple core."""
    c.save()
    c.rotate(rot)
    c.scale(sz, sz)
    k = int(k) % 9
    if k == 0:
        for a in (-35, 0, 35):
            c.save()
            c.rotate(a)
            shape(c, rrect_path(-14, -60, 28, 62, 14), 0xFFD43B, w=5)
            c.restore()
        shape(c, rrect_path(-10, -8, 20, 30, 8), 0xE8B923, w=5)
    elif k == 1:
        shape(c, rrect_path(-22, -40, 44, 80, 14), 0x51CF66, w=5, a=230)
        shape(c, rrect_path(-9, -62, 18, 26, 5), 0x51CF66, w=5, a=230)
        c.drawLine(-10, -28, -10, 26, stroke(0xFFFFFF, 6, a=170))
    elif k == 2:
        shape(c, rrect_path(-50, -28, 100, 56, 26), 0xADB5BD, w=5)
        shape(c, poly_path([(-30, 0), (10, -14), (10, 14)]), 0x74C0FC, w=4)
        shape(c, poly_path([(10, 0), (28, -12), (28, 12)]), 0x74C0FC, w=4)
    elif k == 3:
        shape(c, rrect_path(-55, -55, 110, 110, 6), 0xC68B4E, w=5)
        text(c, "PIZZA", 0, 12, 28, 0xE03131, name=FONT)
    elif k == 4:
        shape(c, rrect_path(-45, -40, 90, 85, 36), 0x343A40, w=5)
        shape(c, poly_path([(-14, -40), (0, -62), (14, -40)]), 0x343A40, w=5)
    elif k == 5:
        for dx in (-26, 26):
            shape(c, poly_path([(dx - 26, 0), (dx - 18, -22), (dx - 8, -10), (dx, -26), (dx + 8, -10),
                                (dx + 18, -22), (dx + 26, 0), (dx + 18, 18), (dx - 18, 18)]), 0xFFF9DB, w=5)
    elif k == 6:
        circle(c, 0, 0, 62, 0x5C940D, w=6)
        c.drawCircle(0, 0, 46, fill(0xC2255C))
        for px, py in ((-20, -10), (15, 12), (5, -25), (-8, 22)):
            c.drawCircle(px, py, 8, fill(0x5C3D2E))
        c.drawCircle(18, -18, 14, fill(0x7A5C2E, 200))
    elif k == 7:
        shape(c, poly_path([(-36, -10), (-20, -36), (8, -32), (36, -14), (30, 22), (6, 36), (-26, 28)]),
              0xE9ECEF, w=5)
        c.drawLine(-18, -10, 12, 14, stroke(0xADB5BD, 4))
    else:
        shape(c, rrect_path(-16, -38, 32, 76, 14), 0xFFF3BF, w=5)
        shape(c, rrect_path(-30, -48, 60, 22, 10), 0xE03131, w=5)
        shape(c, rrect_path(-30, 26, 60, 22, 10), 0xE03131, w=5)
    c.restore()


def _spots(seed, k):
    rnd = random.Random(seed)
    pts = []
    for i in range(k):
        pts.append((rnd.uniform(-90, 90), rnd.uniform(40, 330), rnd.uniform(-40, 40), i % 9 if seed == 0 else
                    rnd.randrange(9)))
    return pts


def sujeira(c, x, y, s=1.0, hh=1.0, n=0.0, seed=0.0, mont=0.0, k=-1.0):
    """n pieces of trash stuck over a body standing at (x, y) (all of kind k if k >= 0); mont 0..1 grows a heap
    of trash over it."""
    if x < -2000 or (n < 0.05 and mont < 0.01):
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for i, (px, py, r, kind) in enumerate(_spots(int(seed), int(math.ceil(min(n, 60))))):
        u = min(1.0, n - i)
        if u <= 0:
            continue
        c.save()
        c.translate(px, -py * hh)
        _item(c, kind if k < 0 else k, r, 0.75 * (0.4 + 0.6 * u))
        c.restore()
    if mont > 0.01:
        h = 650 * mont * hh
        shape(c, poly_path([(-260, 0), (-200, -h * 0.6), (-90, -h), (60, -h * 0.95), (190, -h * 0.55),
                            (270, 0)], smooth=True), 0x8D6E4A, w=7)
        rnd = random.Random(3)
        for i in range(int(40 * mont)):
            v = rnd.uniform(0, 1)
            px = rnd.uniform(-220, 220) * (1 - 0.6 * v)
            c.save()
            c.translate(px, -h * v * 0.9 - 20)
            _item(c, rnd.randrange(9), rnd.uniform(-60, 60), 0.8)
            c.restore()
    c.restore()


def lixo1(c, x, y, s=1.0, k=0.0, rot=0.0):
    """A single piece of trash (kind k, see _item) centred at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    _item(c, k, rot)
    c.restore()


def caminhao_lixo(c, x, y, s=1.0, flip=1, ph=0.0):
    """A green garbage truck standing on (x, y), cab facing flip; ph spins the wheels."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    shape(c, rrect_path(-420, -470, 560, 400, 30), 0x2F9E44, w=7)
    shape(c, rrect_path(-450, -420, 60, 330, 16), 0x2B8A3E, w=6)
    shape(c, rrect_path(140, -360, 230, 290, 28), 0x40C057, w=7)
    shape(c, rrect_path(185, -330, 150, 100, 14), 0xA5D8FF, w=5)
    c.save()
    c.scale(flip, 1)
    text(c, "LIXO", -140 * flip, -250, 90, 0xFFFFFF, name=FONT, outline=5, ink=INK)
    c.restore()
    for wx in (-280, 0, 260):
        circle(c, wx, -60, 62, 0x343A40, w=6)
        circle(c, wx, -60, 24, 0xCED4DA, w=4)
        a_ = ph * 6.283
        c.drawLine(wx, -60, wx + 22 * math.cos(a_), -60 + 22 * math.sin(a_), stroke(INK, 5))
    c.restore()


# ------------------------------------------------------------------ ice
def gelo(c, x, y, s=1.0, hh=1.0, lvl=0.0, ph=0.0):
    """An ice block frozen over a body standing at (x, y), from the feet up to lvl (0..1 = the whole body)."""
    if x < -2000 or lvl < 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    top = -min(1.0, lvl) * 600 * hh - 10
    wd = 150
    pts = [(-wd, 20), (-wd, top + 25), (-wd + 50, top), (-20, top + 18), (40, top - 8), (wd - 30, top + 12),
           (wd, top + 30), (wd, 20)]
    p = poly_path(pts)
    c.drawPath(p, fill(0xA5D8FF, 150))
    c.drawPath(p, stroke(0x1971C2, 8))
    if top + 60 < -20:
        c.drawLine(-wd + 30, top + 60, -wd + 30, -20, stroke(0xFFFFFF, 12, a=170))
    if top + 200 < -20:
        c.drawLine(-wd + 60, top + 90, -wd + 60, top + 200, stroke(0xFFFFFF, 8, a=140))
    for i in range(3):
        u = (ph * 0.5 + i / 3) % 1.0
        c.drawCircle(wd - 40 - 30 * i, top + 40 + 300 * u * min(1, lvl), 6, fill(0xFFFFFF, 160))
    c.restore()


def cubo(c, x, y, s=1.0):
    """A small ice cube centred at (x, y) (a frozen finger)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-45, -45, 45, 45), 10, 10), fill(0xA5D8FF, 190))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-45, -45, 45, 45), 10, 10), stroke(0x1971C2, 6))
    c.drawLine(-25, -25, -25, 15, stroke(0xFFFFFF, 8, a=200))
    c.restore()


def pingo(c, x, y, s=1.0, ph=0.0):
    """A runny-nose icicle hanging from (x, y); a drop falls and repeats with ph."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-16, 0), (16, 0), (0, 70)]), 0xD0EBFF, w=5)
    u = (ph * 1.2) % 1.0
    c.drawCircle(0, 80 + 160 * u, 10, fill(0x74C0FC, int(255 * (1 - u))))
    c.restore()


def agasalho(c, x, y, s=1.0, hh=1.0):
    """Winter clothes over a body at (x, y): three puffy coats, a scarf and a beanie."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for i, col in enumerate((0x1864AB, 0x1C7ED6, 0x4DABF7)):
        g = 30 - 10 * i
        shape(c, rrect_path(-80 - g, -285 * hh - g * 0.3, 160 + 2 * g, 150 * hh + g, 40), col, w=6)
    for yy in (-230, -180):
        c.drawLine(-80, yy * hh, 80, yy * hh, stroke(0x0B4F8A, 5))
    shape(c, rrect_path(-95, -300 * hh, 190, 55, 26), 0xE03131, w=6)
    shape(c, rrect_path(30, -270 * hh, 46, 130, 18), 0xE03131, w=6)
    shape(c, poly_path([(-112, -470 * hh), (-100, -555 * hh), (0, -600 * hh), (100, -555 * hh), (112, -470 * hh)],
                       smooth=True), 0xE03131, w=6)
    shape(c, rrect_path(-118, -490 * hh, 236, 46, 20), 0xFFFFFF, w=6)
    circle(c, 0, -610 * hh, 30, 0xFFFFFF, w=6)
    c.restore()


# ------------------------------------------------------------------ pimples
def _pim(c, px, py, r, glow=0.0):
    if glow > 0.01:
        c.drawCircle(px, py, r * 1.9, fill(0xFFE066, int(140 * glow)))
    c.drawCircle(px, py, r, fill(0xE03131))
    c.drawCircle(px, py, r, stroke(0xA61E4D, max(3, r * 0.12)))
    c.drawCircle(px - r * 0.2, py - r * 0.3, r * 0.42, fill(0xFFF9DB))


def espinhas(c, x, y, s=1.0, hh=1.0, n=0.0, nariz=0.0, testa=0.0, glow=0.0):
    """Pimples on the face of a person standing at (x, y): n small ones, a nose one of size nariz (0..1)
    and a forehead one of size testa (0..1, 1 is the size of the whole head)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rnd = random.Random(11)
    for i in range(int(min(n, 40))):
        _pim(c, rnd.uniform(-95, 95), -hh * rnd.uniform(320, 470), rnd.uniform(9, 15))
    if nariz > 0.01:
        _pim(c, 0, -365 * hh, 10 + 45 * nariz, glow)
    if testa > 0.01:
        _pim(c, 0, -470 * hh - 40 * testa, 14 + 100 * testa, glow)
    c.restore()


def camera_foto(c, x, y, s=1.0, flash=0.0, flip=1):
    """A photo camera on a tripod standing on (x, y), lens toward flip; flash 0..1 fires it."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    for dx in (-70, 0, 70):
        c.drawLine(0, -380, dx, 0, stroke(INK, 14))
        c.drawLine(0, -380, dx, 0, stroke(0x868E96, 8))
    shape(c, rrect_path(-90, -500, 180, 120, 18), 0x343A40, w=6)
    shape(c, rrect_path(-60, -530, 60, 36, 8), 0x343A40, w=5)
    circle(c, 60, -440, 44, 0x495057, w=6)
    circle(c, 60, -440, 24, 0x74C0FC, w=4)
    if flash > 0.01:
        c.drawCircle(60, -440, 160 * flash, fill(0xFFFFFF, int(230 * flash)))
    c.restore()


def quadro_foto(c, x, y, s=1.0, a=1.0, aviso=1.0):
    """The school photo on a hallway wall: a big frame whose picture is one giant pimple, and a warning."""
    if x < -2000 or a < 0.02:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-180, -220, 360, 300, 12), 0xB08968, w=7)
    shape(c, rrect_path(-150, -190, 300, 240, 6), 0xD0EBFF, w=4)
    shape(c, rrect_path(-60, -40, 120, 90, 10), 0x1B2A4A, w=4)
    _pim(c, 0, -110, 85)
    if aviso > 0.5:
        shape(c, rrect_path(-170, 100, 340, 70, 10), 0xFFF3BF, w=5)
        text(c, "NÃO MINTA", 0, 150, 44, 0xE03131, name=FONT)
    c.restore()


# ------------------------------------------------------------------ robbery
def mascara(c, x, y, s=1.0, hh=1.0):
    """A black robber's eye mask on a person standing at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    yy = -395 * hh
    shape(c, rrect_path(-115, yy - 34, 230, 68, 30), 0x212529, w=5)
    for dx in (-42, 42):
        c.drawOval(skia.Rect.MakeLTRB(dx - 22, yy - 14, dx + 22, yy + 14), fill(0xFFFFFF))
        c.drawCircle(dx, yy, 8, fill(INK))
    c.restore()


def saco(c, x, y, s=1.0):
    """A paper bag full of sweet bread, standing on (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx, col in ((-40, 0xE8A54B), (10, 0xF1C27D), (50, 0xE8A54B)):
        shape(c, rrect_path(dx - 34, -250, 68, 110, 34), col, w=5)
    shape(c, poly_path([(-110, 0), (-95, -190), (95, -190), (110, 0)]), 0xD9A066, w=6)
    text(c, "PÃO", 0, -70, 50, 0x5C3D2E, name=FONT)
    c.restore()


def saco_mao(c, x, y):
    """The bread bag held in the hand."""
    c.save()
    c.translate(x, y + 120)
    c.scale(0.6, 0.6)
    saco(c, 0, 0)
    c.restore()


# ------------------------------------------------------------------ phones
def _phone(c, w, h, glow=1.0):
    shape(c, rrect_path(-w / 2, -h / 2, w, h, w * 0.16), 0x2E3240, w=6)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 + 10, -h / 2 + 14, w / 2 - 10, h / 2 - 14), 10, 10),
                fill(0xE8F6FF))
    cols = (0xFF6B6B, 0x51CF66, 0x339AF0, 0xFCC419, 0xCC5DE8, 0xFF922B)
    bw = (w - 44) / 3
    for i in range(6):
        cx = -w / 2 + 16 + (i % 3) * (bw + 6)
        cy = -h / 2 + 26 + (i // 3) * (bw + 10)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx, cy, cx + bw, cy + bw), 8, 8), fill(cols[i]))
    if glow > 0.01:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 - 20, -h / 2 - 20, w / 2 + 20, h / 2 + 20), 30,
                                          30), stroke(0x74C0FC, 10, a=int(120 * glow)))


def tela(c, x, y, s=1.0, hh=1.0, glow=1.0, rot=0.0):
    """A phone stuck over the face of a person standing at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y - 390 * hh * s)
    c.scale(s, s)
    c.rotate(rot)
    _phone(c, 210, 300, glow)
    c.restore()


def celu(c, x, y, s=1.0, rot=0.0, kind=0.0):
    """A loose phone (kind 0) or TV remote (kind 1) centred at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(rot)
    if kind > 0.5:
        shape(c, rrect_path(-26, -80, 52, 160, 18), 0x343A40, w=5)
        c.drawCircle(0, -52, 12, fill(0xE03131))
        for i in range(6):
            c.drawCircle(-11 + 22 * (i % 2), -15 + 25 * (i // 2), 7, fill(0xCED4DA))
    else:
        _phone(c, 70, 120, 0.0)
    c.restore()


def celu_mao(c, x, y):
    """A second phone, held in the other hand."""
    c.save()
    c.translate(x, y - 40)
    c.rotate(12)
    _phone(c, 60, 104, 0.0)
    c.restore()


def controle_mao(c, x, y):
    """A TV remote held in the hand."""
    celu(c, x, y - 40, kind=1.0, rot=-10)


# ------------------------------------------------------------------ park
def pipa(c, x, y, s=1.0, ph=0.0, hx=-3000.0, hy=0.0):
    """A kite centred at (x, y) swaying with ph; its string runs to the hand at (hx, hy)."""
    if x < -2000:
        return
    sw = 25 * math.sin(ph * 2.5)
    kx = x + sw
    if hx > -2000:
        p = skia.Path()
        p.moveTo(hx, hy)
        p.quadTo((hx + kx) / 2, max(hy, y) + 80, kx, y + 120 * s)
        c.drawPath(p, stroke(0xFFFFFF, 4))
    c.save()
    c.translate(kx, y)
    c.scale(s, s)
    c.rotate(sw * 0.4)
    shape(c, poly_path([(0, -130), (95, 0), (0, 120), (-95, 0)]), 0xF03E3E, w=6)
    c.drawLine(0, -130, 0, 120, stroke(INK, 5))
    c.drawLine(-95, 0, 95, 0, stroke(INK, 5))
    shape(c, poly_path([(0, -130), (95, 0), (0, 0)]), 0xFCC419, w=5)
    shape(c, poly_path([(0, 120), (-95, 0), (0, 0)]), 0xFCC419, w=5)
    for i in range(4):
        yy = 150 + 50 * i
        xx = 18 * math.sin(ph * 5 + i)
        c.drawLine(0 if i == 0 else 18 * math.sin(ph * 5 + i - 1), yy - 50, xx, yy, stroke(INK, 4))
        shape(c, poly_path([(xx - 16, yy), (xx, yy - 14), (xx + 16, yy), (xx, yy + 14)]), 0x339AF0, w=4)
    c.restore()


def lago(c, x, y, s=1.0, w=900.0, ph=0.0):
    """Lake water whose surface is at (x, y), w wide; anything drawn behind it below the surface is under water."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-w / 2, 0)
    p.cubicTo(-w / 2, -60, w / 2, -60, w / 2, 0)
    p.lineTo(w / 2, 700)
    p.lineTo(-w / 2, 700)
    p.close()
    c.drawPath(p, fill(0x339AF0, 235))
    c.drawPath(p, stroke(0x1864AB, 8))
    for i in range(5):
        xx = -w / 2 + 90 + (w - 180) * i / 4 + 20 * math.sin(ph * 3 + i)
        c.drawLine(xx - 40, -20 + 50 * (i % 2), xx + 40, -20 + 50 * (i % 2), stroke(0xD0EBFF, 8, a=200))
    c.restore()


def cinema(c):
    """A dark cinema: the lit screen high up and rows of red seats behind the floor line."""
    from . import scenes as S
    S._vgrad(c, S.X0, 0, S.X1, S.FLOOR, 0x2B1B3D, 0x1A1026)
    shape(c, rrect_path(-200, 150, 1480, 620, 20), 0xE7F5FF, w=10)
    c.drawRect(skia.Rect.MakeLTRB(-200, 150, 1280, 770), fill(0xFFF3BF, 90))
    for x in (-260, 1340):
        shape(c, rrect_path(x - 90, 120, 180, 760, 30), 0xC92A2A, w=8)
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 1920, 0x5F1E2E, 0x3B1220)
    for row, (yy, sc) in enumerate(((1000, 0.85), (1180, 1.0))):
        for i in range(-3, 11):
            x = -120 + i * 170 * sc + (85 if row else 0)
            shape(c, rrect_path(x, yy, 140 * sc, 200 * sc, 40), 0xE03131, w=7)


def _register():
    from . import scenes as S
    S.SCENES.update(cinema=cinema)


_register()
