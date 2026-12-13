"""Dry Matter Basis (DMB%) nutrition conversion matching meowtestlab.com."""

from __future__ import annotations


def calculate_dmb(
    protein: float,
    fat: float,
    fiber: float = 3.5,
    ash: float = 8.0,
    moisture: float = 10.0,
) -> dict[str, float | str]:
    if any(v < 0 or v > 100 for v in (protein, fat, fiber, ash, moisture)):
        raise ValueError("All nutrient percentages must be between 0 and 100.")
    if moisture >= 95:
        raise ValueError("Moisture must be below 95%.")
    if protein + fat > 100:
        raise ValueError("Protein + fat cannot exceed 100%.")

    dry_matter = 100.0 - moisture
    nfe = max(0.0, 100.0 - protein - fat - fiber - ash - moisture)
    dmb_carbs = round((nfe / dry_matter) * 100.0, 1)
    dmb_protein = round((protein / dry_matter) * 100.0, 1)
    dmb_fat = round((fat / dry_matter) * 100.0, 1)

    if dmb_carbs <= 22.0:
        tier = "low_carb"
    elif dmb_carbs <= 33.0:
        tier = "moderate_carb"
    else:
        tier = "higher_carb"

    return {
        "dry_matter_pct": round(dry_matter, 1),
        "nfe_as_fed_pct": round(nfe, 1),
        "dmb_carbs_pct": dmb_carbs,
        "dmb_protein_pct": dmb_protein,
        "dmb_fat_pct": dmb_fat,
        "tier": tier,
    }
