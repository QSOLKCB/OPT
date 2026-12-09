# Optimization Catalog

## Quick decision table

| Bottleneck / problem shape | First record to inspect | Core idea |
| --- | --- | --- |
| Deterministic tests/sweeps dominate runtime | [OPT-PY-001](optimizations/OPT-PY-001-deterministic-test-execution.md) | Reduce redundant/high-cost work while keeping coverage semantics |
| Same expensive result is recomputed at a proven-equivalent state | [OPT-INV-001](optimizations/OPT-INV-001-invariant-driven-reuse.md) | Prove equivalence, then reuse |
| Lean dependency reconstruction dominates CI | [OPT-LEAN-001](optimizations/OPT-LEAN-001-trust-preserving-lean-ci.md) | Verify reusable dependency state; rebuild current project source |
| Independent work can execute concurrently | [OPT-PAR-001](optimizations/OPT-PAR-001-bounded-parallel-execution.md) | Bound workers and prove scalar/parallel equivalence |
| Slow control state is inside a high-rate numerical/audio loop | [OPT-DSP-001](optimizations/OPT-DSP-001-control-rate-sparse-vector-dsp.md) | Separate rates, sparse-evaluate, vectorize |
| Inputs are unchanged but pipeline stages rerun | [OPT-INC-001](optimizations/OPT-INC-001-signature-bound-incremental-execution.md) | Bind work to complete input signatures and persist only successful state |
| Many simultaneous callers request identical not-yet-computed work | [OPT-COAL-001](optimizations/OPT-COAL-001-concurrent-duplicate-work-coalescing.md) | One in-flight computation, many waiters |
| Integer sets alternate between sparse and dense regions | [OPT-SET-001](optimizations/OPT-SET-001-density-adaptive-compact-sets.md) | Density-adaptive representation with exact set algebra |
| One global lock/counter/runtime domain serializes independent work | [OPT-CONT-001](optimizations/OPT-CONT-001-partitioned-coordination-domains.md) | Partition coordination while preserving the global invariant |
| Same deterministic transform is repeated for every consumer/replay | [OPT-FAN-001](optimizations/OPT-FAN-001-shared-materialization-fanout.md) | Materialize once, reuse many times |
| Expensive parameter evaluations are being guessed or exhaustively swept | [OPT-SEARCH-001](optimizations/OPT-SEARCH-001-budget-aware-adaptive-search.md) | Adaptive, budget-aware search over the declared problem contract |
| Exactness may be traded inside an explicit quality envelope | [OPT-APPROX-001](optimizations/OPT-APPROX-001-contract-bounded-approximation.md) | Bound the error/degradation and the resource cost together |
| Expensive stages consume candidates later discarded | [OPT-REDUCE-001](optimizations/OPT-REDUCE-001-early-working-set-reduction.md) | Reduce the working set before composition |
| Non-critical work delays the dependency chain users actually wait on | [OPT-CRIT-001](optimizations/OPT-CRIT-001-critical-path-prioritization.md) | Prioritize the critical path; speculate/defer deliberately |
| Small performance regressions accumulate unnoticed | [OPT-BUDGET-001](optimizations/OPT-BUDGET-001-performance-regression-budgets.md) | Guard stable performance expectations in CI |
| Discrete search space is huge but optimistic bounds are available | [OPT-PRUNE-001](optimizations/OPT-PRUNE-001-bound-driven-search-space-pruning.md) | Prune regions that provably cannot beat the incumbent |
| A deterministic hot loop is not exploiting useful host vector instructions | [OPT-SIMD-001](optimizations/OPT-SIMD-001-evidence-gated-native-autovectorization.md) | Reshape for autovectorization, prove parity, inspect codegen, then measure native benefit |
| Large AoS traversal wastes cache/memory and only a bounded hot subset is needed at once | [OPT-SOA-001](optimizations/OPT-SOA-001-worker-local-soa-tiling.md) | Transform bounded per-worker tiles into SoA and reuse cache-local scratch |
| Repeated parallel runs keep paying thread/buffer startup or misuse SMT topology | [OPT-POOL-001](optimizations/OPT-POOL-001-persistent-topology-aware-worker-pools.md) | Persist workers/buffers and choose physical/logical worker policy explicitly |
| Several exact execution paths trade places across hosts or workload shapes | [OPT-AUTO-001](optimizations/OPT-AUTO-001-calibrated-host-aware-path-promotion.md) | Calibrate bounded candidates, include lifecycle cost, require margin and fail-closed oracle parity |
| Setup costs or mixed dependency/granularity change the serial/parallel crossover | [OPT-HYBRID-001](optimizations/OPT-HYBRID-001-evidence-gated-hybrid-execution.md) | Eliminate equivalent redundant preparation, compare verified complete lifecycles, retain serial near ties |
| Reuse cache repeatedly evicts expensive states before their next reuse | [OPT-CACHE-001](optimizations/OPT-CACHE-001-working-set-aware-cache-capacity.md) | Size/manage retention against the measured reuse working set and resource budget |
| Materialized combinations or equal-key joins exceed working memory | [OPT-STREAM-001](optimizations/OPT-STREAM-001-bounded-replayable-pair-streams.md) | Heap-stream indexed occurrences and replay oversized ties through a bounded buffer |
| SQLite queries need index/plan evidence before safe tuning | [OPT-DB-001](optimizations/OPT-DB-001-evidence-gated-sqlite-observatory.md) | Inspect schema/plans read-only; optionally measure bounded SELECT baselines without authorizing DDL |
| Competing feasible designs trade frame time, memory and quality with no agreed scalar weights | [OPT-PARETO-001](optimizations/OPT-PARETO-001-bounded-pareto-frontier.md) | Select exactly the nondominated designs from a bounded measured ledger, retaining all ties |
| Presentation labels or equal collection counts authorize unsafe reuse | [OPT-ID-001](optimizations/OPT-ID-001-semantic-identity-before-reuse.md) | Define complete semantic equivalence before reuse |
| Same workload collection runs under different optional capabilities | [OPT-ENV-001](optimizations/OPT-ENV-001-execution-capability-bound-identity.md) | Bind complete runtime, capability and coherent-generation manifests |
| Successful process exit conceals missing or unfinished tasks | [OPT-LIFE-001](optimizations/OPT-LIFE-001-workload-completion-boundaries.md) | Check exact task coverage, outcomes, exit and teardown together |
| Exceptions discard previous samples or failed-attempt costs | [OPT-OBS-001](optimizations/OPT-OBS-001-retain-unsuccessful-measurements.md) | Append before work; retain timing on failure and report from finally |
| A matching report hash is mistaken for authentic execution | [OPT-TRUST-001](optimizations/OPT-TRUST-001-integrity-is-not-authenticity.md) | Verify bytes and qualify producer trust separately |
| Cheap exact fields already exclude duplicate full identities | [OPT-INV-002](optimizations/OPT-INV-002-invariant-gated-work-elimination.md) | Count necessary discriminators and elide singleton identity construction |
| Independent recurrence components are reconstructible by symmetry | [OPT-INV-003](optimizations/OPT-INV-003-symmetry-based-state-reconstruction.md) | Evolve fewer independent fields; reconstruct exact observations |
| Repeated exact confirmation accesses and already excluded suffixes | [OPT-INV-004](optimizations/OPT-INV-004-monotonic-prefix-partition-refinement.md) | Refine exact prefix classes; stop singleton suffix work |
| Fixed intermediate observable does not require downstream stages | [OPT-INV-005](optimizations/OPT-INV-005-endpoint-prefix-preservation.md) | Execute only the admitted dependency prefix; verify the same endpoint |

Before selecting a record, define the target problem using [`OPTIMIZATION-PROBLEM.md`](OPTIMIZATION-PROBLEM.md).

## Frozen v1 records

### OPT-PY-001 — Deterministic test execution

**Status:** Verified mechanism; historical performance context incomplete.

QEC combined minimal fixtures, vectorized assertions, bounded deterministic caching, convergence/cycle early exit, smaller high-cost sweeps, lower safe iteration/trial counts, and repeated-work removal. Historical timings remain source observations, not transferable targets.

### OPT-INV-001 — Invariant-driven computation reuse

**Status:** Verified mechanism; historical performance context incomplete.

QEC encoded a baseline equivalence, tested exact equality and reused a proven-equivalent baseline result rather than rerunning the benchmark.

### OPT-LEAN-001 — Trust-preserving Lean CI

**Status:** Verified on source PR; timing observations are environment-scoped.

Separates source-state identity from compiled dependency artifacts, verifies reuse, rebuilds current project source, and keeps cold reconstruction claims separate.

### OPT-PAR-001 — Bounded parallel execution

**Status:** Verified, environment-specific.

Compares scalar and worker-count variants, checks output invariants and treats measured effective parallelism as evidence rather than assuming requested workers were used.

### OPT-DSP-001 — Control-rate sparse vector DSP

**Status:** Implemented reference for control-rate/sparse/vector patterns; approximation/native ideas partly proposed.

Precompute static state, evolve slow control state less often, evaluate sparse couplings and batch/vectorize hot numerical work.

The five records above are the immutable v1.0.0 formalized catalog. Their Lean model remains pinned; post-v1 records below do not silently alter it.

## Post-v1 records

### OPT-INC-001 — Signature-bound incremental execution
Persist complete effective-input identity after successful work and skip a stage only while that identity and required outputs remain valid.

### OPT-COAL-001 — Concurrent duplicate-work coalescing
Merge equivalent simultaneous misses into one in-flight computation instead of letting a thundering herd duplicate upstream work.

### OPT-SET-001 — Density-adaptive compact sets
Partition an integer domain and use sparse or bitmap-like containers according to local density while keeping exact set semantics.

### OPT-CONT-001 — Partitioned coordination domains
Replace one hot global coordination point with independently advancing domains while preserving required cross-domain invariants.

### OPT-FAN-001 — Shared materialization for fan-out and replay
Perform a deterministic transform once at the production boundary, persist/retain it when justified, and reuse it across consumers and replay.

### OPT-SEARCH-001 — Budget-aware adaptive parameter search
Classify the optimization problem, maintain a trial ledger, adapt future evaluations from observations, and stop under an explicit evaluation/resource budget.

### OPT-APPROX-001 — Contract-bounded approximation
Permit approximation only when the interface/scientific contract explicitly defines an error or degradation envelope and a reference path exists where practical.

### OPT-REDUCE-001 — Early working-set reduction
Push semantics-preserving filtering/culling/selection ahead of joins, rendering, simulation, DSP or other expensive composition.

### OPT-CRIT-001 — Critical-path prioritization
Prioritize work on the true latency dependency chain; prefetch/precompute likely-soon work only when justified; defer non-critical work.

### OPT-BUDGET-001 — Performance regression budgets
Protect a stable benchmark expectation with an environment-scoped, variance-aware CI budget rather than relying on remembered performance.

### OPT-PRUNE-001 — Bound-driven search-space pruning
Maintain a feasible incumbent, derive optimistic bounds for subregions, and discard regions that provably cannot improve the incumbent.

### OPT-SIMD-001 — Evidence-gated native autovectorization
Expose independent batch lanes to the compiler, compare portable/native builds from identical source, prove exact parity and inspect emitted instructions before integrating a measured specialized path.

### OPT-SOA-001 — Worker-local SoA tiling
Transform only bounded worker-local chunks of a large AoS population into hot-field SoA tiles, reuse local scratch, and retain deterministic reference/reduction semantics.

### OPT-POOL-001 — Persistent topology-aware worker pools
Create workers and local buffers once for repeated dispatches, expose physical/logical worker policy explicitly, and account for lifecycle amortization rather than timing only the steady-state kernel.

### OPT-AUTO-001 — Calibrated host-aware path promotion
Choose among already-correct execution paths using workload-shaped live calibration, lifecycle-aware scoring, a material promotion margin and full-work fail-closed oracle verification.

### OPT-CACHE-001 — Working-set-aware cache capacity
Keep useful reusable states resident until their next reuse when the measured benefit justifies the memory/resource cost; treat cache capacity, admission and eviction as workload/topology-specific policy rather than universal constants.

### OPT-STREAM-001 — Bounded replayable pair streams

An exact integer reference enumerates pair products and full equal-sum Cartesian joins without retaining the entire product or large tie groups. A separate residue-filtered API generates only eligible indexed pairs while preserving actual-sum/index order; congruence is not exact equality. Local pair-allocation, [full-join](examples/evidence/pair-join-characterization.md), and [modular-filtering](examples/evidence/modular-pair-stream-characterization.md) characterizations document workload-dependent memory/latency tradeoffs, including setup/allocation regressions. Target performance and external formal proof replay remain unestablished. Account for snapshots, regeneration, bucketing and consumer-retained output.

### OPT-DB-001 — Evidence-gated SQLite observatory

A first-party Python standard-library inspector inventories SQLite schema/indexes, uses deny-by-default query admission and EXPLAIN QUERY PLAN for up to 16 parameterized SELECTs, and optionally hashes complete bounded result streams with retained latency samples. It creates owner-private 0600 report files and refuses production DDL, schema tuning, output truncation and unsafe SQL. The default is **explain-only**, and even measured results are *baseline evidence*, not demonstrated index optimization. The companion synthetic fixture and offline tests require no real database content. A read-only live WAL connection can create coordination sidecars; use immutable mode only for a genuinely frozen standalone snapshot.

### OPT-PARETO-001 — Bounded deterministic Pareto-frontier selection

A Python standard-library reference computes strict Pareto nondominance over a finite, prevalidated ledger (2–8 objectives; up to 4096 candidates). Mixed minimize/maximize metrics, ties, infeasible records, exact integer comparison and source ordering are explicit. This is an **observed frontier**, not an optimizer, globally complete proof, or measured speedup. See [MIT Press source note](sources/ALGORITHMS-FOR-OPTIMIZATION-2026.md).

### OPT-HYBRID-001 — Evidence-gated hybrid execution

A first-party bounded synthetic executor and deterministic evidence selector preserve canonical order, dependencies and independent full-work correctness across serial, process-parallel and hybrid plans. Current source/workload/runtime identity, budgets, complete lifecycle accounting and a material margin precede promotion. The optional benchmark retains losing samples; [YTDLP-AUDIT-001](sources/YTDLP-AUDIT-001.md) is historical motivation, not a verified production donor. See [OPT-HYBRID-001](optimizations/OPT-HYBRID-001-evidence-gated-hybrid-execution.md).

### OPT-ID-001 — Semantic identity before reuse

Define complete semantic equivalence before reuse. See [OPT-ID-001](optimizations/OPT-ID-001-semantic-identity-before-reuse.md) for the bounded original reference, finite tests and evidence limitations. Implemented reference status does not imply target speedup or new formal proof.

### OPT-ENV-001 — Execution capability-bound identity

Bind complete runtime, capability and coherent-generation manifests. See [OPT-ENV-001](optimizations/OPT-ENV-001-execution-capability-bound-identity.md) for the bounded original reference, finite tests and evidence limitations. Implemented reference status does not imply target speedup or new formal proof.

### OPT-LIFE-001 — Workload completion boundaries

Check exact task coverage, outcomes, exit and teardown together. See [OPT-LIFE-001](optimizations/OPT-LIFE-001-workload-completion-boundaries.md) for the bounded original reference, finite tests and evidence limitations. Implemented reference status does not imply target speedup or new formal proof.

### OPT-OBS-001 — Retain unsuccessful measurements

Append before work; retain timing on failure and report from finally. See [OPT-OBS-001](optimizations/OPT-OBS-001-retain-unsuccessful-measurements.md) for the bounded original reference, finite tests and evidence limitations. Implemented reference status does not imply target speedup or new formal proof.

### OPT-TRUST-001 — Evidence integrity is not authenticity

Verify bytes and qualify producer trust separately. See [OPT-TRUST-001](optimizations/OPT-TRUST-001-integrity-is-not-authenticity.md) for the bounded original reference, finite tests and evidence limitations. Implemented reference status does not imply target speedup or new formal proof.

### OPT-INV-002 — Invariant-gated work elimination

Count necessary discriminators and elide singleton identity construction. See [OPT-INV-002](optimizations/OPT-INV-002-invariant-gated-work-elimination.md) for the bounded original reference, finite tests and evidence limitations. Implemented reference status does not imply target speedup or new formal proof.

Issue #13 also extends OPT-CRIT-001: measure actual work costs and dependency span rather than equating task counts with cost. These additions do not validate the earlier blocked donor execution.

### OPT-INV-003 — Symmetry-based state reconstruction

Evolve fewer independent fields; reconstruct exact observations. See [OPT-INV-003](optimizations/OPT-INV-003-symmetry-based-state-reconstruction.md) and [INVARIANT transfer assessment](sources/INVARIANT-CONVERGENCE.md). Bounded exact reference only; target performance not established.

### OPT-INV-004 — Monotonic prefix partition refinement

Refine exact prefix classes; stop singleton suffix work. See [OPT-INV-004](optimizations/OPT-INV-004-monotonic-prefix-partition-refinement.md) and [INVARIANT transfer assessment](sources/INVARIANT-CONVERGENCE.md). Bounded exact reference only; target performance not established.

### OPT-INV-005 — Endpoint prefix preservation

Eliminate a pure sequential suffix only for an independently specified fixed-endpoint readout. See [OPT-INV-005](optimizations/OPT-INV-005-endpoint-prefix-preservation.md). Numeric parity, task quality and measured target lifecycle speed are separate gates; the historical Lean model is unchanged.

## Mathematical evidence

Use [EVIDENCE-SCOPE.md](EVIDENCE-SCOPE.md) to state the computational model, hypotheses, guarantee, formal coverage, permitted axioms and independent replay status. The [OpenAI donor assessment](sources/OPENAI-MATH.md) adopts a narrow streaming mechanism and evidence practices while keeping the headline algorithm claims outside OPT's target performance guarantees.

## Composition guidance

Optimizations compose only when their semantic and resource models compose.

- process parallelism plus BLAS/NumPy/native threads can oversubscribe CPUs;
- coalescing reduces duplicate identical work while adaptive search may instead need to diversify independent in-flight experiments;
- a compact representation may make a formerly remote problem feasible in memory, changing the architecture rather than merely reducing bytes;
- critical-path speculation can steal resources from the path it was intended to accelerate;
- approximation must never leak into an API whose callers still assume exact semantics;
- adaptive search can lose information efficiency when parallel batches are too wide;
- performance budgets require controlled environments or statistically defensible noise handling;
- pruning is valid only when the bound is sound;
- SIMD and thread-level parallelism can move the bottleneck to memory bandwidth or CPU frequency limits;
- SoA tiling and persistent pools multiply worker-local storage by worker count, so cache/RSS behavior must be re-measured together;
- host-auto selection must calibrate only candidates that already satisfy their own correctness contracts and must not convert a selector heuristic into a universal hardware ranking;
- cache-capacity tuning must measure the active reuse working set and total reconstruction cost while enforcing memory/resource limits; fixing thrash by making a cache effectively unbounded merely moves the failure boundary.
- streamed enumeration reduces retained intermediates but still pays for every required output; replay may dominate at small buffer sizes, and consumers or parallel workers can restore the memory bottleneck.

- hybrid scheduling composes with host-auto and Pareto selection only when all candidates share a full paid lifecycle and exact oracle; eliminate redundant preparation before parallelism.

Prefer one measured bottleneck removal at a time, then re-profile and reconsider the problem contract.
