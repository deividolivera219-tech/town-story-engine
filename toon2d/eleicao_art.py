"""Art for the 'Eleição' series: ballot box, mayor's chair, doghouse, ice cream (held and melted), broccoli (with a
ban sign), pen, complaint letters, the law card and the petition counter. Original art."""
import math

import skia

from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text, font

FONT = "Montserrat-900.ttf"


def urna(c, x, y, s=1.0, ph=0.0):
    """Ballot box on a little stand, feet at y; a vote sticks out of the slot."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-120, -260, 240, 260, 8), 0x868E96, w=6)
    shape(c, rrect_path(-200, -600, 400, 340, 16), 0xFFFFFF, w=8, k=0.06)
    c.drawRect(skia.Rect.MakeLTRB(-200, -470, 200, -400), fill(0x1C7ED6))
    text(c, "URNA", 0, -414, 60, 0xFFFFFF, name=FONT)
    c.drawRect(skia.Rect.MakeLTRB(-90, -600, 90, -585), fill(INK))
    bob = 12 * math.sin(ph * 5)
    shape(c, rrect_path(-50, -690 + bob, 100, 100, 4), 0xFFF9DB, w=5)
    c.drawLine(-25, -660 + bob, 25, -630 + bob, stroke(0x2F9E44, 9))
    c.drawLine(-25, -630 + bob, 25, -660 + bob, stroke(0x2F9E44, 9))
    c.restore()


def cadeira(c, x, y, s=1.0):
    """The mayor's big red velvet chair with gold trim, feet at y."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-230, -1050), (0, -1160), (230, -1050), (230, -380), (-230, -380)]), 0xE8B931, w=8)
    shape(c, poly_path([(-180, -1010), (0, -1100), (180, -1010), (180, -400), (-180, -400)]), 0xC92A2A, w=6)
    circle(c, 0, -1100, 34, 0xFFD43B, w=6)
    shape(c, rrect_path(-280, -420, 560, 120, 30), 0xC92A2A, w=8)
    for sx in (-250, 210):
        shape(c, rrect_path(sx, -300, 40, 300, 8), 0xE8B931, w=6)
    c.restore()


def casinha(c, x, y, s=1.0):
    """A big red doghouse with a dark door and a 'REX' sign, feet at y."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-330, -520, 660, 520, 6), 0xE03131, w=8, k=0.12)
    shape(c, poly_path([(-400, -500), (0, -820), (400, -500)]), 0x8B5A3C, w=8)
    shape(c, poly_path([(-190, 0), (-190, -260), (0, -380), (190, -260), (190, 0)]), 0x2B1D12, w=7)
    shape(c, rrect_path(-110, -640, 220, 80, 10), 0xFFF3BF, w=6)
    text(c, "REX", 0, -584, 52, INK, name=FONT)
    c.restore()


def sorvete(c, x, y):
    """Ice cream cone held in the hand."""
    c.save()
    c.translate(x, y)
    c.rotate(-10)
    shape(c, poly_path([(-38, -30), (38, -30), (0, 80)]), 0xE8A54B, w=5)
    circle(c, 0, -70, 46, 0xF783AC, w=5)
    circle(c, -6, -130, 38, 0xFFF3BF, w=5)
    circle(c, 4, -178, 14, 0xE03131, w=4)
    c.restore()


def poca(c, x, y, s=1.0, col=0xF783AC):
    """A melted ice cream puddle with the cone lying in it, centre at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-170, 0), (-120, -40), (-20, -30), (60, -55), (170, -10), (110, 30), (-60, 35)],
                       smooth=True), int(col), w=6)
    c.rotate(70)
    shape(c, poly_path([(-30, -20), (30, -20), (0, 70)]), 0xE8A54B, w=5)
    c.restore()


def brocolis(c, x, y, s=1.0, ban=0.0):
    """A broccoli (centre at (x, y)); ban 0..1 stamps a red 'no' circle over it."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-34, -20, 68, 150, 24), 0x8CE99A, w=6)
    for dx, dy, r in ((-70, -60, 62), (70, -60, 62), (0, -110, 72), (-30, -30, 50), (40, -20, 50)):
        circle(c, dx, dy, r, 0x2F9E44, w=6)
    if ban > 0.02:
        k = ban
        c.save()
        c.scale(k, k)
        c.drawCircle(0, -20, 190, stroke(0xE03131, 30))
        c.drawLine(-134, 114, 134, -154, stroke(0xE03131, 30))
        c.restore()
    c.restore()


def brocolis_mao(c, x, y):
    brocolis(c, x, y - 30, 0.45)


def caneta(c, x, y):
    """A pen held in the hand."""
    c.save()
    c.translate(x, y)
    c.rotate(35)
    shape(c, rrect_path(-12, -110, 24, 150, 10), 0x1C7ED6, w=5)
    shape(c, poly_path([(-12, 40), (12, 40), (0, 75)]), 0xFFF3BF, w=4)
    c.restore()


def peticao(c, x, y):
    """The petition sheet on a clipboard, held in the hand."""
    c.save()
    c.translate(x, y - 40)
    c.rotate(-6)
    shape(c, rrect_path(-85, -110, 170, 220, 10), 0x8B5A3C, w=5)
    c.drawRect(skia.Rect.MakeLTRB(-70, -90, 70, 100), fill(0xFFFFFF))
    for k in range(6):
        c.drawLine(-55, -60 + k * 28, 50 - (k % 3) * 15, -60 + k * 28, stroke(0x495057, 4))
    c.restore()


def cartas(c, x, y, s=1.0):
    """A pile of complaint letters, feet at y."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(9):
        dx = ((k * 73) % 300) - 150
        dy = -40 - (k // 3) * 60
        c.save()
        c.translate(dx, dy)
        c.rotate((k * 37) % 30 - 15)
        shape(c, rrect_path(-90, -55, 180, 110, 6), 0xFFFFFF, w=5)
        c.drawLine(-90, -55, 0, 5, stroke(INK, 4))
        c.drawLine(90, -55, 0, 5, stroke(INK, 4))
        c.restore()
    shape(c, rrect_path(-170, -290, 340, 70, 14), 0xE03131, w=5)
    text(c, "RECLAMAÇÕES", 0, -240, 40, 0xFFFFFF, name=FONT)
    c.restore()


def lei_f(t0, title, body, y=720):
    """Overlay: an official law card that pops in at t0; the body text types itself in over ~1.6 s."""
    def fn(c, t):
        u = min(1.0, max(0.0, (t - t0) / 0.3))
        k = (1 - (1 - u) ** 3) * (1.05 if u < 1 else 1.0)
        n = int(len(body) * min(1.0, max(0.0, (t - t0 - 0.2) / 1.6)))
        c.save()
        c.translate(540, y)
        c.scale(k, k)
        shape(c, rrect_path(-430, -300, 860, 600, 24), 0xFFF9DB, w=8, k=0.04)
        c.drawRect(skia.Rect.MakeLTRB(-430, -300, 430, -190), fill(0x1C3D6E))
        text(c, title, 0, -222, 64, 0xFFD43B, name=FONT)
        f = font(56, FONT)
        words, lines, cur = body[:n].split(" "), [], ""
        for w_ in words:
            if cur and f.measureText(cur + " " + w_) > 760:
                lines.append(cur)
                cur = w_
            else:
                cur = (cur + " " + w_).strip()
        lines.append(cur)
        for i, ln in enumerate(lines[:5]):
            text(c, ln, 0, -100 + i * 80, 56, INK, name=FONT)
        circle(c, 330, 220, 56, 0xE03131, w=6)
        text(c, "OK", 330, 240, 44, 0xFFFFFF, name=FONT)
        c.restore()
    return fn


def contador_f(t0, t1, n0, n1, total=1000, y=520, until=None):
    """Overlay: petition counter 'n / 1000' with a bar, counting from n0 at t0 to n1 at t1."""
    def fn(c, t):
        u = min(1.0, max(0.0, (t - t0) / max(0.01, t1 - t0)))
        n = int(round(n0 + (n1 - n0) * (1 - (1 - u) ** 2)))
        pop = min(1.0, max(0.0, (t - t0) / 0.25))
        c.save()
        c.translate(540, y)
        c.scale(pop, pop)
        shape(c, rrect_path(-440, -170, 880, 330, 40), 0xFFFFFF, w=8)
        text(c, "ASSINATURAS", 0, -95, 52, 0x495057, name=FONT)
        col = 0x2F9E44 if n >= total else 0xE03131
        text(c, "%d / %d" % (n, total), 0, 40, 120, col, name=FONT)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-380, 80, 380, 120), 20, 20), fill(0xDEE2E6))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-380, 80, -380 + 760 * n / total, 120), 20, 20),
                    fill(col))
        c.restore()
    return fn
