"""Episode 002 — The Dark Side of Enoch, Part One — shot plan.
Every beat starts on a phrase of the approved script (times from script-words.json, built by timing.py).
Writes ../../../src/ep002-shots.json for src/DarkEnoch.tsx.
Kinds: img (paper-diorama still), kjv (Scripture card), note (presenter + "Here's a note worth knowing"),
card (code graphic: lists / comparisons / quotes), tree, map, words, title, presenter, library, closing, endcards.
Images are used once; the few deliberate returns (A10, A16, A35, A55, A57, A32) use a different framing.
Problem details found in QA are framed out with zoom + focus (see Visual Assets/asset-register.csv)."""
import json, re, os

FPS = 24
OPENING = 14.0           # signature opening (library → Bible → pop-up → Hermon); narration starts at 4 s
W = json.load(open("script-words.json"))
K = json.load(open("../../book-of-enoch/research/kjv-1769.json"))
OFF = json.load(open("clip-offsets.json"))
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))
WN = [norm(w["w"]) for w in W]

def find(phrase, ch, after=0.0):
    p = [norm(x) for x in phrase.split()]
    for i in range(len(W)):
        if W[i]["ch"] == ch and W[i]["t0"] >= after - 0.01 and WN[i:i + len(p)] == p:
            return W[i]["t0"]
    raise SystemExit(f"anchor not found in sec{ch}: {phrase!r} after {after}")

def kjv(*refs, part_end=None):
    lines = []
    for r in refs:
        t = K[r].replace("# ", "").replace("#", "").strip()
        if part_end and r == refs[-1]:
            t = t[: t.index(part_end) + len(part_end)] + " …"
        lines.append([r.split(":")[1], t])
    return lines

IMG = {f.split("-")[0]: f[:-4] for f in os.listdir("../../../public/ep002/img") if f.endswith(".png")}
CHAP = {1: ("Chapter One", "The World Before the Flood"), 2: ("Chapter Two", "The Man Who Walked With God"),
        3: ("Chapter Three", "Who Were the Sons of God?"), 4: ("Chapter Four", "The Oath upon Mount Hermon"),
        5: ("Chapter Five", "The Forbidden Knowledge"), 6: ("Chapter Six", "The Birth of the Giants"),
        8: ("Chapter Seven", "When the Earth Became Corrupt"), 9: ("Chapter Eight", "The Cry That Reached Heaven"),
        10: ("Chapter Nine", "The Intervention of the Archangels"), 11: ("Chapter Ten", "The Angels Who Left Their Habitation"),
        12: ("Chapter Eleven", "The Petition of the Watchers"), 13: ("Chapter Twelve", "The Man Who Found Grace"),
        14: ("Chapter Thirteen", "And Also After That"), 15: ("Closing", "The Mystery Continues")}

E = "1 ENOCH · TR. R. H. CHARLES (1917)"
def img(code, **k): return ("img", dict(src=IMG[code], **k))
def card(**k): return ("card", k)

# (section, anchor phrase or absolute time, kind/params). Reveal anchors are phrases in the same section.
B = [
 # ---------- Opening (section 0) ----------
 (0, 14.0, ("img", dict(src="../popup/HP5-hermon-landscape", zoom=[1.0, 1.07], focus=[0.5, 0.42]))),
 (0, "In the sixth chapter of Genesis", img("A01", zoom=[1.0, 1.09], focus=[0.5, 0.3], tag=("Genesis 6", "scripture"))),
 (0, "Who were these beings?", img("A02", zoom=[1.12, 1.0], focus=[0.5, 0.35])),
 (0, "An ancient collection of writings", ("library", dict(zoom=[1.15, 1.32], focus=[0.5, 0.72]))),
 (0, "It speaks of a mountain.", ("words", dict(bg="../popup/HP5-hermon-landscape", words=["A mountain.", "An oath.", "Forbidden knowledge.", "A rebellion."],
     reveal=["It speaks of a mountain.", "An oath.", "Forbidden knowledge.", "And a rebellion whose"]))),
 (0, "Tonight, we are going to examine", ("presenter", dict(side="right"))),
 (0, "This is The Dark Side of Enoch.", ("title", dict(bg=IMG["A02"]))),
 # ---------- 1 The World Before the Flood ----------
 (1, "To understand the events described", img("A03", zoom=[1.0, 1.06], pan=[0.35, 0.65], focus=[0.5, 0.5])),
 (1, "In Genesis chapter four, we discover", ("tree", dict(line="cain", reveal=["In Genesis chapter four", "The descendants of Cain", "Genesis chapter four, verses twenty"]))),
 (1, "Genesis chapter four, verses twenty through", ("kjv", dict(ref="Genesis 4:20–22", verses=kjv("Genesis 4:20", "Genesis 4:21", "Genesis 4:22"), bg=IMG["A04"]))),
 (1, "Notice the different occupations", img("A04", zoom=[1.0, 1.08], focus=[0.45, 0.55])),
 (1, "The development of musical instruments.", img("A05", zoom=[1.04, 1.1], focus=[0.5, 0.5])),
 (1, "The working of metals.", img("A06", zoom=[1.3, 1.36], focus=[0.85, 0.35])),
 (1, "Cain built a city.", img("A07", zoom=[1.08, 1.0], focus=[0.5, 0.5], tag=("Genesis 4:17", "scripture"))),
 (1, "But alongside these developments", img("A08", zoom=[1.0, 1.08], focus=[0.4, 0.6])),
 (1, "By the time we reach the sixth", img("A09", zoom=[1.25, 1.3], pan=[0.75, 0.95], focus=[0.9, 0.5])),
 (1, "The Book of Enoch presents an ancient", ("library", dict(zoom=[1.3, 1.42], focus=[0.5, 0.75]))),
 # ---------- 2 The Man Who Walked With God ----------
 (2, "Enoch appears in the fifth chapter", img("A10", zoom=[1.0, 1.08], focus=[0.35, 0.55])),
 (2, "He was the seventh generation from Adam", ("tree", dict(line="seth", reveal=["He was the seventh generation", "He was the father of Methuselah", "Yet what distinguishes Enoch"]))),
 (2, "Genesis chapter five, verses twenty-three", ("kjv", dict(ref="Genesis 5:23–24", verses=kjv("Genesis 5:23", "Genesis 5:24"), bg=IMG["A10"]))),
 (2, "The New Testament offers additional", ("kjv", dict(ref="Hebrews 11:5", verses=kjv("Hebrews 11:5"), bg=IMG["A11"]))),
 (2, "Enoch's departure is unlike", img("A11", zoom=[1.0, 1.1], focus=[0.5, 0.35])),
 (2, "A similarly extraordinary departure", img("A12", zoom=[1.0, 1.08], focus=[0.5, 0.4], tag=("2 Kings 2", "scripture"))),
 (2, "And why did ancient writers associate", img("A13", zoom=[1.08, 1.0], focus=[0.5, 0.55])),
 (2, "Ancient Aramaic fragments discovered", img("A14", zoom=[1.0, 1.1], focus=[0.5, 0.5], tag=("Illustration · Aramaic fragments of 1 Enoch, Qumran", "enoch"))),
 (2, "For our purposes, we will concentrate", card(look="section", label="ANCIENT WRITING · NOT IN MOST BIBLES", title="1 Enoch", lines=["The Book of the Watchers", "chapters 1–36"], bg=IMG["A14"])),
 # ---------- 3 Who Were the Sons of God? ----------
 (3, "Genesis chapter six begins", ("kjv", dict(ref="Genesis 6:1–2", verses=kjv("Genesis 6:1", "Genesis 6:2"), bg=IMG["A15"]))),
 (3, "Who were the sons of God?", ("note", dict(side="left", word="בְּנֵי הָאֱלֹהִים", translit="bene ha-Elohim", meaning="“sons of God”", lines=["Genesis 6:2 · Job 1:6 · Job 2:1 · Job 38:7"]))),
 (3, "In the Book of Job, chapter one", ("kjv", dict(ref="Job 1:6", verses=kjv("Job 1:6"), bg=IMG["A16"]))),
 (3, "A similar gathering is described", img("A16", zoom=[1.0, 1.08], focus=[0.5, 0.3], tag=("Job 2:1", "scripture"))),
 (3, "And in Job chapter thirty-eight", img("A17", zoom=[1.0, 1.08], focus=[0.5, 0.4])),
 (3, "Verse seven reads:", ("kjv", dict(ref="Job 38:7", verses=kjv("Job 38:7"), bg=IMG["A17"]))),
 (3, "This is one reason many ancient", card(look="interp", label="INTERPRETATIONS · NOT SETTLED BY THE TEXT", title="Who were the “sons of God”?", items=[
     ["Heavenly beings", "This is one reason"], ["Descendants of Seth", "Some have understood them"], ["Powerful rulers or nobles", "Others have suggested powerful"]], bg=IMG["A16"])),
 (3, "However, the Book of Enoch presents", img("A18", zoom=[1.0, 1.08], focus=[0.3, 0.5], tag=("1 Enoch 6", "enoch"))),
 (3, "The term Watcher also appears", img("A19", zoom=[1.0, 1.08], focus=[0.3, 0.5])),
 (3, "“I saw in the visions", ("kjv", dict(ref="Daniel 4:13", verses=kjv("Daniel 4:13"), bg=IMG["A19"], strongs=["עִיר", "ʿîr", "H5894 (Aramaic)", "a watcher; wakeful, vigilant"]))),
 (3, "Daniel's account is not describing", card(look="compare", cols=[
     dict(head="Daniel 4:13", label="SCRIPTURE", lines=["“a watcher and an holy one”"], at="In Daniel, the Watcher is described"),
     dict(head="1 Enoch 6–16", label="ANCIENT WRITING", lines=["Watchers who rebelled"], at="In Enoch, we encounter Watchers")], bg=IMG["A19"])),
 # ---------- 4 The Oath upon Mount Hermon ----------
 (4, "According to the sixth chapter", img("A21", zoom=[1.0, 1.1], focus=[0.6, 0.35], tag=("1 Enoch 6", "enoch"))),
 (4, "Their destination was Mount Hermon.", ("map", dict(m="hermon", reveal=["Mount Hermon is not an imaginary", "It is a prominent mountain", "It is also mentioned"]))),
 (4, "It is also mentioned several times", img("A20", zoom=[1.0, 1.07], pan=[0.4, 0.6], focus=[0.5, 0.4], tag=("Deuteronomy 3:8–9 · Psalm 133:3", "scripture"))),
 (4, "The Watchers had observed the daughters", img("A15", zoom=[1.06, 1.0], focus=[0.5, 0.5])),
 (4, "Their leader is commonly identified", img("A22", zoom=[1.0, 1.09], focus=[0.25, 0.35], tag=("1 Enoch 6:3", "enoch"))),
 (4, "The company therefore bound themselves", img("A23", zoom=[1.0, 1.1], focus=[0.45, 0.45], tag=("1 Enoch 6:4–5", "enoch"))),
 (4, "The Enochic narrative associates the name", card(look="quote", label=E, title="1 Enoch 6:6", lines=["“… and they called it Mount Hermon, because they had sworn and bound themselves by mutual imprecations upon it.”"], bg=IMG["A20"])),
 (4, "But within the narrative, the meaning", img("A24", zoom=[1.0, 1.08], focus=[0.5, 0.6])),
 (4, "Consider the significance of that", card(look="compare", cols=[
     dict(head="A mistake", label="", lines=["through ignorance"], at="There is a difference"),
     dict(head="A deliberate choice", label="", lines=["while understanding", "that it is forbidden"], at="deliberately choosing an action")], bg=IMG["A24"])),
 # ---------- 5 The Forbidden Knowledge ----------
 (5, "The Watchers, according to First Enoch", img("A25", zoom=[1.0, 1.08], focus=[0.6, 0.45], tag=("1 Enoch 8", "enoch"))),
 (5, "Azazel is described as teaching", img("A26", zoom=[1.08, 1.0], focus=[0.5, 0.5], tag=("1 Enoch 8:1", "enoch"))),
 (5, "The account also associates him", img("A27", zoom=[1.0, 1.1], focus=[0.4, 0.5])),
 (5, "Other Watchers are credited with", img("A28", zoom=[1.0, 1.07], focus=[0.35, 0.5], tag=("1 Enoch 8:3", "enoch"))),
 (5, "knowledge concerning the movements", img("A29", zoom=[1.7, 1.78], focus=[0.0, 0.5])),
 (5, "Indeed, the Scriptures contain examples", img("A30", zoom=[1.0, 1.07], focus=[0.5, 0.45])),
 (5, "The issue presented in Enoch", card(look="list", label="", title="Knowledge can be used …", items=[
     ["to build", "Knowledge can be used to build."], ["to heal", "Knowledge can be used to heal."], ["to cultivate the earth", "Knowledge can be used to cultivate"],
     ["… or to manipulate, dominate and destroy", "But knowledge can also"]], bg=IMG["A25"])),
 (5, "We have already examined Genesis chapter four", card(look="compare", cols=[
     dict(head="Genesis 4:22", label="SCRIPTURE", lines=["Tubal-cain:", "“an instructer of every", "artificer in brass and iron”"], at="We have already examined"),
     dict(head="1 Enoch 8:1", label="ANCIENT WRITING", lines=["Azazel teaches", "the working of metals"], at="The Book of Enoch attributes")],
     foot=["Genesis does not state a connection.", "However, Genesis does not"], bg=IMG["A06"])),
 (5, "There are also ancient Mesopotamian", img("A31", zoom=[1.0, 1.08], pan=[0.3, 0.6], focus=[0.5, 0.5], tag=("Mesopotamian tradition", "interp"))),
 (5, "Nevertheless, the question remains", card(look="question", lines=["What happens when knowledge develops more rapidly than the wisdom necessary to govern its use?"], bg=IMG["A25"])),
 # ---------- 6 The Birth of the Giants ----------
 (6, "We now return to Genesis chapter six", ("kjv", dict(ref="Genesis 6:4", verses=kjv("Genesis 6:4"), bg=IMG["A32"]))),
 (6, "The Hebrew word translated as giants", ("note", dict(side="right", word="נְפִיל", translit="nephiyl (Nephilim)", num="H5303", meaning="“giants” in the King James Bible",
     lines=["Origin and exact meaning debated", "Greek translators also used a word for giants"]))),
 (6, "According to First Enoch, the unions", img("A32", zoom=[1.0, 1.08], focus=[0.6, 0.35], tag=("1 Enoch 7", "enoch"))),
 (6, "The seventh chapter of First Enoch", img("A33", zoom=[1.0, 1.08], focus=[0.35, 0.6])),
 (6, "When those resources were insufficient", img("A34", zoom=[1.08, 1.0], focus=[0.5, 0.5])),
 (6, "But notice that Genesis describes", img("A35", zoom=[1.0, 1.1], focus=[0.5, 0.35], tag=("Genesis 6:4 · “men of renown”", "scripture"))),
 (6, "History contains many examples", img("A35", zoom=[1.15, 1.15], pan=[0.2, 0.8], focus=[0.5, 0.75])),
 (6, "And their story raises another question.", img("A36", zoom=[1.1, 1.18], focus=[0.8, 0.5], tag=("Mesopotamian literature · Gilgamesh", "interp"))),
 (6, "Fragments of a separate ancient work", img("A37", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("Illustration · the Book of Giants, Qumran", "enoch"))),
 # ---------- A Note from Lady Zelda (section 7) ----------
 (7, "If you appreciate teachings", ("presenter", dict(side="left", subscribe=True))),
 # ---------- 7 When the Earth Became Corrupt (section 8) ----------
 (8, "Genesis chapter six, verse five", ("kjv", dict(ref="Genesis 6:5", verses=kjv("Genesis 6:5"), bg=IMG["A39"]))),
 (8, "There is something particularly significant", img("A39", zoom=[1.3, 1.36], focus=[1.0, 0.5])),
 (8, "Later, in verses eleven and twelve", ("kjv", dict(ref="Genesis 6:11–12", verses=kjv("Genesis 6:11", "Genesis 6:12"), bg=IMG["A40"]))),
 (8, "The Hebrew word associated with violence", ("note", dict(side="left", word="חָמָס", translit="ḥāmās (chamac)", num="H2555", meaning="violence, wrong, injustice", lines=["Genesis 6:11, 13"]))),
 (8, "This is not simply a description", img("A40", zoom=[1.25, 1.3], focus=[0.8, 0.55])),
 (8, "The Book of Enoch provides an expanded", img("A38", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 (8, "The fact that someone is taught", img("A41", zoom=[1.0, 1.08], focus=[0.45, 0.45])),
 (8, "The Scriptures repeatedly emphasize", card(look="question", lines=["The possession of knowledge does not eliminate the responsibility to determine how that knowledge will be used."], bg=IMG["A41"])),
 (8, "According to Enoch, the suffering", img("A42", zoom=[1.0, 1.08], focus=[0.3, 0.45])),
 # ---------- 8 The Cry That Reached Heaven (section 9) ----------
 (9, "The ninth chapter of First Enoch", img("A43", zoom=[1.0, 1.08], focus=[0.35, 0.45], tag=("1 Enoch 9", "enoch"))),
 (9, "Michael.", card(look="names", label=E + " · 1 Enoch 9:1", items=[["Michael", "Michael."], ["Gabriel", "Gabriel."], ["Raphael", "Raphael."], ["Uriel*", "And Uriel, whose"]],
     foot=["* some Greek copies give a different name here", "And Uriel, whose"], bg=IMG["A43"])),
 (9, "The cries of those who have been harmed", img("A46", zoom=[1.0, 1.1], focus=[0.5, 0.3])),
 (9, "In Genesis chapter four, after Cain", img("A44", zoom=[1.0, 1.08], focus=[0.6, 0.5])),
 (9, "Verse ten reads:", ("kjv", dict(ref="Genesis 4:10", verses=kjv("Genesis 4:10"), bg=IMG["A44"]))),
 (9, "Centuries later, in Exodus chapter three", img("A45", zoom=[1.0, 1.07], focus=[0.4, 0.55])),
 (9, "“And the LORD said, I have surely", ("kjv", dict(ref="Exodus 3:7", verses=kjv("Exodus 3:7"), bg=IMG["A45"]))),
 (9, "These passages come from different", card(look="question", lines=["Injustice is not necessarily unseen simply because judgment does not occur immediately."], bg=IMG["A46"])),
 (9, "The Book of Enoch applies a similar", img("A16", zoom=[1.2, 1.3], focus=[0.5, 0.25])),
 # ---------- 9 The Intervention of the Archangels (section 10) ----------
 (10, "In the tenth chapter of First Enoch", card(look="names", label=E + " · 1 Enoch 10", title="Instructions to heavenly messengers", items=[
     ["Raphael — bind Azazel", "According to the account, Raphael"], ["Gabriel — against the offspring", "Gabriel is instructed"],
     ["Michael — bind Semjaza and his associates", "Michael is instructed"], ["Another messenger — warn the son of Lamech", "Another heavenly messenger"]], bg=IMG["A47"], until="According to the account, Raphael")),
 (10, "According to the account, Raphael", img("A47", zoom=[1.0, 1.08], focus=[0.45, 0.5], tag=("1 Enoch 10:4", "enoch"))),
 (10, "The place associated with this confinement", img("A48", zoom=[1.08, 1.0], focus=[0.5, 0.55], tag=("Dudael · 1 Enoch 10:4–5", "enoch"))),
 (10, "Gabriel is instructed to act", img("A49", zoom=[1.0, 1.08], focus=[0.7, 0.4], tag=("1 Enoch 10:9", "enoch"))),
 (10, "Michael is instructed to bind", img("A50", zoom=[1.4, 1.45], focus=[1.0, 0.5], tag=("1 Enoch 10:11–12", "enoch"))),
 (10, "The text describes a period", card(look="quote", label=E, title="1 Enoch 10:12", lines=["“… bind them fast for seventy generations in the valleys of the earth, till the day of their judgement …”"],
     foot=["Not a prophetic calendar.", "We must be careful not"], bg=IMG["A48"])),
 (10, "Another heavenly messenger is instructed", img("A51", zoom=[1.0, 1.08], focus=[0.4, 0.5], tag=("1 Enoch 10:1–3", "enoch"))),
 (10, "Now, you may recognize some", card(look="names", label="WHERE THE NAMES APPEAR", items=[
     ["Michael — Daniel · Jude · Revelation", "Michael appears in"], ["Gabriel — Daniel · Luke", "Gabriel appears in"],
     ["Raphael — Tobit (Apocrypha of the 1611 KJV)", "Raphael appears in"], ["Uriel — other ancient Jewish and Christian writings", "Uriel appears in"]], bg=IMG["A43"])),
 (10, "Nevertheless, their appearance within", img("A51", zoom=[1.25, 1.32], focus=[0.75, 0.4])),
 # ---------- 10 The Angels Who Left Their Habitation (section 11) ----------
 (11, "We now come to one of the most", img("A52", zoom=[1.0, 1.08], pan=[0.6, 0.4], focus=[0.5, 0.5])),
 (11, "The Epistle of Jude, verse six", ("kjv", dict(ref="Jude 6", verses=kjv("Jude 1:6"), bg=IMG["A52"]))),
 (11, "Read those words carefully.", img("A52", zoom=[1.2, 1.28], focus=[0.8, 0.35])),
 (11, "The Greek word translated as habitation", ("note", dict(side="right", word="οἰκητήριον", translit="oikētērion", num="G3613", meaning="a dwelling place, habitation", lines=["Jude 6"]))),
 (11, "Jude does not name Mount Hermon.", card(look="list", label="JUDE 6", title="What Jude does — and does not — say", items=[
     ["Does not name Mount Hermon", "Jude does not name"], ["Does not name Semjaza", "He does not name Semjaza."], ["Does not give their number", "Nor does he identify"],
     ["Does describe transgression, confinement and judgment", "But he does describe"]], bg=IMG["A52"])),
 (11, "Now consider Second Peter chapter two", ("kjv", dict(ref="2 Peter 2:4", verses=kjv("2 Peter 2:4"), bg=IMG["A53"]))),
 (11, "The Greek word translated here", ("note", dict(side="left", word="ταρταρόω", translit="tartaroō", num="G5020", meaning="to cast into Tartarus", lines=["Its only New Testament occurrence: 2 Peter 2:4"]))),
 (11, "It conveys the idea of casting", img("A53", zoom=[1.0, 1.1], focus=[0.5, 0.65])),
 (11, "Verse five:", ("kjv", dict(ref="2 Peter 2:5", verses=kjv("2 Peter 2:5"), bg=IMG["A54"]))),
 (11, "Within two consecutive verses", img("A54", zoom=[1.0, 1.08], focus=[0.35, 0.4])),
 (11, "In verses fourteen and fifteen", ("enoch", dict(lines=["And behold! He cometh with ten thousands of His holy ones", "To execute judgement upon all,", "And to destroy all the ungodly:",
     "And to convict all flesh", "Of all the works of their ungodliness which they have ungodly committed,", "And of all the hard things which ungodly sinners have spoken against Him."], bg=IMG["A54"]))),
 # ---------- 11 The Petition of the Watchers (section 12) ----------
 (12, "The Book of Enoch introduces another", img("A55", zoom=[1.0, 1.08], focus=[0.3, 0.45], tag=("1 Enoch 12–16", "enoch"))),
 (12, "Enoch becomes an intermediary", img("A56", zoom=[1.0, 1.1], focus=[0.45, 0.45])),
 (12, "But the answer they receive", img("A57", zoom=[1.0, 1.12], focus=[0.45, 0.55])),
 (12, "Their petition is rejected.", img("A58", zoom=[1.0, 1.08], focus=[0.3, 0.55], tag=("1 Enoch 14:4", "enoch"))),
 (12, "There is a striking reversal here.", img("A55", zoom=[1.3, 1.36], focus=[0.85, 0.65])),
 (12, "And it is at this point that", img("A57", zoom=[1.35, 1.25], focus=[0.5, 0.2])),
 (12, "Those questions deserve careful study.", ("presenter", dict(side="right"))),
 # ---------- 12 The Man Who Found Grace (section 13) ----------
 (13, "In the midst of the corruption", img("A59", zoom=[1.0, 1.08], focus=[0.25, 0.5])),
 (13, "Genesis chapter six, verse eight", ("kjv", dict(ref="Genesis 6:8–9", verses=kjv("Genesis 6:8", "Genesis 6:9"), bg=IMG["A59"]))),
 (13, "We encountered those same words", img("A10", zoom=[1.25, 1.32], focus=[0.3, 0.45])),
 (13, "The Hebrew word translated as perfect", ("note", dict(side="right", word="תָּמִים", translit="tāmîm", num="H8549", meaning="complete, sound, without blemish", lines=["Genesis 6:9 · “perfect in his generations”"]))),
 (13, "Some interpreters have proposed", card(look="interp", label="INTERPRETATIONS · NOT SETTLED BY THE TEXT", title="“Perfect in his generations”", items=[
     ["His ancestry", "Some interpreters have proposed"], ["His integrity and righteousness", "Others understand the passage"]],
     foot=["One English word does not settle the question.", "This is another subject"], bg=IMG["A59"])),
 (13, "What Genesis clearly tells us", img("A60", zoom=[1.0, 1.08], focus=[0.35, 0.5])),
 (13, "Genesis chapter six, verse twenty-two", ("kjv", dict(ref="Genesis 6:22", verses=kjv("Genesis 6:22"), bg=IMG["A61"]))),
 (13, "The ancient world continued toward", img("A61", zoom=[1.08, 1.0], focus=[0.5, 0.45])),
 (13, "The civilization described in the preceding", img("A62", zoom=[1.0, 1.1], focus=[0.6, 0.45])),
 # ---------- 13 And Also After That (section 14) ----------
 (14, "Many people assume that the flood", img("A63", zoom=[1.0, 1.08], focus=[0.3, 0.4])),
 (14, "Yet there are four words", ("kjv", dict(ref="Genesis 6:4 (part)", verses=kjv("Genesis 6:4", part_end="and also after that"), bg=IMG["A63"], highlight="and also after that"))),
 (14, "After what?", card(look="questions", items=[["After what?", "After what?"], ["What period is being referenced?", "What period is"],
     ["How should we understand giants in later Scripture?", "And how should we understand the appearance"]], bg=IMG["A63"])),
 (14, "Centuries later, in Numbers chapter", img("A64", zoom=[1.0, 1.08], focus=[0.6, 0.3], tag=("Numbers 13", "scripture"))),
 (14, "Verse thirty-three reads:", ("kjv", dict(ref="Numbers 13:33", verses=kjv("Numbers 13:33"), bg=IMG["A64"]))),
 (14, "These words appear within the report", img("A64", zoom=[1.3, 1.36], focus=[0.25, 0.8])),
 (14, "Later, in Deuteronomy, we encounter Og", img("A65", zoom=[1.0, 1.08], focus=[0.45, 0.5], tag=("Deuteronomy 3:11", "scripture"))),
 (14, "In Joshua, we encounter the Anakim.", ("map", dict(m="giants", reveal=["In Joshua, we encounter", "And in the books of Samuel", "The Scriptures contain more"]))),
 (14, "The Scriptures contain more information", img("A66", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("2 Samuel 21 · 1 Chronicles 20", "scripture"))),
 (14, "But what do these connections actually", card(look="questions", items=[["What do these connections actually establish?", "But what do these"],
     ["The continuation of an ancient lineage?", "Are we looking at the continuation"], ["Different populations described in related terms?", "Are we looking at different"]], bg=IMG["A66"])),
 (14, "Those are questions for our next", img("A32", zoom=[1.25, 1.32], focus=[0.75, 0.25])),
 # ---------- Closing (section 15) ----------
 (15, "We began this documentary", card(look="recap", items=[["The sons of God", "We examined the mysterious"], ["The oath on Mount Hermon", "We traveled to Mount Hermon"],
     ["Forbidden knowledge · the giants · corruption", "We considered the knowledge"], ["Jude and Second Peter", "And we examined the passages"]], bg=IMG["A67"])),
 (15, "We have not answered every question.", img("A67", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5])),
 (15, "The Book of Enoch offers us an ancient", card(look="compare", cols=[
     dict(head="Scripture", label="CANONICAL · EXPLICIT STATEMENTS", lines=["Genesis · Jude · 2 Peter"], at="The Book of Enoch offers"),
     dict(head="1 Enoch", label="ANCIENT TRADITION · EXAMINED", lines=["an ancient perspective"], at="Its traditions deserve")], bg=IMG["A67"])),
 (15, "In our next documentary, we will investigate", img("A68", zoom=[1.0, 1.06], pan=[0.25, 0.75], focus=[0.5, 0.5])),
 (15, "Perhaps the most interesting part", ("closing", {})),
 (15, "Do not simply accept a teaching", ("presenter", dict(side="right", final=True))),
]

shots = []
for k, (ch, anchor, (kind, par)) in enumerate(B):
    t = anchor if isinstance(anchor, (int, float)) else find(anchor, ch)
    par = dict(par)
    rv = par.pop("reveal", None)
    if rv: par["reveal"] = [round(find(p, ch, t - 1) - t, 2) for p in rv]
    for key in ("items",):
        if key in par: par[key] = [[a, round(find(b, ch, t - 1) - t, 2)] for a, b in par[key]]
    if "cols" in par: par["cols"] = [dict(c, at=round(find(c["at"], ch, t - 1) - t, 2)) for c in par["cols"]]
    if "foot" in par: par["foot"] = [par["foot"][0], round(find(par["foot"][1], ch, t - 1) - t, 2)]
    par.pop("until", None)
    s = dict(i=k, kind=kind, ch=ch, start=round(t, 3), **par)
    if "tag" in s: s["tag"], s["tagKind"] = s["tag"]
    shots.append(s)

# chapter labels on the first shot of each section
seen = set()
for s in shots:
    if s["ch"] in CHAP and s["ch"] not in seen:
        seen.add(s["ch"]); s["chapter"], s["chapterTitle"] = CHAP[s["ch"]]

voice_end = OFF["total"]
CLOSE_SIG = 14.0
for a, b in zip(shots, shots[1:]):
    a["end"] = b["start"]
    assert a["end"] > a["start"], (a, b)
shots[-1]["end"] = round(voice_end + 0.8, 3)
END_CARDS = 13.0
total = round(shots[-1]["end"] + END_CARDS, 3)
shots.append(dict(i=len(shots), kind="endcards", ch=15, start=shots[-1]["end"], end=total))

json.dump(dict(fps=FPS, opening=OPENING, total=total, voiceEnd=voice_end, shots=shots),
          open("../../../src/ep002-shots.json", "w"), ensure_ascii=False, indent=1)
lens = [s["end"] - s["start"] for s in shots]
print(len(shots), "shots; total", round(total, 1), "s; longest", round(max(lens), 1), "s at", shots[lens.index(max(lens))]["start"])
for s, L in zip(shots, lens):
    if L > 22 or L < 3: print(f"  {s['i']:3} {s['kind']:9} {s['start']:7.1f} {L:5.1f}s {s.get('src', s.get('look', s.get('ref', '')))}")
from collections import Counter
print("image uses >1:", {k: v for k, v in Counter(s["src"] for s in shots if s["kind"] == "img").items() if v > 1})
