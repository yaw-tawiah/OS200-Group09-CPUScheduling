# OS200 Group 09 - CPU Scheduling Simulator

## 1. Project Overview

The CPU Scheduling Simulator is a Python-based application that demonstrates and compares six CPU scheduling algorithms: FCFS, SJF, SRTF, Round Robin, Priority Scheduling with Aging, and a Multilevel Feedback Queue (MLFQ).

The application loads process information from CSV or JSON files, runs the scheduling algorithms, prints performance metrics, and shows the execution order as graphical Gantt charts.

A comparison feature runs the algorithms on the same input and ranks them by average waiting time.

## 2. Modules and Owners

Each member owns one module end to end: its code, its tests and its part of the video.

| Module | Owner | Algorithms | Files |
|---|---|---|---|
| 1 | Ofori Alan Dan Doku | FCFS, SJF, SRTF | `src/fcfs.py`, `src/sjf.py`, `src/srtf.py` |
| 2 | Ndoli Sampson Adjare Kwadwo | Round Robin, Priority with aging | `src/round_robin.py`, `src/priority_aging.py` |
| 3 | Oduro Jacob | MLFQ and context-switch cost | `src/mlfq.py` |

Shared work: input loading (`src/loader.py`), metrics (`src/metrics.py`), the menu and comparison table (`src/main.py`), and the Gantt chart display (`src/visualizer.py`).

## 3. Implemented Scheduling Algorithms

### 3.1 First Come First Served (FCFS)
File: `src/fcfs.py` | Module owner: Ofori Alan Dan Doku

- Executes processes in order of arrival time.
- Handles CPU idle periods when no process has arrived yet.

### 3.2 Shortest Job First (SJF)
File: `src/sjf.py` | Module owner: Ofori Alan Dan Doku

- Non-preemptive: a process runs to completion once started.
- Selects the arrived process with the shortest burst time.
- Ties go to the earlier arrival, then the lower process ID.
- Handles CPU idle periods.

### 3.3 Shortest Remaining Time First (SRTF)
File: `src/srtf.py` | Module owner: Ofori Alan Dan Doku

- Preemptive version of SJF.
- At every time unit, runs the arrived process with the least remaining time.
- A newly arrived process with less remaining time takes over the CPU.
- Consecutive time units of the same process are merged into one Gantt slice.
- Ties go to the earlier arrival, then the lower process ID.

### 3.4 Round Robin (RR)
File: `src/round_robin.py` | Module owner: Ndoli Sampson Adjare Kwadwo

- Uses a configurable time quantum.
- Executes processes in a circular ready queue.
- Supports multiple processes and CPU idle periods.

### 3.5 Priority Scheduling with Aging
File: `src/priority_aging.py` | Module owner: Ndoli Sampson Adjare Kwadwo

- Lower numeric values represent higher priority.
- Waiting processes gain one priority level per aging interval.
- Non-preemptive.
- Aging helps prevent process starvation.

### 3.6 Multilevel Feedback Queue (MLFQ)
File: `src/mlfq.py` | Module owner: Oduro Jacob

- Three queues with time quanta of q, 2q and 4q, where q is the top-queue quantum entered by the user.
- Optional priority boost interval to prevent starvation (0 turns it off).
- Optional context-switch cost (0 means none).

## 4. System Requirements

- Python 3.9 or later.
- pip package manager.
- Matplotlib (charts) and pytest (tests), installed from `requirements.txt`.

## 5. Project Structure

```text
OS200-Group09-CPUScheduling/
|-- data/
|   |-- test1.csv
|   |-- test2.csv
|   |-- edge_case.csv
|   |-- mlfq_sample_mix.csv
|   |-- mlfq_idle_gap.csv
|   `-- mlfq_edge_starvation.json
|-- src/
|   |-- __init__.py
|   |-- main.py
|   |-- loader.py
|   |-- metrics.py
|   |-- fcfs.py
|   |-- sjf.py
|   |-- srtf.py
|   |-- round_robin.py
|   |-- priority_aging.py
|   |-- mlfq.py
|   `-- visualizer.py
|-- tests/
|   |-- test_fcfs.py
|   |-- test_sjf.py
|   |-- test_srtf.py
|   |-- test_edge_case.py
|   |-- test_round_robin.py
|   |-- test_priority_aging.py
|   |-- test_loader.py
|   |-- test_metrics.py
|   `-- test_visualizer.py
|-- requirements.txt
|-- README.md
`-- .gitignore
```

## 6. Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/yaw-tawiah/OS200-Group09-CPUScheduling.git
```

### Step 2: Move into the project folder

```bash
cd OS200-Group09-CPUScheduling
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 7. Input File Format

The simulator supports CSV and JSON input files. Each process has:

| Field | Description |
|---|---|
| pid | Unique process identifier |
| arrival | Arrival time (not negative) |
| burst | CPU burst time (positive) |
| priority | Process priority (optional, defaults to 0) |

### CSV example (`data/test2.csv`)

```csv
pid,arrival,burst,priority
P1,0,7,2
P2,2,4,1
P3,4,1,3
P4,5,4,2
```

### JSON example

```json
[
    {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
    {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1}
]
```

### Test files included

| File | Purpose |
|---|---|
| `data/test1.csv` | Basic example (P1 0/8, P2 1/4, P3 2/9) |
| `data/test2.csv` | Shows SJF and SRTF behaving differently |
| `data/edge_case.csv` | First process arrives at time 5 and there is another idle gap, so the CPU idles |
| `data/mlfq_sample_mix.csv` | Mixed workload for MLFQ |
| `data/mlfq_idle_gap.csv` | MLFQ with idle time |
| `data/mlfq_edge_starvation.json` | MLFQ starvation edge case |

### Input validation

The loader checks that the file is CSV or JSON, that required fields are present, that numeric values are valid, and that the file contains processes.

## 8. Running the Application

From the project root:

```bash
python -m src.main
```

Enter the path to an input file when prompted, for example `data/test2.csv`.

### Menu

1. First Come First Served (FCFS)
2. Shortest Job First (SJF)
3. Round Robin (asks for the time quantum)
4. Priority Scheduling with Aging (asks for the aging interval)
5. Multilevel Feedback Queue (asks for the top-queue quantum, boost interval and context-switch cost)
6. Compare All Algorithms (asks for the Round Robin quantum and the aging interval)
7. Shortest Remaining Time First (SRTF)
8. Exit

Changing the quantum, aging interval, boost interval or context-switch cost and running again shows how the results change.

## 9. Performance Metrics

| Metric | Description |
|---|---|
| Completion Time | Time at which a process finishes |
| Turnaround Time | Completion time minus arrival time |
| Waiting Time | Turnaround time minus burst time |
| Average Waiting Time | Mean waiting time over all processes |
| Average Turnaround Time | Mean turnaround time over all processes |
| CPU Utilization | Percentage of elapsed time the CPU is busy |
| Throughput | Completed processes per unit time |

## 10. Graphical Gantt Chart

The simulator uses Matplotlib to draw Gantt charts with:

- A different colour for each process.
- Grey sections for CPU idle periods.
- Process IDs inside the bars and labelled start and finish times.
- A title showing the algorithm name.

Close each chart window to return to the menu.

## 11. Algorithm Comparison

Option 6 runs the algorithms on the same process data and shows:

- Average waiting time and average turnaround time.
- CPU utilization and throughput.
- A Gantt chart for every algorithm.
- A ranking by average waiting time and the algorithm with the lowest value.

## 12. Hand-Worked Results (data/test2.csv)

These answers were worked out by hand and are checked by the unit tests.

| Algorithm | Gantt chart | Avg waiting | Avg turnaround |
|---|---|---|---|
| SJF | P1 0-7, P3 7-8, P2 8-12, P4 12-16 | 4.00 | 8.00 |
| SRTF | P1 0-2, P2 2-4, P3 4-5, P2 5-7, P4 7-11, P1 11-16 | 3.00 | 7.00 |

For `data/edge_case.csv`, FCFS and SJF both give P1 5-8, P2 8-10, P3 20-24, with average waiting 0.67 and average turnaround 3.67.

## 13. Running Unit Tests

Run the whole suite from the project root:

```bash
python -m pytest tests -v
```

Run one module's tests:

```bash
python -m pytest tests/test_fcfs.py -v
python -m pytest tests/test_sjf.py -v
python -m pytest tests/test_srtf.py -v
python -m pytest tests/test_edge_case.py -v
python -m pytest tests/test_round_robin.py -v
python -m pytest tests/test_priority_aging.py -v
```

Each module has at least one test that checks an answer worked out by hand in class.

## 14. Technologies Used

- Python - application and scheduling logic.
- Matplotlib - Gantt chart visualization.
- CSV and JSON - process input formats.
- Pytest - automated unit testing.
- Git and GitHub - version control, branches and pull requests.

## 15. Conclusion

The simulator demonstrates six CPU scheduling algorithms on the same input and lets users compare them through metrics and Gantt charts.

---

**Project:** OS200 Group 09 - CPU Scheduling Simulator