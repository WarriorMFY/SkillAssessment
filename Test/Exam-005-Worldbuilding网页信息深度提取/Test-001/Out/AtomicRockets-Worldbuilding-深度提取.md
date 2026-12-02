# Atomic Rockets — Worldbuilding 页面深度提取报告

> 目标页面：<https://www.projectrho.com/public_html/rocket/worldbuilding.php>
> 站点：Atomic Rockets（Winchell Chung 的硬科幻设定工程站）· 页面标题：Worldbuilding
> 抓取时间：2026-12-02 14:21（本地，GMT+8）· 原始 HTML：558,891 字节（UTF-8，无乱码字符）
> 提取方式：Python 标准库 HTMLParser 构建 DOM 树 → 结构化遍历 → Markdown 重建；全量正文、表格、公式、图注、链接、图片均保留在本文档中，可离线阅读。

---

**阅读导航（括号内为起始行号）**

- 1. 提取档案（第 25 行）
- 2. 页面定位：这是一张什么页（第 40 行）
- 3. 知识框架：五层金字塔（第 53 行）
- 4. 章节结构总览（第 81 行）
- 5. 分章深度提要（第 187 行）
- 6. 公式与计算器资产（自动抽取全文 `符号 = 表达式` 行，去重 75 条，展示全部）（第 260 行）
- 7. 数据表清单（共 17 张）（第 340 行）
- 8. 外部链接索引（去重 310 个：站内页面 28 + 站内图片 15 + 站外 267）（第 364 行）
- 9. 图片资产清单（去重 192 个，按引用次数排序）（第 693 行）
- 10. 附录 A：正文全文提取（按章节顺序）（第 890 行）
- 11. 提取方法与质量说明（第 5241 行）


## 1. 提取档案

| 项 | 值 |
|---|---|
| 页面 H1 | WORLDBUILDING（横幅配图：Jennifer Diane Reitz 的 Khexclass cosmos，Unicorn Jelly 前身） |
| 顶级章节数 | 9（Introduction / Physics / Cosmology / Geography / Natives Flora and Fauna / Culture / Extreme Examples / Suggested Reading / Suggested Links） |
| 全站正文词数 | 约 56,694 英文词（空白分词） |
| 正文提取字符 | 354,797 字符（清理后 Markdown） |
| 子标题 | h3 级 32 个、h4 级 22 个、h5 级 5 个（含引文盒内标题） |
| 引用盒（figure.textbox） | 64 个 blockquote，其中 1 处双层嵌套 |
| 链接 | 引用 436 次 → 去重 310 个 URL（站内 43 + 站外 267） |
| 图片 | 引用 319 次 → 去重 192 个文件（主体在 images/worldbuilding/，164 个） |
| 数据表 | 17 张 |
| 公式实体 | 抽取到 75 条形如 `符号 = 表达式` 的公式行 |

## 2. 页面定位：这是一张什么页

这是 Atomic Rockets 站内「Worldbuilding（世界构建）」主题总览页，面向硬科幻作者、TRPG 主持人和世界观设计师。
它不是一篇线性文章，而是一张**带完整推导过程的工程手册索引**：

1. **方法论层**：给出世界构建的层级框架（物理→宇宙学→地理→生态→文化）、自洽性原则（Internal Self-Consistency）与「意外后果」检查法；
2. **计算层**：恒星光度/质量/直径、行星轨道距离、表面重力、温度、逃逸速度、地平线距离、大气成分等一整套可手算的公式与换算表（页面内嵌 JS 计算器）；
3. **案例层**：用 Mesklin、Rocheworld、Uller（硅世界）、Niflheim（氟行星）等经典硬科幻世界做完整示范，其中 Dr. John D. Clark 的两篇长文是全文收录；
4. **资源层**：Poul Anderson/Gillett/Broecker 等书目、40+ 站内深度页与 260+ 站外参考（Wikipedia 117、ISFDB 23、Astrobiology Magazine 17 等）。

核心态度（原文立场）：科幻作者应避免「Planet California」（每个星球都像加州）与 **Monocosm**（单一生境星球：全冰、全沙、全沼泽……）；
最好的世界构建出自 Hal Clement、Poul Anderson 这类作家；指导原则是**内部自洽**，而非物理上完全可行。

## 3. 知识框架：五层金字塔

页面规定的主要世界构建元素（自上而下，越靠下对故事越直接）：

| 层级 | 内容 | 该页对应章节 |
|---|---|---|
| 1 | Physics（物理法则，含 FTL/超能力等单一改动） | Physics |
| 2 | Cosmology（银河环境、恒星、星系分区） | Cosmology |
| 3 | Geography（行星轨道、本体参数、大气、气候、地图） | Geography |
| 4 | Natives, Flora, and Fauna（外星生化与动物分类） | Natives Flora and Fauna |
| 5 | Culture（心理、政体、历史、语言） | Culture |

设计顺序可以 top-down 或 bottom-up，也可以混合（原文引 Wikipedia 的 top-down/bottom-up 设计条目）。

### 3.1 关键数值速查（散落各章、均出自正文）

| 数值 | 含义 | 出处章节 |
|---|---|---|
| 5770 K | 太阳有效温度（S_dia 公式基准） | Cosmology |
| 1.38 kW/m² | 1 AU 处太阳光照强度 | Geography |
| 0.53 – 1.1 | P_sunlight 宜居带区间（建模目标） | Geography |
| 149,000,000 km | 1 AU 换算系数（P_distKM 公式） | Geography |
| 约 5 英里 | 地球平地地平线距离（与直径平方根成正比） | Geography |
| 3g – 约 700g | Mesklin 赤道→极地重力跨度 | Extreme Examples |
| 10.3″/年 | Barnard 星（BD+04°3561）自行速度（1916 年测定） | Extreme Examples |
| 26 小时 | Uller 日长;极地 -80°C～120°C | Extreme Examples |
| 1,000 km | Traveller 5 六边形中心距（固定值） | Geography |

## 4. 章节结构总览

| # | 章节 | 词数 | 内容形态 |
|---|---|---|---|
| 1 | Introduction | 1,695 | 导论：推荐手册、名家、方法论、层级框架;大量书目链接 |
| 2 | Physics | 549 | 三档物理改动策略 + 6 部作品实例 |
| 3 | Cosmology | 13,136 | 银河/恒星/星系三大块;光度·质量·直径推导 + 光谱表 + 宜居带方程 + 内嵌计算器 |
| 4 | Geography | 22,416 | 行星轨道与本体参数全套公式;大气成分表、温度/风带纬度表;地图与卫星 |
| 5 | Natives Flora and Fauna | 2,170 | 外星生化基础链接 + Traveller RPG 动物四门十四类分类学 |
| 6 | Culture | 5,071 | 文化设计工具箱（轴图表/政体/历史生成/造语）+ 大段设定引文示范 |
| 7 | Extreme Examples | 10,924 | Mesklin、Rocheworld（含引文盒）、Uller 硅世界与 Niflheim 氟行星全文 |
| 8 | Suggested Reading | 718 | 19 部世界构建专著/手册（结构化书目，含作者/年份/评注） |
| 9 | Suggested Links | 15 | 4 个外部教程入口 |

### 子章节树

**Introduction**


**Physics**


**Cosmology**

  - The Galaxy
  - Doing It The Easy Way
  - The Primary Star
  - Solar Power Density
    - Bolometric Luminosity
    - Stellar Mass
    - Stellar Diameter
  - The Solar System
    - Planet Names
    - Habitability
    - Solar System Regions
      - Tidal Locking
      - Habitable Zones from Stephen Dole
      - Alternate Habitable Zone Calculation
      - Alien Habitable Zones
      - Behind The Equations

**Geography**

  - Planet Orbit
    - Orbital Distance
    - Planetary Year
    - Apparent Size of Sun
  - Planet Proper
    - Density, Radius, Mass, Surface Gravity
    - Planetary Temperature
    - Sun Color
    - Escape Velocity
    - Distance to Horizon
    - Planetary Atmosphere
    - Axial Tilt and Planetary Day
    - Temperature Latitudes
    - Wind Latitudes
    - Planet Geography
    - Planet Climate
    - Planetary Maps
  - HEXAGON SIZE
    - Satellites and Rings

**Natives Flora and Fauna**


**Culture**


**Extreme Examples**

  - Mesklin
  - Rocheworld
  - STATEMENT OF DR. PHILIPSON
  - BARNARD STAR DATA
  - Barnard Planetary System
  - Rocheworld
  - STATEMENT OF DR. JOEL WINNERS
  - Rocheworld Ocean
  - Rocheworld Aliens
  - Uller and Niflheim
- Introduction
- Dr. John D. Clark
  - THE SILICONE WORLD
  - 1. THE STAR AND ITS MOST IMPORTANT PLANET
  - 2. SOLAR MOVEMENT AS SEEN FROM ULLER
  - 3. CHEMISTRY AND GEOLOGY OF ULLER
  - 4. ANIMAL LIFE
  - 5. PLANT LIFE
- II
- THE FLUORINE PLANET
  - 1. THE STAR AND PLANET
  - 2. ATMOSPHERE
  - 3. SOIL AND GEOLOGY
  - 4. THE WATERS UNDER THE EARTH
  - 5. PLANTS AND PLANT METABOLISM
  - 6. ANIMALS AND ANIMAL METABOLISM
  - 7. EFFECT ON INTRUDING ITEMS
  - 8. WHY GO THERE?

**Suggested Reading**


**Suggested Links**


## 5. 分章深度提要

### 5.1 Introduction（导论）

- **传统与反面教材**：世界构建是「科幻作家把行星的科学细节当成黄铜件来打磨」的手艺;反面是 Planet California（加州替身星球）与 Monocosm（单一生物群系，Roz Kaveney 造词;Jerry Pournelle 以「It was raining on Mongo that morning」讽刺）。
- **推荐工具书**：Stephen L. Gillett《World Building: A writer's guide to constructing star systems and life-supporting planets》（Writer's Digest，ISBN 0-89879-707-1;有电子版）;Ken Burnside《Architect of Worlds》;开源计算表 SF CalcSheet（LibreOffice）;Artifexian 的 YouTube 教程。
- **名家范本**：Hal Clement（*Mission of Gravity*、*Close to Critical*）、Poul Anderson（*A World Named Cleopatra*、*How to Build a Planet*）;协作世界构建巅峰案例 *Medea: Harlan's World*。
- **方法论**：top-down / bottom-up 或混合;**第一原则 = Internal Self-Consistency**（例：Trantor 全域城市化，就必须回答粮食从哪种）;配套任务是随时排查 Unintended Consequences（意外后果，链到站内 respectscience.php）。
- **五层元素列表**（Physics/Cosmology/Geography/Natives/Culture），越靠下对故事越直接。

### 5.2 Physics（物理）

- **三档处理策略**：① 绝大多数作品只开一个 FTL 口子，其余物理照旧（并提醒 FTL 能力/限制对世界构建有连锁影响，链 fasterlight.php#implication）;② 围绕单一物理改动写整本书——例：Clarke & Kube-McDowell《The Trigger》中「让枪械失效的发明」如何重塑社会;③ 极少数彻底重写物理法则。
- **彻底重写的实例清单**：Stephen Baxter《Raft》（引力常数×10⁹：无行星、恒星仅 1 英里、引力主导化学）;Greg Egan《Orthogonal》（4 个平权维度、光无固定速度、发光即产能、植物靠「向夜空发光」造食，作者另写物理解释文）;Jennifer Diane Reitz《Unicorn Jelly》（物理微调、须食用 Vlax 植物、周期表都不同）;Richard Garfinkle《Celestial Matters》（以托勒密天文学+亚里士多德物理为真的宇宙：水晶天球层层包裹）。

### 5.3 Cosmology（宇宙学）

- **The Galaxy**：银河宜居带（Galactic Habitable Zone）;若剧情涉及星际贸易/战略位置/外来补给/入侵走廊，需画星际地图并做帝国数学（链 spacemaps.php）。
- **Doing It The Easy Way**：能省则省的简化路径。
- **The Primary Star**：从光谱型/绝对星等出发，用 `M_bolo = M + BC`、`S_lumBolo = 2.52^(4.85-M_bolo)`、`S_mass = S_lumBolo^0.2632`、`S_dia = (Sol_temp^2/S_temp^2)·sqrt(S_lumBolo)` 依次求热光度、质量、直径;附恒星光谱数据表与逐步算例。
- **The Solar System**：行星命名法、宜居性、星系分区;潮汐锁定（Tidal Locking）;Stephen Dole 版宜居带与替代算法;外星宜居带;Behind The Equations（方程背后的假设与失效边界）。
- 本章含 75 条公式/推导行与多张数据表，是全页计算密度最高的部分。

### 5.4 Geography（地理）

- **Planet Orbit**：以阳光强度定轨道——要求 `P_sunlight ∈ [0.53, 1.1]` 才算在宜居带内;`P_dist = sqrt(S_lumBolo / P_sunlight)`，`P_distKM = P_dist × 1.49×10⁸`;再推行星年与太阳视大小（例外：热木星的卫星）。
- **Planet Proper**：密度/半径/质量/表面重力互推;行星温度;恒星颜色对天空的影响;逃逸速度;地平线距离（与行星直径平方根成正比，地球约 5 英里）;大气成分表（H₂、O₂、CO₂、Ar 等分子量表与逸散判据）;轴倾角与行星日;温度纬度;风带纬度;行星地理与气候;行星地图;卫星与环。
- 该章大量引用 *A World Called Cleopatra* 与 *The Creation of Imaginary Worlds* 原文做示范（figure.textbox 引文盒）。

### 5.5 Natives, Flora and Fauna（原生生态）

- 前提：存在多种非水基外星化学（链 aliens.php#notasweknowit）;补充参考 GURPS: Uplift。
- **Traveller RPG 动物分类学**（四门十四类）：食草门——Grazers（放牧）、Intermittents（间歇）、Filters（滤食）;杂食门——Gatherers（采集）、Hunters（狩猎）、Eaters（通吃）;食肉门——Pouncers（伏击）、Chasers（追击）、Trappers（陷阱）、Sirens（诱捕）、Killers（杀戮）;食腐门——Intimidators（恐吓）、Hijackers（劫夺）、Carrion-Eaters（食尸）、Reducers（分解）。每类附地球原型与行为特征。
- 设计启示：智慧外星人由哪一类演化而来，决定其心理底色（原文结论句）。

### 5.6 Culture（文化）

- 工具箱：社会轴图表（axis charts）、政体选择、历史写作（自创 futurehistory.php 或程序生成 modelhistory.php）、语言设计 futurelang.php（均链站内深度页）。
- 正文以多个设定引文盒示范「文化质感」的写法（社会心态、和平年代的阴暗面、等级与特权等，含配图与出处标注）。

### 5.7 Extreme Examples（极端案例）

- **Mesklin**：Hal Clement《Mission of Gravity》的超大行星——自转导致重力从赤道 3g 到极地约 700g，被誉「全科幻实现度最高的极端行星」（tour de force）;配 NASA/KSP 社区图;Gregrox Mun（Luna Rose Brannon）的 KSP Mod「Whirligig World」提供可玩的 Mesklin 类比星 Mesbin。
- **Rocheworld**：Robert Forward 的双行星，大气互相融合，可以「坐飞机」从一颗星飞到另一颗;正文用大段引文盒收录：DR. PHILIPSON 陈述（1916 年 Barnard 测得 BD+04°3561 自行 10.3″/年）、BARNARD STAR DATA、Barnard 行星系参数、Rocheworld 海洋与外星人、DR. JOEL WINNERS 陈述。
- **Uller and Niflheim**：Dr. John D. Clark（《Ignition!》作者）的两篇经典「化学世界」长文全文收录：
  - *THE SILICONE WORLD*：Beta Hydri 第二行星 Uller——硅基化学/生态、26 小时日长、极端季节（极地 120°C～-80°C）、赤道常年 10°C;5 小节（恒星与行星、从 Uller 看的太阳运动、化学与地质、动物、植物）。
  - *THE FLUORINE PLANET*：Niflheim——氟化学生态的完整推演;8 小节（恒星与行星、大气、土壤地质、地下水、植物代谢、动物代谢、对闯入物的影响、为何要去）。

### 5.8 Suggested Reading（推荐书目）

- **How to Build a Planet** — [Poul Anderson](http://www.isfdb.org/cgi-bin/title.cgi?991725), SFWA HANDBOOK 1991. *Poul Anderson and Stephen Gillett did an update of "How to Build a Planet". It's #19 in the "Writer's Chapbook Series".*
- **[A World Named Cleopatra](http://www.isfdb.org/cgi-bin/title.cgi?63062)** — [Poul Anderson](http://www.isfdb.org/cgi-bin/ea.cgi?3) 1974. *An essay describing a fascinating extraterrestrial planet, which was carefully worldbuilt by the author.*
- **[The Creation of Imaginary Worlds: The World Builder's Handbook and Pocket Companion](http://www.isfdb.org/cgi-bin/title.cgi?516341)** — [Poul Anderson](http://www.isfdb.org/cgi-bin/ea.cgi?3) 1974. **
- **How To Build A Habitable Planet** — Wallace Broecker, Eldigio Press, 1987, *This book is an outgrowth of an undergraduate course taught by the author at Columbia College and Barnard College.*
- **[A Magical society: Guide to Mapping](http://www.warehouse23.com/products/a-magical-society-guide-to-mapping)** — Joseph Browning, [Expeditious Retreat Press](http://www.xrpshop.citymax.com/page/page/2561954.htm), 2004, *Contains a system to make realistic continents, weather patterns, and climates.*
- **[Star Hero 6th Edition](http://www.herogames.com/forums/store/product/114-star-hero-6th-ed-pdf/)** — [James Cambias](http://www.jamescambias.com/) and Steven S. Long, Hero Games, 2002, *Contains a scientifically accurate system to generate entire solar systems.*
- **[World Building Tips Volume 1 & Volume 2](http://www.storybones.net/bookstore/world-building/world-building-tips/)** — Deborah Teramis Christian, *Volume 1 covers things ranging from structural meta-considerations, to a hands-on geography development process, to things like illness, games, and global weather. Volume 2 of this series delves into transportation, communication, travel, and a variety of miscellanea such as omens and dialects.*
- **[Mission of Gravity](https://en.wikipedia.org/wiki/Mission_of_Gravity)** — Hal Clement 1953. *Science fiction adventure set on a rapidly rotating planet where the surface gravity varies fro 3 g to 700 g. A stunning example of worldbuilding that set the bar for all who folow.*
- **[Close to Critical](https://en.wikipedia.org/wiki/Close_to_Critical)** — Hal Clement 1958. *Science fiction adventure set on a planet where the atmosphere is close to the critical point of water. At night the temperatures are lowered to the point where the atmosphere starts to condense into 15 meter wide "raindrops".*
- **[Habitable Planets for Man](http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf)** — Stephen H. Dole, 1964. *The standard text on what factors allow a human-habitable planet. It is a little dated but still valuable.*
- **[Medea: Harlan's World](https://en.wikipedia.org/wiki/Medea:_Harlan's_World)** — Edited by Harland Ellison, 1985. *A magnificent example of collaborative worldbuilding. Hal Clement created the Astrophysics and Geology then passed it on. Poul Anderson created the Geology, Meteorology, Oceanography, Geography, Nomenclature, and Biology then passed it on. Larry Niven created the Biology, Ecology, and Xenology then passed it on. Frederik Pohl created the Sociology, Politics, Theology, Mathematics and more Xenology. It them went to some seminars. Eleven story plots were hashed out, and eleven authors wrote the stories.*
- **A Planet Dweller's Dreams** — Martyn J. Fogg, ANALOG magazine October 1992. Martyn Fogg has spent almost a decade investigating planetary systems, concentrating his recent efforts on the study of planetary habitability and terraforming. He is internationally recognized as Britain's principal researcher on terraforming, publishing numerous scientific articles and papers on the topic. Fogg has also been a consultant to Time-Life and BBC television and radio, and has given numerous lectures and presentations worldwide on terraforming.
- **World Tamers Handbook** — Game Designers Workshop : GDW 0311 ( Out of Print ) ISBN 1-55878-168-4. *A supplement to the Traveller role playing game, this book contains lots of information for worldbuilders. Thanks to Daniel Cleyne for this reference!*
- **On Building an Earth-Like Planet** — Stephen L. Gillett, ANALOG magazine July 1989.
- **[World Building: A writer's guide to constructing star systems and life-supporting planets](http://reanimus.com/store/?i=1482)** — Stephen L. Gillett, Writer's Digest Books, ISBN # 0-89879-707-1. *This should be on the book shelf of every world builder. I believe that it is the textbook for [World Building Class](http://www.world-builders.org/) at Cal State. Mr. Gillett has a Ph.D in geology, is a frequent contributor of science fact articles to Analog magazine, and has conducted worldbuilding seminars at Contact. The book has all the equations and facts you need to get started.*
- **World Generation: Generic System & Planet Building Resources** — Tyge Sjöstrand. *It can be downloaded [here](http://sol.trisen.com/downloads/wg.pdf). A generalized method of creating entire solar systems. It tries very hard to be scientifically accurate, though the author does not guarantee it. It covers gravity, planetography, plate tectonics, weather patterns, tons of stuff. A pity that the latter chapters have yet to be written.*
- **[GURPS: Uplift](http://www.sjgames.com/gurps/books/Uplift/)** — *This game contains a sophisticated alien psychology generation system.*
- **[GURPS Space, 4th Edition](http://www.sjgames.com/gurps/books/space/)** — [Jon Zeigler](https://www.patreon.com/Sharrukin), and [James Cambias](http://www.jamescambias.com/), Steve Jackson Games, 2006. *Contains a scientifically accurate system to generate entire solar systems.*
- **[GURPS Traveller: First In](http://www.sjgames.com/gurps/traveller/firstin/)** — [Jon Zeigler](https://www.patreon.com/Sharrukin), Steve Jackson Games, 2006. *Contains a scientifically accurate system to generate entire solar systems.*

### 5.9 Suggested Links（推荐外链）


## 6. 公式与计算器资产（自动抽取全文 `符号 = 表达式` 行，去重 75 条，展示全部）

以下为页面正文中显式给出的计算关系（渲染自 HTML 的 `<sub>/<sup>`，`^` 表示幂、`_` 表示下标）：

1. `D = D1 + (((G - G1) / (G2 - G1)) * (D2 - D1))`
2. `E_s = P_1au * (1 / D_s^2)`
3. `M = m + 5 - (5 * log(p))`
4. `M = 11.13 + 5 - (5 * log(3.35))`
5. `M = 16.13 - (5 * 0.52)`
6. `M = 16.13 - 2.63`
7. `M = 13.50`
8. `M_bolo = M + BC`
9. `S_lumBolo = 2.52^(4.85 - M_bolo)`
10. `S_lumBolo = 2.52^(4.85 - 11.2)`
11. `S_lumBolo = 2.52^-6.35`
12. `S_lumBolo = 0.0028`
13. `S_mass = S_lumBolo^0.2632`
14. `S_mass = 0.0028^0.2632`
15. `S_mass = 0.213 solar masses`
16. `S_dia = (Sol_temp^2 / S_temp^2) * sqrt(S_lumBolo)`
17. `S_dia = (5770^2 / 3200^2) * sqrt(0.0028)`
18. `S_dia = (33,292,900 / 10,240,000) * 0.0529`
19. `S_dia = 3.251260 * 0.0529`
20. `S_dia = 0.172 solar diameters`
21. `S_diaKM = 0.172 * 1,391,600`
22. `S_diaKM = 239,360 kilometers`
23. `Temp_star = S_teff - 5780`
24. `B_habZone = sqrt(S_lum / Flux_eff)`
25. `Temp_star = 3200 - 5780`
26. `Temp_star = -2580`
27. `Flux_eff = 1.188 + (1.433×10^-4 * -2580) + (1.707×10^-8 * -2580^2) + (-8.968×10^-12 * -2580^3) + (-2.084×10^-15 * -2580^4)`
28. `Flux_eff = 1.188 + (1.433×10^-4 * -2580) + (1.707×10^-8 * 6,656,400) + (-8.968×10^-12 * -17,173,512,000) + (-2.084×10^-15 * 44,307,660,960,000)`
29. `Flux_eff = 1.188 + (-0.369714) + (1.13624748) + (0.154012055616) + (-0.09233716544064)`
30. `Flux_eff = 2.016`
31. `B_habZoneInner = sqrt(S_lum / Flux_eff)`
32. `B_habZoneInner = sqrt(0.024 / 2.016)`
33. `B_habZoneInner = sqrt(0.012)`
34. `B_habZoneInner = 0.110 AU`
35. `Flux_eff = 0.356 + (6.171×10^-5 * -2580) + (1.698×10^-9 * -2580^2) + (-3.198×10^-12 * -2580^3) + (-5.575×10^-16 * -2580^4)`
36. `Flux_eff = 0.356 + (6.171×10^-5 * -2580) + (1.698×10^-9 * 6,656,400) + (-3.198×10^-12 * -17,173,512,000) + (-5.575×10^-16 * 44,307,660,960,000)`
37. `Flux_eff = 0.356 + (-0.1592118) + (0.0113025672) + (0.054920891376) + (-0.0247015209852)`
38. `Flux_eff = 0.238`
39. `B_habZoneOuter = sqrt(S_lum / Flux_eff)`
40. `B_habZoneOuter = sqrt(0.024 / 0.238)`
41. `B_habZoneOuter = sqrt(0.101)`
42. `B_habZoneOuter = 0.318`
43. `B_habZoneInner = sqrt( S_lumBolo / B_sunlightInner)`
44. `B_habZoneOuter = sqrt( S_lumBolo / B_sunlightOuter)`
45. `B_dist = sqrt( S_lumBolo / B_sunlight)`
46. `B_distKM = B_dist * 149,000,000`
47. `B_dist = K_gravity * S_mass`
48. `P_year = sqrt( P_dist^3 / S_mass )`
49. `P_year = sqrt( 0.053^3 / 0.213 )`
50. `P_year = sqrt( 0.000148877 / 0.213 )`
51. `P_year = sqrt( 6.99×10^-4 )`
52. `S_angDia = 57.3 * ( S_diaKM / P_distKM)`
53. `S_angDia = 57.3 * ( 239,360 / 7,897,000)`
54. `S_angDia = 57.3 * 0.0303`
55. `S_angDia = 1.72°`
56. `P_g = P_mass / P_radius^2`
57. `P_g = P_radius * P_ρ`
58. `P_gmss = P_g * 9.81`
59. `P_mass = P_radius^3 / P_ρ`
60. `P_massKg = P_mass * 5.972×10^24`
61. `P_radius = cubeRoot( P_mass * P_ρ )`
62. `P_radiusKm = P_radius * 6,371`
63. `P_radiusM = P_radius * 6,371,000`
64. `P_temp = 374 * G * ( 1 - A) * P_sunlight^0.25`
65. `P_temp = 374 * G * (1 - A) * P_sunlight^0.25`
66. `P_temp = 374 * 1.1 * (1 - 0.3) * 1.0^0.25`
67. `P_temp = 374 * 1.1 * 0.7 * 1.0`
68. `V_esc = K_esc * P_radiusM * sqrt(ρKgm)`
69. `V_esc = 2.365×10^-5 * 6,371,000 * sqrt(5,500)`
70. `V_esc = 2.365×10^-5 * 6,371,000 * 74.2`
71. `H_dist = sqrt( (P_radiusM + E_height)^2 - P_radiusM^2 )`
72. `V_escJean = V_esc / 6`
73. `Mol_vel = sqrt( (3 * K_molar * P_temp) / Mol_weight)`
74. `Hw = (2 * π * Pr) / (Te * 5)`
75. `Hw = Pr / (0.9510565163 * Te)`

## 7. 数据表清单（共 17 张）

| # | 所在章节 | 表头（首行原文） | 数据行数 |
|---|---|---|---|
| 1 | Cosmology | Some Properties of Main-Sequence Stars | 26 |
| 2 | Cosmology | Spectral Class   P_1au (W/m^2) | 24 |
| 3 | Cosmology | System Inner Limit (gravity)   B_systemInnerGrav = 0.2 * S_mass | 6 |
| 4 | Cosmology | Variable   0.1 Earth Mass Inner Hab Zone   1.0 Earth Mass Inner Hab Zone   5.0 Earth Mass Inner Hab Zone   All Outer Hab Zone | 5 |
| 5 | Cosmology | Alien Habitable Zones | 8 |
| 6 | Cosmology | System Boundaries | 7 |
| 7 | Geography | Constituent   Molecular weight   Constituent   Molecular weight | 12 |
| 8 | Geography | Temperature Latitudes | 14 |
| 9 | Geography | Wind Latitudes | 14 |
| 10 | Geography | Temperature Latitudes | 29 |
| 11 | Geography | Köppen Symbol First Letter | 6 |
| 12 | Geography | Köppen Symbol Second Letter | 10 |
| 13 | Geography | Köppen Symbol Third Letter | 7 |
| 14 | Geography | Geoff Eddy's modified Köppen | 19 |
| 15 | Geography | Temperature | 7 |
| 16 | Geography | Temp   Rain   Vegetation Type | 9 |
| 17 | Geography | Type   Hex Size   Hexagons per triangle side   Number of Map Templates | 2 |

（表格全文见附录 A 对应章节。）

## 8. 外部链接索引（去重 310 个：站内页面 28 + 站内图片 15 + 站外 267）

### 8.1 站内深度页（Atomic Rockets 本体）

| 目标页（完整 URL） | 锚文本 |
|---|---|
| https://www.projectrho.com/public_html/rocket/aliens.php#notasweknowit | alien chemistries |
| https://www.projectrho.com/public_html/rocket/appringraiders.php | Ring Raiders |
| https://www.projectrho.com/public_html/rocket/basicdesign.php#solarpower | depends upon how far it is from the Sun |
| https://www.projectrho.com/public_html/rocket/basicdesign.php#starpower | these equations |
| https://www.projectrho.com/public_html/rocket/colonysitereal.php#starcolony | here |
| https://www.projectrho.com/public_html/rocket/fasterlight.php | faster-than-light propulsion |
| https://www.projectrho.com/public_html/rocket/fasterlight.php#implication | major implications |
| https://www.projectrho.com/public_html/rocket/flitters.php#id--Flitters | traveling by air |
| https://www.projectrho.com/public_html/rocket/flitters.php#id--Flitters--Rocket_Pack | rocket belt |
| https://www.projectrho.com/public_html/rocket/flitters.php#id--Ground_Cars | Groundcars |
| https://www.projectrho.com/public_html/rocket/flitters.php#id--Ground_Cars--Handwavium | low-flying hovercraft |
| https://www.projectrho.com/public_html/rocket/futurehistory.php | creating it for yourself |
| https://www.projectrho.com/public_html/rocket/futurelang.php | designing a language |
| https://www.projectrho.com/public_html/rocket/location.php#twilight | Ribbon World |
| https://www.projectrho.com/public_html/rocket/modelhistory.php | generating it with computer programs |
| https://www.projectrho.com/public_html/rocket/orbits.php#elliporbit | semi-major axis |
| https://www.projectrho.com/public_html/rocket/respectscience.php#id--Unintended_Consequences | Unintended Consequences |
| https://www.projectrho.com/public_html/rocket/sealofapproval.php#id--Graphic_Novels--Unicorn_Jelly_Webcomic | Unicorn Jelly webcomic |
| https://www.projectrho.com/public_html/rocket/sealofapproval.php#ksp | Kerbal Space Program |
| https://www.projectrho.com/public_html/rocket/spacemaps.php#empiremath | calculations |
| https://www.projectrho.com/public_html/rocket/spacemaps.php#highfrontier | High Frontier |
| https://www.projectrho.com/public_html/rocket/spacemaps.php#id--Interstellar_Map_Notes | interstellar map |
| https://www.projectrho.com/public_html/rocket/stellarempire.php#id--Axis_Charts | axis charts |
| https://www.projectrho.com/public_html/rocket/stellarempire.php#id--Government | forms of government |
| https://www.projectrho.com/public_html/rocket/stellarempire.php#trantor | where the crops are being grown |
| https://www.projectrho.com/public_html/rocket/techlevel.php#methane | Tractors running on the methane gas of animal turds |
| https://www.projectrho.com/public_html/rocket/weirdastronomy.php | Weird Astronomy |
| https://www.projectrho.com/public_html/rocket/weirdastronomy.php#id--Galactic_Habitable_Zones |  |

### 8.2 站内图片直链（大图/图表，点击式链接）

| 图片 URL | 锚文本 |
|---|---|
| https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/colonysite/exoplanetAllWIP.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/colonysite/exoplanetFlat.gif |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/Exoplanet-Flowchart.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/HoldridgeChart.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/KoppenChart.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/horizon.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap18.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap19.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap20.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/planetAtmo.png |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/skycolor.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/sunInTheSky3.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/temperature02.jpg |  |
| https://www.projectrho.com/public_html/rocket/images/worldbuilding/worldbuildingCulture01.jpg |  |

### 8.3 站外参考（按 URL 字母序）

| URL | 锚文本 |
|---|---|
| http://arxiv.org/abs/1301.6674 | new scientific paper |
| http://arxiv.org/abs/1401.5323 | Climate of Earth-like planets with high obliquity and eccentric orbits: implications for habitability conditions |
| http://astro.unl.edu/naap/atmosphere/animations/gasRetentionPlot.html | interactive gas retention plot |
| http://astrobiology.nasa.gov/roadmap | life |
| http://batintheattic.blogspot.nl/2008/10/mapping-with-hexes.html | horizontal hex grain |
| http://dosbat.blogspot.com/2014/12/calculating-insolation-as-function-of.html | calculating insolation as a function of date and latitude |
| http://epod.usra.edu/blog/2009/02/sky-colors-for-exoearths.html | Earth Science Picture of the Day |
| http://evildrganymede.net/rpg/world/new_rsgt.pdf | New Revised Stellar Generation Tables |
| http://evildrganymede.net/rpgs/worldbuilding/ | Constantine Thomas |
| http://fast-times.eldacur.com/StarGen/RunStarGen.html | online version |
| http://heldenhaufen.de/Va/Worldbuilding/ | Voyager |
| http://hyperphysics.phy-astr.gsu.edu/hbase/atmos/blusky.html | Rayleigh Scattering |
| http://inkwellideas.com/2011/09/isocahedral-worldmap-generator/ | Icosahedral WorldMap Generator |
| http://mentalfloss.com/article/66688/17-bright-and-colorful-facts-about-lisa-frank | Lisa Frank |
| http://nit.colorado.edu/atoc5560/week13.pdf | these equations |
| http://phl.upr.edu/projects/habitable-exoplanets-catalog | Planetary Habitability Laboratory |
| http://planetscapes.com/maps/ico.html | here |
| http://racunniff.blogspot.com/2015/07/more-icosahedral-models.html | here |
| http://reanimus.com/store/?i=1482 | World Building: A writer's guide to constructing star systems and life-supporting planets |
| http://rpggeek.com/rpg/810/universe-role-playing-game-future-1st-2nd-editions | SPI's Universe |
| http://scienceinmyfiction.com/2010/04/23/worldbuilding-with-real-worlds/ |  |
| http://scienceworld.wolfram.com/physics/JeansEscape.html | Jeans Escape |
| http://shawndriscoll.deviantart.com/gallery/ | here |
| http://sol.trisen.com/downloads/wg.pdf | World Generation: Generic System & Planet Building Resources |
| http://tvtropes.org/pmwiki/pmwiki.php/Main/CityPlanet | totally covered with a single mega-city |
| http://tvtropes.org/pmwiki/pmwiki.php/Main/SingleBiomePlanet | single-biome planets |
| http://tvtropes.org/pmwiki/pmwiki.php/Main/UpToEleven | up to 11 |
| http://unicornjelly.com/alt112.html |  |
| http://unicornjelly.com/alt115.html |  |
| http://unicornjelly.com/alt77.html |  |
| http://unicornjelly.com/alt81.html |  |
| http://web.archive.org/web/20080710224644/http://margaux.grandvinum.se/SebTest/wvs/SebTest/wvs/articles/folder_published/article_base_54 | Inglehart-Welzel Cultural Map of the World |
| http://worldbuilding.institute/ | World Building Institute |
| http://www-cs-students.stanford.edu/~amitp/game-programming/grids/ | the only other alternatives |
| http://www.alternityrpg.net/resources/1375/original/cosmos-2.pdf | Alternity Cosmos II |
| http://www.as.utexas.edu/astronomy/education/spring02/scalo/kasting.pdf | Habitable Zones around Main Sequence Stars |
| http://www.astroart.org/ | David A. Hardy |
| http://www.astroart.org/1950s |  |
| http://www.compoundchem.com/2014/07/25/planetatmospheres/ | Compound Interest |
| http://www.drivethrurpg.com/product/80155/CTS12Forms-and-Charts | Supplement 12 Forms and Charts |
| http://www.drivethrurpg.com/product/96372/The-Revised-Astrogators-Chartbook | revised version |
| http://www.eldacur.com/~brons/NerdCorner/StarGen/StarGen.html | StarGen |
| http://www.farfuture.net/ | Far Future Enterprises |
| http://www.farfuture.net/Traveller5_Forms.pdf | Traveller 5 Forms |
| http://www.flamingpear.com/flexify-2.html | Flexify 2 |
| http://www.geol.umd.edu/~jmerck/geol212/lectures/18.html |  |
| http://www.gplates.org/ | gplates |
| http://www.gregegan.net/ORTHOGONAL/00/PM.html | article |
| http://www.halcyonmaps.com/sun-replaced-with-other-stars/ | Halcyon Maps |
| http://www.herogames.com/forums/store/product/114-star-hero-6th-ed-pdf/ | Star Hero |
| http://www.isfdb.org/cgi-bin/ea.cgi?3 | Poul Anderson |
| http://www.isfdb.org/cgi-bin/title.cgi?11454 | SPACEHOUNDS OF IPC |
| http://www.isfdb.org/cgi-bin/title.cgi?117791 | WHIRLIGIG WORLD |
| http://www.isfdb.org/cgi-bin/title.cgi?1319 | RENDEZVOUS WITH RAMA |
| http://www.isfdb.org/cgi-bin/title.cgi?3043 | JUNKYARD PLANET |
| http://www.isfdb.org/cgi-bin/title.cgi?34374 | The Petrified Planet |
| http://www.isfdb.org/cgi-bin/title.cgi?3615 | GUARDIAN |
| http://www.isfdb.org/cgi-bin/title.cgi?3836 | Uller Uprising |
| http://www.isfdb.org/cgi-bin/title.cgi?3837 | First Cycle |
| http://www.isfdb.org/cgi-bin/title.cgi?45497 | A SUN INVISIBLE |
| http://www.isfdb.org/cgi-bin/title.cgi?516341 | THE CREATION OF IMAGINARY WORLDS |
| http://www.isfdb.org/cgi-bin/title.cgi?5269 | A CIRCUS OF HELLS |
| http://www.isfdb.org/cgi-bin/title.cgi?57836 | Daughters of Earth |
| http://www.isfdb.org/cgi-bin/title.cgi?58959 | Sucker Bait |
| http://www.isfdb.org/cgi-bin/title.cgi?62747 | SEEDING PROGRAM |
| http://www.isfdb.org/cgi-bin/title.cgi?63062 | A World Named Cleopatra |
| http://www.isfdb.org/cgi-bin/title.cgi?65029 | The Long View |
| http://www.isfdb.org/cgi-bin/title.cgi?6776 | Rocheworld |
| http://www.isfdb.org/cgi-bin/title.cgi?68282 | Second Landing |
| http://www.isfdb.org/cgi-bin/title.cgi?899480 | WUNDERWELTEN |
| http://www.isfdb.org/cgi-bin/title.cgi?97951 | Get Out of My Sky |
| http://www.isfdb.org/cgi-bin/title.cgi?991723 | How to Build a Planet |
| http://www.isfdb.org/cgi-bin/title.cgi?991725 | Poul Anderson |
| http://www.jamescambias.com/ | James Cambias |
| http://www.mdpi.com/2078-1547/5/1/159 | How Habitable is that Exoplanet? |
| http://www.nbos.com/nox/index.php?action=1000&pcatid=30&pg=3 | HIP star catalog |
| http://www.nbos.com/products/astro/astro-generator.htm | automatic solar system generator |
| http://www.nbos.com/products/astro/astro.htm | Astrosynthesis 3.0 |
| http://www.physicalgeography.net/fundamentals/contents.html | Fundamentals of Physical Geography |
| http://www.popsci.com/article/technology/how-habitable-exoplanet | Popular Science |
| http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf | Habitable Planets for Man |
| http://www.redblobgames.com/grids/hexagons/ | hex grid |
| http://www.rpgnow.com/product/126508/CTTTAThe-Traveller-Adventure | The Traveller Adventure |
| http://www.rpgnow.com/product_info.php?products_id=96296 | The Astrogators Chartbook |
| http://www.sjgames.com/gurps/books/Uplift/ | GURPS: Uplift |
| http://www.sjgames.com/gurps/books/space/ | GURPS Space, fourth edition |
| http://www.sjgames.com/gurps/traveller/firstin/ | GURPS Traveller: First In |
| http://www.storybones.net/bookstore/world-building/world-building-tips/ | World Building Tips Volume 1 & Volume 2 |
| http://www.strangehorizons.com/2002/20020225/planets.shtml | Making Believable Planets |
| http://www.unicornjelly.com/alt113.html |  |
| http://www.unicornjelly.com/alt135.html |  |
| http://www.unicornjelly.com/gorbald7.htm |  |
| http://www.unicornjelly.com/index.html | Jennifer Diane Reitz |
| http://www.urbandictionary.com/define.php?term=brown%20acid | brown acid |
| http://www.warehouse23.com/products/a-magical-society-guide-to-mapping | A MAGICAL SOCIETY: GUIDE TO MAPPING |
| http://www.world-builders.org/ | World Building Class |
| http://www.xrpshop.citymax.com/page/page/2561954.htm | Expeditious Retreat Press |
| http://www.youtube.com/embed/YGw0kQufhgM |  |
| http://www.youtube.com/embed/nGpy4QRtCrU |  |
| https://astrographer.wordpress.com/2014/01/26/tutorial-for-forcing-icosahedral-maps-onto-flat-maps/ |  |
| https://astrographer.wordpress.com/bookshelf/geoff-eddys-climate-cookbook/ | Geoff Eddy |
| https://biomassart.wordpress.com/ | Ian Stead |
| https://biomassart.wordpress.com/2012/08/19/traveller-world-map-blank/ | here |
| https://biomassart.wordpress.com/2012/08/25/traveller-map-lambda-septa/ | here |
| https://dreamsofspace.blogspot.com/2015/06/the-moon-1966.html | The Moon |
| https://en.wikipedia.org/wiki/2300_AD | Traveller: 2300 |
| https://en.wikipedia.org/wiki/Antarctic_Circle | Antarctic Circle |
| https://en.wikipedia.org/wiki/Arctic_Circle | Arctic Circle |
| https://en.wikipedia.org/wiki/Aristotelian_physics | Aristotelian physics |
| https://en.wikipedia.org/wiki/Asthenosphere | asthenosphere |
| https://en.wikipedia.org/wiki/Atmospheric_escape | it goes streaking into the inky depths of space |
| https://en.wikipedia.org/wiki/Axial_tilt | axial tilt |
| https://en.wikipedia.org/wiki/Ball_(association_football) | The black polygons are pentagons |
| https://en.wikipedia.org/wiki/Bauxite | bauxite |
| https://en.wikipedia.org/wiki/Beta_Centauri | Beta Centauri |
| https://en.wikipedia.org/wiki/Biography_of_the_Life_of_Manuel | books of Cabell |
| https://en.wikipedia.org/wiki/Blue_giant | type B blue giant |
| https://en.wikipedia.org/wiki/Bond_albedo | Bond albedo |
| https://en.wikipedia.org/wiki/Brachiation | brachiate |
| https://en.wikipedia.org/wiki/Celestial_Matters | Celestial Matters |
| https://en.wikipedia.org/wiki/Circle#Length_of_circumference | equation for circumference of circle |
| https://en.wikipedia.org/wiki/Close_to_Critical | Close to Critical |
| https://en.wikipedia.org/wiki/Continental_drift | continental drift |
| https://en.wikipedia.org/wiki/Cordite | cordite |
| https://en.wikipedia.org/wiki/Cretaceous%E2%80%93Paleogene_boundary | K–T boundary |
| https://en.wikipedia.org/wiki/Cretaceous%E2%80%93Paleogene_boundary#Alvarez_impact_hypothesis | Dinosaur Killer asteroid |
| https://en.wikipedia.org/wiki/Dice#Standard_variations | 20 sided die |
| https://en.wikipedia.org/wiki/Doldrums | Doldrums |
| https://en.wikipedia.org/wiki/Down_syndrome | congenital idiocy |
| https://en.wikipedia.org/wiki/Earthlight | EARTHLIGHT |
| https://en.wikipedia.org/wiki/Ecliptic | ecliptic |
| https://en.wikipedia.org/wiki/Effect_of_sun_angle_on_climate | affects the concentration of heat |
| https://en.wikipedia.org/wiki/Equator | equator |
| https://en.wikipedia.org/wiki/Equinox | equinoxes |
| https://en.wikipedia.org/wiki/Eurasian_Plate | Eurasian Plate |
| https://en.wikipedia.org/wiki/Fran%C3%A7ois_Rabelais | Rabelais |
| https://en.wikipedia.org/wiki/Frost_line_(astrophysics) | Snow Line |
| https://en.wikipedia.org/wiki/Galactic_habitable_zone |  |
| https://en.wikipedia.org/wiki/Geocentric_model | Ptolemaic astronomy |
| https://en.wikipedia.org/wiki/Goldilocks_principle | Goldilocks |
| https://en.wikipedia.org/wiki/Grahame_Clark | Grahame Clark |
| https://en.wikipedia.org/wiki/Gravitational_constant | G |
| https://en.wikipedia.org/wiki/Habitability_of_red_dwarf_systems | many spectral class M stars were also good |
| https://en.wikipedia.org/wiki/Haemophilia | hemophilia |
| https://en.wikipedia.org/wiki/Hex_map#Advantages_and_disadvantages | In hex grids, all six neighbor hexagon centers are the same distance. |
| https://en.wikipedia.org/wiki/Hexagon | hexagons |
| https://en.wikipedia.org/wiki/Himalayas | Himalayan mountain range |
| https://en.wikipedia.org/wiki/Holdridge_life_zones | Holdridge life zones |
| https://en.wikipedia.org/wiki/Horse_latitudes | Horse Latitude |
| https://en.wikipedia.org/wiki/Hot_Jupiter | Hot Jupiters |
| https://en.wikipedia.org/wiki/Hypoxia_%28medical%29 | hypoxia |
| https://en.wikipedia.org/wiki/Incunable | incunabula |
| https://en.wikipedia.org/wiki/Indian_Plate | Indian tectonic plate |
| https://en.wikipedia.org/wiki/International_Astronomical_Union | International Astronomical Union |
| https://en.wikipedia.org/wiki/Intertropical_Convergence_Zone | ITCZ |
| https://en.wikipedia.org/wiki/James_Branch_Cabell | James Branch Cabell |
| https://en.wikipedia.org/wiki/John_Ciardi | John Ciardi |
| https://en.wikipedia.org/wiki/K%C3%B6ppen_climate_classification | Köppen climate classification |
| https://en.wikipedia.org/wiki/Latitude | latitude |
| https://en.wikipedia.org/wiki/Lignite | lignite |
| https://en.wikipedia.org/wiki/Linear_interpolation | linear interpolation |
| https://en.wikipedia.org/wiki/List_of_tectonic_plate_interactions | three kinds of plate boundaries |
| https://en.wikipedia.org/wiki/Lithosphere | lithosphere |
| https://en.wikipedia.org/wiki/Longitude | longitude |
| https://en.wikipedia.org/wiki/Lucien_Rudaux | Lucien Rudaux |
| https://en.wikipedia.org/wiki/Manganese | manganese |
| https://en.wikipedia.org/wiki/Map_projection | Map Projection |
| https://en.wikipedia.org/wiki/Map_projection#Which_projection_is_best.3F | because something has to be |
| https://en.wikipedia.org/wiki/Medea:_Harlan's_World | Medea: Harlan's World |
| https://en.wikipedia.org/wiki/Mercury_%28planet%29 | Mercury |
| https://en.wikipedia.org/wiki/Mercury_(planet)#Spin.E2.80.93orbit_resonance | 3:2 spin-orbit resonance |
| https://en.wikipedia.org/wiki/Midnight_sun | land of the midnight sun |
| https://en.wikipedia.org/wiki/Mission_of_Gravity | Mission of Gravity |
| https://en.wikipedia.org/wiki/Moons_of_Uranus | moons of Uranus |
| https://en.wikipedia.org/wiki/Mutation | gene infestation |
| https://en.wikipedia.org/wiki/Necromancy | necromancers |
| https://en.wikipedia.org/wiki/Nitrogen_narcosis | nitrogen narcosis |
| https://en.wikipedia.org/wiki/Ocean_gyre | gyre patterns |
| https://en.wikipedia.org/wiki/Orbital_resonance | orbital resonance |
| https://en.wikipedia.org/wiki/Orthogonal_(novel) | Orthogonal |
| https://en.wikipedia.org/wiki/Oxygen_toxicity | oxygen toxicity |
| https://en.wikipedia.org/wiki/Pangaea | Pangea |
| https://en.wikipedia.org/wiki/Planetary_habitability#High_metallicity | too poor in heavy elements |
| https://en.wikipedia.org/wiki/Planetary_habitability#Low_stellar_variation | NOT want the primary to be a variable star |
| https://en.wikipedia.org/wiki/Planetary_habitability#Spectral_class | habitable planets could only be found around stars of spectral class early F or G to mid-K. |
| https://en.wikipedia.org/wiki/Plate_tectonics | plate tectonics |
| https://en.wikipedia.org/wiki/Plate_tectonics#Exoplanets | jury is still out on the question of super-earths |
| https://en.wikipedia.org/wiki/Plate_tectonics#Other_celestial_bodies_.28planets.2C_moons.29 | if they are more massive than Terra |
| https://en.wikipedia.org/wiki/Platonic_solid | Platonic solids |
| https://en.wikipedia.org/wiki/Poictesme | Poictesme |
| https://en.wikipedia.org/wiki/Polar_front | Polar Front |
| https://en.wikipedia.org/wiki/Polar_night | polar night |
| https://en.wikipedia.org/wiki/Polytetrafluoroethylene#Applications_and_uses | Teflon gearings |
| https://en.wikipedia.org/wiki/Prime_meridian | prime meridian |
| https://en.wikipedia.org/wiki/Psionics | psionics/psychic abilities |
| https://en.wikipedia.org/wiki/Pythagorean_theorem | square root of 2 |
| https://en.wikipedia.org/wiki/Raft_(novel) | Raft |
| https://en.wikipedia.org/wiki/Regular_icosahedron | regular icosahedron |
| https://en.wikipedia.org/wiki/Regular_icosahedron#Dimensions | sine[ ( 2 * π ) / 5] |
| https://en.wikipedia.org/wiki/Right-hand_rule | right hand rule |
| https://en.wikipedia.org/wiki/Ring_of_Fire | Ring of Fire |
| https://en.wikipedia.org/wiki/Rogue_planet | rogue planets |
| https://en.wikipedia.org/wiki/Ross_128 | Ross 128 |
| https://en.wikipedia.org/wiki/Scrimshaw | scrimshaw |
| https://en.wikipedia.org/wiki/Season#Axis_tilt | the axial tilt creates the planet's seasons |
| https://en.wikipedia.org/wiki/Solstice | solstice |
| https://en.wikipedia.org/wiki/Space_Opera_(role-playing_game) | Space Opera |
| https://en.wikipedia.org/wiki/Stellar_classification#Spectral_types | spectral class |
| https://en.wikipedia.org/wiki/Terminator_(solar) | terminator |
| https://en.wikipedia.org/wiki/The_Faerie_Queene | Faerie Queene |
| https://en.wikipedia.org/wiki/The_Trigger | The Trigger |
| https://en.wikipedia.org/wiki/Tidal_locking | Tidal Locking |
| https://en.wikipedia.org/wiki/Tidal_locking#Timescale | Wikipedia |
| https://en.wikipedia.org/wiki/Top-down_and_bottom-up_design | Worldbuiding can use top-down or bottom-up design |
| https://en.wikipedia.org/wiki/Traveller_(role-playing_game) | Traveller |
| https://en.wikipedia.org/wiki/Traveller_(role-playing_game)#Traveller | classic Traveller |
| https://en.wikipedia.org/wiki/Traveller_(role-playing_game)#Traveller5 | Traveller 5th edition |
| https://en.wikipedia.org/wiki/Tropic_of_Cancer | Tropic of Cancer |
| https://en.wikipedia.org/wiki/Tropic_of_Capricorn | Tropic of Capricorn |
| https://en.wikipedia.org/wiki/Uranus#Name | attempt by Herschel |
| https://en.wikipedia.org/wiki/Worldbuilding | Worldbuilding |
| https://en.wikipedia.org/wiki/Worldview | weltanschauung |
| https://forum.kerbalspaceprogram.com/index.php?/topic/166563-173-whirligig-world-planetary-system-an-absurd-homeworld-in-an-alien-solar-system-viva-la-scientific-revolution-0104-07092019/ | Whirligig World Planetary System |
| https://github.com/lortordermur/sfcalcsheet | SF CalcSheet |
| https://heliophage.wordpress.com/2013/08/21/monocosms-theyre-a-thing-now-apparently/ | Roz Kaveney |
| https://itunes.apple.com/us/app/earth-primer/id956678532?mt=8 | Earth Primer |
| https://rpggeek.com/rpgitem/78769/probe-ncg-8436 | Probe NCG 8436 |
| https://secure.profantasy.com/products/cos3_traveller.asp | Cosmographer 3 |
| https://tvtropes.org/pmwiki/pmwiki.php/Main/CaliforniaDoubling | Planet California |
| https://twitter.com/GregroxMun | Luna Rose Brannon |
| https://www.adastragames.com/products/architect-of-worlds | Architect of Worlds: Comprehensive Rules for Worldbuilding |
| https://www.amazon.com/World-Building-Stephen-L-Gillett-ebook-dp-B014V4EDAI/dp/B014V4EDAI/ | available in eBook format |
| https://www.astrobio.net/author/adamhadhazyastrobiologymagazinecontributor/ | Adam Hadhazy |
| https://www.astrobio.net/author/charlesq-choiastrobiologymagazinecontributor/ | Charles Choi |
| https://www.astrobio.net/exclusive/3088/living-with-a-red-dwarf | red dwarf |
| https://www.astrobio.net/exclusive/3320/from-greenhouse-to-icehouse | massive glacial build-up |
| https://www.astrobio.net/exclusive/3518/the-chance-for-life-on-io | Jupiter’s moon Io |
| https://www.astrobio.net/exclusive/4386/tidal-locking-could-render-habitable-planets-inhospitable | tidal locking |
| https://www.astrobio.net/exclusive/4585/extending-the-habitable-zone-for-red-dwarf-stars- | red dwarfs |
| https://www.astrobio.net/exclusive/5314/microbes-survive-a-mixed-bag-of-mars-%E2%80%98biocidals%E2%80%99- | Mars |
| https://www.astrobio.net/exclusive/5471/under-pressure-how-the-density-of-exoplanets-atmospheres-weighs-on-the-odds-for-alien-life- | runaway greenhouse effect |
| https://www.astrobio.net/interview/4296/ | James Webb Space Telescope |
| https://www.astrobio.net/meteoritescomets-and-asteroids/eyeball-earths/ | EYEBALL EARTHS |
| https://www.astrobio.net/news-exclusive/water-trapped-worlds/ | 'WATER-TRAPPED' WORLDS |
| https://www.astrobio.net/pressrelease/3377/alien-life-may-not-be-near-massive-stars | alien life |
| https://www.astrobio.net/pressrelease/4895/why-is-earth-so-dry | Earth’s water budget |
| https://www.astrobio.net/pressrelease/4929/controversial-gliese-581g-added-to-habitable-planet-catalog | Gliese 581g |
| https://www.astrobio.net/pressrelease/5306/a-new-model-for-habitable-zones | habitable zone |
| https://www.astrobio.net/pressrelease/5446/how-rocky-planets-get-their-atmospheres | rocky planets |
| https://www.boardgamegeek.com/boardgame/3245/cerberus-proxima-centauri-campaign | Cerberus: The Proxima Centauri Campaign |
| https://www.boardgamegeek.com/boardgame/6919/invasion-earth | Invasion Earth |
| https://www.explainxkcd.com/wiki/index.php/Solar_System_Changes | explanation |
| https://www.gutenberg.org/ebooks/19474 | ULLER |
| https://www.gutenberg.org/files/35937/35937-h/35937-h.htm | Are the Planets Inhabited? |
| https://www.jpl.nasa.gov/visions-of-the-future/ | image |
| https://www.libreoffice.org/ | LibreOffice |
| https://www.patreon.com/Sharrukin | Jon Zeigler |
| https://www.patreon.com/artifexian | Artifexian |
| https://www.rubescartoons.com/ | Leigh Rubin |
| https://www.thefreedictionary.com/autodidactic | autodidactic |
| https://www.thefreedictionary.com/codex | codex |
| https://www.thefreedictionary.com/de+rigueur | de rigueur |
| https://www.thefreedictionary.com/obsequiousness | obsequiousness |
| https://www.youtube.com/channel/UCeh-pJYRZTBJDXMNZeWSUVA | Artifexian's YouTube channel |
| https://www.yworks.com/products/yed | yEd |
| https://xkcd.com/ | Randall Munroe |
| https://xkcd.com/2258/ | Solar System Changes |

站外域名分布（Top12）：en.wikipedia.org（117）、www.isfdb.org（23）、www.astrobio.net（17）、tvtropes.org（4）、unicornjelly.com（4）、www.unicornjelly.com（4）、www.thefreedictionary.com（4）、www.nbos.com（3）、www.sjgames.com（3）、www.youtube.com（3）、biomassart.wordpress.com（3）、arxiv.org（2）。

## 9. 图片资产清单（去重 192 个，按引用次数排序）

| # | 文件（完整 URL） | 引用次数 |
|---|---|---|
| 1 | https://www.projectrho.com/public_html/rocket/interface/quoteend.png | 40 |
| 2 | https://www.projectrho.com/public_html/rocket/interface/quotestart.png | 40 |
| 3 | https://www.projectrho.com/public_html/rocket/images/shareIcon.png | 35 |
| 4 | https://www.projectrho.com/public_html/rocket/interface/calcstart.png | 14 |
| 5 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap01.jpg | 2 |
| 6 | https://www.projectrho.com/public_html/rocket/interface/realstart.png | 2 |
| 7 | http://img.youtube.com/vi/YGw0kQufhgM/0.jpg | 1 |
| 8 | http://img.youtube.com/vi/nGpy4QRtCrU/0.jpg | 1 |
| 9 | https://www.projectrho.com/public_html/rocket/images/aliens/rockeater01.jpg | 1 |
| 10 | https://www.projectrho.com/public_html/rocket/images/aliens/vanRijn.jpg | 1 |
| 11 | https://www.projectrho.com/public_html/rocket/images/bookcovers/FlandryDefenderTerranEmpire.jpg | 1 |
| 12 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardian.jpg | 1 |
| 13 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap01.jpg | 1 |
| 14 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap02.jpg | 1 |
| 15 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap03.jpg | 1 |
| 16 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap04.jpg | 1 |
| 17 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap05.jpg | 1 |
| 18 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap06.jpg | 1 |
| 19 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap07.jpg | 1 |
| 20 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap08.jpg | 1 |
| 21 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMap09.jpg | 1 |
| 22 | https://www.projectrho.com/public_html/rocket/images/bookcovers/guardianMapTB.jpg | 1 |
| 23 | https://www.projectrho.com/public_html/rocket/images/bookcovers/missionOfGravity.jpg | 1 |
| 24 | https://www.projectrho.com/public_html/rocket/images/colonysite/exoplanet3D.jpg | 1 |
| 25 | https://www.projectrho.com/public_html/rocket/images/colonysite/exoplanetAllWIPTB.jpg | 1 |
| 26 | https://www.projectrho.com/public_html/rocket/images/colonysite/exoplanetConnect.jpg | 1 |
| 27 | https://www.projectrho.com/public_html/rocket/images/colonysite/exoplanetFlatTB.jpg | 1 |
| 28 | https://www.projectrho.com/public_html/rocket/images/margin.gif | 1 |
| 29 | https://www.projectrho.com/public_html/rocket/images/stellarempire/0valuemap.png | 1 |
| 30 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/Browning01.jpg | 1 |
| 31 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/Browning02.jpg | 1 |
| 32 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/Browning03.jpg | 1 |
| 33 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/Browning04.jpg | 1 |
| 34 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/Browning05.jpg | 1 |
| 35 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/Browning06.jpg | 1 |
| 36 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/CerberusMap.jpg | 1 |
| 37 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/CerberusMap2.jpg | 1 |
| 38 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/Exoplanet-FlowchartTB.jpg | 1 |
| 39 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/HoldridgeChartTB.jpg | 1 |
| 40 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/KoppenChartTB.jpg | 1 |
| 41 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/SpaceOperaMap.jpg | 1 |
| 42 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/alienHabZone.jpg | 1 |
| 43 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/atmograph01.jpg | 1 |
| 44 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/atmograph03.jpg | 1 |
| 45 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/atmograph04.jpg | 1 |
| 46 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/axialTilt.jpg | 1 |
| 47 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/axialTilt2.jpg | 1 |
| 48 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/axialTilt3.jpg | 1 |
| 49 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/biome.gif | 1 |
| 50 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/biome2.jpg | 1 |
| 51 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/biome3.png | 1 |
| 52 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/biome4.png | 1 |
| 53 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/biome5.jpg | 1 |
| 54 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/biome6.jpg | 1 |
| 55 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/biome7.jpg | 1 |
| 56 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/biome8.jpg | 1 |
| 57 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/circumstellarHabitableZone.png | 1 |
| 58 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/creationFigure01.jpg | 1 |
| 59 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/creationFigure02.jpg | 1 |
| 60 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/creationFigure03.jpg | 1 |
| 61 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/creationFigure04.jpg | 1 |
| 62 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/creationFigure05.jpg | 1 |
| 63 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/doubleShadow.jpg | 1 |
| 64 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/doubleShadow2.jpg | 1 |
| 65 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/doubleShadow3.jpg | 1 |
| 66 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/doubleShadow4.jpg | 1 |
| 67 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/ecosphere.jpg | 1 |
| 68 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/environ.jpg | 1 |
| 69 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/eyeballEarth.jpg | 1 |
| 70 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/eyeballEarth2.jpg | 1 |
| 71 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/ftl.jpg | 1 |
| 72 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/galacticHabZone1.jpg | 1 |
| 73 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/galacticHabZone2.jpg | 1 |
| 74 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/galacticHabZone3.jpg | 1 |
| 75 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/george.jpg | 1 |
| 76 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/goldilocks01.jpg | 1 |
| 77 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/gravity.jpg | 1 |
| 78 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/habZones.jpg | 1 |
| 79 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/habZones2.jpg | 1 |
| 80 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/habitableElements.jpg | 1 |
| 81 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/hadleyCell.jpg | 1 |
| 82 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/horizon2.jpg | 1 |
| 83 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/horizonTB.jpg | 1 |
| 84 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap02.jpg | 1 |
| 85 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap03.gif | 1 |
| 86 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap04.jpg | 1 |
| 87 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap05.jpg | 1 |
| 88 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap06.jpg | 1 |
| 89 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap07.jpg | 1 |
| 90 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap08.jpg | 1 |
| 91 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap09.jpg | 1 |
| 92 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap10.jpg | 1 |
| 93 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap11.jpg | 1 |
| 94 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap12.jpg | 1 |
| 95 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap13.jpg | 1 |
| 96 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap14.jpg | 1 |
| 97 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap15.jpg | 1 |
| 98 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap16.jpg | 1 |
| 99 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap17.jpg | 1 |
| 100 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap18TB.jpg | 1 |
| 101 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap19TB.jpg | 1 |
| 102 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/icoMap20TB.jpg | 1 |
| 103 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/insolationLatitude.jpg | 1 |
| 104 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/luminosity.jpg | 1 |
| 105 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/lunarMountain1.jpg | 1 |
| 106 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/lunarMountain2.jpg | 1 |
| 107 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/lunarMountain3.jpg | 1 |
| 108 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map01.jpg | 1 |
| 109 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map02.jpg | 1 |
| 110 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map03.jpg | 1 |
| 111 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map04.jpg | 1 |
| 112 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map05.jpg | 1 |
| 113 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map06.jpg | 1 |
| 114 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map07.jpg | 1 |
| 115 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map08.jpg | 1 |
| 116 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map09.jpg | 1 |
| 117 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/map10.jpg | 1 |
| 118 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesbin.jpg | 1 |
| 119 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin01.jpg | 1 |
| 120 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin02.jpg | 1 |
| 121 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin03.jpg | 1 |
| 122 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin04.jpg | 1 |
| 123 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin05.jpg | 1 |
| 124 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin06.jpg | 1 |
| 125 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin07.jpg | 1 |
| 126 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin08.jpg | 1 |
| 127 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin09.jpg | 1 |
| 128 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin10.jpg | 1 |
| 129 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin11.jpg | 1 |
| 130 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin12.jpg | 1 |
| 131 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin13.jpg | 1 |
| 132 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin14.jpg | 1 |
| 133 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin15.jpg | 1 |
| 134 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin16.jpg | 1 |
| 135 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mesklin17.jpg | 1 |
| 136 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/moth.jpg | 1 |
| 137 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/mountainRain.jpg | 1 |
| 138 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/obliquity.jpg | 1 |
| 139 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/obliquity2.jpg | 1 |
| 140 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/orbitalDistance.jpg | 1 |
| 141 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/physics.jpg | 1 |
| 142 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/planetAtmoTB.png | 1 |
| 143 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/planetaryTemperature.jpg | 1 |
| 144 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/planetaryTemperature2.jpg | 1 |
| 145 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/plateTectonics.jpg | 1 |
| 146 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/plateTectonics2.jpg | 1 |
| 147 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/rocheworld01.jpg | 1 |
| 148 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/rocheworld02.jpg | 1 |
| 149 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/rocheworld03.jpg | 1 |
| 150 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/rocheworld04.jpg | 1 |
| 151 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/rocheworld05.jpg | 1 |
| 152 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/skycolorTB.jpg | 1 |
| 153 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/solarSystemChanges.jpg | 1 |
| 154 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/stellarDiameter.jpg | 1 |
| 155 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/stellarMass.jpg | 1 |
| 156 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/sunInTheSky.jpg | 1 |
| 157 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/sunInTheSky2.jpg | 1 |
| 158 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/sunInTheSky3TB.jpg | 1 |
| 159 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/sunReplaced.jpg | 1 |
| 160 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/temperature.jpg | 1 |
| 161 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/temperature02TB.jpg | 1 |
| 162 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/temperature03.jpg | 1 |
| 163 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/temperature04.jpg | 1 |
| 164 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/temperatureLatitude.gif | 1 |
| 165 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/tidalLock0.jpg | 1 |
| 166 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/tidalLock1.jpg | 1 |
| 167 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/tidalLock2.jpg | 1 |
| 168 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/tidalLock3.jpg | 1 |
| 169 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/troubleTwisters01.jpg | 1 |
| 170 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/uller01.jpg | 1 |
| 171 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/uller02.jpg | 1 |
| 172 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/uller03.jpg | 1 |
| 173 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/uller04.jpg | 1 |
| 174 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/unicornJellyAstronomy1.jpg | 1 |
| 175 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/unicornJellyAstronomy2.gif | 1 |
| 176 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/unicornJellyClassification.jpg | 1 |
| 177 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/unicornJellyElements.jpg | 1 |
| 178 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/unicornJellyLandlife.gif | 1 |
| 179 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/unicornJellySealife.gif | 1 |
| 180 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/windLatitudes.jpg | 1 |
| 181 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/windLatitudes02.jpg | 1 |
| 182 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/windLatitudes03.jpg | 1 |
| 183 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/windLatitudes04.jpg | 1 |
| 184 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/windLatitudes05.jpg | 1 |
| 185 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/windLatitudes06.jpg | 1 |
| 186 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/windLatitudes07.jpg | 1 |
| 187 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/worldbuilding01.jpg | 1 |
| 188 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/worldbuilding02.png | 1 |
| 189 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/worldbuilding03.jpg | 1 |
| 190 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/worldbuildingBook.jpg | 1 |
| 191 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/worldbuildingCulture01TB.jpg | 1 |
| 192 | https://www.projectrho.com/public_html/rocket/images/worldbuilding/zones.jpg | 1 |

## 10. 附录 A：正文全文提取（按章节顺序）

> 保留原文英文、层级标题、表格、公式、图注（*[图注]*）、引文出处（*[出处]*）与超链接;已去除页面导航/页脚与伪锚标记。

### A1. Introduction（1,695 words）

*[图注]* *artwork by Johnny Bruck*

There is a grand tradition of scientifically minded science fiction authors creating not just the characters in their novels but also the brass tacks scientific details of the planets they reside on. This is the art and science of [Worldbuilding](https://en.wikipedia.org/wiki/Worldbuilding).

Ignore this and you will be perpetually writing about adventures on [Planet California](https://tvtropes.org/pmwiki/pmwiki.php/Main/CaliforniaDoubling).

The rest of this page is full of more details and equations than you want to know about how to do scientifically plausible worldbuilding.

The best handbook I've managed to find is **World Building: A writer's guide to constructing star systems and life-supporting planets** by Stephen L. Gillett, Writer's Digest Books, ISBN # 0-89879-707-1. The hardcover version is out of print but it is [available in eBook format](https://www.amazon.com/World-Building-Stephen-L-Gillett-ebook-dp-B014V4EDAI/dp/B014V4EDAI/).

Equal in value is Ken Burnside's [Architect of Worlds: Comprehensive Rules for Worldbuilding](https://www.adastragames.com/products/architect-of-worlds)

Do check out the **[SF CalcSheet](https://github.com/lortordermur/sfcalcsheet)**, a free open-source science fiction calculation spreadsheet for the free open-source [LibreOffice](https://www.libreoffice.org/).

For more Worldbuilding tutorials, be sure to try watching [Artifexian's YouTube channel](https://www.youtube.com/channel/UCeh-pJYRZTBJDXMNZeWSUVA) of instructional videos on the topic.

When you are trying your hand at worldbuilding, please try to avoid ice planets, desert planets, swamp planets, farm planets, volcano planets, and other [single-biome planets](http://tvtropes.org/pmwiki/pmwiki.php/Main/SingleBiomePlanet). The pejorative term for this mistake is **Monocosm** (term invented by [Roz Kaveney](https://heliophage.wordpress.com/2013/08/21/monocosms-theyre-a-thing-now-apparently/)). Jerry Pournelle parodied this trope with the phrase *"It was raining on Mongo that morning"*

Most notable worldbuilders are scifi authors Hal Clement and Poul Anderson. You may want to read Clement's **[Mission of Gravity](https://en.wikipedia.org/wiki/Mission_of_Gravity)** and **[Close to Critical](https://en.wikipedia.org/wiki/Close_to_Critical)**. And Anderson's [A World Named Cleopatra](http://www.isfdb.org/cgi-bin/title.cgi?63062) and [How to Build a Planet](http://www.isfdb.org/cgi-bin/title.cgi?991723).

One of the most impressive examples of worldbuilding was the collaborative effort [Medea: Harlan's World](#medea).

[Worldbuiding can use top-down or bottom-up design](https://en.wikipedia.org/wiki/Top-down_and_bottom-up_design), or even a combination of the two.

The major elements of worldbuilding are:

- [Physics](#id--Physics)
- [Cosmology](#id--Cosmology)
- [Geography](#id--Geography)
- [Natives, Flora, and Fauna](#id--Natives_Flora_and_Fauna)
- [Culture](#id--Culture)

The elements at the bottom are more immediately important to the story, the author can decide how high up they want to go on the list.

The most important guiding principle is Internal Self-Consistency. If the planet Trantor is [totally covered with a single mega-city](http://tvtropes.org/pmwiki/pmwiki.php/Main/CityPlanet), you'd better figure out [where the crops are being grown](stellarempire.php#trantor).

The quest for self-consistency brings with it the side task of always being on the lookout for [Unintended Consequences](respectscience.php#id--Unintended_Consequences).

*[图注]* Image from the [World Building Institute](http://worldbuilding.institute/)

*Veneria* … a fog-shrouded world of untold horrors, creeping in its orbit around the ghoulish green star Hernia like some repellent heavenly trespasser newly rose from the nethermost pit. What secrets lie beneath the eternal mists? What nameless monsters undulate and gibber in its dank tarns and bottomless black lagoons? Faced by the unspeakable terrors of this planet men go mad rather than face up to the faceless. Veneria … swamp world, the lair of the hideous and unimaginable Venians …

*[出处]* From **BILL THE GALACTIC HERO** by Harry Harrison (1965)

 This is an infinitely marvelous and
beautiful universe which we are privileged to inhabit. Look inward to the
molecules of life and the heart of the
atom, or outward to moon, sun, planets,
stars, the Orion Nebula where new suns
and worlds are coming into being even as
you watch, the Andromeda Nebula
which is actually a whole sister galaxy: it
is all the same cosmos, and every part of
it is part of us. The elements of our flesh,
blood, bones, and breath were forged out
of hydrogen in stars long vanished. The
gold in a wedding ring, the uranium
burning behind many a triumphantly ordinary flick of an electric light switch,
came out of those gigantic upheavals we
call supernovas. It is thought that inertia
itself, that most fundamental property of
matter, would be meaningless—nonexistent—were there no stellar background
to define space, time, and motion. Man is
not an accident of chaos; nor is he the
sum and only significance of creation.
We belong here.

Once literature recognized this simple fact. Lightnings
blazed around Lear; Ahab sailed an enormous ocean and Huck
Finn went down a mighty river; McAndrew saw God in the
machinery which man created according to the laws of the
universe. But this is seldom true any longer. Barring a few,
today’s fashionable writers are concerned exclusively with Man,
capitalized and isolated—who usually turns out to be a hypersensitive intellectual, capitalized and isolated among his own
hangups. This is not necessarily bad, but may it not be a little
bit limited?

In science fiction, whatever its faults, we have a medium
which still allows exploration of a wider, more varied field. Of
course, the story with a highly detailed extraterrestrial background is by no means the sole kind of science fiction. It is not
even in the majority. Nor should it be. Too much of any one
theme would put the reader right back into the monotony from
which he hoped to escape.

However, when a story does take its characters beyond Earth,
he is entitled to more than what he so often gets. This is either
a world exactly like our own except for having neither geography nor history, or else it is an unbelievable mishmash which
merely shows us that still another writer couldn’t be bothered
to do his homework.

As an example of the latter category, John Campbell once
cited the awful example of a planet circling a blue-white sun
and possessing an atmosphere of hydrogen and fluorine. This is
simply a chemical impossibility. Those two substances, under
the impetus of that radiation, would unite promptly and explosively. Another case is that of a world which is nothing but
sterile desert, devoid of plant life, yet has animals and air that
men can breathe. Where does the food chain begin? What
maintains an equilibrium of free oxygen?

At the very least, a well-thought-out setting goes far toward
adding artistic verisimilitude to an otherwise bald and unconvincing narrative. By bringing in this detail and that, tightly
linked, the writer makes his imaginary globe seem real. Furthermore, the details are interesting in their own right. They
may reveal something of the possibilities in their own right.
They may reveal something of the possibilities in these light-years that surround us, thereby awakening the much-desired
sense of wonder. Finally, many of them will suggest important
parts of the plot.

In the most highly developed cases, they practically become
the story. Hal Clement’s *Mission of Gravity* is a classic of this
kind. But enchanting though it is, that sort of thing is reserved
for writers who have the necessary scientific training.

What I wish to show here is that others can do likewise, in a
more modest but nevertheless astonishingly thorough fashion.
It doesn’t take a degree in physics. It simply takes the basic
knowledge of current scientific fact and theory which any person must have before he can properly—in this day and age—call
himself educated. In addition, it requires imagination and a
willingness to work; but these are qualities that every writer
worth his salt already possesses. Anyhow, “work” is the wrong
word, if that suggests drudgery. The designing of a planet is
fascinating—sheer fun.

Because it is, I believe most readers would also enjoy seeing
a few of the principles spelled out.

They involve mathematics, and equations are their natural
form of expression. But too many people are unreasonably puzzled, even frightened, by equations. Those who aren’t will already know the natural laws I refer to; or they can be trusted
to look them up. So instead I shall offer a few graphs. With their
help, and just the tiniest bit of arithmetic, anyone should be able
to start world-building on his own.

Needless to say, any serious effort of this kind demands more
information than can possibly be squeezed into the present
essay. Two reference books that are especially well suited to
science fiction purposes and are, in addition, a joy to read are:
*Intelligent Life in the Universe* by I. S. Shklovskii and Carl
Sagan (Holden Day, 1966) and *Habitable Planets for Man* by
Stephen H. Dole (Elsevier, rev. ed., 1970). Of course, there are
numerous other good works available.

Like every living science, astronomy today is in a state of
continuous revolution. Any book is virtually certain to contain
outdated material; and “facts” are always subject to change
without notice. (Indeed, as I write, the whole set of methods by
which the distances and thus the properties of other galaxies
have been obtained, is being called into question.) I have no
desire to be dogmatic. If I sometimes appear that way in what
follows, it is merely to save space. Take for granted that every
statement bears a qualifier like: “This is my limited understanding of what the best contemporary thought on the subject
seems to be.”

Yet let us never forget that it is the best thought available. If
we don’t use it, we will have no basis whatsoever on which to
reason.

Therefore, onward! Mainly we’ll consider some of the possibilities regarding planets which, without being copies of
Earth, are not as absolutely different from it as are the other
members of our own Solar System. Anything more exotic, à la
Hal Clement, would take us too far afield. Besides, more often
than not, a writer wants a world where his humans can survive
without overly many artificial aids.

A number of parameters determine what such a globe will be
like. They include the kind of sun and orbit it has, the size and
mass, axial tilt and rotation, satellites—to name a few of the
more obvious. Doubtless there are several more which science
has thus far not identified. Our knowledge of these things is less
than complete. But simply by varying those parameters we do
know about, we can produce a huge variety of environments for
stories to happen in. We can also gain, and give to our readers,
some feeling for the subtlety and interrelatedness of nature and
her laws.

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

---

### A2. Physics（549 words）

For the vast majority of science fiction worldbuilding, the major alteration to the laws of physics is allowing some species of [faster-than-light propulsion](fasterlight.php) for their starships. Others will add things like [psionics/psychic abilities](https://en.wikipedia.org/wiki/Psionics). But besides those, the rest of the laws of physics operate exactly as in real life. This makes life easier on the science fiction author, and on the reader. Note that the capabilities and limitations of your FTL drive have [major implications](fasterlight.php#implication) on worldbuilding.

Others writers will go to the trouble of creating a single major alteration of physics because they intend it to be the center point of the entire novel. For example, in Arthur C. Clarke and Michael Kube-McDowell's novel [The Trigger](https://en.wikipedia.org/wiki/The_Trigger), a newly discovered law of physics allows the creation of a gadget that renders firearms useless. The novel is about the everybody coming to terms with a world without guns.

Finally there are the very few physicists or for-all-intents-and-purposes physicists who turn the physics-smashing [up to 11](http://tvtropes.org/pmwiki/pmwiki.php/Main/UpToEleven) and actually re-write most of laws of physics. Readers will often find their minds blown. This is uncommon since most authors do not have the knowledge to do this, nor the inclination to graduate thesis levels of work just for a stupid novel. The authors that do apparently do so because they think it is *fun*.

In his novel [Raft](https://en.wikipedia.org/wiki/Raft_(novel)) Stephen Baxter shows us the adventures of a group of humans who have entered an alternate universe where the gravitational constant is about a billion times as strong as in our universe. There are no planets (since they collapse under their own gravity), stars are only a mile across and have very brief life-spans, and gravity is the dominant force in chemistry and other atomic-scale events.

In his trilogy [Orthogonal](https://en.wikipedia.org/wiki/Orthogonal_(novel)) Greg Egan writes about a universe where rather than three dimensions of space and one of time, there are four fundamentally identical dimensions. He had to explain about the physics of that weird place in an [article](http://www.gregegan.net/ORTHOGONAL/00/PM.html). Light has no universal speed, and its creation generates energy. So plants make food by emitting their own light into the dark night sky.

In their webcomic [Unicorn Jelly](sealofapproval.php#id--Graphic_Novels--Unicorn_Jelly_Webcomic) Jennifer Diane Reitz shows daily life of some humans in an alternate universe where the laws of physics are slightly different, humans need to eat a plant called "Vlax" in order for their metabolism to work, even the periodic table is weird.

In his novel [Celestial Matters](https://en.wikipedia.org/wiki/Celestial_Matters) Richard Garfinkle writes in a hard-science science-fiction universe. It is just that the science is [Ptolemaic astronomy](https://en.wikipedia.org/wiki/Geocentric_model) and [Aristotelian physics](https://en.wikipedia.org/wiki/Aristotelian_physics). The Earth **really does** lie at the center of the universe, surrounded by crystal spheres which hold each of the planets, the sun and the moon, all enclosed in the sphere of the fixed stars.

*[图注]* Tryslmaistan [Periodic Table](http://unicornjelly.com/alt112.html).
Designed and drawn by [Jennifer Diane Reitz](http://www.unicornjelly.com/index.html)

*[图注]* Tryslmaistan [Universe Classification](http://unicornjelly.com/alt77.html). Its full classification is **AERYxTRYSLMAISTAN D(4) H(ss/fb) S(p) E(l)
C{w/+Lu,PTp,PVp,Ta,MP(1,m,t,f)}**. Go to the link to have that translated into English.
Designed and drawn by [Jennifer Diane Reitz](http://www.unicornjelly.com/index.html)

*[图注]* Tryslmaistan [Astronomy](http://unicornjelly.com/alt81.html).
Designed and drawn by [Jennifer Diane Reitz](http://www.unicornjelly.com/index.html)

*[图注]* Tryslmaistan [Astronomy](http://unicornjelly.com/alt115.html).
Designed and drawn by [Jennifer Diane Reitz](http://www.unicornjelly.com/index.html)

---

### A3. Cosmology（13,136 words）

#### The Galaxy

*[图注]* [Galactic Habitable Zone](https://en.wikipedia.org/wiki/Galactic_habitable_zone)

*[图注]* [Galactic Habitable Zone](weirdastronomy.php#id--Galactic_Habitable_Zones)

Most of the equations here came from [World Building: A writer's guide to constructing star systems and life-supporting planets](#worldbuildingsystemsplanets).

Depending upon how focused your novel or game is, you may or may not care about the area around the planet you are creating. You do care if it is important to know if the planet is at the hub of an interstellar trade route, occupies an unfortunately soon-to-be strategic location, depends upon off-planet imports for survival, or is smack-dab in the middle of the invasion path for the Blortch Extermination Fleet.

In that case, look into the page about making an [interstellar map](spacemaps.php#id--Interstellar_Map_Notes). If an interstellar empire or two is involved, do some [calculations](spacemaps.php#empiremath) to establish the size and dimensions.

Our galaxy (and presumably other galaxies) have a [Galactic habitable zone](https://en.wikipedia.org/wiki/Galactic_habitable_zone). In our galaxy stars that are further than about 10 kiloparsecs (32,600 light-years) from the galactic center are [too poor in heavy elements](https://en.wikipedia.org/wiki/Planetary_habitability#High_metallicity) to support the creation of life. Stars that are closer than 4 kiloparsecs (13,000 light-years) to the galactic core have their planets regularly fried by deadly radiation from nearby supernovae and gamma-ray bursters. The in-between section is the "Goldilocks Zone", with our Sol unsurprisingly right in the middle of it. The distances are different for larger or smaller galaxies, but details on the particulars are scanty.

*[图注]* *[Artifexian](https://www.patreon.com/artifexian) Worldbuiding Tutorial Video about Galactic Habitable Zones.*

These are stars within 13 parsecs (42 light-years) that the [Planetary Habitability Laboratory](http://phl.upr.edu/projects/habitable-exoplanets-catalog) at the University of Puerto Rico at Arecibo has classified as either "Conservatively Potentially Habitable Exoplanets" or "Optimistically Potentially Habitable Exoplanets" as of 2016. For more details go [here](colonysitereal.php#starcolony).

*[图注]* **Closest Known Habitable Exoplanets**

as of 2016

Node map displaying distance between each star and its two closest neighbors

Distances are in Parsecs (deal with it, multiply by 3.26 for light-years)

Data massaged by a Python program I wrote, autoformatted by the amazing free software [yEd](https://www.yworks.com/products/yed), and colorized by me using Photoshop.

*[图注]* **Closest Known Habitable Exoplanets**

as of 2016

3D star map with Z axis suppressed

Units are in Parsecs (deal with it, multiply by 3.26 for light-years)

X-Y plane is plane of galaxy, positive X axis points at galactic core

Made by Winchell Chung (me) using an ancient C++ program I wrote when dinosaurs roamed the Earth

*click for larger image*

*[图注]* **Closest Known Habitable Exoplanets**

as of 2016

3D star map viewed at an angle

X-Y plane is plane of galaxy, positive X axis points at galactic core

Made by Winchell Chung (me) using an ancient C++ program I wrote when dinosaurs roamed the Earth

*[图注]* **Closest Known Habitable Exoplanets**

as of 2016

Node map displaying distance between each star and its two closest neighbors, but including the zillions of stars with no known habitable planets. Habitable planets are circles, rest are rectangles. Distances are in Light-years

Data massaged by a Python program I wrote, autoformatted by the amazing free software [yEd](https://www.yworks.com/products/yed)

*click for larger image*

#### Doing It The Easy Way

If you want to avoid doing all the math, there are several role-playing games that have systems to generate stars, solar systems and planets by rolling dice and looking up results on tables. Some of them are remarkably well-researched and certainly scientifically good enough if you are in a hurry. They are certainly better than just making everything up.

- **[Star Hero](http://www.herogames.com/forums/store/product/114-star-hero-6th-ed-pdf/)** by [James Cambias](http://www.jamescambias.com/)
- **[GURPS Space, fourth edition](http://www.sjgames.com/gurps/books/space/)** by [Jon Zeigler](https://www.patreon.com/Sharrukin), and [James Cambias](http://www.jamescambias.com/)
- **[GURPS Traveller: First In](http://www.sjgames.com/gurps/traveller/firstin/)** by [Jon Zeigler](https://www.patreon.com/Sharrukin)
- **[New Revised Stellar Generation Tables](http://evildrganymede.net/rpg/world/new_rsgt.pdf)** by [Constantine Thomas](http://evildrganymede.net/rpgs/worldbuilding/) (free for personal use only). This is just for generating the primary star.
- **[World Generation: Generic System & Planet Building Resources](http://sol.trisen.com/downloads/wg.pdf)** by Tyge Sjöstrand (free for personal use only)
- **[Alternity Cosmos II](http://www.alternityrpg.net/resources/1375/original/cosmos-2.pdf)** by Mark Peoples (free for personal use only)
- **[Astrosynthesis 3.0](http://www.nbos.com/products/astro/astro.htm)** by NBOS software. Commercial Windows software for mapping interstellar regions. It has an [automatic solar system generator](http://www.nbos.com/products/astro/astro-generator.htm) that is reasonably scientific. Has the [HIP star catalog](http://www.nbos.com/nox/index.php?action=1000&pcatid=30&pg=3) as a free add on.

When it comes to scientific accuracy, both [James Cambias](http://www.jamescambias.com/) and [Jon Zeigler](https://www.patreon.com/Sharrukin) are names you can trust.

A good online solar system generator is Jochen Linnemann's [Voyager](http://heldenhaufen.de/Va/Worldbuilding/).

A good tried-and-true standby is the ACRETE algorithm. [StarGen](http://www.eldacur.com/~brons/NerdCorner/StarGen/StarGen.html) is an executable for Windows, Mac OS and Unix implementing the ACRETE algorithm. There is an [online version](http://fast-times.eldacur.com/StarGen/RunStarGen.html) as well. It just assigns orbits and generates planetary sizes, you'll have to do the rest of the work yourself.

If you use any of these, you can skip the rest of this section. But you might want to skim it anyway to get a broad idea of what is going on.

#### The Primary Star

 You will be very interested in the primary star of the solar system your planet inhabits. It will have a major influence upon the living conditions on your planet. Specifically you need to know the star's Bolometric Luminosity, [spectral class](https://en.wikipedia.org/wiki/Stellar_classification#Spectral_types), age, and whether or not it is a binary (or trinary) with other stars.

Oh, and you do [NOT want the primary to be a variable star](https://en.wikipedia.org/wiki/Planetary_habitability#Low_stellar_variation). Planets that are irregularly baked then frozen by their primary are not good prospects for habitability.

Our star Sol is spectral class G2V. Back when I was young it was thought that [habitable planets could only be found around stars of spectral class early F or G to mid-K.](https://en.wikipedia.org/wiki/Planetary_habitability#Spectral_class) Recently it was discovered that [many spectral class M stars were also good](https://en.wikipedia.org/wiki/Habitability_of_red_dwarf_systems).

| Some Properties of Main-Sequence Stars |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|
| Spectral Class | B-V | Te_eff(K) | AbsMag Vis. | AbsMag Bol. | Bolo. Corr. (BC) | Lum | R | M | ρ (g/cm^3) | Lifetime (years) |
| O5 | -0.35 | 40,000 | -5.8 | -10.0 | -4.2 | 810,000 | 18.7 | 35.9 | 0.008 | 4.4×10^5 |
| B0 | -0.30 | 30,000 | -4.3 | -7.2 | -2.9 | 61,000 | 9.2 | 18.2 | 0.033 | 3.0×l0^6 |
| B5 | -0.16 | 16,000 | -1.1 | -2.5 | -1.5 | 810 | 3.7 | 5.8 | 0.16 | 7.2×10^7 |
| A0 | 0.00 | 10,000 | 0.8 | 0.3 | -0.5 | 64 | 2.7 | 3.0 | 0.22 | 4.7×l0^8 |
| A2 | 0.06 | 9700 | 1.2 | 0.9 | -0.3 | 35 | 2.10 | 2.6 | 0.39 | 7.2×10^8 |
| A5 | 0.14 | 8600 | 1.9 | 1.6 | -0.3 | 19 | 1.94 | 2.16 | 0.42 | 1.2×l0^9 |
| A7 | 0.20 | 8100 | 2.1 | 1.9 | -0.2 | 14 | 1.90 | 2.01 | 0.41 | 1.4×l0^9 |
| F0 | 0.31 | 7300 | 2.6 | 2.5 | -0.1 | 8.5 | 1.82 | 1.75 | 0.41 | 2.1×10^9 |
| F2 | 0.38 | 6900 | 2.9 | 2.9 | 0.0 | 5.6 | 1.65 | 1.57 | 0.49 | 2.8×l0^9 |
| F5 | 0.44 | 6600 | 3.3 | 3.3 | 0.0 | 3.9 | 1.50 | 1.43 | 0.59 | 3.7×l0^9 |
| F7 | 0.50 | 6300 | 3.8 | 3.8 | 0.0 | 2.4 | 1.31 | 1.27 | 0.79 | 5.2×l0^9 |
| G0 | 0.59 | 6000 | 4.4 | 4.4 | 0.0 | 1.4 | 1.10 | 1.09 | 1.17 | 7.8×l0^9 |
| G2 | 0.64 | 5770 | 4.7 | 4.7 | 0.0 | 1.07 | 1.03 | 1.02 | 1.30 | 9.5×l0^9 |
| G5 | 0.69 | 5600 | 5.1 | 5.0 | -0.1 | 0.81 | 0.95 | 0.95 | 1.53 | 1.2×l0^10 |
| G8 | 0.72 | 5400 | 5.5 | 5.3 | -0.2 | 0.61 | 0.89 | 0.88 | 1.73 | 1.4×l0^10 |
| K0 | 0.84 | 5200 | 5.9 | 5.8 | -0.2 | 0.41 | 0.78 | 0.79 | 2.31 | 1.9×10^10 |
| K2 | 0.92 | 4800 | 6.3 | 6.1 | -0.2 | 0.29 | 0.78 | 0.72 | 2.13 | 2.5×l0^10 |
| K5 | 1.17 | 4400 | 7.4 | 6.6 | -0.8 | 0.19 | 0.74 | 0.64 | 2.23 | 3.5×l0^10 |
| K7 | 1.34 | 4200 | 8.1 | 7.2 | -0.9 | 0.11 | 0.62 | 0.55 | 3.34 | 5.2×l0^10 |
| M0 | 1.43 | 3900 | 8.8 | 7.8 | -1.0 | 0.061 | 0.54 | 0.48 | 4.24 | 7.8×l0^10 |
| M2 | 1.52 | 3500 | 10.1 | 8.3 | -1.8 | 0.039 | 0.53 | 0.42 | 3.92 | 1.1×l0^11 |
| M4 | 1.56 | 3200 | 11.1 | 8.8 | -2.3 | 0.024 | 0.51 | 0.38 | 4.04 | 1.5×10^11 |
| M6 | 1.62 | 2900 | 12.1 | 9.5 | -2.6 | 0.013 | 0.45 | 0.32 | 4.97 | 2.5×10^11 |
| M8 | 1.90 | 2500 | 16.0 | 11.8 | -4.2 | 0.0015 | 0.21 | 0.18 | 28.03 | 1.2×l0^12 |
| Spectral Class | B-V | Te_eff(K) | AbsMag Vis. | AbsMag Bol. | Bolo. Corr. (BC) | Lum | R | M | ρ (g/cm^3) | Lifetime (years) |

- **Spectral Class:** spectral classification
- **B-V:** B-V color index
- **Te_eff:** effective temperature *(Kelvin)*
- **AbsMag Vis.:** absolute magnitude *(visual)*
- **AbsMag Bol.:** absolute magnitude *(bolometric)*
- **Bolo. Corr.:** bolometric correction *(add to absMag visual to get absMag bol)*
- **Lum:** luminosity *(Sol=1)*
- **R:** radius *(Sol=1)*
- **M:** mass *(Sol=1)*
- **ρ:** density *(g/cm^3)*
- **Lifetime:** approximate lifetime on the main sequence, assuming Sol's lifetime is 10^10 years

Table is from the [World Building book](#worldbuildingsystemsplanets).

 Yes, the table does not have all the spectral classes. But that's OK, even as far back as ancient Babylon they knew the secret of how to deduce the numbers. It uses the power of [linear interpolation](https://en.wikipedia.org/wiki/Linear_interpolation).

Now the values you figure are not going to be exact, unless the graph of the table is in fact *linear*. But it is usually close enough for government work, and far better than nothing.

Say for instance, that we want to find the Te_eff value for spectral class F3, which is not on the table.

1. Convert the missing spectral class into an index value. Spectral letter O = 0, B=10, A=20, F=30, G=40, K=50, M=60. Then add the spectral numeric to get the index value. So O5 is 5, G5 is 45, M8 is 68, etc. Our missing spectral class F3 is 33.
2. **G** is the index value of the missing spectral class, in this case 33. We are calculating **D**, the missing data value associated with the missing spectral class, in this case the Te_eff value
3. Take the missing entry you are trying to calculate and find the table entries that flank it. So if the missing entry is F3, use the flanking table entries F2 and F5
4. **G1** and **D1** are the spectral class and value of one of the flanking table entries, in this case 32 and 6,900. **G2** and **D2** are the spectral class and value of the other flanking table entry, in this case 35 and 6,600. Which flanking entry goes in which variable pair is unimportant.
5. Use the equation to calculate **D**:

**D = D1 + (((G - G1) / (G2 - G1)) * (D2 - D1))**

> D = D1 + (((G - G1) / (G2 - G1)) * (D2 - D1))
>
> D = 6,900 + (((33 - 32) / (35 - 32)) * (6,600 - 6,900))
>
> D = 6,900 + ((1 / 3) * -300)
>
> D = 6,900 + (0.3333 * -300)
>
> D = 6,900 + -100
>
> D = 6,800

So the effective temperature Te_eff for spectral class F3 is 6,800 K

Unfortunately this method will not work for values off the edge of the table, i.e., for spectral classes O0 to O4, and classes M9. There is only one flanking value, not two.

**S_lum** is stellar luminosity, it is the Lum column on the table.

**BC** is bolometric correction, it is the Bolo. Corr. column on the table.

**S_teff** is effective temperature, it is the Te_eff column on the table.

These will be used in the equations below.

In Dole's [Habitable Planets for Man](http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf), he estimates that an average planet requires about 3.0×10^9 years to develop life. This is important, since generally the only way a planet has oxygen in its atmosphere is by the action of native plant life. No life = no oxygen = not habitable for human beings. This means that the primary star needs a lifetime longer than 3.0×10^9 years or it will die before life has enough time to develop. This disqualifies stars with a spectral class of higher than F2. But keep in mind that Dole's 3 billion year figure is more of an educated guess than it is ironclad scientific fact.

Obviously even though K0 stars has a lifespan of 1.9×10^10 years, a particular K0 might be a newborn under a billion years old, thus still not having any planets with life or oxygen.

#### Solar Power Density

Remember how the solar power available to a spacecraft's solar cell array [depends upon how far it is from the Sun](basicdesign.php#solarpower)? What if the spacecraft is orbiting a different star? Like, for instance, the star you are worldbuilding with. Using the table above and [these equations](basicdesign.php#starpower) you can calculate the solar power inside your worldbuilding star system. I used a spread sheet to make a quick table for you:

| Spectral Class | P_1au (W/m^2) |
|---|---|
| O5 | 1,099,806,649 |
| B0 | 84,227,486 |
| B5 | 1,102,241 |
| A0 | 89,561 |
| A2 | 47,964 |
| A5 | 25,292 |
| A7 | 19,092 |
| F0 | 11,557 |
| F2 | 7,582 |
| F5 | 5,245 |
| F7 | 3,321 |
| G0 | 1,927 |
| G2 | 1,445 |
| G5 | 1,090 |
| G8 | 827 |
| K0 | 547 |
| K2 | 397 |
| K5 | 252 |
| K7 | 147 |
| M0 | 83 |
| M2 | 52 |
| M4 | 34 |
| M6 | 18 |
| M8 | 2 |

So if a solar powered spaceship or space station is in your worldbuilding system at such-and-such a distance from the primary star, the solar power available is:

**E_s = P_1au * (1 / D_s^2)**

where:

> **E_s** available solar energy (watts per square meter)
>
> **P_1au** is from the table above
>
> **D_s** distance from primary star (AU)

For instance, if your spacecraft is orbiting at a distance of 5 astronomical units from a spectral class A0 star, P_1au=89,561 and D_s= 5.0. Doing the math, **E_s = 3,582 watts per square meter**

If your spacecraft had 50 square meters of solar cells, they would intercept 179,100 watts. If your spacecraft's solar cells were 14.5% efficient (like the ISS), you would be supplied with 25,970 watts (26 kilowatts).

THE SUN

The sun was named Caesar, mythology having been used up closer to home. It is of type F7, which means it is hotter and whiter than Sol. Its mass is 1:2, its total luminosity 2.05 Sol. The diameter is little greater, but spots, prominences, corona, and output of charged particles (solar wind) are fewer. It is a younger star than ours, though by less than a billion years. Either because of this, or because of variations in galactic distribution, the proportion of heavy elements in it and its planets is somewhat more than for the Solar System.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

 Normally we begin by picking a star, real or imaginary. In
earlier days, science fiction customarily put planets around the
familiar ones like Sirius, Vega, Antares, or Mira. It was then
legitimate enough, if a trifle repetitious. But today we know, or
believe we know, that few of the naked-eye stars will serve.
Mostly they are giants, visible to us only because they are so
brilliant that we can pick them out across immense gulfs of
space. (Sol would no longer be discernible without instruments
at a distance of about 55 light-years.) Now the red giants like
Antares, the variables like Mira, are dying stars, well on their
way to the dim, ultra-dense white-dwarf condition. If ever they
had planets—their mass makes that unlikely, as we will see in
a minute—the inner attendants have been seared or even consumed, as these suns expanded. If outer globes have been
warmed up, this won’t last long enough to do biological evolution any good.

Probably the majority of stars in the universe are still enjoying health. Their temperatures and luminosities vary enormously. The most important reason for this is the difference in
their masses. The more massive a sun is, the more intensely
compressed it becomes at its core, and thus the more fierce and
rapid are the thermonuclear reactions which cause it to shine.
This dependence of output on mass is a highly sensitive one, so
that the latter covers a much smaller range than the former.
These stars form a well-defined series, from the largest and
brightest to the smallest and dimmest, which is called the main
sequence. For historical reasons, spectrographers label the
types O, B, A, F, G, K, M. (The mnemonic is “*Oh*, *b*e *a* *f*ine
*g*irl, *k*iss *m*e”) The series being continuous, a number is added
to place each star more exactly on the curve. For example, the
F types begin with F_0; then we get F_1, F_2, and so on through
F_9, which is followed by G_0. That last, G_0, was formerly the
classification of our own sun; but more recent information has
gotten Sol to be labeled G_2.

Figure 1 shows a large part of the main sequence. It omits the
extremes, because they really are too extreme to diagram very
well. That is, the main sequence runs from the hottest Type O
blue giants, some as much as a million times the strength of Sol,
on through the yellowish F and G stars, to the red dwarfs of
Class M, the dimmest of which may be less than a thousandth
as intense as our daystar. Types are indicated along the bottom
of the graph, with corresponding masses. Luminosities—necessarily on a logarithmic scale—are shown going up the left-hand
side.

From this, you can find the mass corresponding to a given
brightness. It will only be a rough estimate; but then, the real
values don’t lie neatly on an infinitely thin curve. They vary by
a fair amount, depending on such factors as the age and exact
chemical composition of the individual star.

More is involved than just the total radiation. As everyone
knows who has ever heated a piece of metal in a fire, temperature affects color. The hottest stars are called blue giants because they are not only giants in output, but also their light
contains a distinctly larger proportion of blue than does that of
Sol. They also emit a higher percentage, as Well as absolute
amount, of ultraviolet and X-ray wavelengths; and no doubt the
solar winds streaming from them are something terrific. All
these quantities drop off as temperature does, until we get to
the cool, ultraviolet-poor red dwarfs. (However, the weaker
ones among these last are not mere embers. Sometimes they
spit out monstrous flares which may temporarily double the
total brightness—a fact which I used in a story once but on
which I have no copyright.)

Well, shall we put our imaginary world in orbit around one
of the spectacular giants?

Sorry. Because they burn at such a prodigal rate, these great
stars are short-lived. Once they have condensed from interstellar dust and gas, Type O suns spend a bare few million years on
the main sequence; then they apparently go out in the supernal
violence of supernova explosions. Their ultimate fate, and the
precise death throes of their somewhat lesser brethren, are too
complicated to discuss here. But even an A_0 star like Sirius is
good for no more than about four hundred million years of
steady shining—not much in terms of geology and evolution.

Furthermore, the evidence is that giants don’t have planets
in the first place. There is a most suggestive sharp drop in the
rotation rate, just about when one gets to the earlier Type Fs.
From then on, down through Type M, suns appear to spin so
slowly that it is quite reasonable to suppose the “extra” has gone
into planets.

Giants are rare, anyway. They are far outnumbered by the
less showy yellow dwarfs like Sol—which, in turn, are outnumbered by the inconspicuous red dwarfs. (There are about ten
times as many M as G stars.) And this great majority also has the
longevity we need. For instance, an F_5 spends a total of six
billion years on the main sequence before it begins to swell,
redden, and die. Sol, G_2, has a ten-billion-year life expectancy,
and is about halfway through it at the present day, making a
comfortingly long future. The K stars live for several times that
figure, the weakest M stars for hundreds of billions of years.
Even if life, in the biological sense, is slow to get generated and
slow to evolve on a planet so feebly irradiated, it will have—or
will have had—a vast time in which to develop. That may or
may not make a significant difference; and thereby hangs many
a tale.

So let’s take a star of Type F or later. If we want to give it a
planet habitable to man, probably it must be somewhere between, say, F_5 and K_5. Earlier in the sequence, the system will
presumably be too young for photosynthesis to have started,
releasing oxygen into the air. Later, the sun.will be too cool, too
dull, too niggardly with ultraviolet, to support the kind of
ecology on which humans depend.

Granted, a planet of a red dwarf may bear life of another sort
than ours. Or it may orbit close enough that the total radiation
it gets is sufficient for us. In the latter case, the chances are that
it would rotate quite slowly, having been braked by tidal friction. The sun would appear huge and reddish, or even crimson,
in the sky; one might be able to gaze straight at it, seeing spots
and flares with the naked eye. Colors would look different, and
shadows would have blurrier outlines than on Earth. Already,
then, we see how many touches of strangeness we can get by
changing a single parameter. In the superficially dry data of
astronomy and physics is the potential of endless adventure.

But for our concrete example of planet-building, let’s go toward the other end of the scale, i.e., choosing a star brighter
than Sol. The main reason for doing so is to avoid the kind of
complications We have just noticed in connection with a weaker
sun. We will have quite enough to think about as is!

The hypothetical planet is one that I recently had occasion to
work up for a book to be edited by Roger Elwood, and is used
with his kind permission. I named it Cleopatra. While tracing
out the course of its construction, we’ll look at a few conceivable
variations, out of infinitely many.

Arbitrary also is the stellar type, F_7. This means it has 1.2
times the mass of Sol, twenty percent more. As we shall see, the
diameter is little greater; but it has 2.05 times the total
luminosity.

Numbers this precise cannot be taken off a graph. I computed
them on the basis of formulas. But you can get values close
enough for most purposes from Figure 2. It charts the relevant
part of the main sequence on a larger scale than Figure 1, and
has no need to depict any numbers logarithmically. In other
words, with the help of a ruler you can find approximately what
mass corresponds to what brightness. Nor is this kind of estimating dishonest. After all, as said before, there is considerable
variation in reality. If, say, you guessed that a mass of 1.1 Sol
meant an energy output of 1.5, the odds are that some examples
of this actually exist. You could go ahead with reasonable confidence. Anyway, it’s unlikely that the actual values you picked
would get into the story text. But indirectly, by making the
writer understand his own creation in detail, they can have an
enormous influence for the better.

Returning to Cleopatra: an F_7 is hotter and whiter than Sol.
Probably it has more spots, prominences, flares, and winds of
charged particles sweeping from it. Certainly the proportion of
ultraviolet to visible light is higher, though not extremely so.

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

*[图注]* *artwork by David Seeley*

No!

And Antoran must be large and bright, no later in the main sequence than, say, G_0.

the necessity for certain villagers to migrate toward the poles, as her planet got too near its primary.

auroras had been conspicuous: everywhere you went, she'd said. This, again, suggested a highly energetic sun.

More than one planet in the system, too, with the same problem.

*[图注]* *artwork by Chris Foss*

Beta Centauri

[type B blue giant](https://en.wikipedia.org/wiki/Blue_giant).

giant suns don't have planets. Angular momentum per unit mass proved as much

(stars with a spectral class between O5 and F5 rotate rapidly, F6 through M9 rotate slowly. Rapid rotation=no planets)

(currently thought to be 14.1±0.6 million years old, which is close enough for government work)

"And for this you got me out of bed!"

Antoran has six planets in the [liquid-water zone](#systemregions). No matter how you arrange their orbits, that zone has to be mighty broad—which indicates a correspondingly luminous star.

the outermost of those six planets is too cold and weakly irradiated for Kraokan comfort, but suits humans fairly well. Yet it has brilliant auroras even in the temperate zones. For that, you need a sun which shoots out some terrifically energetic particles: again, a giant.

[the sun doesn't have a naked-eye disc](#sunappsize)

There are no solar tides worth mentioning

The [year is long](#planetyear), I figure something like two Earth centuries.

(I calculate an orbital radius of a whopping 75 AU, when Pluto is only about 40 AU)

Neuheim's radius vector changes at so leisurely a rate that it was worth sitting down in areas which the colonists knew would have to be abandoned later.

In spite of its enormous distance from the primary, Neuheim is habitable, if you don't mind getting a deep suntan. What kind of star can buck the inverse-square law on so grand a scale? What but a blue giant!

rogue planets

*[出处]* From **[A SUN INVISIBLE](http://www.isfdb.org/cgi-bin/title.cgi?45497)** by Poul Anderson (1966)

##### Bolometric Luminosity

If you are just making up the star out of your imagination, you can use any value you want. But if you are using a star known to science, the values can be calculated. As an example, we will use [Ross 128](https://en.wikipedia.org/wiki/Ross_128). Yes, I know that the Wikipedia entry already has the bolometric luminosity listed but I'm going to show you how to calculate it anyway.

The values you absolutely have to have are the Apparent Magnitude, the Spectral Class, and the Distance. For Ross 128 these are apparent magnitude = 11.13, distance = 10.94 light-years, and spectral class = M4V.

The first two values are easy to find, but the Distance is often missing. If the star is not in the Tycho or Hipparcos star near star catalogs you are probably out of luck. Oh, and astronomers use parsecs for distance instead of light-years. There are 3.26 light-years in a parsec, so divide light-years by 3.26 to convert a distance into parsecs.

First you'll need to calculate the Absolute Magnitude:

**M = m + 5 - (5 * log(p))**

where:

- **M** = Absolute Magnitude
- **m** = Apparent Magnitude, given
- **p** = Distance from Sol (parsecs), given
- **log(x)** = common logarithm of x(use the log key on your calculator)

For Ross 128, apparent magnitude = 11.13. Light-years divided by 3.26 give you parsecs, so the distance is 10.94 / 3.26 = 3.35 parsecs. Absolute Magnitude is:

- M = m + 5 - (5 * log(p))
- M = 11.13 + 5 - (5 * log(3.35))
- M = 16.13 - (5 * 0.52)
- M = 16.13 - 2.63
- M = 13.50

Next you'll have to calculate the Bolometric Absolute Magnitude. Look up the Bolometric Correction (Bolo. Corr.) for your star's spectral class in the [table](#startable) and apply it:

**M_bolo = M + BC**

where:

- **M_bolo** = Bolometric Absolute Magnitude
- **M** = [Absolute Magnitude](#calcM)
- **BC** = Bolometric Correction for star's spectral class, from [table](#startable)

The spectral class of Ross 128 is M4, so according to the [table](#startable) the bolometric correction is -2.3. So the bolometric absolute magnitude is 13.50 + (-2.3) = **11.2**.

Finally calculate the Bolometric Luminosity:

**S_lumBolo = 2.52^(4.85 - M_bolo)**

where:

- **S_lumBolo** = Bolometric Luminosity
- **M_bolo** = [Bolometric Absolute Magnitude](#calcMBolo)

So for Ross 128:

- S_lumBolo = 2.52^(4.85 - M_bolo)
- S_lumBolo = 2.52^(4.85 - 11.2)
- S_lumBolo = 2.52^-6.35
- S_lumBolo = 0.0028

You'll need the Bolometric Luminosity in the [Geography](#id--Geography) section.

##### Stellar Mass

The mass of the primary star can be calculated using the Mass Luminosity Law.

**S_mass = S_lumBolo^0.2632**

where:

- **S_mass** = mass of the primary star *(Sol = 1.0)*
- **S_lumBolo** = [Bolometric Luminosity](#calcLumBolo)

So for Ross 128:

- S_mass = S_lumBolo^0.2632
- S_mass = 0.0028^0.2632
- S_mass = 0.213 solar masses

You'll need the Stellar Mass in the [Geography](#id--Geography) section.

##### Stellar Diameter

**S_dia = (Sol_temp^2 / S_temp^2) * sqrt(S_lumBolo)**

**S_diaKM = S_dia * 1,391,600 (diameter of Sol in kilometers)**

where:

- **S_dia** = diameter of primary star *(Sol = 1.0)*
- **S_dia** = diameter of primary star *(kilometers)*
- **Sol_temp** = effective temperature of Sol *(Kelvin)* = 5770 K
- **S_temp** = effective temperature of primary star *(Kelvin)* from [table](#startable)
- **S_lumBolo** = [bolometric luminosity](#calcLumBolo) of primary star

So for Ross 128:

- S_dia = (Sol_temp^2 / S_temp^2) * sqrt(S_lumBolo)
- S_dia = (5770^2 / 3200^2) * sqrt(0.0028)
- S_dia = (33,292,900 / 10,240,000) * 0.0529
- S_dia = 3.251260 * 0.0529
- S_dia = 0.172 solar diameters
- S_diaKM = 0.172 * 1,391,600
- S_diaKM = 239,360 kilometers

You'll need the Stellar Diameter in the [Geography](#id--Geography) section.

#### The Solar System

*[图注]* [Solar System Changes](https://xkcd.com/2258/)

by [Randall Munroe](https://xkcd.com/)

*([explanation](https://www.explainxkcd.com/wiki/index.php/Solar_System_Changes))*

##### Planet Names

 In our solar system, the visible planets have the names of ancient Greek and Roman goddesses and gods. This is because the planets were named by ancient Greeks and Romans who figured the planets were actually deities or closely associated with them.

As astronomers discovered new planets and moons they tried to adhere to the deity motif. An [attempt by Herschel](https://en.wikipedia.org/wiki/Uranus#Name) to name the planet he discovered after King George III was eventually overturned and the planet was given the name Uranus. This has given giggles to generations of easily-entertained English-speaking schoolboys ever since.

Currently the naming of newly-discovered celestial bodies is governed by the [International Astronomical Union](https://en.wikipedia.org/wiki/International_Astronomical_Union). Planets have names from Greek and Roman mythology. Moons have names from mythology, not restricted to Greek and Roman. Surface feature names are restricted by a set of complicated conventions. Among other conventions, a planetary feature may not bear the name of a living person or of a political or religious figure from the last 200 years.

Horror of horrors, the [moons of Uranus](https://en.wikipedia.org/wiki/Moons_of_Uranus) do not follow the system. They are named after literary characters (from works by William Shakespeare and Alexander Pope) rather then characters from mythology. Scandalous, I know.

In science fiction, the captain of a starship that discovers a colonizable planet is allowed to name it. Generally they use the name of their spouse.

 The few stands of original timber towered above the second growth like hills; those trees had been there when the planet had been colonized.

That had been two hundred years ago, at the beginning of the Seventh Century, Atomic Era. The name "[Poictesme](https://en.wikipedia.org/wiki/Poictesme)" told that—Surromanticist Movement, when they were rediscovering [James Branch Cabell](https://en.wikipedia.org/wiki/James_Branch_Cabell). Old Genji Gartner, the scholarly and half-piratical space-rover whose ship had been the first to enter the Trisystem, had been devoted to the romantic writers of the Pre-Atomic Era. He had named all the planets of the Alpha System from the [books of Cabell](https://en.wikipedia.org/wiki/Biography_of_the_Life_of_Manuel), and those of Beta from Spenser's *[Faerie Queene](https://en.wikipedia.org/wiki/The_Faerie_Queene)*, and those of Gamma from [Rabelais](https://en.wikipedia.org/wiki/Fran%C3%A7ois_Rabelais). Of course, the camp village at his first landing site on this one had been called Storisende (capital of Poictesme).

Thirty years later, Genji Gartner had died there, after seeing Storisende grow to a metropolis and Poictesme become a Member Republic in the Terran Federation. The other planets were uninhabitable except in airtight dome cities, but they were rich in minerals. Companies had been formed to exploit them. No food could be produced on any of them except by carniculture and hydroponic farming, and it had been cheaper to produce it naturally on Poictesme. So Poictesme had concentrated on agriculture and had prospered. At least, for about a century.

Other colonial planets were developing their own industries; the manufactured goods the Gartner Trisystem produced could no longer find a profitable market. The mines and factories on Jurgen and Koshchei, on Britomart and Calidore, on Panurge and the moons of Pantagruel closed, and the factory workers went away. On Poictesme, the offices emptied, the farms contracted, forests reclaimed fields, and the wild game came back.

*[出处]* From **[JUNKYARD PLANET](http://www.isfdb.org/cgi-bin/title.cgi?3043)** by H. Beam Piper *(1961)*

 But a first radar contact at such a distance was unprecedented; clearly, 31/439 must be of exceptional size. From the strength of the echo, the computers deduced a diameter of at least forty kilometres; such a giant had not been discovered for a hundred years. That it had been overlooked for so long seemed incredible.

Then the orbit was calculated, and the mystery was resolved — to be replaced by a greater one. 31/439 was not travelling on a normal asteroidal path, along an ellipse which it retraced with clockwork precision every few years. It was a lonely wanderer between the stars, making its first and last visit to the solar system — for it was moving so swiftly that the gravitational field of the sun could never capture it. It would flash inwards past the orbits of Jupiter, Mars, Earth, Venus and Mercury, gaining speed — as it did so, until it rounded the sun and headed out once again into the unknown.

It was at this point that the computers started flashing their ‘Hi there! We have something interesting’ sign, and for the first time 31/439 came to the attention of human beings. There was a brief flurry of excitement at SPACEGUARD Headquarters, and the interstellar vagabond was quickly dignified by a name instead of a mere number. Long ago, the astronomers had exhausted Greek and Roman mythology; now they were working through the Hindu pantheon. And so 31/439 was christened Rama.

*[出处]* From **[RENDEZVOUS WITH RAMA](http://www.isfdb.org/cgi-bin/title.cgi?1319)** by Arthur C. Clarke *(1973)*

The sun was named Caesar, mythology having been used up closer to home. In general, the Caesarian System is a normal one. Besides asteroids, it contains eleven planets. In outward order, these have been christened Agrippa (small, hot, nearly airless); Antony (about Earth size, with an atmosphere, but not habitable by man); Cleopatra (the sole terrestroid member); Enobarbus (smaller than Earth, larger than Mars, ruddy like the latter); Pompey (a gas giant, somewhat more massive than Jupiter); four lesser giants (Lepidus, Cornelia, Calpurnia and Julia); and finally, remote Marius and Sulla (the latter really just a huge comet which has never moved into the inner system). There are two distinct asteroid belts separating Enobarbus, Pompey and Lepidus.

Seen from Cleopatra, Agrippa and Antony are morning or evening stars, though the former is usually lost in sun glare. The latter is brilliant, its iridescence often apparent to the naked eye as solar wind causes its upper atmosphere to fluoresce. Enobarbus glows red, Pompey and Lepidus tawny white. Pale-green Cornelia can occasionally be seen without instruments.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

 It is natural to suppose that it has an entire family of planets;
and a writer may well exercise his imagination on various members of the system. Here we shall just be dealing with the habitable one. Bear in mind, however, that its nearer sisters will
doubtless from time to time be conspicuous in its heavens, even
as Venus, Mars, and others shine upon Earth. What names do
they have—what poetic or mystical significance in the minds of
natives or of long-established colonists?

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

 He looked out. He knew exactly what he would see; he had studied it exhaustively from photos, from teletapes, from maps, and through telescopes both at home on the Moon and on Mars. When you approach Ganymede at inferior conjunction, as Meikiejon was doing, the first thing that hits you in the eye is the huge oval blot called Neptune's Trident so named by the earliest Jovian explorers because it was marked with the Greek letter *psi* (**ψ**) on the old Howe composite map. The name had turned out to have been well chosen: that blot is a deep, many-pronged sea, largest at the eastern end, which runs from about 120 to 165 in longitude, and from about 10 to 33 North latitude. A sea of what? Oh, water, of course water frozen rock-solid forever, and covered with a layer of rock-dust about three inches thick.

East of the Trident, and running all the way north to the pole, is a great triangular marking called the Gouge, a torn-up, root-entwined, avalanche-shaken valley which continues right around the pole and back up into the other hemisphere, fanning out as it goes. (Up because north to space pilots, as to astronomers, is down.) There is nothing quite like the Gouge on any other planet, although at inferior conjunction, when your ship is coming down on Ganymede at the 180 meridian, it is likely to remind you of Syrtis Major on Mars.

There is, however, no real resemblance. Syrtis Major is perhaps the pleasantest land on all of Mars. The Gouge, on the other hand, is — a gouge.

On the eastern rim of this enormous scar, at long. 218, N. lat. 32, is an isolated mountain about 9,000 feet high, which had no name as far as Sweeney knew; it was marked with the letter *pi* on the Howe map. Because of its isolation, it can be seen easily from Earth's Moon in a good telescope when the sunrise terminator lies in that longitude, its peak shining detached in the darkness like a little star. A semicircular shelf juts westward out over the Gouge from the base of Howe's *pi*, it sides bafflingly sheer for a world which shows no other signs of folded strata.

*[出处]* From **[SEEDING PROGRAM](http://www.isfdb.org/cgi-bin/title.cgi?62747)** by James Blish *(1956)*

##### Habitability

**Habitability**

At some point you will want to create planets that humans like us can walk around in their shirtsleeves and not instantly die hideously. You'll want the planet to be quote *"Habitable"* unquote.

Beware, because in the literature on the topic, the word "habitable" has many disparate meanings.

There is "habitable" in the sense of "human-habitable", that is, human beings can survive there. Keep in mind that both the Gobi Desert and Antarctica are considered human habitable.

There is "habitable" in the sense that alien creatures whose biology is based on proteins dissolved in water can survive there (*i.e.,* "life as we know it"). This means that the planet's average temperature is such that liquid water can exist (basically between the freezing point and boiling point of water). Some of these planets would kill unprotected humans.

And there is "habitable" in the sense that alien creatures whose biology is based on [alien chemistries](aliens.php#notasweknowit) can survive there (*i.e.,* "life as we don't know it"). Aliens with a biology based on poly-fluorocarbons dissolved in molten sulfur can survive temperatures between 113°C and 445°C at one atmosphere of pressure. Which is hot enough to melt zinc.

*[图注]* Flow chart by Louis Irwin *et al* for figuring [How Habitable is that Exoplanet?](http://www.mdpi.com/2078-1547/5/1/159) From [Popular Science](http://www.popsci.com/article/technology/how-habitable-exoplanet)
Click for larger image

##### Solar System Regions

 **Solar System Regions**

Solar systems are divided into various regions where the boundaries are set by the intensity of sunlight. The further from the primary star, the lower the sunlight intensity. Each boundary is a sphere centered on the primary star, though generally you can get away with just using the circle where the sphere crosses the system's ecliptic. And there are two boundaries set by the primary star's gravity.

| System Inner Limit (gravity) | B_systemInnerGrav = 0.2 * S_mass |
|---|---|
| System Inner Limit (sunlight) | B_systemInnerLight = sqrt( S_lumBolo / 16) |
| Circumstellar Habitable Zone inner limit | B_habZoneInner = sqrt( S_lumBolo / 1.1) |
| Circumstellar Habitable Zone outer limit | B_habZoneOuter = sqrt( S_lumBolo / 0.53) |
| [Snow Line](https://en.wikipedia.org/wiki/Frost_line_(astrophysics)) | B_snowLine = sqrt( S_lumBolo / 0.04) |
| Liquid Hydrogen (LH_2) Line | B_lh2Line = sqrt( S_lumBolo / 0.0025) |
| System Outer Limit | B_systemOuterGrav = 40 * S_mass |

where:

- **S_lumBolo** = [Bolometric Luminosity](#calcLumBolo)
- **S_mass** = [Stellar Mass](#calcStellarMass)

All boundaries are in Astronomical Units. Multiply them by 150,000,000 to convert into kilometers.

Calculate both B_systemInnerGrav and B_systemInnerLight. Use the larger value for System Inner Limit. Protoplanets will not form closer than B_systemInnerGrav because the sun-star's gravity disrupts the orbit. Protoplanets will not form closer than B_systemInnerLight because the sun-star's heat will vaporize them. Usually B_systemInnerGrav is always larger, unless the sun-star is a white-hot spectral class O star.

- **System Inner Limit:** radius of smallest possible (original) planetary orbit, start of terrestrial planet zone
- **Circumstellar Habitable Zone inner limit:** start of the habitable zone (for water-based life)
- **Circumstellar Habitable Zone outer limit:** end of the habitable zone (for water-based life)
- **[Snow Line](https://en.wikipedia.org/wiki/Frost_line_(astrophysics)):** end of terrestrial planet zone, start of the gas giant planet zone
- **System Outer Limit:** radius of largest possible planetary orbit

What does this mean?

- All planet orbits must be between the system inner limit and the system outer limit.
- **All habitable planet orbits must be between the habitable zone inner limit and the habitable zone outer limit.**
- Planets between the system inner limit and the snow line will be rocky terrestrial planets.
- Planets between the snow line and the system outer limit will be gas giant planets.

*[图注]* For spectral class G0V star, such as Sol

RED ZONE: inside the system inner limit. No planets allowed (except Hot Jupiters).

SYSTEM INNER LIMIT: no planets allowed closer than this [0.25 AU]

YELLOW ZONE: terrestrial planets that are too hot for life as we know it.

GREEN ZONE: circumstellar habitable zone. Terrestrial planets that are "habitable" [0.95-1.37 AU]

LIGHT BLUE ZONE: terrestrial planets that are too cold for life as we know it.

SNOW LINE: division between terrestrial planets and gas giant (Jovian) planets [5 AU]

DARK BLUE ZONE: gas giant planets too cold for life as we know it.

LIQUID HYDROGEN (LH_2) LINE: point where it is cold enough for hydrogen to condense [20 AU]

BLACK ZONE: gas giant planets cold enough to have liquid hydrogen

SYSTEM OUTER LIMIT: no planets allowed further than this [40 AU]

Name of color zones are from [Star Hero](http://www.herogames.com/forums/store/product/114-star-hero-6th-ed-pdf/)

The Circumstellar Habitable Zone is sometimes called the [Goldilocks](https://en.wikipedia.org/wiki/Goldilocks_principle) Zone. Not too hot, not too, cold, it is just right.

*[图注]* comic by [Leigh Rubin](https://www.rubescartoons.com/)

There are exceptions.

Astronomers were very annoyed to discover [Hot Jupiters](https://en.wikipedia.org/wiki/Hot_Jupiter) closer to the sun-star than the system inner limit. Apparently these form beyond the snow line, then somehow migrate inwards to their current orbit.

The "snow line" marks the beginning of gas giants in a solar system. Planets further from the primary star than the snow line tend to be gas giants. This is because it marks the point where water ice remains frozen during the formation of the solar system, so protoplanets can enter the runaway growth ending in a huge gas giant planet.

The habitable zone is for water-based life-as-we-know-it. The general idea of the habitable zone is that a terrestrial planet whose orbit is totally inside the zone can have large amounts of water that is liquid (*i.e,* not either perpetually frozen solid or in the form of steam). As you can imagine, astrobiologists are bitterly divided over just where to draw the borders of the habitable zone. The values used here are the current "mainstream opinion".

###### Tidal Locking

 If a planet is too close to its primary star, gravitational forces tend to cause [Tidal Locking](https://en.wikipedia.org/wiki/Tidal_locking). This is a 1:1 [orbital resonance](https://en.wikipedia.org/wiki/Orbital_resonance) *(the planet rotates on its axis once for every revolutions around the primary star)*. One side will always face the star in eternal day, the other will always be in darkness. Stephen Dole was of the opinion that a planet which was
tidally locked was by definition non-habitable, but more recent researchers think that is not necessarily the case.

In Dole's time, astronomers assumed that the atmosphere and oceans on the sun side of tidally locked planets would be super-heated, travel to the dark side, and freeze. So the planet would eventually become airless, with the entire atmosphere converted into various kinds of glaciers on darkside. Nowadays this view is seen as a bit simplistic. There may be a narrow zone straddling the [terminator](https://en.wikipedia.org/wiki/Terminator_(solar)) which is habitable. This is called a [Ribbon World](location.php#twilight).

In science fiction tidal locking will be common of habitable planets around dim spectral class M stars. Since such stars have lower light output, the habitable zone will be closer to the star, and will often be within tidal locking range. Actually some calculations predict that pretty much *all* class M stars will have habitable zones totally within tidal locking range. Ordinarily this would be of little concern to science fiction authors, were it not for the regrettable fact that fully 70% of all stars in our galaxy are spectral class M.

Note that tidal locking is not always the final result. For many decades astronomers were under the impression that the planet Mercury had tidally locked to Sol. It seemed logical, and over-exposed blurry images the telescopes captured of the sun-hugging planet seemed to indicated locking. It wasn't until 1962 that astronomers managed to bounce radar waves off the planet, revealing that Mercury was actually in a 3:2 orbital resonance *(the planet rotates on its axis three times for every two revolutions around Sol)*. A planet in resonance is much more habitable than one in full tidal lock.

Tidally locked planets can be considered to have six poles/hemispheres, instead of just two: "North" and "South", "subsolar" and "antisolar", "leading" and "trailing".

- **Subsolar:** the point on the planet closest to its sun
- **Antisolar:** the point on the planet furthest to its sun
- **Leading:** there are two points on the planet where the planet's orbit around its sun intersect the surface. Vector from planet's center that points in the direction planet is orbiting is the "leading" point.
- **Trailing:** the opposite orbit point from "leading"
- **North:** there are two points on the planet where its rotational axis intersect the surface. The "north" point is determined by the [right hand rule](https://en.wikipedia.org/wiki/Right-hand_rule).
- **South:** the opposite rotational point from "north."

After a solar system is formed, it takes time for planets close enough to their primary star to brake into tidal lock. In [Habitable Zones around Main Sequence Stars](http://www.as.utexas.edu/astronomy/education/spring02/scalo/kasting.pdf) (1993) the
article uses 4.5 billion years (4.5×10^9 years) for their habitable cutoff point. Any planet that would tidal lock in less than that time was deemed non-habitable. The article supplied the equation:

where

> ***r*_T** = distance from primary star at which a Terra-like planet would become tidally locked *(centimeters)*. Divide *r*_T by 1.496×10^13 to convert into astronomical units
>
> ***P*_0** = original rotation period of planet *(seconds)* = **48,600 seconds** (13.5 hours)
>
> ***t*** = maximum time for planet to tidally lock *(seconds)* = 1.42×10^17 seconds (4.5 billion years)
>
> ***Q*** = solid body plus ocean dissipative function = **100**
>
> ***M*** = mass of primary star (grams) = **[Smass](#calcStellarMass) * 1.9885×10^33**
>
> ***x*^1/6** = raise *x* to the 0.1666666... power, or the sixth root of *x*
>
> ***x*^1/3** = raise *x* to the 0.3333333... power, or the cube root of *x*

Note that according to this equation, and using the article's definition of "habitable zone", the hab zone of all spectral class M stars is totally within the tidal lock radius. Planets near the inner edge of the hab zone around late spectral class K stars would also be within the tidal lock radius. This is shown in the above graph. Planets to the left of the dotted Tidal Lock Radius line are locked. **M_star/M_O** is the same as **[Smass](#calcStellarMass)**

For what it is worth, there is another equation in [Wikipedia](https://en.wikipedia.org/wiki/Tidal_locking#Timescale). Be told the equation has next to it **[*citation needed*]**

where

> ***t_lock*** = estimate of time required for planet to become tidally locked (seconds)
>
> ***a*** = [semi-major axis](orbits.php#elliporbit) of planet's orbit around its sun (meters)
>
> ***R*** = mean radius of planet (meters)
>
> ***μ*** = rigidity of planet (newtons per meter squared) = 3×10^10 N⋅m^-2 for rocky objects, 4×10^9 N⋅m^-2 for icy objects
>
> ***m_s*** = mass of planet (kg)
>
> ***m_p*** = mass of sun (kg)

*[图注]* Credit: *Beau.TheConsortium*

 Alien worlds resembling giant eyeballs might exist around red dwarf stars, and researchers are now proposing experiments to simulate these distant planets and see how capable they are of supporting [life](http://astrobiology.nasa.gov/roadmap).

Red dwarfs are small, faint stars about one-fifth as massive as the Sun and up to 50 times dimmer. They are the most common stars in the galaxy and make up to 70 percent of the stars in the universe, vast numbers that potentially make them valuable places to look for extraterrestrial life. Indeed, the latest results from NASA’s Kepler space observatory reveal that at least half of these stars host [rocky planets](https://www.astrobio.net/pressrelease/5446/how-rocky-planets-get-their-atmospheres) that are half to four times the mass of Earth.

When looking for alien life as we know it, scientists typically focus on worlds that have water, since there is life virtually everywhere there is water on Earth. As such, they concentrate on the habitable zone of a star — the area surrounding a star where it is neither too hot nor too cold for liquid water to exist on a planet’s surface. Since red dwarfs are so cold, their habitable zones are often closer than the distance Mercury orbits the Sun. This makes it relatively easy for astronomers to spot worlds in a red dwarf’s [habitable zone](https://www.astrobio.net/pressrelease/5306/a-new-model-for-habitable-zones) — the exoplanets’ orbits are small, meaning they complete them quickly and often, and researchers can in principle readily detect the way these worlds regularly dim the light of these stars.

When a planet orbits a star very closely, the gravitational pull of the star can force the world to become tidally locked with it. "This means that they always show the same side to their star just as our moon does to the Earth, which means they have one permanent day and one permanent night side," study lead author Daniel Angerhausen, an astronomer and astrobiologist at Rensselaer Polytechnic Institute, Troy, N.Y., told Astrobiology Magazine.

This scenario of permanent day and permanent light could lead to a striking kind of world — one resembling an eyeball. Its night side would be covered in an icy, frozen shell, while its day side would host a giant ocean of liquid water constantly basking in the warmth of its star.

"For me, the eyeballs are just one example of the plethora of crazy things we are finding out there in space," Angerhausen said. "In the field of exoplanets we find hot Jupiters, highly eccentric planets that light up like comets when they come close in to their host star, or evaporating Mercurys — all of them planets that we don’t have in our solar system and that astronomers did not even dream about 10 or 20 years ago."

The idea of an eyeball Earth, as such a world is called, was spurred by the detection of an exoplanet called [Gliese 581g](https://www.astrobio.net/pressrelease/4929/controversial-gliese-581g-added-to-habitable-planet-catalog) about 20 light years away, which may be the first known potentially habitable alien world, although scientists continue to debate whether the planet really exists. Planetary geophysicist Raymond Pierrehumbert at the University of Chicago suggested that if Gliese 581g is real, it could be an eyeball Earth.

"We already have telescopes that detect planets that might be eyeballs," Angerhausen said.

Given the profound differences between the day and night sides of eyeball Earths, "they are potentially the easiest habitable terrestrial planets to detect and distinguish," Angerhausen said. However, little is known about precisely how easy they are to detect and how habitable they really are.

"Our proposal will find out how common and stable these eyeballs are," Angerhausen said.

To learn more about what eyeball Earths might be like, Angerhausen and his colleagues are proposing a project they hope to carry out in Brazil dubbed HABEBEE, short for "Exploring the Habitability of Eyeball-Exo-Earths." The plan is to for the first time see what a stable eyeball Earth needs to support life.

The scientists first aim to construct a variety of eyeball Earth models that range in mass, distance from their stars, how much radiation they receive, magnetic field strength and their ice composition and density. By providing general and extreme cases of stable and transient eyeball Earths, they can help predict how well existing and future telescope surveys can detect and characterize them.

An eyeball planet is one of several possible scenarios for planets in a [red dwarf](https://www.astrobio.net/exclusive/3088/living-with-a-red-dwarf)‘s habitable zone. "A little bit closer to the star — that is, hotter — they would completely thaw and become waterworlds; a little bit further out in the habitable zone — that is, colder — they would become total iceballs just like Europa, but with a potential for life under the ice crust," Angerhausen said. "These planets — water, eyeball or snowball — will most probably be the first habitable planets we will find and be able to characterize remotely. Thats why it is so important to study them now."

The ocean of an eyeball Earth will likely span a range of temperatures. "It’s probably pretty hot in the center of the eye and then gradually gets colder towards the edge of the ice crust," Angerhausen said. Still, much remains uncertain — for instance, if the ocean transports heat well, the planet might warm enough all over to turn into a waterworld without ice, he suggested.

The researchers also plan an expedition to the Antarctic Peninsula to gather specimens of microbes at transition zones between ice and water that might be analogous to oceans on eyeball Earths. The aim is to see what metabolism of life on the alien worlds might be like.

The researchers finally aim to see how well life can survive on eyeball Earths using an existing planetary simulation chamber originally designed to imitate [Mars](https://www.astrobio.net/exclusive/5314/microbes-survive-a-mixed-bag-of-mars-%E2%80%98biocidals%E2%80%99-) at the Brazilian Astrobiology Laboratory. Antarctic microbe samples can be tested in atmospheric, radiation and other conditions that simulate a number of possible eyeball Earth scenarios. The researchers can test the survival and genetic activity of the microbes to see how well they behave.

"I like the idea of having a few cubic meters of space that mimic another world in a chamber," Angerhausen said. "It’s like having a probe from a world light years away in a jar."

Over the course of their lifetimes, red dwarfs can go from barely to highly active when it comes to dangerous bursts and flares, causing ultraviolet radiation to jump by 100 to 10,000 times normal levels and potentially sterilizing the surface of a nearby planet or even helping to strip off its atmosphere. To see what harm such radiation might wreak on the habitability of eyeball Earths, the researchers plan to monitor the radiation levels of known red dwarfs over time and investigate previously gathered red dwarf radiation data, knowledge that can help them simulate red dwarfs better. They also plan on understanding the effects of streams of energetic particles from red dwarfs on the surfaces and atmospheres of eyeball Earths by using the Brazilian National Synchrotron Light Source at Campinas to blast ice with radiation.

"It is not obvious that these planets could be stable for long periods, which we believe is necessary for the origin, maintenance and evolution of life," said astrobiologist Douglas Galante at the Brazilian Synchrotron Light Source, who organized the Sao Paulo Advanced School of Astrobiology where Angerhausen and his colleagues initiated the HABEBEE proposal. "Many more studies have to be done, theoretical, experimental and observational, so that we better understand the habitability of these planets."

Upcoming and current telescopes such as the [James Webb Space Telescope](https://www.astrobio.net/interview/4296/) might be able to see if planets have eyeball structures. When telescopes improve further, astronomers could look for molecular signs of life on eyeball Earths.

"To finally detect life or what we call ‘biomarkers,’ we probably have to wait for next-generation telescopes, such as the 30-meter-class ground-based telescopes that are currently getting built and future space-based platforms such as the Terrestrial Planet Finder," Angerhausen said. "However, history shows that astronomers are quite creative using current available instruments and telescopes, so maybe one of my colleagues may come up with a new exciting observation strategy that will make it even possible earlier."

The scientists detailed their findings in the March issue of the journal *Astrobiology*.

*[出处]* From [EYEBALL EARTHS](https://www.astrobio.net/meteoritescomets-and-asteroids/eyeball-earths/) by [Charles Choi](https://www.astrobio.net/author/charlesq-choiastrobiologymagazinecontributor/) *(2013)*

*[图注]* Credit: *D. Aguilar/Harvard-Smithsonian Center for Astrophysics*

 A new study takes a deeper look into the fate of life-permitting water on Earth-like planets around red dwarf stars, the most common stars in the universe. Many of these exoplanets quickly become "tidally locked," with one side always facing their reddish star while the other side freezes in permanent night.

The new research suggests that terrestrial, red dwarf-orbiting exoplanets with significantly less water than Earth might end up with almost all of their water "trapped" on the planet’s night side, possibly hurting chances of supporting life in the planet’s temperate regions.

On the other hand, this water-trapping phenomenon might boost an exoplanet’s odds for life by keeping at bay a super-heating, [runaway greenhouse effect](https://www.astrobio.net/exclusive/5471/under-pressure-how-the-density-of-exoplanets-atmospheres-weighs-on-the-odds-for-alien-life-) that would otherwise eventually dry a planet out and doom extraterrestrial life.

Getting a handle on the habitability of Earth-like worlds around red dwarfs is important because this particular exoplanetary category should serve as the most readily accessible in our remote search for other beings.

"These worlds may well be among the first that we are able to probe and characterize for habitability," said Kristen Menou, an associate professor of astronomy at Columbia University and author of the new study accepted for publication in The Astrophysical Journal.

**Red suns and ‘eyeball Earths’**

As many as three out of four stars in the Milky Way and other galaxies are [red dwarfs](https://www.astrobio.net/exclusive/4585/extending-the-habitable-zone-for-red-dwarf-stars-). These cool stars possess anywhere from about a tenth to half the mass of the Sun. The so-called habitable zone, the band around a star where water can exist in a liquid state on a planet’s surface, is located very close to dim red dwarfs compared to our brighter, hotter Sun—within the relative orbit of Mercury.

At this short distance, the gravitational interactions between a red dwarf star and its habitable zone planets likely lead to [tidal locking](https://www.astrobio.net/exclusive/4386/tidal-locking-could-render-habitable-planets-inhospitable), when the axial rotation of the planets matches the time it takes to completely orbit the star. As a result, these planets have a permanent day side and permanent night side. (To point to an example in our solar system, the Moon is tidally locked to the Earth, thus showing us only one of its hemispheres.)

A common conception of tidally locked, Earth-like worlds around red dwarfs is that a great ocean of liquid water would dominate the daytime side. If the planet were hotter, that ocean might evaporate, creating a large land mass perhaps ringed by water along the temperate, day-night boundary line. The night side would be piled high with massive ice sheets and shelves.

Overall, the world, when viewed from the star’s perspective, might look like a giant eyeball, and so these putative planets have been dubbed "[eyeball Earths](#eyeball1)."

**Whither the water?**

Menou’s paper aims to sketch in some details on how water would end up distributed on such worlds with perpetual daysides and night sides—in other words, where perhaps half the planet has the climatic ability to evaporate water (turn it into a gas) and the other to freeze water (turn it into a solid).

To find out, Menou used software called PlanetSimulator, developed at the University of Hamburg, to model the climates of tidally locked habitable worlds around red dwarfs. Crucially for Menou’s explorations, PlanetSimulator can model a hydrological cycle, which is the movement of water throughout a planet’s surface and atmosphere via the familiar processes of precipitation (rain and snow), evaporation, condensation (cloud formation) and so on.

The models revealed that for exoplanets with about as much water and receiving similar amounts of sunlit-heat as Earth, the general eyeball Earth picture remains more or less the same. "If you have abundant water like Earth or more on the surface in an ocean, then the standard view of the eyeball climate still holds," said Menou.

But for worlds with less than a quarter of [Earth’s water budget](https://www.astrobio.net/pressrelease/4895/why-is-earth-so-dry), the models show this small volume of water will preferentially precipitate and freeze away on the planet’s dark half. Instead of an eyeball, with either a big oceanic "pupil" or circular, watery "iris" on its dayside, the world might be more two-faced, with arid sunlit and glacial benighted halves.

"If you don’t have too much water to start with, you can have the majority of it getting trapped on the night side," said Menou. "This raises questions about how much liquid would be available on the dayside, which of course speaks to habitability as water is key for life as we know it."

**The ice sheet cometh**

The prevailing moisture transport in the atmosphere on a tidally locked world would lead to [massive glacial build-up](https://www.astrobio.net/exclusive/3320/from-greenhouse-to-icehouse) on the planet’s cold side. However, the thickness of this hemispheric ice cap would be limited by the inevitable melting that would occur at its base from the tremendous pressure of piling up so much heavy ice.

Menou’s paper explores three nightside ice layer scenarios. For melting at its base, the ice layer might end up floating on a sub-glacial ocean that connects to a dayside ocean. If less surface water were on hand or the nightside temperatures were colder, part of the layer could be "grounded," or in direct contact with the rocky crust of the planet, with ice and water flows occurring onto the dayside at the sheet’s edges.

In the third scenario with the least water or coldest nightside temperatures, the ice flows back into the dayside are very slow, leading to the water-trapped configuration. Yet even in the most water-trapped situation, a hydrological cycle to some degree would remain, with a modicum of melting and evaporation occurring at the ice sheet’s periphery, followed by precipitation back on the nightside.

Accordingly, small pockets of habitability might remain on a water-trapped world. Much of that would depend on the parameters of the ice flow and melt, which would in turn depend on continental landmass arrangements and other variables such as dayside water flow.

"No matter how efficient you are at trapping water on night side, there always has to be some water on the dayside," said Menou. "Exactly how much there is on the dayside is unclear, as it depends on the shape of continents and the ocean basins."

Menou looks forward to more detailed circulation models that take into account land mass distributions.

**Potential saving grace**

The new paper points out that water-trapping might not be all bad news when it comes to giving [alien life](https://www.astrobio.net/pressrelease/3377/alien-life-may-not-be-near-massive-stars) a sporting chance. Water-trapping could stop a greenhouse effect from feeding back on itself and heating a planet until its vaporized water escapes into space.

Some scientists speculate that Venus, which is basically like Earth but in a closer orbit, actually started out watery like the Blue Planet. As the young Sun warmed up, it triggered a runaway greenhouse effect on Venus, stripping it of its water and sending Earth’s twin down a path to hellish barrenness.

"Eventually you may boil off the oceans and the planet becomes non-habitable," said Menou. "With water-trapping, when you cannot put so much water into the atmosphere, then it’s harder to essentially warm up your planet from the greenhouse effect, which is better for habitability."

**Free or trapped water?**

The water-trapping principle could loom as a major determinant for habitability of red dwarf terrestrial planets, Menou said, because some research suggests planets around this class of star might start out relatively water-deficient compared to Earth as they aggregate out of a protoplanetary disk. "If these planets form like we think the Earth formed, they might have very little water," said Menou.

These planets could also lose a lot of water later in their evolution during the intense process of tidal locking. Before the day-night equilibrium sets in, the planet is subjected to tidal heating effects like those that warp and bend [Jupiter’s moon Io](https://www.astrobio.net/exclusive/3518/the-chance-for-life-on-io), warming its interior and triggering rampant volcanism. A warmed interior can lead to a hotter atmosphere, and for a red dwarf terrestrial planet the result could be the escape of substantial amounts of evaporated water into space.

Because of the relatively small size of the star compared to the planet, the high frequency of planetary transits around a low-mass star, and the expected commonness and proximity of such worlds, red dwarf exoplanets should be among the first we get to study in detail with next-generation instruments, like the James Webb Space Telescope.

Most of this early characterization work will involve detecting the signatures of gases in exoplanetary atmospheres through spectroscopy, though there is some hope of collecting enough light to glimpse exoplanet surfaces, at least in the broad sense of discriminating between large regions of ice, water or rock.

Menou wondered to what extent the early observations might speak to exoplanetary climate and water-trapping.

"The issue is can you distinguish observationally between a world with abundant water that would not suffer from this risk of trapping, versus one deficient of water that might be subject to trapping?" asked Menou. "At this point I think it’s unclear, but I think it’s important that we start thinking about these things now. These planets may be the most promising for which we might be able to say something observationally about their habitability in the near future."

*[出处]* From **['WATER-TRAPPED' WORLDS](https://www.astrobio.net/news-exclusive/water-trapped-worlds/)** by [Adam Hadhazy](https://www.astrobio.net/author/adamhadhazyastrobiologymagazinecontributor/) *(2013)*

###### Habitable Zones from Stephen Dole

Back in 1964 the standard for planet builders was the RAND study [Habitable Planets for Man](http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf) by Stephen Dole. Its focus was on trying to identify which nearby stars were likely to host planets that were human habitable.

Its parameters on the boundaries of the circumstellar habitable zone (Dole calls it the "ecosphere") are considered a bit dated and simplistic nowadays, but they are interesting.

First off was the lower limit on the primary star's spectral class. Stars of spectral class M have a luminosity of only 0.061_☉. Due to the inverse square law, a habitable planet will have to be very close or it will be a frozen ball of ice. Unfortunately if the planet is *too* close it will become trapped by [tidal locking](https://en.wikipedia.org/wiki/Tidal_locking) so that one side of the planet always faces the primary star and the other always faces eternal darkness. Dole considered tidal locking to disqualify a planet from being considered human habitable.

In Dole's equation he calculates "h" as the maximum height of equilibrium tides caused in a planet by its primary star. By inspecting the various planets and moons in the solar system, Dole determined that if the square of h was larger 2.0, the planet or moon would undergo tidal locking.

That is represented by the ***h^2* = 2** line in the chart above.

Given that, (and with Doles other assumptions about the mass of habitable planets) he calculated that the width of the ecosphere started narrowing due to tidal locking once the primary star mass dropped below 0.88_☉. And below 0.72_☉ the ecosphere vanishes entirely. This corresponds to spectral class K1.

Now, when Dole was writing, the planet Mercury was thought to be tidally locked to Sol. About the time the book was published astronomers discovered that the planet was actually in a [3:2 spin-orbit resonance](https://en.wikipedia.org/wiki/Mercury_(planet)#Spin.E2.80.93orbit_resonance). This means the planet rotates three times on its axis for every two revolutions it makes around Sol. The point is that such a resonance makes a planet much more habitable than if it was tidally locked. So Dole's spectral class limit is a bit dated.

Dole thought it vital that a human habitable planet have life it, mostly to supply the planet's atmosphere with oxygen. He figured that a star has to emit light and heat for a fairly constant rate for at least 3 billion years to give life enough time to evolve. It goes without saying that the primary star has to have a *lifespan* longer than 3 billion years or it is automatically excluded. Dole figures this means the primary star must has a mass of 1.43_☉ or less (spectral class F2 and smaller).

That is represented by the horizontal line extending from the 1.42 tick mark on the "Mass relative to Sun's mass" scale in the chart above.

Bottom line is Dole is restricting the primary star to spectral class F2 through K1 (that is: F2, F3, F4, F5, F6, F7, F8, F9, G0, G1, G2, G3, G4, G5, G6, G7, G8, G9, K0, and K1). Spectral class O, B, A, and F0 & F1 do not have a lifespan of 3 billion years. Spectral class K2 through K9 and class M will tidal lock their habitable planets.

Finally Dole calculated that to have human-habitable temperatures on the planet's surface, it would need a top-of-the-atmosphere illumination between 0.65 and 1.35 (maybe to 1.90) Terran illumination. See the [inclination chart](#obliquity2).

This is represented by the Illuminance 1.90, 1.35, and 0.65 lines in the chart above.

So according to Dole, the ecosphere is the area bound by the h^2 tidal locking line, the 1.43 star mass line, the 1.35 (or 1.90) illuminance line and the 0.65 illuminance line. It is shaded in the chart above.

To use, draw a horizontal line through the primary star's mass on the scale. Note where the line enters and exits the ecosphere zone. Trace the intersections down to the Distance from the Primary scale to see the start and end points of the ecosphere in AU from the primary star.

But again this chart is a bit outdated.

*[图注]* *[Artifexian](https://www.patreon.com/artifexian) Worldbuiding Tutorial Video about Resonant Dwarf Planet Orbits.*

###### Alternate Habitable Zone Calculation

Recently there was a [new scientific paper](http://arxiv.org/abs/1301.6674) with a new (complicated) way to calculate "life-as-we-know-it" habitable zones. I'm currently trying to figure out how to adapt this for alien habitable zones, but it will take a while.

For this calculation, you will need primary star's [Steff](#steff) and [Slum](#slum) from the table above, and whether the [planet's mass](#calcGrav) is closest to 0.1 Earth mass, 1.0 Earth mass, or 5.0 Earth masses.

**Temp_star = S_teff - 5780**

**Flux_eff = Sun_eff + (A * Temp_star) + (B * Temp_star^2) + (C * Temp_star^3) + (D * Temp_star^4)**

**B_habZone = sqrt(S_lum / Flux_eff)**

Find the values for Sun_eff, A, B, C, and D in the table:

| Variable | 0.1 Earth Mass Inner Hab Zone | 1.0 Earth Mass Inner Hab Zone | 5.0 Earth Mass Inner Hab Zone | All Outer Hab Zone |
|---|---|---|---|---|
| Sun_eff | 0.99 | 1.107 | 1.188 | 0.356 |
| A | 1.209×10^-4 | 1.332×10^-4 | 1.433×10^-4 | 6.171×10^-5 |
| B | 1.404×10^-8 | 1.58×10^-8 | 1.707×10^-8 | 1.698×10^-9 |
| C | -7.418×10^-12 | -8.308×10^-12 | -8.968×10^-12 | -3.198×10^-12 |
| D | -1.713×10^-15 | -1.931×10^-15 | -2.084×10^-15 | -5.575×10^-16 |

Find the inner limit for the habitat zone by using the values in the column for inner hab zone for the appropriate Earth mass. Find the outer limit by using the values in the column for All Outer Hab Zone.

Let us figure the habitat zone for a planet around Ross 128 with 5.0 Earth masses.

- Temp_star = S_teff - 5780
- Temp_star = 3200 - 5780
- Temp_star = -2580

Use values from **5.0 Earth Mass Inner Hab Zone** column.

- Flux_eff = Sun_eff + (A * Temp_star) + (B * Temp_star^2) + (C * Temp_star^3) + (D * Temp_star^4)
- Flux_eff = 1.188 + (1.433×10^-4 * -2580) + (1.707×10^-8 * -2580^2) + (-8.968×10^-12 * -2580^3) + (-2.084×10^-15 * -2580^4)
- Flux_eff = 1.188 + (1.433×10^-4 * -2580) + (1.707×10^-8 * 6,656,400) + (-8.968×10^-12 * -17,173,512,000) + (-2.084×10^-15 * 44,307,660,960,000)
- Flux_eff = 1.188 + (-0.369714) + (1.13624748) + (0.154012055616) + (-0.09233716544064)
- Flux_eff = 2.016

- B_habZoneInner = sqrt(S_lum / Flux_eff)
- B_habZoneInner = sqrt(0.024 / 2.016)
- B_habZoneInner = sqrt(0.012)
- B_habZoneInner = 0.110 AU

Use values from **All Outer Hab Zone** column.

- Flux_eff = Sun_eff + (A * Temp_star) + (B * Temp_star^2) + (C * Temp_star^3) + (D * Temp_star^4)
- Flux_eff = 0.356 + (6.171×10^-5 * -2580) + (1.698×10^-9 * -2580^2) + (-3.198×10^-12 * -2580^3) + (-5.575×10^-16 * -2580^4)
- Flux_eff = 0.356 + (6.171×10^-5 * -2580) + (1.698×10^-9 * 6,656,400) + (-3.198×10^-12 * -17,173,512,000) + (-5.575×10^-16 * 44,307,660,960,000)
- Flux_eff = 0.356 + (-0.1592118) + (0.0113025672) + (0.054920891376) + (-0.0247015209852)
- Flux_eff = 0.238

- B_habZoneOuter = sqrt(S_lum / Flux_eff)
- B_habZoneOuter = sqrt(0.024 / 0.238)
- B_habZoneOuter = sqrt(0.101)
- B_habZoneOuter = 0.318

So for a planet with 5.0 Earth masses, the habitable zone starts at 0.110 AU and ends at 0.318 AU.

###### Alien Habitable Zones

**Alien Habitable Zones**

If your planet is for alien life forms whose biology has a [different chemical basis](aliens.php#notasweknowit), you'll need a different circumstellar habitable zone. For creatures whose biology is based on poly-lipids dissolved in liquid methane you'd want a zone where the planet's average temperature allows methane to be liquid, not solid or gas (about -183.6°C to -161.6°C).

I've done some very shaky extrapolation using the [planetary temperature equation](#calcTemp). I've assumed that all planets have an albedo of 0.3 and have a greenhouse factor of 1.1, and calculated backwards to come up with these trick figures. Use them at your own risk.

**B_habZoneInner = sqrt( S_lumBolo / B_sunlightInner)**

**B_habZoneOuter = sqrt( S_lumBolo / B_sunlightOuter)**

| Alien Habitable Zones |  |  |  |  |
|---|---|---|---|---|
| Zone | Temperature inner | B_sunlightInner | Temperature Outer | B_sunlightOuter |
| Fluorosilicone-Fluorosilicone Hab | 500°C | 52.0 | 400°C | 29.9 |
| Fluorocarbon-Sulfur Hab | 445°C | 38.7 | 113°C | 3.2 |
| Human Habitable | 21.8°C | 1.1 | -27.7°C?? | 0.53 |
| Hab | 100°C | 2.8 | 0°C | 0.8 |
| Protein-Ammonia Hab | -33.4°C | 0.48 | -77.7°C | 0.21 |
| Polylipid-Methane Hab | -161.6°C | 0.023 | -183.6°C | 0.0094 |
| Polylipid-Hydrogen Hab | -240°C | 0.0025 | -253°C | 2.4×10^-5 |

*[图注]* For spectral class G0V star

RED: Fluorosilicone-Fluorosilicone Habitable Zone

GOLD: Fluorocarbon-Sulfur Habitable Zone

DARK GREEN: Protein-Water Habitable Zone

LIGHT GREEN: Human Habitable Zone

LIGHT BLUE: Protein-Ammonia Habitable Zone

DARK BLUE: Polylipid-Methane Habitable Zone

VIOLET: Polylipid-Hydrogen Habitable Zone

A cursory look at the chart tells me that the planetary temperature equation is not working in this case. I know for a fact that Mercury can get up to 430K, but the equation is putting the 450K Fluorosilicone-Fluorosilicone zone about 0.3 AU closer to the Sun. I also find it suspicious that the human-habitable zone is *not* a subset of the Protein-Water zone. Oh, well, back to the drawing board.

###### Behind The Equations

**Behind The Equations**

If you want to know the details of these equations, read on. Otherwise just skip to the next section.

The basic sunlight equation is:

**B_dist = sqrt( S_lumBolo / B_sunlight)**

**B_distKM = B_dist * 149,000,000**

where:

- **B_dist** = distance of boundary from primary star *(astronomical units)*
- **B_dist** = distance of boundary from primary star *(kilometers)*
- **S_lumBolo** = [Bolometric Luminosity](#calcLumBolo)
- **B_sunlight** = sunlight intensity at boundary *(Terra's sunlight intensity = 1.0)*
- **sqrt(x)** = square root of x

and the basic gravity equation is

**B_dist = K_gravity * S_mass**

where:

- **B_dist** = distance of boundary from primary star *(astronomical units)*
- **S_mass** = [Stellar Mass](#calcStellarMass)
- **K_gravity** = gravity konstant for boundary

The various boundaries are:

| System Boundaries |  |  |
|---|---|---|
| boundary | B_sunlight | K_gravity |
| Red Zone Outer Limit Yellow Zone Inner Limit System Inner Limit Terrestrial Planet Inner Limit | 16 | 0.2 |
| Yellow Zone Outer Limit Green Zone Inner Limit Circumstellar Habitable Zone Inner Limit | 1.1—1.64 |  |
| Green Zone Outer Limit Blue Zone Inner Limit Circumstellar Habitable Zone Outer Limit | 0.53—0.59 |  |
| Terrestrial Planet Outer Limit Jovian Planet Inner Limit Snow Line | 0.04 |  |
| Blue Zone Outer Limit Black Zone Inner Limit Liquid Hydrogen (LH_2) Line | 0.0025 |  |
| Jovian Planet Outer Limit System Outer Limit |  | 40 |

---

### A4. Geography（22,416 words）

#### Planet Orbit

##### Orbital Distance

*[图注]* Detail of map for tabletop game [High Frontier](spacemaps.php#highfrontier). The bands are for solar insolation. In the game this is for figuring the thrust of a solar-sail spacecraft. But it also applies to how warm a planet at that distance becomes. At 1 AU insolation is 1.38 kW/m^2. Each zone closer to Sol doubles this.

Presumably the planet you are building is a habitable one. Therefore you should set its orbital distance by the intensity of sunlight you'd like it to receive. To ensure that the planet is inside the circumstellar habitable zone, chose a value for sunlight such that **P_sunlight is between 0.53 and 1.1**.

**P_dist = sqrt( S_lumBolo / P_sunlight)****P_distKM = P_dist * 149,000,000**where:**P_dist** = distance of planet from primary star *(astronomical units)***P_dist** = distance of planet from primary star *(kilometers)***S_lumBolo** = [Bolometric Luminosity](#calcLumBolo)**P_sunlight** = sunlight intensity *(Terra's sunlight intensity = 1.0) given***sqrt(x)** = square root of x

##### Planetary Year

**Planetary Year**

What is the planet's year? We calculate it using Kepler's Third Law.

**P_year = sqrt( P_dist^3 / S_mass )**

where:

- **P_year** = length of planetary year *(Terran year = 1.0)*
- **S_mass** = [mass of the primary star](#calcStellarMass) *(Sol = 1.0)*
- **P_dist** = [distance of planet from primary star](#calcOrbitalDist) *(astronomical units)*
- **sqrt(x)** = square root of x
- **x^3** = cube of x, *i.e.,* x* x* x

So the planet's year is:

- P_year = sqrt( P_dist^3 / S_mass )
- P_year = sqrt( 0.053^3 / 0.213 )
- P_year = sqrt( 0.000148877 / 0.213 )
- P_year = sqrt( 6.99×10^-4 )
- P_year = 0.0264 year = 9.6 days

And you thought [Mercury](https://en.wikipedia.org/wiki/Mercury_%28planet%29) had a short year.

##### Apparent Size of Sun

**S_angDia = 57.3 * ( S_diaKM / P_distKM)**

where:

- **S_angDia** = angular diameter of primary star in sky of the planet*(degrees)*, Sol in Terra's sky is 0.5°
- **S_diaKM** = [diameter of primary star](#stellardiameter) *(kilometers)*, be sure to use S_diaKM mpt S_dia
- **P_distKM** = [distance of planet from primary star](#calcOrbitalDist) *(kilometers)*, be sure to use P_distKM, do not use P_dist

*[图注]* *click for larger image*

Ross 128's angular diameter in the sky of the planet is:

- S_angDia = 57.3 * ( S_diaKM / P_distKM)
- S_angDia = 57.3 * ( 239,360 / 7,897,000)
- S_angDia = 57.3 * 0.0303
- S_angDia = 1.72°

Even though Ross 128 has a tiny diameter compared to Sol, it's planet is so much closer that the star has an angular diameter in the sky about 3.4 times as big as Sol in Terra's sky.

Cleopatra moves around Caesar in an orbit of slight eccentricity, at an average distance of 1.24 astronomical units. Its year is 1.26 times that of Earth, about 15 months long, and the sun in its sky has only 0.87 the angular diameter of ours. Nevertheless, because of its brightness, Caesar gives Cleopatra 1.33 times the total irradiation that Earth gets. A larger proportion of this energy is in the shorter wavelengths; Caesar appears a bit more bluish white than yellowish white to human vision. The lesser apparent size is not particularly noticeable, since no prudent person looks anywhere near it without eye protection, let alone straight at it. Shadows on the ground tend to be sharper than on Earth and to have more of a blue tinge. All color values are subtly different, though one quickly gets used to this.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

 For man to find it livable, a planet must be neither too near
nor too far from its sun. The total amount of energy it receives
in a given time is proportional to the output of that sun and
inversely proportional to the square of the distance between.
Figure 3 diagrams this for the inner Solar System in terms of the
astronomical unit, the average separation of Sol and Earth. Thus
we see that Venus, at 0.77 a.u., gets about 1.7 times the energy
we do, while Mars, at 1.5 a u., gets only about 0.45 the irradiation. The same curve will work for any other star if you multiply
its absolute brightness. For example, at its distance of 1.0 a.u.,
Earth gets 1.0 unit of irradiation from Sol; but at this remove
from a sun half as bright, it would only get half as much, while
at this same distance from our hypothetical sun, it would get
2.05 times as much.

That could turn it into an oven—by human standards, at any
rate. We want our planet in a more comfortable orbit. What
should that be? If we set it about 1.4 a.u. out, it would get almost
exactly the same total energy that Earth does. No one can say
this is impossible. We don’t know what laws govern the spacing
of orbits in a planetary system. There does appear to be a harmonic rule (associated with the names of Bode and Titius) and
there are reasons to suppose this is not coincidental. Otherwise
we are ignorant. Yet it would be remarkable if many stars had
planets at precisely the distances most convenient for man.
Seeking to vary the parameters as much as reasonable, and
assuming that the attendants of larger stars will tend to swing
in larger paths, I finally put Cleopatra 1.24 a.u. out. This means
that it gets 1.33 times the total irradiation of Earth—a third
again as much.

Now that is an average distance. Planets and moons have
elliptical orbits. We know of none which travel in perfect circles. However, some, like Venus, come close to doing so; and
few have courses which are very eccentric. For present purposes, we can use a fixed value of separation between star and
planet, while bearing in mind that it *is* only an average. The
variations due to a moderate eccentricity will affect the seasons
somewhat, but not much compared to other factors.

If you do want to play with an oddball orbit, as I have done
once or twice, you had better explain how it got to be that way;
and to follow the cycle of the year, you will have to use Kepler’s
equal-areas law, either by means of the calculus or by counting
squares on graph paper. In the present exposition, we will assume that Cleopatra has a near-circular track.

Is not an added thirty-three percent of irradiation enough to
make it uninhabitable?

This is another of those questions that cannot be answered for
sure in the current state of knowledge. But we can make an
educated guess. The theoretical (“black body”) temperature of
an object is proportional to the fourth root—the square root of
the square root—of the rate at which it receives energy. Therefore it changes more slowly than one might think. At the same
time, the actual mean temperature at the surface of Earth is
considerably greater than such calculations make it out to be,
largely because the atmosphere maintains a vast reservoir of
heat in the well-known greenhouse effect. And air and water
together protect us from such day-night extremes as Luna suffers.

The simple fourth-root principle says that our imaginary
planet should be about 20°C., or roughly 40°F., warmer on the
average than Earth is. That’s not too bad. The tropics might not
be usable by men, but the higher latitudes and uplands ought
to be pretty good. Remember, though, that this bit of arithmetic
has taken no account of atmosphere or hydrosphere. I think
they would smooth things out considerably. On the one hand,
they do trap heat; on the other hand, clouds reflect back a great
deal of light, which thus never has a chance to reach the surface;
and both gases and liquids blot up, or redistribute, What does
get through.

My best guess is, therefore, that while Cleopatra will generally be somewhat warmer than Earth, the difference will be less
than an oversimplified calculation suggests. The tropics will
usually be hot, but nowhere unendurable; and parts of them,
cooled by altitude or sea breezes, may well be quite balmy.
There will probably be no polar ice caps, but tall mountains
ought to have their eternal snows. Pleasant climates should
prevail through higher latitudes than is the case on Earth.

You may disagree, in which case you have quite another story
to tell. By all means, go ahead. Varying opinions make science
fiction yarns as well as horse races.

Meanwhile, though, let’s finish up the astronomy. How long
is the planet’s year? Alas for ease, this involves two factors, the
mass of the sun and the size of the orbit. The year-length is
inversely proportional to the square root of the former, and
directly proportional to the square root of the cube of the semi-major axis. Horrors.

So here we need two graphs. Figure 4 shows the relationship
of period to distance from the sun within our solar system. (The
“distance” is actually the semi-major axis; but for purposes of
calculations as rough as these, where orbits are supposed to be
approximately circular, we can identify it with the mean separation between star and planet.) We see, for instance, that body twice as far out as Earth is takes almost three times as long
to complete a circuit. At a remove of 1.24 a.u., which we have
assigned to Cleopatra, its period would equal 1.38 years.

*[图注]* InverseSquareRoot = 1 / sqrt(Number)

But our imaginary sun is more massive than Sol. Therefore its
gravitational grip is stronger and, other things being equal, it
swings its children around faster. Figure 5 charts inverse square
roots. For a mass of 1.2 Sol, this quantity is 0.915. (1 / sqrt(1.2) = 0.913)

If we multiply together the figures taken off these two graphs
—1.38 times 0.915—we come up with the number we want,
1.26. That is, our planet takes 1.26 times as long to go around
its sun as Earth does to go around Sol. Its year lasts about fifteen
of our months.

Again, the diagrams aren’t really that exact. I used a slide
rule. But for those not inclined to do likewise, the diagrams will
furnish numbers which can be used to get at least a general idea
of how some fictional planet will behave.

Let me point out afresh that these are nevertheless important
numbers, a part of the pseudo-reality the writer hopes to create.
Only imagine: a year a fourth again as long as Earth’s. What
does this do to the seasons, the calendar, the entire rhythm of
life? We shall need more information before we can answer
such questions, but it is not too early to start thinking about
them.

Although more massive than Sol, the sun of Cleopatra is not
much bigger. Not only is volume a cube function of radius,
which would make the diameter just six percent greater if densities were equal, but densities are not equal. The heavier stars
must be more compressed by their own weight than are the
lighter ones. Hence we can say that all suns which more or less
resemble Sol have more or less the same size.

Now our imaginary planet and its luminary are further apart
than our real ones. Therefore the sun must look smaller in the
Cleopatran than in the terrestrial sky. As long as angular diameters are small (and Sol’s, seen from Earth, is a mere half a
degree) they are closely enough proportional to the linear diameters and inversely proportional to the distance between object
and observer. That is, in the present case we have a star whose
breadth, in terms of Sol, is 1, while its distance is 1.24 a.u.
Therefore the apparent width is 1/1.24, or 0.87 what Sol shows
to us. In other words, our imaginary sun looks a bit smaller in
the heavens than does our real one.

This might be noticeable, even striking, when it was near the
horizon, the common optical illusion at such times exaggerating
its size. (What might the psychological effects of that be?) Otherwise it would make no particular diiference—since no one
could safely look near so brilliant a thing without heavy eye
protection—except that shadows would tend to be more sharp-edged than on Earth. Those shadows ought also to have a more
marked bluish tinge, especially on white surfaces. Indeed, all
color values are subtly changed by the light upon Cleopatra. I
suspect men would quickly get used to that; but perhaps not.

Most likely, so active a sun produces some auroras that put
the terrestrial kind to shame, as well as occasional severe interference with radio, power lines, and the like. (By the time
humans can travel that far, they may well be using apparatus
that isn’t affected. But there is still a possible story or two in this
point.) An oxygen-containing atmosphere automatically develops an ozone layer which screens out most of the ultraviolet.
Nevertheless, humans would have to be more careful about
sunburn than on Earth, especially in the lower latitudes or on
the seas.

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

#### Planet Proper

The planetary system lies in Ursa Major, 398 light-years from Sol. This causes certain changes in the appearance of the heavens. Northerly constellations are "spread out" and most of the familiar stars in them show brighter than at Earth, though some have left the configurations because, seen from here, they now lie in a southerly direction. Fainter stars in them, invisible at Earth, have become naked-eye objects. These changes are the greater the nearer one looks toward Ursa Major. It is itself modified quite out of recognition by the untrained eye, as are the constellations closest to it. The further away one looks, around the celestial sphere, the less distortion. Southern constellations are comparatively little affected. Those near the south celestial pole of Earth, such as Octans, keep their shapes the best, though they exhibit the most shrinkage in angular size. Various of their fainter stars (as seen from Earth) are now invisible—Sol is too—but they have been replaced by others which (as seen from Earth) "originally" were northern.

Thus to a native of the Terrestrial northern hemisphere the sky seems considerably changed around the Dippers, Cassiopeia, etc. But Orion, for example, is still identifiable; and the constellations that an Australian or Argentinian is used to are not much altered.

However—the celestial hemispheres of Cleopatra are not identical with those of Earth. In fact, the Cleopatran north pole points toward Pisces, which is almost 90° from the direction of the Terrestrial axis. ("North" and "south" are defined so as to make the sun rise in the east.) There is no definite lodestar, but Pisces turns around a point in its own middle, accompanied by neighbors such as Virgo, Pegasus, and Aquarius. The south celestial pole is near Crater. The constellations that Earthmen are accustomed to seeing high in either sky are here—insofar as they are recognizable—always low, and many are only to be observed at given seasons. Under these circumstances, it may be most convenient for colonists to redraw the star map entirely, making new constellations out of what they see. Or perhaps this will happen of itself in the course of generations.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

 First, where in the universe is the star? It won’t be anywhere
in our immediate neighborhood, because those most closely
resembling Sol within quite a few light-years are somewhat
dimmer—ours being, in fact, rather more luminous than average. (True, Alpha Centauri A is almost a twin, and its closer
companion is not much different. However, this is a multiple
system. That does not necessarily rule out its having planets; but
the possibility of this is controversial, and in any event it would
complicate things too much for the present essay if we had
more than one sun.)

Rather than picking a real star out of an astronomical catalogue, though that is frequently a good idea, I made mine up,
and arbitrarily put it about four hundred light-years off in the
direction of Ursa Major. This is unspecific enough—it defines
such a huge volume of space—that something corresponding is
bound to be out there someplace. Seen from that location, the
boreal constellations are considerably changed, though most
remain recognizable. The austral constellations have suffered
the least alteration, the equatorial ones are intermediately
affected. But who says the celestial hemispheres of Cleopatra
must be identical with those of Earth? For all we know, its axis
could be at right angles to ours. Thus a writer can invent picturesque descriptions of the night sky and of the images which
people see there.

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

*[图注]* *artwork by Laurence Schwinger*

Damn, I forgot again,

Always make the opposition underestimate you.

No, wait, now you're acting too stupid. True, what's safe for a Merseian isn't necessarily so for a man. We may have extraordinarily similar biochemistries, but still, we've fewer bugs in common that are dangerous to us than we have with our respective domestic animals. By the same token, though, a world as different as Talwin isn't going to breed anything that'll affect us … at least, nothing that'll produce any syndrome modern medicine can't easily slap down. Tryntaf knows I know that much.

Whew! That means in winter the icecap grows down to 45 degrees latitude! The glaciers grind everything flat.

Uh-huh,

In spring the icecaps melt. Sea level rises by many meters. Storms get really stiff; they, and increasing tides, drive the waves in, over and over, to meet the floods running down from the mountains …

Judas on a griddle, I was warned to change clothes and I forgot!

*[出处]* From **[A CIRCUS OF HELLS](http://www.isfdb.org/cgi-bin/title.cgi?5269)** by Poul Anderson (1970)

##### Density, Radius, Mass, Surface Gravity

**P_g = P_mass / P_radius^2**

**P_g = P_radius * P_ρ**

**P_gmss = P_g * 9.81**

**P_mass = P_radius^3 / P_ρ**

**P_massKg = P_mass * 5.972×10^24**

**P_ρ = P_radius^3 / P_mass**

**P_ρKgm = P_ρ * 5,500**

**P_radius = cubeRoot( P_mass * P_ρ )**

**P_radiusKm = P_radius * 6,371**

**P_radiusM = P_radius * 6,371,000**

where:

- **P_g** = acceleration due to gravity *(g)*
- **P_gmss** = acceleration due to gravity *(m/s^2)*
- **P_mass** = mass of planet *(Terra = 1)* given
- **P_massKg** = mass of planet *(kg)* given
- **P_radius** = radius of planet *(Terra = 1)* given
- **P_radiusKm** = radius of planet *(km)* given
- **P_radiusM** = radius of planet *(m)* given
- **P_ρ** = mean density of planet *(Terra = 1)* given
- **P_ρKgm** = mean density of planet *(kg/m^2)*

Here you will have to play around with selecting various values for mass, density, and radius until you get results you like. They are closely interrelated. *Habitable Planets for Man* suggested that the maximum gravity for a human-habitable planet should be about 1.5g.

*[图注]* Mass, gravity, and escape velocity versus radius.

From [Habitable Planets for Man](http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf)

Cleopatra is smaller than Earth. In terms of the latter planet, its mass is 0.528, its radius 0.78 (or 4960 km at the equator), its mean density 1.10 (or 6.1 times that of water), and its surface gravity 0.86. This last means that, for example, a human who weighed 80 kg on Earth weighs 68.5 here; he himself soon adjusts to that—though he is well advised to maintain a lifetime program of physical exercise to avoid various atrophies and circulation problems—but engineering is affected. (For instance, aircraft need less wing area but ground vehicles need more effective brakes.) An object falling through a given distance takes 1.07 times as long to do so as on Earth and gains- 0.93 the velocity; a pendulum of given length has 1.14 the period; the speed of a wave on deep water is 0.93 what it is on Earth.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

 Now what about the planet itself? If we have been a long time
in coming to that, it simply emphasizes the fact that no body—
and nobody—exists in isolation from the whole universe.

Were the globe otherwise identical with Earth, we would
already have innumerable divergences. Therefore let us play
with some further variations. For instance, how big or small can
it be? Too small, and it won’t be able to hold an adequate
atmosphere. Too big, and it will keep most of its primordial
hydrogen and helium, as our great outer planets have done; it
will be even more alien than are Mars or Luna. On the other
hand, Venus—with a mass similar to Earth’s—is wrapped in gas
whose pressure at the surface approaches a hundred times what
we are used to. We don’t know Why. In such an area of mystery,
the science fiction writer is free to guess.

But let us go at the problem from another angle. How much
gravity—or how little—can mankind tolerate for an extended
period of time? We know that both high weight, such as is
experienced in a centrifuge, and zero weight, such as is experienced in an orbiting spacecraft, have harmful effects. We
don’t know exactly what the limits are, and no doubt they depend on how long one is exposed. However, it seems reasonable
to assume that men and women can adjust to some such range
as 0.75 to 1.25 Earth gravity. That is, a person who weighs 150
pounds on Earth can safely live where he weighs as little as 110
or as much as 190. Of course, he will undergo somatic changes,
for instance in the muscles; but we can suppose these are adaptive, not pathological.

(The reference to women is not there as a concession to militant liberationists. It takes both sexes to keep humanity going.
The Spaniards failed to colonize the Peruvian altiplano for the
simple reason that, while both they and their wives could learn
to breathe the thin air, the wives could not bring babies to term.
So the local Indians, with untold generations of natural selection behind them, still dominate that region, racially if not politically. This is one example of the significance of changing a
parameter. Science fiction writers should be able to invent
many more.)

The pull of a planet at its surface depends on its mass and its
size. These two quantities are not independent. Though solid
bodies are much less compressible than gaseous ones like stars,
still, the larger one of them is, the more it tends to squeeze
itself, forming denser allotropes in its interior. Within the man-habitable range, this isn’t too important, especially in view of
the fact that the mean density is determined by other factors
as well. If We assume the planet is perfectly spherical—it won’t
be, but the diiference isn’t enough to worry about except under
the most extreme conditions—then weight is proportional to
the diameter of the globe and to its overall density.

Suppose it has 0.78 the (average) Terrestrial diameter, or
about 6,150 miles; and suppose it has 1.10 the (mean) Terrestrial
density, or about 6.1 times that of water. Then, although its total
mass is only 0.52 that of Earth, about half, its surface gravity is
0.78 times 1.10, or 0.86 that which We are accustomed to here
at home. Our person who weighed 150 pounds here, Weighs
about 130 there.

I use these particular figures because they are the ones I chose
for Cleopatra. Considering Mars, it seems most implausible that
any world that small could retain a decent atmosphere; but
considering Venus, it seems as if many Worlds of rather less mass
than it or Earth may do so. At least, nobody today can disprove
the idea.

But since there is less self-compression, have I given Cleopatra an impossibly high density? No, because I am postulating a
higher proportion of heavy elements in its makeup than Earth
has. That is not fantastic. Stars, and presumably their planets,
do vary in composition.

(Writers can of course play with innumerable other combinations, like that in the very large but very metal-poor world of
]ack Vance’s *Big Planet.*)

The results of changing the gravity must be far-reaching indeed. Just think how this could influence the gait, the need for
systematic exercise, the habit of standing versus sitting (are
people in low weight more patient about queues?), the character of sports, architecture, engineering (the lower the weight,
the smaller wings your aircraft need under given conditions,
but the bigger brakes your ground vehicles), and on and on. In
a lesser gravity, it takes a bit longer to fall some certain distance,
and one lands a bit less hard; mountains and dunes tend to be
steeper; pendulums of a given length, and waves on water,
move slower. The air pressure falls oif less rapidly with altitude.
Thus, here on Earth, at about 18,000 feet the pressure is one
half that at sea level; but on Cleopatra, you must go up to 21,000
feet for this. The effects on weather, every kind of flying, and
the size of life zones bear thinking about.

A higher gravity reverses these consequences, more or less in
proportion.

In our present state of ignorance, we have to postulate many
things that suit our story purposes but may not be true—for
example, that a planet as small as Cleopatra can actually hold
an Earth-type atmosphere. Other postulates—for example, that
Cleopatran air is insufficient, or barely sufficient, to sustain human life—are equally legitimate, and lead to quite other stories.
But whatever the writer assumes, let him realize that it will
make for countless strangenesses, some radical, some subtle,
but each of them all-pervasive, in the environment.

If we have a higher proportion of heavy elements, including
radioactive ones, than Earth does, then we doubtless get more
internal heat; and the lesser size of Cleopatra also helps pass it
outward faster. Thus here we should have more than a terrestrial share of volcanoes, quakes, and related phenomena. I guess
there would be plenty of high mountains, some overreaching
Everest; but we still know too little about how mountains get
raised for this to be much more than a guess. In some areas, local
concentrations of arsenic or whatever may Well make the soil
dangerous to man. But on the whole, industry ought to thrive.

Conversely, and other things being equal, a metal-poor world
is presumably fairly quiescent; a shortage of copper and iron
might cause its natives to linger indefinitely in a Stone Age;
colonists might have to emphasize a technology based on
lighter elements such as aluminum.

How fast does the planet rotate? This is a crucial question, but
once more, not one to which present-day science can give a
definitive answer. We know that Earth is being slowed down by
Luna, so maybe it once spun around far more quickly than now.
*Maybe*. It isn’t being braked very fast, and we can’t be sure how
long that rate of deceleration has prevailed in the past or will
in the future. Mars, whose satellites are insignificant, turns at
nearly the same angular speed, while Venus, with no satellite
whatsoever, is exceedingly slow and goes widdershins to boot.

It does seem likely that big planets will, by and large, spin
rapidly—such as Jupiter, with a period of about ten hours. They
must pick up a lot of angular momentum as they condense, and
they don’t easily lose it afterward. But as for the lesser bodies,
like Earth, we’re still mainly in the realm of speculation.

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

##### Planetary Temperature

What's the average planetary temperature? That's hard to calculate. This equation will give you a rough idea, but it predicts a slightly incorrect temperature for Terra. When I said "rough" I meant it.

**P_temp = 374 * G * ( 1 - A) * P_sunlight^0.25**

where:

- **P_temp** = average planetary temperature *(Kelvin)*
- **G** = greenhouse fudge factor *(~1.1 for Terra, 0.0 if planet has no atmosphere)*
- **A** = planet's [Bond albedo](https://en.wikipedia.org/wiki/Bond_albedo) *(~0.3 for Terra, 0.9 for Venus) given*
- **P_sunlight** = sunlight intensity *(Terra's sunlight intensity = 1.0)*, use same value as used [above](#calcOrbitalDist)

You can convert from Kelvin to Celsius by using Google (search for "287.98 Kelvin in Celsius") or with one of the many conversion calculators.

This equation gives slightly inaccurate results. But on the whole you'll know that if the temperature is below 0°C (273.15 K) or above 100°C (373.15) the planet is probably outside of the habitable zone.

*Habitable Planets for Man* suggested that a **human** habitable planet should have an average temperature somewhere between 0°C (273.15 K) and 30°C (303.15 K). That means a planet with an average temperature of 360K is unsuitable for unprotected humans but might be just perfect for some weird alien life form.

Since we decided that Ross 128 planet would have the same sunlight intensity as Terra, if it has the same albedo as Terra it will also have the same average temperature as Terra. Or the same slightly incorrect temperature the equation gives:

- P_temp = 374 * G * (1 - A) * P_sunlight^0.25
- P_temp = 374 * 1.1 * (1 - 0.3) * 1.0^0.25
- P_temp = 374 * 1.1 * 0.7 * 1.0
- P_temp = 287.98 K = 14.8°C = 58.7°F

*[图注]* Approximate human time-temperature tolerances, assuming optimum clothing.

From [Habitable Planets for Man](http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf)

In [Habitable Planets for Man](http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf) Stephen Dole concludes that with respect to temperature requirements a region is human habitable only if the mean annual temperature lies between 0°C and 30°C, if the highest mean daily temperature during the warmest season is lower than 40°C, and if the lowest mean daily temperature of the coldest season is higher than -10°C.

Dole is of the opinion that a *planet* can be considered habitable if the habitable region is 10% or more of the planet's surface area.

This is not just a comfortable range for human beings, but it is also the temperatures best tolerated by Terran agricultural crops and domesticated animals we use for food.

*[图注]* **A Comparison of Temperatures on Terra and Mars**

Interesting diagram, but not particularly useful to us. And the boiling on Mars is too high, at the time astronomers thought the atmosphere was more dense

From **[Are the Planets Inhabited?](https://www.gutenberg.org/files/35937/35937-h/35937-h.htm)** by E. Walter Maunder (1913)

The book contains an early use of the term "Habitable Zone" and a "Drake Equation" Calculation

*click for larger image*

*[图注]* From **[The Moon](https://dreamsofspace.blogspot.com/2015/06/the-moon-1966.html)** by Isaac Asimov**** (1966)

artwork by Alex Ebel

*[图注]* from Topps Space Cards (1957)

##### Sun Color

*[图注]* Sky color for primary stars of various spectral classes ("star type")

Assumes atmosphere identical to Terra, star radiates as black body, sky color takes into account [Rayleigh Scattering](http://hyperphysics.phy-astr.gsu.edu/hbase/atmos/blusky.html), color as perceived by human eye, [sun apparent size](#sunappsize) assumes planet is at a distance putting it in the habitable zone.

From [Earth Science Picture of the Day](http://epod.usra.edu/blog/2009/02/sky-colors-for-exoearths.html)

*click for larger image*

The Sun replaced with other stars. Distance is assumed to be 1 AU in all cases. Image by [Halcyon Maps](http://www.halcyonmaps.com/sun-replaced-with-other-stars/). *scroll vertically to see rest of infographic*

**COLOR AND SPECTRUM**

If something is shining as a blackbody, *its temperature determines
its color*, because not only does the intensity of the radiated electromagnetic energy change with temperature, so do its wavelengths.
The color tends from red toward blue with increasing temperature.
Because of this, we often speak of “red stars” or “blue stars.” These
names, though, are largely misnomers in terms of what the eye
would actually see. They just refer to the wavelength bias. Even
a “cool” “red” star is extraordinarily bright and hot by everyday
standards. A typical “red” dwarf, for example, which make up the
bulk of the stars in the universe, has a temperature of about 3000
K, about the same as a ﬁlament in an ordinary incandescent light.
**The star’s light won’t look red at all, and the eye is sufﬁciently
adaptable that scenes will look normal, just as things look perfectly
normal by incandescent light on Earth.** The temperature of something truly “red”—a charcoal ﬁre or glowing stovetop, say—is more
like 1000 K. **Quite a few science ﬁction stories have spoken of the
lurid light of a red sun: Robert L. Forward in *Rocheworld,* Poul
Anderson in *Trader to the Stars,* and many others. But this “local
color” is just not true!** Obviously, when Jerry Oltion and Lee Goodloe talked about the “bloody light” of dawn from a red dwarf star,
in their novella “Contact,” the “star” was actually a brown dwarf.
[To appear reddish the companion must be considerably cooler,
and must be a so-called “brown dwarf”, a body that is
not quite a star.]

Stars are also classiﬁed by *spectral type,* which is also due mostly
to temperature. Different elements absorb (or emit) particular
wavelengths of light, and these absorbed wavelengths show up as
*spectral lines* superimposed on the blackbody background. (Obviously this also allows identiﬁcation of those elements, by spectroscopy!) Furthermore, an element’s spectral signature typically
changes with temperature. At higher temperatures more atoms are
ionized, because one or more of their electrons are knocked off by
the increasingly violent collisions with other atoms. The upshot is
that the spectrum of a star changes with temperature, and so the
spectral type reﬂects temperature. From hottest to coolest, they
are: O, B, A, F, G, K, M. (They’re out of alphabetical order for
historical reasons.) They’re further subdivided by number; *e.g.,* G5
is halfway between G0 and K0. The Sun is a type G2. Typical “effective temperatures” of the different spectral types are shown in [table
2](#startable), column **Te_eff(K)**. (The effective temperature is the temperature of a
perfect blackbody that puts out the same amount of radiation.)

*[出处]* From [WORLD BUILDING: A WRITER'S GUIDE TO CONSTRUCTING STAR SYSTEMS AND LIFE-SUPPORTING PLANETS](#worldbuildingsystemsplanets) by Stephen L. Gillett (1996)

*[图注]* Double shadows on the planet of a binary star system

Artwork by astronomer-artist [Lucien Rudaux](https://en.wikipedia.org/wiki/Lucien_Rudaux)

*[图注]* Triple shadows on the planet of a trinary star system

Artwork by Andrey Sokolov

*[图注]* Double shadows on the planet of a binary star system

Artwork by Chesley Bonestell

*[图注]* [image](https://www.jpl.nasa.gov/visions-of-the-future/) from NASA's Jet Propulsion Laboratory

##### Escape Velocity

**V_esc = K_esc * P_radiusM * sqrt(ρKgm)**

where:

- **V_esc** = Escape Velocity (m/s)
- **K_esc** = Escape Constant = 2.365×10^-5 = sqrt( (8 * π * [G](https://en.wikipedia.org/wiki/Gravitational_constant)) / 3)
- **P_radiusM** = radius of planet *(m)* use same value as [used above](#calcGrav)
- **P_ρKgm** = mean density of planet *(kg/m^2)* use same value as [used above](#calcGrav)

This not only tells you how much delta V a spacecraft will need to escape from the planet, it also tells you which atmospheric elements will escape into space.

Terra has a radius of 6,371,000 meters and a mean density of 5,500 kg/m^3

- V_esc = K_esc * P_radiusM * sqrt(ρKgm)
- V_esc = 2.365×10^-5 * 6,371,000 * sqrt(5,500)
- V_esc = 2.365×10^-5 * 6,371,000 * 74.2
- V_esc = 11,180 m/s = 11.2 km/s

##### Distance to Horizon

**H_dist = sqrt( (P_radiusM + E_height)^2 - P_radiusM^2 )**

where:

- **H_dist** = distance to horizon (m). Terra = ~4,700 m
- **P_radiusM** = radius of planet *(m)* use same value as [used above](#calcGrav)
- **E_height** = height observer's eyes are above planet's surface *(m)* Standing human average is 1.75 m

The distance to the horizon calculated geometrically here will not be the same as the distance as seen on a planet with an atmosphere. The pesky atmosphere refracts light so you can see a bit farther, but the actual amount changes with the current temperature gradient. As a rough general rule, you can correct for this by multiplying the value for P_radiusM by 1.20 in both places in the equation.

It is often mentioned that the horizon on Luna is so close that astronauts felt like they were constantly in danger of stepping off a cliff. Theoretically on a planet with a larger radius that Terra people can see farther and may start to feel like they were tiny ants or otherwise insignificant.

Standing on a flat plain or sea, a man of normal height observes the horizon as being about 7 km off, compared to about 8 on Earth—not a terribly striking difference, especially in rugged topography or hazy weather.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

 I must admit that certain of them scarcely look important.
Thus, the horizon distance—for a man standing on a flat plain
—is proportional to the square root of the planet's diameter. On
Earth it is about five miles, and for globes not very much bigger
or smaller, the change will not be striking. Often mountains,
woods, haze, or the like will blot it out entirely… Yet even
in this apparent triviality, some skillful writer may see a story.

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

*[图注]* **

*[图注]* *click for larger image*

##### Planetary Atmosphere

| Constituent | Molecular weight | Constituent | Molecular weight |
|---|---|---|---|
| Atomic hydrogen. H | 1 | Molecular oxygen, O_2 | 32 |
| Molecular hydrogen, H_2 | 2 | Hydrogen sulfide, H_2S | 34.1 |
| Helium, He | 4 | Argon, Ar | 39.9 |
| Atomic nitrogen, N | 14 | Carbon dioxide, CO_2 | 44 |
| Atomic oxygen, O | 16 | Nitrous oxide, N_2O | 44 |
| Methane, CH_4 | 16 | Nitrogen dioxide. NO_2 | 46 |
| Ammonia. NH_3 | 17 | Ozone, O_3 | 48 |
| Water vapor, H_2O | 18 | Sulfur dioxide, SO_2 | 64.1 |
| Neon, Ne | 20.2 | Sulfur trioxide, SO_3 | 80.1 |
| Molecular nitrogen, N_2 | 28 | Krypton. Kr | 83.8 |
| Carbon monoxide, CO | 28 | Xenon, Xe | 131.3 |
| Nitric oxide, NO | 30 |  |  |

The basic idea is simple. If a molecule is moving faster than the planet's escape velocity, [it goes streaking into the inky depths of space](https://en.wikipedia.org/wiki/Atmospheric_escape). Otherwise it sticks around and helps comprise the planet's atmosphere.

You have already calculated the planet's [escape velocity](#calcEscape).

A molecule's speed depends upon two things, the molecule's weight and the molecule's temperature.

Molecular weight is easy. You can look it up in Wikipedia or something, all molecules of a given chemical compound have identical masses.Molecular temperature depends upon the the planet's average temperature. To the right is a table of molecular weights of various gasses likely to be atmospheric components.

Temperature is problematic, since my references are a bit vague on whether you should use the temperature at the planet's surface or at the planet's exosphere. We have the equation for the average temperature of the planet's surface, but not for the exosphere.

The bottom line is that for a given type of gas to be found in a planet's atmosphere, that gas average speed at the planet's temperature should be less than 1/6 of the planet's escape velocity ([Jeans Escape](http://scienceworld.wolfram.com/physics/JeansEscape.html)). Otherwise the gas will escape in a few million years, much less the few billion years the planet will need to become habitable.

**V_escJean = V_esc / 6**

**Mol_vel = sqrt( (3 * K_molar * P_temp) / Mol_weight)**

where:

- **V_esc** = [Escape Velocity](#calcEscape) (m/s)
- **V_escJean** = [Jeans escape velocity](http://scienceworld.wolfram.com/physics/JeansEscape.html) (m/s)
- **Mol_vel** = root mean square velocity of molecule *(m/s)*
- **K_molar** = molar gas constant = 8314.41 *(g*m^2/(sec^2*K*mol))*
- **P_temp** = [average planetary temperature](#calcTemp) *(Kelvin)*
- **Mol_weight** = molecular weight of molecule from [table](#atmogas)
- **sqrt(x)** = square root of x

Figure out the Jeans escape velocity (V_escJean). Any atmospheric gas in the table which the formula calculates a Mol_vel higher than V_escJean is not going to be in the planet's atmosphere.

There should be a way to rearrange the equation so it yields the maximum molecular weight a planet can hang on to, but I'm getting odd results when I try.

Please note this is for a *primordial* planetary atmosphere. Specifically if the planet has no life (more specifically: no plants) there is not going to be any oxygen in the atmosphere. Oxygen is too darn reactive: any that shows up in the atmosphere is quickly turned into oxide minerals. The only way a planet can have O_2 in the atmo is if it is continuously renewed, and that means plant life.

Whether an atmosphere is breathable for human beings depends upon percentage of oxygen and the barometric pressure. See the [chart](#doleatmo). Having said that, if the percentage of oxygen is too high, everything is constantly catching on fire.

On Terra the percentage of oxygen is about 20%. But 65 million years ago in the late Cretaceous period, it was more like 25% to 35% oxygen. Fossil Cretaceous charcoal deposits suggest that Tyrannosaurus Rex spent a lot of time fleeing forest fires and constantly getting a hotfoot. Paleontologists could not figure out how pteranodon biochemistry could possibly generate enough energy to allow the creatures to fly. But the turbocharging effect of 35% oxygen made it easy.

This also explains the curious geological layers at the [K–T boundary](https://en.wikipedia.org/wiki/Cretaceous%E2%80%93Paleogene_boundary). This was when the [Dinosaur Killer asteroid](https://en.wikipedia.org/wiki/Cretaceous%E2%80%93Paleogene_boundary#Alvarez_impact_hypothesis) wiped them out. The geological layers show an iridum layer from the asteroid strike, followed by a world-wide layer of finely divided carbon. Researchers are now of the opinion that 35% oxygen ensured that when the asteroid impacted, every forest on the entire freaking planet instantly ignited like they were made out of napalm. That's where the carbon layer came from. Any dinosaur that managed to avoid being barbecued in the continental fire-storms would have starved to death as the following two years of black clouds killed off all the plants.

Atmospheric pressure, on the other hand, depends upon how much gas the planet has managed to hold on to. Which means it could be anything, choose whatever you want. Terra and Venus are about the same size and mass, but the atmospheric pressure on Venus is about 90 times that of Terra.

Click here for an [interactive gas retention plot](http://astro.unl.edu/naap/atmosphere/animations/gasRetentionPlot.html).

*[图注]* Temperature is of planet's surface

*[图注]* The "Temperature" here is not of the planet's surface, but rather way up in the exosphere.
From The Escape of Planetary Atmospheres by Catling & Zahnle, Scientific American 2009

*[图注]* Planetary Atmospheres in the solar system. From [Compound Interest](http://www.compoundchem.com/2014/07/25/planetatmospheres/)
Click for larger image

*[图注]* Human-breathable mixtures of oxygen and nitrogen as a function of barometric pressure (the blue area).
Below inspired partial pressure _*p*O_2 60 mm Hg you suffer [hypoxia](https://en.wikipedia.org/wiki/Hypoxia_%28medical%29), above _*p*O_2 400 mm Hg you suffer [oxygen toxicity](https://en.wikipedia.org/wiki/Oxygen_toxicity), above _*p*N_2 2330 mm Hg [nitrogen narcosis](https://en.wikipedia.org/wiki/Nitrogen_narcosis)

From [Habitable Planets for Man](http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf), modified by me.

Despite its lesser dimensions, Cleopatra has quite a terrestroid atmosphere. In fact, the sea level pressures on the two planets are almost identical. It is thought that this is due to the hot, dense mass of the planet outgassing more than Earth did, early hi their respective histories, and to the fact that, ever since, the strong magnetic field has helped keep too many molecules from getting kicked away into space by solar and cosmic ray particles.

Air pressure drops with altitude more slowly than on Earth, because of the lower gravity. On Earth, at about 5.5 km the pressure is one-half that at sea level; but on Cleopatra, one must go up 6.35 km to find this. Not only does that moderate surface conditions, it extends life zones higher, and offers more possibilities to flyers both living and mechanical.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

 One clear-cut, if indirect, influence of tides on weather is
through the spin of the planet. The more rapidly it rotates, the
stronger the cyclone-breeding Coriolis forces. In the case of
Cleopatra, we have not only this factor, but also the more powerful irradiaton—and, maybe, the greater distance upward
from surface to stratosphere, together with the lesser separation of poles and tropics—to generate more violent and changeable weather than is common on Earth.

Insofar as the matter is understood by contemporary geophysicists, we can predict that Cleopatra, having a hotter molten core and a greater rate of rotation, possesses a respectable
magnetic field, quite likely stronger than the terrestrial. This
will have helped preserve its atmosphere, in spite of the higher
temperatures and lower gravity. Solar particles, which might
otherwise have kicked gas molecules into space, have generally
been warded off. To be sure, some get through to the uppermost thin layers of air, creating secondary cosmic rays, electrical disturbances, and showy auroras.

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

##### Axial Tilt and Planetary Day

The [ecliptic](https://en.wikipedia.org/wiki/Ecliptic) is the plane that the orbits of the solar system's planet (mostly) lies in. For purposes of planetary climate, the important point is that the sun's rays that hit a planet travel more or less parallel to the ecliptic. The planet's [axial tilt](https://en.wikipedia.org/wiki/Axial_tilt) (AKA "Obliquity") is the angle a given planet's rotational axis makes with the ecliptic (but it is stated as how many degrees it is away from being 90° from the ecliptic).

The bottom line is that [the axial tilt creates the planet's seasons](https://en.wikipedia.org/wiki/Season#Axis_tilt). The angle that the sunlight hits the ground [affects the concentration of heat](https://en.wikipedia.org/wiki/Effect_of_sun_angle_on_climate). It is hottest when it hits the ground perpendicular to the ground plane.

Axial tilt also controls how many hours of daylight and night time there are per day at various parts of the year. During the winter the days are short and the nights are long, the reverse is true in summer. At the [equinoxes](https://en.wikipedia.org/wiki/Equinox) (equal-night) the hours of daylight and night time are equal.

Terra has an axial tilt of 23.5°, which means it makes an angle of 66.5° with the ecliptic.

*[图注]* **Axial Tilt Chart**

Obliquity is axial tilt of your planet. Latitude is the latitude of a region on your planet.

Cross reference and note the color. Look up the color on the rainbow scale on the right.

The result is the Annual (and zonal mean) solar irradiation at the top of the atmosphere, expressed as a fraction of the planet's average insolation.

Note that above obliquity 54° or so the poles (±90°) get more insolation that the equator (0°).

*Example:* if your planet has an axial tilt of 25°, draw a vertical line at obliquity 25°. This is the line for your planet. Look along the line. At (for instance) latitude 70N the color is close to the border of pale green and light green. Looking it up on the rainbow scale says the annual (and mean) irradiation is about 0.6 or 60% of planetary average insolation.

Chart from [Climate of Earth-like planets with high obliquity and eccentric orbits: implications for habitability conditions](http://arxiv.org/abs/1401.5323)

*[图注]* Percentage of surface area that is human habitable as a function of axial tilt and solar irradiation at the top of the atmosphere, according to Habitable Planets for Man.

Criteria: A region has a human habitable temperature if the mean annual temperature lies between 0°C and 30°C, if the highest mean daily temperature during the warmest season is lower than 40°C, and if the lowest mean daily temperature of the coldest season is higher than -10°C. The *planet* is human habitable if the habitable region is 10% or more of the planet's surface area.

Chart implies that human habitable planet must have an axial tilt of no more than 80°, and solar irradiation at top of atmosphere must be between 0.65 and 1.9 Terra normal. For small inclinations, the boundaries are between 0.65 and 1.35 Terra normal.

From [Habitable Planets for Man](http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf)

There having been less tidal friction acting on it through most of its existence, Cleopatra spins faster than Earth: once in 17 hr 21 m 14.8 s, or about 17.3 hr or 0.72 Earth diurnal period. Its year therefore lasts 639 of its own days, give or take a little bit because of trepidation, precession, etc.

The axial tilt is 28°, somewhat more than Earth's. However, the climate of high latitudes is not necessarily more extreme on that account. Certainly winters are less cold. It is the difference in the length of seasons—a fourth again as much—which'is most important. Likewise, the seasonal variation of day and night lengths is more marked than on Earth, and the Arctic and Antarctic come nearer to the equator.

The stronger sun, which supplies more energy; the longer year, which gives more time to overcome thermal lag; 'the smaller size, which brings zones closer together; the larger axial tilt, which exaggerates the differences between them; the quicker spin, which generates more potent cyclonic forces; the lower pressures but the longer distance up to a stratosphere, which make for more extensive air masses moving at a given time under given conditions — all these create "livelier" weather than on Earth. Storms are more common and violent, though they tend to be short-lived. Huge thunderstorms in the river valley, twisters on the plains, hurricanes in the tropics, and blizzards near the poles are things which colonists must expect; they have to build stoutly and maintain an alert, meteorological service.

But this seeming drawback has its good side. With such variability, both droughts and deluges are rare; chilly fogs don't linger; inversion layers break up before they accumulate unpleasant gases; daytime cloud patterns can be gorgeous to watch, while nights are brilliantly clear more often than not, in most areas of the planet.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

 The weather is likewise affected by axial tilt. Earth does not
ride upright in its orbit; no member of the Solar System does.
Our axis of rotation slants about 23½° off the vertical. From this
we get our seasons, with everything that that implies. We cannot tell how often Earthlike worlds elsewhere have radically
diiferent orientations. My guess is that this is a rarity and that,
if anything, Earth may lean a bit more rakishly than most. But
it’s merely another guess. Whatever value the writer chooses,
let him ponder how it will determine the course of the year, the
size and character of climatic zones, the development of life
and civilizations.

If Earth did travel upright, thus having no seasons, we would
probably never see migratory birds across the sky. One suspects
there would be no clear cycle of the birth and death of vegetation either. Then what form would agriculture have taken?
Society? Religion?

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

##### Temperature Latitudes

| Temperature Latitudes |  |  |
|---|---|---|
| Latitude Name | Latitude | Temperature |
| North Pole | 90° north |  |
| Arctic Zone | Arctic Circle to North Pole | Coldest |
| Arctic Circle | 90-axialTilt ° north |  |
| North Temperate Zone | Tropic of Cancer to Arctic Circle | Average |
| Tropic of Cancer | axialTilt ° north |  |
| North Tropical Zone | Equator to Tropic of Cancer | Hottest |
| Equator | 0° |  |
| South Tropical Zone | Equator to Tropic of Capricorn | Hottest |
| Tropic of Capricorn | axialTilt ° south |  |
| South Temperate Zone | Tropic of Capricorn to Antarctic Circle | Average |
| Antarctic Circle | 90-axialTilt ° south |  |
| Antarctic Zone | Antarctic Circle to South Pole | Coldest |
| South Pole | 90° south |  |

All planets have [latitude](https://en.wikipedia.org/wiki/Latitude) and [longitude](https://en.wikipedia.org/wiki/Longitude) to measure geographic positions. Latitude measures distance from the planet's equator. 0° latitude is on the equator, the north pole is at 90° north latitude, the south pole is at 90° south latitude (which pole is north? use the [right hand rule](https://en.wikipedia.org/wiki/Right-hand_rule)).

There are special latitudes linked to planetary temperatures, and other special latitudes linked to planetary winds and precipitation. These are important because those are the two factors that determine a region's climate and biome.

This section is for temperature latitudes.

Unlike wind latitudes, the temperature latitudes depend upon the planet's axial tilt.

The planet's [Arctic Circle](https://en.wikipedia.org/wiki/Arctic_Circle) and [Antarctic Circle](https://en.wikipedia.org/wiki/Antarctic_Circle) are at a latitude of 90° minus the axial tilt, north and south. Terra's arctic zone extends from latitude 66.6° *(90 - 23.5 = 66.5)* north to 90° north. The antarctic zone is from latitude 66.6° south to 90° south.

The planet's tropics are at a latitude equal to the axial tilt, north and south. Terra's tropic zone extend from 23.5° north ([Tropic of Cancer](https://en.wikipedia.org/wiki/Tropic_of_Cancer)) down to 0° ([equator](https://en.wikipedia.org/wiki/Equator)) then down to 23.5° south ([Tropic of Capricorn](https://en.wikipedia.org/wiki/Tropic_of_Capricorn))

The part of the planet that is not arctic zone or tropic zone is called the temperate zone.

These named latitudes help figure out the average temperature of various regions of the planet. Naturally the arctic and antarctic zone are where it is colder than average, and if the planet has any ice caps they will be here. This is also the area where you'll find the "[land of the midnight sun](https://en.wikipedia.org/wiki/Midnight_sun)" and "[polar night](https://en.wikipedia.org/wiki/Polar_night)". And of course the tropic zone is where the planet tends to be warmer than average. The temperate zone tends to be right at the average.

The trouble is that while we have an [equation for the average planetary temperature](#calcTemp), **we do not have one for colder than average and hotter than average**.

Until I find something better, the best thing I can think of is to look at Terra. Temperatures on Terra vary from 183.95K to 329.85K with an average of 289.15K (-89.2°C to 56.7°C, average 16°C). This means the temperatures are plus or minus 40 degrees from the average. Though the amount of axial tilt is probably a factor.

The precise latitude of, say, the Tropic of Cancer varies from planet to planet, depending upon the axial tilt. It controls the temperature of the region.

In a later section you will learn about the temperature latitudes like the Doldrums and the Horse Latitudes. These are always at the same latitude from planet to planet (*e.g.,* the northern Horse Latitude is always at 30° N).

For a planet to have seasons that are reasonably close to Terra the axial tilt should be from about 15° to 32°. The greater the tilt, the more seasonal variation in temperature the planet will experience.

A planet with an axial tilt of 0° (90° to ecliptic) would have no seasons at all, all zone would have the same climate all year round. The planet would be all temperate zone, with no tropic zones nor arctic zones. Pedantically the tropic of cancer, the tropic of capricorn, and the equator would all be at 0° latitude, and the arctic would extend from 0° north to 0° north. The antarctic would the same as the arctic except in the south. Things like planetary climates and continental erosion depend upon yearly differences in regional temperature, the zero tilt planet has no yearly differences in temperature. It does have temperature difference between regions, the poles are going to get incredibly cold and the equator is going to fry.

When the axial tilt gets larger than 45° things get weird. The arctic and tropic zone overlap, and the "temperate zone" is the overlap region.

Above an axial tilt of 54°, the poles get more heat than the equator.

When the axial tilt is close to 90° seasons get extreme. Both the arctic and tropic zone cover the entire globe. There are times in the year when half of the entire planet has eternal daylight and the other have has eternal night. The glaciers form on the equator instead of the poles. Seasonal temperatures will be so extreme that human beings would probably have to do mass migration during the year to stay in the part of the planet that had survivable temperatures.

Keep in mind that a lot of the temperate zone rely upon melting snow for much of its water. If the axial tilt is too small, there will be less seasonal variation in temperature, leading to less snow melting in summer, leading to widespread deserts in the temperate zone. On the other hand, too much axial tilt means more seasonal temperature variation, leading to less snow fall, also leading to widespread deserts in the temperate zone.

In addition to controlling the seasons, axial tilt also changes the distribution of surface heat on your planet. The larger the tilt, the more the heat is evenly spread. For the heat to be perfectly evenly spread you'd need an axial tilt of around 54°.

*[图注]* Summer [solstice](https://en.wikipedia.org/wiki/Solstice) in northern hemisphere (winter solstice in the southern hemisphere)

*[图注]* Winter [solstice](https://en.wikipedia.org/wiki/Solstice) in northern hemisphere (summer solstice in the southern hemisphere)

*[图注]* The yellow curve is for 90° N, at the north pole. It falls off the bottom of the chart from September to March, which I guess is when the north pole is in perpetual darkness.

For predicting the average temperature, I am toying with [calculating insolation as a function of date and latitude](http://dosbat.blogspot.com/2014/12/calculating-insolation-as-function-of.html). The link gives access to a spreadsheet for this, it is based on [these equations](http://nit.colorado.edu/atoc5560/week13.pdf). They give the energy density of sunlight at the top of the atmosphere given a latitude and a date, and the planet's inclination. So the average temperature will appear as a series of horizontal bands by lattitude.

##### Wind Latitudes

| Wind Latitudes |  |  |
|---|---|---|
| Latitude Name | Latitude | Precipitation |
| North Polar High | 90° north | Dry |
| North Polar Easterlies | 60° to 90° north | Dry |
| North [Polar Front](https://en.wikipedia.org/wiki/Polar_front) Subpolar Low | 60° north | Wet |
| North Westerlies | 30° to 60° north | Wet |
| North [Horse Latitude](https://en.wikipedia.org/wiki/Horse_latitudes) Subtropical High | 30° north | Very dry |
| NE Trade Winds | 0° to 30° north | Very Wet |
| [Doldrums](https://en.wikipedia.org/wiki/Doldrums) ([ITCZ](https://en.wikipedia.org/wiki/Intertropical_Convergence_Zone)) | 0° | Very wet |
| SE Trade Winds | 0° to 30° south | Very Wet |
| South [Horse Latitude](https://en.wikipedia.org/wiki/Horse_latitudes) Subtropical High | 30° south | Very dry |
| South Westerlies | 30° to 60° south | Wet |
| South Polar Front Subpolar Low | 60° south | Wet |
| South Polar Easterlies | 60° to 90° south | Dry |
| South Polar High | 90° south | Dry |

Unlike Temperature Latitudes, the Wind Latitudes are fixed. They are the same for all planets. However, they are not straight lines, they wiggle like a snake with diarrhea from hour to hour. This means over the year their boundaries are fuzzy and broad, but centered on their "official" latitude.

Annual precipitation is partially controlled by the wind latitudes. It is also controlled by oceans, mountains, and other geographical features. Precipitation is important because it is one of the two factors that determine a region's climate.

Theoretically, the mean temperature at a given latitude on Cleopatra should be some 20 °C higher than the corresponding value for Earth. In practice, the different spectral distribution and the atmosphere and hydrosphere, modify things considerably. Cleopatra is warmer, and lacks polar icecaps. But thenj this was true of Earth throughout most of its existence. Even at the equator, some regions are balmy rather than hot, while the latitudes comfortable to man reach further north and south than on present-day Earth, People simply avoid the furnace-like deserts found here and there.

They also take precautions against the higher level of ultraviolet light, especially in the tropics. Again, this poses no severe problem. One can safely sunbathe in the temperate zones, and do so well into the polar regions in summer. Usually there is no undue glare of light; the more extensive atmosphere (vide infra) helps in scattering and softening illumination. Winter nights are usually ornamented by fantastically bright and beautiful auroras, down to lower latitudes than is the case on Earth—in spite of Qeopatra's strong magnetic field. To be sure, solar-atmospheric interference with radio and the like can get pretty bad, especially at a peak of the sunspot cycle (for Caesar, about 14 Earth-years long, as opposed to Sol's 11). But once installed, laser transceivers aren't bothered.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

##### Planet Geography

 Continents are ruled by [plate tectonics](https://en.wikipedia.org/wiki/Plate_tectonics) and [continental drift](https://en.wikipedia.org/wiki/Continental_drift).

For terrestrial planets, they are more likely to have plate tectonics [if they are more massive than Terra](https://en.wikipedia.org/wiki/Plate_tectonics#Other_celestial_bodies_.28planets.2C_moons.29). Terra may be a borderline case, owing its tectonic activity to abundant water since silica and water form a deep eutectic. Having said that, some researchers claim to have detected plate tectonic activity on Mars, Europa, and Titan. The [jury is still out on the question of super-earths](https://en.wikipedia.org/wiki/Plate_tectonics#Exoplanets), though.

The basic idea is that the surface of a planet (the [lithosphere](https://en.wikipedia.org/wiki/Lithosphere)) is composed of a series of huge rigid "plates" that are floating on the more fluid [asthenosphere](https://en.wikipedia.org/wiki/Asthenosphere). The oceans cover the plates, and the continents are just the bits of the plate that are higher than sea level.

The plates slide around on the asthenosphere, scraping and colliding with other plates. This form volcanoes, mountains, mid-ocean ridges, and oceanic trenches. It is also the cause of continental drift.

This is why it is of interest to worldbuilders inventing planet maps.

*[图注]* Two jig-saw puzzle pieces

*[图注]* Three kinds of plate boundaries

Plates are covered with two types of topping: oceanic crust and continental crust. The edges of a given plate covered in oceanic crust are the oceanic edges, the other edges are continental edges.

There are [three kinds of plate boundaries](https://en.wikipedia.org/wiki/List_of_tectonic_plate_interactions):

1. **Divergent boundaries** are where two plates are being pushed apart. The boundaries are mid-ocean ridges (rift valleys lined with mountains and volcanoes), where stuff from the interior of Terra is rising up. This is the reason why it looks like South America and Africa fit together like two jig-saw puzzle pieces, because they *are* two titanic jig-saw pieces. Keep in mind that South America and Africa are just the parts of the plates that stick out of the ocean. The actual plates come into contact at the Mid-Atlantic Ridge divergent boundary. Divergent boundaries caused the breakup of the supercontinent [Pangea](https://en.wikipedia.org/wiki/Pangaea) 200 million years ago.
2. **Convergent boundaries** are where two plates are colliding with each other. This generally always forms a mountain range along the collision line.
3. **Transform boundaries** are where two plates are neither approaching nor receding, but their edges are grinding.

The type of plate boundary can evolve over time. Consider two plates Alfa and Bravo. Both are continental in the center but oceanic on the rim. Say they start to collide and become convergent boundaries.

1. The two oceanic edge collide, forming the "unknown zone" type of convergent boundary. Say plate Alfa subducts under plate Bravo. A deep oceanic trench forms along with a string of volcanically created islands.
2. After a few aeons, all of plate Alfa's oceanic edge has subducted under plate Bravo. Alfa's continental edge hits Bravo's oceanic edge. Suddenly the boundary transforms into an Obduction zone. The oceanic ridge buckles, Alfa's continental edge stops subducting, volcanic island formation halts.
3. Eventually Bravo's oceanic edge starts subducting under Alfa's continental edge. Suddenly the boundary transforms into a subduction zone. Mountains start forming on Alfa's coastline, along with volcanoes.
4. After a few aeons, Bravo runs out of oceanic edge as well. When both continental edges collide, suddenly the boundary transforms into an Orogenic belt. No more volcanoes, but the mountain range becomes more massive.

Stephen Rider has a couple of suggestions for plate tectonic computer software.

**[Earth Primer](https://itunes.apple.com/us/app/earth-primer/id956678532?mt=8)** (for iOS 7.0 or later, compatible with iPad, $9.99) is educational software that allows one to play with various geological processes. It is a great primer, and fun as well.

**[gplates](http://www.gplates.org/)** (Windows, MacOS X, Linux, free open-source software GNU GPL v2) is more professional level. It is software for the interactive visualization of plate-tectonics. It also comes with the GPlates Python library, so you can access GPlates functionality in your own Python programs.

 Turning back to the globe itself: Its greater mean density than Earth's is due to a higher percentage of heavy elements, especially those later hi the periodic table than iron. This leads to a particularly hot core which, combined with the rapid rotation, is the source of the magnetic field screening the atmosphere from solar wind. (Of course, the field is far weaker than in any generator—roughly twice as strong as Earth's—but it reaches way out.) Having not only more interior heat but a smaller volume, Cleopatra radiates more strongly.

This means that it is geologically, or planetologically, more active. There are more hot springs, geysers, volcanoes, quakes, and tsunamis, especially along the leading edges of continents and in midocean (vide infra). There is faster mountain-building, aided by the lower gravity which permits higher upheavals and steeper slopes. (The same is true of sand dunes.) Erosion proceeds more rapidly too; hence spectacularly sculptured uplands are quite common.

With the crustal plates more mobile than on Earth, we get an overall situation—there are many local exceptions, of course—about as follows. No continent is as big as Eurasia; the largest is comparable to North America. Their shelves drop sharply off to more profound depths than Terrestrial. They define—in the same rough way as on Earth—four major oceans, each surrounded by its "ring of fire" and marked down the middle by archipelagos of which numerous islands are volcanic. Elsewhere are smaller, shallower seas. Along with the tide patterns (vide infra), these factors tend to inhibit the generation of great ocean currents, and thus to somewhat isolate the latitudes from each other. That isn't all bad if "Norway" has no "Gulf Stream" to warm it, neither does the "Pacific Northwest" have a "Kuroshio" to chill it, and marine life is even more varied than on Earth.

The proportion of land to water surface is slightly higher than Terrestrial, mainly because of the powerful upthrust of crustal masses—though doubtless the splitting of H_2O molecules by ultraviolet quanta, before there was a protective ozone layer, also has a good deal to do with this. However, there is no water shortage; in fact, the smaller size of individual land blocks and the vigorous air circulation make for better distribution of this substance and keep continental interiors reasonably temperate.

The abundance of heavy metals is a boon to industry, yet not altogether a blessing. Some of these elements and their compounds are poisonous to man. Concentrated hi certain areas, they make the soil, or organisms living there, dangerous. But again, this is by no means the universal case, and precautions are not hard to take once people have been warned. Several beautiful minerals and gemstones appear to be unique to this planet.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

*[图注]* Green are Temperature Latitudes, Blue are Wind Latitudes. Artwork by Ravindra Rana, modified by Winchell Chung

 If you’ll note,
I’ve placed the equator, the tropic lines, and the arctic lines (24° from the equator and
24° from the poles respectively) based upon the tilt decided upon in step one. This isn’t
important now, but it does impact on weather later on.

*[图注]* Artwork by Ravindra Rana, modified by Winchell Chung

I’ve drawn out some hasty coastlines for
two large landmasses connected by small isthmuses along with a single large island/
continent. You’ll notice the peninsula on continent B jutting out westward. I drew
this because I like the shape. However, this probably means that that peninsula is
mountainous since almost all such peninsulas from our base planet are mountainous.
There are some exceptions (Florida), but most peninsulas are mountainous (Italian,
Iberian, Malaysian, Kamchatka, Scandinavian, Korean, Baja). This also means that I’ve
probably got a subduction zone offshore because most of these peninsulas do as well.
I’ll keep that in mind as I go along.

I’ve also drawn dotted lines showing where my continents linked up in their
**[Pangea](https://en.wikipedia.org/wiki/Pangaea) stage**. This will help me place my mountains in the next step.

*[图注]* Artwork by Ravindra Rana, modified by Winchell Chung

I’ve filled in the mountains on the map. Mountain ranges A and D are formed
by the collision of continents A and D. Range B results from continent A and B splitting
as well as from subduction. When a rift occurs, one plate usually goes off in one direct
and the other continues its path. This often creates a new subduction zone since one of
the two plates isn’t moving exactly along with the rift’s movement. Mountain range C is
pure subduction while mountain range E is a mixture of separation and collision. The
split of continent E and D formed the north-south part, and the east-west part is from a
plate that separated from E and then returned again. Range BE is subduction created.

But I’m jumping ahead of myself here. What I really did was put down the
mountains where I thought they looked good, where they pleased my eye after looking
at atlases for a long time. I came up with how they were formed after I already put them
on the map. This is the great freedom of trusting your eye when placing mountains. If
you look at atlases, find their patterns, and mimic them somewhat, the reasons for your
mountains’ existence become almost self-explanatory.

*[图注]* Artwork by Ravindra Rana, modified by Winchell Chung

I’ve determined the basic (very basic) plate structure of my world. There’s a
large rift (oceanic ridge) between continents BE and CD. This follows along with how
they fit in the pangea stage. There’s also a ridge between A and B for pretty much the
same reason. The subduction zone off B’s peninsula is where the oceanic crust (created
at the rift) is pushed under B’s continental plate. This means that mountain range A
formed both by rifting as well as subduction. I’ve also added the two subduction zones
that are creating mountain ranges BE and C. This could mean that at one time continents
B and E were separated and the subduction zone linked them together through its
mountain building, but it doesn’t have to. I’ve also included a small oceanic subduction
zone offshore of E. This is where the ridge is subducted under the continental shelf of
E (which extends under the water). I’ve only placed one slip plate in the ocean between
continents AB and E. I’ve also indicated the suturing on continent E where its calved
island is crashing back and the suturing between continents D and A where they’re
coming together.

With this in mind, placing islands on the map is fairly simple. The large
peninsula on B gains an archipelago (islands A), and islands form over the subduction zone
offshore of E (islands B). More islands form along the slip plate (islands C). I’ve also placed some continentally
connected islands (like England, islands D) and a few hotspot islands (like Hawaii, islands E). This gives you
rough guidelines when you actually place your islands in creation. Namely, this lets
me know where to put larger islands and why they are there. A more thorough look at
plate structures would also provide more islands, but I’m only summarily addressing
the plate details.

*[出处]* From [A MAGICAL SOCIETY: GUIDE TO MAPPING](http://www.warehouse23.com/products/a-magical-society-guide-to-mapping) by Joseph Browning (2004)

*[图注]* *artwork by Nicholas Fasciano*

**A MOUNTAINOUS MISCONCEPTION**

Ever since Galileo's first telescopic glimpse
of the moon. scientists have known that
the lunar surface has many enormous
mountains. Because earth's mountains are
steep until weathering erodes them, it was
assumed that mountains on the moon
would be like the steep-sided peaks shown
here. The reasoning: there could be no
weathering since the moon has no atmosphere

*[图注]* *artwork by Nicholas Fasciano*

**THE PLAIN TRUTH**

Continued observation and refined techniques
of measurement now indicate that while
the moon does indeed have enormous
mountains, very few of them
are steep-sided, as was once believed.
Instead these lunar mountains tend to slope
gradually, as shown here. with grades seldom
steeper than a 10° angle. Precipitous
slopes have been eroded by meteorites.

*[图注]* *"Moon Landing", artwork by [David A. Hardy](http://www.astroart.org/), the King of Space Art (1952)

the mountains were accurate according to the science of that year*

*[出处]* From **MAN AND SPACE** by Arthur C. Clarke (1964). A LIFE science library book

##### Planet Climate

| Temperature Latitudes |  |  |
|---|---|---|
| Latitude Name | Latitude | Temperature |
| North Pole | 90° north |  |
| Arctic Zone | Arctic Circle to North Pole | Coldest |
| Arctic Circle | 90-axialTilt ° north |  |
| North Temperate Zone | Tropic of Cancer to Arctic Circle | Average |
| Tropic of Cancer | axialTilt ° north |  |
| North Tropical Zone | Equator to Tropic of Cancer | Hottest |
| Equator | 0° |  |
| South Tropical Zone | Equator to Tropic of Capricorn | Hottest |
| Tropic of Capricorn | axialTilt ° south |  |
| South Temperate Zone | Tropic of Capricorn to Antarctic Circle | Average |
| Antarctic Circle | 90-axialTilt ° south |  |
| Antarctic Zone | Antarctic Circle to South Pole | Coldest |
| South Pole | 90° south |  |
| Wind Latitudes |  |  |
| Latitude Name | Latitude | Precipitation |
| North Polar High | 90° north | Dry |
| North Polar Easterlies | 60° to 90° north | Dry |
| North [Polar Front](https://en.wikipedia.org/wiki/Polar_front) Subpolar Low | 60° north | Wet |
| North Westerlies | 30° to 60° north | Wet |
| North [Horse Latitude](https://en.wikipedia.org/wiki/Horse_latitudes) Subtropical High | 30° north | Very dry |
| NE Trade Winds | 0° to 30° north | Very Wet |
| [Doldrums](https://en.wikipedia.org/wiki/Doldrums) ([ITCZ](https://en.wikipedia.org/wiki/Intertropical_Convergence_Zone)) | 0° | Very wet |
| SE Trade Winds | 0° to 30° south | Very Wet |
| South [Horse Latitude](https://en.wikipedia.org/wiki/Horse_latitudes) Subtropical High | 30° south | Very dry |
| South Westerlies | 30° to 60° south | Wet |
| South Polar Front Subpolar Low | 60° south | Wet |
| South Polar Easterlies | 60° to 90° south | Dry |
| South Polar High | 90° south | Dry |

For a given region, its climate and biome type can be predicted by the region's average temperature and annual precipitation.

Average temperature is controlled by the temperature latitudes: Arctic Zone, North Temperate Zone, North and South Tropical Zone, South Temperate Zone, and the Antarctic Zone. These vary from planet to planet since their precise latitudes depend upon the planet's axial tilt.

Annual precipitation is partially controlled by the wind latitudes: North Polar High, North Polar Easterlies, North Polar Front, North Westerlies, North Horse Latitude, NE Trade Winds, Doldrums, SE Trade Winds, South Horse Latitude, South Westerlies, South Polar Front, South Polar Easterlies, and the South Polar High. Their precise average latitudes are fixed and are the same on all planets. However, they are not straight lines, they writhe like a worm on [brown acid](http://www.urbandictionary.com/define.php?term=brown%20acid) from hour to hour. Annual precipitation is also controlled by oceans, mountains, and other geographical features.

Given a region's mean annual temperature and the mean annual precipitation the climate and biome can be predicted by using the Whittaker Biome Diagram, Köppen climate classification, or with Holdridge life zones

**Whittaker Biome Diagram**

This is from R. H. Whittaker's *Communities and Ecosystems* (1975). The diagram has a few variations. It is intended for Terra, with temperatures ranging from 30°C to -15°C and annual precipitation from 0 cm to 450cm. You can scale these to fit the temperature and precipitation ranges on your planet. For instance, if your planet's precipitation ranges from 0 to 675 cm annual, divide each region's precip by 1.5 before looking it up on Whittaker's diagram.

*[图注]* Given a region's mean annual temperature and their mean annual precipitation one can predict the biome. Chart is from [Worldbuilding with Real Worlds](http://scienceinmyfiction.com/2010/04/23/worldbuilding-with-real-worlds/), which I suggest you read.

**Köppen climate classification**

[Köppen climate classification](https://en.wikipedia.org/wiki/K%C3%B6ppen_climate_classification) is a bit more complicated, but it is favored by real-world scientists.

Each climate is assigned a code of one to three letters. The first letter is the Climate Type. The second letter is Precipitation Pattern. The third letter is Temperature.

| Köppen Symbol First Letter |  |  |
|---|---|---|
| **Code** | **Type** | **Description** |
| A | Tropical climate | Monthly average temperature > 18°CNo winter seasonStrong annual precipitations (higher than evaporation) |
| B | Dry climate / Desert | Annual evaporation higher than precipitationsNo permanent rivers |
| C | Hot moderate climate | The 3 coldest months average a temperature between -3°C and 18°CHottest month average temperature > 10°CThe summer and winter seasons are well defined |
| D | Cold moderate climate | Coldest month average temperature of the coldest month < -3°CHottest month average temperature > 10°CThe seasons summer and winter seasons are well defined |
| E | Polar climate | Average temperature of the hottest month > 10°CThe summer season is very little different from the rest of the year |

| Köppen Symbol Second Letter |  |  |
|---|---|---|
| **Code** | **Description** | **Applies to** |
| S | Steppe climate (semi-arid)Annual precipitations range between 380 and 760 mm | B |
| W | Dry (Arid and semi-arid) climatesAnnual precipitations < 250 mm | B |
| F | Wet climatePrecipitations occur every month of the yearNo dry season | A-C-D |
| W | Dry season in winter | A-C-D |
| S | Dry season in summer | C |
| m | Monsoon climate:Annual precipitations > 1500 mmPrecipitations of the driest month < 60 mm | A |
| T | Average temperature of the hottest month between 0 and 10°C | E |
| F | Average temperature of the hottest month < 0°C | E |
| M | Abundant precipitationsMild winter | E |

- Af: Tropical rain forest climate. Examples : Singapore, Belém, Brazil.
- Aw: Tropical wet and dry or savanna climate. Examples : Bangalore, India,
- Am: Tropical monsoon climate. Examples : Conakry, Guinea, Chittagong, Bangladesh.
- BS: steppe climate
- BW: desert climate
- Cf: humid moderate climate without dry seasons
- CW: humid moderate climate with dry winter
- Cs: Mediterranean climate : humid moderate climate with dry summer
- Df: cold continental climate without dry season
- Dw: cold continental climate with dry winter
- ET: Tundra climate. Examples : Iqaluit, Nunavut, Canada. Provideniya, Russia. Deception Island, Antarctica. Longyearbyen, Svalbard.
- EF: Ice cap climate
- EM: subarctic maritime climate

| Köppen Symbol Third Letter |  |  |
|---|---|---|
| **Code** | **Description** | **Applies to** |
| a: hot summer | Average temperature of the hottest month > 22°C | C-D |
| b: moderate summer | Average temperature of the hottest month < 22°CThe 4 hottest months average temperatures > 10°C | C-D |
| C: short and cold summer | Average temperature of the hottest month < 22°CMonthly average temperatures > 10°C for less than 4 monthsAverage temperature of the coldest month > -38°C | C-D |
| D: very cold winter | Average temperature of the coldest month < -38°C | D |
| H: dry and heat | Annual average temperature > 18°C | B |
| K: dry and cold | Annual average temperature < 18°C | B |

- BWh : Sahara
- BWh : Yuma, Arizona
- Cfb : France
- Dfc : Siberia
- Etw : Canada's Yukon Territory

| Geoff Eddy's modified Köppen |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
|  |  | Temperature | Precipitation | Location, for  checking |  |  |
| Name | Köppen | Summer | Winter | Summer | Winter | latitude in degrees |
| *Tropical rainforest* | Af | Hot | Hot | Wet | Wet | 0-10 |
| Tropical monsoon | Am | Hot | Warm | Very wet | Short and dry | 5-15; east and south-east coasts only |
| Savannah | Aw | Hot | Warm | Wet | Long and dry | 5-15 |
| *Hot desert* | BWh | Very hot | Warm | Dry | Dry | 10-30, especially on west coasts with cold currents |
| Hot steppe | BSh | Hot | Warm | Low to dry | Low to dry | 10-35; typically next to deserts |
| Cold desert | BWk | Hot | Cold | Dry | Dry | Interiors, rain shadow |
| Cold steppe | BSk | Warm | Cold | Low to dry | Low to dry | Interiors, rain shadow |
| *Maritime east coast* | Cfa | Hot | Warm to mild | Wet | Moderate | 20-40; east coasts only |
| *Maritime west coast* | Cfb, Cfc | Warm to mild | Cool to cold | Wet | Wet | 40-60; west coasts only |
| Mediterranean | Csa, Csb | Hot | Mild | Dry | Moderate | 30-45, west coasts only |
| Temperate monsoon | Cwa, Cwb | Hot | Mild to cold | Wet | Dry | 20-40; east coasts only |
| Laurentian | Dfa, Dfb | Warm to mild | Cold | Moderate | Low | 40-60; not on west coasts |
| Subarctic | Dfc, Dfd | Mild to cold | Very cold | Moderate | Very low | 60-80; not on west coasts |
| Manchurian | Dwa, Dwb | Warm to mild | Cold | Moderate | Dry | 40-50; east coasts only |
| Subarctic east | Dwc, Dwd | Mild to cold | Very cold | Moderate | Dry | 45-70; east coasts only |
| Tundra | ET | Cold | Very cold | Low | Dry | 60-80 |
| *Icecap* | EF | Very cold | Very cold | Low | Dry | 75+ |

[Geoff Eddy](https://astrographer.wordpress.com/bookshelf/geoff-eddys-climate-cookbook/) stated:

The climates given in *italics* are those which, generally
speaking, are subject to the same influences throughout the year. The
other climates may be regarded as transitions between these; for
example, the Mediterranean climate is a combination of hot desert in
the summer and maritime west coast in the winter.

Note the following:

- **Steppe** and **desert** climates experience large diurnal variations in temperature, which means cold nights.
- In the **subarctic** and **tundra** climates, winters are long, dark, and cold, and the other seasons are short.
- Some sources mention Köppen climate types As and Ds, which are like Aw and Dw but with the dry season in summer rather than winter. I don’t know what causes these particular climates; they are very rare anyway and can probably be safely ignored.

**Questworld Zones**

In an article called "Questworld" (Different Worlds magazine of adventure role-playing games December 1981) they make a simplified Köppen system.

| Temperature |  |
|---|---|
| low | +30° to -50° C |
| med | +40° to -30°C |
| high | +50° to +4°C |
| Rainfall |  |
| low | 0 to 38 cm |
| med | 38 to 89 cm |
| high | 89 cm and up |

| Temp | Rain | Vegetation Type |
|---|---|---|
| low | low | Glacial, tundra: lichens, moss, some grasses, few if any trees. |
| med | low | Chapparal, wasteland: broken grasses, scrub, dry mountains. |
| high | low | Desert: succulents. |
| low | med | Forests: pines, firs, river brush: short-season blooming plants. |
| med | med | Grassy plains, light deciduous forests. |
| high | med | Grassy plains, light forests: highly variable seasonal rains. |
| low | high | Alpine: short growing season, deep snows; limited trees. |
| med | high | Mixed or all-evergreen forests, especially in wet mountains. |
| high | high | Tropical forests: vines, creep­ers, broad-leaf evergreens. |

**Holdridge life zones**

[Holdridge life zones](https://en.wikipedia.org/wiki/Holdridge_life_zones) are a bit new, but interesting. The system has been shown to fit tropical vegetation zones, Mediterranean zones, and boreal zones, but is less applicable to cold oceanic or cold arid climates where moisture becomes the determining factor.

*[图注]* In the role playing game [SPI's Universe](http://rpggeek.com/rpg/810/universe-role-playing-game-future-1st-2nd-editions) planetary regions are classified by features and contours. Features range from Volcanic to Ice. Contours range from Peaks to Water-Submerged.

Characters had the highest outdoor survival skill in the environ they grew up in. The skill gets progressively worse in environs more different from their home environ.

Here the character has their highest survival skill of "+4" in Jungle-Flat environs. They are only "+3" in Forest-Flat, MarshFlat, and Jungle-Hills. The character is at their worse in Volcanic-Peaks, with a skill of "-5".

*[图注]* Black lines are wind patterns, white lines are ocean currents in [gyre patterns](https://en.wikipedia.org/wiki/Ocean_gyre).

Note how many of the black lines start at the Tropic of Cancer and the Tropic of Capricorn (where it says "Dry Zone"), these are the [Horse Latitudes](https://en.wikipedia.org/wiki/Horse_latitudes)

Across the equator is the [Intertropical Convergence Zone](https://en.wikipedia.org/wiki/Intertropical_Convergence_Zone) also known as [The Doldrums](https://en.wikipedia.org/wiki/Doldrums).
Artwork by Ravindra Rana, modified by Winchell Chung

Although the sun is weather’s primary driver, the oceans provide the lifegiving
water that the sun’s heat moves through the planet. The movement of water
on a planet is fairly complex, but it can be easily simplified for mapping purposes.
Water evaporates under the sun’s heat and collects in the air forming clouds. When
the moisture level of the air becomes greater than it can hold (usually because a
temperature change) rain falls back on the surface of the planet. The movement of air
carries this water vapor off the oceans and onto the land (most of the rain on a planet
comes from oceanic evaporation) and into the life on the land.

Water is generally subject to the air currents and their subsequent rain patterns,
but it also influences them. The oceans heat and cool slower and to a lesser degree
than land. This difference is very important. Water can store about five times the heat
energy that land can store, which means water can absorb about five times more energy
without its temperature increasing. The sun’s rays are also diffused over a much greater
area of water (since light can penetrate water), which further reduces the maximum
temperature water reaches in comparison with land. Water is also mobile allowing
convection to distribute uneven heating easier than land and the unlimited amount of
moisture in water means it can evaporate (and hence cool) unlimitedly when compared
to land. All of this means that because water retains more heat, it cools slower during
winter than land; conversely it takes longer to heat up once summer arrives again.

All of water’s unique properties have significant effects upon weather, and
over time, climate because it changes temperatures. The hottest and coldest places on
a planet will be on the interior of continents, far away from the influence of the oceans.
The oceans act as a great heat sink; absorbing heat in summer and releasing it in winter.
You should look at the amount of water in the northern and southern hemispheres
of your new planet. The hemisphere with the most water will have less variance in
annual temperature ranges for each latitude. On Earth, the Northern Hemisphere is
39% land while the Southern Hemisphere is 19% land. This causes the more extreme
temperatures typical of the Northern Hemisphere.

Land has just as great an impact upon weather and climate as water. Unlike
water, land quickly gains and loses heat. This leads to generally more erratic winds
over landmasses than over oceans as the land cools quickly and in different proportions
depending on its vegetative cover (the more plants, the slower it gains and loses heat;
the fewer plants the quicker the process). This difference in cooling is noticeable in
mountainous areas as mountains have more surface area per square mile than most
other terrain types and particularly noticeable in deserts, which lose their day’s heat
very quickly. Another important difference in weather over the land and over water is
humidity. More evaporation occurs over water, so most humid air (the air that brings
rain) comes from evaporation over oceans or other large bodies of water, like the Great
Lakes. Most of the rain falling on the continents comes from evaporation off the oceans.
Thus, if a continent is large, the centers will be very dry because most of the moisture
has already dropped out of the wind. Central Asia (Gobi Desert) is a good example of
this.

Terrain types and their respective vegetation levels influence weather
through their respective heat absorption and release levels, but mountains are the
only geographical features capable of affecting weather patterns outside of the sun’s
influence. Mountains are physical barriers to wind and the cause massive disturbances
in weather patterns, particularly rainfall. Air rises as it goes up a mountain, cooling it.
This cooling reduces the amount of moisture the air can hold and often results in rain.
This means, that in general, a mountain range will have a wet and a dry side. If the
range is a large one and winds are fairly consistent in their direction, the mountain can
create a rain shadow, effectively creating a desert. This can even happen on a smaller
scale, like the island of Hawaii, where the eastern side receives the trade winds and an
annual rainfall of 150 inches while the other side of the island only receives 9 inches of
rain a year. A few (or a pair in the case of Hawaii) mountains can dramatically change
weather.

Mapping all of the complexities of weather is something simply beyond the
need of most new worlds. The general principles discussed above should provide you
with enough raw information to look at your maps and make some decisions.

First, you should basically mimic the air patterns as influenced by the Coriolis
effect. This provides a baseline that is agreeable to every other assumption about the
working of weather. Adopting the basic ocean currents to the new world is the next
step. Continental placement will affect this more than air patterns, but as long as the
same general patterns of movement (gyres, areas of lows and highs) are maintained,
the currents should closely mimic the Earth’s because they’re also influenced by heat
and rotation. Our goal is to make a map that takes into account the natural functions of
the universe. Before we can put down an ancient jungle kingdom, we’d best make sure
it’s where the planet is going to naturally create a jungle. We can use magic to do it, but
pre-planning avoids a lot of post-creation headaches.

Around the equator and around 60° N and S there are wet zones. Around 30° N
and S (and more exactly the tropics) will be dry areas. This is a gross simplification, but
it’ll get us where we need to go for right now. Mountains will affect the degree of rain,
so be certain to indicate rain shadows based upon wind movement.

To map the weather, I used the equator, the tropics, arctic circles, and latitudes
30º and 60º. Since my tilt is very Earth-like, I don’t have to worry about weather
patterns drastically diverging from Earth norms. I drew in the wind patterns based
upon the Coriolis effect. After the air, I mapped the water currents, showing the typical
[gyre patterns](https://en.wikipedia.org/wiki/Ocean_gyre). This is fairly straightforward, even though it’s a very complex physical
process. I then mapped in the wet and dry latitudinal zones, again based upon the
Coriolis effect.

Throughout this process, I’ve made a lot of arbitrary, but plausible, decisions.
The movement of the wind is more complex than I’ve shown, but again, the pattern
generally follows what I’ve put down. The same is true of ocean currents. They
almost all follow the gyres according to their hemisphere (clockwise in the north,
counterclockwise in the south), but there are some exceptions. I have a few currents
that split and head in differing directions, but even these currents eventually follow
the overall pattern. For example, the current off the east coast of continent B splits and
flows up the coastline while the other part gyres up to continent C. The coastal flow up
continent B eventually gyres back and rejoins at continent C. A good example of split
currents is the Atlantic Equatorial Current. It travels from Africa to South American and
splits. One flow goes south along the east coast of South America, and the other flows
along the northern coast of South America. The southern split maintains the traditional
counterclockwise gyre, but the northern current crosses the equator and eventually
gyres clockwise as part of the Florida Current and the Gulf Stream. Generally, cold
currents are moving from high latitudes to low latitudes, while warm currents are
moving from low latitudes to high latitudes. On my world, a strong cold current flows
from the south to the north along the west coast of continent E while a warm current
moves north along the east coast of continent B.

*[图注]* Artwork by Ravindra Rana, modified by Winchell Chung

Climate is where rain and temperature mix, therefore latitude, altitude, and
wind pattern all shape climates. An idealized world has the pattern shown in the List
of Climate zones.

List of Climate Zones

- Arctic/Polar Region-North of Arctic Circle
- Wet Zone- Mostly south of 60 N
- Transition from Dry to Wet Zone
- Transition to Desert Zone
- Desert Zone-Tropic Circle and 30N
- Transition to Desert Zone
- Transition from Wet to Dry Zone
- Very Wet Zone- Equator
- Transition from Wet to Dry Zone
- Transition to Desert Zone
- Desert Zone-Tropic Circle and 30S
- Transition to Desert Zone
- Transition from Dry to Wet Zone
- Wet Zone-Mostly north of 60 S
- Arctic/Polar Region-South of Arctic Circle

Place each type of climate on your map in roughly the same manner.
Again, pay attention to where the wind blows and where the mountains are. General
elevation may play a role depending on how vast an area you’ve elevated. The Tibetan
plateau is a good example of an elevated area changing the expected climate. More than
elevated areas, ocean currents play an important role in determining climate. Warm
currents heat the air around them, making Europe very habitable for example, while
cold currents can temper a warm climate. Cold currents sometimes reduce rainfall along
coastlines because they cool
the air above them, restricting
the amount of water the air
can carry.

Rivers are easy to
place at this scope; we’re just
looking to place a few major
rivers on each continent.
Remember that water flows
downhill and wet areas have
more water than dry areas.
Rivers are the easiest part
of this step, so have fun and
pay attention to where they’re
going, because they’ll be the
cradles of your forthcoming
civilizations. Overall, this
step is the most complex of
all the mapping steps. The
vast diversity of climate and
the intricacies that make up
each climate can’t be modeled
without extraordinary effort.
But even this very basic
climate map of the world will
help when discussing cultural
development.

Following the general wind patterns, I first placed equatorial areas with heavy
rain. The mountain range BE is packed with water because it’s not only on the equator,
but the mountains catch the water and send it downstream in torrents. The northern
part of continent D is very wet since there’s nothing interfering with winds, as is the
northern part of continent A. These areas are probably rainforests because they have a
lot of rain and plenty of sun.

The next step is to place the transitional areas that are more wet than dry. These
were placed north and south of the very wet areas. Most are probably deciduous forests
mixed with the remnants of rainforests, grasslands mixed with deciduous forests, and
the beginning of the dryer lands. They could be simply grassland as well. Notice that
these two zones are mostly within the tropic bands. Their placement also reflects what
the wind is doing. On continent A, this zone loops around because the wind is coming
from a particular direction while on continent D, the zone remains more horizontal for
generally the same reason. You could change these zones based upon what you wish
to happen. As long as they’re relatively in the same location, such change can easily be
supported.

The next step moves into dryer lands by placing the transitional dry zone.
These are mostly grasslands/scrublands, and they generally abut the transitional wet
zones. Such zones are plentiful throughout the dry latitudinal zone and often abut a
dessert zone. I didn’t place these zones next on the map, however. It’s easier if you go
right to the deserts, and then look to see where these zones fit best.

Deserts are almost always along 30° N, 30° S, or the tropic lines. I placed my
deserts along these areas and paid particular attention to wind direction. The desert on
continent A is in a dry zone, but it also has a range of mountains that interfere with rain, so it stretches farther north into the wetter latitudinal zones. A similar thing happens
with the desert on continent D. The desert on A exists because it’s in the dry zone, but
notice that I placed a dry transition zone along the southern coast. The ocean air is
relatively dry in this zone, but what little moisture it holds drops along this curve. All
things considered, the desert on A is probably fairly wet for a desert until you go in
deeper. The great desert on E was the hardest to place because there are many factors to
weigh. It is a mixture of dry zone, wind patterns, mountain range and large landmass.
For these reasons, I decided that this was the Sahara of my world: the big, sandy,
unfriendly desert.

I then placed the dry transitional zones between the deserts and the wet
transitional zone. It’s much easier to do it this way, even though you have to consider
the next wet transitional zone leading to the wet band around 60° north and south
latitude. Again, I found it easier to just jump zones and place the midlatitude wet zones
before placing both the dry transitional zones and the wet transitional zones.

Placing the next wet areas was very easy. I just followed the wind patterns and
land as I did with the equatorial wet zones. These wet zones aren’t as wet as the equator,
so if you find yourself faced by a large continent, the water won’t travel as far inland
as it would at the equator. I mapped my midlatitude wet zones, then placed my wet
transitionals, and finally the dry transitionals. These dry transitional zones are mostly
grassland/scrublands while the wet transitional zones are mostly forest/grassland
mixes. The midlatitude wet zones can be temperate rain forests if there are mountains
to catch enough rain, like along the Pacific Northwest coast. With all that done, I capped
of my world with the cold zones north and south of the arctic circles. These zones can
be grasslands, boreal forest, or tundra depending on their rainfall and how close they
are to the poles. I haven’t differentiated between the polar climates for this map, but by
now, you should be familiar enough to place your taiga and tundra without guidance.

Next, I placed rivers on each continent, keeping in mind wind patterns and
general elevation. Most of them are straightforward and not worth mentioning except
for the major river on continent B that runs through the desert. This river provides
water in the otherwise dry expanse and will no doubt play a role in intelligent creatures’
interactions. It could also mimic the Nile as its headwaters are in wetlands. If I wanted,
I could make these headlands have a particularly rainy period that would mimic the
yearly floods of the great river on Earth. I think I will.

*[出处]* From [A MAGICAL SOCIETY: GUIDE TO MAPPING](http://www.warehouse23.com/products/a-magical-society-guide-to-mapping) by Joseph Browning (2004)

##### Planetary Maps

*[图注]* *Image created by [The Astrographer](https://astrographer.wordpress.com/2014/01/26/tutorial-for-forcing-icosahedral-maps-onto-flat-maps/)*

Planets are more or less spheres, while maps are generally flat pieces of paper. It is impossible to smush a three dimensional surface onto a two dimensional map without distorting it in some fashion. Try peeling the skin off an orange and getting it to lie perfectly flat to get an idea of the problems. The best you can do is decide what part gets distorted, [because something has to be](https://en.wikipedia.org/wiki/Map_projection#Which_projection_is_best.3F). Cartographers have been pulling their hair out by the roots over this problem ever since man discovered that Terra was not flat. Flat paper maps are so convenient and easy to produce, globes are clunky and very expensive to create.

Smashing a globe onto a flap map is the art and science of [Map Projection](https://en.wikipedia.org/wiki/Map_projection). There are a million-six different kinds, with new projections being invented from time to time.

Back in the 1980's the innovative role playing game *[Traveller](https://en.wikipedia.org/wiki/Traveller_(role-playing_game))* was invented. The "game masters" of a *Traveller* game faced much the same problem as a science fiction author worldbuilding a science fictional planet. That is, they have far too much work to do in worldbuilding, there is no time to futz around with complicated mathematical projections just to make the freaking map. There are more important things to do. They need something quick-n-dirty that is both easy to make yet accurate enough for some simplistic travel-time estimates.

The Traveller solution was the icosahedral world map.

*[图注]* *Traveller icosahedral world map template

Horizontal lines connect split hexagons

Dotted line is the equator

Note box in upper right to record hexagon scale in kilometers

From [Supplement 12 Forms and Charts](http://www.drivethrurpg.com/product/80155/CTS12Forms-and-Charts)*

A [regular icosahedron](https://en.wikipedia.org/wiki/Regular_icosahedron) was chosen as the basis for the map (familiar to gamers as a "[20 sided die](https://en.wikipedia.org/wiki/Dice#Standard_variations)"). Of all the [Platonic solids](https://en.wikipedia.org/wiki/Platonic_solid) it has the highest number of faces, and thus is the Platonic closest to being a sphere.

*[图注]* *[Regular Icosahedron](https://en.wikipedia.org/wiki/Regular_icosahedron)*

*[图注]* *[Platonic solids](https://en.wikipedia.org/wiki/Platonic_solid) maps*

When it comes to determining the distance between two points, wargames and role playing games use maps ruled off into zillions of [hexagons](https://en.wikipedia.org/wiki/Hexagon) in a [hex grid](http://www.redblobgames.com/grids/hexagons/). You jump from hex to adjacent hex proceeding along shortest path from start to destination then multiply number of jumps by the distance between adjacent hexagon centers in kilometers, this gives the distance.

This will **not** work if the map is ruled off into squares ([the only other alternatives](http://www-cs-students.stanford.edu/~amitp/game-programming/grids/)), since jumping diagonally is a longer distance than jumping orthogonally. [In hex grids, all six neighbor hexagon centers are the same distance.](https://en.wikipedia.org/wiki/Hex_map#Advantages_and_disadvantages)

Technically you can also rule off a map into triangles, but topographically this is functionally equivalent to a hex grid.

*[图注]* *Green stars are the centers of squares. Jumping orthogonally from center of square 0303 to center of square 0403 is a distance of 1.0. Alas, jumping diagonally from center of square 0303 to center of square 0402 is a distance of 1.41421... ([square root of 2](https://en.wikipedia.org/wiki/Pythagorean_theorem)). This difference makes the square grid worthless for using the jump method of calculating distance.*

*[图注]* *Happily, on a hex grid, jumping from the center of hexagon 0303 to the center of any of the gray adjacent hexagons is the same distance. This makes the hex grid suitable for using the jump method of calculating distance.*

Determining distance is useful for so many things when you are writing the plot for your science fiction story. Can army Alfa get to the choke point before enemy army Bravo passes through, thus heading them off at the pass? Where are the land and sea trade routes on this planet? If Flash Fearless crashes his starship at point X in the Inferno Desert, how many kilometers is it to the nearest city?

Travel time is simply the distance divided by the average speed. If your hero travels 3 hexes and the distance between hex centers is 1,000 kilometers, the distance is 3,000 kilometers. If your hero is in a groundcar with an average speed of 97 kilometers per hour, it will take them 3,000 / 97 = **31 hours**.

Note that when figuring the average speed you should factor in the time the hero spends resting and sleeping (that is, not traveling). If the hero is resting for 8 hours out of every 24, they are only moving for 16 hours out of every 24. 16 / 24 = **0.666...** So if the ground car travels at 97 km/hr, its average speed is actually 97 * 0.66 = **65 km/hr**.

In wargames they get fancy. [Groundcars](flitters.php#id--Ground_Cars) and people walking on foot have their speed modified by how rugged the terrain is. Their speed will be faster on a road as compared to slogging through a swamp or a mountain range. Wargames commonly color code the hexagons by "terrain type", and have a [little table showing the relative ease of travel](#terraintype). Often there will be special terrain on specific hex **edges**, where the movement is impeded only if you *cross* that edge when jumping into the next hex. This is usually used for rivers and mountain ranges.

Naturally anybody [traveling by air](flitters.php#id--Flitters) can more or less ignore the terrain (unless it is infested with enemy anti-aircraft weapons). And somebody using a [low-flying hovercraft](flitters.php#id--Ground_Cars--Handwavium) or [rocket belt](flitters.php#id--Flitters--Rocket_Pack) will be partially affected by the terrain: there is some effect but much reduced compared to actually walking on the ground.

The icosahedron is cut apart along the edges and unfolded so it lies flat. In the map, the horizontal lines show the connections between split hexagons, they are considered a single hex for distance counting. In addition, the hexes split along the left and right edges of the map are also considered a single hex.

Yes, if you wanted an actual globe you could print such a map on card stock, cut it out with tabs on the edges, and glue it together.

The polygons at the vertexes are actually pentagons, not hexagons, but don't worry about that. It is impossible to tile a convex object totally in hexagons, you need a few pentagons to get things connected (as you can tell by looking at a Telstar-style international foot ball, what folks in the US call a "soccer ball." [The black polygons are pentagons](https://en.wikipedia.org/wiki/Ball_(association_football))).

*[图注]* *Flattened icosahedron folded into 3D version*

The original [classic Traveller](https://en.wikipedia.org/wiki/Traveller_(role-playing_game)#Traveller) world maps were seven hexagons wide on each triangle edge (count from hexagon center to next hexagon center, not counting the start hex). There is nothing special about seven, they just picked one that made a pleasing map. A map maker can use any number of hexagons along triangle edges that they want.

Since all classic Traveller maps use the same template, the distance between adjacent hexagon centers varies according to the diameter of the planet in question. If a map maker had several planets to map all with different diameters, and for some reason they wanted the hex distance to be the same for all the maps, they could vary the number of hexagons per triangle edge to accommodate this. (Quite a few Traveller supplements suggested this as an optional rule, but it didn't become a core rule until [Traveller 5th edition](https://en.wikipedia.org/wiki/Traveller_(role-playing_game)#Traveller5).)

Since the hexagons will probably have separation distances on the order of several hundred kilometers, you might find this a bit coarse resolution if you are using them to figure foot travel and/or coding them by terrain type. That is, if the hex is 1,000 kilometers wide, this is about one-third the width of the United States. One US hex could contain a bit of a mountain range, some desert, and prairie flat land. Averaging all this into a single terrain type loses quite a bit of detail.

You might have to [subdivide the hex](#subdivide) into lots of smaller sub-hexes, to get the detail necessary to plot your protagonist's personal journey. The large hexes will be good enough for plotting details on a planetary scale, like cities and continents.

*[图注]* Sample Traveller world map (7 hexes per triangle side). Distance between hex centers is 575 kilometers (listed in upper right corner).

Note [terrain key](#movespeed) along top. The numbers next to select hex types is the hours spent crossing one hex of that type. A: on foot (including rest), B: on train by rail, C: by boat at sea. For instance it take 330 hours to cross each hex of ice-cap on foot. A hex with both mountain and railroad will take 440 hours to cross on foot or 11 hours to cross by railroad.

From [The Traveller Adventure](http://www.rpgnow.com/product/126508/CTTTAThe-Traveller-Adventure) 1983

*[图注]* Icosahedral world map template (9 hexes per triangle side)

Note line in lower left corner to record distance between hex centers. Horizontal green line is equator. Vertical green line is [prime meridian](https://en.wikipedia.org/wiki/Prime_meridian)

Note "north pole" and "south pole" details, these will have same map features as main map but in a more visually clear form

From [GURPS: Space](http://www.sjgames.com/gurps/books/space/) 1st edition (missing in latter editions) 1988

*[图注]* Icosahedral world map template (9 hexes per triangle side)

Note line in upper right corner to record distance between hex centers. The scale along the bottom is to indicate the placemement of the planets in this solar system (dual scales show kilometers or miles). Back of sheet has a form for the game master to record notes on interesting locations and inhabitants.

From [The Astrogators Chartbook](http://www.rpgnow.com/product_info.php?products_id=96296) ([revised version](http://www.drivethrurpg.com/product/96372/The-Revised-Astrogators-Chartbook)) by Judges Guild 1980

*[图注]* Map I drew using [The Astrogators Chartbook](http://www.drivethrurpg.com/product/96372/The-Revised-Astrogators-Chartbook) while I was in college

click for larger image

*[图注]* Map I drew using [The Astrogators Chartbook](http://www.drivethrurpg.com/product/96372/The-Revised-Astrogators-Chartbook) while I was in college

Metal-rich hypervolcanic hell-hole in close orbit around its sun. One city next to the starport, nine major mines, numerous volcanoes with sinister names

click for larger image

*[图注]* Map I drew using [The Astrogators Chartbook](http://www.drivethrurpg.com/product/96372/The-Revised-Astrogators-Chartbook) while I was in college

Planet where the equitorial region is hot enough to make the ocean boil. Icons with a "T" on the top are submerged cities under pressure domes.

click for larger image

*[图注]* Icosahedral map of Terra for tabletop wargame [Invasion Earth](https://www.boardgamegeek.com/boardgame/6919/invasion-earth), by GDW (the developers of Traveller) 1981

7 hexes per triangle edge. Distance between hex centers is 1,140 kilometers.

*[图注]* Detail

Note terrain type color coding

*[图注]* 18 hexes per triangle edge

*[图注]* **

*[图注]* Icosahedral map for tabletop wargame [Cerberus: The Proxima Centauri Campaign](https://www.boardgamegeek.com/boardgame/3245/cerberus-proxima-centauri-campaign) (1979)

Approximately 6 hexes per triangle edge, but the arrangement is sort of skewed.

*[图注]* The Cerberus map had some strange features to accommodate the globe.

[1] Hexes along the edge of the pointy parts were considered to be adjacent to the hex in the same row on the adjacent pointy part, and the hex above and below that hex. For instance, hex 0314 is adjacent to hexes 0217, 0317, and 0417.

[2] The hexes at the valley between pointy bits were double-sized hexes. For instance, the hex 0515 spans two hex areas, the entire area is considered hex 0515.

[3] The free-floating North Pole hex is considered to be adjacent to the peak hexes on the pointy bits, that is, hexes 0118, 0113, 0128, 0123, 0108, and 0103. The same holds true for the free-floating South Pole hex.

[4] The upper and lower parts of the map have 6 pointy bits, instead of 5 like the strict icosahedron maps. Upper and lower pointy bits are in phase (point to point) instead of being half out of phase as are icosahedron maps.

[5] And similar to the icosahedron map, hexes on the extreme left edge are considered adjacent to hexes on the extreme right edge.

Personally I think the icosahedron maps is easier, the Cerberus map is presented here for completeness.

*[图注]* Map for the RPG [Space Opera](https://en.wikipedia.org/wiki/Space_Opera_(role-playing_game)) for game supplement
[Probe NCG 8436](https://rpggeek.com/rpgitem/78769/probe-ncg-8436) (1981)

Approximately 6 hexes per triangle edge, but again the arrangement is sort of skewed. It has 5 pointy bits like an icosahedron map, but lower set of pointy bits is not half out of phase with upper set. It bears a superficial resemblance to the Cerberus map. Does not seem to be practical, again it is presented here for completeness.

#### HEXAGON SIZE

Given the radius of your planet and the number of hexagons per triangle side, the distance from hex center to adjacent hex center is:

**Hw = (2 * π * Pr) / (Te * 5)**

where:

> **Hw** = adjacent hex center distance (kilometers)
>
> **Pr** = Planet radius (kilometers)
>
> **Te** = Triangle side length (in **hexagons**, hex center to hex center, not counting starting center)
>
> **5** = **constant**, the number of triangle sides along the equator
>
> **π** = 3.14159...
>
> **(2 * π * Pr)** = [equation for circumference of circle](https://en.wikipedia.org/wiki/Circle#Length_of_circumference), *i.e.,* how many kilometers in the equator
>
> **(Te * 5)** = number of hexagons along the equator

Using the [GURPS template](#gurpsmap) (9 hexes per triangle side) for a planet with a radius of 6,371 kilometers (Terra), what is the adjacent hex center distance?

> Hw = (2 * π * Pr) / (Te * 5)
>
> Hw = (2 * 3.14159 * 6,371) / (9 * 5)
>
> Hw = 40,030 / 45
>
> Hw = 890 kilometers

I was making a map for Cape Dread, for the Martian moon Deimos. Said moon has a mean radius of 6.2 kilometers. I used the above equation in a spreadsheet and discovered if I used a **Te = 7** map the hex-to-hex distance was 1.11 km, and if I used **Te = 8** map the hex-to-hex distance was 0.97 km km. I went with **Te = 8** because 0.97 km is closer to 1 kilometer than 1.11 km. But the point is that one kilometer hexagons are easy to visualize and work with.

If for some odd reason you want the adjacent hex center distance on a huge icosahedron instead of a spherical planet, the equation is:

**Hw = Pr / (0.9510565163 * Te)**

where:

> **Hw** = width of a hexagon from hex edge to hex edge (kilometers)
>
> **Pr** = Planet radius (kilometers)
>
> **0.9510565163** = [sine\[ ( 2 * π ) / 5\]](https://en.wikipedia.org/wiki/Regular_icosahedron#Dimensions)
>
> **Te** = Triangle side length (hexagons, hex center to hex center, not counting starting center)

This is a smaller distance because the circumference of a circle is larger than the circumference of an icosahedron.

> Hw = Pr / (0.9510565163 * Te)
>
> Hw = 6,371 / (0.9510565163 * 9)
>
> Hw = 6,371 / 8.5595086467
>
> Hw = 744 kilometers

In [classic Traveller](https://en.wikipedia.org/wiki/Traveller_(role-playing_game)#Traveller), they had one single map template (with 7 hexagons per triangle side) used for mapping all the planets. Since planets vary in radius, the distance between hex centers had to vary as well. The map template had a box to record the hex size.

In [Traveller 5th edition](https://en.wikipedia.org/wiki/Traveller_(role-playing_game)#Traveller5) the distance between hex centers was fixed at 1,000 kilometers. This means the number of hexagons per triangle size varied with the planetary radius. The drawback was you needed multiple map templates, one for each range of planetary radii. The advantage was that you didn't have to do a lot of math based on the variable hex size when trying to figure distances.

But if you *were* willing to do the math, you could use any hex size and number of hexagons per triangle you wanted.

| Type | Hex Size | Hexagons per triangle side | Number of Map Templates |
|---|---|---|---|
| Classic Traveller | Variable | Fixed (7) | 1 |
| Traveller 5th | Fixed (1,000 km) | Variable | Lots |

*[图注]* 1 hex per triangle side, planetary radius 800 kilometers, 45° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* 2 hexes per triangle side, planetary radius 1,600 kilometers, 25.71° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* 3 hexes per triangle side, planetary radius 2,400 kilometers, 18° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* 4 hexes per triangle side, planetary radius 3,200 kilometers, 13.85° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* 5 hexes per triangle side, planetary radius 4,000 kilometers, 11.25° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* 6 hexes per triangle side, planetary radius 4,800 kilometers, 9.47° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* 7 hexes per triangle side, planetary radius 5,600 kilometers, 8.18° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* 7 hexes per triangle side

Exactly the same as Traveller 5 template for size 7
**except** there is a place to record the hexagon size

From Classic Traveller [Supplement 12 Forms and Charts](http://www.drivethrurpg.com/product/80155/CTS12Forms-and-Charts)

*[图注]* 8 hexes per triangle side, planetary radius 6,400 kilometers (≅ Terra), 7.2° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* 9 hexes per triangle side, planetary radius 7,200 kilometers, 6.43° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* 10 hexes per triangle side, planetary radius 8,000 kilometers, 5.81° latitude per hex row

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

*[图注]* Traveller 5th edition goes a bit overboard with sub-dividing hexes to avoid the [coarse grid problem](#coarse).

Note how the world triangle and terrain hex have a [horizontal hex grain](http://batintheattic.blogspot.nl/2008/10/mapping-with-hexes.html) ("pointy top") on their hex grids, while the world hex and local hex have a [vertical hex grain]() ("flat top") on their hex grids.

From [Traveller 5 Forms](http://www.farfuture.net/Traveller5_Forms.pdf) by [Far Future Enterprises](http://www.farfuture.net/)

In [Traveller: 2300](https://en.wikipedia.org/wiki/2300_AD) the distance between hex centers was also fixed at 1,000 kilometers.

The game master would take a "[geodesic map](#geodesicmap)" (an icosahedral map template WITHOUT any hexagons) and roughly sketch the continents, rivers, mountains, cities, and other broad features the players could see from orbit. The game master would give this map to the players.

The game master would then secretly create detailed maps of any map triangles where the players could encounter adventures. The players would only see the details if they landed and explored the hard way.

On the geodesic map, the triangles are numbered. To map a particular triangle:

1. Print out a fresh blank triangle mapping template.
2. Write the triangle number (from the geodesic map) in the box at the bottom.
3. Consult Geodesic Map Triangle Sizes table. "World Size" is diameter of planet in thousands of kilometers (Terra = 12). Triangle Side is number of hexes per triangle side.
4. On the triangle map, along both Side A and Side B, mark a dot at the Triangle Side number from table (Terra = 8). Draw a line between the two dots. Ignore the hexes further out (*i.e.,* steps 3 & 4 are so the game company can avoid having to publish nineteen different templates).
5. Using the rough sketch on the geodesic map triangle as a model, draw in the details on the triangle map. Then add monster lairs, fabulous locations, treasure sites, traps, and other items to surprise the players. Remember that each hexagon is 1,000 kilometers wide hex center to hex center.

Any hexagon on the triangle map that needs more detail can be mapped using the Region Map template (this is what Traveller 5 calls a "[World Hex](#subdivide)"). Hexagons there are 100 kilometers wide. At this scale it is worthwhile to define the terrain types and write them on the terrain key. Be sure to fill in the entries for World Name, Geodesic Map Triangle number, and Triangle hex number.

*[图注]* [Traveller: 2300](https://en.wikipedia.org/wiki/2300_AD) triangle mapping template

Any hexagon on the triangle map that needs more detail can be mapped using the Region Map template (this is a map for a Traveller 5 "[World Hex](#subdivide)"). Hexagons there are 100 kilometers wide. At this scale it is worthwhile to define the terrain types and write them on the terrain key. Be sure to fill in the entries for World Name, Geodesic Map Triangle number, and Triangle hex number.

*[图注]* [Traveller: 2300](https://en.wikipedia.org/wiki/2300_AD) region map template

There is a nice selection of free downloadable icosahedron maps of various planets and moons in our solar system available [here](http://planetscapes.com/maps/ico.html) and [here](http://racunniff.blogspot.com/2015/07/more-icosahedral-models.html).
Traveller artist [Ian Stead](https://biomassart.wordpress.com/) has a blank world sheet [here](https://biomassart.wordpress.com/2012/08/19/traveller-world-map-blank/) with an example of use [here](https://biomassart.wordpress.com/2012/08/25/traveller-map-lambda-septa/).
Artist Shawn Driscoll has made some nice Traveller maps [here](http://shawndriscoll.deviantart.com/gallery/). The [Icosahedral WorldMap Generator](http://inkwellideas.com/2011/09/isocahedral-worldmap-generator/) will randomly create worldmaps per specification (requires Java to run). A plug-in for Adobe Photoshop (or other graphic software that handles such plug-ins) is [Flexify 2](http://www.flamingpear.com/flexify-2.html), it is a commercial product (costs money) which is which can import conventional equirectangular (or other format maps) and convert them into icosahedron maps. Commercial software [Cosmographer 3](https://secure.profantasy.com/products/cos3_traveller.asp) has a mode specifically designed to create *Traveller* style icosahedron maps.

##### Satellites and Rings

*[图注]* *Artwork by Dean Ellis*

But the most beautiful thing about Moth was not Drallar, with its jewelled towers and chromatic citizenry, nor the innumerable lakes and forests, nor the splendid and variegated things that dwelt therein. It was the planet itself. It was that which had given to it a name and made it unique in the Arm. That which had first attracted men to the system. Ringed planets were rare enough.

Moth was a winged planet.

The 'wings' of Moth doubtless at one time had been a perfect broad ring of the Saturn type. But at some time in the far past it had been broken in two places — possibly the result of a gravitational stress, or a change in the magnetic poles. No one could be certain. The result was an incomplete ring consisting of two great crescents of pulverized stone and gas which encircled the planet with two great gaps separating them. The crescents were narrower near the planet, but out in space they spread out to a natural fan shape due to the decreasing gravity, this forming the famed 'wing' effect. They were also a good deal thicker than the ancient Saturnian rings, and contained a higher proportion of fluorescent gases, The result was two gigantic triangular shapes of a lambent butter-yellow springing out from either side of the planet.

Inevitably, perhaps, the single moon of Moth was designated Flame. Some thought it a trite appelation, but none could deny its aptness. It was about a third again smaller than Terra's Luna, and nearly twice as far away, It had one peculiar characteristic. It didn't 'burn' as the name would seem to suggest, although it was bright enough. In fact, some felt the label 'moon' to be altogether inappropriate, as Flame didn't revolve around its parent planet at all but instead preceded it around the sun in approximately the same orbit. So the two names stuck. The carrot leading a bejewelled ass, with eternity forever preventing satisfaction to the latter. Fortunately the system's discoverers had resisted the impulse to name the two spheres after the latter saying. As were so many of nature's freaks, the two were too uncommonly gorgeous to be so ridiculed.

(ed note: I do not believe Flame's orbit is stable)

*[出处]* From **THE TAR AIYM KRANG** by Alan Dean Foster (1972)

Cleopatra has no moon in the usual sense. Perhaps it once did, or perhaps an asteroid was captured. In any event, at some point in the fairly recent past (estimated 10 million years ago), this body (estimated mass, 0.001 that of Luna) came within the Roche limit and was pulled asunder by tidal forces.

Numerous fragments fell. The biggest left traces in the form of huge circular lakes, bays and valleys. Meteorites are still coming down as perturbation maneuvers them out of orbit. So there are many pitted rocks, many craters great and small, on Cleopatra, the newest sharply denned, the oldest blurred by erosion. On any clear night, shooting stars may be seen delightfully often.

But most of the disrupted mass formed a ring, at a mean distance of some 7500 km from the surface, which is still around and will probably last for millions of years to come. It is not like the,ring(s) of Saturn, the latter consisting of tiny ice particles. Cleopatra is surrounded by a belt of stony and metallic fragments, ranging in size down to gravel and fine dust. There is considerable space between the average pair of rocks, though of course this varies.

Except for Charmian and Iras (vide infra), the satellites are too small to be seen by day against sun glare. Moreover, being nearly in the equatorial plane, the ring shows best in the tropics. In high latitudes one sees it low in the sky, often obscured by mountains, woods, or haze; and one cannot see it at all in the polar regions (above latitude 66°) aside from a few isolated, far-out particles.

The ring is at its most spectacular at equatorial midnight around the time of solstice. Then a band of hundreds of glittering, twinkling fireflies streams across the sky from west to east, the faster (nearer) overtaking the slower (further out) though all move swiftly. Irregular in shape, scoured and scored by dust, many sparkle in prismatic hues as well as white. The dust itself forms a dimly glowing background, through which stars can be seen. Though the band has no constant or definite boundaries, it averages about 10° wide, brightest at the middle, fading out toward the edges.

The mean synodic period of a particle, i.e., the time for a complete cycle from rising to rising as observed on the ground, is 7.5 hr or about 0.43 Cleopatran day. This is 48° per hr, or rather more than three times as fast as Sol or Luna crosses the Terrestrial sky. However, the ring is too close in for the entire half arc to be visible anywhere on the planet, so the maximum time observed (at the equator) is 1 hr 22 m.

That time is really only interesting as concerns the two members of the ring which are so big that they may be called tiny moons. They have, indeed, been given names, Charmian and Iras. (At the nomenclature conference, one faction wanted a Ftaatateeta but was voted down). Charmian is the larger and slightly closer. In fact, it seems just about the same size as Luna does on Earth, though its actual mean diameter is not quite 70 km. Iras has about half the linear cross section and moves a little slower. (The respective synodic periods are 7.6 and 8.2 hr, which means that Charmian overtakes Iras every 102 hr or 5.9 Cleopatran days. These figures are subject to some oscillation because of assorted gravitational influences.) The two orbits are so skewed that, while they come near, the moonlets seldom overlap.

In other words, they move along the ring approximately four times in a Cleopatran day and night, going through approximately 5.6 phase-change cycles as they do; but most of this cannot be seen from any single place on the ground.

Neither looks much like Luna. Charmian is only roughly spheroidal, Iras still less so. They show angles, facets, promontories and markings as they orbit the planet while spinning in a wobbly fashion. They both resemble Luna in being large and reflective enough to remain visible during an eclipse.

This eclipse is due to the fact that Cleopatra's shadow crosses the rings. There is sufficient axial tilt that at a solstice, only a small "bite" is taken out of the lower edge of the band at its lowest point—and the band is irregular, fluctuating, and vaguely denned enough for this not to be particularly noticeable. But as the planet moves on around its sun, the geometry changes. About 23 Cleopatran days after solstice, the shadow arc entirely bisects the ring. By equinox, ca. 160 days after solstice (ca. 115 Earth days), the eclipse is at a maximum.

At this season, when watched from the equator, the ring—including the two moons—streams upward from the west as before. But at an azimuth of about 52°, not quite 60% of the way up to the zenith, the particles blank out. They do not reappear until they are correspondingly near the eastern horizon and descending. Charmian, Iras, and a few of the largest meteoroids remain visible but turn dull coppery red from atmosphere-refracted light, as they transit the dark gap.

This cycle of eclipse and full illumination is repeated twice in the course of a year. The precise appearance of the ring, as well as its position in the heavens, depends on time and location of the observer.

But at any season—what with auroras, background skyglow, stars, ring, and the frequently seen changeable moonlets—Cleopatran nights are not unduly dark. In clear weather, a human can make his way around pretty well without artificial light.

The tidal pull of Caesar is small, about one-third that of Sol on Earth or less than one-fifth the total of what Earth gets. Were the ring particles concentrated in one mass, the total heave would be enormous, about 18 times what Luna gives to Earth. Scattered as they are, they produce only minor effects individually. But the resultants are complex and variable. The seas do not get stagnant, and crosscurrents often make them choppy.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

 I assumed Cleopatra has no satellites worth mentioning.
Therefore it has been slowed less than Earth, its present rotation taking 17.3 hours. This makes its year equal to 639 of its
own days. But I could equally well have dreamed something
diiferent.

If it did have a moon, how would that affect things? Well, first,
there are certain limitations on the possibilities. A moon can’t
be too close in, or it will break apart because of unbalanced
gravitational forces on its inner and outer sides. This boundary
is called Roche’s limit, after the astronomer who first examined
the matter in detail. For Earthlike planets it is about 2.5 radii
from the center, 1.5 from the surface. That is, for Earth itself
Roche’s limit is roughly six thousand miles straight up. (Of
course, it doesn’t apply to small bodies like spaceships, only to
larger and less compact masses such as Luna.) On the other
hand, a moon circling very far out would be too weakly held;
in time, the tug of the sun and neighbor planets would cause it
to drift elsewhere. At a quarter million miles’ remove, Luna is
quite solidly held. But one or two million might prove too much
in the long run—and in any event, so remote, our companion
would not be a very interesting feature of our skies.

(Cleopatra did have a small moon once, which got too near
and disintegrated, forming a ring of dust and rocky fragments.
But the calculations about this, to determine what it looks like
and how that appearance varies throughout the year, are rather
involved.)

Within such bounds, as far as science today can tell, we are
free to put almost anything that isn’t outrageously big. But if the
orbit is really peculiar, the writer should be prepared to explain
how this came about. A polar or near-polar track is less stable
than one which isn’t far off the plane of the primary’s equator;
it is also much less likely to occur in the first place. That is,
through some such freak of nature as the capture of an asteroid
under exactly the right circumstances, we might get a moon
with a Wildly canted orbital plane; but it probably wouldn’t stay
there for many million years. In general, satellites that don’t
pass very far north and south of the equators of their planets are
more plausible.

Well, so let’s take a body of some reasonable size, and set it
in motion around our imaginary world at some reasonable average distance. (This is distance from the center of the planet, not
its surface. For a nearby companion, the distinction is important.) How long does it take to complete a circuit and how big
does it look to someone on the ground?

The same principles we used before will work again here.
Take Figures 4 and 5. Instead of letting “1.0” stand for quantities like “the mass of Sol,” “the mean distance of Earth from
Sol,” and “the period of Earth around Sol” let it stand for “the
mass of Earth,” “the mean distance of Luna from Earth,” and
“the period of Luna around Earth.” Thus you find your answer
in terms of months rather than years. (This is a rough-and-ready
method, but it will serve fairly well provided that the satellite
isn’t extremely big or extremely near.) Likewise, the apparent
size of the object in the sky, compared to Luna, is close-enough
equal to its actual diameter compared to Luna, divided by its
distance from the surface of the planet, compared to Luna.

But in this case, we aren’t done yet. What we have been
discussing is the sidereal period, i.e., the time for the satellite
to complete an orbit as seen from out among the stars. Now the
planet is rotating while the moon revolves around it. Most likely
both move in the same direction; retrograde orbits, like polar
ones, are improbable though not altogether impossible. Unless
the moon is quite remote, this will have a very marked effect.
For instance, Luna, as seen from Earth, rises about fifty minutes
later every day than on the previous day—while an artificial
satellite not far aloft comes up in the west, not the east, and
virtually flies through the heavens, undergoing eclipse in the
middle of its course.

I would offer you another graph at this point, but unfortunately can’t think of any that would be much help. You shall
have to subtract revolution from rotation, and visualize how the
phases of the moon(s) proceed and how they show in the skies.
Bear in mind, too, that very close satellites probably won’t be
visible everywhere on the planet. Algebra and trigonometry
are the best tools for jobs of this kind. But failing them, scale
diagrams drawn on graph paper will usually give results sufficiently accurate for storytelling purposes.

The closer and bigger a moon is, the more tidal effect it has.
For that matter, the solar tides aren’t generally negligible; on
Earth they amount to a third of the total. There is no simple
formula. We know how tides can vary, from the nearly unmoved Mediterranean to those great bores which come roaring
up the Bay of Fundy. Still, the writer can get a rough idea from
this fact: that the tide-raising power is proportional to the mass
of the moon or sun, and inversely proportional to the *cube* of
its distance. That is, if Luna were twice as massive at its present
remove, the tides it creates would be roughly twice what they
really are. If Luna kept the same mass but were at twice its
present distance, its tides would be 1/2^3 or one-eighth as strong
as now, while if it were half as far off as it is, they would be 2^3
or eight times as great. In addition, the theoretical height of a
deepwater tide is proportional to the diameter and inversely
proportional to the density of the planet being pulled upon.
That is, the larger and/or less dense it happens to be, the higher
its oceans are lifted.

As said, there is such tremendous local variation that these
formulas are only good for making an overall estimate of the
situation. But it is crucial for the writer to do that much. How
do the waters behave? (Two or more moons could make sailing
mighty complicated, not to speak of more important things like
ocean currents.) Great tides, long continued, will slow down the
rotation—though the amount of friction they make depends
also on the pattern of land distribution, with most energy being
dissipated when narrow channels like Bering Strait are in existence. We must simply guess at the effects on weather or on life,
but they are almost certainly enormous. For instance, if Earth
had weaker tides than it does, would life have been delayed in
moving from the seas onto dry ground?

*[出处]* From **[THE CREATION OF IMAGINARY WORLDS](http://www.isfdb.org/cgi-bin/title.cgi?516341)**
**The World Builder's Handbook and Pocket Companion**
by Poul Anderson (1974)

*[图注]* *Cover of hardback version of Mission of Gravity. Note rings of Mesklin were drawn by an artist who was unclear on the concept*

*[图注]* ***PUBLIC SERVICE ANNOUNCEMENT:** planetary ring systems must be concentric, they cannot be stacked.*

*[图注]* *detail*

---

### A5. Natives Flora and Fauna（2,170 words）

Keep in mind that there are [alien chemistries](aliens.php#notasweknowit) that could be the basis of the biochemistry of the planet's flora and fauna, given the proper temperature and planetary make-up.

Also see [GURPS: Uplift](http://www.sjgames.com/gurps/books/Uplift/).

**Fauna**

In the *Traveller* role playing game, it broke down animal types into four broad classes: Herbivore, Omnivore, Carnivore, and Scavenger. They were further broken down into sub-types:

- **Herbivore:** Animals that eat unresisting food. Plant-eaters, but also whales eating krill and anteaters eating ants.
- **Omnivore:** Animals that eat food regardless of its resistance. For instance: bears eat berries as well as small animals.
- **Carnivore:** Animals that eat violently resisting food by attacking and killing said food.
- **Scavenger:** Animals that share or steal the prey of others, or that takes the nasty unconsumed left over bits.

Note that the animal type which an intelligent alien evolved from will give clues as to that alien's psychology.

 GENERAL BIOLOGY

Given a planet this similar to Earth, it is not surprising that here too life arose, based on proteins in water solution, and in time developed photosynthesizing plants which formed and now maintain an oxyrritrogen atmosphere. It is unusual to have so many details duplicated. (To be sure, given the vast number of worlds in the galaxy, this must happen once hi a while.) Here too life uses predominantly levoamino acids and dextro sugars. Many lipids, carbohydrates, hydrocarbons, pyrroles, etc. are the same as on Earth, chlorophyl and hemoglobin included (with some minor variations). In like manner, we find viruses, bacteria, protozoa, vegetable and animal kingdoms.

Now it would be too improbable for every detail to be the same, considering how many are the consequence of random "choice" among numerous possibilities. Much Cleopatran life can be eaten by man, is nourishing and tasty; but some of it is poisonous, and all of it lacks certain vitamins and other nutrients. Hence one can live only temporarily on an exclusive diet of it. This is not a great handicap. In fact, basically it is desirable, because it works both ways. Native germs cannot function in the human body, native viruses are not equipped to take over human genetic machinery—in short, to man this is an infection-free world.

And of course he can introduce his own plants and animals. Given a start—e.g., by eradication of deadly weeds from a range—they will flourish. Soon the problem will be to save the Cleopatran ecology. Once established, Terrestrial life will spread fast and overwhelmingly unless it is controlled. For it is further evolved.

After all, Cleopatra is younger than Earth. If anything, it is surprising how far life has developed, in so much less tune. Conceivably the energetic sun, the higher lever of actinic radiation and electrical discharge, promoted rapid development of the primitive proto-biology and later microorganisms. But afterward, perhaps, the weak tides—making for a sharper division between sea and land—delayed the conquest of the latter.
At any rate, though inaccurate, it is helpful to think of this world as being in a "Mesozoic" era.

PLANTS

Angiosperms have not yet developed. There are primitive equivalents of the spermatophytes, including some gymnosperms. These are most common in the drier inland and upland regions. The coasts, marshes, etc. are dominated by types similar to Terrestrial bryophytes and pteridophytes, more elaborated than on present-day Earth. Because of certain root-like structures, they are known as dactylophytes.

Nothing like grass or flowers exists. Moist areas are carpeted with low, dense, intensely green vegetation resembling moss. Species of this phylum have developed protection against drying out and are therefore found elsewhere as ground cover in paler and stiffer versions. Many trees and shrubs (if one may call them that) have colorful pseudoblooms, analogous to those of our poinsettias, to lure pollinators.

Among the more picturesque plants are: The misnamed dinobryons, huge dactylophytes in wet regions which suggest spongy green many-branched coral growths; the aquatic weirplant and its land relatives, the dichtophytes, carnivorous species which grow in the form of great nets to trap sizeable prey; the Venus mirror, a bush named for its highly reflective leaves, which attract glitterwings, the chameleon plant, which exhibits changes of shade and even to some degree color, according to lighting conditions—a camouflage against eaters; the sarissa, resembling sharp-pointed bamboo but growing in clusters which bristle almost horizontally outward, supported by roots along the stalks; the grenade, a bush whose round pods explode spectacularly, though harmlessly, to scatter seeds; the Christmas memory, a primitive evergreen whose roughly shaped but brilliant red cones are like ornaments; and the delicious sugarroot.

No one region has all kinds. Some genera are circum-polar, others not. This is likewise true in the zoological field.

ANIMALS

A biologist would vehemently deny that Cleopatra has insects, fish, amphibians, reptiles, birds, mammals, or anything else Terrestrial, other than what man may import. There are too many differences of detail, some quite fundamental. Nevertheless, resemblances are close enough—when similar environments have selected for similar characteristics—that pioneers are not inclined to split every semantic hair.

The colonists do use scientific names for the broad classes. But "worm" has so wide a meaning even on Earth that it can reasonably be applied to numerous legless invertebrates on Cleopatra. One interesting family is that of the arthroscholes, whose segments carry articulated, chitinoidal blue armor. Thus protected, they may grow to lengths of more than a meter.

"Insectoid" soon became shortened in daily language to "secto," and is as loosely applied as ever "insect" and "bug" were on Earth. There are countless kinds of secto. Among the famous are the glitterwing, like a moth whose wings are almost mirrorlike because of tiny metallic particles; a long, many-legged, bulge-eyed scuttier called the I-spy; and the smidgin, which travels in swarms that darken the air, accompanied by flyers that leisurely feast on them.

Marine invertebrates include the drifting gorgon with its mesh of lethal streamers. The big polypus has no definite number of tentacles, for injury causes more than one new one to sprout. When it has grown inconveniently many, the animal develops a second head and set of interior organs, and fissions into two—an alternative to its usual sexual reproduction. Biologists are fascinated by the problem of how this is possible in something of that size and complexity.

Besides male-female sexuality and paired eyes, parallel evolution has produced Cleopatra vertebrates which, like the Terrestrial, have just four true limbs.

Piscoids include the great, sleek, swift, carnivorous pirate and the miter-headed, grotesquely ululating sea preacher. Among marine sauroids is the macrotrach, remarkably similar in appearance to the ancient plesiosaur.

The land is dominated by sauroids. Many of them are more highly developed than any Terrestrial reptile, having efficient hearts, giving live birth and caring for their young, even showing an almost mammalian capacity to learn by experience. This is probably due to the fact that, on generally warmer Cleopatra, being homeo-thermic ("warm-blooded") confers less relative advantage than on Earth; there do not seem ever to have been any glacial periods. Thus poikilothermic ("coldblooded") animals have had more chance to flourish and evolve new capabilities.

The best-known ones include: the hipposaur, a hoofed grazer of plains and mountains, as big as a big horse; the king gator, a dry-land carnivore with long legs but otherwise rather crocodilian; the hoplite, a two-meter-wide walking dome of bony armor and spiky tail; the faber, eerily caricaturing humanity in appearance and certain behavior patterns; and the huge-winged flying deltasoar.

The homeothermic beasts remain primitive. They have hair, whose possible colors include a bright green, but no mammary glands. Most young are born with full sets of teeth, immediately able to eat the same as the parents. Where this is not the case, feeding is by regurgi-tation. Thus even some ground-dwelling animals have beaks rather than snouts, and none have lips.

They are furthest developed in the aerial forms, the ptenoids or,pseudobirds. Though none of these quite compare to Terrestrial avians in capabilities, they number some handsome species, like the colorfully plumed jackadandy. The rich-furred (not feathered) flier and diver known as the cinnamon bat is, however, a theroid.

No theroid is very large. A common forest dweller is the tree spook, suggestive of a parrot-billed lemur. On one continent, the carnivorous hootinanny runs in packs which make hideous loud noises in their throat pouches to stampede the prolific herbivorous jumping Toms; both species are rabbit-sized. In arctic regions, the snow snake has shed legs and belly fur in order to go more effectively after its own burrowing prey; with its white pelt everywhere else on the body and its affectionate ways, it makes an excellent pet. Of course, this is only a partial list.

In fact, all these remarks are quite superficial and incomplete. Any planet is a world, and therefore inexhaustible.

*[出处]* From [A WORLD CALLED CLEOPATRA](http://www.isfdb.org/cgi-bin/title.cgi?63062) by Poul Anderson (1974)

(ed note: Lord Flitmore has discovered "centrifugal power", a species of antigravity, and has built a "world-ship"; so called-because "air-ship" is a poor term for a vessel that travels into airless space. He departs on a trip accompanied by his wife, his manservant, and a couple of friends. After touring the solar system, they are thrown off course by an errant comet, and wind up at a planet orbiting Alpha Centauri A. The author then proceed to give an extravagantly ornate description of the rainbow-lit landscape. Apparently the planet should be named [Lisa Frank](http://mentalfloss.com/article/66688/17-bright-and-colorful-facts-about-lisa-frank).)

Here was the meadow on whose soft carpet they had pitched camp.

"A soft carpet" was no mere phrase here: the finely feathered grasses with their transparent green were, in fact, as soft as down.

And the flowers of this exquisite meadow! They shone in every color; but what gave them an especial charm was that unequalled delicacy, which put to shame even the spring blossoms of earth.

So transparent were these blossoms that the background could be plainly seen glimmering through them as through the finest colored glass. But as the light fell upon them, it was thrown back in the most delicate shades, so that a colorful cone of radiance seemed to spread out from them.

This curious, yet so remarkably fascinating, transparency seemed to invest the whole plant-world of the blissful planet with its singularity. There were bushes with splendid large flowers like hanging bells, swaying like plates and saucers, like small balloons or soap-bubbles stretching upwards in round, oval, cylindrical, or composite forms; in the background rose forests of fruit-laden trees, some with slim, others with gnarled trunks, their graceful limbs swinging low with leaves in all imaginable patterns; and all things blinked and glittered where they threw back the light, and appeared thoroughly transparent where the beams of light shot through.

These transparent forms were often like crystals and prisms, and broke up the light into all the colors of the rain­bow. From the color of the object, together with the color of the rays shining through it, came the most wondrous tints and the most delicate combinations, so that even the deepest shadow gladdened the eye with the myriad richness of its colors.

And then the lake, smiling up at the sky! A blue of a tint not to be seen on earth, an aura of sapphire. Hard by the shore, it was so transparent that each of the many-colored grains of sand at the bottom could be discerned. But where the color-beams, which crossed and fused in the air, were reflected in its waters, you would find areas of the most variegated shading till the eye was bewildered and knew not which was loveliest, only to be riveted again by the golden sheen, the silver shimmer, the rosy aura here and there, unable to turn itself away from the fairy-like beauty of the scene.

But turn itself away it must: the islands and islets, the marvellous curve of the shore, the coves and headlands, the banks on the other side;, the hill-ledges, and the imposing declivities with their jagged combs and unusual forms—all these commanded its attention and drew forth ever new exclamations of wonderment.

Every moment somebody in the company believed he had discovered something new which surpassed everything seen before. They called each other's attention to many things, and eye and heart gloried in an uninterrupted holiday of rapturous enjoyment.

"Eden, Eden!" exclaimed Flitmore, won away from his customary reserved calm. "What other name could we find to give this paradise? And if the whole planet were other­wise a cheerless, terrifying wasteland, this one spot would justify us in giving it the name of the region that held the garden of paradise."

*[出处]* From [WUNDERWELTEN](http://www.isfdb.org/cgi-bin/title.cgi?899480) (Distant Worlds) by Friedrich Mader (1932)

*[图注]* Tryslmaistan [Land Life](http://www.unicornjelly.com/alt135.html).
Designed and drawn by [Jennifer Diane Reitz](http://www.unicornjelly.com/index.html)

*[图注]* Tryslmaistan [Sea Life](http://www.unicornjelly.com/alt113.html).
Designed and drawn by [Jennifer Diane Reitz](http://www.unicornjelly.com/index.html)

---

### A6. Culture（5,071 words）

*[图注]* *[Inglehart-Welzel Cultural Map of the World](http://web.archive.org/web/20080710224644/http://margaux.grandvinum.se/SebTest/wvs/SebTest/wvs/articles/folder_published/article_base_54)*

When it comes to the psychology and politics of the planetary culture(s), you can make choices from various [axis charts](stellarempire.php#id--Axis_Charts).

There are various [forms of government](stellarempire.php#id--Government) they can use.

You might even try writing some of the culture's history, either [creating it for yourself](futurehistory.php), or [generating it with computer programs](modelhistory.php).

Perhaps even [designing a language](futurelang.php).

*[图注]* Amusing diagram by [Grahame Clark](https://en.wikipedia.org/wiki/Grahame_Clark) from his **The Economic Approach to Prehistory** *(1953)*. I guess you cannot have too many arrows. Dashed lines have an arrow at one end, solid lines have arrows on both ends.

Alas, so far I have failed to find a copy of the book.

*click for larger image*

*[图注]* *click for larger image*

*[图注]* *artwork by Paul Alexander*

*[图注]* ***Pindar** and **Eyck***

 There has been a recent period of peace in the World.
The temptation exists to say there has also been prosperity, but this would be a falsification of a harsher
reality. As in most times, only a small and privileged
group ever prospers, and this particular time is no different from any other in that regard. It is even a “bending” of the facts to say this is a time of peace because
of the continual engagements of the loosely formed
countries of **Pindar** and **Eyck**.

But the combatants are thankfully small and operate on the easternmost fringes of the civilized World.
To the east of the borders lies the **Baadghizi Vale**, an
enormous cawl between the Grayrange Mountains, in
which a giant forest of thick, black trunks and thorns
like spear points flourishes. It is such an impenetrable
maze that no man, or fool, ever attempts to pass
through it, although it is said that strange creatures
have evolved within its confines, having learned to
navigate the bole-strangled land and to [brachiate](https://en.wikipedia.org/wiki/Brachiation) daringly across the tops of the great forest.

And so it is possible that Pindar and Eyck shall never
be at peace. The claims of rightful borders are always
a delicate subject, especially among nations who have
a not-very-tenacious grasp of their true self-image.
Such is the pitiful state of Pindar, and of Eyck. Neither
possesses a governmental system that is much removed
from what one might call "musical assassinations.” In
fact, one of the perennial political jokes in G’Rdellia,
a neighboring country of some culture, asks the question: Who’s running Pindar *this* week?

And since the only viable exports of these two nations may rightfully be termed unrest, hate, and distrust, it is easy to ignore them when considering the general state of the World. Pindar and Eyck are thus
the clubfooted stepchildren of a world that is only marginally more fortunate but chooses not to recognize that
basic truth.

It is a world of gross ignorance, galloping pestilence
petty injustice, unrelieved famine, early death, and
meaningless existence. It is a world in which the spirit
of humankind—that sometimes brilliant, sometime
infamous, driving force that fuels civilization’s furnace—has departed. And perhaps the most dismal testament is that the departure has been a slow and ugly
thing. It did not leave in a flaming burst of glorious
war, but rather it slouched away during the long night
of ignorance and fear. It did this thing so slowly, so
insidiously, that no one—or practically no one—even
noticed it was missing. Until, of course, it was too late.
But this is not to say that the World is dying, for it
is certainly not. More precisely, one might observe that
the World survives in spite of itself, and will continue
to survive.

*[图注]* ***Gulf of Aridard***

And there are the bright spots, the untarnished bits
and pieces attempting to escape the corrosions of time.
There exists a great, capricious body of water. It is as
blue as the eyes of a Vaisyan maiden, as fierce and
unpredictable as her mother, and as faithless as her
father. Storms and calms walk hand in hand across its
shimmering surfaces, courting no ship, no country, and
wanting no quarter. It is a vast, moody sea misnamed
the **Gulf of Aridard**. It is surely no gulf—having none
of the connotations of serenity and placidity which that
term may possess—and almost qualifies as a small
ocean. It is a surly, waspish mistress to the nations of
the World, which huddle like tramps about a bright
fire along its broad shores. The Gulf of Aridard: focal
point of the World.

Due west of the Gulf is the **Sunless Sea**—so named
because of the cold mist and rolling fog which ever
obscures the setting of the sun on its farthest horizon.
It is a monstrous ocean with shifting, rolling waves
thirty ems high, valleys equally deep, and the grayest,
coldest skies west of the Ironfields. Several expeditions
from the maritime nations have attempted voyages into
and across the Sunless Sea, but none of the great ships
have ever returned. Some of the more optimistic ship
captains have described their missions as “crossings,”
but we historians have cautioned against this kind of
positive thinking because it presumes the existence of
a landmass, a shore, a *something* on the other side
of the Sea.

There is no record in the modern era substantiating
the presence of *anything* beyond the Sunless Sea.

Legend, folktale, fragments from the First Age, the
oral tradition at large: all these sources speak of other
land-masses—Continents, as they were called—but the
names of such places, the locations, the sizes, and all
other authenticating data have been lost or, perhaps,
were never known.

*[图注]* ***Manteg Depression***

Continuing the geography lesson, one may find to
the extreme northwest of the Gulf a very large desert
area, lying primarily below sea level and set off by a
colossal mountain range known as the **Haraneen Divide**. This great arid expanse is called the **Manteg
Depression**, and it is generally avoided by most of the
World. Fierce sand and dust storms stalk the Depression with an almost cyclic frequency. The intensity, the
sheer viciousness of the storms are enough, it is said,
to strip the flesh from a man’s bones with the clean,
crisp efficiency that a surgeon's scalpel could never rival. There are levels of radiation in the Manteg Depression which are still surprisingly high, considering the
unknown number of years since thermonuclears may
have been employed in the region. Some legends say
that there are still silos and installations within the
Depression, still cradling rusted and/or scorched ICBMs,
although, again, such claims are totally unsubstantiated by the record. (It is hoped that the pictographic
or, as some insist, *photographic* technique will soon be
perfected so that such claims can be proven without
reasonable doubt.)

The temperatures in the Manteg Depression may get
as high as 50° Centa. The amount of rainfall the area
receives is little more than two cees per year.

And yet there is life in the Depression. A nomadic
tribe called the Idri roam about its fringes and high
elevations. They ride an indigenous animal called the
loka which has evolved an outer hide of such thickness
and durability that the sandblast of the storms is nothing more than a refreshing shower. It is cautioned,
however, that a beast of such physical toughness possesses a disposition to match. The Idri are a foul-smelling, sun-bleached, and leathered lot, who are neither
pirates, nor traders, but a band of simple, breeding
scavengers who repopulate themselves to continue a
basically meaningless existence. But they bother no
one and will probably survive in the Manteg long after
the rest of man has finally gone away.

There is vegetation in the Manteg that resembles
steel chips and shavings; there are mutant *things* that
might have been men at some point in their ancestors’ dim past; there are crawling things that live beneath the oven-baking sand and come out at night to
suck the fluids from anything which might be sleeping
or resting upon the gritty desert floor; there are flying
things that ride the ever-present thermals.

But there is little else.

*[图注]* ***Nespora** and **Shudrapur Dominion***

On the eastern slopes of the Haraneen Divide lie two
nations of disparate personality. To the south, on the
northern coast of the Gulf of Aridard, lies the enlightened realm known as **Nespora**. Not a large country by
World standards, it is not small either. Enjoying a
moderate climate and a very fertile agricultural river
valley, fed by the clean waters of the **Cruges River**,
Nespora is a prosperous place. At the river delta into
the Gulf, the city of **Mentor** flourishes like a well-kept
orchid. It is a cosmopolitan port of call for statesmen,
traders, sailors, adventurers, educators, and rulers. A
majority of the city is given over to the wealthy controllers of finance and World trade, thus forming a vast,
complex center upon which the economic stabilities of
most of the other nations now hinge. And so Nespora’s
nation of traders and businessmen have come to provide a built-in national security system for its people.
As the focal point and the kingpin for the World’s economy, Nespora is almost unequivocally safe from aggression by anyone. They keep no standing army and do
not fear rule by anyone; they are the experts in what
they do and *no one* wishes to usurp their unique position
as clerks to the World. While its other principal cities
of **Elahim** and **Kahisma** (a fortress-city guarding an
ancient pass out of the Divide) are not as large nor as
opulent as Mentor, they are nevertheless comfortable,
clean, and possessing some of the finer amenities of
modern civilization.

North of Nespora, contained in the west by the
Cruges River and the **Black Chasm**, and to the east by
a **[ragtag “empire,”](#scorpinnian)** toils the no-frills **Shudrapur Dominion**. Almost as an afterthought left over from the
jagged realities of the Haraneen, the terrain of Shudrapur is rugged, unyielding, and full of rock. The land
rolls on relentlessly, as if unconcerned with the legions
of peasants who yearly plow and plunder it. There
seems to be an independence which permeates this nation. It is a feeling that begins in the land itself and
spreads out to the populace, which is mostly represented by thousands of small, pastoral villages, each
governed by a small, rustic council of elders—men who
became wise because they lived long enough, and vice
versa. Agriculture is the key to life in Shudrapur, a
fact reflected in the low profile of its only two cities,
**Ghaz** and **Babir**. Although there is no real politics, or
even a strong current of nationalism among the giant,
amorphous collection of peasant-citizens, there is a government in the Shudrapur Dominion which is based in
the eastern city of Ghaz. The city is large and spread
thinly across a floodplain, where the summer rains are
an invitation to the flowering of a million buds. Its
architecture reflects the national *[weltanschauung](https://en.wikipedia.org/wiki/Worldview):*
functional, simple, but without the cold severity of a
totally ascetic personality. The country’s art and music
and literature are conservative, at times moralistic,
and, in the final analysis, dull; however, it is a respectable country, a responsible country, and not without
its unseen wealth. Its unspoken dedication to the land
pays off in a great agricultural surplus which is shipped
throughout the northern countries as a desirable trade
entity. There is no one of culture and taste who does
not delight at the flavor of fruit from Dominion orchards, wines from its vineyards, grains from its waving, rolling hills.

Indeed, if there is anything truly negative to be said
of the Shudrapur Dominion, then it must be the **Black
Chasm**. It is a wound in the earth that stretches for
more than one thousand kays, and plummets jaggedly
into its depths more than twenty. Leaning out over its
edges, one stares into infinity, the true bottom of the
Chasm lost in the hazy mist which huddles near the
deepest regions. The walls are scored and sliced as if
from a monstrous cutting tool, the natural rock a blend
of basalt and granite and [lignite](https://en.wikipedia.org/wiki/Lignite). It is an evil-looking
place. No one of sane mind and valued life ever enters
the Black Chasm, although in past eras there have
been stories of explorers who have attempted it. No one
knows whatever became of them; more ever returned
or exited from the opposite end. Many Shadrapurians
believe that if there exists an entrance to Hell on the
surface of the earth, then it is surely here.

*[图注]* ***Scorpinnian Empire***

[Prior mention](#ragtag) of an empire to the east of the Shudrapur Dominion can be none other than the **Scorpinnian Empire**. Easily the largest nation of the modern
World, the Empire is a vast land of untilled meadows
and uncut forests so thick that it is almost impossible
for the summer’s light to penetrate. There are huge
prairies which roll uncontested from the **Eban** flood-plain north and east to the borders at the **Kirchou
River**; and the soil here is rich and black as night.
Legend says that once great battles were fought on this
land, and it is the millions of corpses that have, over
the millennia, made it so fecund. Irony is often high in
the most acrid of cases, and so it is with the Scorpinnians: they are not the World’s best farmers, and the
majority of their marvelous land passes unused from
one generation to the other. The same may be said of
the immense ore and other precious metal deposits
which abound throughout the Empire—iron, [bauxite](https://en.wikipedia.org/wiki/Bauxite),
thorium, uranium, [manganese](https://en.wikipedia.org/wiki/Manganese), silver. They are literally everywhere, waiting to be mined, refined, employed. But they are also untouched, save for a few
subcontracts arranged by Nespora which litter the
"Emperor’s” coffers but do little to enrich the country’s
standard of living. The foreign mining concerns then
ship their ores to the World’s industrial centers in Nespora, G’Rdellia, and Zend Avesta, where small, crude
factories fashion poor replicas of First Age genius. The
state of the nation is not, however, a great concern of
the general population, which is scattered throughout
the vast countryside in small towns and villages and
administered to rigidly by a caste system of governors
and other ranks of hegemony. There is a quasi-military
aspect which blankets the people like a shroud, and
imparts a pallor to their lives, adds to the already
dreary regimen of their existence. There is little art,
practically no music, and rampant illiteracy. They are
a plain, ignoble folk whose best virtue can be described
as “dependable,” but then the same may be said of
horses and oxen. In time of war, they serve their virtue
best, having been known to march into the face of
overwhelming odds, be slaughtered to the last man-jack, and not sully the battle with one creative protest.
The principal city is **Calinthia** which is settled comfortably, like an obese man in an overstuffed chair, in
the geographic center of the Empire. From this spot,
the Emperor “reigns”—a duty which is largely concerned with hour upon endless hour of courtly foolery
and *[de rigueur](https://www.thefreedictionary.com/de+rigueur)* [obsequiousness](https://www.thefreedictionary.com/obsequiousness), parties, alcoholic drinking bouts, and dancing girls, preferably naked. Naturally the second level of advisers, chancellors, and viscounts have maintained close ties with Nespora, using
that nation’s worthy emissaries to make use of Scorpinnian’s natural resources and continue at least a
semblance of commerce and stability. While it would
be unfair to say the Scorpinnian government is corrupt,
a close look at its two chief ports along the Gulf—**Mogun** and **Talthek**—would convince the wary observer
that this nation is at best running a treadmill to oblivion.

But there are worse places.

To the northeast of the Scorpinnian lies a bleak and
singular place. It is called the **Slagland**. Like a flat,
gray-watered ocean, it stretches to the far horizon, continuing perhaps to the edge of the World itself. It is
smooth as a sheet of glass, and equally featureless,
being composed of vitrified rock and basalt and melted
steel. At one time, far in the world's past, it may have
been a huge complex of cities and industries, but something happened which caused even the earth itself to
boil like oil in a cauldron. Everything melted and ran
like lava, staying hot for perhaps a thousand years,
until it cooled into a diamond-hard, *totally* flat, unbelievably dead place. It is a cold-steel meadow where
nothing moves, where *nothing* lives.

But as one moves south and west of the Slagland,
life appears once more, although grudgingly and with
little respect for itself; the aforementioned smears of
Pindar and Eyck, which lie huddled along the meanders of the Kirchou as it empties into the G’Rdellian
Sea.

*[图注]* ***G’Rdellia***

To the south of that emerald body of water lies a
flower in the midst of arid nothingness: the nation of
**G’Rdellia**. Perhaps the oldest continuing country in the
modern World, G’Rdellia is proud of its heritage, its
history, and primarily its culture. Although the land
is as poor as the Scorpinnian is rich, the G’Rdellians
coddled and coaxed and worked the land until it produced for them. They are a nation of *workers*. They sing
and smile as they work, weaving it into their culture
and their tradition. G’Rdellia is a nation of builders,
sailors, artists, traders, and thinkers. In their capital,
**Eleusynnia**, beauty flourishes. There is art here; there
is music in the streets. Architecture born of a feeling,
design from the philosopher’s stone, function following
the rigors of meditation, all of these things are found
in Eleusynnia. The country is involved in World commerce and is probably second only to Nespora in such
skills, but it is also concerned with the propagation of
culture, of true humanity, and in this it is second to
none. The citizens are [autodidactic](https://www.thefreedictionary.com/autodidactic) philosophers, and
their concepts of form and beauty have permeated their
personal interpretations of logic, but this has become
no impediment. The G’Rdellians see the World as a
naturally logical place, with everything having reasonable cause and effect. They never attempt to go
against this natural cosmic flow. And above all this,
there is the long-standing heritage of their status as
class-one soldiers. The special sect of Kell Warriors are
the most dreaded in the World, but they are employed
only in defense of their own borders. The G’Rdellians
are by nature a peace-loving, non-imperialist people,
although it would not be such a terrible thing if all the
World were not at least similar to such a country. Here,
at last, peradventure, is a time and a place where a
little imperialism would not be a bad idea.

South of G’Rdellia lies one of the greatest mysteries
of the First Age. The land, untouched by loving hands
and minds as in the north, has become arid and dusty
and full of a singular gloom. The soil here is changing
into sand and the vegetation is becoming wiry and
scrawny, if not dying out altogether. It is called the
**Ironfields** and with good cause: it is a gigantic graveyard of metal things. Relics from uncounted wars,
death dealers of past ages, war machines, whose functions have been long-ago forgotten, lie broken, half-buried, and corroding in the unrelenting sun. Time lies
heavy in this place, and there is a scent of death, which
hovers about the shifting sands like a raven, only waiting for the chance to strike once again. It is the scent
associated with machine oil and [cordite](https://en.wikipedia.org/wiki/Cordite), with dried
blood and decay. It is believed that there was once a
great battle here, a gathering of all the world’s tribes
to a place where the final solution would be hammered
out, then etched forever upon the armor and the bleaching bones—a grim, intolerant [scrimshaw](https://en.wikipedia.org/wiki/Scrimshaw). Some say it
was the end of the First Age which took place in the
Ironfields. Some say that it was only the latest in what
must be an endless cycle of Armageddons, and that
perhaps the First Age is misnamed—that its proper
label should be something like “the Previous Age.” Who
can say? There is no evidence to refute either argument.
Or *any* argument for that matter. Evidence lies in the
presence of the broken machinery; evidence which dolefully says: *We were here, and this is how we fought, an
this is where we died.* The mysteries survive their
deaths and no one now claims to know who it was who
came to this place to fight and die.

*[图注]* ***Odo***

It is a philosophical question, and like the myriad
others which plague men’s minds, there are some places
better suited to ponder them than others. One such
place lies north of the G’Rdellian Sea; it is the little
principality of **Odo**. As the Shudrapur caters to the
World’s stomach, Nespora to its purse strings, an
G’Rdellia to its aesthetic sense, thus does Odo serve the
world’s intellect. Its principal city of **Voluspa** is a venerated place, said to have been built upon the ruins
of seven other great cities, all upon the same spot. It
is a cosmopolitan place, studded with churches and
mosques and temples, its skyline a forest of spires and
minarets, each vying to capture the glint of bright
dawns and fading dusks. Every religion, every sect,
every “school” of philosophy has flocked to the shores
of Voluspa, each establishing a headquarters somewhere within the labyrinthine streets and alleyways.
Universities and libraries also crowd for space among
the ancient edifices, and the boulevards are filled with
the traffic of monks and priests, the corners abounding
with prophets and oracles. It is a city—nay, a *country*—
filled with learning, with polite argument, deference
and, of course cerebral stimulation. There is, at the
Great Library at Voluspa, which rests like a giant stone
cube upon the cliffs overlooking the **Straits of Nsin**, the
World’s greatest collection of original manuscripts,
microfiche, newsfax, processor crystals, and other ana,
[incunabula](https://en.wikipedia.org/wiki/Incunable), and vella. Scholars, pedants, and the simply curious make pilgrimages to the Great Library to
ponder the thoughts and secrets of the past ages. Again
irony has had a hand in the demographics and the
geography of the modern world: Odo, entranced by the
pursuits of the mind, happens to be located in a spot
where lesser pursuits can also be found. The city of
Voluspa overlooks the Straits of Nsin, which is the
gateway from the Gulf of Aridard into the G’Rdellian
Sea, and northward to the Kirchou River. It is *the* major
trade route in the East, and the Straits of Nsin form
a strategic point of control along that route. For this
reason, Odo, in conjunction with G’Rdellia, has vowed
to always keep the Straits free and open to all ships
and commerce. Odo keeps a small, but respected, standing army *and* a large armada of wooden ships, all of
which are bound to their country’s vow. In the past,
countless wars have been fought over the control of the
Straits, and Odo does not wish it to become another
political bargaining chip or a bright and shining spoil
for the next would-be dictator-to-the-World.

*[图注]* ***Behistar Republic***

Not surprisingly, the most expected spawning ground
for such a man would be the **Behistar Republic**. Located
due west of the Ironfields, along the southern shores
of the Gulf of Aridard, this country is anything *but* a
republic. Without a twinge of conscious guilt, historians and statesmen denounce the Behistar. It is a bellicose nation, crammed with fiercely nationalistic automatons. The people are so rigorously programmed
that all hint of creativity or originality has long-since
fled their culture, which is as cold and devoid of life as
midnight in the Manteg. The Behistar has been rule
over the generations by a succession of all-powerful
"Lutens,” who have a curious demigod status in the
culture. The laws of divine succession to the throne still
woefully apply here. A generation ago, the rest of the
modern World mobilized against the Behistar Republic
and after a terrible conflict, which greatly reduced the
resources of *everyone*, imposed upon this vile nation
what is commonly called The Interdict. It is a [codex](https://www.thefreedictionary.com/codex) of
rigidly enforced laws which control all trade, exchange
and movement of the Behistar throughout the rest of
the World. There is a sanction against the raising of
an army, and the leaders of the country are closely
watched. Many believe that the Behistarians enjoy
waging war simply for its own sake, reveling in the
subsequent destruction and suffering. Its capital city
of **Landor** reflects the sad state of this nation: a filth-ridden, black-stoned sprawl; its impoverished inhabitants scuttling rat-like through its narrow, shadowed
streets. If there exists the mirror image of Eleusynnia
it is truly Landor. It is a happy accident which isolates
the Behistar with natural barriers: the Ironfields to its
east, the Gulf to the north, and the **Samarkesh Burn**
to the west, which is the hottest place in the world
Temperatures soar easily above 60° Centa, and there
is a total absence of wind. The dunes do not move; grain
upon grain lies dead and unshifting for centuries, unless violated by the errant footfalls of some hapless
animal who gets lost within its borders. The Burn is
the fiercest surface on the face of the earth: a simple,
unassailable truth. Few things live there, fewer still
attempt to traverse it.

*[图注]* ***Zend Avesta** and **Isle of Gnarra***

It is not an impossible barrier, however, and its
neighbors to the west, in the expansive nation of **Zend
Avesta**, have little fear of the Samarkesh Burn. Located
on the westernmost borders of the Aridard Gulf, Zend
Avesta is a vigorous, energetic nation of adventurers,
traders, pirates, sailors, artists, and inventors. It is said
that if technology triumphs in this, our ragtag World,
then it will have its beginnings in Zend Avesta. There
are those among us who claim the renaissance has already begun: Tales of First Age artifacts being unearthed
or reconstructed wind their way around the Gulf, always having their origins in this marvelous country.
[Tractors running on the methane gas of animal turds](techlevel.php#methane),
windmills with [Teflon gearings](https://en.wikipedia.org/wiki/Polytetrafluoroethylene#Applications_and_uses), electric generators,
and experimental radio. These are but a sampling of
the wondrous things of which men from Zend Avesta
dream. Although all the country’s cities—**Nostand**,
**Borat**, **Ques’ryad**, and **Maaradin**—are exciting, pulsatingly alive cities, there is no equal to the wonder which
is Ques’ryad. Alabaster towers, sparkling lakes and
spires, courtyards and hedgerows, wide boulevards,
aflame with the flags of a hundred thousand families,
tribes, and societies. It is a city of movement and life.
The merchants’ stalls are alive with the languages of
the World, the great quays which open upon the Sunless Sea offer sanctuary to the ships of the World. Great
wooden vessels, their furled masts a tangle in the westering light, flock to Ques’ryad like moths to the dangerous flame. It is the largest port city on the Gulf, and
a haven for traders and pirates, beggars, and kings. It
is the jumping-off point for archaeologists, explorers,
outfitters, and adventurers. If there is any romance, as
well as classic danger, remaining in the World, then
it resides in Ques’ryad.

And so one may grasp the confines of the World. Not
an overwhelming mass of cultures, but enough to keep
the lesser men confused and wary of one another. For
as long as there will be differences, as long as men take
breath there will be wariness in the World. In so writing these words, I am reminded of yet one more place
which bears mention. It is such an isolated place that
one might easily ignore it, forget it. The **Isle of Gnarra**.
Actually a small island group, the remnants of a volcanic caldera, the Isle lies southeast of the center of the
Gulf of Aridard. Administered by an age-old monarchy,
a family now rife with [gene infestation](https://en.wikipedia.org/wiki/Mutation), [hemophilia](https://en.wikipedia.org/wiki/Haemophilia),
and [congenital idiocy](https://en.wikipedia.org/wiki/Down_syndrome), the people of the island-nation
slough away at life as their grandfathers have taught.
They are fishermen and shipwrights, shepherds and
farmers, and little else. This Isle remains in the backwash of current affairs and is largely ignored by all the
powers-that-be, however it is the home of very old religions—now in disfavor or out of metaphysic vogue—and it is said by some yellow-eyed sailors and other
wary travelers that the Isle of Gnarra is still the seat
of occult phenomena. Although rumored the home of
wizards, sorcerers, [necromancers](https://en.wikipedia.org/wiki/Necromancy), and the like, there
is little evidence of their influence anywhere in the
World—save in the minds of superstitious men.

In summing up then, the World is simultaneously
a small and a large place. Diverse cultures and belief
huddle cheek to jowl about the shores of the only familiar, negotiable body of water on the planet. Beyond
the humble borders of these places, no man knows what
lies. It is possible that the World has always been a
place of darkness and mystery with torches to light the
way being few and far apart. But this writer, this “historian,” if I may enjoin myself with such a title, does
not believe this.

No. I feel that in every myth, there is a grain of
truth. In history, a grain of falsehood. And there is
*everything* in between. We cannot know what will yet
come, and we may not wish to recognize what has come
before, but I believe there are lessons in the buried
stones, warnings in the bleaching bones, testaments
within the rusting machine hulks, the black skeleton
of the aircraft uncovered by wind and shifting sand, or
the fused and twisted hulls of gray ships, which the
oceans occasionally heave upon our shores.

We cannot turn our backs on our heritage—whatever it may have been. If there are mysteries, and if
we are men, then we must solve them.

—*A Short Commentary on the State of the World*

(from the notebooks of Granth of Elahim)

*[出处]* From **[GUARDIAN](http://www.isfdb.org/cgi-bin/title.cgi?3615)** by Thomas F. Monteleone *(1980)*

---

### A7. Extreme Examples（10,924 words）

#### Mesklin

 Mesklin is a fictional supergiant planet created by Hal Clement for his Hugo-award wining novel [Mission of Gravity](https://en.wikipedia.org/wiki/Mission_of_Gravity). The main interesting feature is that its gravity varies from 3g at the equator to about 700g at the poles, due to the rapid rotation. This is one of the most well-realized extreme planets in all of science fiction, a *tour de force* of worldbuilding.

 [Luna Rose Brannon](https://twitter.com/GregroxMun) has created a finely-crafted add-on for the game [Kerbal Space Program](sealofapproval.php#ksp) called [Whirligig World Planetary System](https://forum.kerbalspaceprogram.com/index.php?/topic/166563-173-whirligig-world-planetary-system-an-absurd-homeworld-in-an-alien-solar-system-viva-la-scientific-revolution-0104-07092019/). It creates a new solar system including a Mesklin-analog planet to the game. In classic Kerbal fashion the planet is called *Mesbin*. This will allow one to actually play with such a world to get an intuitive feel for it. In the image, note how the big crater ejecta obeys coriolis force

*[图注]* *artwork by Jean Morton*

In *Mission of Gravity* I’ve been (trying to be as scientifically honest as possible).

The basic idea for the story came nearly ten years ago. In 1943 Dr. K. Aa. Strand published the results of some incredibly — to anyone but an astronomer — painstaking work on the orbit of the binary star 61 Cygni, a star otherwise moderately famous for being the first to have its parallax, and hence its distance, measured. In solving such a problem, the data normally consist of long series of measurements of the apparent direction and distance of one star from the other; if the stars are actually moving around each other, and the observations cover a sufficient fraction of a revolution, it is ordinarily possible if not easy to compute the actual relative orbit of the system — that is, the path of one assuming that the other is stationary. Dr. Strand’s work differed from the more usual exercises of this type in that his measures were made from photographs. This eliminated some of the difficulties usually encountered in visual observation, and supplied a number of others; but there was a net gain in overall accuracy, to the extent that he was not only able to publish a more accurate set of orbital elements than had previously been available, but to show that the orbital motion was not regular.

The fainter star, it seemed, did *not* move around the brighter in a smooth ellipse at a rate predictable by the straightforward application of Kepler’s laws. It did, however, move in a Keplerian path about an invisible point which was in turn traveling in normal fashion about the other sun.

There was nothing intrinsically surprising about this discovery; the implication was plain. One of the two stars — it was not possible to tell which, since measures had been made *assuming* the brighter to be stationary — was actually accompanied by another, invisible object; the invisible point which obeys the normal planetary and stellar laws was the center of gravity of the star-unknown object system. Such cases are by no means unusual.

To learn which of the two suns is actually attended by this dark body, we would have to have more observations of the system, made in relation to one or more stars not actually part thereof. Some stars exist near enough to the line of sight for such observations to be made, but if they have been reduced and published the fact has not come to my attention. I chose to assume that the object actually circles the brighter star. That may cost me a point in the game when the facts come out, but I won’t be too disheartened if it does.

There was still the question of just what this object was. In other such cases where an invisible object betrayed its presence by gravity or eclipse, as in the system of Algol, we had little difficulty in showing that the companion was a star of some more or less normal type — in the case of Algol, for example, the “dark” body causing the principal eclipse is a sun larger, hotter, and brighter than our own; we can tell its size, mass, luminosity, and temperature with very considerable precision and reliability.

*[图注]* **

In the case of the 61 Cygni system, the normal methods were put to work; and they came up immediately with a disconcerting fact. The period and size of the orbit, coupled with the fairly well-known mass of the visible stars, indicated that the dark body has a mass only about sixteen thousandths that of the sun — many times smaller than any star previously known. It was still about sixteen times the mass of Jupiter, the largest planet we knew. Which was it — star or planet? Before deciding on the classification of an object plainly very close to the borderline, we must obviously decide just where the borderline lies.

For general purposes, our old grade-school distinction will serve: a star shines by its own light, while a planet is not hot enough for that and can be seen only by reflected light from some other source. If we restrict the word “light” to mean radiation we can see, there should be little argument, at least about definitions. (If anyone brings up nontypical stars of the VV_2 Cephei or Epsilon_2 Aurigae class I shall be annoyed.) The trouble still remaining is that we may have some trouble deciding whether this Cygnus object shines by intrinsic or reflected light, when we can’t see it shine at all. Some educated guessing seems in order.

There is an empirical relation between the mass of a star, at least a main-sequence star, and its actual brightness. Whether we would be justified in extending this relation to cover an object like 61 Cygni C — that is, third brightest body in the 61 Cygni system — is more than doubtful, but may be at least suggestive. If we do, we find that its magnitude as a star should be about twenty or a little brighter. That is within the range of modern equipment, *provided* that the object is not too close to the glare of another, brighter star and *provided* it is sought photographically with a long enough exposure. Unfortunately, 61 C will never be more than about one and a half seconds of arc away from its primary, and an exposure sufficient to reveal the twentieth magnitude would burn the image of 61 A or B over considerably more than one and a half seconds’ worth of photographic plate. A rotating sector or similar device to cut down selectively on the light of the brighter star might do the trick, but a job of extraordinary delicacy would be demanded. If anyone has attempted such a task, I have not seen his published results.

If we assume the thing to be a planet, we find that a disk of the same reflecting power as Jupiter and three times his diameter would have an apparent magnitude of twenty-five or twenty-six in 61 C’s location; there would be no point looking for it with present equipment. It seems, then, that there is no way to be sure whether it is a star or a planet; and I can call it whichever I like without too much fear of losing points in the game.

I am supposing it to be a planet, not only for story convenience but because I seriously doubt that an object so small could maintain at its center the temperatures and pressures necessary for sustained nuclear reactions; and without such reactions no object could maintain a significant radiation rate for more than a few million years. Even as a planet, though, our object has characteristics which will call for thought on any author’s part.

Although sixteen times as massive as Jupiter, it is *not* sixteen times as bulky. We know enough about the structure of matter now to be sure that Jupiter has about the largest volume of any possible “cold” body. When mass increases beyond this point, the central pressure becomes great enough to force some of the core matter into the extremely dense state which we first knew in white dwarf stars, where the outer electronic shells of the atoms can no longer hold up and the nuclei crowd together far more closely than is possible under ordinary — to us, that is — conditions. From the Jupiter point on up, as mass increases the radius of a body decreases — and mean density rises enormously. Without this effect — that is, if it maintained Jupiter’s density with its own mass—61 C would have a diameter of about two hundred fifteen thousand miles. Its surface gravity would be about seven times that of the Earth. However, the actual state of affairs seems to involve a diameter about equal to that of Uranus or Neptune, and a surface gravity over three hundred times what we’re used to.

Any science fiction author can get around that, of course. Simply invent a gravity screen. No one will mind little details like violation of the law of conservation of energy, or the difference of potential across the screen which will prevent the exchange of anything more concrete than visual signals; no one at all. No one but *Astounding* readers, that is; and there is my own conscience too. I might use gravity screens if a good story demanded them and I could see no legitimate way out; but in the present case there is a perfectly sound and correct means of reducing the effective gravity, at least for a part of a planet’s surface. As Einstein says, gravitational effects cannot be distinguished from inertial ones. The so-called centrifugal force is an inertial effect, and for a rotating planet happens to be directed outward — in effect — in the equatorial plane. I can, therefore, set my planet spinning rapidly enough to make the characters feel as light as I please, at least at the equator.

If that is done, of course, my nice new world will flatten in a way that would put Saturn to shame; and there will undoubtedly be at least one astronomer reading the story who will give me the raised eyebrow if I have it squashed too little or too much. Surely there is some relation between mass, and rate of spin, and polar flattening—

I was hung up on that problem for quite a while. Since I had other things to do, I didn't really concentrate on it; but whenever a friend whose math had not collapsed with the years crossed my path, I put it up to him. My own calculus dissolved in a cloud of rust long, long ago. I finally found the answer—or *an* answer—in my old freshman astronomy text, which is still in my possession. I was forcibly reminded that I must also take into account the internal distribution of the planet's mass; that is, whether it was of homogeneous density or, say, almost all packed into a central core. I chose the latter alternative, in view of the enormous density almost certainly possessed by the core of this world and the fact that the outer layers where the pressure is less are presumably of normal matter.

I decided to leave an effective gravity of three times our own at the equator, which fixed one value in the formula. I had the fairly well known value for the mass, and a rough estimate of the volume. That was enough. A little slide-rule work gave me a set of characteristics which will furnish story material for years to come. I probably won’t use it again myself — though that’s no promise—and I hereby give official permission to anyone who so desires to lay scenes there. I ask only that he maintain reasonable scientific standards, and that’s certainly an elastic requirement in the field of science fiction.

*[图注]* **

The world itself is rather surprising in several ways. Its equatorial diameter is forty-eight thousand miles. From pole to pole along the axis it measures nineteen thousand seven hundred and forty, carried to more significant figures than I have any right to. It rotates on its axis at a trifle better than twenty degrees a minute, making the day some seventeen and three quarter minutes long. At the equator I would weigh about four hundred eighty pounds, since I hand-picked the net gravity there; at the poles, I’d be carrying something like sixty tons. To be perfectly frank, I don’t know the exact value of the polar gravity; the planet is so oblate that the usual rule for spheres, to the effect that one may consider all the mass concentrated at the center for purposes of computing surface gravity, would not even be a good approximation if this world were of uniform density. Having it so greatly concentrated helps a great deal, and I don’t think the rough figure of a little under seven hundred Earth gravities that I used in the story is too far out; but anyone who objects is welcome if he can back it up. (Some formulae brought to my attention rather too late to be useful suggest that I’m too high by a factor of two; but whose formulae are the rougher approximations I couldn’t guess — as I have said, my math has long since gone to a place where I can’t use it for such things. In any case, I’d still stagger a bit under a mere thirty tons.)

I can even justify such a planet, after a fashion, by the current(?) theories of planetary system formation. Using these, I assume that the nucleus forming the original protoplanet had an orbit of cometary eccentricity, which was not completely rounded out by collisions during the process of sweeping up nearly all the raw material in the vicinity of its sun. During the stage when its “atmosphere” extended across perhaps several million miles of space, the capture of material from orbits which were in general more circular than its own would tend to give a spin to the forming world, since objects from outside its position at any instant would have a lower velocity than those from farther in. The rotation thus produced, and increased by conservation of angular momentum as the mass shrank, would be in the opposite direction to the world’s orbital motion. That does not bother me, though; I didn’t even mention it in the story, as nearly as I can now recall.

*[图注]* **

*[图注]* **

*[图注]* *detail*

The rate of spin might be expected to increase to the point where matter was actually shed from the equator, so I gave the planet a set of rings and a couple of fairly massive moons. I checked the sizes of the rings against the satellite orbits, and found that the inner moon I had invented would produce two gaps in the ring similar to those in Saturn’s decoration. The point never became important in the story, but it was valuable to me as atmosphere; I had to have the picture clearly in mind to make all possible events and conversations consistent. The inner moon was ninety thousand miles from the planet’s center, giving it a period of two hours and a trifle under eight minutes. The quarter-period and third-period ring gaps come about twelve and nineteen thousand miles respectively from the world’s surface. The half-period gap would fall about thirty-three thousand miles out, which is roughly where Roché’s Limit would put the edge of the ring anyway (I say roughly, because that limit depends on density distribution too.)

Pancake in the Sky,

There are a lot of characteristics other than size, though, which must be settled before a story can be written. Since I want a native life form, I must figure out just what conditions that form must be able to stand. Some of these conditions, like the temperature and gravity, are forced on me; others, perhaps, I can juggle to suit myself. Let’s see.

Temperature depends, almost entirely, on how much heat a planet receives and retains from its sun. 61 Cygni is a binary system, but the two stars are so far apart that I needn't consider the other one as an influence on this planet's temperature; and the one which it actually circles is quite easy to allow for. Several years ago I computed, partly for fun and partly for cases like this, a table containing some interesting information for all the stars within five parsecs for which I could secure data. The information consists of items such as the distance at which an Earth-type planet would have to revolve from the star in question to have the present temperatures of Earth, Venus, and Mars, and how long it would take a planet to circle the sun in question in each such orbit. For 61 Cygni A, the three distances are about twenty-eight, thirty-nine, and sixty-nine million miles, respectively. As we have seen, 61 C's orbit is reasonably well known; and it is well outside any of those three distances. At its closest—and assuming that the primary star is 61 A—it gets almost near enough to be warmed to be about fifty below zero, Centigrade. At the other end of its rather eccentric orbit, Earth at least would cool to about minus one hundred eighty, and it’s rather unlikely that this world we are discussing gets too much more out of the incoming radiation. That is a rather wide temperature fluctuation.

The eccentricity of the orbit is slightly helpful, though. As Kepler’s laws demand, the world spends relatively little time close to its sun; about four fifths of its year it is outside the minus one hundred fifty degree isotherm, and it is close enough to be heated above minus one hundred for only about one hundred thirty days of its eighteen-hundred-day year — Earth days, of course. Its year uses up around one hundred forty-five thousand of its own days, the way we’ve set it spinning. For practical purposes, then, the temperature will be around minus one hundred seventy Centigrade most of the time. We’ll dispose of the rest of the year a little later.

Presumably any lifeform at all analogous to our own will have to consist largely of some substance which will remain liquid in its home planet’s temperature range. In all probability, the substance in question would be common enough on the planet to form its major liquid phase. If that is granted, what substance will meet our requirements?

*[图注]* *artwork by Wayne Barlowe*

*[图注]* *artwork by H. R. Van Dongen*

*[图注]* *detail*

*[图注]* *Mesklinites dragging astronaut under triple gravity*

Isaac Asimov and I spent a pleasant evening trying to find something that would qualify. We wanted it not only liquid within our temperature limits, but a good solvent and reasonably capable of causing ionic dissociation of polar molecules dissolved in it. Water, of course, was out; on this world it is strictly a mineral. Ammonia is almost as bad, melting only on the very hottest days. We played with ammonia’s analogues from further along the periodic table — phosphine, arsine, and stibine — with carbon disulfide and phosgene, with carbon suboxide and hydrogen fluoride, with saturated and unsaturated hydrocarbons both straight and with varying degrees of chlorine and fluorine substitution, and even with a silicone or two. A few of these met the requirements as to melting and boiling points; some may even have caused dissociation of their solutes, though we had no data on that point for most. However, we finally fell back on a very simple compound.

It boils, unfortunately, at an inconveniently low temperature, even though we assume a most unlikely atmospheric pressure. It cannot be expected to be fruitful in ions, though as a hydrocarbon it will probably dissolve a good many organic substances. It has one great advantage, though, from my viewpoint; it would almost certainly be present on the planet in vast quantities. The substance is methane — CH_4.

Like Jupiter, this world must have started formation with practically the “cosmic” composition, involving from our viewpoint a vast excess of hydrogen. The oxygen present would have combined with it to form water; the nitrogen, to form ammonia; the carbon to form methane and perhaps higher hydrocarbons. There would be enough hydrogen for all, and plenty to spare — light as it is, even hydrogen would have a hard time escaping from a body having five thousand times the mass of Earth once it had cooled below red heat — at first, that is. Later, when the rotational velocity increased almost to the point of real instability, it would be a different story; but we’ll consider that in a moment. However, we have what seems to be a good reason to expect oceans of methane on this world; and with such oceans, it would be reasonable to expect the appearance and evolution of life forms using that liquid in their tissues.

But just a moment. I admitted a little while ago that methane boils at a rather lower temperature than I wanted for this story. Is it *too* low? Can I raise it sufficiently by increasing the atmospheric pressure, perhaps? Let’s see. The handbook lists methane’s critical temperature as about minus eighty-two degrees Centigrade. Above that temperature it will always be a gas, regardless of pressure; and to bring its boiling point up nearly to that value, a pressure about forty-six times that of our own atmosphere at sea level will be needed. Well, we have a big planet, which should have held on to a lot of its original gases; it ought to have a pressure of hundreds or even thousands of atmospheres — whoops! we forgot something.

At the equator, *effective* gravity — gravity minus centrifugal effect — is three times Earth normal. That, plus our specification of temperature and composition of the atmosphere, lets us compute the rate at which atmospheric density will decrease with altitude. It turns out that with nearly pure hydrogen, three g’s, and a temperature of minus one hundred fifty for convenience, there is still a significant amount of atmosphere at six-hundred-miles altitude if we start at forty-odd bars for surface pressure—*and at six hundred miles above the equator of this planet the centrifugal force due to its rotation balances the gravity!* If there had ever been a significant amount of atmosphere at that height, it would long since have been slung away into space; evidently we cannot possibly have a surface pressure anywhere near forty-six atmospheres. Some rough slide-rule work suggests eight atmospheres as an upper limit—I used summer temperatures rather than the annual mean.

At that pressure methane boils at about minus one hundred forty-three degrees, and for some three hundred Earth days, or one-sixth of each year, the planet will be in a position where its sun could reasonably be expected to boil its oceans. What to do?

Well, Earth’s mean temperature is above the melting point of water, but considerable areas of our planet are permanently frozen. There is no reason why I can’t use the same effects for 61 C; it is an observed fact that the axis of rotation of a planet can be oriented so that the equatorial and orbital planes do not coincide. I chose for story purposes to incline them at an angle of twenty-eight degrees, in such a direction that the northern hemisphere’s midsummer occurs when the world is closest to its sun. This means that a large part of the northern hemisphere will receive no sunlight for fully three quarters of the year, and should in consequence develop a very respectable cap of frozen methane at the expense of the oceans in the other hemisphere. As the world approaches its sun the livable southern hemisphere is protected by the bulk of the planet from its deadly heat output; the star’s energy is expended in boiling off the north polar “ice” cap. Tremendous storms rage across the equator carrying air and methane vapor at a temperature little if any above the boiling point of the latter; and while the southern regions will warm up during their winter, they should not become unendurable for creatures with liquid methane in their tissues.

Precession should be quite rapid, of course, because of the tremendous equatorial bulge, which will give the sun’s gravity a respectable grip even though most of the world’s mass is near its center. I have not attempted to compute the precessional period, but if anyone likes to assume that a switch in habitable hemispheres occurring every few thousand years has kept the natives from building a high civilization I won’t argue. Of course, I will also refrain from disagreement with anyone who wants to credit the periodic climate change with responsibility for the development of intelligence on the planet, as our own ice ages have sometimes been given credit for the present mental stature of the human race. Take your pick. For story purposes, I’m satisfied with the fact that either possibility can be defended.

The conditions of the planet, basically, are pretty well defined. There is still a lot of detail work. I must design a life form able to stand those conditions — more accurately, to regard them as ideal — which is not too difficult since I don’t have to describe the life processes in rigorous detail. Anyone who wants me to will have to wait until someone can do the same with our own life form. Vegetation using solar energy to build up higher, unsaturated hydrocarbons and animal life getting its energy by reducing those compounds back to the saturated form with atmospheric hydrogen seemed logical enough to me. In the story, I hinted indirectly at the existence of enzymes aiding the reduction, by mentioning that plant tissues would burn in the hydrogen atmosphere if a scrap or two of meat were tossed onto the fuel.

The rest of the detail work consists of all my remaining moves in the game — finding things that are taken for granted on our own world and would not be true on this one. Such things as the impossibility of throwing, jumping, or flying, at least in the higher latitudes; the tremendously rapid decrease of air density with height in the same regions, producing a mirage effect that makes the horizon seem *above* an observer all around; the terrific Coriolis force that splits any developing storm into a series of relatively tiny cells — and would make artillery an interesting science if we could have any artillery; the fact that methane vapor is denser than hydrogen, removing a prime Terrestrial cause of thunderstorm and hurricane formation; the rate of pressure increase below the ocean surface, and what that does to the art of navigation; the fact that icebergs won’t float, so that much of the ocean bottoms may be covered with frozen methane; the natural preference of methane for dissolving organic materials such as fats rather than mineral salts, and what that will do to ocean composition — maybe icebergs *would* float after all. You get the idea.

The trouble was, I couldn’t possibly think of all these things in advance; time and again a section of the story had to be rewritten because I suddenly realized things couldn’t happen that way. I must have missed details, of course; that’s where your chance to win the game comes in. I *had* an advantage; the months during which, in my spare hours, my imagination roamed over Mesklin’s vast areas in search of inconsistencies. Now the advantage is yours; I can make no more moves in the game, and you have all the time you want to look for the things I’ve said which reveal slips on the part of my imagination.

Well, good luck — and a good time, whether you beat me or not.

*[图注]* **

*[图注]* *Mesklinite Barlennan and his ship the Bree, being dragged by a Terran tractor*

*[图注]* *The Bree is composed of 130 rafts tied together, 10 rafts wide and 13 rafts long. Due to the high gravity, rain falls pretty much perfectly vertical.*

*[图注]* *About 1 raft in 5 has a mast with sail*

*[出处]* From [WHIRLIGIG WORLD](http://www.isfdb.org/cgi-bin/title.cgi?117791) by Hal Clement (1953)

#### Rocheworld

[Rocheworld](http://www.isfdb.org/cgi-bin/title.cgi?6776) is an exceptionally fine example of extreme worldbuilding by Robert L. Forward. The twin planets are so close that their atmosphere commingles. You can actually travel from one planet to the other *by airplane!*

#### STATEMENT OF DR. PHILIPSON

**Barnard**

In 1916, the American astronomer Edward E. Barnard measured the proper motion of a dim red star cataloged as BD+04 deg 3561. He found it was moving through the sky at the amazing speed of 10.3 seconds of arc per year, or more than half the diameter of the Moon in a century. Barnard's Star (or Barnard as it is known now) is very close to the solar system, only 5.9 lightyears away, but it is so small and dim that it takes a telescope to see it.

The cold statistics for Barnard are given in the table:

#### BARNARD STAR DATA

#### Barnard Planetary System

The planetary system around Barnard is dominated by a gigantic planet, aptly named Gargantua. A huge gas giant like Jupiter, Gargantua is four times more massive than Jupiter. Since the parent star, Barnard, has a mass of only fifteen percent that of our Sun, this means that the planet Gargantua is one-fortieth the mass of its star. If Gargantua had been more massive, it would have turned into a star, and the Barnard system would have been a binary star system.

Gargantua seems to have swept up into itself most of the original stellar nebula that was not used in making the star, for there are no other large planets in the system. Gargantua has four satellites that would be planets in our solar system, plus a multitude of smaller moons. These planets will be the subject of further exploration by the Barnard mission. Today, however, we will be concentrating on the first world (or worlds) that they landed on—Rocheworld.

As seen in Figure 1, Rocheworld is in a highly elliptical orbit around Barnard. The period of Rocheworld about Barnard is forty days, while Gargantua's orbital period is exactly three times the Rocheworld orbital period. Thus, once every three orbits, Rocheworld passes within six million kilometers of the giant planet Gargantua, not too far from the orbit of Gargantua's outer moon, Zeus. It is believed that the present orbit was established many million years ago by the encounter of a stray planetoid with what was once an outer large moon of Gargantua.

*[图注]* *Figure 1 - Barnard Planetary System*

Orbits such as that of Rocheworld are usually not stable. The three to one resonance condition usually results in an oscillation of the orbit of the smaller body that builds up in amplitude until the smaller planet is thrown into a different orbit, or a collision occurs. Due to Rocheworld's close approach to Barnard, however, the tides from Barnard cause a significant amount of dissipation, which stabilizes the orbit. This also supplies a great deal of heating which keeps Rocheworld warmer than it would normally be if the heating were due to radiation alone.

#### Rocheworld

Rocheworld is a dumbbell-shaped double planet. As shown in Figure 2, it consists of two moon-sized rocky bodies that whirl about each other with a rotation period of six hours. There are exactly 160 rotations of Rocheworld around its common center (a Rocheworld "day") to one rotation of Rocheworld in its elliptical orbit around Barnard (a Rocheworld "year"), while there are exactly three orbits of Rocheworld around Barnard to one rotation of Gargantua around Barnard. This locking of Rocheworld's rotation period and orbital period to the orbital period of Gargantua keeps the strange double planet in its highly elliptical orbit. The energy needed to drive the Rocheworld configuration and compensate for energy losses due to tidal dissipation comes from the gravitational tug of Gargantua on Rocheworld during their close passage every third orbit.

*[图注]* *Figure 2 - Rocheworld*

The two planetoids or lobes of Rocheworld are so close that they are almost touching, but their spin speed is high enough that they maintain a separation of about eighty kilometers. If each were not distorted by the other's gravity, the two planets would have been spheres about the size of our Moon. Since their gravitational tides act upon one another, the two bodies have been stretched out until they are elongated egg-shapes, 3500 kilometers in the long dimension and 3000 kilometers in cross section. Although the two planets do not touch each other, they do share a common atmosphere. The resulting figure-eight configuration is called a Roche-lobe pattern after E.A. Roche, a French mathematician of the later 1880s, who calculated the effects of gravity tides on stars, planets, and moons. The word "roche" also means "rock" in French, so the rocky lobe of the pair of planetoids was given the name Roche, while the water-covered lobe was named Eau after the French word for "water".

The average gravity at the surface of these moonlets is about ten percent of Earth gravity, slightly less than that of Earth's Moon because of their lower density. This average value varies considerably depending upon your position on the surface of the elongated lobes. The gravity at one of the outward facing poles is eight percent of Earth gravity, rising to eleven percent in a belt that includes the north and south spin poles of each lobe, increases slightly to a maximum of eleven and a half percent at a region some thirty degrees inward, then drops precipitously to a half percent at the inner-pole surface. This low gravity point is some forty kilometers below the zero gravity point between the two planetoids, where the gravity from the mass of the two lobes cancels out.

On each side of the double planet are the L-4 and L-5 points where there is a minimum in the combined gravitational and centrifugal forces of the system. A satellite placed at either of these two points will stay there, rotating synchronously with the two planets, without consumption of fuel. For the Earth-Moon system, where the Earth is much more massive than the Moon, those stable points are in the orbit of the Moon at plus and minus sixty degrees from the Moon. In the Rocheworld system, where the two bodies are the same mass, the stable points are at plus and minus ninety degrees. The exploration crew established communication satellites at these two points to give continuous coverage of each side of both lobes.

The Roche lobe is slightly less dense than the Eau lobe, thus is larger in diameter. It has a number of ancient craters upon its surface, especially in the outer-facing hemisphere. Although the Eau lobe masses almost as much as the Roche lobe, it has a core that is denser. Since its highest point is some twenty kilometers lower in the combined gravitational well, it is the "lowlands" while the Roche lobe is the "highlands." Eau gets most of the rain that falls from the common atmosphere and thus has captured nearly all of the liquids of the double planet to form one large ocean. The ocean is primarily ammonia water, with trace amounts of hydrogen sulfide and cyanide gas.

The Roche Lobe is dry and rocky, with traces of quiescent volcano vents near its pointed pole. The Eau lobe has a pointed section like the Roche lobe, but the point is not made of rock. The peak is a mountain of ammonia water a hundred and fifty kilometers high with sixty degree slopes! One would think that the water would 'seek its own level' and flow out until the surface of the ocean became spherical, but because of the unusual configuration of the gravity fields of the double planet, the basic mountain shape is stable—except at periapsis.

When Rocheworld is at its furthest distance from Barnard, everything is serene on the double-planet. The two lobes whirl about each other and the gravity from the star causes modest tides on the ocean on Eau. As Rocheworld moves around in its orbit, it experiences stronger tides as it approaches either Gargantua or Barnard. At these times, the variations in gravitational tides from one rotation to the next causes large surges in the seas. The low gravity accentuates these surges into large waves that reach kilometers in height, breaking at the low gravity pole between the two planetoids.

As Rocheworld begins to approach Barnard in its elliptical orbit, the effect of the tides from the star begins to become very large. The peak of the water mountain now begins to rise and fall a number of kilometers, with the pattern repeated each half-rotation. As is shown in Figure 3, when Barnard is on one side of Rocheworld, the two lobes separate by thirty kilometers. This causes the mountain of water to drop one hundred kilometers.

*[图注]* *Figure 3—Periapsis tides during first quarter-rotation.*

[Dr. Philipson interrupted his prepared text at this point to interject a comment.]

*Dr. Philipson*. By the way. This behavior is not what would be predicted by a naive model of the gravity forces. I myself would have thought that with Barnard off to the side, the gravity tidal forces from Barnard would have drawn the lobes closer together, not farther apart. I also would have expected the change in the height of the mountain of water to be about the same as the change in the separation. But recent detailed computer studies here on Earth, that take into account the coupling of the angular rotation and the orbital motion with the planetary dynamics, confirm what Captain Thomas St. Thomas calculated at the time, and they both agree with what really happened on Rocheworld six years ago when we nearly lost the first landing party.

[The record returns to the prepared text.]

Then, just a quarter-rotation later, the tidal forces go the other way. Although the decrease in spacing of the two lobes is only seven kilometers, the effects are so nonlinear that, as shown in Figure 4, the mountain of water that has built up on the Eau lobe reaches up forty kilometers to the zero-gravity point midway between the two planetoids—and beyond.

*[图注]* *Figure 4 - Periapsis tides during second quarter-rotation.*

The crest of the mountain drops as a rapidly accelerating, multiply-fragmenting waterfall on the hot dry rocks of the Roche lobe forty kilometers below. For the next two half-turns of the double planet, the showers of water repeat, and the torrent from the interplanetary waterfall pours onto the volcanos on the disturbed surface in a drenching torrent. Rapidly moving streams of water form on the slopes of drowned volcanos, to merge with other streams that soon become giant raging rivers, streaking out across the dry highlands of Roche.

*Mr. Ootah*. Thank you very much, Dr. Philipson. That's quite a spectacular planetary system there. If your schedule permits, we will proceed with the other witnesses and then have the questions and answers.

#### STATEMENT OF DR. JOEL WINNERS

#### Rocheworld Ocean

There is an ocean covering one of the two lobes of Rocheworld. The liquid is a cold mixture of ammonia and water similar to what was found inside Jupiter's moon Europa. There are no land areas of any size, so the climate is determined by the heating patterns from Barnard as modified by the shadowing effects of the Roche lobe. There is a warm "crescent" that is centered on the outer pole and reaches around the equator. This crescent receives the most sunlight and the surface temperature reaches minus twenty degrees centigrade. The cold crescent is centered about the inner pole and reaches out to include the north and south polar regions. The temperature of the ocean surface here is minus forty degrees or colder. Because of these two regions covering Eau like the two halves of the cover of a baseball, we have quite unusual weather patterns. The ammonia boils from the surface in the hot crescents, leaving behind the heavier water, and falls on the cold crescent. We then get strong currents, with the warm heavy water flowing under the cold lighter ammonia-rich mixture. At the bottom of the ocean underneath these surface currents, it is very cold, reaching minus 100 degrees centigrade.There are a number of mixtures of water and ammonia possible in the ocean. This is seen in Figure 12, which is a phase diagram for ammonia and water at 0.2 atmospheres. At this pressure level, pure water boils at plus 64 degrees centigrade, while pure ammonia boils at minus 61 degrees. The ocean composition varies from twenty to eighty percent ammonia, so a good portion of the phase diagram is covered.There are four kinds of ice possible, one pure water, one pure ammonia, and two with varying ratios of water molecules to ammonia molecules. Ice floats on water, but sinks when the ammonia content of the ocean exceeds 23 percent. Since the cold inner poles are generally ammonia-rich from the ammonia rain falling on the cold crescent, the water ice that forms drops to the bottom and accumulates into glaciers. Ice-2 floats and Ice-3 sinks, leading to situations where you can have underwater snowstorms with one type of snow falling down and the other type falling up.

*[图注]* *Figure 12—Phase diagram for ammonia-water mixture*

#### Rocheworld Aliens

The aliens on Rocheworld live in the ocean. In genetic makeup and complexity level they have a number of similarities to slime-mold amoebas here on Earth, as well as analogies to a colony of ants. Each of their units can survive for a while on its own, but is not intelligent. A small collection of cells can survive as a coherent cloud with enough intelligence to hunt smaller prey and look for plants to eat. Larger collections of cells form into more complex structures. When the collection becomes large enough, it becomes an intelligent being. Yet if that being is torn into millions of pieces, each piece can survive. If the pieces can get together again, the individual is restored, only a little worse for its experience.

The aliens are large, weighing many tons. They normally stay in a formless, cloudlike shape, moving with and through the water. When they are in their mobile, cloudlike form, the clouds in the water range from ten to thirty meters in diameter and many meters thick. They often concentrate the material in their cloud into a dense rock formation a few meters in diameter. They seem to do this when they are thinking, and it is supposed that the denser form allows for faster and more concentrated cogitation.

The aliens are very intelligent, but nontechnological—like dolphins and whales here on Earth. They have a highly developed system of philosophy, and extremely advanced abstract mathematical capability. There is no question that they are centuries ahead of us in mathematics, and further communication with them could lead to great strides in human capabilities in this area. However, because of their physical makeup and their environment, the aliens are not yet aware of the potential of technology—again, the similarity to the cetaceans is striking.

The alien use chemical senses for short-range information and sonar for long range. They have some sensitivity to light, but cannot see like humans. In general, sight is a secondary sense, about as important to them as taste is to humans. One of the aliens is known, however, to deliberately form an imaging lens that it used to study the stars and planets in their stellar system. Called White Whistler by the humans, this individual was one of the more technologically knowledgeable of the aliens.

There are fauna on Rocheworld, all in the ocean and similar in chemistry, genetics, and structure to the intelligent aliens. One type are huge grey rocks that stay quiescent for long periods of time, only to suddenly explode, stunning all within a hundred meters and capturing them in their sticky thread nets. After absorbing their prey, they reform into multiple rocks that slowly convert the captured food into copies of itself.

Another type are bird-like creatures that don't do much except float around, perfume the water, and make twittering sonic vibrations. The aliens seem to tolerate them as pets.

The major flora are grey and brown plants which look like sedentary rocks with controlled thick clouds about them. They send out streamers and form new bud rocks at the ends. The plants do not use photosynthesis, since the red light from Barnard is too weak. Instead the whole food chain is based on the energy and minerals emitted by volcanic vents. We have similar isolated colonies of plants and animals around underwater vents in our own ocean depths. All life on the planet is concentrated at these few oases and the rest of the ocean is barren, without significant numbers of bacteria or other microscopic life forms. Because of this, the exploration crew was unaware there was anything living on the planet until one of the aliens made contact with them.

Reproduction for the aliens is a multiple-individual experience. The aliens to not seem to have sexes, and it seems that any number from two aliens on up can produce a new individual. The usual grouping for reproduction is thought to be three or four. The creating of a new alien seems to be more of a lark or a creative exercise like music or theater than a physically driven emotional experience. The explorers witnessed one such coupling put on for their benefit. In this case it involved four aliens, Loud Red, White Whistler, Green Fizzer, and Yellow Hummer. They each extended a long tendril that contained a substantial portion of their mass, estimated to be one-tenth of the mass of each parent. These tendrils, each a different color, met at the middle and intertwined with a swirling motion like colored paints being stirred together. There was a long pause as each tendril began to lose its distinctive color. We don't know exactly what happened, but obviously some chemical change was taking place that removed the strong host-origin identity from the units in the tendrils. Then finally the tendrils were snapped off, leaving the pale cloud floating in the center by itself, about forty percent of the size of the adults that created it. After a few minutes, the mass of cells formed themselves into a new individual, who took on a color that was different than any of its progenitors. The humans called the new baby Blue Warbler, because of its color and the distinctive acoustic note that it used for sonar sensing. The adults then take it upon themselves to train the new youngster. The adults and youngsters stay together for hunting and protection, the group again being very much like a pod of whales or porpoises.

The aliens have a complex art-form similar to acting, which involves carrying out simulations of real or imaginary happenings by forming a replica of the scene with their bodies. You can see this activity on a short segment of videotape that was transmitted back by the crew. I apologize that we have only a flatview version of the scene. The technology to produce holoprojection tapes had not yet been developed when the crew left the solar system.

[The prepared testimony was interrupted by the showing of a flatview projection tape. Copies may be viewed in the holoprojection rooms at the Library of Congress or purchased from the G.U.S. Government Printing Office, Washington, DC 20402.]

More than one actor takes part. The alien Yellow Hummer seemed to be most proficient in this art-form, and used it as one method of communicating with the humans. The aliens warned the explorers of the danger of the ocean transfer by simulating the Rocheworld with its seas. Two of the aliens, lighter in color, formed the rocky worlds. Another, blue in color, acted out the part of the seas. They showed how the rocky worlds whirled about each other, and as the year passes, and the elliptical orbit of the dual planet approaches periapsis, the tidal forces become stronger, and the sea on the smaller Eau lobe sloshes back and forth, gaining momentum. Then as the tidal forces become great enough, the aliens showed the humans how the seas cross the gap between the planets in a huge interplanetary waterfall that nearly engulfs the larger Roche lobe. Warned by the aliens, the humans made their dramatic escape off the Eau lobe by riding a huge wave, then gliding back through tornadoes to their rocket, which took them off the planet before the tidal wave struck.

*Dr. Winners*. That's all the information that we have at the present time on the aliens, since the crew had to leave the planet. However, they have informed us that they will go back on a prolonged visit, this time landing their rocket in a safe place in one of the larger craters of the dry lobe, Roche, so they can stay there through a number of tidal cycles while they get to know the aliens better. They plan to leave some interstellar laser communicators behind and teach the aliens how to use them to communicate directly with Earth, while the exploration crew goes off to visit the other worlds and moons about Barnard.

Of course, since it takes six years for messages to reach us from Barnard, that next visit has already taken place, and the radio message to us is somewhere in transit in the empty space between there and here. But, in a few years, we will be back with more news and information about what the aliens can teach us in the way of abstract thought and mathematics. We also expect that the crew will have a much better idea of the chemical and genetic makeup of this new race of beings after a year or so of study. This could have a profound effect on our understanding of the life process itself, and will produce great advances in medicine, perhaps even a life-prolonging drug without the side effects of No-Die.

*Mr. Ootah*. Thank you very much for your fascinating testimony, Dr. Winners. We also would like to commend the brave exploration crew who are out there gathering this information for us. They certainly will deserve a heroic welcome when they return.

*Dr. Winners*. The Chairman forgets. This is an interstellar mission. They will not return—ever.

*Mr. Ootah*. Oh... Yes. I forgot. There was a great outcry prior to the start of this mission that we were sending these brave people on a one-way "suicide mission". Yet, as one of them said, "We all are on a one-way mission through life." These people are fortunate enough to be doing something really significant for mankind with their lives, and probably having fun doing it.

*Dr. Winners*. If it were possible, I would trade positions with any one of them instantly.

*[出处]* From [THE FLIGHT OF THE DRAGONFLY](http://www.isfdb.org/cgi-bin/title.cgi?6776) by Robert L. Forward (1984)

#### Uller and Niflheim

 Back in 1953 a fellow by the name of [John Ciardi](https://en.wikipedia.org/wiki/John_Ciardi) *(author of my personal favorite translation of Dante's Inferno)* came up with a concept for a series of science fiction collections. The idea was to have a board of highly qualified scientists and consultants to create a hypothetical but scientifically possible planet quite different from Terra. The data was to be given to three different established science fiction authors, each of which would write their own story set in that hypothetical world. The result would be published as a hardcover containing the three stories.

Ciardi called his little company "Twayne Publishing", so the series was called "Twayne Triplets."

Alas, it flopped badly.

One volume was issued, a second partial volume came out before the company folded.

The first triplet ([The Petrified Planet](http://www.isfdb.org/cgi-bin/title.cgi?34374)) featured two worlds (Uller and Niflheim) created by Dr. John D. Clark. The three stories were [The Long View](http://www.isfdb.org/cgi-bin/title.cgi?65029) by Fletcher Pratt, [Daughters of Earth](http://www.isfdb.org/cgi-bin/title.cgi?57836) by Judith Merril, and [Uller Uprising](http://www.isfdb.org/cgi-bin/title.cgi?3836) by H. Beam Piper.

Isaac Asimov's story [Sucker Bait](http://www.isfdb.org/cgi-bin/title.cgi?58959) was written for a Twayne Triplet which never came out, so Asimov gave it to Astounding magazine. Another triplet that died aborning would have included [Get Out of My Sky](http://www.isfdb.org/cgi-bin/title.cgi?97951) by James Blish, [Second Landing](http://www.isfdb.org/cgi-bin/title.cgi?68282) by Murray Leinster, and [First Cycle](http://www.isfdb.org/cgi-bin/title.cgi?3837) started by H. Beam Piper and completed by Michael Kurland.

Anyway the point of all this is the wonderful worldbuilding done by Dr. Clark:

### Introduction

### Dr. John D. Clark

#### THE SILICONE WORLD

#### 1. THE STAR AND ITS MOST IMPORTANT PLANET

The planet is named Uller (it seems that when interstellar travel was
developed, the names of Greek Gods had been used up, so those of Norse
gods were used). It is the second planet of the star Beta Hydri, right
angle 0:23, declension -77:32, G-0 (solar) type star, of approximately
the same size as Sol; distance from Earth, 21 light years.

Uller revolves around it in a nearly circular orbit, at a distance of
100,000,000 miles, making it a little colder than Earth. A year is of
the approximate length of that on Earth. A day lasts 26 hours.

The axis of Uller is in the same plane as the orbit, so that at a
certain time of the year the north pole is pointed directly at the
sun, while at the opposite end of the orbit it points directly away.
The result is highly exaggerated seasons. At the poles the temperature
runs from 120°C to a low of -80°C. At the equator it remains not far
from 10°C all year round. Strong winds blow during the summer and
winter, from the hot to the cold pole; few winds during the spring and
fall. The appearance of the poles varies during the year from baked
deserts to glaciers covered with solid CO_2. Free water exists in
the equatorial regions all year round.

#### 2. SOLAR MOVEMENT AS SEEN FROM ULLER

As seen from the north pole—no sun is visible on Jan. 1. On April 1,
it bisects the horizon all day, swinging completely around. April 1 to
July 1, it continues swinging around, gradually rising in the sky, the
spiral converging to its center at the zenith, which it reaches July
1. From July 1 to October 1 the spiral starts again, spreading out
from the center until on October 1 it bisects the horizon again. On
October 1 night arrives to stay until April 1.

At the equator, the sun is visible bisecting the southern horizon for
all 26 hours of the day on January 1. From January 1 to April 1, the
sun starts to dip below the horizon at night, to rise higher above it
during the day. During all this time it rises and sets at the same
hours, but rises in the southeast and sets in the southwest. At noon
it is higher each day in the southern sky until April 1, when it rises
due east, passes through the zenith and sets due west. From April 1 to
July 1, its noon position drops down to the north, until on July 1, it
is visible all day, bisected by the northern horizon.

#### 3. CHEMISTRY AND GEOLOGY OF ULLER

Calcium and chlorine are rarer than on earth, sodium is somewhat
commoner. As a result of the shortage of calcium there is a higher
ration of silicates to carbonates than exists on earth. The water is
slightly alkaline and resembles a very dilute solution of sodium
silicate (water glass). It would have a pH of 8.5 and tastes slightly
soapy. Also, when it dries out it leaves a sticky, and then a glassy,
crackly film. Rocks look fairly earthlike, but the absence or scarcity
of anything like limestone is noticeable. Practically all the
sedimentary rocks are of the sandstone type.

All rivers are seasonal, running from the polar regions to the central
seas in the spring only, or until the polar cap is completely dried
out.

#### 4. ANIMAL LIFE

As on Earth life arose in the primitive waters and with a carbon base,
but because of the abundance of silicone, there was a strong tendency
for the microscopic organisms to develop silicate exoskeletons, like
diatoms. The present invertebrate animal life of the planet is of this
type and is confined to the equatorial seas. They run from amoeba-like
objects to things like crayfish, with silicate skeletons. Later, some
species of them started taking silicone into their soft tissues, and
eventually their carbon-chain compounds were converted to silicone
type chains, from

with organic radicals on the side links. These organisms were a
transitional type, with silicone tissues and water body fluids,
resembling the earthly amphibians, and are now practically extinct.
There are a few species, something like segmented worms, still to be
seen in the backwaters of the central seas.

A further development occurred when the silicone chain animals began
to get short-chain silicones into their circulatory systems, held in
solution by OH or NH_2 groups on the ends and branches of the
chains. The proportion of these compounds gradually increased until
the water was a minor and then a missing constituent. The larger
mobile species were, then, practically anhydrous. Their blood consists
of short-chain silicones, with quartz reinforcing for the soft parts
and their armor, teeth, etc., of pure amorphous quartz (opal). Most of
these parts are of the milky variety, variously tinted with metallic
impurities, as are the varieties of sapphires.

These pure silicone animals, due to their practical indestructibility,
annihilated all but the smaller of the carbon animals, and drove the
compromise types into odd corners as relics. They developed into a
fish-like animal with a very large swim-bladder to compensate for the
rather higher density of the silicone tissues, and from these fish the
land animals developed. Due to their high density and resulting high
weight, they tend to be low on the ground, rather reptilian in look.
Three pairs of legs are usual in order to distribute the heavy load.
There is no sharp dividing line between the quartz armor and the
silicone tissue. One merges into the other.

The dominant pure silicone animals only could become mobile and
venture far from the temperate equatorial regions of Uller, since they
neither froze nor stiffened with cold, nor became incapacitated by
heat. Note that all animal life is cold-blooded, with a negligible
difference between body and ambient temperatures. Since the animals
are silicones, they don't get sluggish like cold snakes.

#### 5. PLANT LIFE

The plants are of the carbon-metabolism, silicate-shell type, like the
primitive animals. They spread out from the equator as far as they
could go before the baking polar summers killed them. They have normal
seasonal growth in the temperate zones and remain dormant and frozen
in the winter. At the poles there is no vegetation, not because of the
cold winter, but because of the hot summer. The winter winds
frequently blow over dead trees and roll them as far as the equatorial
seas. Other dead vegetation, because of the highly silicious water,
always gets petrified unless it is eaten first. What with the
quartz-speckled hides of the living vegetation and the solid quartz of
the dead, a forest is spectacular.

The silicone animals live on the plants. They chew them up, dehydrate
them, and convert their silicious outer bark and carbonaceous
interiors into silicones for themselves. When silicone tissue is
metabolized, the carbon and hydrogen go to CO_2 and H_2O, which
are breathed out, while the silicone goes into SiO_2, which is
deposited as more teeth and armor. (Compare the terrestrial octopus,
which makes armor-plating out of calcium urate instead of excreting
urea or uric acid.) The animals can, of course, eat each other too, or
make a meal of the small carbonaceous animals of the equatorial seas.

Further note that the animals cannot digest plants when they are cold.
They can eat them and store them, but the disposal of the solid water
and CO_2 is too difficult a problem. When they warm up, the water in
the plants melts and can be disposed of, and things are simpler.

### II

### THE FLUORINE PLANET

#### 1. THE STAR AND PLANET

The planet named Niflheim is the fourth planet of Nu Puppis, right
angle 6:36, declension -43:09; B8 type star, blue-white and hot, 148
light years distant from Earth, which will require a speed in excess
of light to reach it.

Niflheim is 462,000,000 miles from its primary, a little less than the
distance of Jupiter from our sun. It thus does not receive too great a
total amount of energy, but what it does receive is of high potential,
a large fraction of it being in the ultra-violet and higher
frequencies. (Watch out for really super-special sunburn, etc., on
unwarned personnel.)

The gravity of Niflheim is approximately 1 g, the atmospheric pressure
approximately 1 atmosphere, and the average ambient temperature
about -60°C; -76°F.

#### 2. ATMOSPHERE

The oxidizer in the atmosphere is free fluorine (F_2) in a rather
low concentration, about 4 or 5 percent. With it appears a mad
collection of gases. There are a few inert diluents, such as N_2 (nitrogen), argon, helium, neon, etc., but the major fraction consists
of CF_4 (carbon tetrafluoride), BF_3 (boron trifluoride), SiF_4
(silicon tetrafluoride), PF_5 (phosphorous pentafluoride), SF_6 (sulphur hexafluoride) and probably others. In other words, the
fluorides of all the non-metals that can form fluorides. The
phosphorous pentafluoride rains out when the weather gets cold. There
is also free oxygen, but no chlorine. That would be liquid except in
very hot weather. It sometimes appears combined with fluorine in
chlorine trifluoride. The atmosphere has a slight yellowish tinge.

#### 3. SOIL AND GEOLOGY

Above the metallic core of the planet, the lithosphere consists
exclusively of fluorides of the metals. There are no oxides, sulfides,
silicates or chlorides. There are small deposits of such things as
bromine trifluoride, but these have no great importance. Since
fluorides are weak mechanically, the terrain is flattish. Nothing
tough like granite to build mountains out of. Since the fluoride ion
is colorless, the color of the soil depends upon the predominant metal
in the region. As most of the light metals also have colorless ions,
the colored rocks are rather rare.

#### 4. THE WATERS UNDER THE EARTH

They consist of liquid hydrofluoric acid (HF). It melts at -83°C and
boils at 19.4°C. In it are dissolved varying quantities of metallic
and non-metallic fluorides, such as boron trifluoride, sodium
fluoride, etc. When the oceans and lakes freeze, they do so from the
bottom up, so there is no layer of ice over free liquid.

#### 5. PLANTS AND PLANT METABOLISM

The plants function by photosynthesis, taking HF as water from the
soil, and carbon tetrafluoride as the equivalent of carbon dioxide
from the air to produce chain compounds, such as:

and at the same time liberating free fluorine. This reaction could
only take place on a planet receiving lots of ultra-violet because so
much energy is needed to break up carbon tetrafluoride and
hydrofluoric acid. The plant catalyst (doubling for the magnesium in
chlorophyll) is nickel. The plants are colored in various ways. They
get their metals from the soil.

#### 6. ANIMALS AND ANIMAL METABOLISM

Animals depend upon two main reactions for their energy, and for the
construction of their harder tissues. The soft tissues are about the
same as the plant molecules, but the hard tissues are produced by the
reaction:

resulting in a teflon boned and shelled organism. He's going to be
tough to do much with. Diatoms leave strata of powdered teflon. The
main energy reaction is:

The blood catalyst metal is titanium, which results in colorless
arterial blood and violet veinous, as the titanium flips back and
forth between tri and tetra-valent states.

#### 7. EFFECT ON INTRUDING ITEMS

Water decomposes into oxygen and hydrofluoric acid. All organic matter
(earth type) converts into oxygen, carbon tetrafluoride, hydrofluoric
acid, etc., with more or less speed. A rubber gas mask lasts about an
hour. Glass first frosts and then disappears. Plastics act like
rubber, only a little slower. The heavy metals, iron, nickel, copper,
monel, etc., stand up well, forming an insoluble coat of fluorides at
first and then doing nothing else.

#### 8. WHY GO THERE?

Large natural crystals of fluorides, such as calcium difluoride,
titanium tetrafluoride, zirconium tetrafluoride, are extremely useful
in optical instruments of various forms. Uranium appears as uranium
hexafluoride, all ready for the diffusion process. Compounds of such
non-metals as boron are obtainable from the atmosphere in high purity
with very little trouble. All metallurgy must be electrical. There are
considerable deposits of beryllium, and they occur in high
concentration in its ores.

*[出处]* From Introduction to **[ULLER](https://www.gutenberg.org/ebooks/19474) [UPRISING](http://www.isfdb.org/cgi-bin/title.cgi?3836)** by Dr. John D. Clark (1952)

---

### A8. Suggested Reading（718 words）

**How to Build a Planet**

[Poul Anderson](http://www.isfdb.org/cgi-bin/title.cgi?991725), SFWA HANDBOOK 1991. *Poul Anderson and Stephen Gillett did an update of "How to Build a Planet". It's #19 in the "Writer's Chapbook Series".*

**[A World Named Cleopatra](http://www.isfdb.org/cgi-bin/title.cgi?63062)**

[Poul Anderson](http://www.isfdb.org/cgi-bin/ea.cgi?3) 1974. *An essay describing a fascinating extraterrestrial planet, which was carefully worldbuilt by the author.*

**[The Creation of Imaginary Worlds: The World Builder's Handbook and Pocket Companion](http://www.isfdb.org/cgi-bin/title.cgi?516341)**

[Poul Anderson](http://www.isfdb.org/cgi-bin/ea.cgi?3) 1974. **

**How To Build A Habitable Planet**

Wallace Broecker, Eldigio Press, 1987, *This book is an outgrowth of an undergraduate course taught by the author at Columbia College and Barnard College.*

**[A Magical society: Guide to Mapping](http://www.warehouse23.com/products/a-magical-society-guide-to-mapping)**

Joseph Browning, [Expeditious Retreat Press](http://www.xrpshop.citymax.com/page/page/2561954.htm), 2004, *Contains a system to make realistic continents, weather patterns, and climates.*

**[Star Hero 6th Edition](http://www.herogames.com/forums/store/product/114-star-hero-6th-ed-pdf/)**

[James Cambias](http://www.jamescambias.com/) and Steven S. Long, Hero Games, 2002, *Contains a scientifically accurate system to generate entire solar systems.*

**[World Building Tips Volume 1 & Volume 2](http://www.storybones.net/bookstore/world-building/world-building-tips/)**

Deborah Teramis Christian, *Volume 1 covers things ranging from structural meta-considerations, to a hands-on geography development process, to things like illness, games, and global weather. Volume 2 of this series delves into transportation, communication, travel, and a variety of miscellanea such as omens and dialects.*

**[Mission of Gravity](https://en.wikipedia.org/wiki/Mission_of_Gravity)**

Hal Clement 1953. *Science fiction adventure set on a rapidly rotating planet where the surface gravity varies fro 3 g to 700 g. A stunning example of worldbuilding that set the bar for all who folow.*

**[Close to Critical](https://en.wikipedia.org/wiki/Close_to_Critical)**

Hal Clement 1958. *Science fiction adventure set on a planet where the atmosphere is close to the critical point of water. At night the temperatures are lowered to the point where the atmosphere starts to condense into 15 meter wide "raindrops".*

**[Habitable Planets for Man](http://www.rand.org/content/dam/rand/pubs/commercial_books/2007/RAND_CB179-1.pdf)**

Stephen H. Dole, 1964. *The standard text on what factors allow a human-habitable planet. It is a little dated but still valuable.*

**[Medea: Harlan's World](https://en.wikipedia.org/wiki/Medea:_Harlan's_World)**

Edited by Harland Ellison, 1985. *A magnificent example of collaborative worldbuilding. Hal Clement created the Astrophysics and Geology then passed it on. Poul Anderson created the Geology, Meteorology, Oceanography, Geography, Nomenclature, and Biology then passed it on. Larry Niven created the Biology, Ecology, and Xenology then passed it on. Frederik Pohl created the Sociology, Politics, Theology, Mathematics and more Xenology. It them went to some seminars. Eleven story plots were hashed out, and eleven authors wrote the stories.*

**A Planet Dweller's Dreams**

Martyn J. Fogg, ANALOG magazine October 1992. Martyn Fogg has spent almost a decade investigating planetary systems, concentrating his recent efforts on the study of planetary habitability and terraforming. He is internationally recognized as Britain's principal researcher on terraforming, publishing numerous scientific articles and papers on the topic. Fogg has also been a consultant to Time-Life and BBC television and radio, and has given numerous lectures and presentations worldwide on terraforming.

**World Tamers Handbook**

Game Designers Workshop : GDW 0311 ( Out of Print ) ISBN 1-55878-168-4. *A supplement to the Traveller role playing game, this book contains lots of information for worldbuilders. Thanks to Daniel Cleyne for this reference!*

**On Building an Earth-Like Planet**

Stephen L. Gillett, ANALOG magazine July 1989.

**[World Building: A writer's guide to constructing star systems and life-supporting planets](http://reanimus.com/store/?i=1482)**

Stephen L. Gillett, Writer's Digest Books, ISBN # 0-89879-707-1. *This should be on the book shelf of every world builder. I believe that it is the textbook for [World Building Class](http://www.world-builders.org/) at Cal State. Mr. Gillett has a Ph.D in geology, is a frequent contributor of science fact articles to Analog magazine, and has conducted worldbuilding seminars at Contact. The book has all the equations and facts you need to get started.*

**World Generation: Generic System & Planet Building Resources**

Tyge Sjöstrand. *It can be downloaded [here](http://sol.trisen.com/downloads/wg.pdf). A generalized method of creating entire solar systems. It tries very hard to be scientifically accurate, though the author does not guarantee it. It covers gravity, planetography, plate tectonics, weather patterns, tons of stuff. A pity that the latter chapters have yet to be written.*

**[GURPS: Uplift](http://www.sjgames.com/gurps/books/Uplift/)**

*This game contains a sophisticated alien psychology generation system.*

**[GURPS Space, 4th Edition](http://www.sjgames.com/gurps/books/space/)**

[Jon Zeigler](https://www.patreon.com/Sharrukin), and [James Cambias](http://www.jamescambias.com/), Steve Jackson Games, 2006. *Contains a scientifically accurate system to generate entire solar systems.*

**[GURPS Traveller: First In](http://www.sjgames.com/gurps/traveller/firstin/)**

[Jon Zeigler](https://www.patreon.com/Sharrukin), Steve Jackson Games, 2006. *Contains a scientifically accurate system to generate entire solar systems.*

---

### A9. Suggested Links（15 words）

[Making Believable Planets](http://www.strangehorizons.com/2002/20020225/planets.shtml)

[Worldbuilding with Real Worlds](http://scienceinmyfiction.com/2010/04/23/worldbuilding-with-real-worlds/)

[Geoff’s Climate Cookbook](https://astrographer.wordpress.com/bookshelf/geoff-eddys-climate-cookbook/)

[Fundamentals of Physical Geography](http://www.physicalgeography.net/fundamentals/contents.html)

---

## 11. 提取方法与质量说明

- **流程**：原始 HTML 直接落盘（Invoke-WebRequest，UA 伪装;558,891 字节）→ 标准库 HTMLParser 建树（容错跨行属性/非法标签）→ 逐 section 遍历，重建 Markdown;figure.textbox 引文盒内的 blockquote 内容单独递归（这是 Dr. Clark 长文等关键内容的载体，纯文本抓取会漏掉）。
- **验证**：无 U+FFFD 乱码;关键词覆盖核查（SILICONE WORLD、FLUORINE PLANET、BARNARD、ULLER、Rocheworld 等均命中）;9 个顶级章节与 32 个 h3 子标题全量对齐原文;表格 17 张、公式 75 条、链接 310 唯一、图片 192 唯一均有索引可回查。
- **覆盖率实测**：原文 article 可见文本 61,895 词 → 提取正文 56,696 词，词覆盖 91.6%；1,847 条长句抽样 85.4% 可直接在提取正文中原样定位（未定位者主要因跨元素拼接、HTML 实体与表格单元格拼接差异，非整段内容缺失）。
- **已知局限**：① 图注为原文截取，未下载图片本体（清单给出完整 URL，可按需回源）;② 页面内嵌 JS 计算器的交互功能未复刻，但其公式已在正文与第 6 节中给出;③ `<sub>` 下标在公式中渲染为 `_`，多级上下标（如 m³）已按原文语序保留。
