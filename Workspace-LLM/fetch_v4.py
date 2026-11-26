# -*- coding: utf-8 -*-
"""补检 v4: S1/S2/S7(+S5备选) 定向检索, 限速礼貌抓取"""
import json, os, re, time
import urllib.request, urllib.parse

OUT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"
UA = {"User-Agent": "Mozilla/5.0 (research; exam-fetch/4.0)"}

def get(url, timeout=40, retries=3):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            last = e
            if "429" in str(e):
                time.sleep(6 * (i + 1))
            else:
                time.sleep(2)
    raise last

def get_json(url, timeout=40):
    return json.loads(get(url, timeout).decode("utf-8"))

def dl(url, path, timeout=180, max_mb=180):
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

def commons_search(q, limit=10):
    time.sleep(2)
    api = ("https://commons.wikimedia.org/w/api.php?action=query&format=json"
           "&generator=search&gsrnamespace=6&gsrlimit=%d&gsrsearch=%s"
           "&prop=imageinfo&iiprop=url|size|mime" % (limit, urllib.parse.quote(q + " filetype:video")))
    js = get_json(api)
    out = []
    for p in (js.get("query", {}).get("pages", {}) or {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii or not str(ii.get("mime", "")).startswith("video/"):
            continue
        out.append({"title": p.get("title", ""), "url": ii.get("url"),
                    "w": ii.get("width") or 0, "h": ii.get("height") or 0,
                    "size": ii.get("size") or 0})
    return out

def ia_search(q, rows=8):
    time.sleep(2)
    api = ("https://archive.org/advancedsearch.php?q=%s+AND+mediatype%%3Amovies"
           "&fl%%5B%%5D=identifier&fl%%5B%%5D=title&rows=%d&output=json"
           % (urllib.parse.quote(str(q)), rows))
    js = get_json(api)
    return (js.get("response", {}) or {}).get("docs", []) or []

def ia_pick_file(identifier):
    md = get_json(f"https://archive.org/metadata/{urllib.parse.quote(str(identifier))}")
    best = None
    for f in md.get("files", []) or []:
        name = str(f.get("name", "")); fmt = str(f.get("format", "")).lower()
        try: sz = int(f.get("size", 0))
        except: sz = 0
        if sz <= 0 or sz > 180 * 1024 * 1024: continue
        pri = 0 if (name.lower().endswith(".mp4") and ("h.264" in fmt or "mpeg4" in fmt)) else \
              1 if name.lower().endswith((".mpg", ".mpeg", ".avi", ".webm", ".ogv")) else 9
        if pri < 9 and (best is None or pri < best[0]):
            best = (pri, name)
    return best[1] if best else None

# sid: (commons queries, require_all_any[required kws], forbid kws, ia queries, note)
JOBS = {
    "S1": ([ "Apollo 17 lunar surface EVA", "Apollo 16 moonwalk"], ["apollo"], ["animation"],
           ["apollo 17 lunar surface"], "B级:月面行走背影等效(后期加带环行星)"),
    "S2": ([ "Earth timelapse International Space Station", "ISS Earth views sunrise"], ["earth"], ["mars", "animation"],
           ["earth views from space station"], "A级:轨道日出/晨昏线"),
    "S7": ([ "Apollo 11 launch", "Saturn V liftoff"], [], ["animation", "rollout"],
           ["apollo 11 launch"], "B级:点火升空等效(去型号)"),
    "S5": ([ "Earth sunset from ISS", "sunset seen from space station"], ["sunset"], ["animation"],
           ["sunset earth orbit"], "A级补充:轨道日落"),
}

for sid, (cqs, req, forbid, iaqs, note) in JOBS.items():
    d = os.path.join(OUT, sid); os.makedirs(d, exist_ok=True)
    got = False
    for q in cqs:
        try:
            items = commons_search(q)
            print(f"[{sid}] WC '{q}' -> {len(items)}")
            for it in items:
                t = it["title"].lower()
                if any(f in t for f in forbid): continue
                if req and not any(r in t for r in req): continue
                if it["size"] < 1_000_000 or it["size"] > 180 * 1024 * 1024: continue
                if it["w"] < 640: continue
                name = "WC_" + re.sub(r"[^A-Za-z0-9]+", "_", it["title"].replace("File:", "")).strip("_")[:64]
                name = name + (".webm")
                path = os.path.join(d, name)
                size, err = dl(it["url"], path)
                if not size:
                    print(f"  skip {it['title']}: {err}"); continue
                meta = {"shot": sid, "source": "Wikimedia Commons", "title": it["title"],
                        "url": it["url"], "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(it["title"].replace("File:", "")),
                        "w": it["w"], "h": it["h"], "bytes": size, "note": note,
                        "license": "见 Commons 页面"}
                json.dump(meta, open(os.path.splitext(path)[0] + ".json", "w", encoding="utf-8"),
                          ensure_ascii=False, indent=2)
                print(f"  OK {name} {size//1024}KB {it['w']}x{it['h']}")
                got = True
                break
        except Exception as e:
            print(f"[{sid}] WC '{q}' error: {e}")
        if got: break
    if not got:
        for q in iaqs:
            try:
                docs = ia_search(q)
                print(f"[{sid}] IA '{q}' -> {len(docs)}")
                for doc in docs[:5]:
                    ident = str(doc.get("identifier") or "")
                    if not ident: continue
                    fname = ia_pick_file(ident)
                    if not fname: continue
                    url = f"https://archive.org/download/{urllib.parse.quote(ident)}/{urllib.parse.quote(fname)}"
                    name = "IA_" + re.sub(r"[^A-Za-z0-9]+", "_", ident)[:42] + os.path.splitext(fname)[1]
                    path = os.path.join(d, name)
                    size, err = dl(url, path)
                    if not size:
                        print(f"  skip {ident}: {err}"); continue
                    meta = {"shot": sid, "source": "Internet Archive", "identifier": ident,
                            "title": str(doc.get("title") or ""), "file": fname, "url": url,
                            "bytes": size, "note": note, "license": "见 archive.org 条目"}
                    json.dump(meta, open(os.path.splitext(path)[0] + ".json", "w", encoding="utf-8"),
                              ensure_ascii=False, indent=2)
                    print(f"  OK IA {name} {size//1024}KB")
                    got = True
                    break
            except Exception as e:
                print(f"[{sid}] IA '{q}' error: {e}")
            if got: break
    if not got:
        print(f"[{sid}] NONE FOUND")

print("v4 done")
