"""Episode 004 — The Darker Side of Enoch, Part Three: Demons — Where Did They Come From? — shot plan.
Translates the approved storyboard (Storyboards/storyboard-and-asset-plan.md) into timed shots.
Every beat starts on a phrase of the recorded narration (times from script-words.json, built by timing.py);
anchors are searched in order, so a repeated phrase always means the next occurrence.
Writes ../../../src/ep004-shots.json for src/DemonsEnoch.tsx.
NO reused scene images from Part One/Two: every image is a new Part Three image (public/ep004/img). An image returns
only as a clearly different crop or as the blurred background of a card. Banners at the left edge of D09/D13/D17 are
framed out (focus right, zoom ≥ 1.12).
Kinds: img, kjv (Scripture card; [brackets] = KJV italics), greek (Greek word card), card (looks: list, interp, questions,
question, quote, compare, section), words, title, presenter, library, closing, endcards."""
import json, re, os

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

IMG = {f.split("-")[0]: f"ep004/img/{f[:-4]}" for f in os.listdir("../../../public/ep004/img") if f.endswith(".png") and "-v1-" not in f}

# chapter labels (section 0 = introduction, 6 = the like/subscribe moment, 12 = closing)
CHAP = {1: ("Chapter One", "The Angels Who Left Their Heavenly Estate"), 2: ("Chapter Two", "The Imprisoned Angels"),
        3: ("Chapter Three", "The Death of the Giants"), 4: ("Chapter Four", "Enoch Fifteen — The Origin of Evil Spirits"),
        5: ("Chapter Five", "Why Would These Spirits Remain on Earth?"), 7: ("Chapter Six", "The Restless Spirit"),
        8: ("Chapter Seven", "The Demons Who Entered the Swine"), 9: ("Chapter Eight", "Their Appointed Time"),
        10: ("Chapter Nine", "Fallen Angels and Demons"), 11: ("Chapter Ten", "Are All Evil Spirits Demons?"),
        12: ("Closing", "The Question That Remains")}

E = "1 ENOCH · TR. R. H. CHARLES (1917)"
ART = "Artistic interpretation"
def img(code, **k): return ("img", dict(src=IMG[code], **k))
def card(**k):
    if "bg" in k: k["bg"] = IMG[k["bg"]]
    return ("card", k)
def kv(ref, *refs, bg, **k): return ("kjv", dict(ref=ref, verses=kjv(*refs), bg=IMG[bg], **k))
def quote(title, text, bg, foot=None):
    k = dict(look="quote", label=E, title=title, lines=[text], bg=bg)
    if foot: k["foot"] = foot
    return card(**k)
S, N, I = "scripture", "enoch", "interp"

B = [
 # ---------- Introduction (section 0) — narration starts 4 s into the signature opening ----------
 ("around every corner.", img("D05", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("But I do believe they exist.", img("D01", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("Throughout the decades of my studies,", ("library", dict(zoom=[1.08, 1.16], focus=[0.5, 0.7]))),
 ("Were demons the fallen angels?", card(look="questions", items=[
     ["Were demons the fallen angels?", "Were demons the fallen angels?"], ["Or were the fallen angels demons?", "Or were the fallen angels demons?"],
     ["One and the same — or two different entities?", "Are they one and the same"]], bg="D02")),
 ("And if they are different, where did demons originate?", img("D02", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("Or did they become something entirely different", img("D04", zoom=[1.0, 1.1], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("And the more I studied the Book of Enoch,", img("D03", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("1 Enoch", N))),
 ("Today, I want to take you along", ("presenter", dict(side="right", warm=True))),
 ("I am simply asking you to consider", ("library", dict(zoom=[1.0, 1.08], focus=[0.5, 0.65], warm=True))),
 ("Welcome to Part Three", ("title", dict(bg=IMG["DP5"]))),
 # ---------- 1 The Angels Who Left Their Heavenly Estate ----------
 ("As we discussed in our previous studies,", img("D07", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=("1 Enoch · the Watchers", N))),
 ("took wives from among the daughters", img("D08", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Their actions violated the boundaries", card(look="compare", arrow=True, cols=[
     dict(head="The heavenly realm", label="1 ENOCH", lines=["the Watchers"], at="Their actions violated", kind=N),
     dict(head="The earthly realm", label="1 ENOCH", lines=["the daughters of men"], at="the heavenly and earthly realms", kind=N)],
     foot=["A boundary crossed", "the heavenly and earthly realms"], bg="D08")),
 ("But Enoch is not the only ancient writing", img("D10", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("In the New Testament, we find something", kv("Jude 1:6", "Jude 1:6", bg="D11", highlight="left their own habitation")),
 ("Now, when I read this scripture,", card(look="list", label="SCRIPTURE · JUDE 1:6", title="Three things", items=[
     ["a first estate", "They had a first estate."], ["they left their own habitation", "They left their own habitation."],
     ["chains under darkness", "And they were subsequently placed"]], bg="D10")),
 ("This suggests that these angels had an appointed", img("D06", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 ("But what interested me even more", img("D11", zoom=[1.0, 1.1], focus=[0.5, 0.5], tag=("Jude 1:6", S))),
 ("So I began asking myself another question.", img("D12", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("Were they other fallen angels?", card(look="questions", items=[
     ["Other fallen angels?", "Were they other fallen angels?"], ["Or something else entirely?", "Or were they something else"]], bg="D12")),
 # ---------- 2 The Imprisoned Angels ----------
 ("I then turned to the Second Epistle", kv("2 Peter 2:4", "2 Peter 2:4", bg="D13", highlight="cast [them] down to hell")),
 ("Once again, we encounter angels who sinned.", img("D13", zoom=[1.14, 1.2], focus=[0.7, 0.5])),
 ("Interestingly, the Greek word used", ("greek", dict(word="ταρταρόω", translit="tartaroō", num="G5020", meaning="to cast down to Tartarus",
     lines=["2 Peter 2:4 · KJV “cast them down to hell”", "Its only occurrence in the New Testament"], bg=IMG["D13"]))),
 ("In ancient Greek tradition, Tartarus", img("D14", zoom=[1.0, 1.1], focus=[0.5, 0.55], tag=("Ancient Greek tradition — not Scripture", I))),
 ("Now, I am not suggesting that the Greek", card(look="interp", label="TARTARUS · TERMINOLOGY", title="Greek tradition and the biblical account", items=[
     ["not necessarily identical", "Now, I am not suggesting"], ["but the choice of word is interesting", "But I do find the choice"]], bg="D14")),
 ("Both Jude and Peter describe sinful angels", img("D11", zoom=[1.26, 1.32], focus=[0.5, 0.6], tag=("Jude 1:6 · 2 Peter 2:4", S))),
 ("Because when we examine the accounts", img("D15", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("We find them interacting with human beings.", card(look="list", label="SCRIPTURE · THE GOSPELS", title="Evil spirits in the ministry of Jesus", items=[
     ["interacting with human beings", "We find them interacting"], ["speaking", "We find them speaking."],
     ["possessing individuals", "We find them possessing"], ["commanded to depart", "And we find them being commanded"]], bg="D15")),
 ("So how do we reconcile these accounts?", img("D16", zoom=[1.0, 1.1], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("Could the Book of Enoch provide us", img("D03", zoom=[1.22, 1.3], focus=[0.6, 0.45], tag=("1 Enoch", N))),
 # ---------- 3 The Death of the Giants ----------
 ("In the Book of Enoch, the offspring", img("D17", zoom=[1.14, 1.2], focus=[0.72, 0.45], tag=("According to 1 Enoch", N))),
 ("They were the product of a union", img("D09", zoom=[1.14, 1.2], focus=[0.72, 0.45])),
 ("According to Enoch, their existence brought", img("D24", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Their destruction became part of the judgment", img("D18", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 ("But here is where I began to ask", img("D19", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("What happened to the giants when they died?", img("D20", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("We understand what happens to the physical", img("D22", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Their origins were different.", card(look="compare", cols=[
     dict(head="Heavenly beings", label="ACCORDING TO 1 ENOCH", lines=["spiritual and heavenly"], at="They were the offspring of beings", kind=N),
     dict(head="Earthly women", label="ACCORDING TO 1 ENOCH", lines=["physical and earthly"], at="and women who were physical", kind=N)], bg="D22")),
 ("So what happened to the spiritual portion", img("D21", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=(ART, I))),
 ("Did it cease to exist?", card(look="questions", items=[
     ["Did it cease to exist?", "Did it cease to exist?"], ["Did it return to the heavenly realm?", "Did it return"], ["Or did it remain here?", "Or did it remain here?"]], bg="D21")),
 ("This question brings us to what", img("D25", zoom=[1.0, 1.1], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 # ---------- 4 Enoch Fifteen — The Origin of Evil Spirits ----------
 ("In this chapter, Enoch is given a message", img("D28", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("1 Enoch 15", N))),
 ("In chapter fifteen, verse eight, we read:", quote("1 Enoch 15:8", "“And now, the giants, who are produced from the spirits and flesh, shall be called evil spirits upon the earth, and on the earth shall be their dwelling.”", "D26")),
 ("I want you to stop and consider", img("D26", zoom=[1.0, 1.1], focus=[0.5, 0.45], tag=(ART + " · an evil spirit", I))),
 ("Then, in verse nine, we read:", quote("1 Enoch 15:9", "“Evil spirits have proceeded from their bodies; because they are born from men and from the holy Watchers is their beginning and primal origin; they shall be evil spirits on earth, and evil spirits shall they be called.”", "D30")),
 ("Now, when I first began examining", img("D29", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("There is a distinction being made", img("D27", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("The Watchers were the fathers.", card(look="compare", arrow=True, cols=[
     dict(head="The Watchers", label="1 ENOCH 15", lines=["the fathers"], at="The Watchers were the fathers.", kind=N),
     dict(head="The giants", label="1 ENOCH 15", lines=["their offspring"], at="The giants were their offspring.", kind=N),
     dict(head="Evil spirits", label="1 ENOCH 15", lines=["proceeded from", "the giants' bodies"], at="And the evil spirits described", kind=N)], bg="D27")),
 ("If we follow the account presented in Enoch, we are potentially", card(look="list", label="ACCORDING TO 1 ENOCH", title="Different origins", items=[
     ["Fallen angels — the heavenly realm", "The fallen angels originated"], ["Giants — heavenly beings and earthly women", "The giants originated"],
     ["Evil spirits — from the bodies of the giants", "And the evil spirits proceeded"]], bg="D30")),
 ("Could this be the distinction", img("D30", zoom=[1.0, 1.1], focus=[0.5, 0.5], tag=(ART, I))),
 ("Could this explain why certain angels", img("D31", zoom=[1.0, 1.08], focus=[0.45, 0.5], tag=("1 Enoch 10 · Azazel bound", N))),
 # ---------- 5 Why Would These Spirits Remain on Earth? ----------
 ("As I continued reading, I discovered", img("D32", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("In chapter fifteen, verse ten,", quote("1 Enoch 15:10", "“[As for the spirits of heaven, in heaven shall be their dwelling, but as for the spirits of the earth which were born upon the earth, on the earth shall be their dwelling.]”", "D33",
     foot=["Brackets as printed by Charles", "As for the spirits"])),
 ("This raises another question.", img("D33", zoom=[1.0, 1.1], focus=[0.5, 0.4], tag=(ART, I))),
 ("Now, I want to be very careful here.", card(look="question", lines=["Not every spirit associated with the Earth is necessarily demonic."], bg="D37")),
 ("We must not take one passage", img("D37", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("It presents the possibility of a spiritual", img("D34", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("What would such an entity desire?", card(look="question", lines=["What would such an entity desire?"], bg="D34")),
 ("But as I continued reading into verse eleven,", quote("1 Enoch 15:11 · excerpt", "“… they take no food, but nevertheless hunger and thirst …”", "D35",
     foot=["Excerpt · translations vary", "These spirits are described"])),
 ("Now, why would a spiritual being", img("D35", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("Were these remnants of a physical existence", img("D36", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("And if so, could this provide us", img("D38", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 # ---------- 6 A Moment Before We Continue ----------
 ("Before we continue into the next portion", ("presenter", dict(side="right", promo="subscribe", warm=True))),
 ("I also encourage you to share your thoughts", ("presenter", dict(side="right", promo="comments", warm=True, stay=True))),
 ("Have you ever considered that fallen angels", ("presenter", dict(side="right", promo="question", warm=True, stay=True))),
 ("One of the things I enjoy most", ("library", dict(zoom=[1.0, 1.1], focus=[0.5, 0.65], warm=True))),
 ("Now, I want to take our study into the New Testament,", card(look="section", label="SCRIPTURE", title="The New Testament", lines=["Matthew · Mark · Luke"], bg="D50")),
 # ---------- 7 The Restless Spirit ----------
 ("In the Gospel of Matthew, chapter twelve,", kv("Matthew 12:43", "Matthew 12:43", bg="D39", highlight="seeking rest, and findeth none")),
 ("Verse forty-four continues:", kv("Matthew 12:44", "Matthew 12:44", bg="D40", highlight="my house")),
 ("And verse forty-five:", kv("Matthew 12:45", "Matthew 12:45", bg="D42")),
 ("Now, there are several things about this passage", img("D39", zoom=[1.0, 1.1], focus=[0.5, 0.5], tag=(ART, I))),
 ("Its house. What an interesting", img("D40", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Matthew 12:44 · “my house”", S))),
 ("Why would a spiritual entity refer", img("D41", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("When I considered this passage alongside", img("D43", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Could an entity that had once possessed", img("D42", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5], tag=(ART, I))),
 ("Now, scripture does not explicitly tell us", card(look="question", lines=["Scripture does not explicitly state this motive."],
     foot=["A question arising from Lady Zelda's study", "That is a question arising"], bg="D41")),
 ("But when we consider Enoch's description", img("D41", zoom=[1.26, 1.32], focus=[0.62, 0.42])),
 # ---------- 8 The Demons Who Entered the Swine ----------
 ("This brings me to another passage", img("D44", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("The account of the man possessed", img("D45", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Mark 5", S))),
 ("When Jesus asks the entity its name,", kv("Mark 5:9", "Mark 5:9", bg="D45", highlight="My name [is] Legion: for we are many")),
 ("But what I want to concentrate upon today", img("D46", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("In Mark chapter five, verse ten,", kv("Mark 5:10", "Mark 5:10", bg="D44", highlight="out of the country")),
 ("Then, in verse twelve:", kv("Mark 5:12", "Mark 5:12", bg="D46", highlight="Send us into the swine")),
 ("Why did they request this?", img("D47", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("When I returned to this passage after studying", img("D45", zoom=[1.26, 1.32], focus=[0.3, 0.6])),
 ("They did not simply depart from the man", img("D46", zoom=[1.26, 1.32], focus=[0.3, 0.6])),
 ("And in the Gospel of Luke, chapter eight,", kv("Luke 8:31", "Luke 8:31", bg="D48", highlight="into the deep")),
 ("The Greek term translated here as the deep", ("greek", dict(word="ἄβυσσος", translit="abyssos", num="G12", meaning="bottomless; the abyss",
     lines=["Luke 8:31 · KJV “the deep”"], bg=IMG["D48"]))),
 ("They did not wish to be sent there.", img("D48", zoom=[1.0, 1.1], focus=[0.5, 0.55])),
 ("Could they have understood something", img("D49", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Again, the Gospel accounts do not identify", card(look="question", lines=["The Gospels do not identify these demons as the spirits of the giants."], bg="D49")),
 ("But the parallels certainly give us", img("D51", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 # ---------- 9 Their Appointed Time ----------
 ("There is another detail within the Gospel", img("D52", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("In chapter eight, verse twenty-nine,", kv("Matthew 8:29", "Matthew 8:29", bg="D52", highlight="before the time")),
 ("Before the time. Those three", ("words", dict(words=["Before the time"], bg=IMG["D54"]))),
 ("They appeared to recognize Jesus.", img("D52", zoom=[1.26, 1.32], focus=[0.25, 0.35])),
 ("So I returned once again to the Book of Enoch.", img("D53", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("In chapter sixteen, verse one,", quote("1 Enoch 16:1 · excerpt", "“… from the souls of whose flesh the spirits, having gone forth, shall destroy without incurring judgement—thus shall they destroy until the day of the consummation, the great judgement …”", "D53")),
 ("Once again, we encounter the idea", img("D53", zoom=[1.24, 1.3], focus=[0.6, 0.45])),
 ("I cannot help but find the comparison", card(look="compare", cols=[
     dict(head="1 Enoch 16:1", label="1 ENOCH · CHARLES (1917)", lines=["spirits remain on the earth", "until the judgment"], at="In Enoch, we have spirits", kind=N),
     dict(head="Matthew 8:29", label="SCRIPTURE · KJV", lines=["“art thou come hither to", "torment us before the time?”"], at="In Matthew, we have demons", kind=S)], bg="D54")),
 ("Are these writings describing related", img("D54", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("And did they understand that a time", img("D55", zoom=[1.0, 1.1], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 # ---------- 10 Fallen Angels and Demons ----------
 ("So, where has this study taken us?", ("presenter", dict(side="left"))),
 ("First, we have the Watchers.", img("D56", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("1 · The Watchers — " + ART, I))),
 ("Second, we have the giants.", img("D57", zoom=[1.0, 1.08], focus=[0.5, 0.4], tag=("2 · The giants — " + ART, I))),
 ("And third, we have the evil spirits", img("D58", zoom=[1.0, 1.08], focus=[0.5, 0.45], tag=("3 · The evil spirits — " + ART, I))),
 ("If we accept this account, then the Watchers", card(look="compare", arrow=True, cols=[
     dict(head="The Watchers", label="1 · ACCORDING TO 1 ENOCH", lines=["heavenly beings", "left their habitation"], at="If we accept this account", kind=N),
     dict(head="The giants", label="2 · ACCORDING TO 1 ENOCH", lines=["physical offspring"], at="If we accept this account", kind=N),
     dict(head="Evil spirits", label="3 · ACCORDING TO 1 ENOCH", lines=["from the bodies", "of the giants"], at="If we accept this account", kind=N)],
     foot=["Connected through their origins — not the same beings", "They would be connected"], bg="D58")),
 ("This does not mean that the fallen angels", card(look="interp", label="CAUTIONS", title="Keeping the picture honest", items=[
     ["Fallen angels were not incapable of evil", "This does not mean that the fallen"], ["“Demon” has not always been used consistently", "Nor does it mean"],
     ["Traditions understand these beings differently", "Different religious traditions"]], bg="D58")),
 ("And the Bible itself does not explicitly", img("D60", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("The Book of Enoch is an ancient Jewish", img("D59", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Illustration · a Ge'ez manuscript", N))),
 ("Although it is not included in most", card(look="section", label="1 ENOCH · CANON", title="1 Enoch", lines=[
     "Canonical scripture in the Ethiopian Orthodox Tewahedo tradition", "Not included in most biblical canons"], bg="D59")),
 ("The Epistle of Jude also contains", card(look="compare", cols=[
     dict(head="Jude 1:14–15", label="SCRIPTURE · KJV", lines=["“Behold, the Lord cometh", "with ten thousands", "of his saints …”"], at="The Epistle of Jude also", kind=S),
     dict(head="1 Enoch 1:9", label="1 ENOCH · CHARLES (1917)", lines=["“And behold! He cometh", "with ten thousands", "of ⌈His⌉ holy ones …”"], at="closely corresponds to a passage", kind=N)], bg="D60")),
 ("These connections are among the reasons", img("D60", zoom=[1.24, 1.3], focus=[0.4, 0.55])),
 ("But studying a text and accepting", ("library", dict(zoom=[1.1, 1.18], focus=[0.5, 0.7]))),
 ("For me, the importance of this study", ("presenter", dict(side="right", stay=True))),
 # ---------- 11 Are All Evil Spirits Demons? ----------
 ("And now I want to return to something", ("presenter", dict(side="left"))),
 ("Throughout my years of studying the paranormal", ("library", dict(zoom=[1.0, 1.1], focus=[0.5, 0.6]))),
 ("An unexplained noise becomes demonic.", img("D63", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("An uncomfortable feeling becomes demonic.", img("D61", zoom=[1.0, 1.06], focus=[0.5, 0.5])),
 ("An unusual dream becomes demonic.", img("D62", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 ("Something moves within a house,", img("D61", zoom=[1.28, 1.34], focus=[0.3, 0.6])),
 ("But how can we responsibly classify", card(look="questions", items=[
     ["How can we classify what we do not fully understand?", "But how can we responsibly"],
     ["Can fear tell us its origin?", "How can we determine its origin"]], bg="D61")),
 ("Fear is not evidence of demonic activity.", card(look="question", lines=["Fear is not evidence of demonic activity."], bg="D62")),
 ("I believe we must exercise discernment.", img("D64", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("We must consider ordinary explanations", card(look="question", lines=["Ordinary explanations before extraordinary ones."], bg="D64")),
 ("And even when examining something", card(look="compare", cols=[
     dict(head="Believe", label="WHAT WE …", lines=["faith and conviction"], at="what we believe", kind=I),
     dict(head="Interpret", label="WHAT WE …", lines=["how we read it"], at="what we interpret", kind=I),
     dict(head="Establish", label="WHAT WE …", lines=["what can be shown"], at="and what we can establish", kind=I)], bg="D64")),
 ("This is precisely why I find the distinction", img("D02", zoom=[1.26, 1.32], focus=[0.5, 0.45])),
 # ---------- 12 Closing — The Question That Remains ----------
 ("After all these years, have I finally", ("presenter", dict(side="right"))),
 ("Were demons the fallen angels? Were", card(look="questions", items=[
     ["Were demons the fallen angels?", "Were demons the fallen angels?"], ["Were the fallen angels demons?", "Were the fallen angels demons?"],
     ["Or entirely different entities?", "Or were they entirely"]], bg="D56")),
 ("The Book of Enoch presents an explanation", img("D26", zoom=[1.24, 1.3], focus=[0.5, 0.4], tag=("According to 1 Enoch", N))),
 ("And when we examine certain passages", img("D50", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("But I am still left with another question.", img("D65", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=(ART, I))),
 ("Did they retain any understanding", card(look="questions", items=[
     ["What became of their memories and desires?", "Did they retain"], ["Did they retain any understanding of what they had been?", "Did they retain"],
     ["Or did they become something entirely different?", "Or did their existence"]], bg="D65")),
 ("And perhaps an even more interesting question", img("D66", zoom=[1.0, 1.08], pan=[0.35, 0.6], focus=[0.5, 0.5])),
 ("I do not pretend to possess", ("presenter", dict(side="right", warm=True))),
 ("It is a better question.", card(look="question", lines=["It is a better question."], bg="D67")),
 ("Until our next study,", img("D67", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 ("And never allow fear to become", card(look="question", lines=["Never allow fear to become a substitute for understanding."], bg="D67")),
 ("I am Lady Zelda Kelly.", ("closing", dict())),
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

OPENING = shots[0]["start"]   # the signature hands over on "around every corner."
voice_end = OFF["total"]
for a, b in zip(shots, shots[1:]):
    a["end"] = b["start"]
    assert a["end"] > a["start"], (a, b)
CLOSING = 15.0                # reverse signature (≈8 s, under the last lines) + "Part Four" teaser
shots[-1]["end"] = round(max(voice_end + 0.8, shots[-1]["start"] + CLOSING), 3)
END_CARDS = 18.0
total = round(shots[-1]["end"] + END_CARDS, 3)
shots.append(dict(i=len(shots), kind="endcards", ch=12, start=shots[-1]["end"], end=total))

json.dump(dict(fps=FPS, opening=OPENING, total=total, voiceEnd=voice_end, shots=shots),
          open("../../../src/ep004-shots.json", "w"), ensure_ascii=False, indent=1)
lens = [s["end"] - s["start"] for s in shots]
print(len(shots), "shots; total", round(total, 1), "s =", f"{int(total // 60)}:{total % 60:04.1f}; avg", round(sum(lens) / len(lens), 1), "s; opening", OPENING)
for s, L in zip(shots, lens):
    if L > 20 or L < 2.2: print(f"  {s['i']:3} {s['kind']:9} {s['start']:7.1f} {L:5.1f}s {s.get('src', s.get('look', s.get('ref', '')))}")
from collections import Counter
print("image uses >1:", {k: v for k, v in Counter(s["src"] for s in shots if s["kind"] == "img").items() if v > 1})
print("unused:", sorted(set(IMG) - {s["src"].split("/")[-1].split("-")[0] for s in shots if s.get("src")} - {s["bg"].split("/")[-1].split("-")[0] for s in shots if s.get("bg")}))
