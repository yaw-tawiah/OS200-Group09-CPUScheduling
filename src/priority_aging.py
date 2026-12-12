
"""
Module: Priority Scheduling with Aging
Owner: NDOLI SAMPSON ADJARE KWADWO

Policy:
- Lower numeric priority means higher priority.
- Waiting processes gain one priority level per aging interval.
- Scheduling is non-preemptive.
- Ties are resolved using arrival time, then input order.
"""

import math

from src.metrics import build_result


def priority_aging(processes, aging_interval):

    if (
        isinstance(aging_interval, bool)
        or not isinstance(aging_interval, (int, float))
        or not math.isfinite(aging_interval)
        or aging_interval <= 0
    ):
        raise ValueError("Aging interval must be a positive finite number.")

    if not isinstance(processes, (list, tuple)) or not processes:
        raise ValueError("At least one process is required.")

    jobs = []
    seen_ids = set()

    for index, process in enumerate(processes):

        if not isinstance(process, dict):
            raise ValueError("Each process must be a dictionary.")

        if not all(
            key in process
            for key in ("pid", "arrival", "burst", "priority")
        ):
            raise ValueError(
                "Each process requires pid, arrival, burst, and priority."
            )

        pid = process["pid"]
        arrival = process["arrival"]
        burst = process["burst"]
        priority = process["priority"]

        if not isinstance(pid, str) or not pid.strip():
            raise ValueError("Process ID must be a non-empty string.")

        if pid in seen_ids:
            raise ValueError(f"Duplicate process ID: {pid}")

        for value, field in (
            (arrival, "arrival"),
            (burst, "burst"),
            (priority, "priority")
        ):
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
            ):
                raise ValueError(f"{field} must be a finite number.")

        if arrival < 0 or burst <= 0 or priority < 1:
            raise ValueError(
                "Arrival must be non-negative, burst positive, "
                "and priority at least 1."
            )

        seen_ids.add(pid)

        jobs.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "priority": priority,
            "remaining": True,
            "order": index
        })

    gantt = []
    current_time = 0
    completed = 0

    while completed < len(jobs):

        ready = [
            process for process in jobs
            if process["remaining"]
            and process["arrival"] <= current_time
        ]

        if not ready:

            next_arrival = min(
                process["arrival"]
                for process in jobs
                if process["remaining"]
            )

            if current_time < next_arrival:
                gantt.append(("IDLE", current_time, next_arrival))

            current_time = next_arrival
            continue

        def effective_priority(process):
            waiting_time = current_time - process["arrival"]
            aging_levels = waiting_time // aging_interval

            return max(1, process["priority"] - aging_levels)

        selected = min(
            ready,
            key=lambda process: (
                effective_priority(process),
                process["arrival"],
                process["order"]
            )
        )

        start_time = current_time
        current_time += selected["burst"]

        gantt.append((
            selected["pid"],
            start_time,
            current_time
        ))

        selected["remaining"] = False
        completed += 1

    return build_result("Priority Aging", gantt, processes)


if __name__ == "__main__":

    processes = [
        {"pid": "P1", "arrival": 0, "burst": 5, "priority": 3},
        {"pid": "P2", "arrival": 0, "burst": 3, "priority": 1},
        {"pid": "P3", "arrival": 0, "burst": 2, "priority": 2}
    ]

    result = priority_aging(processes, aging_interval=2)

    print("\nPRIORITY SCHEDULING WITH AGING")
    print("=" * 45)

    print("\nGANTT CHART:")

    for pid, start, end in result["gantt"]:
        print(f"| {pid} ({start}-{end}) ", end="")

    print("|")

    print("\nPROCESS METRICS")
    print("Process\tCompletion\tTurnaround\tWaiting")

    for pid, values in result["per_process"].items():
        print(
            f"{pid}\t{values['completion_time']}\t\t"
            f"{values['turnaround_time']}\t\t"
            f"{values['waiting_time']}"
        )

    print("\nAVERAGES")
    print(f"Average Waiting Time: {result['avg_waiting']:.2f}")
    print(f"Average Turnaround Time: {result['avg_turnaround']:.2f}")
