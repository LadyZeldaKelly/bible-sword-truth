"""Part Four — word timestamps for each recorded section (faster-whisper small.en, local, free).
Writes P4_word_timings.json: {section_key: [{"word","start","end"}, ...]} with times relative to each file."""
import json, os
import librosa
from faster_whisper import WhisperModel
os.chdir(os.path.dirname(os.path.abspath(__file__)))
m = WhisperModel("small.en", device="cpu", compute_type="int8")
out = {}
for f in sorted(os.listdir("../Narration")):
    if not f[3:5].isdigit(): continue
    key = f[3:-4]
    a, _ = librosa.load(f"../Narration/{f}", sr=16000, mono=True)
    segs, _ = m.transcribe(a, language="en", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    out[key] = [{"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)} for s in segs for w in s.words]
    print(key, len(out[key]), flush=True)
json.dump(out, open("P4_word_timings.json", "w"), indent=0)
