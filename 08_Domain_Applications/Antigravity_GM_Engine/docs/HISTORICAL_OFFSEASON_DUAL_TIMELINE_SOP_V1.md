# NBA 2K22 休赛期双轨历史线交易与强制签约标准化作业规范 (SOP v1.0)
# (Historical Offseason Dual-Timeline Transaction & Signing SOP v1.0)

> **文档标识**: `SOP-OFFSEASON-DUAL-TIMELINE-V1.0`  
> **适用角色**: `data_analysis_and_decision` (数据分析与决策角色) & `role-developer` (REA Native 执行)  
> **上位规范**: [26_GAMEPLAY_ROLES_AND_WORLDLINE_RULES.md](26_GAMEPLAY_ROLES_AND_WORLDLINE_RULES.md) | [44_NATIVE_TRADE_INTERFACE_PROTOCOL_V2.md](44_NATIVE_TRADE_INTERFACE_PROTOCOL_V2.md) | [45_NATIVE_SIGNING_INTERFACE_PROTOCOL_V2.md](45_NATIVE_SIGNING_INTERFACE_PROTOCOL_V2.md)

---

## 一、 双轨时间轴与职责边界定义

1. **现代历史线（Modern Historical Timeline）**
   - **对象**：2021-22 赛季游戏初始阵容名单包含的所有球员（**严格排除 1984 届及以后选秀产生的球员**）。
   - **时间窗口**：在每个休赛期，提前完成**下一年完整赛季结束前**（含选秀夜、自由市场、赛季中交易截止日至季后赛结束）真实历史发生的全部交易与自由球员签约。
   - **终点**：**至 2027 年休赛期正式结束**。
2. **纪元历史线（Era Historical Timeline）**
   - **对象**：仅调整从 **1984 届选秀**开始进入 NBA 的球员（后续每年依次为 85、86 …… 至 2021 届）。
   - **时间窗口**：以 1984 届新秀入盟第一年为 **1984-85 赛季**。第 1 赛季结束休赛期完成 **1984-85 赛季结束前**的全部交易与归属（含首届新秀母队归位）；第 2 赛季结束休赛期完成 **1985-86 赛季结束前**的全部交易与归属，以此类推逐年推进。

---

## 二、 休赛期标准作业五步流程 (5-Step SOP)

### Step 1：只读采集快照盘点（无需人工贴概要）
* 玩家完成休赛期采集并告知存档名（如 `MyLEAGUE0005`）及当前赛季编号；
* 模型通过只读 URI (`mode=ro`) 连接 `C:\nba2k22\saves\<SAVE_ID>\league_state.sqlite` 与 `player_pool.sqlite`，自动分离：
  1. **在约球员池**（`player_monthly_stats` + `player_source_details` 的 `raw_struct` 偏移 `0xF4` 提取 `native_player_id`）；
  2. **自由球员池**（对比上赛季名单及实机 `sign.fa_available_pool` 扫描结果）；
  3. **纪元选秀球员池**（按 `draft_year >= 1984` 识别）。

### Step 2：双轨整季真实变动对齐与分流（30 队逐队全量核对铁律 — 2026-12-18 玩家裁决固化）
* **30 队逐队核对铁律（禁止仅靠零散交易新闻摘要）**：
  * 执行任何历史线或现代线时间线任务时，**严禁只搜宽泛交易新闻或只盯自由球员池**；
  * 必须**先将游戏当前 30 支球队的现役名册逐队列出，再按历史线（该赛季真实 30 队名册）与现代线（当前真实 30 队官方/Basketball-Reference 名册）逐队逐人核对每支球队实际拥有的球员**，形成完整 30 队差异矩阵（需转出、需转入、需签入、需裁除）并交叉核验后，再统一生成交易与签约规格书。
* **严禁硬编码 UID 阈值过滤（2026-12-25 审计固化）**：
  * **绝对禁止**使用 `uid >= 17600`、`uid >= 32841` 等静态数值门槛来判定“纪元/历史球员”或过滤自由球员池（例如 `Patrick Ewing` 在 `2026-2027` 快照中曾出现经典池 `uid=1774`）；
  * 必须以**历史名册 / 30 队逐队清单 + 规范化姓名 + 面补 ID (`cyberface_id`)** 识别目标球员，并在每次执行前动态读取其当前实机 `uid16`（`0xF4` uint16）。
* **库外球员**：当前游戏库中不存在的球员直接跳过不补建；
* **离队球员**：保持原样，不专门下放或裁员（超 15 人名额由新赛季游戏 AI 自动裁剪）；
* **分流规则**：
  * **在约球员（非 FA）**：走交易通道（`TRADE_EXECUTE_AGREED_PACKAGE`），**保留原合同不修改**；
  * **自由球员（FA）**：走强制签约通道（`sign.process` RVA `0x12BDE70`），合同金额**对标游戏内同能力、同年龄、同位置球员**，合同年限按真实历史时间线设定；
  * **选秀权**：默认清空选秀权与现金；仅当游戏强制要求双向资产时，才用次轮签配平。

### Step 3：生成 REA Native V2 标准化规格书
* 在仓库耐久归档目录 `08_Domain_Applications/Antigravity_GM_Engine/database/offseason/<YYYYMMDD>_offseason_dual_timeline_execution/` 生成（如需本地临时导出可另存副本，但规格书与回执以仓库内该目录为唯一真值）：
  * `<SEASON>_offseason_trade_spec.json`（`SPEC-NATIVE-TRADE-V2.0`）
  * `<SEASON>_offseason_signing_spec.json`（`SPEC-NATIVE-SIGNING-V2.0`）

### Step 4：REA Native 实机执行（零裸写）
1. **交易批量执行**：调用 `TRADE_EXECUTE_AGREED_PACKAGE`（`AGREED_DIRECT_PROCESS`）完成全部在约球员跨队过户；
2. **自由球员强制成交**：在游戏 `FA_SIGNING` (`Period == 22`) 阶段，通过 `sign.process(proposal, ptr(0), 0, 0x6fea8977, 0x72a)`（`Status=6 ACCEPTED -> 8 SIGNED`）一次性批量完成自由球员强制签约落袋。

### Step 5：全联盟 30 队实机名册回读验收与跨赛季槽位覆写守卫
* 调用 `team.by_id` (`0xF40EB0`) / `READ_TEAM_ROSTER_BASIC` 一次性回读全部 30 支球队现役名册；
* 输出 `TRADE_EXECUTION_RECEIPT.json` 与 `SIGNING_EXECUTION_RECEIPT.json`，确认核心球员 100% 归位后交付玩家检查并存盘，准备进入新赛季；
* **跨赛季槽位覆写自动守卫（2026-12-18 尤因 `slot 1167` 覆写事故固化）**：
  * **严禁经典池/空槽位裸写登记**：未来引入或恢复经典池缺失球员时，严禁直接裸写内存并手工修改名册人数计数；必须通过游戏原生 `sign.process` / `team.waive` 通道登记合同与归属，以免引擎跨赛季分配器把该槽位当成可回收空槽覆写；
  * **每次 `M09_FREE_AGENCY -> M01_NOV` 采集后必跑 `pool_slot` diff**：对比前后两份快照中同一 `pool_slot` 的 `(player_name, face_id, birth_date)`，一旦发现“同槽位换人”（如 `Patrick Ewing` → `Arthur Watkins`）或 `0x60/0x80` 队指针归零撞车，立即报警拦截并排查还原；
  * **临期手工导入球员优先正规续签**：凡历史上曾通过手工导入的球员（如 `Patrick Ewing`，`pool_slot=1167`），在合同仅剩 1 年时须在下一休赛期（`M09_FREE_AGENCY`）优先使用原生 `sign.process` 正规续约登记。
