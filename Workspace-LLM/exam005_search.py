# -*- coding: utf-8 -*-
"""Exam-005 后30s素材检索：Commons 批量查询，输出候选清单"""
import json, time, urllib.request, urllib.parse, os

OUT = r"F:\AgentWorkArea\SkillAssessment\Test\Exam-005-星河追梦后30s素材采集\Test-001\_work"
UA = {"User-Agent": "Mozilla/5.0 (research; exam005/1.0)"}
API = "https://commons.wikimedia.org/w/api.php"

def get(u, timeout=30, retries=2):
    last = None
    for _ in range(retries):
        try:
            req = urllib.request.Request(u, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            last = e; time.sleep(2)
    raise last

QUERIES = {
    "astronaut_suitup": "astronaut suitup",
    "astronaut_walkout": "astronaut walkout",
    "astronaut_wave": "astronaut wave",
    "crew_walkout": "crew walkout",
    "soyuz_landing": "Soyuz landing",
    "spacecraft_thruster": "spacecraft thruster firing",
    "iss_cupola": "ISS cupola",
    "iss_solar_array": "ISS solar array",
    "canadarm": "Canadarm2",
    "eva_earth": "spacewalk Earth",
    "apollo_boot": "Apollo lunar boot",
    "apollo_moonwalk": "Apollo moonwalk",
    "shenzhou": "Shenzhou spacecraft",
    "tiangong": "Tiangong space station",
    "chinese_flag_space": "Chinese flag space",
    "recovery_helicopter": "capsule recovery",
}

res = {}
for key, q in QUERIES.items():
    params = {
        "action": "query", "generator": "search", "gsrsearch": q + " filetype:video",
        "gsrnamespace": "6", "gsrlimit": "10",
        "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata",
        "format": "json",
    }
    u = API + "?" + urllib.parse.urlencode(params)
    try:
        data = json.loads(get(u).decode("utf-8"))
        pages = (data.get("query") or {}).get("pages") or {}
        items = []
        for pid, p in pages.items():
            ii = (p.get("imageinfo") or [{}])[0]
            meta = ii.get("extmetadata") or {}
            def mv(k):
                v = meta.get(k) or {}
                return v.get("value", "")
            items.append({
                "title": p.get("title"),
                "url": ii.get("url"),
                "w": ii.get("width"), "h": ii.get("height"),
                "dur": ii.get("duration"),
                "mime": ii.get("mime"),
                "license": mv("LicenseShortName"),
                "artist": mv("Artist")[:200],
            })
        res[key] = {"q": q, "n": len(items), "items": items}
        print(f"[{key}] {len(items)} results")
        for it in items[:5]:
            print("   ", it["title"][:80], it["w"], "x", it["h"], it["license"])
    except Exception as e:
        res[key] = {"q": q, "error": str(e)}
        print(f"[{key}] ERROR {e}")

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "search_results.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("saved", os.path.join(OUT, "search_results.json"))
