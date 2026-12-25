# 芝加哥公牛 (CHI) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (Season 7 Bespoke Scout 版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `PlaybookID: 2` (`Bulls Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为芝加哥公牛 (CHI) 2027-2028 赛季第一权威战术信息源，直接用于指导实机战术注入与 99 项倾向校准任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与绝对进攻发动机 (C1)**：**Michael Jordan**（战力评分 `125.76`，68 枚徽章含 42 枚 HOF/Gold 徽章），具备 `99 MID / 97 LAY / 92 CLS / 91 DDUNK / 91 PFADE / 92 BC / 90 SWB / 83 3PT / 99 DF` 与全能外线铁闸防守（`95 PDef / 94 LQ / 92 STL`），配备 **HOF `FadeAce / Blinders / Sniper / GreenMachine / HotSpotHunter / ClutchShooter / QuickFirstStep / Acrobat / SlitheryFinisher`**。是全联盟罕见的持球单打、背身后仰、挡拆攻击、无球接投四栖统治级核心。
* **第二核心与控场发动机 (C2 - Creator)**：**Josh Giddey**（战力评分 `115.19`，13 枚徽章），具备 `98 PASS / 96 PVis / 95 PIQ / 95 BC / 92 LAY / 88 3PT / 88 MID / 80 DRB / 73 ORB`，拥有 **HOF `Dimer / NeedleThreader / FloorGeneral`** 与 Gold `TearDropper / ReboundChaser / BailOut / Unpluckable`。天然大体型高视野主控，负责串联 Jordan、Pippen 与外线射手群。
* **第三核心与双能锋线支柱 (C3)**：**Scottie Pippen**（战力评分 `99.53`，15 枚徽章），具备 `99 DDUNK / 95 LAY / 88 PDef / 88 STL / 83 LQ / 83 BC / 83 PFADE / 81 MID / 76 3PT`，配备 **Gold `LobCityFinisher / PickPocket`** 与多层外线防守徽章。须修复其原始采集 `73:touches = 3` 与 `29:driving_dunk = 8` 严重失真，释放其空接终结、转换冲筐与次级发起火力。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Josh Giddey**（`98 PASS / 95 BC / 88 3PT`，HOF 三传控徽章大核发牌手）
  - 首发 SG: **Michael Jordan**（`99 MID / 97 LAY / 91 PFADE / 83 3PT / 95 PDef`，C1 全能得分与单防终结机器）
  - 首发 SF: **Joshua Primo**（`91.71`，`98 3PT / 96 MID / 88 LAY / 80 PDef / 81 LQ`，**HOF `CornerSpecialist` + Gold `SlipperyOffball`** 顶级空间狙击翼）
  - 首发 PF: **Scottie Pippen**（`99 DDUNK / 95 LAY / 88 PDef / 88 STL / 76 3PT`，C3 换防铁闸与空切猛兽）
  - 首发 C: **Horace Grant**（`73.98`，12 枚徽章，`99 SDUNK / 93 IDEF / 84 PDef / 83 ORB / 82 DRB / 87 MID / 85 STR`，`BrickWall / Box / ReboundChaser / PostLockdown` 护筐篮板基石；须修复原始 `touches = 3`）
* **主要轮换席深度 (Key Rotation)**：
  - **Dennis Hopson**（`86.48`，第六人冲击侧翼：`97 LAY / 94 DDUNK / 86 3PT / 88 SPD / 87 LQ / 82 BC`，Gold `SlitheryFinisher`）
  - **Buddy Hield**（`86.29`，无球微波炉射手：`97 IQ / 75 3PT`，14 枚徽章含 **Gold `Blinders / LimitlessSpotUp / ClutchShooter / Sniper`**；须清零错误 `95 standing_dunk / 99 post_up`）
  - **Dusty Humphries**（`83.93`，3&D 极速飞翼：`99 SPD / 99 LQ / 96 MID / 90 LAY / 86 3PT / 82 PDef / 81 STL`）
  - **B.J. Armstrong**（`81.04`，外线神射后卫：`90 3PT / 85 SWB / 79 PASS`，9 枚投射徽章；须修复原始 `0 shot_tendency / 2 touches` 零出手故障）
  - **Bruno Petrovic**（`80.80`，替补传控引擎：`99 PASS / 99 SPD / 88 MID / 85 LQ / 75 3PT / 75 STL`）
  - **Marvin Bagley III**（`71.87`，空间机动四/五号位：`80 3PT / 80 SDUNK / 82 DDUNK / 85 DRB / 78 ORB / 86 STR`，10 枚徽章）
  - **Tre Jones**（`78.97`，稳健替补双能控卫：`85 BC / 85 PDef / 84 LQ / 83 PASS / 79 3PT`）
  - 其余板凳与深度储备：**Norman Powell**（`75.59`，9 枚徽章）、**Leonard Quinn**（`71.21`，`99 SPD / 86 PASS`）、**Casey Waters**（`67.27`，`99 SDUNK / 96 CLS / 86 DDUNK`）、**Wade Randolph**（`65.85`）、**Stacey King**（`62.19`，`79 BLK / 80 ORB`）、**Will Perdue**（`43.14`，`87 ORB`）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PERIMETER_CENTRIC_TRIANGLE_SCORER_ENGINE` | **KB 系统机制底座**：`ISOLATION_MIDRANGE_CREATION` + `TRIANGLE_INSIDE_OUT` + `SPREAD_PICK_AND_ROLL` + `MOTION_READ_REACT`（对应战术卡 `SPACING`、`PNR_PRIMARY`、`MOTION_CUT`、`POST_HUB`、`DROP_CONCEPT`、`HELP_ROTATE`）
* **主建队路线**：**【外围核心牵制 + 三角与现代空间融合】由 `POE_Offense = 6` 将全部球权重力锚定于 `Michael Jordan`（99 MID / 91 PFADE / 97 LAY / 83 3PT）的高效单打、肘区策应、卫士低位背身与挡拆；通过 `Josh Giddey`（98 PASS）与 `Perimeter Centric` 体系将 `Joshua Primo (98 3PT)`、`B.J. Armstrong (90 3PT)`、`Dennis Hopson (86 3PT)`、`Dusty Humphries (86 3PT)` 与 `Buddy Hield` 铺满强弱侧三分线外，结合 `Scottie Pippen`（99 DDUNK）与 `Horace Grant`（99 SDUNK / 93 IDEF）的空切吃饼与掩护护筐形成攻守闭环。**
* **战术手册 38 槽空间与结构配比**：`Cat 12 (三分): 12 / Cat 4 (外弹三分): 4 / Cat 2 (挡拆顺下): 5 / Cat 5 (挡拆选项): 3 / Cat 1 (单打): 3 / Cat 8 (后卫背身): 1 / Cat 7 (高位策应): 1 / Cat 6 (低位背身): 1 / Cat 9 (空切/空接): 4 / Cat 10 (手递手): 4`。
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Perimeter Centric`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 6` — **Run Offense Through Scorer (围绕核心得分手展开进攻)** | `POE_Offense_2 = 8 (NEUTRAL_OFFENSE_TEMPO)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 27 (TRIANGLE) → 5 (FOUR_OUT) → 29 (BULLS_88)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 73`（甜蜜点 `[70, 76]`），`Tempo: 64–72`，`BenchDepth: 9 / BenchUtilization: 64`，`ZoneUsage: 8 / HelpDefense: 46`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发外线拥有 **4 名具备外线牵制力** 球员（`Joshua Primo 98`、`Josh Giddey 88`、`Michael Jordan 83`、`Scottie Pippen 76`），环绕 `Horace Grant` 单内线护筐与顺下；替补席更有 `B.J. Armstrong 90`、`Dennis Hopson 86`、`Dusty Humphries 86`、`Marvin Bagley III 80`、`Tre Jones 79` 与 14 徽章射手 `Buddy Hield`。
* **战术配比空间指数**：
  - 战术手册中三分战术 (`Cat 12` = 12 条，含 Slot 38 `FLOPPY`) + 挡拆外弹三分 (`Cat 4` = 4 条) 精确数量：**16 / 38**。
  - 占比得分：**42.1%**（高于 `Perimeter Centric` 所需的 `14 / 38 = 36.8%` 空间下限，同时保留 22 槽供 Jordan 三角单打/后卫背身、Giddey 挡拆与 Pippen/Grant 空切顺下使用）。
* **空间门禁结论**：**有效三分空间指数门禁: PASS**（`Perimeter Centric` 空间体系强合规）。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 原生词条。

1. **Michael Jordan（C1 第一核心专属战术池，5 个）**：
   - `ISO 2 BASE TRI` *(单打)*：经典三角底线侧翼单打，释放 Jordan `99 MID / 91 PFADE / 97 LAY` 的终极一对一统治力。
   - `ISO 5OUT PINCH` *(单打)*：五外肘区单打，清空禁区为 Jordan 提供直接突破与急停空间。
   - `PUNCH 2 RIP BASE TRI` *(后卫背身单打)*：专为 **HOF `FadeAce` + `91 PFADE`** 定制的三角后卫背身单打与底线反掩护。
   - `FIST 25 BASE TRI` *(挡拆战术选项)*：三角站位 2-5 挡拆选项，兼顾强侧单挑与弱侧底角埋伏。
   - `QUICK 2 BASE TRI` *(三分)*：利用无球掩护兜出底线三分/中远投，配合 `83 3PT + Gold CatchAndShoot + HOF Sniper`。
2. **Josh Giddey（C2 控场大核专属战术池，4 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：五外拉开后由 `98 PASS / 95 BC` 的 Giddey 发起高位挡拆阅读协防。
   - `FIST 15 SPAIN LOOP` *(挡拆战术)*：西班牙连环挡拆，同时牵动掩护人顺下与 Primo/Jordan 的无球外弹三分。
   - `FIST 12 PISTOL` *(挡拆战术)*：1-2 手枪连线挡拆，Giddey 与 Jordan 双核边线高速互喂。
   - `HIGH 21 UCLA TRI` *(高位背身单打)*：肘区三角高位策应，最大化 Giddey 的 **HOF `Dimer / NeedleThreader`** 传球视野。
3. **Scottie Pippen / Joshua Primo / Horace Grant（C3 与空间终点战术池，4 个）**：
   - `CUT 15 HORNS ALLEY` *(切入)*：牛角高抛空接战术，精准激活 `Pippen (99 DDUNK, Gold LobCityFinisher)` 与 `Grant (99 SDUNK)`。
   - `CUT UCLA 31 TRI` *(切入)*：三角经典 UCLA 切入，为 Pippen 与 Jordan 制造直插篮下终结路线。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子掩护，专为 `Joshua Primo (98 3PT, HOF CornerSpecialist)` 输送空位底角炮弹。
   - `QUICK 12 ELEVATOR` *(三分)*：双内线关门电梯门三分，服务 Primo、Hield 与 B.J. Armstrong。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发双核三角空间阵 (Starters)**：`Josh Giddey + Michael Jordan + Joshua Primo + Scottie Pippen + Horace Grant`
   - **核心优势面**：Jordan + Pippen + Grant 构成顶级外线压迫与护筐铁三角，Giddey 掌控全局传导，Primo 站定底角/侧翼拉开 `98 3PT` 空间重力。
   - **联动战术**：`ISO 2 BASE TRI`、`FIST 15 5OUT SPREAD`、`PUNCH 2 RIP BASE TRI`、`CUT 15 HORNS ALLEY`、`QUICK 12 HAMMER`。
2. **阵容 B：五外极致拉空间衔接阵 (Staggered 5-Out Pace)**：`Josh Giddey + Michael Jordan + Dennis Hopson + Buddy Hield + Marvin Bagley III`
   - **核心优势面**：五人全部具备 `75–88+` 三分射程，Jordan 获得彻底清空的五外突分与单打走廊，Bagley III (`80 3PT`) 外弹迫使对方中锋离筐。
   - **联动战术**：`ISO 5OUT PINCH`、`FIST 25 GHOST`、`FIST 14 POP CNR`、`QUICK 5OUT FLOPPY`、`FIST 25 5OUT`。
3. **阵容 C：纯替补速度反击与投射阵 (Bench Unit)**：`Bruno Petrovic + B.J. Armstrong + Dusty Humphries + Dennis Hopson + Marvin Bagley III`（`Tre Jones / Casey Waters / Norman Powell` 灵活接入）
   - **核心优势面**：Petrovic (`99 PASS / 99 SPD`) 与 Humphries (`99 SPD / 99 LQ`) 推动高速转换，外线 Armstrong (`90 3PT`) + Hopson (`86 3PT`) + Bagley (`80 3PT`) 维持空间火力，Waters/Bagley 护盘。
   - **联动战术**：`QUICK 12 DOWN ELEVATOR`、`ISO 1 GO SIDE`、`FIST 4 OUT STS`、`FIST 14 SWING`、`GIVE 5OUT 2`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup)**：`Josh Giddey + Michael Jordan + Joshua Primo + Scottie Pippen + Horace Grant`（极小阵容可换下 Grant 上 `Dennis Hopson / Dusty Humphries` 或用 `Marvin Bagley III` 补空间五号位）
   - **核心优势面**：集齐 Jordan 终极硬解（HOF `ClutchShooter`）、Giddey 发牌、Primo 绝杀定点与 Pippen/Grant 关键篮板防线。
   - **联动战术**：`FIST 5 END`、`ISO 1 FIST END`、`ISO 1 END`、`QUICK 12 END`、`HIGH 4 PINCH END`、`QUICK LAST SECOND "3"`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`13 (Protect The Paint)` → `15 (Limit Perimeter Shots)` → `21 (Run In Transition)`。
* **`HelpDefense` 协防强度**：推荐控制在 **`46`**（区间 `42–48`），以 Jordan (`95 PDef`)、Pippen (`88 PDef`) 与 Grant (`93 IDEF`) 为首的单防资源足以支撑低过度协防，减少底角漏人。
* **`ZoneUsage` 联防使用率**：推荐保持在 **`8`**（区间 `5–10`），以高质量人盯人换防为主，仅在 `B.J. Armstrong (49 PDef)`、`Bruno Petrovic (49 PDef)` 或 `Buddy Hield (55 LQ)` 衔接段短暂切换联防掩护横移短板。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严控后卫线出场时间不踩踏，隐藏低单防替补的防守漏洞，保证核心攻防三叉戟与首席射手时间底线。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Josh Giddey + Michael Jordan + B.J. Armstrong / Bruno Petrovic | 首发 Giddey 32m、Jordan 35m（可错峰打 SG/SF），替补持球点 Petrovic/Tre Jones 错峰控制在 14–18m，避免矮后卫过度同场 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | B.J. Armstrong (`49 PDef`) / Bruno Petrovic (`49 PDef`) / Buddy Hield (`55 LQ / 67 PDef`) | Armstrong 与 Petrovic 严格限定 `14–17 分钟`，上场必绑定 `Dusty Humphries (82 PDef / 99 LQ)` 或 `Scottie Pippen / Horace Grant` 在场擦屁股 |
| **核心外线与三核底线保护** | **`>= 30.0 分钟`** | Michael Jordan (`35m`) / Josh Giddey (`32m`) / Scottie Pippen (`32m`) / Joshua Primo (`30m`) | 确保三大核心与首席无球射手 Primo (`98 3PT`) 吃足关键时间，Horace Grant (`28–30m`) 稳固内线防线 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐 `_KB_CANDIDATES_INDEX.json`（其中 Slots 36–39 为系统指定通用容灾四件套）。  
> **容量结构**：常规主力槽（0–27）28 条 + 替补槽（30–39）10 条 = **38 条 UI 可见主战术**（无重复）；末段槽 6 条；收藏槽 8 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 15 5OUT SPREAD` | 外弹三分 (Pick & Fade 3PT) | 五外挡拆外弹 [pos:1/2/3/4/5] Giddey / Jordan 发起五外突分与外弹 |
| 1 | `FIST 25 GHOST` | 外弹三分 (Pick & Fade 3PT) | 幽灵掩护外弹三分 [pos:1/2/3/4/5] Jordan / Primo 假掩护惩罚换防 |
| 2 | `FIST 14 POP CNR` | 外弹三分 (Pick & Fade 3PT) | 挡拆外弹接底角 [pos:1/2/3/4/5] 联动 Bagley III 外弹与 Primo 底角 |
| 3 | `QUICK 12 STS` | 三分 (3PT) | 连续双掩护三分 [pos:1/2/3/4/5] Jordan / Primo 借连续掩护接球即射 |
| 4 | `QUICK 12 ELEVATOR` | 三分 (3PT) | 电梯门双人关门三分 [pos:1/2/3/4/5] 为 Primo (98 3PT) / Hield 制造绝对空位 |
| 5 | `QUICK 12 HAMMER` | 三分 (3PT) | 弱侧底角锤子三分 [pos:1/2/3/4/5] 激活 Primo HOF CornerSpecialist |
| 6 | `QUICK 12 PINDOWN` | 三分 (3PT) | 下掩护三分 [pos:1/2/3/4/5] Jordan / Primo 绕下掩护外线接投 |
| 7 | `QUICK 13 FLARE` | 三分 (3PT) | 侧翼外弹三分 [pos:1/2/3/4/5] Primo / Hopson 侧翼接 Giddey 突分外弹 |
| 8 | `QUICK 13 PINDOWN` | 三分 (3PT) | 三号位下掩护三分 [pos:1/2/3/4/5] 专打 Primo / Pippen / Hopson |
| 9 | `QUICK 5OUT FLOPPY` | 三分 (3PT) | 五外双底线三分 [pos:1/2/3/4/5] 全队拉开为外线射手提供双侧兜出 |
| 10 | `QUICK 2 BASE TRI` | 三分 (3PT) | 三角底线三分 [pos:1/2/3/4/5] Jordan / Primo 三角体系底线兜出射门 |
| 11 | `QUICK 15 FLARE` | 三分 (3PT) | 1-5 联动外弹三分 [pos:1/2/3/4/5] 配合高位掩护释放弧顶外线 |
| 12 | `QUICK 21 FLARE` | 三分 (3PT) | 后卫交叉外弹三分 [pos:1/2/3/4/5] Giddey 与 Jordan 交叉掩护惩罚协防 |
| 13 | `FIST 15 SPAIN LOOP` | 挡拆 (Pick & Roll) | 西班牙连环挡拆 [pos:1/2/4/5] Giddey/Jordan 持球 + Primo 背掩护内线顺下 |
| 14 | `FIST 15 SLIP` | 挡拆 (Pick & Roll) | 假掩护滑切顺下 [pos:1/2/3/4/5] Grant / Bagley / Pippen 提前滑切砸筐 |
| 15 | `FIST 25 5OUT` | 挡拆 (Pick & Roll) | 五外二五号位挡拆 [pos:1/2/4/5] Jordan 持球冲击拉空禁区 |
| 16 | `FIST 12 PISTOL` | 挡拆 (Pick & Roll) | 1-2 手枪挡拆 [pos:1/2/3/4/5] Giddey 与 Jordan 早攻边路连环挡拆 |
| 17 | `FIST 25 BASE TRI` | 挡拆选项 (P&R Option) | 三角底线挡拆选项 [pos:1/2/3/4/5] 保留三角强侧单打与顺下阅读 |
| 18 | `FIST 15 SIDE` | 挡拆选项 (P&R Option) | 边线挡拆选项 [pos:1/2/3/4/5] 边路拉开发起，弱侧射手群严阵以待 |
| 19 | `ISO 5OUT PINCH` | 单打 (Isolation) | 五外肘区单打 [pos:1/2/3/4] Michael Jordan 个人顶级节奏强解 |
| 20 | `ISO 2 BASE TRI` | 单打 (Isolation) | 三角底线侧翼单打 [pos:1/2/3/4/5] Jordan 签名级三角侧翼单打走廊 |
| 21 | `PUNCH 2 RIP BASE TRI` | 后卫背身单打 (Guard Post Up) | 三角后卫背身单打 [pos:1/2/3/4/5] 激活 Jordan 91 PFADE + HOF FadeAce |
| 22 | `HIGH 21 UCLA TRI` | 高位背身单打 (Post High) | 三角高位肘区策应 [pos:1/2/3/4/5] Giddey / Pippen / Grant 高位串联全队 |
| 23 | `CUT 15 HORNS ALLEY` | 切入 (Cutter) | 牛角空接空切 [pos:1/2/4/5] Giddey 喂球 Pippen (99 DDunk) / Grant (99 SDunk) |
| 24 | `CUT UCLA 31 TRI` | 切入 (Cutter) | 三角 UCLA 空切 [pos:1/2/3/5] Pippen / Jordan 借高位背掩护直插篮下 |
| 25 | `CUT 5 ALLEY` | 切入 (Cutter) | 中锋底线空切扣篮 [pos:1/2/4/5] Grant / Bagley 趁防守外扩直接吃饼 |
| 26 | `GIVE 23 PISTOL` | 手递手 (Handoff) | 边线手枪手递手 [pos:1/2/3/4/5] Jordan 与 Pippen / Primo 快速手递手连线 |
| 27 | `GIVE 42 TRI` | 手递手 (Handoff) | 三角锋卫手递手 [pos:1/2/3/4/5] Pippen / Grant 肘区手递手衔接 Jordan 攻击 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `QUICK 12 DOWN ELEVATOR` | 三分 (3PT) | 替补双射手电梯门三分，服务 B.J. Armstrong / Buddy Hield / Primo |
| 31 | `ISO 1 GO SIDE` | 单打 (Isolation) | 衔接段边路快攻单打，供 Hopson / Humphries / Petrovic 撕开防线 |
| 32 | `FIST 4 OUT STS` | 外弹三分 (Pick & Fade 3PT) | 衔接段四外挡拆外弹，精准联动 Marvin Bagley III (80 3PT) 外弹 |
| 33 | `FIST 14 SWING` | 挡拆 (Pick & Roll) | 替补强弱侧转移挡拆，Petrovic / Tre Jones 配合 Bagley / Waters |
| 34 | `GIVE 5OUT 2` | 手递手 (Handoff) | 五外手递手连线，释放 Humphries (99 SPD) 与 Hield 接球投射 |
| 35 | `PUNCH 5 BASE TRI` | 低位背身单打 (Post Low) | 替补内线三角低位，利用 Horace Grant / Casey Waters / Bagley 惩罚小个 |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `FIST 5 END` | 末段关键球 (Endgame) | 关键时刻 Jordan / Giddey 与 Grant / Bagley 挡拆终结 |
| 51 | `ISO 1 FIST END` | 末段关键球 (Endgame) | 末段假挡拆转 Michael Jordan 个人硬解 |
| 52 | `ISO 1 END` | 末段关键球 (Endgame) | 决胜球清开一侧交由 Jordan (HOF ClutchShooter) 绝杀中投或造犯规 |
| 53 | `QUICK 12 END` | 末段关键球 (Endgame) | 无球掩护后由 Joshua Primo / Jordan 完成接球跳投 |
| 54 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | 高位肘区策应分球，防对手最后时刻夹击封死 Jordan |
| 55 | `QUICK LAST SECOND "3"` | 最后时刻绝杀 (Last Second 3PT) | 读秒绝杀追分专用三分，98 3PT Joshua Primo / 90 Armstrong / Jordan 终结 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `ISO 2 BASE TRI`（单打 (Isolation)）
2. `PUNCH 2 RIP BASE TRI`（后卫背身单打 (Guard Post Up)）
3. `FIST 15 5OUT SPREAD`（外弹三分 (Pick & Fade 3PT)）
4. `FIST 15 SPAIN LOOP`（挡拆 (Pick & Roll)）
5. `QUICK 12 HAMMER`（三分 (3PT)）
6. `QUICK 12 ELEVATOR`（三分 (3PT)）
7. `CUT 15 HORNS ALLEY`（切入 (Cutter)）
8. `HIGH 21 UCLA TRI`（高位背身单打 (Post High)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 合法有效枚举 `0..14`（**`14 = 三分 (3 PT)`，彻底杜绝无效的 `15`**）；前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Josh Giddey** | PG | `4 (P&R Handler)` | `5 (P&R Point)` | `14 (3 PT)` | `12 (Handoff Rec)` | `True` | `18`（C2大核控卫高自由度发牌与挡拆决策） |
| **Michael Jordan** | SG | `1 (Isolation)` | `4 (P&R Handler)` | `10 (Guard Post Up)` | `14 (3 PT)` | `True` | `14`（C1绝对核心最低纪律允许全权自主硬解） |
| **Joshua Primo** | SF | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（无球神射高纪律严格兜出接投） |
| **Scottie Pippen** | PF | `11 (Cutter)` | `12 (Handoff Rec)` | `4 (P&R Handler)` | `14 (3 PT)` | `True` | `62`（C3全能锋线兼顾战术空切与自主推反击） |
| **Horace Grant** | C | `7 (P&R Roll Man)` | `8 (Post Up Low)` | `11 (Cutter)` | `13 (Handoff Passer)` | `False` | `84`（内线铁闸严格执行挡拆顺下与低位护筐） |
| **Dennis Hopson** | SG | `11 (Cutter)` | `14 (3 PT)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `True` | `74`（第六人侧翼兼顾无球切入与转换攻坚） |
| **Buddy Hield** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `88`（纯无球射手严格执行电梯门与绕掩护投射） |
| **Dusty Humphries** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `84`（3&D飞翼严格执行落位三分与反击快下） |
| **B.J. Armstrong** | PG | `14 (3 PT)` | `12 (Handoff Rec)` | `4 (P&R Handler)` | `5 (P&R Point)` | `False` | `88`（替补狙击控卫高纪律跑动接投） |
| **Bruno Petrovic** | PG | `4 (P&R Handler)` | `5 (P&R Point)` | `12 (Handoff Rec)` | `14 (3 PT)` | `True` | `85`（99传球替补控卫严格按战术组织传导） |
| **Marvin Bagley III** | PF | `7 (P&R Roll Man)` | `14 (3 PT)` | `8 (Post Up Low)` | `11 (Cutter)` | `False` | `82`（空间长人兼顾顺下吃饼与外弹三分） |
| **Tre Jones** | PG | `4 (P&R Handler)` | `5 (P&R Point)` | `14 (3 PT)` | `12 (Handoff Rec)` | `True` | `86`（防守型替补控卫稳健调度） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Michael Jordan** 出场 **34–35 分钟**，第二核心 **Josh Giddey** 出场 **31–33 分钟**，第三核心 **Scottie Pippen** 出场 **31–33 分钟**，首席射手 **Joshua Primo** 出场 **29–31 分钟**，主力中锋 **Horace Grant** 出场 **28–30 分钟**；
   - 替补席将时间集中给 **Dennis Hopson (22–24m)**、**Marvin Bagley III (18–20m)**、**Buddy Hield (16–18m)**、**Dusty Humphries (16–18m)** 与 **B.J. Armstrong / Bruno Petrovic (14–16m)**，锁定 9–10 人核心轮换。
2. **无形资产逆向求解边界**：
   - 核心主力（Michael Jordan, Josh Giddey, Scottie Pippen, Joshua Primo, Horace Grant）与首要轮换（Dennis Hopson, Buddy Hield, Dusty Humphries, Marvin Bagley III）无形资产设定在 `80–96` 之间以锁死轮换优先级；
   - 边缘阵容（Norman Powell, Leonard Quinn, Casey Waters, Wade Randolph, Stacey King, Will Perdue）无形资产压制至 `25–42`，防止 AI 轮换侵占核心时间，确保 **99 项倾向校准**（尤其是修复 Pippen/Grant/Armstrong 零触球或零出手、Jordan 假背身勾手与低扣篮、全队高犯规炸弹以及 Perdue `99 roll_vs_pop` 外弹异常）最大化兑现战力。
