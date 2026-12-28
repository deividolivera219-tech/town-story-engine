"""Art for 'Nessa cidade, quem mentia virava pedra!': the principal's broken window, the crossed-fingers close-up
and stone looks for the liars. Original art."""
import skia

from . import queda_art as QA
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"
SKIN = 0xF1C27D


def looks(L):
    for n in ("alfredo", "homem", "rapaz", "senhora", "e5", "e7"):
        L[n + "_pedra"] = QA.stone(L[n])
    return L


def janela(c, x, y, s=1.0, broken=1.0):
    """The principal's office window (bottom at y); broken: a hole and cracks, glass on the sill."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-330, -760, 660, 640, 14), 0xFFFFFF, w=8)
    shape(c, rrect_path(-290, -720, 580, 560, 6), 0xBFE3F7, w=5, k=0.0)
    if broken > 0.5:
        shape(c, poly_path([(-60, -520), (20, -600), (90, -510), (60, -400), (-40, -380), (-100, -450)]),
              0x2B3A55, w=5, k=0.0)
        for (a, b) in (((-60, -520), (-200, -660)), ((90, -510), (250, -620)), ((60, -400), (200, -220)),
                       ((-40, -380), (-180, -200)), ((20, -600), (40, -710))):
            c.drawLine(a[0], a[1], b[0], b[1], stroke(INK, 5))
        for k in range(6):
            gx = -200 + k * 80
            c.drawPath(poly_path([(gx, -110), (gx + 20, -140), (gx + 40, -110)]), fill(0xBFE3F7))
    shape(c, rrect_path(-360, -130, 720, 40, 8), 0xE9ECEF, w=6)
    text(c, "DIRETORIA", 0, -800, 56, 0x1864AB, name=FONT, outline=6)
    c.restore()


def dedos(c, x, y, s=1.0, a=1.0):
    """Big close-up: a hand behind a back with crossed fingers."""
    if a <= 0.02:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * a, s * a)
    shape(c, rrect_path(-380, -100, 760, 700, 40), 0x22314F, w=8)                 # the jacket
    shape(c, rrect_path(-150, 120, 300, 260, 90), SKIN, w=8)                      # palm
    shape(c, rrect_path(-150, 300, 300, 160, 40), 0x22314F, w=8)                  # cuff
    c.save()
    c.rotate(-14)
    shape(c, rrect_path(-70, -230, 70, 400, 35), SKIN, w=7)                      # index finger
    c.restore()
    c.save()
    c.rotate(16)
    shape(c, rrect_path(-10, -220, 70, 390, 35), SKIN, w=7)                       # middle finger crossing over
    c.restore()
    for k in range(2):
        shape(c, rrect_path(30 + k * 60, 40, 55, 150, 27), SKIN, w=6)
    c.restore()
