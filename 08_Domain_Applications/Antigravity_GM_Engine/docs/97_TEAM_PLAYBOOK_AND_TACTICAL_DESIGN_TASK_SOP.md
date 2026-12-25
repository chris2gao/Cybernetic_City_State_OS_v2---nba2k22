# NBA 2K22 年度球队战术体系与手册设计标准化任务 (SOP)

> **文档标识 (Document ID)**: `SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1`  
> **上游知识底座**: [96_NBA2K22_PLAYBOOK_COMPLETE_UNDERSTANDING_AND_DESIGN_GUIDE.md](96_NBA2K22_PLAYBOOK_COMPLETE_UNDERSTANDING_AND_DESIGN_GUIDE.md) | [native_plays_complete_catalog_v1.json](../web_gm/knowledge/plays/native_plays_complete_catalog_v1.json)  
> **下游联动与权威地位**: **全联盟新赛季第一权威原始信息源（Upstream Source of Truth）**。本任务产出的 30 队战术设计报告直接作为后续所有球队研究任务（模拟侧重、全局设置、球员训练模板、99项倾向与战术重力、轮换无形资产微调）的唯一输入基准；后续任务免除重复从零分析。  
> **单赛季时效与年度动态绑定铁则**: 本任务按赛季运行，产出的战术报告**仅在当前活动赛季（Current Active Season）有效**，保存在该赛季专属目录（`docs/tactical_designs_<SEASON>/`）。所有下游研究任务规范必须严格以**任务开始时所在的当前赛季**动态匹配对应目录，新赛季会自动由本 SOP 生成全新的目录与报告，严禁跨赛季混用或固化为某一单一历史赛季！  
> **适用时机**: 每个赛季触发两次——① **揭幕日（Day 1）**：全联盟 30 队基准战术设计；② **季后赛阶段（Playoffs）**：针对东西部进入季后赛的 **16 支最强球队**，结合全季上场球员实测数据深化季后赛战术并收缩轮换；或某支球队发生核心阵容大变动时单独触发。

---

## 零、任务前置条件（Preflight — 每次任务开始前必须首先执行）

0. **开工前强制 5 行硬对齐卡（Pre-Task Alignment Card — 未输出禁止开工）**：
   每次开启单队/全联盟战术任务时，模型在执行任何写入前**必须先在对话窗口输出**以下 5 行：
   ```text
   TASK_EXECUTION_MODE: SUBAGENT_SWARM | HUMAN_OVERRIDE_SCRIPT
   SNAPSHOT_VERIFIED: <snapshot_id> (<players> 人)
   KB_LOADED: play_pool_v1 + tactics_v1 + system_cards_v1 + native_catalog
   EXPECTED_SUBAGENTS: <批次规划与并发数 <= 5> (若 HUMAN_OVERRIDE_SCRIPT 则写 human_quote)
   BLOCKING_GATES: UNIQUE=30/30 + Jaccard<0.30 + 教练滑块0漂移 + 0x4A1纪律分化 + COACHDATA/GAMEPLAN双结构POE一致 + 90/90指针安全直写 + GENERATION_MODE标签
   ```
   - **唯一默认执行模式（解决与旧记忆单元 14 的冲突，确立条件确定性）**：
     - **默认 = `SUBAGENT_SWARM`**（依据 `Doc 43 §6`：每批最多 `5` 个并发 Subagent，逐队通读本队完整球员属性/80 徽章/现役 99 倾向与 4 份知识库，产出定制报告与 99 项倾向纯差分，报告强制打标 `GENERATION_MODE: SUBAGENT_SWARM`）；
     - **唯一例外 = `HUMAN_OVERRIDE_SCRIPT`**（**仅当人类在当次消息中明确写出“低额度模式 / 只跑脚本 / DETERMINISTIC_SCRIPT”时**才允许触发，且所有产出必须打标 `GENERATION_MODE: DETERMINISTIC_FALLBACK_NOT_FULL_LLM_SCOUTING`，严禁冒充逐队 LLM 深度研判）。

1. **全联盟主教练专属战术手册独占校验与修正**：
   - 在启动任何球队战术设计或内存写入之前，**必须首先运行** [preflight_enforce_exclusive_playbooks.py](../src/preflight_enforce_exclusive_playbooks.py) 检查全部 30 支 NBA 球队主教练的 `PlaybookID`：
     ```powershell
     python 08_Domain_Applications/Antigravity_GM_Engine/src/preflight_enforce_exclusive_playbooks.py
     ```
   - **原因**：原版名单中部分球队主教练（如 `CHA`、`MEM`、`ORL`、`WAS`）默认指向共用的 `Standard Playbook (enum_id=30)`，或错指他队手册（如 `MIN` 错指 `Grizzlies Playbook (6)`）。若不先行绑定本队专属手册（`0–29` 严格 1 对 1 独占），后续写入会互相覆盖。
   - 确认 30/30 球队均绑定本队专属 `PlaybookID` 且 CAS 回读通过后，再进入 Phase 1 与 Phase 2。

2. **全联盟 30 队清单前置与后置完整性门禁 (30-Team Manifest Preflight & Post-Check Gate)**：
   - **执行要求**：在启动年度批量设计任务与完成 Phase 2 发布前，必须强制运行 30 队清单完整性自动化校验脚本：
     ```powershell
     python 08_Domain_Applications/Antigravity_GM_Engine/src/verify_30_teams_tactical_manifest.py --season <SEASON>
     ```
   - **核心约束**：严格验证 `docs/tactical_designs_<SEASON>/` 必须存在完整的 30 支球队报告（例如严禁先导测试队如 `IND` 脱落于根目录或其他零散目录），且 30 份报告命名格式严格合规、内容章节完整。未达到 30/30 齐套严禁宣告任务完成。

---

## 一、核心设计哲学与两阶段分离架构

### 1.1 为什么必须“思考决策”与“格式编译”两阶段分离？
为保证大模型将 **100% 的推理算力投入到篮球战术博弈与阵容优势面发掘**，本任务严格分为两个独立阶段，绝不在一次思考中混杂海量十六进制 CRC 拼接：

* **Phase 1（深度战术决策阶段 — 模型主战场）**：
  - **输入**：球队真实 10 人左右轮换数据（能力、徽章、热区、身高、现有倾向、AI 分配的出场时间段）+ 战术字典索引。
  - **输出**：一份深度、逻辑严密、可直接供人类审阅拍板的 **《[TEAM] 年度攻防战术体系设计报告（Markdown）》**。报告中只写**精确的战术英文原名**，不手写 CRC。
* **Phase 2（确定性编译与写入阶段 — 人类批准后由脚本 0 幻觉执行）**：
  - **触发**：人类审阅并批准 Phase 1 报告后，由本地确定性脚本解析报告中的战术名称表，自动对齐 `native_plays_complete_catalog_v1.json` 查出 `native_crc`、校验 `allowed_positions` 位置掩码与 68 槽容量，生成可执行 JSON 并写入游戏内存。

---

## 二、Phase 1 标准化五步决策流水线

执行模型接到“为 `<TEAM>` 执行年度战术设计任务”时，必须严格按以下 5 步完成思考与报告撰写：

### Step 0（前置研究阶段）：各队实测上场球员数据研究（Active-Rotation Players Data Research Phase — 2026-12-04 新增）
在进入战术手册设计前（尤其是季后赛 16 强任务，以及拥有最新常规赛累计数据的节点），必须先执行**上场球员实测数据研究阶段**：
1. **提取真实上场轮换集合**：从当前最新 `player_monthly_stats` 与 `player_source_details` 快照（如 `2023-2024_M07_PLAYOFFS`）提取本队所有实际登场上场过的球员（`GP > 0` 且 `MPG > 0`），按 `MPG` 与得分贡献降序排列。
2. **评估效率与产出**：分析每位上场球员的真实 `GP`、`MPG`、`PPG`、`RPG`、`APG`、`FG%`、`3P%`，识别出：
   - **真核心与高产火力点**（高 `MPG` + 高 `PPG`/`APG`/`3P%`）；
   - **季后赛紧缩轮换 8–9 人名单**（剔除 `GP=0` / 低效边缘人，防止误把未上场球员写入核心 PlayType）；
   - **真实投射空间验证**：用常规赛实测 `3P%` 验证 `3PT >= 78` 射手是否真正兑现外线火力。
3. **落盘要求**：必须在单队报告中输出 `### 1.0 本季实测上场球员数据表现与轮换效率诊断` 表格（季后赛模式强制），作为 Step 1~5 的直接量化依据。

### Step 1：阵容诊断与建队思路定调（Roster-First）
1. 盘点全队核心轮换（首发 5 人 + 关键替补 3–5 人）的能力结构、射程分布（三分 ≥ 78 的人数）、持球发起点、内线类型（吃饼 / 外弹三分 / 高位轴心 / 真低位）及年龄结构。
2. 明确本队唯一的**主建队路线**（可辅以次级标签）：
   - **体系/团队流**（传切、手递手、高位分享球，如勇士/掘金/热火/国王）
   - **超级持球大核流**（五外/四外一内挡拆驱动，如独行侠/灰熊/老鹰）
   - **双核/多核错位联动流**（多持球锋卫交替点名与连环掩护，如凯尔特人/太阳/快船）
   - **内线低位统治流**（低位吸夹击辐射外围，如 76 人）
   - **防守反击/平民拼抢流**（青年军/无超巨阵容，主打转换、空接与简洁挡拆）
3. 给出匹配的 **教练首选进攻体系 (`PreferredSystem`)** 与 **`Freelance 1–4` 优先级**。
4. **有效三分空间指数与战术分类配比门禁 (Effective Spacing Score Gate)**：
   - 凡主建队路线或体系声明为 `Pace & Space`、`Seven Seconds` 或 `Perimeter Centric` 的球队，战术手册中三分战术（**Cat 12**，注意：`14` 是 PlayType 枚举而非战术大类！）+ 挡拆外弹三分战术（Cat 4）占比合计必须 **>= 35%**；
   - 首发五人必须满足“至少 3 名真实三分能力值 >= 78 且真实命中率 >= 36% 的有效外线射手”；
   - 针对火箭、活塞等传统双塔或严重缺乏外线射手的球队，**严禁盲目配置五外快轰**，改设 `Post Centric` 或 `Triangle` 体系，以空切（Cutter）与高低位策应替代盲目浪投，规避中投陷阱。

### Step 2：第一批战术筛选 —— 核心球员个人战术池（Player-Level Pool）
1. **选人**：从轮换中挑出真正需要专门设计战术的进攻点（通常 **3–6 人**，纯蓝领 3D/护筐中锋不单独占名额，只作为空间/掩护/空接配合点）。
2. **配额与筛选**：为每位入选球员从 [native_plays_complete_catalog_v1.json](../web_gm/knowledge/plays/native_plays_complete_catalog_v1.json) 中筛选 **1 至 5 个**最能释放其个人天赋的战术，且必须同时满足三条硬性防坑铁律：
   - **`in_ui_playbook_pool == true`（UI 可见池铁律）**：只能从 84 队实机可装配战术池中选取，严禁选入 `5OUT BIG TOP`、`FLOPPYS TOP` 等 Freelance 内部隐藏动作（塞入手册会被 UI 直接隐藏）；
   - **`usable_by_era_policy == true`（>=1980 年代空间铁律）**：80 年代以前全部排除，90/00 年代慎选；
   - **`allowed_positions` 位置掩码覆盖**：必须覆盖该球员的场上轮换位置。
3. **写明理由**：每条个人战术必须说明**为什么适合该球员的徽章/热区/打法**。

### Step 3：第二批战术筛选 —— 轮换时段阵容搭配与攻防优势面（Lineup-Synergy Pool）
1. **拆解出场时间段**：依据原版 AI 或拟定的轮换时间表，归纳出球队每场真实出现的 **3–4 套核心 5 人阵容**：
   - **阵容 A（首发主力阵）**
   - **阵容 B（衔阶段：核心之一带替补）**
   - **阵容 C（纯替补轮换阵）**
   - **阵容 D（决胜关键时刻 Closing Lineup）**
2. **进攻优势面与联动战术筛选**：
   - 分析每套 5 人阵容的最大协同优势面（例如：凯尔特人双探花同场突出 `STS`/`HAMMER` 多点三分 + `PUNCH ZIP` 错位背身；A 核+空间 5 号位突出 `5OUT` + `POP CNR`），从战术库中筛选出**第二批阵容联动战术**。
3. **防守体系设计（按阵容时段建模，不做 30×30 对位）**：
   - 针对上述 3–4 套 5 人阵容各自的防挡拆能力、外线挤过/换防弹性、内线护筐与篮板短板，设计本队的**持久化防守体系**：
     - 教练宏观 **防守 POE 1–3**
     - **联防使用率 (`ZoneUsage`)** 与 **协防强度 (`HelpDefense`)**
     - 核心轮换球员的 **个人防守定位与防守倾向调整方向**（谁领防、谁扫荡、谁沉退护筐）。
4. **阵容轮换出场时间上限与防守保护约束（Positional Guardrails & Protection Table）**：
   - 为防止实机仿真引擎发生严重的“多后卫踩踏”或“防守漏洞被过度均摊”，报告中必须显式输出《核心出场时间与防守保护约束表》：
     - **后场控卫/分卫 (PG+SG) 合计分钟上限**：严格限制 `<= 96 分钟`（严禁如尼克斯 139.6 分钟、奇才 111.4 分钟均分时间导致三后卫/四后卫侏儒阵容）；
     - **防守薄弱球员出场时间上限**：外防/横移 < 65 的球员（如加里纳利、安东尼）出场时间严格限制 `<= 18 分钟`；
     - **核心高威慑射手出场时间底线保护**：3PT >= 82 的射手（如戴斯蒙德·贝恩）出场时间设定 `>= 30 分钟` 底线保护；
     - **直接作为下游任务输入**：此表直接作为下游轮换与无形资产反算任务的刚性边界，不得随意突破。

### Step 4：终极决策 —— 战术手册装填（Capacity Decision）
将【第一批个人战术池】与【第二批阵容联动池】合并去重，按以下实机验证容量规则裁剪填入（**所有战术名必须 100% 精确匹配 `native_plays_complete_catalog_v1.json` 且 `in_ui_playbook_pool == true`**）：
* **UI 可见主列表（`Regular 0–29` + `Bench 30–49`，建议总计 `36–42` 条，不超过 42 条可见上限）**：
  - **Regular 常规槽（`0–29`）**：放首发主力与双核联动的核心高胜率战术（如 26–30 条）。
  - **Bench 替补槽（`30–49`）**：专门放**第六人/替补得分手的 1–5 个专属战术** + **衔阶段与纯替补的高容错简洁战术**（如 8–12 条，未使用的空槽保持 `0`）。
  - **核心单点伤停容灾备用套件 (Fallback Contingency Protocol)**：在替补槽的 `Slots 36–39`（共 4 槽）强制保留为全队通用容灾战术（如 `CUT 5 OUT`、`21 DELAY GIVE`、`FLOPPY`），不绑定特定大核姓名，确保主力中锋/组织大核伤停时系统不崩溃为盲目单打。
* **Endgame 末段槽（`50–59`，6–8 槽）**：专门放带 `END` 后缀的末段关键球/绝杀战术（如 `ISO 1 FIST END`、`FIST 5 END`、`PUNCH 32 FIST END`）。注意：**`END` 末段战术在常规手册 UI 列表中默认隐藏不显示，由系统在最后时刻自动调用，不占主列表名额**。
* **Favorite 收藏槽（`60–67`，8 槽）**：写入本队最高频的 8 条核心快捷战术。

### Step 5：参数联动收尾（`PlayType` & 倾向建议）
1. 为全队核心轮换球员给出精确的 **`PlayType 1–4`** 配置方案（1/2 槽主用）。**重要实机校准：在 NBA 2K22 中，`14` 才是真正的“三分/外线投篮 (3 PT)”，切勿误填 `15`（`15` 在游戏 UI 中显示为空/无效）！**
2. 给出教练 `RunPlayTendency`（执行战术频率）与核心球员 `Play Discipline`（战术纪律）建议。**注意：`RunPlayTendency` 建议控制在 `65–80` 之间，严禁设为 `90+` 导致战术僵化停滞，亦不可设为 `<=55` 沦为无头单打**。
3. 给出下游对轮换出场时间/无形资产（Intangibles）逆向求解的微调指引。

---

## 三、Phase 1 标准交付报告模板

每次单队任务的输出报告必须严格包含以下 6 个标准章节，其中第 4、5 节使用标准 Markdown 表格，以便 Phase 2 编译脚本直接解析：

1. `## 1. 球队风格诊断与建队思路`（含主建队路线、进攻体系、Freelance 1–4、整体进攻 POE 1–3、有效三分空间指数评估）
2. `## 2. 第一批筛选：核心球员个人战术池`（每人 1–5 个战术 + 选中理由）
3. `## 3. 第二批筛选：轮换阵容时段与攻防优势面`（3–4 套 5 人阵容的进攻联动战术 + 阵容级防守体系 & 教练防守 POE 1–3 / Zone / HelpDef + **《核心出场时间与阵容防守保护约束表》**）
4. `## 4. 68 槽战术手册终极装填清单`（分 Regular 0–29、Bench 30–49 含 Slots 36–39 通用容灾套件、Endgame 50–59、Favorite 60–67 四张表，列明：`槽位 | 战术精确英文名 | 所属12大类 | 主要触发球员/目的`）
5. `## 5. 球员 PlayType 1–4 与纪律性联动配置表`（列明：`球员 | 位置 | PlayType 1 | PlayType 2 | PlayType 3 | PlayType 4 | Initiator | 战术纪律建议`）
6. `## 6. 下游轮换/无形资产联动微调建议`（强制输出：针对后场控卫踩踏与防守漏洞球员的无形资产 Intangibles 逆向调整目标出场时间表）

---

## 四、Phase 2 标准化编译与顺序 REA Native 注入规范

1. **全联盟确定性编译**：
   运行 [compile_all_30_tactics_phase2.py](../src/compile_all_30_tactics_phase2.py)，校验 30 队报告无重名、无非法战术、无 `PlayType 15` 脏数据，并生成 `manifest.json` 与 30 份 `<TEAM>_spec.json`。
2. **单队顺序注入与 CAS 校验**：
   严格按球队顺序逐一执行（先完成前一步 Preflight）：
   - 运行 `python 08_Domain_Applications/Antigravity_GM_Engine/src/execute_team_phase2_non_frida.py --team <TEAM>`（完成 68 槽 Playbook CRC、教练设置/POE/独占 `PlaybookID`、球员 `Initiator` 写入与 CAS 回读，并生成 `<TEAM>_frida_payload.json`）；
   - 调用 REA MCP `rea:instrument_with_frida` 对 `<TEAM>_frida_payload.json` 内全部球员执行游戏原生 `PLAYER_SET_PLAY_TYPES_1_TO_4`（RVA `0xf1e370` / `0xf1e390` / `0xf1e3b0` / `0xf1e3d0`）注入并完成 `PLAYER+0x168` CAS 回读校验。
3. **实机内存全量读回比对门禁 (Read-Back Verification Gate)**：
   - 内存写入完成后，必须运行 `verify_injected_memory_state.py`，从游戏实时进程内存中重新读回：
     - `ActiveSystem`、`RunPlayTendency`、`HelpDefense`、`BenchUtilization`
     - `POEOffense 1–3`、`POEDefense 1–3`、`FreelanceType 1–4`
   - 严格比对读回值与设计报告的差异率。**若发现任何一项保持为 0 或未生效（如魔术队停留为 0 的情况），立即阻断并触发重新写入，严禁假成功空跑！**
4. **独立审核与证据驱动冻结测试闭环（Stage 04 / 07 Workflow Gate）**：
   - Phase 1 报告生成后与 Phase 2 写入完成后，严禁仅靠字符串出现判定 PASS，必须运行对应审核测试任务 [`TASK-AUDIT-ANNUAL-TEAM-TACTICAL-V1`](audit_tasks/TASK-AUDIT-ANNUAL-TEAM-TACTICAL-V1.yml)（详见 [99_WORKFLOW_AUDIT_AND_TEST_GATES_STANDARD.md](99_WORKFLOW_AUDIT_AND_TEST_GATES_STANDARD.md)）：
     ```powershell
     python 08_Domain_Applications/Antigravity_GM_Engine/scripts/audit_workflow_deliverables.py --task tactical --season <SEASON> --live
     ```
   - 核验最新赛季快照绑定（禁止过期快照）、首发 5 人岗位互异性（严禁 SF 与 C 同人重复）、真实三分空间比重重算（严禁 `<35%` 假写 PASS）、跨章节球员在队一致性及 68 槽/REA/RAM 一致性。只有审核裁决返回 `PASS` 或 `PASS_WITH_NON_BLOCKING_NOTES`，方可宣告任务完成；返回 `FIX_REQUIRED` 或 `REJECT` 必须触发 `invalidate_upstream` 退回重修。
5. **蜂群批处理建议**：
   Phase 1 可使用 Swarm（每批 5 队、冷启动读取 `scratch/swarm_inputs/<TEAM>_m02_dec.json` 与 `ui_usable_plays_by_cat.json`）；Phase 2 统一由单个具备写/MCP 权限的 Subagent 按顺序逐队执行。

---

### 7.6 2026-12-13 体系差异化、徽章加权核心排序与模拟侧重强制同步规范
1. **徽章与实时属性加权核心排序**：`build_season3_tactical_designs.py` 必须读取 `raw_struct` 80 项技能徽章、`0x420..0x441` 实时属性及 `overall_rating`（且仅在 `GP >= 3` 时叠加统计加分），严禁因交易后场次为 0 或旧权重公式导致替补压过真核（如 `Blair Rasmussen > Jokic`、`Spud Webb > Trae Young`）。
2. **差异化体系选择与 `ActiveSystem` 写入**：`determine_team_system()` 必须依据 `C1/C2` 徽章画像与首发射手数量动态区分 **`Triangle (5)`**（如公牛乔丹）、**`Post Centric (4)`**（如掘金约基奇/火箭奥拉朱旺）、**`Seven Seconds (6)`**、**`Perimeter Centric (3)`**、**`Defense (7)`** 与 **`Pace & Space (2)`**，并在 68 槽手册首部注入对应体系签名战术；`compile_season3_tactics_phase2.py` 必须解析报告体系并同步写入 `COACHDATA.ActiveSystem` 与 `PreferredSystem`。
3. **策应大核 `Initiator` 解锁与模拟侧重联动**：Section 5 必须为高传控内线（`ball >= 72` 或 `pass >= 78` 或 `PostPlaymaker/Dimer >= 3`）开启 `Initiator = True`；下游 `apply_season3_sim_focus.py` 必须同步支持 `Triangle (POE_Offense=2)` 并将 `Option 1~3` 与 `POE` 写入实机 `GAMEPLAN` 与 `COACHDATA`。

---

### 7.7 2025-12-15 得分选择 REA Native 闭环、季后赛对手博弈调整规范与高胜率量化研究计划

1. **模拟侧重得分选择（Scoring Options 1~3）REA Native 强制闭环**：
   - `apply_season3_sim_focus.py` 必须使用 **`uint16(p_addr + 0xF4)`** 解析球员 ID（禁用 `0x2F8` 防止历史/新秀球员在 `player.by_id` 返回 `NULL`）；
   - 写入 `GAMEPLAN + 0x178..0x183` 后，**严禁在 Frida 临时线程直接批量调用 `coach.apply_gameplan (0x146eaa0)`**（2026-12-18 实测会导致打开「教练设置 → 执行比赛计划 → 上场时间」页崩溃）；改为从各队实机名册数组（`team_addr + 0x00..0xC8`）精确解析 `uint16(PLAYER_STRUCT + 0xF4)`，**仅直写 `COACHDATA + 0x120 / 0x128 / 0x130`**（每队 24 字节，零触碰其他字段），回读校验 90/90 个 `PLAYER_STRUCT*` 指针全部非空匹配。
2. **季后赛 16 强对手针对性博弈调整规范（Playoffs Opponent-Specific Game-Theoretic Tuning）**：
   - **触发范围**：仅在 **季后赛阶段** 触发，且 **仅针对东西部 16 支季后赛球队各自确定的季后赛对手** 执行（常规赛不开启，避免过度消耗或无目标空配）；
   - **调整维度**：
     1. 启用 **18 维个人防守对位设置**（`gameplan.ensure_opponent` `0x1244230` / `defense_type_rva`），针对对手头号持球核、射手群与内线中轴定制挡拆挤过/绕过/换防/夹击、无球贴防、低位包夹与弱侧协防轮转；
     2. 按需收紧 `BenchDepth`（季后赛 `8–9` 人核心轮换）与 `BenchUtilization`，平衡主力出场时间与胜率。
3. **季后赛高胜率球队量化研究计划（Playoffs Top-Winning-Team Quantitative Research Plan）**：
   - **研究目标**：在季后赛节点抽取常规赛胜率最高、打法兑现最合理的代表性球队（例如黄蜂 `CHA` 围绕 `LaMelo Ball` 的合理三分/突破/队友协同表现）；
   - **量化对照维度**：横向对比高胜率球队的 `COACHDATA` 宏观设置、68 槽战术配比、核心与角色球员倾向（`Shot / Touches / Dish / PlayDiscipline`）及 `player_monthly_stats` 实测高阶效率；
   - **产出目标**：提炼可复用的 **高胜率博弈微机制**（教练可选博弈小机制库），反哺后续赛季的全联盟教练决策配置。
4. **教练设置与伤病负荷边界**：
   - 常规赛 `BenchDepth` / `BenchUtilization` 保持默认（与 `Doc 84` 伤病设定及 `Doc 86` 负荷管理协同，兼顾战绩与伤病控制）；
   - `SimPace..SimDefReb`（只读）、`TEAM_SET_CHEMISTRY`（未闭合）及日常团队训练日程 `training.set_team_on_date` 暂不设置。

---

### 7.8 2025-12-18 Season 5 量化研究固化三大教练博弈参数律

基于 `2025-2026_M08_OFFSEASON` 全季 82 场实测统计（Top 6 AI 平均胜率 `.671`, `35.2 APG`, `37.2% 3P%` vs Bottom 6 AI `.305`, `30.5 APG`, `33.4% 3P%`；以及 `ORL 17-65 / MIA 21-61` 回退 `Balanced + Run=50` 负例与 `CHA` 前板丢转换负例），在编译器与模拟侧重引擎中永久固化以下三条规则：
1. **轮换与战术呼叫甜蜜点（`compile_season3_tactics_phase2.py`）**：
   - `RunPlayTendency` 强制收敛于 **`[70, 76]`**（禁止 `<=55` 退化为无头单打，亦禁止 `>=85` 导致战术僵化）；
   - 显式写入 `BenchDepth`（常规赛 **`9`** / 季后赛 **`8`**）与 `BenchUtilization`（常规赛 **`60`** / 季后赛 **`52`**），杜绝 `90–95` 高替补使用率稀释核心出场时间（参照 `NYK 67-15` 标杆）。
2. **防转换优先于拼抢前板（`apply_season3_sim_focus.py`）**：
   - `POEOffense3` 默认锁定 **`12 (Limit Transition 极速退防)`**，将失分压制在 `101–105` 区间（规避 `CHA` 使用 `10` 拼前板导致失分飙升至 `111.7`）。
3. **防教练设置回退告警（`audit_workflow_deliverables.py`）**：
   - `--live` 实机审核检测 `RunPlayTendency <= 55` 时立即触发告警，防止出现类似 `ORL`/`MIA` 的隐性重置。

---

### 7.9 2026-12-24 Season 6 (`2026-2027_M08_OFFSEASON`) 量化研究复验固化

基于 `2026-2027_M08_OFFSEASON` 全季 82 场实测统计，独立复现 Season 5 全部三大规律：
1. **Top 6 vs Bottom 6 对照**：Top 6（`NYK 61-21`, `MIN 59-23`, `NOP 57-25`, `PHI 55-27`, `CHI 52-30`, `UTA 51-31`）平均胜率 **`.681`**、`PPG 111.5 / OPP 104.0 (+7.5)`、`FG% 48.0%`、`3P% 35.3%`、**`APG 34.1`**，且 `Run` 全部落在 `[72, 76]`、`BenchDepth = 9`、`POEOffense3 = 12 (Limit Transition)`；Bottom 6 平均胜率 **`.293`**、`PPG 99.9 / OPP 109.8 (-9.9)`、`FG% 44.0%`、`3P% 34.5%`、**`APG 29.8`**（差 `-4.3` 助攻）。
2. **教练回退再次精准命中垫底两队**：倒数第 1 **`CHA (12-70)`** 与倒数第 2 **`LAC (24-58)`** 均出现隐性回退（`ActiveSystem=0 (Balanced)`, **`RunPlayTendency=50`**, `BenchDepth=10`）；倒数第 4 **`PHX (24-58)`** 为 `BenchUtilization=95` 过度稀释核心时间。
3. **倾向规则补齐**：证实此前 **`0x4A1 (idx 73)` `PLAY_DISCIPLINE_TENDENCY`** 未受控（注：2026-12-25 经 `R04B_TENDENCY_PLAYSTYLE_RESEARCH_V1.json` 与 `src/config.py` 勘误，旧文档误写为 `0x497`；`0x497` 实为 `ATTACK_STRONG_ON_DRIVE`），现已在 `Doc 85` 与 `apply_season3_tendencies_and_training.py` 固化 **`C1/C2` 双 `Shot(0x458)/Touches(0x499) >= 80+`** 与 **`0x4A1 Play Discipline` 双向分化（核心/创造者 `<=20`，战术依赖球员 `82~88`）**。

---

### 7.10 2026-12-24 强制知识库驱动与反同质化硬门禁（严禁抄模板与偷懒沿用旧底板）

1. **禁止继承往季底板、禁止抄示例模板、禁止队名硬编码**：
   - 年度单队战术任务必须由 [archetype_playbook_engine.py](../src/archetype_playbook_engine.py) 直接读取仓库真实知识库：
     - `web_gm/knowledge/plays/play_pool_v1.json`（10 大 `fit_profiles` / 1,392 条已分类战术）
     - `web_gm/knowledge/plays/native_plays_complete_catalog_v1.json`（1,300 条 UI 可见战术 + 5 位 `allowed_positions` 位置掩码）
     - `web_gm/knowledge/tactics_v1.json`（12 张结构化战术卡与反制条件）
     - `web_gm/knowledge/bpti/system_cards_v1.json`（6 张 BPTI 赢球机制卡）
2. **连续 10 维需求向量 + 全维度教练滑块连续派生**：
   - 按各队当季 10 人轮换的真实属性、80 项徽章与位置计算连续 10 维配额（合计 28 条 Regular 槽），并同步连续派生 `ActiveSystem`、`POE_Offense (1..6)`、`Freelance 1–4`、`Tempo`、`RunPlayTendency ∈ [70, 76]`、`BenchDepth / BenchUtilization`、`ZoneUsage`、`HelpDefense`。
3. **反同质化硬验收门禁（不达标即判定任务失败）**：
   - **`UNIQUE Regular-28 手册数 == 30 / 30`**（`0` 对完全相同球队组合）；
   - **平均两两 Jaccard 相似度 `< 0.30`**（2026-12-24 Season 7 实测从旧模板版 `0.505` / `7/30` 独特手册降至 **`0.057` / `30/30` 独特手册**）。

---

### 7.11 2026-12-25 全局 6 子系统原生 Schema 回读总检机制（由“单点 UI 不一致”沉淀为刚性规范）

1. **为什么必须检查“UI 实际读取的另一份结构/完整位域”**：
   - 仅检查脚本自身回执（如只查 `GAMEPLAN + 376`）会导致“双份结构不同步 / bitfield 只写一半 / 旧脚本偏移误标”类静默故障：
     - **实例 1**：`apply_season3_sim_focus.py` 曾只写 `COACHDATA + 316` 低 15 位（防守 POE），漏写高 15 位（`bits 15..29` 进攻 POE），导致全联盟 30 队游戏 UI 仍停留在旧的强攻篮下/中等节奏；
     - **实例 2**：手写倾向索引表把 `0x458 SHOT` / `0x4A1 PLAY_DISCIPLINE` / `0x4B6 ON_BALL_STEAL` / `0x4B7 CONTEST_SHOT` 错标错写；
     - **实例 3**：`inject_season3_tactics_phase2.py` 默认读取旧的 `20261128_season3_30_teams_tactical_phase2`，**每次执行必须显式传入 `--spec-dir <当前赛季导出目录>`**；
     - **实例 4**：`export` 映射 `team_id` 时**严禁使用 `TEAMS_CONFIG[abbr][0]`（那是 `PlaybookID`）**，必须直接查询 SQLite `SELECT team_id, abbreviation FROM teams`。
2. **每次全联盟实机写入后，必须强制执行 6 子系统全量回读总检（要求 `TOTAL SUBSYSTEM FAILURES: 0`）**：
   - **S1 `PlaybookID` 独占与 `PLAYBOOKDATA` 68 槽**：对照 `config/coach_tactics_profile.json` 核验 30/30 唯一且 `PB_CAS: 68/68`；
   - **S2 教练 6 大滑块**：逐字节回读 `COACHDATA` 的 `BenchDepth(222)` / `RunPlayTendency(224)` / `ZoneUsage(226)` / `BenchUtilization(312)` / `Tempo(328>>9)` / `HelpDefense(328>>17)` 与报告 §1.2 零漂移；
   - **S3 `ActiveSystem` 与 `Freelance 1–4`**：对照 `coach_tactics_profile.json` 位域核验与当季 `Phase 2 spec` 一致；
   - **S4 `POE` 6/6 双结构逐位一致**：核验 `COACHDATA + 316` 全部 30 位（`bits 0..14` 防守 + `bits 15..29` 进攻）== `GAMEPLAN + 382..387` == 导出回执；
   - **S5 进攻三核 `Scoring Option 1..3`**：核验 `GAMEPLAN + 376..381` ID == `COACHDATA + 0x120..0x137` `PLAYER_STRUCT*` 指针指向的球员 ID == 报告 **`C1/C2/C3`**；
   - **S6 球员 99 项倾向原生偏移核验**：所有写入脚本**必须直接以 `R04B_TENDENCY_PLAYSTYLE_RESEARCH_V1.json` 与 `src/config.py` 为唯一偏移真值**（严禁手写映射字典），强制回读 `SHOT(0x458)` / `TOUCHES(0x499)` / `PLAY_DISCIPLINE(0x4A1)` / `ROLL_VS_POP(0x49B)` / `FOUL(0x4B9)<=50` / `HARD_FOUL(0x4BA)<=35`，不得误钳制 `ON_BALL_STEAL(0x4B6)` 与 `CONTEST_SHOT(0x4B7)`。
3. **开工必先运行的 L3 审计命令**：
   ```powershell
   python 08_Domain_Applications/Antigravity_GM_Engine/scripts/audit_workflow_deliverables.py --task tactical --season <SEASON> --live
   python 08_Domain_Applications/Antigravity_GM_Engine/scripts/audit_workflow_deliverables.py --task sim_focus --season <SEASON> --live
   ```
   任一项出现 `blocker` / `reject` 严禁宣告完成或提示保存存档。
