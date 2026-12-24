# 芝加哥公牛 (CHI) 2027-28 赛季攻防战术体系与手册设计报告

> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `2` (`Bulls Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Michael Jordan**（战力评分 `98`，场上主力核心），具备顶级的战术牵引力与攻坚能力。
* **第二核心与二号终结点**：**Scottie Pippen**（战力评分 `87`），提供稳定的第二进攻发起与核心终结火力。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Bruno Petrovic**
  - 首发 SG: **Michael Jordan**
  - 首发 SF: **Scottie Pippen**
  - 首发 PF: **Horace Grant**
  - 首发 C: **Stacey King**
* **主要轮换席深度 (Key Rotation)**：包含 Josh Giddey, Joshua Primo, Dennis Hopson, Dusty Humphries, Tre Jones 等核心功能球员。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`SINGLE_ALPHA_TRIANGLE`
* **主建队路线**：**【单核甜点区统治 + 三角威胁】以 Michael Jordan 绝对攻坚核心在肘区/腰位/中距离甜点区接球创造影响力，弱侧射手与三角切入惩戒包夹**。
* **教练战术体系建议**：
  - **PreferredSystem / ActiveSystem**：`Triangle`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 6` — **Run Offense Through Scorer (明星带动进攻)** | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`1 (TRI) → 2 (PINCH) → 21 (PACE) → 5 (FOUR_OUT)`
  - **教练节奏与战术倾向**：`RunPlayTendency: 75`（甜蜜点 `[70, 76]`），`Tempo: 52–58`，`BenchDepth: 9 / BenchUtilization: 60`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **1/5** 名有效三分射手（3PT 能力值 ≥ 78）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**9 / 38**。
  - 占比得分：**23.7%**（按原生目录核算）。
* **空间门禁结论**：**【非五外空间体系 (Triangle)，按阵地/防守逻辑配比: PASS】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），排除 80 年代以前过时无三分战术。

1. **Michael Jordan（核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：高位五外展开挡拆，拉空禁区走廊，创造绝佳急停三分或顺下连线机会。
   - `FIST 14 STS DOWN` *(挡拆选项)*：挡拆起手接连环下掩护，迫使对方换防后小打大或直接干拔三分。
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：破包夹短顺下分球，精准找底角大空位射手。
   - `ISO 1 GO SIDE` *(单打)*：转换推进或错位防守时的强行一对一撕裂。
   - `PUNCH 13 BOX RIP` *(背身/错位)*：牛角背掩护接球背身硬吃对方防守弱环。
2. **Scottie Pippen（核心专属战术池，4 个）**：
   - `QUICK 12 STS` *(三分)*：连环无球掩护兜出，专打二号位高效接球投篮。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子战术，强侧突分后定点致命三分。
   - `FIST 15 SLIP` *(挡拆)*：假掩护直接滑切空接顺下，高效破除对手无限换防。
   - `GIVE 23 PISTOL` *(手递手)*：边线手枪战术推进，手递手接球直接攻筐或追身中投。
3. **Josh Giddey（第六人核心替补战术池，3 个，装配入 Bench 槽）**：
   - `FIST 15` *(基础挡拆选项)*：替补席清晰高效的双人挡拆。
   - `QUICK 13 FLARE` *(三分)*：外弹掩护接球跳投三分。
   - `PUNCH 24` *(背身单打)*：腰位错位单挑惩罚替补防守短板。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters)**：
   - **核心优势面**：全场空间拉满、主攻大核与无球射手完美互补，攻防一体化推进。
   - **联动战术**：`FIST 14 STS DOWN`、`FIST 15 5OUT SPREAD`、`QUICK 12 STS`、`GIVE 23 PISTOL`、`CUT 15 HORNS ALLEY`。
2. **阵容 B：衔接段阵 (Staggered Core + Bench)**：
   - **核心优势面**：核心之一带替补，精简战术链路，强化手递手与高位发牌。
   - **联动战术**：`FIST 15`、`GIVE 53 FIST`、`HIGH 15 CLEAR`、`QUICK 13 FLARE`、`PUNCH 24`。
3. **阵容 C：纯替补提速阵 (Bench Unit)**：
   - **核心优势面**：提速推快攻转换，拉开外线空间，乱战中突施冷箭。
   - **联动战术**：`QUICK 12 DOWN ELEVATOR`、`FIST 14 DOWN`、`ISO 1 SPREAD`、`CUT 15 HOOK ALLEY`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup)**：
   - **核心优势面**：抗无限换防、双核单名单挑错位硬解，保护后场篮板。
   - **联动战术**：`ISO 1 FIST END`、`ISO 1 GO END`、`FIST 5 END`、`PUNCH 32 FIST END`、`HIGH 4 PINCH END`、`ISO 1 END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：推荐控制在 **`40–45`**，适度协防同时守住房角射手。
* **`ZoneUsage` 联防使用率**：推荐保持在 **`5–10`**，常规人盯人换防为主，衔接段短暂调用联防保护弱点。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁控卫踩踏，防守漏洞球员严格限时，保障优质射手底线时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Bruno Petrovic + Michael Jordan 等 | 严禁多后卫拥挤踩踏，主控出场 32-34m，分卫 30-32m，替补双卫合计严格 <= 32m |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | 外防 < 65 球员 | 严控出场时间，常规时段多用人盯人，必要时防守对位换防隐藏 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | 3PT ≥ 80 核心射手 | 确保首发顶级射手时间吃满 30m+，维持场上持续进攻空间威胁 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `HIGH 21 UCLA TRI` | 高位背身 (Post High) | Michael Jordan 三角进攻强侧轴心甜点区拿球 |
| 1 | `HIGH 24 BASE TRI` | 单打 (Isolation) | Michael Jordan 三角进攻强侧轴心甜点区拿球 |
| 2 | `HIGH 24 TOP TRI` | 高位背身 (Post High) | Michael Jordan 三角进攻强侧轴心甜点区拿球 |
| 3 | `HIGH 24 WING TRI` | 高位背身 (Post High) | Michael Jordan 三角进攻强侧轴心甜点区拿球 |
| 4 | `HIGH 5 BASE TRI` | 低位背身 (Post Low) | Michael Jordan 三角进攻强侧轴心甜点区拿球 |
| 5 | `PUNCH 3 IVERSON` | 后卫背身 (Guard Post) | Michael Jordan 借掩护上提甜点区急停/背身 |
| 6 | `PUNCH SPURS ZIP 2` | 后卫背身 (Guard Post) | Michael Jordan 借掩护上提甜点区急停/背身 |
| 7 | `QUICK "1-4" CURL` | 中投 (Mid Range) | Michael Jordan 借掩护上提甜点区急停/背身 |
| 8 | `QUICK 13 CURL` | 中投 (Mid Range) | Michael Jordan 借掩护上提甜点区急停/背身 |
| 9 | `QUICK 3 CURL` | 中投 (Mid Range) | Michael Jordan 借掩护上提甜点区急停/背身 |
| 10 | `PUNCH 12 SPREAD` | 后卫背身 (Guard Post) | Michael Jordan 锋卫腰位背身错位单打 |
| 11 | `PUNCH 12 SPREAD FIST` | 后卫背身 (Guard Post) | Michael Jordan 锋卫腰位背身错位单打 |
| 12 | `PUNCH 13 SPREAD` | 后卫背身 (Guard Post) | Michael Jordan 锋卫腰位背身错位单打 |
| 13 | `PUNCH 5OUT HAWK` | 后卫背身 (Guard Post) | Michael Jordan 锋卫腰位背身错位单打 |
| 14 | `PUNCH_ELBOW_PIN` | 低位背身 (Post Low) | Michael Jordan 肘区/罚球线单挑与三威胁 |
| 15 | `QUICK_ELBOW_PIN_35` | 中投 (Mid Range) | Michael Jordan 肘区/罚球线单挑与三威胁 |
| 16 | `ISO 5OUT PINCH` | 单打 (Isolation) | Michael Jordan 肘区/罚球线单挑与三威胁 |
| 17 | `QUICK 5OUT FLOPPY` | 三分 (3PT) | 弱侧射手拉开并惩罚对核心包夹 |
| 18 | `FIST 21 FLARE` | 三分 (3PT) | 弱侧射手拉开并惩罚对核心包夹 |
| 19 | `FLOPPY` | 三分 (3PT) | 弱侧射手拉开并惩罚对核心包夹 |
| 20 | `QUICK 12 FLARE` | 三分 (3PT) | 弱侧射手拉开并惩罚对核心包夹 |
| 21 | `QUICK 12 HAMMER` | 三分 (3PT) | 弱侧射手拉开并惩罚对核心包夹 |
| 22 | `FIST 15 5OUT SPREAD` | 外弹三分 (Pick & Fade 3PT) | 挡拆外弹三分拓宽中距离甜点区 |
| 23 | `FIST 5OUT 11` | 外弹三分 (Pick & Fade 3PT) | 挡拆外弹三分拓宽中距离甜点区 |
| 24 | `FIST 5OUT 5` | 外弹三分 (Pick & Fade 3PT) | 挡拆外弹三分拓宽中距离甜点区 |
| 25 | `CUT 4 RIP` | 切入 (Cutter) | 三角弱侧背掩护空切终结 |
| 26 | `CUT UCLA 31 TRI` | 切入 (Cutter) | 三角弱侧背掩护空切终结 |
| 27 | `PUNCH 15 RIP SLICE` | 低位背身 (Post Low) | 三角弱侧背掩护空切终结 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `GIVE 51 5OUT` | 手递手 (Handoff) | Josh Giddey 替补手递手简单发起 |
| 31 | `GIVE 52 5OUT` | 手递手 (Handoff) | Josh Giddey 替补手递手简单发起 |
| 32 | `GIVE 5OUT` | 手递手 (Handoff) | Josh Giddey 替补手递手简单发起 |
| 33 | `GIVE 5OUT 2` | 手递手 (Handoff) | Josh Giddey 替补手递手简单发起 |
| 34 | `GIVE 5OUT 3` | 手递手 (Handoff) | Josh Giddey 替补手递手简单发起 |
| 35 | `GIVE 5OUT 4` | 手递手 (Handoff) | Josh Giddey 替补手递手简单发起 |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `FIST 5 END` | 末段关键球 (Endgame) | Michael Jordan/Scottie Pippen 决胜时刻专属终结 |
| 51 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | Michael Jordan/Scottie Pippen 决胜时刻专属终结 |
| 52 | `ISO 1 END` | 末段关键球 (Endgame) | Michael Jordan/Scottie Pippen 决胜时刻专属终结 |
| 53 | `ISO 1 FIST END` | 末段关键球 (Endgame) | Michael Jordan/Scottie Pippen 决胜时刻专属终结 |
| 54 | `ISO 1 GO END` | 末段关键球 (Endgame) | Michael Jordan/Scottie Pippen 决胜时刻专属终结 |
| 55 | `PUNCH 14 SLIP END` | 末段关键球 (Endgame) | Michael Jordan/Scottie Pippen 决胜时刻专属终结 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `HIGH 21 UCLA TRI`（高位背身 (Post High)）
2. `HIGH 24 BASE TRI`（单打 (Isolation)）
3. `HIGH 24 TOP TRI`（高位背身 (Post High)）
4. `HIGH 24 WING TRI`（高位背身 (Post High)）
5. `HIGH 5 BASE TRI`（低位背身 (Post Low)）
6. `PUNCH 3 IVERSON`（后卫背身 (Guard Post)）
7. `PUNCH SPURS ZIP 2`（后卫背身 (Guard Post)）
8. `QUICK "1-4" CURL`（中投 (Mid Range)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Bruno Petrovic** | PG | `4 (P&R Handler)` | `1 (Isolation)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（角色球员严格执行战术） |
| **Michael Jordan** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `12`（C1核心自由发挥） |
| **Scottie Pippen** | SF | `1 (Isolation)` | `14 (3 PT)` | `7 (P&R Roll Man)` | `10 (Guard Post)` | `False` | `18`（C2创造核心自由发挥） |
| **Horace Grant** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `82`（角色球员严格执行战术） |
| **Stacey King** | C | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `82`（角色球员严格执行战术） |
| **Josh Giddey** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `18`（持球创造者自由发挥） |
| **Joshua Primo** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `88`（射手严格执行无球战术） |
| **Dennis Hopson** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `88`（射手严格执行无球战术） |
| **Dusty Humphries** | SG | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `88`（射手严格执行无球战术） |
| **Tre Jones** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `18`（持球创造者自由发挥） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Michael Jordan** 出场 **34–35 分钟**，第二核心 **Scottie Pippen** 出场 **32–34 分钟**；
   - 替补深层轮换人数锁定为 9–10 人，避免 12 人大均摊稀释球星统治力。
2. **无形资产逆向求解边界**：
   - 核心首发（Bruno Petrovic, Michael Jordan, Scottie Pippen, Horace Grant, Stacey King）无形资产设定在 `82–96` 之间以确保出场时间；
   - 防守漏洞与边缘替补无形资产坚决压制至 `25–40`，迫使系统 AI 自动压缩其出场分钟数至安全阈值。
