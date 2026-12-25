# Resolved the cyclic-symmetry hard-case benchmark

25 December 2026. Exact finite sufficient rejection certificates within the specific upstream Z4-symmetric family. This does **not** settle the unrestricted 4D chair problem.

## Shared structure among the 48 residual assignments
In all 48 cases surviving the eight-diagonal test, the four frames on outer children indexed by singleton bit vectors have the same underlying coordinate permutation: either the cycle (1,2,3,0) (24 assignments) or its inverse (3,0,1,2) (24 assignments). Their fixed-point hierarchical languages have 102, 106, 110, or 114 poses; zero-translation contacts have 40 or 44, rather than saturating all 48 one-sign contacts. This suggested including the cyclic coordinate permutations themselves in the restricted parent-pose operator.

## Constraint
Let σ be the cyclic coordinate shift and take the subgroup of proper signed permutations whose underlying permutations are σ^k, k=0,1,2,3. There are 32 such frames: four permutations multiplied by eight sign choices of the appropriate parity. The same restricted coarsening-closure implication as in the [diagonal filter](diagonal-closure-filter.md) applies to every parent pose with a rotation in this subgroup. Compute disjoint touching parent geometry (86,652 candidate poses), then forward-chain the marked child contact implications to an illegal odd offset or a fixed point. The broader rotation set adds valid necessary consequences; it does not add any arbitrary assumptions.

## Exact outcome
All 48 residual assignments rejected in 25.79 seconds including template generation. Every rejection was reduced to an explicit 4–13-step dependency chain (including final offset) and checked by direct integer cell-set geometry and the committed initial contact language. Offset frame permutations: 32 instances with σ², 16 with identity. No sampling, cutoffs, or unresolved survivors in this family.

| Stage | Eliminated | Remaining |
|---|---:|---:|
| Initial central inversion filter | 6,712 | 200 |
| Proper diagonal closure | 152 | 48 |
| Proper signed cyclic closure | 48 | 0 |

This reconstructs the negative outcome previously reported for this symmetric family with smaller sufficient obstructions; it is not a claim of a newly discovered global impossibility or a claim of literature novelty. The family occupies a tiny fraction of the entire 12^15 space. D4 and Klein-four subfamilies were already fully rejected by the initial filter; overlap between those families means their counts cannot be added to the 6,912 as distinct assignments.

## Reproducibility
[Log](../evidence/cyclic-study/filter.log), [short certificates](../evidence/cyclic-study/short-certificates.jsonl), [validation log](../evidence/cyclic-study/verify.log). Re-run the diagonal study, then:

```bash
PYTHONPATH=.work/upstream python3 experiments/run_cyclic_filter.py
PYTHONPATH=.work/upstream python3 experiments/replay_short_certificates.py --cyclic
```

The first script uses the 48 prior-survivor IDs and replay-produced initial languages. The second verifies the committed short proofs and recomputes their P₀, or use --cached-language for a fast cell-and-implication replay. The proof checker is independent of the bitset template enumeration.

## What this teaches us
The hard cases became more constrained as the filter strengthened. Using their surviving rotation structure to select the next family of allowed parent witnesses removed every remaining case. This is exact progress on the benchmark. The next substantial objective is to translate these necessary restrictions into a general search or solver encoding, not to report the symmetric family's result as covering arbitrary frame assignments.
