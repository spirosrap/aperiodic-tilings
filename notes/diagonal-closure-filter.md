# Restricted diagonal coarsening closure: the 200 hard cases

25 December 2026. Exact finite benchmark within the published cyclic-symmetric 4D family, not a global exclusion theorem.

## Results

| Stage | Rejected at stage | Remaining |
|---|---:|---:|
| General central-inversion three-step filter | 6,712 | 200 |
| Arbitrary central-inversion parent offsets, forward chaining | 0 of 200 | 200 |
| Eight proper signed diagonal parent orientations, forward chaining | 152 of 200 (76%) | 48 |

Cumulative 6,864/6,912 = 99.3056% of this finite family. The remaining 48 are **inconclusive** under these restrictions, not C1 passes. The prior paper reported failure of the family; our purpose is to find smaller sufficient witnesses and a reproducible hard-case benchmark.

## Necessary condition

Let P₀ be the actual hierarchical contact language. Restrict the parent poses considered by the C1 operator Σ to a set G of eight signed diagonal proper rotations (identity, six two-sign reversals, and central inversion), and every integer translation producing a disjoint touching pair of level-1 supertiles. For a parent pose (g,T), compute the exact set of relative poses D(g,T) of its cross-parent touching children. If D(g,T) is contained in the current language P, then:

- If T is even in every coordinate, C1 requires (g,T/2) in any valid closed extension of P₀. Add it.
- If T has an odd coordinate, C1 is impossible. Stop and return a certificate.

Forward-chaining these implications is sound even though G is only a subset of all 192 proper rotation frames. A restricted stable set is not a proof of C1: other parent orientations can still force additional contacts.

Geometry before marking is independent of the child coordinate permutations. The code precomputes the parent pairs with integer cell bitsets, using all translations in the closed bounding-box touch range; for each it stores precisely the pairs of touching children. On each assignment the exact marked relative poses are computed, and horn-style implications (all prerequisites ⇒ one conclusion) are applied until the first odd offset or no further conclusion. No random samples, search-depth limits, or timing cutoffs were used for the 200 cases.

## Certificate validation

The 152 rejections each have a compact dependency chain ending at a specific odd parent pose. An independent direct cell-set check recomputes disjointness, all touching child pairs, relative poses and inclusion in the previous contact language at each step. Translation halving is only allowed for even poses. All 152 replays succeeded, with certificate lengths from 4 through 15 steps inclusive. The initial languages were computed by the pinned upstream fixed-point routine; a standalone checker can recompute them.

## Reproduce

After the original script obtains the pinned clone in .work/upstream:

```bash
bash experiments/reproduce_diagonal.sh
PYTHONPATH=.work/upstream python3 experiments/replay_short_certificates.py
```

The latter replays the stored proof chains and recomputes the source languages. Add --cached-language to replay using the stored P₀ sets only. Data: [all 200 prior survivors](../evidence/diagonal-study/z4-survivors.jsonl), [152 short certificates](../evidence/diagonal-study/short-certificates.jsonl), [48 indices](../evidence/diagonal-study/remaining-indices.json), [filter log](../evidence/diagonal-study/diagonal-filter.log), [verification log](../evidence/diagonal-study/verify.log).

## Interpretation

This is a genuine strengthening relative to the previous sufficient rejection rule. It removes most of the deliberately selected hard cases without running the full unrestricted coarsening closure. It does not show the full search space has a 99.3% exclusion rate; that percentage is exact only in the specified symmetric family. Inspect the remaining 48 assignments before proposing additional constraints.
