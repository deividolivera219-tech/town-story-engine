"""Drawings for 'Beto tem um gato que quer matar o Claude': the cat and Claude (a friendly floating helper robot)."""
import math

import skia

from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle

CAT = 0xF29A3A          # orange tabby
CAT_D = 0xC86F1E
CAT_L = 0xFFE3C2


def gato(c, x, y, s=1.0, flip=1, mouth=0.0, eyes=0.0, angry=0.0, run=0.0, ph=0.0, tail=0.0, happy=0.0, fur=0.0, roupa=None):
    """The cat standing on four legs, seen from the side, head turned to the camera.
    mouth 0..1 (open, screaming), eyes 0..1 (wide open), angry 0..1 (brows), run 0..1 (legs cycling, from ph),
    happy 1: closed smiling eyes and a heart; fur 1: fur standing up; roupa(c): clothes over the body, under the head."""
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    k = math.sin(ph * 22) * run
    # tail
    tw = math.sin(ph * 6) * 20 + tail * 30
    tp = skia.Path()
    tp.moveTo(-150, -150)
    tp.cubicTo(-260, -170 - tw, -250, -330 - tw, -200 - tw * 0.5, -380 - fur * 30)
    c.drawPath(tp, stroke(INK, 46))
    c.drawPath(tp, stroke(CAT, 32))
    # legs
    for lx, sd in ((-110, 1), (-60, -1), (70, 1), (120, -1)):
        a = k * 30 * sd
        c.save()
        c.translate(lx, -90)
        c.rotate(a)
        shape(c, rrect_path(-20, -10, 40, 100, 18), CAT if sd > 0 else CAT_D, w=6)
        shape(c, ellipse_path(4, 88, 26, 14), CAT_L, w=5)
        c.restore()
    # body
    body = rrect_path(-180, -230, 340, 160, 80)
    shape(c, body, CAT, w=7)
    for j in range(3):
        c.drawLine(-120 + j * 70, -225, -100 + j * 70, -180, stroke(CAT_D, 12))
    if fur > 0.02:
        for j in range(9):
            fx = -160 + j * 38
            c.drawPath(poly_path([(fx, -222), (fx + 12, -222 - 40 * fur), (fx + 24, -222)]), fill(CAT))
            c.drawPath(poly_path([(fx, -222), (fx + 12, -222 - 40 * fur), (fx + 24, -222)]), stroke(INK, 4))
    shape(c, ellipse_path(40, -120, 90, 40), CAT_L, w=0)
    if roupa:
        roupa(c)
    # head (always faces the camera: undo the flip)
    c.save()
    c.translate(140, -280)
    c.scale(flip, 1)
    R = 130
    for sx in (-1, 1):                                                     # ears
        ear = poly_path([(sx * 40, -R + 30), (sx * 120, -R - 70 - fur * 20), (sx * 125, -R + 60)])
        shape(c, ear, CAT, w=7)
        shape(c, poly_path([(sx * 62, -R + 34), (sx * 110, -R - 34), (sx * 112, -R + 50)]), 0xFFB6C1, w=0)
    shape(c, ellipse_path(0, 0, R * 1.15, R), CAT, w=7)
    for sx in (-1, 1):
        c.drawLine(sx * 40, -R + 10, sx * 30, -R + 50, stroke(CAT_D, 10))
    shape(c, ellipse_path(0, 50, 80, 50), CAT_L, w=0)
    # eyes
    if happy > 0.5:
        for sx in (-1, 1):
            c.drawArc(skia.Rect.MakeLTRB(sx * 55 - 30, -40, sx * 55 + 30, 10), 200, 140, False, stroke(INK, 9))
        for sx in (-1, 1):
            c.drawCircle(sx * 95, 30, 20, fill(0xFF8FA3, 150))
    else:
        er = 30 + 22 * eyes
        for sx in (-1, 1):
            shape(c, ellipse_path(sx * 55, -15, er * 0.9, er), 0xFFFFFF, w=6)
            pr = er * (0.62 - 0.32 * eyes)
            c.drawOval(skia.Rect.MakeLTRB(sx * 55 - pr * 0.45, -15 - pr, sx * 55 + pr * 0.45, -15 + pr), fill(INK))
            c.drawCircle(sx * 55 + er * 0.25, -15 - er * 0.35, er * 0.16, fill(0xFFFFFF))
            if eyes > 0.5:                                                  # bloodshot
                for j in range(3):
                    a = (j - 1) * 0.6 + (0 if sx > 0 else math.pi)
                    c.drawLine(sx * 55 + math.cos(a) * er * 0.95, -15 + math.sin(a) * er * 0.95,
                               sx * 55 + math.cos(a) * er * 0.6, -15 + math.sin(a) * er * 0.6, stroke(0xE2453C, 3))
        if angry > 0.02:
            for sx in (-1, 1):
                c.drawLine(sx * 20, -45 - er * 0.9, sx * 95, -45 - er * 0.9 - 34 * angry, stroke(INK, 12))
    # nose, mouth, whiskers
    shape(c, poly_path([(-14, 30), (14, 30), (0, 44)]), 0xFF7A94, w=4)
    m = mouth
    if m > 0.05:
        mp = ellipse_path(0, 78 + 20 * m, 30 + 34 * m, 12 + 52 * m)
        shape(c, mp, 0x7A1E2E, w=6)
        shape(c, ellipse_path(0, 100 + 46 * m, 22 + 16 * m, 8 + 12 * m), 0xFF7A94, w=0)
        for sx in (-1, 1):                                                  # fangs
            fx = sx * (18 + 18 * m)
            shape(c, poly_path([(fx - 9, 78 - 28 * m), (fx + 9, 78 - 28 * m), (fx, 98 - 18 * m)]), 0xFFFFFF, w=3)
    else:
        c.drawArc(skia.Rect.MakeLTRB(-34, 30, 0, 66), 0, 180, False, stroke(INK, 6))
        c.drawArc(skia.Rect.MakeLTRB(0, 30, 34, 66), 0, 180, False, stroke(INK, 6))
    for sx in (-1, 1):
        for j in range(3):
            c.drawLine(sx * 70, 40 + j * 16, sx * 170, 24 + j * 26, stroke(INK, 4))
    if happy > 0.5:
        from .character import _heart
        _heart(c, 130, -150, 34, 0xE2453C)
    c.restore()
    c.restore()


ORANGE = 0xD97757


def claude(c, x, y, s=1.0, flip=1, ph=0.0, mood=0.0, arms=0.0, work=0.0, scan=0.0, sad=0.0, run=0.0):
    """Claude: a friendly floating helper robot with a screen face and a warm orange glow.
    y is the floor under it (it hovers); mood 1 happy eyes, sad 1 droopy; arms 0 down .. 1 up; work 1: arms busy;
    scan 1: a scanning beam from the face; run 1: leaning forward, fast hover bob."""
    bob = math.sin(ph * (6 + 10 * run)) * (16 + 10 * run)
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    c.drawOval(skia.Rect.MakeLTRB(-120, -20, 120, 20), fill(0x000000, 50))
    c.translate(0, -300 + bob)
    c.rotate(14 * run)
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(0, 230), 120, [skia.Color4f(1, 0.6, 0.3, 0.9).toColor(),
                                                                       skia.Color4f(1, 0.6, 0.3, 0).toColor()]))
    c.drawCircle(0, 230, 120, g)
    shape(c, poly_path([(-40, 160), (40, 160), (20, 230), (-20, 230)]), 0x6E7484, w=5)       # thruster
    # body
    shape(c, rrect_path(-150, -40, 300, 210, 70), 0xF4F1EC, w=8)
    shape(c, rrect_path(-110, 40, 220, 70, 20), ORANGE, w=5)
    c.save()
    c.scale(flip, 1)
    text(c, "CLAUDE", 0, 88, 34, 0xFFFFFF, name="Montserrat-900.ttf")
    c.restore()
    # arms
    for sd in (-1, 1):
        r = -(20 + 140 * arms)
        if work > 0.02:
            r -= 60 * work + math.sin(ph * 14 + sd) * 40 * work
        c.save()
        c.translate(sd * 150, 40)
        c.scale(sd, 1)
        c.rotate(r)
        shape(c, rrect_path(-14, 0, 28, 120, 14), 0xE8ECF2, w=6)
        circle(c, 0, 130, 26, ORANGE, w=6)
        c.restore()
    # head (screen face), facing the camera
    c.save()
    c.scale(flip, 1)
    for sx in (-1, 1):
        c.drawLine(sx * 60, -230, sx * 90, -300, stroke(INK, 7))
        circle(c, sx * 90, -300, 16, ORANGE, w=5)
    shape(c, rrect_path(-170, -250, 340, 220, 80), 0xF4F1EC, w=8)
    shape(c, rrect_path(-135, -220, 270, 160, 60), 0x2A2420, w=0)
    eye = 0xFFB27A
    if mood > 0.5:
        for sx in (-1, 1):
            c.drawArc(skia.Rect.MakeLTRB(sx * 55 - 28, -170, sx * 55 + 28, -120), 200, 140, False, stroke(eye, 12))
        c.drawArc(skia.Rect.MakeLTRB(-40, -130, 40, -80), 20, 140, False, stroke(eye, 9))
    elif sad > 0.5:
        for sx in (-1, 1):
            c.drawLine(sx * 55 - 26, -150 - sx * 8, sx * 55 + 26, -150 + sx * 8, stroke(eye, 12))
        c.drawArc(skia.Rect.MakeLTRB(-36, -100, 36, -70), 200, 140, False, stroke(eye, 9))
    else:
        for sx in (-1, 1):
            c.drawRoundRect(skia.Rect.MakeLTRB(sx * 55 - 16, -175, sx * 55 + 16, -125), 14, 14, fill(eye))
        c.drawArc(skia.Rect.MakeLTRB(-30, -120, 30, -84), 20, 140, False, stroke(eye, 8))
    c.restore()
    if scan > 0.02:
        sw = math.sin(ph * 5) * 60
        c.drawPath(poly_path([(0, -140), (420, -340 + sw), (420, 60 + sw)]), fill(0xFFB27A, int(70 * scan)))
    c.restore()


def mesa_cafe(c, x, y, s=1.0, mess=0.0):
    """Kitchen counter with breakfast (pancakes, juice, eggs); mess 1: knocked over and spilled."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-360, -240, 720, 50, 10), 0xE8DCCB, w=7)
    shape(c, rrect_path(-340, -190, 680, 190, 10), 0x8B5A3C, w=7)
    for dx in (-170, 0, 170):
        shape(c, rrect_path(dx - 70, -170, 140, 150, 8), 0x9E6B47, w=4)
        c.drawCircle(dx + 40, -95, 8, fill(INK))
    if mess < 0.5:
        shape(c, ellipse_path(-180, -250, 90, 22), 0xFFFFFF, w=5)
        for j in range(3):
            shape(c, ellipse_path(-180, -268 - j * 18, 62, 16), 0xE8A84A, w=4)
        shape(c, rrect_path(30, -340, 56, 100, 12), 0xFFB12E, w=5)
        shape(c, ellipse_path(200, -250, 80, 20), 0xFFFFFF, w=5)
        circle(c, 180, -262, 22, 0xFFFFFF, w=3)
        circle(c, 180, -262, 10, 0xFFC93C, w=0)
        circle(c, 225, -260, 22, 0xFFFFFF, w=3)
        circle(c, 225, -260, 10, 0xFFC93C, w=0)
    else:
        shape(c, ellipse_path(-120, -10, 150, 26), 0xFFB12E, w=4)                 # spilled juice
        c.save()
        c.translate(90, -30)
        c.rotate(80)
        shape(c, rrect_path(-28, -50, 56, 100, 12), 0xFFB12E, w=5)
        c.restore()
        for (px, py, r) in ((-260, -30, 60), (240, -20, 70)):
            shape(c, ellipse_path(px, py, r, 18), 0xFFFFFF, w=5)
            c.drawLine(px - r * 0.3, py - 18, px + r * 0.2, py + 18, stroke(INK, 4))
        shape(c, ellipse_path(10, -16, 50, 14), 0xE8A84A, w=4)
        circle(c, 330, -14, 18, 0xFFC93C, w=3)
    c.restore()


def tela_claude(c, x, y, s=1.0):
    """A wall screen showing Claude's face (what the cat sees)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-260, -360, 520, 330, 20), 0x2E3240, w=8)
    shape(c, rrect_path(-235, -335, 470, 280, 12), 0xFFF3E8, w=0)
    claude(c, 0, 0, 0.62, mood=1.0)
    c.restore()


def caminha(c, x, y, s=1.0):
    """A comfy cat bed with a pillow and a fish toy."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, -50, 190, 60), 0xB46BFF, w=6)
    shape(c, ellipse_path(0, -64, 150, 38), 0xF2E3FF, w=4)
    shape(c, poly_path([(120, -10), (200, -40), (200, 20)]), 0x6EC8FF, w=4)
    shape(c, ellipse_path(120, -10, 50, 24), 0x6EC8FF, w=4)
    c.drawCircle(95, -16, 5, fill(INK))
    c.restore()


def tigela(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-80, -60), (80, -60), (60, 0), (-60, 0)]), 0xE2453C, w=5)
    for j in range(5):
        circle(c, -50 + j * 25, -66 - (j % 2) * 8, 14, 0xA0522D, w=3)
    text(c, "GATO", 0, -16, 26, 0xFFFFFF, name="Montserrat-900.ttf")
    c.restore()


def brinquedos(c, x, y, s=1.0, mess=0.0):
    """A neat basket of toys (mess 1: the toys thrown around)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    toys = [(0xE2453C, -40), (0x6EC8FF, 0), (0xFFD23C, 40)]
    if mess < 0.5:
        shape(c, rrect_path(-100, -100, 200, 100, 16), 0xC99A62, w=6)
        for col_, dx in toys:
            circle(c, dx, -110, 30, col_, w=5)
    else:
        for j, (col_, dx) in enumerate(toys):
            circle(c, dx * 5, -30 - j * 10, 30, col_, w=5)
        c.save()
        c.rotate(70)
        shape(c, rrect_path(-100, -100, 200, 100, 16), 0xC99A62, w=6)
        c.restore()
    c.restore()


def moveis(c, x, y, s=1.0, mess=0.0):
    """Living-room furniture: bookshelf, armchair, lamp, picture (mess 1: all knocked over, books on the floor)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    books = (0xE2453C, 0x4DABF7, 0xFFD23C, 0x3E8E41, 0xB46BFF, 0xFF8A3D)
    if mess < 0.5:
        shape(c, rrect_path(-520, -620, 260, 620, 10), 0x9E6B47, w=7)
        for r in range(3):
            c.drawLine(-510, -440 + r * 180, -270, -440 + r * 180, stroke(INK, 6))
            for j, bc in enumerate(books):
                shape(c, rrect_path(-500 + j * 36, -560 + r * 180, 30, 118, 4), bc, w=3)
        shape(c, rrect_path(-120, -300, 260, 300, 50), 0x6E9E5A, w=7)
        shape(c, rrect_path(-150, -170, 320, 120, 40), 0x7DB067, w=7)
        c.drawLine(330, 0, 330, -520, stroke(INK, 10))
        shape(c, poly_path([(260, -520), (400, -520), (370, -620), (290, -620)]), 0xFFE58A, w=6)
        shape(c, rrect_path(-60, -820, 200, 150, 8), 0xE8C15A, w=6)
        S_ = 0xBFE6FF
        c.drawRect(skia.Rect.MakeLTRB(-44, -804, 124, -686), fill(S_))
    else:
        c.save()
        c.translate(-260, 0)
        c.rotate(-80)
        shape(c, rrect_path(0, -260, 620, 260, 10), 0x9E6B47, w=7)
        c.restore()
        for j, bc in enumerate(books * 2):
            c.save()
            c.translate(-520 + j * 70, -20 - (j % 3) * 18)
            c.rotate(j * 37)
            shape(c, rrect_path(-15, -50, 30, 100, 4), bc, w=3)
            c.restore()
        c.save()
        c.translate(20, -60)
        c.rotate(160)
        shape(c, rrect_path(-130, -150, 260, 300, 50), 0x6E9E5A, w=7)
        c.restore()
        c.save()
        c.translate(330, 0)
        c.rotate(80)
        c.drawLine(0, 0, 0, -520, stroke(INK, 10))
        shape(c, poly_path([(-70, -520), (70, -520), (40, -620), (-40, -620)]), 0xFFE58A, w=6)
        c.restore()
        c.save()
        c.translate(40, -740)
        c.rotate(25)
        shape(c, rrect_path(-100, -75, 200, 150, 8), 0xE8C15A, w=6)
        c.drawLine(-80, -60, 80, 60, stroke(INK, 5))
        c.restore()
    c.restore()


def quadro(c, x, y, s=1.0, k=3.0):
    """A board of humanity's hardest problems, ticked off one by one (k = how many ticks)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-380, -800, 760, 560, 14), 0x2F5D45, w=8)
    text(c, "PROBLEMAS DA HUMANIDADE", 0, -730, 40, 0xFFFFFF, name="Montserrat-900.ttf")
    for j, t_ in enumerate(("TRÂNSITO", "POLUIÇÃO", "FOME", "LIÇÃO DE CASA")):
        text(c, t_, -300, -630 + j * 100, 46, 0xFFFFFF, name="Montserrat-900.ttf", center=False)
        if k > j + 0.5:
            c.drawPath(poly_path([(220, -650 + j * 100), (250, -620 + j * 100), (310, -690 + j * 100)]),
                       stroke(0x7CF07C, 14))
    c.restore()


def tijolos(c, x, y, s=1.0, k=1.0):
    """A little house being built: k 0..1 how far the walls are up (k 1: with the roof)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rows = int(k * 10)
    for r in range(rows):
        for j in range(6):
            off = 40 if r % 2 else 0
            shape(c, rrect_path(-300 + j * 100 + off - 40, -60 - r * 50, 96, 46, 6), 0xC8553D, w=4)
    if k > 0.95:
        shape(c, poly_path([(-380, -560), (380, -560), (0, -820)]), 0x3E6FB5, w=7)
        shape(c, rrect_path(-60, -220, 120, 220, 8), 0x8B5A3C, w=5)
    c.restore()


def carro_claude(c, x, y, s=1.0, ph=0.0):
    """A car driven by Claude (its face in the window)."""
    from . import cenarios as CN
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    CN.car(c, 0, 0, 1.0, color=ORANGE)
    shape(c, rrect_path(-30, -190, 120, 80, 26), 0xF4F1EC, w=5)
    shape(c, rrect_path(-18, -180, 96, 60, 20), 0x2A2420, w=0)
    for sx in (-1, 1):
        c.drawArc(skia.Rect.MakeLTRB(30 + sx * 20 - 10, -165, 30 + sx * 20 + 10, -145), 200, 140, False,
                  stroke(0xFFB27A, 5))
    c.restore()


def camera_hand(c, x, y):
    shape(c, rrect_path(x - 60, y - 90, 120, 80, 14), 0x2E3240, w=5)
    circle(c, x, y - 50, 26, 0x8FD3F5, w=5)
