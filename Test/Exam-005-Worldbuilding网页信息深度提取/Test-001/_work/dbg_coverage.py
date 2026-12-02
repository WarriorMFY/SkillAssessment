# -*- coding: utf-8 -*-
"""Measure text coverage: visible text of source article vs extracted markdown plain text."""
import json
import re

html = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html", "rb").read().decode("utf-8", errors="replace")
art = html[html.find("<article"):html.find("</article>")]
# remove scripts/styles entirely
art = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", art)
txt = re.sub(r"<[^>]+>", " ", art)
txt = txt.replace("&nbsp;", " ").replace("&#160;", " ").replace("&amp;", "&")
txt = txt.replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&#8217;", "'").replace("&#039;", "'").replace("&#8211;", "-").replace("&#8212;", "-")
txt = re.sub(r"\s+", " ", txt).strip()
src_words = len(re.findall(r"[A-Za-z0-9']+", txt))

d = json.load(open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\parsed.json", encoding="utf-8"))
md = "\n".join(s["markdown"] for s in d["sections"])
plain = re.sub(r"\]\([^)]*\)", " ", md)
plain = re.sub(r"[#*|>`_^~\[\]-]", " ", plain)
plain = re.sub(r"\s+", " ", plain).strip()
md_words = len(re.findall(r"[A-Za-z0-9']+", plain))
print("source article visible words:", src_words)
print("extracted md words:", md_words)
print("coverage: %.1f%%" % (100.0 * md_words / src_words))

# sentence coverage: compare on collapsed alphanumeric-only strings
def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())

plain_n = norm(plain)
sents = re.split(r"(?<=[.!?]) ", txt)
sents = [s.strip() for s in sents if len(s) > 80]
hit = 0
miss = []
for s in sents:
    key = norm(s[:80])
    if key and key in plain_n:
        hit += 1
    else:
        miss.append(s[:100])
print("long sentences: %d, covered: %d (%.1f%%)" % (len(sents), hit, 100.0 * hit / max(1, len(sents))))
for m in miss[:8]:
    print("  MISS:", m)
