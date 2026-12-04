# Bible, Sword & Truth — YouTube documentary workspace (Vale Haven Productions)

Project rules for Bible, Sword & Truth ONLY. Bunker Annie, The Still Case, True Oracle, Halloween Night Vibe and The Crosse Chronicles are separate projects — never mix styles, characters or assets.

Full brief: docs/master-production-instructions.md (authoritative). Key rules:

## NEVER
- Never spend ElevenLabs credits, generate assets or start a full render without the user's approval of the plan and a cost estimate. Do not exceed an approved estimate without asking.
- Never rewrite, shorten or expand the approved script; propose corrections for approval instead.
- Never invent quotations, discoveries, dates, manuscript evidence or references. Scripture is verified against the KJV.
- Never redesign the presenter or add a face. Never use photorealistic or painterly imagery. No WEBP in the project (PNG only).

## Identity
- Educational biblical-history documentaries, not devotional/ministry. Home = an ancient library; every film opens and closes there; an open book is the gateway into the subject.
- Look: layered paper-cut diorama + simplified 2D vector; crisp paper layers, clean contrasting colours (no muddy sepia), restrained shadows, pop-up-book transitions, subtle parallax.
- Presenter: Presenter/BST_Presenter.png (transparent, 1024×1536) — faceless paper-cut woman, dark brown curly updo, ivory robe, burgundy mantle, gold brooch, Bible. Appears occasionally; signature segment "Here's a note worth knowing." (slides/rises into lower left/right beside a text note, then exits). No lip sync.
- Text: real overlays only (Scripture refs; Hebrew/Greek word + transliteration + definition + Strong's number), mobile-readable.

## Voice & sound
- Narrator: Lady Zelda only — ElevenLabs "Best Lady Zelda Voice". On the connected (second) account this is voice_id rgKV3eVRorUoocUYMdpB, model eleven_v4, 1 take each.
- Music: restrained, peaceful instrumental (user asked Claude to find it, 1 Dec 2026); subtle environmental SFX. Narration, music and SFX on separate tracks.

## Permanent theological instructions (Lady Zelda, 4 Dec 2026 — all documentaries)
- Do not introduce teachings on: the Rapture; the timing of Christ's return; prophetic end-times calendars; definitive claims about the origin of demons; definitive claims about the souls or spirits of the Nephilim; an established uninterrupted genealogy from the Watchers to Goliath. Reserved for future teachings.
- Lady Zelda's theological understanding: the spirit is the intellect of the soul. Record only — do NOT insert into a documentary unless she asks.
- Keep Scripture, Enochic literature, historical evidence and theological interpretation visibly distinct. Speculative reconstructions are never presented as archaeological evidence.
- Episodes live in their own folders; never modify a finished episode's files.

## Technical
- 1920×1080, 24 fps, MP4 H.264 + AAC. Deliver editable project, narration track, .srt, final render; research archive per documentary.

## Status
- 1 Dec 2026: repo set up; presenter and brief saved. Waiting for the first documentary's script.
- Signature opening/closing (user, 1 Dec 2026): Bible on a reading table in the library; two hands open it; a paper pop-up landscape rises from the pages (buildings, trees, mountains, figures); camera moves in until it fills the screen → documentary. Closing = reverse, back to the library. Library + Bible permanent; the pop-up world changes per episode. Crisp layered paper, natural colours, subtle shadows; no muddy amber, painterly texture, sparkles or heavy lighting. Built in code from paper-cut layers (permanent S1–S5 + per-episode P1–P5).
- Episode 1 "The Book of Enoch": script episodes/book-of-enoch/ (script.pdf, script-raw.txt, sections.json); KJV verified (research/research-notes.md, research/kjv-1769.json); plan + estimate in plan.md — APPROVED 1 Dec 2026 incl. second (darker) music piece → ≈46,500; R. H. Charles 1917 text of 1 Enoch 1:9 on screen; God and Jesus are not depicted (light, clouds, Scripture text instead). Test round (12 images ≈2,300) first, then a silent signature-opening preview. Music sample approved by the user ("music is good").
- 1 Dec 2026 PRODUCTION (flow TtnsaKxFHBVtKH44YWRy, jobs in episodes/jobs.txt): signature opening approved by the user ("This looks great"; library kept as is). Narration DONE: 13 chapters, 1 take each, 25,409 → episodes/book-of-enoch/audio/, assembled by assemble.py (14 s opening lead-in, 1.4 s chapter gaps) → public/enoch/voiceover.mp3 = 26:40.7; transcript episodes/book-of-enoch/voiceover.json (whisper skips some KJV quotes — the audio is complete; verified). 56 chapter scenes DONE (10,640) in public/enoch/img/c*.png + 3 redos (570: c01a/c04g had printed words, c10b had icons of Mary/Christ; v1 kept as *-v1-*.png, unused); c07e thread map unused (modern labels) → code map. Music M1 main + M2 darker, 120 s each (6,364) in public/music; SFX page-turn, popup-fold, book-close + ambience library/desert-wind/cave-drip (365) in public/sfx. Unused 98-credit Dan 7:13 insert (my mistake; verse was in the take). Total BST spend ≈46,520 vs approved ≈46,500 — nothing further needs credits.
- EDIT BUILT 1 Dec 2026: timing.py → script-words.json; shotplan.py → src/enoch-shots.json (97 shots); src/Enoch.tsx + EnochGfx.tsx + ui.tsx; mix.py → public/enoch/soundtrack.mp3 (−16 LUFS) + stems out/enoch/stems. Composition Enoch (full) and Enoch-Preview (opening + Ch1, 1:45) — preview APPROVED ("yes"). DELIVERED 1 Dec 2026: out/enoch/bible-sword-truth-ep01-book-of-enoch.mp4 (26:46.7, 1080p24, −16.1 LUFS; audio remuxed from soundtrack.mp3 because the Remotion stereo export came out at −13.2) + review/book-of-enoch-720p.mp4; captions episodes/book-of-enoch/book-of-enoch-captions.srt (417 cues, script wording, captions.py); thumbnail Still Enoch-Thumb → out/thumbnails/ep01-book-of-enoch.png; YouTube chapters youtube-chapters.txt; stems out/enoch/stems (narration/music/sfx WAV). R. H. Charles 1917 text of 1 Enoch 1:9 VERIFIED → episodes/book-of-enoch/research/1-enoch-1-9-charles-1917.md (Wikisource oldid 13274564). Cloud environment for this repo = "Bible, Sword & Truth" (personal; elevenlabsusercontent.com, en.wikisource.org) — never use "The Still Case" environment for BST.
- Episode 002 "The Dark Side of Enoch — Part One: The Watchers — The Rebellion That Corrupted the Earth" (4 Dec 2026): folder "episodes/Episode 002 - The Dark Side of Enoch - Part One/" (Approved Script, Research and References, Storyboards, Visual Assets, Narration, Music and Sound Effects, Captions, Production Files, Preview Renders, Final Documentary). Production order saved in Production Files/production-order.md (message cut off in §8). Darker look (midnight blue, charcoal, antique gold, forest green, storm grey, amber firelight) but clear on mobile; not horror. Substantial NEW illustrations; asset register; character/angel reference sheets first; opening reveals Mount Hermon under storm clouds, narration starts promptly. Spoken "G5020" → "five thousand and twenty". WAITING for the rest of the order and the script file.
