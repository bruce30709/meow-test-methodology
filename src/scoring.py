"""Bayesian smoothing (C=10) and category weights matching lib/scoring.ts."""

from __future__ import annotations

import math

BAYESIAN_C = 10

CATEGORY_WEIGHTS: dict[str, dict[str, float]] = {
    "food": {"repurchase": 0.45, "palatability": 0.40, "daily_cost": 0.15},
    "litter": {
        "repurchase": 0.25,
        "low_dust": 0.20,
        "odor": 0.20,
        "clump": 0.15,
        "daily_cost": 0.15,
        "accept": 0.05,
    },
    "wet": {"repurchase": 0.35, "palatability": 0.30, "daily_cost": 0.20, "gum_free": 0.15},
    "treat": {"repurchase": 0.35, "palatability": 0.30, "daily_cost": 0.20, "gum_free": 0.15},
}


def bayesian_smooth(avg: float | None, weight: float, prior: float, c: int = BAYESIAN_C) -> float | None:
    if avg is None or weight <= 0:
        return None
    return (c * prior + avg * weight) / (c + weight)


def cost_advantage(min_unit_cost: float | None, unit_cost: float | None) -> float:
    if min_unit_cost is None or unit_cost is None or unit_cost <= 0 or min_unit_cost <= 0:
        return 0.6
    return min(1.0, math.sqrt(min_unit_cost / unit_cost))


def dry_food_score(
    repurchase_rate: float | None,
    n_households: float,
    prior_repurchase: float,
    palatability: float | None,
    unit_cost: float | None,
    min_unit_cost: float | None,
) -> float:
    rep_b = bayesian_smooth(repurchase_rate, n_households, prior_repurchase) or 0.0
    pal = palatability if palatability is not None else 0.85
    cost_adv = cost_advantage(min_unit_cost, unit_cost)
    w = CATEGORY_WEIGHTS["food"]
    return w["repurchase"] * rep_b + w["palatability"] * pal + w["daily_cost"] * cost_adv
