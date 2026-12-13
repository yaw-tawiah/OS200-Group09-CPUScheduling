"""
Module 3 (Option 1): MLFQ scheduler and context-switch cost.

Module owner: ODURO JACOB (225IT02000252)

Use it like the other algorithms:

    from src.loader import load_processes
    from src.mlfq import mlfq

    result = mlfq(load_processes("data/mlfq_sample_mix.csv"),
                  quanta=(2, 4, 8), boost=20, cs_cost=1)

`result` is the shared dictionary from src.metrics.build_result (name, gantt,
per_process, avg_waiting, avg_turnaround, cpu_utilization, throughput) plus
extra MLFQ keys: avg_response, context_switches, cs_time, idle_time,
makespan, quanta, boost, cs_cost and segments.

Conventions (copy these into the README and the report):
  * Time is in whole units; the simulator advances one unit at a time.
  * New processes enter the top queue (level 0).
  * A process that uses its whole time slice is demoted one level
    (the bottom level stays at the bottom).
  * A process that is preempted by a higher-level arrival stays at its level
    and goes to the back of that queue (its unused slice is not carried over).
  * A higher queue always preempts a lower one (checked after every time unit).
  * Priority boost: every `boost` time units all processes move back to level 0.
  * If an arrival and a slice expiry happen at the same instant, the arrival
    is queued first.
  * Context switch: when the CPU is given to a process different from the one
    that ran last, `cs_cost` time units are spent switching. The very first
    dispatch is free, and so is a dispatch after an idle gap (the CPU was not
    holding any process). Arrivals during a switch are queued, but the chosen
    process still runs at least one unit before it can be preempted.
  * Response time = first time the process gets the CPU (after any switch)
    minus its arrival time.
  * The shared Gantt chart shows context switches as "CS" and idle time as
    "IDLE". The shared metrics function counts both as non-busy time.
"""
from collections import deque
from dataclasses import dataclass, field
from typing import List, Optional, Sequence

from src.metrics import build_result


@dataclass
class _Proc:
    """One process while the simulator is running."""
    pid: str
    arrival: int
    burst: int
    remaining: int = field(init=False)
    level: int = 0
    first_start: Optional[int] = None
    finish: Optional[int] = None

    def __post_init__(self):
        self.remaining = self.burst


@dataclass
class Segment:
    """One block of the timeline: running, context switch or idle."""
    kind: str            # 'run', 'cs' (context switch) or 'idle'
    start: int
    end: int
    pid: Optional[str] = None
    level: Optional[int] = None


@dataclass
class SimResult:
    """What the simulator returns: timeline, finished processes, metrics."""
    segments: List[Segment]
    processes: List[_Proc]
    metrics: dict


def simulate(processes: Sequence[dict], quanta=(2, 4, 8), boost: Optional[int] = None,
             cs_cost: int = 0, fcfs_last: bool = False) -> SimResult:
    """Run MLFQ and return the timeline, finished processes and metrics.

    When the CPU goes to a process different from the one that ran last,
    cs_cost time units are lost. The first dispatch and a dispatch after an
    idle gap are free.
    quanta     time slice per queue level (len = number of queues)
    boost      priority-boost interval (None or 0 = off)
    cs_cost    time units lost on every switch to a different process
    fcfs_last  if True the bottom queue runs each process to completion

    Takes the loader's process dictionaries. Every `boost` time units all
    processes move back to the top queue, so long jobs cannot starve.
    """
    if not quanta or any(q <= 0 for q in quanta):
        raise ValueError("quanta must be positive numbers")
    if cs_cost < 0 or (boost is not None and boost < 0):
        raise ValueError("cs_cost and boost cannot be negative")
    procs = [_Proc(p["pid"], int(p["arrival"]), int(p["burst"])) for p in processes]
    n = len(procs)
    pending = sorted(procs, key=lambda p: p.arrival)   # stable sort
    queues = [deque() for _ in quanta]                 # one queue per level
    last_level = len(quanta) - 1

    t = 0
    idx = 0
    running: Optional[_Proc] = None
    last_pid = None
    switches = cs_time = idle_time = done = 0
    next_boost = boost if boost else None
    segments: List[Segment] = []

    def log(kind, pid, level):
        """Record the time unit [t, t+1) and merge it with the previous block."""
        if segments:
            s = segments[-1]
            if s.kind == kind and s.pid == pid and s.level == level and s.end == t:
                s.end = t + 1
                return
        segments.append(Segment(kind, t, t + 1, pid, level))

    def admit():
        """Move every process that has arrived by time t into the top queue."""
        nonlocal idx
        while idx < n and pending[idx].arrival <= t:
            pending[idx].level = 0
            queues[0].append(pending[idx])
            idx += 1

    def tick():
        """Advance the clock one unit, then admit arrivals and apply the boost."""
        nonlocal t, next_boost
        t += 1
        admit()
        if next_boost is not None and t >= next_boost:
            for lvl in range(1, len(queues)):
                while queues[lvl]:
                    p = queues[lvl].popleft()
                    p.level = 0
                    queues[0].append(p)
            if running is not None:
                running.level = 0
            next_boost += boost

    admit()
    slice_len = slice_used = 0
    while done < n:
        if running is None:
            q = next((i for i, qq in enumerate(queues) if qq), None)
            if q is None:                      # nothing ready: CPU idle
                log("idle", None, None)
                idle_time += 1
                last_pid = None
                tick()
                continue
            running = queues[q].popleft()
            slice_len = running.remaining if (fcfs_last and q == last_level) else quanta[q]
            slice_used = 0
            if last_pid is not None and last_pid != running.pid:
                switches += 1
                for _ in range(cs_cost):
                    log("cs", None, None)
                    cs_time += 1
                    tick()
            last_pid = running.pid

        # run the chosen process for one time unit
        if running.first_start is None:
            running.first_start = t
        log("run", running.pid, running.level)
        running.remaining -= 1
        slice_used += 1
        tick()

        if running.remaining == 0:
            running.finish = t
            done += 1
            running = None
        elif slice_used >= slice_len:          # used the whole slice: demote
            running.level = min(running.level + 1, last_level)
            queues[running.level].append(running)
            running = None
        elif any(queues[i] for i in range(running.level)):   # preempted
            queues[running.level].append(running)
            running = None

    return SimResult(segments, procs, _metrics(procs, t, switches, cs_time, idle_time))


def _metrics(procs, makespan, switches, cs_time, idle_time):
    """Averages and totals for one finished simulation."""
    n = len(procs)
    if n == 0:
        return {}
    tat = [p.finish - p.arrival for p in procs]
    wait = [tat[i] - p.burst for i, p in enumerate(procs)]
    resp = [p.first_start - p.arrival for p in procs]
    busy = sum(p.burst for p in procs)
    return {
        "avg_waiting": sum(wait) / n,
        "avg_turnaround": sum(tat) / n,
        "avg_response": sum(resp) / n,
        "context_switches": switches,
        "cs_time": cs_time,
        "idle_time": idle_time,
        "makespan": makespan,
        "cpu_utilisation": busy / makespan,
    }


def per_process_table(sim: SimResult):
    """Rows of (pid, arrival, burst, first_start, finish, turnaround, waiting, response)."""
    rows = []
    for p in sim.processes:
        tat = p.finish - p.arrival
        rows.append((p.pid, p.arrival, p.burst, p.first_start, p.finish,
                     tat, tat - p.burst, p.first_start - p.arrival))
    return rows


# ------------------------------------------- entry point for the group table
def mlfq(processes, quanta=(2, 4, 8), boost=None, cs_cost=0, fcfs_last=False):
    """MLFQ in the same shape as fcfs(), sjf(), round_robin(), priority_aging().

    Whole-number quanta, boost and cs_cost are expected; other values are rounded.
    """
    quanta = tuple(max(1, int(round(q))) for q in quanta)
    boost = int(round(boost)) if boost else None
    cs_cost = int(round(cs_cost))
    sim = simulate(processes, quanta, boost, cs_cost, fcfs_last)

    # The shared metrics function only knows process ids and "IDLE".
    shared_gantt = [(s.pid if s.kind == "run" else "IDLE", s.start, s.end)
                    for s in sim.segments]
    m = sim.metrics
    result = build_result(
        "MLFQ", shared_gantt, processes,
        avg_response=m["avg_response"],
        context_switches=m["context_switches"],
        cs_time=m["cs_time"],
        idle_time=m["idle_time"],
        makespan=m["makespan"],
        quanta=quanta, boost=boost, cs_cost=cs_cost,
        segments=sim.segments,
    )
    # Show switches as "CS" (the metrics above already treated them as non-busy).
    labels = {"run": None, "cs": "CS", "idle": "IDLE"}
    result["gantt"] = [(s.pid if s.kind == "run" else labels[s.kind], s.start, s.end)
                       for s in sim.segments]
    return result


if __name__ == "__main__":
    import sys
    from src.loader import load_processes
    path = sys.argv[1] if len(sys.argv) > 1 else "data/mlfq_sample_mix.csv"
    r = mlfq(load_processes(path), cs_cost=1, boost=20)
    for k in ("name", "avg_waiting", "avg_turnaround", "avg_response", "cpu_utilization",
              "throughput", "context_switches"):
        print(f"{k}: {r[k]}")