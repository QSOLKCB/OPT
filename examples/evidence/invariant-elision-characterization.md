# OPT-INV-002 local characterization

Executed 3 December 2026 with Python 3.12.16 on Linux-6.18.64-x86_64-with-glibc2.41. This is a bounded, in-process synthetic reference; no yt-dlp donor benchmark or production workload was executed.

Reproduce from the repository root:

```sh
uv run --no-project python -I scripts/benchmark_invariant_elision.py --records 7 --units 4096 --repetitions 5
```

The [raw observations](invariant-elision-reference.json) retain all five repetitions, source SHA-256 identities, host/runtime description, operation counts and separate allocation probes. Fixture creation validates immutable Records before both paths. Capture timing covers all four fixture sets and is conservatively charged in full to each path's cold total. Process startup, independent oracle construction and report serialization are outside per-path timing; output parity verification is inside both paths.

| Fixture | Full keys, baseline → gated | Payload visits, baseline → gated | Median call µs, baseline → gated | Median charged cold µs, baseline → gated | Separate peak traced bytes, baseline → gated |
| --- | ---: | ---: | ---: | ---: | ---: |
| collisions | 7 → 7 | 28672 → 28672 | 710.64 → 749.69 | 7930.31 → 7934.56 | 238840 → 239096 |
| duplicates | 14 → 14 | 57344 → 57344 | 1374.45 → 1584.45 | 8544.78 → 8554.38 | 304456 → 304896 |
| fallback | 7 → 7 | 28672 → 28672 | 737.46 → 742.76 | 7926.39 → 7931.70 | 238840 → 239096 |
| singletons | 7 → 0 | 28672 → 0 | 824.30 → 20.95 | 8257.68 → 7204.24 | 238840 → 976 |

Singleton groups avoid full identity construction while retaining all original objects in order. Colliding, duplicated and unknown/fallback groups still require full comparison, so the extra discriminator pass can regress time and memory. No timing threshold is enforced, and no universal speedup is inferred. Constructor validation still traverses payloads: zero identity visits does not mean zero input-processing work.

The script appends attempts before execution and retains finished/failed/interrupted status and elapsed time. On a catchable failure it emits the partially populated JSON from finally, re-raises the original error and does not retry. Allocation probes are kept separately. A failed or incomplete report cannot qualify a performance claim; abrupt process death or report-storage failure is outside the in-process retention guarantee.

Reference source identities in this run:

- `examples/invariant_elision.py`: `9f0d7c1a0c48197b240b7bd226b48a62ccda9daee8f9ffaf87aeab49272806ef`.
- `scripts/benchmark_invariant_elision.py`: `ad1f73c7be794bd4a97832744a9914f615c67a8b87b2a7fa6a6462405eb6ea24`.

Tests independently compare complete semantic outputs and original object identities, exercise the necessary implication directly, reject unsupported/mutable inputs, and inject oracle/worker failures to check diagnostic retention. This finite evidence adds no Lean coverage; the frozen v1 files remain unchanged.
