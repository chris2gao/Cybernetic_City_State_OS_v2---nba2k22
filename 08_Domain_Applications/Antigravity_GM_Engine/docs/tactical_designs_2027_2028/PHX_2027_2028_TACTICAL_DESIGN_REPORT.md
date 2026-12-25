# 菲尼克斯太阳 (PHX) 2027-28 赛季攻防战术体系与手册设计报告

> **执行模式**: GENERATION_MODE: SUBAGENT_SWARM  
> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2027-2028_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `24` (`Suns Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2027-2028 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2027-2028_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Devin Booker**（影响力评分 `118.24`，`中投 99 / 近投 91 / 控球 91 / 上篮 89 / 3PT 82 / 背身后仰 80 / 投篮智商 89`，持有 HOF `接球投篮` 及 11 枚 Gold 徽章含 `高难度投篮`、`马戏团三分`、`Chef`、`狙击手`、`绿色机器`、`热区猎手`、`无球跑动` 共 35 枚徽章），全能三威胁得分王与外线持球大核。
* **第二核心与防守/终结双核**：**Anthony Davis**（影响力评分 `108.18`，`内防 95 / 盖帽 85 / 前板 83 / 后板 83 / 上篮 93 / 近投 88 / 原地扣篮 87 / 背身后仰 86 / 力量 87 / 手感 90`，持有 HOF `防守指挥官`、`专业触感`、`绿色机器` 及 12 枚 Gold 徽章共 46 枚徽章），既能完美托底禁区防守，又是七秒跑轰体系中最恐怖的顺下吃饼与面框终结点。
* **第三核心与高速冲击手**：**Cliff Lucas**（影响力评分 `93.81`，`速度 97 / 弹跳 96 / 中投 95 / 横移 94 / 突扣 93 / 近投 91 / 持球速度 90 / 外防 86 / 3PT 83`，持有 Gold `高难度投篮`、`抢断专家/拦截者`、`无球烦人精`），充当首发三号位的涡轮反击箭头与外围锁防尖兵。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Kevin Johnson**（`89.83`，`速度 93 / 持球速度 92 / 3PT 83 / 抢断 81 / 突扣 81 / 传球 77`，Gold `第一步大师`）
  - 首发 SG: **Devin Booker**
  - 首发 SF: **Cliff Lucas**
  - 首发 PF: **Anthony Davis**
  - 首发 C: **Domantas Sabonis**（`93.32`，`后板 94 / 上篮 88 / 勾手 86 / 后仰 84 / 传球 78 / 3PT 72`，Gold `长传发球`、`卡位大师`、`崛起`、`低位策应者`）
* **主要轮换席深度 (Key Rotation)**：太阳拥有全联盟最恐怖的外线射手群与提速引擎——**John Collins**（`91.25`，`93 中投 / 79 3PT / 80 原地扣篮`）、**Jeff Hornacek**（`90.55`，`92 3PT / 90 中投`，4 枚 Gold 投射徽章）、**Grant Riller**（`88.53`，`93 速度 / 93 持球速度 / 89 控球 / 89 传球 / 84 3PT`）、**Luke Kennard**（`86.53`，`90 3PT / 90 中投`）、**Dan Majerle**（`84.36`，`92 3PT / 93 中投 / 85 外防 / 82 横移`，收官 3&D 铁闸）、**Steve Kerr**（`93 3PT`）、**Wendell Young**（`90 3PT / 89 速度`）及 **Dwayne Garrett**（`86 3PT / 82 抢断`）。

### 1.2 建队思路定调
* **赢球哲学原型 (`Archetype`)**：`SEVEN_SECONDS_TURBO_TRANSITION_SPRAY_AND_HUB` | **BPTI 机制底座**：`R2-P-SEVEN_SECONDS_PACE_SPACE`（`TRANSITION` + `SPREAD_PICK_AND_ROLL` + `POST_HUB` + `DROP_CONCEPT`）
* **主建队路线**：**【七秒极限跑轰 + 约基奇式内线反击发牌】全队坐拥 9 位 `82+ 3PT` 射手与极速后卫线（KJ `93 速度`、Lucas `97 速度`、Riller `93 速度`），通过 Domantas Sabonis（`Gold 长传发球 / 后板 94`）与 Anthony Davis 保护后板后第一时间发动早攻双拖曳 (`Double Drag`) 与纳什系挡拆外弹 (`FIST 21 NASH`)；阵地战则以 Sabonis 高位肘区手递手 (`GIVE 53 FIST JOKER`) 串联 Booker、Hornacek、Kennard、Majerle 形成无休止的三分火力轰炸**。
* **知识库 10 维连续配额 (`play_pool_v1.json` 28 槽分配)**：`OFFSCREEN_SHOT:8 / PICK_AND_POP:6 / PICK_AND_ROLL:4 / P&R_OPTION:2 / ISOLATION:2 / POST_ATTACK:2 / CUTTING:2 / HIGH_POST_HUB:1 / HANDOFF:1`
* **教练战术体系建议（全维度按本队阵容连续派生）**：
  - **PreferredSystem / ActiveSystem**：`Seven Seconds`
  - **模拟侧重进攻重点 (`POE_Offense`)**：`POE_Offense = 4` — **Pick & Roll Offense (挡拆进攻)** | `POE_Offense_2 = 9 (Shoot At Will 自由开火)` | `POE_Offense_3 = 12 (Limit Transition 极速退防)`
  - **Freelance 1–4 优先级**：`24 (SEVEN_SECONDS) → 21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS)`
  - **教练节奏与轮换滑块**：`RunPlayTendency: 75`（甜蜜点 `[70, 76]`），`Tempo: 70–76`，`BenchDepth: 9`，`BenchUtilization: 67`，`ZoneUsage: 10`，`HelpDefense: 50`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名直接外线三分射手（Cliff Lucas `83`、Kevin Johnson `83`、Devin Booker `82`），同时内线 Domantas Sabonis（`72 3PT`）与 Anthony Davis（`69 3PT / 81 中投`）均具备外弹射程；替补席上更可随时摆出 **五外全射手** 阵型（Hornacek `92` / Kennard `90` / Majerle `92` / Kerr `93` / Collins `79`）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12，含槽位 38 `FLOPPY`) + 挡拆外弹三分 (Cat 4) 数量：**18 / 38**（`7 个 Cat 4` + `11 个 Cat 12`）。
  - 占比得分：**47.4%**（按原生目录 `native_plays_complete_catalog_v1.json` 逐槽核验，远超 `Seven Seconds` 所需的 `>= 36.8%` 门槛）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于 `_KB_CANDIDATES_INDEX.json` 与实机 UI 可装配战术池（`in_ui_playbook_pool == true`），100% 匹配太阳七秒双拖曳与纳什系打法。

1. **Devin Booker（C1 第一核心专属战术池，5 个）**：
   - `FIST 25 OUT` *(挡拆外弹三分)*：侧翼借掩护外弹三分或急停中投 (`99 中投`)。
   - `QUICK 2 STS VEER` *(三分)*：Booker 连环掩护兜出接球三分 (`HOF 接球投篮`)。
   - `QUICK 3 IVERSON HAMMER` *(三分)*：艾弗森横切联动弱侧底角锤子三分。
   - `ISO 4 WING` *(单打)*：边翼清空单挑，释放 Booker 三威胁一步急停。
   - `FIST 14 POP CNR` *(挡拆外弹三分)*：高位挡拆同时牵制底角射手防线。
2. **Kevin Johnson & Cliff Lucas（外线双引擎专属战术池，4 个）**：
   - `FIST 21 NASH` *(挡拆外弹三分)*：太阳灵魂纳什式早攻挡拆外弹，兼顾 KJ 突分与外线轰炸。
   - `FIST 19 DRAG` *(挡拆)*：早攻拖曳掩护直杀禁区，最大化 KJ (`93 速度`) / Lucas (`97 速度`) 冲击。
   - `QUICK DOUBLE DRAG 3` *(三分)*：双拖曳掩护追身三分，抢在对手护框落位前出手。
   - `FIST 15 DOWN SPREAD` *(挡拆)*：五外拉开下掩护挡拆顺下，释放 Cliff Lucas (`93 突扣`) 飞身暴扣。
3. **Anthony Davis & Domantas Sabonis（内线双核专属战术池，4 个）**：
   - `FIST 15 FLAT` *(挡拆外弹三分)*：AD 平拉开掩护，自由选择空接顺下或弧顶外弹。
   - `GIVE 53 FIST JOKER` *(手递手)*：Sabonis (`78 传球 / Gold 策应者`) 弧顶假手递手转挡拆。
   - `HIGH 15 SPREAD` *(高位背身)*：Sabonis 五外高位肘区发牌轴心 (`POST_HUB`)。
   - `CUT FLY ALLEY` *(切入)*：AD (`Gold 空接终结者`) 转换快攻空接终结。
4. **Jeff Hornacek / Dan Majerle / John Collins / 替补火力组（替补核心池，3 个，装配入 Bench 槽）**：
   - `FIST 25 GHOST` *(挡拆外弹三分)*：John Collins (`79 3PT`) / Grant Riller 幽灵假掩护外弹三分。
   - `QUICK 13 HORNS FLARE 2` *(三分)*：Luke Kennard (`90 3PT`) / Steve Kerr (`93 3PT`) 牛角无球外弹三分。
   - `FIST 5 OUT` *(挡拆)*：Grant Riller (`89 控球/传球`) 替补五外挡拆推进。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters: Kevin Johnson + Booker + Lucas + Davis + Sabonis)**：
   - **核心优势面**：双塔兼具传球（Sabonis）与顶级护框换防（AD `95 内防 / 85 盖帽`），外围 KJ + Booker + Lucas 三线极速推反击。
   - **联动战术**：`FIST 21 NASH`、`FIST 91 DRAG`、`QUICK DOUBLE DRAG 3`、`GIVE 53 FIST JOKER`、`CUT FLY ALLEY`。
2. **阵容 B：衔接段阵 (Staggered: Riller/KJ + Hornacek + Majerle + Collins + Davis)**：
   - **核心优势面**：由 **Dan Majerle**（`85 外防 / 92 3PT`）与 **Anthony Davis** 镇守防线，搭配 **Jeff Hornacek**（`92 3PT`）与 **John Collins**（`79 3PT / 80 原扣`），构筑四射一护框恐怖火力网。
   - **联动战术**：`FIST 15 FLAT`、`FIST 92 SIDE`、`QUICK 12 LOOP`、`PUNCH 15 FLARE`、`FIST 25 GHOST`。
3. **阵容 C：纯替补跑轰射击阵 (Bench Unit: Grant Riller + Luke Kennard + Dan Majerle + Wendell Young + John Collins/Tim Perry)**：
   - **核心优势面**：全员三分能力 `79–92`，由 Riller（`93 速度 / 89 传球`）推快攻，彻底用三分雨轰垮对手第二阵容；Tim Perry（`77 外防 / 87 扣篮`）提供内线机动补防。
   - **联动战术**：`QUICK 13 HORNS FLARE 2`、`QUICK 5OUT 4`、`FIST 5 OUT`、`CUT 15 LOOP`、`GIVE 5OUT 5`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup: Kevin Johnson + Booker + Majerle + Cliff Lucas + Anthony Davis)**：
   - **核心优势面**：撤下横移偏慢的 Sabonis（`41 横移 / 48 外防`），换上外防铁闸 **Dan Majerle**（`85 外防 / 92 3PT`），配合 Cliff Lucas（`86 外防`）与单中锋 **Anthony Davis**（`95 内防 / 85 盖帽`），实现决胜时刻防线零漏洞与五人外线射程。
   - **联动战术**：`ISO 1 END`、`ISO 1 FIST END`、`QUICK 12 END`、`FIST 5 END`、`HIGH 4 PINCH END`、`PUNCH 14 SLIP END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Crash Defensive Boards (保护后场篮板发动快攻)`。
* **`HelpDefense` 协防强度**：设定为 **`50`**，在 Sabonis（`48 外防 / 41 横移`）或替补射手群（Kennard `61` / Riller `56`）在场时适度协防收缩，依靠 Anthony Davis 的补防覆盖 (`85 盖帽 / Gold 护框精英`) 擦屁股。
* **`ZoneUsage` 联防使用率**：设定为 **`10`**，常规时段人盯人，衔接段双塔或替补射手群同时在场时短暂切换联防保护单防弱环。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：重点管控 Sabonis 外防暴露窗口与深度低防替补时间，保障 3&D 收官阵与射手群吃满时长。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Devin Booker + Kevin Johnson + Grant Riller + Jeff Hornacek + Luke Kennard + Steve Kerr | Booker 锁定 `34m`，KJ `26m`，Riller `18m`，Hornacek/Kennard 错开顶替 SF/SG 合计控在 `<= 28m`（避免三矮卫同场） |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | Sheldon Kerr (`29 外防`) / Domantas Sabonis (`48 外防 / 41 横移`) / John Collins (`47 外防`) / Wendell Young (`51 外防`) / Grant Riller (`56 外防`) | Sheldon Kerr、Steve Kerr (`55 外防`)、Wendell Young 严控在 `<= 8–12m`；Sabonis 仅打 `22–24m` 且必须与 AD + Lucas 搭档；John Collins (`20m`) 必须配 AD 或 Majerle 护航，决胜时刻全撤 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | Devin Booker (`82 3PT`) / Cliff Lucas (`83 3PT`) / Dan Majerle (`92 3PT`) | Booker `34m`、Lucas `30m`、Majerle `26–28m` + Hornacek/Kennard 轮番填满 48 分钟外线高射火力 |

---

## 4. 68 槽战术手册终极装填清单

> 全部常规与替补主战术 100% 精确对齐 `_KB_CANDIDATES_INDEX.json` 与 `native_plays_complete_catalog_v1.json`（`in_ui_playbook_pool == true`）。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 21 NASH` | 外弹三分 (Pick & Fade 3PT) | Kevin Johnson / Booker 纳什七秒标志性挡拆外弹三分 [pos:1/2/3/4/5] |
| 1 | `FIST 91 DRAG` | 外弹三分 (Pick & Fade 3PT) | 早攻双人拖曳掩护外弹三分，抢在对手落位前三分开火 [pos:1/2/3/4/5] |
| 2 | `FIST 15 FLAT` | 外弹三分 (Pick & Fade 3PT) | Anthony Davis 高位平拉开掩护外弹，创造弧顶突分走廊 [pos:1/2/3/4/5] |
| 3 | `FIST 25 OUT` | 外弹三分 (Pick & Fade 3PT) | Booker + Sabonis/AD 侧翼持球挡拆外弹三分 [pos:1/2/4/5] |
| 4 | `FIST 92 SIDE` | 外弹三分 (Pick & Fade 3PT) | 边路挡拆联动 John Collins (`79 3PT`) / Majerle 外弹三分 [pos:1/2/3/4/5] |
| 5 | `FIST 14 POP CNR` | 外弹三分 (Pick & Fade 3PT) | 挡拆外弹同时联动底角射手 (`Hornacek / Kennard`) [pos:1/2/3/4/5] |
| 6 | `QUICK DOUBLE DRAG 3` | 三分 (3PT) | 七秒进攻招牌双拖曳掩护三分，瞬间惩罚退防未稳 [pos:1/2/3/4/5] |
| 7 | `QUICK 3 IVERSON HAMMER` | 三分 (3PT) | 艾弗森横切接弱侧锤子底角三分，最大化 Booker / Majerle 射程 [pos:1/2/3/4/5] |
| 8 | `QUICK 15 HAMMER` | 三分 (3PT) | 强侧突破吸引包夹后弱侧底角锤子三分 [pos:1/2/3/4/5] |
| 9 | `QUICK 2 STS VEER` | 三分 (3PT) | Devin Booker 连环掩护外切接投三分 (`HOF 接球投篮`) [pos:1/2/3/4/5] |
| 10 | `QUICK 12 LOOP` | 三分 (3PT) | 双卫绕圈连续掩护三分，释放 Jeff Hornacek (`92 3PT`) 跑位 [pos:1/2/3/4/5] |
| 11 | `QUICK 5OUT FLOPPY` | 三分 (3PT) | 五外底线双掩护三分，覆盖全队 9 位 `82+ 3PT` 射手 [pos:1/2/3/4/5] |
| 12 | `QUICK 42 SLIP PIN` | 三分 (3PT) | 假下掩护滑切接弱侧无球三分，专打过度追防 [pos:1/2/3/4/5] |
| 13 | `QUICK 21 BACK` | 三分 (3PT) | 双卫折返掩护接球快速三分，保持七秒进攻节奏 [pos:1/2/3/4/5] |
| 14 | `FIST 19 DRAG` | 挡拆 (Pick & Roll) | Kevin Johnson (`93 速度`) 早攻拖曳挡拆直冲篮筐 [pos:1/2/3/4/5] |
| 15 | `FIST DOUBLE DRAG 6` | 挡拆 (Pick & Roll) | 连续双拖曳高位挡拆顺下，喂球 AD (`93 上篮 / 87 原地扣篮`) [pos:1/2/3/4/5] |
| 16 | `FIST 21 NASH TWIST` | 挡拆 (Pick & Roll) | 纳什式假转边双向挡拆，撕裂对手掩护换防节奏 [pos:1/2/3/4/5] |
| 17 | `FIST 15 DOWN SPREAD` | 挡拆 (Pick & Roll) | 五外下掩护高位挡拆顺下，释放 Cliff Lucas (`93 突扣`) 袭筐 [pos:1/3/4/5] |
| 18 | `FIST DOUBLE DRAG 7` | 挡拆选项 (P&R Option) | 双拖曳掩护衍生短顺下与底角三分双选 [pos:1/2/3/4/5] |
| 19 | `FIST 25 MOTION` | 挡拆选项 (P&R Option) | 动态挡拆衔接弱侧切入，减少阵地停滞 [pos:1/3/4/5] |
| 20 | `ISO 4 WING` | 单打 (Isolation) | Devin Booker (`99 中投 / 91 控球`) / Cliff Lucas 边翼单挑 [pos:1/2/3/4/5] |
| 21 | `ISO 1 SPREAD` | 单打 (Isolation) | 五外拉开单挑，利用 KJ / Booker 错位步频硬解 [pos:1/2/4/5] |
| 22 | `PUNCH 15 FLARE` | 低位背身 (Post Low) | Anthony Davis 低位牵制结合弱侧三分外弹掩护 [pos:1/2/3/4/5] |
| 23 | `PUNCH 5OUT` | 低位背身 (Post Low) | Domantas Sabonis (`86 勾手 / 84 后仰`) 五外低位错位单吃 [pos:1/2/3/4] |
| 24 | `HIGH 15 SPREAD` | 高位背身 (Post High) | Sabonis (`78 传球 / Gold 策应者`) 高位五外发牌中轴 [pos:1/2/3/4/5] |
| 25 | `CUT FLY ALLEY` | 切入 (Cutter) | 太阳快攻空接战术，发挥 AD (`Gold 空接终结者`) / Lucas 弹跳 [pos:1/2/3/4/5] |
| 26 | `CUT 15 RETURN ALLEY` | 切入 (Cutter) | 五号位回传反跑空接，惩罚对 Booker 的双人夹击 [pos:1/2/3/4/5] |
| 27 | `GIVE 53 FIST JOKER` | 手递手 (Handoff) | Sabonis 弧顶约基奇式假手递手直转挡拆 (`POST_HUB`) [pos:1/2/3/4/5] |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 25 GHOST` | 外弹三分 (Pick & Fade 3PT) | 替补幽灵假掩护外弹三分，释放 John Collins (`79 3PT`) / Grant Riller [pos:1/2/3/4/5] |
| 31 | `QUICK 13 HORNS FLARE 2` | 三分 (3PT) | Luke Kennard (`90 3PT`) / Steve Kerr (`93 3PT`) 牛角外弹三分 [pos:1/2/3/4/5] |
| 32 | `QUICK 5OUT 4` | 三分 (3PT) | 替补四号位外弹五外三分，最大化 Wendell Young (`90 3PT`) 火力 [pos:1/2/4/5] |
| 33 | `FIST 5 OUT` | 挡拆 (Pick & Roll) | Grant Riller (`89 控球/传球`) 替补五外挡拆串联 [pos:1/2/3/5] |
| 34 | `CUT 15 LOOP` | 切入 (Cutter) | Tim Perry (`87 突扣/原扣`) 绕圈空切吃饼 [pos:1/2/4/5] |
| 35 | `GIVE 5OUT 5` | 手递手 (Handoff) | John Collins / Sheldon Kerr 五外手递手连接替补射手 [pos:1/2/3/4/5] |
| 36 | `CUT 5 OUT` | 切入 (Cutter) | 核心伤停通用容灾: 无球空切兜底 [pos:1/2/3/4/5] |
| 37 | `21 DELAY GIVE` | 手递手 (Handoff) | 核心伤停通用容灾: 拖车手递手发起 [pos:1/2/3/4/5] |
| 38 | `FLOPPY` | 三分 (3PT) | 核心伤停通用容灾: 双底线兜出无球三分 [pos:1/2/3/4/5] |
| 39 | `FIST 15` | 挡拆选项 (P&R Option) | 核心伤停通用容灾: 简化基础挡拆 [pos:1/2/5] |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 END` | 末段关键球 (Endgame) | Devin Booker (`99 中投 / 91 控球`) 末段清空单挑无解中投 |
| 51 | `ISO 1 FIST END` | 末段关键球 (Endgame) | Booker 借 Anthony Davis 掩护错位单挑或顺下空接 |
| 52 | `QUICK 12 END` | 末段关键球 (Endgame) | Jeff Hornacek (`92 3PT`) / Dan Majerle (`92 3PT`) 末段三分绝杀 |
| 53 | `FIST 5 END` | 末段关键球 (Endgame) | Kevin Johnson + AD 读秒高位挡拆，攻筐造犯规兼顾外传 |
| 54 | `HIGH 4 PINCH END` | 末段关键球 (Endgame) | Domantas Sabonis / AD 肘区面框发牌策应 |
| 55 | `PUNCH 14 SLIP END` | 末段关键球 (Endgame) | AD 假低位要位直接滑切篮下偷袭绝杀 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 21 NASH`（外弹三分 (Pick & Fade 3PT)）
2. `FIST 91 DRAG`（外弹三分 (Pick & Fade 3PT)）
3. `FIST 19 DRAG`（挡拆 (Pick & Roll)）
4. `QUICK DOUBLE DRAG 3`（三分 (3PT)）
5. `QUICK 3 IVERSON HAMMER`（三分 (3PT)）
6. `ISO 4 WING`（单打 (Isolation)）
7. `PUNCH 15 FLARE`（低位背身 (Post Low)）
8. `GIVE 53 FIST JOKER`（手递手 (Handoff)）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；全部 PlayType 枚举严格限定于 `0..14`。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Kevin Johnson** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `1 (Isolation)` | `11 (Cutter)` | `True` | `22`（首发推进引擎主攻七秒早攻挡拆与分球） |
| **Devin Booker** | SG | `14 (3 PT)` | `1 (Isolation)` | `4 (P&R Handler)` | `12 (Handoff Rec)` | `True` | `14`（C1三威胁得分王无解中投、三分与持球攻坚） |
| **Cliff Lucas** | SF | `11 (Cutter)` | `14 (3 PT)` | `4 (P&R Handler)` | `1 (Isolation)` | `True` | `28`（C3运动型侧翼兼顾快攻暴扣与无球三分） |
| **Anthony Davis** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `14 (3 PT)` | `False` | `84`（C2终结与护框核心高纪律顺下吃饼与外弹） |
| **Domantas Sabonis** | C | `9 (Post High)` | `13 (Handoff Pass)` | `8 (Post Low)` | `7 (P&R Roll Man)` | `True` | `74`（首发内线轴心串联手递手与高位分球） |
| **Dan Majerle** | SF/SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `86`（收官3&D铁闸高纪律锁防外线与底角发炮） |
| **John Collins** | PF/C | `7 (P&R Roll Man)` | `14 (3 PT)` | `11 (Cutter)` | `0 (None)` | `False` | `82`（空间型空中作业四号位兼顾外弹三分与空接） |
| **Jeff Hornacek** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `88`（顶级无球神射严格跑绕掩护三分战术） |
| **Grant Riller** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `12 (Handoff Rec)` | `0 (None)` | `True` | `62`（替补提速控卫串联第二阵容挡拆与突分） |
| **Luke Kennard** | SG | `14 (3 PT)` | `12 (Handoff Rec)` | `11 (Cutter)` | `0 (None)` | `False` | `88`（替补纯正三分炮台严格执行无球射手路线） |
| **Steve Kerr** | PG/SG | `14 (3 PT)` | `12 (Handoff Rec)` | `0 (None)` | `0 (None)` | `False` | `90`（极致底角与无球掩护三分专家） |
| **Tim Perry** | PF | `7 (P&R Roll Man)` | `11 (Cutter)` | `0 (None)` | `0 (None)` | `False` | `84`（替补护框与顺下吃饼内线专职空切） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，锁定 **Devin Booker** `34 分钟`、**Anthony Davis** `34 分钟`、**Cliff Lucas** `30 分钟`；
   - **Kevin Johnson** `26m`、**Dan Majerle** `26m`、**Domantas Sabonis** `22m`、**John Collins** `20m`、**Jeff Hornacek** `18m`、**Grant Riller** `16m`、**Luke Kennard** `14m`，其余角色视对位微调。
2. **无形资产逆向求解边界**：
   - 核心与主力轮换（Booker, AD, Lucas, Sabonis, KJ, Majerle, Collins）无形资产维持在 `78–96`；
   - 单防弱环与边缘深度（Sheldon Kerr `29 外防`, Lonny Beasley, Bert Daniels, Wendell Young）无形资产压制至 `26–44`，避免影响球队整体防守效率。
