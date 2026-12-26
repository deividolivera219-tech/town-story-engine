"""Timeline, camera, effects and the frame renderer for the 2D cartoon style.

A Film holds: actors (cut-out characters with keyframed poses), props (keyframed draw functions),
shots (scene + camera move), effects (sparkles, hearts, bursts, dust...) and sounds.
render(film, out_dir) draws every frame on the CPU (several processes) and writes 0001.png...
"""
import math
import os
import random
import numpy as np
import skia
from multiprocessing import Pool

from . import character as ch
from . import scenes
from . import scenes2
from .gfx import (INK, fill, stroke, col, shape, ellipse_path, poly_path, rrect_path, circle, ease, ease_out,
                  back_out, lerp)

W, H = 1080, 1920
def _spring(u):
    u = max(0.0, min(1.0, u))
    return 1 - math.exp(-6 * u) * math.cos(u * 9.5) if u < 1 else 1.0


EASES = {"spring": _spring, "ease": ease, "out": ease_out, "back": back_out, "lin": lambda u: max(0.0, min(1.0, u))}


# =========================================================================== keyframed things
class Keyed:
    def __init__(self, **base):
        self.base = dict(base)
        self.keys = []            # (t, dur, ease, {k: v})
        self.moves = []           # (t0, t1, kind)
        self.blink_off = random.Random(id(self)).uniform(0, 2.5)

    def at(self, t, dur=0.25, e="ease", **vals):
        self.keys.append((t, dur, e, vals))
        self.keys.sort(key=lambda k: k[0])
        return self

    def value(self, t, bouncy=False):
        cur = dict(self.base)
        for (t0, dur, e, vals) in self.keys:
            if t0 > t:
                break
            if bouncy and e == "ease" and 0 < dur < 1.0:      # newer look: poses overshoot and settle
                e = "spring"
            u = 1.0 if dur <= 0 else EASES[e]((t - t0) / dur)
            for k, v in vals.items():
                a = cur.get(k, v)
                if isinstance(v, (int, float)) and isinstance(a, (int, float)) and not isinstance(v, bool):
                    cur[k] = a + (v - a) * u
                else:
                    cur[k] = v
        return cur


class Actor(Keyed):
    def __init__(self, look, **pose):
        super().__init__(**dict(ch.POSE, **pose))
        self.look = look
        self.talks = []

    def talk(self, t0, t1):
        self.talks.append((t0, t1))
        return self

    def walk(self, t0, t1, x1, kind="walk", y1=None):
        vals = dict(x=x1)
        if y1 is not None:
            vals["y"] = y1
        self.at(t0, t1 - t0, "lin" if kind != "run" else "out", **vals)
        self.moves.append((t0, t1, kind))
        return self

    def pose(self, t):
        p = self.value(t, bouncy=ch.BIG)
        for (t0, t1, kind) in self.moves:
            if t0 <= t < t1:
                f = 3.2 if kind == "walk" else 5.0
                amp = 26 if kind == "walk" else 42
                ph = math.sin((t - t0) * f * math.pi * 2 / 2)
                k = min(1.0, (t - t0) / 0.08, (t1 - t) / 0.08)
                p["legL"] = p["legL"] + amp * ph * k
                p["legR"] = p["legR"] - amp * ph * k
                p["armL"] = p["armL"] - amp * 0.9 * ph * k
                p["armR"] = p["armR"] + amp * 0.9 * ph * k
                p["jump"] = p["jump"] + abs(ph) * (10 if kind == "walk" else 26) * k
                if kind == "run":
                    p["lean"] = p["lean"] + 7 * (1 if p.get("dir", -1) > 0 else -1) * k
        for (t0, t1) in self.talks:
            if t0 <= t < t1:
                p["talk"] = abs(math.sin((t - t0) * 17))
        if ch.BIG and not getattr(self.look, "frozen", False):   # newer look: never stand still
            o = self.blink_off
            p["armL"] += 9 * math.sin(t * 2.3 + o)
            p["armR"] += 9 * math.sin(t * 2.1 + o + 1)
            p["elbL"] += 14 * math.sin(t * 2.6 + o)
            p["elbR"] += 14 * math.sin(t * 2.4 + o + 2)
            p["tilt"] += 4 * math.sin(t * 1.7 + o)
            p["lean"] += 2.5 * math.sin(t * 1.3 + o)
            sw = math.sin(t * 1.6 + o)               # weight shift from leg to leg
            p["legL"] += 6 * sw
            p["legR"] += 6 * sw
            p["jump"] += 4 * abs(math.sin(t * 3.2 + o))
            k = int((t + o) / 0.9)                   # eyes dart around now and then
            r = random.Random(k * 7919 + int(o * 1000))
            if r.random() < 0.6 and abs(p["lookx"]) < 0.2 and abs(p["looky"]) < 0.2:
                p["lookx"] += r.uniform(-0.9, 0.9)
                p["looky"] += r.uniform(-0.5, 0.4)
            p["browy"] = -4 * max(0.0, math.sin(t * 0.9 + o * 3)) ** 8      # an occasional brow lift
            if p["talk"] > 0:
                p["nod"] += 18 * math.sin(t * 9 + o)
                p["tilt"] += 5 * math.sin(t * 5.3 + o)
                g = abs(math.sin(t * 3.7 + o))       # talking hands
                p["armR"] += 22 * g
                p["elbR"] += 35 * g
                p["armL"] += 14 * abs(math.sin(t * 3.1 + o + 1.5))
                p["elbL"] += 25 * abs(math.sin(t * 3.1 + o + 1.5))
                p["browy"] -= 9 * abs(math.sin(t * 4.4 + o))
                p["browa"] = 6 * math.sin(t * 2.2 + o)
            for (t0, dur, e, vals) in self.keys:     # a new expression pops the whole body
                if "expr" in vals and t0 <= t < t0 + 0.3 and t0 > 0.05:
                    u = (t - t0) / 0.3
                    p["squash"] *= 1 + 0.10 * math.sin(u * math.pi * 2) * (1 - u)
                    p["browy"] -= 10 * (1 - u)
        # idle life: breathing + blinking
        p["squash"] = p["squash"] * (1 + 0.012 * math.sin(t * 3.1 + self.blink_off))
        bt = (t + self.blink_off) % 3.1
        if bt < 0.12 and p["blink"] < 0.5:
            p["blink"] = 1.0 - abs(bt - 0.06) / 0.06
        return p


class Prop(Keyed):
    def __init__(self, fn, **base):
        super().__init__(**base)
        self.fn = fn

    def draw(self, c, t):
        v = self.value(t)
        if v.get("hide"):
            return
        args = {k: v[k] for k in v if k not in ("hide", "z")}
        self.fn(c, **args)


# =========================================================================== effects
def _star4(c, x, y, r, color=0xFFFFFF, a=255, rot=0.0):
    pth = skia.Path()
    for i in range(8):
        ang = math.radians(rot + i * 45)
        rr = r if i % 2 == 0 else r * 0.28
        px, py = x + math.cos(ang) * rr, y + math.sin(ang) * rr
        if i == 0:
            pth.moveTo(px, py)
        else:
            pth.lineTo(px, py)
    pth.close()
    c.drawPath(pth, fill(color, a))
    c.drawPath(pth, stroke(INK, 3.5, a))


def fx_sparkle(c, u, x, y, s=1.0, n=7, color=0xFFF6A8, seed=1):
    rnd = random.Random(seed)
    for i in range(n):
        ang = rnd.uniform(0, math.tau)
        dist = (60 + rnd.uniform(40, 160)) * s * ease_out(u)
        r = 28 * s * rnd.uniform(0.6, 1.2) * math.sin(math.pi * min(1, u * 1.1))
        if r > 0.5:
            _star4(c, x + math.cos(ang) * dist, y + math.sin(ang) * dist, r, color, 255, rot=u * 90)


def fx_shine(c, u, x, y, s=1.0):
    r = 70 * s * math.sin(math.pi * u)
    if r > 0.5:
        _star4(c, x, y, r, 0xFFFFFF, 255, rot=u * 120)


def fx_hearts(c, u, x, y, s=1.0, n=5, seed=2):
    rnd = random.Random(seed)
    for i in range(n):
        d = rnd.uniform(0, 0.35)
        uu = (u - d) / (1 - d)
        if uu <= 0:
            continue
        hx = x + rnd.uniform(-130, 130) * s + math.sin(uu * 7 + i) * 16
        hy = y - uu * 320 * s
        a = int(255 * min(1, (1 - uu) * 2.5))
        r = 26 * s * rnd.uniform(0.7, 1.2) * min(1, uu * 5)
        ch._heart(c, hx, hy, r, 0xF0506E) if a > 250 else _heart_a(c, hx, hy, r, a)


def _heart_a(c, x, y, r, a):
    c.saveLayerAlpha(None, a)
    ch._heart(c, x, y, r, 0xF0506E)
    c.restore()


def fx_burst(c, u, x, y, s=1.0, color=0xFFFFFF):
    """Impact: white flash star + radial lines."""
    a = int(255 * (1 - u))
    for i in range(12):
        ang = math.radians(i * 30 + 8)
        r0, r1 = (80 + 200 * ease_out(u)) * s, (150 + 320 * ease_out(u)) * s
        c.drawLine(x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * r1, y + math.sin(ang) * r1,
                   stroke(INK, 16 * s, a))
        c.drawLine(x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * r1, y + math.sin(ang) * r1,
                   stroke(0xFFE066, 9 * s, a))
    if u < 0.4:
        _star4(c, x, y, 130 * s * (1 - u / 0.4), color, 255)


def fx_dust(c, u, x, y, s=1.0, n=8, seed=3, color=0xE8E2D6):
    rnd = random.Random(seed)
    a = int(255 * (1 - u) ** 1.2)
    c.saveLayerAlpha(None, a)
    for i in range(n):
        side = -1 if i % 2 == 0 else 1
        dx = side * (40 + rnd.uniform(0, 200)) * s * ease_out(u)
        dy = -rnd.uniform(0, 80) * s * ease_out(u)
        r = (30 + rnd.uniform(0, 40)) * s * (0.5 + 0.8 * ease_out(u))
        circle(c, x + dx, y + dy, r, color, w=5, k=0.08)
    c.restore()


def fx_dirt(c, u, x, y, s=1.0, n=14, seed=4):
    rnd = random.Random(seed)
    for i in range(n):
        vx, vy = rnd.uniform(-520, 520) * s, -rnd.uniform(500, 1100) * s
        tt = u * 1.0
        px, py = x + vx * tt, y + vy * tt + 1800 * tt * tt * s
        r = rnd.uniform(10, 26) * s
        circle(c, px, py, r, [0x7A5235, 0x5FB257, 0x8B6A3C][i % 3], w=4)


def fx_rays(c, u, x, y, s=1.0, color=0xFFE58A):
    """Rotating light rays behind someone powering up."""
    a = int(170 * math.sin(math.pi * min(1, u)))
    c.save()
    c.translate(x, y)
    c.rotate(u * 40)
    for i in range(14):
        ang = math.radians(i * (360 / 14))
        ang2 = ang + math.radians(11)
        R = 1400 * s
        c.drawPath(poly_path([(0, 0), (math.cos(ang) * R, math.sin(ang) * R), (math.cos(ang2) * R, math.sin(ang2) * R)]),
                   fill(color, a))
    c.restore()


def fx_speed(c, u, x, y, s=1.0):
    """Manga focus lines around the frame centre (draw in screen space)."""
    rnd = random.Random(int(u * 20))
    a = int(200 * math.sin(math.pi * min(1, u)))
    for i in range(46):
        ang = rnd.uniform(0, math.tau)
        r0 = rnd.uniform(560, 700)
        c.drawLine(x + math.cos(ang) * r0, y + math.sin(ang) * r0 * 1.6,
                   x + math.cos(ang) * 1500, y + math.sin(ang) * 2400, stroke(0xFFFFFF, rnd.uniform(4, 12), a))


FX = {"sparkle": fx_sparkle, "shine": fx_shine, "hearts": fx_hearts, "burst": fx_burst, "dust": fx_dust,
      "dirt": fx_dirt, "rays": fx_rays, "speed": fx_speed, "rain": scenes2.rain}
FX_LAYER = {"rays": "back", "speed": "screen", "rain": "screen"}


# =========================================================================== film
class Film:
    def __init__(self, duration, fps=30):
        self.duration, self.fps = duration, fps
        self.actors, self.props, self.shots, self.fx = {}, {}, [], []
        self.punches, self.shakes, self.sfx, self.fronts = [], [], [], {}
        self.captions = []
        self.ui = []              # (t0, t1, fn(c, t)): drawn on the screen, over the picture, under captions

    def actor(self, name, look, **pose):
        self.actors[name] = Actor(look, **pose)
        return self.actors[name]

    def prop(self, name, fn, **base):
        self.props[name] = Prop(fn, **base)
        return self.props[name]

    def shot(self, t0, t1, scene, cam0, cam1=None, cast=(), props=(), e="ease", front=None):
        self.shots.append(dict(t0=t0, t1=t1, scene=scene, cam0=cam0, cam1=cam1 or cam0, cast=list(cast),
                               props=list(props), e=e, front=front))

    def effect(self, t, kind, dur=0.6, **kw):
        self.fx.append((t, dur, kind, kw))

    def punch(self, t, amount=0.12, dur=0.35):
        self.punches.append((t, amount, dur))

    def shake(self, t, dur=0.4, amp=22):
        self.shakes.append((t, dur, amp))

    def overlay(self, t0, t1, fn):
        self.ui.append((t0, t1, fn))

    def sound(self, t, name, gain=1.0):
        self.sfx.append([round(t, 3), name, gain, None])

    # ---------------------------------------------------------------- camera
    def camera(self, t, shot):
        u = EASES[shot["e"]]((t - shot["t0"]) / max(1e-6, shot["t1"] - shot["t0"]))
        cx, cy, z = (lerp(a, b, u) for a, b in zip(shot["cam0"], shot["cam1"]))
        for (t0, amt, dur) in self.punches:
            if t0 <= t < t0 + dur:
                v = (t - t0) / dur
                z *= 1 + amt * math.sin(math.pi * min(1, v * 2.2)) * (1 - v) ** 0.5
        sx = sy = 0.0
        for (t0, dur, amp) in self.shakes:
            if t0 <= t < t0 + dur:
                k = (1 - (t - t0) / dur) * amp
                sx += math.sin(t * 91) * k
                sy += math.cos(t * 73) * k
        return cx + sx / z, cy + sy / z, z


# =========================================================================== rendering
_pics, _grain, _vig = {}, None, None


def _overlays():
    global _grain, _vig
    if _grain is None:
        rs = np.random.RandomState(5)
        _grain = []
        for k in range(3):
            g = rs.randint(0, 255, (H // 2, W // 2)).astype(np.uint8)
            a = np.full_like(g, 22)
            img = np.dstack([g, g, g, a])
            _grain.append(skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType))
        _vig = skia.Paint(AntiAlias=True)
        _vig.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), H * 0.62,
                                                      [col(0x000000, 0), col(0x000000, 0), col(0x2B1A10, 120)],
                                                      [0.0, 0.55, 1.0]))
    return _grain, _vig


def draw_frame(film, t, c):
    shot = next((s for s in film.shots if s["t0"] <= t < s["t1"]), film.shots[-1])
    if shot["scene"] not in _pics:
        _pics[shot["scene"]] = scenes.picture(shot["scene"])
    cx, cy, z = film.camera(t, shot)
    c.clear(skia.Color(0, 0, 0))
    fx2 = getattr(film, "fx2", False)          # newer look: depth of field in close-ups + blurred whip cuts
    ch.BIG = fx2
    whip = 0.0
    if fx2 and t - shot["t0"] < 0.16 and shot["t0"] > 0.01:
        whip = 1 - (t - shot["t0"]) / 0.16
        lp = skia.Paint(ImageFilter=skia.ImageFilters.Blur(60 * whip, 6 * whip))
        c.saveLayer(None, lp)
        z *= 1 + 0.08 * whip
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-cx, -cy)
    dof = min(9.0, max(0.0, (z - 1.2) * 16)) if fx2 else 0.0
    if dof > 0.3:
        c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(dof, dof)))
        c.drawPicture(_pics[shot["scene"]])
        c.restore()
    else:
        c.drawPicture(_pics[shot["scene"]])
    live = [(t0, d, k, kw) for (t0, d, k, kw) in film.fx if t0 <= t < t0 + d]
    for (t0, d, k, kw) in live:
        if FX_LAYER.get(k) == "back":
            FX[k](c, (t - t0) / d, **kw)
    items = []
    for name in shot["cast"]:
        a = film.actors[name]
        p = a.pose(t)
        items.append((p["y"] + p.get("z", 0), 0, lambda c, a=a, p=p: ch.draw(c, a.look, p, t)))
    for name in shot["props"]:
        pr = film.props[name]
        v = pr.value(t)
        items.append((v.get("y", 0) + v.get("z", 0), 1, lambda c, pr=pr: pr.draw(c, t)))
    for _, _, fn in sorted(items, key=lambda i: (i[0], i[1])):
        fn(c)
    if shot["front"]:
        shot["front"](c)
    for (t0, d, k, kw) in live:
        if FX_LAYER.get(k) is None:
            FX[k](c, (t - t0) / d, **kw)
    c.restore()
    for (t0, d, k, kw) in live:
        if FX_LAYER.get(k) == "screen":
            FX[k](c, (t - t0) / d, W / 2, H / 2)
    if whip:
        c.restore()
    grain, vig = _overlays()
    c.drawRect(skia.Rect.MakeWH(W, H), vig)
    if fx2:
        c.drawRect(skia.Rect.MakeWH(W, H), vig)
    gp = skia.Paint(BlendMode=skia.BlendMode.kOverlay)
    c.save()
    c.scale(2, 2)
    c.drawImage(grain[int(t * 12) % 3], 0, 0, skia.SamplingOptions(), gp)
    c.restore()
    tint = skia.Paint(Color=col(0xFFE9C4, 26))
    tint.setBlendMode(skia.BlendMode.kMultiply)
    c.drawRect(skia.Rect.MakeWH(W, H), tint)
    for (t0, t1, fn) in getattr(film, "ui", []):
        if t0 <= t < t1:
            fn(c, t)
    for cap in film.captions:
        if cap[0] <= t < cap[1]:
            draw_caption(c, t, cap)


_FILM = None


def _work(args):
    out, frames = args
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    for f in frames:
        t = (f - 1) / _FILM.fps
        draw_frame(_FILM, t, c)
        if getattr(_FILM, "frame_ext", "png") == "jpg":      # long films: ~5x less disk than PNG
            surf.makeImageSnapshot().save(os.path.join(out, "%04d.jpg" % f), skia.kJPEG, 95)
        else:
            surf.makeImageSnapshot().save(os.path.join(out, "%04d.png" % f), skia.kPNG)
    return len(frames)


def render(film, out, jobs=None, only=None):
    global _FILM
    _FILM = film
    ch.BIG = getattr(film, "fx2", False)
    os.makedirs(out, exist_ok=True)
    n = int(round(film.duration * film.fps))
    frames = only or list(range(1, n + 1))
    jobs = jobs or os.cpu_count()
    chunks = [frames[i::jobs] for i in range(jobs)]
    with Pool(jobs) as pool:
        done = sum(pool.map(_work, [(out, ch_) for ch_ in chunks if ch_]))
    return done


# =========================================================================== captions (drawn in the frame)
from .gfx import font as _font, text as _text


def _caption_words(c, words, active, y, size, t_in):
    f = _font(size, "Montserrat-900.ttf")
    gap = size * 0.28
    widths = [f.measureText(w) for w in words]
    total = sum(widths) + gap * (len(words) - 1)
    lines, cur, cw = [], [], 0.0
    for i, w_ in enumerate(widths):                       # wrap to 900 px
        if cur and cw + gap + w_ > 900:
            lines.append(cur)
            cur, cw = [], 0.0
        cur.append(i)
        cw += (gap if len(cur) > 1 else 0) + w_
    lines.append(cur)
    for li, line in enumerate(lines):
        lw = sum(widths[i] for i in line) + gap * (len(line) - 1)
        x = W / 2 - lw / 2
        yy = y + li * size * 1.15
        for i in line:
            pop = 1.0
            if i == active:
                pop = 1.0 + 0.12 * max(0.0, 1 - t_in / 0.12)
            c.save()
            c.translate(x + widths[i] / 2, yy - size * 0.35)
            c.scale(pop, pop)
            c.translate(-(x + widths[i] / 2), -(yy - size * 0.35))
            c.drawString(words[i], x + 3, yy + 6, f, fill(0x000000, 90))
            c.drawString(words[i], x, yy, f, stroke(0x221A20, size * 0.2))
            c.drawString(words[i], x, yy, f, fill(0xFFD43B if i == active else 0xFFFFFF))
            c.restore()
            x += widths[i] + gap


def draw_caption(c, t, cap):
    t0, t1, txt, style = cap[:4]
    u = t - t0
    if style == "words":                                    # cap[4] = list of (word, start)
        group = cap[4]
        active = max([i for i, (w_, s_) in enumerate(group) if s_ <= t] or [0])
        _caption_words(c, [w_ for w_, s_ in group], active, 1560, 84, t - group[active][1])
        return
    k = back_out(min(1.0, u / 0.25))
    if style == "rule":
        f = _font(50, "Montserrat-900.ttf")
        words, lines, cur = txt.split(), [], ""
        for w_ in words:
            if cur and f.measureText(cur + " " + w_) > 900:
                lines.append(cur)
                cur = w_
            else:
                cur = (cur + " " + w_).strip()
        lines.append(cur)
        h = 70 * len(lines) + 40
        c.save()
        c.translate(W / 2, 250)
        c.scale(k, k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-500, -h / 2, 500, h / 2), 28, 28), fill(0x221A20, 200))
        for i, ln in enumerate(lines):
            yy = -h / 2 + 20 + 52 + i * 70
            lw = f.measureText(ln)
            c.drawString(ln, -lw / 2, yy, f, fill(0xFFD43B))
        c.restore()
    elif style == "name":
        f = _font(110, "Montserrat-900.ttf")
        lw = f.measureText(txt)
        c.save()
        c.translate(W / 2, 470)
        c.rotate(-4)
        c.scale(k, k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-lw / 2 - 50, -100, lw / 2 + 50, 40), 30, 30),
                    fill(0xFFD43B))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-lw / 2 - 50, -100, lw / 2 + 50, 40), 30, 30),
                    stroke(0x221A20, 10))
        c.drawString(txt, -lw / 2, 0, f, fill(0x221A20))
        c.restore()
    elif style == "pow":
        lines = txt.split("|")
        size = 120
        while max(_font(size, "Montserrat-900.ttf").measureText(l_) for l_ in lines) > 900:
            size -= 6
        f = _font(size, "Montserrat-900.ttf")
        c.save()
        c.translate(W / 2, 560)
        c.rotate(-7 + 2 * math.sin(u * 20) * max(0, 1 - u * 2))
        c.scale(k, k)
        for i, ln in enumerate(lines):
            lw = f.measureText(ln)
            yy = i * size * 1.08
            c.drawString(ln, -lw / 2 + 6, yy + 8, f, fill(0x000000, 110))
            c.drawString(ln, -lw / 2, yy, f, stroke(0x221A20, 30))
            c.drawString(ln, -lw / 2, yy, f, stroke(0xE2453C, 14))
            c.drawString(ln, -lw / 2, yy, f, fill(0xFFE066))
        c.restore()
