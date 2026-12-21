"""Christmas Special — "Was Jesus Really Born on December 25th?" — shot plan.
Translates the approved screenplay's VISUAL notes + Storyboards/storyboard-and-asset-plan.md into timed shots. Every beat starts
on a phrase of the recorded narration (script-words.json, built by timing.py); anchors are searched in order.
Writes ../../../src/ep006-shots.json for src/ChristmasSpecial.tsx.
Every scene image C02–C75 is shown once as a scene (C01 = the landscape the signature opening lands in; C04 under the title;
C11 = the plain plate under the code-built timeline). A card may sit on a blurred copy of a scene.
Scripture cards: KJV text from episodes/book-of-enoch/research/kjv-1769.json ([brackets] = translators' italics), cross-checked
against the screenplay's on-screen text (Research and References/scripture-check.json).
Code-built graphics (free): B.C./A.D. timeline, 24 courses, June–December calendar, Tishri 15, seven + eighth day, Chapter Ten summary,
DWELT AMONG US, MERRY CHRISTMAS card. Reconstructed dates are always labelled as a reconstruction / proposal."""
import json, re, os
from collections import Counter

FPS = 24
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
ROOT = "../../.."
W = json.load(open("script-words.json"))
K = json.load(open(f"{ROOT}/episodes/book-of-enoch/research/kjv-1769.json"))
OFF = json.load(open("clip-offsets.json"))
SCR = {e["ref"]: e for e in json.load(open("../Research and References/scripture-check.json"))}
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))
WN = [norm(w["w"]) for w in W]

def find(phrase, after=0.0):
    p = [norm(x) for x in phrase.split()]
    for i in range(len(W)):
        if W[i]["t0"] >= after - 0.01 and WN[i:i + len(p)] == p:
            return W[i]["t0"], W[i]["ch"]
    raise SystemExit(f"anchor not found: {phrase!r} after {after}")

IMG = {f.split("-")[0]: f"ep006/img/{f[:-4]}" for f in os.listdir(f"{ROOT}/public/ep006/img") if f.endswith(".png")}

CHAP = {1: ("Chapter One", "Understanding Historical Time"), 2: ("Chapter Two", "The Twenty-Four Courses"),
        3: ("Chapter Three", "An Angel in the Temple"), 4: ("Chapter Four", "Six Months Later"),
        5: ("Chapter Five", "Two Mothers, Two Miracles"), 6: ("Chapter Six", "The Calendar of the Bible"),
        7: ("Chapter Seven", "The Feast of Tabernacles"), 8: ("Chapter Eight", "The Eighth Day"),
        9: ("Chapter Nine", "The Shepherds in the Field"), 10: ("Chapter Ten", "Putting the Dates Together"),
        11: ("Chapter Eleven", "The Christmas Tree"), 12: ("Conclusion", "The Gift of Christmas")}

S, I = "scripture", "interp"
REC = "Reconstruction · not stated in Scripture"

def img(code, **k): return ("img", dict(src=IMG[code], **k))
def card(**k):
    if "bg" in k: k["bg"] = IMG[k["bg"]]
    return ("card", k)
def verse_text(r):
    return K[r].replace("# ", "").replace("#", "").strip()
def kv(ref, refs, bg, cut=None, **k):
    """Scripture card. ref = the on-screen reference exactly as in the screenplay; refs = the KJV verses; cut = end an excerpt here."""
    v = [[r.split(":")[1], verse_text(r)] for r in refs]
    if cut:
        assert cut in v[-1][1]; v[-1][1] = v[-1][1][:v[-1][1].index(cut) + len(cut)]
    plain = " ".join(t for _, t in v).replace("[", "").replace("]", "")
    key = ref.replace(" (excerpt)", "")
    assert plain == SCR[key]["screen"], (ref, plain, SCR[key]["screen"])     # same words as the approved screenplay
    if "highlight" in k: assert any(k["highlight"] in t.replace("[", "").replace("]", "") for _, t in v), (ref, k["highlight"])
    return ("kjv", dict(ref=ref, verses=v, bg=IMG[bg], **k))
def words(ws, bg, at=None, **k): return ("words", dict(words=ws, bg=IMG[bg], at=at or [0.0] * len(ws), **k))

B = [
 # ---------- Opening: The Christmas Question (narration starts 4 s into the signature opening; it lands in C01) ----------
 ("sing beautiful Christmas carols,", img("C03", zoom=[1.0, 1.08], pan=[0.42, 0.58], focus=[0.5, 0.5])),
 ("But have you ever stopped", img("C02", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 ("Does the Bible actually tell us", card(look="question", lines=["Does the Bible actually tell us that Jesus was born on December the twenty-fifth?"], bg="C02")),
 ("And what if that date represents", img("C05", zoom=[1.0, 1.1], focus=[0.6, 0.4])),
 ("What if Christmas Day commemorates", card(look="compare", cols=[
     dict(head="The beginning", label="A QUESTION TO EXAMINE", lines=["of His earthly life?"], at="the beginning of His earthly life,", kind=I),
     dict(head="The day He was born", label="THE TRADITION", lines=["December the twenty-fifth"], at="rather than the day He was born?", kind=S)], bg="C05")),
 ("Today, we are going to open our Bibles", img("C06", zoom=[1.14, 1.2], focus=[0.32, 0.72])),           # dome framed out (scene-qa)
 ("Our journey will take us", card(look="list", label="OUR JOURNEY", title="Following a trail through Scripture", items=[
     ["The priesthood established by King David", "from the ancient priesthood"],
     ["An angel appearing inside the Temple", "to an angel appearing"],
     ["Two women whose lives were about to change the world", "to two women"],
     ["A connection with one of God's appointed feasts", "And finally, we will discover"]], bg="C06")),
 ("So, settle in,", ("title", dict(bg=IMG["C04"], plate="C04"))),
 # ---------- 1 Understanding Historical Time ----------
 ("Before we begin, there is something", img("C07", zoom=[1.0, 1.08], focus=[0.45, 0.5])),
 ("But what does B.C. actually mean?", card(look="list", label="DATING TERMS", title="What the letters mean", items=[
     ["B.C. — Before Christ", "The letters B.C. stand"],
     ["A.D. — Anno Domini: “In the Year of Our Lord”", "The letters A.D. come"],
     ["A.D. does not mean “After Death”", "Some people mistakenly"],
     ["B.C.E. / C.E. — Before the Common Era / Common Era", "You may also encounter"]],
     foot=["The same numerical dating system", "These are alternative terms"], bg="C07")),
 ("Now, here is where things become", img("C09", zoom=[1.0, 1.08], pan=[0.42, 0.58], focus=[0.5, 0.5])),
 ("Our traditional Christian dating system", img("C08", zoom=[1.0, 1.1], focus=[0.5, 0.55], tag=("Dionysius Exiguus · around A.D. 525", I))),
 ("However, historical evidence suggests", img("C10", zoom=[1.06, 1.14], focus=[0.5, 0.62], tag=("Many historians: about 6–4 B.C.", I))),
 ("This is not a contradiction in the Bible.", card(look="compare", cols=[
     dict(head="Not a contradiction", label="IN THE BIBLE", lines=["Scripture is not in error"], at="This is not a contradiction", kind=S),
     dict(head="A discrepancy", label="IN A LATER DATING SYSTEM", lines=["developed centuries later"], at="It is a discrepancy", kind=I)], bg="C10")),
 ("Notice that the years before Christ", ("timeline", dict(plate="C11", rv=["Notice that the years before Christ", "while the years of Anno Domini", "There is no year zero"]))),
 # ---------- 2 The Twenty-Four Courses ----------
 ("In the Old Testament, we find", img("C12", zoom=[1.0, 1.08], focus=[0.4, 0.5])),
 ("The priests were divided", img("C13", zoom=[1.0, 1.1], focus=[0.55, 0.5])),
 ("This organization allowed", img("C15", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("We find the names of these divisions", img("C14", zoom=[1.0, 1.1], focus=[0.5, 0.5], tag=("1 Chronicles 24", S))),
 ("Let us look at First Chronicles,", kv("1 Chronicles 24:10", ["1 Chronicles 24:10"], bg="C14", highlight="the eighth to Abijah")),
 ("The eighth course was called Abijah.", words(["Abijah", "The eighth course"], bg="C13", at=[0.0, "Remember that name."])),
 ("Because centuries later,", ("courses", dict(rv=["The priestly divisions served"]))),
 ("Under one historical reconstruction", img("C16", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("One reconstruction: June 13–19", I))),
 ("We must understand that the Bible", card(look="compare", cols=[
     dict(head="The Bible identifies", label="SCRIPTURE", lines=["the priestly course —", "Abijah"], at="We must understand that the Bible", kind=S),
     dict(head="Dates reconstructed", label="RECONSTRUCTION", lines=["a possibility to examine,", "not certainty"], at="Those dates must be reconstructed.", kind=I)], bg="C16")),
 # ---------- 3 An Angel in the Temple ----------
 ("Luke begins his Gospel", img("C17", zoom=[1.0, 1.1], focus=[0.6, 0.4])),
 ("He wants his reader", img("C18", zoom=[1.0, 1.08], focus=[0.45, 0.45])),
 ("And then, in Luke chapter one,", kv("Luke 1:5", ["Luke 1:5"], bg="C18", highlight="of the course of Abia")),
 ("There it is.", words(["The course of Abia"], bg="C17")),
 ("Abia is the New Testament form", card(look="compare", cols=[
     dict(head="Abijah", label="1 CHRONICLES 24:10", lines=["the eighth course"], at=0.0, kind=S),
     dict(head="Abia", label="LUKE 1:5", lines=["the New Testament form"], at=0.0, kind=S)],
     foot=["The eighth division of the priesthood", "Luke has connected Zacharias"], bg="C17")),
 ("Zacharias and Elisabeth were described", img("C19", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 ("One day, while Zacharias", img("C20", zoom=[1.0, 1.08], pan=[0.42, 0.58], focus=[0.5, 0.5])),
 ("And there appeared unto him", kv("Luke 1:11", ["Luke 1:11"], bg="C21", highlight="on the right side of the altar of incense")),
 ("Imagine the astonishment of Zacharias.", img("C21", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("He had not expected to encounter", img("C22", zoom=[1.0, 1.08], focus=[0.55, 0.5])),
 ("His prayers had been heard.", img("C23", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("The angel then identified himself.", kv("Luke 1:19", ["Luke 1:19"], bg="C22", highlight="I am Gabriel, that stand in the presence of God")),
 ("Because Zacharias doubted the message,", img("C24", zoom=[1.0, 1.08], focus=[0.4, 0.45])),
 ("When Zacharias completed", img("C25", zoom=[1.0, 1.1], focus=[0.45, 0.5])),
 ("Luke records what happened next.", kv("Luke 1:23–24", ["Luke 1:23", "Luke 1:24"], bg="C26", highlight="his wife Elisabeth conceived")),
 ("Under the proposed June chronology,", img("C26", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Proposed: about June 24 · " + REC, I))),
 ("Again, this is a calculated date,", card(look="question", lines=["A calculated date, rather than one explicitly stated in Scripture."], bg="C26")),
 # ---------- 4 Six Months Later ----------
 ("Luke tells us that Elisabeth concealed", img("C27", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Beginning with the proposed date", ("months", dict(upto=5, rv=["Beginning with the proposed date", "July.", "August.", "September.", "October.", "November.", "Five months have passed."]))),
 ("And then Luke provides another", kv("Luke 1:26", ["Luke 1:26"], bg="C28", highlight="in the sixth month")),
 ("Notice that Luke says the sixth month.", img("C28", zoom=[1.0, 1.1], pan=[0.4, 0.6], focus=[0.5, 0.5])),
 ("Following the proposed June chronology,", ("months", dict(upto=6, second=True, rv=["Following the proposed June chronology,", "A date approximately six months", "And this is where December"]))),
 ("And the angel said unto her,", kv("Luke 1:30–31", ["Luke 1:30", "Luke 1:31"], bg="C29", highlight="Fear not, Mary")),
 ("Mary was understandably astonished.", img("C29", zoom=[1.0, 1.08], focus=[0.45, 0.45])),
 ("Gabriel explained that this", img("C30", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("The Holy Ghost shall come upon thee,", kv("Luke 1:35", ["Luke 1:35"], bg="C31", highlight="the power of the Highest shall overshadow thee")),
 ("The announcement fulfilled a prophecy", img("C32", zoom=[1.0, 1.08], focus=[0.4, 0.5])),
 ("Therefore the Lord himself shall give", kv("Isaiah 7:14", ["Isaiah 7:14"], bg="C32", highlight="Immanuel")),
 ("Immanuel means God with us.", words(["Immanuel", "God with us"], bg="C33", at=[0.0, "God with us."])),
 ("Not distant.", img("C33", zoom=[1.0, 1.1], focus=[0.6, 0.35])),
 ("Gabriel also told Mary", img("C31", zoom=[1.0, 1.08], focus=[0.45, 0.5])),
 ("Mary accepted the message.", img("C34", zoom=[1.0, 1.08], focus=[0.45, 0.5])),
 # ---------- 5 Two Mothers, Two Miracles ----------
 ("What happened when Mary arrived", img("C35", zoom=[1.0, 1.1], pan=[0.42, 0.58], focus=[0.5, 0.5])),
 ("And it came to pass, that, when Elisabeth", kv("Luke 1:41", ["Luke 1:41"], bg="C36", highlight="the babe leaped in her womb")),
 ("John, still within his mother's womb,", img("C36", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Elisabeth then spoke these", kv("Luke 1:43–44", ["Luke 1:43", "Luke 1:44"], bg="C37", highlight="the mother of my Lord")),
 ("Consider the significance", img("C37", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 ("Jesus had not yet been born.", img("C38", zoom=[1.0, 1.1], focus=[0.5, 0.55])),
 ("The Christian understanding of the Incarnation", img("C39", zoom=[1.0, 1.1], focus=[0.6, 0.45])),
 ("If the proposed December twenty-fifth", card(look="list", label="IF THE PROPOSED CHRONOLOGY IS CORRECT", title="December 25", items=[
     ["Christmas Day would commemorate the beginning of Christ's earthly human life", "then Christmas Day would"],
     ["The miracle of the Incarnation", "It would mark the miracle"],
     ["Even more meaningful", "I would suggest"]], bg="C39")),
 # ---------- 6 The Calendar of the Bible ----------
 ("The calendar used by the people", img("C40", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("The traditional Hebrew calendar is lunisolar.", card(look="compare", cols=[
     dict(head="Hebrew calendar", label="LUNISOLAR", lines=["months follow the moon,", "adjusted to the solar year"], at=0.0, kind=S),
     dict(head="Gregorian calendar", label="PRIMARILY SOLAR", lines=["our modern calendar"], at="Our modern Gregorian calendar,", kind=I)], bg="C40")),
 ("Because these systems measure", img("C44", zoom=[1.0, 1.08], pan=[0.42, 0.58], focus=[0.5, 0.5])),
 ("The first is Nisan.", img("C41", zoom=[1.08, 1.14], focus=[0.45, 0.62], tag=("Nisan · generally March or April · Passover", S))),   # far domes zoomed out
 ("The second is Sivan.", img("C42", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Sivan · generally May or June", S))),
 ("And the third is Tishri.", img("C43", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Tishri · generally September or October", S))),
 ("When we convert an ancient Hebrew date", ("tishri", dict(rv=["When we convert", "The Julian calendar", "Ancient Jewish calendar practices"]))),
 ("Nevertheless, one proposed chronology", img("C45", zoom=[1.0, 1.08], focus=[0.6, 0.45], tag=("One proposal: September 29 · " + REC, I))),
 # ---------- 7 The Feast of Tabernacles ----------
 ("The Feast of Tabernacles, also known", img("C46", zoom=[1.0, 1.08], pan=[0.4, 0.6], focus=[0.5, 0.5], tag=("Sukkot · the Feast of Tabernacles", S))),
 ("We find its instructions", kv("Leviticus 23:34", ["Leviticus 23:34"], bg="C46", highlight="The fifteenth day of this seventh month")),
 ("During this feast,", img("C47", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("It was also a time of rejoicing.", img("C48", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Ye shall dwell in booths", kv("Leviticus 23:42–43", ["Leviticus 23:42", "Leviticus 23:43"], bg="C48", highlight="Ye shall dwell in booths seven days")),
 ("Now, with that understanding,", img("C49", zoom=[1.0, 1.1], focus=[0.5, 0.5])),
 ("The opening chapter contains", img("C50", zoom=[1.0, 1.08], focus=[0.45, 0.45])),
 ("And the Word was made flesh,", kv("John 1:14", ["John 1:14"], bg="C50", highlight="dwelt among us")),
 ("The Greek word translated as dwelt", ("greek", dict(word="σκηνόω", translit="skēnoō", num="G4637", meaning="to dwell · to live in a tent · to pitch one's tent",
     lines=["John 1:14 · KJV “dwelt” · ἐσκήνωσεν (eskēnōsen)"], bg=IMG["C49"]))),
 ("In other words, the Word became flesh", words(["Dwelt among us"], bg="C51", gold=True)),
 ("What a beautiful connection", img("C51", zoom=[1.0, 1.1], focus=[0.5, 0.55])),
 ("But the symbolism itself", card(look="compare", cols=[
     dict(head="A theological parallel", label="INTERPRETATION", lines=["that invites us to examine", "the possibility"], at="It is a theological parallel", kind=I),
     dict(head="Not proof of the date", label="THE SYMBOLISM", lines=["does not prove", "the date"], at=0.0, kind=S)], bg="C51")),
 # ---------- 8 The Eighth Day ----------
 ("The Feast of Tabernacles lasted seven days,", ("days", dict(rv=["The Feast of Tabernacles lasted", "followed by a sacred assembly"]))),
 ("Leviticus chapter twenty-three, verse thirty-six,", kv("Leviticus 23:36 (excerpt)", ["Leviticus 23:36"], bg="C52", cut="unto you;", highlight="on the eighth day shall be an holy convocation")),
 ("Now let us compare that", img("C52", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 ("And when eight days were accomplished", kv("Luke 2:21", ["Luke 2:21"], bg="C53", highlight="when eight days were accomplished")),
 ("Jesus was circumcised on the eighth day,", img("C53", zoom=[1.0, 1.08], focus=[0.45, 0.5])),
 ("Under the proposed September twenty-ninth", card(look="interp", label="UNDER THE PROPOSED CHRONOLOGY", title="If the birth was on September 29", items=[
     ["The eighth day: October 6 (inclusive counting)", "that eighth day would correspond"],
     ["The sacred assembly after the seven days of the feast", "It would also coincide"],
     ["— if the proposed festival alignment is correct", "if the proposed festival alignment"]], bg="C53")),
 ("The number eight is sometimes", img("C54", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 ("However, we should remember", card(look="question", lines=["The connection is meaningful, but it cannot independently establish the precise date of His birth."], bg="C54")),
 # ---------- 9 The Shepherds in the Field ----------
 ("We are all familiar with the image", img("C55", zoom=[1.0, 1.08], pan=[0.42, 0.58], focus=[0.5, 0.5])),
 ("Luke chapter two, verse eight,", kv("Luke 2:8", ["Luke 2:8"], bg="C57", highlight="abiding in the field")),
 ("Notice that the shepherds", img("C57", zoom=[1.0, 1.08], focus=[0.5, 0.55])),
 ("Winter, however, generally brings", img("C56", zoom=[1.0, 1.08], focus=[0.5, 0.5], tag=("Winter in Judea · cooler, more rain", I))),
 ("This has led some researchers", card(look="compare", cols=[
     dict(head="Autumn", label="SOME RESEARCHERS", lines=["may fit the shepherds", "more comfortably"], at=0.0, kind=I),
     dict(head="Late December", label="BUT", lines=["shepherds could be outdoors", "in winter too"], at="That does not mean", kind=I)],
     foot=["Another detail worth considering", "But it is another detail"], bg="C56")),
 ("And what happened to those shepherds", img("C58", zoom=[1.08, 1.16], focus=[0.5, 0.3])),          # small distant domes zoomed out
 ("And the angel said unto them,", kv("Luke 2:10–11", ["Luke 2:10", "Luke 2:11"], bg="C58", highlight="good tidings of great joy")),
 ("Good tidings of great joy.", img("C59", zoom=[1.0, 1.08], focus=[0.5, 0.4])),
 ("Whatever the precise calendar date", img("C60", zoom=[1.0, 1.1], focus=[0.6, 0.45])),
 # ---------- 10 Putting the Dates Together ----------
 ("Let us now bring together", img("C61", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Under this particular historical reconstruction,", ("summary", dict(rv=["Under this particular historical", "Zacharias returned home,", "Approximately six months later,",
     "John the Baptist would then", "And the proposed birth", "His circumcision would follow"]))),
 ("It is a fascinating chronology.", img("C62", zoom=[1.0, 1.08], focus=[0.5, 0.55])),
 ("We know that Zacharias belonged", card(look="list", label="SCRIPTURE · WHAT WE KNOW", title="We know", items=[
     ["Zacharias belonged to the course of Abijah", 0.0], ["Gabriel appeared to him during his service", "We know that Gabriel appeared to him"],
     ["Elisabeth conceived after Zacharias returned home", "We know that Elisabeth"], ["Gabriel appeared to Mary in Elisabeth's sixth month", "We know that Gabriel appeared to Mary"],
     ["Jesus was born in Bethlehem", "We know that Jesus"], ["He was circumcised on the eighth day", "And we know that He"]], bg="C62")),
 ("The precise calendar dates, however,", card(look="interp", label="WHAT WE CALCULATE", title="The dates depend on assumptions", items=[
     ["The ancient priestly rotation", 0.0], ["The calendar conversions", "the calendar conversions"], ["The duration of the pregnancies", "and the duration"]], bg="C61")),
 ("Pregnancies do not all last", img("C63", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Consequently, we cannot declare", card(look="interp", label="CONCLUSION OF THE CALCULATION", title="September 29", items=[
     ["Not the proven birthday of Jesus Christ", 0.0], ["An interesting proposed date", "But we can recognize"], ["Rich in biblical symbolism", "and appreciate the biblical"]], bg="C63")),
 # ---------- 11 The Christmas Tree ----------
 ("Before we conclude our Christmas teaching,", img("C64", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 ("The Christmas tree.", img("C65", zoom=[1.0, 1.08], focus=[0.55, 0.45])),
 ("There is an important distinction", card(look="compare", cols=[
     dict(head="Worshipping an object", label="IDOL WORSHIP", lines=["the concern"], at=0.0, kind=I),
     dict(head="Using an object as a symbol", label="A SYMBOL", lines=["of eternal life,", "for some Christians"], at="and using an object", kind=S)], bg="C65")),
 ("In the Book of Hosea,", img("C66", zoom=[1.0, 1.08], focus=[0.35, 0.5])),
 ("Ephraim shall say,", kv("Hosea 14:8", ["Hosea 14:8"], bg="C66", highlight="I am like a green fir tree")),
 ("An evergreen retains its foliage", img("C67", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 ("Of course, this passage is not", card(look="list", label="HOSEA 14:8 · READ CAREFULLY", title="What the passage is — and is not", items=[
     ["Not a commandment to decorate a Christmas tree", 0.0], ["Not the historical origin of our traditions", "Nor does it establish"],
     ["Natural objects can carry spiritual symbolism", "But it reminds us"]], foot=["A personal decision", "Whether you choose"], bg="C66")),
 ("The most important question", img("C68", zoom=[1.0, 1.1], focus=[0.45, 0.5])),
 # ---------- 12 Conclusion: The Gift of Christmas ----------
 ("So, should we continue to celebrate", img("C69", zoom=[1.0, 1.08], focus=[0.5, 0.6])),
 ("If December the twenty-fifth was the day", card(look="list", label="EACH POSSIBILITY", title="Whatever the date", items=[
     ["If December 25 — a miraculous beginning", 0.0], ["If September 29 — the Feast of Tabernacles", "If September the twenty-ninth"],
     ["If neither — the central message remains unchanged", "And if neither"]], bg="C69")),
 ("Jesus Christ came into the world.", words(["The Word was made flesh", "And He dwelt among us"], bg="C51", at=["The Word was made flesh.", "And He dwelt among us."], gold=True)),
 ("Perhaps, this Christmas,", img("C74", zoom=[1.0, 1.1], focus=[0.5, 0.45])),
 ("Remember those who are alone.", img("C70", zoom=[1.0, 1.08], focus=[0.4, 0.5])),
 ("Remember those who may not have", img("C72", zoom=[1.0, 1.08], focus=[0.5, 0.5])),
 ("Offer kindness where there is loneliness.", img("C71", zoom=[1.0, 1.08], focus=[0.5, 0.45])),
 ("Because the greatest gift", img("C73", zoom=[1.0, 1.1], focus=[0.5, 0.55])),
 ("For God so loved the world,", kv("John 3:16", ["John 3:16"], bg="C39", highlight="For God so loved the world")),
 ("Thank you for joining me", ("presenter", dict(side="right"))),
 ("And wherever you may be,", ("closing", dict(plate="C75"))),
]

shots = []
prev = 0.0
def rel(x, t):
    return x if isinstance(x, (int, float)) else round(find(x, t - 1)[0] - t, 2)
for k, (anchor, (kind, par)) in enumerate(B):
    t, ch = find(anchor, prev)
    prev = t + 0.01
    par = dict(par)
    if "items" in par: par["items"] = [[a, rel(b, t)] for a, b in par["items"]]
    if "cols" in par: par["cols"] = [dict(c, at=rel(c["at"], t)) for c in par["cols"]]
    if "foot" in par: par["foot"] = [par["foot"][0], rel(par["foot"][1], t)]
    if "rv" in par: par["rv"] = [rel(x, t) for x in par["rv"]]
    if kind == "words": par["at"] = [rel(x, t) for x in par["at"]]
    s = dict(i=k, kind=kind, ch=ch, start=round(t, 3), **par)
    if "tag" in s: s["tag"], s["tagKind"] = s["tag"]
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
STAR = 8.0                    # MERRY CHRISTMAS star card held after the last line
SIG = 8.0                     # reverse signature back to the library
closing = shots[-1]
closing["starLen"] = round(max(voice_end - closing["start"], 0) + STAR, 3)
closing["end"] = round(closing["start"] + closing["starLen"] + SIG, 3)
END_CARDS = 14.0
total = round(closing["end"] + END_CARDS, 3)
shots.append(dict(i=len(shots), kind="endcards", ch=12, start=closing["end"], end=total))

json.dump(dict(fps=FPS, opening=OPENING, total=total, voiceEnd=voice_end, shots=shots),
          open(f"{ROOT}/src/ep006-shots.json", "w"), ensure_ascii=False, indent=1)
lens = [s["end"] - s["start"] for s in shots]
print(len(shots), "shots; total", round(total, 1), "s =", f"{int(total // 60)}:{total % 60:04.1f}; avg", round(sum(lens) / len(lens), 1), "s; opening", OPENING)
for s, L in zip(shots, lens):
    if L > 20 or L < 2.5: print(f"  {s['i']:3} {s['kind']:9} {s['start']:7.1f} {L:5.1f}s {s.get('src', s.get('look', s.get('ref', '')))}")
print("image shown more than once:", {k: v for k, v in Counter(s["src"] for s in shots if s["kind"] == "img").items() if v > 1})
shown = {s["src"].split("/")[-1].split("-")[0] for s in shots if s.get("src")} | {s["plate"] for s in shots if s.get("plate")} | {"C01"}
print("scene images never shown as a scene:", sorted(c for c in IMG if c not in shown))
print("Scripture cards:", sum(s["kind"] == "kjv" for s in shots))
