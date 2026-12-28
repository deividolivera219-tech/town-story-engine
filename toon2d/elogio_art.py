"""Art for 'Beto descobriu o segredo de Alfredo para ficar rico recebendo elogios!': the compliment machine (a big
purple cabinet with a hypnotic dish, blinking lights and a red button), the mysterious shop front, the shop's
back window with Beto peeking in, and the floating '+R$ 1' coins."""
import math

import skia

from . import character as ch
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


def maquina(c, x, y, s=1.0, on=1.0, ph=0.0, press=0.0):
    """The compliment machine. on 0..1 = lights and hypnotic waves; press 0..1 = red button glow."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if on > 0.02:                                                      # hypnotic waves from the dish
        for k in range(4):
            r = 120 + ((ph * 260 + k * 110) % 440)
            a = int(150 * on * (1 - (r - 120) / 440))
            c.drawCircle(0, -820, r, _ring(0xF06595, 14, a))
    shape(c, rrect_path(-260, -640, 520, 640, 30), 0x5F3DC4, w=9)       # cabinet
    shape(c, rrect_path(-220, -600, 440, 130, 16), 0x2B2140, w=6)       # screen
    text(c, "ELOGIÔMETRO", 0, -548, 44, 0xFFD43B if on > 0.5 else 0x6C5F8D, name=FONT)
    text(c, "9000", 0, -500, 34, 0x63E6BE if on > 0.5 else 0x4F4566, name=FONT)
    for k in range(5):                                                 # blinking lights
        lit = on > 0.5 and (int(ph * 6) + k) % 2 == 0
        circle(c, -180 + k * 90, -420, 26, [0xFFD43B, 0x63E6BE, 0xFF8787, 0x74C0FC, 0xFFD43B][k] if lit else 0x3B3355, w=5)
    for k in range(3):                                                 # dials
        circle(c, -150 + k * 150, -300, 50, 0xE9ECEF, w=6)
        a = math.radians(-120 + (ph * 200 * on + k * 70) % 240)
        c.drawLine(-150 + k * 150, -300, -150 + k * 150 + math.cos(a) * 38, -300 + math.sin(a) * 38, stroke(INK, 7))
    circle(c, 0, -150, 70 + 8 * press, 0xE03131 if press < 0.5 else 0xFF6B6B, w=8)   # the red button
    c.drawCircle(-20, -172, 16, fill(0xFFFFFF, 120))
    c.drawLine(0, -640, 0, -760, stroke(INK, 16))                     # antenna + dish
    shape(c, ellipse_path(0, -820, 120, 60), 0xADB5BD, w=7)
    circle(c, 0, -820, 22, 0xF06595 if on > 0.5 else 0x868E96, w=5)
    c.restore()


def _ring(col, w, a):
    p = stroke(col, w)
    p.setAlpha(max(0, min(255, a)))
    return p


def loja(c, x, y, s=1.0):
    """The mysterious little shop: dark windows, a crooked '???' sign, purple door."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-340, -720, 680, 720, 10), 0x495057, w=8)
    shape(c, rrect_path(-300, -690, 600, 110, 12), 0x212529, w=6)
    text(c, "LOJA ???", 0, -615, 62, 0xB197FC, name=FONT)
    shape(c, rrect_path(-80, -420, 160, 420, 14), 0x5F3DC4, w=7)       # door
    circle(c, 50, -200, 12, 0xFFD43B, w=3)
    for sx in (-1, 1):                                                 # dark windows with a pink glow
        shape(c, rrect_path(sx * 215 - 90, -500, 180, 200, 10), 0x2B2140, w=6)
        c.drawRect(skia.Rect.MakeLTRB(sx * 215 - 80, -490, sx * 215 + 80, -310), fill(0xF06595, 50))
    c.restore()


def janela_f(looks):
    """The shop's back window seen from inside; peek 0..1 = Beto's face rising into it."""
    def fn(c, x, y, s=1.0, peek=0.0, expr=0.0):
        c.save()
        c.translate(x, y)
        c.scale(s, s)
        shape(c, rrect_path(-170, -170, 340, 280, 12), 0x8B5A3C, w=8)
        rect = skia.Rect.MakeLTRB(-150, -150, 150, 90)
        c.drawRect(rect, fill(0x1B1F3B))
        if peek > 0.02:
            c.save()
            c.clipRect(rect)
            ch.draw(c, looks["beto"], dict(ch.POSE, x=0, y=420 - 260 * peek, s=0.62,
                                           expr="shock" if expr > 0.5 else "worried"), 0.0)
            c.restore()
        c.drawRect(rect, fill(0xA5D8FF, 40))
        c.drawLine(0, -150, 0, 90, stroke(0x8B5A3C, 10))
        c.drawLine(-150, -30, 150, -30, stroke(0x8B5A3C, 10))
        c.drawRect(rect, stroke(INK, 5))
        c.restore()
    return fn


def mais1(c, x, y, s=1.0, a=0.0):
    """Floating '+R$ 1' coin."""
    if a <= 0.02:
        return
    c.saveLayerAlpha(None, int(255 * min(a, 1.0)))
    circle(c, x - 70 * s, y, 34 * s, 0xFCC419, w=5)
    text(c, "1", x - 70 * s, y + 13 * s, 38 * s, 0x8F5B00, name=FONT)
    text(c, "+R$ 1", x + 40 * s, y + 16 * s, 50 * s, 0x2F9E44, name=FONT)
    c.restore()
