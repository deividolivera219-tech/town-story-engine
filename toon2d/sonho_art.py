"""Art for 'Beto tinha vergonha de contar seu maior sonho!': Beto as a doctor (grandma's dream), the football player,
the phone with the growing follower count and kind comments, the phone on a tripod with a ring light, a dreamy cloud
frame for imagined scenes, a house key, a framed photo of mom, a trophy. Emotional, inspiring; no comedy."""
import copy
import math

import skia

from . import character as ch
from . import espirro as ES
from . import sistema_art as SA
from . import cenarios as CN
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle

FONT = "Montserrat-900.ttf"


def looks(base):
    L = dict(base)
    med = copy.copy(L["beto"])
    med.fx = dict(med.fx)
    med.fx["body"] = SA.jaleco()
    L["beto_medico"] = med
    jog = copy.copy(L["e2"])
    jog.shirt = jog.sleeve = 0xE03131
    jog.pants = 0xFFFFFF
    L["jogador"] = jog
    return L


# =========================================================================== hand-held things
def celular(c, x, y):
    shape(c, rrect_path(x - 34, y - 120, 68, 124, 14), 0x212529, w=5, k=0.0)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 26, y - 110, x + 26, y - 8), 8, 8), fill(0x74C0FC))
    c.drawCircle(x, y - 60, 14, fill(0xFF6B6B))


def chave(c, x, y):
    c.drawCircle(x, y - 70, 26, stroke(INK, 12))
    c.drawCircle(x, y - 70, 26, stroke(0xF2C230, 7))
    c.drawLine(x, y - 44, x, y + 40, stroke(INK, 12))
    c.drawLine(x, y - 44, x, y + 40, stroke(0xF2C230, 7))
    for dy in (20, 36):
        c.drawLine(x, y + dy, x + 22, y + dy, stroke(0xF2C230, 7))


def taca(c, x, y):
    shape(c, poly_path([(x - 60, y - 190), (x + 60, y - 190), (x + 40, y - 90), (x - 40, y - 90)], smooth=True),
          0xF2C230, w=5)
    shape(c, rrect_path(x - 12, y - 95, 24, 60, 6), 0xF2C230, w=4)
    shape(c, rrect_path(x - 45, y - 40, 90, 30, 6), 0xC9902E, w=4)


def bola_pe(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    circle(c, 0, 0, 60, 0xFFFFFF, w=6)
    for a in range(0, 360, 72):
        r = math.radians(a)
        c.drawCircle(math.cos(r) * 34, math.sin(r) * 34, 13, fill(INK))
    c.drawCircle(0, 0, 15, fill(INK))
    c.restore()


# =========================================================================== world props
def tripe(c, x, y, s=1.0, rec=0.0):
    """A phone on a tripod in front of a ring light; rec 1 shows the red REC dot."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx in (-90, 0, 90):
        c.drawLine(0, -520, dx, 0, stroke(INK, 14))
        c.drawLine(0, -520, dx, 0, stroke(0x495057, 8))
    CN.glow(c, 0, -700, 260, 0xFFF9DB, 150)
    c.drawCircle(0, -700, 170, stroke(INK, 46))
    c.drawCircle(0, -700, 170, stroke(0xFFFDF0, 34))
    shape(c, rrect_path(-60, -800, 120, 210, 16), 0x212529, w=5, k=0.0)
    if rec > 0.5:
        c.drawCircle(30, -770, 14, fill(0xFA5252))
    c.restore()


def retrato(c, x, y, s=1.0):
    """A framed photo of Beto's mom (drawn small inside)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-150, -390, 300, 390, 16), 0xC08A50, w=7)
    c.drawRect(skia.Rect.MakeLTRB(-120, -360, 120, -30), fill(0xFFE8CC))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-120, -360, 120, -30))
    ch.draw(c, ES.LOOKS["mae_beto"], dict(ch.POSE, x=0, y=170, s=0.62, expr="happy"), 0.0)
    c.restore()
    c.drawRect(skia.Rect.MakeLTRB(-120, -360, 120, -30), stroke(INK, 5))
    c.restore()


# =========================================================================== overlays
def sonhando(t0, t1, tint=0xFFFFFF):
    """Dreamy cloud frame around the screen: this is imagined."""
    def fn(c, t):
        k = min(1.0, (t - t0) / 0.3)
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 960), 1100,
                                                   [skia.ColorSetARGB(0, 255, 255, 255),
                                                    skia.ColorSetARGB(int(200 * k), 255, 255, 255)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), p)
        for k_ in range(22):
            a = k_ / 22 * math.tau + t * 0.15
            x = 540 + math.cos(a) * 640
            y = 960 + math.sin(a) * 1060
            c.drawCircle(x, y, 150 + 30 * math.sin(k_ * 2.1 + t), fill(tint, int(235 * k)))
    return (t0, t1, fn)


def perfil(t0, t1, n0, n1, y=640, comments=(), hearts=True):
    """Social profile card: '@BETO' with followers counting n0 -> n1, then kind comments popping in."""
    def fn(c, t):
        u = min(1.0, max(0.0, (t - t0) / max(0.1, (t1 - t0) * 0.6)))
        k = min(1.0, (t - t0) / 0.25)
        n = int(n0 + (n1 - n0) * (u ** 2))
        c.save()
        c.translate(540, y)
        c.scale(k, k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-400, -130, 400, 130), 40, 40), fill(0xFFFFFF, 240))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-400, -130, 400, 130), 40, 40), stroke(0x7048E8, 8))
        circle(c, -290, 0, 80, 0xF5D0B0, w=6, k=0.0)
        c.drawCircle(-320, -10, 10, fill(INK))
        c.drawCircle(-260, -10, 10, fill(INK))
        c.drawArc(skia.Rect.MakeLTRB(-320, 0, -260, 40), 20, 140, False, stroke(INK, 6))
        text(c, "@BETO", 80, -30, 64, 0x212529, name=FONT)
        txt = ("%.1f MI" % (n / 1e6)).replace(".", ",") if n >= 1_000_000 else "{:,}".format(n).replace(",", ".")
        text(c, txt + " SEGUIDORES", 80, 60, 46, 0x7048E8, name=FONT)
        c.restore()
        for j, (msg, tc) in enumerate(comments):
            if t < tc:
                continue
            kk = min(1.0, (t - tc) / 0.25)
            yy = y + 200 + j * 100
            c.save()
            c.translate(540, yy)
            c.scale(kk, kk)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-360, -48, 360, 48), 30, 30), fill(0xFFFFFF, 235))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-360, -48, 360, 48), 30, 30), stroke(INK, 4))
            text(c, msg, 0, 14, 40, 0x343A40, name=FONT)
            c.restore()
    return (t0, t1, fn)


def flash_foto(t0, t1):
    """Soft warm vignette for the closing lines."""
    def fn(c, t):
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 900), 1200,
                                                   [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(130, 60, 30, 10)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), p)
    return (t0, t1, fn)


# =========================================================================== a football pitch
def campo(c):
    import random
    from . import scenes as S
    X0, X1, G = S.X0, S.X1, S.FLOOR
    S._vgrad(c, X0, -1000, X1, 700, 0x74C0FC, 0xD0EBFF)
    rnd = random.Random(7)
    c.drawRect(skia.Rect.MakeLTRB(X0, 300, X1, 1000), fill(0x5C677D))              # stands
    for row in range(9):
        y = 340 + row * 72
        for k in range(int((X1 - X0) / 50)):
            x = X0 + k * 50 + (row % 2) * 25
            c.drawCircle(x, y, 19, fill(rnd.choice([0xF6C9A4, 0xE3A877, 0xB97A50, 0x7E4E31])))
            c.drawRect(skia.Rect.MakeLTRB(x - 19, y + 17, x + 19, y + 52),
                       fill(rnd.choice([0xE03131, 0xFFFFFF, 0xFFD43B, 0x1971C2])))
    c.drawRect(skia.Rect.MakeLTRB(X0, 1000, X1, G + 2000), fill(0x2F9E44))
    for k in range(int((X1 - X0) / 160) + 1):
        if k % 2:
            c.drawRect(skia.Rect.MakeLTRB(X0 + k * 160, 1000, X0 + k * 160 + 160, G + 2000), fill(0x37B24D))
    c.drawLine(X0, 1180, X1, 1180, stroke(0xFFFFFF, 8))
    c.drawRect(skia.Rect.MakeLTRB(860, 900, 1260, 1180), stroke(0xFFFFFF, 14))     # goal
    for k in range(10):
        c.drawLine(860 + k * 40, 900, 860 + k * 40, 1180, stroke(0xFFFFFF, 2, 160))


def _reg():
    from . import scenes as S
    S.SCENES.update(campo=campo)


_reg()
