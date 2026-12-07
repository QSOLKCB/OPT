# OPT-INV-004 — Monotonic prefix partition refinement

**Status:** Implemented reference; bounded exact model, no target performance admission
**Domains:** deduplication, exact verification, immutable content

## Source evidence

- Repository: [QSOLKCB/INVARIANT](https://github.com/QSOLKCB/INVARIANT), commit a9ab64ac2a4c9cf7eb4d94587f992e89cdf4ad25, tree 37282785dd791dd97c16f4997573a399906c5f93.
- Exact record: [INV-005](https://github.com/QSOLKCB/INVARIANT/blob/a9ab64ac2a4c9cf7eb4d94587f992e89cdf4ad25/invariants/INV-005.md). See [transfer assessment](../sources/INVARIANT-CONVERGENCE.md).
- Apache-2.0 original adaptation in [reference](../examples/invariant_convergence.py); no external donor runtime imported.

### Evidence scope

- Computational model and hypotheses: Immutable indexed byte strings, up to 128 entries of 1 MiB each, block size 1–65,536; logical bytes sliced, not disk I/O.
- Guarantee and quantifiers: Equal longer prefixes imply equal shorter prefixes for every pair; partitions only split. Singleton suffixes cannot restore equality. Exact complete partition including singletons; no hash-only admission.
- Formal coverage: Fixed-length finite byte functions and prefix lemmas; not a proof of the Python grouping implementation, live filesystem snapshot or policy.
- Proof target and toolchain: InvariantFormal.prefix_monotonic, irreversible_exclusion, prefix_refine, full_prefix_equality and isolation_not_transitive; proofs/Invariant.lean blob 333f5379e6d8d87bf16d5daf090c4d1d348def69, Lean 4.33.1.
- Axiom allowance: donor audit allows propext, Quot.sound and Classical.choice; actual named dependencies in its owner receipt. This is distinct from OPT's frozen trust boundary.
- Certificate replay: in pinned INVARIANT checkout, lean proofs/Invariant.lean and uv run --no-project python -m unittest discover -s tests -v.
- Independent replay status: INVARIANT owner reported 28 theorem audits and 31 Python tests on a9ab64ac2a4c9cf7eb4d94587f992e89cdf4ad25; OPT adaptation tests executed separately. No new Lean run here.
- Performance transfer: no production benchmark or portable timing claim.

## Problem

Exact duplicate confirmation repeatedly accesses representatives and reads suffixes of already excluded candidates.

## Optimization problem contract

- X: exact full reference and invariant-reduced paths
- F: paths satisfying the stated domain and exact observable contract
- f: logical byte accesses, temporary storage and measured target lifecycle cost
- d: minimize subject first to correctness
- C: All exact content classes, including singleton identities, ordered by first original index with members in original order. Input bytes immutable. Pairwise action eligibility is not content equivalence.
- B: bounded reference domain above; production I/O budget must be separately declared
- S: complete bounded oracle comparison or reject; target promotion requires material lifecycle improvement
- Variables: categorical path choice and bounded integer workload dimensions
- Search scope: local reference-path selection
- Objective behavior: deterministic work counts, noisy target runtime
- Information: exact mathematical relationship and independent conformance evidence
- Evaluation cost: bounded finite reference, potentially expensive target workloads
- Constraints: exact semantics, immutable inputs where required, bounded resources
- Parallelism: sequential reference
- Exactness: exact admitted-domain output, no approximation

## Preserved contract

All exact content classes, including singleton identities, ordered by first original index with members in original order. Input bytes immutable. Pairwise action eligibility is not content equivalence.

## Optimization

Group by length; refine each active cohort by exact next-block bytes; discard singleton cohorts from future block access. Hash collisions in dictionaries still require exact byte equality. For identical n≥2 entries, modeled star accesses 2(n-1)L versus nL. Distinct from a single discriminator pass: exclusion is progressively refined.

## Before / after evidence

8,403 finite cases match an independent whole-byte oracle; 64 identical 1 MiB logical entries access 64 MiB in the candidate versus 126 MiB in the source star model (49.21% fewer). Two-entry savings are zero; no actual file reads or disk timing measured. Temporary block-key payload at most 8 MiB, excluding Python overhead and input storage. See [local receipt](../examples/evidence/invariant-convergence-local.json).

## Validation

Run uv run --no-project python -m unittest discover -s tests -p 'test_invariant_convergence.py' -v. Four focused tests passed in the authoring runtime; complete OPT suite and catalog gate not run locally. See receipt and retained source evidence.

## Target-repo adaptation

Establish immutable content epoch independently, preserve ordering, failures, complete exact reads for positives and action policies. Bound descriptors and memory; measure cold/warm I/O with a real donor oracle.

## Failure modes

Mutable representatives, short/failed reads, hash-only matches, nontransitive isolation policies, block hashing overhead and many small cohorts.

## Rollback trigger

Reject uncertain content or read errors; use the exact reference and preserve eligibility separately. Never authorize destructive actions from this model.
