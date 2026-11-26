# -*- coding: utf-8 -*-
"""Exam-002 v3: 多源素材检索(质量优先) - Wikimedia Commons + Internet Archive + NASA精选
每镜1-2候选, 存 archive/Sn/WC_*.{webm|ogv|mp4} / IA_*.mp4 / 元数据json
"""
import json, os, re
import urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed

OUT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"
UA = {"User-Agent": "Mozilla/5.0 (research; contact:none) exam-fetch/3.0"}

# 镜号: [Commons检索词, Archive检索词, 说明, title必须包含的任一关键词(小写)]
PLAN = {
    "S2": (["ISS timelapse earth sunrise", "Earth horizon from space station"],
           ["earth views from space station"],
           "A级:轨道日出/晨昏线", ["sunrise", "horizon", "earth", "iss"]),
    "S3": (["hurricane seen from space station", "earth views ocean clouds ISS"],
           ["ISS earth views ocean"],
           "A级:轨道俯视海洋云系", ["ocean", "hurricane", "earth", "cloud"]),
    "S5": (["ISS silhouette sun transit", "earth sunset from space"],
           ["sunset from orbit earth"],
           "A级:轨道日落/剪影", ["sunset", "silhouette", "transit", "earth"]),
    "S7": (["Saturn V launch", "space shuttle liftoff"],
           ["apollo 11 launch"],
           "B级:点火升空等效(去型号)", ["launch", "liftoff", "apollo", "saturn", "shuttle"]),
    "S1": (["Apollo 16 lunar surface EVA", "astronaut walking on the moon"],
           ["apollo lunar surface eva"],
           "B级:月面行走背影等效(后期加行星)", ["apollo", "lunar", "moon", "eva", "astronaut"]),
    "S4": (["ISS spacewalk EVA", "astronaut EVA international space station"],
           ["space station spacewalk"],
           "B级:舱外实拍基底(后期贴国旗)", ["spacewalk", "eva", "space station", "iss"]),
    "S6": (["rocket engine test stand", "Saturn V launch tower"],
           ["saturn v rollout launch tower"],
           "B级:塔架/发动机等效", ["tower", "engine", "launch", "test", "rollout"]),
}

def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def get_json(url, timeout=30):
    return json.loads(get(url, timeout).decode("utf-8"))

def dl(url, path, timeout=150, max_mb=180):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        size = int(r.headers.get("Content-Length") or 0)
        if size > max_mb * 1024 * 1024:
            return None, f"too big {size//1048576}MB"
        with open(path, "wb") as f:
            while True:
                b = r.read(1 << 16)
                if not b:
                    break
                f.write(b)
    return os.path.getsize(path), None

def commons_search(q, limit=8):
    api = ("https://commons.wikimedia.org/w/api.php?action=query&format=json"
           "&generator=search&gsrnamespace=6&gsrlimit=%d"
           "&gsrsearch=%s&prop=imageinfo&iiprop=url|size|mime|extmetadata" % (limit, urllib.parse.quote(q + " filetype:video")))
    js = get_json(api, 40)
    out = []
    for p in (js.get("query", {}).get("pages", {}) or {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii: continue
        mime = ii.get("mime", "")
        if not mime.startswith("video/"): continue
        out.append({"title": p.get("title", ""), "url": ii.get("url"),
                    "w": ii.get("width"), "h": ii.get("height"),
                    "size": ii.get("size", 0), "descurl": ii.get("descriptionurl")})
    return out

def ia_search(q, rows=8):
    api = ("https://archive.org/advancedsearch.php?q=%s+AND+mediatype%%3Amovies"
           "&fl%%5B%%5D=identifier&fl%%5B%%5D=title&fl%%5B%%5D=description&rows=%d&output=json" % (urllib.parse.quote(q), rows))
    js = get_json(api, 40)
    return (js.get("response", {}) or {}).get("docs", []) or []

def ia_pick_file(identifier):
    md = get_json(f"https://archive.org/metadata/{identifier}", 40)
    files = md.get("files", []) or []
    cands = []
    for f in files:
        name = f.get("name", ""); fmt = (f.get("format", "") or "").lower()
        try: sz = int(f.get("size", 0))
        except: sz = 0
        if sz <= 0 or sz > 180 * 1024 * 1024: continue
        if name.lower().endswith(".mp4") and ("h.264" in fmt or "mpeg4" in fmt):
            cands.append((0, sz, name))
        elif name.lower().endswith((".mpg", ".mpeg", ".avi", ".webm", ".ogv")):
            cands.append((1, sz, name))
    cands.sort()
    return cands[0][2] if cands else None

results = []

def do_shot(sid):
    commons_q, ia_q, note, kws = PLAN[sid]
    d = os.path.join(OUT, sid); os.makedirs(d, exist_ok=True)
    got = []

    # ---- Commons ----
    try:
        for q in commons_q:
            items = commons_search(q)
            pick = None
            for it in items:
                t = it["title"].lower()
                if any(k in t for k in kws) and it["size"] < 180 * 1024 * 1024 and (it["w"] or 0) >= 640:
                    pick = it; break
            if pick:
                ext = os.path.splitext(pick["url"])[1] or ".webm"
                name = "WC_" + re.sub(r"[^A-Za-z0-9]+", "_", pick["title"].replace("File:", "")).strip("_")[:60] + ext
                path = os.path.join(d, name)
                size, err = dl(pick["url"], path)
                if size:
                    meta = {"shot": sid, "source": "Wikimedia Commons", "title": pick["title"],
                            "page": pick["descurl"], "url": pick["url"], "w": pick["w"], "h": pick["h"],
                            "bytes": size, "license": "见 Commons 页面(PD/CC)", "note": note}
                    json.dump(meta, open(os.path.splitext(path)[0] + ".json", "w", encoding="utf-8"),
                              ensure_ascii=False, indent=2)
                    got.append(name)
                    print(f"[{sid}] WC OK {name} {size//1024}KB {pick['w']}x{pick['h']}")
                    break
                else:
                    print(f"[{sid}] WC skip {pick['title']}: {err}")
    except Exception as e:
        print(f"[{sid}] WC error: {e}")

    # ---- Internet Archive ----
    if len(got) < 2:
        try:
            docs = ia_search(ia_q)
            for doc in docs[:4]:
                ident = doc.get("identifier")
                title = (doc.get("title") or "")
                if not any(k in (title.lower() + " " + ident.lower()) for k in kws):
                    continue
                fname = ia_pick_file(ident)
                if not fname:
                    continue
                url = f"https://archive.org/download/{ident}/{urllib.parse.quote(fname)}"
                name = "IA_" + re.sub(r"[^A-Za-z0-9]+", "_", ident)[:40] + os.path.splitext(fname)[1]
                path = os.path.join(d, name)
                size, err = dl(url, path)
                if size:
                    meta = {"shot": sid, "source": "Internet Archive", "identifier": ident,
                            "title": title, "file": fname, "url": url, "bytes": size,
                            "license": "见 archive.org 条目(多为PD)", "note": note}
                    json.dump(meta, open(os.path.splitext(path)[0] + ".json", "w", encoding="utf-8"),
                              ensure_ascii=False, indent=2)
                    got.append(name)
                    print(f"[{sid}] IA OK {name} {size//1024}KB")
                    break
                else:
                    print(f"[{sid}] IA skip {ident}: {err}")
        except Exception as e:
            print(f"[{sid}] IA error: {e}")
    return sid, got

order = ["S2", "S3", "S5", "S7", "S1", "S4", "S6"]  # 优先进度最缺的
with ThreadPoolExecutor(max_workers=4) as ex:
    futs = {ex.submit(do_shot, s): s for s in order}
    for fu in as_completed(futs):
        try:
            sid, got = fu.result()
            results.append({"shot": sid, "files": got})
        except Exception as e:
            print("shot task error:", e)

print("SUMMARY")
for r in sorted(results, key=lambda x: x["shot"]):
    print(r["shot"], r["files"])
