# OPT Roadmap

## Implemented references — issue #13 and invariant work elimination

The six research observations in [issue #13](https://github.com/QSOLKCB/OPT/issues/13) now have bounded, independently authored references or scoped guidance: OPT-ID-001, OPT-ENV-001, OPT-LIFE-001, OPT-OBS-001, OPT-TRUST-001 and an OPT-CRIT-001 cost/span extension. [OPT-INV-002](optimizations/OPT-INV-002-invariant-gated-work-elimination.md) separately adds the necessary-condition pattern from yt-dlp-enhanced PR #10 without changing frozen OPT-INV-001. See [source assessment](sources/YTDLP-AUDIT-EXTENSIONS.md) and [local characterization](examples/evidence/invariant-elision-characterization.md).

These are **unreleased reference mechanisms and finite counterexamples**, not authenticated donor execution, universal performance results or new theorem coverage. Production adapters still need complete immutable capture, trusted provenance, real descendant supervision, crash-durable reporting where required and target-specific full-lifecycle measurements.

## New implementation — OPT-HYBRID-001 evidence-gated hybrid execution

**Implemented reference for review, not a release or production speedup:** [OPT-HYBRID-001](optimizations/OPT-HYBRID-001-evidence-gated-hybrid-execution.md) integrates a bounded exact DAG executor, immutable evidence ledger, full-work oracle and finite Pareto selection. Optional synthetic characterization evaluates serial, parallel and explicit hybrid partitions; no timing threshold is mandatory. Production adapters, authenticated immutable input capture, hard aggregate memory control, representative target calibration and independent acceptance remain future work. Do not transfer the blocked donor implementation.

## New implementation — OPT-DB-001 SQLite query/index observatory (9 November 2026)

**Implemented for review, not a released speedup:** [OPT-DB-001](optimizations/OPT-DB-001-evidence-gated-sqlite-observatory.md) adds a Python-stdlib, read-only SQLite observatory: bounded JSON workloads, schema/index inventory, EXPLAIN QUERY PLAN, optional explicitly requested full-result-bounded latency sampling, typed result digests and private no-clobber reports. A deterministic synthetic generator and offline adverse-case tests preserve source rows. A normal SQLite `mode=ro` reader may create WAL coordination files; genuine immutable mode is restricted to standalone DELETE snapshots. No live DDL, PRAGMA optimize, VACUUM, schema migration, training or production Trinite runtime change is authorized.

**OPT-DB-002 (future, separate PR):** owner-selected *disposable* verified snapshots; enumerate a tiny predeclared candidate index set; measure full SELECT result parity plus insertion/update latency, WAL/backup size, cold/warm effects and trial budget before recommending a candidate. A scan is not automatically deficient, an index is not automatically beneficial. Keep the canonical original unchanged and never run candidate DDL on the live database.

**OPT-DB-003 (future, separately authorized):** propose reviewable reversible migration scripts only after a candidate passes OPT-DB-002 correctness and measured improvement gates. Retain recovery receipts, rollback procedures and owner permission, without performing automatic deployment.

This roadmap tracks candidate optimization families that are worth promoting into the catalog after their source identity, reusable contract, evidence boundary and target-specific validation are written down. A roadmap entry is **not** a verified optimization record and must not be cited as if it were already part of the catalog.

## Near-term donor mining: VORTEX-N v5.0.0

The VORTEX-N v5.0.0 Zenodo bundle contains three high-signal mechanisms that appear distinct from the existing GALAXY-derived records. The goal is to preserve the reusable mechanism while refusing to promote donor-specific dimensions, buffer layouts, workgroup sizes, matching counts, receipt sizes or benchmark numbers as universal settings.

Before any of these become catalog records, add a pinned VORTEX-N source note with the relevant release/DOI/commit identity, licensing boundary, exact donor files/sections, and a clear statement of which observations are implementation evidence versus target-independent claims.

### Candidate: `OPT-CONFLICT-001` — Conflict-free dependency partitioning

**Problem:** logically independent work is forced through atomics, locks, collision arbitration or serialized mutation because some operations can touch the same state.

**Reusable mechanism:** build or derive a conflict/dependency graph over each operation's complete read set, write set and externally observable effects; partition operations into independent sets such as matchings/color classes; and execute one phase in parallel only when it contains no write/write, write/read, read/write or observable-effect hazards.

**Why it looks promising:** this can replace runtime contention with an explicit scheduling transform. The pattern is applicable to graph processing, mesh/constraint updates, particle or interaction systems, sparse mutation, schedulers and other workloads where write conflicts are structurally knowable.

**Evidence gate before promotion:**

- prove the partition removes all declared write/write, write/read, read/write and observable-effect hazards for the operation model;
- compare scalar/serial and partitioned-parallel execution against the same canonical/reference semantics, including ordering where observable;
- measure scheduling/partition overhead as well as lock/atomic reduction;
- test skewed or adversarial graphs where the number of phases grows;
- do not assume the donor's number of matchings or graph topology transfers to another target.

### Candidate: `OPT-RESIDENT-001` — Accelerator-resident double-buffered execution

**Problem:** iterative accelerator workloads repeatedly pay host/device transfer, allocation, synchronization or read/write hazard costs even though most state is reused from one iteration to the next.

**Reusable mechanism:** keep the hot iterative working set resident on the accelerator and separate current/next state with explicit ping-pong or equivalent double buffering. Reuse resident allocations across rounds and cross the host/device boundary only when the public contract requires it.

**Why it looks promising:** this attacks transfer and lifecycle overhead while also making read-state/write-next-state ownership explicit. It composes naturally with local/shared-memory staging inside a workgroup and with compact readback after the resident computation finishes.

**Evidence gate before promotion:**

- compare lifecycle-adjusted runtime with a transfer-heavy or reallocation baseline;
- account for retained accelerator memory as a real resource cost;
- verify exact or declared-tolerance parity across many iterations;
- validate buffer-generation ownership so stale or partially written state cannot leak across rounds;
- test small workloads where residency overhead or retained memory is not justified;
- treat workgroup size, buffer shape and donor memory layout as target-specific.

### Candidate: `OPT-READBACK-001` — Device-side aggregation and compact readback

**Problem:** a caller transfers a large accelerator-resident state back to the host merely to compute a much smaller verification, summary or decision payload.

**Reusable mechanism:** aggregate evidence where the data already lives, then transfer only the smallest result needed by the external contract—for example counts, histograms, extrema, mismatch summaries, digests/receipts or other bounded evidence rather than the full state.

**Why it looks promising:** this turns readback volume into an explicit optimization target and can remove a bandwidth/synchronization boundary without changing the underlying computation.

**Evidence gate before promotion:**

- define exactly which host-visible questions the compact evidence must answer;
- prove the aggregate is sufficient for that contract rather than merely convenient;
- compare full-state readback with device-side reduction plus compact transfer;
- include reduction-kernel cost, synchronization and transfer latency in the objective;
- retain full-output comparison paths where exact element-level validation is required;
- do not treat a donor-specific receipt size or reduction schema as portable.

## Supporting mechanisms to keep as composition/validation notes for now

### Topology-aligned cooperative workgroups

Map one self-contained logical unit to one cooperative workgroup and stage its hot local state in workgroup/shared memory when that reduces global-memory traffic and synchronization. This is likely to compose with `OPT-RESIDENT-001`, but it should not become a separate record until there is evidence that the mapping itself—not merely residency or data layout—delivers a distinct reusable win.

### Deterministic procedural control regeneration

Regenerate deterministic control/schedule state from compact seeds or round/cell identities instead of storing and transferring a large precomputed schedule when arithmetic is cheaper than memory traffic. Keep this as a candidate composition technique until a controlled comparison isolates its memory/bandwidth benefit and proves replay equivalence.

### Exact inverse/replay verification

Where an optimized transformation is reversible, use forward-then-inverse replay as supplementary correctness evidence and require restoration of the original state under the declared exactness contract. Also require a forward-result oracle—direct parity with a trusted reference output or independent semantic invariants—so mutually consistent forward/inverse defects cannot pass merely because they round-trip. This is valuable validation guidance, but it is not automatically a performance optimization and should not be promoted as one without an independent objective win.

## Mathematical donor research: OpenAI math

The pinned assessment is [sources/OPENAI-MATH.md](sources/OPENAI-MATH.md). `OPT-STREAM-001` contains exact pair/full-join references and a separate residue-filtered pair API, with independent oracles and local pair/join/modular characterizations. Modular filtering preserves actual-sum/index order and duplicates; it does not implement a randomized Subset Sum solver. Mathematical/target claims beyond these references remain separately scoped by [EVIDENCE-SCOPE.md](EVIDENCE-SCOPE.md).

### Candidate: bounded-description dynamic programming

Explore whether a target's repeated subproblems can be represented by small boundary/interface descriptions, with a recurrence that is sound and complete under a declared domain. Family 124 supplies a three-identical-machine, unit-job scheduling example; its polynomial bound has degree 150020. It does not supply a practical generic worker scheduler. Before promotion, isolate a tractable target recurrence, retain all predecessor/interface information needed for reconstruction, compare exact outcomes with exhaustive small-domain oracles, measure state-generation/transition/reconstruction costs, and demonstrate a target objective win. Arbitrary job durations or worker counts require new arguments.

### Candidate: online placement with explicit movement costs

Family 110's randomized k-server results motivate studying placement/migration when the target has a genuine metric movement objective. First define whether requests are oblivious, which movement and service costs are charged, how initialization and additive terms are bounded, and whether a randomized policy fits the correctness contract. Compare with a target baseline and offline small-instance oracle; measure preprocessing, per-request work, memory and actual service latency. A movement-competitive ratio is not cache hit-rate, cache-capacity or wall-time evidence, and the donor's additive constant need not be practical.

### Deferred algorithm claims

Matrix multiplication and exact Fourier exponents remain arithmetic-model donors, not native CPU/DSP replacements. Query-efficient log-concave sampling permits unrestricted computation between queries and has narrow conditioning/oracle assumptions. Dimension-reduction existence claims do not provide a measured executable embedding. Revisit these only with a faithful implementation, explicit precision/cost model and target-specific correctness plus full lifecycle measurements. Do not add catalog records solely because a headline asymptotic bound appears better.

## Promotion rule

A roadmap candidate becomes a catalog record only when it has:

1. a concrete source identity and provenance note;
2. a complete `P = (X, F, f, d, C, B, S)` contract;
3. all required problem-classification fields;
4. a preserved-contract statement and explicit failure/rollback boundaries;
5. before/after evidence or an explicit no-benchmark statement;
6. validation that tests the mechanism's own failure modes rather than only the happy path; and
7. no donor constant promoted as a universal default without target evidence.

The intended progression for the VORTEX-N-derived work is:

**reduce conflicts → localize/cooperate → keep state resident → reduce before transfer**

This complements the GALAXY-derived progression already in the catalog:

**data layout → ISA exploitation → persistent execution → empirical runtime selection**
