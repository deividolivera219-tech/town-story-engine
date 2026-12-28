"""Art for 'Beto acordou e descobriu que tinha um clone!': a standing mirror that reflects both Betos, the clone's
prank tools (water bucket, cream pie), the spray-paint tag "BETO ESTEVE AQUI", a trash can that tips over, a school
book. Original art; pranks stay cartoon."""
import skia

from . import character as ch
from . import espirro as ES
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle

FONT = "Montserrat-900.ttf"


# =========================================================================== the mirror (a world prop)
def espelho(c, x, y, s=1.0, ph=0.0, scare=0.0):
    """Tall standing mirror; inside, the two identical Betos look back (scared once scare > 0.5)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-250, -1080, 500, 1000, 200), 0xC9902E, w=8, k=0.15)
    glass = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-215, -1045, 215, -115), 175, 175)
    c.drawRRect(glass, fill(0xCFE9F3))
    c.save()
    c.clipRRect(glass, True)
    ex = "shock" if scare > 0.5 else "neutral"
    for dx in (-110, 110):
        ch.draw(c, ES.LOOKS["beto"], dict(ch.POSE, x=dx, y=-125, s=0.8, expr=ex, lookx=0.0,
                                          jump=40 * scare * (1 if dx < 0 else 0.8)), ph)
    c.drawRect(skia.Rect.MakeLTRB(-215, -1045, 215, -115), fill(0xFFFFFF, 50))
    c.drawLine(-150, -800, -40, -930, stroke(0xFFFFFF, 18, 150))
    c.restore()
    c.drawRRect(glass, stroke(INK, 6))
    for sx in (-1, 1):
        c.drawLine(sx * 150, -90, sx * 220, 0, stroke(INK, 18))
        c.drawLine(sx * 150, -90, sx * 220, 0, stroke(0xC9902E, 10))
    c.restore()


# =========================================================================== hand-held pranks
def balde(c, x, y):
    shape(c, poly_path([(x - 70, y - 120), (x + 70, y - 120), (x + 52, y + 10), (x - 52, y + 10)]), 0x4DABF7, w=5)
    shape(c, ellipse_path(x, y - 120, 70, 18), 0x8FD3FF, w=4, k=0.0)
    c.drawPath(poly_path([(x - 70, y - 120), (x, y - 190), (x + 70, y - 120)], close=False, smooth=True),
               stroke(INK, 5))


def balde_vira(c, x, y):
    """Bucket tipped forward, water pouring out."""
    c.save()
    c.translate(x, y)
    c.rotate(120)
    balde(c, 0, 0)
    c.restore()
    for k in range(5):
        c.drawCircle(x + 40 + k * 30, y + 40 + k * 22, 16 - k * 2, fill(0x8FD3FF, 220))


def torta(c, x, y):
    shape(c, ellipse_path(x, y - 10, 90, 26), 0xC08A50, w=5, k=0.0)
    shape(c, ellipse_path(x, y - 30, 80, 24), 0xFFFFFF, w=5, k=0.0)
    for k in (-40, 0, 40):
        c.drawCircle(x + k, y - 44, 9, fill(0xE2453C))


def livro(c, x, y):
    shape(c, rrect_path(x - 60, y - 90, 120, 150, 10), 0xE2453C, w=5)
    c.drawRect(skia.Rect.MakeLTRB(x - 40, y - 60, x + 40, y - 40), fill(0xFFFFFF))


def creme(c, x, y, s=1.0, a=1.0):
    """Cream splat left on a face after the pie (world prop placed over the face)."""
    if a <= 0.02:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pts = [(-120, -40), (-80, -110), (-20, -80), (30, -130), (90, -70), (130, -10), (100, 60), (40, 50), (0, 110),
           (-60, 60), (-130, 40)]
    c.drawPath(poly_path(pts, smooth=True), fill(0xFFFFFF, int(250 * a)))
    c.drawPath(poly_path(pts, smooth=True), stroke(INK, 5, int(255 * a)))
    c.drawCircle(-30, -20, 12, fill(0xE2453C, int(255 * a)))
    c.restore()


# =========================================================================== world props
def pichacao(c, x, y, s=1.0, a=0.0):
    """Spray tag on a wall: 'BETO ESTEVE AQUI' revealed left to right by a (0..1)."""
    if a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.clipRect(skia.Rect.MakeLTRB(-420, -200, -420 + 840 * min(a, 1.0), 200))
    c.rotate(-6)
    text(c, "BETO", 0, -30, 150, 0xE2453C, name=FONT, outline=14)
    text(c, "ESTEVE AQUI!", 0, 90, 84, 0x7048E8, name=FONT, outline=10)
    c.restore()


def lixeira(c, x, y, s=1.0, tip=0.0):
    """Street trash can; tip 0..1 knocks it over and spills the trash."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if tip > 0.05:
        for k, (dx, col_) in enumerate([(160, 0xF2C94C), (260, 0xC9CDD4), (340, 0x8BC34A), (220, 0xFF8A65)]):
            shape(c, ellipse_path(dx * tip, -20 - (k % 2) * 25, 36, 22), col_, w=4, k=0.0)
    c.rotate(80 * tip)
    shape(c, rrect_path(-90, -260, 180, 260, 18), 0x3E8E41, w=6)
    shape(c, rrect_path(-105, -290, 210, 40, 12), 0x2E6B31, w=6)
    for k in (-45, 0, 45):
        c.drawLine(k, -230, k, -30, stroke(0x2E6B31, 8))
    c.restore()


def lupa(c, x, y):
    """Magnifier (the crowd 'inspecting' the two Betos)."""
    c.drawLine(x, y, x + 60, y - 80, stroke(INK, 16))
    c.drawLine(x, y, x + 60, y - 80, stroke(0x8B5A3C, 9))
    circle(c, x + 90, y - 120, 50, 0xCFE9F3, w=8, k=0.0)


def cama_vazia(c, x, y, s=1.0):
    """The same bed as telao.bed_beto, empty, blanket thrown back."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-480, -420, 46, 420, 12), 0x8B5A3C, w=6)
    shape(c, rrect_path(440, -300, 46, 300, 12), 0x8B5A3C, w=6)
    shape(c, rrect_path(-460, -300, 920, 120, 20), 0xFFFFFF, w=6)
    shape(c, rrect_path(-440, -390, 220, 110, 50), 0xFFFFFF, w=6)
    shape(c, poly_path([(120, -300), (460, -300), (470, -60), (140, -60)]), 0x3D7CC9, w=6)
    c.restore()
