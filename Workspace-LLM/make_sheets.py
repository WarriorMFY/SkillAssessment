# -*- coding: utf-8 -*-
"""生成切点附近帧的拼接图,用于人工核验"""
import cv2
import numpy as np
import glob, os

FRAME_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Workspace-LLM\frames"
OUT_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Workspace-LLM\sheets"
os.makedirs(OUT_DIR, exist_ok=True)

files = sorted(glob.glob(os.path.join(FRAME_DIR, "f_*.png")))

def sheet(name, idx_list, cols=5):
    imgs = []
    scale_w = 320
    for i in idx_list:
        img = cv2.imread(files[i])
        h, w = img.shape[:2]
        img = cv2.resize(img, (scale_w, int(h * scale_w / w)))
        cv2.rectangle(img, (0, 0), (scale_w - 1, 26), (0, 0, 0), -1)
        cv2.putText(img, f"f{i} t={i/30:.2f}s", (4, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 1)
        imgs.append(img)
    rows = []
    for r in range(0, len(imgs), cols):
        row = imgs[r:r + cols]
        while len(row) < cols:
            row.append(np.zeros_like(imgs[0]))
        rows.append(np.hstack(row))
    out = np.vstack(rows)
    path = os.path.join(OUT_DIR, f"{name}.jpg")
    cv2.imwrite(path, out, [cv2.IMWRITE_JPEG_QUALITY, 88])
    print(f"已生成: {path}")

# 各切点候选附近 ±3 帧
sheet("c00_start", list(range(0, 9)))            # 0.00-0.27s 片头起始
sheet("c01_3.33", list(range(96, 105)))          # 3.20-3.47s
sheet("c02_4.33", list(range(126, 135)))         # 4.20-4.47s
sheet("c03_5.30", list(range(155, 164)))         # 5.17-5.47s
sheet("c04_6.67", list(range(196, 214)))         # 6.53-7.13s (覆盖6.67与6.87两个候选)
sheet("c05_9.20", list(range(272, 281)))         # 9.07-9.37s

# 各镜头内的代表帧(每镜头首/中/尾),用于理解内容
groups = {
    "shotA_0.10-3.33": [3, 15, 30, 45, 60, 75, 90, 98],
    "shotB_3.33-4.33": [100, 106, 112, 118, 124, 128],
    "shotC_4.33-5.30": [130, 138, 146, 154, 157],
    "shotD_5.30-6.67": [159, 172, 185, 198],
    "shotE_6.67-9.20": [201, 210, 225, 240, 255, 270, 274],
    "shotF_9.20-10": [276, 280, 290, 299],
}
for gname, ids in groups.items():
    sheet(gname, ids, cols=6)
