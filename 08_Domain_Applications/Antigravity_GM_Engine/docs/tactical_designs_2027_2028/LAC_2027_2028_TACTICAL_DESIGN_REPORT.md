# 洛杉矶快船 (LAC) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `5` (`Clippers Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Darius Garland**（影响力评分 `114.65`，`3PT 87 / 中投 85 / 突破上篮 90 / 控球 89 / 持球速度 85 / 传球精准度 82 / 传球智商 89 / 投篮智商 95`，持有 Gold `第一步大师(QuickFirstStep)`、`关键射手(ClutchShooter)`、`急停投篮(StopAndPop)`、`场上指挥官(FloorGeneral)` 及 21 枚银/铜持球组织徽章），是联盟顶级的三威胁持球挡拆发动机与外线拉扯核心。
* **第二核心与无球超级射手**：**Marshall Davis**（影响力评分 `101.14`，`3PT 96 / 中投 98 / 突破上篮 89 / 速度 99 / 加速 94 / 弹跳 88 / 外防 75 / 投篮智商 83`，持有 HOF `接球投篮(CatchAndShoot)`、`底角专家(CornerSpecialist)` 及 Gold `高难度投篮(DifficultShots)`、`无球缠绕(OffBallPest)`、`神射手(Deadeye)`），具备历史级无球跑位速度与底角/绕掩护接球三分威慑力。
* **第三核心与外线铁闸**：**Ron Harper**（影响力评分 `99.58`，`外防 99 / 抢断 88 / 横移 83 / 控球 84 / 突破上篮 78 / 中投 76 / 3PT 64 / 造犯规 62`，持有 Gold `死亡缠绕(Clamps)`、`盗球大师(PickPocket)`、`无畏终结者(FearlessFinisher)`、`永动机(TirelessDefender)`），担任全队第一领防锁链与副持球反击推进点。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Darius Garland**（核心持球挡拆与投射发动机）
  - 首发 SG: **Marshall Davis**（96 3PT / 98 中投无球跑位神射终结点）
  - 首发 SF: **Ron Harper**（99 外防 / 88 抢断外围领防大闸兼副组织点）
  - 首发 PF: **Aaron Gordon**（影响力 `88.34`，`原地扣篮 86 / 突破扣篮 86 / 弹跳 81 / 外防 81 / 内防 73 / 3PT 69 / 前板 70`，持有 Gold `空中接力终结者(LobCityFinisher)`、`隔扣大师(Posterizer)`、`起飞(LimitlessTakeoff)`、`无畏终结者`、`对抗终结(GraceUnderPressure)`、`RiseUp`，专职空接顺下切入与锋线换防）
  - 首发 C: **Benoit Benjamin**（影响力 `94.22`，`内防 94 / 盖帽 88 / 前板 86 / 后板 90 / 力量 98 / 中投 93 / 近投 90 / 勾手 87 / 背身后仰 79 / 3PT 70`，持有 HOF `低位防守大师(PostLockdown)` 及 Gold `卡位大师(Box)`、`背打惩罚者(BackdownPunisher)`、`RiseUp`，作为内线护筐中枢与挡拆外弹中投/高低位策应支柱）
* **主要轮换席深度 (Key Rotation)**：包含 **Winston Garland**（`87.77`, `3PT 86 / 中投 82 / 控球 85 / 传球精准度 87 / 外防 87`，优质双向双能替补后卫）、**Ken Norman**（`81.04`, `中投 95 / 近投 93 / 突破上篮 90 / 背身后仰 80 / 3PT 73`，第六人高效锋线得分手）、**Chris Childs**（`80.21`, `外防 96 / 横移 91 / 抢断 76 / 内防 74 / 控球 74 / 3PT 71`，高强度外线防守工兵）、**Gene Reed**（`74.22`, `3PT 85 / 中投 90 / 速度 90`，`Deadeye / SlipperyOffball` 替补空间炮台）、**Isaiah Stewart**（`73.23`, `3PT 80 / 中投 84 / 近投 94 / 盖帽 82 / 前板 82 / 后板 84`，Gold `巨人杀手`、`拼命三郎` 空间护筐内线），以及情景备选 **Danny Manning**（`76.15`, `勾手 84 / 后仰 84 / 盖帽 76 / 前板 81 / 后板 84` 低位护筐替补大个）与 **Joe Wolf**（`70.33`, `3PT 78 / 后板 92` 空间四号位）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PACE_SPACE_PNR_SNIPER_WING_STOPPER` | **BPTI 机制底座**：`R2-P-SPREAD_PNR_MOVEMENT_SHOOTER_RIM_ANCHOR`（`SPREAD_PICK_AND_ROLL` + `SPACING` + `MOTION_READ_REACT` + `DEFENSE_FIRST_RIM_PROTECTION`）
* **主建队路线**：**【加兰持球挡拆发动机 + 马歇尔·戴维斯无球神射牵制 + 哈珀/戈登/本杰明防守冲筐轴】以 Darius Garland (`89 控球 / 87 3PT / 89 传球智商`) 持球挡拆撕裂防线，搭配 Marshall Davis (`96 3PT / HOF 接球投篮与底角专家`) 与替补群 Winston Garland (`86 3PT`)、Gene Reed (`85 3PT`)、Isaiah Stewart (`80 3PT`) 构筑四外空间牵制网；内线由 Aaron Gordon (`86 突破扣篮 / Gold 空接终结者`) 切入空接暴扣与 Benoit Benjamin (`93 中投 / 94 内防 / 88 盖帽`) 护筐抢板及中远外弹策应，辅以 Ron Harper (`99 外防 / 88 抢断`) 与 Chris Childs (`96 外防`) 组成全联盟顶尖外线领防锁链**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:8 / PICK_AND_POP:5 / PICK_AND_ROLL:5 / ISOLATION:3 / CUTTING:3 / HANDOFF:2 / HIGH_POST_HUB:1 / POST_ATTACK:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻)** | `POE_Offense_2 = 8 (Neutral Offense Tempo)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`5 (FOUR_OUT) → 21 (PACE) → 16 (WARRIORS) → 18 (FLOW)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 73`（甜蜜点 `[70, 76]`），`Tempo: 64–70`，`BenchDepth: 9 / BenchUtilization: 62`，`ZoneUsage: 8 / HelpDefense: 44`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **射手结构评估**：全队主力与轮换共有 **6 名高效率三分点（3PT ≥ 78）**：**Marshall Davis (`96`)、Darius Garland (`87`)、Winston Garland (`86`)、Gene Reed (`85`)、Isaiah Stewart (`80`)、Joe Wolf (`78`)**，另有 Ken Norman (`73`)、Chris Childs (`71`)、Benoit Benjamin (`70 / 93 中投`) 与 Aaron Gordon (`69`) 具备底角惩罚与顺下威慑力。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12，共 10 条) + 挡拆外弹三分 (Cat 4，共 6 条) 数量：**16 / 38**。
  - 占比得分：**42.1%**（按原生目录 `native_plays_complete_catalog_v1.json` 与 `_KB_CANDIDATES_INDEX.json` 逐槽核算，高于 `Pace & Space` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 核验词条。

1. **Darius Garland（C1 第一核心专属战术池，5 个）**：
   - `FIST 5 SIDE HIGH` *(挡拆)*：边线高位挡拆，发挥 Garland `89 控球 / 89 传球智商` 与 Gold `第一步大师/急停投篮` 喂饼顺下扣将 Aaron Gordon (`86 扣篮`) 或中路强突终结 (`90 上篮`)。
   - `FIST 21 POP` *(挡拆外弹三分)*：双侧挡拆外弹，配合 Benoit Benjamin / Isaiah Stewart 拉开弧顶投射与持球人撤步三分。
   - `FIST 64 STS` *(挡拆选项)*：连环双向掩护挡拆，迫使对手大延误或换防后由 Garland 读取空位。
   - `ISO 12` *(单打)*：一二号位弧顶/侧翼清空单挑，惩罚换防错位大个。
   - `QUICK 12 STS` *(三分)*：双控卫/后场连续手递手与掩护，直接给 Garland 制造持球抢投或绕掩护三分窗口。
2. **Marshall Davis（C2 第二核心专属战术池，4 个）**：
   - `QUICK 14 SERIES` *(三分)*：1-4 高位连续兜出跑位，最大化释放 Davis `96 3PT / 99 速度 / HOF 接球投篮`。
   - `QUICK 4 AI DOWN` *(三分)*：艾弗森横切接底线下掩护兜出，直击 Davis `HOF 底角专家` 与 `Gold 神射手` 甜点区。
   - `QUICK 32 BOX FLARE` *(三分)*：盒子落位弱侧外弹掩护，利用 `99 速度` 甩开追防完成零干扰接球跳投。
   - `QUICK 5OUT FLOPPY` *(三分)*：五外底线双侧兜出，为 Davis 创造底角或侧翼全空位接球三分。
3. **Ron Harper / Aaron Gordon / Benoit Benjamin（C3 与首发功能轴专属战术池，4 个）**：
   - `CUT FLY ALLEY` *(切入)*：弱侧空切空接配合，专为 Aaron Gordon (`Gold 空中接力终结者/隔扣大师`) 打造。
   - `ISO 3` *(单打)*：Ron Harper (`84 控球 / 78 上篮`) 或 Ken Norman (`95 中投`) 强侧错位突破/背身冲击。
   - `GIVE 52 FIST` *(手递手)*：Benoit Benjamin (`93 中投`) 高位弧顶手递手衔接二次挡拆，降低单一持球消耗。
   - `HIGH 15 WIDE` *(高位背身)*：Benjamin / Norman 肘区高位策应拉开四外空间，接应反切与弱侧三分。
4. **替补火力组（Winston Garland / Gene Reed / Isaiah Stewart / Danny Manning，装配入 Bench 槽）**：
   - `FIST 2 QUICK` *(挡拆选项)*：Winston Garland (`85 控球 / 87 传球`) / Chris Childs 简洁高效发起替补挡拆。
   - `QUICK KNICKS 3` *(三分)*：激活 Gene Reed (`85 3PT`) 与 Winston Garland (`86 3PT`) 替补连环三分火力。
   - `FIST 12 POP` *(挡拆外弹三分)*：替补挡拆后由 Isaiah Stewart (`80 3PT`) 或 Joe Wolf (`78 3PT`) 外弹射三分。
   - `CUT LOOP 42 DIVE` *(切入)*：替补席空切顺下暴扣，服务 Aaron Gordon 衔接段或 Isaiah Jackson / Danny Manning。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: D. Garland + M. Davis + R. Harper + A. Gordon + B. Benjamin)**：
   - **核心优势面**：Garland 持球牵制 + Davis 无球 96 三分拉满空间，Harper 99 外防锁死对手箭头人物，Gordon 86 扣篮纵深空接威胁与 Benjamin 94 内防/98 力量护筐稳固禁区。
   - **联动战术**：`FIST 5 SIDE HIGH`、`QUICK 14 SERIES`、`QUICK 4 AI DOWN`、`FIST 21 POP`、`CUT FLY ALLEY`。
2. **阵容 B：衔接段阵 (Staggered: D. Garland/W. Garland + M. Davis/G. Reed + K. Norman + A. Gordon + I. Stewart)**：
   - **核心优势面**：保留 Garland 或 Davis 其一搭档空间五号位 Isaiah Stewart (`80 3PT / 82 盖帽`) 与中投杀手 Ken Norman (`95 中投`)，打出极致四外一内/五外空间与高速转换。
   - **联动战术**：`FIST 15 POP`、`FIST 14 POP CNR`、`QUICK 32 BOX FLARE`、`GIVE 5OUT 2`、`HIGH 15 WIDE`。
3. **阵容 C：纯替补压迫阵 (Bench Unit: W. Garland + C. Childs/G. Reed + K. Norman + D. Manning/J. Wolf + I. Stewart)**：
   - **核心优势面**：Winston Garland (`87 外防 / 86 3PT`) + Chris Childs (`96 外防 / 91 横移`) 维持外线高压撕咬，Gene Reed (`85 3PT`) 与 Isaiah Stewart (`80 3PT`) 保持空间，Ken Norman / Danny Manning 惩治对方替补错位。
   - **联动战术**：`FIST 2 QUICK`、`QUICK KNICKS 3`、`FIST 12 POP`、`GIVE 32 ANGLE`、`PUNCH POINT`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: D. Garland + M. Davis + R. Harper + A. Gordon + B. Benjamin/I. Stewart)**：
   - **核心优势面**：若需极致的护筐与中距离终结留用 Benoit Benjamin (`94 内防 / 93 中投`)；若面对五小拉空且需外线五射换防，可由 Isaiah Stewart (`80 3PT / 82 盖帽`) 或 Winston Garland (`87 外防 / 86 3PT`) 替换出战；关键球由 Darius Garland 挡拆或单打起手，配 Marshall Davis 弱侧诱饵三分。
   - **联动战术**：`QUICK 12 END`、`FIST 5 END`、`ISO 1 GO END`、`ISO 1 FIST END`、`ISO 1 END`、`HIGH 4 PINCH END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`13 (PROTECT_PAINT 护筐保护禁区)` → `15 (LIMIT_PERIMETER_SHOTS 限制外线三分)` → `19 (CRASH_DEFENSIVE_BOARDS 保护后场篮板)`。
* **`HelpDefense` 协防强度**：推荐设定在 **`44`**（目标区间 `40–48`），由 Ron Harper (`99 外防`)、Chris Childs (`96 外防`)、Winston Garland (`87 外防`) 与 Aaron Gordon (`81 外防`) 主导单防追防，配合 Benoit Benjamin (`94 内防 / 88 盖帽`) 与 Isaiah Stewart (`82 盖帽`) 沉退护筐，防止过度协防漏底角三分。
* **`ZoneUsage` 联防使用率**：保持在 **`8`**（目标区间 `5–12`），主走人盯人与局部锋线换防；当 Darius Garland (`pdef 72`) 与 Gene Reed (`pdef 61`) 或 Joe Wolf (`pdef 51`) 同时在场时允许短时局部联防掩护单防短板。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严控多后卫拥挤踩踏，防守漏洞球员严格限时与隐藏，保障核心射手群出场底线。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Darius Garland + Marshall Davis + Winston Garland + Chris Childs + Gene Reed | 首发控卫 Darius Garland `33–34m`，首发分卫 Marshall Davis `31–32m`；Ron Harper 固定顶至 SF 吃 `28–30m`；替补双卫 Winston Garland `18–20m` 与 Chris Childs/Gene Reed 按对位合计 `10–12m`（部分时段摇摆至 3 号位），David Felder / Gary Grant 严禁挤占常规双卫时间 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | David Felder (`pdef 36 / lq 53`) / Joe Wolf (`pdef 51 / lq 53`) / Isaiah Stewart (`pdef 53 / lq 54`) / Gary Grant (`27 OVR`) | David Felder (`<= 6m` 或 DNP) 与 Gary Grant (`0m` DNP) 彻底移出常规轮换；Joe Wolf 严格限时 `<= 14m`；Isaiah Stewart (`16–18m`) 与 Benoit Benjamin (`28–30m`, `pdef 59` 但 `idef 94 / blk 88`) 严格执行禁区沉退保护，严禁外扩换防对方小后卫 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Darius Garland (`87 3PT`) / Marshall Davis (`96 3PT`) | 确保核心双外线火力 Darius Garland (`33–34m`) 与 Marshall Davis (`31–32m`) 出场稳定达标，替补端 Winston Garland (`86 3PT`, `18–20m`) 与 Gene Reed (`85 3PT`, `10–14m`) 延续全时段空间火力 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json` 与 `_KB_CANDIDATES_INDEX.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `QUICK 14 SERIES` | 三分 (3PT) | Davis / Garland 1-4 高位联动无球掩护兜出三分 [pos:1/2/3/4/5] |
| 1 | `QUICK 4 AI DOWN` | 三分 (3PT) | Davis / Reed 艾弗森横切接下掩护兜出三分 [pos:1/2/3/4/5] |
| 2 | `QUICK 32 BOX FLARE` | 三分 (3PT) | Davis / W. Garland 盒子站位外弹掩护接球三分 [pos:1/2/3/4/5] |
| 3 | `QUICK 5OUT FLOPPY` | 三分 (3PT) | 五外阵型底线双掩护兜出接球三分 [pos:1/2/3/4/5] |
| 4 | `QUICK 3 RIP 5OUT` | 三分 (3PT) | 五外拉空背掩护接侧翼三分跑位 [pos:1/2/3/4/5] |
| 5 | `QUICK HORNS SLICE` | 三分 (3PT) | 牛角起手切入后弱侧射手三分机会 [pos:1/2/4/5] |
| 6 | `QUICK 4 HAMMER` | 三分 (3PT) | 突破吸引协防配合底角 Hammer 反掩护底角三分 [pos:1/2/3/4/5] |
| 7 | `QUICK 12 STS` | 三分 (3PT) | Garland / Davis 双卫连续双向掩护三分 [pos:1/2/3/4/5] |
| 8 | `FIST 21 POP` | 外弹三分 (Pick & Fade 3PT) | Garland / Davis 双后卫掩护衔接外弹三分 [pos:1/2/3/4/5] |
| 9 | `FIST 15 POP` | 外弹三分 (Pick & Fade 3PT) | Garland 持球呼叫五号位 Benjamin / Stewart 外弹三分 [pos:1/2/3/4/5] |
| 10 | `FIST 14 POP CNR` | 外弹三分 (Pick & Fade 3PT) | 一四号位挡拆外弹配合底角射手牵制 [pos:1/2/3/4/5] |
| 11 | `FIST 15 FLAT` | 外弹三分 (Pick & Fade 3PT) | 弧顶平掩护挡拆外弹三分选项 [pos:1/2/3/4/5] |
| 12 | `FIST 4 OUT SHORT` | 外弹三分 (Pick & Fade 3PT) | 短顺下接应或外弹三分双择配合 [pos:1/2/3/4/5] |
| 13 | `FIST 5 SIDE HIGH` | 挡拆 (Pick & Roll) | 边线高位挡拆喂饼顺下 Gordon / Benjamin [pos:1/2/3/4/5] |
| 14 | `FIST 15 REV` | 挡拆 (Pick & Roll) | 弱侧转移二次反向挡拆突破分球 [pos:1/2/4/5] |
| 15 | `FIST 25 SLIP 5OUT` | 挡拆 (Pick & Roll) | 五外假掩护顺下滑切直攻篮筐 [pos:1/2/3/4/5] |
| 16 | `FIST 64 STS` | 挡拆选项 (P&R Option) | 连续双掩护挡拆选项，兼顾顺下与外拆 [pos:1/2/3/4/5] |
| 17 | `FIST 25 BASE TRI` | 挡拆选项 (P&R Option) | 底线三角站位挡拆，最大化 Garland 传球读取 [pos:1/2/3/4/5] |
| 18 | `ISO 12` | 单打 (Isolation) | Garland 弧顶/侧翼清空一对一单打错位 (`89 控球`) [pos:1/2/3/4/5] |
| 19 | `ISO 4 WING` | 单打 (Isolation) | Gordon / Norman 翼侧清空单挑终结 [pos:1/2/3/4/5] |
| 20 | `ISO 3` | 单打 (Isolation) | Harper / Norman 强侧清空三号位错位单打 [pos:1/2/3/4] |
| 21 | `CUT FLY ALLEY` | 切入 (Cutter) | 弱侧反跑空接终结，最大化 Aaron Gordon 空中威胁 [pos:1/2/3/4/5] |
| 22 | `CUT 5 ALLEY` | 切入 (Cutter) | 五号位深切空接扣篮终结 [pos:1/2/4/5] |
| 23 | `CUT SLICE 42 ALLEY` | 切入 (Cutter) | 交叉斜切顺下空接配合 Gordon / Harper 冲筐 [pos:1/2/3/5] |
| 24 | `GIVE 52 FIST` | 手递手 (Handoff) | Benjamin 弧顶手递手转侧翼挡拆二次发动 [pos:1/2/3/4/5] |
| 25 | `GIVE 5OUT 2` | 手递手 (Handoff) | 五外手递手给 Davis / Garland 接球即投或直线突破 [pos:1/2/3/4/5] |
| 26 | `HIGH 15 WIDE` | 高位背身 (Post High) | Benjamin / Norman 肘区高位策应拉开四外空间 [pos:1/2/3/4/5] |
| 27 | `PUNCH 5 DIVE` | 低位背身 (Post Low) | Benoit Benjamin (`87 勾手 / 98 力量`) 低位要球带切入 [pos:1/2/3/4/5] |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 2 QUICK` | 挡拆选项 (P&R Option) | Winston Garland / Chris Childs 替补简洁快速挡拆起手 [pos:1/2/5] |
| 31 | `QUICK KNICKS 3` | 三分 (3PT) | Gene Reed (`85 3PT`) / Winston Garland (`86 3PT`) 替补无球三分 [pos:1/2/3/4/5] |
| 32 | `FIST 12 POP` | 外弹三分 (Pick & Fade 3PT) | W. Garland 挡拆配 Isaiah Stewart (`80 3PT`) / Joe Wolf 外弹投射 [pos:1/2/3/4/5] |
| 33 | `GIVE 32 ANGLE` | 手递手 (Handoff) | 替补侧翼斜角手递手串联 Ken Norman / Gene Reed [pos:1/2/3/4/5] |
| 34 | `CUT LOOP 42 DIVE` | 切入 (Cutter) | 衔接段环绕切入顺下终结（Gordon / Jackson / Manning） [pos:1/2/3/4/5] |
| 35 | `PUNCH POINT` | 低位背身 (Post Low) | Danny Manning (`84 勾手/后仰`) / Ken Norman 替补中低位强攻 [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `QUICK 12 END` | 末段关键球 (Endgame) | Garland / Davis 关键时刻双掩护绝杀投射 |
| 51 | `FIST 5 END` | 末段关键球 (Endgame) | Darius Garland 关键时刻高位挡拆双择终结 |
| 52 | `ISO 1 GO END` | 末段关键球 (Endgame) | Garland 末段边线清空加速强突或后撤步 |
| 53 | `ISO 1 FIST END` | 末段关键球 (Endgame) | 单打起手接假挡拆点名错位防守弱环 |
| 54 | `ISO 1 END` | 末段关键球 (Endgame) | 极简全员拉开一打一终结回合 |
| 55 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | 高位肘区接应手递手+反切关键球兜底 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `QUICK 14 SERIES`（三分 (3PT)）
2. `QUICK 4 AI DOWN`（三分 (3PT)）
3. `QUICK 32 BOX FLARE`（三分 (3PT)）
4. `FIST 21 POP`（外弹三分 (Pick & Fade 3PT)）
5. `FIST 15 POP`（外弹三分 (Pick & Fade 3PT)）
6. `FIST 5 SIDE HIGH`（挡拆 (Pick & Roll)）
7. `ISO 12`（单打 (Isolation)）
8. `CUT FLY ALLEY`（切入 (Cutter)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Darius Garland** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `14`（C1核心自由发挥） |
| **Marshall Davis** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `4 (P&R Handler)` | `False` | `86`（C2无球神射严格跑战术） |
| **Ron Harper** | SF/SG | `4 (P&R Handler)` | `11 (Cutter)` | `12 (Handoff Rec)` | `1 (Isolation)` | `True` | `68`（C3外防核心兼副发起） |
| **Aaron Gordon** | PF | `11 (Cutter)` | `7 (P&R Roll Man)` | `13 (Handoff Pass)` | `14 (3 PT)` | `False` | `84`（空接终结首发严格执行） |
| **Benoit Benjamin** | C | `8 (Post Low)` | `7 (P&R Roll Man)` | `9 (Post High)` | `13 (Handoff Pass)` | `False` | `82`（护筐中枢严格执行战术） |
| **Winston Garland** | PG/SG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `84`（双向替补主控严格执行） |
| **Ken Norman** | SF/PF | `9 (Post High)` | `11 (Cutter)` | `14 (3 PT)` | `8 (Post Low)` | `False` | `82`（替补得分锋线严格执行） |
| **Chris Childs** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `86`（防守工兵控卫严格执行） |
| **Danny Manning** | PF/C | `8 (Post Low)` | `7 (P&R Roll Man)` | `9 (Post High)` | `11 (Cutter)` | `False` | `84`（替补低位护筐严格执行） |
| **Michael Young** | SF/SG | `11 (Cutter)` | `12 (Handoff Rec)` | `10 (Guard Post)` | `14 (3 PT)` | `False` | `84`（功能侧翼严格执行战术） |
| **Gene Reed** | SG/SF | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（替补定点射手严格执行） |
| **Isaiah Stewart** | C/PF | `7 (P&R Roll Man)` | `14 (3 PT)` | `13 (Handoff Pass)` | `8 (Post Low)` | `False` | `84`（空间护筐内线严格执行） |
| **Joe Wolf** | PF/C | `7 (P&R Roll Man)` | `14 (3 PT)` | `9 (Post High)` | `13 (Handoff Pass)` | `False` | `86`（替补空间大个严格执行） |
| **David Felder** | SG/PG | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `82`（边缘替补严格执行战术） |
| **Isaiah Jackson** | PF/C | `7 (P&R Roll Man)` | `11 (Cutter)` | `13 (Handoff Pass)` | `0 (None)` | `False` | `86`（吃饼护筐内线严格执行） |
| **Charles Smith** | PF/C | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `14 (3 PT)` | `False` | `86`（边缘内线严格执行战术） |
| **Gary Grant** | PG | `4 (P&R Handler)` | `12 (Handoff Rec)` | `0 (None)` | `0 (None)` | `False` | `88`（边缘替补严格执行战术） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Darius Garland** 出场 **33–34 分钟**，第二核心 **Marshall Davis** 出场 **31–32 分钟**，第三核心 **Ron Harper** 出场 **28–30 分钟**；
   - 主力五人（Darius Garland, Marshall Davis, Ron Harper, Aaron Gordon, Benoit Benjamin）+ 四名常规替补（Winston Garland, Ken Norman, Gene Reed/Chris Childs, Isaiah Stewart）组成 9 人轮换骨架，Danny Manning 按内线犯规/对位情景轮转，防止深轮换稀释双核火力。
2. **无形资产逆向求解边界**：
   - 首发五虎（Darius Garland, Marshall Davis, Ron Harper, Aaron Gordon, Benoit Benjamin）无形资产设定在 `84–96` 之间以锁定主力时段；
   - 核心替补（Winston Garland, Ken Norman, Chris Childs, Gene Reed, Isaiah Stewart）设定在 `66–76`；
   - 存在外防短板或边缘替补（Danny Manning, Michael Young, Joe Wolf, David Felder, Isaiah Jackson, Charles Smith, Gary Grant）无形资产压制至 `20–45`，促使模拟引擎自动收口其出场分钟数至安全边界。
