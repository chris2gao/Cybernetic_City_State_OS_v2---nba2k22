# 圣安东尼奥马刺 (SAS) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `23` (`Spurs Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Michael Phelps**（影响力评分 `122.39`，`中投 99 / 传球精准度 98 / 传球智商 98 / 控球 97 / 传球视野 96 / 近投 93 / 突破上篮 89 / 3PT 84 / 外防 81`，持有 HOF `接球投篮`、`十美分`、`穿针引线`、`球场指挥官` 及 Gold `高难度投篮`、`抛投大师`、`紧凑控球` 共 19 枚徽章），联盟传控智商与中远投精准度天花板级别的战术大脑。
* **第二核心与二号终结点**：**De'Aaron Fox**（影响力评分 `120.73`，`中投 92 / 突破上篮 92 / 持球速度 89 / 速度 89 / 控球 88 / 传球 82 / 外防 81 / 3PT 79`，持有 Gold `超速推进`、`粘性双手`、`错位专家`、`专业触感`、`第一步大师`、`护球大师`、`子弹传球` 等 40 枚徽章），提供顶级的下坡冲框速率与反击撕裂火力。
* **第三核心与攻防定海神针**：**David Robinson**（影响力评分 `99.62`，`内防 98 / 外防 89 / 盖帽 88 / 前板 95 / 后板 96 / 力量 95 / 体力 99 / 造犯规 92 / 背身勾手 95 / 背身后仰 96 / 近投 94 / 中投 91 / 3PT 70`，持有 Gold `背身沉底步`、`护框精英`、`卡位大师`、`威慑者`、`篮板痴汉` 共 24 枚徽章），兼具护框换防全能防守与高低位外弹惩罚能力。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Michael Phelps**
  - 首发 SG: **De'Aaron Fox**
  - 首发 SF: **Devin Vassell**（`3PT 91 / 中投 89 / 外防 88 / 横移 82`，Gold `接球投篮`、`死亡缠绕`、`狙击手`）
  - 首发 PF: **Chuma Okeke**（`3PT 86 / 中投 91 / 外防 84 / 横移 81`，顶级空间型 3&D 四号位）
  - 首发 C: **David Robinson**
* **主要轮换席深度 (Key Rotation)**：替补席拥有全能铁闸 **Willie Anderson**（`86.87`，`外防 90 / 横移 87 / 3PT 87 / 上篮 92 / 中投 91 / 速度 85`）、**Ken Johnson**（`84.63`，`99 近投 / 94 原地扣篮 / 98/98 篮板 / 88 盖帽`，HOF `补篮之王/卡位大师`）、**Keldon Johnson**（`83 3PT / 89 中投`）、**Uwe Blab**（`97/95 篮板 / 86 盖帽 / HOF 抢位专家`）、**Sean Elliott**（`85 3PT / 83 外防`）与 **David Wingate**（`83 外防 / 75 抢断`）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PERIMETER_MOTION_DUAL_ENGINE_SPURS_READ_REACT` | **BPTI 机制底座**：`R2-P-MOTION_PERIMETER_HUB`（`MOTION_READ_REACT` + `SPREAD_PICK_AND_ROLL` + `SCREEN_ROUTE` + `SWITCH`）
* **主建队路线**：**【外线传切运动战 + 双控核驱动】依托 Michael Phelps（`HOF 十美分 / 穿针引线`）与 De'Aaron Fox 的双后场组织速率，结合马刺系 Horns / Series / Spain P&R 无球连环掩护体系，为 Devin Vassell（`91 3PT`）、Willie Anderson（`87 3PT`）、Chuma Okeke（`86 3PT`）与 Sean Elliott（`85 3PT`）批量制造接球三分机会；David Robinson 既能在高位策应外弹（`91 中投 / 70 3PT`），亦能在衔接段搭配 Ken Johnson / Uwe Blab 构建禁飞区护框与狂暴篮板优势**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:9 / PICK_AND_ROLL:4 / PICK_AND_POP:4 / P&R_OPTION:3 / ISOLATION:2 / HIGH_POST_HUB:2 / CUTTING:2 / HANDOFF:2`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Perimeter Centric`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 2` — **Get Shooters Open (为射手跑位)** | `POE_Offense_2 = 8 (Neutral Offense Tempo)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`16 (WARRIORS) → 18 (FLOW) → 21 (PACE) → 5 (FOUR_OUT)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 74`（甜蜜点 `[70, 76]`），`Tempo: 64–70`，`BenchDepth: 9`，`BenchUtilization: 66`，`ZoneUsage: 6`，`HelpDefense: 44`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **4/5** 名有效三分射手（3PT 能力值 ≥ 78：Devin Vassell `91`、Chuma Okeke `86`、Michael Phelps `84`、De'Aaron Fox `79`），中锋 David Robinson（`91 中投 / 70 3PT`）同样具备拉开罚球线乃至弧顶空间的能力。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12，含槽位 38 `FLOPPY`) + 挡拆外弹三分 (Cat 4) 数量：**17 / 38**（`5 个 Cat 4` + `12 个 Cat 12`）。
  - 占比得分：**44.7%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核验，远超 `Perimeter Centric` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于 `_KB_CANDIDATES_INDEX.json` 与实机 UI 可装配战术池（`in_ui_playbook_pool == true`），专属于圣安东尼奥马刺的牛角/系列/西班牙挡拆词条，零撞车。

1. **Michael Phelps（C1 第一核心专属战术池，5 个）**：
   - `FIST 62 HORNS NASH` *(挡拆外弹三分)*：借双人掩护纳什式绕筐兜传外弹三分，发挥 `98 传球精准度`。
   - `FIST 15 SPAIN LOOP` *(挡拆)*：马刺式西班牙连环背掩护挡拆，兼顾顺下与射手兜出。
   - `QUICK 1 HORNS` *(三分)*：牛角接掩护直接急停或接投三分 (`84 3PT / 99 中投`)。
   - `FIST SPURS ZIP 2` *(挡拆选项)*：马刺队标专属拉链切出挡拆，直接为 Phelps 清出中路通道。
   - `GIVE 53 HORNS FIST` *(手递手)*：大个牛角手递手直转双卫挡拆，减少阵地停球。
2. **De'Aaron Fox（C2 第二核心专属战术池，4 个）**：
   - `FIST 15 GIVE HORNS` *(挡拆)*：手递手接球顺势高速切入，释放 `89 速度 / 92 上篮`。
   - `FIST 51 5OUT STS` *(挡拆选项)*：五外空间连环下掩护挡拆，惩罚沉退护框。
   - `ISO 12 SPLIT` *(单打)*：边路交叉掩护后清出空间由 Fox 一步加速撕裂。
   - `QUICK 23 GIVE 1` *(三分)*：反跑手递手回传外线射手群。
3. **David Robinson & Devin Vassell（C3 / 首发核心专属战术池，4 个）**：
   - `FIST 15 POP ANGLE` *(挡拆外弹三分)*：Robinson 掩护后斜角外弹至甜蜜中远投区。
   - `HIGH 5OUT` *(高位背身)*：五外高位策应轴心 (`96 后仰 / 95 勾手`)。
   - `QUICK 32 HORNS` *(三分)*：Devin Vassell (`91 3PT`) 牛角无球接投首选。
   - `QUICK 51 SPLIT` *(三分)*：Robinson 高位持球配合 Vassell / Okeke 弱侧交叉掩护。
4. **Willie Anderson / Ken Johnson / 替补火力组（替补核心战术池，3 个，装配入 Bench 槽）**：
   - `QUICK 15 ELBOW` *(三分)*：替补 Sean Elliott (`85 3PT`) / Keldon Johnson (`83 3PT`) 肘区掩护三分。
   - `FIST 5 SLIP DIVE` *(挡拆)*：Ken Johnson (`99 近投 / 94 原地扣篮`) 假掩护暴扣吃饼。
   - `PUNCH 5 DIVE` *(低位背身)*：Ken Johnson / Uwe Blab 内线深位要位与补篮压迫。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: Phelps + Fox + Vassell + Okeke + Robinson)**：
   - **核心优势面**：五人外防全部达到 `81–89` 且全员具备投射威胁，攻防零明显漏洞；双控球阅读配合马刺传切体系让对手防不胜防。
   - **联动战术**：`FIST SPURS ZIP 2`、`FIST 15 SPAIN LOOP`、`QUICK 32 HORNS`、`QUICK 14 SERIES`、`HIGH 5OUT`。
2. **阵容 B：衔接段阵 (Staggered: Phelps/Fox + Willie Anderson + Keldon Johnson + Okeke + Ken Johnson)**：
   - **核心优势面**：换上 **Willie Anderson**（`90 外防 / 87 3PT`）维持外线压迫力，同时由 **Ken Johnson**（`98/98 篮板 / 88 盖帽`）与 Keldon（`83 3PT`）统治前场篮板与二次进攻。
   - **联动战术**：`FIST 14 HORNS`、`QUICK 42 HORNS`、`FIST 5 SLIP DIVE`、`PUNCH 5 DIVE`、`GIVE 52 MOTION`。
3. **阵容 C：纯替补铁闸篮板阵 (Bench Unit: Fox/Soto + Anderson + Elliott + Keldon + Blab/Ken Johnson)**：
   - **核心优势面**：由 Uwe Blab（`97/95 篮板 / 86 盖帽`）与 Ken Johnson 筑起替补内线禁飞区，外围由 Anderson + Elliott（`85 3PT`）+ Keldon（`83 3PT`）精准开火，David Wingate（`83 外防 / 75 抢断`）担任替补领防工兵。
   - **联动战术**：`FIST 15 POP`、`QUICK 15 ELBOW`、`QUICK 43 GIVE LOOP`、`GIVE HORNS QUICK`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Phelps + Fox + Anderson + Vassell + Robinson)**：
   - **核心优势面**：用 **Willie Anderson**（`90 外防 / 87 横移 / 87 3PT`）搭档 Vassell（`88 外防`）与 Robinson（`98 内防 / 89 外防`），形成联盟最恐怖的五人全换防 (`SWITCH`) 铁血收官阵。
   - **联动战术**：`QUICK 12 END`、`FIST 5 END`、`ISO 1 GO END`、`HIGH 4 PINCH END`、`PUNCH 32 FIST END`、`ISO 1 END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Limit Perimeter / No Threes (限制外线三分)` → `Protect The Paint (护筐保护禁区)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：设定为 **`44`**，鉴于 Phelps (`81`)、Fox (`81`)、Vassell (`88`)、Anderson (`90`)、Okeke (`84`) 与 Robinson (`89 外防 / 98 内防`) 均具备顶级单防能力，低协防可杜绝放空对手射手。
* **`ZoneUsage` 联防使用率**：保持在 **`6`**，主打紧贴人盯人及全换防体系，仅在替补弱外防控卫 Lewis Soto (`40 外防`) 短暂登场时使用联防。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严格管控低防替补出场窗口，保护双控核与外线 3&D 群黄金时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Michael Phelps + De'Aaron Fox + Willie Anderson + Lewis Soto | Phelps 锁定 `34m`，Fox 锁定 `33m`，Anderson（多顶防 SF/SG）打 `24m`；Lewis Soto 严格控在 `<= 6m` 或仅伤停调用 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Lewis Soto (`40 外防 / 30 内防`) / Deion Morris Sr. (`49 外防`) / Luke Kornet (`28 外防 / 33 速度`) | 以上三名深度替补严格限制在 `<= 8m` 垃圾时间，严禁在强强对话或收官阶段登场暴露防线 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Devin Vassell (`91 3PT`) / Michael Phelps (`84 3PT`) / Chuma Okeke (`86 3PT`) | Vassell `32m`、Phelps `34m`、Okeke `28–30m` 搭配 Willie Anderson (`24m`, `87 3PT`)，确保外线空间永不断电 |

---

## 4. 68 槽战术手册终极装填清单

> 全部常规与替补主战术 100% 精确对齐 `_KB_CANDIDATES_INDEX.json` 与 `native_plays_complete_catalog_v1.json`（`in_ui_playbook_pool == true`）。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 14 HORNS` | 外弹三分 (Pick & Fade 3PT) | Phelps / Fox 牛角高位挡拆外弹三分，释放 Okeke (`86 3PT`) [pos:1/2/4/5] |
| 1 | `FIST 14 HORNS FLAT` | 外弹三分 (Pick & Fade 3PT) | 牛角平拉开外弹三分，创造双后卫突破或外传弧顶窗口 [pos:1/2/3/4/5] |
| 2 | `FIST 62 HORNS NASH` | 外弹三分 (Pick & Fade 3PT) | Phelps (`98 传球`) 借双掩护纳什式绕筐外弹三分 [pos:1/2/3/4/5] |
| 3 | `FIST 15 POP ANGLE` | 外弹三分 (Pick & Fade 3PT) | David Robinson (`91 中投 / 70 3PT`) 斜角外弹拉空禁区 [pos:1/2/3/4/5] |
| 4 | `QUICK 32 HORNS` | 三分 (3PT) | Devin Vassell (`91 3PT`) 牛角无球假手递手兜出三分 [pos:1/2/4/5] |
| 5 | `QUICK 42 HORNS` | 三分 (3PT) | Chuma Okeke 掩护释放 Vassell / Willie Anderson 侧翼三分 [pos:1/2/3/4/5] |
| 6 | `QUICK 1 HORNS` | 三分 (3PT) | Michael Phelps (`HOF 接球投篮 / 84 3PT`) 借牛角掩护三分 [pos:1/2/3/4/5] |
| 7 | `QUICK 3 HORNS FLEX` | 三分 (3PT) | 马刺 Flex 连续切出三分，惩罚对手追防与错位换防 [pos:1/2/3/5] |
| 8 | `QUICK 14 SERIES` | 三分 (3PT) | 经典马刺系列无球连环掩护三分，最大化 `MOTION_READ_REACT` [pos:1/2/3/4/5] |
| 9 | `QUICK 14 SERIES 2` | 三分 (3PT) | 第二侧转移接应三分，专治对手提前封堵第一侧接球 [pos:1/2/3/4/5] |
| 10 | `QUICK 2 CHEST FLARE` | 三分 (3PT) | Phelps / Fox 弧顶传导后二号位外弹底角三分 [pos:1/2/3/4/5] |
| 11 | `QUICK 51 SPLIT` | 三分 (3PT) | David Robinson 高位分球配合双外线交叉掩护三分 (`SPLIT_CONNECTION`) [pos:1/2/3/4/5] |
| 12 | `QUICK 23 GIVE 1` | 三分 (3PT) | 手递手衔接侧翼三分，释放 Vassell / Keldon 接投火力 [pos:1/2/3/4/5] |
| 13 | `FIST 15 HORNS STS` | 挡拆 (Pick & Roll) | Phelps + Robinson 牛角连环下掩护挡拆顺下 [pos:1/2/3/4/5] |
| 14 | `FIST 15 GIVE HORNS` | 挡拆 (Pick & Roll) | 手递手直转五号位挡拆，Fox (`89 速度`) 高速切入篮下 [pos:1/2/4/5] |
| 15 | `FIST 15 SPAIN LOOP` | 挡拆 (Pick & Roll) | 西班牙挡拆连环背掩护，为 Robinson / Vassell 创造双选威胁 [pos:1/2/4/5] |
| 16 | `FIST STS SPAIN` | 挡拆 (Pick & Roll) | 连续下掩护接西班牙背掩护，彻底撕裂沉退与换防体系 [pos:1/2/3/4/5] |
| 17 | `FIST SPURS ZIP 2` | 挡拆选项 (P&R Option) | 马刺系经典拉链切出挡拆选项，兼顾顺下与外传射手 [pos:1/2/4/5] |
| 18 | `FIST 51 5OUT STS` | 挡拆选项 (P&R Option) | 五外连环下掩护挡拆选项，释放 Fox 下坡突破终结 [pos:1/3/4/5] |
| 19 | `FIST 45 CNR 5OUT` | 挡拆选项 (P&R Option) | 五外四五号位双掩护直找底角定点射手 [pos:1/2/4/5] |
| 20 | `ISO 12 SPLIT` | 单打 (Isolation) | De'Aaron Fox (`92 上篮 / 92 中投`) 边路清空单挑硬解 [pos:1/2/3/5] |
| 21 | `ISO 4 HIGH FIST STS` | 单打 (Isolation) | David Robinson 高位面框单挑或转连环掩护进攻 [pos:1/2/4/5] |
| 22 | `HIGH 5OUT` | 高位背身 (Post High) | David Robinson (`96 后仰 / 95 勾手`) 五外高位策应发牌 [pos:1/2/3/4/5] |
| 23 | `HIGH 25 GIVE` | 高位背身 (Post High) | 二五号位高位肘区手递手策应与反切 (`HIGH_POST_HUB`) [pos:1/2/4/5] |
| 24 | `CUT 3 HORNS` | 切入 (Cutter) | 牛角侧翼空切，释放 Willie Anderson (`92 上篮`) / Keldon [pos:2/3/4/5] |
| 25 | `CUT 5 HORNS DIVE` | 切入 (Cutter) | 五号位牛角假外弹深切篮下，配合 Phelps `HOF 十美分` 喂球 [pos:1/3/4/5] |
| 26 | `GIVE 53 HORNS FIST` | 手递手 (Handoff) | 牛角五三号位手递手转挡拆，无缝连接投切 [pos:1/3/4/5] |
| 27 | `GIVE 52 MOTION` | 手递手 (Handoff) | 动态五二号位手递手，持续运转马刺传切体系 [pos:1/2/3/4/5] |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 15 POP` | 外弹三分 (Pick & Fade 3PT) | 替补挡拆外弹三分，搭配 Luke Kornet (`65 3PT`) / Okeke [pos:1/2/3/4/5] |
| 31 | `QUICK 15 ELBOW` | 三分 (3PT) | 肘区掩护接 Sean Elliott (`85 3PT`) / Keldon Johnson 三分 [pos:1/2/4/5] |
| 32 | `QUICK 43 GIVE LOOP` | 三分 (3PT) | 替补手递手绕圈连续掩护三分，打击对手第二阵容 [pos:1/3/4/5] |
| 33 | `FIST 5 SLIP DIVE` | 挡拆 (Pick & Roll) | Ken Johnson (`99 近投 / 94 原地扣篮`) / Uwe Blab 滑切吃饼 [pos:1/2/3/4/5] |
| 34 | `PUNCH 5 DIVE` | 低位背身 (Post Low) | 内线背身强吃衔接空切，发挥 Ken Johnson 前板威慑 [pos:1/2/3/4/5] |
| 35 | `GIVE HORNS QUICK` | 手递手 (Handoff) | 替补牛角快速手递手起手，由 Fox / Soto 衔接发起 [pos:2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 [pos:1/2/3/4/5] |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 [pos:1/2/3/4/5] |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 [pos:1/2/3/4/5] |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 [pos:1/2/5] |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `QUICK 12 END` | 末段关键球 (Endgame) | Devin Vassell (`91 3PT`) / Michael Phelps (`84 3PT`) 末段接球绝杀 |
| 51 | `FIST 5 END` | 末段关键球 (Endgame) | Phelps + David Robinson 读秒高位挡拆，兼顾顺下造犯规与外弹 |
| 52 | `ISO 1 GO END` | 末段关键球 (Endgame) | De'Aaron Fox (`89 速度 / Gold 第一步大师`) 边线发球闪电单挑 |
| 53 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | David Robinson 肘区策应面框，阅读包夹选择中投或分球 |
| 54 | `PUNCH 32 FIST END` | 末段关键球 (Endgame) | 假背身吸引协防后转外线手递手绝杀投篮 |
| 55 | `ISO 1 END` | 末段关键球 (Endgame) | Michael Phelps (`99 中投 / 97 控球`) 末段稳健清空单挑 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST SPURS ZIP 2`（挡拆选项 (P&R Option)）
2. `FIST 15 SPAIN LOOP`（挡拆 (Pick & Roll)）
3. `FIST 14 HORNS`（外弹三分 (Pick & Fade 3PT)）
4. `QUICK 32 HORNS`（三分 (3PT)）
5. `QUICK 14 SERIES`（三分 (3PT)）
6. `QUICK 51 SPLIT`（三分 (3PT)）
7. `HIGH 5OUT`（高位背身 (Post High)）
8. `GIVE 53 HORNS FIST`（手递手 (Handoff)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Michael Phelps** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `1 (Isolation)` | `True` | `14`（C1战术大师与全队发牌枢纽，极高挡拆阅读） |
| **De'Aaron Fox** | SG/PG | `4 (P&R Handler)` | `1 (Isolation)` | `11 (Cutter)` | `14 (3 PT)` | `True` | `15`（C2加速突破手与二号持球发动机自由攻坚） |
| **Devin Vassell** | SF | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（首发3&D核心射手严格执行无球连环掩护） |
| **Chuma Okeke** | PF | `14 (3 PT)` | `7 (P&R Roll Man)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（首发空间四号位专职外弹三分与换防） |
| **David Robinson** | C | `8 (Post Low)` | `7 (P&R Roll Man)` | `9 (Post High)` | `13 (Handoff Pass)` | `False` | `68`（C3攻防一体支柱兼顾高低位终结与外弹牵制） |
| **Willie Anderson** | SG/SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `True` | `82`（铁闸侧翼兼备顶级单防与无球跑位投射） |
| **Ken Johnson** | PF/C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `84`（替补前板怪兽与吃饼终结者严格跑顺下战术） |
| **Keldon Johnson** | SF/PF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `78`（替补强壮侧翼平衡空切冲击与定点三分） |
| **Uwe Blab** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `13 (Handoff Pass)` | `0 (None)` | `False` | `86`（替补护框篮板中锋严控外线出手） |
| **Sean Elliott** | SF | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（替补高命中射手严格绕掩护跑三分战术） |
| **David Wingate** | SG/SF | `11 (Cutter)` | `12 (Handoff Rec)` | `4 (P&R Handler)` | `0 (None)` | `False` | `84`（外围防守工兵以中距离空切与接应为主） |
| **Luke Kornet** | C | `7 (P&R Roll Man)` | `14 (3 PT)` | `13 (Handoff Pass)` | `0 (None)` | `False` | `86`（功能型大个高纪律掩护外弹） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，锁定 **Michael Phelps** `34 分钟`、**De'Aaron Fox** `33 分钟`、**David Robinson** `32 分钟`；
   - **Devin Vassell** `32 分钟`、**Chuma Okeke** `28 分钟`、**Willie Anderson** `24 分钟`、**Ken Johnson** `18 分钟`、**Keldon Johnson** `16 分钟`、**Sean Elliott / Uwe Blab** 各 `11–12 分钟` 组成严密 9–10 人轮换。
2. **无形资产逆向求解边界**：
   - 核心与主力轮换（Phelps, Fox, Robinson, Vassell, Okeke, Anderson）无形资产维持在 `80–96`；
   - 深度防守漏洞球员（Lewis Soto, Deion Morris Sr., Luke Kornet, Harrison Barnes）无形资产坚决压至 `26–40`，阻止系统 AI 滥用垃圾时间球员。
