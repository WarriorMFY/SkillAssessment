# Exam-004: build final sync table (md + csv) and annotated timeline
import json, os, csv
from PIL import Image, ImageDraw, ImageFont

E = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-003-星河追梦前10sBGM卡点版\声画同步表"
data = json.load(open(os.path.join(E, "av_sync_data.json"), encoding="utf-8"))
onsets = data["onsets"]; motion_top = data["motion_top"]; env = data["loud10"]
motion_all = motion_top + data.get("motion_s6", []) + data.get("motion_s7", [])

# authoritative boundaries from Exam-001 cut_points.json
CUTS = [(0.100, "硬切", "S1→S2 标题板→地球日出"),
        (3.333, "硬切", "S2→S3 地球远景→海洋云系特写"),
        (4.333, "硬切", "S3→S4 云系→空间站舱外"),
        (5.300, "硬切", "S4→S5 舱体→T字剪影日落"),
        (6.900, "黑场过渡", "S5→S6 剪影→塔架待发（6.77–6.87 纯黑）"),
        (9.200, "硬切", "S6→S7 待发→点火升空")]
SHOTS = [(1, 0.000, 0.100, "片头标题「星河追梦」3 帧"), (2, 0.100, 3.333, "轨道地球日出+耀斑"),
         (3, 3.333, 4.330, "蓝色地球海洋云系"), (4, 4.333, 5.297, "空间站舱外（国旗）"),
         (5, 5.300, 6.867, "T字剪影+日落余晖，尾部淡出黑场"), (6, 6.900, 9.197, "塔架待发→烟云翻涌，字幕"),
         (7, 9.200, 10.000, "点火升空：尾焰+云雾")]

KEY_AUDIO = [(0.35, 0.036, "开场首个击点（标题板→音乐进入）"),
             (7.56, 0.082, "鼓组进入（build-up 起点）"), (7.69, 0.139, "鼓组强击"),
             (7.98, 0.133, "全曲最强击前奏"), (8.04, 0.113, "最强击（响度峰值区）"),
             (8.39, 0.090, "连续鼓点"), (8.52, 0.123, "军鼓连击"),
             (8.86, 0.172, "二次强击（切点前 0.34s）"), (9.08, 0.084, "鼓点"),
             (9.73, 0.128, "升空段重击")]

def near(t, arr, lim=0.6):
    best = min(arr, key=lambda x: abs(x[0] - t))
    return best, round((best[0] - t) * 1000)

def verdict(off):
    # user rule (asymmetric): sound may lag picture by <= 1 frame (33ms); sound must NEVER lead picture
    if off > 0:
        return "声后·合规" if off <= 33 else "声后·过晚"
    return "声先·不可"

rows = []
for t, ty, desc in CUTS:
    b, off = near(t, onsets)
    rows.append([f"{t:.3f}", ty, desc, "—", f"起音 {b[0]:.2f}s(强度{b[1]})", f"{off:+d}", verdict(off),
                 "声先" if off < 0 else ("声后" if off > 0 else "—")])
for t, s, desc in KEY_AUDIO:
    cand = [(c[0], "切点") for c in CUTS] + [(m[0], "运动峰") for m in motion_all]
    vt, kind = min(cand, key=lambda x: abs(x[0] - t))
    off = round((t - vt) * 1000)  # sound minus picture
    rows.append([f"{t:.2f}", "声音", desc, f"强度 {s}", f"{kind} {vt:.2f}s", f"{off:+d}",
                 verdict(off), ""])

with open(os.path.join(E, "声画同步表.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["时间s", "类型", "事件", "强度/说明", "关联事件", "偏差ms(声-画)", "判定", "方向"])
    for r in rows:
        w.writerow(r)

# ---- markdown ----
md = []
md.append("# 关键声画同步表（《星河追梦》前 10s 原版）\n")
md.append("## 口径与方法\n")
md.append("- 画面：Exam-001 定案边界（PySceneDetect+ffmpeg+MAD 交叉验证，逐帧目检）：**0.10 / 3.333 / 4.333 / 5.300 / 6.900（黑场过渡）/ 9.200s**，7 镜。")
md.append("- 声音：原音轨前 10s（22050Hz 单声道）→ 10ms RMS 包络 + 正差分峰值检测（阈值 0.02/0.04），得 81 个起音 / 36 个强起音。")
md.append("- 偏差定义（用户口径，非对称）：**声−画**；声后可≤1 帧（33ms）——合规；**声先于画=绝不允许**；声后>33ms 记过晚。")
md.append("- 画面复核：ffmpeg scene（阈值 0.28）独立命中 5 处硬切（0.10/3.333/4.333/5.300/9.200）；6.900 为淡出至黑场型过渡（6.77–6.87 纯黑 0.10s），scene 不敏感，与 Exam-001 定案一致；运动峰：S6=7.67s、S7=9.67s。\n")
md.append("## 表 A · 镜头切点 × 声音对齐\n")
MAD = {0.100: 80.0, 3.333: 46.5, 4.333: 43.5, 5.300: 41.6, 6.900: 2.7, 9.200: 69.0}
md.append("| # | 切点 s | 过渡 | 切换冲击 MAD | 镜头内容 | 最近声音事件 | 偏差 ms(声−画) | 判定 |")
md.append("|---|---|---|---|---|---|---|---|")
for i, (t, ty, desc) in enumerate(CUTS, 1):
    b, off = near(t, onsets)
    md.append(f"| {i} | {t:.3f} | {ty} | {MAD[t]:.1f} | {desc} | 起音 {b[0]:.2f}s（强度 {b[1]}） | {off:+d} | {verdict(off)} |")
md.append("\n## 表 B · 关键声音事件 × 画面锚点\n")
md.append("| 时间 s | 声音事件 | 强度 | 最近画面锚点 | 偏差 ms(声−画) | 判定 |")
md.append("|---|---|---|---|---|---|")
for t, s, desc in KEY_AUDIO:
    cand = [(c[0], "切点") for c in CUTS] + [(m[0], "运动峰") for m in motion_all]
    vt, kind = min(cand, key=lambda x: abs(x[0] - t))
    off = round((t - vt) * 1000)
    md.append(f"| {t:.2f} | {desc} | {s} | {kind} {vt:.2f}s | {off:+d} | {verdict(off)} |")
md.append("\n> 注：表 B 中偏差较大项多为非对位事件（音乐自走/蓄势），仅作时序参考。补强证据（亮度通道）：7.70s 画面亮度跃升 +2.0 灰阶（41→45，S6 内最大）与 7.69 鼓组强击锁相（声后 20ms）；8.03–8.10s 亮度仅 ±0.5（≈1%），证明最强击 8.04 处画面无亮度强调，属“音乐自走”。\n")
md.append("\n## 表 C · 七镜逐镜声画关系\n")
md.append("| 镜 | 区间 s | 时长 | 画面要点 | 声音内容 | 声画关系 |")
md.append("|---|---|---|---|---|---|")
shot_audio = ["仅 0.10 切点前 3 帧，无音乐事件", "氛围铺底，0.35 轻击进入；2–3s 弦垫渐强",
              "持续铺底，3.48 和弦变化（切点后 150ms）", "铺底+低频脉动，4.86/4.98 轻起音",
              "能量缓升，5.48/5.83/6.36 和弦点；6.77–6.87 伴黑场", "7.56 鼓组进入→8.04 最强击→8.86 二次强击（画面同步烟云翻涌）",
              "9.45/9.64/9.73/9.85 连续重击对应升空（动作本身有 0.2–0.4s 加速过程）"]
shot_rel = ["无（标题板仅 3 帧）", "声后 0.25s（>1帧，过晚）", "声后 150ms（过晚）", "镜内轻起音（无卡点）", "黑场对齐音乐留白（对位佳）", "7.69 声后20ms（合规）；8.04 音乐自走", "9.73 声后60ms（略过晚）"]
for (no, a, b, c), au, rel in zip(SHOTS, shot_audio, shot_rel):
    md.append(f"| S{no} | {a:.2f}–{b:.2f} | {b-a:.2f} | {c} | {au} | {rel} |")
md.append("\n## 结论\n")
cut_judge = []
for t, ty, desc in CUTS:
    b, off = near(t, onsets)
    cut_judge.append((t, off, verdict(off)))
ok_l = [f"{t:.2f}({o:+d})" for t, o, v in cut_judge if v == "声后·合规"]
late_l = [f"{t:.2f}({o:+d})" for t, o, v in cut_judge if v == "声后·过晚"]
early_l = [f"{t:.2f}({o:+d})" for t, o, v in cut_judge if v == "声先·不可"]
md.append(f"1. **切点同步度（用户口径：声后可≤1帧/33ms，声先绝不允许）：{len(ok_l)} 合规 / {len(late_l)} 声后过晚 / {len(early_l)} 声先不可**。合规：{', '.join(ok_l) or '无'}；过晚：{', '.join(late_l) or '无'}；声先：{', '.join(early_l) or '无'}（括号内为声−画 ms）。原片音乐多滞后画面 1–6 帧，属“音乐跟随剪辑”。")
ka = []
for t_, s_, d_ in KEY_AUDIO:
    cand = [(c[0], "切点") for c in CUTS] + [(m[0], "运动峰") for m in motion_all]
    vt, kind = min(cand, key=lambda x: abs(x[0] - t_))
    ka.append(f"{t_}->{kind}{vt}({round((t_-vt)*1000):+d}ms)")
md.append("2. **高潮段对位（声−画）**：" + "；".join(ka) + "。7.69 鼓组声后 20ms（合规，7.70 亮度 +2.0 双通道佐证）；9.73 重击声后 60ms（略过晚）；8.04 最强击处无硬画面事件（音乐自走）；8.86 强击位于 9.20 切点前 340ms，属乐句蓄势，与切点不构成同一对位，不按“声先”违规计。")
md.append("3. **黑场过渡 6.77–6.90s 与音乐留白同步**：画面纯黑 0.10s，落在鼓组进入（7.56）前的安静缝隙，是原片最讲究的声画对位；首镜 0.10s 切后 0.25s 音乐才进入（声后 0.25s，按用户口径属过晚）。")
md.append("4. **修正**：早期曾将首切误记为 0.33s、S5→S6 误记为 6.67s 硬切；定案为 **0.10s 硬切** 与 **6.90s 黑场过渡**；并按用户反馈将判定改为**非对称口径**（声后可≤1帧、声先绝不允许），此前“声先 40ms 仍同步”的结论作废。\n")
open(os.path.join(E, "关键声画同步表.md"), "w", encoding="utf-8").write("\n".join(md))

# ---- timeline image ----
W, H = 1600, 420; img = Image.new("RGB", (W, H), (12, 12, 16)); d = ImageDraw.Draw(img)
F = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 16); FS = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 13)
top, bot = 60, 330
d.line([(40, bot), (W - 20, bot)], fill=(90, 90, 100), width=1)
pts = []
for i, v in enumerate(env):
    x = 40 + i / len(env) * (W - 60); y = bot - v * (bot - top)
    pts.append((x, y))
d.line(pts, fill=(80, 190, 255), width=2)
for t, ty, desc in CUTS:
    x = 40 + t / 10 * (W - 60)
    d.line([(x, top - 10), (x, bot + 8)], fill=(255, 90, 90), width=3)
    d.text((x + 4, top - 26), f"{t:.2f}", font=FS, fill=(255, 140, 140))
for no, a, b, c in SHOTS:
    x = 40 + (a + b) / 2 / 10 * (W - 60)
    d.text((x - 18, bot + 10), f"S{no}", font=F, fill=(130, 255, 150))
for t in range(0, 11):
    x = 40 + t / 10 * (W - 60)
    d.line([(x, bot), (x, bot + 4)], fill=(120, 120, 130), width=1)
    d.text((x - 8, bot + 30), f"{t}s", font=FS, fill=(150, 150, 160))
d.text((40, 12), "《星河追梦》前10s 声画同步图：蓝=RMS包络  红=画面切点(0.10/3.33/4.33/5.30/6.90/9.20)  绿=镜头段", font=F, fill=(220, 220, 230))
img.save(os.path.join(E, "声画同步时间线.jpg"), quality=90)
print("md/csv/timeline done; rows:", len(rows))
