"""Art for 'A sombra do Beto roubou sua namorada!': living shadows (dark violet copies of their owners that stand
up beside them), the dark strip that ties a shadow to its owner's feet, the city's power switch, and the
shadow's protest sign."""
import copy

import skia

from . import queda_art as QA
from .gfx import INK, shape, rrect_path, circle, fill, stroke, text

SKIN, HAIR = 0x5B5478, 0x2E2A40


def dark(look, height=None, width=None):
    s = copy.copy(look)
    s.skin = s.shirt = s.sleeve = s.pants = s.shoes = SKIN
    if s.dress is not None:
        s.dress = SKIN
    s.hair = HAIR
    s.extras = set(x for x in s.extras if x in ("glasses",))
    s.fx = {}
    if height:
        s.height = height
    if width:
        s.width = width
    return s


def looks(L):
    L["sombra"] = sb = dark(L["beto"], 1.12, 1.1)
    sb.fx = dict(head=QA.bonito_hook(2))
    L["sombra_al"] = dark(L["alfredo"])
    for n in ("e1", "e2", "senhora"):
        L["s_" + n] = dark(L[n])
    return L


# --------------------------------------------------------------------------- props
def laco(c, x, y, s=1.0, x1=0.0, a=1.0):
    """The flat shadow strip on the ground from an owner's feet (x) to his shadow's feet (x1)."""
    if a <= 0.01:
        return
    p = skia.Path()
    p.moveTo(x, y - 22)
    p.cubicTo((x + x1) / 2, y - 40, (x + x1) / 2, y - 40, x1, y - 26)
    p.lineTo(x1, y + 26)
    p.cubicTo((x + x1) / 2, y + 44, (x + x1) / 2, y + 44, x, y + 22)
    p.close()
    c.drawPath(p, fill(HAIR, int(210 * a)))


def central(c, x, y, s=1.0, lever=0.0):
    """The city's power switch box. lever 0 = up (on), 1 = down (off)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-170, -520, 340, 520, 20), 0x868E96, w=8)
    shape(c, rrect_path(-140, -490, 280, 90, 12), 0xFFD43B, w=5)
    text(c, "ENERGIA DA", 0, -456, 34, INK)
    text(c, "CIDADE", 0, -418, 34, INK)
    shape(c, rrect_path(-40, -360, 80, 260, 20), 0x343A40, w=5)
    c.save()
    c.translate(0, -230)
    c.rotate(-60 + 120 * lever)
    c.drawLine(0, 0, 0, -150, stroke(INK, 34))
    c.drawLine(0, 0, 0, -150, stroke(0xE2453C, 24))
    circle(c, 0, -160, 34, 0xE2453C, w=6)
    c.restore()
    text(c, "ON", -100, -320, 30, 0x2B8A3E)
    text(c, "OFF", -100, -130, 30, 0xC92A2A)
    c.restore()


def cartaz(c, x, y):
    c.save()
    c.translate(x, y)
    c.scale(1.5, 1.5)
    c.translate(-x, -y)
    _cartaz(c, x, y)
    c.restore()


def _cartaz(c, x, y):
    c.drawLine(x, y + 40, x, y - 260, stroke(0x8B5A3C, 14))
    shape(c, rrect_path(x - 200, y - 420, 400, 180, 14), 0xFFFFFF, w=7)
    text(c, "NÃO AGUENTO MAIS", x, y - 352, 38, 0xC92A2A)
    text(c, "ESSE DONO!", x, y - 300, 46, 0xC92A2A)
