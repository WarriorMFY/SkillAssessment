# -*- coding: utf-8 -*-
import re
html = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html", "rb").read().decode("utf-8", errors="replace")
i = html.find("Note how many of the black lines")
seg = re.sub(r"\s+", " ", html[max(0, i - 2200):i + 900])
print(seg)
print()
print("=== count occurrences in md with context markers ===")
import json
d = json.load(open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\parsed.json", encoding="utf-8"))
geo = next(s for s in d["sections"] if s["title"] == "Geography")["markdown"]
for m in re.finditer(r"Note how many of the black lines", geo):
    s = max(0, m.start() - 250)
    print("@" * 20, "pos", m.start())
    print(geo[s:m.start() + 120].replace("\n", " | ")[-450:])
