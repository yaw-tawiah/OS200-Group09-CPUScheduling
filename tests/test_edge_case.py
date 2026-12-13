# Module owner: Ofori Alan Dan Doku
import pytest
from src.loader import load_processes
from src.fcfs import fcfs
from src.sjf import sjf


@pytest.mark.parametrize("algo", [fcfs, sjf])
def test_idle_gaps(algo):
    result = algo(load_processes("data/edge_case.csv"))
    assert result["gantt"] == [("P1", 5, 8), ("P2", 8, 10), ("P3", 20, 24)]
    assert result["avg_waiting"] == pytest.approx(2 / 3)
    assert result["avg_turnaround"] == pytest.approx(11 / 3)