"""Extract spoken text per chapter from the approved screenplay (verbatim).
Spoken = NARRATION blocks + SCRIPTURE verse text (reference lines '— Book c:v, KJV' are on-screen only).
VISUAL blocks and production notes are skipped."""
import re, sys, pathlib
root = pathlib.Path(sys.argv[1])
lines = (root/"Approved Script/screenplay.md").read_text().splitlines()
chapters=[]; cur=None; mode=None
for ln in lines:
    if ln.startswith("## ") and ("CHAPTER" in ln or "OPENING" in ln or "CONCLUSION" in ln):
        cur={"title":ln[3:].strip(),"paras":[]}; chapters.append(cur); mode=None; continue
    if cur is None: continue
    s=ln.strip()
    if s.startswith("**NARRATION:**"): mode="n"; continue
    if s.startswith("**SCRIPTURE"): mode="s"; continue
    if s.startswith("**VISUAL") or s.startswith("**END OF") or s=="---": mode=None; continue
    if s.startswith("**") : mode=None; continue
    if mode and s and not s.startswith("—"):
        cur["paras"].append(s)
for i,c in enumerate(chapters):
    t="\n\n".join(c["paras"])+"\n"
    p=root/f"Narration/chapters/{i:02d}.txt"; p.write_text(t)
    print(f"{i:02d}\t{len(t)}\t{c['title']}")
