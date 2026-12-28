"""Art for 'Nessa cidade, todo mundo ia para a festa... menos o Beto!': the mansion on the hill with party lights,
its iron gate, the guest-list clipboard (and its close-up), the dance hall with the giant hypnotic disco ball and
its plug, and the window Beto peeks through. Original art."""
import math

import skia

from . import feio_art as FA
from . import pais_art as PI
from . import scenes as S
from . import cenarios as CN
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"
LIGHTS = (0xFF4FD8, 0x4DABF7, 0xFFD43B, 0x51CF66, 0xB46BFF)


def morro(c, x, y, s=1.0, ph=0.0):
    """A dark hill with the party mansion on top: coloured flashing windows and light beams in the sky."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(3):                                                    # sky beams
        a = math.radians(-90 + 28 * math.sin(ph * 1.6 + k * 2.1))
        col = LIGHTS[k % 5]
        p = skia.Path()
        p.moveTo(0, -1100)
        p.lineTo(math.cos(a - 0.06) * 2400, -1100 + math.sin(a - 0.06) * 2400)
        p.lineTo(math.cos(a + 0.06) * 2400, -1100 + math.sin(a + 0.06) * 2400)
        p.close()
        c.drawPath(p, fill(col, 60))
    shape(c, poly_path([(-1400, 0), (-900, -420), (-400, -700), (0, -760), (400, -700), (900, -420), (1400, 0)],
                       smooth=True), 0x1F3A2E, w=8)
    c.save()
    c.translate(0, -720)
    c.scale(0.55, 0.55)
    FA.mansao(c, 0, 0, 1.0)
    for i, (wx, wy) in enumerate(((-240, -780), (120, -780), (-240, -480), (120, -480))):
        col = LIGHTS[(i + int(ph * 4)) % 5]
        c.drawRect(skia.Rect.MakeXYWH(wx + 6, wy + 6, 118, 158), fill(col, 230))
        CN.glow(c, wx + 65, wy + 85, 160, col, 120)
    c.restore()
    for k in range(9):                                                    # path lamps up the hill
        lx = -900 + k * 110
        ly = -420 * (1 - abs(lx) / 1400) ** 0.8 - 40
        CN.glow(c, lx, ly, 40, 0xFFD27A, 160)
    c.restore()


def portao(c, x, y, s=1.0, ph=0.0):
    """The mansion's iron gate between two stone pillars, a neon PARTY sign on top."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sd in (-1, 1):
        shape(c, rrect_path(sd * 420 - 70, -900, 140, 900, 10), 0x868E96, w=7)
        circle(c, sd * 420, -930, 60, 0xFFD43B, w=5)
        CN.glow(c, sd * 420, -930, 120, 0xFFD43B, 120)
    for k in range(10):
        bx = -340 + k * 76
        c.drawLine(bx, -760, bx, 0, stroke(0x212529, 14))
        c.drawPath(poly_path([(bx - 16, -760), (bx, -800), (bx + 16, -760)]), fill(0x212529))
    for yy in (-700, -120):
        c.drawLine(-350, yy, 350, yy, stroke(0x212529, 16))
    col = LIGHTS[int(ph * 3) % 5]
    shape(c, rrect_path(-260, -1010, 520, 140, 24), 0x2B1B4A, w=7)
    CN.glow(c, 0, -940, 300, col, 90)
    text(c, "FESTA", 0, -905, 96, col, name=FONT, outline=8)
    c.restore()


def lista(c, x, y):
    """Alfredo's clipboard: the guest list."""
    c.save()
    PI._unflip(c, x)
    c.translate(x, y - 90)
    c.rotate(-6)
    shape(c, rrect_path(-110, -130, 220, 260, 12), 0xC8A27A, w=5)
    shape(c, rrect_path(-95, -110, 190, 228, 6), 0xFFFFFF, w=3, k=0.0)
    shape(c, rrect_path(-40, -142, 80, 30, 8), 0x868E96, w=4)
    text(c, "LISTA", 0, -72, 34, 0x7048E8, name=FONT)
    for k_ in range(4):
        c.drawLine(-70, -36 + k_ * 40, 70, -36 + k_ * 40, stroke(0xADB5BD, 6))
    c.restore()


def lista_big(c, x, y, s=1.0, mark=0.0):
    """Full-screen close-up of the guest list: everybody... and BETO crossed out."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-3)
    shape(c, rrect_path(-380, -560, 760, 1120, 30), 0xC8A27A, w=8)
    shape(c, rrect_path(-340, -500, 680, 1030, 14), 0xFFFFFF, w=5, k=0.0)
    shape(c, rrect_path(-120, -600, 240, 90, 20), 0x868E96, w=6)
    text(c, "LISTA DA FESTA", 0, -400, 64, 0x7048E8, name=FONT)
    names = ("LUCAS", "PREFEITO", "PROFESSORA", "DONA CREUZA", "O CACHORRO", "BETO")
    for k, nm in enumerate(names):
        yy = -270 + k * 120
        ok = nm != "BETO"
        c.drawRect(skia.Rect.MakeLTRB(-280, yy - 40, -230, yy + 10), stroke(INK, 5))
        if ok:
            c.drawLine(-275, yy - 15, -255, yy + 5, stroke(0x2F9E44, 8))
            c.drawLine(-255, yy + 5, -228, yy - 45, stroke(0x2F9E44, 8))
        text(c, nm, -190, yy + 4, 52, INK, name=FONT, center=False)
        if not ok and mark > 0.01:
            c.drawLine(-210, yy - 18, -210 + 420 * min(1.0, mark), yy - 18, stroke(0xE03131, 16))
    c.restore()


def pista(c, x, y, ph=0.0, on=1.0):
    """The dance hall (fills the screen around x, y = floor): dark walls, coloured beams and a tiled dance floor.
    on 0 = the house lights are back, nothing glows."""
    c.save()
    c.translate(x, y)
    if on > 0.5:
        S._vgrad(c, -1600, -2400, 1600, 0, 0x1A0F33, 0x3B1E66)
    else:
        S._vgrad(c, -1600, -2400, 1600, 0, 0x8C8FA6, 0xBFC3D6)
    for k in range(6):
        tx = -1500 + k * 520
        for j in range(4):
            ty = j * 160
            col = LIGHTS[(k + j + int(ph * 4)) % 5] if on > 0.5 else 0x868E96
            shape(c, poly_path([(tx + j * 40, ty), (tx + 520 + j * 40, ty), (tx + 540 + j * 40, ty + 160),
                                (tx + 20 + j * 40, ty + 160)]), col, w=4, k=0.0)
    if on > 0.5:
        for k in range(5):
            a = math.radians(70 + 40 * math.sin(ph * 2 + k * 1.3))
            p = skia.Path()
            p.moveTo(0, -1500)
            p.lineTo(math.cos(a - 0.08) * 2600, -1500 + math.sin(a - 0.08) * 2600)
            p.lineTo(math.cos(a + 0.08) * 2600, -1500 + math.sin(a + 0.08) * 2600)
            p.close()
            c.drawPath(p, fill(LIGHTS[k], 50))
    c.restore()


def globo(c, x, y, s=1.0, ph=0.0, on=1.0, px=900.0, py=0.0, pulled=0.0):
    """Giant disco ball hanging at (x, y = centre), spinning; its power cable runs down to a wall socket at
    (px, py). pulled 1 = the plug is out and the ball goes dark."""
    R = 230 * s
    c.drawLine(x, y - R, x, y - 2600, stroke(0x495057, 10))
    cab = skia.Path()                                                      # the cable to the socket
    plx = px - 90 * pulled
    ply = py - 30 - 120 * pulled
    cab.moveTo(x + R * 0.6, y + R * 0.5)
    cab.cubicTo(x + R * 1.4, y + R * 2.2, plx - 200, ply - 40, plx - 40, ply)
    c.drawPath(cab, stroke(0x212529, 12))
    shape(c, rrect_path(px - 10, py - 110, 90, 130, 12), 0xF8F9FA, w=5)
    for dy in (-70, -30):
        c.drawCircle(px + 35, py + dy, 8, fill(INK))
    shape(c, rrect_path(plx - 50, ply - 30, 60, 60, 8), 0x343A40, w=4)
    if on > 0.5:
        CN.glow(c, x, y, R * 3.2, 0xFFFFFF, 120)
    c.save()
    pth = skia.Path()
    pth.addCircle(x, y, R)
    shape(c, pth, 0xADB5BD if on > 0.5 else 0x6C757D, w=8, k=0.0)
    c.clipPath(pth, skia.ClipOp.kIntersect, True)
    n = 9
    for i in range(n):
        for j in range(n):
            u = (i + (ph * 2.5) % 1.0) / n
            fx = x - R + u * 2 * R
            fy = y - R + j * 2 * R / n
            col = LIGHTS[(i + j + int(ph * 5)) % 5] if on > 0.5 and (i * 7 + j * 3) % 4 == 0 else (
                0xE9ECEF if on > 0.5 else 0x868E96)
            c.drawRect(skia.Rect.MakeXYWH(fx, fy, 2 * R / n - 4, 2 * R / n - 4), fill(col))
    c.restore()
    if on > 0.5:                                                           # hypnotic spiral rings
        for k in range(3):
            rr = R * (1.3 + ((ph * 0.8 + k / 3) % 1.0) * 2.2)
            c.drawCircle(x, y, rr, stroke(0xFF4FD8, 10 * s, int(150 * (1 - ((ph * 0.8 + k / 3) % 1.0)))))


def janela(c, x, y, s=1.0, ph=0.0):
    """A mansion window seen from outside at night: party colours and dancing silhouettes inside."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-700, -1500, 1400, 1500, 0), 0xFFF3D6, w=0, k=0.0)
    col = LIGHTS[int(ph * 4) % 5]
    shape(c, rrect_path(-420, -1180, 840, 640, 16), col, w=10, k=0.0)
    for k in range(4):
        hx = -300 + k * 200
        bob = math.sin(ph * 12 + k) * 20
        c.drawCircle(hx, -820 + bob, 55, fill(0x1A0F33))
        c.drawRect(skia.Rect.MakeLTRB(hx - 60, -770 + bob, hx + 60, -540), fill(0x1A0F33))
        for sd in (-1, 1):
            c.drawCircle(hx + sd * 20, -825 + bob, 9, fill(0xFF4FD8))
    c.drawLine(0, -1180, 0, -540, stroke(0xFFF3D6, 22))
    c.drawLine(-420, -860, 420, -860, stroke(0xFFF3D6, 22))
    shape(c, rrect_path(-470, -560, 940, 60, 10), 0xE9ECEF, w=7)
    c.restore()
