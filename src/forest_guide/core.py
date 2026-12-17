"""Forest Guide core: deterministic, offline, educational guidance.

All outputs are stable identifiers (step/risk/checklist ids) plus numbers,
so the web page and CLI can localize them in English, Portuguese and Spanish.
This is educational orientation only: it does not replace a licensed
forester, official agencies or environmental licensing.
"""
from __future__ import annotations

import math

VERSION = "1.0.0"
AGENT = "ara1006"
PORT = 10060

GOALS = ("management", "planting", "pruning", "restoration")
SOILS = ("sandy", "loam", "clay", "rocky")
WATERS = ("dry", "seasonal", "abundant")
CLIMATES = ("tropical", "temperate", "arid", "montane")

# Planting grid (row_m, plant_m) per goal.
SPACING = {
    "management": (5.0, 5.0),    # enrichment / replacement planting
    "planting": (3.0, 3.0),      # new stand
    "pruning": (4.0, 4.0),       # gap filling after pruning
    "restoration": (3.0, 2.0),   # denser native recovery
}

# Ordered decision trail per goal: (step_id, phase, base_effort_days_per_ha)
TRAILS = {
    "management": [
        ("survey_stand", "diagnose", 0.6),
        ("soil_test", "diagnose", 0.3),
        ("licensing_check", "plan", 0.2),
        ("thin_selectively", "act", 2.4),
        ("protect_regeneration", "act", 1.0),
        ("monitor_growth", "monitor", 0.5),
    ],
    "planting": [
        ("survey_stand", "diagnose", 0.5),
        ("soil_test", "diagnose", 0.3),
        ("species_choice", "plan", 0.4),
        ("licensing_check", "plan", 0.2),
        ("site_prep", "act", 1.8),
        ("plant_in_window", "act", 3.0),
        ("water_first_season", "act", 1.2),
        ("monitor_growth", "monitor", 0.5),
    ],
    "pruning": [
        ("survey_stand", "diagnose", 0.5),
        ("mark_branches", "plan", 0.6),
        ("licensing_check", "plan", 0.2),
        ("prune_clean_cuts", "act", 2.0),
        ("treat_wounds_watch", "monitor", 0.4),
        ("monitor_growth", "monitor", 0.4),
    ],
    "restoration": [
        ("survey_stand", "diagnose", 0.7),
        ("soil_test", "diagnose", 0.3),
        ("species_choice", "plan", 0.6),
        ("licensing_check", "plan", 0.2),
        ("remove_invasives", "act", 2.2),
        ("site_prep", "act", 1.5),
        ("plant_in_window", "act", 3.2),
        ("protect_regeneration", "act", 1.0),
        ("monitor_growth", "monitor", 0.6),
    ],
}

CHECKLISTS = {
    "management": ["inventory_done", "permits_checked", "tools_ready",
                   "safety_gear", "regeneration_mapped", "review_date_set"],
    "planting": ["soil_result", "seedlings_reserved", "permits_checked",
                 "water_source", "tools_ready", "safety_gear", "review_date_set"],
    "pruning": ["branches_marked", "permits_checked", "tools_sharp_clean",
                "safety_gear", "waste_plan", "review_date_set"],
    "restoration": ["baseline_photos", "soil_result", "native_seedlings",
                    "permits_checked", "invasives_mapped", "water_source",
                    "safety_gear", "review_date_set"],
}

# Seasonal workload intensity (1..5) per goal: spring, summer, autumn, winter.
SEASONAL = {
    "management": [3, 2, 4, 3],
    "planting": [5, 3, 4, 1],
    "pruning": [2, 1, 4, 5],
    "restoration": [5, 3, 4, 2],
}
SEASON_ACTIONS = {
    "management": ["measure_growth", "fire_watch", "thin_selectively", "plan_next_year"],
    "planting": ["plant_in_window", "water_first_season", "replace_losses", "order_seedlings"],
    "pruning": ["inspect_canopy", "avoid_nesting", "prune_clean_cuts", "prune_clean_cuts"],
    "restoration": ["plant_in_window", "water_first_season", "remove_invasives", "order_seedlings"],
}


def _num(data, key, default, lo, hi):
    v = data.get(key, default)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError(f"{key} must be a number")
    if not (lo <= float(v) <= hi):
        raise ValueError(f"{key} must be between {lo} and {hi}")
    return float(v)


def _choice(data, key, options, default):
    v = data.get(key, default)
    if v not in options:
        raise ValueError(f"{key} must be one of {', '.join(options)}")
    return v


def guide(data):
    """Build a step-by-step forest decision trail from a plain dict."""
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    goal = _choice(data, "goal", GOALS, "restoration")
    soil = _choice(data, "soil", SOILS, "loam")
    water = _choice(data, "water", WATERS, "seasonal")
    climate = _choice(data, "climate", CLIMATES, "tropical")
    area = _num(data, "area_ha", 1.0, 0.01, 100000)
    slope = _num(data, "slope_pct", 10, 0, 100)
    canopy = _num(data, "canopy_pct", 40, 0, 100)
    native_only = bool(data.get("native_only", True))

    row_m, plant_m = SPACING[goal]
    # Dry/sandy ground needs wider spacing to cut competition for water.
    if water == "dry" or soil == "sandy":
        row_m += 0.5
        plant_m += 0.5
    density = round(10000 / (row_m * plant_m))
    buffer_pct = 10
    if water == "dry":
        buffer_pct += 10
    if soil in ("sandy", "rocky"):
        buffer_pct += 5
    if climate == "arid":
        buffer_pct += 5
    seedlings = math.ceil(area * density * (1 + buffer_pct / 100))
    # Pruning/management only fill gaps, roughly the open-canopy share.
    if goal in ("management", "pruning"):
        seedlings = math.ceil(seedlings * max(0.05, (100 - canopy) / 100))

    risks = []
    if slope >= 30:
        risks.append({"id": "erosion_steep", "level": "high"})
    elif slope >= 15:
        risks.append({"id": "erosion_moderate", "level": "medium"})
    if water == "dry" and soil == "sandy":
        risks.append({"id": "drought_sandy", "level": "high"})
    elif water == "dry":
        risks.append({"id": "drought", "level": "medium"})
    if soil == "clay" and water == "abundant":
        risks.append({"id": "waterlogging_clay", "level": "medium"})
    if soil == "rocky":
        risks.append({"id": "shallow_roots", "level": "medium"})
    if climate == "arid":
        risks.append({"id": "heat_stress", "level": "medium"})
    if canopy < 15 and goal == "restoration":
        risks.append({"id": "exposed_soil", "level": "high"})
    if goal == "pruning" and climate in ("tropical", "temperate"):
        risks.append({"id": "nesting_season", "level": "low"})
    if not risks:
        risks.append({"id": "routine_watch", "level": "low"})

    score = 78
    score -= {"sandy": 6, "loam": 0, "clay": 3, "rocky": 8}[soil]
    score -= {"dry": 10, "seasonal": 2, "abundant": 0}[water]
    score -= {"tropical": 0, "temperate": 0, "arid": 8, "montane": 4}[climate]
    score -= 10 if slope >= 30 else 4 if slope >= 15 else 0
    score += 4 if native_only else 0
    score = max(5, min(98, score))

    steps = []
    for i, (sid, phase, effort) in enumerate(TRAILS[goal], 1):
        days = round(max(0.5, effort * area), 1)
        steps.append({"order": i, "id": sid, "phase": phase,
                      "effort_days": days})
    total_days = round(sum(s["effort_days"] for s in steps), 1)

    seasons = ["spring", "summer", "autumn", "winter"]
    calendar = [{"season": s, "action": a, "intensity": n}
                for s, a, n in zip(seasons, SEASON_ACTIONS[goal],
                                   SEASONAL[goal])]

    recommendations = []
    if native_only:
        recommendations.append("prefer_native_species")
    if water == "dry":
        recommendations.append("mulch_and_shade")
    if slope >= 15:
        recommendations.append("plant_on_contour")
    if soil == "clay":
        recommendations.append("avoid_compaction")
    if goal == "restoration":
        recommendations.append("keep_deadwood")
    if goal == "pruning":
        recommendations.append("never_top_trees")
    recommendations.append("photograph_baseline")

    return {
        "agent": AGENT,
        "goal": goal, "soil": soil, "water": water, "climate": climate,
        "area_ha": area, "slope_pct": slope, "canopy_pct": canopy,
        "native_only": native_only,
        "readiness_score": score,
        "spacing_m": {"row": row_m, "plant": plant_m},
        "density_per_ha": density,
        "seedling_buffer_pct": buffer_pct,
        "seedlings_estimate": seedlings,
        "trail": steps,
        "total_effort_days": total_days,
        "checklist": CHECKLISTS[goal],
        "seasonal_calendar": calendar,
        "risks": risks,
        "recommendations": recommendations,
        "disclaimer_id": "educational_only",
    }


DEMO_INPUT = {
    "goal": "restoration", "area_ha": 2.4, "soil": "loam",
    "water": "seasonal", "climate": "tropical", "slope_pct": 12,
    "canopy_pct": 35, "native_only": True,
}


def demo():
    return {"input": DEMO_INPUT, "result": guide(DEMO_INPUT)}


def grafico_svg():
    """Deterministic SVG: seedling density per hectare for each goal."""
    bars = []
    for goal in GOALS:
        r = guide({"goal": goal, "area_ha": 1, "soil": "loam",
                   "water": "seasonal", "climate": "temperate"})
        bars.append((goal, r["density_per_ha"]))
    w, h, base, top = 720, 420, 350, 70
    peak = max(v for _, v in bars)
    colors = {"management": "#7ba05b", "planting": "#a8c686",
              "pruning": "#d9c9a3", "restoration": "#5d8a4a"}
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img">',
        f'<rect width="{w}" height="{h}" fill="#10150e"/>',
        '<text x="36" y="42" font-family="Georgia,serif" font-size="24" '
        'fill="#f2e8d5">Seedlings per hectare by goal</text>',
        '<text x="36" y="64" font-family="monospace" font-size="12" '
        'fill="#9db38a">ara1006 Forest Guide - deterministic demo spacing</text>',
    ]
    bw, gap, x0 = 120, 40, 56
    for i, (goal, val) in enumerate(bars):
        bh = round((base - top) * val / peak)
        x = x0 + i * (bw + gap)
        y = base - bh
        out.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" '
                   f'rx="10" fill="{colors[goal]}"/>')
        out.append(f'<text x="{x + bw // 2}" y="{y - 10}" text-anchor="middle" '
                   f'font-family="monospace" font-size="16" fill="#f2e8d5">{val}</text>')
        out.append(f'<text x="{x + bw // 2}" y="{base + 26}" text-anchor="middle" '
                   f'font-family="monospace" font-size="13" fill="#cfe0b8">{goal}</text>')
    out.append(f'<line x1="36" y1="{base}" x2="{w - 36}" y2="{base}" '
               'stroke="#3d4a33" stroke-width="2"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
