# -*- coding: utf-8 -*-
"""音轨一致性：成片 vs 原片 0-30s 解码后逐样本相关"""
import subprocess, wave, array, math

W = r"f:\AgentWorkArea\SkillAssessment\Test\Exam-006-星河追梦前30s成片复刻\Test-001\_work"
FF = r"E:\SoftWare\Python\lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win64-v4.2.2.exe"

def dec(src, dst, ss="0", t="30"):
    subprocess.run([FF, "-y", "-hide_banner", "-loglevel", "error", "-ss", ss, "-t", t,
                    "-i", src, "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", dst], check=True)

dec(W + r"\draft30.mp4", W + r"\d_draft.wav")
dec(W + r"\orig_a.m4s", W + r"\d_orig.wav")
dec(W + r"\seg0_10.mp4", W + r"\d_seg.wav", "0", "10")

def read(p):
    w = wave.open(p, "rb")
    a = array.array("h"); a.frombytes(w.readframes(w.getnframes())); w.close()
    return a

a = read(W + r"\d_draft.wav"); b = read(W + r"\d_orig.wav"); s = read(W + r"\d_seg.wav")
n = min(len(a), len(b))
sa = sum(x*x for x in a[:n]); sb = sum(x*x for x in b[:n]); sab = sum(a[i]*b[i] for i in range(n))
corr = sab / math.sqrt(sa*sb) if sa and sb else 0.0
print("corr(draft,orig) = %.6f  (n=%d, 30s@16k)" % (corr, n))

# 0-10s 段：半成品音轨 vs 原片（半成品音轨是 22050 重采样，只做包络相关）
def env(x, blk=160):
    return [math.sqrt(sum(v*v for v in x[i:i+blk])/blk + 1e-9) for i in range(0, len(x)-blk, blk)]
ea, es = env(a[:160000]), env(s)
m = min(len(ea), len(es))
num = sum(ea[i]*es[i] for i in range(m)); da = math.sqrt(sum(v*v for v in ea[:m])); db = math.sqrt(sum(v*v for v in es[:m]))
print("env_corr(first10s draft vs seg) = %.4f" % (num/(da*db) if da*db else 0))
