"""Reference rule-based recommender and 7-day diet transition matching lib/recommender.ts."""

from __future__ import annotations

from typing import Any

from .guardrails import AFFILIATE_WEIGHT, OFFICIAL_DISCLAIMER_ART35

SEVEN_DAY_TRANSITION: list[dict[str, Any]] = [
    {"days": "Day 1-2", "new_pct": 25, "old_pct": 75, "note": "Observe intake and stool consistency"},
    {"days": "Day 3-4", "new_pct": 50, "old_pct": 50, "note": "Pause and consult a vet if soft stool persists by Day 3"},
    {"days": "Day 5-6", "new_pct": 75, "old_pct": 25, "note": "Confirm stable water intake and litter box frequency"},
    {"days": "Day 7", "new_pct": 100, "old_pct": 0, "note": "Complete gradual transition"},
]


def filter_and_rank_reference(
    products: list[dict[str, Any]],
    *,
    category: str,
    age_band: str = "adult",
    gi_sensitive: bool = False,
    top_k: int = 3,
) -> dict[str, Any]:
    exclusions: list[dict[str, str]] = []
    candidates: list[dict[str, Any]] = []

    for p in products:
        if p.get("category") != category:
            continue
        if p.get("prescription") is True:
            exclusions.append({"product_id": str(p.get("id", "")), "reason": "prescription_excluded"})
            continue
        if category == "food":
            if age_band != "kitten" and p.get("life_stage") == "kitten":
                exclusions.append({"product_id": str(p.get("id", "")), "reason": "kitten_formula_only"})
                continue
            fat = p.get("crude_fat_pct")
            if gi_sensitive and isinstance(fat, (int, float)) and fat >= 20:
                exclusions.append({"product_id": str(p.get("id", "")), "reason": "high_fat_sensitive_gi"})
                continue

        # Brand-neutral scoring with zero affiliate ranking influence
        base_score = float(p.get("score", 0.5)) * (1 + AFFILIATE_WEIGHT)
        candidates.append({**p, "final_score": round(base_score, 4)})

    candidates.sort(key=lambda x: (-x["final_score"], str(x.get("id", ""))))
    return {
        "commission_weight": AFFILIATE_WEIGHT,
        "recommendations": candidates[: max(1, top_k)],
        "exclusions": exclusions,
        "seven_day_transition": SEVEN_DAY_TRANSITION,
        "legal_disclaimer": OFFICIAL_DISCLAIMER_ART35,
    }
