"""Part Four (The Final Judgment) soundtrack: narration + environmental ambience + sound effects — NO music
(Lady Zelda adds her own score). Cues come from src/ep005-shots.json. Writes public/ep005/soundtrack.mp3 (-16 LUFS)
and three stems (narration / ambience / sfx, WAV) to out/ep005/stems/.
No new sounds were generated: the channel's existing ambience and SFX are reused (sounds only — no reused images)."""
import json, os, subprocess
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
ROOT = "../../.."
P = json.load(open(f"{ROOT}/src/ep005-shots.json"))
TOTAL = P["total"]
N = int(TOTAL * SR)

def load(path, af=None):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, *(["-af", af] if af else []), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def db(x): return 10 ** (x / 20)

voice = np.zeros(N, np.float32)
v = load(f"{ROOT}/public/ep005/voiceover.mp3"); voice[:min(N, len(v))] = v[:N]

LN = "loudnorm=I=-20:TP=-3:LRA=11"
A = {k: load(f"{ROOT}/public/ep004/sfx/amb-{k}.mp3", af=LN) for k in ("watchers-wind", "spirit-air", "room-tone")}
A.update({k: load(f"{ROOT}/public/sfx/amb-{k}.mp3", af=LN) for k in ("library", "desert-wind", "cave-drip")})
A.update({k: load(f"{ROOT}/public/ep003/sfx/amb-{k}.mp3", af=LN) for k in ("lake-night", "grass-wind")})
A["rain-storm"] = load(f"{ROOT}/public/ep002/sfx/amb-rain-storm.mp3", af=LN)
ONE = {k: load(f"{ROOT}/public/ep002/sfx/sfx-{k}.mp3") for k in ("thunder-distant", "thunder-clap", "chains", "stone-seal", "scroll-roll")}
ONE.update({k: load(f"{ROOT}/public/sfx/{k}.mp3") for k in ("page-turn", "popup-fold", "book-close")})
ONE.update({k: load(f"{ROOT}/public/ep004/sfx/sfx-{k}.mp3", af=LN) for k in ("giant-rumble", "door-creak-wind")})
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

# ---- signature opening: library → Bible opens → pop-up rises → storm range / hillside tombs ----
bed("library", 0, 9.5, -16)
hit("page-turn", 4.35, -12)                                   # cover tips open (4.1–4.7 s)
for t in (6.3, 6.9, 7.5, 8.1): hit("popup-fold", t, -14)      # each layer snaps upright
bed("watchers-wind", 8.5, P["opening"] + 1.0, -20, fade=2.5)

WIND = {"E01", "E02", "E07", "E08", "E11", "E12", "E31", "E32", "E33", "E34", "E35", "E49"}
SPIRIT = {"E03", "E15", "E16", "E17", "E19", "E21", "E24", "E28", "E29", "E45", "E51"}
DESERT = {"E13", "E14", "E20", "E22", "E39", "E51"}
CAVE = {"E03", "E15", "E16", "E17", "E18", "E38", "E52"}
WATER = {"E05", "E25", "E26", "E27", "E28", "E29", "E30", "E50", "E53"}
ROOM = {"E04", "E06", "E09", "E23", "E37", "E40", "E41", "E42", "E43", "E44", "E54", "E56"}
GRASS = {"E36", "E46", "E47", "E48", "E55"}
RAIN = {"E11"}
GAIN = {"watchers-wind": -21, "spirit-air": -19, "desert-wind": -25, "cave-drip": -22, "lake-night": -21, "room-tone": -18,
        "grass-wind": -22, "rain-storm": -24}
GROUPS = ((WIND, "watchers-wind"), (SPIRIT, "spirit-air"), (DESERT, "desert-wind"), (CAVE, "cave-drip"), (WATER, "lake-night"),
          (ROOM, "room-tone"), (GRASS, "grass-wind"), (RAIN, "rain-storm"))
THUNDER = {"E01": ("thunder-distant", 0.6, -9), "E11": ("thunder-clap", 1.4, -15), "E12": ("thunder-distant", 1.2, -12)}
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
        if c == "E10" and first: hit("giant-rumble", t0 + 0.3, -10)
        if c == "E23": hit("door-creak-wind", t0 + 0.2, -10)
        if c in ("E13", "E15", "E17") and first: hit("chains", t0 + 0.8, -14)
        if c in ("E18", "E52") and first: hit("stone-seal", t0 + 1.0, -16)
        if c in ("E04", "E32") and first: hit("scroll-roll", t0 + 0.6, -10)
        if c == "E54": hit("book-close", t0 + 2.0, -14)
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
STEMS = f"{ROOT}/out/ep005/stems"
os.makedirs(STEMS, exist_ok=True); os.makedirs("work", exist_ok=True)
def write(x, path, extra=()):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *extra, path],
                   input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)
write(voice + amb + sfx, "work/mix-raw.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/mix-raw.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR),
                "-c:a", "libmp3lame", "-b:a", "256k", f"{ROOT}/public/ep005/soundtrack.mp3"], check=True)
for name, x in (("narration", voice), ("ambience", amb), ("sfx", sfx)):
    write(x, f"{STEMS}/ep005-{name}.wav", ("-c:a", "pcm_s16le"))
print("written; total", round(TOTAL, 1), "s")
print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{ROOT}/public/ep005/soundtrack.mp3", "-af", "ebur128", "-f", "null", "-"],
                     capture_output=True, text=True).stderr.split("Summary:")[-1].strip()[:200])
