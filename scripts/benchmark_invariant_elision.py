#!/usr/bin/env python3
"""Optional bounded OPT-INV-002 characterization; no timing acceptance gate.

Capture/validation is timed separately and charged to cold totals for BOTH
paths. Timed deduplication includes admission, bucketing and result handling.
Allocation probes are separate untimed runs, not mixed with wall samples.
"""
from contextlib import contextmanager
from dataclasses import asdict, replace
from hashlib import sha256
from pathlib import Path
import argparse
import json
import os
import platform
import sys
from time import monotonic_ns
import tracemalloc

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))
import invariant_elision as e


def fixtures(records, units):
    base = tuple(range(units))
    singletons = tuple(e.Record(str(i), str(i), "data", (), base) for i in range(records))
    collisions = tuple(replace(record, namespace="shared", units=(i,) + base[1:])
                       for i, record in enumerate(singletons))
    duplicates = singletons + tuple(replace(record, label="alias") for record in singletons)
    fallback = tuple(replace(record, namespace=None) for record in collisions)
    return {"singletons": singletons, "collisions": collisions,
            "duplicates": duplicates, "fallback": fallback}


def oracle(records):
    retained = []
    for item in records:
        if not any(item.namespace == old.namespace and item.kind == old.kind and
                   item.metadata == old.metadata and item.units == old.units for old in retained):
            retained.append(item)
    return tuple(retained)


def verify(actual, expected):
    if len(actual) != len(expected) or any(a is not b for a, b in zip(actual, expected)):
        raise RuntimeError("full-work oracle mismatch; discard characterization")


@contextmanager
def observed(record):
    """Retain attempted costs; a finished timer does not establish correctness."""
    start = monotonic_ns()
    record["status"] = "running"
    try:
        yield
    except BaseException as error:
        record["status"] = "failed" if isinstance(error, Exception) else "interrupted"
        record["error_type"] = type(error).__name__
        raise
    else:
        record["status"] = "finished"
    finally:
        record["wall_ns"] = monotonic_ns() - start


def characterize(records=7, units=4096, repetitions=5, *, report=None):
    if report is None:
        report = {}
    report.update({"schema": "invariant-elision-v1", "capture_wall_ns": [], "fixtures": {}})
    with observed(report):
        _populate(report, records, units, repetitions)
    return report


def _populate(report, records, units, repetitions):
    if (type(records) is not int or not 2 <= records <= e.MAX_RECORDS // 2 or
            type(units) is not int or not 1 <= units <= e.MAX_UNITS_PER_RECORD or
            2 * records * units > e.MAX_TOTAL_UNITS or
            type(repetitions) is not int or not 2 <= repetitions <= 8):
        raise ValueError("characterization budget exceeded")
    paths = ("examples/invariant_elision.py", "scripts/benchmark_invariant_elision.py")
    source = {path: sha256((ROOT / path).read_bytes()).hexdigest() for path in paths}
    report.update({"source_sha256": source,
              "environment": {"python": sys.version, "platform": platform.platform(),
                              "machine": platform.machine(), "logical_cpus": os.cpu_count(),
                              "affinity": sorted(os.sched_getaffinity(0))
                              if hasattr(os, "sched_getaffinity") else None},
              "parameters": {"records": records, "units": units, "repetitions": repetitions},
              "scope": "synthetic in-process reference; no donor replay or target speedup; "
                       "capture separate and charged to both cold paths; no process startup timing",
              "capture_scope": "all four fixtures, including Record construction/validation"})
    for repetition in range(repetitions):
        start = monotonic_ns()
        cases = fixtures(records, units)
        capture_ns = monotonic_ns() - start
        report["capture_wall_ns"].append(capture_ns)
        for name, values in cases.items():
            expected = oracle(values)  # Independent, outside both execution intervals.
            entry = report["fixtures"].setdefault(name, {"input_records": len(values),
                                                       "retained_records": len(expected),
                                                       "baseline": [], "elided": []})
            # Alternate measurement order to reduce a fixed first-run bias.
            for eliminate in ((False, True) if repetition % 2 == 0 else (True, False)):
                row = {"repetition": repetition + 1, "operations": None}
                entry["elided" if eliminate else "baseline"].append(row)
                try:
                    with observed(row):
                        result = e.deduplicate(values, eliminate=eliminate)
                        row["operations"] = asdict(result.operations)
                        verify(result.records, expected)
                finally:
                    # Conservative cold cost charges capture of ALL four fixtures.
                    row["cold_wall_ns"] = capture_ns + row["wall_ns"]
    for name, values in cases.items():
        expected = oracle(values)
        for eliminate in (False, True):
            probe = {"mode": "elided" if eliminate else "baseline"}
            report["fixtures"][name].setdefault("allocation_probes", []).append(probe)
            with observed(probe):
                tracemalloc.start()
                try:
                    result = e.deduplicate(values, eliminate=eliminate)
                    _, probe["peak_traced_bytes"] = tracemalloc.get_traced_memory()
                finally:
                    tracemalloc.stop()
                verify(result.records, expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", type=int, default=7)
    parser.add_argument("--units", type=int, default=4096)
    parser.add_argument("--repetitions", type=int, default=5)
    args = parser.parse_args()
    report = {}
    try:
        characterize(args.records, args.units, args.repetitions, report=report)
    finally:
        print(json.dumps(report, indent=2, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
