# -*- coding: utf-8 -*-
import re
txt = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html", "rb").read().decode("utf-8", errors="replace")
i = txt.find('id="startable"')
seg = re.sub(r"\s+", " ", txt[max(0, i - 1500):i + 1500])
print(seg)
