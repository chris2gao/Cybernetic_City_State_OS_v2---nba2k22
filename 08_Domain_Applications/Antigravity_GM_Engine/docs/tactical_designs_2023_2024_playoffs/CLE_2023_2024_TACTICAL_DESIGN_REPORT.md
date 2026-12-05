# 克利夫兰骑士 (CLE) 2023-24 赛季季后赛 16 强攻防战术与上场数据深化报告

> **文档标识 (Document ID)**: `SOP-PLAYOFFS-16-TEAM-TACTICAL-DESIGN-V1 (2026-12 季后赛专项版)`  
> **数据基准**: `2023-2024_M07_PLAYOFFS`（常规赛 82 场完赛暨季后赛开打全量快照）  
> **季后赛席位**: `East #3`（常规赛战绩 **`56-26`**，胜率 `0.683`，场均得分 `106.5` / 失分 `100.4`）  
> **PlaybookID 独占绑定**: `3` (`Cavaliers Playbook`, 严格 1 对 1 独占绑定)  

---

## 1. 球队风格诊断与建队思路

### 1.0 本季实测上场球员数据表现与轮换效率诊断 (Active-Rotation Data Research)
> 依据 `2023-2024_M07_PLAYOFFS` `player_monthly_stats` 全量提取本队实际登场上场球员（共 **13** 人），用于剔除未上场/低效球员、紧缩季后赛 **9 人** 核心轮换：

| 球员 | 位置 | 场次 (GP) | 场均时间 (MPG) | 得分 (PPG) | 篮板 (RPG) | 助攻 (APG) | 投篮 (FG%) | 三分 (3P%) | 季后赛轮换定位 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Donovan Mitchell** | SG | 62 | 35.7 | 21.5 | 4.0 | 6.5 | 50.7% | 36.9% | 首发核心 |
| **Anthony Watson** | PG | 42 | 33.5 | 14.0 | 2.6 | 7.5 | 40.9% | 28.5% | 首发核心 |
| **Evan Mobley** | PF | 82 | 31.6 | 20.5 | 10.0 | 4.6 | 57.6% | 26.2% | 首发核心 |
| **Uwe Blab** | C | 73 | 27.8 | 11.3 | 8.5 | 1.0 | 60.5% | 3.9% | 首发核心 |
| **Keith Lee** | PF | 70 | 26.9 | 11.1 | 8.5 | 1.1 | 61.0% | 13.8% | 季后赛轮换 |
| **Isaac Okoro** | SF | 82 | 26.1 | 9.4 | 2.8 | 1.9 | 50.3% | 32.5% | 首发核心 |
| **Jarrett Allen** | C | 82 | 25.3 | 11.2 | 7.7 | 1.3 | 55.7% | 0.0% | 季后赛轮换 |
| **Caris LeVert** | SG | 82 | 23.4 | 9.6 | 2.4 | 4.2 | 47.8% | 27.4% | 季后赛轮换 |
| **John Wall** | PG | 82 | 21.4 | 7.1 | 1.2 | 5.2 | 38.9% | 25.1% | 季后赛轮换 |
| **Ricky Rubio** | PG | 30 | 12.2 | 2.8 | 1.1 | 3.8 | 27.4% | 21.4% | 常规赛边缘 |
| **Hot Rod Williams** | PF | 82 | 10.5 | 2.9 | 2.4 | 1.8 | 36.3% | 0.0% | 常规赛边缘 |
| **Georges Niang** | PF | 12 | 10.1 | 3.1 | 1.1 | 0.6 | 48.3% | 45.0% | 常规赛边缘 |
| **Danilo Gallinari** | PF | 40 | 9.8 | 3.0 | 0.7 | 0.7 | 40.0% | 22.6% | 常规赛边缘 |

### 1.1 季后赛紧缩核心轮换盘点（基于 2023-2024_M07_PLAYOFFS 实测数据）
* **第一核心与进攻发动机**：**Evan Mobley**（战力评分 `98`，常规赛 `31.6m / 20.5p`），季后赛第一持球攻坚点。
* **第二核心与二号终结点**：**Donovan Mitchell**（战力评分 `98`，常规赛 `35.7m / 21.5p`），承担次级发起与关键时刻接应。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Anthony Watson**
  - 首发 SG: **Donovan Mitchell**
  - 首发 SF: **Isaac Okoro**
  - 首发 PF: **Evan Mobley**
  - 首发 C: **Uwe Blab**
* **季后赛主要替补轮换 (Bench 4，紧缩至 9 人)**：包含 Keith Lee, Caris LeVert, Jarrett Allen, John Wall。

### 1.2 建队思路定调
* **主建队路线**：**【双控卫挡拆发动机 + 双塔防守反击流（季后赛紧缩高强度版）】**。
* **教练战术体系建议**：
  - **PreferredSystem / ActiveSystem**：`Pace & Space`
  - **进攻重点 POE 1–3**：`Pick & Roll Offense (挡拆进攻)` → `Space The Floor (拉开空间投射)` → `Play Through Star (围绕巨头核心发起)`
  - **Freelance 1–4 优先级**：`21 (PACE)` / `5 (FOUR_OUT)` → `16 (WARRIORS)` → `18 (FLOW)` → `24 (SEVEN_SECONDS)`
  - **教练节奏与轮换紧缩**：`RunPlayTendency: 78`、`BenchDepth: 9`（季后赛严控 9 人轮换，缩短替补垃圾时间）。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名有效三分射手（3PT 能力值 ≥ 78）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**14 / 38**。
  - 占比得分：**36.8%**（按原生目录核算）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），排除 80 年代以前过时无三分战术。

1. **Evan Mobley（核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：高位五外展开挡拆，拉空禁区走廊，创造绝佳急停三分或顺下连线机会。
   - `FIST 14 STS DOWN` *(挡拆选项)*：挡拆起手接连环下掩护，迫使对方换防后小打大或直接干拔三分。
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：破包夹短顺下分球，精准找底角大空位射手。
   - `ISO 1 GO SIDE` *(单打)*：季后赛防线收紧时的一对一强拆撕裂。
   - `PUNCH 13 BOX RIP` *(背身/错位)*：牛角背掩护接球背身点名对方防守弱环。
2. **Donovan Mitchell（核心专属战术池，4 个）**：
   - `QUICK 12 STS` *(三分)*：连环无球掩护兜出，高效接球投篮。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子战术，惩罚对手强侧过度协防。
   - `FIST 15 SLIP` *(挡拆)*：假掩护直接滑切顺下，破解季后赛无限换防。
   - `GIVE 23 PISTOL` *(手递手)*：边线手枪战术推进，手递手接球直接攻筐或急停中投。
3. **Keith Lee（第六人核心替补战术池，3 个，装配入 Bench 槽）**：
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
   - **核心优势面**：Evan Mobley/Donovan Mitchell 错峰带队，保持场上始终有至少一位持球核心。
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
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Anthony Watson + Donovan Mitchell 等 | 季后赛严控 3 后卫同场，双卫吃满 68-74m，替补后卫 <= 24m |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | 外防 < 65 球员 | 季后赛防被针对点名单挑，严格限时 <= 16m |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | 3PT ≥ 80 / 命中率≥37%射手 | 维持季后赛半场阵地绝对进攻空间 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **38 条 UI 可见主战术**；末段槽 6 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 28 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 14 STS DOWN` | 挡拆战术选项 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 1 | `FIST 15 HORNS STS` | 挡拆战术 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 2 | `FIST 15 GIVE HORNS` | 挡拆战术 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 3 | `FIST 5 SHORT 4 CNR` | 挡拆战术选项 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 4 | `FIST 25 HORNS RIP` | 挡拆战术 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 5 | `FIST 24 HORNS FLEX` | 挡拆战术 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 6 | `FIST 14 HORNS FLAT` | 挡拆外弹三分 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 7 | `FIST 14 POP CNR` | 挡拆外弹三分 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 8 | `FIST 15 POP` | 挡拆外弹三分 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 9 | `FIST 15 5OUT SPREAD` | 挡拆外弹三分 | Evan Mobley/Uwe Blab 主力体系联动执行 |
| 10 | `FIST 15 SLIP` | 挡拆战术 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 11 | `CUT 15 SLIP` | 挡拆战术 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 12 | `CUT 15 HORNS ALLEY` | 切入 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 13 | `CUT 15 RETURN ALLEY` | 切入 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 14 | `CUT 14 ALLEY` | 切入 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 15 | `CUT 2 ALLEY` | 切入 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 16 | `QUICK 12 STS` | 三分 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 17 | `QUICK 12 HAMMER` | 三分 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 18 | `QUICK 12 FLARE` | 三分 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 19 | `QUICK 12 ELEVATOR` | 三分 | Evan Mobley/Donovan Mitchell 核心持球与空间终结配合 |
| 20 | `FLOPPY` | 三分 | Donovan Mitchell 与外线射手群阵地战术 |
| 21 | `GIVE 42 HORNS FIST` | 手递手 | Donovan Mitchell 与外线射手群阵地战术 |
| 22 | `GIVE 23 PISTOL` | 手递手 | Donovan Mitchell 与外线射手群阵地战术 |
| 23 | `GIVE 12 FLIP` | 手递手 | Donovan Mitchell 与外线射手群阵地战术 |
| 24 | `HIGH 14 FIST` | 高位背身单打 | Donovan Mitchell 与外线射手群阵地战术 |
| 25 | `HIGH 45 BOX` | 高位背身单打 | Donovan Mitchell 与外线射手群阵地战术 |
| 26 | `ISO 5OUT 2` | 单打 | Donovan Mitchell 与外线射手群阵地战术 |
| 27 | `FIST 1 POP` | 挡拆外弹三分 | Donovan Mitchell 与外线射手群阵地战术 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 15` | 挡拆战术选项 | Keith Lee 领衔替补阵容衔接段战术 |
| 31 | `FIST 72 HORNS DBL` | 挡拆战术 | Keith Lee 领衔替补阵容衔接段战术 |
| 32 | `FIST 14 DOWN` | 挡拆战术 | Keith Lee 领衔替补阵容衔接段战术 |
| 33 | `FIST 4 OUT SHORT` | 挡拆外弹三分 | Keith Lee 领衔替补阵容衔接段战术 |
| 34 | `QUICK 12 PINDOWN` | 三分 | Keith Lee 领衔替补阵容衔接段战术 |
| 35 | `QUICK 13 FLARE` | 三分 | Keith Lee 领衔替补阵容衔接段战术 |
| 36 | `CUT 5 OUT` | 切入 | 【全队通用容灾】五外无球后门空切，核心伤停时保底稳定袭筐 |
| 37 | `21 DELAY GIVE` | 手递手 | 【全队通用容灾】弧顶延迟发牌手递手，避免陷入停球盲目单打 |
| 38 | `FLOPPY` | 三分 | 【全队通用容灾】经典双底线掩护射手兜出，高容错制造空位三分 |
| 39 | `FIST 15` | 挡拆战术选项 | 【全队通用容灾】基础高位 1-5 挡拆多选项，全员可用破僵局 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 6 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 FIST END` | 单打 | 终场决胜：假挡拆诱导换防后由米切尔单打对方最弱防守人 |
| 51 | `ISO 1 GO END` | 单打 | 终场推转换：米切尔极致爆发速度拉开强突绝杀 |
| 52 | `FIST 5 END` | 挡拆战术 | 终场最后一攻：加兰+阿伦/莫布利经典 1-5 高位挡拆决胜 |
| 53 | `QUICK 12 END` | 中投/绝杀三分 | 终场外线绝杀：双塔掩护送米切尔/加兰借屏障抢投绝杀 |
| 54 | `HIGH 4 PINCH END` | 高位背身单打 | 莫布利高位轴心发牌：防对手末段夹击后场连线 |
| 55 | `ISO 1 END` | 单打 | 极致五外清空一对一生吃绝杀 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 14 STS DOWN`（核心快捷战术）
2. `FIST 15 HORNS STS`（核心快捷战术）
3. `HIGH 45 BOX`（核心快捷战术）
4. `CUT 15 HORNS ALLEY`（核心快捷战术）
5. `QUICK 12 ELEVATOR`（核心快捷战术）
6. `QUICK 12 FLARE`（核心快捷战术）
7. `GIVE 42 HORNS FIST`（核心快捷战术）
8. `ISO 5OUT 2`（核心快捷战术）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；仅针对季后赛 **9 人** 核心轮换配置。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Anthony Watson** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Donovan Mitchell** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Isaac Okoro** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（季后赛紧缩轮换纪律） |
| **Evan Mobley** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Uwe Blab** | C | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Keith Lee** | PF | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **Caris LeVert** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |
| **Jarrett Allen** | C | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（季后赛紧缩轮换纪律） |
| **John Wall** | PG | `4 (P&R Handler)` | `1 (Isolation)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（季后赛紧缩轮换纪律） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **季后赛核心出场时间锁定**：
   - 第一核心 **Evan Mobley** 出场 **37–39 分钟**，第二核心 **Donovan Mitchell** 出场 **35–37 分钟**；
   - 紧缩至 **9 人轮换**，第 10 人起非垃圾时间不进入常规轮换。
2. **无形资产逆向求解边界**：
   - 季后赛核心首发（Anthony Watson, Donovan Mitchell, Isaac Okoro, Evan Mobley, Uwe Blab）无形资产锁定 `86–98`；
   - 季后赛第 6–9 人锁定 `68–76`；其余边缘替补统一压低至 `25–35`。
