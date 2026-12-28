"""Art for 'Beto saiu de casa e encontrou outro Beto no sofá!': a TV on a low stand, the snack bag, a sandwich, the
TV remote, and the 'poof' copy that appears inside a house when someone leaves."""
import skia

from .gfx import INK, shape, rrect_path, ellipse_path, fill, stroke, text

FONT = "Montserrat-900.ttf"


def tv(c, x, y, s=1.0, ph=0.0):
    """A flat TV on a low wooden stand; the screen flickers with a little cartoon."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-260, -170, 520, 170, 14), 0x8B5A3C, w=6)
    c.drawLine(-260, -90, 260, -90, stroke(INK, 4))
    shape(c, rrect_path(-300, -560, 600, 370, 20), 0x2B2D42, w=7, k=0.0)
    c.drawRect(skia.Rect.MakeLTRB(-270, -530, 270, -220), fill(0x74C0FC))
    c.drawRect(skia.Rect.MakeLTRB(-270, -300, 270, -220), fill(0x69DB7C))
    bx = -120 + 240 * ((ph * 0.4) % 1.0)
    c.drawCircle(bx, -330 - 40 * abs(((ph * 2) % 2) - 1), 40, fill(0xFFD43B))
    c.drawCircle(bx, -330 - 40 * abs(((ph * 2) % 2) - 1), 40, stroke(INK, 5))
    c.drawRect(skia.Rect.MakeLTRB(-270, -530, 270, -220), fill(0xFFFFFF, int(25 + 20 * ((ph * 7) % 1.0))))
    c.restore()


def sacola(c, x, y):
    """Paper snack bag with LANCHE on it, held by the top."""
    c.save()
    c.translate(x, y + 10)
    shape(c, rrect_path(-55, 0, 110, 130, 8), 0xD9A066, w=5, k=0.0)
    c.drawLine(-55, 18, 55, 18, stroke(INK, 3))
    text(c, "LANCHE", 0, 80, 26, 0xC92A2A, name=FONT)
    c.restore()


def sanduiche(c, x, y):
    c.save()
    c.translate(x + 10, y - 20)
    shape(c, ellipse_path(0, -22, 80, 30), 0xE8A33D, w=5, k=0.0)
    c.drawRect(skia.Rect.MakeLTRB(-82, -6, 82, 8), fill(0x51CF66))
    c.drawRect(skia.Rect.MakeLTRB(-76, 8, 76, 20), fill(0xC0392B))
    shape(c, ellipse_path(0, 26, 78, 18), 0xE8A33D, w=5, k=0.0)
    c.restore()


def controle(c, x, y):
    c.save()
    c.translate(x, y - 40)
    c.rotate(-15)
    shape(c, rrect_path(-22, -70, 44, 140, 14), 0x343A40, w=4, k=0.0)
    c.drawCircle(0, -45, 9, fill(0xFA5252))
    for j in range(3):
        c.drawCircle(-9, -10 + j * 24, 6, fill(0xADB5BD))
        c.drawCircle(9, -10 + j * 24, 6, fill(0xADB5BD))
    c.restore()
