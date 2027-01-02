"""Shared stage for the date stories (barraco, minuto, maes) and the town stories (ligacao, prato, onibus, lembranca, banco, fila), calca, polo, jeans, flor, casaco, conjunto, regata, esmaga, cargo, canelada, cidade_ovos and bota.

Narration: ElevenLabs "Will - Deep, Smooth and Affectionate".
python -m toon2d.datas_voice <clip>       word timings
python -m toon2d.<clip> --check           check_*.jpg
python -m toon2d.<clip>                   out.mp4
"""
import json
import math
import os
import subprocess
import sys
import time

from . import scenes as S
from . import scenes3, maejoao, monstro, heroes, library, cenarios  # noqa: F401  (scenes and fx they register)
from . import vingadores as V
from . import pensamentos as PS
from . import espirro as ES
from . import alfredo_art as AL
from . import predio_art as PA
from . import feio_art as FA
from . import pais_art as PI
from . import pombo_art as PB
from . import troca_art as TA
from . import natal_art as NA
from . import datas_art as D
from . import cidade_art as CA
from . import praca_art as PC
from . import calca_art as KA
from . import polo_art as PO
from . import jeans_art as JE
from . import flor_art as FL
from . import casaco_art as CS
from . import conjunto_art as CJ
from . import regata_art as RE
from . import esmaga_art as EM
from . import cargo_art as CG
from . import canelada_art as CN
from . import ovos_art as OV
from . import bota_art as BT
from .engine import Film, render
from .vingadores import REST, push, rule, pow_, tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = S.FLOOR
TAGCOL = dict(BETO=0xE03131, ALFREDO=0x1B2A4A, BRUNA=0x9B5DE5)
UP = dict(armL=165, elbL=10, armR=165, elbR=10)
HUG = dict(armL=85, elbL=35, armR=85, elbR=35)
PRAY = dict(armL=55, elbL=125, armR=55, elbR=125)
HOLD = dict(armR=40, elbR=95)
GIVE = dict(armR=85, elbR=10)
OPEN = dict(armL=110, elbL=20, armR=110, elbR=20)
LYING = dict(lean=-88, squash=0.85, armL=150, armR=150, elbL=10, elbR=10)


def make_looks():
    return BT.looks(OV.looks(CN.looks(CG.looks(EM.looks(RE.looks(CJ.looks(CS.looks(FL.looks(JE.looks(PO.looks(KA.looks(PC.looks(CA.looks(D.looks(PI.looks(FA.looks(AL.looks(PA.looks(dict(ES.LOOKS))))))))))))))))))))


class Stage:
    """One video: the script's clock (w / at), and helpers that place people, props, balloons and shots."""

    def __init__(self, clip, props):
        self.dir = os.path.join(ROOT, "bounce", "clips", clip)
        tm = json.load(open(os.path.join(self.dir, "audio", "timings.json"), encoding="utf8"))
        self.black, self.ln = tm["black"], tm["lines"]
        self.end = tm["duration"] + 4.7                                     # lands on 2:00 (or 1:30, see datas_voice)
        self.f = Film(self.end, fps=30)
        self.f.fx2 = True
        self.looks = make_looks()
        self.b0 = [0.0] + [self.w(i) - 0.12 for i in range(1, len(self.ln))]
        self.b1 = self.b0[1:] + [self.black]
        self.live, self.livep, self.cuts, self.seen = [], [], [], 0
        self.cam = (540, G - 400, 1.0)
        for n, (fn, kw) in props.items():
            self.f.prop(n, fn, x=-3000, y=G, **dict(dict(s=1.0, z=0), **kw))

    # ------------------------------------------------------------------ clock
    def w(self, i, key=0):
        ws = self.ln[i]["words"]
        if isinstance(key, int):
            return ws[key][1]
        for x in ws:
            if x[0].lower().strip('.,!?…":—') == key:
                return x[1]
        raise KeyError((i, key))

    def at(self, i, key=0):
        """Where a cut on this word goes (a hair before it is spoken)."""
        return self.b0[i] if key == 0 else self.w(i, key) - 0.1

    # ------------------------------------------------------------------ placing
    def scene(self, t):
        """Empty the set at t."""
        for n in self.live:
            self.f.actors[n].at(t, 0, x=-3000)
        for n in self.livep:
            self.f.props[n].at(t, 0, x=-3000)
        self.live, self.livep = [], []

    def put(self, n, t, x, y=G, s=1.0, **kw):
        if n not in self.f.actors:
            self.f.actor(n, self.looks[n], x=-3000, y=G)
        kw = dict(dict(hold=None, over=None, z=0, blink=0.0), **kw)
        self.f.actors[n].at(t, 0, **dict(REST, x=x, y=y, s=s, **kw))
        if n not in self.live:
            self.live.append(n)
        return self.f.actors[n]

    def prop(self, name, t, x, y=G, s=1.0, run=None, **kw):
        """Prop name at (x, y); run = t1 plays its ph clock until t1."""
        p = self.f.props[name]
        p.at(t, 0, **dict(p.base, x=x, y=y, s=s, **kw))                      # start from its default state every time
        if run:
            p.at(t, 0, ph=0.0)
            p.at(t, run - t, "lin", ph=run - t)
        if name not in self.livep:
            self.livep.append(name)
        return p

    def sh(self, t0, t1, scene, c0, c1=None):
        """A shot with whoever is on the set now; over 3 s it is split (the second part closer)."""
        self.cam = c0
        c1 = c1 or push(c0, 1.07)
        n = max(1, math.ceil((t1 - t0) / 3.0 - 1e-6))
        for k in range(n):
            a, b = t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n
            z = 1.18 if k == 1 else 1.0
            self.cuts.append((a, b))
            self.f.shot(a, b, scene, push(c0, z), push(c1, z), cast=list(self.live), props=list(self.livep))

    def cl(self, x, n="beto", z=2.0, y=G, s=1.0):
        """Close-up camera on n's face."""
        return x, y - 410 * self.looks[n].height * s + 10, z / s

    @staticmethod
    def two(x=540, y=G, z=1.15):
        return x, y - 360, z

    # ------------------------------------------------------------------ words on screen, sound
    def bub(self, txt, t0, t1, sx, sy, side=1, s=1.0, who=None):
        """Balloon at screen (sx, sy) of the shot sh() just set up; who = the actor whose mouth moves."""
        key = "bal%d" % self.seen
        self.seen += 1
        cx, cy, z = self.cam
        x, y, s = cx + (sx - 540) / z, cy + (sy - 960) / z, s / z
        p = self.f.prop(key, PI.balao(txt), x=-3000, y=G - 700, s=s, a=0.0, side=float(side), z=3000)
        p.at(t0, 0, x=x, y=y, a=0.0)
        p.at(t0, 0.25, "back", a=1.0)
        p.at(t1 - 0.15, 0.15, a=0.0)
        p.at(t1, 0, x=-3000)
        for q in self.f.shots:
            if q["t0"] < t1 and q["t1"] > t0:
                q["props"].append(key)
        if who:
            self.f.actors[who].talk(t0, t1 - 0.2)

    def lab(self, t0, t1, txt, x, n="beto", y=G, s=1.0):
        """Name tag over actor n."""
        key = "lab%d" % self.seen
        self.seen += 1
        top = y - 525 * self.looks[n].height * s - 25
        p = self.f.prop(key, TA.rotulo, x=-3000, y=top, s=s, txt=txt, col=TAGCOL.get(txt, 0x7048E8), a=1.0, z=2900)
        p.at(t0, 0, x=x, s=0.2 * s)
        p.at(t0 + 0.01, 0.3, "back", s=s)
        p.at(t1, 0, x=-3000)
        for q in self.f.shots:
            if q["t0"] < t1 and q["t1"] > t0:
                q["props"].append(key)

    def tag(self, t0, t1, txt):
        self.f.overlay(*tag(t0, t1, txt))

    def pow(self, t0, t1, txt):
        self.f.overlay(*pow_(t0, t1, txt))

    def rule(self, t0, t1, txt):
        self.f.overlay(*rule(t0, t1, txt))

    def sfx(self, *ev):
        for t, n, g in ev:
            self.f.sound(t, n, g)

    def fx(self, t, kind, dur=0.6, **kw):
        self.f.effect(t, kind, dur, **kw)

    def ending(self, msg):
        t = self.black + 0.3
        self.f.overlay(t, self.end, PB.parte_f(0, t, top="COMENTA!", msg=msg))
        self.sfx((t, "whoosh", 0.5))

    # ------------------------------------------------------------------ captions
    def captions(self):
        """2-3 words at a time, the spoken one lit."""
        words = [(x[0].replace('"', ""), x[1]) for ln in self.ln for x in ln["words"]]
        groups, cur = [], []
        for wd, t0 in words:
            if cur and (len(cur) == 3 or t0 - cur[-1][1] > 0.7):
                groups.append(cur)
                cur = []
            cur.append((wd, t0))
            if wd[-1] in ".,!?:…":
                groups.append(cur)
                cur = []
        if cur:
            groups.append(cur)
        for j, g in enumerate(groups):
            nxt = groups[j + 1][0][1] if j + 1 < len(groups) else self.black
            self.f.captions.append([g[0][1], min(nxt, g[-1][1] + 0.9, self.black), "", "words", g])


def run(build, moods):
    """main of each video: --check draws one frame per shot, otherwise renders and mixes out.mp4."""
    st = build()
    st.captions()
    film = st.f
    film.cuts = st.cuts
    assert abs(st.cuts[-1][1] - st.end) < 0.01, "the last shot must reach the end"
    if "--check" in sys.argv:
        PS.CLIP = st.dir
        PS.check(film)
        return
    fdir = os.path.join(st.dir, "frames")
    if os.path.isdir(fdir):
        for x in os.listdir(fdir):
            os.remove(os.path.join(fdir, x))
    t0 = time.time()
    film.frame_ext = "jpg"
    print("drew %d frames in %.0fs" % (render(film, fdir), time.time() - t0), flush=True)
    V.SECTIONS = [(st.at(*k), m) for k, m in moods]
    V.make_music(os.path.join(st.dir, "audio", "music.wav"), film.duration)
    json.dump(sorted(s for s in film.sfx if s[2] > 0), open(os.path.join(st.dir, "sfx.json"), "w"))
    subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % film.duration], cwd=st.dir,
                   check=True, env=dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "22")))
    out = os.path.join(st.dir, "out.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(film.fps), "-i", os.path.join(fdir, "%04d.jpg"),
                    "-i", os.path.join(st.dir, "audio", "final_audio.wav"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("done ->", out, "total %.0fs" % (time.time() - t0))


BASE = dict(                                                                 # props every date story may need
    porta=(TA.porta, dict(lock=0.0, open=0.0, knock=0.0, z=-200)),
    relogio=(TA.relogio, dict(txt="23:59", col=0xFF3B3B, z=-50)),
    cama=(monstro.cama, dict(feet=0.0, shake=0.0, z=-150)),
    casa=(NA.casebre, dict(fix=0.0, ph=0.0, z=-150)),
    luz=(NA.brilho, dict(col=float(0xFFD43B), a=0.9, ph=0.0, z=-95)),
    fogos=(NA.fogos, dict(ph=0.0, n=5.0, a=1.0, z=-1500)),
)
