# -*- coding: utf-8 -*-
"""
apply_season3_intangibles.py
=============================================================================
NBA 2K22 Season 3 (2023-2024) 30 队无形资产 (Intangibles) 与轮换时间调优引擎
严格以 docs/tactical_designs_2023_2024/ Section 3.3 与 Section 6 为基准：
1. 核心首发大核 (Core 1 / Core 2): Intangibles 92~98 (锁定 34~36 MPG)
2. 核心首发主力 (Starters 3-5): Intangibles 82~88 (保障 28~32 MPG)
3. 关键第六人/射手 (6th-7th): Intangibles 70~78 (维持 22~26 MPG)
4. 次级替补 (8th-9th): Intangibles 50~62 (维持 12~16 MPG)
5. 防守漏洞与深层替补 (10th-15th): Intangibles 25~38 (严控 <= 10 MPG，防崩溃)
6. CAS 校验立即回读，并双写至 league_state.sqlite 数据库
=============================================================================
"""
import os
import sys
import json
import re
import struct
import sqlite3
import argparse
import unicodedata
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from memory import GameMemory
from address_calibrator import AddressCalibrator

DB_PATH = Path(r"C:\nba2k22\saves\MyLEAGUE0005\league_state.sqlite")


def get_default_paths(season: str):
    season_under = season.replace("-", "_")
    reports_dir = ROOT / "docs" / f"tactical_designs_{season_under}"
    if season_under == "2023_2024":
        out_dir = Path(r"C:\nba2k22\exports\20261128_season3_intangibles_execution")
        sim_focus_dir = Path(r"C:\nba2k22\exports\20261128_season3_sim_focus_execution")
    else:
        today_tag = datetime.now().strftime("%Y%m%d")
        out_dir = Path(rf"C:\nba2k22\exports\{today_tag}_{season_under}_intangibles_execution")
        sim_focus_dir = Path(rf"C:\nba2k22\exports\{today_tag}_{season_under}_sim_focus_execution")
    return reports_dir, out_dir, sim_focus_dir


def norm_name(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    return "".join(ch for ch in s.lower() if ch.isalnum())


def parse_roles_from_report(report_path: Path):
    doc = report_path.read_text(encoding="utf-8")

    c1 = re.search(r"第一核心与进攻发动机\*\*：\*\*([^*]+)\*\*", doc)
    c2 = re.search(r"第二核心与二号终结点\*\*：\*\*([^*]+)\*\*", doc)
    c1_name = c1.group(1).strip() if c1 else None
    c2_name = c2.group(1).strip() if c2 else None

    starters = [m[1].strip() for m in re.findall(r"- 首发 (PG|SG|SF|PF|C):\s+\*\*([^*]+)\*\*", doc)]

    key_rotation = []
    rot_m = re.search(r"主要轮换席深度[^\n]*?包含\s*([^\n]+?)\s*等", doc)
    if rot_m:
        key_rotation = [p.strip() for p in rot_m.group(1).split(",") if len(p.strip()) > 2]

    return {
        "core1": c1_name,
        "core2": c2_name,
        "starters": starters,
        "rotation": key_rotation,
    }


def execute_intangibles_balance(
    commit: bool = False,
    season: str = "2023_2024",
    out_dir_override: str = None,
    sim_focus_dir_override: str = None,
):
    season_under = season.replace("-", "_")
    season_dash = season.replace("_", "-")
    reports_dir, default_out_dir, default_sim_dir = get_default_paths(season_under)
    out_dir = Path(out_dir_override) if out_dir_override else default_out_dir
    sim_focus_dir = Path(sim_focus_dir_override) if sim_focus_dir_override else default_sim_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 90)
    print(f"NBA 2K22 ({season_dash}) 30-TEAM INTANGIBLES & ROTATION BALANCE INJECTOR")
    print("=" * 90)
    print(f"[*] 执行模式: {'【正式热写入 COMMIT】' if commit else '【预览模式 DRY-RUN】'}")

    mem = GameMemory(process_name="NBA2K22.exe", read_only=not commit)
    calibrator = AddressCalibrator(mem)
    ok, _, teams = calibrator.check_and_calibrate_teams()
    assert ok and len(teams) == 30
    print(f"[+] 成功连接 NBA2K22.exe (PID: {mem.pid}), 30 支核心球队已锁定")

    receipt = {
        "timestamp": datetime.now().isoformat(),
        "pid": mem.pid,
        "mode": "COMMIT" if commit else "DRY_RUN",
        "season": season_dash,
        "total_teams": len(teams),
        "total_players_modified": 0,
        "teams_summary": [],
    }

    db_updates = []

    for tid in sorted(teams.keys()):
        tabbr = teams[tid]["abbreviation"]
        tname = teams[tid]["name"]
        taddr = teams[tid]["address"]

        rep_path = reports_dir / f"{tabbr}_{season_under}_TACTICAL_DESIGN_REPORT.md"
        roles = parse_roles_from_report(rep_path) if rep_path.exists() else {"core1": None, "core2": None, "starters": [], "rotation": []}
        c1_name = roles["core1"]
        c2_name = roles["core2"]
        starter_norms = {norm_name(s) for s in roles["starters"]}
        rot_norms = {norm_name(r) for r in roles["rotation"]}

        # 若 Sim Focus 存在第三核心且不与前二核心重复，作为 C3
        sim_spec_path = sim_focus_dir / f"{tabbr}_sim_focus_spec.json"
        c3_name = None
        if sim_spec_path.exists():
            sim_spec = json.loads(sim_spec_path.read_text(encoding="utf-8"))
            for opt in sim_spec.get("scoring_options", []):
                oname = opt.get("name")
                if oname and norm_name(oname) not in {norm_name(c1_name or ""), norm_name(c2_name or "")}:
                    c3_name = oname
                    break

        live_roster = []
        for slot in range(25):
            p_addr = mem.read_uint64(taddr + slot * 8)
            if p_addr > 0x10000:
                last = mem.read_bytes(p_addr + 0x00, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
                first = mem.read_bytes(p_addr + 0x28, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
                full = f"{first} {last}".strip()
                cur_raw = mem.read_bytes(p_addr + 1088, 1)[0]
                cur_inta = 25 + cur_raw // 3
                live_roster.append({
                    "slot": slot,
                    "addr": p_addr,
                    "name": full,
                    "cur_raw": cur_raw,
                    "cur_inta": cur_inta,
                })

        team_mods = 0
        team_player_records = []

        for p in live_roster:
            pname = p["name"]
            slot = p["slot"]
            norm_p = norm_name(pname)

            # 阶梯式无形资产标定逻辑 (严格对齐报告核心/首发/轮换，严禁按数组 slot<5 误判)
            is_c1 = c1_name and norm_name(c1_name) == norm_p
            is_c2 = c2_name and norm_name(c2_name) == norm_p
            is_c3 = c3_name and norm_name(c3_name) == norm_p
            is_starter = norm_p in starter_norms
            is_rot = norm_p in rot_norms

            if is_c1:
                target_inta = 96
                tier = "Core 1 (35m+)"
            elif is_c2:
                target_inta = 92
                tier = "Core 2 (34m+)"
            elif is_c3:
                target_inta = 88
                tier = "Core 3 (32m+)"
            elif is_starter:
                target_inta = 82
                tier = "Starter (28-30m)"
            elif is_rot:
                target_inta = 70
                tier = "6th/7th Man (22-26m)"
            elif slot <= 9:
                target_inta = 50
                tier = "Bench Rotation (12-16m)"
            else:
                target_inta = 28
                tier = "Deep Bench (<=8m)"

            target_raw = (target_inta - 25) * 3
            assert 0 <= target_raw <= 222

            if p["cur_raw"] != target_raw:
                if commit:
                    mem.write_bytes(p["addr"] + 1088, bytes([target_raw]))
                    rb_raw = mem.read_bytes(p["addr"] + 1088, 1)[0]
                    assert rb_raw == target_raw, f"[{tabbr}] {pname} Intangibles CAS fail!"
                team_mods += 1
                db_updates.append((target_raw, tid, pname))

            team_player_records.append({
                "name": pname,
                "slot": slot,
                "tier": tier,
                "before_inta": p["cur_inta"],
                "target_inta": target_inta,
                "target_raw": target_raw,
            })

        print(f"[{'COMMIT' if commit else 'PREVIEW'}] {tabbr:<4}: {team_mods:02d} players updated | C1: {c1_name} (96) | C2: {c2_name} (92) | C3: {c3_name} (88)")

        team_summary = {
            "team_id": tid,
            "abbreviation": tabbr,
            "team_name": tname,
            "modified_count": team_mods,
            "players": team_player_records,
        }
        receipt["teams_summary"].append(team_summary)
        receipt["total_players_modified"] += team_mods

        out_team = out_dir / f"{tabbr}_intangibles_spec.json"
        out_team.write_text(json.dumps(team_summary, ensure_ascii=False, indent=2), encoding="utf-8")

    # 双写持久化至 SQLite (动态绑定最新赛季快照并使用 raw_struct 全名匹配)
    if commit and db_updates and DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        snap_row = cursor.execute("""
            SELECT snapshot_id FROM monthly_snapshots
            WHERE snapshot_id LIKE ?
            ORDER BY rowid DESC LIMIT 1
        """, (f"{season_dash}%",)).fetchone()
        latest_snap = snap_row[0] if snap_row else f"{season_dash}_M01_NOV"
        db_synced = 0
        cursor.execute("SELECT team_id, roster_slot, player_name, raw_struct FROM player_source_details WHERE snapshot_id=?", (latest_snap,))
        rows = cursor.fetchall()
        for target_raw, target_tid, target_name in db_updates:
            t_norm = norm_name(target_name)
            for db_tid, slot, db_pname, r_struct in rows:
                if db_tid != target_tid or not r_struct or len(r_struct) <= 1088:
                    continue
                last = r_struct[0x00:0x28].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
                first = r_struct[0x28:0x50].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
                full_db = f"{first} {last}".strip() or db_pname
                if norm_name(full_db) == t_norm or norm_name(db_pname) == t_norm:
                    ba = bytearray(r_struct)
                    ba[1088] = target_raw
                    cursor.execute("""
                        UPDATE player_source_details
                        SET raw_struct=?
                        WHERE snapshot_id=? AND team_id=? AND roster_slot=?
                    """, (bytes(ba), latest_snap, db_tid, slot))
                    db_synced += 1
                    break
        conn.commit()
        conn.close()
        print(f"[+] SQLite 数据库 ({latest_snap}) 双写持久化同步成功: {db_synced} 名球员记录更新")

    out_receipt = out_dir / "30_TEAMS_SEASON3_INTANGIBLES_RECEIPT.json"
    out_receipt.write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=" * 90)
    print(f"ALL 30 TEAMS INTANGIBLES COMPLETED ({'COMMIT SUCCESS' if commit else 'DRY RUN VERIFIED'})")
    print(f"[*] Total Players Modified: {receipt['total_players_modified']}")
    print(f"[*] Receipt written to:     {out_receipt}")
    print("=" * 90)
    mem.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--commit", action="store_true", help="Perform real live memory writes")
    parser.add_argument("--dry-run", action="store_true", help="Preview only")
    parser.add_argument("--season", default="2023_2024", help="Season identifier (e.g. 2024_2025)")
    parser.add_argument("--out-dir", default=None, help="Override export directory")
    parser.add_argument("--sim-focus-dir", default=None, help="Override sim focus directory")
    args = parser.parse_args()

    commit = args.commit and not args.dry_run
    execute_intangibles_balance(
        commit=commit,
        season=args.season,
        out_dir_override=args.out_dir,
        sim_focus_dir_override=args.sim_focus_dir,
    )
