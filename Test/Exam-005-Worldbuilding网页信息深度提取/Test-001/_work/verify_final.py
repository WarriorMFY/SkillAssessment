# -*- coding: utf-8 -*-
"""Final self-consistency check of the deliverable."""
import re

p = r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\Out\AtomicRockets-Worldbuilding-深度提取.md"
t = open(p, encoding="utf-8").read()

print("chars:", len(t))
print("lines:", t.count("\n") + 1)

# headings
h2 = re.findall(r"(?m)^## ", t)
h3 = re.findall(r"(?m)^### ", t)
h4 = re.findall(r"(?m)^#### ", t)
print("h2:", len(h2), "h3:", len(h3), "h4:", len(h4))

# appendix section: from "附录 A" heading to "提取方法与质量说明" heading
i_app = t.find("## 10")
i_end = t.find("## 11")
app = t[i_app:i_end]
print("appendix chars:", len(app))

# tables in appendix: separator lines
seps = re.findall(r"(?m)^\|[-| :]+\|$", app)
print("appendix tables:", len(seps))

# links: count unique URLs in section 8 (link index)
i8 = t.find("## 8")
i9 = t.find("## 9")
sec8 = t[i8:i9]
urls = re.findall(r"\((https?://[^)\s]+)\)", sec8)
print("sec8 link urls:", len(urls), "unique:", len(set(urls)))

# images in section 9
i10 = t.find("## 10")
sec9 = t[i9:i10]
imgs = re.findall(r"\((https?://[^)\s]+\.(?:png|jpg|jpeg|gif|webp))\)", sec9, re.I)
print("sec9 image urls:", len(imgs), "unique:", len(set(imgs)))

# formulas in section 6
i6 = t.find("## 6")
i7 = t.find("## 7")
sec6 = t[i6:i7]
rows = re.findall(r"(?m)^\| [^|]+ \| [^|]+ \|$", sec6)
print("sec6 formula table rows (incl header):", len(rows))

# HTML entity residue
ents = re.findall(r"&[a-zA-Z]+;|&#\d+;", t)
print("html entities left:", len(ents), ents[:5])

# check key content markers
for k in ["SILICONE WORLD", "FLUORINE PLANET", "Mesklin", "Rocheworld", "Hal Clement", "John D. Clark", "Traveller", "Dole", "Hill sphere"]:
    print(("OK " if k in t else "MISS ") + k)

# stray placeholders
for bad in ["TODO", "FIXME", "None", "nan"]:
    n = len(re.findall(r"\b%s\b" % bad, t))
    print("token '%s': %d" % (bad, n))
