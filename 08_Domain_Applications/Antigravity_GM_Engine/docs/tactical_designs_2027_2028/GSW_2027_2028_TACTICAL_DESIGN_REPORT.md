# 金州勇士 (GSW) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `28` (`Warriors Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Chris Mullin**（影响力评分 `119.95`，`中投 97 / 3PT 96 / 近投 90 / 突破上篮 90 / 传球智商 81 / 传球精准度 80 / 外防 80 / 造犯规 85`，持有 HOF `触球即投大师` 及 Gold `接球投篮`、`底角专家`、`高难度投篮`、`抛投大师`、`粘手`、`盲区射手`、`定点射手` 等共 22 枚徽章），具备历史级的全区域投射威胁、高位接球即投统治力与老辣的传切终结手感。
* **第二核心与外弹内线高塔**：**Kristaps Porzingis**（影响力评分 `94.37`，`突破上篮 96 / 中投 89 / 近投 88 / 3PT 87 / 背身后仰 86 / 原地扣篮 82 / 背身勾手 80 / 盖帽 76 / 前板 83 / 后板 83`，持有 Gold `铜墙铁壁`、`绿光机器` 等共 25 枚徽章），提供稀缺的空间五号位外弹三分、背身惩罚错位与篮下护筐威慑（横移 `46`、外防 `57` 需团队协防轮转补位）。
* **第三核心与关键时刻双能锁**：**Jimmy Butler**（影响力评分 `108.93` 全队第三，`外防 96 / 抢断 89 / 近投 86 / 中投 84 / 力量 80 / 控球 79 / 突破上篮 79 / 传球智商 79 / 前板 74`，持有 Gold `盗球者`、`死亡缠绕`、`脚踝护具`、`威慑干扰`、`剥球大师`、`拼抢专家` 共 30 枚徽章），在衔接段与收官阶段接管强硬造杀伤、低位错位单挑与对方第一持球手锁死任务。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Tim Hardaway**（影响力 `95.46`，`控球 89 / 传球智商 86 / 传球精准度 85 / 突破上篮 84 / 持球速度 81 / 3PT 74 / 抢断 77`，持有 Gold `脚踝终结者`、`第一步大师` 共 13 枚徽章，强力持球挡拆发动机）
  - 首发 SG: **Josh Mack**（影响力 `95.97`，`中投 98 / 3PT 97 / 突破扣篮 94 / 突破上篮 93 / 弹跳 90 / 加速 89 / 速度 88`，持有 HOF `接球投篮`、`底角专家` 及 Gold `强投高手` 共 9 枚徽章，兼具五外射程与炸裂空接终结的得分狂徒）
  - 首发 SF: **Chris Mullin**
  - 首发 PF: **Draymond Green**（影响力 `108.98` 全队第二，`传球智商 96 / 传球精准度 86 / 外防 82 / 抢断 81 / 后板 80 / 内防 79 / 盖帽 75`，持有 Gold `绕掩护高手`、`防守核心`、`抢断专家`、`子弹传球`、`脚踝护具`、`威慑干扰`、`剥球大师`、`拼抢专家` 共 24 枚徽章，勇士手递手 Split 体系灵魂轴心与防线指挥官）
  - 首发 C: **Kristaps Porzingis**
* **主要轮换席深度 (Key Rotation)**：勇士拥有全联盟最庞大的高射程外线侧翼库——**Jimmy Butler**（超级第六人/收官铁闸）、**Mitch Richmond**（`90.41`，`中投 96 / 突破上篮 92 / 3PT 83 / 力量 83`，Gold `高难度投篮/强投高手`）、**De'Anthony Melton**（`89.14`，`3PT 89 / 控球 89 / 外防 87 / 横移 82 / 抢断 82` 精英 3&D 领防双能卫）、**Landry Shamet**（`87.97`，`3PT 91 / 中投 87 / 上篮 91` 纯无球射手）、**Moses Moody**（`87.12`，`3PT 90 / 横移 88 / 控球 84 / 上篮 92` 3&D 侧翼）、**Steve Alford**（`84.38`，`3PT 93 / 中投 89`，Gold `无球跑位大师`）与 **Sarunas Marciulionis**（`78.67`，`3PT 85 / 力量 94 / 造犯规 94`），内线则配备 **Manute Bol**（`97 盖帽 / 89 内防`，Gold `护筐精英/威慑者`）担任特殊护筐奇兵。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`WARRIORS_MOTION_SPLIT_DHO_AND_UNICORN_POP` | **BPTI 机制底座**：`R2-P-WARRIORS_MOTION_SPLIT`（`MOTION_READ_REACT` + `SPREAD_PICK_AND_ROLL` + `POINT_CENTER_ELBOW_HUB` + `HELP_ROTATE`）
* **主建队路线**：**【勇士传切手递手 + 五外空间外弹流】以 Chris Mullin（`96 3PT / 97 中投`）与 Josh Mack（`97 3PT / 94 扣篮`）的双外线无球牵制为核心，配合 Draymond Green（`96 传球智商`）的肘区发牌与 `GIVE WARRIOR FIST` 手递手 Split 串联空切；Tim Hardaway（`89 控球 / Gold 第一步大师`）与 Kristaps Porzingis（`87 3PT / Gold 铜墙铁壁`）打极高空间度的五外 Pick-and-Pop，衔接段与收官时段则由 Jimmy Butler（`96 外防`）与 De'Anthony Melton（`87 外防`）大幅抬升外围压迫与造杀伤硬度**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:10 / PICK_AND_POP:5 / HANDOFF:4 / PICK_AND_ROLL:4 / ISOLATION:2 / CUTTING:2 / POST_ATTACK:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 2` — **Get Shooters Open (为射手跑位)** | `POE_Offense_2 = 8 (Neutral Offense Tempo)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`16 (WARRIORS) → 21 (PACE) → 18 (FLOW) → 5 (FOUR_OUT)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 74`（甜蜜点 `[70, 76]`），`Tempo: 62–68`，`BenchDepth: 9`，`BenchUtilization: 68`，`ZoneUsage: 6`，`HelpDefense: 46`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名有效三分射手（3PT 能力值 ≥ 78：Josh Mack `97`、Chris Mullin `96`、Kristaps Porzingis `87`），控卫 Tim Hardaway（`74 3PT`）与轴心 Draymond Green（`66 3PT / 96 传球智商`）分担组织发牌与冲筐策应；替补席更有 Shamet（`91`）、Moody（`90`）、Melton（`89`）、Alford（`93`）、Richmond（`83`）五门三分重炮。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**18 / 38**（Regular 15 条 + Bench 槽 30 `QUICK 12 HAMMER` + Bench 槽 31 `FIST 25 OUT` + Bench 槽 38 `FLOPPY`）。
  - 占比得分：**47.4%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核算，大幅超越 `Pace & Space` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 核验词条，排除 80 年代以前过时无三分战术。

1. **Chris Mullin（C1 第一核心专属战术池，5 个）**：
   - `QUICK 15 ELBOW` *(三分)*：勇士招牌肘区无球掩护兜出三分，直接服务 Mullin `96 3PT / HOF 触球即投`。
   - `QUICK 2 SPLIT FIST` *(三分)*：传切 Split 交叉掩护衔接高位挡拆，撕裂对手外线追防。
   - `QUICK 4 HAMMER` *(三分)*：四号位发牌突分后弱侧底角锤子三分，最大化 Mullin `Gold 底角专家`。
   - `GIVE WARRIOR FIST` *(手递手)*：勇士专属手递手挡拆联动，Mullin 接球直接拔射或喂球空切。
   - `ISO 5OUT 3` *(单打)*：五外大空间侧翼单挑，利用 `97 中投 / 90 上篮 / 85 造犯规` 惩罚换防。
2. **Kristaps Porzingis（C2 第二核心专属战术池，4 个）**：
   - `FIST 1 POP` *(挡拆外弹三分)*：高塔弧顶掩护后直接外弹（`87 3PT / Gold 绿光机器`），迫使对方中锋离筐。
   - `FIST 4 OUT STS` *(挡拆外弹三分)*：四外一内连续掩护转 Porzingis 外弹绝杀点。
   - `FIST 5OUT 5` *(挡拆外弹三分)*：五号位拉开外弹三分，彻底清空禁区供 Josh Mack / Butler 切入。
   - `PUNCH HORNS L 5` *(低位背身)*：牛角落位惩罚小个换防（`80 勾手 / 86 后仰 / 96 上篮`）。
3. **Jimmy Butler & Draymond Green（C3 第三核心与轴心专属战术池，4 个）**：
   - `FIST WARRIOR FIST` *(挡拆选项)*：勇士双挡拆选项，兼顾 Butler 强突造犯规与 Green 短顺下发牌。
   - `CUT 15 RETURN ALLEY` *(切入)*：Draymond Green 弧顶发牌直塞 Josh Mack（`94 扣篮`）与 Butler 空切。
   - `GIVE 5OUT 6` *(手递手)*：五外手递手循环撕裂对手协防阵型。
   - `ISO 32 QUICK` *(单打)*：衔接段由 Jimmy Butler / Mitch Richmond 直接惩罚防线单防弱点。
4. **De'Anthony Melton / Moses Moody / Landry Shamet（核心替补战术池，3 个，装配入 Bench 槽）**：
   - `QUICK 12 HAMMER` *(三分)*：专为 Landry Shamet（`91 3PT`）、Steve Alford（`93 3PT`）与 Moses Moody（`90 3PT`）设计的替补锤子三分。
   - `FIST 25 OUT` *(挡拆外弹三分)*：Melton / Richmond 挡拆联动 Porzingis 或 Moody 外弹三分。
   - `ISO 4 WING` *(单打)*：Jimmy Butler 带领纯替补时在侧翼单点爆破。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: Hardaway + Mack + Mullin + Green + Porzingis)**：
   - **核心优势面**：经典的勇士动态传切与高空间五外架构，Hardaway 推节奏、Mack 冲筐+无球炮台、Mullin 全维度终结、Green 策应扫荡、Porzingis 外弹护筐。
   - **联动战术**：`QUICK 15 ELBOW`、`GIVE WARRIOR FIST`、`FIST 1 POP`、`QUICK 2 SPLIT FIST`、`CUT 15 RETURN ALLEY`。
2. **阵容 B：衔接段阵 (Staggered: Hardaway/Melton + Richmond/Moody + Butler + Green + Porzingis/Doyle)**：
   - **核心优势面**：由 **Jimmy Butler**（`96 外防 / 89 抢断`）与 **De'Anthony Melton**（`87 外防 / 89 3PT`）接管外围领防，**Draymond Green** 担任中轴发牌，大幅增强衔接段肉搏强度与转换反击效率。
   - **联动战术**：`FIST WARRIOR FIST`、`FIST 4 OUT STS`、`QUICK 32 HORNS`、`GIVE 53 HORNS FIST`、`CUT 23`。
3. **阵容 C：纯替补提速阵 (Bench Unit: Melton + Shamet/Alford + Moody + Butler + Doyle/Bol)**：
   - **核心优势面**：Butler 充当替补阵持球大核一星四射（Melton + Shamet + Moody + Alford 全部 `89–93 3PT`），配合 Todd Doyle（`96 速度 / 86 扣篮`）或 Manute Bol（`97 盖帽`）完成高频外线火力倾泻。
   - **联动战术**：`QUICK 12 HAMMER`、`FIST 25 OUT`、`FIST 25 ELBOW`、`GIVE 12`、`ISO 4 WING`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Hardaway/Melton + Mack + Butler + Mullin + Green/Porzingis)**：
   - **核心优势面**：关键时刻祭出顶级两翼铁闸（Butler + Mullin + Green）配合超级空间射手（Mack `97 3PT` / Porzingis `87 3PT`），若对手五小阵容极快则由 Draymond Green 顶上五号位、Melton 替换 Porzingis 实现无限换防。
   - **联动战术**：`FIST 5 END`、`ISO 1 FIST END`、`PUNCH 14 SLIP END`、`ISO 1 GO END`、`ISO 1 END`、`PUNCH 32 FIST END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：设定为 **`46`**（推荐区间 `42–50`），充分发挥 Jimmy Butler（`96 外防`）、De'Anthony Melton（`87 外防`）、Draymond Green（`82 外防 / 79 内防`）与 Chris Mullin（`80 外防`）的单兵换防压迫力，同时在 Porzingis 镇守篮下时适度收缩保护禁区。
* **`ZoneUsage` 联防使用率**：保持在 **`6`**（推荐区间 `4–10`），坚持换防型人盯人为主轴，仅在 Steve Alford（`63 外防 / 25 内防`）或 Landry Shamet（`66 外防`）登场且对抗强突破手时短暂启用联防遮蔽弱点。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严控多后卫踩踏（勇士阵容外线后卫极其拥挤），严格限制单防/护筐极端漏洞球员出场时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Tim Hardaway + Josh Mack + De'Anthony Melton + Mitch Richmond / Landry Shamet / Moses Moody | 严禁五小三矮卫长期挤占时间：Hardaway 28–30m、Mack 30–32m，Melton 18–20m 与 Moody/Shamet 轮流吃 14–16m；Alford (`84.38`) 与 Marciulionis (`78.67`) 仅限特定射手轮换或伤停顶替 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Brevin Love (`pdef 46`) / Manute Bol (`lat 45`) / Todd Doyle (`pdef 56`) / Kristaps Porzingis (`lat 46`) | Love/Doyle/Bol 严格压制在 `<= 8–10m` 特定防守或吃饼场景；Porzingis（`28–30m`）依靠 `76 盖帽` 沉退护筐，必须与 Green (`79 idef`) 及 Butler/Melton 绑定保护，收官纯换防回合可由 Green 顶中锋 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Chris Mullin (`96 3PT`) / Josh Mack (`97 3PT`) / Kristaps Porzingis (`87 3PT`) | 确保 Chris Mullin（`33–34m`）与 Josh Mack（`30–32m`）时间吃满，搭配 Jimmy Butler（`28–30m`）与 Porzingis（`28–30m`）维系全联盟顶级的空间与硬度 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json` 与 `_KB_CANDIDATES_INDEX.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `QUICK 15 ELBOW` | 三分 (3PT) | 勇士肘区无球掩护兜出三分 [pos:1/2/4/5] 适配 Mullin / Mack |
| 1 | `QUICK 4 HAMMER` | 三分 (3PT) | 弱侧底角锤子掩护三分 [pos:1/2/3/4/5] 适配 Mullin / Shamet |
| 2 | `QUICK 32 HORNS` | 三分 (3PT) | 牛角高位假手递手侧翼兜出三分 [pos:1/2/4/5] 适配 Mack / Moody |
| 3 | `QUICK 12 STS` | 三分 (3PT) | 双卫连环无球掩护兜出三分 [pos:1/2/3/4/5] 适配 Mack / Mullin |
| 4 | `QUICK 2 SPLIT FIST` | 三分 (3PT) | 勇士强弱侧交叉分球三分接挡拆 [pos:1/2/4] 适配 Mullin / Mack |
| 5 | `QUICK 2 HAWK` | 三分 (3PT) | 二号位双侧底线连环掩护三分 [pos:1/2/3/4/5] 适配 Mack / Richmond |
| 6 | `QUICK 42 SLIP PIN` | 三分 (3PT) | 四号位滑切假掩护释放二号位三分 [pos:1/2/3/4/5] 适配 Green -> Mack |
| 7 | `QUICK 3 HORNS FLEX` | 三分 (3PT) | 牛角 Flex 横切接下掩护侧翼三分 [pos:1/2/3/5] 适配 Mullin |
| 8 | `QUICK 43 GIVE LOOP` | 三分 (3PT) | 四三手递手绕圈长距离无球三分 [pos:1/3/4/5] 适配 Green -> Mullin |
| 9 | `QUICK 5OUT` | 三分 (3PT) | 五外大空间弧顶反跑接球三分 [pos:1/2/3/4] 适配 Mullin / Porzingis |
| 10 | `FIST 1 POP` | 外弹三分 (Pick & Fade 3PT) | 一号位挡拆内线直接外弹弧顶三分 [pos:1/2/3/4/5] 适配 Hardaway + Porzingis |
| 11 | `FIST 4 OUT STS` | 外弹三分 (Pick & Fade 3PT) | 四外一内连续掩护外弹三分 [pos:1/2/3/4/5] 适配 Porzingis |
| 12 | `FIST 5OUT 5` | 外弹三分 (Pick & Fade 3PT) | 五号位五外站位外弹接球三分 [pos:1/2/3/4/5] 适配 Porzingis |
| 13 | `FIST 14 HORNS` | 外弹三分 (Pick & Fade 3PT) | 牛角双高一四挡拆外弹三分 [pos:1/2/4/5] 适配 Hardaway + Green |
| 14 | `FIST 92 SIDE` | 外弹三分 (Pick & Fade 3PT) | 边路连续掩护外弹接球三分 [pos:1/2/3/4/5] 适配 Mullin / Mack |
| 15 | `GIVE WARRIOR FIST` | 手递手 (Handoff) | 勇士体系标志性手递手联动挡拆 [pos:1/2/3/4/5] 适配 Green -> Mullin / Mack |
| 16 | `GIVE 5OUT 6` | 手递手 (Handoff) | 五外手递手连续传递撕扯防线 [pos:1/2/3/4/5] 适配 Green -> Mack |
| 17 | `GIVE 5OUT NUG 52` | 手递手 (Handoff) | 五号位五外高弧顶手递手二号位 [pos:1/2/3/4/5] 适配 Porzingis -> Mack |
| 18 | `GIVE 53 HORNS FIST` | 手递手 (Handoff) | 牛角五三手递手快速切入侧翼挡拆 [pos:1/3/4/5] 适配 Green -> Mullin |
| 19 | `FIST WARRIOR FIST` | 挡拆选项 (P&R Option) | 勇士双侧连续掩护持球挡拆 [pos:1/2/3/4/5] 适配 Hardaway / Butler |
| 20 | `FIST 45 GIVE` | 挡拆选项 (P&R Option) | 四五号位先递手再接高位挡拆 [pos:1/3/4/5] 适配 Green + Porzingis |
| 21 | `FIST 15 WEDGE POP` | 挡拆 (Pick & Roll) | 楔形掩护后挡拆外弹/顺下双选项 [pos:1/2/3/4/5] 适配 Hardaway + Porzingis |
| 22 | `FIST 15 GIVE 21` | 挡拆 (Pick & Roll) | 一五挡拆回传双卫再发起二次掩护 [pos:1/2/3/4/5] 适配 Hardaway + Mack |
| 23 | `ISO 5OUT 3` | 单打 (Isolation) | 五外展开三号位侧翼单挑惩罚错位 [pos:1/2/3/4/5] 适配 Chris Mullin |
| 24 | `ISO 32 QUICK` | 单打 (Isolation) | 三二交接后快速清空一对一强吃 [pos:1/2/3/5] 适配 Jimmy Butler |
| 25 | `CUT 15 RETURN ALLEY` | 切入 (Cutter) | 假外切回反跑篮下空接暴扣 [pos:1/2/3/4/5] 适配 Mack (`94 扣篮`) / Butler |
| 26 | `CUT 23` | 切入 (Cutter) | 二三号位交叉反跑空切吃饼 [pos:1/2/3/4/5] 适配 Mack / Butler |
| 27 | `PUNCH HORNS L 5` | 低位背身 (Post Low) | 牛角左侧低位背身惩罚换防错位 [pos:1/2/3/4/5] 适配 Porzingis / Butler |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `QUICK 12 HAMMER` | 三分 (3PT) | Shamet / Alford / Moody 替补底角锤子三分 [pos:1/2/3/4/5] |
| 31 | `FIST 25 OUT` | 外弹三分 (Pick & Fade 3PT) | Melton / Richmond 替补挡拆外弹 [pos:1/2/4/5] |
| 32 | `FIST 25 ELBOW` | 挡拆 (Pick & Roll) | 肘区衔接段双人挡拆吃饼/外传 [pos:1/2/3/4/5] |
| 33 | `GIVE 12` | 手递手 (Handoff) | 替补双卫弧顶简洁手递手发牌 [pos:1/2/3/5] |
| 34 | `CUT 14 ALLEY` | 切入 (Cutter) | Todd Doyle / Brevin Love 空切空接暴扣 [pos:1/2/3/4/5] |
| 35 | `ISO 4 WING` | 单打 (Isolation) | Jimmy Butler 替补边翼单挑制造罚球 [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `FIST 5 END` | 末段关键球 (Endgame) | Hardaway/Butler + Porzingis/Green 读秒高位挡拆 |
| 51 | `ISO 1 FIST END` | 末段关键球 (Endgame) | 掩护换防点名后 Butler / Mullin 绝杀单挑 |
| 52 | `PUNCH 14 SLIP END` | 末段关键球 (Endgame) | 假背身掩护滑切顺下攻筐造犯规 |
| 53 | `ISO 1 GO END` | 末段关键球 (Endgame) | Hardaway / Butler 边路直线强突绝杀 |
| 54 | `ISO 1 END` | 末段关键球 (Endgame) | Chris Mullin (`97 中投 / 96 3PT`) 弧顶单挑绝杀 |
| 55 | `PUNCH 32 FIST END` | 末段关键球 (Endgame) | Mullin 低位牵制转双卫/Porzingis 外线终结 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `QUICK 15 ELBOW`（三分 (3PT)）
2. `QUICK 4 HAMMER`（三分 (3PT)）
3. `QUICK 12 STS`（三分 (3PT)）
4. `QUICK 2 SPLIT FIST`（三分 (3PT)）
5. `FIST 1 POP`（外弹三分 (Pick & Fade 3PT)）
6. `FIST 4 OUT STS`（外弹三分 (Pick & Fade 3PT)）
7. `GIVE WARRIOR FIST`（手递手 (Handoff)）
8. `FIST WARRIOR FIST`（挡拆选项 (P&R Option)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`，前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Tim Hardaway** | PG | `4 (P&R Handler)` | `1 (Isolation)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `22`（首发控卫高自由度挡拆阅读与突破） |
| **Josh Mack** | SG | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `84`（核武级射手兼空接终结者高纪律跑战术） |
| **Chris Mullin** | SF | `14 (3 PT)` | `1 (Isolation)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `14`（C1核心兼顾无球接投尊荣与主动接管） |
| **Draymond Green** | PF | `13 (Handoff Pass)` | `9 (Post High)` | `11 (Cutter)` | `7 (P&R Roll Man)` | `False` | `82`（勇士轴心肘区发牌与掩护严格执行） |
| **Kristaps Porzingis** | C | `14 (3 PT)` | `8 (Post Low)` | `7 (P&R Roll Man)` | `9 (Post High)` | `False` | `85`（C2高塔狙击手高纪律外弹三分与低位错位） |
| **Jimmy Butler** | SF | `1 (Isolation)` | `4 (P&R Handler)` | `11 (Cutter)` | `8 (Post Low)` | `True` | `22`（C3两翼核心低纪律强行造杀伤与末段硬解） |
| **De'Anthony Melton** | PG | `14 (3 PT)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `11 (Cutter)` | `True` | `82`（3&D替补双能卫严谨衔接无球与二次挡拆） |
| **Moses Moody** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `84`（替补3&D侧翼高纪律外线定点与反跑） |
| **Mitch Richmond** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `74`（替补得分手兼具中远急停与挡拆火力） |
| **Landry Shamet** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `88`（纯无球神射严格跑动绕掩护接球出手） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Chris Mullin** 出场 **33–34 分钟**、第二核心 **Kristaps Porzingis** 出场 **28–30 分钟**、第三核心 **Jimmy Butler** 出场 **28–30 分钟**；
   - 常规轮换严格锁定为 9 人，保障 **Tim Hardaway**（`28–30 分钟`）、**Josh Mack**（`30–32 分钟`）、**Draymond Green**（`28–30 分钟`）与 **De'Anthony Melton / Moses Moody / Mitch Richmond** 的稳定错峰轮换，坚决避免 6 名替补射手同时争抢后场分钟数。
2. **无形资产逆向求解边界**：
   - 核心与首发框架（Chris Mullin, Kristaps Porzingis, Draymond Green, Tim Hardaway, Josh Mack）以及超级第六人 **Jimmy Butler** 无形资产维持在 `82–96` 之间以锁定先发及收官权重；
   - 核心功能替补（De'Anthony Melton, Moses Moody, Mitch Richmond, Landry Shamet）控制在 `68–76`，其中 Melton 凭借 `87 外防` 优先给足轮换时间；
   - 边缘深度及防守/机动短板球员（Brevin Love `pdef 46`, Manute Bol `lat 45`, Todd Doyle `pdef 56`, Shawn Boyd, Steve Alford, Sarunas Marciulionis）无形资产压制至 `26–44`，防止系统 AI 过度均摊后场或暴露防线弱点。
