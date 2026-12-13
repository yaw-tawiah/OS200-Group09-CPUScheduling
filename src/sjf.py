# Module owner: Ofori Alan Dan Doku
from src.metrics import build_result


def sjf(processes, **params):
    remaining = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))
    time = 0
    gantt = []
    while remaining:
        ready = [p for p in remaining if p["arrival"] <= time]
        if not ready:                                   # CPU idle
            time = min(p["arrival"] for p in remaining)
            continue
        p = min(ready, key=lambda p: (p["burst"], p["arrival"], p["pid"]))
        gantt.append((p["pid"], time, time + p["burst"]))
        time += p["burst"]
        remaining.remove(p)
    return build_result("SJF", gantt, processes)