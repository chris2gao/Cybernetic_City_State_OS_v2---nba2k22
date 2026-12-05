# 印第安纳步行者 (IND) 2023-24 赛季季后赛 16 强攻防战术与上场数据深化报告

> **文档标识 (Document ID)**: `SOP-PLAYOFFS-16-TEAM-TACTICAL-DESIGN-V1 (2026-12 季后赛专项版)`  
> **数据基准**: `2023-2024_M07_PLAYOFFS`（常规赛 82 场完赛暨季后赛开打全量快照）  
> **季后赛席位**: `East #7`（常规赛战绩 **`43-39`**，胜率 `0.524`，场均得分 `106.3` / 失分 `103.8`）  
> **PlaybookID 独占绑定**: `18` (`Pacers Playbook`, 严格 1 对 1 独占绑定)  

---

## 1. 球队风格诊断与建队思路

### 1.0 本季实测上场球员数据表现与轮换效率诊断 (Active-Rotation Data Research)
> 依据 `2023-2024_M07_PLAYOFFS` `player_monthly_stats` 全量提取本队实际登场上场球员（共 **15** 人），用于剔除未上场/低效球员、紧缩季后赛 **9 人** 核心轮换：

| 球员 | 位置 | 场次 (GP) | 场均时间 (MPG) | 得分 (PPG) | 篮板 (RPG) | 助攻 (APG) | 投篮 (FG%) | 三分 (3P%) | 季后赛轮换定位 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Pascal Siakam** | PF | 82 | 34.4 | 19.5 | 8.3 | 6.5 | 48.7% | 35.8% | 首发核心 |
| **Tyrese Haliburton** | PG | 79 | 33.8 | 21.7 | 3.1 | 10.2 | 45.9% | 41.0% | 首发核心 |
| **Wayman Tisdale** | SF | 82 | 32.0 | 13.8 | 8.4 | 4.6 | 46.5% | 35.2% | 首发核心 |
| **Chris Duarte** | SG | 82 | 28.9 | 13.2 | 3.6 | 2.7 | 47.3% | 42.1% | 首发核心 |
| **Myles Turner** | C | 79 | 26.3 | 9.7 | 4.8 | 1.0 | 40.6% | 32.5% | 首发核心 |
| **Isaiah Jackson** | C | 71 | 23.3 | 8.0 | 6.3 | 0.8 | 46.3% | 10.7% | 常规赛边缘 |
| **Daniel Theis** | PF | 53 | 23.0 | 7.3 | 5.2 | 1.5 | 45.8% | 27.3% | 季后赛轮换 |
| **Aaron Nesmith** | SF | 43 | 21.9 | 9.2 | 3.6 | 1.1 | 45.6% | 35.8% | 季后赛轮换 |
| **T.J. McConnell** | PG | 82 | 19.1 | 5.7 | 1.8 | 5.1 | 49.1% | 28.6% | 季后赛轮换 |
| **Nickeil Alexander-Walker** | SG | 57 | 18.5 | 7.3 | 1.4 | 1.9 | 53.7% | 25.0% | 季后赛轮换 |
| **Kent Bazemore** | SF | 53 | 11.4 | 3.0 | 1.0 | 1.1 | 41.8% | 35.5% | 常规赛边缘 |
| **Obi Toppin** | PF | 10 | 9.3 | 3.2 | 1.9 | 0.6 | 47.8% | 30.0% | 常规赛边缘 |
| **Malachi Flynn** | PG | 3 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0% | 0.0% | 常规赛边缘 |
| **JaMychal Green** | PF | 1 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0% | 0.0% | 常规赛边缘 |
| **Bruce Brown** | SG | 3 | 1.0 | 0.0 | 0.0 | 0.7 | 0.0% | 0.0% | 常规赛边缘 |

### 1.1 季后赛紧缩核心轮换盘点（基于 2023-2024_M07_PLAYOFFS 实测数据）
* **第一核心与进攻发动机**：**Tyrese Haliburton**（战力评分 `98`，常规赛 `33.8m / 21.7p`），季后赛第一持球攻坚点。
* **第二核心与二号终结点**：**Pascal Siakam**（战力评分 `98`，常规赛 `34.4m / 19.5p`），承担次级发起与关键时刻接应。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Tyrese Haliburton**
  - 首发 SG: **Chris Duarte**
  - 首发 SF: **Wayman Tisdale**
  - 首发 PF: **Pascal Siakam**
  - 首发 C: **Myles Turner**
* **季后赛主要替补轮换 (Bench 4，紧缩至 9 人)**：包含 T.J. McConnell, Daniel Theis, Nickeil Alexander-Walker, Aaron Nesmith。

### 1.2 建队思路定调
* **主建队路线**：**【哈利伯顿极限跑轰五外 + 西亚卡姆全能错位流（季后赛紧缩高强度版）】**。
* **教练战术体系建议**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **进攻重点 POE 1–3**：`Pick & Roll Offense (挡拆进攻)` → `Space The Floor (拉开空间投射)` → `Play Through Star (围绕巨头核心发起)`
  - **Freelance 1–4 优先级**：`21 (PACE)` / `5 (FOUR_OUT)` → `16 (WARRIORS)` → `18 (FLOW)` → `24 (SEVEN_SECONDS)`
  - **教练节奏与轮换紧缩**：`RunPlayTendency: 78`、`BenchDepth: 9`（季后赛严控 9 人轮换，缩短替补垃圾时间）。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **4/5** 名有效三分射手（3PT 能力值 ≥ 78）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**15 / 39**。
  - 占比得分：**38.5%**（按原生目录核算）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），排除 80 年代以前过时无三分战术。

1. **Tyrese Haliburton（核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：高位五外展开挡拆，拉空禁区走廊，创造绝佳急停三分或顺下连线机会。
   - `FIST 14 STS DOWN` *(挡拆选项)*：挡拆起手接连环下掩护，迫使对方换防后小打大或直接干拔三分。
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：破包夹短顺下分球，精准找底角大空位射手。
   - `ISO 1 GO SIDE` *(单打)*：季后赛防线收紧时的一对一强拆撕裂。
   - `PUNCH 13 BOX RIP` *(背身/错位)*：牛角背掩护接球背身点名对方防守弱环。
2. **Pascal Siakam（核心专属战术池，4 个）**：
   - `QUICK 12 STS` *(三分)*：连环无球掩护兜出，高效接球投篮。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子战术，惩罚对手强侧过度协防。
   - `FIST 15 SLIP` *(挡拆)*：假掩护直接滑切顺下，破解季后赛无限换防。
   - `GIVE 23 PISTOL` *(手递手)*：边线手枪战术推进，手递手接球直接攻筐或急停中投。
3. **T.J. McConnell（第六人核心替补战术池，3 个，装配入 Bench 槽）**：
   - `FIST 15` *(基础挡拆选项)*：衔接段清晰高效的双人挡拆。
   - `QUICK 13 FLARE` *(三分)*：外弹掩护接球跳投三分。
   - `PUNCH 24` *(背身单打)*：腰位错位单挑惩罚对手替补。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套季后赛 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters)**：
   - **核心优势面**：常规赛验证过的最高净效率组合，主攻双核与空间射手最大化拉开防线。
   - **联动战术**：`FIST 14 STS DOWN`、`FIST 15 5OUT SPREAD`、`QUICK 12 STS`、`GIVE 23 PISTOL`、`CUT 15 HORNS ALLEY`。
2. **阵容 B：衔接段阵 (Staggered Core + Bench)**：
   - **核心优势面**：Tyrese Haliburton/Pascal Siakam 错峰带队，保持场上始终有至少一位持球核心。
   - **联动战术**：`FIST 15`、`GIVE 53 FIST`、`HIGH 15 CLEAR`、`QUICK 13 FLARE`、`PUNCH 24`。
3. **阵容 C：高强度防守反击阵 (Playoff Transition)**：
   - **核心优势面**：保护后场篮板、减少非受迫性失误、快速抢攻未落位防线。
   - **联动战术**：`QUICK 12 DOWN ELEVATOR`、`FIST 14 DOWN`、`ISO 1 SPREAD`、`CUT 15 HOOK ALLEY`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup)**：
   - **核心优势面**：季后赛最后 5 分钟抗无限换防点名，确保关键球命中率。
   - **联动战术**：`ISO 1 FIST END`、`ISO 1 GO END`、`FIST 5 END`、`PUNCH 32 FIST END`、`HIGH 4 PINCH END`、`ISO 1 END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：推荐控制在 **`40–45`**，季后赛严防放空底角射手。
* **`ZoneUsage` 联防使用率**：推荐保持在 **`5–10`**，主力人盯人为主，短暂联防打乱对手节奏。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 季后赛门禁约束**：主力双核拉满 36–39 分钟，防守漏洞严控 <= 14–18 分钟，严防后卫拥挤踩踏。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队季后赛执行策略说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Tyrese Haliburton + Chris Duarte 等 | 季后赛严控 3 后卫同场，双卫吃满 68-74m，替补后卫 <= 24m |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | 外防 < 65 球员 | 季后赛防被针对点名单挑，严格限时 <= 16m |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | 3PT ≥ 80 / 命中率≥37%射手 | 维持季后赛半场阵地绝对进攻空间 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **39 条 UI 可见主战术**；末段槽 10 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 22 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 15 POP` | 挡拆外弹三分 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 1 | `FIST 14 POP CNR` | 挡拆外弹三分 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 2 | `FIST 5 SHORT 4 CNR` | 挡拆战术选项 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 3 | `FIST 14 HORNS FLAT` | 挡拆外弹三分 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 4 | `FIST 14 STS DOWN` | 挡拆战术选项 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 5 | `FIST 5OUT 4` | 挡拆战术选项 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 6 | `FIST 15 SLIP` | 挡拆战术 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 7 | `CUT 15 SLIP` | 挡拆战术 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 8 | `FIST 15 GIVE` | 挡拆战术 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 9 | `FIST 14 SIDE STS` | 挡拆外弹三分 | Tyrese Haliburton/Myles Turner 主力体系联动执行 |
| 10 | `FLOPPY` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 11 | `QUICK 12 HAMMER` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 12 | `QUICK 12 FLARE` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 13 | `QUICK 12 STS` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 14 | `QUICK 3 RIP 5OUT` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 15 | `GIVE 52 5OUT` | 手递手 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 16 | `GIVE 42 HORNS FIST` | 手递手 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 17 | `GIVE 53 FIST JOKER` | 手递手 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 18 | `CUT 15 HORNS ALLEY` | 切入 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 19 | `FIST 1 POP` | 挡拆外弹三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 20 | `QUICK 12 ELEVATOR` | 三分 | Pascal Siakam 与外线射手群阵地战术 |
| 21 | `QUICK 13 FLARE` | 三分 | Pascal Siakam 与外线射手群阵地战术 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 17 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 15` | 挡拆战术选项 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 32 | `FIST 4 OUT SHORT` | 挡拆外弹三分 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 33 | `FIST 15 POP` | 挡拆外弹三分 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 34 | `FIST 15 DOWN SPREAD` | 挡拆战术 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 35 | `FIST 14 POP` | 挡拆外弹中投 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 36 | `CUT 5 OUT` | 切入 | 【全队通用容灾】五外无球后门空切，核心伤停时保底稳定袭筐 |
| 37 | `21 DELAY GIVE` | 手递手 | 【全队通用容灾】弧顶延迟发牌手递手，避免陷入停球盲目单打 |
| 38 | `FLOPPY` | 三分 | 【全队通用容灾】经典双底线掩护射手兜出，高容错制造空位三分 |
| 39 | `FIST 15` | 挡拆战术选项 | 【全队通用容灾】基础高位 1-5 挡拆多选项，全员可用破僵局 |
| 40 | `GIVE 53 FIST` | 手递手 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 41 | `GIVE 51 5OUT` | 手递手 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 42 | `GIVE 35 ELBOW PITCH` | 手递手 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 43 | `HIGH 5OUT` | 高位背身单打 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 44 | `PUNCH 3 HAMMER` | 后卫背身单打 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 47 | `QUICK 13 CURL` | 中投 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 48 | `CUT 2 DIVE 4 OUT` | 切入 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 49 | `CUT 14 ALLEY` | 切入 | T.J. McConnell 领衔替补阵容衔接段战术 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 FIST END` | 单打 | 哈利伯顿关键球：先假挡拆换防后单打 |
| 51 | `ISO 1 GO END` | 单打 | 哈利伯顿：高速清空单挑强吃 |
| 52 | `5OUT BIG TOP ISO 4` | 单打 | 西亚卡姆：五外点名对方最弱防守人 |
| 53 | `FIST 5 END` | 挡拆战术 | 最后回合经典 1-5 高位挡拆 |
| 54 | `FIST 5 SHORT 4 CNR` | 挡拆战术选项 | 抗末段上线包夹：短顺下 4v3 分底角 |
| 55 | `FIST 15 SLIP` | 挡拆战术 | 抗末段无限换防：假掩护直接滑切绝杀 |
| 56 | `PUNCH 32 FIST END` | 后卫背身单打 | 狄龙/西卡错位背身+转挡拆 |
| 57 | `HIGH 4 PINCH END` | 高位背身单打 | 西卡高位轴心发牌防包夹 |
| 58 | `QUICK LAST SECOND "3"` | 最后时刻绝杀 | 最后几秒直接制造三分绝杀机会 |
| 59 | `QUICK ".2" BASE 3 "3"` | 最后时刻绝杀 | 0.2 秒底线发球接球直接三分绝杀 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 15 POP`（核心快捷战术）
2. `FIST 14 POP CNR`（核心快捷战术）
3. `FIST 5 SHORT 4 CNR`（核心快捷战术）
4. `FIST 14 HORNS FLAT`（核心快捷战术）
5. `FIST 14 STS DOWN`（核心快捷战术）
6. `FIST 5OUT 4`（核心快捷战术）
7. `FIST 15 SLIP`（核心快捷战术）
8. `CUT 15 SLIP`（核心快捷战术）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；仅针对季后赛 **9 人** 核心轮换配置。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Tyrese Haliburton** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Chris Duarte** | SG | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Wayman Tisdale** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Pascal Siakam** | PF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Myles Turner** | C | `7 (P&R Roll Man)` | `14 (3 PT)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **T.J. McConnell** | PG | `11 (Cutter)` | `4 (P&R Handler)` | `11 (Cutter)` | `0 (None)` | `False` | `80`（季后赛紧缩轮换纪律） |
| **Daniel Theis** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Nickeil Alexander-Walker** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Aaron Nesmith** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **季后赛核心出场时间锁定**：
   - 第一核心 **Tyrese Haliburton** 出场 **37–39 分钟**，第二核心 **Pascal Siakam** 出场 **35–37 分钟**；
   - 紧缩至 **9 人轮换**，第 10 人起非垃圾时间不进入常规轮换。
2. **无形资产逆向求解边界**：
   - 季后赛核心首发（Tyrese Haliburton, Chris Duarte, Wayman Tisdale, Pascal Siakam, Myles Turner）无形资产锁定 `86–98`；
   - 季后赛第 6–9 人锁定 `68–76`；其余边缘替补统一压低至 `25–35`。
