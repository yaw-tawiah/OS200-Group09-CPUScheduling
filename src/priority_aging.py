
"""
Module: Priority Scheduling with Aging
Owner: NDOLI SAMPSON ADJARE KWADWO

Policy:
- Lower numeric priority means higher priority.
- Waiting processes gain one priority level per aging interval.
- Scheduling is non-preemptive.
- Ties are resolved using arrival time, then input order.
"""

def priority_aging(processes, aging_interval):
    if aging_interval <= 0:
        raise ValueError("Aging interval must be greater than zero.")

    if not processes:
        raise ValueError("At least one process is required.")

    jobs = []
    seen_ids = set()

    for index, process in enumerate(processes):
        pid = process["pid"]
        arrival = process["arrival"]
        burst = process["burst"]
        priority = process["priority"]

        if pid in seen_ids:
            raise ValueError(f"Duplicate process ID: {pid}")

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

    schedule = []
    metrics = {}
    current_time = 0
    completed = 0

    while completed < len(jobs):

        ready = [
            p for p in jobs
            if p["remaining"] and p["arrival"] <= current_time
        ]

        if not ready:
            next_arrival = min(
                p["arrival"] for p in jobs if p["remaining"]
            )

            if current_time < next_arrival:
                schedule.append({
                    "pid": "IDLE",
                    "start": current_time,
                    "end": next_arrival
                })

            current_time = next_arrival
            continue

        def effective_priority(process):
            waiting_time = current_time - process["arrival"]
            aging_levels = waiting_time // aging_interval

            return max(1, process["priority"] - aging_levels)

        selected = min(
            ready,
            key=lambda p: (
                effective_priority(p),
                p["arrival"],
                p["order"]
            )
        )

        start_time = current_time
        current_time += selected["burst"]

        schedule.append({
            "pid": selected["pid"],
            "start": start_time,
            "end": current_time
        })

        selected["remaining"] = False
        completed += 1

        turnaround = current_time - selected["arrival"]
        waiting = turnaround - selected["burst"]

        metrics[selected["pid"]] = {
            "completion_time": current_time,
            "turnaround_time": turnaround,
            "waiting_time": waiting,
            "effective_priority": effective_priority(selected)
        }

    summary = {
        "average_waiting_time": sum(
            m["waiting_time"] for m in metrics.values()
        ) / len(metrics),

        "average_turnaround_time": sum(
            m["turnaround_time"] for m in metrics.values()
        ) / len(metrics)
    }

    return schedule, metrics, summary


if __name__ == "__main__":
    processes = [
        {"pid": "P1", "arrival": 0, "burst": 5, "priority": 3},
        {"pid": "P2", "arrival": 0, "burst": 3, "priority": 1},
        {"pid": "P3", "arrival": 0, "burst": 2, "priority": 2}
    ]

    schedule, metrics, summary = priority_aging(
        processes, aging_interval=2
    )

    print("\nPRIORITY SCHEDULING WITH AGING")
    print("=" * 45)

    print("\nGANTT CHART:")
    for item in schedule:
        print(
            f"| {item['pid']} ({item['start']}-{item['end']}) ",
            end=""
        )
    print("|")

    print("\nPROCESS METRICS")
    print("Process\tCompletion\tTurnaround\tWaiting")

    for pid, values in metrics.items():
        print(
            f"{pid}\t{values['completion_time']}\t\t"
            f"{values['turnaround_time']}\t\t"
            f"{values['waiting_time']}"
        )

    print("\nAVERAGES")
    print(f"Average Waiting Time: {summary['average_waiting_time']:.2f}")
    print(f"Average Turnaround Time: {summary['average_turnaround_time']:.2f}")
