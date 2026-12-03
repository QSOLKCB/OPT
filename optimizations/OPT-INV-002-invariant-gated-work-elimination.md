# OPT-INV-002 — Invariant-gated work elimination

**Status:** Implemented reference; bounded synthetic evidence, no donor replay or new formal coverage
**Domains:** deduplication, exact identity construction, validation pipelines, expensive preprocessing

## Source evidence

- [jbruchon/yt-dlp-enhanced PR #10](https://github.com/jbruchon/yt-dlp-enhanced/pull/10); accepted candidate identified by its author as commit `b67f4324312755333733138eb071e41b6decb6a0` in `QSOLKCB/yt-dlp-enhanced`.
- Pinned `yt_dlp/extractor/common.py`, `_remove_duplicate_formats`, and the inspected PR's tests; [source/provenance note](../sources/YTDLP-AUDIT-EXTENSIONS.md) distinguishes the live PR head from the accepted candidate and reported donor timings from local evidence.
- Original Apache-2.0 code: [examples/invariant_elision.py](../examples/invariant_elision.py). No donor implementation, media fixtures or dependency are copied.
- Frozen OPT-INV-001 and its Lean model remain unchanged. This record concerns eliminating work from a necessary-condition argument, rather than reusing an already computed equivalent result.

## Problem

Complete identities can traverse large ordered structures even when a cheap exact field already proves that no duplicate exists. Parallelizing or memoizing that unnecessary construction adds work and retained state.

## Optimization problem contract

- X: full-construction baseline and discriminator-gated exact first-occurrence deduplication
- F: paths preserving the declared complete semantic equivalence, original object identity and first-seen ordering
- f: complete-call latency, identity-construction operations and peak traced allocation, with input capture separately accounted
- d: minimize, subject first to exact semantic parity
- C: FULL_IDENTITY_EQUAL_IMPLIES_DISCRIMINATOR_EQUAL; matching discriminators never establish equality; preserve ordered metadata and all ordered/repeated payload occurrences; presentation labels do not affect semantics
- B: at most 256 prevalidated immutable Records, 4096 signed 64-bit values per record and 262144 total values; up to 32 metadata pairs with exact strings of at most 256 characters; optional characterization uses 2–8 repetitions
- S: finish both bounded passes and exact candidate comparisons; reject inadmissible input before selecting any output
- Variables: categorical construction policy and bounded integer workload dimensions
- Search scope: local choice between two equivalent finite reference paths
- Objective behavior: deterministic outputs/operation counts; noisy elapsed times and environment-specific allocations
- Information: a declared necessary-condition argument plus independent exact finite-oracle comparisons
- Evaluation cost: cheap discriminator/count pass; full ordered-payload construction can be expensive
- Constraints: exact identity, original ordering/objects, complete immutable input, explicit work/storage bounds
- Parallelism: sequential; no workers are needed to eliminate construction
- Exactness: exact admitted-domain semantic equality, no similarity threshold or probabilistic identity

## Preserved contract

Record semantic identity consists of namespace, kind, ordered metadata and ordered integer units. Label is presentation only. Return the first original Record object for every distinct semantic identity in source order; return the original tuple when nothing is removed. All inputs are immutable throughout the call. Constructor validation is paid input preparation, shared by both paths; it is not silently omitted from cold measurements.

## Optimization

The named invariant is `FULL_IDENTITY_EQUAL_IMPLIES_DISCRIMINATOR_EQUAL`. If both namespace and kind are exact strings, their pair is part of full identity. Every other admitted combination shares a fallback discriminator. Equal complete identities always receive equal discriminators, including optional fields. Therefore a discriminator appearing only once cannot have a duplicate anywhere in the input.

1. Count cheap discriminators without traversing payloads.
2. Retain singleton groups directly.
3. Build complete identities for every record in a colliding group, including the shared fallback group.
4. Compare full exact keys and preserve the first original object.

The converse is deliberately false: two records with the same discriminator may differ in payload or metadata. The implementation still performs their complete comparison. No per-call or cross-call cache is required, and dictionary hash collisions are resolved by exact key equality.

## Before / after evidence

The retained [local characterization](../examples/evidence/invariant-elision-characterization.md) and [raw JSON](../examples/evidence/invariant-elision-reference.json) cover prevalidated singleton, colliding, duplicate and fallback records. With seven singleton records of 4096 values each, full-key construction falls from 7 to 0 and identity payload visits from 28672 to 0. Constructor/capture work still occurs and is reported separately; there is no claim that all payload processing disappears.

Repeated timings include each path's admission, temporary storage, counting and selection work. Cold totals charge the entire fixture capture to both paths; process startup is outside the interval. Allocation probes run separately from wall samples. All-collision and fallback cases may be slower because the extra pass cannot eliminate work. These are in-process synthetic observations, not donor, yt-dlp end-to-end or universal speedup results.

## Validation

Run `python3 -m unittest discover -s tests -p 'test_invariant*.py' -v`. Tests independently define field-by-field semantic equality; enumerate all short ledgers over a finite pool; seed mixed optional/colliding inputs; test the invariant directly; retain original object identity; and inject a failure if singleton execution attempts to construct a full key. Malformed/custom/mutable and oversized inputs fail admission. A benchmark oracle mismatch aborts qualification.

## Target-repo adaptation

Prove that the chosen discriminator is a necessary component or consequence of complete identity. An unstable display name, approximate metric or incomplete hash is insufficient. For a real media adapter, include fragment ordering, repetitions, byte ranges, effective request metadata, normalization context and unsupported/lazy-state behavior. Do not force unknown values into unique shortcut buckets. Measure all preprocessing, counting, storage and canonicalization in the target; retain the ordinary path for workloads where elimination does not repay its overhead.

## Failure modes

Treating matching discriminators as equality removes valid outputs. Omitting a semantic field or changing canonicalization can invalidate the implication. Mutable/custom objects may violate the stable-domain assumption. Pure singleton benchmarks conceal collision overhead; uncharged input capture exaggerates gains. Retaining an unbounded identity memo trades avoided work for uncontrolled memory.

## Rollback trigger

Immediately disable the shortcut on an invariant/oracle failure or input mutability outside the declared domain. Retain full exact construction. Disable it for a target if complete paid cost or storage exceeds its budget even when correctness passes; do not weaken identity to recover a speed claim.

## Composition notes

OPT-ID-001 defines semantic identity. OPT-REDUCE-001 reduces candidate population; this record eliminates a computation while retaining valid singleton candidates. OPT-PRUNE-001 needs an objective bound, whereas this mechanism needs an identity implication. OPT-INV-001 reuses equivalent completed results; OPT-HYBRID-001 should remove provably redundant preparation before comparing workers. OPT-OBS-001 requires failed attempts to remain diagnostic evidence.
