from src.visualizer import show_gantt

test_result = {
    "name": "FCFS",
    "gantt": [
        ("P1", 0, 8),
        ("P2", 8, 12),
        ("P3", 12, 21)
    ]
}

show_gantt(test_result)