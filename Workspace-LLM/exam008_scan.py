import os, subprocess, glob
from PIL import Image, ImageDraw
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "exam008", "scan")
os.makedirs(OUT, exist_ok=True)

vids = ["BV1S34y1Y7Lf", "BV1y8411G7PN", "BV1QK411f7rv"]
for bv in vids:
    src = os.path.join(BASE, "exam008", bv + ".mp4")
    fdir = os.path.join(OUT, bv)
    os.makedirs(fdir, exist_ok=True)
    for f in glob.glob(os.path.join(fdir, "*.jpg")):
        os.remove(f)
    subprocess.run([FF, "-y", "-i", src, "-vf", "fps=1,scale=320:-2", "-q:v", "3",
                    os.path.join(fdir, "f_%04d.jpg")], capture_output=True)
    files = sorted(glob.glob(os.path.join(fdir, "f_*.jpg")))
    cols = 10
    tw, th = 320, 180
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 18)), (12, 12, 12))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        im = Image.open(f).convert("RGB").resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 18)
        sheet.paste(im, (x, y))
        d.text((x + 4, y + th + 2), f"t={i}s", fill=(255, 220, 80))
    out = os.path.join(OUT, bv + "_sheet.jpg")
    sheet.save(out, quality=88)
    print(bv, len(files), "frames ->", out, sheet.size)
