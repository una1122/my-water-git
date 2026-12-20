import unittest
from water_tracker import LOGS, total_ml, average_ml, check_goal, make_report


class WaterTrackerTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total_ml(LOGS), 1300)

    def test_average(self):
        self.assertAlmostEqual(average_ml(LOGS), 1300 / 3)

    def test_goal(self):
        self.assertFalse(check_goal(LOGS, 2000))
        self.assertTrue(check_goal(LOGS, 1000))

    def test_invalid_goal(self):
        with self.assertRaises(ValueError):
            check_goal(LOGS, 0)

    def test_invalid_ml(self):
        with self.assertRaises(ValueError):
            make_report([{"time": "10:00", "ml": -50}])

    def test_report(self):
        report = make_report(LOGS)
        self.assertIn("今日總喝水量：1300 ml", report)
        self.assertIn("平均每次喝水量：433.3 ml", report)


if __name__ == "__main__":
    unittest.main()
