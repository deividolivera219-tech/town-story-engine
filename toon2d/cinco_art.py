"""Art for the third 2-minute batch (bateria, chuva, moscas, vidro, lingua): a battery over the head, a rain cloud
and a little sun, a rainbow, a swarm of flies, a glass heart that cracks (or a stone one), and a growing tongue."""
import math
import random

import skia

from .gfx import INK, shape, rrect_path, ellipse_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


def looks(L):
    import copy
    b = copy.copy(L["policial"])
    b.shirt = b.sleeve = 0xE03131
    b.pants = 0x343A40
    L["bombeiro"] = b
    j = copy.copy(L["homem"])
    j.shirt = j.sleeve = 0x212529
    L["juiz"] = j
    return L


def bateria(c, x, y, s=1.0, v=100.0, a=1.0, blink=0.0):
    """A phone battery over a head: v percent (green, yellow, red; above 100 it glows); blink 0..1 dims it."""
    if x < -2000 or a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if v > 100.5:
        c.drawCircle(0, 0, 190, fill(0xFFE066, 120))
    col = 0x40C057 if v > 50 else 0xFAB005 if v > 15 else 0xFA5252
    shape(c, rrect_path(-130, -50, 250, 100, 22), 0x343A40, w=7)
    shape(c, rrect_path(120, -20, 22, 40, 6), 0x343A40, w=5)
    if v > 0.5:
        w = 228 * min(v, 100.0) / 100
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-119, -39, -119 + w, 39), 14, 14),
                    fill(col, int(255 * (1 - 0.7 * blink))))
    text(c, "%d%%" % round(v), -5, 18, 50, 0xFFFFFF, name=FONT, outline=4, ink=INK)
    c.restore()


def nuvem(c, x, y, s=1.0, dark=0.0, rain=1.0, ph=0.0, thunder=0.0):
    """A rain cloud centred at (x, y); dark 0..1 greys it, rain 0..1 shows drops, thunder 0..1 a bolt."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    g = int(0xB0 - 0x70 * dark)
    col = (g << 16) | (g << 8) | (g + 12)
    if rain > 0.02:
        for i in range(9):
            dx = -150 + i * 37
            dy = ((ph * 600 + i * 83) % 260)
            c.drawLine(dx, 40 + dy, dx - 8, 80 + dy, stroke(0x4DABF7, 9, a=int(255 * rain)))
    if thunder > 0.02:
        bolt = skia.Path()
        for i, (px, py) in enumerate(((10, 40), (-30, 140), (5, 140), (-25, 250), (50, 110), (15, 110), (40, 40))):
            (bolt.moveTo if i == 0 else bolt.lineTo)(px, py)
        bolt.close()
        shape(c, bolt, 0xFFD43B, w=5, a=int(255 * thunder))
    for cx, cy, r in ((-95, 10, 70), (-20, -35, 95), (75, -5, 80), (0, 30, 80)):
        circle(c, cx, cy, r, col, w=7)
    for cx, cy, r in ((-95, 10, 63), (-20, -35, 88), (75, -5, 73), (0, 30, 73)):
        c.drawCircle(cx, cy, r, fill(col))
    c.restore()


def sol(c, x, y, s=1.0, ph=0.0):
    """A small smiling sun."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(ph * 30)
    for i in range(10):
        a = i * math.pi / 5
        c.drawLine(math.cos(a) * 80, math.sin(a) * 80, math.cos(a) * 120, math.sin(a) * 120, stroke(0xFAB005, 14))
    c.rotate(-ph * 30)
    circle(c, 0, 0, 70, 0xFFD43B, w=6)
    for ex in (-24, 24):
        c.drawCircle(ex, -10, 8, fill(INK))
    p = skia.Path()
    p.moveTo(-28, 18)
    p.quadTo(0, 44, 28, 18)
    c.drawPath(p, stroke(INK, 6))
    c.restore()


def arco(c, x, y, s=1.0, a=1.0):
    """A rainbow arc standing on (x, y)."""
    if x < -2000 or a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for i, col in enumerate((0xFA5252, 0xFD7E14, 0xFAB005, 0x40C057, 0x339AF0, 0x7950F2)):
        r = 300 - i * 28
        c.drawArc(skia.Rect.MakeLTRB(-r, -r, r, r), 180, 180, False, stroke(col, 30, a=int(255 * a)))
    c.restore()


def _seta(i, k):
    """Point i of k on an arrow (shaft + head) pointing up-right, about 600 px long, centred on 0."""
    ks = int(k * 0.6)
    if i < ks:
        u = i / max(1, ks - 1)
        px, py = -300 + 600 * u, 0.0
    else:
        j = i - ks
        u = (j // 2) / max(1, (k - ks) // 2)
        px, py = 300 - 170 * u, (1 if j % 2 else -1) * 160 * u
    a = -0.6
    return px * math.cos(a) - py * math.sin(a), px * math.sin(a) + py * math.cos(a)


def moscas(c, x, y, s=1.0, n=0.0, ph=0.0, r=160.0, fl=0.0):
    """n flies buzzing around (x, y) in a cloud of radius r; ph animates them; fl 0..1 lines them up as an arrow."""
    if x < -2000 or n < 0.5:
        return
    rnd = random.Random(7)
    k = int(min(n, 120))
    for i in range(k):
        a0, b0 = rnd.uniform(0, 6.283), rnd.uniform(0, 6.283)
        sp, sp2, rr = rnd.uniform(2.0, 4.0), rnd.uniform(1.5, 3.5), rnd.uniform(0.3, 1.0) * r
        fx = x + math.cos(a0 + ph * sp) * rr * s
        fy = y + math.sin(b0 + ph * sp2) * rr * 0.7 * s
        if fl > 0.001:
            ax, ay = _seta(i, k)
            j = 6 * math.sin(ph * 9 + i)
            fx += (x + ax * s + j - fx) * fl
            fy += (y + ay * s + j - fy) * fl
        wg = 1.0 if int(ph * 30 + i) % 2 else 0.6
        q = 1.7 * s
        c.drawOval(skia.Rect.MakeLTRB(fx - 14 * q, fy - 16 * q * wg, fx, fy), fill(0xFFFFFF, 200))
        c.drawOval(skia.Rect.MakeLTRB(fx, fy - 16 * q * wg, fx + 14 * q, fy), fill(0xFFFFFF, 200))
        c.drawCircle(fx, fy + 2 * q, 9 * q, fill(0x212529))
        c.drawCircle(fx - 3 * q, fy, 2.5 * q, fill(0xE03131))
        c.drawCircle(fx + 3 * q, fy, 2.5 * q, fill(0xE03131))


def coracao(c, x, y, s=1.0, cracks=0.0, pedra=0.0, glow=0.0, fita=0.0):
    """A glass heart on a chest at (x, y); cracks 0..5 draws that many cracks, pedra 1 makes it a grey stone,
    glow shines it, fita adds tape strips."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.01:
        c.drawCircle(0, 0, 110, fill(0xFFF3BF, int(150 * glow)))
    hp = skia.Path()
    hp.moveTo(0, 55)
    hp.cubicTo(-110, -20, -65, -100, 0, -50)
    hp.cubicTo(65, -100, 110, -20, 0, 55)
    if pedra > 0.5:
        shape(c, hp, 0x868E96, w=6)
        for px, py in ((-30, -20), (20, 0), (-5, 25)):
            c.drawCircle(px, py, 8, fill(0x495057))
    else:
        c.drawPath(hp, fill(0xFF8FB1, 170))
        c.drawPath(hp, stroke(INK, 6))
        c.drawLine(-38, -40, -20, -12, stroke(0xFFFFFF, 8, a=200))
        segs = (((-5, -50), (8, -20), (-10, 5)), ((25, -45), (35, -15), (50, -5)),
                ((-45, -20), (-25, 0), (-35, 20)), ((-10, 5), (10, 30), (0, 50)), ((20, 0), (40, 20)))
        for i in range(int(round(cracks))):
            pts = segs[i % len(segs)]
            p = skia.Path()
            p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
            c.drawPath(p, stroke(INK, 5))
        if fita > 0.5:
            for ang, cx in ((-25, -20), (20, 25)):
                c.save()
                c.translate(cx, -5)
                c.rotate(ang)
                c.drawRect(skia.Rect.MakeLTRB(-40, -9, 40, 9), fill(0xFFF3BF, 220))
                c.restore()
    c.restore()


def lingua(c, x, y, s=1.0, L=0.0, ph=0.0, flip=1, drop=0.0, wrap=0.0):
    """A tongue out of a mouth at (x, y), L pixels long: it hangs down to the floor (drop px below) then runs along
    it in the flip direction with a little wave. wrap 1 also winds it round the neck like a scarf."""
    if x < -2000 or L < 4:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if wrap > 0.01:
        r = skia.Rect.MakeLTRB(-95, 45, 95, 115)
        c.drawOval(r, stroke(INK, 46))
        c.drawOval(r, stroke(0xF783AC, 34))
    p = skia.Path()
    p.moveTo(0, 0)
    down = min(L, drop) if drop > 0 else min(L, 60)
    p.lineTo(0, down)
    rest = L - down
    step = 20.0
    n = int(rest / step)
    for i in range(1, n + 1):
        p.lineTo(flip * i * step, down + 10 * math.sin(i * 0.4 + ph * 6))
    c.drawPath(p, stroke(INK, 46))
    c.drawPath(p, stroke(0xF783AC, 34))
    end = (flip * n * step, down + 10 * math.sin(n * 0.4 + ph * 6)) if n else (0, down)
    c.drawCircle(end[0], end[1], 23, fill(INK))
    c.drawCircle(end[0], end[1], 17, fill(0xF783AC))
    c.restore()


def guarda_chuva(c, x, y):
    """An open umbrella held in the hand."""
    c.save()
    c.translate(x, y)
    c.drawLine(0, 20, 0, -230, stroke(INK, 10))
    p = skia.Path()
    p.moveTo(-170, -200)
    p.quadTo(0, -400, 170, -200)
    for i in range(4):
        p.quadTo(170 - 85 * i - 42, -230, 170 - 85 * (i + 1), -200)
    p.close()
    shape(c, p, 0x1C7ED6, w=6)
    c.restore()


def peruca(c, x, y):
    """A yellow wig held up in the hand."""
    c.save()
    c.translate(x, y - 40)
    shape(c, ellipse_path(0, 0, 80, 55), 0xF2C94C, w=6)
    for dx in (-50, -15, 20, 55):
        shape(c, ellipse_path(dx, 45, 22, 40), 0xF2C94C, w=5)
    c.restore()


def medalha(c, x, y, s=1.0):
    """A gold medal on a ribbon, hanging at chest (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawLine(-45, -90, 0, 0, stroke(0x1C7ED6, 16))
    c.drawLine(45, -90, 0, 0, stroke(0xE03131, 16))
    circle(c, 0, 25, 38, 0xFAB005, w=6)
    text(c, "1", 0, 41, 40, 0xFFFFFF, name=FONT, outline=3, ink=INK)
    c.restore()


def poste(c, x, y, s=1.0, on=1.0):
    """A street lamp post standing on (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-18, -900, 36, 900, 10), 0x495057, w=6)
    shape(c, rrect_path(-60, -960, 120, 70, 20), 0x343A40, w=6)
    if on > 0.02:
        c.drawCircle(0, -880, 70, fill(0xFFE066, int(160 * on)))
    c.restore()


def cartolina(c, x, y, s=1.0, rot=0.0):
    """A school poster board (cartolina) with a drawing, standing at (x, y) or lying when rot=90."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, rrect_path(-170, -260, 340, 260, 10), 0xFFF9DB, w=6)
    circle(c, -60, -170, 45, 0xFFD43B, w=5)
    shape(c, rrect_path(-20, -150, 150, 90, 10), 0x74C0FC, w=5)
    text(c, "TRABALHO", 0, -30, 34, 0xE03131, name=FONT)
    c.restore()


def boia(c, x, y, s=1.0):
    """A rubber swim ring around a waist at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 150, 60), 0xFF6B6B, w=6)
    for dx in (-90, 0, 90):
        c.drawRect(skia.Rect.MakeLTRB(dx - 16, -55, dx + 16, 55), fill(0xFFFFFF))
    c.drawOval(skia.Rect.MakeLTRB(-150, -60, 150, 60), stroke(INK, 6))
    c.restore()


def plastico(c, x, y, s=1.0, a=1.0):
    """Bubble wrap around a body centred at (x, y)."""
    if x < -2000 or a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-150, -330, 150, 330), 90, 90),
                fill(0xE7F5FF, int(150 * a)))
    for i in range(-5, 6):
        for j in range(-2, 3):
            c.drawCircle(j * 55 + (i % 2) * 27, i * 55, 20, stroke(0xA5D8FF, 4, a=int(230 * a)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-150, -330, 150, 330), 90, 90), stroke(INK, 5))
    c.restore()


def churrasqueira(c, x, y, s=1.0, fogo=0.0, ph=0.0):
    """A barbecue grill on (x, y) with meat; fogo 0..1 shows big cartoon flames."""
    if x < -2000:
        return
    from . import muro_art as MU
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx in (-90, 90):
        c.drawLine(dx, 0, dx * 0.7, -250, stroke(INK, 14))
    shape(c, rrect_path(-160, -330, 320, 100, 20), 0x495057, w=6)
    for dx in (-80, 0, 80):
        shape(c, rrect_path(dx - 35, -360, 70, 34, 15), 0xA0522D, w=4)
    c.restore()
    if fogo > 0.02:
        for i, dx in enumerate((-110, 0, 110)):
            MU.chama(c, x + dx * s, y - 340 * s, s=s * (1.0 + 1.5 * fogo), ph=ph + i * 0.3)


if __name__ == "__main__":
    surf = skia.Surface(1080, 1920)
    cv = surf.getCanvas()
    bateria(cv, 300, 200, v=5, blink=0.5)
    bateria(cv, 700, 200, v=150)
    nuvem(cv, 300, 500, dark=1, thunder=1, ph=0.3)
    sol(cv, 800, 500, ph=0.2)
    arco(cv, 540, 1100)
    moscas(cv, 540, 1300, n=30, ph=0.4)
    coracao(cv, 300, 1600, cracks=3, fita=1)
    coracao(cv, 700, 1600, pedra=1)
    lingua(cv, 100, 1700, L=900, drop=120)
    surf.makeImageSnapshot().save("/tmp/claude-0/s/081360614620/cinco.png", skia.kPNG)
    print("ok")


def onibus_dentro(c):
    """Inside a school bus: windows with green hills going by, two rows of blue seats."""
    from . import scenes as S
    S._vgrad(c, S.X0, 0, S.X1, S.FLOOR, 0xFFE8A3, 0xF4C95D)
    for i in range(-2, 6):
        x = 40 + 300 * i
        shape(c, rrect_path(x, 380, 240, 320, 30), 0xBFE6F5, w=8)
        c.save()
        c.clipPath(rrect_path(x, 380, 240, 320, 30), skia.ClipOp.kIntersect, True)
        c.drawOval(skia.Rect.MakeLTRB(x - 120, 560, x + 260, 820), fill(0x8CCB5E))
        c.drawOval(skia.Rect.MakeLTRB(x + 60, 600, x + 400, 860), fill(0x6BB34A))
        c.restore()
    c.drawRect(skia.Rect.MakeLTRB(S.X0, 300, S.X1, 330), fill(0x343A40))
    S._vgrad(c, S.X0, S.FLOOR - 40, S.X1, 1920, 0x6C757D, 0x495057)
    for i in range(-2, 7):
        x = -40 + 260 * i
        shape(c, rrect_path(x, 860, 200, 420, 40), 0x3B5BDB, w=8)
        shape(c, rrect_path(x - 10, 1180, 220, 120, 30), 0x364FC7, w=8)


def _register():
    from . import scenes as S
    S.SCENES.update(onibus_dentro=onibus_dentro)


_register()
