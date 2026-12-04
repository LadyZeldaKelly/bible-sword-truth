# The Dark Side of Enoch — Part One: The Watchers

Bible, Sword & Truth · Episode 002 · © 2026 Vale Haven Productions

## Delivered files (this folder)
| File | What it is |
|---|---|
| `the-dark-side-of-enoch-part-one.mp4` | Final film, 1920×1080, 24 fps, H.264 (yuv420p) + AAC 48 kHz stereo, −16 LUFS. iMovie-compatible. Narration + ambience + SFX; **no music** (room left for your own score). |
| `the-dark-side-of-enoch-part-one.srt` | Captions (script wording; the © line is on screen only). |
| `stems/ep002-narration.wav` | Narration only (Best Lady Zelda Voice), aligned to the film from 0:00. |
| `stems/ep002-ambience.wav` | Environmental ambience only (wind, fire, rain, cave, library). |
| `stems/ep002-sfx.wav` | Sound effects only (thunder, anvil, chains, stone, page-turns, pop-up folds, book close). |
| `thumbnail-A-oath-presenter.png`, `thumbnail-B-watchers.png` | Two thumbnail options (1280×720). |
| `youtube-chapters.txt` | Chapter timestamps for the YouTube description. |

All three stems start at 0:00 and are the same length as the film, so in iMovie you can drop them in at the start and add your music underneath.
The big media files (MP4, WAV stems) are not stored in git; keep the copies you download.

## Editable project
- Edit: `src/DarkEnoch.tsx` + `src/DarkGfx.tsx` (Remotion composition `DarkEnoch`); shot list `src/ep002-shots.json` from `Production Files/shotplan.py`.
- Sound: `Production Files/mix.py` → `public/ep002/soundtrack.mp3` + the stems.
- Captions: `Production Files/captions.py`.
- Assets: `public/ep002/img` (68 scenes), `public/ep002/sfx`, `public/ep002/popup`; register in `Visual Assets/asset-register.csv`.
- Re-render: `npx remotion render DarkEnoch out/ep002/render-raw.mp4`, then copy the audio from `public/ep002/soundtrack.mp3` into the MP4 (the Remotion stereo export comes out about 3 dB too loud).
