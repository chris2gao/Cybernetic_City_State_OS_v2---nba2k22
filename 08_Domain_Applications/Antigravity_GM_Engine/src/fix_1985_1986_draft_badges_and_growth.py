#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fix_1985_1986_draft_badges_and_growth.py
=============================================================================
1985 & 1986 年官方历史选秀名单（0x179 in {85, 123, 124}，共 131 名现役球员）
1986-87 赛季真实化徽章与成长限制解除引擎（与 1984 届 25 名合计 156 名）：
1. 解除三大成长限制：
   - Potential (0x441): 修正真实历史球星上限及年轻高能球员潜力锁死
   - PeakStart / PeakEnd (0x72, 保留低4位): 修复 21-27 / 22-25 / 23-26 / 24-27 早衰截断
   - Mental / Work Ethic (1211..1220): 补全 HighWorkEthic / PositivelyMotivated，清除误设 LaidBack / NegativelyMotivated
2. 依据 1986-87 赛季真实数据、历史打法与实机能力值，为 50+ 位真实 NBA 球员配置专属徽章，
   并为其余选秀球员基于实机属性 + 1986-87 实测数据确定性补全合理徽章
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
OUT_DIR = Path(r"C:\nba2k22\exports\20261211_1985_1986_draft_1986_badges_fix")


def norm_name(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode("ascii")
    return "".join(ch for ch in s.lower() if ch.isalnum())


def rating_to_raw(rating: int) -> int:
    return min(255, max(0, int((rating - 25) * 3)))


def attr(buf: bytearray, off: int) -> int:
    return 25 + buf[off] // 3


# 真实 1985 & 1986 历史 NBA 球员 1986-87 赛季专属配置
HISTORICAL_SPECS_85_86: Dict[str, Dict[str, Any]] = {
    # === 1985 DRAFT ===
    "Patrick Ewing": {
        "potential": 99, "peak": (24, 35),
        "add_mental": ["AlphaDog", "Enforcer", "HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "BackdownPunisher": 3, "PostDropStepper": 3, "PostSpinTechnician": 3, "HookSpecialist": 3,
            "FearlessFinisher": 3, "RiseUp": 3, "FastTwitch": 3, "GraceUnderPressure": 3, "PutbackArtist": 3,
            "FadeAce": 3, "DifficultShots": 3, "HotSpotHunter": 3, "CatchAndShoot": 2, "ClutchShooter": 2,
            "RimProtector": 4, "Intimidator": 4, "PostLockdown": 4, "ChasedownArtist": 3,
            "Box": 3, "ReboundChaser": 3, "Worm": 3, "Pogostick": 3, "BrickWall": 3,
            "DefensiveLeader": 3, "TirelessDefender": 3, "BreakStarter": 2, "Hustler": 3,
        },
    },
    "Karl Malone": {
        "potential": 98, "peak": (25, 38),
        "add_mental": ["AlphaDog", "Enforcer", "HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "BackdownPunisher": 4, "FearlessFinisher": 4, "Posterizer": 3, "PostDropStepper": 3,
            "PostSpinTechnician": 3, "PutbackArtist": 3, "RiseUp": 3, "FastTwitch": 3,
            "GraceUnderPressure": 3, "ProTouch": 3, "LobCityFinisher": 3,
            "CatchAndShoot": 3, "FadeAce": 3, "DifficultShots": 2, "HotSpotHunter": 3, "VolumeShooter": 3,
            "BrickWall": 4, "BreakStarter": 3, "PostPlaymaker": 2, "GlueHands": 2, "Downhill": 3,
            "Box": 4, "ReboundChaser": 4, "Worm": 3, "PostLockdown": 3, "Intimidator": 3,
            "TirelessDefender": 4, "Hustler": 3,
        },
    },
    "Chris Mullin": {
        "potential": 93, "peak": (25, 33),
        "add_mental": ["AlphaDog", "HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "CatchAndShoot": 4, "CornerSpecialist": 3, "Sniper": 4, "Deadeye": 3, "Blinders": 3,
            "SetShooter": 3, "HotSpotHunter": 3, "VolumeShooter": 3, "GreenMachine": 3, "ClutchShooter": 2,
            "DifficultShots": 2, "SlipperyOffball": 3, "FearlessFinisher": 2, "Acrobat": 2, "ProTouch": 2,
            "Dimer": 2, "NeedleThreader": 2, "GlueHands": 3, "Unpluckable": 2, "BreakStarter": 2,
            "PickPocket": 2, "Interceptor": 2, "Clamps": 2, "Hustler": 2,
        },
    },
    "Joe Dumars": {
        "potential": 92, "peak": (25, 34),
        "add_mental": ["AlphaDog", "HighWorkEthic", "PositivelyMotivated", "OnCourtCoach"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "Clamps": 4, "PickDodger": 4, "PickPocket": 3, "OffBallPest": 3, "Menace": 3,
            "AnkleBraces": 3, "TirelessDefender": 3, "DefensiveLeader": 3, "Hustler": 3, "Interceptor": 2,
            "CatchAndShoot": 3, "CornerSpecialist": 3, "Sniper": 3, "Deadeye": 3, "ClutchShooter": 3,
            "DifficultShots": 2, "Dimer": 3, "FloorGeneral": 3, "NeedleThreader": 2,
            "Unpluckable": 3, "QuickFirstStep": 2, "FearlessFinisher": 2, "Acrobat": 2,
        },
    },
    "Arvydas Sabonis": {
        "potential": 95, "peak": (24, 36),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "PostPlaymaker": 4, "Dimer": 3, "BreakStarter": 4, "NeedleThreader": 3, "BulletPasser": 3,
            "FloorGeneral": 2, "GlueHands": 3, "BackdownPunisher": 3, "HookSpecialist": 3,
            "PostDropStepper": 3, "GraceUnderPressure": 3, "RiseUp": 2, "ProTouch": 3,
            "CatchAndShoot": 3, "SetShooter": 3, "Sniper": 2, "HotSpotHunter": 2,
            "BrickWall": 3, "Box": 3, "ReboundChaser": 3, "RimProtector": 3, "Intimidator": 3, "PostLockdown": 3,
        },
    },
    "Detlef Schrempf": {
        "potential": 89, "peak": (26, 34),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "CatchAndShoot": 3, "CornerSpecialist": 3, "Sniper": 3, "SetShooter": 2, "HotSpotHunter": 2,
            "DifficultShots": 2, "FearlessFinisher": 2, "ProTouch": 2, "BackdownPunisher": 2,
            "Dimer": 2, "PostPlaymaker": 2, "GlueHands": 2, "Unpluckable": 2, "BreakStarter": 2,
            "Box": 2, "ReboundChaser": 2, "Clamps": 2, "PostLockdown": 2, "Hustler": 2,
        },
    },
    "Charles Oakley": {
        "potential": 88, "peak": (25, 34),
        "add_mental": ["Enforcer", "HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "Box": 4, "ReboundChaser": 4, "Worm": 4, "BrickWall": 4, "PutbackArtist": 3,
            "Intimidator": 3, "PostLockdown": 4, "Hustler": 4, "TirelessDefender": 3,
            "DefensiveLeader": 2, "BreakStarter": 3, "PostPlaymaker": 2,
            "BackdownPunisher": 2, "FearlessFinisher": 2, "CatchAndShoot": 1, "RiseUp": 2,
        },
    },
    "Terry Porter": {
        "potential": 89, "peak": (25, 33),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated", "OnCourtCoach"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "Dimer": 3, "FloorGeneral": 3, "NeedleThreader": 3, "HandlesForDays": 3,
            "Unpluckable": 3, "QuickFirstStep": 3, "BailOut": 2, "BreakStarter": 2,
            "CatchAndShoot": 3, "CornerSpecialist": 3, "Sniper": 3, "Deadeye": 2,
            "DifficultShots": 2, "ClutchShooter": 2, "PickPocket": 2, "Clamps": 2, "PickDodger": 2,
        },
    },
    "Xavier McDaniel": {
        "potential": 88, "peak": (23, 30),
        "add_mental": ["Enforcer", "HighWorkEthic"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "FearlessFinisher": 3, "Posterizer": 2, "BackdownPunisher": 3, "FadeAce": 2,
            "DifficultShots": 3, "VolumeShooter": 3, "HotSpotHunter": 2, "ClutchShooter": 2,
            "PutbackArtist": 3, "Box": 2, "ReboundChaser": 2, "Worm": 2,
            "Clamps": 2, "PostLockdown": 2, "Intimidator": 2, "Hustler": 3,
        },
    },
    "A.C. Green": {
        "potential": 88, "peak": (25, 36),
        "add_mental": ["HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "Box": 3, "ReboundChaser": 3, "Worm": 3, "PutbackArtist": 3, "BrickWall": 3,
            "TirelessDefender": 4, "Hustler": 3, "PostLockdown": 2, "Clamps": 2,
            "BreakStarter": 2, "FearlessFinisher": 2, "RiseUp": 2, "Downhill": 2, "FastTwitch": 2,
        },
    },
    "Hot Rod Williams": {
        "potential": 87, "peak": (25, 33),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "RimProtector": 3, "Intimidator": 3, "PostLockdown": 3, "ChasedownArtist": 2,
            "Box": 3, "ReboundChaser": 3, "Worm": 2, "Pogostick": 3, "BrickWall": 2,
            "PutbackArtist": 2, "FearlessFinisher": 2, "LobCityFinisher": 2, "RiseUp": 2, "Hustler": 2,
        },
    },
    "Wayman Tisdale": {
        "potential": 86, "peak": (24, 31),
        "add_mental": ["HighFriendliness", "HighWorkEthic"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "BackdownPunisher": 3, "PostDropStepper": 3, "PostSpinTechnician": 2, "HookSpecialist": 3,
            "GraceUnderPressure": 3, "FastTwitch": 3, "FearlessFinisher": 3, "ProTouch": 2,
            "PutbackArtist": 2, "Box": 2, "ReboundChaser": 2, "BrickWall": 2, "VolumeShooter": 2,
        },
    },
    "Gerald Wilkins": {
        "potential": 87, "peak": (25, 31),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "CatchAndShoot": 3, "CornerSpecialist": 2, "DifficultShots": 3, "Sniper": 2,
            "VolumeShooter": 2, "FearlessFinisher": 2, "Acrobat": 2, "LimitlessTakeoff": 2,
            "Downhill": 2, "QuickFirstStep": 2, "HandlesForDays": 2, "Clamps": 2, "PickDodger": 2,
        },
    },
    "Spud Webb": {
        "potential": 86, "peak": (24, 30),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "GiantSlayer": 4, "Acrobat": 3, "SlitheryFinisher": 3, "LimitlessTakeoff": 3,
            "QuickFirstStep": 4, "Hyperdrive": 3, "HandlesForDays": 3, "Dimer": 3,
            "AnkleBreaker": 3, "NeedleThreader": 2, "Unpluckable": 2, "Downhill": 3,
            "CatchAndShoot": 2, "DifficultShots": 2, "PickPocket": 2, "Hustler": 2,
        },
    },
    "Manute Bol": {
        "potential": 85, "peak": (23, 29),
        "add_mental": ["HighFriendliness", "HighWorkEthic"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "RimProtector": 4, "Intimidator": 4, "PostLockdown": 3, "Pogostick": 3,
            "ChasedownArtist": 2, "BrickWall": 2, "Box": 2, "ReboundChaser": 2,
            "BreakStarter": 2, "DefensiveLeader": 2,
        },
    },
    "Tyrone Corbin": {
        "potential": 90, "peak": (25, 32),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "Clamps": 3, "PickDodger": 3, "Interceptor": 3, "PickPocket": 3,
            "OffBallPest": 3, "TirelessDefender": 3, "Hustler": 3, "DefensiveLeader": 2,
            "CatchAndShoot": 2, "CornerSpecialist": 2, "FearlessFinisher": 2, "Downhill": 2, "Box": 2,
        },
    },
    "Michael Adams": {
        "potential": 86, "peak": (25, 30),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "GiantSlayer": 3, "QuickFirstStep": 3, "Hyperdrive": 3, "HandlesForDays": 3,
            "Dimer": 3, "NeedleThreader": 2, "AnkleBreaker": 2, "Unpluckable": 2,
            "CatchAndShoot": 3, "LimitlessSpotUp": 2, "DifficultShots": 2, "Deadeye": 2,
            "PickPocket": 2, "Clamps": 1,
        },
    },
    "Benoit Benjamin": {
        "potential": 91, "peak": (24, 29),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "RimProtector": 3, "Intimidator": 3, "PostLockdown": 3, "Box": 3,
            "ReboundChaser": 3, "BrickWall": 2, "PutbackArtist": 3, "RiseUp": 3,
            "BackdownPunisher": 2, "HookSpecialist": 2, "GraceUnderPressure": 2, "FastTwitch": 2,
        },
    },
    "Terry Catledge": {
        "potential": 89, "peak": (25, 31),
        "add_mental": ["HighWorkEthic"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "FearlessFinisher": 3, "BackdownPunisher": 3, "PutbackArtist": 3, "RiseUp": 2,
            "GraceUnderPressure": 2, "FastTwitch": 2, "Box": 3, "ReboundChaser": 3,
            "Worm": 2, "BrickWall": 2, "PostLockdown": 2, "Hustler": 2,
        },
    },
    "Mario Elie": {
        "potential": 86, "peak": (28, 35),
        "add_mental": ["Enforcer", "HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "Clamps": 3, "PickDodger": 3, "OffBallPest": 3, "Interceptor": 2,
            "TirelessDefender": 3, "Hustler": 3, "CatchAndShoot": 3, "CornerSpecialist": 3,
            "ClutchShooter": 2, "FearlessFinisher": 1, "Unpluckable": 1,
        },
    },
    "Sam Vincent": {
        "potential": 82, "peak": (25, 31),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "Dimer": 2, "FloorGeneral": 2, "QuickFirstStep": 2, "HandlesForDays": 2,
            "Unpluckable": 2, "FearlessFinisher": 1, "CatchAndShoot": 1,
            "PickDodger": 2, "Clamps": 2, "Interceptor": 1,
        },
    },
    "Blair Rasmussen": {
        "potential": 86, "peak": (25, 31),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "BrickWall": 2, "Box": 3, "ReboundChaser": 2, "RimProtector": 2,
            "Intimidator": 2, "PostLockdown": 2, "PutbackArtist": 2, "CatchAndShoot": 1,
            "HookSpecialist": 2, "BreakStarter": 2,
        },
    },
    "Jon Koncak": {
        "potential": 83, "peak": (25, 31),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "BrickWall": 3, "Box": 3, "ReboundChaser": 2, "RimProtector": 2,
            "Intimidator": 2, "PostLockdown": 3, "BreakStarter": 2, "Hustler": 2,
        },
    },
    "Bill Wennington": {
        "potential": 81, "peak": (25, 33),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "BrickWall": 3, "Box": 2, "ReboundChaser": 2, "CatchAndShoot": 2,
            "SetShooter": 2, "PostLockdown": 2, "BreakStarter": 2, "PostPlaymaker": 2,
        },
    },
    "Joe Kleine": {
        "potential": 81, "peak": (25, 31),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "BrickWall": 3, "Box": 3, "ReboundChaser": 2, "PostLockdown": 2,
            "Intimidator": 2, "PutbackArtist": 2, "BreakStarter": 1, "Hustler": 2,
        },
    },
    "Ed Pinckney": {
        "potential": 82, "peak": (25, 31),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "Box": 2, "ReboundChaser": 3, "Worm": 2, "PutbackArtist": 2,
            "BrickWall": 2, "PostLockdown": 2, "Hustler": 3, "TirelessDefender": 2, "BreakStarter": 1,
        },
    },

    # === 1986 DRAFT ===
    "Roy Tarpley": {
        "potential": 95, "peak": (24, 30),
        "add_mental": ["Enforcer", "HighWorkEthic"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "FearlessFinisher": 3, "BackdownPunisher": 3, "PutbackArtist": 3, "RiseUp": 3,
            "FastTwitch": 3, "GraceUnderPressure": 2, "PostDropStepper": 2,
            "Box": 3, "ReboundChaser": 4, "Worm": 3, "RimProtector": 3,
            "Intimidator": 3, "PostLockdown": 3, "Pogostick": 3, "Hustler": 3,
            "CatchAndShoot": 2, "BreakStarter": 2,
        },
    },
    "Mark Price": {
        "potential": 93, "peak": (25, 33),
        "add_mental": ["AlphaDog", "HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated", "OnCourtCoach"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "CatchAndShoot": 4, "CornerSpecialist": 3, "Sniper": 4, "Deadeye": 3,
            "StopAndPop": 3, "LimitlessSpotUp": 3, "GreenMachine": 3, "ClutchShooter": 3,
            "Dimer": 4, "FloorGeneral": 3, "NeedleThreader": 3, "HandlesForDays": 3,
            "QuickFirstStep": 3, "Unpluckable": 3, "SpaceCreator": 3, "TearDropper": 3,
            "PickPocket": 2, "PickDodger": 2,
        },
    },
    "Brad Daugherty": {
        "potential": 91, "peak": (24, 30),
        "add_mental": ["HighFriendliness", "HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "BackdownPunisher": 3, "PostDropStepper": 3, "PostSpinTechnician": 3, "HookSpecialist": 3,
            "GraceUnderPressure": 3, "ProTouch": 3, "FastTwitch": 2, "RiseUp": 2,
            "PostPlaymaker": 3, "Dimer": 2, "BreakStarter": 3, "GlueHands": 2,
            "Box": 3, "ReboundChaser": 3, "BrickWall": 3, "PostLockdown": 2, "Intimidator": 2,
        },
    },
    "Dennis Rodman": {
        "potential": 92, "peak": (26, 36),
        "add_mental": ["Enforcer", "HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": {
            "ReboundChaser": 4, "Worm": 4, "Box": 4, "Pogostick": 4, "Hustler": 4,
            "TirelessDefender": 4, "Clamps": 4, "PostLockdown": 4, "Intimidator": 3,
            "ChasedownArtist": 3, "OffBallPest": 4, "Menace": 3, "DefensiveLeader": 3,
            "BreakStarter": 3, "PutbackArtist": 3, "BrickWall": 3,
        },
    },
    "Ron Harper": {
        "potential": 90, "peak": (24, 32),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "FearlessFinisher": 3, "Acrobat": 3, "Posterizer": 2, "SlitheryFinisher": 2,
            "LimitlessTakeoff": 2, "Downhill": 3, "QuickFirstStep": 3, "HandlesForDays": 2,
            "Dimer": 2, "Unpluckable": 2, "Clamps": 3, "PickPocket": 3, "Interceptor": 3,
            "PickDodger": 3, "ChasedownArtist": 2, "TirelessDefender": 3, "Hustler": 2,
        },
    },
    "Chuck Person": {
        "potential": 88, "peak": (24, 32),
        "add_mental": ["AlphaDog", "HighWorkEthic", "Expressive"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "CatchAndShoot": 3, "CornerSpecialist": 3, "Sniper": 3, "Deadeye": 3,
            "LimitlessSpotUp": 3, "VolumeShooter": 3, "HotSpotHunter": 3, "ClutchShooter": 2,
            "DifficultShots": 2, "BackdownPunisher": 2, "Box": 2, "ReboundChaser": 2,
        },
    },
    "Drazen Petrovic": {
        "potential": 91, "peak": (25, 33),
        "add_mental": ["AlphaDog", "HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "CatchAndShoot": 4, "CornerSpecialist": 4, "Sniper": 4, "Deadeye": 4,
            "Blinders": 3, "StopAndPop": 3, "LimitlessSpotUp": 3, "GreenMachine": 3,
            "DifficultShots": 3, "VolumeShooter": 3, "HotSpotHunter": 3, "ClutchShooter": 3,
            "SlipperyOffball": 3, "QuickFirstStep": 2, "Unpluckable": 2, "TearDropper": 2,
        },
    },
    "Dell Curry": {
        "potential": 87, "peak": (26, 35),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "CatchAndShoot": 4, "CornerSpecialist": 3, "Sniper": 4, "Deadeye": 3,
            "SetShooter": 3, "SlipperyOffball": 3, "GreenMachine": 3, "VolumeShooter": 2,
            "HotSpotHunter": 3, "DifficultShots": 2, "ClutchShooter": 2, "QuickFirstStep": 1,
        },
    },
    "Jeff Hornacek": {
        "potential": 88, "peak": (25, 34),
        "add_mental": ["HighWorkEthic", "VeryHighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "CatchAndShoot": 4, "CornerSpecialist": 3, "Sniper": 3, "Deadeye": 3,
            "SetShooter": 3, "SlipperyOffball": 3, "HotSpotHunter": 2, "ClutchShooter": 2,
            "Dimer": 3, "FloorGeneral": 2, "NeedleThreader": 2, "Unpluckable": 2,
            "PickPocket": 2, "PickDodger": 2, "Hustler": 2,
        },
    },
    "Nate McMillan": {
        "potential": 87, "peak": (24, 32),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated", "OnCourtCoach"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "PickPocket": 4, "Clamps": 4, "Interceptor": 3, "PickDodger": 3,
            "DefensiveLeader": 3, "OffBallPest": 3, "TirelessDefender": 3, "Hustler": 3,
            "Dimer": 3, "FloorGeneral": 3, "NeedleThreader": 3, "BreakStarter": 2,
            "Unpluckable": 2, "ReboundChaser": 2, "Box": 2,
        },
    },
    "John Salley": {
        "potential": 85, "peak": (24, 31),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "RimProtector": 3, "Intimidator": 3, "PostLockdown": 3, "ChasedownArtist": 2,
            "Pogostick": 3, "Box": 2, "ReboundChaser": 2, "BrickWall": 2,
            "LobCityFinisher": 2, "PutbackArtist": 2, "Hustler": 2, "TirelessDefender": 2,
        },
    },
    "Kevin Duckworth": {
        "potential": 86, "peak": (24, 30),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "BackdownPunisher": 3, "HookSpecialist": 2, "PostDropStepper": 2, "GraceUnderPressure": 2,
            "BrickWall": 3, "Box": 3, "ReboundChaser": 2, "PostLockdown": 2,
            "CatchAndShoot": 1, "SetShooter": 1, "PutbackArtist": 2,
        },
    },
    "Johnny Dawkins": {
        "potential": 84, "peak": (24, 31),
        "add_mental": ["HighWorkEthic", "PositivelyMotivated"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "Dimer": 3, "FloorGeneral": 2, "QuickFirstStep": 3, "HandlesForDays": 2,
            "Unpluckable": 2, "CatchAndShoot": 2, "Sniper": 2, "DifficultShots": 2,
            "FearlessFinisher": 2, "Acrobat": 2, "Clamps": 2, "PickPocket": 2,
        },
    },
    "Scott Skiles": {
        "potential": 83, "peak": (26, 32),
        "add_mental": ["Enforcer", "HighWorkEthic", "OnCourtCoach"],
        "clear_mental": ["LaidBack"],
        "badges": {
            "Dimer": 4, "FloorGeneral": 3, "NeedleThreader": 3, "HandlesForDays": 2,
            "Unpluckable": 2, "CatchAndShoot": 2, "Sniper": 2, "ClutchShooter": 2,
            "Hustler": 3, "OffBallPest": 2, "PickDodger": 2, "TirelessDefender": 2,
        },
    },
    "Harold Pressley": {
        "potential": 84, "peak": (25, 30),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "CatchAndShoot": 3, "CornerSpecialist": 2, "Sniper": 2, "DifficultShots": 2,
            "Clamps": 2, "PickPocket": 2, "Interceptor": 2, "PickDodger": 2,
            "QuickFirstStep": 2, "Unpluckable": 2, "Hustler": 2,
        },
    },
    "Johnny Newman": {
        "potential": 84, "peak": (25, 32),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "FearlessFinisher": 2, "Acrobat": 2, "Downhill": 2, "SlipperyOffball": 2,
            "CatchAndShoot": 2, "DifficultShots": 2, "VolumeShooter": 2,
            "Clamps": 2, "PickDodger": 1, "Hustler": 2,
        },
    },
    "John Williams": {
        "potential": 83, "peak": (24, 31),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "PostPlaymaker": 2, "Dimer": 2, "BreakStarter": 2, "BackdownPunisher": 2,
            "GraceUnderPressure": 2, "Box": 2, "ReboundChaser": 2, "PostLockdown": 2,
            "Clamps": 1, "Hustler": 2,
        },
    },
    "Kenny Walker": {
        "potential": 82, "peak": (24, 30),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "Posterizer": 3, "LimitlessTakeoff": 3, "PutbackArtist": 2, "RiseUp": 2,
            "FearlessFinisher": 2, "Box": 2, "ReboundChaser": 2, "ChasedownArtist": 2,
            "Hustler": 2,
        },
    },
    "William Bedford": {
        "potential": 88, "peak": (24, 30),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "RimProtector": 2, "Intimidator": 2, "PostLockdown": 2, "Box": 2,
            "ReboundChaser": 2, "BrickWall": 2, "PutbackArtist": 2, "RiseUp": 2,
            "HookSpecialist": 2, "BackdownPunisher": 2,
        },
    },
    "Buck Johnson": {
        "potential": 83, "peak": (25, 31),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "CatchAndShoot": 2, "CornerSpecialist": 2, "Sniper": 2, "FearlessFinisher": 2,
            "Downhill": 2, "Clamps": 2, "PickDodger": 1, "Hustler": 2,
        },
    },
    "Larry Krystkowiak": {
        "potential": 83, "peak": (25, 31),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "CatchAndShoot": 2, "SetShooter": 2, "Box": 2, "ReboundChaser": 2,
            "Worm": 2, "BrickWall": 2, "Hustler": 2, "PostLockdown": 1,
        },
    },
    "Walter Berry": {
        "potential": 84, "peak": (24, 30),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "BackdownPunisher": 3, "HookSpecialist": 3, "GraceUnderPressure": 3,
            "FearlessFinisher": 3, "ProTouch": 2, "FastTwitch": 2, "PutbackArtist": 2,
            "Box": 2, "ReboundChaser": 2,
        },
    },
    "Otis Smith": {
        "potential": 83, "peak": (25, 31),
        "add_mental": ["HighWorkEthic"], "clear_mental": ["LaidBack"],
        "badges": {
            "FearlessFinisher": 2, "Acrobat": 2, "Downhill": 2, "CatchAndShoot": 2,
            "DifficultShots": 2, "Clamps": 2, "PickPocket": 1, "Hustler": 2,
        },
    },
}


def synthesize_generic_spec(buf: bytearray, st: Dict[str, Any]) -> Dict[str, Any]:
    """Attribute & 1986-87 stats-driven deterministic spec for remaining 1985/1986 draftees."""
    pos_byte = buf[249]
    is_big = pos_byte in (99, 108)
    is_guard = pos_byte in (72, 81)

    lay = attr(buf, 0x420)
    post_c = attr(buf, 0x423)
    mid = attr(buf, 0x425)
    tp = attr(buf, 0x426)
    bc = attr(buf, 0x428)
    pas = attr(buf, 0x42B)
    idef = attr(buf, 0x42D)
    pdef = attr(buf, 0x42E)
    stl = attr(buf, 0x42F)
    blk = attr(buf, 0x431)
    ddnk = attr(buf, 0x434)

    ppg = (st.get("ppg") or 0.0) if st else 0.0
    apg = (st.get("apg") or 0.0) if st else 0.0
    rpg = (st.get("rpg") or 0.0) if st else 0.0

    # Peak fix: ensure no early-decline truncation (min 24..30)
    pk = struct.unpack_from("<H", buf, 0x72)[0]
    ps, pe = (pk >> 4) & 0x3F, (pk >> 10) & 0x3F
    new_ps = min(max(ps, 24), 26)
    new_pe = max(pe, 30)
    if new_pe - new_ps < 6:
        new_pe = new_ps + 6

    cur_pot = attr(buf, 0x441)
    max_off = max(lay, mid, tp, bc, idef, pdef, blk)
    target_pot = max(cur_pot, min(90, max(78, max_off - 1)))

    badges: Dict[str, int] = {}
    # Shooting
    if tp >= 86 or mid >= 92:
        badges["CatchAndShoot"] = 3 if tp >= 85 else 2
        badges["Sniper"] = 2 if tp >= 85 else 1
        badges["CornerSpecialist"] = 2
        badges["HotSpotHunter"] = 2
        badges["SetShooter"] = 2
    elif tp >= 74 or mid >= 82:
        badges["CatchAndShoot"] = 2
        badges["CornerSpecialist"] = 1
        badges["SetShooter"] = 1
    if mid >= 88 or ppg >= 14.0:
        badges["DifficultShots"] = 2
        badges["VolumeShooter"] = 2 if ppg >= 14.0 else 1

    # Finishing
    if lay >= 75 or ddnk >= 75:
        badges["FearlessFinisher"] = 2
        if ddnk >= 80:
            badges["Posterizer"] = 2
            badges["LimitlessTakeoff"] = 2
    if is_big or post_c >= 75:
        badges["BrickWall"] = 2
        badges["Box"] = 2
        badges["ReboundChaser"] = 3 if rpg >= 7.5 else 2
        badges["PutbackArtist"] = 2
        if post_c >= 78:
            badges["BackdownPunisher"] = 2
            badges["HookSpecialist"] = 2

    # Playmaking
    if bc >= 80 or pas >= 76 or apg >= 4.5:
        badges["Dimer"] = 2 if (pas >= 80 or apg >= 5.0) else 1
        badges["Unpluckable"] = 2 if bc >= 84 else 1
        badges["QuickFirstStep"] = 2 if bc >= 82 else 1
        badges["HandlesForDays"] = 2 if bc >= 84 else 1
        if is_guard:
            badges["FloorGeneral"] = 2 if apg >= 5.0 else 1

    # Defense
    if pdef >= 80 or stl >= 80:
        badges["Clamps"] = 3 if pdef >= 88 else 2
        badges["PickDodger"] = 2
        badges["PickPocket"] = 2 if stl >= 82 else 1
        badges["TirelessDefender"] = 2
    if idef >= 82 or blk >= 80:
        badges["PostLockdown"] = 2
        badges["Intimidator"] = 2
        if blk >= 80:
            badges["RimProtector"] = 2
    badges.setdefault("Hustler", 2 if (ppg >= 10.0 or rpg >= 6.0) else 1)

    return {
        "potential": target_pot,
        "peak": (new_ps, new_pe),
        "add_mental": ["HighWorkEthic"] + (["PositivelyMotivated"] if ppg >= 12.0 else []),
        "clear_mental": ["LaidBack", "NegativelyMotivated"],
        "badges": badges,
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
    changes: Dict[str, Any] = {}
    if apply_potential:
        new_pot_raw = rating_to_raw(spec["potential"])
        old_pot_raw = buf[0x441]
        if new_pot_raw > old_pot_raw:
            buf[0x441] = new_pot_raw
            changes["potential"] = (25 + old_pot_raw // 3, spec["potential"])

    ps, pe = spec["peak"]
    old_pk = struct.unpack_from("<H", buf, 0x72)[0]
    new_pk = (old_pk & 0x000F) | ((ps & 0x3F) << 4) | ((pe & 0x3F) << 10)
    if new_pk != old_pk:
        struct.pack_into("<H", buf, 0x72, new_pk)
        changes["peak"] = (((old_pk >> 4) & 0x3F, (old_pk >> 10) & 0x3F), (ps, pe))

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
    parser = argparse.ArgumentParser(description="Fix 1985 & 1986 draftees 1986-87 badges & growth limits")
    parser.add_argument("--commit", action="store_true", help="Write to live NBA2K22.exe RAM and SQLite")
    parser.add_argument("--dry-run", action="store_true", help="Preview only")
    args = parser.parse_args()
    commit = args.commit and not args.dry_run

    prof = json.loads(PROF_PATH.read_text(encoding="utf-8"))
    badge_fields = prof.get("badge_fields", {})
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    latest_snap = conn.execute("SELECT snapshot_id FROM monthly_snapshots ORDER BY rowid DESC LIMIT 1").fetchone()["snapshot_id"]
    stats_map = {
        norm_name(r["player_name"]): dict(r)
        for r in conn.execute("SELECT * FROM player_monthly_stats WHERE snapshot_id=?", (latest_snap,)).fetchall()
    }
    conn.close()

    mem = GameMemory(process_name="NBA2K22.exe", read_only=not commit)
    cal = AddressCalibrator(mem)
    ok, _, teams = cal.check_and_calibrate_teams()
    assert ok and len(teams) == 30

    hist_norm = {norm_name(k): (k, v) for k, v in HISTORICAL_SPECS_85_86.items()}
    badge_offs = sorted({m["offset"] for m in badge_fields.values() if m["offset"] < 1264})

    results: List[Dict[str, Any]] = []
    db_specs: Dict[Tuple[int, str], Dict[str, Any]] = {}

    for tid, tinfo in sorted(teams.items()):
        taddr = tinfo["address"]
        tabbr = tinfo["abbreviation"]
        for slot in range(25):
            p_addr = mem.read_uint64(taddr + slot * 8)
            if p_addr <= 0x10000:
                continue
            dy = mem.read_bytes(p_addr + 0x179, 1)[0]
            if dy not in (85, 123, 124):
                continue
            last = mem.read_bytes(p_addr + 0x00, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            first = mem.read_bytes(p_addr + 0x28, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            full_name = f"{first} {last}".strip()
            nk = norm_name(full_name)

            orig_buf = bytearray(mem.read_bytes(p_addr, 1264))
            if nk in hist_norm:
                _, spec = hist_norm[nk]
                source_kind = "historical"
            else:
                spec = synthesize_generic_spec(orig_buf, stats_map.get(nk, {}))
                source_kind = "attr_stats"

            before_b = decode_badges(orig_buf, badge_fields)
            new_buf = bytearray(orig_buf)
            changes = apply_spec_to_buffer(new_buf, spec, badge_fields, apply_potential=True)
            after_b = decode_badges(new_buf, badge_fields)

            if commit and bytes(new_buf) != bytes(orig_buf):
                mem.write_bytes(p_addr + 0x72, bytes(new_buf[0x72:0x74]))
                mem.write_bytes(p_addr + 0x441, bytes([new_buf[0x441]]))
                for boff in badge_offs:
                    if new_buf[boff] != orig_buf[boff]:
                        mem.write_bytes(p_addr + boff, bytes([new_buf[boff]]))
                        assert mem.read_bytes(p_addr + boff, 1)[0] == new_buf[boff]
                assert mem.read_bytes(p_addr + 0x72, 2) == bytes(new_buf[0x72:0x74])
                assert mem.read_bytes(p_addr + 0x441, 1)[0] == new_buf[0x441]

            db_specs[(dy, nk)] = spec
            results.append({
                "name": full_name,
                "team": tabbr,
                "draft_0x179": dy,
                "source": source_kind,
                "badges_before": len(before_b),
                "badges_after": len(after_b),
                "changes": changes,
            })

    mem.close()

    db_synced = 0
    if commit and DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        rows = conn.execute(
            "SELECT team_id, roster_slot, player_name, raw_struct FROM player_source_details WHERE snapshot_id=?",
            (latest_snap,),
        ).fetchall()
        for db_tid, db_slot, db_pname, r_struct in rows:
            if not r_struct or len(r_struct) < 1264:
                continue
            dy = r_struct[0x179]
            if dy not in (85, 123, 124):
                continue
            last = r_struct[0x00:0x28].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            first = r_struct[0x28:0x50].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            full_db = f"{first} {last}".strip() or db_pname
            nk = norm_name(full_db)
            if (dy, nk) in db_specs:
                ba = bytearray(r_struct)
                apply_spec_to_buffer(ba, db_specs[(dy, nk)], badge_fields, apply_potential=False)
                conn.execute(
                    "UPDATE player_source_details SET raw_struct=? WHERE snapshot_id=? AND team_id=? AND roster_slot=?",
                    (bytes(ba), latest_snap, db_tid, db_slot),
                )
                db_synced += 1
        conn.commit()
        conn.close()

    receipt = {
        "timestamp": datetime.now().isoformat(),
        "mode": "COMMIT" if commit else "DRY_RUN",
        "snapshot": latest_snap,
        "processed_1985_1986": len(results),
        "historical_count": sum(1 for r in results if r["source"] == "historical"),
        "attr_stats_count": sum(1 for r in results if r["source"] == "attr_stats"),
        "db_synced": db_synced,
        "results": results,
    }
    out_receipt = OUT_DIR / "1985_1986_DRAFT_BADGES_AND_GROWTH_RECEIPT.json"
    out_receipt.write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"[{'COMMIT' if commit else 'DRY-RUN'}] Processed 1985/1986 draftees: {len(results)} (historical={receipt['historical_count']}, attr_stats={receipt['attr_stats_count']}) | DB synced: {db_synced}")
    for r in sorted(results, key=lambda x: x["badges_after"] - x["badges_before"], reverse=True)[:20]:
        print(f"  [{r['team']}] {r['name']:<22} (0x179={r['draft_0x179']}) | Badges: {r['badges_before']:>2} -> {r['badges_after']:>2} | Pot={r['changes'].get('potential','OK')} | Peak={r['changes'].get('peak','OK')}")
    print(f"[*] Receipt: {out_receipt}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
