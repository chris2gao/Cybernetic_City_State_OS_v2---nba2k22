# NBA 2K22 历史选秀名单 REA Native 批量注入标准接口协议 (v2.2 全维真实化与槽位定位规范)
# (Draft Class REA Native Batch Modification Interface Protocol Specification v2.2)

> **协议标识 (Protocol ID)**: `SPEC-DRAFT-CLASS-NATIVE-MOD-V2.2`  
> **适用版本**: NBA 2K22 (Steam PC x64) | 引擎底层: `NBA2K22.exe`  
> **适用业务**: 任意历史年份选秀名单（1984、1985、1992、1996、2003 等）的全量 60 槽位工业化重构、缺失传奇补齐、以及**全名单效力 $\ge 7$ 年球星的新秀全维真实化（能力/潜力/倾向/徽章/战术动作）**与 Native 批量热注入。  
> **对接角色**:  
> - **规划与决策方**: `role-planner` / `data_analysis_and_decision` (数据分析、真实化建模与差分规格制定)  
> - **执行与核验方**: `role-developer` / `batch_executor` (REA Native / 内存直写与 CAS 回读校验)  

---

## 一、 协议核心设计原则与六大宪法守则 (Constitutional Principles)

为确保全量 60 名新秀在实机运行内存与底层存档数据库中 100% 稳定生效，杜绝任何闪退、身材畸形，彻底解决**“选秀年份偏移错误”、“活动槽位寻址错位”与“皮包骨匿名泥人”**问题，所有年份选秀数据包必须无条件遵循以下六大守则：

### 1. 选秀池活动槽位寻址与排重原则 (Active Draft Pool Slots vs. Historical Vault)
在 2K22 底层架构中，选秀池与历史球星名宿库采用**分段寻址机制**（步长 `0x4F0` = 1,264 字节）：
- **活动选秀池固定物理槽位 (`Slot 590 ~ 649`)**：
  - 在 MyLEAGUE 模式中，当前赛季正在进行的选秀名单（如 1984 届）固定映射在全局球员池数组的 **`Slot 590 ~ 649`（共 60 个槽位）**；
  - 游戏 UI 中的“球探 (Scouting) - 选秀名单”只读取此活动槽位区间；
  - **历史传奇常驻底库 (`Slot 3190 ~ 3250`)** 是 2K22 原生只读的全局名宿模板库（如 Slot 3191 是乔丹模板，Slot 3195 是斯托克顿模板），但**不是活动选秀池**！执行模型严禁误将选秀名单写入 3190+ 槽位，必须定位并写入 `Slot 590 ~ 649`。

### 2. 选秀年份物理偏移量绝对校验守则 (Draft Year Offset `0x179` Hard Rule)
- 2K22 球员结构体中，选秀年份的唯一物理偏移量为 **`0x179`**（单字节 `uint8`，存储相对于 1900 年的偏移，即 $1984 - 1900 = 84 = \text{0x54}$）；
- **严禁写入 `0x0FA`**：`0x0FA` 为无关属性字节，写入不仅会破坏原有属性，而且会导致 `0x179` 处的年份依然停留在 2023（`123`），造成游戏引擎在加载 1984 选秀名单时直接在底层将球员过滤剔除；
- 执行端在 CAS 回读验证时，必须硬性断言：`1900 + mem.read_bytes(slot_addr + 0x179, 1)[0] == target_draft_year`！

### 3. 官方自带球星“身份骨骼绝对保护 + 数值倾向真实化重塑”双轨准则
- **解除只读限制**：2K 官方已经在该年份选秀名单中内置的真实球星（例如 1984 届的乔丹、奥拉朱旺、斯托克顿；1996 届的科比、艾弗森等），**正式解除原纯只读锁定**！
- **身份与骨骼绝对保护（红线）**：必须保留官方原生球星的真实姓名、面补 ID、`0x90` 独立外观堆指针（`APPEARANCEDATA`）；**严禁按选秀顺位强行重排球员槽位**（选秀顺位由游戏休赛期选秀大会各队 AI 依据实时需求自主抽取）。
- **全维数值真实化**：针对官方自带球星普遍存在的“套用巅峰属性、三分虚高、犯规率过高、无战术发起权”等时代失真，必须依据其真实新秀赛季客观档案，对其攻防属性、战术倾向（99 维）、技能等级徽章及战术手册（`tactical_playbook`）进行精准真实化重塑。

### 4. 杜绝“皮包骨错位”：泥人槽位全量身份与全维真实化合并交付铁律
- 原始存档中 `Slot 596 ~ 649` 初始状态为随机生成的匿名泥人（Face ID = 1）；
- **严禁只打差分数值补丁而不写身份字段**！若只写入属性倾向差分，球员在游戏中依然叫泥人名字、长着泥人面孔；
- 交付给执行端的选秀规格书，必须是将**“泥人全量身份置换（姓名、面补 ID、0x179 年份、位置、159 字节动作包、等级徽章纯净化）”**与**“老将真实感数值倾向差分”**完全融合的**统一主规格书**（如 `1984_draft_enhancement_spec.json`）。

### 5. 《新时代架空三分投射校准准则》与《跨时代攻防真实能力归一化标准》
- **新时代架空三分投射**：以真实中距离跳投（Mid-Range）与罚球命中率（FT%）作为纯投射手感锚点，推导合理新秀三分能力；
  - 乔丹（84.5% FT）标定 72 三分、倾向 25；斯托克顿（38.4% 历史三分+84%+ FT）标定 75 三分、倾向 30；帕金斯（80.6% FT）标定 70 三分、倾向 35；
  - 新秀阶段严格控制在 70~75 区间保成长；纯内线与非射手（大梦、索普、威利斯、凯奇、麦考密克、格雷）三分倾向彻底清零。
- **跨时代攻防归一化**：
  - 消除 80 年代规则与节奏噪音，转换为 Per-36 分钟折算并还原真实防守压迫感与身体天赋（如罗伯特森抢断 95、死亡缠绕金）；
  - **常规犯规安全锁（Foul <= 45）**：全员 100% 压制至 40~45，彻底消除 6 犯毕业失真；
  - **战术核心重力与发起权**：按战术地位赋予 `touches`（乔丹 95、斯托克顿 85、大梦 88、巴克利 82），后场核心配置 `is_play_initiator: 1` 与专属 4 槽位 `play_types`。

### 6. 双端原子落盘与 SQLite 全量字段同步 (Dual-End Atomic Commit)
- 数据包必须同时提交至**实时运行内存 (`NBA2K22.exe` RAM)** 与 **存档数据库 (`player_pool.sqlite`)**；
- 必须同步更新 SQLite 表中的 `first_name`, `last_name`, `full_name`, `cyberface_id`, `draft_year`, `position`, `potential`, `raw_struct`，防止 MyLEAGUE 日程推进或菜单切换触发读盘覆写回滚。

### 7. 球员结构体不可篡改“三不动基石”防闪退宪法 (Three Immutable Anchors: `0x88`, `0x90`, `0xF4`)
- 任何选秀球员或现役球员结构体重构，必须在装配前备份并在生成目标结构体时 100% 原样保留以下三个关键偏移：
  1. **`0x88`**（HeadMorph 头部雕刻与微变形指针）；
  2. **`0x90`**（AppearanceData 独立外观堆指针，单人步长为 0x40 字节）；
  3. **`0xF4`**（UniqueId 球员运行时唯一标识）。
- **日历模拟零崩溃防线**：游戏引擎读档时将 `0xF4` 注册入 `[rdi + 0x220]` 全局哈希表。若新秀或球星 `0xF4` 被清零，日历模拟推进至该球员时必触发空指针闪退（CTD）。执行端装配器必须硬性保护 `0xF4`，CAS 回读必须断言 `rb_f4 != 0`！

### 8. 动态空闲槽位寻址与 `engine_draft_year_0x179` 兼容准则（第 2 赛季起强制生效）
- 第 1 赛季（1984 届）固定位于 `Slot 590 ~ 649`；自第 2/3 赛季（如 1986 届）起，2K22 会动态回收前序赛季退役/自由球员腾出的空余槽位，将新秀**分散装载于全池空闲槽位**中。
- **动态锁定唯一标准**：通过 `0x179 == current_engine_draft_year`（如 2024）、`CURRENT_TEAM (0x60) == 0` 且 `0xF4` 低 16 位呈连续递增序列（如 1986 届为 `0x86BC ~ 0x86F7`）锁定 60 个主选秀槽位，再按各自真实的 `slot_id` 定向写入；
- **`0x179` 与 `0xEB` 保护铁律**：主规格书可携带 `engine_draft_year_0x179`（若与历史届别不同，以 `engine_draft_year_0x179` 写入 `0x179` 保持选秀池资格）；**严禁向 `0xEB` 写入潜力**（`0xEB` 为 `0xE8` `SIGNATURE_ID` 32 位整型的最高位字节），潜力统一仅写入权威偏移 `0x441`！

### 9. 巅峰成长全维闭环铁律（能力 + 徽章 + 一对一动作原型 + 巅峰年龄 `0x72`）
为确保新秀在终极联盟模拟成长至巅峰期时能够达到历史应有的能力、徽章与赛场动作水准，**每一次历史选秀真实化任务必须全量覆盖以下五大维度**：
1. **新秀期攻防属性与潜力 (`0x441`)**（含时代三分校准、跨时代 Per-36 归一化）；
2. **99 维倾向、犯规安全锁 (`foul <= 45`) 与战术手册 (`tactical_playbook`)**；
3. **80 项技能等级徽章 (`LEVEL`)** 按位清零并写入真实新秀徽章；
4. **缺失传奇一对一 NBA 球星动作原型挂载**：严禁仅按位置复用粗糙通用模板，必须从现役/历史球星池为每一位缺失传奇单独提取并挂载最契合其球风的 `SIGNATURE_ID` (`0xE8`)、159 字节动作包 (`0x380~0x41E`) 与 10 字节性格位域 (`0x4BB~0x4C4`)；
5. **巅峰年龄区间 (`0x72` `PEAKSTART` / `PEAKEND`) 逐人校准**：严格依据 [95_PLAYER_PEAK_AGE_CALIBRATION_STANDARD_AND_SOP.md](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/docs/95_PLAYER_PEAK_AGE_CALIBRATION_STANDARD_AND_SOP.md)（Doc 95），采用原子位域掩码 `new_u16 = (old_u16 & 0x000F) | ((ps & 0x3F) << 4) | ((pe & 0x3F) << 10)` 写入 `0x72`，确保 `21 <= PEAKSTART < PEAKEND <= 42` 且 `PEAKEND - PEAKSTART >= 4`，彻底消除 `22..25` 早衰坏档（泥人亦至少保障 `24..30`）。

### 10. 对齐最新全维规范（Doc 85/86/97/99）的四大防错补充铁律
1. **防徽章与性格错配红线**：严禁给中锋/大前锋（`position in (3, 4)`）挂载 `GiantSlayer`（巨人杀手），写入前必须校验剔除；严禁给非核心角色新秀滥挂 `AlphaDog` 性格位。
2. **真核新秀球权防压制铁律**：届别真核（如大卫·罗宾逊、皮蓬、雷吉·米勒、凯文·约翰逊等未来一阵/全明星基石）必须保障清晰的 `Shot` / `Touches` / `is_play_initiator` / `play_types` 梯度，防止进队后被角色球员压制战术地位。
3. **同名克隆隔离与实机 `0x441` 真值读取**：全池常驻多个历史克隆（如皮蓬/格兰特存在 8+ 个槽位），必须严格以 `0x179 == engine_draft_year_0x179`、`CURRENT_TEAM == 0` 且 `0xF4` 属于当届连续序列锁定唯一活动槽位；且因 SQLite 采集隐私掩码会隐藏 `0x441`，**评估原版潜力必须直读实机 RAM `0x441`**。
4. **第三方回读审核门禁**：交付回执必须包含 `0x179`、`0x72` 巅峰年龄、`0xF4 != 0`、`foul <= 45`、中锋无 `GiantSlayer` 及 80 项徽章字典 100% 匹配的全量断言。

---

## 二、 槽位定位对照速查表 (1984 届标杆案例)

| 槽位区间 | 槽位性质 | 预设初始状态 | 注入与真实化处理准则 | 校验要求 |
| :---: | :---: | :---: | :--- | :--- |
| **`Slot 590 ~ 595`** | **官方自带球星区** | 2K 官方原生名宿 (奥拉朱旺、乔丹、帕金斯、索普、威利斯、斯托克顿) | **双轨处理**：保留原生姓名、原生面补 ID、`0x90` 外观指针；覆写 `0x179` 选秀年份(84)、全维攻防属性、新时代架空三分、犯规安全锁、战术发起权与徽章。 | `rb_face == orig_face`<br>`rb_yr == 1984`<br>`rb_foul <= 45` |
| **`Slot 596 ~ 649`** | **历史传奇补齐区** | 游戏引擎随机泥人 (Face ID = 1, 选秀年份 2023) | **全量重构+真实化**：覆写 UTF-16LE 姓名、官方真实面补 ID、`0x179` 选秀年份(84)、真实位置、`0x90` 指针保留、159 字节技术动作包、等级徽章按位纯净化并写入目标徽章、全维攻防倾向。 | `rb_name == spec_name`<br>`rb_face == spec_face`<br>`rb_yr == 1984`<br>`rb_foul <= 45` |
| **`Slot 3190 ~ 3250`**| **历史名宿模板库** | 2K22 全局名宿只读模板 (非活动选秀池) | **只读审计区**：严禁作为选秀名单修改目标写入。 | 只读，不覆写 |

---

## 三、 标准化合并规格书 JSON Schema (Machine-Ready Master Spec)

执行模型在执行选秀任务时，必须优先加载全量合并主规格书（`C:\nba2k22\exports\<YEAR>_draft_enhancement_spec.json`）：

```json
{
  "protocol_version": "v2.2_full_dimensional_realism_reconstructed",
  "draft_year": 1984,
  "target_career": "MyLEAGUE0005",
  "total_slots": 60,
  "slot_range": [590, 649],
  "prospects": [
    {
      "slot_id": 591,
      "first_name": "Michael",
      "last_name": "Jordan",
      "full_name": "Michael Jordan",
      "position": 1,
      "position_name": "SG",
      "face_id": 1759,
      "draft_year": 1984,
      "is_official_preserved": false,
      "potential": 99,
      "attributes": {
        "mid_range": 92,
        "three_point": 72,
        "driving_layup": 94,
        "driving_dunk": 95,
        "free_throw": 85,
        "speed": 94,
        "pass_iq": 80,
        "pass_vision": 78,
        "steal": 88
      },
      "tendencies": {
        "shot": 92,
        "shot_mid_range": 95,
        "shot_three": 25,
        "touches": 95,
        "foul": 42
      },
      "tactical_playbook": {
        "is_play_initiator": 1,
        "play_types": [1, 3, 4, 11]
      }
    },
    {
      "slot_id": 623,
      "first_name": "Charles",
      "last_name": "Barkley",
      "full_name": "Charles Barkley",
      "position": 3,
      "position_name": "PF",
      "face_id": 2001,
      "draft_year": 1984,
      "is_official_preserved": false,
      "potential": 97,
      "animation_block_hex": "...",
      "personality_hex": "...",
      "attributes": {
        "three_point": 48,
        "off_rebound": 94,
        "def_rebound": 95,
        "strength": 96
      },
      "tendencies": {
        "touches": 82,
        "foul": 45
      },
      "badges": {
        "ReboundChaser": 2,
        "Box": 2
      }
    }
  ]
}
```

---

## 四、 执行模型必须遵守的防错核验法则 (Zero-Error Defense Rules)

1. **绝对偏移量基准**：选秀年份偏移量代码中必须且只能引用 `OFF_DRAFT_YEAR = 0x179`；
2. **槽位面补与身份哨兵**：若检测到 `Slot 596 ~ 649` 处于泥人状态（Face ID = 1），必须执行全量身份写入，严禁单向跳过姓名面补只写属性；
3. **CAS 双端核验通过标准**：
   - 60 / 60 槽位核验通过；
   - 60 / 60 槽位内存与数据库 `0x179` 均等于目标选秀年份（如 1984）；
   - 60 / 60 槽位 `foul <= 50`；
   - 60 / 60 槽位 `0xF4` 唯一 ID 均不为 0（`rb_f4 != 0`），且 `0x88`/`0x90` 指针完好；
   - 0 读写异常。

### 10.6 泥人重构身体参数与本地面补 Mod 核验铁律（2026-12-15 1987 届复盘固化）
- **身体三维必写**：由随机泥人重构的历史新秀，禁止沿用泥人随机身高体重！必须在规格书中显式提供 `height_cm`（写入 `0x90 APPEARANCEDATA + 0x00` `HeightInTenthsOfMM` uint15）、`wingspan_cm`（写入 `0x90 APPEARANCEDATA + 0x02` `WingspanInTenthsOfMM` uint15）与 `weight_lbs`（写入 `PLAYER_STRUCT + 0x58` float32）。
- **本地面补核验**：配置 `face_id` 前，优先检索游戏运行目录下的 `Mods/face*.iff`（如 Reggie Miller 对应 `face0009.iff` 即 `face_id = 9`），严禁凭空猜测面补号。

### 10.7 出手速度（`0x32E`）、动作位域（`0x130..0x36C`）与实证三分比值门槛模型（2026-12-15 固化 / 2026-12-25 审计勘误）
- **出手速度必写**：`RELEASE_TIMING` 位于 `PLAYER_STRUCT + 0x32E` bit 7（宽度 3 bit，`0=极慢, 1=慢, 2=普通, 3=快, 4=极快`）。禁止泥人重构或历史球星保留 `0 (极慢)`。
- **投篮与运球动作位域（19 项精确偏移）**：仅复制 `0x380..0x41E` 无法覆盖以下位域；`inject_draft_class_live.py v2.3` 已内置全量读写与回读断言：
  - `FREE_THROW (0x304,0,8)`, `UPPER_RELEASE_1 (0x189,2,8)`, `UPPER_RELEASE_2 (0x18A,3,8)`, `LOWER_BASE (0x18C,0,8)`, `LAYUP_PACKAGE (0x22B,2,5)`
  - `GOTO_DUNK (0x318,0,7)`, `DUNK_PKG_2 (0x318,7,7)`, `DUNK_PKG_3 (0x319,6,7)`, `DUNK_PKG_4 (0x315,1,7)`, `DUNK_PKG_5 (0x2F0,0,7)`
  - `POST_FADE (0x1A1,7,5)`, `POST_HOOK (0x192,3,4)`, `POST_HOP_SHOT (0x194,6,4)`
  - `DRIBBLE_STYLE (0x36B,0,5)`, `BIG_SIZE_UP (0x36C,0,6)`, `TRIPLE_THREAT (0x308,3,5)`, `MOVING_CROSSOVER (0x31E,3,4)`, `MOVING_SPIN (0x130,0,5)`, `MOVING_STEPBACK (0x191,6,5)`
- **徽章权威键名（对齐 `world_data_prototype/player_detail_native_profile.json`）**：真实键名为 `HotSpotHunter`（非 `HotZoneHunter`）、`PostDropStepper`（非 `Dropstepper`）、`Downhill`、`ChasedownArtist`、`PutbackArtist`、`Pogostick`；严禁给 `PF/C (pos in 3,4)` 挂载 `GiantSlayer`。
- **现代 NBA 实证三分比值门槛（2023-24 / 2024-25 分位置基准）**：
  - 参照现代 NBA 分位置命中率（`PG 36.4%/44.3% FG/82.5% FT`、`SG 37.1%/44.9%/81.7%`、`SF 35.9%/46.2%/78.3%`、`PF 35.7%/48.5%/75.0%`、`C 35.1%/55.1%/72.2%`），对 1984 届起历史球员在满足最低出手样本（`FGA>=200, FTA>=60`）前提下，仅以 **2P% 与 FT% 比值** 判定投射门槛（Tier S/A、Tier B、Tier C/D），联动标定 `three_point`、`shot_three`、`RELEASE_TIMING` 与投射徽章。
