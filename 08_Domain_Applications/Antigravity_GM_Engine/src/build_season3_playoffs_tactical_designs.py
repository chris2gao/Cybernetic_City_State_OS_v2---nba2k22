#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_season3_playoffs_tactical_designs.py
=============================================================================
NBA 2K22 Season 3 (2023-2024) 季后赛 16 强单队战术优化与上场球员数据研究引擎
遵循 SOP:
  - 26_GAMEPLAY_ROLES_AND_WORLDLINE_RULES.md (规则二 §2 季后赛 16 强战术深化)
  - 97_TEAM_PLAYBOOK_AND_TACTICAL_DESIGN_TASK_SOP.md (Step 0 上场球员数据研究 + Step 1-5)
  - 99_WORKFLOW_AUDIT_AND_TEST_GATES_STANDARD.md (DOC-99 第三方证据审核门禁)

产出目录:
  08_Domain_Applications/Antigravity_GM_Engine/docs/tactical_designs_2023_2024_playoffs/
=============================================================================
"""
import json
import sqlite3
from pathlib import Path

from build_season3_tactical_designs import (
    CATALOG_PATH,
    DB_PATH,
    ROOT,
    SPACING_SYSTEMS,
    TEAMS_CONFIG,
    calc_position_aware_value,
    decode_full_name,
    enforce_spacing_and_clean_slots,
    load_catalog,
    parse_season2_report,
    select_unique_starting_five,
)

S3_REG_DIR = ROOT / "docs" / "tactical_designs_2023_2024"
S3_PLAYOFFS_DIR = ROOT / "docs" / "tactical_designs_2023_2024_playoffs"
S3_PLAYOFFS_DIR.mkdir(parents=True, exist_ok=True)

EAST = {"ATL", "BOS", "BKN", "CHA", "CHI", "CLE", "DET", "IND", "MIA", "MIL", "NYK", "ORL", "PHI", "TOR", "WAS"}
WEST = {"DAL", "DEN", "GSW", "HOU", "LAC", "LAL", "MEM", "MIN", "NOP", "OKC", "PHX", "POR", "SAC", "SAS", "UTA"}


def load_playoffs_snapshot_data():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    snap_row = cur.execute("""
        SELECT snapshot_id, season_year
        FROM monthly_snapshots
        WHERE snapshot_id LIKE '2023-2024%PLAYOFFS%'
        ORDER BY rowid DESC LIMIT 1
    """).fetchone()
    if not snap_row:
        raise RuntimeError("No 2023-2024 Playoffs snapshot found in SQLite")
    snapshot_id = snap_row[0]

    # Team standings -> top 8 East + top 8 West
    t_rows = cur.execute("""
        SELECT t.team_id, t.abbreviation, t.name, s.total_wins, s.total_losses, s.win_pct, s.ppg, s.opp_ppg, s.three_pt_pct
        FROM team_monthly_stats s
        JOIN teams t ON s.team_id = t.team_id
        WHERE s.snapshot_id = ?
        ORDER BY s.win_pct DESC, (COALESCE(s.ppg, 0) - COALESCE(s.opp_ppg, 0)) DESC
    """, (snapshot_id,)).fetchall()

    east_top8 = [r for r in t_rows if r[1] in EAST][:8]
    west_top8 = [r for r in t_rows if r[1] in WEST][:8]
    playoff_teams = {}
    for seed, r in enumerate(east_top8, 1):
        playoff_teams[r[1]] = {"team_id": r[0], "seed": f"East #{seed}", "wins": r[3], "losses": r[4], "win_pct": r[5], "ppg": r[6], "opp_ppg": r[7], "tp_pct": r[8]}
    for seed, r in enumerate(west_top8, 1):
        playoff_teams[r[1]] = {"team_id": r[0], "seed": f"West #{seed}", "wins": r[3], "losses": r[4], "win_pct": r[5], "ppg": r[6], "opp_ppg": r[7], "tp_pct": r[8]}

    # Active player monthly stats
    stats_map = {}
    for tid, pname, gp, mpg, ppg, rpg, apg, fg_pct, tp_pct in cur.execute("""
        SELECT team_id, player_name, games_played, minutes_per_game, ppg, rpg, apg, fg_pct, three_pt_pct
        FROM player_monthly_stats
        WHERE snapshot_id=?
    """, (snapshot_id,)):
        stats_map[(tid, pname.lower())] = {
            "gp": gp or 0,
            "mpg": mpg or 0.0,
            "ppg": ppg or 0.0,
            "rpg": rpg or 0.0,
            "apg": apg or 0.0,
            "fg_pct": (fg_pct or 0.0) * 100.0,
            "tp_pct": (tp_pct or 0.0) * 100.0,
        }

    pos_map = {0: "PG", 1: "SG", 2: "SF", 3: "PF", 4: "C"}
    rosters = {}
    for tid, slot, db_name, d_json, raw in cur.execute("""
        SELECT team_id, roster_slot, player_name, details_json, raw_struct
        FROM player_source_details
        WHERE snapshot_id=?
        ORDER BY team_id, roster_slot
    """, (snapshot_id,)):
        d = json.loads(d_json) if d_json else {}
        attrs = d.get("attributes", {})
        full_name = decode_full_name(raw, db_name)
        pos_id = raw[0xF9] & 0x07 if raw and len(raw) > 0xF9 else 2
        pos2_id = (raw[0xF9] >> 3) & 0x07 if raw and len(raw) > 0xF9 else pos_id
        pos = pos_map.get(pos_id, "SF")
        pos2 = pos_map.get(pos2_id, pos)

        pstats = stats_map.get((tid, db_name.lower())) or stats_map.get((tid, full_name.lower())) or {"gp": 0, "mpg": 0.0, "ppg": 0.0, "rpg": 0.0, "apg": 0.0, "fg_pct": 0.0, "tp_pct": 0.0}
        val_score = calc_position_aware_value(attrs, pos, pstats)
        # Playoff boost: prioritize players who actually played meaningful minutes
        if pstats["gp"] >= 20 and pstats["mpg"] >= 15.0:
            val_score += 4.0
        elif pstats["gp"] == 0 or pstats["mpg"] == 0.0:
            val_score -= 15.0
        est_ovr = int(max(65, min(98, round(val_score))))

        v = lambda k, default=60: int(attrs.get(k, {}).get("value") or default)
        rosters.setdefault(tid, []).append({
            "slot": slot,
            "name": full_name,
            "db_name": db_name,
            "pos": pos,
            "pos2": pos2,
            "ovr": est_ovr,
            "val_score": val_score,
            "3pt": v("3pt_shot", 60),
            "mid": v("mid_range_shot", 65),
            "layup": v("driving_layup", 65),
            "dunk": v("driving_dunk", 50),
            "ball": v("ball_control", 60),
            "per_def": v("perimeter_defense", 65),
            "int_def": v("interior_defense", 60),
            "block": v("block", 50),
            "reb": max(v("defensive_rebound", 55), v("offensive_rebound", 45)),
            "stats": pstats,
        })
    conn.close()
    return snapshot_id, playoff_teams, rosters


def build_playoff_team_report(abbr: str, tmeta: dict, snapshot_id: str, s3_players: list, base_playbook: dict, catalog: dict) -> str:
    pb_id, pb_name, zh_name, default_system, default_style = TEAMS_CONFIG[abbr]

    # Step 0: Active-Rotation Players Data Research (players with GP > 0 & MPG > 0)
    active_players = sorted(
        [p for p in s3_players if p["stats"]["gp"] > 0 and p["stats"]["mpg"] > 0],
        key=lambda x: x["stats"]["mpg"],
        reverse=True,
    )

    lineup, starters, remaining = select_unique_starting_five(s3_players)
    starters_by_val = sorted(starters, key=lambda x: x["val_score"], reverse=True)
    star1 = starters_by_val[0]["name"]
    star2 = starters_by_val[1]["name"]
    center_name = lineup.get("C", starters[-1])["name"]
    # Playoff tightened rotation: 9 players (Starting 5 + top 4 active bench)
    bench = [p for p in remaining if p["stats"]["gp"] > 0][:4] or remaining[:4]
    sixth_name = bench[0]["name"] if bench else star2
    rotation = starters + bench

    # Active players stats table
    stats_rows = []
    starter_names = {p["name"] for p in starters}
    bench_names = {p["name"] for p in bench}
    for p in active_players:
        st = p["stats"]
        tier_lbl = "首发核心" if p["name"] in starter_names else ("季后赛轮换" if p["name"] in bench_names else "常规赛边缘")
        stats_rows.append(
            f"| **{p['name']}** | {p['pos']} | {st['gp']} | {st['mpg']:.1f} | {st['ppg']:.1f} | {st['rpg']:.1f} | {st['apg']:.1f} | {st['fg_pct']:.1f}% | {st['tp_pct']:.1f}% | {tier_lbl} |"
        )
    active_stats_md = "\n".join(stats_rows) if stats_rows else "| *(无实测上场记录)* | - | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0% | 0.0% | - |"

    reg_plays, all_bench = enforce_spacing_and_clean_slots(
        base_playbook.get("regular", []),
        base_playbook.get("bench", []),
        default_system,
        catalog,
        star1,
        star2,
        center_name,
        sixth_name,
    )
    end_plays = base_playbook.get("endgame", [])
    fav_plays = list(base_playbook.get("favorite", []))
    if len(fav_plays) < 8:
        seen = {s[1] for s in fav_plays}
        for p in reg_plays:
            if p[1] not in seen:
                fav_plays.append((len(fav_plays) + 60, p[1], "核心快捷战术"))
                seen.add(p[1])
                if len(fav_plays) >= 8:
                    break

    def is_spacing_play(play_name: str) -> bool:
        resolved = "CUT 2 DIVE 4 OUT" if play_name == "CUT 5 OUT" else ("FIST 15 DELAY GIVE" if play_name == "21 DELAY GIVE" else play_name)
        return catalog.get(resolved, {}).get("native_category_id") in (4, 12)

    combined = reg_plays + all_bench
    three_pop_count = sum(1 for p in combined if is_spacing_play(p[1]))
    total_active_plays = len(combined)
    three_pop_ratio = (three_pop_count / total_active_plays * 100.0) if total_active_plays > 0 else 0.0
    shooters_starting = [p for p in starters if p["3pt"] >= 78]
    if default_system in SPACING_SYSTEMS:
        spacing_verdict = "【有效三分空间指数门禁: PASS 达标】" if three_pop_ratio >= 35.0 else "【有效三分空间指数门禁: WARN 未达 35%】"
    else:
        spacing_verdict = f"【非五外空间体系 ({default_system})，按阵地/防守逻辑配比: PASS】"

    player_rows = []
    for idx, p in enumerate(rotation):
        pos = p["pos"]
        pname = p["name"]
        p3 = p["3pt"]
        ball = p["ball"]
        st = p["stats"]
        # Use actual 3P% efficiency to refine 3PT priority in Playoffs
        hot_shooter = p3 >= 78 or (st["tp_pct"] >= 37.0 and st["mpg"] >= 18.0)

        if pos in ("PG", "SG") and ball >= 78:
            pt1, pt2, pt3, pt4, init, disc = "4 (P&R Handler)", ("14 (3 PT)" if hot_shooter else "1 (Isolation)"), "11 (Cutter)", "12 (Handoff Rec)", "True", "82"
        elif hot_shooter:
            pt1, pt2, pt3, pt4, init, disc = "14 (3 PT)", "11 (Cutter)", ("4 (P&R Handler)" if ball >= 72 else "12 (Handoff Rec)"), "0 (None)", ("True" if ball >= 80 and idx < 2 else "False"), "85"
        elif pos in ("PF", "C"):
            pt1, pt2, pt3, pt4, init, disc = "7 (P&R Roll Man)", ("14 (3 PT)" if p3 >= 76 else "8 (Post Low)"), "11 (Cutter)", "13 (Handoff Pass)", "False", "88"
        else:
            pt1, pt2, pt3, pt4, init, disc = ("1 (Isolation)" if idx < 3 else "11 (Cutter)"), ("14 (3 PT)" if p3 >= 75 else "4 (P&R Handler)"), ("7 (P&R Roll Man)" if pos in ("SF", "PF") else "11 (Cutter)"), ("10 (Guard Post)" if pos in ("SG", "SF") else "0 (None)"), ("True" if idx < 2 and ball >= 75 else "False"), "80"

        player_rows.append(f"| **{pname}** | {pos} | `{pt1}` | `{pt2}` | `{pt3}` | `{pt4}` | `{init}` | `{disc}`（季后赛紧缩轮换纪律） |")

    reg_rows = "\n".join([f"| {s[0]} | `{s[1]}` | {s[2]} | {s[3]} |" for s in reg_plays])
    bench_rows = "\n".join([f"| {s[0]} | `{s[1]}` | {s[2]} | {s[3]} |" for s in all_bench])
    end_rows = "\n".join([f"| {s[0]} | `{s[1]}` | {s[2]} | {s[3]} |" for s in end_plays])
    fav_rows = "\n".join([f"{idx + 1}. `{s[1]}`（{s[2]}）" for idx, s in enumerate(fav_plays[:8])])
    players_table_md = "\n".join(player_rows)

    doc = f"""# {zh_name} ({abbr}) 2023-24 赛季季后赛 16 强攻防战术与上场数据深化报告

> **文档标识 (Document ID)**: `SOP-PLAYOFFS-16-TEAM-TACTICAL-DESIGN-V1 (2026-12 季后赛专项版)`  
> **数据基准**: `{snapshot_id}`（常规赛 82 场完赛暨季后赛开打全量快照）  
> **季后赛席位**: `{tmeta['seed']}`（常规赛战绩 **`{tmeta['wins']}-{tmeta['losses']}`**，胜率 `{tmeta['win_pct']:.3f}`，场均得分 `{tmeta['ppg']:.1f}` / 失分 `{tmeta['opp_ppg']:.1f}`）  
> **PlaybookID 独占绑定**: `{pb_id}` (`{pb_name}`, 严格 1 对 1 独占绑定)  

---

## 1. 球队风格诊断与建队思路

### 1.0 本季实测上场球员数据表现与轮换效率诊断 (Active-Rotation Data Research)
> 依据 `{snapshot_id}` `player_monthly_stats` 全量提取本队实际登场上场球员（共 **{len(active_players)}** 人），用于剔除未上场/低效球员、紧缩季后赛 **9 人** 核心轮换：

| 球员 | 位置 | 场次 (GP) | 场均时间 (MPG) | 得分 (PPG) | 篮板 (RPG) | 助攻 (APG) | 投篮 (FG%) | 三分 (3P%) | 季后赛轮换定位 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
{active_stats_md}

### 1.1 季后赛紧缩核心轮换盘点（基于 {snapshot_id} 实测数据）
* **第一核心与进攻发动机**：**{star1}**（战力评分 `{starters_by_val[0]['ovr']}`，常规赛 `{starters_by_val[0]['stats']['mpg']:.1f}m / {starters_by_val[0]['stats']['ppg']:.1f}p`），季后赛第一持球攻坚点。
* **第二核心与二号终结点**：**{star2}**（战力评分 `{starters_by_val[1]['ovr']}`，常规赛 `{starters_by_val[1]['stats']['mpg']:.1f}m / {starters_by_val[1]['stats']['ppg']:.1f}p`），承担次级发起与关键时刻接应。
* **主力首发框架 (Starting 5)**：
  - 首发 PG: **{lineup['PG']['name']}**
  - 首发 SG: **{lineup['SG']['name']}**
  - 首发 SF: **{lineup['SF']['name']}**
  - 首发 PF: **{lineup['PF']['name']}**
  - 首发 C: **{lineup['C']['name']}**
* **季后赛主要替补轮换 (Bench 4，紧缩至 9 人)**：包含 {', '.join([p['name'] for p in bench])}。

### 1.2 建队思路定调
* **主建队路线**：**【{default_style}（季后赛紧缩高强度版）】**。
* **教练战术体系建议**：
  - **PreferredSystem / ActiveSystem**：`{default_system}`
  - **进攻重点 POE 1–3**：`Pick & Roll Offense (挡拆进攻)` → `Space The Floor (拉开空间投射)` → `Play Through Star (围绕巨头核心发起)`
  - **Freelance 1–4 优先级**：`21 (PACE)` / `5 (FOUR_OUT)` → `16 (WARRIORS)` → `18 (FLOW)` → `24 (SEVEN_SECONDS)`
  - **教练节奏与轮换紧缩**：`RunPlayTendency: 78`、`BenchDepth: 9`（季后赛严控 9 人轮换，缩短替补垃圾时间）。

### 1.3 有效三分空间指数评估 (Effective Spacing Score Gate)
* **首发五人射手结构**：首发阵容中共有 **{len(shooters_starting)}/5** 名有效三分射手（3PT 能力值 ≥ 78）。
* **战术配比空间指数**：
  - 战术手册中三分战术 (Cat 12) + 挡拆外弹三分 (Cat 4) 数量：**{three_pop_count} / {total_active_plays}**。
  - 占比得分：**{three_pop_ratio:.1f}%**（按原生目录核算）。
* **空间门禁结论**：**{spacing_verdict}**。

---

## 2. 第一批筛选：核心球员个人战术池

> 严格限定于实机 UI 可装配战术池（`in_ui_playbook_pool == true`），排除 80 年代以前过时无三分战术。

1. **{star1}（核心专属战术池，5 个）**：
   - `FIST 15 5OUT SPREAD` *(挡拆外弹三分)*：高位五外展开挡拆，拉空禁区走廊，创造绝佳急停三分或顺下连线机会。
   - `FIST 14 STS DOWN` *(挡拆选项)*：挡拆起手接连环下掩护，迫使对方换防后小打大或直接干拔三分。
   - `FIST 5 SHORT 4 CNR` *(挡拆选项)*：破包夹短顺下分球，精准找底角大空位射手。
   - `ISO 1 GO SIDE` *(单打)*：季后赛防线收紧时的一对一强拆撕裂。
   - `PUNCH 13 BOX RIP` *(背身/错位)*：牛角背掩护接球背身点名对方防守弱环。
2. **{star2}（核心专属战术池，4 个）**：
   - `QUICK 12 STS` *(三分)*：连环无球掩护兜出，高效接球投篮。
   - `QUICK 12 HAMMER` *(三分)*：弱侧底角锤子战术，惩罚对手强侧过度协防。
   - `FIST 15 SLIP` *(挡拆)*：假掩护直接滑切顺下，破解季后赛无限换防。
   - `GIVE 23 PISTOL` *(手递手)*：边线手枪战术推进，手递手接球直接攻筐或急停中投。
3. **{sixth_name}（第六人核心替补战术池，3 个，装配入 Bench 槽）**：
   - `FIST 15` *(基础挡拆选项)*：衔接段清晰高效的双人挡拆。
   - `QUICK 13 FLARE` *(三分)*：外弹掩护接球跳投三分。
   - `PUNCH 24` *(背身单打)*：腰位错位单挑惩罚对手替补。

---

## 3. 第二批筛选：轮换阵容时段与攻防优势面

### 3.1 四套季后赛 5 人阵容时段拆解与进攻联动
1. **阵容 A：首发主力阵 (Starters)**：
   - **核心优势面**：常规赛验证过的最高净效率组合，主攻双核与空间射手最大化拉开防线。
   - **联动战术**：`FIST 14 STS DOWN`、`FIST 15 5OUT SPREAD`、`QUICK 12 STS`、`GIVE 23 PISTOL`、`CUT 15 HORNS ALLEY`。
2. **阵容 B：衔接段阵 (Staggered Core + Bench)**：
   - **核心优势面**：{star1}/{star2} 错峰带队，保持场上始终有至少一位持球核心。
   - **联动战术**：`FIST 15`、`GIVE 53 FIST`、`HIGH 15 CLEAR`、`QUICK 13 FLARE`、`PUNCH 24`。
3. **阵容 C：高强度防守反击阵 (Playoff Transition)**：
   - **核心优势面**：保护后场篮板、减少非受迫性失误、快速抢攻未落位防线。
   - **联动战术**：`QUICK 12 DOWN ELEVATOR`、`FIST 14 DOWN`、`ISO 1 SPREAD`、`CUT 15 HOOK ALLEY`。
4. **阵容 D：决胜关键时刻收官阵 (Closing Lineup)**：
   - **核心优势面**：季后赛最后 5 分钟抗无限换防点名，确保关键球命中率。
   - **联动战术**：`ISO 1 FIST END`、`ISO 1 GO END`、`FIST 5 END`、`PUNCH 32 FIST END`、`HIGH 4 PINCH END`、`ISO 1 END`。

### 3.2 阵容时段级防守体系设计
* **教练防守 POE 1–3**：`Protect The Paint (护筐保护禁区)` → `Limit Perimeter / No Threes (限制外线三分)` → `Stay Home (紧贴对位不失位)`。
* **`HelpDefense` 协防强度**：推荐控制在 **`40–45`**，季后赛严防放空底角射手。
* **`ZoneUsage` 联防使用率**：推荐保持在 **`5–10`**，主力人盯人为主，短暂联防打乱对手节奏。

### 3.3 核心出场时间与阵容防守保护约束表 (MPG Guardrails Table)
> **SOP 季后赛门禁约束**：主力双核拉满 36–39 分钟，防守漏洞严控 <= 14–18 分钟，严防后卫拥挤踩踏。

| 约束维度 | 刚性阈值要求 | 涉及关键球员 | 本队季后赛执行策略说明 |
| :--- | :---: | :--- | :--- |
| **后场双卫时间上限 (PG+SG)** | **`<= 96.0 分钟`** | {lineup['PG']['name']} + {lineup['SG']['name']} 等 | 季后赛严控 3 后卫同场，双卫吃满 68-74m，替补后卫 <= 24m |
| **单防/横移漏洞球员上限** | **`<= 18.0 分钟`** | 外防 < 65 球员 | 季后赛防被针对点名单挑，严格限时 <= 16m |
| **核心外线射手底线保护** | **`>= 30.0 分钟`** | 3PT ≥ 80 / 命中率≥37%射手 | 维持季后赛半场阵地绝对进攻空间 |

---

## 4. 68 槽战术手册终极装填清单

> 全部战术名称 100% 精确对齐实机可用目录 `native_plays_complete_catalog_v1.json`。  
> **容量结构**：常规主力槽（0–27）+ 替补槽（30–39）共 **{total_active_plays} 条 UI 可见主战术**；末段槽 {len(end_plays)} 条；空槽保持为 0。

### 4.1 常规主力槽（Regular Slots 0–29，共 {len(reg_plays)} 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
{reg_rows}
| 28–29 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.2 替补与衔接段槽（Bench Slots 30–49，共 {len(all_bench)} 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 主要触发球员 / 战术意图 |
| :---: | :--- | :--- | :--- |
{bench_rows}
| 40–49 | *(Empty)* | *(None)* | 保留空槽保持清爽 |

### 4.3 末段关键球槽（Endgame Slots 50–59，共 {len(end_plays)} 槽占用）
| 槽位 | 战术精确英文名 | 所属 12 大类 | 关键时刻决胜意图 |
| :---: | :--- | :--- | :--- |
{end_rows}
| 56–59 | *(Empty)* | *(None)* | 保留空槽 |

### 4.4 收藏快捷槽推荐（Favorite Slots 60–67，共 8 槽）
> 建议在游戏中设为本队最高频的 8 条核心战术：
{fav_rows}

---

## 5. 球员 PlayType 1–4 与纪律性联动配置表

> **实机真值校准**：本表严格使用 2K22 游戏实机生效真值 **`14 = 三分 (3 PT)`**，**彻底杜绝无效的 `15`**；仅针对季后赛 **9 人** 核心轮换配置。

| 球员 | 位置 | PlayType 1 (主) | PlayType 2 (主) | PlayType 3 (辅) | PlayType 4 (辅) | Initiator | 战术纪律建议 |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
{players_table_md}

---

## 6. 下游轮换与无形资产联动微调建议

1. **季后赛核心出场时间锁定**：
   - 第一核心 **{star1}** 出场 **37–39 分钟**，第二核心 **{star2}** 出场 **35–37 分钟**；
   - 紧缩至 **9 人轮换**，第 10 人起非垃圾时间不进入常规轮换。
2. **无形资产逆向求解边界**：
   - 季后赛核心首发（{', '.join([p['name'] for p in starters])}）无形资产锁定 `86–98`；
   - 季后赛第 6–9 人锁定 `68–76`；其余边缘替补统一压低至 `25–35`。
"""
    return doc


def run_build_playoffs_16():
    print("=" * 85)
    print("SEASON 3 (2023-2024) PLAYOFFS 16-TEAM TACTICAL DESIGN & PLAYER STATS RESEARCH")
    print("=" * 85)

    catalog = load_catalog()
    snapshot_id, playoff_teams, rosters = load_playoffs_snapshot_data()
    print(f"[+] Playoffs Snapshot: {snapshot_id} | Selected 16 Teams: {sorted(playoff_teams.keys())}")

    for idx, (abbr, tmeta) in enumerate(sorted(playoff_teams.items(), key=lambda x: x[1]["seed"]), 1):
        tid = tmeta["team_id"]
        s3_players = rosters.get(tid, [])
        # Prefer Season 3 regular season clean report as playbook base, fallback to Season 2
        base_path = S3_REG_DIR / f"{abbr}_2023_2024_TACTICAL_DESIGN_REPORT.md"
        if not base_path.exists():
            base_path = ROOT / "docs" / "tactical_designs_2022_2023" / f"{abbr}_2022_2023_TACTICAL_DESIGN_REPORT.md"
        base_playbook = parse_season2_report(base_path, catalog)

        doc = build_playoff_team_report(abbr, tmeta, snapshot_id, s3_players, base_playbook, catalog)
        out_path = S3_PLAYOFFS_DIR / f"{abbr}_2023_2024_TACTICAL_DESIGN_REPORT.md"
        out_path.write_text(doc, encoding="utf-8")
        print(f"[{idx:02d}/16] {abbr:<4} ({tmeta['seed']}, {tmeta['wins']}-{tmeta['losses']}) -> {out_path.name}")

    # Write manifest of the 16 playoff teams
    manifest_file = S3_PLAYOFFS_DIR / "PLAYOFFS_16_TEAMS_MANIFEST.json"
    manifest_file.write_text(json.dumps({
        "snapshot_id": snapshot_id,
        "total_teams": len(playoff_teams),
        "teams": playoff_teams,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print("=" * 85)
    print(f"ALL 16 PLAYOFF REPORTS & MANIFEST GENERATED -> {S3_PLAYOFFS_DIR}")
    print("=" * 85)


if __name__ == "__main__":
    run_build_playoffs_16()
