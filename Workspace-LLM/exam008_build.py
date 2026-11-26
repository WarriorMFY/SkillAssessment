# -*- coding: utf-8 -*-
import os, subprocess, json, csv, shutil
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
BASE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(BASE, "exam008")
OUT = os.path.join(W, "deliver")
for sub in ("clips", "frames"):
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    for f in os.listdir(os.path.join(OUT, sub)):
        os.remove(os.path.join(OUT, sub, f))

# 原片前10s逐镜规格（30fps 帧网格，源自 Exam-001 逐帧检测）
shots = [
    dict(id="S1", start=0.000, dur=0.100, frames=3, desc="片头标题「星河追梦」荒漠星球+航天员+书法字", bv="", in_t=None, note="原片自制片头包装，素材源（新华网空间）无对应画面，未提取"),
    dict(id="S2", start=0.100, dur=3.233, frames=97, desc="轨道日出：太阳耀斑贴地平线，飞行器/空间站剪影掠过", bv="BV1S34y1Y7Lf", in_t=5.600, note="同源级别匹配：地球临边日出+太阳耀斑+空间站剪影"),
    dict(id="S3", start=3.333, dur=1.000, frames=30, desc="蓝色地球特写，云系与空间站亮点", bv="BV1RAJ16iE29", in_t=30.000, note="等效匹配：舷窗第一视角地球云海，含舱窗框/太阳翼，非原片同源"),
    dict(id="S4", start=4.333, dur=0.967, frames=29, desc="空间站舱体外景（中国国旗），地球背景，缓慢漂移", bv="BV1y8411G7PN", in_t=91.000, note="等效匹配：对接飞船/舱段+太阳翼+地球云海（原片可见国旗，本段无旗）"),
    dict(id="S5", start=5.300, dur=1.567, frames=47, desc="空间站T字剪影+地球日落余晖，尾段淡出", bv="BV1y8411G7PN", in_t=95.000, note="等效匹配：T字构型全站+地球，原片为日落剪影、本段为日照面"),
    dict(id="S6", start=6.900, dur=2.300, frames=69, desc="发射塔架与待发火箭（淡入），字幕「一个民族」", bv="BV1y8411G7PN", in_t=29.500, note="等效匹配：夜间泛光照明塔架+待发火箭，原片为暖调黄昏"),
    dict(id="S7", start=9.200, dur=0.800, frames=24, desc="火箭点火升空：橙色尾焰、翻滚云雾", bv="BV1y8411G7PN", in_t=42.000, note="等效匹配：点火离架，橙白尾焰+翻滚烟云"),
]

vids = {
    "BV1S34y1Y7Lf": dict(title="当用超级英雄大片的方式打开中国航天", dur=139, page="https://www.bilibili.com/video/BV1S34y1Y7Lf"),
    "BV1y8411G7PN": dict(title="【4K】纪实+CG回顾神舟十五号载人航天发射对接全过程", dur=107, page="https://www.bilibili.com/video/BV1y8411G7PN"),
    "BV1RAJ16iE29": dict(title="航天员在空间站舷窗边拍摄的第一视角！", dur=170, page="https://www.bilibili.com/video/BV1RAJ16iE29"),
}

def run(args):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    return r.returncode, (r.stderr or "")[-400:]

# 1) 逐镜裁切（精确时长、30fps、H.264、无音轨）
rows = []
for s in shots:
    if not s["bv"]:
        rows.append(dict(s, out="", status="未提取"))
        continue
    src = os.path.join(W, s["bv"] + ".mp4")
    name = f"{s['id']}_前10s逐镜_{s['bv']}_{s['in_t']:.3f}s_{s['dur']:.3f}s.mp4"
    dst = os.path.join(OUT, "clips", name)
    code, err = run([FF, "-y", "-ss", f"{s['in_t']:.3f}", "-t", f"{s['dur']:.3f}", "-i", src,
                     "-an", "-vf", "fps=30,scale=640:-2", "-frames:v", str(s["frames"]), "-c:v", "libx264", "-preset", "veryfast",
                     "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", dst])
    rows.append(dict(s, out=name, status="已提取" if code == 0 else f"失败:{err}"))

# 2) 每镜代表帧（50% 处）
for s in shots:
    if not s["bv"]:
        continue
    src = os.path.join(W, s["bv"] + ".mp4")
    t = s["in_t"] + s["dur"] / 2
    frm = os.path.join(OUT, "frames", f"{s['id']}_frame.jpg")
    run([FF, "-y", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-q:v", "2", frm])

# 3) 对照表（原片参考 | 素材源提取 | 说明）
ref = Image.open(os.path.join(BASE, "..", "Test", "Exam-001-星河追梦前10秒镜头切分", "Test-001", "seven_shots.jpg")).convert("RGB")
bw, bh = ref.width // 3, ref.height // 3
cells = {
    "S1": (0, 0), "S2": (1, 0), "S3": (2, 0),
    "S4": (0, 1), "S5": (1, 1), "S6": (2, 1),
    "S7": (0, 2),
}
try:
    font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 17)
    font_b = ImageFont.truetype("C:/Windows/Fonts/msyhbd.ttc", 20)
    font_t = ImageFont.truetype("C:/Windows/Fonts/msyhbd.ttc", 30)
except Exception:
    font = font_b = font_t = ImageFont.load_default()

rw, rh = 1440, 320
head = 90
sheet = Image.new("RGB", (rw, head + rh * 7), (18, 18, 22))
d = ImageDraw.Draw(sheet)
d.text((24, 20), "《星河追梦》前10s 七镜头 · 素材源逐镜提取对照表", font=font_t, fill=(255, 255, 255))
d.text((24, 58), "素材源：space.bilibili.com/488055582（新华网）搜索「航天」 · 原片：BV18NF9zUEq3 · 对齐规格：30fps 帧网格", font=font, fill=(180, 190, 205))

for i, s in enumerate(shots):
    y = head + i * rh
    # 原片参考帧
    cx, cy = cells[s["id"]]
    crop = ref.crop((cx * bw, cy * bh + 28, (cx + 1) * bw, (cy + 1) * bh))
    crop = crop.resize((426, 270))
    sheet.paste(crop, (20, y + 15))
    d.rectangle([20, y + 15, 446, y + 285], outline=(90, 90, 100), width=1)
    d.text((20, y), f"{s['id']} 原片 {s['start']:.3f}-{s['start']+s['dur']:.3f}s（{s['frames']}帧）", font=font_b, fill=(255, 220, 80))
    # 素材源帧
    if s["bv"]:
        frm = os.path.join(OUT, "frames", f"{s['id']}_frame.jpg")
        im = Image.open(frm).convert("RGB")
        im.thumbnail((480, 270))
        sheet.paste(im, (470, y + 15))
        d.rectangle([470, y + 15, 470 + im.width, y + 15 + im.height], outline=(90, 90, 100), width=1)
        d.text((470, y + 288), f"{s['bv']} @ {s['in_t']:.2f}s 起", font=font, fill=(120, 220, 140))
    else:
        d.rectangle([470, y + 15, 950, y + 285], outline=(120, 60, 60), width=2)
        d.text((500, y + 120), "素材源无对应画面", font=font_b, fill=(240, 120, 120))
        d.text((500, y + 155), "（原片自制片头包装，不外借）", font=font, fill=(200, 140, 140))
    # 说明
    import textwrap
    txt = textwrap.fill("原片：" + s["desc"] + "\n对应：" + s["note"], width=22)
    d.multiline_text((1000, y + 18), txt, font=font, fill=(220, 225, 235), spacing=6)
    d.line([(16, y + rh - 1), (rw - 16, y + rh - 1)], fill=(50, 50, 58), width=1)

sheet.save(os.path.join(OUT, "前10s七镜头_素材源对照表.jpg"), quality=90)

# 4) 清单 CSV
with open(os.path.join(OUT, "素材源清单.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["镜头", "原片入点s", "原片时长s", "原片帧数", "原片内容", "素材源BV", "素材源标题", "素材源入点s", "素材源出点s", "提取文件", "匹配级别", "备注"])
    for s in shots:
        v = vids.get(s["bv"], {})
        w.writerow([s["id"], f"{s['start']:.3f}", f"{s['dur']:.3f}", s["frames"], s["desc"], s["bv"], v.get("title", ""),
                    "" if s["in_t"] is None else f"{s['in_t']:.3f}",
                    "" if s["in_t"] is None else f"{s['in_t']+s['dur']:.3f}",
                    s.get("out", ""), "同源" if s["id"] in ("S2",) else ("无对应" if not s["bv"] else "等效"),
                    s["note"]])

# 5) 清单 MD
with open(os.path.join(OUT, "提取说明.md"), "w", encoding="utf-8") as f:
    f.write("# 前10s七镜头素材源提取件说明\n\n")
    f.write("素材源：https://space.bilibili.com/488055582/search?keyword=航天 及其子网页（新华网B站账号，检索共132条、去重108条）。\n\n")
    f.write("对齐规格：原片 BV18NF9zUEq3《星河追梦》0.000–10.000s，30fps 帧网格，7镜头（S1=3帧、S2=97帧、S3=30帧、S4=29帧、S5=47帧、S6=69帧、S7=24帧）。\n\n")
    f.write("## 文件\n- `clips/`：6个已提取镜头（无音轨，H.264 640×360 30fps，时长按原片帧网格对齐）\n- `frames/`：6张代表帧\n- `前10s七镜头_素材源对照表.jpg`：原片参考帧 vs 素材源提取帧\n- `素材源清单.csv`：逐镜BV/入出点/匹配级别\n\n")
    f.write("## 口径\n1. S1（0–0.10s）是原片自制片头标题，素材源内无对应，未用任何非素材源画面冒充。\n2. S2 与素材源 BV1S34y1Y7Lf 5.60–8.83s 为同源级匹配（地球临边日出+耀斑+空间站剪影）。\n3. S3–S7 为语义/构图等效匹配，非原片同源素材；S4 原片可见中国国旗，素材源段无旗。\n4. 受未登录B站限制，源片仅取到360P（640×360）；已按原片时长逐镜对齐，未做变速/补帧。\n")
print("done", len(rows))
