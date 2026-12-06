# The Darker Side of Enoch — Part Two: The Nephilim — Before the Flood and Afterward

Bible, Sword & Truth · Episode 003 · © 2026 Vale Haven Productions
YouTube title: **The Book of Enoch: How Did the Nephilim Return After the Flood?**

## Delivered files (this folder)
| File | What it is |
|---|---|
| `the-darker-side-of-enoch-part-two.mp4` | Final film, 33:43, 1920×1080, 24 fps, H.264 (yuv420p) + AAC 48 kHz stereo, −16 LUFS. iMovie-compatible. Narration + ambience + SFX; **no music** (room left for your own score). |
| `the-darker-side-of-enoch-part-two-1080p-upload.mp4` | Smaller 1080p copy for sending/uploading (under 400 MiB). |
| `the-darker-side-of-enoch-part-two.srt` | Captions (script wording, 516 cues). |
| `stems/ep003-narration.wav` | Narration only (Best Lady Zelda Voice), aligned to the film from 0:00. |
| `stems/ep003-ambience.wav` | Environmental ambience only (wind, grass, army, desert, fire, cave, water, rain, library). |
| `stems/ep003-sfx.wav` | Sound effects only (thunder, chains, stone seal, scroll, birds, clay tablet, page-turns, pop-up folds, book close). |
| `thumbnail-A-giants-presenter.png`, `thumbnail-B-goliath.png` | Two thumbnail options (1280×720). |
| `youtube-chapters.txt` | Chapter timestamps for the YouTube description. |

All three stems start at 0:00 and are the same length as the film, so in iMovie you can drop them in at the start and add your music underneath.
The big media files (MP4, WAV stems) are not stored in git; keep the copies you download.

## Description credit
Flood Tablet (K.3375, British Museum) photograph: BabelStone, CC0, via Wikimedia Commons.

## Editable project
- Edit: `src/DarkerEnoch.tsx` + `src/DarkerGfx.tsx` (Remotion composition `DarkerEnoch`); shot list `src/ep003-shots.json` from `Production Files/shotplan.py`.
- Sound: `Production Files/mix.py` → `public/ep003/soundtrack.mp3` + the stems.
- Captions: `Production Files/captions.py`. Thumbnails: `src/DarkerThumb.tsx` (Stills `DarkerEnoch-Thumb`, `DarkerEnoch-Thumb-B`).
- Assets: `public/ep003/img`, `public/ep003/popup`, `public/ep003/sfx`, `public/ep003/archive`; register in `Visual Assets/asset-register.csv`.
- Re-render: `npx remotion render DarkerEnoch out/ep003/render-raw.mp4`, then copy the audio from `public/ep003/soundtrack.mp3` into the MP4 (the Remotion stereo export comes out about 3 dB too loud).
