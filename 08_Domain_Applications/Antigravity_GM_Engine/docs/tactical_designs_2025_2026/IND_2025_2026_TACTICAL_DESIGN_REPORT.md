# 印第安纳步行者 (IND) 2025-26 赛季攻防战术体系与手册设计报告

> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1 (2026-12 Workflow 审计修正版)`  
> **数据基准**: `2025-2026_M01_NOV`（最新全量采集快照）  
> **PlaybookID 独占绑定**: `18` (`Pacers Playbook`, 严格 1 对 1 独占绑定，Preflight CAS 校验 100% 通过)  
> **全联盟权威地位**: 本报告为该队 2025-2026 赛季第一权威战术信息源，直接用于指导全维度球队研究任务。  

---

## 1. 球队风格诊断与建队思路

### 1.1 现役核心轮换盘点（基于 2025-2026_M01_NOV 真实采集）
* **第一核心与进攻发动机**：**Tyrese Haliburton**（战力评分 `98`，场上主力核心），具备顶级的战术牵引力与攻坚能力。
* **第二核心与二号终结点**：**Pascal Siakam**（战力评分 `98`），提供稳定的第二进攻发起与核心终结火力。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **Tyrese Haliburton**
  - 首发 SG: **Reggie Miller**
  - 首发 SF: **Wayman Tisdale**
  - 首发 PF: **Pascal Siakam**
  - 首发 C: **Wallace Cross**
* **主要轮换席深度 (Key Rotation)**：包含 Kendrick Nunn, Vern Fleming, Jack Malone, Chuck Person, Aaron Nesmith 等核心功能球员。

### 1.2 建队思路定调
* **主建队路线**：**【Tyrese Haliburton 极速挡拆推进 + 外线炮台群七秒抢投】**。
* **教练战术体系建议**：
  - **PreferredSystem / ActiveSystem**：`Seven Seconds`
  - **进攻重点 POE 1–3**：`Pick & Roll Offense (挡拆进攻)` → `Space The Floor (拉开空间投射)` → `Play Through Star (围绕巨头核心发起)`
  - **Freelance 1–4 优先级**：`21 (PACE)` / `5 (FOUR_OUT)` → `16 (WARRIORS)` → `18 (FLOW)` → `24 (SEVEN_SECONDS)`
  - **教练节奏与战术倾向**：`RunPlayTendency: 75`（战术纪律严明且防僵化），`Tempo: 55–60`。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **3/5** 名有效三分射手（3PT 能力值 ≥ 78）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**16 / 44**。
  - 占比得分：**36.4%**（按原生目录核算）。
* **空间门禁结论**：**【有效三分空间指数门禁: PASS 达标】**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），排除 80 年代以前过时无三分战术。

1. **Tyrese Haliburton（核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：高位五外展开挡拆，拉空禁区走廊，创造绝佳急停三分或顺下连线机会。
   - `FIST 14 STS DOWN` *(挡拆选项)*：挡拆起手接连环下掩护，迫使对方换防后小打大或直接干拔三分。
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：破包夹短顺下分球，精准找底角大空位射手。
   - `ISO 1 GO SIDE` *(单打)*：转换推进或错位防守时的强行一对一撕裂。
   - `PUNCH 13 BOX RIP` *(背身/错位)*：牛角背掩护接球背身硬吃对方防守弱环。
2. **Pascal Siakam（核心专属战术池，4 个）**：
   - `QUICK 12 STS` *(三分)*：连环无球掩护兜出，专打二号位高效接球投篮。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子战术，强侧突分后定点致命三分。
   - `FIST 15 SLIP` *(挡拆)*：假掩护直接滑切空接顺下，高效破除对手无限换防。
   - `GIVE 23 PISTOL` *(手递手)*：边线手枪战术推进，手递手接球直接攻筐或追身中投。
3. **Kendrick Nunn（第六人核心替补战术池，3 个，装配入 Bench 槽）**：
   - `FIST 15` *(基础挡拆选项)*：替补席清晰高效的双人挡拆。
   - `QUICK 13 FLARE` *(三分)*：外弹掩护接球跳投三分。
   - `PUNCH 24` *(背身单打)*：腰位错位单挑惩罚替补防守短板。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套核心 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters)**：
   - **核心优势面**：全场空间拉满、主攻大核与无球射手完美互补，攻防一体化推进。
   - **联动战术**：`FIST 14 STS DOWN`、`FIST 15 5OUT SPREAD`、`QUICK 12 STS`、`GIVE 23 PISTOL`、`CUT 15 HORNS ALLEY`。
2. **阵容 B：衔接段阵 (Staggered Core + Bench)**：
   - **核心优势面**：核心之一带替补，精简战术链路，强化手递手与高位发牌。
   - **联动战术**：`FIST 15`、`GIVE 53 FIST`、`HIGH 15 CLEAR`、`QUICK 13 FLARE`、`PUNCH 24`。
3. **阵容 C：纯替补提速阵 (Bench Unit)**：
   - **核心优势面**：提速推快攻转换，拉开外线空间，乱战中突施冷箭。
   - **联动战术**：`QUICK 12 DOWN ELEVATOR`、`FIST 14 DOWN`、`ISO 1 SPREAD`、`CUT 15 HOOK ALLEY`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup)**：
   - **核心优势面**：抗无限换防、双核单名单挑错位硬解，保护后场篮板。
   - **联动战术**：`ISO 1 FIST END`、`ISO 1 GO END`、`FIST 5 END`、`PUNCH 32 FIST END`、`HIGH 4 PINCH END`、`ISO 1 END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：推荐控制在 **`40–45`**，适度协防同时守住房角射手。
* **`ZoneUsage` 联防使用率**：推荐保持在 **`5–10`**，常规人盯人换防为主，衔接段短暂调用联防保护弱点。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 刚性门禁约束**：严禁控卫踩踏，防守漏洞球员严格限时，保障优质射手底线时间。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队执行策略与防守保护说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | Tyrese Haliburton + Reggie Miller 等 | 严禁多后卫拥挤踩踏，主控出场 32-34m，分卫 30-32m，替补双卫合计严格 <= 32m |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | 外防 < 65 球员 | 严控出场时间，常规时段多用人盯人，必要时防守对位换防隐藏 |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | 3PT ≥ 80 核心射手 | 确保首发顶级射手时间吃满 30m+，维持场上持续进攻空间威胁 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **44 条 UI 可见主战术**；末段槽 10 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 27 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 0 | `FIST 15 5OUT SPREAD` | 挡拆外弹三分 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 1 | `'00 PUNCH 15` | 背身单打 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 2 | `'04 PUNCH 14 SPREAD` | 背身单打 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 3 | `'06 PUNCH 15 FIST` | 背身单打 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 4 | `CUT 2 DIVE 4 OUT` | 切入 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 5 | `FIST 15 POP` | 挡拆外弹三分 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 6 | `FIST 14 POP CNR` | 挡拆外弹三分 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 7 | `FIST 5 SHORT 4 CNR` | 挡拆战术选项 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 8 | `FIST 14 HORNS FLAT` | 挡拆外弹三分 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 9 | `FIST 14 STS DOWN` | 挡拆战术选项 | Tyrese Haliburton/Wallace Cross 主力体系联动执行 |
| 10 | `FIST 5OUT 4` | 挡拆战术选项 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 11 | `FIST 15 SLIP` | 挡拆战术 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 12 | `CUT 15 SLIP` | 挡拆战术 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 13 | `FIST 15 GIVE` | 挡拆战术 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 14 | `FIST 14 SIDE STS` | 挡拆外弹三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 15 | `FLOPPY` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 16 | `QUICK 12 HAMMER` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 17 | `QUICK 12 FLARE` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 18 | `QUICK 12 STS` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 19 | `QUICK 3 RIP 5OUT` | 三分 | Tyrese Haliburton/Pascal Siakam 核心持球与空间终结配合 |
| 20 | `GIVE 52 5OUT` | 手递手 | Pascal Siakam 与外线射手群阵地战术 |
| 21 | `GIVE 42 HORNS FIST` | 手递手 | Pascal Siakam 与外线射手群阵地战术 |
| 22 | `GIVE 53 FIST JOKER` | 手递手 | Pascal Siakam 与外线射手群阵地战术 |
| 23 | `CUT 15 HORNS ALLEY` | 切入 | Pascal Siakam 与外线射手群阵地战术 |
| 24 | `FIST 1 POP` | 挡拆外弹三分 | Pascal Siakam 与外线射手群阵地战术 |
| 25 | `QUICK 12 ELEVATOR` | 三分 | Pascal Siakam 与外线射手群阵地战术 |
| 26 | `QUICK 13 FLARE` | 三分 | Pascal Siakam 与外线射手群阵地战术 |
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 17 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
| 30 | `FIST 15` | 挡拆战术选项 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 32 | `FIST 4 OUT SHORT` | 挡拆外弹三分 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 33 | `FIST 15 POP` | 挡拆外弹三分 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 34 | `FIST 15 DOWN SPREAD` | 挡拆战术 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 35 | `FIST 14 POP` | 挡拆外弹中投 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 36 | `CUT 5 OUT` | 切入 | 【全队通用容灾】五外无球后门空切，核心伤停时保底稳定袭筐 |
| 37 | `21 DELAY GIVE` | 手递手 | 【全队通用容灾】弧顶延迟发牌手递手，避免陷入停球盲目单打 |
| 38 | `FLOPPY` | 三分 | 【全队通用容灾】经典双底线掩护射手兜出，高容错制造空位三分 |
| 39 | `FIST 15` | 挡拆战术选项 | 【全队通用容灾】基础高位 1-5 挡拆多选项，全员可用破僵局 |
| 40 | `GIVE 53 FIST` | 手递手 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 41 | `GIVE 51 5OUT` | 手递手 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 42 | `GIVE 35 ELBOW PITCH` | 手递手 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 43 | `HIGH 5OUT` | 高位背身单打 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 44 | `PUNCH 3 HAMMER` | 后卫背身单打 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 47 | `QUICK 13 CURL` | 中投 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 48 | `CUT 2 DIVE 4 OUT` | 切入 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 49 | `CUT 14 ALLEY` | 切入 | Kendrick Nunn 领衔替补阵容衔接段战术 |
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 10 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
| 50 | `ISO 1 FIST END` | 单打 | 哈利伯顿关键球：先假挡拆换防后单打 |
| 51 | `ISO 1 GO END` | 单打 | 哈利伯顿：高速清空单挑强吃 |
| 52 | `5OUT BIG TOP ISO 4` | 单打 | 西亚卡姆：五外点名对方最弱防守人 |
| 53 | `FIST 5 END` | 挡拆战术 | 最后回合经典 1-5 高位挡拆 |
| 54 | `FIST 5 SHORT 4 CNR` | 挡拆战术选项 | 抗末段上线包夹：短顺下 4v3 分底角 |
| 55 | `FIST 15 SLIP` | 挡拆战术 | 抗末段无限换防：假掩护直接滑切绝杀 |
| 56 | `PUNCH 32 FIST END` | 后卫背身单打 | 狄龙/西卡错位背身+转挡拆 |
| 57 | `HIGH 4 PINCH END` | 高位背身单打 | 西卡高位轴心发牌防包夹 |
| 58 | `QUICK LAST SECOND "3"` | 最后时刻绝杀 | 最后几秒直接制造三分绝杀机会 |
| 59 | `QUICK ".2" BASE 3 "3"` | 最后时刻绝杀 | 0.2 秒底线发球接球直接三分绝杀 |
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
1. `FIST 15 POP`（核心快捷战术）
2. `FIST 14 POP CNR`（核心快捷战术）
3. `FIST 5 SHORT 4 CNR`（核心快捷战术）
4. `FIST 14 HORNS FLAT`（核心快捷战术）
5. `FIST 14 STS DOWN`（核心快捷战术）
6. `FIST 5OUT 4`（核心快捷战术）
7. `FIST 15 SLIP`（核心快捷战术）
8. `CUT 15 SLIP`（核心快捷战术）

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；前两槽主用，后两槽辅助。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **Tyrese Haliburton** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（主力轮换战术纪律） |
| **Reggie Miller** | SG | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `85`（主力轮换战术纪律） |
| **Wayman Tisdale** | SF | `1 (Isolation)` | `14 (3 PT)` | `7 (P&R Roll Man)` | `10 (Guard Post)` | `False` | `80`（主力轮换战术纪律） |
| **Pascal Siakam** | PF | `8 (Post Low)` | `14 (3 PT)` | `13 (Handoff Pass)` | `4 (P&R Handler)` | `True` | `88`（主力轮换战术纪律） |
| **Wallace Cross** | C | `7 (P&R Roll Man)` | `8 (Post Low)` | `11 (Cutter)` | `13 (Handoff Pass)` | `False` | `88`（主力轮换战术纪律） |
| **Kendrick Nunn** | PG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（主力轮换战术纪律） |
| **Vern Fleming** | PG | `4 (P&R Handler)` | `1 (Isolation)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（主力轮换战术纪律） |
| **Jack Malone** | SG | `4 (P&R Handler)` | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `True` | `82`（主力轮换战术纪律） |
| **Chuck Person** | SF | `14 (3 PT)` | `11 (Cutter)` | `12 (Handoff Rec)` | `0 (None)` | `False` | `85`（主力轮换战术纪律） |
| **Aaron Nesmith** | SF | `14 (3 PT)` | `11 (Cutter)` | `4 (P&R Handler)` | `0 (None)` | `False` | `85`（主力轮换战术纪律） |

---

## 6. 下游轮换与无形资产联动微调建议

1. **核心出场时间锁定**：
   - 依据 Section 3.3 约束表，确保第一核心 **Tyrese Haliburton** 出场 **34–35 分钟**，第二核心 **Pascal Siakam** 出场 **32–34 分钟**；
   - 替补深层轮换人数锁定为 9–10 人，避免 12 人大均摊稀释球星统治力。
2. **无形资产逆向求解边界**：
   - 核心首发（Tyrese Haliburton, Reggie Miller, Wayman Tisdale, Pascal Siakam, Wallace Cross）无形资产设定在 `82–96` 之间以确保出场时间；
   - 防守漏洞与边缘替补无形资产坚决压制至 `25–40`，迫使系统 AI 自动压缩其出场分钟数至安全阈值。
