"""Transcribe each chapter mp3 (faster-whisper small.en, local) and diff against the script text.
Writes Narration/chapters/check-report.md and word timings to Narration/chapters/word-timings.json."""
import sys, json, re, subprocess, difflib, pathlib, numpy as np, soundfile as sf, io
from faster_whisper import WhisperModel
root = pathlib.Path(sys.argv[1]); ch = root/"Narration/chapters"
m = WhisperModel("small.en", device="cpu", compute_type="int8")
norm = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("’","'"))
report=["# Narration check (faster-whisper small.en vs approved text)\n"]; timings={}
for mp3 in sorted(ch.glob("[0-9][0-9]-*.mp3")):
    n = mp3.name[:2]
    wav = subprocess.run(["ffmpeg","-loglevel","error","-i",str(mp3),"-ac","1","-ar","16000","-f","wav","-"],capture_output=True).stdout
    a,_ = sf.read(io.BytesIO(wav), dtype="float32")
    segs,_ = m.transcribe(a, word_timestamps=True, beam_size=5)
    words=[(w.word.strip(), round(w.start,2), round(w.end,2)) for s in segs for w in s.words]
    timings[mp3.stem]=words
    hyp=norm(" ".join(w[0] for w in words)); ref=norm((ch/f"{n}.txt").read_text())
    sm=difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
    issues=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!="equal":
            r=" ".join(ref[i1:i2]); h=" ".join(hyp[j1:j2])
            if max(i2-i1,j2-j1)>=1: issues.append(f"- {op}: script «{r}» → heard «{h}»")
    report.append(f"## {mp3.stem}  (match {sm.ratio()*100:.1f}%, {len(issues)} differences)\n"+"\n".join(issues)+"\n")
    print(mp3.stem, f"{sm.ratio()*100:.1f}%", len(issues), flush=True)
(ch/"check-report.md").write_text("\n".join(report))
(ch/"word-timings.json").write_text(json.dumps(timings))
