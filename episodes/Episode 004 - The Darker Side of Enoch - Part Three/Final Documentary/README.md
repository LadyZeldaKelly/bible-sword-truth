# The Darker Side of Enoch — Part Three: Demons: Where Did They Come From?

Bible, Sword & Truth · Part Three of The Darker Side of Enoch · © 2026 Vale Haven Productions
YouTube title: **Are Demons Fallen Angels? | The Darker Side of Enoch — Part 3**

## Delivered files (this folder)
| File | What it is |
|---|---|
| `the-darker-side-of-enoch-part-three.mp4` | Final film, 20:45, 1920×1080, 24 fps, H.264 (yuv420p) + AAC 48 kHz stereo, −16 LUFS. iMovie-compatible. Narration + ambience + SFX; **no music** (room left for your own score). |
| `the-darker-side-of-enoch-part-three-1080p-upload.mp4` | Smaller 1080p copy for sending/uploading (under 400 MiB). |
| `the-darker-side-of-enoch-part-three.srt` | Captions (script wording, 325 cues). |
| `stems/ep004-narration.wav` | Narration only (Best Lady Zelda Voice), aligned to the film from 0:00. |
| `stems/ep004-ambience.wav` | Environmental ambience only (Watchers wind, spirit air, room tone, library, desert wind, cave, lake, grass, rain). |
| `stems/ep004-sfx.wav` | Sound effects only (giant rumble, swine/water, door creak, thunder, chains, stone seal, scroll, page-turns, pop-up folds, book close). |
| `youtube-chapters.txt` | Chapter timestamps for the YouTube description. |

Thumbnail: `thumbnail-fallen-angels-vs-demons.png` (1280×720) — option B chosen by Lady Zelda: fallen angels vs demons with a question mark, "DEMONS: WHAT ARE THEY?" (Still `DemonsEnoch-Thumb-B` in `src/DemonsThumb.tsx`; option A kept unused in Visual Assets).

All three stems start at 0:00 and are the same length as the film, so in iMovie you can drop them in at the start and add your music underneath.
The big media files (MP4, WAV stems) are not stored in git; keep the copies you download.
All scene images are new for Part Three (no images reused from Parts One or Two).

## Editable project
- Edit: `src/DemonsEnoch.tsx` (+ shared `src/DarkerGfx.tsx`), Remotion composition `DemonsEnoch`; preview `DemonsEnoch-Preview` (`src/DemonsPreview.tsx`); shot list `src/ep004-shots.json` from `Production Files/shotplan.py` (timing from `Production Files/timing.py`).
- Sound: `Production Files/mix.py` → `public/ep004/soundtrack.mp3` + the stems.
- Captions: `Production Files/captions.py`.
- Assets: `public/ep004/img`, `public/ep004/popup` (cut out by `Production Files/key_popup.py`), `public/ep004/sfx`.
- Re-render: `out/ep004/render_parts.sh` (4 parts), join them, then copy the audio from `public/ep004/soundtrack.mp3` into the MP4.
