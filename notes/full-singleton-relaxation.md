# Exhaustive 152,064-table singleton-orbit relaxation

26 December 2026 — exact finite C1-exclusion test, not a statement of 4D monotile nonexistence.

## Result and scope

All **152,064** distinct marked frame tables in the precisely defined one-orbit relaxation were rejected. There are zero unprocessed or inconclusive cases. The two branches each contain 76,032 tables.

| First rejection stage | Outer-zero identity | Outer-zero half-turn | Total |
|---|---:|---:|---:|
| Level-two inversion witness | 70,684 | 70,684 | 141,368 |
| Level-three inversion witness | 5,156 | 5,152 | 10,308 |
| Later hierarchical-language inversion witness | 64 | 68 | 132 |
| Proper diagonal coarsening closure | 128 | 128 | 256 |
| **Total** | **76,032** | **76,032** | **152,064** |
| Inconclusive | 0 | 0 | 0 |

“Later hierarchical-language” means a witness found after level three, belonging to the least fixed point P0. The inversion screen alone rejected 151,808. The **only** 256 inversion survivors in the entire relaxation are exactly the 256 saved from the earlier 4,356-table pilot, compared by canonical full-table SHA-256. The pilot's exact first-stage counts also reproduce: 3,724 level-two, 376 level-three, 256 diagonal. No extrapolation from the pilot or random samples was used.

## Family definition and exhaustive count

Use the same full-frame marked lattice model as in the [independent audit](independent-cyclic-audit.md): N=4, proper signed-permutation rotations, integer translations, fixed translated central frame, correct parity for all 15 outer child permutations. Let σ cycle the coordinate axes.

Start from any of the 13,824 cyclic-equivariant fixed-center tables. Preserve every other outer orbit; on the singleton orbit retain the pair {e3,e1}, alter the frame at e0 to an odd permutation different from the parent cyclic table's value at e0, and define the e2 frame by conjugation with σ². This preserves half-turn equivariance but destroys full cyclic equivariance. The retained singleton pair uniquely reconstructs the original full-cyclic singleton orbit, and the rest of the original table is unchanged. Hence there can be no duplicate arising from two different base tables, and each base permits exactly 11 alternative odd permutations at e0.

**13,824 × 11 = 152,064**, with 6,912 × 11 = 76,032 in each outer-zero branch. This is exactly the specified relaxation, not all half-turn-equivariant frame tables or all 12^15 fixed-center tables. The code independently constructed the base orbit representatives and all defects, checked parity, half-turn equivariance, noncyclicity, uniqueness of canonical table tuples, and counted branches. It recorded a deterministic enumeration digest and verified all prior hard-pilot IDs occur in the full enumeration.

## Exact fast diagonal closure: soundness and completeness

The earlier inversion screen builds a three-parent contact implication chain from the hierarchical substitution language. It recomputes that language with direct integer-cell geometry for every table. Where no inversion witness appears in any layer up to the fixed point, the diagonal stage takes the exact P0 as its starting language.

Instead of scanning every geometric template for every table, the new worklist derives parent candidates from admitted child contacts. Let the marked reference children be a=(h_a,τ_a), b=(h_b,τ_b), and let p=(r,u) be an admitted relative contact from a to b. A possible parent (G,T) placing that copy of b relative to the fixed first parent must satisfy

```
G = h_a r h_b^{-1}
T = τ_a + h_a u − G τ_b.
```

Retain this prospect only if G is one of the eight proper diagonal orientations, and the independently enumerated geometric parent template confirms disjoint occupancy and at least one panel contact. Check the entire cross-child contact set against the current language; subscribe any missing contacts to future insertions. When all required contacts exist, insert the forced aligned parent contact (G,T/2) and its inverse or return a contradiction if T has an odd coordinate.

This is complete for the **restricted** diagonal operator: every pairwise-admissible touching parent has at least one admitted touching child pair, so it will be discovered when that relative pose becomes legal. If a new contact later satisfies another antecedent, the subscribed rule is reconsidered. Finite monotone forward chaining terminates without a cutoff; saturation would be inconclusive, and an actual odd offset contradicts C1. The parent formulas and exact cell geometry hold for arbitrary marked tables; nowhere is full cyclic equivariance assumed. Disjointness and contact adjacency use integers without a tolerance.

The fast method was cross-checked on every hard table from both previously finished cyclic branches (including the 96 truly inconclusive outcomes of the earlier diagonal filter) and the 256 relaxed-pilot hard cases. All 652 reference outcomes matched.

## Replayable evidence

The scan used 75 atomic gzip batches, each with up to 2,048 rows. Every row contains its unique enumeration index, branch/base/replacement slot, canonical frame-table SHA-256, first rejection stage and compact ordered parent-pose witness. The checker reconstructs the full table and P0 from the deterministic enumeration, recomputes all touching-child pairs from direct cell geometry, verifies every antecedent, verifies proper rotations, requires each intermediate translation even and final translation odd. Each proof was checked as it was generated. A separate standalone replay then regenerated all 152,064 indexed tables and their required hierarchical languages, verified every saved chain by direct cell geometry (without calling the diagonal finder for rejected cases), and independently matched every branch and stage count. Replay completed with PASS in 111.762 seconds. Batch files and the manifest make all 152,064 proofs replayable without storing duplicated initial-language sets.

- [Definition, manifest and digest](../evidence/full-singleton-relaxation/manifest.json)
- [Full exact counts](../evidence/full-singleton-relaxation/summary.json)
- [All 75 compressed witness batches](../evidence/full-singleton-relaxation/batches/)
- [Scan log](../evidence/full-singleton-relaxation/scan.log)
- [Exact prior-pilot set comparison and per-batch SHA-256](../evidence/full-singleton-relaxation/summary-audited.json)
- [Reference controls](../evidence/full-singleton-relaxation/fast-controls.log)
- [Standalone replay output](../evidence/full-singleton-relaxation/replay.log)
- [Remaining inconclusive tables (empty)](../evidence/full-singleton-relaxation/inconclusive.jsonl)

### Representative witness

Table index 134419, outer-zero half-turn, base index 6109, replacement slot 10. Table identifier `ccc9745aea796f9965e62cd223f3b9645d48e72e101659c972873cf0e04a2785`. Its P0 has 110 contacts. The explicit checked certificate contains eight parent steps:

| Parent signed-axis frame | Translation T | Forced contact translation T/2 |
|---|---|---|
| (1,-2,3,-4) | (0,4,0,0) | (0,2,0,0) |
| (1,2,-3,-4) | (0,0,0,4) | (0,0,0,2) |
| (-1,2,-3,4) | (0,0,4,0) | (0,0,2,0) |
| (1,-2,-3,4) | (0,4,0,0) | (0,2,0,0) |
| (-1,-2,3,4) | (4,0,0,0) | (2,0,0,0) |
| (-1,-2,3,4) | (0,2,0,0) | (0,1,0,0) |
| (-1,2,-3,4) | (2,0,0,0) | (1,0,0,0) |
| (-1,-2,3,4) | **(1,8,0,0)** | **Impossible in Z^4** |

At the final step, the two level-one parents have disjoint occupied cell sets and exactly four cross-parent touching child pairs, all admitted by the accumulated contact language. But halving the parent translation gives (1/2,4,0,0), violating integer registration. This contradicts C1. The [representative JSON](../evidence/full-singleton-relaxation/representative-witness.json) contains the full table, recomputed P0, exact touching-child pairs and required relative poses for every step, not merely the parent translations.

### Reproduce or resume

Python 3.10+; no external packages or upstream imports in either the scan or direct-cell replay. Existing batch records are checked against the enumeration manifest and IDs before reuse. Complete fresh batches before stopping. Examples from the repository root:

```bash
python3 experiments/check_fast_diagonal_controls.py
python3 experiments/full_singleton_relaxation.py --workers 6 --time-budget 300
# Same command resumes; --max-new-batches N allows bounded batches.
python3 experiments/replay_full_singleton_relaxation.py --workers 6
python3 experiments/summarize_full_singleton_relaxation.py
# Replay the published completed artifacts directly instead of running a fresh scan:
python3 experiments/replay_full_singleton_relaxation.py --input evidence/full-singleton-relaxation --workers 6
```

The scan completed in approximately 118 seconds on six Mac M4 workers. The full family is no longer unresolved. Further exploration must define a different relaxation or mechanism; no C1-passing table or tiling has been found. The count gives no conclusion about unrestricted 4D chair tables, aperiodicity with other rule systems, or physical unmarked prototiles.
