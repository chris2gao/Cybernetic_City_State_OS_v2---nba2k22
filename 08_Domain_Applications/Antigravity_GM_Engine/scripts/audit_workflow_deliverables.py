#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_workflow_deliverables.py
=============================================================================
NBA 2K22 领域任务七阶段 Workflow 独立审核与证据驱动冻结测试引擎 (Stage 04 / 07)
严格遵循:
  - 01_os/01_workflow/04_测试生成/README.md (测试由第三方客观证据推导，不由 B 推导)
  - 01_os/01_workflow/07_测试执行/README.md (审核不只是看灯；统一结论 PASS/FIX_REQUIRED/REJECT)
  - 08_Domain_Applications/Antigravity_GM_Engine/docs/99_WORKFLOW_AUDIT_AND_TEST_GATES_STANDARD.md

覆盖五大领域任务族:
  1. tactical            (TASK-AUDIT-ANNUAL-TEAM-TACTICAL-V1)
  2. sim_focus           (TASK-AUDIT-SIM-GAMEPLAN-FOCUS-V1)
  3. intangibles         (TASK-AUDIT-INTANGIBLES-ROTATION-V1)
  4. tendencies_training (TASK-AUDIT-TENDENCIES-TRAINING-V1)
  5. offseason_draft     (TASK-AUDIT-OFFSEASON-AND-DRAFT-V1)
=============================================================================
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import struct
import sys
import unicodedata
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ENGINE_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ENGINE_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

DEFAULT_DB_PATH = Path(r"C:\nba2k22\saves\MyLEAGUE0005\league_state.sqlite")
DEFAULT_EXPORTS_ROOT = Path(r"C:\nba2k22\exports")
DEFAULT_CATALOG_PATH = ENGINE_ROOT / "web_gm" / "knowledge" / "plays" / "native_plays_complete_catalog_v1.json"

ALL_30_TEAMS = [
    "ATL", "BKN", "BOS", "CHA", "CHI", "CLE", "DAL", "DEN", "DET", "GSW",
    "HOU", "IND", "LAC", "LAL", "MEM", "MIA", "MIL", "MIN", "NOP", "NYK",
    "OKC", "ORL", "PHI", "PHX", "POR", "SAC", "SAS", "TOR", "UTA", "WAS",
]

PLAY_NAME_ALIASES = {
    "CUT 5 OUT": "CUT 2 DIVE 4 OUT",
    "21 DELAY GIVE": "FIST 15 DELAY GIVE",
}

SPACING_SYSTEMS = {"Pace & Space", "Seven Seconds", "Perimeter Centric"}
POS_NAMES = {0: "PG", 1: "SG", 2: "SF", 3: "PF", 4: "C"}

REQUIRED_TACTICAL_SECTIONS = [
    "## 1. 球队风格诊断与建队思路",
    "## 2. 第一批筛选：核心球员个人战术池",
    "## 3. 第二批筛选：轮换阵容时段与攻防优势面",
    "## 4. 68 槽战术手册终极装填清单",
    "## 5. 球员 PlayType 1–4 与纪律性联动配置表",
    "## 6. 下游轮换与无形资产联动微调建议",
]

FALLBACK_KIT_PLAYS = ["CUT 5 OUT", "21 DELAY GIVE", "FLOPPY", "FIST 15"]


def norm_name(s: str) -> str:
    """Normalize player name to lowercase ASCII alphanumerics for robust comparison."""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    return "".join(ch for ch in s.lower() if ch.isalnum())


def season_dash(season: str) -> str:
    return season.replace("_", "-")


def season_under(season: str) -> str:
    return season.replace("-", "_")


def decode_utf16_name(raw: Optional[bytes], fallback: str) -> str:
    """Decode full player name from raw_struct[0x00:0x50] to avoid DB truncated names."""
    if not raw or len(raw) < 0x50:
        return fallback
    last = raw[0x00:0x28].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
    first = raw[0x28:0x50].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
    full = f"{first} {last}".strip()
    return full if full else fallback


def decode_dob_age(raw: Optional[bytes], season_year: int) -> Optional[int]:
    if not raw or len(raw) <= 0x70:
        return None
    try:
        year = int.from_bytes(raw[0x6E:0x70], "little") & 0xFFF
        month = raw[0x6F] >> 4
        day = raw[0x70] & 31
        date(year, month, day)
        return (season_year - 1) - year
    except ValueError:
        return None


def compute_verdict(findings: List[Dict[str, Any]]) -> str:
    """Map findings severities to unified OS Stage 07 review verdict."""
    severities = {f["severity"] for f in findings}
    if "reject" in severities:
        return "REJECT"
    if "blocker" in severities:
        return "FIX_REQUIRED"
    if "warning" in severities:
        return "PASS_WITH_NON_BLOCKING_NOTES"
    return "PASS"


def add_finding(
    findings: List[Dict[str, Any]],
    task_family: str,
    test_id: str,
    severity: str,
    scope: str,
    message: str,
    invalidate_target: str,
    evidence: Optional[Dict[str, Any]] = None,
) -> None:
    findings.append({
        "task_family": task_family,
        "test_id": test_id,
        "severity": severity,
        "scope": scope,
        "message": message,
        "invalidate_target": invalidate_target,
        "evidence": evidence or {},
    })


def resolve_latest_snapshot(conn: sqlite3.Connection, season: str) -> Optional[Tuple[str, int]]:
    """Return (snapshot_id, season_year) for the latest snapshot matching the target season."""
    s_dash = season_dash(season)
    cur = conn.cursor()
    row = cur.execute(
        """
        SELECT snapshot_id, season_year
        FROM monthly_snapshots
        WHERE snapshot_id LIKE ?
        ORDER BY rowid DESC LIMIT 1
        """,
        (f"{s_dash}%",),
    ).fetchone()
    if row:
        return row[0], int(row[1])
    fallback = cur.execute(
        "SELECT snapshot_id, season_year FROM monthly_snapshots ORDER BY rowid DESC LIMIT 1"
    ).fetchone()
    return (fallback[0], int(fallback[1])) if fallback else None


def load_authoritative_rosters(
    conn: sqlite3.Connection, snapshot_id: str, season_year: int
) -> Dict[str, Dict[str, Any]]:
    """Load authoritative per-team rosters and player records from SQLite snapshot."""
    cur = conn.cursor()
    team_rows = cur.execute("SELECT team_id, abbreviation, name FROM teams").fetchall()
    tid_to_abbr = {int(tid): abbr for tid, abbr, _ in team_rows}
    rosters: Dict[str, Dict[str, Any]] = {
        abbr: {"team_id": int(tid), "name": name, "players": []}
        for tid, abbr, name in team_rows
    }

    rows = cur.execute(
        """
        SELECT team_id, roster_slot, player_name, details_json, raw_struct
        FROM player_source_details
        WHERE snapshot_id=?
        ORDER BY team_id, roster_slot
        """,
        (snapshot_id,),
    ).fetchall()

    for tid, slot, db_name, d_json, raw in rows:
        abbr = tid_to_abbr.get(int(tid))
        if not abbr:
            continue
        details = json.loads(d_json) if d_json else {}
        attrs = {k: v.get("value") for k, v in details.get("attributes", {}).items() if isinstance(v, dict)}
        full_name = decode_utf16_name(raw, db_name)
        pos_id = raw[0xF9] & 0x07 if raw and len(raw) > 0xF9 else 2
        pos = POS_NAMES.get(pos_id, "SF")
        age = decode_dob_age(raw, season_year)

        inta_raw = raw[1088] if raw and len(raw) > 1088 else None
        inta_val = (25 + inta_raw // 3) if inta_raw is not None else attrs.get("intangibles")

        peak_u16 = struct.unpack_from("<H", raw, 0x72)[0] if raw and len(raw) >= 0x74 else None
        peak_start = ((peak_u16 >> 4) & 0x3F) if peak_u16 is not None else None
        peak_end = ((peak_u16 >> 10) & 0x3F) if peak_u16 is not None else None

        f4_uid = struct.unpack_from("<I", raw, 0xF4)[0] if raw and len(raw) >= 0xF8 else None
        p88 = struct.unpack_from("<Q", raw, 0x88)[0] if raw and len(raw) >= 0x90 else None
        p90 = struct.unpack_from("<Q", raw, 0x90)[0] if raw and len(raw) >= 0x98 else None

        rosters[abbr]["players"].append({
            "slot": int(slot),
            "db_name": db_name,
            "full_name": full_name,
            "norm": norm_name(full_name),
            "pos_id": pos_id,
            "pos": pos,
            "age": age,
            "attrs": attrs,
            "inta_raw": inta_raw,
            "inta": inta_val,
            "peak_start": peak_start,
            "peak_end": peak_end,
            "f4_uid": f4_uid,
            "p88": p88,
            "p90": p90,
            "tendencies": bytes(raw[1112:1211]) if raw and len(raw) >= 1211 else None,
        })
    return rosters


def load_play_catalog(catalog_path: Path) -> Dict[str, Dict[str, Any]]:
    data = json.loads(catalog_path.read_text(encoding="utf-8"))
    plays = data.get("plays", []) if isinstance(data, dict) else data
    return {p["name"]: p for p in plays if isinstance(p, dict) and "name" in p}


def find_latest_export_dir(exports_root: Path, season_tag: str, keyword: str) -> Optional[Path]:
    if not exports_root.exists():
        return None
    candidates = [
        d for d in exports_root.iterdir()
        if d.is_dir() and keyword in d.name and ("season3" in d.name or season_tag in d.name or True)
    ]
    matched = [d for d in candidates if keyword in d.name]
    if not matched:
        return None
    matched.sort(key=lambda p: p.name, reverse=True)
    return matched[0]


def _match_player_in_roster(name: str, roster_players: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    target = norm_name(name)
    if not target:
        return None
    for p in roster_players:
        if p["norm"] == target or norm_name(p["db_name"]) == target:
            return p
    for p in roster_players:
        if len(target) >= 6 and (target in p["norm"] or p["norm"] in target):
            return p
    return None


def _parse_playbook_slots_from_report(doc: str, catalog: Dict[str, Dict[str, Any]]) -> Tuple[Dict[int, str], List[Tuple[int, str]]]:
    slots_map: Dict[int, str] = {}
    unknown_plays: List[Tuple[int, str]] = []
    for line in doc.splitlines():
        m = re.match(r"^\|\s*(\d{1,2})\s*\|", line.strip())
        if not m or "|" not in line:
            continue
        slot = int(m.group(1))
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) < 2:
            continue
        bt = re.search(r"`([^`]+)`", cols[1])
        raw_name = (bt.group(1) if bt else cols[1]).strip()
        resolved = PLAY_NAME_ALIASES.get(raw_name, raw_name)
        if resolved in catalog:
            slots_map[slot] = resolved
        else:
            unknown_plays.append((slot, raw_name))
    return slots_map, unknown_plays


# =============================================================================
# TASK FAMILY 1: 单队年度战术体系与手册设计及 REA 注入审核 (AUDIT-T1)
# =============================================================================
def audit_tactical_task(
    season: str,
    rosters: Dict[str, Dict[str, Any]],
    latest_snapshot_id: str,
    catalog: Dict[str, Dict[str, Any]],
    reports_dir: Path,
    exports_dir: Optional[Path],
    findings: List[Dict[str, Any]],
    team_filter: Optional[str] = None,
    phase: str = "regular",
    playoff_teams_list: Optional[List[str]] = None,
) -> Dict[str, Any]:
    s_under = season_under(season)
    if team_filter:
        target_teams = [team_filter.upper()]
    elif phase == "playoffs" and playoff_teams_list:
        target_teams = sorted(playoff_teams_list)
    else:
        target_teams = sorted(ALL_30_TEAMS)
    summary = {"checked_teams": 0, "phase": phase, "duplicate_starter_teams": [], "spacing_mismatch_teams": [], "stale_snapshot_teams": []}

    if not reports_dir.exists():
        add_finding(
            findings, "tactical", "TEST-TAC-01-MANIFEST-COMPLETENESS", "blocker", "ALL",
            f"战术报告目录不存在: {reports_dir}", "workflow_stage_03_result_modeling"
        )
        return summary

    # Global PlaybookID uniqueness in spec exports
    seen_pb_ids: Dict[int, str] = {}

    for abbr in target_teams:
        fpath = reports_dir / f"{abbr}_{s_under}_TACTICAL_DESIGN_REPORT.md"
        if not fpath.exists():
            add_finding(
                findings, "tactical", "TEST-TAC-01-MANIFEST-COMPLETENESS", "blocker", abbr,
                f"缺失单队战术报告: {fpath.name}", "workflow_stage_03_result_modeling"
            )
            continue

        summary["checked_teams"] += 1
        doc = fpath.read_text(encoding="utf-8")
        team_roster = rosters.get(abbr, {}).get("players", [])

        for sec in REQUIRED_TACTICAL_SECTIONS:
            if sec not in doc:
                add_finding(
                    findings, "tactical", "TEST-TAC-01-MANIFEST-COMPLETENESS", "blocker", abbr,
                    f"缺失标准章节: {sec}", "workflow_stage_03_result_modeling"
                )
        if phase == "playoffs" and "### 1.0 本季实测上场球员数据表现与轮换效率诊断" not in doc:
            add_finding(
                findings, "tactical", "TEST-TAC-01-MANIFEST-COMPLETENESS", "blocker", abbr,
                "季后赛报告缺失 Step 0《本季实测上场球员数据表现与轮换效率诊断》章节", "workflow_stage_02_information_collection"
            )

        # TEST-TAC-02: Snapshot freshness
        m_snap = re.search(r"数据基准\*\*[:：]\s*`([^`]+)`", doc)
        doc_snap = m_snap.group(1).strip() if m_snap else None
        if doc_snap != latest_snapshot_id:
            summary["stale_snapshot_teams"].append(abbr)
            add_finding(
                findings, "tactical", "TEST-TAC-02-SNAPSHOT-FRESHNESS", "blocker", abbr,
                f"报告数据基准过旧 ({doc_snap} != 最新全量采集 {latest_snapshot_id})",
                "workflow_stage_02_information_collection",
                {"doc_snapshot": doc_snap, "latest_snapshot": latest_snapshot_id},
            )

        # TEST-TAC-03: Starting 5 uniqueness & roster existence
        s5_pairs = re.findall(r"- 首发 (PG|SG|SF|PF|C):\s+\*\*([^*]+)\*\*", doc)
        if len(s5_pairs) != 5:
            add_finding(
                findings, "tactical", "TEST-TAC-03-STARTER-UNIQUENESS", "blocker", abbr,
                f"首发五虎条目数异常 ({len(s5_pairs)}/5)", "workflow_stage_03_result_modeling"
            )
        else:
            starter_names = [name.strip() for _, name in s5_pairs]
            if len(set(norm_name(n) for n in starter_names)) != 5:
                summary["duplicate_starter_teams"].append(abbr)
                add_finding(
                    findings, "tactical", "TEST-TAC-03-STARTER-UNIQUENESS", "blocker", abbr,
                    f"首发五人存在同人重复占槽: {s5_pairs}",
                    "workflow_stage_03_result_modeling",
                    {"starters": s5_pairs},
                )
            for pos_lbl, pname in s5_pairs:
                matched = _match_player_in_roster(pname, team_roster)
                if not matched:
                    add_finding(
                        findings, "tactical", "TEST-TAC-06-CROSS-SECTION-PLAYER-CONSISTENCY", "blocker", abbr,
                        f"首发 {pos_lbl} 球员 '{pname}' 不存在于最新快照在队名册中",
                        "workflow_stage_03_result_modeling",
                    )
                elif matched["full_name"] != pname and norm_name(matched["full_name"]) != norm_name(pname):
                    add_finding(
                        findings, "tactical", "TEST-TAC-03-STARTER-UNIQUENESS", "warning", abbr,
                        f"首发姓名 '{pname}' 疑似截断或非完整拼写 (底层完整名 '{matched['full_name']}')",
                        "workflow_stage_03_result_modeling",
                    )

        # TEST-TAC-04/06: Core 1/2 + Section 2 + Section 5 consistency against roster
        m_c1 = re.search(r"第一核心[^*\n]*\*\*[:：]\s*\*\*([^*]+)\*\*", doc)
        m_c2 = re.search(r"第二核心[^*\n]*\*\*[:：]\s*\*\*([^*]+)\*\*", doc)
        for lbl, m in [("Core1", m_c1), ("Core2", m_c2)]:
            if not m:
                add_finding(
                    findings, "tactical", "TEST-TAC-06-CROSS-SECTION-PLAYER-CONSISTENCY", "blocker", abbr,
                    f"缺少 {lbl} 声明", "workflow_stage_03_result_modeling"
                )
                continue
            cname = m.group(1).strip()
            matched = _match_player_in_roster(cname, team_roster)
            if not matched:
                add_finding(
                    findings, "tactical", "TEST-TAC-06-CROSS-SECTION-PLAYER-CONSISTENCY", "blocker", abbr,
                    f"{lbl} '{cname}' 不存在于当前 {latest_snapshot_id} 在队名册",
                    "workflow_stage_03_result_modeling",
                )

        # Check Section 5 PlayType table
        sec5_m = re.search(r"## 5\.[^\n]*\n(.*?)(?=\n## 6|\Z)", doc, re.DOTALL)
        sec5_txt = sec5_m.group(1) if sec5_m else ""
        pt_rows = re.findall(r"^\|\s*\*\*([^*]+)\*\*\s*\|([^|]+)\|([^\n]+)", sec5_txt, re.MULTILINE)
        for pname, _, rest in pt_rows:
            if not _match_player_in_roster(pname.strip(), team_roster):
                add_finding(
                    findings, "tactical", "TEST-TAC-06-CROSS-SECTION-PLAYER-CONSISTENCY", "blocker", abbr,
                    f"Section 5 PlayType 表包含非本队在队球员: '{pname.strip()}'",
                    "workflow_stage_03_result_modeling",
                )
            pt_cols = "|".join(rest.split("|")[:4])
            if re.search(r"`15\b", pt_cols):
                add_finding(
                    findings, "tactical", "TEST-TAC-07-PLAYBOOK-AND-PLAYTYPE-VALIDITY", "reject", abbr,
                    f"Section 5 {pname.strip()} 包含非法 PlayType 15",
                    "workflow_stage_06_execution",
                )

        # TEST-TAC-05 & TEST-TAC-07: Independent Playbook catalog & Spacing verification
        slots_map, unknown_plays = _parse_playbook_slots_from_report(doc, catalog)
        if unknown_plays:
            add_finding(
                findings, "tactical", "TEST-TAC-07-PLAYBOOK-AND-PLAYTYPE-VALIDITY", "blocker", abbr,
                f"Section 4 包含未在原生目录匹配到的战术: {unknown_plays[:5]}",
                "workflow_stage_03_result_modeling",
            )

        for slot, play_name in slots_map.items():
            meta = catalog[play_name]
            if slot < 50 and not meta.get("in_ui_playbook_pool", False):
                add_finding(
                    findings, "tactical", "TEST-TAC-07-PLAYBOOK-AND-PLAYTYPE-VALIDITY", "blocker", abbr,
                    f"槽位 {slot} 战术 `{play_name}` 的 in_ui_playbook_pool=False，UI 不可见",
                    "workflow_stage_03_result_modeling",
                )

        for req_play in FALLBACK_KIT_PLAYS:
            if req_play not in doc:
                add_finding(
                    findings, "tactical", "TEST-TAC-07-PLAYBOOK-AND-PLAYTYPE-VALIDITY", "blocker", abbr,
                    f"缺失 Slots 36-39 通用容灾战术 `{req_play}`",
                    "workflow_stage_03_result_modeling",
                )

        rb_slots = [s for s in slots_map if 0 <= s < 50]
        if rb_slots:
            three_pop = sum(1 for s in rb_slots if catalog[slots_map[s]].get("native_category_id") in (4, 12))
            actual_ratio = three_pop / len(rb_slots) * 100.0
        else:
            actual_ratio = 0.0

        m_sys = re.search(r"PreferredSystem / ActiveSystem\*\*[:：]\s*`([^`]+)`", doc)
        sys_name = m_sys.group(1).strip() if m_sys else ""
        m_claimed = re.search(r"占比得分：\*\*([0-9\.]+)%\*\*", doc)
        claimed_ratio = float(m_claimed.group(1)) if m_claimed else None
        claims_pass = "有效三分空间指数门禁: PASS" in doc

        if claimed_ratio is not None and abs(claimed_ratio - actual_ratio) > 3.0:
            add_finding(
                findings, "tactical", "TEST-TAC-05-INDEPENDENT-SPACING-RECALC", "blocker", abbr,
                f"Section 1.3 声明空间占比 {claimed_ratio:.1f}% 与按 E2 目录实际核算 {actual_ratio:.1f}% 不符",
                "workflow_stage_03_result_modeling",
            )
        if actual_ratio < 35.0 and (sys_name in SPACING_SYSTEMS or claims_pass):
            summary["spacing_mismatch_teams"].append(abbr)
            add_finding(
                findings, "tactical", "TEST-TAC-05-INDEPENDENT-SPACING-RECALC", "blocker", abbr,
                f"空间占比实测仅 {actual_ratio:.1f}% (< 35.0%, 体系={sys_name}) 却声明 PASS 达标" if claims_pass
                else f"体系为 {sys_name} 但三分+外弹空间占比仅 {actual_ratio:.1f}% (< 35.0%)",
                "workflow_stage_03_result_modeling",
                {"actual_ratio": round(actual_ratio, 1), "system": sys_name, "claims_pass": claims_pass},
            )

        # TEST-TAC-08: REA Phase 2 spec checks
        if exports_dir and exports_dir.exists():
            spec_path = exports_dir / f"{abbr}_spec.json"
            if not spec_path.exists():
                add_finding(
                    findings, "tactical", "TEST-TAC-08-REA-AND-LIVE-MEMORY-CONSISTENCY", "blocker", abbr,
                    f"缺失 Phase 2 导出规格包: {spec_path.name}", "workflow_stage_06_execution"
                )
            else:
                spec = json.loads(spec_path.read_text(encoding="utf-8"))
                pb_enum = spec.get("playbook_enum_id")
                if isinstance(pb_enum, int):
                    if pb_enum in seen_pb_ids:
                        add_finding(
                            findings, "tactical", "TEST-TAC-07-PLAYBOOK-AND-PLAYTYPE-VALIDITY", "reject", abbr,
                            f"PlaybookID {pb_enum} 与 {seen_pb_ids[pb_enum]} 发生碰撞",
                            "workflow_stage_06_execution",
                        )
                    seen_pb_ids[pb_enum] = abbr
                c_settings = spec.get("coach_targets", {}).get("settings", {})
                active_sys = c_settings.get("ActiveSystem")
                if active_sys is not None and not (0 <= int(active_sys) <= 7):
                    add_finding(
                        findings, "tactical", "TEST-TAC-07-PLAYBOOK-AND-PLAYTYPE-VALIDITY", "reject", abbr,
                        f"非法教练 ActiveSystem={active_sys} (合法范围 0..7)",
                        "workflow_stage_06_execution",
                    )
                for ps in spec.get("player_playtypes", []):
                    pts = [ps.get(f"playtype_{i}", 0) for i in range(1, 5)]
                    if any(int(x) >= 15 for x in pts):
                        add_finding(
                            findings, "tactical", "TEST-TAC-07-PLAYBOOK-AND-PLAYTYPE-VALIDITY", "reject", abbr,
                            f"REA 载荷 {ps.get('player_name')} PlayTypes={pts} 含越界枚举 >=15",
                            "workflow_stage_06_execution",
                        )

    # TEST-TAC-06-ANTI-HOMOGENEITY (L3 Hard Gate on full 30-team runs)
    if not team_filter and len(target_teams) == 30:
        reg_sets: Dict[str, set] = {}
        for abbr in target_teams:
            rp = reports_dir / f"{abbr}_{s_under}_TACTICAL_DESIGN_REPORT.md"
            if rp.exists():
                txt = rp.read_text(encoding="utf-8")
                reg_names = re.findall(r"^\|\s*\d+\s*\|\s*`([^`]+)`\s*\|", txt, re.M)[:28]
                if len(reg_names) >= 20:
                    reg_sets[abbr] = set(reg_names)
        if len(reg_sets) == 30:
            abbrs = sorted(reg_sets.keys())
            sims = []
            identical = 0
            for i in range(len(abbrs)):
                for j in range(i + 1, len(abbrs)):
                    a, b = reg_sets[abbrs[i]], reg_sets[abbrs[j]]
                    jacc = len(a & b) / len(a | b) if (a | b) else 0.0
                    sims.append(jacc)
                    if jacc >= 0.99:
                        identical += 1
            avg_jacc = sum(sims) / len(sims) if sims else 0.0
            unique_cnt = len({frozenset(s) for s in reg_sets.values()})
            summary["unique_playbooks"] = unique_cnt
            summary["identical_pairs"] = identical
            summary["avg_jaccard"] = round(avg_jacc, 4)
            if unique_cnt < 30 or identical > 0 or avg_jacc >= 0.30:
                add_finding(
                    findings, "tactical", "TEST-TAC-06-ANTI-HOMOGENEITY", "blocker", "LEAGUE",
                    f"反同质化硬门禁失败: UNIQUE={unique_cnt}/30, 相同对={identical}, avg_Jaccard={avg_jacc:.3f} (要求 30/30, 0, <0.30)",
                    "workflow_stage_03_result_modeling",
                )

    # TEST-TAC-08-PROVENANCE-MODE (explicit generation mode tag required on every report)
    allowed_modes = {"SUBAGENT_SWARM", "DETERMINISTIC_FALLBACK_NOT_FULL_LLM_SCOUTING"}
    for abbr in target_teams:
        rp = reports_dir / f"{abbr}_{s_under}_TACTICAL_DESIGN_REPORT.md"
        if rp.exists():
            txt = rp.read_text(encoding="utf-8")
            m_mode = re.search(r"GENERATION_MODE:\s*([A-Z0-9_]+)", txt)
            if not m_mode or m_mode.group(1) not in allowed_modes:
                add_finding(
                    findings, "tactical", "TEST-TAC-08-PROVENANCE-MODE", "blocker", abbr,
                    f"报告缺少合法 GENERATION_MODE 标签 (允许: {sorted(allowed_modes)})",
                    "workflow_stage_03_result_modeling",
                )

    return summary


# =============================================================================
# TASK FAMILY 2: 教练模拟侧重 (AUDIT-T2)
# =============================================================================
def audit_sim_focus_task(
    rosters: Dict[str, Dict[str, Any]],
    exports_dir: Optional[Path],
    findings: List[Dict[str, Any]],
    team_filter: Optional[str] = None,
) -> Dict[str, Any]:
    summary = {"checked_teams": 0}
    if not exports_dir or not exports_dir.exists():
        add_finding(
            findings, "sim_focus", "TEST-SIM-04-LIVE-CAS-READBACK", "blocker", "ALL",
            "未找到模拟侧重导出目录 (*sim_focus_execution*)", "workflow_stage_06_execution"
        )
        return summary

    target_teams = [team_filter.upper()] if team_filter else sorted(ALL_30_TEAMS)
    for abbr in target_teams:
        sp = exports_dir / f"{abbr}_sim_focus_spec.json"
        if not sp.exists():
            add_finding(
                findings, "sim_focus", "TEST-SIM-04-LIVE-CAS-READBACK", "blocker", abbr,
                f"缺失模拟侧重规格文件: {sp.name}", "workflow_stage_06_execution"
            )
            continue
        summary["checked_teams"] += 1
        spec = json.loads(sp.read_text(encoding="utf-8"))
        opts = spec.get("scoring_options", [])
        team_roster = rosters.get(abbr, {}).get("players", [])
        slots_used = [o.get("slot") for o in opts]
        names_used = [o.get("name") for o in opts]

        if any(s == 65535 or s is None for s in slots_used):
            add_finding(
                findings, "sim_focus", "TEST-SIM-01-NO-PLACEHOLDER-OR-DUPLICATES", "reject", abbr,
                f"Scoring Options 含 65535 或空占位: {opts}", "workflow_stage_06_execution"
            )
        if len(set(n for n in names_used if n)) < len(names_used):
            add_finding(
                findings, "sim_focus", "TEST-SIM-01-NO-PLACEHOLDER-OR-DUPLICATES", "reject", abbr,
                f"Scoring Options 1~3 出现重复球员: {names_used}", "workflow_stage_06_execution"
            )
        for oname in names_used:
            if oname and not _match_player_in_roster(oname, team_roster):
                add_finding(
                    findings, "sim_focus", "TEST-SIM-02-CORE-ALIGNMENT-AND-OFFSET-SEMANTICS", "blocker", abbr,
                    f"Scoring Option 球员 '{oname}' 不在最新在队名册中",
                    "workflow_stage_05_step_decomposition",
                )

        poes = spec.get("poe", {})
        for k, v in poes.items():
            if not (1 <= int(v) <= 21):
                add_finding(
                    findings, "sim_focus", "TEST-SIM-03-POE-ENUM-BOUNDS-AND-COACH-SYNC", "blocker", abbr,
                    f"POE 字段 {k}={v} 超出合法区间 [1..21]", "workflow_stage_06_execution"
                )
    return summary


# =============================================================================
# TASK FAMILY 3: 无形资产与轮换平衡 (AUDIT-T3)
# =============================================================================
def audit_intangibles_task(
    rosters: Dict[str, Dict[str, Any]],
    exports_dir: Optional[Path],
    findings: List[Dict[str, Any]],
    team_filter: Optional[str] = None,
) -> Dict[str, Any]:
    summary = {"checked_teams": 0, "drift_count": 0}
    target_teams = [team_filter.upper()] if team_filter else sorted(ALL_30_TEAMS)

    for abbr in target_teams:
        team_roster = rosters.get(abbr, {}).get("players", [])
        if not team_roster:
            continue
        summary["checked_teams"] += 1

        # Verify DB raw[1088] bounds and detect array-slot misclassification (high-attr stars stuck at <=50)
        for p in team_roster:
            raw = p["inta_raw"]
            val = p["inta"]
            if raw is not None and (raw < 0 or raw > 222 or raw % 3 != 0):
                add_finding(
                    findings, "intangibles", "TEST-INT-01-RANGE-AND-DIVISIBILITY", "reject", abbr,
                    f"{p['full_name']} DB raw[1088]={raw} 非法或不可被 3 整除",
                    "workflow_stage_06_execution",
                )
            elif val is not None and not (25 <= val <= 99):
                add_finding(
                    findings, "intangibles", "TEST-INT-01-RANGE-AND-DIVISIBILITY", "reject", abbr,
                    f"{p['full_name']} Intangibles={val} 越界 [25..99]",
                    "workflow_stage_06_execution",
                )

        if exports_dir and (exports_dir / f"{abbr}_intangibles_spec.json").exists():
            spec = json.loads((exports_dir / f"{abbr}_intangibles_spec.json").read_text(encoding="utf-8"))
            for sp_p in spec.get("players", []):
                m = _match_player_in_roster(sp_p["name"], team_roster)
                if m and m["inta"] is not None and abs(m["inta"] - sp_p["target_inta"]) > 0:
                    summary["drift_count"] += 1
                    add_finding(
                        findings, "intangibles", "TEST-INT-04-RAM-SQLITE-DUAL-SYNC", "blocker", abbr,
                        f"{sp_p['name']} 导出目标 Intangibles={sp_p['target_inta']} 与最新快照 DB 值 {m['inta']} 存在漂移",
                        "workflow_stage_06_execution",
                    )
                # Detect array-slot classification anomaly: starter assigned solely due to slot<5
                if "Starter" in sp_p.get("tier", "") and m:
                    attrs = m["attrs"]
                    max_off = max(attrs.get("3pt_shot", 0) or 0, attrs.get("driving_layup", 0) or 0, attrs.get("standing_dunk", 0) or 0)
                    if max_off <= 70 and sp_p.get("slot", 99) < 5 and sp_p.get("target_inta", 0) >= 80:
                        add_finding(
                            findings, "intangibles", "TEST-INT-02-NO-ARRAY-SLOT-MISCLASSIFICATION", "warning", abbr,
                            f"{sp_p['name']} (slot {sp_p.get('slot')}, 最高进攻项仅 {max_off}) 疑似因数组索引 <5 被误判为 Starter({sp_p['target_inta']})",
                            "workflow_stage_05_step_decomposition",
                        )
    return summary


# =============================================================================
# TASK FAMILY 4: 99 项倾向与训练负荷管理 (AUDIT-T4)
# =============================================================================
def audit_tendencies_training_task(
    rosters: Dict[str, Dict[str, Any]],
    exports_dir: Optional[Path],
    findings: List[Dict[str, Any]],
    team_filter: Optional[str] = None,
) -> Dict[str, Any]:
    summary = {"checked_teams": 0, "foul_violations": 0, "training_age_mismatches": 0}
    target_teams = [team_filter.upper()] if team_filter else sorted(ALL_30_TEAMS)

    for abbr in target_teams:
        team_roster = rosters.get(abbr, {}).get("players", [])
        summary["checked_teams"] += 1
        for p in team_roster:
            tend = p["tendencies"]
            if not tend:
                continue
            foul = tend[97]       # 0x4B9 FOUL_TENDENCY
            hard_foul = tend[98]  # 0x4BA HARD_FOUL_TENDENCY
            roll_pop = tend[67]   # 0x49B ROLL_VS_POP_TENDENCY
            if foul > 50 or hard_foul > 35:
                summary["foul_violations"] += 1
                add_finding(
                    findings, "tendencies_training", "TEST-TT-01-FOUL-SAFETY-CEILING", "blocker", abbr,
                    f"{p['full_name']} DB 犯规倾向超安全天花板 (Foul={foul}<=50, HardFoul={hard_foul}<=35)",
                    "workflow_stage_06_execution",
                )
            if p["pos"] in ("PF", "C") and roll_pop in (0, 100):
                add_finding(
                    findings, "tendencies_training", "TEST-TT-02-DRIBBLE-GATE-AND-ROLL-POP-BOUNDS", "warning", abbr,
                    f"{p['full_name']} ({p['pos']}) DB Roll_vs_Pop={roll_pop} 为极端值 (Doc 85 要求 15..85)",
                    "workflow_stage_05_step_decomposition",
                )

        if exports_dir and (exports_dir / f"{abbr}_tendencies_training_spec.json").exists():
            spec = json.loads((exports_dir / f"{abbr}_tendencies_training_spec.json").read_text(encoding="utf-8"))
            for sp_p in spec.get("players", []):
                tr = sp_p.get("training")
                age = sp_p.get("age")
                role_tier = sp_p.get("role_tier")
                if role_tier in ("C1", "C2") and tr and tr.get("target_type") == 3:
                    add_finding(
                        findings, "tendencies_training", "TEST-TT-05-CORE-SCORER-NOT-PURE-DEFENSIVE-TRAINING", "blocker", abbr,
                        f"{sp_p['name']} ({role_tier}) 核心得分手被错误分配为纯防守训练 (DEFENSIVE=3)",
                        "workflow_stage_05_step_decomposition",
                    )
                if role_tier == "C1" and (sp_p.get("touches", 0) < 85 or sp_p.get("shot_tendency", 0) < 75):
                    add_finding(
                        findings, "tendencies_training", "TEST-SIM-05-CORE-TOUCHES-FLOOR", "blocker", abbr,
                        f"{sp_p['name']} (C1) 触球/投篮倾向过低 (Shot={sp_p.get('shot_tendency')}, Touches={sp_p.get('touches')})",
                        "workflow_stage_05_step_decomposition",
                    )
                # TEST-TT-06-DISCIPLINE-SPLIT: verify C1 Play Discipline <= 20 and non-creator role/shooter >= 80
                # R04B-verified native offset: PLAY_DISCIPLINE_TENDENCY = 0x4A1 (idx 73 relative to 0x458)
                disc = sp_p.get("play_discipline")
                if disc is not None:
                    if role_tier == "C1" and disc > 20:
                        add_finding(
                            findings, "tendencies_training", "TEST-TT-06-DISCIPLINE-SPLIT", "blocker", abbr,
                            f"{sp_p['name']} (C1) 纪律倾向 0x4A1={disc} > 20 (核心球员需低纪律以允许自由发挥)",
                            "workflow_stage_05_step_decomposition",
                        )
                    elif role_tier in ("Role", "Shooter", "3D", "Sniper") and disc < 80:
                        add_finding(
                            findings, "tendencies_training", "TEST-TT-06-DISCIPLINE-SPLIT", "blocker", abbr,
                            f"{sp_p['name']} ({role_tier}) 纪律倾向 0x4A1={disc} < 80 (战术依赖型/射手需高纪律执行战术)",
                            "workflow_stage_05_step_decomposition",
                        )
                if tr and age is not None:
                    expected_int = 3 if age <= 25 else 2
                    if tr.get("target_intensity") != expected_int or tr.get("is_overriden") != 1:
                        summary["training_age_mismatches"] += 1
                        add_finding(
                            findings, "tendencies_training", "TEST-TT-04-TRAINING-AGE-LOAD-AND-B2B-LOCK", "blocker", abbr,
                            f"{sp_p['name']} (age={age}) 训练强度={tr.get('target_intensity')} 预期={expected_int}, over={tr.get('is_overriden')}",
                            "workflow_stage_06_execution",
                        )
    return summary


# =============================================================================
# TASK FAMILY 5: 休赛期双轨与选秀锚点审计 (AUDIT-T5)
# =============================================================================
def audit_offseason_draft_task(
    season: str,
    rosters: Dict[str, Dict[str, Any]],
    findings: List[Dict[str, Any]],
    team_filter: Optional[str] = None,
) -> Dict[str, Any]:
    summary = {
        "checked_teams": 0,
        "anchor_errors": 0,
        "peak_errors": 0,
        "duplicate_uid_errors": 0,
        "duplicate_identity_errors": 0,
    }
    target_teams = [team_filter.upper()] if team_filter else sorted(ALL_30_TEAMS)
    uid16_seen: Dict[int, Tuple[str, str]] = {}
    identity_seen: Dict[Tuple[str, int, Optional[int]], Tuple[str, int]] = {}

    for abbr in sorted(ALL_30_TEAMS):
        for p in rosters.get(abbr, {}).get("players", []):
            f4_uid = p.get("f4_uid")
            if f4_uid:
                uid16 = f4_uid & 0xFFFF
                if uid16 in uid16_seen:
                    prev_abbr, prev_name = uid16_seen[uid16]
                    if not team_filter or abbr in target_teams or prev_abbr in target_teams:
                        summary["duplicate_uid_errors"] += 1
                        add_finding(
                            findings,
                            "offseason_draft",
                            "TEST-OD-04-UNIQUE-UID16-ACROSS-LEAGUE",
                            "reject",
                            abbr,
                            f"{p['full_name']} uid16={uid16} 与 {prev_abbr} 的 {prev_name} 重复，存在跨队复制/游离指针风险",
                            "workflow_stage_06_execution",
                        )
                else:
                    uid16_seen[uid16] = (abbr, p["full_name"])

            ident_key = (p["norm"], p["pos_id"], p.get("age"))
            if ident_key in identity_seen:
                prev_abbr, prev_uid16 = identity_seen[ident_key]
                if not team_filter or abbr in target_teams or prev_abbr in target_teams:
                    summary["duplicate_identity_errors"] += 1
                    add_finding(
                        findings,
                        "offseason_draft",
                        "TEST-OD-05-DUPLICATE-PLAYER-IDENTITY-CHECK",
                        "reject",
                        abbr,
                        f"{p['full_name']} (pos={p['pos']}, age={p.get('age')}, uid16={f4_uid & 0xFFFF if f4_uid else 0}) 与 {prev_abbr} (uid16={prev_uid16}) 疑似重复球员",
                        "workflow_stage_06_execution",
                    )
            else:
                identity_seen[ident_key] = (abbr, f4_uid & 0xFFFF if f4_uid else 0)

    for abbr in target_teams:
        team_roster = rosters.get(abbr, {}).get("players", [])
        summary["checked_teams"] += 1
        if len(team_roster) < 11:
            add_finding(
                findings, "offseason_draft", "TEST-OD-03-ROSTER-ALIGNMENT-AND-MIN-COUNT", "blocker", abbr,
                f"球队有效在队人数不足: {len(team_roster)} (< 11)", "workflow_stage_06_execution"
            )
        for p in team_roster:
            if p["f4_uid"] == 0:
                summary["anchor_errors"] += 1
                add_finding(
                    findings, "offseason_draft", "TEST-OD-01-IMMUTABLE-ANCHORS-INTACT", "reject", abbr,
                    f"{p['full_name']} 0xF4 UniqueId == 0，存在 CTD 闪退高危风险",
                    "workflow_stage_06_execution",
                )
            ps, pe = p["peak_start"], p["peak_end"]
            if ps is not None and pe is not None and (ps != 0 or pe != 0):
                if not (21 <= ps < pe <= 42 and (pe - ps) >= 4):
                    summary["peak_errors"] += 1
                    add_finding(
                        findings, "offseason_draft", "TEST-OD-02-PEAK-AGE-BITFIELD-BOUNDS", "warning", abbr,
                        f"{p['full_name']} 巅峰年龄 ({ps}, {pe}) 越出 Doc 95 边界 (21<=PS<PE<=42, diff>=4)",
                        "workflow_stage_06_execution",
                    )

    if not team_filter and season_under(season) >= "2023_2024":
        key_checks = [
            ("NYK", "Patrick Ewing"),
            ("NYK", "Jalen Brunson"),
            ("DAL", "Kyrie Irving"),
            ("POR", "Arvydas Sabonis"),
        ]
        if season_under(season) in ("2023_2024", "2024_2025"):
            key_checks.append(("CHI", "Nikola Vucevic"))
        for abbr, pname in key_checks:
            if not _match_player_in_roster(pname, rosters.get(abbr, {}).get("players", [])):
                add_finding(
                    findings, "offseason_draft", "TEST-OD-03-ROSTER-ALIGNMENT-AND-MIN-COUNT", "blocker", abbr,
                    f"双轨历史线核心球员 '{pname}' 未在 {abbr} 最新快照名册中",
                    "workflow_stage_06_execution",
                )
    return summary


# =============================================================================
# LIVE MEMORY AUDIT LAYER (--live)
# =============================================================================
def audit_live_memory_state(
    task_scope: str,
    rosters: Dict[str, Dict[str, Any]],
    findings: List[Dict[str, Any]],
    team_filter: Optional[str] = None,
    reports_dir: Optional[Path] = None,
    season: str = "",
) -> Dict[str, Any]:
    """Attach read-only to NBA2K22.exe and verify live RAM consistency against SQLite evidence."""
    from memory import GameMemory
    from address_calibrator import AddressCalibrator
    from coach_locator import CoachLocator

    mem = GameMemory(process_name="NBA2K22.exe", read_only=True)
    if not hasattr(mem, "is_alive"):
        mem.is_alive = lambda: True

    cal = AddressCalibrator(mem)
    ok, _, teams = cal.check_and_calibrate_teams()
    if not ok or len(teams) != 30:
        mem.close()
        add_finding(
            findings, "live_ram", "TEST-LIVE-ATTACH", "reject", "ALL",
            "无法校准全部 30 支实机球队", "workflow_stage_06_execution"
        )
        return {"attached": False}

    loc = CoachLocator(mem).calibrate()
    target_set = {team_filter.upper()} if team_filter else set(ALL_30_TEAMS)

    seen_pb: Dict[int, str] = {}
    live_stats = {"pid": mem.pid, "teams_checked": 0, "ram_db_inta_drifts": 0, "ram_foul_over": 0}

    training_root = mem.read_uint64(mem.base_address + 0x0632B480)
    base = mem.base_address
    disp = struct.unpack_from("<i", mem.read_bytes(base + 6278620, 8), 3)[0]
    franchise = mem.read_uint64(base + 6278620 + 7 + disp)
    gp_map = {}
    for i in range(36):
        rec = franchise + 0x19cfd0 + i * 0x13e70
        gtid = mem.read_uint16(rec)
        gp = rec + 0x7854
        if gtid < 32 and gtid == mem.read_uint16(gp + 2):
            gp_map[gtid] = gp

    for tid, tinfo in teams.items():
        abbr = tinfo["abbreviation"]
        if abbr not in target_set:
            continue
        live_stats["teams_checked"] += 1
        taddr = tinfo["address"]
        db_players = rosters.get(abbr, {}).get("players", [])

        if task_scope in ("all", "tactical") and tid in loc.coaches:
            caddr = loc.coaches[tid]["address"]
            pb_id = (mem.read_uint32(caddr + 264) >> 8) & 0xFF
            if pb_id in seen_pb:
                add_finding(
                    findings, "tactical", "TEST-TAC-08-REA-AND-LIVE-MEMORY-CONSISTENCY", "reject", abbr,
                    f"实机 Coach PlaybookID={pb_id} 与 {seen_pb[pb_id]} 发生独占碰撞",
                    "workflow_stage_06_execution",
                )
            seen_pb[pb_id] = abbr
            live_run_play = mem.read_bytes(caddr + 224, 1)[0]
            if live_run_play <= 55:
                add_finding(
                    findings, "tactical", "TEST-TAC-08-REA-AND-LIVE-MEMORY-CONSISTENCY", "warning", abbr,
                    f"实机 Coach RunPlayTendency={live_run_play} <= 55 (疑似退化为无头单打)",
                    "workflow_stage_06_execution",
                )

        if task_scope in ("all", "sim_focus") and tid in gp_map:
            gp = gp_map[tid]
            o1, o2, o3 = struct.unpack_from("<3H", mem.read_bytes(gp + 376, 6), 0)
            if 65535 in (o1, o2, o3) or len({o1, o2, o3}) < 3:
                add_finding(
                    findings, "sim_focus", "TEST-SIM-01-NO-PLACEHOLDER-OR-DUPLICATES", "blocker", abbr,
                    f"实机 GAMEPLAN Options 异常或重复: ({o1}, {o2}, {o3})",
                    "workflow_stage_06_execution",
                )
            # Verify COACHDATA+316 bits 0..29 match GAMEPLAN+382..387 (POE offense & defense sync)
            if tid in loc.coaches:
                caddr = loc.coaches[tid]["address"]
                gp_poe = struct.unpack_from("<6B", mem.read_bytes(gp + 382, 6), 0)
                c_poe = struct.unpack("<I", mem.read_bytes(caddr + 316, 4))[0]
                c_off = ((c_poe >> 15) & 0x1F, (c_poe >> 20) & 0x1F, (c_poe >> 25) & 0x1F)
                c_def = (c_poe & 0x1F, (c_poe >> 5) & 0x1F, (c_poe >> 10) & 0x1F)
                if c_off != gp_poe[:3] or c_def != gp_poe[3:]:
                    add_finding(
                        findings, "sim_focus", "TEST-SIM-03-POE-ENUM-BOUNDS-AND-COACH-SYNC", "blocker", abbr,
                        f"实机 COACHDATA+316 POE(off={c_off}, def={c_def}) != GAMEPLAN(off={gp_poe[:3]}, def={gp_poe[3:]})",
                        "workflow_stage_06_execution",
                    )

        if task_scope in ("all", "tendencies_training"):
            v54 = mem.read_bytes(training_root + tid * 88 + 0x54, 1)[0]
            if not (((v54 >> 4) & 1) and ((v54 >> 5) & 1)):
                add_finding(
                    findings, "tendencies_training", "TEST-TT-04-TRAINING-AGE-LOAD-AND-B2B-LOCK", "blocker", abbr,
                    f"实机团队训练 0x54={hex(v54)} 未同时启用背靠背休息锁",
                    "workflow_stage_06_execution",
                )

        for slot in range(25):
            p_addr = mem.read_uint64(taddr + slot * 8)
            if p_addr <= 0x10000:
                continue
            last = mem.read_bytes(p_addr + 0x00, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            first = mem.read_bytes(p_addr + 0x28, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            pname = f"{first} {last}".strip()
            db_m = _match_player_in_roster(pname, db_players)

            if task_scope in ("all", "intangibles") and db_m and db_m["inta_raw"] is not None:
                live_inta_raw = mem.read_bytes(p_addr + 1088, 1)[0]
                if live_inta_raw != db_m["inta_raw"]:
                    live_stats["ram_db_inta_drifts"] += 1
                    add_finding(
                        findings, "intangibles", "TEST-INT-04-RAM-SQLITE-DUAL-SYNC", "warning", abbr,
                        f"{pname} 实机 RAM Intangibles({25 + live_inta_raw // 3}) 与最新快照 DB({db_m['inta']}) 不一致",
                        "workflow_stage_06_execution",
                    )

            if task_scope in ("all", "tendencies_training"):
                foul = mem.read_bytes(p_addr + 0x4B9, 1)[0]
                if foul > 50:
                    live_stats["ram_foul_over"] += 1
                    add_finding(
                        findings, "tendencies_training", "TEST-TT-01-FOUL-SAFETY-CEILING", "blocker", abbr,
                        f"{pname} 实机 RAM Foul(0x4B9)={foul} > 50 安全线",
                        "workflow_stage_06_execution",
                    )

        # TEST-TAC-07-COACH-SLIDERS-SYNC (report sliders vs live RAM COACHDATA)
        if task_scope in ("all", "tactical") and reports_dir:
            s_under = season_under(season)
            rp = reports_dir / f"{abbr}_{s_under}_TACTICAL_DESIGN_REPORT.md"
            if rp.exists():
                rtxt = rp.read_text(encoding="utf-8")
                m_run = re.search(r"RunPlayTendency:\s*(\d+)", rtxt)
                if m_run:
                    exp_run = min(76, max(70, int(m_run.group(1))))
                    cur_run = mem.read_bytes(caddr + 224, 1)[0]
                    if cur_run != exp_run:
                        add_finding(
                            findings, "tactical", "TEST-TAC-07-COACH-SLIDERS-SYNC", "blocker", abbr,
                            f"实机 RunPlayTendency={cur_run} != 报告={exp_run}",
                            "workflow_stage_06_execution",
                        )
                m_bd = re.search(r"BenchDepth:\s*(\d+)", rtxt)
                if m_bd:
                    exp_bd = max(8, min(10, int(m_bd.group(1))))
                    cur_bd = mem.read_bytes(caddr + 222, 1)[0]
                    if cur_bd != exp_bd:
                        add_finding(
                            findings, "tactical", "TEST-TAC-07-COACH-SLIDERS-SYNC", "blocker", abbr,
                            f"实机 COACHDATA BenchDepth(222)={cur_bd} != 报告={exp_bd}",
                            "workflow_stage_06_execution",
                        )
                m_bu = re.search(r"BenchUtilization:\s*(\d+)", rtxt)
                if m_bu:
                    exp_bu = max(45, min(75, int(m_bu.group(1))))
                    cur_bu = mem.read_bytes(caddr + 312, 1)[0]
                    if cur_bu != exp_bu:
                        add_finding(
                            findings, "tactical", "TEST-TAC-07-COACH-SLIDERS-SYNC", "blocker", abbr,
                            f"实机 COACHDATA BenchUtilization(312)={cur_bu} != 报告={exp_bu}",
                            "workflow_stage_06_execution",
                        )
                m_zu = re.search(r"ZoneUsage:\s*(\d+)", rtxt)
                if m_zu:
                    exp_zu = int(m_zu.group(1))
                    cur_zu = mem.read_bytes(caddr + 226, 1)[0]
                    if cur_zu != exp_zu:
                        add_finding(
                            findings, "tactical", "TEST-TAC-07-COACH-SLIDERS-SYNC", "blocker", abbr,
                            f"实机 COACHDATA ZoneUsage(226)={cur_zu} != 报告={exp_zu}",
                            "workflow_stage_06_execution",
                        )
                u32_328 = mem.read_uint32(caddr + 328)
                m_tp = re.search(r"Tempo:\s*(\d+)(?:\s*[–\-~]\s*(\d+))?", rtxt)
                if m_tp:
                    t1 = int(m_tp.group(1))
                    t2 = int(m_tp.group(2)) if m_tp.group(2) else t1
                    exp_tp = max(40, min(95, (t1 + t2) // 2))
                    cur_tp = (u32_328 >> 9) & 0xFF
                    if cur_tp != exp_tp:
                        add_finding(
                            findings, "tactical", "TEST-TAC-07-COACH-SLIDERS-SYNC", "blocker", abbr,
                            f"实机 COACHDATA Tempo(328>>9)={cur_tp} != 报告={exp_tp}",
                            "workflow_stage_06_execution",
                        )
                m_hd = re.search(r"HelpDefense:\s*(\d+)", rtxt)
                if m_hd:
                    exp_hd = int(m_hd.group(1))
                    cur_hd = (u32_328 >> 17) & 0xFF
                    if cur_hd != exp_hd:
                        add_finding(
                            findings, "tactical", "TEST-TAC-07-COACH-SLIDERS-SYNC", "blocker", abbr,
                            f"实机 COACHDATA HelpDefense(328>>17)={cur_hd} != 报告={exp_hd}",
                            "workflow_stage_06_execution",
                        )

    mem.close()
    return live_stats


def main() -> int:
    parser = argparse.ArgumentParser(description="NBA2K22 Domain Workflow Audit & Frozen Test Gate")
    parser.add_argument(
        "--task",
        choices=["all", "tactical", "sim_focus", "intangibles", "tendencies_training", "offseason_draft"],
        default="all",
        help="Target task family to audit",
    )
    parser.add_argument("--season", default="2023_2024", help="Season identifier (e.g. 2023_2024)")
    parser.add_argument("--phase", choices=["regular", "playoffs"], default="regular", help="Season phase (regular=30 teams, playoffs=16 teams)")
    parser.add_argument("--team", default=None, help="Optional single team abbreviation (e.g. NYK)")
    parser.add_argument("--live", action="store_true", help="Include live NBA2K22.exe RAM audit")
    parser.add_argument("--db-path", default=str(DEFAULT_DB_PATH))
    parser.add_argument("--exports-root", default=str(DEFAULT_EXPORTS_ROOT))
    parser.add_argument("--reports-dir", default=None, help="Override tactical reports directory")
    parser.add_argument("--output-receipt", default=None, help="Optional path to write JSON audit receipt")
    args = parser.parse_args()

    db_path = Path(args.db_path)
    exports_root = Path(args.exports_root)
    default_dir_name = f"tactical_designs_{season_under(args.season)}_playoffs" if args.phase == "playoffs" else f"tactical_designs_{season_under(args.season)}"
    reports_dir = Path(args.reports_dir) if args.reports_dir else (ENGINE_ROOT / "docs" / default_dir_name)

    playoff_teams_list = None
    if args.phase == "playoffs" and (reports_dir / "PLAYOFFS_16_TEAMS_MANIFEST.json").exists():
        mf = json.loads((reports_dir / "PLAYOFFS_16_TEAMS_MANIFEST.json").read_text(encoding="utf-8"))
        playoff_teams_list = list(mf.get("teams", {}).keys())

    if not db_path.exists():
        print(f"[ERROR] Authoritative DB not found: {db_path}")
        return 3

    conn = sqlite3.connect(db_path)
    snap_info = resolve_latest_snapshot(conn, args.season)
    if not snap_info:
        conn.close()
        print("[ERROR] No snapshot found in monthly_snapshots")
        return 3

    latest_snapshot_id, season_year = snap_info
    rosters = load_authoritative_rosters(conn, latest_snapshot_id, season_year)
    conn.close()

    catalog = load_play_catalog(DEFAULT_CATALOG_PATH)
    findings: List[Dict[str, Any]] = []
    task_summaries: Dict[str, Any] = {}

    if args.task in ("all", "tactical"):
        tac_exp = find_latest_export_dir(exports_root, "season3", "tactical_phase2")
        task_summaries["tactical"] = audit_tactical_task(
            args.season, rosters, latest_snapshot_id, catalog, reports_dir, tac_exp, findings, args.team,
            phase=args.phase, playoff_teams_list=playoff_teams_list
        )

    if args.task in ("all", "sim_focus"):
        sim_exp = find_latest_export_dir(exports_root, "season3", "sim_focus_execution")
        task_summaries["sim_focus"] = audit_sim_focus_task(rosters, sim_exp, findings, args.team)

    if args.task in ("all", "intangibles"):
        inta_exp = find_latest_export_dir(exports_root, "season3", "intangibles_execution")
        task_summaries["intangibles"] = audit_intangibles_task(rosters, inta_exp, findings, args.team)

    if args.task in ("all", "tendencies_training"):
        tt_exp = find_latest_export_dir(exports_root, "season3", "tendencies_training_execution")
        task_summaries["tendencies_training"] = audit_tendencies_training_task(rosters, tt_exp, findings, args.team)

    if args.task in ("all", "offseason_draft"):
        task_summaries["offseason_draft"] = audit_offseason_draft_task(args.season, rosters, findings, args.team)

    if args.live:
        task_summaries["live_ram"] = audit_live_memory_state(
            args.task, rosters, findings, args.team, reports_dir=reports_dir, season=args.season
        )

    verdict = compute_verdict(findings)
    counts = {
        "reject": sum(1 for f in findings if f["severity"] == "reject"),
        "blocker": sum(1 for f in findings if f["severity"] == "blocker"),
        "warning": sum(1 for f in findings if f["severity"] == "warning"),
    }

    receipt = {
        "schema_version": "citystate.domain.workflow_audit_receipt.v1",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "task_scope": args.task,
        "season": season_under(args.season),
        "authoritative_latest_snapshot": latest_snapshot_id,
        "team_filter": args.team,
        "live_checked": bool(args.live),
        "review_verdict": verdict,
        "severity_counts": counts,
        "task_summaries": task_summaries,
        "upstream_invalidation": sorted({f["invalidate_target"] for f in findings if f["severity"] in ("blocker", "reject")}),
        "findings": findings,
    }

    if args.output_receipt:
        out_p = Path(args.output_receipt)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=" * 90)
    print(f"WORKFLOW AUDIT RESULT | Task={args.task} | Season={season_under(args.season)} | LatestDB={latest_snapshot_id}")
    print("=" * 90)
    print(f"[*] REVIEW VERDICT: {verdict}")
    print(f"[*] Counts -> reject={counts['reject']}, blocker={counts['blocker']}, warning={counts['warning']}")
    if receipt["upstream_invalidation"]:
        print(f"[*] Upstream Invalidation Targets: {receipt['upstream_invalidation']}")
    for f in findings[:25]:
        print(f"  - [{f['severity'].upper():<7}] [{f['scope']:<4}] ({f['test_id']}) {f['message']}")
    if len(findings) > 25:
        print(f"  ... ({len(findings) - 25} more findings; pass --output-receipt to inspect full JSON)")
    print("=" * 90)

    if verdict == "REJECT":
        return 3
    if verdict == "FIX_REQUIRED":
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
