"""Give every script word a time in public/enoch/voiceover.mp3 by aligning the script to the whisperX transcript
(numbers, skipped quotes etc. are interpolated inside each chapter). Writes script-words.json."""
import json, re, difflib
S = json.load(open("sections.json"))
V = json.load(open("voiceover.json"))["word_segments"]
OFF = json.load(open("clip-offsets.json"))["chapters"]
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
out = []
for ci, (sec, off) in enumerate(zip(S, OFF)):
    a, b = off["start"], off["start"] + off["dur"]
    words = sec["text"].split()
    ref = [norm(w) for w in words]
    hyp = [w for w in V if "start" in w and a - 0.3 <= w["start"] < b + 0.3]
    hn = [norm(w["word"]) for w in hyp]
    t = [None] * len(words)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, hn, autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                t[i1 + k] = (hyp[j1 + k]["start"], hyp[j1 + k]["end"])
    # anchors at chapter edges, then interpolate gaps by character count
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
        out.append({"ch": ci + 1, "w": w, "t0": round(t[k][0], 3), "t1": round(t[k][1], 3)})
json.dump(out, open("script-words.json", "w"), ensure_ascii=False)
print(len(out), "words")
