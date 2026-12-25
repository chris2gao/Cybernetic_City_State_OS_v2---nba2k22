# NBA 2K22 休赛期双轨历史线与选秀归位 · 离线基线上下文 (Offline Context)

> **文档性质**: City-State OS 任务连续性耐久交接上下文（依据 `os-task-continuity` / `TASK_CONTINUITY.md` 建立；本仓库未部署独立 PRMS 状态仓，采用 GitHub 可读回档案作为权威 `recovery_source`）  
> **岗位定位**: `execution` / `data_analysis_and_decision`（NBA 2K22 休赛期双轨历史线交易、自由球员强制签约、新秀真实化归位与 30 队名册审计基线窗口）  
> **最后更新**: 2026-12-25

---

## 1. 恢复源与版本基线 (Recovery Source & Exact SHA)

- **Repository**: `https://github.com/chris2gao/Cybernetic_City_State_OS_v2---nba2k22.git` (`origin`)
- **Working Branch**: `task/nba2k22-v2-full-dimensional-realism-rebalance`
- **Base Commit SHA (40-char)**: `6498b713df1fc5369c9f77fd40d2a47aa4c9658a` *(已完成 2026–27 现代线收官与 1989–90 纪元线 + 1989 届选秀 + 自由球员补漏)*
- **Target Save**: `C:\nba2k22\saves\MyLEAGUE0005\` (`league_state.sqlite`、`player_pool.sqlite`)
- **Core Rule & SOP References**:
  - `AGENTS.md` / `AGENT_WORKING_DISCIPLINE.md`
  - `08_Domain_Applications/Antigravity_GM_Engine/docs/26_GAMEPLAY_ROLES_AND_WORLDLINE_RULES.md`
  - `08_Domain_Applications/Antigravity_GM_Engine/docs/HISTORICAL_OFFSEASON_DUAL_TIMELINE_SOP_V1.md`
  - `08_Domain_Applications/Antigravity_GM_Engine/docs/44_NATIVE_TRADE_INTERFACE_PROTOCOL_V2.md`
  - `08_Domain_Applications/Antigravity_GM_Engine/docs/45_NATIVE_SIGNING_INTERFACE_PROTOCOL_V2.md`

---

## 2. 玩家已审定核心世界规则与决策原话 (Human Decision Refs)

1. **双轨历史线定义（2026-11-24 玩家明确确立）**：
   - **纪元历史线（Era Historical Timeline）**：仅调整从 **1984 届选秀**开始进入 NBA 的球员（84、85、86、87 …… 直至 2021 届）。第 1 赛季休赛期对齐 1984–85 赛季，第 2 赛季休赛期对齐 1985–86 赛季，第 3 赛季休赛期对齐 1986–87 赛季，以此类推逐年推进。
   - **现代历史线（Modern Historical Timeline）**：覆盖 2021–22 赛季游戏初始阵容名单中的现役球员（严格排除 1984 届及以后选秀产生的球员）。**已于 2026-12-15 休赛期完成截至 2026 年（2025–26 完整赛季）的最后一次全量调整并正式收官！** 后续不再对现代线做跨年调整。
2. **休赛期交易与签约执行规则**：
   - **在约球员**：通过 REA Native `TRADE_EXECUTE_AGREED_PACKAGE`（`trade.process`）跨队过户，**保留原合同不修改**；去掉选秀权与现金（除非游戏强制要求双向资产）。
   - **自由球员**：通过 REA Native `sign.process`（RVA `0x12BDE70`）直接 `Status=6 ACCEPTED -> 8 SIGNED` 强制签约同意生效；**合同年限按真实历史设定，薪资对标游戏内同能力、同年龄、同位置球员**。
   - **库外球员与超编名额**：游戏中不存在的球员直接跳过不补建；休赛期超 15 人名额由游戏 AI 在新赛季自动裁剪（若在常规赛/揭幕日遇 15 人上限拦截，使用原生 `team.waive` `0x12d4530` 清理退役/龙套填充物，**严禁裸改内存名册数组**）。
   - **新赛季阵容冻结**：一旦进入新赛季，全联盟阵容绝对冻结（仅允许游戏原生 AI 自主签约自由球员）。
   - **30 队逐队核对铁律（2026-12-18 玩家明确固定）**：以后所有时间线任务，必须**先按历史线和现代线逐队检查 30 支球队各自真实拥有的球员**（对照 Basketball-Reference / 官方名册与游戏当前 30 队实机名册），形成完整差异清单后，再执行交易、签约与清理；严禁仅凭零散交易新闻摘要或仅查自由球员池就批量执行。
3. **特殊历史事件裁决记录**：
   - **帕特里克·尤因 (Patrick Ewing)**：已于 1985–86 休赛期采用选项 A 从经典池 Slot 1168（`pool_slot=1167`，Face `940`）导入并完成真实新秀能力/徽章/倾向/巅峰年龄（24–35）/新秀合同重构，入驻 NYK。**2026-12-18 事故与修复**：跨入 `2026-2027_M01_NOV` 时，引擎自动生成分配器在 `1165..1170` 区段生成连续 UID `36570..36575` 龙套，将 `pool_slot=1167` 原地覆写为 `Arthur Watkins`（`uid16=36572`，`0x60/0x80=0x0`）；已从 `2025-2026_M09_FREE_AGENCY` 完整 `raw_struct`（1,264 字节）还原回 NYK `roster_slot=3` 并字节级回读通过（合同剩 1 年 / `$10,500,000`）。**下次休赛期务必用原生 `sign.process` 给尤因正规续约**。
   - **阿维达斯·萨博尼斯 (Arvydas Sabonis)**：已确认保留 POR 既有 `uid=33999` 唯一实例，SAC 1986 选秀重复实例 `uid=34499` 已通过原生 `team.waive` 永久清理。
   - **比尔·温宁顿 (Bill Wennington)**：保留 DAL 既有 `uid=33899` 唯一实例。

---

## 3. 已完成历史进度与审计回执索引 (Progress & Receipts)

| 节点 | 覆盖内容 | 执行结果 | 归档回执路径 |
| :--- | :--- | :---: | :--- |
| **2022–23 休赛期** | 现代线 23–24 全季 + 纪元线 85–86（含尤因重构、欧文/武切维奇等纠偏） | **100% 通过** | `database/offseason/20261128_dual_timeline_execution/` / `docs/HISTORICAL_OFFSEASON_DUAL_TIMELINE_EXECUTION_REPORT_2022_2023.md` |
| **2024–25 揭幕日** | 现代线 24–25 全季 + 纪元线 86–87（52 裁员 + 114 交易 + 65 签约，179/179 核验） | **100% 通过** | `database/offseason/20261207_dual_timeline_2024_25_execution/` / `docs/HISTORICAL_OFFSEASON_DUAL_TIMELINE_EXECUTION_REPORT_2024_2025.md` |
| **2025 休赛期** | **现代线截至 2026 年收官调整**（98 签约 + 38 交易 = 207/207）+ **纪元 1984–86 届全核验**（72/72）+ **1987 届新秀真实归位**（9 签约 + 13 交易 = 22/22） | **100% 通过** | `database/offseason/20261215_dual_timeline_2025_26_execution/` / `docs/HISTORICAL_OFFSEASON_DUAL_TIMELINE_EXECUTION_REPORT_2025_2026.md` |
| **2026–27 休赛期** | **88–89 纪元线 + 1988 届选秀 + 26–27 现代线最终收官**（含 30 队逐队核对固化与波尔津吉斯/字母哥/巴特勒/普尔等纠偏） | **100% 通过** | Commit `bb12c3a1` / `1f0bea50` |
| **2026–27 自由球员期（当前）** | **89–90 纪元线 + 1989 届选秀 + FA 补漏**（含尤因/肯尼·约翰逊等 FA 归位与 30 队逐队核对） | **100% 通过** | Commit `6498b713` |

---

## 4. 已验证 REA Native 技术能力与关键避坑 (Verified Capabilities & Pitfalls)

1. **原生交易 (`TRADE_EXECUTE_AGREED_PACKAGE`)**：
   - 入口：`08_Domain_Applications/Antigravity_GM_Engine/research/rea_native_control/facade.py` (`NativeControlFacade`)，底层调用 `trade.add_player` + `trade.context` (`0xbaa7e0`) + `trade.process` (`0x12E93B0`)。
   - **强制约束**：`players_a` / `players_b` 必须传入 **16 位无符号整数 `uid16`**（`mem.read_uint16(p + 0xF4)`，范围 `0 <= uid < 65535`），严禁传 32 位 UID。
   - **容量调度**：若目标球队满 15 人，常规赛期间需先调度送出球员或用双向互换，避免触发拒绝。
2. **原生强制签约 (`sign.process`)**：
   - RVA：`0x12BDE70`，签名：`int(proposal_ptr, ptr(0), 0, 0x6fea8977, 0x72a)`。
   - 44 字节 `proposal` 打包：`uint16 player_id` (`0`), `uint16 team_id` (`2`), `uint32 wage0` (`4`), `uint32[6] wages` (`8..31`), `uint32 flags = (3<<8) | (ntc<<12) | (6<<18) | (2<<22) | (opt<<28)` (`32`), `uint32 years_word = (years<<8)` (`40`)。
   - 成功判据：调用后 `(proposal.add(32).readU32() >>> 18) & 0xF === 8`（`SIGNED`）。**实测在休赛期与常规赛揭幕日均可用。**
3. **原生裁员 (`team.waive`)**：
   - RVA：`0x12d4530`，签名：`void(team_ptr, player_ptr, 0, 1, 0, 0, 0xfdd9cef7, 0x2b5)`。
   - **血泪教训（禁止裸写）**：**绝对禁止**直接修改球队名册指针数组 `0x00..0xC8` 与 `0xCB1` 来删人，否则会残留内部轮换/先发悬空指针，导致后续 `trade.process` 触发 `access violation` 闪退！必须使用原生 `team.waive`。
4. **底层三不动基石**：任何球员结构修改必须严格保护 `0x88` (HeadMorph)、`0x90` (Appearance)、`0xF4` (UniqueId)。
5. **动态基址校准**：每次重启游戏 PID 均会变化，必须先通过 `AddressCalibrator`（`08_Domain_Applications/Antigravity_GM_Engine/src/address_calibrator.py`）实时校准 `PlayerPool` 与 `Teams` 基址，并在批处理后通过 `GameMemory` 回读校验。
6. **UID 漂移与硬编码阈值陷阱**：禁止使用 `uid >= 17600`、`uid >= 32841` 等静态阈值筛选纪元球员或自由球员（例如 `Patrick Ewing` 在 `2026-2027` 中已映射为经典池 `uid=1774`）；必须以真实名册 + `player_name` + `cyberface_id` + 动态 `uid16` 定位。

---

## 5. 当前状态与后续任务入口 (Current State & Next Steps)

- **当前游戏进度**：已完成 `2026-2027_M09_FREE_AGENCY` 的 **26–27 现代线最终收官**、**89–90 纪元线交易与签约**及 **1989 届新秀归位**。
- **后续工作重点**：
  1. **现代历史线已正式收官**（截至 2026–27 赛季全部调整完毕，后续仅执行纪元历史线，现代线保持冻结不再跨年调整）；
  2. **纪元历史线持续推进**：下一休赛期将迎来 **1990–91 纪元线与 1990 届选秀**，以及往后 1991→2021 届逐年推进；
  3. **常规校验工具**：每次休赛期任务前先以只读模式检查最新 `C:\nba2k22\saves\MyLEAGUE0005\league_state.sqlite`、`player_pool.sqlite` 与当前 `NBA2K22.exe` 实机内存名册/自由球员池，严格执行 **30 队逐队核对** 生成规划清单，调用 REA Native V2 批量执行后运行 `scripts/audit_workflow_deliverables.py --task offseason_draft --season <SEASON> --live` 并 `git commit && git push`。
