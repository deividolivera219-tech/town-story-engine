"""More illustrated places and props for "fortes": party, stage (spotlight), elevator, driveway, bedroom, dusk street."""
import math
import random
import skia
from . import scenes as S
from .scenes import FLOOR, X0, X1, _rect, _vgrad, _cloud, _window, _bush, _tree, _lamp, _house
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, shade, col, circle, capsule, text
from . import character as ch


# ============================================================================ PARTY (backyard)
def party(c):
    _vgrad(c, X0, -600, X1, 1300, 0x7FCBF2, 0xDDF3FB)
    for (x, y, s) in ((120, 180, 1.0), (760, 90, 0.8), (1380, 240, 1.0), (-380, 260, 0.9)):
        _cloud(c, x, y, s)
    for (x, r, colr) in ((-200, 520, 0xA6D89A), (700, 640, 0x93CD86), (1500, 520, 0xA6D89A)):
        c.drawCircle(x, 1250 + r * 0.4, r, fill(colr))
    _house(c, -620, 1180, 520, 480, 0xF6D6A8, 0xD9534F)
    _tree(c, 1450, 1200, 1.2)
    # wooden fence
    for x in range(-600, 1700, 70):
        shape(c, rrect_path(x, 960, 62, 300, 8), 0xC98B55, w=5, k=0.1)
    shape(c, rrect_path(-600, 1030, 2300, 22, 4), 0xA66A3F, w=4)
    # banner
    shape(c, rrect_path(250, 520, 580, 150, 20), 0x7B5CD6, w=7, k=0.12)
    text(c, "FESTA!", 540, 630, 112, 0xFFE066, outline=10)
    # bunting
    for row, (y0, sag) in enumerate(((380, 90), (740, 60))):
        pts = [(x, y0 + sag * math.sin(math.pi * (x + 600) / 2300) ** 2) for x in range(-600, 1701, 60)]
        pth = skia.Path()
        pth.moveTo(*pts[0])
        for p in pts[1:]:
            pth.lineTo(*p)
        c.drawPath(pth, stroke(INK, 4))
        for k, (x, y) in enumerate(pts[:-1]):
            colr = [0xE2453C, 0xF2C94C, 0x3C8FE2, 0x4CB050, 0xE8457A, 0x7B5CD6][(k + row) % 6]
            shape(c, poly_path([(x + 5, y), (x + 55, y + 4), (x + 30, y + 60)]), colr, w=4, k=0.1)
    # balloon bunches on the fence
    for bx in (-300, 1250):
        for k, (dx, dy) in enumerate(((-40, 0), (40, -10), (0, -60), (-60, -80), (60, -90))):
            c.drawLine(bx, 1000, bx + dx, 860 + dy, stroke(INK, 3))
            ch._balloon(c, bx + dx, 840 + dy, 42, ch.BALLOON[k])
    # party table with cake + pizza boxes + cups
    shape(c, rrect_path(160, 1130, 760, 40, 10), 0xF7A8C4, w=6, k=0.08)
    for k in range(8):
        shape(c, poly_path([(160 + k * 95, 1168), (255 + k * 95, 1168), (207 + k * 95, 1215)]), 0xF7A8C4, w=4)
    for leg in (200, 860):
        shape(c, rrect_path(leg, 1165, 24, 160, 6), 0xFFFFFF, w=5)
    S.cake(c, 420, 1132, 0.95)
    for k, colr in enumerate((0xE2453C, 0x3C8FE2, 0x4CB050, 0xF2C94C)):
        shape(c, poly_path([(600 + k * 50, 1132), (640 + k * 50, 1132), (634 + k * 50, 1070), (606 + k * 50, 1070)]),
              colr, w=4)
    shape(c, rrect_path(220, 1100, 140, 32, 6), 0xC98B55, w=5)
    # gifts + speaker
    for (x, w, h, colr, rib) in ((1000, 110, 90, 0x3C8FE2, 0xF2C94C), (1110, 80, 120, 0xE8457A, 0xFFFFFF)):
        shape(c, rrect_path(x, 1330 - h, w, h, 6), colr, w=5, k=0.1)
        c.drawLine(x + w / 2, 1330 - h, x + w / 2, 1330, stroke(rib, 12))
    shape(c, rrect_path(-260, 1110, 150, 230, 14), 0x2E3240, w=6)
    for yy, r in ((1170, 36), (1270, 48)):
        circle(c, -185, yy, r, 0x555B66, w=5)
    # lawn
    _vgrad(c, X0, 1320, X1, 2400, 0x7CC66A, 0x5DAE54)
    c.drawLine(X0, 1320, X1, 1320, stroke(INK, 6))
    rnd = random.Random(7)
    for _ in range(160):
        x, y = rnd.uniform(X0, X1), rnd.uniform(1360, 2300)
        c.drawLine(x, y, x - 6, y - 18, stroke(0x4E9A45, 4))
    for _ in range(40):                                        # confetti
        x, y = rnd.uniform(X0, X1), rnd.uniform(1400, 2300)
        c.drawRect(skia.Rect.MakeXYWH(x, y, 14, 8), fill(rnd.choice(ch.BALLOON)))


# ============================================================================ STAGE (black + spotlight)
def stage(c):
    _rect(c, X0, -800, X1, 2600, 0x15121C)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -200), skia.Point(0, FLOOR)],
                                               [col(0xFFF6D8, 40), col(0xFFF6D8, 150)]))
    c.drawPath(poly_path([(470, -400), (610, -400), (900, FLOOR), (180, FLOOR)]), p)
    c.drawOval(skia.Rect.MakeLTRB(150, FLOOR - 70, 930, FLOOR + 90), fill(0xFFF6D8, 120))
    _rect(c, X0, FLOOR + 10, X1, 2600, 0x2A2030)
    for x in range(-600, 1700, 140):
        c.drawLine(x, FLOOR + 10, x, 2600, stroke(0x1E1824, 5))
    for k in range(30):
        rnd = random.Random(k)
        c.drawCircle(rnd.uniform(X0, X1), rnd.uniform(-600, 1200), rnd.uniform(1.5, 3.5), fill(0xFFFFFF, 90))


# ============================================================================ ELEVATOR
def _elevator(c, dark=False):
    wall, wall2 = (0xC7CCD6, 0xA9B0BD) if not dark else (0x4A4F63, 0x3A3E50)
    _vgrad(c, X0, -400, X1, FLOOR, wall, wall2)
    for x in (-200, 1280):                                        # side wall seams
        c.drawLine(x, -400, x, FLOOR, stroke(INK, 6))
    # brushed steel panels
    for x in range(-560, 1700, 200):
        c.drawLine(x, -300, x, FLOOR - 20, stroke(shade(wall, 0.25), 3))
    # doors
    dc = 0xD7DCE4 if not dark else 0x5A6075
    shape(c, rrect_path(110, 300, 860, FLOOR - 300, 8), shade(dc, -0.25), w=7)
    for x0 in (130, 545):
        shape(c, rrect_path(x0, 320, 405, FLOOR - 320, 4), dc, w=6, k=0.12)
    c.drawLine(540, 320, 540, FLOOR, stroke(INK, 7))
    # floor display
    shape(c, rrect_path(410, 150, 260, 120, 14), 0x1E1E26, w=6)
    text(c, "3", 540, 248, 96, 0xFF5A4A if not dark else 0xFF8A4A)
    c.drawPath(poly_path([(480, 190), (505, 165), (530, 190)]), fill(0x5AE06A))
    # ceiling light
    light = 0xFFF8E0 if not dark else 0x6E6A55
    shape(c, rrect_path(200, -180, 680, 60, 20), light, w=6, k=0.04)
    # handrail
    shape(c, rrect_path(-560, 1090, 640, 22, 11), 0xE8ECF2, w=5)
    shape(c, rrect_path(1000, 1090, 640, 22, 11), 0xE8ECF2, w=5)
    # button panel on the right
    shape(c, rrect_path(1050, 700, 170, 360, 16), 0x8F96A3 if not dark else 0x50566A, w=6, k=0.12)
    for k in range(5):
        for j in range(2):
            circle(c, 1100 + j * 70, 760 + k * 60, 22, 0xF2F2F2 if not dark else 0x8A8A96, w=5, k=0.1)
            text(c, str(k * 2 + j + 1), 1100 + j * 70, 772 + k * 60, 30, INK)
    # floor
    _rect(c, X0, FLOOR, X1, 2400, 0x8A8F9C if not dark else 0x343849)
    for i in range(-10, 24):
        for j in range(0, 14):
            if (i + j) % 2 == 0:
                x, y = i * 110 - j * 20, FLOOR + j * 90
                c.drawPath(poly_path([(x, y), (x + 110, y), (x + 90, y + 90), (x - 20, y + 90)]),
                           fill(0x777C8A if not dark else 0x2B2E3D))
    c.drawLine(X0, FLOOR, X1, FLOOR, stroke(INK, 7))
    if dark:
        for (cx, cy, sx) in ((-200, -400, 1), (1280, -400, -1), (110, 300, 1), (970, 300, -1)):
            for a in range(0, 91, 18):
                r = math.radians(a)
                c.drawLine(cx, cy, cx + sx * math.cos(r) * 220, cy + math.sin(r) * 220, stroke(0xDADADA, 3, 200))
            for rr in (70, 130, 190):
                pth = skia.Path()
                pts = [(cx + sx * math.cos(math.radians(a)) * rr, cy + math.sin(math.radians(a)) * rr)
                       for a in range(0, 91, 18)]
                pth.moveTo(*pts[0])
                for p0, p1 in zip(pts, pts[1:]):
                    pth.quadTo((p0[0] + p1[0]) / 2 - sx * 8, (p0[1] + p1[1]) / 2 - 8, *p1)
                c.drawPath(pth, stroke(0xDADADA, 3, 200))


def elevator(c):
    _elevator(c, False)


def elevator_dark(c):
    _elevator(c, True)


# ============================================================================ DRIVEWAY (Beto's house)
def driveway(c):
    _vgrad(c, X0, -600, X1, 1300, 0x86CFF2, 0xE2F4FB)
    for (x, y, s) in ((300, 160, 1.0), (1100, 260, 0.9), (-300, 220, 0.8)):
        _cloud(c, x, y, s)
    # Beto's house (light purple) + garage
    shape(c, rrect_path(-560, 640, 900, 720, 6), 0xD9CCF2, w=7, k=0.06)
    shape(c, poly_path([(-620, 644), (-110, 280), (400, 644)]), 0x6E5AAE, w=7, k=0.12)
    _window(c, -470, 760, 200, 210, curtain=0xFFD166)
    _window(c, 40, 760, 200, 210, curtain=0xFFD166)
    shape(c, rrect_path(-200, 1040, 160, 320, 10), 0x8B5A3C, w=7)
    shape(c, rrect_path(420, 820, 560, 540, 6), 0xE8E2F6, w=7, k=0.05)
    shape(c, rrect_path(460, 900, 480, 460, 6), 0xF4F4F8, w=6, k=0.05)
    for k in range(6):
        c.drawLine(460, 960 + k * 70, 940, 960 + k * 70, stroke(0xC9C9D6, 5))
    shape(c, poly_path([(400, 824), (700, 640), (1000, 824)]), 0x6E5AAE, w=7, k=0.12)
    # dog house
    shape(c, rrect_path(1100, 1150, 300, 220, 8), 0xE2453C, w=7, k=0.1)
    shape(c, poly_path([(1070, 1155), (1250, 1010), (1430, 1155)]), 0x8B5A3C, w=7, k=0.1)
    shape(c, rrect_path(1195, 1240, 110, 130, 50), 0x2E2030, w=5)
    shape(c, rrect_path(1170, 1170, 160, 50, 8), 0xFFF3D6, w=5)
    text(c, "REX", 1250, 1210, 44, 0x8B5A3C)
    circle(c, 1380, 1380, 40, 0xC0C6D0, w=6)       # food bowl
    S.bread_loaf(c, 1380, 1365, 0.4)
    _bush(c, -560, 1360, 1.0)
    _bush(c, 360, 1360, 0.7)
    # driveway + lawn
    _vgrad(c, X0, 1360, X1, 2400, 0x7CC66A, 0x5DAE54)
    shape(c, poly_path([(420, 1360), (980, 1360), (1300, 2400), (100, 2400)]), 0xCFC8BC, w=6, k=0.05)
    c.drawLine(X0, 1360, 420, 1360, stroke(INK, 6))
    c.drawLine(980, 1360, X1, 1360, stroke(INK, 6))


# ============================================================================ BEDROOM
def bedroom(c):
    _vgrad(c, X0, -400, X1, FLOOR, 0xBFE3D9, 0xA9D6C9)
    for x in range(-600, 1700, 90):                            # wallpaper stripes
        c.drawRect(skia.Rect.MakeLTRB(x, -400, x + 40, FLOOR), fill(0xFFFFFF, 35))
    # sky + street outside the window (the wall with the hole is a prop drawn over it)
    _vgrad(c, 560, 360, 1080, 900, 0x8FD3F5, 0xDDF3FB)
    _cloud(c, 700, 470, 0.6)
    _tree(c, 960, 960, 0.8)
    # bed
    shape(c, rrect_path(-560, 1150, 520, 260, 20), 0x3C8FE2, w=7, k=0.1)
    shape(c, rrect_path(-560, 1080, 140, 330, 20), 0x8B5A3C, w=7)
    shape(c, rrect_path(-400, 1110, 200, 80, 30), 0xFFFFFF, w=6, k=0.05)
    # desk + lamp + posters
    shape(c, rrect_path(1180, 1150, 420, 40, 8), 0xA66A3F, w=6)
    for leg in (1200, 1560):
        shape(c, rrect_path(leg, 1185, 22, 270, 6), 0x8B5A3C, w=5)
    shape(c, rrect_path(1260, 980, 140, 160, 10), 0x2E3240, w=6)
    shape(c, rrect_path(1275, 995, 110, 110, 6), 0x7FD1C7, w=4)
    shape(c, rrect_path(-500, 500, 260, 340, 10), 0xFFF3D6, w=6)
    text(c, "SUPER", -370, 600, 54, 0xE2453C)
    circle(c, -370, 720, 70, 0xF2C94C, w=6)
    text(c, "★", -370, 750, 80, 0xE2453C)
    # rug + floor
    _rect(c, X0, FLOOR, X1, 2400, 0xC99A6B)
    for y in range(FLOOR, 2400, 70):
        c.drawLine(X0, y, X1, y, stroke(0xB0845A, 4))
    c.drawLine(X0, FLOOR, X1, FLOOR, stroke(INK, 7))
    c.drawOval(skia.Rect.MakeLTRB(-50, FLOOR + 80, 1130, FLOOR + 380), fill(0xE86A7A))
    c.drawOval(skia.Rect.MakeLTRB(-50, FLOOR + 80, 1130, FLOOR + 380), stroke(INK, 6))
    c.drawOval(skia.Rect.MakeLTRB(80, FLOOR + 130, 1000, FLOOR + 330), stroke(0xFFFFFF, 6))


def bedroom_wall(c, x=0, y=0):
    """Front wall piece with the open window hole (so someone can stand outside it)."""
    pth = skia.Path()
    pth.setFillType(skia.PathFillType.kEvenOdd)
    pth.addRect(skia.Rect.MakeLTRB(X0, -400, X1, FLOOR))
    pth.addRect(skia.Rect.MakeLTRB(560, 360, 1080, 900))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -400), skia.Point(0, FLOOR)],
                                               [col(0xBFE3D9), col(0xB2DCCF)]))
    c.drawPath(pth, p)
    for x in range(-600, 1700, 90):
        cl = skia.Path()
        cl.setFillType(skia.PathFillType.kEvenOdd)
        cl.addRect(skia.Rect.MakeLTRB(x, -400, x + 40, FLOOR))
        c.save()
        c.clipPath(pth, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(x, -400, x + 40, FLOOR), fill(0xFFFFFF, 35))
        c.restore()
    shape(c, rrect_path(540, 340, 560, 30, 6), 0xFFFFFF, w=6, k=0.03)
    shape(c, rrect_path(540, 890, 560, 40, 6), 0xFFFFFF, w=6, k=0.03)
    for xx in (540, 1070):
        shape(c, rrect_path(xx, 340, 30, 580, 6), 0xFFFFFF, w=6, k=0.03)
    for xx, s in ((500, 1), (1080, -1)):                      # curtains
        shape(c, poly_path([(xx, 330), (xx + s * 70, 330), (xx + s * 40, 940), (xx - s * 10, 940)]), 0xFF8FA3, w=5)
    # mirror on the wall (left)
    shape(c, rrect_path(80, 330, 330, 560, 150), 0xE0B04A, w=7, k=0.15)
    shape(c, rrect_path(105, 355, 280, 510, 130), 0xCFE9F3, w=5, k=0.15)
    c.drawLine(170, 470, 230, 400, stroke(0xFFFFFF, 14, 150))


def mirror_frame(c, cx, cy, w=760, h=1100):
    """Big golden mirror frame used for the 'in the mirror' shots (drawn in front)."""
    out = skia.Path()
    out.setFillType(skia.PathFillType.kEvenOdd)
    out.addRect(skia.Rect.MakeLTRB(cx - 2000, cy - 2000, cx + 2000, cy + 2000))
    out.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 120, 120))
    c.drawPath(out, fill(0xBFE3D9))
    ring = skia.Path()
    ring.setFillType(skia.PathFillType.kEvenOdd)
    ring.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - w / 2 - 40, cy - h / 2 - 40, cx + w / 2 + 40,
                                                          cy + h / 2 + 40), 150, 150))
    ring.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 120, 120))
    # redraw: wall around, then the gold ring on top
    c.drawPath(out, fill(0xBFE3D9))
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeLinear([skia.Point(cx - w, cy - h), skia.Point(cx + w, cy + h)],
                                               [col(0xF6D36B), col(0xC9902E)]))
    c.drawPath(ring, g)
    c.drawPath(ring, stroke(INK, 8))
    c.drawLine(cx - w / 2 + 60, cy - h / 2 + 200, cx - w / 2 + 200, cy - h / 2 + 60, stroke(0xFFFFFF, 18, 120))


# ============================================================================ DUSK STREET
def street_dusk(c):
    S.street(c)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -600), skia.Point(0, 2400)],
                                               [col(0x3A2A6E, 150), col(0xFF8A5B, 90), col(0x2A2440, 150)]))
    c.drawRect(skia.Rect.MakeLTRB(X0 - 200, -800, X1 + 200, 2600), p)
    for x in (60, 1000):
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, 1330 - 445), 260,
                                                   [col(0xFFE9A3, 160), col(0xFFE9A3, 0)]))
        c.drawCircle(x, 1330 - 445, 260, g)


S.SCENES.update(party=party, stage=stage, elevator=elevator, elevator_dark=elevator_dark, driveway=driveway,
                bedroom=bedroom, street_dusk=street_dusk)


# ============================================================================ props
def dog(c, x, y, pose="stand", s=1.0, buff=0.0, push=0.0, face="happy", flip=1, wag=0.0):
    """Cartoon dog, side view. pose: stand | lie | plank. push 0..1 = push-up depth."""
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    fur, dark, belly = 0xD99A5B, 0xA8683A, 0xF4D3A8
    bw = 1 + 0.45 * buff
    c.drawOval(skia.Rect.MakeLTRB(-170, -12, 170, 12), fill(0x000000, 50))
    if pose == "lie":
        shape(c, rrect_path(-150, -90, 300, 90, 45), fur, k=0.12)
        for lx in (-110, 60):
            shape(c, rrect_path(lx, -34, 90, 34, 17), fur)
        _dog_head(c, 150, -80, face, fur, dark, droop=True)
        capsule(c, -150, -50, -230, -40, 26, fur)
    else:
        lift = 0 if pose == "stand" else -40 + 50 * push
        body_y = -150 if pose == "stand" else -110 + 50 * push
        ang = 0 if pose == "stand" else -8 + 8 * push
        c.save()
        c.rotate(ang)
        # tail
        tw = math.sin(wag * 20) * 25
        capsule(c, -140, body_y - 10, -210, body_y - 70 + tw, 24, fur)
        # back legs
        for lx in (-110, -70):
            capsule(c, lx, body_y + 20, lx - (20 if pose == "plank" else 0), -10, 34 * bw, dark if lx < -90 else fur)
        shape(c, rrect_path(-160, body_y - 60 * bw, 320, 120 * bw, 60 * bw), fur, k=0.12)
        c.drawOval(skia.Rect.MakeXYWH(-90, body_y - 10, 180, 60 * bw), fill(belly, 200))
        # front legs (bend for push-ups)
        for lx in (80, 120):
            if pose == "plank":
                ex, ey = lx + 30, body_y + 50 - 30 * (1 - push)
                capsule(c, lx, body_y + 10, ex, ey, 36 * bw, fur)
                capsule(c, ex, ey, lx + 40, -10, 32 * bw, fur)
            else:
                capsule(c, lx, body_y + 20, lx, -10, 34 * bw, fur if lx > 90 else dark)
        if buff > 0.3:
            for lx in (95, -90):
                circle(c, lx, body_y + 30, 30 * bw, fur)
        _dog_head(c, 170, body_y - 70, face, fur, dark)
        if pose == "plank":
            shape(c, rrect_path(150, body_y - 145, 110, 26, 12), 0xE2453C, w=5)   # sweatband
        c.restore()
    c.restore()


def _dog_head(c, x, y, face, fur, dark, droop=False):
    shape(c, ellipse_path(x, y, 80, 70), fur, k=0.1)
    shape(c, ellipse_path(x + 60, y + 25, 50, 34), 0xF4D3A8, k=0.08)
    circle(c, x + 100, y + 12, 15, 0x2B2230, w=0)
    ear = poly_path([(x - 60, y - 40), (x - 20, y - 70), (x - 30, y + 40 if droop else y + 10)])
    shape(c, ear, dark)
    if face in ("weak", "sad"):
        c.drawLine(x + 5, y - 15, x + 35, y - 12, stroke(INK, 6))
        pth = skia.Path()
        pth.moveTo(x + 60, y + 50)
        pth.quadTo(x + 75, y + 40, x + 92, y + 50)
        c.drawPath(pth, stroke(INK, 5))
    else:
        shape(c, ellipse_path(x + 20, y - 14, 16, 19), 0xFFFFFF, w=4, k=0)
        c.drawCircle(x + 25, y - 12, 8, fill(0x2B2230))
        if face == "effort":
            c.drawLine(x + 2, y - 44, x + 38, y - 34, stroke(INK, 6))
            shape(c, rrect_path(x + 48, y + 38, 48, 20, 8), 0xFFFFFF, w=4, k=0)
        else:
            shape(c, ellipse_path(x + 72, y + 52, 16, 20), 0xE86A7A, w=4, k=0.1)     # tongue
            pth = skia.Path()
            pth.moveTo(x + 50, y + 40)
            pth.quadTo(x + 72, y + 54, x + 96, y + 40)
            c.drawPath(pth, stroke(INK, 5))


def iv_stand(c, x, y, s=1.0, tube_to=None):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-8, -560, 16, 560, 8), 0xC0C6D0, w=5)
    shape(c, rrect_path(-80, -20, 160, 20, 10), 0x8A929E, w=5)
    shape(c, rrect_path(-70, -560, 140, 14, 7), 0xC0C6D0, w=5)
    shape(c, rrect_path(-60, -540, 80, 120, 24), 0xDDF2F8, w=6, k=0.08)
    c.drawRect(skia.Rect.MakeLTRB(-52, -480, 12, -430), fill(0xBFE6F5))
    text(c, "SORO", -20, -490, 22, INK)
    c.restore()
    if tube_to:
        pth = skia.Path()
        pth.moveTo(x - 20 * s, y - 420 * s)
        pth.cubicTo(x - 40 * s, y - 200 * s, tube_to[0] + 80, tube_to[1] - 200, tube_to[0], tube_to[1])
        c.drawPath(pth, stroke(INK, 7))
        c.drawPath(pth, stroke(0xE8F6FB, 3))


def grape(c, x, y, s=1.0):
    circle(c, x, y, 13 * s, 0x8E44AD, w=4, k=0.2)
    c.drawLine(x, y - 13 * s, x + 4 * s, y - 24 * s, stroke(0x4E9A45, 4))


def pizza_slice(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, poly_path([(-50, -20), (60, -20), (0, 90)]), 0xF7C65A, w=5, k=0.1)
    shape(c, rrect_path(-58, -34, 126, 26, 12), 0xD9944A, w=5)
    for (px, py) in ((0, 10), (18, 40), (-14, 30)):
        circle(c, px, py, 9, 0xE2453C, w=3)
    c.restore()


def pizza_box(c, x, y, s=1.0, open_=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-150, -40, 300, 40, 6), 0xE7D4B0, w=6, k=0.06)
    if open_ > 0.5:
        shape(c, rrect_path(-150, -260, 300, 220, 6), 0xF4E6CC, w=6, k=0.06)
        text(c, "PIZZA", 0, -140, 58, 0xE2453C)
        circle(c, 0, -32, 0, 0xFFFFFF, w=0)
        shape(c, ellipse_path(0, -45, 135, 22), 0xF7C65A, w=5)
        for px in (-80, -20, 40, 95):
            circle(c, px, -48, 10, 0xE2453C, w=3)
    c.restore()


def bird(c, x, y, s=1.0, flap=0.0, flip=1):
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    a = math.sin(flap * 30) * 40
    shape(c, ellipse_path(0, 0, 46, 38), 0x5BB6E9, k=0.12)
    c.save()
    c.rotate(-a)
    shape(c, ellipse_path(-10, -30, 34, 16), 0x3C8FE2)
    c.restore()
    shape(c, poly_path([(40, -6), (78, 4), (40, 16)]), 0xF2A93C, w=5)
    shape(c, ellipse_path(16, -12, 11, 13), 0xFFFFFF, w=4, k=0)
    c.drawCircle(20, -11, 6, fill(INK))
    c.restore()


def bulb(c, x, y, s=1.0):
    shape(c, ellipse_path(x, y, 60 * s, 66 * s), 0xFFE066, k=0.15)
    shape(c, rrect_path(x - 28 * s, y + 52 * s, 56 * s, 40 * s, 8 * s), 0x9AA0AA)
    for a in range(-150, -20, 30):
        r = math.radians(a)
        c.drawLine(x + math.cos(r) * 90 * s, y + math.sin(r) * 90 * s, x + math.cos(r) * 130 * s,
                   y + math.sin(r) * 130 * s, stroke(0xFFE066, 10))


def rain(c, u, x=0, y=0, s=1.0):
    rnd = random.Random(1)
    for i in range(120):
        sx = rnd.uniform(-100, 1180)
        sy = (rnd.uniform(0, 2000) + u * 9000 * rnd.uniform(0.8, 1.2)) % 2000 - 40
        c.drawLine(sx, sy, sx - 10, sy + 50, stroke(0xCFE6FF, 4, 150))
