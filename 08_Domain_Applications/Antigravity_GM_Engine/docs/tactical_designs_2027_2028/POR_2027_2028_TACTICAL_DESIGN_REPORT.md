# 波特兰开拓者 (POR) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `27` (`Trail Blazers Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Terry Porter**（影响力评分 `125.13`，`中投 99 / 近投 96 / 3PT 89 / 突破上篮 89 / 控球 98 / 传球精准度 95 / 传球智商 96 / 外防 81 / 抢断 76`，持有 HOF `接球投篮`、`十美分`、`穿针引线` 及 Gold `高难度投篮`、`救球手`、`第一步大师` 等共 21 枚徽章），是全联盟最稳健的挡拆双威胁主控兼高效率外线狙击手。
* **第二核心与内线组织中轴**：**Arvydas Sabonis**（影响力评分 `111.24`，`近投 97 / 背身勾手 96 / 背身后仰 92 / 中投 90 / 3PT 81 / 传球智商 98 / 传球精准度 83 / 前板 93 / 后板 92 / 力量 96`，持有 Gold `铜墙铁壁`、`背身转身`、`沉底步`、`补篮之王`、`长传发球`、`强力吸球` 共 31 枚徽章），是极其罕见的“高低位策应发牌 + 外弹三分 + 低位强吃”全能中锋轴心。
* **第三核心与无球核武射手**：**Drazen Petrovic**（影响力评分 `108.18`，`3PT 99 / 中投 96 / 近投 87 / 造犯规 80`，持有 HOF `接球投篮`、`底角专家` 及 Gold `高难度投篮`、`盲区射手`、`超远定点`、`关键射手` 共 18 枚徽章），拥有历史级无球绕掩护三分火力，但外防（`50`）与横移（`49`）存在明显短板，需通过双侧翼与领防大闸护航。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Terry Porter**
  - 首发 SG: **Drazen Petrovic**
  - 首发 SF: **Deni Avdija**（影响力 `92.04`，`中投 96 / 突破上篮 95 / 近投 89 / 3PT 83 / 突破扣篮 81 / 外防 87 / 后板 79 / 造犯规 80` 共 10 枚徽章，全能二防锋线兼副持球连接点）
  - 首发 PF: **Jerome Kersey**（影响力 `89.39`，`突破扣篮 88 / 突破上篮 84 / 中投 83 / 外防 85 / 抢断 83 / 盖帽 78 / 前板 83 / 后板 87 / 速度 85 / 力量 84`，持有 Gold `拼抢专家` 共 12 枚徽章，专门替 Petrovic 与 Sabonis 协防补位、扫荡抢断与反跑空切）
  - 首发 C: **Arvydas Sabonis**
* **主要轮换席深度 (Key Rotation)**：开拓者替补席拥有全联盟最强的防守锁与外线射手群——**Jrue Holiday**（影响力 `106.57` 全队第四，`外防 92 / 控球 80 / 上篮 80 / 3PT 75`，持有 Gold `绕掩护高手`、`抢断专家`、`脚踝护具`、`威慑干扰`、`剥球大师` 等 26 枚徽章，专职在衔接段与收官阶段锁死对方主控）、**Giogios Balidis**（`87.21`，`3PT 93 / 突破上篮 99 / 速度 99 / 横移 86 / 控球 85` 极速推进手）、**Anthony Mason**（`83.50`，`传球智商 95 / 传球精准度 84 / 外防 82 / 内防 83 / 抢断 81 / 盖帽 77` 锋线策应铁闸）、**Robert Williams**（`82.83`，`盖帽 94 / 前板 98 / 后板 93 / 原地扣篮 90`，持有 HOF `抢位专家` + Gold `护筐精英/追帽大师/空接终结者/补篮之王`）、**Isaiah Livers**（`82.46`，`3PT 94 / 中投 92` 空间前锋）、**Mikael Nojowitz**（`81.13`，`3PT 98 / 速度 95`）与 **Armoni Brooks**（`78.68`，`3PT 90`）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`POINT_CENTER_INSIDE_OUT_PNR_AND_POP_ELITE_SHOOTER_SCREENING` | **BPTI 机制底座**：`R2-P-POINT_CENTER_SPREAD_PNR`（`POINT_CENTER_ELBOW_HUB` + `SPREAD_PICK_AND_ROLL` + `POST_HIGH_LOW` + `SWITCHABLE_PRESSURE_DEFENSE`）
* **主建队路线**：**【双轴内外开花 + 外弹狙击流】以 Terry Porter（`98 控球 / 89 3PT`）与 Arvydas Sabonis（`98 传球智商 / 81 3PT / 96 背身勾手`）为内外双核枢纽，围绕 Drazen Petrovic（`99 3PT`）与 Deni Avdija（`83 3PT`）铺设海量 Horns 外弹三分、短顺下二次发牌与高低位策应；防守端由 Jrue Holiday（`92 外防`）、Jerome Kersey（`85 外防 / 78 盖帽`）、Anthony Mason（`83 内防`）与 Robert Williams（`94 盖帽`）错峰护航 Petrovic 与 Sabonis 的横移弱环**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:8 / PICK_AND_POP:6 / PICK_AND_ROLL:5 / POST_ATTACK:2 / HIGH_POST_HUB:2 / HANDOFF:2 / CUTTING:2 / ISOLATION:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻)** | `POE_Offense_2 = 8 (Neutral Offense Tempo)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 18 (FLOW) → 16 (WARRIORS)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 73`（甜蜜点 `[70, 76]`），`Tempo: 60–66`，`BenchDepth: 9`，`BenchUtilization: 67`，`ZoneUsage: 10`，`HelpDefense: 52`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **4/5** 名有效三分射手（3PT 能力值 ≥ 78：Drazen Petrovic `99`、Terry Porter `89`、Deni Avdija `83`、Arvydas Sabonis `81`），四号位 Jerome Kersey（`88 扣篮 / 83 前板`）专门负责底线反跑空切与冲抢篮板，五外拉开程度极高。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**17 / 38**（Regular 14 条 + Bench 槽 30 `QUICK 13 FLARE` + Bench 槽 31 `FIST 21 NASH` + Bench 槽 38 `FLOPPY`）。
  - 占比得分：**44.7%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核算，远超 `Pace & Space` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 核验词条，排除 80 年代以前过时无三分战术。

1. **Terry Porter（C1 第一核心专属战术池，5 个）**：
   - `FIST 14 POP CNR` *(挡拆外弹三分)*：双侧底角拉开的高位挡拆外弹，让 Porter 借 Sabonis `Gold 铜墙铁壁` 掩护拔射或精准喂球外弹炮台。
   - `FIST 15 HORNS STS` *(挡拆)*：牛角双高起手接连续掩护，为 Porter 创造突破急停中投（`99 中投`）与顺下分球双选择。
   - `FIST 5 SHORT ROLL` *(挡拆)*：针对对手夹击 Porter 的标准短顺下解法，由 Sabonis / Mason 在罚球线二次处理球。
   - `FIST 15 ELBOW` *(挡拆选项)*：肘区枢纽挡拆选项，兼顾 Porter 自主攻击与内线策应。
   - `ISO 1 SIDE` *(单打)*：边路清空单挑惩罚换防后的慢速内线。
2. **Arvydas Sabonis（C2 第二核心专属战术池，4 个）**：
   - `HIGH 25 GIVE` *(高位背身)*：牛角高位接球策应，发挥 Sabonis `98 传球智商` 指挥 Petrovic / Porter 反跑手递手。
   - `PUNCH 5 DIVE` *(低位背身)*：针对小阵容的低位惩罚，利用 `96 背身勾手 / 92 后仰` 强吃并吸引夹击出球。
   - `FIST 15 POP` *(挡拆外弹三分)*：掩护后直接外弹至弧顶（`81 3PT`），拉出对方护筐中锋。
   - `HIGH 15 WIDE` *(高位背身)*：宽站位高位面筐轴心，保持禁区空旷供 Kersey / Avdija 切入。
3. **Drazen Petrovic（C3 第三核心专属战术池，3 个）**：
   - `QUICK 3 RIP 5OUT` *(三分)*：五外大空间背掩护后绕出接球三分，最大化 Petrovic `99 3PT / HOF 接球投篮`。
   - `QUICK 14 HORNS GIVE` *(三分)*：牛角假手递手后快速反跑弧顶三分，专门惩罚追防者迟疑。
   - `QUICK 32 BOX FLARE` *(三分)*：方阵双掩护外弹底角/侧翼三分，持续给足无球威胁。
4. **Jrue Holiday / Giogios Balidis / Robert Williams（核心替补战术池，3 个，装配入 Bench 槽）**：
   - `FIST 21 NASH` *(挡拆外弹三分)*：Holiday / Balidis 推高节奏接 Isaiah Livers（`94 3PT`）外弹三分。
   - `QUICK 13 FLARE` *(三分)*：专为 Mikael Nojowitz（`98 3PT`）、Armoni Brooks（`90 3PT`）与 Livers 设计的替补无球外弹三分。
   - `FIST 5 OUT` *(挡拆)*：Robert Williams（`Gold 空接终结者 / 90 原地扣篮`）五外顺下暴扣。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: Porter + Petrovic + Avdija + Kersey + Sabonis)**：
   - **核心优势面**：四射一空切五外空间拉满，Porter + Sabonis 双核组织与 Petrovic `99 3PT` 牵制无懈可击；防守端由 Kersey + Avdija 主动换防包夹护航。
   - **联动战术**：`QUICK 3 RIP 5OUT`、`FIST 14 POP CNR`、`FIST 15 HORNS STS`、`HIGH 25 GIVE`、`CUT POINT 3`。
2. **阵容 B：衔接段阵 (Staggered: Porter/Holiday + Petrovic/Balidis + Avdija + Mason + Sabonis/Williams)**：
   - **核心优势面**：由 **Jrue Holiday**（`92 外防`）与 **Anthony Mason**（`82 外防 / 83 内防 / 95 传球智商`）或 **Robert Williams**（`94 盖帽`）同时在场，直接屏蔽 Petrovic 与 Sabonis 的防守移动漏洞。
   - **联动战术**：`FIST 5 SHORT ROLL`、`QUICK 32 BOX FLARE`、`PUNCH 5 DIVE`、`GIVE 53 HORNS DOWN`、`CUT KNICKS`。
3. **阵容 C：纯替补提速阵 (Bench Unit: Holiday + Balidis + Nojowitz/Brooks + Livers + Williams)**：
   - **核心优势面**：Holiday 负责外防领防与控场，Balidis（`99 速度 / 99 上篮`）+ Nojowitz（`98 3PT / 95 速度`）+ Livers（`94 3PT`）推极速反击，Robert Williams 护筐收割前后场篮板。
   - **联动战术**：`QUICK 13 FLARE`、`FIST 21 NASH`、`FIST 5 OUT`、`GIVE 52 5OUT`、`HIGH 5OUT`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Porter + Holiday + Petrovic/Avdija + Kersey/Mason + Sabonis/Williams)**：
   - **核心优势面**：由 **Jrue Holiday** 替代单防弱环盯防对手外线箭头，若比分领先或需守防最后一攻则由 **Robert Williams** 镇守禁区；进攻端保有 Porter + Sabonis 高低位与 Petrovic 绝杀牵制。
   - **联动战术**：`HIGH 4 PINCH END`、`ISO 1 GO END`、`PUNCH 32 FIST END`、`QUICK 12 END`、`FIST 5 END`、`PUNCH 14 SLIP END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：设定为 **`52`**（推荐区间 `48–56`），针对 Sabonis（`36 横移`）与 Petrovic（`49 横移`）的防挡拆短板，需要 Kersey、Holiday、Avdija 与 Robert Williams 适度内收补位并快速轮转。
* **`ZoneUsage` 联防使用率**：保持在 **`10`**（推荐区间 `8–14`），常规时段以 Jrue Holiday / Deni Avdija 领防人盯人为主，在 Petrovic 与 Sabonis 同时面对强挡拆持球大核时短暂切入联防保护禁区。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁后场多持球人拥挤踩踏，横移/单防漏洞球员必须与防守铁闸绑定保护，核心射手确保底线分钟数。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Terry Porter + Drazen Petrovic + Jrue Holiday + Giogios Balidis | 严禁三后卫长期拥挤踩踏：Porter 34m、Petrovic 30–32m，Jrue Holiday 错峰出任衔接段 SG/PG（24–26m），Balidis 严格控制为替补突击手（`<= 10–12m`），Brooks/Nojowitz 择优吃 10m 侧翼空位时间 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Mikael Nojowitz (`pdef 50`) / Derek Strong (`pdef 42`) / Arvydas Sabonis (`lat 36`) / Drazen Petrovic (`pdef 50, lat 49`) | Nojowitz 与 Strong 严格压制在 `<= 12m`；Petrovic 与 Sabonis 作为核心火力必须通过阵型隐藏（与 Holiday/Kersey/Avdija/Robert Williams 绑定出场），且最后 2 分钟纯防守回合以 Holiday + Williams 换防替换 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Drazen Petrovic (`99 3PT`) / Terry Porter (`89 3PT`) / Deni Avdija (`83 3PT`) | 确保核心三大外线射手时间均达 `30–34m`，外加 Arvydas Sabonis（`32–34m`, `81 3PT`）与 Isaiah Livers 替补衔接，保证全场 48 分钟四射空间不中断 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json` 与 `_KB_CANDIDATES_INDEX.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `QUICK 3 RIP 5OUT` | 三分 (3PT) | 五外展开背掩护绕出接球三分 [pos:1/2/3/4/5] 适配 Petrovic / Avdija |
| 1 | `QUICK 14 HORNS GIVE` | 三分 (3PT) | 牛角假手递手后反跑三分 [pos:1/2/4/5] 适配 Porter / Petrovic |
| 2 | `QUICK 32 BOX FLARE` | 三分 (3PT) | 方阵双掩护外弹侧翼三分 [pos:1/2/3/4/5] 适配 Petrovic / Livers |
| 3 | `QUICK 3 CURL DOWN` | 三分 (3PT) | 侧翼下掩护卷切或外弹三分 [pos:1/2/3/4/5] 适配 Avdija / Petrovic |
| 4 | `QUICK 15 FLARE` | 三分 (3PT) | 一五挡拆假动作衔接外弹三分 [pos:1/2/3/4/5] 适配 Porter / Sabonis |
| 5 | `QUICK 42 HORNS` | 三分 (3PT) | 四号位牛角掩护释放二号位三分 [pos:1/2/3/4/5] 适配 Petrovic |
| 6 | `QUICK 53 ANGLE` | 三分 (3PT) | 五号位斜角厚实掩护创造翼侧三分 [pos:1/2/3/4/5] 适配 Sabonis -> Petrovic |
| 7 | `QUICK HORNS SPLIT` | 三分 (3PT) | 牛角弱侧交叉掩护分球三分 [pos:1/3/4] 适配 Porter / Avdija |
| 8 | `FIST 14 POP CNR` | 外弹三分 (Pick & Fade 3PT) | 一四挡拆外弹配合底角射手牵制 [pos:1/2/3/4/5] 适配 Porter |
| 9 | `FIST 15 POP` | 外弹三分 (Pick & Fade 3PT) | 一五挡拆 Sabonis 外弹弧顶三分 [pos:1/2/3/4/5] 适配 Porter + Sabonis |
| 10 | `FIST 41 ELBOW RIP` | 外弹三分 (Pick & Fade 3PT) | 肘区背掩护后弧顶外弹三分 [pos:1/3/4/5] 适配 Avdija / Porter |
| 11 | `FIST 91 HORNS SIDE` | 外弹三分 (Pick & Fade 3PT) | 牛角边路掩护接球外弹三分 [pos:1/2/4/5] 适配 Porter / Sabonis |
| 12 | `FIST 15 POP ANGLE` | 外弹三分 (Pick & Fade 3PT) | 斜角一五挡拆外弹投射 [pos:1/2/3/4/5] 适配 Sabonis |
| 13 | `FIST 4 POP` | 外弹三分 (Pick & Fade 3PT) | 空间四号位高位挡拆外弹三分 [pos:1/2/3/4/5] 适配 Livers / Robinson |
| 14 | `FIST 15 HORNS STS` | 挡拆 (Pick & Roll) | 牛角双高连续掩护接挡拆推进 [pos:1/2/3/4/5] 适配 Porter + Sabonis |
| 15 | `FIST 5 SHORT ROLL` | 挡拆 (Pick & Roll) | 短顺下罚球线接球二次分球中轴 [pos:1/2/3/4/5] 适配 Sabonis / Mason |
| 16 | `FIST 5 SHORT FLARE` | 挡拆 (Pick & Roll) | 五号位掩护外弹牵制弱侧射手 [pos:1/3/4/5] 适配 Porter / Avdija |
| 17 | `FIST 15 ELBOW` | 挡拆选项 (P&R Option) | 肘区轴心接应转两侧挡拆 [pos:1/2/3/4/5] 适配 Sabonis + Porter |
| 18 | `FIST 26 HORNS` | 挡拆 (Pick & Roll) | 牛角二号位接掩护持球挡拆 [pos:1/2/3/4/5] 适配 Petrovic / Holiday |
| 19 | `HIGH 25 GIVE` | 高位背身 (Post High) | 高位发牌手递手接反跑切入 [pos:1/2/4/5] 适配 Arvydas Sabonis |
| 20 | `HIGH 15 WIDE` | 高位背身 (Post High) | 宽拉开高位轴心串联四外切入 [pos:1/2/3/4/5] 适配 Sabonis / Mason |
| 21 | `PUNCH 5 DIVE` | 低位背身 (Post Low) | 五号位低位强吃顺下惩戒小阵容 [pos:1/2/3/4/5] 适配 Sabonis |
| 22 | `PUNCH 45 ELBOW RIP` | 低位背身 (Post Low) | 四五号位肘区背掩护低位错位惩罚 [pos:1/2/3/4/5] 适配 Sabonis / Kersey |
| 23 | `GIVE 53 HORNS DOWN` | 手递手 (Handoff) | 牛角五三手递手联动底角下掩护 [pos:1/2/3/4/5] 适配 Sabonis -> Avdija |
| 24 | `GIVE ELBOW 43` | 手递手 (Handoff) | 肘区手递手快速出球攻防转换 [pos:1/2/3/4/5] 适配 Mason / Kersey |
| 25 | `CUT POINT 3` | 切入 (Cutter) | 侧翼反跑空切惩罚过度贴防 [pos:1/2/3/4/5] 适配 Kersey / Avdija |
| 26 | `CUT KNICKS` | 切入 (Cutter) | 强弱侧交叉空切攻筐吃饼 [pos:1/2/3/4/5] 适配 Kersey / Williams |
| 27 | `ISO 1 SIDE` | 单打 (Isolation) | 边路清空单打错位惩罚慢脚后卫 [pos:1/2/3/4/5] 适配 Terry Porter |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `QUICK 13 FLARE` | 三分 (3PT) | Nojowitz / Livers / Brooks 替补外弹三分 [pos:1/2/3/4/5] |
| 31 | `FIST 21 NASH` | 外弹三分 (Pick & Fade 3PT) | Holiday / Balidis 纳什挡拆外弹三分 [pos:1/2/3/4/5] |
| 32 | `FIST 5 OUT` | 挡拆 (Pick & Roll) | Robert Williams 五外挡拆顺下空接暴扣 [pos:1/2/3/5] |
| 33 | `GIVE 52 5OUT` | 手递手 (Handoff) | 替补五外简洁手递手接球急停 [pos:1/2/4/5] |
| 34 | `HIGH 5OUT` | 高位背身 (Post High) | Anthony Mason 高位五外发牌策应 [pos:1/2/3/4/5] |
| 35 | `ISO 1 SPREAD` | 单打 (Isolation) | Holiday / Balidis 替补拉开单挑突破 [pos:1/2/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | Sabonis 高位肘区手递手寻找 Petrovic / Porter 绝杀 |
| 51 | `ISO 1 GO END` | 末段关键球 (Endgame) | Terry Porter 末段边路强行突破或急停中投 |
| 52 | `PUNCH 32 FIST END` | 末段关键球 (Endgame) | 错位背身牵制后转双卫高位挡拆终结 |
| 53 | `QUICK 12 END` | 末段关键球 (Endgame) | Drazen Petrovic (`99 3PT`) 末段无球兜出三分绝杀 |
| 54 | `FIST 5 END` | 末段关键球 (Endgame) | Porter + Sabonis 读秒挡拆外弹或顺下选择 |
| 55 | `PUNCH 14 SLIP END` | 末段关键球 (Endgame) | Sabonis 低位牵制衔接侧翼反跑滑切绝杀 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `QUICK 3 RIP 5OUT`（三分 (3PT)）
2. `QUICK 14 HORNS GIVE`（三分 (3PT)）
3. `QUICK 32 BOX FLARE`（三分 (3PT)）
4. `FIST 14 POP CNR`（外弹三分 (Pick & Fade 3PT)）
5. `FIST 15 POP`（外弹三分 (Pick & Fade 3PT)）
6. `FIST 15 HORNS STS`（挡拆 (Pick & Roll)）
7. `HIGH 25 GIVE`（高位背身 (Post High)）
8. `PUNCH 5 DIVE`（低位背身 (Post Low)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`，前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Terry Porter** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `14`（C1绝对核心自由阅读挡拆与外线投射） |
| **Drazen Petrovic** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（C3顶级无球神射严格跑掩护接球投篮） |
| **Deni Avdija** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `False` | `80`（首发双能锋线兼顾定点三分与空切连接） |
| **Jerome Kersey** | PF | `11 (Cutter)` | `7 (P&R Roll Man)` | `8 (Post Low)` | `13 (Handoff Pass)` | `False` | `84`（首发防线箭头严格执行空切反跑与冲板） |
| **Arvydas Sabonis** | C | `9 (Post High)` | `8 (Post Low)` | `13 (Handoff Pass)` | `7 (P&R Roll Man)` | `True` | `18`（C2组织型中锋高低位轴心高自由度发牌） |
| **Jrue Holiday** | PG | `4 (P&R Handler)` | `1 (Isolation)` | `14 (3 PT)` | `12 (Handoff Rec)` | `True` | `24`（第六人外防锁兼替补挡拆指挥官） |
| **Giogios Balidis** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `0 (None)` | `True` | `74`（替补提速突击手流畅衔接推进） |
| **Anthony Mason** | PF | `9 (Post High)` | `13 (Handoff Pass)` | `11 (Cutter)` | `7 (P&R Roll Man)` | `False` | `82`（策应型防守锋线高纪律高位传切） |
| **Robert Williams** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `13 (Handoff Pass)` | `0 (None)` | `False` | `86`（护筐吃饼中锋严格顺下空接终结） |
| **Isaiah Livers** | SF | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（高产空间锋线严格外弹定点投射） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Terry Porter** 出场 **34 分钟**、第二核心 **Arvydas Sabonis** 出场 **32–34 分钟**、第三核心 **Drazen Petrovic** 出场 **30–32 分钟**；
   - 常规轮换严格锁定为 9 人，保障 **Jrue Holiday**（`24–26 分钟`）、**Robert Williams**（`18–20 分钟`）、**Anthony Mason**（`16–18 分钟`）与 **Isaiah Livers**（`14–16 分钟`）稳定承担衔接段防守与空间任务，避免多后卫均摊稀释核心统治力。
2. **无形资产逆向求解边界**：
   - 核心与首发框架（Terry Porter, Arvydas Sabonis, Drazen Petrovic, Deni Avdija, Jerome Kersey）无形资产维持在 `82–96` 之间以锁定先发；
   - 核心功能替补（Jrue Holiday, Robert Williams, Anthony Mason, Isaiah Livers）控制在 `70–78`，重点提升 Holiday 的收官及交叉时段上场权重；
   - 防守横移偏弱或边缘替补球员（Mikael Nojowitz `pdef 50`, Derek Strong `pdef 42`, Kevin Duckworth `lat 28`, Mark Bryant `lat 29`, Donta Benjamin, Danny Young, Cliff Robinson）无形资产压制至 `26–44`，防止系统 AI 过度使用低机动性内线或破坏后场轮换上限。
