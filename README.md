# OS200 Group 09 – CPU Scheduling Simulator

## Project Overview

This project implements four CPU scheduling algorithms in Python. It provides process scheduling, Gantt chart generation, and performance metrics.

## Implemented Algorithms

### 1. First Come First Served (FCFS)
File: `src/fcfs.py`

- Executes processes according to arrival time.
- Calculates completion time, turnaround time, and waiting time.
- Handles CPU idle periods.

### 2. Shortest Job First (SJF)
File: `src/sjf.py`

- Uses non-preemptive scheduling.
- Selects the available process with the shortest burst time.
- Resolves ties using arrival time and input order.
- Handles CPU idle periods.

### 3. Round Robin
File: `src/round_robin.py`

- Uses a configurable time quantum.
- Executes processes in a circular ready queue.
- Supports multiple processes and CPU idle periods.
- Calculates scheduling performance metrics.

### 4. Priority Scheduling with Aging
File: `src/priority_aging.py`

- Lower numeric values represent higher priority.
- Waiting processes gain one priority level per aging interval.
- Uses non-preemptive scheduling.
- Resolves ties using arrival time and input order.
- Helps prevent process starvation.

## Shared Performance Metrics

The algorithms use the shared function in `src/metrics.py`.

The returned dictionary contains:

- `name`: Scheduling algorithm name.
- `gantt`: Gantt chart entries.
- `per_process`: Individual process metrics.
- `avg_waiting`: Average waiting time.
- `avg_turnaround`: Average turnaround time.

## Running the Algorithms

Run each algorithm from the project root:

```bash
python -m src.fcfs
python -m src.sjf
python -m src.round_robin
python -m src.priority_aging
```

## Running Unit Tests

Install pytest if it is not already installed:

```bash
python -m pip install pytest
```

Run all tests:

```bash
python -m pytest tests -v
```

Run tests for an individual algorithm:

```bash
python -m pytest tests/test_fcfs.py -v
python -m pytest tests/test_sjf.py -v
python -m pytest tests/test_round_robin.py -v
python -m pytest tests/test_priority_aging.py -v
```

## Test Coverage

| Algorithm | Number of Tests |
|---|---:|
| FCFS | 1 |
| SJF | 6 |
| Round Robin | 5 |
| Priority Aging | 7 |
| **Total** | **19** |

All 19 tests have passed.