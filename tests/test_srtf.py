# Module owner: Ofori Alan Dan Doku
import pytest
from src.loader import load_processes
from src.srtf import srtf


def test_srtf_hand_worked():
    result = srtf(load_processes("data/test2.csv"))
    assert result["gantt"] == [("P1", 0, 2), ("P2", 2, 4), ("P3", 4, 5),
                               ("P2", 5, 7), ("P4", 7, 11), ("P1", 11, 16)]
    assert result["avg_waiting"] == pytest.approx(3.0)
    assert result["avg_turnaround"] == pytest.approx(7.0)