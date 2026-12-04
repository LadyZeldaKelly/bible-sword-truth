"""Episode 002 subtitles (.srt) in the approved script's wording, timed from script-words.json. Max 2 lines x 42 chars, cues break
at sentence/clause ends where possible."""
import json
W = json.load(open("script-words.json"))
cut = next(i for i, w in enumerate(W) if w["w"] == "©")   # the copyright line is on-screen only, not spoken
W = W[:cut]
MAXC, MAXD = 78, 6.0
def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}".replace(",1000", ",999")
def wrap(words):
    text = " ".join(words)
    if len(text) <= 42: return text
    best = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
    return " ".join(words[:best]) + "\n" + " ".join(words[best:])
cues, cur = [], []
for k, w in enumerate(W):
    cur.append(w)
    txt = " ".join(x["w"] for x in cur)
    nxt = W[k + 1] if k + 1 < len(W) else None
    end_sent = w["w"].endswith((".", "?", "!", '."', '?"', ':"'))
    clause = w["w"].endswith((",", ";", ":"))
    too_long = nxt is not None and len(txt) + 1 + len(nxt["w"]) > MAXC
    too_slow = cur[-1]["t1"] - cur[0]["t0"] > MAXD
    chap = nxt is not None and nxt["ch"] != w["ch"]
    if nxt is None or chap or end_sent and len(txt) > 25 or too_long or too_slow or (clause and len(txt) > 55):
        cues.append(cur); cur = []
out = []
for n, c in enumerate(cues, 1):
    a = c[0]["t0"]; b = max(c[-1]["t1"], a + 0.8)
    if n < len(cues): b = min(b + 0.25, cues[n][0]["t0"] - 0.04)
    out.append(f"{n}\n{ts(a)} --> {ts(b)}\n{wrap([x['w'] for x in c])}\n")
open("../Captions/the-dark-side-of-enoch-part-one.srt", "w").write("\n".join(out))
print(len(cues), "cues")
