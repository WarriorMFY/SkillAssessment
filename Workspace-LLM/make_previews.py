# -*- coding: utf-8 -*-
"""生成 7 镜预剪辑: 各取最优 4-6s 转 x264, 输出 archive/_preview/Sn_preview.mp4"""
import os, subprocess

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
OUT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"
PRE = os.path.join(OUT, "_preview")
os.makedirs(PRE, exist_ok=True)

JOBS = [
    ("S1", "S1/NASA_Apollo_11_moonwalk_montage_720p.mp4", 100, 6, "月面行走广角(宇航员+登月舱,需重构异星环境)"),
    ("S2", "S2/WC_Earth_solar_array_timelapse_webm.webm", 0, 4, "地球临边+太阳翼延时(耀斑后期合成)"),
    ("S3", "S3/WC_Hurricane_Erin_Seen_From_International_Space_Station_8_19_20.webm", 30, 4, "飓风云系俯瞰"),
    ("S4", "S4/WC_Russian_Spacewalk_56_Nov_23_2022_jsc2022m000274_Russian_Spac.webm", 100, 4, "真实舱外(后期贴国旗)"),
    ("S5", "S5/WC_ISS_Lunar_Transit_NHQ201903160004_webm.webm", 0, 3.5, "ISS凌月剪影(元素参考)"),
    ("S6", "S6/WC_Rainbows_and_rocket_engine_webm.webm", 60, 4, "试车台蒸汽(白天转夜景)"),
    ("S7", "S7/WC_Artemis_II_High_Speed_Launch_Imagery_KSC_20260401_MH_CSH01_0001_.webm", 30, 6, "4K点火升空+烟云(裁掉标题板)"),
]

for sid, rel, ss, dur, note in JOBS:
    src = os.path.join(OUT, rel)
    dst = os.path.join(PRE, f"{sid}_preview.mp4")
    cmd = [FF, "-y", "-ss", str(ss), "-i", src, "-t", str(dur),
           "-vf", "scale=-2:min(1080\\,ih)", "-c:v", "libx264", "-preset", "medium",
           "-crf", "18", "-pix_fmt", "yuv420p", "-an", dst]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    ok = os.path.exists(dst) and os.path.getsize(dst) > 10000
    print(f"{sid} {'OK' if ok else 'FAIL'} {os.path.getsize(dst)//1024 if ok else 0}KB  [{ss}s+{dur}s] {note}")
    if not ok:
        print(r.stderr[-400:])
print("done", PRE)
