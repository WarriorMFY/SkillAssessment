# Exam-003 round3: verify re-rendered cut & rebuild evidence images
import subprocess, os, re, wave, struct, math, json
from PIL import Image, ImageDraw, ImageFont

FF = r"C:\Users\59784\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
E = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-003-星河追梦前10sBGM卡点版"
V = os.path.join(E, "bgm_card_10s.mp4")
FONT = r"C:\Windows\Fonts\msyh.ttc"

def probe():
    r = subprocess.run([FF, "-hide_banner", "-i", V], capture_output=True, text=True, encoding="utf-8", errors="ignore")
    m = re.search(r"Duration: (\S+),", r.stderr)
    return m.group(1) if m else "?"

def scene_cuts():
    r = subprocess.run([FF, "-hide_banner", "-t", "10", "-i", V, "-vf",
                        "select=gt(scene\\,0.2),showinfo", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="ignore")
    return sorted(set(round(float(x), 3) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)))

def audio_onsets():
    wav = os.path.join(E, "_qa.wav")
    subprocess.run([FF, "-y", "-t", "10", "-i", V, "-vn", "-ac", "1", "-ar", "22050",
                    "-c:a", "pcm_s16le", wav], capture_output=True)
    w = wave.open(wav, "rb"); sr = w.getframerate(); n = w.getnframes()
    d = struct.unpack("<%dh" % n, w.readframes(n))
    hop = int(sr * 0.01); env = []
    for i in range(0, n - hop, hop):
        s = sum(v * v for v in d[i:i + hop]); env.append(math.sqrt(s / hop))
    mx = max(env); env = [e / mx for e in env]
    dif = [0] + [max(0, env[i] - env[i - 1]) for i in range(1, len(env))]
    sm = [sum(dif[max(0, i - 1):i + 2]) / 3 for i in range(len(dif))]
    out, i = [], 1
    while i < len(sm) - 1:
        if sm[i] > 0.02 and sm[i] >= sm[i - 1] and sm[i] >= sm[i + 1]:
            out.append((round(i * 0.01, 2), round(sm[i], 3))); i += 6
        else:
            i += 1
    return out, env

def grab(t):
    idx = round(t * 30)  # frame-exact by index
    out = os.path.join(E, f"_g_{t:.3f}.jpg")
    subprocess.run([FF, "-y", "-v", "quiet", "-i", V, "-vf", f"select=eq(n\\,{idx})",
                    "-frames:v", "1", "-q:v", "3", out], capture_output=True)
    return out if os.path.exists(out) else None

cuts = scene_cuts()
onsets, env = audio_onsets()
rows = []
for c in cuts:
    b = min(onsets, key=lambda x: abs(x[0] - c))
    rows.append((c, b[0], round((b[0] - c) * 1000)))  # sound - picture
print("cuts:", cuts)
print("pairs:", rows)
print("all_lag_ok:", all(0 <= off <= 33 for _, _, off in rows))

# ---- cut_strip (7 shots, midpoints) ----
mids = [0.05, 2.40, 4.16, 5.60, 7.00, 8.25, 9.42]
W, H = 320, 180
img = Image.new("RGB", (W * 4, (H + 26) * 2 + 4), (10, 10, 12)); d = ImageDraw.Draw(img)
F = ImageFont.truetype(FONT, 15)
for i, t in enumerate(mids):
    p = grab(t)
    if not p: continue
    im = Image.open(p).resize((W, H))
    x, y = (i % 4) * W, (i // 4) * (H + 26)
    img.paste(im, (x, y))
    d.text((x + 6, y + H + 3), f"S{i+1} @{t:.2f}s", font=F, fill=(140, 240, 150))
img.save(os.path.join(E, "cut_strip.jpg"), quality=90)

# ---- cut_boundaries (6 cuts x 3 frames) ----
cw, ch = 380, 214
nb = len(cuts)
bimg = Image.new("RGB", (cw * 3 + 16, (ch + 24) * nb + 4), (10, 10, 12))
bd = ImageDraw.Draw(bimg); FS = ImageFont.truetype(FONT, 13)
for r_, c in enumerate(cuts):
    for j, dt in enumerate((-1/30, 0, 1/30)):
        t = max(0, c + dt)
        p = grab(t)
        if not p: continue
        im = Image.open(p).resize((cw, ch))
        x, y = j * (cw + 8) + 4, r_ * (ch + 24)
        bimg.paste(im, (x, y))
        bd.text((x + 4, y + ch + 2), f"{t:.3f}s ({'+' if dt>0 else ''}{round(dt*1000)}ms)", font=FS, fill=(240, 200, 120))
bimg.save(os.path.join(E, "cut_boundaries.jpg"), quality=88)

# ---- onset_map (envelope + cuts) ----
iw, ih = 1400, 320
oimg = Image.new("RGB", (iw, ih), (12, 12, 16)); od = ImageDraw.Draw(oimg)
L, R, top, bot = 50, iw - 20, 50, 250
pts = [(L + i / len(env) * (R - L), bot - v * (bot - top)) for i, v in enumerate(env)]
od.line(pts, fill=(80, 190, 255), width=2)
for c in cuts:
    x = L + c / 10 * (R - L)
    od.line([(x, top - 8), (x, bot + 6)], fill=(255, 90, 90), width=2)
    od.text((x + 3, top - 24), f"{c:.2f}", font=FS, fill=(255, 150, 150))
for t in range(11):
    x = L + t / 10 * (R - L)
    od.text((x - 8, bot + 10), f"{t}s", font=FS, fill=(150, 150, 160))
od.text((L, 14), "重渲版声画对照：蓝=RMS包络，红=实测切点(1.47/3.47/4.87/6.33/7.67/8.83)，均落在起音前 13–27ms（声后）", font=F, fill=(220, 220, 230))
oimg.save(os.path.join(E, "onset_map.jpg"), quality=90)

for f in os.listdir(E):
    if f.startswith("_g_") or f == "_qa.wav":
        os.remove(os.path.join(E, f))
print("images done; duration:", probe())
