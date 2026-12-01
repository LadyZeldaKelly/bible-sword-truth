"""The Book of Enoch — shot plan. Each beat starts on a phrase of the approved script (episode timing from
script-words.json, built by timing.py). Writes ../../src/enoch-shots.json for src/Enoch.tsx.
Kinds: img (paper diorama still), kjv (Scripture card), enoch (1 Enoch card, R. H. Charles 1917), note (presenter +
"Here's a note worth knowing"), gfx (code graphic), presenter (presenter in the library), library, closing.
No image is used twice except the permanent library."""
import json, re

FPS = 24
OPENING = 14.0
W = json.load(open("script-words.json"))
K = json.load(open("research/kjv-1769.json"))
OFF = json.load(open("clip-offsets.json"))
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
WN = [norm(w["w"]) for w in W]

def find(phrase, ch, after=0.0):
    p = [norm(x) for x in phrase.split()]
    for i in range(len(W)):
        if W[i]["ch"] == ch and W[i]["t0"] >= after - 0.01 and WN[i:i + len(p)] == p:
            return W[i]["t0"]
    raise SystemExit(f"anchor not found in ch{ch}: {phrase!r} after {after}")

def kjv(*refs, part_end=None):
    lines = []
    for r in refs:
        t = K[r].replace("# ", "").replace("#", "").strip()
        if part_end and r == refs[-1]:
            t = t[: t.index(part_end) + len(part_end)] + " …"
        lines.append([r.split(":")[1], t])
    return lines

TITLES = ["The Missing Book", "The Man Who Walked With God", "What Is the Book of Enoch?", "The Watchers",
          "Are Watchers Mentioned in the Bible?", "Why Did Jude Quote Enoch?", "The Evidence Hidden in the Caves",
          "Who Decided What Belonged in the Bible?", "Why Was Enoch Not Included?", "The Bible That Never Lost Enoch",
          "The Elect and the Son of Man", "What Have We Learned?", "Returning to the Library"]
NUM = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", None]

ENOCH19 = ["And behold! He cometh with ten thousands of His holy ones", "To execute judgement upon all,",
           "And to destroy all the ungodly:", "And to convict all flesh",
           "Of all the works of their ungodliness which they have ungodly committed,",
           "And of all the hard things which ungodly sinners have spoken against Him."]

# (chapter, anchor phrase, kind, params)
B = [
 # 1 The Missing Book
 (1, "Welcome to Bible, Sword", "img", dict(src="c01a-bookshop", zoom=[1.0, 1.07], focus=[0.62, 0.45])),
 (1, "And perhaps the most interesting question", "img", dict(src="c01b-scrolls", zoom=[1.04, 1.12], pan=[0.42, 0.58], focus=[0.5, 0.55])),
 (1, "Now, before we begin, I want", "presenter", dict(side="right")),
 (1, "So today, I invite you", "img", dict(src="c01c-time-tunnel", zoom=[1.0, 1.16], focus=[0.5, 0.42])),
 (1, "Our investigation begins long before", "img", dict(src="c01d-preflood-valley", zoom=[1.08, 1.0], focus=[0.5, 0.5])),
 # 2 The Man Who Walked With God
 (2, "Let us begin with Genesis", "gfx", dict(g="tree", reveal=["Here we find", "Adam begat Seth", "Seth begat Enos", "Enos begat Cainan",
     "Cainan begat Mahalaleel", "Mahalaleel begat Jared", "And Jared begat Enoch", "Now, there is another Enoch"])),
 (2, "The Enoch we are discussing today", "img", dict(src="c02c-enoch-newborn-methuselah", zoom=[1.0, 1.08], focus=[0.3, 0.5])),
 (2, "Methuselah, according to Genesis, lived", "img", dict(src="c02d-methuselah-old", zoom=[1.0, 1.08], focus=[0.33, 0.5])),
 (2, "Methuselah became the father of Lamech", "img", dict(src="c02e-lamech-noah", zoom=[1.0, 1.08], focus=[0.42, 0.55])),
 (2, "But something very unusual appears", "img", dict(src="c02b-jared-young-enoch", zoom=[1.0, 1.07], focus=[0.62, 0.5])),
 (2, "Let us read Genesis, chapter five, verses", "kjv", dict(ref="Genesis 5:21–24", verses=kjv("Genesis 5:21", "Genesis 5:22", "Genesis 5:23", "Genesis 5:24"), bg="c02-enoch-path")),
 (2, "Did you notice something?", "gfx", dict(g="died", reveal=["Adam died", "Seth died", "Enos died", "But when we arrive at Enoch"])),
 (2, "Let us go forward to the New Testament", "kjv", dict(ref="Hebrews 11:5", verses=kjv("Hebrews 11:5"), bg="c02f-empty-path")),
 (2, "Here we encounter an interesting word", "note", dict(side="left", word="μετατίθημι", translit="metatithēmi", num="G3346",
     meaning="to transfer, to carry over, to change", lines=["The word behind “translated” in Hebrews 11:5"])),
 (2, "The author of Hebrews tells us", "img", dict(src="c02f-empty-path", zoom=[1.0, 1.1], focus=[0.5, 0.4])),
 (2, "But it does present his departure", "img", dict(src="c02g-transfer-clouds", zoom=[1.0, 1.12], focus=[0.5, 0.3])),
 (2, "This brings us to one of the reasons", "img", dict(src="c02-enoch-path", zoom=[1.0, 1.1], focus=[0.35, 0.55])),
 # 3 What Is the Book of Enoch?
 (3, "The first thing we need to establish", "gfx", dict(g="three", reveal=["There is First Enoch", "There is Second Enoch", "And there is Third Enoch"])),
 (3, "These are different literary works", "img", dict(src="c03b-three-manuscripts", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 (3, "For today's investigation, we are discussing", "gfx", dict(g="five", reveal=["The first is the Book", "The second is the Book", "The third is the Astronomical", "The fourth is the Book", "And the fifth is the Epistle"])),
 (3, "These writings deal with angels", "img", dict(src="c03a-scribes-copying", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 (3, "However, we need to distinguish", "img", dict(src="c03c-scribes-centuries", zoom=[1.0, 1.06], pan=[0.3, 0.7], focus=[0.5, 0.5])),
 (3, "In other words, scholars cannot demonstrate", "img", dict(src="c03d-modern-scholar", zoom=[1.0, 1.08], focus=[0.55, 0.45])),
 # 4 The Watchers
 (4, "Now we arrive at one", "img", dict(src="c04b-watchers-descend", zoom=[1.0, 1.1], focus=[0.5, 0.3])),
 (4, "To understand this subject", "kjv", dict(ref="Genesis 6:1–2", verses=kjv("Genesis 6:1", "Genesis 6:2"), bg="c04a-people-multiply")),
 (4, "And the LORD said, My spirit", "kjv", dict(ref="Genesis 6:3–4", verses=kjv("Genesis 6:3", "Genesis 6:4"), bg="c04a-people-multiply")),
 (4, "Now, that is an extraordinary passage", "img", dict(src="c04a-people-multiply", zoom=[1.0, 1.08], focus=[0.45, 0.6])),
 (4, "The Hebrew word translated as giants", "note", dict(side="right", word="נְפִיל", translit="nephiyl (Nephilim)", num="H5303",
     meaning="rendered “giants” in the King James Bible", lines=["Its origin and exact meaning are debated", "“Fallen ones” is a proposal, not settled fact"])),
 (4, "Biblical interpreters have also offered", "gfx", dict(g="interp", reveal=["Some understand them to be heavenly", "Others understand them to be members", "Still others associate them"])),
 (4, "But when we turn to the Book of Enoch", "img", dict(src="c04c-giants-distant", zoom=[1.0, 1.1], focus=[0.75, 0.35], tag="1 Enoch · Book of the Watchers")),
 (4, "Among the subjects described are the making", "img", dict(src="c04d-forge", zoom=[1.0, 1.08], focus=[0.45, 0.5], tag="1 Enoch · Book of the Watchers")),
 (4, "enchantments and knowledge concerning the heavens", "img", dict(src="c04e-star-knowledge", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag="1 Enoch · Book of the Watchers")),
 (4, "The consequence, according to this ancient", "img", dict(src="c04f-corrupt-city", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag="1 Enoch · Book of the Watchers")),
 (4, "Now, I find something particularly interesting", "presenter", dict(side="left")),
 (4, "But we must remember that these details", "img", dict(src="c04g-two-books", zoom=[1.0, 1.05], focus=[0.5, 0.6], labels=["Genesis 6", "1 Enoch"])),
 # 5 Are Watchers Mentioned in the Bible?
 (5, "You might be surprised to discover", "img", dict(src="c05a-nebuchadnezzar-dream", zoom=[1.0, 1.08], focus=[0.45, 0.45])),
 (5, "Turn with me to the Book of Daniel", "kjv", dict(ref="Daniel 4:13", verses=kjv("Daniel 4:13"), bg="c05b-great-tree")),
 (5, "This is part of the dream", "img", dict(src="c05b-great-tree", zoom=[1.0, 1.1], focus=[0.5, 0.35])),
 (5, "The language used in this portion", "note", dict(side="left", word="עִיר", translit="ʿîr (Aramaic)", num="H5894",
     meaning="a watcher — from a root meaning “to be awake”", lines=["In Daniel 4:13 the watcher is “an holy one”"])),
 (5, "Therefore, we should not automatically assume", "img", dict(src="c05c-holy-watcher", zoom=[1.0, 1.08], focus=[0.5, 0.3])),
 (5, "Let us also turn to the sixth verse", "kjv", dict(ref="Jude 6", verses=kjv("Jude 1:6"), bg="c05d-left-habitation")),
 (5, "Here we encounter angels who abandoned", "img", dict(src="c05d-left-habitation", zoom=[1.0, 1.08], focus=[0.5, 0.4])),
 (5, "We find another passage in Second Peter", "kjv", dict(ref="2 Peter 2:4", verses=kjv("2 Peter 2:4"), bg="c05e-chains-darkness")),
 (5, "These passages contain themes", "img", dict(src="c05e-chains-darkness", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 # 6 Why Did Jude Quote Enoch?
 (6, "If you have your Bible with you", "img", dict(src="c06a-jude-writing", zoom=[1.0, 1.08], focus=[0.45, 0.5])),
 (6, "Let us read verses fourteen and fifteen", "kjv", dict(ref="Jude 14–15", verses=kjv("Jude 1:14", "Jude 1:15"), bg="c06b-ten-thousands")),
 (6, "Notice that Jude identifies Enoch", "img", dict(src="c06b-ten-thousands", zoom=[1.0, 1.1], focus=[0.5, 0.4])),
 (6, "Now compare this passage with First Enoch", "enoch", dict(jude="Jude 14–15", lines=ENOCH19)),
 (6, "So here is the question", "img", dict(src="c06d-quote-vs-canon", zoom=[1.0, 1.08], focus=[0.45, 0.45])),
 (6, "The apostle Paul, for example", "img", dict(src="c06c-paul-areopagus", zoom=[1.0, 1.08], focus=[0.35, 0.4])),
 (6, "That comparison does not settle", "note", dict(side="right", title="Quoting is not canonizing", lines=["Jude quotes a prophecy found in 1 Enoch", "Paul quotes Greek poets — Acts 17:28", "A quotation is not a decision about a whole book"])),
 (6, "Some readers regard Jude's use", "library", dict(zoom=[1.0, 1.06], focus=[0.5, 0.5])),
 # 7 The Evidence Hidden in the Caves
 (7, "For many centuries, complete copies", "img", dict(src="c07a-ethiopian-monastery", zoom=[1.0, 1.08], focus=[0.3, 0.5])),
 (7, "During the late eighteenth century", "img", dict(src="c07b-james-bruce", zoom=[1.0, 1.08], focus=[0.45, 0.45])),
 (7, "brought Ethiopic manuscripts of Enoch", "gfx", dict(g="mapBruce")),
 (7, "But an extraordinary discovery", "img", dict(src="c07-qumran", zoom=[1.0, 1.1], focus=[0.3, 0.5])),
 (7, "Beginning in 1947", "gfx", dict(g="mapQumran")),
 (7, "Among the discoveries were books", "img", dict(src="c07c-cave-jars", zoom=[1.0, 1.1], focus=[0.35, 0.5])),
 (7, "These fragments were written in Aramaic", "gfx", dict(g="five", qumran=True, reveal=[])),
 (7, "Now, consider the significance", "img", dict(src="c07d-aramaic-fragments", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 (7, "The Ethiopian tradition had preserved", "gfx", dict(g="mapLink")),
 (7, "However, the existence of ancient manuscripts", "library", dict(zoom=[1.06, 1.0], focus=[0.5, 0.6])),
 # 8 Who Decided What Belonged in the Bible?
 (8, "To understand why Enoch is absent", "img", dict(src="c08a-measuring-rod", zoom=[1.0, 1.1], focus=[0.45, 0.6])),
 (8, "The term comes through Greek usage", "note", dict(side="left", title="Canon", lines=["From Greek kanōn:", "a measuring rod, a rule, a standard"])),
 (8, "But here is something many people", "gfx", dict(g="canon", reveal=["Most Protestant Bibles", "Roman Catholic Bibles", "Eastern Orthodox traditions", "And the Ethiopian Orthodox"])),
 (8, "These differences developed over centuries", "img", dict(src="c08c-four-bibles", zoom=[1.0, 1.08], focus=[0.55, 0.5])),
 (8, "Ancient writings were copied individually", "img", dict(src="c08b-communities", zoom=[1.0, 1.08], pan=[0.3, 0.7], focus=[0.5, 0.5])),
 (8, "This brings us to a claim", "img", dict(src="c08e-myth-question", zoom=[1.0, 1.08], focus=[0.6, 0.45])),
 (8, "The Council of Nicaea was primarily", "img", dict(src="c08d-nicaea", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 (8, "There is no reliable surviving evidence", "note", dict(side="right", title="Nicaea, AD 325", lines=["Its business: the Arian controversy,", "the date of Easter and church discipline", "No surviving record shows it removed Enoch"])),
 # 9 Why Was Enoch Not Included?
 (9, "There was no single reason", "img", dict(src="c09a-rabbis-scrolls", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 (9, "Instead, we are dealing with several", "gfx", dict(g="reasons", reveal=["First, the eventual Jewish", "Second, religious authorities differed", "Third, churches considered"])),
 (9, "First Enoch was known to several", "img", dict(src="c09b-tertullian", zoom=[1.0, 1.08], focus=[0.35, 0.5])),
 (9, "By the fourth and subsequent centuries", "img", dict(src="c09c-jerome", zoom=[1.0, 1.08], focus=[0.45, 0.45])),
 (9, "Over time, fewer complete copies", "img", dict(src="c09d-fading-shelf", zoom=[1.0, 1.08], pan=[0.3, 0.7], focus=[0.5, 0.5])),
 # 10 The Bible That Never Lost Enoch
 (10, "The Ethiopian Orthodox Tewahedo Church is", "img", dict(src="c10a-aksum-stelae", zoom=[1.0, 1.1], focus=[0.5, 0.4])),
 (10, "Christianity became established within", "gfx", dict(g="mapAksum")),
 (10, "Over the centuries, a rich tradition", "img", dict(src="c10d-ethiopian-scribes", zoom=[1.0, 1.08], focus=[0.4, 0.5])),
 (10, "Within that tradition, First Enoch", "img", dict(src="c10b-ethiopian-church", zoom=[1.0, 1.08], focus=[0.6, 0.45])),
 (10, "That is why I believe", "gfx", dict(g="canon", highlight=True, reveal=[])),
 (10, "These are different historical developments", "img", dict(src="c10c-geez-page", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 # 11 The Elect and the Son of Man
 (11, "Before we conclude today's investigation", "library", dict(zoom=[1.0, 1.06], focus=[0.5, 0.45])),
 (11, "The Book of Parables, within First Enoch", "gfx", dict(g="five", parables=True, reveal=[])),
 (11, "These expressions are particularly interesting", "img", dict(src="c11a-night-vision", zoom=[1.0, 1.08], focus=[0.5, 0.4])),
 (11, "Daniel, chapter seven, verse thirteen, states", "kjv", dict(ref="Daniel 7:13 (part)", verses=kjv("Daniel 7:13", part_end="clouds of heaven,"), bg="c11a-night-vision")),
 (11, "In Matthew, chapter twenty-four", "kjv", dict(ref="Matthew 24:31", verses=kjv("Matthew 24:31"), bg="c11b-four-trumpets")),
 (11, "Who are the Elect?", "img", dict(src="c11b-four-trumpets", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 (11, "These subjects deserve much more", "img", dict(src="c11c-gathering", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 (11, "But I wanted to introduce them", "img", dict(src="c11d-window-ancient", zoom=[1.0, 1.12], focus=[0.55, 0.4])),
 # 12 What Have We Learned?
 (12, "So, was the Book of Enoch deliberately", "library", dict(zoom=[1.08, 1.0], focus=[0.5, 0.55])),
 (12, "What we can establish is", "gfx", dict(g="timeline", reveal=["Substantial portions existed", "Its traditions were known", "Ancient Jewish communities preserved", "Early Christians debated", "Most Jewish and Christian", "And the Ethiopian Orthodox Church"])),
 (12, "Now, does a book have to be included", "img", dict(src="c12b-texts-compared", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 (12, "I encourage you to read", "img", dict(src="c12a-reader-library", zoom=[1.0, 1.08], focus=[0.45, 0.5])),
 (12, "Never underestimate the importance", "img", dict(src="c12c-old-new-words", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 (12, "And never confuse something", "img", dict(src="c12d-scales", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 # 13 Closing
 (13, "Today, we have merely opened the door", "closing", dict()),
 (13, "If you enjoy biblical history", "presenter", dict(side="right", final=True)),
]

shots, last = [], 0.0
chapter_first = set()
for n, (ch, phrase, kind, p) in enumerate(B):
    t = find(phrase, ch, last)
    if ch not in chapter_first:
        chapter_first.add(ch)
        t = OFF["chapters"][ch - 1]["start"] - (0.7 if ch > 1 else 0)  # cut lands just before the chapter's first word
        if NUM[ch - 1]:
            p = dict(p, chapter=f"Chapter {NUM[ch - 1]}", chapterTitle=TITLES[ch - 1])
    if "reveal" in p:
        r, a = [], t
        for ph in p["reveal"]:
            a = find(ph, ch, a); r.append(round(a, 3))
        p = dict(p, reveal=r)
    shots.append(dict(i=n, kind=kind, ch=ch, start=round(t, 3), **p))
    last = t
TOTAL = OFF["total"] + 6.0  # 6 s end card after the last word
for a, b in zip(shots, shots[1:]):
    a["end"] = b["start"]
shots[-1]["end"] = TOTAL
srcs = [s["src"] for s in shots if s["kind"] == "img"]
dups = {x for x in srcs if srcs.count(x) > 1}
json.dump(dict(fps=FPS, opening=OPENING, total=TOTAL, voiceEnd=OFF["total"], shots=shots),
          open("../../src/enoch-shots.json", "w"), ensure_ascii=False, indent=1)
lens = [s["end"] - s["start"] for s in shots]
print(f"{len(shots)} shots, {len(set(srcs))} images, repeats: {sorted(dups) or 'none'}; shot length avg {sum(lens)/len(lens):.1f}s, max {max(lens):.1f}s")
for s in shots:
    if s["end"] - s["start"] > 30: print("  long:", s["i"], s["kind"], s.get("src", s.get("g", "")), round(s["end"] - s["start"], 1))
