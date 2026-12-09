# OPT-INV-005 — Endpoint prefix preservation

**Status:** Implemented reference; bounded exact model, owner-reported donor endpoint measurements, no production admission
**Domains:** sequential inference, dependency slicing, exact observation, neural representations

## Source evidence

- Companion [INVARIANT INV-006](https://github.com/QSOLKCB/INVARIANT/blob/1d61562f72a58cfebb5717dea72e67ee22d22e25/invariants/INV-006.md), review candidate [PR #10](https://github.com/QSOLKCB/INVARIANT/pull/10), commit 1d61562f72a58cfebb5717dea72e67ee22d22e25, tree 1a26a8ae0c71c395092ac35c766f6ce590b83cc5. Original experimental ID INV-LATENT-005, distinct from OPT-INV-004 (byte partition refinement).
- TRI-LYRA-006 (2026-12-09), [owner-transcribed observation](https://github.com/QSOLKCB/INVARIANT/blob/1d61562f72a58cfebb5717dea72e67ee22d22e25/evidence/INV-006-owner-observation.json), [Lyra model source](https://github.com/luka0x12/Lyra/blob/aeb08df670382afca3ba6c706b22e745bd165a28/model.py).
- Experiment archive SHA-256 8e2e81817b2388d978691eb05fed07ab1ea2a7122724f8472b03d3518ca0324d; worker 64b8ddfe96e6aa29126152fc95930e97a21a2f13a99b56e43393d945260b1112; scorer a2802bee11d729f70f1cc20a868dba38444a9b30c666cb5ffbd0e1cc5fdb4857. Report SHA-256 16883ed0535926576d387caf606ff8abd9d0a8f017e8bf3c3aad6bdfd92568e5; reported closed manifest sha256:6865726e450cab647a46ef164206894acd6d4827c9436309389fae18d834abe6.
- Credit Luka for Lyra, Apache-2.0 source and CC BY-NC 4.0 released weights. The OPT reference is original Apache-2.0 code. No donor implementation, weights, data or activations copied.

### Evidence scope

- Computational model: at most 64 immutable total maps over four classical integer states; an immutable readout table. Count actual state-transition lookups, not validation, allocation, readout, wall time or GPU instructions. Admission validates the whole plan before optimization.
- Hypotheses / declared domain: finite pure deterministic ordered chain, fixed admitted input and endpoint, fixed readout and all dependencies, no required suffix effects; reference snapshots cannot be mutated by suffix. Neural adaptation requires compatible dtype, autocast, kernels, layout, model mode, shape, input tokens and complete semantic identity.
- Guarantee and quantifiers: for every admitted input and fixed endpoint k, executing only k stages returns the same declared readout as a full-chain observation at k; n−k transitions are omitted. No final-output equivalence without a separate theorem. Exact output, no approximation.
- Formal coverage: written induction in INV-006; separate Lean candidate source is not kernel-checked here. No new theorem coverage of OPT's frozen v1 model.
- Proof target and toolchain: PrefixPreservation.prefix_observation and prefix_readout, proposed in INVARIANT proofs/PrefixPreservation.lean at pinned candidate commit; Lean 4.33.1. No replay executed.
- Axiom allowance: no new dependency claim until the separate Lean audit executes; keep the existing OPT formal trust boundary untouched.
- Certificate replay commands and scope: from OPT root, uv run --no-project python -m unittest discover -s tests -p 'test_endpoint_prefix.py' -v, and python3 scripts/check_catalog.py. For the donor formal model use lean proofs/PrefixPreservation.lean in the pinned INVARIANT checkout. Raw owner GPU archive must be supplied and verified separately; the receipt digest is not a replay command.
- Independent replay status: authoring-container focused Python reference tests passed (five tests, 6,372 finite endpoint/state comparisons); complete repository suite and catalog integrity not run locally. Donor ZIP/worker/scorer inspected, actual GPU archive not independently verified; donor results transcribed from owner output.
- Performance transfer boundary: work-count identity does not bound wall time; donor timings are synchronized endpoint execution only. Include preparation, transfer, readout, calibration, validation, caching, failures and cleanup when qualifying target lifecycle; no generic speedup or production admission.

## Problem

A pipeline continues executing stages after the last dependency of a required intermediate observable. Full-network observation is valuable for analysis, but executing its suffix after a fixed observation point wastes transition work if no other observable needs the suffix.

## Optimization problem contract

- X: complete reference observation and exact prefix path at a fixed admitted depth k
- F: routes preserving the same endpoint, readout, validation and required side-effect/failure semantics
- f: actual transitions, measured target lifecycle latency and memory
- d: minimize costs subject to exact parity and resource bounds
- C: g(x_k) equals the reference full observer's readout at k; all input and plan validation remains required. No final-depth answer substitution or silent change to semantic policy.
- B: four-state reference, maximum 64 stages, exhaustive four-state qualification per plan; predeclared target workload, repetitions and resource cap for future measurement
- S: stop at the fixed endpoint or complete the full reference; reject nonparity, unsupported domain or missing identity; only promote after measured target qualification
- Variables: integer endpoint and categorical execution route
- Search scope: local selection among equivalent execution routes, not retrospective layer tuning
- Objective behavior: deterministic transition counts, noisy hardware latency
- Information: exact dependency theorem plus independent oracle and target measurements
- Evaluation cost: cheap finite reference, potentially expensive target model verification
- Constraints: equality, complete input identity, total stage semantics, resource bounds
- Parallelism: sequential reference, target batching separately qualified
- Exactness: exact admitted observable; numerical tolerances require a separately declared contract

## Preserved contract

Write x_i=f_i(x_(i-1)) and fix the observation g(x_k). Both paths execute the same admitted first k functions; induction gives identical intermediate states. Applying the same g yields identical observations. The reference may execute the suffix, but the candidate may omit it only when no required observation depends on it. Do not drop validation or externally required suffix failures/effects. Numerical parity and exact byte parity are distinct.

## Optimization

Prepare an immutable complete chain and fixed readout. Qualify actual prefix execution against the full observer at the same endpoint, with a separate independent oracle. For a compatible generation, execute only the declared dependency prefix. This reference [Plan/full/prefix/qualify](../examples/endpoint_prefix.py) uses classical four-state tables, with complete plan validation even at depth zero. Qualification is a separate bounded test, not a hidden full replay in every timed invocation. At n=24 and k=11, four state evaluations use 96 versus 44 transition lookups; at k=0, 96 versus zero; at k=24, no work is saved. Counts exclude preparation, Python tuple slicing and allocations.

## Before / after evidence

Owner-reported TRI-LYRA-006 (RTX 5060 Ti, FP32 weights, BF16 autocast, FP32 pooled vectors; 120 held-out texts per checkpoint, alternating paired order, separate warmups):

| Checkpoint / endpoint | Full reference block count | Prefix block count | Full median ms | Prefix median ms | Numeric endpoint parity |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base / block 11 | 2,880 | 1,320 | 10.050318 | 4.670638 | 120/120 |
| Instruct / embeddings | 2,880 | 0 | 10.3868675 | 0.108145 | 120/120 |

Each also reports 24/24 prediction parity against its corresponding same-depth full observer. Final RMSNorm is omitted in both selected prefixes; full final-only reference includes it. Both skip the vocabulary head. Base reports 54.17% fewer scheduled block executions and about 2.15× endpoint timing ratio; Instruct reports all blocks omitted and about 96.05× endpoint ratio. Block counts derive from schedule and executed path structure, not an independent GPU instruction trace. The final-depth timing is a distinct readout workload, not itself evidence of same final predictions. The timing excludes input tensor construction, host transfer, loading, retrieval/scoring and custody. No cold/lifecycle timing or raw sample replay here. Full and prefix arrays were compared numerically, not bytewise. No OPT timing benchmark was run. The finite reference establishes exact integer values and work counts only.

## Validation

Five focused tests cover 6,372 exact endpoint/state comparisons with independent composed tables (chains 0–4 of four binary maps extended by identity on states 2/3), zero/full-depth and 24-stage count controls, noninjective readout, invalid suffix/state, distinct final-answer counterexample and mutation rejection for value/work discrepancies. Focused source tested in authoring container; full repository and catalog gate pending. In a target neural adapter, independently capture both full observer and actual truncated path, compare requested vectors and downstream readout on a frozen corpus, retain invalid cases and record raw repeated timings. Do not promote a policy just because its implementation agrees: Base selected 13/24 and Instruct 10/24 on held-out data, with 10 and 7 wrong nonabstained answers. Semantic admission is separate.

## Target-repo adaptation

Bind the effective weights/tokenizer, exact input IDs/spans, selected depth, model mode, numerical backend and pooling/readout/calibration state to an immutable generation; retain model/config/threshold identities and separate development from fresh evaluation. Select observation depth for a declared accuracy/coverage/unsupported-answer contract before holdout. Compare full same-depth observer and actual prefix under identical execution conditions; use raw timing samples, alternate order, and account for setup/amortization. Do not copy Lyra's depth, speedup or threshold as a universal constant.

## Failure modes

Suffix-dependent output, mutable aliasing, hidden cross-stage effects, exceptions or RNG use, changing weights or execution shapes, numerical drift, validation bypass, incorrect semantic readout, readout/caching overhead, or costly qualification that negates savings. A prefix shortcut may preserve a wrong answer exactly. A full-depth result is not the same contract as a fixed earlier endpoint.

## Rollback trigger

Reject invalid or mismatched generation, unavailable oracle, failed parity or incomplete evidence; do not silently accept another observable or loosen tolerance. Disable prefix promotion if the semantic policy misses its frozen qualification gate or complete lifecycle savings are absent. Keep the same-endpoint reference available, preserve failed measurements, and require separate approval for any changed readout.

## Composition notes

Compose with OPT-ID-001 for semantic identity, OPT-ENV-001 for runtime binding, OPT-INV-002 for admissible work elimination and OPT-FAN-001 for independently qualified reuse. Prefix caching and adaptive exit selection are separate mechanisms; neither follows from fixed-endpoint parity alone. Charge verification and shared setup before measuring performance. No historical proof or release scope changes.
