# INVARIANT → OPT — transfer assessment

Source repository: QSOLKCB/INVARIANT, commit a9ab64ac2a4c9cf7eb4d94587f992e89cdf4ad25, tree 37282785dd791dd97c16f4997573a399906c5f93; [catalog](https://github.com/QSOLKCB/INVARIANT/blob/a9ab64ac2a4c9cf7eb4d94587f992e89cdf4ad25/CATALOG.json). Target baseline OPT 071fedcae596f7254bbd47bbd1c55e168c5fcfd3. Both projects Apache-2.0. This is a catalog transfer, not a production promotion.

| INVARIANT | OPT mapping | Decision |
| --- | --- | --- |
| INV-001 | [OPT-INV-001](../optimizations/OPT-INV-001-invariant-driven-reuse.md) | Existing frozen record; exact rho=1 only, complete input/observable contract. Near-one is not one. |
| INV-002 | [OPT-FAN-001](../optimizations/OPT-FAN-001-shared-materialization-fanout.md) | Existing shared transformation; absolute index alignment, immutable input; narrow windows can increase work. CRC collision is not identity. |
| INV-003 | [OPT-ID-001](../optimizations/OPT-ID-001-semantic-identity-before-reuse.md) | Existing semantic identity; validate before lookup, retain row shape/type, mutation isolation and bounded cache. Historical QEC key claim blocked by flattening and dtype counterexamples, not promoted. |
| INV-004 | [OPT-INV-003](../optimizations/OPT-INV-003-symmetry-based-state-reconstruction.md) | New bounded exact recurrence reference. Signed-zero/phase and reconstruction cost boundaries retained. |
| INV-005 | [OPT-INV-004](../optimizations/OPT-INV-004-monotonic-prefix-partition-refinement.md) | New progressive refinement reference; exact bytes, immutable snapshot and separate action policies. Related to OPT-INV-002 and OPT-REDUCE-001 but successive class refinement is distinct. |

The [owner Lean transcript](https://github.com/QSOLKCB/INVARIANT/blob/a9ab64ac2a4c9cf7eb4d94587f992e89cdf4ad25/evidence/INV-GEN-005-owner.json) binds 28 named model theorems to proof blob 333f5379e6d8d87bf16d5daf090c4d1d348def69. Owner subsequently reran 31 Python tests and the 28-theorem audit on the pinned merged commit. No fresh Lean run in this adaptation. The source audit permits standard dependencies including Quot.sound, unlike OPT's frozen audit. No imported Lean module, changed frozen record or automatic theorem coverage.

The original Python references and source records remain in INVARIANT. The two new OPT algorithms are local bounded adaptations; no external checkout is needed to run them. No novelty, production performance, target implementation correctness or actual disk I/O claim. Failed and neutral source outcomes are retained. The Hunter's finite surviving hypotheses cannot authorize admission on their own.
