import os, subprocess, glob
from PIL import Image, ImageDraw
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "exam008", "fine")
os.makedirs(OUT, exist_ok=True)

jobs = [
    ("A_montage_0_14", "BV1S34y1Y7Lf", 0, 14, 4),
    ("B_pad_18_45", "BV1y8411G7PN", 18, 45, 2),
    ("C_station_55_80", "BV1y8411G7PN", 55, 80, 2),
]
for name, bv, ss, dur, fps in jobs:
    src = os.path.join(BASE, "exam008", bv + ".mp4")
    fdir = os.path.join(OUT, name)
    os.makedirs(fdir, exist_ok=True)
    for f in glob.glob(os.path.join(fdir, "*.jpg")):
        os.remove(f)
    subprocess.run([FF, "-y", "-ss", str(ss), "-t", str(dur), "-i", src,
                    "-vf", f"fps={fps},scale=320:-2", "-q:v", "3",
                    os.path.join(fdir, "f_%04d.jpg")], capture_output=True)
    files = sorted(glob.glob(os.path.join(fdir, "f_*.jpg")))
    cols = 8
    tw, th = 320, 180
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 18)), (12, 12, 12))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        im = Image.open(f).convert("RGB").resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 18)
        sheet.paste(im, (x, y))
        t = ss + i / fps
        d.text((x + 4, y + th + 2), f"{t:.2f}s", fill=(255, 220, 80))
    out = os.path.join(OUT, name + ".jpg")
    sheet.save(out, quality=90)
    print(name, len(files), out)
