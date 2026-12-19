"""Art for 'Beto foi preso por um crime que ainda não cometeu!': the delegado, prisoners in orange, Beto with the
presidential sash, dream bubbles (bank robbery, a bill, a vase, the escape, the president), a door that gets kicked
in, a cell wall that collapses, a police dog, Zzz, a cup of water, a bill, a vase and a badge."""
import copy
import math
import random

import skia

from . import character as ch
from . import scenes as S
from . import scenes2 as S2
from . import scenes3 as S3
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


# --------------------------------------------------------------------------- looks
def _faixa(c, look, p, dims, top, hip_y):
    """Presidential sash: green and yellow, shoulder to hip."""
    if p.get("back"):
        return
    tw = dims[0]
    a, b = (-tw * 0.46, top + 4), (tw * 0.40, hip_y - 6)
    for col, off in ((0x2F9E44, 0), (0xFFD43B, 16)):
        shape(c, poly_path([(a[0] + off, a[1]), (a[0] + 46 + off, a[1]), (b[0] + off, b[1]),
                            (b[0] - 46 + off, b[1])]), col, w=4 if off == 0 else 0)
    circle(c, tw * 0.15, (top + hip_y) / 2 + 30, 22, 0xFFD43B, w=4)


def _badge_body(c, look, p, dims, top, hip_y):
    if p.get("back") or p.get("nobadge", 0.0) > 0.5:
        return
    tw = dims[0]
    x, y = tw * 0.22, top + 60
    pth = skia.Path()
    for k in range(10):
        r = 30 if k % 2 == 0 else 14
        a = math.radians(-90 + k * 36)
        (pth.moveTo if k == 0 else pth.lineTo)(x + math.cos(a) * r, y + math.sin(a) * r)
    pth.close()
    shape(c, pth, 0xF2C230, w=4)


def looks(L):
    pol = L["policial"]
    d = copy.copy(pol)
    d.skin = ch.SKIN["light"]
    d.shirt, d.sleeve, d.pants = 0x8C6E54, 0x8C6E54, 0x4A3A2E
    d.hair = 0x9A9A9A
    d.extras = ("mustache", "tie")
    d.height, d.width = 1.25, 1.3
    d.fx = dict(pol.fx, body=_badge_body)
    L["delegado"] = d
    pale = copy.copy(d)
    pale.skin = 0xF4F6F8                                                    # "ficou branco"
    L["delegado_b"] = pale
    for n, base in (("preso1", "homem"), ("preso2", "e7"), ("preso3", "e1")):
        lk = copy.copy(L[base])
        lk.shirt = lk.sleeve = lk.pants = 0xF08C2E
        lk.dress = None
        L[n] = lk
    bp = copy.copy(L["beto"])
    bp.fx = dict(bp.fx, body=_faixa)
    L["beto_pres"] = bp
    return L


# --------------------------------------------------------------------------- small held things
def xicara(c, x, y):
    shape(c, rrect_path(x - 40, y - 70, 80, 70, 18), 0xFFFFFF, w=5)
    c.drawCircle(x + 48, y - 38, 18, stroke(INK, 9))
    c.drawCircle(x + 48, y - 38, 18, stroke(0xFFFFFF, 4))
    c.drawRect(skia.Rect.MakeLTRB(x - 32, y - 64, x + 32, y - 54), fill(0x6B3A1E))
    for k in (-1, 1):
        c.drawLine(x + k * 14, y - 86, x + k * 14 + 8, y - 130, stroke(0xBBBBBB, 6, 160))


def copo(c, x, y):
    shape(c, poly_path([(x - 36, y - 110), (x + 36, y - 110), (x + 28, y), (x - 28, y)]), 0xE7F5FF, w=5)
    c.drawPath(poly_path([(x - 32, y - 70), (x + 32, y - 70), (x + 27, y - 4), (x - 27, y - 4)]), fill(0x74C0FC))


def conta(c, x, y):
    shape(c, rrect_path(x - 60, y - 150, 120, 150, 6), 0xFFFFFF, w=4)
    text(c, "CONTA", x, y - 118, 24, 0xE2453C, name=FONT)
    for k in range(3):
        c.drawLine(x - 40, y - 90 + k * 24, x + 40, y - 90 + k * 24, stroke(0x9AA0AA, 5))
    text(c, "R$ 99", x, y - 12, 22, INK, name=FONT)


def vaso(c, x, y):
    shape(c, poly_path([(x - 40, y - 120), (x + 40, y - 120), (x + 55, y - 60), (x + 30, y), (x - 30, y),
                        (x - 55, y - 60)], smooth=True), 0x4DABF7, w=5)
    c.drawLine(x - 45, y - 70, x + 45, y - 70, stroke(0xFFFFFF, 6))
    for k, cc in ((-1, 0xFF6B6B), (0, 0xFFD43B), (1, 0xF783AC)):
        c.drawLine(x + k * 14, y - 120, x + k * 26, y - 190, stroke(0x2F9E44, 6))
        circle(c, x + k * 26, y - 196, 16, cc, w=4)


def distintivo(c, x, y):
    pth = skia.Path()
    for k in range(10):
        r = 56 if k % 2 == 0 else 26
        a = math.radians(-90 + k * 36)
        (pth.moveTo if k == 0 else pth.lineTo)(x + math.cos(a) * r, y - 60 + math.sin(a) * r)
    pth.close()
    shape(c, pth, 0xF2C230, w=5)
    circle(c, x, y - 60, 16, 0xFFE066, w=3)


def saco(c, x, y):
    """Money bag with a $ on it."""
    shape(c, ellipse_path(x, y - 70, 70, 70), 0xC9A96E, w=5)
    shape(c, rrect_path(x - 24, y - 160, 48, 30, 10), 0xC9A96E, w=4)
    text(c, "$", x, y - 44, 70, 0x2F7D32, name=FONT)


# --------------------------------------------------------------------------- props
def banco(c, x, y, s=1.0):
    """The bank: columns, a big BANCO sign, steps."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, poly_path([(-460, -760), (0, -980), (460, -760)]), 0xE9ECEF, w=8)
    shape(c, rrect_path(-440, -760, 880, 120, 8), 0xDEE2E6, w=7)
    text(c, "BANCO", 0, -672, 90, 0x2F5DA8, name=FONT)
    for px in (-360, -180, 140, 320):
        shape(c, rrect_path(px, -640, 60, 560, 8), 0xF8F9FA, w=6)
    shape(c, rrect_path(-90, -420, 180, 340, 10), 0x495057, w=6)
    text(c, "$", 0, -230, 120, 0xFFD43B, name=FONT)
    for k in range(3):
        shape(c, rrect_path(-480 - k * 30, -80 + k * 28, 960 + k * 60, 30, 6), 0xCED4DA, w=5)
    c.restore()


def bolha_f(looks):
    """Dream bubble factory: kind 0 thief, 1 bank, 2 bill, 3 vase, 4 escape, 5 president (a=fade in)."""
    def mini(c, n, x, y, s, **pose):
        ch.draw(c, looks[n], dict(ch.POSE, x=x, y=y, s=s, **pose), 0.0)

    def fn(c, x, y, s=1.0, a=0.0, kind=0, flip=1):
        if a <= 0.02:
            return
        c.saveLayerAlpha(None, int(255 * min(1.0, a)))
        c.save()
        c.translate(x, y)
        c.scale(s * flip, s)
        S3.thought(c, 0, 0, 1.0, 1.0)
        c.scale(flip, 1)
        c.save()
        c.clipPath(_cloud(), doAntiAlias=True)
        k = int(round(kind))
        if k == 0:                                                         # a masked thief with a bag
            mini(c, "ladrao", -40, 230, 0.5, expr="smug", armR=60, elbR=90, hold=saco)
            text(c, "CRIME!", 0, -110, 50, 0xE2453C, name=FONT)
        elif k == 1:                                                       # Beto robbing the bank
            banco(c, -90, 230, 0.3)
            mini(c, "beto", 130, 230, 0.46, expr="smug", armR=60, elbR=90, hold=saco)
            text(c, "AMANHÃ", 0, -120, 44, 0xE2453C, name=FONT)
        elif k == 2:
            mini(c, "preso1", -80, 230, 0.48, expr="worried")
            conta(c, 110, 140)
            c.drawLine(40, 0, 180, 150, stroke(0xE2453C, 12))
            c.drawLine(180, 0, 40, 150, stroke(0xE2453C, 12))
        elif k == 3:
            mini(c, "preso2", -70, 230, 0.48, expr="shock")
            for j in range(4):                                             # vase shards flying
                shape(c, poly_path([(110 + j * 26, 120 - j * 30), (140 + j * 26, 110 - j * 34),
                                    (126 + j * 26, 150 - j * 28)]), 0x4DABF7, w=4)
            text(c, "CRASH!", 60, -110, 46, 0xE2453C, name=FONT)
        elif k == 4:                                                       # night, a hole in the wall, Beto running
            S._vgrad(c, -300, -200, 300, 260, 0x0B1030, 0x2A3466)
            circle(c, 160, -120, 34, 0xF4F1DE, w=0)
            for j in range(8):
                shape(c, rrect_path(-260 + (j % 3) * 70, 40 + (j // 3) * 40, 64, 34, 4), 0x6E7484, w=3)
            mini(c, "beto", 80, 230, 0.48, expr="shock", lean=12, armL=150, armR=-30, legL=30, legR=-30)
            text(c, "HOJE!", -60, -110, 46, 0xFFD43B, name=FONT)
        else:                                                              # Beto, president
            S._vgrad(c, -300, -200, 300, 260, 0xFFF3BF, 0xFFD8A8)
            mini(c, "beto_pres", 0, 235, 0.5, expr="happy", armL=150, armR=150)
            text(c, "PRESIDENTE", 0, -110, 44, 0x2F9E44, name=FONT)
        c.restore()
        c.restore()
        c.restore()
    return fn


def _cloud():
    b = skia.OpBuilder()
    for dx, dy, r in ((-150, 40, 120), (0, -20, 160), (150, 40, 120), (60, 120, 120), (-80, 120, 120)):
        q = skia.Path()
        q.addCircle(dx, dy, r - 8)
        b.add(q, skia.PathOp.kUnion_PathOp)
    return b.resolve()


def porta(c, x, y, s=1.0, kick=0.0):
    """Front door in its frame; kick 0..1 knocks it flat into the room."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-200, -760, 400, 760, 8), 0x3A2A1A, w=8)            # dark doorway
    c.drawRect(skia.Rect.MakeLTRB(-180, -740, 180, 0), fill(0x87CEEB))
    if kick < 0.99:
        c.save()
        c.translate(-180, 0)
        c.skew(0, -0.15 * kick)
        c.scale(1 - 0.8 * kick, 1)
        shape(c, rrect_path(0, -740, 360, 740, 8), 0xA0522D, w=7, k=0.1)
        for py in (-650, -320):
            c.drawRect(skia.Rect.MakeXYWH(50, py, 260, 240), stroke(0x6B3A1E, 6))
        circle(c, 320, -370, 18, 0xFFD43B, w=4)
        c.restore()
    else:
        shape(c, poly_path([(-300, 20), (360, 20), (260, -60), (-220, -60)]), 0xA0522D, w=7)
    c.restore()


def parede(c, x, y, s=1.0, fall=0.0):
    """A section of the cell wall; fall 0..1: a crack, then the bricks tumble and night shows through."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    W, H = 640, 1300
    if fall > 0.3:
        S._vgrad(c, -W / 2, -H, W / 2, 0, 0x0B1030, 0x2A3466)
        circle(c, 160, -1000, 50, 0xF4F1DE, w=0)
        rr = random.Random(4)
        for _ in range(25):
            c.drawCircle(rr.uniform(-W / 2, W / 2), rr.uniform(-H, -400), 4, fill(0xFFFFFF, 200))
    u = max(0.0, (fall - 0.3) / 0.7)
    rr = random.Random(8)
    for row in range(int(H / 70)):
        off = 0 if row % 2 else 50
        for col in range(-1, int(W / 100) + 1):
            bx, by = -W / 2 + col * 100 + off, -H + row * 70
            if bx > W / 2 or bx + 96 < -W / 2:
                continue
            dx, dy, rot = rr.uniform(-160, 160), rr.uniform(200, 700), rr.uniform(-90, 90)
            c.save()
            c.translate(bx + 48 + dx * u, by + 32 + min(dy * u + 400 * u * u, H - by - 40))
            c.rotate(rot * u)
            shape(c, rrect_path(-48, -32, 96, 64, 6), 0x6E7484, w=4)
            c.restore()
    if 0.05 < fall <= 0.3:
        c.drawPath(poly_path([(0, -H), (-40, -900), (30, -700), (-30, -450), (20, -200)]), stroke(INK, 10))
    c.restore()


def cachorro(c, x, y, s=1.0, wag=0.0, flip=1):
    S2.dog(c, x, y, "stand", s, face="angry", flip=flip, wag=wag)


def zzz(c, x, y, s=1.0, ph=0.0, a=1.0):
    if a <= 0.02:
        return
    for k in range(3):
        u = (ph * 0.8 + k / 3) % 1.0
        text(c, "Z", x + 60 * u * s + k * 20 * s, y - 220 * u * s, (40 + 30 * k) * s, 0x5F3DC4, name=FONT)
