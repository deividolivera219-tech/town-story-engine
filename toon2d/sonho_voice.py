"""Two-voice narration for "o sonho de Lucas": the narrator's take with Lucas's lines from his own take.

python -m toon2d.sonho_voice [target_seconds=119]

Reads bounce/clips/sonho/script.txt (one sentence per line), audio/narrador_raw.mp3 (the whole script) and
audio/lucas_raw.mp3 (only Lucas's lines, in order). Finds every sentence in both takes from the pauses
(sentence lengths ~ syllables), puts Lucas's lines in place of the narrator's, evens out the pauses and
writes audio/vo.wav + timings.json (every word timed).
"""
import json
import os
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "audio_tools"))
import narrate as N  # noqa: E402

CLIP = os.path.join(ROOT, "bounce", "clips", "sonho")
SR = 48000
LUCAS = (11, 16, 32)                     # script lines Lucas says (0-based)
INTRO = (10, 15, 31)                     # the lines just before them, missing from the narrator's take:
                                         # audio/narrador_extra.mp3 (same voice, these 3 lines in order);
                                         # until it exists they are timed silence


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def runs(a, min_gap=0.14):
    """Stretches of speech, split at pauses of at least min_gap seconds."""
    db = N.envelope_db(a, SR)
    on = db > np.percentile(db, 95) - 36
    out, s = [], None
    for i, v in enumerate(np.append(on, False)):
        if v and s is None:
            s = i
        if not v and s is not None:
            out.append([s * 0.01, i * 0.01])
            s = None
    merged = []
    for r in out:
        if merged and r[0] - merged[-1][1] < min_gap:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    return [r for r in merged if r[1] - r[0] > 0.06]


def partition(R, weights, inner_cost=2.5):
    """Split the speech runs R into len(weights) contiguous groups whose lengths best match the weights."""
    S, M = len(weights), len(R)
    rate = (sum(e - s for s, e in R)) / sum(weights)
    INF = 1e18
    best = np.full((S + 1, M + 1), INF)
    back = np.zeros((S + 1, M + 1), int)
    best[0, 0] = 0
    for j in range(1, S + 1):
        want = rate * weights[j - 1]
        for b in range(j, M - (S - j) + 1):
            for a in range(max(j - 1, b - 40), b):
                if best[j - 1, a] >= INF:
                    continue
                dur = R[b - 1][1] - R[a][0]
                inner = sum(R[k + 1][0] - R[k][1] for k in range(a, b - 1))
                c = best[j - 1, a] + (dur - want) ** 2 / want + inner_cost * inner ** 2
                if c < best[j, b]:
                    best[j, b], back[j, b] = c, a
    groups, b = [], M
    for j in range(S, 0, -1):
        a = back[j, b]
        groups.append((a, b))
        b = a
    return groups[::-1]


def narrator_words(a, R, toks, starts):
    """Word times in the narrator's take: aligner times, with each line start pulled onto the nearest
    start of speech (the aligner drifts up to ~1 s); times in between are stretched to match."""
    T = N.fill(N.aligner()(np.interp(np.arange(0, len(a), SR / N.SR), np.arange(len(a)), a), toks),
               toks, len(a) / SR)
    rs = [r[0] for r in R]
    old, new, used = [0.0], [0.0], -1
    for k in starts:
        t = T[k][0]
        cand = [j for j in range(used + 1, len(rs)) if abs(rs[j] - t) < 1.3]
        if cand:
            j = min(cand, key=lambda j: abs(rs[j] - t))
            if rs[j] > new[-1] and t > old[-1]:
                old.append(t); new.append(rs[j]); used = j
    old.append(len(a) / SR); new.append(len(a) / SR)
    return [[float(np.interp(x, old, new)) for x in se] for se in T]


def words_in(R, toks):
    """Assign words to runs (each run >= 1 word) by weight, then spread words inside each run."""
    ws = [N.weight(t) for t in toks]
    M, n = len(R), len(toks)
    if M == 1 or M > n:
        R = [[R[0][0], R[-1][1]]]
        M = 1
    rate = sum(e - s for s, e in R) / sum(ws)
    INF = 1e18
    best = np.full((M + 1, n + 1), INF)
    back = np.zeros((M + 1, n + 1), int)
    best[0, 0] = 0
    for r in range(1, M + 1):
        dur = R[r - 1][1] - R[r - 1][0]
        for b in range(r, n - (M - r) + 1):
            for a in range(r - 1, b):
                if best[r - 1, a] >= INF:
                    continue
                want = rate * sum(ws[a:b])
                c = best[r - 1, a] + (dur - want) ** 2 / want
                if c < best[r, b]:
                    best[r, b], back[r, b] = c, a
    cuts, b = [], n
    for r in range(M, 0, -1):
        a = back[r, b]
        cuts.append((a, b))
        b = a
    out = [None] * n
    for r, (a, b) in enumerate(cuts[::-1]):
        s, e = R[r]
        t = s
        tot = sum(ws[a:b])
        for k in range(a, b):
            d = (e - s) * ws[k] / tot
            out[k] = [t, t + d]
            t += d
    return out


def main():
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 119.0
    lines = [ln.split() for ln in open(os.path.join(CLIP, "script.txt"), encoding="utf8").read().splitlines()
             if ln.strip()]
    nar = load(os.path.join(CLIP, "audio", "narrador_raw.mp3"))
    luc = load(os.path.join(CLIP, "audio", "lucas_raw.mp3"))
    rms = lambda a: np.sqrt(np.mean(a[np.abs(a) > 0.02] ** 2))  # noqa: E731
    luc = luc * (rms(nar) / rms(luc))
    Rn, Rl = runs(nar), runs(luc)
    # narrator: every line except Lucas's and the three intros, in order
    nl = [i for i in range(len(lines)) if i not in LUCAS + INTRO]
    ntoks, starts, owner = [], [], []
    for i in nl:
        starts.append(len(ntoks))
        ntoks += lines[i]
        owner += [i] * len(lines[i])
    TN = narrator_words(nar, Rn, ntoks, starts)
    # Lucas: his three lines, split at his take's pauses
    gl = partition(Rl, [sum(N.weight(t) for t in lines[i]) for i in LUCAS])
    xp = os.path.join(CLIP, "audio", "narrador_extra.mp3")
    ext = load(xp) * 1.0 if os.path.exists(xp) else None
    if ext is not None:
        Rx = runs(ext)
        gx = partition(Rx, [sum(N.weight(t) for t in lines[i]) for i in INTRO])
    # where each intro + Lucas line goes: the pause after the narrator's line before them
    ins = {}
    for i in INTRO:
        k = max(j for j in range(len(ntoks)) if owner[j] == i - 1)
        endt = TN[k][1]
        ins[i] = min(range(len(Rn) - 1), key=lambda g: abs(0.5 * (Rn[g][1] + Rn[g + 1][0]) - endt))
    fade = int(SR * 0.006)
    pieces, pos = [], 0.0

    def put(src, s, e, gap):
        nonlocal pos
        if pieces:
            pieces.append(np.zeros(int(gap * SR), np.float32))
            pos += gap
        s0, e0 = max(0.0, s - 0.04), e + 0.07
        seg = src[int(s0 * SR):int(e0 * SR)].copy()
        seg[:fade] *= np.linspace(0, 1, fade)
        seg[-fade:] *= np.linspace(1, 0, fade)
        start = pos
        pieces.append(seg)
        pos += len(seg) / SR
        return start - s0                      # shift: new time = old time + shift

    times = {}
    shifts = []
    calm = TN[starts[nl.index(20)]][0]           # second half: a little more air between lines
    for g, (s, e) in enumerate(Rn):
        if g:
            gap0 = s - Rn[g - 1][1] - 0.11
            gap = min(max(gap0, 0.05), 0.42 if s < calm else 0.55)
            gap = gap if gap0 > 0.25 else max(0.03, gap0)
        else:
            gap = 0
        shifts.append((s, e, put(nar, s, e, gap)))
        for i0 in INTRO:
            if ins[i0] != g:
                continue
            if ext is not None:
                a, b = gx[INTRO.index(i0)]
                R = Rx[a:b]
                wt = words_in(R, lines[i0])
                last = None
                for (ls, le) in R:
                    sh = put(ext, ls, le, 0.45 if last is None else min(0.3, ls - last))
                    for j, (ws_, we_) in enumerate(wt):
                        if ls - 0.001 <= ws_ < le + 0.001:
                            times[(i0, j)] = [ws_ + sh, we_ + sh]
                    last = le
            else:                                    # placeholder: silence as long as the line would be
                d = 0.16 * sum(N.weight(t) for t in lines[i0])
                pieces.append(np.zeros(int((0.45 + d) * SR), np.float32))
                wt = words_in([[0.0, d]], lines[i0])
                for j, (ws_, we_) in enumerate(wt):
                    times[(i0, j)] = [pos + 0.45 + ws_, pos + 0.45 + we_]
                pos += 0.45 + d
            i = i0 + 1
            if True:
                a, b = gl[LUCAS.index(i)]
                R = Rl[a:b]
                wt = words_in(R, lines[i])
                last = None
                for (ls, le) in R:
                    sh = put(luc, ls, le, 0.55 if last is None else min(0.35, ls - last))
                    for j, (ws_, we_) in enumerate(wt):
                        if ls - 0.001 <= ws_ < le + 0.001:
                            times[(i, j)] = [ws_ + sh, we_ + sh]
                    last = le
    for n, (ws_, we_) in enumerate(TN):
        mid = 0.5 * (ws_ + we_)
        s, e, sh = min(shifts, key=lambda x: 0 if x[0] <= mid <= x[1] else min(abs(mid - x[0]), abs(mid - x[1])))
        i = owner[n]
        j = n - starts[nl.index(i)]
        times[(i, j)] = [min(max(ws_, s - 0.04), e) + sh, min(max(we_, s), e + 0.07) + sh]
    audio = np.concatenate(pieces + [np.zeros(int(0.8 * SR), np.float32)])
    dur0 = len(audio) / SR
    speed = min(1.10, max(1.0, dur0 / target))
    tmp = os.path.join(CLIP, "audio", "_joined.wav")
    import wave
    w = wave.open(tmp, "w")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-filter:a", "atempo=%.4f" % speed, "-ar", "48000",
                    "-ac", "1", os.path.join(CLIP, "audio", "vo.wav")], check=True)
    toks, tt = [], []
    for i, ln in enumerate(lines):
        for j, t in enumerate(ln):
            toks.append(t)
            tt.append([round(times[(i, j)][0] / speed, 3), round(times[(i, j)][1] / speed, 3)])
    for k in range(1, len(tt)):                  # keep starts increasing
        tt[k][0] = max(tt[k][0], tt[k - 1][0] + 0.02)
    json.dump(dict(words=toks, times=tt, duration=round(dur0 / speed, 3), lines=[len(ln) for ln in lines]),
              open(os.path.join(CLIP, "timings.json"), "w"), indent=0)
    print("length %.1fs -> %.1fs (speed %.3f); Lucas after narrator pauses %s"
          % (dur0, dur0 / speed, speed, [round(Rn[ins[i]][1], 2) for i in INTRO]))
    k = 0
    for i, ln in enumerate(lines):
        print("%2d %6.2f %s" % (i, tt[k][0], " ".join(ln[:5])))
        k += len(ln)


if __name__ == "__main__":
    main()
