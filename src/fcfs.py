# Module owner: Ofori Alan Dan Doku
from src.metrics import build_result


def fcfs(processes, **params):
    time = 0
    gantt = []
    for p in sorted(processes, key=lambda p: (p["arrival"], p["pid"])):
        time = max(time, p["arrival"])        # CPU idles if nobody has arrived
        gantt.append((p["pid"], time, time + p["burst"]))
        time += p["burst"]
    return build_result("FCFS", gantt, processes)