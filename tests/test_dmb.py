import unittest

from src.dmb import calculate_dmb


class TestDmb(unittest.TestCase):
    def test_low_carb_dry_food(self) -> None:
        res = calculate_dmb(protein=44.0, fat=20.0, fiber=1.8, ash=8.5, moisture=8.0)
        self.assertEqual(res["dry_matter_pct"], 92.0)
        self.assertLess(float(res["dmb_carbs_pct"]), 22.0)
        self.assertEqual(res["tier"], "low_carb")

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            calculate_dmb(protein=70.0, fat=40.0)


if __name__ == "__main__":
    unittest.main()
