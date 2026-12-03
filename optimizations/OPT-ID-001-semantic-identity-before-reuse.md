# OPT-ID-001 — Semantic identity before reuse

**Status:** Implemented reference; synthetic counterexamples only, no target speedup or new formal coverage
**Domains:** deduplication, test collection, incremental builds, evidence selection

## Source evidence

- Proposal: [QSOLKCB/OPT issue #13](https://github.com/QSOLKCB/OPT/issues/13), opened 25 November 2026; research directions, not previously established records.
- Source assessment: [YTDLP audit extensions](../sources/YTDLP-AUDIT-EXTENSIONS.md), including the unresolved historical donor boundary.
- Original Apache-2.0 reference: [examples/execution_evidence.py](../examples/execution_evidence.py); no donor executor or audit archive copied.
- Tests: [tests/test_execution_evidence.py](../tests/test_execution_evidence.py). These finite Python checks supply no new Lean theorem coverage.
- Semantic identity example: [examples/invariant_elision.py](../examples/invariant_elision.py); independently authored, not copied from yt-dlp.

## Problem

Display IDs, names or collection counts are tempting cheap cache keys, but they can hide differing inputs, expected outcomes or execution semantics.

## Optimization problem contract

- X: identity and equivalence policies for the declared workload
- F: policies that distinguish every contract-relevant difference and only reuse genuinely equivalent completed results
- f: redundant work and identity-construction cost subject to exact result and ordering preservation
- d: minimize
- C: presentation equality never authorizes reuse; complete effective semantic identity and independent result parity govern reuse
- B: finite reference: at most 256 records and 262144 total payload values; identity fields and text lengths are bounded
- S: finish validation and exact first-occurrence selection, or reject before selection on a bound/type failure
- Variables: categorical identity policies over a bounded exact domain
- Search scope: local policy selection for the declared workload, not a global optimizer
- Objective behavior: deterministic identity comparisons; target execution cost may be noisy
- Information: derivative-free; independently specified semantic equality
- Evaluation cost: cheap for discriminators, potentially expensive for complete payload identity
- Constraints: semantic equivalence, complete input identity, stable ordering, bounded storage
- Parallelism: sequential reference; concurrent reuse needs its own coherent-generation contract
- Exactness: exact reference domain and evidence classifications; no approximate qualification

## Preserved contract

First semantic occurrences retain their original objects and order. Equal display labels may describe different work; different labels may describe the same work. IDs used to correlate task outcomes are stable execution tokens, not proof that their work is equivalent.

## Optimization

Use presentation IDs for display only. Name the complete identity and its equivalence relation before using a shortcut. The reference [Record](../examples/invariant_elision.py) excludes `label` but includes namespace, kind, ordered metadata and every ordered unit occurrence. `execution_identity` binds the separate execution context; its workload digest must describe complete effective work, not a list of names. Hashes are compact identities, not proof of equivalence or authenticity.

## Before / after evidence

The synthetic oracle retains two records with the same label but different ordered payloads, and removes a relabelled exact duplicate. No production cache hit-rate or speedup benchmark has been established for this record. The implementation is a reusable qualification mechanism; it does not itself speed up an application. Any target performance claim requires complete paid-lifecycle measurements.

## Validation

Run `python3 -m unittest discover -s tests -p 'test_invariant_elision.py' -v`. Exhaustive small ordered ledgers and seeded mixtures compare both selection paths against a field-by-field oracle, retaining original object identity. Change each binding component independently in `test_execution_evidence.py`.

## Target-repo adaptation

Enumerate hidden configuration, dependency state, seeds, request semantics and side effects before designing a key. Declare canonicalization rules explicitly. The synthetic Record is not a complete media-format identity.

## Failure modes

A convenient label substitutes for a semantic key; omitted metadata creates false hits; normalization loses ordering, multiplicity or type distinctions; equality is assumed from a checksum without an authenticated producer.

## Rollback trigger

Disable reuse/deduplication on any oracle disagreement, incomplete identity or untrackable input mutation; execute the exact reference until the identity contract is repaired.

## Composition notes

[OPT-INV-002](OPT-INV-002-invariant-gated-work-elimination.md) uses only a necessary condition to avoid expensive identity work. A discriminator collision still requires full identity. OPT-INC-001 and OPT-COAL-001 additionally require successful completion and coherent ownership.
