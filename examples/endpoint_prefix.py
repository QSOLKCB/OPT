"""Bounded exact reference for dependency-gated endpoint work elimination."""
from dataclasses import dataclass


def _table(value):
    return (type(value) is tuple and len(value) == 4 and
            all(type(x) is int and 0 <= x < 4 for x in value))


@dataclass(frozen=True)
class Plan:
    stages: tuple
    depth: int
    readout: tuple

    def __post_init__(self):
        if type(self.stages) is not tuple or len(self.stages) > 64:
            raise ValueError("expected at most 64 immutable stages")
        if not all(_table(stage) for stage in self.stages) or not _table(self.readout):
            raise ValueError("expected total four-state tables")
        if type(self.depth) is not int or not 0 <= self.depth <= len(self.stages):
            raise ValueError("invalid endpoint")


def _state(plan, initial):
    if type(plan) is not Plan or type(initial) is not int or not 0 <= initial < 4:
        raise ValueError("invalid plan or state")


def full(plan, initial):
    """Complete chain reference, observing the declared endpoint, not final state."""
    _state(plan, initial)
    trace = [initial]
    for stage in plan.stages:
        trace.append(stage[trace[-1]])
    return plan.readout[trace[plan.depth]], len(trace) - 1


def prefix(plan, initial):
    """Actual prefix execution; no suffix transitions or final readout."""
    _state(plan, initial)
    state = initial
    calls = 0
    for stage in plan.stages[:plan.depth]:
        state = stage[state]
        calls += 1
    return plan.readout[state], calls


def qualify(plan):
    """Compare all four states before admitting the finite-model shortcut."""
    reference_calls = candidate_calls = 0
    for state in range(4):
        a, n = full(plan, state)
        b, k = prefix(plan, state)
        if a != b or n != len(plan.stages) or k != plan.depth:
            raise ValueError("endpoint parity or work count failed")
        reference_calls += n
        candidate_calls += k
    return {"states": 4, "reference_transitions": reference_calls,
            "prefix_transitions": candidate_calls,
            "elided_transitions": reference_calls - candidate_calls}
