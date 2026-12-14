"""Illustrated backgrounds (drawn once into a vector Picture, replayed under the camera) and props.

World: the frame at zoom 1 is x 0..1080, y 0..1920. Floors/ground are at y = FLOOR. Scenes are drawn wider
(x -500..1580) so the camera can pan and zoom out a little.
"""
import math
import random
import skia
from .gfx import (INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, shade, col, grad, circle, capsule,
                  text, LW)

FLOOR = 1450
X0, X1 = -600, 1680


def _rect(c, l, t, r, b, color, w=0, k=0.0, a=255):
    p = skia.Path()
    p.addRect(skia.Rect.MakeLTRB(l, t, r, b))
    shape(c, p, color, w, k, a=a)


def _vgrad(c, l, t, r, b, top, bot):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, t), skia.Point(0, b)], [col(top), col(bot)]))
    c.drawRect(skia.Rect.MakeLTRB(l, t, r, b), p)


def _cloud(c, x, y, s):
    b = skia.OpBuilder()
    for dx, dy, r in ((-60, 10, 45), (0, -15, 60), (65, 5, 48), (20, 25, 45), (-25, 28, 40)):
        q = skia.Path()
        q.addCircle(x + dx * s, y + dy * s, r * s)
        b.add(q, skia.PathOp.kUnion_PathOp)
    merged = b.resolve()
    shape(c, merged, 0xFFFFFF, w=5, k=0.04)


def _window(c, x, y, w, h, glass=0xBFE6F5, frame=0xFFFFFF, curtain=None, night=False):
    shape(c, rrect_path(x - 8, y - 8, w + 16, h + 16, 6), frame, w=5, k=0.03)
    shape(c, rrect_path(x, y, w, h, 4), glass if not night else 0xFFD56B, w=4, k=0.12)
    c.drawLine(x + w / 2, y, x + w / 2, y + h, stroke(frame, 8))
    c.drawLine(x, y + h / 2, x + w, y + h / 2, stroke(frame, 8))
    c.drawLine(x + w * 0.15, y + h * 0.12, x + w * 0.35, y + h * 0.05, stroke(0xFFFFFF, 6, 160))
    if curtain:
        for s in (0, 1):
            cx = x + (8 if s == 0 else w - 38)
            shape(c, poly_path([(cx, y), (cx + 30, y), (cx + 30 - 12 * (1 - 2 * s), y + h), (cx + 6 * (1 - 2 * s), y + h)]),
                  curtain, w=4)


def _bush(c, x, y, s, color=0x5DAE54):
    b = skia.OpBuilder()
    for dx, dy, r in ((-50, 0, 42), (0, -22, 52), (50, 0, 42), (0, 10, 45)):
        q = skia.Path()
        q.addCircle(x + dx * s, y + dy * s, r * s)
        b.add(q, skia.PathOp.kUnion_PathOp)
    shape(c, b.resolve(), color, w=5, k=0.14)


def _tree(c, x, y, s=1.0, color=0x63B35B):
    shape(c, rrect_path(x - 22 * s, y - 230 * s, 44 * s, 232 * s, 12 * s), 0x8B5A3C, w=6)
    b = skia.OpBuilder()
    for dx, dy, r in ((-70, -260, 80), (60, -270, 85), (0, -350, 95), (-20, -230, 70), (40, -210, 60)):
        q = skia.Path()
        q.addCircle(x + dx * s, y + dy * s, r * s)
        b.add(q, skia.PathOp.kUnion_PathOp)
    shape(c, b.resolve(), color, w=6, k=0.15)


def _lamp(c, x, y, h=420, on=False):
    shape(c, rrect_path(x - 9, y - h, 18, h, 8), 0x4A4A58, w=5)
    shape(c, rrect_path(x - 34, y - h - 50, 68, 56, 14), 0x4A4A58, w=5)
    shape(c, rrect_path(x - 24, y - h - 40, 48, 36, 10), 0xFFE9A3 if on else 0xF4F0D8, w=4)


def _house(c, x, y, w, h, wall, roof, door=0x8B5A3C):
    shape(c, rrect_path(x, y - h, w, h, 6), wall, w=6, k=0.06)
    rp = poly_path([(x - 40, y - h + 4), (x + w / 2, y - h - w * 0.42), (x + w + 40, y - h + 4)])
    shape(c, rp, roof, w=6, k=0.12)
    for k in range(5):                                   # roof tile lines
        yy = y - h - w * 0.42 * (1 - (k + 1) / 6)
        half = (w / 2 + 40) * (k + 1) / 6
        c.drawLine(x + w / 2 - half, yy, x + w / 2 + half, yy, stroke(shade(roof, -0.25), 4))
    shape(c, rrect_path(x + w * 0.38, y - 230, w * 0.24, 230, 8), door, w=6)
    c.drawCircle(x + w * 0.57, y - 115, 7, fill(0xF2C94C))
    _window(c, x + w * 0.08, y - h + 70, w * 0.22, 140, curtain=0xFF8FA3)
    _window(c, x + w * 0.70, y - h + 70, w * 0.22, 140, curtain=0xFF8FA3)


# ============================================================================ GYM (empty, dusty)
def gym(c):
    _vgrad(c, X0, -400, X1, FLOOR, 0xB9C6D3, 0xD5DEE6)
    _rect(c, X0, 1180, X1, FLOOR, 0x8FA2B5, w=0)
    c.drawLine(X0, 1180, X1, 1180, stroke(INK, 6))
    # floor
    _vgrad(c, X0, FLOOR, X1, 2400, 0x545B69, 0x3B414D)
    for k in range(-8, 16):
        c.drawLine(k * 130, FLOOR, k * 230 - 900, 2400, stroke(0x2E333D, 4))
    for yy in (1540, 1660, 1820, 2020):
        c.drawLine(X0, yy, X1, yy, stroke(0x2E333D, 4))
    c.drawLine(X0, FLOOR, X1, FLOOR, stroke(INK, 7))
    # banner
    shape(c, rrect_path(170, 250, 740, 150, 18), 0xE2453C, w=7, k=0.12)
    text(c, "ACADEMIA", 540, 360, 108, 0xFFFFFF, outline=10)
    # mirror wall
    shape(c, rrect_path(80, 470, 920, 640, 10), 0x7A8899, w=7)
    shape(c, rrect_path(100, 490, 880, 600, 6), 0xCFE9F3, w=4, k=0.15)
    for k in range(4):
        x = 180 + k * 230
        c.drawLine(x, 1080, x + 160, 510, stroke(0xFFFFFF, 18, 110))
    # cobwebs in the mirror corners + ceiling
    for (cx, cy, sx, sy) in ((100, 490, 1, 1), (980, 490, -1, 1), (X0 + 380, -100, 1, 1), (1300, -100, -1, 1)):
        for a in range(0, 91, 18):
            r = math.radians(a)
            c.drawLine(cx, cy, cx + sx * math.cos(r) * 170, cy + sy * math.sin(r) * 170, stroke(0xF4F4F4, 3, 220))
        for rr in (50, 95, 140):
            pth = skia.Path()
            pts = [(cx + sx * math.cos(math.radians(a)) * rr, cy + sy * math.sin(math.radians(a)) * rr)
                   for a in range(0, 91, 18)]
            pth.moveTo(*pts[0])
            for p0, p1 in zip(pts, pts[1:]):
                mx, my = (p0[0] + p1[0]) / 2 - sx * 8, (p0[1] + p1[1]) / 2 - sy * 8
                pth.quadTo(mx, my, *p1)
            c.drawPath(pth, stroke(0xF4F4F4, 3, 220))
    # dumbbell rack (right)
    shape(c, rrect_path(1060, 1180, 420, 40, 8), 0x5B5F6B, w=6)
    shape(c, rrect_path(1060, 1330, 420, 40, 8), 0x5B5F6B, w=6)
    for leg in (1075, 1445):
        shape(c, rrect_path(leg, 1180, 22, 270, 6), 0x40444F, w=5)
    for row, yy in enumerate((1160, 1310)):
        for k in range(4):
            dumbbell(c, 1110 + k * 95, yy, 0.55 + 0.1 * row, [0xE2453C, 0x3C8FE2, 0xF2C94C, 0x4CB050][k])
    # bench + barbell (left)
    shape(c, rrect_path(-420, 1300, 360, 50, 20), 0xC0392B, w=6, k=0.12)
    for leg in (-390, -110):
        shape(c, rrect_path(leg, 1345, 26, 105, 6), 0x40444F, w=5)
    for post in (-440, -60):
        shape(c, rrect_path(post, 1120, 22, 330, 6), 0x40444F, w=5)
    shape(c, rrect_path(-520, 1100, 560, 18, 8), 0x9AA0AA, w=5)
    for px in (-500, -480, 0, 20):
        shape(c, rrect_path(px, 1030, 26, 158, 8), 0x2E3240, w=5)
    # dust bunnies + a lonely plate on the floor
    for (x, y, r) in ((280, 1530, 22), (760, 1600, 28), (980, 1500, 18), (-150, 1580, 24)):
        circle(c, x, y, r, 0xB9BBC2, w=4, k=0.1)
    # posters
    shape(c, rrect_path(1090, 520, 260, 340, 10), 0xFFF3D6, w=6)
    text(c, "FORÇA!", 1220, 600, 54, 0xE2453C)
    capsule(c, 1160, 760, 1240, 700, 60, 0xF2B48A)
    circle(c, 1205, 705, 40, 0xF2B48A)
    shape(c, rrect_path(-330, 520, 260, 340, 10), 0xFFF3D6, w=6)
    text(c, "SEM DOR", -200, 600, 44, 0x2E3240)
    text(c, "SEM", -200, 700, 64, 0xE2453C)
    text(c, "GANHO", -200, 780, 64, 0xE2453C)
    # ceiling lamps
    for x in (60, 540, 1020):
        c.drawLine(x, -400, x, 120, stroke(INK, 5))
        shape(c, poly_path([(x - 70, 200), (x - 30, 120), (x + 30, 120), (x + 70, 200)]), 0x3F4652, w=6)
        c.drawOval(skia.Rect.MakeLTRB(x - 50, 190, x + 50, 212), fill(0xFFF1B5))


def dumbbell(c, x, y, s=1.0, color=0xE2453C):
    shape(c, rrect_path(x - 40 * s, y - 7 * s, 80 * s, 14 * s, 6 * s), 0x9AA0AA, w=4)
    for d in (-1, 1):
        shape(c, rrect_path(x + d * 40 * s - 14 * s, y - 30 * s, 28 * s, 60 * s, 10 * s), color, w=5, k=0.15)


# ============================================================================ STREET (sunny)
def street(c):
    _vgrad(c, X0, -600, X1, 1300, 0x7EC8F0, 0xD7F0FA)
    circle(c, 900, 200, 90, 0xFFE07A, w=6, k=0.12)
    for (x, y, s) in ((150, 230, 1.1), (620, 120, 0.8), (1350, 300, 1.0), (-350, 160, 0.9)):
        _cloud(c, x, y, s)
    # far hills
    for (x, r, colr) in ((-200, 500, 0xA6D89A), (500, 620, 0x93CD86), (1300, 520, 0xA6D89A)):
        c.drawCircle(x, 1350 + r * 0.35, r, fill(colr))
    _house(c, -560, 1300, 420, 380, 0xF6D6A8, 0xD9534F)
    _house(c, -60, 1300, 470, 460, 0xBFE0F0, 0xE07B39)
    _house(c, 520, 1300, 420, 360, 0xF7C6D0, 0x8E5AC8)
    _house(c, 1060, 1300, 460, 420, 0xD8F0C0, 0xD9534F)
    # picket fence
    for x in range(-600, 1700, 46):
        shape(c, poly_path([(x, 1300), (x, 1180), (x + 15, 1160), (x + 30, 1180), (x + 30, 1300)]), 0xFFFFFF, w=4,
              k=0.03)
    shape(c, rrect_path(-600, 1215, 2300, 18, 4), 0xFFFFFF, w=4, k=0)
    for x in (-420, 400, 950, 1500):
        _bush(c, x, 1300, 1.0)
    _tree(c, 300, 1320, 1.15)
    _tree(c, 1420, 1320, 1.0, 0x58A851)
    # sidewalk + curb + road
    _rect(c, X0, 1300, X1, 1560, 0xE4E1DA)
    for x in range(-600, 1700, 120):
        c.drawLine(x, 1300, x - 40, 1560, stroke(0xC9C5BC, 4))
    c.drawLine(X0, 1300, X1, 1300, stroke(INK, 6))
    _rect(c, X0, 1560, X1, 1600, 0xBDB8AE, w=0)
    c.drawLine(X0, 1560, X1, 1560, stroke(INK, 6))
    _vgrad(c, X0, 1600, X1, 2400, 0x5B5F6B, 0x484C57)
    c.drawLine(X0, 1600, X1, 1600, stroke(INK, 6))
    for x in range(-600, 1700, 260):
        shape(c, rrect_path(x, 1840, 150, 22, 8), 0xF5F1E6, w=0)
    _lamp(c, 60, 1330)
    _lamp(c, 1000, 1330)


# ============================================================================ BAKERY (inside)
def bakery(c):
    _vgrad(c, X0, -400, X1, FLOOR, 0xF6E6C8, 0xF0D9B0)
    # wall tiles lower half
    _rect(c, X0, 1000, X1, FLOOR, 0xFDFBF5)
    for x in range(-600, 1700, 60):
        c.drawLine(x, 1000, x, FLOOR, stroke(0xD9D4C8, 3))
    for y in range(1000, FLOOR, 60):
        c.drawLine(X0, y, X1, y, stroke(0xD9D4C8, 3))
    c.drawLine(X0, 1000, X1, 1000, stroke(INK, 6))
    # sign
    shape(c, rrect_path(230, 120, 620, 150, 20), 0x8B4A2B, w=7, k=0.12)
    text(c, "PADARIA", 540, 230, 104, 0xFFE3A3, outline=9)
    # shelves with bread
    for row, y in enumerate((470, 680, 890)):
        shape(c, rrect_path(-560, y, 900, 28, 6), 0xA66A3F, w=6)
        for k in range(7):
            x = -520 + k * 125
            if (k + row) % 3 == 0:
                bread_loaf(c, x + 40, y, 1.0)
            elif (k + row) % 3 == 1:
                croissant(c, x + 40, y - 4, 0.9)
            else:
                baguettes(c, x + 30, y, 0.9)
    _window(c, 420, 420, 320, 420, glass=0xBFE6F5, curtain=0xE86A7A)
    # awning stripes over window
    for k in range(8):
        shape(c, poly_path([(400 + k * 45, 390), (445 + k * 45, 390), (440 + k * 45, 440), (405 + k * 45, 440)]),
              0xE2453C if k % 2 == 0 else 0xFFFFFF, w=4)
    # hanging lamps
    for x in (-150, 540, 1230):
        c.drawLine(x, -400, x, 300, stroke(INK, 5))
        shape(c, poly_path([(x - 60, 360), (x - 25, 300), (x + 25, 300), (x + 60, 360)]), 0xF2C94C, w=6)
        c.drawOval(skia.Rect.MakeLTRB(x - 40, 350, x + 40, 370), fill(0xFFF8D0))
    # cake shelf right
    shape(c, rrect_path(1180, 820, 420, 26, 6), 0xA66A3F, w=6)
    cake(c, 1290, 820, 0.8)
    cake(c, 1470, 820, 0.7, top=0x7FD1C7)
    # floor (checker)
    _rect(c, X0, FLOOR, X1, 2400, 0xF5EEDF)
    for i in range(-12, 30):
        for j in range(0, 14):
            if (i + j) % 2 == 0:
                x, y = i * 100 - (j * 18), FLOOR + j * 80
                p = poly_path([(x, y), (x + 100, y), (x + 100 - 18, y + 80), (x - 18, y + 80)])
                c.drawPath(p, fill(0xC94A3C))
    c.drawLine(X0, FLOOR, X1, FLOOR, stroke(INK, 7))


def counter(c, x0=-560, x1=420, top=1180):
    """Front counter with a glass case of treats (a foreground layer)."""
    shape(c, rrect_path(x0, top, x1 - x0, FLOOR + 120 - top, 10), 0xB9774A, w=7, k=0.1)
    shape(c, rrect_path(x0 + 20, top - 210, x1 - x0 - 40, 200, 10), 0xDDF2F8, w=6, k=0.12, a=235)
    for k in range(int((x1 - x0 - 80) / 110)):
        donut(c, x0 + 90 + k * 110, top - 60, 0.8, [0xFF8FB1, 0x8B5A3C, 0xF2C94C][k % 3])
    shape(c, rrect_path(x0 - 10, top - 18, x1 - x0 + 20, 26, 8), 0xE9D6B6, w=6)
    c.drawLine(x0 + 60, top - 200, x0 + 120, top - 40, stroke(0xFFFFFF, 10, 140))


def bread_loaf(c, x, y, s):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 45 * s, y - 50 * s, x + 45 * s, y), 30 * s, 30 * s))
    shape(c, p, 0xD9944A, w=5, k=0.15)
    for k in (-1, 0, 1):
        c.drawLine(x + k * 22 * s - 8 * s, y - 40 * s, x + k * 22 * s + 8 * s, y - 20 * s, stroke(0xA8662B, 4))


def croissant(c, x, y, s):
    p = skia.Path()
    p.moveTo(x - 55 * s, y)
    p.cubicTo(x - 40 * s, y - 60 * s, x + 40 * s, y - 60 * s, x + 55 * s, y)
    p.cubicTo(x + 20 * s, y - 20 * s, x - 20 * s, y - 20 * s, x - 55 * s, y)
    p.close()
    shape(c, p, 0xE5A752, w=5, k=0.15)
    for k in (-1, 0, 1):
        c.drawLine(x + k * 24 * s, y - 38 * s, x + k * 20 * s, y - 16 * s, stroke(0xB97A30, 4))


def baguettes(c, x, y, s):
    for k in range(3):
        c.save()
        c.translate(x + k * 18 * s, y)
        c.rotate(-12 + k * 12)
        shape(c, rrect_path(-11 * s, -95 * s, 22 * s, 95 * s, 11 * s), 0xD9944A, w=4, k=0.15)
        c.restore()


def donut(c, x, y, s, icing):
    circle(c, x, y, 38 * s, 0xD9944A, w=5)
    circle(c, x, y - 4 * s, 32 * s, icing, w=0, k=0.15)
    c.drawCircle(x, y - 4 * s, 12 * s, fill(0xF5EEDF))
    c.drawCircle(x, y - 4 * s, 12 * s, stroke(INK, 4))


def cake(c, x, y, s, top=0xFF8FB1):
    shape(c, rrect_path(x - 80 * s, y - 120 * s, 160 * s, 120 * s, 14 * s), 0xF8E3C0, w=5, k=0.08)
    shape(c, rrect_path(x - 84 * s, y - 130 * s, 168 * s, 40 * s, 18 * s), top, w=5, k=0.1)
    for k in (-1, 0, 1):
        circle(c, x + k * 45 * s, y - 135 * s, 12 * s, 0xE2453C, w=4)


# ============================================================================ GARDEN (grandma's house)
def garden(c):
    _vgrad(c, X0, -600, X1, 1300, 0x86CFF2, 0xE2F4FB)
    for (x, y, s) in ((200, 200, 1.0), (900, 330, 0.8), (-300, 300, 0.9), (1400, 150, 1.1)):
        _cloud(c, x, y, s)
    for (x, r, colr) in ((-100, 560, 0x9ED493), (800, 600, 0x8CCB80)):
        c.drawCircle(x, 1360 + r * 0.4, r, fill(colr))
    # grandma's house (left, big)
    shape(c, rrect_path(-600, 700, 820, 660, 6), 0xF9E0B8, w=7, k=0.06)
    shape(c, poly_path([(-660, 704), (-190, 330), (280, 704)]), 0xC0504D, w=7, k=0.12)
    for k in range(5):
        yy = 704 - 374 * (k + 1) / 6
        half = 470 * (1 - (k + 1) / 6)
        c.drawLine(-190 - half, yy, -190 + half, yy, stroke(0x99393A, 4))
    _window(c, -520, 800, 180, 200, curtain=0xFFB3C6)
    _window(c, -40, 800, 180, 200, curtain=0xFFB3C6)
    shape(c, rrect_path(-250, 1040, 150, 320, 10), 0x7A9E5A, w=7)
    c.drawCircle(-125, 1200, 8, fill(0xF2C94C))
    # porch steps
    shape(c, rrect_path(-290, 1360, 230, 40, 6), 0xC9B8A0, w=6)
    # flower pots + flowers along the house
    for x in (-560, -380, 60, 180):
        shape(c, poly_path([(x - 30, 1300), (x + 30, 1300), (x + 22, 1360), (x - 22, 1360)]), 0xD07A4A, w=5)
        for k, colr in enumerate((0xFF6F91, 0xFFD166, 0xC77DFF)):
            fx, fy = x - 20 + k * 20, 1270 - (k % 2) * 20
            c.drawLine(fx, fy, fx, 1300, stroke(0x3E8E41, 5))
            for a in range(0, 360, 72):
                r = math.radians(a)
                c.drawCircle(fx + math.cos(r) * 10, fy + math.sin(r) * 10, 8, fill(colr))
            c.drawCircle(fx, fy, 6, fill(0xFFF3B0))
    # fence (right side)
    for x in range(300, 1700, 50):
        shape(c, poly_path([(x, 1360), (x, 1220), (x + 16, 1200), (x + 32, 1220), (x + 32, 1360)]), 0xFFFFFF, w=4,
              k=0.03)
    shape(c, rrect_path(300, 1260, 1400, 18, 4), 0xFFFFFF, w=4, k=0)
    _bush(c, 1450, 1360, 1.1)
    _bush(c, 420, 1360, 0.8, 0x6BBF5F)
    # mailbox
    shape(c, rrect_path(1270, 1150, 18, 210, 6), 0x8B5A3C, w=5)
    shape(c, rrect_path(1220, 1090, 120, 70, 30), 0x3C8FE2, w=6, k=0.15)
    # lawn
    _vgrad(c, X0, 1360, X1, 2400, 0x7CC66A, 0x5DAE54)
    c.drawLine(X0, 1360, X1, 1360, stroke(INK, 6))
    rnd = random.Random(3)
    for _ in range(140):
        x, y = rnd.uniform(X0, X1), rnd.uniform(1400, 2300)
        c.drawLine(x, y, x - 6, y - 18, stroke(0x4E9A45, 4))
        c.drawLine(x + 8, y, x + 12, y - 16, stroke(0x4E9A45, 4))
    # stepping stones
    for k, (x, y) in enumerate(((-180, 1450), (-120, 1560), (-40, 1690), (60, 1830))):
        c.drawOval(skia.Rect.MakeXYWH(x - 60, y - 22, 120, 44), fill(0xCFC8BC))
        c.drawOval(skia.Rect.MakeXYWH(x - 60, y - 22, 120, 44), stroke(INK, 5))


SCENES = {"gym": gym, "street": street, "bakery": bakery, "garden": garden}


def picture(name):
    rec = skia.PictureRecorder()
    c = rec.beginRecording(skia.Rect.MakeLTRB(X0 - 200, -800, X1 + 200, 2600))
    SCENES[name](c)
    return rec.finishRecordingAsPicture()


# ============================================================================ props (drawn every frame)
def oven(c, x, y, s=1.0, glow=1.0):
    """Big bakery oven, origin at the bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-170, -330, 340, 330, 24), 0xB8C2CC, w=8, k=0.14)
    shape(c, rrect_path(-150, -305, 300, 60, 12), 0x8A96A3, w=6)
    for k in range(4):
        circle(c, -105 + k * 70, -275, 16, 0x2E3240, w=4, k=0)
    shape(c, rrect_path(-135, -220, 270, 170, 16), 0x5B6470, w=7)
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(0, -135), 130,
                                               [col(0xFFD96B), col(0xFF8A3D)]))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-110, -200, 110, -70), 12, 12), g)
    for k in range(2):
        bread_loaf(c, -45 + k * 90, -85, 0.7)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-110, -200, 110, -70), 12, 12), stroke(INK, 6))
    shape(c, rrect_path(-120, -45, 240, 22, 10), 0x3F4652, w=5)
    for d in (-1, 1):
        shape(c, rrect_path(d * 130 - 14, -12, 28, 18, 6), 0x3F4652, w=4)
    c.restore()


def big_tree(c, x, y, rot=0.0, s=1.0, lift=0.0):
    """The tree grandma rips out: origin at the base of the trunk; roots show when lifted."""
    c.save()
    c.translate(x, y - lift)
    c.rotate(rot)
    c.scale(s, s)
    if lift > 5:
        for a in (-60, -25, 10, 40, 70):
            r = math.radians(a + 90)
            pth = skia.Path()
            pth.moveTo(0, -10)
            pth.quadTo(math.cos(r) * 50, 30, math.cos(r) * 110, 60 + abs(a) * 0.3)
            c.drawPath(pth, stroke(INK, 22))
            c.drawPath(pth, stroke(0x7A4E32, 12))
        circle(c, 0, 20, 60, 0x7A5235, w=6, k=0.1)
    shape(c, rrect_path(-40, -420, 80, 430, 20), 0x8B5A3C, w=7, k=0.12)
    c.drawLine(-12, -300, -8, -120, stroke(0x6E4429, 5))
    b = skia.OpBuilder()
    for dx, dy, r in ((-140, -470, 140), (130, -490, 145), (0, -640, 170), (-60, -410, 110), (80, -400, 100)):
        q = skia.Path()
        q.addCircle(dx, dy, r)
        b.add(q, skia.PathOp.kUnion_PathOp)
    shape(c, b.resolve(), 0x5FB257, w=7, k=0.16)
    for (dx, dy) in ((-120, -520), (60, -600), (120, -450), (-30, -450)):
        circle(c, dx, dy, 14, 0xE2453C, w=4)
    c.restore()


def hole(c, x, y, k):
    if k <= 0:
        return
    c.drawOval(skia.Rect.MakeLTRB(x - 120 * k, y - 26 * k, x + 120 * k, y + 26 * k), fill(0x4A3222))
    c.drawOval(skia.Rect.MakeLTRB(x - 120 * k, y - 26 * k, x + 120 * k, y + 26 * k), stroke(INK, 6))


def closed_sign(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawLine(-120, -200, 0, -320, stroke(INK, 6))
    c.drawLine(120, -200, 0, -320, stroke(INK, 6))
    c.drawCircle(0, -320, 12, fill(0x9AA0AA))
    shape(c, rrect_path(-210, -210, 420, 170, 18), 0xFFF3D6, w=8, k=0.06)
    shape(c, rrect_path(-195, -195, 390, 140, 12), 0xE2453C, w=5, k=0.12)
    text(c, "FECHADA", 0, -100, 84, 0xFFFFFF, outline=8)
    c.restore()


def tumbleweed(c, x, y, rot, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    circle(c, 0, 0, 70, 0xC9A26A, w=6, k=0.1, a=255)
    for a in range(0, 180, 30):
        r = math.radians(a)
        c.drawLine(-math.cos(r) * 66, -math.sin(r) * 66, math.cos(r) * 66, math.sin(r) * 66, stroke(0x8B6A3C, 5))
    c.drawCircle(0, 0, 40, stroke(0x8B6A3C, 5))
    c.restore()
