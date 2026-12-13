"""
Module 3 (Option 1): MLFQ scheduler and context-switch cost.

Module owner: ODURO JACOB (<225IT02000252>)
"""
from collections import deque
from dataclasses import dataclass, field
from typing import List, Optional, Sequence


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


def simulate(processes: Sequence[dict], quanta=(2, 4, 8),
             fcfs_last: bool = False) -> SimResult:
    """Stage 4: time slices, demotion and preemption.

    Takes the loader's process dictionaries. A process runs for at most one
    time slice (quanta[level]); if it is not finished it drops one level.
    fcfs_last=True lets the bottom queue run each process to completion.
    A new arrival in a higher queue preempts the running process, which goes
    to the back of its own queue. Boost and context-switch cost come later.
    """
    procs = [_Proc(p["pid"], int(p["arrival"]), int(p["burst"])) for p in processes]
    n = len(procs)
    pending = sorted(procs, key=lambda p: p.arrival)   # stable sort
    queues = [deque() for _ in quanta]                 # one queue per level
    last_level = len(quanta) - 1

    t = 0
    idx = 0
    done = 0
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

    admit()
    while done < n:
        # pick the first process from the highest non-empty queue
        q = next((i for i, qq in enumerate(queues) if qq), None)
        if q is None:                       # nothing ready: CPU is idle
            log("idle", None, None)
            t += 1
            admit()
            continue
        p = queues[q].popleft()
        if p.first_start is None:
            p.first_start = t
        limit = p.remaining if (fcfs_last and q == last_level) else quanta[q]
        used = 0
        preempted = False
        while p.remaining > 0 and used < limit:
            log("run", p.pid, p.level)
            p.remaining -= 1
            used += 1
            t += 1
            admit()
            # a process in a higher queue is now waiting: stop and give way
            if p.remaining > 0 and used < limit and any(queues[i] for i in range(p.level)):
                preempted = True
                break
        if p.remaining == 0:
            p.finish = t
            done += 1
        elif preempted:                     # keeps its level, back of the queue
            queues[p.level].append(p)
        else:                               # used the whole slice: demote
            p.level = min(p.level + 1, last_level)
            queues[p.level].append(p)

    return SimResult(segments, procs, {})