# 克利夫兰骑士 (CLE) 2027-28 赛季攻防战术体系与手册设计报告

> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `3` (`Cavaliers Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Donovan Mitchell**（战力评分 `121.99`，55 枚徽章含 3 枚 HOF），拥有 `95` 三分、`89` 中投、`92` 突破扣篮、`94` 控球、`96` 速度/`95` 加速与 `92` 持球速度，搭载 `ProTouch / QuickFirstStep / GreenMachine` 紫章及 `CornerSpecialist / AnkleBreaker / Blinders / Deadeye / ClutchShooter / HandlesForDays / TripleThreatJuke` 金章，是兼具三威胁爆破、挡拆急停与关键球强解的第一进攻引擎。
* **第二核心与二号终结点**：**Mark Price**（战力评分 `121.12`，25 枚徽章），拥有 `98` 三分、`94` 中投、`94` 传球精准/`94` 传球智商、`89` 控球与 `90` 投篮智商，搭载 `Sniper` 紫章及 `Dimer / NeedleThreader / FloorGeneral / LimitlessSpotUp / CatchAndShoot / CornerSpecialist / SlipperyOffball / StopAndPop / GreenMachine` 金章，是历史级空间指挥官与挡拆喂球发动机。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Mark Price**（空间控场核心，`98` 三分 + `94` 中投 + `94/94` 传球，`Sniper` 紫章 + `Dimer/FloorGeneral` 金章）
  - 首发 SG: **Donovan Mitchell**（第一持球得分引擎，`95` 三分 + `92` 突破扣篮 + `94` 控球 + `96` 速度 + `88` 横移）
  - 首发 SF: **Mario Elie**（全能 3&D 侧翼大闸，`91` 外防/`91` 横移/`83` 抢断 + `85` 三分 + `81/81` 传球，搭载 `CatchAndShoot / CornerSpecialist / Clamps / PickDodger / OffBallPest / Hustler` 金章）
  - 首发 PF: **Evan Mobley**（第三核心护筐与吃饼轴心，`98` 内防/`94` 盖帽/`84` 外防 + `96/92` 篮板 + `90` 站扣/`84` 突扣 + `80` 中投，搭载 `Intimidator / Worm` 紫章及 `RimProtector / LobCityFinisher / Clamps` 金章）
  - 首发 C: **Brad Daugherty**（高低位策应与空间掩护中锋，`97` 近投/勾手、`94` 后仰、`90` 中投、`75` 三分、`89` 防板、`84` 内防，搭载 `PostDropStepper` 紫章及 `BrickWall / PostPlaymaker / HookSpecialist / ClutchShooter` 金章）
* **主要轮换席深度 (Key Rotation)**：包含 **Lonzo Ball**（第六人双能卫，`106.42` 战力、`86` 三分/`84/88` 传球/`80` 抢断/`78` 外防，`SpecialDelivery` 金章）、**Eugene Evans**（顶级替补神射，`99` 三分/`95` 中投/`98` 上篮/`97` 速度，`CatchAndShoot / CornerSpecialist` 双紫章）、**Hot Rod Williams**（替补内线铁闸，`89` 内防/`79` 盖帽/`80/82` 篮板/`85` 站扣/`84` 勾手后仰，`PostLockdown` 金章）、**Christian Jones**（`92` 三分/`86` 中投/`91` 速度侧翼射手）、**Danny Ferry**（`90` 三分空间四号位）、**Darrel Davidson**（`94` 控球/传球/速度替补控卫）、**Garry Bell**（`86` 三分/`90` 传球/`93` 速度），以及深层轮换 **Leo Bryan**（`99` 速度/`99` 突破扣篮）、**Reggie Perry**（`87/85` 篮板/`80` 站扣）、**Lenny Barker**（`99` 速度）与 **Chucky Brown**（`79` 盖帽/`81` 近投）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PACE_AND_SPACE_DUAL_GUARD_PNR_MOTION` | **BPTI 机制底座**：`R2-S-MODERN_DUAL_ENGINE`（对应知识库系统卡 `SPREAD_PICK_AND_ROLL` + `MOTION_READ_REACT` + `POST_HIGH_LOW` + `ISOLATION_MIDRANGE_CREATION`）
* **主建队路线**：**【Price + Mitchell 双后卫全射程挡拆驱动 + Mobley 纵向空接与 Daugherty 高低位外弹空间体系】以 Mark Price (`98` 3PT / `94` 传球) 与 Donovan Mitchell (`95` 3PT / `92` 突扣) 轮番发起四外/五外挡拆与手枪配合，利用 Brad Daugherty (`BrickWall` 金章/`90` 中投/`75` 三分) 的高质量掩护与高位策应，联动 Evan Mobley (`90` 站扣/`LobCityFinisher`) 顺下空接以及 Mario Elie / Eugene Evans / Lonzo Ball 的外线暴雨投射**。
* **知识库 10 维连续配额 (`_KB_CANDIDATES_INDEX.json` 28 槽分配)**：`OFFSCREEN_SHOT:8 / PICK_AND_ROLL:5 / PICK_AND_POP:4 / ISOLATION:3 / HANDOFF:2 / CUTTING:2 / POST_ATTACK:2 / HIGH_POST_HUB:1 / SHORT_ROLL_HUB:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻主导)** | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`16 (WARRIORS) → 21 (PACE) → 5 (FOUR_OUT) → 18 (FLOW)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 74`（甜蜜点 `[70, 76]`），`Tempo: 64–70`，`BenchDepth: 9 / BenchUtilization: 62`，`ZoneUsage: 10 / HelpDefense: 56`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名高威胁三分射手（3PT 能力值 ≥ 78：Mark Price `98`、Donovan Mitchell `95`、Mario Elie `85`；另有中锋 Brad Daugherty 具备 `75` 三分与 `90` 中投的真实外弹牵制，Evan Mobley 具备 `80` 中投接应）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**16 / 38**。
  - 占比得分：**42.1%**（按原生目录核算）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），全部名称精确取自 `_KB_CANDIDATES_INDEX.json`。

1. **Donovan Mitchell（第一核心专属战术池，5 个）**：
   - `FIST 25 GHOST` *(挡拆外弹三分)*：幽灵假掩护外弹三分，借助 HOF `QuickFirstStep` 与 `95` 三分制造一步投射或直线切入通道。
   - `ISO 5OUT PINCH` *(单打)*：五外拉开肘区/侧翼单打，发挥其 `94` 控球、`96` 速度与 `AnkleBreaker / TripleThreatJuke` 金章的一对一破防力。
   - `QUICK 3 IVERSON HAMMER` *(三分)*：艾弗森横切接球突破吸引协防，既可急停拔三分也能联动弱侧底角锤子射手。
   - `PUNCH 13 SPREAD` *(后卫背身单打)*：四外拉开后卫错位要位，惩罚矮小控卫或换防后的后卫错位。
   - `ISO 4 HIGH FIST STS` *(单打)*：单打受阻后无缝衔接到高位挡拆与无球连环掩护，避免僵化停球。
2. **Mark Price（第二核心发动机专属战术池，4 个）**：
   - `QUICK 12 ELEVATOR` *(三分)*：借助 Daugherty (`BrickWall` 金章) 与 Mobley 的双内线电梯门掩护，为 Price (`98` 3PT + `Sniper` 紫章) 创造弧顶绝佳接投窗口。
   - `FIST 21 NASH` *(挡拆外弹三分)*：发挥 `94/94` 传球精准与 `Dimer / NeedleThreader` 金章，借掩护绕筐阅读弱侧外弹与顺下。
   - `CUT 15 HORNS ALLEY` *(切入)*：牛角站位高吊空接战术，精准喂球给顺下的 Evan Mobley (`90` 站扣/`LobCityFinisher` 金章)。
   - `GIVE 23 PISTOL` *(手递手)*：高速推进边线手枪手递手配合，直接切换至与 Mitchell 的双后卫二打二体系。
3. **Evan Mobley（第三核心内线轴心专属战术池，3 个）**：
   - `FIST 15 HORNS STS` *(挡拆战术)*：牛角双掩护顺下袭筐，最大化其 `90` 站扣、`93` 上篮与 `LobCityFinisher` 终结效率。
   - `FIST 5 SHORT ROLL` *(挡拆战术)*：对手大延误/夹击双卫时短顺下至罚球线，利用 `80` 中投及 `PostPlaymaker` 完成二次处理。
   - `FIST 14 POP CNR` *(挡拆外弹三分)*：外弹牵制配合弱侧底角射手联动，拒绝禁区拥堵。
4. **Eugene Evans / Lonzo Ball（替补双核战术池，3 个，装配入 Bench 槽）**：
   - `QUICK 13 FLARE` *(三分)*：外弹掩护摆脱追防，服务 `99` 三分 + 双紫章神射 Eugene Evans 与 `92` 三分的 Christian Jones。
   - `FIST 15 SPAIN LOOP` *(挡拆战术)*：替补西班牙挡拆循环，Lonzo Ball (`84/88` 传球) 联动 Hot Rod Williams 顺下与外线射手群。
   - `CUT 15 HOOK ALLEY` *(切入)*：利用 Lonzo Ball (`SpecialDelivery` 金章) 发动替补空中接力与底线反切。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Price / Mitchell / Elie / Mobley / Daugherty)**：
   - **核心优势面**：Price + Mitchell 双核投传一体（98/95 三分），Elie (`91` PD/LQ) 领防对手箭头并兜底底角三分，Mobley (`98` ID/`94` BLK) 扫荡禁区与协防补位，Daugherty (`BrickWall` + `90` 中投/`75` 三分) 负责高质量掩护与高低位轴心。
   - **联动战术**：`QUICK 12 ELEVATOR`、`FIST 15 5OUT SPREAD`、`FIST 25 GHOST`、`CUT 15 HORNS ALLEY`、`GIVE 23 PISTOL`。
2. **阵容 B：五外提速衔接段阵 (Mitchell / Ball / Elie / Ferry or Jones / Mobley)**：
   - **核心优势面**：Mitchell + Ball 双高控传推进，Danny Ferry (`90` 3PT) 或 Christian Jones (`92` 3PT) 顶替 Daugherty 构成纯五外空间，Mobley 独自镇守篮下并独享禁区空接走廊。
   - **联动战术**：`FIST 14 SIDE STS`、`FIST 14 POP CNR`、`QUICK 5OUT FLOPPY`、`ISO 5OUT PINCH`、`CUT 4 RIP`。
3. **阵容 C：纯替补火力阵 (Ball / Evans / Jones / Ferry / Hot Rod Williams)**：
   - **核心优势面**：Lonzo Ball 掌控节奏与转换推进（`SpecialDelivery`），Eugene Evans (`99` 3PT/`97` SPD) + Christian Jones (`92` 3PT) + Danny Ferry (`90` 3PT) 三门外线炮台齐发，Hot Rod Williams (`89` ID/`79` BLK/`85` 站扣) 专职护筐与顺下终结。
   - **联动战术**：`QUICK 13 FLARE`、`QUICK 12 STS`、`FIST 15 POP`、`FIST 15 SPAIN LOOP`、`GIVE 5OUT 5`。
4. **阵容 D：决胜关键时刻收官阵 (Price / Mitchell / Elie / Mobley / Daugherty or Ball)**：
   - **核心优势面**：常规收官保留 Daugherty 护板与挡拆掩护质量，面对极小五外对手可切换 Lonzo Ball 增强外围换防；Mitchell (`ClutchShooter` 金章) 与 Price (`98` 3PT/`Sniper` 紫章) 双核主导关键球，Mobley 与 Elie 锁死防守端。
   - **联动战术**：`ISO 1 FIST END`、`ISO 1 GO END`、`PUNCH 32 FIST END`、`HIGH 4 PINCH END`、`FIST 5 END`、`QUICK 12 END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter Shots (限制外线三分)` → `Play Physical (强硬身体对抗)`（依托 Evan Mobley `98` 内防/`94` 盖帽、Hot Rod Williams `89` 内防护筐，以及 Mario Elie `91` 外防与 Donovan Mitchell `88` 横移对球施压）。
* **`HelpDefense` 协防强度**：设定为 **`56`**，利用 Mobley 历史级协防半径保护 Mark Price (`65` 外防) 与 Brad Daugherty (`45` 横移) 的局部防区，同时避免过度收缩放空强侧三分。
* **`ZoneUsage` 联防使用率**：设定为 **`10`**，常规时间以盯人换防/沉退保护为主，仅在替补含有 Eugene Evans / Garry Bell / Darrel Davidson 等外防短板射手时短暂开启联防隐藏单防弱点。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁控卫踩踏，防守漏洞球员严格限时，保障优质射手底线时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Mark Price + Donovan Mitchell + Lonzo Ball + Eugene Evans / Darrel Davidson | 严禁后卫时间拥挤：Mark Price 主控 `30–32m`，Donovan Mitchell 主攻 `34–36m`，Lonzo Ball 替补双能卫 `22–24m`，其余后卫严格按情境分配残余分钟 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | 外防 < 65 或横移短板球员（Eugene Evans 60/63、Darrel Davidson 60 PD、Garry Bell 54 PD、Danny Ferry 64/60、Lenny Barker 40/41、Leo Bryan 50 PD、Reggie Perry 61/50、Chucky Brown 57/34） | 替补短板后卫/锋线（Evans/Davidson/Bell/Ferry）单场限时 `<= 18.0 分钟` 且绝不与 Mark Price 同时在场裸奔；Brad Daugherty (`45` LQ) 与 Hot Rod Williams (`54` LQ) 绑定沉退护筐策略 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Mark Price (`98` 3PT)、Donovan Mitchell (`95` 3PT)、Mario Elie (`85` 3PT) | 保障首发三名顶级三分点均出战 `30–36 分钟`，全时段维持场上至少 3 个稳定外线牵制点 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐 `_KB_CANDIDATES_INDEX.json` 与实机可用目录 `native_plays_complete_catalog_v1.json`（除 Slots 36–37 为指定容灾标准别名外）。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `QUICK 12 HAMMER` | 三分 (3PT) | Price/Mitchell 突分联动弱侧底角 Mario Elie / Price 锤子三分 |
| 1 | `QUICK 12 ELEVATOR` | 三分 (3PT) | Daugherty + Mobley 双电梯门掩护，Mark Price (`98` 3PT) 弧顶空位三分 |
| 2 | `QUICK 13 HORNS FLARE 2` | 三分 (3PT) | 牛角双高位外弹掩护三分，Mitchell / Price 接球直接发炮 |
| 3 | `QUICK 3 IVERSON HAMMER` | 三分 (3PT) | Mitchell 艾弗森横切吸引协防，弱侧底角锤子三分精准打击 |
| 4 | `QUICK 5OUT FLOPPY` | 三分 (3PT) | 五外拉开双底线兜出，Mark Price (`SlipperyOffball`) 与 Mitchell 无球接投 |
| 5 | `QUICK DELAY SLIP` | 三分 (3PT) | 高位延迟发牌假交接滑切外弹三分，破解绕前与贴防 |
| 6 | `QUICK 51 SPLIT` | 三分 (3PT) | Daugherty/Mobley 轴心接应后弱侧交叉掩护分球三分 |
| 7 | `QUICK 13 CURL` | 中投 (Mid Range) | 侧翼卷切急停中投，专为 Mitchell (`89` 中投) 与 Price (`94` 中投) 定制 |
| 8 | `FIST 15 5OUT SPREAD` | 外弹三分 (Pick & Fade 3PT) | 五外拉开 1-5 挡拆，Daugherty (`75` 3PT) / Ferry (`90` 3PT) 外弹拉开禁区 |
| 9 | `FIST 25 GHOST` | 外弹三分 (Pick & Fade 3PT) | Donovan Mitchell 幽灵假掩护外弹三分，迷惑换防一步拔起 |
| 10 | `FIST 14 SIDE STS` | 外弹三分 (Pick & Fade 3PT) | 边路 1-4 挡拆联动弱侧连环掩护外弹，双核交叉撕裂防线 |
| 11 | `FIST 21 NASH` | 外弹三分 (Pick & Fade 3PT) | Mark Price 纳什式绕筐穿透阅读，分球外弹射手或反传空切 |
| 12 | `FIST 14 POP CNR` | 外弹三分 (Pick & Fade 3PT) | 高位 1-4 挡拆外弹底角三分，惩罚内线沉退防守 |
| 13 | `FIST 15 WIDE POP` | 外弹中投 (Pick & Fade Mid) | 1-5 宽距挡拆外弹中投，Brad Daugherty (`90` 中投) 惩罚沉退绝杀 |
| 14 | `FIST 15 HORNS STS` | 挡拆 (Pick & Roll) | 牛角双挡拆接弱侧掩护，双卫喂球 Evan Mobley (`90` 站扣) 顺下暴扣 |
| 15 | `FIST 5 SHORT ROLL` | 挡拆 (Pick & Roll) | 面对上提夹击时 Mobley / Daugherty 短顺下罚球线二次决策分球 |
| 16 | `FIST 21 CHASE` | 挡拆 (Pick & Roll) | 早攻追身双人挡拆，释放 Donovan Mitchell (`96` 速度) 冲击力 |
| 17 | `FIST 5 SHORT 4 CNR` | 挡拆选项 (P&R Option) | 破包夹短顺下直找底角 Mario Elie (`CornerSpecialist` 金章) |
| 18 | `ISO 5OUT PINCH` | 单打 (Isolation) | 五外拉开肘区单挑，Donovan Mitchell (`94` 控球/`QuickFirstStep` 紫章) 硬解 |
| 19 | `ISO 1 GO SIDE` | 单打 (Isolation) | 边路清空单挑错位，Mitchell / Price 点名对手防守弱环 |
| 20 | `ISO 4 HIGH FIST STS` | 单打 (Isolation) | 单打受阻后无缝转入高位挡拆与无球连环掩护，拒绝停球 |
| 21 | `PUNCH 13 SPREAD` | 后卫背身单打 (Guard Post) | 四外拉开后卫错位背身单吃，Mitchell / Elie 惩罚矮小后卫 |
| 22 | `PUNCH 45 ELBOW RIP` | 低位背身单打 (Post Low) | Brad Daugherty (`97` 勾手/`94` 后仰/`PostDropStepper` 紫章) 低位强吃联动空切 |
| 23 | `HIGH 15 SPREAD` | 高位背身单打 (Post High) | 高位肘区策应发牌，Daugherty / Mobley 串联双卫无球反切 |
| 24 | `GIVE 23 PISTOL` | 手递手 (Handoff) | 边线手枪高速手递手，Mark Price + Donovan Mitchell 无缝切换持球 |
| 25 | `GIVE ELBOW 43` | 手递手 (Handoff) | 肘区手递手配合，Mobley / Daugherty 轴心交球喂切射手 |
| 26 | `CUT 15 HORNS ALLEY` | 切入 (Cutter) | 牛角高位空接，Mark Price (`94` 传球/`Dimer`) 制导 Evan Mobley 空中接力 |
| 27 | `CUT 4 RIP` | 切入 (Cutter) | 弱侧背掩护反切袭击篮筐，惩罚过度追防外线射手 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `QUICK 13 FLARE` | 三分 (3PT) | Eugene Evans (`99` 3PT) / Christian Jones (`92` 3PT) 替补侧翼外弹三分 |
| 31 | `QUICK 12 STS` | 三分 (3PT) | 替补连环无球掩护三分，Lonzo Ball 串联 Evans / Danny Ferry (`90` 3PT) |
| 32 | `FIST 15 POP` | 外弹三分 (Pick & Fade 3PT) | Lonzo Ball (`84/88` 传球) + Danny Ferry (`90` 3PT) 替补挡拆外弹三分 |
| 33 | `FIST 15 SPAIN LOOP` | 挡拆 (Pick & Roll) | 替补西班牙挡拆连续冲击篮筐，喂球 Hot Rod Williams (`85` 扣) 与 Evans |
| 34 | `GIVE 5OUT 5` | 手递手 (Handoff) | 替补五外连续手递手维持传导节奏，避免替补停球单打 |
| 35 | `CUT 15 HOOK ALLEY` | 切入 (Cutter) | 替补席空中接力与底线空切，Lonzo Ball (`SpecialDelivery`) 喂球 Williams/Bryan |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 FIST END` | 单打 (Isolation) | Donovan Mitchell 决胜时刻单打转高位挡拆硬解 |
| 51 | `ISO 1 GO END` | 单打 (Isolation) | Donovan Mitchell (`92` 突扣/`ClutchShooter`) 末段清空单挑强杀篮筐 |
| 52 | `PUNCH 32 FIST END` | 后卫背身单打 (Guard Post) | Mitchell / Elie 关键球错位背身接挡拆外传惩罚 |
| 53 | `HIGH 4 PINCH END` | 高位背身单打 (Post High) | Daugherty / Mobley 肘区发牌联动 Price (`98` 3PT) 绝杀三分 |
| 54 | `FIST 5 END` | 挡拆 (Pick & Roll) | Mark Price + Donovan Mitchell / Evan Mobley 关键球双核挡拆 |
| 55 | `QUICK 12 END` | 中投 (Mid Range) | Mark Price (`94` 中投) / Mitchell (`89` 中投) 最后一攻兜出急停跳投 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `QUICK 12 HAMMER`（三分 (3PT)）
2. `QUICK 12 ELEVATOR`（三分 (3PT)）
3. `FIST 15 5OUT SPREAD`（挡拆外弹三分 (Pick & Fade 3PT)）
4. `FIST 25 GHOST`（挡拆外弹三分 (Pick & Fade 3PT)）
5. `ISO 5OUT PINCH`（单打 (Isolation)）
6. `FIST 15 HORNS STS`（挡拆 (Pick & Roll)）
7. `GIVE 23 PISTOL`（手递手 (Handoff)）
8. `CUT 15 HORNS ALLEY`（切入 (Cutter)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；前两槽主用，后两槽辅助，纪律值与 99 项倾向 `78:play_discipline` 严格对齐。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Donovan Mitchell** | SG | `4 (P&R Handler)` | `1 (Isolation)` | `14 (3 PT)` | `10 (Guard Post)` | `True` | `12`（C1核心自由发挥，含挡拆爆破、单挑与三分强投） |
| **Mark Price** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `1 (Isolation)` | `True` | `16`（C2创造与神射核心自由阅读，主控挡拆与电梯门三分） |
| **Evan Mobley** | PF | `7 (P&R Roll Man)` | `11 (Cutter)` | `9 (Post High)` | `8 (Post Low)` | `False` | `42`（C3内线轴心兼顾顺下空接、短顺下决策与高位策应） |
| **Mario Elie** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `4 (P&R Handler)` | `False` | `84`（3&D首发侧翼严格执行底角三分、反切与二次接应） |
| **Brad Daugherty** | C | `8 (Post Low)` | `9 (Post High)` | `7 (P&R Roll Man)` | `13 (Handoff Pass)` | `False` | `82`（高低位支柱严格执行低位强攻、手递手与外弹中投） |
| **Lonzo Ball** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `68`（第六人双能卫按战术组织挡拆与快攻串联） |
| **Eugene Evans** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `88`（99三分历史级无球炮台严格跑位接球投篮） |
| **Hot Rod Williams** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `9 (Post High)` | `False` | `82`（替补护筐终结大个严格执行顺下、低位与空切） |
| **Christian Jones** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `86`（替补92三分外线射手严格执行无球三分战术） |
| **Danny Ferry** | PF | `14 (3 PT)` | `7 (P&R Roll Man)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `86`（90三分空间型四号位严格执行挡拆外弹与定点三分） |
| **Darrel Davidson** | PG | `4 (P&R Handler)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `True` | `72`（替补组织控卫按战术指挥挡拆与分球） |
| **Garry Bell** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `0 (None)` | `True` | `72`（替补速度后卫兼顾无球外弹与衔接段推进） |
| **Leo Bryan** | SF | `11 (Cutter)` | `7 (P&R Roll Man)` | `0 (None)` | `0 (None)` | `False` | `82`（深层运动侧翼严格执行空切与反击袭筐） |
| **Reggie Perry** | PF | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `84`（深层蓝领内线严格执行顺下、冲板与空切） |
| **Lenny Barker** | PG | `11 (Cutter)` | `14 (3 PT)` | `0 (None)` | `0 (None)` | `False` | `84`（深层速度后卫严格执行跑位与接球任务） |
| **Chucky Brown** | C | `7 (P&R Roll Man)` | `8 (Post Low)` | `0 (None)` | `0 (None)` | `False` | `86`（深层传统蓝领内线严格执行掩护顺下） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Donovan Mitchell** 出场 **34–36 分钟**、第二核心 **Mark Price** 出场 **30–32 分钟**、第三核心 **Evan Mobley** 出场 **32–34 分钟**、3&D 侧翼 **Mario Elie** 出场 **30–32 分钟**、首发中锋 **Brad Daugherty** 出场 **28–30 分钟**；
   - 替补轮换核心锁定 **Lonzo Ball** (`22–24m`)、**Eugene Evans** (`16–18m`)、**Hot Rod Williams** (`16–18m`)、**Danny Ferry** / **Christian Jones** (`12–16m`，依据对位空间需求微调），构成精准 **9 人主力轮换 (`BenchDepth: 9`)**。
2. **无形资产逆向求解边界**：
   - 首发五虎（Mark Price, Donovan Mitchell, Mario Elie, Evan Mobley, Brad Daugherty）无形资产设定在 `84–96` 之间以锁定首发与收官出场时间；
   - 第 6–9 人核心替补（Lonzo Ball, Eugene Evans, Hot Rod Williams, Christian Jones / Danny Ferry）设定在 `66–78`；
   - 单防短板较明显且未进入常规 9 人主轮换的球员（Darrel Davidson `60` PD、Garry Bell `54` PD）及边缘深层替补（Leo Bryan, Reggie Perry, Lenny Barker, Chucky Brown）无形资产压制至 `25–42`，防止系统自动模拟轮换挤压核心与优质 3&D 球员的分钟数。
