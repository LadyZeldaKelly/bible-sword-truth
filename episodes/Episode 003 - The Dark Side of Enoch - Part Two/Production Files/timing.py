"""Episode 003 — give every script word a time in public/ep003/voiceover.mp3 by aligning the approved narration
(../Narration/text/NN-*.txt, one file per recorded section) to the whisperX transcript (public/ep003/voiceover.json). Words whisper skipped (KJV quotes,
numbers) are interpolated by character count inside each section. Writes script-words.json (sec 0 = opening … 14 = closing)."""
import json, re, difflib
import os
S = [dict(text=open("../Narration/text/" + f).read()) for f in sorted(os.listdir("../Narration/text")) if f.endswith(".txt")]
V = json.load(open("../../../public/ep003/voiceover.json"))["word_segments"]
OFF = json.load(open("clip-offsets.json"))["sections"]
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))
out = []; matched = 0
for sec, off in zip(S, OFF):
    a, b = off["start"], off["start"] + off["dur"]
    words = sec["text"].split()
    ref = [norm(w) for w in words]
    hyp = [w for w in V if "start" in w and a - 0.3 <= w["start"] < b + 0.3]
    hn = [norm(w["word"]) for w in hyp]
    t = [None] * len(words)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, hn, autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                t[i1 + k] = (hyp[j1 + k]["start"], hyp[j1 + k]["end"]); matched += 1
    # whisper sometimes skips a quotation and stamps the following sentence at the START of the skipped stretch,
    # leaving a long silence afterwards. Un-match such runs (after >=5 unmatched words, before a >3 s gap).
    k = 0
    while k < len(t):
        if t[k] is None:
            j = k
            while j < len(t) and t[j] is None: j += 1
            if j - k >= 5 and j < len(t):
                lm, q, miss, hit = j, j + 1, 0, None
                while q < len(t) and q - j < 45:
                    if t[q] is None:
                        miss += 1
                        if miss >= 6: break
                    else:
                        miss = 0
                        if t[q][0] - t[lm][1] >= 3.0: hit = q; break
                        lm = q
                    q += 1
                if hit is not None:
                    for z in range(j, hit):
                        if t[z] is not None: t[z] = None; matched -= 1
                    k = hit; continue
            k = j
        k += 1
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
print(len(out), "words,", matched, "matched to whisper")
