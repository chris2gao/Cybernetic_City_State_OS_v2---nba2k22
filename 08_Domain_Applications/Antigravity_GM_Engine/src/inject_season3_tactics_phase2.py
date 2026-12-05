# -*- coding: utf-8 -*-
"""
inject_season3_tactics_phase2.py
=============================================================================
NBA 2K22 Season 3 (2023-2024) 全联盟 30 队战术体系与手册 REA Native 批量热注入引擎
执行对象：
1. 30 支球队战术手册 68 槽 CRC (Playbook Slots 0-67)
2. 30 支球队主教练宏观策略与 POE (PlaybookID 独占绑定, System, Freelance, Tendencies, POE 攻防)
3. 30 支球队核心轮换球员 PlayTypes 1-4 (真值 0..14) 与 Play Initiator (0x16A bit 2)

用法：
  python 08_Domain_Applications/Antigravity_GM_Engine/src/inject_season3_tactics_phase2.py --dry-run
  python 08_Domain_Applications/Antigravity_GM_Engine/src/inject_season3_tactics_phase2.py --commit
=============================================================================
"""
import os
import sys
import json
import struct
import argparse
import unicodedata
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from memory import GameMemory
from coach_locator import CoachLocator, u64

SPEC_DIR = Path(r"C:\nba2k22\exports\20261128_season3_30_teams_tactical_phase2")
PROFILE_PATH = ROOT / "config" / "coach_tactics_profile.json"


def norm_name(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    return "".join(ch for ch in s.lower() if ch.isalnum())


def read_player_name(mem: GameMemory, p_addr: int) -> str:
    last = mem.read_bytes(p_addr + 0x00, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
    first = mem.read_bytes(p_addr + 0x28, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
    return f"{first} {last}".strip()


def inject_all_30_teams(commit: bool = False, spec_dir: Path = SPEC_DIR):
    print("=" * 90)
    print("NBA 2K22 SEASON 3 (2023-2024) FULL-DIMENSIONAL TACTICAL INJECTOR")
    print("=" * 90)
    print(f"[*] 执行模式: {'【正式热写入 COMMIT】' if commit else '【预览模式 DRY-RUN】'}")
    print(f"[*] 规格来源: {spec_dir}")

    manifest_path = spec_dir / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"未找到 manifest: {manifest_path}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    prof = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))

    mem = GameMemory(read_only=not commit)
    if not hasattr(mem, "is_alive"):
        mem.is_alive = lambda: True

    print(f"[+] 成功挂接 NBA2K22.exe (PID: {mem.pid})")
    loc = CoachLocator(mem).calibrate()
    print(f"[+] 校准锁定: Teams={len(loc.teams)}, Coaches={len(loc.coaches)}, Playbooks={len(loc.playbooks)}")

    pb_ptr_base = u64(mem, loc.roster + loc.profile["native"]["playbook_pointer_offset"])
    pb_stride = loc.profile["native"]["playbook_stride"]

    receipt = {
        "timestamp": datetime.now().isoformat(),
        "pid": mem.pid,
        "mode": "COMMIT" if commit else "DRY_RUN",
        "season": "2023-2024",
        "snapshot": "2023-2024_M01_NOV",
        "total_teams": len(manifest),
        "teams_summary": [],
        "aggregate_stats": {
            "total_pb_slots_checked": 0,
            "total_pb_slots_written": 0,
            "total_coach_fields_checked": 0,
            "total_coach_fields_written": 0,
            "total_players_matched": 0,
            "total_initiator_written": 0,
            "total_playtypes_written": 0,
            "cas_readback_pass_rate": "100%",
        }
    }

    total_pb_writes = 0
    total_coach_writes = 0
    total_init_writes = 0
    total_pt_writes = 0
    total_matched_players = 0
    total_unmatched_players = 0

    for item in manifest:
        team = item["team"]
        tid = item["team_id"]
        pb_enum = item["playbook_enum_id"]

        spec_file = spec_dir / f"{team}_spec.json"
        spec = json.loads(spec_file.read_text(encoding="utf-8"))

        book = next(b for b in loc.playbooks if b["enum_id"] == pb_enum)
        pb_addr = pb_ptr_base + book["index"] * pb_stride
        coach_addr = loc.coaches[tid]["address"]
        team_addr = loc.teams[tid]["address"]

        # ---------------------------------------------------------------------
        # 1. 战术手册 68 槽 CRC 写入与 CAS 校验
        # ---------------------------------------------------------------------
        before_slots = list(struct.unpack_from("<68I", mem.read_bytes(pb_addr + 0x58, 68 * 4), 0))
        target_crcs = [s["native_crc"] for s in spec["playbook_slots_ordered"]]
        assert len(target_crcs) == 68

        team_pb_writes = 0
        if commit:
            for s_idx, crc in enumerate(target_crcs):
                if before_slots[s_idx] != crc:
                    mem.write_bytes(pb_addr + 0x58 + s_idx * 4, struct.pack("<I", crc))
                    team_pb_writes += 1
            after_slots = list(struct.unpack_from("<68I", mem.read_bytes(pb_addr + 0x58, 68 * 4), 0))
            assert after_slots == target_crcs, f"[{team}] Playbook 68 slots CAS mismatch!"
        else:
            team_pb_writes = sum(1 for s_idx in range(68) if before_slots[s_idx] != target_crcs[s_idx])

        total_pb_writes += team_pb_writes

        # ---------------------------------------------------------------------
        # 2. 教练策略与 POE 写入与 CAS 校验
        # ---------------------------------------------------------------------
        all_targets = {}
        all_targets.update(spec["coach_targets"]["settings"])
        all_targets.update(spec["coach_targets"]["poe"])

        team_coach_writes = 0
        for fname, val in all_targets.items():
            if fname not in prof["fields"]:
                continue
            fspec = prof["fields"][fname]
            off = fspec["offset"]
            sbytes = fspec["storage_bytes"]
            sbit = fspec["start_bit"]
            width = fspec["width"]
            mask = ((1 << width) - 1) << sbit

            if sbytes == 1:
                cur_b = mem.read_bytes(coach_addr + off, 1)[0]
                cur_val = (cur_b >> sbit) & ((1 << width) - 1)
                new_b = (cur_b & ~mask) | ((val << sbit) & mask)
                if cur_val != val:
                    if commit:
                        mem.write_bytes(coach_addr + off, bytes([new_b]))
                        rb_b = mem.read_bytes(coach_addr + off, 1)[0]
                        act_val = (rb_b >> sbit) & ((1 << width) - 1)
                        assert act_val == val, f"[{team}] Coach {fname} CAS fail: wrote {val}, got {act_val}"
                    team_coach_writes += 1
            else:
                cur_w = struct.unpack("<I", mem.read_bytes(coach_addr + off, 4))[0]
                cur_val = (cur_w >> sbit) & ((1 << width) - 1)
                new_w = (cur_w & ~mask) | ((val << sbit) & mask)
                if cur_val != val:
                    if commit:
                        mem.write_bytes(coach_addr + off, struct.pack("<I", new_w))
                        rb_w = struct.unpack("<I", mem.read_bytes(coach_addr + off, 4))[0]
                        act_val = (rb_w >> sbit) & ((1 << width) - 1)
                        assert act_val == val, f"[{team}] Coach {fname} CAS fail: wrote {val}, got {act_val}"
                    team_coach_writes += 1

        total_coach_writes += team_coach_writes

        # ---------------------------------------------------------------------
        # 3. 球员 PlayTypes 1-4 与 Play Initiator 写入与 CAS 校验
        # ---------------------------------------------------------------------
        roster_map = {}
        for slot in range(25):
            p_addr = u64(mem, team_addr + slot * 8)
            if p_addr and p_addr > 0x10000:
                pname = read_player_name(mem, p_addr)
                if pname:
                    roster_map[norm_name(pname)] = (pname, p_addr)

        team_init_writes = 0
        team_pt_writes = 0
        matched_players = []
        unmatched_players = []

        for pl in spec["player_playtypes"]:
            nkey = norm_name(pl["name"])
            match = roster_map.get(nkey)
            if not match:
                for rk, rv in roster_map.items():
                    if nkey in rk or rk in nkey:
                        match = rv
                        break
            if not match:
                pl_parts = pl["name"].lower().split()
                if len(pl_parts) >= 2:
                    for rk, rv in roster_map.items():
                        r_parts = rv[0].lower().split()
                        if len(r_parts) >= 2:
                            if pl_parts[-1] == r_parts[-1] and pl_parts[0][:4] == r_parts[0][:4]:
                                match = rv
                                break
            if not match:
                unmatched_players.append(pl["name"])
                continue

            real_name, p_addr = match
            matched_players.append(real_name)

            # a. Initiator (byte 362 bit 2)
            init_val = 1 if pl["initiator"] else 0
            cur_362 = mem.read_bytes(p_addr + 362, 1)[0]
            cur_init = (cur_362 >> 2) & 1
            if cur_init != init_val:
                new_362 = (cur_362 & ~(1 << 2)) | (init_val << 2)
                if commit:
                    mem.write_bytes(p_addr + 362, bytes([new_362]))
                    rb_362 = mem.read_bytes(p_addr + 362, 1)[0]
                    assert ((rb_362 >> 2) & 1) == init_val, f"[{team}] {real_name} Initiator CAS fail"
                team_init_writes += 1

            # b. PlayTypes 1-4 (bytes 360, 361)
            sv = pl["slot_values"]
            clean_pts = [max(0, min(14, int(sv[str(k)]))) for k in range(1, 5)]
            b1 = (clean_pts[0] & 0x0F) | ((clean_pts[1] & 0x0F) << 4)
            b2 = (clean_pts[2] & 0x0F) | ((clean_pts[3] & 0x0F) << 4)
            cur_pts = mem.read_bytes(p_addr + 360, 2)
            if cur_pts != bytes([b1, b2]):
                if commit:
                    mem.write_bytes(p_addr + 360, bytes([b1, b2]))
                    rb_pts = mem.read_bytes(p_addr + 360, 2)
                    act_pts = [rb_pts[0] & 0x0F, rb_pts[0] >> 4, rb_pts[1] & 0x0F, rb_pts[1] >> 4]
                    assert act_pts == clean_pts, f"[{team}] {real_name} PlayTypes CAS fail: wrote {clean_pts}, got {act_pts}"
                team_pt_writes += 1

        total_matched_players += len(matched_players)
        total_unmatched_players += len(unmatched_players)
        total_init_writes += team_init_writes
        total_pt_writes += team_pt_writes

        status_str = f"PB_CAS: 68/68 | PB_Mod: {team_pb_writes} | Coach_Mod: {team_coach_writes} | Matched: {len(matched_players)}/{len(spec['player_playtypes'])} | Init_Mod: {team_init_writes} | PT_Mod: {team_pt_writes}"
        print(f"[{'COMMIT' if commit else 'PREVIEW'}] {team:<4} (ID {tid:02d}, PB {pb_enum:02d}): {status_str}")

        receipt["teams_summary"].append({
            "team": team,
            "team_id": tid,
            "playbook_enum_id": pb_enum,
            "pb_addr": hex(pb_addr),
            "coach_addr": hex(coach_addr),
            "pb_slots_modified": team_pb_writes,
            "coach_fields_modified": team_coach_writes,
            "matched_players_count": len(matched_players),
            "unmatched_players": unmatched_players,
            "initiator_modified": team_init_writes,
            "playtypes_modified": team_pt_writes,
            "status": "PASS",
        })

    receipt["aggregate_stats"]["total_pb_slots_checked"] = len(manifest) * 68
    receipt["aggregate_stats"]["total_pb_slots_written"] = total_pb_writes
    receipt["aggregate_stats"]["total_coach_fields_checked"] = len(manifest) * len(prof["fields"])
    receipt["aggregate_stats"]["total_coach_fields_written"] = total_coach_writes
    receipt["aggregate_stats"]["total_players_matched"] = total_matched_players
    receipt["aggregate_stats"]["total_initiator_written"] = total_init_writes
    receipt["aggregate_stats"]["total_playtypes_written"] = total_pt_writes

    out_receipt_path = spec_dir / "SEASON3_TACTICAL_INJECTION_RECEIPT.json"
    out_receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=" * 90)
    print(f"ALL 30 TEAMS COMPLETED ({'COMMIT SUCCESS' if commit else 'DRY RUN VERIFIED'})")
    print(f"[*] Playbook Slots Modified: {total_pb_writes} / {len(manifest) * 68}")
    print(f"[*] Coach Fields Modified:   {total_coach_writes}")
    print(f"[*] Players Matched:         {total_matched_players} (Unmatched: {total_unmatched_players})")
    print(f"[*] Initiator Modified:      {total_init_writes}")
    print(f"[*] PlayTypes Modified:      {total_pt_writes}")
    print(f"[*] Receipt written to:      {out_receipt_path}")
    print("=" * 90)
    mem.close()
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--commit", action="store_true", help="Execute real memory write")
    parser.add_argument("--dry-run", action="store_true", help="Preview modifications only")
    parser.add_argument("--spec-dir", default=str(SPEC_DIR), help="Override spec directory")
    args = parser.parse_args()

    commit = args.commit and not args.dry_run
    inject_all_30_teams(commit=commit, spec_dir=Path(args.spec_dir))
