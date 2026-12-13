import unittest

from src.scoring import CATEGORY_WEIGHTS, bayesian_smooth, dry_food_score


class TestScoring(unittest.TestCase):
    def test_dry_food_weights_sum_to_one(self) -> None:
        self.assertAlmostEqual(sum(CATEGORY_WEIGHTS["food"].values()), 1.0)
        self.assertAlmostEqual(CATEGORY_WEIGHTS["food"]["repurchase"], 0.45)
        self.assertAlmostEqual(CATEGORY_WEIGHTS["food"]["palatability"], 0.40)
        self.assertAlmostEqual(CATEGORY_WEIGHTS["food"]["daily_cost"], 0.15)

    def test_bayesian_smoothing_pulls_small_sample_toward_prior(self) -> None:
        smoothed = bayesian_smooth(1.0, weight=2.0, prior=0.8)
        self.assertIsNotNone(smoothed)
        assert smoothed is not None
        self.assertAlmostEqual(smoothed, (10 * 0.8 + 1.0 * 2.0) / 12.0)

    def test_dry_food_score_range(self) -> None:
        score = dry_food_score(0.9, 5000, 0.85, 0.94, 30.0, 20.0)
        self.assertGreater(score, 0.8)
        self.assertLessEqual(score, 1.0)


if __name__ == "__main__":
    unittest.main()
