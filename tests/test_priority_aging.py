
import unittest

from src.priority_aging import priority_aging


class TestPriorityAging(unittest.TestCase):

    def test_basic_priority_order(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 5, "priority": 3},
            {"pid": "P2", "arrival": 0, "burst": 3, "priority": 1},
            {"pid": "P3", "arrival": 0, "burst": 2, "priority": 2}
        ]

        schedule, metrics, summary = priority_aging(processes, 2)

        self.assertEqual(
            [item["pid"] for item in schedule],
            ["P2", "P3", "P1"]
        )
        self.assertEqual(metrics["P2"]["completion_time"], 3)
        self.assertAlmostEqual(summary["average_waiting_time"], 2.67, places=2)

    def test_aging_improves_waiting_process_priority(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 1, "priority": 5},
            {"pid": "P2", "arrival": 0, "burst": 4, "priority": 1},
            {"pid": "P3", "arrival": 4, "burst": 1, "priority": 3}
        ]

        schedule, metrics, summary = priority_aging(processes, 2)

        self.assertEqual(
            [item["pid"] for item in schedule],
            ["P2", "P1", "P3"]
        )

    def test_idle_time(self):
        processes = [
            {"pid": "P1", "arrival": 3, "burst": 2, "priority": 1}
        ]

        schedule, metrics, summary = priority_aging(processes, 2)

        self.assertEqual(schedule[0]["pid"], "IDLE")
        self.assertEqual(schedule[0]["start"], 0)
        self.assertEqual(schedule[0]["end"], 3)
        self.assertEqual(metrics["P1"]["completion_time"], 5)

    def test_invalid_aging_interval(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 2, "priority": 1}
        ]

        with self.assertRaises(ValueError):
            priority_aging(processes, 0)

    def test_empty_process_list(self):
        with self.assertRaises(ValueError):
            priority_aging([], 2)

    def test_duplicate_process_ids(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 2, "priority": 1},
            {"pid": "P1", "arrival": 1, "burst": 3, "priority": 2}
        ]

        with self.assertRaises(ValueError):
            priority_aging(processes, 2)

    def test_invalid_priority(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 2, "priority": 0}
        ]

        with self.assertRaises(ValueError):
            priority_aging(processes, 2)


if __name__ == "__main__":
    unittest.main()
