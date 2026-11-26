# -*- coding: utf-8 -*-
"""Exam-002: 生成 7 镜头参考帧(带镜号/时间码标签) + 自动检测黑边遮幅比例"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os

FRAME_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Workspace-LLM\frames"
TEST_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单"
REF_DIR = os.path.join(TEST_DIR, "ref_frames")
os.makedirs(REF_DIR, exist_ok=True)
FONT = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 22)

shots = [
    ("S1", 1,   "0.00-0.10s", "片头标题·荒漠星球漫步"),
    ("S2", 60,  "0.10-3.33s", "轨道日出·航天器剪影"),
    ("S3", 112, "3.33-4.33s", "蓝色地球·空间站亮点"),
    ("S4", 140, "4.33-5.30s", "空间站舱体·国旗"),
    ("S5", 175, "5.30-6.87s", "空间站剪影·日落"),
    ("S6", 240, "6.87-9.20s", "发射塔架待发"),
    ("S7", 288, "9.20-10.00s", "火箭点火升空"),
]

print("镜号 | 黑边检测(上/下) | 有效画面高度 | 遮幅比")
for sid, idx, tc, name in shots:
    p = os.path.join(FRAME_DIR, f"f_{idx:04d}.png")
    im = Image.open(p).convert("RGB")
    arr = np.asarray(im).astype(np.float32)
    rowmax = arr.max(axis=(1, 2))  # 每行最大亮度
    nonblack = np.where(rowmax > 20)[0]
    top, bottom = (0, arr.shape[0] - 1) if len(nonblack) == 0 else (nonblack[0], nonblack[-1])
    eff_h = bottom - top + 1
    ratio = arr.shape[1] / eff_h
    print(f"{sid} | {top} / {arr.shape[0]-1-bottom} | {eff_h}px | {ratio:.2f}:1")
    # 保存带标签参考帧(原样包含黑边,加顶部标签条)
    TH = 34
    tile = Image.new("RGB", (im.width, im.height + TH), (15, 15, 15))
    tile.paste(im, (0, TH))
    d = ImageDraw.Draw(tile)
    d.text((8, 5), f"【{sid}】{tc}  {name}    (参考帧 f{idx}, t={idx/30:.2f}s)", font=FONT, fill=(255, 230, 80))
    out = os.path.join(REF_DIR, f"{sid}.jpg")
    tile.save(out, quality=92)
    print("   ->", out)
