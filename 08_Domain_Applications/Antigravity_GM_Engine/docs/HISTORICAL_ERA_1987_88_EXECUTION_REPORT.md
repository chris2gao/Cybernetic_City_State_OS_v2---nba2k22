# 1987–88 赛季纪元历史线交易与签约核查修正报告

> **任务标识**: `20261215_era_1987_88_execution`  
> **核查快照**: `2025-2026_M01_NOV` (Season 5 / 1987–88 历史线)  
> **实机引擎**: `NBA2K22.exe` (PID `7480`)  
> **执行原语**: REA Native `team.waive` (`0x12d4530`)、`TRADE_EXECUTE_AGREED_PACKAGE` (`0x12E93B0`)、`sign.process` (`0x12BDE70`)

---

## 一、 核查发现与修正总览

| 类别 | 数量 | 实机验证 | 说明 |
| :--- | :---: | :---: | :--- |
| **重复实例清理 (`team.waive`)** | 2 | **2/2** | `Arvydas Sabonis` (`uid=34499`, ORL -> 保留 POR `33999`)、`Bill Wennington` (`uid=34035`, WAS -> 保留 DAL `33899`) |
| **名额填充清理 (`team.waive`)** | 9 | **9/9** | 清理 `BKN/HOU/IND/MIL/NYK/SAC` `face=1` 龙套（8 名）及已赴欧效力的 `Kai Jones`（DAL `9911`），确保 30 队标准名册 `<= 15` |
| **被裁新秀签回 (`sign.process`)** | 1 | **1/1** | `Chris Dudley` (`uid=35256`, 1987 届) 签回 `CLE`（3 年 `$3,000,000/yr`，`Status=8 SIGNED`） |
| **87–88 历史线与纠偏交易 (`trade.process`)** | 25 | **25/25** | 含 `Brad Sellers` 纠偏回 `CHI` 及 23 名 1984–87 届球员 1987–88 赛季真实归属对齐 |
| **1984–87 届全量复核** | 99 | **99/99** | 30 队实机名册全量回读 100% 匹配，零重复 |

---

## 二、 1987–88 赛季历史线交易对齐明细（25 笔过户）

- **1987 届**：`Kevin Johnson` (`CLE -> PHX`)
- **1986 届**：`Brad Sellers` (`MEM -> CHI`, 换 `James Bradley` `CHI -> MEM`)、`Dell Curry` (`UTA -> CLE`)、`Mark Alarie` (`DEN -> WAS`)、`Johnny Newman` (`CLE -> NYK`)、`Scott Skiles` (`MIL -> IND`)、`Larry Krystkowiak` (`CHI -> MIL`)、`William Bedford` (`PHX -> DET`)、`Otis Smith` (`DEN -> GSW`)
- **1985 届**：`Tyrone Corbin` (`SAS -> PHX`)、`Michael Adams` (`WAS -> DEN`)、`Keith Lee` (`CLE -> BKN`)、`Sam Vincent` (`BOS -> CHI`)、`Ed Pinckney` (`PHX -> SAC`)、`Jerry Reynolds` (`GSW -> MIL`)、`Uwe Blab` (`ATL -> DAL`)
- **1984 届**：`Jay Humphries` (`PHX -> MIL`)、`Melvin Turpin` (`CLE -> UTA`)、`Tim McCormick` (`PHI -> BKN`)、`Ben Coleman` (`WAS -> PHI`)、`Leon Wood` (`BKN -> ATL`)、`Tony Campbell` (`DET -> LAL`)、`Ron Anderson` (`MEM -> IND`)、`Jim Petersen` (`WAS -> HOU`)

---

## 三、 交付凭证

- [ERA_1987_88_EXECUTION_RECEIPT.json](file:///e:/workspace/Cybernetic_City_State_OS_v2%20-%20nba2k22/08_Domain_Applications/Antigravity_GM_Engine/database/offseason/20261215_era_1987_88_execution/ERA_1987_88_EXECUTION_RECEIPT.json)
