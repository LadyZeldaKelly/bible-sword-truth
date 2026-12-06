"""Episode 003 production plan generator → Storyboards/production-plan.md
Times are ESTIMATES from Lady Zelda's measured Part One pace (2.573 words/s, 1.4 s between sections, 14 s signature
opening before the first words). After recording they are replaced by the real word timings (whisperX)."""
import re, collections

N = open("../Approved Script/narration.txt").read()
WORDS = N.split()
WPS, GAP, LEAD = 2.573, 1.4, 14.0

# ---------------- chapters (anchor = first words of the section) ----------------
CH = [
    ("OPEN", "Opening", "If the Flood destroyed"),
    ("C1", "Chapter One · And Also After That", "Our investigation begins in the sixth chapter"),
    ("C2", "Chapter Two · The Watchers and the Judgment", "In the first part of our investigation"),
    ("C3", "Chapter Three · Noah and the Eight Survivors", "Before we investigate the giants who appeared"),
    ("C4", "Chapter Four · The Twelve Spies", "For that, we must travel forward in time"),
    ("C5", "Chapter Five · The Many Names of the Giants", "When reading the King James Bible, it is easy"),
    ("C6", "Chapter Six · King Og of Bashan", "And that brings us to one of the most extraordinary"),
    ("BRK", "Channel break · A note from Lady Zelda", "Before we continue our investigation, I would like"),
    ("C7", "Chapter Seven · Goliath and the Giants of Gath", "Perhaps the most famous giant"),
    ("C8", "Chapter Eight · The Book of Giants", "Our investigation now takes us away from the battlefield"),
    ("C9", "Chapter Nine · Gilgamesh", "But there is another name associated with the Book of Giants."),
    ("C10", "Chapter Ten · Two Flood Accounts", "There is another connection between the Epic"),
    ("C11", "Chapter Eleven · Five Explanations", "And it brings us back to our original question."),
    ("C12", "Chapter Twelve · Angels in Chains", "Before concluding our investigation, we must consider"),
    ("CLOSE", "Closing · The Mystery Remains", "Throughout this investigation, we have followed"),
]

def widx(anchor, after=0):
    a = anchor.split()
    for i in range(after, len(WORDS) - len(a) + 1):
        if [w.strip('"“”,.?!;:').lower() for w in WORDS[i:i + len(a)]] == [w.strip('"“”,.?!;:').lower() for w in a]:
            return i
    raise SystemExit(f"anchor not found: {anchor}")

CH_START = [widx(a) for _, _, a in CH]
def t_of(i):  # estimated seconds for word index i
    k = max(j for j, s in enumerate(CH_START) if s <= i)
    return LEAD + i / WPS + k * GAP

# ---------------- new image assets ----------------
STYLE = ("Wide 16:9 sophisticated layered paper-cut diorama illustration for an adult historical documentary: crisp cut-paper layers "
         "with visible depth and soft contact shadows, simplified 2D vector shapes, aged ivory, parchment, sandstone, charcoal, dark brown, "
         "muted antique gold and restrained burgundy, with midnight-blue and storm-grey night tones; dramatic directional light from a "
         "practical source; an ancient manuscript brought to life. Figures are simplified with minimal facial features and calm, "
         "restrained poses; no exaggerated cartoon expressions.")
END = ("Not photorealistic, not painterly, no gore, no horror. Omit all storyboard numbers, labels, titles and reference-only captions. "
       "No text, no letters, no logos, no watermark.")
NOAH = "NOAH (match the attached reference sheet): older man, white beard, olive and earth-brown working robes, leather apron."
ENOCH = "ENOCH (match the attached reference sheet): mature man, dark beard with grey, deep blue wool mantle over a cream tunic, walking staff."
WATCH = ("Watchers: human-scale (not giants), tall-standing robed beings of layered slate-grey and silver cardstock, faces in shadow, "
         "small star-pattern cut-outs in their mantles; no wings, no halos.")
GIANT = "giants appear only as distant towering dark silhouettes, never close up, never grotesque."

A = collections.OrderedDict()
def img(code, slug, subject, ref=None):
    A[code] = dict(slug=slug, subject=subject, ref=ref, cost=433 if ref else 190)

# pop-up world for the signature opening (per-episode layers, built like Part One HP1–HP5)
img("NP1", "popup-ark-mountains", "Isolated pop-up layer on a plain flat light background for cut-out: the ark resting on a range of high mountains, receding floodwater.")
img("NP2", "popup-canaan-city", "Isolated pop-up layer on a plain flat light background: a walled Canaanite hill city with towers and gates.")
img("NP3", "popup-hills-vines", "Isolated pop-up layer on a plain flat light background: terraced hills with vineyards, olive trees and cedars.")
img("NP4", "popup-people", "Isolated pop-up layer on a plain flat light background: a row of small paper figures — twelve travellers with staffs, two carrying a huge grape cluster on a pole.")
img("NP5", "landing-canaan-dusk", f"Full-screen landscape: the hill country of Canaan at dusk under storm-grey clouds, a great walled city on a hill; on the far ridge, {GIANT}")

img("B01", "ark-after-flood", f"Dawn after the Flood: the ark at rest on high mountains, waters receding into the valleys; far away on a ridge, {GIANT}")
img("B02", "anakim-hebron", f"The hills of Hebron at dusk, a fortified city of fitted stone; in its gateway {GIANT}")
img("B03", "valley-of-rephaim", f"A misty valley of terraced hills at twilight, the far slopes half-lost in the mist; {GIANT}")
img("B04", "scribe-genesis", "A scribe's desk by lamplight: an open Hebrew scroll, reed pen, ink pot, clay lamp; warm amber light, deep blue room behind (the scroll shows only abstract strokes).")
img("B05", "men-multiply", "An antediluvian river settlement in evening light: families, houses, fields and canals, people going about daily life.")
img("B06", "mighty-men-stele", "A row of carved paper-relief heroes on a temple wall at night lit by torches, warriors with spears, majestic and anonymous.")
img("B07", "after-that-crossroads", "A lone traveller on an ancient road that divides at a crossroads at dusk: one way toward a darkened flooded plain, the other toward green hills and walled cities.")
img("B08", "ethiopian-scribe", "An Ethiopian church scribe in a white shamma reading a large illuminated parchment codex in a rock-hewn stone church lit by candles (the codex shows only abstract strokes).")
img("B09", "qumran-cliffs-day", "The cliffs and caves near the Dead Sea at Qumran in harsh late-afternoon light, the sea in the distance.")
img("B10", "noah-walks", f"{NOAH} Noah walking alone on a hill path at dusk, calm and upright, looking toward the horizon.", ref="CS2 Noah")
img("B11", "eight-on-deck", f"{NOAH} The eight people of the ark standing on its deck at dawn: Noah, his wife, three sons (Shem, Ham, Japheth) and three wives, seen from behind and the side, faces not detailed.", ref="CS2 Noah")
img("B12", "four-women-lamplight", "Inside the ark by lamplight: four women seen from behind and in silhouette, weaving and tending animals; quiet, dignified.")
img("B13", "waters-cover", "A vast empty sea under a heavy grey sky, only the tops of drowned hills and a broken tree trunk breaking the surface; no bodies.")
img("B14", "moses-sends-twelve", "The Israelite camp in the wilderness of Paran: an elderly leader (seen from behind, staff raised) sending twelve travellers with staffs and packs toward distant hills.")
img("B15", "spies-overlook", "Twelve travellers crouched on a rocky ridge, looking down across a fertile valley to a walled city.")
img("B16", "eshcol-grapes", "Two men carrying an enormous cluster of grapes on a pole between them, with pomegranates and figs in baskets, the brook of Eshcol behind.")
img("B17", "walled-cities", "Massive fortified city walls and towers of a Canaanite city, seen from below at dusk, gates closed.")
img("B18", "anakim-at-gate", f"Small travellers hiding among rocks in the foreground; in the far gateway of a walled city, {GIANT}")
img("B19", "grasshopper-scale", "Low point of view in tall grass: grasshoppers in the foreground, tiny travellers on the path behind, a great city wall towering at the top of the frame.")
img("B20", "evil-report", "The assembly of Israel at the tents by evening: people in despair, heads in hands, a few men gesturing toward the hills.")
img("B21", "caleb-joshua", "Two men standing apart on a rock before the crowd, one with a hand raised, urging the people to go forward; dusk light.")
img("B22", "moab-plateau-emim", "The high plateau of Moab with herders and flocks, and the ruins of an older great stone settlement on the horizon.")
img("B23", "ammon-ruins-zamzummim", "The land of Ammon: an Ammonite settlement built among huge weathered ruins of an older people, wind and dust.")
img("B24", "dolmens-bashan", "Ancient stone dolmens on a basalt plateau at twilight, long shadows, a lonely grazing flock.")
img("B25", "bashan-plateau", "The basalt plateau of Bashan east of the Jordan: dark volcanic stone, fortified towns, high grassland and oaks.")
img("B26", "og-throne", "A king of Bashan seen in silhouette from behind on a great basalt throne in a torchlit hall; immense but dignified; no face.")
img("B27", "rabbah-ammon", "The Ammonite city of Rabbah on its hill at sunset, walls and a citadel above a stream valley.")
img("B28", "funerary-chamber", "A dim stone funerary chamber with a long basalt couch or sarcophagus, oil lamps, offerings; quiet, respectful.")
img("B29", "israel-march-bashan", "A long column of Israelite families, tents and livestock moving north through grassland toward dark basalt hills.")
img("B30", "elah-two-hills", "The Valley of Elah: two armies camped on opposite hills with a stream bed between them, morning haze.")
img("B31", "goliath-low", f"Seen low from behind the Israelite ranks: across the valley a lone armoured champion of great size with spear and shield, a shield-bearer before him; {GIANT}")
img("B32", "scribe-copies-samuel", "A scribe copying a scroll in a stone room by lamplight, a second older scroll open beside him for comparison (abstract strokes only).")
img("B33", "ishbi-benob", "A battle on a dusty plain: a weary young warrior-king on one knee, a towering armoured Philistine looming over him, a comrade rushing in with a shield; frozen moment, no blood.")
img("B34", "gob-battle", "A battle at Gob: two warriors facing each other on rocky ground, one of great stature in Philistine armour; dust and banners; no blood.")
img("B35", "elhanan-lahmi", "A warrior with a sling-spear stance facing a huge Philistine whose spear shaft is as thick as a weaver's beam; Bethlehem hills behind; no blood.")
img("B36", "man-of-stature-gath", f"Outside the gate of Gath at dusk: a man of great stature standing in silhouette, hands at his sides (hands not detailed); {GIANT}")
img("B37", "fallen-standards", "A battlefield at dusk after the fighting: abandoned Philistine standards, broken spears and shields, no bodies, smoke drifting.")
img("B38", "giants-dreams-fire", f"Night camp: towering sleeping silhouettes around a dying fire, uneasy; above them in the smoke, faint dream images of uprooted trees; {GIANT}")
img("B39", "dream-garden-uprooted", "A dream vision: a great garden of trees being cut down and uprooted, roots in the air, under a dark sky (symbolic, not violent).")
img("B40", "dream-tablet-water", "A dream vision: a large stone tablet sinking into dark water, ripples spreading, faint marks on it (no readable letters).")
img("B41", "mahaway-to-enoch", f"{ENOCH} Enoch standing at the edge of a desert at dawn as a distant towering winged-shadow figure approaches across the sky to ask him for an interpretation; mysterious, restrained.", ref="CS1 Enoch")
img("B42", "judgment-storm-giants", f"A storm gathering over a plain where {GIANT} stand motionless; the sky opening in pale light (no figure of God).")
img("B43", "uruk-walls-dawn", "The walls of ancient Uruk at dawn: mud-brick ramparts, gates, a stepped temple tower beyond, date palms and canals.")
img("B44", "gilgamesh-relief", "A paper-relief panel of a heroic Mesopotamian king with curled beard and a lion at his side, lit by torches in a palace corridor.")
img("B45", "cedar-forest-humbaba", "The Cedar Forest: towering dark cedars in mist, and a vast shadowy guardian face formed by the branches; mysterious, not monstrous.")
img("B46", "traditions-routes", "Caravans and river boats moving between Mesopotamian cities and the Levant along the Euphrates at sunset; ideas traveling with merchants.")
img("B47", "gilgamesh-mourns", "A king seated in grief by the body of his companion, covered with a cloth, in a lamplit chamber; restrained.")
img("B48", "waters-of-death", "A lone traveller crossing still dark waters in a reed boat toward a distant island at the edge of the world.")
img("B49", "utnapishtim-vessel", "A Mesopotamian builder overseeing a great square many-decked vessel being built of reeds and timber, workers carrying pitch.")
img("B50", "three-birds", "From the top of a great boat on a flood: a dove, a swallow and a raven released into a grey sky over the water.")
img("B51", "noah-raven", f"{NOAH} Noah at the ark's window releasing a raven over the floodwater.", ref="CS2 Noah")
img("B52", "dove-olive-leaf", "A dove flying back toward the ark's window at evening with an olive leaf in its beak, waters lower, hilltops showing.")
img("B53", "nineveh-library", "The library of Ashurbanipal at Nineveh (reconstruction): rooms of shelves stacked with clay tablets, scribes, lamplight.")
img("B54", "smith-1872", "A Victorian museum study room in 1872: a man in a dark frock coat leaning over a broken clay tablet with a magnifying glass, gaslight (no face detail).")
img("B55", "flood-tablet-illus", "Fallback only (if no free photo): a broken clay tablet with dense cuneiform-like wedge marks (not real text) on a dark cloth, museum light.")
img("B56", "second-descent", f"Night over post-Flood mountains: a small group of {WATCH} descending a mountainside; faint light on the clouds.")
img("B57", "regional-flood", "A vast regional flood over a flat river plain: drowned palms and mud-brick houses, distant dry hills unaffected on the horizon.")
img("B58", "storyteller-memory", "An elder telling stories to a circle of listeners around a fire, and in the smoke above, faint shapes of ancient tall figures.")
img("B59", "many-peoples", "A frieze of different ancient peoples and their lands side by side: herders of Moab, Ammonite builders, Anakim hill-dwellers in the distance, varied heights; museum-frieze feeling.")
img("B60", "which-road", "Five paths radiating from an ancient milestone at dusk into mist, each path lit by a small lamp.")
img("B61", "chains-darkness", "A deep dark gorge with heavy chains vanishing into blackness, a thin line of light far above.")
img("B62", "wandering-spirits", "A windswept desert at night where pale shadowy wisps drift between rocks and ruins; eerie but restrained, no faces.")
img("B63", "giants-fall-spirits", f"After a great judgment: fallen stone and dust on a plain where {GIANT} are fading, while pale shadow shapes rise away into the dark (restrained).")
img("B64", "gadara-tombs", "Night on the eastern shore of the Sea of Galilee: rock-cut tombs in a cliff, a herd of swine on the hillside above, a small boat at the shore; no figures in focus.")
img("B65", "two-orders", "Two separate shadowy paths: one descending into a chained abyss, one drifting out across the desert; symbolic diptych composition.")

# reused (free): Part One scenes (public/ep002/img) and brand assets
R1 = lambda c: f"REUSE {c} (Part One, new framing)"

# ---------------- beats ----------------
# (anchor, visual, camera, on-screen text, sound, accuracy note)
B = []
def b(anchor, vis, cam="", txt="", snd="", acc=""):
    B.append((anchor, vis, cam, txt, snd, acc))

# OPENING
b("If the Flood destroyed", "LIB+POP: library (darker grade) → Bible opens → pop-up NP1–NP4 rise → camera lands in NP5", "signature opening, parallax", "", "library room tone, page turn, 4 pop-up snaps, wind", "Narration begins promptly over the signature opening (as in Part One); the cold-open names cut every ~2 s")
b("The Anakim.", "B02", "slow push-in", "THE ANAKIM", "wind", "")
b("The Rephaim.", "B03", "drift right", "THE REPHAIM", "", "")
b("King Og of Bashan.", "REUSE A65 (Og's bedstead)", "push-in", "KING OG OF BASHAN", "", "")
b("Goliath of Gath.", "REUSE A66 (Gath gate)", "tilt up", "GOLIATH OF GATH", "distant thunder", "")
b("And the other giants whose", "B01", "pull-out", "", "", "")
b("In our previous documentary,", R1("A23 the oath") + " → " + R1("A34 scorched farmland"), "cross-dissolve", "", "", "")
b("In the sixth chapter of Genesis, we encounter four", "G01 Genesis 6:4 manuscript page, highlight “and also after that”", "manuscript reveal", "Genesis 6:4", "page turn", "KJV exact; gold highlight on the four words only")
b("If the offspring of the fallen angels", "B42", "slow push-in", "", "", "")
b("And could ancient manuscripts", R1("A14 Aramaic fragments"), "lateral pan", "Illustration · Dead Sea Scrolls", "", "Label as illustration")
b("Today, we continue our investigation.", "PRESENTER in library (warm candle light)", "presenter enters", "", "library", "")
b("I am Lady Zelda, and this is", "TITLE: “The Darker Side of Enoch — Part Two: The Nephilim — Before the Flood and Afterward” over NP5", "title card", "THE DARKER SIDE OF ENOCH · PART TWO", "", "Series name per Lady Zelda (6 Dec)")
# C1
b("Our investigation begins in the sixth chapter", "B04", "push-in on scroll", "", "", "")
b("Genesis, chapter six, verses one", "G02 KJV card Genesis 6:1–4 (animated manuscript page) over B05", "verse-by-verse highlight", "Genesis 6:1–4", "page turn", "KJV exact")
b("There were giants in the earth", "G02 (cont.) → B06 behind", "highlight “and also after that” in gold", "", "", "")
b("There are several important expressions", "G03 list card: sons of God · daughters of men · giants · mighty men · men of renown", "items reveal on the words", "", "", "")
b("The Hebrew word translated as giants", "G04 word card נְפִלִים Nephilim · H5303 · then נָפַל naphal · H5307 (graphic 2)", "presenter-style note card over B04", "Nephilim · Strong's H5303", "", "Present 'fallen ones' as an interpretation; origin debated")
b("The word is frequently associated with the Hebrew verb", "G04 (cont.) נָפַל naphal · H5307 — to fall", "second word slides in", "Naphal · H5307 · to fall", "", "")
b("This association has led many interpreters", "REUSE A18 (Watchers look down) + tag", "slow push-in", "Interpretation: “the fallen ones”", "", "Label interpretation")
b("However, the precise origin", "B04", "slow drift", "", "", "")
b("There is another Hebrew word in this passage.", "G05 word card גִּבּוֹר gibbor · H1368", "card", "Gibbor · H1368", "", "")
b("These words are important because", "B06", "pan", "", "", "")
b("But what about those four words?", "G01 (return) highlight “and also after that”", "zoom on the phrase", "“and also after that”", "", "")
b("Does this mean that the events", "B07", "push-in", "", "", "")
b("Genesis does not explicitly tell us", "G06 card: three readings (more than once · continued · reappeared after the Flood) — INTERPRETATIONS", "items reveal", "Interpretations — not settled by the text", "", "Label as interpretations")
b("But another passage, written much later", "REUSE A64 (spies in Canaan)", "slow push-in", "", "", "")
# C2
b("In the first part of our investigation, we examined", R1("A21 two hundred arrive"), "chapter title over image", "", "pop-up fold", "")
b("According to this ancient account", R1("A23 the oath"), "push-in", "1 Enoch 6", "", "Label Enochic tradition")
b("Their offspring were described as giants.", R1("A32 giants emerge"), "tilt up", "", "", "")
b("The seventh chapter of Enoch", R1("A33 emptied granaries") + " → " + R1("A34"), "pan", "1 Enoch 7", "", "")
b("The ninth chapter describes", R1("A46 cry to gates"), "tilt up", "1 Enoch 9", "", "")
b("In the tenth chapter, judgment", R1("A47 Raphael binds Azazel"), "push-in", "1 Enoch 10", "chains", "")
b("The earth is to be cleansed", R1("A62 storm over ark"), "pull-out", "", "rain", "")
b("Although the Book of Enoch provides", "G07 two-column card: GENESIS (Scripture) vs 1 ENOCH (Enochic literature)", "columns reveal", "", "", "Keep Scripture and Enoch visibly distinct")
b("Genesis, chapter six, verses eleven", "G08 KJV card Genesis 6:11–12 over " + R1("A40"), "highlight", "Genesis 6:11–12", "page turn", "KJV exact")
b("The biblical account emphasizes", "G07 (return) with keywords corruption · violence · judgment", "", "", "", "")
b("It is important to remember", "B04", "drift", "", "", "")
b("The Book of Enoch is preserved as Scripture", "B08", "push-in", "Ethiopian Orthodox Tewahedo tradition", "", "Label illustration")
b("Fragments of Enoch discovered", "B09 → " + R1("A14"), "pan", "Illustration · Qumran", "wind", "Not a photograph")
b("The ideas contained within these writings", R1("A13 Qumran cave night"), "push-in", "", "cave drip", "")
# C3
b("Before we investigate the giants who appeared", "B10", "chapter title, push-in", "", "pop-up fold", "Noah on-model (CS2 reference)")
b("Genesis, chapter six, verse nine.", "G09 KJV card Genesis 6:9", "highlight “perfect in his generations”", "Genesis 6:9", "page turn", "KJV exact")
b("The Hebrew word translated as perfect", "PRESENTER NOTE G10: תָּמִים tamim · H8549 · complete, sound, blameless, without blemish", "presenter rises beside note", "Tamim · H8549", "", "")
b("Some biblical interpreters believe", R1("A59 Noah prays on roof"), "push-in", "Interpretation", "", "Label interpretation")
b("It is certainly an interpretation worth", "G11 card: “An interpretation — not an explicit statement” ", "card", "", "", "No claim of a genetic bloodline")
b("The Hebrew word tamim is also used elsewhere", "G10 (return) with the two senses: moral integrity · physical soundness", "", "", "", "")
b("That is an interpretation of the passage", "B10 (tighter)", "slow pull-out", "An interpretation — not an explicit statement", "", "")
b("According to the biblical narrative, eight", "B11 + G12 graphic: the eight survivors named (graphic 3)", "names appear one by one", "Noah · his wife · Shem · Ham · Japheth · three wives", "", "Genesis 7:13; 1 Pet 3:20 'eight souls'")
b("Genesis does not provide detailed genealogies", "B12", "slow push-in", "", "", "Speculation labelled")
b("Could ancestry associated with the Nephilim", "B12 (tighter)", "", "Speculation", "", "")
b("Now consider Genesis, chapter seven", "G13 KJV card Genesis 7:23 over B13", "highlight", "Genesis 7:23", "page turn", "KJV exact")
b("The destruction described here", R1("A63 ark at rest"), "pull-out", "", "wind", "")
b("How do we explain their appearance", "B01", "push-in to the far ridge", "", "", "")
# C4
b("For that, we must travel forward in time", "B14", "chapter title, pan", "", "pop-up fold, desert wind", "")
b("Their assignment was to examine", "B15 + G14 checklist (strong or weak · few or many · fortified · fertile) — graphic 4", "items tick on the questions", "Numbers 13", "", "Num 13:18–20")
b("The men returned after forty days.", "B16", "pan along the pole", "Numbers 13:23–25", "", "")
b("But they also brought troubling news.", "B17", "tilt up", "", "", "")
b("Numbers, chapter thirteen, verse twenty-eight.", "G15 KJV card Numbers 13:28 over B17", "highlight “the children of Anak”", "Numbers 13:28", "page turn", "KJV exact")
b("These people would become", "B02", "push-in", "", "", "")
b("Numbers, chapter thirteen, verse thirty-three.", "G16 KJV card Numbers 13:33 over B18", "highlight “the giants” (Nephilim)", "Numbers 13:33", "page turn", "KJV exact")
b("There it is again.", "G17 Hebrew card: Nephilim — Genesis 6:4 ↔ Numbers 13:33 (only two verses)", "two-verse link", "Nephilim · only Genesis 6:4 and Numbers 13:33", "", "Correct: only these two verses")
b("One passage describes the ancient world", "B05", "push-in", "Before the Flood", "", "")
b("The other appears in an account set", "B17", "tilt up", "After the Flood", "", "")
b("But there is something else", "B19", "slow push-in", "", "grass wind", "")
b("Caleb encouraged the people", "B21", "push-in", "Numbers 13:30 · 14:6–9", "", "")
b("The majority, however, discouraged", "B20", "pan", "", "", "")
b("Scripture describes their account", "B20 (tighter) + tag", "", "“an evil report” · Numbers 13:32", "", "KJV wording")
b("The existence of the Anakim is supported", "B18", "", "", "", "")
b("But the language concerning grasshoppers", "B19", "pull-out", "", "", "")
b("Were they reporting an actual ancestral", "G18 question card (two questions)", "", "", "", "Question, not a claim")
# C5
b("When reading the King James Bible, it is easy", "G19 MAP: Canaan · Moab · Ammon · Bashan · Hebron (graphic 5)", "chapter title, regions reveal", "", "pop-up fold", "Schematic map, modern names for orientation")
b("First, we have the Anakim.", "B02 + G20 populations chart starts (graphic 6)", "", "Anakim · Hebron", "", "")
b("Next, we encounter the Emim.", "B22", "pan", "Emim · Moab", "", "")
b("Deuteronomy, chapter two, verses ten", "G21 KJV card Deuteronomy 2:10–11 over B22", "highlight “the Moabites call them Emims”", "Deuteronomy 2:10–11", "page turn", "KJV exact")
b("Now consider another group.", "B23", "push-in", "Zamzummim · Ammon", "wind", "")
b("Deuteronomy, chapter two, verses twenty", "G22 KJV card Deuteronomy 2:20–21 over B23", "highlight", "Deuteronomy 2:20–21", "page turn", "KJV exact")
b("Then there are the Rephaim.", "B24 + G23 word card רְפָאִים Rephaim · H7497", "", "Rephaim · H7497", "", "Two senses: ancient people / the departed dead")
b("This is another example of why", "B24", "drift", "", "", "")
b("Here's a note worth knowing.", "PRESENTER NOTE (library): G20 populations chart complete — Nephilim · Anakim · Emim · Zamzummim · Rephaim (graphic 6)", "presenter rises, note slides in", "Here's a note worth knowing.", "library", "Not one genetically identical population")
b("The Nephilim of Genesis, the Anakim of Canaan", "G20 chart (highlight: not one identical population)", "", "", "", "")
b("The Bible establishes certain associations", "PRESENTER (library), note slides out", "presenter exits", "", "", "")
b("And that brings us to one of the most extraordinary", "B25", "chapter title, wide pan", "", "pop-up fold, wind", "")
# C6
b("His name appears in the biblical accounts", "B29", "pan", "", "", "")
b("But what makes Og particularly", "B26", "push-in", "", "", "")
b("For only Og king of Bashan", "G24 KJV card Deuteronomy 3:11 over REUSE A65", "highlight “nine cubits… four cubits”", "Deuteronomy 3:11", "page turn", "KJV exact")
b("Nine cubits long.", "G25 bedstead scale diagram (graphic 7): 13 ft 6 in × 6 ft at 18-in cubit, beside a modern bed and a 6-ft man", "lines draw on", "≈ 13 ft 6 in × 6 ft (18-in cubit)", "", "Say 'conventional estimate'; cubits varied")
b("Imagine an object of that size.", "G25 (cont.)", "", "", "", "")
b("But before we conclude that Og", "B26", "slow pull-out", "The bedstead, not the man", "", "Do not imply Og was 13 ft")
b("Ancient cubit measurements also varied.", "G26 cubit card (common, royal; variable)", "", "Cubits varied", "", "")
b("Some scholars have even questioned", "B28 + tag Interpretation", "push-in", "Some scholars: a funerary object?", "", "Label scholarly view")
b("Whatever its precise purpose", "B27", "pan", "Rabbah of the Ammonites", "", "")
b("Og is also specifically associated", "B24", "", "the remnant of the Rephaim", "", "")
b("And Og would not be the last", "B26", "push-in", "", "", "")
# BREAK
b("Before we continue our investigation, I would like", "PRESENTER in library, open Bible, warm candle light; subscribe tag (subtle)", "presenter rises, tag slides in", "LIKE & SUBSCRIBE · Bible, Sword & Truth", "library (room for Lady Zelda's warm music)", "Warmer delivery")
b("Many of you requested this second installment", "LIB wide: the open Bible on the reading table by candlelight", "slow push-in", "", "library", "")
b("The purpose of this channel is not to tell you", "PRESENTER (closer framing)", "", "", "", "")
b("If you enjoy exploring biblical history", "PRESENTER + subscribe tag animates (subtle)", "", "SUBSCRIBE · Bible, Sword & Truth", "", "")
b("And if you are finding this documentary", "PRESENTER + thumbs-up tag", "", "👍", "", "")
b("I would also like to hear your thoughts", "PRESENTER + comments tag", "", "Comments below", "", "")
b("How do you believe the giants", "PRESENTER + G27 question card", "", "How do you believe the giants appeared after the Flood?", "", "")
b("Now, let us return to our investigation.", "LIB → book page turn transition", "page-turn wipe", "", "page turn", "")
# C7
b("Perhaps the most famous giant", "B30", "chapter title, wide pan", "", "pop-up fold, wind", "")
b("But many people are unaware", "REUSE A66 (Gath gate)", "push-in", "", "", "")
b("First Samuel, chapter seventeen, verse four.", "G28 KJV card 1 Samuel 17:4 over B31", "highlight “six cubits and a span”", "1 Samuel 17:4", "page turn", "KJV exact")
b("Using the conventional eighteen-inch cubit", "G29 Goliath two readings (graphic 8): 6 cubits + span ≈ 9 ft 9 in (Masoretic) / 4 cubits + span ≈ 6 ft 9 in (4QSamᵃ, Septuagint)", "bars rise", "", "", "Present both readings neutrally")
b("However, ancient manuscript evidence", "B32", "push-in", "4QSamᵃ · Septuagint", "", "Label illustration")
b("This reading is also found in important witnesses", "G29 (return) with the source tags", "", "Septuagint · Codex Vaticanus", "", "")
b("Which measurement represents", "G29 (return)", "", "Debated by scholars", "", "")
b("But Goliath was not alone.", "G30 the giants of Gath (graphic 9): Ishbi-benob · Saph/Sippai · Lahmi · the man with six fingers", "names appear in turn", "2 Samuel 21 · 1 Chronicles 20", "", "KJV spellings")
b("The first is Ishbibenob.", "B33", "push-in", "Ishbi-benob · 2 Samuel 21:16–17", "", "No blood")
b("The next individual is Saph.", "B34", "pan", "Saph (Sippai, 1 Chr 20:4) · Sibbechai", "", "")
b("Another warrior was Lahmi", "B35", "push-in", "Lahmi · Elhanan", "", "")
b("Now, here's a note worth knowing.", "PRESENTER NOTE + G31 Elhanan comparison: 2 Samuel 21:19 KJV with italics preserved, ONLY “the brother of” in gold → 1 Chronicles 20:5", "presenter rises; card transitions 2 Sam → 1 Chr", "Italicized words — supplied by the translators", "page turn", "Do not imply a copying error is established (Lady Zelda's direction)")
b("If you are following along in your King James Bible", "G31a 2 Samuel 21:19 KJV, italics preserved", "page turns to the verse", "2 Samuel 21:19", "page turn", "KJV exact; italics as printed")
b("You may notice that the words", "G31a ONLY “the brother of” glows gold", "highlight", "", "", "")
b("In traditional editions of the King James Bible", "G31a + caption", "caption slides in", "Italicized words — supplied by the translators", "", "Lady Zelda's caption, verbatim")
b("In this particular passage, the underlying Hebrew", "B35", "slow push-in", "Hebrew text: Elhanan slew Goliath", "", "")
b("The King James translators supplied", "G31b transition: 2 Samuel 21:19 → 1 Chronicles 20:5 (Lahmi the brother of Goliath)", "card turns over", "1 Chronicles 20:5", "page turn", "KJV exact")
b("Some biblical scholars believe that a copying", "B32 + tag", "push-in", "One proposed explanation · debated", "", "Never as established fact")
b("Although the precise explanation remains debated", "PRESENTER (library), note slides out", "presenter exits", "", "library", "")
b("Finally, we encounter an unnamed warrior", "B36", "slow push-in", "", "wind", "")
b("Second Samuel, chapter twenty-one, verse twenty.", "G32 KJV card 2 Samuel 21:20 over B36", "highlight “six fingers… six toes”", "2 Samuel 21:20", "page turn", "KJV exact")
b("The condition of possessing additional", "G33 polydactyly diagram (graphic 10): code-drawn paper hand with EXACTLY 6 fingers and foot with EXACTLY 6 toes", "fingers count on", "Polydactyly", "", "Drawn in code so the count is exact (image models miscount)")
b("But it is interesting that the biblical writer", "B36 (tighter)", "slow push-in", "", "", "")
b("Second Samuel concludes this account", "G34 KJV card 2 Samuel 21:22 over B37", "highlight", "2 Samuel 21:22", "page turn", "KJV exact")
b("The account demonstrates", "B37", "pull-out", "", "wind", "")
# C8
b("Our investigation now takes us away", "B09", "chapter title, tilt down to caves", "", "pop-up fold, desert wind", "")
b("Among the remarkable discoveries", "REUSE A37 (Book of Giants fragment, labelled illustration)", "push-in", "Illustration · the Book of Giants", "cave drip", "Not a photograph")
b("This is not simply another name", "G card: the Book of Giants ≠ 1 Enoch — part of the wider Enochic tradition", "", "A distinct ancient work", "", "")
b("Fragments of the composition survive", "G35 manuscript designations (graphic 11): 4Q203 · 4Q530 · 4Q531 — Aramaic", "cards slide in", "4Q203 · 4Q530 · 4Q531", "", "Correct designations")
b("Unlike the Book of Watchers", R1("A32 giants emerge"), "tilt up", "", "", "")
b("They experience disturbing dreams.", "B38", "slow push-in", "", "", "")
b("Because the surviving manuscripts", "B39 → B40", "dissolve between the two dreams", "", "", "Dreams as in the fragments; say 'fragmentary'")
b("Among the figures named", "G36 names card: Ohyah · Hahyah · Mahaway", "names appear", "Ohyah · Hahyah · Mahaway", "", "")
b("Enoch becomes associated with", "B41", "push-in", "", "", "Enoch on-model (CS1 reference)")
b("Imagine the extraordinary nature", "B42", "slow push-in", "", "distant thunder", "")
b("Their physical strength", "B38 (tighter)", "", "", "", "")
# C9
b("A name that takes our investigation", "B43", "chapter title, wide pan", "", "pop-up fold", "")
b("Gilgamesh is one of the most famous", "B44 + G37 Uruk card (graphic 12): Uruk · King List · Epic of Gilgamesh", "", "Uruk · Epic of Gilgamesh", "", "Historical existence uncertain")
b("Traditionally identified as a king of Uruk", "B43 (wide, other side)", "pan", "Possibly a ruler of the 3rd millennium BC", "", "Uncertain — say so")
b("In the Epic of Gilgamesh, he is described", "B44 (tighter)", "", "“two-thirds divine, one-third human”", "", "Standard Babylonian epic")
b("Does any of this sound familiar?", "G38 three-column card: Genesis 6:4 · 1 Enoch · Gilgamesh", "columns reveal", "", "", "Keep traditions distinct")
b("The similarities are certainly", "REUSE A36 (Uruk / Gilgamesh, labelled)", "push-in", "Mesopotamian literature", "", "")
b("What makes the connection particularly", R1("A37") + " + tag", "", "Gilgamesh named in the Qumran Book of Giants", "", "")
b("Another figure associated with the Book of Giants", "B45", "push-in", "Hobabish ≈ Humbaba?", "wind in trees", "Readings disputed")
b("Nevertheless, these connections", "B46", "pan", "", "", "")
# C10
b("There is another connection between the Epic", "B47", "chapter title", "", "pop-up fold", "")
b("He seeks out Utnapishtim", "B48", "drift", "", "water", "")
b("Utnapishtim recounts how he was warned", "B49", "pan", "Epic of Gilgamesh, Tablet XI", "", "")
b("He survives the Flood", "B50", "birds released in turn", "A dove · a swallow · a raven", "", "")
b("Now consider the eighth chapter of Genesis.", "B51", "push-in", "Genesis 8:7", "", "Noah on-model")
b("He also releases a dove", "B52", "follow the dove", "Genesis 8:8–11", "", "")
b("These accounts are not identical.", "G39 bird comparison chart (graphic 14): Utnapishtim dove → swallow → raven / Noah raven → dove → dove with olive leaf", "rows reveal", "", "", "Order per Tablet XI and Genesis 8")
b("One of the most famous surviving artifacts", "PRESENTER NOTE + K.3375 photo (Wikimedia Commons, credited) or B55 labelled illustration (graphic 13)", "presenter rises beside the tablet", "The Flood Tablet · K.3375 · British Museum", "library", "Real photo only if freely licensed")
b("Dating from the seventh century", "B53", "pan", "Nineveh · Library of Ashurbanipal (reconstruction)", "", "Label reconstruction")
b("In 1872, George Smith identified", "B54", "push-in", "George Smith · 1872", "", "Label illustration")
b("The surviving tablet is evidence", "K.3375 photo / B55 + G40 caption", "", "Evidence of a literary tradition — not geological proof", "", "")
b("Nor does it establish that Gilgamesh", "B44", "", "", "", "")
b("But it provides an extraordinary window", "B53 (wider)", "pull-out", "", "", "")
b("And it brings us back to our original question.", "B60", "chapter title", "", "pop-up fold", "")
b("We have now examined biblical passages", "Montage: G02 → B31 → REUSE A37 → B43 (one per phrase)", "hard cuts", "", "", "")
b("But how do we explain the giants who appeared", "B01", "push-in", "", "", "")
b("There are several possible interpretations.", "G41 empty frame for five explanations", "", "Five explanations", "", "")
# C11
b("The first theory is a second incursion.", "G41 five explanations (graphic 15) item 1 → B56", "list → image", "1 · A second incursion", "", "Theory; not described in Scripture")
b("This would provide one possible explanation", "B18", "", "", "", "")
b("However, there is a difficulty.", "B56 + tag", "", "Scripture does not describe a second descent", "", "")
b("The second theory is a surviving bloodline.", "G41 item 2 → B12", "", "2 · A surviving bloodline", "", "Speculation")
b("As we discussed earlier, Genesis does not provide", "B11", "", "", "", "")
b("But there is no explicit biblical statement", "B12 + tag", "", "Speculation", "", "")
b("The third theory is a geographically limited", "G41 item 3 → B57", "", "3 · A regional Flood", "", "")
b("The Hebrew word erets", "G42 word card אֶרֶץ erets · H776", "", "Erets · H776", "", "")
b("Under a geographically limited interpretation", "B57 (wider)", "pull-out", "", "", "")
b("However, Genesis uses comprehensive language", "G13 Genesis 7:23 (return)", "", "", "", "")
b("Modern geological evidence", "B57 + tag Modern scholarship", "", "Modern scholarship", "", "Labelled as modern scholarship, not Scripture")
b("The fourth theory is that the name Nephilim", "G41 item 4 → B58", "", "4 · A descriptive name", "", "")
b("Consider the report of the spies in Numbers.", "B19", "", "", "", "")
b("Is it possible that they invoked", "B58", "", "", "", "")
b("The difficulty with this interpretation", "G16 Numbers 13:33 (return) highlight “which come of the giants”", "", "", "", "")
b("The fifth theory concerns different", "G41 item 5 → B59", "", "5 · Different tall populations", "", "")
b("As we have discovered, several different Hebrew", "G20 chart (return)", "", "", "", "")
b("Although the biblical accounts establish certain relationships", "B59 (other side)", "pan", "", "", "")
b("But this interpretation still leaves us", "G16 Numbers 13:33 (return)", "", "", "", "")
b("Which of these explanations is correct?", "G41 all five + B60", "", "", "", "No conclusion declared")
b("And sometimes, in the investigation of ancient", "PRESENTER (library), calm", "", "", "library", "")
# C12
b("Before concluding our investigation, we must consider", R1("A52 abandoned habitation"), "chapter title", "", "pop-up fold", "")
b("Second Peter, chapter two, verses four", "G43 KJV card 2 Peter 2:4–5 over " + R1("A54 Noah preaches"), "highlight", "2 Peter 2:4–5", "page turn", "KJV exact")
b("Notice the sequence.", "G43 (return) arrows: angels that sinned → the old world / Noah", "", "", "", "")
b("There is also a particularly interesting Greek word", "PRESENTER NOTE G44: ταρταρόω tartaroō · G5020 (graphic 16) over " + R1("A53 Tartarus"), "", "Tartaroō · G5020 · only here in the NT", "", "Spoken 'five thousand and twenty' (Part One rule)")
b("Now consider Jude, verse six.", "G45 KJV card Jude 6 over B61", "highlight", "Jude 6", "page turn, chains", "KJV exact")
b("These passages have frequently", "B61", "slow tilt down", "", "", "")
b("If these rebellious angels were imprisoned", "B65", "push-in", "", "", "Questions only — no definitive claim (standing rule)")
# CLOSING
b("Throughout this investigation, we have followed", "B01 → B17 → B26 → B31 → " + R1("A37") + " (montage, one image per phrase)", "hard cuts on the phrases", "", "", "")
b("Yet one mystery remains.", "B63", "slow push-in", "1 Enoch 15 · Enochic tradition", "", "Enoch's account, framed as such (standing rule)")
b("The text describes their spirits", "G card: 1 Enoch 15 — Enochic tradition (label)", "", "1 Enoch 15:8–9", "", "Enochic tradition, not Scripture")
b("The Watchers were condemned to imprisonment.", R1("A50") + " → " + R1("A49") + " → B62", "one per line", "", "", "")
b("Could this ancient tradition help us", "B62", "drift", "", "wind", "")
b("And what are we to make of the extraordinary", "B64", "slow push-in", "Mark 5 · Luke 8", "sea", "Jesus is not depicted (Episode 001 rule)")
b("Were the fallen angels and the evil spirits", "B65", "", "", "", "")
b("That will be the subject of our next investigation.", "CLOSING: reverse pop-up → library → Bible closes → NEXT title card", "signature closing", "THE DARKER SIDE OF ENOCH · PART III · THE ORIGIN OF DEMONS", "pop-up folds, book close", "")
b("Until then, continue to study.", "PRESENTER in library", "presenter, warm light", "", "library", "")
b("May God bless you", "END SCREEN 18 s: brand card + two video slots + subscribe area (YouTube end-screen safe zones)", "hold", "Bible, Sword & Truth · We're here to teach the truth. · © 2026 Vale Haven Productions", "library tone", "15–20 s per brief")

# ---------------- write markdown ----------------
starts = []
pos = 0
for anchor, *_ in B:
    i = widx(anchor, pos if anchor not in ("Here's a note worth knowing.",) else pos)
    starts.append(i); pos = i
ends = starts[1:] + [len(WORDS)]
codes_used = collections.Counter()
for _, vis, *_ in B:
    for c in re.findall(r"\b(B\d\d|NP\d)\b", vis): codes_used[c] += 1

def mmss(t): return f"{int(t // 60)}:{t % 60:04.1f}"
out = []
out.append("# Episode 003 — The Darker Side of Enoch, Part Two\n## Scene-by-scene production plan (draft for Lady Zelda's approval)\n")
out.append(f"Narration: Approved Script/narration.txt — {len(WORDS):,} words, {len(N):,} characters. Estimated runtime ≈ {mmss(t_of(len(WORDS)) + 20)} including the signature opening, chapter pauses and an 18-second end screen. "
           "Times are estimates from your Part One pace and will be replaced with exact timings after recording.\n")
out.append("**Codes:** **B##** = new illustration (190 credits; ★ = 433 with a character reference sheet) · **NP#** = new pop-up layer for the opening · **G##** = code-built graphic (free) · **REUSE A##** = Part One illustration with new framing (free) · **PRESENTER / LIB** = brand assets (free).\n")
out.append("**Image prompt rule:** every prompt = STYLE + subject + END below. Character shots attach the Part One reference sheet (Noah CS2, Enoch CS1).\n")
out.append(f"- **STYLE:** {STYLE}\n- **END:** {END}\n")
cur = None
n = 0
for k, (anchor, vis, cam, txt, snd, acc) in enumerate(B):
    i = starts[k]
    chk = max(j for j, s in enumerate(CH_START) if s <= i)
    if chk != cur:
        cur = chk; code, title, _ = CH[chk]
        cs, ce = t_of(CH_START[chk]), t_of(CH_START[chk + 1]) - GAP if chk + 1 < len(CH) else t_of(len(WORDS))
        out.append(f"\n---\n## {title}  ({mmss(cs)}–{mmss(ce)})\n")
    n += 1
    excerpt = " ".join(WORDS[i:min(ends[k], i + 16)]) + (" …" if ends[k] - i > 16 else "")
    t0, t1 = t_of(i), t_of(ends[k])
    out.append(f"**{n}. {mmss(t0)}–{mmss(t1)}** ({t1 - t0:.0f} s) — “{excerpt}”")
    out.append(f"- **Visual:** {vis}")
    prompts = [c for c in re.findall(r"\b(B\d\d|NP\d)\b", vis)]
    for c in prompts:
        a = A[c]
        star = "★ " if a["ref"] else ""
        out.append(f"  - *Prompt {c}{' ★' if a['ref'] else ''}* ({a['cost']} cr{', ref ' + a['ref'] if a['ref'] else ''}): {a['subject']}")
    if cam: out.append(f"- **Camera / animation:** {cam}")
    if txt: out.append(f"- **On-screen text:** {txt}")
    if snd: out.append(f"- **Sound:** {snd}")
    if acc: out.append(f"- **Accuracy:** {acc}")
    out.append("")

# asset register + estimate
out.append("\n---\n## New illustration register\n| Code | File | Credits | Uses | Subject |\n|---|---|---|---|---|")
tot_img = 0
for c, a in A.items():
    tot_img += a["cost"]
    out.append(f"| {c}{' ★' if a['ref'] else ''} | {c}-{a['slug']}.png | {a['cost']} | {codes_used[c]} | {a['subject'][:110]}{'…' if len(a['subject']) > 110 else ''} |")
unused = [c for c in A if not codes_used[c] and not c.startswith("NP")]
open("plan-stats.txt", "w").write(f"scenes {n}\nimages {len(A)} cost {tot_img}\nunused {unused}\nchars {len(N)}\nruntime {mmss(t_of(len(WORDS)) + 20)}\n")
open("../Storyboards/production-plan.md", "w").write("\n".join(out) + "\n")
print(open("plan-stats.txt").read())

# ---------------- appendix: graphics, sound, estimate, approvals ----------------
narr = len(N)
SAMPLE, SND, BUF = 700, 500, 1500
total = SAMPLE + narr + tot_img + SND
app = f"""
---
## The 16 educational graphics (all code-built, free, exact text)
| # | Graphic | Plan code |
|---|---|---|
| 1 | Genesis 6:4 with “and also after that” highlighted | G01 |
| 2 | Hebrew terms: Nephilim H5303, naphal H5307, gibbor H1368, tamim H8549 | G04, G05, G10 |
| 3 | Noah's eight surviving family members | G12 |
| 4 | The twelve spies' mission (Numbers 13) | G14 |
| 5 | Map: Canaan, Moab, Ammon, Bashan (Hebron, Rabbah) | G19 |
| 6 | Populations described as giants: Nephilim, Anakim, Emim, Zamzummim, Rephaim | G20 |
| 7 | King Og's bedstead ≈ 13 ft 6 in × 6 ft (18-inch cubit) | G25 |
| 8 | Goliath's two readings: 9 ft 9 in / 6 ft 9 in | G29 |
| 9 | The giants of Gath: Ishbi-benob, Saph/Sippai, Lahmi, the six-fingered man | G30 |
| 10 | Polydactyly: exactly six fingers and six toes (drawn in code) | G33 |
| 11 | Dead Sea Scrolls 4Q203, 4Q530, 4Q531 | G35 |
| 12 | Uruk and the Gilgamesh tradition | G37 |
| 13 | The Flood Tablet K.3375 | photo (if freely licensed) or B55 |
| 14 | Noah and Utnapishtim bird narratives | G39 |
| 15 | Five explanations for giants after the Flood | G41 |
| 16 | Tartaroō, Strong's G5020 | G44 |
Plus: the Elhanan comparison (G31a/b, per your direction), the Rephaim and erets word cards, and every KJV passage as an animated manuscript page.

## Sound (no music: you add your own score)
- **Reused (free):** Part One/Episode 001 ambience (Hermon wind, rain, forge fire, library, desert wind, cave drip) and SFX (thunder, chains, page turn, pop-up fold, book close, scroll).
- **New (≈ {SND} credits):** 3 ambience loops (grassland wind with insects, sea/lake shore at night, army camp murmur) and 4 SFX (bird wings, dove call, raven call, clay-tablet set down).
- Separate tracks: narration, ambience, SFX (WAV), plus the mix at −16 LUFS. The channel break and the end screen leave space for your warm music.

## The Flood Tablet (graphic 13)
I will look on Wikimedia Commons for a freely licensed photograph of K.3375 (for example, CC BY-SA photos taken in the British Museum) and credit it in the YouTube description. If none is usable, B55 is used and labelled “Illustration”.

## Credit estimate (ElevenLabs, second account)
| Item | Credits |
|---|---|
| Narration sample (hard names: Zamzummim, Ishbi-benob, Utnapishtim, Ohyah, Hahyah, Mahaway, Hobabish, Humbaba, tartaroō, erets, gibbor, naphal) | ≈ {SAMPLE:,} |
| Full narration ({narr:,} characters, chapter-sized, 1 take each) | ≈ {narr:,} |
| {len(A)} new illustrations (5 pop-up layers, 61 scenes at 190, 4 character scenes at 433) | {tot_img:,} |
| Ambience + SFX | ≈ {SND:,} |
| **Planned total** | **≈ {total:,}** |
| Reserve for corrections (within the 50,000 allowance) | ≈ {50000 - total:,} |

Free: all graphics, maps, cards, the presenter segments, Part One reuse ({sum(1 for _, v, *_ in B if 'REUSE' in v)} scenes), editing, captions, thumbnail (code-built from the new art).

## Storage
About 2.5 GB in total (images ≈ 150 MB, narration ≈ 40 MB, WAV tracks ≈ 650 MB, master render ≈ 1.1 GB). Large media stay out of git.

## Approval sequence
1. **This plan** (you are here).
2. **Test round (≈ 1,100 credits):** NP5 (opening landing), B31 (Goliath across the valley) and B10★ (Noah, on-model), plus the narration sample.
3. Full narration → exact timings replace these estimates.
4. Remaining illustrations + sound → contact sheet check.
5. 60–90 s preview for your approval → full render → delivery (MP4, SRT, separate tracks, thumbnail options, YouTube chapters).
"""
open("../Storyboards/production-plan.md", "a").write(app)
