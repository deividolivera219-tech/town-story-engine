"""Art for the 'Os animais falam' series: Rex (Beto's dog), the gossiping parrot, paw prints, the
garden gate with padlocks, a brick wall, the cat's food bowl, the bone cake, a ball and a steak. Original art."""
import math

import skia

from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text
from . import scenes2 as S2

FONT = "Montserrat-900.ttf"


def rex(c, x, y, s=1.0, flip=1, wag=0.0, pose="stand", face="happy"):
    """Rex, feet at (x, y): S2.dog. pose stand|lie, face happy|sad."""
    if x < -2000:
        return
    S2.dog(c, x, y, pose, s, face=face, flip=1 if flip >= 0 else -1, wag=wag)


def papagaio(c, x, y, s=1.0, flip=1, ph=0.0):
    """A green parrot on a wooden perch, perch at (x, y). ph bobs the head."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * (1 if flip >= 0 else -1), s)
    shape(c, rrect_path(-160, -14, 320, 28, 12), 0x8B5A3C, w=6)
    c.drawLine(0, 14, 0, 260, stroke(0x8B5A3C, 18))
    bob = 8 * math.sin(ph * 8)
    shape(c, poly_path([(-30, -40), (-90, 120), (-40, 110), (0, -10)]), 0x1C7ED6, w=5)       # tail
    shape(c, ellipse_path(0, -110, 70, 100), 0x37B24D, w=6, k=0.12)
    shape(c, ellipse_path(-20, -100, 40, 70), 0x2B8A3E, w=5)                                # wing
    shape(c, ellipse_path(20, -230 + bob, 62, 58), 0xE03131, w=6, k=0.12)                  # head
    shape(c, poly_path([(60, -250 + bob), (105, -225 + bob), (70, -195 + bob)]), 0xFCC419, w=5)
    shape(c, ellipse_path(30, -240 + bob, 16, 18), 0xFFFFFF, w=4, k=0)
    c.drawCircle(35, -238 + bob, 8, fill(INK))
    for fx in (-20, 20):
        c.drawLine(fx, -15, fx, 5, stroke(0x495057, 8))
    c.restore()


def _paw(c, x, y, r, a):
    c.drawOval(skia.Rect.MakeLTRB(x - r, y - r * 0.8, x + r, y + r * 0.8), fill(0x5C3B1E, a))
    for k in range(4):
        ang = math.radians(-150 + k * 40)
        c.drawCircle(x + math.cos(ang) * r * 1.5, y + math.sin(ang) * r * 1.2, r * 0.38, fill(0x5C3B1E, a))


def pegadas(c, x, y, s=1.0, n=6.0, x2=900.0):
    """Paw prints on the floor from x to x2 (n of them shown, so n can grow over time)."""
    if x < -2000:
        return
    k = int(n)
    for i in range(k):
        u = i / 7.0
        px = x + (x2 - x) * u
        py = y + (14 if i % 2 else -14) * s
        _paw(c, px, py, 18 * s, 200)


def portao(c, x, y, s=1.0, locks=0.0, open=0.0):
    """A garden gate (bars between two brick posts), feet at y; locks 0..3 padlocks pop on; open 0..1 swings it."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for px in (-330, 270):
        shape(c, rrect_path(px, -620, 60, 620, 6), 0xC2552E, w=6)
    c.save()
    c.translate(-270, 0)
    c.scale(1 - 0.8 * open, 1)                                 # swings open around the left post
    c.translate(270, 0)
    shape(c, rrect_path(-270, -540, 540, 24, 8), 0x495057, w=5)
    shape(c, rrect_path(-270, -120, 540, 24, 8), 0x495057, w=5)
    for k in range(9):
        bx = -250 + k * 62
        c.drawLine(bx, -560, bx, 0, stroke(0x343A40, 14))
        shape(c, poly_path([(bx - 14, -560), (bx, -600), (bx + 14, -560)]), 0x343A40, w=3)
    c.restore()
    for i in range(3):
        u = max(0.0, min(1.0, locks - i))
        if u <= 0.01:
            continue
        c.save()
        c.translate(-110 + i * 110, -330)
        c.scale(u, u)
        c.drawArc(skia.Rect.MakeLTRB(-36, -84, 36, -14), 180, 180, False, stroke(0x868E96, 16))
        shape(c, rrect_path(-52, -44, 104, 88, 14), 0xFAB005, w=6)
        c.drawCircle(0, 0, 10, fill(INK))
        c.restore()
    c.restore()


def muro(c, x, y, s=1.0, w=1400.0, h=420.0):
    """Brick wall, feet at y, centred on x."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-w / 2, -h, w, h, 4), 0xC2552E, w=7, k=0.06)
    for r in range(int(h // 60)):
        yy = -h + 60 * (r + 1)
        c.drawLine(-w / 2, yy, w / 2, yy, stroke(0x8F3A1C, 4))
        off = 0 if r % 2 else 60
        for bx in range(int(-w / 2 + off), int(w / 2), 120):
            c.drawLine(bx, yy - 60, bx, yy, stroke(0x8F3A1C, 4))
    shape(c, rrect_path(-w / 2 - 20, -h - 30, w + 40, 34, 6), 0xADB5BD, w=6)
    c.restore()


def pote(c, x, y, s=1.0):
    """The cat's food bowl with 'RAÇÃO', feet at y."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-120, -90), (120, -90), (95, 0), (-95, 0)]), 0x1C7ED6, w=6)
    for k in range(7):
        circle(c, -80 + k * 27, -98 - (k % 2) * 10, 16, 0xA8683A, w=3)
    text(c, "RAÇÃO", 0, -28, 38, 0xFFFFFF, name=FONT)
    c.restore()


def bolo_osso(c, x, y, s=1.0):
    """A cake with a big bone on top, feet at y."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-150, -160, 300, 160, 20), 0xA8683A, w=6, k=0.1)
    shape(c, rrect_path(-160, -180, 320, 50, 24), 0xFFF0F6, w=6)
    c.save()
    c.translate(0, -230)
    c.rotate(-8)
    shape(c, rrect_path(-90, -18, 180, 36, 18), 0xFFFDF2, w=5)
    for ex in (-90, 90):
        for ey in (-18, 18):
            circle(c, ex, ey, 24, 0xFFFDF2, w=5)
    c.restore()
    c.restore()


def bola(c, x, y):
    """A red ball held in the hand."""
    circle(c, x, y - 30, 44, 0xE03131, w=5)
    c.drawArc(skia.Rect.MakeLTRB(x - 44, y - 74, x + 44, y + 14), 200, 80, False, stroke(0xFFFFFF, 8))


def bife(c, x, y, s=1.0):
    """A plate with a steak, centre at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 130, 34), 0xFFFFFF, w=5)
    shape(c, poly_path([(-80, -10), (-40, -55), (60, -50), (90, -15), (40, 10), (-60, 8)], smooth=True),
          0xB0412E, w=5)
    c.drawLine(-30, -30, 40, -30, stroke(0xF4D3A8, 8))
    c.restore()


def osso(c, x, y):
    """A small bone treat held in the hand."""
    c.save()
    c.translate(x, y - 30)
    c.rotate(-30)
    shape(c, rrect_path(-50, -12, 100, 24, 12), 0xFFFDF2, w=5)
    for ex in (-50, 50):
        for ey in (-12, 12):
            circle(c, ex, ey, 16, 0xFFFDF2, w=5)
    c.restore()


def vaso(c, x, y, s=1.0, broken=0.0):
    """A blue flower vase on the floor at (x, y); broken 1 = shards on the floor."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if broken < 0.5:
        for k, col in enumerate((0xFF6B6B, 0xFCC419, 0xF783AC)):
            fx = -50 + 50 * k
            c.drawLine(0, -260, fx, -380, stroke(0x2B8A3E, 8))
            circle(c, fx, -390, 28, col, w=5)
        shape(c, poly_path([(-60, -270), (60, -270), (110, -150), (70, 0), (-70, 0), (-110, -150)], smooth=True),
              0x339AF0, w=7, k=0.15)
        c.drawLine(-90, -150, 90, -150, stroke(0xFFFFFF, 10))
    else:
        for (px, py, r) in ((-120, -20, 20), (-40, -30, -25), (50, -15, 35), (130, -25, -10)):
            c.save()
            c.translate(px, py)
            c.rotate(r)
            shape(c, poly_path([(-40, 15), (0, -30), (45, 15)]), 0x339AF0, w=6)
            c.restore()
        circle(c, 200, -20, 24, 0xFF6B6B, w=5)
        circle(c, -200, -15, 24, 0xFCC419, w=5)
    c.restore()


def peixe(c, x, y, s=1.0, ph=0.0, flip=1):
    """A big orange goldfish, centre at (x, y); ph wiggles the tail."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * (1 if flip >= 0 else -1), s)
    wig = 18 * math.sin(ph * 10)
    shape(c, poly_path([(-170, 0), (-290, -110 + wig), (-260, 0), (-290, 110 + wig)]), 0xFF922B, w=7)
    shape(c, ellipse_path(0, 0, 200, 130), 0xFF922B, w=7, k=0.15)
    shape(c, poly_path([(-40, -120), (40, -190), (80, -115)]), 0xFFA94D, w=6)
    c.drawArc(skia.Rect.MakeLTRB(-40, -110, 60, 110), 100, 160, False, stroke(0xE8590C, 7))
    shape(c, ellipse_path(110, -30, 34, 36), 0xFFFFFF, w=5, k=0)
    c.drawCircle(118, -28, 16, fill(INK))
    c.drawArc(skia.Rect.MakeLTRB(150, 10, 200, 50), 90, 120, False, stroke(INK, 6))
    c.restore()


def colher(c, x, y, s=1.0):
    """A big spoon lying across (x, y) with a tiny cat sitting in it."""
    if x < -2000:
        return
    from . import gato_art as GA
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(40, -22, 300, 34, 16), 0xCED4DA, w=6)
    shape(c, ellipse_path(-60, -20, 120, 60), 0xDEE2E6, w=7, k=0.1)
    GA.gato(c, -60, -10, 0.28, flip=1, happy=1.0)
    c.restore()


def botao(c, x, y, s=1.0, col=0xE03131, txt="", press=0.0, glow=0.0):
    """A big arcade button on a pedestal, feet at (x, y); press 0..1 pushes it down; txt on the pedestal."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.01:
        c.drawCircle(0, -330, 200, fill(int(col), int(90 * glow)))
    shape(c, rrect_path(-110, -260, 220, 260, 14), 0x495057, w=7, k=0.1)
    shape(c, ellipse_path(0, -260, 150, 40), 0x868E96, w=7)
    dy = 40 * press
    shape(c, rrect_path(-110, -330 + dy, 220, 70 - dy, 30), int(col), w=7, k=0.2)
    shape(c, ellipse_path(0, -330 + dy, 110, 34), int(col), w=7, k=0.25)
    c.drawOval(skia.Rect.MakeLTRB(-60, -350 + dy, -10, -335 + dy), fill(0xFFFFFF, 150))
    if txt:
        text(c, txt, 0, -110, 46, 0xFFFFFF, name=FONT)
    c.restore()


def notas(c, x, y, s=1.0, n=0.0, ph=0.0):
    """A pile of green money notes at (x, y) that grows with n (0..1), plus notes falling while ph runs."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(int(30 * n)):
        px = ((k * 137) % 520) - 260
        py = -((k * 53) % (30 + 260 * n))
        c.save()
        c.translate(px * (0.4 + 0.6 * (1 - py / -300)), py)
        c.rotate((k * 41) % 60 - 30)
        shape(c, rrect_path(-60, -26, 120, 52, 6), 0x51CF66, w=4, k=0.1)
        text(c, "$", 0, 12, 34, 0x2B8A3E, name=FONT)
        c.restore()
    if ph > 0:
        for k in range(10):
            fx = ((k * 211) % 900) - 450
            fy = -1400 + ((ph * 700 + k * 173) % 1400)
            c.save()
            c.translate(fx, fy)
            c.rotate((ph * 200 + k * 50) % 360)
            shape(c, rrect_path(-60, -26, 120, 52, 6), 0x51CF66, w=4, k=0.1)
            text(c, "$", 0, 12, 34, 0x2B8A3E, name=FONT)
            c.restore()
    c.restore()


def porta_cor(c, x, y, s=1.0, col=0xFAB005, open=0.0, txt="", glow=0.0):
    """A tall coloured door in a frame, feet at (x, y); open 0..1 swings it; glow 0..1 a halo; txt on a sign above."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.01:
        c.drawCircle(0, -420, 420, fill(int(col), int(80 * glow)))
    shape(c, rrect_path(-230, -820, 460, 820, 6), 0x495057, w=8)
    c.drawRect(skia.Rect.MakeLTRB(-200, -790, 200, 0), fill(0xFFF9DB if open > 0.01 else 0x212529))
    wd = 400 * (1 - 0.8 * open)
    shape(c, rrect_path(-200, -790, wd, 790, 4), int(col), w=7, k=0.15)
    if open < 0.5:
        for yy in (-720, -380):
            c.drawRect(skia.Rect.MakeLTRB(-150, yy, 150, yy + 280), stroke(INK, 5))
        circle(c, 150, -400, 22, 0xF1F3F5, w=5)
    if txt:
        shape(c, rrect_path(-200, -960, 400, 110, 16), 0xFFFFFF, w=6)
        text(c, txt, 0, -885, 54, INK, name=FONT)
    c.restore()


def bone(c, x, y, s=1.0, rot=0.0):
    """A red baseball cap, centre at (x, y); rot spins it (degrees)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, ellipse_path(70, 10, 110, 26), 0xC92A2A, w=6)
    p = skia.Path()
    p.moveTo(-110, 20)
    p.cubicTo(-110, -110, 110, -110, 110, 20)
    p.close()
    shape(c, p, 0xE03131, w=6, k=0.2)
    circle(c, 0, -78, 12, 0xC92A2A, w=4)
    c.restore()


def piscina(c, x, y, s=1.0, ph=0.0):
    """A round blue pool seen from the front, rim at y, with a float ring bobbing on ph."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 520, 130), 0xDEE2E6, w=8)
    shape(c, ellipse_path(0, 0, 470, 105), 0x4DABF7, w=5, k=0.1)
    for k in range(3):
        c.drawArc(skia.Rect.MakeLTRB(-300 + 220 * k, -30, -200 + 220 * k, 10), 200, 140, False, stroke(0xFFFFFF, 6))
    by = 8 * math.sin(ph * 4)
    shape(c, ellipse_path(180, -10 + by, 80, 32), 0xFF6B6B, w=6)
    shape(c, ellipse_path(180, -14 + by, 38, 14), 0x4DABF7, w=4)
    c.restore()


def testa(c, x, y, s=1.0, txt="", a=1.0):
    """Words written on a forehead in black marker, centred at (x, y), shrunk to fit 170 px."""
    if x < -2000 or not txt or a <= 0.01:
        return
    from .gfx import font
    size = min(34.0, 34.0 * 170 / max(1.0, font(34, FONT).measureText(txt)))
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    text(c, txt, 0, size * 0.35, size, INK, name=FONT, outline=3, ink=0xFFFFFF)
    c.restore()


def coracao(c, x, y, s=1.0, split=0.0):
    """A big red heart centred at (x, y); split 0..1 cracks it and pulls the halves apart."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for side in (-1, 1):
        c.save()
        c.translate(side * 60 * split, 30 * split)
        c.rotate(side * 18 * split)
        p = skia.Path()
        p.moveTo(0, -60)
        p.cubicTo(side * 20, -130, side * 160, -120, side * 150, -20)
        p.cubicTo(side * 140, 50, side * 40, 100, 0, 150)
        p.lineTo(side * 25 * (split > 0.01), 40)
        p.lineTo(-side * 20 * (split > 0.01), -10)
        p.close()
        shape(c, p, 0xFA5252, w=7, k=0.2)
        c.restore()
    c.restore()
