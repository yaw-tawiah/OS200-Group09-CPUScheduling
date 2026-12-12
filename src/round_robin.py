
"""
Module: Round Robin CPU Scheduling
Owner: NDOLI SAMPSON ADJARE KWADWO
Project: OS200 Group 09 - CPU Scheduling Simulator
"""

import math
from collections import deque

from src.metrics import build_result


def round_robin(processes, quantum):
    """
    Simulate Round Robin CPU scheduling.

    Returns a standardized result dictionary using build_result().
    """

    if (
        isinstance(quantum, bool)
        or not isinstance(quantum, (int, float))
        or not math.isfinite(quantum)
        or quantum <= 0
    ):
        raise ValueError("Time quantum must be a positive finite number.")

    if not isinstance(processes, (list, tuple)) or not processes:
        raise ValueError("At least one process is required.")

    jobs = []
    seen_ids = set()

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

        if pid in seen_ids:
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

        seen_ids.add(pid)

        jobs.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "remaining": burst
        })

    jobs.sort(key=lambda process: process["arrival"])

    ready_queue = deque()
    gantt = []

    current_time = 0
    next_job = 0

    while next_job < len(jobs) or ready_queue:

        if not ready_queue and next_job < len(jobs):

            next_arrival = jobs[next_job]["arrival"]

            if current_time < next_arrival:
                gantt.append(("IDLE", current_time, next_arrival))
                current_time = next_arrival

        while (
            next_job < len(jobs)
            and jobs[next_job]["arrival"] <= current_time
        ):
            ready_queue.append(jobs[next_job])
            next_job += 1

        if not ready_queue:
            continue

        process = ready_queue.popleft()

        start_time = current_time
        execution_time = min(quantum, process["remaining"])

        current_time += execution_time
        process["remaining"] -= execution_time

        gantt.append((
            process["pid"],
            start_time,
            current_time
        ))

        while (
            next_job < len(jobs)
            and jobs[next_job]["arrival"] <= current_time
        ):
            ready_queue.append(jobs[next_job])
            next_job += 1

        if process["remaining"] > 0:
            ready_queue.append(process)

    return build_result("Round Robin", gantt, processes)


if __name__ == "__main__":

    processes = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 0, "burst": 3},
        {"pid": "P3", "arrival": 0, "burst": 1}
    ]

    result = round_robin(processes, quantum=2)

    print("\nROUND ROBIN CPU SCHEDULING")
    print("=" * 45)

    print("\nGANTT CHART:")

    for pid, start, end in result["gantt"]:
        print(f"| {pid} ({start}-{end}) ", end="")

    print("|")

    print("\nPROCESS METRICS")
    print("-" * 65)
    print("Process\tCompletion\tTurnaround\tWaiting")

    for pid, values in result["per_process"].items():
        print(
            f"{pid}\t"
            f"{values['completion_time']}\t\t"
            f"{values['turnaround_time']}\t\t"
            f"{values['waiting_time']}"
        )

    print("\nAVERAGES")
    print(f"Average Waiting Time: {result['avg_waiting']:.2f}")
    print(f"Average Turnaround Time: {result['avg_turnaround']:.2f}")
