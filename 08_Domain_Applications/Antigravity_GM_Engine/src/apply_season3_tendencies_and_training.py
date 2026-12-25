# -*- coding: utf-8 -*-
"""
apply_season3_tendencies_and_training.py
=============================================================================
NBA 2K22 Season 3 (2023-2024) 30 队 99 项倾向调校与球员训练计划注入引擎
严格遵循:
1. Doc 85: 球员全维度 99 项倾向校准与战术重力标准规范
   - 战术重力与触球权 (Shot Tendency 0x458 / Touches 0x499)
   - 单打分层与组织分球 (ISO 0x49D..0x4A0 / Dish To Open 0x498)
   - 控球门槛与年轻成长豁免 (Dribble Moves 0x48D..0x494 / No Move 0x495)
   - 挡拆顺下与外弹平滑化 (Roll vs Pop 0x49B)
   - 犯规天花板硬锁 (Foul 0x4B8 <= 50, Hard Foul 0x4B9 <= 35)
2. Doc 86: 球员训练模板选择与负荷管理防伤标准规范
   - 个人训练结构体 (stride 796, 偏移 0x318 位域打包)
   - 阶梯式负荷管理: 年轻(<=25岁) Medium(3)保障成长, 老将(>=26岁) Low(2)防伤控疲劳
   - 个人覆盖开关: is_intensity_overriden = 1
   - 九大原生训练模板 (player_type: 0..8) 基于球员位置与攻防技能特化匹配
   - 团队背靠背赛前/赛后双重休息锁 (team_training 0x54: bits 4,5 = 1)
3. CAS 实时回读验证 100% PASS 与 SQLite 数据库双写持久化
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
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from memory import GameMemory
from address_calibrator import AddressCalibrator
import config

DB_PATH = Path(r"C:\nba2k22\saves\MyLEAGUE0005\league_state.sqlite")


def get_default_paths(season: str):
    season_under = season.replace("-", "_")
    reports_dir = ROOT / "docs" / f"tactical_designs_{season_under}"
    if season_under == "2023_2024":
        sim_focus_dir = Path(r"C:\nba2k22\exports\20261128_season3_sim_focus_execution")
        out_dir = Path(r"C:\nba2k22\exports\20261128_season3_tendencies_training_execution")
    else:
        today_tag = datetime.now().strftime("%Y%m%d")
        sim_focus_dir = Path(rf"C:\nba2k22\exports\{today_tag}_{season_under}_sim_focus_execution")
        out_dir = Path(rf"C:\nba2k22\exports\{today_tag}_{season_under}_tendencies_training_execution")
    return reports_dir, sim_focus_dir, out_dir


def norm_name(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    return "".join(ch for ch in s.lower() if ch.isalnum())


def determine_training_template(pos_code: int, bc: int, tp: int, mr: int, idef: int, pdef: int, blk: int, reb: int, lay: int = 65, is_core: bool = False) -> int:
    """
    基于位置、核心定位、属性与技能特征智能匹配九大原生训练模板:
    0: ALL_AROUND, 1: TWO_WAY, 2: OFFENSIVE, 3: DEFENSIVE, 4: ATHLETIC,
    5: REBOUNDING, 6: PLAYMAKING, 7: OUTSIDE, 8: INSIDE
    """
    if pos_code == 0:  # PG
        if bc >= 85 and pdef >= 80:
            return 1  # TWO_WAY
        elif bc >= 85:
            return 6  # PLAYMAKING
        elif tp >= 82 or mr >= 82 or is_core:
            return 2  # OFFENSIVE
        else:
            return 0  # ALL_AROUND
    elif pos_code in (1, 2):  # SG / SF
        if (tp >= 80 or mr >= 85 or lay >= 85) and pdef >= 78:
            return 1  # TWO_WAY (攻防兼备核心如乔丹不再误判为纯防守)
        elif tp >= 85:
            return 7  # OUTSIDE
        elif tp >= 80 or mr >= 80 or lay >= 84 or is_core:
            return 2  # OFFENSIVE
        elif pdef >= 84:
            return 3  # DEFENSIVE (仅限非进攻核心的纯防守尖兵)
        elif bc >= 82:
            return 0  # ALL_AROUND
        else:
            return 4  # ATHLETIC
    elif pos_code == 3:  # PF
        if tp >= 78:
            return 7  # OUTSIDE (Stretch 4)
        elif idef >= 80 and reb >= 80:
            return 5  # REBOUNDING
        elif idef >= 82 or blk >= 80:
            return 3  # DEFENSIVE
        elif mr >= 80 or tp >= 75:
            return 1  # TWO_WAY
        else:
            return 8  # INSIDE
    else:  # Center (4)
        if tp >= 75:
            return 7  # OUTSIDE (Stretch 5)
        elif reb >= 85:
            return 5  # REBOUNDING
        elif blk >= 82 and idef >= 82:
            return 3  # DEFENSIVE
        else:
            return 8  # INSIDE


def execute_tendencies_and_training(
    commit: bool = False,
    season: str = "2023_2024",
    out_dir_override: str = None,
    sim_focus_dir_override: str = None,
):
    season_under = season.replace("-", "_")
    season_dash = season.replace("_", "-")
    season_start_year = int(season_under.split("_")[0])
    reports_dir, default_sim_dir, default_out_dir = get_default_paths(season_under)
    sim_focus_dir = Path(sim_focus_dir_override) if sim_focus_dir_override else default_sim_dir
    out_dir = Path(out_dir_override) if out_dir_override else default_out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 95)
    print(f"NBA 2K22 ({season_dash}) 30-TEAM TENDENCIES & TRAINING ENGINE (DOC 85 & 86)")
    print("=" * 95)
    print(f"[*] 执行模式: {'【正式热写入 COMMIT】' if commit else '【预览模式 DRY-RUN】'}")

    mem = GameMemory(process_name="NBA2K22.exe", read_only=not commit)
    calibrator = AddressCalibrator(mem)
    ok, _, teams = calibrator.check_and_calibrate_teams()
    assert ok and len(teams) == 30
    print(f"[+] 成功连接 NBA2K22.exe (PID: {mem.pid}), 30 支核心球队已就绪")

    training_root = mem.read_uint64(mem.base_address + 0x0632B480)
    pt_base = training_root + 0xC60

    # 建立训练索引表: native_player_id -> training entry address
    training_map = {}
    for i in range(786):
        entry = pt_base + i * 796
        pid = mem.read_uint32(entry + 0x00)
        if 0 < pid < 0xFFFFFFFF:
            training_map[pid] = entry
    print(f"[+] 已索引原生球员训练项: {len(training_map)} 个槽位")

    # 验证并加固全联盟 30 队团队防伤保护 (Team Training 0x54)
    team_training_updated = 0
    for tid in range(30):
        t_entry = training_root + tid * 88
        v54 = mem.read_bytes(t_entry + 0x54, 1)[0]
        # bit 4: rest_before_b2b, bit 5: rest_after_b2b
        new_v54 = v54 | (1 << 4) | (1 << 5)
        if new_v54 != v54:
            if commit:
                mem.write_bytes(t_entry + 0x54, bytes([new_v54]))
                assert mem.read_bytes(t_entry + 0x54, 1)[0] == new_v54
            team_training_updated += 1
    print(f"[+] 团队层级背靠背赛前/赛后双重休息锁: 30 支球队全量加固 (更新 {team_training_updated} 队)")

    receipt = {
        "timestamp": datetime.now().isoformat(),
        "pid": mem.pid,
        "mode": "COMMIT" if commit else "DRY_RUN",
        "season": season_dash,
        "total_teams": len(teams),
        "total_tendencies_players_updated": 0,
        "total_training_players_updated": 0,
        "teams_summary": [],
    }

    db_updates = []

    for tid in sorted(teams.keys()):
        tabbr = teams[tid]["abbreviation"]
        tname = teams[tid]["name"]
        taddr = teams[tid]["address"]

        # 读取该队战术报告中的第一/二核心、首发五虎与轮换替补
        rep_path = reports_dir / f"{tabbr}_{season_under}_TACTICAL_DESIGN_REPORT.md"
        c1_name, c2_name, c3_name = None, None, None
        starter_norms, rot_norms = set(), set()
        if rep_path.exists():
            rep_doc = rep_path.read_text(encoding="utf-8")
            m_c1 = re.search(r"第一核心与进攻发动机\*\*：\*\*([^*]+)\*\*", rep_doc)
            m_c2 = re.search(r"第二核心与二号终结点\*\*：\*\*([^*]+)\*\*", rep_doc)
            c1_name = m_c1.group(1).strip() if m_c1 else None
            c2_name = m_c2.group(1).strip() if m_c2 else None
            starter_norms = {norm_name(m[1].strip()) for m in re.findall(r"- 首发 (PG|SG|SF|PF|C):\s+\*\*([^*]+)\*\*", rep_doc)}
            rot_m = re.search(r"主要轮换席深度[^\n]*?包含\s*([^\n]+?)\s*等", rep_doc)
            if rot_m:
                rot_norms = {norm_name(p.strip()) for p in rot_m.group(1).split(",") if len(p.strip()) > 2}

        sim_spec_path = sim_focus_dir / f"{tabbr}_sim_focus_spec.json"
        if sim_spec_path.exists():
            sim_spec = json.loads(sim_spec_path.read_text(encoding="utf-8"))
            for opt in sim_spec.get("scoring_options", []):
                oname = opt.get("name")
                if oname and norm_name(oname) not in {norm_name(c1_name or ""), norm_name(c2_name or "")}:
                    c3_name = oname
                    break

        team_tend_updates = 0
        team_train_updates = 0
        player_records = []

        for slot in range(25):
            p_addr = mem.read_uint64(taddr + slot * 8)
            if p_addr <= 0x10000:
                continue

            last = mem.read_bytes(p_addr + 0x00, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            first = mem.read_bytes(p_addr + 0x28, 40).decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            full_name = f"{first} {last}".strip()
            norm_p = norm_name(full_name)

            # 读取关键基础属性
            pid = mem.read_uint16(p_addr + 0x2F8)
            pos_byte = mem.read_bytes(p_addr + 249, 1)[0]
            
            # 解码位置枚举 (0: PG, 1: SG, 2: SF, 3: PF, 4: C)
            if pos_byte == 108:  # 0x6C Center
                pos_code = 4
            elif pos_byte in (99, 83):  # 0x63, 0x53 PF / SF-PF
                pos_code = 3 if pos_byte == 99 else 2
            elif pos_byte in (90, 81):  # 0x5A, 0x51 SF / SG
                pos_code = 2 if pos_byte == 90 else 1
            elif pos_byte == 72:  # 0x48 PG
                pos_code = 0
            else:
                pos_code = 1 if pos_byte > 80 else 0

            # 读取出生日期与年龄
            raw_dob = mem.read_bytes(p_addr, 0x100)
            try:
                birth = date(int.from_bytes(raw_dob[0x6E:0x70], "little") & 0xFFF, raw_dob[0x6F] >> 4, raw_dob[0x70] & 31)
                age = season_start_year - birth.year
            except:
                age = 26  # 默认基准成熟年龄

            # 读取关键属性 (转换为 25~99 评分)
            lay = 25 + mem.read_bytes(p_addr + 0x420, 1)[0] // 3
            bc = 25 + mem.read_bytes(p_addr + 1064, 1)[0] // 3
            tp = 25 + mem.read_bytes(p_addr + 1062, 1)[0] // 3
            mr = 25 + mem.read_bytes(p_addr + 1061, 1)[0] // 3
            idef = 25 + mem.read_bytes(p_addr + 1069, 1)[0] // 3
            pdef = 25 + mem.read_bytes(p_addr + 1070, 1)[0] // 3
            blk = 25 + mem.read_bytes(p_addr + 1073, 1)[0] // 3
            reb = 25 + mem.read_bytes(p_addr + 1068, 1)[0] // 3

            # 角色分层判定 (严格对齐报告核心/首发/轮换)
            is_c1 = c1_name and norm_name(c1_name) == norm_p
            is_c2 = c2_name and norm_name(c2_name) == norm_p
            is_c3 = c3_name and norm_name(c3_name) == norm_p
            is_starter = norm_p in starter_norms
            is_rot = norm_p in rot_norms

            # =========================================================================
            # PART 1: 99 项倾向调校 (DOC 85 核心规范)
            # =========================================================================
            # 读取当前原始 99 字节倾向块 (0x458 .. 0x4BA)
            cur_tend = bytearray(mem.read_bytes(p_addr + 0x458, 99))
            orig_tend = bytes(cur_tend)

            # 1.1 战术重力放大器 (Shot Tendency 0x458) 与触球权 (Touches 0x499) + 战术纪律 (Play Discipline 0x4A1)
            # 偏移相对 0x458 (按 R04B 核验): Shot=0, AttackStrongOnDrive=63(0x497), Dish=64(0x498), Touches=65(0x499), PlayDiscipline=73(0x4A1)
            is_creator = (bc >= 84 or (pos_code == 0 and bc >= 80))
            if is_c1:
                cur_tend[0] = 92 if (mr >= 86 or tp >= 80 or lay >= 86) else 88  # Shot (>=88)
                cur_tend[65] = 95  # Touches (绝对大核, >=80+)
                cur_tend[64] = 88 if bc >= 85 else 75  # 0x498 Dish to open man
                cur_tend[73] = 12  # 0x4A1 Play Discipline: 核心低纪律 (<=20)，多自由发挥
                if tp >= 80:
                    cur_tend[36] = min(85, max(cur_tend[36], 75))  # 0x47C (1148) Stepback 3
                    cur_tend[34] = min(80, max(cur_tend[34], 65))  # 0x47A (1146) Contested 3
                # 单打梯队 0x49D..0x4A0 (ISO vs Elite/Good/Avg/Poor)
                cur_tend[69] = 70  # vs Elite
                cur_tend[70] = 82  # vs Good
                cur_tend[71] = 92  # vs Avg
                cur_tend[72] = 98  # vs Poor
            elif is_c2:
                cur_tend[0] = 86 if (mr >= 84 or tp >= 80 or lay >= 84) else 82  # Shot (>=82)
                cur_tend[65] = 86  # Touches (第二核心, >=80+)
                cur_tend[64] = 68  # Dish
                # 区分无球神射型 C2 (如克莱/雷吉米勒) 与持球创造型 C2 (如皮蓬/哈登/尤因)
                is_offball_sniper_c2 = (tp >= 84 and bc < 78)
                cur_tend[73] = 86 if is_offball_sniper_c2 else 18  # 0x4A1 Play Discipline
                if tp >= 80:
                    cur_tend[36] = min(75, max(cur_tend[36], 60))
                cur_tend[69] = 40
                cur_tend[70] = 60
                cur_tend[71] = 78
                cur_tend[72] = 88
            elif is_c3:
                cur_tend[0] = 78  # Shot
                cur_tend[65] = 74  # Touches
                cur_tend[64] = 58  # Dish
                cur_tend[73] = 18 if is_creator else (88 if tp >= 78 else 82)
                cur_tend[69] = 20
                cur_tend[70] = 40
                cur_tend[71] = 65
                cur_tend[72] = 80
            elif is_starter:
                cur_tend[0] = min(62, max(cur_tend[0], 48))
                cur_tend[65] = min(55, max(cur_tend[65], 45))
                cur_tend[73] = 18 if is_creator else (88 if tp >= 78 else 82)
                cur_tend[69] = 10
                cur_tend[70] = 25
                cur_tend[71] = 45
                cur_tend[72] = 60
            elif is_rot:
                cur_tend[0] = min(58, max(cur_tend[0], 42))
                cur_tend[65] = min(46, max(cur_tend[65], 36))
                cur_tend[73] = 18 if is_creator else (88 if tp >= 78 else 82)
            else:
                cur_tend[0] = min(48, cur_tend[0])
                cur_tend[65] = min(35, cur_tend[65])
                cur_tend[63] = 18 if is_creator else 75

            # 1.2 运球动作门槛与年轻成长豁免 (Doc 85 铁律 2)
            # 8 项运球: 0x48D..0x494 (offset 53..60), 0x495 No Move (offset 61)
            is_traditional_big = pos_code in (3, 4) and bc < 60
            if is_traditional_big and age > 24:
                for k in range(53, 61):
                    cur_tend[k] = min(cur_tend[k], 5)
                cur_tend[61] = 92  # No Move Dribble
            elif age <= 23 and bc >= 65:
                # 年轻新星成长豁免: 保留充沛运球动作
                cur_tend[61] = min(cur_tend[61], 50)

            # 1.3 挡拆顺下与外弹平滑标定 (0x49B Roll vs Pop, offset 67)
            if pos_code in (3, 4):
                if tp >= 80:  # 空间高炮台 (唐斯, 特纳)
                    cur_tend[67] = 80
                elif tp >= 70:  # 具备外弹能力
                    cur_tend[67] = 60
                elif bc >= 70 and mr >= 70:  # 双能策应 (约基奇, 浓眉)
                    cur_tend[67] = 50
                else:  # 吃饼型 (卡佩拉, 戈贝尔)
                    cur_tend[67] = 22

            # 1.4 犯规天花板硬锁 (Doc 85 铁律 5)
            # 0x4B8(96)=BLOCK_SHOT, 0x4B9(97)=FOUL, 0x4BA(98)=HARD_FOUL
            if cur_tend[97] > 50:
                cur_tend[97] = 48  # 强制压制在 50 以下
            if cur_tend[98] > 35:
                cur_tend[98] = 28  # 凶狠犯规严控上限

            # 执行倾向写入与 CAS
            if bytes(cur_tend) != orig_tend:
                if commit:
                    mem.write_bytes(p_addr + 0x458, bytes(cur_tend))
                    rb = mem.read_bytes(p_addr + 0x458, 99)
                    assert rb == bytes(cur_tend), f"[{tabbr}] {full_name} Tendencies CAS Fail!"
                team_tend_updates += 1
            db_updates.append((bytes(cur_tend), tid, full_name))

            # =========================================================================
            # PART 2: 球员训练计划与负荷管理 (DOC 86 核心规范)
            # =========================================================================
            train_spec = None
            if pid in training_map:
                t_entry = training_map[pid]
                cur_bf = mem.read_uint32(t_entry + 0x318)

                # 阶梯式负荷管理强度 (Doc 86 第 4 节):
                # 年轻 (<= 25 岁) Medium (3) 保障成长点数;
                # 老将 (>= 26 岁) Low (2) 防伤病退役大伤与体能崩溃
                target_intensity = 3 if age <= 25 else 2

                # 九大原生训练模板 (player_type)
                target_type = determine_training_template(pos_code, bc, tp, mr, idef, pdef, blk, reb, lay=lay, is_core=bool(is_c1 or is_c2))

                # 组装新 32 位位域 (flags at 0x318)
                # Bit 0..4: intensity_history_count (保持原值)
                # Bit 5..7: prog_fatigue_count (保持原值)
                # Bit 8..10: position (pos_code)
                # Bit 11..15: player_type (target_type)
                # Bit 16..18: intensity (target_intensity)
                # Bit 19: injury_recovery (0)
                # Bit 20: is_intensity_overriden (1 强制锁定)
                hist_bits = cur_bf & 0xFF
                new_bf = (
                    hist_bits
                    | (pos_code << 8)
                    | (target_type << 11)
                    | (target_intensity << 16)
                    | (0 << 19)
                    | (1 << 20)
                )

                if new_bf != cur_bf:
                    if commit:
                        mem.write_uint32(t_entry + 0x318, new_bf)
                        assert mem.read_uint32(t_entry + 0x318) == new_bf, f"[{tabbr}] {full_name} Training CAS Fail!"
                    team_train_updates += 1

                train_spec = {
                    "pid": pid,
                    "pos_code": pos_code,
                    "target_type": target_type,
                    "target_intensity": target_intensity,
                    "is_overriden": 1,
                    "bf_before": hex(cur_bf),
                    "bf_after": hex(new_bf),
                }

            player_records.append({
                "name": full_name,
                "slot": slot,
                "age": age,
                "position_code": pos_code,
                "role_tier": "C1" if is_c1 else ("C2" if is_c2 else ("C3" if is_c3 else ("Starter" if is_starter else "Bench"))),
                "shot_tendency": cur_tend[0],
                "touches": cur_tend[65],
                "roll_vs_pop": cur_tend[67] if pos_code in (3, 4) else None,
                "foul_tendency": cur_tend[97],
                "training": train_spec,
            })

        print(f"[{'COMMIT' if commit else 'PREVIEW'}] {tabbr:<4}: {team_tend_updates:02d} Tendencies Updated | {team_train_updates:02d} Training Set | C1: {c1_name}")

        team_summary = {
            "team_id": tid,
            "abbreviation": tabbr,
            "team_name": tname,
            "tendencies_updated_count": team_tend_updates,
            "training_updated_count": team_train_updates,
            "players": player_records,
        }
        receipt["teams_summary"].append(team_summary)
        receipt["total_tendencies_players_updated"] += team_tend_updates
        receipt["total_training_players_updated"] += team_train_updates

        out_team = out_dir / f"{tabbr}_tendencies_training_spec.json"
        out_team.write_text(json.dumps(team_summary, ensure_ascii=False, indent=2), encoding="utf-8")

    # 双写持久化至 SQLite 数据库 (player_source_details raw_struct 1112..1210, 动态绑定最新赛季快照)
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
        for tend_bytes, target_tid, target_name in db_updates:
            t_norm = norm_name(target_name)
            for db_tid, slot, db_pname, r_struct in rows:
                if db_tid != target_tid or not r_struct or len(r_struct) < 1211:
                    continue
                last = r_struct[0x00:0x28].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
                first = r_struct[0x28:0x50].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
                full_db = f"{first} {last}".strip() or db_pname
                if norm_name(full_db) == t_norm or norm_name(db_pname) == t_norm:
                    ba = bytearray(r_struct)
                    ba[1112:1211] = tend_bytes  # 99 字节连续覆盖
                    cursor.execute("""
                        UPDATE player_source_details
                        SET raw_struct=?
                        WHERE snapshot_id=? AND team_id=? AND roster_slot=?
                    """, (bytes(ba), latest_snap, db_tid, slot))
                    db_synced += 1
                    break
        conn.commit()
        conn.close()
        print(f"[+] SQLite 数据库 ({latest_snap}) 双写持久化同步成功: {db_synced} 名球员倾向记录更新")

    out_receipt = out_dir / "30_TEAMS_SEASON3_TENDENCIES_TRAINING_RECEIPT.json"
    out_receipt.write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=" * 95)
    print(f"ALL 30 TEAMS TENDENCIES & TRAINING COMPLETED ({'COMMIT SUCCESS' if commit else 'DRY RUN VERIFIED'})")
    print(f"[*] Total Tendencies Players Updated: {receipt['total_tendencies_players_updated']}")
    print(f"[*] Total Training Plans Configured:  {receipt['total_training_players_updated']}")
    print(f"[*] Receipt written to:               {out_receipt}")
    print("=" * 95)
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
    execute_tendencies_and_training(
        commit=commit,
        season=args.season,
        out_dir_override=args.out_dir,
        sim_focus_dir_override=args.sim_focus_dir,
    )
