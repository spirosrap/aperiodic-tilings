# Central-inversion obstruction: a general fast C1 filter

25 December 2026. A sufficient obstruction for the full-frame, homochiral 4D chair model with fixed translated center. No general nonexistence or literature novelty is claimed.

## Mathematical statement
Write J = −I₄, a proper rotation, and let tⱼ have coordinate j equal to zero and the other three equal to one. For any marked child assignment and axis j, let Rⱼ be the finite set of zero-translation relative poses required by two parent chairs in pose (J,4tⱼ). If all elements of Rⱼ occur in the hierarchical language P₀ (even in a single finite substitution patch), the assignment fails C1.

This is strictly less restrictive than the previous face-local family: Rⱼ may include arbitrary distinct contacts, any axis is allowed, and the frame of child 1 need not fix the axis.

## Proof
At translation 4tⱼ the parent chairs' occupied sets are disjoint; their only cross-parent touching pairs are the eight outer child pairs v,w with vⱼ=wⱼ=0 and w the bit complement of v in the other three coordinates. The associated relative pose is (hᵥ⁻¹Jh_w,0), where h denotes the signed permutation frame of each child. This contact pattern is independent of the coordinate permutations in the child frames, because each permutation preserves the unmarked reference shape.

Let π denote the permutation of child 1 (outer child at v=0000). Its sign flips are absent, so π commutes with J. At relative parent poses (J,2t_k) and (J,t_k), only the pair of child-1 chairs touches. Their relative contact is respectively (J,2t_{π(k)}) and (J,t_{π(k)}), using the upstream convention apply(π,x)_i=x_{π(i)}. All these assertions follow from the eight-contact and one-contact geometric patterns, or are directly checkable by the integer-cell routines in the script.

Suppose Rⱼ ⊆ P₀. Then any coarsening-closed P* containing P₀ must admit (J,4tⱼ) as a parent pose, hence must contain its halved pose (J,2tⱼ). Choose k = π⁻¹(j). The one required contact for parent pose (J,2t_k) now belongs to P*, so P* must contain (J,t_k). Choose ℓ = π⁻¹(k). The parent pose (J,t_ℓ) is now admitted, but its translation has odd coordinates, impossible under C1. Thus even one qualifying axis suffices.

The proof does not require an offset neighborhood to extend to a global tiling: C1 itself forbids any locally pairwise-admissible offset parent pose.

## Computing the filter cheaply
For two tiles in a substitution patch, zero relative translation means they have identical translation vectors in the global coordinates. At a common origin the unmarked signed-permutation chairs occupy their respective coordinate orthants. Exactly one sign difference yields a shared panel, because both contain the unit cell immediately adjacent to the origin; two or more differences give only lower-dimensional boundary contact. Identical signs would overlap and cannot occur in a valid patch. Group poses by translation vector, then inspect only pairs whose orthant signs differ in exactly one coordinate. Record their relative frames and inverses. This gives the exact zero-translation contact language of a patch without enumerating unit cells.

A two-level patch has 256 tiles; its zero-translation contacts are a subset of P₀, sufficient for a rejection when they contain Rⱼ. If this fails, try a level-three patch (4,096 tiles), then the full fixed-point language. If no axis qualifies, the filter is inconclusive: never label it a C1 pass.

## Evidence
[Script](../experiments/central_inversion_filter.py), [log](../evidence/central-inversion-filter.log).

The canonical candidate is rejected with a two-level patch. On 1,000 independent uniformly generated homochiral assignments (fixed central child; deterministic Python seed 101), all 1,000 were rejected: 988 at level 2, 12 at level 3. No full-language fallback was needed. Elapsed time including regression checks: approximately 10.7 seconds; the filter computation alone took about 1.28 seconds total. The optimized zero-translation contact enumeration was checked against the original explicit cell implementation on the canonical case, the first 30 sampled level-2 patches, and 10 level-3 successes. The explicit two-parent geometry and three-step witness were verified on 30 level-2 and 10 level-3 successes. These are regression checks, not the basis of the general implication.

This sample is empirical and does not establish the global rejection proportion. The test itself is a rigorous sufficient condition when it returns a witness.

## Structured families: exhaustive filter coverage

The [structured-family driver](../experiments/structured_filter.py) reproduced the published symmetry-family enumeration (including the upstream restriction on the 0000 outer child). All conjugations in S₄ were cross-checked against the original function. This is a coverage measurement of the new filter, not a repeat of the entire published closure search.

| Family | Assignments | Level 2 rejected | Level 3 rejected | Inconclusive after P₀ |
|---|---:|---:|---:|---:|
| D₄ | 32 | 32 | 0 | 0 |
| Z₂ × Z₂ | 768 | 760 | 8 | 0 |
| Z₄ | 6,912 | 5,448 | 1,264 | 200 |

[Full log](../evidence/structured-filter.log). The cyclic family rejects 6,712 / 6,912 = 97.106...%; the 200 survivors are **not** C1 passes. This confirms that structured exceptions to this sufficient filter exist, even though all random samples were rejected. Family counts may overlap and must not be summed as distinct excluded assignments. The paper reports failures of the structured searches; the remaining cases are useful targets for additional necessary conditions.

## Next
Encode the *survival* condition: each of all four axes needs at least one of its required zero contacts absent from the hierarchical language. Even absence from a two-level patch is necessary for survival, and can be encoded as a finite constraint over frame choices. For each axis, introduce a witness requiring one of its eight contact requirements to be missing, then constrain every potential equal-origin path pair not to generate that contact. Search this residual constraint system rather than sampling a quadrillion tables. Any surviving candidate still needs the full C1–C3 checks.

Source: [Kamenetsky, arXiv:2610.00916](https://arxiv.org/abs/2610.00916), [pinned code](https://github.com/dimkadimon/Monotile-RN/tree/b174f72a00bf542e06274ce81aa9041e99b3e23f), and our earlier [counted face family](face-obstruction.md).
