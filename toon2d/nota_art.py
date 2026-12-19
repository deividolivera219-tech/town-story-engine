"""Art for 'Nessa cidade, a nota da prova virava a sua altura!': the test paper with a big grade, the oral-exam
board, and the giant grade card. Original art."""
from . import pais_art as PI
from .burro_art import cola  # noqa: F401  (Alfredo's cheat sheet)
from .gfx import INK, shape, rrect_path, fill, stroke, text

FONT = "Montserrat-900.ttf"


def prova_f(grade, col=0xE03131):
    def fn(c, x, y):
        c.save()
        PI._unflip(c, x)
        c.translate(x, y - 90)
        c.rotate(-6)
        shape(c, rrect_path(-95, -125, 190, 250, 8), 0xFFFFFF, w=5)
        text(c, "PROVA", 0, -80, 30, INK, name=FONT)
        for k in range(3):
            c.drawLine(-70, -40 + k * 30, 70, -40 + k * 30, stroke(0xADB5BD, 5))
        c.drawCircle(0, 70, 48, stroke(col, 7))
        text(c, grade, 0, 92, 56, col, name=FONT)
        c.restore()
    return fn


def lousa_f(lines, title="PROVA FINAL"):
    def fn(c, x, y, s=1.0, a=1.0):
        if a <= 0.02:
            return
        c.save()
        c.translate(x, y)
        c.scale(s * min(1.0, a), s * min(1.0, a))
        shape(c, rrect_path(-400, -300, 800, 600, 24), 0x2F5D45, w=10)
        text(c, title, 0, -190, 60, 0xFFD43B, name=FONT)
        for k, ln in enumerate(lines):
            text(c, ln, 0, -60 + k * 110, 84, 0xFFFFFF, name=FONT)
        c.restore()
    return fn
