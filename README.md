# OS200-Group09-CPUScheduling



\## Module 2: CPU Scheduling



This module implements two CPU scheduling algorithms in Python.



\### 1. Round Robin Scheduling



File: `src/round\_robin.py`



\- Uses a configurable time quantum.

\- Processes execute in a circular ready queue.

\- Calculates completion time, turnaround time and waiting time.

\- Handles CPU idle periods.



Example:



```python

from src.round\_robin import round\_robin



processes = \[

&#x20;   {"pid": "P1", "arrival": 0, "burst": 5},

&#x20;   {"pid": "P2", "arrival": 0, "burst": 3}

]



schedule, metrics, summary = round\_robin(processes, quantum=2)

```



\### 2. Priority Scheduling with Aging



File: `src/priority\_aging.py`



\- Lower numeric values represent higher priority.

\- Waiting processes gain one priority level per aging interval.

\- Non-preemptive scheduling.

\- Equal priorities are resolved by arrival time, then input order.

\- Calculates completion, turnaround and waiting times.



Example:



```python

from src.priority\_aging import priority\_aging



processes = \[

&#x20;   {"pid": "P1", "arrival": 0, "burst": 5, "priority": 3},

&#x20;   {"pid": "P2", "arrival": 0, "burst": 3, "priority": 1}

]



schedule, metrics, summary = priority\_aging(

&#x20;   processes,

&#x20;   aging\_interval=2

)

```



\### Running the Algorithms



Run Round Robin:



```bash

python src/round\_robin.py

```



Run Priority Scheduling with Aging:



```bash

python src/priority\_aging.py

```



\### Running Unit Tests



Run all Module 2 tests:



```bash

python -m unittest discover -s tests -v

```



\### Test Coverage



\- Round Robin: 5 unit tests.

\- Priority Scheduling with Aging: 7 unit tests.



