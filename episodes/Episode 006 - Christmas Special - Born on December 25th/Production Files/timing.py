"""Christmas Special — give every spoken word a time in public/ep006/voiceover.mp3: local chapter times (align.py) + the
chapter's offset + any Scripture holds before the word (clip-offsets.json, written by assemble.py). Writes script-words.json."""
import json, os
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import local_words
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OFF = json.load(open("clip-offsets.json"))["sections"]
out = []; matched = total = 0
for off in OFF:
    W, m = local_words(off["key"], off["raw"]); matched += m; total += len(W)
    shift = lambda x: off["start"] + x + sum(h for c, h, _ in off["holds"] if c <= x)
    for w, a, b in W:
        for c, h, _ in off["holds"]:
            if a < c < b: a = c           # a word whose whisper start runs into a Scripture hold starts after the hold
        out.append({"ch": off["n"], "w": w, "t0": round(shift(a), 3), "t1": round(shift(b), 3)})
json.dump(out, open("script-words.json", "w"), ensure_ascii=False)
print(len(out), "words,", matched, "matched to whisper", f"({100*matched/total:.0f}%)")
