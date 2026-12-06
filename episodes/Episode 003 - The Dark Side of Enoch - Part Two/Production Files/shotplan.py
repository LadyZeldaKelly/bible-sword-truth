"""Episode 003 — The Darker Side of Enoch, Part Two — shot plan.
Translates the approved scene plan (plan.py → Storyboards/production-plan.md) into timed shots.
Every beat starts on a phrase of the recorded narration (times from script-words.json, built by timing.py);
anchors are searched in order through the whole narration, so a repeated phrase always means the next occurrence.
Writes ../../../src/ep003-shots.json for src/DarkerEnoch.tsx.
Kinds: img, kjv (Scripture card; [brackets] = KJV italics), word (Hebrew/Greek word card), note (presenter +
"Here's a note worth knowing."), elhanan (2 Sam 21:19 / 1 Chr 20:5), photo (K.3375), bed, bars, six, five, card,
map, words, title, presenter, library, closing, endcards.
B08 (haloed icons) is NOT used. B55 was not needed (CC0 photo of K.3375). B60 is used only if it was delivered."""
import json, re, os

FPS = 24
OPENING = 12.18          # signature opening (library → Bible → pop-up → Canaan at dusk); "THE ANAKIM" overlays its last second
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
W = json.load(open("script-words.json"))
K = json.load(open("../../book-of-enoch/research/kjv-1769.json"))
OFF = json.load(open("clip-offsets.json"))
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))
WN = [norm(w["w"]) for w in W]

def find(phrase, after=0.0):
    p = [norm(x) for x in phrase.split()]
    for i in range(len(W)):
        if W[i]["t0"] >= after - 0.01 and WN[i:i + len(p)] == p:
            return W[i]["t0"], W[i]["ch"]
    raise SystemExit(f"anchor not found: {phrase!r} after {after}")

def kjv(*refs, part_end=None):
    lines = []
    for r in refs:
        t = K[r].replace("# ", "").replace("#", "").strip()
        if part_end and r == refs[-1]:
            t = t[: t.index(part_end) + len(part_end)] + " …"
        lines.append([r.split(":")[1], t])
    return lines

PUB = "../../../public/"
IMG = {}
for folder in ("ep002/img", "ep003/img"):
    for f in os.listdir(PUB + folder):
        if f.endswith(".png"): IMG[f.split("-")[0]] = f"{folder}/{f[:-4]}"
IMG["K3375"] = "ep003/archive/K3375-flood-tablet-cc0"
ROAD = "B60" if "B60" in IMG else "B07"      # B60 (five roads) still generating at build time → crossroads B07

CHAP = {1: ("Chapter One", "And Also After That"), 2: ("Chapter Two", "The Watchers and the Judgment"),
        3: ("Chapter Three", "Noah and the Eight Survivors"), 4: ("Chapter Four", "The Twelve Spies"),
        5: ("Chapter Five", "The Many Names of the Giants"), 6: ("Chapter Six", "King Og of Bashan"),
        8: ("Chapter Seven", "Goliath and the Giants of Gath"), 9: ("Chapter Eight", "The Book of Giants"),
        10: ("Chapter Nine", "Gilgamesh"), 11: ("Chapter Ten", "Two Flood Accounts"),
        12: ("Chapter Eleven", "Five Explanations"), 13: ("Chapter Twelve", "Angels in Chains"),
        14: ("Closing", "The Mystery Remains")}

E = "1 ENOCH · TR. R. H. CHARLES (1917)"
INTERP = "INTERPRETATIONS · NOT SETTLED BY THE TEXT"
def img(code, **k): return ("img", dict(src=IMG[code], **k))
def card(**k): return ("card", k)
def kv(ref, *refs, bg, **k): return ("kjv", dict(ref=ref, verses=kjv(*refs, part_end=k.pop("part_end", None)), bg=IMG[bg], **k))
def word(**k): return ("word", dict(k, bg=IMG[k["bg"]]))
def five(n, bg): return ("five", dict(upto=n, bg=IMG[bg]))
S, N, I = "scripture", "enoch", "interp"

B = [
 # ---------- Opening (section 0) — names cut every ~1–2 s ----------
 ("The Rephaim.", img("B03", zoom=[1.04, 1.12], pan=[0.4, 0.6], focus=[0.5, 0.5], name="THE REPHAIM")),
 ("King Og of Bashan.", img("A65", zoom=[1.0, 1.08], focus=[0.45, 0.5], name="KING OG OF BASHAN")),
 ("Goliath of Gath.", img("A66", zoom=[1.0, 1.08], focus=[0.5, 0.3], name="GOLIATH OF GATH")),
 ("And the other giants whose", img("B01", zoom=[1.14, 1.0], focus=[0.7, 0.4])),
 ("In our previous documentary,", img("A23", zoom=[1.0, 1.08], focus=[0.45, 0.45], tag=("Part One · The Watchers", N))),
 ("the corruption of the ancient world", img("A34", zoom=[1.08, 1.0], focus=[0.5, 0.5])),
 ("In the sixth chapter of Genesis, we encounter", kv("Genesis 6:4 (part)", "Genesis 6:4", part_end="and also after that", bg="B05", highlight="and also after that")),
 ("If the offspring of the fallen angels", img("B42", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 ("And could ancient manuscripts", img("A14", zoom=[1.0, 1.1], pan=[0.35, 0.65], focus=[0.5, 0.5], tag=("Illustration · Dead Sea Scrolls fragments", N))),
 ("Today, we continue our investigation.", ("presenter", dict(side="right"))),
 ("I am Lady Zelda, and this is", ("title", dict(bg=IMG["NP5"]))),
 # ---------- 1 And Also After That ----------
 ("Our investigation begins in the sixth chapter", img("B04", zoom=[1.0, 1.1], focus=[0.5, 0.55])),
 ("Genesis, chapter six, verses one", kv("Genesis 6:1–3", "Genesis 6:1", "Genesis 6:2", "Genesis 6:3", bg="B05")),
 ("There were giants in the earth", kv("Genesis 6:4", "Genesis 6:4", bg="B06", highlight="and also after that")),
 ("There are several important expressions", card(look="list", label="SCRIPTURE · GENESIS 6:1–4", title="Key expressions", items=[
     ["the sons of God", "The sons of God."], ["the daughters of men", "The daughters of men."], ["the giants", "The giants."],
     ["the mighty men of old", "The mighty men of old."], ["the men of renown", "And the men of renown."]], bg=IMG["B05"])),
 ("The Hebrew word translated as giants", word(word="נְפִלִים", translit="Nephilim", num="H5303", meaning="“giants” in Genesis 6:4 (KJV)",
     word2=["נָפַל", "naphal", "H5307", "to fall"], reveal=["The word is frequently associated"], bg="B04")),
 ("This association has led many interpreters", img("A18", zoom=[1.0, 1.08], focus=[0.3, 0.5], tag=("Interpretation · “the fallen ones”", I))),
 ("However, the precise origin", img("B04", zoom=[1.3, 1.36], focus=[0.5, 0.65], tag=("Origin and meaning debated", I))),
 ("There is another Hebrew word in this passage.", word(word="גִּבּוֹר", translit="gibbor", num="H1368", meaning="a mighty man, a warrior; strength, power",
     lines=["Genesis 6:4 · “mighty men”"], bg="B06")),
 ("These words are important because", img("B06", zoom=[1.04, 1.12], pan=[0.3, 0.7], focus=[0.5, 0.5])),
 ("But what about those four words?", kv("Genesis 6:4 (part)", "Genesis 6:4", part_end="and also after that", bg="B07", highlight="and also after that")),
 ("Does this mean that the events", card(look="interp", label=INTERP, title="“And also after that”", items=[
     ["More than once?", "Does this mean that the events"], ["Continued after the first events?", "Does it mean that the giants"],
     ["Appeared again after the Flood?", "Or does it suggest"]], bg=IMG["B07"])),
 ("Genesis does not explicitly tell us", img("B07", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("But another passage, written much later", img("A64", zoom=[1.0, 1.08], focus=[0.5, 0.35])),
 # ---------- 2 The Watchers and the Judgment ----------
 ("In the first part of our investigation, we examined", img("A21", zoom=[1.0, 1.1], focus=[0.6, 0.35], tag=("1 Enoch · the Book of the Watchers", N))),
 ("According to this ancient account", img("A23", zoom=[1.2, 1.28], focus=[0.6, 0.45], tag=("1 Enoch 6", N))),
 ("Their offspring were described as giants.", img("A32", zoom=[1.0, 1.08], focus=[0.6, 0.3])),
 ("The seventh chapter of Enoch", img("A33", zoom=[1.0, 1.08], focus=[0.35, 0.6], tag=("1 Enoch 7", N))),
 ("When those resources were no longer", img("A34", zoom=[1.2, 1.28], focus=[0.25, 0.6])),
 ("The ninth chapter describes", img("A46", zoom=[1.0, 1.1], focus=[0.5, 0.3], tag=("1 Enoch 9", N))),
 ("In the tenth chapter, judgment", img("A47", zoom=[1.0, 1.08], focus=[0.45, 0.5], tag=("1 Enoch 10", N))),
 ("The earth is to be cleansed", img("A62", zoom=[1.1, 1.0], focus=[0.5, 0.45])),
 ("Although the Book of Enoch provides", card(look="compare", cols=[
     dict(head="Genesis 6", label="SCRIPTURE", lines=["a brief account"], at="Although the Book of Enoch"),
     dict(head="1 Enoch 6–10", label="ANCIENT WRITING", lines=["a more elaborate account"], at="a much more elaborate account")],
     foot=["Recognizable parallels", "there are recognizable parallels"], bg=IMG["A62"])),
 ("Genesis, chapter six, verses eleven", kv("Genesis 6:11–12", "Genesis 6:11", "Genesis 6:12", bg="A40")),
 ("The biblical account emphasizes", card(look="compare", cols=[
     dict(head="Genesis", label="SCRIPTURE", lines=["corruption", "violence", "divine judgment"], at="The biblical account emphasizes"),
     dict(head="1 Enoch", label="ANCIENT WRITING", lines=["expands upon", "the circumstances"], at="The Enochic account expands")], bg=IMG["A40"])),
 ("It is important to remember", ("library", dict(zoom=[1.15, 1.3], focus=[0.5, 0.72]))),
 ("The Book of Enoch is preserved as Scripture", card(look="section", label="1 ENOCH · CANON", title="1 Enoch", lines=[
     "Scripture in the Ethiopian Orthodox Tewahedo tradition", "Not in the canon used by most other Christian traditions"], bg=IMG["B09"])),
 ("Fragments of Enoch discovered", img("B09", zoom=[1.0, 1.1], focus=[0.6, 0.6], tag=("Illustration · Qumran, near the Dead Sea", N))),
 ("The ideas contained within these writings", img("A13", zoom=[1.0, 1.08], focus=[0.5, 0.55])),
 # ---------- 3 Noah and the Eight Survivors ----------
 ("Before we investigate the giants who appeared", img("B10", zoom=[1.0, 1.08], focus=[0.45, 0.45])),
 ("Genesis, chapter six, verse nine.", kv("Genesis 6:9", "Genesis 6:9", bg="B10", highlight="perfect in his generations")),
 ("The Hebrew word translated as perfect", ("note", dict(side="right", word="תָּמִים", translit="tāmîm (tamim)", num="H8549",
     meaning="complete, sound, blameless, without blemish", lines=["Genesis 6:9 · “perfect in his generations”"]))),
 ("Some biblical interpreters believe", img("A59", zoom=[1.0, 1.08], focus=[0.25, 0.5], tag=("Interpretation", I))),
 ("The Hebrew word tamim is also used", card(look="interp", label="TAMIM · STRONG'S H8549", title="Used elsewhere in Scripture for …", items=[
     ["moral integrity", "to describe moral integrity"], ["physical soundness", "and physical soundness"]],
     foot=["The word itself does not establish an uncorrupted genetic bloodline.", "The word itself does not"], bg=IMG["A59"])),
 ("That is an interpretation of the passage", img("B10", zoom=[1.3, 1.22], focus=[0.45, 0.4], tag=("An interpretation — not an explicit statement", I))),
 ("According to the biblical narrative, eight", img("B11", zoom=[1.0, 1.06], focus=[0.5, 0.5])),
 ("Noah.", card(look="names", label="SCRIPTURE · GENESIS 7:13 · 1 PETER 3:20", title="Eight aboard the ark", items=[
     ["Noah", "Noah."], ["his wife", "His wife."], ["Shem, Ham and Japheth", "His three sons"], ["their three wives", "And their three wives."]], bg=IMG["B11"])),
 ("Genesis does not provide detailed genealogies", img("B12", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Could ancestry associated with the Nephilim", img("B12", zoom=[1.25, 1.32], focus=[0.35, 0.5], tag=("Speculation", I))),
 ("But the absence of a genealogy", card(look="question", lines=["The absence of a genealogy is not evidence that such ancestry existed."], bg=IMG["B12"])),
 ("Now consider Genesis, chapter seven", kv("Genesis 7:23", "Genesis 7:23", bg="B13", highlight="and Noah only remained [alive]")),
 ("The destruction described here", img("B13", zoom=[1.0, 1.08], pan=[0.35, 0.65], focus=[0.5, 0.5])),
 ("And if the giants were among those", img("A63", zoom=[1.08, 1.0], focus=[0.3, 0.4])),
 ("How do we explain their appearance", img("B01", zoom=[1.0, 1.18], focus=[0.8, 0.35])),
 # ---------- 4 The Twelve Spies ----------
 ("For that, we must travel forward in time", img("B14", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5], tag=("Numbers 13", S))),
 ("Their assignment was to examine", img("B15", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Were the people strong", card(look="list", label="SCRIPTURE · NUMBERS 13:18–20", title="The spies' questions", items=[
     ["Strong or weak?", "Were the people strong"], ["Few or many?", "Were they few or many"],
     ["Fortified cities?", "Were their cities fortified"], ["Fertile land?", "Was the land fertile"]], bg=IMG["B15"])),
 ("The men returned after forty days.", img("B16", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5], tag=("Numbers 13:23–25", S))),
 ("But they also brought troubling news.", img("B17", zoom=[1.0, 1.1], focus=[0.5, 0.35])),
 ("Numbers, chapter thirteen, verse twenty-eight.", kv("Numbers 13:28", "Numbers 13:28", bg="B17", highlight="the children of Anak")),
 ("These people would become", img("B02", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("The Anakim · Hebron", S))),
 ("Numbers, chapter thirteen, verse thirty-three.", kv("Numbers 13:33", "Numbers 13:33", bg="B18", highlight="the giants",
     strongs=["נְפִלִים", "Nephilim", "H5303", "the word of Genesis 6:4"])),
 ("There it is again.", card(look="compare", cols=[
     dict(head="Genesis 6:4", label="SCRIPTURE · BEFORE THE FLOOD", lines=["“There were giants", "in the earth …”"], at="There it is again.", kind=S),
     dict(head="Numbers 13:33", label="SCRIPTURE · AFTER THE FLOOD", lines=["“And there we saw", "the giants …”"], at="The same Hebrew term", kind=S)],
     foot=["Nephilim — only these two verses in the Hebrew Bible", "These are the only two verses"], bg=IMG["B18"])),
 ("One passage describes the ancient world", img("B05", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Before the Flood", S))),
 ("The other appears in an account set", img("B18", zoom=[1.0, 1.1], focus=[0.6, 0.4], tag=("After the Flood", S))),
 ("But there is something else", img("B15", zoom=[1.25, 1.3], focus=[0.3, 0.6])),
 ("Caleb encouraged the people", img("B21", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("Caleb and Joshua · Numbers 13:30 · 14:6–9", S))),
 ("The majority, however, discouraged", img("B20", zoom=[1.0, 1.06], pan=[0.35, 0.6], focus=[0.5, 0.5])),
 ("Scripture describes their account", img("B20", zoom=[1.28, 1.34], focus=[0.6, 0.55], tag=("“an evil report” · Numbers 13:32", S))),
 ("The existence of the Anakim is supported", img("B02", zoom=[1.25, 1.32], focus=[0.5, 0.35])),
 ("But the language concerning grasshoppers", img("B19", zoom=[1.0, 1.1], focus=[0.5, 0.6], tag=("“as grasshoppers” · Numbers 13:33", S))),
 ("Were they reporting an actual", card(look="questions", items=[
     ["An actual ancestral connection to the Nephilim?", "Were they reporting an actual"],
     ["Or the reputation of those ancient beings?", "Or were they invoking"]],
     foot=["The passage raises the question. It does not resolve it.", "The passage raises the question."], bg=IMG["B19"])),
 # ---------- 5 The Many Names of the Giants ----------
 ("When reading the King James Bible, it is easy", ("map", dict(m="peoples", reveal=[3.0, 4.6, 6.2, 7.8]))),
 ("First, we have the Anakim.", img("B02", zoom=[1.08, 1.0], focus=[0.5, 0.5], tag=("Anakim · Hebron and southern Canaan", S))),
 ("Next, we encounter the Emim.", img("B22", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5], tag=("Emim · Moab", S))),
 ("Deuteronomy, chapter two, verses ten", kv("Deuteronomy 2:10–11", "Deuteronomy 2:10", "Deuteronomy 2:11", bg="B22", highlight="the Moabites call them Emims")),
 ("Now consider another group.", img("B23", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Zamzummim · Ammon", S))),
 ("Deuteronomy, chapter two, verses twenty", kv("Deuteronomy 2:20–21", "Deuteronomy 2:20", "Deuteronomy 2:21", bg="B23", highlight="the Ammonites call them Zamzummims")),
 ("Once again, we encounter an ancient population", img("B23", zoom=[1.25, 1.32], focus=[0.7, 0.45])),
 ("Then there are the Rephaim.", img("B03", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("Rephaim", S))),
 ("The Hebrew term is associated with Strong's", word(word="רְפָאִים", translit="Rephaim", num="H7497", meaning="an ancient people of great stature",
     word2=["", "related terms", "", "the departed dead"], reveal=["In other contexts, related"], bg="B24")),
 ("This is another example of why", img("B24", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("Here's a note worth knowing.", ("note", dict(side="left", title="“Giants” in the King James Bible", meaning="One English word — several Hebrew names",
     lines=["Nephilim · Anakim · Emim · Zamzummim · Rephaim"]))),
 ("The Nephilim of Genesis, the Anakim", card(look="names", label="SCRIPTURE · WHERE THE NAMES APPEAR", title="Related — not one identical population", items=[
     ["Nephilim — Genesis 6:4 · Numbers 13:33", 0.4], ["Anakim — Hebron · Numbers 13", 1.6], ["Emim — Moab · Deuteronomy 2:10–11", 2.8],
     ["Zamzummim — Ammon · Deuteronomy 2:20–21", 4.0], ["Rephaim — Bashan · Deuteronomy 3:11", 5.2]], bg=IMG["B24"])),
 ("The Bible establishes certain associations", ("presenter", dict(side="right"))),
 # ---------- 6 King Og of Bashan ----------
 ("And that brings us to one of the most extraordinary", img("B25", zoom=[1.0, 1.08], pan=[0.3, 0.65], focus=[0.5, 0.5])),
 ("King Og ruled over Bashan", img("B25", zoom=[1.3, 1.36], focus=[0.75, 0.45], tag=("Bashan · east of the Jordan", S))),
 ("His name appears in the biblical accounts", img("B29", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5])),
 ("But what makes Og particularly", img("B26", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 ("For only Og king of Bashan", kv("Deuteronomy 3:11", "Deuteronomy 3:11", bg="A65", highlight="nine cubits [was] the length thereof, and four cubits the breadth of it")),
 ("Nine cubits long.", ("bed", dict(reveal=["Four cubits wide.", "Using an eighteen-inch cubit", "It is substantially longer"]))),
 ("But before we conclude that Og", img("B26", zoom=[1.2, 1.0], focus=[0.5, 0.4], tag=("The bedstead's dimensions — not the man's", I))),
 ("Ancient cubit measurements also varied.", card(look="list", label="MEASUREMENT", title="The cubit", items=[
     ["a forearm's length, elbow to fingertip", 0.3], ["18 inches = a conventional estimate", 0.9], ["lengths varied by time and place", 1.5]], bg=IMG["A65"])),
 ("Some scholars have even questioned", img("B28", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Some scholars: a funerary object?", I))),
 ("Whatever its precise purpose", img("B27", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5], tag=("Rabbath of the children of Ammon", S))),
 ("Og is also specifically associated", img("B24", zoom=[1.3, 1.36], focus=[0.3, 0.55], tag=("Og · the remnant of the Rephaim", S))),
 ("And Og would not be the last", img("A66", zoom=[1.25, 1.32], focus=[0.5, 0.25])),
 # ---------- A note from Lady Zelda (section 7) ----------
 ("Before we continue our investigation, I would like", ("presenter", dict(side="right", warm=True))),
 ("Many of you requested this second installment", ("library", dict(zoom=[1.0, 1.12], focus=[0.5, 0.72], warm=True))),
 ("The purpose of this channel is not", ("presenter", dict(side="left", warm=True))),
 ("If you enjoy exploring biblical history", ("presenter", dict(side="left", warm=True, stay=True, promo="subscribe"))),
 ("And if you are finding this documentary", ("presenter", dict(side="left", warm=True, stay=True, promo="like"))),
 ("I would also like to hear your thoughts", ("presenter", dict(side="left", warm=True, stay=True, promo="comments"))),
 ("How do you believe the giants", ("presenter", dict(side="left", warm=True, stay=True, promo="question"))),
 ("Now, let us return to our investigation.", ("library", dict(zoom=[1.12, 1.4], focus=[0.5, 0.75]))),
 # ---------- 7 Goliath and the Giants of Gath (section 8) ----------
 ("Perhaps the most famous giant", img("B30", zoom=[1.0, 1.08], pan=[0.3, 0.65], focus=[0.5, 0.5])),
 ("The account of David and Goliath", img("B31", zoom=[1.0, 1.08], focus=[0.6, 0.4])),
 ("But many people are unaware", img("A66", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("Gath", S))),
 ("First Samuel, chapter seventeen, verse four.", kv("1 Samuel 17:4", "1 Samuel 17:4", bg="B31", highlight="six cubits and a span")),
 ("Using the conventional eighteen-inch cubit", ("bars", dict(stage=1))),
 ("However, ancient manuscript evidence", img("B32", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Illustration · 4QSamᵃ, Dead Sea Scrolls", N))),
 ("This reading is also found", ("bars", dict(stage=2, reveal=["Using the same conventional", "Scholars have debated"]))),
 ("But Goliath was not alone.", card(look="names", label="SCRIPTURE · 2 SAMUEL 21 · 1 CHRONICLES 20", title="Warriors associated with the giants of Gath", items=[
     ["Ishbi-benob", 0.8], ["Saph (Sippai)", 1.6], ["Lahmi, the brother of Goliath", 2.4], ["a man with six fingers and six toes", 3.2]], bg=IMG["A66"])),
 ("The first is Ishbibenob.", img("B33", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("Ishbi-benob · 2 Samuel 21:16–17", S))),
 ("The next individual is Saph.", img("B34", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5], tag=("Saph · Sippai (1 Chronicles 20:4) · Sibbechai", S))),
 ("Another warrior was Lahmi", img("B35", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("Lahmi · Elhanan · 1 Chronicles 20:5", S))),
 ("Now, here's a note worth knowing.", ("note", dict(side="left", title="Elhanan and Goliath", meaning="2 Samuel 21:19 · 1 Chronicles 20:5", lines=[]))),
 ("If you are following along in your King James Bible", ("elhanan", dict(stage=1, reveal=["You may notice that the words", "In traditional editions"]))),
 ("In this particular passage, the underlying Hebrew", img("B35", zoom=[1.25, 1.32], focus=[0.35, 0.5], tag=("The Hebrew text of 2 Samuel 21:19", S))),
 ("The King James translators supplied", ("elhanan", dict(stage=2, reveal=["the parallel account found in First Chronicles"]))),
 ("Some biblical scholars believe that a copying", img("B32", zoom=[1.25, 1.32], focus=[0.4, 0.5], tag=("One proposed explanation — debated", I))),
 ("Although the precise explanation remains debated", ("presenter", dict(side="right"))),
 ("Finally, we encounter an unnamed warrior", img("B36", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 ("Second Samuel, chapter twenty-one, verse twenty.", kv("2 Samuel 21:20", "2 Samuel 21:20", bg="B36", highlight="six fingers, and on every foot six toes")),
 ("The condition of possessing additional", ("six", dict(reveal=["It is a documented human", "Its presence does not"]))),
 ("But it is interesting that the biblical writer", img("B36", zoom=[1.3, 1.36], focus=[0.5, 0.4])),
 ("Second Samuel concludes this account", kv("2 Samuel 21:22", "2 Samuel 21:22", bg="B37", highlight="These four were born to the giant in Gath")),
 ("The account demonstrates", img("B37", zoom=[1.08, 1.0], pan=[0.6, 0.4], focus=[0.5, 0.5])),
 # ---------- 8 The Book of Giants (section 9) ----------
 ("Our investigation now takes us away", img("B09", zoom=[1.08, 1.0], focus=[0.4, 0.4])),
 ("Among the remarkable discoveries", img("A37", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("Illustration · the Book of Giants, Qumran", N))),
 ("This is not simply another name", card(look="section", label="DEAD SEA SCROLLS · ARAMAIC", title="The Book of Giants", lines=[
     "a distinct ancient work", "part of the wider Enochic tradition"], bg=IMG["A37"])),
 ("Fragments of the composition survive", card(look="names", label="ARAMAIC MANUSCRIPTS · QUMRAN", items=[["4Q203", "4Q203"], ["4Q530", "4Q530"], ["4Q531", "and 4Q531"]], bg=IMG["A37"])),
 ("Unlike the Book of Watchers", img("A32", zoom=[1.2, 1.28], focus=[0.7, 0.3])),
 ("They experience disturbing dreams.", img("B38", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Dreams that appear to foretell", img("B39", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 ("Because the surviving manuscripts", img("B40", zoom=[1.0, 1.08], focus=[0.5, 0.55], tag=("The manuscripts are fragmentary", I))),
 ("Among the figures named", card(look="names", label="THE BOOK OF GIANTS · NAMES IN THE FRAGMENTS", items=[["Ohyah", "Ohyah"], ["Hahyah", "Hahyah"], ["Mahaway", "and Mahaway"]], bg=IMG["B38"])),
 ("The giants seek understanding", img("B38", zoom=[1.25, 1.32], focus=[0.6, 0.35])),
 ("Enoch becomes associated with", img("B41", zoom=[1.0, 1.08], focus=[0.35, 0.5])),
 ("Imagine the extraordinary nature", img("B42", zoom=[1.08, 1.0], focus=[0.5, 0.45])),
 ("Divine judgment.", ("words", dict(bg=IMG["B42"], words=["Divine judgment."], reveal=[0.0]))),
 ("Their physical strength", img("B38", zoom=[1.12, 1.2], pan=[0.25, 0.45], focus=[0.5, 0.55])),
 # ---------- 9 Gilgamesh (section 10) ----------
 ("But there is another name associated", img("A37", zoom=[1.25, 1.32], focus=[0.4, 0.5])),
 ("A name that takes our investigation", img("B43", zoom=[1.0, 1.08], pan=[0.3, 0.6], focus=[0.5, 0.5])),
 ("Gilgamesh is one of the most famous", img("B44", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("Mesopotamian literature", I))),
 ("Traditionally identified as a king of Uruk", img("B43", zoom=[1.25, 1.32], focus=[0.75, 0.45], tag=("Uruk · historical existence uncertain", I))),
 ("In the Epic of Gilgamesh, he is described", img("B44", zoom=[1.3, 1.36], focus=[0.5, 0.35], tag=("Epic of Gilgamesh · two-thirds divine, one-third human", I))),
 ("Does any of this sound familiar?", card(look="compare", cols=[
     dict(head="Genesis 6:4", label="SCRIPTURE", lines=["mighty men of old", "men of renown"], at="Genesis describes mighty men", kind=S),
     dict(head="1 Enoch", label="ANCIENT WRITING", lines=["offspring of heavenly", "beings and women"], at="The Book of Enoch describes offspring", kind=N),
     dict(head="Gilgamesh", label="MESOPOTAMIAN LITERATURE", lines=["heroes of divine and", "human ancestry"], at="And Mesopotamian literature describes", kind=I)],
     foot=["Similar themes — not identical events", "But similarities do not"], bg=IMG["B44"])),
 ("What makes the connection particularly", img("A37", zoom=[1.0, 1.08], focus=[0.55, 0.5], tag=("Gilgamesh is named in the Book of Giants", N))),
 ("Another figure associated with the Book of Giants", img("B45", zoom=[1.0, 1.1], focus=[0.5, 0.4], tag=("Hobabish — linked by scholars with Humbaba · readings disputed", I))),
 ("Nevertheless, these connections", img("B46", zoom=[1.0, 1.08], pan=[0.3, 0.65], focus=[0.5, 0.5])),
 # ---------- 10 Two Flood Accounts (section 11) ----------
 ("There is another connection between the Epic", img("B47", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("He seeks out Utnapishtim", img("B48", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5])),
 ("Utnapishtim recounts how he was warned", img("B49", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Epic of Gilgamesh · Tablet XI", I))),
 ("He survives the Flood", img("B50", zoom=[1.0, 1.1], focus=[0.5, 0.35], tag=("A dove · a swallow · a raven", I))),
 ("Now consider the eighth chapter of Genesis.", img("B51", zoom=[1.0, 1.08], focus=[0.45, 0.45], tag=("Genesis 8:7", S))),
 ("He also releases a dove", img("B52", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("Genesis 8:8–11", S))),
 ("These accounts are not identical.", card(look="compare", cols=[
     dict(head="Genesis 8", label="SCRIPTURE", lines=["a raven", "a dove", "the dove with an olive leaf"], at="These accounts are not identical.", kind=S),
     dict(head="Gilgamesh XI", label="MESOPOTAMIAN LITERATURE", lines=["a dove", "a swallow", "a raven"], at="These accounts are not identical.", kind=I)],
     foot=["Different theology · remarkable similarities", "But the similarities are remarkable"], bg=IMG["B50"])),
 ("Here's a note worth knowing.", ("photo", dict(src=IMG["K3375"], presenter=True))),
 ("Dating from the seventh century", img("B53", zoom=[1.0, 1.08], pan=[0.6, 0.75], focus=[0.5, 0.6], tag=("Nineveh · Library of Ashurbanipal (reconstruction)", I))),
 ("In 1872, George Smith identified", img("B54", zoom=[1.18, 1.26], focus=[0.6, 0.6], tag=("Illustration · George Smith, 1872", I))),
 ("The surviving tablet is evidence", ("photo", dict(src=IMG["K3375"], caption="Evidence of a literary tradition — not geological proof"))),
 ("Nor does it establish that Gilgamesh", img("B44", zoom=[1.1, 1.18], focus=[0.35, 0.5])),
 ("But it provides an extraordinary window", img("B53", zoom=[1.3, 1.22], focus=[0.75, 0.6])),
 # ---------- 11 Five Explanations (section 12) ----------
 ("And it brings us back to our original question.", img(ROAD, zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("We have now examined biblical passages", kv("Genesis 6:4 (part)", "Genesis 6:4", part_end="and also after that", bg="B05", highlight="and also after that")),
 ("ancient populations", img("B31", zoom=[1.2, 1.26], focus=[0.6, 0.4])),
 ("manuscript traditions", img("A37", zoom=[1.1, 1.16], focus=[0.5, 0.5])),
 ("and the literary connections", img("B43", zoom=[1.1, 1.16], focus=[0.5, 0.45])),
 ("But how do we explain the giants who appeared", img("B01", zoom=[1.0, 1.1], focus=[0.6, 0.4])),
 ("There are several possible interpretations.", five(-1, ROAD)),
 ("The first theory is a second incursion.", five(0, "B56")),
 ("Some interpreters believe that additional", img("B56", zoom=[1.0, 1.08], focus=[0.5, 0.4], tag=("Theory 1 · a second incursion", I))),
 ("This would provide one possible explanation", img("B18", zoom=[1.25, 1.32], focus=[0.75, 0.4])),
 ("However, there is a difficulty.", img("B56", zoom=[1.3, 1.36], focus=[0.6, 0.35], tag=("Scripture does not describe a second descent", S))),
 ("The second theory is a surviving bloodline.", five(1, "B11")),
 ("Another interpretation proposes", img("B11", zoom=[1.2, 1.28], focus=[0.5, 0.45], tag=("Theory 2 · a surviving bloodline", I))),
 ("Some interpreters believe that one of these women", img("B12", zoom=[1.08, 1.0], focus=[0.5, 0.5], tag=("Speculation", I))),
 ("We cannot turn the absence", card(look="question", lines=["We cannot turn the absence of information into proof of an event."], bg=IMG["B12"])),
 ("The third theory is a geographically limited", five(2, "B57")),
 ("Some theologians understand the Flood", img("B57", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5], tag=("Theory 3 · a regional Flood", I))),
 ("The Hebrew word erets", word(word="אֶרֶץ", translit="ʾereṣ (erets)", num="H776", meaning="earth · land · country · territory", lines=["The meaning depends on the context"], bg="B57")),
 ("Under a geographically limited interpretation", img("B13", zoom=[1.2, 1.28], focus=[0.4, 0.5])),
 ("However, Genesis uses comprehensive language", kv("Genesis 7:23", "Genesis 7:23", bg="B13", highlight="every living substance was destroyed")),
 ("Modern geological evidence", img("B57", zoom=[1.25, 1.32], focus=[0.75, 0.45], tag=("Modern scholarship", I))),
 ("The fourth theory is that the name Nephilim", five(3, "B58")),
 ("Consider the report of the spies in Numbers.", img("B19", zoom=[1.2, 1.28], focus=[0.5, 0.75])),
 ("Is it possible that they invoked", img("B58", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("Theory 4 · a descriptive name", I))),
 ("The difficulty with this interpretation", kv("Numbers 13:33", "Numbers 13:33", bg="B18", highlight="the sons of Anak, [which come] of the giants")),
 ("The fifth theory concerns different", five(4, "B59")),
 ("Perhaps not every giant mentioned", img("B59", zoom=[1.0, 1.08], pan=[0.3, 0.6], focus=[0.5, 0.5], tag=("Theory 5 · different tall populations", I))),
 ("As we have discovered, several different Hebrew", card(look="names", label="HEBREW TERMS TRANSLATED “GIANTS” (KJV)", items=[
     ["Anakim", "The Anakim."], ["Rephaim", "The Rephaim."], ["Nephilim", "The Nephilim."]], bg=IMG["B59"])),
 ("Although the biblical accounts establish certain relationships", img("B59", zoom=[1.25, 1.32], focus=[0.75, 0.5])),
 ("But this interpretation still leaves us", img("B18", zoom=[1.0, 1.08], focus=[0.5, 0.4], tag=("Numbers 13:33 · Nephilim", S))),
 ("Which of these explanations is correct?", five(5, ROAD)),
 ("And sometimes, in the investigation", ("presenter", dict(side="right"))),
 # ---------- 12 Angels in Chains (section 13) ----------
 ("Before concluding our investigation, we must consider", img("A52", zoom=[1.0, 1.08], pan=[0.6, 0.4], focus=[0.5, 0.5])),
 ("Second Peter, chapter two, verses four", kv("2 Peter 2:4–5", "2 Peter 2:4", "2 Peter 2:5", bg="A54")),
 ("Notice the sequence.", card(look="compare", cols=[
     dict(head="2 Peter 2:4", label="SCRIPTURE", lines=["the angels that sinned"], at="Peter refers to the angels", kind=S),
     dict(head="2 Peter 2:5", label="SCRIPTURE", lines=["Noah and the old world"], at="Then he refers to Noah", kind=S)], arrow=True, bg=IMG["A54"])),
 ("There is also a particularly interesting Greek word", ("note", dict(side="right", word="ταρταρόω", translit="tartaroō", num="G5020", meaning="to cast into Tartarus",
     lines=["KJV: “cast them down to hell” · 2 Peter 2:4", "Its only New Testament occurrence"]))),
 ("The imagery is that of imprisonment", img("A53", zoom=[1.0, 1.1], focus=[0.5, 0.65])),
 ("Now consider Jude, verse six.", kv("Jude 6", "Jude 1:6", bg="B61", highlight="left their own habitation")),
 ("Once again, we encounter heavenly beings", img("A52", zoom=[1.2, 1.28], focus=[0.8, 0.35])),
 ("These passages have frequently", img("B61", zoom=[1.0, 1.1], pan=[0.5, 0.5], focus=[0.5, 0.3])),
 ("If these rebellious angels were imprisoned", img("B65", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Are fallen angels and demons", card(look="questions", items=[
     ["Are fallen angels and demons the same beings?", "Are fallen angels and demons"],
     ["Or did ancient writers understand them as distinct?", "Or could the ancient writers"]], bg=IMG["B65"])),
 # ---------- Closing (section 14) ----------
 ("Throughout this investigation, we have followed", img("B01", zoom=[1.0, 1.06], focus=[0.5, 0.5])),
 ("to the fortified cities", img("B17", zoom=[1.0, 1.06], focus=[0.5, 0.4])),
 ("We have examined the Anakim", img("B02", zoom=[1.1, 1.16], focus=[0.5, 0.45])),
 ("King Og of Bashan, Goliath", img("B26", zoom=[1.0, 1.06], focus=[0.5, 0.45])),
 ("Goliath, and the other giants", img("B31", zoom=[1.0, 1.06], focus=[0.6, 0.4])),
 ("We have also discovered", img("A37", zoom=[1.0, 1.06], focus=[0.5, 0.5])),
 ("Yet one mystery remains.", img("B63", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("1 Enoch 15 · Enochic tradition", N))),
 ("The text describes their spirits", card(look="quote", label=E, title="1 Enoch 15:8", lines=[
     "“… the giants, who are produced from the spirits and flesh, shall be called evil spirits upon the earth, and on the earth shall be their dwelling.”"],
     foot=["Enochic tradition — not Scripture", "Think about the implications"], bg=IMG["B63"])),
 ("The Watchers were condemned", img("A50", zoom=[1.4, 1.45], focus=[1.0, 0.5])),
 ("Their offspring were condemned", img("A49", zoom=[1.0, 1.08], focus=[0.7, 0.4])),
 ("But according to Enoch, the spirits", img("B62", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("According to 1 Enoch", N))),
 ("Could this ancient tradition help us", img("B61", zoom=[1.25, 1.32], focus=[0.5, 0.2])),
 ("Why do unclean spirits seek habitation?", img("B62", zoom=[1.25, 1.32], focus=[0.7, 0.55], tag=("Matthew 12:43–45 · Luke 11:24–26", S))),
 ("And what are we to make of the extraordinary", img("B64", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("Mark 5 · Luke 8", S))),
 ("Were the fallen angels and the evil spirits", img("B65", zoom=[1.2, 1.28], focus=[0.5, 0.45])),
 ("That will be the subject of our next investigation.", ("closing", dict(reveal=["The Darker Side of Enoch."]))),
 ("Until then, continue to study.", ("presenter", dict(side="right", final=True))),
]

shots = []
prev = 0.0
for k, (anchor, (kind, par)) in enumerate(B):
    t, ch = find(anchor, prev)
    prev = t + 0.01
    par = dict(par)
    rv = par.pop("reveal", None)
    if rv: par["reveal"] = [x if isinstance(x, (int, float)) else round(find(x, t - 1)[0] - t, 2) for x in rv]
    if "items" in par: par["items"] = [[a, b if isinstance(b, (int, float)) else round(find(b, t - 1)[0] - t, 2)] for a, b in par["items"]]
    if "cols" in par: par["cols"] = [dict(c, at=round(find(c["at"], t - 1)[0] - t, 2)) for c in par["cols"]]
    if "foot" in par: par["foot"] = [par["foot"][0], round(find(par["foot"][1], t - 1)[0] - t, 2)]
    s = dict(i=k, kind=kind, ch=ch, start=round(t, 3), **par)
    if "tag" in s: s["tag"], s["tagKind"] = s["tag"]
    shots.append(s)

seen = set()
for s in shots:
    if s["ch"] in CHAP and s["ch"] not in seen:
        seen.add(s["ch"]); s["chapter"], s["chapterTitle"] = CHAP[s["ch"]]

OPENING = shots[0]["start"]   # the signature hands over exactly on "The Rephaim."
voice_end = OFF["total"]
for a, b in zip(shots, shots[1:]):
    a["end"] = b["start"]
    assert a["end"] > a["start"], (a, b)
shots[-1]["end"] = round(voice_end + 0.8, 3)
END_CARDS = 18.0
total = round(shots[-1]["end"] + END_CARDS, 3)
shots.append(dict(i=len(shots), kind="endcards", ch=14, start=shots[-1]["end"], end=total))

openNames = [[round(find("The Anakim.")[0], 2), "THE ANAKIM"]]
json.dump(dict(fps=FPS, opening=OPENING, openNames=openNames, total=total, voiceEnd=voice_end, shots=shots),
          open("../../../src/ep003-shots.json", "w"), ensure_ascii=False, indent=1)
lens = [s["end"] - s["start"] for s in shots]
print(len(shots), "shots; total", round(total, 1), "s =", f"{int(total // 60)}:{total % 60:04.1f}; avg", round(sum(lens) / len(lens), 1), "s; B60 used:", ROAD == "B60")
for s, L in zip(shots, lens):
    if L > 20 or L < 2.2: print(f"  {s['i']:3} {s['kind']:9} {s['start']:7.1f} {L:5.1f}s {s.get('src', s.get('look', s.get('ref', '')))}")
from collections import Counter
print("image uses >2:", {k: v for k, v in Counter(s["src"] for s in shots if s["kind"] == "img").items() if v > 2})
