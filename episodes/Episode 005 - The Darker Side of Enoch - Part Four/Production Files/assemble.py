"""Part Four — assemble the narration (same method as Part Three): each section loudness-normalised (-18 LUFS),
narration starts 4 s into the signature opening, 2.0 s between sections (a beat for each chapter card).
Writes work/voiceover.wav, ../../../public/ep005/voiceover.mp3, clip-offsets.json."""
import json, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
LEAD, GAP, TAIL = 4.0, 2.0, 2.0
S = json.load(open("../Approved Script/sections.json"))
KEYS = list(S)
FILES = sorted(f for f in os.listdir("../Narration") if f.endswith(".mp3") and f[3:5].isdigit())
assert [f[3:-4] for f in FILES] == KEYS, (FILES, KEYS)
dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def silence(sec, path): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", f"{sec:.3f}", path], check=True)
parts, offs, t = [], [], LEAD
silence(LEAD, "work/sil-lead.wav"); parts.append("work/sil-lead.wav")
for i, (f, k) in enumerate(zip(FILES, KEYS)):
    if i:
        p = f"work/sil-{i:02d}.wav"; silence(GAP, p); parts.append(p); t += GAP
    out = f"work/n-{i:02d}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"../Narration/{f}", "-af", "loudnorm=I=-18:TP=-2:LRA=11,aresample=48000", "-ac", "1", "-ar", str(SR), out], check=True)
    d = dur(out); offs.append({"n": i, "key": k, "file": f, "start": round(t, 3), "dur": round(d, 3)}); parts.append(out); t += d
silence(TAIL, "work/sil-tail.wav"); parts.append("work/sil-tail.wav"); t += TAIL
open("work/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "work/list.txt", "-c", "copy", "work/voiceover.wav"], check=True)
os.makedirs("../../../public/ep005", exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/voiceover.wav", "-c:a", "libmp3lame", "-b:a", "192k", "../../../public/ep005/voiceover.mp3"], check=True)
json.dump({"lead": LEAD, "sections": offs, "total": round(t, 3)}, open("clip-offsets.json", "w"), indent=1, ensure_ascii=False)
for o in offs: print(f"{o['start']:7.1f} {o['dur']:6.1f}  {o['key']}")
print(f"total {t:.1f}s = {int(t//60)}:{t%60:04.1f}")
