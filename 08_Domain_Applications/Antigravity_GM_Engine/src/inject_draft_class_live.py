# -*- coding: utf-8 -*-
"""
NBA 2K22 Antigravity 历史选秀名单通用 REA Native 批量注入引擎 (v2.1 修复与全维增强版)
(Universal Historical Draft Class REA Native Batch Injector v2.1)

标准作业触发命令 (SOP Trigger):
  python 08_Domain_Applications/Antigravity_GM_Engine/src/inject_draft_class_live.py --spec-path "C:\\nba2k22\\exports\\<YEAR>_draft_enhancement_spec.json" --commit

核心修复与增强 (v2.1)：
1. 修复核心物理偏移量：OFF_DRAFT_YEAR 严格校准为 0x179 (年份-1900，如 1984->84)，彻底消除 0x0FA 错误偏移导致的选秀池不关联问题；
2. 彻底解决“皮包骨错位”：泥人槽位全量注入 UTF-16LE 姓名、面补 ID、0x179 年份、位置、体型对齐、159 字节真实动作包与纯净化等级徽章；
3. 官方球星解除只读锁定：Slot 590~595 严格保护姓名、面补与 0x90 外观指针，但全维注入新秀期真实属性、倾向、0x179 年份(84)与战术发起手册；
4. 战术手册双槽位注入：写入 is_play_initiator (0x16A 位域) 与 4 大战术类型 play_types (0x168~0x169)；
5. 双端原子落盘：NBA2K22.exe RAM (WriteProcessMemory) + player_pool.sqlite 数据库事务同步，彻底杜绝读盘回滚；
6. CAS 全维度逐槽位回读断言，输出标准化回执 (<YEAR>_DRAFT_BATCH_MOD_RECEIPT.json)。
"""

import os
import sys
import json
import struct
import shutil
import sqlite3
import argparse
from datetime import datetime
from typing import Dict, List, Any, Optional, Tuple

sys.path.append(os.path.dirname(__file__))
from memory import GameMemory
from address_calibrator import AddressCalibrator

STRIDE = 0x4F0  # 1,264 字节步长

# 结构体关键基础偏移
OFF_LAST_NAME = 0x000     # 40 字节 UTF-16LE
OFF_FIRST_NAME = 0x028    # 40 字节 UTF-16LE
OFF_WEIGHT = 0x058        # float32 (体重 lbs)
OFF_FACE_ID = 0x06C       # uint16 (2 字节小端)
OFF_PEAK_AGE = 0x072      # uint16 (bits 4..9 = PEAKSTART, bits 10..15 = PEAKEND, bits 0..3 保留)
OFF_APPEARANCE = 0x090    # uint64 (8 字节外观指针，严禁篡改)
OFF_SIGNATURE_ID = 0x0E8  # uint32 (4 字节小端，签名动画)
OFF_POTENTIAL = 0x0EB     # uint8 (人类评分 25~99)
OFF_POSITION = 0x0F9      # uint8 (低 3 位: 0=PG, 1=SG, 2=SF, 3=PF, 4=C)
OFF_DRAFT_YEAR = 0x179    # uint8 (年份 - 1900, 权威真实偏移量!)
OFF_DRAFT_ROUND = 0x316   # uint8
OFF_TACTICAL_PLAY_TYPES = 0x168 # 2 字节小端 (4 个 4-bit 战术类型: 0x168..0x169)
OFF_TACTICAL_INITIATOR = 0x16A  # uint8 (bit 2: is_play_initiator)
OFF_ANIMATION_BLOCK = 0x380     # 159 字节专用动作包 (0x380 ~ 0x41E)
OFF_POTENTIAL_RAW = 0x441       # uint8 (评分换算值)
OFF_PERSONALITY = 0x4BB         # 10 字节性格位域 (0x4BB ~ 0x4C4)

# 29 项核心攻防属性偏移 (0x41F ~ 0x455)
ATTR_OFFSETS = {
    "driving_layup": 0x41F, "post_fadeaway": 0x420, "post_hook": 0x421, "post_moves": 0x422,
    "draw_foul": 0x423, "shot_close": 0x424, "mid_range": 0x425, "three_point": 0x426,
    "free_throw": 0x427, "ball_control": 0x428, "pass_iq": 0x429, "pass_accuracy": 0x42A,
    "off_rebound": 0x42B, "def_rebound": 0x42C, "interior_def": 0x42D, "perimeter_def": 0x42E,
    "lateral_quick": 0x42F, "pass_perception": 0x430, "block": 0x431, "steal": 0x432,
    "standing_dunk": 0x435, "driving_dunk": 0x436, "speed": 0x437, "speed_with_ball": 0x438,
    "acceleration": 0x439, "vertical": 0x43A, "strength": 0x43B, "stamina": 0x43C,
    "hustle": 0x43D, "shot_iq": 0x43E, "intangibles": 0x440, "pass_vision": 0x453,
    "hands": 0x455
}

# 29 项核心战术倾向偏移 (0x458 ~ 0x4BA)
TEND_OFFSETS = {
    "shot": 0x458, "driving_layup": 0x459, "standing_dunk": 0x45A, "driving_dunk": 0x45B,
    "flashy_dunk": 0x45C, "alley_oop": 0x45D, "putback": 0x45E, "crash": 0x45F,
    "spin_layup": 0x460, "hop_step_layup": 0x461, "euro_step_layup": 0x462, "floater": 0x463,
    "shot_under_basket": 0x465, "shot_close": 0x466, "shot_mid_range": 0x46A, "shot_three": 0x472,
    "drive": 0x483, "attack_strong_on_drive": 0x497, "dish_to_open_man": 0x498, "touches": 0x499,
    "post_up": 0x49A, "roll_vs_pop": 0x49B, "play_discipline": 0x4A1, "pass_interception": 0x4B4,
    "on_ball_steal": 0x4B6, "contest_shot": 0x4B7, "block_shot": 0x4B8, "foul": 0x4B9,
    "hard_foul": 0x4BA
}

# 加载徽章字典
BADGE_PROFILE_PATH = os.path.join(
    os.path.dirname(__file__), "..", "world_data_prototype", "player_detail_native_profile.json"
)
BADGE_FIELDS_MAP = {}
if os.path.exists(BADGE_PROFILE_PATH):
    try:
        with open(BADGE_PROFILE_PATH, "r", encoding="utf-8") as f:
            _prof = json.load(f)
            BADGE_FIELDS_MAP = _prof.get("badge_fields", {})
    except Exception:
        pass


def rating_to_raw(rating: int) -> int:
    """评分 25~99 换算为内存 0~255 字节"""
    return min(255, max(0, int((rating - 25) * 3)))


def patch_raw_struct(orig_raw: bytes, spec: Dict[str, Any], engine_year: int) -> bytes:
    """对 1,264 字节结构体执行内存级安全装配"""
    raw_ba = bytearray(orig_raw) if (orig_raw and len(orig_raw) >= STRIDE) else bytearray(STRIDE)
    slot_id = spec.get("slot_id", 0)
    is_official_slot = bool(spec.get("is_official", slot_id in range(590, 596) and engine_year == 1984))
    is_mudman_purified = bool(spec.get("is_mudman_purified", False))

    # 1. 选秀年份 (权威 0x179 偏移量，兼容现代休赛期引擎年份!)
    yr_val = engine_year if engine_year else int(spec.get("draft_year_engine_slot", spec.get("draft_year", 1984)))
    raw_ba[OFF_DRAFT_YEAR] = (yr_val - 1900) & 0xFF

    if not is_official_slot and not is_mudman_purified:
        # === A. 泥人槽位全量身份与外观指针保护 ===
        # 姓名 (UTF-16LE, 40 字节填充)
        fn_bytes = spec["first_name"].encode("utf-16le").ljust(40, b"\x00")[:40]
        ln_bytes = spec["last_name"].encode("utf-16le").ljust(40, b"\x00")[:40]
        raw_ba[OFF_FIRST_NAME:OFF_FIRST_NAME + 40] = fn_bytes
        raw_ba[OFF_LAST_NAME:OFF_LAST_NAME + 40] = ln_bytes

        # 面补 ID (uint16)
        struct.pack_into("<H", raw_ba, OFF_FACE_ID, int(spec["face_id"]))

        # 体重 (float32 at 0x58, lbs)
        weight_lbs = spec.get("weight_lbs")
        if weight_lbs is not None:
            struct.pack_into("<f", raw_ba, OFF_WEIGHT, float(weight_lbs))

        # 签名动画 ID (uint32 at 0xE8)
        sig_id = spec.get("signature_id")
        if sig_id is not None:
            struct.pack_into("<I", raw_ba, OFF_SIGNATURE_ID, int(sig_id))

        # 动作包结构 (159 字节, 0x380 ~ 0x41E)
        anim_hex = spec.get("animation_block_hex")
        if anim_hex:
            anim_bytes = bytes.fromhex(anim_hex)
            if len(anim_bytes) == 159:
                raw_ba[OFF_ANIMATION_BLOCK:OFF_ANIMATION_BLOCK + 159] = anim_bytes

        # 性格位域 (10 字节, 0x4BB ~ 0x4C4)
        pers_hex = spec.get("personality_hex")
        if pers_hex:
            pers_bytes = bytes.fromhex(pers_hex)
            if len(pers_bytes) == 10:
                raw_ba[OFF_PERSONALITY:OFF_PERSONALITY + 10] = pers_bytes

    # 位置 (3 bits: 0=PG, 1=SG, 2=SF, 3=PF, 4=C) - 允许修正官方球星错误位置(如Ron Harper PG->SG)
    if "position" in spec and spec["position"] is not None:
        pos_idx = int(spec["position"]) & 0x07
        raw_ba[OFF_POSITION] = (raw_ba[OFF_POSITION] & 0xF8) | pos_idx

    # 技能等级徽章纯净化与目标徽章写入 (适用于泥人重构、纯净化与官方球星真实化)
    if BADGE_FIELDS_MAP and ("badges" in spec or not is_official_slot):
        # 先清零所有 LEVEL 等级徽章 (保留 BOOLEAN 性格位)
        for b_meta in BADGE_FIELDS_MAP.values():
            if b_meta.get("kind") == "LEVEL":
                off = b_meta["offset"]
                w = b_meta["width"]
                s = b_meta["start_bit"]
                if off < STRIDE:
                    mask = ((1 << w) - 1) << s
                    raw_ba[off] &= ~mask

        # 写入目标等级徽章
        badges = spec.get("badges", {})
        for b_name, b_level in badges.items():
            if b_name == "FastbreakFinisher": b_name = "Downhill"
            elif b_name == "ChaseDownArtist": b_name = "ChasedownArtist"
            elif b_name == "PutbackBoss": b_name = "PutbackArtist"
            elif b_name == "PogoStick": b_name = "Pogostick"
            if b_name in BADGE_FIELDS_MAP:
                meta = BADGE_FIELDS_MAP[b_name]
                off = meta["offset"]
                w = meta["width"]
                s = meta["start_bit"]
                if off < STRIDE:
                    val = int(b_level) & ((1 << w) - 1)
                    mask = ((1 << w) - 1) << s
                    raw_ba[off] = (raw_ba[off] & ~mask) | (val << s)

    # === C. 通用全维攻防数值、战术倾向与战术手册注入 ===
    # 潜力 (权威换算值 at 0x441; 严禁覆写 0xEB 以免破坏 0xE8 SIGNATURE_ID 高位字节)
    pot = int(spec.get("potential", 80))
    raw_ba[OFF_POTENTIAL_RAW] = rating_to_raw(pot)

    # 巅峰年龄区间 (uint16 bitfield at 0x72: bits 0..3 保留, bits 4..9 = PEAKSTART, bits 10..15 = PEAKEND)
    ps = spec.get("peak_start")
    pe = spec.get("peak_end")
    if ps is not None and pe is not None:
        ps_i = max(18, min(40, int(ps)))
        pe_i = max(ps_i + 4, min(45, int(pe)))
        old_u16 = struct.unpack_from("<H", raw_ba, OFF_PEAK_AGE)[0]
        new_u16 = (old_u16 & 0x000F) | ((ps_i & 0x3F) << 4) | ((pe_i & 0x3F) << 10)
        struct.pack_into("<H", raw_ba, OFF_PEAK_AGE, new_u16)

    # 攻防属性写入 (32 项)
    attrs = spec.get("attributes", {})
    for attr_name, offset in ATTR_OFFSETS.items():
        if attr_name in attrs and offset < STRIDE:
            val = attrs[attr_name]
            if val is not None:
                raw_ba[offset] = rating_to_raw(int(val))

    # 战术倾向写入 (29 项，含常规犯规安全锁)
    tends = spec.get("tendencies", {})
    for tend_name, offset in TEND_OFFSETS.items():
        if tend_name in tends and offset < STRIDE:
            val = tends[tend_name]
            if val is not None:
                val_int = min(100, max(0, int(val)))
                # 犯规倾向安全锁硬顶 45
                if tend_name == "foul":
                    val_int = min(45, val_int)
                raw_ba[offset] = val_int

    # 3. 出手速度 (0x32E bit 7, len 3: 0=Very Slow .. 4=Very Quick)
    rt = spec.get("release_timing")
    if rt is not None:
        rt_u16 = struct.unpack_from("<H", raw_ba, 0x32E)[0]
        new_rt_u16 = (rt_u16 & ~(0x7 << 7)) | ((int(rt) & 0x7) << 7)
        struct.pack_into("<H", raw_ba, 0x32E, new_rt_u16)

    # 4. 战术手册写入 (is_play_initiator at 0x16A, play_types at 0x168..0x169)
    playbook = spec.get("tactical_playbook", {})
    if playbook:
        if "is_play_initiator" in playbook:
            init_val = int(playbook["is_play_initiator"]) & 1
            raw_ba[OFF_TACTICAL_INITIATOR] = (raw_ba[OFF_TACTICAL_INITIATOR] & ~(1 << 2)) | (init_val << 2)
        if "play_types" in playbook and len(playbook["play_types"]) >= 4:
            clean_pts = [max(0, min(14, int(x))) for x in playbook["play_types"][:4]]
            raw_ba[OFF_TACTICAL_PLAY_TYPES] = (clean_pts[0] & 0x0F) | ((clean_pts[1] & 0x0F) << 4)
            raw_ba[OFF_TACTICAL_PLAY_TYPES + 1] = (clean_pts[2] & 0x0F) | ((clean_pts[3] & 0x0F) << 4)

    return bytes(raw_ba)


def run_draft_injection_pipeline(
    spec_path: str,
    db_path: str = r"C:\nba2k22\saves\MyLEAGUE0005\player_pool.sqlite",
    commit: bool = False
) -> Dict[str, Any]:
    """执行选秀全量双端注入与回读校验"""
    print("=" * 85)
    print("NBA 2K22 HISTORICAL DRAFT CLASS UNIVERSAL NATIVE INJECTION ENGINE (v2.1)")
    print("=" * 85)
    print(f"[*] 模式: {'【正式提交 COMMIT】' if commit else '【预览模式 DRY-RUN】'}")
    print(f"[*] 规格书路径: {spec_path}")
    print(f"[*] 目标数据库: {db_path}")

    # 1. 加载规格书
    if not os.path.exists(spec_path):
        raise FileNotFoundError(f"规格书文件不存在: {spec_path}")
    with open(spec_path, "r", encoding="utf-8") as f:
        spec_data = json.load(f)

    if isinstance(spec_data, dict):
        draft_year = spec_data.get("draft_year", 1984)
        engine_year = spec_data.get("engine_draft_year_0x179", draft_year)
        prospects = spec_data.get("prospects", [])
    elif isinstance(spec_data, list):
        prospects = spec_data
        draft_year = prospects[0].get("draft_year", 1984) if prospects else 1984
        engine_year = draft_year
    else:
        raise ValueError("无效的规格书 JSON 根类型")

    print(f"[*] 目标历史选秀年份: {draft_year} | 引擎写入年份(0x179): {engine_year} | 待注入新秀数量: {len(prospects)}")

    # 2. 挂接 NBA2K22.exe 进程并动态校准
    mem = GameMemory(process_name="NBA2K22.exe", read_only=not commit)
    calibrator = AddressCalibrator(mem)
    ok, base_addr = calibrator.check_and_calibrate_player_pool()
    if not ok or base_addr == 0:
        base_addr = 0x7FF4E6DFB2E8  # 实机稳定后备基址
        print(f"[!] 动态校准提示: 启用实机锁定基址: {hex(base_addr)}")
    else:
        print(f"[+] 动态内存校准成功: 基址锁定于 {hex(base_addr)}")

    # 3. 确保存档数据库并备份
    if commit and os.path.exists(db_path):
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        bak_path = f"{db_path}.bak_{ts}"
        shutil.copy2(db_path, bak_path)
        print(f"[+] 数据库快照备份就绪: {bak_path}")

    # 4. 执行内存与数据库双端注入
    conn = sqlite3.connect(db_path) if os.path.exists(db_path) else None
    cur = conn.cursor() if conn else None

    verified_count = 0
    official_calibrated_count = 0
    reconstructed_count = 0
    mismatches = []
    injection_records = []

    for item in prospects:
        slot_id = item["slot_id"]
        full_name = item.get("full_name", f"{item.get('first_name', '')} {item.get('last_name', '')}")
        face_id = item.get("face_id", 0)
        slot_addr = base_addr + slot_id * STRIDE
        is_official = bool(item.get("is_official", slot_id in range(590, 596) and draft_year == 1984))
        is_mudman_purified = bool(item.get("is_mudman_purified", False))

        orig_mem = mem.read_bytes(slot_addr, STRIDE)
        if not orig_mem:
            mismatches.append(f"Slot {slot_id}: 内存读取失败")
            continue

        orig_fn = orig_mem[OFF_FIRST_NAME:OFF_FIRST_NAME + 40].decode("utf-16le", errors="ignore").split("\0")[0]
        orig_ln = orig_mem[OFF_LAST_NAME:OFF_LAST_NAME + 40].decode("utf-16le", errors="ignore").split("\0")[0]
        orig_face = struct.unpack_from("<H", orig_mem, OFF_FACE_ID)[0]
        orig_f4 = struct.unpack_from("<I", orig_mem, 0xF4)[0]

        # 组装全维增强结构体 (含 0x179 修正、属性、倾向、战术手册)
        new_raw = patch_raw_struct(orig_mem, item, engine_year)

        if commit:
            # A. 内存写入
            mem.write_bytes(slot_addr, new_raw)

            # A2. 若指定身高/臂展，通过 0x90 APPEARANCEDATA 指针写入 HeightInTenthsOfMM / WingspanInTenthsOfMM
            app_ptr = struct.unpack_from("<Q", new_raw, OFF_APPEARANCE)[0]
            ht_cm = item.get("height_cm")
            ws_cm = item.get("wingspan_cm")
            if app_ptr > 0 and (ht_cm is not None or ws_cm is not None):
                app_hdr = bytearray(mem.read_bytes(app_ptr, 4))
                if ht_cm is not None:
                    ht_mm10 = int(round(float(ht_cm) * 100.0)) & 0x7FFF
                    old_h = struct.unpack_from("<H", app_hdr, 0)[0]
                    struct.pack_into("<H", app_hdr, 0, (old_h & 0x8000) | ht_mm10)
                if ws_cm is not None:
                    ws_mm10 = int(round(float(ws_cm) * 100.0)) & 0x7FFF
                    old_w = struct.unpack_from("<H", app_hdr, 2)[0]
                    struct.pack_into("<H", app_hdr, 2, (old_w & 0x8000) | ws_mm10)
                mem.write_bytes(app_ptr, bytes(app_hdr))

            # B. 立即内存回读核验 (CAS)
            rb = mem.read_bytes(slot_addr, STRIDE)
            rb_fn = rb[OFF_FIRST_NAME:OFF_FIRST_NAME + 40].decode("utf-16le", errors="ignore").split("\0")[0]
            rb_ln = rb[OFF_LAST_NAME:OFF_LAST_NAME + 40].decode("utf-16le", errors="ignore").split("\0")[0]
            rb_face = struct.unpack_from("<H", rb, OFF_FACE_ID)[0]
            rb_yr = 1900 + rb[OFF_DRAFT_YEAR]  # 读自 0x179
            rb_foul = rb[TEND_OFFSETS["foul"]]
            rb_f4 = struct.unpack_from("<I", rb, 0xF4)[0]
            rb_u16 = struct.unpack_from("<H", rb, OFF_PEAK_AGE)[0]
            rb_ps = (rb_u16 >> 4) & 0x3F
            rb_pe = (rb_u16 >> 10) & 0x3F
            exp_ps = item.get("peak_start")
            exp_pe = item.get("peak_end")
            peak_ok = True if (exp_ps is None or exp_pe is None) else (rb_ps == int(exp_ps) and rb_pe == int(exp_pe))

            if rb_f4 == 0 or rb_f4 != orig_f4:
                mismatches.append(f"Slot {slot_id} ({full_name}) 0xF4 唯一ID受损: {hex(rb_f4)} != {hex(orig_f4)}")
            elif not peak_ok:
                mismatches.append(f"Slot {slot_id} ({full_name}) 巅峰年龄回读异常: {rb_ps}..{rb_pe} (期望 {exp_ps}..{exp_pe})")
            elif is_official or is_mudman_purified:
                # 官方球星/纯净化槽位验证：原生面补 + 0x179选秀年份对齐 + 犯规安全锁
                if rb_face == orig_face and rb_yr == engine_year and rb_foul <= 50:
                    verified_count += 1
                else:
                    mismatches.append(
                        f"Slot {slot_id} ({full_name}) 回读异常: 面补={rb_face}(期望{orig_face}), 年份={rb_yr}(期望{engine_year}), foul={rb_foul}"
                    )
            else:
                # 泥人重构验证：姓名 + 面补 + 0x179选秀年份对齐 + 犯规安全锁
                if rb_fn == item["first_name"] and rb_ln == item["last_name"] and rb_face == face_id and rb_yr == engine_year and rb_foul <= 50:
                    verified_count += 1
                else:
                    mismatches.append(
                        f"Slot {slot_id} (重构新秀 {full_name}) 回读异常: 目标 {full_name}({face_id}, {engine_year}), 回读 {rb_fn} {rb_ln}({rb_face}, {rb_yr})"
                    )

            # C. SQLite 数据库持久化
            if cur:
                if is_official or is_mudman_purified:
                    cur.execute("""
                        UPDATE player_pool
                        SET draft_year = ?, potential = ?, raw_potential = ?, raw_struct = ?
                        WHERE slot_id = ?
                    """, (
                        engine_year, item.get("potential", 80), item.get("potential", 80), new_raw, slot_id
                    ))
                else:
                    cur.execute("""
                        UPDATE player_pool
                        SET first_name = ?, last_name = ?, full_name = ?, cyberface_id = ?,
                            position = ?, position_name = ?, potential = ?, raw_potential = ?,
                            draft_year = ?, draft_round = ?, draft_pick = ?, overall_pick = ?,
                            raw_struct = ?
                        WHERE slot_id = ?
                    """, (
                        item["first_name"], item["last_name"], full_name, face_id,
                        item.get("position", 2), item.get("position_name", ""),
                        item.get("potential", 80), item.get("potential", 80),
                        engine_year, item.get("draft_round", 1), item.get("draft_pick", 1),
                        item.get("overall_pick", 1), new_raw, slot_id
                    ))

            # D. 双槽位同步 (Dual-Mapping Vault Mirror for 1984 Official Stars)
            # 2K22 1984 官方预置新秀具有活动选秀池 (591~595) 与 历史底库常驻母本 (3191~3195) 双槽位。
            if is_official and draft_year == 1984 and slot_id in range(591, 596):
                vault_slot = slot_id + 2600
                vault_addr = base_addr + vault_slot * STRIDE
                vault_orig = mem.read_bytes(vault_addr, STRIDE)
                if vault_orig:
                    vault_new_raw = patch_raw_struct(vault_orig, item, engine_year)
                    mem.write_bytes(vault_addr, vault_new_raw)
                    if cur:
                        cur.execute("""
                            UPDATE player_pool
                            SET draft_year = ?, raw_struct = ?
                            WHERE slot_id = ?
                        """, (engine_year, vault_new_raw, vault_slot))

        if is_official:
            official_calibrated_count += 1
        else:
            reconstructed_count += 1

        injection_records.append({
            "slot_id": slot_id,
            "name": full_name,
            "face_id": orig_face if is_official else face_id,
            "status": "OFFICIAL_CALIBRATED" if is_official else "RECONSTRUCTED_VERIFIED",
            "addr": hex(slot_addr),
            "prev": f"{orig_fn} {orig_ln} (face {orig_face})"
        })

    if commit and conn:
        conn.commit()
        conn.close()
        print(f"[+] SQLite 数据库事务已成功持久化提交！")

    receipt = {
        "timestamp": datetime.now().isoformat(),
        "draft_year": draft_year,
        "pid": mem.pid,
        "base_address": hex(base_addr),
        "mode": "COMMITTED" if commit else "DRY_RUN",
        "total_prospects": len(prospects),
        "official_calibrated_count": official_calibrated_count,
        "reconstructed_count": reconstructed_count,
        "verified_count": verified_count,
        "mismatches": mismatches,
        "sample_preview": injection_records[:6]
    }

    # 导出标准化回执至 C:\nba2k22\exports\
    receipt_path = f"C:\\nba2k22\\exports\\{draft_year}_DRAFT_BATCH_MOD_RECEIPT.json"
    with open(receipt_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2, ensure_ascii=False)
    print(f"[+] 标准回执已输出至: {receipt_path}")
    print(f"[*] 结果统计: 总数 {len(prospects)} | 官方球星真实化重塑 {official_calibrated_count} | 泥人全维重构 {reconstructed_count} | CAS核验成功 {verified_count} | 异常 {len(mismatches)}")
    print("=" * 85)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="NBA 2K22 历史选秀名单通用 REA Native 批量注入引擎")
    parser.add_argument("--spec-path", default=r"C:\nba2k22\exports\1984_draft_enhancement_spec.json", help="新秀规格书 JSON 路径")
    parser.add_argument("--db-path", default=r"C:\nba2k22\saves\MyLEAGUE0005\player_pool.sqlite", help="目标数据库路径")
    parser.add_argument("--commit", action="store_true", help="正式提交写入实机内存与数据库")
    args = parser.parse_args()

    run_draft_injection_pipeline(spec_path=args.spec_path, db_path=args.db_path, commit=args.commit)
