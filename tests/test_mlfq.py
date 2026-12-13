"""
Unit tests for Module 3 (MLFQ + context-switch cost).
Module owner: ODURO JACOB (225IT02000252)

Run from the repo root:
    python -m pytest tests/test_mlfq.py -v
    python -m unittest tests.test_mlfq -v      (if pytest is not installed)
"""
import unittest

from src.mlfq import simulate


def P(pid, arrival, burst):
    """A process in the same dictionary shape that the shared loader returns."""
    return {"pid": pid, "arrival": arrival, "burst": burst, "priority": 0}


def runs(sim):
    """Segments as (kind, pid, start, end) tuples, for easy comparison."""
    return [(s.kind, s.pid, s.start, s.end) for s in sim.segments]


class HandWorked(unittest.TestCase):
    def setUp(self):
        self.procs = [P("P1", 0, 5), P("P2", 1, 3)]

    def test_no_switch_cost(self):
        r = simulate(self.procs, quanta=(2, 4, 8), cs_cost=0)
        self.assertEqual(runs(r), [("run", "P1", 0, 2), ("run", "P2", 2, 4),
                                   ("run", "P1", 4, 7), ("run", "P2", 7, 8)])
        m = r.metrics
        self.assertEqual(m["avg_turnaround"], 7)
        self.assertEqual(m["avg_waiting"], 3)
        self.assertEqual(m["context_switches"], 3)

    def test_switch_cost_1(self):
        r = simulate(self.procs, quanta=(2, 4, 8), cs_cost=1)
        self.assertEqual(runs(r), [("run", "P1", 0, 2), ("cs", None, 2, 3),
                                   ("run", "P2", 3, 5), ("cs", None, 5, 6),
                                   ("run", "P1", 6, 9), ("cs", None, 9, 10),
                                   ("run", "P2", 10, 11)])
        m = r.metrics
        self.assertEqual(m["avg_turnaround"], 9.5)
        self.assertEqual(m["avg_waiting"], 5.5)
        self.assertEqual(m["cs_time"], 3)
        self.assertAlmostEqual(m["cpu_utilisation"], 8 / 11)


if __name__ == "__main__":
    unittest.main()