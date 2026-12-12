import pytest
from src.sjf import sjf


def test_sjf_normal_scheduling():
    processes = [
        {"pid": "P1", "arrival": 0, "burst": 7},
        {"pid": "P2", "arrival": 2, "burst": 4},
        {"pid": "P3", "arrival": 4, "burst": 1},
        {"pid": "P4", "arrival": 5, "burst": 3}
    ]

    result = sjf(processes)

    assert result["gantt"] == [
        ("P1", 0, 7),
        ("P3", 7, 8),
        ("P4", 8, 11),
        ("P2", 11, 15)
    ]

    assert result["avg_waiting"] == pytest.approx(3.75)
    assert result["avg_turnaround"] == pytest.approx(7.5)


def test_sjf_cpu_idle():
    processes = [
        {"pid": "P1", "arrival": 3, "burst": 2},
        {"pid": "P2", "arrival": 6, "burst": 1}
    ]

    result = sjf(processes)

    assert result["gantt"] == [
        ("IDLE", 0, 3),
        ("P1", 3, 5),
        ("IDLE", 5, 6),
        ("P2", 6, 7)
    ]


def test_sjf_equal_burst_times():
    processes = [
        {"pid": "P1", "arrival": 0, "burst": 3},
        {"pid": "P2", "arrival": 0, "burst": 2},
        {"pid": "P3", "arrival": 0, "burst": 2}
    ]

    result = sjf(processes)

    assert result["gantt"] == [
        ("P2", 0, 2),
        ("P3", 2, 4),
        ("P1", 4, 7)
    ]


def test_sjf_empty_processes():
    with pytest.raises(ValueError):
        sjf([])


def test_sjf_duplicate_process_ids():
    processes = [
        {"pid": "P1", "arrival": 0, "burst": 3},
        {"pid": "P1", "arrival": 1, "burst": 2}
    ]

    with pytest.raises(ValueError):
        sjf(processes)


def test_sjf_invalid_burst_time():
    processes = [
        {"pid": "P1", "arrival": 0, "burst": 0}
    ]

    with pytest.raises(ValueError):
        sjf(processes)