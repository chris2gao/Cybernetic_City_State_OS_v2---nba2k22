# 99 NBA 2K22 领域任务七阶段 Workflow 审核与测试门禁标准规范
# (Domain Workflow Audit & Evidence-Driven Test Gates Standard V1)

> **文档标识**: `DOC-99-WORKFLOW-AUDIT-AND-TEST-GATES-V1`  
> **所属系统**: Cybernetic City-State OS v2 - NBA2K22 GM Engine (`08_Domain_Applications/Antigravity_GM_Engine/`)  
> **上位宪法映射**:
> - [01_os/01_workflow/04_测试生成/README.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/01_os/01_workflow/04_测试生成/README.md)（测试由第三方证据推导，不由 B 推导；循环开始后冻结测试）
> - [01_os/01_workflow/07_测试执行/README.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/01_os/01_workflow/07_测试执行/README.md)（审核不只是看灯；独立实例裁决 `PASS / FIX_REQUIRED / REJECT`；三出口闭环）
> - [01_os/01_workflow/实现/七阶段最小运行契约_v1.yml](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/01_os/01_workflow/实现/七阶段最小运行契约_v1.yml)  
> **制定背景**: 2026-12-01 复盘发现 `Season 3 (2023-2024)` 单队战术任务产出存在“同队首发 SF 与 C 为同一球员（22/30 队首发重复）”、“空间占比 < 35% 却硬编码 PASS”、“引用旧快照未对齐最新全量采集与重构球员（如布伦森）”、“Section 4 残留上季已离队球员名”以及“下游脚本按 `roster_slot < 5` 误判首发/混读 `0x458` 与 `0x499`”等重大失真，而原有字符串级检查（`verify_30_teams_tactical_manifest.py`）因“由 B 的自我标注推导”全部漏检误判 PASS。

---

## 1. 核心架构红线（为什么旧校验失效）

按照 City-State OS 七阶段 Workflow（`01 需求 -> 02 证据 -> 03 结果建模 B -> 04 冻结测试 -> 05 步骤 -> 06 执行 -> 07 测试执行与独立审核`），建立四条不可违背的工程审计铁律：

1. **铁律 A · 测试必须由第三方客观证据推导，绝不由生成器 B 自我证明**：
   - 严禁仅通过检查 Markdown 文本中是否包含 `"PASS 达标"`、`"# 1."` 等生成端自写标签判定通过；
   - **唯一可信第三方证据源（Third-Party Evidence）**：
     - **证据源 E1（权威数据库最新快照）**：`league_state.sqlite` 中当前目标赛季最新全量采集快照（动态查 `monthly_snapshots` 最新记录，例如 `2023-2024_M02_DEC`，读取 `raw_struct` UTF-16LE 完整姓名、真实 `0xF9` 位置、真实属性评分、`player_monthly_stats` 实测 MPG）；
     - **证据源 E2（原生战术字典）**：[native_plays_complete_catalog_v1.json](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/web_gm/knowledge/plays/native_plays_complete_catalog_v1.json)（真值 `native_crc`、`native_category_id`、`in_ui_playbook_pool`、`allowed_positions`）；
     - **证据源 E3（外部导出与实机进程状态）**：`C:\nba2k22\exports\YYYYMMDD_*_execution\` 执行包与 `NBA2K22.exe` 进程实机回读。
2. **铁律 B · 审核不只是看灯（No Green-Light-Only Review）**：
   - 审核必须复算业务核心数学不变量、人名实体在库一致性、跨章节引用一致性、底层偏移真实语义及跨端双写（RAM ↔ SQLite）无漂移。
3. **铁律 C · 角色分离与三出口机制**：
   - 执行端（`execution`）与文档/规范生成端（`decision_architecture`）不得自审放行；
   - 必须由独立审核任务（Stage 04 冻结断言 + Stage 07 独立审核裁决）输出 `PASS` / `PASS_WITH_NON_BLOCKING_NOTES` / `FIX_REQUIRED` / `REJECT`；
   - 一旦存在任一阻断级失败（Blocker），**强制触发 `invalidate_upstream`**，退回对应上游阶段（如 `03_result_modeling` 报告生成算法缺陷，或 `06_execution` 内存漏写）并禁止任务状态置为 `closed`。
4. **铁律 D · 动态赛季与最新快照绑定**：
   - 审计脚本不得硬编码 `2023-2024_M01_NOV` 等单一历史快照 ID，必须优先绑定当前目标赛季下 `monthly_snapshots` 中最新可用全量采集快照（如重构布伦森后的 `2023-2024_M02_DEC`）。

---

## 2. 全领域五大核心任务审核与测试任务体系总览

每类领域核心业务任务在完成产出后，**必须触发并执行对应的标准化审核与测试任务**（均集成于统一可执行引擎 [audit_workflow_deliverables.py](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/scripts/audit_workflow_deliverables.py)）：

| 任务编号 | 对应业务任务 | 审核与测试任务包 (YAML / Spec) | 覆盖 Stage 04 冻结核心测试面 | 失败默认退回阶段 |
| :--- | :--- | :--- | :--- | :--- |
| **`AUDIT-T1`** | **单队年度战术设计与 REA Phase 2 注入** | [TASK-AUDIT-ANNUAL-TEAM-TACTICAL-V1.yml](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/audit_tasks/TASK-AUDIT-ANNUAL-TEAM-TACTICAL-V1.yml) | 首发 5 人岗位唯一性（严禁 SF=C 同人）、最新快照/完整姓名匹配、独立重算三分空间占比>=35%（禁假 PASS）、Section 1/2/4/5 人名与当前在队一致、68 槽目录真值 + REA JSON + Coach/PlaybookID/PlayType 实机一致性 | `03_result_modeling`（文档生成逻辑）或 `06_execution`（写入） |
| **`AUDIT-T2`** | **教练模拟侧重 (Sim Focus)** | [TASK-AUDIT-SIM-GAMEPLAN-FOCUS-V1.yml](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/audit_tasks/TASK-AUDIT-SIM-GAMEPLAN-FOCUS-V1.yml) | Option 1~3 无重复/无 `65535`/均为本队真实核心、6 大 POE `1..21` 与本季战术定调一致、`0x458(Shot)`/`0x499(Touches)` 无混淆、GAMEPLAN `0x7854` 与 COACHDATA 联动一致 | `05_step_decomposition` / `06_execution` |
| **`AUDIT-T3`** | **无形资产与轮换出场时间调优** | [TASK-AUDIT-INTANGIBLES-ROTATION-V1.yml](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/audit_tasks/TASK-AUDIT-INTANGIBLES-ROTATION-V1.yml) | **严禁按数组 `roster_slot < 5` 误认首发**（必须对照报告首发/核心顺位）、Intangibles ∈ `[25,99]`、核心 >= 首发 >= 替补单调性、外防<65漏洞压制、RAM ↔ SQLite 零漂移 | `05_step_decomposition` / `06_execution` |
| **`AUDIT-T4`** | **99 项倾向校准与训练负荷管理** | [TASK-AUDIT-TENDENCIES-TRAINING-V1.yml](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/audit_tasks/TASK-AUDIT-TENDENCIES-TRAINING-V1.yml) | Doc 85 铁律（Foul<=50, HardFoul<=35, 蓝领内线运球<=5 & NoMove>=90, Roll/Pop ∈ `[15,85]`）+ Doc 86 铁律（按 DOB 精确年龄 `<=25` Medium=3 / `>=26` Low=2, override=1, 团队 B2B 休息锁 bit 4/5=1） | `06_execution` |
| **`AUDIT-T5`** | **休赛期双轨交易签约与历史选秀注入** | [TASK-AUDIT-OFFSEASON-AND-DRAFT-V1.yml](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/audit_tasks/TASK-AUDIT-OFFSEASON-AND-DRAFT-V1.yml) | 底层三不动基石保护（`0xF4 != 0` 且与基线相等、`0x88`、`0x90` 未损坏）、`0x072` 巅峰年龄位域保留低 4 位且 `PE-PS >= 4`、名册归属与真实交易/选秀账本 100% 吻合 | `06_execution` |

---

## 3. 标准七阶段闭环执行命令与退出判定

### 3.1 运行标准化冻结审核套件
```powershell
# 1. 静态证据审计（校验最新快照 DB + 报告 Markdown + REA 导出包，不依赖游戏进程）
python 08_Domain_Applications/Antigravity_GM_Engine/scripts/audit_workflow_deliverables.py --task all --season 2023_2024

# 2. 全量实机闭环审计（额外连接 NBA2K22.exe 实时内存验证 PlaybookID / GAMEPLAN / Intangibles / Tendencies / Training）
python 08_Domain_Applications/Antigravity_GM_Engine/scripts/audit_workflow_deliverables.py --task all --season 2023_2024 --live

# 3. 单独针对单队战术任务执行阶段四/七深度检查
python 08_Domain_Applications/Antigravity_GM_Engine/scripts/audit_workflow_deliverables.py --task tactical --season 2023_2024 --team NYK
```

### 3.2 审核结论映射（严格对齐 `01_os/01_workflow/07_测试执行/README.md`）
| 审核脚本退出码 | `review_verdict` | 含义与 Workflow 下一步动作 |
| :---: | :--- | :--- |
| **`0`** | `PASS` | 全部冻结断言通过，0 阻断项，允许进入 `closed` 并存档 Completion Pointer |
| **`0`** | `PASS_WITH_NON_BLOCKING_NOTES` | 0 阻断项，仅有建议性说明；可完成，备注随回执保留 |
| **`2`** | `FIX_REQUIRED` | 检测到实证缺陷（如首发重复、快照过旧、空间虚标、漏写 0 值）；**严禁完结**，自动生成 `upstream_invalidation` 清单退回对应上游阶段修复 |
| **`3`** | `REJECT` | 严重越界或底层锚点损坏（如 `0xF4 == 0`、`PlaybookID` 碰撞、PlayType 15 越界）；立即阻断执行与存盘 |

---

## 5. 2026-12-13 新增核心防退化阻塞门禁
- **`TEST-TT-05-CORE-SCORER-NOT-PURE-DEFENSIVE-TRAINING` (`blocker`)**：严禁 `C1/C2` 核心得分手被分配为纯防守训练模板 (`DEFENSIVE=3`)；
- **`TEST-SIM-05-CORE-TOUCHES-FLOOR` (`blocker`)**：严禁 `C1` 核心出现 `Touches < 85` 或 `Shot < 75` 的球权倒挂；
- **跨队同名球员 `team_id` 精确同步约束**：`apply_season3_intangibles.py` 与 `audit_workflow_deliverables.py` 双写校验必须按 `(team_id, player_name)` 精确匹配，杜绝同名跨队覆盖。

---

## 6. 2026-12-24 战术手册反同质化与知识库驱动强制验收门禁
- 任何 30 队年度战术任务必须同时基于仓库知识库（`play_pool_v1.json`、`native_plays_complete_catalog_v1.json`、`tactics_v1.json`、`system_cards_v1.json`）与本队当季真实阵容/球员信息生成；
- **硬性多样性指标**：`UNIQUE Regular-28 == 30/30`、`0` 对完全相同、`平均两两 Jaccard < 0.30`；未达标即判定战术任务失败，严禁沿用旧底板或以示例模板代替全联盟建模。
