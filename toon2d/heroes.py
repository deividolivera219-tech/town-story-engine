"""Library for 'Os Vingadores': the four parody heroes and Doutor Destino (costume hooks on character.Look),
their props (shield, market mallet, dumbbell, wooden plank, the power machine), screen overlays, extra effects
(beam, zap, power wave, drain) and the new sets: heroes' HQ, Destino's lair and the city under the machine.

Pose key used by the costumes: power (0..1): how "on" a hero's power is (glows, the armor light, the hammer sparks).
"""
import math
import random

import skia

from . import character as ch
from . import engine as E
from . import scenes as S
from . import scenes3 as s3
from .scenes import FLOOR, X0, X1, _rect, _vgrad, _cloud
from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, fill, stroke, shade, col, circle, capsule, text, font
from .library import looks as _base_looks

G = FLOOR


def _glow(c, x, y, r, color, a):
    if a <= 0:
        return
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(color, int(a)), col(color, 0)]))
    c.drawCircle(x, y, r, g)


def _star5(c, x, y, r, color, w=4):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    shape(c, poly_path(pts), color, w=w, k=0.05)


# =========================================================================== costumes (Look.fx hooks)
# hooks: back/body (c, look, p, dims, top, hip_y)   head (c, look, p, x, y, R)   dims = tw_top, tw_bot, arm_w, th, leg_w
def _belt(c, dims, hip_y, color, buckle):
    tw_top, tw_bot = dims[0], dims[1]
    shape(c, rrect_path(-tw_bot / 2 - 2, hip_y - 28, tw_bot + 4, 30, 8), color, w=5, k=0.08)
    shape(c, rrect_path(-22, hip_y - 32, 44, 38, 8), buckle, w=5, k=0.12)


def capitao_body(c, look, p, dims, top, hip_y):
    if p["back"]:
        return
    tw_top, th = dims[0], dims[3]
    cy = top + th * 0.38
    shape(c, poly_path([(0, cy - 56), (62, cy), (0, cy + 56), (-62, cy)]), 0xF6D33C, w=5, k=0.08)   # yellow diamond
    circle(c, 0, cy, 34, 0x1F5FBF, w=5, k=0.08)
    _star5(c, 0, cy, 22, 0xFFFFFF, w=3)
    _belt(c, dims, hip_y, 0xF6D33C, 0x1F5FBF)


def capitao_head(c, look, p, x, y, R):        # blue domino mask band (eyes stay visible)
    if p.get("nomask"):
        return
    pth = skia.Path()
    pth.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - R * 0.82, y - 40, x + R * 0.82, y + 18), 26, 26))
    for s in (-1, 1):
        pth.addOval(skia.Rect.MakeLTRB(x + s * 38 - 30, y - 34, x + s * 38 + 30, y + 14))
    pth.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(pth, fill(0x1F5FBF, 235))


def ferro_body(c, look, p, dims, top, hip_y):
    if p["back"]:
        return
    tw_top, tw_bot, arm_w, th = dims[:4]
    shape(c, rrect_path(-tw_top * 0.38, top + 18, 48, 40, 6), 0x9AA3AD, w=4, k=0.1)      # patch plates
    shape(c, rrect_path(tw_top * 0.12, top + th * 0.6, 44, 36, 6), 0x7C8B5A, w=4, k=0.1)
    for (rx, ry) in ((-tw_top * 0.38 + 8, top + 26), (-tw_top * 0.38 + 40, top + 26),
                     (-tw_top * 0.38 + 8, top + 50), (-tw_top * 0.38 + 40, top + 50)):
        c.drawCircle(rx, ry, 3.5, fill(INK))
    for (sx, sy, r) in ((tw_top * 0.3, top + 30, 9), (-tw_bot * 0.25, top + th * 0.7, 12), (8, top + th * 0.85, 7)):
        c.drawCircle(sx, sy, r, fill(0x7A3A12, 170))                                   # rust spots
    pw = p.get("power", 1.0)
    cy = top + th * 0.4
    _glow(c, 0, cy, 90, 0x8FE8FF, 190 * pw)
    circle(c, 0, cy, 32, 0x5A6068, w=5, k=0.1)
    circle(c, 0, cy, 20, 0xDFFAFF if pw > 0.2 else 0x2E3338, w=3, k=0.05)
    _belt(c, dims, hip_y, 0x5A6068, 0xB0602E)


def ferro_head(c, look, p, x, y, R):        # an old bucket as a helmet, antenna with a bulb
    bk = poly_path([(x - R * 0.78, y - R * 1.28), (x + R * 0.78, y - R * 1.28), (x + R * 1.02, y - R * 0.42),
                    (x - R * 1.02, y - R * 0.42)])
    shape(c, bk, 0x9AA3AD, w=6, k=0.15)
    for k in (0.65, 0.95):
        yy = y - R * 1.28 + (R * 0.86) * k
        c.drawLine(x - R * (0.78 + 0.24 * k), yy, x + R * (0.78 + 0.24 * k), yy, stroke(0x6E777F, 5))
    c.drawCircle(x + R * 0.4, y - R * 0.95, 11, fill(0x7A3A12, 170))
    c.drawCircle(x - R * 0.5, y - R * 0.7, 8, fill(0x7A3A12, 150))
    handle = skia.Path()
    handle.moveTo(x - R * 0.95, y - R * 0.55)
    handle.cubicTo(x - R * 1.5, y - R * 0.2, x - R * 1.4, y + R * 0.5, x - R * 1.0, y + R * 0.4)
    c.drawPath(handle, stroke(0x6E777F, 7))
    c.drawLine(x + R * 0.3, y - R * 1.28, x + R * 0.45, y - R * 1.7, stroke(INK, 5))
    pw = p.get("power", 1.0)
    _glow(c, x + R * 0.45, y - R * 1.75, 40, 0xFF5A4A, 200 * pw)
    circle(c, x + R * 0.45, y - R * 1.75, 12, 0xFF5A4A if pw > 0.2 else 0x6E3A3A, w=4)


def thor_back(c, look, p, dims, top, hip_y):    # red cape from the shoulders
    tw_top = dims[0]
    wave_ = math.sin(p.get("cape", 0.0)) * 30
    cp = skia.Path()
    cp.moveTo(-tw_top / 2 + 6, top + 10)
    cp.lineTo(tw_top / 2 - 6, top + 10)
    cp.cubicTo(tw_top / 2 + 40, hip_y, tw_top / 2 + 60 + wave_, hip_y + 60, tw_top / 2 + 70 + wave_, hip_y + 110)
    cp.lineTo(-tw_top / 2 - 70 + wave_ * 0.5, hip_y + 120)
    cp.cubicTo(-tw_top / 2 - 60, hip_y + 60, -tw_top / 2 - 40, hip_y, -tw_top / 2 + 6, top + 10)
    shape(c, cp, 0xD63A3A, w=6, k=0.15)


def thor_body(c, look, p, dims, top, hip_y):
    if p["back"]:
        return
    tw_top, th = dims[0], dims[3]
    for (dx, dy) in ((-0.22, 0.28), (0.22, 0.28), (-0.22, 0.62), (0.22, 0.62)):    # plastic discs
        circle(c, tw_top * dx, top + th * dy, 20, 0xC9CED6, w=4, k=0.12)
    _belt(c, dims, hip_y, 0x7A4A2A, 0xE8C15A)


def thor_head(c, look, p, x, y, R):
    bd = skia.Path()                                                       # blond beard
    bd.moveTo(x - R * 0.88, y + R * 0.15)
    bd.cubicTo(x - R * 0.8, y + R * 1.15, x + R * 0.8, y + R * 1.15, x + R * 0.88, y + R * 0.15)
    bd.cubicTo(x + R * 0.6, y + R * 0.75, x - R * 0.6, y + R * 0.75, x - R * 0.88, y + R * 0.15)
    shape(c, bd, look.hair, w=5, k=0.1)
    dome = skia.Path()                                                     # toy helmet with little wings
    dome.addArc(skia.Rect.MakeLTRB(x - R * 0.85, y - R * 1.35, x + R * 0.85, y - R * 0.15), 180, 180)
    dome.close()
    shape(c, dome, 0xB7BEC8, w=6, k=0.12)
    for s in (-1, 1):
        wg = poly_path([(x + s * R * 0.8, y - R * 0.85), (x + s * R * 1.45, y - R * 1.45),
                        (x + s * R * 1.25, y - R * 1.05), (x + s * R * 1.5, y - R * 1.1), (x + s * R * 0.9, y - R * 0.6)])
        shape(c, wg, 0xFFFFFF, w=5, k=0.06)


def hulk_body(c, look, p, dims, top, hip_y):    # black tank top straps over green shoulders
    if p["back"]:
        return
    tw_top = dims[0]
    for s in (-1, 1):
        shape(c, rrect_path(s * tw_top * 0.32 - 16, top - 2, 32, 46, 10), 0x222222, w=4, k=0.05)
    text(c, "NO PAIN", 0, top + dims[3] * 0.5, 24, 0xF2C94C, name="Montserrat-900.ttf")


def hulk_head(c, look, p, x, y, R):            # red sweatband
    shape(c, rrect_path(x - R * 1.0, y - R * 0.62, R * 2.0, 34, 14), 0xE2453C, w=5, k=0.1)
    for s in (0, 1):
        c.drawLine(x - R * 0.95 + s * 0, y - R * 0.62 + 10 + s * 12, x + R * 0.95, y - R * 0.62 + 10 + s * 12,
                   stroke(0xFFFFFF, 3, 120))


def destino_back(c, look, p, dims, top, hip_y):    # long dark green cape to the floor
    tw_top = dims[0]
    wave_ = math.sin(p.get("cape", 0.0)) * 26
    cp = skia.Path()
    cp.moveTo(-tw_top / 2 - 10, top + 4)
    cp.lineTo(tw_top / 2 + 10, top + 4)
    cp.cubicTo(tw_top / 2 + 70, hip_y, tw_top / 2 + 110 + wave_, -40, tw_top / 2 + 120 + wave_, 0)
    cp.lineTo(-tw_top / 2 - 120 + wave_ * 0.4, 0)
    cp.cubicTo(-tw_top / 2 - 110, -40, -tw_top / 2 - 70, hip_y, -tw_top / 2 - 10, top + 4)
    shape(c, cp, 0x1E4D2B, w=6, k=0.18)


def destino_body(c, look, p, dims, top, hip_y):
    if p["back"]:
        return
    tw_top, tw_bot, arm_w, th = dims[:4]
    shape(c, rrect_path(-tw_top * 0.36, top + 8, tw_top * 0.72, th * 0.42, 18), 0x8A929C, w=5, k=0.15)   # chest plate
    for s in (-1, 1):
        shape(c, ellipse_path(s * tw_top * 0.45, top + 12, 40, 26), 0x8A929C, w=5, k=0.15)              # pauldrons
    _belt(c, dims, hip_y, 0x2B2F33, 0xC9A227)
    shape(c, poly_path([(-tw_bot * 0.3, hip_y - 4), (tw_bot * 0.3, hip_y - 4), (0, hip_y + 90)]), 0x2F6B3A, w=5)


def destino_head(c, look, p, x, y, R):        # iron mask with glowing slits + hood around it
    hood = skia.Path()
    hood.moveTo(x - R * 1.2, y + R * 0.9)
    hood.cubicTo(x - R * 1.45, y - R * 0.6, x - R * 0.7, y - R * 1.45, x, y - R * 1.45)
    hood.cubicTo(x + R * 0.7, y - R * 1.45, x + R * 1.45, y - R * 0.6, x + R * 1.2, y + R * 0.9)
    hood.cubicTo(x + R * 0.9, y + R * 0.2, x + R * 0.95, y - R * 0.9, x, y - R * 1.0)
    hood.cubicTo(x - R * 0.95, y - R * 0.9, x - R * 0.9, y + R * 0.2, x - R * 1.2, y + R * 0.9)
    mask = skia.Path()
    mask.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - R * 0.88, y - R * 0.95, x + R * 0.88, y + R * 0.98),
                                        R * 0.55, R * 0.55))
    shape(c, mask, 0x9AA3AD, w=6, k=0.2)
    c.drawLine(x, y - R * 0.9, x, y - R * 0.45, stroke(0x6E777F, 5))
    ang = p.get("glare", 1.0)
    for s in (-1, 1):                                           # angry eye slits
        sl = poly_path([(x + s * 18, y - 22 + 10 * ang), (x + s * 72, y - 34), (x + s * 70, y - 12), (x + s * 20, y - 2)])
        c.drawPath(sl, fill(0x101410))
        _glow(c, x + s * 45, y - 18, 46, 0x7CFF6B, 40 + 190 * ang)
        c.drawCircle(x + s * 45, y - 18, 7, fill(0xD8FFD0, int(60 + 195 * ang)))
    talk = p.get("talk", 0.0)                                   # mouth grille opens when he speaks
    gh = 10 + 18 * talk
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 40, y + 46 - gh / 2, x + 40, y + 46 + gh / 2), 6, 6),
                fill(0x101410))
    _glow(c, x, y + 46, 50, 0x7CFF6B, 120 * talk)
    for k in range(5):
        xx = x - 32 + k * 16
        c.drawLine(xx, y + 46 - gh / 2, xx, y + 46 + gh / 2, stroke(0x6E777F, 4))
    shape(c, hood, 0x1E4D2B, w=6, k=0.18)


def looks():
    L = _base_looks()
    L.update(
        capitao=ch.Look(skin="tan", shirt=0x2FA84F, pants=0x1F5FBF, shoes=0xF6D33C, hair=0x3A2414, hair_style="short",
                        fx=dict(body=capitao_body, head=capitao_head)),
        ferro=ch.Look(skin="light", shirt=0xB0602E, sleeve=0x9AA3AD, pants=0x6E737A, shoes=0x4A4E54, hair=0x6B4A3A,
                      hair_style="none", extras=("mustache",), fx=dict(body=ferro_body, head=ferro_head)),
        thor=ch.Look(skin="light", shirt=0x6E7B8B, pants=0x3A3F4B, shoes=0x7A4A2A, hair=0xE8C15A, hair_style="long",
                     eyes=0x2E6FB0, fx=dict(back=thor_back, body=thor_body, head=thor_head)),
        hulk=ch.Look(skin=0x7BC043, shirt=0x222222, sleeve=0x7BC043, pants=0x6A3FA0, shoes=0xF2F2F2, hair=0x1E1A1A,
                     hair_style="short", fx=dict(body=hulk_body, head=hulk_head)),
        destino=ch.Look(skin=0x9AA3AD, shirt=0x2F6B3A, sleeve=0x5A6068, pants=0x2B2F33, shoes=0x2B2F33,
                        hair=0x1E4D2B, hair_style="none", height=1.12, width=1.1,
                        fx=dict(back=destino_back, body=destino_body, head=destino_head)),
    )
    return L


HEROES = ["capitao", "ferro", "thor", "hulk"]


# =========================================================================== held props (fn(c, hand_x, hand_y))
def shield(c, x, y, s=1.0):
    for r, colr in ((88, 0x2FA84F), (66, 0xF6D33C), (44, 0x1F5FBF)):
        circle(c, x, y, r * s, colr, w=6, k=0.12)
    _star5(c, x, y, 30 * s, 0xFFFFFF, w=4)


def hold_shield(c, x, y):
    shield(c, x + 30, y, 0.9)


def mallet(c, x, y, sparks=0.0, rot=-20):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    shape(c, rrect_path(-9, -150, 18, 170, 8), 0xC08A55, w=5)                  # handle
    shape(c, rrect_path(-70, -205, 140, 70, 14), 0xA8743F, w=6, k=0.15)         # wooden head
    shape(c, rrect_path(30, -180, 70, 34, 6), 0xFFF3D6, w=4, k=0.02)            # price tag
    text(c, "R$9,99", 65, -156, 20, 0xE2453C, name="Montserrat-900.ttf")
    c.restore()
    if sparks > 0:
        r = random.Random(int(sparks * 50))
        for _ in range(5):
            a = r.uniform(0, 6.28)
            d = r.uniform(60, 150)
            px, py = x + math.cos(a) * d, y - 170 + math.sin(a) * d
            c.drawLine(px, py, px + r.uniform(-30, 30), py + r.uniform(-30, 30), stroke(0x9FD8FF, 6, int(230 * sparks)))


def hold_mallet(c, x, y):
    mallet(c, x, y)


def hold_mallet_zap(c, x, y):
    mallet(c, x, y, sparks=1.0)


def hold_mallet_down(c, x, y):
    mallet(c, x, y, rot=110)


def hold_dumbbell(c, x, y):
    S.dumbbell(c, x, y, 1.1, 0xE2453C)


def plank(c, x, y, rot=-30, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    pth = poly_path([(-16, 40), (18, 40), (22, -210), (8, -228), (-6, -214), (-20, -222)])
    shape(c, pth, 0xC69C6D, w=6, k=0.12)
    for k in range(3):
        c.drawLine(-6 + k * 7, 20, -4 + k * 7, -190, stroke(0x8E6A44, 3))
    c.drawCircle(4, -90, 6, fill(0x8E6A44))
    c.restore()


def hold_plank(c, x, y):
    plank(c, x, y)


def hold_plank_up(c, x, y):
    plank(c, x, y, rot=10)


def hold_plank_swing(c, x, y):
    plank(c, x, y, rot=95)


# =========================================================================== world props
def machine(c, x, y, s=1.0, on=1.0, broken=0.0, open_=0.0, clock=0.0):
    """Destino's power machine: base, glowing core tube, dish on top, side panel that opens (the exposed mechanism)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if on > 0:
        _glow(c, 0, -560, 520, 0x7CFF6B, 120 * on)
    shape(c, rrect_path(-330, -260, 660, 260, 30), 0x4A4F57, w=7, k=0.15)             # base
    for k in range(5):
        c.drawCircle(-260 + k * 130, -40, 10, fill(0x2B2F33))
    shape(c, rrect_path(-260, -330, 520, 80, 20), 0x5A6068, w=6, k=0.12)
    tube = rrect_path(-120, -900, 240, 580, 110)                                     # glass core
    shape(c, tube, 0x2E3B33, w=7, k=0.05)
    if on > 0:
        r = random.Random(int(clock * 12))
        c.save()
        c.clipPath(tube, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(-120, -900, 120, -320), fill(0x7CFF6B, int(150 * on)))
        for _ in range(6):
            bx, by = r.uniform(-90, 90), r.uniform(-880, -340)
            c.drawCircle(bx, by, r.uniform(8, 22), fill(0xD8FFD0, int(200 * on)))
        c.restore()
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-90, -880, -50, -360), 20, 20), fill(0xFFFFFF, 60))
    shape(c, rrect_path(-150, -940, 300, 60, 20), 0x5A6068, w=6, k=0.12)
    c.drawLine(0, -940, 0, -1060, stroke(INK, 10))                                     # dish
    dish = skia.Path()
    dish.addArc(skia.Rect.MakeLTRB(-200, -1260, 200, -1000), 0, 180)
    dish.close()
    shape(c, dish, 0x8A929C, w=7, k=0.15)
    circle(c, 0, -1120, 26, 0x7CFF6B if on > 0.3 else 0x3A4A3A, w=5)
    for s_ in (-1, 1):                                                                  # side pipes
        p = skia.Path()
        p.moveTo(s_ * 330, -160)
        p.cubicTo(s_ * 460, -160, s_ * 460, -620, s_ * 120, -700)
        c.drawPath(p, stroke(INK, 34))
        c.drawPath(p, stroke(0x6E777F, 22))
    # side panel: closed lid / exposed mechanism with a big red part
    px, py = 150, -230
    if open_ > 0.01:
        shape(c, rrect_path(px, py, 150, 150, 10), 0x1E2226, w=6, k=0.02)
        for k in range(3):
            capsule(c, px + 20, py + 30 + k * 40, px + 130, py + 30 + k * 40 + 10, 12, (0xE2453C, 0xF2C94C, 0x3C8FE2)[k])
        circle(c, px + 75, py + 75, 26, 0xE2453C, w=5)
        if on > 0:
            _glow(c, px + 75, py + 75, 70, 0xFF6B6B, 160 * on)
    lid_w = 150 * (1 - open_)
    if lid_w > 2:
        shape(c, rrect_path(px, py, lid_w, 150, 10), 0x7A8089, w=6, k=0.15)
        text(c, "PERIGO", px + lid_w / 2, py + 86, 28 * (lid_w / 150) + 1, 0xF2C94C, name="Montserrat-900.ttf")
    if broken > 0:
        r = random.Random(int(clock * 15))
        for _ in range(6):
            sx, sy = px + 75 + r.uniform(-60, 60), py + 75 + r.uniform(-60, 60)
            c.drawLine(sx, sy, sx + r.uniform(-90, 90), sy + r.uniform(-90, 90), stroke(0xFFF3A8, 7, int(230 * broken)))
        for k in range(3):                                                             # smoke puffs
            u = (clock * 0.6 + k / 3) % 1
            c.drawCircle(-40 + k * 60, -1000 - u * 400, 40 + u * 60, fill(0x5A5A5A, int(140 * (1 - u) * broken)))
    c.restore()


def judges_table(c, x, y, s=1.0):
    shape(c, rrect_path(x - 330 * s, y - 210 * s, 660 * s, 60 * s, 14), 0xEDEDED, w=6, k=0.1)
    shape(c, rrect_path(x - 310 * s, y - 160 * s, 620 * s, 160 * s, 10), 0x2E3A59, w=6, k=0.12)
    text(c, "BANCA AVALIADORA", x, y - 62 * s, 40 * s, 0xF2C94C, name="Montserrat-900.ttf")


def poster(c, x, y, s=1.0):               # heroes' poster on Lucas's wall
    shape(c, rrect_path(x - 170 * s, y - 230 * s, 340 * s, 460 * s, 10), 0x2E3A59, w=6, k=0.1)
    text(c, "VINGADORES", x, y - 160 * s, 44 * s, 0xF2C94C, name="Montserrat-900.ttf")
    for k, colr in enumerate((0x2FA84F, 0xB0602E, 0xD63A3A, 0x7BC043)):
        cx = x - 120 * s + k * 80 * s
        circle(c, cx, y + 10 * s, 34 * s, colr, w=4)
        capsule(c, cx, y + 50 * s, cx, y + 150 * s, 50 * s, colr, ink_w=4)
    _star5(c, x, y - 90 * s, 26 * s, 0xFFFFFF, w=3)


def paper(c, x, y, rot=-10):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    shape(c, rrect_path(-60, -150, 120, 160, 6), 0xFFFFFF, w=5, k=0.04)
    for k in range(5):
        c.drawLine(-40, -120 + k * 26, 40 - (k % 2) * 25, -120 + k * 26, stroke(0x9AA3AD, 5))
    c.restore()


def hold_paper(c, x, y):
    paper(c, x, y)


def hold_paper_flip(c, x, y):       # upside down: the judges can't read
    paper(c, x, y - 140, rot=180)


def chinela(c, x, y, rot=-30):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    shape(c, rrect_path(-34, -190, 68, 200, 34), 0x3C8FE2, w=6, k=0.12)
    shape(c, rrect_path(-26, -182, 52, 184, 26), 0xF2F2F2, w=3, k=0.05)
    p = skia.Path()
    p.moveTo(-26, -120)
    p.quadTo(0, -170, 26, -120)
    c.drawPath(p, stroke(0x3C8FE2, 12))
    c.restore()


def hold_chinela(c, x, y):
    chinela(c, x, y)


def pile_of_logs(c, x, y):
    for k, (dx, dy, rot) in enumerate(((-60, 0, -8), (40, -10, 12), (-10, -40, 3))):
        plank(c, x + dx, y + dy, rot=rot + 90, s=1.0)


# =========================================================================== screen overlays (u = seconds since start)
def battery(c, x, y, pct, u, k=1.0):
    blink = (int(u * 4) % 2 == 0)
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    s3._panel(c, -190, -80, 380, 160, 30, 0x221A20, a=220, ink=False)
    shape(c, rrect_path(-150, -45, 250, 90, 16), 0x221A20, w=8, k=0)
    shape(c, rrect_path(100, -20, 22, 40, 6), 0xFFFFFF, w=0, k=0)
    if blink:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-140, -35, -140 + 230 * pct / 100, 35), 10, 10),
                    fill(0xE2453C))
    s3._ltext(c, "%d%%" % pct, -25, 22, 64, 0xFFFFFF)
    c.restore()


def stamp(c, txt, u, x=540, y=820, color=0xE2453C, rot=-12):
    k = max(1.0, 3.0 - u * 12)
    a = min(255, int(u * 2000))
    f = font(150, "Montserrat-900.ttf")
    w = f.measureText(txt)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 - 40, -150, w / 2 + 40, 50), 24, 24),
                stroke(color, 18, a))
    c.drawString(txt, -w / 2, 0, f, fill(color, a))
    c.restore()


def hero_card(c, name, u, color, y=1250):
    """Name plate that slides in from the side: 'CAPITÃO BRASIL'."""
    k = min(1.0, u / 0.25)
    x = 540 + (1 - k) ** 2 * -900
    f = font(78, "Montserrat-900.ttf")
    w = f.measureText(name)
    c.save()
    c.translate(x, y)
    c.rotate(-3)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 - 40, -80, w / 2 + 40, 30), 22, 22), fill(color))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 - 40, -80, w / 2 + 40, 30), 22, 22),
                stroke(0x221A20, 9))
    c.drawString(name, -w / 2 + 4, 4, f, fill(0x000000, 100))
    c.drawString(name, -w / 2, 0, f, fill(0xFFFFFF))
    c.restore()


def dark_tint(c, a=110, color=0x1E3A2A):
    c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(color, a))


# =========================================================================== effects
def fx_beam(c, u, x, y, x2=0, y2=0, s=1.0, color=0x9FD8FF):
    a = int(255 * min(1, u * 6) * min(1, (1 - u) * 4))
    for w, aa in ((60 * s, 0.25), (30 * s, 0.6), (12 * s, 1.0)):
        c.drawLine(x, y, x2, y2, stroke(color if aa < 1 else 0xFFFFFF, w, int(a * aa)))


def fx_zap(c, u, x, y, s=1.0, n=5, seed=1, color=0xBFE8FF):
    r = random.Random(seed + int(u * 20))
    a = int(255 * min(1, (1 - u) * 3))
    for _ in range(n):
        pts = [(x, y)]
        ang = r.uniform(0, 6.28)
        for k in range(5):
            px, py = pts[-1]
            pts.append((px + math.cos(ang) * 50 * s + r.uniform(-25, 25) * s,
                        py + math.sin(ang) * 50 * s + r.uniform(-25, 25) * s))
        pth = poly_path(pts, close=False)
        c.drawPath(pth, stroke(color, 14 * s, a // 3))
        c.drawPath(pth, stroke(0xFFFFFF, 5 * s, a))


def fx_wave(c, u, x, y, s=1.0, color=0x7CFF6B):
    for k in range(3):
        v = u * 1.4 - k * 0.2
        if 0 < v < 1:
            c.drawCircle(x, y, 80 + v * 1500 * s, stroke(color, 40 * (1 - v) + 4, int(220 * (1 - v))))


def fx_drain(c, u, x, y, x2=0, y2=0, s=1.0, n=14, seed=2, color=0x7CFF6B):
    """Glowing bits pulled out of someone (x, y) toward the machine (x2, y2)."""
    r = random.Random(seed)
    for _ in range(n):
        d, sp = r.uniform(0, 0.6), r.uniform(0.6, 1.0)
        v = (u - d) / (1 - d) * sp if u > d else -1
        if not 0 < v < 1:
            continue
        ox, oy = r.uniform(-90, 90) * s, r.uniform(-200, 60) * s
        px, py = x + ox + (x2 - x - ox) * v * v, y + oy + (y2 - y - oy) * v * v
        _glow(c, px, py, 30 * s, color, 200 * (1 - v))
        c.drawCircle(px, py, 7 * s, fill(0xFFFFFF, int(230 * (1 - v))))


def fx_fire(c, u, x, y, s=1.0, seed=3):
    r = random.Random(seed)
    for k in range(9):
        ph = (u * 3 + r.random()) % 1
        fx_, fy = x + r.uniform(-30, 30) * s, y - ph * 130 * s
        rr = (34 - 26 * ph) * s
        c.drawCircle(fx_, fy, rr, fill(0xFF8A2A if ph < 0.5 else 0xFFD43B, int(230 * (1 - ph))))


def fx_smoke(c, u, x, y, s=1.0, seed=4):
    r = random.Random(seed)
    for k in range(8):
        ph = (u * 1.5 + r.random()) % 1
        c.drawCircle(x + r.uniform(-200, 200) * s, y - ph * 500 * s, (50 + 80 * ph) * s,
                     fill(0x3A3A40, int(150 * (1 - ph) * min(1, u * 5))))


E.FX.update(beam=fx_beam, zap=fx_zap, wave=fx_wave, drain=fx_drain, fire=fx_fire, smoke=fx_smoke)


# =========================================================================== sets
def hq(c):
    """Heroes' headquarters: steel hall, the big V emblem, screens, a striped floor."""
    _vgrad(c, X0, -800, X1, G, 0x2E3A59, 0x4B5D85)
    for k in range(-4, 14):                                     # wall panels
        x = k * 180
        c.drawLine(x, -800, x, G, stroke(0x24304A, 6))
    for yy in (200, 640, 1080):
        c.drawLine(X0, yy, X1, yy, stroke(0x24304A, 6))
    circle(c, 540, 470, 300, 0xF6D33C, w=10, k=0.1)            # emblem
    circle(c, 540, 470, 250, 0x2E3A59, w=8, k=0.1)
    text(c, "V", 540, 600, 360, 0xF6D33C, name="Montserrat-900.ttf", outline=12)
    for sx in (-400, 1220):                                     # screens
        shape(c, rrect_path(sx, 300, 380, 260, 16), 0x1A2133, w=8, k=0.05)
        for k in range(4):
            c.drawLine(sx + 30, 350 + k * 50, sx + 30 + (300 - k * 60), 350 + k * 50, stroke(0x5FD3F5, 10, 200))
    _vgrad(c, X0, G, X1, 2600, 0x5A6785, 0x3A4560)
    for k in range(-8, 16):
        c.drawLine(k * 130, G, k * 230 - 900, 2600, stroke(0x2E3A59, 4))
    for yy in (1560, 1700, 1900):
        c.drawLine(X0, yy, X1, yy, stroke(0x2E3A59, 4))
    c.drawLine(X0, G, X1, G, stroke(INK, 8))
    for x in range(-560, 1700, 240):                            # hazard stripe at the wall foot
        shape(c, poly_path([(x, G - 40), (x + 120, G - 40), (x + 80, G), (x - 40, G)]), 0xF6D33C, w=0, k=0)
    c.drawLine(X0, G - 40, X1, G - 40, stroke(INK, 6))


def lair(c):
    """Destino's lair: dark stone, green light, chains, pipes. The machine itself is a prop (it animates)."""
    _vgrad(c, X0, -800, X1, G, 0x0E1A14, 0x23362B)
    r = random.Random(7)
    for k in range(70):                                       # stone blocks
        x, y = r.uniform(X0, X1), r.uniform(-700, G - 60)
        shape(c, rrect_path(x, y, r.uniform(120, 220), r.uniform(70, 110), 14), shade(0x24352C, r.uniform(-0.1, 0.1)),
              w=4, k=0.05, ink=0x0A120D)
    for x in (-380, 1460):                                    # green torches
        _glow(c, x, 620, 260, 0x7CFF6B, 120)
        shape(c, rrect_path(x - 20, 640, 40, 140, 8), 0x3A3F44, w=5)
        for k in range(3):
            c.drawCircle(x + (k - 1) * 14, 600 - k * 20, 26 - k * 5, fill(0x7CFF6B, 220))
    for x in (60, 1020):                                      # chains
        for k in range(9):
            c.drawOval(skia.Rect.MakeXYWH(x - 14, -300 + k * 60, 28, 50), stroke(0x5A6068, 9))
    shape(c, rrect_path(-200, 140, 1480, 60, 20), 0x2B2F33, w=6, k=0.1)   # pipe across the ceiling
    _vgrad(c, X0, G, X1, 2600, 0x1E2A23, 0x101814)
    for k in range(-8, 16):
        c.drawLine(k * 160, G, k * 260 - 900, 2600, stroke(0x0A120D, 5))
    c.drawLine(X0, G, X1, G, stroke(INK, 8))


def city_dark(c):
    """The same city, under Destino's machine: dark green sky, storm clouds, the rainbow gone grey."""
    s3.city(c)
    c.drawRect(skia.Rect.MakeLTRB(X0 - 200, -800, X1 + 200, 2600), fill(0x1E3A2A, 150))
    r = random.Random(11)
    for k in range(9):
        x, y, s = r.uniform(X0, X1), r.uniform(-300, 500), r.uniform(1.2, 2.0)
        for dx, dy, rr in ((0, 0, 90), (80, -30, 110), (170, 0, 90), (80, 30, 100)):
            c.drawCircle(x + dx * s, y + dy * s, rr * s, fill(0x2A2F33, 230))
    for (x0, y0) in ((-200, 200), (1300, 120)):              # lightning
        pts = [(x0, y0), (x0 + 60, y0 + 160), (x0 + 10, y0 + 170), (x0 + 90, y0 + 380)]
        c.drawPath(poly_path(pts, close=False), stroke(0xB8FFB0, 12, 200))


S.SCENES.update(hq=hq, lair=lair, city_dark=city_dark)


def spider(c, x, y, s=1.0, wiggle=0.0, smug=1.0):
    """The radioactive spider: green glow, eight legs, a smug little face."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    _glow(c, 0, -30, 150, 0x7CFF6B, 150)
    for side in (-1, 1):
        for k in range(4):
            a = math.radians(-40 + k * 26 + 8 * math.sin(wiggle * 6.3 + k))
            x1, y1 = side * (40 + 50 * math.cos(a)), -30 + 50 * math.sin(a)
            c.drawPath(poly_path([(side * 30, -30), (x1, y1 - 30), (x1 + side * 26, y1 + 30)], close=False),
                       stroke(INK, 9))
    shape(c, ellipse_path(0, -40, 52, 44), 0x5FD35A, w=6, k=0.15)
    _star5(c, 0, -52, 14, 0xF6D33C, w=3)
    for dx in (-15, 15):
        c.drawCircle(dx, -26, 9, fill(0xFFFFFF))
        c.drawCircle(dx, -26 + 3 * smug, 4.5, fill(INK))
    c.drawLine(-14 - 6 * smug, -10 + 2 * smug, -20, -14, stroke(INK, 3))
    c.drawPath(poly_path([(-10, -8), (0, -4 - 4 * smug), (12, -10)], close=False), stroke(INK, 4))
    c.restore()


def hold_spider(c, x, y):
    spider(c, x, y + 30, s=0.55)


def city_ruin(c):
    """The city after Destino: almost night, smoke-black sky, broken towers."""
    city_dark(c)
    c.drawRect(skia.Rect.MakeLTRB(X0 - 200, -800, X1 + 200, 2600), fill(0x060B08, 170))
    r = random.Random(21)
    for k in range(7):                                        # broken towers
        x, w_, h = r.uniform(X0, X1), r.uniform(140, 260), r.uniform(500, 1100)
        top = G - h
        shape(c, poly_path([(x, G), (x, top + 60), (x + w_ * 0.4, top), (x + w_ * 0.6, top + 90), (x + w_, top + 30),
                            (x + w_, G)]), 0x101612, w=5, k=0.0, ink=0x050806)
        for j in range(int(h / 140)):
            if r.random() < 0.35:
                c.drawRect(skia.Rect.MakeXYWH(x + 30, G - 120 - j * 140, 40, 50), fill(0xFF8A3C, 150))
    for k in range(9):                                        # rubble
        x = r.uniform(X0, X1)
        shape(c, poly_path([(x - 120, G), (x - 40, G - r.uniform(40, 110)), (x + 60, G - r.uniform(30, 90)),
                            (x + 130, G)]), 0x262A26, w=4, k=0.1)


def invisible(c, x, y, s=1.0, k=1.0):
    """Someone invisible: just floating sunglasses and a cap, with a shimmer."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    _glow(c, 0, -330, 200, 0xBFE6FF, 70 * k)
    shape(c, rrect_path(-70, -520, 140, 60, 26), 0xE2453C, w=6, k=0.12)          # cap
    shape(c, rrect_path(-10, -472, 110, 22, 10), 0xC23A32, w=5)
    for dx in (-36, 36):                                                         # sunglasses
        shape(c, ellipse_path(dx, -420, 32, 22), 0x221A20, w=5)
    c.drawLine(-6, -422, 6, -422, stroke(INK, 6))
    c.restore()


def red_cross(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, rrect_path(-130, -130, 260, 260, 30), 0xFFFFFF, w=8, k=0.05)
    shape(c, poly_path([(-30, -95), (30, -95), (30, -30), (95, -30), (95, 30), (30, 30), (30, 95), (-30, 95),
                        (-30, 30), (-95, 30), (-95, -30), (-30, -30)]), 0xE2453C, w=6, k=0.1)
    c.restore()


S.SCENES.update(city_ruin=city_ruin)
