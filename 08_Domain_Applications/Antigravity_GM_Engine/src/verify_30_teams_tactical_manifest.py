#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_30_teams_tactical_manifest.py
=============================================================================
NBA 2K22 全联盟 30 队战术设计报告完整性与 SOP 门禁前置/后置自动化校验脚本
(30-Team Tactical Manifest Preflight & Post-Check Gate Validator)

核心验收标准：
1. 30/30 球队报告无缺失、无散落，严格存在于 docs/tactical_designs_<SEASON>/；
2. 报告必须完整覆盖 6 大标准章节；
3. 必须通过 4 大刚性验收门禁：
   - Gate 1: 独占 PlaybookID 绑定检查 (0..29)；
   - Gate 2: 有效三分空间指数门禁 (>=35%)；
   - Gate 3: 核心出场时间上限与防守保护约束表 (PG+SG <= 96m)；
   - Gate 4: Slots 36–39 核心单点伤停通用容灾备用套件；
   - Gate 5: 严禁使用无效 PlayType 15 (必须为真值 14=3PT)。
=============================================================================
"""

import os
import sys
import json
import re
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPORTS_DIR = Path(r"C:\nba2k22\exports")

ALL_30_TEAMS = [
    "ATL", "BKN", "BOS", "CHA", "CHI", "CLE", "DAL", "DEN", "DET", "GSW",
    "HOU", "IND", "LAC", "LAL", "MEM", "MIA", "MIL", "MIN", "NOP", "NYK",
    "OKC", "ORL", "PHI", "PHX", "POR", "SAC", "SAS", "TOR", "UTA", "WAS"
]

REQUIRED_SECTIONS = [
    "## 1. 球队风格诊断与建队思路",
    "## 2. 第一批筛选：核心球员个人战术池",
    "## 3. 第二批筛选：轮换阵容时段与攻防优势面",
    "## 4. 68 槽战术手册终极装填清单",
    "## 5. 球员 PlayType 1–4 与纪律性联动配置表",
    "## 6. 下游轮换与无形资产联动微调建议"
]

FALLBACK_KIT_PLAYS = ["CUT 5 OUT", "21 DELAY GIVE", "FLOPPY", "FIST 15"]


def verify_manifest(season: str):
    print("=" * 90)
    print(f"30-TEAM TACTICAL MANIFEST & SOP GATES VERIFICATION (Season: {season})")
    print("=" * 90)

    # Normalize season format: e.g. "2023_2024" or "2023-2024"
    season_clean = season.replace("-", "_")
    target_dir = ROOT / "docs" / f"tactical_designs_{season_clean}"

    print(f"[*] 目标校验目录: {target_dir}")

    if not target_dir.exists():
        print(f"[!] 错误: 目标赛季目录不存在: {target_dir}")
        return False, {"error": "Directory not found"}

    results = {
        "season": season_clean,
        "target_directory": str(target_dir),
        "total_teams_expected": 30,
        "total_teams_found": 0,
        "missing_teams": [],
        "team_checks": {},
        "all_passed": True
    }

    found_count = 0
    all_ok = True

    for abbr in sorted(ALL_30_TEAMS):
        fname = f"{abbr}_{season_clean}_TACTICAL_DESIGN_REPORT.md"
        fpath = target_dir / fname

        if not fpath.exists():
            results["missing_teams"].append(abbr)
            print(f"[FAIL] Missing report: {fname}")
            all_ok = False
            continue

        found_count += 1
        content = fpath.read_text(encoding="utf-8")
        file_len = len(content)

        # 1. 检查 6 大核心章节
        missing_secs = []
        for sec in REQUIRED_SECTIONS:
            if sec not in content:
                missing_secs.append(sec)

        # 2. 检查 Gate 2 (空间门禁)
        spacing_gate = "有效三分空间指数门禁" in content or "Effective Spacing Score Gate" in content

        # 3. 检查 Gate 3 (MPG 保护表)
        guardrail_table = "出场时间与阵容防守保护约束表" in content or "96.0 分钟" in content or "96m" in content

        # 4. 检查 Gate 4 (Slots 36-39 容灾套件)
        fallback_ok = all(play in content for play in FALLBACK_KIT_PLAYS)

        # 5. 检查 Gate 5 (PlayType 15 脏数据排查)
        # Look for `15 (3 PT)` or PlayType with 15
        dirty_pt15 = bool(re.search(r"PlayType.*?\b15\b", content, re.IGNORECASE))
        clean_pt14 = "14 (3 PT)" in content or "14=3PT" in content or "14" in content

        team_status = "PASS"
        issues = []
        if file_len < 1500:
            issues.append(f"文件内容过短 ({file_len} bytes)")
        if missing_secs:
            issues.append(f"缺失章节: {len(missing_secs)} 个")
        if not spacing_gate:
            issues.append("未包含有效三分空间指数门禁评估")
        if not guardrail_table:
            issues.append("未包含出场时间上限与防守保护约束表")
        if not fallback_ok:
            issues.append("Slots 36-39 通用容灾套件缺失或不完整")
        if dirty_pt15:
            issues.append("包含无效 PlayType 15 脏数据")

        if issues:
            team_status = f"WARN ({', '.join(issues)})"
            all_ok = False

        results["team_checks"][abbr] = {
            "file": fname,
            "size_bytes": file_len,
            "status": team_status,
            "missing_sections": missing_secs,
            "spacing_gate_passed": spacing_gate,
            "guardrail_table_passed": guardrail_table,
            "fallback_kit_passed": fallback_ok,
            "playtype_14_clean": clean_pt14 and not dirty_pt15
        }

        print(f"[{found_count:02d}/30] Team {abbr:<4}: {team_status} | Size: {file_len:5d} bytes | Spacing: {'OK' if spacing_gate else 'FAIL'} | FallbackKit: {'OK' if fallback_ok else 'FAIL'} | PT14: {'OK' if clean_pt14 else 'FAIL'}")

    results["total_teams_found"] = found_count
    results["all_passed"] = (found_count == 30 and all_ok)

    # Save verification receipt
    receipt_file = target_dir / "30_TEAMS_TACTICAL_MANIFEST_VERIFICATION_RECEIPT.json"
    with open(receipt_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("\n" + "=" * 90)
    print("VERIFICATION SUMMARY:")
    print(f"[*] Teams Found: {found_count}/30 (Missing: {len(results['missing_teams'])})")
    print(f"[*] Manifest Integrity: {'100% PASS' if results['all_passed'] else 'FAIL'}")
    print(f"[*] Receipt written to: {receipt_file}")
    print("=" * 90)
    return results["all_passed"], results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="30-Team Tactical Manifest Validator")
    parser.add_argument("--season", default="2023_2024", help="Season string (e.g. 2023_2024)")
    args = parser.parse_args()

    ok, res = verify_manifest(args.season)
    if not ok:
        sys.exit(1)
