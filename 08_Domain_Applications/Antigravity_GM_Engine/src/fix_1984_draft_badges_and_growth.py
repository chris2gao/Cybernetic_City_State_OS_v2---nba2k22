#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fix_1984_draft_badges_and_growth.py
=============================================================================
1984 年官方历史选秀名单（0x179 == 84，共 25 名现役球员）1986-87 赛季真实化徽章与成长限制解除引擎
1. 解除三大成长限制：
   - Potential (PLAYER+0x441): 修正被低估/锁死的天花板潜力，避免 OVR 触顶导致徽章与能力停止成长
   - Peak Start / Peak End (PLAYER+0x72, 保留低 4 位): 修复早衰截断（如 Barkley 24-30->24-33,
     Vern Fleming 25-28->24-31, Greg Wiltjer 22-25->24-30, Kelly McKinley 23-26->24-30）
   - Mental / Work Ethic (1211..1220): 为勤勉型球员补全 HighWorkEthic / PositivelyMotivated，
     清除不实 LaidBack / NegativelyMotivated
2. 依据 1986-87 赛季真实数据、打球风格与实机能力值，校准 80 项技能等级徽章（清除如 Olajuwon GiantSlayer 等错配）
3. 支持 --dry-run 与 --commit，逐字节 CAS 回读并双写同步至 league_state.sqlite (2024-2025_M02_DEC)
=============================================================================
"""
from __future__ import annotations

import argparse
import json
import sqlite3
import struct
import sys
import unicodedata
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from memory import GameMemory
from address_calibrator import AddressCalibrator

PROF_PATH = ROOT / "world_data_prototype" / "player_detail_native_profile.json"
DB_PATH = Path(r"C:\nba2k22\saves\MyLEAGUE0005\league_state.sqlite")
OUT_DIR = Path(r"C:\nba2k22\exports\20261211_1984_draft_1986_badges_fix")


def norm_name(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode("ascii")
    return "".join(ch for ch in s.lower() if ch.isalnum())


def rating_to_raw(rating: int) -> int:
    return min(255, max(0, int((rating - 25) * 3)))


# 25 名 1984 选秀球员 (0x179 == 84) 1986-87 赛季真实化配置
# 字段: potential, peak (start, end), add_mental, clear_mental, remove_badges, badges
PLAYER_SPECS_1984: Dict[str, Dict[str, Any]] = {
    "Michael Jordan": {
        "potential": 99,
        "peak": (24, 36),
        "add_mental": ["AlphaDog", "HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated", "Expressive"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "FearlessFinisher": 3, "Posterizer": 3, "FadeAce": 3, "QuickFirstStep": 4,
            "Acrobat": 4, "DifficultShots": 4, "PickPocket": 4, "Clamps": 4, "PickDodger": 4,
            "ChasedownArtist": 3, "Deadeye": 3, "ClutchShooter": 3, "SlitheryFinisher": 3,
        },
    },
    "Hakeem Olajuwon": {
        "potential": 97,
        "peak": (24, 34),
        "add_mental": ["AlphaDog", "HighWorkEthic", "PositivelyMotivated", "Expressive"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": ["GiantSlayer"],  # 7尺中锋误挂 GiantSlayer
        "badges": {
            "FearlessFinisher": 3, "Acrobat": 2, "BackdownPunisher": 3, "PostDropStepper": 4,
            "PostSpinTechnician": 4, "DreamShake": 4, "FastTwitch": 3, "GraceUnderPressure": 3,
            "HookSpecialist": 3, "PutbackArtist": 3, "RiseUp": 3, "Posterizer": 2,
            "LobCityFinisher": 2, "ProTouch": 3, "Unstrippable": 3,
            "FadeAce": 3, "DifficultShots": 2, "HotSpotHunter": 2, "ClutchShooter": 2,
            "BreakStarter": 3, "PostPlaymaker": 2, "Unpluckable": 2, "GlueHands": 2,
            "RimProtector": 4, "Intimidator": 4, "PostLockdown": 4, "ChasedownArtist": 3,
            "ReboundChaser": 3, "Box": 3, "Worm": 3, "Pogostick": 3,
            "DefensiveLeader": 3, "TirelessDefender": 3, "Hustler": 3, "Interceptor": 2, "Menace": 2,
        },
    },
    "Charles Barkley": {
        "potential": 95,
        "peak": (24, 33),
        "add_mental": ["AlphaDog", "Enforcer", "HighWorkEthic", "Expressive"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "FearlessFinisher": 3, "Posterizer": 3, "FastTwitch": 3, "GraceUnderPressure": 3,
            "ProTouch": 2, "BackdownPunisher": 3, "PostDropStepper": 2, "PostSpinTechnician": 2,
            "DreamShake": 2, "PutbackArtist": 4, "RiseUp": 2, "Downhill": 3,
            "GlueHands": 2, "PostPlaymaker": 2, "QuickFirstStep": 2, "BreakStarter": 3,
            "BrickWall": 3, "Box": 4, "ReboundChaser": 4, "Worm": 4, "Pogostick": 2,
            "PostLockdown": 2, "Hustler": 3, "ClutchShooter": 2, "VolumeShooter": 2,
        },
    },
    "John Stockton": {
        "potential": 95,
        "peak": (25, 36),
        "add_mental": ["AlphaDog", "HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated", "OnCourtCoach"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "Dimer": 4, "FloorGeneral": 4, "NeedleThreader": 4, "BailOut": 3,
            "HandlesForDays": 3, "Unpluckable": 3, "AnkleBreaker": 3, "SpaceCreator": 3,
            "QuickFirstStep": 2, "BreakStarter": 3, "GlueHands": 2,
            "CatchAndShoot": 3, "CornerSpecialist": 3, "Sniper": 2, "Deadeye": 2,
            "PickPocket": 4, "PickDodger": 3, "Clamps": 3, "Interceptor": 2,
            "AnkleBraces": 2, "TirelessDefender": 3, "Hustler": 3,
        },
    },
    "Alvin Robertson": {
        "potential": 89,
        "peak": (23, 30),
        "add_mental": ["Enforcer", "HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "PickPocket": 4, "Clamps": 4, "Interceptor": 4, "BallStripper": 3,
            "OffBallPest": 3, "PickDodger": 3, "Menace": 3, "TirelessDefender": 3,
            "Hustler": 3, "AnkleBraces": 3, "DefensiveLeader": 2,
            "FearlessFinisher": 2, "Acrobat": 2, "SlitheryFinisher": 2, "Downhill": 2,
            "QuickFirstStep": 2, "Dimer": 2, "NeedleThreader": 2, "GlueHands": 2,
            "Unpluckable": 2, "DifficultShots": 1, "HotSpotHunter": 1,
        },
    },
    "Otis Thorpe": {
        "potential": 86,
        "peak": (25, 33),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "FearlessFinisher": 3, "BackdownPunisher": 3, "PostDropStepper": 2, "PostSpinTechnician": 2,
            "PutbackArtist": 3, "RiseUp": 3, "FastTwitch": 3, "GraceUnderPressure": 2,
            "ProTouch": 2, "Unstrippable": 2, "LobCityFinisher": 2,
            "Box": 3, "ReboundChaser": 3, "Worm": 2, "BrickWall": 3,
            "PostLockdown": 3, "BreakStarter": 2, "TirelessDefender": 2, "Hustler": 2,
        },
    },
    "Kevin Willis": {
        "potential": 87,
        "peak": (26, 35),
        "add_mental": ["Enforcer", "HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "FearlessFinisher": 2, "BackdownPunisher": 3, "PostDropStepper": 2, "PostSpinTechnician": 2,
            "HookSpecialist": 2, "PutbackArtist": 3, "RiseUp": 2, "FastTwitch": 2,
            "CatchAndShoot": 2, "BrickWall": 3, "Box": 3, "ReboundChaser": 3,
            "Worm": 3, "Intimidator": 3, "PostLockdown": 3, "BreakStarter": 2,
            "TirelessDefender": 2, "Hustler": 2,
        },
    },
    "Sam Perkins": {
        "potential": 86,
        "peak": (25, 34),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "CatchAndShoot": 3, "CornerSpecialist": 2, "SetShooter": 2, "Sniper": 2,
            "FadeAce": 2, "HotSpotHunter": 2, "BackdownPunisher": 2, "PostDropStepper": 2,
            "GraceUnderPressure": 2, "ProTouch": 2, "MouseInTheHouse": 2,
            "Box": 2, "ReboundChaser": 2, "PostLockdown": 2, "BrickWall": 2,
            "BreakStarter": 1, "Hustler": 2,
        },
    },
    "Sam Bowie": {
        "potential": 85,
        "peak": (23, 29),
        "add_mental": ["HighFriendliness", "HighWorkEthic"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "RimProtector": 3, "Intimidator": 2, "PostLockdown": 2, "Box": 2,
            "ReboundChaser": 2, "DefensiveLeader": 2, "BreakStarter": 2,
            "PostPlaymaker": 2, "Dimer": 1, "HookSpecialist": 2, "BackdownPunisher": 1,
            "BrickWall": 2, "GraceUnderPressure": 2, "CatchAndShoot": 1,
        },
    },
    "Michael Cage": {
        "potential": 85,
        "peak": (24, 30),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "Box": 4, "ReboundChaser": 4, "Worm": 4, "PutbackArtist": 3,
            "Hustler": 3, "BrickWall": 3, "PostLockdown": 2, "TirelessDefender": 2,
            "BackdownPunisher": 2, "FearlessFinisher": 1, "BreakStarter": 2,
            "RiseUp": 2, "Pogostick": 2,
        },
    },
    "Jerome Kersey": {
        "potential": 85,
        "peak": (24, 31),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "FearlessFinisher": 2, "Posterizer": 2, "LimitlessTakeoff": 2, "SlitheryFinisher": 2,
            "Downhill": 2, "PutbackArtist": 2, "Clamps": 2, "ChasedownArtist": 2,
            "Interceptor": 2, "OffBallPest": 2, "ReboundChaser": 2, "Pogostick": 2,
            "Hustler": 3, "TirelessDefender": 2,
        },
    },
    "Jay Humphries": {
        "potential": 84,
        "peak": (24, 30),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "Dimer": 3, "FloorGeneral": 2, "NeedleThreader": 2, "PickPocket": 2,
            "Clamps": 2, "QuickFirstStep": 2, "HandlesForDays": 2, "TightHandles": 2,
            "Unpluckable": 2, "CatchAndShoot": 2, "CornerSpecialist": 1,
            "SpaceCreator": 1, "StopAndGo": 1, "Hustler": 1,
        },
    },
    "Vern Fleming": {
        "potential": 84,
        "peak": (24, 31),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "FearlessFinisher": 2, "Dimer": 2, "FloorGeneral": 2, "QuickFirstStep": 2,
            "HandlesForDays": 2, "Unpluckable": 2, "PickDodger": 2, "Clamps": 2,
            "Interceptor": 1, "PickPocket": 2, "SpaceCreator": 1, "Downhill": 1, "Hustler": 2,
        },
    },
    "Tony Campbell": {
        "potential": 84,
        "peak": (25, 30),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "Acrobat": 2, "FearlessFinisher": 2, "SlitheryFinisher": 1, "Downhill": 2,
            "CatchAndShoot": 1, "DifficultShots": 1, "HotSpotHunter": 1, "PickDodger": 1,
            "Clamps": 1, "SlipperyOffball": 1, "DefensiveLeader": 2, "VolumeShooter": 1,
        },
    },
    "Jim Petersen": {
        "potential": 83,
        "peak": (24, 30),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "BrickWall": 2, "Box": 2, "ReboundChaser": 2, "PostLockdown": 2,
            "RimProtector": 2, "Intimidator": 2, "BreakStarter": 1, "HookSpecialist": 1,
            "PutbackArtist": 1, "Hustler": 1, "Pogostick": 1,
        },
    },
    "Tim McCormick": {
        "potential": 83,
        "peak": (24, 30),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "BrickWall": 2, "Box": 2, "ReboundChaser": 2, "BackdownPunisher": 2,
            "HookSpecialist": 2, "PostDropStepper": 1, "GraceUnderPressure": 2,
            "PostLockdown": 2, "Intimidator": 1, "Interceptor": 1, "PutbackArtist": 1,
        },
    },
    "Melvin Turpin": {
        "potential": 81,
        "peak": (24, 30),
        "add_mental": ["Enforcer"],
        "clear_mental": ["NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "PutbackArtist": 2, "HookSpecialist": 2, "PostLockdown": 2, "BackdownPunisher": 3,
            "RiseUp": 2, "Box": 2, "BrickWall": 2, "RimProtector": 1, "Intimidator": 1,
            "GraceUnderPressure": 1,
        },
    },
    "Vince Humphries": {
        "potential": 82,
        "peak": (25, 30),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["NegativelyMotivated"],
        "remove_badges": [],
        "badges": {
            "BrickWall": 1, "BreakStarter": 1, "Dimer": 2, "PickPocket": 1, "Box": 1,
            "NeedleThreader": 1, "QuickFirstStep": 1, "Unpluckable": 1, "FloorGeneral": 1,
            "CatchAndShoot": 1, "Hustler": 1,
        },
    },
    "Leon Wood": {
        "potential": 81,
        "peak": (24, 30),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": ["LaidBack"],
        "remove_badges": [],
        "badges": {
            "CatchAndShoot": 2, "CornerSpecialist": 1, "Sniper": 2, "Dimer": 2,
            "FloorGeneral": 2, "NeedleThreader": 1, "SpaceCreator": 1,
            "TightHandles": 1, "Unpluckable": 1, "Deadeye": 1,
        },
    },
    "Steve Burtt": {
        "potential": 82,
        "peak": (24, 30),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": [],
        "remove_badges": [],
        "badges": {
            "CatchAndShoot": 1, "Dimer": 1, "Posterizer": 1, "Downhill": 2,
            "QuickFirstStep": 2, "LimitlessTakeoff": 1, "Acrobat": 1, "DifficultShots": 1, "Clamps": 1,
        },
    },
    "Ron Anderson": {
        "potential": 81,
        "peak": (25, 31),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "remove_badges": [],
        "badges": {
            "CatchAndShoot": 2, "DifficultShots": 2, "VolumeShooter": 2, "CornerSpecialist": 1,
            "HotSpotHunter": 1, "FearlessFinisher": 1, "SlipperyOffball": 1, "Clamps": 1, "Hustler": 1,
        },
    },
    "Michael Young": {
        "potential": 78,
        "peak": (25, 30),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": [],
        "remove_badges": [],
        "badges": {
            "CatchAndShoot": 1, "DifficultShots": 1, "FearlessFinisher": 1, "Clamps": 1,
            "Downhill": 1, "Hustler": 1, "CornerSpecialist": 1, "OffBallPest": 1,
        },
    },
    "Ron Cavenall": {
        "potential": 76,
        "peak": (24, 30),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": ["LaidBack"],
        "remove_badges": [],
        "badges": {
            "BrickWall": 2, "Box": 2, "ReboundChaser": 2, "RimProtector": 1,
            "Intimidator": 1, "PostLockdown": 1, "PutbackArtist": 1,
        },
    },
    "Greg Wiltjer": {
        "potential": 78,
        "peak": (24, 30),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": ["LaidBack"],
        "remove_badges": [],
        "badges": {
            "BrickWall": 2, "Box": 2, "ReboundChaser": 1, "PostLockdown": 1,
            "HookSpecialist": 1, "Hustler": 1,
        },
    },
    "Kelly McKinley": {
        "potential": 76,
        "peak": (24, 30),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": ["LaidBack"],
        "remove_badges": [],
        "badges": {
            "Sniper": 1, "CatchAndShoot": 1, "CornerSpecialist": 1, "Clamps": 1,
            "OffBallPest": 1, "Hustler": 1,
        },
    },
}


def decode_badges(raw: bytearray, badge_fields: Dict[str, Any]) -> Dict[str, int]:
    out = {}
    for bname, meta in badge_fields.items():
        if meta.get("kind") != "LEVEL":
            continue
        off = meta["offset"]
        if off < len(raw):
            val = (raw[off] >> meta["start_bit"]) & ((1 << meta["width"]) - 1)
            if val > 0:
                out[bname] = val
    return out


def apply_spec_to_buffer(
    buf: bytearray,
    spec: Dict[str, Any],
    badge_fields: Dict[str, Any],
    apply_potential: bool = True,
) -> Dict[str, Any]:
    """Patch potential (0x441), peak (0x72), mental (1211..1220), and badges into a 1264B buffer."""
    changes: Dict[str, Any] = {}

    if apply_potential:
        new_pot_raw = rating_to_raw(spec["potential"])
        old_pot_raw = buf[0x441]
        if old_pot_raw != new_pot_raw:
            buf[0x441] = new_pot_raw
            changes["potential"] = (25 + old_pot_raw // 3, spec["potential"])

    ps, pe = spec["peak"]
    old_pk = struct.unpack_from("<H", buf, 0x72)[0]
    new_pk = (old_pk & 0x000F) | ((ps & 0x3F) << 4) | ((pe & 0x3F) << 10)
    if new_pk != old_pk:
        struct.pack_into("<H", buf, 0x72, new_pk)
        changes["peak"] = (
            ((old_pk >> 4) & 0x3F, (old_pk >> 10) & 0x3F),
            (ps, pe),
        )

    for mname in spec.get("add_mental", []):
        meta = badge_fields.get(mname)
        if meta and meta.get("kind") == "BOOLEAN":
            off, sb = meta["offset"], meta["start_bit"]
            if ((buf[off] >> sb) & 1) == 0:
                buf[off] |= (1 << sb)
                changes.setdefault("mental_added", []).append(mname)

    for mname in spec.get("clear_mental", []):
        meta = badge_fields.get(mname)
        if meta and meta.get("kind") == "BOOLEAN":
            off, sb = meta["offset"], meta["start_bit"]
            if ((buf[off] >> sb) & 1) == 1:
                buf[off] &= ~(1 << sb)
                changes.setdefault("mental_cleared", []).append(mname)

    for rname in spec.get("remove_badges", []):
        meta = badge_fields.get(rname)
        if meta and meta.get("kind") == "LEVEL":
            off, w, sb = meta["offset"], meta["width"], meta["start_bit"]
            mask = ((1 << w) - 1) << sb
            if buf[off] & mask:
                buf[off] &= ~mask
                changes.setdefault("badges_removed", []).append(rname)

    for bname, target_lvl in spec.get("badges", {}).items():
        meta = badge_fields.get(bname)
        assert meta and meta.get("kind") == "LEVEL", f"Invalid badge name: {bname}"
        off, w, sb = meta["offset"], meta["width"], meta["start_bit"]
        cur_lvl = (buf[off] >> sb) & ((1 << w) - 1)
        new_lvl = max(cur_lvl, int(target_lvl))
        if new_lvl != cur_lvl:
            mask = ((1 << w) - 1) << sb
            buf[off] = (buf[off] & ~mask) | ((new_lvl & ((1 << w) - 1)) << sb)
            changes.setdefault("badges_upgraded", {})[bname] = (cur_lvl, new_lvl)

    return changes


def main() -> int:
    parser = argparse.ArgumentParser(description="Fix 1984 draftees 1986-87 badges & growth limits")
    parser.add_argument("--commit", action="store_true", help="Write to live NBA2K22.exe RAM and SQLite")
    parser.add_argument("--dry-run", action="store_true", help="Preview only")
    args = parser.parse_args()
    commit = args.commit and not args.dry_run

    prof = json.loads(PROF_PATH.read_text(encoding="utf-8"))
    badge_fields = prof.get("badge_fields", {})
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    mem = GameMemory(process_name="NBA2K22.exe", read_only=not commit)
    cal = AddressCalibrator(mem)
    ok, _, teams = cal.check_and_calibrate_teams()
    assert ok and len(teams) == 30, "Failed to calibrate 30 teams"

    norm_specs = {norm_name(k): (k, v) for k, v in PLAYER_SPECS_1984.items()}
    results: List[Dict[str, Any]] = []
    db_patches: Dict[str, Tuple[Dict[str, Any], bytes]] = {}

    for tid, tinfo in sorted(teams.items()):
        taddr = tinfo["address"]
        tabbr = tinfo["abbreviation"]
        for slot in range(25):
            p_addr = mem.read_uint64(taddr + slot * 8)
            if p_addr <= 0x10000:
                continue
            dy = mem.read_bytes(p_addr + 0x179, 1)[0]
            if dy != 84:
                continue
            last = mem.read_bytes(p_addr + 0x00, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            first = mem.read_bytes(p_addr + 0x28, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            full_name = f"{first} {last}".strip()
            n_key = norm_name(full_name)
            assert n_key in norm_specs, f"Missing spec for 1984 draftee: {full_name}"
            _, spec = norm_specs[n_key]

            orig_buf = bytearray(mem.read_bytes(p_addr, 1264))
            before_badges = decode_badges(orig_buf, badge_fields)
            new_buf = bytearray(orig_buf)
            changes = apply_spec_to_buffer(new_buf, spec, badge_fields, apply_potential=True)
            after_badges = decode_badges(new_buf, badge_fields)

            if commit and bytes(new_buf) != bytes(orig_buf):
                # Write modified ranges safely (0x72..0x74, 0x441, badge/mental range 1211..1264)
                mem.write_bytes(p_addr + 0x72, bytes(new_buf[0x72:0x74]))
                mem.write_bytes(p_addr + 0x441, bytes([new_buf[0x441]]))
                # Write all LEVEL badge bytes & mental bytes in 0x458..1264
                # Find exact badge byte offsets
                badge_offs = {m["offset"] for m in badge_fields.values() if m["offset"] < 1264}
                for boff in sorted(badge_offs):
                    if new_buf[boff] != orig_buf[boff]:
                        mem.write_bytes(p_addr + boff, bytes([new_buf[boff]]))
                        rb = mem.read_bytes(p_addr + boff, 1)[0]
                        assert rb == new_buf[boff], f"[{full_name}] CAS fail at offset {boff}"
                assert mem.read_bytes(p_addr + 0x72, 2) == bytes(new_buf[0x72:0x74]), f"[{full_name}] 0x72 CAS fail"
                assert mem.read_bytes(p_addr + 0x441, 1)[0] == new_buf[0x441], f"[{full_name}] 0x441 CAS fail"

            db_patches[n_key] = (spec, full_name)
            rec = {
                "name": full_name,
                "team": tabbr,
                "badges_before": len(before_badges),
                "badges_after": len(after_badges),
                "changes": changes,
            }
            results.append(rec)
            print(
                f"[{'COMMIT' if commit else 'DRY-RUN'}] {tabbr} {full_name:<20} | "
                f"Badges: {len(before_badges):>2} -> {len(after_badges):>2} | "
                f"Pot={changes.get('potential', 'OK')} | Peak={changes.get('peak', 'OK')}"
            )

    mem.close()

    # Sync to SQLite (2024-2025_M02_DEC) keeping potential masked (=1) per GM protection rule
    db_synced = 0
    if commit and DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        snap_row = conn.execute("SELECT snapshot_id FROM monthly_snapshots ORDER BY rowid DESC LIMIT 1").fetchone()
        latest_snap = snap_row[0]
        rows = conn.execute(
            "SELECT team_id, roster_slot, player_name, raw_struct FROM player_source_details WHERE snapshot_id=?",
            (latest_snap,),
        ).fetchall()
        for db_tid, db_slot, db_pname, r_struct in rows:
            if not r_struct or len(r_struct) < 1264:
                continue
            last = r_struct[0x00:0x28].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            first = r_struct[0x28:0x50].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            full_db = f"{first} {last}".strip() or db_pname
            nk = norm_name(full_db)
            if nk in db_patches and r_struct[0x179] == 84:
                spec, _ = db_patches[nk]
                ba = bytearray(r_struct)
                apply_spec_to_buffer(ba, spec, badge_fields, apply_potential=False)
                conn.execute(
                    "UPDATE player_source_details SET raw_struct=? WHERE snapshot_id=? AND team_id=? AND roster_slot=?",
                    (bytes(ba), latest_snap, db_tid, db_slot),
                )
                db_synced += 1
        conn.commit()
        conn.close()
        print(f"[+] SQLite ({latest_snap}) synced: {db_synced} players updated (0x441 kept masked=1)")

    receipt = {
        "timestamp": datetime.now().isoformat(),
        "mode": "COMMIT" if commit else "DRY_RUN",
        "matched_1984_players": len(results),
        "db_synced": db_synced,
        "results": results,
    }
    out_receipt = OUT_DIR / "1984_DRAFT_1986_BADGES_AND_GROWTH_RECEIPT.json"
    out_receipt.write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[*] Total 1984 draftees processed: {len(results)} | Receipt: {out_receipt}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
