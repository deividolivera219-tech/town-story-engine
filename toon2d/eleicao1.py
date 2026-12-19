"""'Eleição: quem ganha vira prefeito', part 1 of 3. Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".

python -m toon2d.nariz_voice eleicao1 && python -m toon2d.beto_voice eleicao1      word timings
python -m toon2d.eleicao1 --check                                            check_*.jpg
python -m toon2d.eleicao1                                                    out.mp4
"""
import json
import os
import subprocess
import sys
import time

import skia

from . import scenes as S
from . import scenes3  # noqa: F401
from . import maejoao  # noqa: F401
from . import monstro  # noqa: F401
from . import heroes  # noqa: F401
from . import library  # noqa: F401  (glow, flash, coins fx)
from . import vingadores as V
from . import cenarios as CN  # noqa: F401
from . import pensamentos as PS
from . import espirro as ES
from . import porta as PT  # noqa: F401
from . import amor_art as AA
from . import nome_art as NA
from . import alfredo_art as AL
from . import predio_art as PA
from . import queda_art as QA
from . import raiva_art as RA
from . import feio_art as FA
from . import clone_art as KA
from . import pais_art as PI
from . import pombo_art as PB
from . import troca_art as TA
from . import eleicao_art as EA
from . import gato_art as GA
from . import sofa_art as SO
from . import preso_art as PR
from . import velho_art as VA
from . import bonzinho_art as BZ
from . import clone_art as CA
from .gfx import text
from .engine import Film, render
from .vingadores import REST, ARMS_UP, FISTS, POINT, SHRUG, PLEAD, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "eleicao1")
G = S.FLOOR

TM = json.load(open(os.path.join(CLIP, "audio", "timings.json"), encoding="utf8"))
BLACK, LN = TM["black"], TM["lines"]
END = TM["duration"] + 3.5                                                  # stay under 2:02


def _k(i, key):
    if isinstance(key, int):
        return key if key >= 0 else len(LN[i]["words"]) + key
    for k, (w_, s_, e_) in enumerate(LN[i]["words"]):
        if w_.lower().strip('.,!?…":—') == key:
            return k
    raise KeyError((i, key))


def w(i, key=0):
    return LN[i]["words"][_k(i, key)][1]


B0 = [0.0] + [w(i) - 0.12 for i in range(1, len(LN))]
B1 = B0[1:] + [BLACK]
LOOKS = PI.looks(FA.looks(AL.looks(PA.looks(dict(ES.LOOKS)))))
HOLD = dict(armR=40, elbR=95)
SIGN = dict(armR=150, elbR=10)                                              # sign raised over the head
LIE = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10, y=G + 80, expr="dizzy")




RED, NAVY, PURP = 0xE03131, 0x1B2A4A, 0x7048E8
TAGCOL = dict(BETO=RED, ALFREDO=NAVY)


def build():
    f = Film(END, fps=30)
    PEOPLE = ["beto", "alfredo", "diretora", "mae_beto", "pai", "empresario", "chef", "lucas", "senhora", "homem",
              "policial", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]
    A = {n: f.actor(n, LOOKS[n], x=-3000, y=G) for n in PEOPLE}
    H = {n: LOOKS[n].height for n in PEOPLE}

    def put(n, t, x, y=G, s=1.0, **kw):
        kw.setdefault("hold", None)
        kw.setdefault("z", 0)
        A[n].at(t, 0, **dict(REST, x=x, y=y, s=s, **kw))

    cuts = []
    cam = [(540, G - 400, 1.0)]

    def sh(t0, t1, scene, c0, c1=None, cast=(), props=(), e="ease", top=True):
        if top:
            cam[0] = c0
        if t1 - t0 > 3.0:
            m = (t0 + t1) / 2
            sh(t0, m, scene, c0, push(c0, 1.04), cast, props, e, False)
            c2 = push(c1 or c0, 1.2)
            sh(m, t1, scene, c2, push(c2, 1.04), cast, props, e, False)
            return
        cuts.append((t0, t1))
        f.shot(t0, t1, scene, c0, c1 or push(c0, 1.06), cast=list(cast) or PEOPLE, props=ALLP, e=e)

    def sfx(*ev):
        for t_, n, g in ev:
            f.sound(t_, n, g)

    def ui(*ov):
        for o in ov:
            f.overlay(*o)

    def cl(x, n="beto", z=2.3, y=G, s=1.0):
        return x, y - 410 * H[n] * s + 10, z / s

    def two(x, y=G, z=1.15):
        return x, y - 360, z

    def gone(n, t):
        A[n].at(t, 0, x=-3000)

    ROT = [f.prop("rot%d" % k, TA.rotulo, x=-3000, y=G, s=1.0, txt="", col=NAVY, a=1.0, z=950) for k in range(6)]
    P = dict(
        mirror=f.prop("mirror", TA.espelho, x=-3000, y=G, s=1.0, who="alfredo", ph=0.0, expr=0.0, z=-100),
        clock=f.prop("clock", TA.relogio, x=-3000, y=G - 900, s=1.0, txt="23:59", col=0xFF3B3B, z=-50),
        door=f.prop("door", TA.porta, x=-3000, y=G, s=1.0, lock=0.0, open=0.0, knock=0.0, z=-200),
        lustre=f.prop("lustre", TA.lustre, x=-3000, y=0, s=1.0, ph=0.0, z=-2000),
        rug=f.prop("rug", TA.tapete, x=-3000, y=G + 60, s=1.0, z=-2000),
        paint=f.prop("paint", TA.quadro, x=-3000, y=G - 800, s=1.0, z=-2000),
        bed=f.prop("bed", monstro.cama, x=-3000, y=G, s=1.0, feet=0.0, shake=0.0, z=-150),
        cat=f.prop("cat", GA.gato, x=-3000, y=G, s=1.0, flip=1, mouth=0.0, eyes=0.0, angry=0.0, run=0.0, ph=0.0,
                   tail=0.0, happy=0.0, fur=0.0, z=0),
        tv=f.prop("tv", SO.tv, x=-3000, y=G, s=1.0, ph=0.0, z=-100),
        mans=f.prop("mans", FA.mansao, x=-3000, y=G, s=1.0, z=-1500),
        table=f.prop("table", ES.mesa, x=-3000, y=G, s=1.0, z=200),
        zz=f.prop("zz", PR.zzz, x=-3000, y=G, s=1.0, ph=0.0, a=1.0, z=900),
        dog=f.prop("dog", PR.cachorro, x=-3000, y=G, s=1.0, wag=0.0, flip=1, z=0),
        urna=f.prop("urna", EA.urna, x=-3000, y=G, s=1.0, ph=0.0, z=100),
        chair=f.prop("chair", EA.cadeira, x=-3000, y=G, s=1.0, z=-300),
        dogh=f.prop("dogh", EA.casinha, x=-3000, y=G, s=1.0, z=-300),
        poca0=f.prop("poca0", EA.poca, x=-3000, y=G + 40, s=1.0, col=0xF783AC, z=-50),
        poca1=f.prop("poca1", EA.poca, x=-3000, y=G + 40, s=1.0, col=0xFFF3BF, z=-50),
        poca2=f.prop("poca2", EA.poca, x=-3000, y=G + 40, s=1.0, col=0x8CE99A, z=-50),
        broc=f.prop("broc", EA.brocolis, x=-3000, y=G - 500, s=1.0, ban=0.0, z=600),
        letters=f.prop("letters", EA.cartas, x=-3000, y=G, s=1.0, z=50),
    )
    BAL = {}
    ALLP = ["rot%d" % k for k in range(6)] + list(P)

    def bal(key, txt):
        BAL[key] = f.prop(key, PI.balao(txt), x=-3000, y=G - 700, s=0.7, a=0.0, side=1.0, z=990)
        ALLP.append(key)

    def bub(key, t0, t1, sx, sy, side=1, s=1.0):
        """Balloon placed in screen pixels for the shot sh() just set up."""
        cx, cy, z = cam[0]
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = BAL[key]
        p.at(t0, 0, x=x, y=y, side=side, s=s, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.2, 0.2, a=0.0)
        p.at(t1, 0, x=-3000)

    def lab(k, t, txt, x, n="beto", y=G, s=1.0, top=None):
        """Name tag k over actor n (standing at x, y, size s) from t: whose mind is in that body."""
        top = top if top is not None else y - 525 * H[n] * s - 25
        ROT[k].at(t, 0, x=x, y=top, s=s, txt=txt, col=TAGCOL.get(txt, PURP))
        ROT[k].at(t, 0, s=0.2 * s)
        ROT[k].at(t + 0.01, 0.3, "back", s=s)

    def labto(k, t0, t1, x1, e="lin"):
        ROT[k].at(t0, t1 - t0, e, x=x1)

    def clear(t):
        for n in PEOPLE:
            gone(n, t)
        for p_ in ROT + list(P.values()):
            p_.at(t, 0, x=-3000)

    def swap(t, xs):
        """The body-swap flash at the given x positions."""
        for x in xs:
            f.effect(t, "zap", 0.6, x=x, y=G - 500, s=1.2)
            f.effect(t + 0.05, "puf", 0.6, x=x, y=G - 300, s=1.0)
        f.shake(t, 0.35, 14)
        sfx((t, "zap", 0.6), (t + 0.05, "whoosh", 0.4))

    def zzz(t0, t1, x, y):
        P["zz"].at(t0, 0, x=x, y=y, ph=0.0, a=1.0)
        P["zz"].at(t0, t1 - t0, "lin", ph=(t1 - t0) * 1.2)

    RULES = []
    TOP = (540, G - 495, 1.0)                                      # people low, room for a card on top

    # ===================================================================== 1. hook: the school winner becomes mayor (L0)
    t = 0.0
    m = w(0, "virava") - 0.1
    clear(t)
    P["urna"].at(t, 0, x=540, y=G, s=0.9, ph=0.0)
    P["urna"].at(t, m - t, "lin", ph=m - t)
    put("e4", t, 280, expr="worried")
    A["e4"].at(0.2, 0.15, "back", expr="joy", jump=0.3, **ARMS_UP)
    A["e4"].at(0.6, 0.2, jump=0.0)
    put("e1", t, 800, expr="joy", flip=-1, **ARMS_UP)
    f.effect(0.2, "confetti", 2.0, x=540, y=G - 900, s=1.2)
    sh(t, m, "escola", two(540, z=1.0), two(540, z=1.08), cast=["e4", "e1"])
    ui(pow_(0.25, 1.6, "GANHOU!"))
    sfx((0.2, "ding", 0.6), (0.25, "laugh_crowd", 0.3))
    clear(m)
    P["chair"].at(m, 0, x=540, y=G, s=0.85)
    put("e4", m, 540, expr="proud", z=200, **FISTS)
    put("policial", m, 850, expr="smile", flip=-1, **POINT)
    sh(m, B1[0], "prefeitura", two(600, z=0.95), two(600, z=1.02), cast=["e4", "policial"])
    ui(tag(m + 0.1, B1[0], "PREFEITO DE VERDADE"))
    sfx((m + 0.1, "rise", 0.4))
    RULES.append(rule(0.05, B1[0], "QUEM GANHA A ELEIÇÃO DA ESCOLA VIRA PREFEITO"))

    # ===================================================================== 2. the last kid mayor banned broccoli (L1, L2)
    t = B0[1]
    tp = w(1, "proibiu")
    clear(t)
    P["chair"].at(t, 0, x=260, y=G, s=0.8)
    put("e2", t, 300, expr="smug", z=200, hold=PI.cartaz_f(["BRÓCOLIS", "PROIBIDO"], 0xFFF3BF, 0xC92A2A), **SIGN)
    P["broc"].at(t, 0, x=760, y=G - 420, s=1.0, ban=0.0)
    P["broc"].at(tp, 0.3, "back", ban=1.0)
    sh(t, B1[1], "prefeitura", two(540, z=1.0), two(540, z=1.06), cast=["e2"])
    sfx((tp, "ui_error", 0.5))
    t = B0[2]
    clear(t)
    P["broc"].at(t, 0, x=540, y=G - 520, s=1.7, ban=1.0)
    f.shake(t + 0.05, 0.3, 14)
    sh(t, B1[2], "prefeitura", (540, G - 600, 1.0), (540, G - 600, 1.1), cast=[])
    ui(pow_(t + 0.05, B1[2], "PARA SEMPRE!"))
    sfx((t + 0.05, "boom", 0.5))

    # ===================================================================== 3. the candidates (L3)
    t = B0[3]
    clear(t)
    put("beto", t, 320, expr="smile", hold=PI.cartaz_f(["VOTE", "BETO"], 0xFFFFFF, 0xE03131), **SIGN)
    put("alfredo", t, 760, expr="smug", flip=-1, hold=PI.cartaz_f(["VOTE", "ALFREDO"], 0xFFFFFF, 0x1B2A4A), **SIGN)
    sh(t, B1[3], "escola", two(540, z=1.0), two(540, z=1.08), cast=["beto", "alfredo"])
    ui(tag(w(3, "candidatos"), B1[3], "BETO X ALFREDO"))
    sfx((w(3, "beto"), "ui_pop", 0.4), (w(3, "alfredo"), "ui_pop", 0.4))

    # ===================================================================== 4. Beto's promises (L4)
    t = B0[4]
    tm = w(4, "e") - 0.1
    clear(t)
    put("beto", t, 360, expr="smile", hold=PI.microfone, **HOLD)
    A["beto"].talk(t + 0.1, B1[4] - 0.1)
    put("e1", t, 730, expr="neutral", flip=-1)
    put("e3", t, 930, expr="neutral", flip=-1)
    sh(t, B1[4], "escola", two(600, z=1.05), two(600, z=1.12), cast=["beto", "e1", "e3"])
    ui(tag(w(4, "merenda"), tm, "MERENDA MELHOR"), tag(w(4, "parquinho"), B1[4], "PARQUINHO NOVO"))
    sfx((w(4, "merenda"), "ui_pop", 0.3), (w(4, "parquinho"), "ui_pop", 0.3))

    # ===================================================================== 5. Alfredo's promises (L5)
    t = B0[5]
    m1 = w(5, "sem") - 0.1
    m2 = w(5, "sorvete") - 0.1
    m3 = w(5, "férias") - 0.1
    KIDS = (("e1", 200), ("e3", 540), ("e5", 880))
    clear(t)
    put("alfredo", t, 540, expr="smug", hold=PI.microfone, **HOLD)
    A["alfredo"].talk(t + 0.1, m1)
    sh(t, m1, "escola", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.62), cast=["alfredo"])
    for k, (a_, b_, txt) in enumerate(((m1, m2, "SEM DEVER DE CASA!"), (m2, m3, "SORVETE NO ALMOÇO!"),
                                       (m3, B1[5], "FÉRIAS O ANO INTEIRO!"))):
        clear(a_)
        for j, (n, x) in enumerate(KIDS):
            if k == 1:
                put(n, a_, x, expr="joy", flip=1 if x < 540 else -1, hold=EA.sorvete, **HOLD)
            else:
                put(n, a_, x, expr="joy", flip=1 if x < 540 else -1, **ARMS_UP)
                A[n].at(a_ + 0.1 + 0.08 * j, 0.15, "back", jump=0.25)
                A[n].at(a_ + 0.4 + 0.08 * j, 0.2, jump=0.0)
        f.effect(a_ + 0.1, "confetti", b_ - a_, x=540, y=G - 900, s=1.0)
        sh(a_, b_, "escola", two(540, z=1.0), two(540, z=1.08), cast=[n for n, _ in KIDS])
        ui(tag(a_ + 0.05, b_, txt))
        sfx((a_ + 0.05, "ui_pop", 0.4), (a_ + 0.1, "laugh_crowd", 0.2))

    # ===================================================================== 6. guess who won (L6)
    t = B0[6]
    tg = w(6, "ganhou")
    clear(t)
    put("alfredo", t, 480, expr="smug", **FISTS)
    A["alfredo"].at(tg, 0.15, "back", expr="joy", jump=0.3, **ARMS_UP)
    A["alfredo"].at(tg + 0.4, 0.2, jump=0.0)
    put("beto", t, 880, expr="sad", flip=-1)
    f.effect(tg, "confetti", B1[6] - tg + 0.2, x=480, y=G - 900, s=1.0)
    sh(t, B1[6], "escola", two(600, z=1.05), two(600, z=1.12), cast=["alfredo", "beto"])
    ui(pow_(tg + 0.1, B1[6], "ALFREDO!"))
    sfx((t + 0.1, "ui_question", 0.4), (tg + 0.1, "ding", 0.6))

    # ===================================================================== 7. the mayor's chair, the first law (L7)
    t = B0[7]
    m = w(7, "e") - 0.1
    clear(t)
    P["chair"].at(t, 0, x=540, y=G, s=0.85)
    put("alfredo", t, 540, expr="smug", z=200, **FISTS)
    A["alfredo"].at(t + 0.3, 0.3, "back", squash=0.92)
    sh(t, m, "prefeitura", two(540, z=0.95), two(540, z=1.02), cast=["alfredo"])
    ui(tag(t + 0.2, m, "PREFEITO ALFREDO"))
    sfx((t + 0.3, "metal_heavy", 0.3))
    clear(m)
    put("alfredo", m, 540, expr="smug", hold=EA.caneta, **HOLD)
    for k in range(6):
        A["alfredo"].at(m + 0.1 + 0.18 * k, 0.09, armR=30 + 18 * (k % 2))
    sh(m, B1[7], "prefeitura", cl(540, "alfredo", 1.5), cl(540, "alfredo", 1.62), cast=["alfredo"])
    ui(tag(w(7, "primeira"), B1[7], "LEI Nº 1"))
    sfx((m + 0.1, "ui_scratch", 0.5))

    # ===================================================================== 8. the city reads it: silence (L8)
    t = B0[8]
    CROWD = (("e2", 130, G), ("senhora", 360, G), ("homem", 610, G), ("e6", 850, G), ("policial", 980, G + 60))
    clear(t)
    for n, x, y in CROWD:
        put(n, t, x, y, expr="shock")
    sh(t, B1[8], "avenida", two(540, z=0.95), two(540, z=1.0), cast=[n for n, _, _ in CROWD])
    ui(tag(w(8, "silêncio"), B1[8], "SILÊNCIO..."))

    # ===================================================================== 9. 'Beto is forbidden to...' (L9)
    t = B0[9]
    tp = w(9, "proibido")
    clear(t)
    put("beto", t, 540, expr="worried")
    A["beto"].at(tp, 0.15, "back", expr="shock", jump=0.2, **ARMS_UP)
    A["beto"].at(tp + 0.3, 0.2, jump=0.0)
    f.shake(tp, 0.35, 14)
    sh(t, END, "escola", TOP, push(TOP, 1.08), cast=["beto"])
    ui((t + 0.1, END, EA.lei_f(t + 0.1, "LEI Nº 1", "A PARTIR DE HOJE, O BETO ESTÁ PROIBIDO DE...", y=560)))
    sfx((t + 0.1, "ui_drop", 0.5), (tp, "boom", 0.4))
    ui((BLACK + 0.3, END, PB.parte_f(2, BLACK + 0.3)))
    sfx((BLACK + 0.3, "whoosh", 0.5))
    for r in RULES:
        ui(r)
    # ===================================================================== captions: one word at a time
    words = [(x[0].replace('"', '').strip('—'), x[1]) for ln in LN for x in ln["words"] if x[0].strip('"—')]
    for j, (wd, t0) in enumerate(words):
        t1 = min(words[j + 1][1] if j + 1 < len(words) else t0 + 0.8, t0 + 0.9, BLACK)
        f.captions.append([t0, t1, "", "words", [(wd, t0)]])
    f.cuts = cuts
    return f


SECTIONS = [(0,"light"),(B0[7],"dark")]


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
