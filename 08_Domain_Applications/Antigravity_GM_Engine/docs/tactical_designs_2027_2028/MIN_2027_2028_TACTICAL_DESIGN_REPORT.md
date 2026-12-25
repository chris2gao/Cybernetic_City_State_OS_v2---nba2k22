# 明尼苏达森林狼 (MIN) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `26` (`Timberwolves Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**LaMelo Ball**（影响力评分 `127.16`，`3PT 96 / 中投 95 / 突破上篮 93 / 控球 99 / 传球精准度 95 / 传球智商 92 / 传球视野 88 / 外防 85 / 抢断 82 / 造犯规 82 / 体力 93`，持有 HOF `底角专家`、`触球即投大师`、`第一步大师`、`球场指挥官` 及 Gold `脚踝终结者`、`十美分`、`盗球者`、`卡位大师`、`抢断专家`、`滑行终结者`、`无限运球`、`穿针引线`、`热区猎手`、`高产射手`、`剥球大师` 等共 47 枚徽章），具备联盟顶级的超远投射牵制、全视野持球挡拆发牌与节奏掌控力。
* **第二核心与二号终结点**：**Tyrone Corbin**（影响力评分 `123.85`，`中投 94 / 近投 93 / 突破上篮 95 / 3PT 79 / 控球 84 / 传球智商 87 / 外防 97 / 横移 91 / 抢断 91 / 速度 90 / 造犯规 99`，持有 HOF `永动机` 及 Gold `盗球者`、`绕掩护高手`、`死亡缠绕`、`抢断专家`、`无球烦人精` 共 21 枚徽章），是全联盟最稀缺的顶级双能锋线锁定点兼二次进攻发起核心。
* **第三核心与侧翼攻坚矛头**：**Anthony Edwards**（影响力评分 `118.28`，`3PT 86 / 中投 86 / 突破上篮 93 / 突破扣篮 84 / 控球 82 / 外防 83 / 力量 83 / 速度 81`，持有 HOF `隔扣达人` 及 Gold `死亡缠绕`、`滑行终结者`、`第一步大师`、`关键射手`、`急停大师` 共 23 枚徽章），提供强硬的三威胁爆破、转换冲筐与无球强侧惩罚火力。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **LaMelo Ball**
  - 首发 SG: **Anthony Edwards**
  - 首发 SF: **Tyrone Corbin**
  - 首发 PF: **Jaden McDaniels**（影响力 `90.64`，`3PT 88 / 中投 85 / 近投 86 / 外防 92 / 抢断 78 / 盖帽 73`，持有 Gold `死亡缠绕`、`脚踝护具`、`威慑干扰` 共 9 枚徽章，顶级 3&D 空间四号位）
  - 首发 C: **Rudy Gobert**（影响力 `76.07`，`内防 96 / 盖帽 89 / 前板 88 / 后板 94 / 力量 80 / 原地扣篮 75 / 3PT 25 / 控球 25`，持有 Gold `铜墙铁壁`、`长传发球`、`护筐精英`、`绕掩护高手`、`卡位大师`、`防守核心` 共 20 枚徽章，护筐顺下巨盾）
* **主要轮换席深度 (Key Rotation)**：森林狼拥有全联盟最豪华的替补后场与锋线深度——**Dexter Shouse**（影响力 `124.51` 全队第二，`中投 99 / 近投 98 / 3PT 85 / 控球 96 / 传球精准度 96 / 传球智商 95 / 外防 81`，持有 HOF `接球投篮`、`十美分`、`穿针引线` 共 22 枚徽章，超级第六人双能卫）、**Chris Jackson**（影响力 `122.24`，`中投 98 / 3PT 85 / 控球 95 / 传球精准度 97`，持有 HOF `接球投篮`、`十美分`、`穿针引线`、`球场指挥官`）、**Jonathan Kuminga**（`94.77`，`突破上篮 90 / 突破扣篮 86 / 3PT 79 / 后板 82 / 造犯规 86`，Gold `无畏终结者/隔扣达人/滑行终结者/无限起飞` 冲框锋线）、**Ayo Dosunmu**（`87.40`，`3PT 91 / 中投 98 / 控球 93 / 外防 83`）、**Pooh Richardson**（`85.42`，`控球 85 / 传球精准度 87 / 3PT 78`）、**Tony Campbell**（`84.57`，`中投 87 / 突破扣篮 82 / 外防 77`）、**Nah'Shon Hyland**（`83.81`，`3PT 90 / 中投 91 / 控球 91`）及空间四号位 **Greg Whittington**（`95 3PT`）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PERIMETER_CENTRIC_OFFBALL_GRAVITY_AND_STAGGERED_PLAYMAKING` | **BPTI 机制底座**：`R2-P-MOTION_PERIMETER_GRAVITY`（`MOTION_READ_REACT` + `SPREAD_PICK_AND_ROLL` + `DEFENSE_FIRST_RIM_PROTECTION`）
* **主建队路线**：**【外线重力传切 + 巨盾挡拆护筐流】以 LaMelo Ball（`96 3PT / 99 控球 / 95 传球`）为核心轴，搭配 Anthony Edwards（`86 3PT / HOF 隔扣达人`）、Tyrone Corbin（`97 外防 / 94 中投`）与 Jaden McDaniels（`88 3PT / 92 外防`）构建 4 射 1 巨盾空间阵型；利用 Rudy Gobert（`Gold 铜墙铁壁 / 96 内防 / 89 盖帽`）高质量掩护与沉退护筐，通过连续 Hammer/Floppy/Stagger 三分跑位及 5-Out 外弹撕裂对手外线防线，同时严控替补后场持球手（Dexter Shouse / Chris Jackson / Ayo Dosunmu / Nah'Shon Hyland）错峰出场时间避免后卫拥挤踩踏**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:10 / PICK_AND_ROLL:6 / PICK_AND_POP:5 / ISOLATION:3 / CUTTING:2 / HANDOFF:2`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Perimeter Centric`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 2` — **Get Shooters Open (为射手跑位)** | `POE_Offense_2 = 8 (Neutral Offense Tempo)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`16 (WARRIORS) → 18 (FLOW) → 21 (PACE) → 5 (FOUR_OUT)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 73`（甜蜜点 `[70, 76]`），`Tempo: 64–70`，`BenchDepth: 9`，`BenchUtilization: 67`，`ZoneUsage: 8`，`HelpDefense: 48`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **4/5** 名有效三分射手（3PT 能力值 ≥ 78：LaMelo Ball `96`、Jaden McDaniels `88`、Anthony Edwards `86`、Tyrone Corbin `79`），中锋 Rudy Gobert 专职 `Gold 铜墙铁壁` 掩护顺下、`88 前板` 补篮与 `96 内防` 护筐。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**17 / 38**（Regular 15 条 + Bench 槽 30 `QUICK KNICKS 3` + Bench 槽 38 `FLOPPY`）。
  - 占比得分：**44.7%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核算，远超 `Perimeter Centric` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 核验词条，排除 80 年代以前过时无三分战术。

1. **LaMelo Ball（C1 第一核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：五外大空间高位挡拆，发挥 LaMelo `96 3PT` 与 `95 传球` 的牵制半径，直塞底角或外弹射手。
   - `FIST 15 DOWN SPREAD` *(挡拆)*：先接下掩护再启动五外挡拆，配合 `HOF 第一步大师` 突破牵制后连线 Gobert 空接顺下。
   - `FIST 19 DRAG` *(挡拆)*：早攻转换拖曳挡拆，在防线未落位前抢投三分或喂球跟进侧翼。
   - `ISO 1 GO SIDE` *(单打)*：边路清空单挑，利用 `Gold 脚踝终结者` 惩罚对方错位换防。
   - `QUICK 3 IVERSON HAMMER` *(三分)*：艾弗森横切接弱侧底角锤子掩护，直接释放 `HOF 底角专家` 致命三分。
2. **Tyrone Corbin（C2 第二核心专属战术池，4 个）**：
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：侧翼双核挡拆破包夹，利用 Corbin `94 中投 / 95 上篮` 攻击短顺下或底角接应。
   - `ISO 12 SPLIT` *(单打)*：弱侧分球连接单打，惩罚比其矮小或横移偏慢的外线防守者。
   - `GIVE 52 MOTION` *(手递手)*：动态手递手起手接切入急停中投，发挥 `87 传球智商` 衔接串联。
   - `CUT 15 HORNS ALLEY` *(切入)*：牛角反跑空切吃饼，把 Corbin `90 速度 / 99 造犯规` 转化为禁区杀伤。
3. **Anthony Edwards（C3 第三核心专属战术池，3 个）**：
   - `QUICK 15 HAMMER` *(三分)*：强侧吸引协防后为 Edwards（`86 3PT / Gold 关键射手`）制造底角空位三分或直杀劈扣。
   - `QUICK 2 STS VEER` *(三分)*：二号位连环掩护外切三分，兼顾接球急停与假投强突。
   - `CUT 5 GIVE ALLEY` *(切入)*：释放 `HOF 隔扣达人` + `Gold 滑行终结者` 空中终结威胁。
4. **Dexter Shouse / Jonathan Kuminga / 替补火力组（核心替补战术池，3 个，装配入 Bench 槽）**：
   - `QUICK KNICKS 3` *(三分)*：专为 Dexter Shouse（`85 3PT`）、Ayo Dosunmu（`91 3PT`）与 Nah'Shon Hyland（`90 3PT`）设计的替补连续三分战术。
   - `FIST 21 SPREAD` *(挡拆)*：Dexter Shouse / Chris Jackson 领衔的替补五外高位挡拆。
   - `CUT 15 LOOP` *(切入)*：释放 Jonathan Kuminga（`Gold 隔扣达人 / 无限起飞`）的空切袭筐威力。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: Ball + Edwards + Corbin + McDaniels + Gobert)**：
   - **核心优势面**：外线四点 `79–96` 三分全空间拉满，外围有 Corbin（`97 外防`）+ McDaniels（`92 外防`）+ Ball（`85 外防`）三道铁闸，内线 Gobert（`96 内防 / 89 盖帽`）坐镇禁区，攻防兼备毫无短板。
   - **联动战术**：`QUICK 3 IVERSON HAMMER`、`FIST 15 5OUT SPREAD`、`FIST 15 DOWN SPREAD`、`QUICK 2 STS VEER`、`CUT 15 HORNS ALLEY`。
2. **阵容 B：衔接段阵 (Staggered: Ball/Shouse + Edwards/Dosunmu + Corbin + Kuminga + Gobert)**：
   - **核心优势面**：由 **Dexter Shouse**（`99 中投 / 96 控球 / HOF 十美分`）或 LaMelo 带领 **Jonathan Kuminga**（`90 上篮 / 86 扣篮`）与 **Ayo Dosunmu**（`91 3PT / 83 外防`），保持场均双持球发牌与高压外线换防。
   - **联动战术**：`FIST 19 DRAG`、`QUICK 12 HAMMER SNAP`、`FIST 5 SHORT 4 CNR`、`GIVE 52 MOTION`、`CUT 5 GIVE ALLEY`。
3. **阵容 C：纯替补提速阵 (Bench Unit: Shouse + Jackson/Hyland + Dosunmu + Kuminga + Whittington/Gobert)**：
   - **核心优势面**：Shouse（`HOF 穿针引线`）与 Chris Jackson（`97 传球`）双发动机驱动，配合 Hyland（`90 3PT`）、Dosunmu（`91 3PT`）、Greg Whittington（`95 3PT`）与 Kuminga（`86 扣篮`）打五外提速轰炸。
   - **联动战术**：`QUICK KNICKS 3`、`FIST 21 SPREAD`、`FIST 15 QUICK`、`GIVE HORNS QUICK`、`CUT 15 LOOP`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Ball + Edwards + Corbin + McDaniels + Gobert / Kuminga)**：
   - **核心优势面**：常规收官坚持五小或大核配 Gobert：Ball + Edwards + Corbin + McDaniels 提供无解错位单防与三分牵制，若对手采用极端五小可由 Kuminga 顶替 Gobert 无限换防。
   - **联动战术**：`ISO 1 END`、`ISO 1 GO END`、`FIST 5 END`、`QUICK 12 END`、`HIGH 4 PINCH END`、`PUNCH 32 FIST END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：设定为 **`48`**（推荐区间 `44–50`），依赖 Rudy Gobert（`96 内防 / 89 盖帽`）在禁区独自沉退收割，外线 McDaniels / Corbin / Ball 坚决紧贴射手避免过度协防漏底角。
* **`ZoneUsage` 联防使用率**：保持在 **`8`**（推荐区间 `5–12`），以人盯人换防为主轴，仅在 Gobert 休息或 Nah'Shon Hyland / Greg Whittington 等外防偏弱替补同时在场时短暂调用联防。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁后卫群过度拥挤踩踏（森林狼阵中汇聚 Ball/Shouse/Jackson/Edwards/Dosunmu/Richardson/Hyland 7 名后场），防守漏洞球员严格限时。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | LaMelo Ball + Anthony Edwards + Dexter Shouse / Chris Jackson / Ayo Dosunmu | 严禁三后卫同时长期拥挤踩踏：主控 Ball 34m、分卫 Edwards 32m；替补后卫群中优先保障 Dexter Shouse 18–20m、Dosunmu/Jackson 合计控在 `<= 12–14m`，其余时间由 Tyrone Corbin (`SF`) 与 Jonathan Kuminga (`PF/SF`) 吃下侧翼时间 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Greg Whittington (`pdef 42`) / Luke Tatum (`pdef 53`) / Loren Erickson (`pdef 46`) / Rudy Gobert (`lat 34`) | Whittington/Tatum/Erickson 严格压制在 `<= 10m` 垃圾时间或伤停补位；Rudy Gobert (`26–28m`) 凭借 `96 内防` 沉退护筐，严禁让其拉出外线单防后卫，决胜换防回合可由 Kuminga (`79 lat`) 接管 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | LaMelo Ball (`96 3PT`) / Anthony Edwards (`86 3PT`) / Jaden McDaniels (`88 3PT`) | 确保核心首发三位高产三分射手时间吃满 `30–34m`，搭配 Tyrone Corbin (`32–34m`, `79 3PT`) 维持 48 分钟持续外线压迫 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json` 与 `_KB_CANDIDATES_INDEX.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `QUICK 3 IVERSON HAMMER` | 三分 (3PT) | 艾弗森横切联动弱侧底角锤子三分 [pos:1/2/3/4/5] 适配 Ball / Edwards |
| 1 | `QUICK 12 HAMMER SNAP` | 三分 (3PT) | 双卫快打接底角锤子掩护投射 [pos:1/2/3/4/5] 适配 Ball / Edwards / Dosunmu |
| 2 | `QUICK 2 CHEST FLARE` | 三分 (3PT) | 胸前外弹掩护释放二号位接球三分 [pos:1/2/3/4/5] 适配 Edwards / Hyland |
| 3 | `QUICK 5OUT FLOPPY` | 三分 (3PT) | 五外站位双底线兜出三分 [pos:1/2/3/4/5] 适配 Ball / McDaniels |
| 4 | `QUICK 2 STS VEER` | 三分 (3PT) | 二号位连环掩护外切三分 [pos:1/2/3/4/5] 适配 Edwards / Shouse |
| 5 | `QUICK 15 HAMMER` | 三分 (3PT) | 一五挡拆突分弱侧底角锤子三分 [pos:1/2/3/4/5] 适配 Ball / McDaniels |
| 6 | `QUICK 32 HAWK` | 三分 (3PT) | 侧翼反跑与老鹰系双掩护三分 [pos:1/2/3/4/5] 适配 Corbin / Edwards |
| 7 | `QUICK 12 LOOP` | 三分 (3PT) | 绕圈长距离无球兜出三分 [pos:1/2/3/4/5] 适配 Ball / Edwards |
| 8 | `QUICK FLOPPY DBL` | 三分 (3PT) | 双重下掩护拉扯弱侧三分机会 [pos:1/2/3/4/5] 适配 McDaniels / Dosunmu |
| 9 | `QUICK 51 SPLIT` | 三分 (3PT) | 高位发牌弱侧分球交叉掩护三分 [pos:1/2/3/4/5] 适配 Gobert / Ball |
| 10 | `FIST 15 5OUT SPREAD` | 外弹三分 (Pick & Fade 3PT) | 五外展开一五挡拆外弹三分 [pos:1/2/3/4/5] 适配 Ball / McDaniels |
| 11 | `FIST 12 POP` | 外弹三分 (Pick & Fade 3PT) | 双卫挡拆假掩护外弹三分 [pos:1/2/3/4/5] 适配 Ball / Edwards |
| 12 | `FIST 21 POP` | 外弹三分 (Pick & Fade 3PT) | 二号位持球接控卫掩护外弹三分 [pos:1/2/3/4/5] 适配 Edwards / Ball |
| 13 | `FIST 91 GIVE` | 外弹三分 (Pick & Fade 3PT) | 连续手递手接外弹弧顶三分 [pos:1/2/3/4/5] 适配 Ball / Corbin |
| 14 | `FIST 15 FLAT` | 外弹三分 (Pick & Fade 3PT) | 平拉开高位挡拆外弹 [pos:1/2/3/4/5] 适配 Ball / Kuminga |
| 15 | `FIST 15 DOWN SPREAD` | 挡拆 (Pick & Roll) | 下掩护五外拉开一五挡拆顺下 [pos:1/3/4/5] 适配 Ball + Gobert |
| 16 | `FIST 19 DRAG` | 挡拆 (Pick & Roll) | 转换早攻拖曳掩护直击篮筐 [pos:1/2/3/4/5] 适配 Ball / Edwards |
| 17 | `FIST 5 SHORT 4 CNR` | 挡拆选项 (P&R Option) | 破包夹短顺下分球底角 [pos:1/3/4/5] 适配 Corbin / McDaniels |
| 18 | `FIST 45 CNR 5OUT` | 挡拆选项 (P&R Option) | 四五号位联动五外底角牵制 [pos:1/2/4/5] 适配 Kuminga / Gobert |
| 19 | `FIST 71 STS` | 挡拆选项 (P&R Option) | 连续掩护转持球挡拆攻击错位 [pos:1/2/3/5] 适配 Ball / Corbin |
| 20 | `FIST 25 SLIP 5OUT` | 挡拆 (Pick & Roll) | 五外站位二五挡拆提前滑切顺下 [pos:1/2/3/4/5] 适配 Edwards + Gobert |
| 21 | `ISO 1 GO SIDE` | 单打 (Isolation) | 边路清空单挑惩罚小打大 [pos:1/2/3/4/5] 适配 LaMelo Ball |
| 22 | `ISO 5OUT 2` | 单打 (Isolation) | 五外拉开二号位弧顶单打爆破 [pos:1/2/3/4/5] 适配 Anthony Edwards |
| 23 | `ISO 12 SPLIT` | 单打 (Isolation) | 弱侧牵制后翼侧单挑攻坚 [pos:1/2/3/5] 适配 Tyrone Corbin |
| 24 | `CUT 15 HORNS ALLEY` | 切入 (Cutter) | 牛角起手反跑空接吃饼 [pos:1/2/4/5] 适配 Edwards / Gobert / Kuminga |
| 25 | `CUT 5 GIVE ALLEY` | 切入 (Cutter) | 五号位递手反跑底线空接 [pos:1/2/3/4/5] 适配 Gobert / Kuminga |
| 26 | `GIVE 52 MOTION` | 手递手 (Handoff) | 动态高位手递手衔接射手急停 [pos:1/2/3/4/5] 适配 Gobert -> Edwards / Ball |
| 27 | `GIVE 42 PITCH` | 手递手 (Handoff) | 四号位边翼递手接投或突破 [pos:1/2/3/4/5] 适配 McDaniels / Corbin |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `QUICK KNICKS 3` | 三分 (3PT) | Dexter Shouse / Dosunmu / Hyland 替补连续三分 [pos:1/2/3/4/5] |
| 31 | `FIST 21 SPREAD` | 挡拆 (Pick & Roll) | Shouse / Jackson 替补五外双卫挡拆 [pos:1/2/3/4/5] |
| 32 | `FIST 15 QUICK` | 挡拆选项 (P&R Option) | 替补快速一五挡拆分球 [pos:1/2/4/5] |
| 33 | `GIVE HORNS QUICK` | 手递手 (Handoff) | 牛角简洁手递手接球急停 [pos:2/3/4/5] |
| 34 | `CUT 15 LOOP` | 切入 (Cutter) | Kuminga / Gobert 替补绕圈空切吃饼 [pos:1/2/4/5] |
| 35 | `ISO 3 QUICK` | 单打 (Isolation) | Corbin / Kuminga 衔接段侧翼快速单打 [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 END` | 末段关键球 (Endgame) | LaMelo Ball 弧顶清空读秒单挑终结 |
| 51 | `ISO 1 GO END` | 末段关键球 (Endgame) | Ball / Edwards 边线强突制造杀伤或绝杀 |
| 52 | `FIST 5 END` | 末段关键球 (Endgame) | Ball + Gobert / Kuminga 末段高位挡拆 |
| 53 | `QUICK 12 END` | 末段关键球 (Endgame) | LaMelo Ball / Edwards / Dosunmu 兜出三分绝杀 |
| 54 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | Corbin / McDaniels 肘区策应手递手决胜 |
| 55 | `PUNCH 32 FIST END` | 末段关键球 (Endgame) | Corbin 背身假动作衔接后场双核挡拆终结 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `QUICK 3 IVERSON HAMMER`（三分 (3PT)）
2. `QUICK 12 HAMMER SNAP`（三分 (3PT)）
3. `QUICK 2 STS VEER`（三分 (3PT)）
4. `QUICK 15 HAMMER`（三分 (3PT)）
5. `FIST 15 5OUT SPREAD`（外弹三分 (Pick & Fade 3PT)）
6. `FIST 12 POP`（外弹三分 (Pick & Fade 3PT)）
7. `FIST 15 DOWN SPREAD`（挡拆 (Pick & Roll)）
8. `ISO 1 GO SIDE`（单打 (Isolation)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`，前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **LaMelo Ball** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `12`（C1核心高自由度控场与挡拆阅读） |
| **Anthony Edwards** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `1 (Isolation)` | `11 (Cutter)` | `True` | `22`（C3三威胁爆破核心适度自由发挥） |
| **Tyrone Corbin** | SF | `4 (P&R Handler)` | `1 (Isolation)` | `11 (Cutter)` | `14 (3 PT)` | `True` | `16`（C2双能创造核心低纪律自主决策） |
| **Jaden McDaniels** | PF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `84`（3&D首发空间四号位严格执行无球战术） |
| **Rudy Gobert** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `13 (Handoff Pass)` | `0 (None)` | `False` | `86`（护筐巨盾严格执行掩护顺下与策应） |
| **Dexter Shouse** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `1 (Isolation)` | `True` | `20`（第六人持球核心自由串联替补） |
| **Chris Jackson** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `0 (None)` | `True` | `24`（替补控卫高效主导挡拆与投射） |
| **Jonathan Kuminga** | PF | `11 (Cutter)` | `7 (P&R Roll Man)` | `14 (3 PT)` | `4 (P&R Handler)` | `False` | `74`（冲击型锋线优先空切顺下兼顾弱侧三分） |
| **Ayo Dosunmu** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `4 (P&R Handler)` | `11 (Cutter)` | `False` | `84`（3&D替补双能卫严格执行外线无球跑位） |
| **Nah'Shon Hyland** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `82`（外线微波炉严格执行绕掩护接球三分） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **LaMelo Ball** 出场 **34 分钟**、第二核心 **Tyrone Corbin** 出场 **33 分钟**、第三核心 **Anthony Edwards** 出场 **32 分钟**；
   - 常规轮换严格锁定为 9 人，重点赋予 **Dexter Shouse**（`18–20 分钟`）、**Jonathan Kuminga**（`20–22 分钟`）与 **Ayo Dosunmu**（`16–18 分钟`）错峰衔接时间，压制 **Chris Jackson / Pooh Richardson / Nah'Shon Hyland** 之间不必要的同位置时间均摊。
2. **无形资产逆向求解边界**：
   - 核心与首发框架（LaMelo Ball, Tyrone Corbin, Anthony Edwards, Jaden McDaniels, Rudy Gobert）无形资产维持在 `84–96` 之间锁定先发；
   - 核心功能替补（Dexter Shouse, Jonathan Kuminga, Ayo Dosunmu）设定在 `68–76`，避免 Chris Jackson 与 Pooh Richardson 同时高权重导致三控卫踩踏；
   - 外防薄弱与边缘深度球员（Greg Whittington `pdef 42`, Luke Tatum `pdef 53`, Loren Erickson `pdef 46`, Doug West, Ömer Akyel）无形资产压制至 `26–42`，防止系统 AI 过度分散后场时间或暴露外围防线漏洞。
