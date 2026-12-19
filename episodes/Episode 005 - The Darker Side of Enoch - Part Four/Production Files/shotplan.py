"""Part Four — The Darker Side of Enoch: The Final Judgment — shot plan.
Translates Storyboards/storyboard-and-asset-plan.md into timed shots. Every beat starts on a phrase of the recorded
narration (script-words.json, built by timing.py); anchors are searched in order, so a repeated phrase means the next one.
Writes ../../../src/ep005-shots.json for src/FinalJudgment.tsx.
NO reused or repeated images (Lady Zelda, 18 Dec): each of E01–E56 is shown once as a scene; a card may sit on a blurred
copy of the scene it follows (as in Part Three). Earlier episodes' images are not used.
Kinds: img, kjv (Scripture card; [brackets] = KJV italics), greek, card (looks: list, interp, questions, question, quote,
compare, section), words, title, presenter, library, closing, endcards."""
import json, re, os
from collections import Counter

FPS = 24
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

def kjv(*refs):
    return [[r.split(":")[1], K[r].replace("# ", "").replace("#", "").strip()] for r in refs]

IMG = {f.split("-")[0]: f"ep005/img/{f[:-4]}" for f in os.listdir("../../../public/ep005/img") if f.endswith(".png")}

# chapter labels (section 0 = opening, 5 = midpoint, 10 = closing)
CHAP = {1: ("Chapter One", "The Rebellion Remembered"), 2: ("Chapter Two", "The Prison of the Watchers"),
        3: ("Chapter Three", "The Spirits That Remained"), 4: ("Chapter Four", "Before the Appointed Time"),
        6: ("Chapter Five", "The Great Judgment"), 7: ("Chapter Six", "Why Was Enoch Preserved?"),
        8: ("Chapter Seven", "Knowledge, Fear and Discernment"), 9: ("Chapter Eight", "What Have We Learned?"),
        10: ("Closing", "The Search for Truth")}

E = "1 ENOCH · TR. R. H. CHARLES (1917)"
ART = "Artistic interpretation"
S, N, I = "scripture", "enoch", "interp"
def img(code, **k): return ("img", dict(src=IMG[code], **k))
def card(**k):
    if "bg" in k: k["bg"] = IMG[k["bg"]]
    return ("card", k)
def kv(ref, *refs, bg, **k):
    v = kjv(*refs)
    if "highlight" in k: assert any(k["highlight"] in t for _, t in v), (ref, k["highlight"])
    return ("kjv", dict(ref=ref, verses=v, bg=IMG[bg], **k))
def quote(title, text, bg, foot=None):
    k = dict(look="quote", label=E, title=title, lines=[text], bg=bg)
    if foot: k["foot"] = foot
    return card(**k)

B = [
 # ---------- Opening: The Appointed Time — narration starts 4 s into the signature opening ----------
 ("appeared in the days before the Flood.", img("E01", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("and at one of the oldest", img("E02", zoom=[1.0, 1.12], focus=[0.5, 0.5])),
 ("But one question remains.", img("E03", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("In the eighth chapter of Matthew,", img("E05", zoom=[1.0, 1.1], pan=[0.42, 0.58], focus=[0.5, 0.5], tag=("Matthew 8 · the country of the Gergesenes", S))),
 ("What have we to do with thee,", kv("Matthew 8:29", "Matthew 8:29", bg="E05", highlight="before the time")),
 ("Before the time. What time", ("words", dict(words=["Before the time"], bg=IMG["E03"]))),
 ("In this final investigation,", img("E04", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("We will look at what the Bible says,", card(look="compare", cols=[
     dict(head="What the Bible says", label="SCRIPTURE · KJV", lines=["Holy Scripture"], at="what the Bible says", kind=S),
     dict(head="What the tradition describes", label="1 ENOCH", lines=["the ancient tradition"], at="what the ancient tradition describes", kind=N)],
     foot=["Where the two meet — and where they part", "and where the two meet"], bg="E04")),
 ("This is The Darker Side of Enoch, Part Four.", ("title", dict(bg=IMG["EP5"]))),
 # ---------- 1 The Rebellion Remembered ----------
 ("The Bible's account is remarkably brief.", img("E06", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Genesis chapter six tells us", kv("Genesis 6:2", "Genesis 6:2", bg="E06", highlight="took them wives of all which they chose")),
 ("There were giants in the earth in those days; and also after that.\"", kv("Genesis 6:4", "Genesis 6:4", bg="E06", highlight="There were giants in the earth in those days; and also after that")),
 ("Scripture says no more,", card(look="question", lines=["Scripture says no more."], foot=["Interpreters have debated these verses for centuries", "and interpreters have debated"], bg="E06")),
 ("The Book of Enoch says a great deal more.", img("E07", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("1 Enoch 6–10 · the Watchers", N))),
 ("Two hundred of them descend", img("E08", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("They take wives.", img("E09", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("Their children, the giants,", img("E10", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("According to 1 Enoch", N))),
 ("We should be careful here.", card(look="compare", cols=[
     dict(head="Genesis", label="SCRIPTURE", lines=["the event"], at="Genesis gives us the event.", kind=S),
     dict(head="1 Enoch", label="ANCIENT TRADITION", lines=["an expanded narrative", "names · oaths · consequences"], at="Enoch gives us an expanded", kind=N)], bg="E10")),
 ("But both accounts agree on one point.", img("E11", zoom=[1.0, 1.1], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("The archangels bring the cry", img("E12", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("1 Enoch 9 · " + ART, I))),
 # ---------- 2 The Prison of the Watchers ----------
 ("In 1 Enoch chapter ten,", img("E13", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("1 Enoch 10 · Raphael and Azâzêl", N))),
 ("Bind Azâzêl hand and foot,", quote("1 Enoch 10:4 · excerpt", "“Bind Azâzêl hand and foot, and cast him into the darkness …”", "E13")),
 ("Michael is sent to bind", img("E15", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("fast for seventy generations", quote("1 Enoch 10:12 · excerpt", "“… fast for seventy generations in the valleys of the earth, till the day of their judgement …”", "E15")),
 ("Notice the shape of that sentence.", img("E14", zoom=[1.0, 1.1], focus=[0.5, 0.55], tag=("A confinement now · a judgment still to come", N))),
 ("The New Testament uses strikingly similar", img("E17", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Jude writes: \"And the angels", kv("Jude 1:6", "Jude 1:6", bg="E17", highlight="reserved in everlasting chains under darkness")),
 ("And Peter writes:", kv("2 Peter 2:4", "2 Peter 2:4", bg="E17", highlight="cast [them] down to hell")),
 ("The word Peter uses for hell", ("greek", dict(word="ταρταρόω", translit="tartaroō", num="G5020", meaning="to cast down to Tartarus",
     lines=["2 Peter 2:4 · KJV “cast them down to hell”", "Its only occurrence in the New Testament"], bg=IMG["E17"]))),
 ("Both apostles describe angels", img("E16", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("Jude 1:6 · 2 Peter 2:4", S))),
 ("waiting for a judgment that has not yet", img("E18", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("But we must read carefully.", card(look="list", label="SCRIPTURE · JUDE 1:6 · 2 PETER 2:4", title="Read carefully", items=[
     ["Particular angels — those who left their own habitation", "Jude and Peter speak"],
     ["Not every rebellious spirit is presently in chains", "They do not say that every"],
     ["Evil spirits are still active in the world", "Elsewhere, Scripture plainly"]], bg="E18")),
 ("So some are held.", img("E19", zoom=[1.0, 1.1], pan=[0.38, 0.62], focus=[0.5, 0.5], tag=(ART, I))),
 # ---------- 3 The Spirits That Remained ----------
 ("In Part Three, we examined", img("E20", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("In 1 Enoch chapter fifteen, God tells", quote("1 Enoch 15:8 · excerpt", "“… produced from the spirits and flesh, shall be called evil spirits upon the earth, and on the earth shall be their dwelling.”", "E20")),
 ("When the giants died, Enoch says,", img("E21", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("According to 1 Enoch · " + ART, N))),
 ("And chapter sixteen says", quote("1 Enoch 16:1 · excerpt", "“… until the day of the consummation, the great judgement in which the age shall be consummated.”", "E21")),
 ("Now consider the words of Jesus", img("E22", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("When the unclean spirit is gone out", kv("Matthew 12:43", "Matthew 12:43", bg="E22", highlight="seeking rest, and findeth none")),
 ("The spirit then returns to the house", img("E23", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Matthew 12:44 · “empty, swept, and garnished”", S))),
 ("These are restless spirits,", kv("Matthew 12:44–45", "Matthew 12:44", "Matthew 12:45", bg="E23", highlight="seven other spirits more wicked than himself")),
 ("The resemblance to the Enochic picture", img("E24", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("But I want to be precise.", card(look="question", lines=["The New Testament never identifies demons as the disembodied spirits of the Nephilim."],
     foot=["That connection comes from the ancient tradition — not from the Gospels", "That connection comes from"], bg="E24")),
 ("It is a theological interpretation", card(look="compare", cols=[
     dict(head="A theological interpretation", label="INTERPRETATION", lines=["deserves to be examined"], at="It is a theological interpretation", kind=I),
     dict(head="Not an established biblical fact", label="SCRIPTURE", lines=["not stated in the New Testament"], at="but it is not an established", kind=S)], bg="E24")),
 # ---------- 4 Before the Appointed Time ----------
 ("Let us return to the shoreline.", img("E25", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("so that no man might pass", img("E26", zoom=[1.0, 1.1], focus=[0.5, 0.5], tag=("Matthew 8:28", S))),
 ("And yet when Jesus arrives,", img("E27", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5], tag=("Symbolic · light on the shore path", I))),
 ("They recognise Him.", img("E28", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("And they ask one question:", kv("Matthew 8:28–29", "Matthew 8:28", "Matthew 8:29", bg="E28", highlight="before the time")),
 ("They do not deny that a time", card(look="list", label="SCRIPTURE · MATTHEW 8:29", title="What the spirits seem to know", items=[
     ["A time of judgment exists", "They do not deny"], ["It is appointed", "They seem to know"], ["It has not yet arrived", "Their objection is only"]], bg="E28")),
 ("Luke records the same encounter.", kv("Luke 8:31", "Luke 8:31", bg="E26", highlight="into the deep")),
 ("The word translated", ("greek", dict(word="ἄβυσσος", translit="abyssos", num="G12", meaning="bottomless; the abyss",
     lines=["Luke 8:31 · KJV “the deep”", "Revelation 9:1 · KJV “the bottomless pit”"], bg=IMG["E29"]))),
 ("So in these accounts,", img("E29", zoom=[1.0, 1.1], focus=[0.5, 0.6])),
 ("It is hard not to remember", card(look="compare", cols=[
     dict(head="1 Enoch 16:1", label="1 ENOCH · CHARLES (1917)", lines=["“until the day of the", "consummation, the great", "judgement”"], at="It is hard not to remember", kind=N),
     dict(head="Matthew 8:29", label="SCRIPTURE · KJV", lines=["“art thou come hither to", "torment us before the time?”"], at="It is hard not to remember", kind=S)], bg="E29")),
 ("Did the Gospel writers draw from Enoch?", img("E30", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 # ---------- Midpoint ----------
 ("If you have followed this investigation", ("presenter", dict(side="left", promo="thoughts", warm=True))),
 ("If you appreciate these investigations,", ("presenter", dict(side="left", promo="like", warm=True, stay=True))),
 ("subscribing to Bible, Sword and Truth,", ("presenter", dict(side="left", promo="subscribe", warm=True, stay=True))),
 ("Now, let us return to our final question.", ("library", dict(zoom=[1.0, 1.08], focus=[0.5, 0.65], warm=True))),
 # ---------- 5 The Great Judgment ----------
 ("When Scripture speaks of the final judgment,", img("E31", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("In Matthew chapter twenty-five,", kv("Matthew 25:41", "Matthew 25:41", bg="E31", highlight="prepared for the devil and his angels")),
 ("Notice the order.", card(look="list", label="SCRIPTURE · MATTHEW 25:41", title="Notice the order", items=[
     ["Prepared first for the devil and his angels", "The fire was prepared first"], ["Not prepared for mankind", "It was not prepared"]], bg="E31")),
 ("In Revelation chapter twenty,", img("E32", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("And the devil that deceived them", kv("Revelation 20:10", "Revelation 20:10", bg="E32", highlight="cast into the lake of fire and brimstone")),
 ("Then a separate scene opens.", img("E33", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("Symbolic · no figure is depicted", I))),
 ("the dead, small and great,", kv("Revelation 20:11–12", "Revelation 20:11", "Revelation 20:12", bg="E33", highlight="small and great")),
 ("This is the judgment of mankind.", img("E34", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("So the devil, the angels who sinned,", img("E35", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("are not simply gathered into one category.", card(look="list", label="SCRIPTURE", title="Each addressed in its own place", items=[
     ["The devil — Revelation 20:10", 0.3], ["The angels who sinned — Jude 1:6 · 2 Peter 2:4", 1.0],
     ["The unclean spirits — Matthew 8:29", 1.7], ["Humanity — Revelation 20:12", 2.4]], bg="E35")),
 ("And then there is Jude.", img("E36", zoom=[1.0, 1.08], focus=[0.4, 0.5], tag=("Enoch, “the seventh from Adam” · " + ART, I))),
 ("the seventh from Adam,", kv("Jude 1:14–15", "Jude 1:14", "Jude 1:15", bg="E36", highlight="with ten thousands of his saints")),
 ("Compare 1 Enoch chapter one,", card(look="compare", cols=[
     dict(head="Jude 1:14–15", label="SCRIPTURE · KJV", lines=["“Behold, the Lord cometh", "with ten thousands of his saints,", "To execute judgment upon all”"], at="Compare 1 Enoch chapter one,", kind=S),
     dict(head="1 Enoch 1:9", label="1 ENOCH · CHARLES (1917)", lines=["“And behold! He cometh", "with ten thousands of His holy ones", "To execute judgement upon all”"], at="And behold! He cometh", kind=N)], bg="E36")),
 ("The parallel is unmistakable.", card(look="question", lines=["A book of the New Testament quotes a prophecy found in the Book of Enoch."],
     foot=["And the prophecy it chose is a prophecy of judgment", "and the prophecy it chose"], bg="E36")),
 # ---------- 6 Why Was Enoch Preserved? ----------
 ("In our very first documentary,", img("E37", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("For centuries, 1 Enoch was largely", img("E42", zoom=[1.0, 1.1], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("Then, in the twentieth century,", img("E39", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Qumran · the Dead Sea Scrolls", N))),
 ("Someone had copied these writings,", img("E38", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Aramaic fragments of the Enochic books · Qumran", N))),
 ("Portions also survived in Greek.", img("E40", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Illustration · Greek fragments", I))),
 ("But the complete work was preserved", img("E41", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Illustration · a Ge'ez manuscript, Ethiopia", I))),
 ("In the Ethiopian Orthodox Tewahedo Church,", card(look="section", label="1 ENOCH · CANON", title="1 Enoch", lines=[
     "Part of the biblical canon of the Ethiopian Orthodox Tewahedo Church", "Not in the canon of most other Christian traditions"], bg="E41")),
 ("That distinction matters.", img("E43", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Historical importance is not the same", card(look="question", lines=["Historical importance is not the same as scriptural authority."], bg="E43")),
 ("You may have heard it said", card(look="interp", label="A COMMON CLAIM", title="“Deliberately suppressed”?", items=[
     ["The evidence does not support that claim", "The evidence does not support"], ["It fell out of use in some regions", "it fell out of use"],
     ["It was faithfully preserved in others", "and was faithfully preserved"]], bg="E40")),
 ("Perhaps the more remarkable story", card(look="question", lines=["Not that it disappeared, but that it endured."], bg="E39")),
 # ---------- 7 Knowledge, Fear and Discernment ----------
 ("Now I want to bring this investigation", img("E44", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("It is easy to begin seeing darkness", img("E45", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("But not every unusual experience", card(look="interp", label="DISCERNMENT", title="Knowledge should lead to discernment", items=[
     ["Not every unusual experience is supernatural", "But not every unusual"], ["Not every unexplained event is evidence of an evil presence", "Not every unexplained event"],
     ["Discernment, not obsession", "And knowledge should lead"]], bg="E45")),
 ("John writes:", kv("1 John 4:1", "1 John 4:1", bg="E44", highlight="try the spirits whether they are of God")),
 ("In context, John is warning", card(look="list", label="SCRIPTURE · 1 JOHN 4:1 · IN CONTEXT", title="Test what we hear", items=[
     ["A warning about false teaching", "In context, John"], ["Carefully and calmly", "His answer is to test"]], bg="E44")),
 ("Paul writes to Timothy:", kv("2 Timothy 1:7", "2 Timothy 1:7", bg="E46", highlight="of power, and of love, and of a sound mind")),
 ("A sound mind. Not a frightened one.", img("E46", zoom=[1.0, 1.08], focus=[0.6, 0.5])),
 ("And in Ephesians,", kv("Ephesians 6:12", "Ephesians 6:12", bg="E47", highlight="we wrestle not against flesh and blood")),
 ("But he says this while describing", img("E47", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Ephesians 6 · the armour of God", S))),
 ("The struggle is real,", img("E48", zoom=[1.0, 1.1], pan=[0.35, 0.65], focus=[0.5, 0.5])),
 # ---------- 8 What Have We Learned? ----------
 ("First, the rebellion of the Watchers.", img("E49", zoom=[1.0, 1.08], focus=[0.6, 0.45], tag=("1 · The rebellion of the Watchers", I))),
 ("Scripture tells us that the sons", card(look="compare", cols=[
     dict(head="Scripture states", label="GENESIS 6", lines=["the sons of God took wives", "of the daughters of men"], at="Scripture tells us that the sons", kind=S),
     dict(head="1 Enoch describes", label="1 ENOCH", lines=["angels who descended", "on Mount Hermon"], at="Enoch tells us they were angels", kind=N)],
     foot=["Interpretation: the identity of the sons of God remains debated", "The identity of the sons"], bg="E49")),
 ("Second, the Nephilim.", img("E50", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("2 · The Nephilim — Genesis 6:4", S))),
 ("Third, the origin of demons.", img("E51", zoom=[1.0, 1.1], pan=[0.4, 0.6], focus=[0.5, 0.5], tag=("3 · The origin of demons", I))),
 ("The New Testament describes unclean", card(look="compare", cols=[
     dict(head="1 Enoch describes", label="1 ENOCH 15", lines=["evil spirits came", "from the giants"], at=0.0, kind=N),
     dict(head="Scripture states", label="THE NEW TESTAMENT", lines=["unclean spirits —", "origin never stated"], at="The New Testament describes", kind=S)],
     foot=["That connection belongs to tradition", "That connection belongs"], bg="E51")),
 ("Fourth, judgment.", img("E52", zoom=[1.0, 1.08], focus=[0.5, 0.55], tag=("4 · Judgment", S))),
 ("Jude and Peter describe angels", card(look="list", label="SCRIPTURE", title="Where they speak most closely", items=[
     ["Jude 1:6 · 2 Peter 2:4 — angels reserved for judgment", "Jude and Peter describe"],
     ["Matthew 8:29 — spirits who knew their time was appointed", "The Gospels record"],
     ["Jude 1:14–15 — Enoch's prophecy of the Lord coming to judge", "And Jude himself quotes"]], bg="E52")),
 ("Some questions remain unanswered,", img("E53", zoom=[1.0, 1.1], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 # ---------- 10 Closing: The Search for Truth ----------
 ("We began this journey", img("E54", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Along the way, we encountered", img("E55", zoom=[1.0, 1.12], focus=[0.5, 0.6])),
 ("Some of these accounts appear directly", card(look="compare", cols=[
     dict(head="Holy Scripture", label="SCRIPTURE", lines=["appear directly within it"], at="Some of these accounts appear", kind=S),
     dict(head="Ancient tradition", label="1 ENOCH", lines=["survived for centuries"], at="Others belong to an ancient", kind=N)], bg="E55")),
 ("There are connections that deserve", ("library", dict(zoom=[1.04, 1.12], focus=[0.5, 0.68]))),
 ("But the purpose of our investigation", ("presenter", dict(side="right", warm=True))),
 ("To examine the evidence available", card(look="compare", cols=[
     dict(head="What we know", label="THE DIFFERENCE BETWEEN", lines=["the evidence"], at="what we know", kind=S),
     dict(head="What we believe", label="THE DIFFERENCE BETWEEN", lines=["faith and conviction"], at="what we believe", kind=I),
     dict(head="Yet to understand", label="THE DIFFERENCE BETWEEN", lines=["the questions that remain"], at="what we have yet to understand", kind=N)], bg="E56")),
 ("I hope this series has encouraged you", img("E56", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("And remember, never allow fear", card(look="question", lines=["Never allow fear to become a substitute for understanding."], bg="E56")),
 ("I am Lady Zelda.", ("closing", dict())),
]

shots = []
prev = 0.0
for k, (anchor, (kind, par)) in enumerate(B):
    t, ch = find(anchor, prev)
    prev = t + 0.01
    par = dict(par)
    if "items" in par: par["items"] = [[a, b if isinstance(b, (int, float)) else round(find(b, t - 1)[0] - t, 2)] for a, b in par["items"]]
    if "cols" in par: par["cols"] = [dict(c, at=c["at"] if isinstance(c["at"], (int, float)) else round(find(c["at"], t - 1)[0] - t, 2)) for c in par["cols"]]
    if "foot" in par: par["foot"] = [par["foot"][0], round(find(par["foot"][1], t - 1)[0] - t, 2)]
    s = dict(i=k, kind=kind, ch=ch, start=round(t, 3), **par)
    if "tag" in s: s["tag"], s["tagKind"] = s["tag"]
    if kind == "closing":
        s["thanksAt"] = round(find("Until our next journey,", t)[0] - t, 2)
    shots.append(s)

seen = set()
for s in shots:
    if s["ch"] in CHAP and s["ch"] not in seen:
        seen.add(s["ch"]); s["chapter"], s["chapterTitle"] = CHAP[s["ch"]]

OPENING = shots[0]["start"]
voice_end = OFF["total"]
for a, b in zip(shots, shots[1:]):
    a["end"] = b["start"]
    assert a["end"] > a["start"], (a, b)
CLOSING = 16.0                # reverse signature (≈8 s, under the last lines) + final line in the library
shots[-1]["end"] = round(max(voice_end + 1.5, shots[-1]["start"] + CLOSING), 3)
END_CARDS = 18.0
total = round(shots[-1]["end"] + END_CARDS, 3)
shots.append(dict(i=len(shots), kind="endcards", ch=10, start=shots[-1]["end"], end=total))

json.dump(dict(fps=FPS, opening=OPENING, total=total, voiceEnd=voice_end, shots=shots),
          open("../../../src/ep005-shots.json", "w"), ensure_ascii=False, indent=1)
lens = [s["end"] - s["start"] for s in shots]
print(len(shots), "shots; total", round(total, 1), "s =", f"{int(total // 60)}:{total % 60:04.1f}; avg", round(sum(lens) / len(lens), 1), "s; opening", OPENING)
for s, L in zip(shots, lens):
    if L > 18 or L < 2.5: print(f"  {s['i']:3} {s['kind']:9} {s['start']:7.1f} {L:5.1f}s {s.get('src', s.get('look', s.get('ref', '')))}")
print("image shown more than once:", {k: v for k, v in Counter(s["src"] for s in shots if s["kind"] == "img").items() if v > 1})
shown = {s["src"].split("/")[-1].split("-")[0] for s in shots if s.get("src")}
print("scene images never shown as a scene:", sorted(c for c in IMG if c.startswith("E") and not c.startswith("EP") and c not in shown))
