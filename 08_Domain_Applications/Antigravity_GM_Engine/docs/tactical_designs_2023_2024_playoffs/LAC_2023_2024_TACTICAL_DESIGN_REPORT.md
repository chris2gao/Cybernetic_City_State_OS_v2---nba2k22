# 洛杉矶快船 (LAC) 2023-24 赛季季后赛 16 强攻防战术与上场数据深化报告

> **文档标识 (Document ID)**: `SOP-PLAYOFFS-16-TEAM-TACTICAL-DESIGN-V1 (2026-12 季后赛专项版)`  
> **数据基准**: `2023-2024_M07_PLAYOFFS`（常规赛 82 场完赛暨季后赛开打全量快照）  
> **季后赛席位**: `West #4`（常规赛战绩 **`43-39`**，胜率 `0.524`，场均得分 `106.4` / 失分 `104.1`）  
> **PlaybookID 独占绑定**: `5` (`Clippers Playbook`, 严格 1 对 1 独占绑定)  

---

## 1. 球队风格诊断与建队思路

### 1.0 本季实测上场球员数据表现与轮换效率诊断 (Active-Rotation Data Research)
> 依据 `2023-2024_M07_PLAYOFFS` `player_monthly_stats` 全量提取本队实际登场上场球员（共 **15** 人），用于剔除未上场/低效球员、紧缩季后赛 **9 人** 核心轮换：

| 球员 | 位置 | 场次 (GP) | 场均时间 (MPG) | 得分 (PPG) | 篮板 (RPG) | 助攻 (APG) | 投篮 (FG%) | 三分 (3P%) | 季后赛轮换定位 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Benoit Benjamin** | C | 69 | 35.8 | 20.3 | 10.8 | 4.4 | 48.9% | 31.5% | 首发核心 |
| **Kawhi Leonard** | SF | 64 | 32.7 | 17.4 | 4.9 | 5.1 | 46.6% | 34.3% | 首发核心 |
| **James Harden** | SG | 76 | 30.3 | 15.3 | 5.2 | 7.4 | 48.2% | 35.3% | 首发核心 |
| **Paul George** | SG | 82 | 30.0 | 16.3 | 3.6 | 5.3 | 48.9% | 43.5% | 季后赛轮换 |
| **Sidney Moss** | PF | 59 | 28.1 | 8.9 | 6.8 | 2.8 | 41.5% | 29.1% | 首发核心 |
| **Russell Westbrook** | PG | 50 | 27.1 | 8.9 | 6.4 | 7.7 | 42.1% | 26.3% | 季后赛轮换 |
| **P.J. Tucker** | PF | 8 | 24.1 | 4.1 | 2.1 | 1.2 | 23.1% | 22.2% | 常规赛边缘 |
| **Wayne Selden Jr.** | SF | 82 | 23.6 | 8.6 | 2.7 | 1.7 | 48.9% | 38.1% | 季后赛轮换 |
| **Ivica Zubac** | C | 71 | 22.8 | 9.9 | 7.4 | 1.4 | 63.4% | 0.0% | 常规赛边缘 |
| **Jason Preston** | PG | 71 | 22.0 | 7.0 | 3.0 | 5.2 | 41.6% | 39.3% | 首发核心 |
| **Brandon Boston Jr.** | SG | 80 | 15.5 | 5.6 | 1.7 | 0.9 | 49.2% | 31.6% | 季后赛轮换 |
| **Nah'Shon Hyland** | SG | 34 | 13.1 | 4.9 | 1.1 | 1.9 | 41.3% | 32.9% | 常规赛边缘 |
| **Norman Powell** | SF | 32 | 12.2 | 5.8 | 0.7 | 0.8 | 42.4% | 31.0% | 常规赛边缘 |
| **Mason Plumlee** | C | 3 | 1.3 | 0.0 | 0.0 | 0.0 | 0.0% | 0.0% | 常规赛边缘 |
| **Jay Scrubb** | SG | 1 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0% | 0.0% | 常规赛边缘 |

### 1.1 季后赛紧缩核心轮换盘点（基于 2023-2024_M07_PLAYOFFS 实测数据）
* **第一核心与进攻发动机**：**Benoit Benjamin**（战力评分 `98`，常规赛 `35.8m / 20.3p`），季后赛第一持球攻坚点。
* **第二核心与二号终结点**：**James Harden**（战力评分 `98`，常规赛 `30.3m / 15.3p`），承担次级发起与关键时刻接应。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Jason Preston**
  - 首发 SG: **James Harden**
  - 首发 SF: **Kawhi Leonard**
  - 首发 PF: **Sidney Moss**
  - 首发 C: **Benoit Benjamin**
* **季后赛主要替补轮换 (Bench 4，紧缩至 9 人)**：包含 Paul George, Russell Westbrook, Wayne Selden Jr., Brandon Boston Jr.。

### 1.2 建队思路定调
* **主建队路线**：**【卡椒+哈登三核挡拆单挑与错位点名流（季后赛紧缩高强度版）】**。
* **教练战术体系建议**：
  - **PreferredSystem / ActiveSystem**：`Perimeter Centric`
  - **进攻重点 POE 1–3**：`Pick & Roll Offense (挡拆进攻)` → `Space The Floor (拉开空间投射)` → `Play Through Star (围绕巨头核心发起)`
  - **Freelance 1–4 优先级**：`21 (PACE)` / `5 (FOUR_OUT)` → `16 (WARRIORS)` → `18 (FLOW)` → `24 (SEVEN_SECONDS)`
  - **教练节奏与轮换紧缩**：`RunPlayTendency: 78`、`BenchDepth: 9`（季后赛严控 9 人轮换，缩短替补垃圾时间）。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **4/5** 名有效三分射手（3PT 能力值 ≥ 78）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**16 / 39**。
  - 占比得分：**41.0%**（按原生目录核算）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），排除 80 年代以前过时无三分战术。

1. **Benoit Benjamin（核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：高位五外展开挡拆，拉空禁区走廊，创造绝佳急停三分或顺下连线机会。
   - `FIST 14 STS DOWN` *(挡拆选项)*：挡拆起手接连环下掩护，迫使对方换防后小打大或直接干拔三分。
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：破包夹短顺下分球，精准找底角大空位射手。
   - `ISO 1 GO SIDE` *(单打)*：季后赛防线收紧时的一对一强拆撕裂。
   - `PUNCH 13 BOX RIP` *(背身/错位)*：牛角背掩护接球背身点名对方防守弱环。
2. **James Harden（核心专属战术池，4 个）**：
   - `QUICK 12 STS` *(三分)*：连环无球掩护兜出，高效接球投篮。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子战术，惩罚对手强侧过度协防。
   - `FIST 15 SLIP` *(挡拆)*：假掩护直接滑切顺下，破解季后赛无限换防。
   - `GIVE 23 PISTOL` *(手递手)*：边线手枪战术推进，手递手接球直接攻筐或急停中投。
3. **Paul George（第六人核心替补战术池，3 个，装配入 Bench 槽）**：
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
   - **核心优势面**：Benoit Benjamin/James Harden 错峰带队，保持场上始终有至少一位持球核心。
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
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Jason Preston + James Harden 等 | 季后赛严控 3 后卫同场，双卫吃满 68-74m，替补后卫 <= 24m |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | 外防 < 65 球员 | 季后赛防被针对点名单挑，严格限时 <= 16m |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | 3PT ≥ 80 / 命中率≥37%射手 | 维持季后赛半场阵地绝对进攻空间 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **39 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 14 STS DOWN` | 挡拆战术选项 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 1 | `FIST 5 SHORT 4 CNR` | 挡拆战术选项 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 2 | `FIST 5OUT 4` | 挡拆战术选项 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 3 | `FIST 14 SERIES 6` | 挡拆战术选项 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 4 | `FIST 15` | 挡拆战术选项 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 5 | `FIST 14 POP CNR` | 挡拆外弹三分 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 6 | `FIST 14 HORNS FLAT` | 挡拆外弹三分 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 7 | `FIST 14 SIDE STS` | 挡拆外弹三分 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 8 | `FIST 15 5OUT SPREAD` | 挡拆外弹三分 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 9 | `FIST 15 POP` | 挡拆外弹三分 | Benoit Benjamin/Benoit Benjamin 主力体系联动执行 |
| 10 | `FIST 15 SLIP` | 挡拆战术 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 11 | `CUT 15 SLIP` | 挡拆战术 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 12 | `FIST 15 DOWN SPREAD` | 挡拆战术 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 13 | `FIST 15 GIVE HORNS` | 挡拆战术 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 14 | `QUICK 12 STS` | 三分 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 15 | `QUICK 12 HAMMER` | 三分 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 16 | `QUICK 12 FLARE` | 三分 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 17 | `QUICK 12 ELEVATOR` | 三分 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 18 | `FLOPPY` | 三分 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 19 | `QUICK 14 HAMMER` | 三分 | Benoit Benjamin/James Harden 核心持球与空间终结配合 |
| 20 | `GIVE 23 PISTOL` | 手递手 | James Harden 与外线射手群阵地战术 |
| 21 | `GIVE 42 HORNS FIST` | 手递手 | James Harden 与外线射手群阵地战术 |
| 22 | `GIVE 12 FLIP` | 手递手 | James Harden 与外线射手群阵地战术 |
| 23 | `CUT 15 HORNS ALLEY` | 切入 | James Harden 与外线射手群阵地战术 |
| 24 | `CUT 2 ALLEY` | 切入 | James Harden 与外线射手群阵地战术 |
| 25 | `CUT 15 RETURN ALLEY` | 切入 | James Harden 与外线射手群阵地战术 |
| 26 | `ISO 5OUT 3` | 单打 | James Harden 与外线射手群阵地战术 |
| 27 | `ISO 1 GO SIDE` | 单打 | James Harden 与外线射手群阵地战术 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 11 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 1 POP` | 挡拆外弹三分 | Paul George 领衔替补阵容衔接段战术 |
| 31 | `FIST 14 DOWN` | 挡拆战术 | Paul George 领衔替补阵容衔接段战术 |
| 32 | `QUICK 12 DOWN ELEVATOR` | 三分 | Paul George 领衔替补阵容衔接段战术 |
| 33 | `QUICK 13 FLARE` | 三分 | Paul George 领衔替补阵容衔接段战术 |
| 34 | `QUICK 12 PINDOWN` | 三分 | Paul George 领衔替补阵容衔接段战术 |
| 35 | `GIVE 53 FIST` | 手递手 | Paul George 领衔替补阵容衔接段战术 |
| 36 | `CUT 5 OUT` | 切入 | 【全队通用容灾】五外无球后门空切，核心伤停时保底稳定袭筐 |
| 37 | `21 DELAY GIVE` | 手递手 | 【全队通用容灾】弧顶延迟发牌手递手，避免陷入停球盲目单打 |
| 38 | `FLOPPY` | 三分 | 【全队通用容灾】经典双底线掩护射手兜出，高容错制造空位三分 |
| 39 | `FIST 15` | 挡拆战术选项 | 【全队通用容灾】基础高位 1-5 挡拆多选项，全员可用破僵局 |
| 40 | `QUICK 13 CURL` | 中投 | Paul George 领衔替补阵容衔接段战术 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 FIST END` | 单打 | 决胜时刻假挡拆诱导换防，卡椒单挑对位防守弱点 |
| 51 | `ISO 1 GO END` | 单打 | 终场威少/卡椒高速清空强突一条龙 |
| 52 | `ISO 1 END` | 单打 | 极致五外拉开，莱昂纳德弧顶单打绝杀中投 |
| 53 | `FIST 5 END` | 挡拆战术 | 终场最后一攻经典 1-5 号位高位挡拆决胜 |
| 54 | `PUNCH 32 FIST END` | 后卫背身单打 | 终场卡椒错位背打吸引夹击，分外线绝杀三分 |
| 55 | `HIGH 4 PINCH END` | 高位背身单打 | 巴图姆/莱昂纳德高位轴心发牌破末段夹击 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 14 STS DOWN`（核心快捷战术）
2. `FIST 14 POP CNR`（核心快捷战术）
3. `FIST 15 5OUT SPREAD`（核心快捷战术）
4. `FIST 15 SLIP`（核心快捷战术）
5. `QUICK 12 STS`（核心快捷战术）
6. `QUICK 12 ELEVATOR`（核心快捷战术）
7. `GIVE 23 PISTOL`（核心快捷战术）
8. `ISO 5OUT 3`（核心快捷战术）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；仅针对季后赛 **9 人** 核心轮换配置。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Jason Preston** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **James Harden** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Kawhi Leonard** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Sidney Moss** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Benoit Benjamin** | C | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Paul George** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Russell Westbrook** | PG | `4 (P&R Handler)` | `1 (Isolation)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Wayne Selden Jr.** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Brandon Boston Jr.** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **季后赛核心出场时间锁定**：
   - 第一核心 **Benoit Benjamin** 出场 **37–39 分钟**，第二核心 **James Harden** 出场 **35–37 分钟**；
   - 紧缩至 **9 人轮换**，第 10 人起非垃圾时间不进入常规轮换。
2. **无形资产逆向求解边界**：
   - 季后赛核心首发（Jason Preston, James Harden, Kawhi Leonard, Sidney Moss, Benoit Benjamin）无形资产锁定 `86–98`；
   - 季后赛第 6–9 人锁定 `68–76`；其余边缘替补统一压低至 `25–35`。
