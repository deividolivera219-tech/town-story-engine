"""Word timings for the user's own narration of 'Beto' (the audio is used untouched).

script.json holds the narration cut at its pauses (t0, t1, text; transcribed, then corrected by hand). Inside each
piece, words are spread over the voiced frames in proportion to their letters.
shortcut: word times are estimates (about +-0.2 s), good for captions and cuts; use a real aligner if lip sync matters.

python -m toon2d.beto_voice [clip=beto]   -> bounce/clips/<clip>/audio/vo.wav + timings.json
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", sys.argv[1] if len(sys.argv) > 1 else "beto")
AUD = os.path.join(CLIP, "audio")
SR = 44100
TAIL = 1.2                      # black after the last word


def main():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(AUD, "narracao_original.mp3"), "-f", "s16le",
                          "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    vo = np.frombuffer(raw, np.int16)
    x = vo.astype(np.float32) / 32768
    hop = SR // 100
    e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same"))[::hop] + 1e-9)
    voiced = e > e.max() - 38
    lines = []
    for seg in json.load(open(os.path.join(CLIP, "script.json"), encoding="utf8")):
        f0, f1 = int(seg["t0"] * 100), int(seg["t1"] * 100)
        fr = np.nonzero(voiced[f0:f1])[0] + f0                     # voiced frames of this piece
        ws = seg["text"].split()
        wt = np.array([len(w_.strip(".,:!?…")) + 1.5 for w_ in ws], float)
        edges = np.concatenate([[0], np.cumsum(wt)]) / wt.sum() * (len(fr) - 1)
        words = []
        for k, w_ in enumerate(ws):
            a, b = fr[int(edges[k])] / 100, fr[int(edges[k + 1])] / 100 + 0.01
            words.append((w_, round(a, 3), round(max(b, a + 0.08), 3)))
        lines.append(dict(who="NAR", text=seg["text"], words=words))
    vo = np.concatenate([vo, np.zeros(int(TAIL * SR), np.int16)])
    with wave.open(os.path.join(AUD, "vo.wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(vo.tobytes())
    dur = len(vo) / SR
    json.dump(dict(duration=round(dur, 3), black=round(dur - TAIL + 0.15, 3), lines=lines),
              open(os.path.join(AUD, "timings.json"), "w"), ensure_ascii=False, indent=0)
    assert all(l["words"][0][1] < l["words"][-1][2] for l in lines)
    print("lines", len(lines), "duration %.1f s" % dur)


if __name__ == "__main__":
    main()
