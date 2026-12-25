# 迈阿密热火 (MIA) 2027-2028 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2027-2028 S7 Bespoke)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `8` (`Heat Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为迈阿密热火 (MIA) 2027-2028 赛季第一权威战术信息源，基于全队 16 名球员实测属性、徽章与 99 项倾向及知识库战术/系统卡定制。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**James Harden**（战力评分 `116.19`，绝对持球引擎与挡拆大脑），具备顶级传控视野与后撤步投射能力（`PASS_ACC 90 / PASS_IQ 97 / PASS_VIS 89 / SHOT_IQ 95 / MID 83 / LAY 84 / BC 82 / 3PT 75 / DRAW_FOUL 79`），坐拥 **38 枚徽章**含 **Gold** `Chef / Sniper / StopAndPop / Blinders / CircusThrees / GreenMachine / Hyperdrive / QuickFirstStep / NeedleThreader / BulletPasser / SpecialDelivery / FearlessFinisher / ProTouch / MismatchExpert / GlueHands / Unstrippable` + **Silver** `LimitlessSpotUp / SetShooter`。外防 `PDEF 63 / LAT 68` 需外线大锁与护筐中轴保护。
* **第二核心与双核攻坚引擎**：**Giannis Antetokounmpo**（战力评分 `113.57`，联盟顶级攻防一体冲筐引擎），拥有毁灭级攻筐终结与扫荡护筐能力（`LAY 94 / SDUNK 84 / DDUNK 87 / PDEF 95 / IDEF 93 / LAT 80 / BLK 75 / OREB 81 / DREB 95 / SPD 82 / BC 81`），坐拥全队最高 **52 枚徽章**含 **HOF** `FearlessFinisher / QuickFirstStep / PickDodger / DefensiveLeader / ProTouch / GreenMachine / FastTwitch` + **Gold** `Posterizer / LimitlessTakeoff / SlitheryFinisher / LobCityFinisher / Clamps / Interceptor / Intimidator / Box / BreakStarter / OffBallPest / TirelessDefender / Menace`。三分 `3PT 66` 需以四外空间与无球切入/顺下发挥最大化禁区统治力。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **James Harden**（C1 挡拆指挥官：`PASS_IQ 97 / BC 82 / MID 83 / 3PT 75`）
  - 首发 SG: **Tim Hall**（外线大锁 3D：`PDEF 98 / LAT 94 / STL 89 / SPD 93 / 3PT 77 / MID 84 / LAY 89`，**HOF** `OffBallPest / TirelessDefender` + **Gold** `Clamps / PickPocket / PickDodger / Interceptor / SlitheryFinisher`，专职锁死对方第一外线强点掩护 Harden）
  - 首发 SF: **Alain Perben**（空间型运动侧翼/四号位：`3PT 91 / MID 85 / LAY 96 / SDUNK 99 / DDUNK 86 / BLK 81 / OREB 74 / DREB 85 / SPD 87 / VERT 99 / STR 89`，提供顶级三分火力牵制、空切暴扣与弱侧协防封盖）
  - 首发 PF: **Giannis Antetokounmpo**（C2 双核攻筐怪物与转换推土机：`LAY 94 / DDUNK 87 / PDEF 95 / IDEF 93 / REB 81/95`，高阶无球空切、短顺下及错位面框终结）
  - 首发 C: **Bam Adebayo**（C3 换防中枢与短顺下策应轴：`MID 80 / CLS 80 / LAY 91 / SDUNK 85 / PDEF 85 / IDEF 78 / OREB 91 / DREB 89 / STR 86`，**Gold** `Clamps / RiseUp / PostPlaymaker / Hustler` + **Silver** `BrickWall / LobCityFinisher / BulletPasser`，承担高位手递手、短顺下分球与全位置换防）
* **主要轮换席深度 (Key Rotation)**：
  - **Kevin Edwards**（第六人双能卫/外线炮台：`3PT 85 / BC 88 / PASS_ACC 84 / PDEF 89 / SPD 86`，稳住衔接段持球与接球三分）
  - **Georgi Glouchkov**（替补纯正护筐铁闸与篮板怪兽：`CLS 98 / SDUNK 91 / IDEF 88 / BLK 88 / OREB 99 / DREB 99`，**HOF** `PutbackArtist / Box` + **Gold** `BreakStarter / ReboundChaser / PostLockdown / Worm / GiantSlayer`，保护禁区与二次进攻）
  - **Glen Rice**（替补纯粹射手：`3PT 83 / CLS 85 / MID 76`，`CatchAndShoot(2) / CornerSpecialist(2) / Deadeye(2) / Sniper(2)`，专门惩罚联防与收缩）
  - **Grant Long**（换防型策应锋线：`PASS 85/96/87 / PDEF 82 / IDEF 85 / LAT 83 / STL 82 / BLK 78 / DREB 86`，承担防守连接与高位传导）
  - 其余功能储备：**Sherman Douglas**（`PASS 82/83 / STL 84 / Gold TearDropper` 备选控卫）、**Jay Scrubb**（`3PT 88 / DDUNK 86 / LAT 82` 侧翼射手）、**Christian Wood**（`3PT 82 / SDUNK 86 / DREB 86 / Gold RiseUp` 空间五号位）、**Billy Thompson**（`DDUNK 99 / SDUNK 89 / Gold LobCityFinisher` 终结切入手）、**Rony Seikaly**（`HOOK 86 / IDEF 86 / REB 89/86` 传统低位中锋）、**Devontae Cacok**（`OREB 96 / DREB 95 / BLK 80` 拼抢前场板蓝领）、**Nick Richards**（`SDUNK 88 / DDUNK 82 / BLK 77` 护筐吃饼替补）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`DUAL_ALPHA_SPREAD_PNR_SLASH` | **BPTI / 知识库系统卡底座**：`SPREAD_PICK_AND_ROLL` + `TRANSITION_EARLY_OFFENSE` + `DEFENSE_FIRST_RIM_PROTECTION`（战术卡支撑：`PNR_PRIMARY / SPACING / MOTION_CUT / TRANSITION / SWITCH / HELP_ROTATE / BOARDS_BALANCE`）
* **主建队路线**：**【哈登高位挡拆发牌 + 字母哥冲筐空切统治 + 外线四射空间拉扯】以 James Harden 高位挡拆与穿针传球（Gold `NeedleThreader / BulletPasser`）为阵地发起源，联动 Giannis Antetokounmpo 强力顺下/空切/转换冲击与 Bam Adebayo 短顺下二次策应（Gold `PostPlaymaker`），由 Alain Perben（`3PT 91`）、Kevin Edwards（`3PT 85`）、Glen Rice（`3PT 83`）、Jay Scrubb（`3PT 88`）、Christian Wood（`3PT 82`）、Tim Hall（`3PT 77`）拉开外线炮台惩罚协防；防守端以 Tim Hall（`PDEF 98`）+ Giannis（`PDEF 95 / IDEF 93`）+ Bam（`PDEF 85`）+ Glouchkov（`BLK 88 / REB 99`）构筑顶级换防与护筐篮板屏障**。
* **知识库 10 维连续配额 (`_KB_CANDIDATES_INDEX.json` 28 槽分配)**：`OFFSCREEN_SHOT:8 / PICK_AND_ROLL:6 / PICK_AND_POP:2 / HANDOFF:3 / CUTTING:3 / ISOLATION:2 / SPLIT_CONNECTION:1 / SHORT_ROLL_HUB:1 / HIGH_POST_HUB:1 / POST_ATTACK:1`（注：`FIST 5 SHORT ROLL` 归属 `PICK_AND_ROLL` 兼任 `SHORT_ROLL_HUB`、`ISO 12 SPLIT` 归属 `ISOLATION` 兼任 `SPLIT_CONNECTION`、`QUICK 15 ELBOW` 归属 `OFFSCREEN_SHOT` 兼任 `HIGH_POST_HUB`，总计精准占用 Regular 0–27 共 28 槽）
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻)** | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 74`（甜蜜点 `[70, 76]`），`Tempo: 64–70`，`BenchDepth: 9`，`BenchUtilization: 62`，`ZoneUsage: 8`，`HelpDefense: 46`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **射手矩阵支撑**：全队共有 **7 名** `3PT ≥ 75` 的有效外线投射点（Alain Perben `91`、Jay Scrubb `88`、Kevin Edwards `85`、Glen Rice `83`、Christian Wood `82`、Tim Hall `77`、James Harden `75`），为 Giannis 与 Bam 的顺下/冲筐清空禁区走廊。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12，共 **12** 条：Regular 9 条 + Bench 3 条含 `FLOPPY`) + 挡拆外弹三分 (Cat 4，共 **5** 条：Regular 4 条 + Bench 1 条) 合计：**17 / 38**。
  - 占比得分：**44.7%**（按原生目录核算，满足 `Pace & Space` ≥ 14/38 即 ≥ 36.8% / 35.0% 硬门禁）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于 `_KB_CANDIDATES_INDEX.json` 实机 UI 可装配战术池（`in_ui_playbook_pool == true`），100% 精准匹配 MIA 核心球员属性与徽章特征。

1. **James Harden（C1 核心专属战术池，5 个）**：
   - `FIST 15 POP` *(挡拆外弹三分)*：高位展开挡拆外弹，配合 Alain Perben / Christian Wood 拉开中路突破通道，发挥 Harden 的 Gold `Chef / StopAndPop / NeedleThreader` 双威胁。
   - `FIST 5 SHORT 4 CNR` *(挡拆战术选项)*：针对包夹持球人的短顺下分球路线，由 Bam/Giannis 短停分底角 Tim Hall / Perben。
   - `FIST 5 SHORT ROLL` *(挡拆 / 短顺下枢纽)*：破除上提延误或夹击，让 Bam Adebayo / Giannis 在罚球线接球打 4v3 二次决策。
   - `ISO 1 GO SIDE` *(单打)*：边路清空单打错位点名，激活 Harden `BC 82 + Gold QuickFirstStep / Hyperdrive / MismatchExpert` 制造投篮或造犯规（`DRAW_FOUL 79`）。
   - `ISO 12 SPLIT` *(单打 / Split 掩护连接)*：双核 Split 交错掩护单打，为 Harden 与 Giannis/Perben 创造错位换防惩罚。
2. **Giannis Antetokounmpo（C2 核心专属战术池，4 个）**：
   - `CUT 15 HORNS ALLEY` *(切入)*：牛角位起手由 Harden 喂球空接顺下，最大化 Giannis `LAY 94 / DDUNK 87 + Gold LobCityFinisher / LimitlessTakeoff`。
   - `CUT 5 GIVE ALLEY` *(切入)*：假手递手后门空接空切，直接冲击护筐薄弱侧完成暴扣。
   - `FIST 25 SLIP 5OUT` *(挡拆)*：五外空间假掩护滑切袭筐，利用 `HOF QuickFirstStep / FearlessFinisher / FastTwitch` 一步过掉换防内线。
   - `PUNCH 5OUT 2` *(低位背身)*：五外空间清空强侧低位面框单打，惩罚对方错位小防大。
3. **Bam Adebayo & 替补射手群（C3 / 衔接段专属战术池，4 个）**：
   - `GIVE 52 FIST` *(手递手)*：由 Bam Adebayo（Gold `PostPlaymaker`）执行手递手接二次顺下，串联 Harden / Perben / Rice。
   - `QUICK 5OUT FLOPPY` *(三分)*：五外底线双掩护兜出，最大化 Alain Perben（`3PT 91`）与 Glen Rice（`3PT 83`）接球三分火力。
   - `FIST 21 CHASE` *(挡拆)*：衔接段追身挡拆，由 Kevin Edwards（`BC 88 / 3PT 85`）配合 Georgi Glouchkov（`SDUNK 91 / OREB 99`）快速推反击。
   - `FIST 5 SLIP` *(挡拆外弹三分)*：替补滑切与 Christian Wood（`3PT 82`）挡拆外弹三分联动。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters：James Harden / Tim Hall / Alain Perben / Giannis Antetokounmpo / Bam Adebayo)**：
   - **核心优势面**：Harden 顶级挡拆传控 + Giannis 冲筐空接 + Perben（`3PT 91`）与 Hall（`3PT 77`）外线拉开 + Bam 短顺下策应，防守端四人换防扫荡掩护 Harden。
   - **联动战术**：`FIST 15 POP`、`FIST 5 SHORT ROLL`、`CUT 15 HORNS ALLEY`、`GIVE 52 FIST`、`QUICK 5OUT FLOPPY`。
2. **阵容 B：衔接段阵 (Staggered Core + Bench：James Harden 或 Giannis 带 Kevin Edwards / Glen Rice / Grant Long / Georgi Glouchkov)**：
   - **核心优势面**：Harden 与 Giannis 错峰带队；Harden 带 Glouchkov 打高空接+Rice/Edwards 四外炮台，或 Giannis 带 Edwards/Rice/Wood 打一星四射冲筐流。
   - **联动战术**：`FIST 25 SLIP 5OUT`、`QUICK 12 STS`、`QUICK 15 ELBOW`、`GIVE 5OUT 2`、`CUT 4 RIP`。
3. **阵容 C：纯替补提速阵 (Bench Unit：Kevin Edwards / Glen Rice / Jay Scrubb / Grant Long / Georgi Glouchkov or Christian Wood)**：
   - **核心优势面**：Edwards（`BC 88 / 3PT 85`）发起早期挡拆，Rice（`3PT 83`）与 Scrubb（`3PT 88`）双侧底角与侧翼跑射，Glouchkov（`OREB 99 / BLK 88`）统领前场篮板二次补扣或 Wood（`3PT 82`）外弹。
   - **联动战术**：`FIST 21 CHASE`、`FIST 5 SLIP`、`QUICK FLOPPY DBL`、`QUICK 4 HAMMER`、`GIVE 53 FIST JOKER`、`CUT FLY ALLEY`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup：James Harden / Tim Hall / Alain Perben / Giannis Antetokounmpo / Bam Adebayo)**：
   - **核心优势面**：极致攻防收官，Harden 与 Giannis 高位点名弱环挡拆，Tim Hall 锁死对方持球核心，Bam + Giannis 覆盖全半场护筐与决胜后场篮板。
   - **联动战术**：`FIST 5 END`、`ISO 1 FIST END`、`QUICK 12 END`、`ISO 1 GO END`、`HIGH 4 PINCH END`、`ISO 1 END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`13 (Protect The Paint 护筐保护禁区)` → `16 (Play Conservative 控制犯规动作)` → `19 (Crash Defensive Boards 力保后场篮板)`。
* **防守协同逻辑**：鉴于 **James Harden**（`PDEF 63 / LAT 68`）与替补内线 **Christian Wood**（`PDEF 48 / LAT 48`）单防横移偏慢，由 **Tim Hall**（`PDEF 98 / LAT 94 / STL 89`）与 **Giannis Antetokounmpo**（`PDEF 95 / IDEF 93`）领衔外线锁防与弱侧扫荡，**Bam Adebayo**（`PDEF 85 / REB 91/89`）与 **Georgi Glouchkov**（`IDEF 88 / BLK 88 / REB 99/99`）护筐锁板，并全面压低全队异常高犯规倾向。
* **`HelpDefense` 协防强度**：推荐控制在 **`46`**，保持协防轮转活力同时避免过度收缩放空底角三分。
* **`ZoneUsage` 联防使用率**：推荐保持在 **`8`**，以强换防与单防掩护保护为主，仅在纯替补面对重型单打点时偶发联防。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁后卫无序拥挤踩踏（PG+SG 总分钟严格 `<= 96.0 分钟`），防守漏洞球员严格限时与错位隐藏，保障核心双核、外线大锁与护筐中轴底线时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **核心后场与替补后卫时间分配** | **PG+SG 总计 `<= 96.0 分钟`** | James Harden (`34–35m`) + Tim Hall (`31–33m`) / Kevin Edwards (`18–20m`) / Sherman Douglas (`<= 8m`) | 首发 Harden + Hall 吃满 66m，替补 Edwards 严控 18–20m、Douglas 仅作第 10 人应急（<= 8m），严防多矮后卫同场 |
| **单防/横移漏洞球员保护** | **按对位限时与掩护** | James Harden (`PDEF 63`) / Christian Wood (`PDEF 48`) / Rony Seikaly (`LAT 42`) | Harden 必须与 Tim Hall (`PDEF 98`) + Giannis (`PDEF 95`) + Bam (`PDEF 85`) 绑定；Wood / Seikaly 严格 `<= 12.0m` 避开对手小个点名 |
| **核心进攻引擎与护筐中轴底线保护** | **`>= 30.0 分钟`** | Harden (`34–35m`) / Giannis (`34–35m`) / Tim Hall (`31–33m`) / Bam (`30–32m`) / Perben (`28–30m`) | 保证双核、POA 铁闸与 Bam 护筐换防中轴吃满 30m+，Glouchkov 吃满 18–20m 稳固二阵容禁区与篮板 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐 `_KB_CANDIDATES_INDEX.json` 与实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；收藏槽 8 条。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 15 POP` | 外弹三分 (Pick & Fade 3PT) | James Harden / Alain Perben & Christian Wood：高位挡拆外弹三分拉开禁区走廊 |
| 1 | `FIST 14 HORNS FLAT` | 外弹三分 (Pick & Fade 3PT) | James Harden / Alain Perben：牛角平拉挡拆外弹三分 |
| 2 | `FIST 4 OUT SHORT` | 外弹三分 (Pick & Fade 3PT) | James Harden / Tim Hall：四外短掩护外弹三分 |
| 3 | `FIST 1 POP` | 外弹三分 (Pick & Fade 3PT) | James Harden / Kevin Edwards & Perben：外线双卫挡拆外弹三分 |
| 4 | `FIST 5 SHORT 4 CNR` | 挡拆选项 (P&R Option) | James Harden / Bam Adebayo：短顺下分球底角 Tim Hall / Perben |
| 5 | `FIST 25 SLIP 5OUT` | 挡拆 (Pick & Roll) | James Harden / Giannis Antetokounmpo：五外假掩护滑切袭筐 |
| 6 | `FIST 5 OUT` | 挡拆 (Pick & Roll) | James Harden / Bam Adebayo：五外宽阔走廊高位挡拆 |
| 7 | `FIST 15 CURL` | 挡拆 (Pick & Roll) | James Harden / Glen Rice & Perben：主挡拆联动弱侧射手绕切 |
| 8 | `FIST 5 SHORT ROLL` | 挡拆 (Pick & Roll) | James Harden / Bam Adebayo：破夹击短顺下枢纽 4v3 二次发牌 |
| 9 | `QUICK 5OUT FLOPPY` | 三分 (3PT) | Alain Perben / Glen Rice：五外底线双掩护兜出三分 |
| 10 | `QUICK 12 STS` | 三分 (3PT) | Alain Perben / Tim Hall：连环无球掩护接球三分 |
| 11 | `QUICK 12 HAMMER` | 三分 (3PT) | Tim Hall / Glen Rice：突分弱侧底角锤子三分 |
| 12 | `QUICK 3 RIP 5OUT` | 三分 (3PT) | Alain Perben / Kevin Edwards：背掩护切出五外底角三分 |
| 13 | `QUICK 3 IVERSON HAMMER` | 三分 (3PT) | Alain Perben / Tim Hall：艾弗森横切接弱侧锤子三分 |
| 14 | `QUICK 15 FLARE` | 三分 (3PT) | James Harden / Alain Perben：持球人与空间大个外拆接球三分 |
| 15 | `QUICK 13 HORNS FLARE 2` | 三分 (3PT) | James Harden / Tim Hall：牛角双翼外拆三分 |
| 16 | `QUICK 2 CHEST FLARE` | 三分 (3PT) | Tim Hall / Glen Rice：胸前传球衔接外拆三分 |
| 17 | `QUICK 15 ELBOW` | 三分 (3PT) | Bam Adebayo / James Harden：肘区策应转移弱侧三分 |
| 18 | `GIVE 52 FIST` | 手递手 (Handoff) | Bam Adebayo / James Harden：中锋手递手接二次挡拆 |
| 19 | `GIVE 5OUT 2` | 手递手 (Handoff) | Bam Adebayo / Alain Perben：五外高节奏手递手反跑与投射 |
| 20 | `GIVE HORNS FLIP 1` | 手递手 (Handoff) | James Harden / Giannis Antetokounmpo：牛角快速假交球突破或追身投射 |
| 21 | `CUT 15 HORNS ALLEY` | 切入 (Cutter) | James Harden / Giannis Antetokounmpo：牛角空切喂球空接暴扣 |
| 22 | `CUT 5 GIVE ALLEY` | 切入 (Cutter) | Bam Adebayo / Giannis Antetokounmpo：假手递手后门空接空切 |
| 23 | `CUT 4 RIP` | 切入 (Cutter) | Giannis Antetokounmpo / Alain Perben：底线背掩护空切攻筐 |
| 24 | `ISO 5OUT 2` | 单打 (Isolation) | James Harden / Giannis Antetokounmpo：五外拉空强侧单挑错位 |
| 25 | `ISO 1 GO SIDE` | 单打 (Isolation) | James Harden：边路清空单打变速突破或后撤步 |
| 26 | `ISO 12 SPLIT` | 单打 (Isolation) | James Harden / Giannis Antetokounmpo：双核 Split 交错掩护单打连接 |
| 27 | `PUNCH 5OUT 2` | 低位背身 (Post Low) | Giannis Antetokounmpo / Bam Adebayo：五外错位低位面框单打惩戒 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 21 CHASE` | 挡拆 (Pick & Roll) | Kevin Edwards / Georgi Glouchkov：二阵容追身早期挡拆 |
| 31 | `FIST 5 SLIP` | 外弹三分 (Pick & Fade 3PT) | Kevin Edwards / Christian Wood：替补滑切与空间内线外弹三分 |
| 32 | `QUICK FLOPPY DBL` | 三分 (3PT) | Glen Rice / Jay Scrubb：替补双底线无球三分跑位 |
| 33 | `QUICK 4 HAMMER` | 三分 (3PT) | Glen Rice / Jay Scrubb：衔接段弱侧底角锤子三分 |
| 34 | `GIVE 53 FIST JOKER` | 手递手 (Handoff) | Grant Long / Kevin Edwards：肘区手递手接顺下挡拆 |
| 35 | `CUT FLY ALLEY` | 切入 (Cutter) | Giannis Antetokounmpo / Billy Thompson：替补提速快攻与切入空接 |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `FIST 5 END` | 挡拆 (Pick & Roll) | James Harden / Giannis & Bam 末段压哨挡拆配合，点名对手最弱护筐或外线 |
| 51 | `ISO 1 FIST END` | 单打 (Isolation) | James Harden 借高位假挡拆直接进入关键时刻单挑 |
| 52 | `QUICK 12 END` | 中投 (Mid Range) | James Harden / Alain Perben 末段借掩护绝杀接球跳投 |
| 53 | `ISO 1 GO END` | 单打 (Isolation) | Giannis Antetokounmpo / Harden 五外清空决胜时刻单打突分 |
| 54 | `HIGH 4 PINCH END` | 高位背身 (Post High) | Bam Adebayo / Giannis 肘区高位面框收官硬解 |
| 55 | `ISO 1 END` | 单打 (Isolation) | James Harden 最后一攻极限清空单挑 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 15 POP`（外弹三分 (Pick & Fade 3PT)）
2. `FIST 5 SHORT 4 CNR`（挡拆选项 (P&R Option)）
3. `FIST 25 SLIP 5OUT`（挡拆 (Pick & Roll)）
4. `FIST 5 SHORT ROLL`（挡拆 (Pick & Roll)）
5. `QUICK 5OUT FLOPPY`（三分 (3PT)）
6. `QUICK 12 STS`（三分 (3PT)）
7. `CUT 15 HORNS ALLEY`（切入 (Cutter)）
8. `ISO 5OUT 2`（单打 (Isolation)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 3 PT (三分)`**，全表严格限定在 `0..14` 合法枚举范围，前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **James Harden** | PG | `4 (P&R Handler)` | `1 (Isolation)` | `14 (3 PT)` | `12 (Handoff Rec)` | `True` | `12`（C1 核心自由发挥与挡拆掌控） |
| **Giannis Antetokounmpo** | PF | `11 (Cutter)` | `7 (P&R Roll Man)` | `1 (Isolation)` | `8 (Post Low)` | `True` | `18`（C2 双核冲筐、空切与反击自由攻击） |
| **Tim Hall** | SG | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `88`（3D 外线大锁严格执行战术与空间站位） |
| **Bam Adebayo** | C | `7 (P&R Roll Man)` | `13 (Handoff Pass)` | `9 (Post High)` | `11 (Cutter)` | `False` | `82`（C3 换防中枢严格执行短顺下与手递手策应） |
| **Kevin Edwards** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `84`（第六人替补控卫兼外线炮台高纪律跑位） |
| **Georgi Glouchkov** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `86`（护筐篮板铁闸专职顺下吃饼与二次冲抢） |
| **Grant Long** | PF | `13 (Handoff Pass)` | `11 (Cutter)` | `9 (Post High)` | `0 (None)` | `False` | `86`（防守连接型锋线高纪律传导与弱侧空切） |
| **Alain Perben** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `7 (P&R Roll Man)` | `False` | `84`（首发空间锋线按战术拉开三分与空切暴扣） |
| **Glen Rice** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（纯空间射手严格执行底线与无球掩护三分） |
| **Sherman Douglas** | PG | `4 (P&R Handler)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `True` | `62`（替补控卫适度持球串联与抛投终结） |
| **Jay Scrubb** | SG | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `84`（侧翼射手高纪律定点三分与快攻切入） |
| **Christian Wood** | PF | `14 (3 PT)` | `7 (P&R Roll Man)` | `9 (Post High)` | `8 (Post Low)` | `False` | `84`（替补空间内线严格执行外弹三分与顺下） |
| **Billy Thompson** | SF | `11 (Cutter)` | `7 (P&R Roll Man)` | `0 (None)` | `0 (None)` | `False` | `84`（运动型冲筐手严格执行空切空接终结） |
| **Rony Seikaly** | C | `8 (Post Low)` | `7 (P&R Roll Man)` | `9 (Post High)` | `0 (None)` | `False` | `84`（传统低位中锋高纪律执行低位与顺下） |
| **Devontae Cacok** | PF | `11 (Cutter)` | `7 (P&R Roll Man)` | `0 (None)` | `0 (None)` | `False` | `86`（蓝领前锋严格执行空切与篮板冲抢） |
| **Nick Richards** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `0 (None)` | `0 (None)` | `False` | `86`（吃饼型替补中锋严格执行挡拆顺下） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **James Harden** 出场 **34–35 分钟**，第二核心 **Giannis Antetokounmpo** 出场 **34–35 分钟**，外线铁闸 **Tim Hall** 出场 **31–33 分钟**，全能中枢 **Bam Adebayo** 出场 **30–32 分钟**，空间翼侧 **Alain Perben** 出场 **28–30 分钟**；
   - 替补轮换严格锁定为 **9 人主导**（Kevin Edwards 18–20m / Georgi Glouchkov 18–20m / Glen Rice 16–18m / Grant Long 14–16m 视对位切换，Sherman Douglas / Christian Wood / Jay Scrubb 仅作伤病或特定对位补充，严格 `<= 10–12m`），避免 12–16 人均摊稀释 Harden + Giannis + Bam 的在场统治力，并确保 PG+SG 总分钟严格 `<= 96.0 分钟`。
2. **无形资产与 99 倾向协同边界**：
   - 首发五人（James Harden, Tim Hall, Alain Perben, Giannis Antetokounmpo, Bam Adebayo）及核心替补四人（Kevin Edwards, Georgi Glouchkov, Glen Rice, Grant Long）无形资产维持高优先级区间（`76–96`）；
   - 防守横移短板或深度储备球员（Christian Wood, Rony Seikaly, Jay Scrubb, Sherman Douglas, Billy Thompson, Devontae Cacok, Nick Richards）无形资产压制至 `24–45`，同时通过 99 倾向文件 `MIA_tendencies_99.json` 对全队 16 名球员施以 `94<=50, 97<=50, 95<=35, 98<=35` 犯规安全封顶并彻底修复外线异常背身、内线无效三分及全队 `standing_dunk / driving_dunk / block_shot / spot_up_shot_3pt` 畸变。
