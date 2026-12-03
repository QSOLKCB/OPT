# OPT-ENV-001 — Execution capability-bound identity

**Status:** Implemented reference; synthetic counterexamples only, no target speedup or new formal coverage
**Domains:** CI, test execution, benchmarking, execution-path selection

## Source evidence

- Proposal: [QSOLKCB/OPT issue #13](https://github.com/QSOLKCB/OPT/issues/13), opened 25 November 2026; research directions, not previously established records.
- Source assessment: [YTDLP audit extensions](../sources/YTDLP-AUDIT-EXTENSIONS.md), including the unresolved historical donor boundary.
- Original Apache-2.0 reference: [examples/execution_evidence.py](../examples/execution_evidence.py); no donor executor or audit archive copied.
- Tests: [tests/test_execution_evidence.py](../tests/test_execution_evidence.py). These finite Python checks supply no new Lean theorem coverage.

## Problem

Identical collected work can run differently when dependencies, optional backends, permissions, resource limits, network access or runtime flags differ.

## Optimization problem contract

- X: environment capture and evidence-eligibility policies
- F: policies that bind the complete relevant runtime and capability state to one coherent immutable execution generation
- f: unnecessary recapture/recalibration cost under correct evidence eligibility
- d: minimize
- C: equal workload collections alone never establish equivalent execution capabilities or authorize stale evidence reuse
- B: eight fixed SHA-256 binding components; caller-owned bounded capture budget; no automatic collector in this reference
- S: validate all binding components and emit identity, or reject malformed input; target reuse stops when the generation expires
- Variables: categorical runtime, dependency, configuration, capability and strategy manifests
- Search scope: local policy selection for the declared workload, not a global optimizer
- Objective behavior: deterministic identity; capability discovery and execution timings are host-specific
- Information: black-box caller observations plus declared manifest scope
- Evaluation cost: cheap fixed-size identity construction; actual capture cost is separately charged
- Constraints: complete effective input identity, coherent capture, mutation freshness and resource limits
- Parallelism: sequential reference; capture across concurrent workers needs coherent generation control
- Exactness: exact reference domain and evidence classifications; no approximate qualification

## Preserved contract

An unchanged work manifest does not suppress differences in execution capability. Every admitted change to source, workload, runtime, dependencies, configuration, capabilities, generation or strategy changes the reference binding. The caller remains responsible for accurate and immutable capture.

## Optimization

`Binding` stores digests of complete caller manifests and `execution_identity` binds all eight fields under a versioned boundary. Capabilities include whichever backend availability, environment variables, permissions, affinity, resource hierarchy and external access can affect the target. This reference does not probe a host. Existing hybrid characterization captures more detailed applicable cgroup/runtime state; its `full-work-v1` identity is a different format and is not replaced.

## Before / after evidence

A deterministic counterexample holds the workload digest fixed while changing the capability manifest; the execution identity changes. No controlled target benchmark or portable manifest-capture cost is claimed. The implementation is a reusable qualification mechanism; it does not itself speed up an application. Any target performance claim requires complete paid-lifecycle measurements.

## Validation

Run `python3 -m unittest discover -s tests -p 'test_execution_evidence.py' -v`. Every field independently invalidates the binding; label-like values and malformed digests are rejected. Existing `test_hybrid_characterization.py` tests leaf and ancestor cgroup identity separately.

## Target-repo adaptation

Define all effective capabilities and capture their complete values, including explicit unavailable/unknown states. Keep the source/runtime stable for the full measurement interval. Endpoint equality cannot detect A→B→A mutations; use snapshots, locks or monotonic generations where needed.

## Failure modes

A fingerprint omits optional imports or live limits; manifests represent different moments; hidden host ancestors are treated as unlimited; a digest is mistaken for an authenticated or immutable observation.

## Rollback trigger

Invalidate evidence on any capability/generation change, incoherent or incomplete capture, or current parity failure. Do not silently reuse a stale faster plan.

## Composition notes

OPT-HYBRID-001 and OPT-AUTO-001 require full paid lifecycle evidence as well as identity. OPT-TRUST-001 keeps identity and authenticity separate.
