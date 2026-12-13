# Module owner: Ofori Alan Dan Doku
import pytest
from src.loader import load_processes
from src.sjf import sjf


def test_sjf_hand_worked():
    result = sjf(load_processes("data/test2.csv"))
    assert result["gantt"] == [("P1", 0, 7), ("P3", 7, 8), ("P2", 8, 12), ("P4", 12, 16)]
    assert result["avg_waiting"] == pytest.approx(4.0)
    assert result["avg_turnaround"] == pytest.approx(8.0)