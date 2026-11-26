# -*- coding: utf-8 -*-
"""补检:S1/S3/S4/S5 修正URL编码+更换检索词"""
import json, os
import urllib.request, urllib.parse

BASE = "https://images-api.nasa.gov"
OUT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"

PLAN = {
    "S1": ["apollo 15 moonwalk", "astronaut lunar surface EVA"],
    "S3": ["earth timelapse space station", "ISS earth views clouds"],
    "S4": ["ISS flyaround", "space station module excursion"],
    "S5": ["ISS sunset earth", "space station earth horizon views"],
}
NOTE = {
    "S1": "B/C级:登月行走等效素材(后期加带环行星)",
    "S3": "A级目标:轨道俯视海洋云系",
    "S4": "B级基底:ISS舱外(后期贴国旗)",
    "S5": "A级目标:轨道日落/晨昏线",
}

def get_json(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 exam"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))

def q(url):
    return urllib.parse.quote(url, safe=":/?=&%")

def dl(url, path, timeout=40, max_mb=55):
    req = urllib.request.Request(q(url), headers={"User-Agent": "Mozilla/5.0 exam"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        size = int(r.headers.get("Content-Length") or 0)
        if size > max_mb * 1024 * 1024:
            return False, f"skip {size//1048576}MB"
        with open(path, "wb") as f:
            while True:
                b = r.read(1 << 16)
                if not b:
                    break
                f.write(b)
    return True, os.path.getsize(path)

got = []
for sid, queries in PLAN.items():
    d = os.path.join(OUT, sid); os.makedirs(d, exist_ok=True)
    done = False
    for query in queries:
        if done: break
        try:
            js = get_json(f"{BASE}/search?q={urllib.parse.quote(query)}&media_type=video&page_size=6")
            items = js.get("collection", {}).get("items", [])
            print(f"[{sid}] '{query}' -> {len(items)}")
            for it in items[:3]:
                data = it["data"][0]; nid = data.get("nasa_id")
                try:
                    files = get_json(f"{BASE}/asset/{urllib.parse.quote(nid)}").get("collection", {}).get("items", [])
                except Exception as e:
                    print(f"  asset fail {nid}: {e}"); continue
                hrefs = [f.get("href","") for f in files]
                pick = None
                for pref in ("~small.mp4","~preview.mp4","~mobile.mp4","~orig.mp4"):
                    for h in hrefs:
                        if h.endswith(".mp4") and pref in h:
                            pick = h; break
                    if pick: break
                if not pick:
                    pick = next((h for h in hrefs if h.endswith(".mp4")), None)
                if not pick: continue
                vp = os.path.join(d, f"{nid}.mp4")
                ok, info = dl(pick, vp)
                if not ok:
                    print(f"  {nid}: {info}"); continue
                thumb = next((h for h in hrefs if h.endswith(".jpg") and "thumb" in h), None)
                if thumb:
                    try: dl(thumb, os.path.join(d, f"{nid}_thumb.jpg"), timeout=20, max_mb=8)
                    except Exception: pass
                meta = {"shot": sid, "nasa_id": nid, "title": data.get("title"),
                        "date_created": data.get("date_created"), "center": data.get("center"),
                        "description": (data.get("description") or "")[:800],
                        "nasa_url": f"https://images.nasa.gov/details/{nid}",
                        "video_file": vp, "video_url": pick, "bytes": info, "note": NOTE[sid]}
                json.dump(meta, open(os.path.join(d, f"{nid}.json"), "w", encoding="utf-8"),
                          ensure_ascii=False, indent=2)
                got.append(meta); print(f"  OK {nid} {info//1024}KB"); done = True; break
        except Exception as e:
            print(f"[{sid}] '{query}' error: {e}")

# 合并进总 manifest
mf = os.path.join(OUT, "manifest.json")
old = json.load(open(mf, encoding="utf-8")) if os.path.exists(mf) else []
old_ids = {(m["shot"], m["nasa_id"]) for m in old}
for m in got:
    if (m["shot"], m["nasa_id"]) not in old_ids:
        old.append(m)
json.dump(old, open(mf, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("TOTAL", len(old))
