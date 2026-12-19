"""Part Four, eleven_v4 re-record (Lady Zelda, 19 Dec 2026: "it doesn't quite sound like me"; "Just record it with sfx and
I'll fix it in iMovie"). Each v4 chapter (Narration/v4/) is loudness-matched like assemble.py (-18 LUFS) and placed at the
SAME start time as the original chapter (clip-offsets.json), so it lines up with the existing picture. The ambience and SFX
are the existing stems, unchanged. No re-edit: Lady Zelda fine-tunes in iMovie.
Writes to ../Final Documentary/v4-audio/: narration-v4.wav, ambience.wav, sfx.wav, soundtrack-v4.wav/.m4a (-16 LUFS)
and ../Final Documentary/the-darker-side-of-enoch-part-four-v4-voice.mp4 (same picture, new audio)."""
import json, os, subprocess
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
ROOT = "../../.."
FD = "../Final Documentary"
OUT = f"{FD}/v4-audio"
os.makedirs(OUT, exist_ok=True); os.makedirs("work", exist_ok=True)
offs = json.load(open("clip-offsets.json"))["sections"]
STEMS = f"{ROOT}/out/ep005/stems"

def load(path, af=None):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, *(["-af", af] if af else []), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def write(x, path, extra=()):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *extra, path],
                   input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)

amb = load(f"{STEMS}/ep005-ambience.wav"); sfx = load(f"{STEMS}/ep005-sfx.wav")
N = len(amb)
voice = np.zeros(N, np.float32)
for i, o in enumerate(offs):
    v = load(f"../Narration/v4/{o['file']}", af="loudnorm=I=-18:TP=-2:LRA=11")
    a = int(o["start"] * SR); nxt = offs[i + 1]["start"] if i + 1 < len(offs) else N / SR
    gap = nxt - (o["start"] + len(v) / SR)
    print(f"{o['key']:16s} start {o['start']:7.1f}  v2 {o['dur']:5.1f}s  v4 {len(v)/SR:5.1f}s  gap to next {gap:5.1f}s")
    L = min(len(v), N - a); voice[a:a + L] += v[:L]

write(voice, f"{OUT}/narration-v4.wav", ("-c:a", "pcm_s16le"))
write(amb, f"{OUT}/ambience.wav", ("-c:a", "pcm_s16le"))
write(sfx, f"{OUT}/sfx.wav", ("-c:a", "pcm_s16le"))
write(voice + amb + sfx, "work/mix-v4-raw.wav")
LN = "loudnorm=I=-16:TP=-1.5:LRA=11"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/mix-v4-raw.wav", "-af", LN, "-ar", str(SR), "-c:a", "pcm_s16le", f"{OUT}/soundtrack-v4.wav"], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{OUT}/soundtrack-v4.wav", "-c:a", "aac", "-b:a", "256k", f"{OUT}/soundtrack-v4.m4a"], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{FD}/the-darker-side-of-enoch-part-four.mp4", "-i", f"{OUT}/soundtrack-v4.wav",
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ac", "2", "-shortest", "-movflags", "+faststart",
                f"{FD}/the-darker-side-of-enoch-part-four-v4-voice.mp4"], check=True)
print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{OUT}/soundtrack-v4.wav", "-af", "ebur128", "-f", "null", "-"],
                     capture_output=True, text=True).stderr.split("Summary:")[-1].strip()[:120])
