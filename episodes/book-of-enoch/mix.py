"""Soundtrack for The Book of Enoch: narration + music (M1 main / M2 darker for chapters 4, 5, 7) ducked under the voice
+ ambience and paper SFX cued from src/enoch-shots.json. Writes public/enoch/soundtrack.mp3 (-16 LUFS) and separate
stems (narration / music / sfx) to out/enoch/stems/ — the brief keeps the three tracks separate."""
import json, os, subprocess
import numpy as np

SR = 48000
ROOT = "../.."
P = json.load(open(f"{ROOT}/src/enoch-shots.json"))
TOTAL = P["total"]
N = int(TOTAL * SR)

def load(path, mono=True, af=None):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, *(["-af", af] if af else []), "-f", "f32le", "-ac", "1" if mono else "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def db(x): return 10 ** (x / 20)

voice = np.zeros(N, np.float32)
v = load("work/voiceover.wav"); voice[:min(N, len(v))] = v[:N]

# ---- music ----
LN = "loudnorm=I=-20:TP=-2:LRA=11"
M = {"M1": load(f"{ROOT}/public/music/M1-main-bed-120s.mp3", af=LN), "M2": load(f"{ROOT}/public/music/M2-darker-bed-120s.mp3", af=LN)}
def looped(track, n, offset=0):
    t = M[track]; xf = int(2.0 * SR); out = np.zeros(n, np.float32); pos = 0; first = True
    up, dn = np.linspace(0, 1, xf, dtype=np.float32), np.linspace(1, 0, xf, dtype=np.float32)
    while pos < n:
        ch = (t[offset % (len(t) - xf):] if first else t).copy()
        if not first: ch[:xf] *= up
        ch[-xf:] *= dn
        L = min(len(ch), n - pos); out[pos:pos + L] += ch[:L]
        pos += len(ch) - xf; first = False
    return out

chap = {s["ch"]: s["start"] for s in reversed(P["shots"])}
dark = {4, 5, 7}
segs, cur, a = [], "M1", 0.0
for ch in range(2, 14):
    want = "M2" if ch in dark else "M1"
    if want != cur:
        segs.append((a, chap[ch], cur)); a, cur = chap[ch], want
segs.append((a, TOTAL, cur))
music = np.zeros(N, np.float32); XF = int(3.0 * SR)
for k, (s0, s1, tr) in enumerate(segs):
    i0, i1 = int(s0 * SR), min(N, int(s1 * SR) + (XF if k < len(segs) - 1 else 0))
    part = looped(tr, i1 - i0, offset=int(17 * SR) * k)
    if k > 0: part[:XF] *= np.linspace(0, 1, XF, dtype=np.float32)
    if k < len(segs) - 1: part[-XF:] *= np.linspace(1, 0, XF, dtype=np.float32)
    music[i0:i1] += part

# duck under speech: speech mask from narration energy (attack 0.25 s, release 1.0 s)
hop = int(0.05 * SR)
e = np.sqrt(np.convolve(voice ** 2, np.ones(hop) / hop, mode="same") + 1e-12)
speech = (e > db(-45)).astype(np.float32)
env = np.zeros_like(speech); g = 0.0
for i in range(0, N, hop):  # coarse envelope, then interpolate
    tgt = speech[i]; g += (tgt - g) * (1 - np.exp(-hop / ((0.25 if tgt > g else 1.0) * SR))); env[i:i + hop] = g
mgain = db(-5) * (1 - env) + db(-16) * env          # relative to the normalised bed
op = int(P["opening"] * SR)
mgain[:op] = db(-2)                                   # the signature opening plays the music up
mgain[:int(0.5 * SR)] *= np.linspace(0, 1, int(0.5 * SR))
end_fade = int(6 * SR); mgain[-end_fade:] *= np.linspace(1, 0, end_fade)
music *= mgain

# ---- ambience + paper SFX ----
sfx = np.zeros(N, np.float32)
A = {k: load(f"{ROOT}/public/sfx/amb-{k}.mp3") for k in ("library", "desert-wind", "cave-drip")}
ONE = {k: load(f"{ROOT}/public/sfx/{k}.mp3") for k in ("page-turn", "popup-fold", "book-close")}
def bed(name, t0, t1, gain_db):
    i0, i1 = int(t0 * SR), min(N, int(t1 * SR)); n = i1 - i0
    if n <= 0: return
    a = np.tile(A[name], n // len(A[name]) + 2)[:n] * db(gain_db)
    f = min(int(1.2 * SR), n // 3); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    sfx[i0:i1] += a
def hit(name, t, gain_db):
    i = int(t * SR); x = ONE[name] * db(gain_db); L = min(len(x), N - i)
    if L > 0: sfx[i:i + L] += x[:L]

bed("library", 0, 4.2, -14)                     # opening: library room
hit("page-turn", 4.3, -10)                      # cover opens
for t in (6.0, 6.6, 7.2, 7.8): hit("popup-fold", t, -12)
WIND = {"c01d-preflood-valley", "c02-enoch-path", "c02f-empty-path", "c07-qumran", "c10a-aksum-stelae"}
for s in P["shots"]:
    k, d = s["kind"], s["end"] - s["start"]
    if k in ("presenter", "library", "note"): bed("library", s["start"], s["end"] + 0.6, -20)
    if k == "img" and s.get("src") in WIND: bed("desert-wind", s["start"], s["end"] + 0.6, -22)
    if k == "img" and s.get("src") == "c07c-cave-jars": bed("cave-drip", s["start"], s["end"] + 0.6, -18)
    if k in ("kjv", "enoch"): hit("page-turn", s["start"] + 0.05, -14)
    if s.get("chapter"): hit("popup-fold", s["start"] + 0.1, -14)
    if k == "closing":
        bed("library", s["start"] + 9.0, s["end"] + 0.6, -20)
        for j, t in enumerate((4.2, 4.8, 5.4, 6.0)): hit("popup-fold", s["start"] + t, -15)  # layers fold back down
        hit("book-close", s["start"] + 9.5, -9)

# ---- write ----
os.makedirs(f"{ROOT}/out/enoch/stems", exist_ok=True)
def write(x, path, extra=()):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *extra, path],
                   input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)
mix = voice + music + sfx
write(mix, "work/mix-raw.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/mix-raw.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR),
                "-c:a", "libmp3lame", "-b:a", "256k", f"{ROOT}/public/enoch/soundtrack.mp3"], check=True)
for name, x in (("narration", voice), ("music", music), ("sfx", sfx)):
    write(x, f"{ROOT}/out/enoch/stems/enoch-{name}.wav", ("-c:a", "pcm_s16le"))
print("music segments:", [(round(a, 1), round(b, 1), t) for a, b, t in segs])
print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{ROOT}/public/enoch/soundtrack.mp3", "-af", "ebur128", "-f", "null", "-"],
                     capture_output=True, text=True).stderr.split("Summary:")[-1].strip()[:200])
