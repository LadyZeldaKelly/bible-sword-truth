"""Shared helper: local (per-chapter file) times for every word of the approved chapter text (Narration/chapters/NN.txt),
aligned to the whisper words in Narration/chapters/word-timings.json; unmatched words interpolated by character count."""
import json, re, difflib, os
HERE = os.path.dirname(os.path.abspath(__file__))
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))
V = json.load(open(f"{HERE}/../Narration/chapters/word-timings.json"))

def local_words(key, dur):
    words = open(f"{HERE}/../Narration/chapters/{key[:2]}.txt").read().split()
    hyp = V[key]
    ref = [norm(w) for w in words]; hn = [norm(w[0]) for w in hyp]
    t = [None] * len(words); matched = 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, hn, autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i2 - i1): t[i1 + k] = (hyp[j1 + k][1], hyp[j1 + k][2]); matched += 1
    if t[0] is None: t[0] = (0.0, 0.0)
    if t[-1] is None: t[-1] = (dur - 0.2, dur)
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
    return [(w, a, b) for w, (a, b) in zip(words, t)], matched

def scripture_ends():
    """the screen text of each SCRIPTURE block in the approved screenplay (verbatim), in order"""
    out, cur, mode = [], [], False
    for ln in open(f"{HERE}/../Approved Script/screenplay.md").read().splitlines():
        s = ln.strip()
        if s.startswith("**SCRIPTURE"): mode, cur = True, []; continue
        if mode and s.startswith("—"): out.append((" ".join(cur), s.lstrip("— ").strip())); mode = False; continue
        if mode and s: cur.append(s)
    return out
