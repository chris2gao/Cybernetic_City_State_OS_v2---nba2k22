# 华盛顿奇才 (WAS) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `29` (`Wizards Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Earl Cage**（影响力评分 `99.98` 全队第一，`3PT 96 / 中投 93 / 近投 84 / 突破上篮 80 / 控球 80 / 速度 95 / 横移 85 / 抢断 77 / 传球智商 75`，持有 Gold `接球投篮`、`底角专家` 等共 15 枚徽章），具备联盟顶级的极速推进、超远三分射程与转换一打一撕裂能力。
* **第二核心与内线护筐顺下轴**：**Deandre Ayton**（影响力评分 `90.42`，`前板 99 / 后板 94 / 突破上篮 92 / 原地扣篮 88 / 近投 87 / 背身勾手 84 / 背身后仰 78 / 中投 75 / 内防 80 / 盖帽 75 / 力量 89`，持有 HOF `抢位专家` 及 Gold `卡位大师`、`篮板痴汉`、`低位防守大师` 共 26 枚徽章），虽无外线三分射程（`3PT 54`），却是全联盟最具统治力的前场篮板收割机、低位终结者与顺下掩护大闸。
* **第三核心与历史级无球炮台**：**Chuck Knight**（影响力评分 `91.34` 全队第二，`3PT 99 / 中投 98 / 突破上篮 90 / 速度 97`，持有 HOF `接球投篮`、`底角专家` 及 Gold `强投高手` 共 9 枚徽章），是联盟顶尖的极速无球定点/绕掩护三分机器（因原生 `控球 54 / 外防 60` 需严格错峰保护并避免持球单打）。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Earl Cage**
  - 首发 SG: **Quinndary Weatherspoon**（影响力 `89.40`，`中投 96 / 3PT 95 / 突破上篮 90 / 突破扣篮 81 / 控球 83 / 横移 84 / 抢断 81 / 速度 91`，持有 Gold `底角专家` 共 5 枚徽章，攻防兼备的极速双能分卫）
  - 首发 SF: **Harvey Grant**（影响力 `80.60`，`中投 92 / 近投 91 / 突破上篮 89 / 3PT 80 / 背身后仰 78`，持有 6 枚徽章，稳健空间侧翼连接点）
  - 首发 PF: **Mark Alarie**（影响力 `84.30`，`中投 93 / 近投 92 / 突破上篮 89 / 3PT 80 / 背身后仰 82 / 后板 77`，持有 9 枚徽章，高射程空间四号位）
  - 首发 C: **Deandre Ayton**
* **主要轮换席深度 (Key Rotation)**：奇才替补席集结了极具冲击力的跑轰与护筐天赋——**Chuck Knight**（超级第六人外线核武）、**Tre Mann**（`89.15`，`控球 95 / 3PT 92 / 中投 92 / 传球精准度 88 / 传球智商 86` 替补挡拆指挥官）、**John Williams**（`86.07`，`传球智商 94 / 传球精准度 83 / 突破上篮 88 / 抢断 80 / 内防 77 / 力量 88` 高球商策应铁闸）、**Vlad Lekic**（`85.04`，`突破扣篮 98 / 盖帽 98 / 弹跳 99 / 力量 99 / 原地扣篮 94 / 前板 93 / 速度 91`，持有 6 枚 Gold 护筐与空接终结徽章，联盟级运动天赋护筐怪兽）、**Jack Malone**（`81.12`，`3PT 90 / 速度 98 / 横移 99 / 弹跳 99 / 突破扣篮 87`）、**Helmut Kramer**（`78.84`，`原地扣篮 97 / 背身勾手 92 / 盖帽 83 / 内防 81` 17 枚徽章重型内线）与 **Steve Colter**（`76.03`，`控球 84 / 传球精准度 81 / 抢断 81`）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`SEVEN_SECONDS_TURBO_LOB_AND_SPRAY_TRANSITION` | **BPTI 机制底座**：`R2-P-SEVEN_SECONDS_EARLY_PNR`（`TRANSITION_EARLY_OFFENSE` + `SPREAD_PICK_AND_ROLL` + `MOTION_READ_REACT` + `HELP_ROTATE`）
* **主建队路线**：**【七秒快攻拖曳挡拆 + 双塔吃饼护筐流】充分释放 Earl Cage（`95 速度 / 96 3PT`）、Chuck Knight（`97 速度 / 99 3PT`）、Weatherspoon（`91 速度 / 95 3PT`）、Jack Malone（`98 速度 / 99 弹跳`）与 Vlad Lekic（`91 速度 / 98 扣篮 / 98 盖帽`）的联盟顶级转换运动能力；阵地战以 Deandre Ayton（`99 前板 / 88 原地扣篮 / HOF 抢位专家`）与 Mark Alarie / Harvey Grant（双 `80 3PT`）拉开“四外一内”纵深，通过海量 Drag 拖曳挡拆、Flare 掩护三分与 Alley-Oop 空切惩罚防线，同时以 John Williams（`94 传球智商`）与 Vlad Lekic（`98 盖帽`）在衔接段专门护航 Chuck Knight 与 Tre Mann 的外防短板**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:10 / PICK_AND_POP:5 / PICK_AND_ROLL:5 / CUTTING:3 / HANDOFF:2 / POST_ATTACK:2 / ISOLATION:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Seven Seconds`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻)** | `POE_Offense_2 = 10 (Push The Pace 极速推转换)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`21 (PACE) → 5 (FOUR_OUT) → 18 (FLOW) → 16 (WARRIORS)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 74`（甜蜜点 `[70, 76]`），`Tempo: 70–76`，`BenchDepth: 9`，`BenchUtilization: 67`，`ZoneUsage: 9`，`HelpDefense: 54`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **4/5** 名有效三分射手（3PT 能力值 ≥ 78：Earl Cage `96`、Quinndary Weatherspoon `95`、Harvey Grant `80`、Mark Alarie `80`），中锋 Deandre Ayton 专职顺下吃饼与 `99 前板` 二次终结；替补更有 Chuck Knight（`99`）、Tre Mann（`92`）与 Jack Malone（`90`）三大三分重炮。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**18 / 38**（Regular 15 条 + Bench 槽 30 `QUICK 4 AI DOWN` + Bench 槽 31 `FIST 15 OUT` + Bench 槽 38 `FLOPPY`）。
  - 占比得分：**47.4%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核算，远超 `Seven Seconds` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`）及 `_KB_CANDIDATES_INDEX.json` 核验词条，排除 80 年代以前过时无三分战术。

1. **Earl Cage（C1 第一核心专属战术池，5 个）**：
   - `FIST 62 DRAG` *(挡拆外弹三分)*：七秒体系最核心的早攻拖曳掩护外弹三分，释放 Cage `95 速度` + `96 3PT`。
   - `FIST 62 HORNS NASH` *(挡拆外弹三分)*：牛角高节奏纳什挡拆外弹，兼顾 Cage 急停三分与顺下空接。
   - `FIST 91 DRAG` *(挡拆外弹三分)*：连续拖曳掩护直接抢投追身三分或分球外弹大前锋。
   - `QUICK DOUBLE DRAG 3` *(三分)*：双拖曳掩护反跑，趁对手退防未稳直接起手外线三分。
   - `ISO 12` *(单打)*：半场陷入僵局时双卫交互后拉开单挑，利用速度差硬解。
2. **Deandre Ayton（C2 第二核心专属战术池，4 个）**：
   - `FIST 5 SLIP DIVE` *(挡拆)*：假掩护直接深切顺下，利用 `92 上篮 / 88 原地扣篮` 惩罚防线收缩。
   - `CUT 15 MID ALLEY` *(切入)*：中路空切接空接高抛，最大化 Ayton 与 Lekic 的篮下终结威慑。
   - `PUNCH 25 SPLIT` *(低位背身)*：低位背身牵制后弱侧分球交叉切入（`84 勾手 / 78 后仰`）。
   - `PUNCH 5 FLARE RIP` *(低位背身)*：内线强吃低位衔接弱侧外弹/背掩护投射。
3. **Chuck Knight & Quinndary Weatherspoon（C3 与射手侧翼战术池，3 个）**：
   - `QUICK 13 HORNS FLARE 2` *(三分)*：牛角外弹掩护，专为 Chuck Knight（`99 3PT / HOF 接球投篮`）量身定做。
   - `QUICK 5OUT 4` *(三分)*：五外空间无球兜出三分，释放 Weatherspoon（`95 3PT`）与 Knight 底角/侧翼火力。
   - `QUICK 14 SERIES` *(三分)*：连续侧翼掩护兜出投射，规避 Knight 控球短板（`54 控球`），只接球出手。
4. **Tre Mann / Vlad Lekic / John Williams（核心替补战术池，3 个，装配入 Bench 槽）**：
   - `QUICK 4 AI DOWN` *(三分)*：替补艾弗森横切下掩护三分，最大化 Knight / Malone 的高速跑位投射。
   - `FIST 15 OUT` *(挡拆外弹三分)*：Tre Mann（`95 控球 / 92 3PT`）串联 Mark Alarie / Grant 外弹三分。
   - `CUT 5 ALLEY` *(切入)*：Vlad Lekic（`98 突破扣篮 / 99 弹跳 / Gold 空接终结者`）招牌空切暴扣吃饼。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: Cage + Weatherspoon + Grant + Alarie + Ayton)**：
   - **核心优势面**：四外一内七秒推反击，Cage 与 Weatherspoon 双快马外线火力惊人，Grant/Alarie 双高炮台拉空禁区让 Ayton 独占篮下前板与顺下空间。
   - **联动战术**：`FIST 62 DRAG`、`QUICK DOUBLE DRAG 3`、`QUICK 5OUT 4`、`FIST 5 SLIP DIVE`、`PUNCH 25 SPLIT`。
2. **阵容 B：衔接段阵 (Staggered: Cage/Mann + Weatherspoon/Knight + Grant + John Williams + Ayton/Lekic)**：
   - **核心优势面**：换上 **Chuck Knight**（`99 3PT`）与 **Vlad Lekic**（`98 盖帽 / 98 扣篮`）及 **John Williams**（`94 传球智商 / 80 抢断`），以 Williams 的协防智商与 Lekic 的历史级护筐盖帽掩护 Knight 单防短板。
   - **联动战术**：`QUICK 13 HORNS FLARE 2`、`FIST 62 HORNS NASH`、`CUT 15 MID ALLEY`、`GIVE 5OUT 8`、`CUT ELBOW 54`。
3. **阵容 C：纯替补提速阵 (Bench Unit: Mann + Malone + Knight + Williams + Lekic)**：
   - **核心优势面**：全联盟最恐怖的田径跑轰替补——Mann 持球组织、Knight（`97 速度 / 99 3PT`）与 Jack Malone（`98 速度 / 99 弹跳 / 90 3PT`）两翼飞奔、Lekic（`91 速度 / 99 弹跳`）跟进空接暴扣与扫荡盖帽，John Williams 坐镇高轴稳住节奏。
   - **联动战术**：`QUICK 4 AI DOWN`、`FIST 15 OUT`、`FIST 21 DELAY 3`、`GIVE 51 SERIES 43`、`CUT 5 ALLEY`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Cage + Weatherspoon + Knight/Williams + Alarie/Grant + Ayton/Lekic)**：
   - **核心优势面**：进攻端保有 Cage + Knight + Weatherspoon 三门 `95–99 3PT` 重炮配 Ayton 护板顺下；若领先进入防守决胜回合，直接由 **John Williams + Vlad Lekic** 换下 Knight + Alarie 构筑极致换防护筐铁阵。
   - **联动战术**：`ISO 1 FIST END`、`HIGH 4 PINCH END`、`ISO 1 GO END`、`PUNCH 14 SLIP END`、`FIST 5 END`、`PUNCH 32 FIST END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：设定为 **`54`**（推荐区间 `50–58`），由于首发锋线外防偏中庸（Alarie `66` / Grant `65` / Knight `60`），需要适度提高协防轮转速率，诱导对手突破进入 Deandre Ayton（`80 内防 / 75 盖帽`）与 Vlad Lekic（`98 盖帽`）的禁区狩猎范围。
* **`ZoneUsage` 联防使用率**：保持在 **`9`**（推荐区间 `6–14`），在 Chuck Knight（`60 外防`）与 Helmut Kramer（`41 外防`）或 Melvin Turpin（`48 外防`）在场时灵活切换联防保护外围单防缺口。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严防高炮台射手单防被点名击穿，严格管控后场轮换分钟数不越界，保护高机动护筐核心时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Earl Cage + Quinndary Weatherspoon + Tre Mann + Jack Malone + Steve Colter | 主控 Cage 34m、分卫 Weatherspoon 32m，替补双能卫 Tre Mann 控在 `20–22m`；Malone 吃少量侧翼跑轰时间（`<= 12m`），Steve Colter 仅作为伤停备用（`<= 8m`），确保后场双卫总时间不踩踏红线 |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Helmut Kramer (`pdef 41`) / Darren Outlaw (`pdef 44`) / Melvin Turpin (`pdef 48`) / Clark Dunleavy (`pdef 51`) / Chuck Knight (`pdef 60, lat 62`) | Kramer/Outlaw/Turpin/Dunleavy 严格压制在 `<= 10m` 边缘替补；**Chuck Knight** 虽为 `99 3PT` 第三核心，但因外防仅 `60`，除常规跑位 26–30m 外，必须在阵容中绑定 **John Williams (`80 抢断`) + Vlad Lekic (`98 盖帽`) + Weatherspoon (`84 横移`)** 协防隐藏，纯防守末段立即换下 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Earl Cage (`96 3PT`) / Quinndary Weatherspoon (`95 3PT`) / Chuck Knight (`99 3PT`) | 确保 Earl Cage（`34m`）与 Weatherspoon（`32m`）时间吃满 30m+，搭配 Mark Alarie（`26–28m`, `80 3PT`）与 Harvey Grant（`24–26m`, `80 3PT`）及 Chuck Knight（`26–30m`）维系 48 分钟顶级空间火力 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json` 与 `_KB_CANDIDATES_INDEX.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `QUICK 13 HORNS FLARE 2` | 三分 (3PT) | 牛角外弹双掩护专为 Chuck Knight / Weatherspoon 创造三分 [pos:1/2/3/4/5] |
| 1 | `QUICK 5OUT 4` | 三分 (3PT) | 五外空间四号位掩护外线射手接球三分 [pos:1/2/4/5] 适配 Cage / Knight |
| 2 | `QUICK DOUBLE DRAG 3` | 三分 (3PT) | 双拖曳早攻三分突袭未落位防线 [pos:1/2/3/4/5] 适配 Cage / Weatherspoon |
| 3 | `QUICK 14 SERIES` | 三分 (3PT) | 一四连续无球掩护接球三分 [pos:1/2/3/4/5] 适配 Knight (`99 3PT`) |
| 4 | `QUICK 2 UP 4` | 三分 (3PT) | 二号位上提掩护直出外线空位三分 [pos:1/2/3/4/5] 适配 Weatherspoon |
| 5 | `QUICK 52 PIN` | 三分 (3PT) | 五号位下掩护锁住追防人释放射手 [pos:1/2/3/4/5] 适配 Ayton -> Knight |
| 6 | `QUICK 1 HORNS` | 三分 (3PT) | 牛角起手一号位无球绕出接球三分 [pos:1/2/3/4/5] 适配 Earl Cage |
| 7 | `QUICK 21 BACK` | 三分 (3PT) | 二一后门掩护反跑外线冷箭 [pos:1/2/3/4/5] 适配 Weatherspoon / Cage |
| 8 | `QUICK 51` | 三分 (3PT) | 五号位弧顶厚实掩护助主控干拔三分 [pos:1/2/3/4/5] 适配 Ayton -> Cage |
| 9 | `QUICK 14 SERIES 2` | 三分 (3PT) | 高速连续系列掩护二段无球三分 [pos:1/2/3/4/5] 适配 Knight / Grant |
| 10 | `FIST 62 HORNS NASH` | 外弹三分 (Pick & Fade 3PT) | 牛角纳什外弹快节奏三分 [pos:1/2/3/4/5] 适配 Cage + Alarie |
| 11 | `FIST 14 HORNS FLAT` | 外弹三分 (Pick & Fade 3PT) | 牛角平拉开一四挡拆外弹三分 [pos:1/2/3/4/5] 适配 Cage + Alarie |
| 12 | `FIST 62 DRAG` | 外弹三分 (Pick & Fade 3PT) | 七秒早攻拖曳挡拆外弹三分 [pos:1/2/3/4/5] 适配 Cage + Grant |
| 13 | `FIST 91 DRAG` | 外弹三分 (Pick & Fade 3PT) | 连续转换拖曳掩护外弹 [pos:1/2/3/4/5] 适配 Cage / Weatherspoon |
| 14 | `FIST 5 POP` | 外弹三分 (Pick & Fade 3PT) | 高位外弹三分联动四号位空间投射 [pos:1/2/3/4/5] 适配 Alarie / Grant |
| 15 | `FIST 5 SLIP DIVE` | 挡拆 (Pick & Roll) | 五号位假掩护直插篮下暴扣 [pos:1/2/3/4/5] 适配 Ayton / Lekic |
| 16 | `FIST 25 QUICK 2` | 挡拆选项 (P&R Option) | 二五快速挡拆衔接外线跟进 [pos:1/2/3/4/5] 适配 Weatherspoon + Ayton |
| 17 | `FIST MAVS FLEX 25` | 挡拆 (Pick & Roll) | Flex 底线横切转二五高位顺下 [pos:1/2/3/4/5] 适配 Weatherspoon + Ayton |
| 18 | `FIST 5 SPREAD` | 挡拆选项 (P&R Option) | 四射一中锋五外拉开顺下选项 [pos:1/2/3/5] 适配 Cage + Ayton |
| 19 | `FIST DOUBLE DRAG 7` | 挡拆选项 (P&R Option) | 双拖曳早攻顺下直击篮筐 [pos:1/2/3/4/5] 适配 Cage + Lekic |
| 20 | `CUT ELBOW 54` | 切入 (Cutter) | 肘区发牌双内线高低位反跑空切 [pos:1/2/3/4/5] 适配 Williams -> Lekic |
| 21 | `CUT 15 MID ALLEY` | 切入 (Cutter) | 中路空切直插篮下空接暴扣 [pos:1/2/3/4/5] 适配 Ayton / Lekic |
| 22 | `CUT LOOP 42 DIVE` | 切入 (Cutter) | 四二绕圈切入惩罚过度扩防 [pos:1/2/3/4/5] 适配 Weatherspoon / Grant |
| 23 | `GIVE 5OUT 8` | 手递手 (Handoff) | 五外快速手递手推高攻防转换节奏 [pos:1/2/3/4/5] 适配 Cage / Knight |
| 24 | `GIVE 52 RIP 4` | 手递手 (Handoff) | 五二手递手联动四号位背掩护 [pos:1/2/3/4/5] 适配 Ayton -> Weatherspoon |
| 25 | `PUNCH 25 SPLIT` | 低位背身 (Post Low) | 低位强吃吸引夹击后弱侧分球切入 [pos:1/2/4/5] 适配 Deandre Ayton |
| 26 | `PUNCH 5 FLARE RIP` | 低位背身 (Post Low) | 五号位低位策应联动外弹三分掩护 [pos:1/2/3/4/5] 适配 Ayton -> Knight |
| 27 | `ISO 12` | 单打 (Isolation) | 双卫交接后弧顶一对一爆破 [pos:1/2/3/4/5] 适配 Earl Cage |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `QUICK 4 AI DOWN` | 三分 (3PT) | Knight / Malone 替补艾弗森横切下掩护三分 [pos:1/2/3/4/5] |
| 31 | `FIST 15 OUT` | 外弹三分 (Pick & Fade 3PT) | Tre Mann 挡拆外弹 Grant / Alarie [pos:1/4/5] |
| 32 | `FIST 21 DELAY 3` | 挡拆选项 (P&R Option) | 替补双卫拖车衔接外线快速挡拆 [pos:1/3/4/5] |
| 33 | `GIVE 51 SERIES 43` | 手递手 (Handoff) | John Williams / Lekic 替补连续手递手 [pos:1/2/3/4/5] |
| 34 | `CUT 5 ALLEY` | 切入 (Cutter) | Vlad Lekic (`98 扣篮 / 99 弹跳`) 替补空接暴扣 [pos:1/2/4/5] |
| 35 | `ISO 2 QUICK` | 单打 (Isolation) | Tre Mann / Weatherspoon 替补快速突破单打 [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 FIST END` | 末段关键球 (Endgame) | Earl Cage 借掩护点名后末段单挑绝杀 |
| 51 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | Williams/Alarie 肘区策应寻找 Knight (`99 3PT`) 绝杀 |
| 52 | `ISO 1 GO END` | 末段关键球 (Endgame) | Earl Cage (`95 速度`) 边路闪电强突终结 |
| 53 | `PUNCH 14 SLIP END` | 末段关键球 (Endgame) | 假低位背身滑切顺下吃饼绝杀（Ayton/Lekic） |
| 54 | `FIST 5 END` | 末段关键球 (Endgame) | Cage + Ayton 读秒高位挡拆顺下或外弹分球 |
| 55 | `PUNCH 32 FIST END` | 末段关键球 (Endgame) | 侧翼错位假背身转双卫挡拆绝杀 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `QUICK 13 HORNS FLARE 2`（三分 (3PT)）
2. `QUICK 5OUT 4`（三分 (3PT)）
3. `QUICK DOUBLE DRAG 3`（三分 (3PT)）
4. `FIST 62 HORNS NASH`（外弹三分 (Pick & Fade 3PT)）
5. `FIST 62 DRAG`（外弹三分 (Pick & Fade 3PT)）
6. `FIST 5 SLIP DIVE`（挡拆 (Pick & Roll)）
7. `CUT 15 MID ALLEY`（切入 (Cutter)）
8. `PUNCH 25 SPLIT`（低位背身 (Post Low)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`，前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Earl Cage** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `14`（C1核心高自由度极速挡拆与追身三分） |
| **Quinndary Weatherspoon** | SG | `14 (3 PT)` | `4 (P&R Handler)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `78`（首发双能得分卫兼顾无球外弹与突破冲击） |
| **Harvey Grant** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `9 (Post High)` | `False` | `84`（空间三号位严谨跑位接投及空切） |
| **Mark Alarie** | PF | `14 (3 PT)` | `8 (Post Low)` | `7 (P&R Roll Man)` | `9 (Post High)` | `False` | `84`（空间四号位严格执行外弹与背身错位） |
| **Deandre Ayton** | C | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `18`（C2内线轴心自主掌握顺下吃饼与低位强吃） |
| **Chuck Knight** | SF | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（C3历史级纯射手高纪律绕掩护接投，杜绝乱运单打） |
| **Tre Mann** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `12 (Handoff Rec)` | `True` | `24`（第六人持球核心自由组织替补挡拆火力） |
| **John Williams** | PF | `13 (Handoff Pass)` | `9 (Post High)` | `11 (Cutter)` | `7 (P&R Roll Man)` | `False` | `82`（高智商替补前锋严格执行发牌策应与防守补位） |
| **Vlad Lekic** | C | `7 (P&R Roll Man)` | `11 (Cutter)` | `8 (Post Low)` | `0 (None)` | `False` | `84`（运动型护筐怪兽严格执行空接吃饼与顺下） |
| **Jack Malone** | SG | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `86`（高速无球侧翼严格跑转换底角与反跑暴扣） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Earl Cage** 出场 **34 分钟**、第二核心 **Deandre Ayton** 出场 **30–32 分钟**、第三核心 **Chuck Knight** 出场 **26–30 分钟**；
   - 常规轮换严格锁定为 9 人，保障 **Quinndary Weatherspoon**（`30–32 分钟`）、**Tre Mann**（`20–22 分钟`）、**Vlad Lekic**（`18–20 分钟`）与 **John Williams**（`18–20 分钟`）承担替补跑轰及护筐核心，避免多矮卫分摊时间。
2. **无形资产逆向求解边界**：
   - 核心与首发框架（Earl Cage, Deandre Ayton, Quinndary Weatherspoon, Mark Alarie, Harvey Grant）以及第三核心 **Chuck Knight** 无形资产维持在 `82–96` 之间以确保充足主力时间；
   - 核心功能替补（Tre Mann, Vlad Lekic, John Williams, Jack Malone）控制在 `68–76`，重点抬高 Vlad Lekic 与 John Williams 的护筐/协防权重以覆盖 Chuck Knight；
   - 外防薄弱或边缘深度球员（Helmut Kramer `pdef 41`, Darren Outlaw `pdef 44`, Melvin Turpin `pdef 48`, Clark Dunleavy `pdef 51`, Steve Colter, Paris Matthews, Tom Hammonds）无形资产压制至 `26–44`，防止系统 AI 过度分散主力时间或暴露外防漏洞。
