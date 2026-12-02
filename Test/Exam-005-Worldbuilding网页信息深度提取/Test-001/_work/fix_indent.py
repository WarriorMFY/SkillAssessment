# -*- coding: utf-8 -*-
"""Dedent the body of visit_node by 4 spaces (it was left over from the old nested loop)."""
path = r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\extract.py"
lines = open(path, encoding="utf-8").read().split("\n")
out = []
in_block = False
for ln in lines:
    if ln.startswith("    def visit_node(ch, level):"):
        in_block = True
        out.append(ln)
        continue
    if in_block and ln.startswith("    def visit(n, level):"):
        in_block = False
    if in_block and ln.startswith("        ") and not ln.startswith("            ") is False:
        pass
    if in_block:
        if ln.startswith("    ") and len(ln) - len(ln.lstrip(" ")) >= 12:
            ln = ln[4:]
        elif ln.strip() == "":
            pass
    out.append(ln)
open(path, "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("done")
