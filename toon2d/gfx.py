"""Drawing helpers for the 2D cartoon look: flat colours with a soft gradient, thick dark outlines (skia, CPU)."""
import math
import os
import skia

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK = 0x2B2230          # outline colour
LW = 7.0                # outline width (world px at scale 1)


def rgb(h):
    if isinstance(h, str):
        h = int(h.lstrip("#"), 16)
    return (h >> 16) & 255, (h >> 8) & 255, h & 255


def col(h, a=255):
    r, g, b = rgb(h)
    return skia.Color(r, g, b, a)


def shade(h, k):
    """k > 0 lighter, k < 0 darker."""
    r, g, b = rgb(h)
    if k >= 0:
        r, g, b = (int(c + (255 - c) * k) for c in (r, g, b))
    else:
        r, g, b = (int(c * (1 + k)) for c in (r, g, b))
    return (r << 16) | (g << 8) | b


def fill(color, a=255):
    return skia.Paint(AntiAlias=True, Color=col(color, a), Style=skia.Paint.kFill_Style)


def grad(color, rect, k=0.10, a=255):
    """Soft top-left light -> bottom-right shade, like the cel-shaded reference."""
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kFill_Style)
    l, t, r, b = rect.left(), rect.top(), rect.right(), rect.bottom()
    p.setShader(skia.GradientShader.MakeLinear(
        [skia.Point(l, t), skia.Point(r, b)], [col(shade(color, k), a), col(shade(color, -k), a)]))
    return p


def stroke(color=INK, w=LW, a=255, cap=skia.Paint.kRound_Cap):
    return skia.Paint(AntiAlias=True, Color=col(color, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeCap=cap, StrokeJoin=skia.Paint.kRound_Join)


def shape(c, path, color, w=LW, k=0.10, ink=INK, a=255):
    """Filled path with gradient + outline."""
    b = path.getBounds()
    c.drawPath(path, grad(color, b, k, a) if k else fill(color, a))
    if w:
        c.drawPath(path, stroke(ink, w, a))


def rrect_path(x, y, w, h, r):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r))
    return p


def ellipse_path(cx, cy, rx, ry):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    return p


def poly_path(pts, close=True, smooth=False):
    p = skia.Path()
    p.moveTo(*pts[0])
    if smooth and len(pts) > 2:
        n = len(pts)
        rng = range(n) if close else range(n - 1)
        p.reset()
        mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
        if close:
            p.moveTo(*mids[-1])
            for i in range(n):
                p.quadTo(pts[i][0], pts[i][1], mids[i][0], mids[i][1])
        else:
            p.moveTo(*pts[0])
            for i in range(1, n - 1):
                p.quadTo(pts[i][0], pts[i][1], mids[i][0], mids[i][1])
            p.lineTo(*pts[-1])
        if close:
            p.close()
        return p
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def capsule(c, x0, y0, x1, y1, w, color, k=0.10, ink_w=LW):
    """A sausage limb from (x0,y0) to (x1,y1)."""
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    L = math.hypot(x1 - x0, y1 - y0)
    c.save()
    c.translate(x0, y0)
    c.rotate(ang)
    shape(c, rrect_path(-w / 2, -w / 2, L + w, w, w / 2), color, ink_w, k)
    c.restore()


def circle(c, x, y, r, color, w=LW, k=0.10, a=255):
    shape(c, ellipse_path(x, y, r, r), color, w, k, a=a)


_fonts = {}


def font(size, name="Fredoka-var.ttf"):
    key = (name, size)
    if key not in _fonts:
        _fonts[key] = skia.Font(skia.Typeface.MakeFromFile(os.path.join(ROOT, "assets", "fonts", name)), size)
        _fonts[key].setEmbolden(name.startswith("Fredoka"))
    return _fonts[key]


def text(c, s, x, y, size, color, name="Fredoka-var.ttf", outline=0, ink=INK, center=True):
    f = font(size, name)
    w = f.measureText(s)
    x0 = x - w / 2 if center else x
    if outline:
        c.drawString(s, x0, y, f, stroke(ink, outline))
    c.drawString(s, x0, y, f, fill(color))


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def ease_out(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def back_out(u, s=1.7):
    u = max(0.0, min(1.0, u)) - 1
    return u * u * ((s + 1) * u + s) + 1


def lerp(a, b, u):
    return a + (b - a) * u
