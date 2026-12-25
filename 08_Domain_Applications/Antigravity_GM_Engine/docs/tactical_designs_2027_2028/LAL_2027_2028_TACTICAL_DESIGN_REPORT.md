# 洛杉矶湖人 (LAL) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `13` (`Lakers Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Luka Doncic**（影响力评分 `125.08`，`3PT 87 / 中投 99 / 近投 94 / 突破上篮 98 / 控球 98 / 传球 86-93-95 / 持球速度 85 / 后板 81 / 造犯规 73 / 体能 90`，持有 HOF `职业手感`、`第一步大师`、`绿色机器`、`场上指挥官` 及 35 枚 Gold 徽章），具备联盟最顶级的五外持球挡拆牵引力、错位背身点名与全视野传球梳理能力。
* **第二核心与二号终结点**：**Collin Sexton**（影响力评分 `116.57`，`3PT 89 / 中投 85 / 近投 88 / 突破上篮 89 / 控球 92 / 传球 77 / 持球速度 87 / 速度 87 / 加速 90 / 造犯规 79`，持有 Gold `巨人杀手`、`快速反应`、`拼抢大师` 等 33 枚徽章），担任高节奏突破副攻手与外线接应终结火力点。
* **第三核心与侧翼攻坚点**：**Brandon Ingram**（影响力评分 `115.93`，`3PT 86 / 中投 96 / 近投 84 / 突破上篮 89 / 突破扣篮 80 / 背身后仰 77 / 控球 81`，持有 Gold `接球投篮`、`后仰大师`、`第一步大师`、`绿色机器`、`无球跑位` 等 30 枚徽章），提供强侧无球兜射、错位中距离干拔与第二阵容单核兜底能力。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Luka Doncic**（主控持球大核，统治弧顶挡拆与转换分配球）
  - 首发 SG: **Collin Sexton**（高速突破冲击与强弱侧接球三分副引擎）
  - 首发 SF: **Brandon Ingram**（长臂侧翼无球跑位三分与中距离错位攻坚）
  - 首发 PF: **A.C. Green**（影响力 `103.05`，`3PT 71 / 中投 78 / 外防 89 / 内防 90 / 力量 93 / 双板 91`，HOF `抢断专家/Interceptor` + 7 枚 Gold 防守篮板徽章，承担外线扫荡协防、底线卡位与四号位稳健外弹）
  - 首发 C: **Cozell McQueen**（影响力 `80.09`，`近投 96 / 原地扣篮 92 / 突破扣篮 78 / 勾手 74 / 内防 86 / 盖帽 86 / 前板 98 / 后板 97`，HOF `补篮之王`、`卡位大师`、`虫子` + Gold `空接终结者`、`长传发球`，绝对护框与双 97+ 篮板吃饼巨兽）
* **主要轮换席深度 (Key Rotation)**：
  - 第六人顶级射手 **Austin Reaves**（`99.47`, `3PT 94 / 中投 93 / 突破上篮 90 / 控球 86 / 传球 81 / 外防 78 / 造犯规 89`，Gold `接球投篮`、`无惧终结者`、`死亡之眼`、`无球跑位`）；
  - 替补护框吃饼中锋 **David Cooke**（`78.13`, `近投 95 / 原地扣篮 89 / 内防 88 / 盖帽 87 / 双板 98`，HOF `补篮之王`、`卡位大师` + Gold `空接终结者`）；
  - 替补高速射控 **Jessie Outlaw**（`77.44`, `3PT 85 / 控球 82 / 速度 88 / 加速 98 / 弹跳 93`，外防 `51` 需严格限时保护）；
  - 替补内线终结点 **Paolo Mancini**（`70.30`, `原地扣篮 96 / 突破扣篮 89 / 勾手 82 / 背身后仰 78 / 3PT 68`）；
  - 深度功能储备：**Jarred Vanderbilt**（`69.65`, 前板 `89` / 抢断 `73` / 盖帽 `74`）、**Kevon Looney**（`68.08`, 前板 `85`）、**Percy Mills**（`66.60`, 外防 `85` / 横移 `98` 专项外线铁闸）、**Steven Mayo**（`61.94`, `3PT 76 / 盖帽 99 / 后板 89 / Gold 护框精英` 空间护框五号位）、**Paul Reed**（`61.35`, 前板 `90`）、**Vlade Divac**（`58.60`）与 **Leonard Rose**（`57.63`, 速度 `97` / 弹跳 `91`）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`ALPHA_PNR_ENGINE` | **BPTI 机制底座**：`R1-P-PNR_PRE2021`（`SPREAD_PICK_AND_ROLL` + `MOTION_READ_REACT` + `ISOLATION_MIDRANGE_CREATION`）
* **主建队路线**：**【持球大核五外挡拆 + 双侧翼炮台】以 Luka Doncic 顶级持球挡拆（BPTI: R1-P-PNR_PRE2021）为第一引擎，搭配 Collin Sexton（`89 3PT`）、Brandon Ingram（`86 3PT`）与第六人 Austin Reaves（`94 3PT`）构成三点高威胁外线空间，由 A.C. Green（`89 外防 / 90 内防`）扫荡全场地、Cozell McQueen 与 David Cooke 轮番担任垂直顺下吃饼与双 98 前场篮板轰炸轴心**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:8 / PICK_AND_ROLL:6 / PICK_AND_POP:5 / ISOLATION:3 / CUTTING:2 / HANDOFF:2 / HIGH_POST_HUB:1 / POST_ATTACK:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻)** | `POE_Offense_2 = 8 (Neutral Offense Tempo)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 24 (SEVEN_SECONDS) → 16 (WARRIORS)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 74`（甜蜜点 `[70, 76]`），`Tempo: 62–70`，`BenchDepth: 9`，`BenchUtilization: 60`，`ZoneUsage: 8`，`HelpDefense: 50`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名高威胁三分射手（3PT 能力值 ≥ 78：Luka Doncic `87`、Collin Sexton `89`、Brandon Ingram `86`），搭配 A.C. Green（`71 3PT / 78 中投`）与纯吃饼护框中锋 Cozell McQueen（`25 3PT / 92 原地扣篮 / 98 前板`），替补核心 Austin Reaves（`94 3PT`）与 Jessie Outlaw（`85 3PT`）衔接段进一步拉高外线火力。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**17 / 38**（Regular 8×Cat12 + 5×Cat4，Bench 30–35 2×Cat12 + 1×Cat4，Bench 36–39 1×Cat12 `FLOPPY`）。
  - 占比得分：**44.7%**（按原生目录 `native_plays_complete_catalog_v1.json` 与 `_KB_CANDIDATES_INDEX.json` 逐槽核算，远超 `Pace & Space` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 核验词条。

1. **Luka Doncic（C1 第一核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：高位五外展开挡拆，拉空禁区走廊，适配 Doncic `98 控球 / 99 中投 / 87 3PT` 的节奏急停、顺下喂饼或弱侧三分分球。
   - `FIST 15 HORNS STS` *(挡拆)*：牛角站位连环掩护起手转中路挡拆，迫使对手大个换防后由 Doncic 小打大。
   - `FIST 14 STS DOWN` *(挡拆选项)*：挡拆起手接弱侧下掩护，同时创造 Doncic 弧顶干拔与 Ingram/Sexton 无球三分窗口。
   - `ISO 1 SPREAD` *(单打)*：五外清空一侧单挑，充分发挥 Doncic 39 枚 HOF/Gold 徽章的单兵解题能力。
   - `PUNCH HORNS SLICE` *(低位背身)*：利用 Doncic `81 力量` 与 `HOF 职业手感` 落低位点名矮小后卫。
2. **Collin Sexton（C2 第二核心专属战术池，4 个）**：
   - `QUICK 12 STS` *(三分)*：连环无球掩护兜出，专打 Sexton `89 3PT` 与 Reaves `94 3PT` 高效接球投篮。
   - `QUICK 12 HAMMER` *(三分)*：Doncic 强侧突破吸引协防后直传弱侧底角锤子三分，最大化 Sexton 定点威胁。
   - `FIST 15 SLIP` *(挡拆)*：假掩护直接滑切顺下，利用 Sexton `87 速度 / 90 加速` 撕裂换防。
   - `GIVE 23 PISTOL` *(手递手)*：边线手枪战术推进，Sexton 与大个高速手递手直接攻筐或急停投射。
3. **Brandon Ingram & Austin Reaves（C3 与第六人衔接核心战术池，3 个）**：
   - `QUICK 13 FLARE` *(三分)*：外弹掩护接球跳投三分，释放 Reaves (`94 3PT`) 与 Ingram (`86 3PT`) 顶级接投火力。
   - `FIST 12 POP 2` *(挡拆外弹三分)*：替补双枪 Reaves/Outlaw 与 A.C. Green/Steven Mayo 的外弹挡拆。
   - `QUICK 12 DOWN ELEVATOR` *(三分)*：电梯门双人关门掩护，专为 Reaves/Ingram 创造大空位弧顶三分。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: Doncic + Sexton + Ingram + Green + McQueen)**：
   - **核心优势面**：三核心全能持球投射 + A.C. Green 全场扫荡（`89 外防 / 90 内防`）+ McQueen 双 97+ 篮板与 `92 原地扣篮` 垂直终结。
   - **联动战术**：`FIST 15 5OUT SPREAD`、`FIST 15 HORNS STS`、`QUICK 12 STS`、`GIVE 23 PISTOL`、`CUT 15 HORNS ALLEY`。
2. **阵容 B：单核错峰衔接阵 (Staggered: Doncic/Sexton + Reaves + Ingram + Green/Mancini + Cooke)**：
   - **核心优势面**：单持球大核搭配 Austin Reaves (`94 3PT`) 与 David Cooke (`95 近投 / 98 双板 / 87 盖帽`)，外围射程不降反升，内线护框连续不断档。
   - **联动战术**：`FIST 14 STS DOWN`、`QUICK 13 FLARE`、`FIST 15 REV`、`GIVE 53 FIST`、`HIGH 5OUT`。
3. **阵容 C：纯替补提速阵 (Bench Unit: Outlaw + Reaves + Mills/Rose + Mancini/Vanderbilt + Cooke/Mayo)**：
   - **核心优势面**：Outlaw (`88 速度 / 98 加速 / 85 3PT`) 与 Reaves (`94 3PT`) 领衔提速早攻，搭配 Percy Mills (`85 外防 / 98 横移`) 弥补 Outlaw 外防短板，Cooke/Mayo 镇守禁区。
   - **联动战术**：`QUICK 12 DOWN ELEVATOR`、`FIST 12 POP 2`、`FIST 15 REV`、`CUT 15 HOOK ALLEY`、`FLOPPY`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Doncic + Sexton + Reaves + Ingram + Green/McQueen)**：
   - **核心优势面**：空间极端拉满（Doncic/Sexton/Reaves/Ingram 四点 86–94 3PT），兼具 A.C. Green 换防与 McQueen 决胜前板保护；关键回合交由 Doncic 与 Sexton 错位点名及高位挡拆硬解。
   - **联动战术**：`ISO 1 END`、`ISO 1 FIST END`、`FIST 5 END`、`HIGH 4 PINCH END`、`PUNCH 14 SLIP END`、`QUICK LAST SECOND "3"`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：设定为 **`50`**（推荐区间 `45–55`），由 A.C. Green（`HOF 抢断专家 / 90 内防`）与 McQueen/Cooke（`86–87 盖帽`）承接突破协防，同时避免外线过度收缩漏掉底角三分。
* **`ZoneUsage` 联防使用率**：保持在 **`8`**（推荐区间 `5–12`），首发阶段人盯人为主，仅当 Sexton (`63 外防`) + Outlaw (`51 外防`) 或 Mancini (`47 外防`) 同时在场时短暂切换 2-3 联防隐藏单防短板。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁后卫时间踩踏，单防漏洞球员严格限时与隐藏，保障核心外线射手底线出场时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Luka Doncic + Collin Sexton + Austin Reaves + Jessie Outlaw | 首发 Doncic 34m + Sexton 32m；第六人 Reaves 24m（主吃 SG/锋卫摇摆交替时段）；替补控卫 Outlaw 严格压至 `<= 6–12m`（仅衔接轮休时段），防止 4 名后卫时间挤压踩踏 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Collin Sexton (`pdef 63` 需保护) / Jessie Outlaw (`pdef 51`) / Paolo Mancini (`pdef 47`) / Steven Mayo (`pdef 44`) / Paul Reed (`pdef 47`) | Outlaw/Mancini/Mayo/Reed 出场严格限制 `<= 18m`（或 `<= 14m`），且必须与 A.C. Green (`89 外防`)、Percy Mills (`85 外防 / 98 横移`) 或 Cooke/McQueen 同场；Sexton 防守端主对对方弱侧射手，由 Doncic/Green/Ingram 承接主控对位 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Luka Doncic (`87 3PT`) / Collin Sexton (`89 3PT`) / Brandon Ingram (`86 3PT`) | 锁定 Doncic 34m、Sexton 32m、Ingram 32m（Reaves 24–28m 衔接补满），保障全场比赛持续拥有顶级外线投射牵制 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称（常规 0–27 与替补 30–35、末段 50–55、收藏 60–67）100% 精确对齐 `_KB_CANDIDATES_INDEX.json`；槽位 36–39 保留通用容灾兜底四件套。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `QUICK 12 STS` | 三分 (3PT) | Sexton (`89 3PT`) / Reaves (`94 3PT`) 连环掩护接球三分 [pos:1/2/3/4/5] |
| 1 | `QUICK 12 HAMMER` | 三分 (3PT) | Doncic 突分触发弱侧底角锤子三分（Sexton / Ingram）[pos:1/2/3/4/5] |
| 2 | `QUICK 5OUT 3` | 三分 (3PT) | 五外拉开后三号位 Brandon Ingram (`86 3PT`) 兜出投射 [pos:1/2/3/4/5] |
| 3 | `QUICK 2 FLARE CNR` | 三分 (3PT) | 二号位底角外弹掩护接球三分（Sexton / Reaves）[pos:1/2/3/4/5] |
| 4 | `QUICK 1 HORNS` | 三分 (3PT) | 牛角双高掩护为 Doncic 制造弧顶干拔三分走廊 [pos:1/2/3/4/5] |
| 5 | `QUICK 42 HORNS` | 三分 (3PT) | 牛角交叉连环掩护适配 Sexton / Ingram 无球三分 [pos:1/2/3/4/5] |
| 6 | `QUICK 51 SPLIT` | 三分 (3PT) | 高位轴心分球联动 Doncic/Sexton 弱侧交叉掩护三分 [pos:1/2/3/4/5] |
| 7 | `FIST 15 5OUT SPREAD` | 外弹三分 (Pick & Fade 3PT) | Doncic 与四/五号位五外拉开挡拆外弹，最大化禁区空间 [pos:1/2/3/4/5] |
| 8 | `FIST 15 POP` | 外弹三分 (Pick & Fade 3PT) | Doncic 弧顶挡拆连线 A.C. Green (`71 3PT`) / Mayo (`76 3PT`) 外弹 [pos:1/2/3/4/5] |
| 9 | `FIST 14 POP CNR` | 外弹三分 (Pick & Fade 3PT) | Doncic/Sexton 与四号位挡拆外弹，压迫底角协防 [pos:1/2/3/4/5] |
| 10 | `FIST SLIP 4 UP` | 外弹三分 (Pick & Fade 3PT) | 四号位假掩护外弹三分兼顾双卫持球突破 [pos:1/2/4/5] |
| 11 | `FIST 15 HORNS STS` | 挡拆 (Pick & Roll) | Doncic 牛角起手双掩护挡拆，喂饼 McQueen (`92 原地扣篮`) [pos:1/2/3/4/5] |
| 12 | `FIST 14 STS DOWN` | 挡拆选项 (P&R Option) | 挡拆结合下沉掩护，兼顾 Doncic 攻筐与 Ingram 外线兜出 [pos:1/2/3/4/5] |
| 13 | `FIST 5 SHORT 4 CNR` | 挡拆选项 (P&R Option) | 短顺下破包夹寻找弱侧底角射手 [pos:1/3/4/5] |
| 14 | `FIST 15 SLIP` | 挡拆 (Pick & Roll) | Sexton / Doncic 假掩护滑切空接，惩罚过度延误与换防 [pos:1/2/3/4/5] |
| 15 | `FIST 5OUT 9` | 挡拆 (Pick & Roll) | 五外清空禁区中路挡拆，发挥 Doncic `98 上篮` 与抛投统治力 [pos:1/2/3/5] |
| 16 | `FIST 4 CNR HIGH` | 挡拆选项 (P&R Option) | 高位挡拆联动底角射手拉扯防守站位 [pos:1/2/3/4/5] |
| 17 | `ISO 1 SPREAD` | 单打 (Isolation) | Doncic 弧顶五外单挑硬解，利用错位点名制造包夹出球 [pos:1/2/4/5] |
| 18 | `ISO 5OUT` | 单打 (Isolation) | 五外极限空间单打，适配 Doncic / Sexton / Ingram 自主创造 [pos:1/2/3/4/5] |
| 19 | `ISO 1 GO SIDE` | 单打 (Isolation) | 边路转换早攻单打撕裂，快速打击未落位防线 [pos:1/2/3/4/5] |
| 20 | `CUT 15 HORNS ALLEY` | 切入 (Cutter) | 牛角伪装接 Doncic 高抛传球，激活 McQueen/Cooke 空接暴扣 [pos:1/2/4/5] |
| 21 | `CUT 5 ALLEY` | 切入 (Cutter) | 五号位反跑直插篮下高空终结（`Gold 空接终结者`）[pos:1/2/4/5] |
| 22 | `QUICK HORNS SPLIT` | 三分 (3PT) | 牛角高位策应分球，引发弱侧射手无球分裂交叉三分 [pos:1/3/4] |
| 23 | `GIVE 23 PISTOL` | 手递手 (Handoff) | 边线手枪手递手推进，快速激活 Sexton / Ingram 接球攻击 [pos:1/2/3/4/5] |
| 24 | `GIVE POINT 2` | 手递手 (Handoff) | 弧顶中心手递手交球，衔接二次突破分球 [pos:1/2/3/4/5] |
| 25 | `HIGH 5OUT` | 高位背身 (Post High) | 五外高位肘区枢纽策应，保持传切流动性 [pos:1/2/3/4/5] |
| 26 | `PUNCH HORNS SLICE` | 低位背身 (Post Low) | Doncic/Ingram 错位低位落位背身惩罚矮小防守者 [pos:1/2/4/5] |
| 27 | `FIST 1 POP` | 外弹三分 (Pick & Fade 3PT) | 一号位主攻高位挡拆外弹三分，保障空间指数门禁与双外线火力 [pos:1/2/3/4/5] |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `QUICK 13 FLARE` | 三分 (3PT) | Austin Reaves (`94 3PT`) 替补衔接段外弹接球三分 [pos:1/2/3/4/5] |
| 31 | `QUICK 12 DOWN ELEVATOR` | 三分 (3PT) | 电梯门掩护专为 Reaves / Outlaw (`85 3PT`) 创造大空位三分 [pos:1/2/3/4/5] |
| 32 | `FIST 12 POP 2` | 外弹三分 (Pick & Fade 3PT) | Reaves/Outlaw 与 Steven Mayo (`76 3PT`) / Mancini 外弹挡拆 [pos:1/2/3/4/5] |
| 33 | `FIST 15 REV` | 挡拆 (Pick & Roll) | 替补反向挡拆，喂饼 David Cooke (`95 近投`) / Mancini (`96 原地扣篮`) [pos:1/2/4/5] |
| 34 | `GIVE 53 FIST` | 手递手 (Handoff) | 替补中锋弧顶手递手交球 Reaves 转高位挡拆 [pos:1/2/3/4/5] |
| 35 | `CUT 15 HOOK ALLEY` | 切入 (Cutter) | 替补反跑空接终结，激活 Cooke / Leonard Rose (`91 弹跳`) [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 END` | 末段关键球 (Endgame) | Luka Doncic 末节弧顶五外清空单挑一锤定音 |
| 51 | `ISO 1 FIST END` | 末段关键球 (Endgame) | 关键时刻单打起手转高位挡拆点名防守弱环 |
| 52 | `FIST 5 END` | 末段关键球 (Endgame) | Doncic + McQueen/Green 读秒高位挡拆顺下或急停终结 |
| 53 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | 肘区高位交球寻找 Sexton / Reaves / Ingram 绝杀投射 |
| 54 | `PUNCH 14 SLIP END` | 末段关键球 (Endgame) | 假低位背身滑切偷袭篮下或外分底角空位绝杀 |
| 55 | `QUICK LAST SECOND "3"` | 末段关键球 (Endgame) | 极限读秒后场/边线发球专为 Doncic/Sexton/Reaves 设计的绝杀三分 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `QUICK 12 STS`（三分 (3PT)）
2. `QUICK 12 HAMMER`（三分 (3PT)）
3. `QUICK 5OUT 3`（三分 (3PT)）
4. `FIST 15 5OUT SPREAD`（外弹三分 (Pick & Fade 3PT)）
5. `FIST 15 POP`（外弹三分 (Pick & Fade 3PT)）
6. `FIST 15 HORNS STS`（挡拆 (Pick & Roll)）
7. `FIST 14 STS DOWN`（挡拆选项 (P&R Option)）
8. `ISO 1 SPREAD`（单打 (Isolation)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`，前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Luka Doncic** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `8 (Post Low)` | `True` | `14`（C1绝对核心低纪律自由接管与挡拆解题） |
| **Collin Sexton** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `16`（C2双核创造手自由突破与接投） |
| **Brandon Ingram** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `1 (Isolation)` | `True` | `26`（C3侧翼终结点兼顾无球跑位与错位攻坚） |
| **A.C. Green** | PF | `7 (P&R Roll Man)` | `14 (3 PT)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `80`（首发防守大闸高纪律顺下、外弹与二次前板） |
| **Cozell McQueen** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `13 (Handoff Pass)` | `False` | `82`（首发护框吃饼中锋严格顺下与卡位补篮） |
| **Austin Reaves** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `84`（第六人顶级射手高纪律兜出三分与挡拆发起） |
| **David Cooke** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `13 (Handoff Pass)` | `False` | `82`（替补护框吃饼中锋严格顺下与前板冲击） |
| **Jessie Outlaw** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `82`（替补高速射控严谨执行衔接挡拆与定点三分） |
| **Paolo Mancini** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `14 (3 PT)` | `False` | `82`（替补终结内线严格顺下与低位吃饼） |
| **Jarred Vanderbilt** | PF | `7 (P&R Roll Man)` | `11 (Cutter)` | `13 (Handoff Pass)` | `0 (None)` | `False` | `84`（防守型蓝领四号位严格执行空切与冲抢前板） |
| **Kevon Looney** | C | `7 (P&R Roll Man)` | `13 (Handoff Pass)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（替补蓝领中锋扎实掩护与手递手轴心） |
| **Percy Mills** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `84`（外线3D铁闸严格拉开底角空间与空切） |
| **Steven Mayo** | C | `7 (P&R Roll Man)` | `14 (3 PT)` | `9 (Post High)` | `0 (None)` | `False` | `84`（空间护框五号位严格执行外弹三分与护框） |
| **Paul Reed** | PF | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `84`（活力替补内线严格顺下与拼抢前板） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Luka Doncic** 出场 **34 分钟**、第二核心 **Collin Sexton** 出场 **32 分钟**、第三核心 **Brandon Ingram** 出场 **32 分钟**、首发大前锋 **A.C. Green** 出场 **28 分钟**、首发中锋 **Cozell McQueen** 出场 **26 分钟**；
   - 替补轮换严格锁定为 9 人（首发 5 人 + **Austin Reaves** 26m / **David Cooke** 20m / **Jessie Outlaw** 10m / **Paolo Mancini** 12m，或视对位以 **Percy Mills** / **Steven Mayo** 机动替换 10–14m），严格防止 PG+SG 总时长突破 `96.0 分钟`。
2. **无形资产逆向求解边界**：
   - 核心首发（Luka Doncic, Collin Sexton, Brandon Ingram, A.C. Green, Cozell McQueen）无形资产设定在 `84–96` 之间以确保稳定首发及决胜收官段出场时间；
   - 替补中坚（Austin Reaves, David Cooke）控制在 `70–80`；外防漏洞与边缘轮换（Jessie Outlaw, Paolo Mancini, Jarred Vanderbilt, Kevon Looney, Percy Mills, Steven Mayo, Paul Reed, Vlade Divac, Leonard Rose）无形资产精准压制在 `26–48` 区间，迫使系统 AI 严格收敛至 9 人精简轮换并守住单防下限。
