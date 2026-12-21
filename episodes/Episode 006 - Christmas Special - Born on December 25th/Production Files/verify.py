"""Stage One checks: every on-screen KJV quotation vs the 1769 KJV text (brackets = italics supplied by translators),
narration word count and runtime estimate per chapter. Writes ../Research and References/scripture-check.json."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
KJV = json.load(open("../../book-of-enoch/research/kjv-1769.json"))
txt = open("../Approved Script/screenplay.md").read()
BOOKS = {"1 Chronicles": "1 Chronicles"}
def plain(s): return re.sub(r"\[([^\]]*)\]", r"\1", s)
def norm(s): return re.sub(r"\s+", " ", s.replace("’", "'")).strip()
res = []
for m in re.finditer(r"\*\*SCRIPTURE — DISPLAY ON SCREEN:\*\*\n\n(.*?)\n\n— ([^\n]+?), KJV", txt, re.S):
    quote, ref = norm(" ".join(m.group(1).split("\n\n"))), m.group(2)
    book, cv = ref.rsplit(" ", 1); ch, vv = cv.split(":")
    a, b = (vv.replace("–", "-").split("-") + [None])[:2]
    verses = [f"{book} {ch}:{v}" for v in range(int(a), int(b or a) + 1)]
    src = " ".join(KJV[v] for v in verses)
    ok = norm(quote) == norm(plain(src))
    prefix = not ok and norm(plain(src)).startswith(norm(quote))
    italics = re.findall(r"\[([^\]]*)\]", src)
    res.append({"ref": ref, "exact": ok, "excerpt_of_verse": prefix, "italic_words": italics, "screen": quote, "kjv": plain(src)})
    print(f"{ref:22s} {'EXACT' if ok else ('EXCERPT (verse continues)' if prefix else 'MISMATCH')}  italics: {italics}")
json.dump(res, open("../Research and References/scripture-check.json", "w"), indent=1, ensure_ascii=False)

# narration per section
secs = re.split(r"\n## ", txt)[1:]
tot = 0
for s in secs:
    title = s.split("\n")[0]
    body = re.sub(r"\*\*VISUAL:\*\*.*?(?=\n\n\*\*|\n---|\Z)", "", s, flags=re.S)
    narr = " ".join(re.findall(r"\*\*NARRATION:\*\*\n\n(.*?)(?=\n\n\*\*|\n---|\Z)", body, re.S))
    scr = " ".join(re.findall(r"\*\*SCRIPTURE — DISPLAY ON SCREEN:\*\*\n\n(.*?)\n\n— ", body, re.S))
    w = len(narr.split()) + len(scr.split()); tot += w
    print(f"{title[:45]:45s} narration {len(narr.split()):4d} + scripture read {len(scr.split()):3d} = {w:4d} words")
print("total words", tot, "-> at Lady Zelda's v4 pace (~158 wpm) about", round(tot / 158, 1), "min of speech")
