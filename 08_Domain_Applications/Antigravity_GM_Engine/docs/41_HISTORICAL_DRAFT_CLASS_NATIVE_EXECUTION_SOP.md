# NBA 2K22 历史选秀名单 REA Native 批量注入标准作业程序 (SOP v2.2)
# (Historical Draft Class REA Native Batch Execution Standard Operating Procedure v2.2)

> **文档标识 (Document ID)**: `SOP-DRAFT-CLASS-NATIVE-EXECUTION-V2.2`  
> **适用版本**: NBA 2K22 (Steam PC x64) | 引擎底层: `NBA2K22.exe`  
> **适用任务**: 当人类发出指令 **“执行选秀任务”** 或 **“执行某年份历史选秀名单注入/真实化”** 时，无条件无阻碍触发本 SOP。  
> **关联协议**: [`SPEC-DRAFT-CLASS-NATIVE-MOD-V2.2`](file:///C:/nba2k22/exports/DRAFT_CLASS_NATIVE_INTERFACE_PROTOCOL_V1.md)  
> **规划与决策角色**: `role-planner` / `data_analysis_and_decision` (数据分析、真实化建模与差分规格制定)  
> **执行与核验角色**: `role-developer` / `batch_executor` (REA Native / 内存直写与 CAS 回读校验)  
> **核心工具链**: [`inject_draft_class_live.py`](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/src/inject_draft_class_live.py)  

---

## 一、 任务触发与业务范围 (Trigger & Scope)

### 1.1 休赛期周期性触发规则
自**第二个赛季开始**，每逢休赛期会产生并加载官方该年份的历史新秀名单（从 1984 届起依次轮回至 2021 届）：
- **核心双支柱业务**：
  1. **缺失传奇精准补齐与身份注入**：补齐官方缺失的真实历史球员（如巴克利、鲍韦、雷吉·米勒等），精准映射原生泥人槽位并全量注入真实姓名、官方真实面补、`0x179` 选秀年份、真实位置、体型契合动作包与纯净化等级徽章；
  2. **$\ge 7$ 年老将/球星全维新秀真实化**：对名单上所有在 NBA 效力 7 年及以上（含 7 年）的球星（包括官方自带球星与重构传奇），**解除官方球星纯只读锁定**，执行新秀时期客观全维数据真实化校准（攻防属性、新时代架空三分、成长潜力、99 项倾向、徽章、战术发起权与战术类型）；
- **该任务必须在休赛期选秀大会前完全交付并注入**，确保休赛期选秀大会各队 AI 选拔出具备真实历史成色与战术空间的完整阵容。

### 1.2 执行指令与响应
当用户在对话中下达类似以下自然语言指令时：
> *“执行选秀任务”*  
> *“执行 1984（或 1996、2003 等）选秀名单批量注入”*  
> *“执行选秀名单真实化任务”*  
> *“把选秀规格书写入实机与数据库”*  

**执行模型（Execution Model）无需反复质询或重新逆向，直接按照以下标准化流程流水线执行。**

---

## 二、 施工纪律与五大防错铁律 (Constitutional Boundaries)

在注入任何数据前，必须严格遵守以下五大宪法防错铁律：

### 1. 选秀池活动槽位寻址绝对准则 (Active Draft Pool vs. Vault)
- **目标物理槽位**：必须且只能定位在 MyLEAGUE 活动选秀池数组的 **`Slot 590 ~ 649`（共 60 槽位）**；
- **名宿底库禁区**：严禁写入 `Slot 3190 ~ 3250`（该段为 2K22 原生只读名宿模板，并非游戏当前活动的选秀池）。

### 2. 选秀年份物理偏移量绝对校验守则 (`0x179` Hard Rule)
- 选秀年份结构体偏移量必须且只能使用 **`0x179`**（单字节 `uint8`，值为 `年份 - 1900`，如 1984 年写入 `84`）；
- **严禁向 `0x0FA` 写入选秀年份**（`0x0FA` 是无关属性字节，写入会导致选秀池无法关联并破坏属性）；
- 回读验证时必须硬性断言：`1900 + mem.read_bytes(slot_addr + 0x179, 1)[0] == target_draft_year`。

### 3. 杜绝“皮包骨错位”：全量合并规格书执行准则
- 原始存档中 `Slot 596 ~ 649` 初始状态为随机生成的匿名泥人（Face ID = 1）；
- **严禁只打数值差分补丁而不写姓名面补**！必须全量写入 UTF-16LE 姓名、面补 ID、`0x179` 年份、位置、159 字节动作包与纯净化徽章；
- 统一优先读取合并后的主规格书（`C:\nba2k22\exports\<YEAR>_draft_enhancement_spec.json`）。

### 4. 官方自带球星双轨准则 (`Slot 590 ~ 595`)
- 严格保留官方原生球星的真实姓名、面补 ID、`0x90` 独立外观堆指针（`APPEARANCEDATA`）；
- 严禁按顺位重排物理槽位；
- 必须解锁并注入新秀真实攻防属性、新时代架空三分、常规犯规安全锁（`foul <= 45`）、战术发起手册与 `0x179` 选秀年份。

### 5. 双端原子落盘与泥人等级徽章纯净化
- 数据包必须同时提交至**实时运行内存 (`NBA2K22.exe` RAM)** 与 **存档数据库 (`player_pool.sqlite`)**，SQLite 必须同步更新 `first_name`, `last_name`, `cyberface_id`, `draft_year`, `raw_struct`；
- 覆写泥人前，必须先将 `0x4BB ~ 0x4E2` 范围内的 80 个技能等级徽章（`kind: LEVEL`）全部按位清零。

### 6. 巅峰年龄 (`0x72`) + 一对一动作原型 + 动态槽位 (`0xF4`) 闭环准则
- 自第 2 赛季起，若游戏将新秀动态分配至空闲槽位，按规格书中的真实 `slot_id` 定向写入，并遵循 `engine_draft_year_0x179` 保护选秀池年份；严禁覆写 `0xEB`（潜力统一写入 `0x441`）；
- 缺失球星必须挂载**一对一真实球星动作原型**（`0xE8` + 159B `0x380~0x41E` + 10B `0x4BB~0x4C4`）；
- 全员 60 个槽位必须按 Doc 95 标准写入 **`0x72` 巅峰年龄 (`PEAKSTART` / `PEAKEND`)**（保留低 4 位 `0x000F`），并在 CAS 阶段回读断言 `rb_ps == peak_start`、`rb_pe == peak_end` 与 `rb_f4 != 0`；
- **对齐 Doc 85/97/99 防错门禁**：严禁给中锋/大前锋（`position in (3, 4)`）写入 `GiantSlayer`；真核新秀保留清晰球权梯度；评估原版 `0x441` 潜力需直读实机 RAM（防 SQLite 隐私掩码显示 25）。

---

## 三、 标准化执行流水线 (4-Step Standard Pipeline)

```mermaid
flowchart TD
    A["触发指令: '执行选秀任务' / '选秀名单真实化'"] --> B["Step 1: 前置检查 Preflight (进程挂接、基址校准、快照备份)"]
    B --> C["Step 2: 读取合并主规格书 (YEAR_draft_enhancement_spec.json)"]
    C --> D["Step 3: 运行万能注入引擎 inject_draft_class_live.py --commit"]
    D --> E["双端原子写入: 泥人全量身份重构 + 官方球星全维真实化数值"]
    E --> F["Step 4: CAS 全量逐槽位与字段回读核验 (0x179 年份 + 面补 + 犯规锁)"]
    F --> G["输出 YEAR_DRAFT_BATCH_MOD_RECEIPT.json 并向用户汇报回执"]
```

### 步骤 1：前置检查与环境确认 (Preflight)
1. 确认游戏进程 `NBA2K22.exe` 处于运行状态（PID 有效）；
2. 确认游戏停留在 MyLEAGUE 主界面或日历模拟界面（未打开选秀名单编辑子菜单）；
3. 确保存档数据库 `C:\nba2k22\saves\MyLEAGUE0005\player_pool.sqlite` 就绪。

### 步骤 2：自动定位选秀规格书 (Spec Discovery)
自动检索并优先加载全量合并主规格书：
- **主路径**：`C:\nba2k22\exports\<YEAR>_draft_enhancement_spec.json`
- **仓内备选路径**：`08_Domain_Applications/Antigravity_GM_Engine/database/draft_classes/<YEAR>_draft_enhancement_spec.json`

### 步骤 3：一键运行通用注入引擎 (Commit Execution)
在 PowerShell / 终端中运行：
```powershell
python 08_Domain_Applications/Antigravity_GM_Engine/src/inject_draft_class_live.py --spec-path "C:\nba2k22\exports\<YEAR>_draft_enhancement_spec.json" --commit
```
该脚本将全自动完成：
- 自动备份数据库至 `player_pool.sqlite.bak_<TIMESTAMP>`；
- 动态锁定球员池基址（如 `0x7FF4E6DFB2E8`）；
- 保护 6 名原生球星姓名/面补/`0x90`外观指针，并注入其新秀属性、倾向、`0x179`年份与战术发起手册；
- 重构 54 名泥人槽位：注入真实姓名、真实面补 ID、`0x179`年份(84)、攻防属性、战术倾向（常规犯规 $\le 45$）、159 字节专用动作包、签名动画 ID、性格位域及纯净等级徽章；
- 同时持久化提交事务至 SQLite `player_pool.sqlite`。

### 步骤 4：CAS 回读核验与出具回执 (Receipt Reporting)
引擎会自动回读实机内存中的 `(first_name, last_name, face_id, draft_year_at_0x179, foul_tendency)`，并输出标准化回执文件至：
`C:\nba2k22\exports\<YEAR>_DRAFT_BATCH_MOD_RECEIPT.json`。

回执必须满足：
- `verified_count == 60`；
- `mismatches` 数组为空（0 异常）。

---

## 四、 成果回执与交付话术标准

执行模型完成上述流程后，统一向用户输出如下标准化回执报告：

```markdown
### 【历史选秀名单全维真实化批量注入执行回执】

- **目标年份**: <YEAR> 年新秀名单 (共 60 槽位，Slot 590 ~ 649)
- **实机进程**: NBA2K22.exe (PID: <PID>) | 基址: 0x7FF4E6DFB2E8
- **执行模式**: LIVE_INJECTION_COMMITTED (内存热写入 + SQLite 数据库持久化)
- **安全检查结果**:
  - 原生球星保护与真实化: 6 名官方原生球星 (乔丹/奥拉朱旺/斯托克顿/帕金斯/索普/威利斯) 身份/面补/0x90外观指针 100% 完好，新秀能力/新时代架空三分/犯规安全锁/战术发起人已真实化生效；
  - 骨骼体型指针: 0x90 外观指针保留率 100%，无拉伸畸形；
  - 泥人全量重构: 54 名泥人已彻底置换真实姓名、真实面补、159字节动作包、技能等级徽章已按位清空并覆写真实配置；
  - 选秀年份权威对齐: 60 个槽位物理偏移 0x179 均对齐为 <YEAR> (<YEAR - 1900>)，选秀池完全关联生效；
  - 常规犯规安全锁: 60 个槽位 foul 倾向 100% 限制在 <= 45 安全线内。
- **CAS 回读校验**: 60 / 60 槽位核验通过 (成功率 100%，0 读写异常)。
- **持久化备份**: `player_pool.sqlite.bak_<TIMESTAMP>`
- **正式回执文件**: `C:\nba2k22\exports\<YEAR>_DRAFT_BATCH_MOD_RECEIPT.json`

游戏内已实时生效，可随时在“球探 - 选秀名单”界面查看完整阵容！
```

### 铁律 7：身体三维（含官方球星体重）与本地面补 Mod 核验
- 所有由泥人重构的历史新秀，规格书必须显式提供 `height_cm`（`APPEARANCEDATA + 0x00`）、`wingspan_cm`（`APPEARANCEDATA + 0x02`）与 `weight_lbs`（`0x58` float32）；**官方球星亦须校验/同步新秀期 `weight_lbs (0x58)`**（`inject_draft_class_live.py v2.3` 已统一写入）。
- 优先核对游戏目录 `Mods/face*.iff` 确定历史球星面补 ID（例如 `face0009.iff` -> Reggie Miller `face_id = 9`）。

### 铁律 8：出手速度（`0x32E`）、动作位域全克隆与实证三分门槛
- 全员核验 `RELEASE_TIMING`（`0x32E` bit 7, 3-bit, `0=极慢..4=极快`），严禁保留泥人 `0 (极慢)`；泥人重构除 `0x380..0x41E` 外必须同步克隆原型球员的 `0x130..0x36C` 跳投/运球/扣篮 `motion_fields`。
- 1984 届起已入联盟球员与后续新秀的三分能力、出手倾向、出手速度与投射徽章，统一依据现代 NBA 2023-25 分位置 `2P% + FT%` 门槛模型执行，已入联盟球员以最新单队战术报告与 `season_totals` 为基础。

---

## 五、 V2.3 全维真实化标准工作流（后续年份选秀与老将回溯统一范式）

自 **1987 届选秀任务及 1984–1987 联合全维审计（2026-12-15）** 起，所有后续历史选秀名单真实化任务及往届已入联盟球员同步审计，统一按以下 **10 维度 + Subagent 分片 + 双端 CAS 验证** 标准执行：

### 5.1 10 维度必审清单（缺一不可）
| 维度 | 物理偏移 / 结构 | 强制规范与校验标准 |
| :--- | :--- | :--- |
| 1. 姓名与面补 | `0x000/0x028` UTF-16LE, `0x06C` uint16 | 泥人重构覆写全名；配置 `face_id` 前优先核验游戏目录 `Mods/face*.iff`（如 `face0009.iff` → `9`）。 |
| 2. 身高与臂展 | `0x90 APPEARANCEDATA` (`+0x00` / `+0x02` uint15) | 单位 `0.1 mm`（`cm * 100`）；泥人重构严禁沿用泥人随机身高臂展，且臂展不得低于身高。 |
| 3. 体重 | `0x58` float32 (lbs) | 对齐真实新秀/职业体重。 |
| 4. 动作位域 | `0x380..0x41E` (159B) + `0x130..0x36C` (19 项位域) | 泥人重构必须从现役/名宿原型完整克隆跳投底座 (`0x18C`)、出手 (`0x189/0x18A`)、罚球 (`0x304`)、上篮/扣篮/运球/后撤步/背身，严禁只复制 `0x380`。 |
| 5. 出手速度 | `0x32E` bit 7 (3-bit: `0=极慢..4=极快`) | 严禁保留泥人 `0 (极慢)`；快出手射手标定 `3 (快)` 或 `4 (极快)`，标准射手 `2`，重型内线 `1~2`。 |
| 6. 巅峰年龄 | `0x72` uint16 bitfield (`bits 4..9 / 10..15`) | 依据 Doc 95 标定真实生涯巅峰区间（`21 <= peak_start < peak_end <= 42`）。 |
| 7. 能力与潜力 | `0x41F..0x455` + `0x441` (Pot) | `player_pool.sqlite` `0x441` 掩码为 `25`，真实潜力须直读实机 RAM；新秀保留成长空间。 |
| 8. 战术倾向与犯规锁 | `0x458..0x4BA` (`foul` at `0x4B9`) | **全员 `foul <= 45`**；核心 `shot` / `touches` 与位置风格匹配。 |
| 9. 4 个战术倾向 | `0x16A` bit 2 (`initiator`) + `0x168..0x169` (`play_types`) | 与球员真实场上角色（持球发起/无球射手/挡拆顺下/低位轴心）及单队战术报告一致。 |
| 10. 80 项等级徽章 | `0x4BB..0x4E2` (3-bit 紧凑位域) | 按位清零后写入；**内线 PF/C (`pos in 3,4`) 禁挂 `GiantSlayer`**，低扣篮后卫禁挂 `Posterizer/LimitlessTakeoff`，禁滥用 `AlphaDog`。 |

### 5.2 现代 NBA 分位置 `2P% + FT%` 三分比值门槛模型
- **现代基准（2023-24 & 2024-25 均值）**：`PG (36.4% 3P / 44.3% FG / 82.5% FT)`、`SG (37.1% / 44.9% / 81.7%)`、`SF (35.9% / 46.2% / 78.3%)`、`PF (35.7% / 48.5% / 75.0%)`、`C (35.1% / 55.1% / 72.2%)`。
- **历史球员门槛判定（最低样本 `FGA >= 200, FTA >= 60`）**：
  - **Tier S/A（精英/稳定射手）**：PG/SG `FT% >= 82%` 且 `2P% >= 47%` → 新秀三分 `78~89`（现役 `82~93`）、`shot_three 45~75`、`RELEASE_TIMING 3~4`、`CatchAndShoot/CornerSpecialist/Sniper/Deadeye Lv2~3`；SF `FT% >= 79%` 且 `2P% >= 48%` → `75~84`、`shot_three 38~60`、`RT 2~3`；PF/C `FT% >= 76%` 且具中远投手感（`2P% >= 48%`）→ `70~79`、`shot_three 25~48`、`RT 2~3`。
  - **Tier B（合格空间点）**：PG/SG `FT% 75~81.9%` → `68~77`、`shot_three 22~40`、`RT 2~3`；SF `FT% 73~78.9%` → `66~74`、`shot_three 18~35`；PF/C `FT% 70~75.9%` 且非纯吃饼内线 → `62~69`、`shot_three 12~25`。
  - **Tier C/D（非射手/纯内线）**：`FT% < 68%`（内线 `< 66%`）或纯篮下终结者 → `25~52`、`shot_three 0~8`、`RT 1~2`、零三分徽章。

### 5.3 Subagent 并发与审计流程规范
1. **分片与并发上限**：启用带上下文的 `research` subagent，**每个 subagent 负责 5–8 名球员**，**每次最多同时运行 5 个并发 subagent**。
2. **往届已入联盟球员审计依据**：必须以**最新单队战术报告**（如 `docs/tactical_designs_<SEASON>/`）与**赛季实时统计 (`season_totals`)** 为信息基础，结合真实 NBA 历史数据进行联合修正。
3. **落盘与独立断言门禁**：通过 `inject_draft_class_live.py --commit`（或全维补丁脚本）完成 **NBA2K22.exe 实机 RAM + `player_pool.sqlite` 双端原子落盘**，并运行独立实机 RAM 全量断言（`0x179` 年份、`0xF4 != 0`、`0x90 != 0`、`foul <= 45`、`RELEASE_TIMING > 0`、`PF/C GiantSlayer == 0`），确保 `0` 异常后交付。
