# Both branches of the cyclic-invariant fixed-center family

25 December 2026. The earlier 6,912-table benchmark exactly matches the pinned upstream enumerator, but it fixes **two separate frames**: the translated central child and the outer child indexed by (0,0,0,0). See the [upstream implementation](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/symsearch4.py#L41-L58). The latter identity restriction is not required for the fixed-center cyclic-invariant model.

## Scope and exhaustive count

Let σ=(0 1 2 3) generate the coordinate-cycle group Z₄. The outer zero-index child is fixed by σ, so its unsigned coordinate permutation must commute with σ and have even parity. The centralizer of a 4-cycle in S₄ consists of its four powers; precisely identity and σ² are even. They are not conjugate: identity and a double transposition have different cycle types. All other child-orbit options are unchanged. Thus the fixed-center, homochiral, cyclic-invariant model has two disjoint 6,912-table branches, totaling 13,824. We independently enumerated 13,824 distinct valid tables, checked every parity condition and every cyclic-equivariance condition, and verified that the center frame is fixed.

## Exact exclusion results

| Stage | Outer zero = identity (previous) | Outer zero = half-turn (new) |
|---|---:|---:|
| Level-two inversion filter | 5,448 | 5,448 |
| Level-three inversion filter | 1,264 | 1,248 |
| Full hierarchical-language inversion filter | 0 | 20 |
| Restricted diagonal closure | 152 | 148 |
| Restricted signed cyclic closure | 48 | 48 |
| **Total C1 rejection** | **6,912** | **6,912** |
| Inconclusive | 0 | 0 |

The 196 hard cases in the second branch yielded 196 short, independently replayed integer-cell certificates ending in an illegal odd offset (4–15 steps each). See [logs and certificates](../evidence/halfturn-study/), [filter reproduction](../experiments/reproduce_halfturn.sh), and [certificate replay](../experiments/replay_halfturn_certificates.py).

This extends the previous benchmark to the entire cyclic-equivariant, proper, full-frame construction with the central frame fixed to identity. It is an exclusion of C1 for **all 13,824** such tables, not an exclusion of noncyclic assignments, alternative central frames, other marking models, or 4D monotiles generally. We do not claim literature novelty. The fixed-center cyclic family is still a tiny fraction of the 12^15 unrestricted outer-frame tables.

## Reproduce

After running the original repository setup to obtain the pinned upstream clone:
```bash
bash experiments/reproduce_halfturn.sh
PYTHONPATH=.work/upstream python3 experiments/replay_halfturn_certificates.py
```
The default checker recomputes each hard case's exact P₀; --cached-language replays the recorded initial languages. The proof checker uses direct cell geometry independent of the bitset template generator. The earlier identity-branch certificates remain unchanged.
