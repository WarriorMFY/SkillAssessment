# -*- coding: utf-8 -*-
"""归档素材技术校验:时长/分辨率/首帧截图"""
import glob, os, re, subprocess

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
OUT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"

rows = []
for mp4 in sorted(glob.glob(os.path.join(OUT, "S*", "*.mp4"))):
    r = subprocess.run([FF, "-hide_banner", "-i", mp4], capture_output=True, text=True, encoding="utf-8", errors="ignore")
    err = r.stderr
    dur = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", err)
    res = re.search(r"Video: .*?(\d{2,4}x\d{2,4})", err)
    d = f"{int(dur.group(1))*3600+int(dur.group(2))*60+float(dur.group(3)):.1f}s" if dur else "?"
    v = res.group(1) if res else "?"
    thumb = os.path.splitext(mp4)[0] + "_frame.jpg"
    subprocess.run([FF, "-y", "-ss", "1", "-i", mp4, "-frames:v", "1", "-vf", "scale=480:-2", thumb],
                   capture_output=True)
    rows.append((os.path.relpath(mp4, OUT), d, v, os.path.getsize(mp4)//1024, os.path.exists(thumb)))
for r_ in rows:
    print(" | ".join(map(str, r_)))
