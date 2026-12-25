# 费城 76 人 (PHI) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `0` (`76ers Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Anfernee Simons**（Impact `120.6`，全队最高战术牵引力），拥有 98 三分 / 92 中投 / 96 控球 / 98 加速 / 89 突破扣篮与 13 枚 HOF-Gold 徽章（`CornerSpecialist` HOF、`StopAndGo` HOF、`SlipperyOffball` HOF、`Chef`/`LimitlessSpotUp`/`Sniper`/`StopAndPop`/`BailOut` Gold），是费城五外挡拆与无球跑位射手的头号起爆点。
* **第二核心与二号终结点**：**Jaylen Brown**（Impact `116.75`，攻防一体侧翼核心），具备 93 中投 / 88 三分 / 89 突破上篮 / 82 突破扣篮 / 83 外线防守与 44 枚徽章（`ProTouch`/`QuickFirstStep`/`GreenMachine` Gold，`Clamps`/`FearlessFinisher`/`FadeAce` Silver），承担强侧三威胁攻坚、转换终结与外线主防。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Tyrese Maxey**
  - 首发 SG: **Anfernee Simons**
  - 首发 SF: **Jaylen Brown**
  - 首发 PF: **Charles Barkley**
  - 首发 C: **Joel Embiid**
* **主要轮换席深度 (Key Rotation)**：包含 Johnny Dawkins, Hersey Hawkins, Kay Felder, Justin Cartwright, Kenton Edelin, Ron Anderson, Ray Hall 等功能轮换球员。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PACE_AND_SPACE_SPREAD_PNR` | **BPTI 机制底座**：`SPREAD_PICK_AND_ROLL` + `MOTION_READ_REACT` + `TRANSITION_EARLY_OFFENSE`（辅以 `POST_HIGH_LOW` 错位单点惩罚）
* **主建队路线**：**【空间五外挡拆 + 无球射手移动引擎】以 Anfernee Simons 与 Tyrese Maxey（双 95+ 三分、95+ 控球）发起五外高位挡拆，联动 Jaylen Brown 弱侧强攻与 Joel Embiid（76 三分 / Gold 接球投篮 / HOF 绿灯投篮机器）外弹拉空，释放 Charles Barkley（98 前后板 / 94 近投 / 14 枚 HOF-Gold）短顺下发牌与二次冲抢碾压**。
* **知识库 10 维连续配额 (38 UI 战术槽分配)**：`OFFSCREEN_SHOT(Cat 12):11 / PICK_AND_POP(Cat 4):5 / PICK_AND_ROLL(Cat 2/5):7 / HANDOFF(Cat 10):4 / CUTTING(Cat 9):4 / HIGH_POST_HUB(Cat 7):2 / POST_ATTACK(Cat 6):1 / ISOLATION(Cat 1):2 / SPLIT_CONNECTION(Cat 12):2`（全手册共 12 条 Cat 12 三分 + 5 条 Cat 4 外弹三分 = 17/38）。
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻)** | `POE_Offense_2 = 2 (Get Shooters Open 为射手创造空间)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 18 (FLOW) → 16 (WARRIORS)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 73`（甜蜜点 `[70, 76]`），`Tempo: 64–70`，`BenchDepth: 9`，`BenchUtilization: 62`，`ZoneUsage: 12`，`HelpDefense: 48`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名有效三分射手（3PT 能力值 ≥ 78：Anfernee Simons `98`、Tyrese Maxey `95`、Jaylen Brown `88`），同时 **Joel Embiid**（3PT `76` + Gold `CatchAndShoot` / `SetShooter` + HOF `GreenMachine`）具备可靠外弹惩罚能力，仅 Charles Barkley（3PT `64` / 中投 `85`）承担顺下与内线终结职责。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**17 / 38**（常规槽 10+4=14 条 + 替补槽 2+1=3 条）。
  - 占比得分：**44.7%**（按原生目录核算）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS (`Pace & Space` 要求 ≥ 14/38 即 ≥ 36.8%，本队实测 17/38 = 44.7%)】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），全部名称精确对齐 `_KB_CANDIDATES_INDEX.json`。

1. **Anfernee Simons（C1 第一核心专属战术池，5 个）**：
   - `QUICK 12 STS` *(三分)*：连环下掩护兜出，最大化 Simons HOF `SlipperyOffball` 与 98 三分的接球急停威胁。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子战术，激活 Simons HOF `CornerSpecialist` 底角绝杀火力。
   - `QUICK 12 DOWN ELEVATOR` *(三分)*：双人电梯门关门掩护，强行撕开紧贴追防创造弧顶干拔三分窗口。
   - `FIST 25 SLIP 5OUT` *(挡拆)*：五外空间假掩护滑切挡拆，利用 Simons 98 加速与 89 扣篮直杀篮下或分球。
   - `ISO 5OUT 5` *(单打)*：五外清空单挑点名，充分发挥 Simons 96 控球、Gold `AnkleBreaker` 与 `Chef` 射程。
2. **Jaylen Brown（C2 第二核心专属战术池，4 个）**：
   - `QUICK 13 FLARE` *(三分)*：弱侧反掩护外弹三分，奖励 Brown 88 三分与 Gold `GreenMachine` 连中手感。
   - `GIVE ELBOW 43` *(手递手)*：肘区前锋手递手连线，借 Barkley 高球商发牌直接中距离急停（93 中投）或强突攻筐。
   - `FIST 15 FLARE` *(挡拆)*：持球挡拆联动弱侧外弹，迫使防守二选一后打穿第二线。
   - `ISO 1 SPREAD` *(单打)*：四外拉开单打撕裂，利用 Brown 89 上篮与强壮体格造杀伤或分球底角。
3. **Tyrese Maxey / Charles Barkley / Joel Embiid（首发协同战术池，4 个）**：
   - `FIST 15 POP` *(挡拆外弹三分)*：Maxey 持球挡拆联动 Embiid 弧顶外弹三分，直接惩罚对手内线沉退。
   - `FIST 5 SHORT ROLL` *(挡拆)*：Simons/Maxey 遭夹击时 Barkley 短顺下罚球线接应 4v3，释放 Barkley 81 传球智商与 `ProTouch` 抛投。
   - `HIGH 5OUT` *(高位背身/策应)*：五外清空肘区由 Embiid（94 中投 / 88 勾手 / Gold `PostPlaymaker`）发起高低位单打或分球。
   - `CUT 15 HORNS ALLEY` *(切入)*：牛角位假掩护空切空接，释放 Barkley（84 突扣）、Brown（82 突扣）与 Simons（89 突扣）篮下终结。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Maxey / Simons / Brown / Barkley / Embiid)**：
   - **核心优势面**：双 95+ 三分持球核拉满半场引力，Embiid 外弹拉开内线，Barkley 统治前后场篮板与二次冲击。
   - **联动战术**：`QUICK 12 STS`、`FIST 15 POP`、`FIST 5 SHORT ROLL`、`GIVE 52 5OUT`、`CUT 15 HORNS ALLEY`。
2. **阵容 B：衔接段阵 (Dawkins / Hawkins / Brown / Barkley / Embiid)**：
   - **核心优势面**：Johnny Dawkins（91 控球 / 85 传球 / Gold `Dimer` / 83 外防）稳定控场，Hersey Hawkins（88 三分 / Gold `CatchAndShoot` & `CornerSpecialist`）定点抽射，保底双核中轴火力。
   - **联动战术**：`HIGH 15 CLEAR`、`QUICK 4 HAMMER`、`GIVE ELBOW 43`、`PUNCH 5OUT`、`FIST 14 POP CNR`。
3. **阵容 C：纯替补提速阵 (Dawkins / Felder / Hawkins / Cartwright / Edelin or Hall)**：
   - **核心优势面**：Cartwright（99 速度 / 99 扣篮）与 Felder（95 三分 / 94 加速）推快攻转换；半场落位以 Edelin/Hall（99 前后板 / 90 原地扣 / 87-90 盖帽）强力顺下护框。
   - **联动战术**：`FIST 25 QUICK 2`、`GIVE 53 FIST JOKER`、`CUT 15 HOOK ALLEY`、`FIST 1 POP`、`QUICK 4 HAMMER`。
4. **阵容 D：决胜关键时刻收官阵 (Maxey / Simons / Brown / Barkley / Embiid)**：
   - **核心优势面**：全员终结无明显短板，五外抗换防体系配合双持球点与内线双柱强吃错位，稳守后场篮板。
   - **联动战术**：`FIST 5 END`、`ISO 1 FIST END`、`ISO 1 GO END`、`QUICK 12 END`、`HIGH 4 PINCH END`、`PUNCH 14 SLIP END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter Shots (限制外线三分)` → `Play Conservative / Stay Home (稳健盯防保护犯规与底角)`。
* **`HelpDefense` 协防强度**：设定为 **`48`**，利用 Embiid（92 内防）、Barkley（87 内防）及替补 Edelin/Hall（87/90 盖帽）居中护筐，同时避免过度协防放空底角三分。
* **`ZoneUsage` 联防使用率**：设定为 **`12`**，仅在衔接段或保护 Simons（67 外防）/ Felder（65 外防）体能与对位时短暂切换联防。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严控后场多卫踩踏与外防漏洞球员出场上限，确保核心射手与双内线轴心出场时长。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Tyrese Maxey + Anfernee Simons + Dawkins/Felder | 主控 Maxey 31–33m、分卫 Simons 33–35m，替补双卫 Dawkins/Hawkins/Felder 严格错峰分配至 `<= 30m` |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Kay Felder (65 外防), Brook Erickson (52 外防/58 横移), Celso Silva (56 外防) | Kay Felder 严格限时 `<= 16–18m` 专打衔接段火力冲刺；高大内线外扩错位由 2-3 联防或低位协防兜底 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Anfernee Simons (98 3PT), Tyrese Maxey (95 3PT), Jaylen Brown (88 3PT) | 保障首发三杆高炮台全员 `>= 31m` 吃满主力时段，维持场上持久五外牵制力 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐 `_KB_CANDIDATES_INDEX.json` 与 `native_plays_complete_catalog_v1.json`（`in_ui_playbook_pool == true`）。  
> **容量结构**：常规主力槽（0–27，共 28 条）+ 替补槽（30–39，共 10 条）= **38 条 UI 可见主战术**；末段槽 6 条；收藏槽 8 条。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `QUICK 12 STS` | 三分 (3PT) | Simons/Maxey 连环无球下掩护兜出三分 [pos:1/2/3/4/5] |
| 1 | `QUICK 12 HAMMER` | 三分 (3PT) | Simons 弱侧底角锤子三分（最大化 HOF 底角专家） [pos:1/2/3/4/5] |
| 2 | `QUICK 12 DOWN ELEVATOR` | 三分 (3PT) | Simons/Hawkins 双人电梯门无球三分 [pos:1/2/3/4/5] |
| 3 | `QUICK 5OUT` | 三分 (3PT) | 五外展开三分起手，清空禁区 [pos:1/2/3/4] |
| 4 | `QUICK 5OUT 2` | 三分 (3PT) | 五外二次转移三分，惩罚换防延迟 [pos:1/2/3/4] |
| 5 | `QUICK 2 CHEST FLARE` | 三分 (3PT) | 弧顶接球衔接反掩护外弹三分 [pos:1/2/3/4/5] |
| 6 | `QUICK 3 RIP 5OUT` | 三分 (3PT) | 五外背掩护假切外弹三分，兼顾 Brown 反切 [pos:1/2/3/4/5] |
| 7 | `QUICK 13 FLARE` | 三分 (3PT) | Maxey 与 Jaylen Brown 双向外弹三分 [pos:1/2/3/4/5] |
| 8 | `QUICK 15 HAMMER` | 三分 (3PT) | 1-5 挡拆联动弱侧底角锤子三分 [pos:1/2/3/4/5] |
| 9 | `QUICK 2 SPLIT FIST` | 三分 (3PT) | 无球交叉掩护转挡拆三分，串联外线双枪 [pos:1/2/4] |
| 10 | `FIST 15 POP` | 外弹三分 (Pick & Fade 3PT) | Maxey/Simons 挡拆配 Embiid (76 3PT) 弧顶外弹 [pos:1/2/3/4/5] |
| 11 | `FIST 14 POP CNR` | 外弹三分 (Pick & Fade 3PT) | 1-4 挡拆联动弱侧底角外弹三分 [pos:1/2/3/4/5] |
| 12 | `FIST 5 SLIP` | 外弹三分 (Pick & Fade 3PT) | 假掩护滑切外弹三分，破解激进延阻 [pos:1/2/3/4/5] |
| 13 | `FIST 4 OUT SHORT` | 外弹三分 (Pick & Fade 3PT) | 四外一内短顺下与外弹三分联动 [pos:1/2/3/4/5] |
| 14 | `FIST 5 SHORT ROLL` | 挡拆 (Pick & Roll) | Barkley/Embiid 罚球线短顺下 4v3 二次策应 [pos:1/2/3/4/5] |
| 15 | `FIST 25 SLIP 5OUT` | 挡拆 (Pick & Roll) | 五外拉开 2-5 滑切挡拆，Simons/Brown 攻筐 [pos:1/2/3/4/5] |
| 16 | `FIST 15 DOWN SPREAD` | 挡拆 (Pick & Roll) | 下掩护衔接空间 1-5 挡拆，撕裂护框 [pos:1/3/4/5] |
| 17 | `FIST 5 SHORT 4 CNR` | 挡拆选项 (P&R Option) | 短顺下联动 4 号位切入与底角射手 [pos:1/3/4/5] |
| 18 | `FIST 15 FLARE` | 挡拆 (Pick & Roll) | 1-5 挡拆牵制弱侧外弹掩护双威胁 [pos:1/2/3/4/5] |
| 19 | `GIVE 52 5OUT` | 手递手 (Handoff) | Embiid/Barkley 五外弧顶手递手交球 Simons/Brown [pos:1/2/4/5] |
| 20 | `GIVE ELBOW 43` | 手递手 (Handoff) | Barkley 肘区手递手串联 Brown 急停中投或顺切 [pos:1/2/3/4/5] |
| 21 | `GIVE WARRIOR FIST` | 手递手 (Handoff) | 连续手递手无缝转挡拆，制造防守轮转混乱 [pos:1/2/3/4/5] |
| 22 | `CUT 15 HORNS ALLEY` | 切入 (Cutter) | 牛角位 1-5 空切空接，释放 Simons/Barkley 暴扣 [pos:1/2/4/5] |
| 23 | `CUT 5 GIVE ALLEY` | 切入 (Cutter) | 5 号位策应传切空接，惩罚外线过度贴防 [pos:1/2/3/4/5] |
| 24 | `HIGH 5OUT` | 高位背身 (Post High) | 五外高位肘区清空，Embiid 中距离面筐单打或分球 [pos:1/2/3/4/5] |
| 25 | `PUNCH 5OUT` | 低位背身 (Post Low) | 五外低位错位单打，Barkley/Embiid 碾压小个换防 [pos:1/2/3/4] |
| 26 | `ISO 5OUT 5` | 单打 (Isolation) | 五外空间拉开单打点名，Simons/Brown 强吃错位 [pos:1/2/3/4/5] |
| 27 | `ISO 1 SPREAD` | 单打 (Isolation) | 空间拉开持球单挑，制造犯规或突分底角 [pos:1/2/4/5] |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `QUICK 4 HAMMER` | 三分 (3PT) | 为 Hersey Hawkins / Kay Felder 定制的替补弱侧底角三分 |
| 31 | `FIST 1 POP` | 外弹三分 (Pick & Fade 3PT) | Johnny Dawkins 挡拆联动 Brook Erickson/空间锋线外弹三分 |
| 32 | `FIST 25 QUICK 2` | 挡拆选项 (P&R Option) | 简洁高效替补挡拆，释放 Justin Cartwright 99 速度与扣篮 |
| 33 | `GIVE 53 FIST JOKER` | 手递手 (Handoff) | 高位手递手转挡拆，绕开 Edelin/Hall 无射程短板转为顺下掩护 |
| 34 | `CUT 15 HOOK ALLEY` | 切入 (Cutter) | 为 Kenton Edelin (Gold 空接/90 原地扣) 与 Ray Hall 定制底线吃饼 |
| 35 | `HIGH 15 CLEAR` | 高位背身 (Post High) | 衔接段单核心 (Barkley 或 Embiid) 带替补高位清空发起 |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `FIST 5 END` | 挡拆战术 (Pick & Roll) | 关键时刻 Simons/Maxey 高位挡拆攻坚终结 |
| 51 | `ISO 1 FIST END` | 单打 (Isolation) | 假挡拆清空由 Simons/Brown 一对一硬解 |
| 52 | `ISO 1 GO END` | 单打 (Isolation) | 决胜读秒快速弧顶单打与突分选择 |
| 53 | `QUICK 12 END` | 中投 (Mid-Range) | 最后一攻双掩护兜出为 Simons/Brown 创造急停投射 |
| 54 | `HIGH 4 PINCH END` | 高位背身 (Post High) | Barkley 肘区接应手递手或强攻内线造杀伤 |
| 55 | `PUNCH 14 SLIP END` | 低位背身 (Post Low) | 假背身掩护滑切篮下偷袭两分或强吃错位 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `QUICK 12 STS`（三分 (3PT)）
2. `QUICK 12 HAMMER`（三分 (3PT)）
3. `QUICK 12 DOWN ELEVATOR`（三分 (3PT)）
4. `FIST 15 POP`（外弹三分 (Pick & Fade 3PT)）
5. `FIST 5 SHORT ROLL`（挡拆 (Pick & Roll)）
6. `GIVE 52 5OUT`（手递手 (Handoff)）
7. `CUT 15 HORNS ALLEY`（切入 (Cutter)）
8. `ISO 5OUT 5`（单打 (Isolation)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 合法 PlayType 枚举 `0..14`（**`14 = 3 PT`，彻底杜绝无效的 `15`**）；前两槽主用，后两槽辅助，且 `战术纪律建议` 与 `PHI_tendencies_99.json` 索引 `78` 精确对齐。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Anfernee Simons** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `12`（C1 核心自由发挥与阅读终结） |
| **Jaylen Brown** | SF | `3 (Iso Wing)` | `14 (3 PT)` | `4 (P&R Handler)` | `11 (Cutter)` | `True` | `16`（C2 持球侧翼核心高自由度） |
| **Tyrese Maxey** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `1 (Isolation)` | `True` | `16`（主控发动机挡拆与三分自主阅读） |
| **Charles Barkley** | PF | `8 (Post Low)` | `7 (P&R Roll Man)` | `13 (Handoff Pass)` | `11 (Cutter)` | `True` | `18`（内线支柱顺下/背身与发牌自主权） |
| **Joel Embiid** | C | `9 (Post High)` | `8 (Post Low)` | `14 (3 PT)` | `13 (Handoff Pass)` | `True` | `25`（高低位策应与外弹拉开节奏） |
| **Johnny Dawkins** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `24`（替补主控稳健传导） |
| **Hersey Hawkins** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（无球射手严格跑位执行战术） |
| **Kay Felder** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `0 (None)` | `True` | `26`（替补微波炉持球投射） |
| **Justin Cartwright** | SF | `11 (Cutter)` | `6 (P&R Wing)` | `14 (3 PT)` | `0 (None)` | `False` | `55`（转换与空切终结者） |
| **Kenton Edelin** | PF | `7 (P&R Roll Man)` | `11 (Cutter)` | `13 (Handoff Pass)` | `0 (None)` | `False` | `85`（吃饼护框蓝领严格执行掩护顺下） |
| **Ron Anderson** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `84`（角色侧翼严格执行空间站位） |
| **Ray Hall** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `86`（纯护框内线严格执行顺下与卡位） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Anfernee Simons** 出场 **33–35 分钟**、第二核心 **Jaylen Brown** 出场 **32–34 分钟**、主控 **Tyrese Maxey** 出场 **31–33 分钟**，**Charles Barkley** 与 **Joel Embiid** 各稳定在 **30–32 分钟**；
   - 替补轮换深度严格锁定为 **9 人**（主力 5 人 + Dawkins, Hawkins, Cartwright, Edelin/Hall 轮转，Felder 视手感限时 12–16 分钟），避免 12 人大均摊稀释三核外线统治力与双内线护框连续性。
2. **无形资产逆向求解边界**：
   - 核心首发（Tyrese Maxey, Anfernee Simons, Jaylen Brown, Charles Barkley, Joel Embiid）无形资产设定在 `84–96` 之间以锁定首发与终结时段；
   - 主要替补功能拼图（Johnny Dawkins, Hersey Hawkins, Justin Cartwright, Kenton Edelin, Ray Hall）无形资产维持在 `60–75` 支撑合理 9 人轮换；
   - 外防弱环与边缘深替补（Kay Felder 外防 65、Celso Silva、Kent Day、Brook Erickson）无形资产压制至 `28–45`，防止模拟 AI 过度分配出场时间引发防守端崩盘。
