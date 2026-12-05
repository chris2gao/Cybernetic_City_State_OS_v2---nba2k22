# 丹佛掘金 (DEN) 2023-24 赛季季后赛 16 强攻防战术与上场数据深化报告

> **文档标识 (Document ID)**: `SOP-PLAYOFFS-16-TEAM-TACTICAL-DESIGN-V1 (2026-12 季后赛专项版)`  
> **数据基准**: `2023-2024_M07_PLAYOFFS`（常规赛 82 场完赛暨季后赛开打全量快照）  
> **季后赛席位**: `West #1`（常规赛战绩 **`56-26`**，胜率 `0.683`，场均得分 `110.4` / 失分 `101.6`）  
> **PlaybookID 独占绑定**: `17` (`Nuggets Playbook`, 严格 1 对 1 独占绑定)  

---

## 1. 球队风格诊断与建队思路

### 1.0 本季实测上场球员数据表现与轮换效率诊断 (Active-Rotation Data Research)
> 依据 `2023-2024_M07_PLAYOFFS` `player_monthly_stats` 全量提取本队实际登场上场球员（共 **14** 人），用于剔除未上场/低效球员、紧缩季后赛 **9 人** 核心轮换：

| 球员 | 位置 | 场次 (GP) | 场均时间 (MPG) | 得分 (PPG) | 篮板 (RPG) | 助攻 (APG) | 投篮 (FG%) | 三分 (3P%) | 季后赛轮换定位 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Jamal Murray** | PG | 76 | 35.2 | 20.9 | 2.1 | 6.9 | 46.8% | 37.6% | 首发核心 |
| **Nikola Jokic** | C | 82 | 34.6 | 17.9 | 11.5 | 9.0 | 49.1% | 39.5% | 季后赛轮换 |
| **Michael Porter Jr.** | SF | 57 | 33.4 | 19.2 | 7.1 | 3.6 | 49.2% | 45.2% | 首发核心 |
| **Blair Rasmussen** | C | 81 | 31.4 | 14.1 | 9.9 | 2.3 | 54.8% | 7.7% | 首发核心 |
| **Aaron Gordon** | PF | 82 | 29.1 | 10.6 | 5.8 | 4.1 | 40.2% | 26.1% | 首发核心 |
| **Zeke Nnaji** | PF | 82 | 25.4 | 10.0 | 4.2 | 1.0 | 41.6% | 32.8% | 季后赛轮换 |
| **Juan Toscano** | SF | 66 | 21.3 | 7.2 | 3.1 | 3.0 | 44.9% | 37.7% | 季后赛轮换 |
| **Tony Costner** | C | 70 | 20.0 | 8.6 | 4.7 | 3.0 | 47.5% | 0.0% | 常规赛边缘 |
| **Kentavious Caldwell-Pope** | SG | 63 | 15.9 | 6.1 | 0.8 | 0.9 | 45.7% | 29.5% | 首发核心 |
| **DeAndre Jordan** | C | 40 | 15.6 | 5.7 | 5.6 | 1.0 | 70.1% | 0.0% | 常规赛边缘 |
| **Markus Howard** | PG | 33 | 13.6 | 5.6 | 0.7 | 1.6 | 46.9% | 38.2% | 季后赛轮换 |
| **Reggie Jackson** | PG | 16 | 12.4 | 4.6 | 0.1 | 2.2 | 33.7% | 27.8% | 常规赛边缘 |
| **Vlatko Cancar** | PF | 31 | 10.3 | 3.8 | 1.5 | 0.5 | 48.8% | 42.9% | 常规赛边缘 |
| **Justin Holiday** | SF | 1 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0% | 0.0% | 常规赛边缘 |

### 1.1 季后赛紧缩核心轮换盘点（基于 2023-2024_M07_PLAYOFFS 实测数据）
* **第一核心与进攻发动机**：**Blair Rasmussen**（战力评分 `98`，常规赛 `31.4m / 14.1p`），季后赛第一持球攻坚点。
* **第二核心与二号终结点**：**Jamal Murray**（战力评分 `98`，常规赛 `35.2m / 20.9p`），承担次级发起与关键时刻接应。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Jamal Murray**
  - 首发 SG: **Kentavious Caldwell-Pope**
  - 首发 SF: **Michael Porter Jr.**
  - 首发 PF: **Aaron Gordon**
  - 首发 C: **Blair Rasmussen**
* **季后赛主要替补轮换 (Bench 4，紧缩至 9 人)**：包含 Nikola Jokic, Juan Toscano, Zeke Nnaji, Markus Howard。

### 1.2 建队思路定调
* **主建队路线**：**【约基奇高位发牌中轴 + 穆雷手递手双人舞流（季后赛紧缩高强度版）】**。
* **教练战术体系建议**：
  - **PreferredSystem / ActiveSystem**：`Teamwork`
  - **进攻重点 POE 1–3**：`Pick & Roll Offense (挡拆进攻)` → `Space The Floor (拉开空间投射)` → `Play Through Star (围绕巨头核心发起)`
  - **Freelance 1–4 优先级**：`21 (PACE)` / `5 (FOUR_OUT)` → `16 (WARRIORS)` → `18 (FLOW)` → `24 (SEVEN_SECONDS)`
  - **教练节奏与轮换紧缩**：`RunPlayTendency: 78`、`BenchDepth: 9`（季后赛严控 9 人轮换，缩短替补垃圾时间）。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名有效三分射手（3PT 能力值 ≥ 78）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**12 / 40**。
  - 占比得分：**30.0%**（按原生目录核算）。
* **空间门禁结论**：**【非五外空间体系 (Teamwork)，按阵地/防守逻辑配比: PASS】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），排除 80 年代以前过时无三分战术。

1. **Blair Rasmussen（核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：高位五外展开挡拆，拉空禁区走廊，创造绝佳急停三分或顺下连线机会。
   - `FIST 14 STS DOWN` *(挡拆选项)*：挡拆起手接连环下掩护，迫使对方换防后小打大或直接干拔三分。
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：破包夹短顺下分球，精准找底角大空位射手。
   - `ISO 1 GO SIDE` *(单打)*：季后赛防线收紧时的一对一强拆撕裂。
   - `PUNCH 13 BOX RIP` *(背身/错位)*：牛角背掩护接球背身点名对方防守弱环。
2. **Jamal Murray（核心专属战术池，4 个）**：
   - `QUICK 12 STS` *(三分)*：连环无球掩护兜出，高效接球投篮。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子战术，惩罚对手强侧过度协防。
   - `FIST 15 SLIP` *(挡拆)*：假掩护直接滑切顺下，破解季后赛无限换防。
   - `GIVE 23 PISTOL` *(手递手)*：边线手枪战术推进，手递手接球直接攻筐或急停中投。
3. **Nikola Jokic（第六人核心替补战术池，3 个，装配入 Bench 槽）**：
   - `FIST 15` *(基础挡拆选项)*：衔接段清晰高效的双人挡拆。
   - `QUICK 13 FLARE` *(三分)*：外弹掩护接球跳投三分。
   - `PUNCH 24` *(背身单打)*：腰位错位单挑惩罚对手替补。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套季后赛 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters)**：
   - **核心优势面**：常规赛验证过的最高净效率组合，主攻双核与空间射手最大化拉开防线。
   - **联动战术**：`FIST 14 STS DOWN`、`FIST 15 5OUT SPREAD`、`QUICK 12 STS`、`GIVE 23 PISTOL`、`CUT 15 HORNS ALLEY`。
2. **阵容 B：衔接段阵 (Staggered Core + Bench)**：
   - **核心优势面**：Blair Rasmussen/Jamal Murray 错峰带队，保持场上始终有至少一位持球核心。
   - **联动战术**：`FIST 15`、`GIVE 53 FIST`、`HIGH 15 CLEAR`、`QUICK 13 FLARE`、`PUNCH 24`。
3. **阵容 C：高强度防守反击阵 (Playoff Transition)**：
   - **核心优势面**：保护后场篮板、减少非受迫性失误、快速抢攻未落位防线。
   - **联动战术**：`QUICK 12 DOWN ELEVATOR`、`FIST 14 DOWN`、`ISO 1 SPREAD`、`CUT 15 HOOK ALLEY`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup)**：
   - **核心优势面**：季后赛最后 5 分钟抗无限换防点名，确保关键球命中率。
   - **联动战术**：`ISO 1 FIST END`、`ISO 1 GO END`、`FIST 5 END`、`PUNCH 32 FIST END`、`HIGH 4 PINCH END`、`ISO 1 END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：推荐控制在 **`40–45`**，季后赛严防放空底角射手。
* **`ZoneUsage` 联防使用率**：推荐保持在 **`5–10`**，主力人盯人为主，短暂联防打乱对手节奏。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 季后赛门禁约束**：主力双核拉满 36–39 分钟，防守漏洞严控 <= 14–18 分钟，严防后卫拥挤踩踏。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队季后赛执行策略说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Jamal Murray + Kentavious Caldwell-Pope 等 | 季后赛严控 3 后卫同场，双卫吃满 68-74m，替补后卫 <= 24m |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | 外防 < 65 球员 | 季后赛防被针对点名单挑，严格限时 <= 16m |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | 3PT ≥ 80 / 命中率≥37%射手 | 维持季后赛半场阵地绝对进攻空间 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **40 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `GIVE 53 FIST JOKER` | 手递手 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 1 | `GIVE 5OUT NUG 52` | 手递手 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 2 | `GIVE 52 5OUT` | 手递手 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 3 | `GIVE 42 HORNS FIST` | 手递手 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 4 | `GIVE 15 ELBOW FLEX` | 手递手 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 5 | `HIGH 5OUT` | 高位背身单打 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 6 | `HIGH 15 CLEAR` | 高位背身单打 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 7 | `HIGH 15 SPREAD` | 高位背身单打 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 8 | `FIST 15 POP` | 挡拆外弹三分 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 9 | `FIST 14 POP CNR` | 挡拆外弹三分 | Blair Rasmussen/Blair Rasmussen 主力体系联动执行 |
| 10 | `FIST 14 HORNS FLAT` | 挡拆外弹三分 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 11 | `FIST 14 SIDE STS` | 挡拆外弹三分 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 12 | `FIST 5OUT 4` | 挡拆战术选项 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 13 | `FIST 5 SHORT 4 CNR` | 挡拆战术选项 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 14 | `FIST 14 STS DOWN` | 挡拆战术选项 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 15 | `FIST 15 SLIP` | 挡拆战术 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 16 | `CUT 15 SLIP` | 挡拆战术 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 17 | `FIST 15 GIVE` | 挡拆战术 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 18 | `FLOPPY` | 三分 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 19 | `QUICK 12 HAMMER` | 三分 | Blair Rasmussen/Jamal Murray 核心持球与空间终结配合 |
| 20 | `QUICK 12 FLARE` | 三分 | Jamal Murray 与外线射手群阵地战术 |
| 21 | `QUICK 12 STS` | 三分 | Jamal Murray 与外线射手群阵地战术 |
| 22 | `QUICK 3 RIP 5OUT` | 三分 | Jamal Murray 与外线射手群阵地战术 |
| 23 | `QUICK 2 FLARE CNR` | 三分 | Jamal Murray 与外线射手群阵地战术 |
| 24 | `CUT 14 ALLEY` | 切入 | Jamal Murray 与外线射手群阵地战术 |
| 25 | `CUT 15 HORNS ALLEY` | 切入 | Jamal Murray 与外线射手群阵地战术 |
| 26 | `CUT 15 RETURN ALLEY` | 切入 | Jamal Murray 与外线射手群阵地战术 |
| 27 | `PUNCH 14 SLIP` | 低位背身单打 | Jamal Murray 与外线射手群阵地战术 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 12 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 15` | 挡拆战术选项 | Nikola Jokic 领衔替补阵容衔接段战术 |
| 31 | `FIST 4 OUT SHORT` | 挡拆外弹三分 | Nikola Jokic 领衔替补阵容衔接段战术 |
| 32 | `FIST 15 DOWN SPREAD` | 挡拆战术 | Nikola Jokic 领衔替补阵容衔接段战术 |
| 33 | `FIST 14 POP` | 挡拆外弹中投 | Nikola Jokic 领衔替补阵容衔接段战术 |
| 34 | `GIVE 51 5OUT` | 手递手 | Nikola Jokic 领衔替补阵容衔接段战术 |
| 35 | `GIVE 35 ELBOW PITCH` | 手递手 | Nikola Jokic 领衔替补阵容衔接段战术 |
| 36 | `CUT 5 OUT` | 切入 | 【全队通用容灾】五外无球后门空切，核心伤停时保底稳定袭筐 |
| 37 | `21 DELAY GIVE` | 手递手 | 【全队通用容灾】弧顶延迟发牌手递手，避免陷入停球盲目单打 |
| 38 | `FLOPPY` | 三分 | 【全队通用容灾】经典双底线掩护射手兜出，高容错制造空位三分 |
| 39 | `FIST 15` | 挡拆战术选项 | 【全队通用容灾】基础高位 1-5 挡拆多选项，全员可用破僵局 |
| 40 | `CUT 2 DIVE 4 OUT` | 切入 | Nikola Jokic 领衔替补阵容衔接段战术 |
| 41 | `PUNCH 3 HAMMER` | 后卫背身单打 | Nikola Jokic 领衔替补阵容衔接段战术 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 FIST END` | 单打 | 穆雷关键球决杀：假挡拆点名换防后单打干拔中投/三分 |
| 51 | `ISO 1 GO END` | 单打 | 穆雷/波特：清空一侧高速单挑强吃取分 |
| 52 | `FIST 5 END` | 挡拆战术 | 穆雷+约基奇：最后时刻决胜回合终极 1-5 挡拆二人转 |
| 53 | `HIGH 4 PINCH END` | 高位背身单打 | 约基奇：最后时刻高位 Pinch Post 组织发牌防包夹 |
| 54 | `PUNCH 14 SLIP END` | 低位背身单打 | 约基奇/戈登：低位假掩护滑切终结上篮 |
| 55 | `PUNCH 32 FIST END` | 后卫背身单打 | 穆雷/侧翼错位背身单打转挡拆终结 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `GIVE 53 FIST JOKER`（核心快捷战术）
2. `GIVE 5OUT NUG 52`（核心快捷战术）
3. `GIVE 52 5OUT`（核心快捷战术）
4. `GIVE 42 HORNS FIST`（核心快捷战术）
5. `GIVE 15 ELBOW FLEX`（核心快捷战术）
6. `HIGH 5OUT`（核心快捷战术）
7. `HIGH 15 CLEAR`（核心快捷战术）
8. `HIGH 15 SPREAD`（核心快捷战术）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；仅针对季后赛 **9 人** 核心轮换配置。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Jamal Murray** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Kentavious Caldwell-Pope** | SG | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Michael Porter Jr.** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Aaron Gordon** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Blair Rasmussen** | C | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Nikola Jokic** | C | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Juan Toscano** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Zeke Nnaji** | PF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Markus Howard** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **季后赛核心出场时间锁定**：
   - 第一核心 **Blair Rasmussen** 出场 **37–39 分钟**，第二核心 **Jamal Murray** 出场 **35–37 分钟**；
   - 紧缩至 **9 人轮换**，第 10 人起非垃圾时间不进入常规轮换。
2. **无形资产逆向求解边界**：
   - 季后赛核心首发（Jamal Murray, Kentavious Caldwell-Pope, Michael Porter Jr., Aaron Gordon, Blair Rasmussen）无形资产锁定 `86–98`；
   - 季后赛第 6–9 人锁定 `68–76`；其余边缘替补统一压低至 `25–35`。
