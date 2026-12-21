"""Christmas Special soundtrack: narration + only the established signature sounds — NO music (Lady Zelda adds her own) and
no other SFX ("no unnecessary SFX"). Reused, never newly generated: public/sfx page-turn / popup-fold / book-close and the
library room tone, heard only in the signature opening and closing. Cues from src/ep006-shots.json.
Writes public/ep006/soundtrack.mp3 (-16 LUFS) and stems (narration / sfx, WAV) to out/ep006/stems/."""
import json, os, subprocess
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
ROOT = "../../.."
P = json.load(open(f"{ROOT}/src/ep006-shots.json"))
TOTAL = P["total"]
N = int(TOTAL * SR)

def load(path, af=None):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, *(["-af", af] if af else []), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def db(x): return 10 ** (x / 20)

voice = np.zeros(N, np.float32)
v = load(f"{ROOT}/public/ep006/voiceover.mp3"); voice[:min(N, len(v))] = v[:N]
LIBRARY = load(f"{ROOT}/public/sfx/amb-library.mp3", af="loudnorm=I=-20:TP=-3:LRA=11")
ONE = {k: load(f"{ROOT}/public/sfx/{k}.mp3") for k in ("page-turn", "popup-fold", "book-close")}
def onset(x, lead=0.06):
    """trim leading near-silence so a cue time = the moment the main hit is heard"""
    w = int(0.01 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same"))
    i = int(np.argmax(e > e.max() * 0.25)); return x[max(0, i - int(lead * SR)):]
for k in ONE: ONE[k] = onset(ONE[k])

sfx = np.zeros(N, np.float32)
def bed(t0, t1, gain_db, fade=1.2):
    i0, i1 = int(t0 * SR), min(N, int(t1 * SR)); n = i1 - i0
    if n <= 0: return
    a = np.tile(LIBRARY, n // len(LIBRARY) + 2)[:n] * db(gain_db)
    f = min(int(fade * SR), n // 3); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    sfx[i0:i1] += a
def hit(name, t, gain_db):
    i = int(t * SR); x = ONE[name] * db(gain_db); L = min(len(x), N - i)
    if L > 0 and i >= 0: sfx[i:i + L] += x[:L]

# ---- signature opening: library → Bible opens → five pop-up layers rise → the Christmas village ----
bed(0, 10.5, -18, fade=1.0)
hit("page-turn", 4.35, -12)                                        # cover tips open (4.1–4.7 s)
for i in range(5): hit("popup-fold", 6.3 + i * 0.6, -15)          # each layer snaps upright
# ---- closing: after the MERRY CHRISTMAS star, the village folds back into the Bible, the Bible closes, the library ----
for s in P["shots"]:
    if s["kind"] == "closing":
        t0 = s["start"] + s["starLen"]; sp = 14.0 / 8.0                    # reverse signature played in 8 s
        for i in range(5): hit("popup-fold", t0 + (14 - (6.3 + i * 0.6) - 1.0) / sp, -17)   # each layer lies flat
        hit("book-close", t0 + 9.85 / sp, -11)                              # cover shuts
        bed(t0 + 8.5 / sp, TOTAL, -20, fade=2.5)

STEMS = f"{ROOT}/out/ep006/stems"
os.makedirs(STEMS, exist_ok=True); os.makedirs("work", exist_ok=True)
def write(x, path, extra=()):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *extra, path],
                   input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)
write(voice + sfx, "work/mix-raw.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/mix-raw.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR),
                "-c:a", "libmp3lame", "-b:a", "256k", f"{ROOT}/public/ep006/soundtrack.mp3"], check=True)
for name, x in (("narration", voice), ("sfx", sfx)):
    write(x, f"{STEMS}/ep006-{name}.wav", ("-c:a", "pcm_s16le"))
print("written; total", round(TOTAL, 1), "s")
print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{ROOT}/public/ep006/soundtrack.mp3", "-af", "ebur128", "-f", "null", "-"],
                     capture_output=True, text=True).stderr.split("Summary:")[-1].strip()[:200])
