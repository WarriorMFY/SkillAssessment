# -*- coding: utf-8 -*-
import json
d = json.load(open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\parsed.json", encoding="utf-8"))
cos = next(s for s in d["sections"] if s["title"] == "Cosmology")["markdown"]
for probe in ["Some Properties", "Main-Sequence", "40,000", "Bolometric Luminosity", "#### The Primary Star"]:
    print(repr(probe), "->", cos.count(probe))
i = cos.find("#### The Primary Star")
print(cos[i:i + 2600])
