# -*- coding: utf-8 -*-
import re
md = open(r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\Out\AtomicRockets-Worldbuilding-深度提取.md", encoding="utf-8").read()
# table blocks in appendix
lines = md.split("\n")
blocks = 0
for i in range(len(lines) - 1):
    if re.match(r"^\|.*\|$", lines[i]) and re.match(r"^\|[-| ]+\|$", lines[i + 1]):
        blocks += 1
print("md table blocks:", blocks)
# look for telltale strings of each source table
probes = {
    "startable(spectral)": ["Spectral class", "Spectral", "F0", "M5"],
    "Dole HZ": ["Dole", "Habitable Zone"],
    "Alternate HZ": ["Alternate", "insolation"],
    "Behind Equations": ["Behind"],
    "atmogas": ["Molecular weight"],
    "TempLatitude": ["Latitude", "0.00"],
    "WindLatitude": ["Wind", "Latitude"],
    "PlanetClimate": ["Climate"],
    "PlanetaryMaps": ["Map"],
}
for k, ps in probes.items():
    hits = {p: md.count(p) for p in ps}
    print(k, hits)
# find horizontal-rule-separated inline tables: lines with many ' | ' but not starting with '|'
inline_tables = []
for i, ln in enumerate(lines):
    if ln.count(" | ") >= 3 and not ln.startswith("|"):
        inline_tables.append((i + 1, ln[:100]))
print("inline-table-like lines:", len(inline_tables))
for t in inline_tables[:10]:
    print(t)
