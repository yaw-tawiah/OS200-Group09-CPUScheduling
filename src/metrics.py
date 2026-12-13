import math


def build_result(name, gantt, processes, **extra):
    """
    Build a standardized CPU scheduling result.

    Calculates:
    - Completion time
    - Turnaround time
    - Waiting time
    - Average waiting time
    - Average turnaround time
    - CPU utilization
    - Throughput
    """

    if not isinstance(processes, (list, tuple)) or not processes:
        raise ValueError("At least one process is required.")

    if not isinstance(gantt, (list, tuple)) or not gantt:
        raise ValueError("Gantt chart must be a non-empty list or tuple.")

    process_ids = set()
    completion_times = {}

    for process in processes:
        if not isinstance(process, dict):
            raise ValueError("Each process must be a dictionary.")

        if not all(key in process for key in ("pid", "arrival", "burst")):
            raise ValueError("Each process requires pid, arrival, and burst.")

        pid = process["pid"]
        arrival = process["arrival"]
        burst = process["burst"]

        if not isinstance(pid, str) or not pid.strip():
            raise ValueError("Process ID must be a non-empty string.")

        if pid in process_ids:
            raise ValueError(f"Duplicate process ID: {pid}")

        for value, field in ((arrival, "arrival"), (burst, "burst")):
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
            ):
                raise ValueError(f"{field} must be a finite number.")

        if arrival < 0 or burst <= 0:
            raise ValueError(
                "Arrival must be non-negative and burst must be positive."
            )

        process_ids.add(pid)

    busy_time = 0

    for entry in gantt:
        if not isinstance(entry, (list, tuple)) or len(entry) != 3:
            raise ValueError("Each Gantt entry must contain pid, start, and end.")

        pid, start, end = entry

        if pid != "IDLE" and pid not in process_ids:
            raise ValueError(f"Unknown process ID in Gantt chart: {pid}")

        for value in (start, end):
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
            ):
                raise ValueError(
                    "Gantt start and end times must be finite numbers."
                )

        if start < 0 or end <= start:
            raise ValueError("Gantt end time must be greater than start time.")

        if pid != "IDLE":
            completion_times[pid] = end
            busy_time += end - start

    per_process = {}

    for process in processes:
        pid = process["pid"]

        if pid not in completion_times:
            raise ValueError(f"Process {pid} has no completion time.")

        completion = completion_times[pid]
        turnaround = completion - process["arrival"]
        waiting = turnaround - process["burst"]

        if waiting < 0:
            raise ValueError(f"Invalid waiting time for process {pid}.")

        per_process[pid] = {
            "completion_time": completion,
            "turnaround_time": turnaround,
            "waiting_time": waiting,
        }

    count = len(processes)

    average_waiting = sum(
        item["waiting_time"] for item in per_process.values()
    ) / count

    average_turnaround = sum(
        item["turnaround_time"] for item in per_process.values()
    ) / count

    start_time = min(entry[1] for entry in gantt)
    finish_time = max(entry[2] for entry in gantt)

    total_time = finish_time - start_time

    cpu_utilization = (busy_time / total_time) * 100

    throughput = count / total_time

    return {
        "name": name,
        "gantt": list(gantt),
        "per_process": per_process,
        "avg_waiting": average_waiting,
        "avg_turnaround": average_turnaround,
        "cpu_utilization": cpu_utilization,
        "throughput": throughput,
        **extra,
    }