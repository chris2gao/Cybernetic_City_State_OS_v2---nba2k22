# 历史选秀名单深度研究报告提示词模板（适配 V2.3 全维真实化标准）

> **用途**：交由具备联网检索能力的深度研究模型（Deep Research），提前生成指定选秀年份（`<YEAR>`）的《真实历史选秀深度研究报告》。
> **边界**：深度研究模型**只负责采集与交叉验证真实 NBA 历史数据与球风事实**，严禁编造或猜测 NBA 2K22 内存偏移量、十六进制代码或游戏内置评分；后续由本地协调员结合游戏实机快照、`Mods/face*.iff` 与 V2.3 规范直接转化为实机修改规格书。

---

## 一、 可直接复制使用的提示词（将 `<YEAR>` 替换为目标年份，如 `1988`）

```markdown
你是一位专精 NBA 历史数据考古与现代篮球技战术分析的资深球探与数据研究员。
请为我撰写一份《<YEAR> 年 NBA 选秀大会历史真实化深度研究报告》，作为 NBA 2K22 历史选秀名单十维度真实化改造的唯一历史事实输入源。

### 一、 筛选范围与硬性约束
1. **核心名单（必全量覆盖）**：检索 `<YEAR> NBA Draft` 全部被选中及同年以落选秀/国际球员身份进入 NBA 的球员，筛选出 **NBA 职业生涯效力 >= 7 个赛季（含 7 年）** 的**全部**球员，不得遗漏任何一位 7 年以上老将。
2. **补充名单（可选附列）**：若当年乐透区（前 14 顺位）存在因伤病/海外效力不足 7 年但知名度极高的球员，请在报告末尾单独小节附列，并明确标注其实际 NBA 效力年数。
3. **真实性铁律**：
   - 所有数据必须来自 Basketball-Reference、NBA 官方历史数据库或权威球探档案；
   - 严禁编造数据。若某项指标（如远古无体测臂展）无官方实测记录，必须明确标注 `est.` 并说明估值依据；若无数据则写 `N/A`；
   - 不要输出任何 NBA 2K 游戏内存地址、字节偏移或游戏评分，只需提供真实历史数据与技战术事实。

### 二、 报告开篇必须先输出【全员总览索引表】
按选秀顺位排列，包含以下列：
`顺位 | 英文全名 (Basketball-Reference标准) | 选中球队 | 位置(主/副) | NBA效力年数 | 身高(ft-in / cm) | 臂展(ft-in / cm) | 体重(lbs) | 巅峰年龄段 | 投射分级(Tier S-A/B/C-D) | 现代动作原型参考`

### 三、 每位球员的 8 项必采集档案（按顺位逐人撰写）
请为名单中的**每一位**球员按以下固定结构输出（字段名保持一致，便于程序化解析）：

1. **身份与体测档案**：
   - `Full Name`: 英文全名（区分 First Name / Last Name）
   - `Draft Info`: `<YEAR>` 年第几轮第几顺位、选中球队、新秀赛季主要效力球队、NBA 总效力年数
   - `Positions`: 主位置 / 副位置（PG / SG / SF / PF / C）
   - `Biometrics`: 真实注册身高（`ft-in` 与 `cm`）、臂展（`ft-in` 与 `cm`，无实测请注明 `est.`）、体重（`lbs`）
   - `Birth & Peak Age`: 出生日期（YYYY-MM-DD）、新秀赛季年龄、**真实生涯巅峰年龄区间**（`PeakStart ~ PeakEnd`，例如 `24 ~ 33`，附判断依据：全明星/最佳阵/数据巅峰年份及伤病或提前下滑节点）

2. **真实数据面板（新秀赛季 + 生涯/巅峰均值）**：
   - **新秀赛季**：`GP, MPG, PPG, RPG, APG, SPG, BPG, FG%, 2P% (2PM/2PA), 3P% (3PM/3PA), FT% (FTM/FTA), TOV, PF`
   - **生涯总计/均值 & 巅峰期（3年峰值）**：同样给出 `2P% (2PM/2PA), 3P% (3PM/3PA), FT% (FTM/FTA)` 以及 `PPG, RPG, APG, SPG, BPG`
   - **荣誉**：HOF / MVP / DPOY / All-NBA / All-Defense / All-Star / All-Rookie / 重要单项奖

3. **时代校准投射评估（重点服务 2P%+FT% 现代三分转换模型）**：
   - 明确列出其 **新秀期与生涯的 `2P%` 与 `FT%` 及总出手量（`2PA / FTA`）**；
   - 区分其高 `2P%` 的来源：**纯篮下吃饼/扣篮终结** vs **具备稳定中距离跳投/面筐手感**；
   - **现代三分潜力判定**：基于其 `FT%`（投射手感锚点）+ 中远投机制，判定若置于现代 NBA 属于哪一档：
     - `Tier S/A`（精英/稳定空间射手，具备外线威胁与接球就投能力）
     - `Tier B`（合格空间点/底角三分惩罚力）
     - `Tier C/D`（非射手/纯内线终结者）
   - **真实出手速度与投篮机制**：明确标注属于 `Very Quick (极快)`、`Quick (快)`、`Normal (普通)` 还是 `Slow (慢)`，并简述投篮动作特点（如无球绕掩护急停、高弧度垫步、推射、背身后仰等）。

4. **技术能力与球风特征（供攻防属性、倾向与徽章映射）**：
   - **进攻强弱项**：持球挡拆/单打/突破终结（左右手/扣篮倾向/造犯规）/中投/低位背身（勾手/后仰/脚步）/传球视野与控球护球/前场篮板冲抢；
   - **防守与体能特征**：单防外线横移/挤掩护、协防断球预判、护筐盖帽、后场卡位、体力耐战度、真实犯规控制（是否易犯规）。

5. **场上战术定位（供 4 大战术倾向与发起人映射）**：
   - `Is Play Initiator`: `Yes`（主/次要持球战术发起核心）或 `No`（无球终结/功能型）
   - `Top 4 Play Types`（按使用频率从高到低选 4 项）：从 `[Isolation, P&R Ball Handler, P&R Roll Man, Post Up Low, Post Up High, Cutter, Handoff, Off Screen, Spot Up / 3PT, Transition]` 中选取。

6. **现实动作原型参考（供 2K22 动作包克隆）**：
   - 推荐 1–2 位身材比例、投篮姿势、运球节奏与扣篮风格最接近的 **NBA 现役球星或知名名宿**，并一句话说明相似点。
```

---

## 二、 使用说明与交接流程
1. 将 `<YEAR>` 替换为目标年份（如 `1988`），连同上述代码块发给深度研究模型执行。
2. 拿到《`<YEAR>` 年 NBA 选秀大会历史真实化深度研究报告》后，直接将其保存或粘贴给本地协调员（推荐保存至 `08_Domain_Applications/Antigravity_GM_Engine/docs/draft_reports/<YEAR>_DRAFT_DEEP_RESEARCH_REPORT.md`）。
3. 本地协调员将严格依据 [`100_HISTORICAL_DRAFT_REPORT_REALISM_AND_INJECTION_TASK_SOP.md`](100_HISTORICAL_DRAFT_REPORT_REALISM_AND_INJECTION_TASK_SOP.md) 执行六步端到端闭环：
   - 结合您的研究报告（真实历史数据、体测三维、巅峰年龄、投射底色、战术定位、动作原型）；
   - 游戏内 `Mods/face*.iff` 与 `NBA2K22.exe` 实机基址/现有动作库；
   - [`41_HISTORICAL_DRAFT_CLASS_NATIVE_EXECUTION_SOP.md`](41_HISTORICAL_DRAFT_CLASS_NATIVE_EXECUTION_SOP.md)（V2.3 十维度标准与 `2P%+FT%` 模型）与 [`DRAFT_CLASS_NATIVE_INTERFACE_PROTOCOL_V1.md`](DRAFT_CLASS_NATIVE_INTERFACE_PROTOCOL_V1.md)；
   直接启动 subagent 校准、注入并完成独立实机 RAM 全量断言与结案。
