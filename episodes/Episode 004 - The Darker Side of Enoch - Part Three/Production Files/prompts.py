"""Stage D image prompts for The Darker Side of Enoch — Part Three (authorised 9 Dec 2026).
Spirit shots (ref "S1") are generated with the spirit design sheet (flow node ByDo2fqaS0byPNH5YB3f) as reference.
Writes work/image-prompts.json."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PRE = ("Wide 16:9 sophisticated layered paper-cut diorama illustration for an adult historical documentary: crisp cut-paper "
       "layers with visible depth and soft contact shadows, simplified 2D vector shapes, clean contrasting colours: deep "
       "midnight blue, storm grey, charcoal, slate, aged ivory and parchment, with restrained antique gold and small touches "
       "of amber firelight; dramatic directional light from a practical source; an ancient manuscript brought to life. "
       "Figures are simplified with minimal facial features and calm, restrained poses; no exaggerated cartoon expressions. "
       "Setting: the ancient Near East of the biblical era (Levant), not medieval Europe, not East Asia. ")
POP = ("Wide 16:9 sophisticated layered paper-cut diorama illustration: crisp cut-paper layers with soft contact shadows, "
       "simplified 2D vector shapes, clean natural colours (stone grey, slate, sandstone, ivory, deep green, midnight blue). "
       "Isolated pop-up layer on a plain flat light background for cut-out: ")
SUF = (" Not photorealistic, not painterly, not sepia, no gore, no horror. No banners, no flags, no emblems or symbols, no haloes, no thrones. "
       "Omit all storyboard numbers, labels, titles and reference-only captions. No text, no letters, no logos, no watermark.")
WATCHER = ("human-scale (not giants), tall-standing robed beings of layered slate-grey and silver cardstock, faces in shadow, "
           "small star-pattern cut-outs in their mantles; no wings, no halos")
GIANT = "giants appear only as towering dark silhouettes, never close up, never grotesque"
SPIRIT = ("the evil spirit exactly as in the reference design sheet (artistic interpretation): a translucent, incomplete "
          "humanlike silhouette of overlapping smoky charcoal and storm-grey vellum paper, smooth faceless head in shadow, "
          "the form thinning below the chest into torn paper wisps instead of legs, long thin arms with soft tapering hands; "
          "no horns, no tails, no wings, no halos, no claws, no glowing eyes. Keep only the spirit's design from the "
          "reference, not its background or layout; ")

ROWS = [
 # signature pop-up world (5 layers)
 ("DP1", "popup-hermon-range", None, "the snow-capped Mount Hermon range with lower foothills, under a few layered clouds."),
 ("DP2", "popup-ancient-city", None, "a walled ancient hill city of stone houses, towers and a gate."),
 ("DP3", "popup-stone-corridor", None, "a stone colonnade and arched corridor entrance, standing ruins."),
 ("DP4", "popup-figures", None, "a small group of simple paper figures of ancient Near Eastern travellers of the biblical era in plain wool robes and head-cloths, walking with staffs and oil lamps; no hats, no Asian elements."),
 ("DP5", "popup-landing", None, "a foreground of rocks, low shrubs and a winding path."),
 # 1 Introduction
 ("D01", "empty-stone-corridor", None, "A long empty stone corridor of an ancient building at night, one oil lamp, deep shadows at the far end; nothing emerges."),
 ("D02", "watcher-meets-spirit", "S1", "On a rocky ancient hillside at night under storm clouds and a pale moon, a single Watcher (" + WATCHER + ") stands facing " + "the spirit across a few paces of bare ground, both still, as if asking which is which. Cool midnight-blue moonlight."),
 ("D03", "enoch-writes", None, "Enoch, an elderly scribe in an ivory robe, writing on a scroll by lamplight in a stone chamber; calm and focused."),
 ("D04", "hermon-night", None, "Mount Hermon at night beneath heavy storm clouds, snow on the summit catching faint moonlight; vast and quiet."),
 ("D05", "lamp-lit-lane", None, "A peaceful lamp-lit lane between flat-roofed stone and mud-brick houses of a biblical-era Near Eastern town at night, small oil lamps in niches beside doorways, corners softly lit; ordinary and calm, nothing hiding; no signs, no banners."),
 # 2 Heavenly estate
 ("D06", "heavenly-court", None, "A heavenly court of pale ivory and gold cloud layers: rows of Watchers (" + WATCHER + ") standing in order on cloud terraces facing a radiant column of plain white light; the light is empty, with no figure, no throne and no seat in it."),
 ("D07", "two-hundred-arrive", None, "Many Watchers (" + WATCHER + ") arriving on the summit of Mount Hermon at night, in long rows down the slopes."),
 ("D08", "daughters-of-men", None, "Women of an ancient settlement drawing water at a well at dusk, simple robes; far up on the ridge, robed Watchers watch from a distance."),
 ("D09", "giants-emerge", None, "An ancient valley at dawn; " + GIANT + ", rising above the rooftops of a small town, people tiny at their feet."),
 ("D10", "abandoned-habitation", None, "An empty high heavenly hall of ivory cloud terraces and pale light, a long row of vacant cloud places where robed beings once stood; abandoned and quiet; no statues, no wings, no people."),
 ("D11", "chains-under-darkness", None, "Deep darkness below the earth: robed Watchers (" + WATCHER + ") bound with heavy paper chains, seated in shadow, faces hidden; restrained, no suffering shown."),
 ("D12", "spirits-roaming-earth", "S1", "Night over open hills and a distant village: several of the spirits drift low across the land, small in the landscape."),
 # 3 Imprisoned angels
 ("D13", "tartarus-deep", None, "A vast deep chasm descending into darkness, layered rock walls receding downward, a faint cold light far above."),
 ("D14", "greek-deep-place", None, "An ancient Greek temple ruin with columns at the edge of a bottomless gorge under a night sky; no figures, no statues."),
 ("D15", "galilee-doorway-shadow", "S1", "A Galilean fishing village at dusk, flat-roofed stone houses by the lake; in one doorway stands the spirit, faint and half in shadow."),
 ("D16", "tombs-by-the-lake", None, "Several dark cave tombs cut into a rough hillside above the Sea of Galilee at dusk, the lake below, quiet and lonely; no people, no lanterns, no rolling stones."),
 # 4 Death of the giants
 ("D17", "giants-clash", None, "On a dusty plain at dusk, " + GIANT + ", two of them locked in struggle far away, dust rising; small ruined town in the foreground. No blood."),
 ("D18", "judgment-storm", None, "A great storm of judgment gathering over an ancient land, layered black clouds and pale light breaking through (no figure of God)."),
 ("D19", "storm-over-city", None, "Lightning and driving rain over a walled Bronze-Age Near Eastern city of flat-roofed mud-brick houses at night, seen from a distance, storm-grey layers; no people."),
 ("D20", "fallen-giant-dusk", None, "At dusk on a quiet plain, the silhouette of a fallen giant lying still on the ground like a low ridge, seen from far away; no blood, no wounds."),
 ("D21", "spirit-rises-from-giant", "S1", "At twilight on a plain, the spirit rising slowly upward from the dark shadow of a fallen giant (a distant low silhouette, no detail), wisps trailing."),
 ("D22", "heaven-earth-split-sky", None, "A simple symbolic landscape split horizontally into two realms: the upper half a calm, pale ivory sky of soft cloud layers; the lower half a dark night earth of mountains and a small flat-roofed town; a clean straight dividing line of thin gold paper between them; no people, no buildings in the sky."),
 ("D23", "emptied-granaries", None, "Ancient stone granaries with their doors open and storerooms empty, scattered husks, dusk light."),
 ("D24", "scorched-farmland", None, "Scorched, empty farmland with burnt stubble and broken fences under a grey sky; no figures."),
 ("D25", "barren-plain-night", None, "A barren plain at night under a wide starry sky, a few dead trees, utter stillness."),
 # 5 Origin of evil spirits
 ("D26", "spirit-hero", "S1", "Hero portrait of the spirit alone among dark ancient ruins at night, cool moonlight from the side, wisps drifting; restrained and mysterious."),
 ("D27", "watcher-father-giant-son", None, "A Watcher (" + WATCHER + ") standing at human height beside his giant son, a towering dark silhouette whose head is out of frame; the contrast in scale is clear."),
 ("D28", "watchers-appeal-to-enoch", None, "Watchers (" + WATCHER + ") standing at a distance, heads bowed, before Enoch, an elderly scribe in an ivory robe, who holds a scroll beside a stream at evening."),
 ("D29", "petition-refused", None, "Enoch, an elderly scribe in an ivory robe, holding up a closed scroll before a column of pale light descending from the clouds (no figure); the answer is no."),
 ("D30", "spirits-over-ruins", "S1", "Several of the spirits gathering over the broken ruins of a giants' city at night, drifting between fallen walls."),
 ("D31", "raphael-binds-azazel", None, "Raphael, depicted as a tall human-shaped robed figure of pale ivory and silver paper with a plain hood (no wings on his back, no halo, no glow), binds a Watcher (" + WATCHER + ") hand and foot beside a rough desert pit at night; solemn and restrained."),
 ("D32", "abandoned-giants-city", None, "The empty, overgrown city of the giants at night, oversized stone doorways and steps, silent."),
 # 6 Earthbound
 ("D33", "spirits-sky-sealed", "S1", "Several of the spirits reaching upward from the earth toward a sky sealed by a solid layer of dark cloud; they cannot rise."),
 ("D34", "spirit-empty-table", "S1", "The spirit beside an empty stone table in a dim ancient house, bowls and a jar empty; it cannot eat. Lamp light."),
 ("D35", "spirit-dry-well", "S1", "The spirit bending over a dry, cracked stone well in a deserted courtyard at dusk; no water."),
 ("D36", "untouched-bread", None, "Bread and cups left untouched on a stone ledge in a quiet ancient room, lamp light, nobody present."),
 ("D37", "village-lamps-night", None, "An ancient village at night, small warm lamps glowing in windows, hills dark around it; calm."),
 ("D38", "distant-violence", None, "Far away across a dark valley, a watchtower burning on a hill at night, smoke rising; no figures, no fighting shown."),
 # 8 Restless spirit
 ("D39", "spirit-dry-places", "S1", "The spirit walking alone through dry desert places, cracked earth and bare rocks under a hot pale sky, seeking rest."),
 ("D40", "swept-garnished-house", None, "An empty ancient stone house, swept clean and neatly garnished: a tidy room with a woven mat, a lamp and a jar of flowers; nobody home."),
 ("D41", "spirit-returns-doorway", "S1", "The spirit standing at the open doorway of a tidy ancient stone house at dusk, looking in, returning."),
 ("D42", "seven-shadows", "S1", "Seven of the spirits approaching along a dark road at night toward a small lamp-lit house, in a loose line."),
 ("D43", "courtyard-dusk", None, "A quiet ancient courtyard at dusk, stone stairs, an olive tree and a closed door; peaceful."),
 # 9 Legion
 ("D44", "gadarene-tombs", None, "Cave tombs cut into a rocky hillside on the eastern shore of Galilee at night, stones rolled aside, wild and lonely."),
 ("D45", "man-among-tombs", None, "A man among the tombs with broken chains at his wrists, crouched on the rocks, facing a calm pool of bright light on the shore (no figure in the light)."),
 ("D46", "swine-on-hillside", None, "A large herd of swine feeding on a green hillside above the lake, herdsmen small in the distance, afternoon light."),
 ("D47", "swine-toward-sea", None, "The herd of swine rushing down a steep slope toward the sea, dust trailing, seen from far away; no gore."),
 ("D48", "the-abyss", None, "The abyss: a bottomless, dark, layered void opening beneath the earth, rings of rock spiralling down into darkness."),
 ("D49", "galilee-shore-light", None, "The shore of the Sea of Galilee in calm morning light, small boats pulled up on the pebbles, peaceful."),
 ("D50", "fishing-boats-dawn", None, "Fishing boats on the Sea of Galilee at dawn, mist on the water, hills beyond."),
 ("D51", "townspeople-come-out", None, "People coming out from a hill town along a road toward the shore to see what happened, small figures, midday."),
 # 10 Appointed time
 ("D52", "two-men-cry-out", None, "Two wild men from the tombs on a rocky hillside crying out toward a calm pool of bright light on the path below (no figure in the light)."),
 ("D53", "sealed-doors", None, "Great sealed stone doors set into a mountainside under a stormy sky, closed and waiting."),
 ("D54", "water-clock-sundial", None, "An ancient stone sundial and a clay water clock on a terrace at sunset, long shadows marking time."),
 ("D55", "gathering-clouds-horizon", None, "Clouds gathering slowly on the far horizon over a wide quiet earth at dusk, a sense of a distant appointed day."),
 # 11 Classifications
 ("D56", "the-oath", None, "Watchers (" + WATCHER + ") standing in a circle on the summit of Mount Hermon at night, hands joined in an oath."),
 ("D57", "giant-among-people", None, "An ancient market town; among the people a giant stands as a towering dark silhouette between the houses, the crowd small."),
 ("D58", "spirit-over-plain", "S1", "The spirit hovering alone above a wide empty plain at night, low on the horizon, moonlit clouds."),
 ("D59", "geez-manuscript", None, "An Ethiopian Ge'ez manuscript open on a wooden lectern in a stone church library, two columns of script (unreadable), lamp light; no icons, no pictures of saints."),
 ("D60", "aramaic-fragments", None, "Ancient Aramaic scroll fragments laid out on a table in a research room, small torn pieces under soft lamp light (script unreadable)."),
 # 12 Discernment
 ("D61", "house-moving-shadow", None, "An ancient house at night, a lamp in the window and a soft moving shadow cast by a swaying tree branch; ordinary."),
 ("D62", "sleeper-dream", None, "A person asleep on a simple bed in an ancient room at night, above them a faint dream image of drifting clouds and a winding road."),
 ("D63", "door-in-wind", None, "A wooden door stirring in the wind in an ancient stone house at night, curtain moving, nobody there."),
 ("D64", "scholar-weighs-scrolls", None, "A scholar at a desk weighing scrolls by lamplight, comparing two open scrolls, balance scales on the table."),
 # 13 Conclusion
 ("D65", "spirit-reflection", "S1", "The spirit looking down into a still pool at night; in the water's reflection appears the towering dark silhouette of the giant it once was."),
 ("D66", "later-civilisations", None, "A layered panorama of later civilisations rising one behind another: ziggurats, temples, columned cities, under a dusk sky."),
 ("D67", "road-into-dawn", None, "An ancient road winding over hills into a gentle dawn, light spreading over the land; hopeful."),
]
out = []
for code, slug, ref, desc in ROWS:
    if code.startswith("DP"):
        p = POP + desc + SUF
    elif ref:
        p = PRE + SPIRIT + "Scene: " + desc + SUF
    else:
        p = PRE + desc + SUF
    out.append({"code": code, "slug": slug, "ref": ref, "prompt": p})
os.makedirs("work", exist_ok=True)
json.dump(out, open("work/image-prompts.json", "w"), indent=1, ensure_ascii=False)
n_ref = sum(1 for r in out if r["ref"])
print(len(out), "images,", n_ref, "with reference ->", (len(out) - n_ref) * 190 + n_ref * 433, "credits")
