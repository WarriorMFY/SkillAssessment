# SkillAssessment

评估大模型/智能体基础认知能力的考试工作区。规则见 `AGENTS.md`，考试记录见各 `Exam-*/result.md`。

## 入库策略（Plan A）

- **入库**：全部文本（md/csv/json）、`result.md`、`Out/`（交接说明 + 唯一交付物）、素材旁车 JSON（含直链/字节数/版权）、thumb/frame 小图、工作脚本。
- **不入库**（体积大、可重建或可按直链重下）：`archive/S*/*.mp4|webm`、`_preview/`、`_sheets/`、`*.wav`、参考长视频、`Workspace-LLM/frames/`、中间渲染件（`_silent.mp4`、`vs_reference.mp4` 等）。
- 预计仓库体积：**约 10–20MB**（全量约 1.0–1.1GB）。

## 后继接手：按单取件三步（不重复检索）

1. 定位候选：`rg "S7" Test/Exam-002-.../Test-001/archive/archive_index.csv`（含分辨率/时长/体积/评级/取用区间）。
2. 读旁车 JSON 拿直链：`archive/S7/xxx.json` → `url` / `nasa_url` / `page` + `bytes`。
3. 下载并校验字节数，再按需求单裁剪：
   - NASA 直链：`curl -L -o clip.mp4 "<video_url>"`
   - Commons 大文件：`yt-dlp "<url>"` 或 `curl -L`

> 例：S3 的 `WC_Hurricane_Erin...json` 内即含 `upload.wikimedia.org/...webm` 直链与 `bytes`（15,491,535），下载后比对字节数即可确认完整性。

## 初始化

```bash
git init
git add .
git commit -m "init: SkillAssessment text/index snapshot (Plan A)"
```

验证忽略是否生效：`git check-ignore -v "Test/Exam-002-星河追梦前10s素材查找需求单/Test-001/archive/S4/WC_Russian_Spacewalk_56_Nov_23_2022_jsc2022m000274_Russian_Spac.webm"`
