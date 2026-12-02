# -*- coding: utf-8 -*-
"""Insert a navigation block (with start line numbers) after the header of the deliverable."""
import re

p = r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\Out\AtomicRockets-Worldbuilding-深度提取.md"
lines = open(p, encoding="utf-8").read().split("\n")

# find section headings (## N. ...)
secs = []
for i, ln in enumerate(lines):
    m = re.match(r"^## (\d+)\. (.+)$", ln)
    if m:
        secs.append((int(m.group(1)), m.group(2), i + 1))  # 1-based line

# build nav block
nav = ["**阅读导航（括号内为起始行号）**", ""]
for num, title, ln in secs:
    nav.append("- %d. %s（第 %d 行）" % (num, title, ln))
nav.append("")
nav_lines = len(nav)

# shift line numbers by inserted block size (+1 blank line before block)
nav = ["**阅读导航（括号内为起始行号）**", ""]
for num, title, ln in secs:
    nav.append("- %d. %s（第 %d 行）" % (num, title, ln + nav_lines + 1))
nav.append("")

# insert after the first "---" (end of header quote at top)
idx = lines.index("---")
out = lines[:idx + 1] + [""] + nav + lines[idx + 1:]
open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out))

print("inserted nav lines:", nav_lines + 1)
print("new total lines:", len(out))
print("new chars:", len("\n".join(out)))
for num, title, ln in secs:
    print(num, title[:30], "->", ln + nav_lines + 1)
