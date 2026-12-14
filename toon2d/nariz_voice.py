"""script.json for an ElevenLabs take: the speech runs are split into sentences by syllable count.

python -m toon2d.nariz_voice [clip=nariz] && python -m toon2d.beto_voice <clip>
"""
import json
import os
import re
import sys

from .sonho_voice import load, runs, partition

CLIP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bounce", "clips",
                    sys.argv[1] if len(sys.argv) > 1 else "nariz")


def main():
    text = open(os.path.join(CLIP, "script.txt"), encoding="utf8").read()
    sents = [s for ln in text.splitlines() if ln.strip() for s in re.split(r"(?<=[.!]) (?=[A-Z])", ln.strip())]
    syl = [len(re.findall(r"[aeiouáéíóúâêôãõày]+", s.lower())) for s in sents]
    R = runs(load(os.path.join(CLIP, "audio", "narracao_original.mp3")))
    out = [dict(t0=round(R[a][0], 2), t1=round(R[b - 1][1], 2), text=s)
           for (a, b), s in zip(partition(R, syl), sents)]
    json.dump(out, open(os.path.join(CLIP, "script.json"), "w"), ensure_ascii=False, indent=0)
    assert len(out) == len(sents) and all(o["t0"] < o["t1"] for o in out)
    for o in out:
        print("%6.2f %6.2f  %s" % (o["t0"], o["t1"], o["text"][:70]))


if __name__ == "__main__":
    main()
