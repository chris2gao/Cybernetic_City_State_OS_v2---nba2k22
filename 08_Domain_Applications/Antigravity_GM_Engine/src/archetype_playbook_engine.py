# -*- coding: utf-8 -*-
"""
archetype_playbook_engine.py (V2 — Knowledge-Base-Driven Continuous 10-Family Engine)
=============================================================================
100% driven by the repository's canonical basketball knowledge base + live roster:
  - web_gm/knowledge/plays/play_pool_v1.json (10 fit_profiles, 1,392 classified plays)
  - web_gm/knowledge/plays/native_plays_complete_catalog_v1.json (1,300 UI-usable plays + allowed_positions)
  - web_gm/knowledge/tactics_v1.json (12 structured tactical cards & counters)
  - web_gm/knowledge/bpti/system_cards_v1.json (6 BPTI winning mechanisms)

Zero team-abbreviation hardcoding. Zero copied 4-template presets. Zero Season 2 plate inheritance.
Every team receives a genuinely unique 68-slot playbook and continuously derived coach settings.
=============================================================================
"""
import hashlib
import json
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
PLAY_POOL_PATH = ROOT / "web_gm" / "knowledge" / "plays" / "play_pool_v1.json"
TACTICS_PATH = ROOT / "web_gm" / "knowledge" / "tactics_v1.json"
SYSTEM_CARDS_PATH = ROOT / "web_gm" / "knowledge" / "bpti" / "system_cards_v1.json"

POE_OFFENSE_NAMES = {
    1: "Get to Basket (冲击篮筐)",
    2: "Get Shooters Open (为射手跑位)",
    3: "Feed the Post (打低位内线)",
    4: "Pick & Roll Offense (挡拆进攻)",
    5: "Neutral Offense (中立进攻)",
    6: "Run Offense Through Scorer (明星带动进攻)",
}

FIT_FAMILIES = [
    "PICK_AND_ROLL",
    "OFFSCREEN_SHOT",
    "HANDOFF",
    "POST_ATTACK",
    "ISOLATION",
    "CUTTING",
    "HIGH_POST_HUB",
    "PICK_AND_POP",
    "SHORT_ROLL_HUB",
    "SPLIT_CONNECTION",
]

FAMILY_ZH = {
    "PICK_AND_ROLL": "持球挡拆",
    "OFFSCREEN_SHOT": "无球掩护投射",
    "HANDOFF": "手递手配合",
    "POST_ATTACK": "低位/背身单打",
    "ISOLATION": "单挑硬解",
    "CUTTING": "无球空切",
    "HIGH_POST_HUB": "高位策应中轴",
    "PICK_AND_POP": "挡拆外弹",
    "SHORT_ROLL_HUB": "短顺下二次发牌",
    "SPLIT_CONNECTION": "弱侧分球连接",
}

CAT_ZH = {
    1: "单打 (Isolation)",
    2: "挡拆 (Pick & Roll)",
    3: "外弹中投 (Pick & Fade Mid)",
    4: "外弹三分 (Pick & Fade 3PT)",
    5: "挡拆选项 (P&R Option)",
    6: "低位背身 (Post Low)",
    7: "高位背身 (Post High)",
    8: "后卫背身 (Guard Post)",
    9: "切入 (Cutter)",
    10: "手递手 (Handoff)",
    11: "中投 (Mid Range)",
    12: "三分 (3PT)",
}

FALLBACK_KIT = [
    (36, "CUT 5 OUT", "切入 (Cutter)", "核心伤停通用容灾: 无球空切兜底"),
    (37, "21 DELAY GIVE", "手递手 (Handoff)", "核心伤停通用容灾: 拖车手递手发起"),
    (38, "FLOPPY", "三分 (3PT)", "核心伤停通用容灾: 双底线兜出无球三分"),
    (39, "FIST 15", "挡拆选项 (P&R Option)", "核心伤停通用容灾: 简化基础挡拆"),
]

POS_TO_NUM = {"PG": 1, "SG": 2, "SF": 3, "PF": 4, "C": 5}

_KB_CACHE = None


def _load_kb():
    global _KB_CACHE
    if _KB_CACHE is not None:
        return _KB_CACHE
    play_pool = json.loads(PLAY_POOL_PATH.read_text(encoding="utf-8"))
    tactics_kb = json.loads(TACTICS_PATH.read_text(encoding="utf-8"))
    sys_cards = json.loads(SYSTEM_CARDS_PATH.read_text(encoding="utf-8"))

    fit_by_crc: Dict[int, List[str]] = {}
    fit_by_name: Dict[str, List[str]] = {}
    purpose_by_name: Dict[str, str] = {}
    for p in play_pool.get("plays", []):
        fids = [f for f in p.get("fit_profile_ids", []) if f in FIT_FAMILIES]
        crc = p.get("native_crc")
        if crc and fids:
            fit_by_crc[int(crc)] = fids
        for nm in p.get("names", []):
            if fids:
                fit_by_name[nm.upper()] = fids
            if p.get("purpose"):
                purpose_by_name[nm.upper()] = p["purpose"]

    tactic_cards = {c["card_id"]: c for c in tactics_kb.get("cards", [])}
    bpti_claims = {c["claim_id"]: c for c in sys_cards.get("claims", [])}
    _KB_CACHE = (fit_by_crc, fit_by_name, purpose_by_name, play_pool.get("fit_profiles", {}), tactic_cards, bpti_claims)
    return _KB_CACHE


def _compute_demand_vector(starters: List[dict], rotation: List[dict]) -> Dict[str, float]:
    """
    Compute a continuous 10-family tactical demand vector from real player attributes,
    80 badges, and positions across the 10-man rotation.
    """
    ranked = sorted(starters, key=lambda x: x["val_score"], reverse=True)
    c1 = ranked[0]
    c2 = ranked[1] if len(ranked) > 1 else c1
    c1_b = c1.get("badges", {})
    c2_b = c2.get("badges", {})

    def badge_lv(p, keys):
        bs = p.get("badges", {})
        return sum(bs.get(k, 0) for k in keys)

    bigs = [p for p in starters if p["pos"] in ("PF", "C")]
    guards = [p for p in starters if p["pos"] in ("PG", "SG")]
    wings = [p for p in starters if p["pos"] in ("SG", "SF")]
    shooters_rot = sum(1 for p in rotation[:8] if p["3pt"] >= 78)
    elite_shooters_perim = sum(1 for p in starters if p["pos"] in ("PG", "SG", "SF") and p["3pt"] >= 85)
    avg_pass_big = sum(p.get("pass", 55) for p in bigs) / max(1, len(bigs))
    avg_3pt_big = sum(p["3pt"] for p in bigs) / max(1, len(bigs))
    avg_ball_g = sum(p["ball"] for p in guards) / max(1, len(guards))
    avg_3pt_rot = sum(p["3pt"] for p in rotation[:8]) / max(1, len(rotation[:8]))
    max_lay = max(p["layup"] for p in starters)
    max_mid = max(p["mid"] for p in starters)
    c1_mid_dom = (c1["mid"] >= 88 or c1_b.get("FadeAce", 0) >= 2)
    c1_post_dom = (c1["pos"] in ("PF", "C") and (badge_lv(c1, ["PostPlaymaker", "DreamShake", "BackdownPunisher", "Dropstepper"]) >= 3 or c1["val_score"] >= 95))
    gap_1_2 = c1["val_score"] - c2["val_score"]

    v = {
        "PICK_AND_ROLL": 1.0 + max(0.0, (avg_ball_g - 70) / 14.0) + (0.6 if c1["pos"] in ("PG", "SG") and c1["ball"] >= 84 else 0.0) + 0.15 * badge_lv(c1, ["QuickFirstStep", "HandlesForDays", "Dimer"]),
        "OFFSCREEN_SHOT": 0.8 + 0.55 * shooters_rot + 1.1 * elite_shooters_perim + max(0.0, (avg_3pt_rot - 72) / 10.0),
        "HANDOFF": 0.6 + max(0.0, (avg_pass_big - 50) / 20.0) + 0.5 * elite_shooters_perim + 0.12 * sum(badge_lv(p, ["Dimer", "PostPlaymaker"]) for p in bigs),
        "POST_ATTACK": 0.5 + (1.8 if c1_post_dom else 0.0) + (1.0 if c1_mid_dom and c1["pos"] in ("SG", "SF") else 0.0) + 0.18 * badge_lv(c1, ["BackdownPunisher", "Dropstepper", "PostSpinTechnician", "DreamShake"]),
        "ISOLATION": 0.5 + (1.2 if gap_1_2 >= 9.0 else 0.4) + max(0.0, (max_mid - 78) / 12.0) + max(0.0, (max_lay - 82) / 15.0) + 0.1 * badge_lv(c1, ["AnkleBreaker", "FadeAce", "SpaceCreator"]),
        "CUTTING": 0.6 + max(0.0, (max_lay - 75) / 18.0) + (0.7 if shooters_rot <= 2 else 0.25) + 0.1 * sum(badge_lv(p, ["SlitheryFinisher", "Posterizer", "LobCityFinisher"]) for p in starters),
        "HIGH_POST_HUB": 0.4 + max(0.0, (avg_pass_big - 55) / 18.0) + (1.2 if c1["pos"] in ("PF", "C") and c1.get("pass", 0) >= 75 else 0.0) + 0.15 * badge_lv(c1, ["PostPlaymaker", "NeedleThreader", "FloorGeneral"]),
        "PICK_AND_POP": 0.5 + max(0.0, (avg_3pt_big - 60) / 14.0) + (0.6 if any(p["3pt"] >= 78 for p in bigs) else 0.0),
        "SHORT_ROLL_HUB": 0.4 + (0.8 if avg_pass_big >= 62 else 0.1) + (0.5 if c1["ball"] >= 86 else 0.0) + (0.4 if elite_shooters_perim >= 1 else 0.0),
        "SPLIT_CONNECTION": 0.4 + (0.9 if elite_shooters_perim >= 2 else 0.2) + (0.6 if avg_pass_big >= 65 else 0.1) + (0.5 if c1_mid_dom and gap_1_2 >= 8.0 else 0.0),
    }
    return {k: round(max(0.2, val), 3) for k, val in v.items()}


def _allocate_28_slots(demand: Dict[str, float]) -> Dict[str, int]:
    """Largest-remainder allocation summing to exactly 28 Regular slots."""
    total_w = sum(demand.values())
    exact = {k: (w / total_w) * 28.0 for k, w in demand.items()}
    quotas = {k: int(v) for k, v in exact.items()}
    rem = 28 - sum(quotas.values())
    for k, _ in sorted(exact.items(), key=lambda kv: (kv[1] - int(kv[1]), kv[1]), reverse=True)[:rem]:
        quotas[k] += 1
    return quotas


def classify_winning_philosophy(starters: List[dict], rotation: List[dict]) -> dict:
    """
    Pure knowledge-base + live-roster classifier. ZERO team-name hardcoding.
    Returns continuous 10-family demand vector, quotas, BPTI refs, system, POE, and ALL coach sliders.
    """
    _, _, _, _, tactic_cards, bpti_claims = _load_kb()
    ranked = sorted(starters, key=lambda x: x["val_score"], reverse=True)
    c1 = ranked[0]
    c2 = ranked[1] if len(ranked) > 1 else c1
    c3 = ranked[2] if len(ranked) > 2 else c2
    c1_b = c1.get("badges", {})

    demand = _compute_demand_vector(starters, rotation)
    quotas = _allocate_28_slots(demand)

    shooters_start = [p for p in starters if p["3pt"] >= 78]
    elite_perim = [p for p in starters if p["pos"] in ("PG", "SG", "SF") and p["3pt"] >= 86]
    has_offball_sniper = any(p["3pt"] >= 90 or p["ball"] < 80 for p in elite_perim)
    avg_def = sum((p["per_def"] + p["int_def"]) / 2.0 for p in starters) / max(1, len(starters))
    avg_int = sum(p["int_def"] for p in starters) / max(1, len(starters))
    avg_per = sum(p["per_def"] for p in starters) / max(1, len(starters))
    avg_blk = sum(p["block"] for p in starters) / max(1, len(starters))
    bench = rotation[5:10]
    avg_starter_val = sum(p["val_score"] for p in starters) / max(1, len(starters))
    avg_bench_val = sum(p["val_score"] for p in bench) / max(1, len(bench)) if bench else avg_starter_val - 15
    gap_1_2 = c1["val_score"] - c2["val_score"]

    c1_is_post_big = c1["pos"] in ("PF", "C") and (
        c1_b.get("PostPlaymaker", 0) >= 3 or c1_b.get("DreamShake", 0) >= 3
        or c1_b.get("BackdownPunisher", 0) >= 3 or c1_b.get("Dropstepper", 0) >= 3
        or c1["val_score"] >= 95
    )
    c1_is_wing_alpha = c1["pos"] in ("SG", "SF") and (c1["mid"] >= 88 or c1["layup"] >= 88 or c1_b.get("FadeAce", 0) >= 2)
    c1_is_pnr_guard = c1["pos"] in ("PG", "SG") and c1["ball"] >= 84

    # Continuous coach slider derivation from REAL roster profile
    bench_gap = max(0.0, min(25.0, avg_starter_val - avg_bench_val))
    bench_depth = 9
    bench_util = int(round(max(54, min(66, 66 - (bench_gap - 6.0) * 0.6))))
    run_play = int(round(max(70, min(76, 72 + (sum(p.get("pass", 60) for p in starters) / 5.0 - 65.0) * 0.12))))
    zone_usage = int(round(max(5, min(25, 10 + (avg_int - avg_per) * 0.6))))
    help_def = int(round(max(45, min(80, 52 + (avg_blk - 50) * 0.45))))

    # Winning system, BPTI reference, Freelance, and POE_Offense (1..6)
    if c1_is_post_big:
        arch, system, poe_off = "POST_HUB_OR_DOMINANT_BIG", "Post Centric", 3
        bpti_ref = "R1-P-HUB_PRE2021"
        tactic_refs = ["POST_HUB", "SPACING", "MOTION_CUT"]
        freelance = "21 (PACE) → 16 (WARRIORS) → 5 (FOUR_OUT) → 18 (FLOW)"
        tempo = f"{int(round(52 + len(shooters_start) * 1.5))}–{int(round(58 + len(shooters_start) * 1.5))}"
        style = f"【内线策应/低位统治核心】围绕 {c1['name']} 高低位引力发牌（BPTI: {bpti_ref}），联动外线空间惩罚包夹"
    elif len(elite_perim) >= 2 and has_offball_sniper and c1["pos"] in ("PG", "SG", "SF") and c2["pos"] in ("PG", "SG", "SF"):
        arch, system, poe_off = "MOTION_SHOOTER_GRAVITY", "Perimeter Centric", 2
        bpti_ref = "R1-P-MOTION_PRE2021"
        tactic_refs = ["MOTION_CUT", "SCREEN_ROUTE", "SPACING"]
        freelance = "16 (WARRIORS) → 18 (FLOW) → 21 (PACE) → 5 (FOUR_OUT)"
        tempo = "62–68"
        style = f"【传切/双神射无球牵制流】围绕 {elite_perim[0]['name']} + {elite_perim[1]['name']} 顶级射程牵制（BPTI: {bpti_ref}），以无球掩护与手递手撕裂防线"
    elif c1_is_wing_alpha and (gap_1_2 >= 9.0 or (c1["mid"] >= 92 and c1_b.get("FadeAce", 0) >= 2)):
        arch, system, poe_off = "SINGLE_ALPHA_TRIANGLE", "Triangle", 6
        bpti_ref = "R1-P-TRIANGLE_PRE2021"
        tactic_refs = ["POST_HUB", "SPACING", "MOTION_CUT"]
        freelance = "1 (TRI) → 2 (PINCH) → 21 (PACE) → 5 (FOUR_OUT)"
        tempo = "52–58"
        style = f"【单核甜点区统治 + 三角威胁】以 {c1['name']} 为绝对攻坚核心（BPTI: {bpti_ref}），甜点区接球辐射弱侧三角切入与射手"
    elif (gap_1_2 <= 9.0) and (c2["val_score"] >= 88) and (c1["val_score"] >= 92):
        if c2["pos"] in ("PF", "C"):
            arch, system, poe_off = "DUAL_STAR_INSIDE_OUT", ("Pace & Space" if len(shooters_start) >= 3 else "Perimeter Centric"), (4 if c1_is_pnr_guard else 6)
            style = f"【双核内外联动】{c1['name']} 外线牵制 + {c2['name']} 内线高低位终结，挡拆与低位双轴驱动"
        else:
            arch, system, poe_off = "DUAL_STAR_PERIMETER", "Perimeter Centric", 6
            style = f"【双核/三核锋卫错位联动】{c1['name']} + {c2['name']} 交替借掩护错位点名，弱侧外弹与底角三分保护"
        bpti_ref = "R1-P-ADAPTIVE_PRE2021"
        tactic_refs = ["PNR_PRIMARY", "SPACING", "MOTION_CUT"]
        freelance = "21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)"
        tempo = "58–64"
    elif c1_is_pnr_guard:
        if len(shooters_start) >= 3:
            arch, system, poe_off = "ALPHA_PNR_ENGINE", "Pace & Space", 4
            freelance = "21 (PACE) → 5 (FOUR_OUT) → 24 (SEVEN_SECONDS) → 16 (WARRIORS)"
            tempo = "60–68"
            style = f"【持球大核五外挡拆】围绕 {c1['name']} 顶级持球挡拆（BPTI: R1-P-PNR_PRE2021），5-Out 牵动弱侧帮助"
        else:
            arch, system, poe_off = "ALPHA_PNR_ENGINE", "Seven Seconds", 4
            freelance = "24 (SEVEN_SECONDS) → 21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS)"
            tempo = "63–70"
            style = f"【高速挡拆反击流】依托 {c1['name']} 推进速度打早攻挡拆与空接切入，规避阵地空间短板"
        bpti_ref = "R1-P-PNR_PRE2021"
        tactic_refs = ["PNR_PRIMARY", "SPACING", "TRANSITION"]
    elif avg_def >= 74 and len(shooters_start) < 3:
        arch, system, poe_off = "DEFENSE_TEAM_BALL", "Defense", 1
        bpti_ref = "R1-P-SWITCH_PRE2021"
        tactic_refs = ["SWITCH", "TRANSITION", "HELP_ROTATE"]
        freelance = "21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)"
        tempo = "55–62"
        style = f"【铁血防守反击流】立足防线压迫制造转换，阵地战由 {c1['name']} + {c2['name']} 执掌简洁高容错挡拆与空切"
    else:
        arch, system, poe_off = "BALANCED_SPACE_FLOW", ("Pace & Space" if len(shooters_start) >= 3 else "Balanced"), (4 if len(shooters_start) >= 3 else 5)
        bpti_ref = "R1-P-ADAPTIVE_PRE2021"
        tactic_refs = ["SPACING", "MOTION_CUT", "BOARDS_BALANCE"]
        freelance = "21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)"
        tempo = "56–62"
        style = f"【均衡空间团队流】围绕 {c1['name']}、{c2['name']}、{c3['name']} 均匀分享球权，兼顾挡拆、无球跑位与外线空位"

    return {
        "archetype_id": arch,
        "system": system,
        "freelance": freelance,
        "poe_offense": poe_off,
        "tempo": tempo,
        "run_play_tendency": run_play,
        "bench_depth": bench_depth,
        "bench_utilization": bench_util,
        "zone_usage": zone_usage,
        "help_defense": help_def,
        "style": style,
        "shooters_count": len(shooters_start),
        "demand_vector": demand,
        "family_quotas": quotas,
        "bpti_ref": bpti_ref,
        "bpti_statement": bpti_claims.get(bpti_ref, {}).get("statement", ""),
        "tactic_refs": tactic_refs,
        "tactic_counters": [
            (cid, tactic_cards.get(cid, {}).get("counters_and_weaknesses", []))
            for cid in tactic_refs
        ],
    }


def _roster_seed(starters: List[dict], rotation: List[dict]) -> str:
    """Deterministic fingerprint of the team's actual roster abilities & names."""
    sig = "|".join(
        f"{p['name']}:{p['pos']}:{p['3pt']}:{p['mid']}:{p['ball']}:{p['layup']}:{int(round(p['val_score']))}"
        for p in rotation[:8]
    )
    return hashlib.sha256(sig.encode("utf-8")).hexdigest()


def _play_diversity_score(seed_hex: str, play_name: str, family: str) -> float:
    h = hashlib.sha256(f"{seed_hex}:{family}:{play_name}".encode("utf-8")).digest()
    return int.from_bytes(h[:4], "big") / 0xFFFFFFFF


def build_dynamic_68_slot_playbook(
    profile: dict,
    starters: List[dict],
    rotation: List[dict],
    catalog: Dict[str, dict],
) -> Tuple[List[tuple], List[tuple], List[tuple], List[tuple]]:
    """
    Build all 68 slots fresh from play_pool_v1.json (10 fit_profiles) +
    native_plays_complete_catalog_v1.json (1,300 UI-usable plays + allowed_positions).
    Guarantees roster-specific diversity and zero copy-paste templates.
    """
    fit_by_crc, fit_by_name, purpose_by_name, _, _, _ = _load_kb()
    ranked = sorted(starters, key=lambda x: x["val_score"], reverse=True)
    star1 = ranked[0]["name"]
    star2 = ranked[1]["name"] if len(ranked) > 1 else star1
    c1_pos = POS_TO_NUM.get(ranked[0]["pos"], 1)
    c2_pos = POS_TO_NUM.get(ranked[1]["pos"], 2) if len(ranked) > 1 else c1_pos
    shooter_pos = {POS_TO_NUM.get(p["pos"], 2) for p in starters if p["3pt"] >= 78} or {2, 3}
    big_pos = {POS_TO_NUM.get(p["pos"], 5) for p in starters if p["pos"] in ("PF", "C")} or {4, 5}
    bench_pool = [p for p in rotation if p not in starters]
    sixth = bench_pool[0]["name"] if bench_pool else star2
    seed_hex = _roster_seed(starters, rotation)

    # Index UI-usable plays by their play_pool_v1 fit_profiles
    fallback_names = {"CUT 2 DIVE 4 OUT", "FIST 15 DELAY GIVE", "QUICK FLOPPY", "FIST 15", "CUT 5 OUT", "21 DELAY GIVE", "FLOPPY"}
    by_family: Dict[str, List[dict]] = defaultdict(list)
    all_ui: List[dict] = []
    for p in catalog.values():
        if not (p.get("in_ui_playbook_pool") and p.get("usable_by_era_policy", True) and p.get("name")):
            continue
        pname = p["name"]
        if pname.upper().endswith("END") or pname in fallback_names:
            continue
        all_ui.append(p)
        crc = p.get("native_crc")
        fids = fit_by_crc.get(int(crc)) if crc else None
        if not fids:
            fids = fit_by_name.get(pname.upper())
        if not fids:
            # Fallback mapping from native_category_id if missing in play_pool
            cat = p.get("native_category_id")
            fids = {
                1: ["ISOLATION"], 2: ["PICK_AND_ROLL"], 3: ["PICK_AND_POP"], 4: ["PICK_AND_POP"],
                5: ["PICK_AND_ROLL", "SHORT_ROLL_HUB"], 6: ["POST_ATTACK"], 7: ["HIGH_POST_HUB"],
                8: ["POST_ATTACK"], 9: ["CUTTING"], 10: ["HANDOFF"], 11: ["OFFSCREEN_SHOT"], 12: ["OFFSCREEN_SHOT"],
            }.get(cat, ["SPLIT_CONNECTION"])
        for fid in fids:
            by_family[fid].append(p)

    # Desired position mask per fit family
    family_pos_targets = {
        "PICK_AND_ROLL": {c1_pos, c2_pos},
        "OFFSCREEN_SHOT": shooter_pos,
        "HANDOFF": {c1_pos} | shooter_pos,
        "POST_ATTACK": {c1_pos} if ranked[0]["pos"] in ("SG", "SF", "PF", "C") else big_pos,
        "ISOLATION": {c1_pos},
        "CUTTING": {2, 3, 4},
        "HIGH_POST_HUB": big_pos,
        "PICK_AND_POP": big_pos,
        "SHORT_ROLL_HUB": big_pos | {c1_pos},
        "SPLIT_CONNECTION": shooter_pos | big_pos,
    }

    # Family-specific bonus tokens tailored to real player profile
    arch = profile["archetype_id"]
    preferred_tokens = set()
    if arch == "MOTION_SHOOTER_GRAVITY":
        preferred_tokens |= {"WARRIOR", "ELEVATOR", "FLOPPY", "FLARE", "HAMMER", "GIVE", "STS"}
    elif arch == "SINGLE_ALPHA_TRIANGLE":
        preferred_tokens |= {"TRI", "ZIP", "IVERSON", "PINCH", "CURL", "HAMMER", "UCLA"}
    elif arch == "POST_HUB_OR_DOMINANT_BIG":
        preferred_tokens |= {"JOKER", "HIGH", "HORNS", "5OUT", "RIP", "HAMMER", "GIVE", "UCLA"}
    elif "PNR" in arch:
        preferred_tokens |= {"5OUT", "HORNS", "SHORT", "SLIP", "STS", "SPREAD", "CNR"}
    else:
        preferred_tokens |= {"5OUT", "HORNS", "GIVE", "FLARE", "STS", "RIP"}

    def score_play(p: dict, fid: str) -> float:
        name = p["name"]
        up = name.upper()
        allowed = set(p.get("allowed_positions") or [1, 2, 3, 4, 5])
        target_p = family_pos_targets.get(fid, {1, 2, 3, 4, 5})
        pos_fit = 2.0 * (len(allowed & target_p) / max(1, len(target_p)))
        modern_bonus = 1.5 if p.get("is_modern", not up.startswith("'")) else 0.0
        tok_bonus = sum(1.2 for tok in preferred_tokens if tok in up)
        # Deterministic roster-driven dispersion (breaks ties uniquely per team's real roster)
        disp = _play_diversity_score(seed_hex, name, fid) * 6.5
        return pos_fit + modern_bonus + tok_bonus + disp

    used = set()
    reg: List[tuple] = []
    quotas = profile["family_quotas"]

    for fid in sorted(FIT_FAMILIES, key=lambda f: -quotas.get(f, 0)):
        q = quotas.get(fid, 0)
        if q <= 0 or len(reg) >= 28:
            continue
        cands = [p for p in by_family.get(fid, []) if p["name"] not in used]
        cands.sort(key=lambda p: -score_play(p, fid))
        for p in cands[:q]:
            if len(reg) >= 28:
                break
            pname = p["name"]
            cat_id = p.get("native_category_id", 5)
            fam_label = FAMILY_ZH.get(fid, fid)
            pos_str = "/".join(str(x) for x in (p.get("allowed_positions") or [1, 2, 3, 4, 5]))
            reason = f"{fam_label} [pos:{pos_str}] 适配 {star1}/{star2} 阵容画像"
            reg.append((len(reg), pname, CAT_ZH.get(cat_id, f"Cat {cat_id}"), reason))
            used.add(pname)

    # Top up to exactly 28 Regular plays if any family ran short
    if len(reg) < 28:
        extra = [p for p in all_ui if p["name"] not in used]
        extra.sort(key=lambda p: -score_play(p, "OFFSCREEN_SHOT"))
        for p in extra[: 28 - len(reg)]:
            pname = p["name"]
            cat_id = p.get("native_category_id", 12)
            reg.append((len(reg), pname, CAT_ZH.get(cat_id, f"Cat {cat_id}"), "知识库互补战术补充"))
            used.add(pname)

    # Bench slots: 30..35 (6 distinct, simple high-tolerance bench plays) + 36..39 (mandatory fallback kit)
    bench_cands = [
        p for p in all_ui
        if p["name"] not in used and p.get("native_category_id") in (2, 4, 5, 9, 10, 12)
    ]
    bench_cands.sort(key=lambda p: -(_play_diversity_score(seed_hex, p["name"], "BENCH") * 5.0 + (1.0 if p.get("is_modern") else 0.0)))
    bench: List[tuple] = []
    for i, p in enumerate(bench_cands[:6]):
        pname = p["name"]
        cat_id = p.get("native_category_id", 5)
        bench.append((30 + i, pname, CAT_ZH.get(cat_id, f"Cat {cat_id}"), f"{sixth} 替补简洁高容错战术"))
        used.add(pname)
    for slot_idx, pname, pcat, rsn in FALLBACK_KIT:
        bench.append((slot_idx, pname, pcat, rsn))

    # Enforce >= 35% spacing ratio on spacing systems (regular + bench = 38 => >= 14 spacing plays)
    def is_spacing_name(pname: str) -> bool:
        resolved = "CUT 2 DIVE 4 OUT" if pname == "CUT 5 OUT" else ("FIST 15 DELAY GIVE" if pname == "21 DELAY GIVE" else pname)
        return catalog.get(resolved, {}).get("native_category_id") in (4, 12)

    if profile["system"] in {"Pace & Space", "Seven Seconds", "Perimeter Centric"}:
        cur_sp = sum(1 for item in reg if is_spacing_name(item[1])) + sum(1 for item in bench if is_spacing_name(item[1]))
        target_sp = 14
        if cur_sp < target_sp:
            sp_cands = [p for p in all_ui if p["name"] not in used and p.get("native_category_id") in (4, 12)]
            sp_cands.sort(key=lambda p: -score_play(p, "OFFSCREEN_SHOT"))
            sp_idx = 0
            for ri in range(len(reg) - 1, -1, -1):
                if cur_sp >= target_sp or sp_idx >= len(sp_cands):
                    break
                if not is_spacing_name(reg[ri][1]):
                    np_ = sp_cands[sp_idx]
                    sp_idx += 1
                    cat_id = np_.get("native_category_id", 12)
                    reg[ri] = (reg[ri][0], np_["name"], CAT_ZH.get(cat_id, f"Cat {cat_id}"), "空间指数门禁保障 (>=35%)")
                    used.add(np_["name"])
                    cur_sp += 1

    # Endgame slots (50..55, 6 real END plays, uniquely ordered by team seed)
    end_cands = [p for p in catalog.values() if p.get("in_ui_playbook_pool") and (p.get("name") or "").upper().endswith("END")]
    end_cands.sort(key=lambda p: -_play_diversity_score(seed_hex, p["name"], "END"))
    endgame = [
        (50 + i, p["name"], "末段关键球 (Endgame)", f"{star1}/{star2} 决胜时刻专属终结")
        for i, p in enumerate(end_cands[:6])
    ]

    # Favorite slots (60..67, top 8 signature regular plays)
    favorite = [(60 + i, item[1], item[2]) for i, item in enumerate(reg[:8])]
    return reg, bench, endgame, favorite
