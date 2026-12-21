"""Christmas Special — assemble the approved chapter narration (Narration/chapters/NN-*.mp3, eleven_v4, approved 21 Dec).
Same method as Part Four: each chapter loudness-normalised (-18 LUFS), narration starts 6 s into (the opening lands in the C01 village before the first cut) the signature opening,
2.0 s between chapters (a beat for each chapter card). NEW for the Christmas Special (brief: "allow time to read Scripture on
screen"): a 1.6 s silent hold is inserted in the pause after each of the 20 Scripture passages, so the card stays up after
the last word. Nothing is cut from the narration. Writes work/voiceover.wav, public/ep006/voiceover.mp3, clip-offsets.json."""
import json, os, subprocess
import numpy as np
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import local_words, scripture_ends, norm
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
LEAD, GAP, TAIL, HOLD = 6.0, 2.0, 2.0, 1.6
CH = "../Narration/chapters"
FILES = sorted(f for f in os.listdir(CH) if f.endswith(".mp3") and f[:2].isdigit())
assert len(FILES) == 13, FILES
os.makedirs("work", exist_ok=True)
def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-af", "loudnorm=I=-18:TP=-2:LRA=11", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
SCR = scripture_ends()
assert len(SCR) == 20, len(SCR)
si = 0
chunks, offs, t = [np.zeros(int(LEAD * SR), np.float32)], [], LEAD
for i, f in enumerate(FILES):
    if i: chunks.append(np.zeros(int(GAP * SR), np.float32)); t += GAP
    x = load(f"{CH}/{f}"); dur = len(x) / SR
    W, _ = local_words(f[:-4], dur); WN = [norm(w) for w, _, _ in W]
    holds = []
    while si < len(SCR):
        tail = [norm(w) for w in SCR[si][0].split()][-6:]
        hit = [k for k in range(len(WN) - len(tail) + 1) if WN[k:k + len(tail)] == tail]
        if not hit: break
        k = hit[0] + len(tail) - 1
        if k + 1 < len(W):
            a, b = int((W[k][2] - 0.1) * SR), int((W[k + 1][1] + 0.5) * SR)   # quietest 50 ms in the pause
            fr = int(0.05 * SR); e = [float(np.mean(x[j:j + fr] ** 2)) for j in range(a, b - fr, fr // 4)]
            cut = (a + int(np.argmin(e)) * (fr // 4) + fr // 2) / SR
            holds.append([round(cut, 3), HOLD, SCR[si][1]])
        si += 1
    pieces, prev = [], 0
    for cut, h, _ in holds:
        c = int(cut * SR); pieces += [x[prev:c], np.zeros(int(h * SR), np.float32)]; prev = c
    pieces.append(x[prev:]); y = np.concatenate(pieces)
    d = len(y) / SR
    offs.append({"n": i, "key": f[:-4], "file": f, "start": round(t, 3), "dur": round(d, 3), "raw": round(dur, 3), "holds": holds})
    chunks.append(y); t += d
assert si == 20, f"only {si} Scripture passages found"
chunks.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
v = np.concatenate(chunks)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", "work/voiceover.wav"],
               input=np.clip(v, -1, 1).astype(np.float32).tobytes(), check=True)
os.makedirs("../../../public/ep006", exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/voiceover.wav", "-c:a", "libmp3lame", "-b:a", "192k", "../../../public/ep006/voiceover.mp3"], check=True)
json.dump({"lead": LEAD, "gap": GAP, "hold": HOLD, "sections": offs, "total": round(t, 3)}, open("clip-offsets.json", "w"), indent=1, ensure_ascii=False)
for o in offs: print(f"{o['start']:7.1f} {o['dur']:6.1f}  {o['key']}  holds: {', '.join(h[2] for h in o['holds'])}")
print(f"total {t:.1f}s = {int(t//60)}:{t%60:04.1f}")
