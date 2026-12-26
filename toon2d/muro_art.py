"""Art for 'O muro dos cornos': the giant dividing wall with its gate and signs, and horns on heads.
Looks: c1-c4 (horned crowd), beto_chif (Beto with little horns)."""
import copy

import skia

from .gfx import INK, shape, rrect_path, poly_path, fill, stroke, text

FONT = "Montserrat-900.ttf"
BONE = 0xF1E3C6


def _horns(c, look, p, fx, y, R):
    k = getattr(look, "horn", 1.0)
    for s in (-1, 1):
        bx, by = fx + s * R * 0.42, y - R * 0.78
        shape(c, poly_path([(bx - s * 18 * k, by + 8), (bx + s * 16 * k, by + 6), (bx + s * 40 * k, by - 70 * k),
                            (bx + s * 6 * k, by - 40 * k)]), BONE, w=5)


def horned(base, k=1.0):
    lk = copy.copy(base)
    lk.fx = dict(base.fx or {})
    lk.fx["head"] = _horns
    lk.horn = k
    return lk


def looks(L):
    for i, b in enumerate(("e1", "e2", "e4", "e6")):
        L["c%d" % (i + 1)] = horned(L[b], 1.2)
    L["beto_chif"] = horned(L["beto"], 0.9)
    return L


def muro(c, x, y, s=1.0, open=0.0, h=860.0):
    """Tall brick wall seen end-on as a divider at x; the gate (bottom 380) slides up with open 0..1.
    Signs on top: CORNOS on the left, NÃO CORNOS on the right."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    W = 240
    shape(c, rrect_path(-W / 2, -h, W, h, 6), 0xB5523B, w=7)
    for row in range(int(h / 50)):
        yy = -h + row * 50
        c.drawLine(-W / 2, yy, W / 2, yy, stroke(0x7A2E1F, 3))
        off = 0 if row % 2 else W / 4
        for bx in (-W / 4 + off, W / 4 + off):
            if -W / 2 < bx < W / 2:
                c.drawLine(bx, yy, bx, yy + 50, stroke(0x7A2E1F, 3))
    gh = 380
    c.drawRect(skia.Rect.MakeLTRB(-W / 2 + 6, -gh, W / 2 - 6, 0), fill(0x1A1A1A))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-W / 2 - 10, -h, W / 2 + 10, 0))
    shape(c, rrect_path(-W / 2 + 6, -gh - open * gh, W - 12, gh, 4), 0x495057, w=6)
    for k in range(4):
        gx = -W / 2 + 30 + k * (W - 60) / 3
        c.drawLine(gx, -gh - open * gh + 10, gx, -open * gh - 10, stroke(INK, 5))
    c.restore()
    for sx, txt, col in ((-230, "CORNOS", 0xE03131), (230, "NÃO CORNOS", 0x2F9E44)):
        shape(c, rrect_path(sx - 170, -h - 120, 340, 90, 18), 0xFFFFFF, w=6)
        text(c, txt, sx, -h - 58, 44 if len(txt) < 8 else 38, col, name=FONT)
    c.restore()


def barra(c, x, y, s=1.0, v=100.0, a=1.0):
    """A life bar over a head: v 0..100 (green, yellow, red) with the percentage."""
    if x < -2000 or a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    col = 0x40C057 if v > 55 else 0xFAB005 if v > 20 else 0xFA5252
    shape(c, rrect_path(-130, -26, 260, 52, 18), 0x343A40, w=6)
    if v > 0.5:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-122, -18, -122 + 244 * min(v, 100) / 100, 18), 12, 12),
                    fill(col))
    text(c, "%d%%" % round(v), 0, 13, 36, 0xFFFFFF, name=FONT, outline=3, ink=INK)
    c.restore()


def ursinho(c, x, y):
    """A teddy bear held in the hand."""
    c.save()
    c.translate(x, y - 40)
    for ex in (-38, 38):
        shape(c, rrect_path(ex - 20, -110, 40, 40, 20), 0xB07A4A, w=5)
    shape(c, rrect_path(-55, -20, 110, 110, 50), 0xB07A4A, w=5)
    shape(c, rrect_path(-50, -100, 100, 90, 45), 0xB07A4A, w=5)
    shape(c, rrect_path(-20, -55, 40, 28, 14), 0xE9C9A8, w=4)
    for ex in (-20, 20):
        c.drawCircle(ex, -70, 6, fill(INK))
    c.restore()


def _flame(c, x, y, w, h, col):
    p = skia.Path()
    p.moveTo(x, y - h)
    p.cubicTo(x + w * 0.2, y - h * 0.6, x + w * 0.6, y - h * 0.45, x + w * 0.5, y - h * 0.15)
    p.cubicTo(x + w * 0.45, y + h * 0.05, x - w * 0.45, y + h * 0.05, x - w * 0.5, y - h * 0.15)
    p.cubicTo(x - w * 0.6, y - h * 0.45, x - w * 0.2, y - h * 0.6, x, y - h)
    shape(c, p, col, w=5)


def chama(c, x, y, s=1.0, ph=0.0):
    """A cartoon flame (red, orange, yellow) standing on (x, y); ph flickers it."""
    if x < -2000 or s <= 0.01:
        return
    import math
    k = 1.0 + 0.12 * math.sin(ph * 6.283)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    _flame(c, 0, 0, 110, 190 * k, 0xFA5252)
    _flame(c, 0, -5, 75, 130 * (2.0 - k), 0xFD7E14)
    _flame(c, 0, -8, 40, 70 * k, 0xFFD43B)
    c.restore()
