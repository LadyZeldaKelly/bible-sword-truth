"""Episode 003 soundtrack: narration + environmental ambience + sound effects — NO music (Lady Zelda adds her own score).
Cues come from src/ep003-shots.json. Writes public/ep003/soundtrack.mp3 (-16 LUFS) for the edit and three separate
stems (narration / ambience / sfx, WAV) to out/ep003/stems/. Reuses the Part One and Episode One sounds plus the
seven new Episode 003 sounds (grass wind, lake at night, army camp, wings, dove, raven, clay tablet)."""
import json, os, subprocess
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
ROOT = "../../.."
P = json.load(open(f"{ROOT}/src/ep003-shots.json"))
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
A.update({k: load(f"{ROOT}/public/ep003/sfx/amb-{k}.mp3", af=LN) for k in ("grass-wind", "lake-night", "army-camp")})
ONE = {k: load(f"{ROOT}/public/ep002/sfx/sfx-{k}.mp3") for k in ("thunder-distant", "thunder-clap", "chains", "stone-seal", "scroll-roll")}
ONE.update({k: load(f"{ROOT}/public/sfx/{k}.mp3") for k in ("page-turn", "popup-fold", "book-close")})
ONE.update({k: load(f"{ROOT}/public/ep003/sfx/sfx-{k}.mp3") for k in ("bird-wings", "dove-call", "raven-call", "clay-tablet")})
def onset(x, lead=0.06):
    """trim leading near-silence so a cue time = the moment the main hit is heard"""
    w = int(0.01 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same"))
    i = int(np.argmax(e > e.max() * 0.25)); return x[max(0, i - int(lead * SR)):]
for k in ("page-turn", "popup-fold", "book-close", "clay-tablet"): ONE[k] = onset(ONE[k])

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

# ---- signature opening: library → Bible opens → pop-up rises → Canaan at dusk ----
bed("library", 0, 9.5, -16)
hit("page-turn", 4.35, -12)                                   # cover tips open (4.1–4.7 s)
for t in (6.3, 6.9, 7.5, 8.1): hit("popup-fold", t, -14)      # each layer snaps upright
bed("hermon-wind", 8.5, P["opening"] + 1.0, -20, fade=2.5)

WIND = {"B01", "B03", "B07", "B10", "B13", "B15", "B18", "B24", "B25", "B42", "B56", "B57", "B60", "B61", "B62", "B63", "B65",
        "A18", "A21", "A23", "A52", "A63", "A66", "A65"}
GRASS = {"B05", "B14", "B16", "B19", "B21", "B22", "B29", "B59"}
ARMY = {"B20", "B30", "B31", "B33", "B34", "B35", "B37"}
DESERT = {"B02", "B06", "B09", "B17", "B23", "B27", "B36", "B43", "B45", "B46", "B49", "A33", "A34", "A49", "A64", "A50"}
FIRE = {"B04", "B12", "B26", "B28", "B32", "B38", "B44", "B47", "B53", "B54", "B58", "A59"}
CAVE = {"A13", "A14", "A37", "A53", "B39", "B40"}
WATER = {"B48", "B50", "B51", "B52", "B64", "B11"}
RAIN = {"A62", "A32", "A46", "A47", "B41"}
THUNDER = {"A66": ("thunder-distant", 0.3, -8), "A23": ("thunder-clap", 1.2, -16), "B42": ("thunder-distant", 1.0, -8),
           "B63": ("thunder-distant", 1.2, -9), "B65": ("thunder-distant", 1.5, -12), "A62": ("thunder-clap", 2.0, -14)}
code = lambda s: (s.get("src") or "").split("/")[-1].split("-")[0]
seen = set()
for s in P["shots"]:
    k, c, t0, t1 = s["kind"], code(s), s["start"], s["end"] + 0.6
    first = c not in seen; seen.add(c)
    if k in ("presenter", "library", "note", "elhanan") or (k == "photo" and s.get("presenter")): bed("library", t0, t1, -20)
    if k == "img":
        for group, name, g in ((WIND, "hermon-wind", -21), (GRASS, "grass-wind", -21), (ARMY, "army-camp", -22), (DESERT, "desert-wind", -24),
                               (FIRE, "forge-fire", -20), (CAVE, "cave-drip", -21), (WATER, "lake-night", -20), (RAIN, "rain-storm", -23)):
            if c in group: bed(name, t0, t1, g)
        if c in THUNDER and first: n, dt, g = THUNDER[c]; hit(n, t0 + dt, g)
        if c in ("A47", "B61") and first: hit("chains", t0 + 0.8, -14)
        if c in ("A53", "B28") and first: hit("stone-seal", t0 + 1.0, -16)
        if c in ("B04", "B32") and first: hit("scroll-roll", t0 + 0.6, -10)
        if c == "B50": hit("bird-wings", t0 + 0.4, -12); hit("dove-call", t0 + 1.6, -16)
        if c == "B51": hit("raven-call", t0 + 0.8, -14); hit("bird-wings", t0 + 1.4, -14)
        if c == "B52": hit("bird-wings", t0 + 0.3, -14); hit("dove-call", t0 + 1.3, -15)
        if c == "B54": hit("clay-tablet", t0 + 1.0, -12)
    if k == "photo": hit("clay-tablet", t0 + 0.5, -12)
    if k == "words": hit("thunder-distant", t0 + 0.2, -8)
    if k in ("kjv", "elhanan"): hit("page-turn", t0 + 0.05, -16)
    if s.get("chapter"): hit("popup-fold", t0 + 0.1, -15)
    if k == "closing":
        dur = s["end"] - t0 + 0.6
        sig = max(6.0, dur - 1.0); sp = 14.0 / sig                    # the composition plays the reverse signature at this speed
        bed("hermon-wind", t0, t0 + 2.5, -22, fade=0.8)
        for t in (6.2, 6.8, 7.4, 8.0): hit("popup-fold", t0 + t / sp, -16)   # each layer lies flat
        hit("book-close", t0 + 9.85 / sp, -10)                              # cover shuts
        bed("library", t0 + 9.0 / sp, s["end"] + 0.6, -20)
    if k == "endcards": bed("library", t0, s["end"], -22, fade=3.0)

# ---- write ----
STEMS = f"{ROOT}/out/ep003/stems"
os.makedirs(STEMS, exist_ok=True)
def write(x, path, extra=()):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *extra, path],
                   input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)
write(voice + amb + sfx, "work/mix-raw.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/mix-raw.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR),
                "-c:a", "libmp3lame", "-b:a", "256k", f"{ROOT}/public/ep003/soundtrack.mp3"], check=True)
for name, x in (("narration", voice), ("ambience", amb), ("sfx", sfx)):
    write(x, f"{STEMS}/ep003-{name}.wav", ("-c:a", "pcm_s16le"))
print("written; total", round(TOTAL, 1), "s")
print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{ROOT}/public/ep003/soundtrack.mp3", "-af", "ebur128", "-f", "null", "-"],
                     capture_output=True, text=True).stderr.split("Summary:")[-1].strip()[:200])
