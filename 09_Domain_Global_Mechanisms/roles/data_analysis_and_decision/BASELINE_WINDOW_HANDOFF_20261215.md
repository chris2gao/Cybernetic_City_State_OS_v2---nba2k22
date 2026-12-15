# 基线窗口交接包（数据分析与决策角色 · 2026-12-15）

> **用途**：供新开的基线窗口（`data_analysis_and_decision`）瞬间恢复完整世界线状态、V2.3 历史选秀与现役全维真实化规范、深度研究报告接入流程及当前分支/存档基线。
> **机制依据**：`01_os/03_mechanisms/context_management/prms/TASK_CONTINUITY.md`、`09_Domain_Global_Mechanisms/roles/data_analysis_and_decision/BOOTSTRAP_GUIDE.md`。

---

## 一、 当前工作台基线快照（2026-12-15）
- **仓库与分支**：`Cybernetic_City_State_OS_v2 - nba2k22` | 分支 `task/nba2k22-v2-full-dimensional-realism-rebalance`
- **当前游戏世界线与存档**：
  - 存档路径：`C:\nba2k22\saves\MyLEAGUE0005\`（`player_pool.sqlite` + `league_state.sqlite`）
  - 现代线赛季：`Season 4 (2024-2025_M04_FEB)`，30 队战术设计报告位于 `08_Domain_Applications/Antigravity_GM_Engine/docs/tactical_designs_2024_2025/`，全任务联合实机审核 **`PASS_WITH_NON_BLOCKING_NOTES`（`reject=0, blocker=0`）**。
  - 历史选秀线进度：**1984、1985、1986 届（共 112 名现役）及 1987 届选秀名单（60 槽位，含 22 名重点新秀）** 已于 2026-12-15 完成 **130 个槽位 10 维度全维审计与双端落盘**（实机 RAM 断言 `0` 异常，回执：`C:\nba2k22\exports\1984_1987_FULL_DIMENSIONAL_AUDIT_RECEIPT.json`）。
  - 下一待推进选秀年份：**1988 届及以后**（或下一赛季休赛期双轨交易/选秀）。

---

## 二、 新基线窗口必读离线上下文清单（按序加载）
1. **角色启动引导**：`09_Domain_Global_Mechanisms/roles/data_analysis_and_decision/BOOTSTRAP_GUIDE.md`
2. **离线上下文记忆总账（记忆单元 1~17）**：`09_Domain_Global_Mechanisms/roles/data_analysis_and_decision/OFFLINE_CONTEXT_MEMORY.md`
3. **当前状态账本（条目 1~18）**：`09_Domain_Global_Mechanisms/roles/data_analysis_and_decision/CURRENT_STATE.md`
4. **选秀真实化 V2.3 核心规范与协议**：
   - `08_Domain_Applications/Antigravity_GM_Engine/docs/100_HISTORICAL_DRAFT_REPORT_REALISM_AND_INJECTION_TASK_SOP.md`（基于真实化报告的六步端到端改造与内容注入任务规范）
   - `08_Domain_Applications/Antigravity_GM_Engine/docs/41_HISTORICAL_DRAFT_CLASS_NATIVE_EXECUTION_SOP.md`（第五节 V2.3 十维度工作流 + `2P%+FT%` 模型 + Subagent 分片规范）
   - `08_Domain_Applications/Antigravity_GM_Engine/docs/DRAFT_CLASS_NATIVE_INTERFACE_PROTOCOL_V1.md`（第 10 节所有防呆铁律 + `0x32E` / `0x130..0x36C` / `0x90` / `Mods/face*.iff`）
   - `08_Domain_Applications/Antigravity_GM_Engine/docs/HISTORICAL_DRAFT_DEEP_RESEARCH_PROMPT_TEMPLATE.md`（外部深度研究报告标准输入格式）
5. **现役与战术核心规范（按需加载）**：`Doc 26`（世界线规则）、`Doc 43 V2`（接口三大铁律）、`Doc 85`（99 项倾向）、`Doc 86`（训练）、`Doc 95`（`0x72` 巅峰年龄）、`Doc 97`（战术门禁）、`Doc 99`（冻结测试与独立审核）。

---

## 三、 核心工具与关键偏移速查（严禁猜测）
- **通用选秀注入器**：`08_Domain_Applications/Antigravity_GM_Engine/src/inject_draft_class_live.py --spec-path "C:\nba2k22\exports\<YEAR>_draft_enhancement_spec.json" --commit`
- **关键物理偏移（`STRIDE = 0x4F0`）**：
  - `0x000/0x028` 姓名、`0x058` 体重 (`float32`)、`0x06C` 面补（必先查 `E:\games\NBA 2K22\Mods\face*.iff`）
  - `0x072` 巅峰年龄 bitfield、`0x090` `APPEARANCEDATA` 指针（`+0x00` 身高、`+0x02` 臂展，单位 `0.1mm`）
  - `0x0F4` 唯一 UID（禁止为 0）、`0x0F9` 位置（`3=PF, 4=C` 禁 `GiantSlayer`）
  - `0x168..0x16A` 4 个战术类型与发起人、`0x179` 选秀年份（引擎值 `Year-1900`）
  - `0x32E` bit 7（3 bit）出手速度 `RELEASE_TIMING`（`0=极慢..4=极快`，禁保留 `0`）
  - `0x130..0x36C` 19 项跳投/上篮/扣篮/运球/背身 `motion_fields` + `0x380..0x41E` 159B 动作包
  - `0x441` 潜力（SQLite 掩码为 25，真值直读 RAM）、`0x4B9` `foul <= 45`、`0x4BB..0x4E2` 80 项等级徽章

---

## 四、 接收人类深度研究报告后的标准执行流水线
当人类发来《`<YEAR>` 年历史选秀深度研究报告》后，新基线窗口直接执行：
1. **实机采集**：读取 `NBA2K22.exe` RAM（`AddressCalibrator`）+ `player_pool.sqlite` 锁定目标年份新秀槽位（`0x179` & `CURRENT_TEAM==0`），并检索 `E:\games\NBA 2K22\Mods\face*.iff` 核对自定义面补。
2. **Subagent 分片校准**：启用 `research` subagent，**每个 subagent 负责 5–8 名球员，每次最多 5 并发**，结合研究报告与 `2P%+FT%` 模型完成 10 维度标定（若同步审计往届已入联盟球员，须读取最新 `docs/tactical_designs_<SEASON>/` 与 `season_totals`）。
3. **双端原子注入 + 独立 RAM 全量断言**：写入 `NBA2K22.exe` RAM（含 `0x90 APPEARANCEDATA`）与 `player_pool.sqlite`，独立回读断言 `0` 异常，保存回执至 `C:\nba2k22\exports\` 并提交推送 GitHub。
