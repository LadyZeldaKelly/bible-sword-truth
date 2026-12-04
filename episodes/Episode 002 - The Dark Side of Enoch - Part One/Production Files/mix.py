"""Episode 002 soundtrack: narration + environmental ambience + sound effects — NO music (Lady Zelda adds her own score).
Cues come from src/ep002-shots.json. Writes public/ep002/soundtrack.mp3 (-16 LUFS) for the edit and three separate
stems (narration / ambience / sfx, WAV) to out/ep002/stems/ (production order §12: separate tracks)."""
import json, os, subprocess
import numpy as np

SR = 48000
ROOT = "../../.."
P = json.load(open(f"{ROOT}/src/ep002-shots.json"))
TOTAL = P["total"]
N = int(TOTAL * SR)

def load(path, af=None):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, *(["-af", af] if af else []), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def db(x): return 10 ** (x / 20)

voice = np.zeros(N, np.float32)
v = load("work/voiceover.wav"); voice[:min(N, len(v))] = v[:N]

LN = "loudnorm=I=-20:TP=-3:LRA=11"
A = {k: load(f"{ROOT}/public/ep002/sfx/amb-{k}.mp3", af=LN) for k in ("hermon-wind", "rain-storm", "forge-fire")}
A.update({k: load(f"{ROOT}/public/sfx/amb-{k}.mp3", af=LN) for k in ("library", "desert-wind", "cave-drip")})
ONE = {k: load(f"{ROOT}/public/ep002/sfx/sfx-{k}.mp3") for k in ("thunder-distant", "thunder-clap", "anvil", "chains", "stone-seal", "ark-building", "scroll-roll")}
ONE.update({k: load(f"{ROOT}/public/sfx/{k}.mp3") for k in ("page-turn", "popup-fold", "book-close")})
def onset(x, lead=0.06):
    """trim leading near-silence so a cue time = the moment the main hit is heard (page-turn peaks 1.0 s in, popup-fold 1.4 s, book-close 1.2 s)"""
    w = int(0.01 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same"))
    i = int(np.argmax(e > e.max() * 0.25)); return x[max(0, i - int(lead * SR)):]
for k in ("page-turn", "popup-fold", "book-close"): ONE[k] = onset(ONE[k])

amb = np.zeros(N, np.float32)
sfx = np.zeros(N, np.float32)
def bed(name, t0, t1, gain_db, fade=1.2):
    i0, i1 = int(t0 * SR), min(N, int(t1 * SR)); n = i1 - i0
    if n <= 0: return
    a = np.tile(A[name], n // len(A[name]) + 2)[:n] * db(gain_db)
    f = min(int(fade * SR), n // 3); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    amb[i0:i1] += a
def hit(name, t, gain_db):
    i = int(t * SR); x = ONE[name] * db(gain_db); L = min(len(x), N - i)
    if L > 0 and i >= 0: sfx[i:i + L] += x[:L]

# ---- signature opening: library → Bible opens → pop-up rises → Hermon under storm clouds ----
bed("library", 0, 9.5, -16)
hit("page-turn", 4.35, -12)                                   # cover tips open (4.1–4.7 s)
for t in (6.3, 6.9, 7.5, 8.1): hit("popup-fold", t, -14)      # each layer snaps upright (rise starts 6.0 + 0.6·i)
bed("hermon-wind", 8.5, 21.0, -20, fade=2.5)
hit("thunder-distant", 11.0, -4)

WIND = {"A01", "A02", "A11", "A17", "A18", "A20", "A21", "A22", "A23", "A24", "A52", "A57", "A58", "HP5"}
DESERT = {"A03", "A04", "A08", "A12", "A44", "A48", "A49", "A64", "A67"}
FIRE = {"A05", "A06", "A25", "A26", "A27", "A28", "A30", "A38", "A41", "A56", "A59", "A60", "A65"}
CAVE = {"A13", "A14", "A37", "A53"}
RAIN = {"A62"}
THUNDER = {"A02": ("thunder-distant", 1.0, -6), "A23": ("thunder-clap", 1.5, -14), "A21": ("thunder-distant", 2.0, -8),
           "A42": ("thunder-distant", 1.0, -8), "A62": ("thunder-clap", 2.0, -12), "A46": ("thunder-distant", 1.5, -10)}
code = lambda s: (s.get("src") or "").split("/")[-1].split("-")[0]
for s in P["shots"]:
    k, c, t0, t1 = s["kind"], code(s), s["start"], s["end"] + 0.6
    if s["start"] < P["opening"]: c = "HP5"
    if k in ("presenter", "library", "note"): bed("library", t0, t1, -20)
    if k == "img":
        if c in WIND: bed("hermon-wind", t0, t1, -21)
        if c in DESERT: bed("desert-wind", t0, t1, -24)
        if c in FIRE: bed("forge-fire", t0, t1, -19)
        if c in CAVE: bed("cave-drip", t0, t1, -21)
        if c in RAIN: bed("rain-storm", t0, t1, -22)
        if c in THUNDER: n, dt, g = THUNDER[c]; hit(n, t0 + dt, g)
        if c in ("A06", "A25", "A41"): hit("anvil", t0 + 0.8, -15)
        if c in ("A47", "A50"): hit("chains", t0 + 0.8, -14)
        if c in ("A48", "A53"): hit("stone-seal", t0 + 1.0, -16)
        if c == "A61": hit("ark-building", t0 + 0.3, -16)
        if c in ("A58",): hit("scroll-roll", t0 + 0.6, -8)
    if k in ("kjv", "enoch"): hit("page-turn", t0 + 0.05, -16)
    if s.get("chapter"): hit("popup-fold", t0 + 0.1, -15)
    if k == "closing":
        bed("library", t0 + 9.0, s["end"] + 0.6, -20)
        for t in (6.2, 6.8, 7.4, 8.0): hit("popup-fold", t0 + t, -16)   # each layer lies flat (reverse of the rise)
        hit("book-close", t0 + 9.85, -10)                               # cover shuts (reverse 9.3–9.9 s)
    if k == "endcards": bed("library", t0, s["end"], -22, fade=3.0)

# ---- write ----
STEMS = f"{ROOT}/out/ep002/stems"
os.makedirs(STEMS, exist_ok=True)
def write(x, path, extra=()):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *extra, path],
                   input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)
write(voice + amb + sfx, "work/mix-raw.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/mix-raw.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR),
                "-c:a", "libmp3lame", "-b:a", "256k", f"{ROOT}/public/ep002/soundtrack.mp3"], check=True)
for name, x in (("narration", voice), ("ambience", amb), ("sfx", sfx)):
    write(x, f"{STEMS}/ep002-{name}.wav", ("-c:a", "pcm_s16le"))
print("written; total", round(TOTAL, 1), "s")
print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{ROOT}/public/ep002/soundtrack.mp3", "-af", "ebur128", "-f", "null", "-"],
                     capture_output=True, text=True).stderr.split("Summary:")[-1].strip()[:200])
