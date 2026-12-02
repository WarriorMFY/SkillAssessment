# Avatar 虚拟星球技术 — 采访事实清单（工作稿）

> 用途：Exam-006 交付文档的素材底稿。所有条目附来源编号，正式报告按 S/A/B/C 分级。
> 时间：2026-12-02 15:08 起。

## 0. 影片与规模

| 事实 | 数值 | 来源 |
|---|---|---|
| 《阿凡达》上映 | 2009-12-18（北美） | 公开资料 |
| 《阿凡达》预算 | 2.37 亿美元（另宣传 1.5 亿） | S02/S03 |
| 《阿凡达》VFX 镜头 | 约 1,600 个；60% 画面 CG、40% 实拍 | S02/S03 |
| 《阿凡达》数据量 | 约 1 PB | S10 |
| 《阿凡达》参与 | 48 家公司、1,858 人 | S02 |
| 《阿凡达》单帧平均工时 | 4 万人工小时 | S02 |
| 《水之道》VFX 镜头 | 3,240 个，其中 2,225 个涉水 | S05/S10 |
| 《水之道》数据量 | 18.5 PB（首部 1 PB 的 18.5 倍） | S06/S10 |
| 《水之道》渲染 | 约 33 亿线程小时；单帧 8,000 线程小时≈3,000 vCPU×1h；AWS 承担 38% | S06/S10 |
| 《水之道》团队 | Wētā FX 约 1,700 人；10 个 VFX 组、200+ 合成师、101 位灯光 TD | S05/S07 |
| 《水之道》场景复杂度 | 梅卡伊纳村 2,300 种独特资产、660 亿实例化对象 | S07 |
| 《火与烬》VFX 镜头 | 3,100+；火焰镜头 1,000+；水效镜头 2,000+（一说） | S11/S12/S13 |
| 《火与烬》面部镜头 | 30 位有台词角色、2,500+ 面部动作镜头 | S11 |
| 《火与烬》上映 | 2025-12-19 | 公开资料 |

## 1. 世界观（Pandora canon）

- 潘多拉是气态巨行星 Polyphemus 的第五颗卫星，Polyphemus 绕半人马座 α A 星运行；距地球约 4.423 光年。
- Polyphemus 有 14 颗卫星（含潘多拉），夜空中可同时看到 2–3 颗月亮；几乎每天发生食。
- 潘多拉大小接近地球，重力比地球低约 20%（0.8 g）；大气更稠密。
- 大气成分：N₂/O₂ 为主，CO₂ 约 18%、氙约 5.5%，含氨、甲烷、氰化氢；人类无面罩数秒内昏迷。
- 超导矿石 unobtanium 的强磁场使巨型岩体悬浮 → 哈利路亚山（人类命名）/ 雷岩（Na'vi）。
- 生物设计：多数陆生动物六肢、四眼；飞行生物四翼+两腿；Na'vi 为四足型（tetrapod）。
- 生物发光遍布陆/海/淡水生态；Eywa = 行星级生物神经网络（菌根网络放大），tsaheylu 为神经接口。
- Na'vi 语言：Paul Frommer（USC）2005 年起、4 年构建；初始约 1,000 词；挤喉音 px/tx/kx；格标记、动词中缀、八进制。
- 设计灵感：张家界/黄山/桂林喀斯特地貌；卡梅隆深潜见到的深海生物发光；猫科面部+狐猴眼睛。
- 设计流程：Cameron 首批草图 → Wayne Barlowe / Neville Page / Yuri Bartoli / Jordu Schell 等数百张草图与雕塑 → Stan Winston 团队细化皮肤/条纹/发光图案。
- 生物设计寓意法：Cameron 要求每个设计回答“寓意是什么”；Ikran = “外星的鹰”，Thanator = “雨林最大最坏的陆地掠食者”；配色参考箭毒蛙与热带礁鱼。
- 不能用金属的设定 → 骨、水晶、皮革材质体系，反向约束道具/服装设计。

## 2. 表演捕捉 / 面部

### 2009
- 术语：Cameron 坚持 “performance capture” 而非 motion capture。
- 舞台 “The Volume”：Playa Vista 摄影棚（园区 280,000 sq ft），比常规动捕舞台大约 6 倍。
- 顶部 140 台红外/数字摄像机，追踪 LED 近红外反射；演员穿标记服。
- 头戴 Facial Capture Head Rig：距脸数英寸的微型广角 HD 摄像头，记录约 95% 面部动作。
- FACETS：头戴相机 + rig-based 解算，可同场捕捉十余名演员，输出可编辑；Luca Fascione 等获奥斯卡 Sci-Tech。
- 面部表演替换（Facial Performance Replacement）用于改台词后重做口型。
- 虚拟摄影机 + Simulcam：手持带跟踪标记的监视器，实时低模预览；可 50:1 缩放场景。
- Simulcam 工作流：先单独拍表演捕捉，再拍实景，回放 CG 角色叠加到现场画面。

### 2022
- 头戴系统升级为双摄像头（stereo face cam），唇部与脸型信息更好。
- APFS（Anatomically Plausible Facial System）：178 条肌纤维曲线/应变曲线；肌肉嵌入皮下 flesh volume 模拟；自编码器约束“解剖合理表情空间”；演员与角色共享 autoencoder；神经网络处理旋转类运动（眨眼、下颌）。
- 论文：Animatomy（SIGGRAPH Asia 2022）。
- 可驱动 25+ 主角级 CG 角色；背景角色也有完整表情。
- 水下：表演捕捉体积沉入水箱 + 水箱上方另建体积；水下用超蓝/近紫外光，水上用红外；水面铺白色塑料球隔开两种光并允许换气。
- 水箱：Manhattan Beach Studios，120 ft × 60 ft × 30 ft（约 36.6×18.3×9.1 m）。
- 演员自由潜水训练 6 个月；Kate Winslet 水下憋气 7 分 14 秒。
- 双机位面部 + 防水标记（水下）。
- 实时深度合成（real-time depth compositing）：深度学习模型用 3D 演员扫描 + LIDAR 场景 + 光照生成数十万张合成图训练，可在现场正确遮挡。
- 机械/线缆视线系统（cable-cam eyeline）：把 HD 监视器吊在空间中，跟随 CG 角色头骨运动，给真人演员视线与时机。

## 3. 虚拟制片

- 2009：The Volume + 虚拟摄影机 + Simulcam + Fusion 3D。
- Fusion 3D：2× Sony HDC-F950（后期加入 F23/HDC-1500），分束器，2.5 英寸眼距可调，重 130 lb；8 组 stereo rig；HDCAM-SR 记录；现场 3D 预览。
- 2022：Sony CineAlta Venice 3D（Rialto 分体传感器，12 m 线缆）；水下 DeepX 3D（RED Epic Dragon 6K、Nikonos 镜头、无 dome 端口、30 kg、IA 0–75 mm）。
- 全片虚拟制片：先建完整虚拟场景 → 演员在 volume 中演 → Cameron 用虚拟摄影机任意取景 → 生成 “shot templates”（含表演、机位、灯光、阴影、大气、基础 FX）→ 剪辑 → 交 Wētā。
- 48 fps HFR（动作场景）、4K、3D、HDR；部分 24 fps 段落以“on twos”编码进 48 fps 母版。

## 4. 模拟

- Loki（SIGGRAPH 2022, ACM TOG 41(4), Article 50）：统一多物理场框架；声明式状态机；多求解器并行；跨域耦合（水-发-布-火-刚体）；MPI 分布式稀疏自适应数据结构。
- 水状态：程序化波浪、bulk water、spray、mist、hero bubbles、diffuse bubbles、foam、毛细表面波、thin film、residual wetness。
- 白水：网格流体求解器（气泡耦合）+ 限制在水面的 SPH 泡沫求解器。
- 相关论文：Guided Bubbles and Wet Foam（SIGGRAPH 2022）；A Practical Guide to Thin Film and Drips Simulation（SIGGRAPH 2019）；Underwater Bubbles and Coupling（SIGGRAPH 2020 talk）。
- Pahi：统一水流水线/工具集（DigiPro 2023），把 Loki 水求解器产品化。
- 与 NIWA（新西兰水与大气研究所）合作校准潮汐、风、海床影响。
- 单镜头水滴模拟最长 8 天；部分水体模拟 2 周。
- Kora（《火与烬》）：Loki 新组件；弱可压缩、稀疏、空间自适应、MPI 燃烧求解器；能量级联湍流模型；绝热冷却；Houdini HDA 抽象层；预混燃料/当量比；液-气耦合与汽化；艺术指导（扭曲重力、空间变化科里奥利力、风场边界、频域速度引导）；Manuka 渲染图集成；黑体辐射；VES 2026 新兴技术奖。
- 火焰镜头 1,000+，8 个团队、100+ 艺术家。

## 5. 渲染 / 合成

- Manuka：Wētā 自研光谱路径追踪渲染器（Fascione et al. 2018, ACM TOG）；>75 万行代码；光谱 MIS；“hero spectral sampling”；与 PhysLight/PhysCam 配套。
- Gazebo：GPU 交互式渲染器，与 Manuka 共享反射模型，用于 lookdev、预可视化和虚拟制片。
- PantaRay：GPU 光线追踪预计算（球谐 + 稀疏体素），《阿凡达》起用于复杂场景预计算；CUDA 移植 25× 加速；数十亿多边形、800 个 CG 角色。
- SSS：《阿凡达》用 dipole BSSRDF 扩散近似；后续《猩球崛起》转 quantized diffusion。
- Mari：为《阿凡达》开发的纹理绘制软件，2010 年被 Foundry 收购。
- MASSIVE：为潘多拉动植物群集 AI 修改。
- Deep compositing：Colin Doncaster、Areito Echevarria 在 Wētā 起步（《地球停转之日》），《阿凡达》为“水下感”做 deep fog 并正式采用；Peter Hillman 接手；ODZ → OpenEXR 2.0；Nuke 深度合成用于反射/折射空间。
- 《水之道》：Mari 贴图、Katana 打光 3,200 镜头、Nuke 合成；灯光 TD 直接输出首版合成。
- 实拍水与 CG 水融合：从水面几何提取驱动 FX；深度合成提取水面。

## 6. 可复用方法论（待展开）

设定自洽 → 概念设计寓意 → 资产扫描/程序化 → 表演捕捉 → 虚拟制片 → 多物理场模拟 → 光谱渲染 → 深度合成 → 立体/HFR 验证 → 数据/算力工程。

## 来源编号

- S01 Wētā FX 官方/项目页（wetafx.co.nz，抓取受限，引用其公开工具说明）
- S02 中国高校课程页/公开资料（《阿凡达》制作数据）
- S03 网易/公开报道（预算、镜头数、团队）
- S04 befores & afters, 2022-12-21（Joe Letteri/Eric Saindon/Dan Barrett 访谈）
- S05 Foundry, Creating Avatar: The Way of Water with Wētā FX（18.5 PB、3,200 镜头、101 灯光 TD）
- S06 AWS/re:Invent 2022 报道（33 亿线程小时、8 个月、38%）
- S07 Bilibili/Foundry 访谈字幕整理（10 组、200+ 合成、660 亿实例）
- S08 ACM SIGGRAPH 2023 Talks, “Technology and Innovation in Avatar: The Way of Water”, DOI 10.1145/3603521.3604300
- S09 ACM TOG 2022, “Loki”, DOI 10.1145/3528223.3530058
- S10 Wikipedia/Wētā FX + fandom（交叉核对）
- S11 SIGGRAPH 2026 制作专场报道（3,100+ 镜头、Kora、2,500+ 面部镜头）
- S12 Variety 2026-02-25（VES 7 项、Kora 新兴技术奖、3,000+ 镜头）
- S13 网易“火焰燃烧背后的技术”（Kora 论文中文摘译）
- S14 fxguide, The Art of Deep Compositing（Colin Doncaster/Peter Hillman）
- S15 fxguide, Prometheus（Avatar dipole SSS）
- S16 NVIDIA 2010 新闻稿（PantaRay、25×、800 CG 角色）
- S17 Disney/Lightstorm 新闻稿（水下摄影、虚拟摄影机）
- S18 SIGGRAPH 2026 “Creating the Elemental Vortex in Avatar: Fire and Ash”, DOI 10.1145/3799818.3812062

## 第二批（15:16–15:22 补充）

- 镜头口径：《水之道》正片 3,289 个镜头；Wētā 交付 3,240（98%）；含删减共 4,001 个特效镜头。
- 约 1,600 种主要效果模拟（Eric Saindon 口径）；约 57 种新动物物种。
- ILM 负责 48 个含 RDA 载具镜头（开场、Manifest Destiny 降落、燃烧森林、Bridgehead、幼年 Spider、审讯室、飞越浮山）；2022-08 中旬才介入，直接用 Lightstorm 的 shot templates。
- 旧资产（锤头雷兽、死神兽、Ikran）重拓扑/重纹理/重绑定后复用。
- 2009 灯光：IBL 预计算环境散射 → 球谐 GI；灯光师可实时拖光源看色温/阴影。
- 2009 合成：全深度合成，逐叶/逐枝像素级深度分层，丛林合成时间约减半。
- 2009 分包：Wētā（角色/生物圈）+ ILM（载具/爆炸）+ Framestore/Hydraulx；Prime Focus 管 DLP 交付链；微软 Gaia DAM。
- 2009 实景：25 个场景、4 万 sq ft 建筑、1 万 sq ft 雨林；2005-08-30 测试片段，2006-02 完成 37 秒样片。
- 浮山：刚体解算器模拟磁流场中缓慢惯性运动 + 体积云雾；卡梅隆 2010 NPR：“科学解释不必入片”。
- 大气密度约地球 1.2 倍 → 滤食性结构（螺旋红叶原型为大管虫）。
- Kora 补充：论文称已用于《水之道》；与 Bifrost 三点差异（绝对化学量、理想气体定律作约束、等容+绝热膨胀）；三种发射（SDF 印章/MPM 颗粒/通量）；液态燃料状态机；Kora Diffusion / Kora Grain 两种渲染图；代表场景（灰烬袭击、瓦朗火焰喷射器、Metkayina 村焚毁、第三幕）。
- SIGGRAPH 2026 官方日程（Animation Magazine）：3,100+ 镜头、原生立体 + 全数字角色、Kora、30 位有台词角色、2,500+ 面部镜头。
- 虚假说法样本（简书盗版页）：2.3 亿粒子/3,200 并行单元/0.3 毫米误差/夏威夷地质数据/裸眼 3D + 眼球追踪 → 无任何一手来源，已列为反例。
- 来源编号扩展至 S66；正文引用与清单已双向校验一致。
- 交付物最终：1,230+ 行 / 约 85 KB，17 章 + 附录 A–F。
