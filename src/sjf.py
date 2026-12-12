from src.metrics import build_result


def sjf(processes, **params):
    """
    Simulate Non-Preemptive Shortest Job First scheduling.

    Scheduling rules:
    - Select the available process with the shortest burst time.
    - Once selected, a process runs until completion.
    - Equal burst times are resolved by arrival time,
      then original input order.
    - CPU idle periods are recorded in the Gantt chart.
    """

    if not isinstance(processes, (list, tuple)) or not processes:
        raise ValueError("At least one process is required.")

    jobs = []
    seen_ids = set()

    for index, process in enumerate(processes):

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
            ):
                raise ValueError(f"{field} must be numeric.")

        if arrival < 0 or burst <= 0:
            raise ValueError(
                "Arrival must be non-negative and burst must be positive."
            )

        seen_ids.add(pid)

        jobs.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "order": index
        })

    schedule = []
    current_time = 0
    completed = 0

    while completed < len(jobs):

        ready = [
            process for process in jobs
            if process["arrival"] <= current_time
            and process["pid"] not in {
                item["pid"] for item in schedule
                if item["pid"] != "IDLE"
            }
        ]

        if not ready:
            next_arrival = min(
                process["arrival"]
                for process in jobs
                if process["pid"] not in {
                    item["pid"] for item in schedule
                    if item["pid"] != "IDLE"
                }
            )

            if current_time < next_arrival:
                schedule.append({
                    "pid": "IDLE",
                    "start": current_time,
                    "end": next_arrival
                })

            current_time = next_arrival
            continue

        selected = min(
            ready,
            key=lambda process: (
                process["burst"],
                process["arrival"],
                process["order"]
            )
        )

        start_time = current_time
        current_time += selected["burst"]

        schedule.append({
            "pid": selected["pid"],
            "start": start_time,
            "end": current_time
        })

        completed += 1

    gantt = [
        (item["pid"], item["start"], item["end"])
        for item in schedule
    ]

    return build_result("SJF", gantt, processes)


if __name__ == "__main__":

    processes = [
        {"pid": "P1", "arrival": 0, "burst": 7},
        {"pid": "P2", "arrival": 2, "burst": 4},
        {"pid": "P3", "arrival": 4, "burst": 1},
        {"pid": "P4", "arrival": 5, "burst": 3}
    ]

    result = sjf(processes)

    print("\nSHORTEST JOB FIRST SCHEDULING")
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