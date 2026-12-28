"""Art for 'Nessa cidade, os garotos bonzinhos só namoravam garotas confusas!': the bouquet, the romantic surprise
(heart arch, balloons, candles, banner), the phone held in a hand and the full-screen chat with message bubbles
that pop in one by one (sent / 'visualizado'). Original art."""
import math

import skia

from . import character as ch
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


def buque(c, x, y):
    """A bouquet of flowers held up."""
    for j, cc in enumerate((0xFF5D8F, 0xFFD23C, 0xE2453C, 0xFF8FB1, 0xFFFFFF)):
        a = -2.0 + j * 0.45
        fx, fy = x + math.cos(a) * 55, y - 120 + math.sin(a) * 40
        c.drawLine(x, y, fx, fy + 20, stroke(0x3F8A3A, 7))
        for k in range(5):
            b = k / 5 * 2 * math.pi
            c.drawCircle(fx + math.cos(b) * 16, fy + math.sin(b) * 16, 14, fill(cc))
        c.drawCircle(fx, fy, 9, fill(0xFFE066))
    shape(c, poly_path([(x - 40, y - 40), (x + 40, y - 40), (x + 10, y + 50), (x - 10, y + 50)]), 0xFFFFFF, w=4)


def presente(c, x, y):
    """A gift box with a red bow."""
    shape(c, rrect_path(x - 60, y - 110, 120, 100, 8), 0xF783AC, w=5)
    c.drawRect(skia.Rect.MakeLTRB(x - 10, y - 110, x + 10, y - 10), fill(0xE03131))
    c.drawCircle(x - 22, y - 122, 18, fill(0xE03131))
    c.drawCircle(x + 22, y - 122, 18, fill(0xE03131))


def celular(c, x, y):
    """Phone held in the hand, screen glowing."""
    c.save()
    c.translate(x, y)
    c.rotate(-12)
    shape(c, rrect_path(-30, -95, 60, 110, 12), 0x2E3240, w=5, k=0)
    shape(c, rrect_path(-23, -86, 46, 90, 8), 0xE8F6FF, w=0, k=0.2)
    c.restore()


def surpresa(c, x, y, s=1.0, ph=0.0):
    """The huge romantic surprise: heart arch of balloons, banner, candles and rose petals."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(15):                                                    # heart-shaped arch of balloons
        a = math.pi * k / 14
        bx, by = -math.cos(a) * 380, -380 - math.sin(a) * 420
        col = (0xFF6B6B, 0xF783AC, 0xFFFFFF)[k % 3]
        c.drawLine(bx, by + 40, bx * 0.9, -20, stroke(0xADB5BD, 2))
        circle(c, bx, by + 6 * math.sin(ph * 3 + k), 46, col, w=4)
    shape(c, rrect_path(-330, -760, 660, 120, 20), 0xE03131, w=7)            # banner
    text(c, "LETÍCIA, TE AMO!", 0, -682, 56, 0xFFFFFF, name=FONT)
    ch._heart(c, 0, -470, 120, 0xE03131)
    for k in range(7):                                                     # candles
        cx = -300 + k * 100
        shape(c, rrect_path(cx - 12, -80, 24, 70, 6), 0xFFF9DB, w=3)
        fl = 1 + 0.2 * math.sin(ph * 12 + k)
        c.drawOval(skia.Rect.MakeLTRB(cx - 9, -110 - 14 * fl, cx + 9, -82), fill(0xFFA94D))
    c.restore()


def chat(t0, t1, title, msgs, y=900):
    """Full-screen phone chat. msgs: (text, appear_time, side) with side 1 = sent (right, green),
    -1 = received (left, white). A trailing '✓✓' text line shows as a grey note."""
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.25)
        c.save()
        c.translate(540, y)
        c.scale(u, u)
        shape(c, rrect_path(-340, -560, 680, 1120, 70), 0x1E1E24, w=10)
        c.drawRect(skia.Rect.MakeLTRB(-300, -480, 300, 480), fill(0xECE5DD))
        c.drawRect(skia.Rect.MakeLTRB(-300, -480, 300, -360), fill(0x128C7E))
        circle(c, -220, -420, 38, 0xFFD6E6, w=4)
        text(c, title, 30, -402, 46, 0xFFFFFF, name=FONT)
        shown = [m for m in msgs if t >= m[1]][-6:]
        for j, (m, ts, side) in enumerate(shown):
            yy = -280 + j * 130
            k = min(1.0, (t - ts) / 0.15)
            if side == 0:
                text(c, m, 0, yy + 14, 28, 0x868E96, name=FONT)
                continue
            wd = min(540, len(m) * 22 + 60)
            bx = 270 - wd if side > 0 else -270
            c.save()
            c.translate(bx + wd / 2, yy)
            c.scale(k, k)
            shape(c, rrect_path(-wd / 2, -50, wd, 100, 26), 0xDCF8C6 if side > 0 else 0xFFFFFF, w=4)
            text(c, m, 0, 12, 32, 0x212529, name=FONT)
            c.restore()
        c.restore()
    return (t0, t1, fn)
