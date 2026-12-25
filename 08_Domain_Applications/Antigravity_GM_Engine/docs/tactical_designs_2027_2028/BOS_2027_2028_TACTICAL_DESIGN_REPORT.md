# 波士顿凯尔特人 (BOS) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `4` (`Celtics Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Jayson Tatum**（影响力评分 `119.16`，`3PT 94 / 中投 89 / 突破上篮 89 / 近投 85 / 背身后仰 83 / 控球 83 / 外防 88 / 后板 79 / 体能 93`，持有 HOF `职业手感`、`绿色机器` 及 Gold `接球投篮`、`定点射手`、`死亡之眼`、`热区猎手`、`高产射手`、`永动机` 等 45 枚徽章），具备联盟顶级的五外投射牵制、强弱侧错位单打与持球三分硬解能力。
* **第二核心与二号终结点**：**Paul George**（影响力评分 `113.70`，`3PT 85 / 中投 85 / 突破上篮 82 / 突破扣篮 72 / 外防 92 / 投篮智商 84`，持有 12 枚 Gold 徽章含 `死亡缠绕`、`挤过掩护`、`胶水手`、`神射手/盲区投射`、`马戏团三分`、`无限射程`、`节奏射手`、`急停大师`、`绿色机器`、`脚踝护具`），兼具联盟顶级外线领防与无死角投射/副攻创造能力。
* **第三核心与防守大闸**：**Derrick White**（影响力评分 `94.93`，`3PT 85 / 中投 80 / 近投 87 / 突破上篮 81 / 控球 89 / 传球精准度 85 / 持球速度 86 / 外防 90 / 横移 79 / 抢断 75 / 盖帽 72 / 投篮智商 90`），具备极高战术智商、双能卫挡拆组织以及后场扫荡盖帽能力。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Derrick White**
  - 首发 SG: **Paul George**
  - 首发 SF: **Jayson Tatum**
  - 首发 PF: **Ed Pinckney**（`3PT 78 / 中投 90 / 近投 87 / 突破上篮 90 / 前板 86 / 后板 76 / 力量 88 / 内防 79`，Gold `篮板追逐者`、`拼抢大师` + Silver `铜墙铁壁`、`卡位大师`、`低位防守大师`，兼具四号位外弹投射与前场篮板拼抢）
  - 首发 C: **Keith Lee**（`近投 98 / 原地扣篮 92 / 突破上篮 86 / 勾手 70 / 内防 88 / 盖帽 93 / 前板 99 / 后板 99 / 力量 88`，HOF `补篮之王`、`卡位大师`、`虫子` + Gold `空接终结者`、`长传发球`、`篮板追逐者`、`低位防守大师`，绝对护框与双 99 篮板禁区巨兽）
* **主要轮换席深度 (Key Rotation)**：包含 **Dillon Brooks**（`89.50`, `3PT 80 / 中投 90 / 外防 81 / 横移 81 / 抢断 74`，第六人强硬外线大闸）、**Reggie Lewis**（`86.60`, `3PT 89 / 中投 85 / 突破上篮 89 / 突破扣篮 85 / 外防 81 / 速度 85 / 体能 98`，锋卫摇摆爆破手与快攻利刃）、**Payton Pritchard**（`86.04`, `3PT 87 / 中投 88 / 控球 90 / 传球精准度 83 / 速度 85`，Silver `子弹传球` + `无球跑位`、`无限射程`，替补射控发动机）、**Jamie Conley**（`76.92`, `盖帽 99 / 弹跳 99 / 速度 96 / 体能 99 / 突破扣篮 92 / 原地扣篮 81 / 前板 86`，HOF `追帽大师`、`弹簧人` + Gold `铜墙铁壁`、`护框精英`，替补垂直空间空接怪兽），以及 **Brian Shaw**（`82.73`, `传球 94/95/79`, Gold `十美分` 替补纯组织者）、**Xavier Tillman**（`73.43`, `3PT 75 / 中投 85 / 突破上篮 93` 空间内线）、**Dino Radja**（`70.20`, `3PT 77 / 勾手 80` 替补策应内线）与 **Terence Stansbury** / **Mitchell Robinson**（深度机动储备）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PACE_SPACE_DUAL_WING_SHOOTING_RIM_PROTECTION` | **BPTI 机制底座**：`R2-P-MOTION_WING_SPACE_PNR`（`MOTION_READ_REACT` + `SPREAD_PICK_AND_ROLL` + `DEFENSE_FIRST_RIM_PROTECTION` + `TRANSITION_EARLY_OFFENSE`）
* **主建队路线**：**【双锋空间引擎 + 外线大锁群 + 吃饼护框双塔】以 Jayson Tatum（`94 3PT`）与 Paul George（`85 3PT`）双超巨锋卫为核心投射与终结发动机，Derrick White（`89 控球 / 85 传球`）担任梳理轴心，依托 Ed Pinckney（`78 3PT / 90 中投`）的挡拆外弹与 Keith Lee（`92 原地扣篮 / 99 双板 / 93 盖帽`）的垂直顺下与前场篮板轰炸，构建攻防一体四外一内/五外空间体系；防守端以 White (`90`) + George (`92`) + Tatum (`88`) 构筑外线锁链，Lee (`93 盖帽`) 与 Conley (`99 盖帽`) 轮番护框**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`PICK_AND_ROLL:9 / OFFSCREEN_SHOT:7 / PICK_AND_POP:4 / HANDOFF:2 / CUTTING:2 / HIGH_POST_HUB:1 / SPLIT_CONNECTION:1 / ISOLATION:1 / POST_ATTACK:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 2` — **Get Shooters Open (为射手跑位)** | `POE_Offense_2 = 8 (Neutral Offense Tempo)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 75`（甜蜜点 `[70, 76]`），`Tempo: 64–70`，`BenchDepth: 9 / BenchUtilization: 62`，`ZoneUsage: 6 / HelpDefense: 46`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **4/5** 名有效三分射手（3PT 能力值 ≥ 78：Jayson Tatum `94`、Paul George `85`、Derrick White `85`、Ed Pinckney `78`；Keith Lee `25` 专职禁区护框、空接顺下与前场篮板）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**19 / 38**。
  - 占比得分：**50.0%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核算，远超 `Pace & Space` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 核验词条。

1. **Jayson Tatum（C1 第一核心专属战术池，5 个）**：
   - `FIST 15 POP` *(挡拆外弹三分)*：弧顶高顺位挡拆外弹，充分发挥 Tatum `94 3PT` + `HOF 绿色机器` 与双投射大闸的五外牵制。
   - `QUICK 4 AI DOWN` *(三分)*：强侧掩护配合四号位/三号位下沉兜出接球三分，最大化 `Gold 接球投篮/定点射手/死亡之眼`。
   - `ISO 4 WING` *(单打)*：侧翼单打清空阵型，利用 `89 中投 / 83 后仰 / 83 控球` 惩罚矮小换防者。
   - `GIVE 52 FIST` *(手递手)*：与 Keith Lee / Ed Pinckney 弧顶手递手无缝衔接二次挡拆攻击。
   - `PUNCH 4 RIP HAMMER` *(低位背身)*：侧翼背身落位吸引协防后直传弱侧底角锤子三分。
2. **Paul George（C2 第二核心专属战术池，4 个）**：
   - `QUICK 42 HORNS` *(三分)*：牛角站位连环掩护外兜三分，完美适配 George `Gold 盲区投射/马戏团三分/无限射程/急停大师`。
   - `FIST 1 POP` *(挡拆外弹三分)*：侧翼/弧顶持球挡拆外弹，凭借 `85 3PT / 85 中投` 制造急停干拔或外弹分球。
   - `W FIST 15 POP SLIP` *(挡拆外弹三分)*：假掩护外弹结合内线滑切，牵制防守重心为弱侧射手创造空位。
   - `'98 FLOPPY` *(三分)*：双底线经典跑位战术，全速释放 George 与 Tatum 的双侧无球兜出威胁。
3. **Derrick White（C3 第三核心/控场轴专属战术池，3 个）**：
   - `FIST 15 CURL` *(挡拆)*：White (`89 控球 / 85 传球`) 持球绕掩护卷切，连线 Keith Lee 顺下劈扣或外分射手。
   - `FIST 21 CHASE` *(挡拆)*：追身手递手衔接持球挡拆，提速攻守转换早攻窗口。
   - `QUICK 51 SPLIT` *(三分)*：高位交球后弱侧交叉掩护，充分发挥 White `90 投篮智商` 的阅读出球能力。
4. **Payton Pritchard / 替补火力组（替补席衔接战术池，3 个，装配入 Bench 槽）**：
   - `FIST 12 POP 2` *(挡拆外弹三分)*：Pritchard (`87 3PT / 90 控球`) 搭档 Xavier Tillman (`75 3PT`) 或 Dino Radja (`77 3PT`) 打替补外弹挡拆。
   - `QUICK BRUSH TUG` *(三分)*：连续蹭掩护为 Reggie Lewis (`89 3PT`)、Dillon Brooks (`80 3PT`) 与 Pritchard 创造接球三分机会。
   - `CUT 15 RETURN ALLEY` *(切入)*：针对替补内线 Jamie Conley (`99 弹跳 / 92 突破扣篮`) 与 Lewis (`85 突破扣篮`) 的高空反跑空接终结。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: White + George + Tatum + Pinckney + Lee)**：
   - **核心优势面**：四外（White 85 / George 85 / Tatum 94 / Pinckney 78）配 Keith Lee 双 99 篮板与 93 盖帽护框，攻防均衡度极高。
   - **联动战术**：`FIST 15 POP`、`QUICK 4 AI DOWN`、`FIST 15 CURL`、`GIVE 52 FIST`、`CUT 5 ALLEY`。
2. **阵容 B：双翼错峰衔接阵 (Staggered: Pritchard + Brooks + Tatum/George + Pinckney/Tillman + Conley)**：
   - **核心优势面**：单核（Tatum 或 George）带队搭配 Pritchard (`87 3PT`)、Brooks (`80 3PT / 81 外防`) 与 Jamie Conley (`99 盖帽 / 99 弹跳`) 的垂直空接威慑，外拉四空间冲击禁区。
   - **联动战术**：`FIST 1 POP`、`QUICK 42 HORNS`、`FIST 25 OUT`、`GIVE 5OUT 6`、`HIGH 5OUT`。
3. **阵容 C：纯替补提速阵 (Bench Unit: Pritchard + Brooks + Lewis + Tillman/Radja + Conley)**：
   - **核心优势面**：全员能跑能投（Pritchard 87 / Brooks 80 / Lewis 89 / Tillman 75 3PT）配合 Conley (`96 速度 / 99 弹跳`) 抓转换与高位挡拆顺下，防守端由 Brooks + Lewis (`81 外防`) 领防、Conley (`99 盖帽`) 扫荡。
   - **联动战术**：`FIST 12 POP 2`、`QUICK BRUSH TUG`、`FIST 15 REV`、`GIVE 5OUT 2`、`CUT 15 RETURN ALLEY`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: White + George + Lewis/Brooks + Tatum + Lee/Conley)**：
   - **核心优势面**：极致的换防侧翼长度（White 90 + George 92 + Lewis/Brooks 81 + Tatum 88 外防），面对五小阵容时可派 Tatum 顶 4 号位、Lee 或 Conley 护框；关键球交由 Tatum 与 George 双核单挑及高位挡拆硬解。
   - **联动战术**：`ISO 1 END`、`ISO 1 FIST END`、`FIST 5 END`、`HIGH 4 PINCH END`、`PUNCH 14 SLIP END`、`QUICK LAST SECOND "3"`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`No Threes / Limit Perimeter (限制对手外线三分)` → `Protect The Paint (禁区护框保护)` → `Stay Home (盯人紧贴外线射手)`。
* **`HelpDefense` 协防强度**：设定为 **`46`**（推荐区间 `44–50`），充分利用 Keith Lee (`88 内防 / 93 盖帽`) 与 Jamie Conley (`99 盖帽`) 的单兵护框统治力，避免侧翼协防过度收缩放空底角三分。
* **`ZoneUsage` 联防使用率**：保持在 **`6`**（推荐区间 `5–10`），发挥 White/George/Tatum/Brooks/Lewis 的顶级人盯人锁防天赋，仅在 Pritchard/Radja/Kleine 等横移较慢阵容在场时短时切换联防过渡。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁多控卫时间踩踏，外防漏洞球员严格限时与隐藏，保障核心射手群出场下限。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Derrick White + Paul George + Payton Pritchard / Reggie Lewis / Brian Shaw | 首发 White 30m + George 34m；替补 Pritchard 18m 专职轮换控卫，Lewis/Brooks 分担锋卫摇摆时间（SG 分配 <=14m），Shaw/Briscoe 合计严格压至 `<= 4m`（仅伤病/垃圾时间），杜绝后场拥挤 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Payton Pritchard (`pdef 67`) / Brian Shaw (`pdef 65`) / Dino Radja (`pdef 34`) / Joe Kleine (`pdef 36`) | 外防薄弱轮换严格控时：Pritchard <=18m 必须与 Brooks/Lewis (`81 外防`) 及 Conley (`99 盖帽`) 同场；Radja/Kleine <=10m；首发 PF Ed Pinckney (`pdef 57`) 对位传统四号位并由 Tatum/Lee 换防覆盖 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Jayson Tatum (`94 3PT`) / Paul George (`85 3PT`) / Derrick White (`85 3PT`) | 锁定 Tatum 35m、George 34m、White 30m，保障全场 48 分钟持续保持顶级三分空间牵制与双侧防守锁链 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json` 与 `_KB_CANDIDATES_INDEX.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 15 POP` | 外弹三分 (Pick & Fade 3PT) | Tatum / White 弧顶与 Pinckney 外弹三分挡拆 [pos:1/2/3/4/5] |
| 1 | `FIST 1 POP` | 外弹三分 (Pick & Fade 3PT) | George / White 一号位发起高位挡拆外弹三分 [pos:1/2/3/4/5] |
| 2 | `W FIST 15 POP SLIP` | 外弹三分 (Pick & Fade 3PT) | 弧顶挡拆外弹接 Lee/Conley 假掩护滑切 [pos:1/2/3/4/5] |
| 3 | `FIST 41 ELBOW RIP` | 外弹三分 (Pick & Fade 3PT) | Pinckney 肘区接球反向背掩护连线 White/Tatum 外弹三分 [pos:1/3/4/5] |
| 4 | `FIST 92 SIDE` | 外弹三分 (Pick & Fade 3PT) | 边线翼侧双挡拆外弹展开，适配 George/Tatum 接投 [pos:1/2/3/4/5] |
| 5 | `FIST 19 SIDE OUT` | 外弹三分 (Pick & Fade 3PT) | 边路外拉挡拆外弹三分，释放底角空位射程 [pos:1/2/3/4/5] |
| 6 | `FIST 25 OUT` | 外弹三分 (Pick & Fade 3PT) | 二五号位边翼外拉挡拆，Pinckney/Tatum 外弹三分 [pos:1/2/4/5] |
| 7 | `FIST 12 POP` | 外弹三分 (Pick & Fade 3PT) | White 与 George 卫锋互掩护外弹三分 [pos:1/2/3/4/5] |
| 8 | `FIST 15 CURL` | 挡拆 (Pick & Roll) | White / Tatum 绕弧顶掩护卷切袭筐与喂饼 Keith Lee [pos:1/2/3/4/5] |
| 9 | `FIST 5 SIDE HIGH` | 挡拆 (Pick & Roll) | 五号位高位扎实掩护顺下暴扣，拉扯禁区协防 [pos:1/2/3/4/5] |
| 10 | `FIST 21 CHASE` | 挡拆 (Pick & Roll) | 早攻追身交球转高速挡拆攻筐 [pos:1/2/3/4/5] |
| 11 | `FIST 64 STS` | 挡拆选项 (P&R Option) | 强侧交叉连环双掩护接持球挡拆多点选择 [pos:1/2/3/4/5] |
| 12 | `FIST 25 QUICK 2` | 挡拆选项 (P&R Option) | 掩护后弱侧同步兜出无球射手接应 [pos:1/2/3/4/5] |
| 13 | `QUICK 4 AI DOWN` | 三分 (3PT) | 艾弗森横切下沉掩护释放 Tatum/George 接球三分 [pos:1/2/3/4/5] |
| 14 | `QUICK HORNS SLICE` | 三分 (3PT) | 牛角切入牵制后底线兜出三分（White/George/Pinckney/Lee）[pos:1/2/4/5] |
| 15 | `QUICK 52 PIN` | 三分 (3PT) | 中锋下压定位掩护为 George/Lewis 兜出空位三分 [pos:1/2/3/4/5] |
| 16 | `QUICK 42 HORNS` | 三分 (3PT) | 牛角连环双掩护专为 Tatum/George 制造顶弧三分 [pos:1/2/3/4/5] |
| 17 | `QUICK 53 ANGLE` | 三分 (3PT) | Lee 斜角掩护带动 Tatum 弧顶绕掩护接球三分 [pos:1/2/3/4/5] |
| 18 | `QUICK 51 SPLIT` | 三分 (3PT) | 高位策应分球触发弱侧分裂交叉掩护三分 [pos:1/2/3/4/5] |
| 19 | `'98 FLOPPY` | 三分 (3PT) | 双底线经典对称兜出跑位，释放双超巨射程 [pos:1/2/3/4/5] |
| 20 | `FIST 15 HORNS QUICK` | 三分 (3PT) | 牛角掩护伪装挡拆快速分球底角/45度三分 [pos:1/2/3/4/5] |
| 21 | `GIVE 52 FIST` | 手递手 (Handoff) | Keith Lee 弧顶手递手交球 George/Tatum 无缝转挡拆 [pos:1/2/3/4/5] |
| 22 | `GIVE 5OUT 6` | 手递手 (Handoff) | 五外拉开后侧翼高速手递手冲筐或拔射三分 [pos:1/2/3/4/5] |
| 23 | `HIGH 5OUT` | 高位背身 (Post High) | Pinckney/Tatum 五外高位轴心策应发牌与面筐攻击 [pos:1/2/3/4/5] |
| 24 | `CUT 5 ALLEY` | 切入 (Cutter) | 五号位顺下直插篮下空接暴扣，激活 Lee/Conley 高空威力 [pos:1/2/4/5] |
| 25 | `CUT LOOP 42 DIVE` | 切入 (Cutter) | 侧翼兜绕反跑空切袭筐终结 [pos:1/2/3/4/5] |
| 26 | `ISO 4 WING` | 单打 (Isolation) | Tatum/George 侧翼强弱侧清空一对一单挑硬解 [pos:1/2/3/4/5] |
| 27 | `PUNCH 4 RIP HAMMER` | 低位背身 (Post Low) | Tatum/Pinckney 落低位背身吸引夹击联动弱侧底角锤子三分 [pos:1/2/3/4] |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 12 POP 2` | 外弹三分 (Pick & Fade 3PT) | Pritchard (`87 3PT`) 与 Tillman/Radja 替补挡拆外弹三分 [pos:1/2/3/4/5] |
| 31 | `QUICK BRUSH TUG` | 三分 (3PT) | 连续轻蹭掩护专为 Reggie Lewis (`89 3PT`) / Brooks (`80 3PT`) 兜出投射 [pos:1/2/3/4/5] |
| 32 | `FIST 15 REV` | 挡拆 (Pick & Roll) | Pritchard/Lewis 反向挡拆喂饼 Jamie Conley (`92 突破扣篮`) 顺下 [pos:1/2/4/5] |
| 33 | `GIVE 5OUT 2` | 手递手 (Handoff) | 五外站位二阵容侧翼简洁手递手接投或突破 [pos:1/2/3/4/5] |
| 34 | `CUT 15 RETURN ALLEY` | 切入 (Cutter) | 替补双卫喂饼 Jamie Conley (`99 弹跳`) / Lewis (`85 突破扣篮`) 反跑空接 [pos:1/2/3/4/5] |
| 35 | `PUNCH 5 DIVE` | 低位背身 (Post Low) | Tillman/Radja 低位错位单打结合中锋反插顺下 [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 END` | 末段关键球 (Endgame) | Jayson Tatum 末节弧顶/侧翼清空单挑硬解 |
| 51 | `ISO 1 FIST END` | 末段关键球 (Endgame) | 关键时刻单打起手转高位强迫换防点名挡拆 |
| 52 | `FIST 5 END` | 末段关键球 (Endgame) | Tatum/White + Lee/Conley 读秒高位挡拆终结 |
| 53 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | 肘区策应手递手寻找 Tatum / George 绝杀三分 |
| 54 | `PUNCH 14 SLIP END` | 末段关键球 (Endgame) | 假低位背身滑切偷袭篮下或外分绝杀空位 |
| 55 | `QUICK LAST SECOND "3"` | 末段关键球 (Endgame) | 极限读秒后场/边线发球专为 Tatum/George 设计的接球绝杀三分 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 15 POP`（外弹三分 (Pick & Fade 3PT)）
2. `FIST 1 POP`（外弹三分 (Pick & Fade 3PT)）
3. `QUICK 4 AI DOWN`（三分 (3PT)）
4. `QUICK 42 HORNS`（三分 (3PT)）
5. `FIST 15 CURL`（挡拆 (Pick & Roll)）
6. `FIST 5 SIDE HIGH`（挡拆 (Pick & Roll)）
7. `GIVE 52 FIST`（手递手 (Handoff)）
8. `CUT 5 ALLEY`（切入 (Cutter)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`，前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Jayson Tatum** | SF | `14 (3 PT)` | `4 (P&R Handler)` | `1 (Isolation)` | `8 (Post Low)` | `True` | `12`（C1绝对核心低纪律自由接管与错位单解） |
| **Paul George** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `16`（C2双核创造与无球兜射自由读防） |
| **Derrick White** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `28`（C3首发控卫平衡战术发起与自由分配球） |
| **Ed Pinckney** | PF | `7 (P&R Roll Man)` | `9 (Post High)` | `14 (3 PT)` | `13 (Handoff Pass)` | `False` | `78`（首发空间四号位高纪律掩护外弹与策应） |
| **Keith Lee** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `13 (Handoff Pass)` | `False` | `82`（首发护框吃饼中锋严格顺下与卡位补篮） |
| **Dillon Brooks** | SF/SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `76`（第六人3&D侧翼严谨执行无球跑位与接投） |
| **Reggie Lewis** | SG/SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `4 (P&R Handler)` | `False` | `72`（替补爆破锋卫切入转化兼顾空切战术） |
| **Payton Pritchard** | PG | `14 (3 PT)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `0 (None)` | `True` | `84`（替补射控高效执行外弹挡拆与跑位三分） |
| **Jamie Conley** | C/PF | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `82`（替补护框空接怪兽严格执行掩护顺下） |
| **Brian Shaw** | PG | `4 (P&R Handler)` | `13 (Handoff Pass)` | `14 (3 PT)` | `0 (None)` | `True` | `74`（替补纯组织手控场发牌） |
| **Xavier Tillman** | PF/C | `7 (P&R Roll Man)` | `14 (3 PT)` | `8 (Post Low)` | `0 (None)` | `False` | `85`（替补空间内线高纪律挡拆外弹） |
| **Dino Radja** | C/PF | `8 (Post Low)` | `9 (Post High)` | `14 (3 PT)` | `7 (P&R Roll Man)` | `False` | `84`（替补低位策应型内线严格落位） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Jayson Tatum** 出场 **35 分钟**、第二核心 **Paul George** 出场 **34 分钟**、第三核心 **Derrick White** 出场 **30 分钟**、首发大前锋 **Ed Pinckney** 与护框中锋 **Keith Lee** 稳定在 **26–28 分钟**；
   - 常规轮换严格锁定为 9 人（首发 5 人 + Dillon Brooks / Reggie Lewis / Payton Pritchard / Jamie Conley），防止替补边缘后卫（Brian Shaw / Isaiah Briscoe）与缓慢内线（Joe Kleine / Dino Radja）过度分流核心上场时间。
2. **无形资产逆向求解边界**：
   - 核心首发（Jayson Tatum, Paul George, Derrick White, Ed Pinckney, Keith Lee）无形资产设定在 `84–96` 之间以确保稳定首发及收官段出场时间；
   - 核心替补（Dillon Brooks, Reggie Lewis, Payton Pritchard, Jamie Conley）控制在 `66–78`；
   - 边缘替补及功能型深度储备（Brian Shaw, Terence Stansbury, Xavier Tillman, Dino Radja, Lewis Wingate, Joe Kleine, Mitchell Robinson, Isaiah Briscoe）无形资产压制至 `28–48`，确保系统 AI 自动锁定 9 人精简轮换并保护外线防守下限。
