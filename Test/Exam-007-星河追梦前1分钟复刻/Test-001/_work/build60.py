# -*- coding: utf-8 -*-
"""Exam-007 前60s 复刻：0-30s 复用 Exam-006 v3 成片，30-60s 按原片切点重剪（21 镜）"""
import os, subprocess

W = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-007-星河追梦前1分钟复刻\Test-001\_work"
E6 = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-006-星河追梦前30s成片复刻\Test-001\_work"
S5 = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-005-星河追梦后30s素材采集\Test-001\_work\src"
S4 = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-004-星河追梦后20s素材查找与归档\Test-001\_work\src"
FF = r"E:\SoftWare\Python\lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win64-v4.2.2.exe"

# ---------- 输入 ----------
inputs = ["-i", os.path.join(E6, "draft30_v3.mp4")]
def add(pre, path=None):
    if path is None:
        inputs.extend(pre)
    else:
        inputs.extend(pre + ["-i", path])

add(["-loop", "1", "-framerate", "30", "-t", "4"], os.path.join(W, "dfh1_sat.jpg"))      # 1
add(["-ss", "10"], os.path.join(S5, "S03_wanghaoze_interview.webm"))                      # 2
add(["-ss", "45.5"], os.path.join(S5, "S07_shenzhou12_launch.webm"))                      # 3
add(["-ss", "60"], os.path.join(S5, "S07_shenzhou12_launch.webm"))                        # 4
add(["-ss", "3300"], os.path.join(S5, "S18_gopro_eva.webm"))                              # 5
add(["-ss", "20"], os.path.join(S4, "S16b_russian_spacewalk.webm"))                       # 6
add(["-ss", "2400"], os.path.join(S5, "S18_gopro_eva.webm"))                              # 7
add(["-ss", "210"], os.path.join(S4, "S16b_russian_spacewalk.webm"))                      # 8
add(["-ss", "14"], os.path.join(S5, "S07_shenzhou12_launch.webm"))                        # 9
add(["-ss", "5.7"], os.path.join(W, "dfh52.webm"))                                        # 10
add(["-ss", "9.0"], os.path.join(W, "dfh52.webm"))                                        # 11
add(["-ss", "6.8"], os.path.join(W, "dfh52.webm"))                                        # 12
add(["-ss", "7.4"], os.path.join(W, "dfh52.webm"))                                        # 13
add(["-ss", "5.9"], os.path.join(W, "dfh52.webm"))                                       # 14
add(["-ss", "40"], os.path.join(S4, "S14b_artemis_vab.webm"))                             # 15
add(["-ss", "18"], os.path.join(S5, "S17_cupola_flythrough.webm"))                        # 16
add(["-ss", "120"], os.path.join(S4, "S13b_roman_encap.webm"))                            # 17
add(["-ss", "150"], os.path.join(S4, "S13b_roman_encap.webm"))                            # 18
add(["-ss", "70"], os.path.join(S4, "S13b_roman_encap.webm"))                             # 19
add(["-ss", "16"], os.path.join(E6, "artemis4k.webm"))                                    # 20
add(["-i", os.path.join(E6, "orig_a.m4s")])                                               # 21
add(["-ss", "17.2"], os.path.join(E6, "artemis4k.webm"))                                   # 22
add(["-loop", "1", "-framerate", "30", "-t", "2"], os.path.join(W, "dfh1_sat.jpg"))   # 23

fc = []
# 0-30s：Exam-006 v3 成片（900 帧）
fc.append("[0:v]fps=30,scale=1280:720,setsar=1,trim=end_frame=900,setpts=PTS-STARTPTS[b0]")
parts = ["[b0]"]

def shot(idx, n, pre="", post="", base="fps=30,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1"):
    lab = "s%d" % idx
    chain = ",".join(p for p in [base, pre.strip(","), post.strip(",")] if p)
    fc.append("[%d:v]%s,trim=end_frame=%d,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,trim=end_frame=%d,setpts=PTS-STARTPTS[%s]"
              % (idx, chain, n, n, lab))
    parts.append("[%s]" % lab)

# 1) 30.000-33.367 (101f) 东方红一号 1970（4316x2432 CC0 照片，推镜+红调）
fc.append("[1:v]fps=30,scale=2560:-1,zoompan=z='1.25+0.0008*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1280x720:fps=30,"
          "colorchannelmixer=rr=1.06:gg=0.90:bb=0.74,colorbalance=rm=0.18:gm=0.03:bm=-0.08,eq=contrast=1.10:brightness=0.04:gamma=1.20:saturation=0.85,vignette=angle=PI/5,"
          "trim=end_frame=101,setpts=PTS-STARTPTS[s1]")
parts.append("[s1]")
# 2) 33.367-35.833 (74f) 王浩泽访谈近景
shot(2, 74, post="eq=contrast=1.02:saturation=1.04,")
# 3) 35.833-36.600 (23f) 神舟十二 发射爬升
shot(3, 23, post="eq=contrast=1.05:saturation=1.08,")
# 4) 36.600-39.100 (75f) 在轨太阳翼+地球
shot(4, 75, post="eq=contrast=1.05:saturation=1.10:brightness=0.06,")
# 5) 39.100-41.200 (63f) 舱外作业+地球
shot(5, 63, post="unsharp=5:5:0.5,eq=contrast=1.03:saturation=1.06,")
# 6) 41.200-42.300 (33f) 舱外服/红旗特写
shot(6, 33, post="unsharp=5:5:0.4,eq=contrast=1.05:saturation=1.10,")
# 7) 42.300-43.467 (35f) 舱外+地球弧线
shot(7, 35, post="unsharp=5:5:0.5,eq=contrast=1.03:saturation=1.06,")
# 8) 43.467-44.100 (19f) 结构/操作
shot(8, 19, post="eq=contrast=1.04:saturation=1.05,")
# 9) 44.100-46.200 (63f) 航天员访谈（蓝底）
shot(9, 63, post="eq=contrast=1.02:saturation=1.04,")

# 10-14) 46.200-53.367 1970 史料：5.7-9.1s 真实影像段（点火→按钮→起飞→尾迹）
SEP = "colorchannelmixer=rr=1.0:gg=0.86:bb=0.68,eq=contrast=1.06:brightness=0.10:gamma=1.25,noise=alls=6:allf=t+u,"
# s10: 军人喊"点火"→按按钮（5.7-7.3 亮段慢放2x，tpad 定格补尾，避开黑底尾迹段）
fc.append("[10:v]setpts=2*PTS,fps=30,crop=1080:608:0:'500+80*t',scale=1280:720,setsar=1,%strim=end_frame=96,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,trim=end_frame=101,setpts=PTS-STARTPTS[s10]" % SEP)
parts.append("[s10]")
# s11: 卫星滑行（入轨成功）
fc.append("[11:v]fps=30,crop=1080:608:0:460,scale=1280:720,setsar=1,%strim=end_frame=28,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,trim=end_frame=28,setpts=PTS-STARTPTS[s11]" % SEP)
parts.append("[s11]")
# s12: 手按红钮特写（6.8-7.3 亮段 15帧 + 定格补尾）
fc.append("[12:v]fps=30,crop=1080:608:0:'560+40*t',scale=1280:720,setsar=1,%strim=end_frame=15,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,trim=end_frame=28,setpts=PTS-STARTPTS[s12]" % SEP)
parts.append("[s12]")
# s13: 东方红一号卫星照局部推镜（替原版靴子镜，明亮高质 CC0）
fc.append("[23:v]fps=30,crop=2880:1620:720:400,scale=1280:720,setsar=1,colorbalance=rm=0.16:gm=0.03:bm=-0.08,eq=contrast=1.08:brightness=0.03:gamma=1.18:saturation=0.92,vignette=angle=PI/6,noise=alls=6:allf=t+u,"
          "trim=end_frame=31,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,trim=end_frame=31,setpts=PTS-STARTPTS[s13]")
parts.append("[s13]")
# s14: 军人正面近景（结束于人物）
fc.append("[14:v]fps=30,crop=1080:608:0:'380+30*t',scale=1280:720,setsar=1,colorchannelmixer=rr=1.0:gg=0.84:bb=0.70,eq=contrast=1.10:brightness=0.06:gamma=1.15,noise=alls=6:allf=t+u,"
          "trim=end_frame=29,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,trim=end_frame=29,setpts=PTS-STARTPTS[s14]")
parts.append("[s14]")
# 15) 53.367-54.300 (28f) 橙光/剪影
shot(15, 28, post="eq=contrast=1.14:saturation=0.75:brightness=-0.10,colorbalance=rm=0.10:bm=-0.06,")
# 16) 54.300-55.233 (28f) 舷窗
shot(16, 28, post="eq=contrast=1.04:saturation=1.05,")
# 17) 55.233-56.167 (28f) 舱体厂房（压蓝）
shot(17, 28, post="colorbalance=bs=0.10:bm=0.03,eq=contrast=1.02:saturation=1.02,")
# 18) 56.167-57.100 (28f) 厂房高舱
shot(18, 28, post="colorbalance=bs=0.08:bm=0.02,eq=contrast=1.02:saturation=1.02,")
# 19) 57.100-58.100 (30f) 白服人员
shot(19, 30, post="eq=contrast=1.02:saturation=1.02,")
# 20) 58.100-59.467 (41f) 黎明塔架剪影（压暗+橙调）
shot(20, 41, post="eq=contrast=1.16:brightness=-0.13:saturation=0.75,colorbalance=rm=0.12:bs=-0.04:bm=-0.08,")
# 21) 59.467-60.000 (16f) 塔架推近
fc.append("[22:v]fps=30,scale=1472:828,crop=1280:720,setsar=1,eq=contrast=1.16:brightness=-0.13:saturation=0.72,colorbalance=rm=0.12:bs=-0.04:bm=-0.08,"
          "trim=end_frame=16,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,trim=end_frame=16,setpts=PTS-STARTPTS[s21]")
parts.append("[s21]")

# 音轨
fc.append("[21:a]atrim=0:60,asetpts=PTS-STARTPTS,aresample=48000,pan=stereo|c0=c0|c1=c1[aout]")
fc.append("".join(parts) + "concat=n=%d:v=1:a=0[vout]" % len(parts))

out = os.path.join(W, "draft60.mp4")
cmd = [FF, "-y", "-hide_banner"] + inputs + [
    "-filter_complex", ";".join(fc),
    "-map", "[vout]", "-map", "[aout]",
    "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-t", "60", "-movflags", "+faststart", out]
print("RUN", out)
r = subprocess.run(cmd, stderr=subprocess.STDOUT, stdout=subprocess.PIPE)
print(r.stdout.decode("utf-8", "ignore")[-1500:])
print("EXIT", r.returncode, "SIZE", os.path.getsize(out) if os.path.exists(out) else -1)

