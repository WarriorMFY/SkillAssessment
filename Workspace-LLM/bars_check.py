# -*- coding: utf-8 -*-
"""精确黑边检测:仅统计左侧70%宽度的行中位亮度,避开右上角水印"""
from PIL import Image
import numpy as np
import os

FRAME_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Workspace-LLM\frames"
shots = [("S1",1),("S2",60),("S3",112),("S4",140),("S5",175),("S6",240),("S7",288)]
print("镜号 | 上黑边 | 下黑边 | 有效高 | 遮幅比")
for sid, idx in shots:
    arr = np.asarray(Image.open(os.path.join(FRAME_DIR, f"f_{idx:04d}.png")).convert("RGB")).astype(np.float32)
    h, w = arr.shape[:2]
    core = arr[:, :int(w*0.70), :]
    rowmean = core.mean(axis=(1, 2))
    nonblack = np.where(rowmean > 10)[0]
    top, bottom = (0, h-1) if len(nonblack) == 0 else (nonblack[0], nonblack[-1])
    eff = bottom - top + 1
    print(f"{sid} | {top}px | {h-1-bottom}px | {eff}px | {w/eff:.2f}:1")
