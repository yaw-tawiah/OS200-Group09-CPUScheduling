# OS200 Group 09 – CPU Scheduling Simulator

## 1. Project Overview

The CPU Scheduling Simulator is a Python-based application that demonstrates and compares four CPU scheduling algorithms.

The application allows users to load process information from CSV or JSON files, execute scheduling algorithms, view performance metrics, and visualize execution sequences using graphical Gantt charts.

It also provides a comparison feature that ranks the algorithms according to their average waiting time.

## 2. Implemented Scheduling Algorithms

### 2.1 First Come First Served (FCFS)
File: `src/fcfs.py`

- Executes processes according to arrival time.
- Calculates completion time, turnaround time, and waiting time.
- Handles CPU idle periods.

### 2.2 Shortest Job First (SJF)
File: `src/sjf.py`

- Uses non-preemptive scheduling.
- Selects the available process with the shortest burst time.
- Resolves ties using arrival time and input order.
- Handles CPU idle periods.

### 2.3 Round Robin (RR)
File: `src/round_robin.py`

- Uses a configurable time quantum.
- Executes processes in a circular ready queue.
- Supports multiple processes and CPU idle periods.
- Calculates scheduling performance metrics.

### 2.4 Priority Scheduling with Aging
File: `src/priority_aging.py`

- Uses priority-based process selection.
- Lower numeric values represent higher priority.
- Waiting processes gain one priority level per aging interval.
- Uses non-preemptive scheduling.
- Helps prevent process starvation.

## 3. System Requirements

- Python 3.9 or later.
- pip package manager.
- Matplotlib.
- Pytest (for running tests).

## 4. Project Structure

```text
OS200-CPU-Working/
│
├── data/
│   └── test1.csv
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── loader.py
│   ├── metrics.py
│   ├── fcfs.py
│   ├── sjf.py
│   ├── round_robin.py
│   ├── priority_aging.py
│   └── visualizer.py
│
├── tests/
│   ├── test_fcfs.py
│   ├── test_loader.py
│   ├── test_metrics.py
│   ├── test_priority_aging.py
│   ├── test_round_robin.py
│   └── test_sjf.py
│
├── test_visualizer.py
├── README.md
└── .gitignore
```

## 5. Installation

### Step 1: Clone the repository

```bash
git clone <repository-url>
```

### Step 2: Navigate into the project directory

```bash
cd OS200-CPU-Working
```

### Step 3: Install dependencies

```bash
python -m pip install matplotlib pytest
```

## 6. Input File Format

The simulator supports CSV and JSON input files.

Each process must contain:

| Field | Description |
|---|---|
| pid | Unique process identifier |
| arrival | Process arrival time |
| burst | CPU burst time |
| priority | Process priority (optional; defaults to 0) |

### CSV Example

Create a file named `test1.csv`:

```csv
pid,arrival,burst,priority
P1,0,5,2
P2,1,3,1
P3,2,8,3
P4,3,6,2
```

### JSON Example

```json
[
    {
        "pid": "P1",
        "arrival": 0,
        "burst": 5,
        "priority": 2
    },
    {
        "pid": "P2",
        "arrival": 1,
        "burst": 3,
        "priority": 1
    },
    {
        "pid": "P3",
        "arrival": 2,
        "burst": 8,
        "priority": 3
    }
]
```

### Input Validation

The loader checks that:

- Only CSV and JSON files are provided.
- Required fields are present.
- Process IDs are valid.
- Arrival times are non-negative.
- Burst times are positive.
- Numeric values are valid.
- The input file contains processes.

## 7. Running the Application

From the project root directory, execute:

```bash
python -m src.main
```

Enter the path to your CSV or JSON file when prompted.

Example:

```text
data/test1.csv
```

### Application Menu

The simulator provides six options:

1. First Come First Served (FCFS)
2. Shortest Job First (SJF)
3. Round Robin
4. Priority Scheduling with Aging
5. Compare All Algorithms
6. Exit

For Round Robin, enter the desired time quantum.

For Priority Scheduling with Aging, enter the aging interval.

When comparing all algorithms, provide both values.

## 8. Performance Metrics

The simulator calculates the following metrics:

| Metric | Description |
|---|---|
| Completion Time | Time at which a process finishes execution |
| Turnaround Time | Total time from arrival to completion |
| Waiting Time | Total time a process spends waiting |
| Average Waiting Time | Average waiting time across all processes |
| Average Turnaround Time | Average turnaround time across all processes |
| CPU Utilization | Percentage of total elapsed time during which the CPU is busy |
| Throughput | Number of completed processes per unit time |

## 9. Graphical Gantt Chart Visualization

The simulator uses Matplotlib to generate graphical Gantt charts.

The visualization includes:

- Different colours for individual processes.
- Grey sections representing CPU idle periods.
- Process identifiers displayed inside execution bars.
- Start and finish times.
- A labelled CPU timeline.
- A chart title showing the scheduling algorithm.

The graphical visualization helps users understand how processes are scheduled and executed over time.

## 10. Algorithm Comparison

The comparison feature executes all four scheduling algorithms using the same process data.

It displays:

- Average waiting time.
- Average turnaround time.
- CPU utilization.
- Throughput.
- Graphical Gantt charts for all algorithms.
- Performance ranking based on average waiting time.
- The algorithm with the lowest average waiting time.

This feature allows users to evaluate the performance of different scheduling strategies.

## 11. Running Unit Tests

Install pytest if it is not already installed:

```bash
python -m pip install pytest
```

Run the test suite:

```bash
python -m pytest tests -v
```

Run an individual test file:

```bash
python -m pytest tests/test_fcfs.py -v
python -m pytest tests/test_sjf.py -v
python -m pytest tests/test_round_robin.py -v
python -m pytest tests/test_priority_aging.py -v
python -m pytest tests/test_loader.py -v
python -m pytest tests/test_metrics.py -v
```

Run the visualizer test separately:

```bash
python -m pytest test_visualizer.py -v
```

## 12. Test Results

The main test suite has successfully passed:

**31 tests passed.**

The visualizer test is located separately at the project root and can be executed using the command provided above.

## 13. Technologies Used

- Python – Application development and scheduling logic.
- Matplotlib – Graphical Gantt chart visualization.
- CSV – Process data storage.
- JSON – Alternative process data format.
- Pytest – Automated unit testing.
- Git – Version control.

## 14. Conclusion

The CPU Scheduling Simulator demonstrates four major CPU scheduling algorithms and provides a practical way to understand their operation and performance.

Through process loading, scheduling calculations, performance metrics, graphical Gantt charts, and algorithm comparison, the application provides an interactive learning tool for understanding CPU scheduling concepts in operating systems.

---

**Project:** OS200 Group 09 – CPU Scheduling Simulator