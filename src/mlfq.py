"""
Module 3 (Option 1): MLFQ scheduler and context-switch cost.

Module owner: ODURO JACOB (<225IT02000252>)
"""
from dataclasses import dataclass, field
from typing import List, Optional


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