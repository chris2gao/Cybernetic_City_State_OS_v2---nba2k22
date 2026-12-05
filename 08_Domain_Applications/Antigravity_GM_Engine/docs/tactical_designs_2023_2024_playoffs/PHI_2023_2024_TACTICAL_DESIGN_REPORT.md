# 费城 76 人 (PHI) 2023-24 赛季季后赛 16 强攻防战术与上场数据深化报告

> **文档标识 (Document ID)**: `SOP-PLAYOFFS-16-TEAM-TACTICAL-DESIGN-V1 (2026-12 季后赛专项版)`  
> **数据基准**: `2023-2024_M07_PLAYOFFS`（常规赛 82 场完赛暨季后赛开打全量快照）  
> **季后赛席位**: `East #2`（常规赛战绩 **`60-22`**，胜率 `0.732`，场均得分 `109.4` / 失分 `99.1`）  
> **PlaybookID 独占绑定**: `0` (`76ers Playbook`, 严格 1 对 1 独占绑定)  

---

## 1. 球队风格诊断与建队思路

### 1.0 本季实测上场球员数据表现与轮换效率诊断 (Active-Rotation Data Research)
> 依据 `2023-2024_M07_PLAYOFFS` `player_monthly_stats` 全量提取本队实际登场上场球员（共 **15** 人），用于剔除未上场/低效球员、紧缩季后赛 **9 人** 核心轮换：

| 球员 | 位置 | 场次 (GP) | 场均时间 (MPG) | 得分 (PPG) | 篮板 (RPG) | 助攻 (APG) | 投篮 (FG%) | 三分 (3P%) | 季后赛轮换定位 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Joel Embiid** | C | 74 | 35.0 | 25.0 | 11.0 | 4.9 | 50.8% | 36.1% | 首发核心 |
| **Terry Catledge** | PF | 71 | 31.1 | 17.8 | 8.4 | 3.8 | 60.9% | 35.1% | 季后赛轮换 |
| **Tyrese Maxey** | PG | 82 | 29.8 | 15.2 | 1.7 | 5.1 | 45.2% | 37.8% | 首发核心 |
| **Ray Hall** | PF | 80 | 29.3 | 12.8 | 8.3 | 1.0 | 65.9% | 0.0% | 首发核心 |
| **Charles Barkley** | PF | 69 | 28.9 | 10.0 | 11.7 | 6.0 | 47.3% | 25.3% | 季后赛轮换 |
| **Tobias Harris** | PF | 62 | 27.1 | 12.4 | 3.7 | 3.3 | 50.2% | 37.9% | 常规赛边缘 |
| **Buddy Hield** | SG | 42 | 25.7 | 8.5 | 3.0 | 2.0 | 37.3% | 29.3% | 常规赛边缘 |
| **Jaden Springer** | PG | 72 | 20.7 | 7.6 | 0.9 | 3.2 | 38.7% | 30.5% | 季后赛轮换 |
| **De'Anthony Melton** | SG | 42 | 19.6 | 6.0 | 1.3 | 2.6 | 38.7% | 40.9% | 首发核心 |
| **Isaiah Whitehead** | PG | 82 | 16.0 | 4.1 | 1.6 | 3.2 | 36.7% | 33.6% | 季后赛轮换 |
| **Kelly Oubre Jr.** | SF | 44 | 15.5 | 6.2 | 2.2 | 0.4 | 44.9% | 34.8% | 首发核心 |
| **Furkan Korkmaz** | SF | 41 | 12.4 | 4.4 | 0.7 | 1.0 | 33.7% | 27.1% | 常规赛边缘 |
| **Kyle Lowry** | PG | 37 | 10.0 | 3.5 | 0.6 | 2.1 | 41.5% | 38.5% | 常规赛边缘 |
| **Robert Covington** | SF | 22 | 9.3 | 2.2 | 1.5 | 0.5 | 37.5% | 38.1% | 常规赛边缘 |
| **Danuel House** | SF | 1 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0% | 0.0% | 常规赛边缘 |

### 1.1 季后赛紧缩核心轮换盘点（基于 2023-2024_M07_PLAYOFFS 实测数据）
* **第一核心与进攻发动机**：**Joel Embiid**（战力评分 `98`，常规赛 `35.0m / 25.0p`），季后赛第一持球攻坚点。
* **第二核心与二号终结点**：**Tyrese Maxey**（战力评分 `98`，常规赛 `29.8m / 15.2p`），承担次级发起与关键时刻接应。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Tyrese Maxey**
  - 首发 SG: **De'Anthony Melton**
  - 首发 SF: **Kelly Oubre Jr.**
  - 首发 PF: **Ray Hall**
  - 首发 C: **Joel Embiid**
* **季后赛主要替补轮换 (Bench 4，紧缩至 9 人)**：包含 Charles Barkley, Terry Catledge, Jaden Springer, Isaiah Whitehead。

### 1.2 建队思路定调
* **主建队路线**：**【现代持球大核驱动 + 空间阵地流（季后赛紧缩高强度版）】**。
* **教练战术体系建议**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **进攻重点 POE 1–3**：`Pick & Roll Offense (挡拆进攻)` → `Space The Floor (拉开空间投射)` → `Play Through Star (围绕巨头核心发起)`
  - **Freelance 1–4 优先级**：`21 (PACE)` / `5 (FOUR_OUT)` → `16 (WARRIORS)` → `18 (FLOW)` → `24 (SEVEN_SECONDS)`
  - **教练节奏与轮换紧缩**：`RunPlayTendency: 78`、`BenchDepth: 9`（季后赛严控 9 人轮换，缩短替补垃圾时间）。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名有效三分射手（3PT 能力值 ≥ 78）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**14 / 38**。
  - 占比得分：**36.8%**（按原生目录核算）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），排除 80 年代以前过时无三分战术。

1. **Joel Embiid（核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：高位五外展开挡拆，拉空禁区走廊，创造绝佳急停三分或顺下连线机会。
   - `FIST 14 STS DOWN` *(挡拆选项)*：挡拆起手接连环下掩护，迫使对方换防后小打大或直接干拔三分。
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：破包夹短顺下分球，精准找底角大空位射手。
   - `ISO 1 GO SIDE` *(单打)*：季后赛防线收紧时的一对一强拆撕裂。
   - `PUNCH 13 BOX RIP` *(背身/错位)*：牛角背掩护接球背身点名对方防守弱环。
2. **Tyrese Maxey（核心专属战术池，4 个）**：
   - `QUICK 12 STS` *(三分)*：连环无球掩护兜出，高效接球投篮。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子战术，惩罚对手强侧过度协防。
   - `FIST 15 SLIP` *(挡拆)*：假掩护直接滑切顺下，破解季后赛无限换防。
   - `GIVE 23 PISTOL` *(手递手)*：边线手枪战术推进，手递手接球直接攻筐或急停中投。
3. **Charles Barkley（第六人核心替补战术池，3 个，装配入 Bench 槽）**：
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
   - **核心优势面**：Joel Embiid/Tyrese Maxey 错峰带队，保持场上始终有至少一位持球核心。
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
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Tyrese Maxey + De'Anthony Melton 等 | 季后赛严控 3 后卫同场，双卫吃满 68-74m，替补后卫 <= 24m |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | 外防 < 65 球员 | 季后赛防被针对点名单挑，严格限时 <= 16m |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | 3PT ≥ 80 / 命中率≥37%射手 | 维持季后赛半场阵地绝对进攻空间 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `PUNCH 15 SPREAD` | 低位背身单打 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 1 | `PUNCH 15 FLARE` | 低位背身单打 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 2 | `PUNCH 15 RIP SLICE` | 低位背身单打 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 3 | `PUNCH 15 FIST` | 低位背身单打 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 4 | `HIGH 15 SPREAD` | 高位背身单打 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 5 | `HIGH 15 CLEAR` | 高位背身单打 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 6 | `FIST 15 HIGH` | 挡拆战术选项 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 7 | `FIST 15 ELBOW` | 挡拆战术选项 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 8 | `FIST 15 DIVE 4` | 挡拆战术选项 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 9 | `FIST 15 POP` | 挡拆外弹三分 | Joel Embiid/Joel Embiid 主力体系联动执行 |
| 10 | `FIST 15 POP ANGLE` | 挡拆外弹三分 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 11 | `FIST 14 POP CNR` | 挡拆外弹三分 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 12 | `FIST 5 SHORT 4 CNR` | 挡拆战术选项 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 13 | `CUT 15 SLIP` | 挡拆战术 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 14 | `FIST 15 DELAY GIVE` | 挡拆战术 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 15 | `PUNCH 14` | 低位背身单打 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 16 | `PUNCH 24 RIP "1-4"` | 低位背身单打 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 17 | `HIGH 4` | 高位背身单打 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 18 | `FIST 15 5OUT SPREAD` | 挡拆外弹三分 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 19 | `FIST POP 14` | 挡拆外弹三分 | Joel Embiid/Tyrese Maxey 核心持球与空间终结配合 |
| 20 | `FIST 1 POP` | 挡拆外弹三分 | Tyrese Maxey 与外线射手群阵地战术 |
| 21 | `QUICK 12 ELEVATOR` | 三分 | Tyrese Maxey 与外线射手群阵地战术 |
| 22 | `QUICK 13 FLARE` | 三分 | Tyrese Maxey 与外线射手群阵地战术 |
| 23 | `FLOPPY` | 三分 | Tyrese Maxey 与外线射手群阵地战术 |
| 24 | `QUICK 12 HAMMER` | 三分 | Tyrese Maxey 与外线射手群阵地战术 |
| 25 | `QUICK 12 STS` | 三分 | Tyrese Maxey 与外线射手群阵地战术 |
| 26 | `QUICK 14 HAMMER` | 三分 | Tyrese Maxey 与外线射手群阵地战术 |
| 27 | `QUICK 12 FLARE` | 三分 | Tyrese Maxey 与外线射手群阵地战术 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 15` | 挡拆战术选项 | Charles Barkley 领衔替补阵容衔接段战术 |
| 31 | `FIST 12 PISTOL` | 挡拆战术 | Charles Barkley 领衔替补阵容衔接段战术 |
| 32 | `CUT 15 MID ALLEY` | 切入 | Charles Barkley 领衔替补阵容衔接段战术 |
| 33 | `PUNCH 25 QUICK` | 低位背身单打 | Charles Barkley 领衔替补阵容衔接段战术 |
| 34 | `PUNCH 12 SPREAD` | 后卫背身单打 | Charles Barkley 领衔替补阵容衔接段战术 |
| 35 | `QUICK 13 CURL` | 中投 | Charles Barkley 领衔替补阵容衔接段战术 |
| 36 | `CUT 5 OUT` | 切入 | 【全队通用容灾】五外无球后门空切，核心伤停时保底稳定袭筐 |
| 37 | `21 DELAY GIVE` | 手递手 | 【全队通用容灾】弧顶延迟发牌手递手，避免陷入停球盲目单打 |
| 38 | `FLOPPY` | 三分 | 【全队通用容灾】经典双底线掩护射手兜出，高容错制造空位三分 |
| 39 | `FIST 15` | 挡拆战术选项 | 【全队通用容灾】基础高位 1-5 挡拆多选项，全员可用破僵局 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 FIST END` | 单打 | 哈登/恩比德：最后时刻绝杀，假掩护换防点名单打对位弱点 |
| 51 | `ISO 1 GO END` | 单打 | 哈登/马克西：最后几秒清空弧顶无极变向压哨单挑强突 |
| 52 | `FIST 5 END` | 挡拆战术 | 哈登+恩比德：最后时刻最稳胜率 1-5 高位挡拆决胜 |
| 53 | `PUNCH 14 SLIP END` | 低位背身单打 | 恩比德/巴克利：低位接球强攻绝杀或假打滑切 |
| 54 | `HIGH 4 PINCH END` | 高位背身单打 | 巴克利/哈里斯：高位肘区轴心防夹击终极中投出手 |
| 55 | `PUNCH 32 FIST END` | 后卫背身单打 | 哈登/哈里斯：侧翼背身错位吃小个或转挡拆决胜 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `PUNCH 15 SPREAD`（核心快捷战术）
2. `FIST 15 HIGH`（核心快捷战术）
3. `FIST 15 POP`（核心快捷战术）
4. `HIGH 15 SPREAD`（核心快捷战术）
5. `PUNCH 14`（核心快捷战术）
6. `PUNCH 24 SLICE`（核心快捷战术）
7. `FLOPPY`（核心快捷战术）
8. `ISO 1 SPREAD`（核心快捷战术）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；仅针对季后赛 **9 人** 核心轮换配置。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Tyrese Maxey** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **De'Anthony Melton** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Kelly Oubre Jr.** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Ray Hall** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Joel Embiid** | C | `7 (P&R Roll Man)` | `14 (3 PT)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Charles Barkley** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Terry Catledge** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Jaden Springer** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Isaiah Whitehead** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **季后赛核心出场时间锁定**：
   - 第一核心 **Joel Embiid** 出场 **37–39 分钟**，第二核心 **Tyrese Maxey** 出场 **35–37 分钟**；
   - 紧缩至 **9 人轮换**，第 10 人起非垃圾时间不进入常规轮换。
2. **无形资产逆向求解边界**：
   - 季后赛核心首发（Tyrese Maxey, De'Anthony Melton, Kelly Oubre Jr., Ray Hall, Joel Embiid）无形资产锁定 `86–98`；
   - 季后赛第 6–9 人锁定 `68–76`；其余边缘替补统一压低至 `25–35`。
