# Exam-004: key audio-visual sync table for the first 10s of the reference video
import subprocess, os, re, wave, struct, math, json, csv

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
E3 = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-003-星河追梦前10sBGM卡点版"
E = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-004-星河追梦前10s声画同步表"
REF = os.path.join(E3, "ref_source.mp4")
WAV = os.path.join(E, "ref_10s.wav")

# 1) audio
subprocess.run([FF, "-y", "-ss", "0", "-t", "10", "-i", REF, "-vn", "-ac", "1",
                "-ar", "22050", "-c:a", "pcm_s16le", WAV], capture_output=True)
w = wave.open(WAV, "rb"); sr = w.getframerate(); n = w.getnframes()
data = struct.unpack("<%dh" % n, w.readframes(n))
hop = int(sr * 0.01)
env = []
for i in range(0, n - hop, hop):
    s = sum(v * v for v in data[i:i + hop])
    env.append(math.sqrt(s / hop))
mx = max(env); env = [e / mx for e in env]
dif = [0] + [max(0, env[i] - env[i - 1]) for i in range(1, len(env))]
sm = [sum(dif[max(0, i - 1):i + 2]) / 3 for i in range(len(dif))]

def onsets(th, gap=6):
    out, i = [], 1
    while i < len(sm) - 1:
        if sm[i] > th and sm[i] >= sm[i - 1] and sm[i] >= sm[i + 1]:
            out.append((round(i * 0.01, 2), round(sm[i], 3))); i += gap
        else:
            i += 1
    return out

all_on = onsets(0.02)
strong = onsets(0.04)
loud10 = [round(sum(env[i:i + 10]) / 10, 3) for i in range(0, len(env) - 10, 10)]

# 2) scene cuts
r = subprocess.run([FF, "-hide_banner", "-t", "10", "-i", REF, "-vf",
                    "select=gt(scene\\,0.28),showinfo", "-f", "null", "-"],
                   capture_output=True, text=True, encoding="utf-8", errors="ignore")
cuts = sorted(set(round(float(m), 3) for m in re.findall(r"pts_time:([\d.]+)", r.stderr)))

# 3) frame motion + brightness (96x54 gray, 30fps)
pr = subprocess.run([FF, "-v", "quiet", "-i", REF, "-t", "10", "-vf",
                     "scale=96:54,fps=30,format=gray", "-f", "rawvideo", "-"],
                    capture_output=True)
W, H = 96, 54; fs = W * H
frames = [pr.stdout[i:i + fs] for i in range(0, len(pr.stdout) - fs + 1, fs)]
motion, bright = [], []
for k in range(1, len(frames)):
    a, b = frames[k - 1], frames[k]
    d = sum(abs(a[j] - b[j]) for j in range(fs)) / fs
    motion.append(d)
    bright.append(sum(b) / fs)
fps = 30.0
mo = motion; mean = sum(mo) / len(mo)
sd = math.sqrt(sum((x - mean) ** 2 for x in mo) / len(mo))
peaks = []
for i in range(1, len(mo) - 1):
    if mo[i] > mean + 1.3 * sd and mo[i] >= mo[i - 1] and mo[i] >= mo[i + 1]:
        t = round((i + 1) / fps, 2)
        if not peaks or t - peaks[-1][0] >= 0.2:
            peaks.append((t, round(mo[i], 1)))
top = sorted(peaks, key=lambda x: -x[1])[:10]

def nearest(t, arr):
    if not arr:
        return None, None
    best = min(arr, key=lambda x: abs(x[0] - t))
    return best[0], round((t - best[0]) * 1000)

rows = []
for c in cuts:
    at, off = nearest(c, all_on)
    verdict = "卡点" if abs(off) <= 80 else ("近同步" if abs(off) <= 160 else "错位")
    rows.append(("切点", c, f"镜头切换", "", f"音频起音 {at}s", off, verdict))
for t, s in all_on:
    if s >= 0.04 or t >= 7.5:
        vt, vk = None, None
        cand = [(x, "切点") for x in cuts] + [(p[0], "运动峰") for p in peaks]
        if cand:
            vt, kind = min(cand, key=lambda x: abs(x[0] - t))
            vk = kind
        off = round((vt - t) * 1000) if vt is not None else None
        verdict = "声先于画" if (off is not None and off > 80) else ("画先于声" if (off is not None and off < -80) else "同步")
        rows.append(("声音", t, f"起音(强度{s})", s, f"{vk} {vt}s", off, verdict))
rows.sort(key=lambda x: (x[1], x[0]))

out = {"cuts": cuts, "onsets": all_on, "strong_onsets": strong, "motion_top": top,
       "loud10": loud10, "fps": fps, "frames": len(frames)}
json.dump(out, open(os.path.join(E, "av_sync_data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

with open(os.path.join(E, "声画同步表.csv"), "w", newline="", encoding="utf-8-sig") as f:
    cw = csv.writer(f)
    cw.writerow(["时间s", "事件类型", "事件", "强度", "关联事件", "偏差ms(画-声)", "判定"])
    for r_ in rows:
        cw.writerow(list(r_.values()) if isinstance(r_, dict) else r_)

print("cuts:", cuts)
print("onsets(th.02) n=", len(all_on), all_on[:12], "...")
print("strong(th.04) n=", len(strong), strong)
print("motion top:", top[:6])
print("rows:", len(rows))
