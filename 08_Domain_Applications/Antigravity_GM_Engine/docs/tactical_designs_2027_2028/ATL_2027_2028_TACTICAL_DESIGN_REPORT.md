# 亚特兰大老鹰 (ATL) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `7` (`Hawks Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Spud Webb**（影响力评分 `121.94`，`控球 99 / 突破上篮 92 / 突破扣篮 87 / 3PT 84 / 中投 89 / 速度 91 / 敏捷 93 / 弹跳 91 / 持球速度 91 / 传球智商 85`，持有 HOF `脚踝终结者` 及 Gold `第一步大师`、`控球大师`、`急停大师`、`紧凑控球`、`超速推进`、`杂技演员`、`巨人杀手`、`滑行终结者`、`无限起飞`、`球场指挥官` 共 22 枚徽章），具备联盟顶级的极速持球撕裂、挡拆指挥与三威胁干拔爆破能力。
* **第二核心与二号终结点**：**Josh Christopher**（影响力评分 `90.75`，`突破上篮 97 / 3PT 90 / 中投 87 / 突破扣篮 87 / 加速 91 / 速度 89 / 横移 84 / 控球 80 / 传球精准度 74`，持有 Gold `巨人杀手`、`滑行终结者` 及 Silver `杂技演员`），是全队最致命的无球/二次持球三分炮台兼转换劈扣终结者。
* **第三核心与内线轴心**：**Kevin Willis**（影响力评分 `88.97`，`前板 96 / 后板 95 / 内防 90 / 力量 93 / 造犯规 91 / 近投 88 / 背身勾手 80 / 背身后仰 78 / 原地扣篮 78 / 中投 75`，持有 HOF `卡位大师`、`抢位专家` 及 Gold `铜墙铁壁`、`补篮之王`、`长传发球`、`威慑者`、`篮板痴汉`、`低位防守大师`、`永动机` 共 17 枚徽章），虽无三分射程（`3PT 34`），但凭借顶级厚实掩护墙与毁灭性前场篮板压迫为外线创造海量二次进攻机会。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Spud Webb**
  - 首发 SG: **Josh Christopher**
  - 首发 SF: **Josh Green**（`3PT 86 / 中投 88 / 突破上篮 87 / 突破扣篮 81 / 外防 81 / 横移 85 / 加速 95`，运动型 3&D 首发侧翼兼弱侧领防箭头）
  - 首发 PF: **Kevin Willis**
  - 首发 C: **Brook Sharp**（`中投 81 / 近投 80 / 原地扣篮 80 / 前板 89 / 后板 81 / 力量 82 / 体力 99 / 3PT 65`，持有 Bronze `补篮之王`，具备中距离外弹与吃饼顺下的年轻中锋）
* **主要轮换席深度 (Key Rotation)**：老鹰拥有全联盟最豪华的功能型替补侧翼与冲框群——**Leslie Houston**（影响力 `95.40` 全队第二，`外防 98 / 速度 98 / 弹跳 96 / 横移 94 / 抢断 93 / 3PT 81 / 中投 87`，持有 HOF `永动机` + Gold `死亡缠绕`、`盗球者`、`追帽大师`、`无球烦人精`，实打实的精英外线铁闸）、**Luguentz Dort**（`93.44`，`外防 88 / 横移 87 / 突破扣篮 84 / 3PT 78`，Gold `威慑干扰/无球烦人精/拼抢专家` 12 枚徽章锁死对方持球核心）、**Jalen Johnson**（`90.98`，`3PT 85 / 突破上篮 92 / 突破扣篮 85 / 传球 74`，Gold `隔扣达人`、`下坡冲刺`、`无限起飞` 空间型冲框四号位）、**Steve Burtt**（`83.99`，`中投 87 / 突破上篮 86 / 外防 84 / 控球 82 / 传球 81` 稳健双能卫）、**Nickeil Alexander-Walker**（`82.60`，`中投 91 / 控球 88 / 3PT 82` 替补投射组织点）、**Corey Kispert**（`80.96`，`3PT 88` 纯无球射手）、**Onyeka Okongwu**（`74.71`，`突破上篮 97 / 原地扣篮 90 / 盖帽 86 / 前板 91 / 内防 78`，Gold `空接终结者`、`巨人杀手`、`滑行终结者` 护框终结中锋），以及 **Dorian Finney-Smith**（`3PT 82 / Gold 拼抢专家`）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PACE_SPACE_TURBO_SLASH_AND_SPRAY_STAGGERED_LOCK` | **BPTI 机制底座**：`R2-P-SPREAD_PNR_PACE_SPACE`（`SPREAD_PICK_AND_ROLL` + `MOTION_READ_REACT` + `TRANSITION` + `HELP_ROTATE`）
* **主建队路线**：**【极速挡拆外弹 + 错峰双铁闸护航空间流】以 Spud Webb（`99 控球 + 91 速度 + Gold 铜墙铁壁掩护配合`）与 Josh Christopher（`90 3PT + 97 上篮`）为双速引擎，利用 Kevin Willis（`Gold 铜墙铁壁`）的高质量掩护顺下/抓前板与 Jalen Johnson / Brook Sharp 的外弹拉空禁区，海量触发无球掩护三分与反跑空接；鉴于首发外防相对偏弱（Webb `75` / Christopher `73` / Sharp `36`），通过高替补权重将 Leslie Houston（`98 外防`）、Luguentz Dort（`88 外防`）与 Onyeka Okongwu（`86 盖帽`）错峰衔接并锁定收官防守阵，实现攻防转换与外线火力双压制**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:8 / PICK_AND_ROLL:6 / PICK_AND_POP:6 / CUTTING:3 / HANDOFF:2 / ISOLATION:2 / POST_ATTACK:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 2` — **Get Shooters Open (为射手跑位)** | `POE_Offense_2 = 8 (Neutral Offense Tempo)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 74`（甜蜜点 `[70, 76]`），`Tempo: 68–74`，`BenchDepth: 9 / BenchUtilization: 68`，`ZoneUsage: 10 / HelpDefense: 46`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名有效三分射手（3PT 能力值 ≥ 78：Josh Christopher `90`、Josh Green `86`、Spud Webb `84`；中锋 Brook Sharp 具备 `81 中投 / 65 3PT` 的外弹牵制，Kevin Willis 专职 `Gold 铜墙铁壁` 掩护顺下与 `96 前板` 二次终结；替补衔接段更可摆出 4 射 1 内或五外高射阵容）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**17 / 38**。
  - 占比得分：**44.7%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核算，远超 `Pace & Space` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 核验词条，排除 80 年代以前过时无三分战术。

1. **Spud Webb（C1 第一核心专属战术池，5 个）**：
   - `FIST 51 HAWK` *(挡拆外弹三分)*：老鹰系高位外弹挡拆，让 Spud 借 Kevin Willis 厚实掩护突破牵制协防后分球外弹射手，或自主急停跳投。
   - `FIST 15 DOWN SPREAD` *(挡拆)*：五外空间下掩护接高位挡拆，最大化 Spud `99 控球` + `Gold 第一步大师` 直线突破篮下走廊。
   - `FIST 19 DRAG` *(挡拆)*：早攻转换拖曳掩护，直接释放 `91 速度 / 91 持球速度` 冲击错位未稳的退防阵型。
   - `ISO 1 GO SIDE` *(单打)*：边路清空单挑，充分发挥 `HOF 脚踝终结者` + `Gold 紧凑控球` 惩罚对手小防大或慢速后卫。
   - `GIVE 43 HAWKS ELBOW` *(手递手)*：肘区发牌连接双卫手递手，避免 Spud 长期持球陷入包夹陷阱。
2. **Josh Christopher（C2 第二核心专属战术池，4 个）**：
   - `QUICK HAWK 2` *(三分)*：老鹰专属无球连环掩护三分，直接释放 Christopher `90 3PT` 的强侧接球投射火力。
   - `QUICK 15 HAMMER` *(三分)*：强侧突分联动弱侧底角锤子掩护，在 Spud 吸引协防后为 Christopher / Green 创造空位底角三分。
   - `FIST 25 OUT` *(挡拆外弹三分)*：二号位持球挡拆外弹选项，发挥其 `97 突破上篮` + `87 扣篮` 与 `90 3PT` 的双威胁。
   - `CUT HAWKS 15 ALLEY` *(切入)*：老鹰专属牛角空切空接，将 Christopher `87 扣篮 / 87 弹跳` 与 `Gold 滑行终结者` 转化为轻松篮下吃饼。
3. **Kevin Willis（C3 第三核心/内线轴专属战术池，3 个）**：
   - `FIST 5 SLIP DIVE` *(挡拆)*：利用 Willis `Gold 铜墙铁壁` 吸引夹击后顺下直插篮下，发挥 `88 近投 / 91 造犯规`。
   - `PUNCH 5 DIVE` *(低位背身)*：在对手摆出小阵容时，利用 Willis `80 勾手 / 78 后仰 / 93 力量` 惩罚低位错位并吸引协防出球。
   - `FIST 15 ELBOW` *(挡拆选项)*：肘区枢纽挡拆起手，兼顾内线掩护切入与弱侧射手连线。
4. **Leslie Houston / Jalen Johnson / 替补火力组（核心轮换战术池，3 个，装配入 Bench 槽）**：
   - `FIST 21 NASH` *(挡拆外弹三分)*：替补控卫串联 Jalen Johnson（`85 3PT`）与 Dorian Finney-Smith（`82 3PT`）的快节奏纳什外弹。
   - `QUICK KNICKS 3` *(三分)*：专为 Corey Kispert（`88 3PT`）、Leslie Houston（`81 3PT`）与 Nickeil Alexander-Walker（`82 3PT`）设计的替补三分战术。
   - `CUT 15 LOOP` *(切入)*：释放 Onyeka Okongwu（`Gold 空接终结者 / 90 原地扣篮`）与 Luguentz Dort（`84 扣篮`）的空切袭筐威力。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: Webb + Christopher + Green + Willis + Sharp)**：
   - **核心优势面**：双核持球爆破与无球三分兼具，Willis `96/95 篮板` + `Gold 铜墙铁壁` 保障前后场篮板与掩护质量，Sharp 站位牵制不堵禁区。
   - **联动战术**：`FIST 51 HAWK`、`FIST 15 DOWN SPREAD`、`QUICK HAWK 2`、`QUICK 15 HAMMER`、`CUT HAWKS 15 ALLEY`。
2. **阵容 B：衔接段阵 (Staggered: Webb/Christopher + Houston + Dort + Jalen Johnson + Willis/Okongwu)**：
   - **核心优势面**：由 **Leslie Houston**（`98 外防 / 93 抢断`）与 **Luguentz Dort**（`88 外防`）组成铜墙铁壁外围双锁，搭档 **Jalen Johnson**（`85 3PT / 92 上篮`）打四外一内高速反击，彻底修补单防短板。
   - **联动战术**：`FIST 25 OUT`、`FIST 19 DRAG`、`QUICK 2 STS VEER`、`GIVE 43 HAWKS ELBOW`、`CUT SLICE 42 ALLEY`。
3. **阵容 C：纯替补提速阵 (Bench Unit: Burtt + NAW + Houston/Kispert + Jalen Johnson + Okongwu)**：
   - **核心优势面**：全空间跑轰与极限身体天赋对冲（Jalen Johnson + Okongwu 双空接威胁配 Kispert `88 3PT` / NAW `91 中投`），由 Steve Burtt（`81 传球 / 84 外防`）稳控节奏。
   - **联动战术**：`FIST 21 NASH`、`QUICK KNICKS 3`、`FIST 5 OUT`、`GIVE HORNS QUICK`、`CUT 15 LOOP`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Webb + Christopher + Houston + Jalen Johnson + Willis/Okongwu)**：
   - **核心优势面**：关键时刻换上全队最强外防大锁 **Leslie Houston**（`98 外防 / HOF 永动机`）与四号位空间终结点 **Jalen Johnson**（`85 3PT / 92 上篮`），兼顾 Spud + Christopher 双核末段单挑与无限换防弹性；若需保护后场篮板则保留 Kevin Willis。
   - **联动战术**：`ISO 1 END`、`ISO 1 GO END`、`FIST 5 END`、`QUICK 12 END`、`HIGH 4 PINCH END`、`PUNCH 32 FIST END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：设定为 **`46`**（推荐区间 `42–48`），在保护 Brook Sharp（`36 外防 / 73 内防`）与 Spud Webb（`75 外防`）被点名突破的同时，避免过度包夹放空对手三分射手。
* **`ZoneUsage` 联防使用率**：保持在 **`10`**（推荐区间 `8–12`），以人盯人为绝对主轴（充分发挥 Leslie Houston `98` + Luguentz Dort `88` + Josh Green `81` 的单防压迫力），仅在替补射手群（Kispert / Rodgers / Toscano）登场时短暂调用联防保护弱环。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁多后卫拥挤踩踏，外防漏洞球员严格限时与错位隐藏，保障外线大闸与核心射手出场时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Spud Webb + Josh Christopher + Steve Burtt / NAW | 主攻双核 Webb 34m、Christopher 33m；替补双卫 Steve Burtt 与 NAW 合计严格控在 `<= 28m`（轮换时间错开不叠三后卫）；Rodgers/Toscano 仅限垃圾时间或伤停替补 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Brook Sharp (`pdef 36`) / Darryl Toscano (`pdef 35`) / Drew Rodgers (`pdef 54`) | Toscano 与 Rodgers 严格压制在 `<= 8m` 垃圾时间；Brook Sharp 首发出场控制在 `20–24m` 且必须与 Willis/Houston/Green 搭档，决胜时刻由 Okongwu/Jalen Johnson 替换 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Josh Christopher (`90 3PT`) / Spud Webb (`84 3PT`) / Josh Green (`86 3PT`) | 确保核心首发三大射手时间吃满 `30–34m`，配合 Leslie Houston (`24–26m`, `81 3PT`) 与 Jalen Johnson (`24–26m`, `85 3PT`) 维持 48 分钟持续空间威胁 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json` 与 `_KB_CANDIDATES_INDEX.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 51 HAWK` | 外弹三分 (Pick & Fade 3PT) | Webb / Christopher 老鹰系挡拆外弹三分 [pos:1/2/3/4/5] |
| 1 | `FIST 25 OUT` | 外弹三分 (Pick & Fade 3PT) | Christopher / Webb 侧翼持球挡拆外弹三分 [pos:1/2/3/4/5] |
| 2 | `FIST 92 SIDE` | 外弹三分 (Pick & Fade 3PT) | 边路挡拆联动 Jalen Johnson / Sharp 外弹投射 [pos:1/2/3/4/5] |
| 3 | `FIST 14 HORNS` | 外弹三分 (Pick & Fade 3PT) | 牛角双高挡拆外弹寻找外线射手 [pos:1/2/3/4/5] |
| 4 | `FIST 41 ELBOW RIP` | 外弹三分 (Pick & Fade 3PT) | 肘区背掩护转弧顶外弹三分 [pos:1/2/3/4/5] |
| 5 | `FIST 15 FLAT` | 外弹三分 (Pick & Fade 3PT) | 高位平拉开挡拆外弹制造大空位三分 [pos:1/2/3/4/5] |
| 6 | `QUICK HAWK 2` | 三分 (3PT) | 老鹰系无球连环掩护专打 Christopher / Green 三分 [pos:1/2/3/4/5] |
| 7 | `QUICK 15 HAMMER` | 三分 (3PT) | 强侧突分吸引协防后弱侧底角锤子三分 [pos:1/2/3/4/5] |
| 8 | `QUICK 2 STS VEER` | 三分 (3PT) | 二号位连环掩护外切接球三分 [pos:1/2/3/4/5] |
| 9 | `QUICK 32 HORNS` | 三分 (3PT) | 牛角高位假手递手侧翼兜出三分 [pos:1/2/3/4/5] |
| 10 | `QUICK 42 HORNS` | 三分 (3PT) | 四号位牛角掩护释放二三号位无球三分 [pos:1/2/3/4/5] |
| 11 | `QUICK 53 ANGLE` | 三分 (3PT) | 五号位斜角掩护为翼侧射手拉开空档 [pos:1/2/3/4/5] |
| 12 | `QUICK 2 SLIP 15` | 三分 (3PT) | 假掩护滑切牵制防线后外线反跑三分 [pos:1/2/3/4/5] |
| 13 | `QUICK 2 SPLIT FIST` | 三分 (3PT) | 强弱侧交叉掩护分球三分衔接高位挡拆 [pos:1/2/3/4/5] |
| 14 | `FIST 15 DOWN SPREAD` | 挡拆 (Pick & Roll) | 下掩护后五外拉开，Spud Webb 直线突破顺下 [pos:1/2/3/4/5] |
| 15 | `FIST 19 DRAG` | 挡拆 (Pick & Roll) | 早攻拖曳掩护，充分利用 Webb / Christopher 速度冲击 [pos:1/2/3/4/5] |
| 16 | `FIST 5 SLIP DIVE` | 挡拆 (Pick & Roll) | Kevin Willis / Okongwu 假掩护直接顺下暴扣 [pos:1/2/3/4/5] |
| 17 | `FIST 25 QUICK 2` | 挡拆选项 (P&R Option) | 双卫交接转二五号位高位快速挡拆 [pos:1/2/3/4/5] |
| 18 | `FIST 45 CNR 5OUT` | 挡拆选项 (P&R Option) | 五外底角联动挡拆，破包夹直找底角射手 [pos:1/2/3/4/5] |
| 19 | `FIST 15 ELBOW` | 挡拆选项 (P&R Option) | 肘区接应后双侧挡拆选择，兼顾顺下与外传 [pos:1/2/3/4/5] |
| 20 | `CUT HAWKS 15 ALLEY` | 切入 (Cutter) | 老鹰专属空切空接，释放 Christopher / Johnson / Okongwu 空中终结 [pos:1/2/4/5] |
| 21 | `CUT SLICE 42 ALLEY` | 切入 (Cutter) | 斜切背掩护空接，惩罚过度追防外线射手的防线 [pos:1/2/3/5] |
| 22 | `CUT 13 ALLEY` | 切入 (Cutter) | 侧翼反跑底线空接暴扣 [pos:1/3/4/5] |
| 23 | `GIVE 43 HAWKS ELBOW` | 手递手 (Handoff) | 老鹰系肘区轴心手递手快速出球 [pos:1/2/3/4/5] |
| 24 | `GIVE 52 MOTION` | 手递手 (Handoff) | 五号位高弧顶动态手递手连接射手急停 [pos:1/2/3/4/5] |
| 25 | `ISO 4 WING` | 单打 (Isolation) | 边翼清空单打，由 Jalen Johnson / Christopher 攻击错位 [pos:1/2/3/4/5] |
| 26 | `ISO 1 GO SIDE` | 单打 (Isolation) | Spud Webb (`HOF 脚踝终结者`) 边路单挑硬解 [pos:1/2/3/4/5] |
| 27 | `PUNCH 5 DIVE` | 低位背身 (Post Low) | Kevin Willis (`80 勾手 / 88 近投`) 低位强吃顺下反制小阵容 [pos:1/2/3/4/5] |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 21 NASH` | 外弹三分 (Pick & Fade 3PT) | NAW / Burtt 推快节奏纳什挡拆外弹 Jalen Johnson (`85 3PT`) [pos:1/2/3/4/5] |
| 31 | `QUICK KNICKS 3` | 三分 (3PT) | Corey Kispert (`88 3PT`) / Leslie Houston (`81 3PT`) 替补连续三分 [pos:1/2/3/4/5] |
| 32 | `FIST 5 OUT` | 挡拆 (Pick & Roll) | 替补五外拉开挡拆，Okongwu (`97 上篮 / 90 原地扣篮`) 顺下终结 [pos:1/2/3/4/5] |
| 33 | `GIVE HORNS QUICK` | 手递手 (Handoff) | 替补双卫牛角简洁手递手接球急停 [pos:1/2/3/4/5] |
| 34 | `CUT 15 LOOP` | 切入 (Cutter) | 替补绕圈空切配合 Okongwu (`Gold 空接终结者`) 吃饼 [pos:1/2/4/5] |
| 35 | `HIGH 15 WIDE` | 高位背身 (Post High) | Jalen Johnson / Juan Carlos Santiago 高位宽拉策应面筐攻击 [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 END` | 末段关键球 (Endgame) | Spud Webb (`99 控球 / HOF 脚踝终结者`) 末节清空单挑 |
| 51 | `ISO 1 GO END` | 末段关键球 (Endgame) | Webb / Christopher 边线发球直杀单打终结 |
| 52 | `FIST 5 END` | 末段关键球 (Endgame) | Spud Webb + Kevin Willis / Jalen Johnson 读秒高位挡拆 |
| 53 | `QUICK 12 END` | 末段关键球 (Endgame) | Josh Christopher (`90 3PT`) / Josh Green (`86 3PT`) 末段接球绝杀 |
| 54 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | Jalen Johnson 肘区策应手递手寻找双核三分或切入终结 |
| 55 | `PUNCH 32 FIST END` | 末段关键球 (Endgame) | 错位低位惩罚或假背身转外线接应决胜投篮 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 51 HAWK`（外弹三分 (Pick & Fade 3PT)）
2. `FIST 25 OUT`（外弹三分 (Pick & Fade 3PT)）
3. `QUICK HAWK 2`（三分 (3PT)）
4. `QUICK 15 HAMMER`（三分 (3PT)）
5. `FIST 15 DOWN SPREAD`（挡拆 (Pick & Roll)）
6. `FIST 19 DRAG`（挡拆 (Pick & Roll)）
7. `CUT HAWKS 15 ALLEY`（切入 (Cutter)）
8. `GIVE 43 HAWKS ELBOW`（手递手 (Handoff)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`，前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Spud Webb** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `12`（C1绝对核心自由发挥与挡拆阅读） |
| **Josh Christopher** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `11 (Cutter)` | `1 (Isolation)` | `True` | `16`（C2双核射手兼持球创造自由发挥） |
| **Josh Green** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `84`（3&D首发侧翼高纪律跑无球战术） |
| **Kevin Willis** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `80`（C3掩护墙与篮板/低位轴心严格执行） |
| **Brook Sharp** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `9 (Post High)` | `13 (Handoff Pass)` | `False` | `84`（年轻首发中锋严格顺下外弹掩护） |
| **Leslie Houston** | SG/SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `4 (P&R Handler)` | `False` | `84`（外线第一大闸兼3&D高纪律定点空切） |
| **Luguentz Dort** | SG/SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `86`（外围防守锁严格执行无球掩护切入） |
| **Jalen Johnson** | PF/SF | `14 (3 PT)` | `11 (Cutter)` | `7 (P&R Roll Man)` | `4 (P&R Handler)` | `True` | `72`（第六人空间型锋线兼顾快攻与外弹） |
| **Nickeil Alexander-Walker** | PG/SG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `0 (None)` | `True` | `68`（替补组织分卫流畅衔接挡拆与投射） |
| **Steve Burtt** | PG | `4 (P&R Handler)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `True` | `70`（替补稳健控卫以中投和挡拆发牌为主） |
| **Onyeka Okongwu** | C/PF | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `84`（护框吃饼中锋严格执行空接与顺下） |
| **Corey Kispert** | SG/SF | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `88`（纯无球神射高纪律绕掩护兜出投篮） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Spud Webb** 出场 **34 分钟**、第二核心 **Josh Christopher** 出场 **33 分钟**、第三核心 **Kevin Willis** 出场 **30–32 分钟**；
   - 常规轮换严格锁定为 9–10 人，重点提升 **Leslie Houston**（`24–26 分钟`）、**Jalen Johnson**（`24–26 分钟`）与 **Luguentz Dort**（`20–24 分钟`）的衔接段及决胜时刻权重，压低 **Brook Sharp**（`20–24 分钟`）对位短板暴露窗口，避免多后卫均摊稀释核心统治力。
2. **无形资产逆向求解边界**：
   - 核心与首发框架（Spud Webb, Josh Christopher, Kevin Willis, Josh Green, Brook Sharp）无形资产维持在 `82–96` 之间以锁定先发；
   - 核心功能替补（Leslie Houston, Jalen Johnson, Luguentz Dort, Nickeil Alexander-Walker, Steve Burtt）控制在 `70–78` 保障充足轮换时间，其中防线大闸 Leslie Houston 可优先给足权重；
   - 边缘替补及外防极度薄弱球员（Darryl Toscano `35 外防`, Drew Rodgers `54 外防`, Jon Koncak, Juan Carlos Santiago）无形资产压制至 `28–45`，防止系统 AI 过度使用低防线阵容。
