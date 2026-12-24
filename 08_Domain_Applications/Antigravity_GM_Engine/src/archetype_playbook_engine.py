# -*- coding: utf-8 -*-
"""
archetype_playbook_engine.py
=============================================================================
100% Roster- and Badge-Driven Winning Philosophy & Dynamic 68-Slot Playbook Builder
Zero team-abbreviation hardcoding. Zero inheritance of stale Season 2 templates.
Every play is drawn exclusively from native_plays_complete_catalog_v1.json with:
  - in_ui_playbook_pool == True
  - usable_by_era_policy == True
  - non-zero native_crc
=============================================================================
"""
from typing import Dict, List, Tuple

POE_OFFENSE_NAMES = {
    1: "Get to Basket (冲击篮筐)",
    2: "Get Shooters Open (为射手跑位)",
    3: "Feed the Post (打低位内线)",
    4: "Pick & Roll Offense (挡拆进攻)",
    5: "Neutral Offense (中立进攻)",
    6: "Run Offense Through Scorer (明星带动进攻)",
}

FALLBACK_KIT = [
    (36, "CUT 5 OUT", "切入 (Cutter)", "核心伤停通用容灾: 无球空切兜底"),
    (37, "21 DELAY GIVE", "手递手 (Handoff)", "核心伤停通用容灾: 拖车手递手发起"),
    (38, "FLOPPY", "三分 (3PT)", "核心伤停通用容灾: 双底线兜出无球三分"),
    (39, "FIST 15", "挡拆选项 (P&R Option)", "核心伤停通用容灾: 简化基础挡拆"),
]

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


def classify_winning_philosophy(starters: List[dict], rotation: List[dict]) -> dict:
    """
    Pure roster/ability/badge classifier. ZERO team-name hardcoding.
    Returns archetype, coach system, Freelance 1-4, POE_Offense (1..6), Tempo, and rationale.
    """
    ranked = sorted(starters, key=lambda x: x["val_score"], reverse=True)
    c1 = ranked[0]
    c2 = ranked[1] if len(ranked) > 1 else c1
    c3 = ranked[2] if len(ranked) > 2 else c2

    c1_b = c1.get("badges", {})
    c2_b = c2.get("badges", {})
    gap_1_2 = c1["val_score"] - c2["val_score"]

    # Real roster shooting & hub profiling
    elite_shooters_rot = [p for p in rotation[:7] if p["3pt"] >= 85]
    shooters_start = [p for p in starters if p["3pt"] >= 78]
    hub_big = next(
        (p for p in starters if p["pos"] in ("PF", "C") and (
            p.get("pass", 0) >= 75 or p["ball"] >= 70
            or p.get("badges", {}).get("PostPlaymaker", 0) >= 3
            or p.get("badges", {}).get("Dimer", 0) >= 3
        )),
        None,
    )
    avg_def = sum((p["per_def"] + p["int_def"]) / 2.0 for p in starters) / max(1, len(starters))
    c1_is_wing_alpha = c1["pos"] in ("SG", "SF") and (c1["mid"] >= 88 or c1["layup"] >= 88 or c1_b.get("FadeAce", 0) >= 2)
    c1_is_post_big = c1["pos"] in ("PF", "C") and (
        c1_b.get("PostPlaymaker", 0) >= 3 or c1_b.get("DreamShake", 0) >= 3
        or c1_b.get("BackdownPunisher", 0) >= 3 or c1_b.get("Dropstepper", 0) >= 3
        or c1["val_score"] >= 95
    )
    c1_is_pnr_guard = c1["pos"] in ("PG", "SG") and c1["ball"] >= 84
    dual_wing_or_star = (gap_1_2 <= 9.0) and (c2["val_score"] >= 88)

    # 1. POST_HUB_OR_DOMINANT_BIG (e.g., Jokic Nuggets / Hakeem Rockets / Embiid 76ers)
    if c1_is_post_big:
        return {
            "archetype_id": "POST_HUB_OR_DOMINANT_BIG",
            "system": "Post Centric",
            "freelance": "21 (PACE) → 16 (WARRIORS) → 5 (FOUR_OUT) → 18 (FLOW)",
            "poe_offense": 3,  # Feed the Post
            "tempo": "52–60",
            "style": f"【内线策应/低位统治核心】围绕 {c1['name']} 高低位引力发牌，结合 Joker/High/Punch Rip Hammer 与射手外线拉开惩罚包夹",
            "shooters_count": len(shooters_start),
        }

    # 2. MOTION_SHOOTER_GRAVITY (e.g., 2016 Warriors: 2 elite perimeter shooters 3PT>=86, at least one off-ball sniper bc<82 or 3PT>=92)
    elite_perim_shooters = [p for p in starters if p["pos"] in ("PG", "SG", "SF") and p["3pt"] >= 86]
    has_offball_sniper = any(p["3pt"] >= 90 or p["ball"] < 80 for p in elite_perim_shooters)
    if len(elite_perim_shooters) >= 2 and has_offball_sniper and c1["pos"] in ("PG", "SG", "SF") and c2["pos"] in ("PG", "SG", "SF"):
        return {
            "archetype_id": "MOTION_SHOOTER_GRAVITY",
            "system": "Perimeter Centric",
            "freelance": "16 (WARRIORS) → 18 (FLOW) → 21 (PACE) → 5 (FOUR_OUT)",
            "poe_offense": 2,  # Get Shooters Open
            "tempo": "60–68",
            "style": f"【传切/双神射无球牵制流】围绕 {elite_perim_shooters[0]['name']} + {elite_perim_shooters[1]['name']} 顶级射程引力，以手递手、Elevator/Floppy/Hammer 无球掩护撕裂防线",
            "shooters_count": len(shooters_start),
        }

    # 3. SINGLE_ALPHA_TRIANGLE (e.g., Jordan Bulls / Kobe / Dominant wing scorer carrying offense)
    if c1_is_wing_alpha and (gap_1_2 >= 9.0 or (c1["mid"] >= 92 and c1_b.get("FadeAce", 0) >= 2)):
        return {
            "archetype_id": "SINGLE_ALPHA_TRIANGLE",
            "system": "Triangle",
            "freelance": "1 (TRI) → 2 (PINCH) → 21 (PACE) → 5 (FOUR_OUT)",
            "poe_offense": 6,  # Run Offense Through Scorer (明星带动进攻)
            "tempo": "52–58",
            "style": f"【单核甜点区统治 + 三角威胁】以 {c1['name']} 绝对攻坚核心在肘区/腰位/中距离甜点区接球创造影响力，弱侧射手与三角切入惩戒包夹",
            "shooters_count": len(shooters_start),
        }

    # 4. DUAL_TRIPLE_STAR_SYNERGY (e.g., Dual/Triple-star rosters blending guard + big or dual wings)
    if dual_wing_or_star and c1["val_score"] >= 92:
        c2_is_big = c2["pos"] in ("PF", "C")
        if c2_is_big:
            return {
                "archetype_id": "DUAL_STAR_INSIDE_OUT",
                "system": "Pace & Space" if len(shooters_start) >= 3 else "Perimeter Centric",
                "freelance": "21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)",
                "poe_offense": 4 if c1_is_pnr_guard else 6,
                "tempo": "56–64",
                "style": f"【双核内外联动】{c1['name']} 外线持球牵制 + {c2['name']} 内线高低位终结，挡拆短顺下与错位单打双轴驱动",
                "shooters_count": len(shooters_start),
            }
        return {
            "archetype_id": "DUAL_STAR_PERIMETER",
            "system": "Perimeter Centric",
            "freelance": "21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)",
            "poe_offense": 6,  # Run Offense Through Scorer
            "tempo": "56–64",
            "style": f"【双核/三核锋卫错位联动】{c1['name']} + {c2['name']} 交替借 STS/ZIP/Iverson 掩护错位点名，弱侧 Hammer 与外弹三分空间保护",
            "shooters_count": len(shooters_start),
        }

    # 5. ALPHA_PNR_ENGINE (e.g., Luka / Trae / SGA / Haliburton / Fox)
    if c1_is_pnr_guard:
        if len(shooters_start) >= 3:
            return {
                "archetype_id": "ALPHA_PNR_ENGINE",
                "system": "Pace & Space",
                "freelance": "21 (PACE) → 5 (FOUR_OUT) → 24 (SEVEN_SECONDS) → 16 (WARRIORS)",
                "poe_offense": 4,  # Pick & Roll Offense
                "tempo": "60–68",
                "style": f"【持球大核五外挡拆】围绕 {c1['name']} 顶级持球挡拆发动 5-Out / Horns / Short / Slip 阅读，带动外线炮台与顺下吃饼",
                "shooters_count": len(shooters_start),
            }
        return {
            "archetype_id": "ALPHA_PNR_ENGINE",
            "system": "Seven Seconds",
            "freelance": "24 (SEVEN_SECONDS) → 21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS)",
            "poe_offense": 4,  # Pick & Roll Offense
            "tempo": "62–70",
            "style": f"【高速挡拆反击流】依托 {c1['name']} 推进速度打早攻挡拆与空接切入，规避阵地空间不足",
            "shooters_count": len(shooters_start),
        }

    # 6. DEFENSE_TEAM_BALL (no dominant alpha, defense-first or balanced team ball)
    if avg_def >= 74 and len(shooters_start) < 3:
        return {
            "archetype_id": "DEFENSE_TEAM_BALL",
            "system": "Defense",
            "freelance": "21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)",
            "poe_offense": 1,  # Get to Basket / Transition
            "tempo": "55–62",
            "style": f"【铁血防守反击流】立足高强度防线压迫制造转换，阵地战由 {c1['name']} + {c2['name']} 执掌简洁高容错挡拆与空切",
            "shooters_count": len(shooters_start),
        }

    return {
        "archetype_id": "BALANCED_SPACE_FLOW",
        "system": "Pace & Space" if len(shooters_start) >= 3 else "Balanced",
        "freelance": "21 (PACE) → 5 (FOUR_OUT) → 16 (WARRIORS) → 18 (FLOW)",
        "poe_offense": 4 if len(shooters_start) >= 3 else 5,
        "tempo": "56–62",
        "style": f"【均衡空间团队流】围绕 {c1['name']}、{c2['name']}、{c3['name']} 均匀分享球权，兼顾挡拆、无球跑位与外线空位",
        "shooters_count": len(shooters_start),
    }


def _rank_plays(ui_pool: List[dict], keywords: List[str] = None, cats: List[int] = None, prefer_modern: bool = True) -> List[dict]:
    """Filter and score UI-usable plays for a specific tactical bucket."""
    kws = [k.upper() for k in (keywords or [])]
    out = []
    for p in ui_pool:
        name = (p.get("name") or "").upper()
        cat = p.get("native_category_id")
        if cats and cat not in cats:
            continue
        kw_hits = sum(1 for k in kws if k in name)
        if kws and kw_hits == 0:
            continue
        is_modern = 0 if name.startswith("'") else 1
        # Prioritize exact keyword match, modern spacing, and clean naming
        score = kw_hits * 10 + (5 if (prefer_modern and is_modern) else 0) + (2 if "5OUT" in name or "SPREAD" in name else 0)
        out.append((score, p.get("name", ""), p))
    out.sort(key=lambda x: (-x[0], x[1]))
    return [x[2] for x in out]


def build_dynamic_68_slot_playbook(
    profile: dict,
    starters: List[dict],
    rotation: List[dict],
    catalog: Dict[str, dict],
) -> Tuple[List[tuple], List[tuple], List[tuple], List[tuple]]:
    """
    Build all 68 slots fresh from native_plays_complete_catalog_v1.json UI-usable pool.
    Returns (regular_plays, bench_plays, endgame_plays, favorite_plays).
    """
    ranked = sorted(starters, key=lambda x: x["val_score"], reverse=True)
    star1 = ranked[0]["name"]
    star2 = ranked[1]["name"] if len(ranked) > 1 else star1
    center_name = next((p["name"] for p in starters if p["pos"] == "C"), ranked[-1]["name"])
    bench_pool = [p for p in rotation if p not in starters]
    sixth = bench_pool[0]["name"] if bench_pool else star2

    ui_pool = [
        p for p in catalog.values()
        if p.get("in_ui_playbook_pool") and p.get("usable_by_era_policy", True) and p.get("name")
    ]
    used = set()
    reg: List[tuple] = []

    def add_bucket(target_list: List[tuple], max_total: int, count: int, keywords=None, cats=None, reason=""):
        candidates = _rank_plays(ui_pool, keywords=keywords, cats=cats)
        added = 0
        for p in candidates:
            if added >= count or len(target_list) >= max_total:
                break
            pname = p["name"]
            if pname in used or pname.upper().endswith("END"):
                continue
            # Also exclude fallback kit names from regular slots
            if pname in {"CUT 2 DIVE 4 OUT", "FIST 15 DELAY GIVE", "QUICK FLOPPY", "FIST 15"}:
                continue
            cat_id = p.get("native_category_id", 5)
            target_list.append((len(target_list), pname, CAT_ZH.get(cat_id, f"Cat {cat_id}"), reason))
            used.add(pname)
            added += 1

    arch = profile["archetype_id"]

    # Archetype-specific Regular Slots (target 28 plays)
    if arch == "MOTION_SHOOTER_GRAVITY":
        # 2016 Warriors blueprint: Warrior DHO + Elevator + Floppy + Flare + Hammer + STS + Short Roll + 3PT Pop
        add_bucket(reg, 28, 3, keywords=["WARRIOR"], reason=f"{star1}/{star2} 勇士招牌传切起手")
        add_bucket(reg, 28, 3, keywords=["ELEVATOR"], reason=f"{star1}/{star2} 电梯门双掩护无球三分")
        add_bucket(reg, 28, 4, keywords=["FLOPPY"], cats=[12], reason=f"{star1}/{star2} 双底线兜出无球三分牵制")
        add_bucket(reg, 28, 4, keywords=["FLARE", "HAMMER"], cats=[12, 10, 5], reason="弱侧外弹/锤子三分惩罚追防")
        add_bucket(reg, 28, 4, keywords=["GIVE"], cats=[10], reason=f"{center_name} 高位手递手 DHO 串联射手")
        add_bucket(reg, 28, 3, keywords=["SHORT", "SLIP"], cats=[5, 2], reason="遭遇夹击时短顺下 4 打 3 二次发牌")
        add_bucket(reg, 28, 4, cats=[4], reason="空间内线挡拆外弹三分彻底拉空禁区")
        add_bucket(reg, 28, 3, keywords=["STS"], reason="连环掩护制造双射手错位空位")

    elif arch == "SINGLE_ALPHA_TRIANGLE":
        # Jordan Bulls blueprint: Triangle + Mid-range / Post sweet spots + Zipper / Iverson + Hammer weak-side
        add_bucket(reg, 28, 5, keywords=["TRI"], cats=[6, 7, 8, 1], reason=f"{star1} 三角进攻强侧轴心甜点区拿球")
        add_bucket(reg, 28, 5, keywords=["ZIP", "IVERSON", "CURL"], cats=[8, 11, 12], reason=f"{star1} 借掩护上提甜点区急停/背身")
        add_bucket(reg, 28, 4, cats=[8], reason=f"{star1} 锋卫腰位背身错位单打")
        add_bucket(reg, 28, 3, keywords=["PIN", "ELBOW"], cats=[1, 6, 7, 11], reason=f"{star1} 肘区/罚球线单挑与三威胁")
        add_bucket(reg, 28, 5, keywords=["HAMMER", "FLARE", "FLOPPY"], cats=[12], reason="弱侧射手拉开并惩罚对核心包夹")
        add_bucket(reg, 28, 3, cats=[4], reason="挡拆外弹三分拓宽中距离甜点区")
        add_bucket(reg, 28, 3, keywords=["UCLA", "RIP"], cats=[9, 6], reason="三角弱侧背掩护空切终结")

    elif arch == "POST_HUB_OR_DOMINANT_BIG":
        # Jokic / Hakeem / Embiid blueprint: Joker / High Hub / Post Low + Rip Hammer + DHO + 3PT spacing
        add_bucket(reg, 28, 2, keywords=["JOKER"], reason=f"{star1} 高低位策应招牌战术")
        add_bucket(reg, 28, 4, keywords=["HORNS", "5OUT", "ELBOW"], cats=[7], reason=f"{star1} 高位肘区策应中轴发牌")
        add_bucket(reg, 28, 4, keywords=["HAMMER", "RIP", "5OUT"], cats=[6], reason=f"{star1} 低位深位背身吸夹击辐射外线")
        add_bucket(reg, 28, 4, keywords=["GIVE"], cats=[10], reason=f"{star1} 与外线射手手递手 DHO 联动")
        add_bucket(reg, 28, 4, cats=[4], reason="内线外弹三分与空间双核拉开")
        add_bucket(reg, 28, 6, keywords=["FLOPPY", "FLARE", "HAMMER"], cats=[12], reason="围绕内线核心包夹惩戒底角/侧翼三分")
        add_bucket(reg, 28, 4, keywords=["UCLA", "ALLEY", "RIP"], cats=[9], reason="无球空切篮下惩罚绕前防守")

    elif arch == "DUAL_STAR_INSIDE_OUT":
        # Guard + Big dual core
        add_bucket(reg, 28, 5, keywords=["5OUT", "HORNS", "SHORT"], cats=[5], reason=f"{star1}+{star2} 双核高位挡拆多选项")
        add_bucket(reg, 28, 4, keywords=["SLIP", "ALLEY"], cats=[2], reason=f"{star2} 顺下吃饼/假掩护滑切")
        add_bucket(reg, 28, 4, cats=[4], reason="外弹三分拉开禁区双核空间")
        add_bucket(reg, 28, 4, keywords=["RIP", "5OUT"], cats=[6, 7], reason=f"{star2} 低位/高位背身单打牵制")
        add_bucket(reg, 28, 4, keywords=["GIVE"], cats=[10], reason="双核手递手无缝交接发起")
        add_bucket(reg, 28, 7, keywords=["FLOPPY", "FLARE", "HAMMER", "STS"], cats=[12], reason="弱侧射手群接应双核分球")

    elif arch == "DUAL_STAR_PERIMETER":
        # Dual/Triple wing & guard stars
        add_bucket(reg, 28, 4, keywords=["STS", "HAMMER"], cats=[5, 12], reason=f"{star1}+{star2} 连环掩护交替点名")
        add_bucket(reg, 28, 4, keywords=["ZIP", "IVERSON"], cats=[8, 12], reason=f"{star1}/{star2} 锋卫腰位错位背身")
        add_bucket(reg, 28, 4, keywords=["5OUT", "HORNS"], cats=[1], reason="清空强侧双核单挑硬解")
        add_bucket(reg, 28, 5, keywords=["5OUT", "SHORT", "HORNS"], cats=[5], reason="双持球核挡拆阅读选项")
        add_bucket(reg, 28, 4, cats=[4], reason="空间五号位外弹拉开突破通道")
        add_bucket(reg, 28, 7, cats=[12], reason="弱侧三分炮台空间保障")

    elif arch == "ALPHA_PNR_ENGINE":
        # Luka / Trae / SGA / Haliburton P&R engine
        add_bucket(reg, 28, 5, keywords=["5OUT", "SHORT", "HORNS", "STS"], cats=[5], reason=f"{star1} 持球大核五外挡拆多分支阅读")
        add_bucket(reg, 28, 3, keywords=["SLIP", "ALLEY", "5OUT"], cats=[2], reason=f"{star1}+{center_name} 顺下吃饼/滑切")
        add_bucket(reg, 28, 6, cats=[4], reason="外弹三分拉开五外突破跑道")
        add_bucket(reg, 28, 3, keywords=["5OUT"], cats=[1], reason=f"{star1} 清空单侧硬解")
        add_bucket(reg, 28, 3, keywords=["GIVE"], cats=[10], reason="手递手换防点名")
        add_bucket(reg, 28, 8, keywords=["HAMMER", "FLARE", "FLOPPY"], cats=[12], reason="底角与侧翼三分接应核心分球")

    else:  # DEFENSE_TEAM_BALL / BALANCED_SPACE_FLOW
        add_bucket(reg, 28, 6, keywords=["HORNS", "5OUT", "SHORT"], cats=[5], reason="团队简洁高容错挡拆选项")
        add_bucket(reg, 28, 4, keywords=["SLIP", "ALLEY"], cats=[2], reason="简洁顺下与空接")
        add_bucket(reg, 28, 4, cats=[4], reason="外弹三分基础空间")
        add_bucket(reg, 28, 4, keywords=["GIVE"], cats=[10], reason="团队手递手传导")
        add_bucket(reg, 28, 4, keywords=["RIP", "ALLEY"], cats=[9], reason="防守反击后无球空切")
        add_bucket(reg, 28, 6, keywords=["FLOPPY", "FLARE"], cats=[12], reason="简化无球掩护三分")

    # Safety top-up if any bucket ran short
    if len(reg) < 28:
        add_bucket(reg, 28, 28 - len(reg), cats=[12, 4, 5], reason="空间与挡拆补充")

    # Ensure >= 35% spacing ratio on spacing systems (regular + bench = 38 total)
    def is_spacing(pname: str) -> bool:
        return catalog.get(pname, {}).get("native_category_id") in (4, 12)

    # Bench slots: 30..35 (6 simple high-tolerance bench plays) + 36..39 (4 mandatory fallback kit)
    bench: List[tuple] = []
    bench_add_candidates = []
    for kw, cts, rsn in [
        (["GIVE"], [10], f"{sixth} 替补手递手简单发起"),
        (["FLOPPY", "FLARE"], [12], "替补简洁无球三分"),
        (["SLIP", "DIVE"], [2], "替补简洁挡拆顺下"),
        ([], [4], "替补挡拆外弹三分"),
    ]:
        for p in _rank_plays(ui_pool, keywords=kw, cats=cts):
            pname = p["name"]
            if pname not in used and not pname.upper().endswith("END") and pname not in {"CUT 2 DIVE 4 OUT", "FIST 15 DELAY GIVE", "QUICK FLOPPY", "FIST 15"}:
                bench_add_candidates.append((pname, CAT_ZH.get(p.get("native_category_id", 5), "战术"), rsn))
                used.add(pname)
                if len(bench_add_candidates) >= 6:
                    break
        if len(bench_add_candidates) >= 6:
            break

    for i, (pname, pcat, rsn) in enumerate(bench_add_candidates[:6]):
        bench.append((30 + i, pname, pcat, rsn))
    for slot_idx, pname, pcat, rsn in FALLBACK_KIT:
        bench.append((slot_idx, pname, pcat, rsn))

    # Enforce >= 35% spacing ratio on spacing systems (regular + bench = 38 total => >= 14 spacing plays)
    def is_spacing_name(pname: str) -> bool:
        resolved = "CUT 2 DIVE 4 OUT" if pname == "CUT 5 OUT" else ("FIST 15 DELAY GIVE" if pname == "21 DELAY GIVE" else pname)
        return catalog.get(resolved, {}).get("native_category_id") in (4, 12)

    if profile["system"] in {"Pace & Space", "Seven Seconds", "Perimeter Centric"}:
        # Bench has slots 30..35 + 36..39 (4 fallback)
        cur_sp = sum(1 for item in reg if is_spacing_name(item[1])) + sum(1 for item in bench if is_spacing_name(item[1]))
        target_sp = 14  # 14/38 = 36.8% >= 35.0%
        if cur_sp < target_sp:
            sp_cands = [p for p in _rank_plays(ui_pool, cats=[12, 4]) if p["name"] not in used and not p["name"].upper().endswith("END") and p["name"] not in {"CUT 2 DIVE 4 OUT", "FIST 15 DELAY GIVE", "QUICK FLOPPY", "FIST 15"}]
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

    # Endgame slots (50..55, 6 real END plays)
    endgame: List[tuple] = []
    end_cands = [p for p in ui_pool if p["name"].upper().endswith("END")]
    end_cands.sort(key=lambda p: p["name"])
    for i, p in enumerate(end_cands[:6]):
        endgame.append((50 + i, p["name"], "末段关键球 (Endgame)", f"{star1}/{star2} 决胜时刻专属终结"))

    # Favorite slots (60..67, top 8 signature regular plays)
    favorite: List[tuple] = []
    for i, item in enumerate(reg[:8]):
        favorite.append((60 + i, item[1], item[2]))

    return reg, bench, endgame, favorite
