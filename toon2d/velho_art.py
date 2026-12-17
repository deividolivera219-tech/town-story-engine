"""Art for 'Beto ficou velho de tanto mentir!': Beto at five ages (kid -> young man with stubble -> bearded adult ->
grey 'senhor' -> 90-year-old with a long white beard and a cane), a messy bedroom floor and a retirement
certificate."""
import copy

import skia

from .gfx import INK, shape, rrect_path, ellipse_path, circle, fill, stroke, text


# --------------------------------------------------------------------------- face hooks
def _stubble(c, x, y, R, col):
    for k in range(-5, 6):
        for j in range(2):
            c.drawCircle(x + k * R * 0.14, y + R * (0.62 + 0.12 * j) - abs(k) * R * 0.04, 3.5, fill(col))


def _beard(c, x, y, R, col, long_=1.0):
    p = skia.Path()
    p.moveTo(x - R * 0.93, y + R * 0.05)
    p.cubicTo(x - R * 0.9, y + R * (1.0 + 0.5 * long_), x + R * 0.9, y + R * (1.0 + 0.5 * long_), x + R * 0.93,
              y + R * 0.05)
    p.cubicTo(x + R * 0.6, y + R * 0.8, x - R * 0.6, y + R * 0.8, x - R * 0.93, y + R * 0.05)
    p.close()
    shape(c, p, col, w=5)


def _wrinkles(c, x, y, R, n=2):
    col = stroke(0x8A5A3C, 4)
    for k in range(n):                                                  # forehead
        yy = y - R * (0.55 + 0.12 * k)
        pth = skia.Path()
        pth.moveTo(x - R * 0.4, yy)
        pth.quadTo(x, yy - 10, x + R * 0.4, yy)
        c.drawPath(pth, col)
    for s in (-1, 1):                                                   # crow's feet
        for a in (-1, 0, 1):
            c.drawLine(x + s * R * 0.72, y - 4 + a * 10, x + s * R * 0.86, y - 4 + a * 16, col)


def _tufts(c, x, y, R, col):
    for s in (-1, 1):
        shape(c, ellipse_path(x + s * R * 0.9, y - R * 0.3, R * 0.25, R * 0.32), col, w=5)


def age_f(stage):
    """1 stubble, 2 brown beard, 3 grey beard + wrinkles, 4 long white beard + tufts + wrinkles."""
    def fn(c, look, p, x, y, R):
        if p.get("back"):
            return
        if stage == 1:
            _stubble(c, x, y, R, 0x5A3A22)
        if stage >= 3:
            _wrinkles(c, x, y, R, 2 if stage == 3 else 3)
        if stage == 4:
            _tufts(c, x, y, R, 0xF1F3F5)
        if stage >= 2:
            col = {2: 0x5A3A22, 3: 0x9AA0A6, 4: 0xF1F3F5}[stage]
            _beard(c, x, y, R, col, {2: 0.4, 3: 0.7, 4: 1.6}[stage])
    return fn


def looks(L):
    b = L["beto"]
    stages = [("beto_20", 1, 1.12, 1.05, b.hair, b.hair_style, ()),
              ("beto_30", 2, 1.2, 1.12, b.hair, b.hair_style, ()),
              ("beto_50", 3, 1.18, 1.18, 0x9AA0A6, "short", ("glasses",)),
              ("beto_90", 4, 1.05, 1.1, 0xF1F3F5, "bald", ("glasses",))]
    for name, st, h, wd, hair, style, ex in stages:
        v = copy.copy(b)
        v.height, v.width, v.hair, v.hair_style = h, wd, hair, style
        v.extras = set(b.extras) | set(ex)
        v.fx = dict(b.fx, head=age_f(st))
        L[name] = v
    return L


# --------------------------------------------------------------------------- props / held things
def bagunca(c, x, y, s=1.0):
    """Messy bedroom floor: clothes, a sock, a pizza box, a ball."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-260, -60, 170, 60, 14), 0xE2453C, w=5)           # shirt pile
    shape(c, rrect_path(-230, -100, 120, 50, 14), 0x4DABF7, w=5)
    shape(c, rrect_path(-40, -30, 160, 30, 6), 0xE9B872, w=5)             # pizza box
    shape(c, rrect_path(-30, -52, 140, 22, 6), 0xF2D49B, w=4)
    shape(c, rrect_path(150, -26, 90, 26, 12), 0xFFFFFF, w=5)             # sock
    circle(c, 300, -44, 44, 0xFFA94D, w=5)                                # ball
    c.drawLine(256, -44, 344, -44, stroke(INK, 4))
    c.restore()


def certificado(c, x, y):
    shape(c, rrect_path(x - 80, y - 150, 160, 120, 8), 0xFFF8E1, w=5)
    text(c, "APOSEN-", x, y - 112, 24, 0x2B2B2B)
    text(c, "TADO", x, y - 84, 24, 0x2B2B2B)
    circle(c, x + 44, y - 50, 16, 0xE2453C, w=3)


def bengala(c, x, y):
    c.drawLine(x, y, x + 10, y + 330, stroke(0x6B3F24, 14))
    c.drawArc(skia.Rect.MakeLTRB(x - 40, y - 30, x + 10, y + 20), 180, 180, False, stroke(0x6B3F24, 14))
