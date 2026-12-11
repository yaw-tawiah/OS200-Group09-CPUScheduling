# Shared module: computes waiting/turnaround from a Gantt chart
def build_result(name, gantt, processes, **extra):
    """gantt = list of (pid, start, end). Returns the shared result dict."""
    completion = {}
    for pid, start, end in gantt:
        completion[pid] = end          # last slice = completion time

    per_process = {}
    for p in processes:
        turnaround = completion[p["pid"]] - p["arrival"]
        per_process[p["pid"]] = {
            "turnaround": turnaround,
            "waiting": turnaround - p["burst"],
        }

    n = len(processes)
    return {
        "name": name,
        "gantt": gantt,
        "per_process": per_process,
        "avg_waiting": sum(v["waiting"] for v in per_process.values()) / n,
        "avg_turnaround": sum(v["turnaround"] for v in per_process.values()) / n,
        **extra,
    }