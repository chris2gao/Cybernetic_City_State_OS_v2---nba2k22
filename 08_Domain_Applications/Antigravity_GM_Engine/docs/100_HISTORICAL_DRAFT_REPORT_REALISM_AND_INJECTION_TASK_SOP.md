# NBA 2K22 基于历史真实化报告的选秀名单改造与内容注入任务规范 (V1.0 / 对齐 V2.3)

> **文档标识 (Document ID)**: `SOP-HISTORICAL-DRAFT-REPORT-TO-NATIVE-INJECTION-V1`  
> **适用版本**: NBA 2K22 (Steam PC x64) | 引擎底层: `NBA2K22.exe`  
> **适用角色**: `data_analysis_and_decision`（数据分析与决策角色 / `decision_architecture`）主导建模与规格生成，配合内容注入执行完成闭环  
> **前置规范**:
> - [`HISTORICAL_DRAFT_DEEP_RESEARCH_PROMPT_TEMPLATE.md`](HISTORICAL_DRAFT_DEEP_RESEARCH_PROMPT_TEMPLATE.md)（真实化深度研究报告输入模板）
> - [`41_HISTORICAL_DRAFT_CLASS_NATIVE_EXECUTION_SOP.md`](41_HISTORICAL_DRAFT_CLASS_NATIVE_EXECUTION_SOP.md)（第五节 V2.3 十维度工作流与 `2P%+FT%` 模型）
> - [`DRAFT_CLASS_NATIVE_INTERFACE_PROTOCOL_V1.md`](DRAFT_CLASS_NATIVE_INTERFACE_PROTOCOL_V1.md)（底层内存偏移、三不动基石与防呆铁律）
> - [`95_PLAYER_PEAK_AGE_CALIBRATION_STANDARD_AND_SOP.md`](95_PLAYER_PEAK_AGE_CALIBRATION_STANDARD_AND_SOP.md)（`0x72` 巅峰年龄标定规范）
> - [`audit_tasks/TASK-AUDIT-OFFSEASON-AND-DRAFT-V1.yml`](audit_tasks/TASK-AUDIT-OFFSEASON-AND-DRAFT-V1.yml)（审核门禁）

---

## 一、 前置真实性审计与任务触发条件

> **强制前置审计门禁（2026-12-25 固化）**：执行任何年份选秀生成、数据库修改或实机内存写入前，必须先按 5 步完成权威真值核对与静默故障排查：
> 1. **权威真值先行**：所有偏移、位域、枚举与徽章键名必须追溯至 `world_data_prototype/player_detail_native_profile.json`、`config/state_io_native/player.json` 等实证 Schema；
> 2. **5 类高频静默故障排查**：双份结构只写一份、位域只写一半、旧默认路径残留、映射表错位/正则误判、规范互相冲突；
> 3. **先修根因再开工**：发现错漏先修引擎/门禁并同步勘误 SOP；
> 4. **双端端到端回读总检**：从实机 RAM + SQLite 逐项回读核验不变量，要求 `TOTAL FAILURES: 0`；
> 5. **闭环交付**：跑通校验/审计并按精确路径清单提交推送远端。

每当游戏进入休赛期选秀阶段（自第 2 赛季起按 1984–2021 顺序轮回），人类向本工作台提供当年《`<YEAR>` 年 NBA 选秀大会历史真实化深度研究报告》并下达改造指令（如“按真实化报告执行 `<YEAR>` 届选秀名单真实化与注入”）时，**本规范作为唯一端到端任务标准立即生效**。

本规范打通**“外部历史真实化报告 → 游戏实机与数据库采集 → 10 维度真实化建模 → 规格书静态门禁 → 双端内容注入 → 独立 RAM 全量断言与结案”**的完整闭环，确保后续年份在本工作台内稳定、可复现地以内容注入形式完成任务。

---

## 二、 输入报告与游戏数据源规范

### 2.1 上游输入：真实化深度研究报告
- **外部报告仓库路径**：优先检索 **`E:\games\nba2k\`**（完整 `.md` 档案仓），次选历史目录 `C:\nba2k22\draft_report\`；仓内可选留档路径：`08_Domain_Applications/Antigravity_GM_Engine/docs/draft_reports/<YEAR>_DRAFT_DEEP_RESEARCH_REPORT.md`。
- **纯选秀注入无需重采 `league_state.sqlite`**：仅修改当前未入联盟的选秀名单时，直接扫描实时 RAM 与 `player_pool.sqlite` 即可；仅在同步审计往届已入联盟老将时才需读取 `league_state.sqlite` 与最新赛季战术报告。
- **格式优先级与质量门禁**：优先使用 `.md` 格式；无 `.md` 时再使用 `.txt` 格式；若 `.txt` 存在信息缺失、乱码或结构不可解析，**必须先如实告知人类**（除 URL 外必须能完整理解报告正文）。
- **最低完整度门禁（Input Gate）**：
  1. 包含**全员总览索引表**（顺位、Basketball-Reference 标准英文全名、选中球队、主副位置、NBA 效力年数、身高/臂展/体重、巅峰年龄段、投射分级 `Tier S-A/B/C-D`、现代动作原型参考）；
  2. 覆盖**全部 NBA 职业生涯效力 $\ge 7$ 个赛季（含 7 年）的球员**，以及报告附列的重点乐透/国际遗珠；
  3. 每位重点球员须包含**身份体测、新秀/生涯/巅峰数据（含 `2P%` 与 `FT%` 及出手量）、时代校准投射评估（含真实出手速度）、技术球风、场上战术定位（`Is Play Initiator` + `Top 4 Play Types`）、现实动作原型参考**；
  4. **真实性边界**：缺失体测（如远古无官方臂展）须标明 `est.` 与估值依据；**严禁采信研究报告中任何猜测的 2K 内存偏移或游戏评分**。

### 2.2 本地游戏数据源（实机真相源）
1. **实时游戏内存**：`NBA2K22.exe` 进程（通过 `AddressCalibrator` 动态校准全局球员池基址，`STRIDE = 0x4F0`）；
2. **存档数据库**：`C:\nba2k22\saves\MyLEAGUE0005\player_pool.sqlite`（以及如需审计往届已入联盟球员，读取 `league_state.sqlite` 与最新活动赛季 `docs/tactical_designs_<SEASON>/`）；
3. **本地面补 Mod 目录**：`E:\games\NBA 2K22\Mods\face*.iff`；
4. **原生徽章字典**：`08_Domain_Applications/Antigravity_GM_Engine/world_data_prototype/player_detail_native_profile.json`。

---

## 三、 六步端到端标准化执行流水线

```mermaid
flowchart TD
    S1["Step 1: 报告核验 + 实机槽位/Mods/原型采集"] --> S2["Step 2: 60 槽位分层规划 (官方/重点/泥人纯净化)"]
    S2 --> S3["Step 3: Subagent 分片 10 维度真实化建模 (<=5 并发)"]
    S3 --> S4["Step 4: 主规格书生成与注入前静态门禁"]
    S4 --> S5["Step 5: 双端原子内容注入 (RAM + SQLite)"]
    S5 --> S6["Step 6: 独立 RAM 全量断言 + 回执落盘"]
```

### Step 1：输入核验与实机槽位 / 面补 / 原型采集
1. **锁定当届 60 个活动槽位（兼容第 2 赛季起动态空闲槽位）**：
   - **禁止硬编码 `Slot 590~649`**。必须同时读取 `NBA2K22.exe` RAM 与 `player_pool.sqlite`，以 `0x179 == (engine_draft_year - 1900)`、`CURRENT_TEAM (0x60) == 0` 及 `0xF4` 低 16 位连续递增序列精确锁定当届 60 个活动槽位；
   - 核对原生自带历史球星槽位（保留其原生姓名、面补、`0x88`/`0x90`/`0xF4`），并直读实机 RAM `0x441` 获取真实潜力（**严禁以 SQLite 隐私掩码值 `25` 当真值**）。
2. **检索本地面补 Mod**：
   - 扫描 `E:\games\NBA 2K22\Mods\face*.iff`，为每位待重构历史球员匹配真实存在的 `face_id`（如 `face0009.iff` → `face_id = 9`）；无自定义 Mod 且无官方历史面补时，记录缺口并选用最接近的可用面补或安全基准，严禁凭空编造未核验 ID。
3. **提取原型球员动作资产**：
   - 根据报告推荐的现代/名宿动作原型，从当前实机 RAM 或 `player_pool.sqlite` 中读取原型球员的 `0xE8`（`signature_id`）、`0x380..0x41E`（159 字节动作包）、`0x130..0x36C`（19 项投篮/上篮/扣篮/运球/背身 `motion_fields`）与 `0x4BB..0x4C4`（10 字节性格位域模板，按新秀定位裁剪 `AlphaDog`）。

### Step 2：60 槽位三层分类与安全基线规划
将当届 60 个槽位明确划分为三类（**严禁按历史顺位重排物理 `slot_id`**）：
1. **官方原生自带球星（Official Calibrated）**：保留原姓名、面补与 `0x88/0x90/0xF4`；允许修正错误主位置（`0x0F9`），并按 10 维度标定新秀期属性、潜力（`0x441`）、巅峰年龄（`0x72`）、现代三分、出手速度（`0x32E`）、倾向（`foul <= 45`）、战术定位（`0x168..0x16A`）与徽章。
2. **报告重点补齐历史新秀（Reconstructed from Mudman）**：从泥人槽位全量重构姓名（`0x000/0x028` UTF-16LE）、面补（`0x06C`）、身高与臂展（`0x90 APPEARANCEDATA +0x00/+0x02`，单位 `0.1mm` 且臂展 $\ge$ 身高）、体重（`0x058` float32 lbs）、动作原型与 19 项 `motion_fields`、以及完整 10 维度数值与按位清零后的徽章。
3. **其余普通/匿名泥人槽位（Purified Mudman）**：保留随身标识或标记 `is_mudman_purified: true`，强制完成基础纯净化防坏档处理：
   - `0x179` 对齐当届 `engine_draft_year`；
   - `0x4BB..0x4E2` 80 项等级徽章按位清零（禁止泥人残留胡乱紫/金徽章与内线 `GiantSlayer`）；
   - `0x4B9 foul <= 45`；
   - `0x32E bit 7 RELEASE_TIMING >= 1`（严禁保留 `0 极慢`）；
   - `0x72` 巅峰年龄至少保障 `24..30`（防止早衰坏档）。

### Step 3：Subagent 分片 10 维度真实化建模（含往届老将同步审计）
1. **Subagent 调度纪律**：
   - 若待标定重点球员超过 8 人，启用 `research` subagent 分片标定；
   - **每个 subagent 负责 5–8 名球员，每次最多同时运行 5 个并发 subagent**；批次完成后统一回收校验再发下一批。
2. **10 维度强制标定标准**（逐项对照 `Doc 41` 第五节）：
   - **三维体测**：`height_cm`、`wingspan_cm`（`wingspan >= height`）、`weight_lbs`；
   - **动作与出手速度**：完整克隆原型 `0x380..0x41E` + `0x130..0x36C`（19 项 `motion_fields`），`RELEASE_TIMING`（`0x32E` bit 7）禁 `0`（快射手 `3~4`，标准 `2`，重型内线 `1~2`）；
   - **巅峰年龄 (`0x72`)**：严格遵循 `Doc 95`，`21 <= peak_start < peak_end <= 42` 且 `peak_end - peak_start >= 4`，写入时保留低 4 位 (`& 0x000F`)；
   - **现代 `2P% + FT%` 三分比值门槛**：按 `Doc 41 §5.2`（`Tier S/A` / `Tier B` / `Tier C/D`）联动标定 `three_point`、`shot_three`、`RELEASE_TIMING` 与投射徽章；
   - **能力/潜力与犯规锁**：潜力仅写 `0x441`（**严禁写 `0xEB`**），全员 `foul <= 45`，核心球星与角色新秀保持清晰的 `Shot` / `Touches` / `Initiator` 梯度；
   - **徽章红线**：按位清零后写入，**`PF/C (pos in 3,4)` 严禁挂载 `GiantSlayer`**，低扣篮后卫严禁挂载 `Posterizer`/`LimitlessTakeoff`，禁滥用 `AlphaDog`。
3. **往届已入联盟球员同步审计（若本次任务包含往届老将回溯）**：
   - 必须读取最新活动赛季单队战术设计报告（`docs/tactical_designs_<SEASON>/`）与 `season_totals`，联合修正其角色定位、徽章成长锁死、巅峰年龄与身体/动作参数。

### Step 4：主规格书生成、Schema 强契约与注入前静态门禁
将全部 60 槽位组装为统一主规格书（同时保存至外部执行区与仓内档案）：
- **主规格书路径**：`C:\nba2k22\exports\<YEAR>_draft_enhancement_spec.json`
- **仓内备份路径**：`08_Domain_Applications/Antigravity_GM_Engine/database/draft_classes/<YEAR>_draft_enhancement_spec.json`（已通过 `08_Domain_Applications/Antigravity_GM_Engine/.gitignore` 白名单 `!database/draft_classes/*_draft_enhancement_spec.json` 纳入 Git 版本管理，**必须随结案一并提交推送**）。

#### 4.1 统一主规格书 Schema 强契约（禁止自创或漏写字段）
- **顶层必填字段**：
  - `protocol_version`（`"V2.3"`）、`draft_year`（int）、`engine_draft_year_0x179`（int，如 `2028`）、`target_career`（string）
  - `total_slots`（`60`）、`official_count`、`reconstructed_count`、`purified_mudman_count`（三者之和 == `total_slots`）
  - `f4_lo16_range`（`["0xXXXX", "0xYYYY"]`，禁止混用 `f4_lo_range` 替代）
  - `prospects`（长度 == `total_slots` 的数组）
- **单人必填字段**：
  - **全员通用**：`slot_id`、`is_official`、`is_mudman_purified`（泥人 `true`）、`first_name`、`last_name`、`full_name`、`face_id`、`orig_face_id`、`orig_f4_hex`、`position`、`position_name`、`draft_year`、`draft_year_engine_slot`、`peak_start`、`peak_end`、`potential`、`release_timing`、`tendencies`、`badges`。
  - **非泥人（官方 + 重构）**：`height_cm`、`wingspan_cm`、`weight_lbs`、`tactical_playbook`（`is_play_initiator` + 2–4 个 `0..14` 的 `play_types`）、**完整 33 项 `attributes`**（**严禁漏写 `intangibles (0x440)`**，其余键严格对齐 `inject_draft_class_live.py` `ATTR_OFFSETS`）、**完整 29 项 `tendencies`**（严格对齐 `TEND_OFFSETS`）。
  - **重点重构球员额外必填**：`proto_name`、`signature_id`、`animation_block_hex`（159 字节 / 318 hex 字符）、`personality_hex`（10 字节 / 20 hex 字符）、**完整 19 项 `motion_fields`**（对齐 `MOTION_FIELD_DEFS`）。

#### 4.2 注入前静态门禁断言（任一失败即阻断注入）
1. `len(prospects) == 60`（或与当届实机扫描槽位数完全一致），且 `slot_id` 唯一无重复；
2. 顶层 `official_count + reconstructed_count + purified_mudman_count == total_slots`，且含 `f4_lo16_range`；
3. 所有非泥人球员具备完整 **33 项 `attributes`** 与 **29 项 `tendencies`**；所有重构球员具备完整 **19 项 `motion_fields`**、`signature_id`、`animation_block_hex`、`personality_hex`；
4. 所有重点重构球员均具备合法 `first_name`、`last_name`、`face_id`、`height_cm`、`wingspan_cm`（`>= height_cm`）、`weight_lbs`；
5. 全员 `0 <= play_type <= 14`（无 `15`）、`foul <= 45`、`release_timing in 1..4`、`21 <= peak_start < peak_end <= 42` 且 **`peak_end - peak_start >= 4`**；
6. 所有 `position in (3, 4)` 的内线球员 `badges` 中不含 `GiantSlayer`；
7. **权威徽章名校验（0 未知）**：对照 `world_data_prototype/player_detail_native_profile.json`（`99` 项真值键，`80 LEVEL` + `19 BOOLEAN`），禁止出现旧/错拼徽章名：
   - **真值键名**：`HotSpotHunter`（非 `HotZoneHunter`）、`PostDropStepper`（非 `Dropstepper`）、`Downhill`（非 `FastbreakFinisher`）、`ChasedownArtist`（非 `ChaseDownArtist`）、`PutbackArtist`（非 `PutbackBoss`）、`Pogostick`（非 `PogoStick`）。

### Step 5：双端原子内容注入（`NBA2K22.exe` RAM + `player_pool.sqlite`）
1. **环境检查**：确认 `NBA2K22.exe` 运行中且停留在 MyLEAGUE 主界面或日历界面（未打开选秀编辑弹窗）；确认 `C:\nba2k22\saves\MyLEAGUE0005\player_pool.sqlite` 路径就绪。
2. **一键执行注入（v2.3 全内置引擎，零 scratch 依赖）**：
   ```powershell
   python 08_Domain_Applications/Antigravity_GM_Engine/src/inject_draft_class_live.py `
     --spec-path "C:\nba2k22\exports\<YEAR>_draft_enhancement_spec.json" `
     --db-path "C:\nba2k22\saves\MyLEAGUE0005\player_pool.sqlite" `
     --commit
   ```
3. **v2.3 引擎已内置全维能力（2026-12-25 审计加固完成）**：
   - 动态校准失败即 fail-closed 中止（已移除硬编码 `0x7FF4E6DFB2E8` 与旧 1984 默认路径）；
   - 已移除危险废弃常量 `OFF_POTENTIAL=0x0EB`；
   - `weight_lbs (0x58)` 对官方球星与重构新秀均统一写入；
   - 已内置 **19 项 `motion_fields` (`0x130..0x36C`) 位域读写与回读断言**；
   - 已内置徽章正向别名映射、未知徽章显式告警、以及 `PF/C (pos in 3,4)` 自动剔除 `GiantSlayer`；
   - 任何 CAS 回读 mismatch 均抛异常返回非 0 退出码（`TOTAL FAILURES: 0` 方可放行）。

### Step 6：独立实机 RAM 全量断言与收尾归档
注入完成后，必须运行**独立的实机 RAM 全量回读断言**（严禁仅凭注入脚本自身打印的“成功”结案），核验全部 60 个槽位：
1. `0x179` 年份 == `engine_draft_year`；
2. **三不动基石**：`0xF4 != 0` 且与注入前一致、`0x88` 与 `0x90` 指针完好未篡改；
3. `0x90 APPEARANCEDATA` 身高/臂展与 `0x58` 体重回读一致；
4. `0x72` 巅峰年龄与规格书一致且低 4 位未损；
5. `0x4B9 foul <= 45`；
6. `0x32E bit 7 RELEASE_TIMING > 0`；
7. `position in (3, 4)` 球员 `GiantSlayer == 0`；
8. 重点重构球员姓名、面补、`0x380..0x41E`、19 项 `motion_fields` 与 80 项等级徽章字典 100% 匹配。

断言 **`0` 异常**后：
- 输出正式回执至 `C:\nba2k22\exports\<YEAR>_DRAFT_BATCH_MOD_RECEIPT.json`；
- 按需运行 `scripts/audit_workflow_deliverables.py --task offseason_draft --season <SEASON> --live` 对齐审核门禁；
- 更新 `09_Domain_Global_Mechanisms/roles/data_analysis_and_decision/CURRENT_STATE.md`，连同 `08_Domain_Applications/Antigravity_GM_Engine/database/draft_classes/<YEAR>_draft_enhancement_spec.json`（精确路径清单，**严禁 `git add .`**）提交并推送至远端工作分支，提示人类在游戏内保存 `MyLEAGUE0005` 存档。

---

## 四、 标准任务完成回执模板 (`DRAFT_REALISM_INJECTION_RECEIPT`)

每次完成年份选秀真实化改造与内容注入后，向人类输出以下精简实测回执：

```text
DRAFT_REALISM_INJECTION_RECEIPT
target_draft_year: <YEAR> (engine_0x179: <ENGINE_YEAR>)
source_report: <报告路径或来源>
spec_path: C:\nba2k22\exports\<YEAR>_draft_enhancement_spec.json
receipt_path: C:\nba2k22\exports\<YEAR>_DRAFT_BATCH_MOD_RECEIPT.json
slots_breakdown: official=<N>, reconstructed=<N>, purified_mudman=<N>, total=60
live_ram_assertions:
  - anchors_0x88_0x90_0xF4: PASS (0 drift)
  - draft_year_0x179: PASS (60/60)
  - peak_age_0x72: PASS (60/60)
  - release_timing_gt_0: PASS (60/60)
  - foul_le_45: PASS (60/60)
  - pfc_no_giantslayer: PASS (0 violations)
  - biometrics_and_motions: PASS
sqlite_sync: COMMITTED (backup: <bak_path>)
mismatches: 0
next_action: 请在游戏内保存 MyLEAGUE0005 存档固化本次选秀名单。
```

---

## 五、 已保存年份快速恢复与动态槽位重映射规则

已入库归档的 `<YEAR>_draft_enhancement_spec.json`（现覆盖 `1984`–`1993`）可在任意设备通过 `git pull` 获取。当游戏内重新加载某年份官方选秀名单时：
1. **禁止直接按旧 `slot_id` 盲写**（2K22 每次加载官方名单均可能重新分配动态 `slot_id` 与 `f4_lo16` 区间）；
2. **标准重映射规则**：先扫描实机目标年份的 60 个活动槽位，将已存规格书中的**官方球员按姓名匹配**到新槽位、**重构新秀与纯净化泥人按泥人槽位顺序匹配**到新槽位，并**保留每个新槽位自身的 `0x88` / `0x90` / `0xF4` 锚点**；
3. 生成临时重映射规格书后，直接调用 `inject_draft_class_live.py v2.3 --commit` 完成双端注入与 60/60 独立 CAS 断言。
