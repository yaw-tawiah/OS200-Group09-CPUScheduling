import unittest

from src.metrics import build_result


class TestMetrics(unittest.TestCase):

    def test_cpu_utilization(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 5}
        ]

        gantt = [
            ("P1", 0, 5)
        ]

        result = build_result("FCFS", gantt, processes)

        self.assertEqual(result["cpu_utilization"], 100.0)

    def test_cpu_utilization_with_idle_time(self):
        processes = [
            {"pid": "P1", "arrival": 3, "burst": 2}
        ]

        gantt = [
            ("IDLE", 0, 3),
            ("P1", 3, 5)
        ]

        result = build_result("FCFS", gantt, processes)

        self.assertEqual(result["cpu_utilization"], 40.0)

    def test_throughput(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 4},
            {"pid": "P2", "arrival": 0, "burst": 6}
        ]

        gantt = [
            ("P1", 0, 4),
            ("P2", 4, 10)
        ]

        result = build_result("FCFS", gantt, processes)

        self.assertEqual(result["throughput"], 0.2)

    def test_metrics_include_all_fields(self):
        processes = [
            {"pid": "P1", "arrival": 0, "burst": 5}
        ]

        gantt = [
            ("P1", 0, 5)
        ]

        result = build_result("FCFS", gantt, processes)

        self.assertIn("cpu_utilization", result)
        self.assertIn("throughput", result)


if __name__ == "__main__":
    unittest.main()