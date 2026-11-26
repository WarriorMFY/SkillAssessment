# Exam-003: 10s BGM-synced cut using archived candidates + original BGM
import subprocess, os

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
E = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-003-星河追梦前10sBGM卡点版"
ARCH = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\archive"
REF = os.path.join(E, "ref_source.mp4")
WAV = os.path.join(E, "bgm_10s.wav")

# frames: 44/60/41/45/40/35/35 = 300 -> cuts at 1.467/3.467/4.833/6.333/7.667/8.833 ; onsets 1.48-1.50/3.48/4.86/6.36/7.69/8.86 -> sound lags 13-33ms (never leads)
CLIPS = [
    ("S1", os.path.join(ARCH, "_preview", "S1_preview.mp4"),             2.0, 44),
    ("S2", os.path.join(ARCH, "_preview", "_239", "S2_239.mp4"),         0.5, 60),
    ("S3", os.path.join(ARCH, "_preview", "_239", "S3_239.mp4"),         0.5, 41),
    ("S4", os.path.join(ARCH, "_preview", "_239", "S4_239.mp4"),         0.5, 45),
    ("S5", os.path.join(ARCH, "_preview", "_239", "S5_239.mp4"),         1.5, 40),
    ("S6", os.path.join(ARCH, "_preview", "_239", "S6_239.mp4"),         0.8, 35),
    ("S7", os.path.join(ARCH, "_preview", "_239", "S7_239.mp4"),         1.0, 35),
]

# render each segment with EXACT frame count (-frames:v), then concat (concat demuxer, no re-encode)
segs = []
for i, (sid, path, ss, nfr) in enumerate(CLIPS):
    seg = os.path.join(E, f"_seg_{i}.mp4")
    vf = "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:black,fps=30,format=yuv420p,setsar=1"
    cmd = [FF, "-y", "-ss", str(ss), "-i", path, "-frames:v", str(nfr), "-vf", vf,
           "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18", seg]
    subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    segs.append(seg)

silent = os.path.join(E, "_silent.mp4")
fc = "".join(f"[{i}:v]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0,fps=30,format=yuv420p[v]"
cmd = [FF, "-y"]
for s in segs:
    cmd += ["-i", s]
cmd += ["-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", silent]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
print("silent:", os.path.exists(silent), round(os.path.getsize(silent)/1024) if os.path.exists(silent) else 0, "KB")
for s in segs:
    if os.path.exists(s):
        os.remove(s)
if not os.path.exists(silent):
    print(r.stderr[-500:])

out = os.path.join(E, "bgm_card_10s.mp4")
cmd = [FF, "-y", "-i", silent, "-i", WAV, "-map", "0:v", "-map", "1:a",
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", "10", "-shortest", out]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
print("final:", os.path.exists(out), round(os.path.getsize(out)/1024) if os.path.exists(out) else 0, "KB")

# side-by-side with reference (ref top, ours bottom), keep reference audio
sbs = os.path.join(E, "vs_reference.mp4")
fc = ("[0:v]trim=start=0:duration=10,setpts=PTS-STARTPTS,scale=1280:720,fps=30,format=yuv420p[a];"
      "[1:v]scale=1280:720,fps=30,format=yuv420p[b];[a][b]vstack=inputs=2[out]")
cmd = [FF, "-y", "-i", REF, "-i", out, "-filter_complex", fc, "-map", "[out]", "-map", "0:a",
       "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-t", "10", sbs]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
print("sbs:", os.path.exists(sbs), round(os.path.getsize(sbs)/1024) if os.path.exists(sbs) else 0, "KB")
