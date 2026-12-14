"""
OS200 Group 09 - CPU Scheduling Simulator
"""

from src.loader import load_processes
from src.fcfs import fcfs
from src.sjf import sjf
from src.srtf import srtf
from src.round_robin import round_robin
from src.priority_aging import priority_aging
from src.mlfq import mlfq
from src.visualizer import show_gantt


def display_menu():
    print("\n" + "=" * 55)
    print("             CPU SCHEDULING SIMULATOR")
    print("=" * 55)

    print("1. First Come First Served (FCFS)")
    print("2. Shortest Job First (SJF)")
    print("3. Round Robin")
    print("4. Priority Scheduling with Aging")
    print("5. Multilevel Feedback Queue (MLFQ)")
    print("6. Compare All Algorithms")
    print("7. Shortest Remaining Time First (SRTF)")
    print("8. Exit")

    print("=" * 55)


def display_results(result):

    print("\n" + "=" * 55)
    print(f"RESULTS: {result['name'].upper()}")
    print("=" * 55)

    print("\nGANTT CHART")

    for pid, start, end in result["gantt"]:
        print(f"| {pid} ({start}-{end}) ", end="")

    print("|")

    print("\nPROCESS PERFORMANCE")

    print(
        f"{'PID':<10}"
        f"{'Completion':<15}"
        f"{'Turnaround':<15}"
        f"{'Waiting':<10}"
    )

    for pid, metrics in result["per_process"].items():
        print(
            f"{pid:<10}"
            f"{metrics['completion_time']:<15}"
            f"{metrics['turnaround_time']:<15}"
            f"{metrics['waiting_time']:<10}"
        )

    print("\nAVERAGE PERFORMANCE")
    print(f"Average Waiting Time: {result['avg_waiting']:.2f}")
    print(f"Average Turnaround Time: {result['avg_turnaround']:.2f}")
    print(f"CPU Utilization: {result['cpu_utilization']:.2f}%")
    print(f"Throughput: {result['throughput']:.4f} processes/unit time")

    print("=" * 55)


def compare_algorithms(processes, quantum, aging_interval):

    results = [
        fcfs(processes),
        sjf(processes),
        srtf(processes),
        round_robin(processes, quantum),
        priority_aging(processes, aging_interval),
        mlfq(processes, (quantum, quantum * 2, quantum * 4))
    ]

    print("\n" + "=" * 105)
    print("                              ALGORITHM COMPARISON")
    print("=" * 105)

    print(
        f"{'Algorithm':<22}"
        f"{'Avg Waiting':<17}"
        f"{'Avg Turnaround':<19}"
        f"{'CPU Utilization':<20}"
        f"{'Throughput':<15}"
    )

    print("-" * 105)

    for result in results:
        print(
            f"{result['name']:<22}"
            f"{result['avg_waiting']:<17.2f}"
            f"{result['avg_turnaround']:<19.2f}"
            f"{result['cpu_utilization']:<20.2f}"
            f"{result['throughput']:<15.4f}"
        )

    print("-" * 105)

    print("\nDisplaying graphical Gantt charts...")

    for result in results:
        show_gantt(result)

    ranked = sorted(results, key=lambda result: result["avg_waiting"])

    print("\nPERFORMANCE RANKING")

    for position, result in enumerate(ranked, start=1):
        print(
            f"{position}. {result['name']} "
            f"- Average Waiting Time: {result['avg_waiting']:.2f}"
        )

    best = ranked[0]

    print("\nBEST ALGORITHM BY AVERAGE WAITING TIME:")
    print(f"{best['name']} ({best['avg_waiting']:.2f})")

    print("=" * 105)


def run_simulator():

    print("\nWelcome to the CPU Scheduling Simulator!")

    file_path = input("\nEnter CSV or JSON file path: ").strip()

    try:
        processes = load_processes(file_path)
        print(f"\nSuccessfully loaded {len(processes)} processes.")

    except (ValueError, OSError) as error:
        print(f"\nInput error: {error}")
        return

    while True:

        display_menu()

        choice = input("\nSelect an option (1-8): ").strip()

        try:

            if choice == "1":
                result = fcfs(processes)
                display_results(result)
                show_gantt(result)

            elif choice == "2":
                result = sjf(processes)
                display_results(result)
                show_gantt(result)

            elif choice == "3":
                quantum = float(input("Enter time quantum: "))
                result = round_robin(processes, quantum)
                display_results(result)
                show_gantt(result)

            elif choice == "4":
                interval = float(input("Enter aging interval: "))
                result = priority_aging(processes, interval)
                display_results(result)
                show_gantt(result)

            elif choice == "5":
                quantum = float(input("Enter MLFQ top-queue time quantum: "))
                boost = float(input("Enter priority boost interval (0 = off): "))
                cs_cost = float(input("Enter context-switch cost (0 = none): "))
                result = mlfq(
                    processes, (quantum, quantum * 2, quantum * 4),
                    boost=boost or None, cs_cost=cs_cost
                )
                display_results(result)
                show_gantt(result)

            elif choice == "6":
                quantum = float(input("Enter Round Robin time quantum: "))
                interval = float(input("Enter Priority Aging interval: "))

                compare_algorithms(processes, quantum, interval)

            elif choice == "7":
                result = srtf(processes)
                display_results(result)
                show_gantt(result)

            elif choice == "8":
                print("\nThank you for using the simulator!")
                break

            else:
                print("\nInvalid selection. Please choose 1-8.")

        except ValueError as error:
            print(f"\nScheduling error: {error}")

        except (TypeError, KeyError) as error:
            print(f"\nUnexpected result error: {error}")


if __name__ == "__main__":
    run_simulator()