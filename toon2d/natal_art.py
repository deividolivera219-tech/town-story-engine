"""Christmas art for caro / ceia / milagre: a lit tree, a roast turkey, a panettone, a supper table (empty or full),
a glowing window, a wishing star, falling snow, a coin pile, a Santa hat, a bucket worn on the head, a pink tricycle
and a tin-can phone."""
import math

import skia

from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path

LIGHTS = (0xFF6B6B, 0xFFD43B, 0x4DABF7, 0x69DB7C, 0xF783AC)


def arvore_natal(c, x, y, s=1.0, lit=1.0, ph=0.0):
    """A Christmas tree standing on (x, y), about 700 tall at s=1; lights blink with ph."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-40, -110, 80, 110, 10), 0x8D5A3B, w=6)
    shape(c, rrect_path(-110, -70, 220, 70, 14), 0xE03131, w=6)           # pot
    for k, (w_, y0, y1) in enumerate(((300, -110, -360), (240, -280, -510), (170, -430, -650))):
        shape(c, poly_path([(-w_, y0), (w_, y0), (0, y1)]), 0x2F9E44, w=7, k=0.18)
    for j in range(16):
        a = (j * 2.39996) % 1.0
        yy = -150 - (j * 31) % 470
        half = 300 * (1 - (-yy - 110) / 560.0) * 0.85
        xx = (a * 2 - 1) * half
        on = lit > 0.5 and (int(ph * 3 + j) % 3 != 0)
        col = LIGHTS[j % 5]
        if on:
            c.drawCircle(xx, yy, 26, fill(col, 90))
        circle(c, xx, yy, 13, col if on else 0x868E96, w=4)
    estrela(c, 0, -660, 0.45, glow=lit, ph=ph)
    c.restore()


def estrela(c, x, y, s=1.0, glow=1.0, ph=0.0):
    """A shining five-point star centred at (x, y); glow 0..1 adds the halo and rays."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.01:
        r = 220 + 30 * math.sin(ph * 6)
        c.drawCircle(0, 0, r, fill(0xFFF3BF, int(110 * glow)))
        for k in range(12):
            ang = k * math.pi / 6 + ph * 0.6
            c.drawLine(math.cos(ang) * 130, math.sin(ang) * 130, math.cos(ang) * (r + 60), math.sin(ang) * (r + 60),
                       stroke(0xFFE066, 10, a=int(200 * glow)))
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rr = 120 if k % 2 == 0 else 52
        pts.append((math.cos(ang) * rr, math.sin(ang) * rr))
    shape(c, poly_path(pts), 0xFFD43B, w=8, k=0.2)
    c.restore()


def peru(c, x, y, s=1.0, glow=0.0):
    """A roast turkey on a platter, sitting on (x, y) (about 320 wide at s=1); glow makes it shine."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.01:
        c.drawCircle(0, -90, 230, fill(0xFFF3BF, int(150 * glow)))
    shape(c, ellipse_path(0, -14, 190, 34), 0xF1F3F5, w=6)
    for side in (-1, 1):                                                   # drumsticks
        shape(c, ellipse_path(side * 120, -80, 55, 40), 0xC8742E, w=6)
        circle(c, side * 175, -112, 20, 0xFFFFFF, w=5)
    shape(c, ellipse_path(0, -100, 140, 85), 0xD9822B, w=7, k=0.25)
    c.drawArc(skia.Rect.MakeLTRB(-90, -160, 40, -90), 200, 80, False, stroke(0xFFE8CC, 10, a=170))
    for k, xx in enumerate((-60, 0, 60)):
        circle(c, xx, -22, 14, (0x69DB7C, 0xFF6B6B, 0xFFD43B)[k], w=4)
    c.restore()


def panetone(c, x, y, s=1.0):
    """A panettone in its paper, sitting on (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, -140, 100, 60), 0xE8A33D, w=6, k=0.25)
    shape(c, rrect_path(-95, -150, 190, 150, 12), 0xF5F0E6, w=6)
    for k in range(5):
        c.drawLine(-70 + k * 35, -140, -70 + k * 35, -10, stroke(0xD0B98A, 4))
    shape(c, rrect_path(-95, -110, 190, 36, 6), 0xE03131, w=5)
    for xx, yy in ((-40, -160), (20, -175), (55, -150), (-10, -150)):
        circle(c, xx, yy, 9, 0x7B3F1E, w=0)
    c.restore()


def mesa_ceia(c, x, y, s=1.0, full=0.0, ph=0.0):
    """A supper table standing on (x, y), 700 wide; full 0 = only a biscuit pack and a juice bottle, 1 = a feast."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for xx in (-300, 300):
        shape(c, rrect_path(xx - 18, -300, 36, 300, 8), 0x8D5A3B, w=6)
    top = -300
    if full < 0.5:
        shape(c, rrect_path(-120, top - 70, 150, 70, 10), 0xF59F00, w=6)                     # biscuit pack
        c.drawLine(-100, top - 35, 10, top - 35, stroke(0xFFFFFF, 8))
        shape(c, rrect_path(90, top - 190, 70, 190, 18), 0xFF922B, w=6, a=230)                # juice bottle
        shape(c, rrect_path(105, top - 225, 40, 40, 8), 0x2F9E44, w=5)
    else:
        peru(c, -40, top, 0.95, glow=0.6 + 0.4 * math.sin(ph * 4) if full > 1.5 else 0.0)
        panetone(c, 250, top, 0.7)
        shape(c, ellipse_path(-270, top - 40, 85, 45), 0xFFF3BF, w=6)                         # rice
        shape(c, ellipse_path(-270, top - 70, 55, 25), 0xFFFFFF, w=4)
        shape(c, ellipse_path(140, top - 30, 70, 30), 0xD9A066, w=5)                          # farofa
        shape(c, rrect_path(-200, top - 230, 60, 150, 16), 0xE03131, w=5, a=230)
    shape(c, rrect_path(-370, top, 740, 44, 12), 0xFFFFFF, w=7)                               # cloth
    for k in range(9):
        c.drawLine(-350 + k * 88, top + 44, -350 + k * 88 + 44, top + 44, stroke(0xE03131, 8))
    c.restore()


def janela_luz(c, x, y, s=1.0, col=0x4DABF7, a=1.0, cover=0.0, ph=0.0):
    """A house window centred at (x, y) glowing col (blue = no supper, gold = miracle); cover 1 = a blanket over it."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    col = int(col)
    if a > 0.01:
        r = 330 + 25 * math.sin(ph * 5)
        c.drawCircle(0, 0, r, fill(col, int(90 * a)))
        c.drawCircle(0, 0, r * 0.7, fill(col, int(110 * a)))
    shape(c, rrect_path(-170, -200, 340, 400, 16), 0xFFFFFF, w=8)
    glass = col if a > 0.01 else 0x343A60
    shape(c, rrect_path(-145, -175, 290, 350, 8), glass, w=5, k=0.2)
    c.drawLine(0, -175, 0, 175, stroke(0xFFFFFF, 14))
    c.drawLine(-145, 0, 145, 0, stroke(0xFFFFFF, 14))
    if cover > 0.01:
        h = 380 * cover
        shape(c, rrect_path(-180, -200, 360, h, 20), 0xB197FC, w=7)
        for k in range(4):
            c.drawLine(-160 + k * 100, -190, -150 + k * 100, -200 + h - 10, stroke(0x9775FA, 8))
        if a > 0.01:                                        # the light still shines through
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-180, -200, 180, -200 + h), 20, 20),
                        fill(col, int(120 * a)))
    c.restore()


def neve(c, x, y, s=1.0, ph=0.0, a=1.0):
    """Snow falling over a 1500 x 2200 area whose bottom centre is (x, y); ph is time in seconds."""
    if x < -2000 or a <= 0.01:
        return
    for k in range(70):
        sx = ((k * 0.6180339) % 1.0) * 1500 - 750
        sp = 90 + (k * 37) % 80
        sy = (k * 131 + ph * sp) % 2200
        xx = x + (sx + 30 * math.sin(ph * 1.5 + k)) * s
        yy = y - 2200 * s + sy * s
        r = (6 + (k % 4) * 3) * s
        c.drawCircle(xx, yy, r, fill(0xFFFFFF, int(230 * a)))


def moedas(c, x, y, s=1.0, n=7.0):
    """A small pile of n coins on (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(int(n)):
        xx = (k % 4) * 46 - 70 + (k // 4) * 22
        yy = -18 - (k // 4) * 22
        shape(c, ellipse_path(xx, yy, 30, 16), 0xFCC419, w=5, k=0.2)
    c.restore()


def gorro(c, x, hy):
    """A red Santa hat worn on the head (pose 'over')."""
    top = hy - 104 * 0.85
    shape(c, poly_path([(-80, top + 20), (78, top + 20), (60, top - 70), (110, top - 30)], smooth=False), 0xE03131, w=7)
    circle(c, 118, top - 26, 26, 0xFFFFFF, w=6)
    shape(c, rrect_path(-92, top + 5, 184, 42, 20), 0xFFFFFF, w=6)


def balde(c, x, hy):
    """A bucket worn upside down over the head (pose 'over')."""
    shape(c, poly_path([(-118, hy + 40), (118, hy + 40), (86, hy - 120), (-86, hy - 120)]), 0x74C0FC, w=7, k=0.2)
    c.drawArc(skia.Rect.MakeLTRB(-110, hy - 40, 110, hy + 120), 20, 140, False, stroke(INK, 6))


def triciclo(c, x, y, s=1.0):
    """A small pink plastic tricycle standing on (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    circle(c, -110, -50, 50, 0xFFFFFF, w=7)
    circle(c, 90, -40, 40, 0xFFFFFF, w=7)
    c.drawLine(-110, -50, 90, -40, stroke(0xF783AC, 22))
    c.drawLine(-110, -50, -90, -190, stroke(0xF783AC, 22))
    c.drawLine(-130, -190, -50, -190, stroke(INK, 14))
    shape(c, rrect_path(20, -120, 90, 30, 12), 0xF06595, w=6)
    c.restore()


def tel_lata(c, x, y, s=1.0):
    """A tin-can telephone: two cans on a string, centred at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-120, 0)
    p.quadTo(0, 80, 120, 0)
    c.drawPath(p, stroke(0xC9A96E, 5))
    for xx in (-150, 150):
        shape(c, rrect_path(xx - 40, -55, 80, 110, 10), 0xADB5BD, w=6, k=0.25)
        c.drawLine(xx - 40, -25, xx + 40, -25, stroke(0x868E96, 4))
    c.restore()


def moedas_mao(c, x, y):
    moedas(c, x - 40, y + 30, 0.5, 5)


def panetone_mao(c, x, y):
    panetone(c, x, y + 50, 0.5)


def peru_mao(c, x, y):
    peru(c, x, y + 60, 0.55)


def bicicleta(c, x, y, s=1.0, col=0xE03131):
    """A bicycle (red, or col) standing on (x, y), about 420 wide at s=1."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for xx in (-140, 140):
        c.drawCircle(xx, -90, 90, stroke(INK, 14))
        c.drawCircle(xx, -90, 12, fill(INK))
    pts = [(-140, -90), (-40, -220), (100, -220), (0, -90), (-140, -90)]
    c.drawPath(poly_path(pts, close=False), stroke(int(col), 18))
    c.drawLine(100, -220, 140, -90, stroke(int(col), 18))
    c.drawLine(-40, -220, -55, -260, stroke(INK, 12))
    shape(c, rrect_path(-95, -278, 80, 26, 12), INK, w=0)
    c.drawLine(100, -220, 90, -280, stroke(INK, 12))
    c.drawLine(60, -285, 125, -280, stroke(INK, 12))
    c.restore()


def caixa(c, x, y, s=1.0):
    """A milk crate box standing on (x, y), 240 wide and 130 tall at s=1 (stand people on y - 130 * s)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-120, -130, 240, 130, 10), 0xF8F9FA, w=7)
    shape(c, rrect_path(-90, -105, 180, 60, 8), 0x4DABF7, w=5)
    c.drawLine(-60, -75, 60, -75, stroke(0xFFFFFF, 10))
    c.restore()


def carrinho(c, x, y, s=1.0, full=1.0):
    """A supermarket trolley standing on (x, y); full 1 = piled with the Christmas supper."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if full > 0.5:
        peru(c, -40, -230, 0.6)
        panetone(c, 90, -240, 0.5)
        shape(c, rrect_path(-150, -300, 60, 110, 12), 0x69DB7C, w=5)
    c.drawPath(poly_path([(-190, -330), (190, -330), (150, -120), (-150, -120)]), stroke(0x868E96, 12))
    for k in range(1, 5):
        xx = -190 + k * 76
        c.drawLine(xx, -330, xx * 0.8, -120, stroke(0xADB5BD, 6))
    c.drawLine(190, -330, 240, -400, stroke(0x868E96, 12))
    c.drawLine(-150, -120, -150, -40, stroke(0x868E96, 10))
    c.drawLine(150, -120, 150, -40, stroke(0x868E96, 10))
    for xx in (-140, 140):
        circle(c, xx, -28, 26, INK, w=0)
    c.restore()


def refri(c, x, y, s=1.0):
    """A big soda bottle standing on (x, y), about 330 tall at s=1."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-60, 0), (60, 0), (62, -220), (24, -290), (-24, -290), (-62, -220)]), 0x8B3A1E, w=7, k=0.2)
    shape(c, rrect_path(-62, -170, 124, 70, 6), 0xE03131, w=5)
    c.drawLine(-40, -135, 40, -135, stroke(0xFFFFFF, 10))
    shape(c, rrect_path(-28, -330, 56, 42, 8), 0xE03131, w=5)
    c.restore()


def refri_mao(c, x, y):
    refri(c, x, y + 70, 0.45)


def brilho(c, x, y, s=1.0, col=0x4DABF7, a=1.0, ph=0.0):
    """A big soft glow of light centred at (x, y), radius about 450 at s=1."""
    if x < -2000 or a <= 0.01:
        return
    col = int(col)
    r = 450 * s * (1 + 0.05 * math.sin(ph * 5))
    for k, f_ in enumerate((1.0, 0.72, 0.45)):
        c.drawCircle(x, y, r * f_, fill(col, int((50 + 30 * k) * a)))


def pratos_mao(c, x, y):
    """Held: a bowl of rice, a bowl of farofa and a pudding on top."""
    shape(c, ellipse_path(x, y + 40, 80, 26), 0xFFFFFF, w=5)
    shape(c, ellipse_path(x, y + 22, 62, 22), 0xFFF3BF, w=4)
    shape(c, ellipse_path(x, y - 8, 70, 22), 0xD9A066, w=5)
    shape(c, poly_path([(x - 50, y - 20), (x + 50, y - 20), (x + 36, y - 85), (x - 36, y - 85)]), 0xF59F00, w=5, k=0.2)
    shape(c, ellipse_path(x, y - 88, 36, 12), 0x8B3A1E, w=4)


def laranjas_mao(c, x, y):
    """Held: a net bag of oranges."""
    for k, (dx, dy) in enumerate(((-30, 30), (30, 30), (0, -10), (-45, -15), (45, -15), (0, 55))):
        circle(c, x + dx, y + dy + 30, 30, 0xFD7E14, w=5)
    c.drawLine(x, y - 40, x, y - 5, stroke(INK, 5))


def meia(c, x, y, s=1.0, rot=0.0):
    """An old holey sock centred at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, poly_path([(-40, -120), (40, -120), (40, 40), (110, 60), (110, 120), (-40, 120)]), 0xCED4DA, w=7)
    shape(c, rrect_path(-44, -130, 88, 36, 8), 0x868E96, w=5)
    circle(c, 60, 92, 14, 0x495057, w=0)
    circle(c, -5, 10, 10, 0x495057, w=0)
    c.restore()


def boina(c, x, hy):
    """An old man's flat cap (pose 'over')."""
    top = hy - 104 * 0.85
    shape(c, ellipse_path(0, top + 10, 98, 46), 0x8D6E63, w=6, k=0.2)
    shape(c, ellipse_path(60, top + 34, 70, 16), 0x6D4C41, w=5)


def boina_voa(c, x, y, s=1.0, rot=0.0):
    """The same cap, flying, centred at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 98, 46), 0x8D6E63, w=6, k=0.2)
    shape(c, ellipse_path(60, 24, 70, 16), 0x6D4C41, w=5)
    c.restore()


# ------------------------------------------------------------------ New Year (anonovo)
FOGOS = (0xFF6B6B, 0xFFD43B, 0x4DABF7, 0x69DB7C, 0xF783AC, 0xFFFFFF)


def casebre(c, x, y, s=1.0, fix=0.0, ph=0.0):
    """A tiny house standing on (x, y), about 520 wide; fix 0 = shabby (cracks, patched leaking roof), 1 = fixed and painted."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    wall = 0x9C8F7A if fix < 0.5 else 0x74C0FC
    shape(c, rrect_path(-250, -380, 500, 380, 4), wall, w=8, k=0.15)
    shape(c, poly_path([(-300, -370), (0, -560), (300, -370)]), 0x6D4C41 if fix < 0.5 else 0xE03131, w=8)
    shape(c, rrect_path(-70, -230, 140, 230, 6), 0x5C3D2E if fix < 0.5 else 0xFFFFFF, w=6)
    shape(c, rrect_path(110, -280, 110, 100, 6), 0x343A40 if fix < 0.5 else 0xFFF3BF, w=6)
    c.drawLine(165, -280, 165, -180, stroke(INK, 5))
    if fix < 0.5:
        c.drawPath(poly_path([(-200, -330), (-170, -280), (-190, -240), (-160, -200)], close=False), stroke(INK, 4))
        c.drawPath(poly_path([(200, -120), (180, -80), (210, -40)], close=False), stroke(INK, 4))
        shape(c, rrect_path(-120, -500, 90, 60, 4), 0x868E96, w=5)                    # patch on the roof
        for k in range(3):                                                            # drips
            yy = -380 + ((ph * 220 + k * 70) % 200)
            c.drawCircle(-150 + k * 140, yy, 10, fill(0x4DABF7))
    else:
        for xx in (-200, 200):
            circle(c, xx, -300, 14, 0xFFD43B, w=4)
    c.restore()


def fogos(c, x, y, s=1.0, ph=0.0, n=5.0, a=1.0):
    """Fireworks bursting over a 1200-wide sky centred at (x, y); ph is time in seconds, n how many at once."""
    if x < -2000 or a <= 0.01:
        return
    for k in range(int(n)):
        per = 1.6 + 0.3 * (k % 3)
        u = ((ph + k * 0.53) % per) / per                     # 0..1 through one burst
        cx = x + (((k * 0.618) % 1.0) * 1200 - 600) * s
        cy = y + (((k * 0.377) % 1.0) * 500 - 250) * s
        col = FOGOS[k % len(FOGOS)]
        if u < 0.25:                                          # rocket going up
            ry = cy + (1 - u / 0.25) * 600 * s
            c.drawLine(cx, ry, cx, ry + 60 * s, stroke(col, 8 * s, a=int(255 * a)))
            continue
        v = (u - 0.25) / 0.75
        r = (60 + 220 * v) * s
        al = int(255 * a * (1 - v))
        for j in range(14):
            ang = j * math.pi / 7
            c.drawLine(cx + math.cos(ang) * r * 0.55, cy + math.sin(ang) * r * 0.55,
                       cx + math.cos(ang) * r, cy + math.sin(ang) * r + 30 * v * s, stroke(col, 9 * s, a=al))
        c.drawCircle(cx, cy, 30 * s * (1 - v), fill(0xFFFFFF, al))


def geladeira(c, x, y, s=1.0, full=0.0):
    """An open fridge standing on (x, y), 300 wide; full 0 = only a bottle of water, 1 = packed."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-150, -620, 300, 620, 20), 0xF1F3F5, w=8)
    shape(c, rrect_path(-125, -595, 250, 570, 10), 0xE7F5FF, w=5)
    for yy in (-440, -280, -130):
        c.drawLine(-125, yy, 125, yy, stroke(0xADB5BD, 6))
    shape(c, rrect_path(150, -620, 70, 620, 14), 0xDEE2E6, w=7)                       # open door
    if full < 0.5:
        shape(c, rrect_path(-20, -400, 40, 120, 10), 0xA5D8FF, w=5, a=220)
    else:
        peru(c, -40, -445, 0.45)
        for k, col in enumerate((0xE03131, 0x69DB7C, 0xFFD43B, 0xFF922B)):
            shape(c, rrect_path(-110 + k * 55, -400, 44, 115, 10), col, w=4)
        for k in range(4):
            circle(c, -90 + k * 60, -165, 28, (0xFD7E14, 0xE03131, 0x69DB7C, 0xFFD43B)[k], w=4)
        shape(c, rrect_path(-110, -120, 220, 80, 10), 0x8B3A1E, w=5)
    c.restore()


def brigadeiros(c, x, y, s=1.0, n=12.0):
    """A tray of brigadeiros (chocolate truffles) centred at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-150, -20, 300, 40, 10), 0xC0C0C0, w=6)
    for k in range(int(n)):
        xx, yy = -112 + (k % 6) * 45, -38 - (k // 6) * 30
        circle(c, xx, yy, 21, 0x5C3317, w=4)
        for d in (-8, 0, 8):
            c.drawCircle(xx + d, yy - 8, 3, fill(0xFFD43B if k % 2 else 0xF783AC))
    c.restore()


def brigadeiros_mao(c, x, y):
    brigadeiros(c, x, y + 20, 0.55)


def estrelinha_mao(c, x, y, ph=0.0):
    """A lit sparkler held in the hand."""
    c.drawLine(x, y + 20, x + 20, y - 160, stroke(0x868E96, 6))
    for j in range(10):
        ang = j * math.pi / 5 + ph
        c.drawLine(x + 20, y - 160, x + 20 + math.cos(ang) * 45, y - 160 + math.sin(ang) * 45, stroke(0xFFD43B, 5))
    c.drawCircle(x + 20, y - 160, 14, fill(0xFFFFFF))


def churrasqueira(c, x, y, s=1.0, ph=0.0):
    """A barbecue grill with skewers and smoke, standing on (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for xx in (-110, 110):
        c.drawLine(xx, 0, xx * 0.8, -200, stroke(INK, 10))
    shape(c, rrect_path(-170, -260, 340, 80, 14), 0x343A40, w=7)
    for k in range(4):
        xx = -120 + k * 80
        c.drawLine(xx - 30, -275, xx + 30, -275, stroke(0xADB5BD, 5))
        for j in range(3):
            circle(c, xx - 18 + j * 18, -275, 13, 0x8B3A1E, w=3)
    for k in range(3):
        yy = -320 - ((ph * 80 + k * 70) % 200)
        c.drawCircle(-60 + k * 60, yy, 30, fill(0xDEE2E6, 120))
    c.restore()


def portao(c, x, y, s=1.0):
    """A plain iron gate (bars, no sign) standing on (x, y), 600 wide and 560 tall at s=1."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sx in (-320, 320):
        shape(c, rrect_path(sx - 30, -600, 60, 600, 8), 0xADB5BD, w=6)
    for yy in (-540, -60):
        c.drawLine(-290, yy, 290, yy, stroke(0x343A40, 14))
    for k in range(10):
        bx = -260 + k * 58
        c.drawLine(bx, -560, bx, -30, stroke(0x343A40, 10))
    c.restore()
