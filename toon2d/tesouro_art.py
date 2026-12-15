"""Art for 'Beto e o tesouro do Rei dos Piratas!': Beto's pirate costume (hat / crown / dirt), the shovel, holes and
dirt piles, the treasure chest, the legend parchment, the sea + pirate ship dream, the monkey cartoon on TV, the
mayor's sash, a picket fence, and the like / comment / follow ending."""
import copy
import math
import random

import skia

from . import character as ch
from . import scenes as S
from . import cenarios as CN
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, text, circle, col

GOLD, BROWN, DIRT = 0xF2C230, 0x6B3F24, 0x7A5232
X0, X1, G = S.X0, S.X1, S.FLOOR


# =========================================================================== costume hooks
def skull(c, x, y, r, color=0xFFFFFF):
    c.drawCircle(x, y, r, fill(color))
    c.drawRect(skia.Rect.MakeXYWH(x - r * 0.55, y + r * 0.6, r * 1.1, r * 0.55), fill(color))
    for sd in (-1, 1):
        c.drawCircle(x + sd * r * 0.38, y, r * 0.26, fill(INK))
    for sd in (-1, 1):
        c.drawLine(x - r * 1.6, y + r * 1.8 * sd * -1 + r * 0.6, x + r * 1.6, y - r * 1.8 * sd * -1 + r * 0.6,
                   stroke(color, r * 0.35))


def crown(c, x, y, R, s=1.0):
    pts = [(-1, 0), (-1, -0.9), (-0.55, -0.35), (0, -1.15), (0.55, -0.35), (1, -0.9), (1, 0)]
    shape(c, poly_path([(x + px * R * 0.8 * s, y + py * R * 0.8 * s) for px, py in pts]), GOLD, w=6)
    for k, gx in enumerate((-0.55, 0, 0.55)):
        c.drawCircle(x + gx * R * 0.8 * s, y - R * 0.16 * s, R * 0.1 * s, fill((0xE2453C, 0x3D7CC9, 0x69DB7C)[k]))


def pirate_head(orig=None):
    """p: crown 0/1 (dream), dirt 0..1 (mud on the face). Otherwise a black tricorn with a skull."""
    def hook(c, look, p, x, y, R):
        if orig:
            orig(c, look, p, x, y, R)
        if p.get("back"):
            return
        d = p.get("dirt", 0.0)
        if d > 0.02:
            r = random.Random(5)
            for _ in range(5):
                c.drawCircle(x + r.uniform(-0.75, 0.75) * R, y + r.uniform(0.2, 0.7) * R, r.uniform(7, 14),
                             fill(DIRT, int(130 * d)))
        if p.get("crown", 0.0) > 0.5:
            CN.glow(c, x, y - R * 1.2, R * 1.4, GOLD, 120)
            crown(c, x, y - R * 0.75, R * 1.1)
            return
        shape(c, rrect_path(x - R * 0.95, y - R * 0.62, R * 1.9, R * 0.22, R * 0.1), 0xE2453C, w=5)   # bandana
        hat = skia.Path()
        hat.moveTo(x - R * 1.35, y - R * 0.6)
        hat.quadTo(x - R * 1.0, y - R * 1.55, x, y - R * 1.35)
        hat.quadTo(x + R * 1.0, y - R * 1.55, x + R * 1.35, y - R * 0.6)
        hat.quadTo(x, y - R * 0.9, x - R * 1.35, y - R * 0.6)
        shape(c, hat, 0x1E1E26, w=6)
        c.drawLine(x - R * 1.2, y - R * 0.72, x + R * 1.2, y - R * 0.72, stroke(GOLD, 6))
        skull(c, x, y - R * 1.08, R * 0.16)
    return hook


def pirate_body(c, look, p, dims, top, hip_y):
    if p.get("back"):
        return
    tw = dims[1] if isinstance(dims, (tuple, list)) else 120
    for k in range(1, 4):                                                     # striped shirt
        yy = top + k * (hip_y - top) / 4
        c.drawLine(-tw / 2 + 8, yy, tw / 2 - 8, yy, stroke(0xE2453C, 12))
    shape(c, rrect_path(-tw / 2 - 6, hip_y - 34, tw + 12, 34, 8), 0x8B1A2A, w=5)   # sash
    d = p.get("dirt", 0.0)
    if d > 0.02:
        r = random.Random(9)
        for _ in range(9):
            c.drawCircle(r.uniform(-0.45, 0.45) * tw, r.uniform(top + 20, hip_y + 120), r.uniform(12, 26),
                         fill(DIRT, int(150 * d)))


def sash(c, look, p, dims, top, hip_y):
    """The mayor's green-yellow sash."""
    if p.get("back"):
        return
    tw = dims[1] if isinstance(dims, (tuple, list)) else 120
    c.drawPath(poly_path([(-tw / 2, top + 10), (-tw / 2 + 40, top + 10), (tw / 2, hip_y - 30), (tw / 2 - 40, hip_y)]),
               fill(0x2E9E4A))
    c.drawPath(poly_path([(-tw / 2 + 14, top + 10), (-tw / 2 + 26, top + 10), (tw / 2 - 14, hip_y - 20),
                          (tw / 2 - 26, hip_y - 10)]), fill(GOLD))


def tophat(c, look, p, x, y, R):
    if p.get("back"):
        return
    shape(c, rrect_path(x - R * 1.2, y - R * 0.82, R * 2.4, R * 0.2, R * 0.1), 0x1C1C24, w=5)
    shape(c, rrect_path(x - R * 0.75, y - R * 1.75, R * 1.5, R * 1.0, R * 0.12), 0x1C1C24, w=5)
    c.drawRect(skia.Rect.MakeLTRB(x - R * 0.73, y - R * 1.0, x + R * 0.73, y - R * 0.86), fill(0x2E9E4A))


def looks(base):
    L = dict(base)
    big = lambda lk, h: (lambda n: (setattr(n, "height", h), n)[1])(copy.copy(lk))  # noqa: E731
    p = big(L["beto"], 1.12)
    p.shirt = p.sleeve = 0xF5F2EA
    p.pants, p.shoes = 0x2E2E3A, 0x1A1A1A
    p.fx = dict(p.fx, head=pirate_head(p.fx.get("head")), body=pirate_body)
    L["pirata"] = p
    L["beto_casa"] = big(L["beto"], 1.12)
    L["beto_kid"] = big(L["beto"], 0.8)
    pf = copy.copy(L["empresario"])
    pf.fx = dict(pf.fx, body=sash, head=tophat)
    L["prefeito"] = pf
    v = ch.Look(skin="tan", shirt=0x6B3F24, pants=0x2A2A30, shoes=0x111111, hair=0x111111, hair_style="short",
                eyes=0x2A1A10, extras=("mustache",), height=1.25, width=1.15)
    v.fx = dict(head=pirate_head(None))
    L["pirata_velho"] = v
    return L


# =========================================================================== props
def pa(c, x, y, rot=-20, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawLine(0, -170, 0, 200, stroke(INK, 22))
    c.drawLine(0, -170, 0, 200, stroke(0xA0703C, 14))
    shape(c, rrect_path(-34, -200, 68, 30, 12), 0xA0703C, w=5)
    shape(c, poly_path([(-50, 190), (50, 190), (44, 290), (0, 330), (-44, 290)]), 0xA9B2BC, w=6, k=0.2)
    c.restore()


def hold_pa(c, x, y):
    pa(c, x, y, -15)


def hold_pa_dig(c, x, y):
    pa(c, x, y, 25)


def lupa(c, x, y):
    c.drawLine(x, y, x + 50, y - 90, stroke(BROWN, 14))
    c.drawCircle(x + 70, y - 130, 48, fill(0xCFEFFF, 170))
    c.drawCircle(x + 70, y - 130, 48, stroke(INK, 10))
    c.drawCircle(x + 56, y - 146, 12, fill(0xFFFFFF, 200))


def buraco(c, x, y, k=1.0, s=1.0, pile=1.0):
    """A hole in the ground (k = how deep/wide) with its dirt pile."""
    if k <= 0.01:
        return
    w_, h_ = 230 * k * s, 60 * k * s
    c.drawOval(skia.Rect.MakeLTRB(x - w_, y - h_, x + w_, y + h_), fill(0x3A2414))
    c.drawOval(skia.Rect.MakeLTRB(x - w_ * 0.8, y - h_ * 0.5, x + w_ * 0.8, y + h_ * 0.9), fill(0x24160C))
    c.drawOval(skia.Rect.MakeLTRB(x - w_, y - h_, x + w_, y + h_), stroke(INK, 6))
    if pile > 0.01:
        px = x + w_ + 120 * s
        ph = 190 * k * pile * s
        shape(c, poly_path([(px - 170 * s, y + 20), (px - 60 * s, y - ph), (px + 40 * s, y - ph * 0.9),
                            (px + 170 * s, y + 20)], smooth=True), DIRT, w=5)
        for j in range(5):
            c.drawCircle(px - 80 * s + j * 40 * s, y - ph * 0.4 + (j % 2) * 30, 10 * s, fill(0x5A3A20))


def jardim(c, x, y, s=1.0, wreck=0.0):
    """Flowerbed in the square; wreck=1 is dug up, flowers knocked flat."""
    shape(c, ellipse_path(x, y, 420 * s, 90 * s), 0x5DAE54 if wreck < 0.5 else 0x6B8E3C, w=6)
    r = random.Random(4)
    for k in range(16):
        fx, fy = x + r.uniform(-360, 360) * s, y + r.uniform(-50, 50) * s
        if wreck < 0.5:
            c.drawLine(fx, fy, fx, fy - 70 * s, stroke(0x3E8E41, 7))
            circle(c, fx, fy - 80 * s, 20 * s, (0xFF5D8F, 0xFFD23C, 0xFFFFFF, 0xB46BFF)[k % 4], w=3)
        else:
            a = r.uniform(-1, 1)
            c.drawLine(fx, fy, fx + 70 * s * math.cos(a), fy - 20 * s, stroke(0x3E8E41, 7))
            circle(c, fx + 80 * s * math.cos(a), fy - 20 * s, 16 * s, (0xFF5D8F, 0xFFD23C, 0xFFFFFF, 0xB46BFF)[k % 4],
                   w=3)
    if wreck >= 0.5:
        for j in range(5):
            c.drawCircle(x + r.uniform(-300, 300) * s, y + r.uniform(-30, 40) * s, r.uniform(26, 50) * s, fill(DIRT))


def bau(c, x, y, s=1.0, open_=1.0, glow=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0.01:
        CN.glow(c, 0, -180, 420, GOLD, int(200 * glow))
    shape(c, rrect_path(-200, -220, 400, 220, 18), 0x8B5A2B, w=7)
    for xx in (-150, 150):
        c.drawRect(skia.Rect.MakeLTRB(xx - 18, -220, xx + 18, 0), fill(0x5A5A62))
    if open_ > 0.5:
        for k in range(14):
            c.drawCircle(-150 + (k % 7) * 50, -230 - (k // 7) * 34 + (k % 2) * 10, 30, fill(GOLD))
            c.drawCircle(-150 + (k % 7) * 50, -230 - (k // 7) * 34 + (k % 2) * 10, 30, stroke(0xB8860B, 5))
        shape(c, rrect_path(-200, -400, 400, 120, 40), 0x8B5A2B, w=7)
        crown(c, 40, -280, 90)
    else:
        shape(c, rrect_path(-210, -320, 420, 120, 50), 0x8B5A2B, w=7)
    shape(c, rrect_path(-30, -240, 60, 70, 10), GOLD, w=5)
    c.restore()


def navio(c, x, y, s=1.0, ph=0.0):
    """Pirate ship: deck at y (people stand on it), hull below, sails above."""
    c.save()
    c.translate(x, y + math.sin(ph * 2) * 10)
    c.scale(s, s)
    c.rotate(math.sin(ph * 1.4) * 1.5)
    shape(c, poly_path([(-760, -40), (760, -40), (620, 320), (-620, 320)]), 0x7A4A28, w=8)
    for k in range(3):
        c.drawLine(-720 + k * 40, 40 + k * 90, 720 - k * 40, 40 + k * 90, stroke(0x5A3418, 6))
    for k in range(5):
        c.drawCircle(-400 + k * 200, 120, 26, fill(0x2A1A10))
    for mx, h, sw in ((-380, 1500, 460), (260, 1800, 560)):
        c.drawLine(mx, -40, mx, -h, stroke(0x5A3418, 26))
        for j, (yy, ww) in enumerate(((-h + 150, sw * 0.7), (-h + 600, sw))):
            sail = skia.Path()
            sail.moveTo(mx - ww / 2, yy)
            sail.quadTo(mx, yy - 40, mx + ww / 2, yy)
            sail.lineTo(mx + ww / 2 + 20, yy + 380)
            sail.quadTo(mx, yy + 460, mx - ww / 2 - 20, yy + 380)
            sail.close()
            shape(c, sail, 0xF2EAD8, w=7)
            if j == 1:
                skull(c, mx, yy + 190, 60, 0x1E1E26)
    flag = poly_path([(260, -1800), (480, -1760), (260, -1700)])
    shape(c, flag, 0x1E1E26, w=5)
    c.restore()


def mar(c):
    """Sea scene for the dream: sunset sky, sun, waves."""
    S._vgrad(c, X0, -1000, X1, 1300, 0xFFB35C, 0xFFE2A8)
    CN.glow(c, 540, 700, 700, 0xFFFFFF, 160)
    c.drawCircle(540, 700, 220, fill(0xFFE066))
    for (x, y, s) in ((-200, 0, 1.2), (1250, -200, 1.0)):
        S._cloud(c, x, y, s)
    S._vgrad(c, X0, 1150, X1, 2700, 0x3FA7D6, 0x1E5F9A)
    for k in range(12):
        yy = 1200 + k * 120
        for j in range(-1, 12):
            c.drawArc(skia.Rect.MakeXYWH(X0 + j * 220 + (k % 2) * 110, yy, 220, 60), 180, 180, False,
                      stroke(0xBFE8FF, 6, 160))


S.SCENES.update(mar=mar)


def macaco(c, x, y, s=1.0, ph=0.0, crown_=1.0):
    """The cartoon monkey: brown, round ears, red bandana; holds a crown up."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    bob = math.sin(ph * 6) * 10
    c.translate(0, bob)
    tail = skia.Path()
    tail.moveTo(80, -60)
    tail.cubicTo(260, -40, 240, -260, 150, -240)
    c.drawPath(tail, stroke(0x8B5A2B, 22))
    shape(c, ellipse_path(0, -140, 120, 150), 0x8B5A2B, w=6)                     # body
    shape(c, ellipse_path(0, -110, 70, 90), 0xF0C9A0, w=0)
    for sd in (-1, 1):                                                          # arms up holding the crown
        c.drawLine(sd * 90, -220, sd * 150, -440, stroke(INK, 40))
        c.drawLine(sd * 90, -220, sd * 150, -440, stroke(0x8B5A2B, 30))
    for sd in (-1, 1):
        circle(c, sd * 120, -420, 56, 0x8B5A2B, w=6)
        c.drawCircle(sd * 120, -420, 32, fill(0xF0C9A0))
    shape(c, ellipse_path(0, -400, 130, 120), 0x8B5A2B, w=6)                     # head
    shape(c, ellipse_path(0, -370, 95, 75), 0xF0C9A0, w=0)
    for sd in (-1, 1):
        c.drawCircle(sd * 38, -410, 24, fill(0xFFFFFF))
        c.drawCircle(sd * 38, -406, 13, fill(INK))
    p = skia.Path()
    p.moveTo(-40, -340)
    p.quadTo(0, -300, 40, -340)
    c.drawPath(p, stroke(INK, 7))
    shape(c, rrect_path(-130, -500, 260, 40, 18), 0xE2453C, w=5)                 # bandana
    if crown_ > 0.5:
        CN.glow(c, 0, -560, 200, GOLD, 180)
        crown(c, 0, -500, 100)
    c.restore()


def desenho(c, x, y, s=1.0, ph=0.0):
    """One frame of the cartoon (island, chest, monkey crowned 'REI DOS PIRATAS'), drawn in a w=900 h=640 box."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.clipRect(skia.Rect.MakeLTRB(-450, -640, 450, 0))
    S._vgrad(c, -450, -640, 450, -200, 0x7FD3FF, 0xCFF1FF)
    S._vgrad(c, -450, -200, 450, 0, 0x3FA7D6, 0x2E86C1)
    shape(c, ellipse_path(0, -170, 360, 70), 0xF4D58D, w=5)
    for k in range(2):                                                          # palm
        c.drawLine(-260 + k * 10, -180, -300 + k * 10, -460, stroke(0x8B5A2B, 18))
    for a in range(0, 360, 60):
        r_ = math.radians(a)
        c.drawLine(-290, -460, -290 + math.cos(r_) * 120, -460 + math.sin(r_) * 60, stroke(0x3E8E41, 20))
    bau(c, 230, -170, 0.45, 1.0, 0.8)
    macaco(c, -20, -170, 0.75, ph)
    shape(c, rrect_path(-300, -630, 600, 80, 20), 0xE2453C, w=5)
    text(c, "REI DOS PIRATAS!", 0, -575, 52, 0xFFFFFF, name="Montserrat-900.ttf")
    c.restore()


def tv(c, x, y, s=1.0, ph=0.0, on=1.0):
    """Old TV on a stand, showing the monkey cartoon."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sd in (-1, 1):
        c.drawLine(sd * 300, 0, sd * 260, -200, stroke(BROWN, 18))
    shape(c, rrect_path(-560, -1000, 1120, 820, 60), 0x8B5A3C, w=8)
    shape(c, rrect_path(-500, -950, 1000, 720, 40), 0x1A1A22, w=6)
    if on > 0.5:
        c.save()
        c.translate(0, -230 - 30)
        desenho(c, 0, 0, 1.06, ph)
        c.restore()
        CN.glow(c, 0, -600, 700, 0xBFE8FF, 70)
    for k in range(2):
        circle(c, -200 + k * 400, -200, 0, INK)
    c.drawLine(-120, -1000, -260, -1180, stroke(INK, 8))
    c.drawLine(120, -1000, 260, -1180, stroke(INK, 8))
    c.restore()


def cerca(c, x, y, s=1.0, sign=1.0):
    """White picket fence along the yard + PROPRIEDADE PRIVADA sign."""
    for k in range(-8, 9):
        px = x + k * 110 * s
        shape(c, poly_path([(px - 30 * s, y), (px - 30 * s, y - 300 * s), (px, y - 340 * s), (px + 30 * s, y - 300 * s),
                            (px + 30 * s, y)]), 0xFFFFFF, w=5)
    for yy in (y - 90 * s, y - 230 * s):
        c.drawRect(skia.Rect.MakeLTRB(x - 900 * s, yy - 14 * s, x + 900 * s, yy + 14 * s), fill(0xF0F0F0))
    if sign > 0.5:
        shape(c, rrect_path(x + 60 * s, y - 470 * s, 420 * s, 170 * s, 14 * s), 0xE2453C, w=6)
        text(c, "PROPRIEDADE", x + 270 * s, y - 400 * s, 46 * s, 0xFFFFFF, name="Montserrat-900.ttf")
        text(c, "PRIVADA", x + 270 * s, y - 340 * s, 46 * s, 0xFFFFFF, name="Montserrat-900.ttf")


def pergaminho(t0, t1, kind="lenda"):
    """Screen overlay: an old parchment. lenda = the pirate with his chest; rei = the King of Pirates' crown."""
    from . import espirro as ES  # noqa: F401  (looks registry)
    L = looks(ES.LOOKS)

    def fn(c, t):
        u = t - t0
        k = min(1.0, u / 0.3)
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x2A1A10))
        c.save()
        c.translate(540, 980)
        c.scale(0.85 + 0.15 * k, 0.85 + 0.15 * k)
        c.rotate(-2)
        S._vgrad(c, -470, -760, 470, 760, 0xF3E2B8, 0xD9BD84)
        c.drawRect(skia.Rect.MakeLTRB(-470, -760, 470, 760), stroke(0x8B5A2B, 10))
        for sd in (-1, 1):
            shape(c, rrect_path(-500, sd * 760 - 40, 1000, 80, 40), 0xC9A06A, w=6)
        text(c, "A LENDA" if kind == "lenda" else "O REI DOS", 0, -600, 96, 0x6B3F24, name="Montserrat-900.ttf")
        text(c, "DO TESOURO" if kind == "lenda" else "PIRATAS", 0, -500, 96, 0x6B3F24, name="Montserrat-900.ttf")
        if kind == "lenda":
            ch.draw(c, L["pirata_velho"], dict(ch.POSE, x=-150, y=420, s=1.0, expr="smug", armR=150, elbR=40,
                                              armL=40, elbL=-60), t)
            bau(c, 230, 420, 0.75, 1.0, 0.6)
            text(c, "HÁ CENTENAS DE ANOS...", 0, -390, 52, 0x6B3F24, name="Montserrat-900.ttf")
        else:
            CN.glow(c, 0, 0, 500, GOLD, 220)
            crown(c, 0, 120, 330)
            text(c, "QUEM ACHAR O TESOURO", 0, 380, 52, 0x6B3F24, name="Montserrat-900.ttf")
            text(c, "VIRA O REI DOS PIRATAS!", 0, 450, 52, 0x6B3F24, name="Montserrat-900.ttf")
        c.drawRect(skia.Rect.MakeLTRB(-470, -760, 470, 760), fill(0x8B5A2B, 30))
        c.restore()
    return (t0, t1, fn)


def tela_desenho(t0, t1):
    """Screen overlay: the cartoon filling the screen, in an old-TV frame."""
    def fn(c, t):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x1A1A22))
        c.save()
        c.translate(540, 1340)
        desenho(c, 0, 0, 1.15, t)
        c.restore()
        shape(c, rrect_path(12, 580, 1056, 776, 40), 0x000000, w=0, a=0)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(22, 590, 1058, 1350), 40, 40), stroke(0x8B5A3C, 30))
        text(c, "MACAQUINHO PIRATA", 540, 520, 70, GOLD, name="Montserrat-900.ttf", outline=10)
        text(c, "EP. 1", 540, 1450, 50, 0xFFFFFF, name="Montserrat-900.ttf")
    return (t0, t1, fn)


def redes(t0, t1, at=(0.0, 0.6, 1.2)):
    """Ending overlay: like / comment / follow buttons popping in at the times in `at` (seconds after t0)."""
    def fn(c, t):
        u = t - t0
        items = [("CURTIR", 0xE2453C, "like"), ("COMENTAR", 0x3D7CC9, "com"), ("SEGUIR", 0x2E9E4A, "seg")]
        for k, (lbl, color, kind) in enumerate(items):
            ap = min(1.0, max(0.0, (u - at[k]) / 0.25))
            if ap <= 0:
                continue
            cx, cy = 300 + k * 240, 330
            sc = 0.6 + 0.4 * ap + 0.08 * math.sin(u * 8 + k)
            c.save()
            c.translate(cx, cy)
            c.scale(sc, sc)
            shape(c, ellipse_path(0, 0, 100, 100), color, w=8)
            if kind == "like":
                p = skia.Path()
                p.moveTo(0, 40)
                p.cubicTo(-80, -10, -50, -70, 0, -30)
                p.cubicTo(50, -70, 80, -10, 0, 40)
                c.drawPath(p, fill(0xFFFFFF))
            elif kind == "com":
                shape(c, rrect_path(-55, -45, 110, 75, 20), 0xFFFFFF, w=0)
                c.drawPath(poly_path([(-20, 28), (10, 28), (-30, 60)]), fill(0xFFFFFF))
            else:
                c.drawCircle(0, -25, 26, fill(0xFFFFFF))
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-45, 10, 45, 55), 22, 22), fill(0xFFFFFF))
            c.restore()
            text(c, lbl, cx, cy + 160, 40, 0xFFFFFF, name="Montserrat-900.ttf", outline=8)
    return (t0, t1, fn)
