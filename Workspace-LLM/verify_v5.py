# -*- coding: utf-8 -*-
"""全候选多帧核验: 探测时长/分辨率, 抽取 10%/50%/90% 三帧拼图"""
import glob, os, re, subprocess

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
OUT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"
SHEETS = os.path.join(OUT, "_sheets")
os.makedirs(SHEETS, exist_ok=True)

def probe(f):
    r = subprocess.run([FF, "-hide_banner", "-i", f], capture_output=True, text=True,
                       encoding="utf-8", errors="ignore")
    err = r.stderr
    d = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", err)
    v = re.search(r"Video: .*?(\d{2,4}x\d{2,4})", err)
    dur = (int(d.group(1))*3600 + int(d.group(2))*60 + float(d.group(3))) if d else 0
    return dur, (v.group(1) if v else "?")

rows = []
vids = [p for p in glob.glob(os.path.join(OUT, "S*", "*.*"))
        if p.lower().endswith((".mp4", ".webm", ".ogv", ".mpg", ".mpeg", ".avi"))]
for v in sorted(vids):
    sid = os.path.basename(os.path.dirname(v))
    base = os.path.splitext(os.path.basename(v))[0]
    dur, res = probe(v)
    if dur <= 0:
        rows.append((sid, base, "INVALID", res, "")); continue
    thumbs = []
    for tag, frac in (("a", 0.10), ("b", 0.50), ("c", 0.90)):
        tp = os.path.join(SHEETS, f"{sid}_{base[:24]}_{tag}.jpg")
        subprocess.run([FF, "-y", "-ss", f"{dur*frac:.2f}", "-i", v, "-frames:v", "1",
                        "-vf", "scale=426:-2", tp], capture_output=True)
        thumbs.append(tp)
    # 拼图
    from PIL import Image, ImageDraw, ImageFont
    FONT = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 16)
    ims = []
    for tag, frac, tp in zip("abc", (0.10, 0.50, 0.90), thumbs):
        if os.path.exists(tp):
            im = Image.open(tp).convert("RGB")
        else:
            im = Image.new("RGB", (426, 240), (40, 0, 0))
        ims.append(im)
    W = sum(i.width for i in ims) + 8 * 2
    H = max(i.height for i in ims) + 26
    sheet = Image.new("RGB", (W, H), (15, 15, 15))
    d = ImageDraw.Draw(sheet)
    d.text((4, 3), f"{sid} | {base[:60]} | {dur:.1f}s | {res}", font=FONT, fill=(255, 230, 80))
    x = 0
    for im in ims:
        sheet.paste(im, (x, 26)); x += im.width + 8
    sp = os.path.join(SHEETS, f"{sid}_{base[:40]}.jpg")
    sheet.save(sp, quality=88)
    rows.append((sid, base, f"{dur:.1f}s", res, os.path.basename(sp)))

print("SID | file | dur | res | sheet")
for r_ in rows:
    print(" | ".join(map(str, r_)))
