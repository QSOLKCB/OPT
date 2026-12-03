# YTDLP audit extensions — research observations and independent references

## Source identity and disposition

- Owner request: [QSOLKCB/OPT issue #13](https://github.com/QSOLKCB/OPT/issues/13), opened 25 November 2026, titled “Potential additions to OPT”. Its six principles were proposals, not established records or formally verified results.
- OPT starting commit: `d4c9f7e575c01e802ff35faeeb68df8641973602`, tree `908146f4297941ed324bbe3349c2107a57d92027`.
- Existing audit source: [YTDLP-AUDIT-001](YTDLP-AUDIT-001.md), blocked candidate `42e72529d839d2e862373386c611896fef602d3d`. The original archive was not supplied and has not been authenticated or independently replayed. Its BLOCK verdict remains unchanged.
- New references: `examples/execution_evidence.py` and `examples/invariant_elision.py`, first-party Apache-2.0 synthetic implementations. They do not copy the blocked executor or validate the historical audit figures.

| Issue observation | OPT integration | Evidence boundary |
| --- | --- | --- |
| Presentation identity is not semantic identity | OPT-ID-001 | Exact field-by-field synthetic deduplication oracle |
| Identical collections can conceal different execution capabilities | OPT-ENV-001 | Same workload digest, changed capability digest |
| Process completion is not necessarily workload completion | OPT-LIFE-001 | Coverage, terminal status, allowed skips, exit and teardown assessment |
| Preserve failed and incomplete execution measurements | OPT-OBS-001 | Bounded attempt ledger; existing hybrid failure-report regression retained |
| Evidence integrity is distinct from evidence authenticity | OPT-TRUST-001 | Forged report plus recomputed checksum still has no established authenticity |
| Work-unit counts are unreliable proxies for execution cost | OPT-CRIT-001 extension | Explicit cost-model example; no new scheduler or target timing claim |

These records promote independently implemented reference mechanisms, not the donor's unresolved execution claims. The references consume trusted caller observations; they do not discover an environment, supervise descendants, authenticate a producer or prove that caller manifests are complete.

## Separate source: invariant-based work elimination

- PR: [jbruchon/yt-dlp-enhanced #10](https://github.com/jbruchon/yt-dlp-enhanced/pull/10), “Smarter fragment deduplication, better date parsing, and invariant-based optimisation”.
- Inspected 3 December 2026. The PR was open and unmerged, base `8517b745e020a8e97a479432f23a767a9e703630`, live head `84c978ed579f8e8bbc32c66794be2e1279f9c710` in `QSOLKCB/yt-dlp-enhanced`. These moving PR refs are not the accepted audit candidate.
- PR-body accepted candidate: `b67f4324312755333733138eb071e41b6decb6a0` in `QSOLKCB/yt-dlp-enhanced`. The invariant-bearing file was also read at this exact commit.
- Pinned code: [yt_dlp/extractor/common.py](https://github.com/QSOLKCB/yt-dlp-enhanced/blob/b67f4324312755333733138eb071e41b6decb6a0/yt_dlp/extractor/common.py), `_remove_duplicate_formats` at lines 1967–2012 (blob `199667aa264df4a8573ca2e901a0271a13f98a47`), plus `_remove_duplicate_fragment_formats` in the inspected PR patch.
- Relevant tests: `test/test_InfoExtractor.py`, fragment ordering, request metadata, uncertain/lazy identity, shared graphs, custom headers and distinct-discriminator operation checks in the inspected PR patch.
- Attribution in the PR includes upstream yt-dlp PRs #17923, #17854 and #17851 and their original contributors. OPT transfers the necessary-condition mechanism only, not the whole deduplication/date/URL changeset.
- Licensing: the pinned root `LICENSE` (blob `68a49daad8ff7e35068f2b7a97d643aab440eaec`) states the Unlicense/public-domain dedication. OPT copies no donor implementation or fixtures; third-party components retain their own boundaries.

The donor's full fragmented-format identity includes exact `format_id` and `ext` strings. Different exact-string pairs therefore cannot have equal full identities. It counts those discriminators first and constructs expensive fragment identities only for groups with potential duplicates. Unknown discriminator values share a conservative fallback group. Matching discriminators never prove full equality.

The rest of the donor implementation preserves ordered/repeated fragments, ranges, request metadata, original objects and first-seen ordering; unsupported/custom/lazy state is conservatively retained. Those requirements are essential when transferring this pattern to a real media adapter. OPT's small immutable integer reference deliberately has a narrower declared domain and rejects unsupported inputs rather than claiming equivalent donor behavior.

### Reported donor observations, not reproduced OPT measurements

The PR body reports the following for its `float_duration.mpd` fixture:

| Metric | Reported before | Reported after |
| --- | ---: | ---: |
| Fragment traversals | 7 | 0 |
| Relative URL joins | 21056 | 0 |
| Deduplication time | 111.33 ms | 9.66 µs |
| Peak traced allocation | 2841469 bytes | 1352 bytes |
| Original formats retained | 7 | 7 |

The PR describes an approximately 11525-fold workload-specific deduplication speedup, repeated adversarial audits, 1410 passed offline tests and successful CI. OPT has not rerun that donor benchmark or those audits and does not adopt their acceptance verdict as independent evidence. Detailed host/runtime, raw donor samples and complete audit artifacts were not supplied here. These observations do not imply an application-wide or portable speedup.

## Local transfer and validation

[OPT-INV-002](../optimizations/OPT-INV-002-invariant-gated-work-elimination.md) separately versions computation elimination without altering frozen OPT-INV-001, which concerns proven-equivalent result reuse. New finite tests check the necessary condition directly and compare both paths with an independent semantic oracle. The optional characterization reports capture cost, repeated complete-call times, deterministic operation counts and separate allocation probes for singleton, colliding, duplicated and fallback workloads.

Use `python3 scripts/check_catalog.py`, the Python unittest suite and the commands in [invariant-elision-characterization.md](../examples/evidence/invariant-elision-characterization.md). The catalog checker checks structure; Python tests check finite examples; neither creates general theorem coverage or authenticates historical audit evidence. The five original records and pinned v1 Lean model remain unchanged.
