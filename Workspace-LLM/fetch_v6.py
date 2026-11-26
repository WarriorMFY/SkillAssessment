# -*- coding: utf-8 -*-
"""v6: S1深度扫描(找月面行走段) + S7/S5 最后补检"""
import glob, json, os, re, subprocess, time
import urllib.request, urllib.parse

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
OUT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"
UA = {"User-Agent": "Mozilla/5.0 (research; exam-fetch/6.0)"}

# ---------- 1) S1 深度扫描: 每4s抽1帧拼大图 ----------
s1 = os.path.join(OUT, "S1", "WC_Apollo_17_EVA_NASA_webm.webm")
scan_dir = os.path.join(OUT, "_sheets", "S1_scan")
os.makedirs(scan_dir, exist_ok=True)
subprocess.run([FF, "-y", "-i", s1, "-vf", "fps=1/4,scale=160:-2", os.path.join(scan_dir, "s_%04d.jpg")],
               capture_output=True)
frames = sorted(glob.glob(os.path.join(scan_dir, "s_*.jpg")))
print(f"S1 scan frames: {len(frames)} (每帧=4s)")
from PIL import Image, ImageDraw, ImageFont
FONT = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 14)
cols = 16
tiles = []
for i, fp in enumerate(frames):
    im = Image.open(fp).convert("RGB")
    d = ImageDraw.Draw(im)
    d.text((2, 2), f"{i*4}s", font=FONT, fill=(255, 255, 0))
    tiles.append(im)
W, H = tiles[0].size
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * H), (0, 0, 0))
for i, im in enumerate(tiles):
    sheet.paste(im, ((i % cols) * W, (i // cols) * H))
sp = os.path.join(OUT, "_sheets", "S1_deepscan_4s.jpg")
sheet.save(sp, quality=80)
print("S1 deepscan sheet:", sp)

# ---------- 2) Commons 补检 S7/S5 ----------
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

def get_json(u):
    return json.loads(get(u).decode("utf-8"))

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

def grab(sid, q, req_kws, forbid_kws, note):
    d = os.path.join(OUT, sid); os.makedirs(d, exist_ok=True)
    try:
        items = commons_list(q)
        print(f"[{sid}] WC '{q}' -> {len(items)}")
        for it in items:
            t = it["t"].lower()
            if req_kws and not any(k in t for k in req_kws): continue
            if any(f in t for f in forbid_kws): continue
            if it["s"] < 1_000_000 or it["s"] > 150*1024*1024: continue
            if it["w"] < 640: continue
            name = "WC_" + re.sub(r"[^A-Za-z0-9]+", "_", it["t"].replace("File:", ""))[:64] + ".webm"
            path = os.path.join(d, name)
            size, err = dl(it["u"], path)
            if not size:
                print(f"  skip {it['t']}: {err}"); continue
            meta = {"shot": sid, "source": "Wikimedia Commons", "title": it["t"], "w": it["w"],
                    "h": it["h"], "bytes": size, "url": it["u"], "note": note,
                    "license": "见 Commons 页面",
                    "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(it["t"].replace("File:", ""))}
            json.dump(meta, open(os.path.splitext(path)[0] + ".json", "w", encoding="utf-8"),
                      ensure_ascii=False, indent=2)
            print(f"  OK {name} {size//1024}KB {it['w']}x{it['h']}")
            return True
    except Exception as e:
        print(f"[{sid}] '{q}' err {e}")
    return False

grab("S7", "Saturn V launch liftoff", ["saturn", "launch"], ["animation", "prep", "preparativos"],
     "B级:点火升空等效(去型号/去标)")
grab("S7", "rocket launch slow motion", ["launch"], ["animation"], "B级:点火升空等效")
grab("S5", "ISS silhouette moon", ["silhouette", "transit"], ["animation"], "C级:剪影元素")
print("v6 done")
