"""The whole "fortes" story in the 2D cartoon style, on the existing voice + word timings.

python -m toon2d.fortes                 full render -> bounce/clips/fortes2d/out.mp4
python -m toon2d.fortes --check         4 frames per line -> bounce/clips/fortes2d/check_*.jpg
"""
import json
import math
import os
import subprocess
import sys
import time

from . import character as ch
from . import scenes as sc
from . import scenes2 as s2
from .engine import Film, render, W, H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "bounce", "clips", "fortes")
CLIP = os.path.join(ROOT, "bounce", "clips", "fortes2d")
G = 1450

TM = json.load(open(os.path.join(SRC, "timings.json")))
PLAN = json.load(open(os.path.join(SRC, "plan.json")))
END = TM["duration"]
WT, k_ = [], 0
for b in PLAN["beats"]:
    n = len(b["text"].split())
    WT.append([TM["times"][k_ + j][0] for j in range(n)])
    k_ += n
B0 = [0.0] + [WT[i][0] for i in range(1, len(WT))]
B1 = B0[1:] + [END]


def w(b, k):
    return WT[b][k]


# --------------------------------------------------------------------------- poses
REST = dict(armL=8, armR=8, elbL=10, elbR=10, legL=3, legR=3, lean=0, tilt=0, jump=0, squash=1.0, lookx=0,
            looky=0, shake=0, turn=0, hold=None, nod=0)
FLEX = dict(armL=105, elbL=105, armR=105, elbR=105)
ARMS_UP = dict(armL=165, elbL=10, armR=165, elbR=10)
WEAK = dict(armL=2, armR=2, elbL=0, elbR=0, tilt=7, squash=0.96)
FACE = dict(armL=40, elbL=110, armR=40, elbR=110)
PLEAD = dict(armL=-12, elbL=-70, armR=-12, elbR=-70)
COVER = dict(armL=-8, elbL=-30, armR=-8, elbR=-30)
LAUGH = dict(armL=35, elbL=75, armR=35, elbR=75, shake=0.5)


def looks():
    return dict(
        beto=ch.Look(skin="light", shirt=0x7B5CD6, pants=0x34495E, shoes=0xF2F2F2, hair=0x1E1A1A, hair_style="short"),
        alfredo=ch.Look(skin="tan", shirt=0x27AE60, pants=0xF2F2F2, shoes=0x2E3240, hair=0xE8C15A,
                        hair_style="spiky"),
        dono=ch.Look(skin="tan", shirt=0xE2453C, pants=0x2E3240, shoes=0x222222, hair=0x2A1A12, hair_style="short"),
        caio=ch.Look(skin="light", shirt=0x9BCB3C, pants=0x6B4E3D, hair=0xB5482A, hair_style="short"),
        bia=ch.Look(skin="brown", shirt=0xF2C94C, pants=0x4F7CC9, hair=0x4A2A18, hair_style="pony"),
        padeiro=ch.Look(skin="tan", shirt=0xFFFFFF, pants=0x4A4A5A, shoes=0x333333, hair=0x3A2A20, hair_style="chef",
                        extras=("chef_hat", "mustache", "apron")),
        esposa=ch.Look(skin="light", shirt=0x4FB3A9, pants=0x4FB3A9, hair=0xA0432A, hair_style="long",
                       dress=0x4FB3A9),
        vovo=ch.Look(skin="light", shirt=0xB59BD8, pants=0x8E7CC3, hair=0xD3D3DC, hair_style="bun",
                     extras=("glasses",), dress=0x9C7FD0),
        neto=ch.Look(skin="brown", shirt=0xF29E4C, pants=0x4F7CC9, hair=0x2A1A12, hair_style="short", height=0.8),
    )


def build():
    f = Film(END, fps=30)
    L = looks()
    A = {n: f.actor(n, L[n], x=-2000, y=G) for n in L}
    beto, alf, dono, caio, bia = A["beto"], A["alfredo"], A["dono"], A["caio"], A["bia"]
    pad, esp, vov, net = A["padeiro"], A["esposa"], A["vovo"], A["neto"]

    def put(a, t, x, y, **kw):
        a.at(t, 0, **dict(REST, x=x, y=y, **kw))

    def wave(a, t0, t1, side="R"):
        a.at(t0, 0.12, **{"arm" + side: 150, "elb" + side: 25})
        k = 0
        t = t0 + 0.12
        while t < t1 - 0.1:
            a.at(t, 0.14, **{"elb" + side: (-15 if k % 2 == 0 else 25)})
            t += 0.16
            k += 1

    def pop_in(t, scene, cam0, cam1, cast=(), props=(), e="ease", front=None, t1=None):
        f.shot(t, t1, scene, cam0, cam1, cast=cast, props=props, e=e, front=front)

    # ======================================================================= 0  gym is closed
    sign = f.prop("sign", sc.closed_sign, x=540, y=-600, rot=0.0, s=1.0)
    sign.at(0.05, 0.38, "out", y=1010)
    for tt, r in ((0.43, 14), (0.65, -10), (0.86, 7), (1.05, -4), (1.22, 0)):
        sign.at(tt, 0.2, rot=r)
    weed = f.prop("weed", sc.tumbleweed, x=-250, y=G + 120, rot=0.0, s=0.9)
    weed.at(0.30, 2.4, "lin", x=1450, rot=900)
    put(dono, 0, 760, G + 40, s=1.05, buff=1.3, expr="sad", tilt=-6, lookx=-0.6, looky=0.6)
    dono.at(1.20, 0.2, expr="cry", tilt=4, **FACE)
    f.shot(0.0, 1.20, "gym", (540, 1080, 0.98), (540, 1060, 1.06), cast=["dono"], props=["sign", "weed"])
    f.shot(1.20, B1[0], "gym", (720, 1010, 2.0), (730, 990, 2.3), cast=["dono"], props=["weed"])
    f.effect(0.43, "dust", 0.6, x=540, y=1010)
    f.shake(0.43, 0.35, 26)
    f.punch(1.83, 0.10)
    for t, n, g in ((0.05, "whoosh", 0.8), (0.43, "thud", 1.0), (0.45, "metal", 0.7), (1.25, "sad", 0.8)):
        f.sound(t, n, g)

    # ======================================================================= 1  near who you like -> strong
    t = B0[1]
    put(caio, t, 330, G + 60, expr="sad")
    caio.at(3.0, 0.2, lookx=0.9, expr="happy", armR=110, elbR=40)
    caio.at(3.6, 0.2, armR=8, elbR=10)
    put(bia, t, 1350, G + 60, expr="joy", dir=-1)
    bia.walk(2.80, 3.85, 700, kind="run")
    bia.at(3.85, 0.15, lookx=-0.9, expr="happy")
    for a in (caio, bia):
        a.at(3.92, 0.45, "back", buff=1.25)
    caio.at(4.36, 0.22, "out", x=455, armR=60, elbR=60, lean=6, expr="joy")
    bia.at(4.36, 0.22, "out", x=615, armL=60, elbL=60, lean=-6, expr="joy")
    caio.at(5.18, 0.18, "back", x=420, lean=0, expr="proud", buff=1.6, **FLEX)
    bia.at(5.18, 0.18, "back", x=650, lean=0, expr="proud", buff=1.5, **FLEX)
    f.shot(t, 4.34, "street", (560, 1180, 1.10), (560, 1160, 1.22), cast=["caio", "bia"])
    f.shot(4.34, B1[1], "street", (540, 1060, 1.65), (540, 1040, 1.85), cast=["caio", "bia"])
    f.effect(3.92, "rays", 1.0, x=540, y=1150)
    f.effect(3.92, "sparkle", 0.7, x=330, y=1150, s=1.2, seed=5)
    f.effect(3.96, "sparkle", 0.7, x=700, y=1150, s=1.2, seed=6)
    f.effect(4.45, "hearts", 1.4, x=540, y=900, s=1.2)
    f.effect(5.18, "rays", 0.85, x=540, y=1150, color=0xFFD36B)
    f.effect(5.30, "shine", 0.4, x=330, y=990)
    f.effect(5.40, "shine", 0.4, x=760, y=990)
    f.punch(3.92, 0.10)
    f.punch(5.18, 0.14)
    for t_, n, g in ((2.80, "whoosh", 0.7), (3.92, "grow", 0.9), (3.95, "sparkle", 0.6), (4.40, "pop", 0.6),
                     (5.18, "ding", 0.6)):
        f.sound(t_, n, g)

    # ======================================================================= 2  baker hugs wife, lifts the oven
    t = B0[2]
    put(pad, t, 560, G + 32, expr="smile", lookx=0.8)
    put(esp, t, 840, G + 30, s=0.97, expr="smile", lookx=-0.8)
    pad.at(6.45, 0.22, "out", x=630, armR=60, elbR=60, lean=6, expr="joy")
    esp.at(6.45, 0.22, "out", x=770, armL=60, elbL=60, lean=-6, expr="love")
    pad.at(6.95, 0.45, "back", buff=1.7)
    put(pad, 7.60, 900, G + 32, buff=1.7, armL=30, elbL=10, armR=30, elbR=10, expr="effort", squash=0.92)
    put(esp, 7.60, 470, G + 30, s=0.97, armL=20, elbL=120, armR=20, elbR=120, expr="shock", lookx=0.9)
    pad.at(7.74, 0.32, "back", armL=168, elbL=8, armR=168, elbR=8, squash=1.0)
    pad.at(8.33, 0.2, expr="proud")
    for k, tt in enumerate((8.10, 8.35, 8.60, 8.85)):
        esp.at(tt, 0.2, expr="love", jump=40 if k % 2 == 0 else 0)
    ov = f.prop("oven", sc.oven, x=1230, y=G - 30, s=1.0)
    ov.at(7.60, 0, x=900, y=G + 40)
    ov.at(7.74, 0.32, "back", y=G - 440)
    f.shot(t, 7.60, "bakery", (700, 1130, 1.3), (700, 1080, 1.5), cast=["padeiro", "esposa"], props=["oven"],
           front=lambda c: sc.counter(c, -560, 430))
    f.shot(7.60, B1[2], "bakery", (720, 1150, 0.95), (720, 1000, 1.05), cast=["padeiro", "esposa"],
           props=["oven"], front=lambda c: sc.counter(c, -560, 300))
    f.effect(6.50, "hearts", 1.3, x=700, y=900, seed=9)
    f.effect(6.95, "sparkle", 0.7, x=630, y=1100, s=1.3, seed=7)
    f.effect(6.95, "rays", 0.8, x=630, y=1100)
    f.effect(7.76, "dust", 0.7, x=900, y=G + 50, s=1.3, seed=8)
    f.effect(8.33, "burst", 0.45, x=900, y=G - 700)
    f.effect(8.40, "sparkle", 0.6, x=900, y=G - 700, s=1.5, seed=10)
    f.shake(7.76, 0.45, 30)
    f.punch(6.95, 0.10)
    f.punch(8.33, 0.12)
    for t_, n, g in ((6.45, "cloth", 0.7), (6.95, "grow", 0.9), (7.76, "metal_heavy", 1.0), (7.78, "thud", 0.8),
                     (8.33, "ding", 0.6)):
        f.sound(t_, n, g)

    # ======================================================================= 3  grandma rips out a tree
    t = B0[3]
    put(vov, t, 60, G + 40, expr="neutral", lookx=0.6)
    put(net, t, 1300, G + 60, expr="joy", dir=-1)
    net.walk(9.30, 10.05, 520, kind="run")
    net.at(10.05, 0.15, armR=150, elbR=20, expr="happy", lookx=-0.8)
    vov.at(9.62, 0.12, expr="shock")
    vov.at(9.85, 0.15, expr="love")
    put(vov, 10.15, 560, G + 80, expr="love", lookx=0.8)
    put(net, 10.15, 140, G + 140, expr="happy", lookx=0.8)
    vov.at(10.20, 0.4, "back", buff=1.8, expr="angry")
    vov.at(10.31, 0.15, armR=65, elbR=0, armL=60, elbL=40, lean=10, expr="effort")
    vov.at(10.80, 0.30, "back", armR=170, elbR=8, armL=170, elbL=8, lean=0, expr="proud")
    net.at(10.40, 0.15, expr="shock")
    tree = f.prop("tree", sc.big_tree, x=800, y=G + 70, rot=0.0, s=1.0, lift=0.0)
    hole = f.prop("hole", sc.hole, x=800, y=G + 72, k=0.0)
    hole.at(10.38, 0.1, k=1.0)
    tree.at(10.33, 0.30, "out", lift=150, rot=-8)
    tree.at(10.80, 0.32, "back", x=560, lift=G + 70 - 930, rot=0, z=-200)
    f.shot(t, 10.15, "garden", (400, 1130, 1.15), (330, 1080, 1.35), cast=["vovo", "neto"])
    f.shot(10.15, B1[3], "garden", (580, 1080, 1.1), (560, 880, 1.12), cast=["vovo", "neto"],
           props=["hole", "tree"])
    f.effect(9.85, "hearts", 1.2, x=60, y=850, seed=11)
    f.effect(10.20, "rays", 0.7, x=560, y=1150)
    f.effect(10.20, "sparkle", 0.6, x=560, y=1150, s=1.3, seed=12)
    f.effect(10.36, "dirt", 0.9, x=800, y=G + 60)
    f.effect(10.36, "dust", 0.7, x=800, y=G + 70, s=1.4, seed=13)
    f.effect(11.20, "burst", 0.45, x=560, y=560, s=1.2)
    f.effect(11.22, "speed", 0.6)
    f.shake(10.36, 0.5, 34)
    f.punch(11.20, 0.12)
    for t_, n, g in ((9.30, "whoosh", 0.6), (9.85, "sparkle", 0.6), (10.20, "grow", 0.9), (10.36, "rip", 1.0),
                     (10.38, "thud", 0.9), (11.20, "punch", 0.9)):
        f.sound(t_, n, g)

    # ======================================================================= 4-5  "E aí... tinha o Beto." (spotlight)
    t = B0[4]
    put(beto, t, 540, G + 20, expr="neutral", s=1.05, looky=0.3)
    beto.at(B0[5] + 0.05, 0.2, expr="smile", looky=0, lookx=0)
    wave(beto, w(5, 2), B1[5] - 0.1)
    f.shot(t, B1[5], "stage", (540, 1150, 1.15), (540, 1060, 1.6), cast=["beto"], e="out")
    f.sound(t + 0.02, "metal", 0.6)
    f.sound(w(5, 2), "ding", 0.5)

    # ======================================================================= 6  arrives at the party: "Cheguei, galera!"
    t = B0[6]
    crowd = dict(vovo=(80, G - 10), padeiro=(330, G - 10), esposa=(500, G - 10), neto=(720, G - 10),
                 dono=(230, G + 120), bia=(610, G + 120), caio=(880, G + 120))
    buffs = dict(vovo=1.2, padeiro=1.5, esposa=1.0, neto=1.0, dono=1.4, bia=1.1, caio=1.2)
    for n, (x, y) in crowd.items():
        put(A[n], t, x, y, buff=buffs[n], expr="happy", s=0.95 if y < G else 1.0, lookx=0.7)
    pad.at(t, 0, armR=60, elbR=60)
    esp.at(t, 0, armL=60, elbL=60, expr="love")
    put(beto, t, 1500, G + 160, expr="joy", dir=-1, s=1.05)
    beto.walk(t, w(6, 5) - 0.05, 1060, kind="run")
    beto.at(w(6, 5), 0.15, expr="happy", lookx=-0.9, **ARMS_UP)
    beto.talk(w(6, 5), B1[6] - 0.1)
    party_all = ["vovo", "padeiro", "esposa", "neto", "dono", "bia", "caio", "beto"]
    f.shot(t, w(6, 5), "party", (620, 1080, 0.95), (700, 1080, 1.0), cast=party_all)
    f.shot(w(6, 5), B1[6], "party", (1000, 1060, 1.9), (1010, 1040, 2.1), cast=party_all)
    f.punch(w(6, 5), 0.12)
    f.effect(w(6, 5), "speed", 0.7)
    f.sound(t + 0.05, "whoosh", 0.7)

    # ======================================================================= 7  everybody shrivels
    t = B0[7]
    put(beto, t, 1020, G + 160, expr="happy", s=1.05, lookx=-0.9, **ARMS_UP)
    for n in crowd:
        A[n].at(t, 0.15, expr="shock", lookx=0.9, armL=8, armR=8, elbL=10, elbR=10)
    for i, n in enumerate(crowd):
        A[n].at(w(7, 2) - 0.25 + i * 0.05, 0.4, "back", buff=-1, expr="dizzy", **WEAK)
    beto.at(w(7, 2), 0.2, expr="shock", armL=8, armR=8, elbL=10, elbR=10)
    f.shot(t, B1[7], "party", (560, 1100, 0.95), (560, 1120, 1.0), cast=party_all)
    for i in range(3):
        f.sound(w(7, 2) - 0.25 + i * 0.12, "deflate", 0.6)
    f.effect(w(7, 2) - 0.1, "dust", 0.7, x=400, y=G + 60, s=1.6, seed=20)

    # ======================================================================= 8  the strongman becomes a stick, pants fall
    t = B0[8]
    put(dono, t, 540, G + 60, buff=1.6, expr="smug", s=1.05)
    dono.at(t, 0, **FLEX)
    dono.at(w(8, 4) - 0.1, 0.45, "back", buff=-1, expr="shock", **WEAK)
    dono.at(w(8, 8) - 0.05, 0, pants=1.0)
    dono.at(w(8, 8), 0.12, expr="shock", jump=30, **COVER)
    dono.at(w(8, 8) + 0.2, 0.15, jump=0)
    dono.at(w(8, 8) + 0.35, 0.2, expr="cry")
    f.shot(t, w(8, 5), "party", (540, 1150, 1.6), (540, 1130, 1.75), cast=["dono"])
    f.shot(w(8, 5), B1[8], "party", (540, 1250, 1.55), (540, 1240, 1.6), cast=["dono"])
    f.sound(w(8, 4) - 0.1, "deflate", 1.0)
    f.sound(w(8, 8), "fiiiu_down", 1.0)
    f.punch(w(8, 8), 0.14)
    f.effect(w(8, 8), "burst", 0.4, x=540, y=G - 150, s=0.7)

    # ======================================================================= 9-10  greets the friend -> flies like a bag
    t = B0[9]
    put(beto, t, 1100, G + 60, expr="happy", dir=-1)
    beto.walk(t, w(9, 3) + 0.4, 660)
    put(caio, t, 300, G + 60, buff=-1, expr="worried", lookx=0.8, **WEAK)
    beto.at(B0[10], 0.2, armL=80, elbL=-10, lookx=-0.8, expr="happy")
    caio.at(B0[10], 0.2, armR=80, elbR=-10, expr="worried")
    caio.at(w(10, 1), 0, x=470)
    caio.at(w(10, 6), 1.4, "out", x=250, y=G - 1450, lean=-760, s=0.6, expr="dizzy", armL=150, armR=150)
    beto.at(w(10, 6), 0.2, expr="shock", lookx=-0.6, looky=-0.9)
    f.shot(t, B0[10], "party", (640, 1150, 1.2), (620, 1150, 1.25), cast=["beto", "caio"])
    f.shot(B0[10], w(10, 6), "party", (560, 1080, 1.9), (570, 1060, 2.1), cast=["beto", "caio"])
    f.shot(w(10, 6), B1[10], "party", (500, 1000, 1.1), (300, 500, 0.9), cast=["beto", "caio"])
    f.effect(w(10, 6), "burst", 0.4, x=560, y=1100, s=0.8)
    f.sound(w(10, 6), "fiiiu", 1.0)
    f.sound(w(10, 6), "whoosh", 0.8)

    # ======================================================================= 11-12  the girl can't hold a grape
    t = B0[11]
    put(beto, t, 900, G + 60, expr="happy", lookx=-0.8, dir=-1)
    beto.walk(t, w(11, 2) + 0.3, 720)
    put(bia, t, 400, G + 60, buff=-1, expr="worried", lookx=0.5, **WEAK)
    gr = lambda c, x, y: s2.grape(c, x, y + 18, 1.2)
    bia.at(t, 0, armR=60, elbR=-40, hold=gr)
    beto.at(w(11, 3), 0.2, armL=60, elbL=20)
    f.shot(t, B1[11], "party", (640, 1120, 1.35), (620, 1100, 1.45), cast=["beto", "bia"])
    t = B0[12]
    put(bia, t, 540, G + 40, buff=-1, expr="worried", tilt=5, armR=60, elbR=-40, hold=gr)
    bia.at(w(12, 3), 0.2, expr="effort", shake=0.6, armR=40, elbR=-10)
    bia.at(w(12, 6), 0.2, expr="effort", shake=1.0, armR=20, elbR=0, squash=0.93)
    bia.at(w(12, 9), 0.35, "out", lean=-88, expr="dizzy", shake=0, hold=None, armR=150, armL=150)
    grape = f.prop("grape", s2.grape, x=-999, y=0, s=1.6)
    grape.at(w(12, 9), 0, x=540 - 250, y=G - 60)
    grape.at(w(12, 9) + 0.05, 0.3, "back", y=G - 20)
    f.shot(t, w(12, 9), "party", (560, 1130, 2.0), (560, 1100, 2.35), cast=["bia"])
    f.shot(w(12, 9), B1[12], "party", (440, 1300, 1.7), (440, 1320, 1.8), cast=["bia"], props=["grape"])
    f.sound(w(12, 9) + 0.1, "bodyfall", 1.0)
    f.sound(w(12, 9) + 0.15, "thud", 0.6)
    f.effect(w(12, 9) + 0.12, "dust", 0.6, x=420, y=G + 40, s=1.0, seed=30)
    f.shake(w(12, 9) + 0.12, 0.3, 18)

    # ======================================================================= 13  elevator: too thin to push the button
    t = B0[13]
    el = dict(beto=(560, G + 40), dono=(220, G - 10), vovo=(400, G - 20), bia=(720, G - 15), neto=(860, G + 70))
    for n, (x, y) in el.items():
        put(A[n], t, x, y, buff=(-1 if n != "beto" else 0), expr="dizzy" if n != "beto" else "smile",
            pants=0, **(WEAK if n != "beto" else {}))
    A["neto"].at(w(13, 8), 0.3, x=960, armR=70, elbR=-5, expr="effort", shake=0.6, tilt=0)
    f.shot(t, w(13, 8), "elevator", (560, 1100, 1.05), (560, 1100, 1.15), cast=list(el))
    f.shot(w(13, 8), B1[13], "elevator", (1000, 1060, 2.1), (1010, 1050, 2.3), cast=list(el))
    f.sound(t, "ding", 0.4)

    # ======================================================================= 14  three days later
    t = B0[14]
    for i, (n, x) in enumerate((("dono", 200), ("vovo", 380), ("bia", 900), ("neto", 720))):
        put(A[n], t, x, G + 60 + i * 30, buff=-1, expr="dizzy", lean=(-88 if i % 2 == 0 else 88), armL=150,
            armR=150)
    put(beto, t, 560, G + 40, expr="sad", **dict(WEAK, tilt=6))
    f.shot(t, B1[14], "elevator_dark", (560, 1150, 1.0), (560, 1180, 1.1), cast=["dono", "vovo", "bia", "neto",
                                                                              "beto"])
    f.sound(w(14, 1), "sad", 0.7)

    # ======================================================================= 15  the dog lies down and asks for an IV
    t = B0[15]
    dog = f.prop("dog", s2.dog, x=380, y=G + 80, pose="stand", s=1.0, face="happy", flip=1, wag=0.0)
    dog.at(t, 2.0, "lin", wag=2.0)
    dog.at(w(15, 9), 0, pose="lie", face="weak")
    iv = f.prop("iv", s2.iv_stand, x=-999, y=G + 80, s=1.0, tube_to=None)
    iv.at(w(15, 12) - 0.05, 0, x=200, tube_to=(560, G - 40))
    put(beto, t, 1150, G + 80, expr="happy", dir=-1)
    beto.walk(t, w(15, 7), 800)
    wave(beto, w(15, 7), w(15, 9))
    beto.at(w(15, 9) + 0.1, 0.2, expr="worried", armR=8, elbR=10)
    f.shot(t, w(15, 9), "driveway", (560, 1150, 1.1), (560, 1150, 1.2), cast=["beto"], props=["dog"])
    f.shot(w(15, 9), B1[15], "driveway", (480, 1280, 1.8), (470, 1280, 1.9), cast=["beto"], props=["dog", "iv"])
    f.sound(t + 0.3, "bird", 0.0)
    f.sound(w(15, 9), "sad", 0.8)
    f.sound(w(15, 12), "pop", 0.7)
    f.effect(w(15, 12), "sparkle", 0.5, x=200, y=G - 380, s=0.8, seed=40)

    # ======================================================================= 16  the plan: balloons in the shirt
    t = B0[16]
    put(beto, t, 540, G + 60, expr="sad", looky=0.4)
    beto.at(w(16, 4), 0.15, expr="happy", looky=0, armR=150, elbR=40)
    bulb = f.prop("bulb", s2.bulb, x=-999, y=0, s=1.0)
    bulb.at(w(16, 4), 0, x=540, y=G - 700)
    bulb.at(w(16, 5), 0, x=-999)
    beto.at(w(16, 5), 0.15, armR=8, elbR=10)
    for i, tt in enumerate((w(16, 5), w(16, 7), w(16, 8), w(16, 9), w(16, 9) + 0.3)):
        beto.at(tt, 0.05, balloons=i + 1, expr="proud")
        f.sound(tt, "ui_pop", 0.6)
    f.shot(t, B1[16], "bedroom", (560, 1100, 1.5), (560, 1080, 1.7), cast=["beto"],
           front=None)
    f.effect(w(16, 4), "sparkle", 0.5, x=540, y=G - 700, s=0.9, seed=41)
    f.sound(w(16, 4), "ding", 0.8)

    # ======================================================================= 17  "Agora eu sou forte!"
    t = B0[17]
    put(beto, t, 560, G + 60, balloons=5, expr="proud", **FLEX)
    beto.talk(t, B1[17] - 0.1)
    for n, (x, y) in (("dono", (180, G - 20)), ("bia", (900, G - 20))):
        put(A[n], t, x, y, buff=-1, expr="shock", lookx=(0.8 if x < 540 else -0.8), **WEAK)
    f.shot(t, B1[17], "party", (560, 1080, 1.35), (560, 1060, 1.55), cast=["beto", "dono", "bia"])
    f.effect(t + 0.1, "shine", 0.4, x=470, y=1010)
    f.effect(t + 0.3, "rays", B1[17] - t, x=560, y=1100)
    f.sound(t + 0.1, "sparkle", 0.5)

    # ======================================================================= 18  a bird... POU POU POU
    t = B0[18]
    put(beto, t, 560, G + 60, balloons=5, expr="proud", **FLEX)
    bd = f.prop("bird", s2.bird, x=1400, y=500, s=1.0, flap=0.0, flip=-1)
    bd.at(t, B1[18] - t, "lin", flap=6.0)
    bd.at(w(18, 1), 0.5, "out", x=720, y=990)
    pops = [w(18, 3) + 0.08 + 0.3 * i for i in range(3)]
    spots = [(470, 1030), (650, 1030), (560, 1100)]
    for i, (tt, (x, y)) in enumerate(zip(pops, spots)):
        bd.at(tt - 0.12, 0.12, x=x + 60, y=y - 30)
        beto.at(tt, 0, balloons=[3, 1, 0][i], expr="shock")
        f.effect(tt, "burst", 0.3, x=x, y=y, s=0.45)
        f.sound(tt, "balloon_pop", 1.0)
    bd.at(pops[-1] + 0.1, 0.6, "lin", x=-300, y=300)
    beto.at(pops[-1] + 0.1, 0.25, **dict(WEAK, armL=8, armR=8), expr="cry")
    f.shot(t, pops[0] - 0.1, "party", (560, 1050, 1.55), (580, 1040, 1.7), cast=["beto"], props=["bird"])
    f.shot(pops[0] - 0.1, B1[18], "party", (560, 1040, 2.0), (560, 1050, 2.05), cast=["beto"], props=["bird"])
    f.shake(pops[0], 0.9, 14)

    # ======================================================================= 19  brings pizza for everyone
    t = B0[19]
    pz = lambda c, x, y: s2.pizza_box(c, x, y + 30, 0.8)
    put(beto, t, 1150, G + 80, expr="happy", dir=-1, armR=80, elbR=-60, hold=pz)
    beto.walk(t, w(19, 4), 700)
    for n, (x, y) in (("dono", (120, G - 10)), ("vovo", (320, G - 20)), ("neto", (430, G + 120))):
        put(A[n], t, x, y, buff=-1, expr="worried", lookx=0.8, **WEAK)
        A[n].at(w(19, 2), 0.2, expr="happy")
    f.shot(t, B1[19], "party", (640, 1100, 1.05), (600, 1100, 1.15), cast=["beto", "dono", "vovo", "neto"])
    f.sound(t + 0.1, "whoosh", 0.5)

    # ======================================================================= 20  nobody can lift a slice
    t = B0[20]
    sl = lambda c, x, y: s2.pizza_slice(c, x, y + 30, 1.1, 20)
    put(dono, t, 540, G + 40, buff=-1, expr="effort", shake=0.8, armR=50, elbR=-20, hold=sl, squash=0.94)
    dono.at(w(20, 4), 0.25, armR=30, elbR=-5, shake=1.2)
    dono.at(w(20, 6) - 0.05, 0.3, "out", lean=88, expr="dizzy", shake=0, hold=None, armL=150, armR=150)
    slc = f.prop("slice", s2.pizza_slice, x=-999, y=0, s=1.3, rot=0)
    slc.at(w(20, 6) - 0.05, 0, x=760, y=G - 140, rot=80)
    slc.at(w(20, 6), 0.25, "back", y=G - 60)
    f.shot(t, w(20, 6) - 0.05, "party", (560, 1120, 2.0), (560, 1100, 2.4), cast=["dono"])
    f.shot(w(20, 6) - 0.05, B1[20], "party", (660, 1300, 1.7), (660, 1310, 1.8), cast=["dono"], props=["slice"])
    f.sound(w(20, 6), "bodyfall", 1.0)
    f.shake(w(20, 6) + 0.05, 0.3, 18)
    f.effect(w(20, 6) + 0.05, "dust", 0.6, x=700, y=G + 40, seed=50)

    # ======================================================================= 21  Alfredo arrives
    t = B0[21]
    put(alf, t, 1350, G + 120, buff=0.7, expr="smug", dir=-1)
    alf.walk(t, w(21, 4) + 0.3, 820)
    for n, (x, y) in (("dono", (150, G - 10)), ("vovo", (340, G - 20)), ("bia", (500, G + 110))):
        put(A[n], t, x, y, buff=-1, expr="worried", **WEAK)
        A[n].at(w(21, 2), 0.25, lookx=0.9, expr="shock")
    f.shot(t, w(21, 4), "party", (700, 1100, 1.1), (760, 1100, 1.2), cast=["alfredo", "dono", "vovo", "bia"])
    f.shot(w(21, 4), B1[21], "party", (820, 1060, 1.9), (820, 1040, 2.1), cast=["alfredo", "dono", "vovo", "bia"])
    f.effect(w(21, 4), "rays", 1.0, x=820, y=1100)
    f.effect(w(21, 4), "sparkle", 0.6, x=820, y=1000, s=1.2, seed=60)
    f.sound(w(21, 4), "sparkle", 0.8)

    # ======================================================================= 22  "Bom dia." (shiny smile)
    t = B0[22]
    put(alf, t, 540, G + 40, buff=0.7, expr="smug", s=1.05)
    wave(alf, w(22, 3), B1[22] - 0.1)
    alf.at(w(22, 3), 0.1, expr="happy")
    alf.talk(w(22, 3), B1[22] - 0.2)
    f.shot(t, B1[22], "party", (540, 1050, 2.3), (540, 1030, 2.7), cast=["alfredo"])
    f.effect(w(22, 4), "shine", 0.45, x=560, y=1120, s=0.8)
    f.sound(w(22, 4), "sparkle", 0.8)

    # ======================================================================= 23  the stick becomes a wardrobe
    t = B0[23]
    put(dono, t, 540, G + 60, buff=-1, expr="dizzy", pants=0, **WEAK)
    dono.at(w(23, 2), 0.45, "back", buff=2.1, expr="angry", **FLEX)
    f.shot(t, B1[23], "party", (540, 1150, 1.45), (540, 1060, 1.25), cast=["dono"])
    f.effect(w(23, 2), "rays", 1.0, x=540, y=1100)
    f.effect(w(23, 2), "sparkle", 0.6, x=540, y=1100, s=1.5, seed=70)
    f.punch(w(23, 2), 0.15)
    f.sound(w(23, 2), "grow", 1.0)

    # ======================================================================= 24  grandma rips her dress
    t = B0[24]
    put(vov, t, 540, G + 60, buff=-1, expr="dizzy", **WEAK)
    vov.at(w(24, 1), 0.35, "back", buff=2.0, expr="angry", **FLEX)
    vov.at(w(24, 2), 0, ripped=1.0)
    f.shot(t, B1[24], "party", (540, 1080, 1.7), (540, 1050, 1.9), cast=["vovo"])
    f.effect(w(24, 2), "burst", 0.4, x=540, y=G - 310, s=0.9)
    f.shake(w(24, 2), 0.35, 22)
    f.sound(w(24, 1), "grow", 0.8)
    f.sound(w(24, 2), "rip", 1.0)

    # ======================================================================= 25  the dog does push-ups
    t = B0[25]
    dog.at(t, 0, x=500, y=G + 60, pose="plank", buff=0.0, face="effort", push=1.0, s=1.2, flip=1)
    k = 0
    tt = w(25, 3)
    while tt < B1[25] - 0.1:
        dog.at(tt, 0.2, push=0.0 if k % 2 == 0 else 1.0)
        if k % 2 == 1:
            f.sound(tt, "punch_light", 0.5)
        tt += 0.24
        k += 1
    f.shot(t, B1[25], "party", (560, 1250, 1.4), (560, 1240, 1.55), props=["dog"])
    f.effect(w(25, 3), "sparkle", 0.5, x=600, y=1150, seed=80)

    # ======================================================================= 26  "Alfredo, me ensina?"
    t = B0[26]
    put(beto, t, 380, G + 60, expr="worried", lookx=0.9, looky=-0.5)
    put(alf, t, 760, G + 50, buff=0.7, expr="smug", lookx=-0.7, s=1.05)
    beto.at(w(26, 3), 0.2, expr="happy", **PLEAD)
    beto.talk(w(26, 3), B1[26] - 0.1)
    f.shot(t, w(26, 3), "party", (560, 1100, 1.4), (560, 1090, 1.5), cast=["beto", "alfredo"])
    f.shot(w(26, 3), B1[26], "party", (420, 1050, 2.3), (420, 1040, 2.5), cast=["beto", "alfredo"])
    f.effect(w(26, 3) + 0.1, "sparkle", 0.6, x=380, y=1020, s=0.7, color=0xFFFFFF, seed=81)

    # ======================================================================= 27  "Claro."
    t = B0[27]
    put(alf, t, 700, G + 50, buff=0.7, expr="happy", lookx=-0.7, s=1.05)
    alf.talk(t, B1[27] - 0.1)
    alf.at(t + 0.1, 0.15, nod=30)
    alf.at(t + 0.3, 0.15, nod=0)
    f.shot(t, B1[27], "party", (700, 1020, 2.6), (700, 1010, 2.8), cast=["alfredo"])

    # ======================================================================= 28  "Primeiro passo: vai pra bem longe."
    t = B0[28]
    put(beto, t, 380, G + 60, expr="happy", lookx=0.9, **PLEAD)
    put(alf, t, 760, G + 50, buff=0.7, expr="smug", lookx=-0.7, s=1.05)
    alf.talk(t, B1[28] - 0.2)
    alf.at(w(28, 2), 0.2, armL=95, elbL=-5, expr="smug")
    beto.at(w(28, 5), 0.15, expr="shock", **REST)
    beto.at(w(28, 5) + 0.4, 0.2, expr="cry")
    f.shot(t, w(28, 5), "party", (560, 1100, 1.4), (560, 1090, 1.5), cast=["beto", "alfredo"])
    f.shot(w(28, 5), B1[28], "party", (380, 1020, 2.8), (380, 1010, 3.1), cast=["beto", "alfredo"])
    f.punch(w(28, 5), 0.15)
    f.sound(w(28, 5), "sad", 0.8)

    # ======================================================================= 29  they laugh so much they get abs
    t = B0[29]
    gang = dict(dono=(160, G - 10), vovo=(400, G - 20), padeiro=(640, G - 10), bia=(880, G - 15),
                alfredo=(300, G + 130), neto=(760, G + 140))
    for n, (x, y) in gang.items():
        put(A[n], t, x, y, buff=1.4 if n != "neto" else 1.0, expr="joy", ripped=0, pants=0, **LAUGH)
        A[n].at(w(29, 7) - 0.1 + 0.05 * len(n) % 3 * 0.1, 0.3, abs=1.0)
    f.shot(t, w(29, 6), "party", (540, 1120, 1.0), (540, 1110, 1.1), cast=list(gang))
    f.shot(w(29, 6), B1[29], "party", (400, 1110, 1.9), (400, 1100, 2.0), cast=list(gang))
    for i, (x, y) in enumerate(((160, 1180), (400, 1170), (640, 1180), (880, 1175))):
        f.effect(w(29, 7) + 0.05 * i, "sparkle", 0.5, x=x, y=y, s=0.6, seed=90 + i)
    f.sound(w(29, 2), "laugh_crowd", 1.0)
    f.sound(w(29, 7), "sparkle", 0.7)

    # ======================================================================= 30  Beto leaves, hurt (dusk + rain)
    t = B0[30]
    put(beto, t, 1200, G + 80, expr="cry", dir=-1, tilt=8)
    beto.walk(t, B1[30], 200)
    f.shot(t, B1[30], "street_dusk", (760, 1150, 1.3), (380, 1150, 1.4), cast=["beto"], e="lin")
    f.effect(t, "rain", B1[30] - t)
    f.sound(t, "sad", 0.7)

    # ======================================================================= 31  in the mirror: "Pelo menos eu gosto de mim."
    t = B0[31]
    put(beto, t, 540, G + 60, expr="cry", s=1.1)
    beto.at(w(31, 6), 0.2, expr="sad")
    beto.at(w(31, 9), 0.25, expr="smile")
    beto.talk(w(31, 6), B1[31] - 0.15)
    mf = lambda c: s2.mirror_frame(c, 540, 1040, 700, 1100)
    f.shot(t, B1[31], "bedroom", (540, 1050, 1.25), (540, 1030, 1.45), cast=["beto"], front=mf)
    f.sound(w(31, 9), "sparkle", 0.4)

    # ======================================================================= 32  the biceps grows a little
    t = B0[32]
    put(beto, t, 540, G + 60, expr="smile", s=1.1)
    beto.at(t + 0.1, 0.25, expr="proud", **FLEX)
    beto.at(w(32, 2), 0.5, "back", buff=0.45)
    f.shot(t, B1[32], "bedroom", (540, 1050, 1.6), (560, 1000, 2.2), cast=["beto"], front=mf)
    f.effect(w(32, 2), "sparkle", 0.6, x=420, y=1060, s=0.6, seed=100)
    f.effect(w(32, 2) + 0.2, "shine", 0.4, x=390, y=1040, s=0.6)
    f.sound(w(32, 2), "grow", 0.5)

    # ======================================================================= 33  Alfredo at the window: "Que fofo."
    t = B0[33]
    wall = f.prop("wall", s2.bedroom_wall, x=0, y=1300)
    put(beto, t, 330, G + 60, expr="proud", buff=0.45, **FLEX)
    put(alf, t, 820, 1450, buff=0.7, expr="smug", s=1.0, z=-600)
    alf.at(w(33, 3), 0.3, "out", y=1250)
    alf.talk(w(33, 6), B1[33] - 0.1)
    alf.at(w(33, 6), 0.1, armL=150, elbL=20)
    beto.at(w(33, 3) + 0.2, 0.15, expr="shock", lookx=0.9)
    f.shot(t, w(33, 3) + 0.4, "bedroom", (560, 1080, 1.05), (560, 1060, 1.12), cast=["beto", "alfredo"],
           props=["wall"])
    f.shot(w(33, 3) + 0.4, B1[33], "bedroom", (800, 850, 2.0), (800, 840, 2.2), cast=["beto", "alfredo"],
           props=["wall"])
    f.sound(w(33, 3), "whoosh", 0.6)

    # ======================================================================= 34  ...and the arm shrank again
    t = B0[34]
    put(beto, t, 540, G + 60, expr="shock", buff=0.45, s=1.1, **FLEX)
    beto.at(w(34, 3), 0.45, buff=-0.35, expr="cry", **WEAK)
    f.shot(t, B1[34] + 0.1, "bedroom", (540, 1050, 1.6), (540, 1020, 2.0), cast=["beto"], front=mf)
    f.sound(w(34, 3), "deflate", 0.9)
    f.sound(w(34, 3) + 0.4, "sad", 0.7)

    # ======================================================================= captions
    for b in range(len(WT)):
        words = PLAN["beats"][b]["text"].split()
        times = WT[b]
        for g0 in range(0, len(words), 3):
            grp = [(words[i].strip('"'), times[i]) for i in range(g0, min(len(words), g0 + 3))]
            t0 = grp[0][1]
            t1 = times[g0 + 3] if g0 + 3 < len(words) else B1[b]
            f.captions.append([t0, t1, "", "words", grp])
    for ov_ in json.load(open(os.path.join(SRC, "overlays.json"), encoding="utf8")):
        t0, t1, txt, style = ov_
        if txt == "POU! POU! POU!":
            t0, txt = pops[0], "POU! POU!|POU!"
        f.captions.append([t0, t1, txt, style])
    return f


def warp_to(film, new_dir):
    """Re-time a film staged on the old voice onto another recording of the same script (word by word)."""
    tn = json.load(open(os.path.join(new_dir, "timings.json")))
    old = [0.0] + [x[0] for x in TM["times"]] + [END]
    new = [0.0] + [x[0] for x in tn["times"]] + [tn["duration"]]
    for i in range(1, len(new)):                       # keep it strictly increasing
        new[i] = max(new[i], new[i - 1] + 0.01)
        old[i] = max(old[i], old[i - 1] + 0.001)

    def W(t):
        if t <= 0:
            return t
        for i in range(1, len(old)):
            if t <= old[i]:
                u = (t - old[i - 1]) / (old[i] - old[i - 1])
                return new[i - 1] + u * (new[i] - new[i - 1])
        return new[-1] + (t - old[-1])

    things = list(film.actors.values()) + list(film.props.values())
    for a in things:
        a.keys = [(W(t), max(0.0, W(t + d) - W(t)) if d > 0 else 0, e, v) for (t, d, e, v) in a.keys]
        a.keys.sort(key=lambda k: k[0])
        a.moves = [(W(t0), W(t1), k) for (t0, t1, k) in a.moves]
        if hasattr(a, "talks"):
            a.talks = [(W(t0), W(t1)) for (t0, t1) in a.talks]
    for sh in film.shots:
        sh["t0"], sh["t1"] = W(sh["t0"]), W(sh["t1"])
    film.fx = [(W(t), d, k, kw) for (t, d, k, kw) in film.fx]
    film.punches = [(W(t), a, d) for (t, a, d) in film.punches]
    film.shakes = [(W(t), d, a) for (t, d, a) in film.shakes]
    film.sfx = [[round(W(x[0]), 3)] + x[1:] for x in film.sfx]
    caps = []
    for cp in film.captions:
        cp = [W(cp[0]), W(cp[1])] + cp[2:]
        if cp[3] == "words":
            cp[4] = [(w_, W(s_)) for (w_, s_) in cp[4]]
        caps.append(cp)
    film.captions = caps
    film.duration = tn["duration"]
    return film


def check(film):
    import skia
    from .engine import draw_frame
    from PIL import Image
    tiles = []
    for b in range(len(B0)):
        for u in (0.1, 0.4, 0.7, 0.95):
            t = B0[b] + (B1[b] - B0[b]) * u
            surf = skia.Surface(W, H)
            draw_frame(film, t, surf.getCanvas())
            im = Image.fromarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3])
            tiles.append(im.resize((216, 384)))
    per = 6 * 4
    for s in range(0, len(tiles), per):
        o = Image.new("RGB", (216 * 4, 384 * 6))
        for i, im in enumerate(tiles[s:s + per]):
            o.paste(im, ((i % 4) * 216, (i // 4) * 384))
        o.save(os.path.join(CLIP, "check_%02d.jpg" % (s // per + 1)), quality=82)


VOICE = os.environ.get("VOICE_CLIP")         # e.g. bounce/clips/fortes_el (an ElevenLabs take of the same script)
if VOICE:
    CLIP = os.path.join(ROOT, "bounce", "clips", "fortes2d_el")


def main():
    film = build()
    vdir = os.path.join(ROOT, VOICE) if VOICE else SRC
    if VOICE:
        film = warp_to(film, vdir)
    os.makedirs(os.path.join(CLIP, "audio"), exist_ok=True)
    if "--check" in sys.argv:
        check(film)
        return
    fdir = os.path.join(CLIP, "frames")
    if os.path.isdir(fdir):
        for x in os.listdir(fdir):
            os.remove(os.path.join(fdir, x))
    t0 = time.time()
    n = render(film, fdir)
    print("drew %d frames in %.0fs" % (n, time.time() - t0), flush=True)
    sys.path.insert(0, os.path.join(ROOT, "bounce", "tools"))
    import post
    json.dump(json.load(open(os.path.join(vdir, "timings.json"))), open(os.path.join(CLIP, "timings.json"), "w"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(vdir, "audio", "vo.wav"),
                    os.path.join(CLIP, "audio", "vo.wav")], check=True)
    json.dump(sorted(s for s in film.sfx if s[2] > 0), open(os.path.join(CLIP, "sfx.json"), "w"))
    subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % film.duration], cwd=CLIP,
                   check=True)
    silent = os.path.join(CLIP, "silent.mp4")
    post.encode(fdir, silent, film.fps)
    out = os.path.join(CLIP, "out.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(CLIP, "audio", "final_audio.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("done ->", out, "total %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
