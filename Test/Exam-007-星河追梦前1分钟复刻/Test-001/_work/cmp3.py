# -*- coding: utf-8 -*-
"""第三版 draft60 vs orig 21点对照拼图（上=orig 下=draft）+ 史料/塔架重点大图"""
import os, subprocess
from PIL import Image, ImageDraw

W = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-007-星河追梦前1分钟复刻\Test-001\_work"
E6 = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-006-星河追梦前30s成片复刻\Test-001\_work"
FF = r"E:\SoftWare\Python\lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win64-v4.2.2.exe"
DRAFT = os.path.join(W, "draft60.mp4")
ORIG = os.path.join(E6, "orig_v.m4s")

pts = [31.7, 34.6, 36.2, 37.8, 40.1, 41.7, 42.9, 43.8, 45.1, 47.8, 50.0,
       50.9, 51.9, 52.9, 53.8, 54.8, 55.7, 56.6, 57.6, 58.8, 59.7]

def grab(src, t, out):
    subprocess.run([FF, "-y", "-hide_banner", "-loglevel", "error", "-ss", "%.2f" % t,
                    "-i", src, "-frames:v", "1", "-q:v", "3", out],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

cdir = os.path.join(W, "cmp3")
os.makedirs(cdir, exist_ok=True)
g_imgs = []
for i, t in enumerate(pts):
    po = os.path.join(cdir, "o%02d.jpg" % i)
    pd = os.path.join(cdir, "d%02d.jpg" % i)
    grab(ORIG, t, po)
    grab(DRAFT, t, pd)
    g_imgs.append((t, po, pd))

CELL_W, CELL_H = 320, 180
sheet = Image.new("RGB", (CELL_W * 7, (CELL_H * 2 + 18) * 3), (16, 16, 16))
dr = ImageDraw.Draw(sheet)
for i, (t, po, pd) in enumerate(g_imgs):
    col, row = i % 7, i // 7
    x = col * CELL_W
    y = row * (CELL_H * 2 + 18)
    dr.text((x + 4, y + 2), "#%d %.1fs  orig" % (i + 1, t), fill=(255, 230, 120))
    if os.path.exists(po):
        sheet.paste(Image.open(po).convert("RGB").resize((CELL_W, CELL_H)), (x, y + 16))
    dr.text((x + 4, y + 16 + CELL_H + 1), "draft60 v3", fill=(120, 230, 255))
    if os.path.exists(pd):
        sheet.paste(Image.open(pd).convert("RGB").resize((CELL_W, CELL_H)), (x, y + 16 + CELL_H + 16))
out1 = os.path.join(W, "cmp3_3060.jpg")
sheet.save(out1, quality=88)
print("SHEET", out1, sheet.size)

# 重点大图：史料 10-14 + 塔架 20-21（orig|draft 上下，宽 640）
focus = [9, 10, 11, 12, 13, 19, 20]
CW, CH = 640, 360
big = Image.new("RGB", (CW * len(focus), CH * 2 + 20), (16, 16, 16))
db = ImageDraw.Draw(big)
for j, i in enumerate(focus):
    t, po, pd = g_imgs[i]
    x = j * CW
    db.text((x + 6, 2), "#%d %.1fs orig" % (i + 1, t), fill=(255, 230, 120))
    if os.path.exists(po):
        big.paste(Image.open(po).convert("RGB").resize((CW, CH)), (x, 20))
    db.text((x + 6, 20 + CH + 2), "draft v3", fill=(120, 230, 255))
    if os.path.exists(pd):
        big.paste(Image.open(pd).convert("RGB").resize((CW, CH)), (x, 20 + CH + 18))
out2 = os.path.join(W, "cmp3_focus.jpg")
big.save(out2, quality=88)
print("FOCUS", out2, big.size)
