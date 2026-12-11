
"""
Module: Round Robin CPU Scheduling
Owner: NDOLI SAMPSON ADJARE KWADWO
Project: OS200 Group 09 - CPU Scheduling Simulator
"""

from collections import deque


def round_robin(processes, quantum):
    """
    Simulate Round Robin CPU scheduling.

    Each process must contain:
        pid: Process ID
        arrival: Arrival time
        burst: CPU burst time

    Returns:
        schedule: CPU execution timeline
        metrics: Completion, turnaround and waiting times
    """

    if quantum <= 0:
        raise ValueError("Time quantum must be greater than zero.")

    if not processes:
        raise ValueError("At least one process is required.")

    # Validate and prepare processes
    jobs = []
    seen_ids = set()

    for process in processes:
        pid = process["pid"]
        arrival = process["arrival"]
        burst = process["burst"]

        if pid in seen_ids:
            raise ValueError(f"Duplicate process ID: {pid}")

        if arrival < 0 or burst <= 0:
            raise ValueError("Arrival must be non-negative and burst must be positive.")

        seen_ids.add(pid)

        jobs.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "remaining": burst
        })

    # Stable sorting by arrival time
    jobs.sort(key=lambda p: p["arrival"])

    ready_queue = deque()
    schedule = []
    completion_times = {}

    current_time = 0
    next_job = 0

    while next_job < len(jobs) or ready_queue:

        # If no process is ready, advance CPU to next arrival
        if not ready_queue and next_job < len(jobs):
            next_arrival = jobs[next_job]["arrival"]

            if current_time < next_arrival:
                schedule.append({
                    "pid": "IDLE",
                    "start": current_time,
                    "end": next_arrival
                })

                current_time = next_arrival

        # Add all arrived processes
        while (
            next_job < len(jobs)
            and jobs[next_job]["arrival"] <= current_time
        ):
            ready_queue.append(jobs[next_job])
            next_job += 1

        if not ready_queue:
            continue

        # Select next process
        process = ready_queue.popleft()

        start_time = current_time
        execution_time = min(quantum, process["remaining"])

        current_time += execution_time
        process["remaining"] -= execution_time

        schedule.append({
            "pid": process["pid"],
            "start": start_time,
            "end": current_time
        })

        # Admit newly arrived processes before re-queuing
        # the process that just used the CPU.
        while (
            next_job < len(jobs)
            and jobs[next_job]["arrival"] <= current_time
        ):
            ready_queue.append(jobs[next_job])
            next_job += 1

        if process["remaining"] > 0:
            ready_queue.append(process)
        else:
            completion_times[process["pid"]] = current_time

    # Calculate performance metrics
    metrics = {}

    for process in jobs:
        pid = process["pid"]
        completion = completion_times[pid]

        turnaround = completion - process["arrival"]
        waiting = turnaround - process["burst"]

        metrics[pid] = {
            "completion_time": completion,
            "turnaround_time": turnaround,
            "waiting_time": waiting
        }

    average_waiting = sum(
        m["waiting_time"] for m in metrics.values()
    ) / len(metrics)

    average_turnaround = sum(
        m["turnaround_time"] for m in metrics.values()
    ) / len(metrics)

    summary = {
        "average_waiting_time": average_waiting,
        "average_turnaround_time": average_turnaround
    }

    return schedule, metrics, summary


if __name__ == "__main__":

    processes = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 0, "burst": 3},
        {"pid": "P3", "arrival": 0, "burst": 1}
    ]

    schedule, metrics, summary = round_robin(
        processes, quantum=2
    )

    print("\nROUND ROBIN CPU SCHEDULING")
    print("=" * 45)

    print("\nGANTT CHART:")

    for item in schedule:
        print(
            f"| {item['pid']} "
            f"({item['start']}-{item['end']}) ",
            end=""
        )

    print("|")

    print("\nPROCESS METRICS")
    print("-" * 65)
    print("Process\tCompletion\tTurnaround\tWaiting")

    for pid, values in metrics.items():
        print(
            f"{pid}\t"
            f"{values['completion_time']}\t\t"
            f"{values['turnaround_time']}\t\t"
            f"{values['waiting_time']}"
        )

    print("\nAVERAGES")
    print(f"Average Waiting Time: {summary['average_waiting_time']:.2f}")
    print(f"Average Turnaround Time: {summary['average_turnaround_time']:.2f}")
