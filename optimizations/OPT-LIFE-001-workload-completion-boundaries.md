# OPT-LIFE-001 — Workload completion boundaries

**Status:** Implemented reference; synthetic counterexamples only, no target speedup or new formal coverage
**Domains:** worker pools, test runners, asynchronous execution, evidence admission

## Source evidence

- Proposal: [QSOLKCB/OPT issue #13](https://github.com/QSOLKCB/OPT/issues/13), opened 25 November 2026; research directions, not previously established records.
- Source assessment: [YTDLP audit extensions](../sources/YTDLP-AUDIT-EXTENSIONS.md), including the unresolved historical donor boundary.
- Original Apache-2.0 reference: [examples/execution_evidence.py](../examples/execution_evidence.py); no donor executor or audit archive copied.
- Tests: [tests/test_execution_evidence.py](../tests/test_execution_evidence.py). These finite Python checks supply no new Lean theorem coverage.

## Problem

A parent process can return zero while work is missing, cancelled, detached, failed or still being drained. Timing only process return can reward incomplete work.

## Optimization problem contract

- X: completion predicates and timing boundaries for the declared workload
- F: predicates requiring the exact expected task set, admissible terminal outcomes, observed successful process exit and completed teardown
- f: complete-work latency including dispatch, drain, result collection and teardown
- d: minimize
- C: no missing, duplicate or unknown outcomes; only predeclared skips are admissible; failures cannot become successful timing samples
- B: at most 256 unique expected task IDs and 256 outcomes per assessment
- S: classify the supplied bounded observations as complete, incomplete or failed; never wait implicitly or infer absent evidence
- Variables: categorical completion and skip policies over finite observed tasks
- Search scope: local policy selection for the declared workload, not a global optimizer
- Objective behavior: deterministic classification; actual completion latency is noisy
- Information: black-box producer observations of exit, outcomes and teardown
- Evaluation cost: cheap bounded coverage checks; real drain/teardown costs remain in target timings
- Constraints: exact coverage, terminal outcomes, skip permission, teardown and process status
- Parallelism: sequential assessment of potentially asynchronous producer outcomes
- Exactness: exact reference domain and evidence classifications; no approximate qualification

## Preserved contract

Every expected occurrence uses its own stable execution token. Outcomes may arrive in any order, while missing/unsuccessful diagnostics follow expected order. Exit zero alone never establishes completion. A complete classification still needs an independent correctness oracle before promotion.

## Optimization

`assess_completion` joins exact expected IDs, per-task outcomes, exit observation and teardown state. Failed outcomes or nonzero exit classify as failed. Missing tasks, cancellation, unobserved exit or unfinished teardown classify as incomplete. A skipped task is admissible only under predeclared permission. Invalid or duplicated outcome identities raise rather than being silently counted.

## Before / after evidence

Synthetic cases show zero exit plus a missing task is incomplete; equal counts with duplicate or foreign IDs are rejected. No target latency or teardown-speedup benchmark has been run. The implementation is a reusable qualification mechanism; it does not itself speed up an application. Any target performance claim requires complete paid-lifecycle measurements.

## Validation

Run `python3 -m unittest discover -s tests -p 'test_execution_evidence.py' -v`. Cases cover partial success, duplicate/unknown outcomes, reordered arrivals, signal/nonzero exit, allowed/disallowed skips, cancellation and incomplete teardown.

## Target-repo adaptation

Specify what drain, child lifetime, buffered output, cleanup and external commitment mean for the target. Supervise descendants and set bounded cancellation/cleanup rules in the actual runner; this pure function does not observe or terminate processes.

## Failure modes

The producer lies or emits premature success; expected IDs are incomplete; tasks share an occurrence token; cleanup is asserted before children finish; skip permission is decided after seeing results.

## Rollback trigger

Reject successful performance claims whenever exact coverage or the lifecycle boundary is unestablished. Preserve the incomplete observation and repair the producer before recalibration.

## Composition notes

OPT-OBS-001 retains failed/incomplete attempts. OPT-HYBRID-001 compares full-work timings and separately verifies outcomes. OPT-TRUST-001 governs producer trust.
