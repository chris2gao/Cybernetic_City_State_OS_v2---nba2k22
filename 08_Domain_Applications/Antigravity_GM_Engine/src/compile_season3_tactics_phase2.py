# -*- coding: utf-8 -*-
"""
compile_season3_tactics_phase2.py
=============================================================================
NBA 2K22 Season 3 (2023-2024) 全联盟 30 支球队战术体系 Phase 2 确定性编译器
读取：
1. 30 支球队 Season 3 报告 (docs/tactical_designs_2023_2024/<TEAM>_2023_2024_TACTICAL_DESIGN_REPORT.md)
2. C:\\nba2k22\\saves\\MyLEAGUE0005\\league_state.sqlite (coaching_team_observations 揭幕日快照)
3. web_gm/knowledge/plays/native_plays_complete_catalog_v1.json
4. config/coach_tactics_profile.json

输出：
C:\\nba2k22\\exports\\20261128_season3_30_teams_tactical_phase2\\<TEAM>_spec.json
以及 manifest.json (30 队汇总与唯一 PlaybookID 校验结果)
=============================================================================
"""
import os
import sys
import json
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "web_gm" / "knowledge" / "plays" / "native_plays_complete_catalog_v1.json"
PROFILE_PATH = ROOT / "config" / "coach_tactics_profile.json"
REPORTS_DIR = ROOT / "docs" / "tactical_designs_2023_2024"
DB_PATH = Path(r"C:\nba2k22\saves\MyLEAGUE0005\league_state.sqlite")
OUT_DIR = Path(r"C:\nba2k22\exports\20261128_season3_30_teams_tactical_phase2")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 30 队严格 1-to-1 独占 Playbook enum_id 映射
EXCLUSIVE_PLAYBOOK_ENUM = {
    "PHI": 0,   # 76ers Playbook
    "MIL": 1,   # Bucks Playbook
    "CHI": 2,   # Bulls Playbook
    "CLE": 3,   # Cavaliers Playbook
    "BOS": 4,   # Celtics Playbook
    "LAC": 5,   # Clippers Playbook
    "MEM": 6,   # Grizzlies Playbook
    "ATL": 7,   # Hawks Playbook
    "MIA": 8,   # Heat Playbook
    "CHA": 9,   # Hornets Playbook
    "UTA": 10,  # Jazz Playbook
    "SAC": 11,  # Kings Playbook
    "NYK": 12,  # Knicks Playbook
    "LAL": 13,  # Lakers Playbook
    "ORL": 14,  # Magic Playbook
    "DAL": 15,  # Mavericks Playbook
    "BKN": 16,  # Nets Playbook
    "DEN": 17,  # Nuggets Playbook
    "IND": 18,  # Pacers Playbook
    "NOP": 19,  # Pelicans Playbook
    "DET": 20,  # Pistons Playbook
    "TOR": 21,  # Raptors Playbook
    "HOU": 22,  # Rockets Playbook
    "SAS": 23,  # Spurs Playbook
    "PHX": 24,  # Suns Playbook
    "OKC": 25,  # Thunder Playbook
    "MIN": 26,  # Timberwolves Playbook
    "POR": 27,  # Trail Blazers Playbook
    "GSW": 28,  # Warriors Playbook
    "WAS": 29,  # Wizards Playbook
}

# 容灾套件及战术名称规范别名映射 (将规范概念战术名映射至实机 100% 可用原生目录真实战术)
PLAY_NAME_ALIASES = {
    "CUT 5 OUT": "CUT 2 DIVE 4 OUT",
    "21 DELAY GIVE": "FIST 15 DELAY GIVE",
}


def parse_range_or_int(s: str):
    m = re.search(r"(\d+)\s*[–\-~]\s*(\d+)", s)
    if m:
        return (int(m.group(1)) + int(m.group(2))) // 2
    m2 = re.search(r"(\d+)", s)
    return int(m2.group(1)) if m2 else None


def load_db_coaching_and_teams(season: str = "2023_2024"):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT team_id, abbreviation, name FROM teams")
    teams = {r[1]: (r[0], r[2]) for r in cursor.fetchall()}

    season_dash = season.replace("_", "-")
    snap_row = cursor.execute("""
        SELECT snapshot_id FROM monthly_snapshots
        WHERE snapshot_id LIKE ?
        ORDER BY rowid DESC LIMIT 1
    """, (f"{season_dash}%",)).fetchone()
    latest_snap = snap_row[0] if snap_row else f"{season_dash}_M01_NOV"
    cursor.execute("SELECT team_id, observation_json FROM coaching_team_observations WHERE snapshot_id=?", (latest_snap,))
    coach_obs = {}
    for tid, obs in cursor.fetchall():
        d = json.loads(obs) if obs else {}
        coach_obs[tid] = d.get("values", {})
    conn.close()
    return teams, coach_obs


def parse_report_to_spec(team: str, report_path: Path, team_id: int, coach_vals: dict, by_name: dict, phase: str = "regular") -> dict:
    doc = report_path.read_text(encoding="utf-8")

    # 1. 解析 68 槽 Playbook
    slots_map = {}
    for line in doc.splitlines():
        if "|" not in line:
            continue
        m = re.match(r"^\|\s*(\d{1,2})\s*\|", line.strip())
        if m:
            s = int(m.group(1))
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            for c in cols[1:]:
                bt = re.search(r"`([^`]+)`", c)
                cand = bt.group(1) if bt else c
                if cand in PLAY_NAME_ALIASES:
                    cand = PLAY_NAME_ALIASES[cand]
                if cand in by_name:
                    slots_map[s] = cand
                    break

    # 4.4 提取收藏快捷槽 60..67
    fav_count = sum(1 for s in range(60, 68) if s in slots_map)
    if fav_count < 8:
        sec44 = ""
        m44 = re.search(r"###\s*4\.4[^\n]*\n(.*?)(?=\n##\s|\Z)", doc, re.S)
        if m44:
            sec44 = m44.group(1)
        fav_list = []
        for line in sec44.splitlines():
            for bt in re.findall(r"`([^`]+)`", line):
                if bt in by_name and bt not in fav_list:
                    fav_list.append(bt)
        # 若仍不足 8 条，从前 28 槽常规战术中选出 8 条
        if len(fav_list) < 8:
            for s in range(30):
                if s in slots_map and slots_map[s] not in fav_list:
                    fav_list.append(slots_map[s])
                    if len(fav_list) == 8:
                        break
        for i in range(min(8, len(fav_list))):
            slots_map[60 + i] = fav_list[i]

    rb_slots = [s for s in range(0, 50) if s in slots_map]
    end_slots = [s for s in range(50, 60) if s in slots_map]
    fav_slots = [s for s in range(60, 68) if s in slots_map]

    assert 36 <= len(rb_slots) <= 50, f"{team}: expected 36..50 Regular+Bench plays, got {len(rb_slots)}"
    assert 4 <= len(end_slots) <= 10, f"{team}: expected 4..10 Endgame plays, got {len(end_slots)}"
    assert len(fav_slots) == 8, f"{team}: expected 8 Favorite plays, got {len(fav_slots)}"

    ordered_slots = []
    for s in range(68):
        if s in slots_map:
            name = slots_map[s]
            p = by_name[name]
            ordered_slots.append({
                "slot": s,
                "name": name,
                "native_crc": p["native_crc"],
                "crc_hex": p["crc_hex"],
                "cat_id": p["native_category_id"],
            })
        else:
            ordered_slots.append({
                "slot": s,
                "name": None,
                "native_crc": 0,
                "crc_hex": "0x00000000",
                "cat_id": 0,
            })

    # 2. 解析 Section 5 球员 PlayType 1-4 与 Initiator
    sec5 = doc.split("## 5.")[-1].split("## 6.")[0] if "## 5." in doc else ""
    player_playtypes = []
    for line in sec5.splitlines():
        if "|" not in line:
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) >= 7 and not cols[0].startswith("---") and not cols[0].startswith(":---") and "球员" not in cols[0]:
            pname = re.sub(r"\*+", "", cols[0]).strip()
            pts = []
            for c in cols[2:6]:
                mm = re.search(r"(\d+)", c)
                pts.append(int(mm.group(1)) if mm else 0)
            assert all(0 <= x <= 14 for x in pts), f"{team} {pname}: invalid PlayType {pts} (15 forbidden!)"
            init = "true" in cols[6].lower()
            player_playtypes.append({
                "name": pname,
                "slot_values": {"1": pts[0], "2": pts[1], "3": pts[2], "4": pts[3]},
                "initiator": init,
            })
    assert len(player_playtypes) >= 8, f"{team}: too few players parsed ({len(player_playtypes)})"

    # 3. 教练设置与 POE (从报告 Section 1 解析体系并映射 ActiveSystem)
    system_map = [
        ("Triangle", 5),
        ("Seven Seconds", 6),
        ("Post Centric", 4),
        ("Perimeter Centric", 3),
        ("Pace & Space", 2),
        ("Grit & Grind", 1),
        ("Defense", 7),
        ("Balanced", 0),
    ]
    parsed_sys = None
    sec1 = doc.split("## 2.")[0] if "## 2." in doc else doc[:1500]
    for s_name, s_code in system_map:
        if s_name in sec1:
            parsed_sys = s_code
            break

    settings = {
        "PlaybookID": EXCLUSIVE_PLAYBOOK_ENUM[team],
        "PreferredSystem": parsed_sys if parsed_sys is not None else coach_vals.get("PreferredSystem", 0),
        "ActiveSystem": parsed_sys if parsed_sys is not None else coach_vals.get("ActiveSystem", 0),
        "FreelanceType": coach_vals.get("FreelanceType", 0),
        "FreelanceType2": coach_vals.get("FreelanceType2", 0),
        "FreelanceType3": coach_vals.get("FreelanceType3", 0),
        "FreelanceType4": coach_vals.get("FreelanceType4", 0),
        "RunPlayTendency": min(76, max(70, int(coach_vals.get("RunPlayTendency", 75)))),
        "HelpDefense": coach_vals.get("HelpDefense", 50),
        "ZoneUsage": coach_vals.get("ZoneUsage", 10),
        "Tempo": coach_vals.get("Tempo", 55),
        "BenchDepth": 8 if phase == "playoffs" else 9,
        "BenchUtilization": 52 if phase == "playoffs" else 60,
    }
    poe = {
        "POEOffense": coach_vals.get("POEOffense", 0),
        "POEOffense2": coach_vals.get("POEOffense2", 0),
        "POEOffense3": coach_vals.get("POEOffense3", 0),
        "POEOffense4": coach_vals.get("POEOffense4", 0),
        "POEDefense": coach_vals.get("POEDefense", 0),
        "POEDefense2": coach_vals.get("POEDefense2", 0),
        "POEDefense3": coach_vals.get("POEDefense3", 0),
        "POEDefense4": coach_vals.get("POEDefense4", 0),
    }

    # 从报告 1.2 精准解析连续派生的全维度教练滑块 (RunPlayTendency / Tempo / BenchDepth / BenchUtilization / ZoneUsage / HelpDefense)
    m_run = re.search(r"RunPlayTendency:\s*(\d+)", doc)
    if m_run:
        settings["RunPlayTendency"] = min(76, max(70, int(m_run.group(1))))
    m_tempo = re.search(r"Tempo:\s*(\d+)(?:\s*[–\-~]\s*(\d+))?", doc)
    if m_tempo:
        t1 = int(m_tempo.group(1))
        t2 = int(m_tempo.group(2)) if m_tempo.group(2) else t1
        settings["Tempo"] = max(40, min(95, (t1 + t2) // 2))
    m_bd = re.search(r"BenchDepth:\s*(\d+)", doc)
    if m_bd:
        settings["BenchDepth"] = 8 if phase == "playoffs" else max(8, min(10, int(m_bd.group(1))))
    m_bu = re.search(r"BenchUtilization:\s*(\d+)", doc)
    if m_bu:
        bu_val = max(45, min(75, int(m_bu.group(1))))
        settings["BenchUtilization"] = min(52, bu_val) if phase == "playoffs" else bu_val
    m_zn = re.search(r"ZoneUsage:\s*(\d+)", doc)
    if m_zn:
        settings["ZoneUsage"] = max(0, min(100, int(m_zn.group(1))))
    m_hd = re.search(r"HelpDefense:\s*(\d+)", doc)
    if m_hd:
        settings["HelpDefense"] = max(0, min(100, int(m_hd.group(1))))

    # 从报告 3.2 提取 HelpDefense / ZoneUsage (如未在 1.2 出现时补充)
    sec32 = ""
    m32 = re.search(r"###\s*3\.2[^\n]*\n(.*?)(?=\n##\s|\Z)", doc, re.S)
    if m32:
        sec32 = m32.group(1)

    for line in sec32.splitlines():
        if not m_hd and "HelpDefense" in line:
            v = parse_range_or_int(line.split("HelpDefense")[-1])
            if v is not None and 0 <= v <= 100:
                settings["HelpDefense"] = v
        if not m_zn and "ZoneUsage" in line:
            v = parse_range_or_int(line.split("ZoneUsage")[-1])
            if v is not None and 0 <= v <= 100:
                settings["ZoneUsage"] = v

    return {
        "team_id": team_id,
        "abbreviation": team,
        "playbook_enum_id": EXCLUSIVE_PLAYBOOK_ENUM[team],
        "playbook_slots_ordered": ordered_slots,
        "player_playtypes": player_playtypes,
        "coach_targets": {
            "team_id": team_id,
            "abbreviation": team,
            "playbook_enum_id": EXCLUSIVE_PLAYBOOK_ENUM[team],
            "settings": settings,
            "poe": poe,
        },
        "stats": {
            "reg_bench_count": len(rb_slots),
            "endgame_count": len(end_slots),
            "favorite_count": len(fav_slots),
            "player_count": len(player_playtypes),
        }
    }


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--season", default="2023_2024")
    parser.add_argument("--phase", choices=["regular", "playoffs"], default="regular")
    parser.add_argument("--out-dir", default=None)
    args = parser.parse_args()

    s_under = args.season.replace("-", "_")
    s_dash = args.season.replace("_", "-")

    if args.phase == "playoffs":
        reports_dir = ROOT / "docs" / f"tactical_designs_{s_under}_playoffs"
        out_dir = Path(args.out_dir) if args.out_dir else Path(r"C:\nba2k22\exports\20261204_season3_playoffs_tactical_phase2")
        out_dir.mkdir(parents=True, exist_ok=True)
        mf_path = reports_dir / "PLAYOFFS_16_TEAMS_MANIFEST.json"
        target_teams = sorted(json.loads(mf_path.read_text(encoding="utf-8"))["teams"].keys())
    else:
        reports_dir = ROOT / "docs" / f"tactical_designs_{s_under}"
        out_dir = Path(args.out_dir) if args.out_dir else (OUT_DIR if s_under == "2023_2024" else Path(rf"C:\nba2k22\exports\20261208_{s_under}_30_teams_tactical_phase2"))
        out_dir.mkdir(parents=True, exist_ok=True)
        target_teams = sorted(EXCLUSIVE_PLAYBOOK_ENUM.keys())

    print("=" * 80)
    print(f"NBA 2K22 SEASON ({s_dash}) {len(target_teams)}-TEAM PHASE 2 DETERMINISTIC COMPILER ({args.phase.upper()})")
    print("=" * 80)

    cat = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    by_name = {p["name"]: p for p in cat["plays"]}
    teams, coach_obs = load_db_coaching_and_teams(s_under)

    manifest = []
    used_playbooks = set()

    for team in target_teams:
        rep_path = reports_dir / f"{team}_{s_under}_TACTICAL_DESIGN_REPORT.md"
        assert rep_path.exists(), f"Missing report for {team} at {rep_path}"

        tid = teams[team][0]
        c_vals = coach_obs.get(tid, {})
        spec = parse_report_to_spec(team, rep_path, tid, c_vals, by_name, phase=args.phase)

        pb_enum = spec["playbook_enum_id"]
        assert pb_enum not in used_playbooks, f"Duplicate Playbook enum_id {pb_enum} for team {team}!"
        used_playbooks.add(pb_enum)

        out_spec_path = out_dir / f"{team}_spec.json"
        out_spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")

        manifest.append({
            "team": team,
            "team_id": tid,
            "playbook_enum_id": pb_enum,
            "reg_bench_count": spec["stats"]["reg_bench_count"],
            "endgame_count": spec["stats"]["endgame_count"],
            "favorite_count": spec["stats"]["favorite_count"],
            "player_count": spec["stats"]["player_count"],
            "spec_path": str(out_spec_path),
        })
        print(f"[OK] {team:<4} (ID {tid:02d}) -> Playbook {pb_enum:02d} | Plays: {spec['stats']['reg_bench_count']}+{spec['stats']['endgame_count']}+{spec['stats']['favorite_count']} | Players: {spec['stats']['player_count']}")

    assert len(used_playbooks) == len(target_teams), f"Expected {len(target_teams)} unique playbooks, got {len(used_playbooks)}"
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print("=" * 80)
    print(f"SUCCESS: {len(target_teams)} teams compiled to {out_dir}")
    print(f"Manifest written to: {manifest_path}")
    print("=" * 80)


if __name__ == "__main__":
    main()
