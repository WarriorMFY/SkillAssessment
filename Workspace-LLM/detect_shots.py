# -*- coding: utf-8 -*-
"""镜头切分检测:PySceneDetect + 帧差法交叉验证(前10秒)"""
import numpy as np
import cv2
import glob, os

FRAME_DIR = r"d:\Data\QoderWorkArea\SkillAssessment\Workspace-LLM\frames"
FPS = 30.0
END_FRAME = 300  # 10s * 30fps = 从 frame 0 到 frame 299(含),帧序号 300 即 t=10.0s 起点,归入"10秒后"

files = sorted(glob.glob(os.path.join(FRAME_DIR, "f_*.png")))
print(f"总帧数: {len(files)}")

# ---------- 1) 逐帧差异指标 ----------
prev_gray = None
rows = []
for i, f in enumerate(files):
    img = cv2.imread(f)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    # 缩略图加速
    small = cv2.resize(gray, (320, 180))
    hist = cv2.calcHist([img], [0, 1, 2], None, [8, 8, 8], [0, 256, 0, 256, 0, 256])
    hist = cv2.normalize(hist, hist).flatten()
    if prev_gray is not None:
        mad = float(np.mean(np.abs(small - prev_small)))
        p95 = float(np.percentile(np.abs(small - prev_small), 95))
        # 直方图相关性(1=完全相同)
        hcorr = float(cv2.compareHist(prev_hist, hist, cv2.HISTCMP_CORREL))
        rows.append((i, mad, p95, hcorr))
    prev_small, prev_hist, prev_gray = small, hist, gray

rows_arr = np.array([(a, b, c) for _, a, b, c in rows])  # mad, p95, hcorr
mad_vals = rows_arr[:, 0]
p95_vals = rows_arr[:, 1]
hcorr_vals = rows_arr[:, 2]

print("\n=== 前10秒内 MAD(平均绝对差) 周期性峰值,按 MAD 降序 top30 ===")
cand = [(i, mad, p95, hcorr) for (i, mad, p95, hcorr) in rows if i <= END_FRAME]
cand_sorted = sorted(cand, key=lambda x: -x[1])[:30]
for i, mad, p95, hcorr in cand_sorted:
    t_prev = (i - 1) / FPS
    t_cur = i / FPS
    print(f"帧{i-1:>3}->{i:>3}  t={t_prev:5.2f}s->{t_cur:5.2f}s  MAD={mad:7.2f}  P95={p95:7.1f}  histCorr={hcorr:6.3f}")

# 全局统计用于阈值参考
base = mad_vals[mad_vals < np.percentile(mad_vals, 90)]
print(f"\n全局 MAD 中位数: {np.median(mad_vals):.2f}; 90分位: {np.percentile(mad_vals,90):.2f}; 99分位: {np.percentile(mad_vals,99):.2f}")

# ---------- 2) PySceneDetect ----------
from scenedetect import open_video, SceneManager
from scenedetect.detectors import ContentDetector, AdaptiveDetector, ThresholdDetector

video_path = r"d:\Data\QoderWorkArea\SkillAssessment\Workspace-LLM\first12s.mp4"
for name, det in [
    ("ContentDetector(th=27,默认)", ContentDetector(threshold=27.0)),
    ("ContentDetector(th=15,敏感)", ContentDetector(threshold=15.0)),
    ("AdaptiveDetector(默认)", AdaptiveDetector()),
]:
    video = open_video(video_path)
    sm = SceneManager()
    sm.add_detector(det)
    sm.detect_scenes(video, end_time=10.0)  # 只检测前10秒
    scenes = sm.get_scene_list(start_in_scene=True)
    print(f"\n=== {name}: 前10秒检测到 {len(scenes)} 个镜头(即 {len(scenes)-1} 个切点) ===")
    for idx, (s, e) in enumerate(scenes):
        print(f"  镜头{idx+1}: {s.get_seconds():6.3f}s - {e.get_seconds():6.3f}s")
