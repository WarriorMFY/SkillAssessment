# Plan B: assemble a 10s mock cut using archived candidates at the reference cut rhythm
import subprocess, os

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
EXAM = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单"
ARCH = os.path.join(EXAM, "archive")
REF = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-001-星河追梦前10秒镜头切分\星河 追梦_BV18NF9zUEq3_完整视频.mp4"
OUT = os.path.join(EXAM, "planB_10s模拟剪辑")
os.makedirs(OUT, exist_ok=True)

# reference cut table: (sid, start_in_preview, duration_on_timeline)
# cut points: 0.33 / 3.33 / 4.35 / 5.30 / 6.67 / 9.20 ; last shot ends 10.00
CLIPS = [
    ("S1", os.path.join(ARCH, "_preview", "S1_preview.mp4"),                2.0, 0.33),
    ("S2", os.path.join(ARCH, "_preview", "_239", "S2_239.mp4"),            0.5, 3.00),
    ("S3", os.path.join(ARCH, "_preview", "_239", "S3_239.mp4"),            0.5, 1.02),
    ("S4", os.path.join(ARCH, "_preview", "_239", "S4_239.mp4"),            0.5, 0.95),
    ("S5", os.path.join(ARCH, "_preview", "_239", "S5_239.mp4"),            1.5, 1.37),
    ("S6", os.path.join(ARCH, "_preview", "_239", "S6_239.mp4"),            0.8, 2.53),
    ("S7", os.path.join(ARCH, "_preview", "_239", "S7_239.mp4"),            1.0, 0.80),
]

inputs, filters, labels = [], [], []
for i, (sid, path, ss, dur) in enumerate(CLIPS):
    inputs += ["-i", path]
    filters.append(
        f"[{i}:v]trim=start={ss}:duration={dur},setpts=PTS-STARTPTS,"
        f"scale=1280:720:force_original_aspect_ratio=decrease,"
        f"pad=1280:720:(ow-iw)/2:(oh-ih)/2:black,fps=30,format=yuv420p,"
        f"setsar=1[v{i}]")
    labels.append(f"[v{i}]")
filters.append("".join(labels) + "concat=n=7:v=1:a=0[out]")

asm = os.path.join(OUT, "planB_10s_assembly.mp4")
cmd = [FF, "-y"] + inputs + ["-filter_complex", ";".join(filters), "-map", "[out]",
       "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-an", asm]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
print("assembly:", "OK" if os.path.exists(asm) else "FAIL", round(os.path.getsize(asm)/1024) if os.path.exists(asm) else 0, "KB")
if not os.path.exists(asm):
    print(r.stderr[-600:])

# side-by-side: reference (top) vs assembly (bottom), 10s
sbs = os.path.join(OUT, "planB_vs_reference.mp4")
fc = ("[0:v]trim=start=0:duration=10,setpts=PTS-STARTPTS,scale=1280:720,fps=30,format=yuv420p[a];"
      "[1:v]scale=1280:720,fps=30,format=yuv420p[b];[a][b]vstack=inputs=2[out]")
cmd = [FF, "-y", "-i", REF, "-i", asm, "-filter_complex", fc, "-map", "[out]",
       "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-an", sbs]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
print("sbs:", "OK" if os.path.exists(sbs) else "FAIL", round(os.path.getsize(sbs)/1024) if os.path.exists(sbs) else 0, "KB")

# one comparison frame at 5.4s (shot S5 moment)
fr = os.path.join(OUT, "planB_对比帧_5.4s.jpg")
subprocess.run([FF, "-y", "-ss", "5.4", "-i", sbs, "-frames:v", "1", "-q:v", "2", fr], capture_output=True)
print("frame:", os.path.exists(fr))
