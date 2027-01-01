"""Art for regata (who is taking the ribbed tank tops?): the tank top, the heat, the rooftop barbecue, mum in the fridge.
The wardrobe and the phone come from calca_art."""
import math

import skia

from . import calca_art as K
from . import character as ch
from . import gato_art as GA
from . import scenes as S
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, ellipse_path, text

CORES = (0x24252B, 0xF6F7FB, 0xA9ACB4)                                   # preta branca cinza
LINHA = (0x3F424D, 0xD3D7E2, 0x8C9099)
FUNDO = (0x121317, 0xC9CEDA, 0x7E828B)                                   # inside of the back
NOMES = ("PRETA", "BRANCA", "CINZA")
PELE = 0xB97A50


# =========================================================================== the tank top
def regata(c, k, w=9.0):
    """Ribbed tank top, straps at y -320, hem at y 330."""
    f = skia.Path()                                                      # the back, seen through the neck
    f.moveTo(-150, -316)
    f.quadTo(-120, -226, 0, -222)
    f.quadTo(120, -226, 150, -316)
    f.lineTo(150, -60)
    f.lineTo(-150, -60)
    f.close()
    shape(c, f, FUNDO[k], w=w, k=0.08)
    t = skia.Path()
    t.moveTo(-186, -312)
    t.lineTo(-116, -324)
    t.cubicTo(-112, -180, -70, -96, 0, -96)
    t.cubicTo(70, -96, 112, -180, 116, -324)
    t.lineTo(186, -312)
    t.cubicTo(166, -200, 170, -130, 218, -76)
    t.cubicTo(196, 60, 192, 200, 200, 326)
    t.quadTo(0, 346, -200, 326)
    t.cubicTo(-192, 200, -196, 60, -218, -76)
    t.cubicTo(-170, -130, -166, -200, -186, -312)
    t.close()
    shape(c, t, CORES[k], w=0, k=0.12)
    c.save()
    c.clipPath(t, doAntiAlias=True)
    for j in range(-13, 14):                                             # the ribs
        q = skia.Path()
        q.moveTo(j * 16, -330)
        q.quadTo(j * 14.6, 60, j * 15.6, 350)
        c.drawPath(q, stroke(LINHA[k], 3.6))
    for y in (70, 200):                                                  # soft folds
        q = skia.Path()
        q.moveTo(-190, y)
        q.quadTo(0, y + 56, 190, y - 14)
        c.drawPath(q, stroke(LINHA[k], 12, 130))
    c.drawPath(t, stroke(LINHA[k], 40, 150))                             # bound edges
    c.restore()
    c.drawPath(t, stroke(INK, w))
    c.drawLine(-196, 300, 196, 300, stroke(LINHA[k], 5))


def _falta(c):
    p = stroke(0xF4C9D8, 14)
    p.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
    c.drawPath(rrect_path(-200, -310, 400, 630, 50), p)
    text(c, "?", 0, 110, 330, 0xF4C9D8, name=BOLD)


def _pendura(c, k, fora):
    c.translate(0, -10)
    c.scale(0.31, 0.56)
    (_falta(c) if fora else regata(c, k // 2, w=14))


@_prop
def peca(c, cor=0.0, some=0.0, ph=0.0):
    """One big tank top, floating; some 1 = its ghost with a question mark."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    if some > 0.5:
        c.saveLayerAlpha(None, 110)
        regata(c, int(cor))
        c.restore()
        c.drawString("?", -118, 190, K._f(430), stroke(INK, 34))
        c.drawString("?", -118, 190, K._f(430), fill(0xFFFFFF))
        return
    regata(c, int(cor))


@_prop
def armario(c, fora=0.0, conta=0.0):
    K.armario(c, 0, 0, 1.0, fora=fora, conta=conta, peca=_pendura)


@_prop
def celular(c, cor=0.0, n=1.0):
    """The shop: a kit of two."""
    def kit(c, cor):
        k = CORES.index(cor)
        c.translate(0, 20)
        for dx in (80, -80):
            c.save()
            c.translate(dx, -dx * 0.2)
            c.scale(0.78, 0.78)
            regata(c, k)
            c.restore()
    K.celular(c, 0, 0, 1.0, cor=cor, n=n, peca=kit, cores=CORES)


# =========================================================================== clues
def boia(c):
    """The cat's rubber duck ring (roupa hook)."""
    shape(c, ellipse_path(-10, -146, 200, 74), 0xFFD43B, w=8, k=0.15)
    shape(c, ellipse_path(-10, -172, 128, 26), GA.CAT, w=6)
    circle(c, -176, -250, 54, 0xFFD43B, w=8)
    shape(c, poly_path([(-216, -262), (-278, -246), (-216, -226)], smooth=False), 0xFF7A1A, w=7)
    circle(c, -192, -268, 9, INK, w=0)


@_prop
def termometro(c, n=25.0, ph=0.0):
    """Big thermometer, n degrees."""
    c.rotate(2 * math.sin(ph * 9))
    shape(c, rrect_path(-70, -420, 140, 640, 70), 0xFFFFFF, w=11)
    circle(c, 0, 250, 118, 0xE03131, w=11, k=0.2)
    h = 480 * n / 42
    c.drawRect(skia.Rect.MakeLTRB(-30, 170 - h, 30, 190), fill(0xE03131))
    for k in range(9):
        c.drawLine(34, 120 - 60 * k, 62, 120 - 60 * k, stroke(INK, 7))
    c.drawCircle(-36, 214, 20, fill(0xFFFFFF, 170))
    for ww, cl in ((30, INK), (0, 0xFFFFFF)):
        f = K._f(190)
        s = "%d°" % int(n)
        c.drawString(s, 130, -60, f, stroke(cl, ww) if ww else fill(cl))


@_prop
def teto(c, ph=0.0, cai=0.0):
    """The ceiling with a sauce stain; cai 0..1 the drop falls 560."""
    shape(c, rrect_path(-900, -700, 1800, 420, 4), 0xFFF9DB, w=10)
    shape(c, ellipse_path(0, -300, 210, 44), 0xB02318, w=8)
    shape(c, ellipse_path(-30, -306, 110, 20), 0xD9480F, w=0)
    y = -262 + 560 * cai
    p = skia.Path()
    p.moveTo(0, y - 54)
    p.cubicTo(44, y, 40, y + 46, 0, y + 46)
    p.cubicTo(-40, y + 46, -44, y, 0, y - 54)
    shape(c, p, 0xC92A2A, w=8, k=0.2)
    c.drawCircle(-12, y + 14, 8, fill(0xFFFFFF, 190))


def espeto(c, x, y):
    """Barbecue skewer in the hand."""
    c.save()
    c.translate(x, y)
    c.rotate(8)
    c.drawLine(0, 40, 0, -190, stroke(INK, 15))
    c.drawLine(0, 40, 0, -190, stroke(0xCED4DA, 7))
    for k, cl in enumerate((0x8B3A1E, 0x2B8A3E, 0xA4482A, 0xE03131, 0x8B3A1E)):
        shape(c, rrect_path(-30, -66 - 30 * k, 60, 28, 11), cl, w=5)
    c.restore()


def molho(c, x, y):
    """Sauce splashed on the detective hat."""
    K.gorro(c, x, y)
    shape(c, ellipse_path(x + 6, y - 150, 66, 24), 0xC92A2A, w=6)
    for dx, h in ((-34, 54), (8, 84), (44, 44)):
        shape(c, rrect_path(x + dx - 12, y - 150, 24, h, 12), 0xC92A2A, w=5)


@_prop
def grelha(c, ph=0.0):
    """Brick barbecue with meat, fire and smoke."""
    for k in range(5):
        r = (ph * 130 + k * 84) % 420
        c.drawCircle(-90 + 46 * k + 22 * math.sin(ph * 2 + k), -400 - r, 34 + r * 0.1, fill(0xF1F3F5, int(150 * (1 - r / 420))))
    shape(c, rrect_path(-210, -300, 420, 300, 8), 0xC8553D, w=9, k=0.12)
    for j in range(5):
        c.drawLine(-206, -240 + 60 * j, 206, -240 + 60 * j, stroke(0x8F3323, 5))
        for i in range(4):
            x = -150 + 110 * i + 50 * (j % 2)
            if x < 205:
                c.drawLine(x, -300 + 60 * j, x, -240 + 60 * j, stroke(0x8F3323, 5))
    shape(c, rrect_path(-150, -210, 300, 130, 8), 0x2B1B10, w=7)
    for k in range(5):
        h = 64 + 24 * math.sin(ph * 11 + k * 1.9)
        shape(c, poly_path([(-130 + 52 * k, -84), (-104 + 52 * k, -84 - h), (-78 + 52 * k, -84)]), 0xFF922B if k % 2 else 0xFFD43B, w=0)
    shape(c, rrect_path(-232, -326, 464, 34, 8), 0x495057, w=8)
    for k in range(4):
        shape(c, ellipse_path(-150 + 100 * k, -344, 46, 20), (0x8B3A1E, 0xA4482A)[k % 2], w=7)


@_prop
def mesa(c):
    """Table with a chequered cloth."""
    for sx in (-1, 1):
        shape(c, rrect_path(sx * 240 - 18, -210, 36, 210, 6), 0x8A5A33, w=8)
    shape(c, rrect_path(-310, -240, 620, 96, 10), 0xFFFFFF, w=9)
    for k in range(10):
        for j in range(2):
            if (k + j) % 2:
                c.drawRect(skia.Rect.MakeXYWH(-306 + 61 * k, -236 + 44 * j, 61, 44), fill(0xE03131))


@_prop
def geladeira(c, ab=0.0, olho=1.0, treme=0.0, ph=0.0):
    """Tall fridge, 380 wide, 900 high. ab 0 = ajar with an eye and fingers in the gap, 1 = wide open, empty of food."""
    if treme > 0.02:
        c.translate(10 * math.sin(ph * 60) * treme, 0)
    shape(c, rrect_path(-190, -900, 380, 900, 30), 0xDEE2E6, w=10, k=0.12)
    shape(c, rrect_path(-158, -866, 316, 812, 16), 0xD0F0FF if ab > 0.5 else 0x1B3A4B, w=8, k=0.05)
    if ab > 0.5:
        for y in (-770, -690):
            c.drawLine(-154, y, 154, y, stroke(0x8FB8CC, 8))
        for k, cl in enumerate((0x69DB7C, 0xFF922B, 0xFF6B9D)):
            shape(c, rrect_path(-120 + 88 * k, -852, 56, 80, 10), cl, w=6)
        shape(c, poly_path([(-190, -900), (-430, -940), (-430, 40), (-190, 0)], smooth=False), 0xF1F3F5, w=10, k=0.08)
        for y in (-640, -380):
            shape(c, poly_path([(-214, y), (-404, y - 12), (-404, y + 60), (-214, y + 50)], smooth=False), 0xA5D8FF, w=6)
        for k in range(6):                                              # cold air
            r = (ph * 60 + 60 * k) % 360
            c.drawCircle(-150 + 60 * k, -20 + 0.25 * r, 44 + r * 0.1, fill(0xFFFFFF, int(150 * (1 - r / 360))))
        return
    if olho > 0.5:                                                      # who is that in the gap?
        for y in (-560,):
            shape(c, ellipse_path(134, y, 23, 40), 0xFFFFFF, w=6)
            circle(c, 138 + 5 * math.sin(ph * 2), y + 4, 13, 0x1A1010, w=0)
    shape(c, rrect_path(-204, -910, 306, 920, 26), 0xF1F3F5, w=10, k=0.1)
    c.drawLine(-204, -620, 102, -620, stroke(INK, 8))
    for y, h in ((-820, 130), (-540, 190)):
        shape(c, rrect_path(36, y, 28, h, 12), 0xADB5BD, w=7)
    for x, y, cl in ((-140, -800, 0xFF6B9D), (-90, -740, 0xFFD43B), (-130, -500, 0x4DABF7)):
        circle(c, x, y, 18, cl, w=5)
    shape(c, rrect_path(-120, -450, 110, 130, 4), 0xFFF3BF, w=6)
    c.drawPath(poly_path([(-100, -350), (-70, -410), (-50, -370), (-30, -420)], close=False), stroke(0xE03131, 7))
    if olho > 0.5:
        for k in range(4):
            shape(c, rrect_path(88, -452 + 25 * k, 46, 25, 11), PELE, w=5)


# =========================================================================== places
def _cozinha(c):
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0xFFE8CC, 0xFFF4E6)
    for x in range(-600, 1700, 120):
        c.drawLine(x, 700, x, S.FLOOR - 40, stroke(0xFFC078, 6))
    for y in range(700, S.FLOOR, 120):
        c.drawLine(S.X0, y, S.X1, y, stroke(0xFFC078, 6))
    K._quadro(c, 650, 530, lambda c, k: regata(c, k, w=16))
    shape(c, rrect_path(470, S.FLOOR - 340, 1240, 320, 10), 0x20C997, w=9, k=0.1)          # counter
    shape(c, rrect_path(450, S.FLOOR - 378, 1260, 50, 10), 0xF8F9FA, w=9)
    for x in (510, 720, 930, 1140):
        shape(c, rrect_path(x, S.FLOOR - 300, 180, 240, 10), 0x38D9A9, w=7)
        circle(c, x + 152, S.FLOOR - 190, 11, 0xFFD43B, w=5)
    for k, cl in enumerate((0xE03131, 0xFFD43B, 0x69DB7C)):
        circle(c, 1040 + 46 * k, S.FLOOR - 402, 30, cl, w=7)
    K._chao(c, 0xF1F3F5, 0xCED4DA)
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 520, 110), fill(0x4DABF7))
    c.drawPath(ellipse_path(540, S.FLOOR + 90, 520, 110), stroke(INK, 7))


def _laje(c):
    S._vgrad(c, S.X0, -800, S.X1, S.FLOOR, 0x339AF0, 0xFFE8B8)
    circle(c, 880, 420, 92, 0xFFD43B, w=8)
    for x, w, h, cl in ((-420, 260, 520, 0xF783AC), (-160, 250, 400, 0xFFD43B), (90, 240, 590, 0x9775FA), (330, 260, 440, 0xFF922B),
                        (590, 240, 560, 0x63E6BE), (830, 260, 420, 0xFF8787), (1090, 300, 560, 0x74C0FC)):
        shape(c, rrect_path(x, S.FLOOR - 180 - h, w, h + 20, 4), cl, w=8)
        for i in range(2):
            for j in range(2):
                shape(c, rrect_path(x + w * (0.16 + 0.42 * i), S.FLOOR - 140 - h + 110 * j, w * 0.26, 64, 4), 0xE7F5FF, w=6)
    shape(c, rrect_path(-60, S.FLOOR - 790, 210, 170, 20), 0x1C7ED6, w=9, k=0.15)          # water tank
    shape(c, rrect_path(-76, S.FLOOR - 812, 242, 40, 14), 0x1864AB, w=8)
    shape(c, rrect_path(S.X0, S.FLOOR - 250, S.X1 - S.X0, 230, 2), 0xC8553D, w=9, k=0.1)   # parapet
    for j in range(4):
        y = S.FLOOR - 250 + 56 * j
        c.drawLine(S.X0, y, S.X1, y, stroke(0x9C3E2A, 5))
        for x in range(-600 + 60 * (j % 2), 1700, 120):
            c.drawLine(x, y, x, y + 56, stroke(0x9C3E2A, 5))
    q = skia.Path()                                                     # bunting
    q.moveTo(-200, 560)
    q.quadTo(540, 760, 1280, 560)
    c.drawPath(q, stroke(INK, 6))
    for k in range(13):
        u = (k + 0.5) / 13
        x = -200 + 1480 * u
        y = 560 + 400 * u * (1 - u)
        shape(c, poly_path([(x - 34, y), (x + 34, y), (x, y + 62)], smooth=False), (0xE03131, 0xFFD43B, 0x40C057, 0xFF6B9D)[k % 4], w=6)
    K._chao(c, 0xB9C0C9, 0x8E97A3)


S.SCENES.update(reg_cozinha=_cozinha, reg_laje=_laje)


# =========================================================================== the family
def _tank(a, b, top, hip):
    t = skia.Path()
    t.moveTo(-a * 0.80, top - 10)
    t.lineTo(-a * 0.44, top - 10)
    t.cubicTo(-a * 0.42, top + 42, -a * 0.2, top + 56, 0, top + 56)
    t.cubicTo(a * 0.2, top + 56, a * 0.42, top + 42, a * 0.44, top - 10)
    t.lineTo(a * 0.80, top - 10)
    t.cubicTo(a * 0.72, top + 34, a * 0.8, top + 50, a + 24, top + 72)
    t.lineTo(b + 24, hip + 20)
    t.lineTo(-b - 24, hip + 20)
    t.lineTo(-a - 24, top + 72)
    t.cubicTo(-a * 0.8, top + 50, -a * 0.72, top + 34, -a * 0.80, top - 10)
    t.close()
    return t


def vestida(k, camisa=None):
    """Costume hook: wears the tank top over bare skin; camisa = colour of an open shirt on top."""
    def body(c, look, p, dims, top, hip):
        a, b = dims[0] / 2, dims[1] / 2
        tor = ch._torso_path(dims[0], dims[1], top, hip + 6)
        t = _tank(a, b, top, hip)
        c.save()
        c.clipPath(tor, doAntiAlias=True)
        if camisa:
            c.drawPath(rrect_path(-60, top - 20, 120, 110, 10), fill(look.skin))
        shape(c, t, CORES[k], w=0, k=0.1)
        c.save()
        c.clipPath(t, doAntiAlias=True)
        for j in range(-9, 10):
            c.drawLine(j * 9.5, top - 10, j * 9.5, hip + 20, stroke(LINHA[k], 2.4))
        c.restore()
        c.drawPath(t, stroke(INK, 6))
        if camisa:
            for sx in (-1, 1):
                shape(c, poly_path([(sx * (a + 30), top - 20), (sx * 34, top - 20), (sx * 46, hip + 30), (sx * (b + 30), hip + 30)], smooth=False), camisa, w=6)
        c.restore()
        c.drawPath(tor, stroke(INK, 6))
    return dict(body=body)


def looks(L):
    def look(k, skin="brown", **kw):
        pele = PELE if skin == "brown" else 0xF6C9A4
        return ch.Look(skin=skin, shirt=pele, sleeve=pele, shoes=0xFFFFFF, eyes=0x3A2414, fx=vestida(k), **kw)
    L["irmao_r"] = look(0, pants=0xE8590C, hair=0x1E1512, hair_style="short", height=1.14)
    L["viz_r"] = look(0, skin="light", pants=0x1C7ED6, hair=0xC2571A, hair_style="short", height=1.14)
    L["pai_r"] = look(1, pants=0x3A3F4B, hair=0x1E1512, hair_style="short", height=1.2, width=1.08, extras=("mustache",))
    L["vo_r"] = look(2, pants=0x9C36B5, hair=0xE9ECEF, hair_style="bun", height=1.04, extras=("glasses",))
    L["mae_r"] = look(2, pants=0xE64980, hair=0x3B2116, hair_style="bun", height=1.12)
    for k in range(3):
        L["nico_r%d" % k] = look(k, pants=0x3B5BDB, hair=0x1E1512, hair_style="spiky")
    L["nico_rc"] = ch.Look(skin="brown", shirt=0x1C7ED6, pants=0xE9D8B4, shoes=0xFFFFFF, hair=0x1E1512, hair_style="spiky", eyes=0x3A2414,
                           fx=vestida(1, camisa=0x1C7ED6))
    return L
