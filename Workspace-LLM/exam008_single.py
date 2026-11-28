import glob
import os
import re
import subprocess

import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
BASE = r"F:\AgentWorkArea\SkillAssessment\Workspace-LLM\exam008\deliver"
OUT = r"F:\AgentWorkArea\SkillAssessment\Test\Exam-008-星河追梦前10s素材源镜头提取\前10s七镜头_素材源提取.mp4"
TMP = os.path.join(BASE, "tmp")
os.makedirs(TMP, exist_ok=True)

b3 = os.path.join(TMP, "b3.mp4")
b1 = os.path.join(TMP, "b1.mp4")
subprocess.run([FF, "-y", "-f", "lavfi", "-i", "color=c=black:s=640x360:r=30",
                "-frames:v", "3", "-c:v", "libx264", "-pix_fmt", "yuv420p", b3],
               check=True, capture_output=True)
subprocess.run([FF, "-y", "-f", "lavfi", "-i", "color=c=black:s=640x360:r=30",
                "-frames:v", "1", "-c:v", "libx264", "-pix_fmt", "yuv420p", b1],
               check=True, capture_output=True)

clips = sorted(glob.glob(os.path.join(BASE, "clips", "S*.mp4")),
               key=lambda p: int(os.path.basename(p).split("_")[0][1:]))
print([os.path.basename(c)[:2] for c in clips])
order = [b3] + clips[:4] + [b1] + clips[4:]
list_path = os.path.join(TMP, "list.txt")
with open(list_path, "w", encoding="utf-8") as f:
    for p in order:
        f.write("file '%s'\n" % p.replace("\\", "/"))

subprocess.run([FF, "-y", "-f", "concat", "-safe", "0", "-i", list_path,
                "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                "-pix_fmt", "yuv420p", "-frames:v", "300", "-movflags", "+faststart", OUT],
               check=True, capture_output=True)
r = subprocess.run([FF, "-i", OUT, "-f", "null", "-"],
                   capture_output=True, text=True, errors="ignore")
m = re.findall(r"frame=\s*(\d+)", r.stderr)
print("frames", m[-1] if m else "?")
print("bytes", os.path.getsize(OUT))
