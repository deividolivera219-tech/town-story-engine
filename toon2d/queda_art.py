"""Art for 'Beto descobriu que toda vez que caía, ficava mais bonito!': ugly Beto and his beauty levels (b1..b4),
a 'just fell, now gorgeous' head hook for anyone, models, a ladder, a flip-flop, a standing mirror that cracks,
stone statues of the town, gifts and the BELEZA meter."""
import copy
import math
import random

import skia

from . import character as ch
from . import engine as E
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


def _star(c, x, y, r, color=0xFFFFFF):
    E._star4(c, x, y, r, color, 255)


# --------------------------------------------------------------------------- faces
def feio_head(c, look, p, x, y, R):
    """Ugly Beto: unibrow, a potato nose, pimples, messy strands and a missing tooth."""
    if p.get("back"):
        return
    pth = skia.Path()
    pth.moveTo(x - 70, y - 42)
    pth.quadTo(x, y - 62, x + 70, y - 42)
    c.drawPath(pth, stroke(0x3A2414, 16))                                   # unibrow
    shape(c, ellipse_path(x + 4, y + 18, 30, 24), 0xE79A7A, w=5)           # potato nose
    for dx, dy in ((-62, 30), (58, 40), (-40, 58), (70, -6), (20, -78)):
        c.drawCircle(x + dx, y + dy, 8, fill(0xE0504A))
    for dx in (-30, 10, 44):                                               # messy strands
        c.drawLine(x + dx, y - R * 0.95, x + dx + 26, y - R * 1.35, stroke(look.hair, 9))
        c.drawLine(x + dx, y - R * 0.95, x + dx + 26, y - R * 1.35, stroke(INK, 3))


def bonito_hook(level=1, base=None):
    """Head hook: the post-fall glow. level 1 = sparkle + lashes, 2 = + chin, 3 = + halo, 4 = rainbow halo."""
    def fn(c, look, p, x, y, R):
        if base:
            base(c, look, p, x, y, R)
        if p.get("back"):
            return
        if level >= 3:                                                      # halo over the head
            col = 0xFFD43B if level == 3 else 0xFF6BD6
            c.drawOval(skia.Rect.MakeLTRB(x - 90, y - R * 1.62, x + 90, y - R * 1.38), stroke(col, 12))
            c.drawOval(skia.Rect.MakeLTRB(x - 90, y - R * 1.62, x + 90, y - R * 1.38), stroke(INK, 3))
        if level >= 2:
            c.drawLine(x - 10, y + R * 0.82, x + 10, y + R * 0.82, stroke(0xC98A68, 5))     # chiselled chin
        for sd in (-1, 1):                                                  # lashes
            for k in range(3):
                a = math.radians(-120 + k * 30) if sd < 0 else math.radians(-60 - k * 30)
                x0, y0 = x + sd * 40 + math.cos(a) * 26, y - 6 + math.sin(a) * 26
                c.drawLine(x0, y0, x0 + math.cos(a) * 14, y0 + math.sin(a) * 14, stroke(INK, 4))
        _star(c, x - R * 0.55, y - R * 0.95, 18 + 6 * level)                # a twinkle in the hair
        if level >= 2:
            _star(c, x + R * 0.95, y - R * 0.2, 14 + 4 * level, 0xFFF3B0)
    return fn


def _blazer(c, look, p, dims, top, hip_y):
    tw = dims[0]
    for sd in (-1, 1):
        shape(c, poly_path([(sd * tw * 0.12, top + 6), (sd * tw * 0.48, top + 10), (sd * tw * 0.48, hip_y - 8),
                            (sd * tw * 0.20, hip_y - 8)]), look.sleeve, w=4)


def looks(L):
    b = L["beto"]
    f = copy.copy(b)
    f.shirt = f.sleeve = 0x8F8E6A
    f.pants, f.hair = 0x5C4A3A, 0x4A3220
    f.fx = dict(b.fx, head=feio_head)
    L["beto"] = f                                                           # the story starts with ugly Beto
    b1 = copy.copy(b)
    b1.fx = dict(b.fx, head=bonito_hook(1, b.fx.get("head")))
    L["b1"] = b1
    b2 = copy.copy(b)
    b2.shirt, b2.sleeve, b2.pants, b2.shoes = 0xFFFFFF, 0x1F3A68, 0x1F3A68, 0x111111
    b2.fx = dict(b.fx, head=bonito_hook(2, b.fx.get("head")), body=_blazer)
    L["b2"] = b2
    b3 = copy.copy(b2)
    b3.shirt, b3.sleeve, b3.pants = 0xFFF3BF, 0xF2B705, 0xFFFFFF
    b3.fx = dict(b2.fx, head=bonito_hook(3, b.fx.get("head")))
    L["b3"] = b3
    b4 = copy.copy(b3)
    b4.sleeve = 0xE64980
    b4.fx = dict(b3.fx, head=bonito_hook(4, b.fx.get("head")))
    L["b4"] = b4
    for n in ("homem", "e5", "e1", "e7"):                                    # townsfolk after their own fall
        lk = copy.copy(L[n])
        lk.fx = dict(lk.fx, head=bonito_hook(2, lk.fx.get("head")))
        L[n + "_b"] = lk
    L["modelo"] = ch.Look(skin="brown", shirt=0x111111, pants=0x111111, shoes=0xC92A2A, hair=0x1A120C,
                          hair_style="long", dress=0x111111, eyes=0x3A2A20, extras=("blush",), height=1.22)
    L["modelo2"] = ch.Look(skin="light", shirt=0xF1F3F5, sleeve=0xF1F3F5, pants=0x495057, shoes=0x111111,
                           hair=0xE8C15A, hair_style="short", eyes=0x2E5E9E, height=1.26)
    for n in ("modelo", "modelo2"):
        L[n].fx = {"head": bonito_hook(2)}
    return L


def stone(look):
    s = copy.copy(look)
    s.skin, s.shirt, s.sleeve, s.pants, s.shoes = 0xB3AFA8, 0x9C978F, 0x9C978F, 0x8A857E, 0x77726C
    s.hair, s.eyes = 0x8F8A83, 0x5E5A55
    if s.dress is not None:
        s.dress = 0xA39E96
    s.fx, s.extras = {}, set(look.extras) - {"blush"}
    s.frozen = True                 # statues never move, even in the bouncy look
    return s


def estatua_f(look, pose):
    """Prop factory: a stone townsperson on a pedestal; sad=1 droops it (it suddenly looks ugly)."""
    sl = stone(look)

    def fn(c, x, y, s=1.0, sad=0.0):
        h = 150
        top = y - (h + 26) * s
        ch.draw(c, sl, dict(ch.POSE, x=x, y=top, s=s, expr="sad" if sad > 0.5 else "proud",
                            squash=1.0 - 0.06 * sad, **pose), 0.0)
        shape(c, rrect_path(x - 170 * s, y - h * s, 340 * s, h * s, 10 * s), 0xC9C3B8, w=6, k=0.15)
        shape(c, rrect_path(x - 195 * s, y - h * s - 26 * s, 390 * s, 32 * s, 8 * s), 0xD8D2C6, w=5)
        if sad > 0.5:                                                       # little grey cloud of shame
            for dx in (-40, 0, 40):
                c.drawCircle(x + dx, top - 640 * s, 36 * s, fill(0x868E96))
    return fn


# --------------------------------------------------------------------------- props
def escada(c, x, y, s=1.0):
    """A tall A-frame ladder (feet at y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sd in (-1, 1):
        c.drawLine(sd * 160, 0, sd * 40, -900, stroke(INK, 26))
        c.drawLine(sd * 160, 0, sd * 40, -900, stroke(0xF59F00, 16))
    for k in range(1, 6):
        yy = -k * 150
        half = 160 - 120 * k / 6
        c.drawLine(-half, yy, half, yy, stroke(INK, 18))
        c.drawLine(-half, yy, half, yy, stroke(0xFFC078, 10))
    shape(c, rrect_path(-70, -930, 140, 40, 8), 0xF59F00, w=5)
    c.restore()


def chinelo(c, x, y, s=1.0, rot=0.0):
    """A lonely flip-flop on the pavement."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    shape(c, ellipse_path(0, -14, 80, 26), 0x1C7ED6, w=5)
    shape(c, ellipse_path(0, -22, 70, 18), 0xFFFFFF, w=0)
    c.drawLine(-40, -26, 10, -44, stroke(0xFFD43B, 9))
    c.drawLine(10, -44, 30, -26, stroke(0xFFD43B, 9))
    c.restore()


def espelho(c, x, y, s=1.0, crack=0.0, ph=0.0):
    """A standing mirror (feet at y); crack 0..1 shatters it."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-200, -900, 400, 820, 160), 0xC9902E, w=8, k=0.15)
    glass = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-170, -870, 170, -110), 140, 140)
    c.drawRRect(glass, fill(0xCFE9F3))
    c.drawLine(-110, -650, -10, -770, stroke(0xFFFFFF, 18, 160))
    if crack > 0:
        r = random.Random(7)
        cx, cy = 0, -500
        for k in range(10):
            a = k * 0.63 + r.uniform(-0.2, 0.2)
            L = 360 * min(1.0, crack * 1.4) * r.uniform(0.6, 1.0)
            c.drawLine(cx, cy, cx + math.cos(a) * L, cy + math.sin(a) * L * 1.3, stroke(INK, 5))
        c.drawCircle(cx, cy, 30 * crack, fill(0xFFFFFF))
    c.drawRRect(glass, stroke(INK, 6))
    for sx in (-1, 1):
        c.drawLine(sx * 120, -90, sx * 180, 0, stroke(INK, 18))
        c.drawLine(sx * 120, -90, sx * 180, 0, stroke(0xC9902E, 10))
    c.restore()


def presente(c, x, y):
    """A gift box with a red bow (held)."""
    shape(c, rrect_path(x - 60, y - 110, 120, 100, 8), 0x4DABF7, w=5)
    c.drawRect(skia.Rect.MakeLTRB(x - 10, y - 110, x + 10, y - 10), fill(0xE03131))
    c.drawCircle(x - 22, y - 122, 18, fill(0xE03131))
    c.drawCircle(x + 22, y - 122, 18, fill(0xE03131))


def carta(c, x, y):
    """A pink invitation envelope (held)."""
    shape(c, rrect_path(x - 60, y - 90, 120, 80, 8), 0xFFC9DE, w=5)
    c.drawPath(skia.Path().moveTo(x - 60, y - 90).lineTo(x, y - 46).lineTo(x + 60, y - 90), stroke(INK, 4))
    c.drawCircle(x, y - 46, 12, fill(0xE03131))


def anel(c, x, y):
    """A ring in an open red box (a proposal)."""
    shape(c, rrect_path(x - 40, y - 70, 80, 60, 10), 0xC0182E, w=4)
    c.drawCircle(x, y - 84, 20, stroke(0xF2C230, 8))
    _star(c, x, y - 108, 14, 0xBFE6FF)


def camera(c, x, y):
    shape(c, rrect_path(x - 60, y - 90, 120, 80, 14), 0x2E3240, w=5)
    circle(c, x, y - 50, 26, 0x8FD3F5, w=5)


def taca(c, x, y):
    """Golden trophy 'O MAIS BONITO' (held)."""
    shape(c, poly_path([(x - 60, y - 190), (x + 60, y - 190), (x + 40, y - 90), (x - 40, y - 90)], smooth=True),
          0xF2C230, w=5)
    shape(c, rrect_path(x - 12, y - 95, 24, 60, 6), 0xF2C230, w=4)
    shape(c, rrect_path(x - 45, y - 40, 90, 26, 6), 0xC9902E, w=4)


# --------------------------------------------------------------------------- the BELEZA meter
def medidor(t0, t1, label, fill_=1.0, color=0xF06595, y=1290, maxed=False):
    """A beauty meter on screen: BELEZA x10 / x100 ... (red and shaking when it hits the limit)."""
    def fn(c, t):
        k = E.back_out(min(1.0, max(0.0, (t - t0) / 0.3))) if hasattr(E, "back_out") else 1.0
        u = min(1.0, max(0.0, (t - t0) / 0.6))
        sh = math.sin(t * 50) * 6 if maxed else 0
        c.save()
        c.translate(540 + sh, y)
        c.scale(k, k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-420, -95, 420, 95), 30, 30), fill(0x1A1A2E, 220))
        text(c, "BELEZA", -250, -22, 44, 0xFFFFFF, name=FONT)
        text(c, label, 230, -18, 58, 0xFF4D4F if maxed else 0xFFD43B, name=FONT)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-380, 20, 380, 62), 20, 20), fill(0x495057))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-380, 20, -380 + 760 * fill_ * u, 62), 20, 20),
                    fill(0xFF4D4F if maxed else color))
        c.restore()
    return (t0, t1, fn)
