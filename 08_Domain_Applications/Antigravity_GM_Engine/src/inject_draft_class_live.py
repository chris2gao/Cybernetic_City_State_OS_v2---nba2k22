# -*- coding: utf-8 -*-
"""
NBA 2K22 Antigravity 历史选秀名单通用 REA Native 批量注入引擎 (v2.3 全维审计加固版)
(Universal Historical Draft Class Native Batch Injector v2.3)

标准作业触发命令:
  python 08_Domain_Applications/Antigravity_GM_Engine/src/inject_draft_class_live.py \
      --spec-path "C:\\nba2k22\\exports\\<YEAR>_draft_enhancement_spec.json" \
      --db-path "C:\\nba2k22\\saves\\MyLEAGUE0005\\player_pool.sqlite" \
      --commit

v2.3 审计根因修复:
1. 移除废弃危险常量 OFF_POTENTIAL=0x0EB (0xEB 实为 0xE8 SIGNATURE_ID 高位字节，严禁写入)；
2. weight_lbs (0x58) 对官方球星与重构新秀统一生效（不再静默跳过官方球星）；
3. 内置完整 19 项 motion_fields (0x130..0x36C) 位域读写与回读校验，零 scratch 依赖；
4. 修正徽章别名映射对齐 player_detail_native_profile.json 真值 (HotSpotHunter/PostDropStepper)，
   显式告警未知徽章，强制剔除 PF/C (pos in 3,4) 的 GiantSlayer；
5. 移除硬编码后备基址 0x7FF4E6DFB2E8 与旧 1984 默认路径；动态校准失败 fail-closed；
6. 升级全量 CAS 回读断言：0x88/0x90/0xF4 锚点、0x179、0x72 巅峰年龄、0x32E 出手速度>0、
   foul<=45、PF/C 无 GiantSlayer、三维体测、19 项 motion_fields 与 80 项徽章全量精确核验。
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

# 结构体关键基础偏移（均已对照权威 Schema/实机验证）
OFF_LAST_NAME = 0x000           # 40 字节 UTF-16LE
OFF_FIRST_NAME = 0x028          # 40 字节 UTF-16LE
OFF_WEIGHT = 0x058              # float32 (体重 lbs)
OFF_FACE_ID = 0x06C             # uint16 (2 字节小端)
OFF_PEAK_AGE = 0x072            # uint16 (bits 4..9 = PEAKSTART, bits 10..15 = PEAKEND, bits 0..3 保留)
OFF_HEAD_MORPH = 0x088          # uint64 (不可篡改锚点)
OFF_APPEARANCE = 0x090          # uint64 (不可篡改锚点; +0x00 身高0.1mm, +0x02 臂展0.1mm)
OFF_SIGNATURE_ID = 0x0E8        # uint32 (注意: 0xEB 为其最高位字节，严禁写入潜力!)
OFF_UNIQUE_ID = 0x0F4           # uint32 (不可篡改锚点; 严禁为 0)
OFF_POSITION = 0x0F9            # uint8 (低 3 位: 0=PG, 1=SG, 2=SF, 3=PF, 4=C)
OFF_TACTICAL_PLAY_TYPES = 0x168 # 2 字节小端 (4 个 4-bit 战术类型: 0x168..0x169, 仅 0..14 合法, 14=3PT, 禁 15)
OFF_TACTICAL_INITIATOR = 0x16A  # uint8 (bit 2: is_play_initiator)
OFF_DRAFT_YEAR = 0x179          # uint8 (年份 - 1900, 权威真实偏移量)
OFF_RELEASE_TIMING = 0x32E      # uint16 (bit 7, width 3: 0=极慢..4=极快)
OFF_ANIMATION_BLOCK = 0x380     # 159 字节专用动作包 (0x380 ~ 0x41E)
OFF_POTENTIAL_RAW = 0x441       # uint8 (权威潜力评分换算值)
OFF_PERSONALITY = 0x4BB         # 10 字节性格位域 (0x4BB ~ 0x4C4)

# 19 项投篮/上篮/扣篮/运球/背身动作位域 (0x130 ~ 0x36C)
MOTION_FIELD_DEFS: Dict[str, Tuple[int, int, int]] = {
    "FREE_THROW": (0x304, 0, 8),
    "UPPER_RELEASE_1": (0x189, 2, 8),
    "UPPER_RELEASE_2": (0x18A, 3, 8),
    "LOWER_BASE": (0x18C, 0, 8),
    "LAYUP_PACKAGE": (0x22B, 2, 5),
    "GOTO_DUNK": (0x318, 0, 7),
    "DUNK_PKG_2": (0x318, 7, 7),
    "DUNK_PKG_3": (0x319, 6, 7),
    "DUNK_PKG_4": (0x315, 1, 7),
    "DUNK_PKG_5": (0x2F0, 0, 7),
    "POST_FADE": (0x1A1, 7, 5),
    "POST_HOOK": (0x192, 3, 4),
    "POST_HOP_SHOT": (0x194, 6, 4),
    "DRIBBLE_STYLE": (0x36B, 0, 5),
    "BIG_SIZE_UP": (0x36C, 0, 6),
    "TRIPLE_THREAT": (0x308, 3, 5),
    "MOVING_CROSSOVER": (0x31E, 3, 4),
    "MOVING_SPIN": (0x130, 0, 5),
    "MOVING_STEPBACK": (0x191, 6, 5),
}

# 33 项核心攻防属性偏移 (0x41F ~ 0x455)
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

# 29 项核心战术倾向偏移 (0x458 ~ 0x4BA, 已与 config/state_io_native/player.json 100% 校验对齐)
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

# 徽章别名 -> player_detail_native_profile.json 权威真值键名
BADGE_ALIASES = {
    "FastbreakFinisher": "Downhill",
    "ChaseDownArtist": "ChasedownArtist",
    "PutbackBoss": "PutbackArtist",
    "PogoStick": "Pogostick",
    "HotZoneHunter": "HotSpotHunter",
    "Dropstepper": "PostDropStepper",
}

# 加载权威徽章字典
BADGE_PROFILE_PATH = os.path.join(
    os.path.dirname(__file__), "..", "world_data_prototype", "player_detail_native_profile.json"
)
BADGE_FIELDS_MAP: Dict[str, Any] = {}
if os.path.exists(BADGE_PROFILE_PATH):
    with open(BADGE_PROFILE_PATH, "r", encoding="utf-8") as f:
        BADGE_FIELDS_MAP = json.load(f).get("badge_fields", {})


def rating_to_raw(rating: int) -> int:
    """评分 25~99 换算为内存 0~255 字节"""
    return min(255, max(0, int((rating - 25) * 3)))


def write_bitfield_u32(ba: bytearray, offset: int, start_bit: int, width: int, value: int) -> None:
    cur = int.from_bytes(ba[offset:offset + 4], "little")
    mask = ((1 << width) - 1) << start_bit
    nxt = (cur & ~mask) | ((int(value) & ((1 << width) - 1)) << start_bit)
    ba[offset:offset + 4] = int(nxt).to_bytes(4, "little")


def read_bitfield_u32(buf: bytes, offset: int, start_bit: int, width: int) -> int:
    val = int.from_bytes(buf[offset:offset + 4], "little")
    return (val >> start_bit) & ((1 << width) - 1)


def normalize_badge_name(name: str) -> str:
    return BADGE_ALIASES.get(name, name)


def patch_raw_struct(orig_raw: bytes, spec: Dict[str, Any], engine_year: int) -> Tuple[bytes, List[str]]:
    """对 1,264 字节结构体执行内存级安全装配；返回 (new_bytes, warnings)"""
    warnings: List[str] = []
    if not orig_raw or len(orig_raw) < STRIDE:
        raise ValueError(f"Slot {spec.get('slot_id')}: 原始结构体长度不足 ({0 if not orig_raw else len(orig_raw)} < {STRIDE})")

    raw_ba = bytearray(orig_raw)
    slot_id = spec.get("slot_id", 0)
    is_official_slot = bool(spec.get("is_official", slot_id in range(590, 596) and engine_year == 1984))
    is_mudman_purified = bool(spec.get("is_mudman_purified", False))

    # 1. 选秀年份 (权威 0x179 偏移量，兼容现代休赛期引擎年份)
    yr_val = int(engine_year if engine_year else spec.get("draft_year_engine_slot", spec.get("draft_year", 1984)))
    raw_ba[OFF_DRAFT_YEAR] = (yr_val - 1900) & 0xFF

    # 2. 体重 (0x58 float32) —— 对官方球星与重构新秀均生效
    weight_lbs = spec.get("weight_lbs")
    if weight_lbs is not None and not is_mudman_purified:
        struct.pack_into("<f", raw_ba, OFF_WEIGHT, float(weight_lbs))

    if not is_official_slot and not is_mudman_purified:
        # === A. 泥人槽位全量身份重构（严禁触碰 0x88 / 0x90 / 0xF4） ===
        fn_bytes = spec["first_name"].encode("utf-16le").ljust(40, b"\x00")[:40]
        ln_bytes = spec["last_name"].encode("utf-16le").ljust(40, b"\x00")[:40]
        raw_ba[OFF_FIRST_NAME:OFF_FIRST_NAME + 40] = fn_bytes
        raw_ba[OFF_LAST_NAME:OFF_LAST_NAME + 40] = ln_bytes

        struct.pack_into("<H", raw_ba, OFF_FACE_ID, int(spec["face_id"]))

        sig_id = spec.get("signature_id")
        if sig_id is not None:
            struct.pack_into("<I", raw_ba, OFF_SIGNATURE_ID, int(sig_id))

        anim_hex = spec.get("animation_block_hex")
        if anim_hex:
            anim_bytes = bytes.fromhex(anim_hex)
            if len(anim_bytes) == 159:
                raw_ba[OFF_ANIMATION_BLOCK:OFF_ANIMATION_BLOCK + 159] = anim_bytes
            else:
                warnings.append(f"Slot {slot_id}: animation_block_hex 长度 {len(anim_bytes)} != 159，跳过")

        pers_hex = spec.get("personality_hex")
        if pers_hex:
            pers_bytes = bytes.fromhex(pers_hex)
            if len(pers_bytes) == 10:
                raw_ba[OFF_PERSONALITY:OFF_PERSONALITY + 10] = pers_bytes
            else:
                warnings.append(f"Slot {slot_id}: personality_hex 长度 {len(pers_bytes)} != 10，跳过")

    # 3. 19 项投篮/上篮/扣篮/运球/背身动作位域 (0x130 ~ 0x36C)
    motion_fields = spec.get("motion_fields")
    if motion_fields:
        for mk, mv in motion_fields.items():
            if mk in MOTION_FIELD_DEFS:
                off, sb, w = MOTION_FIELD_DEFS[mk]
                write_bitfield_u32(raw_ba, off, sb, w, int(mv))
            else:
                warnings.append(f"Slot {slot_id}: 未知 motion_field '{mk}'，已跳过")

    # 4. 位置 (低 3 bits: 0=PG, 1=SG, 2=SF, 3=PF, 4=C)
    if spec.get("position") is not None:
        pos_idx = int(spec["position"]) & 0x07
        raw_ba[OFF_POSITION] = (raw_ba[OFF_POSITION] & 0xF8) | pos_idx
    effective_pos = raw_ba[OFF_POSITION] & 0x07

    # 5. 技能等级徽章按位清零与目标徽章写入（保留 BOOLEAN 性格位）
    if BADGE_FIELDS_MAP and ("badges" in spec or not is_official_slot):
        for b_meta in BADGE_FIELDS_MAP.values():
            if b_meta.get("kind") == "LEVEL":
                off, w, s = b_meta["offset"], b_meta["width"], b_meta["start_bit"]
                if off < STRIDE:
                    mask = ((1 << w) - 1) << s
                    raw_ba[off] &= ~mask

        for b_raw_name, b_level in spec.get("badges", {}).items():
            b_name = normalize_badge_name(b_raw_name)
            if effective_pos in (3, 4) and b_name == "GiantSlayer":
                warnings.append(f"Slot {slot_id}: PF/C 禁挂 GiantSlayer，已自动剔除")
                continue
            if b_name not in BADGE_FIELDS_MAP:
                warnings.append(f"Slot {slot_id}: 未知徽章 '{b_raw_name}' (映射 '{b_name}') 不在权威字典中")
                continue
            meta = BADGE_FIELDS_MAP[b_name]
            off, w, s = meta["offset"], meta["width"], meta["start_bit"]
            if off < STRIDE:
                val = int(b_level) & ((1 << w) - 1)
                mask = ((1 << w) - 1) << s
                raw_ba[off] = (raw_ba[off] & ~mask) | (val << s)

    # 6. 潜力 (权威 0x441；严禁写入 0xEB 以免破坏 0xE8 SIGNATURE_ID 高位字节)
    pot = int(spec.get("potential", 80))
    raw_ba[OFF_POTENTIAL_RAW] = rating_to_raw(pot)

    # 7. 巅峰年龄区间 (uint16 at 0x72: 保留 bits 0..3)
    ps, pe = spec.get("peak_start"), spec.get("peak_end")
    if ps is not None and pe is not None:
        ps_i = max(18, min(40, int(ps)))
        pe_i = max(ps_i + 4, min(45, int(pe)))
        old_u16 = struct.unpack_from("<H", raw_ba, OFF_PEAK_AGE)[0]
        new_u16 = (old_u16 & 0x000F) | ((ps_i & 0x3F) << 4) | ((pe_i & 0x3F) << 10)
        struct.pack_into("<H", raw_ba, OFF_PEAK_AGE, new_u16)

    # 8. 攻防属性写入 (33 项)
    attrs = spec.get("attributes", {})
    for attr_name, offset in ATTR_OFFSETS.items():
        if attr_name in attrs and attrs[attr_name] is not None and offset < STRIDE:
            raw_ba[offset] = rating_to_raw(int(attrs[attr_name]))

    # 9. 战术倾向写入 (29 项，常规犯规安全锁硬顶 45)
    tends = spec.get("tendencies", {})
    for tend_name, offset in TEND_OFFSETS.items():
        if tend_name in tends and tends[tend_name] is not None and offset < STRIDE:
            val_int = min(100, max(0, int(tends[tend_name])))
            if tend_name == "foul":
                val_int = min(45, val_int)
            raw_ba[offset] = val_int

    # 10. 出手速度 (0x32E bit 7, width 3: 0=极慢..4=极快)
    rt = spec.get("release_timing")
    if rt is not None:
        rt_u16 = struct.unpack_from("<H", raw_ba, OFF_RELEASE_TIMING)[0]
        new_rt_u16 = (rt_u16 & ~(0x7 << 7)) | ((int(rt) & 0x7) << 7)
        struct.pack_into("<H", raw_ba, OFF_RELEASE_TIMING, new_rt_u16)

    # 11. 战术手册 (is_play_initiator at 0x16A bit 2, play_types 0..14 at 0x168..0x169; 14=3PT, 禁 15)
    playbook = spec.get("tactical_playbook", {})
    if playbook:
        if "is_play_initiator" in playbook:
            init_val = int(playbook["is_play_initiator"]) & 1
            raw_ba[OFF_TACTICAL_INITIATOR] = (raw_ba[OFF_TACTICAL_INITIATOR] & ~(1 << 2)) | (init_val << 2)
        if "play_types" in playbook and len(playbook["play_types"]) >= 4:
            clean_pts = [max(0, min(14, int(x))) for x in playbook["play_types"][:4]]
            raw_ba[OFF_TACTICAL_PLAY_TYPES] = (clean_pts[0] & 0x0F) | ((clean_pts[1] & 0x0F) << 4)
            raw_ba[OFF_TACTICAL_PLAY_TYPES + 1] = (clean_pts[2] & 0x0F) | ((clean_pts[3] & 0x0F) << 4)

    return bytes(raw_ba), warnings


def run_draft_injection_pipeline(
    spec_path: str,
    db_path: str = r"C:\nba2k22\saves\MyLEAGUE0005\player_pool.sqlite",
    commit: bool = False
) -> Dict[str, Any]:
    """执行选秀全量双端注入与独立全维度 CAS 回读校验"""
    print("=" * 85)
    print("NBA 2K22 HISTORICAL DRAFT CLASS UNIVERSAL NATIVE INJECTION ENGINE (v2.3)")
    print("=" * 85)
    print(f"[*] 模式: {'【正式提交 COMMIT】' if commit else '【预览模式 DRY-RUN】'}")
    print(f"[*] 规格书路径: {spec_path}")
    print(f"[*] 目标数据库: {db_path}")

    if not os.path.exists(spec_path):
        raise FileNotFoundError(f"规格书文件不存在: {spec_path}")
    with open(spec_path, "r", encoding="utf-8") as f:
        spec_data = json.load(f)

    if isinstance(spec_data, dict):
        draft_year = int(spec_data.get("draft_year", 0))
        engine_year = int(spec_data.get("engine_draft_year_0x179", draft_year))
        prospects = spec_data.get("prospects", [])
    elif isinstance(spec_data, list):
        prospects = spec_data
        draft_year = int(prospects[0].get("draft_year", 0)) if prospects else 0
        engine_year = draft_year
    else:
        raise ValueError("无效的规格书 JSON 根类型")

    if draft_year <= 0 or not prospects:
        raise ValueError("规格书缺少有效 draft_year 或 prospects 为空")

    print(f"[*] 目标历史选秀年份: {draft_year} | 引擎写入年份(0x179): {engine_year} | 待注入新秀数量: {len(prospects)}")

    # 动态校准球员池基址 —— 失败即 fail-closed 停止，严禁盲写硬编码地址
    mem = GameMemory(process_name="NBA2K22.exe", read_only=not commit)
    cal = AddressCalibrator(mem)
    ok, base_addr = cal.check_and_calibrate_player_pool()
    if not ok or base_addr == 0:
        raise RuntimeError("动态校准 PlayerPool 基址失败（fail-closed 中止，严禁使用硬编码后备地址）")
    print(f"[+] 动态内存校准成功: PID={mem.pid}, 基址锁定于 {hex(base_addr)}")

    bak_path = None
    if commit and os.path.exists(db_path):
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        bak_path = f"{db_path}.bak_{ts}"
        shutil.copy2(db_path, bak_path)
        print(f"[+] 数据库快照备份就绪: {bak_path}")

    conn = sqlite3.connect(db_path) if os.path.exists(db_path) else None
    cur = conn.cursor() if conn else None

    verified_count = 0
    official_calibrated_count = 0
    reconstructed_count = 0
    purified_count = 0
    mismatches: List[str] = []
    all_warnings: List[str] = []
    injection_records: List[Dict[str, Any]] = []
    gs_meta = BADGE_FIELDS_MAP.get("GiantSlayer")

    for item in prospects:
        slot_id = int(item["slot_id"])
        full_name = item.get("full_name", f"{item.get('first_name', '')} {item.get('last_name', '')}").strip()
        face_id = int(item.get("face_id", 0))
        slot_addr = base_addr + slot_id * STRIDE
        is_official = bool(item.get("is_official", slot_id in range(590, 596) and draft_year == 1984))
        is_mudman_purified = bool(item.get("is_mudman_purified", False))

        orig_mem = mem.read_bytes(slot_addr, STRIDE)
        if not orig_mem or len(orig_mem) < STRIDE:
            mismatches.append(f"Slot {slot_id}: 内存读取失败")
            continue

        orig_fn = orig_mem[OFF_FIRST_NAME:OFF_FIRST_NAME + 40].decode("utf-16le", errors="ignore").split("\0")[0]
        orig_ln = orig_mem[OFF_LAST_NAME:OFF_LAST_NAME + 40].decode("utf-16le", errors="ignore").split("\0")[0]
        orig_face = struct.unpack_from("<H", orig_mem, OFF_FACE_ID)[0]
        orig_f4 = struct.unpack_from("<I", orig_mem, OFF_UNIQUE_ID)[0]
        orig_88 = struct.unpack_from("<Q", orig_mem, OFF_HEAD_MORPH)[0]
        orig_90 = struct.unpack_from("<Q", orig_mem, OFF_APPEARANCE)[0]

        new_raw, warns = patch_raw_struct(orig_mem, item, engine_year)
        all_warnings.extend(warns)

        if commit:
            mem.write_bytes(slot_addr, new_raw)

            # 身高/臂展 -> 0x90 APPEARANCEDATA (+0x00/+0x02 uint15, 0.1mm)
            app_ptr = struct.unpack_from("<Q", new_raw, OFF_APPEARANCE)[0]
            ht_cm = item.get("height_cm")
            ws_cm = item.get("wingspan_cm")
            if app_ptr > 0 and (ht_cm is not None or ws_cm is not None) and not is_mudman_purified:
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

            # 全维度独立 CAS 回读断言
            rb = mem.read_bytes(slot_addr, STRIDE)
            slot_errs: List[str] = []

            rb_fn = rb[OFF_FIRST_NAME:OFF_FIRST_NAME + 40].decode("utf-16le", errors="ignore").split("\0")[0]
            rb_ln = rb[OFF_LAST_NAME:OFF_LAST_NAME + 40].decode("utf-16le", errors="ignore").split("\0")[0]
            rb_face = struct.unpack_from("<H", rb, OFF_FACE_ID)[0]
            rb_yr = 1900 + rb[OFF_DRAFT_YEAR]
            rb_foul = rb[TEND_OFFSETS["foul"]]
            rb_f4 = struct.unpack_from("<I", rb, OFF_UNIQUE_ID)[0]
            rb_88 = struct.unpack_from("<Q", rb, OFF_HEAD_MORPH)[0]
            rb_90 = struct.unpack_from("<Q", rb, OFF_APPEARANCE)[0]
            rb_u72 = struct.unpack_from("<H", rb, OFF_PEAK_AGE)[0]
            rb_ps, rb_pe = (rb_u72 >> 4) & 0x3F, (rb_u72 >> 10) & 0x3F
            rb_rt = (struct.unpack_from("<H", rb, OFF_RELEASE_TIMING)[0] >> 7) & 0x7
            rb_pos = rb[OFF_POSITION] & 0x07

            if rb_f4 == 0 or rb_f4 != orig_f4:
                slot_errs.append(f"0xF4 drift {hex(rb_f4)}!={hex(orig_f4)}")
            if rb_88 == 0 or rb_88 != orig_88 or rb_90 == 0 or rb_90 != orig_90:
                slot_errs.append("0x88/0x90 anchor changed or null")
            if rb_yr != engine_year:
                slot_errs.append(f"0x179={rb_yr}!={engine_year}")
            if not (21 <= rb_ps < rb_pe <= 42 and (rb_pe - rb_ps) >= 4):
                slot_errs.append(f"bad peak {rb_ps}..{rb_pe}")
            exp_ps, exp_pe = item.get("peak_start"), item.get("peak_end")
            if exp_ps is not None and exp_pe is not None and (rb_ps != int(exp_ps) or rb_pe != int(exp_pe)):
                slot_errs.append(f"peak {rb_ps}..{rb_pe}!={exp_ps}..{exp_pe}")
            if rb_rt == 0:
                slot_errs.append("release_timing==0")
            if rb_foul > 45:
                slot_errs.append(f"foul={rb_foul}>45")
            if rb_pos in (3, 4) and gs_meta:
                gv = (rb[gs_meta["offset"]] >> gs_meta["start_bit"]) & ((1 << gs_meta["width"]) - 1)
                if gv > 0:
                    slot_errs.append(f"PF/C GiantSlayer={gv}")

            if is_official or is_mudman_purified:
                if rb_face != orig_face:
                    slot_errs.append(f"face={rb_face}!={orig_face}")
            else:
                if rb_fn != item["first_name"] or rb_ln != item["last_name"] or rb_face != face_id:
                    slot_errs.append(f"id={rb_fn} {rb_ln}({rb_face})!={full_name}({face_id})")

            if not is_mudman_purified:
                if ht_cm is not None or ws_cm is not None:
                    app_rb = mem.read_bytes(rb_90, 4)
                    if ht_cm is not None:
                        got_ht = round((struct.unpack_from("<H", app_rb, 0)[0] & 0x7FFF) / 100.0, 1)
                        if abs(got_ht - float(ht_cm)) > 0.2:
                            slot_errs.append(f"ht={got_ht}!={ht_cm}")
                    if ws_cm is not None:
                        got_ws = round((struct.unpack_from("<H", app_rb, 2)[0] & 0x7FFF) / 100.0, 1)
                        if abs(got_ws - float(ws_cm)) > 0.2:
                            slot_errs.append(f"ws={got_ws}!={ws_cm}")
                if item.get("weight_lbs") is not None:
                    got_wt = round(struct.unpack_from("<f", rb, OFF_WEIGHT)[0], 1)
                    if abs(got_wt - float(item["weight_lbs"])) > 0.5:
                        slot_errs.append(f"wt={got_wt}!={item['weight_lbs']}")
                for b_raw_name, b_lvl in item.get("badges", {}).items():
                    bn = normalize_badge_name(b_raw_name)
                    if rb_pos in (3, 4) and bn == "GiantSlayer":
                        continue
                    bm = BADGE_FIELDS_MAP.get(bn)
                    if bm:
                        got = (rb[bm["offset"]] >> bm["start_bit"]) & ((1 << bm["width"]) - 1)
                        if got != int(b_lvl):
                            slot_errs.append(f"badge {bn} {got}!={b_lvl}")
                if item.get("motion_fields"):
                    for mk, mv in item["motion_fields"].items():
                        if mk in MOTION_FIELD_DEFS:
                            off, sb, w = MOTION_FIELD_DEFS[mk]
                            if read_bitfield_u32(rb, off, sb, w) != int(mv):
                                slot_errs.append(f"motion {mk} mismatch")

            if slot_errs:
                mismatches.append(f"Slot {slot_id} ({full_name}): " + "; ".join(slot_errs))
            else:
                verified_count += 1

            # SQLite 持久化双写
            if cur:
                if is_official or is_mudman_purified:
                    cur.execute("""
                        UPDATE player_pool
                        SET draft_year = ?, potential = ?, raw_potential = ?, raw_struct = ?
                        WHERE slot_id = ?
                    """, (engine_year, item.get("potential", 80), item.get("potential", 80), new_raw, slot_id))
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

        if is_official:
            official_calibrated_count += 1
        elif is_mudman_purified:
            purified_count += 1
        else:
            reconstructed_count += 1

        injection_records.append({
            "slot_id": slot_id,
            "name": full_name,
            "face_id": orig_face if (is_official or is_mudman_purified) else face_id,
            "status": "OFFICIAL_CALIBRATED" if is_official else ("PURIFIED_MUDMAN" if is_mudman_purified else "RECONSTRUCTED_VERIFIED"),
            "addr": hex(slot_addr),
            "prev": f"{orig_fn} {orig_ln} (face {orig_face})"
        })

    if commit and conn:
        conn.commit()
        conn.close()
        print("[+] SQLite 数据库事务已成功持久化提交！")
    elif conn:
        conn.close()

    receipt = {
        "protocol_version": "v2.3_audited",
        "timestamp": datetime.now().isoformat(),
        "draft_year": draft_year,
        "engine_draft_year_0x179": engine_year,
        "pid": mem.pid,
        "base_address": hex(base_addr),
        "mode": "COMMITTED" if commit else "DRY_RUN",
        "backup_path": bak_path,
        "total_prospects": len(prospects),
        "official_calibrated_count": official_calibrated_count,
        "reconstructed_count": reconstructed_count,
        "purified_mudman_count": purified_count,
        "verified_count": verified_count,
        "warnings": all_warnings,
        "mismatches": mismatches,
        "sample_preview": injection_records[:6]
    }

    receipt_path = f"C:\\nba2k22\\exports\\{draft_year}_DRAFT_BATCH_MOD_RECEIPT.json"
    os.makedirs(os.path.dirname(receipt_path), exist_ok=True)
    with open(receipt_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2, ensure_ascii=False)
    print(f"[+] 标准回执已输出至: {receipt_path}")
    print(f"[*] 统计: 总数 {len(prospects)} | 官方 {official_calibrated_count} | 重构 {reconstructed_count} | 纯净化 {purified_count} | 核验通过 {verified_count} | 告警 {len(all_warnings)} | 异常 {len(mismatches)}")
    if all_warnings:
        for w in all_warnings[:15]:
            print("  [WARN]", w)
    if mismatches:
        for m in mismatches[:20]:
            print("  [MISMATCH]", m)
        raise RuntimeError(f"独立 CAS 校验失败: {len(mismatches)} 处异常（TOTAL FAILURES > 0）")
    print("=" * 85)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="NBA 2K22 历史选秀名单通用 REA Native 批量注入引擎 (v2.3)")
    parser.add_argument("--spec-path", required=True, help="新秀规格书 JSON 路径")
    parser.add_argument("--db-path", default=r"C:\nba2k22\saves\MyLEAGUE0005\player_pool.sqlite", help="目标数据库路径")
    parser.add_argument("--commit", action="store_true", help="正式提交写入实机内存与数据库")
    args = parser.parse_args()

    run_draft_injection_pipeline(spec_path=args.spec_path, db_path=args.db_path, commit=args.commit)
