# Module owner: Ofori Alan Dan Doku
import pytest
from src.loader import load_processes
from src.fcfs import fcfs


def test_fcfs_hand_worked():
    result = fcfs(load_processes("data/test1.csv"))
    assert result["gantt"] == [("P1", 0, 8), ("P2", 8, 12), ("P3", 12, 21)]
    assert result["avg_waiting"] == pytest.approx(17 / 3)
    assert result["avg_turnaround"] == pytest.approx(38 / 3)