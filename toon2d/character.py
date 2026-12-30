"""Cut-out cartoon characters: separate parts (legs, torso, two-part arms, head, face, hair) on pivots.

Local coordinates: origin = between the feet on the ground, y down (so the head is at negative y).
A pose is a plain dict (see POSE); missing keys use the defaults.
"""
import math
import skia
from .gfx import (INK, LW, shape, capsule, circle, rrect_path, ellipse_path, poly_path, fill, stroke, shade, col,
                  grad)

SKIN = {"light": 0xF6C9A4, "tan": 0xE3A877, "brown": 0xB97A50, "dark": 0x7E4E31}

POSE = dict(x=0.0, y=0.0, s=1.0, lean=0.0, squash=1.0, jump=0.0, flip=1,
            armL=8.0, armR=8.0, elbL=10.0, elbR=10.0, legL=3.0, legR=3.0,
            tilt=0.0, turn=0.0, nod=0.0, lookx=0.0, looky=0.0, blink=0.0, talk=0.0,
            expr="smile", buff=0.0, back=0, hand_front=1, shake=0.0, pants=0.0, abs=0.0, ripped=0.0, balloons=0,
            hold=None)


class Look:
    def __init__(self, skin="light", shirt=0x5BB6C9, pants=0xC9B48A, shoes=0x8B5A3C, hair=0x7A4A2A,
                 hair_style="spiky", eyes=0x6B3E1E, extras=(), dress=None, sleeve=None, height=1.0, width=1.0, fx=None):
        self.fx = fx or {}        # costume hooks: "back"/"body"(c, look, p, dims, top, hip_y), "head"(c, look, p, x, y, R)
        self.skin = SKIN.get(skin, skin)
        self.shirt, self.pants, self.shoes, self.hair = shirt, pants, shoes, hair
        self.hair_style, self.eyes, self.extras, self.dress = hair_style, eyes, set(extras), dress
        self.sleeve = sleeve if sleeve is not None else shirt
        self.height, self.width = height, width


# --------------------------------------------------------------------------- geometry
LEG_L, LEG_W = 150.0, 50.0
TORSO_H = 175.0
UARM, LARM, ARM_W = 92.0, 84.0, 44.0
HEAD_R = 104.0


def _dims(look, b):
    """Body sizes for a buff value b (-1 thin .. 0 normal .. 2 huge)."""
    if b >= 0:
        tw_top, tw_bot = 150 * (1 + 0.62 * b), 140 * (1 + 0.25 * b)
        arm_w, th = ARM_W * (1 + 0.85 * b), TORSO_H * (1 + 0.10 * b)
        leg_w = LEG_W * (1 + 0.35 * b)
    else:
        k = -b
        tw_top, tw_bot = 150 * (1 - 0.5 * k), 140 * (1 - 0.5 * k)
        arm_w, th, leg_w = ARM_W * (1 - 0.55 * k), TORSO_H * (1 + 0.06 * k), LEG_W * (1 - 0.5 * k)
    return tw_top * look.width, tw_bot * look.width, arm_w, th, leg_w


def hand_points(look, p):
    """World-local positions of the two hands (for holding things)."""
    tw_top, tw_bot, arm_w, th, leg_w = _dims(look, p["buff"])
    top = -(LEG_L + th)
    out = {}
    for side, a_key, e_key in ((-1, "armL", "elbL"), (1, "armR", "elbR")):
        sx, sy = side * (tw_top / 2 - arm_w * 0.35), top + arm_w * 0.55
        a = math.radians(p[a_key])
        ex, ey = sx + side * math.sin(a) * UARM, sy + math.cos(a) * UARM
        a2 = a + math.radians(p[e_key])
        hx, hy = ex + side * math.sin(a2) * LARM, ey + math.cos(a2) * LARM
        out["L" if side < 0 else "R"] = (hx, hy)
    return out


def draw(c, look, p, t=0.0):
    """Draw the character with pose dict p at its world position."""
    P = dict(POSE)
    P.update(p)
    p = P
    b = p["buff"]
    tw_top, tw_bot, arm_w, th, leg_w = _dims(look, b)
    c.save()
    c.translate(p["x"] + (math.sin(t * 60) * 6 * p["shake"]), p["y"] - p["jump"])
    br = 1 + 0.018 * math.sin(t * 4.2 + p["x"] * 0.01) if BIG and not getattr(look, "frozen", False) else 1    # newer look: idle breathing
    c.scale(p["s"] * p["flip"] * look.height ** 0.3 / br ** 0.5, p["s"] * p["squash"] * look.height * br)
    c.rotate(p["lean"])
    inv = p.get("inv", 0.0)                          # invisible: a faint ghost; what he holds stays solid
    if inv > 0.01:
        c.saveLayerAlpha(None, int(255 * (1 - 0.62 * min(inv, 1.0))))

    hip_y = -LEG_L
    top = hip_y - th
    # ---- shadow
    c.drawOval(skia.Rect.MakeLTRB(-110 - 30 * max(b, 0), -14, 110 + 30 * max(b, 0), 14),
               fill(0x000000, int(50 / (1 + p["jump"] / 150))))
    dims = (tw_top, tw_bot, arm_w, th, leg_w)
    if "back" in look.fx:
        look.fx["back"](c, look, p, dims, top, hip_y)
    if look.hair_style == "long" and not p["back"]:
        _long_hair_back(c, look, top, p)
    # ---- legs
    for side, key in ((-1, "legL"), (1, "legR")):
        hx = side * min(tw_bot / 2 - leg_w / 2, 34 + 10 * max(b, 0))
        a = math.radians(p[key])
        fx, fy = hx + side * math.sin(a) * LEG_L, hip_y + math.cos(a) * LEG_L
        down = p["pants"] > 0.5 and look.dress is None
        capsule(c, hx, hip_y + 10, fx, fy - leg_w * 0.3, leg_w, look.skin if down else look.pants, k=0.08)
        if down:
            shape(c, rrect_path(fx - leg_w * 0.9, fy - 46, leg_w * 1.8, 34, 16), look.pants, k=0.1)
        shape(c, rrect_path(fx - leg_w * 0.55 + side * 8, fy - 26, leg_w * 1.1 + 6, 30, 14), look.shoes)
    # ---- dress / skirt over the legs
    if look.dress is not None:
        dw = tw_bot * 0.62 + 40
        path = poly_path([(-tw_bot / 2, hip_y - 30), (tw_bot / 2, hip_y - 30), (dw, hip_y + 70), (-dw, hip_y + 70)])
        shape(c, path, look.dress)
    # ---- arm behind (when hugging etc.) is drawn first
    arms = [(-1, "armL", "elbL"), (1, "armR", "elbR")]
    # ---- torso
    if p["back"]:
        pass
    tp = poly_path([(-tw_top / 2, top + 18), (-tw_top / 2 + 18, top), (tw_top / 2 - 18, top), (tw_top / 2, top + 18),
                    (tw_bot / 2, hip_y + 6), (-tw_bot / 2, hip_y + 6)], smooth=False)
    # rounded torso: draw as rrect-ish via path effect
    tpaint_path = skia.Path()
    tpaint_path.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-tw_top / 2, top, tw_top / 2, hip_y + 8), 34, 34))
    shape(c, tpaint_path if abs(tw_top - tw_bot) < 30 else _torso_path(tw_top, tw_bot, top, hip_y + 8),
          look.shirt)
    if "apron" in look.extras and not p["back"]:
        ap = rrect_path(-tw_bot * 0.36, top + th * 0.35, tw_bot * 0.72, th * 0.68, 12)
        shape(c, ap, 0xFFFFFF, k=0.04)
    if "collar" in look.extras and not p["back"]:
        shape(c, poly_path([(-30, top), (0, top + 26), (30, top)]), 0xFFFFFF, w=5)
    if "tie" in look.extras and not p["back"]:                        # suit: white shirt V and a red tie
        shape(c, poly_path([(-40, top), (0, top + 74), (40, top)]), 0xFFFFFF, w=5)
        shape(c, poly_path([(0, top + 12), (-16, top + 42), (0, top + th * 0.72), (16, top + 42)]), 0xD62828, w=5)
    if p["pants"] > 0.5 and look.dress is None and not p["back"]:     # boxers with hearts
        bw = max(tw_bot, 70) + 10
        bx = rrect_path(-bw / 2, hip_y - 10, bw, 62, 16)
        shape(c, bx, 0xFFFFFF, k=0.05)
        for hx_ in (-bw * 0.25, bw * 0.2):
            _heart(c, hx_, hip_y + 22, 9, 0xF0506E)
    if p["abs"] > 0.02 and not p["back"]:     # six-pack
        a = int(255 * min(1.0, p["abs"]))
        aw = tw_bot * 0.17
        for row in range(3):
            for s_ in (-1, 1):
                r = rrect_path(s_ * aw * 1.1 - aw, top + th * 0.42 + row * th * 0.17, aw * 2 - 4, th * 0.14, 8)
                c.drawPath(r, fill(shade(look.shirt, -0.12), a))
                c.drawPath(r, stroke(INK, 4, a))
    if p["ripped"] > 0.5 and not p["back"]:   # torn shoulders: jagged skin patches
        for s_ in (-1, 1):
            x0 = s_ * tw_top / 2
            pts = [(x0, top + 4), (x0 - s_ * 34, top + 2), (x0 - s_ * 24, top + 16), (x0 - s_ * 40, top + 26),
                   (x0 - s_ * 22, top + 38), (x0 - s_ * 30, top + 54), (x0, top + 60)]
            shape(c, poly_path(pts), look.skin, w=5, k=0.05)
    if b > 0.4 and not p["back"]:            # pecs + abs lines when buff
        k = min(1.0, (b - 0.4) / 0.8)
        pw = tw_top * 0.22
        for s in (-1, 1):
            c.drawArc(skia.Rect.MakeXYWH(s * pw * 1.05 - pw, top + 26, pw * 2, pw * 1.1), 20 if s < 0 else 20,
                      140, False, stroke(INK, 5, int(200 * k)))
    if "body" in look.fx:
        look.fx["body"](c, look, p, dims, top, hip_y)
    # ---- arms
    for side, a_key, e_key in arms:
        sx, sy = side * (tw_top / 2 - arm_w * 0.35), top + arm_w * 0.55
        a = math.radians(p[a_key])
        ex, ey = sx + side * math.sin(a) * UARM, sy + math.cos(a) * UARM
        a2 = a + math.radians(p[e_key])
        hx, hy = ex + side * math.sin(a2) * LARM, ey + math.cos(a2) * LARM
        if BIG and b <= 0.25:                # newer look: one bendy rubber arm through the elbow
            ax, ay = 2 * ex - (sx + hx) / 2, 2 * ey - (sy + hy) / 2
            arm = skia.Path()
            arm.moveTo(sx, sy)
            arm.quadTo(ax, ay, hx, hy)
            for w_, cl in ((arm_w + 2 * LW, INK), (arm_w, look.sleeve)):
                c.drawPath(arm, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w_,
                                           StrokeCap=skia.Paint.kRound_Cap, Color=col(cl)))
            if "cuff" in look.fx:            # short sleeve over the bare arm
                look.fx["cuff"](c, arm, arm_w)
            circle(c, hx, hy, 22 - 6 * max(-b, 0), look.skin, w=LW)
            continue
        capsule(c, sx, sy, ex, ey, arm_w, look.sleeve, k=0.10)
        if "arm" in look.fx:                # e.g. a tattoo on the upper arm
            look.fx["arm"](c, side, sx, sy, ex, ey, arm_w)
        if b > 0.25:                        # biceps bulge
            bx, by = (sx + ex) / 2 - side * math.cos(a) * arm_w * 0.25, (sy + ey) / 2 + math.sin(a) * arm_w * 0.1
            circle(c, bx, by, arm_w * (0.42 + 0.16 * min(b, 2)), look.sleeve, w=LW)
        capsule(c, ex, ey, hx, hy, arm_w * 0.92, look.sleeve, k=0.10)
        circle(c, hx, hy, 22 + 6 * max(b, 0) - 6 * max(-b, 0), look.skin, w=LW)
        if p["balloons"] and not p["back"]:          # balloon "muscles" on the upper arm
            for k_, idx in ((0, 1 if side < 0 else 2),):
                if p["balloons"] > idx:
                    bx, by = (sx + ex) / 2, (sy + ey) / 2
                    _balloon(c, bx, by, 44, BALLOON[idx])
    if p["balloons"] and not p["back"]:              # chest + belly balloons under the hoodie
        for idx, (bx, by, r) in ((0, (-34, top + 60, 46)), (3, (34, top + 60, 46)), (4, (0, top + 125, 50))):
            if p["balloons"] > idx:
                _balloon(c, bx, by, r, BALLOON[idx], cloth=look.shirt)
    if p["hold"] and inv <= 0.01:
        hp = hand_points(look, p)
        p["hold"](c, *hp["R"])
    # ---- head
    hy = top - HEAD_R * 0.86 + p["nod"] * 0.2
    c.save()
    c.translate(0, top + 6)
    c.rotate(p["tilt"])
    c.translate(0, -(top + 6))
    _head(c, look, p, 0, hy, t)
    c.restore()
    if inv > 0.01:
        c.restore()
        if p["hold"]:
            p["hold"](c, *hand_points(look, p)["R"])
    if p.get("over"):                                # something worn on top of the head (stays visible)
        c.save()
        if p["flip"] < 0:
            c.scale(-1, 1)                           # keep its writing readable
        p["over"](c, 0, hy)
        c.restore()
    c.restore()


def _torso_path(tw_top, tw_bot, top, bot):
    r = 30
    p = skia.Path()
    p.moveTo(-tw_top / 2 + r, top)
    p.lineTo(tw_top / 2 - r, top)
    p.quadTo(tw_top / 2, top, tw_top / 2, top + r)
    p.lineTo(tw_bot / 2, bot - r)
    p.quadTo(tw_bot / 2, bot, tw_bot / 2 - r, bot)
    p.lineTo(-tw_bot / 2 + r, bot)
    p.quadTo(-tw_bot / 2, bot, -tw_bot / 2, bot - r)
    p.lineTo(-tw_top / 2, top + r)
    p.quadTo(-tw_top / 2, top, -tw_top / 2 + r, top)
    p.close()
    return p


def _long_hair_back(c, look, top, p):
    hy = top - HEAD_R * 0.86
    path = rrect_path(-HEAD_R * 1.05, hy - HEAD_R * 0.4, HEAD_R * 2.1, HEAD_R * 2.25, 60)
    shape(c, path, look.hair)


# --------------------------------------------------------------------------- head + face
def _head(c, look, p, x, y, t):
    R = HEAD_R
    turn = p["turn"]
    fx = x + turn * 30                      # face features slide sideways to fake a 3/4 turn
    if p["back"]:
        shape(c, ellipse_path(x, y, R, R * 0.95), look.skin)
        _hair(c, look, x, y, R, turn, back=True)
        return
    # ears
    for s in (-1, 1):
        circle(c, x + s * R * 0.96 - turn * 10, y + 8, 20, look.skin, w=LW)
    shape(c, ellipse_path(x, y, R, R * 0.95), look.skin, k=0.07)
    _face(c, look, p, fx, y, R, t)
    _hair(c, look, x, y, R, turn)
    if "glasses" in look.extras:
        for s in (-1, 1):
            c.drawCircle(fx + s * 40, y - 4, 34, stroke(INK, 6))
        c.drawLine(fx - 8, y - 8, fx + 8, y - 8, stroke(INK, 6))
    if "chef_hat" in look.extras:
        _chef_hat(c, x, y, R)
    if "head" in look.fx:
        look.fx["head"](c, look, p, fx, y, R)
    if p.get("helm", 0) > 0:                 # giant helmet hiding a liar's nose (helm 0..1 = size)
        hr = R * (1.3 + 0.5 * p["helm"])
        shape(c, ellipse_path(x, y - R * 0.25, hr, hr), 0xA7B0BA, k=0.2)
        shape(c, rrect_path(x - hr * 0.75, y - R * 0.35, hr * 1.5, R * 0.7, 30), 0x2B3440, k=0.1)
        c.drawLine(x - hr * 0.5, y - R * 0.2, x - hr * 0.2, y - R * 0.2, stroke(0xFFFFFF, 10))
    if p.get("nose", 0) > 0:                 # liar's nose: length in head radii, toward where he faces (+x)
        L, nw = p["nose"] * R, 30 + 6 * min(p["nose"], 8) ** 0.5
        capsule(c, fx, y + 20, fx + L, y + 20 - L * 0.03, nw, look.skin, k=0.12)
        c.drawCircle(fx + L + nw * 0.15, y + 14 - L * 0.03, nw * 0.18, fill(0xFFFFFF, 150))


BIG = False


def _eye(c, x, y, p, look, kind, side):
    lx, ly = p["lookx"] * 9, p["looky"] * 8
    if kind == "closed_happy":                       # ^ ^
        pth = skia.Path()
        pth.moveTo(x - 20, y + 6)
        pth.quadTo(x, y - 22, x + 20, y + 6)
        c.drawPath(pth, stroke(INK, 7))
        return
    if kind == "closed":
        pth = skia.Path()
        pth.moveTo(x - 20, y)
        pth.quadTo(x, y + 12, x + 20, y)
        c.drawPath(pth, stroke(INK, 7))
        return
    if kind == "squeeze":                            # > <
        d = 1 if side < 0 else -1
        pth = poly_path([(x - 16 * d, y - 14), (x + 14 * d, y), (x - 16 * d, y + 14)], close=False)
        c.drawPath(pth, stroke(INK, 7))
        return
    rx, ry = 25, 30
    if kind == "wide":
        rx, ry = 29, 35
    if BIG:                                          # newer look: big glossy eyes
        rx, ry = rx * 1.3, ry * 1.25
    shape(c, ellipse_path(x, y, rx, ry), 0xFFFFFF, w=5.5, k=0.03)
    if kind == "heart":
        _heart(c, x + lx * 0.3, y + 2, 22, 0xE8384F)
        return
    pr = 15 if kind != "tiny" else 7
    if kind == "wide":
        pr = 12
    px, py = x + lx, y + ly + 3
    if BIG and kind != "tiny":
        pr *= 1.55
        circle(c, px, py, pr, 0x3B7DD8 if look.eyes == 0x6B3E1E else look.eyes, w=2.5, k=0.3)
        c.drawCircle(px, py + pr * 0.25, pr * 0.62, fill(0x6FB2F2 if look.eyes == 0x6B3E1E else 0xFFFFFF, 90))
        c.drawCircle(px, py, pr * 0.45, fill(0x0E0A14))
        c.drawCircle(px - pr * 0.38, py - pr * 0.4, pr * 0.3, fill(0xFFFFFF))
        c.drawCircle(px + pr * 0.35, py + pr * 0.35, pr * 0.13, fill(0xFFFFFF))
    else:
        circle(c, px, py, pr, look.eyes, w=0, k=0.15)
        c.drawCircle(px, py, pr * 0.5, fill(0x1A1010))
        c.drawCircle(px - pr * 0.35, py - pr * 0.4, pr * 0.32, fill(0xFFFFFF))
    lid = p["blink"]
    if kind == "sleepy":
        lid = max(lid, 0.5)
    if kind == "angry":
        lid = max(lid, 0.25)
    if lid > 0.02:
        c.save()
        c.clipPath(ellipse_path(x, y, rx + 1, ry + 1), doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(x - rx - 2, y - ry - 2, x + rx + 2, y - ry + 2 * ry * lid), fill(look.skin))
        c.restore()
        c.drawLine(x - rx + 2, y - ry + 2 * ry * lid, x + rx - 2, y - ry + 2 * ry * lid, stroke(INK, 5))
        c.drawPath(ellipse_path(x, y, rx, ry), stroke(INK, 5.5))


def _heart(c, x, y, r, color):
    pth = skia.Path()
    pth.moveTo(x, y + r * 0.9)
    pth.cubicTo(x - r * 1.5, y - r * 0.1, x - r * 0.6, y - r * 1.3, x, y - r * 0.45)
    pth.cubicTo(x + r * 0.6, y - r * 1.3, x + r * 1.5, y - r * 0.1, x, y + r * 0.9)
    pth.close()
    shape(c, pth, color, w=4, k=0.15)


EXPR = {
    # eyes, brows(angle inner up +), mouth, extras
    "smile":   ("normal", 0, "smile", ()),
    "happy":   ("normal", 4, "grin", ("blush",)),
    "joy":     ("closed_happy", 6, "grin", ("blush",)),
    "love":    ("heart", 8, "grin", ("blush",)),
    "sad":     ("normal", 14, "frown", ()),
    "cry":     ("closed", 18, "wail", ("tears",)),
    "worried": ("normal", 16, "wavy", ("sweat",)),
    "shock":   ("wide", 4, "o", ()),
    "angry":   ("angry", -18, "teeth", ()),
    "effort":  ("squeeze", -10, "teeth", ("sweat",)),
    "smug":    ("sleepy", -6, "smirk", ()),
    "proud":   ("closed_happy", 0, "smirk", ("blush",)),
    "dizzy":   ("tiny", 10, "wavy", ()),
    "neutral": ("normal", 0, "flat", ()),
    "moved":   ("normal", 14, "smile", ("tears", "blush")),      # happy tears
    "teary":   ("normal", 16, "frown", ("tears",)),
}


def _face(c, look, p, x, y, R, t):
    eyes, brow, mouth, extra = EXPR.get(p["expr"], EXPR["smile"])
    ey = y - 6
    for s in (-1, 1):
        _eye(c, x + s * 40, ey, p, look, eyes, s)
    # brows
    for s in (-1, 1):
        bx, by = x + s * 40, ey - 46 - (6 if eyes == "wide" else 0) + p.get("browy", 0) * (1.3 if BIG else 1)
        if BIG:
            by -= 8
        a = math.radians(brow + p.get("browa", 0)) * s
        dx, dy = math.cos(a) * 18, math.sin(a) * 18
        c.drawLine(bx - dx, by + dy * -1 * -1 if False else by - dy, bx + dx, by + dy,
                   stroke(shade(look.hair, -0.35), 9))
    # nose
    pth = skia.Path()
    pth.moveTo(x - 6, y + 22)
    pth.quadTo(x, y + 30, x + 6, y + 22)
    c.drawPath(pth, stroke(shade(look.skin, -0.35), 5))
    if "mustache" in look.extras:
        m = skia.Path()
        m.moveTo(x, y + 34)
        m.cubicTo(x - 20, y + 24, x - 46, y + 30, x - 50, y + 46)
        m.cubicTo(x - 30, y + 44, x - 12, y + 44, x, y + 40)
        m.cubicTo(x + 12, y + 44, x + 30, y + 44, x + 50, y + 46)
        m.cubicTo(x + 46, y + 30, x + 20, y + 24, x, y + 34)
        shape(c, m, look.hair, w=4)
    # blush
    if "blush" in extra or "blush" in look.extras:
        for s in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(x + s * 64 - 18, y + 22, 36, 18), fill(0xFF7A8A, 110))
    _mouth(c, x, y + 52, mouth, p["talk"], look)
    if "tears" in extra:
        for s in (-1, 1):
            ph = (t * 3.0 + (0 if s < 0 else 0.5)) % 1.0
            for k in range(3):
                yy = ey + 20 + ((ph + k / 3) % 1.0) * 90
                _drop(c, x + s * (46 + 6 * k), yy, 10, 0x6EC8FF)
    if "sweat" in extra:
        _drop(c, x + 92, y - 58 + (t * 30) % 20, 14, 0x8FD8FF)


def _drop(c, x, y, r, color):
    pth = skia.Path()
    pth.moveTo(x, y - r * 1.8)
    pth.quadTo(x + r, y - r * 0.3, x + r, y + r * 0.2)
    pth.arcTo(skia.Rect.MakeXYWH(x - r, y - r * 0.8, 2 * r, 2 * r), 0, 180, False)
    pth.quadTo(x - r, y - r * 0.3, x, y - r * 1.8)
    shape(c, pth, color, w=3.5, k=0.2)


def _mouth(c, x, y, kind, talk, look):
    red, tongue = 0x8E2B3B, 0xE86A7A
    if talk > 0.05 and kind in ("smile", "flat", "smirk"):
        kind = "talk"
    if kind == "smile":
        pth = skia.Path()
        pth.moveTo(x - 30, y - 6)
        pth.quadTo(x, y + 22, x + 30, y - 6)
        c.drawPath(pth, stroke(INK, 7))
    elif kind == "flat":
        c.drawLine(x - 18, y + 2, x + 18, y + 2, stroke(INK, 7))
    elif kind == "smirk":
        pth = skia.Path()
        pth.moveTo(x - 24, y + 4)
        pth.quadTo(x + 6, y + 12, x + 28, y - 10)
        c.drawPath(pth, stroke(INK, 7))
    elif kind == "frown":
        pth = skia.Path()
        pth.moveTo(x - 24, y + 12)
        pth.quadTo(x, y - 8, x + 24, y + 12)
        c.drawPath(pth, stroke(INK, 7))
    elif kind == "wavy":
        pth = skia.Path()
        pth.moveTo(x - 30, y + 4)
        for k in range(4):
            pth.quadTo(x - 22 + k * 15, y + (-8 if k % 2 == 0 else 14), x - 15 + k * 15, y + 4)
        c.drawPath(pth, stroke(INK, 6))
    elif kind in ("grin", "talk", "o", "wail", "teeth"):
        if kind == "grin":
            pth = skia.Path()
            pth.moveTo(x - 40, y - 10)
            pth.quadTo(x, y - 2, x + 40, y - 10)
            pth.quadTo(x + 30, y + 40, x, y + 40)
            pth.quadTo(x - 30, y + 40, x - 40, y - 10)
            pth.close()
            c.drawPath(pth, fill(red))
            c.save()
            c.clipPath(pth, doAntiAlias=True)
            c.drawRect(skia.Rect.MakeLTRB(x - 45, y - 14, x + 45, y + 8), fill(0xFFFFFF))
            c.drawOval(skia.Rect.MakeXYWH(x - 18, y + 22, 36, 24), fill(tongue))
            c.restore()
            c.drawPath(pth, stroke(INK, 6))
        elif kind == "teeth":
            r = rrect_path(x - 36, y - 10, 72, 30, 12)
            c.drawPath(r, fill(0xFFFFFF))
            c.drawLine(x - 34, y + 5, x + 34, y + 5, stroke(INK, 3.5))
            for k in (-1, 0, 1):
                c.drawLine(x + k * 17, y - 9, x + k * 17, y + 19, stroke(INK, 3.5))
            c.drawPath(r, stroke(INK, 6))
        else:
            h = {"o": 34, "wail": 30, "talk": 10 + 24 * talk}[kind]
            w = {"o": 22, "wail": 38, "talk": 24}[kind]
            pth = ellipse_path(x, y + 4, w, h / 1.4 + 6)
            if kind == "wail":
                pth = skia.Path()
                pth.moveTo(x - w, y + 22)
                pth.quadTo(x, y - 24, x + w, y + 22)
                pth.close()
            c.drawPath(pth, fill(red))
            c.save()
            c.clipPath(pth, doAntiAlias=True)
            c.drawOval(skia.Rect.MakeXYWH(x - 14, y + 10, 28, 30), fill(tongue))
            c.restore()
            c.drawPath(pth, stroke(INK, 6))


def _hair(c, look, x, y, R, turn, back=False):
    st, hc = look.hair_style, look.hair
    sh = turn * 14
    if st in ("none", "bald"):
        return
    if st == "chef":
        for s in (-1, 1):
            shape(c, rrect_path(x + s * R * 0.92 - 10, y - 40, 20, 46, 10), hc, w=4)
        return
    # cap over the top of the head
    cap = skia.Path()
    cap.moveTo(x - R * 1.02, y + 2)
    cap.cubicTo(x - R * 1.1, y - R * 1.25, x + R * 1.1, y - R * 1.25, x + R * 1.02, y + 2)
    if back:
        cap.cubicTo(x + R * 1.05, y + R * 0.9, x - R * 1.05, y + R * 0.9, x - R * 1.02, y + 2)
    else:
        # fringe line
        if st in ("spiky", "short"):
            cap.cubicTo(x + R * 0.8, y - R * 0.55, x + R * 0.2 + sh, y - R * 0.62, x - 10 + sh, y - R * 0.5)
            cap.cubicTo(x - R * 0.4 + sh, y - R * 0.66, x - R * 0.9, y - R * 0.45, x - R * 1.02, y + 2)
        elif st in ("bun", "pony", "long"):
            cap.cubicTo(x + R * 0.7, y - R * 0.6, x + R * 0.3 + sh, y - R * 0.72, x + sh, y - R * 0.7)
            cap.cubicTo(x - R * 0.3 + sh, y - R * 0.72, x - R * 0.8, y - R * 0.55, x - R * 1.02, y + 2)
    cap.close()
    shape(c, cap, hc, k=0.12)
    if st == "spiky":
        for dx, h, a in ((-20, 70, -14), (22, 60, 12)):
            sp = poly_path([(x + dx - 22, y - R * 0.85), (x + dx + a, y - R * 0.85 - h), (x + dx + 22, y - R * 0.85)])
            shape(c, sp, hc, k=0.1)
        c.drawRect(skia.Rect.MakeLTRB(x - 40, y - R * 0.9, x + 45, y - R * 0.78), fill(hc))
    if st == "bun":
        circle(c, x, y - R * 1.0, 40, hc)
    if st == "pony":
        pt = skia.Path()
        pt.moveTo(x + R * 0.8, y - R * 0.6)
        pt.cubicTo(x + R * 1.6, y - R * 0.6, x + R * 1.5, y + R * 0.4, x + R * 1.1, y + R * 0.5)
        pt.cubicTo(x + R * 1.25, y + R * 0.1, x + R * 1.1, y - R * 0.2, x + R * 0.85, y - R * 0.25)
        pt.close()
        shape(c, pt, hc)
        circle(c, x + R * 0.82, y - R * 0.62, 12, 0xE8457A, w=4)
    if st == "long" and not back:
        for s in (-1, 1):
            side = rrect_path(x + s * R * 0.98 - 22, y - R * 0.3, 44, R * 1.25, 20)
            shape(c, side, hc)


def _chef_hat(c, x, y, R):
    band = rrect_path(x - R * 0.78, y - R * 1.02, R * 1.56, 42, 10)
    for dx, dy, r in ((-48, -R * 1.25, 46), (48, -R * 1.25, 46), (0, -R * 1.45, 56)):
        circle(c, x + dx, y + dy, r, 0xFFFFFF, k=0.05)
    shape(c, band, 0xFFFFFF, k=0.05)


BALLOON = [0xE2453C, 0xF2C94C, 0x3C8FE2, 0x4CB050, 0xE8457A]


def _balloon(c, x, y, r, color, cloth=None):
    """A balloon stuffed under the shirt (cloth colour) or bulging on the arm."""
    shape(c, ellipse_path(x, y, r, r * 0.92), cloth if cloth is not None else color, w=LW, k=0.18)
    c.drawOval(skia.Rect.MakeXYWH(x - r * 0.55, y - r * 0.6, r * 0.35, r * 0.25), fill(0xFFFFFF, 150))
