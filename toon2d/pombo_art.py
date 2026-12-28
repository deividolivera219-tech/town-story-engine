"""Art for the 'Quem perde vira pombo' series: pigeons (each wears the scarf colour of the kid it used to be), the
school bell tower, bread, the tug-of-war rope, a tree and the 'PARTE 2' end card. Original art."""
import math

import skia

from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text, font

FONT = "Montserrat-900.ttf"
GREY, GREY_D = 0x9AA3B0, 0x6E7887


def pombo(c, x, y, s=1.0, flap=0.0, flip=1, cap=0xE03131, a=1.0, look=0.0):
    """A chubby pigeon, feet at (x, y). flap: keep it rising to make the wings beat. cap: scarf colour."""
    if a <= 0.02 or x < -2000:
        return
    c.save()
    c.translate(x, y)
    cap = int(cap)
    c.scale(s * (1 if flip >= 0 else -1), s)
    for dx in (-18, 18):                                                    # legs
        c.drawLine(dx, -40, dx, 0, stroke(0xE8590C, 8))
        c.drawLine(dx - 14, 0, dx + 14, 0, stroke(0xE8590C, 8))
    shape(c, ellipse_path(0, -110, 92, 78), GREY, k=0.14)                   # body
    shape(c, ellipse_path(10, -95, 55, 45), 0xC9CFD8, w=0, k=0.0)
    wa = math.sin(flap * 25) * 55 if flap > 0 else 0
    c.save()                                                                # wing
    c.translate(-25, -125)
    c.rotate(-wa - 10)
    shape(c, ellipse_path(-45, 0, 70, 34), GREY_D, k=0.1)
    c.restore()
    shape(c, ellipse_path(60, -205, 52, 50), GREY, k=0.14)                  # head
    shape(c, ellipse_path(58, -170, 40, 16), 0x63C2A8, w=0, k=0.0)         # shiny neck
    shape(c, poly_path([(100, -212), (142, -200), (100, -190)]), 0xF59F00, w=5)
    circle(c, 76, -215, 14, 0xFFFFFF, w=4)
    c.drawCircle(80 + 4 * look, -215, 7, fill(INK))
    shape(c, poly_path([(10, -165), (110, -165), (100, -140), (20, -140)]), cap, w=5)   # scarf
    shape(c, poly_path([(20, -150), (-15, -110), (5, -105), (35, -145)]), cap, w=5)
    c.restore()


def bando(c, x, y, s=1.0, n=5, flap=0.0, a=1.0):
    """A flock flying together (centre at x, y), as used to carry Beto."""
    if a <= 0.02 or x < -2000:
        return
    cols = (0xE03131, 0x1C7ED6, 0x37B24D, 0xF59F00, 0xAE3EC9, 0x0CA678, 0xF06595)
    for k in range(int(n)):
        ang = k / max(1, n) * math.tau
        px = x + math.cos(ang) * 200 * s
        py = y + math.sin(ang) * 70 * s + math.sin(flap * 9 + k) * 12 * s
        pombo(c, px, py, 0.7 * s, flap + k * 0.13, 1 if k % 2 else -1, cols[k % len(cols)])


def torre(c, x, y, s=1.0, ring=0.0):
    """The school bell tower with stairs up the front (feet at y, about 1500 tall). ring swings the bell."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-230, -1350, 460, 1350, 10), 0xD9774B, k=0.08)
    for k in range(1, 18):
        c.drawLine(-230, -k * 75, 230, -k * 75, stroke(0xB35A33, 4))
    for k in range(9):                                                      # zig-zag stairs
        yy = -k * 150
        x0, x1 = (-190, 190) if k % 2 == 0 else (190, -190)
        c.drawLine(x0, yy - 10, x1, yy - 150, stroke(INK, 22))
        c.drawLine(x0, yy - 10, x1, yy - 150, stroke(0xF2E2C4, 14))
    shape(c, rrect_path(-270, -1600, 540, 260, 12), 0xF2E2C4, k=0.06)       # belfry
    shape(c, rrect_path(-170, -1570, 340, 210, 90), 0x3B2F2F, w=4, k=0)
    shape(c, poly_path([(-300, -1600), (0, -1830), (300, -1600)]), 0x1C7ED6, k=0.1)
    c.save()
    c.translate(0, -1560)
    c.rotate(math.sin(ring * 18) * 28 if ring > 0 else 0)
    shape(c, poly_path([(-70, 150), (-50, 30), (0, 0), (50, 30), (70, 150)], smooth=False), 0xF2C230, k=0.15)
    circle(c, 0, 165, 20, 0xB08900, w=4)
    c.restore()
    c.restore()


def pao(c, x, y):
    """A loaf of bread in the hand."""
    c.save()
    c.translate(x, y - 10)
    c.rotate(-15)
    shape(c, ellipse_path(0, 0, 70, 34), 0xE0A458, k=0.15)
    for dx in (-30, 0, 30):
        c.drawLine(dx - 8, -18, dx + 8, 14, stroke(0xB8742C, 5))
    c.restore()


def corda(c, x, y, x2=0.0, s=1.0, a=1.0):
    """The tug-of-war rope from x to x2 at hand height y, with a red flag in the middle."""
    if a <= 0.02 or x < -2000:
        return
    c.drawLine(x, y, x2, y, stroke(INK, 26))
    c.drawLine(x, y, x2, y, stroke(0xD9B77A, 18))
    m = (x + x2) / 2
    shape(c, poly_path([(m, y), (m - 30, y + 70), (m + 30, y + 70)]), 0xE03131, w=4)


def arvore(c, x, y, s=1.0):
    """A sturdy tree (trunk base at y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-45, 0), (-30, -420), (30, -420), (45, 0)]), 0x8B5A2B, k=0.1)
    for (dx, dy, r) in ((-140, -520, 150), (130, -540, 160), (0, -680, 190), (-60, -430, 120), (80, -420, 120)):
        shape(c, ellipse_path(dx, dy, r, r * 0.85), 0x51A93E, k=0.12)
    c.restore()


def parte_f(n, t0, top="CONTINUA...", msg=None):
    """End card: 'CONTINUA...' + 'SEGUE PRA VER A PARTE n', popping in at t0."""
    def fn(c, t):
        u = min(1.0, max(0.0, (t - t0) / 0.35))
        k = 1.0 if u >= 1 else (1 - (1 - u) ** 3) * 1.08
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000, int(150 * u)))
        c.save()
        c.translate(540, 1280)
        c.scale(k, k)
        c.rotate(-4)
        text(c, top, 0, 0, 120, 0xFFD43B, name=FONT, outline=10)
        c.restore()
        pulse = 1 + 0.05 * math.sin(max(0.0, t - t0) * 7)
        c.save()
        c.translate(540, 1480)
        c.scale(k * pulse, k * pulse)
        txt = msg or "ME SEGUE PRA VER A PARTE %d" % n
        f = font(52, FONT)
        lw = f.measureText(txt)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-lw / 2 - 40, -70, lw / 2 + 40, 50), 30, 30),
                    fill(0xFE2C55))
        c.drawString(txt, -lw / 2, 8, f, fill(0xFFFFFF))
        c.restore()
    return fn


from .burro_art import trofeu  # noqa: E402,F401  (Alfredo takes the credit)
