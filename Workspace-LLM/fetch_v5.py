# -*- coding: utf-8 -*-
"""v5: S1/S5 最后补检 - Commons放宽 + NASA API 标题过滤"""
import json, os, re, time
import urllib.request, urllib.parse

OUT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"
UA = {"User-Agent": "Mozilla/5.0 (research; exam-fetch/5.0)"}

def get(url, timeout=35, retries=2):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            last = e; time.sleep(4)
    raise last

def get_json(url, timeout=35):
    return json.loads(get(url, timeout).decode("utf-8"))

def dl(url, path, timeout=180, max_mb=150):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        size = int(r.headers.get("Content-Length") or 0)
        if size > max_mb * 1024 * 1024:
            return None, f"too big {size//1048576}MB"
        with open(path, "wb") as f:
            while True:
                b = r.read(1 << 16)
                if not b: break
                f.write(b)
    return os.path.getsize(path), None

def commons_list(q, limit=12):
    time.sleep(1.5)
    api = ("https://commons.wikimedia.org/w/api.php?action=query&format=json"
           "&generator=search&gsrnamespace=6&gsrlimit=%d&gsrsearch=%s"
           "&prop=imageinfo&iiprop=url|size|mime" % (limit, urllib.parse.quote(q + " filetype:video")))
    js = get_json(api)
    res = []
    for p in (js.get("query", {}).get("pages", {}) or {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        if ii and str(ii.get("mime", "")).startswith("video/"):
            res.append({"t": p.get("title", ""), "u": ii.get("url"), "w": ii.get("width") or 0,
                        "h": ii.get("height") or 0, "s": ii.get("size") or 0})
    return res

def save(sid, name, meta, data_path, url):
    size, err = dl(url, data_path)
    if not size:
        print(f"  dl skip {name}: {err}"); return False
    meta.update({"shot": sid, "bytes": size, "url": url,
                 "page": meta.get("page", url)})
    json.dump(meta, open(os.path.splitext(data_path)[0] + ".json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(f"  OK {name} {size//1024}KB")
    return True

# ---------- S1: Commons 放宽 ----------
sid = "S1"
d = os.path.join(OUT, sid); os.makedirs(d, exist_ok=True)
for q in ["Apollo 17 EVA", "Apollo 16 EVA", "astronaut lunar surface"]:
    try:
        items = commons_list(q)
        print(f"[S1] WC '{q}' -> {[ (i['t'], i['w'], i['h'], i['s']//1024) for i in items[:4] ]}")
        for it in items:
            t = it["t"].lower()
            if "apollo" not in t and "lunar" not in t: continue
            if it["s"] < 300_000 or it["s"] > 150*1024*1024: continue
            if it["w"] < 480: continue
            name = "WC_" + re.sub(r"[^A-Za-z0-9]+", "_", it["t"].replace("File:", ""))[:64] + ".webm"
            meta = {"source": "Wikimedia Commons", "title": it["t"], "w": it["w"], "h": it["h"],
                    "license": "见 Commons 页面",
                    "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(it["t"].replace("File:", "")),
                    "note": "B级:月面行走背影等效(后期加带环行星)"}
            if save(sid, name, meta, os.path.join(d, name), it["u"]):
                break
        else:
            continue
        break
    except Exception as e:
        print(f"[S1] '{q}' err {e}")

# ---------- S1/S5: NASA API ----------
def nasa_try(sid, queries, title_any, forbid=("interview","briefing","program","tv","episode","talk","ceremony"), note=""):
    d = os.path.join(OUT, sid); os.makedirs(d, exist_ok=True)
    for q in queries:
        try:
            js = get_json(f"https://images-api.nasa.gov/search?q={urllib.parse.quote(q)}&media_type=video&page_size=20")
            items = js.get("collection", {}).get("items", [])
            print(f"[{sid}] NASA '{q}' -> {len(items)}")
            for it in items:
                data = it["data"][0]
                title = (data.get("title") or "").lower()
                if title_any and not any(k in title for k in title_any): continue
                if any(f in title for f in forbid): continue
                nid = data.get("nasa_id")
                try:
                    files = get_json(f"https://images-api.nasa.gov/asset/{urllib.parse.quote(str(nid))}").get("collection", {}).get("items", [])
                except Exception:
                    continue
                hrefs = [f.get("href","") for f in files]
                pick = None
                for pref in ("~small.mp4","~preview.mp4","~mobile.mp4","~orig.mp4"):
                    pick = next((h for h in hrefs if h.endswith(".mp4") and pref in h), None)
                    if pick: break
                if not pick:
                    pick = next((h for h in hrefs if h.endswith(".mp4")), None)
                if not pick: continue
                name = "NASA_" + re.sub(r"[^A-Za-z0-9]+", "_", str(nid))[:50] + os.path.splitext(pick)[1]
                meta = {"source": "NASA Image and Video Library", "title": data.get("title"),
                        "nasa_id": nid, "date": data.get("date_created"),
                        "license": "NASA Public Domain (须署名)",
                        "page": f"https://images.nasa.gov/details/{nid}", "note": note}
                if save(sid, name, meta, os.path.join(d, name), pick):
                    return True
        except Exception as e:
            print(f"[{sid}] NASA '{q}' err {e}")
    return False

if not any(f.startswith("WC_") for f in os.listdir(os.path.join(OUT,"S1")) if f.endswith((".webm",".mp4"))):
    nasa_try("S1", ["apollo lunar surface", "apollo 17 eva moonwalk"], ["apollo"],
             note="B级:月面行走背影等效")

if not any(f.startswith(("WC_","NASA_")) for f in os.listdir(os.path.join(OUT,"S5")) if f.endswith((".webm",".mp4")) and "Solar" not in f):
    nasa_try("S5", ["earth horizon sunrise", "sunset earth horizon ISS", "earth views sunrise"], ["sunrise","sunset","horizon"],
             note="A级补充:轨道日落/晨昏线")

print("v5 done")
