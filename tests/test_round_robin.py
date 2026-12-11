
import unittest

from src.round_robin import round_robin


class TestRoundRobin(unittest.TestCase):

    def test_normal_scheduling(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 5},
            {"pid": "P2", "arrival": 0, "burst": 3},
            {"pid": "P3", "arrival": 0, "burst": 1}
        ]

        schedule, metrics, summary = round_robin(processes, 2)

        self.assertEqual(metrics["P1"]["completion_time"], 9)
        self.assertEqual(metrics["P2"]["completion_time"], 8)
        self.assertEqual(metrics["P3"]["completion_time"], 5)
        self.assertAlmostEqual(summary["average_waiting_time"], 4.33, places=2)

    def test_idle_time(self):
        processes = [
            {"pid": "P1", "arrival": 3, "burst": 2}
        ]

        schedule, metrics, summary = round_robin(processes, 2)

        self.assertEqual(schedule[0]["pid"], "IDLE")
        self.assertEqual(schedule[0]["start"], 0)
        self.assertEqual(schedule[0]["end"], 3)
        self.assertEqual(metrics["P1"]["completion_time"], 5)

    def test_invalid_quantum(self):
        processes = [{"pid": "P1", "arrival": 0, "burst": 4}]

        with self.assertRaises(ValueError):
            round_robin(processes, 0)

    def test_empty_process_list(self):
        with self.assertRaises(ValueError):
            round_robin([], 2)

    def test_duplicate_process_ids(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 3},
            {"pid": "P1", "arrival": 1, "burst": 2}
        ]

        with self.assertRaises(ValueError):
            round_robin(processes, 2)


if __name__ == "__main__":
    unittest.main()
