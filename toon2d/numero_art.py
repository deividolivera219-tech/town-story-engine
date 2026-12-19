"""Art for 'Nessa cidade, todo mundo tinha um número em cima da cabeça!': the floating number badge, Alfredo's fake
cardboard number and the mud puddle. Original art."""
import skia

from .gfx import INK, shape, rrect_path, ellipse_path, fill, stroke, text

FONT = "Montserrat-900.ttf"


def badge(c, x, y, s=1.0, txt="0", col=0x51CF66, a=1.0):
    """A glowing number floating above a head (centre at x, y)."""
    if a <= 0.02 or x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * a, s * a)
    col = int(col)
    w = 90 + 44 * len(txt)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 - 14, -64, w + 28, 128), 40, 40), fill(col, 90))
    shape(c, rrect_path(-w / 2, -50, w, 100, 32), 0xFFFFFF, w=6, ink=col)
    text(c, txt, 0, 28, 76, col, name=FONT)
    c.restore()


def papelao(c, x, y, s=1.0, rot=0.0, a=1.0):
    """Alfredo's fake number: '1000' painted on cardboard on a stick (centre of the board at x, y)."""
    if a <= 0.02 or x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawLine(0, 50, 0, 260, stroke(0x8B5A2B, 12))
    shape(c, rrect_path(-150, -60, 300, 120, 14), 0xC8A27A, w=6)
    text(c, "1000", 0, 28, 80, 0xF2C230, name=FONT, outline=6)
    c.restore()


def lama(c, x, y, s=1.0):
    """A brown mud puddle on the ground."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 330, 70), 0x6B4B2A, w=6, k=0.0)
    for dx, dy, r in ((-150, -10, 30), (90, 10, 40), (200, -20, 20)):
        shape(c, ellipse_path(dx, dy, r, r * 0.45), 0x8A6238, w=0, k=0.0)
    c.restore()
