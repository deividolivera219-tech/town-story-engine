"""Art for 'Nessa cidade, quem fazia perguntas era considerado burro!': the trophy, the stone statue of Alfredo the
'genius', the challenge banner and the impossible-question board on the stage, the cheat sheet Alfredo hides
behind his back (and its full-screen close-up), and the donkey-ears dunce sign. Original art."""
import skia

from . import pais_art as PI
from .gfx import INK, shape, rrect_path, poly_path, circle, fill, stroke, text

FONT = "Montserrat-900.ttf"


def trofeu(c, x, y):
    """A golden trophy held up."""
    c.save()
    c.translate(x, y - 20)
    shape(c, rrect_path(-50, 40, 100, 30, 6), 0x8B5A2B, w=5)
    shape(c, rrect_path(-14, -10, 28, 52, 4), 0xF2C230, w=4)
    shape(c, poly_path([(-70, -150), (70, -150), (50, -40), (0, -10), (-50, -40)]), 0xF2C230, w=6)
    for sd in (-1, 1):
        c.drawArc(skia.Rect.MakeLTRB(sd * 70 - 30, -140, sd * 70 + 30, -80), -90 if sd > 0 else 90, 180, False,
                  stroke(0xD9A21B, 10))
    text(c, "GÊNIO", 0, -86, 26, 0x8A6A10, name=FONT)
    c.restore()


def faixa(c, x, y, s=1.0):
    """Stage banner: the big challenge."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sx in (-420, 420):
        c.drawLine(sx, 0, sx, -980, stroke(0x8B5A2B, 16))
    shape(c, rrect_path(-460, -1000, 920, 170, 20), 0x5F3DC4, w=8)
    text(c, "GRANDE DESAFIO", 0, -925, 74, 0xFFD43B, name=FONT)
    text(c, "QUEM SABE DE VERDADE?", 0, -858, 46, 0xFFFFFF, name=FONT)
    c.restore()


def lousa(c, x, y, s=1.0, a=1.0):
    """The impossible question, on a big board."""
    if a <= 0.02:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * min(1.0, a), s * min(1.0, a))
    shape(c, rrect_path(-400, -300, 800, 600, 24), 0x2F5D45, w=10)
    text(c, "PERGUNTA:", 0, -200, 54, 0xFFD43B, name=FONT)
    for k, ln in enumerate(("POR QUE O CÉU", "É AZUL?")):
        text(c, ln, 0, -90 + k * 100, 82, 0xFFFFFF, name=FONT)
    text(c, "EXPLIQUE COM DETALHES", 0, 200, 40, 0xA5D8FF, name=FONT)
    c.restore()


def cola(c, x, y):
    """The cheat sheet peeking out behind Alfredo's back."""
    c.save()
    PI._unflip(c, x)
    c.translate(x, y - 40)
    c.rotate(12)
    shape(c, rrect_path(-70, -90, 140, 180, 6), 0xFFFFFF, w=5, k=0)
    text(c, "COLA", 0, -56, 30, 0xE03131, name=FONT)
    for k in range(4):
        c.drawLine(-50, -26 + k * 30, 50, -26 + k * 30, stroke(0x9AA0AA, 6))
    c.restore()


def cola_big(c, x, y, s=1.0):
    """Full-screen close-up of the cheat sheet: every 'answer' is a made-up excuse."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-3)
    shape(c, rrect_path(-420, -560, 840, 1120, 14), 0xFFFFFF, w=9)
    for k in range(14):
        c.drawLine(-420, -420 + k * 72, 420, -420 + k * 72, stroke(0xA5D8FF, 3))
    c.drawLine(-330, -560, -330, 560, stroke(0xFFA8A8, 4))
    text(c, "RESPOSTAS DO GÊNIO", 40, -460, 50, 0xE03131, name=FONT)
    lines = ["1. \"É COMPLICADO DEMAIS\"", "2. \"É FÁCIL DEMAIS\"", "3. \"PERGUNTA BURRA!\"",
             "4. COÇAR O QUEIXO", "5. OLHAR PRO CÉU", "6. SAIR CORRENDO"]
    for k, ln in enumerate(lines):
        text(c, ln, 40, -310 + k * 140, 46, 0x1C3D8F, name=FONT)
    c.restore()


def burro(c, x, y, s=1.0, a=1.0):
    """Dunce sign floating over Beto: 'BURRO!' with donkey ears."""
    if a <= 0.02:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * min(1.0, a), s * min(1.0, a))
    for sd in (-1, 1):
        shape(c, poly_path([(sd * 60, -40), (sd * 120, -190), (sd * 150, -30)]), 0x868E96, w=6)
        shape(c, poly_path([(sd * 80, -50), (sd * 118, -150), (sd * 132, -45)]), 0xFFC9C9, w=0, k=0.0)
    shape(c, rrect_path(-190, -60, 380, 110, 24), 0xE03131, w=7)
    text(c, "BURRO!", 0, 20, 70, 0xFFFFFF, name=FONT)
    c.restore()
