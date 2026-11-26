# -*- coding: utf-8 -*-
"""用 PIL 重新生成七镜头代表帧图(支持中文标签)"""
from PIL import Image, ImageDraw, ImageFont
import glob, os

FRAME_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Workspace-LLM\frames"
TEST_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-001-星河追梦前10秒镜头切分"
FONT = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 18)

files = sorted(glob.glob(os.path.join(FRAME_DIR, "f_*.png")))
shots = [
    ("镜头1  0.00-0.10s  片头标题「星河追梦」", 1),
    ("镜头2  0.10-3.33s  轨道日出", 60),
    ("镜头3  3.33-4.33s  蓝色地球与空间站亮点", 112),
    ("镜头4  4.33-5.30s  空间站舱体与国旗", 140),
    ("镜头5  5.30-6.87s  空间站剪影·日落(淡出)", 175),
    ("镜头6  6.87-9.20s  发射塔待发(淡入·字幕)", 240),
    ("镜头7  9.20-10.00s 火箭点火升空", 288),
]
W, TH, PAD = 420, 30, 6
tiles = []
for label, idx in shots:
    im = Image.open(files[idx]).convert("RGB")
    im = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS)
    tile = Image.new("RGB", (W, im.height + TH), (0, 0, 0))
    tile.paste(im, (0, TH))
    d = ImageDraw.Draw(tile)
    d.text((6, 4), label, font=FONT, fill=(255, 230, 80))
    tiles.append(tile)

cols = 3
tw, th = W + PAD, tiles[0].height + PAD
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw + PAD, rows * th + PAD), (20, 20, 20))
for i, t in enumerate(tiles):
    r, c = divmod(i, cols)
    sheet.paste(t, (PAD + c * tw, PAD + r * th))

out = os.path.join(TEST_DIR, "seven_shots.jpg")
sheet.save(out, quality=90)
print("已生成:", out, os.path.getsize(out))
