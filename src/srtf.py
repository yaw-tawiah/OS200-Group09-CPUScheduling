# Module owner: Ofori Alan Dan Doku
from src.metrics import build_result


def srtf(processes, **params):
    remaining = {p["pid"]: p["burst"] for p in processes}
    time, done, gantt = 0, 0, []
    while done < len(processes):
        ready = [p for p in processes
                 if p["arrival"] <= time and remaining[p["pid"]] > 0]
        if not ready:                                   # CPU idle
            time += 1
            continue
        p = min(ready, key=lambda p: (remaining[p["pid"]], p["arrival"], p["pid"]))
        pid = p["pid"]
        if gantt and gantt[-1][0] == pid and gantt[-1][2] == time:
            gantt[-1] = (pid, gantt[-1][1], time + 1)   # extend the current slice
        else:
            gantt.append((pid, time, time + 1))         # new slice
        remaining[pid] -= 1
        time += 1
        if remaining[pid] == 0:
            done += 1
    return build_result("SRTF", gantt, processes)