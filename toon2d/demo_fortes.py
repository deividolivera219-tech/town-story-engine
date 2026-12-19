"""2D test: the first 4 lines of "fortes" (0 - 11.85 s), with the real voice + word timings.

python -m toon2d.demo_fortes [--frames 1,60,120]   -> bounce/clips/fortes2d/out.mp4
"""
import json
import os
import subprocess
import sys
import time

from . import character as ch
from . import scenes as sc
from .engine import Film, render

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "bounce", "clips", "fortes")
CLIP = os.path.join(ROOT, "bounce", "clips", "fortes2d")
END = 11.85
G = 1450          # floor line


def looks():
    return dict(
        dono=ch.Look(skin="tan", shirt=0xE2453C, pants=0x2E3240, shoes=0x222222, hair=0x2A1A12, hair_style="short"),
        leo=ch.Look(skin="light", shirt=0x7B5CD6, pants=0x34495E, shoes=0xF2F2F2, hair=0x1E1A1A, hair_style="short"),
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

    # ------------------------------------------------ 0.00-2.77 "Nesse mundo, ninguém precisa de academia."
    dono = f.actor("dono", L["dono"], x=760, y=G + 40, s=1.05, buff=1.3, expr="sad", armL=4, armR=4, tilt=-6,
                   lookx=-0.6, looky=0.6)
    dono.at(1.20, 0.2, expr="cry", tilt=4, armL=40, elbL=110, armR=40, elbR=110)       # hands to face
    sign = f.prop("sign", sc.closed_sign, x=540, y=-600, rot=0.0, s=1.0)
    sign.at(0.05, 0.38, "out", y=1010)
    for k, (tt, r) in enumerate(((0.43, 14), (0.65, -10), (0.86, 7), (1.05, -4), (1.22, 0))):
        sign.at(tt, 0.2, "ease", rot=r)
    weed = f.prop("weed", sc.tumbleweed, x=-250, y=G + 120, rot=0.0, s=0.9)
    weed.at(0.30, 2.4, "lin", x=1450, rot=900)
    f.shot(0.0, 1.20, "gym", (540, 1080, 0.98), (540, 1060, 1.06), cast=["dono"], props=["sign", "weed"])
    f.shot(1.20, 2.77, "gym", (720, 1010, 2.0), (730, 990, 2.3), cast=["dono"], props=["weed"])
    f.effect(0.43, "dust", 0.6, x=540, y=1010, s=1.0)
    f.shake(0.43, 0.35, 26)
    f.punch(1.83, 0.10)
    f.sound(0.05, "whoosh", 0.8)
    f.sound(0.43, "thud", 1.0)
    f.sound(0.45, "metal", 0.7)
    f.sound(1.25, "sad", 0.8)

    # ------------------------------------------------ 2.77-6.01 "Você fica forte quando está perto de quem gosta."
    leo = f.actor("leo", L["leo"], x=330, y=G + 60, s=1.0, expr="sad", lookx=0.0)
    leo.at(3.0, 0.2, lookx=0.9, expr="happy", armR=110, elbR=40)                      # sees her, waves
    leo.at(3.6, 0.2, armR=8, elbR=10)
    bia = f.actor("bia", L["bia"], x=1350, y=G + 60, s=1.0, expr="joy", dir=-1)
    bia.walk(2.80, 3.85, 700, kind="run")
    bia.at(3.85, 0.15, lookx=-0.9, expr="happy")
    for a, x in ((leo, 455), (bia, 615)):                                              # hug
        a.at(4.36, 0.22, "out", x=x)
    leo.at(4.36, 0.22, armR=60, elbR=60, lean=6, expr="joy")
    bia.at(4.36, 0.22, armL=60, elbL=60, lean=-6, expr="joy")
    for a in (leo, bia):
        a.at(3.92, 0.45, "back", buff=1.25)
    leo.at(5.18, 0.18, "back", x=420, lean=0, armR=105, elbR=105, armL=105, elbL=105, expr="proud", buff=1.6)
    bia.at(5.18, 0.18, "back", x=650, lean=0, armL=105, elbL=105, armR=105, elbR=105, expr="proud", buff=1.5)
    f.shot(2.77, 4.34, "street", (560, 1180, 1.10), (560, 1160, 1.22), cast=["leo", "bia"])
    f.shot(4.34, 6.01, "street", (540, 1060, 1.65), (540, 1040, 1.85), cast=["leo", "bia"])
    f.effect(3.92, "rays", 1.0, x=540, y=1150, s=1.0)
    f.effect(3.92, "sparkle", 0.7, x=330, y=1150, s=1.2, seed=5)
    f.effect(3.96, "sparkle", 0.7, x=700, y=1150, s=1.2, seed=6)
    f.effect(4.45, "hearts", 1.4, x=540, y=900, s=1.2)
    f.effect(5.18, "rays", 0.85, x=540, y=1150, s=1.0, color=0xFFD36B)
    f.effect(5.30, "shine", 0.4, x=330, y=990, s=1.0)
    f.effect(5.40, "shine", 0.4, x=760, y=990, s=1.0)
    f.punch(3.92, 0.10)
    f.punch(5.18, 0.14)
    f.sound(2.80, "whoosh", 0.7)
    f.sound(3.92, "grow", 0.9)
    f.sound(3.95, "sparkle", 0.6)
    f.sound(4.40, "pop", 0.6)
    f.sound(5.18, "ding", 0.6)

    # ------------------------------------------------ 6.01-9.14 "O padeiro abraçava a esposa e levantava o forno."
    pad = f.actor("padeiro", L["padeiro"], x=560, y=G + 32, s=1.0, expr="smile", lookx=0.8)
    esp = f.actor("esposa", L["esposa"], x=840, y=G + 30, s=0.97, expr="smile", lookx=-0.8)
    pad.at(6.45, 0.22, "out", x=630, armR=60, elbR=60, lean=6, expr="joy")
    esp.at(6.45, 0.22, "out", x=770, armL=60, elbL=60, lean=-6, expr="love")
    pad.at(6.95, 0.45, "back", buff=1.7)
    # lift shot: he is behind the oven, then raises it overhead
    pad.at(7.60, 0, x=900, lean=0, armL=30, elbL=10, armR=30, elbR=10, expr="effort", squash=0.92)
    esp.at(7.60, 0, x=470, lean=0, armL=20, elbL=120, armR=20, elbR=120, expr="shock", lookx=0.9)
    pad.at(7.74, 0.32, "back", armL=168, elbL=8, armR=168, elbR=8, squash=1.0, jump=0)
    pad.at(8.33, 0.2, expr="proud")
    esp.at(8.10, 0.2, expr="love", jump=40)
    esp.at(8.35, 0.2, jump=0)
    esp.at(8.60, 0.2, jump=40)
    esp.at(8.85, 0.2, jump=0)
    ov = f.prop("oven", sc.oven, x=1230, y=G - 30, s=1.0)
    ov.at(7.60, 0, x=900, y=G + 40, s=1.0)
    ov.at(7.74, 0.32, "back", y=G - 440)
    f.shot(6.01, 7.60, "bakery", (700, 1130, 1.3), (700, 1080, 1.5), cast=["padeiro", "esposa"], props=["oven"],
           front=lambda c: sc.counter(c, -560, 430))
    f.shot(7.60, 9.14, "bakery", (720, 1150, 0.95), (720, 1000, 1.05), cast=["padeiro", "esposa"], props=["oven"],
           front=lambda c: sc.counter(c, -560, 300))
    f.effect(6.50, "hearts", 1.3, x=700, y=900, s=1.0, seed=9)
    f.effect(6.95, "sparkle", 0.7, x=630, y=1100, s=1.3, seed=7)
    f.effect(6.95, "rays", 0.8, x=630, y=1100, s=1.0)
    f.effect(7.76, "dust", 0.7, x=900, y=G + 50, s=1.3, seed=8)
    f.effect(8.33, "burst", 0.45, x=900, y=G - 700, s=1.0)
    f.effect(8.40, "sparkle", 0.6, x=900, y=G - 700, s=1.5, seed=10)
    f.shake(7.76, 0.45, 30)
    f.punch(6.95, 0.10)
    f.punch(8.33, 0.12)
    f.sound(6.45, "cloth", 0.7)
    f.sound(6.95, "grow", 0.9)
    f.sound(7.76, "metal_heavy", 1.0)
    f.sound(7.78, "thud", 0.8)
    f.sound(8.33, "ding", 0.6)

    # ------------------------------------------------ 9.14-11.85 "A vovó via o neto e arrancava uma árvore."
    vov = f.actor("vovo", L["vovo"], x=60, y=G + 40, s=1.0, expr="neutral", lookx=0.6)
    net = f.actor("neto", L["neto"], x=1300, y=G + 60, s=1.0, expr="joy", dir=-1)
    net.walk(9.30, 10.05, 520, kind="run")
    net.at(10.05, 0.15, armR=150, elbR=20, expr="happy", lookx=-0.8)
    vov.at(9.62, 0.12, expr="shock")
    vov.at(9.85, 0.15, expr="love")
    # rip shot
    vov.at(10.15, 0, x=560, y=G + 80, expr="love", lookx=0.8)
    net.at(10.15, 0, x=140, y=G + 140, armR=8, elbR=10, expr="happy", lookx=0.8)
    vov.at(10.20, 0.4, "back", buff=1.8, expr="angry")
    vov.at(10.31, 0.15, armR=65, elbR=0, armL=60, elbL=40, lean=10, expr="effort")
    vov.at(10.80, 0.30, "back", armR=170, elbR=8, armL=170, elbL=8, lean=0, expr="proud")
    net.at(10.40, 0.15, expr="shock", jump=0)
    tree = f.prop("tree", sc.big_tree, x=800, y=G + 70, rot=0.0, s=1.0, lift=0.0)
    hole = f.prop("hole", sc.hole, x=800, y=G + 72, k=0.0)
    hole.at(10.38, 0.1, k=1.0)
    tree.at(10.33, 0.30, "out", lift=150, rot=-8)
    tree.at(10.80, 0.32, "back", x=560, lift=G + 70 - 930, rot=0, z=-200)
    f.shot(9.14, 10.15, "garden", (400, 1130, 1.15), (330, 1080, 1.35), cast=["vovo", "neto"])
    f.shot(10.15, END + 0.1, "garden", (580, 1080, 1.1), (560, 880, 1.12), cast=["vovo", "neto"],
           props=["hole", "tree"])
    f.effect(9.85, "hearts", 1.2, x=60, y=850, s=1.0, seed=11)
    f.effect(10.20, "rays", 0.7, x=560, y=1150, s=1.0)
    f.effect(10.20, "sparkle", 0.6, x=560, y=1150, s=1.3, seed=12)
    f.effect(10.36, "dirt", 0.9, x=800, y=G + 60, s=1.0)
    f.effect(10.36, "dust", 0.7, x=800, y=G + 70, s=1.4, seed=13)
    f.effect(11.20, "burst", 0.45, x=560, y=560, s=1.2)
    f.effect(11.22, "speed", 0.6)
    f.shake(10.36, 0.5, 34)
    f.punch(11.20, 0.12)
    f.sound(9.30, "whoosh", 0.6)
    f.sound(9.85, "sparkle", 0.6)
    f.sound(10.20, "grow", 0.9)
    f.sound(10.36, "rip", 1.0)
    f.sound(10.38, "thud", 0.9)
    f.sound(11.20, "punch", 0.9)
    return f


def main():
    only = None
    if "--frames" in sys.argv:
        only = [int(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
    film = build()
    fdir = os.path.join(CLIP, "frames") if not only else os.path.join(CLIP, "pick")
    os.makedirs(os.path.join(CLIP, "audio"), exist_ok=True)
    if not only:
        for x in os.listdir(fdir) if os.path.isdir(fdir) else []:
            os.remove(os.path.join(fdir, x))
    t0 = time.time()
    n = render(film, fdir, only=only)
    dt = time.time() - t0
    print("drew %d frames in %.1fs (%.0f ms/frame)" % (n, dt, dt * 1000 / max(1, n)), flush=True)
    if only:
        return
    # ---- sound, captions, encode: the existing pipeline
    sys.path.insert(0, os.path.join(ROOT, "bounce", "tools"))
    import post
    tm = json.load(open(os.path.join(SRC, "timings.json")))
    words, times = [], []
    for w, ts in zip(tm["words"], tm["times"]):
        if ts[0] < END:
            words.append(w)
            times.append(ts)
    json.dump(dict(words=words, times=times, duration=END), open(os.path.join(CLIP, "timings.json"), "w"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(SRC, "audio", "vo.wav"), "-t", "%.2f" % END,
                    os.path.join(CLIP, "audio", "vo.wav")], check=True)
    json.dump(sorted(film.sfx), open(os.path.join(CLIP, "sfx.json"), "w"))
    caps = []
    for k, w in enumerate(words):
        t1 = times[k + 1][0] if k + 1 < len(words) else END
        txt = w.strip('".,!?;:').lower()
        if txt:
            caps.append([times[k][0], t1, txt, "word"])
    caps.append([0.15, 2.7, "REGRA: PERTO DE QUEM VOCÊ GOSTA, VOCÊ FICA FORTE", "rule"])
    post.captions(fdir, dict(fps=film.fps, captions=caps, effects=[]))
    subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % END], cwd=CLIP, check=True)
    post.sheet(fdir, CLIP, film.fps, per=film.fps * 3, cols=8, w=120)
    silent = os.path.join(CLIP, "silent.mp4")
    post.encode(fdir, silent, film.fps)
    out = os.path.join(CLIP, "out.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(CLIP, "audio", "final_audio.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("done ->", out, "total %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
