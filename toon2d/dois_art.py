"""Art for the 2-minute batch (fora, crush, preco, ciume, careca): price tags, crush counters, an ice-cream truck,
watermelons, a giant glass, a golden sneaker, and looks (green jealousy skins, bald heads, one lonely hair)."""
import copy
import math
import skia
from .gfx import INK, shape, rrect_path, poly_path, ellipse_path, circle, fill, stroke, text
from . import raissa_art as RA

FONT = "Montserrat-900.ttf"


def _skin(base, col):
    lk = copy.copy(base)
    lk.skin = col
    return lk


def _fio(c, look, p, fx, y, R):
    p_ = skia.Path()
    p_.moveTo(fx, y - R * 0.95)
    p_.cubicTo(fx + 25, y - R * 1.5, fx - 25, y - R * 1.7, fx + 10, y - R * 2.0)
    c.drawPath(p_, stroke(INK, 6))


def _gorro(c, look, p, fx, y, R):
    shape(c, ellipse_path(fx, y - R * 0.55, R * 1.02, R * 0.75), 0xE03131, w=5)
    shape(c, rrect_path(fx - R * 1.05, y - R * 0.45, R * 2.1, R * 0.32, R * 0.12), 0xF8F9FA, w=5)
    circle(c, fx, y - R * 1.32, R * 0.2, 0xF8F9FA, w=5)


def looks(L):
    for k, col in (("leticia_v1", 0xB2F2BB), ("leticia_v2", 0x8CE99A), ("leticia_v3", 0x2F9E44)):
        L[k] = _skin(L["leticia"], col)
    L["leticia_glow"] = _skin(L["leticia"], 0x69FF47)
    L["e3_v"] = _skin(L["e3"], 0x8CE99A)
    L["professora_v"] = _skin(L["professora"], 0x8CE99A)
    for k, col in (("alfredo_v", 0x69DB7C), ("alfredo_r", 0x9775FA), ("alfredo_a", 0xFFD43B)):
        L[k] = _skin(L["alfredo"], col)
    for k in ("beto", "alfredo"):
        b = copy.copy(L[k])
        b.hair_style = "bald"
        L[k + "_careca"] = b
    ab = copy.copy(L["alfredo_careca"])
    ab.fx = dict(ab.fx or {})
    ab.fx["head"] = RA._cap
    L["alfredo_bone"] = ab
    af = copy.copy(L["alfredo_careca"])
    af.fx = dict(af.fx or {})
    af.fx["head"] = _fio
    L["alfredo_fio"] = af
    from . import tesouro_art as TS
    for k, head in (("alfredo_gorro", _gorro), ("alfredo_pirata", TS.pirate_head(None))):
        a = copy.copy(L["alfredo_careca"])
        a.fx = dict(a.fx or {})
        a.fx["head"] = head
        L[k] = a
    pe = copy.copy(L["alfredo"])
    pe.hair_style, pe.hair = "long", 0xF2C94C
    L["alfredo_peruca"] = pe
    pc = copy.copy(L["empresario"])
    pc.hair_style = "bald"
    L["empresario_careca"] = pc
    kd = copy.copy(L["e8"])
    kd.hair_style = "long"
    L["e8_cabelao"] = kd
    lt = copy.copy(L["leticia"])
    lt.hair_style = "spiky"
    L["leticia_torta"] = lt
    return L


def preco(c, x, y, s=1.0, txt="", a=1.0, glow=0.0):
    """A yellow price tag hanging at (x, y) with txt; glow 0..1 makes it shine gold."""
    if x < -2000 or not txt or a <= 0.01:
        return
    from .gfx import font
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    size = min(46.0, 46.0 * 230 / max(1.0, font(46, FONT).measureText(txt)))
    if glow > 0.01:
        c.drawCircle(0, 0, 190, fill(0xFFE066, int(120 * glow)))
    c.drawLine(-110, -40, -150, -110, stroke(INK, 5))
    shape(c, poly_path([(-150, -40), (130, -40), (150, 0), (130, 40), (-150, 40)]), 0xFFD43B if glow < 0.5 else 0xFAB005, w=6)
    c.drawCircle(-120, 0, 10, fill(0xFFFFFF))
    c.drawCircle(-120, 0, 10, stroke(INK, 4))
    text(c, txt, 15, size * 0.35, size, INK, name=FONT)
    c.restore()


def contador(c, x, y, s=1.0, v=0.0, a=1.0, glow=0.0):
    """A pink heart badge with a number (how many people like you); glow pulses it."""
    if x < -2000 or a <= 0.01:
        return
    c.save()
    c.translate(x, y)
    k = s * (1.0 + 0.15 * glow)
    c.scale(k, k)
    if glow > 0.01:
        c.drawCircle(0, 0, 150, fill(0xFF8FB1, int(110 * glow)))
    hp = skia.Path()
    hp.moveTo(0, 60)
    hp.cubicTo(-120, -20, -70, -110, 0, -55)
    hp.cubicTo(70, -110, 120, -20, 0, 60)
    shape(c, hp, 0xF06595 if v >= 0.5 else 0xADB5BD, w=6)
    text(c, "%d" % round(v), 0, 4, 54 if v < 100 else 42, 0xFFFFFF, name=FONT, outline=4, ink=INK)
    c.restore()


def caminhao(c, x, y, s=1.0, flip=1, ph=0.0):
    """An ice-cream truck standing on (x, y), facing flip; ph spins the wheels."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * flip, s)
    shape(c, rrect_path(-330, -400, 460, 330, 24), 0xFFF0F6, w=7)
    shape(c, rrect_path(130, -300, 200, 230, 24), 0xF783AC, w=7)
    shape(c, rrect_path(170, -270, 120, 90, 12), 0xA5D8FF, w=5)
    shape(c, rrect_path(-290, -330, 300, 120, 14), 0x5C3D2E, w=5)
    for i, col in enumerate((0xFFC9C9, 0xFFF3BF, 0xB2F2BB)):
        cx = -240 + i * 100
        shape(c, poly_path([(cx - 28, -250), (cx + 28, -250), (cx, -180)]), 0xE8A55C, w=4)
        circle(c, cx, -268, 30, col, w=4)
    c.save()
    c.scale(flip, 1)
    text(c, "SORVETE", -100 * flip, -150, 50, 0xE64980, name=FONT)
    c.restore()
    for wx in (-220, 220):
        circle(c, wx, -60, 60, 0x343A40, w=6)
        circle(c, wx, -60, 24, 0xCED4DA, w=4)
        a_ = ph * 6.283
        c.drawLine(wx, -60, wx + 22 * math.cos(a_), -60 + 22 * math.sin(a_), stroke(INK, 5))
    c.restore()


def melancias(c, x, y, s=1.0, n=7):
    """A pile of watermelons standing on (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rows = [(-180, 0), (-60, 0), (60, 0), (180, 0), (-120, -95), (0, -95), (120, -95), (-60, -190), (60, -190)]
    for mx, my in rows[:int(n)]:
        shape(c, ellipse_path(mx, my - 50, 70, 52), 0x2F9E44, w=5)
        for k in (-35, 0, 35):
            c.drawLine(mx + k, my - 98, mx + k * 0.7, my - 4, stroke(0x1B5E20, 6))
    c.restore()


def copao(c, x, y, s=1.0):
    """A giant glass of water standing on (x, y) (for someone tiny)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawPath(poly_path([(-108, -250), (108, -250), (95, -8), (-95, -8)]), fill(0x74C0FC, 110))
    c.drawPath(poly_path([(-120, -360), (120, -360), (95, 0), (-95, 0)]), stroke(INK, 6))
    c.drawLine(-112, -250, 112, -250, stroke(0x339AF0, 5))
    c.restore()


def banquinho(c, x, y, s=1.0):
    """A small wooden stool standing on (x, y), 240 tall."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for lx in (-70, 70):
        shape(c, rrect_path(lx - 12, -220, 24, 220, 6), 0xA0522D, w=5)
    shape(c, rrect_path(-100, -250, 200, 36, 10), 0xC97B3C, w=5)
    c.restore()


def lagarta(c, x, y, s=1.0, ph=0.0):
    """A green caterpillar crawling at (x, y), facing +x; ph wiggles it."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for i in range(5):
        bx = -i * 34
        by = -18 - 10 * math.sin(ph * 6.283 + i * 1.1)
        circle(c, bx, by, 22, 0x8CE99A if i else 0x69DB7C, w=4)
    c.drawCircle(8, -26, 5, fill(INK))
    c.drawLine(4, -40, 12, -58, stroke(INK, 4))
    c.restore()


def fio(c, x, y, s=1.0, rot=0.0):
    """One falling hair, curly line centred at (x, y)."""
    if x < -2000:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    p_ = skia.Path()
    p_.moveTo(0, -70)
    p_.cubicTo(50, -35, -50, 20, 0, 70)
    c.drawPath(p_, stroke(INK, 14))
    c.drawPath(p_, stroke(0x6B4423, 8))
    c.restore()


def tenis_ouro(c, x, y):
    """A golden sneaker held in the hand."""
    c.save()
    c.translate(x, y - 20)
    shape(c, poly_path([(-60, 10), (-55, -40), (-10, -45), (20, -15), (70, -5), (75, 25), (-60, 25)]), 0xFAB005, w=5)
    c.drawLine(-58, 25, 75, 25, stroke(0xFFFFFF, 8))
    for k in (-30, -15, 0):
        c.drawLine(k, -38, k + 14, -30, stroke(INK, 3))
    c.restore()


def violao(c, x, y):
    """A guitar held in the hand."""
    c.save()
    c.translate(x, y)
    shape(c, rrect_path(-12, -170, 24, 130, 8), 0x8B5A3C, w=4)
    shape(c, ellipse_path(0, 20, 62, 72), 0xE8A55C, w=5)
    shape(c, ellipse_path(0, -40, 46, 46), 0xE8A55C, w=5)
    c.drawCircle(0, 0, 18, fill(INK))
    c.restore()


if __name__ == "__main__":   # self-check: every drawing runs on a canvas
    surf = skia.Surface(1080, 1200)
    cv = surf.getCanvas()
    cv.clear(0xFFFFFFFF)
    preco(cv, 300, 200, txt="R$ 1,50")
    contador(cv, 700, 200, v=112, glow=1.0)
    caminhao(cv, 540, 800, s=0.9, ph=0.3)
    melancias(cv, 300, 1150, s=0.8)
    copao(cv, 850, 1150)
    tenis_ouro(cv, 150, 500)
    violao(cv, 950, 500)
    surf.makeImageSnapshot().save("/tmp/claude-0/s/081360614620/da.png")
    print("ok")
