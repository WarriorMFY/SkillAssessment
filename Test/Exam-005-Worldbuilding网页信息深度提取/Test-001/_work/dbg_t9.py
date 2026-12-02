# -*- coding: utf-8 -*-
import json
d = json.load(open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\parsed.json", encoding="utf-8"))
geo = next(s for s in d["sections"] if s["title"] == "Geography")["markdown"]
i = geo.find("Traveller Map")
print("found at", i)
print(geo[max(0, i - 800):i + 900])
