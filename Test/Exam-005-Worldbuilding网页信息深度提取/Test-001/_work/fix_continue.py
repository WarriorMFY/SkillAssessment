# -*- coding: utf-8 -*-
"""Post-fix: in visit_node body, turn stray 'continue' statements into 'return' and fix the early-return indent."""
import re

path = r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\extract.py"
src = open(path, encoding="utf-8").read()

start = src.index("    def visit_node(ch, level):")
end = src.index("    def visit(n, level):")
block = src[start:end]

# top-level (8 or 12 spaces) continue -> return
block = re.sub(r"(?m)^(    |        |            )continue\s*$", lambda m: m.group(1) + "return", block)
# indent of the early return under 'if tag in ("label"...'
block = block.replace(
    'if tag in ("label", "script", "style", "nav"):\n        return',
    'if tag in ("label", "script", "style", "nav"):\n            return',
)
src = src[:start] + block + src[end:]
open(path, "w", encoding="utf-8", newline="\n").write(src)
print("patched")
