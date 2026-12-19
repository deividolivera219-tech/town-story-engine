"""Art for 'Beto descobriu que sua mãe nunca disse que o amava...': the glowing heart mark on the hand, the "EU TE AMO"
speech bubble (a world prop that follows the camera), the 100-declarations counter, a baby bundle, the mother's work
tools (tray, broom, pan, sewing) and a warm sepia tint for memories. Original art; an emotional story, no comedy."""
import math

import skia

from . import scenes as S
from . import cenarios as CN
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle

G = S.FLOOR
PINK, GOLD = 0xFF5C8A, 0xF2C230
FONT = "Montserrat-900.ttf"


def heart_path(x, y, r):
    p = skia.Path()
    p.moveTo(x, y + r * 0.9)
    p.cubicTo(x - r * 1.6, y - r * 0.2, x - r * 0.8, y - r * 1.4, x, y - r * 0.5)
    p.cubicTo(x + r * 0.8, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r * 0.9)
    p.close()
    return p


def heart(c, x, y, r, color=PINK, w=4):
    c.drawPath(heart_path(x, y, r), fill(color))
    if w:
        c.drawPath(heart_path(x, y, r), stroke(INK, w))


# =========================================================================== the mark (a hold: drawn at the hand)
def marca(c, x, y):
    CN.glow(c, x, y, 75, PINK, 230)
    heart(c, x, y, 32, 0xFFB3C9, 4)


# =========================================================================== the speech bubble (a world prop)
def balao(txt, color=PINK):
    """Prop factory: a round speech bubble with `txt`; a = 0..1 pops it in, tail points down-left (side=-1 flips)."""
    def fn(c, x, y, s=1.0, a=1.0, side=1.0):
        if a <= 0.02:
            return
        k = min(1.0, a)
        c.save()
        c.translate(x, y)
        c.scale(s * k, s * k)
        f = len(txt) * 32 + 150
        c.drawPath(poly_path([(-side * 30, 40), (-side * 90, 120), (-side * 80, 30)]), fill(0xFFFFFF))
        c.drawPath(poly_path([(-side * 30, 40), (-side * 90, 120), (-side * 80, 30)], close=False), stroke(INK, 6))
        shape(c, rrect_path(-f / 2, -70, f, 130, 60), 0xFFFFFF, w=6, k=0.0)
        heart(c, -f / 2 + 55, -5, 22, PINK, 3)
        text(c, txt, 32, 14, 50, color, name=FONT)
        c.restore()
    return fn


def sussurro(c, x, y, s=1.0, a=1.0):
    """A small dotted whisper cloud: 'eu te amo, meu filho...' (no mark)."""
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(255 * min(a, 1.0)))
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-300, -60, 600, 120, 60), 0xFFF4F7, w=5, k=0.0)
    for k, r in enumerate((14, 9)):
        c.drawCircle(-200 - k * 30, 80 + k * 28, r, fill(0xFFF4F7))
        c.drawCircle(-200 - k * 30, 80 + k * 28, r, stroke(INK, 3))
    text(c, "eu te amo, meu filho...", 0, 14, 40, 0xC2185B, name=FONT)
    c.restore()


# =========================================================================== hand-held things
def bebe(c, x, y):
    """A baby wrapped in a blanket, held in the arms."""
    shape(c, ellipse_path(x - 20, y - 30, 90, 55), 0xBFE3FF, w=5, k=0.1)
    circle(c, x + 50, y - 50, 34, 0xF5D0B0, w=4)
    c.drawCircle(x + 40, y - 52, 4, fill(INK))
    c.drawCircle(x + 60, y - 52, 4, fill(INK))


def bandeja(c, x, y):
    c.drawRect(skia.Rect.MakeLTRB(x - 90, y - 18, x + 90, y - 6), fill(0x9AA3B0))
    c.drawRect(skia.Rect.MakeLTRB(x - 90, y - 18, x + 90, y - 6), stroke(INK, 4))
    shape(c, rrect_path(x - 60, y - 70, 40, 52, 8), 0xFFFFFF, w=4)
    shape(c, rrect_path(x + 10, y - 60, 50, 42, 8), 0xF2C94C, w=4)


def vassoura(c, x, y):
    c.drawLine(x, y - 200, x, y + 220, stroke(INK, 16))
    c.drawLine(x, y - 200, x, y + 220, stroke(0xC08A50, 9))
    shape(c, poly_path([(x - 60, y + 300), (x + 60, y + 300), (x + 30, y + 210), (x - 30, y + 210)]), 0xE8C25A, w=5)


def panela(c, x, y):
    c.drawLine(x, y, x + 110, y - 10, stroke(INK, 16))
    c.drawLine(x, y, x + 110, y - 10, stroke(0x3A3A44, 9))
    shape(c, rrect_path(x + 100, y - 60, 170, 80, 24), 0x6B7280, w=5)
    for k in range(3):
        c.drawLine(x + 140 + k * 40, y - 80, x + 150 + k * 40, y - 140, stroke(0xFFFFFF, 6, 140))


def agulha(c, x, y):
    """Sewing: a shirt being mended, needle and thread."""
    shape(c, rrect_path(x - 80, y - 40, 160, 110, 16), 0x4DABF7, w=5, k=0.1)
    c.drawLine(x + 40, y - 60, x + 90, y - 120, stroke(0xC9CDD4, 5))
    c.drawPath(poly_path([(x + 40, y - 60), (x, y), (x - 30, y + 20)], close=False, smooth=True), stroke(0xE2453C, 3))


# =========================================================================== overlays
def contador(t0, t1, n0, n1=None, at=None, y=420):
    """'DECLARAÇÕES: 100' card; at time `at` it ticks from n0 to n1."""
    def fn(c, t):
        k = min(1.0, max(0.0, (t - t0) / 0.25))
        n = n1 if (at is not None and t >= at) else n0
        c.save()
        c.translate(540, y)
        c.scale(k, k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-380, -90, 380, 90), 40, 40), fill(0xFFFFFF, 235))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-380, -90, 380, 90), 40, 40), stroke(PINK, 8))
        heart(c, -290, 0, 40, PINK, 4)
        text(c, "EU TE AMO:", -60, 22, 56, 0x6B2040, name=FONT)
        sc = 1.25 if (at is not None and 0 <= t - at < 0.25) else 1.0
        c.save()
        c.translate(250, 0)
        c.scale(sc, sc)
        text(c, str(n), 0, 26, 76, PINK, name=FONT)
        c.restore()
        c.restore()
    return (t0, t1, fn)


def memoria(t0, t1, a=70):
    """Warm sepia wash + soft vignette for memories."""
    def fn(c, t):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0xC08A50, a))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 960), 1200, [skia.ColorSetARGB(0, 0, 0, 0),
                                                                                  skia.ColorSetARGB(150, 40, 20, 10)]))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), p)
    return (t0, t1, fn)


def lagrima(t0, t1, x, y, s=1.0):
    """A single tear running down (screen space, for close-ups)."""
    def fn(c, t):
        u = ((t - t0) / 1.2) % 1.0
        yy = y + u * 140 * s
        c.drawPath(poly_path([(x, yy - 26 * s), (x + 14 * s, yy), (x, yy + 14 * s), (x - 14 * s, yy)], smooth=True),
                   fill(0x8FD3FF, int(230 * (1 - u * 0.5))))
    return (t0, t1, fn)
