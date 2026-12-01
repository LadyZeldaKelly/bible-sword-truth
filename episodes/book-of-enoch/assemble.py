"""Assemble the Book of Enoch narration: each chapter loudness-normalised, 1.4 s between chapters,
timeline starts after the 14 s signature opening (no voice). Writes work/voiceover.wav,
../../public/enoch/voiceover.mp3 and clip-offsets.json."""
import json, os, subprocess
os.makedirs("work", exist_ok=True)
SR = 48000
OPENING, GAP, TAIL = 14.0, 1.4, 2.0
S = json.load(open("sections.json"))
FILES = sorted(f for f in os.listdir("audio") if f.endswith(".mp3"))
assert len(FILES) == len(S)

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)

def silence(sec, path):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", f"{sec:.3f}", path], check=True)

parts, offs, t = [], [], OPENING
silence(OPENING, "work/sil-open.wav"); parts.append("work/sil-open.wav")
for i, (f, s) in enumerate(zip(FILES, S)):
    if i > 0:
        p = f"work/sil-{i:02d}.wav"; silence(GAP, p); parts.append(p); t += GAP
    out = f"work/n-{i+1:02d}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"audio/{f}", "-af", "loudnorm=I=-18:TP=-2:LRA=11,aresample=48000",
                    "-ac", "1", "-ar", str(SR), out], check=True)
    d = dur(out)
    offs.append({"n": i + 1, "file": f, "title": s["title"], "start": round(t, 3), "dur": round(d, 3)})
    parts.append(out); t += d
silence(TAIL, "work/sil-tail.wav"); parts.append("work/sil-tail.wav"); t += TAIL
open("work/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "work/list.txt", "-c", "copy", "work/voiceover.wav"], check=True)
os.makedirs("../../public/enoch", exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/voiceover.wav", "-c:a", "libmp3lame", "-b:a", "192k", "../../public/enoch/voiceover.mp3"], check=True)
json.dump({"opening": OPENING, "chapters": offs, "total": round(t, 3)}, open("clip-offsets.json", "w"), indent=1, ensure_ascii=False)
for o in offs: print(f"{o['start']:7.1f}  {o['dur']:6.1f}  {o['title']}")
print(f"total {t:.1f}s = {int(t//60)}:{t%60:04.1f}")
