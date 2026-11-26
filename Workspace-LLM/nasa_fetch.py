# -*- coding: utf-8 -*-
"""Exam-002 续:按需求表从 NASA Image and Video Library 检索并归档素材
对每个镜号:搜索→取候选→下载视频(preview/small 优先)+缩略图+元数据JSON
"""
import json, os, re, time
import urllib.request, urllib.parse

BASE = "https://images-api.nasa.gov"
OUT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"
os.makedirs(OUT, exist_ok=True)

# 镜号 → (检索词列表, 归档说明)
PLAN = {
    "S1": (["apollo astronaut walking lunar surface", "astronaut moonwalk apollo"], "B/C级:月球行走实拍可作异星荒原背影等效(需后期加行星)"),
    "S2": (["earth horizon sunrise space station", "earth views sunrise iss"], "A级目标:轨道日出+晨昏线"),
    "S3": (["earth views ocean clouds space station", "pacific ocean from space station"], "A级目标:轨道俯视海洋云系"),
    "S4": (["space station exterior flyaround", "iss exterior spacewalk"], "B级基底:ISS舱外(后期贴国旗)"),
    "S5": (["sunset from space station earth horizon", "earth limb sunset iss"], "A级目标:轨道日落剪影背景"),
    "S6": (["rocket engines launch pad", "shuttle launch pad night"], "B级:塔架/发动机等效"),
    "S7": (["rocket liftoff launch", "artemis launch liftoff"], "B级:点火升空等效(去型号)"),
}

def get_json(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 exam"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))

def download(url, path, timeout=45, max_mb=60):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 exam"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        size = int(r.headers.get("Content-Length") or 0)
        if size > max_mb * 1024 * 1024:
            return False, f"skip {size//1048576}MB"
        with open(path, "wb") as f:
            while True:
                chunk = r.read(1 << 16)
                if not chunk:
                    break
                f.write(chunk)
    return True, os.path.getsize(path)

manifest = []
for sid, (queries, note) in PLAN.items():
    d = os.path.join(OUT, sid)
    os.makedirs(d, exist_ok=True)
    done = False
    for q in queries:
        if done:
            break
        try:
            url = f"{BASE}/search?q={urllib.parse.quote(q)}&media_type=video&page_size=6"
            js = get_json(url)
            items = js.get("collection", {}).get("items", [])
            print(f"[{sid}] query='{q}' -> {len(items)} items")
            for it in items[:3]:
                data = it["data"][0]
                nid = data.get("nasa_id")
                try:
                    assets = get_json(f"{BASE}/asset/{urllib.parse.quote(nid)}")
                    files = assets.get("collection", {}).get("items", [])
                except Exception as e:
                    print(f"  [{sid}] asset fail {nid}: {e}")
                    continue
                hrefs = [f.get("href", "") for f in files]
                # 优先小体积预览
                pick = None
                for pref in ("~small.mp4", "~preview.mp4", "~mobile.mp4", "~orig.mp4", ".mp4"):
                    for h in hrefs:
                        if h.endswith(".mp4") and pref in h:
                            pick = h
                            break
                    if pick:
                        break
                if not pick:
                    for h in hrefs:
                        if h.endswith(".mp4"):
                            pick = h
                            break
                if not pick:
                    continue
                vpath = os.path.join(d, f"{nid}.mp4")
                ok, info = download(pick, vpath)
                if not ok:
                    print(f"  [{sid}] {nid}: {info}")
                    continue
                # 缩略图
                thumb = None
                for h in hrefs:
                    if h.endswith(".jpg") and "thumb" in h:
                        thumb = h
                        break
                if thumb:
                    try:
                        download(thumb, os.path.join(d, f"{nid}_thumb.jpg"), timeout=30, max_mb=10)
                    except Exception:
                        pass
                meta = {
                    "shot": sid, "nasa_id": nid, "title": data.get("title"),
                    "date_created": data.get("date_created"), "center": data.get("center"),
                    "description": (data.get("description") or "")[:800],
                    "nasa_url": f"https://images.nasa.gov/details/{nid}",
                    "video_file": vpath, "video_url": pick, "bytes": info,
                    "note": note,
                }
                with open(os.path.join(d, f"{nid}.json"), "w", encoding="utf-8") as f:
                    json.dump(meta, f, ensure_ascii=False, indent=2)
                manifest.append(meta)
                print(f"  [{sid}] OK {nid} {info//1024}KB")
                done = True
                break
        except Exception as e:
            print(f"[{sid}] query '{q}' error: {e}")

with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
print("DONE", len(manifest))
