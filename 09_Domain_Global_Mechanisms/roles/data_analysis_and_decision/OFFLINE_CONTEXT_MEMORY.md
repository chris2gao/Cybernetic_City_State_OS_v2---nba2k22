# 数据分析与决策角色：离线上下文记忆总账 (Offline Context Memory)

> **文档标识**: `MEMORY-ROLE-DATA-ANALYSIS-DECISION-V1`  
> **机制归属**: City-State OS 离线任务连续性机制 (`01_os/03_mechanisms/context_management/prms/TASK_CONTINUITY.md`)  
> **更新时间**: 2026-12-15  
> **核心作用**: 跨会话、跨窗口持久化保留本角色在历次重大任务中沉淀的高价值经验、事故教训、业务裁决与事实资产，确保新窗口无需依赖滚动聊天记录即可瞬间恢复“老兵”记忆。

---

## 记忆单元 1：核心焦点球员核验（步行者 哈利伯顿事件）与洁净基线原则

- **历史背景与事故触发**：
  在早期尝试生成全联盟大汇总单一文件时，由于单文件数据量过于庞大，不仅导致模型多次输出超时与上下文挤压，而且在局部写入中意外污染了步行者核心焦点球员（泰雷斯·哈利伯顿 Tyrese Haliburton）的关键数值与属性，险些破坏整个 MyLEAGUE 的比赛模拟稳定性。
- **人类的关键警示与洞察**：
  > “核心焦点球员核验（步行者 哈利伯顿），这个如果没发现，那么我们的数据混乱直接就让游戏错误运行了。这个核心焦点球员核验，让我不用把所有数据看一遍就知道了问题所在，现在你给改了，我如果没有运气碰到新的数值错误，就无法发现可能存在的类似问题了。另外你重新生成的这个 json 文件是很大的，这就是我之前为什么要做每个球队的单独研究，就是生成的 json 很小，我让执行模型每次执行一个，不会出错。”
- **永久固化的业务准则**：
  1. **坚决废弃全联盟大汇总单一巨型文件**：绝不再次尝试输出千人级别大 JSON，坚决回归“一队一文件”的模块化架构；
  2. **锁定洁净原始存档基线**：游戏存档必须使用刚完成真实交易后、数值完全未受污染的纯净版本（如 `mc_haliburton_pristine` / `restart_validation_20261016` 镜像），所有后续更新必须基于干净基准做纯差分叠加；
  3. **焦点球星作为全联盟抽验哨兵**：每次全联盟任务发布前，必须以哈利伯顿、恩比德、约基奇、库里等关键大核为基准哨兵，抽检关键字段（Touch Proposals, Scoring Options, Key Tendencies），哨兵通过方可放行。

---

## 记忆单元 2：150 重点球员与 30 队最新战术提案的冲突优先级裁决

- **业务冲突问题**：
  在 30 队战术全维重平衡推进过程中，早期 150 重点球员任务中定义了对应球队 5 名先发的核心数值，与后期深度单队战术研究所制定的针对性参数存在部分重叠与微小冲突。
- **人类裁决准则**：
  > “结合我们之前做的 150 人的任务里面对应球队的 5 人的数值设置，如果有同样的设置冲突，以每支球队最新的研究文档的数值为准。”
- **技术落地与执行策略**：
  在所有单队规格构建器与审计脚本中，强制执行 `STRICT_LATEST_RESEARCH_DOC_PRIORITY`：
  - 优先级 1（最高）：各队最新战术提案文档（Doc 50 ~ Doc 79）；
  - 优先级 2：150 人任务中该队对应球员且与最新研究不冲突的细分属性；
  - 优先级 3：干净原始存档数据库中的真实基准。

---

## 记忆单元 3：30 队教练设置“模拟侧重”底层 12 字节逆向与标准化装配

- **遗漏点与发现**：
  人类指出教练设置界面中存在专门的“模拟侧重 (Simulated Focus)”页面（终结顺位与 6 大攻防 POE 重点），在早期方案中被遗漏。
- **底层逆向突破与假数据清理**：
  - **历史误区**：早期 REA 发现中，前三项 `0x178 + i*2` 被误当成无关哨兵值并填充了假数据 `65535`，属于占位污染；
  - **实证确立**：主教练 `GAMEPLAN` 结构体（`stride 880`）的 `0x178` ~ `0x183` 构成连续 12 字节专属数据块：
    - `0x178` / `0x17A` / `0x17C`：前三大终结选择（Scoring Option 1~3，各占 2 字节 `uint16`，必须绑定真实球员 UID）；
    - `0x17E` ~ `0x183`：六大攻防 POE 侧重滑块（各占 1 字节 `uint8`，纯数字枚举 1..21）。
- **固化成果**：
  - 形成底层规范：[`research/rea_native_control/SIMULATED_GAMEPLAN_FOCUS_NATIVE_SPEC.md`](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/research/rea_native_control/SIMULATED_GAMEPLAN_FOCUS_NATIVE_SPEC.md)；
  - 建立任务包 83，按顺序逐队生成 30 份单队修改文件，放置于 `C:\nba2k22\exports\20261123_simulated_gameplan_focus_execution\`。

---

## 记忆单元 4：全维度接口协议三大铁律（Doc 43 第 5 节）入宪

- **人类指示三原则**：
  1. 使用 REA 工具进行更新，不使用直接裸内存写入，纯差分零占位；
  2. 开发模型每次在 `exports/` 下生成专属日期目录（`YYYYMMDD_<task_name>_execution`），涉及球队/球员按单队单文件生成（无修改不建文件），全局设置生成单独全局文件；
  3. 执行模型按顺序单文件批量执行，遇到未明确设置立即阻断上报，全量完成后执行闭环核验。
- **宪法地位**：
  已正式合并入 [43_FULL_DIMENSIONAL_NATIVE_MOD_PROTOCOL_V2.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/43_FULL_DIMENSIONAL_NATIVE_MOD_PROTOCOL_V2.md) 第 5 节，作为所有开发派单与执行验收的最高约束。

---

## 记忆单元 5：游戏世界规则的五大运行边界

1. **休赛期“现代历史线 + 纪元历史线”双轨交易与强制签约**：
   - **现代历史线（Modern Historical Timeline）**：针对 2021-22 赛季初始名单球员（排除 1984+ 选秀新秀），在每个休赛期一次性提前完成下一完整赛季结束前的全部真实交易与签约归属，**至 2027 年休赛期结束**；
   - **纪元历史线（Era Historical Timeline）**：仅针对从 1984 届选秀（后续 85~2021 届）进入 NBA 的球员，第一年为 1984-85 赛季，每个休赛期完成对应下一完整纪元赛季结束前的交易与归属；
   - **执行分流与签约突破**：在约球员走 REA `TRADE_EXECUTE_AGREED_PACKAGE`（不改合同）；自由球员走 REA `sign.process` (`0x12BDE70`, `Status=6 ACCEPTED -> 8 SIGNED`) 直接强制签约，合同金额对标游戏内同能力/同年龄/同位置球员，年限按真实历史；超编名额由新赛季游戏 AI 自动裁剪；
   - 进入新赛季后，全联盟阵容彻底锁定，仅允许游戏 AI 自主签约自由球员。
2. **赛季首日（Day 1）触发 30 队战术研究**：
   - 每年赛季第 1 天触发 30 队进攻、防守、赢球逻辑与模拟侧重调优任务，分 15 次任务（每次 2 队）完成。
3. **1984~2021 官方历史选秀名单真实化完善**：
   - 从第 2 赛季（1985 届）起，休赛期加载官方年份名单，补齐缺失历史球员并真实化标定属性徽章。
4. **终极联盟世界线全局参数校准 (Task 84)**：
   - 永久性退役大伤频率压制为 5；模拟伤病严重度降至 40，模拟伤病频率 55；休赛期成长率 48；士气难度 35，士气影响 40；比赛时长与模拟时长均为 12 分钟，严格关闭数据归一化。
5. **30 队自动化与交易设置脱耦**：
   - 30 队自动化不强制覆盖，由游戏自然管理；交易由人类在游戏内关闭，执行包内绝不包含任何交易干扰项。

---

## 记忆单元 6：关键目录映射与外部交付镜像规范

- **仓库代码空间**: `08_Domain_Applications/Antigravity_GM_Engine/`
- **领域机制空间**: `09_Domain_Global_Mechanisms/`
- **实机 REA 交付执行镜像区**: `C:\nba2k22\exports\`（执行模型工作目录）
- **当前归档任务清单**:
  - `Task 80`: 30 队独立审核任务包
  - `Task 81`: 30 队全维战术就绪任务包
  - `Task 82`: 30 队洁净差分单队拆分执行包 (`C:\nba2k22\exports\single_team_execution\`)
  - `Task 83`: 30 队教练模拟侧重执行包 (`C:\nba2k22\exports\20261123_simulated_gameplan_focus_execution\`)
  - `Task 84`: 世界线全局设置执行包 (`C:\nba2k22\exports\20261123_worldline_settings_execution\`)
  - `Task 87`: 30 队球员训练与倾向全维度执行包 (`C:\nba2k22\exports\20261124_training_tendency_execution\`)
  - `Task 88`: Season 2 (2022-2023) 30 队战术手册与体系设计执行包 (`docs/tactical_designs_2022_2023/` & `C:\nba2k22\exports\20261126_all30_tactical_design_phase2\`)
  - `Task 89`: 6 大出场时间异常球队无形资产重标定与实机热写入 (`database/tactics/calibrated_rotations_2022_2023/`)
  - `Task 90`: Season 3 (2023-2024) 全联盟 30 队战术设计、Phase 2 实机热注入 (`C:\nba2k22\exports\20261128_season3_30_teams_tactical_phase2\`) 及配套模拟侧重 (`20261128_season3_sim_focus_execution\`)、无形资产 (`20261128_season3_intangibles_execution\`)、99 项倾向与训练 (`20261128_season3_tendencies_training_execution\`) 全量闭环交付物

---

## 记忆单元 7：球员全量 99 项倾向校准与战术重力放大法则 (Doc 85)

- **人类六大指导准则**：
  1. **区域投篮意愿与热区结果解耦（方案 B）**：14 项细分热区倾向反映的是场上位置的投篮意愿与战术决策，而热区图表是行为的统计结果，故倾向不与历史热区机械绑定，采用平滑均衡配置；
  2. **运球动作门槛与年轻成长豁免机制**：防守中锋与老将蓝领（控球 < 60）除 No Move 设为 90~95 外，花式运球强锁 0~5 以防严重失误；但对具备控球潜力的成长发育期年轻球员实施成长豁免，保留其运球倾向以刺激其在终极联盟中的属性成长；
  3. **单打评级阶梯与年龄成长红利法则**：倾向直接影响成长！年轻核心（≤24岁）赋予高单打倾向红利以兑现潜力；巅峰期老将严格遵循超巨、战术二单、角色球员三级阶梯；
  4. **挡拆下顺与外弹的动态平滑标定**：`Roll vs Pop (0x49B)` 反向极性（0顺下，100外弹），严禁设置极端极性值（0或100），依据攻筐与投射能力在 15~85 动态标定；
  5. **防守核心犯规天花板安全锁**：常规犯规 `Foul (0x4B9)` 全联盟硬顶天花板 45~50，杜绝日历模拟中主力内线 20 分钟 6 犯离场的系统性失真；恶犯 `Hard Foul` 基础 0~15，恶汉上限 35；
  6. **战术重力放大器与战术执行几率法则**：`Shot Tendency (0x458)` 远超单纯终结，它是全队每回合是否呼叫该球员战术的发生几率调度器！通过放大战术核心（如约基奇、奥尼尔）的 Shot Tendency，迫使防守陷入包夹与轮转博弈，从而撕裂防线创造空位。
- **固化权威标准**：
  - [85_PLAYER_TENDENCIES_FULL_DIMENSIONAL_CALIBRATION_STANDARD.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/85_PLAYER_TENDENCIES_FULL_DIMENSIONAL_CALIBRATION_STANDARD.md)
- **哨兵球员校准基线**：哈利伯顿（纯控卫Touches高+Shot适中）、克莱（纯射手Touches适中+Shot高）、约基奇（Roll vs Pop 50均衡）、戈贝尔（运球受锁防失误+犯规≤48）。

---

## 记忆单元 8：球员训练模板选择与负荷管理防伤法则 (Doc 86)

- **核心原则与机制依据**：
  1. **纯模板化决策，不碰 38 项子数值**：底层偏移 `0x318` 位域打包存储 `position` (0..4) 与 `player_type` (0..8 九大技术模板)。游戏引擎内部会自动联动 38 项训练点数预设。坚决不微调子项，仅锁定模板，极大降低决策复杂度并杜绝越界错误；
  2. **年轻正常、老年轻微的保守防伤强度**：训练强度与累积疲劳直接挂钩，高疲劳是日历模拟发生严重大伤的主因。由于 GM 每个赛季仅设置 1~3 次，实施保守负荷管理：
     - 年轻发育期球员（≤24/25岁）：`intensity = 3 (Medium / 正常)`，兼顾点数积累与身体安全；
     - 巅峰定型老将（≥26/28岁）：`intensity = 2 (Low / 轻微)`，杜绝过度疲劳，消除大伤隐患；
     - 易伤/康复期球员：`intensity = 1 (Very Low / 极低)`，`injury_recovery = 1`；
  3. **独立覆盖开关**：单调强度的球员强制设置 `is_intensity_overriden = 1`；
  4. **团队级背靠背休息**：激活 `rest_before_b2b = 1` 与 `rest_after_b2b = 1` 建立全队防伤保护网。
- **固化权威标准**：
  - [86_PLAYER_TRAINING_TEMPLATES_AND_LOAD_MANAGEMENT_STANDARD.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/86_PLAYER_TRAINING_TEMPLATES_AND_LOAD_MANAGEMENT_STANDARD.md)
- **球队研究常态化要求**：
  - 训练模板与全量 99 项倾向正式并入“球队/球员研究标准任务”，每次研究必须给出该队核心轮换球员（先发5人+主要轮换3~5人）的最佳训练模板与倾向差分。

---

## 记忆单元 9：多球队/多球员批量研判的“上下文分叉克隆（Swarm Fork）”模式与人类前置询问准则 (Doc 43 第6节)

- **业务背景与技术痛点**：
  在面对多支球队（如全联盟 30 队）或大量球员（如 300+ 核心轮换）的全局战术重塑时，单模型聊天窗口面临两大瓶颈：
  1. 单次输出 Token 截断，无法一次性吐出数十个队的深度内容；
  2. 长上下文注意力衰减（Attention Drift），导致靠后的球队出现敷衍或逻辑降级；
  3. 死板的代码脚本无法胜任篮球战术与数值的高级定性研判。
- **上下文分叉克隆（Swarm Fork）模式核心机制**：
  1. **零冷启动加载（Zero Context Reloading）**：
     通过系统原生 `swarm(action="add", fork="coordinator", ...)` 从主协调员历史会话直接分叉。克隆出的 Worker 100% 继承全部 8 大前置记忆、Doc 85/86 规范与当前讨论共识，完全免除 15 次重复读盘开销，最大化命中底层的提示词缓存（Prompt Caching）；
  2. **任务切片与专业研判（Task Sharding & Model Judgment）**：
     每个克隆 Worker 仅分片负责 2~4 支球队（约 20~40 位球员），专注对照各队战术报告（Doc 50~79）进行高质量定性博弈研判；
  3. **严格纯差分零占位输出**：
     直接生成单队独立 JSON 并落盘至 `C:\nba2k22\exports\YYYYMMDD_<task>_execution\`，绝无 `65535` 虚拟值、无默认覆盖字段，完全符合 Doc 43 V2 规范；
  4. **主协调员统一闭环验收**：
     Worker 完成后在看板提交交付回执，主协调员运行自动化断言核验（0 占位、0 语法错误）并抽查四大哨兵球员（约基奇、哈利伯顿、克莱、戈贝尔）；
  5. **每次最多并发运行 5 个带上下文 Subagent 铁律（Concurrency Limit <= 5）**：
     为防止系统资源争抢、API 并发拥堵及长上下文碎片化，**系统每次最多只能同时运行 5 个带上下文的 Subagent (Worker)**。当任务切片总数超过 5 个时（例如 11 个 Worker），必须严格划分为多批次调度（例如 Batch 1: Worker 1~5，执行完毕并回收后再启动 Batch 2: Worker 6~10，最后 Batch 3: Worker 11），严禁单次并发超限。
- **人类前置询问铁律（Human Consent Gate）**：
  - **触发条件**：凡任务涉及 **多支球队（≥3 支）** 或 **多名球员（≥15 名核心轮换）** 的批量研究、倾向校准或训练重塑；
  - **铁律要求**：**模型绝不允许擅自静默开跑，必须首先在主窗口发起正式询问**，说明批次规划、分片 Worker 数量与交付目录，在获得人类明确许可（“可以启动 / 赞同 / 跑一次”）后，方可启动分叉克隆模式。

---

## 记忆单元 10：球员巅峰年龄（Peak Start / Peak End）成长曲线机制与可复用专项规范 (Doc 95)

- **引擎核心机制**：
  - `age < PEAKSTART`：能力值与符合解锁条件的徽章每年快速增长；
  - `PEAKSTART <= age <= PEAKEND`：能力值进入平台期维持稳定；
  - `age > PEAKEND`：身体素质与综合能力开始大幅下滑。
- **底层物理定位**：`PLAYER_STRUCT + 114 (0x72)` `uint16` 位域，**必须 Read-Modify-Write 保留低 4 位 (`& 0x000F`)**，`PEAKSTART` 占 `bits 4..9`，`PEAKEND` 占 `bits 10..15`。
- **跨模型复用核心判断法则**（无论范围是全联盟现役、单支球队还是某届历史选秀名单）：
  1. **只看现实历史相对年龄曲线，不被重映射的游戏出生年份误导**；
  2. **`PEAKSTART` 由爆发时间决定**：出道即巅峰 (`23~24`)、常规成长 (`25~26`)、晚熟/后期爆发 (`27~29`，且对未爆发的年轻/中生代球员必须大于其当前游戏年龄)；
  3. **`PEAKEND` 由续航与伤病决定**：历史常青超巨 (`35~39`)、长巅峰全明星 (`32~34`)、标准健康轮换 (`30~31`，修复原生 `<=27` 截断)、重大伤病/早衰型 (`27~29`)；
  4. **强制边界**：`21 <= PEAKSTART < PEAKEND <= 42` 且 `PEAKEND - PEAKSTART >= 4`。
- **权威规范**：[95_PLAYER_PEAK_AGE_CALIBRATION_STANDARD_AND_SOP.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/95_PLAYER_PEAK_AGE_CALIBRATION_STANDARD_AND_SOP.md)

---

## 记忆单元 11：主教练战术体系哨兵值阻断（ActiveSystem=8 NO_SYSTEM 事件）与调优数值箭头优先级提取铁律

- **历史背景与事故触发**：
  实机执行端/采集模型在校验单队执行包时检测到休斯顿火箭队主教练战术体系被设定为 `ActiveSystem = 8`，触发了采集模型的数值异常与哨兵阻断拦截。
- **2K22 底层机制与哨兵值本质**：
  在 2K22 `COACHDATA`（偏移 267）中，主教练战术体系合法枚举严格为 `0` ~ `7`（`0`: Balanced, `1`: Triangle, `2`: Pace & Space, `3`: Perimeter Centric, `4`: Seven Seconds, `5`: Defense, `6`: Pick & Roll, `7`: Post Centric/Grit & Grind）。数值 `8` 底层为 `NO_SYSTEM`（空占位/未分配哨兵值），游戏内引擎无法寻路，必然引发逻辑崩溃或哨兵告警。
- **根因分析与代码生成器缺陷**：
  1. 查验各队最新战术方案（如 Doc 79 第 3.2 节、Doc 75 第 4.2 节），人类与分析师明确为塞拉斯（火箭）和博雷戈（黄蜂）设定的是 `2 (Pace & Space)`；
  2. 但在规格自动化生成脚本中，解析 Markdown 语法 `$\rightarrow$ **\`2` 时因反引号与星号嵌套导致正则提取落空，回退到了历史有瑕疵的基线 spec，误填入 `8`；同时导致部分教练的协防/轮换参数误读了前文的现状诊断数值。
- **永久固化的业务准则与安全加固**：
  1. **禁止全联盟任何队伍出现 `ActiveSystem = 8 (NO_SYSTEM)`**：所有 30 队战术体系必须严格属于 `0..7` 合法枚举，生成及审计脚本必须增加合法区间断言 `0 <= active_system <= 7`；
  2. **数值解析严格遵循“调优箭头指令优先（Arrow Priority）”法则**：当研究报告文本中存在 `A -> B`、`$\rightarrow$`、`提升至`、`降至` 等明确校准语义时，必须优先以箭头右侧的目标值（Calibrated Value）为唯一权威，严禁被前文诊断现状数值覆盖；
  3. **双重同步校验**：本地数据库与 `C:\nba2k22\exports\single_team_execution\` 保持绝对镜像一致，任何修改必须经由 OS Loop 闭环审计脚本（0 mismatches）验证后方可提交。

---

## 记忆单元 12：赛季初战术手册专项任务（Doc 96/97）优先产出与球队后续研究任务轻量化流转新规范

- **历史背景与业务重构**：
  在过去早期流程中，每逢赛季初进行 30 队战术、能力、倾向与模拟侧重调优时，每支球队的研究任务都需要从底层数据库切片重新展开海量繁琐的阵容诊断、技战术分析与攻防博弈推导，耗费巨额上下文、存在注意力漂移且存在大量重复劳动。
- **人类战略决策与业务新流转（2026-11-26 生效）**：
  > “每个赛季开始的时候，我们都会先进行这个战术手册的专项任务，这个任务会产生每支球队的战力分析和战术信息。我们的球队研究任务以后不用做大量分析了，以后就以这个任务生成的文档作为原始信息开展工作，包括全局设置，模拟侧重，训练和球员倾向等。”
- **永久固化的标准化工作流与三大铁则**：
  1. **赛季初战术手册专项任务（SOP-ANNUAL-TEAM-TACTICAL-DESIGN-V1）绝对优先执行**：
     - 在每个赛季揭幕日（Day 1），优先运行战术手册专项任务（Doc 96/97）；
     - 运行 Preflight 强制 30 队独占 `PlaybookID (0..29)`；
     - Phase 1 产出覆盖全联盟 30 支球队的《年度攻防战术体系与手册设计报告》（`docs/tactical_designs_<SEASON>/<TEAM>_<SEASON>_TACTICAL_DESIGN_REPORT.md`），明确各队的战力分析、核心阵容轮换、攻防优势面、68 槽手册装配、教练宏观 POE、球员 `PlayType 1..4`（真值 `14=3PT`，严禁 `15`）与战术推进发起人；
     - Phase 2 经确定性编译器完成 30 队规格编译（`_spec.json` 与 `_frida_payload.json`）并实机校验。
  2. **后续球队研究任务全面轻量化（免除重复分析）**：
     - **信息源直接继承**：后续所有 30 队专项任务（模拟侧重、全局世界线设置、球员训练模板、全量 99 项倾向与战术重力放大、轮换无形资产等）**严禁再开展从零开始的海量重复分析**；
     - **以战术手册报告为唯一基准**：直接阅读对应的单队战术设计报告，提取报告中定调的核心终结顺位、空间形态、攻防侧重与防守定位；
     - **直接派生与生成执行包**：
       - **模拟侧重（Task 83 模式）**：根据报告第 1、4 节的三大得分选择与 POE 1~3，直接装配 12 字节（`0x178` ~ `0x183`）；
       - **训练模板（Task 87 / Doc 86 模式）**：根据报告中球员定位（年轻/老将/核心），直接配置 9 大模板与防伤负荷（年轻正常=3，老年轻微=2）；
       - **球员倾向（Doc 85 模式）**：根据报告中的投射与单打战术权重，直接配置战术重力放大倾向（Shot Tendency）、运球门槛锁与常规犯规安全锁（<=45）；
       - **全局设置（Task 84 模式）**：统一加载全局世界线参数。
  3. **单赛季生命周期与多任务规范动态赛季绑定铁则（🚨 核心防僵化准则）**：
     - **报告单赛季有效**：战术手册专项任务所生成的单队战术设计报告**仅在当前赛季（Current Active Season）有效**！
     - **每年新赛季生成独立新目录与新报告**：每个新赛季（如 2022-2023、2023-2024、2024-2025……），揭幕日都会重新执行战术手册任务，生成当季专属的全新文档目录（`docs/tactical_designs_<SEASON>/`，当前活动赛季为 `docs/tactical_designs_2024_2025/`）与全新的 30 队战术设计报告；
     - **全任务规范以任务开始赛季为准（人类 2026-11-26 明确）**：包括所有相关任务规范在内（Doc 49 战术标准、Doc 85 倾向标准、Doc 86 训练标准、Doc 26 规则、gameplay_policy.json 等），**凡是以这个单队战术任务产出报告作为分析依据的其他任务规范，全部必须以具体任务开始的实际所属赛季为准，动态检索并读取该赛季的报告，严禁固定或写死某一个特定赛季（如 2022_2023 或 2023_2024）的报告**；往季报告自动沉淀为历史档案，不得跨赛季沿用。
  4. **架构闭环效益**：
     - 上游战术手册任务专注“战力、体系、战术手册与 PlayType”深度研判；
     - 下游球队研究任务专注“参数派生、差分编译与实机注入”，两者权责分明、单向数据流动、杜绝内耗。
  5. **实机落地状态（2026-11-28 最新演进）**：
     - Season 2 (`2022-2023`) 战术报告已沉淀为历史档案并完成 `M06_APR` 赛后质量审计及 2022-23 休赛期双历史线交易签约切换；
     - Season 3 (`2023-2024_M01_NOV` / `M02_DEC` / `M07_PLAYOFFS`) 全联盟 30 队及季后赛 16 强战术体系已沉淀并完成实机审核；
     - Season 4 (`2024-2025_M01_TRADE`，现代 2024-25 / 历史 1986-87) 全联盟 30 队单队战术设计报告（`docs/tactical_designs_2024_2025/`）与 Phase 2 实机热注入已全量完成并通过独立审核（`PASS`，`reject=0, blocker=0, warning=0`），正式成为当前世界线的生效中活动基线。

---

## 记忆单元 13：全联盟 30 队战术实测审计（M06_APR）与 Doc 97 五大防呆门禁 + 无形资产轮换压制法则

- **审计背景与全量复盘（2026-11-28）**：
  基于 `2022-2023_M06_APR` 实机常规赛全量统计（~76-77 场），分 6 个批次（每次 5 队）对 30 队进行了战力兑现质量审计（补全了此前先导测试脱落的步行者 `IND` 报告），综合均分 **86.2 分**。审计同时暴露出导致部分球队（如 `NYK`、`WAS`、`MEM`、`ORL`、`DET`、`PHX`）战力大幅背离的四大结构性断层：
  1. **后场出场时间踩踏**：多小后卫均分出场时间（如尼克斯后场合计 139.6m、奇才 111.4m），迫使模拟引擎摆出畸形四后卫导致护筐与篮板崩盘；
  2. **核心单点伤停无容灾**：手册高度绑定单一内线（如灰熊亚当斯），主力伤停后全队进攻陷于无序单打；
  3. **空间死锁与中投陷阱**：缺乏外线射手的双塔/三塔阵容盲目配置五外或中投导向，导致进攻数学期望塌方；
  4. **实机内存漏写/覆盖断层**：如魔术队 `ActiveSystem` 停留在 `0`、`RunPlayTendency` 停留在 `50` 的假成功断层。
- **Doc 97 升级固化的五大刚性门禁与无形资产反算闭环**：
  1. **30 队清单完整性前后门禁**：强制运行 `verify_30_teams_tactical_manifest.py --season <SEASON>` 验证 30/30 报告齐套，杜绝先导测试队脱落；
  2. **有效三分空间指数门禁**：凡使用 `Pace & Space` / `Seven Seconds` / `Perimeter Centric` 的球队，三分+挡拆外弹战术占比必须 `>= 35%` 且首发含 `>= 3` 名真实射手；缺乏射手则强制改用 `Post Centric` / `Triangle` 搭配空切策应；
  3. **核心出场时间与防守保护约束表**：第 3 节强制输出刚性上/下限（`PG+SG <= 96 分钟`，外防/横移 < 65 的防守漏洞 `<= 18 分钟`，3PT >= 82 高威慑射手 `>= 30 分钟`），直接作为下游无形资产调优任务的输入边界；
  4. **Slots 36–39 通用容灾套件 + 实机别名映射**：Bench 槽 `36–39` 固定装配不绑定大核姓名的通用兜底战术；若 SOP 概念战术名（如 `CUT 5 OUT`、`21 DELAY GIVE`）不在 2K22 原生目录中，编译器通过 `PLAY_NAME_ALIASES` 确定性映射为等价实机原生战术 CRC（`CUT 2 DIVE 4 OUT`、`FIST 15 DELAY GIVE`），严禁写入 `CRC = 0` 空槽；
  5. **Intangibles (`PLAYER+1088 / 0x440`) 轮换时间精准反算与双写**：依据 `target_raw = (rec_inta - 25) * 3` 进行阶梯化赋权（C1 `96`、C2 `92`、C3 `88`、Starter `82`、6th/7th `70`、Bench `50`、Deep Bench `<= 28`），在实机内存热写并同步双写至 `league_state.sqlite` 的 `player_source_details`。

---

## 记忆单元 14：条件确定性降级路线 — 低额度确定性本地流水线（仅限人类显式触发）与 Season 3 实机内存边界

- **冲突消解裁决（2026-12-24 生效，解决与 `Doc 43 §6` 的二义性）**：
  - **默认路线永远是 `SUBAGENT_SWARM`**（`Doc 43 §6`，每批 `<= 5` 并发 Subagent，逐队深度研判与 99 项倾向纯差分）；
  - **本记忆单元的“确定性本地 Python 流水线”仅作为条件降级分支**：**只有当人类在当次消息中明确要求“低额度模式 / 只跑脚本 / DETERMINISTIC_SCRIPT”时**才允许启用，且报告必须打标 `GENERATION_MODE: DETERMINISTIC_FALLBACK_NOT_FULL_LLM_SCOUTING`，绝不得在未获显式指示时静默替代 `SUBAGENT_SWARM`！
  - **`AGENT_SELF_REPORT`（2026-12-24 事故记录）**：Season 7 初期因本记忆单元与 `Doc 43 §6` 并存且缺乏 L3 硬门禁，Gemini 模型默认走 Python 脚本且漏做 Swarm 询问、漏接仓库知识库、导致 `7/30` 雷同手册与 3 个教练滑块未同步。现已通过：① 消除二义性确立条件确定性；② `Doc 97 §零.0` 开工 5 行硬对齐卡；③ `audit_workflow_deliverables.py` 新增 `TEST-TAC-06/07/08` 与 `TEST-TT-06` L3 阻断门禁完成根治。
- **Season 3 实机发现的关键底层数据结构与约束**：
  1. **模拟侧重与大核无重叠排序 (`apply_season3_sim_focus.py`)**：
     - `GAMEPLAN` 位于 `franchise + 0x19cfd0 + i * 0x13e70 + 0x7854`，偏移 `376..387`（Option 1~3 各占 `uint16` + 6 项 `uint8` POE）；
     - 选拔球队 Option 1~3 必须结合报告定调与实机球员进攻威胁分严格去重（防大核重叠或出现 `65535` 占位），并同步联动 `COACHDATA` (`+0xCE8`, offset `316`) 攻防 POE。
  2. **球员训练索引的原生实机边界 (`apply_season3_tendencies_and_training.py`)**：
     - `training_root = mem.read_uint64(base + 0x0632B480)`，`player_training_base = training_root + 0xC60` (stride 796)，经由 `PLAYER+0x2F8` (`native_player_id`) 匹配；
     - 实机训练数组固定 786 槽位，实测仅索引 ~708-710 名带原生训练槽的球员（部分历史新建或 `id=0` 球员不在训练数组内），脚本必须按 `pid in training_map` 安全覆盖而不得越界报错；
     - 球员 `PLAYER+249` 为离散位置编码（`72=PG`, `81=SG`, `90=SF`, `83=SF/PF`, `99=PF`, `108=C`），出生年份按 `PLAYER+0x6E..0x70` 位域精确解包以计算年龄（`<=25` 岁设 `Medium=3` 促成长，`>=26` 岁设 `Low=2` 防疲劳伤病，强制 `is_intensity_overriden=1`，团队层面激活 `team_training+0x54` `bit 4 & bit 5` 背靠背全队休息锁）。
  3. **Windows PowerShell 7 命令陷阱防护**：
     - 在 `pwsh` 命令行中严禁直接通过 `python -c "..."` 内联包含反引号 `` ` `` 的正则字符串（反引号会被 PowerShell 当作转义符吞掉导致 `PatternError`），凡涉及复杂正则或写入逻辑必须先落盘至 `.py` 脚本再执行。

---

## 记忆单元 15：第三方证据驱动的七阶段 Workflow 冻结测试与独立审核门禁 (Doc 99 / 2026-12-01 复盘)

- **事故复盘与核心洞察（`Season 3` 单队战术与全维度任务真实审计发现）**：
  2026-12-01 人类与本角色联合复盘确认：尽管 `Season 3` 30 队报告与实机写入曾通过旧脚本检查，但因旧检查仅校验“章节标题/关键词子串是否出现”，属“由 B 的自我标注证明 B 自身”，导致严重漏检并掩盖了多项实质缺陷：
  1. **旧快照未对齐最新全量采集**：人类已完成 `2023-2024_M02_DEC` 新采集并重构了尼克斯布伦森（`3PT=88, BC=93, Layup=94, PerDef=76`），但报告仍停留在 `2023-2024_M01_NOV`；
  2. **首发五人重复占槽与姓名截断**：`build_season3_tactical_designs.py` 使用忽略内线的启发式评分且无去重机制，造成 **30 队中有 22 队**首发出现同人占两席（例如 NYK 首发 SF 与 C 均为 `OG Anunoby`），且部分姓名沿用 `player_name` 截断拼写而非 `raw_struct[0x00:0x50]` UTF-16LE 全称；
  3. **空间门禁伪造 PASS 与隐藏战术漏出**：11 队在 `Pace & Space` 等体系下实测三分+外弹占比 `< 35%`（如 NYK `23.7%`）仍硬编码输出 `PASS 达标`；`IND` 等队手册含 `in_ui_playbook_pool=False` 隐藏战术；Section 4 说明栏残留往季已离队球员名字；
  4. **下游逻辑错位**：按数组 `roster_slot < 5` 误认首发（导致处于 slot 8/11/13/14 的 OG/DiVincenzo/Ewing/Hart 等被错置）、`GAMEPLAN` 实机 `Options` 8 队存在 UID 重复、`Foul > 50` 在库/实机大量漏网。
- **永久固化的 OS 七阶段审核闭环（Stage 04 冻结测试 + Stage 07 独立审核）**：
  - 确立权威标准：[99_WORKFLOW_AUDIT_AND_TEST_GATES_STANDARD.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/99_WORKFLOW_AUDIT_AND_TEST_GATES_STANDARD.md) 与 5 份配套审核任务包（`docs/audit_tasks/TASK-AUDIT-*.yml`）；
  - 落地第三方证据校验引擎：[audit_workflow_deliverables.py](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/scripts/audit_workflow_deliverables.py) 与离线单元测试 [test_workflow_audit_gates.py](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/tests/test_workflow_audit_gates.py)；
  - **严格遵循**：测试只能由最新 SQLite 快照 + 原生目录 + 实机 RAM 等第三方证据推导；任何任务收尾前必须运行对应审核任务且 verdict 达到 `PASS` / `PASS_WITH_NON_BLOCKING_NOTES`，若返回 `FIX_REQUIRED` / `REJECT` 必须触发 `invalidate_upstream` 退回重修，绝不允许带病关闭任务。
  - **季后赛 16 强深化与上场球员数据研究阶段（2026-12-04 新增）**：每个赛季常规赛结束进入季后赛时，触发季后赛 16 强单队战术优化任务（`docs/tactical_designs_<SEASON>_playoffs/`），并前置强制执行 **Step 0 上场球员实测数据研究阶段**（依据 `player_monthly_stats` 实测 `GP/MPG/PPG/RPG/APG/FG%/3P%` 剔除未上场球员、紧缩 9 人季后赛轮换），同步修订接口文档 [43_FULL_DIMENSIONAL_NATIVE_MOD_PROTOCOL_V2.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/43_FULL_DIMENSIONAL_NATIVE_MOD_PROTOCOL_V2.md) 中 `PlayType 14=3PT (禁15)` 与 `Foul=Offset 1209 (0x4B9)` 真值。


---

## 记忆单元 16：历史选秀名单五维闭环规范（能力 + 徽章 + 一对一动作 + 巅峰年龄 `0x72` + 动态 `0xF4` 寻址，2026-12-07 固化）

- **1986 届实机发现与共识规范升级**：
  1. **动态空闲槽位寻址**：自第 2/3 赛季起（如 1986 届），2K22 不再把新秀固定放在 `Slot 590~649`，而是按全池空闲槽位分散分配，以 `0x179 == engine_draft_year_0x179`（2024）、`CURRENT_TEAM == 0` 及 `0xF4` 低 16 位连续序列（`0x86BC~0x86F7`）锁定；严禁向 `0xEB` 写入潜力（会破坏 `0xE8` `SIGNATURE_ID`），潜力仅写入 `0x441`；
  2. **五维全量交付铁律**：每次历史选秀真实化任务必须同步完成：(a) 新秀期能力与潜力 (`0x441`)；(b) 99 维倾向、`foul <= 45` 安全锁与战术手册；(c) 80 项技能等级徽章按位纯净化与写入；(d) **缺失传奇一对一 NBA 球星动作原型**挂载（`0xE8` + 159B `0x380~0x41E` + 10B `0x4BB~0x4C4`）；(e) **依据 Doc 95 逐人标定 `0x72` 巅峰年龄 (`PEAKSTART` / `PEAKEND`)**（原子位域保留低 4 位 `0x000F`，泥人亦至少保障 `24..30`），确保球员成长至巅峰期时能够兑现历史应有的能力、徽章与动作表现。

---

## 记忆单元 17：V2.3 十维度历史选秀与现役联合审计标准 + 深度研究提示词模板（2026-12-15 固化）

- **1987 届新秀 + 1984–1986 现役 130 槽位联合复盘突破**：
  1. **补齐泥人重构身体三维与本地 Mod 面补核验**：`inject_draft_class_live.py` 新增 `0x58` (`weight_lbs`) 与 `0x90 APPEARANCEDATA` (`+0x00 HeightInTenthsOfMM`, `+0x02 WingspanInTenthsOfMM`) 写入，彻底解决泥人重构沿用随机身高/体重（如 Spud Webb `188cm/209lbs`、Johnny Dawkins `210.8cm/236lbs`、Manute Bol `215.9cm/265lbs`）的问题；配置 `face_id` 前必查游戏目录 `Mods/face*.iff`（如 Reggie Miller `face0009.iff` → `face_id=9`）。
  2. **出手速度 (`0x32E` bit 7) 与 19 项动作位域 (`0x130..0x36C`)**：定位 `RELEASE_TIMING` 在 `0x32E` bit 7（3 bit：`0=极慢..4=极快`），且跳投底座 (`0x18C`)、出手 (`0x189/0x18A`)、罚球 (`0x304`)、上篮/扣篮/运球/后撤步均在 `0x130..0x36C`（不在 `0x380..0x41E` 内）。禁止保留 `0 (极慢)`，泥人重构必须同步克隆原型球员的完整 19 项 `motion_fields`。
  3. **现代 NBA 分位置 `2P% + FT%` 实证三分比值门槛模型**：以 2023-24 & 2024-25 分位置均值为锚（`FGA>=200, FTA>=60`），仅凭 `2P% + FT%` 判定历史球员 Tier S/A、Tier B、Tier C/D 投射档位，联动标定 `three_point`、`shot_three`、`RELEASE_TIMING` 与投射徽章。
  4. **Subagent 并发与分片规范**：每个 `research` subagent 负责 **5–8 名球员**，**每次最多 5 并发**；已入联盟往届球员以**最新单队战术报告 + `season_totals`** 为基础。
  5. **深度研究外部前置模板**：固化于 [HISTORICAL_DRAFT_DEEP_RESEARCH_PROMPT_TEMPLATE.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/HISTORICAL_DRAFT_DEEP_RESEARCH_PROMPT_TEMPLATE.md)，未来每年选秀先由深度研究模型按模板采集真实历史档案，本角色直接读取报告执行 V2.3 映射与双端注入。

---

## 记忆单元 18：双轨时间线现役校准、徽章成长解锁、体系差异化与规范固化（2026-12-11 ~ 2026-12-13 固化）

- **1984+ 历史选秀现役球员徽章与成长限制解除（156 名：`0x179 in {84, 85, 123, 124}`）**：
  1. **三大成长锁死根因**：`Potential (0x441)` 触顶锁死（如 `Olajuwon=90`）、`PeakStart/PeakEnd (0x72)` 早衰截断（`21-24` / `22-25` / `23-26` / `24-27` / `Barkley 24-30`）、`Work Ethic` 缺失或误挂 `LaidBack / NegativelyMotivated`；
  2. **标准化解锁引擎**：通过 `src/fix_1984_draft_badges_and_growth.py`（25 名）与 `src/fix_1985_1986_draft_badges_and_growth.py`（131 名）按 1986-87 赛季真实表现校准徽章、解锁 `Potential` 与 `Peak`，并双写同步至 SQLite（保持 `0x441` 掩码=1）。
- **双轨现役校准 + 战术/模拟侧重/倾向/训练全维重构（固化至 `Doc 85 / 86 / 97 / 99`）**：
  1. **现代时间线现实校准 (`src/calibrate_active_players_dual_timeline.py`)**：下调脱离 2026 现实的虚高模板（如 `Jalen Green`: `Pot 94→82`, `Peak 26-32→22-26`, `Mid 96→81`, `3PT 97→79`），补全遗漏核心徽章（`Jokic` 补全 `Dimer 4 / FloorGeneral 4 / BreakStarter 4 / NeedleThreader 4 / Unpluckable 3`），清除全联盟中锋误挂 `GiantSlayer`；
  2. **核心排序与体系差异化 (`build_season3_tactical_designs.py` + `compile_season3_tactics_phase2.py`)**：引入 `raw_struct` 80 项徽章与 `overall_rating` 排序（杜绝替补压过 `Jokic` / `Trae Young`），动态区分 `Triangle (5)`（如 CHI 乔丹）、`Post Centric (4)`（如 DEN 约基奇 / HOU 奥拉朱旺）、`Seven Seconds (6)`、`Perimeter Centric (3)`、`Defense (7)` 与 `Pace & Space (2)`，同步写入 `COACHDATA.ActiveSystem` 并为策应大核开启 `Initiator = True`；
  3. **模拟侧重、倾向与训练防错配**：`apply_season3_sim_focus.py` 支持 `Triangle (POE_Offense=2)`；`apply_season3_tendencies_and_training.py` 修复 `determine_training_template()` 防止 `C1/C2` 核心得分手（如乔丹）被误设为纯 `DEFENSIVE (3)`，保障 `C1` 享有 `Shot=92, Touches=95`；`apply_season3_intangibles.py` 按 `(team_id, player_name)` 精确双写同步（防同名跨队覆盖）；
  4. **新增阻塞审核门禁 (`audit_workflow_deliverables.py` + `Doc 99`)**：`TEST-TT-05-CORE-SCORER-NOT-PURE-DEFENSIVE-TRAINING` 与 `TEST-SIM-05-CORE-TOUCHES-FLOOR`。

---

## 记忆单元 19：Season 5 (`2025-2026_M01_NOV`) 全维闭环、得分选择 REA Native 投影修复与季后赛博弈/量化研究规范（2026-12-15 固化）

1. **1987 届报告 20 名现役校准 + Phase 1/2 根因修复**：
   - 按 1987 深度研究报告对 `2025-2026_M01_NOV` 命中的 20 名在队球员完成实机 CAS + SQLite 校准（消除 `Kenny Smith` `PlayType 15 -> 14`，解锁 `Marciulionis / Reggie Lewis` `Initiator=1`，校准 `RELEASE_TIMING` `0x32E`、`Peak` `0x72` 与时代三分）；
   - 修复 `build_season3_tactical_designs.py` 错误覆盖 `driving_layup (0x420)` 与 `passing_accuracy (0x42B)` 导致 `GP=0` 揭幕日内线压过 `Curry / Kyrie / Fox` 的问题；修复 `apply_season3_intangibles.py` 与 `apply_season3_tendencies_and_training.py` 在 RAM 已一致时跳过 SQLite 双写的缺陷，全量 `audit_workflow_deliverables.py --task all --season 2025_2026 --live` 达到 **`PASS_WITH_NON_BLOCKING_NOTES` (`reject=0, blocker=0`)**。
2. **模拟侧重得分选择 (`Scoring Options 1~3`) 失效根因与 REA Native 强制闭环**：
   - 反汇编 `coach.apply_gameplan (0x146eaa0)` 与 `player.by_id (0xf3f580)` 证实：`0x178..0x17D` 必须写入 **`uint16(PLAYER_STRUCT + 0xF4)`**（禁用 `0x2F8`），且必须通过 **REA Native (`rea:instrument_with_frida`) 调用 `coach.apply_gameplan`**（保留 `COACHDATA` `0x184..0x18B` 滑块）将 3 个 `PLAYER_STRUCT*` 指针写入 `COACHDATA + 0x120..0x130` 方能生效（30/30 队 90/90 指针实机验证非空）。
3. **季后赛对手博弈调整与高胜率量化研究计划**：
   - 18 维个人防守对位设置仅在季后赛为东西部 16 强针对确定对手启用；
   - **Season 5 (`2025-2026_M08_OFFSEASON`) 量化研究固化（2026-12-18）**：横向对比 Top 6 AI（`.671`, `35.2 APG`, `37.2% 3P%`）与 Bottom 6 AI（`.305`, `30.5 APG`, `33.4% 3P%`）及 `ORL/MIA` 回退 `Balanced+Run=50`、`CHA` `POEOffense3=10` 失分飙升至 `111.7` 的实证，已将 **`RunPlayTendency ∈ [70, 76]`**、**`BenchDepth (9/8)` & `BenchUtilization (60/52)`**、**`POEOffense3 = 12 (Limit Transition)`** 及实机 `Run <= 55` 告警固化至 `compile_season3_tactics_phase2.py`、`audit_workflow_deliverables.py` 与 `Doc 97 §7.8`。
   - **Season 6 (`2026-2027_M01_NOV`, 2026-12-18) 两大实测修复**：① `build_season3_tactical_designs.py` 修复 `min(18.0, badge_score)` 封顶导致角色球员压过 `Jokic / Hakeem / KD / Booker / Fox` 的 Bug，改为 `min(35.0, badge_score * 0.72)`；② 证实 Frida 非主线程调用 `coach.apply_gameplan (0x146eaa0)` 会导致打开「执行比赛计划 → 上场时间」页崩溃，改为从实机名册数组仅直写 `COACHDATA + 0x120 / 0x128 / 0x130`（90/90 指针 CAS 验证且不崩溃）。
   - **Season 6 (`2026-2027_M08_OFFSEASON`, 2026-12-24) 量化研究复验 + 倾向新规固化**：Top 6（`.681`, `APG 34.1`, `Run ∈ [72,76]`, `BD=9`, `POE_O3=12`）vs Bottom 6（`.293`, `APG 29.8`），垫底 `CHA (12-70) / LAC (24-58)` 再次命中回退 `Balanced(0) + Run=50 + BD=10`，`PHX (24-58)` 命中 `BU=95`；在 `Doc 85` 与 `apply_season3_tendencies_and_training.py` 固化 **`C1/C2` 双 `Shot/Touches >= 80+`** 与 **`0x497 Play Discipline` 双向分化（核心/强创造者 `<=20`，依靠战术球员 `82~88`）**。
   - **Season 7 知识库驱动反同质化重构（2026-12-24）**：直连 `play_pool_v1.json`（10 大 `fit_profiles` / 1,392 条战术）+ `tactics_v1.json` + `system_cards_v1.json` + `allowed_positions` 位置掩码，连续派生 28 槽与全部教练滑块；30 队独特手册从 **`7/30`（86 对相同、Jaccard `0.505`）** 提升至 **`30/30`（0 对相同、Jaccard `0.057`）**，规则已写入 `Doc 97 §7.10` 与 `Doc 99 §6`。
