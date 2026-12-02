# -*- coding: utf-8 -*-
import re
html = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html", "rb").read().decode("utf-8", errors="replace")
for probe in ["Alien Habitable Zones", "System Boundaries", "Traveller Map Templates"]:
    i = html.find(">" + probe)
    if i < 0:
        i = html.find(probe)
    # walk back to find enclosing tags
    back = html[max(0, i - 4000):i]
    tags = re.findall(r"<(\w+)[^>]*>", back)
    print("=" * 20, probe)
    print("last 12 enclosing tags:", tags[-12:])
    j = html.find("</table>", i)
    after = re.sub(r"\s+", " ", html[j:j + 500])
    print("after table:", after[:300])
