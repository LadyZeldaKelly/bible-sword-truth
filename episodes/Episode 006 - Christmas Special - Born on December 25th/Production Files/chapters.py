"""YouTube chapter list from src/ep006-shots.json (chapter starts) → ../Final Documentary/youtube-chapters.txt"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P = json.load(open("../../../src/ep006-shots.json"))
f = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
lines = ["0:00 Opening — The Christmas Question"]
for s in P["shots"]:
    if s.get("chapter"):
        lines.append(f"{f(s['start'])} {s['chapter']} — {s['chapterTitle']}")
os.makedirs("../Final Documentary", exist_ok=True)
open("../Final Documentary/youtube-chapters.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
