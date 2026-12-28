"""Places and props for "o sonho de Lucas": magic city, sky, stadium, restaurant, space, dream, houses,
kitchen, Lucas's room (day / night), plus wings, helmet, phone, microphone, coins and phone-screen overlays."""
import math
import random
import skia
from . import scenes as S
from .scenes import FLOOR, X0, X1, _rect, _vgrad, _cloud, _window, _bush, _tree, _lamp, _house
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, shade, col, circle, capsule, text, font


def _star(c, x, y, r, color=0xFFF6A8, w=4):
    pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y - math.sin(a) * rr))
    shape(c, poly_path(pts), color, w=w, k=0.08)


def _building(c, x, y, w, h, wall, roof=None, win=0xFFE9A3, dome=None, rnd=None):
    shape(c, rrect_path(x, y - h, w, h, 10), wall, w=6, k=0.12)
    rnd = rnd or random.Random(int(x * 7 + h))
    cols = max(2, int(w // 70))
    for i in range(cols):
        for j in range(int((h - 90) // 95)):
            wx = x + 22 + i * (w - 44) / cols
            wy = y - h + 40 + j * 95
            lit = rnd.random() < 0.55
            shape(c, rrect_path(wx, wy, (w - 44) / cols - 18, 56, 8), win if lit else shade(wall, -0.25), w=4, k=0.05)
    if roof:
        shape(c, poly_path([(x - 14, y - h + 4), (x + w / 2, y - h - w * 0.45), (x + w + 14, y - h + 4)]), roof, w=6)
    if dome:
        shape(c, ellipse_path(x + w / 2, y - h, w * 0.42, w * 0.38), dome, w=6, k=0.15)
        c.drawRect(skia.Rect.MakeLTRB(x - 4, y - h + 2, x + w + 4, y - h + w * 0.4), fill(wall))
        c.drawLine(x, y - h + 2, x + w, y - h + 2, stroke(INK, 6))
        c.drawLine(x + w / 2, y - h - w * 0.38, x + w / 2, y - h - w * 0.38 - 60, stroke(INK, 6))
        _star(c, x + w / 2, y - h - w * 0.38 - 70, 24, 0xFFD43B)


def _island(c, x, y, s, house=0xF7C6D0, roof=0x8E5AC8):
    shape(c, poly_path([(x - 150 * s, y), (x + 150 * s, y), (x + 70 * s, y + 90 * s), (x, y + 150 * s),
                        (x - 80 * s, y + 80 * s)], smooth=True), 0xA0785A, w=6, k=0.15)
    shape(c, ellipse_path(x, y, 160 * s, 34 * s), 0x7CC46A, w=6, k=0.1)
    _house(c, x - 60 * s, y + 4 * s, 120 * s, 110 * s, house, roof) if s > 0.7 else None
    _tree(c, x + 90 * s, y + 6, 0.45 * s)


def _balloon_air(c, x, y, s, a=0xE2453C, b=0xF2C94C):
    shape(c, ellipse_path(x, y, 80 * s, 95 * s), a, w=6, k=0.15)
    for dx in (-40, 0, 40):
        p = skia.Path()
        p.moveTo(x + dx * s * 0.4, y - 95 * s)
        p.quadTo(x + dx * s * 1.6, y, x + dx * s * 0.5, y + 92 * s)
        c.drawPath(p, stroke(b, 12 * s))
    for dx in (-30, 30):
        c.drawLine(x + dx * s, y + 85 * s, x + dx * s * 0.6, y + 140 * s, stroke(INK, 3))
    shape(c, rrect_path(x - 26 * s, y + 135 * s, 52 * s, 40 * s, 6), 0xA0663A, w=5)


def _rainbow(c, cx, cy, r, a=150):
    for k, colr in enumerate((0xFF6B6B, 0xFFA94D, 0xFFE066, 0x69DB7C, 0x4DABF7, 0x9775FA)):
        c.drawArc(skia.Rect.MakeLTRB(cx - r + k * 34, cy - r + k * 34, cx + r - k * 34, cy + r - k * 34), 180, 180,
                  False, stroke(colr, 36, a, cap=skia.Paint.kButt_Cap))


def _plaza_floor(c, color=0xE9D8B8, line=0xD0BC97):
    _rect(c, X0, FLOOR - 60, X1, 2400, color)
    for y in range(FLOOR - 60, 2400, 80):
        c.drawLine(X0, y, X1, y, stroke(line, 4))
    for x in range(-640, 1800, 120):
        c.drawLine(x, FLOOR - 60, x + (x - 540) * 0.9, 2400, stroke(line, 4))
    c.drawLine(X0, FLOOR - 60, X1, FLOOR - 60, stroke(INK, 7))


# ============================================================================ MAGIC CITY (day)
def city(c):
    _vgrad(c, X0, -800, X1, FLOOR, 0x8EC5FF, 0xFFD6E8)
    _rainbow(c, 540, 1000, 900, 120)
    for (x, y, s) in ((80, 160, 1.0), (850, 80, 0.8), (1450, 260, 1.0), (-380, 300, 0.9)):
        _cloud(c, x, y, s)
    _island(c, -260, 520, 1.0, 0xBFE0F0, 0xE07B39)
    _island(c, 1260, 380, 0.9)
    _island(c, 560, 260, 0.55)
    _balloon_air(c, 230, 650, 0.8)
    _balloon_air(c, 980, 560, 0.6, 0x4DABF7, 0xFFFFFF)
    rnd = random.Random(3)
    xs = [(-600, 220, 640, 0x9EC5E8), (-380, 260, 900, 0xF6D6A8), (-130, 200, 700, 0xC7B5F0),
          (60, 240, 1020, 0xF7C6D0), (290, 200, 760, 0xBFE0C0), (480, 280, 1100, 0xFFE0A3),
          (750, 220, 820, 0xBFD8F5), (960, 240, 980, 0xF6B8A8), (1190, 220, 720, 0xD8C8F0),
          (1400, 260, 900, 0xC8E6C9)]
    for i, (x, w, h, colr) in enumerate(xs):
        _building(c, x, FLOOR - 60, w, h, colr, dome=(0xFFB347 if i in (3, 8) else None),
                  roof=(0xD9534F if i in (1, 6) else None), rnd=rnd)
    # banners between buildings
    for (x0, x1, y) in ((-380, 290, 760), (480, 1190, 700)):
        p = skia.Path()
        p.moveTo(x0, y)
        p.quadTo((x0 + x1) / 2, y + 120, x1, y)
        c.drawPath(p, stroke(INK, 4))
        for k in range(1, 12):
            u = k / 12
            bx = x0 + (x1 - x0) * u
            by = y + 120 * 2 * u * (1 - u) * 1.0
            colr = (0xFF6B6B, 0xFFE066, 0x4DABF7, 0x69DB7C)[k % 4]
            shape(c, poly_path([(bx - 22, by), (bx + 22, by), (bx, by + 44)]), colr, w=3, k=0)
    _plaza_floor(c)
    # fountain in the middle of the plaza (behind the actors)
    shape(c, ellipse_path(540, FLOOR - 40, 260, 50), 0x9FB4C8, w=6, k=0.1)
    shape(c, ellipse_path(540, FLOOR - 52, 220, 34), 0x7FD3F5, w=4, k=0.1)
    for dx in (-120, 0, 120):
        p = skia.Path()
        p.moveTo(540, FLOOR - 230)
        p.quadTo(540 + dx * 0.6, FLOOR - 330, 540 + dx, FLOOR - 60)
        c.drawPath(p, stroke(0xBFEFFF, 14, 220))
    shape(c, rrect_path(520, FLOOR - 240, 40, 190, 10), 0xC9D6E2, w=5)
    _star(c, 540, FLOOR - 260, 34, 0xFFD43B)
    _lamp(c, -60, FLOOR - 60)
    _lamp(c, 1140, FLOOR - 60)


# ============================================================================ SKY over the city
def sky(c):
    _vgrad(c, X0, -800, X1, 2600, 0x6FB8F7, 0xFFE3C2)
    for (x, y, s) in ((-200, 200, 1.4), (700, 60, 1.0), (1300, 500, 1.3), (200, 820, 0.9), (1000, 1000, 1.1),
                      (-300, 1300, 1.0)):
        _cloud(c, x, y, s)
    rnd = random.Random(8)
    for i in range(20):                                   # rooftops far below
        x = -600 + i * 120
        h = rnd.randint(120, 360)
        colr = rnd.choice([0xF6D6A8, 0xBFE0F0, 0xF7C6D0, 0xD8F0C0, 0xC7B5F0])
        shape(c, rrect_path(x, 2000 - h, 112, h + 600, 6), colr, w=5, k=0.12)
        shape(c, poly_path([(x - 6, 2000 - h), (x + 56, 2000 - h - 50), (x + 118, 2000 - h)]),
              rnd.choice([0xD9534F, 0xE07B39, 0x8E5AC8]), w=5)
    _balloon_air(c, 1250, 1500, 0.7)


# ============================================================================ STADIUM (night show)
def stadium(c):
    _vgrad(c, X0, -800, X1, FLOOR, 0x1B1640, 0x3A2A6E)
    rnd = random.Random(4)
    for _ in range(120):
        c.drawCircle(rnd.uniform(X0, X1), rnd.uniform(-800, 0), rnd.uniform(1.5, 4), fill(0xFFFFFF, 200))
    # stands: rows of heads
    for row in range(14):
        y = 80 + row * 72
        for k in range(46):
            x = X0 + k * 50 + (row % 2) * 25
            colr = rnd.choice([0xF6C9A4, 0xE3A877, 0xB97A50, 0x7E4E31])
            c.drawCircle(x, y, 20, fill(shade(colr, -0.35 + row * 0.025)))
            c.drawRect(skia.Rect.MakeLTRB(x - 20, y + 18, x + 20, y + 60),
                       fill(shade(rnd.choice([0xE2453C, 0x4DABF7, 0xFFE066, 0x9775FA, 0x69DB7C]), -0.4 + row * 0.03)))
            if rnd.random() < 0.18:                       # raised hands / phone lights
                c.drawLine(x + 14, y + 10, x + 30, y - 40, stroke(shade(colr, -0.3), 10))
                c.drawCircle(x + 32, y - 46, 7, fill(0xFFF6C8))
    c.drawRect(skia.Rect.MakeLTRB(X0, 1080, X1, 1180), fill(0x14102E))
    text(c, "SHOW AO VIVO", 540, 1158, 70, 0xFFD43B, name="Montserrat-900.ttf")
    # stage
    _vgrad(c, X0, 1180, X1, FLOOR, 0x2A2440, 0x1E1A30)
    for x in range(-600, 1700, 160):
        c.drawLine(x, 1180, x, FLOOR, stroke(0x3C3560, 6))
    _vgrad(c, X0, FLOOR, X1, 2400, 0x3D3459, 0x241E38)
    c.drawLine(X0, FLOOR, X1, FLOOR, stroke(INK, 7))
    for x in range(-560, 1700, 140):
        c.drawCircle(x, FLOOR + 30, 12, fill(0xFFE066))
    for (x, a) in ((-200, 20), (1280, -20), (540, 0)):
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(x, -200), skia.Point(540, FLOOR)],
                                                   [col(0xFFF3B0, 120), col(0xFFF3B0, 0)]))
        c.drawPath(poly_path([(x - 60, -200), (x + 60, -200), (540 + 320, FLOOR + 120), (540 - 320, FLOOR + 120)]), g)


# ============================================================================ EMPTY STREET (singer starts here)
def empty_street(c):
    _vgrad(c, X0, -800, X1, FLOOR, 0x6E6A9E, 0xF1A98A)
    circle(c, 820, 420, 110, 0xFFE3A3, w=0, k=0)
    for (x, w, h, colr) in ((-600, 300, 700, 0x8C84A8), (-280, 260, 560, 0xA08BA8), (0, 300, 820, 0x8C84A8),
                            (720, 280, 600, 0xA08BA8), (1020, 320, 760, 0x8C84A8), (1360, 300, 640, 0xA08BA8)):
        _building(c, x, FLOOR - 60, w, h, colr, win=0xFFD9A0, rnd=random.Random(x + 9))
    _rect(c, X0, FLOOR - 60, X1, 2400, 0x9C98A4)
    for x in range(-600, 1700, 120):
        c.drawLine(x, FLOOR - 60, x - 60, 2400, stroke(0x88849A, 4))
    c.drawLine(X0, FLOOR - 60, X1, FLOOR - 60, stroke(INK, 7))
    _lamp(c, 160, FLOOR - 60, on=True)
    # a hat on the ground for coins
    shape(c, ellipse_path(820, FLOOR + 60, 70, 22), 0x3A2A20, w=5, k=0)
    shape(c, ellipse_path(820, FLOOR + 50, 40, 26), 0x4A382A, w=5, k=0.1)


# ============================================================================ RESTAURANT
def restaurant(c, busy=False):
    _vgrad(c, X0, -800, X1, FLOOR, 0x8EC5FF, 0xDFF1FF)
    for (x, y, s) in ((-100, 150, 1.0), (900, 80, 0.8)):
        _cloud(c, x, y, s)
    _building(c, -600, FLOOR - 60, 420, 980, 0xBFD8F5, rnd=random.Random(1))
    _building(c, 1260, FLOOR - 60, 420, 1040, 0xF6D6A8, rnd=random.Random(2))
    # facade
    shape(c, rrect_path(-180, 560, 1440, 830, 10), 0xF4E3C3, w=7, k=0.08)
    for y in range(600, 1390, 60):
        for x in range(-180 + (y // 60 % 2) * 60, 1260, 120):
            c.drawRect(skia.Rect.MakeLTRB(x, y, x + 116, y + 56), stroke(0xE2CFA8, 3))
    shape(c, rrect_path(60, 380, 960, 170, 24), 0xE2453C, w=7, k=0.12)
    text(c, "RESTAURANTE", 540, 455, 92, 0xFFFFFF, name="Montserrat-900.ttf", outline=12)
    text(c, "do Seu Zé", 540, 525, 56, 0xFFE066, outline=8)
    # awning
    for k in range(12):
        x = -120 + k * 110
        shape(c, poly_path([(x, 600), (x + 110, 600), (x + 110, 700), (x + 55, 740), (x, 700)]),
              0xE2453C if k % 2 == 0 else 0xFFFFFF, w=5, k=0.05)
    # windows with tables
    for wx in (-100, 760):
        shape(c, rrect_path(wx, 800, 400, 340, 12), 0xFFF2CF, w=7, k=0.1)
        for tx in (wx + 100, wx + 290):
            shape(c, ellipse_path(tx, 1060, 70, 16), 0xFFFFFF, w=4, k=0)
            c.drawLine(tx, 1070, tx, 1130, stroke(INK, 6))
            circle(c, tx - 20, 1040, 14, 0xFF8A5B, w=3)
        c.drawLine(wx + 200, 800, wx + 200, 1140, stroke(0xFFFFFF, 8))
    shape(c, rrect_path(400, 860, 280, 530, 14), 0x8B5A3C, w=7)
    shape(c, rrect_path(430, 900, 220, 220, 10), 0xFFF2CF, w=5)
    text(c, "ABERTO", 540, 1180, 48, 0x2E9E5B, outline=6)
    c.drawCircle(625, 1250, 10, fill(0xF2C94C))
    _plaza_floor(c, 0xD8D3C8, 0xBDB7A9)
    for x in (-30, 1110):
        shape(c, rrect_path(x - 50, FLOOR - 160, 100, 100, 12), 0xB86B3A, w=5)
        _bush(c, x, FLOOR - 160, 0.8, 0x5DAE54)


def restaurant_busy(c):
    restaurant(c, busy=True)
    shape(c, rrect_path(1290, 1100, 300, 120, 14), 0xFFE066, w=6)
    text(c, "FILA ←", 1440, 1180, 58, 0x221A20, name="Montserrat-900.ttf")


# ============================================================================ SPACE
def space(c):
    _vgrad(c, X0, -800, X1, 2600, 0x0B0A24, 0x2A1E5C)
    rnd = random.Random(11)
    for _ in range(420):
        x, y = rnd.uniform(X0 - 200, X1 + 200), rnd.uniform(-800, 2600)
        r = rnd.choice([1.5, 2, 2.5, 3, 4])
        c.drawCircle(x, y, r, fill(0xFFFFFF, rnd.randint(120, 255)))
    for _ in range(14):
        _star(c, rnd.uniform(X0, X1), rnd.uniform(-700, 2500), rnd.uniform(10, 18), 0xFFF6A8, w=2)
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(300, 600), 800, [col(0x9775FA, 70), col(0x9775FA, 0)]))
    c.drawCircle(300, 600, 800, g)
    # Earth bottom
    circle(c, 540, 2900, 1250, 0x3C8FE2, w=8, k=0.2)
    for (x, y, rx, ry) in ((200, 1780, 260, 90), (760, 1720, 200, 70), (1100, 1900, 220, 120), (-150, 1950, 200, 90)):
        shape(c, ellipse_path(x, y, rx, ry), 0x5DAE54, w=5, k=0.1)
    c.drawArc(skia.Rect.MakeLTRB(540 - 1290, 2900 - 1290, 540 + 1290, 2900 + 1290), 200, 140, False,
              stroke(0x9FE7FF, 30, 110))
    # ringed planet + moon
    circle(c, 1250, 120, 150, 0xFFA94D, w=7, k=0.2)
    c.drawOval(skia.Rect.MakeLTRB(1250 - 260, 120 - 50, 1250 + 260, 120 + 50), stroke(0xFFE066, 16))
    c.drawOval(skia.Rect.MakeLTRB(1250 - 260, 120 - 50, 1250 + 260, 120 + 50), stroke(INK, 4))
    circle(c, -250, 300, 110, 0xD8D3E8, w=7, k=0.2)
    for (x, y, r) in ((-280, 270, 22), (-210, 340, 16), (-240, 360, 10)):
        circle(c, x, y, r, 0xB9B3CC, w=3, k=0)


# ============================================================================ DREAM (imagination bubble)
def dream(c):
    _vgrad(c, X0, -800, X1, 2600, 0xB7A6F5, 0xFFD3E8)
    rnd = random.Random(21)
    for _ in range(26):
        _cloud(c, rnd.uniform(X0, X1), rnd.uniform(-600, 2400), rnd.uniform(0.6, 1.5))
    for _ in range(40):
        _star(c, rnd.uniform(X0, X1), rnd.uniform(-700, 2500), rnd.uniform(8, 16), 0xFFF6A8, w=2)


# ============================================================================ SIMPLE HOUSE / DREAM HOUSE
def house_simple(c):
    _vgrad(c, X0, -800, X1, FLOOR, 0x9CC9E8, 0xF2E4C8)
    _cloud(c, 200, 200, 1.0)
    # neighbour walls
    for (x, w, h, colr) in ((-600, 380, 760, 0xC9B8A0), (1300, 380, 700, 0xB8C2A8)):
        shape(c, rrect_path(x, FLOOR - 60 - h, w, h, 6), colr, w=6, k=0.1)
    # the small house: plain blocks, patched wall, tin roof
    x, y, w, h = 80, FLOOR - 60, 920, 640
    shape(c, rrect_path(x, y - h, w, h, 4), 0xE8D9BC, w=7, k=0.1)
    for (bx, by) in ((140, 900), (300, 1010), (760, 960), (880, 1120), (220, 1180)):
        shape(c, rrect_path(bx, by, 90, 44, 4), 0xD2BE98, w=3, k=0)
    p = poly_path([(x - 60, y - h + 10), (x + w + 60, y - h + 10), (x + w + 20, y - h - 120), (x - 20, y - h - 120)])
    shape(c, p, 0x9AA3AD, w=7, k=0.15)
    for k in range(14):
        xx = x - 40 + k * 75
        c.drawLine(xx, y - h - 115, xx - 10, y - h + 5, stroke(0x7D8690, 5))
    shape(c, rrect_path(450, y - 330, 180, 330, 6), 0x8B6A4A, w=7)
    c.drawCircle(605, y - 160, 9, fill(0x5A4A3A))
    _window(c, 170, y - 480, 200, 170, curtain=0xFFB3B3)
    _window(c, 720, y - 480, 200, 170, curtain=0xFFB3B3)
    c.drawLine(130, y - 560, 260, y - 600, stroke(0x8A7A60, 4))       # crack
    c.drawLine(260, y - 600, 300, y - 660, stroke(0x8A7A60, 4))
    # clothesline
    c.drawLine(-560, 880, 60, 860, stroke(INK, 3))
    for (cx, colr) in ((-480, 0xE2453C), (-330, 0x4DABF7), (-170, 0xFFE066)):
        shape(c, rrect_path(cx, 868, 110, 120, 8), colr, w=4)
    _rect(c, X0, FLOOR - 60, X1, 2400, 0xCDB48E)
    for xx in range(-600, 1700, 150):
        c.drawLine(xx, FLOOR - 60, xx - 80, 2400, stroke(0xB89E77, 4))
    c.drawLine(X0, FLOOR - 60, X1, FLOOR - 60, stroke(INK, 7))
    _bush(c, -80, FLOOR - 60, 0.8, 0x7FA65A)


def house_dream(c):
    _vgrad(c, X0, -800, X1, FLOOR, 0xFFB98A, 0xFFE3C2)
    circle(c, 540, 330, 150, 0xFFE07A, w=0, k=0)
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 330), 700, [col(0xFFF3B0, 140), col(0xFFF3B0, 0)]))
    c.drawCircle(540, 330, 700, g)
    for (x, y, s) in ((-200, 260, 1.0), (1250, 200, 0.9)):
        _cloud(c, x, y, s)
    # big two-storey house
    x, y, w, h = 20, FLOOR - 60, 1040, 860
    shape(c, rrect_path(x, y - h, w, h, 8), 0xFFF5E1, w=7, k=0.08)
    shape(c, poly_path([(x - 70, y - h + 10), (x + w / 2, y - h - 330), (x + w + 70, y - h + 10)]), 0xC0504D, w=7,
          k=0.12)
    for k in range(6):
        yy = y - h - 330 * (1 - (k + 1) / 7)
        half = (w / 2 + 70) * (k + 1) / 7
        c.drawLine(x + w / 2 - half, yy, x + w / 2 + half, yy, stroke(shade(0xC0504D, -0.25), 5))
    _window(c, x + w / 2 - 90, y - h - 200, 180, 130, curtain=0xFFCF7A)
    for wx in (x + 70, x + w - 290):
        _window(c, wx, y - h + 90, 220, 180, curtain=0xFFCF7A)
        _window(c, wx, y - h + 440, 220, 180, curtain=0xFFCF7A)
    shape(c, rrect_path(x + w / 2 - 140, y - 400, 280, 400, 10), 0x6B4A8E, w=7)
    shape(c, rrect_path(x + w / 2 - 110, y - 370, 220, 130, 60), 0xFFE9A3, w=5)
    c.drawCircle(x + w / 2 + 100, y - 190, 11, fill(0xF2C94C))
    shape(c, rrect_path(x + w / 2 - 190, y - 40, 380, 40, 6), 0xD9C7A8, w=5)
    # garden + fence + flowers
    _rect(c, X0, FLOOR - 60, X1, 2400, 0x7CC46A)
    c.drawLine(X0, FLOOR - 60, X1, FLOOR - 60, stroke(INK, 7))
    shape(c, poly_path([(440, FLOOR - 60), (640, FLOOR - 60), (760, 2400), (320, 2400)]), 0xE9D8B8, w=6, k=0)
    for bx in (-300, 180, 900, 1380):
        _bush(c, bx, FLOOR - 60, 1.0)
    rnd = random.Random(2)
    for _ in range(40):
        fx, fy = rnd.uniform(X0, X1), rnd.uniform(FLOOR - 40, 2300)
        if 300 < fx < 780:
            continue
        cc = rnd.choice([0xFF6B8A, 0xFFE066, 0xFFFFFF, 0xB18CFF])
        for a in range(5):
            c.drawCircle(fx + math.cos(a * 1.26) * 11, fy + math.sin(a * 1.26) * 11, 9, fill(cc))
        c.drawCircle(fx, fy, 7, fill(0xF2A93B))


# ============================================================================ KITCHEN (simple)
def kitchen(c, night=False):
    _vgrad(c, X0, -800, X1, FLOOR, 0xF2E2C4, 0xE8D3AE)
    for y in range(-800, FLOOR, 110):
        c.drawLine(X0, y, X1, y, stroke(0xE0C99E, 3))
    _rect(c, X0, 1000, X1, FLOOR, 0xD9E8E4)
    for x in range(-600, 1700, 70):
        c.drawLine(x, 1000, x, FLOOR, stroke(0xC2D6D0, 3))
    for y in range(1000, FLOOR, 70):
        c.drawLine(X0, y, X1, y, stroke(0xC2D6D0, 3))
    c.drawLine(X0, 1000, X1, 1000, stroke(INK, 6))
    # window
    shape(c, rrect_path(300, 380, 480, 380, 10), 0xFFFFFF, w=7, k=0.03)
    _vgrad(c, 320, 400, 760, 740, 0x1E2A5A if night else 0x9CD7F5, 0x3A3A7A if night else 0xDDF3FB)
    c.drawLine(540, 400, 540, 740, stroke(0xFFFFFF, 10))
    c.drawRect(skia.Rect.MakeLTRB(300, 380, 780, 760), stroke(INK, 7))
    # stove, sink counter, fridge
    shape(c, rrect_path(-560, 1080, 520, 370, 8), 0xC9CED6, w=7, k=0.1)
    for bx in (-450, -200):
        c.drawOval(skia.Rect.MakeLTRB(bx - 60, 1070, bx + 60, 1100), stroke(INK, 6))
    shape(c, rrect_path(-500, 1200, 400, 180, 10), 0x2E3240, w=6)
    shape(c, rrect_path(-40, 1040, 900, 410, 8), 0xB98A5E, w=7, k=0.1)
    shape(c, rrect_path(-60, 1010, 940, 40, 8), 0xE8E2D6, w=6, k=0)
    for dx in (60, 360, 660):
        shape(c, rrect_path(dx, 1100, 240, 300, 8), 0xA67B52, w=5, k=0.05)
        c.drawCircle(dx + 120, 1150, 10, fill(INK))
    shape(c, rrect_path(1000, 620, 340, 830, 30), 0xF4F4F4, w=7, k=0.08)
    c.drawLine(1000, 900, 1340, 900, stroke(INK, 6))
    shape(c, rrect_path(1040, 700, 26, 160, 10), 0xBFC5CC, w=4)
    shape(c, rrect_path(1040, 960, 26, 220, 10), 0xBFC5CC, w=4)
    # clock + plant + family photo
    circle(c, 1060, 330, 80, 0xFFFFFF, w=6, k=0.03)
    c.drawLine(1060, 330, 1060, 280, stroke(INK, 6))
    c.drawLine(1060, 330, 1095, 345, stroke(INK, 6))
    shape(c, rrect_path(-300, 420, 260, 200, 8), 0xE0B04A, w=6)
    shape(c, rrect_path(-280, 440, 220, 160, 6), 0xFFF3D6, w=4)
    circle(c, -210, 520, 34, 0xB97A50, w=3)
    circle(c, -140, 535, 26, 0xB97A50, w=3)
    _rect(c, X0, FLOOR, X1, 2400, 0xB89E7A)
    for x in range(-600, 1700, 140):
        for y in range(FLOOR, 2400, 140):
            c.drawRect(skia.Rect.MakeLTRB(x + (y // 140 % 2) * 70, y, x + 140 + (y // 140 % 2) * 70, y + 140),
                       stroke(0xA0866A, 4))
    c.drawLine(X0, FLOOR, X1, FLOOR, stroke(INK, 7))
    if night:
        c.drawRect(skia.Rect.MakeLTRB(X0 - 200, -800, X1 + 200, 2600), fill(0x2A2450, 80))
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 200), 900, [col(0xFFD98A, 90), col(0xFFD98A, 0)]))
        c.drawCircle(540, 200, 900, g)


def kitchen_night(c):
    kitchen(c, night=True)


# ============================================================================ LUCAS'S ROOM (day / night)
def room(c, night=False):
    _vgrad(c, X0, -800, X1, FLOOR, 0xC9D8F0, 0xB5C8E8)
    for x in range(-600, 1700, 100):
        c.drawRect(skia.Rect.MakeLTRB(x, -800, x + 46, FLOOR), fill(0xFFFFFF, 30))
    # window with frame
    shape(c, rrect_path(560, 300, 440, 440, 10), 0xFFFFFF, w=7, k=0.03)
    if night:
        _vgrad(c, 580, 320, 980, 720, 0x101640, 0x2A2A6A)
        circle(c, 880, 420, 60, 0xFFF3C0, w=4, k=0)
        circle(c, 905, 405, 52, 0x1A1E50, w=0, k=0)
        rnd = random.Random(5)
        for _ in range(16):
            c.drawCircle(rnd.uniform(590, 970), rnd.uniform(330, 700), 2.5, fill(0xFFFFFF))
    else:
        _vgrad(c, 580, 320, 980, 720, 0x8FD3F5, 0xDDF3FB)
        _cloud(c, 700, 450, 0.5)
    c.drawLine(780, 320, 780, 720, stroke(0xFFFFFF, 10))
    c.drawLine(580, 520, 980, 520, stroke(0xFFFFFF, 10))
    c.drawRect(skia.Rect.MakeLTRB(560, 300, 1000, 740), stroke(INK, 7))
    # posters
    shape(c, rrect_path(-420, 380, 260, 340, 10), 0xFFF3D6, w=6)
    text(c, "SONHE", -290, 480, 54, 0x9775FA, name="Montserrat-900.ttf")
    _star(c, -290, 600, 70, 0xFFD43B, w=6)
    shape(c, rrect_path(-80, 450, 220, 160, 10), 0xE2453C, w=6)
    shape(c, poly_path([(10, 490), (10, 570), (75, 530)]), 0xFFFFFF, w=5)
    # bed (left) + desk with notebook (right)
    shape(c, rrect_path(-580, 1160, 560, 250, 20), 0xF2994A, w=7, k=0.1)
    shape(c, rrect_path(-580, 1080, 130, 330, 20), 0x8B5A3C, w=7)
    shape(c, rrect_path(-430, 1120, 190, 80, 30), 0xFFFFFF, w=6, k=0.05)
    shape(c, rrect_path(1120, 1150, 480, 40, 8), 0xA66A3F, w=6)
    for leg in (1140, 1560):
        shape(c, rrect_path(leg, 1185, 22, 270, 6), 0x8B5A3C, w=5)
    shape(c, rrect_path(1200, 1090, 160, 60, 6), 0x4DABF7, w=5)
    shape(c, rrect_path(1400, 1060, 60, 90, 6), 0xFFE066, w=5)
    shape(c, rrect_path(1480, 980, 40, 170, 6), 0x4A4A58, w=4)              # lamp
    shape(c, poly_path([(1440, 980), (1560, 980), (1530, 920), (1470, 920)]), 0xFFE9A3 if night else 0xF4F0D8, w=5)
    _rect(c, X0, FLOOR, X1, 2400, 0xC99A6B)
    for y in range(FLOOR, 2400, 70):
        c.drawLine(X0, y, X1, y, stroke(0xB0845A, 4))
    c.drawLine(X0, FLOOR, X1, FLOOR, stroke(INK, 7))
    c.drawOval(skia.Rect.MakeLTRB(-50, FLOOR + 80, 1130, FLOOR + 380), fill(0x6FA8DC))
    c.drawOval(skia.Rect.MakeLTRB(-50, FLOOR + 80, 1130, FLOOR + 380), stroke(INK, 6))
    if night:
        c.drawRect(skia.Rect.MakeLTRB(X0 - 200, -800, X1 + 200, 2600), fill(0x0A0C2A, 150))


def room_night(c):
    room(c, night=True)


S.SCENES.update(city=city, sky=sky, stadium=stadium, empty_street=empty_street, restaurant=restaurant,
                restaurant_busy=restaurant_busy, space=space, dream=dream, house_simple=house_simple,
                house_dream=house_dream, kitchen=kitchen, kitchen_night=kitchen_night, room=room,
                room_night=room_night)


# ============================================================================ props (world)
def wings(c, x, y, s=1.0, flap=0.0, open_=1.0, kind="feather"):
    """A pair of wings on someone's back; (x, y) = the person's feet, s = their size."""
    sy = y - 300 * s
    for side in (-1, 1):
        c.save()
        c.translate(x + side * 40 * s, sy)
        c.rotate(side * (-20 + 35 * flap) * open_)
        c.scale(side * (0.35 + 0.65 * open_), 1)
        pts = [(0, 0), (120 * s, -110 * s), (300 * s, -150 * s), (360 * s, -90 * s), (300 * s, -20 * s),
               (330 * s, 30 * s), (240 * s, 50 * s), (250 * s, 100 * s), (140 * s, 90 * s), (60 * s, 60 * s)]
        colr = 0xFFFFFF if kind == "feather" else 0xC9A26B
        shape(c, poly_path(pts, smooth=True), colr, w=6, k=0.15)
        for k in range(4):
            c.drawLine(60 * s + k * 50 * s, 10 * s, 150 * s + k * 50 * s, (-60 + k * 30) * s,
                       stroke(shade(colr, -0.2), 4))
        c.restore()


def helmet(c, x, y, s=1.0, a=255):
    """Astronaut helmet around the head of someone standing at (x, y)."""
    hy = y - 420 * s
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x - 40 * s, hy - 40 * s), 170 * s,
                                               [col(0xFFFFFF, 60), col(0xBFE6FF, 90)]))
    c.drawCircle(x, hy, 150 * s, p)
    c.drawCircle(x, hy, 150 * s, stroke(INK, 7))
    c.drawArc(skia.Rect.MakeLTRB(x - 120 * s, hy - 120 * s, x + 120 * s, hy + 120 * s), 200, 60, False,
              stroke(0xFFFFFF, 14 * s, 170))
    shape(c, rrect_path(x - 120 * s, hy + 120 * s, 240 * s, 50 * s, 20 * s), 0xE8E8EE, w=6, k=0.1)


def suit(c, x, y, s=1.0):
    """Backpack for the astronaut (drawn behind the body)."""
    shape(c, rrect_path(x - 110 * s, y - 360 * s, 220 * s, 200 * s, 30 * s), 0xE8E8EE, w=6, k=0.15)


def mic(c, x, y):
    c.drawLine(x, y, x + 10, y + 60, stroke(INK, 10))
    c.drawLine(x, y, x + 10, y + 60, stroke(0x4A4A58, 6))
    circle(c, x - 4, y - 18, 22, 0x6B6B7A, w=5, k=0.2)


def phone(c, x, y, glow=0):
    c.save()
    c.translate(x, y)
    c.rotate(-12)
    if glow:
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(0, -30), 260, [col(0xBFE6FF, 120), col(0xBFE6FF, 0)]))
        c.drawCircle(0, -30, 260, g)
    shape(c, rrect_path(-30, -95, 60, 110, 12), 0x2E3240, w=5, k=0)
    shape(c, rrect_path(-23, -86, 46, 90, 8), 0x8FD3F5 if not glow else 0xE8F6FF, w=0, k=0.2)
    c.restore()


def phone_hand(glow=0):
    return lambda c, x, y: phone(c, x, y, glow)


def hold_mic(c, x, y):
    mic(c, x, y)


def tray(c, x, y):
    shape(c, ellipse_path(x, y - 6, 80, 16), 0xDDE2E8, w=5, k=0.1)
    shape(c, ellipse_path(x, y - 30, 50, 30), 0xF2A93B, w=5, k=0.15)
    c.drawLine(x - 20, y - 70, x - 30, y - 110, stroke(0xFFFFFF, 6, 160))
    c.drawLine(x + 10, y - 70, x + 15, y - 115, stroke(0xFFFFFF, 6, 160))


def coin(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.scale(max(0.15, abs(math.cos(rot))), 1)
    circle(c, 0, 0, 34 * s, 0xFFD43B, w=5, k=0.2)
    text(c, "$", 0, 14 * s, 40 * s, 0xC98A1A, name="Montserrat-900.ttf")
    c.restore()


def cardboard_wings_pile(c, x, y):
    shape(c, poly_path([(x - 120, y), (x - 60, y - 80), (x + 40, y - 60), (x + 110, y)]), 0xC9A26B, w=5)
    for k in range(5):
        c.drawLine(x - 100 + k * 40, y - 10, x - 70 + k * 40, y - 60, stroke(0xA0784A, 4))


def toolbox(c, x, y):
    shape(c, rrect_path(x - 80, y - 70, 160, 70, 8), 0xE2453C, w=5)
    c.drawArc(skia.Rect.MakeLTRB(x - 40, y - 110, x + 40, y - 40), 180, 180, False, stroke(INK, 7))


def spotlight(c, x, y, a=1.0):
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeLinear([skia.Point(x, -400), skia.Point(x, y)],
                                               [col(0xFFF3B0, int(30 * a)), col(0xFFF3B0, int(120 * a))]))
    c.drawPath(poly_path([(x - 90, -400), (x + 90, -400), (x + 300, y + 60), (x - 300, y + 60)]), g)
    c.drawOval(skia.Rect.MakeLTRB(x - 300, y - 30, x + 300, y + 70), fill(0xFFF3B0, int(110 * a)))


def heart_house(c, x, y, s=1.0):
    """Little dream house icon (inside a thought bubble)."""
    shape(c, rrect_path(x - 90 * s, y - 120 * s, 180 * s, 120 * s, 6), 0xFFF5E1, w=5)
    shape(c, poly_path([(x - 120 * s, y - 115 * s), (x, y - 220 * s), (x + 120 * s, y - 115 * s)]), 0xC0504D, w=5)
    shape(c, rrect_path(x - 25 * s, y - 70 * s, 50 * s, 70 * s, 4), 0x6B4A8E, w=4)


def thought(c, x, y, s=1.0, a=1.0):
    """Thought bubble above someone's head; contents drawn by other props."""
    if a <= 0:
        return
    for (dx, dy, r) in ((-120, 330, 18), (-80, 270, 28)):
        circle(c, x + dx * s, y + dy * s, r * s, 0xFFFFFF, w=5, k=0, a=int(255 * a))
    b = skia.OpBuilder()
    for dx, dy, r in ((-150, 40, 120), (0, -20, 160), (150, 40, 120), (60, 120, 120), (-80, 120, 120)):
        q = skia.Path()
        q.addCircle(x + dx * s, y + dy * s, r * s)
        b.add(q, skia.PathOp.kUnion_PathOp)
    shape(c, b.resolve(), 0xFFFFFF, w=6, k=0.04, a=int(255 * a))


# ============================================================================ screen overlays (UI layer)
def _panel(c, x, y, w, h, r=36, color=0xFFFFFF, a=255, ink=True):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 6, y + 10, w, h), r, r), fill(0x000000, int(70 * a / 255)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), fill(color, a))
    if ink:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), stroke(INK, 7, a))


def _ltext(c, s, x, y, size, color, name="Montserrat-900.ttf", a=255):
    f = font(size, name)
    c.drawString(s, x, y, f, fill(color, a))


def big_phone(c, cx, cy, s=1.0, screen=None, u=0.0):
    """A big phone held up to the camera, screen(c, x, y, w, h, u) draws what is on it (at full size)."""
    if s <= 0:
        return
    w, h = 560, 1000
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    x, y = -w / 2, -h / 2
    _panel(c, x, y, w, h, 70, 0x2E3240)
    scr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 26, y + 70, w - 52, h - 140), 30, 30)
    c.drawRRect(scr, fill(0xF5F6FA))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-60, y + 28, 120, 22), 11, 11), fill(0x14161E))
    if screen:
        c.save()
        c.clipRRect(scr, doAntiAlias=True)
        screen(c, x + 26, y + 70, w - 52, h - 140, u)
        c.restore()
    c.restore()


def scr_editor(c, x, y, w, h, u):
    """Video editor: a preview, a timeline with clips, a moving playhead."""
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill(0x1E2030))
    c.drawRect(skia.Rect.MakeXYWH(x + 20, y + 40, w - 40, 420), fill(0x6FB8F7))
    circle(c, x + w / 2, y + 250, 90, 0xFFE066, w=5)
    shape(c, poly_path([(x + w / 2 - 25, y + 210), (x + w / 2 - 25, y + 290), (x + w / 2 + 40, y + 250)]),
          0xFFFFFF, w=4)
    for row, cols in enumerate(((0xE2453C, 0xF2994A, 0x9775FA), (0x69DB7C, 0x4DABF7, 0xFFE066))):
        xx = x + 20
        for k, cc in enumerate(cols):
            ww = (w - 60) / 3 * (0.7 + 0.3 * ((k + row) % 2))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(xx, y + 520 + row * 90, ww, 70), 10, 10), fill(cc))
            xx += ww + 10
    px = x + 20 + (w - 40) * (u % 1)
    c.drawLine(px, y + 500, px, y + 720, stroke(0xFFFFFF, 6))
    _ltext(c, "EDITANDO...", x + 30, y + 800, 44, 0xFFFFFF)


def scr_upload(c, x, y, w, h, u, fail=False):
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill(0xF5F6FA))
    _ltext(c, "Enviando vídeo", x + 40, y + 120, 46, 0x221A20)
    k = min(1.0, u * 1.4)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 40, y + 200, w - 80, 50), 25, 25), fill(0xDDE2E8))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 40, y + 200, (w - 80) * k, 50), 25, 25),
                fill(0xE2453C if (fail and k >= 1) else 0x2E9E5B))
    _ltext(c, "%d%%" % int(k * 100), x + 40, y + 330, 60, 0x221A20)
    if k >= 1:
        if fail:
            circle(c, x + w / 2, y + 540, 110, 0xE2453C, w=7)
            c.drawLine(x + w / 2 - 45, y + 495, x + w / 2 + 45, y + 585, stroke(0xFFFFFF, 20))
            c.drawLine(x + w / 2 + 45, y + 495, x + w / 2 - 45, y + 585, stroke(0xFFFFFF, 20))
            _ltext(c, "0 visualizações", x + 70, y + 730, 44, 0x8A8A9A)
        else:
            circle(c, x + w / 2, y + 540, 110, 0x2E9E5B, w=7)
            c.drawPath(poly_path([(x + w / 2 - 50, y + 540), (x + w / 2 - 10, y + 585), (x + w / 2 + 55, y + 490)],
                                 close=False), stroke(0xFFFFFF, 20))
            _ltext(c, "Publicado!", x + 120, y + 730, 56, 0x2E9E5B)


def scr_upload_fail(c, x, y, w, h, u):
    scr_upload(c, x, y, w, h, u, fail=True)


def scr_money(c, x, y, w, h, u):
    """Dream: the views and the balance go up (imagined)."""
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill(0xF5F6FA))
    _ltext(c, "Seu canal", x + 40, y + 110, 50, 0x221A20)
    views = int(120 + 9000 * min(1, u) ** 2)
    _ltext(c, "%s views" % format(views, ",").replace(",", "."), x + 40, y + 200, 44, 0x6B6B7A)
    for k in range(6):
        hh = 60 + k * 50 * min(1, u * 1.5)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 50 + k * 70, y + 600 - hh, 50, hh), 8, 8),
                    fill(0x2E9E5B))
    c.drawLine(x + 30, y + 600, x + w - 30, y + 600, stroke(INK, 4))
    _ltext(c, "Saldo", x + 40, y + 700, 44, 0x6B6B7A)
    _ltext(c, "R$ %d,00" % int(20 + 280 * min(1, u)), x + 40, y + 790, 70, 0x2E9E5B)


def scr_notify(c, x, y, w, h, u):
    """Night: the editor dims, a payment notification slides down."""
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill(0x1E2030))
    c.drawRect(skia.Rect.MakeXYWH(x + 20, y + 140, w - 40, 400), fill(0x3A4A7A))
    _ltext(c, "vídeo 47", x + 40, y + 620, 40, 0x8A8FB0)
    if u > 0:
        k = min(1.0, u / 0.25)
        k = 1 - (1 - k) ** 3
        yy = y - 220 + 260 * k
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 14, yy, w - 28, 200), 30, 30), fill(0xFFFFFF))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 14, yy, w - 28, 200), 30, 30), stroke(INK, 5))
        coin(c, x + 80, yy + 100, 1.2)
        _ltext(c, "Pagamento", x + 140, yy + 75, 30, 0x221A20)
        _ltext(c, "recebido", x + 140, yy + 110, 30, 0x221A20)
        _ltext(c, "+ R$ 12,47", x + 140, yy + 172, 48, 0x2E9E5B)


def comment(c, x, y, txt, k=1.0, color=0xFFFFFF, who=0xE2453C):
    """A mean comment card popping in (k = 0..1 scale)."""
    if k <= 0:
        return
    size = 52
    while font(size, "Montserrat-900.ttf").measureText(txt) + 140 > 960:
        size -= 2
    f = font(size, "Montserrat-900.ttf")
    w = f.measureText(txt) + 140
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    _panel(c, -w / 2, -60, w, 120, 30, color)
    circle(c, -w / 2 + 56, 0, 34, who, w=5)
    c.drawLine(-w / 2 + 40, 10, -w / 2 + 56, -6, stroke(0xFFFFFF, 6))
    c.drawLine(-w / 2 + 72, 10, -w / 2 + 56, -6, stroke(0xFFFFFF, 6))
    c.drawString(txt, -w / 2 + 110, size * 0.32, f, fill(0x221A20))
    c.restore()


def bill_paid(c, x, y, k=1.0, label="CONTA DE LUZ", stamp=0.0):
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.rotate(-6)
    _panel(c, -200, -130, 400, 260, 20, 0xFFFDF2)
    _ltext(c, label, -170, -60, 40, 0x221A20)
    for i in range(3):
        c.drawLine(-170, -10 + i * 40, 150, -10 + i * 40, stroke(0xCFCFCF, 6))
    if stamp > 0:
        s = 1 + 1.5 * (1 - min(1, stamp / 0.15))
        c.scale(s, s)
        c.rotate(-10)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-130, -50, 130, 50), 14, 14), stroke(0x2E9E5B, 10))
        f = font(70, "Montserrat-900.ttf")
        c.drawString("PAGO", -f.measureText("PAGO") / 2, 25, f, fill(0x2E9E5B))
    c.restore()


def quote(c, lines, k=1.0, y=760):
    """Big closing sentence in the middle of the screen."""
    if k <= 0:
        return
    f = font(64, "Montserrat-900.ttf")
    h = 96 * len(lines) + 80
    c.save()
    c.translate(540, y)
    c.scale(0.9 + 0.1 * k, 0.9 + 0.1 * k)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-480, -h / 2, 480, h / 2), 40, 40),
                fill(0x221A20, int(190 * k)))
    for i, ln in enumerate(lines):
        lw = f.measureText(ln)
        yy = -h / 2 + 40 + 72 + i * 96
        c.drawString(ln, -lw / 2, yy, f, fill(0xFFD43B if i >= len(lines) - 2 else 0xFFFFFF, int(255 * k)))
    c.restore()
