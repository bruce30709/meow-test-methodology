import unittest

from src.visits_anomaly import parse_visits_csv, summarize_cat_visits


class TestVisitsAnomaly(unittest.TestCase):
    def test_csv_preserves_leading_zero_and_dedupes_10s(self) -> None:
        csv_text = (
            "chip_id,cat_name,station,timestamp_in,timestamp_out,duration_s,source\n"
            "090012345678901,XiaoMao,litter_box,2026-12-10T08:00:00Z,2026-12-10T08:00:45Z,45,manual\n"
            "090012345678901,XiaoMao,litter_box,2026-12-10T08:00:05Z,2026-12-10T08:00:40Z,35,manual\n"
        )
        parsed = parse_visits_csv(csv_text)
        self.assertEqual(len(parsed["rows"]), 1)
        self.assertEqual(parsed["deduped_count"], 1)
        self.assertEqual(parsed["rows"][0]["chip_id"], "090012345678901")

    def test_leave_one_out_alerts(self) -> None:
        high = summarize_cat_visits(
            "XiaoMao",
            [{"date": f"2026-12-0{i}", "count": 3 if i < 7 else 0} for i in range(1, 8)],
        )
        self.assertEqual(high["baseline_status"], "mature")
        self.assertEqual(high["alert_level"], "high")

        medium = summarize_cat_visits(
            "A-Ju",
            [
                {"date": "2026-12-08", "count": 3},
                {"date": "2026-12-09", "count": 4},
                {"date": "2026-12-10", "count": 3},
                {"date": "2026-12-11", "count": 4},
                {"date": "2026-12-12", "count": 9},
            ],
        )
        self.assertEqual(medium["baseline_status"], "immature")
        self.assertEqual(medium["alert_level"], "medium")


if __name__ == "__main__":
    unittest.main()
