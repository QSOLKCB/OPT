# OPT-OBS-001 — Retain unsuccessful measurements

**Status:** Implemented reference; synthetic counterexamples only, no target speedup or new formal coverage
**Domains:** benchmarking, calibration, experiment ledgers, failure diagnostics

## Source evidence

- Proposal: [QSOLKCB/OPT issue #13](https://github.com/QSOLKCB/OPT/issues/13), opened 25 November 2026; research directions, not previously established records.
- Source assessment: [YTDLP audit extensions](../sources/YTDLP-AUDIT-EXTENSIONS.md), including the unresolved historical donor boundary.
- Original Apache-2.0 reference: [examples/execution_evidence.py](../examples/execution_evidence.py); no donor executor or audit archive copied.
- Tests: [tests/test_execution_evidence.py](../tests/test_execution_evidence.py). These finite Python checks supply no new Lean theorem coverage.

## Problem

A benchmark that emits only after total success discards paid costs and earlier observations when a later worker or oracle fails, biasing evidence toward successful runs.

## Optimization problem contract

- X: attempt-ledger and report-emission policies
- F: bounded policies preserving every attempted observation and original failure without turning diagnostic costs into verified performance
- f: evidence completeness under the declared reporting/storage budget
- d: maximize evidence completeness within the fixed budget
- C: append before execution; finalize timing on failure/interruption; preserve previous observations; never retry or promote failed attempts implicitly
- B: 1–256 sequential attempts; fixed-size identities and status metadata; no unbounded exception messages
- S: finalize the current attempt on normal return or catchable failure; reject new work at capacity while retaining history
- Variables: categorical measurement/reporting policies and integer attempt bounds
- Search scope: local policy selection for the declared workload, not a global optimizer
- Objective behavior: deterministic retention rules; elapsed wall/CPU observations are noisy
- Information: black-box measured scopes, separate from correctness/completion oracles
- Evaluation cost: cheap bounded bookkeeping charged to target lifecycle accounting
- Constraints: attempt bounds, original exception propagation, incomplete evidence labelling
- Parallelism: sequential ledger only; concurrent writers require a separate synchronized collector
- Exactness: exact reference domain and evidence classifications; no approximate qualification

## Preserved contract

Every entered measurement retains its sequence, identity, terminal measurement status and wall/CPU cost. A finished measurement only means its scope returned. No attempt becomes a correctness-qualified Sample merely because its timer stopped.

## Optimization

`AttemptLedger.measure` appends a running attempt before work, replaces it with an immutable final row in `finally`, and propagates the original exception. A snapshot is an immutable tuple of immutable rows. Export that snapshot in the caller's `finally` block. Existing hybrid characterization already emits its partially populated JSON report from `main`'s `finally`, keeping unsuccessful attempts distinct from Samples.

## Before / after evidence

Injected worker failure and KeyboardInterrupt retain earlier success plus their own measured costs without retry. Timing assertions use controlled clocks, not a latency threshold. No controlled performance improvement is claimed. The implementation is a reusable qualification mechanism; it does not itself speed up an application. Any target performance claim requires complete paid-lifecycle measurements.

## Validation

Run `python3 -m unittest discover -s tests -p 'test_execution_evidence.py' -v` and the existing `test_hybrid_characterization.py` suite. Verify failure identity propagation, nonnegative controlled elapsed costs, nested attempt ownership and capacity rejection without eviction.

## Target-repo adaptation

Choose a target reporting/journal policy and explicitly charge its overhead. The reference ledger is in memory: SIGKILL, os._exit, power loss, clock failure or failed report storage require a separate external journal/supervisor; no crash durability is claimed.

## Failure modes

Timing survives only on the success path; earlier rows are discarded after an exception; failed wall time enters a verified ranking; reporting masks the original failure; a bounded history evicts paid failures to admit new work.

## Rollback trigger

Reject a calibration generation if any attempted observation is lost or misclassified. Fix retention and rerun under a new generation; do not reconstruct missing samples as measured evidence.

## Composition notes

OPT-LIFE-001 establishes completion separately. OPT-ENV-001 binds the context; OPT-TRUST-001 prevents retained bytes from being mistaken for authenticated execution.
