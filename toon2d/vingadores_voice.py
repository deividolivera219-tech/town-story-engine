"""Join the ElevenLabs takes (audio/bNN.mp3 + bNN.json word times) into one narration with per-line word timings.

python -m toon2d.vingadores_voice   -> bounce/clips/vingadores/audio/vo.wav + timings.json
"""
import json
import os
import subprocess

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, "bounce", "clips", "vingadores")
AUD = os.path.join(CLIP, "audio")
SR = 44100
GAP_SAME, GAP_SCENE = 0.25, 0.55          # silence between takes of one scene / between scenes


def _pcm(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16)


def spoken(words):
    """Drop the [audio tags] (which can be split over two tokens) and keep (word, start, end)."""
    out, inside = [], False
    for w in words:
        tx = w["text"]
        if tx.startswith("["):
            inside = True
        if not inside:
            out.append((tx, w["start"], w["end"]))
        if tx.endswith("]"):
            inside = False
    return out


def main():
    script = json.load(open(os.path.join(CLIP, "script.json"), encoding="utf8"))
    parts, lines, t, prev_scene = [], [], 0.0, None
    for i, blk in enumerate(script):
        if prev_scene is not None:
            gap = GAP_SAME if blk["scene"] == prev_scene else GAP_SCENE
            parts.append(np.zeros(int(gap * SR), np.int16))
            t += gap
        pcm = _pcm(os.path.join(AUD, "b%02d.mp3" % i))
        ws = spoken(json.load(open(os.path.join(AUD, "b%02d.json" % i), encoding="utf8")))
        k = 0
        for who, text, _ in blk["lines"]:
            n = len(text.split())
            got = ws[k:k + n]
            assert [g[0] for g in got] == text.split(), (i, text, [g[0] for g in got])
            lines.append(dict(who=who, scene=blk["scene"], text=text,
                              words=[(g[0], round(t + g[1], 3), round(t + g[2], 3)) for g in got]))
            k += n
        assert k == len(ws), (i, ws[k:])
        parts.append(pcm)
        t += len(pcm) / SR
        prev_scene = blk["scene"]
    parts.append(np.zeros(int(1.5 * SR), np.int16))        # room for the last joke to land
    t += 1.5
    vo = np.concatenate(parts)
    import wave
    with wave.open(os.path.join(AUD, "vo.wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(vo.tobytes())
    json.dump(dict(duration=round(len(vo) / SR, 3), lines=lines), open(os.path.join(AUD, "timings.json"), "w"),
              ensure_ascii=False, indent=0)
    print("lines", len(lines), "duration %.1f s" % (len(vo) / SR))


if __name__ == "__main__":
    main()
