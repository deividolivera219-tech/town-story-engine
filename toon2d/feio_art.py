"""Art for 'Beto ficou tão feio que foi expulso da cidade!': Beto's ugliness levels (handsome -> messy hair ->
horrible outfit -> braces + giant glasses -> exaggerated -> monstrous), ugly-rich Alfredo, the mayor, a mansion,
a helicopter, the city hall, money things (empty wallet, coins, briefcase of cash) and the expulsion order."""
import copy
import math

import skia

from . import character as ch
from . import scenes as S
from . import queda_art as QA
from . import preso_art as PR
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"
X0, X1 = -700, 1780


# --------------------------------------------------------------------------- face hooks (stacking levels)
def _messy(c, look, x, y, R):
    for dx, a in ((-60, -40), (-20, -10), (20, 20), (55, 45), (-5, 70)):
        ex = x + dx + math.sin(math.radians(a)) * R * 0.5
        c.drawLine(x + dx, y - R * 0.9, ex, y - R * 1.45, stroke(look.hair, 12))
        c.drawLine(x + dx, y - R * 0.9, ex, y - R * 1.45, stroke(INK, 3))


def _braces(c, x, y, R):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 34, y + R * 0.38, x + 34, y + R * 0.52), 6, 6),
                fill(0xC9CFD6))
    for k in range(-2, 3):
        c.drawRect(skia.Rect.MakeXYWH(x + k * 13 - 4, y + R * 0.37, 8, R * 0.16), fill(0x868E96))


def _giant_glasses(c, x, y, R):
    for sd in (-1, 1):
        c.drawCircle(x + sd * 44, y - 4, 50, fill(0xFFFFFF, 70))
        c.drawCircle(x + sd * 44, y - 4, 50, stroke(INK, 12))
    c.drawLine(x - 8, y - 10, x + 8, y - 10, stroke(INK, 10))


def feio_f(level):
    """level 1 messy hair, 2 = same (outfit is the body), 3 braces + giant glasses + unibrow,
    4 + ugly nose/pimples, 5 + warts, tongue out and extra eyebrows."""
    def fn(c, look, p, x, y, R):
        if p.get("back"):
            return
        _messy(c, look, x, y, R)
        if level >= 4:
            QA.feio_head(c, look, p, x, y, R)
        if level >= 3:
            _braces(c, x, y, R)
            _giant_glasses(c, x, y, R)
        if level >= 5:
            for dx, dy, r in ((-75, -40, 14), (80, 20, 12), (-30, -88, 10), (60, -70, 16)):
                circle(c, x + dx, y + dy, r, 0x6B8E23, w=3)
            for sd in (-1, 1):                                              # extra eyebrows
                c.drawLine(x + sd * 20, y - 92, x + sd * 80, y - 78, stroke(0x3A2414, 10))
            shape(c, ellipse_path(x + 14, y + R * 0.68, 18, 26), 0xE64980, w=4)  # tongue out
    return fn


def _chain(c, look, p, dims, top, hip_y):
    """Gold chain with a big $ (the rich)."""
    if p.get("back"):
        return
    tw = dims[0]
    c.drawArc(skia.Rect.MakeLTRB(-tw * 0.3, top - 30, tw * 0.3, top + 90), 20, 140, False, stroke(0xF2C230, 9))
    circle(c, 0, top + 92, 24, 0xF2C230, w=4)
    text(c, "$", 0, top + 104, 32, 0x8A6A10, name=FONT)


def _patches(c, look, p, dims, top, hip_y):
    """The poor: patches on the shirt."""
    if p.get("back"):
        return
    tw = dims[0]
    for px, py, col in ((-tw * 0.22, top + 70, 0xF4D35E), (tw * 0.12, top + 130, 0x9AD1D4)):
        shape(c, rrect_path(px - 22, py - 18, 44, 36, 6), col, w=4)
        for k in range(3):
            c.drawLine(px - 18 + k * 18, py - 18, px - 18 + k * 18, py - 26, stroke(INK, 3))


def looks(L):
    b = L["beto"]
    L["beto_bonito"] = bb = copy.copy(b)
    bb.fx = dict(b.fx, head=QA.bonito_hook(1, b.fx.get("head")), body=_patches)
    cab = copy.copy(b)
    cab.fx = dict(b.fx, head=feio_f(1), body=_patches)
    L["beto_cab"] = cab
    roupa = copy.copy(cab)
    roupa.shirt, roupa.sleeve, roupa.pants, roupa.shoes = 0xB5E61D, 0xFF66CC, 0xF08C2E, 0x7048E8
    roupa.fx = dict(b.fx, head=feio_f(2))
    L["beto_roupa"] = roupa
    f3 = copy.copy(roupa)
    f3.fx = dict(b.fx, head=feio_f(3))
    L["beto_f3"] = f3
    rico = copy.copy(f3)
    rico.fx = dict(b.fx, head=feio_f(3), body=_chain)
    L["beto_rico"] = rico
    f4 = copy.copy(rico)
    f4.skin = 0xD9C27A
    f4.fx = dict(b.fx, head=feio_f(4), body=_chain)
    L["beto_f4"] = f4
    f5 = copy.copy(f4)
    f5.skin = 0xA9C46A
    f5.hair = 0x2B8A3E
    f5.fx = dict(b.fx, head=feio_f(5), body=_chain)
    L["beto_f5"] = f5
    al = copy.copy(L["alfredo"])
    al.fx = dict(al.fx, head=feio_f(4))
    L["alfredo_f"] = al
    pref = copy.copy(L["professor"])
    pref.shirt = pref.sleeve = pref.pants = 0x22304A
    pref.extras = {"mustache", "tie"}
    pref.height, pref.width = 1.25, 1.25
    pref.fx = dict(pref.fx, body=PR._faixa)
    L["prefeito"] = pref
    pobre = copy.copy(L["e3"])
    pobre.fx = dict(pobre.fx, head=QA.bonito_hook(1, pobre.fx.get("head")), body=_patches)
    L["pobre"] = pobre
    rica = copy.copy(L["senhora"])
    rica.fx = dict(rica.fx, head=feio_f(4), body=_chain)
    L["rica"] = rica
    return L


# --------------------------------------------------------------------------- held things
def carteira_vazia(c, x, y):
    shape(c, rrect_path(x - 80, y - 70, 160, 80, 10), 0x6B4A2A, w=5)
    shape(c, rrect_path(x - 66, y - 60, 132, 60, 8), 0x3A2A1A, w=3)
    for k in range(3):                                                   # a fly buzzing out
        c.drawCircle(x + 30 + k * 26, y - 120 - k * 30, 5, fill(INK))
    circle(c, x + 110, y - 210, 12, 0x343A40, w=3)
    for sd in (-1, 1):
        c.drawOval(skia.Rect.MakeLTRB(x + 110 + sd * 4 - 10, y - 236, x + 110 + sd * 4 + 10, y - 216),
                   fill(0xFFFFFF, 180))


def moedas(c, x, y):
    for k in range(3):
        circle(c, x - 20 + k * 22, y - 20 - k * 8, 22, 0xC9A227, w=4)


def maleta(c, x, y):
    """Open briefcase full of cash."""
    shape(c, rrect_path(x - 110, y - 150, 220, 150, 12), 0x343A40, w=5)
    for k in range(4):
        for j in range(2):
            shape(c, rrect_path(x - 95 + k * 48, y - 136 + j * 64, 44, 56, 4), 0x5FBF6A, w=3)
    shape(c, rrect_path(x - 30, y - 170, 60, 24, 8), 0x343A40, w=4)


def leque(c, x, y):
    """A fan of bills held up (offering money)."""
    for k in range(6):
        c.save()
        c.translate(x, y - 40)
        c.rotate(-50 + k * 20)
        shape(c, rrect_path(-30, -130, 60, 130, 6), 0x5FBF6A, w=4)
        text(c, "$", 0, -50, 40, 0x2E7D32, name=FONT)
        c.restore()


def ordem(c, x, y):
    shape(c, rrect_path(x - 90, y - 230, 180, 230, 6), 0xFFFFFF, w=5)
    text(c, "ORDEM DE", x, y - 192, 26, INK, name=FONT)
    text(c, "EXPULSÃO", x, y - 160, 30, 0xE2453C, name=FONT)
    for k in range(3):
        c.drawLine(x - 60, y - 120 + k * 26, x + 60, y - 120 + k * 26, stroke(0x9AA0AA, 5))
    circle(c, x + 40, y - 34, 26, 0xE2453C, w=4)


# --------------------------------------------------------------------------- props
def mansao(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-640, -900, 1280, 900, 8), 0xFFF3D6, w=8)
    shape(c, poly_path([(-700, -900), (0, -1220), (700, -900)]), 0xC92A2A, w=8)
    shape(c, rrect_path(-200, -1110, 400, 110, 14), 0xF2C230, w=6)
    text(c, "MANSÃO", 0, -1035, 70, 0x8A6A10, name=FONT)
    for px in (-560, -380, 300, 480):
        shape(c, rrect_path(px, -820, 80, 820, 8), 0xFFFFFF, w=6)
    for wx in (-240, 120):
        for wy in (-780, -480):
            shape(c, rrect_path(wx, wy, 130, 170, 8), 0xBFE3F7, w=5)
    shape(c, rrect_path(-110, -420, 220, 420, 10), 0x8B5A3C, w=6)
    circle(c, 70, -210, 14, 0xF2C230, w=3)
    for k in range(3):
        shape(c, rrect_path(-300 - k * 30, -40 + k * 20, 600 + k * 60, 30, 6), 0xE9ECEF, w=5)
    c.restore()


def helicoptero(c, x, y, s=1.0, spin=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(120, -230, 360, 50, 20), 0x2F3442, w=6)              # tail
    shape(c, ellipse_path(0, -230, 220, 130), 0xF2C230, w=7, k=0.12)
    shape(c, ellipse_path(-60, -250, 110, 70), 0xBFE3F7, w=5)
    text(c, "$", 80, -200, 70, 0x8A6A10, name=FONT)
    for sd in (-1, 1):
        c.drawLine(sd * 140, -90, sd * 100, -10, stroke(INK, 8))
    c.drawLine(-220, -10, 220, -10, stroke(INK, 10))
    c.drawLine(0, -360, 0, -400, stroke(INK, 10))
    w = 420 * abs(math.cos(spin * 20))
    c.drawLine(-w, -400, w, -400, stroke(0x495057, 14))
    c.restore()


def prefeitura(c):
    """City hall office: flags, a big desk, PREFEITURA sign."""
    S._vgrad(c, X0, -900, X1, S.FLOOR, 0xF1E3C8, 0xE6D3B0)
    shape(c, rrect_path(240, 260, 600, 130, 18), 0x22304A, w=7)
    text(c, "PREFEITURA", 540, 352, 78, 0xF2C230, name=FONT)
    for fx_, col in ((60, 0x2F9E44), (1020, 0x2F5DA8)):
        c.drawLine(fx_, 1300, fx_, 560, stroke(0x8A6A10, 12))
        shape(c, poly_path([(fx_, 560), (fx_ + 200, 600), (fx_, 760)]), col, w=5)
    for wx in (-400, 1260):
        shape(c, rrect_path(wx, 500, 260, 520, 10), 0xBFE3F7, w=7)
    S._vgrad(c, X0, S.FLOOR, X1, 2700, 0x8C2F39, 0x6B1F28)


S.SCENES.update(prefeitura=prefeitura)
