import unittest

from src.guardrails import (
    AFFILIATE_WEIGHT,
    OFFICIAL_DISCLAIMER_ART35,
    POST_VISIT_NO_MED_PARSE_NOTICE,
    contains_microchip_number,
    detect_blocked_medical_terms,
)
from src.recommender import filter_and_rank_reference


class TestGuardrailsAndRecommender(unittest.TestCase):
    def test_microchip_detection_preserves_leading_zero_cases(self) -> None:
        self.assertTrue(contains_microchip_number("090012345678901"))
        self.assertTrue(contains_microchip_number({"nested": {"chip": "000123456789012"}}))
        self.assertFalse(contains_microchip_number("毛站長 2026-12-13"))

    def test_medical_blocklist_and_disclaimer(self) -> None:
        self.assertEqual(AFFILIATE_WEIGHT, 0)
        self.assertIn("本作品提供之資訊僅供輔助參考", OFFICIAL_DISCLAIMER_ART35)
        self.assertIn("刻意不做藥袋", POST_VISIT_NO_MED_PARSE_NOTICE)
        self.assertEqual(detect_blocked_medical_terms("請勿自行停藥或確診為腎衰"), ["確診", "自行停藥"])

    def test_prescription_excluded_and_zero_affiliate_weight(self) -> None:
        sample = [
            {"id": "rx-1", "category": "food", "prescription": True, "score": 0.99},
            {"id": "kitten-1", "category": "food", "prescription": False, "life_stage": "kitten", "score": 0.95},
            {"id": "fat-1", "category": "food", "prescription": False, "crude_fat_pct": 22, "score": 0.92},
            {"id": "gentle-1", "category": "food", "prescription": False, "crude_fat_pct": 14, "score": 0.89},
        ]
        res = filter_and_rank_reference(sample, category="food", age_band="senior_7_10", gi_sensitive=True)
        self.assertEqual(res["commission_weight"], 0)
        self.assertEqual([r["id"] for r in res["recommendations"]], ["gentle-1"])
        self.assertEqual(len(res["exclusions"]), 3)


if __name__ == "__main__":
    unittest.main()
