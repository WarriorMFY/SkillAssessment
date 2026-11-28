import os, glob
from PIL import Image, ImageDraw
root = r"F:\AgentWorkArea\SkillAssessment\Test\Exam-004-星河追梦后20s素材查找与归档\Test-001"
d = os.path.join(root, "_work", "clipcheck")
files = sorted(glob.glob(os.path.join(d, "*.jpg")))
cols, cw, ch = 4, 360, 210
rows = (len(files) + cols - 1) // cols
canvas = Image.new("RGB", (cols * cw, rows * ch), (12, 12, 14))
dr = ImageDraw.Draw(canvas)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    im.thumbnail((cw, ch - 18))
    x = (i % cols) * cw
    y = (i // cols) * ch
    canvas.paste(im, (x + (cw - im.width) // 2, y + (ch - 18 - im.height) // 2))
    dr.text((x + 6, y + ch - 16), os.path.basename(f)[:-4], fill=(255, 220, 120))
out = os.path.join(root, "_work", "clip_overview.jpg")
canvas.save(out, quality=88)
print("WROTE", out, len(files))
