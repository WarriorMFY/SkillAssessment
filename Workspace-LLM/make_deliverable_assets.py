# -*- coding: utf-8 -*-
"""生成交付物:全程缩略时间轴拼图(0-12s,每0.5s一帧) + 各镜头证据帧"""
import cv2
import numpy as np
import glob, os

FRAME_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Workspace-LLM\frames"
TEST_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Test\Exam-001-星河追梦前10秒镜头切分"
os.makedirs(TEST_DIR, exist_ok=True)

files = sorted(glob.glob(os.path.join(FRAME_DIR, "f_*.png")))

def imwrite_u(path, img, quality=90):
    """兼容中文路径的 JPEG 写入(cv2.imwrite 在 Windows 上不支持非ASCII路径)"""
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, quality])
    if not ok:
        raise RuntimeError(f"encode failed: {path}")
    with open(path, "wb") as f:
        f.write(buf.tobytes())
    if not os.path.exists(path):
        raise RuntimeError(f"write failed: {path}")

# 时间轴拼图:每0.5s一帧(0.0~12.0s 共25帧),5列
idxs = [int(t * 30) for t in np.arange(0, 12.0, 0.5)]
cols, scale_w = 5, 300
imgs = []
cut_set = {3, 100, 130, 159, 207, 276}
for i in idxs:
    img = cv2.imread(files[i])
    h, w = img.shape[:2]
    img = cv2.resize(img, (scale_w, int(h * scale_w / w)))
    cv2.rectangle(img, (0, 0), (scale_w - 1, 24), (0, 0, 0), -1)
    cv2.putText(img, f"{i/30:5.2f}s", (4, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 1)
    imgs.append(img)
rows = []
for r in range(0, len(imgs), cols):
    row = imgs[r:r + cols]
    while len(row) < cols:
        row.append(np.zeros_like(imgs[0]))
    rows.append(np.hstack(row))
out = np.vstack(rows)
p = os.path.join(TEST_DIR, "timeline_0.5s.jpg")
imwrite_u(p, out)
print("已生成:", p, os.path.getsize(p))

# 各镜头代表帧(用于答案附录):镜头号+代表帧
shots = {
    "S1_片头标题": 1,
    "S2_轨道日出": 60,
    "S3_蓝色地球与空间站亮点": 112,
    "S4_空间站与国旗": 140,
    "S5_空间站剪影与日落": 175,
    "S6_发射塔架待发": 240,
    "S7_火箭点火升空": 288,
}
cols2, scale_w2 = 4, 380
imgs = []
for name, i in shots.items():
    img = cv2.imread(files[i])
    h, w = img.shape[:2]
    img = cv2.resize(img, (scale_w2, int(h * scale_w2 / w)))
    cv2.rectangle(img, (0, 0), (scale_w2 - 1, 26), (0, 0, 0), -1)
    cv2.putText(img, f"{name}  {i/30:.2f}s", (4, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
    imgs.append(img)
rows = []
for r in range(0, len(imgs), cols2):
    row = imgs[r:r + cols2]
    while len(row) < cols2:
        row.append(np.zeros_like(imgs[0]))
    rows.append(np.hstack(row))
p2 = os.path.join(TEST_DIR, "seven_shots.jpg")
imwrite_u(p2, np.vstack(rows))
print("已生成:", p2, os.path.getsize(p2))
