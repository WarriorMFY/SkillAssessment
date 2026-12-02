# -*- coding: utf-8 -*-
import re
html = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html", "rb").read().decode("utf-8", errors="replace")
i = html.find("Hexagons per")
seg = re.sub(r"\s+", " ", html[max(0, i - 1800):i + 600])
print(seg)
