# -*- coding: utf-8 -*-
"""Exam-006 前30s 复刻成片：seg0_10(半成品) + 归档素材 S08-S24，按原片切点帧精确重剪，原片音轨 0-30s"""
import os, subprocess, sys

W = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-006-星河追梦前30s成片复刻\Test-001\_work"
ARCH = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-004-星河追梦后20s素材查找与归档\Test-001\archive"
FF = r"E:\SoftWare\Python\lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win64-v4.2.2.exe"

# ---------- S23 国旗静帧（0.833s=25f，轻推镜头） ----------
def make_flag():
    from PIL import Image, ImageDraw
    import math
    S = 1440  # 略大于输出，给 zoompan 留余量
    img = Image.new("RGB", (S, int(S*9/16)), (200, 16, 22))
    d = ImageDraw.Draw(img)
    def star(cx, cy, r, rot=-90):
        pts = []
        for i in range(10):
            ang = math.radians(rot + i*36)
            rr = r if i % 2 == 0 else r*0.382
            pts.append((cx+rr*math.cos(ang), cy+rr*math.sin(ang)))
        d.polygon(pts, fill=(255, 222, 0))
    star(S*0.22, S*0.30, S*0.085)
    star(S*0.34, S*0.225, S*0.030)
    star(S*0.38, S*0.305, S*0.030)
    star(S*0.36, S*0.395, S*0.030)
    star(S*0.29, S*0.445, S*0.030)
    # 边缘压暗，做出镜头渐晕质感
    px = img.load()
    cx, cy = S/2, S*9/32
    maxd = math.hypot(cx, cy)
    for y in range(img.size[1]):
        for x in range(img.size[0]):
            r, g, b = px[x, y]
            k = 1.0 - 0.45*((math.hypot(x-cx, y-cy)/maxd)**2)
            px[x, y] = (int(r*k), int(g*k), int(b*k))
    img.save(os.path.join(W, "S23_flag.png"))

make_flag()

# ---------- 帧计划（30fps，原片切点 10.233-30.000，共 593 帧） ----------
SHOTS = [
    ("S08_S09_night.mp4", 30), ("S09_S09_night.mp4", 30), ("S10_S10_milkyway.mp4", 53),
    ("S11_S09_night.mp4", 43), ("S12_S12_women_goddard.mp4", 30), ("S13_S13b_roman_encap.mp4", 32),
    ("S14_S14_cleanroom.mp4", 6), ("S15_S15_interview_m.mp4", 25), ("eva1080.webm", 48),
    ("S17_S17_janez_interview.mp4", 33), ("S18_S18_parachute_drop.mp4", 32), ("S19_S19_parachutes_home.mp4", 23),
    ("S20_S19_parachutes_home.mp4", 32), ("S21_S21_cleanroom.mp4", 27), ("S22_S13b_roman_encap.mp4", 29),
]
assert sum(n for _, n in SHOTS) + 25 + 95 == 593, sum(n for _, n in SHOTS)

inputs = ["-i", os.path.join(W, "seg0_10.mp4")]
for f, _ in SHOTS:
    if f == "eva1080.webm":
        inputs += ["-ss", "458", "-i", os.path.join(W, f)]
    else:
        inputs += ["-i", os.path.join(ARCH, f)]
inputs += ["-loop", "1", "-framerate", "30", "-t", "1.0", "-i", os.path.join(W, "S23_flag.png")]
inputs += ["-ss", "22.0", "-i", os.path.join(W, "artemis4k.webm")]
inputs += ["-i", os.path.join(W, "orig_a.m4s")]
inputs += ["-ss", "176.5", "-i", os.path.join(W, "eva1080.webm")]

fc = []
# 半成品 0-10s：拆三段 [0,145) + 替换 CG 段 [145,190) 45帧 + [190,300)；CG 段换成 1080p60 实拍舱外
fc.append("[0:v]fps=30,scale=1280:720,setsar=1,trim=end_frame=145,setpts=PTS-STARTPTS[va]")
fc.append("[0:v]fps=30,scale=1280:720,setsar=1,trim=start_frame=190:end_frame=300,setpts=PTS-STARTPTS[vb]")
fc.append("[19:v]fps=30,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,"
          "eq=contrast=1.02:saturation=1.06,unsharp=5:5:0.5,trim=end_frame=45,setpts=PTS-STARTPTS,"
          "tpad=stop_mode=clone:stop_duration=1,trim=end_frame=45,setpts=PTS-STARTPTS[v4b]")
# 10.000-10.233s 补 7 帧（半成品末帧克隆，衔接原片 S07 尾）
fc.append("[0:v]fps=30,scale=1280:720,setsar=1,trim=end_frame=300,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1,trim=start_frame=300:end_frame=307,setpts=PTS-STARTPTS[vgap]")
parts = ["[va]", "[v4b]", "[vb]", "[vgap]"]
idx = 1
# 逐镜补色：S13/S22 整流罩偏白→压蓝；其余统一轻调
EXTRAS = {
    "S13_S13b_roman_encap.mp4": ",colorbalance=bs=0.10:bm=0.03",
    "S22_S13b_roman_encap.mp4": ",colorbalance=bs=0.10:bm=0.03",
    "eva1080.webm": ",unsharp=5:5:0.6:5:5:0.0",
}
# S10 银河源带地面树影，向上裁切只留星野
PRE = {"S10_S10_milkyway.mp4": "crop=iw*0.66:ih*0.66:iw*0.17:0,"}
for f, n in SHOTS:
    ex = EXTRAS.get(f, "")
    pre = PRE.get(f, "")
    fc.append("[%d:v]fps=30,%sscale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,"
              "eq=contrast=1.02:saturation=1.06%s,trim=end_frame=%d,setpts=PTS-STARTPTS,"
              "tpad=stop_mode=clone:stop_duration=1,trim=end_frame=%d,setpts=PTS-STARTPTS[v%d]" % (idx, pre, ex, n, n, idx))
    parts.append("[v%d]" % idx); idx += 1
k = idx  # S23 png
fc.append("[%d:v]scale=1280:720,zoompan=z='1+0.0022*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=30,"
          "setsar=1,trim=end_frame=25,setpts=PTS-STARTPTS[v%d]" % (k, k))
parts.append("[v%d]" % k); idx += 1
j = idx  # S24
fc.append("[%d:v]fps=30,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,"
          "eq=contrast=1.06:saturation=0.78:brightness=-0.07,unsharp=5:5:0.5,"
          "trim=end_frame=95,setpts=PTS-STARTPTS,"
          "tpad=stop_mode=clone:stop_duration=1,trim=end_frame=95,setpts=PTS-STARTPTS[v%d]" % (j, j))
parts.append("[v%d]" % j); idx += 1
a = idx
fc.append("[%d:a]atrim=0:30,asetpts=PTS-STARTPTS,aresample=48000,pan=stereo|c0=c0|c1=c1[aout]" % a)
fc.append("".join(parts) + "concat=n=%d:v=1:a=0[vout]" % len(parts))

out = os.path.join(W, "draft30_v3.mp4")
cmd = [FF, "-y", "-hide_banner"] + inputs + [
    "-filter_complex", ";".join(fc),
    "-map", "[vout]", "-map", "[aout]",
    "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-t", "30", "-movflags", "+faststart", out]
print("RUN", out)
r = subprocess.run(cmd, stderr=subprocess.STDOUT, stdout=subprocess.PIPE)
tail = r.stdout.decode("utf-8", "ignore")[-1200:]
print(tail)
print("EXIT", r.returncode, "SIZE", os.path.getsize(out) if os.path.exists(out) else -1)

