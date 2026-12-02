# -*- coding: utf-8 -*-
"""Find the Traveller table node and print its ancestor chain."""
import sys
sys.path.insert(0, r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work")
from extract import TreeBuilder, find, find_one

raw = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html", "rb").read().decode("utf-8", errors="replace")
tb = TreeBuilder()
tb.feed(raw)

def is_traveller(t):
    if t.tag != "table":
        return False
    txt = []
    def walk(n):
        for c in n.children:
            if isinstance(c, str):
                txt.append(c)
            elif hasattr(c, "children"):
                walk(c)
    walk(t)
    return "Hexagons per" in "".join(txt)

tabs = find(tb.root, is_traveller)
print("found:", len(tabs))
for t in tabs:
    chain = []
    p = t
    while p is not None:
        chain.append(p.tag + ("#"+p.attrs.get("id","") if p.attrs.get("id") else "") + ("."+p.attrs.get("class","").replace(" ",".") if p.attrs.get("class") else ""))
        p = p.parent
    print(" < ".join(chain))
    print("parent children tags:", [c.tag if hasattr(c,'tag') else 'str' for c in t.parent.children][:10])
