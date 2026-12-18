"""Art for 'Nessa cidade, os pais escolhiam absolutamente tudo pelos filhos!': Beto's own outfit (black, red
sleeves, lightning) and the one his mom picks (combed hair, bow tie, suspenders), the breakfast plate that gets
swapped (pizza -> broccoli), the clothes hanger, scissors, the activities list, Alfredo's profession sign, the
backpack, the gate with the authorization sign, protest signs, the microphone and the marriage contract whose
close-up reveals the bride's name. Original art."""
import copy

import skia

from .gfx import INK, shape, rrect_path, ellipse_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


# =========================================================================== people
def _raio(c, look, p, dims, top, hip_y):
    """Beto's own style: a yellow lightning bolt on the shirt."""
    if p.get("back"):
        return
    shape(c, poly_path([(10, top + 40), (-30, top + 120), (0, top + 120), (-14, top + 190), (34, top + 100),
                        (6, top + 100), (22, top + 40)]), 0xFFD43B, w=4)


def _certinho(c, look, p, dims, top, hip_y):
    """Mom's choice: suspenders and a red bow tie."""
    if p.get("back"):
        return
    tw = dims[0]
    for sd in (-1, 1):
        c.drawLine(sd * tw * 0.28, top + 10, sd * tw * 0.22, hip_y, stroke(0x5C3B1E, 12))
    shape(c, poly_path([(0, top + 22), (-30, top + 6), (-30, top + 40)]), 0xE03131, w=4)
    shape(c, poly_path([(0, top + 22), (30, top + 6), (30, top + 40)]), 0xE03131, w=4)
    circle(c, 0, top + 22, 9, 0xC92A2A, w=3)


def looks(L):
    b = L["beto"]
    est = copy.copy(b)
    est.shirt, est.sleeve, est.pants, est.shoes = 0x212529, 0xE03131, 0x364FC7, 0xFFD43B
    est.fx = dict(b.fx, body=_raio)
    L["beto_estilo"] = est
    mae = copy.copy(b)
    mae.shirt, mae.sleeve, mae.pants, mae.shoes = 0xFFE3EC, 0xFFE3EC, 0xC8A27A, 0x5C3B1E
    mae.hair_style = "short"
    mae.fx = dict(b.fx, body=_certinho)
    L["beto_certinho"] = mae
    fc = copy.copy(L["filho"])
    fc.hair_style = "none"
    L["filho_careca"] = fc
    return L


# =========================================================================== breakfast
def prato(c, x, y, s=1.0, k=0.0):
    """Plate on the table. k 0 = pizza and a donut (Beto's pick), 1 = sad broccoli (mom's pick)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    shape(c, ellipse_path(0, 0, 170, 52), 0xF8F9FA, w=6)
    shape(c, ellipse_path(0, 0, 120, 34), 0xE9ECEF, w=3, k=0.0)
    if k < 0.5:
        shape(c, poly_path([(-110, -10), (-10, -90), (10, -10)]), 0xF59F00, w=5)          # pizza slice
        for px, py in ((-60, -30), (-25, -52), (-20, -25)):
            circle(c, px, py, 9, 0xE03131, w=2)
        shape(c, ellipse_path(70, -30, 56, 34), 0xF783AC, w=5)                          # donut
        c.drawOval(skia.Rect.MakeLTRB(55, -40, 85, -24), fill(0xF8F9FA))
        for k_ in range(5):
            c.drawLine(40 + k_ * 14, -50, 46 + k_ * 14, -44, stroke(0x74C0FC, 4))
    else:
        for bx in (-60, -10, 40):                                                     # broccoli
            c.drawLine(bx, -10, bx, -50, stroke(0x5C940D, 14))
            for dx, dy in ((-22, -60), (0, -78), (22, -60)):
                circle(c, bx + dx, dy, 24, 0x37B24D, w=4)
    c.restore()


# =========================================================================== hand-held things
def cabide(c, x, y):
    """Hanger with the bow-tie outfit mom picked."""
    c.save()
    c.translate(x, y - 40)
    c.drawLine(0, -110, 0, -150, stroke(INK, 6))
    c.drawArc(skia.Rect.MakeLTRB(-14, -170, 14, -140), 180, 200, False, stroke(INK, 6))
    c.drawLine(-90, -80, 0, -110, stroke(INK, 7))
    c.drawLine(90, -80, 0, -110, stroke(INK, 7))
    shape(c, rrect_path(-85, -85, 170, 170, 14), 0xFFE3EC, w=5)
    shape(c, poly_path([(0, -70), (-30, -86), (-30, -54)]), 0xE03131, w=4)
    shape(c, poly_path([(0, -70), (30, -86), (30, -54)]), 0xE03131, w=4)
    for sd in (-1, 1):
        c.drawLine(sd * 45, -84, sd * 38, 84, stroke(0x5C3B1E, 9))
    c.restore()


def tesoura(c, x, y):
    c.save()
    c.translate(x, y - 20)
    c.rotate(-30)
    for sd in (-1, 1):
        c.save()
        c.rotate(sd * 12)
        shape(c, poly_path([(-6, 0), (6, 0), (2, -110), (-2, -110)]), 0xCED4DA, w=4)
        c.restore()
        circle(c, sd * 18, 26, 16, 0xE03131, w=5)
    c.restore()


def lista(c, x, y):
    """Clipboard: the activities mom picked."""
    c.save()
    _unflip(c, x)
    c.translate(x, y - 90)
    c.rotate(-6)
    shape(c, rrect_path(-110, -130, 220, 260, 12), 0xC8A27A, w=5)
    shape(c, rrect_path(-95, -110, 190, 228, 6), 0xFFFFFF, w=3, k=0.0)
    shape(c, rrect_path(-40, -142, 80, 30, 8), 0x868E96, w=4)
    text(c, "AGENDA", 0, -72, 30, 0xE03131, name=FONT)
    for k_, it in enumerate(("PIANO", "BALÉ", "XADREZ", "LATIM")):
        c.drawRect(skia.Rect.MakeLTRB(-80, -46 + k_ * 40, -60, -26 + k_ * 40), stroke(INK, 3))
        c.drawLine(-78, -38 + k_ * 40, -70, -28 + k_ * 40, stroke(0x2F9E44, 4))
        c.drawLine(-70, -28 + k_ * 40, -56, -52 + k_ * 40, stroke(0x2F9E44, 4))
        text(c, it, 15, -28 + k_ * 40, 24, INK, name=FONT)
    c.restore()


def _unflip(c, x):
    """Held by a flipped character: mirror back so the writing reads right."""
    if c.getTotalMatrix().getScaleX() < 0:
        c.translate(x, 0)
        c.scale(-1, 1)
        c.translate(-x, 0)


def _placa(c, x, y, lines, col, tcol=INK, w_=None, size=34, stick=150):
    w_ = w_ or max(len(ln) for ln in lines) * size * 0.72 + 50
    h = 30 + size * 1.25 * len(lines)
    c.save()
    _unflip(c, x)
    c.drawLine(x, y + 20, x, y - stick, stroke(0x8B5A2B, 12))
    y -= stick - 150
    shape(c, rrect_path(x - w_ / 2, y - 150 - h, w_, h, 14), col, w=6)
    for k_, ln in enumerate(lines):
        text(c, ln, x, y - 150 - h + 15 + size * (1.0 + 1.25 * k_), size, tcol, name=FONT)
    c.restore()


def cartaz_f(lines, col=0xFFFFFF, tcol=INK, stick=60):
    """Prop factory: a protest sign on a stick, held up (a longer stick staggers it above its neighbours')."""
    def fn(c, x, y):
        _placa(c, x, y, lines, col, tcol, size=28, stick=stick)
    return fn


def profissao(c, x, y):
    """Alfredo's dad holds up the chosen future."""
    _placa(c, x, y, ["PROFISSÃO:", "CONTADOR"], 0xE7F5FF, 0x1864AB, size=42, stick=280)


def mochila(c, x, y):
    """A stuffed backpack carried in one hand, clothes poking out."""
    c.save()
    c.translate(x, y + 70)
    c.drawArc(skia.Rect.MakeLTRB(-40, -130, 40, -60), 180, 180, False, stroke(INK, 8))
    shape(c, rrect_path(-80, -100, 160, 170, 30), 0x1C7ED6, w=6)
    shape(c, rrect_path(-55, -10, 110, 60, 14), 0x4DABF7, w=4)
    shape(c, poly_path([(-50, -100), (-20, -140), (10, -100)]), 0xE03131, w=4)      # sock sticking out
    shape(c, poly_path([(10, -100), (50, -132), (60, -100)]), 0xFFD43B, w=4)
    c.restore()


def contrato(c, x, y):
    """The marriage contract held up by mom (name too small to read yet)."""
    c.save()
    _unflip(c, x)
    c.translate(x, y - 110)
    c.rotate(-4)
    shape(c, rrect_path(-120, -150, 240, 300, 10), 0xFFF9DB, w=5)
    text(c, "CONTRATO", 0, -100, 34, 0xC92A2A, name=FONT)
    text(c, "DE CASAMENTO", 0, -66, 26, 0xC92A2A, name=FONT)
    for k_ in range(5):
        c.drawLine(-90, -30 + k_ * 28, 90, -30 + k_ * 28, stroke(0xADB5BD, 5))
    circle(c, 60, 110, 26, 0xE03131, w=4)                                           # wax seal
    c.restore()


def contrato_big(c, x, y, s=1.0, r=0.0):
    """Full-screen close-up of the contract; r 0..1 reveals the bride's name."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-2)
    shape(c, rrect_path(-430, -560, 860, 1120, 20), 0xFFF9DB, w=9)
    text(c, "CONTRATO DE", 0, -440, 70, 0xC92A2A, name=FONT)
    text(c, "CASAMENTO", 0, -360, 84, 0xC92A2A, name=FONT)
    text(c, "NOIVO:", -230, -220, 44, 0x495057, name=FONT)
    text(c, "BETO", 60, -220, 64, INK, name=FONT)
    text(c, "NOIVA:", -230, -80, 44, 0x495057, name=FONT)
    if r > 0.02:
        k = min(1.0, r)
        c.save()
        c.translate(0, 30)
        c.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
        text(c, "DONA CREUZA", 0, 0, 104, 0xE03131, name=FONT)
        text(c, "(87 ANOS)", 0, 110, 84, 0xE03131, name=FONT)
        c.restore()
    else:
        shape(c, rrect_path(-300, -50, 600, 200, 20), 0x343A40, w=0, k=0.0)
        text(c, "???", 0, 90, 110, 0xFFFFFF, name=FONT)
    c.drawLine(-320, 300, 320, 300, stroke(INK, 5))
    text(c, "ASSINADO: MAMÃE", 0, 360, 44, 0x1864AB, name=FONT)
    circle(c, 300, 450, 60, 0xE03131, w=6)
    c.restore()


# =========================================================================== the gate
def portao(c, x, y, s=1.0):
    """The front gate with its sign: minors only go out with parents' authorization."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sx in (-330, 330):                                                          # posts
        shape(c, rrect_path(sx - 40, -720, 80, 720, 8), 0xADB5BD, w=7)
        circle(c, sx, -730, 34, 0xCED4DA, w=6)
    c.drawRect(skia.Rect.MakeLTRB(-290, -620, 290, -590), fill(0x343A40))
    c.drawRect(skia.Rect.MakeLTRB(-290, -60, 290, -30), fill(0x343A40))
    for k_ in range(12):                                                            # bars
        bx = -270 + k_ * 49
        c.drawLine(bx, -640, bx, -20, stroke(0x343A40, 12))
        shape(c, poly_path([(bx - 12, -640), (bx, -672), (bx + 12, -640)]), 0x343A40, w=3)
    shape(c, rrect_path(-30, -360, 60, 110, 10), 0xFFD43B, w=6)                    # padlock
    c.drawArc(skia.Rect.MakeLTRB(-22, -400, 22, -340), 180, 180, False, stroke(INK, 9))
    shape(c, rrect_path(-310, -560, 620, 190, 16), 0xFFF5F5, w=7)                  # the sign
    c.drawRect(skia.Rect.MakeLTRB(-310, -560, 310, -510), fill(0xE03131))
    text(c, "ATENÇÃO!", 0, -520, 38, 0xFFFFFF, name=FONT)
    text(c, "MENORES SÓ SAEM COM", 0, -460, 36, INK, name=FONT)
    text(c, "AUTORIZAÇÃO DOS PAIS", 0, -410, 36, 0xC92A2A, name=FONT)
    c.restore()


def microfone(c, x, y):
    c.save()
    c.translate(x, y - 20)
    c.rotate(-15)
    shape(c, rrect_path(-11, -10, 22, 100, 8), 0x343A40, w=4)
    circle(c, 0, -34, 30, 0x868E96, w=5)
    for k_ in range(3):
        c.drawLine(-20, -46 + k_ * 12, 20, -46 + k_ * 12, stroke(0x495057, 3))
    c.restore()


def balao(txt, color=0xD6336C):
    """Speech bubble; '|' splits lines. a 0..1 pops it in; side -1 puts the tail on the right."""
    lines = txt.split("|")

    def fn(c, x, y, s=1.0, a=1.0, side=1.0):
        if a <= 0.02:
            return
        k = min(1.0, a)
        c.save()
        c.translate(x, y)
        c.scale(s * k, s * k)
        wd = max(len(ln) for ln in lines) * 32 + 110
        h = 70 + 60 * len(lines)
        c.drawPath(poly_path([(-side * 30, h / 2 - 20), (-side * 90, h / 2 + 60), (-side * 80, h / 2 - 30)]), fill(0xFFFFFF))
        c.drawPath(poly_path([(-side * 30, h / 2 - 20), (-side * 90, h / 2 + 60), (-side * 80, h / 2 - 30)], close=False),
                   stroke(INK, 6))
        shape(c, rrect_path(-wd / 2, -h / 2, wd, h, 50), 0xFFFFFF, w=6, k=0.0)
        for j, ln in enumerate(lines):
            text(c, ln, 0, -h / 2 + 35 + 60 * j + 42, 50, color, name=FONT)
        c.restore()
    return fn
