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


def simulate(processes: Sequence[dict], quanta=(2, 4, 8), boost: Optional[int] = None,
             cs_cost: int = 0, fcfs_last: bool = False) -> SimResult:
    """Stage 6: context-switch cost.

    When the CPU goes to a process different from the one that ran last,
    cs_cost time units are lost. The first dispatch and a dispatch after an
    idle gap are free.

    Takes the loader's process dictionaries. Every `boost` time units all
    processes move back to the top queue, so long jobs cannot starve.
    """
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

    metrics = {"context_switches": switches, "cs_time": cs_time, "idle_time": idle_time}
    return SimResult(segments, procs, metrics)