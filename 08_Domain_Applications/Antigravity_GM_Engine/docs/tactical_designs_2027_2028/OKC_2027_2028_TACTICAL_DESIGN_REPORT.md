# 俄克拉荷马雷霆 (OKC) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `25` (`Thunder Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Norman Benson**（影响力评分 `124.07`，`3PT 98 / 中投 92 / 突破上篮 96 / 外防 99 / 横移 99 / 抢断 98 / 速度 99 / 弹跳 98 / 控球 86`，持有 HOF `底角专家`、`盗球者`、`挤过掩护`、`无球烦人精`、`永动机` 及 Gold `接球投篮`、`死亡缠绕`、`拦截者`、`滑行终结者` 共 20 枚徽章），联盟断层级别的攻防一体外线统治者。
* **第二核心与二号发动机**：**Rok Pavic**（影响力评分 `120.31`，`3PT 92 / 中投 89 / 近投 95 / 上篮 94 / 外防 99 / 横移 99 / 抢断 95 / 速度 98 / 加速 99 / 持球速度 85 / 控球 81 / 传球视野 81`，持有 HOF `盗球者`、`挤过掩护`、`永动机` 及 7 枚 Gold 防守/终结徽章共 18 枚徽章），与 Benson 组成令全联盟窒息的双 99 外防超级外线组合。
* **第三核心与强硬锋线**：**Xavier McDaniel**（影响力评分 `90.31`，`中投 92 / 上篮 93 / 近投 89 / 突扣 81 / 3PT 74 / 外防 77 / 内防 75 / 后板 78 / 速度 84`，持有 Gold `无畏终结者`、`拼抢专家`），在双核撕扯空间后扮演强硬终结与中距离硬解尖兵。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Nate McMillan**（`92.35`，`外防 87 / 抢断 93 / 控球 83 / 传球 80 / 3PT 71`，HOF `盗球者` + Gold `死亡缠绕/拼抢专家`，专注控场串联与外线抢断）
  - 首发 SG: **Rok Pavic**
  - 首发 SF: **Norman Benson**
  - 首发 PF: **Xavier McDaniel**
  - 首发 C: **Michael Cage**（`74.33`，`前板 94 / 后板 94 / 内防 84 / 力量 89 / 近投 86`，Gold `补篮之王/卡位大师/篮板痴汉/抢位专家/拼抢专家`，纯粹禁区护框与前场篮板机器）
* **主要轮换席深度 (Key Rotation)**：替补席拥有全能锋线大闸 **Derrick McKey**（`87.68`，`外防 92 / 横移 89 / 中投 93 / 上篮 92 / 3PT 79`）、**Alex Caruso**（`86.32`，`80 3PT / 80 外防 / 78 抢断`）、**Dana Barros**（`80.14`，`85 3PT / 80 中投`）、**Terrence Rhodes**（`78.95`，`82 3PT / 98 速度 / 79 外防`）、**Shawn Kemp**（`64.70`，`86 突扣 / 87 原地扣篮`，Gold `空接终结者/隔扣达人/无限起飞`）、**Jarrell Falls**（`99 原扣 / 87 突扣 / 74 3PT`）、**Isaiah Hartenstein**（`88 盖帽 / 84/83 篮板`）与 **Olden Polynice**（`98/95 篮板 / 86 内防 / 85 盖帽`）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`LOCKDOWN_PACE_SPACE_TURNOVER_TRANSITION` | **BPTI 机制底座**：`R2-P-PERIMETER_LOCK_PACE_SPACE`（`SPREAD_PICK_AND_ROLL` + `MOTION_READ_REACT` + `TRANSITION` + `BOARDS_BALANCE`）
* **主建队路线**：**【历史级外线窒息锁防 + 五外反击三分风暴】依托 Norman Benson（`99 外防 / 98 抢断 / 98 3PT`）、Rok Pavic（`99 外防 / 95 抢断 / 92 3PT`）、Nate McMillan（`87 外防 / 93 抢断`）、Derrick McKey（`92 外防`）与 Alex Caruso（`80 外防`）构建五门外围抢断铁闸，疯狂制造对手失误并推起 `98–99 速度` 转换快攻；半场进攻全面采用五外 (`5-Out`) 站位与底角锤子/空切战术，由 Michael Cage / Olden Polynice / Shawn Kemp 掌控前场篮板二次机会**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:8 / PICK_AND_ROLL:4 / PICK_AND_POP:4 / P&R_OPTION:3 / ISOLATION:3 / CUTTING:3 / HANDOFF:2 / POST_ATTACK:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 2` — **Get Shooters Open (为射手跑位)** | `POE_Offense_2 = 9 (Shoot At Will)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 72`（甜蜜点 `[70, 76]`），`Tempo: 66–72`，`BenchDepth: 9`，`BenchUtilization: 65`，`ZoneUsage: 5`，`HelpDefense: 40`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：常规首发中 **Norman Benson**（`98 3PT`）与 **Rok Pavic**（`92 3PT`）提供联盟顶级的超强外线引力，配合 McDaniel（`74 3PT`）与 McMillan（`71 3PT`）定点惩罚；而在换上 **Derrick McKey**（`79 3PT`）或 **Alex Caruso**（`80 3PT`）的衔接/收官阵中，外线更可达到 4 名高质量射手同场。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12，含槽位 38 `FLOPPY`) + 挡拆外弹三分 (Cat 4) 数量：**16 / 38**（`5 个 Cat 4` + `11 个 Cat 12`）。
  - 占比得分：**42.1%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核验，大幅超过 `Pace & Space` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于 `_KB_CANDIDATES_INDEX.json` 与实机 UI 可装配战术池（`in_ui_playbook_pool == true`），专属于雷霆五外体系与反击空接，与同组他队零重叠。

1. **Norman Benson（C1 第一核心专属战术池，5 个）**：
   - `FIST 5OUT 5` *(挡拆外弹三分)*：五外高位挡拆外弹，充分发挥 Benson `98 3PT` 的超远射程。
   - `QUICK 12 HAMMER SNAP` *(三分)*：弱侧底角锤子三分，直接激活 `HOF 底角专家`。
   - `ISO 5OUT 5` *(单打)*：五外清出单挑走廊，利用 `96 上篮 / 99 速度` 硬解。
   - `FIST 15 WEDGE REJECT` *(挡拆)*：拒绝掩护直接反切暴走，击穿过度追防外线的防线。
   - `CUT 15 HOOK ALLEY` *(切入)*：利用 `98 弹跳` 与对手过度贴防空切袭筐。
2. **Rok Pavic（C2 第二核心专属战术池，4 个）**：
   - `FIST 5OUT 12` *(挡拆)*：五外持球挡拆顺下，释放 Pavic `94 上篮 / 95 近投`。
   - `QUICK 52 PIN` *(三分)*：大个下沉掩护兜出，精准喂球 `92 3PT` 急停。
   - `ISO 5OUT 2` *(单打)*：双核错位轮流单打，避免单一持球消耗。
   - `GIVE 5OUT 6` *(手递手)*：五外高位手递手持续转移，寻找最优错位。
3. **Xavier McDaniel & Michael Cage（锋线/内线轴专属战术池，4 个）**：
   - `PUNCH 5OUT 2` *(低位背身)*：McDaniel (`92 中投 / 93 上篮`) 五外低位错位单吃。
   - `FIST 25 SLIP 5OUT` *(挡拆)*：Cage / McDaniel 假掩护滑切吃饼顺下。
   - `CUT 5 ALLEY` *(切入)*：配合内线无球空切接应。
   - `FIST 21 SPREAD` *(挡拆)*：Nate McMillan (`80 传球`) 串联双核的高效五外挡拆。
4. **Derrick McKey / Alex Caruso / Dana Barros / Shawn Kemp（替补核心池，3 个，装配入 Bench 槽）**：
   - `QUICK 12 SLIP` *(三分)*：Dana Barros (`85 3PT`) / Alex Caruso (`80 3PT`) 滑切掩护三分。
   - `FIST 5 SIDE HIGH` *(挡拆)*：Shawn Kemp (`Gold 空接终结者 / 隔扣达人`) 边路高位挡拆顺下暴扣。
   - `CUT 14 ALLEY` *(切入)*：Shawn Kemp / Nelson Schultz 替补席空中空接爆破。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: McMillan + Pavic + Benson + McDaniel + Cage)**：
   - **核心优势面**：五人外防与拼抢极度强硬（McMillan + Pavic + Benson 三锁压迫外线，McDaniel + Cage 守住锋线与篮板），逼迫失误后直接由双 99 速度发动机反击终结。
   - **联动战术**：`FIST 5OUT 5`、`FIST 5OUT 12`、`QUICK 12 HAMMER SNAP`、`PUNCH 5OUT 2`、`CUT 5 ALLEY`。
2. **阵容 B：五外全能衔接阵 (Staggered: Caruso/McMillan + Pavic + Benson + McKey + Jarrell Falls/Cage)**：
   - **核心优势面**：换上 **Derrick McKey**（`92 外防 / 79 3PT`）与 **Alex Caruso**（`80 3PT / 80 外防`），外线防守压迫丝毫不降，同时空间提升至 4 射 1 内，解放 Benson 与 Pavic 突破走廊。
   - **联动战术**：`FIST 13 WIDE`、`QUICK 53 ANGLE`、`FIST 15 WEDGE REJECT`、`GIVE 5OUT 6`、`ISO 5OUT 5`。
3. **阵容 C：纯替补空接射手阵 (Bench Unit: Caruso + Barros + Rhodes + McKey + Kemp/Hartenstein/Polynice)**：
   - **核心优势面**：Caruso + McKey + Terrence Rhodes（`98 速度 / 82 3PT / 79 外防`）保护外围，掩护 **Dana Barros**（`85 3PT`）开火，内线由 **Shawn Kemp**（`86 突扣 / 87 原地扣篮`）搭档 Hartenstein（`88 盖帽`）或 Polynice（`98/95 篮板`）护框吃饼。
   - **联动战术**：`FIST 4 OUT STS`、`QUICK 12 SLIP`、`FIST 5 SIDE HIGH`、`CUT 14 ALLEY`、`GIVE 5OUT 3`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Caruso/McMillan + Pavic + Benson + McKey + McDaniel/Cage)**：
   - **核心优势面**：在需要极致进攻空间与全换防时用 **Caruso + Pavic + Benson + McKey + McDaniel**（五人外防 `77–99` 且全员具备三分威胁）；若对手派上重型双塔则保留 **Michael Cage**（`94/94 篮板 / 84 内防`）守住后场篮板。
   - **联动战术**：`QUICK 12 END`、`ISO 1 END`、`ISO 1 GO END`、`FIST 5 END`、`PUNCH 32 FIST END`、`HIGH 4 PINCH END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Limit Perimeter / No Threes (限制外线三分)` → `Protect The Paint (护筐保护禁区)` → `Run In Transition (抢断/篮板后极速反击)`。
* **`HelpDefense` 协防强度**：设定为 **`40`**，全队核心外围防守人（Benson `99` / Pavic `99` / McKey `92` / McMillan `87` / Caruso `80`）均无需大量协防即可单点锁死对手，保持 **`40`** 低协防值严防对手外线三分空位。
* **`ZoneUsage` 联防使用率**：保持在 **`5`**，全力施展高强度人盯人压迫与抢断反击，仅在 Dana Barros (`56 外防`) 或低防内线同时登场时微调使用。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：禁止后卫无序堆叠，严控深度低外防替补（Polynice/Hartenstein/Schultz/Avery Johnson）与纯攻弱守球员时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Norman Benson + Rok Pavic + Nate McMillan + Alex Caruso + Dana Barros | Benson 主打 SF (`34m`)，Pavic 打 SG/PG (`33m`)，McMillan (`24m`) 与 Caruso (`22m`) 交替领防并错开时间，Barros 严格控在 `<= 12–14m`，Avery Johnson 仅限垃圾时间 (`0–2m`) |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Isaiah Hartenstein (`40 外防`) / Henry Cardinal (`43 外防`) / Nelson Schultz (`46 外防`) / Jarrell Falls (`49 外防`) / Dana Barros (`56 外防`) / Avery Johnson (`26 外防`) | 以上球员全部严格压制在 `<= 12–14m`（Hartenstein/Polynice 仅负责衔接段护框约 `10–12m`），决胜阶段只留 Benson/Pavic/McKey/Caruso/McDaniel/Cage |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Norman Benson (`98 3PT`) / Rok Pavic (`92 3PT`) | Benson `34m`、Pavic `33m` 吃满全场最高开火权，配合 McKey (`24m`, `79 3PT`) 与 Caruso (`22m`, `80 3PT`) 确保外线拉空 |

---

## 4. 68 槽战术手册终极装填清单

> 全部常规与替补主战术 100% 精确对齐 `_KB_CANDIDATES_INDEX.json` 与 `native_plays_complete_catalog_v1.json`（`in_ui_playbook_pool == true`）。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 5OUT 5` | 外弹三分 (Pick & Fade 3PT) | Norman Benson / Rok Pavic 五外挡拆外弹三分，拉开禁区走廊 [pos:1/2/3/4/5] |
| 1 | `FIST 5OUT 11` | 外弹三分 (Pick & Fade 3PT) | 五外高位双卫联动挡拆外弹三分，惩罚对手收缩协防 [pos:1/2/3/4/5] |
| 2 | `FIST 13 WIDE` | 外弹三分 (Pick & Fade 3PT) | 宽站位一三号位挡拆外弹三分，释放 Benson (`98 3PT`) [pos:1/2/3/5] |
| 3 | `FIST 15 WEDGE SLIP` | 外弹三分 (Pick & Fade 3PT) | 楔形掩护假顺下外弹三分，利用防守轮转时差 [pos:1/2/3/4/5] |
| 4 | `QUICK 12 HAMMER SNAP` | 三分 (3PT) | 快节奏强侧突分联动弱侧底角锤子三分，释放 `HOF 底角专家` [pos:1/2/3/4/5] |
| 5 | `QUICK 52 PIN` | 三分 (3PT) | 大个下沉掩护接球三分，为 Pavic (`92 3PT`) / Barros 创造空位 [pos:1/2/3/4/5] |
| 6 | `QUICK 53 ANGLE` | 三分 (3PT) | 斜角无球掩护三分，最大化 Derrick McKey / Terrence Rhodes 空间 [pos:1/2/3/4/5] |
| 7 | `QUICK 2 SLIP 15` | 三分 (3PT) | 假掩护滑切牵制防线后外线反跑三分 [pos:1/2/3/4/5] |
| 8 | `QUICK FLOPPY DBL` | 三分 (3PT) | 双底线连续无球掩护三分，保证双神射接球投篮频率 [pos:1/2/3/4/5] |
| 9 | `QUICK 3 TOP TRI` | 三分 (3PT) | 弧顶三角掩护三分，连线三号位外线冷箭 [pos:2/4] |
| 10 | `QUICK 13 WEAK` | 三分 (3PT) | 弱侧悄然掩护三分，制裁过度关注持球人的防守 [pos:1/2/3/4/5] |
| 11 | `QUICK 21` | 三分 (3PT) | 双卫简洁高速无球掩护三分，推高回合效率 [pos:1/2/4/5] |
| 12 | `FIST 5OUT 12` | 挡拆 (Pick & Roll) | Rok Pavic (`94 上篮 / 85 持球速度`) 五外持球挡拆突破顺下 [pos:1/2/3/4] |
| 13 | `FIST 25 SLIP 5OUT` | 挡拆 (Pick & Roll) | 五外假掩护直接顺下吃饼，释放 Xavier McDaniel / Michael Cage [pos:1/2/3/4/5] |
| 14 | `FIST 21 SPREAD` | 挡拆 (Pick & Roll) | Nate McMillan (`80 传球`) 串联双神射拉开空间的流畅挡拆 [pos:1/2/3/4/5] |
| 15 | `FIST 15 WEDGE REJECT` | 挡拆 (Pick & Roll) | 拒绝掩护反方向直线突破，发挥 Benson / Pavic `99 速度` 爆发 [pos:1/2/3/4/5] |
| 16 | `FIST 5 SPREAD` | 挡拆选项 (P&R Option) | 五号位五外高位挡拆选项，兼顾短顺下与外传底角 [pos:1/2/3/5] |
| 17 | `FIST 5OUT 4` | 挡拆选项 (P&R Option) | 四号位外拉接应挡拆选项，防止内线堵塞突破路线 [pos:1/2/3/4/5] |
| 18 | `FIST 15 SPREAD 4 LIFT` | 挡拆选项 (P&R Option) | 四号位上提接应五外挡拆选项，惩治强侧包夹 [pos:1/3/4/5] |
| 19 | `ISO 5OUT 5` | 单打 (Isolation) | Norman Benson (`98 3PT / 96 上篮 / 86 控球`) 五外单挑硬解 [pos:1/2/3/4/5] |
| 20 | `ISO 5OUT 2` | 单打 (Isolation) | Rok Pavic (`95 近投 / 94 上篮 / 89 中投`) 五外错位单打 [pos:1/2/3/4/5] |
| 21 | `ISO 1 SWING` | 单打 (Isolation) | 转换衔接快速边路单打，惩罚未落位防线 [pos:1/2/3/4/5] |
| 22 | `PUNCH 5OUT 2` | 低位背身 (Post Low) | Xavier McDaniel (`92 中投 / 93 上篮 / 89 近投`) 五外低位错位惩罚 [pos:1/2/3/4] |
| 23 | `CUT 5 ALLEY` | 切入 (Cutter) | 五号位弧顶发牌或反向空切空接，配合 Kemp / Cage [pos:1/2/4/5] |
| 24 | `CUT 15 HOOK ALLEY` | 切入 (Cutter) | 钩手掩护反跑空接，释放 Benson (`78 突扣 / 98 弹跳`) 袭筐 [pos:1/2/3/4/5] |
| 25 | `CUT SLICE 42 ALLEY` | 切入 (Cutter) | 斜切背掩护空接，惩罚对手外线贴防 Benson / Pavic 过度 [pos:1/2/3/5] |
| 26 | `GIVE 5OUT 6` | 手递手 (Handoff) | 五外手递手持续流转，避免持球核心体能消耗 [pos:1/2/3/4/5] |
| 27 | `GIVE 52 5OUT` | 手递手 (Handoff) | 五二号位五外手递手急停投篮，瞬间触发 `CatchAndShoot` [pos:1/2/4/5] |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 4 OUT STS` | 外弹三分 (Pick & Fade 3PT) | 替补四外连环下掩护挡拆外弹三分，释放 Jarrell Falls (`74 3PT`) / Barros [pos:1/2/3/4/5] |
| 31 | `QUICK 12 SLIP` | 三分 (3PT) | Dana Barros (`85 3PT`) / Alex Caruso (`80 3PT`) 滑切掩护三分 [pos:1/2/3/4/5] |
| 32 | `QUICK 4 RIP 3 DBL` | 三分 (3PT) | 替补背掩护接双层无球掩护，为 Terrence Rhodes (`82 3PT`) 造机会 [pos:1/2/3/4/5] |
| 33 | `FIST 5 SIDE HIGH` | 挡拆 (Pick & Roll) | Shawn Kemp (`86 突扣 / 87 原地扣篮 / Gold 空接终结者`) 边路挡拆暴扣 [pos:1/2/3/4/5] |
| 34 | `CUT 14 ALLEY` | 切入 (Cutter) | 替补反跑空接战术，发挥 Shawn Kemp / Nelson Schultz (`96 突扣`) 弹跳 [pos:1/2/3/4/5] |
| 35 | `GIVE 5OUT 3` | 手递手 (Handoff) | Alex Caruso (`74 传球`) 高位五外手递手衔接替补射手 [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 [pos:1/2/3/4/5] |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 [pos:1/2/3/4/5] |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 [pos:1/2/3/4/5] |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 [pos:1/2/5] |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `QUICK 12 END` | 末段关键球 (Endgame) | Norman Benson (`98 3PT / HOF 底角专家`) 末段绕掩护三分绝杀 |
| 51 | `ISO 1 END` | 末段关键球 (Endgame) | Norman Benson (`99 速度 / 96 上篮`) 末段五外清空单挑终结 |
| 52 | `ISO 1 GO END` | 末段关键球 (Endgame) | Rok Pavic (`95 近投 / 92 3PT`) 边路直杀单打 |
| 53 | `FIST 5 END` | 末段关键球 (Endgame) | Pavic/Benson + Cage/McDaniel 读秒高位挡拆 |
| 54 | `PUNCH 32 FIST END` | 末段关键球 (Endgame) | Xavier McDaniel 假低位背身吸引协防后转外线三分 |
| 55 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | 肘区策应面框阅读，为双核创造切入或空位三分窗口 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 5OUT 5`（外弹三分 (Pick & Fade 3PT)）
2. `FIST 5OUT 12`（挡拆 (Pick & Roll)）
3. `QUICK 12 HAMMER SNAP`（三分 (3PT)）
4. `QUICK 53 ANGLE`（三分 (3PT)）
5. `ISO 5OUT 5`（单打 (Isolation)）
6. `CUT 5 ALLEY`（切入 (Cutter)）
7. `GIVE 5OUT 6`（手递手 (Handoff)）
8. `FIST 15 WEDGE REJECT`（挡拆 (Pick & Roll)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Nate McMillan** | PG | `4 (P&R Handler)` | `12 (Handoff Rec)` | `11 (Cutter)` | `14 (3 PT)` | `True` | `74`（首发控场大锁专职发牌、逼抢抢断与稳健推进） |
| **Rok Pavic** | SG/PG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `11 (Cutter)` | `True` | `16`（C2攻防双核自由支配挡拆撕裂与三分终结） |
| **Norman Benson** | SF/SG | `14 (3 PT)` | `1 (Isolation)` | `11 (Cutter)` | `4 (P&R Handler)` | `True` | `14`（C1外线毁灭核三威胁与无球/持球三分最高自由度） |
| **Xavier McDaniel** | PF/SF | `11 (Cutter)` | `8 (Post Low)` | `14 (3 PT)` | `1 (Isolation)` | `False` | `62`（C3铁血锋线兼顾空切暴扣、中投单吃与前场拼抢） |
| **Michael Cage** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `86`（首发篮板护框蓝领严控拉出外线，专职吃饼卡位） |
| **Derrick McKey** | SF/PF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `84`（替补/摇摆3&D铁闸高纪律切入与定点投射） |
| **Alex Caruso** | PG/SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `4 (P&R Handler)` | `True` | `84`（外线第一替补大锁高纪律串联与空位三分） |
| **Dana Barros** | PG/SG | `14 (3 PT)` | `12 (Handoff Rec)` | `0 (None)` | `0 (None)` | `False` | `88`（纯正微波炉三分炮台严格跑无球绕掩护战术） |
| **Terrence Rhodes** | SG/SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `76`（高速反击侧翼兼顾外线追身三分与空切暴扣） |
| **Shawn Kemp** | PF | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `72`（替补空接飞人主攻挡拆顺下暴扣与补篮） |
| **Jarrell Falls** | PF/C | `7 (P&R Roll Man)` | `14 (3 PT)` | `11 (Cutter)` | `0 (None)` | `False` | `78`（空间顺下双能内线兼顾外弹三分与篮下暴扣） |
| **Olden Polynice** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `86`（替补纯护框篮板中锋高纪律掩护顺下） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，锁定 **Norman Benson** `34 分钟`、**Rok Pavic** `33 分钟`、**Xavier McDaniel** `28 分钟`；
   - **Nate McMillan** `24m`、**Derrick McKey** `24m`、**Michael Cage** `24m`、**Alex Caruso** `22m`、**Terrence Rhodes / Dana Barros / Shawn Kemp / Olden Polynice** 各 `12–14m`，组成铁血 9–10 人快打旋风轮换。
2. **无形资产逆向求解边界**：
   - 主力五人 + McKey + Caruso 无形资产设定在 `78–96`；
   - 边缘替补及低防轮换（Avery Johnson `28.83 评分`, Nelson Schultz, Connor Shepard, Henry Cardinal, Isaiah Hartenstein）无形资产严格压制至 `20–40`（Avery Johnson 压至最低 `20`），防止被系统 AI 调入常规轮换。
