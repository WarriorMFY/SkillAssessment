# -*- coding: utf-8 -*-
"""收尾核验:全帧 MAD/histCorr 序列 + 淡出淡入区逐帧亮度曲线"""
import cv2
import numpy as np
import glob, os

FRAME_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Workspace-LLM\frames"
files = sorted(glob.glob(os.path.join(FRAME_DIR, "f_*.png")))
small_prev = None
print("=== 全序列 MAD 序列(仅列 MAD>2.0 的帧,标注时间) ===")
for i, f in enumerate(files):
    img = cv2.imread(f)
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    s = cv2.resize(g, (320, 180)).astype(np.float32)
    if small_prev is not None:
        mad = float(np.mean(np.abs(s - small_prev)))
        if mad > 2.0:
            print(f"f{i-1}->f{i}  t={i/30:6.2f}s  MAD={mad:6.2f}")
    small_prev = s

print("\n=== 6.5~7.2s 逐帧平均亮度(判断淡出/淡入) ===")
for i in range(195, 217):
    img = cv2.imread(files[i])
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    print(f"f{i}  t={i/30:5.2f}s  meanLum={g.mean():6.2f}")
