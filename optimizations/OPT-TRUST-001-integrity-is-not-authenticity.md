# OPT-TRUST-001 — Evidence integrity is not authenticity

**Status:** Implemented reference; synthetic counterexamples only, no target speedup or new formal coverage
**Domains:** receipts, caches, benchmark evidence, build provenance

## Source evidence

- Proposal: [QSOLKCB/OPT issue #13](https://github.com/QSOLKCB/OPT/issues/13), opened 25 November 2026; research directions, not previously established records.
- Source assessment: [YTDLP audit extensions](../sources/YTDLP-AUDIT-EXTENSIONS.md), including the unresolved historical donor boundary.
- Original Apache-2.0 reference: [examples/execution_evidence.py](../examples/execution_evidence.py); no donor executor or audit archive copied.
- Tests: [tests/test_execution_evidence.py](../tests/test_execution_evidence.py). These finite Python checks supply no new Lean theorem coverage.

## Problem

A matching checksum can be mistaken for proof that an authorized producer actually performed the described work. An attacker can replace both a report and its adjacent digest.

## Optimization problem contract

- X: evidence qualification and trust-boundary policies
- F: policies that distinguish byte-integrity, identity, producer authenticity, completion and correctness
- f: unsafe evidence admissions, constrained to zero under the declared threat model, plus verification overhead
- d: minimize
- C: a self-consistent digest never elevates an unknown producer to authenticated execution or proves the claimed result
- B: at most 1048576 exact payload bytes per reference integrity check; fixed SHA-256 digest format
- S: return byte-match plus explicit not-established authenticity, or reject out-of-domain payloads
- Variables: categorical evidence/trust policies over bounded byte payloads
- Search scope: local policy selection for the declared workload, not a global optimizer
- Objective behavior: deterministic byte matching; trust depends on separately supplied authority
- Information: exact payload bytes and claimed digest, without an external trust anchor
- Evaluation cost: linear hashing in bounded payload bytes; authentication cost is outside this reference
- Constraints: bounded bytes, digest format, explicit absence of authenticity and proof claims
- Parallelism: sequential byte-integrity reference
- Exactness: exact reference domain and evidence classifications; no approximate qualification

## Preserved contract

`assess_integrity` reports only whether the bytes match the supplied SHA-256. Authenticity is always `not_established`, including for a matching digest. No unsigned report is silently accepted for execution-path promotion.

## Optimization

Separate identity/integrity checks from authenticated provenance. The reference returns a typed Integrity result rather than a naked trusted boolean. A production consumer must separately validate its trusted producer/attestation chain, freshness, complete effective identity, workload completion and oracle result. No signing service, keys or external dependency are added here.

## Before / after evidence

A modified payload fails the old digest. The same forged payload passes a recomputed digest while authenticity remains not established. This is an executable threat-model counterexample, not a cryptographic implementation or measured speedup. The implementation is a reusable qualification mechanism; it does not itself speed up an application. Any target performance claim requires complete paid-lifecycle measurements.

## Validation

Run `python3 -m unittest discover -s tests -p 'test_execution_evidence.py' -v`. Test tampering, replacing both payload and checksum, malformed claims, mutable bytes and size bounds. The checks do not authenticate the donor audit archive.

## Target-repo adaptation

Identify who can modify the report, digest, manifests and verification code; pin a trusted external authority only where required by the target. Specify revocation/freshness and exact attested scope. An authenticated producer may still produce an incorrect result.

## Failure modes

A hash is described as proof, an adjacent checksum acts as its own trust anchor, signed but stale evidence is reused, or authenticity substitutes for completion/oracle correctness.

## Rollback trigger

Reject reuse/promotion whenever required provenance, freshness, identity, completion or correctness qualification is absent or invalid, even if the payload checksum matches.

## Composition notes

OPT-ID-001 and OPT-ENV-001 define identity; OPT-LIFE-001 defines completion; OPT-OBS-001 retains diagnostics. None of those independently authenticates a producer.
