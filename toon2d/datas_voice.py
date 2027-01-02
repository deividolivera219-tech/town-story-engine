"""Voice files for the date and town stories (see REVEAL): adds a breath between lines and writes word timings.

audio/words.json is the word list of a speech-to-text run on audio/el_raw.mp3; each '[emotion]' entry opens a line.
python -m toon2d.datas_voice <clip>   -> bounce/clips/<clip>/audio/vo.wav + timings.json
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
TAIL = 1.2                      # black after the last word
SPOKEN = dict(lembranca=84.8, banco=84.8, fila=84.8, calca=0, polo=0, jeans=0, flor=0, casaco=0, conjunto=0, regata=0, esmaga=0, cargo=0, canelada=0, cidade_ovos=0, poros=0, bota=0)     # narration length wanted: these land on 1:30, the others on 2:00
REVEAL = dict(barraco=(12, 13, 16), minuto=(12, 13, 16), maes=(12, 13, 16),
              ligacao=(6, 16, 17, 18), prato=(11, 16, 17), onibus=(10, 12, 15),
              lembranca=(7, 8, 10, 13, 14), banco=(10, 11, 12), fila=(8, 10, 11, 12), calca=(), polo=(), jeans=(), flor=(), casaco=(), conjunto=(), regata=(), esmaga=(), cargo=(), canelada=(), cidade_ovos=(), poros=(), bota=())     # lines that get a 3x longer breath


def main(clip):
    aud = os.path.join(ROOT, "bounce", "clips", clip, "audio")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(aud, "el_raw.mp3"), "-f", "s16le", "-ac", "1",
                          "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    vo = np.frombuffer(raw, np.int16).astype(np.float32)
    lines = []
    for x in json.load(open(os.path.join(aud, "words.json"), encoding="utf8")):
        if x["text"].startswith("["):
            lines.append([])
        else:
            lines[-1].append((x["text"], x["start"], x["end"]))
    n = open(os.path.join(aud, "..", "script.txt"), encoding="utf8").read().count("[")
    assert len(lines) == n and all(lines), [len(x) for x in lines]
    weight = np.array([3.0 if i in REVEAL[clip] else 1.0 for i in range(1, n)])
    extra = max(0.0, SPOKEN.get(clip, 114.3) - len(vo) / SR) * weight / weight.sum()
    hop = SR // 200
    e = np.sqrt(np.convolve(vo ** 2, np.ones(hop * 2) / (hop * 2), "same"))
    parts, out, a, shift = [], [], 0, 0.0
    fade = np.linspace(0, 1, hop)
    for i, ws in enumerate(lines):
        if i:
            lo, hi = int((lines[i - 1][-1][2] - 0.04) * SR), int((ws[0][1] + 0.01) * SR)
            b = lo + int(np.argmin(e[lo:hi]))                              # quietest spot between the two lines
            seg = vo[a:b].copy()
            seg[-hop:] *= fade[::-1]
            parts += [seg, np.zeros(int(extra[i - 1] * SR))]
            shift += int(extra[i - 1] * SR) / SR
            a = b
        out.append(dict(who="NAR", text=" ".join(x[0] for x in ws),
                        words=[(x[0], round(x[1] + shift, 3), round(x[2] + shift, 3)) for x in ws]))
    pcm = np.concatenate(parts + [vo[a:], np.zeros(int(TAIL * SR))]).astype(np.int16)
    with wave.open(os.path.join(aud, "vo.wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(pcm.tobytes())
    dur = len(pcm) / SR
    starts = [x[1] for ln in out for x in ln["words"]]
    assert starts == sorted(starts) and starts[-1] < dur - TAIL
    json.dump(dict(duration=round(dur, 3), black=round(dur - TAIL + 0.15, 3), lines=out),
              open(os.path.join(aud, "timings.json"), "w"), ensure_ascii=False, indent=0)
    print(clip, "%.1f s" % dur, "breath %.2f / %.2f" % (extra.min(), extra.max()))


if __name__ == "__main__":
    main(sys.argv[1])
