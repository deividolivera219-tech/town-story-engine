"""Art for 'Beto esqueceu o próprio nome e desapareceu para todo mundo!': floating name tags (the town of names; a
forgotten name turns into '???'), Beto's ID card with the name smudged, a notebook and a T-shirt with no name, old
family photos, the social-network login that fails, and the old photo of Beto with his mom that has BETO written on
the back (flip 0 front -> 1 back)."""
import math

import skia

from . import character as ch
from . import espirro as ES
from .gfx import INK, shape, rrect_path, ellipse_path, fill, stroke, text, circle

FONT = "Montserrat-900.ttf"
HAND = "Fredoka-var.ttf"


# =========================================================================== name tags
def etiqueta(txt, color=0x4DABF7):
    """Prop factory: a name pill floating over a head. q 0..1 blinks it into a grey '???'."""
    def fn(c, x, y, s=1.0, a=1.0, q=0.0):
        if a <= 0.02:
            return
        lost = q > 0.5
        t_, col = ("???", 0x868E96) if lost else (txt, color)
        k = min(1.0, a)
        w_ = len(t_) * 34 + 80
        c.save()
        c.translate(x, y)
        c.scale(s * k, s * k)
        c.drawPath(skia.Path().moveTo(-18, 34).lineTo(18, 34).lineTo(0, 60).close(), fill(col))
        shape(c, rrect_path(-w_ / 2, -40, w_, 80, 40), col, w=5, k=0.0)
        text(c, t_, 0, 18, 50, 0xFFFFFF, name=FONT)
        c.restore()
    return fn


# =========================================================================== hand-held things
def documento(c, x, y):
    """ID card: photo, the word IDENTIDADE, and the name line smudged unreadable."""
    c.save()
    c.translate(x, y - 60)
    c.rotate(-8)
    shape(c, rrect_path(-120, -80, 240, 160, 16), 0xD3F9D8, w=5, k=0.0)
    c.drawRect(skia.Rect.MakeLTRB(-120, -80, 120, -46), fill(0x2F9E44))
    text(c, "IDENTIDADE", 0, -54, 26, 0xFFFFFF, name=FONT)
    shape(c, rrect_path(-105, -35, 70, 95, 8), 0xF5D0B0, w=3, k=0.0)
    c.drawCircle(-82, 0, 5, fill(INK))
    c.drawCircle(-58, 0, 5, fill(INK))
    c.drawArc(skia.Rect.MakeLTRB(-84, 10, -56, 32), 20, 140, False, stroke(INK, 3))
    for k_ in range(3):
        c.drawLine(-20, -20 + k_ * 30, 100, -20 + k_ * 30, stroke(0x868E96, 6))
    c.drawOval(skia.Rect.MakeLTRB(-30, -40, 110, 5), fill(0x495057, 170))         # smudge over the name
    c.restore()


def caderno(c, x, y):
    c.save()
    c.translate(x, y - 70)
    c.rotate(-6)
    shape(c, rrect_path(-95, -120, 190, 240, 10), 0xFF8787, w=5, k=0.0)
    for k_ in range(6):
        c.drawCircle(-95, -95 + k_ * 38, 8, stroke(INK, 4))
    shape(c, rrect_path(-60, -60, 130, 60, 8), 0xFFFFFF, w=4, k=0.0)
    text(c, "NOME:", 5, -36, 22, 0x495057, name=FONT)
    c.drawLine(-45, -16, 55, -16, stroke(0xADB5BD, 3))
    c.restore()


def camiseta(c, x, y):
    """Beto's green T-shirt held up: the collar tag only says 'M'."""
    c.save()
    c.translate(x, y - 130)
    pts = [(-70, -90), (-25, -100), (0, -80), (25, -100), (70, -90), (110, -40), (75, -15), (60, -40), (60, 110),
           (-60, 110), (-60, -40), (-75, -15), (-110, -40)]
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    shape(c, p, 0x37B24D, w=5)
    shape(c, rrect_path(-16, -88, 32, 30, 4), 0xFFFFFF, w=3, k=0.0)
    text(c, "M", 0, -64, 22, 0x343A40, name=FONT)
    c.restore()


def _foto_front(c, who=("beto", "mae_beto"), s=0.42):
    c.drawRect(skia.Rect.MakeLTRB(-130, -170, 130, 110), fill(0xD0EBFF))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-130, -170, 130, 110))
    xs = (-60, 60) if len(who) == 2 else (-80, 0, 80)
    for n, x in zip(who, xs):
        ch.draw(c, ES.LOOKS[n], dict(ch.POSE, x=x, y=330, s=s * 1.5, expr="happy"), 0.0)
    c.restore()


def foto(c, x, y, s=1.0, flip=0.0, a=1.0):
    """The old photo of Beto with his mom. flip 0 = front, 1 = back with BETO handwritten; it turns in between."""
    if a <= 0.02:
        return
    sx = math.cos(math.pi * min(1.0, max(0.0, flip)))
    c.save()
    c.translate(x, y)
    c.scale(s * max(0.03, abs(sx)), s)
    shape(c, rrect_path(-150, -190, 300, 330, 10), 0xFFF8E7, w=6, k=0.0)
    if sx >= 0:
        _foto_front(c)
        c.drawRect(skia.Rect.MakeLTRB(-130, -170, 130, 110), fill(0xC08A50, 50))  # old, sepia
    else:
        c.drawRect(skia.Rect.MakeLTRB(-150, -190, 150, 140), fill(0xF1E3C4))
        c.save()
        c.rotate(-6)
        text(c, "BETO", 0, 10, 110, 0x1C3D8A, name=HAND)
        c.restore()
        text(c, "com a mamãe", 0, 90, 30, 0x1C3D8A, name=HAND)
    c.restore()


def hold_foto(c, x, y):
    foto(c, x + 10, y - 40, s=0.42)


def hold_familia(c, x, y):
    """An old family photo (mom, dad, Beto) held up."""
    c.save()
    c.translate(x + 10, y - 40)
    c.scale(0.42, 0.42)
    c.rotate(5)
    shape(c, rrect_path(-150, -190, 300, 330, 10), 0xFFF8E7, w=6, k=0.0)
    _foto_front(c, ("pai", "beto", "mae_beto"), s=0.36)
    c.drawRect(skia.Rect.MakeLTRB(-130, -170, 130, 110), fill(0xC08A50, 60))
    c.restore()


# =========================================================================== overlays
def login(t0, t1, y=760):
    """A big phone login screen: user '???', then ACESSO NEGADO in red halfway through."""
    def fn(c, t):
        k = min(1.0, (t - t0) / 0.25)
        c.save()
        c.translate(540, y)
        c.scale(k, k)
        shape(c, rrect_path(-260, -330, 520, 660, 50), 0x212529, w=6, k=0.0)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-230, -290, 230, 290), 30, 30), fill(0xF8F9FA))
        text(c, "ENTRAR", 0, -200, 54, 0x7048E8, name=FONT)
        for j, (lab, val) in enumerate((("USUÁRIO:", "???"), ("SENHA:", "******"))):
            yy = -100 + j * 130
            text(c, lab, -110, yy, 30, 0x495057, name=FONT)
            shape(c, rrect_path(-190, yy + 15, 380, 70, 16), 0xFFFFFF, w=4, k=0.0)
            text(c, val, 0, yy + 66, 40, 0x343A40, name=FONT)
        if t > (t0 + t1) / 2:
            shape(c, rrect_path(-200, 180, 400, 80, 20), 0xFA5252, w=5, k=0.0)
            text(c, "ACESSO NEGADO", 0, 236, 38, 0xFFFFFF, name=FONT)
        c.restore()
    return (t0, t1, fn)


def suspense(t0, t1, a=110):
    """Dark vignette for the lonely / suspense moments."""
    def fn(c, t):
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 960), 1100,
                                                   [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(a, 10, 10, 30)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), p)
    return (t0, t1, fn)
