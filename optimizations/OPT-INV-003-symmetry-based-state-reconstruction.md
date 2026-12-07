# OPT-INV-003 — Symmetry-based state reconstruction

**Status:** Implemented reference; bounded exact model, no target performance admission
**Domains:** simulation, numerical kernels, symmetry reduction

## Source evidence

- Repository: [QSOLKCB/INVARIANT](https://github.com/QSOLKCB/INVARIANT), commit a9ab64ac2a4c9cf7eb4d94587f992e89cdf4ad25, tree 37282785dd791dd97c16f4997573a399906c5f93.
- Exact record: [INV-004](https://github.com/QSOLKCB/INVARIANT/blob/a9ab64ac2a4c9cf7eb4d94587f992e89cdf4ad25/invariants/INV-004.md). See [transfer assessment](../sources/INVARIANT-CONVERGENCE.md).
- Apache-2.0 original adaptation in [reference](../examples/invariant_convergence.py); no external donor runtime imported.

### Evidence scope

- Computational model and hypotheses: Exact unnormalized integer arithmetic, centered odd periodic rings 3–63, 0–64 steps, integer coin coefficients |a|,|b| ≤16, not both zero, balanced initial pair.
- Guarantee and quantifiers: For the stated initial relation and reflection-compatible shifts, UJ=-JU and U commutes with negation; v_t=(-1)^t J u_t. All final integer components agree; independent scalar recurrence outputs fall from 4NT to 2NT. Integer bit costs and reconstruction are not included.
- Formal coverage: Integer coin and conditional reflection/shift identities, not a proof of this Python implementation, concrete modular ring identities, normalized real arithmetic or PCM.
- Proof target and toolchain: InvariantFormal.walk_mirror, walk_neg, reconstruction, walk_reconstruction and alternate_period_two; proofs/Invariant.lean blob 333f5379e6d8d87bf16d5daf090c4d1d348def69, Lean 4.33.1.
- Axiom allowance: donor audit allows propext, Quot.sound and Classical.choice; actual named dependencies in its owner receipt. This is distinct from OPT's frozen trust boundary.
- Certificate replay: in pinned INVARIANT checkout, lean proofs/Invariant.lean and uv run --no-project python -m unittest discover -s tests -v.
- Independent replay status: INVARIANT owner reported 28 theorem audits and 31 Python tests on a9ab64ac2a4c9cf7eb4d94587f992e89cdf4ad25; OPT adaptation tests executed separately. No new Lean run here.
- Performance transfer: no production benchmark or portable timing claim.

## Problem

A deterministic recurrence evolves multiple fields even though an operator identity determines one from another.

## Optimization problem contract

- X: exact full reference and invariant-reduced paths
- F: paths satisfying the stated domain and exact observable contract
- f: recurrence output count and complete target elapsed time including reconstruction
- d: minimize subject first to correctness
- C: Final unnormalized integer amplitudes in original site and component order. No floating-point or PCM byte parity claim. The balanced initial relation is required; do not generalize to arbitrary initial states.
- B: bounded reference domain above; target benchmark budget declared before tuning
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

Final unnormalized integer amplitudes in original site and component order. No floating-point or PCM byte parity claim. The balanced initial relation is required; do not generalize to arbitrary initial states.

## Optimization

Evolve only the real field and reconstruct the imaginary field using reflection, coin interchange and parity at observation boundaries. Retain the full recurrence as the exact reference. This is not sparse approximation or a slower control rate.

## Before / after evidence

340 configurations compare full/reduced integer outputs and exact norm; a maximum 63-site, 64-step boundary also passes. The reference counts 16,128 versus 8,064 recurrence outputs at that maximum. The source Mirror Walk recorded signed-zero differences and inconclusive authoring-runtime timing; owner reported a 17.09% reduction for a different Python all-step readout workload, not reproduced here. No target timing measured. See [local receipt](../examples/evidence/invariant-convergence-local.json).

## Validation

Run uv run --no-project python -m unittest discover -s tests -p 'test_invariant_convergence.py' -v. Four focused tests passed in the authoring runtime; complete OPT suite and catalog gate not run locally. See receipt and retained source evidence.

## Target-repo adaptation

Prove operator and initial-state premises for the actual target; include reconstruction, phase-sensitive observations, rounding, memory and lifecycle costs. Keep a full oracle.

## Failure modes

Broken reflection or initial relation, complex coefficients, signed-zero differences, phase branches, reconstruction overhead or an output contract stronger than the proof.

## Rollback trigger

Disable reduced evolution on any premise, full-output parity or resource failure; retain the full recurrence. Do not promote if complete target measurements do not justify it.
