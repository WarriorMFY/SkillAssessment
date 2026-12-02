# -*- coding: utf-8 -*-
"""Detect duplicated long paragraphs inside the deliverable appendix."""
import json
import re
from collections import Counter

d = json.load(open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\parsed.json", encoding="utf-8"))
allmd = "\n".join(s["markdown"] for s in d["sections"])
paras = [p.strip() for p in allmd.split("\n\n") if len(p.strip()) > 150 and not p.strip().startswith("|")]
c = Counter(paras)
dups = [(p, n) for p, n in c.items() if n > 1]
print("long paragraphs:", len(paras), "unique:", len(c), "duplicated:", len(dups))
for p, n in dups[:10]:
    print("-" * 30, "x%d" % n)
    print(p[:200])
