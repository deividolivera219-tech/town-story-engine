"""Art for bota (where is the yellow boot?): the boot traced from the shop picture, its sole and insole, the shoebox with
the cat in it, the prints, the boot with each pair of baggy jeans (jeans_art)."""
import math
import os

import skia

from . import calca_art as K
from . import character as ch
from . import gato_art as GA
from . import jeans_art as J
from . import poros_art as PO
from .cidade_art import BOLD
from .datas_art import _prop
from .gfx import INK, ROOT, circle, ellipse_path, fill, poly_path, rrect_path, shade, shape, stroke, text

COURO, FIO, PRETO, SOLA, LARANJA, VIRA = 0xD9A93C, 0xF3D98E, 0x24272D, 0xA9663F, 0xFF7300, 0x6B4A24


def _curva(p0, *cs):
    """Smooth path: start, then quad (x1, y1, x, y) or cubic (6 numbers) pieces, or (x, y) lines."""
    p = skia.Path()
    p.moveTo(*p0)
    for k in cs:
        (p.lineTo if len(k) == 2 else p.quadTo if len(k) == 4 else p.cubicTo)(*k)
    return p


def _pesponto(c, p, w=4.5):
    q = stroke(FIO, w)
    q.setPathEffect(skia.DashPathEffect.Make([13, 8], 0))
    c.drawPath(p, q)


def _corda(c, p, w=15):
    """Black lace with yellow flecks."""
    c.drawPath(p, stroke(INK, w + 8))
    c.drawPath(p, stroke(PRETO, w))
    q = stroke(0xFFC930, w * 0.55)
    q.setStrokeCap(skia.Paint.kButt_Cap)
    q.setPathEffect(skia.DashPathEffect.Make([11, 11], 0))
    c.drawPath(p, q)


def _logo(c, x, y, s, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    cl = shade(COURO, -0.55)
    c.drawPath(poly_path([(-62, 0), (-48, -24), (-20, -24), (-6, 0), (-20, 24), (-48, 24)], smooth=False), fill(cl))
    for d in (-9, 7):
        c.drawLine(-56, d + 6, -14, d - 8, stroke(COURO, 5))
    text(c, "BOOTS", 2, 15, 40, cl, name=BOLD, center=False)
    c.restore()


def bota(c, w=9.0, etiqueta=True):
    """One boot from the side, toe to the right: about 680 x 700, centred. Traced from the shop's picture."""
    c.save()
    c.translate(-380, -670)
    sola = _curva((38, 808), (180, 842), (300, 905, 440, 935), (600, 960, 716, 890), (728, 925, 712, 958))      # lugs along the bottom
    x = 690
    while x > 300:
        y = 1014 - 0.0011 * (x - 470) ** 2
        sola.lineTo(x, y)
        sola.lineTo(x - 34, y + 3)
        sola.lineTo(x - 38, y - 26)
        sola.lineTo(x - 54, y - 26)
        x -= 56
    for q in ((284, 962), (196, 915), (186, 930), (150, 928), (146, 908), (128, 905), (122, 920), (84, 912), (80, 894), (62, 890), (58, 900), (40, 893)):
        sola.lineTo(*q)
    sola.close()
    shape(c, sola, SOLA, w=w, k=0.16)
    shape(c, _curva((136, 420), (132, 335, 255, 320), (290, 400), (320, 480), (180, 500)), shade(COURO, -0.08), w=w)          # tongue
    _logo(c, 206, 392, 0.62, -3)
    corpo = _curva((62, 530), (66, 640, 46, 720), (38, 770, 42, 815), (190, 850), (310, 930, 460, 962), (610, 970, 706, 898), (712, 826, 640, 800),
                   (545, 780, 480, 730), (395, 640, 345, 500), (322, 430, 296, 408), (194, 412))
    corpo.close()
    shape(c, corpo, COURO, w=w, k=0.17)
    c.save()
    c.clipPath(corpo, doAntiAlias=True)
    h = fill(0xFFE9A8, 90)
    h.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
    c.drawOval(skia.Rect.MakeLTRB(500, 800, 660, 850), h)
    c.drawOval(skia.Rect.MakeLTRB(90, 560, 150, 700), h)
    c.restore()
    for d in (0, 12):                                                                                        # seams
        _pesponto(c, _curva((58, 672 + d), (210, 720, 290, 790 + d), (345, 840, 404, 836 + d), (425, 826, 408, 742)))
    _pesponto(c, _curva((208, 424), (204, 480, 212, 546), (150, 552, 70, 550)))
    shape(c, _curva((54, 440), (50, 410, 84, 412), (178, 418), (200, 420, 198, 450), (192, 530), (186, 548, 160, 545), (80, 538), (58, 532, 60, 510)), PRETO, w=w, k=0.3)   # padded collar
    c.drawPath(_curva((78, 444), (120, 434, 172, 446)), stroke(0x737985, 9))
    vira = _curva((42, 812), (180, 846), (300, 918, 450, 950), (600, 972, 712, 896))                          # welt
    c.drawPath(vira, stroke(INK, 30))
    c.drawPath(vira, stroke(VIRA, 18))
    q = stroke(0xFFF6DC, 7)
    q.setPathEffect(skia.DashPathEffect.Make([15, 9], 0))
    c.drawPath(vira, q)
    _logo(c, 106, 770, 0.72, 14)
    ilhos = ((232, 448), (246, 512), (268, 580), (300, 652), (336, 722), (378, 768))
    direita = ((318, 440), (345, 505), (372, 565), (404, 628), (440, 682), (484, 728))
    for k, (a, b) in enumerate(zip(ilhos, direita)):
        _corda(c, _curva(a, ((a[0] + b[0]) / 2, a[1] - 12, *b)))
        if k:
            _corda(c, _curva(direita[k - 1], a))
    for x, y in ilhos:
        circle(c, x, y, 15, 0x8D7440, w=6)
        c.drawCircle(x, y, 6, fill(INK))
    for p in (_curva((306, 436), (250, 400, 300, 520, 338, 560), (380, 600, 380, 470, 306, 436)), _curva((306, 436), (380, 380, 420, 500, 398, 560), (370, 590, 340, 500, 306, 436))):
        _corda(c, p)
    if etiqueta:
        c.drawPath(_curva((250, 515), (220, 560, 262, 582)), stroke(0xC9CED8, 8))
        shape(c, poly_path([(268, 566), (366, 660), (274, 752), (182, 656)], smooth=False), shade(COURO, 0.1), w=7)
        _logo(c, 250, 664, 0.66)
    c.restore()


def _pe(k=1.0):
    """Outline of a sole, toe up, about 300 x 700."""
    return _curva((0, -350 * k), (130 * k, -350 * k, 165 * k, -190 * k, 140 * k, -60 * k), (120 * k, 40 * k, 105 * k, 90 * k, 118 * k, 190 * k),
                  (135 * k, 380 * k, -110 * k, 390 * k, -112 * k, 200 * k), (-108 * k, 90 * k, -120 * k, 40 * k, -140 * k, -50 * k), (-170 * k, -210 * k, -120 * k, -350 * k, 0, -350 * k))


def _dentes(c, cor, w):
    """The tread: lugs all round, little stars in the middle."""
    c.save()
    c.clipPath(_pe(), doAntiAlias=True)
    for k in range(-7, 9):
        for sx in (-1, 1):
            y = k * 48 - 20
            if 70 < y < 130:
                continue
            shape(c, poly_path([(sx * 74, y), (sx * 190, y - 22), (sx * 190, y + 8), (sx * 74, y + 24)], smooth=False), cor, w=w)
    for x, y in ((-26, -270), (26, -210), (-26, -150), (26, -90), (-26, -30), (0, 220), (0, 280)):
        for a in (0, 90):
            c.save()
            c.translate(x, y)
            c.rotate(a + 20)
            shape(c, ellipse_path(0, 0, 28, 10), cor, w=w * 0.6)
            c.restore()
    c.restore()


@_prop
def sola(c, ph=0.0):
    c.rotate(7 * math.sin(ph * 2.4))
    shape(c, _pe(), SOLA, w=10, k=0.14)
    _dentes(c, shade(SOLA, 0.24), 5)
    shape(c, rrect_path(-46, 66, 92, 76, 8), shade(SOLA, -0.14), w=6)
    c.drawPath(_pe(), stroke(INK, 10))


@_prop
def palmilha(c, ph=0.0):
    c.rotate(7 * math.sin(ph * 2.4))
    shape(c, _pe(), LARANJA, w=10, k=0.14)
    c.save()
    c.clipPath(_pe(0.9), doAntiAlias=True)
    for j in range(-7, 8):
        for i in range(-3, 4):
            x, y = i * 44 + (22 if j % 2 else 0), j * 46
            if 20 < y < 150:
                continue
            c.drawCircle(x, y, 12, fill(shade(LARANJA, -0.3)))
            if -190 < y < -40 and abs(x) < 80:
                c.drawCircle(x, y, 7, fill(0xFFF3E4))
    for y in (50, 84, 118):
        c.drawPath(_curva((-70, y), (0, y + 24, 70, y)), stroke(shade(LARANJA, -0.25), 12))
    c.restore()


@_prop
def peca(c, some=0.0, flip=1.0, ph=0.0):
    """One boot, floating; some 1 = its ghost with a question mark."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    c.rotate(2.5 * math.sin(ph * 2.1))
    if some > 0.5:
        c.saveLayerAlpha(None, 95)
    c.save()
    c.scale(flip, 1)
    bota(c, etiqueta=flip > 0)
    c.restore()
    if some > 0.5:
        c.restore()
        c.drawString("?", -118, 160, K._f(430), stroke(INK, 34))
        c.drawString("?", -118, 160, K._f(430), fill(0xFFFFFF))


@_prop
def combina(c, cor=0.0, ph=0.0):
    """A pair of baggy jeans falling over the boots."""
    c.translate(0, 9 * math.sin(ph * 3.2))
    for sx in (-1, 1):
        c.save()
        c.translate(sx * 168, 332)
        c.scale(sx * 0.46, 0.46)
        bota(c, 15, etiqueta=False)
        c.restore()
    J.jeans(c, int(cor))


@_prop
def foto(c, ph=0.0):
    """The shop's own picture, on a card."""
    PO.foto(c, os.path.join(ROOT, "bounce", "clips", "bota", "foto.png"), 0, 0, 840, -3 + 2 * math.sin(ph * 1.5))


@_prop
def celular(c, cor=0.0, n=1.0):
    def p(c, k):
        c.scale(0.86, 0.86)
        bota(c, 11)
    K.celular(c, 0, 0, 1.0, cor=cor, n=n, peca=p, cores=(COURO,))


# =========================================================================== clues
def _marca(c, cor):
    c.drawPath(_pe(), stroke(cor, 22))
    _dentes(c, cor, 0)
    c.drawLine(-60, 66, 60, 66, stroke(cor, 12))
    c.drawLine(-60, 142, 60, 142, stroke(cor, 12))


@_prop
def rastro(c, n=6.0):
    """Muddy boot prints going away down the corridor."""
    for i in range(int(n)):
        k = 0.36 - 0.045 * i
        c.save()
        c.translate((-1 if i % 2 else 1) * (150 - 18 * i), 300 - 100 * i + 7 * i * i)
        c.scale(k, k * 0.62)
        _marca(c, 0x6B4226)
        c.restore()


@_prop
def caixa(c, ab=0.0, treme=0.0, rabo=1.0, ph=0.0):
    """The boot's shoebox, 620 wide on the floor; ab 1 = lid off; rabo = the cat's tail sticking out."""
    c.rotate(3.5 * treme * math.sin(ph * 46))
    if rabo > 0.5:
        r = _curva((250, -300), (360, -330 + 24 * math.sin(ph * 4), 350, -470, 300, -500 + 20 * math.sin(ph * 4)))
        c.drawPath(r, stroke(INK, 50))
        c.drawPath(r, stroke(GA.CAT, 34))
        c.drawLine(312, -494, 300, -500, stroke(GA.CAT_D, 30))
    shape(c, rrect_path(-310, -300, 620, 300, 14), 0xE8590C, w=10, k=0.14)
    shape(c, rrect_path(-170, -210, 340, 140, 14), 0xFFF4DC, w=8)
    c.save()
    c.translate(-96, -140)
    c.scale(0.16, 0.16)
    bota(c, 24, etiqueta=False)
    c.restore()
    text(c, "BOTA", 60, -119, 60, INK, name=BOLD)
    c.save()
    if ab > 0.01:
        c.translate(-330 * ab, 250 * ab)
        c.rotate(-64 * ab)
    shape(c, rrect_path(-334, -376, 668, 96, 14), 0xC2410C, w=10, k=0.1)
    c.restore()


@_prop
def gato_bota(c, ph=0.0, acorda=0.0):
    """The cat asleep inside the boot: head out of the top."""
    c.save()
    c.translate(-195, -318 + 7 * math.sin(ph * 2.5))
    c.clipPath(ellipse_path(0, -80, 178, 215), doAntiAlias=True)
    GA.gato(c, -140 * 0.95, 205, 0.95, happy=1.0 - acorda, eyes=acorda)
    c.restore()
    bota(c)
    for sx in (-1, 1):
        shape(c, ellipse_path(-246 + sx * 62, -236, 32, 26), GA.CAT_L, w=7)
    if acorda < 0.5:
        for k in range(3):
            u = (ph * 0.5 + k / 3) % 1
            text(c, "Z", 20 + 190 * u, -330 - 230 * u, 70 + 70 * u, 0xFFFFFF, name=BOLD, outline=16)


# =========================================================================== worn
def vestida(k):
    """Costume hook: baggy jeans k, hem resting on big yellow boots."""
    jeans = J.vestida(k, sobe=34)["body"]

    def body(c, look, p, dims, top, hip):
        for sx, key in ((-1, "legL"), (1, "legR")):
            a = math.radians(p[key])
            x, y = sx * 36 + sx * math.sin(a) * ch.LEG_L, hip + math.cos(a) * ch.LEG_L
            c.save()
            c.translate(x + sx * 10, y - 42)
            c.scale(sx * 0.2, 0.2)
            bota(c, 28, etiqueta=False)
            c.restore()
        jeans(c, look, p, dims, top, hip)
    return dict(body=body)


def looks(L):
    pai = dict(skin="brown", shirt=0x37B24D, hair=0x1E1512, hair_style="short", eyes=0x3A2414, height=1.2, width=1.08, extras=("mustache",))
    L["pai_n"] = ch.Look(pants=0x8C6A4F, shoes=0xFF6B9D, **pai)
    for k in (0, 1, 3):
        L["pai_b%d" % k] = ch.Look(pants=J.CORES[k], shoes=COURO, fx=vestida(k), **pai)
        L["nico_b%d" % k] = ch.Look(skin="brown", shirt=0xF8F9FA, pants=J.CORES[k], shoes=COURO, hair=0x1E1512, hair_style="spiky", eyes=0x3A2414, fx=vestida(k))
    return L
