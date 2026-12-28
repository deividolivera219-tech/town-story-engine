"""Art for the batch chinelo / senha / niver / risada / pizza: a countdown stopwatch, a big phone lock screen, a
pizza with slices that go away, a slice in the hand, a party hat, a teddy bear and a school photo camera on legs."""
import math

import skia

from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


def timer(c, x, y, s=1.0, v=10.0, a=1.0):
    """A red stopwatch showing the seconds left (v), centred at (x, y)."""
    if x < -2000 or a <= 0.01:
        return
    n = max(0, int(math.ceil(v - 1e-6)))
    c.save()
    c.translate(x, y)
    k = s * (1 + 0.12 * max(0.0, 1 - (math.ceil(v) - v) * 4))       # a little pulse on every new second
    c.scale(k, k)
    shape(c, rrect_path(-26, -175, 52, 40, 10), 0x495057, w=6)
    circle(c, 0, 0, 150, 0xFFFFFF if n > 3 else 0xFFE3E3, w=10)
    c.drawCircle(0, 0, 150, stroke(0xE03131, 18))
    ang = -90 + 360 * (n / 10.0)
    p = skia.Path()
    p.moveTo(0, 0)
    p.arcTo(skia.Rect.MakeLTRB(-120, -120, 120, 120), -90, 360 * (n / 10.0), False)
    p.close()
    c.drawPath(p, fill(0xFF8787, 120))
    c.drawLine(0, 0, 105 * math.cos(math.radians(ang)), 105 * math.sin(math.radians(ang)), stroke(INK, 10))
    text(c, str(n), 0, 44, 130, 0xE03131 if n <= 3 else INK, name=FONT, outline=0)
    c.restore()


def senha(c, x, y, s=1.0, txt="", st=0.0, a=1.0):
    """A big phone lock screen centred at (x, y): the password typed so far (txt); st 1 = wrong (red), 2 = open."""
    if x < -2000 or a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-230, -400, 460, 800, 60), 0x2E3240, w=9)
    top, bot = (0x4C6EF5, 0x9775FA) if st < 1.5 else (0x40C057, 0x94D82D)
    if 0.5 < st < 1.5:
        top, bot = 0xE03131, 0xFF8787
    paint = skia.Paint(AntiAlias=True)
    paint.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -370), skia.Point(0, 370)],
                                                   [skia.Color(*_rgb(top)), skia.Color(*_rgb(bot))]))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-205, -370, 205, 370), 40, 40), paint)
    if st < 1.5:                                                    # padlock
        c.drawArc(skia.Rect.MakeLTRB(-45, -300, 45, -200), 180, 180, False, stroke(0xFFFFFF, 14))
        shape(c, rrect_path(-60, -255, 120, 90, 16), 0xFFFFFF, w=0)
    else:
        circle(c, 0, -230, 70, 0xFFFFFF, w=0)
        c.drawPath(poly_path([(-32, -232), (-8, -205), (36, -255)], close=False), stroke(0x2F9E44, 16))
    text(c, "SENHA", 0, -110, 56, 0xFFFFFF, name=FONT)
    shape(c, rrect_path(-175, -60, 350, 110, 26), 0xFFFFFF, w=0)
    t = txt.upper()
    size = min(64.0, 64.0 * 300 / max(1.0, 38.0 * max(1, len(t))))
    text(c, t if t else "_", 0, 20, size, INK, name=FONT)
    if 0.5 < st < 1.5:
        text(c, "ERRADO!", 0, 160, 62, 0xFFFFFF, name=FONT)
    elif st > 1.5:
        text(c, "ABRIU!", 0, 160, 66, 0xFFFFFF, name=FONT)
    else:
        for i in range(10):                                         # keypad dots
            cx, cy = -110 + (i % 3) * 110, 120 + (i // 3) * 70
            if i == 9:
                cx = 0
            c.drawCircle(cx, cy, 24, fill(0xFFFFFF, 90))
    c.restore()


def _rgb(h):
    return (h >> 16) & 255, (h >> 8) & 255, h & 255, 255


def _slice_path(r, a0, a1):
    p = skia.Path()
    p.moveTo(0, 0)
    p.arcTo(skia.Rect.MakeLTRB(-r, -r, r, r), a0, a1 - a0, False)
    p.close()
    return p


def pizza(c, x, y, s=1.0, n=8.0, half=0.0):
    """A pizza on a plate centred at (x, y), seen from above: n of 8 slices left; half 1 = the last one half eaten."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s * 0.62)
    circle(c, 0, 0, 250, 0xF1F3F5, w=8)
    k = int(round(n))
    for i in range(k):
        a0 = -90 + i * 45
        r = 205
        a1 = a0 + (45 if not (i == k - 1 and half > 0.5) else 22)
        shape(c, _slice_path(r, a0, a1), 0xF4B860, w=7, k=0.05)          # crust
        c.drawPath(_slice_path(r - 22, a0 + 2, a1 - 2), fill(0xFFD43B))   # cheese
        for j in range(2):                                                  # pepperoni
            am = math.radians(a0 + (a1 - a0) * (0.35 + 0.35 * j))
            rr = 80 + 55 * j
            c.drawCircle(rr * math.cos(am), rr * math.sin(am), 20, fill(0xE03131))
    c.restore()


def fatia(c, x, y, rot=0.0, s=1.0):
    """One pizza slice held at (x, y) (tip up)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, poly_path([(-55, 10), (55, 10), (0, -130)]), 0xFFD43B, w=6)
    shape(c, rrect_path(-62, -4, 124, 30, 14), 0xF4B860, w=6)
    for (px, py) in ((-12, -30), (14, -70), (-2, -100)):
        c.drawCircle(px, py, 12, fill(0xE03131))
    c.restore()


def fatia_mao(c, x, y):
    fatia(c, x, y - 20, rot=-15, s=0.8)


def chapeu(c, x, hy):
    """A striped party hat worn on the head (use as pose 'over': it gets the head centre hy)."""
    top = hy - 104 * 0.85
    shape(c, poly_path([(-60, top + 10), (60, top + 10), (8, top - 150)]), 0xF06595, w=7)
    for k in range(3):
        yy = top - 30 - k * 40
        hw = 52 - k * 15
        c.drawLine(-hw, yy, hw, yy - 8, stroke(0xFFD43B, 12))
    circle(c, 8, top - 156, 20, 0xFFD43B, w=6)


def urso(c, x, y, s=1.0):
    """A small brown teddy bear sitting at (x, y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sx in (-1, 1):
        circle(c, sx * 46, -118, 22, 0xA0703C, w=6)
        circle(c, sx * 40, -8, 26, 0xA0703C, w=6)
    shape(c, rrect_path(-50, -80, 100, 90, 40), 0xA0703C, w=6)
    circle(c, 0, -115, 52, 0xB98552, w=6)
    circle(c, 0, -98, 20, 0xE6C49A, w=0)
    c.drawCircle(-18, -125, 7, fill(INK))
    c.drawCircle(18, -125, 7, fill(INK))
    c.drawCircle(0, -102, 7, fill(INK))
    c.restore()


def urso_mao(c, x, y):
    urso(c, x + 10, y + 60, 0.75)


def fotografo_cam(c, x, y, s=1.0, flash=0.0):
    """A big camera on a tripod standing at (x, y); flash 0..1 = the flash going off."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx in (-70, 0, 70):
        c.drawLine(0, -330, dx, 0, stroke(INK, 10))
    shape(c, rrect_path(-110, -470, 220, 150, 20), 0x343A40, w=7)
    circle(c, 0, -395, 50, 0x74C0FC, w=8)
    shape(c, rrect_path(40, -510, 60, 40, 8), 0xE9ECEF, w=5)
    if flash > 0.01:
        c.drawCircle(70, -490, 260 * flash, fill(0xFFFFFF, int(220 * flash)))
    c.restore()


def balao_ar(c, x, y, s=1.0, col=0xF06595):
    """A party balloon floating at (x, y) with its string."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawLine(0, 70, 10, 260, stroke(INK, 4))
    shape(c, skia.Path().addOval(skia.Rect.MakeLTRB(-60, -80, 60, 75)), int(col), w=6, k=0.15)
    c.drawCircle(-22, -30, 14, fill(0xFFFFFF, 140))
    c.restore()
