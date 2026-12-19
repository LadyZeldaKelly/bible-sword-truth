"""Part Four — give every script word a time in public/ep005/voiceover.mp3 by aligning the approved narration
(../Approved Script/sections.json) to the per-file whisper words (P4_word_timings.json) + each file's offset.
Unmatched words (skipped quotes, numbers) are interpolated by character count. Writes script-words.json."""
import json, re, difflib, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("../Approved Script/sections.json"))
V = json.load(open("P4_word_timings.json"))
OFF = json.load(open("clip-offsets.json"))["sections"]
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))
out = []; matched = total = 0
for off in OFF:
    a, b = off["start"], off["start"] + off["dur"]
    words = S[off["key"]].split()
    hyp = [dict(w, start=w["start"] + a, end=w["end"] + a) for w in V[off["key"]]]
    ref = [norm(w) for w in words]; hn = [norm(w["word"]) for w in hyp]
    t = [None] * len(words)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, hn, autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i2 - i1): t[i1 + k] = (hyp[j1 + k]["start"], hyp[j1 + k]["end"]); matched += 1
    total += len(words)
    if t[0] is None: t[0] = (a, a)
    if t[-1] is None: t[-1] = (b - 0.2, b)
    i = 0
    while i < len(t):
        if t[i] is None:
            j = i
            while t[j] is None: j += 1
            t0, t1 = t[i - 1][1], t[j][0]
            L = [len(w) + 1 for w in words[i:j]]; tot = sum(L); acc = 0
            for k in range(i, j):
                s0 = t0 + (t1 - t0) * acc / tot; acc += L[k - i]; s1 = t0 + (t1 - t0) * acc / tot
                t[k] = (s0, s1)
            i = j
        i += 1
    for k, w in enumerate(words):
        out.append({"ch": off["n"], "w": w, "t0": round(t[k][0], 3), "t1": round(t[k][1], 3)})
json.dump(out, open("script-words.json", "w"), ensure_ascii=False)
print(len(out), "words,", matched, "matched to whisper", f"({100*matched/total:.0f}%)")
