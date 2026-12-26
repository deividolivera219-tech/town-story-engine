"""Art for the 'Troca de corpo' series: the name tag that says whose mind is in a body, the mirror that shows
someone else, the digital clock, the fridge note, the bedroom door (locks, opens) and the chandelier of the rich
bedroom. Original art."""
import math

import skia

from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text, font
from . import character as ch

FONT = "Montserrat-900.ttf"
_LOOKS = {}


def _look(name):
    if not _LOOKS:
        from . import espirro as ES, alfredo_art as AL, predio_art as PA, feio_art as FA, pais_art as PI
        _LOOKS.update(PI.looks(FA.looks(AL.looks(PA.looks(dict(ES.LOOKS))))))
    return _LOOKS[name]


def rotulo(c, x, y, s=1.0, txt="", col=0x1B2A4A, a=1.0):
    """Name pill with an arrow pointing down: whose mind is in the body below. Arrow tip at (x, y)."""
    if a <= 0.02 or x < -2000 or not txt:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    col = int(col)
    f = font(50, FONT)
    lw = f.measureText(txt)
    shape(c, poly_path([(-26, -40), (26, -40), (0, 0)]), col, w=6)
    shape(c, rrect_path(-lw / 2 - 30, -130, lw + 60, 92, 40), col, w=7)
    c.drawString(txt, -lw / 2, -66, f, fill(0xFFFFFF))
    c.restore()


def espelho(c, x, y, s=1.0, who="alfredo", ph=0.0, expr=0.0):
    """Tall standing mirror, feet at y; the reflection is `who` (expr 0 neutral, 1 shock)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-230, -1040, 460, 980, 190), 0xC9902E, w=8, k=0.15)
    glass = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-195, -1005, 195, -95), 165, 165)
    c.drawRRect(glass, fill(0xCFE9F3))
    c.save()
    c.clipRRect(glass, True)
    ch.draw(c, _look(who), dict(ch.POSE, x=0, y=-100, s=0.85, expr="shock" if expr > 0.5 else "neutral",
                                armL=40 if expr > 0.5 else 8, armR=40 if expr > 0.5 else 8), ph)
    c.drawRect(skia.Rect.MakeLTRB(-195, -1005, 195, -95), fill(0xFFFFFF, 45))
    c.drawLine(-140, -780, -40, -900, stroke(0xFFFFFF, 18, 150))
    c.restore()
    shape(c, rrect_path(-120, -70, 240, 70, 14), 0x8B5A2B, w=6)
    c.restore()


def relogio(c, x, y, s=1.0, txt="23:59", col=0xFF3B3B):
    """Digital alarm clock, its centre at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-230, -110, 460, 220, 40), 0x343A40, w=8)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-190, -75, 190, 75), 18, 18), fill(0x111418))
    text(c, txt, 0, 45, 120, int(col), name=FONT)
    for sx in (-150, 150):
        shape(c, rrect_path(sx - 30, 105, 60, 30, 10), 0x495057, w=5)
    c.restore()


def bilhete_f(t0, lines=("JANTA", "SOZINHO", "DE NOVO."), sign="- PAI"):
    """Overlay: the yellow fridge note, popping in at t0, big in the middle of the screen."""
    def fn(c, t):
        u = min(1.0, max(0.0, (t - t0) / 0.3))
        k = (1 - (1 - u) ** 3) * (1.05 if u < 1 else 1.0)
        c.save()
        c.translate(540, 820)
        c.scale(k, k)
        c.rotate(-5)
        c.drawRect(skia.Rect.MakeLTRB(-300, -300, 320, 330), fill(0x000000, 50))
        shape(c, rrect_path(-320, -320, 640, 640, 8), 0xFFE066, w=7, k=0.05)
        circle(c, 0, -300, 28, 0xE03131, w=5)
        for i, ln in enumerate(lines):
            text(c, ln, 0, -150 + i * 120, 96, INK, name="Fredoka-var.ttf")
        text(c, sign, 160, 260, 60, 0x495057, name="Fredoka-var.ttf")
        c.restore()
    return fn


def porta(c, x, y, s=1.0, lock=0.0, open=0.0, knock=0.0):
    """Bedroom door in its frame, feet at y. lock 0..1 pops a padlock; open 0..1 swings it open; knock shakes it."""
    if x < -2000:
        return
    c.save()
    c.translate(x + 6 * math.sin(knock * 40) * (1 if knock % 1 > 0.01 else 0), y)
    c.scale(s, s)
    shape(c, rrect_path(-230, -820, 460, 820, 6), 0x5C3B1E, w=8)
    c.drawRect(skia.Rect.MakeLTRB(-200, -790, 200, 0), fill(0x2B1D12))
    wd = 400 * (1 - 0.8 * open)
    shape(c, rrect_path(-200, -790, wd, 790, 4), 0xA9713F, w=7, k=0.12)
    if open < 0.5:
        for yy in (-720, -380):
            c.drawRect(skia.Rect.MakeLTRB(-150, yy, 150, yy + 280), stroke(0x7A4B25, 6))
        circle(c, 150, -400, 22, 0xFCC419, w=5)
        if lock > 0.02:
            c.save()
            c.translate(150, -320)
            c.scale(lock, lock)
            c.drawArc(skia.Rect.MakeLTRB(-40, -90, 40, -10), 180, 180, False, stroke(0x868E96, 18))
            shape(c, rrect_path(-60, -50, 120, 100, 16), 0xFAB005, w=6)
            circle(c, 0, 0, 12, INK, w=0)
            c.restore()
    c.restore()


def lustre(c, x, y, s=1.0, ph=0.0):
    """Golden chandelier hanging from the ceiling, its top at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawLine(0, 0, 0, 160, stroke(0xC9902E, 10))
    c.drawArc(skia.Rect.MakeLTRB(-260, 40, 260, 300), 0, 180, False, stroke(0xC9902E, 16))
    for k in range(-2, 3):
        cx = k * 110
        cy = 170 + 120 * math.cos(k * 0.55) - 40
        shape(c, rrect_path(cx - 14, cy - 70, 28, 70, 6), 0xFFF9DB, w=4)
        fl = 1 + 0.15 * math.sin(ph * 9 + k)
        shape(c, ellipse_path(cx, cy - 92, 14 * fl, 24 * fl), 0xFFA94D, w=3)
        circle(c, cx, cy + 40, 16, 0x99E9F2, w=4)
    c.restore()


def tapete(c, x, y, s=1.0):
    """Red carpet with gold edges (the rich bedroom floor), centre at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 520, 90), 0xC92A2A, w=7)
    c.drawOval(skia.Rect.MakeLTRB(-470, -65, 470, 65), stroke(0xFCC419, 8))
    c.restore()


def quadro(c, x, y, s=1.0):
    """Big gold-framed painting (a portrait of a stern rich man), centre at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-200, -250, 400, 500, 10), 0xE8B931, w=8)
    c.drawRect(skia.Rect.MakeLTRB(-160, -210, 160, 210), fill(0x3B5BDB))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-160, -210, 160, 210))
    ch.draw(c, _look("empresario"), dict(ch.POSE, x=0, y=520, s=0.9, expr="neutral"), 0.0)
    c.restore()
    c.restore()
