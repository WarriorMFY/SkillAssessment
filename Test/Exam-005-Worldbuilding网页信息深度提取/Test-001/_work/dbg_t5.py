# -*- coding: utf-8 -*-
"""Verify each source <table> produced a markdown table block."""
import json
import re

html = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html", "rb").read().decode("utf-8", errors="replace")
art = html[html.find("<article"):]

# crude: split by <table ...> tags, take first text 80 chars of each table
parts = re.split(r"<table[^>]*>", art, flags=re.I)
d = json.load(open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\parsed.json", encoding="utf-8"))
allmd = "\n".join(s["markdown"] for s in d["sections"])
allmd_flat = re.sub(r"\s+", " ", allmd)

ok = 0
for idx, seg in enumerate(parts[1:], 1):
    end = seg.lower().find("</table>")
    tab = seg[:end] if end > 0 else seg[:3000]
    txt = re.sub(r"<[^>]+>", " ", tab)
    txt = re.sub(r"&nbsp;|&#160;", " ", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    head = txt[:60]
    probe = head.split(" ")[0] if head else ""
    # check a few distinctive tokens
    tokens = [t for t in txt.split(" ")[:8] if len(t) > 3]
    found = sum(1 for t in tokens if t in allmd_flat)
    status = "OK" if tokens and found >= max(2, len(tokens) - 2) else "MISS?"
    if status == "OK":
        ok += 1
    print(status, idx, "|", head[:70])
print("tables found:", ok, "/", len(parts) - 1)
