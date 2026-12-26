"""Lay out the 2-minute cut's narration: each VOZ 1 line is cut out of its ElevenLabs take, sped up a little
(pitch kept) and placed after a designed gap; Destino's only line is the user's own recording, untouched.

python -m toon2d.vingadores2_voice   -> bounce/clips/vingadores2/audio/vo.wav + timings.json
"""
import json
import os
import subprocess
import wave

import numpy as np

from .vingadores_voice import spoken

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "vingadores2")
AUD = os.path.join(CLIP, "audio")
SR = 44100
TEMPO = 1.15                      # fits the cut under 2:05
# silence before each line (seconds of the final timeline): beats for the action, pauses before the jokes
GAPS = [0.3, 0.18, 0.3, 2.0, 0.6,             # 1: L3 after the face-plant + laughs, L4 after the lightning
        0.35, 0.25, 0.95,                       # 2: L7 after the spider bite
        0.35, 0.2, 0.2, 0.2, 0.2,              # 3: the four heroes
        0.4, 0.18, 0.25, 0.6, 0.3,             # 4: L16 after the heroes laugh
        3.0, 0.2, 0.2, 0.2, 0.8,               # 5: Destino's silent arrival; L22 after his silent stare
        1.8, 0.2, 0.2, 0.2,                    # 6: the fight
        0.9, 0.3]                              # 7: Destino watching the fallen
AFTER_VOZ1 = 1.8                  # Lucas smashes the machine, powers return
PRE_DESTINO = 1.2                 # wide silhouette, before he speaks
DESTINO_CUT = (0.0, 12.3, 0.8)    # from the user's recording: start, end, fade-out (the music bed under it stays)
STARE = 1.4                       # silence, then hard cut to black
BLACK = 0.6
# Destino's words in his recording (measured: speech bursts + transcription of each window)
DESTINO_WORDS = [("O", 0.1, 0.3), ("inferno", 1.95, 2.3), ("responde", 2.3, 2.9), ("a", 2.95, 3.1),
                 ("mim...", 3.1, 3.6), ("...pois", 6.8, 7.2), ("EU", 7.3, 7.5), ("SOU", 8.6, 9.0),
                 ("DESTINO!", 10.15, 11.0)]


def _pcm(path, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path] + (["-af", af] if af else []) + \
          ["-f", "s16le", "-ac", "1", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.int16)


def main():
    script = json.load(open(os.path.join(CLIP, "script.json"), encoding="utf8"))
    parts, lines, t, g = [], [], 0.0, 0
    for i, blk in enumerate(script):
        take = os.path.join(AUD, "b%02d.mp3" % i)
        ws = spoken(json.load(open(os.path.join(AUD, "b%02d.json" % i), encoding="utf8")))
        k = 0
        for who, text, _ in blk["lines"]:
            n = len(text.split())
            got = ws[k:k + n]
            assert [x[0] for x in got] == text.split(), (i, text)
            k += n
            a, b = max(0.0, got[0][1] - 0.03), got[-1][2] + 0.08
            if who == "FERRO" and text.startswith("Esse"):
                a = 6.45                                    # keep the laugh before his joke
            pcm = _pcm(take, "atrim=%.3f:%.3f,asetpts=N/SR/TB,atempo=%.3f" % (a, b, TEMPO))
            gap = GAPS[g]
            g += 1
            parts += [np.zeros(int(gap * SR), np.int16), pcm]
            t += gap
            lines.append(dict(who=who, scene=blk["scene"], text=text,
                              words=[(x[0], round(t + (x[1] - a) / TEMPO, 3), round(t + (x[2] - a) / TEMPO, 3))
                                     for x in got]))
            t += len(pcm) / SR
    assert g == len(GAPS)
    t_voz1 = t
    t += AFTER_VOZ1 + PRE_DESTINO
    parts.append(np.zeros(int((AFTER_VOZ1 + PRE_DESTINO) * SR), np.int16))
    s0, s1, fade = DESTINO_CUT
    des = _pcm(os.path.join(AUD, "destino_original.wav"),
               "atrim=%.2f:%.2f,asetpts=N/SR/TB,afade=t=out:st=%.2f:d=%.2f" % (s0, s1, s1 - s0 - fade, fade))
    lines.append(dict(who="DESTINO", scene=8, text=" ".join(x[0] for x in DESTINO_WORDS),
                      words=[(x[0], round(t + x[1] - s0, 3), round(t + x[2] - s0, 3)) for x in DESTINO_WORDS]))
    t_des = t
    parts.append(des)
    t += len(des) / SR
    t_black = t + STARE
    parts.append(np.zeros(int((STARE + BLACK) * SR), np.int16))
    vo = np.concatenate(parts)
    with wave.open(os.path.join(AUD, "vo.wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(vo.tobytes())
    dur = len(vo) / SR
    json.dump(dict(duration=round(dur, 3), voz1_end=round(t_voz1, 3), ending=round(t_voz1 + AFTER_VOZ1, 3), destino=round(t_des, 3),
                   black=round(t_black, 3), lines=lines),
              open(os.path.join(AUD, "timings.json"), "w"), ensure_ascii=False, indent=0)
    print("lines", len(lines), "duration %.1f s" % dur, "destino at %.1f" % t_des, "black at %.1f" % t_black)
    assert 115 <= dur <= 125, dur


if __name__ == "__main__":
    main()
