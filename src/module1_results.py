# Module owner: Ofori Alan Dan Doku
from src.loader import load_processes
from src.fcfs import fcfs
from src.sjf import sjf
from src.srtf import srtf

FILES = ["data/test1.csv", "data/test2.csv", "data/edge_case.csv"]


def main():
    print("| File | Algorithm | Avg waiting | Avg turnaround |")
    print("|---|---|---|---|")
    for path in FILES:
        processes = load_processes(path)
        for algo in (fcfs, sjf, srtf):
            r = algo(processes)
            print(f"| {path} | {r['name']} | {r['avg_waiting']:.2f} | {r['avg_turnaround']:.2f} |")


if __name__ == "__main__":
    main()