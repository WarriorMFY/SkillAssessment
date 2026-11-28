# -*- coding: utf-8 -*-
"""直接走 B 站 web API 取 playurl，再用 curl 下载视频/音频流（参考 Exam-001 的 DASH 方案）"""
import json, subprocess, sys, urllib.request

BVID = "BV18NF9zUEq3"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
HDR = {"User-Agent": UA, "Referer": "https://www.bilibili.com/video/" + BVID}
OUT = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-006-星河追梦前30s成片复刻\Test-001\_work"

def get(url):
    req = urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))

view = get("https://api.bilibili.com/x/web-interface/view?bvid=" + BVID)
if view.get("code") != 0:
    print("VIEW_FAIL", view.get("code"), view.get("message")); sys.exit(1)
v = view["data"]
cid = v["pages"][0]["cid"]
dur = v["pages"][0]["duration"]
print("CID", cid, "DUR", dur, "TITLE", v["title"][:40])

pu = get("https://api.bilibili.com/x/player/playurl?bvid=%s&cid=%s&qn=64&fnval=4048&fnver=0&fourk=1" % (BVID, cid))
open(OUT + r"\playurl.json", "w", encoding="utf-8").write(json.dumps(pu, ensure_ascii=False, indent=1))
if pu.get("code") != 0:
    print("PLAYURL_FAIL", pu.get("code"), pu.get("message")); sys.exit(1)
dash = pu["data"].get("dash")
if not dash:
    print("NO_DASH"); sys.exit(1)

vids = dash.get("video", [])
auds = dash.get("audio", [])
def pick_v():
    cand = [s for s in vids if s.get("id") in (64, 32, 16)]
    if not cand: cand = vids
    cand.sort(key=lambda s: (s.get("id"), s.get("bandwidth")))
    return cand[-1]
sv = pick_v()
sa = max(auds, key=lambda s: s.get("bandwidth"))
print("VIDEO id=%s codecs=%s %sx%s bw=%s" % (sv["id"], sv.get("codecs"), sv.get("width"), sv.get("height"), sv.get("bandwidth")))
print("AUDIO id=%s codecs=%s bw=%s" % (sa["id"], sa.get("codecs"), sa.get("bandwidth")))

def curl(url, dst, rng=None):
    cmd = ["curl.exe", "-s", "-L", "--fail", "--max-time", "300",
           "-A", UA, "-H", "Referer: https://www.bilibili.com/video/" + BVID,
           "-e", "https://www.bilibili.com/video/" + BVID]
    if rng: cmd += ["-r", rng]
    cmd += [url, "-o", dst]
    subprocess.call(cmd)
    import os
    return os.path.exists(dst) and os.path.getsize(dst) > 100000

if not curl(sv["baseUrl"], OUT + r"\orig_v.m4s"):
    # 换备用地址
    for u in sv.get("backupUrl", []):
        if curl(u, OUT + r"\orig_v.m4s"): break
if not curl(sa["baseUrl"], OUT + r"\orig_a.m4s"):
    for u in sa.get("backupUrl", []):
        if curl(u, OUT + r"\orig_a.m4s"): break
print("DONE")
