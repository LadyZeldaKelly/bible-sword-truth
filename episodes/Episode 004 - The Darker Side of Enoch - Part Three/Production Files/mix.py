"""Episode 004 (Part Three: Demons) soundtrack: narration + environmental ambience + sound effects — NO music
(Lady Zelda adds her own score). Cues come from src/ep004-shots.json. Writes public/ep004/soundtrack.mp3 (-16 LUFS)
for the edit and three separate stems (narration / ambience / sfx, WAV) to out/ep004/stems/.
Sounds: the six new Part Three sounds (Watchers wind, spirit air, giant rumble, swine/water, door creak, room tone)
plus the shared library/book sounds and earlier ambience/SFX beds (sounds only — no reused images)."""
import json, os, subprocess
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
ROOT = "../../.."
P = json.load(open(f"{ROOT}/src/ep004-shots.json"))
TOTAL = P["total"]
N = int(TOTAL * SR)

def load(path, af=None):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, *(["-af", af] if af else []), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def db(x): return 10 ** (x / 20)

voice = np.zeros(N, np.float32)
v = load(f"{ROOT}/public/ep004/voiceover.mp3"); voice[:min(N, len(v))] = v[:N]

LN = "loudnorm=I=-20:TP=-3:LRA=11"
A = {k: load(f"{ROOT}/public/ep004/sfx/amb-{k}.mp3", af=LN) for k in ("watchers-wind", "spirit-air", "room-tone")}
A.update({k: load(f"{ROOT}/public/sfx/amb-{k}.mp3", af=LN) for k in ("library", "desert-wind", "cave-drip")})
A.update({k: load(f"{ROOT}/public/ep003/sfx/amb-{k}.mp3", af=LN) for k in ("lake-night", "grass-wind")})
A["rain-storm"] = load(f"{ROOT}/public/ep002/sfx/amb-rain-storm.mp3", af=LN)
ONE = {k: load(f"{ROOT}/public/ep002/sfx/sfx-{k}.mp3") for k in ("thunder-distant", "thunder-clap", "chains", "stone-seal", "scroll-roll")}
ONE.update({k: load(f"{ROOT}/public/sfx/{k}.mp3") for k in ("page-turn", "popup-fold", "book-close")})
ONE.update({k: load(f"{ROOT}/public/ep004/sfx/sfx-{k}.mp3", af=LN) for k in ("giant-rumble", "swine-water", "door-creak-wind")})
def onset(x, lead=0.06):
    """trim leading near-silence so a cue time = the moment the main hit is heard"""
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

# ---- signature opening: library → Bible opens → pop-up rises → Mount Hermon / ancient city at night ----
bed("library", 0, 9.5, -16)
hit("page-turn", 4.35, -12)                                   # cover tips open (4.1–4.7 s)
for t in (6.3, 6.9, 7.5, 8.1): hit("popup-fold", t, -14)      # each layer snaps upright
bed("watchers-wind", 8.5, P["opening"] + 1.0, -20, fade=2.5)

WIND = {"D02", "D04", "D06", "D07", "D08", "D18", "D19", "D22", "D28", "D29", "D31", "D55", "D56", "D63"}
SPIRIT = {"D10", "D11", "D12", "D13", "D14", "D15", "D21", "D26", "D30", "D33", "D34", "D35", "D36", "D39", "D40", "D41",
          "D42", "D48", "D53", "D58", "D61", "D62", "D65"}
DESERT = {"D05", "D09", "D17", "D20", "D24", "D25", "D27", "D32", "D35", "D37", "D38", "D39", "D43", "D57", "D66"}
CAVE = {"D01", "D13", "D16", "D44", "D45", "D48"}
WATER = {"D16", "D44", "D45", "D46", "D47", "D49", "D50", "D51", "D52"}
ROOM = {"D03", "D34", "D36", "D40", "D54", "D59", "D60", "D61", "D62", "D64"}
GRASS = {"D67"}
RAIN = {"D18", "D19"}
GAIN = {"watchers-wind": -21, "spirit-air": -19, "desert-wind": -25, "cave-drip": -22, "lake-night": -21, "room-tone": -18,
        "grass-wind": -22, "rain-storm": -24}
GROUPS = ((WIND, "watchers-wind"), (SPIRIT, "spirit-air"), (DESERT, "desert-wind"), (CAVE, "cave-drip"), (WATER, "lake-night"),
          (ROOM, "room-tone"), (GRASS, "grass-wind"), (RAIN, "rain-storm"))
THUNDER = {"D18": ("thunder-distant", 0.4, -8), "D19": ("thunder-clap", 1.2, -15), "D22": ("thunder-distant", 1.0, -10),
           "D55": ("thunder-distant", 1.5, -12)}
code = lambda s: (s.get("src") or "").split("/")[-1].split("-")[0]
seen = set()
for s in P["shots"]:
    k, c, t0, t1 = s["kind"], code(s), s["start"], s["end"] + 0.6
    first = c not in seen; seen.add(c)
    if k in ("presenter", "library"): bed("library", t0, t1, -20)
    if k == "img":
        for group, name in GROUPS:
            if c in group: bed(name, t0, t1, GAIN[name])
        if c in THUNDER and first: n, dt, g = THUNDER[c]; hit(n, t0 + dt, g)
        if c in ("D17", "D09", "D57") and first: hit("giant-rumble", t0 + 0.3, -10)
        if c == "D47": hit("swine-water", t0 + 0.4, -8)
        if c == "D63": hit("door-creak-wind", t0 + 0.2, -8)
        if c in ("D11", "D31") and first: hit("chains", t0 + 0.8, -14)
        if c == "D53" and first: hit("stone-seal", t0 + 1.0, -16)
        if c in ("D03", "D60") and first: hit("scroll-roll", t0 + 0.6, -10)
    if k == "words": hit("thunder-distant", t0 + 0.2, -8)
    if k == "kjv": hit("page-turn", t0 + 0.05, -16)
    if s.get("chapter"): hit("popup-fold", t0 + 0.1, -15)
    if k == "closing":
        sp = 14.0 / 8.0                                               # the composition plays the reverse signature in 8 s
        bed("watchers-wind", t0, t0 + 2.5, -22, fade=0.8)
        for t in (6.2, 6.8, 7.4, 8.0): hit("popup-fold", t0 + t / sp, -16)   # each layer lies flat
        hit("book-close", t0 + 9.85 / sp, -10)                              # cover shuts
        bed("library", t0 + 9.0 / sp, s["end"] + 0.6, -20)
    if k == "endcards": bed("library", t0, s["end"], -22, fade=3.0)

# ---- write ----
STEMS = f"{ROOT}/out/ep004/stems"
os.makedirs(STEMS, exist_ok=True); os.makedirs("work", exist_ok=True)
def write(x, path, extra=()):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *extra, path],
                   input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)
write(voice + amb + sfx, "work/mix-raw.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/mix-raw.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR),
                "-c:a", "libmp3lame", "-b:a", "256k", f"{ROOT}/public/ep004/soundtrack.mp3"], check=True)
for name, x in (("narration", voice), ("ambience", amb), ("sfx", sfx)):
    write(x, f"{STEMS}/ep004-{name}.wav", ("-c:a", "pcm_s16le"))
print("written; total", round(TOTAL, 1), "s")
print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{ROOT}/public/ep004/soundtrack.mp3", "-af", "ebur128", "-f", "null", "-"],
                     capture_output=True, text=True).stderr.split("Summary:")[-1].strip()[:200])
