# -*- coding: utf-8 -*-
"""参考帧 vs 候选 对照总图 + archive_index.csv"""
import csv, glob, os, re, subprocess
from PIL import Image, ImageDraw, ImageFont

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
ROOT = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单"
ARCH = os.path.join(ROOT, "archive")
SHEETS = os.path.join(ARCH, "_sheets")
REF = os.path.join(ROOT, "ref_frames")
FONT = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 18)
FONT_S = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 14)

BEST = {
    "S1": ("_preview/S1_preview.mp4", "NASA Apollo11 montage | B- | 月面行走广角·异星化后可用", 2),
    "S2": ("_preview/S2_preview.mp4", "Commons Earth+太阳翼延时 1080p | A- | 加耀斑即达参考", 1),
    "S3": ("_preview/S3_preview.mp4", "Commons 飓风Erin 1080p | A- | 海洋云系高度接近", 1),
    "S4": ("_preview/S4_preview.mp4", "Commons 真实舱外 720p | B+ | 贴国旗基底", 1),
    "S5": ("_preview/S5_preview.mp4", "Commons Gerst剪影+银河 1080p | B | 剪影×微光(已裁角标)", 2),
    "S6": ("_preview/S6_preview.mp4", "Commons 试车台蒸汽 1080p | B | 白天转夜景", 2),
    "S7": ("_preview/S7_preview.mp4", "Commons Artemis II 4K | A- | 去标题板/标识", 3),
}

def frame_of(mp4, t, out):
    subprocess.run([FF, "-y", "-ss", str(t), "-i", mp4, "-frames:v", "1", "-vf", "scale=420:-2", out], capture_output=True)
    return out if os.path.exists(out) else None

rows = []
for sid, (rel, label, tsec) in BEST.items():
    ref = os.path.join(REF, f"{sid}.jpg")
    cand = frame_of(os.path.join(ARCH, rel), tsec, os.path.join(SHEETS, f"cmp_{sid}.jpg"))
    if not (os.path.exists(ref) and cand):
        print("skip", sid); continue
    rows.append((sid, ref, cand, label))

W = 420 * 2 + 24
rowH = 260
board = Image.new("RGB", (W, rowH * len(rows) + 10), (12, 12, 12))
d = ImageDraw.Draw(board)
y = 6
for sid, ref, cand, label in rows:
    imr = Image.open(ref).convert("RGB"); imc = Image.open(cand).convert("RGB")
    imr.thumbnail((420, 236)); imc.thumbnail((420, 236))
    board.paste(imr, (8, y + 20))
    board.paste(imc, (8 + 420 + 8, y + 20))
    d.text((8, y), f"{sid}  参考帧", font=FONT_S, fill=(120, 220, 255))
    txt = f"{sid}  最佳候选 ｜ {label}"
    while d.textlength(txt, font=FONT_S) > 412 and len(txt) > 4:
        txt = txt[:-1]
    if txt != f"{sid}  最佳候选 ｜ {label}":
        txt = txt[:-1] + "…"
    d.text((8 + 428, y), txt, font=FONT_S, fill=(120, 255, 150))
    y += rowH
board.save(os.path.join(SHEETS, "shot_match_board.jpg"), quality=86)
print("board saved", len(rows), "rows")

# ---------- archive_index.csv ----------
def probe(f):
    r = subprocess.run([FF, "-hide_banner", "-i", f], capture_output=True, text=True,
                       encoding="utf-8", errors="ignore")
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", r.stderr)
    v = re.search(r"Video: .*?(\d{2,4}x\d{2,4})", r.stderr)
    dur = int(m.group(1))*3600+int(m.group(2))*60+float(m.group(3)) if m else 0
    return dur, (v.group(1) if v else "?")

GRADES = {
    "NASA_Apollo_11_moonwalk_montage_720p": ("B-", "S1最佳;取100-106s"),
    "WC_Earth_solar_array_timelapse_webm": ("A-", "S2最佳;加耀斑"),
    "WC_Hurricane_Erin": ("A-", "S3最佳"),
    "WC_Russian_Spacewalk_56": ("B+", "S4最佳真实舱外"),
    "jsc2020m001420_Russian_Spacewalk_47_Animation": ("B", "S4次选CG"),
    "WC_Gerst_Earth_Timelapses": ("B", "S5最佳;剪影+星空,裁顶8%去角标"),
    "WC_ISS_Lunar_Transit": ("C", "S5剪影元素(副)"),
    "WC_ISS_Solar_Transit": ("C", "S5剪影元素"),
    "WC_Rainbows_and_rocket_engine": ("B", "S6最佳;白天转夜"),
    "WC_Artemis_II_High_Speed": ("A-", "S7最佳4K"),
    "WC_PIA26203": ("C", "火星地平线;可转S1环境"),
    "WC_Apollo_17_EVA_NASA": ("C", "舱口特写为主;排除"),
    "Apollo 15 Never Been": ("C", "航拍发射场;B-roll"),
    "GSFC_20171211": ("C", "访谈;排除"),
    "ksc_071005": ("C", "访谈节目;排除"),
    "ksc_040805": ("C", "整期节目;排除"),
    "JPL-20231122": ("C", "火星报告节目;排除"),
    "art002m1200912237": ("C", "舷窗视角;排除"),
    "Archivo_1969": ("C", "黑白档案+台标;排除"),
}

out_csv = os.path.join(ARCH, "archive_index.csv")
with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["镜号", "文件", "分辨率", "时长s", "体积MB", "评级", "备注", "来源"])
    for p in sorted(glob.glob(os.path.join(ARCH, "S*", "*.*"))):
        if not p.lower().endswith((".mp4", ".webm", ".ogv", ".mpg", ".mpeg", ".avi")):
            continue
        sid = os.path.basename(os.path.dirname(p))
        base = os.path.splitext(os.path.basename(p))[0]
        dur, res = probe(p)
        grade, note = ("?", "")
        for k, (g, n) in GRADES.items():
            if k.lower() in base.lower():
                grade, note = g, n; break
        src = "Commons" if base.startswith("WC_") else ("NASA" if base.startswith("NASA_") else
              ("IA" if base.startswith("IA_") else "NASA-API"))
        w.writerow([sid, os.path.basename(p), res, f"{dur:.1f}", f"{os.path.getsize(p)/1048576:.1f}", grade, note, src])
    # 本地预剪与 2.39 遮幅版
    for p in sorted(glob.glob(os.path.join(ARCH, "_preview", "*.mp4"))) + \
             sorted(glob.glob(os.path.join(ARCH, "_preview", "_239", "*.mp4"))):
        base = os.path.splitext(os.path.basename(p))[0]
        sid = base.split("_")[0]
        dur, res = probe(p)
        kind = "2.39遮幅版" if "_239" in p else "预剪样片"
        w.writerow([sid, os.path.basename(p), res, f"{dur:.2f}", f"{os.path.getsize(p)/1048576:.1f}", "G", kind, "本地产物"])
print("csv saved", out_csv)
