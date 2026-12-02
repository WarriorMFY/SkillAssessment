# -*- coding: utf-8 -*-
import json
import re
html = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html", "rb").read().decode("utf-8", errors="replace")
i = html.find("Temperature low")
seg = re.sub(r"\s+", " ", html[max(0, i - 700):i + 900])
print("HTML CONTEXT:")
print(seg)
print()
d = json.load(open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\parsed.json", encoding="utf-8"))
geo = next(s for s in d["sections"] if s["title"] == "Geography")["markdown"]
j = geo.find("+30")
print("MD CONTEXT:")
print(geo[max(0, j - 400):j + 500])
