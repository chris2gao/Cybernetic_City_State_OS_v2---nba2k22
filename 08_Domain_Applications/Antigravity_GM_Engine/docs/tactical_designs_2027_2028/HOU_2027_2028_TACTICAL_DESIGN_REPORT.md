# 休斯顿火箭 (HOU) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `22` (`Rockets Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Ja Morant**（影响力评分 `122.05`，`控球 99 / 持球速度 92 / 速度 92 / 弹跳 94 / 突破上篮 88 / 突破扣篮 88 / 中投 90 / 3PT 80 / 传球视野 87`，持有 HOF `脚踝终结者`、`球场指挥官` 及 Gold `隔扣达人`、`第一步大师`、`控球大师`、`急停大师`、`紧凑控球`、`绿色机器` 共 47 枚徽章），联盟顶级的撕裂防线持球大核与挡拆发动机。
* **第二核心与二号终结点**：**Kevin Durant**（影响力评分 `117.39`，`中投 97 / 3PT 89 / 近投 92 / 上篮 92 / 背身后仰 86 / 外防 81 / 投篮智商 96`，持有 HOF `盲区猎手`、`组织大师/超远急停 Chef`、`专业触感`、`第一步大师`、`狙击手`、`急停三分`、`绿色机器` 共 39 枚徽章），五外空间中最致命的错位单打与外弹三分死神。
* **第三核心与内线护框柱石**：**Hakeem Olajuwon**（影响力评分 `100.78`，`内防 96 / 盖帽 95 / 前板 92 / 后板 95 / 近投 94 / 背身勾手 91 / 背身后仰 85 / 原地扣篮 87 / 抢断 81 / 力量 92`，持有 HOF `卡位大师`、`低位防守大师`、`专业触感` 等 32 枚徽章），构筑禁区护框铁壁与高低位终结双保险。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Ja Morant**
  - 首发 SG: **Steve Harris**（`中投 95 / 突破上篮 91 / 传球 86 / 3PT 82 / 控球 80`，稳健双能卫与二次组织点）
  - 首发 SF: **Bogdan Bogdanovic**（`3PT 88 / 中投 85`，持有 Gold `接球投篮`、`底角专家`、`盲区猎手`、`定点射手` 共 21 枚徽章，拉开弱侧致命空间）
  - 首发 PF: **Kevin Durant**
  - 首发 C: **Hakeem Olajuwon**
* **主要轮换席深度 (Key Rotation)**：由 **Marcus Smart**（`99.05`，`外防 96 / 横移 88`，HOF `威胁干扰`、`拼抢专家` + 6 枚 Gold 外防徽章，担任收官 PoA 大闸）、**Alperen Sengun**（`94.66`，`传球 84 / 上篮 92`，7 枚 Gold 策应与内线技巧徽章，担任第二阵容肘区发牌轴心）、**Vernon Maxwell**（`87 3PT / 76 抢断`）、**Otis Thorpe**（`93/93 篮板 / 88 内防`）、**Buck Johnson**（`96 上篮 / 97 突扣 / 86 横移`）、**Clint Capela**（`98/97 篮板 / 86 盖帽`）与 **Al Elliott**（`94 3PT`）提供深厚功能补强。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PACE_SPACE_DUAL_ENGINE_INSIDE_OUT_PNR` | **BPTI 机制底座**：`R2-P-SPREAD_PNR_PACE_SPACE`（`SPREAD_PICK_AND_ROLL` + `ISOLATION_MIDRANGE_CREATION` + `POST_HIGH_LOW` + `HELP_ROTATE`）
* **主建队路线**：**【四射一内双核挡拆内外联动】以 Ja Morant（`99 控球`）高位挡拆撕裂为第一优势起点，环绕 Kevin Durant（`89 3PT`）、Bogdan Bogdanovic（`88 3PT`）与 Steve Harris（`82 3PT`）形成顶级四射拉空，由 Hakeem Olajuwon（`94 近投 / 91 勾手 / 95 盖帽`）掌控内线短顺下、低位错位惩罚与护框；替补席由 Alperen Sengun（`Gold PostPlaymaker/Dimer`）接管肘区高位策应并搭配 Marcus Smart（`96 外防`）补足后场单防短板**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:7 / PICK_AND_POP:5 / PICK_AND_ROLL:4 / P&R_OPTION:3 / ISOLATION:3 / POST_ATTACK:2 / CUTTING:2 / HIGH_POST_HUB:1 / HANDOFF:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻)** | `POE_Offense_2 = 8 (Neutral Offense Tempo)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 73`（甜蜜点 `[70, 76]`），`Tempo: 62–68`，`BenchDepth: 9`，`BenchUtilization: 64`，`ZoneUsage: 8`，`HelpDefense: 48`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **4/5** 名有效三分射手（3PT 能力值 ≥ 78：Kevin Durant `89`、Bogdan Bogdanovic `88`、Steve Harris `82`、Ja Morant `80`），单中锋 Hakeem Olajuwon（`84 中投`）坐镇禁区并具备短顺下惩罚能力。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12，含槽位 38 `FLOPPY`) + 挡拆外弹三分 (Cat 4) 数量：**16 / 38**（`6 个 Cat 4` + `10 个 Cat 12`）。
  - 占比得分：**42.1%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核验，显著高于 `Pace & Space` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于 `_KB_CANDIDATES_INDEX.json` 与实机 UI 可装配战术池（`in_ui_playbook_pool == true`），100% 为火箭专属定制，杜绝与同组他队重复。

1. **Ja Morant（C1 第一核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：五外完全拉开，让 Morant 借掩护直攻禁区或外传弧顶。
   - `FIST 5OUT 9` *(挡拆)*：针对 `SPREAD_PICK_AND_ROLL` 卡片的高效五外顺下，配合 Hakeem / Capela 空中吃饼。
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：破对手上提包夹，短顺下直连底角 Bogdan / KD。
   - `ISO 1 GO SIDE` *(单打)*：发挥 `HOF 脚踝终结者` 边路清空一步过人。
   - `CUT 15 HORNS ALLEY` *(切入)*：利用 Morant `94 弹跳 / 88 扣篮` 与无球反跑完成空接暴扣。
2. **Kevin Durant（C2 第二核心专属战术池，4 个）**：
   - `FIST 4 POP` *(挡拆外弹三分)*：KD 四号位挡拆外弹，迫使对手大个无法沉退。
   - `QUICK 4 HORNS FLARE` *(三分)*：牛角外弹无球三分，配合 `HOF 盲区猎手 / 急停三分`。
   - `ISO 5OUT 7` *(单打)*：依据 `ISOLATION_MIDRANGE_CREATION`，KD 五外单挑错位干拔。
   - `FIST 14 SIDE STS` *(挡拆外弹三分)*：侧翼双掩护接球或持球直接三分。
3. **Hakeem Olajuwon & Alperen Sengun（C3 / 内线轴专属战术池，4 个）**：
   - `PUNCH 45 ELBOW RIP` *(低位背身)*：Hakeem 肘区转低位背身强吃并联动弱侧切入。
   - `PUNCH 54 ELBOW` *(低位背身)*：高低位内线联动 (`POST_HIGH_LOW`)。
   - `FIST 5 SHORT ROLL` *(挡拆)*：破包夹短顺下中轴发牌 (`SHORT_ROLL_HUB`)。
   - `HIGH 15 CLEAR` *(高位背身)*：Alperen Sengun 第二阵容高位清空策应。
4. **Bogdan Bogdanovic / Vernon Maxwell / 替补火力组（核心射手与替补池，3 个，装配入 Bench 槽）**：
   - `FIST 62 DRAG` *(挡拆外弹三分)*：替补早攻拖曳掩护外弹。
   - `QUICK 13 FLARE` *(三分)*：Vernon Maxwell (`87 3PT`) / Al Elliott (`94 3PT`) 替补无球外弹三分。
   - `GIVE 43 SERIES` *(手递手)*：Sengun 高位手递手衔接替补射手急停。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: Morant + Harris + Bogdanovic + Durant + Olajuwon)**：
   - **核心优势面**：4 名 `80+ 3PT` 射手完全拉空防线，Morant 与 KD 轮番借 Hakeem 掩护打击防守弱环，兼具 `95 盖帽` 护框与 `92/95 篮板` 保底。
   - **联动战术**：`FIST 15 5OUT SPREAD`、`FIST 4 POP`、`QUICK 12 STS`、`QUICK 12 HAMMER`、`PUNCH 45 ELBOW RIP`。
2. **阵容 B：衔接段阵 (Staggered: Morant/Harris + Smart + Maxwell + Durant + Sengun)**：
   - **核心优势面**：换上 **Marcus Smart**（`96 外防 / HOF 威胁干扰`）锁死对方箭头后卫，由 **Alperen Sengun**（`84 传球 / Gold Dimer`）作为肘区 Hub 解放 KD 与 Maxwell 无球跑动。
   - **联动战术**：`FIST 5 SHORT ROLL`、`HIGH 15 CLEAR`、`QUICK 14 HORNS GIVE`、`GIVE 42 HORNS FIST`、`FIST 14 STS DOWN`。
3. **阵容 C：纯替补提速阵 (Bench Unit: Clark Norris + Vernon Maxwell + Buck Johnson + Otis Thorpe + Sengun/Capela)**：
   - **核心优势面**：利用 Norris（`99 速度`）与 Buck Johnson（`97 扣篮 / 96 上篮`）打极速转换，Thorpe/Capela 垄断前场篮板，Maxwell 与 Al Elliott（`94 3PT`）埋伏外线。
   - **联动战术**：`FIST 62 DRAG`、`QUICK 13 FLARE`、`QUICK 4 HAMMER`、`FIST 15 ANGLE`、`GIVE 43 SERIES`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Morant + Smart + Bogdanovic/Harris + Durant + Olajuwon)**：
   - **核心优势面**：收官时段用 **Marcus Smart** 替换防守偏弱的 Steve Harris（`67 外防`）或 Bogdan（`62 外防`），构筑 Morant + Smart + KD + Olajuwon 的关键球攻防一体终结阵。
   - **联动战术**：`ISO 1 FIST END`、`ISO 1 GO END`、`FIST 5 END`、`QUICK 12 END`、`HIGH 4 PINCH END`、`PUNCH 14 SLIP END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：设定为 **`48`**（依据 `HELP_ROTATE` 卡片，兼顾 Hakeem `95 盖帽` 与保护 Morant `77 外防`/Bogdan `62 外防`，但避免过度协防漏掉弱侧底角三分）。
* **`ZoneUsage` 联防使用率**：设定为 **`8`**，以人盯人换防为主轴，仅在 Sengun + Bogdan + Clark Norris 同时在场时短暂调用联防遮掩横移短板。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严防后场时间拥挤与单防漏洞暴露，锁死核心射手与外线铁闸的出场窗口。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Ja Morant + Steve Harris + Marcus Smart + Vernon Maxwell + Clark Norris | Morant 锁定 `34m`，Harris `26m`，Smart 作为防线核心打 `24m`（多顶防 SG/SF），Maxwell/Norris 合计严格控制在 `<= 18m` |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Clark Norris (`56 外防`) / Anthony Bowie (`56 外防`) / Wayne Williamson (`60 外防`) / Tim McCormick (`54 外防`) | Norris 与 Bowie 严格压制在 `<= 10–14m`，绝不同时与 Bogdan (`62 外防`) 无护框中锋搭档；收官阵必上 Marcus Smart (`96 外防`) |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Kevin Durant (`89 3PT`) / Bogdan Bogdanovic (`88 3PT`) / Ja Morant (`80 3PT`) | KD `34m`、Morant `34m`、Bogdan `30m`，保障场均至少 3 名以上 `80+ 3PT` 火力点覆盖全场比赛 |

---

## 4. 68 槽战术手册终极装填清单

> 全部常规与替补主战术 100% 精确对齐 `_KB_CANDIDATES_INDEX.json` 与 `native_plays_complete_catalog_v1.json`（`in_ui_playbook_pool == true`）。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 15 5OUT SPREAD` | 外弹三分 (Pick & Fade 3PT) | Ja Morant / KD 五外拉开挡拆外弹三分，清空禁区走廊 [pos:1/2/3/4/5] |
| 1 | `FIST 14 SIDE STS` | 外弹三分 (Pick & Fade 3PT) | 边路挡拆接连环下掩护外弹三分，Morant 突分找 Bogdan / KD [pos:1/2/3/4/5] |
| 2 | `FIST 83 GIVE 31` | 外弹三分 (Pick & Fade 3PT) | 手递手衔接侧翼挡拆外弹三分，释放 Steve Harris / KD 投射 [pos:1/2/3/4/5] |
| 3 | `FIST 4 POP` | 外弹三分 (Pick & Fade 3PT) | Kevin Durant 四号位高位挡拆外弹三分，惩罚对手沉退护框 [pos:1/2/3/4/5] |
| 4 | `FIST 41 ELBOW RIP` | 外弹三分 (Pick & Fade 3PT) | 肘区背掩护转弧顶外弹，Hakeem / Sengun 策应分球 [pos:1/3/4/5] |
| 5 | `QUICK 12 STS` | 三分 (3PT) | Bogdan Bogdanovic / Steve Harris 连续无球掩护三分 [pos:1/2/3/4/5] |
| 6 | `QUICK 12 HAMMER` | 三分 (3PT) | Morant 强侧突破吸引协防后弱侧底角锤子三分 [pos:1/2/3/4/5] |
| 7 | `QUICK 4 HORNS FLARE` | 三分 (3PT) | 牛角双高外弹三分，专打 Kevin Durant (`89 3PT`) 高位接球投射 [pos:1/2/4/5] |
| 8 | `QUICK 4 STS FLARE` | 三分 (3PT) | 四号位连环下掩护外弹，制造错位大空位三分窗口 [pos:1/2/4/5] |
| 9 | `QUICK 14 HORNS GIVE` | 三分 (3PT) | 牛角假手递手接无球兜出三分，释放双射手牵制力 [pos:1/2/4/5] |
| 10 | `QUICK 15 FLARE` | 三分 (3PT) | 五号位高位掩护外弹三分，迫使对手大个拉出禁区 [pos:1/2/3/4/5] |
| 11 | `QUICK 3 RIP 5OUT` | 三分 (3PT) | 五外背掩护三分，Bogdan / Buck Johnson 弱侧反切或接投 [pos:1/2/3/4/5] |
| 12 | `FIST 5OUT 9` | 挡拆 (Pick & Roll) | Ja Morant 五外高位持球挡拆顺下，直攻篮筐或分球底角 [pos:1/2/3/5] |
| 13 | `FIST 5 SHORT ROLL` | 挡拆 (Pick & Roll) | Hakeem / Sengun 破夹击短顺下二次发牌 (`SHORT_ROLL_HUB`) [pos:1/2/3/4/5] |
| 14 | `FIST 15 SLIP` | 挡拆 (Pick & Roll) | Olajuwon / Capela 假掩护直接滑切顺下空接终结 [pos:1/2/3/4/5] |
| 15 | `FIST 15 FLARE` | 挡拆 (Pick & Roll) | 双卫挡拆掩护配合外围射手拉开，兼顾顺下与急停 [pos:1/2/3/4/5] |
| 16 | `FIST 5 SHORT 4 CNR` | 挡拆选项 (P&R Option) | Morant 借短顺下掩护直找底角定点射手 (`CORNER_SPACER`) [pos:1/3/4/5] |
| 17 | `FIST 14 STS DOWN` | 挡拆选项 (P&R Option) | 一四号位连环下掩护挡拆选项，制造 Morant / KD 错位点名 [pos:1/2/3/4/5] |
| 18 | `FIST 24 GIVE SWING` | 挡拆选项 (P&R Option) | 侧翼手递手转移弱侧强攻挡拆，保持球权连续流动 [pos:1/2/3/4/5] |
| 19 | `ISO 1 GO SIDE` | 单打 (Isolation) | Ja Morant (`99 控球 / HOF 脚踝终结者`) 边路清空单挑撕裂 [pos:1/2/3/4/5] |
| 20 | `ISO 5OUT 7` | 单打 (Isolation) | Kevin Durant (`97 中投 / HOF 盲区/神射手`) 五外单挑硬解 [pos:1/2/3/4/5] |
| 21 | `ISO 52 HORNS GIVE` | 单打 (Isolation) | 牛角位手递手转单打，惩罚对手换防后的矮个防线 [pos:1/2/4/5] |
| 22 | `PUNCH 45 ELBOW RIP` | 低位背身 (Post Low) | Hakeem Olajuwon (`91 勾手 / 85 后仰`) 肘区转低位单打 [pos:1/2/3/4/5] |
| 23 | `PUNCH 54 ELBOW` | 低位背身 (Post Low) | Hakeem / Kevin Durant 高低位背身联动 (`POST_HIGH_LOW`) [pos:1/2/3/4/5] |
| 24 | `HIGH 15 CLEAR` | 高位背身 (Post High) | Alperen Sengun (`84 传球 / Gold 策应者`) 高位清空发牌 [pos:1/3/4/5] |
| 25 | `CUT 15 HORNS ALLEY` | 切入 (Cutter) | 牛角空切空接，释放 Morant (`88 扣篮`) / Capela 空中终结 [pos:1/2/4/5] |
| 26 | `CUT 5 GIVE ALLEY` | 切入 (Cutter) | 五号位高位分球后反跑空接，惩治过度追防射手的防线 [pos:1/2/3/4/5] |
| 27 | `GIVE 42 HORNS FIST` | 手递手 (Handoff) | 牛角手递手直转挡拆，无缝连接 KD 与 Morant 双核攻击 [pos:1/2/4/5] |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 62 DRAG` | 外弹三分 (Pick & Fade 3PT) | 替补早攻拖曳挡拆外弹，释放 Clark Norris / Vernon Maxwell [pos:1/2/3/4/5] |
| 31 | `QUICK 13 FLARE` | 三分 (3PT) | Vernon Maxwell (`87 3PT`) / Al Elliott (`94 3PT`) 外弹三分 [pos:1/2/3/4/5] |
| 32 | `QUICK 4 HAMMER` | 三分 (3PT) | 替补弱侧锤子底角三分，惩罚对 Sengun 低位包夹 [pos:1/2/3/4/5] |
| 33 | `FIST 15 ANGLE` | 挡拆 (Pick & Roll) | Sengun / Otis Thorpe 替补斜角挡拆顺下与短接应 [pos:1/2/3/4/5] |
| 34 | `FIST 25 QUICK 2` | 挡拆选项 (P&R Option) | 替补双卫接应快速高位挡拆，简化阅读保持火力 [pos:1/2/3/4/5] |
| 35 | `GIVE 43 SERIES` | 手递手 (Handoff) | Alperen Sengun (`Gold Dimer`) 连续手递手衔接替补切入 [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 [pos:1/2/3/4/5] |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 [pos:1/2/3/4/5] |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 [pos:1/2/3/4/5] |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 [pos:1/2/5] |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 FIST END` | 末段关键球 (Endgame) | Ja Morant (`99 控球`) 末段清空借掩护直杀或分球绝杀 |
| 51 | `ISO 1 GO END` | 末段关键球 (Endgame) | Kevin Durant (`97 中投 / HOF 关键射手`) 边路单挑无解干拔 |
| 52 | `FIST 5 END` | 末段关键球 (Endgame) | Morant + Hakeem / KD 读秒双核挡拆，兼顾顺下与外弹 |
| 53 | `QUICK 12 END` | 末段关键球 (Endgame) | Bogdan Bogdanovic (`88 3PT`) / KD 末段绕掩护接球三分 |
| 54 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | KD 肘区面框发牌，阅读包夹选择自攻或弱侧切入 |
| 55 | `PUNCH 14 SLIP END` | 末段关键球 (Endgame) | Hakeem Olajuwon 假低位背身滑切绝杀，防对手提前换防 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 15 5OUT SPREAD`（外弹三分 (Pick & Fade 3PT)）
2. `FIST 14 SIDE STS`（外弹三分 (Pick & Fade 3PT)）
3. `FIST 5OUT 9`（挡拆 (Pick & Roll)）
4. `FIST 5 SHORT ROLL`（挡拆 (Pick & Roll)）
5. `QUICK 12 STS`（三分 (3PT)）
6. `QUICK 12 HAMMER`（三分 (3PT)）
7. `ISO 1 GO SIDE`（单打 (Isolation)）
8. `PUNCH 45 ELBOW RIP`（低位背身 (Post Low)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Ja Morant** | PG | `4 (P&R Handler)` | `1 (Isolation)` | `14 (3 PT)` | `11 (Cutter)` | `True` | `12`（C1核心极高挡拆与突破阅读自由度） |
| **Steve Harris** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `82`（双能首发分卫高纪律接应与二次进攻） |
| **Bogdan Bogdanovic** | SF | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `88`（顶级无球炮台严格绕掩护跑三分战术） |
| **Kevin Durant** | PF | `14 (3 PT)` | `1 (Isolation)` | `8 (Post Low)` | `4 (P&R Handler)` | `True` | `16`（C2创造者核心中远距离错位单打与外弹自由发挥） |
| **Hakeem Olajuwon** | C | `8 (Post Low)` | `7 (P&R Roll Man)` | `9 (Post High)` | `13 (Handoff Pass)` | `False` | `68`（C3内线轴心兼顾低位强打与短顺下掩护） |
| **Marcus Smart** | PG/SG | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `4 (P&R Handler)` | `False` | `84`（PoA防守铁闸高纪律底角埋伏与空切） |
| **Alperen Sengun** | C/PF | `9 (Post High)` | `13 (Handoff Pass)` | `8 (Post Low)` | `7 (P&R Roll Man)` | `True` | `58`（替补高位策应枢纽串联手递手与内线终结） |
| **Vernon Maxwell** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `4 (P&R Handler)` | `11 (Cutter)` | `True` | `84`（替补微波炉射手高纪律跑外线战术） |
| **Otis Thorpe** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `0 (None)` | `False` | `84`（前场篮板苦力专职顺下吃饼与补篮） |
| **Buck Johnson** | SF | `11 (Cutter)` | `14 (3 PT)` | `7 (P&R Roll Man)` | `0 (None)` | `False` | `76`（运动型侧翼主攻空切反跑与转换终结） |
| **Clark Norris** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `0 (None)` | `True` | `76`（替补奇兵控卫推快攻与借掩护急停） |
| **Clint Capela** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `13 (Handoff Pass)` | `0 (None)` | `False` | `86`（纯护框吃饼中锋严禁拉出投射） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，锁定 **Ja Morant** `34 分钟`、**Kevin Durant** `34 分钟`、**Hakeem Olajuwon** `32 分钟`；
   - 常规轮换控制在 9–10 人（Smart `24m`, Sengun `22m`, Bogdan `30m`, Harris `26m`, Maxwell/Thorpe `14–16m`），确保主力攻防统治力。
2. **无形资产逆向求解边界**：
   - 首发五人 + Marcus Smart + Alperen Sengun 无形资产设定在 `78–96` 区间确保优先轮换；
   - 边缘深替补（Anthony Bowie, Wayne Williamson, Tim McCormick, Al Elliott）无形资产压制至 `28–44`，防止轮换稀释。
