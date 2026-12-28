"""'Beto tem um gato que quer matar o Claude!' (Beto, his cat, Claude the helper robot).
Narration: ElevenLabs "Will - Deep, Smooth and Affectionate" (bounce/clips/gato/audio/el_raw.mp3, without the cat's
line), pauses trimmed and played 1.204x; the cat's line is the user's own recording (audio/gato_original.mp3,
0.30-5.60 s, untouched) inserted at the three places the script marks it. narracao_original.mp3 = both, in order.
The cat's mouth follows the loudness of the user's recording.

python -m toon2d.beto_voice gato        word timings (script.json made by hand from the two parts)
python -m toon2d.gato --check           check_*.jpg (one tile per shot)
python -m toon2d.gato                   out.mp4
"""
import json
import os
import subprocess
import sys
import time

import numpy as np
import skia

from . import character as ch
from . import scenes as S
from . import vingadores as V
from . import beto as BT
from . import cenarios as CN  # noqa: F401  (registers avenida, bairro, sala...)
from . import pensamentos as PS
from . import monstro as MS  # noqa: F401
from . import maejoao as MJ  # noqa: F401  (registers sala_casa)
from . import espirro as ES
from . import gato_art as GA
from .engine import Film, render
from .gfx import INK, shape, rrect_path, poly_path, fill, stroke, text
from .vingadores import REST, ARMS_UP, POINT, xclose, push, rule, pow_, name, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "gato")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
END, BLACK, LN = TM["duration"], TM["black"], TM["lines"]
SHOUT = [i for i, l in enumerate(LN) if l["text"].startswith("— CLAUDE")]
assert len(SHOUT) == 3


def w(i, k=0):
    return LN[i]["words"][k][1]


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [BLACK]
CAT_IN = [w(i) - 0.15 for i in SHOUT]          # where the cat's recording starts (its voice starts 0.14 s in)


def cat_env():
    """Loudness of the user's cat recording, 20 per second, 0..1 (drives the cat's mouth)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.30", "-to", "5.60", "-i",
                          os.path.join(CLIP, "audio", "gato_original.mp3"), "-ac", "1", "-ar", "16000", "-f", "s16le",
                          "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 800
    rms = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) + 1e-9 for i in range(0, len(x) - hop, hop)])
    db = 20 * np.log10(rms)
    return np.clip((db + 38) / 26, 0, 1)


ENV = cat_env()


def bt(c, s_, x, y, size, color):
    text(c, s_, x, y, size, color, name="Montserrat-900.ttf")


# =========================================================================== overlays (screen coords)
def analise(t0, t1):
    """Claude's analysis: thousands of possibilities, crossed out one by one; then JEALOUSY."""
    items = ["FOME?", "MEDO DE ROBÔ?", "ALERGIA A WI-FI?", "QUER O SOFÁ?", "NÃO GOSTA DE LARANJA?", "CIÚMES?"]

    def fn(c, t):
        u = min(1.0, (t - t0) / 0.25)
        c.save()
        c.translate(540, 900)
        c.scale(u, u)
        shape(c, rrect_path(-470, -560, 940, 1080, 30), 0x2A2420, w=10)
        c.drawRect(skia.Rect.MakeLTRB(-470, -560, 470, -450), fill(GA.ORANGE))
        bt(c, "ANALISANDO O GATO...", 0, -488, 50, 0xFFFFFF)
        n = int((t - t0) * 9) * 37 % 1000
        bt(c, "POSSIBILIDADES: %d.%03d" % (1 + int((t - t0) * 3), n), 0, -380, 40, 0xFFB27A)
        for j, it in enumerate(items):
            if t - t0 < 0.3 + j * 0.55:
                continue
            yy = -250 + j * 120
            last = j == len(items) - 1
            bt(c, it, -60, yy, 46, 0x7CF07C if last else 0xFFFFFF)
            if last:
                c.drawPath(poly_path([(330, yy - 30), (360, yy), (420, yy - 60)]), stroke(0x7CF07C, 14))
            else:
                c.drawLine(330, yy - 50, 410, yy + 10, stroke(0xE2453C, 12))
                c.drawLine(410, yy - 50, 330, yy + 10, stroke(0xE2453C, 12))
        c.restore()
    return (t0, t1, fn)


def ciumes(t0, t1):
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.2)
        c.save()
        c.translate(540, 820)
        c.scale(u, u)
        shape(c, rrect_path(-420, -170, 840, 340, 40), 0x3E8E41, w=10)
        bt(c, "RESULTADO:", 0, -70, 50, 0xFFFFFF)
        bt(c, "CIÚMES 100%", 0, 60, 96, 0xFFE58A)
        c.restore()
    return (t0, t1, fn)


def foto(t0, t1):
    """The photo Claude took: Beto smiling, the cat screaming."""
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.25)
        c.save()
        c.translate(540, 860)
        c.rotate(-4)
        c.scale(u, u)
        shape(c, rrect_path(-400, -470, 800, 900, 14), 0xFFFFFF, w=8)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-360, -430, 360, 230))
        S._vgrad(c, -360, -430, 360, 230, 0xF7E6CF, 0xE8D3AE)
        ch.draw(c, LOOKS["beto"], dict(ch.POSE, x=-60, y=420, s=1.25, expr="joy", armL=60, elbL=-120, armR=60,
                                        elbR=-120), t)
        GA.gato(c, -200, 160, 0.95, flip=1, mouth=1.0, eyes=1.0, angry=1.0, fur=1.0, ph=t)
        c.restore()
        bt(c, "FOTO DE FAMÍLIA", 0, 340, 54, INK)
        c.restore()
    return (t0, t1, fn)


def placar(t0, t1):
    def fn(c, t):
        u = min(1.0, (t - t0) / 0.25)
        c.save()
        c.translate(540, 360)
        c.scale(u, u)
        shape(c, rrect_path(-430, -120, 860, 240, 30), 0x2A2420, w=8)
        bt(c, "PROBLEMAS RESOLVIDOS: 999.999", 0, -20, 42, 0x7CF07C)
        bt(c, "GATO: 0", 0, 70, 56, 0xE2453C)
        c.restore()
    return (t0, t1, fn)


# =========================================================================== the film
LOOKS = dict(ES.LOOKS)


def build():
    f = Film(END, fps=30)
    BT._LOOKS.update(LOOKS)
    PEOPLE = ["beto", "e1", "e2", "e4", "e5", "e7", "e8", "homem", "senhora"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    bet = A["beto"]

    def put(a, t, x, y=G, **kw):
        kw.setdefault("hold", None)
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def hide(*aa, t):
        for a in aa:
            a.at(t, 0, x=-3000)

    cuts = []

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease", front=None):
        if t1 - t0 > 3.0:                                                      # too long: cut in closer halfway
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e, front)
            c2 = push(c1 or c0, 1.3)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e, None)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast), props=list(props), e=e, front=front)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def P(name_, fn, **base):
        p = f.prop(name_, fn, **dict(dict(x=-3000, y=G, s=1.0), **base))
        if "ph" in base:
            p.at(0, END, "lin", ph=END)
        return p

    CATK = dict(flip=1, mouth=0.0, eyes=0.0, angry=0.0, run=0.0, ph=0.0, tail=0.0, happy=0.0, fur=0.0)
    CLK = dict(flip=1, ph=0.0, mood=0.0, arms=0.0, work=0.0, scan=0.0, sad=0.0, run=0.0)
    gt = P("gato", GA.gato, z=30, **CATK)
    g2 = P("colo", GA.gato, z=420, **CATK)          # the cat in Beto's arms / on the counter (drawn in front)
    cl = P("claude", GA.claude, z=10, **CLK)
    c2 = P("claude2", GA.claude, z=10, **CLK)
    c3 = P("claude3", GA.claude, z=-200, **CLK)
    tl = P("tela", GA.tela_claude, z=-400)
    mc = P("mesa", GA.mesa_cafe, z=100, mess=0.0)
    mv = P("moveis", GA.moveis, z=-300, mess=0.0)
    qd = P("quadro", GA.quadro, z=-300, k=0.0)
    tj = P("tijolos", GA.tijolos, z=-300, k=0.0)
    car = P("carro", GA.carro_claude, z=50, ph=0.0)
    tg = P("tigela", GA.tigela, z=60)
    bq = P("brinquedos", GA.brinquedos, z=60, mess=0.0)
    cm = P("caminha", GA.caminha, z=40)

    def cat(t, x, y=G, s=1.0, p=None, **kw):
        p = p or gt
        p.at(t, 0, **dict({k: v for k, v in CATK.items() if k != "ph"}, x=x, y=y, s=s, **kw))
        (g2 if p is gt else gt).at(t, 0, x=-3000)

    def bot(p, t, x, y=G, s=1.0, **kw):
        p.at(t, 0, **dict({k: v for k, v in CLK.items() if k != "ph"}, x=x, y=y, s=s, **kw))

    def off(*pp, t):
        for p in pp:
            p.at(t, 0, x=-3000)

    def chead(x, y=G, s=1.0, flip=1):
        """Camera on the cat's head."""
        return (x + 140 * s * flip, y - 300 * s, 3.0 / s)

    def shout(i, p=None):
        """The cat's line (the user's recording): wide eyes, fur up, mouth following the recording's loudness."""
        p = p or gt
        t0 = CAT_IN[i]
        p.at(t0 - 0.2, 0.15, "back", eyes=1.0, angry=1.0, fur=1.0)
        for k, v in enumerate(ENV):
            p.at(t0 + k * 0.05, 0.05, "lin", mouth=float(v))
        p.at(t0 + len(ENV) * 0.05, 0.1, mouth=0.0)
        f.shake(t0 + 0.2, 0.5, 26)
        f.punch(t0 + 0.15)

    def chase(p, t0, t1, x1):
        p.at(t0, t1 - t0, "lin", x=x1)

    # ===================================================================== 1. Claude does everything (0 .. 12.07)
    t = 0.0
    bot(cl, t, -300, G - 300, 1.0, mood=1.0, run=1.0)
    chase(cl, t, w(0, 7) - 0.12, 1300)
    bot(c2, t, 1300, G - 900, 0.7, flip=-1, mood=1.0, run=1.0)
    chase(c2, t, w(0, 7) - 0.12, -300)
    bot(c3, t, 200, G - 1300, 0.5, mood=1.0, arms=1.0)
    c3.at(t, w(0, 7), "lin", x=900)
    for n, x in (("e1", 200), ("e8", 860)):
        put(A[n], t, x, G + 60, expr="joy", flip=(1 if x < 540 else -1), looky=-0.8, **ARMS_UP)
    sh(t, w(0, 7) - 0.12, "avenida", (540, G - 900, 0.7), (540, G - 900, 0.76), cast=["e1", "e8"],
       props=["claude", "claude2", "claude3"])
    ui(rule(0.05, B1[0], "CLAUDE: UMA INTELIGÊNCIA ARTIFICIAL QUE FAZ QUALQUER COISA!"))
    sfx((0.1, "whoosh", 0.8), (0.4, "fiiiu", 0.5), (1.2, "whoosh", 0.6))
    t = w(0, 7) - 0.12
    hide(A["e1"], A["e8"], t=t)
    off(c2, c3, t=t)
    bot(cl, t, 540, G, 1.2, mood=1.0, arms=1.0)
    f.effect(t + 0.1, "sparkle", 1.0, x=540, y=G - 650, s=1.4)
    sh(t, B1[0], "avenida", (540, G - 560, 1.25), (540, G - 560, 1.35), props=["claude"])
    sfx((t + 0.1, "sparkle", 0.7))
    t = B0[1]                                                                  # builds houses
    bot(cl, t, 250, G, 0.9, work=1.0, mood=1.0, flip=1)
    tj.at(t, 0, x=700, y=G, s=0.8, k=0.0)
    tj.at(t, w(1, 2) - t - 0.2, "lin", k=1.0)
    sh(t, w(1, 2) - 0.12, "bairro", (500, G - 520, 0.95), (500, G - 520, 1.0), props=["claude", "tijolos"])
    ui(pow_(t + 0.1, w(1, 2) - 0.12, "CASAS!"))
    sfx((t + 0.2, "thud", 0.4), (t + 0.5, "thud", 0.4), (t + 0.8, "ding", 0.5))
    t = w(1, 2) - 0.12                                                         # cooks
    off(tj, t=t)
    bot(cl, t, 540, G - 40, 1.0, work=1.0, mood=1.0)
    mc.at(t, 0, x=540, y=G + 200, s=1.0, mess=0.0)
    sh(t, w(1, 4) - 0.12, "kitchen", (540, G - 520, 1.15), (540, G - 520, 1.2), props=["claude", "mesa"])
    ui(pow_(t + 0.1, w(1, 4) - 0.12, "COMIDA!"))
    sfx((t + 0.1, "pop", 0.5))
    t = w(1, 4) - 0.12                                                         # drives
    off(cl, mc, t=t)
    car.at(t, 0, x=-200, y=G + 60, s=1.6)
    car.at(t, w(1, 9) - t, "lin", x=1250)
    sh(t, w(1, 9) - 0.12, "avenida", (540, G - 500, 1.0), (540, G - 500, 1.03), props=["carro"])
    ui(pow_(t + 0.1, w(1, 9) - 0.12, "CARROS!"))
    f.effect(t + 0.3, "speed", 1.0, x=300, y=G - 200, s=1.0)
    sfx((t + 0.1, "fiiiu", 0.6))
    t = w(1, 9) - 0.12                                                         # solves problems
    off(car, t=t)
    qd.at(t, 0, x=640, y=G, s=1.0, k=0.0)
    qd.at(t + 0.3, B1[1] - t - 0.4, "lin", k=4.0)
    bot(cl, t, 180, G, 0.9, scan=1.0, mood=1.0)
    sh(t, B1[1], "sala", (520, G - 560, 0.9), (520, G - 560, 0.95), props=["claude", "quadro"])
    sfx((t + 0.4, "ding", 0.4), (t + 0.9, "ding", 0.4), (t + 1.4, "ding", 0.4), (t + 1.9, "ding", 0.5))
    off(qd, t=B1[1])
    t = B0[2]                                                                  # everyone depends on him
    for n, x, ex in (("e4", 220, "joy"), ("homem", 820, "happy")):
        put(A[n], t, x, G + 40, expr=ex, flip=(1 if x < 540 else -1), lookx=(0.6 if x < 540 else -0.6))
    bot(cl, t, 520, G - 20, 0.85, mood=1.0, arms=1.0)
    sh(t, B1[2], "avenida", (540, G - 560, 0.95), (540, G - 560, 1.0), cast=["e4", "homem"], props=["claude"])
    ui(rule(t + 0.05, B1[2], "TODO MUNDO USA O CLAUDE!"))
    hide(A["e4"], A["homem"], t=B1[2])

    # ===================================================================== 2. the cat (14.25 .. 31.56)
    t = B0[3]
    off(cl, t=t)
    cat(t, 400, G, 1.0, tail=0.5)
    sh(t, w(3, 5) - 0.12, "sala_casa", (540, G - 420, 1.2), (540, G - 420, 1.26), props=["gato", "colo"])
    ui(tag(t + 0.05, w(3, 5) - 0.12, "UM GATO..."))
    sfx((t + 0.1, "pop", 0.3))
    t = w(3, 5) - 0.12
    cat(t, 400, G, 1.0, angry=1.0)
    sh(t, B1[3], "sala_casa", chead(400), push(chead(400), 1.08), props=["gato", "colo"])
    ui(rule(t + 0.05, B1[3], "QUE ODIAVA O CLAUDE!"))
    sfx((t + 0.1, "fiiiu_down", 0.5))
    t = B0[4]                                                                  # Claude on the wall screen
    cat(t, 200, G, 0.9, flip=1)
    tl.at(t, 0, x=760, y=G - 380, s=1.0)
    sh(t, w(4, 4) - 0.12, "sala_casa", (540, G - 520, 0.95), (540, G - 520, 1.0), props=["gato", "tela"])
    sfx((t + 0.2, "beep", 0.4))
    t = w(4, 4) - 0.12
    cat(t, 200, G, 0.9, flip=1)
    gt.at(t + 0.3, 0.12, "back", eyes=1.0, angry=1.0, fur=1.0)
    sh(t, B1[4], "sala_casa", chead(200, s=0.9), push(chead(200, s=0.9), 1.15), props=["gato", "colo"], e="out")
    ui(rule(t + 0.05, B1[4], "SEMPRE QUE VÊ O CLAUDE, ELE AMEAÇA!"))
    sfx((t + 0.3, "boing", 0.5))
    t = B0[5]                                                                  # 1st scream (user's recording)
    cat(t, 200, G, 0.9, flip=1, eyes=1.0, angry=1.0, fur=1.0)
    shout(0)
    mid = t + 2.4
    sh(t, mid, "sala_casa", (480, G - 400, 1.0), chead(200, s=0.9), props=["gato", "tela"], e="out")
    sh(mid, B1[5], "sala_casa", chead(200, s=0.9), push(chead(200, s=0.9), 1.35), props=["gato", "colo"], e="lin")
    t = B0[6]                                                                  # nobody knew why
    off(gt, t=t)
    tl.at(t, 0, x=540, y=G - 200, s=1.6)
    sh(t, B1[6], "sala_casa", (540, G - 560, 1.25), (540, G - 560, 1.3), props=["tela"])
    ui(pow_(t + 0.2, B1[6], "POR QUÊ?"))
    sfx((t + 0.2, "crickets", 0.5))
    t = B0[7]                                                                  # Beto, used to it
    tl.at(t, 0, x=900, y=G - 380, s=1.0)
    put(bet, t, 420, G + 20, expr="smile", flip=1, armL=40, elbL=-110, armR=150, elbR=120)
    cat(t, 760, G + 40, 0.8, flip=1, angry=1.0)
    sh(t, w(7, 6) - 0.12, "sala_casa", (560, G - 520, 1.0), (560, G - 520, 1.05), cast=["beto"],
       props=["gato", "tela"])
    ui(name(w(7, 4) - 0.1, w(7, 6) + 0.3, "BETO"))
    sfx((w(7, 4), "ding", 0.5))
    t = w(7, 6) - 0.12
    put(bet, t, 540, G, expr="smug", armL=60, elbL=-120, armR=60, elbR=-120)
    sh(t, B1[7], "sala_casa", (540, G - 520, 1.6), (540, G - 520, 1.7), cast=["beto"])
    ui(tag(t + 0.05, B1[7], "\"ELE É ASSIM MESMO...\""))
    off(tl, t=B1[7])

    # ===================================================================== 3. breakfast (35.76 .. 57.36)
    t = B0[8]
    put(bet, t, 200, G + 20, expr="happy", flip=1, **POINT)
    bet.talk(t + 0.1, B1[8] - 0.3)
    bot(cl, t, 700, G - 40, 1.0, mood=1.0, flip=-1)
    mc.at(t, 0, x=700, y=G + 200, s=1.0, mess=0.0)
    sh(t, B1[8], "kitchen", (480, G - 520, 0.95), (480, G - 520, 1.0), cast=["beto"], props=["claude", "mesa"])
    ui(tag(t + 0.05, B1[8], "\"CLAUDE, FAZ MEU CAFÉ?\""))
    t = B0[9]
    hide(bet, t=t)
    bot(cl, t, 540, G - 40, 1.0, mood=1.0, work=1.0)
    f.effect(t + 0.4, "sparkle", 1.0, x=380, y=G - 230, s=1.0)
    sh(t, w(9, 5) - 0.12, "kitchen", (540, G - 520, 1.2), (540, G - 520, 1.26), props=["claude", "mesa"])
    ui(pow_(t + 0.1, w(9, 5) - 0.12, "PERFEITO!"))
    sfx((t + 0.4, "sparkle", 0.5))
    t = w(9, 5) - 0.12                                                         # the cat walks in
    cat(t, -200, G + 60, 0.9, flip=1, run=1.0)
    gt.at(t, 1.2, "lin", x=150)
    gt.at(t + 1.2, 0, run=0.0)
    sh(t, B1[9], "kitchen", (400, G - 520, 0.95), (420, G - 520, 1.0), props=["claude", "mesa", "gato"])
    sfx((t + 0.2, "step_concrete", 0.3), (t + 0.6, "step_concrete", 0.3))
    t = B0[10]                                                                 # stares, eyes wide
    cat(t, 150, G + 60, 0.9, flip=1, angry=0.6)
    gt.at(w(10, 5), 0.12, "back", eyes=1.0, angry=1.0, fur=1.0)
    sh(t, B1[10], "kitchen", chead(150, G + 60, 0.9), push(chead(150, G + 60, 0.9), 1.2), props=["gato", "colo"], e="lin")
    ui(ES.suspense(t, B1[10]))
    sfx((w(10, 5), "boing", 0.5))
    t = B0[11]                                                                 # 2nd scream
    cat(t, 150, G + 60, 0.9, flip=1, eyes=1.0, angry=1.0, fur=1.0)
    shout(1)
    mid = t + 2.5
    sh(t, mid, "kitchen", (380, G - 480, 0.9), chead(150, G + 60, 0.9), props=["claude", "mesa", "gato"], e="out")
    sh(mid, B1[11], "kitchen", chead(150, G + 60, 0.9), push(chead(150, G + 60, 0.9), 1.4), props=["gato", "colo"],
       e="lin")
    t = B0[12]                                                                 # Claude keeps cooking calmly
    bot(cl, t, 540, G - 40, 1.0, mood=1.0, work=1.0)
    sh(t, w(12, 7) - 0.12, "kitchen", (540, G - 620, 1.5), (540, G - 620, 1.6), props=["claude", "mesa"])
    ui(tag(t + 0.05, w(12, 7) - 0.12, "CALMO E PRESTATIVO"))
    t = w(12, 7) - 0.12                                                        # the cat wrecks the kitchen
    cat(t, 250, G - 40, 0.8, p=g2, flip=1, eyes=1.0, angry=1.0, fur=1.0, run=1.0)
    g2.at(t, 0.8, "lin", x=800)
    g2.at(t + 0.8, 0.3, "back", y=G + 60)
    mc.at(t + 0.5, 0, mess=1.0)
    bot(cl, t, 300, G - 40, 0.9, mood=1.0, work=1.0, flip=-1)
    sh(t, B1[12], "kitchen", (560, G - 520, 0.9), (560, G - 520, 0.95), props=["claude", "mesa", "colo"])
    ui(pow_(t + 0.5, B1[12], "CRASH!"))
    f.shake(t + 0.5, 0.4, 22)
    sfx((t + 0.5, "metal", 0.7), (t + 0.7, "hit_soft", 0.7), (t + 1.0, "boing", 0.4))
    off(mc, t=B1[12])

    # ===================================================================== 4. the house (57.36 .. 64.86)
    t = B0[13]
    off(gt, g2, t=t)
    mv.at(t, 0, x=640, y=G, s=1.0, mess=1.0)
    put(bet, t, 160, G + 40, expr="worried", flip=1, **POINT)
    bet.talk(t + 0.1, t + 1.3)
    bot(cl, t, 560, G - 40, 0.9, mood=1.0, work=1.0)
    mv.at(t + 1.6, 0, mess=0.0)
    f.effect(t + 1.6, "sparkle", 1.0, x=640, y=G - 400, s=1.5)
    sh(t, B1[13], "sala_casa", (540, G - 560, 0.9), (540, G - 560, 0.95), cast=["beto"], props=["claude", "moveis"])
    ui(tag(t + 0.05, B1[13], "\"CLAUDE, ARRUMA A CASA!\""), pow_(t + 1.7, B1[13], "IMPECÁVEL!"))
    sfx((t + 1.0, "whoosh", 0.6), (t + 1.6, "sparkle", 0.7))
    hide(bet, t=B1[13])
    t = B0[14]                                                                 # the cat waits... and knocks it all down
    bot(cl, t, 300, G - 40, 0.85, mood=1.0, arms=1.0)
    cl.at(w(14, 6), 0.6, "lin", x=-300)
    cat(t, 1000, G + 60, 0.85, flip=-1, angry=1.0, eyes=0.0)
    sh(t, w(14, 7) - 0.12, "sala_casa", (640, G - 560, 0.9), (640, G - 560, 0.95), props=["claude", "moveis", "gato"])
    ui(tag(t + 0.05, w(14, 7) - 0.12, "O GATO ESPERA..."))
    t = w(14, 7) - 0.12
    cat(t, 1000, G + 60, 0.85, flip=-1, eyes=1.0, angry=1.0, fur=1.0, run=1.0)
    gt.at(t, 0.5, "lin", x=500)
    mv.at(t + 0.4, 0, mess=1.0)
    gt.at(t + 0.5, 0, run=0.0, happy=1.0)
    sh(t, B1[14], "sala_casa", (600, G - 560, 0.9), (600, G - 560, 0.95), props=["moveis", "gato"])
    ui(pow_(t + 0.45, B1[14], "CABRUM!"))
    f.shake(t + 0.4, 0.5, 30)
    sfx((t + 0.4, "boom", 0.6), (t + 0.5, "metal_heavy", 0.5), (t + 0.7, "hit_soft", 0.6))

    # ===================================================================== 5. babysitting (64.86 .. 79.44)
    t = B0[15]
    off(gt, mv, t=t)
    put(bet, t, 400, G + 20, expr="smile", flip=1, armR=150, elbR=120)
    bet.walk(t + 1.8, B1[15], -200)
    bot(cl, t, 760, G - 40, 0.9, mood=1.0, arms=1.0, flip=-1)
    sh(t, B1[15], "house_simple", (560, G - 520, 0.95), (600, G - 520, 1.0), cast=["beto"], props=["claude"])
    ui(tag(t + 0.05, B1[15], "\"CUIDA DO GATO, CLAUDE!\""))
    sfx((B1[15] - 0.3, "door_close", 0.6))
    hide(bet, t=B1[15])
    t = B0[16]                                                                 # food, toys, a bed
    bot(cl, t, 270, G - 40, 0.85, mood=1.0, work=1.0)
    tg.at(t + 0.4, 0, x=440, y=G + 80, s=1.0)
    bq.at(t + 1.2, 0, x=660, y=G + 60, s=1.0, mess=0.0)
    cm.at(t + 2.0, 0, x=830, y=G + 160, s=0.9)
    sh(t, B1[16], "sala_casa", (600, G - 480, 0.85), (600, G - 480, 0.9), props=["claude", "tigela", "brinquedos",
                                                                              "caminha"])
    for k_ in range(3):
        f.effect(t + 0.4 + k_ * 0.8, "sparkle", 0.8, x=440 + k_ * 195, y=G - 100, s=0.9)
        sfx((t + 0.4 + k_ * 0.8, "pop", 0.5))
    ui(tag(t + 2.1, B1[16], "TUDO PERFEITO!"))
    t = B0[17]                                                                 # furious
    off(tg, bq, cm, t=t)
    cat(t, 420, G, 1.0, flip=1, eyes=1.0, angry=1.0, fur=1.0)
    sh(t, B1[17], "sala_casa", chead(420), push(chead(420), 1.2), props=["gato", "colo"], e="out")
    ui(pow_(t + 0.1, B1[17], "GRRRR!"))
    sfx((t + 0.1, "roar", 0.4))
    t = B0[18]                                                                 # the chase
    bot(cl, t, 300, G - 40, 0.8, mood=1.0, run=1.0, flip=1)
    cat(t, -150, G + 60, 0.85, flip=1, eyes=1.0, angry=1.0, fur=1.0, run=1.0)
    gt.at(t, 0, mouth=0.7)
    mid = w(18, 6) - 0.12
    chase(cl, t, mid, 1400)
    chase(gt, t, mid, 1000)
    sh(t, mid, "sala_casa", (300, G - 520, 0.9), (900, G - 520, 0.9), props=["claude", "gato", "colo"], e="lin")
    ui(pow_(t + 0.2, mid, "MIAAAU!"))
    f.effect(t + 0.3, "speed", 1.0, x=500, y=G - 300, s=1.0)
    sfx((t + 0.1, "fiiiu", 0.6), (t + 0.6, "boing", 0.4))
    bot(cl, mid, 1400, G - 40, 0.8, mood=1.0, run=1.0, flip=-1)
    cat(mid, 1700, G + 60, 0.85, flip=-1, eyes=1.0, angry=1.0, fur=1.0, run=1.0, mouth=0.7)
    chase(cl, mid, B1[18], -300)
    chase(gt, mid, B1[18], 200)
    sh(mid, B1[18], "corredor_casa", (900, G - 520, 0.9), (300, G - 520, 0.9), props=["claude", "gato", "colo"], e="lin")
    ui(pow_(mid + 0.1, B1[18], "SEM PARAR!"))
    sfx((mid + 0.1, "whoosh", 0.6), (mid + 0.8, "hit_soft", 0.5))
    gt.at(B1[18], 0, mouth=0.0, run=0.0)

    # ===================================================================== 6. the investigation (79.44 .. 89.10)
    t = B0[19]
    bot(cl, t, 300, G - 40, 0.9, scan=1.0, flip=1)
    cat(t, 760, G + 60, 0.8, flip=-1, angry=1.0)
    sh(t, B1[19], "sala_casa", (540, G - 520, 0.95), (540, G - 520, 1.0), props=["claude", "gato", "colo"])
    ui(tag(t + 0.05, B1[19], "POR QUE ELE ME ODEIA?"), ES.suspense(t, B1[19]))
    sfx((t + 0.2, "beep", 0.5), (t + 0.8, "beep", 0.5))
    t = B0[20]
    off(gt, t=t)
    bot(cl, t, 540, G - 40, 1.0, scan=1.0)
    sh(t, B1[20], "sala_casa", (540, G - 560, 1.2), (540, G - 560, 1.3), props=["claude"])
    ui(analise(t, B1[20]), ES.suspense(t, B1[20]))
    sfx((t + 0.3, "tick", 0.5), (t + 0.85, "tick", 0.5), (t + 1.4, "tick", 0.5), (t + 1.95, "tick", 0.5),
        (t + 2.5, "tick", 0.5), (t + 3.05, "ding", 0.8))
    t = B0[21]                                                                 # jealous!
    cat(t, 400, G, 1.0, flip=1, angry=1.0)
    sh(t, B1[21], "sala_casa", chead(400), push(chead(400), 1.1), props=["gato", "colo"])
    ui(ciumes(t, B1[21]))
    sfx((t + 0.05, "boom", 0.6))

    # ===================================================================== 7. why (89.10 .. 101.04)
    t = B0[22]                                                                 # Beto with Claude all the time
    put(bet, t, 300, G + 20, expr="joy", flip=1, **ARMS_UP)
    bet.talk(t + 0.2, t + 2.0)
    bot(cl, t, 700, G - 40, 0.9, mood=1.0, arms=1.0, flip=-1)
    cat(t, 980, G + 80, 0.7, flip=-1, eyes=0.0)
    gt.at(t, 0, angry=0.0)
    sh(t, w(22, 9) - 0.12, "sala_casa", (640, G - 520, 0.9), (640, G - 520, 0.95), cast=["beto"],
       props=["claude", "gato", "colo"])
    ui(ES.flashback(t, B1[22]))
    sfx((t + 0.2, "laugh_crowd", 0.3))
    t = w(22, 9) - 0.12                                                        # the cat, alone and sad
    cat(t, 400, G, 1.0, flip=1)
    sh(t, B1[22], "sala_casa", chead(400), push(chead(400), 1.06), props=["gato", "colo"])
    ui(rule(t + 0.05, B1[22], "O GATO NÃO QUER DIVIDIR O BETO!"))
    f.effect(t + 0.3, "sweat", B1[22] - t - 0.3, x=540, y=G - 360, s=1.0)
    sfx((t + 0.2, "sad", 0.5))
    off(cl, t=B1[22])
    t = B0[23]                                                                 # Beto hugs the cat
    put(bet, t, 540, G, expr="joy", armL=60, elbL=-120, armR=60, elbR=-120)
    cat(t, 330, G - 150, 0.55, p=g2, flip=1, happy=1.0)
    f.effect(t + 0.4, "hearts", 1.5, x=540, y=G - 520, s=1.2)
    sh(t, B1[23], "sala_casa", (540, G - 460, 1.3), (540, G - 460, 1.4), cast=["beto"], props=["gato", "colo"])
    ui(tag(t + 0.05, B1[23], "SÓ PRA VOCÊ!"))
    sfx((t + 0.4, "sparkle", 0.6))
    t = B0[24]                                                                 # peace
    put(bet, t, 540, G, expr="joy", armL=60, elbL=-120, armR=60, elbR=-120)
    cat(t, 330, G - 150, 0.55, p=g2, flip=1, happy=1.0)
    f.effect(t + 0.2, "hearts", 1.5, x=480, y=G - 520, s=1.0)
    sh(t, B1[24], "sala_casa", (500, G - 380, 2.0), (500, G - 380, 2.15), cast=["beto"], props=["gato", "colo"])
    ui(pow_(t + 0.2, B1[24], "PRRRR..."))

    # ===================================================================== 8. the photo (101.04 .. end)
    t = B0[25]
    put(bet, t, 360, G, expr="joy", flip=1, armL=60, elbL=-120, armR=60, elbR=-120)
    cat(t, 150, G - 150, 0.55, p=g2, flip=1, happy=1.0)
    bot(cl, t, 820, G - 40, 0.9, mood=1.0, arms=0.6, flip=-1)
    bet.talk(t + 0.2, B1[25] - 0.3)
    sh(t, B1[25], "sala_casa", (580, G - 520, 0.95), (580, G - 520, 1.0), cast=["beto"], props=["gato", "colo", "claude"])
    ui(tag(t + 0.05, B1[25], "\"CLAUDE, TIRA UMA FOTO?\""))
    t = B0[26]                                                                 # the cat looks at Claude...
    put(bet, t, 360, G, expr="joy", flip=1, armL=60, elbL=-120, armR=60, elbR=-120)
    cat(t, 150, G - 150, 0.55, p=g2, flip=1, happy=1.0)
    g2.at(w(26, 2), 0, happy=0.0)
    g2.at(w(26, 6), 0.15, "back", eyes=1.0, angry=1.0, fur=1.0)
    sh(t, B1[26], "sala_casa", chead(150, G - 150, 0.55), push(chead(150, G - 150, 0.55), 1.25), props=["gato", "colo"],
       cast=["beto"], e="lin")
    ui(ES.suspense(t, B1[26]))
    sfx((w(26, 6), "boing", 0.5))
    t = B0[27]                                                                 # 3rd scream: the photo
    cat(t, 150, G - 150, 0.55, p=g2, flip=1, eyes=1.0, angry=1.0, fur=1.0)
    shout(2, g2)
    mid = t + 2.6
    sh(t, mid, "sala_casa", (560, G - 480, 1.0), chead(150, G - 150, 0.55), cast=["beto"], props=["gato", "colo", "claude"],
       e="out")
    sh(mid, B1[27], "sala_casa", chead(150, G - 150, 0.55), push(chead(150, G - 150, 0.55), 1.4), cast=["beto"],
       props=["gato", "colo"], e="lin")
    ui(foto(B1[27] - 0.55, B1[27]), ES.flash(B1[27] - 0.6, 0.3))
    sfx((B1[27] - 0.6, "camera", 0.8))
    t = B0[28]                                                                 # the photo, Claude defeated
    bot(cl, t, 540, G - 40, 1.0, sad=1.0)
    sh(t, w(28, 8) - 0.12, "sala_casa", (540, G - 560, 1.0), (540, G - 560, 1.05), props=["claude"])
    ui(foto(t, w(28, 8) - 0.12))
    t = w(28, 8) - 0.12
    bot(cl, t, 540, G - 40, 1.0, sad=1.0)
    sh(t, B1[28], "sala_casa", (540, G - 560, 1.3), (540, G - 560, 1.4), props=["claude"])
    ui(placar(t, B1[28]))
    sfx((t + 0.1, "sad", 0.6))
    t = B0[29]
    bot(cl, t, 300, G - 40, 0.85, sad=1.0, flip=1)
    put(bet, t, 760, G, expr="joy", flip=-1, armL=60, elbL=-120, armR=60, elbR=-120)
    cat(t, 950, G - 150, 0.55, p=g2, flip=-1, happy=1.0)
    sh(t, BLACK, "sala_casa", (560, G - 520, 0.95), (560, G - 520, 1.02), cast=["beto"], props=["claude", "gato", "colo"])
    ui(pow_(t + 0.2, BLACK, "GATO 1 X 0 CLAUDE"))
    sfx((t + 0.2, "powerdown", 0.6))
    ui((BLACK, END + 1, lambda c, tt: c.drawRect(skia.Rect.MakeWH(1080, 1920), fill(0x000000))),
       rule(BLACK + 0.05, END + 1, "NEM O CLAUDE VENCE ESSE GATO!"))

    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0, "light"), (B0[3], "epic"), (B0[8], "light"), (B0[12], "epic"), (B0[15], "light"),
            (B0[17], "epic"), (B0[19], "dark"), (B0[22], "soft"), (B0[26], "epic"), (B0[28], "soft")]


def make_music(path, dur):
    V.SECTIONS = SECTIONS
    V.make_music(path, dur)


def check(film):
    PS.CLIP = CLIP
    PS.check(film)


def main():
    film = build()
    if "--check" in sys.argv:
        check(film)
        return
    assert not [1 for a, b in film.cuts if b - a > 3.0]
    fdir = os.path.join(CLIP, "frames")
    if os.path.isdir(fdir):
        for x in os.listdir(fdir):
            os.remove(os.path.join(fdir, x))
    t0 = time.time()
    film.frame_ext = "jpg"
    n = render(film, fdir)
    print("drew %d frames in %.0fs" % (n, time.time() - t0), flush=True)
    make_music(os.path.join(CLIP, "audio", "music.wav"), film.duration)
    json.dump(sorted(s for s in film.sfx if s[2] > 0), open(os.path.join(CLIP, "sfx.json"), "w"))
    env = dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "22"))
    subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % film.duration], cwd=CLIP,
                   check=True, env=env)
    out = os.path.join(CLIP, "out.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(film.fps), "-i", os.path.join(fdir, "%04d.jpg"),
                    "-i", os.path.join(CLIP, "audio", "final_audio.wav"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("done ->", out, "total %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
