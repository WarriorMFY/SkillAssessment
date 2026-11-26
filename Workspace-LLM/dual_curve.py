# Exam-004: dual-curve chart audio envelope vs visual motion
import subprocess, os, wave, struct, math
from PIL import Image, ImageDraw, ImageFont

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
E = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-004-星河追梦前10s声画同步表"
REF = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-003-星河追梦前10sBGM卡点版\ref_source.mp4"

w = wave.open(os.path.join(E, "ref_10s.wav"), "rb"); sr = w.getframerate(); n = w.getnframes()
data = struct.unpack("<%dh" % n, w.readframes(n))
hop = int(sr * 0.01)
env = []
for i in range(0, n - hop, hop):
    s = sum(v * v for v in data[i:i + hop])
    env.append(math.sqrt(s / hop))
env = [e / max(env) for e in env]

pr = subprocess.run([FF, "-v", "quiet", "-i", REF, "-t", "10", "-vf",
                     "scale=96:54,fps=30,format=gray", "-f", "rawvideo", "-"], capture_output=True)
fs = 96 * 54; fr = [pr.stdout[i:i + fs] for i in range(0, len(pr.stdout) - fs + 1, fs)]
mo = []
for k in range(1, len(fr)):
    mo.append(sum(abs(fr[k - 1][j] - fr[k][j]) for j in range(fs)) / fs)
mmax = max(mo)

W, H = 1600, 560
img = Image.new("RGB", (W, H), (12, 12, 16)); d = ImageDraw.Draw(img)
F = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 17); FS = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 12)
L, R = 60, W - 30; X = lambda t: L + t / 10 * (R - L)

# panels
a0, a1 = 70, 260      # audio panel
m0, m1 = 330, 470     # motion panel
for (p0, p1) in [(a0, a1), (m0, m1)]:
    d.rectangle([L, p0, R, p1], outline=(60, 60, 70))
d.text((L, 6), "上：声音 RMS 包络（蓝）", font=F, fill=(90, 200, 255))
d.text((L + 260, 6), "下：画面运动 MAD（橙）｜绿带=镜头段，红线=切点", font=F, fill=(255, 180, 100))

for i in range(0, len(env) - 1, 1):
    x1, y1 = X(i * 0.01), a1 - env[i] * (a1 - a0)
    x2, y2 = X((i + 1) * 0.01), a1 - env[min(i + 1, len(env) - 1)] * (a1 - a0)
    d.line([(x1, y1), (x2, y2)], fill=(80, 190, 255), width=2)
for i in range(len(mo) - 1):
    t = (i + 1) / 30
    x1, y1 = X(t), m1 - mo[i] / mmax * (m1 - m0)
    x2, y2 = X(t + 1 / 30), m1 - mo[i + 1] / mmax * (m1 - m0)
    d.line([(x1, y1), (x2, y2)], fill=(255, 160, 70), width=2)

CUTS = [0.100, 3.333, 4.333, 5.300, 6.900, 9.200]
SHOTS = [(1, 0.0, 0.1), (2, 0.1, 3.333), (3, 3.333, 4.330), (4, 4.333, 5.297),
         (5, 5.300, 6.867), (6, 6.900, 9.197), (7, 9.200, 10.0)]
for no, a, b in SHOTS:
    d.rectangle([X(a), m1 + 2, X(b), m1 + 16], fill=(30, 90, 50))
    d.text(((X(a) + X(b)) / 2 - 10, m1 + 20), f"S{no}", font=FS, fill=(120, 255, 150))
for t in CUTS:
    d.line([(X(t), a0 - 12), (X(t), m1 + 16)], fill=(255, 80, 80), width=2)
    d.text((X(t) + 3, a0 - 26), f"{t:.2f}", font=FS, fill=(255, 150, 150))
for t, lab, row in [(7.69, "鼓组强击 −20ms", 0), (8.04, "最强击（音乐自走）", 1), (8.86, "二次强击，340ms 后切", 0), (9.73, "重击 −60ms", 1)]:
    d.line([(X(t), a1 - 4), (X(t), a1 + 6)], fill=(255, 240, 120), width=2)
    d.text((X(t) - 40, a1 + 10 + row * 24), f"{t}s  {lab}", font=FS, fill=(255, 240, 120))
for t in range(0, 11):
    d.line([(X(t), m1 + 16), (X(t), m1 + 20)], fill=(120, 120, 130))
    d.text((X(t) - 8, m1 + 38), f"{t}s", font=FS, fill=(150, 150, 160))
img.save(os.path.join(E, "声画双曲线对照.jpg"), quality=90)
print("dual curve done")
