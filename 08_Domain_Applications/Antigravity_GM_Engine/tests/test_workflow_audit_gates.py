"""Offline unit tests for evidence-driven domain workflow audit gates."""
import json
import sqlite3
import struct
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ENGINE_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import audit_workflow_deliverables as awd  # noqa: E402


def _make_raw_player(full_name: str, pos_id: int, inta: int, foul: int = 40, roll_pop: int = 50, uid: int = 1001, age_year: int = 1996) -> bytes:
    parts = full_name.split(" ", 1)
    first = parts[0]
    last = parts[1] if len(parts) > 1 else ""
    buf = bytearray(1220)
    buf[0x00:0x28] = last.encode("utf-16le")[:40].ljust(40, b"\x00")
    buf[0x28:0x50] = first.encode("utf-16le")[:40].ljust(40, b"\x00")
    # DOB bit-packing at 0x6E..0x70
    buf[0x6E:0x70] = struct.pack("<H", (1 << 12) | age_year)
    buf[0x70] = 15
    # Peak age 25..33 preserving low 4 bits = 0x05
    buf[0x72:0x74] = struct.pack("<H", 0x0005 | (25 << 4) | (33 << 10))
    struct.pack_into("<I", buf, 0xF4, uid)
    buf[0xF9] = pos_id
    buf[1088] = (inta - 25) * 3
    buf[1112 + 67] = roll_pop
    buf[1112 + 97] = foul
    buf[1112 + 98] = 15
    return bytes(buf)


def _create_synthetic_db(db_path: Path, snap_id: str = "2023-2024_M02_DEC") -> None:
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("CREATE TABLE teams (team_id INTEGER PRIMARY KEY, abbreviation TEXT, name TEXT)")
    cur.execute("CREATE TABLE monthly_snapshots (snapshot_id TEXT, season_year INTEGER)")
    cur.execute("CREATE TABLE player_source_details (snapshot_id TEXT, team_id INTEGER, roster_slot INTEGER, player_name TEXT, details_json TEXT, raw_struct BLOB)")
    cur.execute("INSERT INTO teams VALUES (14, 'NYK', 'New York Knicks')")
    cur.execute("INSERT INTO monthly_snapshots VALUES (?, 2024)", (snap_id,))

    players = [
        ("Jalen Brunson", 0, 96, 88, 76),
        ("Donte DiVincenzo", 1, 88, 93, 76),
        ("OG Anunoby", 2, 82, 83, 86),
        ("Julius Randle", 3, 92, 86, 70),
        ("Mitchell Robinson", 4, 82, 25, 72),
    ]
    for idx, (name, pos_id, inta, tp, pdef) in enumerate(players):
        details = {"attributes": {"3pt_shot": {"value": tp}, "perimeter_defense": {"value": pdef}, "intangibles": {"value": inta}}}
        raw = _make_raw_player(name, pos_id, inta, uid=2000 + idx)
        cur.execute("INSERT INTO player_source_details VALUES (?, 14, ?, ?, ?, ?)", (snap_id, idx, name, json.dumps(details), raw))
    conn.commit()
    conn.close()


class WorkflowAuditGatesTests(unittest.TestCase):
    def test_detects_duplicate_starter_stale_snapshot_and_false_spacing_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            db_path = tmp_dir / "league.sqlite"
            _create_synthetic_db(db_path, "2023-2024_M02_DEC")

            conn = sqlite3.connect(db_path)
            latest_id, s_year = awd.resolve_latest_snapshot(conn, "2023_2024")
            rosters = awd.load_authoritative_rosters(conn, latest_id, s_year)
            conn.close()

            catalog = {
                "CUT 2 DIVE 4 OUT": {"native_category_id": 9, "in_ui_playbook_pool": True},
                "FIST 15 DELAY GIVE": {"native_category_id": 10, "in_ui_playbook_pool": True},
                "FLOPPY": {"native_category_id": 12, "in_ui_playbook_pool": True},
                "FIST 15": {"native_category_id": 5, "in_ui_playbook_pool": True},
            }

            reports_dir = tmp_dir / "reports"
            reports_dir.mkdir()
            bad_doc = """# NYK
> **数据基准**：`2023-2024_M01_NOV`
## 1. 球队风格诊断与建队思路
* **第一核心与进攻发动机**：**Jalen Brunson**（88）
* **第二核心与二号终结点**：**Julius Randle**（85）
  - 首发 PG: **Jalen Brunson**
  - 首发 SG: **Donte DiVincenzo**
  - 首发 SF: **OG Anunoby**
  - 首发 PF: **Julius Randle**
  - 首发 C:  **OG Anunoby**
- **PreferredSystem / ActiveSystem**：`Pace & Space`
- 占比得分：**25.0%**
【有效三分空间指数门禁: PASS 达标】
## 2. 第一批筛选：核心球员个人战术池
## 3. 第二批筛选：轮换阵容时段与攻防优势面
## 4. 68 槽战术手册终极装填清单
| 0 | `FIST 15` | 挡拆 | 测试 |
| 36 | `CUT 5 OUT` | 切入 | 容灾 |
| 37 | `21 DELAY GIVE` | 手递手 | 容灾 |
| 38 | `FLOPPY` | 三分 | 容灾 |
| 39 | `FIST 15` | 挡拆 | 容灾 |
## 5. 球员 PlayType 1–4 与纪律性联动配置表
| **Jalen Brunson** | PG | `4 (P&R)` | `14 (3 PT)` | `11` | `12` | `True` | `82` |
## 6. 下游轮换与无形资产联动微调建议
"""
            (reports_dir / "NYK_2023_2024_TACTICAL_DESIGN_REPORT.md").write_text(bad_doc, encoding="utf-8")

            findings = []
            awd.audit_tactical_task("2023_2024", rosters, latest_id, catalog, reports_dir, None, findings, team_filter="NYK")
            ids = {f["test_id"] for f in findings}

            self.assertIn("TEST-TAC-02-SNAPSHOT-FRESHNESS", ids)
            self.assertIn("TEST-TAC-03-STARTER-UNIQUENESS", ids)
            self.assertIn("TEST-TAC-05-INDEPENDENT-SPACING-RECALC", ids)
            self.assertEqual(awd.compute_verdict(findings), "FIX_REQUIRED")

    def test_rejects_f4_zero_anchor_and_foul_over_50(self):
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "league.sqlite"
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute("CREATE TABLE teams (team_id INTEGER PRIMARY KEY, abbreviation TEXT, name TEXT)")
            cur.execute("CREATE TABLE monthly_snapshots (snapshot_id TEXT, season_year INTEGER)")
            cur.execute("CREATE TABLE player_source_details (snapshot_id TEXT, team_id INTEGER, roster_slot INTEGER, player_name TEXT, details_json TEXT, raw_struct BLOB)")
            cur.execute("INSERT INTO teams VALUES (14, 'NYK', 'New York Knicks')")
            cur.execute("INSERT INTO monthly_snapshots VALUES ('2023-2024_M02_DEC', 2024)")
            bad_raw = _make_raw_player("Broken Player", 0, 80, foul=72, roll_pop=0, uid=0)
            cur.execute("INSERT INTO player_source_details VALUES ('2023-2024_M02_DEC', 14, 0, 'Broken Player', '{}', ?)", (bad_raw,))
            conn.commit()
            rosters = awd.load_authoritative_rosters(conn, "2023-2024_M02_DEC", 2024)
            conn.close()

            findings = []
            awd.audit_tendencies_training_task(rosters, None, findings, team_filter="NYK")
            awd.audit_offseason_draft_task("2023_2024", rosters, findings, team_filter="NYK")
            ids = {f["test_id"] for f in findings}
            self.assertIn("TEST-TT-01-FOUL-SAFETY-CEILING", ids)
            self.assertIn("TEST-OD-01-IMMUTABLE-ANCHORS-INTACT", ids)
            self.assertEqual(awd.compute_verdict(findings), "REJECT")

    def test_rejects_core_scorer_pure_defensive_training_and_low_touches(self):
        with tempfile.TemporaryDirectory() as tmp:
            exp_dir = Path(tmp)
            spec = {
                "players": [
                    {
                        "name": "Michael Jordan",
                        "role_tier": "C1",
                        "age": 23,
                        "shot_tendency": 60,
                        "touches": 50,
                        "training": {"target_type": 3, "target_intensity": 3, "is_overriden": 1},
                    }
                ]
            }
            (exp_dir / "CHI_tendencies_training_spec.json").write_text(json.dumps(spec), encoding="utf-8")
            findings = []
            awd.audit_tendencies_training_task({}, exp_dir, findings, team_filter="CHI")
            ids = {f["test_id"] for f in findings}
            self.assertIn("TEST-TT-05-CORE-SCORER-NOT-PURE-DEFENSIVE-TRAINING", ids)
            self.assertIn("TEST-SIM-05-CORE-TOUCHES-FLOOR", ids)
            self.assertEqual(awd.compute_verdict(findings), "FIX_REQUIRED")


if __name__ == "__main__":
    unittest.main()
