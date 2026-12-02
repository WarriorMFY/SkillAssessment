# -*- coding: utf-8 -*-
import json
import re
d = json.load(open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\parsed.json", encoding="utf-8"))
cos = next(s for s in d["sections"] if s["title"] == "Cosmology")["markdown"]
geo = next(s for s in d["sections"] if s["title"] == "Geography")["markdown"]
i = cos.find("Spectral")
print("--- startable vicinity ---")
print(cos[max(0, i - 600):i + 700])
print()
j = geo.find("Molecular weight")
print("--- atmogas vicinity ---")
print(geo[max(0, j - 500):j + 300])
