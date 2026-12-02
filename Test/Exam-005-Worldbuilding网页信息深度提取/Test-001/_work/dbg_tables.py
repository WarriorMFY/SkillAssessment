# -*- coding: utf-8 -*-
import re
txt = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html", "rb").read().decode("utf-8", errors="replace")
art = txt[txt.find("<article"):]
for m in re.finditer(r"<table([^>]*)>", art, re.I):
    attrs = m.group(1)[:100].replace("\n", " ")
    before = art[:m.start()]
    secs = re.findall(r'id="(section_id--[^"]+)"', before)
    print((secs[-1] if secs else "TOP"), "||", attrs.strip())
