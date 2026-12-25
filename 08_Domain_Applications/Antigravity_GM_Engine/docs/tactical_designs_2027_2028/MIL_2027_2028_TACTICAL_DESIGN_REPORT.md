# 密尔沃基雄鹿 (MIL) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2027-28 Bespoke Swarm Calibration)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `1` (`Bucks Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Alvin Robertson**（战力影响分 `110.07`，场上攻防绝对大核），拥有外防 `94` / 抢断 `96` + 双紫章（`PickPocket` / `PickDodger`）与 7 枚金防徽章（`Clamps`, `Interceptor`, `OffBallPest`, `AnkleBraces`, `Menace`, `BallStripper`, `Hustler`）的 DPOY 级外线压迫力；进攻端以中投 `85` / 近投 `82` / 控球 `81` / 力量 `76` 的下坡突破、后卫背身与抢断反击制造主要战术牵引力（三分仅 `68`，严禁将其当纯无球射手使用）。
* **第二核心与二号终结点**：**Tyler Herro**（战力影响分 `101.57`，全队第一得分手，29 枚进攻徽章），三分 `89` / 中投 `89` / 上篮 `88` / 接球手 `93` / 控球 `80`，兼具 `CatchAndShoot`、`CornerSpecialist`、`StopAndPop`、`Blinders`、`CircusThrees`、`MismatchExpert`、`Chef`、`LimitlessSpotUp` 与 `SlitheryFinisher`，担任超级第六人及决胜时刻第一外线投射与借掩护硬解终端。
* **第三核心与顶级 3D 终结侧翼**：**Saddiq Bey**（战力影响分 `94.20`，三分 `95` + 紫章 `CornerSpecialist`，外防 `86` / 上篮 `89` / 造犯规 `83` / 投篮智商 `96`，速度 `56`），担任首发强弱侧无球底角炮台与关门切入终结者。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Jay Humphries**（影响分 `97.50`，控球 `91` / 传球 `91` / 传球智商 `88` + 金 `Dimer` & 金 `NeedleThreader` + 银 `FloorGeneral`，外防 `82` / 抢断 `81` / 中投 `88`）
  - 首发 SG: **Alvin Robertson**（外线压迫锁死点 + 中距离/背身撕裂引擎）
  - 首发 SF: **Saddiq Bey**（紫章底角射手 + 侧翼防守大闸）
  - 首发 PF: **Ben Coleman**（影响分 `76.46`，内防 `81` / 篮板 `78/84` / 力量 `84` / 上篮 `87` / 造犯规 `88`，纯内线掩护顺下与护框蓝领，三分 `45`）
  - 首发 C: **Casey Gordon**（三分 `80` / 近投 `88` / 扣篮 `80` / 盖帽 `79` / 防板 `84` / 弹跳 `92` / 速度 `84`，现代空间护框与挡拆外弹五号位）
* **主要轮换席深度 (Key Rotation)**：包含 Tyler Herro, Quentin Grimes, Gary Trent Jr., Larry Krystkowiak, Dexter Montgomery, Greg Anderson, Cassius Stanley 等核心功能球员。其中 Quentin Grimes（三分 `93` / 外防 `85` / 速度 `89` / 上篮 `91`）与 Larry Krystkowiak（三分 `83` / 背身翻身 `84` / 防板 `93`）极大撑起了第二阵容外线空间与投射纵深。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`PERIMETER_PRESSURE_MOTION_SHOOTING` | **BPTI 机制底座**：`R1-P-ADAPTIVE_PRE2021` + `SWITCHABLE_PRESSURE_DEFENSE` / `SPREAD_PICK_AND_ROLL` / `MOTION_READ_REACT`
* **主建队路线**：**【外线高压抢断转换 + 双发动机错位点名 + 双外弹三分群】首发依托 Alvin Robertson + Jay Humphries + Saddiq Bey + Ben Coleman 窒息级外围压迫制造转换，阵地战由 Humphries/Robertson 持球发动挡拆与后卫错位背打联动 Casey Gordon 外弹与 Bey 底角三分；衔接段与决胜时段交由 Tyler Herro（29 徽章）+ Quentin Grimes（93 三分）+ Gary Trent Jr.（90 三分）+ Larry Krystkowiak（83 三分）展开无球掩护炮火群**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:8 / PICK_AND_ROLL:6 / HANDOFF:3 / PICK_AND_POP:2 / ISOLATION:2 / CUTTING:2 / POST_ATTACK:2 / HIGH_POST_HUB:1 / SHORT_ROLL_HUB:1 / SPLIT_CONNECTION:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Perimeter Centric`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻)** | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 74`（甜蜜点 `[70, 76]`），`Tempo: 60–66`，`BenchDepth: 9`，`BenchUtilization: 67`，`ZoneUsage: 8`，`HelpDefense: 48`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **2/5** 名有效三分射手（`Saddiq Bey` 95、`Casey Gordon` 80，且 `Jay Humphries` 76 接近及格线），但轮换前 10 人中多达 **7 名** 球员三分 ≥ 78（含 `Bey 95`、`Grimes 93`、`Trent 90`、`Herro 89`、`Krystkowiak 83`、`Montgomery 80`、`Gordon 80`）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12 = 12 条) + 挡拆外弹三分 (Cat 4 = 5 条) 合计数量：**17 / 38**。
  - 占比得分：**44.7%**（按原生目录 `native_plays_complete_catalog_v1.json` 精确核算，远超 `>= 14/38 = 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标 (Perimeter Centric 17/38 = 44.7% >= 36.8%)】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 校验命名，彻底贴合 MIL 核心技术画像。

1. **Alvin Robertson（C1 防守与突破中距离大核，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：五外清空中路走廊，由 Robertson 借 Casey Gordon 外弹掩护下坡冲击或急停中投，迫使内线协防后外传 Bey/Humphries。
   - `FIST 14 STS DOWN` *(挡拆选项)*：高位挡拆接连环下掩护，针对对手防挡拆沉退或绕过（Humphries/Robertson 互补发起）。
   - `FIST 5 SHORT ROLL` *(短顺下二次发牌)*：面对夹击时分球短顺下接应点 Ben Coleman / Casey Gordon，再转移弱侧空位。
   - `ISO 1 GO SIDE` *(单打)*：强弱侧清空单挑，发挥 Robertson 85 中投 + 82 近投 + 76 力量对位碾压后卫线。
   - `PUNCH 13 BOX RIP` *(后卫背身单打)*：专门惩治对方矮小控卫错位，肘区背身接球强吃或翻身跳投/分球反切。
2. **Tyler Herro（C2 全能投射引擎与超级第六人，4 个）**：
   - `QUICK 12 STS` *(三分)*：双掩护连环兜出，充分放大 Herro `StopAndPop`、`Blinders`、`CircusThrees` 与 89 三分威慑。
   - `QUICK 5OUT FLOPPY` *(三分)*：经典双底线双向兜出，读追防选择弧顶外弹三分或直线切入抛投。
   - `QUICK 13 FLARE` *(三分，装配于 Bench 槽)*：衔接段外弹三分核心启动式，搭配 Larry Krystkowiak 掩护外弹。
   - `FIST 15 SLIP` *(挡拆)*：针对追防挤掩护或换防夹击的假掩护滑切接球终结。
3. **Saddiq Bey / Quentin Grimes / Jay Humphries（C3 与功能联动核心池，3 个）**：
   - `QUICK 12 HAMMER` *(三分)*：强侧吸引协防后底角锤子掩护，专为 **Saddiq Bey**（HOF `CornerSpecialist` + 95 三分）定制底角死神狙击。
   - `GIVE 23 PISTOL` *(手递手)*：Jay Humphries（金 `Dimer` + 金 `NeedleThreader`）推进发起边线手枪手递手，联动 Herro / Grimes 接球顺势攻筐或急停。
   - `FIST 15 POP` *(挡拆外弹三分)*：Humphries 与空间五号位 **Casey Gordon**（80 三分）或 **Larry Krystkowiak**（83 三分）的外弹绝配。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters：Humphries / Robertson / Bey / Coleman / Gordon)**：
   - **核心优势面**：Humphries + Robertson + Bey 组成三道铁闸级外防链条，抢断推进反击；半场依靠 Gordon 五外外弹拉开禁区，释放 Robertson 下坡冲击与 Coleman 强力冲抢/短顺下。
   - **联动战术**：`FIST 15 5OUT SPREAD`、`FIST 15 POP`、`QUICK 12 HAMMER`、`PUNCH 13 BOX RIP`、`CUT 15 HORNS ALLEY`。
2. **阵容 B：衔接段阵 (Staggered Core + Bench：Humphries or Robertson + Herro / Grimes / Krystkowiak / Coleman or Gordon)**：
   - **核心优势面**：单核持球带队搭配 Herro（89 三分）+ Grimes（93 三分）+ Krystkowiak（83 三分）的三点投射空间，用手递手与连环无球掩护惩罚对手第二阵容轮转慢。
   - **联动战术**：`QUICK 13 FLARE`、`FIST 12 POP 2`、`GIVE 53 FIST`、`QUICK 12 STS`、`PUNCH 15 FLARE`。
3. **阵容 C：纯替补提速阵 (Bench Unit：Montgomery / Herro / Trent Jr. / Stanley / Anderson or Krystkowiak)**：
   - **核心优势面**：Dexter Montgomery（95 速 / 93 中投）+ Cassius Stanley（95 速 / 金 `LimitlessTakeoff`）+ Herro/Trent 乱战推快攻与电梯门三分，但严格控制上场窗口防止外防崩盘。
   - **联动战术**：`QUICK 12 DOWN ELEVATOR`、`QUICK 5OUT FLOPPY`、`CUT 15 HOOK ALLEY`、`GIVE 5OUT 4`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup：Robertson / Herro / Grimes / Bey / Gordon)**：
   - **核心优势面**：兼顾顶配攻防——Robertson（94 外防）+ Grimes（85 外防）+ Bey（86 外防）三锁防线配 Gordon 护框，进攻端 Herro + Bey + Grimes + Gordon 四外射程环绕 Robertson 单打/挡拆硬解。
   - **联动战术**：`ISO 1 GO END`、`ISO 1 FIST END`、`FIST 5 END`、`QUICK 12 END`、`PUNCH 14 SLIP END`、`HIGH 4 PINCH END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `No Transition Threes / Crash Defensive Glass (保护后场篮板限制快攻)`。
* **`HelpDefense` 协防强度**：设定为 **`48`**，利用 Robertson / Bey / Grimes 的强单防减少不必要协防漏底角，仅在 Gordon/Coleman 护框时给予中等协防支撑。
* **`ZoneUsage` 联防使用率**：设定为 **`8`**，以强硬盯人换防压迫持球人为主，仅在 Herro / Trent / Krystkowiak / Montgomery 同场时段偶发联防藏匿单防弱环。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁控卫踩踏，防守漏洞球员严格限时，保障优质射手底线时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Jay Humphries (28m) + Alvin Robertson (34m) + Tyler Herro (32m) | Humphries 与 Robertson 合计 62m，Herro 错峰担任第六人并与 Grimes/Bey 搭档侧翼窗口，严控双矮卫同场拥挤 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Gary Trent Jr. (`pdef=62`) / Dexter Montgomery (`pdef=50`) / Larry Krystkowiak (`pdef=51`) / Cassius Stanley (`pdef=60`) | 严格将纯进攻/外防 < 65 替补压缩在 12–18 分钟火力窗口，由 Robertson/Grimes/Bey 交叉兜底，防止决胜局被点名 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Tyler Herro (3PT=89) / Saddiq Bey (3PT=95) / Quentin Grimes (3PT=93, 替补主要侧翼 24-28m) | 确保 Bey (32-34m) 与 Herro (32m) 吃满关键时间，配合 Gordon (28-30m) 维持全场空间拉扯 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐 `_KB_CANDIDATES_INDEX.json` 与实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**（Cat 12 = 12 条，Cat 4 = 5 条，合计 `17/38 = 44.7%`）；末段槽 6 条；收藏槽 8 条。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `QUICK 12 STS` | 三分 (3PT) | OFFSCREEN_SHOT [pos:1/2/3/4/5] Tyler Herro / Saddiq Bey 连环双掩护三分 |
| 1 | `QUICK 12 HAMMER` | 三分 (3PT) | OFFSCREEN_SHOT [pos:1/2/3/4/5] Saddiq Bey 弱侧底角锤子绝杀三分 |
| 2 | `QUICK 15 FLARE` | 三分 (3PT) | OFFSCREEN_SHOT [pos:1/2/3/4/5] Tyler Herro / Quentin Grimes 侧翼外弹接投 |
| 3 | `QUICK 3 RIP 5OUT` | 三分 (3PT) | OFFSCREEN_SHOT [pos:1/2/3/4/5] 5-Out 空间背掩护后三号位兜出三分 |
| 4 | `QUICK 13 HORNS FLARE 2` | 三分 (3PT) | OFFSCREEN_SHOT [pos:1/2/3/4/5] 牛角落位外弹三分（双侧翼牵制） |
| 5 | `QUICK 5OUT FLOPPY` | 三分 (3PT) | OFFSCREEN_SHOT [pos:1/2/3/4/5] Herro / Grimes 双向底线兜出投射 |
| 6 | `QUICK 4 HAMMER` | 三分 (3PT) | OFFSCREEN_SHOT [pos:1/2/3/4/5] 四号位外弹或转换底角锤子联动 |
| 7 | `QUICK 2 STS VEER` | 三分 (3PT) | OFFSCREEN_SHOT [pos:1/2/3/4/5] 二号位假切回拉接球急停三分 |
| 8 | `QUICK HORNS SPLIT` | 三分 (3PT) | SPLIT_CONNECTION [pos:1/3/4] 牛角策应后弱侧交叉掩护三分 |
| 9 | `FIST 15 5OUT SPREAD` | 外弹三分 (Pick & Fade 3PT) | PICK_AND_ROLL [pos:1/2/3/4/5] Robertson/Humphries 5-Out 挡拆冲击与外弹 |
| 10 | `FIST 14 HORNS FLAT` | 外弹三分 (Pick & Fade 3PT) | PICK_AND_ROLL [pos:1/2/3/4/5] 牛角平掩护挡拆外弹三分选项 |
| 11 | `FIST 14 STS DOWN` | 挡拆选项 (P&R Option) | PICK_AND_ROLL [pos:1/2/3/4/5] Humphries/Herro 挡拆接下掩护二择一 |
| 12 | `FIST 5 SHORT 4 CNR` | 挡拆选项 (P&R Option) | PICK_AND_ROLL [pos:1/3/4/5] 破包夹短顺下分底角射手 (Bey/Grimes) |
| 13 | `FIST 25 SLIP 5OUT` | 挡拆 (Pick & Roll) | PICK_AND_ROLL [pos:1/2/3/4/5] 5-Out 假掩护滑切攻筐或外传 |
| 14 | `FIST 15 SLIP` | 挡拆 (Pick & Roll) | PICK_AND_ROLL [pos:1/2/3/4/5] Robertson/Herro 破换防滑切直插篮下 |
| 15 | `FIST 15 POP` | 外弹三分 (Pick & Fade 3PT) | PICK_AND_POP [pos:1/2/3/4/5] Casey Gordon / Krystkowiak 弧顶挡拆外弹 |
| 16 | `FIST 14 POP CNR` | 外弹三分 (Pick & Fade 3PT) | PICK_AND_POP [pos:1/2/3/4/5] 四号位外弹底角联动牵制 |
| 17 | `GIVE 23 PISTOL` | 手递手 (Handoff) | HANDOFF [pos:1/2/3/4/5] 边线手枪手递手推进（Humphries→Herro/Bey） |
| 18 | `GIVE WARRIOR FIST` | 手递手 (Handoff) | HANDOFF [pos:1/2/3/4/5] 高位手递手衔接二次挡拆 |
| 19 | `GIVE 5OUT 4` | 手递手 (Handoff) | HANDOFF [pos:1/2/3/4/5] 5-Out 外线连续 DHO 换边传导 |
| 20 | `ISO 1 GO SIDE` | 单打 (Isolation) | ISOLATION [pos:1/2/3/4/5] Robertson/Herro 边路清空单挑错位 |
| 21 | `ISO 5OUT PINCH` | 单打 (Isolation) | ISOLATION [pos:1/2/3/4] 5-Out 肘区面框强突分球 |
| 22 | `CUT 15 HORNS ALLEY` | 切入 (Cutter) | CUTTING [pos:1/2/4/5] 牛角反跑空接（Gordon/Coleman/Robertson） |
| 23 | `CUT 5 ALLEY` | 切入 (Cutter) | CUTTING [pos:1/2/4/5] 底线偷溜空接扣篮终结 |
| 24 | `PUNCH 13 BOX RIP` | 后卫背身 (Guard Post) | POST_ATTACK [pos:1/2/3/4/5] Alvin Robertson 错位背打矮卫核心技 |
| 25 | `PUNCH 5 HORNS FIST 2` | 低位背身 (Post Low) | POST_ATTACK [pos:2/3/4/5] Coleman/Krystkowiak 牛角切入低位接球 |
| 26 | `HIGH 45 SLICE` | 高位背身 (Post High) | HIGH_POST_HUB [pos:1/2/3/5] 肘区高低位策应切入（Coleman/Gordon） |
| 27 | `FIST 5 SHORT ROLL` | 挡拆 (Pick & Roll) | SHORT_ROLL_HUB [pos:1/2/3/4/5] 肘区短顺下 4v3 二次发牌 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `QUICK 13 FLARE` | 三分 (3PT) | Tyler Herro / Quentin Grimes 替补高效外弹三分 |
| 31 | `QUICK 12 DOWN ELEVATOR` | 三分 (3PT) | Tyler Herro / Gary Trent Jr. 电梯门双掩护三分 |
| 32 | `FIST 12 POP 2` | 外弹三分 (Pick & Fade 3PT) | Larry Krystkowiak 替补空间四号位外弹投射 |
| 33 | `GIVE 53 FIST` | 手递手 (Handoff) | Herro / Grimes 衔接段手递手衔接挡拆 |
| 34 | `CUT 15 HOOK ALLEY` | 切入 (Cutter) | Cassius Stanley / Greg Anderson 替补高空空接切入 |
| 35 | `PUNCH 15 FLARE` | 低位背身 (Post Low) | Krystkowiak 低位翻身跳投牵制弱侧外弹 |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 GO END` | 末段关键球 (Endgame) | Alvin Robertson / Tyler Herro 关键时刻单挑急停或造犯规 |
| 51 | `ISO 1 FIST END` | 末段关键球 (Endgame) | 末段借掩护点名防守最弱环强行硬解 |
| 52 | `FIST 5 END` | 末段关键球 (Endgame) | Gordon/Coleman 弧顶挡拆，外弹或顺下二择一 |
| 53 | `QUICK 12 END` | 末段关键球 (Endgame) | Tyler Herro / Saddiq Bey 关键时刻无球兜出绝杀三分 |
| 54 | `PUNCH 14 SLIP END` | 末段关键球 (Endgame) | 假低位真滑切篮下偷袭两分绝杀 |
| 55 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | 高位肘区接应手递手/反切决胜终结 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `QUICK 12 STS`（三分 (3PT)）
2. `QUICK 12 HAMMER`（三分 (3PT)）
3. `QUICK 15 FLARE`（三分 (3PT)）
4. `FIST 15 5OUT SPREAD`（外弹三分 (Pick & Fade 3PT)）
5. `FIST 14 STS DOWN`（挡拆选项 (P&R Option)）
6. `FIST 15 POP`（外弹三分 (Pick & Fade 3PT)）
7. `GIVE 23 PISTOL`（手递手 (Handoff)）
8. `PUNCH 13 BOX RIP`（后卫背身 (Guard Post)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Alvin Robertson** | SG | `4 (P&R Handler)` | `1 (Isolation)` | `10 (Guard Post)` | `11 (Cutter)` | `True` | `14`（C1 核心高自由度攻击错位与中距） |
| **Tyler Herro** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `1 (Isolation)` | `True` | `18`（C2 持球挡拆+无球三分双威胁自主阅读） |
| **Jay Humphries** | PG | `4 (P&R Handler)` | `11 (Cutter)` | `12 (Handoff Rec)` | `14 (3 PT)` | `True` | `18`（首发主控发起点，高分球低盲投） |
| **Saddiq Bey** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `86`（C3 紫章底角与无球空切严格落位） |
| **Ben Coleman** | PF | `7 (P&R Roll Man)` | `9 (Post High)` | `13 (Handoff Pass)` | `11 (Cutter)` | `False` | `84`（内线蓝领顺下策应与护框） |
| **Casey Gordon** | C | `14 (3 PT)` | `7 (P&R Roll Man)` | `13 (Handoff Pass)` | `11 (Cutter)` | `False` | `86`（空间五号位外弹与顺下接球终结） |
| **Quentin Grimes** | SG | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `86`（顶级 3D 侧翼严格跑无球三分与反切） |
| **Gary Trent Jr.** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `88`（替补纯射手严格执行战术走位） |
| **Larry Krystkowiak** | PF | `14 (3 PT)` | `8 (Post Low)` | `7 (P&R Roll Man)` | `13 (Handoff Pass)` | `False` | `86`（空间四号位外弹与背身翻身跳投） |
| **Dexter Montgomery** | PG | `4 (P&R Handler)` | `11 (Cutter)` | `14 (3 PT)` | `12 (Handoff Rec)` | `True` | `82`（替补提速突击手严格受战术纪律约束） |
| **Greg Anderson** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `88`（替补吃饼蓝领严禁外线拉出乱投） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，锁定第一核心 **Alvin Robertson**（**34 分钟**）、第二核心 **Tyler Herro**（**31–32 分钟**，第六人核心并进收官阵）、第三核心 **Saddiq Bey**（**32–33 分钟**），以及首发主控 **Jay Humphries**（**28–30 分钟**）、内线 **Casey Gordon**（**29–30 分钟**）与 **Ben Coleman**（**26–28 分钟**）。
   - **Quentin Grimes** 作为头号 3D 侧翼替补锁定 **24–26 分钟**；**Larry Krystkowiak**（16–18m）与 **Greg Anderson**（12–14m）分担内线替补时间；**Dexter Montgomery / Gary Trent Jr. / Cassius Stanley** 合计压制在防守安全上限内（每人 `<= 16 分钟`），9 人常规主力轮换清晰不稀释核心统治力。
2. **无形资产逆向求解边界**：
   - 首发五虎及 C2 Tyler Herro、主要 3D 替补 Quentin Grimes 无形资产设定在 `80–96` 之间以稳定模拟上场时间权重；
   - 外防 < 65 的单防漏洞球员（Montgomery `50`, Trent `62`, Krystkowiak `51`, Stanley `60`, Lohaus `42`, Adkins `50`, Randolph `47`, Poole `42`）无形资产压制至 `25–42`，防止模拟轮换过度透支防守短板。
